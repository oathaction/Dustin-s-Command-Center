"""Chapter 26's token table: every token in tokens.json as one searchable table, with a Copy button on each name.

Usage (from the project folder):
  python3 -I work/build/scripts/phase-2/token_table_build.py             write the specimen
  python3 -I work/build/scripts/phase-2/token_table_build.py --check     fail if the specimen on disk is not what tokens.json makes now
  python3 -I work/build/scripts/phase-2/token_table_build.py --out PATH [--preview PATH]
                                                                          write elsewhere; --preview also writes a page that
                                                                          shows the specimen in the guide's shell, for tests

Reads   work/build/tokens/tokens.json (names, values, descriptions, tiers and the contrast the token build measured)
        work/build/tokens/tokens.css, read and never written, to prove each short name Copy hands over (B37)
Writes  work/build/guide/specimens/s-26-token-table.html, a specimen fragment for guide_build.py. Chapter 26 places it in
        round 1 with this manifest entry (the build warns on a manifest entry no chapter places, so it waits for the chapter):
          "s-26-token-table": {"chapter": "26", "rule": "26.N", "interactive": true, "fit_switch": false,
                               "alt": "Every token in tokens.json, one row each: its name, CSS name, value, use, tier and contrast."}

Each row: the token's name and CSS name, with a Copy button that copies the name to write in CSS; its value (a swatch and hex for a
color, the size, duration, easing or type it sets, and the token it points to); its description; its tier; and, for a
color, the contrast it measures on each surface it serves at the threshold its kind needs. The rows group by category.
A search field above filters by any of these words, and a polite status line says how many rows show. The table reads
every color through var(--oa-...), so a swatch draws what tokens.css holds, and it carries no literal color.

Apply 1, December 10, 2026 (B37, FE6-24): for a token that names a surface, Copy hands over the short name, the CSS name
without its surface, as Rule 26.3 teaches, and the status line says which surface class or theme sets its ground. The row
still prints the surface's own name. The same sentence is written into the pressed row, so a reader far down the table
sees it. A line above the table says how to write a color's short name. The words are the editor's.

Apply 1, December 10, 2026 (FE6-29): one line of examples under the field, in the editor's words, and a search ranks a row
whose name or use holds a typed word whole above a row that holds it inside another word.

Stage C, round 0, November 10, 2026, by the guide engineer (Stage C brief, Engineer, item 5). The chapter's words come
in round 1. guide_check.js will hold the rendered table to tokens.json in round 1 (row count, and each swatch's computed
color against its hex); --check holds the file to tokens.json now.
"""
import argparse
import html
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
TOKENS_JSON = ROOT / "work/build/tokens/tokens.json"
OUT = ROOT / "work/build/guide/specimens/s-26-token-table.html"
SHELL = ROOT / "work/build/guide/shell"
TOKENS_CSS = ROOT / "work/build/tokens/tokens.css"
NS = "org.oathandaction"
SID = "s-26-token-table"
SURF = {"onNewsprint": "Newsprint", "onWhite": "White", "onCharcoal": "Charcoal", "onPrussian": "Prussian"}
KIND = {"text": ("text", 4.5), "largeText": ("large text", 3), "graphic": ("graphic", 3), "focus": ("focus ring", 3),
        "decorative": ("decoration", None), "dataFill": ("data fill, values printed", None), "logotype": ("identity mark", None),
        "background": ("ground", None), "surface": ("surface", None)}
TIER = {"primitive": "Primitive", "semantic": "Semantic", "component": "Component"}
# B37: a CSS name that ends in a surface, and the theme that sets each of the two grounds a theme can set (Rule 26.3)
ON_SURFACE = re.compile("-on-(" + "|".join(v.lower() for v in SURF.values()) + ")$")
THEME = {"newsprint": "light", "charcoal": "dark"}
SHORT_EXAMPLE = "oa.color.text.secondary.onCharcoal"
e = html.escape


def dots(path):
    """A dotted name that may break after each dot, and nowhere else."""
    return "<wbr>.".join(e(x) for x in path.split(".")).replace("<wbr>.", ".<wbr>")


def hyph(name):
    """A CSS name that may break after each hyphen, and nowhere else."""
    return "-<wbr>".join(e(x) for x in name.split("-")).replace("<wbr>", "", 2)   # never inside the leading --


def slug(text):
    return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")


def css_name(path):
    return "--" + "-".join(re.sub(r"([a-z0-9])([A-Z])", r"\1-\2", seg).lower() for seg in path.split("."))


def short_name(cn):
    """(short name, surface) for a CSS name that ends in a surface, and (the name, None) for every other."""
    m = ON_SURFACE.search(cn)
    return (cn[:m.start()], m.group(1)) if m else (cn, None)


