#!/usr/bin/env python3
"""Ingest Agent loop (ENG-LOOP), local model by default.

    python3 -I scripts/agent/run.py <stub.toml> [--model qwen2.5-coder:7b] [--tries 3] [--out sources/<id>.toml]

The stub holds what S1/S2 decided (source_id, book, [[files]] with url and path, [record] with licence).
The model writes ONLY the parsing sections ([slice], [blocks], [clean].remove, [[skip]], [verse], [mapping]).
The engine copies text from bronze; the model never writes text. Each try is checked; errors go back to
the model; after --tries failures the run stops (circuit breaker). A run log is written next to --out.
"""
from __future__ import annotations

import json
import re
import sys
import time
import tomllib
import urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "pipeline"))
from engine.acquire import acquire, inspect  # noqa: E402
from engine.structure import ROOT, ConfigError, gold_ids, structure  # noqa: E402

SECTIONS = ("slice", "blocks", "clean", "skip", "verse", "mapping")
OLLAMA = "http://localhost:11434/api/generate"

PROMPT = """You configure a text-structuring engine. You never write scripture text; the engine copies it.
Return ONLY a JSON object with these keys:
  "slice": {{"start": str, "end": str}}            LITERAL substrings copied from the raw HTML (not regexes); "" = none
  "blocks": {{"regex": str}}                        Python regex, group 1 = one paragraph (DOTALL, IGNORECASE)
  "clean_remove": [str]                             regexes removed from each raw block (footnote calls etc.)
  "skip": [{{"clean_fullmatch": str}} | {{"clean_contains": str}} | {{"clean_upper_in": [str]}} | {{"raw": str, "clean": str}}]
  "verse": {{"start": str, "sequential": bool, "continuation": str, "max_continuations": int|null}}
            start = regex on a cleaned block; group 1 = verse number, group 2 = the verse text.
            Without "continuation" every later block is appended to the current verse; with it only matching blocks are.
  "mapping": {{"type": "cumulative"|"template", "counts": {{"<unit>": int}}, "id_template": str}}
            id fields: {{unit}} (file unit), {{v}} (verse number), {{seq}} (running number across units, cumulative only).

Worked example (a different book; your answer must fit YOUR files):
{example}

Book: {book}. Gold verse ids look like: {gold_sample}. Gold has {n_gold} verses.
Files and their units: {units}
Expected verses per unit (from the source's structure, if known): {expected}

Cleaned sample blocks per file (index, text):
{samples}
{feedback}"""


