"""Chat 15, data lead: writes the worked example's one data file (DV15-5, DV15a-10), the EAC's 50 rows, the six counts
derived from them (DV15a-11, DV15a-15) and the explainer's invented bill actions (DV15a-14) into work/build/data/.
Apply 3 (FE4-10, FE4-01, FE8-04): the worked example gains one row, the hours Maria T. is paid for in a month, and the
timeline's `short` words become the six list lines page 13 sets under its axis.

Run from the project folder:  python3 -I <this> <path to Primary_Types_and_Laws_by_State.xlsx>
"""
import csv, hashlib, io, json, sys
from pathlib import Path

ROOT = Path.cwd()
OUT = ROOT / 'work/build/data'
assert (OUT / 'illustrative-benefit-cliff.meta.json').exists(), 'run from the project folder'


def write_csv(name, cols, rows):
    buf = io.StringIO()
    w = csv.writer(buf, lineterminator='\n')
    w.writerow(cols)
    for r in rows:
        w.writerow(['' if r.get(c) is None else r.get(c) for c in cols])
    (OUT / f'{name}.csv').write_text(buf.getvalue(), encoding='utf-8')


def write_meta(name, meta):
    (OUT / f'{name}.meta.json').write_text(json.dumps(meta, indent=1, ensure_ascii=False) + '\n', encoding='utf-8')


# ------------------------------------------------------------------------------------------------ the worked example
RB = 'illustrative-research-brief-01'
RB_COLS = {
    'id': ('id', 'the row’s key, unique in the file'),
    'part': ('category', 'the chart or page part the row feeds: rail, allocation, route_earlier, route_now, routes, household, timeline, day, hours, day_week, meeting or work'),
    'key': ('integer', 'the row’s order within its part; in part hours, the hour it starts on a 24-hour clock'),
    'name': ('text', 'the row’s printed name: a use of the budget, a step, a route or a line of the household’s period'),
    'value': ('integer', 'the row’s count: units of the service’s 100, units of the household’s 100, a route’s recorded steps, hours in a block of the day or a week, a speaker’s minutes at the meeting, or the hours of paid work in the household’s month'),
    'figure': ('text', 'the summary rail’s figure as printed (part rail only)'),
    'caption': ('text', 'the summary rail’s caption as printed (part rail only)'),
    'path': ('category', 'main for a step on the route (parts route_now and route_earlier)'),
    'level': ('text', 'the lane of the step’s owner in the route drawing: resident, clerk, committee, council or council_office'),
    'owner': ('text', 'who acts at the step, as the cards print it; who acts at a timeline step; service or household for the day’s rows'),
    'who': ('text', 'what happens at the step, naming who acts and who owns the next step'),
    'public_part': ('text', 'where the public can take part at the step, if it can'),
    'public_detail': ('text', 'the public part’s words after its run-in, "You can take part", as the route drawing prints them under it'),
    'held': ('category', 'held, or never held, for a recorded step'),
    'steps': ('text', 'a route’s steps in order with who acts, as the cards print them (part routes only)'),
    'never_held': ('text', 'a route’s steps that were never held, as the cards print them (part routes only)'),
    'change': ('integer', 'the household’s flow (part household): income and what is left over as levels, each cost as a negative change'),
    'kind': ('category', 'total for a level in the household’s flow, step for a change; in the timeline, step for a dated step and brief_date for this brief’s own date'),
    'date': ('date', 'the date of a step in the decision’s timeline (part timeline)'),
    'short': ('text', 'a timeline step’s short words (part timeline): for the six steps S110 draws, the line page 13 lists under the axis after the step’s number and date, which the phone drawing prints too'),
    'block': ('category', 'the two-hour block of a weekday a row marks, by its first hour on a 24-hour clock: 07 to 21 (part day)'),
    'state': ('category', 'yes where the row holds in that block: the service is open, or the household is free (part day); no block is both'),
}

