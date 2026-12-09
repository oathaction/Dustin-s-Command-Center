"""B1 (DR-427): Inter's four arrows in the guide's two Latin font files.

Usage, from the project folder (run with python3 -I, since it reads downloaded font files):
  python3 -I work/build/scripts/phase-4/fonts_arrows.py --inter SRC.ttf --inter-tight SRC.ttf [--out DIR | --write]

--inter        Google Fonts' full Inter, ofl/inter/Inter[opsz,wght].ttf, the same build the guide serves (4.001, git-66647c0bb)
--inter-tight  Google Fonts' full Inter Tight, ofl/intertight/InterTight[wght].ttf (3.004, the served file's version)
--out DIR      write the two new WOFF2 files there and change nothing in the repository
--write        replace the two files in work/build/assets/fonts/ and bring their manifest entries up to date
(neither: prove only)

The guide's Latin files map U+2191 and U+2193 and leave U+2190 and U+2192 unmapped, so the pillar line's arrow drew in a
reader's system face. Both files already hold Inter's own arrowleft and arrowright, which Google's subset keeps for the
"->" and "<-" ligatures. The script maps U+2190 and U+2192 to those glyphs in every cmap subtable and changes nothing
else. Before it writes, it proves the two glyphs are the family's own arrows: in Inter, each equals the full source's
mapped glyph (outline, advance, variations and advance deltas) at opsz 14, the served file's instance; in Inter Tight,
each equals the source instanced at weight 800 within the rounding every glyph of the served file shows against that
instance (about 0.6 units of 2,048), with the same advance. After, it proves every other table byte for byte and every
glyph unchanged. It exits 1 on any difference.
"""
import argparse
import copy
import hashlib
import json
import sys
from pathlib import Path

from fontTools.ttLib import TTFont
from fontTools.varLib import instancer

ROOT = Path(__file__).resolve().parents[4]
FONTS = ROOT / 'work/build/assets/fonts'
MANIFEST = FONTS / '20261111_Font-Manifest.json'
TARGETS = {
    'inter': FONTS / 'inter/20261111_Inter-Latin.woff2',
    'inter-tight': FONTS / 'inter-tight/20261111_Inter-Tight-Latin.woff2',
}
SOURCES = {
    'inter': 'https://raw.githubusercontent.com/google/fonts/main/ofl/inter/Inter%5Bopsz%2Cwght%5D.ttf',
    'inter-tight': 'https://raw.githubusercontent.com/google/fonts/main/ofl/intertight/InterTight%5Bwght%5D.ttf',
}
NEW = {0x2190: 'arrowleft', 0x2192: 'arrowright'}
KNOWN = {0x2191: 'arrowup', 0x2193: 'arrowdown'}
TOLERANCE = 1.0          # font units: Inter Tight's served static instance against fontTools' instance of its source
FAULTS = []


def fault(msg):
    FAULTS.append(msg)
    print('FAULT', msg)


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def points(font, name):
    g = copy.deepcopy(font['glyf'][name])
    g.expand(font['glyf'])
    if g.isComposite():
        return ('c', [(c.glyphName, getattr(c, 'x', 0), getattr(c, 'y', 0)) for c in g.components])
    if g.numberOfContours == 0:
        return ('e', [])
    return ('s', list(g.coordinates), list(g.endPtsOfContours))


def gvar_sig(font, name):
    if 'gvar' not in font:
        return None
    return sorted((tuple(sorted(v.axes.items())), tuple(tuple(c) if c is not None else None for c in v.coordinates))
                  for v in font['gvar'].variations.get(name, []))


def hvar_deltas(font, name):
    if 'HVAR' not in font:
        return None
    h = font['HVAR'].table
    vs = h.VarStore
    idx = h.AdvWidthMap.mapping[name] if h.AdvWidthMap else font.getGlyphID(name)
    vd = vs.VarData[idx >> 16]
    row = vd.Item[idx & 0xFFFF]
    return {tuple((a.StartCoord, a.PeakCoord, a.EndCoord) for a in vs.VarRegionList.Region[ri].VarRegionAxis): d
            for ri, d in zip(vd.VarRegionIndex, row) if d}


