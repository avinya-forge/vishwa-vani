"""ENG-S4 Structure: bronze file(s) -> verse texts -> silver records, driven by a TOML config.

Config schema (all regexes are Python `re`, matched case-insensitively unless noted):

    source_id = "kena-muller-1879-en"
    book = "kena-upanishad"
    gold_glob = "data/3-gold/kena-upanishad/*chapter*.json"

    [[files]]                 # one per bronze file, in order; `unit` is the source's own division number
    path = "data/1-bronze/kena-upanishad/kena-muller-1879-en/sbe01176.htm"
    unit = 1
    url = "https://archive.sacred-texts.com/hin/sbe01/sbe01176.htm"

    [slice]                   # optional: keep text from `start` (inclusive) to `end` (exclusive)
    start = "<BODY>"
    end = '<H3 ALIGN="CENTER">Footnotes'

    [blocks]
    regex = '<p[^>]*>(.*?)</p>'   # group 1 = block content; DOTALL

    [clean]
    remove = ['...']          # regexes removed from each block before the steps below
    steps = ["strip_tags", "html_unescape", "nbsp", "nfc", "collapse_ws"]

    [[skip]]                  # a block is skipped when every given condition holds
    raw = 'name="page_'       # regex on the raw block
    clean = '^p\\.'           # regex on the cleaned block
    [[skip]]
    clean_upper_in = ["OR"]   # cleaned text, upper-cased, equals one of these
    [[skip]]
    clean_contains = "at sacred-texts.com"

    [verse]
    start = '^(\\d+)\\.\\s+(.*)$' # group 1 = verse number, group 2 = first text; other blocks append
    joiner = " "

    [mapping]
    type = "cumulative"       # "cumulative" | "template" | "table"
    counts = { "1" = 9, "2" = 5, "3" = 12, "4" = 9 }
    id_template = "kena-upanishad_1_{seq}"   # fields: unit, v, seq (running number across units)
    # type = "table": [mapping.table] "1.1" = "kena-upanishad_1_1"

    [record]                  # constant fields copied to every record (key order is kept)
    kind = "translation"
    ...
    source_ref = "Kh. {unit}.{v} / {url}"  # template; fields: unit, v, url
    review = "sampled"
"""
from __future__ import annotations

import html
import json
import re
import tomllib
import unicodedata
from glob import glob
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]


class ConfigError(ValueError):
    pass


def load_config(path: Path) -> dict:
    cfg = tomllib.loads(Path(path).read_text(encoding="utf8"))
    for key in ("source_id", "book", "files", "verse", "mapping", "record"):
        if key not in cfg:
            raise ConfigError(f"missing [{key}] in {path}")
    return cfg


STEPS = {
    "strip_tags": lambda s: re.sub(r"<[^>]+>", "", s),
    "html_unescape": html.unescape,
    "nbsp": lambda s: s.replace("\xa0", " "),
    "nfc": lambda s: unicodedata.normalize("NFC", s),
    "collapse_ws": lambda s: re.sub(r"\s+", " ", s).strip(),
    "join_hyphens": lambda s: re.sub(r"(\w)[¬-]\s*\n\s*(\w)", r"\1\2", s),
}


def clean_block(raw: str, cfg: dict) -> str:
    c = cfg.get("clean", {})
    s = raw
    for rx in c.get("remove", []):
        s = re.sub(rx, "", s, flags=re.I)
    for step in c.get("steps", ["strip_tags", "html_unescape", "nbsp", "nfc", "collapse_ws"]):
        if step not in STEPS:
            raise ConfigError(f"unknown clean step {step!r}; known: {sorted(STEPS)}")
        s = STEPS[step](s)
    return s


def skipped(raw: str, txt: str, rules: list[dict]) -> bool:
    if not txt:
        return True
    for r in rules:
        conds = []
        if "raw" in r:
            conds.append(re.search(r["raw"], raw, re.I) is not None)
        if "clean" in r:
            conds.append(re.search(r["clean"], txt, re.I) is not None)
        if "clean_upper_in" in r:
            conds.append(txt.upper() in r["clean_upper_in"])
        if "clean_fullmatch" in r:
            conds.append(re.fullmatch(r["clean_fullmatch"], txt) is not None)
        if "clean_contains" in r:
            conds.append(r["clean_contains"] in txt)
        if conds and all(conds):
            return True
    return False


