"""Apply 3, the identity designer's proof sheets (December 15, 2026).

Writes one HTML sheet for each decision into a scratch folder, original over proposal at actual sizes on Newsprint and
Charcoal, and the capture jobs that apply3_identity_capture.cjs runs at device scale 1 and 2. Each sheet reads today's
masters from work/build/assets/ and the candidates from work/boards/apply-3/candidate-masters/. Where the proposal
differs by screen (C1, B35), the sheet carries both drawings and a media query shows the one the proposal names, as the
guide's own switches do: the marks' pixel masters only where a CSS pixel is one device pixel (resolution: 1dppx, the end
mark's switch, DR-180), the icons' fits under 2dppx (DR-179).

"Today" for C3 and C6 comes from the guide's own functions (stage_a_identity_s03.l4 to l7, stage_a_identity_s04.headline),
imported read-only with their masters set inline.

  python3 -I -B work/build/scripts/apply/apply3_identity_proofs.py <scratch folder>

It writes <scratch>/sheets/*.html and <scratch>/sheets/jobs.json (captures into <scratch>/cap/). Nothing is written in
the repository.
"""
import json
import os
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).resolve()
sys.path.insert(0, str(HERE.parent))
sys.path.insert(0, str(HERE.parents[1] / "phase-2"))
import apply3_identity_lib as L  # noqa: E402
import stage_a_identity_lib as LIB  # noqa: E402

LIB.INLINE_ALL[0] = True
from stage_a_identity_s03 import l4, l5, l6, l7, l7_width  # noqa: E402
from stage_a_identity_s04 import headline  # noqa: E402

OUT = pathlib.Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else None
A = L.ASSETS
C = L.OUT
FONTS = A / "fonts"
TOKENS = L.ROOT / "work/build/tokens/tokens.css"
NP, CH, WH, PR, RED, STONE = "#DCD9D2", "#121212", "#FFFFFF", "#1F2D5A", "#E63946", "#5D636D"
GROUND = {"np": NP, "ch": CH, "wh": WH, "pr": PR}
HOOKS = {"np": f"color:{CH};--amp:{RED};--lever:{RED};--link:{STONE};--line:{STONE}",
         "wh": f"color:{CH};--amp:{RED};--lever:{RED};--link:{STONE};--line:{STONE}",
         "ch": f"color:{NP};--amp:{RED};--lever:{RED};--link:{NP};--line:{NP}",
         "pr": "color:#FFFFFF;--amp:#FFFFFF;--lever:#FFFFFF;--link:#FFFFFF;--line:#FFFFFF;--hair:#FFFFFF"}
NAME = {"np": "Newsprint", "ch": "Charcoal", "wh": "White", "pr": "Prussian"}


def cand(name):
    return C / f"{L.DATE}_{name}-Candidate.svg"


def inline(path, *, w=None, h=None, style="", cls="", crisp=False, extra=""):
    """A master or a candidate inline at a size, as the kit's mark() places one: title and comments out, size on the root."""
    s = pathlib.Path(path).read_text()
    s = re.sub(r"<\?xml[^>]*\?>\s*|<!--[\s\S]*?-->", "", s)
    s = re.sub(r"<(title|desc)\b[^>]*>[\s\S]*?</\1>", "", s).strip()
    vb = [float(v) for v in re.search(r'viewBox="([^"]+)"', s).group(1).replace(",", " ").split()]
    if w is None:
        w = h * vb[2] / vb[3]
    if h is None:
        h = w * vb[3] / vb[2]
    s = re.sub(r'<svg\b([^>]*)>', lambda m: "<svg" + re.sub(r'\s(width|height|id|aria-hidden|focusable)="[^"]*"', "", m.group(1)) + ">", s, count=1)
    s = re.sub(r'\sid="[^"]*"', "", s)
    a = f' width="{w:g}" height="{h:g}" aria-hidden="true" focusable="false" style="display:block;{style}"'
    if cls:
        a += f' class="{cls}"'
    if crisp:
        a += ' shape-rendering="crispEdges"'
    return s.replace("<svg", "<svg" + a + extra, 1)


