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
    r"^docs/agents/runs/[^/]+\.md$",
]
FORBIDDEN_NAMES = re.compile(r"(__pycache__|\.env$|\.pem$|id_rsa|\.key$)")
MAX_BYTES = 5 * 1024 * 1024


def git(*args: str) -> str:
    return subprocess.run(["git", "-C", str(ROOT), *args], check=True, capture_output=True, text=True).stdout


def norm(s: str) -> str:
    s = re.sub(r"[¬-]\s*\n\s*", "", s)
    return re.sub(r"[^\w]", "", s.lower())


def chunk_match(text: str, raw: str, size: int = 40) -> float:
    t = norm(text)
    chunks = [t[i:i + size] for i in range(0, max(len(t) - size, 1), size)]
    return sum(c in raw for c in chunks) / len(chunks) if chunks else 1.0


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
        raw = norm("".join(f.read_text(encoding="utf8", errors="ignore") for f in sorted(bdir.glob("*")) if f.is_file()))
        raw = re.sub(r"lt\w{0,3}gt", "", raw)  # crude tag remnant guard after norm
        sample = random.Random(20261211).sample(recs, min(20, len(recs)))
        scores = [chunk_match(r["text"], raw) for r in sample]
        low = [r["verse_id"] for r, s in zip(sample, scores) if s < 0.9]
        report(not low, f"text-from-source {sid}: {len(sample)} sampled, below 90% chunk match: {low}")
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
