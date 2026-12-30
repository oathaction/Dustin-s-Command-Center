"""EP: every value the kit writes beside its drawings (plates, the exports' manifest, a chapter's files), tree against base.
  python3 -I values_proof.py BASE_DIR NEW_DIR [glob ...]
A string that differs must be the base's string once B26's spans are taken out (drawn markup). Anything else prints, with
its path: a word cut by a span in an alt, a label or a word list shows here. Keys that are the build's own record (inputs,
written, hashes, bytes, the atlas test's time) are left out."""
import json, sys, re, glob, os
SP = re.compile(r'<span style="letter-spacing:(?:0|-?[\d.]+em)">([^<])</span>')
SKIP = {'inputs', 'written', 'sha256', 'bytes', 'ran', 'hash', 'built', 'frame_bytes', 'html_bytes'}
base, new = sys.argv[1], sys.argv[2]; pats = sys.argv[3:] or ['*.json']
bad = 0; marked = 0; same = 0; files = 0
def walk(a, b, path, f):
    global bad, marked, same
    if isinstance(a, dict) and isinstance(b, dict):
        for k in sorted(set(a) | set(b)):
            if k in SKIP: continue
            if k not in a or k not in b: bad += 1; print(f'{f} {path}/{k}: in one alone'); continue
            walk(a[k], b[k], f'{path}/{k}', f)
    elif isinstance(a, list) and isinstance(b, list):
        if len(a) != len(b): bad += 1; print(f'{f} {path}: {len(a)} items before, {len(b)} now')
        for i, (x, y) in enumerate(zip(a, b)): walk(x, y, f'{path}[{i}]', f)
    elif isinstance(a, str) and isinstance(b, str):
        if a == b: same += 1
        elif SP.sub(r'\1', b) == a: marked += 1
        else:
            u = SP.sub(r'\1', b); i = next((i for i, (p, q) in enumerate(zip(a, u)) if p != q), min(len(a), len(u)))
            bad += 1; print(f'{f} {path}: {a[max(0, i - 40):i + 50]!r} | {u[max(0, i - 40):i + 50]!r}')
    elif a != b:
        if isinstance(a, (int, float)) and isinstance(b, (int, float)) and not isinstance(a, bool): return   # a measure (a width, a count of bytes)
        bad += 1; print(f'{f} {path}: {str(a)[:60]!r} | {str(b)[:60]!r}')
for pat in pats:
    for p in sorted(glob.glob(os.path.join(new, pat))):
        f = os.path.basename(p); o = os.path.join(base, f)
        if not os.path.exists(o): print('new file', f); continue
        files += 1
        if f.endswith('.json'): walk(json.load(open(o, encoding='utf8')), json.load(open(p, encoding='utf8')), '', f)
        else:
            a, b = open(o, encoding='utf8').read(), open(p, encoding='utf8').read()
            if a == b: same += 1
            elif SP.sub(r'\1', b) == a: marked += 1
            else: bad += 1; print(f'{f}: differs beyond its spans')
print(f'{files} files: {same} values the same, {marked} the same once the spans are out, {bad} that differ otherwise')
sys.exit(1 if bad else 0)