def near(a, b):
    """Two outlines with the same structure whose points differ by at most TOLERANCE units."""
    if a[0] != b[0] or a[0] != 's' or a[2] != b[2] or len(a[1]) != len(b[1]):
        return a == b, 0
    d = max((abs(x1 - x2) + abs(y1 - y2) for (x1, y1), (x2, y2) in zip(a[1], b[1])), default=0)
    return d <= TOLERANCE, d


def prove_glyphs(kind, served, src):
    """The two unmapped glyphs are the family's own arrows: the source's mapped arrows, as the served file draws others."""
    scm, cm = src.getBestCmap(), served.getBestCmap()
    order = served.getGlyphOrder()
    for cp, nm in {**KNOWN, **NEW}.items():
        if cp in KNOWN and cm.get(cp) != nm:
            fault(f'{kind}: U+{cp:04X} maps to {cm.get(cp)}, not {nm}')
            continue
        if cp in NEW and cp in cm:
            fault(f'{kind}: U+{cp:04X} is already mapped, to {cm[cp]}')
            continue
        if nm not in order:
            fault(f'{kind}: the served file holds no glyph {nm}')
            continue
        sname = scm.get(cp)
        if not sname:
            fault(f'{kind}: the source maps no U+{cp:04X}')
            continue
        if kind == 'inter':
            same = (points(src, sname) == points(served, nm) and src['hmtx'][sname] == served['hmtx'][nm]
                    and gvar_sig(src, sname) == gvar_sig(served, nm) and hvar_deltas(src, sname) == hvar_deltas(served, nm))
            print(f'  {kind} {nm}: {"equal to the source" if same else "DIFFERS"} (outline, advance, variations, advance deltas)')
            if not same:
                fault(f'{kind}: {nm} differs from the source\'s U+{cp:04X}')
        else:
            ok, d = near(points(src, sname), points(served, nm))
            adv = src['hmtx'][sname][0] == served['hmtx'][nm][0]
            print(f'  {kind} {nm}: largest point difference {d:.3f} units, advance {"equal" if adv else "DIFFERS"}')
            if not (ok and adv):
                fault(f'{kind}: {nm} differs from the source\'s U+{cp:04X} beyond rounding')
    if kind == 'inter-tight':
        for nm in ('A', 'H', 'o', 'zero'):           # the rounding the whole served file shows against the instance
            print(f'  {kind} {nm} (for scale): largest point difference {near(points(src, nm), points(served, nm))[1]:.3f} units')


def build_one(kind, src_path):
    src = TTFont(src_path)
    src = instancer.instantiateVariableFont(src, {'opsz': 14} if kind == 'inter' else {'wght': 800})
    prove_glyphs(kind, TTFont(TARGETS[kind]), src)      # a copy of its own, so the saved file recompiles no table it read
    served = TTFont(TARGETS[kind], recalcTimestamp=False)
    for t in served['cmap'].tables:
        for cp, nm in NEW.items():
            t.cmap[cp] = nm
    return served


def verify(kind, path):
    old = TTFont(TARGETS[kind])
    new = TTFont(path)
    if sorted(old.keys()) != sorted(new.keys()):
        fault(f'{kind}: the tables differ: {sorted(set(old.keys()) ^ set(new.keys()))}')
    for tag in sorted(old.reader.keys()):
        if tag in ('cmap', 'glyf', 'loca', 'head'):
            continue
        if old.reader[tag] != new.reader[tag]:
            fault(f'{kind}: table {tag} changed')
    if old.getGlyphOrder() != new.getGlyphOrder():
        fault(f'{kind}: the glyph order changed')
    for nm in old.getGlyphOrder():
        if points(old, nm) != points(new, nm):
            fault(f'{kind}: glyph {nm} changed')
    h0, h1 = old['head'], new['head']
    for k in ('modified', 'created', 'fontRevision', 'unitsPerEm', 'xMin', 'yMin', 'xMax', 'yMax', 'macStyle',
              'indexToLocFormat', 'flags'):
        if getattr(h0, k) != getattr(h1, k):
            fault(f'{kind}: head.{k} changed, {getattr(h0, k)} to {getattr(h1, k)}')
    for t0, t1 in zip(old['cmap'].tables, new['cmap'].tables):
        added = {cp: nm for cp, nm in t1.cmap.items() if cp not in t0.cmap}
        if any(t1.cmap.get(cp) != nm for cp, nm in t0.cmap.items()):
            fault(f'{kind}: an existing mapping changed in cmap ({t0.platformID}, {t0.platEncID})')
        if added != NEW:
            fault(f'{kind}: cmap ({t0.platformID}, {t0.platEncID}) added {added}, expected {NEW}')
    print(f'  {kind}: every table but cmap byte for byte (glyf and loca glyph by glyph, head field by field); '
          f'cmap adds U+2190 and U+2192 only' if not FAULTS else f'  {kind}: see the faults above')


