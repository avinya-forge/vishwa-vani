"""Tests for compute_tiers.py (TIER-001). Each test builds a tiny repository in tmp_path."""
import json
from pathlib import Path

import compute_tiers as ct

SA = "धर्मक्षेत्रे कुरुक्षेत्रे"


def write(p, obj):
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(obj, ensure_ascii=False, indent=2), encoding="utf-8")


def make_root(tmp_path, books):
    """books: {book_id: dict(verses=int, sourced=bool, layers_unsourced=bool, expected=int|None, extra=[...])}"""
    root = tmp_path / "repo"
    manifest = {"version": "t", "note": "", "books": []}
    expected = {}
    for book, o in books.items():
        manifest["books"].append({"book_id": book, "status": "GOLD", "total_verses": o["verses"], "completeness_score": 100})
        expected[book] = {"expected": o.get("expected"), "approx": False, "source": "test"}
        verses = []
        for i in range(1, o["verses"] + 1):
            v = {"id": f"{book}_1_{i}", "chapter": 1, "verse": i, "original": SA, "transliteration": "t"}
            if o.get("layers_unsourced"):
                v["layers"] = [{"author": "x", "lang": "en", "type": "commentary", "content": "c"}]
            elif o.get("sourced"):
                v["layers"] = []
            verses.append(v)
        write(root / "data" / "3-gold" / book / f"{book}-chapter-1.json", verses)
        if o.get("sourced"):
            recs = {"verse_text": [], "translation": [], "commentary": []}
            for kind in recs:
                if kind == "commentary" and o.get("no_commentary"):
                    continue
                for i in range(1, o["verses"] + 1 - (1 if kind == "translation" and o.get("skip_translation") else 0)):
                    recs[kind].append({
                        "verse_id": f"{book}_1_{i}", "source_id": f"{book}-{kind}", "kind": kind,
                        "lang": "sa" if kind == "verse_text" else "en", "author": "a", "author_name": "A", "work": "w",
                        "edition": "e", "year": 1900, "licence": "public-domain", "source_ref": "p",
                        "text": SA if kind == "verse_text" else f"t{i}", "review": "sampled"})
            for kind, rs in recs.items():
                if rs:
                    write(root / "data" / "sources" / f"{book}-{kind}.json", {
                        "source_id": f"{book}-{kind}", "book": book, "kind": kind, "lang": rs[0]["lang"], "author": "a",
                        "work": "w", "edition": "e", "translator_or_editor": "t", "year": 1900, "licence": "public-domain",
                        "licence_evidence": "test", "urls": ["u"], "retrieved_at": "2026-01-01", "parser": "p",
                        "coverage": {"expected": len(rs), "records": len(rs), "gaps": []}})
                    d = root / "data" / "2-silver" / book / "sourced"
                    d.mkdir(parents=True, exist_ok=True)
                    (d / f"{book}-{kind}.jsonl").write_text("\n".join(json.dumps(r, ensure_ascii=False) for r in rs) + "\n", encoding="utf-8")
    write(root / "data" / "manifest.json", manifest)
    write(root / "data" / "quality" / "expected-verses.json", {"books": expected})
    signed = {b: {"checked_by": "Tester", "date": "2026-12-13", "items": {k: True for k in ct.MANUAL_ITEMS}}
              for b, o in books.items() if o.get("signed")}
    write(root / "data" / "quality" / "signoff.json", {"books": signed})
    return root


def auto_failing(r):
    """Failing checks a script can decide. manual_signoff is tested on its own."""
    return [x for x in r["failing"] if x != "manual_signoff"]


def by_id(root):
    return {r["book_id"]: r for r in ct.compute(root)}


def test_unsourced_book_is_draft(tmp_path):
    r = by_id(make_root(tmp_path, {"a": {"verses": 3, "expected": 10, "layers_unsourced": True}}))["a"]
    assert r["tier"] == "DRAFT" and r["next_check"] == "BRONZE: verse_text_sourced"
    assert r["coverage"] == 30.0
    assert "no_unsourced_layer" in r["failing"] and "edition_complete" in r["failing"]


def test_book_with_no_verses_is_not_started(tmp_path):
    root = make_root(tmp_path, {"a": {"verses": 0, "expected": 5}})
    assert by_id(root)["a"]["tier"] == "NOT STARTED"


def test_complete_sourced_book_is_gold_only_with_signoff(tmp_path):
    r = by_id(make_root(tmp_path, {"a": {"verses": 3, "expected": 3, "sourced": True, "signed": True}}))["a"]
    assert r["failing"] == [] and r["tier"] == "GOLD"


def test_complete_book_without_signoff_is_silver(tmp_path):
    """Owner rule (13 Dec 2026): the manual checklist is part of GOLD, not optional."""
    r = by_id(make_root(tmp_path, {"a": {"verses": 3, "expected": 3, "sourced": True}}))["a"]
    assert r["tier"] == "SILVER" and r["failing"] == ["manual_signoff"]
    assert r["next_check"] == "GOLD: manual_signoff"


