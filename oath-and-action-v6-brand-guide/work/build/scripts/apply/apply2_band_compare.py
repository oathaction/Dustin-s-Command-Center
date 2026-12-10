"""Compare two pictures of one page whose heights differ, row by row (Apply 2, Engineer W; for DR-480's proof).

Usage, from anywhere:
  python3 -I work/build/scripts/apply/apply2_band_compare.py START_DIR [NEW_DIR] --only WORDS [--json OUT]
  python3 -I work/build/scripts/apply/apply2_band_compare.py --pair OLD.png NEW.png

apply_export_compare.py compares two pictures pixel by pixel when their sizes match, and says only "the picture's size
changed" when they differ. A page that lost 60 px of masthead is the same page below the bar, moved up. This tool lines
the two pictures up by their rows of pixels and prints, for each picture of the same width:
  same rows   runs of rows that are the same in both, with how far each run moved (new y minus old y)
  bands       runs of rows that differ: the old rows and the new rows that stand in their place; where a band's two
              sides are the same height, the boxes that hold its changed pixels, in the new picture's own pixels,
              and the largest difference on any channel. A page drawn 60 px higher meets the browser's raster seams
              at other rows, so a drawing that crosses a seam can change by a few levels in a few pixels; such a
              band is a few pixels tall and holds tens of pixels (Engineer W's notes, "Tested", the seam test)
So "only the bar and the footer moved" reads as: one band at the top, one at the foot, and one run of same rows
between them, moved by the bar's change in height.

START_DIR and NEW_DIR are as apply_export_compare.py takes them (NEW_DIR defaults to the working tree's exports);
--only keeps the files whose names hold any of the comma-separated words. It reads files and writes nothing but the
JSON named by --json.
"""
import argparse
import difflib
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]


def rows_of(p):
    import numpy as np
    from PIL import Image
    a = np.asarray(Image.open(p).convert("RGB"))
    return a, [hash(a[y].tobytes()) for y in range(a.shape[0])]


def boxes(mask, join=24, limit=12):
    import numpy as np
    from scipy import ndimage
    grown = ndimage.maximum_filter(mask.astype(np.uint8), size=join) > 0
    lab, n = ndimage.label(grown)
    out = []
    for sl in ndimage.find_objects(lab):
        ys, xs = np.nonzero(mask[sl])
        if not len(ys):
            continue
        out.append({"x": int(sl[1].start + xs.min()), "y": int(sl[0].start + ys.min()),
                    "w": int(xs.max() - xs.min() + 1), "h": int(ys.max() - ys.min() + 1)})
    out.sort(key=lambda b: (b["y"], b["x"]))
    return out[:limit], len(out)


def compare(old, new, min_run=8):
    """Bands and same runs of two pictures of one width. A run of same rows shorter than min_run inside a band joins it."""
    a, ha = rows_of(old)
    b, hb = rows_of(new)
    if a.shape[1] != b.shape[1]:
        return {"old": list(a.shape[:2][::-1]), "new": list(b.shape[:2][::-1]), "note": "the widths differ; no row compare"}
    sm = difflib.SequenceMatcher(None, ha, hb, autojunk=False)
    ops = []
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag == "equal" and i2 - i1 < min_run and ops and ops[-1][0] != "equal":
            tag = "replace"
        if ops and ops[-1][0] != "equal" and tag != "equal":
            ops[-1] = ("replace", ops[-1][1], i2, ops[-1][3], j2)
        else:
            ops.append((tag if tag == "equal" else "replace", i1, i2, j1, j2))
    # a short same run between two bands was joined to the band before it; join the band after it too
    joined = []
    for op in ops:
        if joined and joined[-1][0] == "replace" and op[0] == "replace":
            joined[-1] = ("replace", joined[-1][1], op[2], joined[-1][3], op[4])
        else:
            joined.append(op)
    same, bands = [], []
    for tag, i1, i2, j1, j2 in joined:
        if tag == "equal":
            same.append({"old_y": [i1, i2], "new_y": [j1, j2], "rows": i2 - i1, "moved": j1 - i1})
        else:
            band = {"old_y": [i1, i2], "new_y": [j1, j2], "old_h": i2 - i1, "new_h": j2 - j1}
            if i2 - i1 == j2 - j1 and i2 > i1:
                mask = (a[i1:i2] != b[j1:j2]).any(axis=2)
                bx, n = boxes(mask)
                for x in bx:
                    x["y"] += j1
                # levels: the largest difference on any channel, so a band of anti-aliasing reads apart from a redrawn one
                band.update({"pixels": int(mask.sum()), "levels": int(abs(a[i1:i2].astype(int) - b[j1:j2].astype(int)).max()),
                             "boxes": bx, "boxes_in_all": n})
            bands.append(band)
    return {"old": [int(a.shape[1]), int(a.shape[0])], "new": [int(b.shape[1]), int(b.shape[0])], "same": same, "bands": bands,
            "same_rows": sum(s["rows"] for s in same)}


def line(name, r):
    if "note" in r:
        return f"{name}: {r['note']}"
    out = [f"{name}: {r['old'][0]} by {r['old'][1]} to {r['new'][0]} by {r['new'][1]} px; {r['same_rows']} of {r['new'][1]} rows the same in {len(r['same'])} run(s), {len(r['bands'])} band(s) differ"]
    for s in r["same"]:
        out.append(f"    same   old y {s['old_y'][0]} to {s['old_y'][1]} = new y {s['new_y'][0]} to {s['new_y'][1]} ({s['rows']} rows, moved {s['moved']:+d})")
    for b in r["bands"]:
        t = f"    band   old y {b['old_y'][0]} to {b['old_y'][1]} ({b['old_h']} px) -> new y {b['new_y'][0]} to {b['new_y'][1]} ({b['new_h']} px)"
        if "boxes" in b:
            t += f"; {b['pixels']} px differ by up to {b['levels']} levels in {b['boxes_in_all']} box(es): " + "; ".join(f"x {x['x']} y {x['y']} {x['w']} by {x['h']}" for x in b["boxes"][:6])
        out.append(t)
    return "\n".join(out)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("start", nargs="?")
    ap.add_argument("new", nargs="?")
    ap.add_argument("--only")
    ap.add_argument("--json")
    ap.add_argument("--pair", nargs=2, metavar=("OLD", "NEW"))
    o = ap.parse_args()
    res = {}
    if o.pair:
        res[Path(o.pair[1]).name] = compare(Path(o.pair[0]), Path(o.pair[1]))
    else:
        if not o.start:
            ap.error("START_DIR or --pair")
        start = Path(o.start)
        new = Path(o.new) if o.new else ROOT / "work/build/exports"
        words = [w for w in (o.only or "").split(",") if w]
        for p in sorted(start.rglob("*.png")):
            rel = p.relative_to(start)
            q = new / rel
            if not q.exists() or (words and not any(w in p.name for w in words)):
                continue
            if p.read_bytes() == q.read_bytes():
                continue
            from PIL import Image
            if Image.open(p).size == Image.open(q).size:
                continue   # apply_export_compare.py gives its boxes
            res[str(rel)] = compare(p, q)
    for k, r in res.items():
        print(line(k, r))
    if not res:
        print("no picture of the same width whose height changed")
    if o.json:
        Path(o.json).write_text(json.dumps(res, indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main())
