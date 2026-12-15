"""Apply 3, candidate C2: the wordmark's 16 px and 24 px masters redrawn on whole pixels (finding FE2-04, DR-467).

Each repeated letter is one drawing, and every stem, bar, foot and apex starts and ends on a whole pixel. The masters keep
their boxes, 152 by 16 px and 221 by 24 px, their capitals (14 and 22 px) and ampersand B as approved. O and C keep
today's curves: the second O is the first, moved a whole number of pixels.

  16 px   O 0-13 and 124-137 (13 wide, a 7 px counter, 3 px strokes); T bars 28-39 and 104-115 with 3 px stems at 32-35
          and 108-111; H stems 42-45 and 51-54; I 118-121; N stems 140-143 and 148-151. These are FE2-04's own figures.
          By the designer's eye: both A on whole pixels at 15-29 and 73-87 (4 px feet, a 4 px apex), one symmetric drawing.
  24 px   O 0-21 and 179-200 (21 wide, an 11 px counter, 5 px strokes); H 61-80 with 5 px stems. These are FE2-04's.
          By the designer's eye, where the finding gives no figure: T bars 40-59 and 150-169 with 5 px stems centered at
          47-52 and 157-162; I 171-176; N 203-221 with 5 px stems; both A on whole pixels at 21-43 and 106-128 (6 px feet,
          an 8 px apex), one symmetric drawing.

Also written, cut from the two new masters as today's files are cut from today's: S1's 16 px and 24 px masters with their
Charcoal and Prussian White editions, L3's 282 by 48 px masthead master with its Prussian White edition, and the two
wordmarks' Prussian White editions.

  python3 -I work/build/scripts/apply/apply3_identity_c2.py

Nothing is written under work/build/assets/.
"""
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import apply3_identity_lib as L  # noqa: E402

TODAY = {16: "wordmark/20261028_Wordmark-16px-Master.svg", 24: "wordmark/20261028_Wordmark-24px-Master.svg"}

# ---------------------------------------------------------------------------------------------- the two layouts, in px
# y: cap line 1, baseline 15 (16 px) or 23 (24 px). Every x below is a whole pixel but the curves of O and C, the
# diagonals of A and N, and A's crossbar ends and counter.
SPEC = {
    16: dict(
        cap=(1, 15), box=(152, 16),
        o=(0, 124),                       # x of each O's left edge; today's first O, 13 wide
        a=(15, 73), a_foot=4, a_run=5, a_apex=4, a_bar=(9, 12), a_inner_at_bar=4.78, a_counter_half=1.5, a_counter_top=4.5,
        a_counter_apex_half=0.2,
        t=(28, 104), t_bar=11, t_bar_h=3, t_stem=3,
        h=(42, 54), stem=3, h_bar=(6, 9),
        i=118, n=(140, 151), n_weight=3.09, n_notch=0.43,
    ),
    24: dict(
        cap=(1, 23), box=(221, 24),
        o=(0, 179),
        a=(21, 106), a_foot=6, a_run=7, a_apex=8, a_bar=(14, 18), a_inner_at_bar=7.385, a_counter_half=2.403, a_counter_top=6.4,
        a_counter_apex_half=0.1,
        t=(40, 150), t_bar=19, t_bar_h=4, t_stem=5,
        h=(61, 80), stem=5, h_bar=(10, 14),
        i=171, n=(203, 221), n_weight=5.17, n_notch=0.74,
    ),
}

n = L.fmt


def letter_a(s, x):
    top, base = s["cap"]
    f, r, a = s["a_foot"], s["a_run"], s["a_apex"]
    w = 2 * r + a
    by0, by1 = s["a_bar"]
    k = s["a_inner_at_bar"]
    c = x + w / 2
    outer = (f"M{n(x + f)} {base}H{n(x)}L{n(x + r)} {top}H{n(x + r + a)}L{n(x + w)} {base}H{n(x + w - f)}"
             f"L{n(x + w - k)} {by1}H{n(x + k)}Z")
    counter = (f"M{n(c + s['a_counter_half'])} {by0}L{n(c + s['a_counter_apex_half'])} {n(s['a_counter_top'])}"
               f"H{n(c - s['a_counter_apex_half'])}L{n(c - s['a_counter_half'])} {by0}Z")
    return outer + counter