def page(title, body, extra_css=""):
    faces = []
    man = json.loads((FONTS / "20261111_Font-Manifest.json").read_text())
    for row in man["files"]:
        ws = sorted(row["weights"])
        weight = f"{ws[0]} {ws[-1]}" if ws[0] != ws[-1] else str(ws[0])
        faces.append(f"@font-face{{font-family:'{row['family']}';font-style:{row['style']};font-weight:{weight};"
                     f"src:url('file://{(FONTS / row['file']).as_posix()}') format('woff2');unicode-range:{row['unicode_range']};}}")
    return (f'<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>{title}</title>'
            f'<link rel="stylesheet" href="file://{TOKENS.as_posix()}"><style>{"".join(faces)}'
            "html,body{margin:0;background:#fff}body{font:13px/1.4 Inter,Arial,sans-serif;color:#121212;padding:16px}"
            ".g{display:block;width:max-content;padding:24px;margin:0 0 16px}"
            ".np{background:#DCD9D2;color:#121212}.ch{background:#121212;color:#DCD9D2}.wh{background:#FFFFFF;color:#121212;outline:1px solid #ccc}.pr{background:#1F2D5A;color:#fff}"
            ".r{display:flex;align-items:flex-end;gap:32px;margin:0 0 24px}.r:last-child{margin-bottom:0}.b{padding:24px;margin:0 0 12px;width:max-content}"
            ".c{line-height:0}.t{font:11px/1.2 Inter,Arial,sans-serif;margin:0 0 6px;opacity:.75}"
            ".at2{display:none!important}@media not (resolution:1dppx){.at1{display:none!important}.at2{display:block!important}}"
            ".i2{display:none!important}@media (min-resolution:2dppx){.i1{display:none!important}.i2{display:block!important}}"
            f"{extra_css}</style></head><body>{body}</body></html>")


def ground(gid, key, inner, style=""):
    return f'<div class="g {key}" id="{gid}" style="{style}">{inner}</div>'


def pair(gid, key, original, proposed, style=""):
    """One ground holding the original and the proposal as two blocks, each captured alone (ids <gid>-o and <gid>-p)."""
    st = HOOKS.get(key, "") + ";" + style
    return (f'<div class="g {key}" style="padding:0;background:none;outline:0">'
            f'<div class="b {key}" id="{gid}-o" style="{st}">{original}</div><div class="b {key}" id="{gid}-p" style="{st}">{proposed}</div></div>')


SHEETS = {}
JOBS = []
CELLS = ("Object.fromEntries([...document.querySelectorAll('.g[id], .b[id]')].map((g) => [g.id, [...g.querySelectorAll('.c')].map((c) => { "
         "const r = c.getBoundingClientRect(), q = g.getBoundingClientRect(); return [r.left - q.left, r.top - q.top, r.width, r.height]; })]))")


def sheet(name, title, body, css="", shots=None, scales=(1, 2), width=1500, height=1000, evaljs=None):
    SHEETS[name] = page(title, body, css)
    for k in scales:
        job = {"html": str(OUT / "sheets" / f"{name}.html"), "width": width, "height": height, "scale": k,
               "shots": [{"out": str(OUT / "cap" / f"{name}-{sid.lstrip('#')}-{k}x.png"), "selector": sid, "page_clip": True} for sid in (shots or [])]}
        JOBS.append(job)
        if k == 1:      # where each cell stands inside its ground, in CSS px, for the measuring script
            JOBS.append({"html": job["html"], "width": width, "height": height, "scale": 1, "shots": [], "eval": CELLS,
                         "eval_out": str(OUT / "cap" / f"{name}-cells.json")})
            if evaljs:
                JOBS.append({"html": job["html"], "width": width, "height": height, "scale": 1, "shots": [], "eval": evaljs,
                             "eval_out": str(OUT / "cap" / f"{name}-measures.json")})


# --------------------------------------------------------------------------------------------------------------- C1
LK = {16: A / "identity/lockmark/20261028_Lockmark-16px-Master.svg", 24: A / "identity/lockmark/20261109_Lockmark-24px-Master-Outline.svg",
      48: A / "identity/lockmark/20261109_Lockmark-48px-Master-Outline.svg", "display": A / "identity/lockmark/20261107_Lockmark-Display-Master.svg",
      "smooth-small": cand("Lockmark-Smooth-Small"), "smooth-display": cand("Lockmark-Smooth-Display")}
C1_SIZES = (16, 24, 48, 96, 240)


def lock_today(size, sign_off=False):
    """Today's rule (stage_a_identity_lib.lockmark and sign_off): one drawing at each size on every screen."""
    key = 16 if size < 24 else (24 if size < 48 else (48 if (size < 49 or sign_off) else "display"))
    return inline(LK[key], h=size, crisp=key in (24, 48))