route_earlier = [
    ('Question filed', 'resident', 'resident', 'held'),
    ('Sent to a committee', 'clerk', 'town clerk', 'held'),
    ('Committee hearing', 'committee', 'committee', 'never held'),
    ('Council meeting', 'council', 'council', 'held'),
    ('Decision published', 'council_office', 'council office', 'held'),
]
route_now = [
    ('Question filed', 'resident', 'resident', 'The resident sends the clerk a question about the hours.', None),
    ('On the agenda', 'clerk', 'town clerk', 'The town clerk puts the question on the council’s agenda.',
     'You can take part: ask the clerk for a place on the agenda.'),
    ('Council meeting', 'council', 'council', 'The council weighs the question and the evidence at a public meeting, then sends its decision to the council office.',
     'You can take part: speak during public comment, which opens the meeting.'),
    ('Decision published', 'council_office', 'council office', 'The council office publishes the decision with its reasons.', None),
]
allocation = [('Public hours', 40), ('Facilities', 35), ('Access', 25)]
household = [('Housing', 35), ('Other costs', 45)]

rows = []
alloc_total = sum(v for _, v in allocation)
income = 100
left = income - sum(v for _, v in household)


def step_list(route, with_held):
    out = []
    for i, r in enumerate(route, 1):
        s = f'{i} {r[0]}, {r[2]}'
        if with_held and r[3] == 'never held':
            s += ', never held'
        out.append(s)
    return '; '.join(out)


rail = [
    ('units-service', 'Units for the service', alloc_total, 'units for the service'),
    ('units-public-hours', 'Units for public hours', dict(allocation)['Public hours'], 'units for public hours'),
    ('steps-now', 'Steps from question to published answer', len(route_now), 'steps from question to published answer'),
    ('units-left', 'Units a household has left after the bills', left, 'units a household has left after the bills'),
]
for i, (slug, name, v, cap) in enumerate(rail, 1):
    rows.append(dict(id=f'rail-{slug}', part='rail', key=i, name=name, value=v, figure=str(v), caption=cap))
for i, (name, v) in enumerate(allocation, 1):
    rows.append(dict(id='allocation-' + name.lower().replace(' ', '-'), part='allocation', key=i, name=name, value=v))
rows.append(dict(id='allocation-total', part='allocation', key=len(allocation) + 1, name='Total', value=alloc_total))
for i, (name, lane, owner, held) in enumerate(route_earlier, 1):
    rows.append(dict(id=f'route-earlier-{i}', part='route_earlier', key=i, name=name, path='main', level=lane, owner=owner, held=held))
for i, (name, lane, owner, who, pub) in enumerate(route_now, 1):
    run_in, detail = (pub.split(': ', 1) if pub else (None, None))
    rows.append(dict(id=f'route-now-{i}', part='route_now', key=i, name=name, path='main', level=lane, owner=owner, who=who,
                     public_part=pub, public_detail=(detail[0].upper() + detail[1:]) if detail else None, held='held'))
never = [f'Step {i}, the {r[0][0].lower() + r[0][1:]}' for i, r in enumerate(route_earlier, 1) if r[3] == 'never held']
rows.append(dict(id='routes-earlier', part='routes', key=1, name='The earlier route', value=len(route_earlier),
                 steps=step_list(route_earlier, True), never_held='; '.join(never) or 'None'))
rows.append(dict(id='routes-now', part='routes', key=2, name='The route now', value=len(route_now),
                 steps=step_list([(a, b, c, 'held') for a, b, c, _, _ in route_now], False), never_held='None'))
rows.append(dict(id='household-income', part='household', key=1, name='Income', value=income, change=income, kind='total'))
for i, (name, v) in enumerate(household, 2):
    rows.append(dict(id='household-' + name.lower().replace(' ', '-'), part='household', key=i, name=name, value=v, change=-v, kind='step'))
