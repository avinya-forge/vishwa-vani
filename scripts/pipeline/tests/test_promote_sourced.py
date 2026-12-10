import json

import promote_sourced as ps


def shard(root, name):
    return json.loads((root / "data/3-gold/tiny-book" / name).read_text(encoding="utf-8"))


def test_promote_replaces_layers(root, capsys):
    assert ps.main(["--root", str(root), "--book", "tiny-book"]) == 0
    v = shard(root, "tiny-book-chapter-1.json")[0]
    assert [l["type"] for l in v["layers"]] == ["translation", "commentary"]
    t = v["layers"][0]
    assert t["content"] == "First translation." and t["author_label"] == "Work tiny-en-1900"
    assert t["source"] == {"source_id": "tiny-en-1900", "work": "Work tiny-en-1900", "edition": "Ed 1900",
                           "translator_or_editor": "T. Translator", "year": 1900, "licence": "public-domain",
                           "source_ref": "p. 1"}
    assert t["review"] == "sampled" and v["layers"][1]["covers"] == ["tiny-book_1_1"]
    assert v["translation"] == "First translation."
    assert v["meaning"] == "" and "commentaries" not in v
    assert v["ai_metadata"]["stats"]["layers_count"] == 2
    assert "fake" not in json.dumps(v["layers"])
    assert v["original"].startswith("धर्म")  # untouched
    v2 = shard(root, "tiny-book-chapter-1.json")[1]
    assert [l["type"] for l in v2["layers"]] == ["translation"]  # verse_text records never become layers
    assert "before" in capsys.readouterr().out


def test_idempotent_and_format(root):
    ps.promote(root, "tiny-book")
    files = sorted((root / "data/3-gold/tiny-book").glob("*chapter*.json"))
    first = [f.read_bytes() for f in files]
    ps.promote(root, "tiny-book")
    assert first == [f.read_bytes() for f in files]
    assert not first[0].endswith(b"\n") and first[0].startswith(b"[\n  {")
    assert "धर्म".encode() in first[0]  # ensure_ascii=False
    assert (root / "data/3-gold/tiny-book/book.meta.json").read_text() == '{"license_type": "public-domain"}'


def test_dry_run_writes_nothing(root, capsys):
    before = {f: f.read_bytes() for f in (root / "data/3-gold/tiny-book").glob("*.json")}
    assert ps.main(["--root", str(root), "--book", "tiny-book", "--dry-run"]) == 0
    assert before == {f: f.read_bytes() for f in before}
    assert "DRY RUN" in capsys.readouterr().out


def test_no_sources_is_noop(tmp_path, capsys):
    (tmp_path / "data/3-gold/b").mkdir(parents=True)
    assert ps.main(["--root", str(tmp_path), "--book", "b"]) == 0
    assert "nothing to promote" in capsys.readouterr().out


def test_refuses_on_validation_errors(root):
    (root / "data/sources/tiny-en-1900.json").unlink()
    before = (root / "data/3-gold/tiny-book/tiny-book-chapter-1.json").read_bytes()
    assert ps.main(["--root", str(root), "--book", "tiny-book"]) == 1
    assert (root / "data/3-gold/tiny-book/tiny-book-chapter-1.json").read_bytes() == before


def test_no_english_translation_leaves_empty(root):
    (root / "data/2-silver/tiny-book/sourced/tiny-en-1900.jsonl").unlink()
    (root / "data/sources/tiny-en-1900.json").unlink()
    assert ps.promote(root, "tiny-book") == 0
    v = shard(root, "tiny-book-chapter-1.json")[0]
    assert v["translation"] == "" and [l["type"] for l in v["layers"]] == ["commentary"]


def test_promote_verse_clears_unsourced_meanings():
    from promote_sourced import promote_verse
    v = {"id": "b_1_1", "meaning": "A generated explanation.", "meaning_hi": "x", "layers": []}
    out = promote_verse(v, [])
    assert out["meaning"] == "" and out["meaning_hi"] == ""
