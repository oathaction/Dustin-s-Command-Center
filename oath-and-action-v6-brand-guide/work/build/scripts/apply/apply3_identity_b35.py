"""Apply 3, candidates for B35: the icons at the sizes they live at (findings FE2-19, FE2-24, FE2-25; DR-466).

  1. Four pixel fits of the pillar icons on the 48 px grid with a 2 px line, for 1x screens: CL-019 Explain, CL-020
     Track, CL-021 Connect and CL-022 Act. No shape changes: each is its Civic Line master's drawing (128 units, 0.375 px
     to the unit) set on whole pixels, every straight line 2 px wide on whole pixels, every gap at least 1 px. Act keeps
     today's size. Each is written pixel by pixel, as the 16 and 24 px fits are, in the fits' own file form, in a Black
     and a Red-Black edition.
  2. The two darkest 24 px fits brought toward the rest, as FE2-24 gives them: CL-032 Local reporting (the picture block
     opened to an outline, the second sheet's edge dropped) and CL-039 Feed ranking (each card's short line dropped).
  3. The Search icon at 24 px with its ring on whole pixels, as FE2-25 gives it.

  python3 -I work/build/scripts/apply/apply3_identity_b35.py [--ascii]

Nothing is written under work/build/assets/.
"""
import json
import math
import os
import re
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import apply3_identity_lib as L  # noqa: E402

N, SS, W = 48, 8, 2.0     # the grid, the samples to a pixel, the line in px


# ------------------------------------------------------------------------------------------------ drawing on the grid
def arc(cx, cy, r, a0, a1, steps=48):
    """Points of an arc about (cx, cy), from angle a0 to a1 in degrees, y down, 0 at 3 o'clock, positive clockwise."""
    return [(cx + r * math.cos(math.radians(a0 + (a1 - a0) * i / steps)), cy + r * math.sin(math.radians(a0 + (a1 - a0) * i / steps)))
            for i in range(steps + 1)]


def cubic(p0, p1, p2, p3, steps=32):
    out = []
    for i in range(steps + 1):
        t = i / steps
        u = 1 - t
        out.append((u ** 3 * p0[0] + 3 * u * u * t * p1[0] + 3 * u * t * t * p2[0] + t ** 3 * p3[0],
                    u ** 3 * p0[1] + 3 * u * u * t * p1[1] + 3 * u * t * t * p2[1] + t ** 3 * p3[1]))
    return out


def coverage(strokes):
    """Each pixel's share of ink, 0 to 1, from SS by SS samples at their centers: a sample is ink when it lies within half
    the line's width of a stroke's path. Joins are round; an open end is cut square (butt) unless the stroke says round."""
    k = N * SS
    c = (np.arange(k) + 0.5) / SS
    X, Y = np.meshgrid(c, c)
    ink = np.zeros((k, k), dtype=bool)
    for s in strokes:
        pts = list(s["pts"])
        w = s.get("w", W)
        closed = s.get("closed", False)
        if closed:
            pts = pts + [pts[0]]
        for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
            dx, dy = x1 - x0, y1 - y0
            n2 = dx * dx + dy * dy
            if n2 == 0:
                continue
            t = ((X - x0) * dx + (Y - y0) * dy) / n2
            d2 = (X - x0 - t * dx) ** 2 + (Y - y0 - t * dy) ** 2
            ink |= (t >= 0) & (t <= 1) & (d2 <= (w / 2) ** 2)
        joints = pts if (s.get("caps") == "round" or closed) else pts[1:-1]
        for x, y in joints:
            ink |= (X - x) ** 2 + (Y - y) ** 2 <= (w / 2) ** 2
    return ink.reshape(N, SS, N, SS).mean(axis=(1, 3))