def prove_short_names(toks, css_path):
    """B37: Copy hands a builder the short name of a token that names a surface, and the status line says "Set
    .oa-surface-charcoal on the block, or let the dark theme set the ground." Both are true only while tokens.css sets
    that short name to the token inside the surface's class, and while the light and dark themes set what Newsprint's
    and Charcoal's classes set. The build stops on the first token for which tokens.css no longer says so."""
    if not css_path.exists():
        raise SystemExit(f"token_table_build: {css_path} is missing, so no short name can be proved")
    sets = {}
    for sel, body in re.findall(r"([^{}]+)\{([^{}]*)\}", re.sub(r"/\*.*?\*/", "", css_path.read_text(), flags=re.S)):
        decl = dict(re.findall(r"(--oa-[a-z0-9-]+)\s*:\s*([^;]+?)\s*;", body))
        for one in sel.split(","):
            sets.setdefault(" ".join(one.split()), {}).update(decl)
    n = 0
    for p in toks:
        cn = css_name(p)
        short, surface = short_name(cn)
        if surface:
            n += 1
            if sets.get(f".oa-surface-{surface}", {}).get(short) != f"var({cn})":
                raise SystemExit(f"token_table_build: tokens.css does not set {short} to {cn} inside .oa-surface-{surface}, so Copy "
                                 "would hand over a name that does not reach the token")
    for surface, theme in THEME.items():
        want = sets.get(f".oa-surface-{surface}")
        other = "dark" if theme == "light" else "light"
        for sel in (f'[data-oa-theme="{theme}"]', f':root:not([data-oa-theme="{other}"])'):
            if not want or sets.get(sel) != want:
                raise SystemExit(f"token_table_build: in tokens.css, {sel} no longer sets what .oa-surface-{surface} sets, so "
                                 f"\"let the {theme} theme set the ground\" would be false")
    return n


def flatten(tree):
    out = {}

    def walk(node, path, typ):
        typ = node.get("$type", typ) if isinstance(node, dict) else typ
        for k, v in node.items():
            if k.startswith("$") or not isinstance(v, dict):
                continue
            p = f"{path}.{k}" if path else k
            if "$value" in v:
                out[p] = dict(v, **{"$type": v.get("$type", typ)})
            else:
                walk(v, p, typ)
    walk(tree, "", None)
    return out


def alias(v):
    return v[1:-1] if isinstance(v, str) and re.fullmatch(r"\{[^{}]+\}", v) else None


def resolve(p, toks, seen=()):
    t = toks[p]
    a = alias(t["$value"])
    return resolve(a, toks, seen + (p,)) if a and a not in seen else (p, t["$value"])


def ext(t):
    return (t.get("$extensions") or {}).get(NS, {})


def num(x):
    s = f"{round(float(x), 4):.4f}".rstrip("0").rstrip(".")
    return "0" if s in ("-0", "") else s


def group_of(p):
    s = p.split(".")
    if s[1] == "color":
        return {"palette": "Color: the palette", "derived": "Color: derived", "tint": "Color: tints"}.get(s[2], "Color: roles by surface")
    if s[1] == "chart":
        return "Chart: color" if s[2] == "color" else "Chart: sizes"
    return {"font": "Type: faces and weights", "type": "Type: styles", "space": "Space", "size": "Size", "layout": "Layout",
            "radius": "Radius", "border": "Border", "opacity": "Opacity", "motion": "Motion", "zIndex": "Stacking order",
            "component": "Components"}.get(s[1], s[1])


