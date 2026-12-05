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
the renderer glues each Illustrative label to its run's last word (AL15a-11).
"""
import argparse
import importlib.util
import json
import pathlib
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
# files a45-* on). One id a printed piece; the three slides are one deck, so one id with three slides.
APPS = {
    'A45': ('P01',),                  # one-page explainer, two faces (front, back)
    'A46': ('P02',),                  # letterhead
    'A47': ('P03', 'P04', 'P05'),     # slides: cover, content, data (S04), one deck and one .pptx
    'A48': ('P06',),                  # event poster, 24 by 36 in
    'A49': ('P07',),                  # table tent, 11 by 17 in folded
}


def page_words(aid):
    if aid == 'all':
        return {k: page_words(k)[k] for k in APPS}
    if aid not in APPS:
        raise SystemExit(f'no application {aid}; use one of {", ".join(APPS)} or all')
    pieces = APPS[aid]
    if len(pieces) == 1:
        return {aid: dict(piece=pieces[0], **WD.piece_words(pieces[0]))}
    return {aid: {'pieces': list(pieces), 'slides': [dict(piece=p, **WD.piece_words(p)) for p in pieces]}}


def build_chapter():
    """Chapter 25's JSON, its specimens and manifest. Skeleton: not built yet."""
    return None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--check', action='store_true', help='build in memory and report; write nothing')
    ap.add_argument('--page-words', metavar='ID', help='print one application’s words as JSON (A45 to A49, or all)')
    a = ap.parse_args()
    if a.page_words:
        print(json.dumps(page_words(a.page_words), ensure_ascii=False, indent=1))
        return
    if build_chapter() is None:
        print('chapter 25: the chapter is not built yet (skeleton), nothing written')


if __name__ == '__main__':
    main()
