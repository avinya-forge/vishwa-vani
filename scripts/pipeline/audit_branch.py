#!/usr/bin/env python3
"""ENG-S5: automatic lines of docs/agents/audit-checklist.md for a data-agent branch.

    python3 -I scripts/pipeline/audit_branch.py <base-ref> [<branch-ref>=HEAD]

Exit 0 only when every check passes. Prints one line per check.
"""
from __future__ import annotations

import json
import random
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(Path(__file__).resolve().parent))

ALLOWED = [
    r"^data/1-bronze/[^/]+/[^/]+/[^/]+$",
    r"^data/sources/[^/]+\.json$",
    r"^data/sources/reports/[^/]+\.md$",
    r"^data/2-silver/[^/]+/sourced/[^/]+\.jsonl$",
    r"^sources/[^/]+\.toml$",
    r"^docs/(agents/runs|archive/agent-runs)/[^/]+\.md$",
]
FORBIDDEN_NAMES = re.compile(r"(__pycache__|\.env$|\.pem$|id_rsa|\.key$)")
MAX_BYTES = 5 * 1024 * 1024


def git(*args: str) -> str:
    return subprocess.run(["git", "-C", str(ROOT), *args], check=True, capture_output=True, text=True).stdout


def words(s: str) -> list[str]:
    """Letters-only words; line-break hyphens joined; digits (footnote calls) dropped."""
    s = re.sub(r"[¬-]\s*\n\s*", "", s)
    return re.findall(r"[^\W\d_]+", s.lower())


def shingles(ws: list[str], n: int = 5) -> set[tuple[str, ...]]:
    return {tuple(ws[i:i + n]) for i in range(max(len(ws) - n + 1, 1))}


def bronze_text(path: Path) -> str:
    """Readable text of a bronze file: JSON strings decoded, HTML entities and tags removed."""
    import html as _html

    raw = path.read_text(encoding="utf8", errors="ignore")
    if path.suffix == ".json":
        try:
            parts: list[str] = []

            def walk(o):
                if isinstance(o, str):
                    parts.append(o)
                elif isinstance(o, dict):
                    for v in o.values():
                        walk(v)
                elif isinstance(o, list):
                    for v in o:
                        walk(v)

            walk(json.loads(raw))
            raw = "\n".join(parts)
        except json.JSONDecodeError:
            pass
    if path.suffix.lower() in (".htm", ".html", ".json", ".xml"):
        raw = _html.unescape(re.sub(r"<[^<>\n]{0,300}>", " ", raw))  # bounded: OCR text has stray '<'
    return raw


def match_share(text: str, raw_shingles: set, n: int = 5, raw_joined: str = "") -> float:
    """Share of the record's word 5-grams found in the bronze text (running heads break only a few).
    Records shorter than n words are checked as a whole word sequence in `raw_joined`."""
    ws = words(text)
    if len(ws) < n:
        return 1.0 if raw_joined and f" {' '.join(ws)} " in raw_joined else 0.0
    sh = shingles(ws, n)
    return sum(x in raw_shingles for x in sh) / len(sh) if sh else 1.0


def main(argv: list[str]) -> int:
    if not argv:
        print(__doc__)
        return 2
    base, head = argv[0], (argv[1] if len(argv) > 1 else "HEAD")
    changed = [l for l in git("diff", "--name-only", f"{base}...{head}").splitlines() if l]
    fails = 0

    def report(ok: bool, msg: str) -> None:
        nonlocal fails
        fails += not ok
        print(("PASS " if ok else "FAIL ") + msg)

    outside = [p for p in changed if not any(re.match(rx, p) for rx in ALLOWED)]
    report(not outside, f"scope: {len(changed)} files, outside allowed paths: {outside[:10]}")
    bad = [p for p in changed if FORBIDDEN_NAMES.search(p)]
    big = [p for p in changed if (ROOT / p).exists() and (ROOT / p).stat().st_size > MAX_BYTES]
    report(not bad and not big, f"files: forbidden {bad[:5]}, over 5 MB {big[:5]}")

    books = sorted({p.split("/")[2] for p in changed if p.startswith("data/2-silver/")})
    for book in books or [None]:
        args = [sys.executable, "-I", str(ROOT / "scripts/pipeline/validate_sourced.py")] + (["--book", book] if book else [])
        r = subprocess.run(args, capture_output=True, text=True)
        report(r.returncode == 0, f"validator {book or 'all'}: {r.stdout.strip().splitlines()[-1] if r.stdout.strip() else r.stderr[-200:]}")

    for p in [p for p in changed if p.endswith(".jsonl") and (ROOT / p).exists()]:
        recs = [json.loads(l) for l in (ROOT / p).read_text(encoding="utf8").splitlines() if l.strip()]
        book, sid = p.split("/")[2], Path(p).stem
        bdir = ROOT / "data/1-bronze" / book / sid
        raw_words = words("\n".join(bronze_text(f) for f in sorted(bdir.glob("*")) if f.is_file()))
        raw_sh, raw_joined = shingles(raw_words), " " + " ".join(raw_words) + " "
        sample = random.Random(20261211).sample(recs, min(20, len(recs)))
        scores = [match_share(r["text"], raw_sh, raw_joined=raw_joined) for r in sample]
        bad = [f"{r['verse_id']}={sc:.0%}" for r, sc in zip(sample, scores) if sc < 0.5]
        warn = [f"{r['verse_id']}={sc:.0%}" for r, sc in zip(sample, scores) if 0.5 <= sc < 0.85]
        report(not bad, f"text-from-source {sid}: {len(sample)} sampled, min {min(scores):.0%}; under 50% (not from source?): {bad}")
        if warn:
            print(f"WARN text-from-source {sid}: 50-85% (cleaning or OCR; read by eye): {warn}")
        cfg = ROOT / "sources" / f"{sid}.toml"
        if cfg.exists():
            r = subprocess.run([sys.executable, "-I", str(ROOT / "scripts/pipeline/run_source.py"), str(cfg), "--check"], capture_output=True, text=True)
            report(r.returncode == 0, f"reproducible {sid}: {r.stdout.strip().splitlines()[-1]}")
        else:
            report(False, f"reproducible {sid}: no sources/{sid}.toml")

    print(f"{'OK' if not fails else 'BLOCKED'}: {fails} failing check(s)")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
