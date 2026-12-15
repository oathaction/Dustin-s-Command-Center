"""Apply 3, the identity designer's measures from the proof captures, and the board's pictures cut from them.

Reads the captures apply3_identity_capture.cjs took of the proof sheets (<scratch>/cap/), measures each candidate on the
drawn pixels, and writes
  work/boards/apply-3/candidate-masters/measures/20261215_Proof-Measures.json
  work/boards/apply-3/img/20261215_<Decision>-<What>-<Original|Proposed|...>.webp     lossless, each at its capture's pixels
  work/boards/apply-3/identity-shots.json      each picture's size, the device scale it was captured at and its source

  python3 -I work/build/scripts/apply/apply3_identity_measure.py <scratch folder>

A 1x capture is stored at its own pixels. A hard-pixel enlargement repeats each captured pixel as a square.
"""
import json
import pathlib
import sys

from PIL import Image, ImageChops

HERE = pathlib.Path(__file__).resolve()
ROOT = HERE.parents[4]
IMG = ROOT / "work/boards/apply-3/img"
MEAS = ROOT / "work/boards/apply-3/candidate-masters/measures"
SHOTS = ROOT / "work/boards/apply-3/identity-shots.json"
S = pathlib.Path(sys.argv[1]).resolve()
CAP = S / "cap"
D = "20261215"
NP, CH, WH, RED, STONE = (220, 217, 210), (18, 18, 18), (255, 255, 255), (230, 57, 70), (93, 99, 109)
shots = {}
M = {}


def cap(sheet, bid, k):
    return Image.open(CAP / f"{sheet}-{bid}-{k}x.png").convert("RGB")


def cells(sheet):
    return json.loads((CAP / f"{sheet}-cells.json").read_text())


def cell(im, rect, k, pad=0):
    x, y, w, h = rect
    return im.crop((round((x - pad) * k), round((y - pad) * k), round((x + w + pad) * k), round((y + h + pad) * k)))


def save(im, name, scale, source, note=""):
    IMG.mkdir(parents=True, exist_ok=True)
    f = IMG / f"{D}_{name}.webp"
    im.save(f, "WEBP", lossless=True, quality=100, method=6)
    back = Image.open(f).convert("RGB")
    assert back.size == im.size and ImageChops.difference(back, im.convert("RGB")).getbbox() is None, name
    shots[f.name] = {"width": im.width, "height": im.height, "device_scale": scale, "source": source, "note": note}
    return f.name


def big(im, z):
    return im.resize((im.width * z, im.height * z), Image.NEAREST)


def lum(c):
    def f(v):
        v /= 255
        return v / 12.92 if v <= 0.03928 else ((v + 0.055) / 1.055) ** 2.4
    return 0.2126 * f(c[0]) + 0.7152 * f(c[1]) + 0.0722 * f(c[2])


def ratio(a, b):
    la, lb = sorted((lum(a), lum(b)), reverse=True)
    return round((la + 0.05) / (lb + 0.05), 2)


def near(p, c, tol=6):
    return all(abs(p[i] - c[i]) <= tol for i in range(3))


def ink_stats(im, ground, inks):
    """Pixels that are not ground: how many stand at a full ink color, how many are blends, and the ink's box."""
    px = im.load()
    full = part = 0
    xs, ys = [], []
    for y in range(im.height):
        for x in range(im.width):
            p = px[x, y]
            if near(p, ground, 3):
                continue
            xs.append(x)
            ys.append(y)
            if any(near(p, c, 3) for c in inks):
                full += 1
            else:
                part += 1
    box = [min(xs), min(ys), max(xs) + 1, max(ys) + 1] if xs else None
    return {"full_color": full, "blended": part, "share_full": round(full / (full + part), 3) if full + part else None, "ink_box": box}


def differ(a, b):
    if a.size != b.size:
        return {"sizes": [a.size, b.size]}
    d = ImageChops.difference(a, b)
    px = d.load()
    n = mx = 0
    for y in range(d.height):
        for x in range(d.width):
            v = max(px[x, y])
            if v:
                n += 1
                mx = max(mx, v)
    return {"pixels_that_differ": n, "largest_level_difference": mx, "of_pixels": a.width * a.height}


