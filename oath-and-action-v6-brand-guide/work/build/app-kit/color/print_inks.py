#!/usr/bin/env python3
"""The print inks: every color token's CMYK through GRACoL2013UNC_CRPC3.icc, checked against DD15a-5 (chat 15, Engineer P;
brief section 4.4, item 6; DR-356).

Usage:
  python3 -I work/build/app-kit/color/print_inks.py [--write] [--json]

Reads `work/build/tokens/tokens.json` (every color token with an sRGB value of its own: the palette, the derived inks and
the tints; aliases resolve to these), the profile beside this script (SHA-256 0c0d5b0893c66372...), and DD15a-5's two
tables in `work/handoffs/phase-4/20261201_Chapter-24-25-Specs.md` (sections 5.2 and 5.3). Converts each color twice, by
relative colorimetric intent with black point compensation, as DD15a-5.1 sets:
  - LittleCMS 2 through Pillow's ImageCms, 8 bits a channel (the design director's engine for DD15a-5);
  - Ghostscript 10.02.1's own LittleCMS, in floating point, by pdfwrite on a page of patches (press_pdf.py's step 2).
Then prints, for each token DD15a-5 lists, its table value beside both conversions rounded to whole percents, and any
channel where they differ. With --write, writes `20261205_Print-Inks.json` beside this script: for each sRGB value, its
tokens and the CMYK the press file prints (DD15a-5's value where the table lists the token, else the Pillow conversion
rounded to whole percents, marked so), with both conversions, for press_pdf.py.
"""
import argparse
import json
import os
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..', '..', '..'))
sys.path.insert(0, os.path.join(ROOT, 'work/build/app-kit/tools'))
import press_pdf  # noqa: E402  (the profile, its SHA-256 and the Ghostscript run the press file uses)

TOKENS = os.path.join(ROOT, 'work/build/tokens/tokens.json')
SPECS = os.path.join(ROOT, 'work/handoffs/phase-4/20261201_Chapter-24-25-Specs.md')
OUT = os.path.join(HERE, '20261205_Print-Inks.json')


def color_tokens():
    t = json.load(open(TOKENS, encoding='utf8'))
    out = {}

    def walk(o, p=()):
        if isinstance(o, dict):
            if o.get('$type') == 'color' and isinstance(o.get('$value'), dict):
                out['.'.join(p)] = o['$value']['hex'].upper()
            else:
                for k, v in o.items():
                    if not k.startswith('$'):
                        walk(v, p + (k,))
    walk(t)
    return out


def dd15a5():
    """{token: [c, m, y, k]} from DD15a-5's tables 5.2 and 5.3, as the specs file holds them today."""
    s = open(SPECS, encoding='utf8').read()
    a = s.index('## DD15a-5.')
    b = s.index('## DD15a-6.')
    rows = {}
    for line in s[a:b].splitlines():
        m = re.match(r'\|[^|]*\|\s*`(oa\.color\.[\w.]+)`\s*\|', line) or re.match(r'\|\s*`(oa\.color\.[\w.]+)`\s*\|', line)
        if not m:
            continue
        v = re.search(r'C(\d+) M(\d+) Y(\d+) K(\d+)', line)
        if v:
            rows[m.group(1)] = [int(x) for x in v.groups()]
    return rows


def pillow(hexes):
    from PIL import Image, ImageCms
    t = ImageCms.buildTransform(ImageCms.createProfile('sRGB'), ImageCms.getOpenProfile(press_pdf.PROFILE), 'RGB', 'CMYK',
                                renderingIntent=ImageCms.Intent.RELATIVE_COLORIMETRIC,
                                flags=ImageCms.Flags.BLACKPOINTCOMPENSATION)
    out = {}
    for hx in hexes:
        px = ImageCms.applyTransform(Image.new('RGB', (1, 1), hx), t).getpixel((0, 0))
        out[hx] = [round(v / 2.55, 1) for v in px]
    return out


