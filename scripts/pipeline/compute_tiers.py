#!/usr/bin/env python3
"""Compute the tier of every book from the data (TIER-001) and keep data/manifest.json and
docs/PROJECT_STATUS.md in step with it.

Usage: python3 -I scripts/pipeline/compute_tiers.py [--root DIR] [--check]
Without --check it writes both files. With --check it exits 1 when either differs.

Tiers (docs/data-pipeline.md section 9):
  GOLD    all six rules pass (see RULES). No override: a book with a gap is never GOLD (owner, 13 Dec 2026).
  SILVER  verse text is served but at least one GOLD rule fails.
  BRONZE  no verse is served.
Standard library only.
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import validate_sourced as vs  # noqa: E402

RULES = {
    "edition_complete": "served verses cover a named edition (expected count known, served >= expected)",
    "verse_text_sourced": "a verse_text source has a record for every verse and gold `original` equals it",
    "translation_sourced": "every verse has a sourced translation (a `covers` range counts)",
    "commentary_sourced": "every verse has a sourced commentary (a `covers` range counts)",
    "no_unsourced_layer": "no layer without a source and no legacy `commentaries` text",
    "validator_clean": "validate_sourced.py reports 0 errors for the book",
}
TIERS = ("GOLD", "SILVER", "BRONZE")


def read_json(path: Path, default):
    return json.loads(path.read_text(encoding="utf-8")) if path.exists() else default


def load_records(root: Path, book: str) -> list[dict]:
    out: list[dict] = []
    for f in sorted((root / "data" / "2-silver" / book / "sourced").glob("*.jsonl")):
        for line in f.read_text(encoding="utf-8").splitlines():
            if line.strip():
                out.append(json.loads(line))
    return out


def has_unsourced_layer(verses: list[dict]) -> bool:
    for v in verses:
        for layer in v.get("layers") or []:
            if not isinstance(layer, dict) or not isinstance(layer.get("source"), dict):
                return True
        if any(isinstance(c, dict) and str(c.get("content", "")).strip() for c in v.get("commentaries") or []):
            return True
    return False


def evaluate_book(root: Path, book: str, expected_info: dict | None, verses: list[dict]) -> dict:
    """Facts and rule results for one book. `verses` are its gold verses."""
    ids = {vs.verse_key(v) for v in verses}
    served = len(ids)
    exp = (expected_info or {}).get("expected")
    records = load_records(root, book)

    def covered(kind: str, lang: str | None = None) -> set[str]:
        s: set[str] = set()
        for r in records:
            if r.get("kind") == kind and (lang is None or r.get("lang") == lang) and str(r.get("text", "")).strip():
                s.add(r["verse_id"])
                s.update(r.get("covers") or [])
        return s & ids

    text_ids = covered("verse_text")
    gold_orig = {vs.verse_key(v): vs.norm_devanagari(v.get("original", "")) for v in verses}
    text_ok = bool(ids) and text_ids == ids and all(
        vs.norm_devanagari(r["text"]) == gold_orig[r["verse_id"]] for r in records
        if r.get("kind") == "verse_text" and r.get("verse_id") in gold_orig)
    trans_ok = bool(ids) and covered("translation") == ids
    commentary_sources = sorted({r["source_id"] for r in records if r.get("kind") == "commentary"})
    verse_text_sources = sorted({r["source_id"] for r in records if r.get("kind") == "verse_text"})
    translation_sources = sorted({r["source_id"] for r in records if r.get("kind") == "translation"})
    unsourced = has_unsourced_layer(verses)
    errors = len(vs.validate(root, book).errors) if records or (root / "data" / "sources").is_dir() else 0
    results = {
        "edition_complete": exp is not None and served >= exp,
        "verse_text_sourced": text_ok,
        "translation_sourced": trans_ok,
        "commentary_sourced": bool(ids) and covered("commentary") == ids,
        "no_unsourced_layer": served > 0 and not unsourced,
        "validator_clean": errors == 0,
    }
    return {
        "book_id": book, "served": served, "expected": exp,
        "approx": bool((expected_info or {}).get("approx")),
        "coverage": round(100.0 * served / exp, 1) if exp else None,
        "sourced": {
            "verse_text": text_ok, "translation": trans_ok,
            "commentary_sources": len(commentary_sources),
            "source_count": len(verse_text_sources) + len(translation_sources) + len(commentary_sources),
            "unsourced_layers": unsourced,
        },
        "rules": results,
        "failing": [r for r, ok in results.items() if not ok],
    }


def tier_of(facts: dict) -> str:
    """GOLD only when every rule passes. Owner overrides were removed (13 Dec 2026)."""
    if facts["served"] == 0:
        return "BRONZE"
    return "SILVER" if facts["failing"] else "GOLD"


def compute(root: Path) -> list[dict]:
    manifest = read_json(root / "data" / "manifest.json", {"books": []})
    expected = read_json(root / "data" / "quality" / "expected-verses.json", {}).get("books", {})
    out = []
    for entry in manifest["books"]:
        book = entry["book_id"]
        facts = evaluate_book(root, book, expected.get(book), vs.load_gold_verses(root, book))
        facts["tier"] = tier_of(facts)
        out.append(facts)
    return out


def manifest_text(root: Path, results: list[dict]) -> str:
    manifest = read_json(root / "data" / "manifest.json", {"books": []})
    by_id = {r["book_id"]: r for r in results}
    books = []
    for entry in manifest["books"]:
        r = by_id[entry["book_id"]]
        new: dict = {}
        for k, v in entry.items():
            if k in ("completeness_score", "status", "total_verses", "served_verses", "expected_verses", "coverage", "sourced",
                     "failing_rules", "tier_override"):
                continue
            new[k] = v
        new["status"] = r["tier"]
        new["served_verses"] = r["served"]
        new["expected_verses"] = r["expected"]
        new["coverage"] = r["coverage"]
        new["sourced"] = r["sourced"]
        new["failing_rules"] = r["failing"]
        books.append(new)
    manifest["books"] = books
    manifest["note"] = ("status, served_verses, expected_verses, coverage, sourced and failing_rules are generated by "
                        "scripts/pipeline/compute_tiers.py; do not edit by hand. See docs/PROJECT_STATUS.md.")
    return json.dumps(manifest, ensure_ascii=False, indent=2)


def status_text(results: list[dict]) -> str:
    n = {t: sum(1 for r in results if r["tier"] == t) for t in TIERS}
    lines = [
        "# Project status",
        "",
        "Generated by `python3 -I scripts/pipeline/compute_tiers.py` from the data. Do not edit by hand; CI fails when this file or `data/manifest.json` differs from the computed result.",
        "",
        f"GOLD: {n['GOLD']}. SILVER: {n['SILVER']}. BRONZE: {n['BRONZE']}. Books: {len(results)}.",
        "",
        "- GOLD: the full verse set of a named edition; sourced verse text; a sourced translation AND a sourced commentary for every verse; validator 0 errors; no unsourced layer. Anything less is SILVER, however close.",
        "- SILVER: verse text is served but a GOLD rule fails. Shown as incomplete and not yet verified.",
        "- BRONZE: nothing served.",
        "- `~` in the expected column: the count is traditional or varies by edition. `n/a`: no edition is named yet.",
        "",
        "| Book | Tier | Served | Expected | Coverage | Verse text | Translation | Commentary sources | Unsourced layers | Failing GOLD rules |",
        "|---|---|---:|---:|---:|---|---|---:|---|---|",
    ]
    for r in sorted(results, key=lambda r: (TIERS.index(r["tier"]), r["book_id"])):
        s = r["sourced"]
        exp = "n/a" if r["expected"] is None else f"{'~' if r['approx'] else ''}{r['expected']:,}"
        cov = "n/a" if r["coverage"] is None else f"{r['coverage']:.1f}%"
        tier = r["tier"]
        yn = lambda b: "yes" if b else "no"  # noqa: E731
        fails = ", ".join(r["failing"]) or "none"
        lines.append(f"| {r['book_id']} | {tier} | {r['served']:,} | {exp} | {cov} | {yn(s['verse_text'])} | "
                     f"{yn(s['translation'])} | {s['commentary_sources']} | {yn(s['unsourced_layers'])} | {fails} |")
    lines += ["", "## Rules", ""]
    lines += [f"- `{k}`: {v}" for k, v in RULES.items()]
    return "\n".join(lines) + "\n"


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[2])
    ap.add_argument("--check", action="store_true")
    a = ap.parse_args(argv)
    results = compute(a.root)
    files = {a.root / "data" / "manifest.json": manifest_text(a.root, results),
             a.root / "docs" / "PROJECT_STATUS.md": status_text(results)}
    if a.check:
        stale = [str(p.relative_to(a.root)) for p, t in files.items() if not p.exists() or p.read_text(encoding="utf-8") != t]
        if stale:
            print("out of date: " + ", ".join(stale) + "\nrun: python3 -I scripts/pipeline/compute_tiers.py")
            return 1
        print("manifest and PROJECT_STATUS match the computed tiers")
        return 0
    for p, t in files.items():
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(t, encoding="utf-8")
    print("wrote " + ", ".join(str(p.relative_to(a.root)) for p in files))
    for r in results:
        if r["tier"] != "SILVER":
            print(f"{r['tier']:6} {r['book_id']}  failing: {', '.join(r['failing']) or 'none'}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
