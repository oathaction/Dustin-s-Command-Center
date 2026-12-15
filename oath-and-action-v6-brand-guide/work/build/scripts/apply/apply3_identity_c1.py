"""Apply 3, candidate C1: the lockmark's two smooth masters on the approved proportions (finding FE2-02, DR-467).

  Smooth display   field 48 units; node centers at 4.5, 23.5 and 42.5; nodes of radius 3.5; a lever of radius 4.5; links
                   1 unit wide. The 48 px pixel master's own centers and sizes (DR-131), with true circles.
  Smooth small     field 24 units; centers at 3.5, 11.5 and 19.5; nodes of radius 2.5; a lever of radius 3.5; links 1 unit
                   wide. The 24 px pixel master's own centers and sizes, with true circles.

Each link is a filled bar from node center to node center, as the pixel masters draw it, so it scales with the mark in
every tool and prints at a true width. Each node and the lever is one outline, a true circle, in the form of the 24 px
and 48 px masters the build reads today. Colors as every lockmark master carries them: links var(--link), nodes
currentColor, the lever var(--lever).

Also written: the all-White twins for Prussian, and L3's print lockup with the smooth display lockmark in the lockmark's
box (the same box: 218.18 units, 48/22 cap heights), with C4's straight edge in ampersand B unless --without-c4.

  python3 -I work/build/scripts/apply/apply3_identity_c1.py [--without-c4]

Nothing is written under work/build/assets/. Today's 16 px master stays from 16 to 23 px on every screen (the creative
director's ruling of December 10, DR-467), and the three pixel masters keep their 1x screens.
"""
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import apply3_identity_lib as L  # noqa: E402
import apply3_identity_c4 as C4  # noqa: E402

SPEC = {
    "display": {"field": 48, "centers": (4.5, 23.5, 42.5), "node_r": 3.5, "lever_r": 4.5, "link": 1.0},
    "small": {"field": 24, "centers": (3.5, 11.5, 19.5), "node_r": 2.5, "lever_r": 3.5, "link": 1.0},
}
TITLES = {
    "display": ("Lockmark, smooth display master (C1, finding FE2-02): the 48 px master's proportions with true circles. "
                "Field 48 units; node centers at 4.5, 23.5 and 42.5; nodes of radius 3.5; a lever of radius 4.5; links 1 unit "
                "wide. For 49 px and up on a 1x screen, 48 px and up on a denser screen, the 96 px sign-off, and print "
                "from 0.50 in"),
    "small": ("Lockmark, smooth small master (C1, finding FE2-02): the 24 px master's proportions with true circles. "
              "Field 24 units; node centers at 3.5, 11.5 and 19.5; nodes of radius 2.5; a lever of radius 3.5; links 1 unit "
              "wide. For 24 to 47 px on a denser screen and print from 0.25 in. Under 24 px the 16 px master serves every "
              "screen"),
}


def n(v):
    return L.fmt(v)


def disc(cx, cy, r):
    """A true circle as one outline, two half arcs, in the form the 24 px and 48 px masters give each node (DR-145): one
    path to a node in the currentColor group, and the lever its own path. The build's readers of those masters
    (stage_c_identity_ch17.lever_layer among them) read this form as it stands."""
    return f"M{n(cx - r)} {n(cy)}A{n(r)} {n(r)} 0 1 0 {n(cx + r)} {n(cy)}A{n(r)} {n(r)} 0 1 0 {n(cx - r)} {n(cy)}Z"


def body(kind):
    """The drawing without its <svg> wrapper: six links, eight nodes, the lever."""
    s = SPEC[kind]
    c0, c1, c2 = s["centers"]
    h = s["link"] / 2
    span = c2 - c0
    links = []
    for c in (c0, c1, c2):
        links.append(f'<rect x="{n(c0)}" y="{n(c - h)}" width="{n(span)}" height="{n(s["link"])}"/>')
        links.append(f'<rect x="{n(c - h)}" y="{n(c0)}" width="{n(s["link"])}" height="{n(span)}"/>')
    nodes = [f'<path d="{disc(x, y, s["node_r"])}"/>'
             for y in (c0, c1, c2) for x in (c0, c1, c2) if not (x == c2 and y == c2)]
    return (f'<g fill="var(--link,#5D636D)">{"".join(links)}</g><g fill="currentColor">{"".join(nodes)}</g>'
            f'<path fill="var(--lever,#E63946)" d="{disc(c2, c2, s["lever_r"])}"/>')


