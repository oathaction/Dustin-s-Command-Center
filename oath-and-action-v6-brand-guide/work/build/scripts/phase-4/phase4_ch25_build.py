"""Chapter 25, Print and presentation (design director), Phase 4, chat 15, December 5, 2026.

The pieces a reader prints or presents: the one-page explainer (two faces), the letterhead, three slides, the event poster
and the table tent, and the rules that set print color, the sign scale and preflight. Layout and plates follow
work/handoffs/phase-4/20261201_Chapter-24-25-Specs.md (DD15a-4 to DD15a-6, corrected by chat 15 and marked "(chat 15)").
The pieces are drawn by the application kit (A45 on, Engineer P's renderers); a correct plate holds only its words around a
placeholder, <div data-oa-app="A45" ...>, and the guide build sets the kit's frames in its place.

Usage:
    python3 -I work/build/scripts/phase-4/phase4_ch25_build.py                    write the chapter, specimens and manifest
    python3 -I work/build/scripts/phase-4/phase4_ch25_build.py --check            build everything in memory and report
    python3 -I work/build/scripts/phase-4/phase4_ch25_build.py --page-words A45   print one application's words as JSON
                                                                                   (A45 to A49, or "all"); writes nothing

Writes (once the chapter is built; the skeleton writes nothing):
    work/build/guide/chapters/25-print.json          the chapter
    work/build/guide/specimens/s-25-*.html           one fragment per specimen this generator owns
    work/build/guide/specimens/manifest-print.json   this chapter's manifest, written whole

Words. Every word a reader meets lives in the editor's module, work/build/scripts/phase-4/phase4_ch25_words.py (one
writer: the editor), keyed by chat 15a's piece ids P01 to P07. This file maps them to the kit's application ids (APPS
below; Engineer P may ask for another split under "Requests") and prints them; it never types a word into the guide.

--page-words prints {"A45": {"piece": "P01", ...the editor's piece words...}, ...}: runs stay runs ({"text", "label"}), so
the renderer glues each Illustrative label to its run's last word (AL15a-11). Each entry also carries "hyphenation", the
editor's HYPHENATION unchanged (CR-S9, chat 15b), as chapter 24's A44 does.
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
OUT_CH = ROOT / 'work/build/guide/chapters/25-print.json'
OUT_SP = ROOT / 'work/build/guide/specimens'
MANIFEST = OUT_SP / 'manifest-print.json'
CH = '25'


def _load(name, folder):
    spec = importlib.util.spec_from_file_location(name, folder / f'{name}.py')
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod
    spec.loader.exec_module(mod)
    return mod


WD = _load('phase4_ch25_words', HERE)

# The kit's application ids for chat 15a's pieces (the design director's proposal, Contracts; Engineer P names the spec
# files a45-* on). One id a printed piece; the slides are one deck, so one id with its slides in the deck's order.
# Apply 3 (B28, FE8-12): the deck gains the section slide (P08) and the ask slide (P09), so A47 holds five.
APPS = {
    'A45': ('P01',),                  # one-page explainer, two faces (front, back)
    'A46': ('P02',),                  # letterhead
    'A47': ('P03', 'P08', 'P04', 'P05', 'P09'),     # slides: cover, section, content, data (S04), ask; one deck and one .pptx
    'A48': ('P06',),                  # event poster, 24 by 36 in
    'A49': ('P07',),                  # table tent, 11 by 17 in folded
}


def page_words(aid):
    if aid == 'all':
        return {k: page_words(k)[k] for k in APPS}
    if aid not in APPS:
        raise SystemExit(f'no application {aid}; use one of {", ".join(APPS)} or all')
    pieces = APPS[aid]
    # CR-S9 and DD15-8 (chat 15b): the editor's break list, printed unchanged in every application's entry, as A44's
    hy = {'hyphenation': dict(getattr(WD, 'HYPHENATION', {}) or {})}
    if len(pieces) == 1:
        return {aid: dict(piece=pieces[0], **WD.piece_words(pieces[0]), **hy)}
    deck = getattr(WD, 'DECK', None)
    return {aid: dict({'pieces': list(pieces), 'slides': [dict(piece=p, **WD.piece_words(p)) for p in pieces]},
                      **({'deck': deck, **deck} if isinstance(deck, dict) else {}), **hy)}   # DECK whole, and its title and switch at the top (ED15-R5)


# ================================================================================================ helpers (as chapter 24's)
P2 = HERE.parent / 'phase-2'
B = _load('stage_a_systems_build', P2)
C = sys.modules['stage_a_systems_core']
T = C.Tokens(C.TOKENS_JSON, C.TOKENS_CSS)
ctx = B.Ctx(T, {}, 'final')
KIT_PLATES = ROOT / 'work/build/app-kit/plates'
INKS = ROOT / 'work/build/app-kit/color/20261205_Print-Inks.json'
STANDS = []


class Waiting(Exception):
    """A plate whose frames come from the kit, or whose words come from the editor, and are not there yet."""


def w(path, default=None):
    """A word from the editor's module by key path (W.title, R.25.1.rule); a stand-in ⟦key⟧ until it is written."""
    cur = {'W': getattr(WD, 'W', {}), 'R': getattr(WD, 'R', {})}
    keys = path.split('.')
    if keys[0] == 'R':
        keys = ['R', '.'.join(keys[1:3])] + keys[3:]
    for k in keys:
        if isinstance(cur, dict) and k in cur and cur[k] is not None:
            cur = cur[k]
        else:
            STANDS.append(path)
            return default if default is not None else f'⟦{path}⟧'
    return cur


def _esc(x):
    return str(x).replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')


def kit_plate(aid):
    f = KIT_PLATES / f'{aid.lower()}.json'
    if not f.exists():
        raise Waiting(f'the kit has not drawn {aid} yet (work/build/app-kit/plates/{aid.lower()}.json)')
    return json.loads(f.read_text())


