"""Read the fresh-eyes panel's review files: check each for the return form and gather every finding (DR-458).

Usage, from the project folder:
  python3 -I work/build/scripts/fresh-eyes/fe_findings.py [--out JSON] [--md FILE]

Each review is work/handoffs/fresh-eyes/*_FE<n>-*-Review.md. The return form (the brief, section 2.5) asks for six
sections in order and a findings table of nine columns. This script reports, for each file, the sections it finds, the
findings rows it can read, and every row that breaks the form (a wrong column count, an ID out of series, a class or a
priority it cannot place). --out writes every finding as JSON for the synthesis; --md writes one merged table.
FE13's second table, the register's triage, is read into "triage".
"""
import argparse
import glob
import json
import re
from pathlib import Path

DIR = 'work/handoffs/fresh-eyes'
SECTIONS = [('first', r'first impressions'), ('scores', r'scores'), ('findings', r'findings'), ('moves', r'three moves'),
            ('leave', r'leave alone'), ('tested', r'tested')]


def cells(line):
    return [c.strip() for c in line.strip().strip('|').split('|')]


def klass(s):
    """The class a cell names first; a cell that names two ("inside scope for the caption; approved work for the frames") is 'mixed'."""
    t = s.lower()
    pos = {}
    for name, keys in (('locked identity', ('locked identity',)), ('approved work', ('approved work',)), ('inside scope', ('inside scope', 'inside approved scope'))):
        hits = [t.find(k) for k in keys if t.find(k) >= 0]
        if hits:
            pos[name] = min(hits)
    if not pos:
        return None
    first = min(pos, key=pos.get)
    return first if len(pos) == 1 else f'mixed, {first} first'


def priority(s):
    t = s.lower()
    for p in ('transformative', 'high', 'polish'):
        if p in t:
            return p
    return None


def read(path):
    text = Path(path).read_text(encoding='utf-8')
    who = re.search(r'_(FE\d+)-', path).group(1)
    heads = [(m.start(), m.group(2).strip()) for m in re.finditer(r'^(#{1,3})\s+(.+)$', text, re.M)]
    found = {}
    for key, rx in SECTIONS:
        for pos, h in heads:
            if re.search(rx, h, re.I) and key not in found:
                found[key] = pos
    out = {'who': who, 'file': path, 'bytes': len(text.encode('utf-8')), 'sections': sorted(found, key=found.get), 'missing': [k for k, _ in SECTIONS if k not in found],
           'findings': [], 'faults': [], 'triage': []}
    for line in text.splitlines():
        if not line.startswith('|') or re.match(r'^\|\s*-', line):
            continue
        c = cells(line)
        if re.match(rf'^{who}-\d+$', c[0].strip('`* ')):
            if len(c) != 9:
                out['faults'].append(f'{c[0]}: {len(c)} columns, not 9')
                continue
            f = dict(zip(['id', 'where', 'meets', 'elevation', 'criteria', 'evidence', 'class_text', 'cost', 'priority_text'], c))
            f['id'] = f['id'].strip('`* ')
            f['who'] = who
            f['class'] = klass(f['class_text'])
            f['priority'] = priority(f['priority_text'])
            if not f['class']:
                out['faults'].append(f'{f["id"]}: class not read from "{f["class_text"][:40]}"')
            if not f['priority']:
                out['faults'].append(f'{f["id"]}: priority not read from "{f["priority_text"][:40]}"')
            out['findings'].append(f)
        elif who == 'FE13' and len(c) == 6 and c[0] not in ('Code',) and not c[0].startswith('FE13-'):
            out['triage'].append(dict(zip(['code', 'line', 'what', 'outcome', 'proof', 'number'], c)))
    ids = [f['id'] for f in out['findings']]
    dup = sorted({i for i in ids if ids.count(i) > 1})
    if dup:
        out['faults'].append('repeated ids: ' + ', '.join(dup))
    for bad in re.findall(r'—', text):
        out['faults'].append('an em dash in the file')
        break
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--out')
    ap.add_argument('--md')
    ap.add_argument('--compact', help='write a short table for the synthesis: ID, where, the elevation, criteria, class, cost, priority, each cell cut')
    a = ap.parse_args()
    files = sorted(glob.glob(f'{DIR}/*_FE*-Review.md'), key=lambda p: int(re.search(r'_FE(\d+)-', p).group(1)))
    allf, reviews = [], []
    for p in files:
        r = read(p)
        reviews.append(r)
        allf += r['findings']
        by_p = {k: sum(1 for f in r['findings'] if f['priority'] == k) for k in ('transformative', 'high', 'polish')}
        by_c = {}
        for f in r['findings']:
            by_c[f['class']] = by_c.get(f['class'], 0) + 1
        print(f'{r["who"]:5s} {r["bytes"]:7d} bytes  findings {len(r["findings"]):3d}  {by_p}  {by_c}' + (f'  triage rows {len(r["triage"])}' if r['triage'] else ''))
        if r['missing']:
            print(f'      missing sections: {", ".join(r["missing"])}')
        for x in r['faults']:
            print(f'      fault: {x}')
    print(f'{len(files)} reviews, {len(allf)} findings')
    if a.out:
        json.dump({'reviews': [{k: v for k, v in r.items() if k != 'findings'} for r in reviews], 'findings': allf}, open(a.out, 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
    if a.compact:
        def cut(s, n):
            return s if len(s) <= n else s[:n - 1] + '…'
        L = []
        for r in reviews:
            L += ['', f'## {r["who"]} ({len(r["findings"])} findings)', '', '| ID | Where | The elevation | Criteria | Class | Cost | Priority |', '|---|---|---|---|---|---|---|']
            L += ['| ' + ' | '.join([f['id'], cut(f['where'], 140), cut(f['elevation'], 420), cut(f['criteria'], 70), cut(f['class_text'], 60), cut(f['cost'], 80), f['priority'] or f['priority_text']]) + ' |' for f in r['findings']]
        Path(a.compact).write_text('\n'.join(L) + '\n', encoding='utf-8')
    if a.md:
        L = ['| ID | Where | What a first-time viewer meets | The elevation | Criteria | Evidence | Class | Cost | Priority |', '|---|---|---|---|---|---|---|---|---|']
        L += ['| ' + ' | '.join(f[k] for k in ('id', 'where', 'meets', 'elevation', 'criteria', 'evidence', 'class_text', 'cost', 'priority_text')) + ' |' for f in allf]
        Path(a.md).write_text('\n'.join(L) + '\n', encoding='utf-8')


if __name__ == '__main__':
    main()