def smooth(kind):
    f = SPEC[kind]["field"]
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {f} {f}"><title>x</title>{body(kind)}</svg>')


def l3_print(svg, with_c4=True):
    """Today's L3 print lockup with the smooth display lockmark in the lockmark's own box."""
    m = re.search(r'<svg x="([\d.-]+)" y="([\d.-]+)" width="([\d.]+)" height="([\d.]+)" viewBox="0 0 123\.5 123\.5" overflow="visible">[\s\S]*?</svg>', svg)
    assert m, "the lockmark's nested drawing was not found"
    x, y, w, h = m.group(1), m.group(2), m.group(3), m.group(4)
    new = f'<svg x="{x}" y="{y}" width="{w}" height="{h}" viewBox="0 0 48 48">{body("display")}</svg>'
    out = svg.replace(m.group(0), new)
    if with_c4:
        out, _m = C4.straighten(out)
    return out, {"lockmark_box": [float(x), float(y), float(w), float(h)], "units_per_lockmark_unit": float(w) / 48}


def main():
    with_c4 = "--without-c4" not in sys.argv
    res = {}
    for kind, name in (("display", "Lockmark-Smooth-Display"), ("small", "Lockmark-Smooth-Small")):
        svg = L.retitle(smooth(kind), f"{TITLES[kind]}. {L.PROPOSAL}")
        f = L.candidate(name, svg)
        p = L.candidate(name + "-Prussian-White", L.prussian(svg).replace(f". {L.PROPOSAL}. Treatment D for Prussian: one color, White",
                                                                           f". Treatment D for Prussian: one color, White. {L.PROPOSAL}"))
        s = SPEC[kind]
        pitch = s["centers"][1] - s["centers"][0]
        res[f.name] = {"field": s["field"], "centers": s["centers"], "node_diameter": 2 * s["node_r"], "lever_diameter": 2 * s["lever_r"],
                       "link": s["link"], "node_diameter_over_pitch": round(2 * s["node_r"] / pitch, 3),
                       "ink_box": [s["centers"][0] - s["node_r"], s["centers"][0] - s["node_r"], s["centers"][2] + s["lever_r"], s["centers"][2] + s["lever_r"]],
                       "bytes": len(svg.encode()), "prussian_twin": p.name}
    # L3's print lockup
    src = "lockups/20261110_L3-Horizontal-Print-Master.svg"
    svg, m = l3_print(L.master(src), with_c4)
    title = ("L3 horizontal lockup, print master at the masthead's proportion: the wordmark's display master, 0.60 cap height "
             "of space and the lockmark's smooth display master at 48/22 cap heights, as in the 282 px masthead, centered on "
             "the capitals. For print, for a denser screen at the masthead, and for widths other than the masthead's 282 px. "
             "C1 (finding FE2-02): the smooth display lockmark in the lockmark's box, the box unchanged"
             + ("; C4 (finding FE2-11): ampersand B's inner edge straight" if with_c4 else "") + f". {L.PROPOSAL}")
    svg = L.retitle(svg, title)
    f = L.candidate("L3-Horizontal-Print", svg)
    psrc = "prussian/20261110_L3-Horizontal-Print-Master-Prussian-White.svg"
    psvg, _m = l3_print(L.master(psrc), with_c4)
    psvg = re.sub(r'fill="(?:currentColor|var\([^"]*\))"', 'fill="#FFFFFF"', psvg)
    psvg = L.retitle(psvg, title.replace(f". {L.PROPOSAL}", f". Treatment D for Prussian: one color, White. {L.PROPOSAL}"))
    pf = L.candidate("L3-Horizontal-Print-Prussian-White", psvg)
    res[f.name] = {"replaces": "work/build/assets/identity/" + src, **m, "prussian_twin": pf.name,
                   "link_width_in_lockup_units": round(m["units_per_lockmark_unit"], 3),
                   "link_px_at_282_wide": round(m["units_per_lockmark_unit"] * 282 / 1256.49, 3)}
    out = L.OUT / "measures"
    out.mkdir(exist_ok=True)
    (out / "20261215_C1-Measures.json").write_text(json.dumps(res, indent=1))
    print(json.dumps(res, indent=1))


if __name__ == "__main__":
    main()