def app(aid, keys, switch=None, name=None):
    have = {v['key'] for v in kit_plate(aid).get('views', [])}
    miss = [k for k in keys if k not in have]
    if miss:
        raise Waiting(f'{aid} has no view {", ".join(miss)} yet (the design director’s Contracts, DD15-C4)')
    v = f' data-oa-app-views="{" ".join(keys)}"' if keys else ''
    sw = f' data-oa-app-switch="{switch}"' if switch else ''
    # AL13b-7: where a plate holds two switches, each names its picture ("Show the live area: …")
    nm = f' data-oa-app-name="{_esc(name)}"' if name else ''
    return f'<div data-oa-app="{aid}"{v}{sw}{nm}></div>'


# CD15d-N1 (chat 16, DR-436, DR-441): the kit numbers each overlay's boxes and writes their words into the plate's views
# (`legend`), but this chapter printed none, so a key named nothing a reader could read. Each placed frame with a switch now
# prints its legend under it, by chapter 23's path (`legend()` there): a numbered list, the plate's own words, shown while
# the switch is ticked and hidden with it, since the keys show only then. A frame placed with no switch prints none.
LG_CSS = (f'.lg{{display:none;margin:8px 0 0;padding:0;list-style:none;{ctx.ty("caption")};color:var(--oa-color-text-secondary)}}'
          '.lg li{margin:4px 0 0}.lw:has(input:checked) .lg{display:block}'
          f'.lgn{{display:inline-block;min-width:1.5em;{ctx.ty("label")};color:var(--oa-color-text-primary)}}')


def legend(aid, keys):
    by = {v['key']: v for v in kit_plate(aid).get('views', [])}
    seen = []
    for k in keys:
        for e in by.get(k, {}).get('legend', []):
            if (e['n'], e['words']) not in seen:
                seen.append((e['n'], e['words']))
    return ('<ul class="lg">' + ''.join(f'<li><span class="lgn">{n}</span> {_esc(t)}</li>' for n, t in sorted(seen))
            + '</ul>') if seen else ''


def placed(aid, keys, switch=None):
    """A frame and, where it has a switch, its legend (CD15d-N1)."""
    a = app(aid, keys, switch)
    lg = '' if switch == 'none' else legend(aid, keys)
    return f'<div class="lw">{a}{lg}</div>' if lg else a


# CD15d-S1 (chat 16, DR-436, DR-441): Rule 25.7's two posters stand as two named pieces, as the opener names its pieces:
# the printed poster first, then the photograph form. Each piece holds its own frame and switch (named for its picture),
# its name under the frame, then its legend. Side by side from 35.5em at one scale, the gap the kit's row draws (16 px);
# under it, one to a row at the column's full width, as PHONE_STACK_257 stacked them (chat 15d). The editor's words:
# W['poster_forms'][view] = {'name': the line under the frame, 'switch': the switch's name}
PIECES_CSS = ('.pr2{display:flex;gap:16px;align-items:flex-start}.pr2>.pc2{flex:1 1 0;min-width:0}'
              '@media (max-width:35.49em){.pr2{flex-direction:column}.pr2>.pc2{width:100%}}'
              f'.pn2{{{ctx.ty("caption")};color:var(--oa-color-text-secondary);margin-top:8px}}')


def pieces(aid, keys, switch=None):
    names = w('W.poster_forms', None)
    out = ''
    for k in keys:
        nm = names.get(k) if isinstance(names, dict) else None
        if not isinstance(nm, dict) or not nm.get('name') or not nm.get('switch'):
            STANDS.append(f'W.poster_forms.{k}')
            nm = {'name': f'⟦W.poster_forms.{k}.name⟧', 'switch': f'⟦W.poster_forms.{k}.switch⟧'}
        lg = '' if switch == 'none' else legend(aid, [k])
        out += (f'<div class="pc2 lw">{app(aid, [k], switch, name=nm["switch"])}'
                f'<p class="pn2">{_esc(nm["name"])}</p>{lg}</div>')
    return f'<div class="pr2">{out}</div>'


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


BASE = (f'.w{{{ctx.ty("body")};color:var(--oa-color-text-primary);max-width:100%}}:where(.w) :where(p){{margin:0}}'
        '.w *{box-sizing:border-box}.mt24{margin-top:24px}'
        f'.tb{{border-collapse:collapse;width:100%;{ctx.ty("bodySmall")}}}.tb th{{{ctx.ty("label")};text-align:left;'
        f'padding:8px 12px 8px 0;border-bottom:2px solid {ctx.v("oa.color.border.strong.onNewsprint")}}}'
        f'.tb td{{padding:8px 12px 8px 0;border-bottom:1px solid {ctx.v("oa.color.border.hairline.onNewsprint")};'
        'vertical-align:middle}.tb td.n{text-align:right;font-variant-numeric:tabular-nums}'
        f'.sw{{display:inline-block;width:32px;height:32px;border:1px solid {ctx.v("oa.color.border.strong.onNewsprint")}}}'
        '.sc svg{display:block;width:100%;max-width:40rem;height:auto}.sc.fw svg{max-width:none}'
        '.tb.nw{width:auto}.tb.nw th,.tb.nw td{white-space:nowrap}.keep{white-space:nowrap}'
        # a wide table stacks on phones, each cell named by its head (the shell's table.stack pattern), so nothing
        # runs past the column at 390 and 360 px (the four-width probe, 02:46 UTC)
        '@media (max-width:35.49em){.st,.st tbody,.st tr,.st td{display:block;width:100%}.st thead{display:none}'
        f'.st tr{{border-bottom:1px solid {ctx.v("oa.color.border.strong.onNewsprint")};padding:8px 0}}'
        '.st td{border:0;padding:2px 0}.st td.n{text-align:left}.st td[data-k]::before{content:attr(data-k) ": ";font-weight:700}}')