rows.append(dict(id='household-left-over', part='household', key=len(household) + 2, name='Left over', value=left, change=left, kind='total'))

# the decision in time (DV15-10, taken by the editor at 01:40 UTC with the budget's date moved; invented): (date, who, words, kind)
timeline = [   # (date, who, the editor's sentence, the drawing's short words (proposed), kind)
    ('2025-12-09', 'Council', 'The council adopts the town’s budget for fiscal 2026, with 100 units for the service and 40 of them for public hours.', 'The council adopts the fiscal 2026 budget', 'step'),
    ('2026-03-03', 'Town clerk', 'The town clerk revises the public comment procedure, and the route from a question to an answer drops from five steps to four.', 'The clerk revises the route, five steps to four', 'step'),
    ('2026-09-15', 'Resident', 'The resident sends the town clerk her question about the hours.', 'The resident sends her question', 'step'),
    ('2026-10-13', 'Town clerk', 'The town clerk puts the question on the council’s agenda for November 10.', 'The clerk puts it on the agenda', 'step'),
    ('2026-10-26', 'Oath & Action', 'We publish this brief and ask the town for the service’s counter log.', 'We publish this brief', 'step'),
    ('2026-10-26', 'Oath & Action', 'This brief', 'This brief', 'brief_date'),
    ('2026-11-10', 'Council', 'The council meets at 7 p.m. Public comment opens the meeting, and the question is on the agenda.', 'The council meets; public comment at 7\u00a0p.m.', 'step'),
    ('2027-01-12', 'Oath & Action', 'We report what the council decided and what the counter log shows.', 'We report what the council decided', 'step'),
]
# Apply 3 (FE4-01, FE8-04; DV15-4, every word a chart prints is the editor's): each dated step's sentence is the words
# module's own (`timeline.events`, matched by date), and the six steps S110 draws take the editor's six list lines
# (`CHARTS['S110']['short']`, in date order), which page 13 sets under the axis. The tuples above keep the dates, who acts
# and the two rows no list prints (the brief's own step and its date line)
import datetime, importlib.util  # noqa: E402
_sp = importlib.util.spec_from_file_location('w24', ROOT / 'work/build/scripts/phase-4/phase4_ch24_words.py')
W24 = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(W24)
_ev = {e['date']: e for e in W24.page_words('timeline')['events']}
_lines = list(W24.chart_words('S110')['short'])
NOT_DRAWN = {5}   # timeline-5, "We publish this brief": S110's `where` leaves it out, since the brief's date line marks it
_drawn = [i for i, t in enumerate(timeline, 1) if t[4] == 'step' and i not in NOT_DRAWN]
assert len(_lines) == len(_drawn) == 6, (len(_lines), _drawn)
for i, (d, who, words, short, kind) in enumerate(timeline, 1):
    if kind == 'step':
        e = _ev[datetime.date.fromisoformat(d).strftime('%B %-d, %Y')]
        assert e['who'] == who, (d, e['who'], who)
        words = e['text']
        if i in _drawn:
            short = _lines[_drawn.index(i)]
    rows.append(dict(id=f'timeline-{i}', part='timeline', key=i, name=words, short=short, date=d, owner=who, kind=kind))

# a day in hours (DV15-10, taken by the editor; the creative director's note 9 ties the hours to the 40 units): the service
# open 9 a.m. to 5 p.m. on a weekday, 40 hours over five weekdays; the household free 7 to 9 p.m.
SERVICE_OPEN = (9, 17)
HOUSEHOLD_FREE = (19, 21)
BLOCKS = list(range(7, 23, 2))
day_rows = []
for lane, label, (a, b) in (('service', 'The service is open', SERVICE_OPEN), ('household', 'The household is free', HOUSEHOLD_FREE)):
    for h in BLOCKS:
        if a <= h and h + 2 <= b:
            day_rows.append(dict(id=f'day-{lane}-{h:02d}', part='day', key=h, name=label, owner=lane, block=f'{h:02d}', state='yes', value=2))
