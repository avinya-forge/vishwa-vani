import json

import validate_sourced as vs


def errs(rep):
    return "\n".join(rep.errors)


def rewrite_lines(path, fn):
    recs = [json.loads(l) for l in path.read_text(encoding="utf-8").splitlines()]
    recs = fn(recs)
    path.write_text("\n".join(json.dumps(r, ensure_ascii=False) for r in recs) + "\n", encoding="utf-8")


def test_fixture_passes_with_warnings(root):
    rep = vs.validate(root)
    assert rep.errors == []
    assert rep.stats["tiny-en-1900"].records == 3
    assert rep.stats["tiny-sa-text"].verse_text_match == (2, 3)  # 2_1 differs on purpose
    assert any("verse_text differs" in w for w in rep.warnings)


def test_zero_sources_passes(tmp_path):
    (tmp_path / "data" / "3-gold" / "b").mkdir(parents=True)
    rep = vs.validate(tmp_path)
    assert rep.errors == [] and rep.stats == {}
    assert vs.main(["--root", str(tmp_path)]) == 0


def test_unknown_verse_id(root):
    p = root / "data/2-silver/tiny-book/sourced/tiny-en-1900.jsonl"
    rewrite_lines(p, lambda r: r[:-1] + [{**r[-1], "verse_id": "tiny-book_9_9"}])
    assert "not found in gold" in errs(vs.validate(root))


def test_duplicate_verse_source(root):
    p = root / "data/2-silver/tiny-book/sourced/tiny-en-1900.jsonl"
    rewrite_lines(p, lambda r: r + [{**r[0], "text": "Another."}])
    e = errs(vs.validate(root))
    assert "duplicate (verse_id, source_id)" in e and "coverage.records" in e


def test_identical_text_across_verses(root):
    p = root / "data/2-silver/tiny-book/sourced/tiny-en-1900.jsonl"
    rewrite_lines(p, lambda r: [{**x, "text": "Same."} for x in r])
    assert "identical text" in errs(vs.validate(root))


def test_missing_source_file(root):
    (root / "data/sources/tiny-en-1900.json").unlink()
    assert "no data/sources/tiny-en-1900.json" in errs(vs.validate(root))


def test_schema_errors(root):
    p = root / "data/2-silver/tiny-book/sourced/tiny-en-1900.jsonl"
    rewrite_lines(p, lambda r: [{k: v for k, v in r[0].items() if k != "source_ref"}] + r[1:])
    assert "missing field 'source_ref'" in errs(vs.validate(root))
    s = root / "data/sources/tiny-en-1900.json"
    d = json.loads(s.read_text(encoding="utf-8"))
    d["licence"] = "not-allowed"
    d["kind"] = "poem"
    s.write_text(json.dumps(d), encoding="utf-8")
    e = errs(vs.validate(root))
    assert "not-allowed" in e and "kind 'poem'" in e


def test_book_filter_and_exit_code(root):
    assert vs.main(["--root", str(root), "--book", "tiny-book"]) == 0
    assert vs.main(["--root", str(root), "--book", "other"]) == 0
    (root / "data/sources/tiny-en-1900.json").unlink()
    assert vs.main(["--root", str(root)]) == 1


def test_missing_verses_warn_per_chapter(root):
    p = root / "data/2-silver/tiny-book/sourced/tiny-sa-comm.jsonl"
    rewrite_lines(p, lambda r: r[:1])
    rep = vs.validate(root)
    assert any("ch2: 1/1" in w for w in rep.warnings)


def test_norm_devanagari():
    assert vs.norm_devanagari("सञ्जय उवाच ।। १ ॥") == vs.norm_devanagari("सञ्जय उवाच")