def letter_t(s, x):
    top, base = s["cap"]
    b, st = s["t_bar"], s["t_stem"]
    x0 = x + (b - st) / 2
    assert x0 == int(x0), "the stem must center on whole pixels"
    return f"M{n(x)} {top + s['t_bar_h']}V{top}H{n(x + b)}V{top + s['t_bar_h']}H{n(x0 + st)}V{base}H{n(x0)}V{top + s['t_bar_h']}Z"


def letter_h(s):
    top, base = s["cap"]
    x0, x1 = s["h"]
    st = s["stem"]
    y0, y1 = s["h_bar"]
    return f"M{x0} {base}V{top}H{x0 + st}V{y0}H{x1 - st}V{top}H{x1}V{base}H{x1 - st}V{y1}H{x0 + st}V{base}Z"


def letter_i(s):
    top, base = s["cap"]
    return f"M{s['i'] + s['stem']} {top}V{base}H{s['i']}V{top}Z"


def letter_n(s):
    """Two whole-pixel stems and a diagonal of today's weight, measured across (3.09 and 5.17 px). The diagonal is
    point-symmetric about the letter's center: its upper edge starts `notch` inside the left stem at the cap line and
    meets the right stem's inner edge; its lower edge leaves the left stem's inner edge and ends `notch` inside the right
    stem at the baseline."""
    top, base = s["cap"]
    x0, x1 = s["n"]
    st, t, a = s["stem"], s["n_weight"], s["n_notch"]
    li, ri = x0 + st, x1 - st                 # inner edges of the stems
    half = (base - top) / 2
    mid = (top + base) / 2
    slope = (2 * a + t + (ri - li)) / (base - top)
    b = ((ri - li) - t) / (2 * slope)
    assert 0 < b < half
    return (f"M{x1} {top}V{base}H{n(ri + a)}L{li} {n(mid - b)}V{base}H{x0}V{top}H{n(li - a)}L{ri} {n(mid + b)}V{top}Z"), \
        {"slope": round(slope, 4), "weight_across": t, "meets_stem_at_y": [round(mid - b, 3), round(mid + b, 3)]}


def today_parts(size):
    """Today's first O (outer and counter), C and ampersand B, as subpaths, for reuse without change."""
    dl = L.d_list(L.master(TODAY[size]))
    subs = L.parse(dl[0][1])
    by_x = sorted(subs, key=lambda sp: (round(L.box(sp)[0], 1), -(L.box(sp)[2] - L.box(sp)[0])))
    o_outer = next(sp for sp in subs if abs(L.box(sp)[0]) < 0.01)
    o_counter = next(sp for sp in subs if L.box(sp)[0] in (3.0, 5.0) and L.box(sp)[2] in (10.0, 16.0))
    c = next(sp for sp in subs if len(sp) > 25)
    return o_outer, o_counter, c, dl[1][1], by_x


def wordmark_paths(size):
    """(letters d, ampersand d, measures) for a size."""
    s = SPEC[size]
    o_outer, o_counter, c, amp_d, _ = today_parts(size)
    parts = []
    for x in s["o"]:
        parts.append(L.write([L.move(o_outer, dx=x), L.move(o_counter, dx=x)]))
    for x in s["a"]:
        parts.append(letter_a(s, x))
    for x in s["t"]:
        parts.append(letter_t(s, x))
    parts.append(letter_h(s))
    parts.append(L.write([c]))
    parts.append(letter_i(s))
    n_d, n_m = letter_n(s)
    parts.append(n_d)
    # reading order: O A T H (&) A C T I O N
    order = [0, 2, 4, 6, 3, 7, 5, 8, 1, 9]
    d = "".join(parts[i] for i in order)
    return d, amp_d, {"n": n_m}


TITLE = {
    16: ("Wordmark, 16 px master on the pixel grid, ampersand B, redrawn (C2, finding FE2-04): each repeated letter one "
         "drawing, every stem, bar, foot and apex on whole pixels. Both O 13 px wide with a 7 px counter and 3 px strokes; "
         "both T with an 11 px bar and a 3 px stem centered under it; the stems of H, I and N 3 px wide; both A one "
         "symmetric drawing with 4 px feet and a 4 px apex. 152 by 16 px, capitals 14 px, ampersand B as approved"),
    24: ("Wordmark, 24 px master on the pixel grid, ampersand B, redrawn (C2, finding FE2-04): each repeated letter one "
         "drawing, every stem, bar, foot and apex on whole pixels. Both O 21 px wide with an 11 px counter and 5 px "
         "strokes; both T with a 19 px bar and a 5 px stem centered under it; the stems of H, I and N 5 px wide; both A "
         "one symmetric drawing with 6 px feet and an 8 px apex. 221 by 24 px, capitals 22 px, ampersand B as approved"),
}