SC = (f'.pg{{fill:{ctx.v("oa.color.surface.newsprint")};stroke:{ctx.v("oa.color.border.strong.onNewsprint")};stroke-width:1.5}}'
      f'.wh{{fill:{ctx.v("oa.color.palette.white")};stroke:{ctx.v("oa.color.border.strong.onNewsprint")};stroke-width:1.5}}'
      f'.pr{{fill:{ctx.v("oa.color.surface.prussian")}}}.tx{{fill:{ctx.v("oa.color.tint.stoneN70")}}}'
      f'.tx2{{fill:{ctx.v("oa.color.text.primary.onNewsprint")}}}.st{{fill:{ctx.v("oa.color.palette.stone")}}}'
      f'.rd{{fill:{ctx.v("oa.color.palette.pillarRed")}}}.rl{{stroke:{ctx.v("oa.color.palette.pillarRed")};stroke-width:3;fill:none}}'
      f'.bl{{stroke:{ctx.v("oa.color.palette.prussian")};stroke-width:3;fill:none}}'
      f'.fo{{{ctx.ty("label")};fill:{ctx.v("oa.color.text.primary.onNewsprint")}}}'
      f'.fd{{{ctx.ty("figure", fixed="ceil")};letter-spacing:-0.08em;fill:{ctx.v("oa.color.text.primary.onNewsprint")}}}')
WM = 'work/build/assets/identity/wordmark/20261028_Wordmark-Display-Master.svg'


# Rule 25.7's plate on phones (chat 15d, the engineer's measure, the main session's edit): under 35.5em the poster's two
# views stack one to a row at the column's full width, as the opener sets the poster on its own row (CD15c-M2). At 390 px
# each draws 294 px wide (0.128 of true size), at 360 px 264 px (0.115); from 35.5em up the pair stays side by side.
# Attribute selectors, since the page renames specimen classes; div...[data-oa-app] outranks the plate style's nowrap.
# The row holds only its frames (app_plates.py), so >* selects them; naming the frame's attribute here would trip the
# build's C4 check, which reads that text anywhere in a specimen as the kit's frame markup (the engineer, 01:45 UTC).
PHONE_STACK_257 = ('@media (max-width:35.49em){div[data-oa-app="A48"][data-oa-app]{flex-wrap:wrap}'
                   'div[data-oa-app="A48"][data-oa-app]>*{min-width:100%}}')


# Apply 3, the fix turn (the design director's L7 and L8). Rule 25.4's plate sets one sheet to a row at every width, the
# letter first and its second sheet under it, 24 px between, each at the stage's full width up to its true size, so the
# letter draws at the size it had alone. Rule 25.5's plate sets two slides to a row at every width, in the deck's order
# (cover and section, then content and the ask), 16 px between. Each rule's wrapper carries a class of its own (`wrap`), so
# the rule reaches its own rows alone; the rows are named by attribute, as PHONE_STACK_257 named them, and >* selects
# their frames
STACK_254 = ('.st1 div[data-oa-app="A46"][data-oa-app]{flex-wrap:wrap;gap:24px}'
             '.st1 div[data-oa-app="A46"][data-oa-app]>*{min-width:100%}')
PAIRS_255 = ('.st2 div[data-oa-app="A47"][data-oa-app]{flex-wrap:wrap;gap:16px}'
             '.st2 div[data-oa-app="A47"][data-oa-app]>*{min-width:calc(50% - 8px)}')


def css(extra=''):
    return f'<style>{BASE}{extra}</style>'


# 15c-GC-1 (chat 15d, the main session): the plates the four-width check found drawing print at true points declare
# the build's print exemption from the screen sizes, with the reason in notes (guide_build.py allows it for a print piece)
PRINT_SCALE = {'s-25-7-correct', 's-25-6-failure', 's-25-opener', 's-25-7-failure', 's-25-3-correct', 's-25-6-correct', 's-25-1-correct', 's-25-8-correct', 's-25-4-correct', 's-25-5-correct'}
PRINT_SCALE_NOTE = "It draws print at true points (1 pt as 1.333 px), so its type sits off the screen type scale by design (D2-254's print exemption, 15c-GC-1, chat 15d)."
LOCKED = set()


def spec(sid, html, rule, alt, **kw):
    if sid in PRINT_SCALE:
        kw['exempt'] = list(kw.get('exempt') or []) + ['scale']
        kw['notes'] = ((kw.get('notes') or '').rstrip() + ' ' + PRINT_SCALE_NOTE).strip()
    if sid in LOCKED:
        kw['exempt'] = list(kw.get('exempt') or []) + ['locked']
    kw.setdefault('readable', True)
    ctx.spec(sid, prune(html), CH, rule, alt, **kw)
    return sid


def svg(vw, vh, body, cls=''):
    return (f'<div class="sc{" " + cls if cls else ""}"><svg viewBox="0 0 {vw} {vh}" width="{vw}" height="{vh}" aria-hidden="true" focusable="false">'
            f'{body}</svg></div>')


def lines(x, y, w_, n, step=6, h=2.5, cls='tx'):
    d = ''.join(f'M{x} {y + i * step:g}h{(w_ if i < n - 1 else w_ * 0.6):.1f}v{h}H{x}z' for i in range(n))
    return f'<path class="{cls}" d="{d}"/>'


PW, PH = 153, 198


def page(x, y=1, cls='pg', w_=PW, h=PH):
    return f'<rect class="{cls}" x="{x}" y="{y}" width="{w_}" height="{h}"/>'


def wordmark(wpx, flip=False):
    """The wordmark from its display master (the build inlines it), Charcoal with its signature-red ampersand."""
    st = (f'color:{ctx.v("oa.color.text.primary.onNewsprint")};--amp:{ctx.v("oa.color.identity.signature.onNewsprint")}'
          + (';transform:rotate(180deg)' if flip else ''))
    return (f'<span class="mk" data-red="signature"><img data-inline src="{WM}" alt="" width="{wpx}" '
            f'height="{wpx * 108 / 978.31:.1f}" style="{st}"></span>')