def range_with_arrows(r):
    parts = [p.strip() for p in r.split(',')]
    i = parts.index('U+2191')
    parts = [p for p in parts if p not in ('U+2191', 'U+2193')]
    parts.insert(i, 'U+2190-2193')
    return ', '.join(parts)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--inter', required=True)
    ap.add_argument('--inter-tight', required=True)
    ap.add_argument('--out', help='scratch folder for the new files and the round-trip check (default: the sources\' folder)')
    ap.add_argument('--write', action='store_true')
    a = ap.parse_args()
    srcs = {'inter': a.inter, 'inter-tight': a.inter_tight}
    work = Path(a.out or Path(a.inter).parent)
    work.mkdir(parents=True, exist_ok=True)
    made = {}
    for kind in ('inter', 'inter-tight'):
        print(kind)
        font = build_one(kind, srcs[kind])
        tmp = work / TARGETS[kind].name
        font.flavor = 'woff2'
        font.save(tmp)
        verify(kind, tmp)
        before, after = TARGETS[kind].stat().st_size, tmp.stat().st_size
        print(f'  {kind}: {before} bytes before, {after} after ({after - before:+d})')
        made[kind] = tmp
    if FAULTS:
        print(f'{len(FAULTS)} fault(s); nothing written')
        sys.exit(1)
    if a.write:
        man = json.loads(MANIFEST.read_text())
        for kind, tmp in made.items():
            data = tmp.read_bytes()
            TARGETS[kind].write_bytes(data)
            rel = str(TARGETS[kind].relative_to(FONTS))
            for f in man['files']:
                if f['file'] == rel:
                    f['unicode_range'] = range_with_arrows(f['unicode_range'])
                    f['modified'] = {
                        'by': 'work/build/scripts/phase-4/fonts_arrows.py', 'decision': 'DR-427 (board 3, B1)',
                        'date': '2026-12-09', 'change': 'cmap maps U+2190 to arrowleft and U+2192 to arrowright, '
                        'glyphs the file already held for its ligatures; nothing else changed',
                        'proved_against': SOURCES[kind], 'proved_against_sha256': sha(srcs[kind]),
                        'served_bytes': f['bytes'], 'served_sha256': f['sha256'],
                        'license': 'OFL 1.1 allows modified versions; Inter and Inter Tight have no Reserved Font Name',
                    }
                    f['bytes'] = len(data)
                    f['sha256'] = hashlib.sha256(data).hexdigest()
            print('wrote', TARGETS[kind].relative_to(ROOT))
        man['about'] = man['about'].replace('as Google Fonts serves them, unmodified, with', 'as Google Fonts serves them, with')
        man['about'] = man['about'].rstrip() + (' Chat 15d (DR-427): fonts_arrows.py maps U+2190 and U+2192 in the Inter '
                                                'and Inter Tight Latin files; each entry\'s "modified" says how.')
        MANIFEST.write_text(json.dumps(man, indent=1, ensure_ascii=False) + '\n')
        print('wrote', MANIFEST.relative_to(ROOT))
    print('0 faults')


if __name__ == '__main__':
    main()