def value_html(p, toks):
    t = toks[p]
    typ = t["$type"]
    tgt, v = resolve(p, toks)
    a = alias(t["$value"])
    via = f'<span class="tt-via">From <code>{dots(a)}</code></span>' if a else ""
    if typ == "color":
        return (f'<span class="tt-sw" style="background:var({css_name(p)})" aria-hidden="true"></span>'
                f'<span class="tt-v">{e(v["hex"]).replace("#", "&#35;")}</span>{via}')   # a printed hex is words, as chapter 05 writes it
    if typ in ("dimension", "duration"):
        if isinstance(v, dict):
            extra = f", {num(v['value'] * 16)} px" if v.get("unit") == "rem" else ""
            rm = ext(toks[tgt]).get("reducedMotionValue") if typ == "duration" else None
            rmw = f"; {num(rm['value'])} {rm['unit']} under reduced motion" if rm else ""
            return f'<span class="tt-v">{num(v["value"])}{e(v["unit"])}{extra}{rmw}</span>{via}'
    if typ == "typography" and isinstance(v, dict):
        x = ext(toks[tgt])
        fam = resolve(alias(v["fontFamily"]), toks)[1] if alias(v["fontFamily"]) else v["fontFamily"]
        wt = resolve(alias(v["fontWeight"]), toks)[1] if alias(v["fontWeight"]) else v["fontWeight"]
        lo = (x.get("minFontSize") or v["fontSize"])["value"] * 16
        hi = v["fontSize"]["value"] * 16
        size = f"{num(hi)} px" if abs(lo - hi) < 1e-9 else f"{num(lo)} to {num(hi)} px"
        track = f", tracking {num(x.get('trackingEm', 0))}em" if x.get("trackingEm") else ""
        return f'<span class="tt-v">{e(fam[0] if isinstance(fam, list) else fam)} {num(wt)}, {size}, line height {num(v["lineHeight"])}{track}</span>{via}'
    if typ == "fontFamily":
        return f'<span class="tt-v">{e(", ".join(v) if isinstance(v, list) else v)}</span>{via}'
    if typ == "cubicBezier":
        return f'<span class="tt-v">cubic-bezier({", ".join(num(x) for x in v)})</span>{via}'
    if typ in ("number", "fontWeight"):
        unit = ext(toks[tgt]).get("unit")
        css = ext(toks[tgt]).get("css")
        return f'<span class="tt-v">{num(v)}{" " + e(unit) if unit else ""}{f" (CSS {e(css)})" if css else ""}</span>{via}'
    return f'<span class="tt-v">{e(json.dumps(v))}</span>{via}'


def ratio(r):
    """DT-S11 (Gate 2 fix pass): one form for a contrast ratio across the guide, two decimals and "to 1": "3.10 to 1"."""
    return f"{float(r):.2f} to 1"


def threshold(r):
    """A threshold in WCAG's own form, "3 to 1", "4.5 to 1"; a measured ratio keeps two decimals (the editor's read, item 12)."""
    return f"{float(r):g} to 1"


def contrast_html(p, toks):
    """The contrast a color measures where it serves: its own surface for a role, each listed surface for a primitive."""
    t = toks[p]
    if t["$type"] != "color":
        return ""
    sem = p
    chain = [p]
    while alias(toks[chain[-1]]["$value"]) and len(chain) < 12:
        chain.append(alias(toks[chain[-1]]["$value"]))
    for c in chain:
        if ext(toks[c]).get("tier") == "semantic":
            sem = c
            break
    x = ext(toks[sem])
    if x.get("kind") == "surface":
        return ""
    last = p.split(".")[-1]
    if isinstance(x.get("contrast"), (int, float)):
        kind, need = KIND.get(x.get("kind"), (x.get("kind"), None))
        where = SURF.get(last) or SURF.get(sem.split(".")[-1]) or ""
        ground = alias(x.get("ground") or "")
        on = f"on {ground.split('.')[-2]} {ground.split('.')[-1][2:]}" if ground else f"on {where}"
        bits = [f'<span class="tt-r">{ratio(x["contrast"])} {e(on)}</span>, {e(kind)}' + (f", needs {threshold(need)}" if need else "")]
        if x.get("keylineContrast"):
            bits.append(f"keyline {ratio(x['keylineContrast'])}")
        for g, r in (x.get("contrastAlso") or {}).items():
            bits.append(f"{ratio(r)} on {e(g.split('.')[-2])}")
        return "; ".join(bits)
    if x.get("kind") == "background" and x.get("textContrast"):
        return "Text on it: " + "; ".join(f'{e(k.split(".")[-2] if k.split(".")[-1].startswith("on") else k.split(".")[-1])} {ratio(r)}'
                                          for k, r in x["textContrast"].items())
    if isinstance(x.get("contrast"), dict):
        kind, need = KIND.get(x.get("kind"), (x.get("kind"), None))
        return "; ".join(f'<span class="tt-r">{ratio(r)} on {e(s.capitalize())}</span>' for s, r in x["contrast"].items()) \
            + (f", {e(kind)}, needs {threshold(need)}" if need else (f", {e(kind)}" if kind else ""))
    return ""


# Apply 1 (FE6-29): the line under the search field, in the editor's words. build() stops if one of its examples finds no row.
# In the script, rank() puts a row whose name or use holds a typed word whole above a row that holds it inside another
# word, and a group with such a row above a group without one; an empty search puts every row and group back.
TRY = "Try caption, ask, focus, hover or group 2."
TRY_WORDS = ("caption", "ask", "focus", "hover", "group 2")

