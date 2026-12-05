"""Chat 15, data lead (DV15-5, SO-24): the worked example's one data file proves its own arithmetic, and every figure the
editor's words modules and the chart specs print agrees with it.

Run from the project folder:  python3 -I <this>          exit 1 on any fault
"""
import csv, importlib.util, json, re, sys
from pathlib import Path

ROOT = Path.cwd()
faults, passes = [], []


def ok(cond, what):
    (passes if cond else faults).append(what)


def load(name):
    p = ROOT / 'work/build/scripts/phase-4' / f'{name}.py'
    sp = importlib.util.spec_from_file_location(name, p)
    m = importlib.util.module_from_spec(sp)
    sp.loader.exec_module(m)
    return m


rows = list(csv.DictReader(open(ROOT / 'work/build/data/illustrative-research-brief-01.csv', encoding='utf-8')))
by = {r['id']: r for r in rows}
part = lambda p: [r for r in rows if r['part'] == p]
v = lambda i: int(by[i]['value'])

# ---- the file's own arithmetic
alloc = [r for r in part('allocation') if r['name'] != 'Total']
ok(sum(int(r['value']) for r in alloc) == v('allocation-total') == 100, f"allocation: {' + '.join(r['value'] for r in alloc)} = {v('allocation-total')} = 100")
hh = part('household')
ok(v('household-income') - v('household-housing') - v('household-other-costs') == v('household-left-over') == 20,
   f"household: {v('household-income')} - {v('household-housing')} - {v('household-other-costs')} = {v('household-left-over')}")
ok(sum(int(r['change']) for r in hh if r['kind'] == 'step') + int(by['household-income']['change']) == int(by['household-left-over']['change']),
   'household flow: income plus each signed change equals what is left over')
ok(len(part('route_earlier')) == v('routes-earlier') == 5, f"earlier route: {len(part('route_earlier'))} step rows = {v('routes-earlier')} recorded = 5")
ok(len(part('route_now')) == v('routes-now') == 4, f"route now: {len(part('route_now'))} step rows = {v('routes-now')} recorded = 4")
ok(v('routes-earlier') - v('routes-now') == 1, 'the route now is one step shorter')
never = [r for r in part('route_earlier') if r['held'] == 'never held']
ok(len(never) == 1 and never[0]['name'] == 'Committee hearing', 'one step never held: the committee hearing')
ok(by['routes-earlier']['never_held'] == 'Step 3, the committee hearing', 'the cards name step 3 as never held')
for rid, route in (('routes-earlier', 'route_earlier'), ('routes-now', 'route_now')):
    want = '; '.join(f"{i} {r['name']}, {r['owner']}" + (', never held' if r['held'] == 'never held' else '') for i, r in enumerate(part(route), 1))
    ok(by[rid]['steps'] == want, f'{rid}: the cards’ step list equals the route’s step rows')
rail = {r['id']: r for r in part('rail')}
for rid, src in (('rail-units-service', 'allocation-total'), ('rail-units-public-hours', 'allocation-public-hours'),
                 ('rail-steps-now', 'routes-now'), ('rail-units-left', 'household-left-over')):
    ok(rail[rid]['value'] == by[src]['value'] == rail[rid]['figure'], f'{rid}: {rail[rid]["figure"]} equals {src}')
day = part('day')
svc = {r['block'] for r in day if r['owner'] == 'service'}
hhd = {r['block'] for r in day if r['owner'] == 'household'}
ok(not (svc & hhd), f'a day in hours: the service’s blocks {sorted(svc)} and the household’s {sorted(hhd)} share none')
tl = part('timeline')
ds = [r['date'] for r in tl]
ok(ds == sorted(ds), 'timeline: rows in date order')
ok(any(r['date'] == '2026-11-10' for r in tl), 'timeline: the council meets on November 10, 2026 (DR-358)')
ok(v('day-service-week-hours') == 5 * 2 * len(svc) == v('allocation-public-hours'), f"the service’s week: 5 weekdays x {2 * len(svc)} hours = {v('day-service-week-hours')} = the 40 units for public hours (the creative director’s note 9)")

