"""Apply 3b (December 30, 2026; Engineer C): writes the results file that chapter 19's results plate prints (Rule 19.8,
specimen s-19-results, through work/build/scripts/phase-2/stage_c_ch19_build.py, whose RESULTS names the file).

Usage (from the project folder):
    python3 -I work/build/scripts/apply/apply3b_ch19_results.py \
        --guide-check   <page stem>-Guide-Check-Results.json   the four-width guide check's results (guide_check.js)
        --closing-checks <Closing-Checks-Results.json>          closing_checks.cjs on the same page
        --build-report  <guide-Build-Report.json>               guide_build.py's report for the same page
        --token-tests   <Token-Test-Results.json>               run_token_tests.py
        --other-log     <Other-Checks-Log.txt>                  the veraPDF lines ("verapdf FILE isCompliant=... failedRules=...")
        --commit 178b175d [--page-name "..."] --out <results.json>
      optional:
        --guide-log FILE          the guide check's log, named in 'runs' and read for nothing
        --verapdf-reports GLOB    veraPDF's XML reports, read for the profile's name and each file's failed rules
        --plants FILE             the results of the chosen plants of the check's self-test (counted for one Not tested row)
        --print-log FILE          apply3b_print_page.cjs's line of facts, then "pages N", then "page printed: ..."
        --print-disclosures FILE  apply3b_print_details.py's result: which disclosures' words the print's text holds
        --print-word-boxes FILE   apply3b_print_word_boxes.py's result: where the print's words sit on the paper
        --about-note TEXT         a sentence for 'about' (the record only; the plate does not print it)
        --rehearse                write even when a file fails or does not bear out a line; --out must be outside the project

What it holds to:
    No figure is typed here. Each comes from one of the files above, from the check's own source (its tags, its two
    heading plates, its reach in px) or from a keys file, and 'runs' in the output names them. A sentence is written only
    when its file bears it out: need() stops the script otherwise (with --rehearse the line is left out and listed under
    'rehearsal'). The script stops when the guide check's "pass" is not true, when the closing checks or the token tests
    did not pass, and when the build report lists a warning.
    No line carries "open": true. “To fix before launch” is a promise the client makes, and no answer of his names one of
    these findings (the main session's ruling, December 30, 2026). The line states the figures and the register holds the rows.
    The sentence forms are Apply 1's (work/handoffs/apply-1/20261210_Apply-1-Ch19-Results.json). The words that say what
    a test does are fixed here and were read against guide_check.js and closing_checks.cjs on December 30, 2026; a change
    to what a test does needs a change here.
    The printed lines pass the generator's two stops before they are written: no studio role, and "Civic Line" in one form.
"""
import argparse
import collections
import datetime
import glob
import html
import json
import pathlib
import re
import sys

sys.dont_write_bytecode = True
ROOT = pathlib.Path(__file__).resolve().parents[4]
CHECK_SRC = ROOT / 'work/build/scripts/phase-2/guide_check.js'
CLOSING_SRC = ROOT / 'work/build/scripts/phase-4/closing_checks.cjs'
PRINT_SRC = ROOT / 'work/build/scripts/apply/apply3b_print_page.cjs'
AXE_PKG = ROOT / 'work/build/node_modules/axe-core/package.json'
FONT_MANIFEST = ROOT / 'work/build/assets/fonts/20261111_Font-Manifest.json'
FORM_KEYS = ROOT / 'work/build/guide/code/c-18-form.keys.json'
SPEC_KEYS = ROOT / 'work/build/guide/specimens'
APPLY1 = 'work/handoffs/apply-1/20261210_Apply-1-Ch19-Results.json'
# the generator's two stops (stage_c_ch19_build.py, s_results), repeated so a line that would stop the build stops here
ROLE_WORDS = re.compile(r'\b(?:engineer|designer|lead|owner|editor|creative director|main session|studio|red team)s?\b', re.I)
CIVIC = re.compile(r'\b(?!Civic Line\b)[Cc]ivic [Ll]ine\b')
WORDS = 'zero one two three four five six seven eight nine'.split()
TOKENS_PAT = r'\((\d[\d,]*) tokens\)'
CELLS_PAT = r'(\d[\d,]*) semantic color cells'


class Need(Exception):
    pass


def need(ok, why):
    if not ok:
        raise Need(why)


def n(x):
    return f'{x:,}'


def w(x, cap=False):
    """House rule H06, as the generator writes it: a number under ten in prose is a word."""
    t = WORDS[x] if 0 <= x < 10 else n(x)
    return t[0].upper() + t[1:] if cap else t


def span(vals):
    vals = list(vals)
    need(vals and all(isinstance(v, (int, float)) for v in vals), f'a count is missing: {vals}')
    return n(min(vals)) if min(vals) == max(vals) else f'{n(min(vals))} to {n(max(vals))}'


def listed(items):
    items = [str(i) for i in items]
    return items[0] if len(items) == 1 else ', '.join(items[:-1]) + ' and ' + items[-1]


def px(widths):
    return listed(widths) + ' px'


def long_date(iso):
    d = datetime.date.fromisoformat(iso[:10])
    return f'{d:%B} {d.day}, {d.year}'


def load(p):
    return json.loads(pathlib.Path(p).read_text(encoding='utf-8'))


def rel(p):
    p = pathlib.Path(p).resolve()
    try:
        return str(p.relative_to(ROOT))
    except ValueError:
        return f'{p} (scratch, outside the project)'


def empty(x):
    return isinstance(x, list) and not x


# --------------------------------------------------------------------------------------------- the print's two files
def read_print_log(p):
    """One JSON line of facts from apply3b_print_page.cjs, a line "pages N", and a line "page printed: ..."."""
    facts = pages = named = None
    for line in pathlib.Path(p).read_text(encoding='utf-8').splitlines():
        if facts is None and line.startswith('{'):
            facts = json.loads(line)
        m = re.match(r'pages\s+(\d+)\b', line)
        if m:
            pages = int(m.group(1))
        if line.startswith('page printed:'):
            named = line[len('page printed:'):].strip()
    need(facts and 'facts' in facts, f'{p} holds no line of facts (the print failed, or has not ended)')
    return facts, pages, named


def squeeze(t):
    return re.sub(r'[\s\u00a0\u00ad\u200b]+', '', t).lower()


