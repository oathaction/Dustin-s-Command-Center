"""Compare the kit's exports with the exports of the commit an apply chat started on.

Usage, from anywhere:
  python3 -I work/build/scripts/apply/apply_export_compare.py START_DIR [NEW_DIR] [--json OUT] [--only A06,A11] [--list]

START_DIR is a copy of work/build/exports/ as the starting commit holds it (for Apply 2:
`git archive <start> oath-and-action-v6-brand-guide/work/build/exports | tar -x -C SCRATCH`).
NEW_DIR defaults to the working tree's work/build/exports/.

For every file in either folder it prints one line:
  same      the bytes are the same (the proof for an export no answer names)
  moved     the bytes differ; then what moved:
              a picture (png, webp, jpg): its size, the share of pixels that differ and the boxes that hold them,
                each box as x, y, width, height in the picture's own pixels (boxes closer than 24 px are joined)
              a text file (html, svg, css, js, json, srt, vtt, txt, md, ics, csv): the words that left and arrived,
                tag soup removed for html, as short lists
              anything else (pdf, ico, zip, pptx, woff2): both sizes and both SHA-256 values
  new       the file is in NEW_DIR alone
  gone      the file is in START_DIR alone

It reads files and writes nothing but the JSON named by --json. It never changes an export.
The apply pass uses it two ways: to prove an unnamed export byte for byte, and to show that a redrawn export moved
only where its decision says it should (the main session reads the boxes against the decision's region).
"""
import argparse
import difflib
import hashlib
import html
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
PICTURES = {".png", ".webp", ".jpg", ".jpeg"}
TEXTS = {".html", ".svg", ".css", ".js", ".mjs", ".json", ".srt", ".vtt", ".txt", ".md", ".ics", ".csv", ".xml", ".webmanifest"}


def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def boxes_of(mask, join=24, limit=40):
    """Bounding boxes of the changed pixels, joined when they stand closer than `join` px."""
    import numpy as np
    from scipy import ndimage
    grown = ndimage.binary_dilation(mask, iterations=1, structure=np.ones((3, 3), bool)) if join <= 1 else \
        ndimage.maximum_filter(mask.astype(np.uint8), size=join) > 0
    lab, n = ndimage.label(grown)
    out = []
    for sl in ndimage.find_objects(lab):
        sub = mask[sl]
        ys, xs = np.nonzero(sub)
        if not len(ys):
            continue
        y0, x0 = sl[0].start + ys.min(), sl[1].start + xs.min()
        out.append({"x": int(x0), "y": int(y0), "w": int(xs.max() - xs.min() + 1), "h": int(ys.max() - ys.min() + 1),
                    "pixels": int(sub.sum())})
    out.sort(key=lambda b: (b["y"], b["x"]))
    return out[:limit], len(out)


def picture(a, b):
    import numpy as np
    from PIL import Image
    ia, ib = Image.open(a).convert("RGBA"), Image.open(b).convert("RGBA")
    r = {"start_size": list(ia.size), "new_size": list(ib.size)}
    if ia.size != ib.size:
        r["note"] = "the picture's size changed, so no pixel compare"
        return r
    da, db = np.asarray(ia).astype(np.int16), np.asarray(ib).astype(np.int16)
    mask = (np.abs(da - db).max(axis=2) > 0)
    n = int(mask.sum())
    r["pixels_changed"] = n
    r["share_changed"] = round(n / mask.size, 6)
    if n:
        r["boxes"], r["box_count"] = boxes_of(mask)
        ys, xs = np.nonzero(mask)
        r["extent"] = {"x": int(xs.min()), "y": int(ys.min()), "w": int(xs.max() - xs.min() + 1), "h": int(ys.max() - ys.min() + 1)}
    else:
        r["note"] = "the bytes differ and every pixel is the same (the file was encoded again)"
    return r