SHEET = (f'.sh{{display:flex;gap:16px;flex-wrap:wrap}}.sh>div{{width:12rem;aspect-ratio:612/792;padding:16px;'
         f'border:1px solid {ctx.v("oa.color.border.strong.onNewsprint")};background:{ctx.v("oa.color.palette.white")}}}'
         '.sh>div.ld{aspect-ratio:792/612;width:14rem}.mk{display:inline-block;line-height:0}.mk img{display:block}'
         f'.sh .ln{{{ctx.ty("caption")};margin-top:8px;color:{ctx.v("oa.color.text.primary.onNewsprint")}}}'
         f'.tt{{{ctx.ty("h4")};margin:0 0 12px}}.br{{display:block;height:12px;margin:0 0 8px;background:{ctx.v("oa.color.tint.stoneN55")}}}'
         f'.dc{{container-type:inline-size;padding:16px;background:{ctx.v("oa.color.surface.newsprint")};'
         f'color:{ctx.v("oa.color.text.primary.onNewsprint")}}}'
         '.cd,.cd2{margin:0;white-space:nowrap;font-size:min(48px,6.8cqi);line-height:1.25;font-style:normal}'
         '.cd{font-family:var(--oa-type-title-font-family);font-weight:800;letter-spacing:-0.03em}'
         '.cd2{font-family:var(--oa-type-body-font-family);font-weight:700;letter-spacing:0.03em;margin-top:12px}'
         f'.xr{{display:inline-block;width:12px;height:12px;margin-right:8px;vertical-align:-1px;'
         f'background:{ctx.v("oa.color.palette.pillarRed")};outline:1px solid {ctx.v("oa.color.border.strong.onNewsprint")}}}')


# ================================================================================================ the rule plan
# Nine rules, on the editor's R['25.1'] to R['25.9'] (DD15a-6.2). Views are the kit's (Engineer P's renderers: A45 the
# explainer, A46 the letterhead, A47 the slides, A48 the poster, A49 the tent); the names are this file's proposal
# (Contracts, DD15-C4) and the build waits for each one.
RULES = {
    '25.1': dict(apps=[('A45', ['grid'])], fail='small_foot', related=(['06', '07'], ['06.2', '07.1'])),
    '25.2': dict(apps=[], drawing='swatches', fail='screen_tint', related=(['05'], ['05.1', '05.2'])),
    # CD15d-M1 (chat 15d): with the keys sized for 13 px (15c-GC-2), the back's key could find room only inside the bar
    # chart, where its numeral read as a value; the plate places the faces with no overlay (DD12b-Q3), as 25.8 does. Rule
    # 25.1's grid plate draws the same sheet's 0.5 in line, and Rule 25.3's words never name the overlay
    '25.3': dict(apps=[('A45', ['front', 'back'])], switch='none', fail='wrong_title', related=(['13', '14'], ['13.2', '14.2'])),
    # Apply 3 (B28): Rule 25.4's plate takes the letter's second sheet beside the first (FE8-17), and Rule 25.5's the two
    # new layouts in the deck's order: cover, section, content, ask (FE8-12); the data slide stays on Rule 25.6's
    '25.4': dict(apps=[('A46', ['letter', 'second_sheet'])], fail='address', related=(['03', '08'], ['03.2', '08.2']), css=STACK_254, wrap='st1'),
    '25.5': dict(apps=[('A47', ['cover', 'section', 'content', 'ask'])], fail='red_on_prussian', related=(['05'], ['05.3']), css=PAIRS_255, wrap='st2'),
    '25.6': dict(apps=[('A47', ['data'])], fail='red_blue', related=(['14'], ['14.7'])),
    # DR-424 (chat 15d): the printed form (no photograph) first, then the photograph form a commissioned picture fills
    # CD15d-S1 (chat 16): the two forms as two named pieces (pieces=True), in place of one row stacked by PHONE_STACK_257
    '25.7': dict(apps=[('A48', ['poster', 'photograph'])], drawing='signscale', fail='crowded_date', related=(['06'], ['06.1', '06.4']), pieces=True, css=PIECES_CSS),   # CR-M4
    # 15c-GC-2 (chat 15d): the tent's views share one row, 80.6 and 163.4 px wide at a 360 px window, too narrow for a 13 px
    # key with a place clear of the standing faces' words, so the plate places them with no overlay (DD12b-Q3)
    '25.8': dict(apps=[('A49', ['flat', 'standing'])], switch='none', fail='upside_down', related=(['03'], ['03.2'])),
    '25.9': dict(apps=[], drawing='preflight', fail='type3', related=(['19'], [])),
}
TOKENS = {'25.1': ['oa.type.body', 'oa.type.caption'], '25.2': ['oa.color.palette.newsprint', 'oa.color.palette.charcoal',
          'oa.color.palette.pillarRed', 'oa.color.palette.prussian', 'oa.color.palette.stone',
          'oa.color.palette.verdigris', 'oa.color.palette.white'],
          '25.3': ['oa.color.action.ask.fill.onNewsprint'], '25.4': ['oa.color.palette.white'],
          '25.5': ['oa.color.surface.prussian'], '25.6': ['oa.chart.color.chip.fill.onNewsprint'],
          '25.7': ['oa.type.title'], '25.8': ['oa.color.surface.newsprint'], '25.9': ['oa.color.surface.newsprint']}
BRAND = ['newsprint', 'charcoal', 'pillarRed', 'prussian', 'stone', 'verdigris', 'white']