STYLE = """
.tt { font: var(--oa-type-body-small); color: var(--oa-color-text-primary) }
.tt-find { display: flex; flex-wrap: wrap; align-items: end; gap: var(--oa-space-100) var(--oa-space-300); margin: 0 0 var(--oa-space-200) }
.tt-find label { display: block; font: var(--oa-type-ui) }
.tt-q { box-sizing: border-box; min-height: var(--oa-size-target-touch); width: min(100%, 24rem); padding: 0 var(--oa-space-150);
  border: var(--oa-border-width-hairline) solid var(--oa-color-border-strong); background: var(--oa-color-field-ground); color: var(--oa-color-text-primary); font: var(--oa-type-body) }
.tt-q:focus-visible, .tt-copy:focus-visible, .tt-grp > summary:focus-visible, .tt-index a:focus-visible { outline: var(--oa-border-width-focus-ring) solid var(--oa-color-focus-ring); outline-offset: var(--oa-border-focus-offset) }
.tt-status { margin: 0; font: var(--oa-type-caption); color: var(--oa-color-text-secondary) }
/* Gate 2 fix pass (AX-4): under 48em the line keeps room for two lines, so "Copied" and a long name never push the table, and the
   Copy button that keeps focus, down the screen */
@media (max-width: 47.99em) { .tt-status { min-height: calc(2em * var(--oa-type-caption-line-height) + 2 * var(--oa-space-100)) } }
/* Apply 1 (FE6-29): the examples under the field. From 48em the status line keeps its place beside the field, a line higher */
.tt-try { margin: var(--oa-space-050) 0 0; font: var(--oa-type-caption); color: var(--oa-color-text-secondary) }
@media (min-width: 48em) { .tt-status { margin-bottom: calc(1em * var(--oa-type-caption-line-height) + var(--oa-space-050)) } }
.tt-about { margin: 0 0 var(--oa-space-150); font: var(--oa-type-caption); color: var(--oa-color-text-secondary) }
.tt-index { margin: 0 0 var(--oa-space-300); padding: 0; list-style: none; display: flex; flex-wrap: wrap; gap: 0 var(--oa-space-300) }
.tt-index li { display: flex; align-items: center; min-height: 1.75rem }
.tt-index a { color: var(--oa-color-text-primary); text-decoration: underline; text-underline-offset: .2em; font: var(--oa-type-body-small) }
.tt-index a:hover { text-decoration-thickness: var(--oa-border-width-rule) }
.tt-k { color: var(--oa-color-text-secondary); font-variant-numeric: tabular-nums }
.tt-grp { border-top: var(--oa-border-width-hairline) solid var(--oa-color-border-strong) }
.tt-grp:last-child { border-bottom: var(--oa-border-width-hairline) solid var(--oa-color-border-strong) }
.tt-grp > summary { display: list-item; min-height: var(--oa-size-target-touch); box-sizing: border-box; padding: var(--oa-space-100) 0; cursor: pointer;
  font: var(--oa-type-ui); font-weight: var(--oa-font-weight-bold); line-height: 1.75 }
.tt-grp > summary:hover .tt-gn { text-decoration: underline }
.tt-grp[open] > summary { border-bottom: var(--oa-border-width-hairline) solid var(--oa-color-border-strong) }
.tt-grp:target > summary { scroll-margin-top: 6rem }
.tt-groups { container-type: inline-size }
.tt table { border-collapse: collapse; width: 100%; table-layout: fixed; margin: 0 0 var(--oa-space-300) }
.tt col.tt-c1 { width: 30% } .tt col.tt-c2 { width: 18% } .tt col.tt-c3 { width: 27% } .tt col.tt-c4 { width: 9% } .tt col.tt-c5 { width: 16% }
.tt thead th { font: var(--oa-type-label); letter-spacing: var(--oa-type-label-letter-spacing); text-transform: uppercase; text-align: left;
  padding: var(--oa-space-100) var(--oa-space-200) var(--oa-space-100) 0; border-bottom: var(--oa-border-width-hairline) solid var(--oa-color-border-strong) }
.tt tbody th, .tt td { text-align: left; vertical-align: top; padding: var(--oa-space-150) var(--oa-space-200) var(--oa-space-150) 0;
  border-bottom: var(--oa-border-width-hairline) solid var(--oa-color-border-hairline); font: var(--oa-type-body-small) }
.tt tbody tr:last-child > * { border-bottom: 0 }
/* a name breaks only at a dot or a hyphen, and only when its cell lacks the room (call 13); so do the names in the
   sentence above the table (B37) */
.tt-n, .tt-c, .tt-via code, .tt-about code { overflow-wrap: normal; word-break: normal; hyphens: manual }
.tt-n { display: block; font-weight: var(--oa-font-weight-semibold) }
.tt-c { display: block; margin-top: var(--oa-space-050); font-size: .875rem; color: var(--oa-color-text-secondary) }
.tt-copy { box-sizing: border-box; margin-top: var(--oa-space-100); min-height: var(--oa-size-target-touch); padding: 0 calc(var(--oa-space-200) - 1px);
  border: var(--oa-border-width-hairline) solid var(--oa-color-border-strong); background: transparent; color: var(--oa-color-text-primary); font: var(--oa-type-ui); cursor: pointer }
/* Gate 2 fix pass (DT-S1): hover thickens the 1 px edge to 2 px, as chapter 18's Copy button does, and never an inset shadow (Rule 17.9) */
.tt-copy:hover { border-width: var(--oa-border-width-rule); padding: 0 calc(var(--oa-space-200) - 2px); text-decoration: underline }
/* Apply 1 (B37): what Copy did, in the pressed row, under its button */
.tt-said { display: block; margin-top: var(--oa-space-100); font: var(--oa-type-caption); color: var(--oa-color-text-secondary) }
/* The fix turn (the creative director's S7): a name in either line is code and stays whole. It moves to the next line
   where this one lacks the room, and breaks after a hyphen only where it is wider than the whole line (48 characters
   are 405 px, and a 390 px screen's line is 326 px) */
.tt-status code, .tt-said code { display: inline-block; max-width: 100%; overflow-wrap: normal }
.tt-sw { display: inline-block; width: 1.25rem; height: 1.25rem; margin-right: var(--oa-space-100); vertical-align: -.3em;
  box-shadow: inset 0 0 0 var(--oa-border-width-hairline) var(--oa-color-border-strong) }
.tt-v { font-variant-numeric: tabular-nums }
.tt-via { display: block; margin-top: var(--oa-space-050); font: var(--oa-type-caption); color: var(--oa-color-text-secondary) }
.tt-st .tt-mk { width: var(--oa-size-icon-small); height: var(--oa-size-icon-small); margin-right: .4em; vertical-align: -.2em }
.tt-st .tt-ok { color: var(--oa-color-state-success-mark) }
.tt-st.is-error { color: var(--oa-color-state-error-text); background: var(--oa-color-state-error-band); border-left: var(--oa-border-width-bar) solid var(--oa-color-state-error-bar); padding: var(--oa-space-100) var(--oa-space-150) }
/* under 40rem each row is a card: the name, then each value under its column's word (call 13, CA-M2) */
@container (max-width: 39.99rem) {
  .tt thead { position: absolute; width: 1px; height: 1px; overflow: hidden; clip-path: inset(50%) }
  .tt table, .tt tbody { display: block }
  .tt colgroup { display: none }
  .tt tr { display: block; padding: var(--oa-space-100) 0; border-bottom: var(--oa-border-width-hairline) solid var(--oa-color-border-hairline) }
  .tt tbody tr:last-child { border-bottom: 0 }
  .tt tbody th, .tt td { display: block; border: 0; padding: var(--oa-space-050) 0 }
  .tt td::before { display: block; font: var(--oa-type-label); letter-spacing: var(--oa-type-label-letter-spacing); text-transform: uppercase; color: var(--oa-color-text-secondary) }
  .tt td:nth-child(2)::before { content: "Value" }
  .tt td:nth-child(3)::before { content: "Use" }
  .tt td:nth-child(4)::before { content: "Tier" }
  .tt td:nth-child(5)::before { content: "Contrast" }
  .tt td:empty { display: none }
}
@media (forced-colors: active) { .tt-copy { border: 1px solid ButtonText } .tt-sw { forced-color-adjust: none } }
"""