def words_of(p):
    t = p.read_text(encoding="utf-8", errors="replace")
    if p.suffix.lower() in {".html", ".svg", ".xml"}:
        # keep what a reader sees or hears: text, alt, aria-label, title, content
        attrs = re.findall(r'\b(?:alt|aria-label|title|content|placeholder|value)="([^"]*)"', t)
        t = re.sub(r"(?is)<(script|style)\b.*?</\1>", " ", t)
        t = re.sub(r"(?s)<[^>]+>", "\n", t)
        t = html.unescape(t) + "\n" + "\n".join(html.unescape(x) for x in attrs)
    lines = [re.sub(r"\s+", " ", ln).strip() for ln in t.splitlines()]
    return [ln for ln in lines if ln]


def text(a, b, cap=60):
    la, lb = words_of(a), words_of(b)
    left, arrived = [], []
    for ln in difflib.unified_diff(la, lb, lineterm="", n=0):
        if ln.startswith(("---", "+++", "@@")):
            continue
        (left if ln[0] == "-" else arrived).append(ln[1:][:400])
    r = {"lines_left": len(left), "lines_arrived": len(arrived), "left": left[:cap], "arrived": arrived[:cap]}
    if not left and not arrived:
        r["note"] = "the bytes differ and the words a reader meets are the same (markup, style or script moved)"
        r["bytes"] = [a.stat().st_size, b.stat().st_size]
    return r


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("start")
    ap.add_argument("new", nargs="?", default=str(ROOT / "work/build/exports"))
    ap.add_argument("--json")
    ap.add_argument("--only", help="comma list of words a file name must hold one of, such as Web-Home,Atlas")
    ap.add_argument("--list", action="store_true", help="one line a file, no detail")
    a = ap.parse_args()
    A, B = Path(a.start), Path(a.new)
    fa = {str(p.relative_to(A)): p for p in A.rglob("*") if p.is_file()}
    fb = {str(p.relative_to(B)): p for p in B.rglob("*") if p.is_file()}
    only = [w.strip().lower() for w in (a.only or "").split(",") if w.strip()]
    out, count = {}, {"same": 0, "moved": 0, "new": 0, "gone": 0}
    for rel in sorted(set(fa) | set(fb)):
        if only and not any(w in rel.lower() for w in only):
            continue
        pa, pb = fa.get(rel), fb.get(rel)
        if pa is None:
            out[rel] = {"state": "new", "bytes": pb.stat().st_size}
        elif pb is None:
            out[rel] = {"state": "gone", "bytes": pa.stat().st_size}
        elif pa.stat().st_size == pb.stat().st_size and sha(pa) == sha(pb):
            out[rel] = {"state": "same"}
        else:
            r = {"state": "moved", "bytes": [pa.stat().st_size, pb.stat().st_size]}
            ext = pa.suffix.lower()
            try:
                if ext in PICTURES:
                    r.update(picture(pa, pb))
                elif ext in TEXTS:
                    r.update(text(pa, pb))
                else:
                    r["sha256"] = [sha(pa), sha(pb)]
            except Exception as e:  # a file that cannot be read is reported, never skipped
                r["error"] = f"{type(e).__name__}: {e}"
            out[rel] = r
        count[out[rel]["state"]] += 1
    for rel, r in out.items():
        st = r["state"]
        if st == "same":
            if a.list:
                print(f"same   {rel}")
            continue
        line = f"{st:<6} {rel}"
        if st == "moved" and not a.list:
            if "share_changed" in r:
                line += f"  {r['share_changed'] * 100:.3f}% of pixels in {r.get('box_count', 0)} box(es), extent {r.get('extent')}"
            elif "lines_left" in r:
                line += f"  {r['lines_left']} line(s) left, {r['lines_arrived']} arrived"
            if r.get("note"):
                line += f"  [{r['note']}]"
            if r.get("error"):
                line += f"  [ERROR {r['error']}]"
        print(line)
    print(f"{count['same']} same, {count['moved']} moved, {count['new']} new, {count['gone']} gone, of {len(out)} files")
    if a.json:
        Path(a.json).write_text(json.dumps({"start": str(A), "new": str(B), "count": count, "files": out}, indent=1, ensure_ascii=False) + "\n",
                                encoding="utf-8")


if __name__ == "__main__":
    main()
