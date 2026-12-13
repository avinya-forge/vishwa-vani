#!/usr/bin/env python3
"""Compute the tier of every book from the data (TIER-001) and keep data/manifest.json and
docs/PROJECT_STATUS.md in step with it.

Usage: python3 -I scripts/pipeline/compute_tiers.py [--root DIR] [--check]
Without --check it writes both files. With --check it exits 1 when either differs.

Stages (docs/data-checklist.md is the human checklist; the stage checks below are the code):
  NOT STARTED  nothing served.
  DRAFT        verse text served, but a stage-1 check fails (not yet traceable to a source).
  BRONZE       stage 1 passes: every served verse has verified source text, no unsourced layer,
               validator clean.
  SILVER       BRONZE, and a sourced translation for every served verse.
  GOLD         SILVER, and the full verse set of a named edition with a sourced commentary for
               every verse.
A book takes the highest stage whose checks all pass; a failing check at a lower stage stops the
climb (no skipping). Owner rule (13 Dec 2026): no book is GOLD with any check open.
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
    "manual_signoff": "a named person ticked every MANUAL_ITEMS line in data/quality/signoff.json",
    "no_unsourced_layer": "no layer without a source and no legacy `commentaries` text",
    "validator_clean": "validate_sourced.py reports 0 errors for the book",
}
TIERS = ("GOLD", "SILVER", "BRONZE", "DRAFT", "NOT STARTED")
# Stage checks, in climb order. Each stage lists the rules that must all pass for the book to reach it.
STAGES = (
    ("BRONZE", ("verse_text_sourced", "no_unsourced_layer", "validator_clean")),
    ("SILVER", ("translation_sourced",)),
    ("GOLD", ("edition_complete", "commentary_sourced", "manual_signoff")),
)
# Human checks that no script can make. A GOLD book needs every item ticked by a named person in
# data/quality/signoff.json. These are the lines of docs/agents/audit-checklist.md that need eyes.
MANUAL_ITEMS = (
    "licence_evidence_opened",        # the evidence names the edition, year and editor, and the URL was opened
    "no_excluded_text",               # no text from sources the licence policy excludes
    "sample_records_read_against_scan",  # 5 records read against the scan or page: wording, boundary, attribution
    "no_paraphrase_or_wrong_author",  # no record reads like a summary or carries the wrong attribution
    "numbering_map_explained",        # offsets, shanti, ranges and covers are explained
    "gaps_listed_with_reasons",       # every missing verse is listed with a reason
)
STAGE_OF_RULE = {rule: stage for stage, rules in STAGES for rule in rules}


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


def signoff_ok(signoff: dict | None) -> bool:
    if not signoff or not str(signoff.get("checked_by", "")).strip() or not signoff.get("date"):
        return False
    items = signoff.get("items") or {}
    return all(items.get(k) is True for k in MANUAL_ITEMS)


def evaluate_book(root: Path, book: str, expected_info: dict | None, verses: list[dict], signoff: dict | None = None) -> dict:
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
        "manual_signoff": signoff_ok(signoff),
    }
    return {
        "book_id": book, "served": served, "expected": exp,
        "expected_source": (expected_info or {}).get("source"),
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
    """Highest stage whose checks all pass, climbing from DRAFT. Owner rule (13 Dec 2026)."""
    if facts["served"] == 0:
        return "NOT STARTED"
    level = "DRAFT"
    for stage, rules in STAGES:
        if all(facts["rules"][r] for r in rules):
            level = stage
        else:
            break
    return level


def next_check(facts: dict) -> str | None:
    """The first open check in climb order: the next thing to fix for this book."""
    for stage, rules in STAGES:
        for r in rules:
            if not facts["rules"][r]:
                return f"{stage}: {r}"
    return None


def compute(root: Path) -> list[dict]:
    manifest = read_json(root / "data" / "manifest.json", {"books": []})
    expected = read_json(root / "data" / "quality" / "expected-verses.json", {}).get("books", {})
    signoffs = read_json(root / "data" / "quality" / "signoff.json", {}).get("books", {})
    out = []
    for entry in manifest["books"]:
        book = entry["book_id"]
        facts = evaluate_book(root, book, expected.get(book), vs.load_gold_verses(root, book), signoffs.get(book))
        facts["tier"] = tier_of(facts)
        facts["next_check"] = next_check(facts)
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
                     "failing_rules", "tier_override", "next_check"):
                continue
            new[k] = v
        new["status"] = r["tier"]
        new["served_verses"] = r["served"]
        new["expected_verses"] = r["expected"]
        new["coverage"] = r["coverage"]
        new["sourced"] = r["sourced"]
        new["failing_rules"] = r["failing"]
        new["next_check"] = r["next_check"]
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
        "GOLD: {g}. SILVER: {si}. BRONZE: {b}. DRAFT: {d}. NOT STARTED: {ns}. Books: {t}.".format(
            g=n['GOLD'], si=n['SILVER'], b=n['BRONZE'], d=n['DRAFT'], ns=n['NOT STARTED'], t=len(results)),
        "",
        "- GOLD: every stage-3 check passes (full verse set of a named edition; a sourced commentary for every verse) on top of SILVER. Anything less is not GOLD, however close. See docs/data-checklist.md.",
        "- SILVER: BRONZE, and a sourced translation for every served verse.",
        "- BRONZE: every served verse has verified source text; no unsourced layer; validator clean.",
        "- DRAFT: verse text is served but a BRONZE check fails.",
        "- NOT STARTED: nothing served.",
        "- `~` in the expected column: the count is traditional or varies by edition. `n/a`: no edition is named yet.",
        "",
        "| Book | Stage | Served | Expected | Coverage | Verse text | Translation | Commentary sources | Unsourced layers | Next check | Failing checks |",
        "|---|---|---:|---:|---:|---|---|---:|---|---|---|",
    ]
    for r in sorted(results, key=lambda r: (TIERS.index(r["tier"]), r["book_id"])):
        s = r["sourced"]
        exp = "n/a" if r["expected"] is None else f"{'~' if r['approx'] else ''}{r['expected']:,}"
        cov = "n/a" if r["coverage"] is None else f"{r['coverage']:.1f}%"
        tier = r["tier"]
        yn = lambda b: "yes" if b else "no"  # noqa: E731
        fails = ", ".join(r["failing"]) or "none"
        nxt = r["next_check"] or "none (complete)"
        lines.append(f"| {r['book_id']} | {tier} | {r['served']:,} | {exp} | {cov} | {yn(s['verse_text'])} | "
                     f"{yn(s['translation'])} | {s['commentary_sources']} | {yn(s['unsourced_layers'])} | {nxt} | {fails} |")
    lines += ["", "## Rules", ""]
    lines += [f"- `{k}`: {v}" for k, v in RULES.items()]
    return "\n".join(lines) + "\n"


def books_backlog_text(results: list[dict]) -> str:
    """One backlog item per book (docs/backlog-books.md), generated from the data."""
    lines = [
        "# Book backlog (generated)",
        "",
        "Generated by `python3 -I scripts/pipeline/compute_tiers.py`. Do not edit by hand.",
        "One item per book. A book moves up only when every check of the next stage passes; the",
        "checklist is in `docs/data-checklist.md`. Work the books closest to GOLD first (owner, 10 Dec 2026).",
        "",
        "| Item | Book | Stage now | Next check | Served | Expected | Edition the count is based on |",
        "|---|---|---|---|---:|---:|---|",
    ]
    order = sorted(results, key=lambda r: (TIERS.index(r["tier"]), -(r["coverage"] or 0), r["book_id"]))
    for r in order:
        exp = "n/a" if r["expected"] is None else f"{r['expected']:,}"
        nxt = r["next_check"] or "none (GOLD)"
        basis = (r.get("expected_source") or "not named yet").replace("|", "/")
        lines.append(f"| `BOOK-{r['book_id']}` | {r['book_id']} | {r['tier']} | {nxt} | {r['served']:,} | {exp} | {basis} |")
    return "\n".join(lines) + "\n"


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[2])
    ap.add_argument("--check", action="store_true")
    a = ap.parse_args(argv)
    results = compute(a.root)
    files = {a.root / "data" / "manifest.json": manifest_text(a.root, results),
             a.root / "docs" / "PROJECT_STATUS.md": status_text(results),
             a.root / "docs" / "backlog-books.md": books_backlog_text(results)}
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