def ghostscript(hexes, work):
    """Ghostscript's pdfwrite on a page of DeviceRGB patches, one a hex, read back in order."""
    from pypdf import PdfReader
    from pypdf.generic import ContentStream
    os.makedirs(work, exist_ok=True)
    src = os.path.join(work, 'patches-rgb.pdf')
    dst = os.path.join(work, 'patches-cmyk.pdf')
    body = []
    for i, hx in enumerate(hexes):
        r, g, b = (int(hx[j:j + 2], 16) / 255 for j in (1, 3, 5))
        body.append(f'{r:.6f} {g:.6f} {b:.6f} rg {10 + (i % 10) * 20} {10 + (i // 10) * 20} 15 15 re f')
    stream = ('\n'.join(body)).encode('ascii')
    pdf = (b'%PDF-1.4\n1 0 obj<</Type/Catalog/Pages 2 0 R>>endobj\n2 0 obj<</Type/Pages/Kids[3 0 R]/Count 1>>endobj\n'
           b'3 0 obj<</Type/Page/Parent 2 0 R/MediaBox[0 0 220 220]/Contents 4 0 R/Resources<<>>>>endobj\n'
           b'4 0 obj<</Length ' + str(len(stream)).encode() + b'>>stream\n' + stream + b'\nendstream endobj\n')
    xref_at = len(pdf)
    offs = [m.start() for m in re.finditer(rb'\d+ 0 obj', pdf)]
    xref = b'xref\n0 5\n0000000000 65535 f \n' + b''.join(f'{o:010d} 00000 n \n'.encode() for o in offs)
    pdf += xref + b'trailer<</Size 5/Root 1 0 R>>\nstartxref\n' + str(xref_at).encode() + b'\n%%EOF\n'
    open(src, 'wb').write(pdf)
    icc = press_pdf.icc_dir(work)
    r = subprocess.run(press_pdf.gs_args(icc, src, dst), capture_output=True, text=True)
    if r.returncode != 0:
        raise SystemExit('Ghostscript: ' + r.stderr[:300])
    rd = PdfReader(dst)
    vals = []
    last = None
    for operands, op in ContentStream(rd.pages[0].get_contents(), rd).operations:
        if op == b'k':
            last = [round(float(x) * 100, 1) for x in operands]
        if op == b'g':   # pdfwrite writes a color with no C, M or Y as DeviceGray: K = 1 - gray
            last = [0.0, 0.0, 0.0, round((1 - float(operands[0])) * 100, 1)]
        if op in (b'f', b'f*') and last is not None:
            vals.append(last)
    if len(vals) != len(hexes):
        raise SystemExit(f'Ghostscript wrote {len(vals)} fills for {len(hexes)} patches')
    return dict(zip(hexes, vals))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--write', action='store_true')
    ap.add_argument('--json', action='store_true')
    ap.add_argument('--work', default=os.path.join(os.environ.get('TMPDIR') or '/tmp', 'oa-print-inks'))
    a = ap.parse_args()
    if press_pdf.sha256(press_pdf.PROFILE) != press_pdf.PROFILE_SHA:
        raise SystemExit('the profile is not the registry file (SHA-256)')
    toks = color_tokens()
    table = dd15a5()
    by_hex = {}
    for tok, hx in toks.items():
        by_hex.setdefault(hx, []).append(tok)
    hexes = sorted(by_hex)
    P = pillow(hexes)
    G = ghostscript(hexes, a.work)
    inks, rows, diffs = {}, [], []
    for hx in hexes:
        tk = sorted(by_hex[hx])
        listed = [t for t in tk if t in table]
        dd = table[listed[0]] if listed else None
        pw = [round(v) for v in P[hx]]
        gw = [round(v) for v in G[hx]]
        if hx == '#FFFFFF':
            dd = dd or [0, 0, 0, 0]
        print_v = dd if dd is not None else pw
        inks[hx] = {'tokens': tk, 'cmyk': print_v, 'basis': 'DD15a-5' if dd is not None else 'script (not on DD15a-5)',
                    'pillow_8bit': P[hx], 'ghostscript': G[hx], 'total_ink': sum(print_v)}
        if dd is not None:
            d_p = [ch for ch, x, y in zip('CMYK', dd, pw) if x != y]
            d_g = [ch for ch, x, y in zip('CMYK', dd, gw) if x != y]
            rows.append((listed[0], hx, dd, pw, gw, d_p, d_g))
            if d_p or d_g:
                diffs.append({'token': listed[0], 'hex': hx, 'dd15a5': dd, 'pillow': P[hx], 'ghostscript': G[hx],
                              'differs_pillow': d_p, 'differs_ghostscript': d_g})
    missing = sorted(t for t in table if t not in toks)
    res = {'about': 'Print inks for the press file: each sRGB value of the tokens to CMYK percent through '
                    'GRACoL2013UNC_CRPC3.icc, relative colorimetric with black point compensation, to be proofed '
                    '(DD15a-5). Written by work/build/app-kit/color/print_inks.py --write; read by tools/press_pdf.py.',
           'profile': 'work/build/app-kit/color/GRACoL2013UNC_CRPC3.icc', 'profile_sha256': press_pdf.PROFILE_SHA,
           'intent': 'relative colorimetric, black point compensation',
           'engines': {'pillow': 'LittleCMS ' + __import__('PIL.ImageCms', fromlist=['x']).core.littlecms_version + ', 8 bits',
                       'ghostscript': press_pdf.gs_version() + ' pdfwrite, float'},
           'black_plate': {'token': 'oa.color.palette.charcoal', 'cmyk': [0, 0, 0, 100],
                           'rule': 'type, and lines, rules and keylines of 1 pt or less, overprinting (DD15a-1.8)'},
           'dd15a5_tokens_not_in_tokens_json': missing, 'differences': diffs, 'inks': inks}
    if a.json:
        print(json.dumps(res, indent=1))
    else:
        print(f'{len(hexes)} sRGB values, {len(toks)} color tokens; DD15a-5 lists {len(table)}; differences {len(diffs)}')
        print(f'{"token":42} {"hex":8} {"DD15a-5":16} {"Pillow 8-bit":16} {"Ghostscript":16} differs')
        for tok, hx, dd, pw, gw, d_p, d_g in rows:
            fmt = lambda v: 'C{} M{} Y{} K{}'.format(*v)
            print(f'{tok:42} {hx:8} {fmt(dd):16} {fmt(pw):16} {fmt(gw):16} '
                  f'{("Pillow " + "".join(d_p)) if d_p else ""}{(" GS " + "".join(d_g)) if d_g else ""}')
        if missing:
            print('DD15a-5 tokens not in tokens.json:', missing)
    if a.write:
        json.dump(res, open(OUT, 'w', encoding='utf8'), indent=1)
        print('wrote', os.path.relpath(OUT, ROOT))


if __name__ == '__main__':
    main()