shared = {r['block'] for r in day_rows if r['owner'] == 'service'} & {r['block'] for r in day_rows if r['owner'] == 'household'}
assert not shared, shared
rows.extend(day_rows)
# the same day hour by hour (the creative director's change 4): one row an hour each lane holds, for the unit chart on one clock
for lane, (a, b) in (('service', SERVICE_OPEN), ('household', HOUSEHOLD_FREE)):
    for h in range(a, b):
        rows.append(dict(id=f'hours-{lane}-{h:02d}', part='hours', key=h, name='The service is open' if lane == 'service' else 'The household is free',
                         owner=lane, value=1))
week_hours = 5 * (SERVICE_OPEN[1] - SERVICE_OPEN[0])
rows.append(dict(id='day-service-week-hours', part='day_week', key=1, name='Hours a week the service is open, Monday to Friday', value=week_hours))
assert week_hours == dict(allocation)['Public hours'] == 40
shared_hours = 2 * len(shared)
rows.append(dict(id='day-shared-hours', part='day_week', key=2, name='Hours in a weekday when the service is open and the household is free', value=shared_hours))
assert shared_hours == 0
# the meeting (page 16; the editor's words, invented): each speaker's time at public comment
rows.append(dict(id='week-shared-hours', part='day_week', key=3, name='Hours a week when the service is open and the household is free', value=5 * shared_hours))
rows.append(dict(id='meeting-speaker-minutes', part='meeting', key=1, name='Minutes each speaker has at public comment on November 10, 2026', value=3))
# her paid hours (Apply 3, FE4-10; invented, set by the data visualization lead): Maria T. is paid by the hour, and her pay
# is her household's whole income of 100 units, so the file can say what unpaid time off costs in the household's own units.
# The cost is computed here and in the data check and is never stored: one paid hour brings in income / PAID_HOURS units,
# and the two hours of a visit cost VISIT_HOURS times that. The row sits in a part of its own, so no chart's `where` reads it
PAID_HOURS = 200
VISIT_HOURS = 2   # page 7's "two hours" (the editor's words; the data check reads the page's own number)
unit_per_hour = income / PAID_HOURS
visit_cost = VISIT_HOURS * unit_per_hour
assert visit_cost == 1 and visit_cost == int(visit_cost) and visit_cost <= left, visit_cost
rows.append(dict(id='work-paid-hours', part='work', key=1,
                 name='Hours a month Maria T. is paid for, by the hour; her pay is her household’s 100 units', value=PAID_HOURS))

write_csv(RB, list(RB_COLS), rows)

# the editor's source line for each page whose chart reads a part (DV15-4): the variants follow the words module, except
# where a line leaves out a year its chart draws, which the kit fails (the timeline keeps mine until the editor's names them)
EDITOR_LINES = {}
for part_, slug in (('route_now', 'route'), ('allocation', 'budget'), ('routes', 'revised_route'), ('day', 'day'), ('timeline', 'timeline'), ('household', 'household')):
    ln = W24.page_words(slug).get('source_line')
    if ln and ln.startswith('Source: '):
        EDITOR_LINES[part_] = ln

RB_LINE = ('Source: Oath & Action, Research brief 01’s worked example: an invented town’s budget for one public service, '
           'its clerk’s procedure before and after a revision in March 2026, and one household’s month. '
           'Every figure, place, record and date is invented for this example.')
