"""Apply 3, the identity designer's proof sheets (December 15, 2026).

Writes one HTML sheet for each decision into a scratch folder, original over proposal at actual sizes on Newsprint and
Charcoal, and the capture jobs that apply3_identity_capture.cjs runs at device scale 1 and 2. Each sheet reads today's
masters from work/build/assets/ and the candidates from work/boards/apply-3/candidate-masters/. Where the proposal
differs by screen (C1, B35), the sheet carries both drawings and a media query shows the one the proposal names, as the
guide's own switch does (min-resolution: 1.5dppx for the marks, 2dppx for the icons).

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
            ".g{display:inline-block;padding:24px;margin:0 16px 16px 0;vertical-align:top}"
            ".np{background:#DCD9D2;color:#121212}.ch{background:#121212;color:#DCD9D2}.wh{background:#FFFFFF;color:#121212;outline:1px solid #ccc}.pr{background:#1F2D5A;color:#fff}"
            ".r{display:flex;align-items:flex-end;gap:32px;margin:0 0 24px}.r:last-child{margin-bottom:0}"
            ".c{line-height:0}.t{font:11px/1.2 Inter,Arial,sans-serif;margin:0 0 6px;opacity:.75}"
            ".at2{display:none!important}@media (min-resolution:1.5dppx){.at1{display:none!important}.at2{display:block!important}}"
            ".i2{display:none!important}@media (min-resolution:2dppx){.i1{display:none!important}.i2{display:block!important}}"
            f"{extra_css}</style></head><body>{body}</body></html>")


def ground(gid, key, inner, style=""):
    return f'<div class="g {key}" id="{gid}" style="{style}">{inner}</div>'


SHEETS = {}
JOBS = []
CELLS = ("Object.fromEntries([...document.querySelectorAll('.g')].map((g) => [g.id, [...g.querySelectorAll('.c')].map((c) => { "
         "const r = c.getBoundingClientRect(), q = g.getBoundingClientRect(); return [r.left - q.left, r.top - q.top, r.width, r.height]; })]))")


def sheet(name, title, body, css="", shots=None, scales=(1, 2), width=1500, height=1000, evaljs=None):
    SHEETS[name] = page(title, body, css)
    for k in scales:
        job = {"html": str(OUT / "sheets" / f"{name}.html"), "width": width, "height": height, "scale": k,
               "shots": [{"out": str(OUT / "cap" / f"{name}-{sid.lstrip('#')}-{k}x.png"), "selector": sid} for sid in (shots or [])]}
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


def lock_today(size, sign_off=False):
    key = 16 if size < 24 else (24 if size < 48 else (48 if (size < 49 or sign_off) else "display"))
    return inline(LK[key], h=size, crisp=key != "display" and key != 16)


def lock_proposed(size):
    """On a 1x screen: the pixel masters at 16, 24 and 48 px, the smooth display master from 49 px. On a denser screen:
    today's 16 px master to 23 px, the smooth small master from 24 to 47 px, the smooth display master from 48 px."""
    one = 16 if size < 24 else (24 if size < 48 else (48 if size < 49 else "smooth-display"))
    two = 16 if size < 24 else ("smooth-small" if size < 48 else "smooth-display")
    a = inline(LK[one], h=size, cls="at1", crisp=one in (24, 48))
    b = inline(LK[two], h=size, cls="at2")
    return a + b


