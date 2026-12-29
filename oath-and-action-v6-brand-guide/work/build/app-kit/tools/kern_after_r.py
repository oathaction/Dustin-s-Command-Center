#!/usr/bin/env python3
"""The kerning table for B26's spans, read from the font file (Apply 3b, Engineer P; DR-466, DR-505, D5-757; Spec 17b).

In the title, section and figure styles each r that a letter follows stands alone in a span with no tracking after it
(lib.mjs, pair_r; guide_build.py's pass on the guide's own lines). A span is its own shaping run, so the font's kerning is
lost at both of its edges, and the build writes it back as letter-spacing: the kerning of r and the letter after it on
the r's span, and the kerning of the character before r on that character's own span (T, V and W tuck under the arm of
the r). This tool reads those values from the font's own GPOS table, so the kit and the guide take them from one file,
work/build/app-kit/kern-after-r.json, and never from a measurement.

It reads the manifest's Inter Tight face that holds the Basic Latin letters (the face is a static 800, the weight the
three styles set). A pair is kerned only where one face draws both characters: the browser shapes each face's run apart
(unicode-range), so r and a letter of the Latin Extended face meet with no kerning, and the table holds none for them.

  python3 -I work/build/app-kit/tools/kern_after_r.py --write    writes kern-after-r.json
  python3 -I work/build/app-kit/tools/kern_after_r.py --check    exit 1 where the font file's values, or the file itself,
                                                                 are no longer the table's (the kit's check; lib.mjs also
                                                                 refuses a table whose font file's SHA-256 has changed)
  python3 -I work/build/app-kit/tools/kern_after_r.py --self-test  the reader on three known pairs and one planted change

WOFF2 is Brotli inside; Python's brotli is not installed (DR-344), so the stream goes to Node's zlib, as print_fonts.py does.
"""
import hashlib
import json
import os
import sys
import unicodedata

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..', '..', '..'))
MANIFEST = os.path.join(ROOT, 'work/build/assets/fonts/20261111_Font-Manifest.json')
TABLE = os.path.join(ROOT, 'work/build/app-kit/kern-after-r.json')
FAMILY, WEIGHT = 'Inter Tight', 800
STYLES = ['title', 'section', 'figure']
PLACES = 4   # em, as the spans write it; one unit of this face is 1/2048 em


def sha(p):
    with open(p, 'rb') as f:
        return hashlib.sha256(f.read()).hexdigest()


def in_range(cp, ur):
    for part in ur.split(','):
        part = part.strip().upper().replace('U+', '')
        if not part:
            continue
        a, _, b = part.partition('-')
        if int(a, 16) <= cp <= int(b or a, 16):
            return True
    return False


def face():
    """The manifest's Inter Tight file whose unicode-range holds r, with its range."""
    man = json.load(open(MANIFEST, encoding='utf8'))
    for f in man['files']:
        if f.get('family') == FAMILY and WEIGHT in (f.get('weights') or []) and in_range(ord('r'), f.get('unicode_range', '')):
            return os.path.join(os.path.dirname(MANIFEST), f['file']), f['file'], f['unicode_range']
    raise SystemExit(f'the font manifest holds no {FAMILY} {WEIGHT} face for the letter r')


def kerner(path):
    """(kern(first glyph, second glyph) in font units, units per em, {character: glyph}) from the face's GPOS kern feature,
    as a shaper applies it: each lookup of the feature in turn; in a lookup, the first subtable that covers the first
    glyph and holds the pair (a class subtable that covers the first glyph holds every pair)."""
    sys.path.insert(0, HERE)
    import print_fonts
    print_fonts._brotli_shim()
    from fontTools.ttLib import TTFont
    font = TTFont(path)
    upm = font['head'].unitsPerEm
    cmap = font.getBestCmap()
    gpos = font['GPOS'].table
    want = set()
    for rec in gpos.FeatureList.FeatureRecord:
        if rec.FeatureTag == 'kern':
            want.update(rec.Feature.LookupListIndex)
    subs = []
    for i in sorted(want):
        lk = gpos.LookupList.Lookup[i]
        row = []
        for st in lk.SubTable:
            if lk.LookupType == 9:
                st = st.ExtSubTable
            if type(st).__name__ != 'PairPos':
                continue
            row.append(st)
        subs.append(row)

    def adv(v):
        return (getattr(v, 'XAdvance', 0) or 0) if v is not None else 0

    def kern(g1, g2):
        total = 0
        for row in subs:
            for st in row:
                cov = st.Coverage.glyphs
                if g1 not in cov:
                    continue
                if st.Format == 1:
                    ps = st.PairSet[cov.index(g1)]
                    hit = next((r for r in ps.PairValueRecord if r.SecondGlyph == g2), None)
                    if hit is None:
                        continue
                    total += adv(hit.Value1)
                    break
                c1 = st.ClassDef1.classDefs.get(g1, 0)
                c2 = st.ClassDef2.classDefs.get(g2, 0)
                total += adv(st.Class1Record[c1].Class2Record[c2].Value1)
                break
        return total
    return kern, upm, cmap


