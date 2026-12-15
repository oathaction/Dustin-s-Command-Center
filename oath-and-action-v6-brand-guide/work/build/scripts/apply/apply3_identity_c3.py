"""Apply 3, candidate C3: master files for lockups L4, L5, L6 and L7 (findings FE2-07 and FE13-10, DR-467).

Each file is drawn from the approved masters on the layout the guide's own lockup functions draw today
(scripts/phase-2/stage_a_identity_s03.py: l4, l5, l6, l7), in that layout's own units, with the tagline as outlines.

  L4   706.7 by 108 units. The L8 monogram; a hairline at x 334 over the capitals (y 4 to 104); the tagline on two lines
       at x 368.65, y 25.12 and y 60.95, 338.05 and 185.70 units wide.
  L5   978.31 by 175.5 units. The wordmark's display master; the one-line tagline at x 0, y 142.86, 581.35 units wide.
  L6   1400 by 300 units, the strip's own box. The wordmark 50.8 units tall at x 80, y 97.22; the one-line tagline at
       x 80, y 185.18, 363.34 units wide; the lockmark in its 148 unit box at x 1170.5, y 74.9. One ink throughout, since
       L6 stands on Prussian in White (Rule 03.2); the file draws no ground.
  L7   108 units tall, one file for each pillar. The wordmark; 60 units; a hairline over the capitals; 60 units; the
       pillar's word as outlines: Inter at weight 600, 82.8 units (capitals 60), tracked 0.08 em, kerned as the font
       kerns it, centered on the capitals. The box ends at the word's ink.

The hairline is a line that keeps a width of 1 px at every size, as the plates draw it (vector-effect), in the hook
--hair, Stone by default, which is the hairline's token on Newsprint, White and Charcoal.

Each takes C4's straight edge in ampersand B, and L6 the smooth display lockmark of C1, unless --without-c4 or
--without-c1. Every file has an all-White twin for Prussian.

  python3 -I work/build/scripts/apply/apply3_identity_c3.py [--without-c4] [--without-c1]

Nothing is written under work/build/assets/.
"""
import json
import os
import re
import sys

from fontTools.pens.recordingPen import DecomposingRecordingPen
import pathops

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import apply3_identity_lib as L  # noqa: E402
import apply3_identity_c1 as C1  # noqa: E402
import apply3_identity_c4 as C4  # noqa: E402
import apply3_identity_c5 as C5  # noqa: E402

WITH_C4 = "--without-c4" not in sys.argv
WITH_C1 = "--without-c1" not in sys.argv
WM = "wordmark/20261028_Wordmark-Display-Master.svg"
L8 = "lockups/20261028_L8-Monogram-Master.svg"
TL1 = "reexport/20261028_Tagline-1-Line-Reexported.svg"
TL2A = "reexport/20261028_Tagline-2-Line-A-Reexported.svg"
TL2B = "reexport/20261028_Tagline-2-Line-B-Reexported.svg"
V5_LOCK = "lockmark/20261107_Lockmark-Display-Master.svg"
TAGLINE = "A country that answers to its people."
HAIR = 'stroke="var(--hair,#5D636D)" stroke-width="1" vector-effect="non-scaling-stroke" shape-rendering="crispEdges"'
F_UNITS, TRACK = 82.8, 0.08
PILLARS = ("Explain", "Track", "Connect", "Act")


def master(rel):
    svg = L.master(rel)
    if WITH_C4 and rel in (WM, L8):
        svg, _m = C4.straighten(svg)
    return svg


def two_paths(rel):
    """(letters d, ampersand d) of the wordmark or the monogram."""
    dl = L.d_list(master(rel))
    return dl[0][1], dl[1][1]


def placed(d, x=0.0, y=0.0, k=1.0, vx=0.0, vy=0.0, places=2):
    """A path's d scaled k from its file's viewBox origin (vx, vy) and set at (x, y)."""
    subs = [L.move(sp, dx=x - vx * k, dy=y - vy * k, sx=k) for sp in L.parse(d)]
    return L.write(subs, places=places)