def pixels(strokes, patches=(), mirror=False, threshold=0.5):
    """The grid of ink pixels: every stroke drawn, then each pixel kept where its coverage reaches the threshold.
    patches: (x, y, 0 or 1) set after. mirror: make the grid symmetric about the vertical through x 24."""
    cov = coverage(strokes)
    g = [[1 if cov[y][x] >= threshold - 1e-9 else 0 for x in range(N)] for y in range(N)]
    if mirror:
        for y in range(N):
            for x in range(N // 2):
                v = g[y][x] or g[y][N - 1 - x]
                g[y][x] = g[y][N - 1 - x] = v
    for x, y, v in patches:
        g[y][x] = v
    return g


def runs_d(g):
    """A grid as the fits write it: one run of pixels to a rect, M x y h n v 1 h -n z."""
    out = []
    for y, row in enumerate(g):
        x = 0
        while x < len(row):
            if row[x]:
                x0 = x
                while x < len(row) and row[x]:
                    x += 1
                out.append(f"M{x0} {y}h{x - x0}v1h-{x - x0}z")
            else:
                x += 1
    return "".join(out)


def grid_of(d, n):
    """The grid a fit's d string draws (rects of whole pixels)."""
    g = [[0] * n for _ in range(n)]
    for m in re.finditer(r"M(\d+) (\d+)h(\d+)v(\d+)h-\d+z", d):
        x, y, w, h = (int(v) for v in m.groups())
        for yy in range(y, y + h):
            for xx in range(x, x + w):
                g[yy][xx] = 1
    return g


def ascii_grid(base, accent=None):
    n = len(base)
    rows = []
    for y in range(n):
        rows.append(f"{y:2d} " + "".join("#" if base[y][x] else ("o" if accent and accent[y][x] else ".") for x in range(n)))
    return "\n".join(rows)


def ink_box(*grids):
    xs = [x for g in grids for y, r in enumerate(g) for x, v in enumerate(r) if v]
    ys = [y for g in grids for y, r in enumerate(g) for x, v in enumerate(r) if v]
    return [min(xs), min(ys), max(xs) + 1, max(ys) + 1]


def count(*grids):
    return sum(v for g in grids for r in g for v in r)


def ground_regions(g):
    """How many separate regions of ground a grid has (4-connected), the outside counted once: a gap that fills loses one."""
    n = len(g)
    seen = [[False] * (n + 2) for _ in range(n + 2)]
    def ink(x, y):
        return 0 <= x < n and 0 <= y < n and g[y][x]
    regions = 0
    for sy in range(-1, n + 1):
        for sx in range(-1, n + 1):
            if seen[sy + 1][sx + 1] or ink(sx, sy):
                continue
            regions += 1
            stack = [(sx, sy)]
            seen[sy + 1][sx + 1] = True
            while stack:
                x, y = stack.pop()
                for ax, ay in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)):
                    if -1 <= ax <= n and -1 <= ay <= n and not seen[ay + 1][ax + 1] and not ink(ax, ay):
                        seen[ay + 1][ax + 1] = True
                        stack.append((ax, ay))
    return regions


# ------------------------------------------------------------------------------------------- the four pillar icons
def explain():
    """An open book under three rays. Master, in px: pages from the spine top (24, 23.31) out to (39.66, 17.83), down to
    31.97 and back to the spine at 36.0; the cover from (39.66, 20.57) out to 42.55, down to 35.49 and back to the spine
    at 38.07; the spine; rays at x 24 (10.11 to 15.52) and at 30 degrees either side. Set on whole pixels: page edges at
    x 8 and 40, cover edges at x 5 and 43, the spine on x 24; one clear pixel between page and cover all the way."""
    base = []
    # right page: spine top -> outer top -> down -> back to the spine (the master's two curves, on the grid)
    top = cubic((24, 23), (29, 18.2), (33, 17.6), (40, 18))
    bottom = cubic((40, 32), (33.6, 31.5), (29.2, 31.9), (24, 36))
    base.append({"pts": top + bottom})
    # right cover: stub out from the page, down, and the long curve back to the spine
    cover = [(40, 21), (43, 21), (43, 36)] + cubic((43, 36), (35.8, 35.7), (31.0, 35.0), (24, 39))[1:]
    base.append({"pts": cover})
    base.append({"pts": [(24, 23), (24, 39)]})
    # the two slanted rays are set pixel by pixel in PATCH: a 2 px line, 6 rows tall, stepping 1 px every 2 rows
    accent = [{"pts": [(24, 9), (24, 17)]}]
    return base, accent, True


