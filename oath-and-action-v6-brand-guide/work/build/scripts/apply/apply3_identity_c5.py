"""Apply 3, candidate C5: IMPROVE in place of IMPACT in the hinge diagram's display master (finding FE1-17, DR-467).

The diagram's generator (scripts/phase-2/p2_marks.py, hinge()) sets each label as outlines: Inter at weight 600, capitals
26 units tall, tracked 0.08 em, each glyph at its advance width with no kerning, the glyphs joined into one outline, the
label's cap line at y 140 and its center under its word's center. The static font file that script read is not on this
machine, so this script takes the guide's own variable Inter (assets/fonts/inter/20261111_Inter-Latin.woff2) at weight
600. It first sets UNDERSTAND and IMPACT that way and measures them against the master's own two labels, as the proof of
the method; then it sets IMPROVE under ACTION's center and writes the candidate.

Written: the display master with IMPROVE, with C4's straight edge in ampersand B unless --without-c4, and its all-White
twin. The compact master carries no labels; apply3_identity_c4.py writes it with the edge alone. The condensed copies are
a Gate 2 proposal that is not in use, and stay as they are.

  python3 -I work/build/scripts/apply/apply3_identity_c5.py [--without-c4]

Nothing is written under work/build/assets/.
"""
import json
import os
import re
import sys

from fontTools.pens.recordingPen import DecomposingRecordingPen
from fontTools.ttLib import TTFont
from fontTools.varLib import instancer
import pathops

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import apply3_identity_lib as L  # noqa: E402
import apply3_identity_c4 as C4  # noqa: E402

FONT = L.ASSETS / "fonts/inter/20261111_Inter-Latin.woff2"
SRC = "hinge/20261028_Hinge-Diagram-V2-Display-Master.svg"
PSRC = "prussian/20261028_Hinge-Diagram-V2-Display-Master-Prussian-White.svg"
CAP, TRACK, LABEL_Y = 26.0, 0.08, 140.0
_font = None


def font():
    global _font
    if _font is None:
        f = TTFont(str(FONT), recalcTimestamp=False)
        _font = instancer.instantiateVariableFont(f, {"wght": 600}, inplace=False)
    return _font


def text_outline(txt):
    """A caps label as one joined outline: (list of contours as [(x, y) on-curve / quadratic segments], width).
    Returns an SVG d with the cap line at y 0 and the ink's left edge at x 0, and the ink's width."""
    f = font()
    gs = f.getGlyphSet()
    cmap = f.getBestCmap()
    upm = f["head"].unitsPerEm
    k = CAP / f["OS/2"].sCapHeight
    x = 0.0
    whole = pathops.Path()
    for i, ch in enumerate(txt):
        gn = cmap[ord(ch)]
        rec = DecomposingRecordingPen(gs)
        gs[gn].draw(rec)
        p = pathops.Path()
        pen = p.getPen()
        for op, args in rec.value:
            pts = [(x + px * k, CAP - py * k) for px, py in args]
            getattr(pen, op)(*pts) if op != "qCurveTo" else pen.qCurveTo(*pts)
        whole = pathops.op(whole, p, pathops.PathOp.UNION, fix_winding=True)
        x += f["hmtx"][gn][0] * k
        if i < len(txt) - 1:
            x += TRACK * upm * k
    b = whole.bounds
    d = []
    for verb, pts in whole.segments:
        pts = [(px - b[0], py) for px, py in pts]
        if verb == "moveTo":
            d.append(("M", [pts[0][0], pts[0][1]]))
        elif verb == "lineTo":
            d.append(("L", [pts[0][0], pts[0][1]]))
        elif verb == "qCurveTo":
            for j in range(0, len(pts) - 1):   # TrueType runs: implied on-curve points between off-curve points
                c = pts[j]
                e = pts[j + 1] if j == len(pts) - 2 else ((pts[j][0] + pts[j + 1][0]) / 2, (pts[j][1] + pts[j + 1][1]) / 2)
                d.append(("Q", [c[0], c[1], e[0], e[1]]))
        elif verb == "curveTo":
            d.append(("C", [v for p_ in pts for v in p_]))
        elif verb in ("closePath", "endPath"):
            d.append(("Z", []))
    subs, cur = [], None
    for c, a in d:
        if c == "M":
            cur = []
            subs.append(cur)
        cur.append((c, a))
    return subs, b[2] - b[0]


