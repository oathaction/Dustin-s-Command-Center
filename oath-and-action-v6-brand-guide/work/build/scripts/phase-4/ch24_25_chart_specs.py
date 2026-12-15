"""Chat 15, data lead: writes chart-kit specs S99 to S107 (DV15-1) from the editor's words modules, so every word a chart
prints is the editor's (DV15-4). Where the editor has not yet written a word a spec needs, the word comes from PROPOSED
below and the run lists it, for the editor's "Words for" (my notes).

Run from the project folder:  python3 -I <this>          (writes work/build/chart-kit/specs/s99.json ... s107.json)
"""
import importlib.util, json, sys
from pathlib import Path

ROOT = Path.cwd()
SPECS = ROOT / 'work/build/chart-kit/specs'
assert (SPECS / 's96.json').exists(), 'run from the project folder'


def load(name):
    p = ROOT / 'work/build/scripts/phase-4' / f'{name}.py'
    sp = importlib.util.spec_from_file_location(name, p)
    m = importlib.util.module_from_spec(sp)
    sp.loader.exec_module(m)
    return m


W24 = load('phase4_ch24_words')
W25 = load('phase4_ch25_words')
P = {s: W24.page_words(s) for s in ('summary', 'route', 'budget', 'revised_route', 'household')}
EX = W25.PIECES['P01']

proposed_used = []