def track():
    """A route in three runs with a pin at its start and a magnifier at its end. Master, in px: runs at y 19.12, 25.74
    and 32.37 joined by half rounds of radius 3.31; a pin with a round head of radius 2.82 and its tip on the first
    run; a lens of radius 5.29 about (33.73, 26.99) with a handle to the lower right. Set on whole pixels: runs at y 19,
    26 and 33, half rounds of radius 3.5, the lens of radius 5.5 about (33.5, 26.5), the pin's head of radius 3."""
    base = [{"pts": [(13, 19), (21.5, 19)] + arc(21.5, 22.5, 3.5, -90, 90)[1:] + [(8.5, 26)] + arc(8.5, 29.5, 3.5, -90, -270)[1:] + [(27, 33)]},
            {"pts": arc(33.5, 26.5, 5.5, 0, 360), "closed": True}]
    accent = [
        # the handle: a capsule outline from the lens toward the lower right, open at the lens
        {"pts": [(36.2, 32.6), (41.3, 37.9)] + arc(42.6, 36.7, 1.8, 137, -43)[1:] + [(38.8, 30.3)]},
        # the pin: a round head and two sides to a tip on the route's first run
        {"pts": arc(10, 12, 3, 40, -220) + [(10, 18)], "closed": True},
    ]
    return base, accent, False


def connect():
    """Two rings that overlap. Master, in px: radius 11.34 about (15.86, 24.05) and (32.25, 24.05). Set on whole pixels:
    radius 11 about (16, 24) and (32, 24), so each ring's four extremes are 2 px bars on whole pixels and the lens
    between them holds 4 px of ground."""
    base = [{"pts": arc(16, 24, 11, 30, 330)}, {"pts": arc(32, 24, 11, 210, 510)}]
    accent = [{"pts": arc(16, 24, 11, -43.4, 43.4)}, {"pts": arc(32, 24, 11, 136.6, 223.4)}]
    return base, accent, True


def act():
    """A hand that taps: the index finger up through an open ring, three rays at its right, three knuckles stepping down
    to the right, the thumb and the heel below. Master, in px: finger edges at x 18.99 and 22.81 under a round of radius
    1.91; knuckles 3.46 apart at x 26.27, 29.73 and 33.18, their tops at y 22.09, 23.41 and 25.10; a ring of radius 6.17
    about the fingertip; rays from x 29.75. Set on whole pixels: the finger's edges on x 19 and 23, with 2 px of ground
    between them; knuckles 3 px apart on x 26, 29 and 32, each with 1 px of ground; the ring of radius 6 about (21, 15)."""
    base = [
        # the finger: up the right edge from the first knuckle, round the tip, down the left edge to the thumb's root
        {"pts": [(23, 26)] + [(23, 15)] + arc(21, 15, 2, 0, -180)[1:] + [(19, 30)]},
        # three knuckles, each a round top and a short right edge
        {"pts": arc(24.5, 23.5, 1.5, 180, 360) + [(26, 26)]},
        {"pts": arc(27.5, 24.5, 1.5, 180, 360) + [(29, 27)]},
        # the last knuckle runs on down the hand's right side to the wrist
        {"pts": arc(30.5, 26.5, 1.5, 180, 360) + [(32, 32.5)] + cubic((32, 32.5), (32, 33.6), (31.8, 34.4), (31.4, 35.2))[1:] + [(29.8, 39)]},
        # the thumb: from the finger's left edge down to its tip, round it, and down the heel to the wrist
        {"pts": [(19, 29.5), (16.7, 26.2)] + arc(15, 27, 2, -40, -200)[1:] + [(19.4, 39)]},
    ]
    accent = [
        {"pts": arc(21, 15, 6, 48, -228)},
        {"pts": [(30, 15), (35, 15)]},
        # the two slanted rays are set pixel by pixel in PATCH: a 2 px line 3 px long, rising and falling to the right
    ]
    return base, accent, False


PILLARS = [("CL-019", "Explain", explain), ("CL-020", "Track", track), ("CL-021", "Connect", connect), ("CL-022", "Act", act)]
# single pixels set by eye after the first rasters, each with its reason (x, y, ink)
PATCH = {
    "CL-019": {"base": [], "accent": [(x, y, 1) for y0, xs in ((11, (30, 31, 16, 17)), (13, (29, 30, 17, 18)), (15, (28, 29, 18, 19)))
                                      for y in (y0, y0 + 1) for x in xs]},
    "CL-020": {"base": [], "accent": []},
    "CL-021": {"base": [], "accent": []},
    "CL-022": {"base": [], "accent": [(31, 10, 1), (32, 10, 1), (33, 10, 1), (30, 11, 1), (31, 11, 1), (32, 11, 1),
                                      (30, 18, 1), (31, 18, 1), (32, 18, 1), (31, 19, 1), (32, 19, 1), (33, 19, 1)]},
}