def c1():
    sizes = (16, 24, 48, 96, 240)
    body = ""
    for key in ("np", "ch"):
        rows = ""
        for label, fn in (("Original", lambda s: lock_today(s, sign_off=(s == 96))), ("Proposed", lock_proposed)):
            cells = "".join(f'<div class="c" data-size="{s}">{fn(s)}</div>' for s in sizes)
            rows += f'<p class="t">{label}: 16, 24, 48, 96 and 240 px</p><div class="r" style="{HOOKS[key]}">{cells}</div>'
        body += ground(f"c1-{key}", key, rows)
    # the print form: the two smooth masters at 0.25 in (24 px) and 0.50 in (48 px), and the display at 1 in, beside today's
    rows = ""
    for label, files in (("Original, as print draws it today: the 24 px master at 0.25 in, the 48 px master at 0.50 in, the display master at 1 in",
                          (LK[24], LK[48], LK["display"])),
                         ("Proposed for print: the smooth small master at 0.25 in, the smooth display master at 0.50 in and 1 in",
                          (LK["smooth-small"], LK["smooth-display"], LK["smooth-display"]))):
        cells = "".join(f'<div class="c">{inline(f, h=s)}</div>' for f, s in zip(files, (24, 48, 96)))
        rows += f'<p class="t">{label}</p><div class="r" style="{HOOKS["np"]}">{cells}</div>'
    body += ground("c1-print", "np", rows)
    sheet("c1", "C1 lockmark", body, shots=["#c1-np", "#c1-ch", "#c1-print"])


# --------------------------------------------------------------------------------------------------------------- C2, C4
WMK = {16: A / "identity/wordmark/20261028_Wordmark-16px-Master.svg", 24: A / "identity/wordmark/20261028_Wordmark-24px-Master.svg",
       "display": A / "identity/wordmark/20261028_Wordmark-Display-Master.svg"}
WMC = {16: cand("Wordmark-16px"), 24: cand("Wordmark-24px"), "display": cand("Wordmark-Display")}


def c2():
    body = ""
    for key in ("np", "ch"):
        rows = ""
        for label, files in (("Original", WMK), ("Proposed", WMC)):
            cells = (f'<div class="c">{inline(files[16], h=16)}</div><div class="c">{inline(files[24], h=24)}</div>'
                     f'<div class="c">{inline(files[24], h=32)}</div>')
            rows += f'<p class="t">{label}: the 16 px master at 16 px, the 24 px master at 24 px and at 32 px</p><div class="r" style="{HOOKS[key]}">{cells}</div>'
        body += ground(f"c2-{key}", key, rows)
    for key in ("np", "ch"):
        rows = ""
        for label, files in (("Original", WMK), ("Proposed, with C4's edge", WMC)):
            cells = "".join(f'<div class="c">{inline(files["display"], h=s)}</div>' for s in (48, 96))
            rows += f'<p class="t">{label}: the display master at 48 and 96 px</p><div class="r" style="{HOOKS[key]}">{cells}</div>'
        body += ground(f"c2d-{key}", key, rows)
    # the files cut from the two masters: S1 at 16 and 24, the masthead
    S1T = {16: A / "identity/lockups/20261107_S1-Stacked-Master-16px.svg", 24: A / "identity/lockups/20261107_S1-Stacked-Master-24px.svg"}
    S1C = {16: cand("S1-Stacked-16px"), 24: cand("S1-Stacked-24px")}
    MT, MC = A / "identity/lockups/20261110_L3-Horizontal-Master.svg", cand("L3-Horizontal-Masthead")
    for key in ("np", "ch"):
        rows = ""
        for label, s1, m in (("Original", S1T, MT), ("Proposed", S1C, MC)):
            cells = (f'<div class="c">{inline(s1[16], h=33)}</div><div class="c">{inline(s1[24], h=50)}</div>'
                     f'<div class="c">{inline(m, h=48)}</div>')
            rows += f'<p class="t">{label}: S1 from its 16 px and 24 px masters, and L3 at the masthead, 282 by 48 px</p><div class="r" style="{HOOKS[key]}">{cells}</div>'
        body += ground(f"c2cut-{key}", key, rows)
    sheet("c2", "C2 wordmark", body, shots=[f"#c2-{k}" for k in ("np", "ch")] + [f"#c2d-{k}" for k in ("np", "ch")] + [f"#c2cut-{k}" for k in ("np", "ch")],
          width=2400)


