"""Print fresh-eyes findings and decisions from the synthesis map, whole, without reading the map whole.

Usage, from the project folder:
  python3 -I work/build/scripts/apply/fe_find.py FE2-09 FE13-07      one or more findings, every field
  python3 -I work/build/scripts/apply/fe_find.py B15                 a decision: its row, then each member finding
  python3 -I work/build/scripts/apply/fe_find.py --short B12 B14     ids, outcome and note only

The map is work/handoffs/fresh-eyes/20261209_Synthesis-Map.json. A finding's `elevation` cell is the specification, with
three later layers that govern where they differ: the creative director's verdict for the decision
(20261209_CD-Synthesis-Review.md, section 3), the editor's repairs to proposed words (20261209_Editor-Notes.md, section 2),
and Dustin's answers (DR-465 to DR-473 in the decision log).
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
M = json.loads((ROOT / "work/handoffs/fresh-eyes/20261209_Synthesis-Map.json").read_text(encoding="utf-8"))
FIELDS = ("where", "meets", "elevation", "criteria", "evidence", "class_text", "cost", "note")


def finding(i, short):
    v = M["findings"].get(i)
    if v is None:
        print(f"## {i}: not in the map")
        return
    print(f"## {i}  [outcome {v['outcome']}, decision {v['bundle']}, priority {v['priority']}, class {v['class']}]")
    for k in (("note",) if short else FIELDS):
        print(f"**{k}**: {v.get(k)}")
    print()


if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    short = "--short" in sys.argv
    if not args:
        sys.exit(__doc__)
    for a in args:
        if a in M["bundles"]:
            b = M["bundles"][a]
            print(f"# {a}: {b['title']}\n**names**: {b['names']}\n**recommendation**: {b['recommendation']}\n**members**: {', '.join(b['members'])}\n")
            for i in b["members"]:
                finding(i, short)
        else:
            finding(a, short)