write_meta(RB, {
    'file': f'{RB}.csv',
    'kind': 'illustrative',
    'publisher': 'Oath & Action (invented values)',
    'title_or_table': 'Research brief 01’s worked example: the service’s 100 units, the two routes from a question to a published answer, one household’s period and the summary’s four figures',
    'table_id': 'none: invented for Research brief 01 by chat 15a (V5’s worked example, DR-353) and set in one file by chat 15’s data lead (DV15a-10, DV15-5)',
    'url': [],
    'observation_period': 'One invented fiscal year, fiscal 2026, January to December 2026; one invented month for the household; invented dates from December 9, 2025 to January 12, 2027; one invented weekday',
    'geography': 'An invented town, unnamed',
    'universe_or_base': 'One public service’s budget of 100 units; the town clerk’s public comment procedure; one invented household; the dated steps of one decision; one weekday’s hours; the hours one resident is paid for in a month',
    'unit': 'units: each one percent of the service’s 100 (allocation) or of the household’s 100 (household); steps for the routes; hours for the day and for her paid work',
    'date_retrieved': '2026-12-05',
    'vintage': 'Invented December 1, 2026 (chat 15a’s words) and written to this file December 5, 2026; the row for her paid hours invented and added December 15, 2026',
    'qualification': 'Every value is invented to show how a research brief reads; no real town, service, procedure or household is shown. '
                     'The parts agree by construction: the allocation’s three uses sum to its total of 100, the household’s housing, other costs and what is left sum to its income of 100, '
                     'the route now has four recorded steps and the earlier route five, one of them never held, the summary rail’s four figures equal the parts they name, '
                     'and in the invented weekday the service’s open hours (9 a.m. to 5 p.m., 40 hours over five weekdays, which the 40 units for public hours buy) and the household’s free hours (7 to 9 p.m.) share no block. '
                     f'Maria T. is paid by the hour for {PAID_HOURS} hours in the month, and her pay is her household’s whole income of {income} units, '
                     f'so two hours of unpaid time off cost {VISIT_HOURS} times {income} divided by {PAID_HOURS}, which is {int(visit_cost)} of the {left} units left after the bills. '
                     'Dates after October 26, 2026, the brief’s own date, are scheduled, not done',
    'columns': {c: {'type': t, 'description': d} for c, (t, d) in RB_COLS.items()},
    'printed_source_line': RB_LINE,
    'source_line_variants': {k: EDITOR_LINES.get(k, v) if (k != 'timeline' or ('2025' in EDITOR_LINES.get(k, '') and '2027' in EDITOR_LINES.get(k, ''))) else v for k, v in {
        'rail': 'Source: pages 6, 7 and 9 of this brief, which name their invented records.',
        'route_now': 'Source: Town clerk, public comment procedure, section 3.',
        'allocation': 'Source: Town budget, table 4.',
        'routes': 'Source: Town clerk, public comment procedure, section 3, before and after its March 2026 revision.',
        'timeline': 'Source: Town budget for fiscal 2026, adopted December 9, 2025; Town clerk, public comment procedure, section 3; Council agenda for November 10, 2026; our plan for the follow-up, January 2027.',
        'day': 'Source: Town website, the service’s posted hours, October 2026; the household’s work schedules, October 2026.',
        'household': RB_LINE,
    }.items()},
    'ledger_row': 'none: invented data (DR-353, DR-360), told to the research lead through the data lead’s chat 15 notes',
    'domain': 'D04',
    'states': [],
    'notes': [
        'Written by chat 15’s data lead (make_data.py in the data lead’s scratch), from chat 15a’s words (20261201_Chapter-24-25-Words.md, R03, R06 to R09) and DV15a-10',
        'Every report chart reads this file with where: {"part": ...}; specs S99 to S105, and the 20-page edition’s added charts',
        'The source line variants are the editor’s words for each page’s source line (R03.22, R06.23, R07.15, R08.26), each naming an invented record; the household has none of its own',
        'Apply 3 (FE4-10): the row work-paid-hours, in a part of its own that no chart reads. The data visualization lead set the figure; the cost of two hours is computed by the script and the data check and is not stored as a row. Her work schedule, October 2026, the record page 7’s source line names, is the invented record it comes from',
    ],
})

