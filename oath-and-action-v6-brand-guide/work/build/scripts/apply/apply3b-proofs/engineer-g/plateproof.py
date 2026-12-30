# plateproof.py (EG): the two photographs of each target compared pixel by pixel; every changed pixel must lie inside
# the box of a line in the three styles that holds a span (2 px of margin for the edge of a glyph)
import sys, json
from PIL import Image
import numpy as np
out, W = sys.argv[1], sys.argv[2]
DESC = int(sys.argv[3]) if len(sys.argv) > 3 and sys.argv[3].isdigit() else 0   # rows under a line box that a descender may reach
rec = json.load(open(f'{out}/plateproof-{W}.json'))
tot = {'targets': 0, 'same': 0, 'moved inside display lines': 0, 'moved outside': 0, 'size differs': 0, 'missing': 0, 'depth differs': 0}
rows = []
for t in rec['targets']:
    try:
        A = np.asarray(Image.open(f"{out}/{t['id']}-{W}-base.png").convert('RGB')).astype(int); B = np.asarray(Image.open(f"{out}/{t['id']}-{W}-proto.png").convert('RGB')).astype(int)
    except Exception as e:
        tot['missing'] += 1; rows.append((t['id'], t['kind'], 'MISSING', str(e)[:60])); continue
    tot['targets'] += 1
    if abs(t['base']['absY'] - t['proto']['absY']) > 0.01: tot['depth differs'] += 1
    if A.shape != B.shape:
        tot['size differs'] += 1; rows.append((t['id'], t['kind'], 'SIZE', A.shape, B.shape)); continue
    d = np.abs(A - B).max(axis=2) > 0
    n = int(d.sum())
    if not n:
        tot['same'] += 1; rows.append((t['id'], t['kind'], 'same', 0)); continue
    mask = np.zeros(d.shape, bool)
    for x, y, w, h in t['proto']['boxes']:
        x0, y0 = max(0, int(x) - 2), max(0, int(y) - 2); mask[y0:int(y + h) + 3 + DESC, x0:int(x + w) + 3] = True
    outside = int((d & ~mask).sum())
    ys, xs = np.nonzero(d)
    box = (int(xs.min()), int(ys.min()), int(xs.max()), int(ys.max()))
    if outside:
        oy, ox = np.nonzero(d & ~mask)
        tot['moved outside'] += 1; rows.append((t['id'], t['kind'], 'OUTSIDE', n, outside, box, (int(ox.min()), int(oy.min()), int(ox.max()), int(oy.max())), t['proto']['boxes'][:3]))
    else:
        tot['moved inside display lines'] += 1; rows.append((t['id'], t['kind'], 'inside', n, box))
print(W, 'px:', tot)
for r in rows:
    if r[2] != 'inside' or '-v' in sys.argv: print('  ', r)
json.dump({'totals': tot, 'rows': rows}, open(f'{out}/plateproof-{W}-result.json', 'w'), default=str)