def area(subs):
    a = 0.0
    for sp in subs:
        p = L.flatten(sp, 12)
        a += sum(p[i][0] * p[(i + 1) % len(p)][1] - p[(i + 1) % len(p)][0] * p[i][1] for i in range(len(p))) / 2
    return abs(a)


def placed(txt, center_x):
    subs, w = text_outline(txt)
    return [L.move(sp, dx=center_x - w / 2, dy=LABEL_Y) for sp in subs], w


def box_all(subs):
    bs = [L.box(sp) for sp in subs]
    return [min(b[0] for b in bs), min(b[1] for b in bs), max(b[2] for b in bs), max(b[3] for b in bs)]


def main():
    with_c4 = "--without-c4" not in sys.argv
    svg = L.master(SRC)
    dl = L.d_list(svg)
    labels = [(tag, d) for tag, d in dl if 'fill="currentColor"' in tag][-2:]
    words = [(tag, d) for tag, d in dl if 'fill="currentColor"' in tag][:2]
    action_box = box_all(L.parse(words[1][1]))
    oath_box = box_all(L.parse(words[0][1]))
    res = {"method_proof": {}}
    for txt, (tag, d), wb in (("UNDERSTAND", labels[0], oath_box), ("IMPACT", labels[1], action_box)):
        mine, w = placed(txt, (wb[0] + wb[2]) / 2)
        mb, tb = box_all(mine), box_all(L.parse(d))
        res["method_proof"][txt] = {
            "master_box": [round(v, 2) for v in tb], "this_method_box": [round(v, 2) for v in mb],
            "largest_box_difference_units": round(max(abs(a - b) for a, b in zip(mb, tb)), 3),
            "master_area": round(area(L.parse(d)), 1), "this_method_area": round(area(mine), 1),
            "subpaths": [len(L.parse(d)), len(mine)]}
    center = (action_box[0] + action_box[2]) / 2
    new, w = placed("IMPROVE", center)
    nb = box_all(new)
    new_d = L.write(new, places=2)
    out = svg.replace(labels[1][1], new_d, 1)
    assert out != svg
    m4 = None
    if with_c4:
        out, m4 = C4.straighten(out)
    vb = [float(v) for v in re.search(r'viewBox="([^"]*)"', svg).group(1).split()]
    title = ("Hinge diagram V2, display master, today's width, ampersand B. C5 (finding FE1-17): the second label reads "
             "IMPROVE in place of IMPACT, so the diagram pairs the mission's own verbs, understand and improve; set as "
             "the first label is set (Inter at weight 600, capitals 26 units, tracked 0.08 em), centered under ACTION"
             + ("; C4 (finding FE2-11): ampersand B's inner edge straight" if with_c4 else "") + f". {L.PROPOSAL}")
    out = L.retitle(out, title)
    f = L.candidate("Hinge-Diagram-V2-Display", out)
    p = L.master(PSRC)
    pl = [(tag, d) for tag, d in L.d_list(p)]
    assert labels[1][1] in p
    p = p.replace(labels[1][1], new_d, 1)
    if with_c4:
        p, _m = C4.straighten(p)
    p = L.retitle(p, title.replace(f". {L.PROPOSAL}", f". Treatment D for Prussian: one color, White. {L.PROPOSAL}"))
    pf = L.candidate("Hinge-Diagram-V2-Display-Prussian-White", p)
    min_w = 533
    res.update({
        f.name: {"replaces": "work/build/assets/identity/" + SRC, "prussian_twin": pf.name,
                 "label": "IMPROVE", "label_box": [round(v, 2) for v in nb], "label_width": round(w, 2),
                 "impact_box": [round(v, 2) for v in box_all(L.parse(labels[1][1]))],
                 "action_center_x": round(center, 3), "label_center_x": round((nb[0] + nb[2]) / 2, 3),
                 "view_box": vb, "label_inside_view_box": vb[0] <= nb[0] and nb[2] <= vb[0] + vb[2],
                 "label_cap_px_at_533": round(CAP * min_w / vb[2], 2), "c4": m4[0] if m4 else None}})
    md = L.OUT / "measures"
    md.mkdir(exist_ok=True)
    (md / "20261215_C5-Measures.json").write_text(json.dumps(res, indent=1))
    print(json.dumps(res, indent=1))


if __name__ == "__main__":
    main()