# ------------------------------------------------------------------------------------------------ the EAC's 50 rows
xlsx = Path(sys.argv[1])
import openpyxl  # noqa: E402
wb = openpyxl.load_workbook(xlsx, read_only=True, data_only=True)
ws = wb.worksheets[0]
raw = list(ws.iter_rows(values_only=True))
assert raw[0] == ('State', 'Primary Type', 'Citation'), raw[0]
clean = lambda s: ' '.join(str(s).replace('\xa0', ' ').split()).strip()
eac = []
for st, ty, cit in raw[1:]:
    if not st:
        continue
    parts = [clean(p) for p in str(cit or '').split('\n') if clean(p)]
    eac.append(dict(state=clean(st), primary_type=clean(ty), citation='; '.join(parts)))
assert len(eac) == 50, len(eac)
sha = hashlib.sha256(xlsx.read_bytes()).hexdigest()
EAC = 'eac-primary-types-by-state'
write_csv(EAC, ['state', 'primary_type', 'citation'], eac)
EAC_LINE = ('Source: U.S. Election Assistance Commission, a secondary source compiling state laws, Primary Types and Laws by State, '
            'April 2024, 50 states. Retrieved December 5, 2026. Parties set some of these rules, and a state’s type can change between elections.')
write_meta(EAC, {
    'file': f'{EAC}.csv',
    'kind': 'secondary',
    'publisher': 'U.S. Election Assistance Commission, a secondary source compiling state laws',
    'title_or_table': 'Spreadsheet of State Primary Types and Associated Election Laws (Primary_Types_and_Laws_by_State.xlsx), linked from the commission’s Primary Election Types page',
    'table_id': 'Sheet1, 50 rows: State, Primary Type, Citation',
    'url': ['https://www.eac.gov/sites/default/files/2024-04/Primary_Types_and_Laws_by_State.xlsx', 'https://www.eac.gov/voters/primary-election-types'],
    'observation_period': 'State law as the commission compiled it, dated April 2024 by the file’s path',
    'geography': '50 states, one row each; the file holds no row for the District of Columbia',
    'universe_or_base': 'Each state’s primary type for its whole system, as the commission names it, with the statute it cites',
    'unit': 'one primary type per state, in the commission’s words; citations as the file prints them, line breaks joined by "; "',
    'date_retrieved': '2026-12-05',
    'vintage': f'The commission’s April 2024 file, downloaded December 5, 2026 at 01:20:36 UTC by chat 15’s data lead (SHA-256 {sha}); the research lead read the same address on December 1, 2026 at 20:46:57 UTC, and chat 15a’s counts of their copy match this file’s',
    'qualification': 'The commission compiles state laws; it does not make them. Two states changed type by law after the file: New Mexico (Senate Bill 16 of 2025, in effect July 1, 2025) and Louisiana (Act 1 of the 2024 First Extraordinary Session, party primaries for some offices from 2026, which voters in no party may choose; Act 7 of the 2026 Regular Session returned the U.S. House to the open primary). The derived file eac-primary-types-2026-counts applies them',
    'columns': {
        'state': {'type': 'text', 'description': 'the state, as the file names it'},
        'primary_type': {'type': 'category', 'description': 'the commission’s primary type: Closed, Partially Closed, Partially Open, Open to Unaffiliated, Open or Multi-Party'},
        'citation': {'type': 'text', 'description': 'the statutes the commission cites, as the file prints them'},
    },
    'printed_source_line': EAC_LINE,
    'ledger_row': 'none: the research lead’s figure check, work/research/20261201_Report-Figure-Check.md, rows 56 and 118 and its sources table',
    'domain': 'D02',
    'states': [],
    'notes': [
        'Read by chat 15’s data lead with openpyxl (make_data.py in the data lead’s scratch): 50 rows; no-break spaces trimmed; a citation’s line breaks joined by "; "',
    ],
})