def fit_svg(cid, word, base, accent, edition):
    low = cid.lower()
    ed = edition.lower()
    red = "#E63946" if edition == "Red-Black" else "#121212"
    note = ("This black edition is the one the row would draw on a 1x screen." if edition == "Black"
            else "This red-black edition records where the master's red parts fall.")
    desc = (f"Oath &amp; Action Civic Line {cid} {word}, pillar icon for 48 px on 1x screens: a pixel fit with a 2 px line, drawn "
            f"pixel by pixel on the 48 px grid, every feature of the master kept and no shape changed, the master's accent "
            f"parts their own shape in the accent group (B35, finding FE2-19). From 2x the row draws the master with its line "
            f"at 5.33 units. {note} Candidate of December 15, 2026, a proposal. Not a master: the approved drawings stay in "
            f"force until Dustin Cathcart answers by name.")
    return (f'<?xml version="1.0" encoding="UTF-8"?>\n<svg xmlns="http://www.w3.org/2000/svg" id="oa-pillar-icon-{low}-48px-{ed}" '
            f'data-id="{cid}" data-size="48" width="48" height="48" viewBox="0 0 48 48" shape-rendering="crispEdges">\n'
            f'  <title>{word}</title>\n  <desc>{desc}</desc>\n'
            f'  <path id="oa-pillar-icon-{low}-48px-{ed}-accent" data-part="accent" fill="{red}" d="{runs_d(accent)}"/>\n'
            f'  <path id="oa-pillar-icon-{low}-48px-{ed}-base" data-part="base" fill="#121212" d="{runs_d(base)}"/>\n</svg>\n')


def pillar_fits(show=False):
    res = {}
    for cid, word, fn in PILLARS:
        b, a, mirror = fn()
        base = pixels(b, PATCH[cid]["base"], mirror)
        accent = pixels(a, PATCH[cid]["accent"], mirror)
        for y in range(N):                       # a pixel belongs to one part: the base wins where they meet
            for x in range(N):
                if base[y][x]:
                    accent[y][x] = 0
        both = [[base[y][x] or accent[y][x] for x in range(N)] for y in range(N)]
        if show:
            print(cid, word)
            print(ascii_grid(base, accent))
        for ed in ("Black", "Red-Black"):
            svg = fit_svg(cid, word, base, accent, ed)
            (L.OUT).mkdir(parents=True, exist_ok=True)
            (L.OUT / f"{L.DATE}_Pillar-Icon-{cid}-{word}-48px-Fit-{ed}-Candidate.svg").write_text(svg)
        box = ink_box(both)
        res[f"{L.DATE}_Pillar-Icon-{cid}-{word}-48px-Fit-Black-Candidate.svg"] = {
            "adds": True, "ink_box": box, "ink_width": box[2] - box[0], "ink_height": box[3] - box[1],
            "ink_pixels": count(both), "ground_regions": ground_regions(both), "symmetric": mirror}
    return res


# ------------------------------------------------------------------------------------- the two 24 px fits, the ring
FIT24 = L.ASSETS / "civic-line-v6/fit-24"


def edit_fit(src_name, edits, note):
    """A 24 px fit with pixels set: edits is a list of (x0, y0, x1, y1, ink) boxes, ends included."""
    src = (FIT24 / src_name).read_text()
    paths = list(re.finditer(r'(<path\b[^>]*\sd=")([^"]*)(")', src))
    grids = [grid_of(m.group(2), 24) for m in paths]
    before = count(*grids)
    for x0, y0, x1, y1, v in edits:
        for g in grids:
            for y in range(y0, y1 + 1):
                for x in range(x0, x1 + 1):
                    if v == 0:
                        g[y][x] = 0
        if v == 1:
            for y in range(y0, y1 + 1):
                for x in range(x0, x1 + 1):
                    grids[-1][y][x] = 1
    out = src
    for m, g in zip(paths, grids):
        out = out.replace(m.group(0), m.group(1) + runs_d(g) + m.group(3), 1)
    out = re.sub(r"(<desc>)([\s\S]*?)(</desc>)", lambda m: m.group(1) + m.group(2).rstrip() + " " + note + " Candidate of December 15, 2026, "
                 "a proposal. Not a master: the approved drawings stay in force until Dustin Cathcart answers by name." + m.group(3), out, count=1)
    return out, before, count(*grids), grids