def lock_proposed(size):
    """On a 1x screen: the pixel masters at 16, 24 and 48 px, the smooth display master from 49 px. On a denser screen:
    today's 16 px master to 23 px, the smooth small master from 24 to 47 px, the smooth display master from 48 px."""
    one = 16 if size < 24 else (24 if size < 48 else (48 if size < 49 else "smooth-display"))
    two = 16 if size < 24 else ("smooth-small" if size < 48 else "smooth-display")
    return inline(LK[one], h=size, cls="at1", crisp=one in (24, 48)) + inline(LK[two], h=size, cls="at2")


def cells(items):
    return '<div class="r">' + "".join(f'<div class="c">{x}</div>' for x in items) + "</div>"


def c1():
    body = ""
    for key in ("np", "ch"):
        body += pair(f"c1-{key}", key, cells(lock_today(s, sign_off=(s == 96)) for s in C1_SIZES), cells(lock_proposed(s) for s in C1_SIZES))
    # print: 0.25 in is 24 px, 0.50 in is 48 px, 1 in is 96 px
    body += pair("c1-print", "np", cells(inline(f, h=s) for f, s in ((LK[24], 24), (LK[48], 48), (LK["display"], 96))),
                 cells(inline(f, h=s) for f, s in ((LK["smooth-small"], 24), (LK["smooth-display"], 48), (LK["smooth-display"], 96))))
    # the email's masthead picture, 282 by 48 px made at twice size: today L3's masthead master, proposed L3's print lockup
    box = "padding:0;width:282px;height:48px;overflow:hidden"
    body += pair("c1-email", "np", inline(A / "identity/lockups/20261110_L3-Horizontal-Master.svg", h=48), inline(cand("L3-Horizontal-Print"), h=48), style=box)
    sheet("c1", "C1 lockmark", body, shots=[f"#c1-{k}-{x}" for k in ("np", "ch", "print", "email") for x in "op"])


# --------------------------------------------------------------------------------------------------------------- C2, C4
WMK = {16: A / "identity/wordmark/20261028_Wordmark-16px-Master.svg", 24: A / "identity/wordmark/20261028_Wordmark-24px-Master.svg",
       "display": A / "identity/wordmark/20261028_Wordmark-Display-Master.svg"}
WMC = {16: cand("Wordmark-16px"), 24: cand("Wordmark-24px"), "display": cand("Wordmark-Display")}


def c2():
    body = ""
    small = lambda f: cells([inline(f[16], h=16), inline(f[24], h=24), inline(f[24], h=32)])
    disp = lambda f: cells([inline(f["display"], h=48), inline(f["display"], h=96)])
    S1T = {16: A / "identity/lockups/20261107_S1-Stacked-Master-16px.svg", 24: A / "identity/lockups/20261107_S1-Stacked-Master-24px.svg"}
    S1C = {16: cand("S1-Stacked-16px"), 24: cand("S1-Stacked-24px")}
    MT, MC = A / "identity/lockups/20261110_L3-Horizontal-Master.svg", cand("L3-Horizontal-Masthead")
    cut = lambda s1, m: cells([inline(s1[16], h=33), inline(s1[24], h=50), inline(m, h=48)])
    for key in ("np", "ch"):
        body += pair(f"c2-{key}", key, small(WMK), small(WMC))
        body += pair(f"c2d-{key}", key, disp(WMK), disp(WMC))
        body += pair(f"c2cut-{key}", key, cut(S1T, MT), cut(S1C, MC))
    sheet("c2", "C2 wordmark", body, shots=[f"#{n}-{k}-{x}" for n in ("c2", "c2d", "c2cut") for k in ("np", "ch") for x in "op"], width=2400)


def c4():
    AT, AC = A / "identity/ampersand/20261028_Amp-B-Display-Master.svg", cand("Amp-B-Display")
    body = ""
    row = lambda f, sizes: cells(inline(f, h=s) for s in sizes)
    for key, ink in (("np", CH), ("ch", NP)):
        body += pair(f"c4-{key}", key, row(AT, (48, 96, 240, 480)), row(AC, (48, 96, 240, 480)), style=f"color:{ink}")
    body += pair("c4-red", "np", row(AT, (48, 96, 240)), row(AC, (48, 96, 240)), style=f"color:{RED}")

    def edge(path, pts):     # the inner edge of the arm, 24 times, the outline's points marked
        d = L.d_list(path.read_text())[0][1]
        dots = "".join(f'<circle cx="{x}" cy="{y}" r="0.16" fill="{RED}"/>' for x, y in pts)
        return (f'<svg viewBox="66.5 55 9 14.5" width="216" height="348" style="display:block;background:{NP}">'
                f'<path d="{d}" fill="{CH}"/>{dots}</svg>')
    old_pts = [(71, 58), (71.08, 61.55), (71, 67.29), (71, 59.74), (71.04, 60.71), (71.13, 62.92), (71.18, 63.92)]
    body += pair("c4-edge", "wh", cells([edge(AT, old_pts)]), cells([edge(AC, [(71, 58), (71, 67.29)])]))
    sheet("c4", "C4 ampersand B", body, shots=[f"#c4-{k}-{x}" for k in ("np", "ch", "red", "edge") for x in "op"], width=1700)