def tagline(rel, x, y, width):
    svg = L.master(rel)
    vb = [float(v) for v in re.search(r'viewBox="([^"]*)"', svg).group(1).split()]
    k = width / vb[2]
    d = L.d_list(svg)[0][1]
    return placed(d, x, y, k, vb[0], vb[1]), {"scale": round(k, 5), "box": [x, y, round(width, 2), round(vb[3] * k, 2)]}


# ------------------------------------------------------------------------------------------ the pillar's word, kerned
def _pair_kern(font, left, right):
    """The font's own kerning for one pair, from its GPOS 'kern' feature (pair adjustments, first value's x advance)."""
    gpos = font["GPOS"].table
    idx = {i for fr in gpos.FeatureList.FeatureRecord if fr.FeatureTag == "kern" for i in fr.Feature.LookupListIndex}
    total = 0
    for i in sorted(idx):
        lk = gpos.LookupList.Lookup[i]
        for st in lk.SubTable:
            if st.LookupType == 9:
                st = st.ExtSubTable
            if st.LookupType != 2:
                continue
            cov = st.Coverage.glyphs
            if left not in cov:
                continue
            if st.Format == 1:
                ps = st.PairSet[cov.index(left)]
                hit = next((r for r in ps.PairValueRecord if r.SecondGlyph == right), None)
                if hit is None:
                    continue
                total += (hit.Value1.XAdvance or 0) if hit.Value1 else 0
                break
            c1 = st.ClassDef1.classDefs.get(left, 0)
            c2 = st.ClassDef2.classDefs.get(right, 0)
            rec = st.Class1Record[c1].Class2Record[c2]
            v = (rec.Value1.XAdvance or 0) if rec.Value1 else 0
            total += v
            break                               # a lookup applies its first subtable that covers the pair
    return total


def word_outline(word):
    """The pillar's word as one joined outline at 82.8 units, tracked and kerned, its first glyph's origin at x 0 and its
    baseline at y 0 (y down). Returns (subpaths, ink left, ink right, advance without the last tracking, kerns)."""
    font = C5.font()
    gs, cmap, upm = font.getGlyphSet(), font.getBestCmap(), font["head"].unitsPerEm
    k = F_UNITS / upm
    x, whole, kerns = 0.0, pathops.Path(), []
    names = [cmap[ord(ch)] for ch in word]
    for i, gn in enumerate(names):
        rec = DecomposingRecordingPen(gs)
        gs[gn].draw(rec)
        p = pathops.Path()
        pen = p.getPen()
        for op, args in rec.value:
            pts = [(x + px * k, -py * k) for px, py in args]
            getattr(pen, op)(*pts)
        whole = pathops.op(whole, p, pathops.PathOp.UNION, fix_winding=True)
        x += font["hmtx"][gn][0] * k
        if i < len(names) - 1:
            kn = _pair_kern(font, gn, names[i + 1])
            kerns.append(kn)
            x += (kn + TRACK * upm) * k
    subs, cur = [], None
    for verb, pts in whole.segments:
        if verb == "moveTo":
            cur = [("M", list(pts[0]))]
            subs.append(cur)
        elif verb == "lineTo":
            cur.append(("L", list(pts[0])))
        elif verb == "qCurveTo":
            for j in range(len(pts) - 1):
                c = pts[j]
                e = pts[j + 1] if j == len(pts) - 2 else ((pts[j][0] + pts[j + 1][0]) / 2, (pts[j][1] + pts[j + 1][1]) / 2)
                cur.append(("Q", [c[0], c[1], e[0], e[1]]))
        elif verb == "curveTo":
            cur.append(("C", [v for q in pts for v in q]))
        elif verb == "closePath":
            cur.append(("Z", []))
    b = whole.bounds
    return subs, b[0], b[2], x, kerns


def svg_wrap(w, h, body, title):
    s = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {L.fmt(w, 2)} {L.fmt(h, 2)}"><title>x</title>{body}</svg>'
    return L.retitle(s, title)


def white(svg, title):
    s = re.sub(r'fill="(?:currentColor|var\([^"]*\))"', 'fill="#FFFFFF"', svg)
    s = re.sub(r'stroke="(?:currentColor|var\([^"]*\))"', 'stroke="#FFFFFF"', s)
    return L.retitle(s, title.replace(f". {L.PROPOSAL}", f". Treatment D for Prussian: one color, White. {L.PROPOSAL}"))