def small_fits(show=False):
    res = {}
    # CL-032: the picture block, 5 by 5 px solid at x 16 to 20, rows 12 to 16, opened to an outline; the second sheet's
    # edge at x 3, rows 8 to 17, dropped (FE2-24)
    name = "20261111_Civic-Line-CL-032-Local-Reporting-24px-Fit-Black.svg"
    svg, b, a, g = edit_fit(name, [(17, 13, 19, 15, 0), (3, 8, 3, 17, 0)],
                            "B35 (finding FE2-24): the picture block opened to an outline and the second sheet's edge dropped.")
    (L.OUT / f"{L.DATE}_Civic-Line-CL-032-Local-Reporting-24px-Fit-Candidate.svg").write_text(svg)
    res[f"{L.DATE}_Civic-Line-CL-032-Local-Reporting-24px-Fit-Candidate.svg"] = {
        "replaces": "work/build/assets/civic-line-v6/fit-24/" + name, "ink_pixels_today": b, "ink_pixels": a}
    if show:
        print("CL-032\n" + ascii_grid([[sum(x[y][i] for x in g) for i in range(24)] for y in range(24)]))
    # CL-039: each card's short line dropped, 4 px at x 7 to 10 on rows 5, 12 and 20 (FE2-24)
    name = "20261111_Civic-Line-CL-039-Feed-Ranking-24px-Fit-Black.svg"
    svg, b, a, g = edit_fit(name, [(7, 5, 10, 5, 0), (7, 12, 10, 12, 0), (7, 20, 10, 20, 0)],
                            "B35 (finding FE2-24): each card's short line dropped.")
    (L.OUT / f"{L.DATE}_Civic-Line-CL-039-Feed-Ranking-24px-Fit-Candidate.svg").write_text(svg)
    res[f"{L.DATE}_Civic-Line-CL-039-Feed-Ranking-24px-Fit-Candidate.svg"] = {
        "replaces": "work/build/assets/civic-line-v6/fit-24/" + name, "ink_pixels_today": b, "ink_pixels": a}
    if show:
        print("CL-039\n" + ascii_grid([[sum(x[y][i] for x in g) for i in range(24)] for y in range(24)]))
    # Search: the ring's radius 7 -> 7.5 about (10.5, 10.5); the handle from (16, 16) in place of (15.5, 15.5) (FE2-25)
    sname = "utility/svg-24/20261110_Utility-Search-24px.svg"
    src = (L.ASSETS / sname).read_text()
    out = src
    assert 'r="7"' in out
    out = out.replace('r="7"', 'r="7.5"', 1)
    n_handle = len(re.findall(r"15\.5", out))
    out = re.sub(r"M\s*15\.5[ ,]15\.5", "M16 16", out)
    out = re.sub(r'x1="15\.5" y1="15\.5"', 'x1="16" y1="16"', out)
    res[f"{L.DATE}_Utility-Search-24px-Candidate.svg"] = {"replaces": "work/build/assets/" + sname, "today": src, "handle_points_found": n_handle}
    # the file's record is its comment (it has no title): written again, so the candidate is titled as a proposal and the
    # landing tool, which takes the proposal sentence out, leaves a true one (the creative director's M9)
    comment = ("<!-- Oath & Action utility icon: Search, 24 px. A magnifier with its handle to the lower right. 24-unit grid, 2 px line, "
               "round caps and joins, currentColor, no red. Its ring stands on whole pixels, radius 7.5 about 10.5, 10.5, and its handle "
               "starts at 16, 16 (B35, finding FE2-25): redrawn from option A, the drawing approved by name on November 10, 2026 "
               "(DR-168), whose ring had a radius of 7 and whose handle started at 15.5, 15.5. Candidate of December 15, 2026, a "
               "proposal. Not a master: the approved drawings stay in force until Dustin Cathcart answers by name. -->")
    assert len(re.findall(r"<!--[\s\S]*?-->", out)) == 1
    out = re.sub(r"<!--[\s\S]*?-->", lambda _m: comment, out, count=1)
    (L.OUT / f"{L.DATE}_Utility-Search-24px-Candidate.svg").write_text(out)
    res[f"{L.DATE}_Utility-Search-24px-Candidate.svg"]["candidate"] = out
    return res


def main():
    show = "--ascii" in sys.argv
    res = {}
    res.update(pillar_fits(show))
    res.update(small_fits(show))
    md = L.OUT / "measures"
    md.mkdir(exist_ok=True)
    (md / "20261215_B35-Measures.json").write_text(json.dumps(res, indent=1))
    for k, v in res.items():
        print(k, {a: b for a, b in v.items() if a not in ("today", "candidate")})


if __name__ == "__main__":
    main()
