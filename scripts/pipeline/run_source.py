#!/usr/bin/env python3
"""Run one source config through the engine (ENG-S4).

    python3 -I scripts/pipeline/run_source.py sources/<source-id>.toml [--check] [--write]

--check    compare with the existing silver file and exit 1 on any difference (default)
--write    overwrite the silver file
--fetch    download missing bronze files first (allow-listed hosts only)
--inspect  print a numbered sample of blocks from each bronze file and exit
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from engine.acquire import acquire, inspect  # noqa: E402
from engine.structure import ROOT, load_config, structure, write_silver  # noqa: E402


def main(argv: list[str]) -> int:
    paths = [a for a in argv if not a.startswith("--")]
    if len(paths) != 1:
        print(__doc__)
        return 2
    cfg = load_config(Path(paths[0]))
    if "--fetch" in argv:
        for line in acquire(cfg):
            print(line)
    if "--inspect" in argv:
        rx = cfg.get("blocks", {}).get("regex", r"<p[^>]*>(.*?)</p>")
        for f in cfg["files"]:
            print(f"== {f['path']}")
            print(inspect(ROOT / f["path"], rx))
        return 0
    recs, stats = structure(cfg)
    for unit, vs in stats["per_unit"].items():
        print(f"unit {unit}: {len(vs)} verses parsed" + (f" ({vs[0]}..{vs[-1]})" if vs else ""))
    for k in ("unmapped", "not_in_gold"):
        if stats[k]:
            print(f"{k}: {stats[k]}")
    print(f"records: {len(recs)}")
    if "--write" in argv:
        print("wrote", write_silver(cfg, recs).relative_to(ROOT))
        if "source" in cfg:
            from engine.report import write_source_and_report

            for x in write_source_and_report(cfg, recs, stats):
                print("wrote", x.relative_to(ROOT))
        return 0
    silver = ROOT / "data/2-silver" / cfg["book"] / "sourced" / f"{cfg['source_id']}.jsonl"
    new = "".join(json.dumps(r, ensure_ascii=False) + "\n" for r in recs)
    old = silver.read_text(encoding="utf8") if silver.exists() else ""
    if new == old:
        print("check: identical to", silver.relative_to(ROOT))
        return 0
    print("check: DIFFERS from", silver.relative_to(ROOT))
    return 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