def test_partial_signoff_is_not_enough(tmp_path):
    root = make_root(tmp_path, {"a": {"verses": 3, "expected": 3, "sourced": True}})
    items = {k: True for k in ct.MANUAL_ITEMS[:-1]}
    write(root / "data" / "quality" / "signoff.json", {"books": {"a": {"checked_by": "T", "date": "2026-12-13", "items": items}}})
    assert by_id(root)["a"]["tier"] == "SILVER"


def test_missing_translation_verse_fails_rule(tmp_path):
    r = by_id(make_root(tmp_path, {"a": {"verses": 3, "expected": 3, "sourced": True, "skip_translation": True}}))["a"]
    # Stage 2 (SILVER) is blocked; the book stays at BRONZE, the stage it passed.
    assert auto_failing(r) == ["translation_sourced"] and r["tier"] == "BRONZE"
    assert r["next_check"] == "SILVER: translation_sourced"


def test_no_commentary_fails_rule(tmp_path):
    r = by_id(make_root(tmp_path, {"a": {"verses": 3, "expected": 3, "sourced": True, "no_commentary": True}}))["a"]
    assert auto_failing(r) == ["commentary_sourced"]


def test_unknown_edition_size_blocks_gold(tmp_path):
    r = by_id(make_root(tmp_path, {"a": {"verses": 3, "expected": None, "sourced": True}}))["a"]
    assert r["coverage"] is None and auto_failing(r) == ["edition_complete"] and r["tier"] == "SILVER"


def test_verse_text_mismatch_fails_rule(tmp_path):
    root = make_root(tmp_path, {"a": {"verses": 2, "expected": 2, "sourced": True}})
    f = root / "data" / "3-gold" / "a" / "a-chapter-1.json"
    verses = json.loads(f.read_text(encoding="utf-8"))
    verses[0]["original"] = "अन्यत्"
    write(f, verses)
    assert auto_failing(by_id(root)["a"]) == ["verse_text_sourced"]


def test_partial_commentary_is_not_gold(tmp_path):
    """Owner rule (13 Dec 2026): GOLD needs a sourced commentary for every verse, not just one source."""
    root = make_root(tmp_path, {"a": {"verses": 3, "expected": 3, "sourced": True}})
    recs = root / "data" / "2-silver" / "a" / "sourced" / "a-commentary.jsonl"
    rows = [json.loads(x) for x in recs.read_text(encoding="utf-8").splitlines() if x.strip()]
    recs.write_text("\n".join(json.dumps(r, ensure_ascii=False) for r in rows[:2]) + "\n", encoding="utf-8")
    r = by_id(root)["a"]
    # Not GOLD. Dropping records also trips the validator (expected count), so the book may sit lower.
    assert r["tier"] != "GOLD" and "commentary_sourced" in r["failing"]


def test_no_override_file_can_raise_a_book(tmp_path):
    root = make_root(tmp_path, {"a": {"verses": 3, "expected": 3, "sourced": True, "no_commentary": True}})
    write(root / "data" / "quality" / "tier-overrides.json", {"books": {"a": {"tier": "GOLD", "reason": "owner"}}})
    assert by_id(root)["a"]["tier"] == "SILVER"


def test_manifest_drops_completeness_score_and_sets_fields(tmp_path):
    root = make_root(tmp_path, {"a": {"verses": 3, "expected": 6, "layers_unsourced": True}})
    b = json.loads(ct.manifest_text(root, ct.compute(root)))["books"][0]
    assert "completeness_score" not in b and "total_verses" not in b
    assert (b["status"], b["served_verses"], b["expected_verses"], b["coverage"]) == ("DRAFT", 3, 6, 50.0)


def test_check_mode(tmp_path, capsys):
    root = make_root(tmp_path, {"a": {"verses": 3, "expected": 3, "layers_unsourced": True}})
    assert ct.main(["--root", str(root), "--check"]) == 1  # manifest still says GOLD, no PROJECT_STATUS
    assert ct.main(["--root", str(root)]) == 0
    assert ct.main(["--root", str(root), "--check"]) == 0
    m = json.loads((root / "data" / "manifest.json").read_text(encoding="utf-8"))
    m["books"][0]["status"] = "GOLD"
    write(root / "data" / "manifest.json", m)
    assert ct.main(["--root", str(root), "--check"]) == 1


def test_repository_manifest_is_current():
    """The committed manifest and PROJECT_STATUS.md match the data (same check as CI)."""
    assert ct.main(["--check"]) == 0


def test_checklist_doc_names_every_rule_and_manual_item():
    """docs/data-checklist.md must list each rule and manual item the code checks."""
    doc = (Path(__file__).resolve().parents[3] / "docs" / "data-checklist.md").read_text(encoding="utf-8")
    for rule in ct.RULES:
        assert f"`{rule}`" in doc, rule
    for item in ct.MANUAL_ITEMS:
        assert f"`{item}`" in doc, item
