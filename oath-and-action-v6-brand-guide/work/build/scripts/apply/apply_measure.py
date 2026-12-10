"""Measure the apply pass's changes in bytes before they land (D5-37).

Usage, from anywhere (paths are relative to the project folder, oath-and-action-v6-brand-guide/):
  python3 -I work/build/scripts/apply/apply_measure.py row --owner NAME --label "FE2-09" --paths PATH_OR_GLOB [...]
      Bytes each named output file gained or lost since its last row (or since the apply pass's base commit for its
      first row; a new file counts from 0). One writer per output file, so each byte lands in one row. Appends the row.
  python3 -I work/build/scripts/apply/apply_measure.py page --label "snapshot 1" [--lock PATH] [--out DIR]
      A strict build into scratch under the build lock; records the page's bytes, its warnings, and each chapter's and
      part's bytes against the base page. Exits with the build's own status.
  python3 -I work/build/scripts/apply/apply_measure.py show
      The ledger as a short table.

The ledger is work/handoffs/apply-1/20261210_Apply-1-Measures.json. The base is commit 4131623a (version 21's sources) and
its strict build of December 10, 2026: 15,400,153 bytes (version 21's 15,400,150 with a two-digit day in its build date).
A later apply chat keeps its own ledger and counts its rows from its own starting commit: set APPLY_LEDGER (a path
relative to the project folder) and APPLY_ROW_BASE (that chat's starting commit). The page's net is always against
15,400,153, the base of the whole apply pass, since the stop at a net 150,000 counts all three chats.
Times come from the clock. Nothing here edits a chapter, a generator or an export.
"""
import argparse
import datetime
import fcntl
import glob
import json
import os
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]          # the project folder
GIT_ROOT = ROOT.parent
BASE_COMMIT = "4131623a"  # the last commit before Apply 1 (version 21's sources)
BASE_SHORT = os.environ.get("APPLY_ROW_BASE", "4131623a")
LEDGER = ROOT / os.environ.get("APPLY_LEDGER", "work/handoffs/apply-1/20261210_Apply-1-Measures.json")
BASE_PAGE_BYTES = 15400153
STOP_NET = 150000
DEFAULT_LOCK = os.environ.get("APPLY_LOCK", "/tmp/claude-0/s/452455676017/scratchpad/build.lock")
DEFAULT_OUT = os.environ.get("APPLY_OUT", "/tmp/claude-0/s/452455676017/scratchpad/measure")


def now():
    return datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def base_size(rel):
    r = subprocess.run(["git", "-C", str(GIT_ROOT), "cat-file", "-s", f"{BASE_SHORT}:{ROOT.name}/{rel}"],
                       capture_output=True, text=True)
    return int(r.stdout.strip()) if r.returncode == 0 else 0