def wordmark_svg(size):
    d, amp_d, m = wordmark_paths(size)
    w, h = SPEC[size]["box"]
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}"><title>x</title>'
           f'<path fill="currentColor" d="{d}"/><path fill="var(--amp,#E63946)" d="{amp_d}"/></svg>')
    return L.retitle(svg, f"{TITLE[size]}. {L.PROPOSAL}"), m


def split_lines(size):
    """The wordmark's letters as two groups of subpaths: OATH, and ACTION."""
    d, amp_d, _m = wordmark_paths(size)
    subs = L.parse(d)
    amp_x = L.box(L.parse(amp_d)[0])[0]
    one = [sp for sp in subs if L.box(sp)[0] < amp_x]
    two = [sp for sp in subs if L.box(sp)[0] > amp_x]
    return one, two, amp_d


S1 = {16: dict(src="lockups/20261107_S1-Stacked-Master-16px.svg", box=(79, 33), drop=17, name="S1-Stacked-16px"),
      24: dict(src="lockups/20261107_S1-Stacked-Master-24px.svg", box=(115, 50), drop=26, name="S1-Stacked-24px")}


def s1_svg(size, edition="color"):
    """S1 cut again from the new wordmark, as today's file is cut from today's: line one is OATH and ampersand B where
    the wordmark has them; line two is ACTION moved flush left and down by today's drop (17 px or 26 px)."""
    one, two, amp_d = split_lines(size)
    left = min(L.box(sp)[0] for sp in two)
    assert left == int(left), "ACTION must start on a whole pixel"
    k = S1[size]
    two = [L.move(sp, dx=-left, dy=k["drop"]) for sp in two]
    d = L.write(one + two)
    fills = {"color": ("currentColor", "var(--amp,#E63946)"), "charcoal": ("#121212", "#E63946"), "prussian": ("#FFFFFF", "#FFFFFF")}[edition]
    w, h = k["box"]
    right = max(L.box(sp)[2] for sp in one + two)
    assert right <= w
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}"><title>x</title>'
           f'<path fill="{fills[0]}" d="{d}"/><path fill="{fills[1]}" d="{amp_d}"/></svg>')
    base = L.title_of(L.master(k["src"]))
    t = base + ". Cut again from the redrawn wordmark master (C2, finding FE2-04)"
    if edition == "charcoal":
        t += ". Charcoal edition: Charcoal letters and ampersand B in signature red, explicit colors for Newsprint and White grounds"
    if edition == "prussian":
        t += ". Treatment D for Prussian: one color, White"
    return L.retitle(svg, f"{t}. {L.PROPOSAL}"), {"line_two_moved_left": left, "drop": k["drop"], "ink_right": right}


def masthead_svg(edition="color"):
    """L3's 282 by 48 px masthead master with the new 24 px wordmark in the wordmark's place; the lockmark unchanged."""
    src = ("lockups/20261110_L3-Horizontal-Master.svg" if edition == "color"
           else "prussian/20261110_L3-Horizontal-Master-Prussian-White.svg")
    svg = L.master(src)
    d, amp_d, _m = wordmark_paths(24)
    dl = L.d_list(svg)
    old_d, old_amp = dl[0][1], dl[1][1]
    assert old_d == L.d_list(L.master(TODAY[24]))[0][1] and old_amp == amp_d, "the masthead holds today's 24 px wordmark"
    out = svg.replace(old_d, d, 1)
    t = L.title_of(svg)
    extra = ". Its wordmark is the redrawn 24 px master (C2, finding FE2-04); the lockmark is unchanged"
    if ". Treatment D" in t:
        t = t.replace(". Treatment D", extra + ". Treatment D") + f". {L.PROPOSAL}"
    else:
        t = t + extra + f". {L.PROPOSAL}"
    return L.retitle(out, t)


def edges(d):
    """Every vertical and horizontal edge of the straight letters (T, H, I, N stems and bars; A's feet and apex): the x of
    each V segment and the ends of each H segment, for the whole-pixel proof."""
    xs = []
    for sp in L.parse(d):
        sig = "".join(c for c, _a in sp)
        if "Q" in sig or "C" in sig:
            continue
        for c, (x0, y0), a in L.segments(sp):
            if c == "V":
                xs.append(("v", x0))
            elif c == "H":
                xs.append(("h", x0))
                xs.append(("h", a[0]))
    return xs


