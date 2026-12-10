"""Chapter 24, Reports (design director), Phase 4, chat 15, December 5, 2026.

The report Research brief 01 at twenty pages (DR-407, D4-1091), its reader and the rules that teach the report's template
system. Layout and plates follow work/handoffs/phase-4/20261201_Chapter-24-25-Specs.md (DD15a-1 to DD15a-8, corrected by
chat 15 and marked "(chat 15)") and work/handoffs/phase-4/20261205_Chapter-24-Twenty-Page-Specs.md (the running order and
the eighteen templates). The pages are drawn by the application kit (A44, Engineer R's report-page renderer, contract R15-C1
to R15-C4); a correct plate holds only its words around a placeholder, <div data-oa-app="A44" ...>, and the guide build sets
the kit's frames in its place.

Usage:
    python3 -I work/build/scripts/phase-4/phase4_ch24_build.py                    write the chapter, specimens and manifest
    python3 -I work/build/scripts/phase-4/phase4_ch24_build.py --check            build everything in memory and report
    python3 -I work/build/scripts/phase-4/phase4_ch24_build.py --page-words A44   print one application's words as JSON
                                                                                   (A44, A03, or "all"); writes nothing

Writes (once the chapter is built; the skeleton writes nothing):
    work/build/guide/chapters/24-reports.json        the chapter, in the content contract chapters 16, 20 to 23 follow
    work/build/guide/specimens/s-24-*.html           one fragment per specimen this generator owns
    work/build/guide/specimens/manifest-reports.json this chapter's manifest, written whole

Words. Every word a reader meets lives in the editor's module, work/build/scripts/phase-4/phase4_ch24_words.py (one
writer: the editor). This file imports it and never types a word of its own into the guide; a word it needs and the module
does not hold yet prints as a stand-in, ⟦key⟧, and is listed under "Words for" in the design director's notes.

--page-words prints, for the kit (contract R15-C2 as amended at 01:26 UTC, and the design director's "Contracts"):
    A44   {"A44": {"series", "locked", "pages": the editor's page_words('all'), a list in reading order, each page with
           its "number", "slug", "side", "name", "template", "tone", "kicker", "label", "alt", "foot" and its template's
           slots as the editor names them; "reader": READER with reader_lists() merged in; "report": the PDF's title and
           the label words; "pacing_alt"; "order": the running order as the twenty-page specs set it, one entry a page,
           {"n", "slug", "template", "side", "tone", "act", "red", "lockmark"}; "view_alts"; "hyphenation": the
           editor's HYPHENATION unchanged, {word: word with its allowed breaks as hyphens} (DD15-8, chat 15b)}}
    A03   {"A03": the kit sample's keys, page 3 on the report's system}
    all   both
"""
import argparse
import importlib.util
import json
import pathlib
import re
import sys

sys.dont_write_bytecode = True
HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[3]
OUT_CH = ROOT / 'work/build/guide/chapters/24-reports.json'
OUT_SP = ROOT / 'work/build/guide/specimens'
MANIFEST = OUT_SP / 'manifest-reports.json'
CH = '24'


def _load(name, folder):
    spec = importlib.util.spec_from_file_location(name, folder / f'{name}.py')
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod
    spec.loader.exec_module(mod)
    return mod


WD = _load('phase4_ch24_words', HERE)


# ================================================================================================ the running order
# The twenty-page specs, hand-over 1 (01:27 UTC). Slugs are the editor's page keys: where the editor's ORDER names a page
# differently, the editor's slug governs and this table follows it (see order()). Template names are the renderer's
# (R15-C1: lower case, hyphens). act: 0 for the front matter and the covers, 4 for the end matter (pages 18 and 19). red: the page's working red
# ('point' the third claim, 'ask' the second, None for none; signature marks never count). lockmark: 'L3', 'head', 'L6',
# or None.
RUNNING_ORDER = [
    # n   slug               template           tone         act  red      lockmark
    (1, 'cover', 'cover', 'light', 0, None, 'L3'),
    (2, 'contents', 'contents', 'light', 0, None, None),
    (3, 'summary', 'summary', 'light', 0, None, 'head'),
    (4, 'opener_1', 'opener', 'dark', 1, None, None),
    (5, 'question', 'narrative', 'light', 1, None, 'head'),
    (6, 'household', 'case-study', 'light', 1, None, None),
    (7, 'day', 'case-study', 'light', 1, None, 'head'),
    (8, 'opener_2', 'opener', 'prussian', 2, None, None),
    (9, 'reading_key', 'reading-key', 'light', 2, None, 'head'),
    (10, 'route', 'system-map', 'light', 2, None, None),
    (11, 'budget', 'evidence', 'light', 2, None, 'head'),
    (12, 'revised_route', 'comparison', 'light', 2, None, None),
    (13, 'timeline', 'timeline', 'light', 2, None, 'head'),
    (14, 'opener_3', 'opener', 'dark', 3, None, None),
    (15, 'action', 'action', 'light', 3, None, 'head'),
    (16, 'meeting', 'ask', 'light', 3, 'ask', None),
    (17, 'after', 'follow-through', 'light', 3, None, 'head'),
    (18, 'sources', 'sources', 'light', 4, None, None),
    (19, 'about', 'about', 'light', 4, None, 'L6'),
    (20, 'back', 'back-cover', 'dark', 0, None, None),
]
SPREADS = [(None, 1)] + [(v, v + 1) for v in range(2, 20, 2)] + [(20, None)]
CENTER = (10, 11)