# ---- the editor's words against the file
try:
    W24 = load('phase4_ch24_words')
    pages = W24.page_words('all')
    pages = pages if isinstance(pages, list) else list(pages.values())
    text = json.dumps(pages, ensure_ascii=False)
    for pg in pages:
        slug = pg.get('slug')
        if 'bars' in pg:
            got = {b['label']: b['value'] for b in pg['bars']}
            ok(got == {r['name']: int(r['value']) for r in alloc}, f'words, {slug}: the bars equal the allocation')
        if 'context_bars' in pg:
            got = {b['label']: b['value'] for b in pg['context_bars']}
            want = {by[i]['name']: v(i) for i in ('household-housing', 'household-other-costs', 'household-left-over')}
            ok(got == want, f'words, {slug}: the context bars equal the household')
        if 'counts' in pg:
            got = [c['figure'] for c in pg['counts']]
            ok(got == [by['routes-earlier']['value'], by['routes-now']['value']], f'words, {slug}: the counts {got} equal the routes')
        if 'figures' in pg:
            figs = [f['figure'] for f in pg['figures']]
            allowed = {r['figure'] for r in part('rail')} | {by[i]['value'] for i in by if by[i]['value'] != ''}
            ok(all(f in allowed for f in figs), f'words, {slug}: every figure {figs} is in the data file')
            if slug == 'summary':
                srcs = {'0': 'day-shared-hours', '40': 'allocation-public-hours', '3': 'meeting-speaker-minutes', '4': 'routes-now', '20': 'household-left-over', '100': 'allocation-total'}
                ok(all(f in srcs and by[srcs[f]]['value'] == f for f in figs), f'words, key findings: {figs} read from ' + ', '.join(srcs.get(f, '?') for f in figs))
        if slug in ('budget', 'household') and isinstance(pg.get('table'), dict) and 'rows' in pg['table']:
            tr = {a: b for a, b in pg['table']['rows']}
            tot = pg['table'].get('total')
            if slug in ('budget',):
                ok(tr == {r['name']: r['value'] for r in alloc} and tot == ['Total', by['allocation-total']['value']], f'words, {slug}: the table equals the allocation')
            if slug in ('household',):
                ok(tr == {by[i]['name']: by[i]['value'] for i in ('household-income', 'household-housing', 'household-other-costs')}
                   and tot == ['Left over', by['household-left-over']['value']], f'words, {slug}: the table equals the household')
    import datetime
    W = W24.chart_words
    ev = W('S110')['events']
    fmt = lambda d: datetime.date.fromisoformat(d).strftime('%B %-d, %Y')
    steps_tl = [r for r in tl if r['kind'] == 'step']
    # chat 15b: a no-break space is the typesetter's (DD15a-1.7.5, "7\u00a0p.m."), not another word, so it reads as a space here
    nb = lambda x: str(x).replace('\u00a0', ' ')
    ok([tuple(nb(x) for x in (e['date'], e['who'], e['text'])) for e in ev] == [(fmt(r['date']), r['owner'], r['name']) for r in steps_tl], 'words, timeline: every event’s date, who and words equal the data file’s rows (no-break spaces read as spaces)')
    brief = [r for r in tl if r['kind'] == 'brief_date']
    ok(len(brief) == 1 and fmt(brief[0]['date']) in json.dumps(W('S110'), ensure_ascii=False), 'words, timeline: the editor’s words name this brief’s date')
    c9 = W('S109')
    want = [[b, 'Yes' if f'{h:02d}' in svc else 'No', 'Yes' if f'{h:02d}' in hhd else 'No'] for h, b in zip(range(7, 23, 2), c9['blocks'])]
    # chat 15b (ST-13, Engineer P): the table totals hours since S109 went hour by hour; each block is two hours
    ok(c9['table']['rows'] == want and c9['table']['total'] == ['Hours', str(2 * len(svc)), str(2 * len(hhd))], 'words, day: the table’s Yes and No equal the data file’s blocks, its total their hours')
    ok('40 hours a week' in json.dumps(W24.page_words('day'), ensure_ascii=False), 'words, day: the page says 40 hours a week, the 40 units’ hours')
    # counts stated in words: "four recorded steps", "five steps" and the like must agree
    for m in re.finditer(r'\b(four|five|three) (recorded )?steps\b', text):
        n = {'three': 3, 'four': 4, 'five': 5}[m.group(1)]
        ok(n in (4, 5), f'words: "{m.group(0)}" names a count of the routes (4 or 5)')
except Exception as ex:  # the module may be mid-edit
    faults.append(f'words module could not be read: {ex!r}')

# ---- the specs read the file
for sid in ('s99', 's100', 's101', 's102', 's103', 's104', 's105', 's108', 's109', 's110'):
    s = json.loads((ROOT / f'work/build/chart-kit/specs/{sid}.json').read_text())
    ok(s['dataset'] == 'illustrative-research-brief-01' and s.get('illustrative') == 'Illustrative data' and s['evidence'] == 'illustration',
       f'{sid.upper()}: reads the one file, labeled Illustrative data, evidence Illustration')

for p in passes:
    print('PASS', p)
for f in faults:
    print('FAULT', f)
print(f'{len(passes)} passed, {len(faults)} faults')
sys.exit(1 if faults else 0)
