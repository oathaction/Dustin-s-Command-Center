#!/usr/bin/env python3
"""Static TrueType faces for the kit's PDFs (chat 15, Engineer P; CR-11, DR-390, DR-344).

Chromium's PDF writer embeds a variable font as Type 3 glyphs (CR-11: A43's Inter, unhinted, "Bad bounding box in Type 3
glyph"). The guide's Inter and Lora Italic are variable WOFF2 files (Inter: wght 100 to 900; Lora Italic: wght 400 to 700);
Inter Tight is a static 800. This tool makes, from the guide's own font files and nothing else, one static TrueType (glyf)
face for each weight a print drawing uses, by fontTools' instancer at that weight, so the outlines, advances and kerning are
the variable font's own at that weight. Chromium embeds each as a subset CID TrueType font (Type 0, CIDFontType2), which a
press RIP and a PDF/UA validator read. The files serve the PDFs only: the guide and every PNG keep the WOFF2 faces.

WOFF2 is Brotli inside. Python's brotli is not installed here and DR-344 keeps it so; this tool hands the Brotli stream to
Node's built-in zlib (`zlib.brotliDecompressSync`), as the research lead read the fonts' fsType on December 1. Nothing is
installed. fsType stays 0x0000 (installable embedding, SIL OFL 1.1); the tool stops if a face says otherwise.

Chat 15b (Engineer P, D4-1170): fontTools stamps a saved face's head.modified with the clock, and Chromium's subset of the
face carries the head table into every PDF, so the same words and fonts gave other bytes in each new temporary folder. Each
face now keeps its source's own head.created and head.modified (recalcTimestamp off), so a face is a function of its source
file and its weight alone, and a rebuild with the same text, fonts and drawing writes the same PDF bytes.

Usage:
  python3 -I work/build/app-kit/tools/print_fonts.py [--out DIR] [--css] [--json]
    --out DIR   where the faces go (default $TMPDIR/oa-print-fonts); a face whose source and weight are unchanged is reused
    --css       print the @font-face rules (TrueType data URLs, the manifest's families, styles and unicode ranges)
    --json      print the list of faces: family, style, weight, unicode_range, file, bytes, sha256, source, source_sha256
"""
import argparse
import base64
import hashlib
import json
import os
import subprocess
import sys
import types

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', '..'))
MANIFEST = os.path.join(ROOT, 'work/build/assets/fonts/20261111_Font-Manifest.json')
# the weights a print drawing may ask of each variable family: every hundred inside the range the manifest declares
VERSION = 'print-fonts 3'   # 2 (chat 15b): head.created and head.modified kept from the source, never the clock; 3: SUPPLEMENT
# Chat 15b (BR-S1, the production reader's rerun): the guide's Inter and Inter Tight Latin files hold no rightwards arrow
# (U+2192; Google's Latin subset carries U+2191 and U+2193 only), so a PDF that sets the locked pillar line's arrows embedded
# a fallback face. Each print face of these files gains the glyph from the same family's own static release, Inter 4.0 (the
# system's fonts-inter 4.0+ds-1, SIL OFL 1.1, as the guide's Inter), at the face's weight, its outline converted to
# TrueType curves (fontTools cu2qu, 1 unit at most) and its advance kept; the face's unicode-range gains the code point. A
# scan of every word chapters 24 and 25 print (A44 to A49 and S99 to S110) against the subsets found U+2192 the only one.
SUPPLEMENT = {
    'inter/20261111_Inter-Latin.woff2': [0x2192],
    'inter-tight/20261111_Inter-Tight-Latin.woff2': [0x2192],
}
SUPPLEMENT_DIR = '/usr/share/fonts/opentype/inter'
SUPPLEMENT_FILES = {400: 'Inter-Regular.otf', 500: 'Inter-Medium.otf', 600: 'Inter-SemiBold.otf', 700: 'Inter-Bold.otf',
                    800: 'Inter-ExtraBold.otf', 900: 'Inter-Black.otf'}


def _brotli_shim():
    """A `brotli` module for fontTools whose Decompressor hands the stream to Node's built-in zlib."""
    js = ("const z=require('zlib');const c=[];process.stdin.on('data',d=>c.push(d));"
          "process.stdin.on('end',()=>process.stdout.write(z.brotliDecompressSync(Buffer.concat(c))));")

    def decompress(data):
        r = subprocess.run(['node', '-e', js], input=data, capture_output=True)
        if r.returncode != 0:
            raise RuntimeError('Node could not decompress the WOFF2 stream: ' + r.stderr.decode('utf8', 'replace')[:200])
        return r.stdout

    class Decompressor:
        def process(self, data, output_buffer_limit=None):
            return decompress(data)

        def is_finished(self):
            return True

    m = types.ModuleType('brotli')
    m.decompress = decompress
    m.Decompressor = Decompressor
    sys.modules['brotli'] = m


def supplement(t, file, w):
    """Add SUPPLEMENT's code points for this source file to face t from Inter 4.0's static face at weight w; returns the
    code points added and the supplement file's SHA-256 (or [] and None)."""
    cps = [c for c in SUPPLEMENT.get(file, []) if c not in t.getBestCmap()]
    if not cps:
        return [], None
    from fontTools.ttLib import TTFont
    from fontTools.pens.cu2quPen import Cu2QuPen
    from fontTools.pens.ttGlyphPen import TTGlyphPen
    src = os.path.join(SUPPLEMENT_DIR, SUPPLEMENT_FILES[w])
    o = TTFont(src)
    if o['OS/2'].fsType & 0x0002 or o['head'].unitsPerEm != t['head'].unitsPerEm:
        raise SystemExit(f'{src}: not installable or another unitsPerEm; no glyph taken')
    ocmap, gs = o.getBestCmap(), o.getGlyphSet()
    order = list(t.getGlyphOrder())
    for cp in cps:
        gn = ocmap[cp]
        name = gn if gn not in order else f'uni{cp:04X}'
        pen = TTGlyphPen(None)
        gs[gn].draw(Cu2QuPen(pen, max_err=1.0, reverse_direction=True))
        g = pen.glyph()
        order.append(name)
        t.setGlyphOrder(order)
        t['glyf'][name] = g
        g.recalcBounds(t['glyf'])
        t['hmtx'][name] = (o['hmtx'][gn][0], getattr(g, 'xMin', 0))
        for st in t['cmap'].tables:
            if st.isUnicode():
                st.cmap[cp] = name
    return cps, sha(src)


