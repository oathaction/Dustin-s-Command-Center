"""Apply 3, candidate C4: ampersand B's inner edge made straight (finding FE2-11, DR-467).

On the inner edge of B's arm the display outline runs two curves where the edge is a straight vertical. This script
replaces them with one straight segment in the display master and in every master IN USE that carries the same outline,
and writes each as a candidate. It measures how far the old curves leave the straight line, in units of B's 100.

  python3 -I work/build/scripts/apply/apply3_identity_c4.py            write the candidates and print the measures
  python3 -I work/build/scripts/apply/apply3_identity_c4.py --survey   list every file under assets/identity/ that carries
                                                                      the outline, in use or kept as a record

straighten(svg) is imported by the other candidate scripts, so a candidate built from several masters carries the edge.
Nothing is written under work/build/assets/.
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import apply3_identity_lib as L  # noqa: E402

# The masters in use that carry ampersand B's display outline at the approved width (stage_a_identity_lib.py's tables
# WM, AMP, S1, L3["print"], L8["today"], BADGE, HINGE). Records and the condensed proposals stay as they are.
IN_USE = [
    ("ampersand/20261028_Amp-B-Display-Master.svg", "Amp-B-Display"),
    ("wordmark/20261028_Wordmark-Display-Master.svg", "Wordmark-Display"),
    ("lockups/20261107_S1-Stacked-Master.svg", "S1-Stacked-Display"),
    ("lockups/20261107_S1-Stacked-Master-Charcoal.svg", "S1-Stacked-Display-Charcoal"),
    ("lockups/20261028_L8-Monogram-Master.svg", "L8-Monogram"),
    ("badge/20261028_Hinge-Badge-Display-Master.svg", "Hinge-Badge-Display"),
    ("hinge/20261028_Hinge-Diagram-V2-Compact-Master.svg", "Hinge-Diagram-V2-Compact"),
    # two more carry it and are written by the scripts that own their other change:
    #   lockups/20261110_L3-Horizontal-Print-Master.svg     apply3_identity_c1.py (the smooth lockmark and this edge)
    #   hinge/20261028_Hinge-Diagram-V2-Display-Master.svg  apply3_identity_c5.py (IMPROVE and this edge)
]
PRUSSIAN = {"Amp-B-Display": "prussian/20261028_Amp-B-Display-Master-Prussian-White.svg",
            "Wordmark-Display": "prussian/20261028_Wordmark-Display-Master-Prussian-White.svg",
            "S1-Stacked-Display": "prussian/20261107_S1-Stacked-Master-Prussian-White.svg",
            "L8-Monogram": "prussian/20261028_L8-Monogram-Master-Prussian-White.svg",
            "Hinge-Badge-Display": "prussian/20261028_Hinge-Badge-Display-Master-Prussian-White.svg",
            "Hinge-Diagram-V2-Compact": "prussian/20261028_Hinge-Diagram-V2-Compact-Master-Prussian-White.svg"}
NOTE = ("C4 (finding FE2-11): on the inner edge of ampersand B's arm, two curves replaced by one straight segment; the "
        "edge moves {dev} units of B's 100 at most")


def _runs(sp, scale):
    """Runs of curves that stand in for one straight vertical: 2 curves (or 2 with a zero-length line between them)
    whose first and last points share an x, every point between them within 0.3 units of it, and a rise over 3 units."""
    segs = L.segments(sp)
    found = []
    for i in range(1, len(segs)):
        for n in (2, 3):
            run = segs[i:i + n]
            if len(run) < n or run[0][0] != "C" or run[-1][0] != "C":
                continue
            if n == 3 and not (run[1][0] == "L" and abs(run[1][2][0] - run[1][1][0]) < 1e-6 and abs(run[1][2][1] - run[1][1][1]) < 1e-6):
                continue
            x0, y0 = run[0][1]
            x1, y1 = run[-1][2][-2], run[-1][2][-1]
            if abs(x0 - x1) > 0.006 * scale or abs(y1 - y0) < 3 * scale:
                continue
            xs = [v for s in run for v in s[2][0::2]]
            if max(abs(v - x0) for v in xs) > 0.3 * scale or max(abs(v - x0) for v in xs) == 0:
                continue
            found.append((i, n, x0, y0, x1, y1))
    return found


def _deviation(sp, i, n, x_edge):
    """How far the run's curves leave the straight line, measured along the curves (not at their handles)."""
    part = [("M", list(L.segments(sp)[i][1]))] + [(c, a) for c, _s, a in L.segments(sp)[i:i + n]]
    return max(abs(p[0] - x_edge) for p in L.flatten(part, steps=400))