def split_verses(text: str, cfg: dict) -> dict[int, dict]:
    """Return {verse number: {"text": str, "page": int | None}} in source order."""
    sl = cfg.get("slice", {})
    prefix = ""
    if sl.get("start"):
        i = text.find(sl["start"])
        if i >= 0:
            prefix, text = text[:i], text[i:]
    if sl.get("end"):
        j = text.find(sl["end"])
        text = text[:j] if j >= 0 else text
    block_rx = cfg.get("blocks", {}).get("regex", r"<p[^>]*>(.*?)</p>")
    vc = cfg["verse"]
    start_rx = re.compile(vc["start"])
    joiner = vc.get("joiner", " ")
    sequential = vc.get("sequential", False)
    cont_rx = re.compile(vc["continuation"]) if vc.get("continuation") else None
    cont_strip = vc.get("continuation_strip")
    max_cont = vc.get("max_continuations")
    stop_after = vc.get("stop_after")
    keep = vc.get("keep", "all")  # "all" | "start" (numbered line only) | "continuations" (only the blocks after it)
    if keep not in ("all", "start", "continuations"):
        raise ConfigError(f"verse.keep must be all|start|continuations, not {keep!r}")
    page_rx = cfg.get("page", {}).get("marker")
    page = None
    if page_rx:
        found = re.findall(page_rx, prefix, re.I)
        page = int(found[-1]) if found else None
    rules = cfg.get("skip", [])
    out: dict[int, dict] = {}
    cur, n_cont = None, 0
    for m in re.finditer(block_rx, text, re.S | re.I):
        raw = m.group(1)
        if page_rx:
            pm = re.findall(page_rx, raw, re.I)
            if pm:
                page = int(pm[-1])
        txt = clean_block(raw, cfg)
        if skipped(raw, txt, rules):
            continue
        mm = start_rx.match(txt)
        if mm and (not sequential or int(mm.group(1)) == (max(out) + 1 if out else vc.get("first", 1))):
            cur, n_cont = int(mm.group(1)), 0
            out[cur] = {"text": "" if keep == "continuations" else mm.group(2), "page": page}
        elif cur is not None:
            if keep == "start":
                continue
            if cont_rx is None:
                out[cur]["text"] = (out[cur]["text"] + joiner + txt) if out[cur]["text"] else txt
            elif cont_rx.search(txt) and (max_cont is None or n_cont < max_cont):
                out[cur]["text"] += joiner + (re.sub(cont_strip, "", txt) if cont_strip else txt)
                n_cont += 1
            else:
                cur = None  # e.g. translator's notes begin; stop collecting until the next verse
        if stop_after and len(out) >= stop_after and cur is None:
            break
    return {k: v for k, v in out.items() if v["text"]}


def verse_id(unit: int, v: int, mapping: dict, seq_base: dict[int, int]) -> str | None:
    t = mapping["type"]
    if t == "cumulative":
        return mapping["id_template"].format(unit=unit, v=v, seq=seq_base[unit] + v)
    if t == "template":
        return mapping["id_template"].format(unit=unit, v=v)
    if t == "table":
        return mapping["table"].get(f"{unit}.{v}")
    raise ConfigError(f"unknown mapping type {t!r}")


def gold_ids(cfg: dict, root: Path) -> set[str]:
    ids: set[str] = set()
    for f in glob(str(root / cfg.get("gold_glob", f"data/3-gold/{cfg['book']}/*chapter*.json"))):
        d = json.loads(Path(f).read_text(encoding="utf8"))
        for v in d if isinstance(d, list) else d.get("verses", []):
            if isinstance(v, dict) and "id" in v:
                ids.add(v["id"])
    return ids


def structure(cfg: dict, root: Path = ROOT) -> tuple[list[dict], dict]:
    """Return (records, stats). Pure: reads bronze and gold, writes nothing."""
    mapping = cfg["mapping"]
    seq_base: dict[int, int] = {}
    if mapping["type"] == "cumulative":
        counts = {int(k): int(n) for k, n in mapping["counts"].items()}
        run = 0
        for u in sorted(counts):
            seq_base[u] = run
            run += counts[u]
    ids = gold_ids(cfg, root)
    recs, stats = [], {"per_unit": {}, "unmapped": [], "not_in_gold": []}
    for f in cfg["files"]:
        text = (root / f["path"]).read_text(encoding="utf8", errors="replace")
        verses = split_verses(text, cfg)
        stats["per_unit"][f["unit"]] = sorted(verses)
        for v, item in verses.items():
            body, page = item["text"], item["page"]
            gid = verse_id(f["unit"], v, mapping, seq_base)
            if gid is None:
                stats["unmapped"].append(f"{f['unit']}.{v}")
                continue
            if gid not in ids:
                stats["not_in_gold"].append(gid)
                continue
            rec = {"verse_id": gid, "source_id": cfg["source_id"]}
            for k, val in cfg["record"].items():
                rec[k] = val.format(unit=f["unit"], v=v, url=f.get("url", ""), page=page) if k == "source_ref" else val
            rec["text"] = body
            if "review" in rec:  # keep `review` last, as the hand-written parsers did
                rec["review"] = rec.pop("review")
            recs.append(rec)
    return recs, stats


def write_silver(cfg: dict, recs: list[dict], root: Path = ROOT) -> Path:
    out = root / "data/2-silver" / cfg["book"] / "sourced" / f"{cfg['source_id']}.jsonl"
    out.parent.mkdir(parents=True, exist_ok=True)
    with open(out, "w", encoding="utf8") as fh:
        for r in recs:
            fh.write(json.dumps(r, ensure_ascii=False) + "\n")
    return out