# ------------------------------------------------------------------------------------------------ drawings
def d_swatches():
    """Rule 25.2's table: the seven brand colors, each swatch by token, its screen value as R, G and B and its CMYK
    read from Engineer P's print inks file (DD15a-5, to be proofed); the words (names, heads) are the editor's."""
    if not INKS.exists():
        raise Waiting('the print inks file (work/build/app-kit/color/20261205_Print-Inks.json) is not written yet')
    inks = json.loads(INKS.read_text())['inks']
    by_tok = {t: v for v in inks.values() for t in v['tokens']}
    names = w('R.25.2.names', None)
    head = w('R.25.2.table_head', None)
    if not isinstance(names, dict) or not isinstance(head, (list, tuple)):
        raise Waiting('Rule 25.2: the editor’s color names and table head (R["25.2"]["names"], ["table_head"]) are not written yet')
    rows = ''
    for k in BRAND:
        tok = f'oa.color.palette.{k}'
        hx = ctx.hx(tok).lstrip('#')
        rgb = ',\u00a0'.join(str(int(hx[i:i + 2], 16)) for i in (0, 2, 4))   # CR-S11: each value whole
        cmyk = by_tok.get(tok, {}).get('cmyk', [0, 0, 0, 0] if k == 'white' else None)
        if cmyk is None:
            raise Waiting(f'the print inks file has no value for {tok}')
        cm = '\u00a0'.join(f'{a}{b}' for a, b in zip('CMYK', cmyk))
        rows += (f'<tr><td><span class="sw" style="background:{ctx.v(tok)}"></span></td><td>{_esc(names.get(k, k))}</td>'
                 f'<td class="n">{rgb}</td><td class="n">{cm}</td></tr>')
    # CR-S11 (chat 15b): no cell wraps, so on a phone the table scrolls in its frame as a whole
    return ('<table class="tb nw">' + '<thead><tr>' + ''.join(f'<th scope="col">{_esc(h)}</th>' for h in head) + '</tr></thead>'
            + f'<tbody>{rows}</tbody></table>')


def _pf_fields(col, c):
    """The figures one preflight cell carries, read from Engineer P's summary (never a hex value or an ink's label: the
    table prints counts, sizes and results, so no literal color reaches the page)."""
    if c is None:
        return None
    if col == 0:
        t = c.get('trim_in') or [0, 0]
        return {'trim': f'{t[0]:g} by {t[1]:g}', 'bleed': f'{c.get("bleed_in", 0):g}', 'pdfx': c.get('pdfx', ''),
                'pages': c.get('pages', ''), 'ok': bool(c.get('trim_and_bleed_boxes_on_every_page'))}
    if col == 1:
        return {'count': c.get('count', 0), 'type3': c.get('type3', 0), 'ok': bool(c.get('all_embedded')) and not c.get('type3')}
    if col == 2:
        return {'count': c.get('count', 0), 'min_ppi': c.get('min_ppi') or '', 'ok': bool(c.get('at_300_ppi_or_more'))}
    if col == 3:
        # PR-7 (chat 15c): the highest total ink is the separations' largest total, overprint simulated (the summary's
        # tac_max, on page tac_max_page), never the largest single vector ink, which read 261 on A45's front where its
        # separations read 276.1. The cell passes only where the press check passes and the figure it prints is at or
        # under the limit, so no cell prints a figure over 280 beside "Passes."
        if c.get('tac_max') is None:
            raise Waiting('the preflight summary has no tac_max for a press file (run preflight_summary.py --write '
                          'after the builds)')
        tac, lim = c['tac_max'], c.get('tac_limit', 280)
        return {'count': c.get('count', len(c.get('inks', []))), 'tac': f'{tac:g}', 'page': c.get('tac_max_page') or '',
                'ok': bool(c.get('passes')) and tac <= lim}
    if col == 4:
        return {'pages': c.get('pages', ''), 'bookmarks': c.get('bookmarks', 0), 'lang': c.get('lang', ''),
                'ok': bool(c.get('tagged')) and bool(c.get('verapdf_ua1'))}
    return None


PF_KEYS = ('size', 'fonts', 'images', 'ink', 'reading')


def _whole(html):
    """CD15c-S2 (chat 15c): a hyphenated term in a preflight cell ("PDF/X-4", "en-US") held whole in a
    no-wrap span with its ASCII hyphen, as the build writes IDs (D2-975: never U+2011, which the page's Inter does not draw).
    The class is the chapter's own `.keep` (BASE), since the build scopes a specimen's classes and `nw` already names the
    chapter's no-wrap tables (it scoped to a width rule, 07:19 UTC). Runs on escaped text, so it never meets a tag."""
    return re.sub(r'(?<![\w/.-])[A-Za-z0-9/.]*[A-Za-z0-9]-[A-Za-z0-9](?:[A-Za-z0-9.-]*[A-Za-z0-9])?', lambda m: f'<span class="keep">{m.group(0)}</span>', html)


def d_preflight():
    """Rule 25.9's table: each piece down the side, each check across, from Engineer P's preflight summary; each cell's
    words are the editor's templates (R['25.9']['cells']), filled with the summary's figures."""
    f = ROOT / 'work/build/app-kit/color/20261205_Preflight-Summary.json'
    if not f.exists():
        raise Waiting('Engineer P\u2019s preflight summary (work/build/app-kit/color/20261205_Preflight-Summary.json) is not written yet')
    d = json.loads(f.read_text())
    head = w('R.25.9.table_head', None)
    cells = w('R.25.9.cells', None)
    pieces = w('R.25.9.pieces', None)
    if not isinstance(head, (list, tuple)) or not isinstance(cells, dict) or not isinstance(pieces, dict):
        raise Waiting('Rule 25.9: the editor\u2019s table head, cell templates and piece names (R["25.9"]["table_head"], '
                      '["cells"], ["pieces"]) are not all written yet (DD15-C3)')
    rows = ''
    for r in d.get('rows', []):
        aid, vals = r[0], r[1:]
        tds = f'<td data-k="{_esc(head[0])}">{_esc(pieces.get(aid, aid))}</td>'
        for col, (key, c) in enumerate(zip(PF_KEYS, vals)):
            fl = _pf_fields(col, c)
            if fl is None:
                txt = cells.get('none', '')
            else:
                txt = cells.get(key, '').format_map(fl) + ' ' + cells.get('pass' if fl['ok'] else 'fail', '')
            tds += f'<td data-k="{_esc(head[col + 1]) if col + 1 < len(head) else ""}">{_whole(_esc(txt.strip()))}</td>'
        rows += f'<tr>{tds}</tr>'
    return ('<table class="tb st">' + '<thead><tr>' + ''.join(f'<th>{_esc(h)}</th>' for h in head) + '</tr></thead>'
            + f'<tbody>{rows}</tbody></table>')