# Words a spec needs that the editor's modules do not hold yet (Words for, in my notes). Each is a proposal.
PROPOSED = {
    'S99.reader_question': 'What figures does the brief rest on?',
    'S99.measure_line': 'Four invented figures from the brief’s pages: units of the service’s 100, steps on the route now, and units of one household’s 100',
    'S99.alt': 'Four invented figures in a row, each with its caption: 100 units for the service; 40 units for public hours; 4 steps from question to published answer; 20 units a household has left after the bills.',
    'S99.table_caption': 'The brief’s four invented figures',
    'S99.table_figure': 'Figure',
    'S99.table_caption_col': 'What it counts',
    'S100.reader_question': 'Who acts at each step from a resident’s question to a published answer, and where can the public take part?',
    'S100.measure_line': 'The steps from a resident’s question to a published answer, with who acts at each and where the public can take part',
    'S100.alt': 'A drawing of four steps in four lanes, one for each who acts: 1, question filed, by the resident; 2, on the agenda, by the town clerk, where the public can ask for a place on the agenda; 3, council meeting, by the council, where the public can speak during public comment; 4, decision published, by the council office.',
    'S100.table_caption': 'The four steps from a question to a published answer, in order',
    'S100.col_step': 'Step',
    'S100.col_name': 'Name',
    'S100.col_owner': 'Who acts',
    'S100.col_who': 'What happens',
    'S100.col_public': 'Where you can take part',
    'S100.public_empty': 'Not at this step',
    'S100.phone_note': 'Where four lanes do not fit, the steps run down one column, each naming who acts.',
    'S101.reader_question': 'How does the service’s budget split among its uses?',
    'S101.alt': 'Bar chart of the service’s 100 units by use: public hours 40, the dark bar, facilities 35 and access 25.',
    'S101.table_caption': 'The service’s 100 units by use',
    'S102.alt': 'Table of the service’s 100 units by use: public hours 40, facilities 35, access 25, total 100.',
    'S103.reader_question': 'How did the route from a question to a published answer change in March 2026?',
    'S103.title': 'The route now takes four recorded steps, one fewer than the earlier route’s five.',
    'S103.measure_line': 'The two routes from a resident’s question to a published answer, before and after the town’s March 2026 revision, each with its recorded steps and who acts',
    'S103.alt': 'Two cards side by side. The earlier route: 5 recorded steps, one of them, a committee hearing, never held. The route now: 4 recorded steps, each with a named owner, and none never held.',
    'S103.table_caption': 'The two routes, step by step',
    'S104.reader_question': 'How much does one household have left after the bills?',
    'S104.bars_title': 'Where its 100 units go',
    'S104.alt': 'The figure 20, units left after the bills, beside three bars on a scale of 100: housing 35, other costs 45 and left over 20.',
    'S104.table_caption': 'One household’s month, in units of its 100',
    'S106.reader_question': 'How many states hold each kind of primary, and where does Massachusetts fall?',
    'S106.table_caption': 'States by primary type, October 1, 2026',
    'S107.reader_question': 'Where is H.99011 on its way to becoming law?',
    'S107.title': 'On October 20, 2026, H.99011, an invented bill, was at its hearing, the second of six steps.',
    'S107.measure_line': 'The six steps from filing to the governor, with the date each step was done, as of October 20, 2026',
    'S107.alt': 'A row of six numbered steps for H.99011, an invented bill: 1, filed, done on March 3, 2025; 2, hearing, now; 3, committee vote; 4, first chamber; 5, second chamber; 6, governor, each not yet.',
    'S107.table_caption': 'The actions on H.99011, an invented bill',
    'S107.now_words': 'Step {n} of 6: {step}',
    'S108.reader_question': 'How do one household’s 100 units become the 20 left after the bills?',
    'S108.title': 'Of one household’s 100 units in a month, housing takes 35 and other costs 45, which leaves 20.',
    'S108.measure_line': 'Units of one household’s income in one month, each one percent of what it brings in: income, each cost taken away, and what is left over',
    'S108.alt': 'A waterfall of one invented household’s month: income of 100 units, then housing takes away 35 and other costs 45, leaving 20 units after the bills.',
    'S108.table_caption': 'One household’s month, step by step, in units of its 100',
    'S108.up': 'Adds to the running total',
    'S108.down': 'Takes away from it',
    'S108.scale_head': 'Units of the household’s 100',
    'S109.reading_guide': 'Each column is two hours of a weekday. A marked block is a time the row holds. No block is marked in both rows.',
    'S109.col_row': 'Row',
    'S109.col_block': 'Block',
    'S109.col_hours': 'Hours',
    'S109.phone_note': 'Where the eight blocks do not fit across, each row lists its marked blocks by name.',
    'S109.open': 'Open',
    'S109.free': 'Free',
    'S109.col_hour': 'Hour',
    'S109.col_state': 'Marked',
    'S111.alt': 'Table of one invented week: Monday to Friday, the service is open 6 hours a day and the household is free 4; Saturday and Sunday, the service is closed and the household is free 15 hours; the week, 30 hours open, 50 free and none both.',
    'S111.head_open': 'Open',
    'S111.head_free': 'Free',
    'S111.head_both': 'Both',
    'S106.col_states': 'States of this type',
    'S108.alt3': 'Bar chart of one household’s month in units of its 100: housing 35, other costs 45 and left over 20, the dark bar.',
    'S109.reading_guide2': 'Each square is one hour of a weekday. The top row holds the hours the service is open, the row under it the hours the household is free, and no column holds both.',
    'S109.alt2': 'One weekday on a clock from 7 a.m. to 11 p.m., one square an hour. The service is open eight hours, from 9 a.m. to 5 p.m. The household is free two hours, from 7 to 9 p.m. No hour holds both, and the two hours between 5 and 7 p.m. hold neither.',
    'S109.table_caption2': 'One weekday, hour by hour',
    'S109.col_hour2': 'Hour starting',
    'S110.phone_note': 'On a phone the events run down the page as a dated list.',
    'S109.clock': '7 a.m., 8, 9, 10, 11, Noon, 1 p.m., 2, 3, 4, 5, 6, 7 p.m., 8 p.m., 9 p.m., 10 p.m.',
    'S109.reader_question': 'When is the service open, and when is one household free to use it?',
    'S109.title': 'On a weekday in this example, the service is open from 9 a.m. to 5 p.m. and the household is free from 7 to 9 p.m., so the two share no hour.',
    'S109.measure_line': 'One invented weekday in two-hour blocks from 7 a.m. to 11 p.m.: the blocks when the service is open, and the blocks when one household is free to use it',
    'S109.alt': 'A grid of one invented weekday in eight two-hour blocks from 7 a.m. to 11 p.m. The service is open in four blocks, from 9 a.m. to 5 p.m. The household is free in one, from 7 to 9 p.m. No block holds both.',
    'S109.table_caption': 'One weekday’s two-hour blocks, when the service is open and when the household is free',
    'S109.blocks': ['7 to 9 a.m.', '9 to 11 a.m.', '11 a.m. to 1 p.m.', '1 to 3 p.m.', '3 to 5 p.m.', '5 to 7 p.m.', '7 to 9 p.m.', '9 to 11 p.m.'],
    'S109.yes': 'Yes',
    'S109.key_title': 'Marked where it holds',
    'S110.reader_question': 'When did each step of the decision happen, and what is still to come?',
    'S110.title': 'The question reached the council’s agenda in four weeks, and the meeting that can answer it is on November 10, 2026.',
    'S110.measure_line': 'The dated steps of one invented decision, December 2025 to January 2027; steps after October 26, 2026, this brief’s date, are scheduled',
    'S110.alt': 'A timeline of one invented decision: the council adopts the fiscal 2026 budget on December 9, 2025; the town clerk revises the route on March 3, 2026; the resident sends a question on September 15, 2026; the clerk puts it on the agenda on October 13, 2026; this brief is published on October 26, 2026; the council meets on November 10, 2026; our follow-up report is due January 12, 2027.',
    'S110.table_caption': 'The decision’s dated steps',
    'S110.approved': 'This brief, {date}',
    'S110.deadline_key': 'A dated step',
}