# --------------------------------------------------------------------------------------------------------------- C1
def c1():
    C = cells("c1")
    sizes = (16, 24, 48, 96, 240)
    out = {}
    for g, ground, link in (("np", NP, STONE), ("ch", CH, NP)):
        ink = CH if g == "np" else NP
        for side, word in (("o", "Original"), ("p", "Proposed")):
            for k in (1, 2):
                im = cap("c1", f"c1-{g}-{side}", k)
                save(im, f"C1-Lockmark-Five-Sizes-{'Newsprint' if g == 'np' else 'Charcoal'}-{k}x-{word}", k, f"c1 sheet, block c1-{g}-{side}",
                     "16, 24, 48, 96 and 240 px")
                for i, s in enumerate(sizes):
                    c = cell(im, C[f"c1-{g}-{side}"][i], k)
                    st = ink_stats(c, ground, (ink, RED, link))
                    out[f"{g} {word} {s} px at {k}x"] = st
                    # the middle horizontal link, read down a column half way between the first two node columns
                    px = c.load()
                    x = round(c.width * (0.25 + 0.03))
                    col = [px[x, y] for y in range(c.height)]
                    den = sum(abs(link[j] - ground[j]) for j in range(3))
                    alpha = [min(1.0, sum(abs(p[j] - ground[j]) for j in range(3)) / den) for p in col]
                    mid = c.height // 2
                    band = alpha[mid - max(3, c.height // 12): mid + max(3, c.height // 12) + 1]
                    st["middle_link_width_device_px"] = round(sum(band), 2)
                    st["middle_link_levels"] = [round(a, 2) for a in band if a > 0.02]
    M["C1"] = out
    # hard pixels: 24 and 48 px on the 2x capture, six times; the 96 px sign-off on the 1x capture, four times
    for side, word in (("o", "Original"), ("p", "Proposed")):
        im2 = cap("c1", f"c1-np-{side}", 2)
        strip = [cell(im2, C[f"c1-np-{side}"][i], 2, pad=2) for i in (0, 1, 2)]
        w = sum(s.width for s in strip) + 8 * 2
        sheet = Image.new("RGB", (w, max(s.height for s in strip)), NP)
        x = 0
        for s in strip:
            sheet.paste(s, (x, sheet.height - s.height))
            x += s.width + 8
        save(big(sheet, 6), f"C1-Lockmark-16-24-48px-2x-Hard-Pixels-{word}", 2, f"c1-np-{side} at 2x, cells 16, 24 and 48 px, each pixel six times")
        im1 = cap("c1", f"c1-np-{side}", 1)
        save(big(cell(im1, C[f"c1-np-{side}"][3], 1, pad=2), 4), f"C1-Lockmark-96px-1x-Hard-Pixels-{word}", 1, f"c1-np-{side} at 1x, the 96 px cell, each pixel four times")
        for k in (1, 2):
            save(cap("c1", f"c1-print-{side}", k), f"C1-Lockmark-Print-Sizes-{k}x-{word}", k, f"c1-print-{side}", "0.25 in, 0.50 in and 1 in at 96 px to the inch")
        em = cap("c1", f"c1-email-{side}", 2)
        save(em, f"C1-Email-Masthead-Picture-2x-{word}", 2, f"c1-email-{side} at 2x", "the email's masthead picture, 282 by 48 px made at twice size")
        save(big(em, 2), f"C1-Email-Masthead-Picture-2x-Hard-Pixels-{word}", 2, f"c1-email-{side} at 2x, each pixel twice")


# --------------------------------------------------------------------------------------------------------------- C2
def c2():
    C = cells("c2")
    out = {}
    for g, ground in (("np", NP), ("ch", CH)):
        ink = CH if g == "np" else NP
        gname = "Newsprint" if g == "np" else "Charcoal"
        for side, word in (("o", "Original"), ("p", "Proposed")):
            for k in (1, 2):
                im = cap("c2", f"c2-{g}-{side}", k)
                save(im, f"C2-Wordmark-Small-Masters-{gname}-{k}x-{word}", k, f"c2-{g}-{side}", "the 16 px master at 16 px, the 24 px master at 24 px and at 32 px")
                save(cap("c2", f"c2cut-{g}-{side}", k), f"C2-S1-And-Masthead-{gname}-{k}x-{word}", k, f"c2cut-{g}-{side}", "S1 at 33 and 50 px tall, L3 at 282 by 48 px")
                save(cap("c2", f"c2d-{g}-{side}", k), f"C4-Wordmark-Display-{gname}-{k}x-{word}", k, f"c2d-{g}-{side}", "the display master at 48 and 96 px")
            im = cap("c2", f"c2-{g}-{side}", 1)
            for i, size in ((0, 16), (1, 24)):
                c = cell(im, C[f"c2-{g}-{side}"][i], 1)
                # letters only: leave the red ampersand out of the count
                px = c.load()
                solid = blend = 0
                for y in range(c.height):
                    for x in range(c.width):
                        p = px[x, y]
                        if near(p, ground, 3) or (p[0] > p[1] + 40 and p[0] > p[2] + 40):
                            continue
                        if near(p, ink, 3):
                            solid += 1
                        else:
                            blend += 1
                out[f"{g} {word} {size} px master at 1x"] = {"letters_solid_px": solid, "letters_blended_px": blend,
                                                              "share_solid": round(solid / (solid + blend), 3)}
                if g == "np":
                    save(big(c, 8 if size == 16 else 6), f"C2-Wordmark-{size}px-1x-Hard-Pixels-{word}", 1,
                         f"c2-np-{side} at 1x, the {size} px cell, each pixel {'eight' if size == 16 else 'six'} times")
    M["C2"] = out


# --------------------------------------------------------------------------------------------------------------- C4
def c4():
    C = cells("c4")
    out = {}
    for g, gname in (("np", "Newsprint"), ("ch", "Charcoal"), ("red", "Red")):
        for k in (1, 2):
            a, b = cap("c4", f"c4-{g}-o", k), cap("c4", f"c4-{g}-p", k)
            save(a, f"C4-Amp-B-Sizes-{gname}-{k}x-Original", k, f"c4-{g}-o", "48, 96, 240 and 480 px" if g != "red" else "48, 96 and 240 px")
            save(b, f"C4-Amp-B-Sizes-{gname}-{k}x-Proposed", k, f"c4-{g}-p")
    # the count of pixels the change moves: each drawing alone on a page at one place; the original drawn twice is the noise
    X = cells("c4x-o")["x"]
    for k in (1, 2):
        o, p, o2 = cap("c4x-o", "x", k), cap("c4x-p", "x", k), cap("c4x-o2", "x", k)
        for i, rect in enumerate(X):
            s = (48, 96, 240, 480)[i]
            out[f"{s} px at {k}x: original against proposed"] = differ(cell(o, rect, k), cell(p, rect, k))
            out[f"{s} px at {k}x: original against itself, drawn again"] = differ(cell(o, rect, k), cell(o2, rect, k))
    for side, word in (("o", "Original"), ("p", "Proposed")):
        save(cap("c4", f"c4-edge-{side}", 2), f"C4-Amp-B-Inner-Edge-24-Times-{word}", 2, f"c4-edge-{side} at 2x", "the inner edge of the arm, 24 times at true size, the outline's points in red")
    M["C4"] = out


def c5():
    for g, gname in (("np", "Newsprint"), ("ch", "Charcoal")):
        for side, word in (("o", "Original"), ("p", "Proposed")):
            for k in (1, 2):
                save(cap("c5", f"c5-{g}-{side}", k), f"C5-Hinge-Diagram-1100px-{gname}-{k}x-{word}", k, f"c5-{g}-{side}", "the display master 1,100 px wide")
    for side, word in (("o", "Original"), ("p", "Proposed")):
        for k in (1, 2):
            save(cap("c5", f"c5-min-{side}", k), f"C5-Hinge-Diagram-533px-{k}x-{word}", k, f"c5-min-{side}", "at its minimum, 533 px wide")
    a, b = cap("c5", "c5-np-o", 1), cap("c5", "c5-np-p", 1)
    d = ImageChops.difference(a, b).getbbox()
    M["C5"] = {"box_of_changed_pixels_in_the_1100_px_block_at_1x": list(d) if d else None, "block_size": list(a.size)}


def c3():
    for g, gname in (("np", "Newsprint"), ("ch", "Charcoal")):
        for side, word in (("o", "Original"), ("p", "Proposed")):
            for k in (1, 2):
                save(cap("c3", f"c3-{g}-{side}", k), f"C3-L4-L7-L5-{gname}-{k}x-{word}", k, f"c3-{g}-{side}", "L4 at 304 px, L7 Track with its word at 17 px, L5 at 388 px")
    for k in (1, 2):
        for side, word in (("o", "Original"), ("p", "Proposed")):
            save(cap("c3", f"c3-l7x-{side}", k), f"C3-L7-Explain-Connect-Act-{k}x-{word}", k, f"c3-l7x-{side}", "L7 for Explain, Connect and Act with each word at 17 px")
        save(cap("c3", "c3-l7-p", k), f"C3-L7-Four-Files-{k}x-Proposed", k, "c3-l7-p", "each file with the wordmark 44 px tall, and with its word at 13 px")
        save(cap("c3", "c3-l6-o", k), f"C3-L6-884px-{k}x-Original", k, "c3-l6-o")
        save(cap("c3", "c3-l6-p", k), f"C3-L6-884px-{k}x-Proposed", k, "c3-l6-p")
    C = cells("c3")
    out = {}
    for g in ("np", "ch"):
        a, b = cap("c3", f"c3-{g}-o", 2), cap("c3", f"c3-{g}-p", 2)
        ground = NP if g == "np" else CH
        for i, name in enumerate(("L4", "L7 Track", "L5")):
            ra, rb = C[f"c3-{g}-o"][i], C[f"c3-{g}-p"][i]
            ia, ib = ink_stats(cell(a, ra, 2, pad=2), ground, ()), ink_stats(cell(b, rb, 2, pad=2), ground, ())
            out[f"{g} {name}: ink box at 2x, original then proposed (device px inside the cell)"] = [ia["ink_box"], ib["ink_box"]]
            out[f"{g} {name}: cell size in CSS px, original then proposed"] = [ra[2:], rb[2:]]
    live = json.loads((CAP / "c3-measures.json").read_text())
    mine = json.loads((MEAS / "20261215_C3-Measures.json").read_text())
    for w, v in live.items():
        m = mine[f"{D}_L7-Section-Masthead-{w.title()}-Candidate.svg"]
        track = 0.08 * 82.8
        out[f"L7 {w}: the live word's width less its last tracking, and the file's advance (units of 82.8)"] = [round(v["width_with_last_tracking"] - track, 2), m["word_advance_units"]]
    M["C3"] = out


# --------------------------------------------------------------------------------------------------------------- C6
def c6():
    out = {}
    for side, word in (("o", "Original"), ("p", "Proposed")):
        for k in (1, 2):
            save(cap("c6", f"c6-np-{side}", k), f"C6-Hinge-Headlines-Newsprint-{k}x-{word}", k, f"c6-np-{side}", "title 56 px, section 44 px, H3 26 px")
            save(cap("c6", f"c6-more-{side}", k), f"C6-H3-32px-And-H4-Newsprint-{k}x-{word}", k, f"c6-more-{side}")
            save(cap("c6", f"c6-h3-{side}", k), f"C6-H3-26px-Newsprint-{k}x-{word}", k, f"c6-h3-{side}")
        im = cap("c6", f"c6-h3-{side}", 1)
        # the second line, where B stands: its lower half, and the 150 px that hold B and the next word
        line = im.crop((0, im.height // 2, min(im.width, 150), im.height))
        save(big(line, 8), f"C6-H3-26px-Newsprint-1x-Eight-Times-{word}", 1, f"c6-h3-{side} at 1x, the second line's first 150 px, each pixel eight times")
    for g, gname, ground in (("wh", "White", WH), ("ch", "Charcoal", CH)):
        for k in (1, 2):
            save(cap("c6", f"c6-{g}-s", k), f"C6-H3-26px-{gname}-{k}x-Stays-Red", k, f"c6-{g}-s")
            for side, word in (("o", "Red"), ("p", "Ink")):
                save(cap("c6", f"c6-small-{g}-{side}", k), f"C6-Second-Ask-17px-{gname}-{k}x-{word}", k, f"c6-small-{g}-{side}", "Illustrative: a hinge line at 17 px bold")
    # measures on the drawn pixels
    def b_pixels(im, ground):
        px = im.load()
        red = key = other = 0
        xs = []
        for y in range(im.height // 2, im.height):
            for x in range(0, min(im.width, 40 * (im.width // 300 + 1))):
                p = px[x, y]
                if near(p, RED, 10):
                    red += 1
                    xs.append(x)
        return red, xs
    for k in (1, 2):
        im = cap("c6", "c6-h3-o", k)
        px = im.load()
        red, xs = b_pixels(im, NP)
        x0, x1 = (min(xs), max(xs)) if xs else (0, 0)
        # B's own box: columns from the first to the last red pixel, widened by the keyline
        box = (max(0, x0 - 2 * k), im.height // 2, x1 + 2 * k + 1, im.height)
        dark = sum(1 for y in range(box[1], box[3]) for x in range(box[0], box[2]) if near(px[x, y], CH, 40))
        blend = sum(1 for y in range(box[1], box[3]) for x in range(box[0], box[2])
                    if not near(px[x, y], NP, 3) and not near(px[x, y], RED, 10) and not near(px[x, y], CH, 40))
        out[f"H3 26 px, original, at {k}x: B's pixels"] = {"pillar_red": red, "charcoal_keyline": dark, "blends": blend,
                                                         "share_red": round(red / max(1, red + dark + blend), 3)}
    for style, bid in (("H3 26 px", "c6-h3-o"),):
        for k in (1, 2):
            im = cap("c6", bid, k)
            px = im.load()
            # keyline width: on each row of B, the run of Charcoal before the first red pixel
            runs = []
            for y in range(im.height // 2, im.height):
                row = [px[x, y] for x in range(min(im.width, 60 * k))]
                reds = [i for i, p in enumerate(row) if near(p, RED, 10)]
                if not reds:
                    continue
                i = reds[0] - 1
                n = 0
                while i >= 0 and near(row[i], CH, 60):
                    n += 1
                    i -= 1
                if n:
                    runs.append(n)
            out[f"{style} at {k}x: keyline run before the first red pixel of a row, device px"] = {"median": sorted(runs)[len(runs) // 2] if runs else None,
                                                                                                    "rows": len(runs)}
    out["contrast, from the token colors as drawn"] = {
        "Pillar Red on Newsprint": ratio(RED, NP), "Charcoal keyline on Newsprint": ratio(CH, NP), "headline ink on Newsprint": ratio(CH, NP),
        "Pillar Red on White": ratio(RED, WH), "Pillar Red on Charcoal": ratio(RED, CH)}
    # the colors met on the captures: the most common non-ground color in B's columns
    for bid, ground, name in (("c6-h3-p", NP, "proposed on Newsprint"), ("c6-h3-wh", WH, "on White"), ("c6-h3-ch", CH, "on Charcoal"), ("c6-h3-o", NP, "original on Newsprint")):
        im = cap("c6", bid, 2)
        px = im.load()
        cnt = {}
        for y in range(im.height // 2, im.height):
            for x in range(0, 44):
                p = px[x, y]
                if not near(p, ground, 3):
                    cnt[p] = cnt.get(p, 0) + 1
        top = sorted(cnt.items(), key=lambda t: -t[1])[:2]
        out[f"B {name}, at 2x: its two most common colors and each one's contrast with the ground"] = [[list(c), n, ratio(c, ground)] for c, n in top]
    M["C6"] = out


# --------------------------------------------------------------------------------------------------------------- B35
def b35():
    C = cells("b35")
    out = {}
    names = ("Explain", "Track", "Connect", "Act")
    for g, gname, ground in (("np", "Newsprint", NP), ("ch", "Charcoal", CH)):
        ink = CH if g == "np" else NP
        for side, word in (("o", "Original"), ("p", "Proposed")):
            for k in (1, 2):
                im = cap("b35", f"b35-row-{g}-{side}", k)
                save(im, f"B35-Pillar-Row-48px-{gname}-{k}x-{word}", k, f"b35-row-{g}-{side}")
                for i, nm in enumerate(names):
                    st = ink_stats(cell(im, C[f"b35-row-{g}-{side}"][i], k), ground, (ink,))
                    out[f"{gname} {word} {nm} at {k}x"] = st
                save(cap("b35", f"b35-41-{g}-{side}", k), f"B35-Symbols-24px-All-41-{gname}-{k}x-{word}", k, f"b35-41-{g}-{side}")
                save(cap("b35", f"b35-small-{g}-{side}", k), f"B35-Two-Fits-And-Search-24px-{gname}-{k}x-{word}", k, f"b35-small-{g}-{side}", "CL-032, CL-039 and Search at 24 px")
            if g == "np":
                im = cap("b35", f"b35-row-np-{side}", 1)
                icons = [cell(im, C[f"b35-row-np-{side}"][i], 1) for i in range(4)]
                sheet = Image.new("RGB", (4 * 48 + 3 * 8, 48), NP)
                for i, ic in enumerate(icons):
                    sheet.paste(ic, (i * 56, 0))
                save(big(sheet, 6), f"B35-Pillar-Icons-48px-1x-Hard-Pixels-{word}", 1, f"b35-row-np-{side} at 1x, the four icons, each pixel six times")
                sm = cap("b35", f"b35-small-np-{side}", 1)
                save(big(sm, 7), f"B35-Two-Fits-And-Search-24px-1x-Hard-Pixels-{word}", 1, f"b35-small-np-{side} at 1x, each pixel seven times")
                rb = cap("b35", f"b35-rb-{side}", 1)
                save(rb, f"B35-Pillar-Icons-48px-Red-Black-1x-{word}", 1, f"b35-rb-{side}", "the Red-Black edition at 48 px")
                rbs = Image.new("RGB", (4 * 48 + 3 * 8, 48), NP)      # the four icons 8 px apart, so six times fits the column
                for i in range(4):
                    rbs.paste(cell(rb, C[f"b35-rb-{side}"][i], 1), (i * 56, 0))
                save(big(rbs, 6), f"B35-Pillar-Icons-48px-Red-Black-1x-Hard-Pixels-{word}", 1, f"b35-rb-{side} at 1x, the four icons, each pixel six times")
    # the 41 at 2x: ground regions closed in each drawing, line as filed and at 4.3 units
    for side in ("o", "p"):
        im = cap("b35", f"b35-41-np-{side}", 2)
        regs = []
        for rect in C[f"b35-41-np-{side}"]:
            c = cell(im, rect, 2)
            regs.append(_regions(c, NP))
        out[f"41 symbols at 2x, {'line as filed' if side == 'o' else 'line at 4.3 units'}: closed ground regions in each"] = regs
    a, b = out["41 symbols at 2x, line as filed: closed ground regions in each"], out["41 symbols at 2x, line at 4.3 units: closed ground regions in each"]
    out["41 symbols: index of each drawing that loses a closed region at 4.3 units"] = [i for i, (x, y) in enumerate(zip(a, b)) if y < x]
    M["B35"] = out


def _regions(im, ground):
    """Closed regions of ground inside a drawing (4-connected, the outside left out), on pixels at least half ground."""
    w, h = im.size
    px = im.load()
    den = 3 * 255
    g = [[sum(abs(px[x, y][j] - ground[j]) for j in range(3)) / sum(abs(18 - ground[j]) for j in range(3)) < 0.5 for x in range(w)] for y in range(h)]
    seen = [[False] * w for _ in range(h)]
    closed = 0
    for sy in range(h):
        for sx in range(w):
            if not g[sy][sx] or seen[sy][sx]:
                continue
            stack, edge = [(sx, sy)], False
            seen[sy][sx] = True
            while stack:
                x, y = stack.pop()
                if x in (0, w - 1) or y in (0, h - 1):
                    edge = True
                for ax, ay in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)):
                    if 0 <= ax < w and 0 <= ay < h and g[ay][ax] and not seen[ay][ax]:
                        seen[ay][ax] = True
                        stack.append((ax, ay))
            if not edge:
                closed += 1
    return closed


def r14():
    out = {}
    for scheme in ("light", "dark"):
        im = Image.open(CAP / f"r14-forced-{scheme}.png").convert("RGB")
        save(im, f"R14-Forced-Colors-{scheme.title()}-Candidates", 1, f"r14 sheet under forced colors, {scheme}")
        cnt = im.getcolors(maxcolors=1 << 20)
        cnt.sort(reverse=True)
        ground, ink = cnt[0][1], cnt[1][1]
        reddish = sum(n for n, c in cnt if c[0] > c[1] + 50 and c[0] > c[2] + 50)
        off_axis = 0
        for n, c in cnt:      # every pixel should lie on the line from the ground to the ink (a blend of the two)
            t = [(c[j] - ground[j]) / (ink[j] - ground[j]) for j in range(3) if ink[j] != ground[j]]
            if t and (max(t) - min(t) > 0.08 or min(t) < -0.05 or max(t) > 1.05):
                off_axis += n
        out[scheme] = {"ground": list(ground), "ink": list(ink), "contrast": ratio(ground, ink), "reddish_pixels": reddish,
                       "pixels_off_the_ground_to_ink_line": off_axis, "pixels": im.width * im.height}
    save(Image.open(CAP / "r14-plain.png").convert("RGB"), "R14-Candidates-As-Placed-Newsprint", 1, "r14 sheet, no forced colors")
    M["R14"] = out


def main():
    for fn in (c1, c2, c4, c5, c3, c6, b35, r14):
        fn()
    MEAS.mkdir(parents=True, exist_ok=True)
    (MEAS / f"{D}_Proof-Measures.json").write_text(json.dumps(M, indent=1))
    old = json.loads(SHOTS.read_text()) if SHOTS.exists() else {}
    old.update(shots)
    SHOTS.write_text(json.dumps(old, indent=1))
    print(f"{len(shots)} pictures written, {sum((IMG / f).stat().st_size for f in shots):,} bytes")


if __name__ == "__main__":
    main()