def c4_note():
    return "; ampersand B with its inner edge straight (C4)" if WITH_C4 else ""


def l4():
    letters, amp = two_paths(L8)
    a, ma = tagline(TL2A, 368.65, 25.12, 338.05)
    b, mb = tagline(TL2B, 368.65, 60.95, 185.70)
    body = (f'<path fill="currentColor" d="{letters}"/><path fill="var(--amp,#E63946)" d="{amp}"/>'
            f'<line x1="334" y1="4" x2="334" y2="104" {HAIR}/><path fill="currentColor" d="{a}{b}"/>')
    title = (f"L4, monogram and tagline, master file (C3, findings FE2-07 and FE13-10): the L8 monogram master, a hairline at "
             f"x 334 over the capitals, and the tagline, {TAGLINE} on two lines as outlines at x 368.65, y 25.12 and y 60.95, on "
             f"the fifth edition's layout as Rule 03.2's sheet draws it. 706.7 by 108 units, capitals 100{c4_note()}. {L.PROPOSAL}")
    return svg_wrap(706.7, 108, body, title), title, {"tagline_line_1": ma, "tagline_line_2": mb, "box": [706.7, 108]}


def l5():
    letters, amp = two_paths(WM)
    t, mt = tagline(TL1, 0, 142.86, 581.35)
    body = (f'<path fill="currentColor" d="{letters}"/><path fill="var(--amp,#E63946)" d="{amp}"/>'
            f'<path fill="currentColor" d="{t}"/>')
    title = (f"L5, wordmark and tagline, master file (C3, findings FE2-07 and FE13-10): the wordmark's display master and the "
             f"tagline, {TAGLINE} on one line as outlines at x 0, y 142.86, 581.35 units wide, on the fifth edition's layout "
             f"as Rule 03.2's sheet draws it. 978.31 by 175.5 units, capitals 100{c4_note()}. {L.PROPOSAL}")
    return svg_wrap(978.31, 175.5, body, title), title, {"tagline": mt, "box": [978.31, 175.5]}


def l6():
    letters, amp = two_paths(WM)
    k = 50.8 / 108
    y = 82.5 + 14.72
    wl, wa = placed(letters, 80, y, k), placed(amp, 80, y, k)
    t, mt = tagline(TL1, 80, 170.46 + 14.72, 363.34)
    if WITH_C1:
        lock = f'<svg x="1170.5" y="74.9" width="148" height="148" viewBox="0 0 48 48">{C1.body("display")}</svg>'
        ink = [1170.5 + 148 / 48, 74.9 + 148 / 48, 1170.5 + 47 * 148 / 48, 74.9 + 47 * 148 / 48]
        which = "the lockmark's smooth display master (C1)"
    else:
        v5 = re.search(r"<g[\s\S]*</svg>", L.master(V5_LOCK)).group(0)[:-6]
        lock = f'<svg x="1170.5" y="74.9" width="148" height="148" viewBox="0 0 123.5 123.5" overflow="visible">{v5}</svg>'
        q = 148 / 123.5
        ink = [1170.5 + 7.95 * q, 74.9 + 7.95 * q, 1170.5 + 116.5 * q, 74.9 + 116.5 * q]
        which = "the lockmark's display master"
    lock = re.sub(r'(?:fill|stroke)="var\([^"]*\)"', lambda m: m.group(0).split("=")[0] + '="currentColor"', lock)
    body = (f'<path fill="currentColor" d="{wl}"/><path fill="currentColor" d="{wa}"/><path fill="currentColor" d="{t}"/>{lock}')
    title = (f"L6, editorial signature, master file (C3, finding FE2-07): the wordmark's display master 50.8 units tall at x 80, "
             f"y 97.22, the tagline, {TAGLINE} on one line as outlines at x 80, y 185.18, and {which} in its 148 unit box at "
             f"x 1170.5, y 74.9, on the fifth edition's layout without its pillar dots, the wordmark and tagline centered on "
             f"the strip. 1400 by 300 units, the strip's own box; one ink throughout, for Prussian in White; the file draws no "
             f"ground{c4_note()}. {L.PROPOSAL}")
    m = {"tagline": mt, "box": [1400, 300], "wordmark_scale": round(k, 5), "lockmark_box": [1170.5, 74.9, 148, 148],
         "lockmark_ink": [round(v, 2) for v in ink], "lockmark_ink_middle_y": round((ink[1] + ink[3]) / 2, 2),
         "strip_middle_y": 150, "wordmark_left": 80, "lockmark_ink_right_margin": round(1400 - ink[2], 2)}
    return svg_wrap(1400, 300, body, title), title, m


