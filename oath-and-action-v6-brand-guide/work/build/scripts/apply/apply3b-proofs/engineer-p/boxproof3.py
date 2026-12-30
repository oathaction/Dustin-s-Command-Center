"""EP: each moved picture's changed pixel boxes against the boxes of the runs that moved (the display lines), from the
kit's own facts before (stage 2's closing folders) and after (scratch). A box outside every such run's box, with 6 px of
grace, prints OUTSIDE. A picture whose view the facts do not hold prints 'no facts'."""
import json, glob, os, sys
S = '/tmp/claude-0/s/430769914178/scratchpad'; X = S + '/a3b/EP/run3'
cmpj = json.load(open(X + '/cmp-all.json'))['files']
items = cmpj.items() if isinstance(cmpj, dict) else [(x['file'], x) for x in cmpj]
def views(folder):
    out = {}
    for f in glob.glob(folder + '/*/facts.json'):
        try: j = json.load(open(f))
        except Exception: continue
        for v in j.get('views', []):
            if v.get('png'): out[v['png']] = v
    return out
new = views(S + '/closeout'); new.update(views(X + '/closeout-samples')); old = views(S + '/a3b/EP/base-facts')
def runs(v):
    return {(w['text'], i): w for i, w in enumerate(v.get('words', []))}
ok = bad = nofacts = 0; outside = []
for name, r in sorted(items):
    if r.get('state') != 'moved' or not name.lower().endswith(('.png', '.webp')): continue
    f = os.path.basename(name)
    if f not in new or f not in old: nofacts += 1; print('no facts', f); continue
    a, b = old[f], new[f]
    ra = {}; rb = {}
    for w in a.get('words', []): ra.setdefault(w['text'], []).append(w)
    for w in b.get('words', []): rb.setdefault(w['text'], []).append(w)
    moved = []; small = False
    for t in set(ra) | set(rb):
        A, B = ra.get(t, []), rb.get(t, [])
        if json.dumps([w['rects'] for w in A]) != json.dumps([w['rects'] for w in B]):
            for w in A + B:
                moved += w['rects']
                if str(w.get('weight')) != '800' and len(A) == len(B) == 1: small = True
    W = r['new_size'][0]; cands = [1.0, 2.0] + ([W / b['w']] if b.get('w') else []) + ([W / b['width']] if b.get('width') else [])
    best = None
    for s in cands:
        out = []
        for bx in r['boxes']:
            # the moved runs' boxes that meet this box (a headline's lines stand closer than the compare joins boxes: 24 px)
            near = [m for m in moved if m[0] * s - 30 < bx['x'] + bx['w'] and (m[0] + m[2]) * s + 30 > bx['x'] and m[1] * s - 30 < bx['y'] + bx['h'] and (m[1] + m[3]) * s + 30 > bx['y']]
            if not near: out.append(bx); continue
            x0 = min(m[0] for m in near) * s - 6; y0 = min(m[1] for m in near) * s - 6; x1 = max(m[0] + m[2] for m in near) * s + 6; y1 = max(m[1] + m[3] for m in near) * s + 6
            if not (bx['x'] >= x0 and bx['y'] >= y0 and bx['x'] + bx['w'] <= x1 and bx['y'] + bx['h'] <= y1): out.append(bx)
        if best is None or len(out) < len(best[1]): best = (s, out)
    if r.get('box_count', len(r['boxes'])) > len(r['boxes']): best = (best[0], best[1] + [{'note': 'more boxes than the report lists'}])
    if best[1]: bad += 1; outside.append((f, best[0], len(r['boxes']), best[1][:4]))
    else: ok += 1
    if small: print('a moved run that is not weight 800:', f)
print(f'pictures moved: {ok + bad + nofacts}; every changed box inside a moved display run: {ok}; with a box outside: {bad}; no facts for the view: {nofacts}')
for f, s, n, o in outside: print('OUTSIDE', f[9:], 'scale', round(s, 3), 'boxes', n, o)
