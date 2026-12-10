import json

import build_registry as br


def test_registry_sorted_and_deterministic(root):
    first = br.build(root)
    assert first == br.build(root)
    reg = json.loads(first)
    assert reg["count"] == 3
    assert [s["source_id"] for s in reg["sources"]] == ["tiny-sa-comm", "tiny-en-1900", "tiny-sa-text"]  # kind order
    assert reg["books"] == {"tiny-book": ["tiny-sa-comm", "tiny-en-1900", "tiny-sa-text"]}


def test_main_writes_and_check(root):
    assert br.main(["--root", str(root), "--check"]) == 1
    assert br.main(["--root", str(root)]) == 0
    assert br.main(["--root", str(root), "--check"]) == 0
    assert (root / "data/sources/registry.json").read_text(encoding="utf-8").endswith("\n")
    # registry.json itself is not a source
    assert json.loads(br.build(root))["count"] == 3


def test_empty(tmp_path):
    assert json.loads(br.build(tmp_path))["sources"] == []