def l7(pillar):
    word = pillar.upper()
    letters, amp = two_paths(WM)
    subs, ink_l, ink_r, adv, kerns = word_outline(word)
    font = C5.font()
    upm = font["head"].unitsPerEm
    asc, desc = font["hhea"].ascent, -font["hhea"].descent
    # the plate sets the word at line-height 1, centered on the 108 unit box: its baseline as a browser places it
    base = 54 - F_UNITS / 2 + (F_UNITS - (asc + desc) * F_UNITS / upm) / 2 + asc * F_UNITS / upm
    x0 = 978.31 + 60 + 60
    d = L.write([L.move(sp, dx=x0, dy=base) for sp in subs], places=2)
    cap = font["OS/2"].sCapHeight * F_UNITS / upm
    w = x0 + ink_r
    hx = 978.31 + 60
    body = (f'<path fill="currentColor" d="{letters}"/><path fill="var(--amp,#E63946)" d="{amp}"/>'
            f'<line x1="{L.fmt(hx, 2)}" y1="4" x2="{L.fmt(hx, 2)}" y2="104" {HAIR}/><path fill="currentColor" d="{d}"/>')
    title = (f"L7, section masthead for {pillar}, master file (C3, findings FE2-07 and FE13-10): the wordmark's display master, "
             f"60 units of space, a hairline over the capitals, 60 units, and the word {word} as outlines, set as Rule 03.2's "
             f"sheet sets it (Inter at weight 600, 82.8 units, capitals 60, tracked 0.08 em), centered on the capitals. "
             f"{L.fmt(w, 2)} by 108 units{c4_note()}. For print, denser screens, and a 1x screen where the wordmark stands 40 px "
             f"or taller, which is {int(-(-40 * w // 108))} px wide or more. {L.PROPOSAL}")
    m = {"box": [round(w, 2), 108], "word": word, "word_origin_x": x0, "word_ink": [round(x0 + ink_l, 2), round(x0 + ink_r, 2)],
         "word_advance_units": round(adv, 2), "word_advance_em": round(adv / F_UNITS, 4), "kerns_font_units": kerns,
         "baseline_y": round(base, 2), "cap_top_y": round(base - cap, 2), "cap_units": round(cap, 2),
         "cap_band_middle_y": round(base - cap / 2, 2), "hairline_x": round(hx, 2),
         "width_px_where_wordmark_is_40_px_tall": round(40 * w / 108, 1),
         "width_px_where_word_is_13_px": round(13 / F_UNITS * w, 1)}
    return svg_wrap(w, 108, body, title), title, m


def main():
    res = {}
    jobs = [("L4-Monogram-And-Tagline", l4), ("L5-Wordmark-And-Tagline", l5), ("L6-Editorial-Signature", l6)]
    jobs += [(f"L7-Section-Masthead-{p}", (lambda p=p: l7(p))) for p in PILLARS]
    for name, fn in jobs:
        svg, title, m = fn()
        f = L.candidate(name, svg)
        pf = L.candidate(name + "-Prussian-White", white(svg, title))
        res[f.name] = {"adds": True, "prussian_twin": pf.name, "bytes": len(svg.encode()), **m}
    md = L.OUT / "measures"
    md.mkdir(exist_ok=True)
    (md / "20261215_C3-Measures.json").write_text(json.dumps(res, indent=1))
    for k, v in res.items():
        print(k, json.dumps({a: b for a, b in v.items() if a not in ("tagline", "tagline_line_1", "tagline_line_2")}))


if __name__ == "__main__":
    main()