def sha(p):
    h = hashlib.sha256()
    with open(p, 'rb') as f:
        h.update(f.read())
    return h.hexdigest()


def faces(out):
    _brotli_shim()
    from fontTools.ttLib import TTFont
    from fontTools.varLib import instancer
    man = json.load(open(MANIFEST, encoding='utf8'))
    os.makedirs(out, exist_ok=True)
    res = []
    for f in man['files']:
        src = os.path.join(os.path.dirname(MANIFEST), f['file'])
        ssha = sha(src)
        ws = f.get('weights') or [400]
        lo, hi = min(ws), max(ws)
        weights = list(range(lo, hi + 1, 100)) if hi > lo else [lo]
        stem = os.path.splitext(os.path.basename(f['file']))[0]
        for w in weights:
            dest = os.path.join(out, f'{stem}-w{w}.ttf')
            stamp = dest + '.json'
            ok = False
            if os.path.exists(dest) and os.path.exists(stamp):
                try:
                    st = json.load(open(stamp))
                    ok = st.get('source_sha256') == ssha and st.get('version') == VERSION and st.get('sha256') == sha(dest)
                except Exception:
                    ok = False
            if not ok:
                # D4-1170 (chat 15b): no clock in the face; save() keeps the source's head.modified
                t = TTFont(src, recalcTimestamp=False)
                if t['OS/2'].fsType != 0:
                    raise SystemExit(f'{f["file"]}: fsType {t["OS/2"].fsType:#06x}, not installable (0x0000); no print face made')
                if 'fvar' in t:
                    axes = {a.axisTag: a for a in t['fvar'].axes}
                    if set(axes) - {'wght'}:
                        raise SystemExit(f'{f["file"]}: axes {sorted(axes)}; this tool pins wght only')
                    a = axes['wght']
                    if not a.minValue <= w <= a.maxValue:
                        raise SystemExit(f'{f["file"]}: weight {w} outside its axis {a.minValue} to {a.maxValue}')
                    try:
                        t = instancer.instantiateVariableFont(t, {'wght': w}, updateFontNames=True)
                    except Exception:
                        t = instancer.instantiateVariableFont(t, {'wght': w})
                    t['OS/2'].usWeightClass = w
                added, ssup = supplement(t, f['file'], w)
                t.flavor = None
                t.recalcTimestamp = False
                t.save(dest)
                json.dump({'version': VERSION, 'source_sha256': ssha, 'sha256': sha(dest), 'supplement': [f'U+{c:04X}' for c in added],
                           'supplement_sha256': ssup}, open(stamp, 'w'))
            tt = TTFont(dest, lazy=True)
            sup = [c for c in SUPPLEMENT.get(f['file'], []) if c in tt.getBestCmap()]
            res.append({'family': f['family'], 'style': f.get('style', 'normal'), 'weight': w,
                        'unicode_range': f['unicode_range'] + ''.join(f', U+{c:04X}' for c in sup), 'supplement': [f'U+{c:04X}' for c in sup],
                        'file': dest, 'bytes': os.path.getsize(dest),
                        'sha256': sha(dest), 'source': f['file'], 'source_sha256': ssha,
                        'outlines': 'glyf' if 'glyf' in tt else 'CFF', 'variable': 'fvar' in tt,
                        'fsType': tt['OS/2'].fsType, 'ps_name': tt['name'].getDebugName(6)})
    return res


def css(res):
    out = []
    for r in res:
        data = base64.b64encode(open(r['file'], 'rb').read()).decode('ascii')
        out.append(f'@font-face{{font-family:"{r["family"]}";font-style:{r["style"]};font-weight:{r["weight"]};font-display:block;'
                   f'src:url(data:font/ttf;base64,{data}) format("truetype");unicode-range:{r["unicode_range"]}}}')
    return '\n'.join(out)


def main():
    ap = argparse.ArgumentParser(description=__doc__.split('\n\n')[0])
    ap.add_argument('--out', default=os.path.join(os.environ.get('TMPDIR') or '/tmp', 'oa-print-fonts'))
    ap.add_argument('--css', action='store_true')
    ap.add_argument('--json', action='store_true')
    a = ap.parse_args()
    res = faces(a.out)
    bad = [r for r in res if r['variable'] or r['outlines'] != 'glyf' or r['fsType'] != 0]
    if bad:
        raise SystemExit('not static installable TrueType: ' + ', '.join(os.path.basename(r['file']) for r in bad))
    if a.css:
        sys.stdout.write(css(res) + '\n')
    elif a.json:
        print(json.dumps(res, indent=1))
    else:
        for r in res:
            print(f'{r["family"]} {r["style"]} {r["weight"]}: {os.path.basename(r["file"])}, {r["bytes"]:,} bytes, '
                  f'{r["ps_name"]}, {r["outlines"]}, fsType {r["fsType"]:#06x}')


if __name__ == '__main__':
    main()