def proposed(key):
    proposed_used.append(key)
    return PROPOSED[key]


BASE = dict(kit=1, tier='core', phone='same', artboard='reading', credit='Chart: Oath & Action',
            typography={'curl_quotes': True, 'nbsp': True})
RB = 'illustrative-research-brief-01'
PATCHED = True   # Request 1b landed at about 02:36 UTC (Engineer P): unit-chart counts, timeline domain and date_format
LINES = True   # Request 1 landed at 02:12 UTC: comparison-cards takes format "lines"
COUNTS = PATCHED or '--counts' in sys.argv   # S109 with no count row, once Engineer P lands Request 1's third item   # S103's steps one to a line, once Engineer P lands Request 1
RB_META = json.loads((ROOT / f'work/build/data/{RB}.meta.json').read_text())
CNT_META = json.loads((ROOT / 'work/build/data/eac-primary-types-2026-counts.meta.json').read_text())


def spec(sid, **kw):
    s = dict(BASE)
    s['id'] = sid
    s.update(kw)
    return s


def joined(lines):
    return ' '.join(lines)


specs = []
CW = lambda sid: W24.chart_words(sid)


def need(c, key, pkey):
    """the editor's word if the module holds it, else my proposal (listed for the editor)"""
    v = c.get(key)
    if v not in (None, '', []):
        return v
    return proposed(pkey)


def one(v):
    return ' '.join(v) if isinstance(v, list) else v


# ------------------------------------------------------------------------------------------------- S99, the rail
c = CW('S99')
specs.append(spec(
    'S99', form='indicator-row', family='gauges-and-indicators', dataset=RB,
    where={'part': 'rail'}, sort=[{'field': 'key', 'order': 'asc'}],
    reader_question=c['reader_question'], evidence='illustration', evidence_label='Illustration',
    title=c['title'], measure_line=c['measure_line'],
    source_line=RB_META['source_line_variants']['rail'],
    illustrative='Illustrative data', alt=c['alt'],
    show=['evidence', 'chart', 'source', 'table'],
    encode={'figure': 'figure', 'caption': 'caption', 'key': 'id'},
    labels={'columns': 4},
    table={'caption': c['table_caption'], 'columns': [
        {'field': 'figure', 'label': c['table_head'][0], 'format': 'text', 'row_header': True},
        {'field': 'caption', 'label': c['table_head'][1], 'format': 'text'}]},
    domain='D04', states=[],
    notes_internal=['Chat 15, data lead: DV15a-4, DV15-1, DV15-10. The summary template’s rail of four figures for a 12- or 16-page issue; no page of the twenty-page edition places it (page 3 sets its figures as type from the data file). Figures from the one data file (DV15-5); captions are the editor’s (CHARTS S99).'],
))

# ------------------------------------------------------------------------------------------- S100, page 10's route
c = CW('S100')
lanes = list(zip(['resident', 'clerk', 'council', 'council_office'], c['lanes']))
RUN_IN = sorted({st['public'].split(': ', 1)[0] for st in c['steps'] if st.get('public')})
assert RUN_IN == ['You can take part'], RUN_IN
RUN_IN = RUN_IN[0]
th = c['table_head']
specs.append(spec(
    'S100', form='process-explainer', family='infographics', dataset=RB,
    where={'part': 'route_now'}, sort=[{'field': 'key', 'order': 'asc'}],
    reader_question=c['reader_question'],
    evidence='illustration', evidence_label=c['evidence_label'], grade_line=c['grade_line'],
    title=one(c['title']), measure_line=c['measure_line'], reading_guide=c['reading_guide'],
    source_line=RB_META['source_line_variants']['route_now'],
    illustrative=c['chart_label'], alt=c['alt'],
    show=['evidence', 'title', 'guide', 'chart', 'notes', 'source', 'table'],
    phone='differs', phone_note=c['phone_note'],
    encode={'key': 'key', 'path': 'path', 'step': 'name', 'level': 'level', 'who': 'who', 'limit': 'public_detail'},
    labels={'main': 'main', 'lanes': [{'levels': [lv], 'label': lb, 'share': 1.02 if lv == 'clerk' else 1} for lv, lb in lanes], 'lane_min': 150,
            'lines': {str(i + 1): RUN_IN for i, st in enumerate(c['steps']) if st.get('public')},
            'limit_words': '{limit}',
            # Apply 3 (FE8-01, the design director's Spec 1): 10 px between rows, so S100 stands 682 kit px at 641 (535.9 pt)
            # and page 10 has room for the chart's own title and guide over it. Chat 15b set 27 (733 kit px). The design
            # director asked for 6 first; at 6 the one-column drawing's arrowhead, 7 px tall, is taller than the gap, so 10
            # is the least gap that leaves it a stem
            'row_gap': 10},
    table={'caption': c['table_caption'], 'columns': [
        {'field': 'key', 'label': th[0], 'format': 'integer'},
        {'field': 'name', 'label': th[1], 'format': 'text', 'row_header': True},
        {'field': 'owner', 'label': th[2], 'format': 'text'},
        {'field': 'who', 'label': th[3], 'format': 'text'},
        {'field': 'public_part', 'label': th[4], 'format': 'text', 'empty': c['public_empty']}]},
    domain='D04', states=[],
    notes_internal=['Chat 15, data lead: DV15a-5, DV15-1, DV15-11. Process explainer (Rule 14.135): four lanes named in words, steps numbered by the form, the public’s two parts inside steps 2 and 3, no icons, no red. Four lanes equal to within 3 px at the print width, 641 px (the creative director’s change 10; the town clerk’s lane 2 percent wider, 157 px against 154, so its box takes one line fewer and the drawing stands 742 px, inside page 10’s 756, Chart fits 02:34 UTC): the public’s two places marked by the run-in \"You can take part\" over steps 2 and 3 (labels.lines, the editor’s words before the colon), the words after it under the step; no red, no icon (the form draws none). The measure line is kept for the alt and the table and left unprinted (show).'],
))