def ask(model: str, prompt: str) -> dict:
    body = json.dumps({"model": model, "prompt": prompt, "stream": False, "format": "json",
                       "options": {"temperature": 0, "num_predict": 700}}).encode()
    req = urllib.request.Request(OLLAMA, body, {"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=900) as r:
        d = json.load(r)
    return json.loads(d["response"]), d.get("eval_count", 0), d.get("eval_duration", 1) / 1e9


def to_cfg(stub: dict, ans: dict) -> dict:
    cfg = {k: v for k, v in stub.items() if k not in SECTIONS}
    cfg["slice"] = {k: v for k, v in (ans.get("slice") or {}).items() if v}
    cfg["blocks"] = ans.get("blocks") or {"regex": r"<p[^>]*>(.*?)</p>"}
    cfg["clean"] = {"remove": ans.get("clean_remove") or [], "steps": ["strip_tags", "html_unescape", "nbsp", "nfc", "collapse_ws"]}
    cfg["skip"] = [r for r in (ans.get("skip") or []) if isinstance(r, dict)]
    v = {k: val for k, val in (ans.get("verse") or {}).items() if val not in (None, "")}
    v.update(stub.get("verse_fixed", {}))  # decided in S1 (e.g. keep = "start" for the translation line)
    cfg["verse"] = v
    cfg["mapping"] = ans.get("mapping") or {}
    return cfg


def schema_problems(ans: dict) -> list[str]:
    p = []
    v = ans.get("verse") or {}
    if not isinstance(v.get("start"), str):
        p.append('verse.start must be a regex string with 2 groups, e.g. "^(\\d+)\\.\\s+(.*)$"')
    else:
        try:
            if re.compile(v["start"]).groups < 2:
                p.append("verse.start needs 2 groups: (number)(text)")
        except re.error as e:
            p.append(f"verse.start is not a valid regex: {e}")
    sl = ans.get("slice") or {}
    for k in ("start", "end"):
        if isinstance(sl.get(k), str) and re.search(r"[\[\]*+?\\]", sl[k]):
            p.append(f"slice.{k} must be a literal substring of the raw file, not a regex: {sl[k]!r}")
    return p


MAPPING_CANDIDATES = ("{book}_{unit}_{v}", "{book}_1_{v}")


def auto_mapping(cfg: dict, expected: dict) -> dict | None:
    """Try mappings deterministically; return the first whose ids all exist in gold and cover the most."""
    ids = gold_ids(cfg, ROOT)
    tries = [{"type": "template", "id_template": t.format(book=cfg["book"], unit="{unit}", v="{v}")} for t in MAPPING_CANDIDATES]
    if expected:
        tries.append({"type": "cumulative", "counts": {str(k): int(n) for k, n in expected.items()},
                      "id_template": f"{cfg['book']}_1_{{seq}}"})
    best, best_n = None, -1
    for m in tries:
        c = dict(cfg, mapping=m)
        try:
            recs, stats = structure(c)
        except Exception:  # noqa: BLE001
            continue
        got = {r["verse_id"] for r in recs}
        if not stats["not_in_gold"] and len(got & ids) > best_n:
            best, best_n = m, len(got & ids)
    return best


def align_mapping(cfg: dict, ref_sid: str) -> tuple[dict, list[str]]:
    """Content alignment against a reference translation (see engine/align.py). Returns (table mapping, review notes)."""
    from engine.align import align
    from engine.structure import split_verses

    ref_path = ROOT / "data/2-silver" / cfg["book"] / "sourced" / f"{ref_sid}.jsonl"
    ref = [json.loads(l) for l in ref_path.read_text(encoding="utf8").splitlines() if l.strip()]
    table, notes = {}, []
    for f in cfg["files"]:
        u = f["unit"]
        vs = split_verses((ROOT / f["path"]).read_text(encoding="utf8", errors="replace"), cfg)
        units = {r["verse_id"].rsplit("_", 2)[-2] for r in ref}
        prefix = f"{cfg['book']}_{u}_" if str(u) in units else f"{cfg['book']}_1_"
        r_u = [(r["verse_id"], r["text"]) for r in ref if r["verse_id"].startswith(prefix)]
        pairs, extra, missing = align(sorted((k, x["text"]) for k, x in vs.items()), r_u)
        gap_pos = [i for i, (n, g, _) in enumerate(pairs) if i and (n - pairs[i - 1][0] != 1 or g.rsplit("_", 1)[1] != str(int(pairs[i - 1][1].rsplit("_", 1)[1]) + 1))]
        near = {pairs[k][0] for i in gap_pos for k in range(max(0, i - 3), min(len(pairs), i + 3))}
        for n, g, sc in pairs:
            table[f"{u}.{n}"] = g
            shifted = g.rsplit("_", 1)[1] != str(n)
            if n in near or (sc < 0.05 and shifted):
                notes.append(f"{u}.{n} -> {g} (similarity {sc}) REVIEW: near a numbering gap" if n in near else f"{u}.{n} -> {g} (similarity {sc}) REVIEW: low similarity")
        if extra:
            notes.append(f"unit {u}: source verses with no gold match: {extra}")
        if missing:
            notes.append(f"unit {u}: gold ids with no source verse: {missing}")
    return {"type": "table", "table": table}, notes


def check(cfg: dict, stub_expected: dict, allow_gaps: bool = False) -> tuple[bool, str, list]:
    try:
        recs, stats = structure(cfg)
    except (ConfigError, re.error, KeyError, ValueError, IndexError) as e:
        return False, f"engine error: {type(e).__name__}: {e}", []
    ids = gold_ids(cfg, ROOT)
    got = {r["verse_id"] for r in recs}
    problems = []
    if stats["not_in_gold"]:
        problems.append(f"ids not in gold (wrong mapping): {stats['not_in_gold'][:8]}")
    if stats["unmapped"] and not allow_gaps:
        problems.append(f"unmapped verses: {stats['unmapped'][:8]}")
    for unit, vs in stats["per_unit"].items():
        exp = stub_expected.get(str(unit))
        if exp and len(vs) != exp:
            problems.append(f"unit {unit}: parsed {len(vs)} verses {vs[:3]}..{vs[-3:]}, expected {exp}")
    short = [r["verse_id"] for r in recs if len(r["text"]) < 15]
    if short:
        problems.append(f"suspiciously short texts: {short[:5]}")
    missing = sorted(ids - got)
    summary = f"{len(recs)} records; gold coverage {len(got)}/{len(ids)}; missing {missing[:8]}"
    return (not problems and (allow_gaps or not missing)), summary + ("; " + "; ".join(problems) if problems else ""), recs


def toml_value(v) -> str:
    if isinstance(v, bool):
        return "true" if v else "false"
    if isinstance(v, int):
        return str(v)
    if isinstance(v, str):
        return "'" + v + "'" if "'" not in v and "\n" not in v else json.dumps(v, ensure_ascii=False)
    if isinstance(v, list):
        return "[" + ", ".join(toml_value(x) for x in v) + "]"
    if isinstance(v, dict):
        return "{ " + ", ".join(f'"{k}" = {toml_value(x)}' for k, x in v.items()) + " }"
    raise TypeError(type(v))


def dump_toml(cfg: dict) -> str:
    out = []
    for k, v in cfg.items():
        if not isinstance(v, (dict, list)) or (isinstance(v, list) and not (v and isinstance(v[0], dict))):
            out.append(f"{k} = {toml_value(v)}")
    for k, v in cfg.items():
        if isinstance(v, dict):
            out.append(f"\n[{k}]")
            out += [f"{kk} = {toml_value(vv)}" for kk, vv in v.items()]
        elif isinstance(v, list) and v and isinstance(v[0], dict):
            for item in v:
                out.append(f"\n[[{k}]]")
                out += [f"{kk} = {toml_value(vv)}" for kk, vv in item.items()]
    return "\n".join(out) + "\n"


def main(argv: list[str]) -> int:
    args = [a for a in argv if not a.startswith("--")]
    opt = dict(zip(argv[::1], argv[1::1]))
    model = opt.get("--model", "qwen2.5-coder:7b")
    tries = int(opt.get("--tries", 3))
    stub_path = Path(args[0])
    stub = tomllib.loads(stub_path.read_text(encoding="utf8"))
    out = Path(opt.get("--out", ROOT / "sources" / f"{stub['source_id']}.toml"))
    log = [f"# Agent run: {stub['source_id']} ({model})", ""]
    for line in acquire(stub):
        log.append(f"- acquire: {line}")
    expected = stub.get("expected_per_unit", {})
    samples = []
    for f in stub["files"]:
        samples.append(f"== unit {f['unit']}: {f['path']}\n" + inspect(ROOT / f["path"], limit=int(stub.get("inspect_limit", 30))))
    ids = sorted(gold_ids(stub, ROOT))
    ex_path = ROOT / "sources" / stub.get("example", "isha-muller-1879-en.toml")
    ex = tomllib.loads(ex_path.read_text(encoding="utf8")) if ex_path.exists() and ex_path.stem != stub["source_id"] else {}
    example = json.dumps({"slice": ex.get("slice", {}), "blocks": ex.get("blocks", {}), "clean_remove": ex.get("clean", {}).get("remove", []),
                          "skip": ex.get("skip", []), "verse": ex.get("verse", {}), "mapping": ex.get("mapping", {})}, ensure_ascii=False) if ex else "(none)"
    base = PROMPT.format(example=example, book=stub["book"], gold_sample=ids[:4] + ids[-2:], n_gold=len(ids),
                         units=[(f["unit"], Path(f["path"]).name) for f in stub["files"]],
                         expected=expected or "unknown", samples="\n".join(samples), feedback="{feedback}")
    feedback = ""
    for t in range(1, tries + 1):
        t0 = time.time()
        ans, ntok, secs = ask(model, base.replace("{feedback}", feedback))
        cfg = to_cfg(stub, ans)
        sp = schema_problems(ans)
        review = []
        if not sp:
            m = auto_mapping(cfg, expected)
            if m:
                cfg["mapping"] = m
                ans["mapping (set by harness)"] = m["type"]
            elif stub.get("align_reference"):
                try:
                    cfg["mapping"], review = align_mapping(cfg, stub["align_reference"])
                    ans["mapping (set by harness)"] = f"aligned to {stub['align_reference']}"
                except (re.error, KeyError, ValueError, ConfigError) as e:
                    sp = [f"alignment failed: {e}"]
        ok, summary, _ = (False, "schema: " + "; ".join(sp), []) if sp else check(cfg, {} if review else expected, allow_gaps=bool(review))
        log += [f"## Try {t} ({time.time() - t0:.0f} s, {ntok} tokens, {ntok / max(secs, 1e-9):.1f} tok/s)", "",
                "```json", json.dumps(ans, ensure_ascii=False, indent=1), "```", "", f"Result: {'OK' if ok else 'FAIL'}: {summary}", ""]
        print(f"try {t}: {'OK' if ok else 'FAIL'}: {summary}")
        if ok:
            cfg.pop("expected_per_unit", None)
            cfg.pop("verse_fixed", None)
            cfg.pop("inspect_limit", None)
            cfg.pop("align_reference", None)
            text = dump_toml(cfg)
            if review:
                text = "# Numbering aligned by content (engine/align.py). A person must check every REVIEW line\n# and edit [mapping.table] before this config is merged.\n" + "".join(f"# {n}\n" for n in review) + text
                log += ["### Alignment review notes", ""] + [f"- {n}" for n in review] + [""]
            out.write_text(text, encoding="utf8")
            log.append(f"Wrote {out}")
            break
        feedback = f"\nYour previous answer:\n{json.dumps(ans, ensure_ascii=False)}\nThe engine reported: {summary}\nFix the config and return the full JSON again.\n"
    else:
        log.append(f"Stopped after {tries} tries (circuit breaker).")
    runlog = ROOT / "docs/archive/agent-runs" / f"{time.strftime('%Y%m%d-%H%M')}-{stub['source_id']}.md"
    runlog.parent.mkdir(parents=True, exist_ok=True)
    runlog.write_text("\n".join(log) + "\n", encoding="utf8")
    print("run log:", runlog.relative_to(ROOT))
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