def c4x():
    """For the count of pixels C4 moves: the original and the proposal each alone on a page, at one place, since a browser
    draws one outline a little differently at two places on a page. A third page draws the original again, as the measure
    of the browser's own noise."""
    AT, AC = A / "identity/ampersand/20261028_Amp-B-Display-Master.svg", cand("Amp-B-Display")
    for name, f in (("c4x-o", AT), ("c4x-p", AC), ("c4x-o2", AT)):
        body = f'<div class="g np" id="x" style="color:{CH}">' + cells(inline(f, h=s) for s in (48, 96, 240, 480)) + "</div>"
        sheet(name, "C4 pixel count", body, shots=["#x"], width=1100)


def c5():
    HT, HC = A / "identity/hinge/20261028_Hinge-Diagram-V2-Display-Master.svg", cand("Hinge-Diagram-V2-Display")
    body = ""
    for key in ("np", "ch"):
        body += pair(f"c5-{key}", key, cells([inline(HT, w=1100)]), cells([inline(HC, w=1100)]))
    body += pair("c5-min", "np", cells([inline(HT, w=533)]), cells([inline(HC, w=533)]))
    sheet("c5", "C5 hinge diagram", body, shots=[f"#c5-{k}-{x}" for k in ("np", "ch", "min") for x in "op"], width=1300)


# --------------------------------------------------------------------------------------------------------------- C3
def c3():
    L7C = {w: cand(f"L7-Section-Masthead-{w.title()}") for w in ("EXPLAIN", "TRACK", "CONNECT", "ACT")}
    vbw = lambda f: float(re.search(r'viewBox="0 0 ([\d.]+)', f.read_text()).group(1))
    body = ""
    for key in ("np", "ch"):
        s = {"np": "newsprint", "ch": "charcoal"}[key]
        today = cells([l4(304, s), l7(l7_width(17, "TRACK"), "TRACK", s)]) + cells([l5(388, s)])
        prop = (cells([inline(cand("L4-Monogram-And-Tagline"), w=304), inline(L7C["TRACK"], w=17 / 82.8 * vbw(L7C["TRACK"]))])
                + cells([inline(cand("L5-Wordmark-And-Tagline"), w=388)]))
        body += pair(f"c3-{key}", key, today, prop)
    # the other three L7s: the guide's assembly with the word at 17 px beside each file with its word at 17 px
    others = ("EXPLAIN", "CONNECT", "ACT")
    body += pair("c3-l7x", "np", "".join(cells([l7(l7_width(17, w), w, "newsprint")]) for w in others),
                 "".join(cells([inline(L7C[w], w=17 / 82.8 * vbw(L7C[w]))]) for w in others))
    # the four L7 files with the wordmark 44 px tall, and with each word at 13 px, the smallest text size
    rows = "".join(cells([inline(f, h=44), inline(f, w=13 / 82.8 * vbw(f))]) for f in L7C.values())
    body += f'<div class="g np" style="padding:0;background:none"><div class="b np" id="c3-l7-p" style="{HOOKS["np"]}">{rows}</div></div>'
    # both in one box, 884 by 190 px on Prussian, so the two pictures are cut alike (the strip is 189.4 px tall)
    box6 = f"padding:0;width:884px;height:190px;overflow:hidden;background:{PR};color:#fff"
    body += (f'<div class="g wh" style="padding:0;background:none;outline:0"><div class="b wh" id="c3-l6-o" style="{box6}">{l6(884)}</div>'
             f'<div class="b wh" id="c3-l6-p" style="{box6}">{inline(cand("L6-Editorial-Signature"), w=884)}</div></div>')
    sheet("c3", "C3 lockups", body, shots=["#c3-np-o", "#c3-np-p", "#c3-ch-o", "#c3-ch-p", "#c3-l7x-o", "#c3-l7x-p", "#c3-l7-p", "#c3-l6-o", "#c3-l6-p"], width=1500,
          evaljs="""(() => { const out = {}; for (const w of ['EXPLAIN','TRACK','CONNECT','ACT']) { const s = document.createElement('span');
            s.style.cssText = 'position:absolute;left:0;top:0;font:600 82.8px/1 Inter;letter-spacing:.08em;white-space:nowrap'; s.textContent = w; document.body.appendChild(s);
            const r = document.createRange(); const t = s.firstChild; const xs = []; for (let i = 0; i < w.length; i++) { r.setStart(t, i); r.setEnd(t, i + 1); xs.push(r.getBoundingClientRect().left); }
            out[w] = { left_of_each_letter: xs, width_with_last_tracking: s.getBoundingClientRect().width }; s.remove(); } return out; })()""")


