#!/usr/bin/env python3
"""Single source of project status (STATUS-001).

The UI, the README and docs/PROJECT_STATUS.md all read the same facts from data/project-status.json.
That file changes ONLY at a milestone, so it is never regenerated on every data edit:

    python3 -I scripts/pipeline/project_status.py --milestone "M1 R0 security and live fixes deployed"

Without --milestone the script refuses to write. `--check` (used by CI) does not change anything:
it verifies that the JSON has the right shape and that docs/PROJECT_STATUS.md is the rendering of it.

Facts are read from: package.json (version), data/manifest.json (book stages, from compute_tiers.py),
lib/vedic-labs-registry.ts (labs), docs/backlog.md (backlog counts), data/sources (source registry).
Standard library only.
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import re
import sys
from collections import Counter
from pathlib import Path

SCHEMA = 1
STAGES = ("GOLD", "SILVER", "BRONZE", "DRAFT", "NOT STARTED")


def read_json(p: Path, default):
    return json.loads(p.read_text(encoding="utf-8")) if p.exists() else default


def books_facts(root: Path) -> dict:
    m = read_json(root / "data" / "manifest.json", {"books": []})["books"]
    by_stage = {s: 0 for s in STAGES}
    gold, verses_served, verses_verified, gold_verses = [], 0, 0, 0
    stage_verses = {k: 0 for k in STAGES}
    for b in m:
        st = b.get("status", "NOT STARTED")
        by_stage[st] = by_stage.get(st, 0) + 1
        served = int(b.get("served_verses") or 0)
        verses_served += served
        if st in ("GOLD", "SILVER", "BRONZE"):
            verses_verified += served
        stage_verses[st] = stage_verses.get(st, 0) + served
        if st == "GOLD":
            gold.append(b["book_id"])
            gold_verses += served
    return {"total": len(m), "by_stage": by_stage, "stage_verses": stage_verses, "gold": gold,
            "gold_verses": gold_verses,
            "verses_served": verses_served, "verses_verified": verses_verified}


def labs_count(root: Path) -> int:
    src = (root / "lib" / "vedic-labs-registry.ts").read_text(encoding="utf-8")
    body = src[src.index("VEDIC_LABS_REGISTRY"):]
    return len(re.findall(r"\bid:\s*['\"][^'\"]+['\"]", body))


BACKLOG_ROW = re.compile(r"^\| `([A-Z0-9][A-Z0-9-]*)` \|([^|]*)\|\s*([^|]*)\|\s*([^|]*)\|")


def backlog_facts(root: Path) -> dict:
    seen: dict[str, str] = {}
    for line in (root / "docs" / "backlog.md").read_text(encoding="utf-8").splitlines():
        m = BACKLOG_ROW.match(line)
        if m and m.group(1) not in seen:
            seen[m.group(1)] = m.group(4).strip()
    buckets = Counter()
    for status in seen.values():
        s = status.lower()
        if s.startswith(("done", "data fixed")):
            buckets["done"] += 1
        elif s.startswith(("fix ready", "fix in", "in pr", "partly done", "partly fixed", "in branch", "in progress", "started", "fixed in")):
            buckets["in_branch"] += 1
        elif s.startswith("blocked") or "blocked by" in s:
            buckets["blocked"] += 1
        elif s.startswith("not started") or s.startswith("decided") or s == "":
            buckets["open"] += 1
        else:
            buckets["other"] += 1
    return {"items": len(seen), "done": buckets["done"], "in_branch": buckets["in_branch"],
            "blocked": buckets["blocked"], "open": buckets["open"], "other": buckets["other"]}


def sources_facts(root: Path) -> dict:
    d = root / "data" / "sources"
    active = sorted(p.stem for p in d.glob("*.json")) if d.is_dir() else []
    refused = sorted(p.stem for p in (d / "not-allowed").glob("*.json")) if (d / "not-allowed").is_dir() else []
    return {"active": len(active), "refused": len(refused)}


def build(root: Path, milestone: str | None, as_of: str | None) -> dict:
    version = read_json(root / "package.json", {}).get("version", "unknown")
    return {
        "schema": SCHEMA,
        "as_of": as_of or "",
        "milestone": milestone or "",
        "version": version,
        "books": books_facts(root),
        "labs": {"count": labs_count(root)},
        "backlog": backlog_facts(root),
        "sources": sources_facts(root),
    }


def render_md(s: dict) -> str:
    b, bl, so = s["books"], s["backlog"], s["sources"]
    st = b["by_stage"]
    lines = [
        "# Project status",
        "",
        "> Generated from `data/project-status.json` by `scripts/pipeline/project_status.py`. Do not edit by hand.",
        "> **Updated only at milestones**, never on every commit. Run with `--milestone \"<name>\"` when a milestone is reached.",
        "",
        f"- Milestone: **{s['milestone'] or 'none yet'}**",
        f"- As of: **{s['as_of'] or 'not set'}**",
        f"- Version: **{s['version']}**",
        "",
        "## Books (stage from the data, see docs/data-checklist.md)",
        "",
        f"- Books: **{b['total']}**. GOLD: **{st.get('GOLD', 0)}**. SILVER: **{st.get('SILVER', 0)}**. BRONZE: **{st.get('BRONZE', 0)}**. DRAFT: **{st.get('DRAFT', 0)}**. NOT STARTED: **{st.get('NOT STARTED', 0)}**.",
        f"- Verses served: **{b['verses_served']:,}**. Of those, verified (BRONZE or better): **{b['verses_verified']:,}**. In GOLD books: **{b['gold_verses']:,}**.",
        f"- GOLD books: {', '.join(b['gold']) if b['gold'] else 'none yet'}.",
        "",
        "## Labs",
        "",
        f"- Vedic Labs in the registry: **{s['labs']['count']}** (lib/vedic-labs-registry.ts).",
        "",
        "## Backlog (docs/backlog.md register)",
        "",
        f"- Items: **{bl['items']}**. Done: **{bl['done']}**. Fixed on a branch, awaiting deploy: **{bl['in_branch']}**. Open: **{bl['open']}**. Blocked: **{bl['blocked']}**. Other: **{bl['other']}**.",
        "",
        "## Sources",
        "",
        f"- Active source records: **{so['active']}**. Refused by licence policy (not-allowed): **{so['refused']}**.",
        "",
    ]
    return "\n".join(lines)


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[2])
    ap.add_argument("--milestone", help="name of the milestone reached; required to write")
    ap.add_argument("--check", action="store_true", help="verify shape and that the markdown renders from the JSON")
    a = ap.parse_args(argv)
    root = a.root
    json_path = root / "data" / "project-status.json"
    md_path = root / "docs" / "PROJECT_STATUS.md"

    if a.check:
        s = read_json(json_path, None)
        if s is None:
            print("data/project-status.json is missing. Run with --milestone to create it.")
            return 1
        problems = [k for k in ("schema", "as_of", "milestone", "version", "books", "labs", "backlog", "sources") if k not in s]
        if s.get("schema") != SCHEMA:
            problems.append("schema")
        if not s.get("as_of") or not s.get("milestone"):
            problems.append("as_of/milestone not set")
        if problems:
            print("project status invalid: " + ", ".join(problems))
            return 1
        if not md_path.exists() or md_path.read_text(encoding="utf-8") != render_md(s):
            print("docs/PROJECT_STATUS.md is not the rendering of data/project-status.json")
            return 1
        print(f"project status OK: milestone '{s['milestone']}' as of {s['as_of']}")
        return 0

    if not a.milestone:
        print("Refusing to write: pass --milestone \"<name>\". This file changes only at milestones (STATUS-001).")
        return 2
    s = build(root, a.milestone, dt.date.today().isoformat())
    json_path.parent.mkdir(parents=True, exist_ok=True)
    json_path.write_text(json.dumps(s, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    md_path.write_text(render_md(s), encoding="utf-8")
    print(f"wrote data/project-status.json and docs/PROJECT_STATUS.md for milestone '{a.milestone}'")
    return 0


if __name__ == "__main__":
    sys.exit(main())