def order():
    """The running order as the kit reads it, checked against the specs' rules (hand-over 1, 1.3)."""
    out = [{'n': n, 'slug': s, 'template': t, 'side': 'recto' if n % 2 else 'verso', 'tone': tone, 'act': a,
            'red': red, 'lockmark': lm} for n, s, t, tone, a, red, lm in RUNNING_ORDER]
    bad = []
    if [p['n'] for p in out] != list(range(1, 21)):
        bad.append('pages are not 1 to 20 in order')
    dark = [p['n'] for p in out if p['tone'] != 'light']
    for a, b in SPREADS:
        if a in dark and b in dark:
            bad.append(f'dark pages {a} and {b} face each other')
        reds = [p for p in out if p['n'] in (a, b) and p['red']]
        if len(reds) > 1:
            bad.append(f'spread {a} and {b} holds two working reds')
        locks = [p for p in out if p['n'] in (a, b) and p['lockmark']]
        if len(locks) > 1:
            bad.append(f'spread {a} and {b} shows the lockmark twice (Rule 08.2)')
    for p in out:
        if p['template'] == 'opener' and p['side'] != 'verso':
            bad.append(f'page {p["n"]}: an opener sits on a verso')
        if p['tone'] == 'prussian' and p['red']:
            bad.append(f'page {p["n"]}: red never sits on Prussian (Rule 05.3)')
    if bad:
        raise SystemExit('running order: ' + '; '.join(bad))
    return out


# ================================================================================================ the stage A helpers
P2 = HERE.parent / 'phase-2'
B = _load('stage_a_systems_build', P2)
C = sys.modules['stage_a_systems_core']
T = C.Tokens(C.TOKENS_JSON, C.TOKENS_CSS)
ctx = B.Ctx(T, {}, 'final')
KIT_PLATES = ROOT / 'work/build/app-kit/plates'
CODE_DIR = ROOT / 'work/build/guide/code'
READER_CODE, READER_CODE_RULE = 'c-24-report-reader', '24.3'
NB = C.NBSP


class Waiting(Exception):
    """A plate whose frames come from the kit, or whose words come from the editor, and are not there yet."""


STANDS = []


def w(path, default=None):
    """A word from the editor's module by key path (W.title, R.24.1.rule). A word not written yet is a stand-in, ⟦key⟧,
    recorded so the chapter is not written with it (V33's tripwire: this file never types a reader's word)."""
    cur = {'W': getattr(WD, 'W', {}), 'R': getattr(WD, 'R', {})}
    keys = path.split('.')
    if keys[0] == 'R':
        keys = ['R', '.'.join(keys[1:3])] + keys[3:]
    for k in keys:
        if isinstance(cur, dict) and k in cur:
            cur = cur[k]
        else:
            STANDS.append(path)
            return default if default is not None else f'⟦{path}⟧'
    return cur


def _esc(x):
    return str(x).replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')


# ================================================================================================ the rule plan
# Thirteen rules, on the editor's R['24.1'] to R['24.13'] (DD15a-6.1's plan as the twenty pages change it; the rail is
# part of Rule 24.1's page). Each: the kit's part views its correct plate shows (A44, hand-over 2, 2.5), or a drawing this
# file makes from the running order; the failure it draws (as the editor's failure caption and alt describe it); its
# tokens and its related chapters and rules.
RULES = {
    '24.1': dict(views=['system'], fail='equal_margins',
                 tokens=['oa.color.surface.newsprint', 'oa.color.border.hairline.onNewsprint'],
                 related=(['06', '07'], ['06.2', '07.1'])),
    '24.2': dict(views=['p05-rail'], switch='on', fail='off_grid',
                 tokens=['oa.type.title', 'oa.type.section', 'oa.type.figure', 'oa.type.quote', 'oa.type.body',
                         'oa.type.caption'],
                 related=(['06', '07'], ['06.1', '06.2', '06.4', '07.1', '07.4'])),
    '24.3': dict(views=[], drawing='spreads', fail='two_reds',
                 tokens=['oa.color.action.ask.fill.onNewsprint', 'oa.color.identity.signature.onNewsprint'],
                 related=(['05', '08'], ['05.3', '08.2'])),
    '24.4': dict(views=['p02-map'], fail='dark_facing',
                 tokens=['oa.color.surface.charcoal', 'oa.color.surface.prussian'],
                 related=(['05'], ['05.1'])),
    '24.5': dict(views=['p01-masthead', 'p01'], fail='photo_and_b',   # CD-S9 (chat 15b): the whole cover, not its crop
                 tokens=['oa.type.title', 'oa.color.text.primary.onNewsprint'],
                 related=(['04', '12', '16'], ['04.8', '12.4', '16.8'])),
    '24.6': dict(views=['p03-finding'], fail='withheld',
                 tokens=['oa.type.figure', 'oa.type.h4'],
                 related=(['13', '14'], ['13.1', '14.2'])),
    '24.7': dict(views=['p04-numeral'], fail='red_opener',
                 tokens=['oa.color.surface.charcoal', 'oa.color.surface.prussian', 'oa.color.text.secondary.onCharcoal',
                         'oa.color.text.primary.onPrussian'],
                 related=(['05', '09'], ['05.1', '05.3', '09.4'])),
    '24.8': dict(views=['p05-photo'], fail='gray_box',
                 tokens=['oa.color.border.strong.onNewsprint'],
                 related=(['16'], ['16.1', '16.5', '16.8'])),
    '24.9': dict(views=['p11-head'], fail='across_fold',
                 tokens=['oa.chart.color.chip.fill.onNewsprint', 'oa.color.tint.stoneN70'],
                 related=(['14', '15'], ['14.2', '14.6'])),
    '24.10': dict(views=['s06-figures'], fail='disagree',
                  tokens=['oa.type.figure'],
                  related=(['13', '14'], ['13.8', '14.14'])),
    '24.11': dict(views=['p16-card'], fail='band_no_keyline',
                  tokens=['oa.color.action.ask.fill.onNewsprint', 'oa.color.border.strong.onNewsprint'],
                  related=(['05'], ['05.3', '05.5'])),
    '24.12': dict(views=['p19-strip'], fail='wrong_tagline', table='lengths',   # CD-M7, PR-4 (chat 15b)
                  tokens=['oa.color.identity.signature.onNewsprint', 'oa.color.surface.charcoal'],
                  related=(['02', '03', '08'], ['03.2', '08.2'])),
    '24.13': dict(views=['p18-table'], fail='imposed_reading',
                  tokens=['oa.color.surface.newsprint'],
                  related=(['05', '19'], ['05.2'])),
}