# --------------------------------------------------------------------------------------------------------------- C6
def c6():
    lab = lambda t: f'<p class="t" style="margin-top:6px;margin-bottom:22px">{t}</p>'
    hl = lambda a, b, style, surface="newsprint", **kw: headline(a, b, style, surface=surface, **kw)
    keep = (f'<div>{hl("The zoning code", "the rent.", "title", keyline=True)}{lab("Title style, 56 px")}</div>'
            f'<div>{hl("The filing deadline", "the ballot.", "section", keyline=True)}{lab("Section style, 44 px")}</div>')
    box = lambda i, inner: f'<div class="c" id="{i}" style="display:inline-block;line-height:normal;padding:0 8px 4px 0">{inner}</div>'
    plate = lambda i, third: f'<div style="width:520px">{keep}{box(i, third)}{lab("H3 style, 26 px")}</div>'
    body = pair("c6-np", "np", plate("c6-h3-o", hl("The records law", "the answer.", "h3", keyline=True)),
                plate("c6-h3-p", hl("The records law", "the answer.", "h3", red=False)), style="padding:28px")
    # H3 at its largest, 32 px, and H4 at 20 px
    more = lambda kw: (box("", headline("The records law", "the answer.", "h3", board=1200, **kw)) + lab("H3 style at its largest, 32 px")
                       + box("", headline("The records law", "the answer.", "h4", **kw)) + lab("H4 style, 20 px"))
    body += pair("c6-more", "np", f'<div style="width:400px">{more(dict(keyline=True))}</div>', f'<div style="width:400px">{more(dict(red=False))}</div>', style="padding:28px")
    for key, s in (("wh", "white"), ("ch", "charcoal")):
        ink = f"color:var(--oa-color-text-primary-on-{s})"
        body += (f'<div class="g {key}" style="padding:0;background:none;outline:0"><div class="b {key}" id="c6-{key}-s" style="padding:28px;{ink}">'
                 f'<div style="width:330px">{box(f"c6-h3-{key}", hl("The records law", "the answer.", "h3", s))}{lab("H3 style, 26 px, on " + NAME[key])}</div></div></div>')

    def small(surface, red):     # the second ask: a hinge line under large-scale size, 17 px bold. Illustrative
        col = "var(--oa-color-palette-pillar-red)" if red else f"var(--oa-color-text-primary-on-{surface})"
        b = inline(A / "identity/ampersand/20261028_Amp-B-16px-Master.svg", h=17 * 0.727 * 16 / 14, style=f"display:inline-block;vertical-align:-0.88px;color:{col}")
        return (f'<p style="font:700 17px/1.3 \'Inter Tight\',Arial,sans-serif;color:var(--oa-color-text-primary-on-{surface});margin:0">The records law '
                f'<span style="white-space:nowrap">{b} the answer.</span></p>')
    for key, s in (("wh", "white"), ("ch", "charcoal")):
        body += pair(f"c6-small-{key}", key, f'<div style="width:260px">{small(s, True)}</div>', f'<div style="width:260px">{small(s, False)}</div>', style="padding:20px")
    shots = ["#c6-np-o", "#c6-np-p", "#c6-more-o", "#c6-more-p", "#c6-wh-s", "#c6-ch-s", "#c6-small-wh-o", "#c6-small-wh-p", "#c6-small-ch-o", "#c6-small-ch-p",
             "#c6-h3-o", "#c6-h3-p", "#c6-h3-wh", "#c6-h3-ch"]
    sheet("c6", "C6 keyline floor", body, shots=shots, width=1500, css=".oai-red{display:inline}p{margin:0}")


# --------------------------------------------------------------------------------------------------------------- B35
CLV = A / "civic-line-v6"
PILLARS = (("CL-019", "Explain"), ("CL-020", "Track"), ("CL-021", "Connect"), ("CL-022", "Act"))


def master_file(cid):
    return sorted((CLV / "black").glob(f"*-{cid}-*.svg"))[0]