# ------------------------------------------------------------------------------------------------------- the writer
def build(a):
    G, C, B, T = load(a.guide_check), load(a.closing_checks), load(a.build_report), load(a.token_tests)
    runs = G['runs']
    widths = [r['width'] for r in runs]
    by = {r['width']: r for r in runs}
    fail_keys = sorted({f['key'] for f in G.get('failures', [])})
    stops = []
    if G.get('pass') is not True:
        stops.append(f'the guide check did not pass: {len(G.get("failures", []))} failure(s), keys {", ".join(fail_keys)}')
    if C.get('pass') is not True:
        stops.append(f'the closing checks did not pass: {len(C.get("failures", []))} failure(s)')
    if T.get('passed') is not True:
        stops.append('the token tests did not pass')
    if B.get('warnings'):
        stops.append(f'the build report lists {len(B["warnings"])} warning(s)')
    # one page behind all three files
    if pathlib.Path(C.get('guide', '')).name != pathlib.Path(B['page']).name or pathlib.Path(G['file']).name != pathlib.Path(B['page']).name:
        stops.append(f'the files name different pages: {G["file"]}, {C.get("guide")}, {B["page"]}')
    if C.get('guide') and pathlib.Path(C['guide']).resolve() != pathlib.Path(B['page']).resolve():
        stops.append(f'the closing checks read {C["guide"]} and the build report is for {B["page"]}')
    if runs[0]['structure']['rules'] != B['rules']:
        stops.append(f'the check counted {runs[0]["structure"]["rules"]} rules and the build report {B["rules"]}')
    if stops and not a.rehearse:
        raise SystemExit('stopped, nothing written:\n  ' + '\n  '.join(stops))

    src = CHECK_SRC.read_text(encoding='utf-8')
    pages = C['pages']
    n_pages = len(pages)
    c_widths = sorted({int(k) for v in pages.values() for k in v if k.isdigit()}, reverse=True)
    all_w = f'all {w(len(widths))} widths'
    day = long_date(G['checked'])
    on = lambda iso: '' if long_date(iso) == day else f', run on {long_date(iso)},'
    no = lambda key: need(key not in fail_keys, f'the guide check lists a failure under {key}')

    def automated():
        tags = re.search(r"const tags = \[([^\]]+)\]", src)
        tags2 = re.search(r"const TAGS = \[([^\]]+)\]", CLOSING_SRC.read_text(encoding='utf-8'))
        need(tags and tags2, 'the tags are not where the two checks kept them')
        tags, tags2 = re.findall(r"'([^']+)'", tags.group(1)), re.findall(r"'([^']+)'", tags2.group(1))
        need(tags == tags2, 'the guide check and the closing checks run different tags')
        need(pathlib.PurePosixPath(G['axe']).as_posix().endswith('node_modules/axe-core/axe.min.js'), f'axe came from {G["axe"]}')
        version = load(AXE_PKG)['version']
        need(all(empty(r['axe']) for r in runs), 'axe found a violation on the guide')
        exempt = sum('contrast' in e['skips'].split() for e in runs[0]['specimens']['exemptions'])
        dark = sorted({int(k) for v in pages.values() for k in v if k.isdigit() and 'dark_axe' in v[k]}, reverse=True)
        need(all(empty(v[str(x)]['axe']) for v in pages.values() for x in c_widths), 'axe found a violation on a working page')
        need(all(empty(v[str(x)]['dark_axe']) for v in pages.values() for x in dark), 'axe found a violation in the dark theme')
        need(c_widths == sorted(widths, reverse=True), 'the closing checks ran at other widths')
        return (f'axe-core {version} with the tags {listed(tags)} found no violation at any of the {w(len(widths))} widths, with its '
                f'color-contrast rule run outside the {n(exempt)} plates marked as contrast failures. On the {w(n_pages)} working pages of '
                f'the website and the atlas it found none at the {w(len(c_widths))} widths, or in the dark theme at {px(dark)}.')

    def contrast():
        need(all(empty(r['text']['lowContrast']) for r in runs), 'text under its contrast')
        need(all(empty(r['text']['under13']) for r in runs), 'text under 13 px')
        rules = [s for s in T['steps'] if s['step'] == 'rules']
        need(rules and rules[0]['result'] == 'pass', 'the token tests have no passing rules step')
        return (f'No text measured under 4.5 to 1, or 3 to 1 for large text, outside the labeled failure plates, and no text under 13 px, '
                f'at {all_w}. The token tests{on(T["run"])} found every role that carries a contrast threshold at or over it on each '
                f'surface it serves.')

    def keyboard():
        ring = [r['width'] for r in runs if r.get('focusStops')]
        need(ring and len({by[x]['focusStops'] for x in ring}) == 1 and all(empty(by[x]['focusProblems']) for x in ring), 'the focus ring walk')
        K = G['keys']
        need(empty(K['problems']), 'a keyboard path failed')
        sets = sorted({x['set'] for x in runs[0]['code']['results']})
        need(len(sets) == K['sets'], 'the code sets do not match the key paths')
        keyed = collections.Counter(s.split('-')[1] for s in sets if s not in K['missing'])
        specs = collections.Counter(f.name.split('-')[1] for f in SPEC_KEYS.glob('s-*.keys.json'))
        need(sum(specs.values()) == K['specimens'] and sum(keyed.values()) + K['specimens'] == K['withKeys'], 'the keys files do not add up')
        parts = []
        for ch, k in sorted(keyed.items()):
            one = [s for s in sets if s.startswith(f'c-{ch}-') and s not in K['missing']]
            parts.append(f'chapter {ch}’s {n(k)} components' if ch == '18' and k > 1 else
                         f'chapter {ch}’s {one[0].split("-", 2)[2].replace("-", " ")}' if k == 1 else f'{w(k)} code sets of chapter {ch}')
        parts.append(f'{w(K["specimens"])} live plates of chapters {listed(sorted(specs))}')
        St = G['start']
        need([s['width'] for s in St] == widths and all(empty(s['problems']) and s['focusStops'] == s['controls'] == s['ringed']
             and s['steps'] == s['opened'] == s['returned'] for s in St) and len({s['steps'] for s in St}) == 1, 'the Where to start walk')
        typed = [t for r in runs for t in r['typed']['shown']]
        need(typed and all(t['label'] == 'Clear the search' and t['w'] == 44 and t['h'] == 44 for t in typed), 'a typed control is not 44 by 44 px')
        no('iconTargets')
        menu = [r['width'] for r in runs if r['stageB']['menu'] != 'not shown at this width']
        need(menu and all(by[x]['stageB']['menu'] == 'opens, holds focus, closes by Escape and Close, returns focus' for x in menu), 'the phone menu')
        walk = sorted({int(k) for v in pages.values() for k in v if k.isdigit() and 'walk' in v[k]}, reverse=True)
        walks = [v[str(x)]['walk'] for v in pages.values() for x in walk]
        need(all(k['unnamed'] == 0 and k['unmarked'] == 0 for k in walks), 'a stop with no name or no mark of focus')
        return (f'The first {n(by[ring[0]]["focusStops"])} Tab stops at {px(ring)} each showed a focus ring. All {n(K["paths"])} keyboard paths '
                f'passed, in {n(K["walks"])} walks and {n(K["steps"])} steps, in both themes at {px(K["widths"])}: {listed(parts)}. On the Where '
                f'to start page every stop showed its ring in order at {all_w}, and each of its {n(St[0]["steps"])} steps opened its place '
                f'and returned to the step. Each Clear the search control that shows only after typing measured 44 by 44 px, and the '
                f'masthead’s phone menu opened, held focus, closed by Escape and by Close, and returned focus, at {px(menu)}. On the '
                f'{w(n_pages)} working pages a keyboard walk at {px(walk)} reached {n(sum(k["stops"] for k in walks))} stops, each with a name '
                f'and a visible mark of focus.')

    def headings():
        S = [r['structure'] for r in runs]
        need(all(len(s['h1']) == 1 and empty(s['skips']) and empty(s['inSpecimen']) for s in S), 'the heading order')
        plates = re.search(r'const HEADING_PLATES = \[([^\]]*)\]', src)
        need(plates, 'the check no longer names its heading plates')
        k = len(re.findall(r"'[^']+'", plates.group(1)))
        counts = [s['headings'] for s in S]
        first = (f'The page held {n(counts[0])} headings, with one h1 and no skipped level, at every width.' if len(set(counts)) == 1 else
                 f'The page held {span(counts)} headings, depending on the width, with one h1 and no skipped level at every width.')
        return first + (' The only headings inside a specimen stood in the one plate that keeps headings of its own.' if k == 1 else
                        f' The only headings inside a specimen stood in the {w(k)} plates that keep headings of their own.' if k else
                        ' No heading stood inside a specimen.')

    def forms():
        K = G['keys']
        need(empty(K['problems']) and 'c-18-form' not in K['missing'], 'the form has no passing key path')
        steps = [st for path in load(FORM_KEYS)['paths'] for st in path['steps']]
        states = [x for st in steps for x in st.get('states', [])]
        wrong = [x for st in steps for x in st.get('states', []) if x.get('attr') == 'aria-invalid' and x.get('is') == 'true']
        need(len(wrong) == 2 and any(x.get('attr') == 'aria-invalid' and x.get('is') == 'false' for st in steps if 'type' in st for x in st.get('states', []))
             and any(x.get('text') == 'Sending' for x in states) and any(st.get('status_has') == 'signed up' for st in steps)
             and any(st.get('key') == 'Enter' and 'email' in st.get('focus', '') for st in steps),
             'the form’s keys file no longer holds the steps this line describes')
        F = [r['find'] for r in runs]
        need(all(empty(f['problems']) for f in F) and len({(f['byNumber']['asked'], f['byNumber']['links']) for f in F}) == 1, 'the search')
        asked, links = F[0]['byNumber']['asked'], F[0]['byNumber']['links']
        need(all(str(links) in f['byNumber']['status'] and f['none'].startswith('No rule number') for f in F), 'the search’s status line')
        return (f'Chapter 18’s form, walked by keyboard in both themes at {px(K["widths"])}, kept the email field from reading as wrong while '
                f'it was typed; sent with two mistakes, it moved focus to the first field to fix and marked both fields invalid; sent right, '
                f'its button read “Sending” and its status line said the reader was signed up. Asked for {asked} at each width, the guide’s own '
                f'search listed {n(links)} rules and said so in its status line. Asked for a word that no rule holds, it said there that '
                f'nothing matched.')

    def text_size():
        need(all(r['overflow']['scrollWidth'] == r['overflow']['clientWidth'] for r in runs), 'the page scrolls sideways')
        no('overflow'); no('textSpacing')
        need(all(v[str(x)]['overflow'] == 0 for v in pages.values() for x in c_widths), 'a working page scrolls sideways')
        zoom = [x for x in widths if x <= 390 or x == 1024]     # guide_check.js: sbSpacing's 'zoom' pass
        spacing = [x for x in widths if x <= 390]               # and its 'spacing' pass
        need(zoom and spacing, 'no width took the 200 percent pass')
        ts = {k: [v['text_size'][k] for v in pages.values()] for k in next(iter(pages.values()))['text_size']}
        need(all(empty(t['outside']) for v in ts.values() for t in v), 'a tracker numeral outside its disc')
        sizes = sorted({int(k.split('-')[1]) for k in ts})
        tw = sorted({int(k.split('-')[0]) for k in ts}, reverse=True)
        said = []
        for x in tw:
            mine = {s: [t['overflow'] for t in ts[f'{x}-{s}'] if t['overflow']] for s in sorted(sizes, reverse=True)}
            if not any(mine.values()):
                said.append(f'At {x} px no working page scrolled sideways at ' + ('either size.' if len(sizes) == 2 else 'any of those sizes.'))
                continue
            parts = []
            for s, over in mine.items():
                k, all_ = len(over), len(ts[f'{x}-{s}'])
                if not parts:
                    who = 'no working page' if not k else f'all {w(all_)} working pages' if k == all_ else 'one working page' if k == 1 else f'{w(k)} working pages'
                    parts.append(f'At {x} px with {s} px text {who} scrolled sideways' + (f', by {span(over)} px' if k else ''))
                else:
                    parts.append(f'at {x} px with {s} px text ' + ('none did' if not k else (f'all {w(all_)} did' if k == all_ else 'one did' if k == 1 else f'{w(k)} did') + f', by {span(over)} px'))
            said.append(', and '.join(parts) + '.')
        numerals = sum(t['numerals'] for t in next(iter(ts.values())))
        return (f'At the default text size no width scrolled sideways outside a scroll frame, and none of the {w(n_pages)} working pages '
                f'scrolled sideways at any of the {w(len(c_widths))} widths. With text at 200 percent at {px(zoom)}, and with WCAG’s text '
                f'spacing at {px(spacing)}, the page did not scroll sideways and no control clipped its words. With the browser’s own text '
                f'size set to {listed(sizes)} px at {px(tw)}, each of the {n(numerals)} tracker numerals on the working pages stayed inside its '
                f'disc. The check records a sideways scroll at those sizes and does not fail it. ' + ' '.join(said))

    def motion():
        M = G['motion']
        need(empty(M['problems']) and len(M['reduced']) == M['players'] and all(x['finalAtOnce'] for x in M['reduced']), 'a moving specimen')
        no('reducedMotion')
        return (f'All {n(M["players"])} moving specimens stayed still on load, came to rest after Play, and with reduced motion on showed '
                f'their final frame at once.')

    def forced():
        need(all(r['stageB']['forcedWordmark'] == 'one color in dark and light' for r in runs), 'the wordmark under forced colors')
        no('forcedGlyphs'); no('forcedWordmark')
        F = {k: [v['forced'][k] for v in pages.values()] for k in next(iter(pages.values()))['forced']}
        flat = [f for v in F.values() for f in v]
        need(all(f['under_3'] == 0 for f in flat), 'a drawing under 3 to 1 in forced colors')
        fw = sorted({int(k.split('-')[0]) for k in F}, reverse=True)
        missed = sum(f['not_measured'] for f in flat)      # closing_checks.cjs: drawings is the measured ones, not_measured stands beside it
        took = n(sum(f['drawings'] for f in flat))
        low = min(f['lowest'] for f in flat if f['lowest'] is not None)
        return (f'With forced colors emulated at each width, {span(r["stageB"]["glyphParts"] for r in runs)} glyph parts kept their contrast, '
                f'and the masthead’s wordmark drew in one color in the dark and the light palette. On the {w(n_pages)} working pages, in a '
                f'light and a dark contrast theme at {px(fw)}, '
                + (f'{took} contrast readings of drawings outside charts each came to 3 to 1 or more against the ground around the drawing, '
                   f'the lowest at {low} to 1.' if not missed else
                   f'each of the {took} contrast readings the check could take of drawings outside charts came to 3 to 1 or more against the '
                   f'ground around the drawing, the lowest at {low} to 1. ' + ('One more reading' if missed == 1 else f'{w(missed, True)} more readings')
                   + ' could not be taken.'))

    def dark():
        L = [r['lightOnDark'] for r in runs]
        need(all(x['changed'] == 0 and x['deviceDark'] for x in L), 'an element changed with the device set to dark')
        R = G['redPrussian']
        reach = re.search(r'const RP_REACH = (\d+);', src)
        need(reach and empty(R['hits']) and R['sends'] == R['forms'], 'red beside Prussian')
        need(R['exempt'] == sum('red' in e['skips'].split() for e in runs[0]['specimens']['exemptions']), 'the red exemptions do not add up')
        els = [x['elements'] for x in L]
        return ('With the device set to dark, ' + (f'all {n(els[0])} elements kept their light colors' if len(set(els)) == 1 else
                f'every element kept its light colors, {span(els)} elements depending on the width') + ', so the guide stays on Newsprint. '
                f'At {R["width"]} px the check read the pixels of each stage that holds both colors or a picture, {n(R["captured"])} of '
                f'{n(R["stages"])} stages, counting both themes of each live component. No Pillar Red pixel sat within {reach.group(1)} px of a '
                f'Prussian one, and none did when the check read again after Send was pressed in {n(R["sends"])} of {n(R["forms"])} forms. It '
                f'left out the {n(R["exempt"])} plates labeled as failures of the red rules.')

    def code():
        Cd = [r['code'] for r in runs]
        need(all(empty(c['bad']) for c in Cd) and len({(c['plates'], c['stages'], c['styled']) for c in Cd}) == 1, 'a code set draws apart from its stage')
        need(all(x.get('same') or x.get('edgesOnly') for c in Cd for x in c['results']), 'a stage differs by more than its edges')
        no('codeMatch')
        return (f'Each of the {n(Cd[0]["plates"])} code sets, pasted into a blank page with tokens.css, drew as its live stage in both themes '
                f'at {all_w}: {span(sum(1 for x in c["results"] if x.get("same")) for c in Cd)} of the {n(Cd[0]["stages"])} stages pixel for '
                f'pixel, the rest differing only at edges, within the measured tolerance, and a comparison of {n(Cd[0]["styled"])} elements’ '
                f'computed styles found no difference.')

    def drawings():
        Fs = [r['fitSwitch'] for r in runs]
        H = G['hiDpi']
        need(all(empty(f['problems']) and f['dpr'] == 1 and f['fitShown'] == f['pairs'] and f['masterShown'] == 0 for f in Fs), 'a fit at 1x')
        need(H and all(empty(h['problems']) and h['masterShown'] == h['pairs'] and h['dpr'] > 1 for h in H), 'a master on a dense screen')
        need(len({(f['pairs'], f.get('pairs48')) for f in Fs + H}) == 1 and Fs[0].get('pairs48') is not None, 'the switches differ by run')
        no('fitSwitch'); no('oneDrawing')
        One = [r['oneDrawing'] for r in runs] + [h['oneDrawing'] for h in H]
        Pr = [(r['width'], r['oneDrawingPrint']) for r in runs if r.get('oneDrawingPrint')]
        need(all(empty(o['problems']) for o in One) and len({o['marks'] for o in One}) == 1, 'a mark shows more or fewer than one drawing')
        need(Pr and all(empty(o['problems']) and all(s['shown'] in ('d', 's') for s in o['shown']) for _, o in Pr), 'a mark under print styles')
        return (f'The page holds {n(Fs[0]["pairs"])} drawings that switch with the screen, {n(Fs[0]["pairs48"])} of them 48 px tall and the '
                f'rest 24 px. Each showed its fit, the drawing set on whole pixels, alone at 1x at {all_w}, and its master alone '
                + listed(f'at {h["dpr"]}x at {h["width"]} px' for h in H) + f'. Each of the {w(One[0]["marks"])} places that hold more than one '
                f'drawing of a mark showed one alone on each of those screens, the drawing its rule names for that screen. With the page’s '
                f'print styles on at {px([x for x, _ in Pr])}, each of those places showed one drawing, and none showed a pixel drawing, '
                f'the kind made for a 1x screen.')

    def after_r():
        A = [r['afterR'] for r in runs]
        need(all(empty(x['problems']) for x in A), 'a fault in the space after r')
        no('afterR')
        read = [(r['width'], r['afterR']) for r in runs if r['afterR'].get('read')]
        need(read, 'no width read the lines for name, copy and find')
        lines = [x for _, x in read][0]['readers']
        same = lambda p, q: squeeze(p) == squeeze(q)
        need(all(same(x['name'], x['text']) and same(x['copy'], x['text']) and x['found'] and all(x['found'].values()) for x in lines), 'a line reads apart from its words')
        need(len({json.dumps(x['exempt'], sort_keys=True) for x in A}) == 1, 'the exempt runs differ by width')
        ex = A[0]['exempt']
        marked = [e for e in ex if e['why'].startswith('data-check-exempt') and e['where'].endswith('-failure')]
        dates = [e for e in ex if e['why'] == 'a date']
        need(len(marked) + len(dates) == len(ex), 'an exempt run with a reason this line does not know')
        why = [f'{w(len(marked))} in ' + ('a failure plate marked to keep its fault' if len(marked) == 1 else 'failure plates marked to keep their fault')] if marked else []
        why += [f'{w(len(dates))} that ' + ('is a date' if len(dates) == 1 else 'are dates')] if dates else []
        spans = [x['spans'] for x in A]
        return ('In the title, section and figure styles the page puts each r that comes before a letter in a span, a piece of code the '
                'reader never sees, so the two letters take the font’s own spacing. The check found '
                + (f'{n(spans[0])} such spans at each of the {w(len(widths))} widths.' if len(set(spans)) == 1 else f'{span(spans)} such spans, depending on the width.')
                + ('' if not ex else (' It exempts one run of text, which stays as written: ' if len(ex) == 1 else f' It exempts {w(len(ex))} runs of text, which stay as written: ')
                   + ', and '.join(why) + '.')
                + f' A reader’s own text spacing still applies to each span. At {px([x for x, _ in read])} the check read the {n(len(lines))} '
                f'lines of the guide’s own words that hold a span. It read each line’s name in the browser’s accessibility tree, the page as '
                f'the browser hands it to a screen reader, then copied the line and searched for each of its words. The words came out '
                f'whole each time.')

    def fonts():
        FL = G['fontsLocal']
        need(G['fonts'] == 'embedded' and FL and all(empty(f['problems']) and f['rules'] == f['dataRules'] and f['blocked'] == 0
             and all(x['loaded'] == x['faces'] for x in f['loads']) for f in FL), 'a font came from outside the file')
        need(len({(f['rules'], len(f['loads'])) for f in FL}) == 1 and len({tuple(r['fonts']) for r in runs}) == 1, 'the fonts differ by width')
        fam = runs[0]['fonts']
        kept = load(FONT_MANIFEST)['subsets_kept']
        need(len(fam) * len(kept) == FL[0]['rules'] == B['fonts']['files'], 'the font rules are not one for each family and set of letters')
        asked = collections.Counter(re.search(r'"([^"]+)"', x['face']).group(1) for x in FL[0]['loads'])
        need(set(asked) == set(fam), 'the check asked for a face of another family')
        faces = [f'{w(k)} weights of {f}' if k > 1 else f'one of {f}' for f, k in asked.items()]
        return (f'The page loads its {w(len(fam))} font families from the file itself, because each of the {w(FL[0]["rules"])} font rules '
                f'in its code, {w(len(kept))} for each family, holds its font as data. With the network shut at {px([f["width"] for f in FL])}, '
                f'each of the {w(len(FL[0]["loads"]))} faces the check asked for loaded: {listed(faces)}. The page made no request for a font.')

    def email():
        E = {int(k): v for k, v in C['email'].items() if k.isdigit()}
        need(E and all(v['words_lost_with_images_off'] == 0 and v['links_on'] == v['links_off'] and v['alts_empty'] == 0
             and v['overflow'] == 0 and empty(v['axe']) for v in E.values()) and len({v['links_on'] for v in E.values()}) == 1, 'the email')
        return (f'The working issue at {px(sorted(E))} lost no words with pictures off, kept all {n(next(iter(E.values()))["links_on"])} of its '
                f'links, held no picture with an empty alt, did not scroll sideways, and axe-core found no violation.')

    def reader():
        R = {int(k): v for k, v in C['reader'].items() if k.isdigit()}
        need(R and all(v['stops'] and all(s['name'] and s['mark'] for s in v['stops']) and v['next']['after'] != v['next']['before']
             and any(s['name'] == 'Next page' for s in v['stops']) for v in R.values()), 'the report reader')
        return (f'By keyboard at {px(sorted(R))} each of the reader’s controls had a name and a visible mark of focus, and Next page turned '
                f'the page and the reader’s line said so.')

    vera = {}

    def pdfs():
        log = pathlib.Path(a.other_log).read_text(encoding='utf-8')
        rows = re.findall(r'^verapdf (\S+) isCompliant="(true|false)"(?: failedRules="(\d+)")?', log, flags=re.M)
        ver = re.search(r'^veraPDF (\d+(?:\.\d+)+)\s*$', log, flags=re.M)
        need(rows and ver, 'the log holds no veraPDF lines or no version')
        profile = when = None
        if a.verapdf_reports:
            files = sorted(glob.glob(a.verapdf_reports))
            need(len(files) == len(rows), f'{len(files)} veraPDF reports for {len(rows)} lines of the log')
            for f in files:
                x = pathlib.Path(f).read_text(encoding='utf-8')
                name = pathlib.PurePosixPath(re.search(r'<name>([^<]+)</name>', x).group(1)).name
                rep = re.search(r'<validationReport [^>]*profileName="([^"]+)"[^>]*isCompliant="(true|false)"', x)
                det = re.search(r'<details passedRules="(\d+)" failedRules="(\d+)"', x)
                row = [r for r in rows if r[0] == name]
                need(row and rep and det and row[0][1] == rep.group(2) and row[0][2] in ('', det.group(2)), f'{name}: the report and the log differ')
                need(re.search(rf'apps" version="{re.escape(ver.group(1))}"', x), f'{name}: the report is from another veraPDF')
                rows = [(r[0], r[1], det.group(2)) if r[0] == name else r for r in rows]
                profile = profile or rep.group(1)
                need(profile == rep.group(1), 'the reports name different profiles')
                when = when or datetime.datetime.fromtimestamp(int(re.search(r'<duration start="(\d+)"', x).group(1)) / 1000, datetime.timezone.utc).date().isoformat()
            need(profile == 'PDF/UA-1 validation profile', f'the profile is {profile}')
        ok = [r for r in rows if r[1] == 'true']
        bad = [r for r in rows if r[1] == 'false']
        need(all(r[2] in ('', '0') for r in ok), 'a compliant file with a failed rule')
        need(all('LinkedIn-Document' in r[0] and r[2] for r in bad) and len(bad) <= 1, 'a file other than the LinkedIn document fails')
        vera.update(version=ver.group(1), files=len(rows), profile=profile, when=when)
        return (f'veraPDF {ver.group(1)}' + (' with the PDF/UA-1 profile' if profile else '') + (on(when)[:-1] if when and on(when) else '')
                + f' found no failed rule in {w(len(ok))} reading PDFs.'
                + (f' The LinkedIn document failed {w(int(bad[0][2]))} rules and waits for its tagging step.' if bad else ''))

    printed = {}

    def print_line():
        facts, count, named = read_print_log(a.print_log)
        f = facts['facts']
        script = PRINT_SRC.read_text(encoding='utf-8')
        pdf_call = re.search(r'\.pdf\(\{([^}]*)\}\)', script)
        need(pdf_call, 'the print script’s call is not where it was')
        paper = re.search(r"format: '(\w+)'", pdf_call.group(1))
        grounds = 'printBackground: true' in pdf_call.group(1)
        asked_margin = 'margin' in pdf_call.group(1)
        need(paper and count, 'the log holds no page count, or the script names no paper')
        # the page the print read: the log's own line names it, and it must be the build report's page
        need(named and a.commit in named and str(pathlib.Path(B['page'])) in named and f'({n(B["bytes"])} bytes)' in named,
             'the print log does not name this build’s page, its commit and its bytes')
        need(not f['masthead_shown'] and not f['rail_shown'], 'the masthead or the rail prints')
        s = (f'One print of the page to PDF from Chromium, on {paper.group(1)} paper' + (' with backgrounds on' if grounds else '')
             + f', made {n(count)} pages. The masthead and the navigation rail did not print. The page has {n(f["details"])} disclosures, the '
             f'parts a reader opens and closes, and {n(f["details_closed"])} stood closed before the print.')
        printed.update(pages=count, named=named)
        D = load(a.print_disclosures) if a.print_disclosures else None
        X = load(a.print_word_boxes) if a.print_word_boxes else None
        if D:
            need(D['page']['bytes'] == B['bytes'] and D['pdf']['bytes'] == facts['bytes'] and D['pdf']['pages'] == count
                 and D['disclosures'] == f['details'], 'the disclosures file is for another page or another print')
            told, there, lost = D['with_words_found_nowhere_else'], D['of_those_in_the_print'], D['of_those_not_in_the_print']
            need(told == there + len(lost) and there * 10 >= told * 9, 'fewer than nine in ten of the disclosures that can be told are in the print’s text')
            s += (f' For {n(told)} of the {n(D["disclosures"])} the words stand nowhere else on the page, so a script looked for those words in '
                  f'the PDF’s text. ' + (f'It holds the words of all {n(told)}, so the print opened the closed ones among them.' if not lost else
                                         f'It holds the words of {n(there)}, so the print opened the closed ones among them.'))
            for name in lost:
                row = [r for r in D['rows'] if r['summary'] == name and r['runs_tried'] and not r['runs_in_print']]
                need(len(row) == 1, f'“{name}” is not one row of the disclosures file')
                panels = row[0].get('panels')
                if panels:
                    whole = [x['page'] for x in panels if x['runs'] and x['runs_in_print'] == x['runs']]
                    need(len(lost) == 1, 'more than one disclosure in panels is missing from the print')
                    s += (f' The last, “{name}”, holds {n(len(panels))} pages of text and shows one at a time. '
                          + (('It opened too: the' if row[0].get('body_follows_summary_in_print') else 'The')
                             + f' print holds the words of page {whole[0]} whole, and of no other page whole.' if len(whole) == 1 else
                             f'The print holds the words of {w(len(whole))} of its pages whole.' if whole else 'The print holds none of its pages whole.'))
                else:
                    s += f' The words of “{name}” are not in the print’s text.'
            if D['cannot_tell']:
                s += (f' The comparison cannot tell for the other {n(D["cannot_tell"])} disclosures, whose words also stand elsewhere on the page.')
            printed.update(disclosures={k: D[k] for k in ('disclosures', 'with_words_found_nowhere_else', 'of_those_in_the_print', 'of_those_not_in_the_print', 'cannot_tell')})
        else:
            s += ' No file here says whether the print opened them.'
        if X:
            need(X['pdf']['bytes'] == facts['bytes'] and X['pages'] == count, 'the word boxes are for another print')
            need(X['paper_pt'] == [{'width': 612.0, 'height': 792.0}] and paper.group(1) == 'Letter', 'the paper is not Letter')
            flush, cut = X['first_word_at_the_left_edge']['pages'], X['word_past_an_edge']['pages']
            at_page = D['page']['at_page_rules'] if D else None
            if at_page == 0 and not asked_margin:
                s += ' The page sets no paper margin, and this print asked for none.'
            if flush or cut:
                s += (f' On {n(flush)} of the {n(X["pages_with_words"])} pages that hold words, the first word starts at the paper’s left edge'
                      if flush else ' No page’s first word starts at the paper’s left edge')
                s += f', and on {n(cut)} pages a word runs past an edge of the paper.' if cut else ', and no word runs past an edge of the paper.'
            printed.update(word_boxes={'pages_with_words': X['pages_with_words'], 'first_word_at_the_left_edge': flush, 'word_past_an_edge': cut,
                                       'at_page_rules': at_page, 'print_asked_for_a_margin': asked_margin})
        return s

    table = [('Automated rules', automated), ('Contrast', contrast), ('Keyboard and focus', keyboard), ('Reading order and headings', headings),
             ('Forms and messages', forms), ('Text at 200 percent and 320 px', text_size), ('Reduced motion', motion), ('Forced colors', forced),
             ('Dark surfaces', dark), ('Code to copy', code), ('Drawings at each screen density', drawings), ('The space after r', after_r),
             ('Fonts', fonts), ('Email', email), ('Report reader', reader), ('Reading PDFs', pdfs)]
    if a.print_log:
        table.append(('Print', print_line))
    tested, skipped = [], [{'stop': s} for s in stops]
    for check, fn in table:
        try:
            r = fn()
        except Need as err:
            if not a.rehearse:
                raise SystemExit(f'stopped, nothing written: “{check}” is not borne out by its file: {err}')
            skipped.append({'check': check, 'not_written': str(err)})
            continue
        except (KeyError, IndexError, TypeError, AttributeError) as err:
            if not a.rehearse:
                raise SystemExit(f'stopped, nothing written: “{check}” could not be read from its file: {type(err).__name__} {err}')
            skipped.append({'check': check, 'not_written': f'its file lacks what the line reads: {type(err).__name__} {err}'})
            continue
        tested.append({'check': check, **(r if isinstance(r, dict) else {'result': r})})
    did_print = any(t['check'] == 'Print' for t in tested)

    # Not tested: Apply 1's rows that are still true, in its order, then this pass's own. Each row is here because a
    # careful reader of the Tested list would be misled without it. A row whose test ran is dropped by its condition.
    plants = load(a.plants) if a.plants else None
    forced_ran = any(t['check'] == 'Forced colors' for t in tested)
    not_tested = [
        ('Every page rendered', 'These runs saved no captures, and no one in them looked at every chapter at all four widths.' if len(widths) == 4 else None),
        ('Report pages', 'No run here looked at each page of the report in its reader.'),
        ('320 px', f'The check’s narrowest width is {min(widths)} px.' if min(widths) > 320 else None),
        ('Long labels', 'No run filled the components with the atlas’s longest titles.'),
        ('Print', None if did_print else 'Not run on this build.'),
        ('Print, read by a person', f'No one read the print’s {n(printed["pages"])} pages through, and no print ran from a browser’s own print '
                                    f'window, in another browser or on another paper size.' if did_print else None),
        ('Downloads', 'No run here pressed each download and opened the file it gives.'),
        ('Diagram and chart equivalents', 'No script in these runs checked each drawing for its table or words and its reading guide.'),
        ('Grayscale', 'Not run on this build.'),
        ('The sprite comparison', 'No run here drew each symbol in the page’s sprite against its master.'),
        ('Words and charts under forced colors on the working pages', 'The closing check measured the drawings outside charts there and nothing else.'
         if forced_ran else 'The closing check ran no forced-colors pass on them.'),
        ('A screen reader on any PDF', 'veraPDF reads a file’s tags, and no one has listened to one.'),
        ('A screen reader on the space after r', 'The check read each line’s name from Chromium’s accessibility tree by script, and no one has '
                                                 'listened to a line that holds a span.' if any(t['check'] == 'The space after r' for t in tested) else None),
        ('Captions against a final cut', 'The video is not yet made.'),
        ('The five device scripts', 'iPhone with VoiceOver and Voice Control, Android with TalkBack, Windows with NVDA and its contrast themes, Mac '
                                    'with VoiceOver, and a browser with larger text: no one has run any of them, and Rule 19.9 runs each before launch.'),
        ('Safari and Firefox', 'Every check ran in Chromium only' + (', the print and the choice of a mark’s drawing for print included.' if did_print else '.')),
        ('Keyboard order and reading order by a person', 'Only scripts walked them on this build.'),
        # the caller gives --plants only when the whole self-test did not run after the check's last change (this pass: the
        # two late mends to its reading tests, then 17 chosen plants); the count, the pass and "as expected" are read from the file
        ('The check’s own self-test', f'The self-test plants faults on purpose to see whether the check catches them. After the last changes to '
                                      f'the check, {n(len(plants["plants"]))} chosen faults were run through it and each came out as expected, and '
                                      f'the whole self-test was not run again.'
         if plants and plants.get('only') and plants.get('pass') is True and all(p.get('ok') for p in plants['plants']) else None),
        ('The page with these lines', 'Every run here read the page as it stood before these lines replaced the ones of December 9.'),
    ]
    not_tested = [{'check': c, 'why': y} for c, y in not_tested if y]

    stages = runs[0]['specimens']['stages']
    plates2 = runs[0]['code']['plates'] * 2
    page_name = a.page_name or (f'The guide’s page, {pathlib.Path(B["page"]).name}, built from a fresh copy of the project’s files as saved in '
                                f'commit {a.commit}')
    build_line = (f'{page_name}, {n(B["bytes"])} bytes: chapters {B["chapters"][0]} to {B["chapters"][-1]} with the '
                  f'front pages, {n(B["rules"])} rules and {n(stages)} specimens, checked in Chromium at {px(widths)}.')
    opens = [t['check'] for t in tested if t.get('open')]
    tsteps = {s['step']: s for s in T['steps']}
    tcount = lambda step, pat: (re.search(pat, tsteps[step]['detail']) or [None, 'an unread count of'])[1]
    tokens_ok = T.get('passed') is True and all(s['result'] == 'pass' for s in T['steps'])
    print_run = 'no print log was given'
    if a.print_log:
        print_run = f'work/build/scripts/apply/apply3b_print_page.cjs, one print to PDF; its facts, its page count and the page it printed are in {rel(a.print_log)}'
        if printed.get('named'):
            print_run += f' (“{printed["named"]}”)'
        if a.print_disclosures and 'disclosures' in printed:
            print_run += (f'; work/build/scripts/apply/apply3b_print_details.py compared the PDF’s own text with the page’s disclosures, in '
                          f'{rel(a.print_disclosures)}: ' + json.dumps(printed['disclosures'], ensure_ascii=False))
        if a.print_word_boxes and 'word_boxes' in printed:
            print_run += (f'; work/build/scripts/apply/apply3b_print_word_boxes.py counted where the PDF’s words sit on the paper, in '
                          f'{rel(a.print_word_boxes)}: ' + json.dumps(printed['word_boxes'], ensure_ascii=False))
    out = {
        'about': (f'The guide’s own accessibility results on the page built from commit {a.commit}, printed by Rule 19.8 through '
                  f'stage_c_ch19_build.py. Written in Apply 3b on {day} by Engineer C’s script, work/build/scripts/apply/apply3b_ch19_results.py, '
                  f'from the files named in \'runs\'. The script types no figure: each is read from one of those files, and the script stops when a '
                  f'file does not bear out a sentence. Each line states what ran and what it found, in the sentence forms of Apply 1’s file '
                  f'({pathlib.Path(APPLY1).name}, which stays as the record with Gate 2’s). A check those files do not hold is in \'not_tested\' '
                  f'with the reason. An item still open carries "open": true, which the page prints as “Open, to fix before launch.” '
                  + (f'Open in these runs: {listed(opens)}.' if opens else 'No line carries it in this file.')
                  + (' ' + a.about_note.strip() if a.about_note else '')
                  + ' Every run read the page as it stood before this file’s lines were printed in it.'),
        'date': day,
        'build': build_line,
        'runs': {
            'guide_check': f'work/build/scripts/phase-2/guide_check.js at {w(len(widths))} widths, checked {G["checked"]}, '
                           + (f'pass with {len(G["failures"])} failures' if G.get('pass') is True else f'FAILED with {len(G["failures"])} failures')
                           + f'; {rel(a.guide_check)}' + (f'; log {rel(a.guide_log)}' if a.guide_log else ''),
            'closing_checks': f'work/build/scripts/phase-4/closing_checks.cjs on the {w(n_pages)} working pages of the website and the atlas, the '
                              f'email’s working issue, the video’s transcript and the report reader, ran {C["ran"]}, '
                              + (f'pass with {len(C["failures"])} failures' if C.get('pass') is True else 'FAILED') + f'; {rel(a.closing_checks)}',
            'build_report': f'{rel(a.build_report)}: {n(B["rules"])} rules, {n(B["specimens_placed"])} specimens placed'
                            + (f' ({n(stages)} stages with each code set’s two live stages)' if B['specimens_placed'] + plates2 == stages else f'; the check counted {n(stages)} stages')
                            + f', {n(B["bytes"])} bytes, ' + ('no warning' if not B.get('warnings') else f'{len(B["warnings"])} warnings') + f', built {B["built"]}',
            'verapdf': (f'veraPDF {vera["version"]} on {w(vera["files"])} reading PDFs; the lines are in {rel(a.other_log)}'
                        + (f'; the profile’s name and each file’s failed rules are read from the XML reports, {rel(pathlib.Path(a.verapdf_reports).parent)}/{pathlib.Path(a.verapdf_reports).name}, run {vera["when"]}' if vera.get('profile') else '')
                        if vera else 'not read'),
            'token_tests': f'{T["command"]}, run {T["run"]}, token set {T["tokenSetVersion"]}, ' + (f'all {w(len(T["steps"]))} steps passed' if tokens_ok else 'NOT all steps passed')
                           + f' ({tcount("build check", TOKENS_PAT)} tokens, {tcount("rules", CELLS_PAT)} semantic color cells measured, '
                           f'{sum(1 for p in T["plants"] if p["caught"])} of {len(T["plants"])} planted breaks caught); {rel(a.token_tests)}',
            'print': print_run,
            'self_test': (f'{rel(a.plants)}: checked {plants["checked"]}, {len(plants["plants"])} chosen plants, ' + ('pass' if plants.get('pass') is True else 'NOT pass')
                          if plants else 'no plants file was given'),
            'sources_in_the_tree': 'The check’s tags, its heading plates and its reach in px are read from guide_check.js and closing_checks.cjs; '
                                   'axe-core’s version from work/build/node_modules/axe-core/package.json; the form’s steps from '
                                   'work/build/guide/code/c-18-form.keys.json; the live plates’ chapters from work/build/guide/specimens/*.keys.json.',
            'not_among_these_runs': 'The sprite check and the font comparison, which the Gate 2 file drew on, are not among these files, so no line here rests on them.',
        },
        'tested': tested,
        'not_tested': not_tested,
    }
    if a.rehearse:
        out['rehearsal'] = {'note': 'A rehearsal of the script on a file that is counted for nothing. No line here is a result.', 'left_out': skipped}
    # the generator's stops, and this project's rule on the em dash
    for x in tested + not_tested + [{'check': 'build', 'build': build_line}]:
        words = ' '.join(str(v) for v in x.values())
        for pat, why in ((ROLE_WORDS, 'names a studio role'), (CIVIC, 'writes the icon set’s name in another form'), (re.compile('[—–]'), 'holds a dash')):
            m = pat.search(words)
            if m:
                raise SystemExit(f'stopped, nothing written: “{x["check"]}” {why}, “{m.group(0)}”')
    return out, skipped