# ------------------------------------------------------------------------------------------- S101, page 11's bars
c = CW('S101')
named = [b['label'] for b in c['bars'] if b.get('named') or b.get('red')]
assert named == ['Public hours'], named
specs.append(spec(
    'S101', form='ranked-bar', family='comparison', dataset=RB,
    where={'part': 'allocation', 'name': {'not': ['Total']}}, sort=[{'field': 'key', 'order': 'asc'}],
    reader_question=c['reader_question'],
    evidence='illustration', evidence_label=c['evidence_label'], grade_line=c['grade_line'],
    title=one(c['title']), measure_line=c['measure_line'], reading_guide=c['reading_guide'],
    notes=[n for n in [c.get('notes')] if n], source_line=RB_META['source_line_variants']['allocation'],
    illustrative=c['chart_label'], alt=c['alt'],
    encode={'category': 'name', 'value': 'value'},
    labels={'named': named[0], 'value_unit': 'units'},
    formats={'value': 'integer'},
    table={'caption': c['table_caption'], 'columns': [
        {'field': 'name', 'label': c['table']['head'][0], 'format': 'text', 'row_header': True},
        {'field': 'value', 'label': c['table']['head'][1], 'format': 'integer'}]},
    domain='D04', states=[],
    notes_internal=['Chat 15, data lead: DV15a-6, DV15-1, DV15-7. Ranked bar from zero, longest first; public hours in the subject ink (labels.named), the others in the light fill (Rule 14.6): the kit measures a red bar here at 7 to 8 percent of the drawing, past Rule 05.1’s 5 percent (D3-890), and the creative director makes it the report’s rule that evidence takes the subject ink. The table set apart on the page is S102.'],
))

# ------------------------------------------------------------------------------------------- S102, page 11's table
c = CW('S102')
specs.append(spec(
    'S102', form='plain-table', family='tables-and-plain-words', dataset=RB,
    where={'part': 'allocation'}, sort=[{'field': 'key', 'order': 'asc'}],
    reader_question=CW('S101')['reader_question'],
    evidence='illustration', evidence_label=c['evidence_label'], grade_line=c['grade_line'],
    title=one(CW('S101')['title']), measure_line=c['measure_line'],
    source_line=RB_META['source_line_variants']['allocation'],
    illustrative=c['chart_label'], alt=c['alt'], show=['chart'],
    encode={'row': 'name', 'columns': ['value']},
    labels={'heads': {'name': c['table']['head'][0], 'value': c['table']['head'][1]}, 'named': [c['table']['total'][0]]},
    formats={'value': 'integer'},
    table={'caption': c['table_caption'], 'columns': [
        {'field': 'name', 'label': c['table']['head'][0], 'format': 'text', 'row_header': True},
        {'field': 'value', 'label': c['table']['head'][1], 'format': 'integer'}]},
    domain='D04', states=[],
    notes_internal=['Chat 15, data lead: SO-16, DV15a-1 item 6, Rule 14.133. S101’s table set apart, with its total row from the data file (allocation Total, 100) under a hairline; figures right-aligned under a right-aligned head. Only the table prints (show).'],
))