def master_svg(cid, size, line=None, cls=""):
    """A Civic Line master at a size in the surface's ink; line sets its stroke in units (None keeps the file's own)."""
    s = inline(master_file(cid), h=size, cls=cls)
    s = s.replace('stroke="#121212"', 'stroke="currentColor"')
    if line is not None:
        s = re.sub(r'stroke-width="[\d.]+"', f'stroke-width="{line}"', s)
    return s


def fit_svg(path, size, cls=""):
    s = inline(path, h=size, cls=cls)
    return re.sub(r'fill="#(?:121212|E63946)"', 'fill="currentColor"', s)


def b35():
    def row(kind):
        items = []
        for cid, word in PILLARS:
            if kind == "today":
                ic = master_svg(cid, 48)
            else:
                ic = fit_svg(cand(f"Pillar-Icon-{cid}-{word}-48px-Fit-Black"), 48, cls="i1") + master_svg(cid, 48, line=5.33, cls="i2")
            items.append(f'<span style="display:inline-flex;align-items:center;gap:12px"><span class="c">{ic}</span><b style="font:700 22px/1.2 Inter,Arial,sans-serif">{word}</b></span>')
        arrow = '<span style="font:400 22px/1 Inter,Arial,sans-serif;opacity:.6;margin:0 14px">&rarr;</span>'
        return f'<div class="r" style="align-items:center;gap:0">{arrow.join(items)}</div>'
    body = ""
    for key in ("np", "ch"):
        body += pair(f"b35-row-{key}", key, row("today"), row("prop"))
    ids = [c for c, _w in PILLARS] + sorted({re.search(r"Civic-Line-((?:CL|R)-\d+)", p.name).group(1) for p in (CLV / "fit-24").glob("*-Fit-Black.svg")})

    def sheet41(line):
        out = ""
        for cid in ids:
            ln = None if (line is None or cid == "CL-051") else line
            out += (f'<span style="display:inline-block;width:56px;text-align:center;margin:0 0 14px"><span class="c" style="display:inline-block">{master_svg(cid, 24, line=ln)}</span>'
                    f'<span style="display:block;font:9px/1.2 Inter,Arial,sans-serif;opacity:.7;margin-top:3px">{cid}</span></span>')
        return f'<div style="width:{56 * 14}px;line-height:0">{out}</div>'
    for key in ("np", "ch"):
        body += pair(f"b35-41-{key}", key, sheet41(None), sheet41(4.3))
    f24 = CLV / "fit-24"
    t32, c32 = f24 / "20261111_Civic-Line-CL-032-Local-Reporting-24px-Fit-Black.svg", cand("Civic-Line-CL-032-Local-Reporting-24px-Fit")
    t39, c39 = f24 / "20261111_Civic-Line-CL-039-Feed-Ranking-24px-Fit-Black.svg", cand("Civic-Line-CL-039-Feed-Ranking-24px-Fit")
    st, sc = A / "utility/svg-24/20261110_Utility-Search-24px.svg", cand("Utility-Search-24px")
    for key in ("np", "ch"):
        body += pair(f"b35-small-{key}", key, cells([fit_svg(t32, 24), fit_svg(t39, 24), inline(st, h=24)]), cells([fit_svg(c32, 24), fit_svg(c39, 24), inline(sc, h=24)]))
    rb = lambda cid: inline(sorted((CLV / "red-black").glob(f"*-{cid}-*.svg"))[0], h=48)
    body += pair("b35-rb", "np", cells(rb(c) for c, _w in PILLARS), cells(inline(cand(f"Pillar-Icon-{c}-{w}-48px-Fit-Red-Black"), h=48) for c, w in PILLARS))
    sheet("b35", "B35 icons", body, shots=[f"#b35-{n}-{k}-{x}" for n in ("row", "41", "small") for k in ("np", "ch") for x in "op"] + ["#b35-rb-o", "#b35-rb-p"], width=1700)