# The press sheets (the twenty-page specs, hand-over 5): each printer's spread sums to 21; the center sheet's inside face is
# the center spread. Checked here so the running order and the imposition never drift apart.
IMPOSITION = [((20, 1), (2, 19)), ((18, 3), (4, 17)), ((16, 5), (6, 15)), ((14, 7), (8, 13)), ((12, 9), (10, 11))]
if any(a + b != 21 for sh in IMPOSITION for a, b in sh):
    raise SystemExit('imposition: a printer’s spread does not sum to 21')
if (10, 11) != IMPOSITION[-1][1] or CENTER != (10, 11):
    raise SystemExit('imposition: the center sheet’s inside face is not pages 10 and 11')


# ================================================================================================ the kit's plates
def kit_plate(aid):
    f = KIT_PLATES / f'{aid.lower()}.json'
    if not f.exists():
        raise Waiting(f'the kit has not drawn {aid} yet (work/build/app-kit/plates/{aid.lower()}.json)')
    return json.loads(f.read_text())


def views_of(aid):
    try:
        return {v['key']: v for v in kit_plate(aid).get('views', [])}
    except Waiting:
        return {}


def app(aid, keys, switch=None, mode=None):
    """The kit's placeholder (contract C4, R15-C3) for views the kit has drawn; Waiting until each one is in its plate."""
    have = views_of(aid)
    miss = [k for k in keys if k not in have]
    if not have:
        kit_plate(aid)
    if miss:
        raise Waiting(f'{aid} has no view {", ".join(miss)} yet (hand-over 2, 2.5)')
    v = f' data-oa-app-views="{" ".join(keys)}"' if keys else ''
    sw = f' data-oa-app-switch="{switch}"' if switch else ''
    md = f' data-oa-app-mode="{mode}"' if mode else ''
    return f'<div data-oa-app="{aid}"{v}{sw}{md}></div>'


# ================================================================================================ layout
BASE = (f'.w{{{ctx.ty("body")};color:var(--oa-color-text-primary);max-width:100%}}:where(.w) :where(p){{margin:0}}'
        '.w *{box-sizing:border-box}'
        f'.cap{{{ctx.ty("caption")};color:var(--oa-color-text-secondary)}}.mt16{{margin-top:16px}}.mt24{{margin-top:24px}}'
        f'.tb{{border-collapse:collapse;width:100%;{ctx.ty("bodySmall")}}}.tb th{{{ctx.ty("label")};text-align:left;'
        f'padding:8px 12px 8px 0;border-bottom:2px solid {ctx.v("oa.color.border.strong.onNewsprint")}}}'
        f'.tb td{{padding:8px 12px 8px 0;border-bottom:1px solid {ctx.v("oa.color.border.hairline.onNewsprint")};'
        'vertical-align:top}.tb td.n{text-align:right;font-variant-numeric:tabular-nums}'
        '.sc svg{display:block;width:100%;max-width:40rem;height:auto}')
# the schematic's inks, by token only (no literal color in a specimen)
SC = (f'.pg{{fill:{ctx.v("oa.color.surface.newsprint")};stroke:{ctx.v("oa.color.border.strong.onNewsprint")};stroke-width:1.5}}'
      f'.dk{{fill:{ctx.v("oa.color.surface.charcoal")};stroke:{ctx.v("oa.color.surface.charcoal")};stroke-width:1.5}}'
      f'.pr{{fill:{ctx.v("oa.color.surface.prussian")};stroke:{ctx.v("oa.color.surface.prussian")};stroke-width:1.5}}'
      f'.tx{{fill:{ctx.v("oa.color.tint.stoneN70")}}}.tx2{{fill:{ctx.v("oa.color.text.primary.onNewsprint")}}}'
      f'.gl{{stroke:{ctx.v("oa.color.border.hairline.onNewsprint")};stroke-width:1;fill:none}}'
      f'.rd{{fill:{ctx.v("oa.color.palette.pillarRed")};stroke:{ctx.v("oa.color.border.strong.onNewsprint")};stroke-width:1.5}}'
      f'.rdn{{fill:{ctx.v("oa.color.palette.pillarRed")}}}'
      f'.st{{fill:{ctx.v("oa.color.palette.stone")}}}.ln{{stroke:{ctx.v("oa.color.border.strong.onNewsprint")};'
      'stroke-width:1.5;fill:none}.fd{stroke-dasharray:6 4}'
      f'.fo{{{ctx.ty("label")};fill:{ctx.v("oa.color.text.primary.onNewsprint")}}}'
      f'.fg{{{ctx.ty("figure", fixed="ceil")};fill:{ctx.v("oa.color.text.primary.onNewsprint")}}}'
      f'.bk{{max-width:20rem;aspect-ratio:612/792;padding:24px;display:flex;align-items:flex-end;'
      f'background:{ctx.v("oa.color.surface.charcoal")}}}'
      f'.tg{{{ctx.ty("h3")};overflow-wrap:anywhere;color:{ctx.v("oa.color.text.primary.onCharcoal")}}}')


def css(extra=''):
    return f'<style>{BASE}{extra}</style>'


# 15c-GC-1 (chat 15d, the main session): the plates the four-width check found drawing print at true points declare
# the build's print exemption from the screen sizes, with the reason in notes (guide_build.py allows it for a print piece)
PRINT_SCALE = {'s-24-6-correct', 's-24-11-correct', 's-24-5-correct', 's-24-7-correct', 's-24-11-failure', 's-24-8-correct', 's-24-10-correct', 's-24-4-correct', 's-24-12-correct', 's-24-opener', 's-24-9-correct', 's-24-2-correct', 's-24-10-failure', 's-24-13-correct'}
PRINT_SCALE_NOTE = "It draws print at true points (1 pt as 1.333 px), so its type sits off the screen type scale by design (D2-254's print exemption, 15c-GC-1, chat 15d)."
# 15c-GC-5 (chat 15d): Rule 24.12's failure plate misquotes the tagline on purpose, a failure case the build allows
LOCKED = {'s-24-12-failure'}


