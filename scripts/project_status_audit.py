#!/usr/bin/env python3
"""Read-only summary of the project status (STATUS-001).

This script no longer writes docs/PROJECT_STATUS.md or .status. The status file is written only at
milestones by scripts/pipeline/project_status.py --milestone "<name>". This prints the current summary
so pipeline runs can show it.
"""
import json
import sys
from pathlib import Path

root = Path(__file__).resolve().parents[1]
path = root / "data" / "project-status.json"
if not path.exists():
    print("data/project-status.json is missing; run scripts/pipeline/project_status.py --milestone \"<name>\"")
    sys.exit(0)
s = json.loads(path.read_text(encoding="utf-8"))
b, bl = s["books"], s["backlog"]
print(f"Status as of {s['as_of']} ({s['milestone']}): books {b['total']}, GOLD {b['by_stage'].get('GOLD', 0)}, "
      f"SILVER {b['by_stage'].get('SILVER', 0)}, DRAFT {b['by_stage'].get('DRAFT', 0)}; backlog items {bl['items']}, "
      f"done {bl['done']}, open {bl['open']}")