# ------------------------------------------------------------------------------------------- S103, page 12's cards
c = CW('S103')
c1, c2 = c['cards']
f_names = [f['field'] for f in c1['fields']]
assert f_names == [f['field'] for f in c2['fields']] == ['Recorded steps', 'The steps, with who acts', 'Steps never held'], f_names
specs.append(spec(
    'S103', form='comparison-cards', family='infographics', dataset=RB,
    where={'part': 'routes'}, sort=[{'field': 'key', 'order': 'asc'}],
    reader_question=c['reader_question'], evidence='illustration', evidence_label='Illustration',
    title=one(W24.page_words('revised_route').get('headline') or c['title']), measure_line=c['measure_line'],
    source_line=RB_META['source_line_variants']['routes'],
    illustrative=c['chart_label'], alt=c['alt'], show=['chart', 'source', 'table'],
    encode={'key': 'id', 'name': 'name'},
    labels={'fields': [
        # chat 15b, Engineer P (CR-S14): each step's figure in page 10's numeral key (the black square), not a plain figure
        dict({'field': 'steps', 'label': f_names[1]}, **({'format': 'lines', 'key': True} if LINES else {}))], 'rows': True},
    table={'caption': c['table_caption'], 'columns': [
        {'field': 'name', 'label': 'Route', 'format': 'text', 'row_header': True},
        {'field': 'value', 'label': f_names[0], 'format': 'integer'},
        {'field': 'steps', 'label': f_names[1], 'format': 'text'},
        {'field': 'never_held', 'label': f_names[2], 'format': 'text'}]},
    domain='D04', states=[],
    notes_internal=['Chat 15, data lead: DV15a-8, DV15-1. Comparison cards (Rule 14.137): one width, one height, hairline edge, no fill, no ink by option, one field, the same on both cards: the steps with who acts, the never-held hearing keeping its number and its words in the earlier route’s list (the design director’s hand-over 4, page 12: the counts, their notes and the step never held set above the cards as page type from the same rows, so the cards do not say them twice). The table keeps every field: route, recorded steps, the steps and the steps never held.'],
))

# ------------------------------------------------------------------------------------------- S104, the case study figure
c = CW('S104'); h = W24.page_words('household')
idmap = {'Housing': 'household-housing', 'Other costs': 'household-other-costs', 'Left over': 'household-left-over'}
specs.append(spec(
    'S104', form='big-number', family='gauges-and-indicators', dataset=RB,
    where={'part': 'household'}, sort=[{'field': 'key', 'order': 'asc'}],
    reader_question=c['reader_question'], evidence='illustration', evidence_label='Illustration',
    title=c['title'], measure_line=c['measure_line'], notes=[n for n in [h.get('notes')] if n],
    source_line=RB_META['source_line_variants'].get('household', RB_META['printed_source_line']),
    illustrative='Illustrative data', alt=c['alt'],
    encode={'key': 'id', 'value': 'value'},
    labels={'big_key': 'household-left-over', 'big_caption': h['figure_words'], 'bars_title': c['bars_title'],
            'bars': [{'key': idmap[b['label']], 'label': b['label']} for b in h['context_bars']], 'bars_max': 100},
    formats={'big': 'integer', 'bars': 'integer'},
    table={'caption': c['table_caption'], 'columns': [
        {'field': 'name', 'label': h['table']['head'][0], 'format': 'text', 'row_header': True},
        {'field': 'value', 'label': h['table']['head'][1], 'format': 'integer'}]},
    domain='D08', states=[],
    notes_internal=['Chat 15, data lead: DV15a-9, DV15-1, DV15-10. Big number in its context (Rule 14.85): the case study template’s form for other issues; page 6 of the twenty-page edition draws S108. No red, no house icon.'],
))

# ------------------------------------------------------------------------------------------- S105, page 6's table
c = CW('S105')
specs.append(spec(
    'S105', form='plain-table', family='tables-and-plain-words', dataset=RB,
    where={'part': 'household'}, sort=[{'field': 'key', 'order': 'asc'}],
    reader_question=CW('S104')['reader_question'], evidence='illustration', evidence_label=c['evidence_label'],
    title=CW('S108')['title'], measure_line=c['measure_line'],
    source_line=RB_META['source_line_variants'].get('household', RB_META['printed_source_line']),
    illustrative=c['chart_label'], alt=c['alt'], show=['chart'],
    encode={'row': 'name', 'columns': ['value']},
    labels={'heads': {'name': c['table']['head'][0], 'value': c['table']['head'][1]}, 'named': [c['table']['total'][0]]},
    formats={'value': 'integer'},
    table={'caption': c['table_caption'], 'columns': [
        {'field': 'name', 'label': c['table']['head'][0], 'format': 'text', 'row_header': True},
        {'field': 'value', 'label': c['table']['head'][1], 'format': 'integer'}]},
    domain='D08', states=[],
    notes_internal=['Chat 15, data lead: SO-19, Rule 14.133. The household’s month set apart: income, housing, other costs, and what is left over under a hairline as the remainder.'],
))

