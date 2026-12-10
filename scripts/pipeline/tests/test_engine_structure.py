"""ENG-S4: the config-driven engine must reproduce the hand-written parsers' silver output byte for byte."""
import json
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from engine.structure import ROOT, ConfigError, load_config, split_verses, structure  # noqa: E402

CONFIGS = sorted((ROOT / "sources").glob("*.toml"))


@pytest.mark.parametrize("cfg_path", CONFIGS, ids=[p.stem for p in CONFIGS])
def test_config_reproduces_silver(cfg_path):
    cfg = load_config(cfg_path)
    recs, stats = structure(cfg)
    silver = ROOT / "data/2-silver" / cfg["book"] / "sourced" / f"{cfg['source_id']}.jsonl"
    expected = silver.read_text(encoding="utf8")
    got = "".join(json.dumps(r, ensure_ascii=False) + "\n" for r in recs)
    assert got == expected
    assert not stats["not_in_gold"]


def _cfg(**verse):
    return {"verse": {"start": r"^(\d+)\. (.*)$", **verse}, "blocks": {"regex": r"<p>(.*?)</p>"}}


def test_append_all_blocks_by_default():
    out = split_verses("<p>1. one</p><p>more</p><p>2. two</p>", _cfg())
    assert {k: v["text"] for k, v in out.items()} == {1: "one more", 2: "two"}


def test_sequential_ignores_out_of_order_numbers():
    out = split_verses("<p>1. one</p><p>5. a footnote</p><p>2. two</p>", _cfg(sequential=True, continuation="^[a-z]"))
    assert sorted(out) == [1, 2]


def test_continuation_limit_then_stop():
    html = "<p>1. one</p><p>cont</p><p>also lower</p><p>Note by translator</p>"
    out = split_verses(html, _cfg(continuation="^[a-z]", max_continuations=1))
    assert out[1]["text"] == "one cont"


def test_skip_rules():
    cfg = _cfg()
    cfg["skip"] = [{"clean_fullmatch": r"p\. \d+"}]
    out = split_verses("<p>1. one</p><p>p. 12</p><p>two</p>", cfg)
    assert out[1]["text"] == "one two"


def test_unknown_clean_step_is_an_error():
    cfg = _cfg()
    cfg["clean"] = {"steps": ["nope"]}
    with pytest.raises(ConfigError):
        split_verses("<p>1. x</p>", cfg)


def test_missing_section_is_an_error(tmp_path):
    p = tmp_path / "x.toml"
    p.write_text('source_id = "x"\nbook = "b"\n')
    with pytest.raises(ConfigError):
        load_config(p)