# --------------------------------------------------------------------------------------------------------------- B30
def b30():
    """The wordmark at 16, 20 and 24 px tall on screens between 1x and 2x: today's pixel masters, the redrawn pixel masters
    (C2) and the display master, each in the same box at a size (152, 185 and 221 px wide), so the three pictures of a
    size are cut alike. At 20 px tall a 1x screen draws the 24 px master, whose range starts there (Rule 03.4)."""
    BOX = ((16, 152), (20, 185), (24, 221))

    def fixed(svg, w, h):
        return f'<div class="c" style="width:{w}px;height:{h}px;overflow:hidden">{svg}</div>'
    body = ""
    for key in ("np", "ch"):
        for bid, files in (("t", (WMK[16], WMK[24], WMK[24])), ("c", (WMC[16], WMC[24], WMC[24])), ("d", (WMC["display"],) * 3)):
            row = "".join(fixed(inline(fl, h=h), w, h) for fl, (h, w) in zip(files, BOX))
            body += (f'<div class="g {key}" style="padding:0;background:none;outline:0"><div class="b {key}" id="b30-{key}-{bid}" style="{HOOKS[key]}">'
                     f'<div class="r" style="align-items:flex-start">{row}</div></div></div>')
    # C1 between 1x and 2x: the 24 px and 48 px pixel masters beside the two smooth masters
    for key in ("np", "ch"):
        for bid, f24, f48, crisp in (("px", LK[24], LK[48], True), ("sm", LK["smooth-small"], LK["smooth-display"], False)):
            body += (f'<div class="g {key}" style="padding:0;background:none;outline:0"><div class="b {key}" id="c1x-{key}-{bid}" style="{HOOKS[key]}">'
                     + cells([inline(f24, h=24, crisp=crisp), inline(f48, h=48, crisp=crisp)]) + "</div></div>")
    SHEETS["b30"] = page("The marks between 1x and 2x", body)
    for k in (1.25, 1.5, 2):
        tag = str(k).replace(".", "")
        JOBS.append({"html": str(OUT / "sheets" / "b30.html"), "width": 900, "height": 700, "scale": k,
                     "shots": [{"out": str(OUT / "cap" / f"b30-{key}-{bid}-{tag}x.png"), "selector": f"#b30-{key}-{bid}", "page_clip": True}
                               for key in ("np", "ch") for bid in "tcd"]
                              + [{"out": str(OUT / "cap" / f"c1x-{key}-{bid}-{tag}x.png"), "selector": f"#c1x-{key}-{bid}", "page_clip": True}
                                 for key in ("np", "ch") for bid in ("px", "sm")]})
    JOBS.append({"html": str(OUT / "sheets" / "b30.html"), "width": 900, "height": 700, "scale": 1, "shots": [], "eval": CELLS, "eval_out": str(OUT / "cap" / "b30-cells.json")})


# --------------------------------------------------------------------------------------------------------------- R14
def r14():
    """Forced colors: each candidate inline as the kit places one, with the page's own rule that turns the hooks to the
    system's text color (the guide shell does the same for its marks)."""
    names = ["Lockmark-Smooth-Display", "Lockmark-Smooth-Small", "Wordmark-16px", "Wordmark-24px", "Wordmark-Display", "Amp-B-Display", "S1-Stacked-16px",
             "S1-Stacked-24px", "S1-Stacked-Display", "L3-Horizontal-Masthead", "L3-Horizontal-Print", "L8-Monogram", "Hinge-Badge-Display",
             "Hinge-Diagram-V2-Compact", "Hinge-Diagram-V2-Display", "L4-Monogram-And-Tagline", "L5-Wordmark-And-Tagline", "L6-Editorial-Signature",
             "L7-Section-Masthead-Explain", "L7-Section-Masthead-Track", "L7-Section-Masthead-Connect", "L7-Section-Masthead-Act"]
    cells = "".join(f'<div class="c" style="margin:0 24px 24px 0;display:inline-block" data-name="{nm}">{inline(cand(nm), h=48)}</div>' for nm in names)
    fits = "".join(f'<div class="c" style="margin:0 24px 24px 0;display:inline-block">{fit_svg(cand(f"Pillar-Icon-{c}-{w}-48px-Fit-Black"), 48)}</div>' for c, w in PILLARS)
    body = f'<div id="r14" style="padding:24px;{HOOKS["np"]};background:{NP}">{cells}{fits}</div>'
    css = ("@media (forced-colors: active){#r14{background:Canvas!important;color:CanvasText!important;--amp:CanvasText!important;--lever:CanvasText!important;"
           "--link:CanvasText!important;--line:CanvasText!important;--hair:CanvasText!important}}")
    SHEETS["r14"] = page("R14 forced colors", body, css)
    for scheme in ("light", "dark"):
        JOBS.append({"html": str(OUT / "sheets" / "r14.html"), "width": 1500, "height": 900, "scale": 1, "scheme": scheme, "forced": True,
                     "shots": [{"out": str(OUT / "cap" / f"r14-forced-{scheme}.png"), "selector": "#r14", "page_clip": True}]})
    JOBS.append({"html": str(OUT / "sheets" / "r14.html"), "width": 1500, "height": 900, "scale": 1,
                 "shots": [{"out": str(OUT / "cap" / "r14-plain.png"), "selector": "#r14", "page_clip": True}]})