# ------------------------------------------------------------------------------------------- S106, P01's bars
bk = EX['back']; c6 = W25.CHARTS['S106']
ma = [b['label'] for b in bk['bars'] if b['massachusetts']]
assert ma == ['Open to unaffiliated voters'], ma
src = bk['source_line']
src_kit = 'Source: ' + src[len('Sources: '):] if src.startswith('Sources: ') else src
specs.append(spec(
    'S106', form='ranked-bar', family='comparison', dataset='eac-primary-types-2026-counts',
    sort=[{'field': 'order', 'order': 'asc'}],
    reader_question=c6['reader_question'],
    evidence='finding', evidence_label=bk['evidence_label'], grade_line=bk['grade_line'],
    title=bk['chart_title'], measure_line=bk['measure_line'], reading_guide=bk['reading_guide'],
    notes=[bk['notes'], bk['louisiana_note']], source_line=src_kit,
    illustrative=False, alt=bk['chart_alt'],
    encode={'category': 'primary_type', 'value': 'states'},
    labels={'named': ma[0]}, formats={'value': 'integer'},
    table={'caption': c6['table_caption'], 'columns': [
        {'field': 'primary_type', 'label': bk['table']['head'][0], 'format': 'text', 'row_header': True},
        {'field': 'states', 'label': bk['table']['head'][1], 'format': 'integer'},
        {'field': 'state_list', 'label': proposed('S106.col_states'), 'format': 'text'}]},
    domain='D02', states=['MA', 'NM', 'LA'],
    notes_internal=['Chat 15, data lead: DV15a-11, DV15a-15, DV15-3. The six types in their own order, most closed to most open, multi-party last; Massachusetts’s type in the subject ink (labels.named), the others in the light fill, no red (the explainer’s step holds it). Counts as of December 1, 2026 from the derived file; chat 15b (ST-1): Louisiana’s note follows Act 7 of the 2026 Regular Session, and the counts do not change.'],
))

# ------------------------------------------------------------------------------------------- S107, P01's tracker
c7 = W25.CHARTS['S107']
specs.append(spec(
    'S107', form='step-tracker', family='gauges-and-indicators', dataset='illustrative-explainer-h99011-actions',
    sort=[{'field': 'date', 'order': 'asc'}],
    reader_question=c7['reader_question'], evidence='illustration', evidence_label='Illustration',
    title=c7['title'], measure_line=c7['measure_line'],
    illustrative=c7['chart_label'], alt=c7['alt'], show=['chart', 'table'],
    encode={'date': 'date', 'code': 'action_code', 'action': 'action'},
    labels={'steps': [{'name': n, 'codes': [code]} for n, code in zip(c7['steps'], ['filed', 'hearing_held', 'committee_vote', 'first_chamber', 'second_chamber', 'governor'])],
            'states': {'done': 'Done', 'now': 'Now', 'ahead': 'Not yet', 'never': 'Never happened'},
            'now_words': ''},
    table={'caption': c7['table_caption'], 'columns': [
        {'field': 'date', 'label': 'Date', 'format': 'date', 'row_header': True},
        {'field': 'action_code', 'label': 'Step', 'format': 'text', 'words': {'filed': '1, Filed', 'hearing_set': '2, Hearing, set'}},
        {'field': 'action', 'label': 'Action', 'format': 'text'}]},
    domain='D02', states=['MA'],
    notes_internal=['Chat 15, data lead: DV15a-14, DV15-1. The six steps of Rule 11.1 (DR-108) for H.99011, an invented bill: done steps filled, the hearing ringed as now, the rest open; no red (the explainer’s step holds it), no grid and no "Stage" words. The filing date, March 3, 2025, is the data file’s. No end line (now_words empty): the explainer sets "Step 2 of 6: Hearing" in the tracker’s head as page text (P01.22), so the drawing does not print it twice (Engineer P’s request, 01:41 UTC). The states stay in words under each step, as Rule 11.1’s tracker prints them.'],
))

