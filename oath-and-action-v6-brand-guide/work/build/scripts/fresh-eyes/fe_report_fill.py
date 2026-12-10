"""Fill the fresh-eyes elevation report from its template, the synthesis tables and a small values file (DR-458).

Usage, from the project folder:
  python3 -I work/build/scripts/fresh-eyes/fe_report_fill.py [values.json]

The template, fe_report_template.md, holds the main session's words. {{NAME}} marks take the tables fe_synthesis.py
writes and the values in fe_report_values.json (or the file named), so every count in the report is read from the
reviews. A mark with no value stops the run. Writes work/ledger/20261209_Fresh-Eyes-Elevation-Report.md.
"""
import json
import re
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).parent
# The creative director's cells print with three repairs the editor asked for (E-52, E-53, S-4); its own file stays as written.
PRINT_AS = (('with B30\u2019s floor written by type style', 'with C6\u2019s floor written by type style'), ("with B30's floor written by type style", "with C6's floor written by type style"),
            ('stands until Dustin answers B20', 'stands until you answer B20'), ('Same as the report', 'The first draft\u2019s figures stand'))
OUT = 'work/ledger/20261209_Fresh-Eyes-Elevation-Report.md'


def main():
    vals = json.load(open(sys.argv[1] if len(sys.argv) > 1 else HERE / 'fe_report_values.json', encoding='utf-8'))
    tmp = '/tmp/fe-tables.md'
    r = subprocess.run([sys.executable, '-I', str(HERE / 'fe_synthesis.py'), '--check', '--md', tmp], capture_output=True, text=True)
    print(r.stdout.strip())
    if r.returncode:
        sys.exit(r.stdout + r.stderr)
    counts = json.loads(re.search(r'outcomes (\{.*\})', r.stdout).group(1).replace("'", '"'))
    total = int(re.match(r'(\d+) findings', r.stdout).group(1))
    parts = re.split(r'\n?<!-- (\w+) -->\n', '\n' + open(tmp, encoding='utf-8').read())
    tables = {parts[i]: parts[i + 1].strip() for i in range(1, len(parts) - 1, 2)}
    b = tables['bundles'].splitlines()
    head = b[:2]
    vals['BUNDLES_B'] = '\n'.join(head + [l for l in b[2:] if l.startswith('| B')])
    vals['BUNDLES_C'] = '\n'.join(head + [l for l in b[2:] if l.startswith('| C')])
    for k in ('A', 'A2', 'G', 'D', 'X', 'H'):
        vals[k] = tables[k]
    vals.update({'TOTAL': str(total), 'NA': str(counts.get('A', 0)), 'NA2': str(counts.get('A2', 0)), 'NG': str(counts.get('G', 0)), 'NB': str(counts.get('B', 0)),
                 'NC': str(counts.get('C', 0)), 'ND': str(counts.get('D', 0)), 'NH': str(counts.get('H', 0)), 'NX': str(counts.get('X', 0))})
    # the scorecard: the main session's rows with the creative director's forecast (its file, when it exists)
    card = json.load(open(HERE / 'fe_scorecard.json', encoding='utf-8'))
    cdp = Path('work/handoffs/fresh-eyes/20261209_CD-Projected-Scores.json')
    cd = {i['item']: i for i in json.load(open(cdp, encoding='utf-8'))['items']} if cdp.exists() else {}
    # the creative director's second turn changed figures on sight of the drawings; its first file stays as written
    cdp2 = Path('work/handoffs/fresh-eyes/20261210_CD-Board-Scores.json')
    if cdp2.exists():
        for i in json.load(open(cdp2, encoding='utf-8')).get('forecast_items_changed', []):
            cd[i['item']] = i
    L = ['| Item | Today | The panel\u2019s reading | What raises each criterion | After the plan, by the creative director\u2019s forecast | Why a figure stays at 4, in the creative director\u2019s words |', '|---|---|---|---|---|---|']
    for r in card:
        c = cd.get(r['item'])
        after = ' '.join(str(c[k]) for k in ('craft', 'clarity', 'brand_fidelity', 'usefulness', 'evidence_honesty', 'accessibility')) if c else r['first_projection']
        note = (c or {}).get('note', '').rstrip('.')
        for a, z in PRINT_AS:
            note = note.replace(a, z)
        L.append(f'| {r["item"]} | {r["today"]} | {r["panel"]} | {r["raises"]} | {after} | {note or "The same as today"} |')
    vals['SCORECARD'] = '\n'.join(L)
    t = (HERE / 'fe_report_template.md').read_text(encoding='utf-8')
    missing = sorted({m for m in re.findall(r'\{\{(\w+)\}\}', t) if m not in vals})
    if missing:
        sys.exit('no value for: ' + ', '.join(missing))
    t = re.sub(r'\{\{(\w+)\}\}', lambda m: vals[m.group(1)], t)
    t = re.sub(r'\n{3,}', '\n\n', t)
    t = t.replace('\u2019', "'")  # one form of apostrophe across the report (the editor's S-1)
    Path(OUT).write_text(t, encoding='utf-8')
    dash = t.count('—')
    print(f'{OUT}: {len(t.encode("utf-8"))} bytes, {t.count(chr(10))} lines, em dashes {dash}')


if __name__ == '__main__':
    main()