class Ledger:
    def __enter__(self):
        LEDGER.parent.mkdir(parents=True, exist_ok=True)
        self.lock = open(str(LEDGER) + ".lock", "w")
        fcntl.flock(self.lock, fcntl.LOCK_EX)
        if LEDGER.exists():
            self.d = json.loads(LEDGER.read_text(encoding="utf-8"))
        else:
            self.d = {"base_commit": BASE_SHORT, "base_page_bytes": BASE_PAGE_BYTES, "stop_net_bytes": STOP_NET,
                      "base_chapters": {}, "base_parts": {}, "last_seen": {}, "rows": [], "pages": []}
        return self.d

    def __exit__(self, *a):
        if a[0] is None:
            tmp = str(LEDGER) + ".tmp"
            Path(tmp).write_text(json.dumps(self.d, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
            os.replace(tmp, LEDGER)
        fcntl.flock(self.lock, fcntl.LOCK_UN)
        self.lock.close()
        try:
            os.remove(str(LEDGER) + ".lock")
        except OSError:
            pass


def cmd_row(a):
    rels = []
    for pat in a.paths:
        hits = sorted(glob.glob(str(ROOT / pat), recursive=True))
        if not hits and not any(c in pat for c in "*?["):
            hits = [str(ROOT / pat)]          # a deleted file still counts
        for h in hits:
            rel = os.path.relpath(h, ROOT)
            if rel not in rels and not os.path.isdir(h):
                rels.append(rel)
    if not rels:
        sys.exit("no file matches " + " ".join(a.paths))
    with Ledger() as d:
        files, total = [], 0
        for rel in rels:
            p = ROOT / rel
            after = p.stat().st_size if p.exists() else 0
            before = d["last_seen"].get(rel)
            if before is None:
                before = base_size(rel)
            if after != before:
                files.append({"path": rel, "before": before, "after": after})
                total += after - before
            d["last_seen"][rel] = after
        row = {"time": now(), "owner": a.owner, "label": a.label, "bytes": total, "files": files}
        d["rows"].append(row)
    print(f"{a.label}: {total:+,} bytes in {len(files)} changed file(s) of {len(rels)} named ({a.owner})")
    for f in files:
        print(f"  {f['after'] - f['before']:+,}  {f['path']}")


def cmd_page(a):
    out_dir = Path(a.out)
    out_dir.mkdir(parents=True, exist_ok=True)
    out = out_dir / "guide.html"
    with open(a.lock, "w") as lk:
        fcntl.flock(lk, fcntl.LOCK_EX)
        r = subprocess.run([sys.executable, "-I", str(ROOT / "work/build/scripts/phase-2/guide_build.py"), "--strict", "--quiet",
                            "--out", str(out)], capture_output=True, text=True)
        fcntl.flock(lk, fcntl.LOCK_UN)
    rep_path = out_dir / "guide-Build-Report.json"
    if not rep_path.exists():
        print(r.stdout[-3000:], r.stderr[-3000:])
        sys.exit(r.returncode or 1)
    rep = json.loads(rep_path.read_text(encoding="utf-8"))
    if isinstance(rep.get("warnings"), list):
        rep["warning_lines"], rep["warnings"] = rep["warnings"], len(rep["warnings"])
    w = rep.get("weight") or {}
    chapters = {k: v["bytes"] for k, v in (w.get("chapters") or {}).items()}
    parts = dict(w.get("parts") or {})
    with Ledger() as d:
        if not d["base_chapters"]:
            if not a.base:
                sys.exit("the ledger has no base page yet: run `page --base --label base` on the base commit's sources first")
            d["base_chapters"], d["base_parts"] = chapters, parts
        dc = {k: chapters.get(k, 0) - d["base_chapters"].get(k, 0) for k in sorted(set(chapters) | set(d["base_chapters"]))}
        dp = {k: parts.get(k, 0) - d["base_parts"].get(k, 0) for k in sorted(set(parts) | set(d["base_parts"]))}
        net = rep["bytes"] - d["base_page_bytes"]
        row = {"time": now(), "label": a.label, "commit": subprocess.run(["git", "-C", str(GIT_ROOT), "rev-parse", "--short", "HEAD"],
               capture_output=True, text=True).stdout.strip(), "exit": r.returncode, "warnings": rep.get("warnings"),
               "rules": rep.get("rules"), "specimens_placed": rep.get("specimens_placed"), "page_bytes": rep["bytes"], "net_bytes": net,
               "under_16_mb": 16000000 - rep["bytes"],
               "chapters_moved": {k: v for k, v in dc.items() if v}, "parts_moved": {k: v for k, v in dp.items() if v}}
        d["pages"].append(row)
    print(f"{a.label}: page {rep['bytes']:,} bytes, net {net:+,} against the base, {16000000 - rep['bytes']:,} under 16 MB; "
          f"exit {r.returncode}, {rep.get('warnings')} warnings, {rep.get('rules')} rules, {rep.get('specimens_placed')} specimens")
    for k, v in row["chapters_moved"].items():
        print(f"  chapter {k}: {v:+,}")
    for k, v in row["parts_moved"].items():
        print(f"  {k}: {v:+,}")
    if r.returncode:
        warn = [str(x) for x in rep.get("warning_lines", [])][:40] or [l for l in r.stdout.splitlines() if "warning" in l.lower()][:40]
        print("\n".join(warn) or r.stdout[-2000:])
    if net > d_stop():
        print(f"PAST {STOP_NET:,}: the net total is over the line the report's section 7 set. Report the figure. "
              f"Since DR-483 (December 10) nothing approved is cut or held for size, so this no longer stops work")
    sys.exit(r.returncode)


def d_stop():
    return STOP_NET


def cmd_show(a):
    with Ledger() as d:
        print(f"base {d['base_commit']}, page {d['base_page_bytes']:,} bytes; stop at a net {d['stop_net_bytes']:,}")
        by = {}
        for r in d["rows"]:
            by.setdefault(r["owner"], 0)
            by[r["owner"]] += r["bytes"]
            print(f"  {r['time']}  {r['owner']:<14} {r['bytes']:>+9,}  {r['label']}")
        print("by owner:", ", ".join(f"{k} {v:+,}" for k, v in by.items()), "| all rows", f"{sum(by.values()):+,}")
        for p in d["pages"]:
            print(f"  page {p['time']}  {p['page_bytes']:,}  net {p['net_bytes']:+,}  warnings {p['warnings']}  {p['label']} ({p['commit']})")


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    r = sub.add_parser("row")
    r.add_argument("--owner", required=True)
    r.add_argument("--label", required=True)
    r.add_argument("--paths", nargs="+", required=True)
    r.set_defaults(fn=cmd_row)
    p = sub.add_parser("page")
    p.add_argument("--label", required=True)
    p.add_argument("--lock", default=DEFAULT_LOCK)
    p.add_argument("--out", default=DEFAULT_OUT)
    p.add_argument("--base", action="store_true", help="record this build's chapters and parts as the base")
    p.set_defaults(fn=cmd_page)
    s = sub.add_parser("show")
    s.set_defaults(fn=cmd_show)
    a = ap.parse_args()
    a.fn(a)