def c4():
    AT, AC = A / "identity/ampersand/20261028_Amp-B-Display-Master.svg", cand("Amp-B-Display")
    body = ""
    for key, ink in (("np", CH), ("ch", NP)):
        rows = ""
        for label, f in (("Original", AT), ("Proposed", AC)):
            cells = "".join(f'<div class="c">{inline(f, h=s)}</div>' for s in (48, 96, 240, 480))
            rows += f'<p class="t">{label}: ampersand B\'s display master at 48, 96, 240 and 480 px, in the ground\'s ink</p><div class="r" style="color:{ink}">{cells}</div>'
        body += ground(f"c4-{key}", key, rows)
    rows = ""
    for label, f in (("Original", AT), ("Proposed", AC)):
        cells = "".join(f'<div class="c">{inline(f, h=s)}</div>' for s in (48, 96, 240))
        rows += f'<p class="t">{label}: in signature red at 48, 96 and 240 px</p><div class="r" style="color:{RED}">{cells}</div>'
    body += ground("c4-red", "np", rows)
    # the edge, enlarged 24 times, with each outline's points marked
    def edge(path, pts):
        d = L.d_list(path.read_text())[0][1]
        dots = "".join(f'<circle cx="{x}" cy="{y}" r="0.16" fill="{RED}"/>' for x, y in pts)
        return (f'<svg viewBox="66.5 55 9 14.5" width="216" height="348" style="display:block;background:{NP}">'
                f'<path d="{d}" fill="{CH}"/>{dots}</svg>')
    old_pts = [(71, 58), (71.08, 61.55), (71, 67.29), (71, 59.74), (71.04, 60.71), (71.13, 62.92), (71.18, 63.92)]
    new_pts = [(71, 58), (71, 67.29)]
    body += ground("c4-edge", "wh", f'<p class="t">The inner edge of the arm, 24 times: original, then proposed. Red dots mark the outline\'s points</p>'
                   f'<div class="r"><div class="c">{edge(AT, old_pts)}</div><div class="c">{edge(AC, new_pts)}</div></div>')
    sheet("c4", "C4 ampersand B", body, shots=["#c4-np", "#c4-ch", "#c4-red", "#c4-edge"], width=1700)


def c5():
    HT, HC = A / "identity/hinge/20261028_Hinge-Diagram-V2-Display-Master.svg", cand("Hinge-Diagram-V2-Display")
    body = ""
    for key in ("np", "ch"):
        rows = ""
        for label, f in (("Original", HT), ("Proposed", HC)):
            rows += f'<p class="t">{label}: the display master at 1,100 px wide</p><div class="r" style="{HOOKS[key]}"><div class="c">{inline(f, w=1100)}</div></div>'
        body += ground(f"c5-{key}", key, rows)
    rows = ""
    for label, f in (("Original", HT), ("Proposed", HC)):
        rows += f'<p class="t">{label}: at its minimum, 533 px wide</p><div class="r" style="{HOOKS["np"]}"><div class="c">{inline(f, w=533)}</div></div>'
    body += ground("c5-min", "np", rows)
    sheet("c5", "C5 hinge diagram", body, shots=["#c5-np", "#c5-ch", "#c5-min"], width=1300)


