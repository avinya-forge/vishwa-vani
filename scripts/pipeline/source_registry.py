#!/usr/bin/env python3
"""Generate docs/sources.md from data/sources/ (SRC-001). Do not edit the output by hand.

    python3 -I scripts/pipeline/source_registry.py            # write docs/sources.md
    python3 -I scripts/pipeline/source_registry.py --check    # exit 1 if it is out of date

Each source record is one edition used for one kind of text (verse text, translation or commentary).
A source in data/sources/not-allowed/ is listed as REFUSED (LIC-002) and is never used.
Standard library only.
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "docs" / "sources.md"


def parser_status(parser: str) -> str:
    """A parser field is a path, optionally followed by the runner in brackets: 'sources/x.toml (scripts/run.py)'."""
    if not parser:
        return "n/a"
    path = parser.split(" ")[0]
    return "yes" if (ROOT / path).exists() else "NO"


def records(folder: Path, status: str) -> list[dict]:
    rows = []
    for p in sorted(folder.glob("*.json")):
        d = json.loads(p.read_text(encoding="utf-8"))
        rows.append({
            "source_id": d.get("source_id", p.stem),
            "book": d.get("book", ""),
            "kind": d.get("kind", ""),
            "lang": d.get("lang", ""),
            "work": d.get("work", ""),
            "edition": d.get("edition", ""),
            "year": str(d.get("year", "")),
            "licence": d.get("licence", ""),
            "parser": d.get("parser", ""),
            "parser_exists": parser_status(d.get("parser", "")),
            "status": status,
        })
    return rows


def render() -> str:
    rows = records(ROOT / "data" / "sources", "active")
    refused = ROOT / "data" / "sources" / "not-allowed"
    if refused.is_dir():
        rows += records(refused, "REFUSED (LIC-002)")
    lines = [
        "# Source registry",
        "",
        "Generated from `data/sources/` by `scripts/pipeline/source_registry.py`. Do not edit by hand.",
        "One row per source record. The licence rules are in [`PROVENANCE_AND_COPYRIGHT.md`](./PROVENANCE_AND_COPYRIGHT.md).",
        "",
        f"Active: **{sum(1 for r in rows if r['status'] == 'active')}**. Refused: **{sum(1 for r in rows if r['status'] != 'active')}**.",
        "",
        "| Source | Book | Kind | Lang | Work | Edition | Year | Licence | Parser | Parser found | Status |",
        "|---|---|---|---|---|---|---|---|---|---|---|",
    ]
    for r in rows:
        cells = [r["source_id"], r["book"], r["kind"], r["lang"], r["work"], r["edition"], r["year"],
                 r["licence"], f"`{r['parser']}`" if r["parser"] else "", r["parser_exists"], r["status"]]
        lines.append("| " + " | ".join(c.replace("|", "/") for c in cells) + " |")
    return "\n".join(lines) + "\n"


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--check", action="store_true")
    a = ap.parse_args(argv)
    text = render()
    if a.check:
        if not OUT.exists() or OUT.read_text(encoding="utf-8") != text:
            print("docs/sources.md is out of date: run scripts/pipeline/source_registry.py")
            return 1
        print("docs/sources.md matches data/sources/")
        return 0
    OUT.write_text(text, encoding="utf-8")
    print("wrote docs/sources.md")
    return 0


if __name__ == "__main__":
    sys.exit(main())