def main():
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    for k in ('guide-check', 'closing-checks', 'build-report', 'token-tests', 'other-log', 'commit', 'out'):
        ap.add_argument('--' + k, required=True)
    for k in ('guide-log', 'verapdf-reports', 'plants', 'print-log', 'print-disclosures', 'print-word-boxes', 'page-name', 'about-note'):
        ap.add_argument('--' + k)
    ap.add_argument('--rehearse', action='store_true')
    a = ap.parse_args()
    out_path = pathlib.Path(a.out).resolve()
    inside = ROOT in out_path.parents
    if a.rehearse and inside:
        raise SystemExit('stopped: a rehearsal writes outside the project, never into the tree')
    if not re.fullmatch(r'[0-9a-f]{7,40}', a.commit):
        raise SystemExit(f'stopped: “{a.commit}” is not a commit’s id')
    out, skipped = build(a)
    out_path.write_text(json.dumps(out, indent=1, ensure_ascii=False) + '\n', encoding='utf-8')
    print(f'wrote {out_path}: {len(out["tested"])} tested lines, {len(out["not_tested"])} not tested, '
          f'{sum(1 for t in out["tested"] if t.get("open"))} open' + (' (REHEARSAL)' if a.rehearse else ''))
    for s in skipped:
        print('  left out:', json.dumps(s, ensure_ascii=False))


if __name__ == '__main__':
    main()