# --------------------------------------------------------------------------------------------------------------- C3
def c3():
    def tok(html):
        return html
    L7C = {w: cand(f"L7-Section-Masthead-{w.title()}") for w in ("EXPLAIN", "TRACK", "CONNECT", "ACT")}
    body = ""
    for key in ("np", "ch"):
        s = {"np": "newsprint", "ch": "charcoal"}[key]
        w7 = l7_width(17, "TRACK")
        today = (f'<p class="t">Original, built by the guide\'s own functions: L4 at 304 px, L7 with TRACK at 17 px, L5 at 388 px</p>'
                 f'<div class="r"><div class="c">{l4(304, s)}</div><div class="c">{l7(w7, "TRACK", s)}</div></div><div class="r"><div class="c">{l5(388, s)}</div></div>')
        w7c = 17 / 82.8 * float(re.search(r'viewBox="0 0 ([\d.]+)', L7C["TRACK"].read_text()).group(1))
        prop = (f'<p class="t">Proposed, each one file: L4 at 304 px, L7 Track with its word at 17 px, L5 at 388 px</p>'
                f'<div class="r" style="{HOOKS[key]}"><div class="c">{inline(cand("L4-Monogram-And-Tagline"), w=304)}</div><div class="c">{inline(L7C["TRACK"], w=w7c)}</div></div>'
                f'<div class="r" style="{HOOKS[key]}"><div class="c">{inline(cand("L5-Wordmark-And-Tagline"), w=388)}</div></div>')
        body += ground(f"c3-{key}", key, today + prop)
    # the four L7 files at 600 px tall enough for the display master on any screen, and at their smallest (word at 13 px)
    rows = '<p class="t">Proposed: the four L7 files with the wordmark 44 px tall, then with each word at 13 px, the smallest text size</p>'
    for wd, f in L7C.items():
        vbw = float(re.search(r'viewBox="0 0 ([\d.]+)', f.read_text()).group(1))
        rows += f'<div class="r" style="{HOOKS["np"]}"><div class="c">{inline(f, h=44)}</div><div class="c">{inline(f, w=13 / 82.8 * vbw)}</div></div>'
    body += ground("c3-l7", "np", rows)
    l6t = l6(884)
    l6c = (f'<div style="width:884px;height:{884 * 300 / 1400:.1f}px;background:{PR};color:#fff">{inline(cand("L6-Editorial-Signature"), w=884)}</div>')
    body += (f'<div class="g wh" id="c3-l6"><p class="t">Original: L6 at its minimum, 884 px, built by the guide\'s own function</p><div class="c" style="margin-bottom:20px">{l6t}</div>'
             f'<p class="t">Proposed: L6 from one file, with the smooth display lockmark, on a Prussian strip of the file\'s own box</p><div class="c">{l6c}</div></div>')
    sheet("c3", "C3 lockups", body, shots=["#c3-np", "#c3-ch", "#c3-l7", "#c3-l6"], width=1500,
          evaljs="""(() => { const out = {}; for (const w of ['EXPLAIN','TRACK','CONNECT','ACT']) { const s = document.createElement('span');
            s.style.cssText = 'position:absolute;left:0;top:0;font:600 82.8px/1 Inter;letter-spacing:.08em;white-space:nowrap'; s.textContent = w; document.body.appendChild(s);
            const r = document.createRange(); const t = s.firstChild; const xs = []; for (let i = 0; i < w.length; i++) { r.setStart(t, i); r.setEnd(t, i + 1); xs.push(r.getBoundingClientRect().left); }
            out[w] = { left_of_each_letter: xs, width_with_last_tracking: s.getBoundingClientRect().width }; s.remove(); } return out; })()""")