# ---------------------------------------------------------------------------------------- the six counts, derived
ORDER = [  # the commission's words, the printed words (P01.17), in the types' own order (DV15a-11)
    ('Closed', 'Closed'),
    ('Partially Closed', 'Partially closed'),
    ('Partially Open', 'Partially open'),
    ('Open to Unaffiliated', 'Open to unaffiliated voters'),
    ('Open', 'Open'),
    ('Multi-Party', 'Multi-party'),
]
today = {r['state']: r['primary_type'] for r in eac}
assert today['New Mexico'] == 'Closed' and today['Louisiana'] == 'Multi-Party' and today['Massachusetts'] == 'Open to Unaffiliated'
today['New Mexico'] = 'Open to Unaffiliated'   # SB 16 (2025), in effect July 1, 2025
# Louisiana stays Multi-Party (DV15a-15 item 2)
counts = []
for i, (eac_word, word) in enumerate(ORDER, 1):
    sts = sorted(s for s, t in today.items() if t == eac_word)
    counts.append(dict(order=i, primary_type=word, eac_type=eac_word, states=len(sts), state_list='; '.join(sts),
                       includes_massachusetts='yes' if 'Massachusetts' in sts else 'no'))
assert sum(r['states'] for r in counts) == 50
assert [r['states'] for r in counts] == [9, 9, 4, 8, 15, 5], [r['states'] for r in counts]
CNT = 'eac-primary-types-2026-counts'
write_csv(CNT, ['order', 'primary_type', 'eac_type', 'states', 'state_list', 'includes_massachusetts'], counts)
_sp5 = importlib.util.spec_from_file_location('w25', ROOT / 'work/build/scripts/phase-4/phase4_ch25_words.py')
W25 = importlib.util.module_from_spec(_sp5); _sp5.loader.exec_module(W25)
CNT_LINE = W25.PIECES['P01']['back']['source_line']   # the editor's P01 source line, word for word (DV15-4)
if CNT_LINE.startswith('Sources: '):
    CNT_LINE = 'Source: ' + CNT_LINE[len('Sources: '):]
AS_OF = 'December 1, 2026'   # the explainer's date (the editor, 02:10 UTC; 15a-30: no state changed type from October 1 to December 1)
assert AS_OF in CNT_LINE, 'the editor’s source line names another date'
write_meta(CNT, {
    'file': f'{CNT}.csv',
    'kind': 'derived',
    'publisher': 'U.S. Election Assistance Commission, a secondary source compiling state laws',
    'title_or_table': f'States by primary type as of {AS_OF}: the commission’s table, with New Mexico and Louisiana updated to their laws',
    'table_id': 'derived: six rows, one per primary type, in the types’ own order',
    'url': ['https://www.eac.gov/sites/default/files/2024-04/Primary_Types_and_Laws_by_State.xlsx'],
    'observation_period': f'As of {AS_OF}; chat 15a’s research lead checked the two laws and found no state that changed type between October 1 and December 1, 2026',
    'geography': '50 states; the District of Columbia is not in the count',
    'universe_or_base': 'Each state counted once, by its primary type for its whole system',
    'unit': 'states',
    'date_retrieved': '2026-12-05',
    'vintage': 'Counted December 5, 2026 from eac-primary-types-by-state, which matches the copy the research lead read on December 1, 2026; the two laws as the research lead read them on December 1, 2026; Act 7 of Louisiana’s 2026 Regular Session as its Secretary of State’s Types of Elections page and release of May 14, 2026 describe it, read December 5, 2026 (chat 15b, ST-1)',
    'qualification': 'Louisiana is counted as multi-party: from 2026 its primaries for the U.S. Senate, its Supreme Court, its Public Service Commission and its Board of Elementary and Secondary Education are party primaries, in which voters in no party may choose one, and its other offices, the U.S. House among them since Act 7 of the 2026 Regular Session, keep one ballot for every party; counted by its Senate primaries, open to unaffiliated voters would be 9 and multi-party 4. Parties set some of these rules, and a state’s type can change between elections',
    'columns': {
        'order': {'type': 'integer', 'description': 'the type’s place, from the most closed to the most open, multi-party last'},
        'primary_type': {'type': 'text', 'description': 'the type, as the explainer prints it (P01.17)'},
        'eac_type': {'type': 'category', 'description': 'the type in the commission’s words'},
        'states': {'type': 'integer', 'description': f'states of this type as of {AS_OF}'},
        'state_list': {'type': 'text', 'description': 'the states of this type, "; " between them'},
        'includes_massachusetts': {'type': 'category', 'description': 'yes for the type that holds Massachusetts'},
    },
    'printed_source_line': CNT_LINE,
    'ledger_row': 'none: the research lead’s figure check, work/research/20261201_Report-Figure-Check.md, its fix-pass section and rows 56 and 118; DV15a-11 and DV15a-15',
    'domain': 'D02',
    'states': [],
    'derived_from': [f'{EAC}.csv'],
    'derivation': 'Each state counted by the commission’s primary type, with New Mexico moved from Closed to Open to Unaffiliated by Senate Bill 16 (2025), in effect July 1, 2025, and Louisiana kept as Multi-Party (DV15a-15 item 2)',
    'notes': [
        'Counted by chat 15’s data lead (make_data.py in the data lead’s scratch): Closed 9, Partially Closed 9, Partially Open 4, Open to Unaffiliated 8, Open 15, Multi-Party 5; total 50. Chat 15a’s data lead and research lead counted the same from their copy on December 1, 2026, the date the explainer’s count is given as of',
        'The printed source line is the editor’s P01.21, opening "Source:" as the kit and H04 set it',
    ],
})

