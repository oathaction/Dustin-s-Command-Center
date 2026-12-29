"""EK's proof of the moved exports (Apply 3b, stage 2).

  python3 -I proof.py NEW_EXPORTS [--only words] [--json OUT]

For every export under NEW_EXPORTS that differs from the start's (commit 839c165a), or for a reading PDF from the control
copy this container built from the unchanged tree, it prints what moved. For a picture: each changed pixel box, and the
marks of its view (every svg the kit measured, from the closing run's working folder, closeout/<id>/facts.json) that hold
it, with 1 px of grace for the anti-aliased edge. A box no mark holds prints OUTSIDE. For a PDF: each page drawn at 96 dpi
against the baseline's page, and the changed boxes in px (pt * 4/3). It reads and writes nothing but the JSON.
"""
import hashlib, json, re, subprocess, sys, tempfile
from pathlib import Path
import numpy as np
from PIL import Image
from scipy import ndimage

S = Path('/tmp/claude-0/s/430769914178/scratchpad')
START = S / 'start/oath-and-action-v6-brand-guide/work/build/exports'
CONTROL = S / 'control-base/work/build/exports'
OUT = S / 'closeout'
PICS = {'.png', '.webp', '.jpg', '.jpeg'}


def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()


def boxes(mask, join=6):
    grown = ndimage.maximum_filter(mask.astype(np.uint8), size=join) > 0
    lab, n = ndimage.label(grown)
    out = []
    for sl in ndimage.find_objects(lab):
        sub = mask[sl]; ys, xs = np.nonzero(sub)
        if not len(ys): continue
        y0, x0 = sl[0].start + ys.min(), sl[1].start + xs.min()
        out.append((int(x0), int(y0), int(xs.max() - xs.min() + 1), int(ys.max() - ys.min() + 1), int(sub.sum())))
    return sorted(out, key=lambda b: (b[1], b[0]))


OLD = S / 'a3b/EK/oldfacts'   # the control run's facts of the unchanged tree, saved before my first build of each piece


def marks_of(v):
    out = [((m.get('cls') or '(nested svg)'), *m['rect']) for m in v.get('marks', [])]
    if v.get('kind') == 'app-icon' and v.get('b'):
        bw, bh = v['b']; out.append(('B on the tile', (v['w'] - bw) / 2, (v['h'] - bh) / 2 - v['h'] / 50, bw, bh))
    return out


def facts_index(root):
    idx = {}
    for f in sorted(root.glob('*/facts.json')):
        try: d = json.loads(f.read_text())
        except Exception: continue
        for v in d.get('views', []):
            names = [v['png']] if v.get('png') else []
            if d['id'] == 'A29' and v.get('screens') is not None and v.get('key'):   # the email's captures, named by their key
                names.append('*Email-Working-Issue-' + '-'.join(w.capitalize() for w in v['key'].split('-')) + '.png')
            for n in names: idx[n] = (d['id'], marks_of(v))
    return idx


def lookup(idx, name):
    if name in idx: return idx[name]
    for k, v in idx.items():
        if k.startswith('*') and name.endswith(k[1:]): return v
    return None


# boxes the facts do not hold, each with its reason
EXTRA = {
    '20261128_Substack-Wordmark-3180x288.png': [('the 24 px master\'s old box, drawn 12 times (the start\'s substack.mjs: x 264, width 2,652, the file\'s height)', 264, 0, 2652, 288)],
    '20261202_Substack-Post-First-Screen-1440x900.png': [('the wordmark picture in Substack\'s bar, 265 by 24 px at x 25, y 26 (substack.mjs, header())', 25, 26, 265, 24)],
    '20261128_Email-Masthead-L3-564x96.png': [('the masthead picture\'s whole box, 282 by 48 px at twice size', 0, 0, 564, 96)],
}
EXTRA['20261205_Research-Brief-01-Page-01-Proof-1632x2112.png'] = [('the cover\'s crop of ampersand B (report-page.mjs, rp-bcrop: x 190 pt, y 432 pt, 447.79 by 492.91 pt, at 8/3 px to the pt)', 190 * 8 / 3, 432 * 8 / 3, 93.29 * 4.8 * 8 / 3, 102.69 * 4.8 * 8 / 3)]
EXTRA['20261128_Instagram-Post-Imprisonment-Rates-S95-1080x1350.png'] = [('the chart card\'s sign-off, 96 px, 64 px in from the right and the foot (chart-kit/forms/social-data-card.js)', 920, 1190, 96, 96)]
EXTRA['20261128_Instagram-Post-Imprisonment-Rates-S95-Square-1080x1080.png'] = [('the chart card\'s sign-off, 96 px, 64 px in from the right and the foot (chart-kit/forms/social-data-card.js)', 920, 920, 96, 96)]
L8_BOX = ('L8 on a landscape frame, 96 px wide, 24 px in from the right edge, from y 18 (a38-video-frames.json, sign; Rule 23.11)', 1800, 18, 96, 96 * 108 / 299.67)
WM_END = ('the wordmark on the upright end frame\'s band (a38-video-frames.json, wordmark: x 120, foot 1,072, 56 px tall)', 120, 1016, 56 * 978.31 / 108, 56)
def extra_for(name):
    out = list(EXTRA.get(name, []))
    if 'Video-' in name and name.endswith('1920x1080.png'): out.append(L8_BOX)
    if 'Video-End-Frame' in name and name.endswith('1080x1920.png'): out.append(WM_END)
    return out


