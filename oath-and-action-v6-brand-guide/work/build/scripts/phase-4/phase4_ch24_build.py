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
           {"n", "slug", "template", "side", "tone", "act", "red", "lockmark"}}}
    A03   {"A03": the kit sample's keys, page 3 on the report's system}
    all   both
"""
import argparse
import importlib.util
import json
import pathlib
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
    return d


def page_words(aid):
    if aid == 'all':
        return {k: page_words(k)[k] for k in APPS}
    if aid == 'A44':
        return {'A44': a44()}
    if aid == 'A03':
        return {'A03': WD.A03}
    raise SystemExit(f'no application {aid}; use one of {", ".join(APPS)} or all')


# ================================================================================================ the chapter
def build_chapter():
    """Chapter 24's JSON, its specimens and manifest (item 4 of the design director's brief). Skeleton: not built yet."""
    return None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--check', action='store_true', help='build in memory and report; write nothing')
    ap.add_argument('--page-words', metavar='ID', help='print one application’s words as JSON (A44, A03, or all)')
    a = ap.parse_args()
    if a.page_words:
        print(json.dumps(page_words(a.page_words), ensure_ascii=False, indent=1))
        return
    o = order()
    ch = build_chapter()
    if ch is None:
        print(f'chapter 24: running order of {len(o)} pages checked; the chapter is not built yet (skeleton), nothing written')
        return


if __name__ == '__main__':
    main()