def main():
    res = {}
    for size in (16, 24):
        svg, m = wordmark_svg(size)
        f = L.candidate(f"Wordmark-{size}px", svg)
        d = L.d_list(svg)[0][1]
        today_d = L.d_list(L.master(TODAY[size]))[0][1]
        ex, tx = edges(d), edges(today_d)
        stems = [x for k, x in ex if k == "v"]
        tstems = [x for k, x in tx if k == "v"]
        boxes = sorted([[round(v, 3) for v in L.box(sp)] for sp in L.parse(d)], key=lambda b: (b[0], -b[2]))
        twin = {}
        for name, (ax, bx) in (("O", SPEC[size]["o"]), ("A", SPEC[size]["a"]), ("T", SPEC[size]["t"])):
            for which, src in (("proposed", d), ("today", today_d)):
                subs = L.parse(src)
                tb = {16: {"O": (0, 124.882), "A": (14.77, 73.055), "T": (27.846, 103.27)}, 24: {"O": (0, 178.732), "A": (21.578, 106.211), "T": (40.5, 149.707)}}[size][name]
                x0, x1 = (ax, bx) if which == "proposed" else tb
                one = [sp for sp in subs if abs(L.box(sp)[0] - x0) < 0.01 or (x0 < L.box(sp)[0] < x0 + 12 and L.box(sp)[2] < x0 + (22.1 if size == 24 else 14.1) and L.box(sp)[1] > 3)]
                two = [sp for sp in subs if abs(L.box(sp)[0] - x1) < 0.01 or (x1 < L.box(sp)[0] < x1 + 12 and L.box(sp)[2] < x1 + (22.1 if size == 24 else 14.1) and L.box(sp)[1] > 3)]
                pa = [p for sp in one for p in L.points(sp)]
                pb = [p for sp in two for p in L.points(sp)]
                if len(pa) != len(pb) or not pa:
                    twin[f"{name} {which}"] = "two drawings: the outlines hold different points"
                else:
                    dx = pb[0][0] - pa[0][0]
                    twin[f"{name} {which}"] = {"second_is_first_moved_px": round(dx, 3),
                                               "largest_point_difference_px": round(max(max(abs(q[0] - p[0] - dx), abs(q[1] - p[1])) for p, q in zip(pa, pb)), 3)}
        res[f.name] = {
            "replaces": "work/build/assets/identity/" + TODAY[size],
            "vertical_edges_on_whole_px": [sum(1 for x in stems if x == int(x)), len(stems)],
            "today_vertical_edges_on_whole_px": [sum(1 for x in tstems if abs(x - round(x)) < 1e-9), len(tstems)],
            "h_segment_ends_on_whole_px": [sum(1 for k, x in ex if k == "h" and x == int(x)), sum(1 for k, x in ex if k == "h")],
            "letter_boxes": boxes, "twin_letters": twin, **m,
        }
        p = re.sub(r'fill="(?:currentColor|var\([^"]*\))"', 'fill="#FFFFFF"', svg)
        p = L.retitle(p, f"{TITLE[size]}. Treatment D for Prussian: one color, White. {L.PROPOSAL}")
        L.candidate(f"Wordmark-{size}px-Prussian-White", p)
        for ed, tag in (("color", ""), ("charcoal", "-Charcoal"), ("prussian", "-Prussian-White")):
            s1, sm = s1_svg(size, ed)
            sf = L.candidate(S1[size]["name"] + tag, s1)
            if ed == "color":
                res[sf.name] = {"replaces": "work/build/assets/identity/" + S1[size]["src"], **sm}
    mf = L.candidate("L3-Horizontal-Masthead", masthead_svg())
    L.candidate("L3-Horizontal-Masthead-Prussian-White", masthead_svg("prussian"))
    res[mf.name] = {"replaces": "work/build/assets/identity/lockups/20261110_L3-Horizontal-Master.svg"}
    out = L.OUT / "measures"
    out.mkdir(exist_ok=True)
    (out / "20261215_C2-Measures.json").write_text(json.dumps(res, indent=1))
    for k, v in res.items():
        print(k, {a: b for a, b in v.items() if a != "letter_boxes"})
        for b in v.get("letter_boxes", []):
            print("   ", b)


if __name__ == "__main__":
    main()
