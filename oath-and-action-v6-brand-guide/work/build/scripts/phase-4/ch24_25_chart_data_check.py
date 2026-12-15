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
# Apply 3 (FE4-10): her paid hours, and what unpaid time off costs in the household's own units. The cost is computed here
# and never stored; `cost_of(hours)` is what the words below are read against
paid = v('work-paid-hours')
ok(by['work-paid-hours']['part'] == 'work' and len(part('work')) == 1, 'her paid hours: one row, in a part of its own that no chart reads')
ok(paid > 0 and 'her pay is her household’s 100 units' in by['work-paid-hours']['name'] and v('household-income') == 100,
   f'her paid hours: {paid} hours in the month, and the row says her pay is the household’s {v("household-income")} units')
cost_of = lambda hours: hours * v('household-income') / paid
ok(cost_of(2) == 1 and cost_of(2) <= v('household-left-over'),
   f"two hours of unpaid time off: 2 x {v('household-income')} / {paid} = {cost_of(2):g} unit, a whole unit, of the {v('household-left-over')} left over")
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
    # Apply 3 (FE8-04, FE4-01): the six steps S110 draws carry the editor's six list lines in `short`, in date order, and
    # the page's own copy of the list (`timeline.list`) gives the same dates and the same lines, so page 13 may read either
    s110 = json.loads((ROOT / 'work/build/chart-kit/specs/s110.json').read_text())
    out = set(s110['where']['id']['not'])
    drawn = [r for r in steps_tl if r['id'] not in out]
    ok(len(drawn) == 6 and [r['short'] for r in drawn] == list(W('S110')['short']), 'words, timeline: the six drawn rows’ short words equal the editor’s six list lines, in date order')
    pl = W24.page_words('timeline').get('list')
    if pl is not None:
        ok([(fmt(r['date']), r['short']) for r in drawn] == [(e['date'], e['text']) for e in pl], 'words, timeline: the page’s list gives each drawn row’s date and its short words')
    ok(all(r['short'].endswith('.') for r in drawn), 'timeline: each of the six list lines closes with its own full stop, since the page adds none')
    ok(s110['labels'].get('listed') is True and s110['encode']['label'] == 'short' and s110['encode']['date'] == 'date', 'S110: listed, with the list’s words in short and its dates in date')
    brief = [r for r in tl if r['kind'] == 'brief_date']
    ok(len(brief) == 1 and fmt(brief[0]['date']) in json.dumps(W('S110'), ensure_ascii=False), 'words, timeline: the editor’s words name this brief’s date')
    c9 = W('S109')
    want = [[b, 'Yes' if f'{h:02d}' in svc else 'No', 'Yes' if f'{h:02d}' in hhd else 'No'] for h, b in zip(range(7, 23, 2), c9['blocks'])]
    # chat 15b (ST-13, Engineer P): the table totals hours since S109 went hour by hour; each block is two hours
    ok(c9['table']['rows'] == want and c9['table']['total'] == ['Hours', str(2 * len(svc)), str(2 * len(hhd))], 'words, day: the table’s Yes and No equal the data file’s blocks, its total their hours')
    ok('40 hours a week' in json.dumps(W24.page_words('day'), ensure_ascii=False), 'words, day: the page says 40 hours a week, the 40 units’ hours')
    # Apply 3 (FE4-10): wherever the brief's words say what some hours cost her, in units of the household's 100, the figure
    # is the file's: "Two hours cost her one of the 20 units" reads as hours 2, cost 1, of 20. With "about" the stated figure
    # is the computed one rounded to a whole unit; without it the two are equal
    NUM = {'one': 1, 'two': 2, 'three': 3, 'four': 4, 'five': 5, 'six': 6, 'eight': 8, 'ten': 10}
    num = lambda w: NUM.get(w.lower(), int(w) if w.isdigit() else None)
    said = list(re.finditer(r'\b(\w+) hours? (?:off |of unpaid time off |away )?costs? (?:her|Maria T\.|the household) (about |around |nearly )?(\w+) of the (\d+) units', nb(text), flags=re.I))
    for m in said:
        h, c, of = num(m.group(1)), num(m.group(3)), int(m.group(4))
        fits = h is not None and c is not None and (abs(cost_of(h) - c) < 0.5 if m.group(2) else cost_of(h) == c)
        ok(fits and of == v('household-left-over'), f'words: "{m.group(0)}" equals the data file’s {h} x {v("household-income")} / {paid} = {cost_of(h) if h else "?"} of its {v("household-left-over")} units left over')
    COST_SENTENCES = len(said)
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

# ---- Apply 3 (FE11-18): S106's reading guide gives the comparison both ways, and each count is the derived file's
try:
    cnt = {r['primary_type']: int(r['states']) for r in csv.DictReader(open(ROOT / 'work/build/data/eac-primary-types-2026-counts.csv', encoding='utf-8'))}
    s106 = json.loads((ROOT / 'work/build/chart-kit/specs/s106.json').read_text())
    g = s106['reading_guide']
    W25 = load('phase4_ch25_words')
    ok(g == W25.PIECES['P01']['back']['reading_guide'], 'S106: the spec’s reading guide is the explainer’s, word for word')
    m = re.search(r'Open primaries, [^.]*?hold (\d+) states, and closed and partially closed primaries hold (\d+) between them', g)
    ok(bool(m) and int(m.group(1)) == cnt['Open'] and int(m.group(2)) == cnt['Closed'] + cnt['Partially closed'],
       f"S106: the guide’s two counts equal the derived file’s: open {cnt['Open']}; closed {cnt['Closed']} and partially closed {cnt['Partially closed']}, {cnt['Closed'] + cnt['Partially closed']} between them")
    ok(sum(cnt.values()) == 50, 'S106: the six counts sum to 50 states')
except Exception as ex:
    faults.append(f'S106’s guide could not be read against its counts: {ex!r}')

# Apply 3: the brief states the cost once the editor's sentence is in (page 7's intro); until then this prints as a note,
# since the row can land before the words do. REQUIRE_COST turns it into a fault
REQUIRE_COST = True   # the editor's sentence landed by 21:28 UTC on December 15, 2026 (page 7's intro)
if 'COST_SENTENCES' in dir() and COST_SENTENCES == 0:
    if REQUIRE_COST:
        faults.append('words: no sentence says what two hours cost her in units (FE4-10); the data file holds her paid hours for it')
    else:
        print('NOTE  no sentence in the words module says yet what some hours cost her in units (FE4-10)')
for p in passes:
    print('PASS', p)
for f in faults:
    print('FAULT', f)
print(f'{len(passes)} passed, {len(faults)} faults')
sys.exit(1 if faults else 0)