def f_small_foot():
    return svg(PW + 2, PH + 2, page(1) + lines(14, 18, 110, 2, 9, 6, 'tx2') + lines(14, 44, 125, 16, 6) + lines(14, 166, 125, 7, 3.2, 1.2))


def f_screen_tint():
    dots = ''.join(f'<circle class="st" cx="{96 + (i % 9) * 6 + (3 if (i // 9) % 2 else 0)}" cy="{8 + (i // 9) * 6}" r="1.6"/>' for i in range(81))
    return svg(160, 60, '<rect class="st" x="2" y="2" width="56" height="56"/>' + dots)


def f_wrong_title():
    """A bar chart whose title names one bar as the largest while another bar is longer (the title is the editor's)."""
    t = w('R.25.3.fail_title')
    bars = ''.join(f'<span class="br" style="width:{wd}%"></span>' for wd in (45, 85, 32, 26))
    return f'<div class="sh"><div class="ld"><p class="tt">{_esc(t)}</p>{bars}</div></div>'


def f_address():
    """A letterhead whose head prints a street address and an email address under the wordmark (the editor's words)."""
    ls = w('R.25.4.fail_lines', None)
    ls = [ls] if isinstance(ls, str) else ls
    ls = ls if isinstance(ls, (list, tuple)) else ['⟦R.25.4.fail_lines⟧']
    return ('<div class="sh"><div>' + wordmark(130) + ''.join(f'<p class="ln">{_esc(x)}</p>' for x in ls) + '</div></div>')


def f_red_on_prussian():
    return svg(240, 136, '<rect class="pr" x="1" y="1" width="238" height="134"/><rect class="rd" x="176" y="104" width="50" height="18" rx="3"/>')


def f_red_blue():
    labels = w('R.25.6.fail_labels', None)
    a, b = (labels[0], labels[1]) if isinstance(labels, (list, tuple)) and len(labels) == 2 else ('⟦R.25.6.fail_labels⟧', '')
    # CR-M6 and CD-M8 (chat 15b): the lines end at x 150 and each label starts 6 units after its line's end, inside the
    # frame, so "Party A" and "Party B" print whole; the frame runs the plate's width (.fw)
    return svg(240, 136, '<rect class="pg" x="1" y="1" width="238" height="134"/>'
               + '<polyline class="rl" points="14,100 48,90 86,70 122,74 150,50"/><polyline class="bl" points="14,60 48,72 86,80 122,96 150,98"/>'
               + f'<text class="fo" x="156" y="54">{_esc(a)}</text><text class="fo" x="156" y="102">{_esc(b)}</text>', 'fw')


def f_crowded_date():
    """CD-M8 and AX-13 (chat 15b): the poster's date on one line in the display face, Inter Tight 800, at its own -0.03 em
    (the caption's value), where the letters nearly touch; under it the same date in Inter 700 at +0.03 em, the setting
    Rule 25.7 asks, at the same size (the date is the editor's)."""
    d = _esc(w('R.25.7.fail_date'))
    return f'<div class="dc"><p class="cd">{d}</p><p class="cd2">{d}</p></div>'


def f_upside_down():
    """A folded tent seen from its two sides: one face upright, the other upside down."""
    return '<div class="sh"><div class="ld">' + wordmark(150) + '</div><div class="ld">' + wordmark(150, flip=True) + '</div></div>'



def f_type3():
    """A preflight report with one row marked as failed: a font embedded as Type 3 (the row's words are the editor's)."""
    row = w('R.25.9.fail_row')
    bars = ''.join(f'<span class="br" style="width:{wd}%"></span>' for wd in (70, 55, 62))
    return (f'<div class="sh"><div class="ld">{bars}<p class="ln"><span class="xr"></span>{_esc(row)}</p>'
            + ''.join(f'<span class="br" style="width:{wd}%"></span>' for wd in (58, 66)) + '</div></div>')


FAILS = {k[2:]: v for k, v in globals().items() if k.startswith('f_')}
def _poster_label_sizes(src):
    """CD15c-M1 (chat 15c): the Illustrative label sizes the poster sets, read from the renderer's own poster function
    (print-piece.mjs, p06_poster): each chip class it passes to runs() ('pp-chip-s' is the 30 pt chip, whose size is read
    from its rule; 'pp-chip-sNN' is chip_sign(NN), which must be in SIGN_CHIPS), largest first."""
    a = src.find('async function p06_poster(')
    b = src.find('\n}\n', a)
    if a < 0 or b < 0:
        raise SystemExit('Rule 25.7: print-piece.mjs has no p06_poster function to read the poster\u2019s label sizes from')
    body = src[a:b]
    base = re.search(r"\.pp-chip-s\{[^}]*?font-size:(\d+(?:\.\d+)?)pt", src)
    made = re.search(r"const SIGN_CHIPS = \[([\d, ]*)\]", src)
    if not base or not made:
        raise SystemExit('Rule 25.7: print-piece.mjs no longer sets .pp-chip-s or SIGN_CHIPS where this table reads them')
    scaled = {int(x) for x in made.group(1).replace(' ', '').split(',') if x}
    sizes = set()
    for nn in re.findall(r"'pp-chip-s(\d*)'", body):
        if not nn:
            sizes.add(float(base.group(1)))
        elif int(nn) in scaled:
            sizes.add(int(nn))
        else:
            raise SystemExit(f'Rule 25.7: the poster sets pp-chip-s{nn}, which SIGN_CHIPS does not make')
    if not sizes:
        raise SystemExit('Rule 25.7: the poster sets no Illustrative label this table can read')
    return sorted((int(x) if float(x).is_integer() else x for x in sizes), reverse=True)