def spec(sid, html, rule, alt, kit=(), **kw):
    kw.setdefault('readable', True)
    if sid in PRINT_SCALE:
        kw['exempt'] = list(kw.get('exempt') or []) + ['scale']
        kw['notes'] = ((kw.get('notes') or '').rstrip() + ' ' + PRINT_SCALE_NOTE).strip()
    if sid in LOCKED:
        kw['exempt'] = list(kw.get('exempt') or []) + ['locked']
    ctx.spec(sid, prune(html), CH, rule, alt, **kw)
    return sid


def svg(vw, vh, body, label=None):
    return (f'<div class="sc"><svg viewBox="0 0 {vw} {vh}" width="{vw}" height="{vh}" aria-hidden="true" focusable="false">'
            f'{body}</svg></div>')


# Schematic pages: a Letter page 612 by 792 drawn at a quarter, so a spread is 306 by 198
PW, PH = 153, 198


def page(x, y=0, cls='pg'):
    return f'<rect class="{cls}" x="{x}" y="{y}" width="{PW}" height="{PH}"/>'


def lines(x, y, w_, n, step=6, h=2.5, cls='tx'):
    """n lines of text as bars, one path (the last line shorter, as a paragraph's last line is)."""
    d = ''.join(f'M{x} {y + i * step:g}h{(w_ if i < n - 1 else w_ * 0.6):.1f}v{h}H{x}z' for i in range(n))
    return f'<path class="{cls}" d="{d}"/>'


def _split_top(sel):
    parts, depth, cur = [], 0, ''
    for c in sel:
        depth += {'(': 1, '[': 1, ')': -1, ']': -1}.get(c, 0)
        if c == ',' and depth == 0:
            parts.append(cur)
            cur = ''
        else:
            cur += c
    return parts + [cur]


def prune_css(css_, used):
    """Keep only the rules whose classes the fragment uses (chapter 22's pruning, so a plate carries no unused style)."""
    out, i = [], 0
    while i < len(css_):
        j = css_.find('{', i)
        if j < 0:
            out.append(css_[i:])
            break
        sel = css_[i:j].strip()
        depth, k = 0, j
        while True:
            if css_[k] == '{':
                depth += 1
            elif css_[k] == '}':
                depth -= 1
                if depth == 0:
                    break
            k += 1
        body = css_[j + 1:k]
        if sel.startswith(('@media', '@container', '@supports')):
            inner = prune_css(body, used)
            if inner.strip():
                out.append(f'{sel}{{{inner}}}')
        elif sel.startswith('@'):
            out.append(f'{sel}{{{body}}}')
        else:
            keep = [q for q in _split_top(sel) if all(c in used for c in re.findall(r'\.([A-Za-z][\w-]*)', q))]
            if keep:
                out.append(','.join(keep) + '{' + body + '}')
        i = k + 1
    return ''.join(out)


def prune(html):
    bare = re.sub(r'<style\b[^>]*>.*?</style>', '', html, flags=re.S)
    used = {c for v in re.findall(r'class="([^"]*)"', bare) for c in v.split()}
    out = re.sub(r'(<style\b[^>]*>)(.*?)(</style>)', lambda m: m.group(1) + prune_css(m.group(2), used) + m.group(3),
                 html, flags=re.S)
    return out.replace('<style></style>', '')


# ------------------------------------------------------------------------------------------------ the failure drawings
def f_equal_margins():
    """Two facing pages with equal margins: the gap at the fold twice the outside margin (the editor's 24.1 alt)."""
    m = 13.5   # 54 pt of 612 at a quarter
    blk = lambda x0: lines(x0, 16, PW - 2 * m, 26, 6.5)
    return svg(2 * PW + 2, PH + 2, page(1, 1) + page(PW + 1, 1) + blk(1 + m) + blk(PW + 1 + m))


def f_off_grid():
    """Two columns under baseline lines; the right column on 12 pt leading drifts between the lines by its fourth."""
    grid = ''.join(f'<line class="gl" x1="10" y1="{30 + i * 8.25:.2f}" x2="143" y2="{30 + i * 8.25:.2f}"/>' for i in range(18))
    left = ''.join(f'<rect class="tx2" x="12" y="{30 + i * 8.25 - 3:.2f}" width="58" height="2.5"/>' for i in range(10))
    right = ''.join(f'<rect class="tx2" x="80" y="{30 + i * 6 - 3:.2f}" width="58" height="2.5"/>' for i in range(14))
    return svg(PW + 2, PH + 2, page(1, 1) + grid + left + right)


def f_two_reds():
    """Two facing pages, a red bar on the left and a red button on the right."""
    return svg(2 * PW + 2, PH + 2, page(1, 1) + page(PW + 1, 1) + lines(14, 30, 110, 6) + lines(PW + 14, 30, 110, 6)
               + '<rect class="tx" x="14" y="90" width="60" height="10"/><rect class="rd" x="14" y="106" width="96" height="10"/>'
               + '<rect class="tx" x="14" y="122" width="44" height="10"/>'
               + f'<rect class="rd" x="{PW + 14}" y="140" width="70" height="18" rx="2"/>')


