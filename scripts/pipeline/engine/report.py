"""S2/S8 outputs for an engine-built source: data/sources/<id>.json (from the config's [source] table) and a report."""
from __future__ import annotations

import json
import random
from pathlib import Path

from .structure import ROOT, gold_ids


def write_source_and_report(cfg: dict, recs: list[dict], stats: dict, root: Path = ROOT) -> tuple[Path, Path]:
    src_meta = cfg.get("source", {})
    sid, book = cfg["source_id"], cfg["book"]
    ids = gold_ids(cfg, root)
    got = {r["verse_id"] for r in recs}
    sf = (root / cfg["files"][0]["path"]).parent / "SOURCE_FILES.txt"
    retrieved = sf.read_text(encoding="utf8").splitlines()[1].split("\t")[1] if sf.exists() else ""
    rec0 = cfg["record"]
    src = {"source_id": sid, "book": book, "kind": rec0["kind"], "lang": rec0["lang"], "author": rec0["author_name"],
           "work": rec0["work"], "edition": rec0["edition"],
           "translator_or_editor": src_meta.get("translator_or_editor", rec0["author_name"]), "year": rec0["year"],
           "licence": rec0["licence"], "licence_evidence": src_meta.get("licence_evidence", ""),
           "urls": [f.get("url", "") for f in cfg["files"]], "retrieved_at": retrieved,
           "parser": f"sources/{sid}.toml (scripts/pipeline/run_source.py)",
           "coverage": {"expected": len(ids), "records": len(recs),
                        "gaps": [{"verse_id": v, "reason": src_meta.get("gap_reason", "no text in this source")} for v in sorted(ids - got)]}}
    sp = root / "data/sources" / f"{sid}.json"
    sp.write_text(json.dumps(src, ensure_ascii=False, indent=2) + "\n", encoding="utf8")
    sample = random.Random(20261211).sample(recs, min(10, len(recs)))
    lines = [f"# {sid}: ingest report", "", f"Built by the engine from `sources/{sid}.toml`.", "",
             f"Records: {len(recs)}; gold ids covered: {len(got & ids)}/{len(ids)}.", "",
             "## Per unit", ""] + [f"- unit {u}: {len(v)} verses parsed" for u, v in stats["per_unit"].items()]
    if stats["unmapped"]:
        lines += ["", f"Source verses with no gold id: {stats['unmapped']}"]
    lines += ["", "## Licence evidence", "", src["licence_evidence"], "", "## Notes", "", src_meta.get("notes", ""), "",
              "## 10 random records (seed 20261211)", "", "verse_id | first 200 chars | source_ref", "---|---|---"]
    lines += [f"{r['verse_id']} | {r['text'][:200].replace('|', '/')} | {r['source_ref']}" for r in sample]
    rp = root / "data/sources/reports" / f"{sid}.md"
    rp.write_text("\n".join(lines) + "\n", encoding="utf8")
    return sp, rp
