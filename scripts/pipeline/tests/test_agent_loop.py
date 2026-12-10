"""ENG-LOOP harness parts that do not need a model."""
import sys
import tomllib
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "agent"))
import run as agent  # noqa: E402


def test_schema_rejects_regex_in_slice_and_bad_verse_start():
    p = agent.schema_problems({"slice": {"start": "<p[^>]*>"}, "verse": {"start": "(\\d+)"}})
    assert any("literal substring" in x for x in p) and any("2 groups" in x for x in p)


def test_schema_accepts_good_answer():
    assert agent.schema_problems({"slice": {"start": "<h1>X</h1>"}, "verse": {"start": r"^(\d+)\. (.*)$"}}) == []


def test_dump_toml_round_trips():
    cfg = {"source_id": "x", "book": "b", "files": [{"path": "p", "unit": 1}],
           "verse": {"start": r"^(\d+)\. (.*)$", "sequential": True},
           "mapping": {"type": "cumulative", "counts": {"1": 9}, "id_template": "b_1_{seq}"},
           "skip": [{"clean_contains": "it's"}]}
    assert tomllib.loads(agent.dump_toml(cfg)) == cfg


def test_auto_mapping_finds_kena_cumulative():
    stub = tomllib.loads((agent.ROOT / "sources/kena-muller-1879-en.toml").read_text(encoding="utf8"))
    m = agent.auto_mapping(stub, {"1": 9, "2": 5, "3": 12, "4": 9})
    assert m["type"] == "cumulative"