def build():
    path, rel, ur = face()
    kern, upm, cmap = kerner(path)
    chars = sorted(chr(cp) for cp in cmap if in_range(cp, ur) and cp >= 0x20)   # the space and the no-break space among them
    letters = [c for c in chars if unicodedata.category(c).startswith('L')]
    em = lambda u: round(u / upm, PLACES)
    g = lambda c: cmap[ord(c)]
    after = {c: em(kern(g('r'), g(c))) for c in letters if kern(g('r'), g(c))}
    before = {c: em(kern(g(c), g('r'))) for c in chars if c != 'r' and kern(g(c), g('r'))}
    # a character that kerns before r is wrapped with r, so its own kerning to the character before it is lost at the span's
    # edge: the characters that kern before each one, so the build can leave such a word as it is
    held = {b: {c: em(kern(g(c), g(b))) for c in chars if kern(g(c), g(b))} for b in before}
    return {
        'about': 'B26 (Spec 17b): the font\'s own kerning, in em, for the spans the build sets in the title, section and figure '
                 'styles. after_r: r, then the letter named (a letter not listed is 0). before_r: the character named, then r. '
                 'before_that: for each character of before_r, the characters that kern before it. Written by '
                 'work/build/app-kit/tools/kern_after_r.py --write from the font file; never typed by hand.',
        'font': {'family': FAMILY, 'weight': WEIGHT, 'file': 'work/build/assets/fonts/' + rel, 'sha256': sha(path),
                 'units_per_em': upm, 'unicode_range': ur},
        'styles': STYLES,
        'weights': {str(WEIGHT): {'after_r': after, 'before_r': before, 'before_that': held}},
    }


def check():
    if not os.path.exists(TABLE):
        print('kern-after-r.json is not written: run kern_after_r.py --write')
        return 1
    have, now = json.load(open(TABLE, encoding='utf8')), build()
    if have == now:
        w = now['weights'][str(WEIGHT)]
        print(f"kern-after-r.json: the font's values are the table's ({len(w['after_r'])} pairs after r, {len(w['before_r'])} before r)")
        return 0
    for k in ('font', 'styles', 'weights'):
        if have.get(k) != now.get(k):
            print(f'kern-after-r.json: {k} differs from the font file')
    hw, nw = have.get('weights', {}).get(str(WEIGHT), {}), now['weights'][str(WEIGHT)]
    for part in ('after_r', 'before_r'):
        a, b = hw.get(part, {}), nw[part]
        for c in sorted(set(a) | set(b)):
            if a.get(c) != b.get(c):
                print(f'  {part} {c!r}: the table {a.get(c, 0)}, the font {b.get(c, 0)}')
    print('The spans the kit and the guide draw are set from the table: write it again (--write), build every order and prove the exports again.')
    return 1


def self_test():
    t = build()['weights'][str(WEIGHT)]
    bad = []
    # four values of this face's GPOS table, each proved in Chromium 159 on the kit's own page (Engineer P's notes, stage 3,
    # proof 1: the gap after a wrapped r against the same two letters at letter-spacing 0): r then e is -58 units of 2048,
    # r then v +34, T then r -116, and V then r has no pair
    for part, c, want in (('after_r', 'e', -0.0283), ('after_r', 'v', 0.0166), ('before_r', 'T', -0.0566), ('before_r', 'V', 0), ('after_r', 'n', 0)):
        got = t[part].get(c, 0)
        if abs(got - want) > 0.00005:
            bad.append(f'{part} {c}: {got}, the face holds {want}')
    # a plant: a table with one value changed must fail the check
    if os.path.exists(TABLE):
        have = json.load(open(TABLE, encoding='utf8'))
        planted = json.loads(json.dumps(have))
        planted['weights'][str(WEIGHT)]['after_r']['e'] = -0.05
        if planted == build():
            bad.append('a planted value was not caught')
    print('self-test: ' + ('PASS' if not bad else 'FAIL: ' + '; '.join(bad)))
    return 1 if bad else 0


if __name__ == '__main__':
    a = sys.argv[1:]
    if a == ['--write']:
        t = build()
        with open(TABLE, 'w', encoding='utf8') as f:
            f.write(json.dumps(t, ensure_ascii=False, indent=1, sort_keys=False) + '\n')
        w = t['weights'][str(WEIGHT)]
        print(f"wrote {os.path.relpath(TABLE, ROOT)}: {len(w['after_r'])} pairs after r, {len(w['before_r'])} before r")
        sys.exit(0)
    if a == ['--check']:
        sys.exit(check())
    if a == ['--self-test']:
        sys.exit(self_test())
    print(__doc__.split('\n\n')[2], file=sys.stderr)
    sys.exit(2)