def f_dark_facing():
    """A row of page outlines in which two dark pages sit side by side in one pair."""
    out = ''
    for i, cls in enumerate(['pg', 'pg', 'pg', 'dk', 'dk', 'pg', 'pg', 'pg']):
        x = 1 + i * 30 + ((i + 1) // 2) * 8
        out += f'<rect class="{cls}" x="{x}" y="1" width="30" height="39"/>'
    return svg(282, 42, out)


def f_photo_and_b():
    """A cover with a photograph across its middle and a large ampersand cut by its corner."""
    return svg(PW + 2, PH + 2, page(1, 1) + lines(12, 20, 100, 2, 10, 6, 'tx2')
               + '<rect class="st" x="12" y="70" width="129" height="70"/>'
               + '<path class="dk" d="M96 150c34 0 56 22 56 49h-66c0-14 4-30 10-49z"/>')


def f_withheld():
    """CD-M5 (chat 15b): a key finding as a vague summary sets it, its head and its sentence at page 3's styles and no
    figure, so the missing figure is what the reader sees (the editor's words, R['24.6']['fail_head'] and ['fail_text'])."""
    return (f'<div class="fw"><p class="fh">{_esc(w("R.24.6.fail_head"))}</p>'
            f'<p class="ft">{_esc(w("R.24.6.fail_text"))}</p></div>')


def f_red_opener():
    """A dark page with a large question and a red line under it."""
    ink = ctx.v('oa.color.text.primary.onCharcoal')
    return svg(PW + 2, PH + 2, page(1, 1, 'dk') + f'<rect x="12" y="104" width="110" height="14" style="fill:{ink}"/>'
               + f'<rect x="12" y="124" width="84" height="14" style="fill:{ink}"/><rect class="rdn" x="12" y="146" width="84" height="3"/>')


def f_gray_box():
    """A narrative page with a plain gray rectangle where a photograph would go."""
    return svg(PW + 2, PH + 2, page(1, 1) + lines(12, 18, 110, 2, 8, 5, 'tx2') + '<rect class="st" x="12" y="50" width="129" height="64"/>'
               + lines(12, 126, 120, 8))


def f_across_fold():
    """Two facing pages with a bar chart running across the fold, one bar split by it."""
    bars = ''.join(f'<rect class="tx2" x="40" y="{70 + i * 20}" width="{wd}" height="12"/>' for i, wd in enumerate((240, 150, 90)))
    return svg(2 * PW + 2, PH + 2, page(1, 1) + page(PW + 1, 1) + bars + f'<line class="ln" x1="{PW + 1}" y1="0" x2="{PW + 1}" y2="{PH + 2}"/>')


def f_disagree():
    """Two pages side by side, one printing one count and the other another for the same route (the editor's words)."""
    figs = w('R.24.10.fail_figures', None)
    a, b = (figs[0], figs[1]) if isinstance(figs, (list, tuple)) and len(figs) == 2 else ('⟦R.24.10.fail_figures⟧', '')
    return svg(2 * PW + 2, PH + 2, page(1, 1) + page(PW + 1, 1)
               + f'<text class="fg" x="14" y="80">{_esc(a)}</text><text class="fg" x="{PW + 14}" y="80">{_esc(b)}</text>'
               + lines(14, 100, 110, 8) + lines(PW + 14, 100, 110, 8))


def f_band_no_keyline():
    """A card with a red band that holds white words and has no dark edge (the band's words are the editor's)."""
    words = w('R.24.11.fail_band_words')
    return svg(PW + 2, 90, f'<rect x="1" y="1" width="{PW}" height="88" style="fill:{ctx.v("oa.color.surface.newsprint")}"/>'
               + '<rect class="rdn" x="1" y="1" width="153" height="18"/>'
               + f'<text class="fo" x="8" y="13" style="fill:{ctx.v("oa.color.palette.white")}">{_esc(words)}</text>'
               + lines(10, 32, 110, 5, 9, 4, 'tx2'))


def f_wrong_tagline():
    """A dark back cover with a tagline whose last words differ from the locked line (the editor's words), set at
    the back cover's display size, the fault being in the words, never in the type."""
    t = w('R.24.12.fail_tagline', None)
    t = [t] if isinstance(t, str) else t
    t = t if isinstance(t, (list, tuple)) else ['⟦R.24.12.fail_tagline⟧']
    return '<div class="bk"><p class="tg">' + '<br>'.join(_esc(x) for x in t) + '</p></div>'


def f_imposed_reading():
    """A PDF page showing the back cover beside the cover, as a printer's sheet lays them out."""
    return svg(2 * PW + 2, PH + 2, page(1, 1, 'dk') + page(PW + 1, 1) + lines(PW + 14, 20, 110, 2, 12, 8, 'tx2')
               + f'<line class="ln fd" x1="{PW + 1}" y1="0" x2="{PW + 1}" y2="{PH + 2}"/>')


FAILS = {k[2:]: v for k, v in globals().items() if k.startswith('f_')}


def d_spreads():
    """Rule 24.3's drawing, from the running order: the eleven views as the booklet opens, each page's tone, its folio, the
    view's lockmark as a small square where it sits and its one working red as a red bar in its keyline. Live HTML, so the
    folios keep the caption size at every width and the views wrap whole, never splitting a spread. Folios only (figures)."""
    o = {p_['n']: p_ for p_ in order()}
    views = ''
    for a, b in SPREADS:
        pages = ''
        for n in (a, b):
            if n is None:
                pages += '<span class="vp vh"></span>'
                continue
            p_ = o[n]
            tone = {'dark': ' vd', 'prussian': ' vr'}.get(p_['tone'], '')
            marks = ('<i class="vl"></i>' if p_['lockmark'] else '') + ('<i class="vx"></i>' if p_['red'] else '')
            pages += f'<span class="vp{tone}">{marks}<b class="vn">{n}</b></span>'
        views += f'<span class="vw">{pages}</span>'
    return f'<div class="vs">{views}</div>'


VS = ('.vs{display:flex;flex-wrap:wrap;gap:16px 8px}.vw{display:flex}'
      f'.vp{{position:relative;display:block;width:40px;height:52px;margin-bottom:24px;'
      f'background:{ctx.v("oa.color.surface.newsprint")};border:1px solid {ctx.v("oa.color.border.strong.onNewsprint")}}}'
      '.vp+.vp{border-left-width:0}.vh{visibility:hidden}'
      f'.vd{{background:{ctx.v("oa.color.surface.charcoal")};border-color:{ctx.v("oa.color.surface.charcoal")}}}'
      f'.vr{{background:{ctx.v("oa.color.surface.prussian")};border-color:{ctx.v("oa.color.surface.prussian")}}}'
      f'.vl{{position:absolute;top:4px;right:4px;width:6px;height:6px;background:{ctx.v("oa.color.text.primary.onNewsprint")}}}'
      f'.vx{{position:absolute;left:5px;right:5px;top:26px;height:5px;background:{ctx.v("oa.color.palette.pillarRed")};'
      f'outline:1px solid {ctx.v("oa.color.border.strong.onNewsprint")}}}'
      # 15c-GC-3 (chat 15d): a number sits under its page on the Newsprint card, so it takes the card's ground as its
      # own; the check read it against the dark page it is nested in. The picture does not change
      f'.vn{{position:absolute;left:0;right:0;top:56px;text-align:center;{ctx.ty("caption")};font-weight:400;'
      f'font-variant-numeric:tabular-nums;color:{ctx.v("oa.color.text.primary.onNewsprint")};'
      f'background:{ctx.v("oa.color.surface.newsprint")}}}')


# CR-M5 (chat 15b): a Newsprint card under each drawing, as the kit's frames sit on their own pages (s-24-4-correct)
NC = (f'.nc{{background:{ctx.v("oa.color.surface.newsprint")};color:{ctx.v("oa.color.text.primary.onNewsprint")};'
      f'--oa-color-text-primary:{ctx.v("oa.color.text.primary.onNewsprint")};'
      f'--oa-color-text-secondary:{ctx.v("oa.color.text.secondary.onNewsprint")};padding:16px}}'
      f'.fw{{max-width:24rem}}.fh{{{ctx.ty("h4")};margin:0 0 8px}}.ft{{{ctx.ty("body")}}}')
# CD-M7 (chat 15b): the tables under Rule 24.12's plate
TB = (f'.lt{{{ctx.ty("body")};margin-top:16px}}.tb td.f{{font-variant-numeric:tabular-nums;white-space:nowrap}}'
      '.tc{caption-side:top;text-align:left;margin-bottom:8px}')


def t_lengths():
    """CD-M7 and PR-4 (chat 15b): hand-over 5.1's lengths table and its rules for any length, then the seventeen
    templates, each with the pages of Research brief 01 that show it (from the running order) and what it holds. Every
    word is the editor's: R['24.12']['lengths'] {"head": 3 heads, "rows": [[pages, sheets, pages in order]], "rules"}
    and R['24.12']['templates'] {"head": 3 heads, "rows": {template slug: [name, what it holds]}}."""
    L, Tm = w('R.24.12.lengths', None), w('R.24.12.templates', None)
    if not isinstance(L, dict) or not isinstance(Tm, dict) or not isinstance(Tm.get('rows'), dict):
        return '<p>⟦R.24.12.lengths⟧ ⟦R.24.12.templates⟧</p>'
    rows = L.get('rows') or []
    counts = [str(r_[0]).strip() for r_ in rows]
    if not counts or any(not c.isdigit() or int(c) % 4 for c in counts) or '20' not in counts:
        raise SystemExit(f'Rule 24.12: the lengths table\u2019s page counts must be multiples of four and include 20; got {counts}')
    pages = {}
    for p_ in order():
        pages.setdefault(p_['template'], []).append(str(p_['n']))
    named = Tm['rows']
    miss, extra = sorted(set(pages) - set(named)), sorted(set(named) - set(pages))
    if miss or extra:
        raise SystemExit(f'Rule 24.12: the templates table and the running order disagree (missing {miss}, not in the order {extra})')
    head = lambda hs: '<thead><tr>' + ''.join(f'<th scope="col">{_esc(h)}</th>' for h in hs) + '</tr></thead>'
    return ('<table class="tb">' + head(L.get('head') or [])
            + '<tbody>' + ''.join(f'<tr><td class="f">{_esc(a)}</td><td>{_esc(b)}</td><td>{_esc(c)}</td></tr>' for a, b, c in rows)
            + '</tbody></table>' + (f'<p class="lt">{_esc(L["rules"])}</p>' if L.get('rules') else '')
            + '<table class="tb mt24">' + head(Tm.get('head') or [])
            + '<tbody>' + ''.join(f'<tr><td>{_esc(named[k][0])}</td><td class="f">{", ".join(v)}</td><td>{_esc(named[k][1])}</td></tr>'
                                  for k, v in pages.items()) + '</tbody></table>')


# Apply 1 (FE8-18; the design director's Spec 8, the editor's six labels in R['24.1']['labels']): Rule 24.1's drawing is
# the kit's own view, which this chat does not change, so its measures stand over it as six numbered markers and under it
# as a key, the device chapter 18's anatomy plates use. Each marker's place is a share of the kit's 1656 by 1080 px
# drawing, so it holds at every width: 1 on the bleed at the left edge, 2 in the outside margin, 3 in the head margin,
# 4 on the rail, 5 on the columns beside it and 6 on the fold. The recto mirrors the verso and takes none.
MARKS_24_1 = [(.4, 50), (3.1, 25), (25.8, 3.3), (10.3, 50), (31, 50), (50, 50)]     # left and top, in percent
MK = ('.pw{position:relative}.pn,.pk{list-style:none;margin:0;padding:0}'
      '.pn li,.pm{display:flex;align-items:center;justify-content:center;width:20px;height:20px;border-radius:50%;'
      'background:var(--oa-color-text-primary);color:var(--oa-color-surface);font:700 .8125rem/1 var(--oa-font-family-reading)}'
      '.pn li{position:absolute;z-index:1;margin:-10px 0 0 -10px;box-shadow:0 0 0 2px var(--oa-color-surface)}'
      '.pk{margin-top:16px;display:grid;gap:8px 24px;grid-template-columns:repeat(auto-fit,minmax(13rem,1fr))}'
      f'.pk li{{position:relative;min-height:22px;padding-left:30px;{ctx.ty("caption")}}}.pm{{position:absolute;top:1px;left:0}}'
      # the comma a screen reader pauses on between a row's number and its words, hidden from sight and out of the line
      '.pc{position:absolute;width:1px;height:1px;overflow:hidden;clip-path:inset(50%);white-space:nowrap}')


def marked(frame, labels):
    """The kit's frame under its numbered markers, then the key: each row its number, then the editor's label."""
    if len(labels) != len(MARKS_24_1):
        raise SystemExit(f'Rule 24.1’s drawing has {len(MARKS_24_1)} markers and the words module {len(labels)} labels')
    dots = ''.join(f'<li style="left:{x:g}%;top:{y:g}%">{i}</li>' for i, (x, y) in enumerate(MARKS_24_1, 1))
    rows = ''.join(f'<li><span class="pm">{i}</span><span class="pc">, </span>{_esc(t)}</li>' for i, t in enumerate(labels, 1))
    return f'<div class="pw">{frame}<ol class="pn" aria-hidden="true">{dots}</ol></div><ol class="pk" role="list">{rows}</ol>'


# ------------------------------------------------------------------------------------------------ the plates
def reader_words():
    """Apply 2 (B38): the reader's new words as data-oa- attributes for the element around the kit's reader view. The
    kit writes the reader's markup and its first words (report-page.mjs, which this chat does not change); the reader's
    script (c-24-report-reader.js) reads these from the element that carries data-oa-spreads-words and builds the select,
    the step's button, the thumbnails' toolbar and the two extra lines above the view from them."""
    R = dict(WD.READER, **WD.reader_lists())
    keys = [('goto', 'goto'), ('goto-option', 'show_button_words'), ('toolbar', 'toolbar'), ('step', 'step'),
            ('step-page', 'step_page'), ('above-full', 'above_full'), ('above-narrow', 'above_narrow')]
    return ' data-oa-spreads-words' + ''.join(f' data-oa-{a}="{_esc(str(R[k]))}"' for a, k in keys)


def s_opener():
    body = app('A44', ['pacing']) + f'<div class="mt24"{reader_words()}>' + app('A44', [], mode='reader') + '</div>'
    return spec('s-24-opener', css() + f'<div class="w">{body}</div>', None, w('W.opener_alt'),
                notes='Drawn by the application kit: the pacing strip above the report reader (DD15a-3, R15-C3).')


def correct(rid):
    r = RULES[rid]
    parts = []
    if r['views']:
        frame = app('A44', r['views'], r.get('switch'))
        parts.append(marked(frame, w('R.24.1.labels')) if rid == '24.1' else frame)
    if r.get('drawing') == 'spreads':
        parts.append('<div class="nc">' + d_spreads() + '</div>')   # CR-M5: on its own Newsprint card
    if r.get('table') == 'lengths':
        parts.append('<div class="nc mt24">' + t_lengths() + '</div>')   # on Newsprint, so its rules keep their edges
    # the markers' rules in a style block of their own, so the plate's block stays the one it shares with the chapter's
    # other plates (the guide build draws a repeated block once, its weight step 3a)
    html = (css(SC + NC + (VS if r.get('drawing') == 'spreads' else '') + (TB if r.get('table') else ''))
            + (f'<style>{MK}</style>' if rid == '24.1' else '') + '<div class="w">' + ''.join(parts) + '</div>')
    return spec(f's-24-{rid.split(".")[1]}-correct', html, rid, w(f'R.{rid}.correct_alt'),
                notes=f'Drawn by the application kit (A44: {", ".join(r["views"]) or "none"})'
                      + (' and a table of the editor’s words' if r.get('table') else '') + '.')


def failure(rid):
    r = RULES[rid]
    # CR-M5 (chat 15b): every failure drawing on its own Newsprint card, so its dark pages and its words keep their
    # edges on the Charcoal stage
    html = css(SC + NC) + '<div class="w" inert><div class="nc">' + FAILS[r['fail']]() + '</div></div>'
    return spec(f's-24-{rid.split(".")[1]}-failure', html, rid, w(f'R.{rid}.failure_alt'), readable=False,
                exempt=['red', 'contrast'], notes='A drawing of a fault, set as a picture and heard once by its alt.')


def build_chapter():
    """Chapter 24's JSON, its specimens and manifest. Raises nothing: returns what waits, so --check can report it."""
    waiting = []
    for f in [s_opener] + [lambda rid=rid: correct(rid) for rid in RULES] + [lambda rid=rid: failure(rid) for rid in RULES]:
        try:
            f()
        except Waiting as e:
            waiting.append(str(e))
    rules = []
    for rid in RULES:
        sid = 's-24-' + rid.split('.')[1]
        rel, rr = RULES[rid]['related']
        rules.append({
            'id': rid, 'title': w(f'R.{rid}.title'), 'rule': w(f'R.{rid}.rule'), 'tokens': RULES[rid]['tokens'],
            'why': {'text': [w(f'R.{rid}.why')], 'basis': w(f'R.{rid}.basis')},
            'correct': {'specimen': sid + '-correct', 'caption': w(f'R.{rid}.correct_caption')},
            'failure': {'specimen': sid + '-failure', 'caption': w(f'R.{rid}.failure_caption')},
            'specs': [{'label': a, 'value': b} for a, b in w(f'R.{rid}.specs', [])],
            'related': rel, 'related_rules': rr, 'builders': w(f'R.{rid}.builders', []),
        })
    # The reader's own code set (the main session's call, 02:43 UTC): chapter 24's reader runs on c-24-report-reader.js and
    # .css, Engineer R's, beside chapter 18's set (which stays byte for byte). guide_build.py loads a set's script only
    # where a rule shows it, so Rule 24.3 (spreads, as the reader shows them) carries it; its name and caption are the
    # editor's (W['reader_code']).
    code = [CODE_DIR / f'{READER_CODE}.{x}' for x in ('html', 'css', 'js')]
    if all(f.exists() for f in code):
        for rr in rules:
            if rr['id'] == READER_CODE_RULE:
                rr['code'] = {'set': READER_CODE, 'name': w('W.reader_code.name'), 'caption': w('W.reader_code.caption')}
    else:
        waiting.append(f'the reader\u2019s code set {READER_CODE} (.html, .css, .js in work/build/guide/code/) is not written yet (Engineer R)')
    groups = w('W.groups', [])
    ch = {
        'number': CH, 'anchor': 'reports', 'title': w('W.title'), 'part': 'applications',
        'opener': {'specimen': 's-24-opener', 'caption': w('W.opener_caption')},
        'instruction': w('W.instruction'), 'intro': w('W.intro', []),
        'groups': [{'before_rule': b, 'number': i, 'title': t, 'line': l} for i, (b, t, l) in enumerate(groups, 1)],
        'rules': rules, 'extras': [],
        'related_chapters': [{'chapter': c, 'reason': t} for c, t in w('W.related_chapters', [])],
        'sources': w('W.sources', []),
    }
    return ch, waiting


# ================================================================================================ page words
APPS = ('A44', 'A03')


def a44():
    pages = WD.page_words('all')
    d = {'series': WD.SERIES, 'locked': WD.LOCKED, 'pages': pages,
         'reader': dict(WD.READER, **WD.reader_lists()), 'order': order()}
    if hasattr(WD, 'a44_words'):
        full = WD.a44_words()
        d['report'] = full.get('report')
        d['pacing_alt'] = full.get('pacing_alt')
    d['view_alts'] = view_alts(d.get('pacing_alt'))
    # DD15-8 (chat 15b): the editor's break list, printed unchanged; the renderer places a soft hyphen only where it allows
    d['hyphenation'] = dict(getattr(WD, 'HYPHENATION', {}) or {})
    return d


def view_alts(pacing_alt=None):
    """Each rule-plate view's alt, in the editor's words (Engineer R's request, 02:28 UTC): the editor's VIEW_ALTS where
    the module holds one; else, for a rule whose plate shows one view, that rule's correct_alt; for a rule whose plate
    shows two, R[rid]['view_alts'][key]; the pacing strip's pacing_alt. A view with none is left out, so the kit prints
    its stand-in and the plate stays a draft until the editor writes it."""
    own = dict(getattr(WD, 'VIEW_ALTS', {}) or {})
    out = {}
    if pacing_alt:
        out['pacing'] = own.get('pacing', pacing_alt)
    for rid, r in RULES.items():
        rw = getattr(WD, 'R', {}).get(rid, {})
        for key in r['views']:
            alt = own.get(key)
            if alt is None and len(r['views']) == 1:
                alt = rw.get('correct_alt')
            if alt is None:
                alt = (rw.get('view_alts') or {}).get(key)
            if alt is None and re.fullmatch(r'p\d\d', key):
                # a whole page placed as a view (CD-S9: Rule 24.5's cover) reads as that page's own alt
                alt = next((pg.get('alt') for pg in WD.page_words('all') if int(pg.get('number', 0)) == int(key[1:])), None)
            if alt:
                out[key] = alt
    return out


def page_words(aid):
    if aid == 'all':
        return {k: page_words(k)[k] for k in APPS}
    if aid == 'A44':
        return {'A44': a44()}
    if aid == 'A03':
        return {'A03': WD.A03}
    raise SystemExit(f'no application {aid}; use one of {", ".join(APPS)} or all')



def stand_ins(ch, specs):
    """CR-M1 (chat 15b): every stand-in, ⟦key⟧, left anywhere in the generator's output (the chapter, each specimen's
    fragment and its manifest entry), however it got there; the generator writes nothing while one is left."""
    found = []
    for where, text in [('chapter', json.dumps(ch, ensure_ascii=False))] + [
            (sid, sp['html'] + json.dumps(sp.get('meta'), ensure_ascii=False)) for sid, sp in specs.items()]:
        for k in re.findall(r'⟦([^⟧]*)⟧', text):
            found.append(f'{where}: ⟦{k}⟧')
    return sorted(set(found))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--check', action='store_true', help='build in memory and report; write nothing')
    ap.add_argument('--page-words', metavar='ID', help='print one application’s words as JSON (A44, A03, or all)')
    a = ap.parse_args()
    if a.page_words:
        print(json.dumps(page_words(a.page_words), ensure_ascii=False, indent=1))
        return
    o = order()
    ch, waiting = build_chapter()
    stands = sorted(set(STANDS))
    total = sum(len(s['html'].encode()) for s in ctx.specs.values())
    print(f'chapter 24: running order of {len(o)} pages checked; {len(ch["rules"])} rules, {len(ctx.specs)} specimens built '
          f'({total:,} bytes before the kit’s frames), {len(waiting)} waiting, {len(stands)} words not written yet')
    for x in waiting:
        print(f'  waiting: {x}')
    if stands:
        print(f'  words not written yet (the editor’s W and R): {", ".join(stands[:12])}{" and more" if len(stands) > 12 else ""}')
    left = stand_ins(ch, ctx.specs)
    for x in left[:12]:
        print(f'  stand-in in the output: {x}')
    if len(left) > 12:
        print(f'  and {len(left) - 12} more stand-ins')
    if a.check:
        if left:
            raise SystemExit(f'check failed: {len(left)} stand-ins left in the output')
        return
    if waiting or stands or left:
        raise SystemExit('not written: the chapter waits for the kit’s views or the editor’s words, or holds a stand-in')
    B.check_chapter(ch)
    OUT_CH.write_text(json.dumps(ch, indent=2, ensure_ascii=False) + '\n')
    ours = set(ctx.specs)
    for p_ in OUT_SP.glob('s-24-*.html'):
        if p_.stem not in ours:
            p_.unlink()
    for sid, sp in ctx.specs.items():
        (OUT_SP / f'{sid}.html').write_text(sp['html'])
    MANIFEST.write_text(json.dumps(dict(sorted((k, v['meta']) for k, v in ctx.specs.items())), indent=1,
                                   ensure_ascii=False) + '\n')
    print(f'wrote {OUT_CH.relative_to(ROOT)}, {len(ctx.specs)} specimens, {MANIFEST.relative_to(ROOT)}')


if __name__ == '__main__':
    main()
