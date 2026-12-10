#!/usr/bin/env python3
"""Build data/sources/registry.json (SRC-001) from data/sources/<source-id>.json.

Usage: python3 -I scripts/pipeline/build_registry.py [--root DIR] [--check]
Deterministic: sources sorted by (book, kind, source_id); same input gives the same bytes.
--check exits 1 when the committed registry is out of date.
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path


def build(root: Path) -> str:
    sdir = root / "data" / "sources"
    sources = []
    for f in sorted(sdir.glob("*.json")) if sdir.is_dir() else []:
        if f.name == "registry.json":
            continue
        s = json.loads(f.read_text(encoding="utf-8"))
        if not isinstance(s, dict) or s.get("source_id") != f.stem:
            raise SystemExit(f"{f}: source_id must equal the file name")
        sources.append(s)
    sources.sort(key=lambda s: (s.get("book", ""), s.get("kind", ""), s["source_id"]))
    books: dict[str, list[str]] = {}
    for s in sources:
        books.setdefault(s.get("book", ""), []).append(s["source_id"])
    reg = {"registry": "SRC-001", "generated_from": "data/sources/*.json", "count": len(sources),
           "books": books, "sources": sources}
    return json.dumps(reg, ensure_ascii=False, indent=2) + "\n"


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[2])
    ap.add_argument("--check", action="store_true")
    a = ap.parse_args(argv)
    text = build(a.root)
    path = a.root / "data" / "sources" / "registry.json"
    if a.check:
        if not path.exists() or path.read_text(encoding="utf-8") != text:
            print("registry.json is out of date: run scripts/pipeline/build_registry.py")
            return 1
        print("registry.json is up to date")
        return 0
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")
    print(f"wrote {path} ({json.loads(text)['count']} sources)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