for w_, x_, y_ in ((600, 24, 88), (375, 16, 109)):
    for th in ('Light', 'Dark'):
        EXTRA[f'20261128_Email-Working-Issue-{w_}-{th}.png'] = [('the masthead picture\'s box, 282 by 48 px', x_, y_, 282, 48)]


def judge_picture(a, b, marks):
    A = np.asarray(Image.open(a).convert('RGBA')).astype(int); B = np.asarray(Image.open(b).convert('RGBA')).astype(int)
    if A.shape != B.shape: return {'size': [list(A.shape[:2]), list(B.shape[:2])]}
    mask = (A != B).any(axis=2)
    rows = []
    for (x, y, w, h, n) in boxes(mask):
        best = None
        for (c, mx, my, mw, mh) in marks:
            if x >= mx - 1.01 and y >= my - 1.01 and x + w <= mx + mw + 1.01 and y + h <= my + mh + 1.01 and (best is None or mw * mh < best[1]):
                best = ((c, [round(mx, 1), round(my, 1), round(mw, 1), round(mh, 1)]), mw * mh)
        rows.append({'box': [x, y, w, h], 'pixels': n, 'mark': best[0] if best else None})
    return {'changed_pixels': int(mask.sum()), 'max_channel_step': int(np.abs(A - B).max()), 'boxes': rows}


def pdf_pages(p, d, tag):
    subprocess.run(['pdftoppm', '-r', '96', '-png', str(p), str(Path(d) / tag)], check=True)
    return sorted(Path(d).glob(tag + '*.png'))


def judge_pdf(a, b):
    with tempfile.TemporaryDirectory() as d:
        pa, pb = pdf_pages(a, d, 'a'), pdf_pages(b, d, 'b')
        out = {'pages': [len(pa), len(pb)], 'moved_pages': {}}
        for i, (x, y) in enumerate(zip(pa, pb), 1):
            A = np.asarray(Image.open(x).convert('RGB')).astype(int); B = np.asarray(Image.open(y).convert('RGB')).astype(int)
            if A.shape != B.shape: out['moved_pages'][i] = 'size'; continue
            mask = (A != B).any(axis=2)
            if mask.any(): out['moved_pages'][i] = [list(bb) for bb in boxes(mask, join=12)]
        ta = subprocess.run(['pdftotext', '-layout', str(a), '-'], capture_output=True, text=True).stdout
        tb = subprocess.run(['pdftotext', '-layout', str(b), '-'], capture_output=True, text=True).stdout
        out['text_same'] = ta == tb
        return out


def main():
    new = Path(sys.argv[1]); only = None; jout = None
    if '--only' in sys.argv: only = sys.argv[sys.argv.index('--only') + 1].split(',')
    if '--json' in sys.argv: jout = sys.argv[sys.argv.index('--json') + 1]
    idx, old = facts_index(OUT), facts_index(OLD); res = {}; same = 0; n = 0
    idx.update(facts_index(S / 'a3b/EK/run1/closeout-samples'))   # A01 and A02, the studio samples: their working folders, moved out of the closing folder
    for f in sorted(p for p in new.rglob('*') if p.is_file()):
        rel = f.relative_to(new); n += 1
        if only and not any(w in f.name for w in only): continue
        base = START / rel
        if not base.exists(): res[str(rel)] = {'new': True}; print('new   ', rel); continue
        ctl = CONTROL / rel
        if sha(base) == sha(f) or (f.suffix == '.pdf' and ctl.exists() and sha(ctl) == sha(f)): same += 1; continue
        if f.suffix in PICS:
            nv, ov = lookup(idx, f.name), lookup(old, f.name)
            marks = [(c + ' (as built)', *r) for (c, *r) in (nv[1] if nv else [])] + [(c + ' (at the start)', *r) for (c, *r) in (ov[1] if ov else [])] + extra_for(f.name)
            r = judge_picture(base, f, marks); r['app'] = nv[0] if nv else None
            out = [b for b in r.get('boxes', []) if not b['mark']]
            print(f"moved  {rel}  [{r['app']}] {r.get('changed_pixels')} px in {len(r.get('boxes', []))} box(es); " + ('ALL INSIDE A MARK' if r.get('boxes') and not out else f'{len(out)} OUTSIDE'))
            seen = {}
            for b in r.get('boxes', []):
                k = b['mark'][0] + ' ' + str(b['mark'][1]) if b['mark'] else 'OUTSIDE ' + str(b['box'])
                seen.setdefault(k, []).append(b['box'])
            for k, bb in seen.items():
                x0 = min(b[0] for b in bb); y0 = min(b[1] for b in bb); x1 = max(b[0] + b[2] for b in bb); y1 = max(b[1] + b[3] for b in bb)
                print(f'          {len(bb)} box(es), extent [{x0}, {y0}, {x1 - x0}, {y1 - y0}] -> {k}')
        elif f.suffix == '.pdf':
            against = ctl if (ctl.exists() and sha(ctl) != sha(base)) else base
            r = judge_pdf(against, f); r['against'] = 'control' if against == ctl else 'start'
            print(f"moved  {rel}  pdf against {r['against']}: pages {r['pages']}, text same {r['text_same']}, moved pages {list(r['moved_pages'])}")
            for pg, bb in r['moved_pages'].items(): print('          page', pg, bb if isinstance(bb, str) else [b[:4] for b in bb][:14])
        else:
            r = {'bytes': [base.stat().st_size, f.stat().st_size]}
            print(f"moved  {rel}  {r['bytes']}")
        res[str(rel)] = r
    print(f'{same} same, {len(res)} moved or new, of {n} files')
    if jout: Path(jout).write_text(json.dumps(res, indent=1))


main()