SCRIPT = """
// Chapter 26's token table (round 2, call 13): each category is a group, closed until a reader opens it or searches.
// The search filters the rows, opens every group that holds a match and hides the rest, and says how many show; clearing
// it puts each group back as the reader left it. The index opens the group it names. Each Copy copies the name to
// write in CSS: the short name where the row's token names a surface, with the class or theme that sets its ground in
// the line, and the CSS name for every other token (B37). The line is also written into the pressed row.
// The script reads its own plate only, as every other plate script does (fix pass, call 13, DR-278 (d)): a class tt
// anywhere else on the page is never taken for the table.
(function () {
var S = document.currentScript && document.currentScript.closest('[data-specimen]');
if (!S) return;
S.querySelectorAll('.tt').forEach(function (box) {
  var q = box.querySelector('.tt-q'), status = box.querySelector('.tt-status'), words = status.querySelector('.tt-t');
  var groups = Array.prototype.slice.call(box.querySelectorAll('.tt-grp'));
  var rows = Array.prototype.slice.call(box.querySelectorAll('tbody tr'));
  var text = rows.map(function (r) { return r.textContent.replace(/\\s+/g, ' ').toLowerCase(); });
  var total = rows.length, timer = null, searching = false, setting = false, said = null, THEME = __THEME__;
  groups.forEach(function (g) { g.addEventListener('toggle', function () { if (!searching && !setting) g.setAttribute('data-user-open', g.open ? '1' : ''); }); });
  var openTo = function (g, on) { setting = true; g.open = on; setting = false; };
  // whole-word matches in a name or a use stand first, rows and groups (FE6-29); an empty search restores the order
  var key = rows.map(function (r) { return (r.querySelector('.tt-n').textContent + ' ' + r.querySelector('.tt-c').textContent + ' ' + r.cells[2].textContent).toLowerCase(); });
  var mine = groups.map(function (g) { return Array.prototype.slice.call(g.querySelectorAll('tbody tr')).map(function (r) { return rows.indexOf(r); }); });
  var rank = function (ws) {
    var res = ws.map(function (w) { return new RegExp('(^|[^a-z0-9])' + w.replace(/[^a-z0-9]/g, '\\\\$&') + '($|[^a-z0-9])'); });
    var sc = rows.map(function (r, i) { return r.hidden ? -1 : res.filter(function (x) { return x.test(key[i]); }).length; });
    var by = function (a, b) { return b[0] - a[0] || a[1] - b[1]; };
    groups.map(function (g, n) {
      var tb = g.querySelector('tbody'), best = -1;
      mine[n].map(function (i) { best = Math.max(best, sc[i]); return [sc[i], i]; }).sort(by).forEach(function (x) { tb.appendChild(rows[x[1]]); });
      return [best, n];
    }).sort(by).forEach(function (x) { groups[0].parentNode.appendChild(groups[x[1]]); });
  };
  // a line's parts: words, or a list of one for a name, which is set in code so it stays whole; gives back the first name
  var fill = function (to, parts, err) {
    to.textContent = '';
    if (err) { var b = document.createElement('b'); b.textContent = 'Error:'; to.append(b, ' '); }
    [].concat(parts).forEach(function (x) { var c = x; if (x.pop) { c = document.createElement('code'); c.textContent = x[0]; } to.append(c); });
    return to.querySelector('code');
  };
  // the line carries the count with its advice (F-5), and a copy's result with the success or the error mark (F-7)
  var say = function (t, mark) {
    fill(words, t, mark === 'err');
    status.querySelector('.tt-ok').toggleAttribute('hidden', mark !== 'ok');
    status.querySelector('.tt-er').toggleAttribute('hidden', mark !== 'err');
    status.classList.toggle('is-error', mark === 'err');
    if (mark === 'err') { status.setAttribute('data-red', 'working'); status.setAttribute('data-red-job', 'error'); } else { status.removeAttribute('data-red'); status.removeAttribute('data-red-job'); }
  };
  function filter() {
    var ws = q.value.toLowerCase().replace(/^--/, '').split(/\\s+/).filter(Boolean), shown = 0, open = 0;   // the search's words
    searching = ws.length > 0;
    rows.forEach(function (r, i) { var hit = ws.every(function (w) { return text[i].indexOf(w) >= 0; }); r.hidden = !hit; if (hit) shown++; });
    groups.forEach(function (g) {
      var any = !!g.querySelector('tbody tr:not([hidden])');
      if (searching) { g.hidden = !any; openTo(g, any); if (any) open++; }
      else { g.hidden = false; openTo(g, g.getAttribute('data-user-open') === '1'); }
    });
    rank(ws);
    say(!searching ? 'All ' + total + ' tokens, in ' + groups.length + ' groups. Open a group, or search.'
      : shown ? 'Showing ' + shown + ' of ' + total + ' tokens, in ' + open + (open === 1 ? ' group.' : ' groups.')
      : 'Showing 0 of ' + total + ' tokens. No token matches. Try a role, such as text or focus, or a surface, such as Charcoal.');
  }
  q.addEventListener('input', function () { clearTimeout(timer); timer = setTimeout(filter, 250); });
  box.addEventListener('click', function (ev) {
    var a = ev.target.closest && ev.target.closest('.tt-index a');
    if (a) {
      var id = a.getAttribute('href').slice(1), g = groups.filter(function (x) { return x.id === id; })[0];
      if (g) { ev.preventDefault(); if (searching) { q.value = ''; filter(); } g.setAttribute('data-user-open', '1'); openTo(g, true);
        var sm = g.querySelector('summary'); g.scrollIntoView({ block: 'start' }); sm.focus({ preventScroll: true }); }
      return;
    }
    var b = ev.target.closest && ev.target.closest('.tt-copy');
    if (!b) return;
    var name = b.getAttribute('data-copy'), row = b.parentNode, full = row.querySelector('.tt-c').textContent;
    var on = name !== full && /-on-(\\w+)$/.exec(full);
    var where = !on ? ['.'] : ['. Set ', ['.oa-surface-' + on[1]], ' on the block' + (THEME[on[1]] ? ', or let the ' + THEME[on[1]] + ' theme set the ground.' : '.')];
    // the sentence also stands in the pressed row until the next press, where a reader far down the table sees it
    var note = function () { if (said) said.remove(); said = row.appendChild(document.createElement('span')); said.className = 'tt-said'; return said; };
    var done = function () { var t = ['Copied ', [name]].concat(where); say(t, 'ok'); fill(note(), t); };
    // refused: the row's line prints the name to copy, selected, so the words and the selection agree
    var fail = function () {
      var t = ['The browser blocked copying. ', [name], ' is selected: press Control and C, or Command and C.'], r = document.createRange(), s = window.getSelection();
      say(t, 'err');
      r.selectNodeContents(fill(note(), t, 1)); s.removeAllRanges(); s.addRange(r);
    };
    if (navigator.clipboard && navigator.clipboard.writeText) navigator.clipboard.writeText(name).then(done, fail); else fail();
  });
});
})();
"""