def d_signscale():
    """CR-M4 (chat 15b): the poster's sign scale as a table under the poster: each style's size and leading in points,
    read from Engineer P's renderer (print-piece.mjs, SIGN), so the table cannot drift from the poster; its cap height
    in inches at Inter's 0.7275 em; and the distance it reads from under ADA 703.5.5's table as a benchmark (5/8 in
    under 6 ft, then 1/8 in more for each foot). Every word is the editor's: R['25.7']['scale_head'] (four heads),
    ['scale_rows'] {style key: name}, ['scale_close'] and ['scale_ft'] (with {ft}).
    CD15c-M1 (chat 15c): then one row for each Illustrative label size the poster sets (64, 48 and 30 pt since AX-12),
    read from the renderer's poster function, never from SIGN.slabel; the label's size alone in the size cell, since a
    label sits on its item's line and has no leading of its own; its name is the editor's R['25.7']['scale_labels']
    {size as a string: name}. A size the poster sets with no name prints a stand-in, so the chapter is not written; a
    name for a size the poster does not set stops the build."""
    src = (ROOT / 'work/build/app-kit/renderers/print-piece.mjs').read_text()
    sign = {k: (int(s), int(l)) for k, s, l in re.findall(r"\b(s[a-z]+): \['(?:it|inter)', \d+, (\d+), (\d+)", src)}
    head, names = w('R.25.7.scale_head', None), w('R.25.7.scale_rows', None)
    close, ft = w('R.25.7.scale_close', None), w('R.25.7.scale_ft', None)
    if not isinstance(head, (list, tuple)) or not isinstance(names, dict):
        return '<p>⟦R.25.7.scale_head⟧ ⟦R.25.7.scale_rows⟧</p>'
    miss = [k for k in names if k not in sign]
    if miss:
        raise SystemExit(f'Rule 25.7: the sign scale names styles the poster renderer does not set: {miss}')

    def dist(size):
        cap = size * 0.7275 / 72
        return cap, (str(close) if cap < 0.625 else str(ft).replace('{ft}', f'{6 + (cap - 0.625) / 0.125:.1f}'))
    # chat 15c: the table stacks on phones as Rule 25.9's does (.st, each cell named by its head): its four columns held the
    # plate at 317 px, past the column at 390 and 360 px (measured on the page of record, 89eb2585)
    k_ = [_esc(h) for h in head] + [''] * 4

    def row(name, size_cell, cap, d):
        return (f'<tr><td data-k="{k_[0]}">{_esc(name)}</td><td class="n" data-k="{k_[1]}">{size_cell}</td>'
                f'<td class="n" data-k="{k_[2]}">{cap:.2f}</td><td data-k="{k_[3]}">{_esc(d)}</td></tr>')
    rows = ''
    for k, name in names.items():
        size, lead = sign[k]
        rows += row(name, f'{size}/{lead}', *dist(size))
    labels = w('R.25.7.scale_labels', None)
    labels = labels if isinstance(labels, dict) else {}
    sizes = _poster_label_sizes(src)
    extra = [k for k in labels if str(k) not in {str(x) for x in sizes}]
    if extra:
        raise SystemExit(f'Rule 25.7: scale_labels names label sizes the poster does not set: {extra} (it sets {sizes})')
    for size in sizes:
        name = labels.get(str(size))
        if not name:
            STANDS.append(f'R.25.7.scale_labels.{size}')
            name = f'⟦R.25.7.scale_labels.{size}⟧'
        rows += row(name, f'{size:g}', *dist(size))
    return ('<div class="mt24"><table class="tb st">' + '<thead><tr>' + ''.join(f'<th scope="col">{_esc(h)}</th>' for h in head)
            + '</tr></thead>' + f'<tbody>{rows}</tbody></table></div>')


DRAWINGS = {'swatches': d_swatches, 'preflight': d_preflight, 'signscale': d_signscale}


def correct(rid):
    r = RULES[rid]
    # CD15d-N1 and S1 (chat 16): each frame with a switch prints its legend; Rule 25.7 places named pieces
    parts = [(pieces if r.get('pieces') else placed)(a, keys, r.get('switch')) for a, keys in r['apps']]
    if r.get('drawing'):
        parts.append(DRAWINGS[r['drawing']]())
    html = css(SC + LG_CSS + r.get('css', '')) + f'<div class="w{" " + r["wrap"] if r.get("wrap") else ""}">' + ''.join(parts) + '</div>'
    return spec(f's-25-{rid.split(".")[1]}-correct', html, rid, w(f'R.{rid}.correct_alt'),
                notes='Drawn by the application kit.' if r['apps'] else 'A table this generator writes from the files it names.')


def failure(rid):
    r = RULES[rid]
    if not r['fail']:
        raise Waiting(f'Rule {rid}: no failure drawing is planned until the editor writes its failure caption')
    html = css(SC + SHEET) + '<div class="w" inert>' + FAILS[r['fail']]() + '</div>'
    return spec(f's-25-{rid.split(".")[1]}-failure', html, rid, w(f'R.{rid}.failure_alt'), readable=False,
                exempt=['red', 'contrast'], notes='A drawing of a fault, set as a picture and heard once by its alt.')