# ------------------------------------------------------------------------------------------- the invented bill
H = 'illustrative-explainer-h99011-actions'
hrows = [
    dict(date='2025-03-03', action_code='filed', action='Filed in the House and sent to committee'),
    dict(date='2026-11-24', action_code='hearing_set', action='Hearing set for Tuesday, December 15, 2026; written testimony due Monday, December 14'),
]
write_csv(H, ['date', 'action_code', 'action'], hrows)
write_meta(H, {
    'file': f'{H}.csv',
    'kind': 'illustrative',
    'publisher': 'Oath & Action (invented values)',
    'title_or_table': 'The actions on H.99011, an invented bill, as the explainer’s tracker draws them',
    'table_id': 'none: invented for the one-page explainer (DR-357, Rule 11.1’s count from H.99001)',
    'url': [],
    'observation_period': 'March 3, 2025 to December 1, 2026, the date the explainer says it was checked',
    'geography': 'Massachusetts, where the explainer is set; the bill is invented',
    'universe_or_base': 'One invented bill’s recorded actions',
    'unit': 'actions, by date',
    'date_retrieved': '2026-12-05',
    'vintage': 'Invented December 5, 2026 by chat 15’s data lead for the tracker; the hearing’s date and the testimony deadline are the editor’s (P01, block 3)',
    'qualification': 'H.99011 and every action on it are invented, the hearing and its date among them',
    'columns': {
        'date': {'type': 'date', 'description': 'the action’s date, invented'},
        'action_code': {'type': 'code', 'description': 'filed or hearing_set; the tracker’s steps list the codes that mark them done'},
        'action': {'type': 'text', 'description': 'the action, in words'},
    },
    'printed_source_line': 'Source: Oath & Action, an invented bill, H.99011, and its actions, March 3, 2025 to December 1, 2026. Invented for this example.',
    'ledger_row': 'none: invented data (DR-357), told to the research lead through the data lead’s chat 15 notes',
    'domain': 'D02',
    'states': ['MA'],
    'notes': ['Spec S107 draws it; the bill is at its hearing, step 2 of 6 (Rule 11.1)'],
})
print('wrote', RB, EAC, CNT, H)