# --------------------------------------------------------------------------------------------------------------- C6
def c6():
    def hl(a, b, style, surface, **kw):
        return headline(a, b, style, surface=surface, **kw)
    lab = lambda t: f'<p class="t" style="margin-top:6px;margin-bottom:22px">{t}</p>'
    keep = (f'<div>{hl("The zoning code", "the rent.", "title", "newsprint", keyline=True)}{lab("Title style, 56 px: the red B and its keyline stay")}</div>'
            f'<div>{hl("The filing deadline", "the ballot.", "section", "newsprint", keyline=True)}{lab("Section style, 44 px: the red B and its keyline stay")}</div>')
    today = f'<div id="c6-h3-today" style="display:inline-block;padding-right:8px">{hl("The records law", "the answer.", "h3", "newsprint", keyline=True)}</div>{lab("Original: H3 style, 26 px, the red B with its 1 px keyline (DR-330)")}'
    prop = f'<div id="c6-h3-prop" style="display:inline-block;padding-right:8px">{hl("The records law", "the answer.", "h3", "newsprint", red=False)}</div>{lab("Proposed: H3 style, 26 px, B in the headline\'s ink")}'
    body = ground("c6-np", "np", f'<div style="width:560px">{keep}{today}{prop}</div>', style="padding:28px")
    for key, s in (("wh", "white"), ("ch", "charcoal")):
        ink = "color:var(--oa-color-text-primary-on-" + s + ")"
        body += ground(f"c6-{key}", key, f'<div style="width:330px;{ink}"><div id="c6-h3-{key}" style="display:inline-block;padding-right:8px">{hl("The records law", "the answer.", "h3", s)}</div>'
                       + lab(f"On {NAME[key]}, today and proposed: H3 style, 26 px, B stays red, with no keyline") + "</div>", style="padding:28px")
    # the ceiling of H3 and the H4 style, where the floor also applies
    more = (f'<div id="c6-h3-32-today" style="display:inline-block">{headline("The records law", "the answer.", "h3", board=1200, keyline=True)}</div>{lab("Original: H3 at its largest, 32 px")}'
            f'<div id="c6-h3-32-prop" style="display:inline-block">{headline("The records law", "the answer.", "h3", board=1200, red=False)}</div>{lab("Proposed: H3 at 32 px")}'
            f'<div id="c6-h4-today" style="display:inline-block">{headline("The records law", "the answer.", "h4", keyline=True)}</div>{lab("Original: H4 style, 20 px")}'
            f'<div id="c6-h4-prop" style="display:inline-block">{headline("The records law", "the answer.", "h4", red=False)}</div>{lab("Proposed: H4 style, 20 px")}')
    body += ground("c6-more", "np", f'<div style="width:420px">{more}</div>', style="padding:28px")
    # the second ask: a B under large-scale size, shown at 17 px bold. No hinge style is this small today. Illustrative.
    def small(surface, red):
        col = "var(--oa-color-palette-pillar-red)" if red else f"var(--oa-color-text-primary-on-{surface})"
        b = inline(A / "identity/ampersand/20261028_Amp-B-16px-Master.svg", h=17 * 0.727 * 16 / 14, style=f"display:inline-block;vertical-align:-0.88px;color:{col}")
        return (f'<p style="font:700 17px/1.3 \'Inter Tight\',Arial,sans-serif;color:var(--oa-color-text-primary-on-{surface});margin:0">The records law '
                f'<span style="white-space:nowrap">{b} the answer.</span></p>')
    for key, s in (("wh", "white"), ("ch", "charcoal")):
        body += ground(f"c6-small-{key}", key, f'<div style="width:300px"><div id="c6-s-{key}-red" style="display:inline-block">{small(s, True)}</div>'
                       + lab(f"Illustrative: a hinge line at 17 px bold on {NAME[key]}, B in red. No hinge style is this small today") +
                       f'<div id="c6-s-{key}-ink" style="display:inline-block">{small(s, False)}</div>' + lab("The second ask: B in the headline's ink under large-scale size") + "</div>", style="padding:28px")
    shots = ["#c6-np", "#c6-wh", "#c6-ch", "#c6-more", "#c6-small-wh", "#c6-small-ch", "#c6-h3-today", "#c6-h3-prop", "#c6-h3-wh", "#c6-h3-ch",
             "#c6-h3-32-today", "#c6-h3-32-prop", "#c6-h4-today", "#c6-h4-prop"]
    sheet("c6", "C6 keyline floor", body, shots=shots, width=1500,
          css=".oai-red{display:inline}p{margin:0}")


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
            items.append(f'<span style="display:inline-flex;align-items:center;gap:12px">{ic}<b style="font:700 22px/1.2 Inter,Arial,sans-serif">{word}</b></span>')
        arrow = '<span style="font:400 22px/1 Inter,Arial,sans-serif;opacity:.6;margin:0 14px">&rarr;</span>'
        return f'<div class="r" style="align-items:center;gap:0" data-row="{kind}">{arrow.join(items)}</div>'
    body = ""
    for key in ("np", "ch"):
        body += ground(f"b35-row-{key}", key, f'<p class="t">Original: the 48 px row, each icon its master with the master\'s own line</p>{row("today")}'
                       f'<p class="t">Proposed: on a 1x screen the 48 px pixel fit with a 2 px line; from 2x the master with its line at 5.33 units</p>{row("prop")}')
    # the 41 symbols at 24 px from 2x: the line as filed, then at 4.3 units, Market Power on today's line
    ids = [c for c, _w in PILLARS] + sorted({re.search(r"Civic-Line-((?:CL|R)-\d+)", p.name).group(1) for p in (CLV / "fit-24").glob("*-Fit-Black.svg")})
    def sheet41(line):
        cells = ""
        for cid in ids:
            ln = None if (line is None or cid == "CL-051") else line
            cells += f'<span style="display:inline-block;width:56px;text-align:center;margin:0 0 14px"><span style="display:inline-block">{master_svg(cid, 24, line=ln)}</span><span style="display:block;font:9px/1.2 Inter,Arial,sans-serif;opacity:.7;margin-top:3px">{cid}</span></span>'
        return f'<div style="width:{56 * 14}px;line-height:0">{cells}</div>'
    for key in ("np", "ch"):
        body += ground(f"b35-41-{key}", key, f'<p class="t">Original, from 2x: all 41 at 24 px, each master with its own line (0.50 to 0.63 px)</p>{sheet41(None)}'
                       f'<p class="t" style="margin-top:14px">Proposed, from 2x: each master with its line at 4.3 units (0.8 px); CL-051 Market Power keeps today\'s line</p>{sheet41(4.3)}')
    # the two 24 px fits and Search, on a 1x screen
    f24 = CLV / "fit-24"
    pairs = [("CL-032 Local reporting", f24 / "20261111_Civic-Line-CL-032-Local-Reporting-24px-Fit-Black.svg", cand("Civic-Line-CL-032-Local-Reporting-24px-Fit")),
             ("CL-039 Feed ranking", f24 / "20261111_Civic-Line-CL-039-Feed-Ranking-24px-Fit-Black.svg", cand("Civic-Line-CL-039-Feed-Ranking-24px-Fit"))]
    cells = ""
    for name, t, c in pairs:
        cells += f'<div><p class="t">{name}: original, proposed</p><div class="r" style="gap:16px"><div class="c">{fit_svg(t, 24)}</div><div class="c">{fit_svg(c, 24)}</div></div></div>'
    st, sc = A / "utility/svg-24/20261110_Utility-Search-24px.svg", cand("Utility-Search-24px")
    cells += f'<div><p class="t">Search: original, proposed</p><div class="r" style="gap:16px"><div class="c">{inline(st, h=24)}</div><div class="c">{inline(sc, h=24)}</div></div></div>'
    for key in ("np", "ch"):
        body += ground(f"b35-small-{key}", key, f'<div style="display:flex;gap:40px">{cells}</div>')
    sheet("b35", "B35 icons", body, shots=[f"#b35-{n}-{k}" for n in ("row", "41", "small") for k in ("np", "ch")], width=1700)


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
                     "shots": [{"out": str(OUT / "cap" / f"r14-forced-{scheme}.png"), "selector": "#r14"}]})
    JOBS.append({"html": str(OUT / "sheets" / "r14.html"), "width": 1500, "height": 900, "scale": 1,
                 "shots": [{"out": str(OUT / "cap" / "r14-plain.png"), "selector": "#r14"}]})


def main():
    if OUT is None:
        sys.exit("give the scratch folder")
    (OUT / "sheets").mkdir(parents=True, exist_ok=True)
    (OUT / "cap").mkdir(parents=True, exist_ok=True)
    for fn in (c1, c2, c4, c5, c3, c6, b35, r14):
        fn()
    for name, html in SHEETS.items():
        (OUT / "sheets" / f"{name}.html").write_text(html)
    (OUT / "sheets" / "jobs.json").write_text(json.dumps(JOBS, indent=1))
    print(f"{len(SHEETS)} sheets, {len(JOBS)} capture jobs, {sum(len(j['shots']) for j in JOBS)} pictures")


if __name__ == "__main__":
    main()