def straighten(svg, report=None):
    """The file with B's inner edge straight. Returns (svg, [measures]); raises if no file path carries the run once."""
    out, measures = svg, []
    for tag, d in L.d_list(svg):
        subs = L.parse(d)
        changed, surgery = False, None
        for si, sp in enumerate(subs):
            b = L.box(sp)
            scale = (b[3] - b[1]) / 102.68          # B's outline stands 102.68 units tall on its 100 units
            runs = _runs(sp, scale) if 0.5 < scale < 3 else []
            if len(runs) != 1:
                continue
            i, n, x0, y0, x1, y1 = runs[0]
            dev = _deviation(sp, i, n, x0) / scale
            uses_v = any(c == "V" for c, _a in sp)
            seg = ("V", [y1]) if uses_v else ("L", [x0, y1])
            run_text = L.write([sp[i:i + n]])
            subs[si] = sp[:i] + [seg] + sp[i + n:]
            # change the file's own text at the run alone, so no other character of the path moves
            if d.count(run_text) == 1:
                surgery = d.replace(run_text, L.write([[seg]]))
            measures.append({"scale": round(scale, 4), "edge_x": round(x0, 3), "from_y": round(y0, 3), "to_y": round(y1, 3),
                             "end_x_was": round(x1, 3), "segments_removed": n, "deviation_units_of_100": round(dev, 4)})
            changed = True
        if changed:
            new_d = surgery if surgery is not None else L.write(subs)
            out = out.replace(tag, tag.replace(d, new_d), 1)
    if len(measures) != 1:
        raise ValueError(f"expected the run once, found it {len(measures)} times")
    if report is not None:
        report.extend(measures)
    return out, measures


def survey():
    import glob
    rows = []
    for f in sorted(glob.glob(str(L.ID_DIR / "*/*.svg"))):
        rel = os.path.relpath(f, L.ID_DIR)
        try:
            _s, m = straighten(open(f).read())
            rows.append((rel, m[0]))
        except ValueError:
            pass
    return rows


def main():
    if "--survey" in sys.argv:
        for rel, m in survey():
            print(f"{rel:78s} scale {m['scale']:<7} edge x {m['edge_x']:<8} deviation {m['deviation_units_of_100']}")
        return
    res = {}
    for rel, name in IN_USE:
        svg, m = straighten(L.master(rel))
        dev = m[0]["deviation_units_of_100"]
        title = f"{L.title_of(svg)}. {NOTE.format(dev=f'{dev:.3f}')}. {L.PROPOSAL}"
        svg = L.retitle(svg, title)
        f = L.candidate(name, svg)
        res[f.name] = {"replaces": "work/build/assets/identity/" + rel, **m[0]}
        if name in PRUSSIAN:
            p_svg, pm = straighten(L.master(PRUSSIAN[name]))
            p_svg = L.retitle(p_svg, f"{L.title_of(p_svg)}. {NOTE.format(dev=f'{dev:.3f}')}. {L.PROPOSAL}")
            # the twin must be the candidate with every paint White: prove it, then write the file's own twin
            assert L.d_list(p_svg)[-1][1] == L.d_list(svg)[-1][1] or [d for _t, d in L.d_list(p_svg)] == [d for _t, d in L.d_list(svg)], name
            pf = L.candidate(name + "-Prussian-White", p_svg)
            res[pf.name] = {"replaces": "work/build/assets/identity/" + PRUSSIAN[name], **pm[0]}
    out = L.OUT / "measures"
    out.mkdir(exist_ok=True)
    (out / "20261215_C4-Measures.json").write_text(json.dumps(res, indent=1))
    for k, v in res.items():
        print(f"{k:70s} deviation {v['deviation_units_of_100']} of 100, edge x {v['edge_x']}, y {v['from_y']} to {v['to_y']}")


if __name__ == "__main__":
    main()