# The table is reader text (guide_check.js's codes and retiredWords tests hold every reader page to this). Since
# 6.0.0-gate2.8 (DR-218) every description in tokens.json is written for readers, so the table prints each one word for
# word, and this guard stops the script on any description that brings back a studio code, a retired name or an
# internal one, so a new one cannot slip through. Round 1 rewrote the descriptions here; the source now does.
NOT_FOR_READERS = re.compile(r"\b(?:DR|D1|D2|G1)-\d+|\bT-\d+\b|\bN-\d+\b|\b(?:PP|BE|CD|CA|AX|RP)-[MS]\d+|\b[RIS]\d+\b|"
                             r"Signal Grid|\bV5\b|\bV4\.2\b|the studio|\bGates?\b|\bPhase\b|Master Brief|Atlas V7|\bBoard \d|"
                             r"Explainer|palette lab|stretch test|Night Edition|treatment [A-Z]\b|\bpair [A-Z]\b|dark atlas|\bsection \d")


def reader(text, where):
    """A description as the guide's readers see it: tokens.json's words, held to the guard above."""
    left = NOT_FOR_READERS.search(text)
    if left:
        raise SystemExit(f"token_table_build: the description of {where} says {left.group(0)!r} to readers: {text}")
    return text


def build(tokens_path):
    tree = json.loads(Path(tokens_path).read_text())
    meta = tree.get("$extensions", {}).get(NS, {})
    toks = flatten(tree)
    groups = {}
    for p in toks:
        groups.setdefault(group_of(p), []).append(p)
    n = len(toks)
    prove_short_names(toks, Path(tokens_path).with_name("tokens.css"))
    eg_long = css_name(SHORT_EXAMPLE)
    eg_short, eg_surface = short_name(eg_long)
    if SHORT_EXAMPLE not in toks or not eg_surface:
        raise SystemExit(f"token_table_build: the example {SHORT_EXAMPLE} is no longer a token that names a surface")
    version = meta.get("tokenSetVersion", "")
    index, body = [], []
    head = ('<colgroup><col class="tt-c1"><col class="tt-c2"><col class="tt-c3"><col class="tt-c4"><col class="tt-c5"></colgroup>'
            '<thead><tr><th scope="col">Token</th><th scope="col">Value</th><th scope="col">Use</th><th scope="col">Tier</th><th scope="col">Contrast</th></tr></thead>')
    for g, paths in groups.items():
        gid = f"tt-g-{slug(g)}"
        index.append(f'<li><a href="#{gid}">{e(g)}</a>&nbsp;<span class="tt-k">({len(paths)})</span></li>')
        rows = []
        for p in paths:
            t = toks[p]
            x = ext(t)
            cn = css_name(p)
            # B37: Copy hands over the short name of a token that names a surface, and its name says so and names the surface,
            # which keeps the rows of one role apart (Rule 18.13: every Copy names its own value)
            short, surface = short_name(cn)
            rows.append(f'<tr><th scope="row"><span class="tt-n">{dots(p)}</span><code class="tt-c">{hyph(cn)}</code>'
                        f'<button type="button" class="tt-copy" data-copy="{e(short)}" aria-label="Copy {e(short)}{", on " + surface.capitalize() if surface else ""}">Copy</button></th>'
                        f'<td>{value_html(p, toks)}</td><td>{e(reader(t.get("$description", ""), p))}</td><td>{e(TIER.get(x.get("tier"), "Untiered"))}{", deprecated" if "$deprecated" in t else ""}</td>'
                        f'<td>{contrast_html(p, toks)}</td></tr>')
        body.append(f'<details class="tt-grp" id="{gid}"><summary><span class="tt-gn" id="{gid}-n">{e(g)}</span> <span class="tt-k">({len(paths)})</span></summary>'
                    f'<table aria-labelledby="{gid}-n">{head}<tbody>{"".join(rows)}</tbody></table></details>')
    texts = [re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", "", r))).lower() for b in body for r in re.findall(r"<tr>.*?</tr>", b.split("<tbody>", 1)[1], re.S)]
    for q in TRY_WORDS:
        if q not in TRY or not any(all(w in t for w in q.split()) for t in texts):
            raise SystemExit(f"token_table_build: the example {q!r} finds no token, or the line under the field does not print it")
    return (f'<!-- Generated by work/build/scripts/phase-2/token_table_build.py from work/build/tokens/tokens.json, version {e(version)}, {n} tokens. '
            f'Do not edit by hand: run the script; its --check fails when this file and tokens.json disagree. -->\n'
            f'<style>{STYLE}</style>\n'
            f'<div class="tt" data-token-count="{n}" data-token-version="{e(version)}">'
            f'<div class="tt-find"><div><label for="tt-q">Search the tokens</label>'
            f'<input class="tt-q" id="tt-q" type="search" autocomplete="off" spellcheck="false" aria-describedby="tt-try tt-status">'
            f'<p class="tt-try" id="tt-try">{e(TRY)}</p></div>'
            f'<p class="tt-status tt-st" id="tt-status" role="status">'
            f'<svg class="tt-mk tt-ok" viewBox="0 0 16 16" width="16" height="16" aria-hidden="true" focusable="false" data-icon="U-success" data-icon-family="utility" hidden><use href="#oa-sym-u-success-16px"/></svg>'
            f'<svg class="tt-mk tt-er" viewBox="0 0 16 16" width="16" height="16" aria-hidden="true" focusable="false" data-icon="U-error" data-icon-family="utility" hidden><use href="#oa-sym-u-error-16px"/></svg>'
            f'<span class="tt-t">All {n} tokens, in {len(groups)} groups. Open a group, or search.</span></p></div>'
            f'<p class="tt-about">Every token in tokens.json, version {e(version)}, in {len(groups)} groups by category. Each row gives the name and CSS name, '
            f'the value, the use, the tier and the contrast the token measures where it serves.</p>'
            f'<p class="tt-about">In your CSS write a color’s short name, the CSS name without its surface. For <code>{hyph(eg_long)}</code>, write '
            f'<code>{hyph(eg_short)}</code> inside <code>.oa-surface-{e(eg_surface)}</code> (Rule 26.3).</p>'
            f'<ul class="tt-index" aria-label="Token groups">{"".join(index)}</ul>'
            f'<div class="tt-groups">{"".join(body)}</div></div>\n'
            f'<script>{SCRIPT.replace("__THEME__", json.dumps(THEME).replace(chr(34), chr(39)))}</script>\n'), n, version


def preview(fragment, out):
    """The specimen in a page with tokens.css and the shell's CSS, in a stage as guide_build.py frames it, for tests."""
    css = TOKENS_CSS.read_text()
    shell = (SHELL / "guide-shell.css").read_text()
    frag = re.sub(r"(<style\b[^>]*>)(.*?)(</style>)", lambda m: f'{m.group(1)}@scope ([data-specimen="{SID}"]) {{\n{m.group(2)}\n}}{m.group(3)}', fragment, flags=re.S)
    page = (f'<!doctype html><html lang="en" data-oa-theme="light"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">'
            f'<title>Token table preview</title><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter+Tight:wght@600;700;800&amp;family=Inter:wght@400;500;600;700&amp;display=swap">'
            f'<style>{css}</style><style>{shell}</style></head><body class="oa-surface-newsprint"><main id="main" style="padding:0 var(--m)">'
            f'<div class="plate-stage oa-surface-newsprint" data-specimen="{SID}" role="group" aria-label="Token table, interactive specimen">{frag}</div></main></body></html>')
    Path(out).write_text(page)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--tokens", default=str(TOKENS_JSON))
    ap.add_argument("--out", default=str(OUT))
    ap.add_argument("--check", action="store_true", help="fail if the specimen on disk differs from what tokens.json makes")
    ap.add_argument("--preview", help="also write a test page that shows the specimen in the shell")
    a = ap.parse_args()
    frag, n, version = build(a.tokens)
    out = Path(a.out)
    if a.check:
        if not out.exists() or out.read_text() != frag:
            print(f"token_table_build --check: {out.name} is not what tokens.json {version} makes; run the script.")
            sys.exit(1)
        print(f"token_table_build --check: {out.name} matches tokens.json {version}, {n} tokens.")
        return
    out.write_text(frag)
    print(f"token_table_build: wrote {out} ({len(frag.encode()):,} bytes), {n} tokens, version {version}.")
    if a.preview:
        preview(frag, a.preview)
        print(f"  preview: {a.preview}")


if __name__ == "__main__":
    main()