# ------------------------------------------------------------------------------------------- S108, page 6's month
c = CW('S108')
specs.append(spec(
    'S108', form='ranked-bar', family='comparison', dataset=RB,
    where={'part': 'household', 'name': {'not': ['Income']}}, sort=[{'field': 'key', 'order': 'asc'}],
    reader_question=c['reader_question'], evidence='illustration', evidence_label=c['evidence_label'],
    title=c['title'], measure_line=c['measure_line'], notes=[n for n in [c.get('notes')] if n],
    source_line=RB_META['source_line_variants'].get('household', RB_META['printed_source_line']),
    illustrative=c['chart_label'], alt=need({}, 'x', 'S108.alt3'),
    encode={'category': 'name', 'value': 'value'},
    labels={'named': c['table']['total'][0], 'value_unit': 'units'},
    formats={'value': 'integer'},
    table={'caption': c['table_caption'], 'columns': [
        {'field': 'name', 'label': c['table']['head'][0], 'format': 'text', 'row_header': True},
        {'field': 'value', 'label': c['table']['head'][1], 'format': 'integer'}]},
    domain='D08', states=[],
    notes_internal=['Chat 15, data lead: DV15-17, the creative director’s first look, change 5. One household’s month as the three parts of its 100 units, housing, other costs and what is left over, each a bar from zero with its value at its end (income, the whole, prints in the measure line, the title and the table beside it; Chart fits, page 6’s 148.5 pt); the 20 left over, which the title names, in the subject ink (Rule 05.7), the rest in the light fill (Rule 14.6); no Prussian, no red. The page sets 20 large as type from household-left-over.'],
))

# ------------------------------------------------------------------------------------------- S109, page 7's day
c = CW('S109')
CLOCK = {7: '7 a.m.', 8: '8', 9: '9', 10: '10', 11: '11', 12: 'Noon', 13: '1 p.m.', 14: '2', 15: '3', 16: '4', 17: '5', 18: '6',
         19: '7 p.m.', 20: '8 p.m.', 21: '9 p.m.', 22: '10 p.m.'}
proposed_used.append('S109.clock')
lanes9 = c.get('rows') or ['The service is open', 'The household is free']
specs.append(spec(
    'S109', form='unit-chart', family='composition', dataset=RB,
    where={'part': 'hours'}, sort=[{'field': 'key', 'order': 'asc'}],
    reader_question=c['reader_question'], evidence='illustration', evidence_label=c['evidence_label'], grade_line=c['grade_line'],
    title=one(W24.page_words('day').get('chart_title') or c['title']), measure_line=c['measure_line'], reading_guide=need({}, 'x', 'S109.reading_guide2'),
    notes=[n for n in [c.get('notes')] if n],
    source_line=RB_META['source_line_variants']['day'],
    illustrative=c['chart_label'], alt=need({}, 'x', 'S109.alt2'),
    encode={'key': 'id', 'category': 'owner', 'group': 'key'},
    labels=dict({'categories': [{'value': 'service', 'label': lanes9[0], 'style': 'solid'},
                                {'value': 'household', 'label': lanes9[1], 'style': 'gray'}],
                 'bins': [{'label': CLOCK[h], 'max': h} for h in range(7, 23)],
                 'groups': [CLOCK[h] for h in range(7, 23)]}, **({'counts': False} if COUNTS else {}),
                **{'tick_every': 2},   # chat 15, Engineer P (second look): an hour label every two hours, 7 p.m. kept
                # chat 15b, Engineer P (CD-M3, the main session's ruling; CR-S15, AX-4): each band's span named in the editor's words
                **({'spans': dict(c['span_labels'])} if c.get('span_labels') else {})),
    table={'caption': need({}, 'x', 'S109.table_caption2'), 'columns': [
        {'field': 'key', 'label': need({}, 'x', 'S109.col_hour2'), 'format': 'text', 'row_header': True,
         'words': {str(h): CLOCK[h] for h in range(7, 23)}},
        {'field': 'name', 'label': need({}, 'x', 'S109.col_row'), 'format': 'text'}]},
    domain='D04', states=[],
    notes_internal=['Chat 15, data lead: DV15-16, the creative director’s change 4. A day on one clock for page 7: one column an hour from 7 a.m. to 11 p.m., one square an hour; the service open from 9 a.m. to 5 p.m. in the subject ink, the household free from 7 to 9 p.m. in the light fill; the empty columns between are the picture, and no column holds both. No Verdigris. The service’s 8 hours a weekday are 40 a week, which page 11’s 40 units buy (the data file’s day_week row).'],
))

