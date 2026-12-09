"""Gate 4: the deferred fixes register's rows still standing, grouped by where each goes.

Run from oath-and-action-v6-brand-guide/:
  python3 -I work/build/scripts/phase-4/gate_4_register.py [--out JSON] [--list GROUP]

How it reads the register (work/ledger/20261116_Deferred-Fixes-Register.md), in document order:
- A row of a seven-column table (Code, Source, Where, What is wrong, Suggested fix, Why not made, Status) is an item.
- A row of a three-column outcomes table (Code, Outcome, Status) updates the nearest earlier item with each code it
  names (a cell may name several, split on commas and "and"). A later item with the same code, "(update)" or
  "(part)" stripped, replaces the earlier one.
- An item's last status decides its group. A status that sent an item to a board Dustin has answered, or to a pass
  that has run, puts it in its own group: the answer or the pass governs, and the row was never marked; Phase 5's
  sort writes each one's outcome back from the decision log (DR-454). The grouping reads words in the status; a status that names a chat or
  board already past, with no later outcome, is counted as "named a past step", for the finishing pass to read.
Codes repeat across phases, so matching an outcome to the nearest earlier item is a heuristic; the counts are the
script's reading, and every row stays in the register as written.
"""
import argparse
import json
import re
from collections import OrderedDict

REG = "work/ledger/20261116_Deferred-Fixes-Register.md"
SKIP_FIRST = {"Code", "Field", "Part", "#"}
PAST = re.compile(r"\b(chat 1[0-6][a-d]?|chat [1-9][a-d]?|board [1-3]|Phase 4 board [1-3]|the apply pass|round [0-5]|"
                  r"the fix pass|this pass|the second pass|chat 14b's fix pass|chat 14's fix pass|Gate 3)\b", re.I)


def cells(line):
    return [c.strip() for c in line.strip().strip("|").split("|")]


def codes_of(cell):
    cell = re.sub(r"\((part|update)\)", "", cell)
    out = []
    for part in re.split(r",| and ", cell):
        p = part.strip().strip("`*")
        if p:
            out.append(p)
    return out


def norm(code):
    return re.sub(r"\s*\((update|part)\)\s*", "", code).strip().strip("`*")


def group(status):
    s = status.lower()
    if s.startswith(("closed", "answered", "withdrawn", "approved and applied", "fixed", "made")):
        return "closed"
    if "gate 4" in s:
        return "Gate 4 board, by name"
    if "relaunch" in s:
        return "Relaunch checklist"
    if "v7.1" in s or "atlas's next version" in s:
        return "Atlas V7.1 issue list"
    if "phase 5" in s or "finishing pass" in s or "release check" in s:
        return "Phase 5, named"
    if (re.search(r"\b(board [1-3]|gate 3|the apply pass|fix pass|for dustin to weigh)\b", s)
            and not s.startswith("open")):
        return "Put to Dustin at a past board or sent to a past pass; its answer governs, the row not yet marked"
    if s.startswith(("held for dustin", "for dustin", "dustin's choice")):
        return "Held for Dustin's word"
    if s.startswith(("set aside", "declined")):
        return "Set aside or declined: the finishing pass weighs them"
    if s.startswith(("not tested",)):
        return "Not tested: Phase 5's matrix"
    if s.startswith(("note", "low", "carried")):
        return "Notes, low items and carried items"
    if PAST.search(status) and not s.startswith("open"):
        return "Named a past step, no later outcome: the finishing pass reads them"
    if s.startswith(("open", "unclear")):
        return "Open: the finishing pass"
    return "Other: the finishing pass reads them"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out")
    ap.add_argument("--list", help="print the codes of one group")
    a = ap.parse_args()
    lines = open(REG, encoding="utf-8").read().split("\n")
    items, by_code, section = [], {}, ""
    for n, line in enumerate(lines, 1):
        if line.startswith("## "):
            section = line[3:].strip()
        if not line.startswith("| ") or line.startswith("|---"):
            continue
        c = cells(line)
        if not c or c[0] in SKIP_FIRST:
            continue
        if len(c) >= 7:
            code = norm(c[0])
            it = {"code": code, "section": section, "line": n, "status": c[-1], "what": c[3][:200], "updates": []}
            prev = by_code.get(code)
            if prev is not None:
                items[prev]["superseded_by"] = n
            by_code[code] = len(items)
            items.append(it)
        elif len(c) == 3:
            for code in codes_of(c[0]):
                i = by_code.get(norm(code))
                if i is not None:
                    items[i]["status"] = c[2]
                    items[i]["updates"].append(n)
    live = [it for it in items if "superseded_by" not in it]
    groups = OrderedDict()
    for it in live:
        g = group(it["status"])
        it["group"] = g
        groups.setdefault(g, []).append(it)
    res = {"register": REG, "items_read": len(items), "items_live": len(live),
           "counts": {g: len(v) for g, v in groups.items()},
           "standing": sum(len(v) for g, v in groups.items() if g != "closed"),
           "groups": {g: [{"code": i["code"], "line": i["line"], "status": i["status"][:160]} for i in v]
                      for g, v in groups.items() if g != "closed"}}
    if a.out:
        with open(a.out, "w") as fh:
            json.dump(res, fh, indent=1, ensure_ascii=False)
    if a.list:
        for i in groups.get(a.list, []):
            print(f"{i['line']:5} {i['code']:28} {i['status'][:110]}")
        return
    print(f"{res['items_read']} items read, {res['items_live']} after later rows replace earlier ones; "
          f"{res['standing']} still standing")
    for g, v in sorted(res["counts"].items(), key=lambda x: -x[1]):
        print(f"{v:5}  {g}")


if __name__ == "__main__":
    main()