# CD-S10 (chat 15b, the main session's ruling: all five, 33,432 bytes of views): chapter 25's family on one stage at one
# physical scale, each piece named with its size (the editor's W['opener_pieces'], keyed by application). Widths in
# inches: the kit draws print at 96 px an inch (A45, A46, A48 and A49's views); the slides are drawn 1,920 px wide for a
# 13.333 in deck (the .pptx), so the slide takes 13.333 in. Row one holds the explainer, the letterhead and the slide,
# row two the poster and the tent, which together set the scale (--k: px of stage for each kit px at 96 an inch).
# If the strict build's projection leaves under 50,000 bytes under 16 MB, OPENER_FOUR drops the explainer's front.
OPENER = [('A45', 'front', None), ('A46', 'letter', None), ('A47', 'cover', 13.333), ('A48', 'poster', None),
          ('A49', 'standing', None)]
OPENER_FOUR = False
# CD15c-M2 (chat 15c): under 35.5em the pieces keep one scale with the poster, the widest, across the column
# (k = 100cqi / 2304), so the two Letter pieces stand side by side at about 0.35 of the column, the slide, poster and tent
# each on a row of their own, and each name wraps inside its own piece's width; the wide formula is chat 15b's (CD-S10)
FAM = ('.fam{container-type:inline-size;display:flex;flex-wrap:wrap;align-items:flex-end;gap:24px 24px}'
       '.fam>.pc{--k:calc((100cqi - 32px) / 4448);width:calc(var(--k) * var(--w))}'
       '@media (max-width:35.49em){.fam>.pc{--k:calc(100cqi / 2304)}}'
       f'.fam .pn{{{ctx.ty("caption")};color:var(--oa-color-text-secondary);margin-top:8px}}')


def s_opener():
    names = w('W.opener_pieces', None)
    cells = ''
    for aid, key, inch in OPENER:
        if OPENER_FOUR and aid == 'A45':
            continue
        v = {x['key']: x for x in kit_plate(aid).get('views', [])}.get(key)
        if v is None:
            raise Waiting(f'{aid} has no view {key} yet')
        wpx = round(inch * 96) if inch else int(v['w'])
        name = names.get(aid, f'⟦W.opener_pieces.{aid}⟧') if isinstance(names, dict) else f'⟦W.opener_pieces.{aid}⟧'
        # CD15c-M2: no live-area switch on the opener's small frames (DD12b-Q3's "none": a frame too small for its overlay,
        # whose overlay is in the exports and on each rule's own plate); its words broke one to a line at 390 px
        cells += (f'<div class="pc" style="--w:{wpx}">{app(aid, [key], switch="none")}'
                  f'<p class="pn">{_esc(name)}</p></div>')
    return spec('s-25-opener', css(FAM) + f'<div class="w"><div class="fam">{cells}</div></div>', None, w('W.opener_alt'),
                notes='Drawn by the application kit: the five pieces at one physical scale, each named with its size.')


def build_chapter():
    waiting = []
    for f in [s_opener] + [lambda rid=rid: correct(rid) for rid in RULES] + [lambda rid=rid: failure(rid) for rid in RULES]:
        try:
            f()
        except Waiting as e:
            waiting.append(str(e))
    rules = []
    for rid in RULES:
        sid = 's-25-' + rid.split('.')[1]
        rel, rr = RULES[rid]['related']
        rules.append({
            'id': rid, 'title': w(f'R.{rid}.title'), 'rule': w(f'R.{rid}.rule'), 'tokens': TOKENS[rid],
            'why': {'text': [w(f'R.{rid}.why')], 'basis': w(f'R.{rid}.basis')},
            'correct': {'specimen': sid + '-correct', 'caption': w(f'R.{rid}.correct_caption')},
            'failure': {'specimen': sid + '-failure', 'caption': w(f'R.{rid}.failure_caption')},
            'specs': [{'label': a, 'value': b} for a, b in w(f'R.{rid}.specs', [])],
            'related': rel, 'related_rules': rr, 'builders': w(f'R.{rid}.builders', []),
        })
    ch = {
        'number': CH, 'anchor': 'print', 'title': w('W.title'), 'part': 'applications',
        'opener': {'specimen': 's-25-opener', 'caption': w('W.opener_caption')},
        'instruction': w('W.instruction'), 'intro': w('W.intro', []),
        'groups': [{'before_rule': b, 'number': i, 'title': t, 'line': l} for i, (b, t, l) in enumerate(w('W.groups', []), 1)],
        'rules': rules, 'extras': [],
        'related_chapters': [{'chapter': c, 'reason': t} for c, t in w('W.related_chapters', [])],
        'sources': w('W.sources', []),
    }
    return ch, waiting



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
    ap.add_argument('--page-words', metavar='ID', help='print one application’s words as JSON (A45 to A49, or all)')
    a = ap.parse_args()
    if a.page_words:
        print(json.dumps(page_words(a.page_words), ensure_ascii=False, indent=1))
        return
    ch, waiting = build_chapter()
    stands = sorted(set(STANDS))
    total = sum(len(s_['html'].encode()) for s_ in ctx.specs.values())
    print(f'chapter 25: {len(ch["rules"])} rules, {len(ctx.specs)} specimens built ({total:,} bytes before the kit’s frames), '
          f'{len(waiting)} waiting, {len(stands)} words not written yet')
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
    for p_ in OUT_SP.glob('s-25-*.html'):
        if p_.stem not in ours:
            p_.unlink()
    for sid, sp in ctx.specs.items():
        (OUT_SP / f'{sid}.html').write_text(sp['html'])
    MANIFEST.write_text(json.dumps(dict(sorted((k, v['meta']) for k, v in ctx.specs.items())), indent=1,
                                   ensure_ascii=False) + '\n')
    print(f'wrote {OUT_CH.relative_to(ROOT)}, {len(ctx.specs)} specimens, {MANIFEST.relative_to(ROOT)}')


if __name__ == '__main__':
    main()