# ------------------------------------------------------------------------------------------- S110, page 13's timeline
c = CW('S110')
specs.append(spec(
    'S110', form='implementation-timeline', family='change-over-time', dataset=RB, typography={'curl_quotes': True},
    where={'part': 'timeline', 'id': {'not': ['timeline-5']}}, sort=[{'field': 'key', 'order': 'asc'}],
    reader_question=c['reader_question'], evidence='illustration', evidence_label=c['evidence_label'], grade_line=c['grade_line'],
    title=c['title'], measure_line=need(c, 'measure_line', 'S110.measure_line'), notes=[n for n in [c.get('notes')] if n],
    source_line=RB_META['source_line_variants']['timeline'],
    illustrative=c['chart_label'], alt=c['alt'],
    encode={'date': 'date', 'title': 'short', 'kind': 'kind'},
    labels={'kinds': {'step': 'deadline', 'brief_date': 'approved'}, 'end': '2027-02-01', 'approved': c['today'] + ', {date}',
            'row_title': '{date}: {short}'},
    formats={'date': 'date'},
    table={'caption': c['table_caption'], 'columns': [
        {'field': 'date', 'label': c['table_head'][0], 'format': 'date', 'row_header': True},
        {'field': 'owner', 'label': c['table_head'][1], 'format': 'text'},
        {'field': 'name', 'label': c['table_head'][2], 'format': 'text'}]},
    domain='D04', states=[],
    notes_internal=['Chat 15, data lead: DV15-10, the editor’s ED15-R1. Each dated step a dot on a true time scale with its date and its short words on one line (the data file’s `short`; the editor’s full sentences print in the table), in date order; the brief’s own step is the dashed line, so its row is left out (where); this brief’s date, October 26, 2026, a dashed line down every row, so a scheduled step never reads as a done one. The implementation timeline is the kit’s form that prints whole dates; the timeline form prints years.'],
))

if PATCHED:
    # the creative director's change 13: one axis, six labeled events (the timeline form with labels.domain and
    # labels.date_format, Request 1b); this replaces the implementation timeline once the kit takes the two keys
    specs.pop()
    specs.append(spec(
        'S110', form='timeline', family='change-over-time', dataset=RB, typography={'curl_quotes': True},
        where={'part': 'timeline', 'kind': 'step', 'id': {'not': ['timeline-5']}}, sort=[{'field': 'key', 'order': 'asc'}],
        reader_question=c['reader_question'], evidence='illustration', evidence_label=c['evidence_label'], grade_line=c['grade_line'],
        title=one(W24.page_words('timeline').get('headline') or c['title']), measure_line=need(c, 'measure_line', 'S110.measure_line'), notes=[n for n in [c.get('notes')] if n],
        source_line=RB_META['source_line_variants']['timeline'],
        illustrative=c['chart_label'], alt=c['alt'], phone='differs', phone_note=proposed('S110.phone_note'),
        encode={'date': 'date', 'lane': 'kind', 'label': 'short', 'key': 'id'},
        labels={'lanes': [{'value': 'step', 'label': ''}], 'domain': ['2025-11-01', '2027-02-01'], 'axis_years': [2026, 2027],
                'date_format': 'date', 'numbered': True, 'compact': True,   # chat 15, Engineer P (second look): the events numbered 1 to 6; no band room above, page 13's 264 pt
                'dot_numbers': True,   # chat 15b, Engineer P (CD-S4): each event's number on its dot, so the axis reads 1 to 6 left to right
                # Apply 3 (FE8-04, FE5-15): the page sets the six events as a numbered list in date order under the axis,
                # so the drawing holds the axis, a tick at each January 1 and the six numbered discs, with no label and
                # no leader. Page 13 prints each row's number, its date and its `short` words (the editor's list lines)
                'listed': True},
        table={'caption': c['table_caption'], 'columns': [
            {'field': 'date', 'label': c['table_head'][0], 'format': 'date', 'row_header': True},
            {'field': 'owner', 'label': c['table_head'][1], 'format': 'text'},
            {'field': 'name', 'label': c['table_head'][2], 'format': 'text'}]},
        domain='D04', states=[],
        notes_internal=['Chat 15, data lead: DV15-17, the creative director’s change 13. One axis from November 2025 to January 2027, six dated events labeled with their whole date and short words, each on a leader to its dot; the scheduled steps follow this brief’s date, as the measure line and the note say. 314 px, 246.7 pt at 641 px. Needs the timeline form’s labels.domain and labels.date_format (Request 1b).',
                        'Apply 3, data visualization lead (FE8-04, FE5-15, FE4-01; DR-466’s B24 and B25): labels.listed. The wide drawing holds the axis, a tick at each January 1 and the six numbered discs, 50 px tall at every wide width (39.3 pt at 641 px); the six events print under it as a numbered list in date order, set by the page that places the drawing (Research brief 01, page 13) from each row’s date and its `short` words, which are the editor’s six list lines. The phone drawing is the dated list it was, with the same six lines.'],
    ))

for s in specs:
    p = SPECS / f"{s['id'].lower()}.json"
    p.write_text(json.dumps(s, indent=2, ensure_ascii=False) + '\n', encoding='utf-8')
print('wrote', ', '.join(s['id'] for s in specs))
print('proposed words used:', len(set(proposed_used)))
for k in dict.fromkeys(proposed_used):
    print(f'  {k}: {PROPOSED[k]}')