def main():
    if OUT is None:
        sys.exit("give the scratch folder")
    (OUT / "sheets").mkdir(parents=True, exist_ok=True)
    (OUT / "cap").mkdir(parents=True, exist_ok=True)
    for fn in (c1, c2, c4, c4x, c5, c3, c6, b35, b30, r14):
        fn()
    for name, html in SHEETS.items():
        (OUT / "sheets" / f"{name}.html").write_text(html)
    (OUT / "sheets" / "jobs.json").write_text(json.dumps(JOBS, indent=1))
    print(f"{len(SHEETS)} sheets, {len(JOBS)} capture jobs, {sum(len(j['shots']) for j in JOBS)} pictures")




# ------------------------------------------------------------------------------------------- the guide's own plates
PLATES = ["s-03-opener", "s-03-1-correct", "s-03-lockups", "s-03-l6", "s-03-6-correct", "s-04-opener", "s-04-1-correct", "s-04-3-correct",
          "s-04-5-correct", "s-08-opener", "s-08-1-correct", "s-08-2-correct", "s-12-watermark-correct"]


def plates_page(preview, root):
    """The identity chain's preview page (stage_a_identity_build.py --preview) made to stand alone: each master placed
    by reference is set inline from `root`, as guide_build.svg_inline sets it, and the fonts come from the repository's
    files. `root` is the project copy the chain ran in."""
    html = pathlib.Path(preview).read_text()
    root = pathlib.Path(root)

    def put(m):
        tag = m.group(0)
        get = lambda k: (re.search(rf'\s{k}="([^"]*)"', tag) or [None, ""])[1]
        s = (root / get("src")).read_text()
        s = re.sub(r"<\?xml[^>]*\?>\s*|<!--[\s\S]*?-->", "", s)
        s = re.sub(r"<(title|desc)\b[^>]*>[\s\S]*?</\1>", "", s).strip()
        s = re.sub(r'<svg\b([^>]*)>', lambda g: "<svg" + re.sub(r'\s(width|height|id|aria-hidden|focusable)="[^"]*"', "", g.group(1)) + ">", s, count=1)
        alt = get("alt")
        a11y = f'role="img" aria-label="{alt}"' if alt else 'aria-hidden="true"'
        return s.replace("<svg", f'<svg width="{get("width")}" height="{get("height")}" class="{get("class")}" style="{get("style")}" {a11y} focusable="false"', 1)
    html = re.sub(r"<img data-inline [^>]*>", put, html)
    faces = []
    for row in json.loads((FONTS / "20261111_Font-Manifest.json").read_text())["files"]:
        ws = sorted(row["weights"])
        weight = f"{ws[0]} {ws[-1]}" if ws[0] != ws[-1] else str(ws[0])
        faces.append(f"@font-face{{font-family:'{row['family']}';font-style:{row['style']};font-weight:{weight};"
                     f"src:url('file://{(FONTS / row['file']).as_posix()}') format('woff2');unicode-range:{row['unicode_range']};}}")
    html = re.sub(r'<link rel="preconnect"[^>]*>|<link href="https://fonts\.googleapis\.com[^>]*>', "", html)
    html = re.sub(r'<link rel="stylesheet" href="file://[^"]*tokens\.css">', f'<link rel="stylesheet" href="file://{TOKENS.as_posix()}"><style>{"".join(faces)}</style>', html)
    return html


def plates(today_preview, today_root, prop_preview, prop_root):
    jobs = []
    for side, prev, root in (("today", today_preview, today_root), ("proposed", prop_preview, prop_root)):
        f = OUT / "sheets" / f"plates-{side}.html"
        f.write_text(plates_page(prev, root))
        for k in (1, 2):
            jobs.append({"html": str(f), "width": 1440, "height": 1000, "scale": k,
                         "shots": [{"out": str(OUT / "cap" / f"plate-{p}-{side}-{k}x.png"), "selector": f'[data-oai="{p}"]', "page_clip": True} for p in PLATES]})
    (OUT / "sheets" / "jobs-plates.json").write_text(json.dumps(jobs, indent=1))
    print(f"{len(jobs)} plate jobs, {sum(len(j['shots']) for j in jobs)} pictures")


if __name__ == "__main__":
    if len(sys.argv) > 2 and sys.argv[2] == "--plates":     # <scratch> --plates <today preview> <today root> <proposed preview> <proposed root>
        plates(*sys.argv[3:7])
    else:
        main()
