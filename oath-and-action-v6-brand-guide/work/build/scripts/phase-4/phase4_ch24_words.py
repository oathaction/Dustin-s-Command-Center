"""Chapter 24, Reports: every word a reader meets, as Python data (the editor, chat 15, December 5, 2026).

The design director's generator (`phase4_ch24_build.py`) imports this file and prints its words with `--page-words`;
the report renderer reads them from there. Nothing here draws or places anything. One writer: the editor. A need for a
word goes under "Words for" in the asking owner's notes, with a stand-in in the asker's own file until it lands here.

Sources of the words:
    work/handoffs/phase-4/20261201_Chapter-24-25-Words.md (chat 15a), carried across exactly, with Dustin's answers
    Q15a-5 to Q15a-8 (DR-357 to DR-360) already in them; the pages print apostrophes and quotation marks typographic
    (D3-1595), so this file writes them that way.
    The editor's chat 15 notes (work/handoffs/phase-4/20261205_Chat-15-Editor-Notes.md) log every change from chat
    15a's words, with its reason.

Shape (the editor's contract until Engineer R's and the design director's "Contracts" name another):
    ORDER          the page slugs in reading order; a slug is the page's stable key, and its number comes from here
    PAGES          slug -> one page's words, every cross-reference resolved to page numbers: the shared keys
                   (number, slug, name, template, tone, kicker, label, read_aloud, bookmark, alt, foot) and the
                   template's own slots, named as the specs' slot tables name them
    READER         the report reader's words (chat 15a's section 6.1), as templates and as lists for this edition
    A03            the kit sample A03's keys (chat 15a's section 7)
    W              the chapter's own words (title, instruction, intro, opener, pacing strip), item 4
    R              the rules' words, R['24.1'] on, item 4
    page_words(x)  one page by slug or number, or every page with 'all'; run this file with --page SLUG|N|all to
                   print them as JSON (--page A44 for the whole report, --page charts for every chart spec's words)
    CHARTS         the data lead's report specs' own words by spec id; chart_words(id) adds the page's anatomy

Labels (DR-97, DR-360, Rule 13.8): every item in Research brief 01 is invented, so each page but the back cover carries
one Illustrative label at the end of its kicker line (`label`), and each chart one "Illustrative data" at its top edge
(`chart_label`). No other part of a page takes a label.
"""
import copy
import json
import sys

LABEL = 'Illustrative'
LABEL_DATA = 'Illustrative data'

LOCKED = {
    'tagline': 'A country that answers to its people.',
    'mission': 'Help people understand and improve the rules that shape their lives.',
    'promise': 'We explain how a decision is made and give you a practical way to take part.',
    'commitment': 'Clarity is our duty. Action is our promise.',
    'pillars': ['Explain', 'Track', 'Connect', 'Act'],
}

SERIES = {
    'series': 'The Public Record',
    'kind': 'Research brief',
    'issue': '01',
    'title': 'Research brief 01',
    'date': 'October 2026',
    'foot_line': 'Oath & Action / Research brief 01',
    'wordmark_read_aloud': 'Oath & Action',
    'lockmark_read_aloud': 'Oath and Action mechanism grid',
    'pdf_title': 'Research brief 01: The decision behind the service',
}

# The twenty pages in the design director's running order (hand-over 1 of
# work/handoffs/phase-4/20261205_Chapter-24-Twenty-Page-Specs.md; slugs as DD15-C2 names them), with the creative
# director's Musts as the main session ruled them at 01:38 UTC (brief, addendum 7.1).
ORDER = ['cover', 'contents', 'summary', 'opener_1', 'question', 'household', 'day', 'opener_2', 'reading_key',
         'route', 'budget', 'revised_route', 'timeline', 'opener_3', 'action', 'meeting', 'after', 'sources', 'notes',
         'back']

# The three parts, each opened on a dark verso facing its first page. Pages 18 and 19 are end matter, outside them.
ACTS = [
    {'numeral': '01', 'label': 'Part one', 'name': 'The question',
     'pages': ['opener_1', 'question', 'household', 'day']},
    {'numeral': '02', 'label': 'Part two', 'name': 'The record',
     'pages': ['opener_2', 'reading_key', 'route', 'budget', 'revised_route', 'timeline']},
    {'numeral': '03', 'label': 'Part three', 'name': 'What you can do',
     'pages': ['opener_3', 'action', 'meeting', 'after']},
]
END_MATTER = ['sources', 'notes']

# The invented record every page tells (Research brief 01's worked example, DR-353). The data lead's file,
# work/build/data/illustrative-research-brief-01.csv, is the one source of its counts and dates (DV15-5); these words
# agree with it, and the editor's check reads both.
#   Fiscal 2026 is the town's budget year, January to December 2026.
#   Budget, fiscal 2026: 100 units for the service; 40 public hours, 35 facilities, 25 access.
#   Hours: the 40 units keep the service open 40 hours a week, 9 a.m. to 5 p.m. on weekdays. One weekday from 7 a.m. to
#     11 p.m. in eight two-hour blocks: the service open in four (9 a.m. to 5 p.m.), the household free in one (7 to
#     9 p.m.), none both.
#   Route: five recorded steps before the clerk's March 3, 2026 revision (step 3, a committee hearing, never held); four
#     since (question filed, on the agenda, council meeting, decision published). The procedure's March 2026 preface
#     gives the clerk's reason: questions sent to the committee waited for hearings it did not hold.
#   Household, one month: 100 units in; housing 35, other costs 45, 20 left over.
#   Dates: budget adopted Tuesday, December 9, 2025; procedure revised Tuesday, March 3, 2026; question sent Tuesday,
#     September 15, 2026; on the agenda Tuesday, October 13, 2026; this brief Monday, October 26, 2026; written
#     comments by Monday, November 9, 2026; the council meets Tuesday, November 10, 2026, 7 p.m. (sign in by 6:45 p.m.;
#     three minutes a speaker); our report Tuesday, January 12, 2027. The council meets on the second Tuesday of each
#     month. The procedure sets no date for the published decision.

# Words below may name another page by its slug in braces, as {budget}; page_words() gives the page's number.
# Rail entries (hand-over 2, section 2.2): `kind` definition (head: the term), see (head: "See page N"; text one line of
# 22 characters at most) or note (head: "Note"); text 1 to 6 lines of 22 characters; 1 to 5 entries a page; `anchor`
# names the main-text slot the entry sits beside.
_PAGES = {
    # ---------------------------------------------------------------------------------------------- 1, Cover
    'cover': {
        'name': 'Cover',
        'template': 'Cover',
        'tone': 'light',
        'kicker': 'The Public Record / Research brief',
        'label': LABEL,
        'issue_numeral': '01',
        'title': ['The decision', 'behind the service.'],
        'dek': ('We follow one town’s budget for a public service to the office that sets its hours, and to the '
                'meeting where you can ask about them.'),
        # Photograph form only (Rule 24.5's plate); the published issue runs the crop-of-B form, with no placeholder.
        'photograph': {
            'label': 'Placeholder',
            'lines': [
                'Photograph to commission',
                'A planning board meeting in a school cafeteria, with folding tables and paper agendas, and the board '
                'and the residents in one frame.',
                '3:2 · Black and white · Shot list, row 3',
                'Focal point: the speaker on the right third, at eye height on the top third; tables and papers fill '
                'the lower half.',
                'Light: available light at eye level.',
                'Caption to write from the record: who, what, where and when, then the credit.',
            ],
        },
        'foot': None,
    },
    # ---------------------------------------------------------------------------------------------- 2, Contents
    'contents': {
        'name': 'Contents',
        'template': 'Contents',
        'tone': 'light',
        'kicker': 'Contents',
        'label': LABEL,
        'headline': ['Start with a question', 'and follow the record.'],
        'intro': 'We follow one resident’s question from the town’s budget to the council that can answer it.',
        'list_head': {'entries': 'In this brief', 'page': 'Page'},
        # Each entry is its page's name, word for word. `groups`: the three parts, each with its numeral, label, name
        # and first page, then its pages; `before_groups` and `after_groups`: the pages outside the parts.
        'entries': 'from ORDER',
        'groups': 'from ACTS',
    },
    # ---------------------------------------------------------------------------------------------- 3, Key findings
    # The executive summary template, named Key findings in this issue: one finding for each part, led by its figure.
    'summary': {
        'name': 'Key findings',
        'template': 'Executive summary',
        'tone': 'light',
        'kicker': 'Key findings',
        'label': LABEL,
        'headline': ['A useful question', 'has a clear address.'],
        'intro': ('A town sets aside 100 units of its budget for one public service, and each unit is one percent of '
                  'that money. A resident wants to know whether the service is open at the hours people can use it.'),
        # parts[i] goes with figures[i] and acts[i]: each finding is led by its figure and names its part's pages.
        'acts': ['Part one, pages {opener_1} to {day}', 'Part two, pages {opener_2} to {timeline}',
                 'Part three, pages {opener_3} to {after}'],
        'parts': [
            {'head': 'Why the hours matter',
             'text': ('A shift at work or someone to care for can keep a resident away during the hours a service '
                      'publishes. The household on pages {household} and {day} works through every hour the service '
                      'is open.')},
            {'head': 'Who sets the hours',
             'text': ('The council sets the service’s hours, and 40 of its 100 units pay for them. A resident’s '
                      'question reaches the council in four steps, one fewer since March 2026.')},
            {'head': 'Where you can take part',
             'text': ('Public comment opens the council’s meeting on Tuesday, November 10, 2026, at 7 p.m. Sign in '
                      'by 6:45 p.m. to speak, and page {after} says what we check after it.')},
        ],
        'evidence_label': 'Illustration',
        'chart_label': LABEL_DATA,
        # Kept for the alt and the table; the design director may leave it unprinted (DV15a-4).
        'rail_title': 'Each finding rests on one invented figure.',
        'figures': [
            {'figure': '0', 'words': 'hours in a weekday when the service is open and the household is free, page '
                                     '{day}'},
            {'figure': '40', 'words': 'units of the service’s 100 that pay for public hours, page {budget}'},
            {'figure': '3', 'words': 'minutes each speaker has at public comment on November 10, page {meeting}'},
        ],
        'source_line': 'Source: pages {day}, {budget} and {meeting} of this brief, which name their invented records.',
        'rail': [
            {'kind': 'note', 'head': 'Note', 'anchor': 'intro',
             'text': 'Every figure in this brief is invented, and the label at the head of each page says so.'},
        ],
    },
    # ---------------------------------------------------------------------------------------------- 4, Part one
    'opener_1': {
        'name': 'The question',
        'template': 'Section opener',
        'tone': 'dark',
        'section_number': '01',
        'act': 'Part one',
        'kicker': 'Part one / The question',
        'label': LABEL,
        'title': ['Who do they', 'answer to?'],
        'pillar': 'Explain',
        'pillar_read_aloud': 'Explain pillar mark',
        'dek': ('One resident wants to know who sets the hours a public service keeps. Her question comes first, then '
                'what those hours cost one household.'),
    },
    # ---------------------------------------------------------------------------------------------- 5, Narrative
    'question': {
        'name': 'A resident’s question',
        'template': 'Narrative',
        'tone': 'light',
        'kicker': 'A resident’s question',
        'label': LABEL,
        'headline': ['The hours a service keeps', 'shape a resident’s day.'],
        'quote': '“I finally understood why the council meeting mattered while there was still time to speak.”',
        'attribution': 'Maria T., a resident and home health aide',
        'columns': [
            {'head': 'What she asks',
             'text': ('Her question asks who sets the hours and on what evidence, so an office can answer it. Page '
                      '{route} names that office and its published process.')},
            {'head': 'Where to take part',
             'text': ('The town clerk’s procedure gives a resident two ways in: a question placed on the council’s '
                      'agenda, and a turn to speak during public comment, which opens each meeting. The council '
                      'office then publishes the answer with its reasons.')},
            {'head': 'After the decision',
             'text': ('We go back to the record once the council decides and report whether the step it named '
                      'happened. Page {after} sets out what we check.')},
        ],
        # Photograph form only (Rule 24.8's plate); the published issue runs the short form, with no frame.
        'photograph': {
            'label': 'Placeholder',
            'lines': [
                'Photograph to commission',
                'A kitchen table with bills and a laptop at night, in available light from the lamp, with the hands '
                'in frame and the faces out of it.',
                '3:1 · Black and white · Shot list, row 5',
                'Focal point: the hands on the left third, the laptop’s screen on the right third, the table’s edge '
                'on the bottom third.',
                'Light: the lamp alone, as found.',
                'Caption to write from the record: who, what, where and when, then the credit.',
            ],
        },
        'rail': [
            {'kind': 'definition', 'head': 'Public comment', 'anchor': 'columns[1]',
             'text': 'The time at a council meeting when residents speak. Here it opens every meeting.'},
            {'kind': 'see', 'head': 'See page {meeting}', 'anchor': 'columns[1]', 'text': 'the meeting itself'},
        ],
    },
    # ---------------------------------------------------------------------------------------------- 6, Case study
    'household': {
        'name': 'One household',
        'template': 'Case study',
        'tone': 'light',
        'kicker': 'One household',
        'label': LABEL,
        'headline': ['What remains', 'after the bills?'],
        'intro': 'A household brings in 100 units of income in one month. Housing takes 35 and other costs take 45.',
        'evidence_label': 'Illustration',
        'chart_title': ['One household keeps 20 of its 100 units', 'after the bills.'],
        'measure_line': 'Units of one household’s income in one month, each one percent of what it brings in.',
        'chart_label': LABEL_DATA,
        'figure': '20',
        'figure_words': 'units left after the bills',
        'context_bars': [
            {'label': 'Housing', 'value': 35},
            {'label': 'Other costs', 'value': 45},
            {'label': 'Left over', 'value': 20},
        ],
        'notes': ('Those 20 units are a flow, an amount that arrives over a period. Saved, they add to a stock, an '
                  'amount built up over time, such as savings. When the service is open only while the household '
                  'works, as page {day} shows, unpaid time off to use it comes out of what is left over.'),
        'table': {'head': ['One month', 'Units'],
                  'rows': [['Income', '100'], ['Housing', '35'], ['Other costs', '45']],
                  'total': ['Left over', '20']},
        'rail': [
            {'kind': 'definition', 'head': 'Unit', 'anchor': 'intro',
             'text': 'One percent of what the household brings in that month, so its units add to 100.'},
            {'kind': 'see', 'head': 'See page {day}', 'anchor': 'notes', 'text': 'its day, hour by hour'},
        ],
    },
    # ---------------------------------------------------------------------------------------------- 7, Feature chart
    'day': {
        'name': 'One day, hour by hour',
        'template': 'Feature chart',
        'tone': 'light',
        'kicker': 'One day, hour by hour',
        'label': LABEL,
        'evidence_label': 'Illustration',
        'grade_line': 'From the service’s posted hours and one household’s day',
        # The headline is the chart's title (DV15a-1, item 3).
        'headline': ['Open hours end', 'before free hours begin.'],
        'measure_line': ('One weekday from 7 a.m. to 11 p.m., in two-hour blocks: when the service is open, and when '
                         'the household’s adults are free.'),
        'reading_guide': ('The top row marks the blocks when the service is open, and the row under it the blocks when '
                          'the household is free. No block holds both.'),
        'chart_label': LABEL_DATA,
        'rows': ['The service is open', 'The household is free'],
        'blocks': ['7 to 9 a.m.', '9 to 11 a.m.', '11 a.m. to 1 p.m.', '1 to 3 p.m.', '3 to 5 p.m.', '5 to 7 p.m.',
                   '7 to 9 p.m.', '9 to 11 p.m.'],
        'mark': 'Yes',
        'notes': ('The 40 units for public hours keep the service open 40 hours a week, 9 a.m. to 5 p.m. on '
                  'weekdays. The household’s adults work weekdays and are free from 7 to 9 p.m.'),
        'source_line': ('Source: Town website, the service’s posted hours, October 2026; the household’s work '
                        'schedules, October 2026.'),
        'table': {'head': ['Two hours', 'Service open', 'Household free'],
                  'rows': [['7 to 9 a.m.', 'No', 'No'], ['9 to 11 a.m.', 'Yes', 'No'],
                           ['11 a.m. to 1 p.m.', 'Yes', 'No'], ['1 to 3 p.m.', 'Yes', 'No'],
                           ['3 to 5 p.m.', 'Yes', 'No'], ['5 to 7 p.m.', 'No', 'No'], ['7 to 9 p.m.', 'No', 'Yes'],
                           ['9 to 11 p.m.', 'No', 'No']],
                  'total': ['Blocks', '4', '1']},
        'rail': [
            {'kind': 'definition', 'head': 'Public hours', 'anchor': 'measure_line',
             'text': 'The time the service is open, which 40 of its 100 units pay for.'},
            {'kind': 'note', 'head': 'Note', 'anchor': 'notes',
             'text': 'An ordinary weekday, with no holiday. The service keeps the same hours each weekday.'},
            {'kind': 'see', 'head': 'See page {budget}', 'anchor': 'notes', 'text': 'the 40 units'},
        ],
    },
    # ---------------------------------------------------------------------------------------------- 8, Part two
    'opener_2': {
        'name': 'The record',
        'template': 'Section opener',
        'tone': 'prussian',
        'section_number': '02',
        'act': 'Part two',
        'kicker': 'Part two / The record',
        'label': LABEL,
        'title': ['What does the', 'record show?'],
        'pillar': 'Track',
        'pillar_read_aloud': 'Track pillar mark',
        'dek': ('The next five pages read the town’s record: who decides, what the money buys, and what changed and '
                'when.'),
    },
    # ---------------------------------------------------------------------------------------------- 9, Reading key
    'reading_key': {
        'name': 'How to read the evidence',
        'template': 'Reading key',
        'tone': 'light',
        'kicker': 'How to read the evidence',
        'label': LABEL,
        'headline': ['Every chart names', 'its evidence first.'],
        'intro': ('The next four pages draw the town’s record. Each drawing carries the same parts in the same order, '
                  'so you can judge it before you read a number.'),
        # The example the parts point to: page 11's chart, drawn small (the design director's part plate).
        'example': 'page {budget}',
        'parts': [
            {'head': 'Evidence label',
             'text': ('The first word names the kind of evidence. Illustration means invented values that show how '
                      'something works, and every chart in this brief is one. A Finding is a measured result with a '
                      'source and a period.')},
            {'head': 'Grade line',
             'text': 'Where the figures come from, after the label, such as the town’s budget for fiscal 2026.'},
            {'head': 'Title',
             'text': 'One sentence that says what the chart shows, with a verb no stronger than its evidence.'},
            {'head': 'Measure line', 'text': 'What is counted, in what unit and for which period.'},
            {'head': 'Reading guide', 'text': 'How to read the drawing, and why any mark stands out.'},
            {'head': 'Illustrative data', 'text': 'This label sits on a chart’s top edge when its numbers are invented.'},
            {'head': 'Notes', 'text': 'What the chart can’t show, and any term it needs.'},
            {'head': 'Source line',
             'text': ('Whose record the figures come from. A brief built on real records gives six parts in order: '
                      'the publisher, the title or table, the period, the place, the date we read it and the one '
                      'caveat that matters. Every record here is invented, so the line names the record and, where it '
                      'matters, its date.')},
            {'head': 'Table', 'text': 'The same values as text, for a screen reader and for anyone who wants the exact '
                                      'figures.'},
            {'head': 'Red',
             'text': 'Red marks one thing in this brief: the step you can take now, on page {meeting}.'},
        ],
        'rail': [
            {'kind': 'see', 'head': 'See page {notes}', 'anchor': 'intro', 'text': 'what is invented'},
        ],
    },
    # ---------------------------------------------------------------------------------------------- 10, System map
    # The full-page form (the creative director's Must 1): the drawing in four lanes, no headline; page 11's headline
    # names both pages of the spread.
    'route': {
        'name': 'The route to an answer',
        'template': 'System map',
        'tone': 'light',
        'kicker': 'The route to an answer',
        'label': LABEL,
        'evidence_label': 'Illustration',
        'grade_line': 'From the town clerk’s procedure, revised March 2026',
        'headline': None,
        'chart_title': ['Every step', 'belongs to someone.'],
        'reading_guide': 'Read the four steps in number order; each names who acts. You can take part at steps 2 '
                         'and 3.',
        'chart_label': LABEL_DATA,
        'lanes': ['Resident', 'Town clerk', 'Council', 'Council office'],
        'steps': [
            {'number': '1', 'name': 'Question filed', 'lane': 'Resident',
             'text': 'The resident sends the clerk a question about the hours.', 'public': None},
            {'number': '2', 'name': 'On the agenda', 'lane': 'Town clerk',
             'text': 'The town clerk puts the question on the council’s agenda.',
             'public': 'You can take part: ask the clerk for a place on the agenda.'},
            {'number': '3', 'name': 'Council meeting', 'lane': 'Council',
             'text': ('The council weighs the question and the evidence at a public meeting, then sends its decision '
                      'to the council office.'),
             'public': 'You can take part: speak during public comment, which opens the meeting.'},
            {'number': '4', 'name': 'Decision published', 'lane': 'Council office',
             'text': 'The council office publishes the decision with its reasons.', 'public': None},
        ],
        'source_line': 'Source: Town clerk, public comment procedure, section 3.',
        'rail': [
            {'kind': 'definition', 'head': 'Procedure', 'anchor': 'grade_line',
             'text': 'The town clerk’s written rules for public comment. Section 3 sets these four steps.'},
            {'kind': 'see', 'head': 'See page {meeting}', 'anchor': 'reading_guide', 'text': 'the meeting’s date'},
        ],
    },
    # ---------------------------------------------------------------------------------------------- 11, Evidence
    'budget': {
        'name': 'The budget',
        'template': 'Evidence',
        'tone': 'light',
        'kicker': 'The budget',
        'label': LABEL,
        'evidence_label': 'Illustration',
        'grade_line': 'From the town’s budget for fiscal 2026',
        # The center spread's headline, naming both pages (the creative director's Must 1).
        'headline': ['The council sets the hours', 'that 40 of 100 units buy.'],
        'chart_title': 'Public hours get 40 of the service’s 100 units.',
        'measure_line': 'Units of the service’s budget, each one percent of the 100 units the town sets aside.',
        'reading_guide': ('Each bar is one use the budget names, drawn from zero. Public hours, the use the resident '
                          'asks about, is the dark bar.'),
        'chart_label': LABEL_DATA,
        'bars': [
            {'label': 'Public hours', 'value': 40, 'value_text': '40 units', 'named': True},
            {'label': 'Facilities', 'value': 35, 'value_text': '35 units', 'named': False},
            {'label': 'Access', 'value': 25, 'value_text': '25 units', 'named': False},
        ],
        'notes': 'How much a town sets aside for a service does not, by itself, show how good the service is.',
        'source_line': 'Source: Town budget, table 4.',
        'table': {'head': ['Use', 'Units'],
                  'rows': [['Public hours', '40'], ['Facilities', '35'], ['Access', '25']],
                  'total': ['Total', '100']},
        'rail': [
            {'kind': 'definition', 'head': 'Fiscal 2026', 'anchor': 'grade_line',
             'text': 'The town’s budget year, which runs from January to December 2026.'},
            {'kind': 'note', 'head': 'Note', 'anchor': 'source_line',
             'text': 'Table 4 gives the service’s money in dollars. We show it in units, so the shares read at a '
                     'glance.'},
            {'kind': 'see', 'head': 'See page {day}', 'anchor': 'reading_guide', 'text': '40 hours a week'},
        ],
    },
    # ---------------------------------------------------------------------------------------------- 12, Comparison
    'revised_route': {
        'name': 'The revised route',
        'template': 'Comparison',
        'tone': 'light',
        'kicker': 'The revised route',
        'label': LABEL,
        'headline': ['One step shorter,', 'with the results still to check.'],
        'intro': ('The town revised its route in March 2026, and a question now takes four recorded steps, one fewer '
                  'than before.'),
        'counts': [
            {'figure': '5', 'words': 'steps on the earlier route'},
            {'figure': '4', 'words': 'steps on the route now'},
        ],
        'chart_label': LABEL_DATA,
        'cards': [
            {'name': 'The earlier route',
             'fields': [
                 {'field': 'Recorded steps', 'value': '5',
                  'note': 'One of them, a committee hearing, was never held.'},
                 {'field': 'The steps, with who acts',
                  'steps': ['1 Question filed, resident', '2 Sent to a committee, town clerk',
                            '3 Committee hearing, committee, never held', '4 Council meeting, council',
                            '5 Decision published, council office']},
                 {'field': 'Steps never held', 'value': 'Step 3, the committee hearing'},
             ]},
            {'name': 'The route now',
             'fields': [
                 {'field': 'Recorded steps', 'value': '4', 'note': 'Each step has a named owner, as page {route} shows.'},
                 {'field': 'The steps, with who acts',
                  'steps': ['1 Question filed, resident', '2 On the agenda, town clerk', '3 Council meeting, council',
                            '4 Decision published, council office']},
                 {'field': 'Steps never held', 'value': 'None'},
             ]},
        ],
        'source_line': ('Source: Town clerk, public comment procedure, section 3, before and after its March 2026 '
                        'revision.'),
        'subhead': 'What the count leaves open',
        'paragraph': ('A count of steps can’t show whether more people reached the service, how long they waited or '
                      'whether the answer helped them. To judge the change, we have asked the town for the service’s '
                      'counter log, listed on page {sources}.'),
        'rail': [
            # The office's own account of its decision, as the invented record holds it (Rule 01.22; addendum 7.1).
            {'kind': 'note', 'head': 'Note', 'anchor': 'intro',
             'text': ('The clerk’s reason, in the procedure’s March 2026 preface: questions sent to the committee '
                      'waited for hearings it did not hold.')},
            {'kind': 'note', 'head': 'Note', 'anchor': 'cards',
             'text': 'The revision replaced the earlier route’s two committee steps with one, the clerk’s agenda.'},
            {'kind': 'see', 'head': 'See page {timeline}', 'anchor': 'intro', 'text': 'the date it changed'},
        ],
    },
    # ---------------------------------------------------------------------------------------------- 13, Timeline
    'timeline': {
        'name': 'The decision, date by date',
        'template': 'Timeline',
        'tone': 'light',
        'kicker': 'The decision, date by date',
        'label': LABEL,
        'evidence_label': 'Illustration',
        'grade_line': 'From the town’s records, December 2025 to October 2026',
        # The headline is the chart's title.
        'headline': ['Eleven months', 'separate the budget', 'from the meeting.'],
        'intro': ('The council set the service’s budget in December 2025, and the town clerk revised the route for '
                  'questions in March 2026. The resident asked in September, and the council hears her question on '
                  'November 10.'),
        'chart_label': LABEL_DATA,
        'events': [
            {'date': 'December 9, 2025', 'who': 'Council',
             'text': ('The council adopts the town’s budget for fiscal 2026, with 100 units for the service and 40 of '
                      'them for public hours.')},
            {'date': 'March 3, 2026', 'who': 'Town clerk',
             'text': ('The town clerk revises the public comment procedure, and the route from a question to an answer '
                      'drops from five steps to four.')},
            {'date': 'September 15, 2026', 'who': 'Resident',
             'text': 'The resident sends the town clerk her question about the hours.'},
            {'date': 'October 13, 2026', 'who': 'Town clerk',
             'text': 'The town clerk puts the question on the council’s agenda for November 10.'},
            {'date': 'October 26, 2026', 'who': 'Oath & Action',
             'text': 'We publish this brief and ask the town for the service’s counter log.'},
            {'date': 'November 10, 2026', 'who': 'Council',
             'text': 'The council meets at 7 p.m. Public comment opens the meeting, and the question is on the agenda.'},
            {'date': 'January 12, 2027', 'who': 'Oath & Action',
             'text': 'We report what the council decided and what the counter log shows.'},
        ],
        'today': 'This brief',
        'scheduled': 'Scheduled',
        'notes': 'Dates after October 26, 2026 are scheduled, and the council can move them.',
        'source_line': ('Source: Town budget, fiscal 2026; Town clerk, public comment procedure, section 3; Council '
                        'agenda for November 10, 2026.'),
        'rail': [
            {'kind': 'see', 'head': 'See page {revised_route}', 'anchor': 'intro', 'text': 'the two routes'},
            {'kind': 'see', 'head': 'See page {meeting}', 'anchor': 'notes', 'text': 'the meeting'},
        ],
    },
    # ---------------------------------------------------------------------------------------------- 14, Part three
    'opener_3': {
        'name': 'What you can do',
        'template': 'Section opener',
        'tone': 'dark',
        'section_number': '03',
        'act': 'Part three',
        'kicker': 'Part three / What you can do',
        'label': LABEL,
        'title': ['How do you', 'take part?'],
        'pillar': 'Act',
        'pillar_read_aloud': 'Act pillar mark',
        'dek': ('Four moves and one dated meeting turn the record into steps you can take before the council '
                'decides.'),
    },
    # ---------------------------------------------------------------------------------------------- 15, Action
    'action': {
        'name': 'Four moves',
        'template': 'Action',
        'tone': 'light',
        'kicker': 'Four moves',
        'label': LABEL,
        'headline': ['Take your question', 'to the council.'],
        'moves': [
            {'head': 'Find the office that decides.',
             'text': ('For the hours, that office is the town council. Read the procedure its clerk publishes for '
                      'public comment, which says when a resident can speak and what to hand in.')},
            {'head': 'Name the evidence.',
             'text': ('Choose one measure and its period, such as visits per open hour in fiscal 2025 and 2026. Then '
                      'say what the record shows and where it stops.')},
            {'head': 'Write one question.',
             'text': ('Ask about one decision, the reasons for it or your next chance to take part. The council meets '
                      'on the second Tuesday of each month, and public comment opens every meeting.')},
            {'head': 'Check what happened.',
             'text': ('After the meeting, read the published decision and see whether the council took the step it '
                      'named.')},
        ],
        # The ampersand divider sits between finding out (moves 1 and 2) and taking part (moves 3 and 4); no words.
        'hinge_after_move': 2,
        # This issue's action page takes the no-card form: the meeting has a page of its own.
        'meeting': None,
        'rail': [
            {'kind': 'definition', 'head': 'Visits per open hour', 'anchor': 'moves[1]',
             'text': 'How many people use the service in each hour it is open. The town’s counter log keeps the '
                     'count.'},
            {'kind': 'see', 'head': 'See page {meeting}', 'anchor': 'moves[2]', 'text': 'date, time and room'},
        ],
    },
    # ---------------------------------------------------------------------------------------------- 16, The ask
    'meeting': {
        'name': 'The meeting',
        'template': 'The ask',
        'tone': 'light',
        'kicker': 'The meeting',
        'label': LABEL,
        'headline': ['Your turn to speak', 'opens the meeting.'],
        'date': {'weekday': 'Tuesday', 'date': 'November 10', 'year': '2026', 'time': '7 p.m.',
                 'full': 'Tuesday, November 10, 2026, 7 p.m.'},
        'place': 'Council chamber, second floor',
        # The ask card: the step a reader can take now, under the wordless red band (the 15a specs, 2.1).
        'ask': 'Sign in with the town clerk by 6:45 p.m. to speak during public comment.',
        'how': {'head': 'How public comment runs',
                'text': ('Public comment opens the meeting, and each speaker has three minutes, as the clerk’s '
                         'procedure sets.')},
        'bring': {'head': 'What to bring',
                  'items': ['Your question, written in a sentence or two, with your name.',
                            'The measure you want answered, such as visits per open hour in fiscal 2025 and 2026.',
                            'A copy for the town clerk, who adds it to the meeting’s record.']},
        'away': {'head': 'If you can’t be there',
                 'text': ('Send your question to the town clerk by Monday, November 9, and the clerk adds it to the '
                          'meeting’s record.')},
        'rail': [
            {'kind': 'note', 'head': 'Note', 'anchor': 'how',
             'text': 'The sign-in time and the three minutes come from section 3 of the clerk’s procedure.'},
        ],
    },
    # ---------------------------------------------------------------------------------------------- 17, Follow-through
    'after': {
        'name': 'After the meeting',
        'template': 'Follow-through',
        'tone': 'light',
        'kicker': 'After the meeting',
        'label': LABEL,
        'headline': ['We check the decision', 'against the record.'],
        'intro': 'Once the council decides, we go back to the record and report what we find on January 12, 2027.',
        'parts': [
            {'head': 'What we will check',
             'text': ('We check whether the council office publishes the decision with its reasons, and whether the '
                      'council takes the step it names. If the hours change, we compare the service’s posted hours '
                      'with the decision.')},
            {'head': 'What we can’t show yet',
             'text': ('The record can’t yet show whether more residents reach the service. The town’s counter log '
                      'would show it, through visits per open hour and residents served, and we asked for fiscal 2025 '
                      'and 2026 in October.')},
            {'head': 'When we report',
             'text': ('On January 12, 2027 we publish what we find, with the decision, the step and the counter log’s '
                      'figures. If the town has not sent the log by then, we say so and ask again.')},
        ],
        'rail': [
            {'kind': 'see', 'head': 'See page {sources}', 'anchor': 'parts[1]', 'text': 'the counter log'},
        ],
    },
    # ---------------------------------------------------------------------------------------------- 18, Sources
    'sources': {
        'name': 'Sources and methods',
        'template': 'Sources and methods',
        'tone': 'light',
        'kicker': 'Sources and methods',
        'label': LABEL,
        'headline': ['Where each figure', 'in this brief comes from.'],
        'table': {
            'head': ['Record', 'Source'],
            'rows': [
                ['Public comment procedure', 'Town clerk, public comment procedure, section 3, revised March 2026'],
                ['The service’s budget',
                 'Town budget, fiscal 2026, table 4, shown in units of one percent of the service’s budget'],
                ['The service’s hours', 'Town website, the service’s posted hours, October 2026'],
                ['Household example',
                 'Illustrative arithmetic for one month, and the household’s work schedules, October 2026'],
                ['Council agenda', 'Town clerk, council agenda for November 10, 2026'],
                ['Use of the service',
                 'Counter log, visits per open hour and residents served, fiscal 2025 and 2026. We have asked the town '
                 'for it, for our follow-up.'],
            ],
        },
        'method': {'head': 'Method',
                   'text': ('We name every quantity and give it a period or a budget line. Bars start at zero on one '
                            'scale, and a table beside each chart gives its values as text. Hours come from the posted '
                            'times of one weekday.')},
    },
    # ---------------------------------------------------------------------------------------------- 19, About
    'notes': {
        'name': 'About this brief',
        'template': 'Notes and colophon',
        'tone': 'light',
        'kicker': 'About this brief',
        'label': LABEL,
        'headline': ['This brief is', 'a worked example.'],
        'invented': {'head': 'What is invented',
                     'text': ('Every figure, place, person, date and source in this brief is invented to show how a '
                              'brief works, and the label at the head of each page says so. A brief built on real '
                              'records lists each one on its sources page, with the date we read it.')},
        'cite': {'head': 'How to cite this brief',
                 'text': ('Oath & Action, “The decision behind the service,” Research brief 01, The Public Record, '
                          'October 2026.')},
        # Rail notes longer than six lines come here, keyed by page (hand-over 2, 2.2); none in this issue.
        'notes': [],
        # DR-102 and DR-308: the colophon names the editor as the contact and prints no address until the web
        # address is settled. "Cover:" and the cover photograph's caption join it once a photograph is commissioned.
        'colophon': ['Research brief 01 · October 2026 · Contact: the editor', 'Set in Inter Tight, Inter and Lora.'],
        'cover_caption': None,
        'strip_read_aloud': 'Oath & Action, our editorial signature: A country that answers to its people.',
    },
    # ---------------------------------------------------------------------------------------------- 20, Back cover
    'back': {
        'name': 'Back cover',
        'template': 'Back cover',
        'tone': 'dark',
        'kicker': None,
        'label': None,
        'tagline': ['A country', 'that answers', 'to its people.'],
        'promise': LOCKED['promise'],
        'pillars': list(LOCKED['pillars']),
        'foot': None,
    },
}

# Each page's alt (AL15a-1): two sentences at most, and the page's words follow as live text. Written against the
# running order and hand-over 2, with addendum 7.1's Musts, as the reader shows each page: the cover in its crop-of-B
# form and page 5 in its short form, since a published issue prints no placeholder (Rule 16.8). The photograph forms,
# which Rules 24.5 and 24.8 show as plates, take `alt_photograph`. Rewritten when a later hand-over moves a part.
_ALTS = {
    'cover': ('Page {n} of Research brief 01, the cover on Newsprint: our masthead with the issue number 01, the series '
              'line, the headline The decision behind the service., a line on what the brief follows, and a large '
              'ampersand running off the lower right corner. Every figure, place and person in the brief is '
              'Illustrative, and the page’s words follow below.'),
    'contents': ('Page {n} of Research brief 01, the contents on Newsprint: the headline, one line on what the brief '
                 'follows, a small map of the booklet’s pages, and pages {first_inside} to {last_inside} listed in '
                 'three numbered parts, each page by its name and number. The page’s words follow below.'),
    'summary': ('Page {n} of Research brief 01, key findings on Newsprint: the headline, an intro and three findings, '
                'one for each part of the brief, each led by a large figure, 0, 40 and 3, under one Illustrative data '
                'label. The page’s words follow below.'),
    'opener_1': ('Page {n} of Research brief 01, the opener of part one on Charcoal: the numeral 01 at large size, the '
                 'Explain pillar icon, the headline Who do they answer to? and a line on what the part covers. The '
                 'page’s words follow below.'),
    'question': ('Page {n} of Research brief 01, a narrative page on Newsprint: the headline, a pull quote from an '
                 'Illustrative resident with her name under it, three short columns of text and notes in the margin. '
                 'The page’s words follow below.'),
    'household': ('Page {n} of Research brief 01, one household on Newsprint: the headline, the figure 20 at large size '
                  'with the steps from 100 units of income to 20 left over, and a table of the household’s month. '
                  'Every figure is Illustrative, and the page’s words follow below.'),
    'day': ('Page {n} of Research brief 01, one day, hour by hour, on Newsprint: the headline and a grid of one weekday '
            'in two-hour blocks, with the service open from 9 a.m. to 5 p.m. and the household free from 7 to 9 p.m., '
            'so no block holds both. Every figure is Illustrative, and the page’s words follow below.'),
    'opener_2': ('Page {n} of Research brief 01, the opener of part two on Prussian, our dark blue: the numeral 02 at '
                 'large size, the Track pillar icon, the headline What does the record show? and a line on what the '
                 'part covers. The page’s words follow below.'),
    'reading_key': ('Page {n} of Research brief 01, how to read the evidence on Newsprint: a small copy of one chart '
                    'with each of its parts named, from the evidence label to the table, and a line on what red '
                    'marks. The page’s words follow below.'),
    'route': ('Page {n} of Research brief 01, the route to an answer on Newsprint, the left half of the center spread: '
              'four numbered steps across the page in four lanes, for the resident, the town clerk, the council and '
              'the council office, joined by arrows, with notes at steps 2 and 3 where the public can take part. '
              'Every item is Illustrative, and the page’s words follow below.'),
    'budget': ('Page {n} of Research brief 01, the budget on Newsprint, the right half of the center spread: the '
               'spread’s headline, three bars from one zero line with Public hours the dark bar at 40 units, and a '
               'table of the same values with their total of 100. Every figure on it is Illustrative, and the page’s '
               'words follow below.'),
    'revised_route': ('Page {n} of Research brief 01, the revised route on Newsprint: the counts 5 and 4 set large '
                      'over two cards, the earlier route of five steps and the route now of four, each listing its '
                      'steps and who acts, then a closing section. Every figure is Illustrative, and the page’s words '
                      'follow below.'),
    'timeline': ('Page {n} of Research brief 01, the decision date by date on Newsprint: seven dated steps from '
                 'December 2025 to January 2027, each with who acts, the council meeting of November 10, 2026 among '
                 'them, and the dates after this brief marked as scheduled. Every date is Illustrative, and the '
                 'page’s words follow below.'),
    'opener_3': ('Page {n} of Research brief 01, the opener of part three on Charcoal: the numeral 03 at large size, the '
                 'Act pillar icon, the headline How do you take part? and a line on what the part covers. The page’s '
                 'words follow below.'),
    'action': ('Page {n} of Research brief 01, four moves on Newsprint: the headline and four short moves split by the '
               'ampersand divider, with notes in the margin. The page’s words follow below.'),
    'meeting': ('Page {n} of Research brief 01, the meeting on Newsprint: the date November 10 at large size with the '
                'day, year, time and room, a card under a red band with the step to sign in by 6:45 p.m., and what to '
                'bring. The date and room are Illustrative, and the page’s words follow below.'),
    'after': ('Page {n} of Research brief 01, after the meeting on Newsprint: the headline and three short sections on '
              'what we will check, what the record can’t show yet and when we report. The page’s words follow '
              'below.'),
    'sources': ('Page {n} of Research brief 01, sources and methods on Newsprint: a table of six records and their '
                'sources, and a short section on our method. The sources are Illustrative, and the page’s words '
                'follow below.'),
    'notes': ('Page {n} of Research brief 01, about this brief on Newsprint: what is invented, how to cite the brief, '
              'the colophon, and our editorial signature across the foot. The page’s words follow below.'),
    'back': ('Page {n} of Research brief 01, the back cover on Charcoal: the wordmark, a large ampersand in signature '
             'red, our tagline set large, our reader promise and the four pillars. The page’s words follow below.'),
}
_ALTS_PHOTOGRAPH = {
    'cover': ('Page {n} of Research brief 01, the cover on Newsprint in its photograph form: our masthead with the issue '
              'number 01, the series line, the headline The decision behind the service., a line on what the brief '
              'follows, and a 3:2 placeholder for a photograph of a planning board meeting. Every figure, place and '
              'person in the brief is Illustrative, and the page’s words follow below.'),
    'question': ('Page {n} of Research brief 01, a narrative page on Newsprint in its photograph form: the headline, a '
                 'pull quote from an Illustrative resident with her name under it, a 3:1 placeholder for a photograph '
                 'of a kitchen table at night, and three short columns of text. The page’s words follow below.'),
}

# ================================================================================================ the charts' words
# For the data lead's specs (DV15-4): each spec's own words, keyed by spec id. `page` names the page whose anatomy
# (evidence label, grade line, measure line, reading guide, notes, source line, chart label) the spec prints;
# chart_words(id) merges them. The data lead's proposals of 01:32 UTC are taken, with the changes in the editor's notes.
CHARTS = {
    # The indicator row: the summary template's rail for a 12- or 16-page issue (DV15-10); no page of this issue.
    'S99': {
        'page': None,
        'reader_question': 'What figures does the brief rest on?',
        'title': 'The brief rests on four invented figures.',
        'measure_line': ('Four invented figures from the brief’s pages, in units of the service’s budget, steps on '
                         'the route now and units of one household’s income'),
        'figures': [['100', 'units for the service'], ['40', 'units for public hours'],
                    ['4', 'steps from question to published answer'], ['20', 'units a household has left after the bills']],
        'alt': ('Four invented figures in a row, each with its caption: 100 units for the service; 40 units for public '
                'hours; 4 steps from question to published answer; 20 units a household has left after the bills.'),
        'table_caption': 'The brief’s four invented figures',
        'table_head': ['Figure', 'What it counts'],
    },
    'S100': {
        'page': 'route',
        'title': 'Every step belongs to someone.',
        'reader_question': ('Who acts at each step from a resident’s question to a published answer, and where can '
                            'the public take part?'),
        'measure_line': ('The steps from a resident’s question to a published answer, with who acts at each and where '
                         'the public can take part'),
        'alt': ('A drawing of the four steps from a resident’s question to a published answer, each naming who acts: '
                '1, question filed, by the resident; 2, on the agenda, by the town clerk, where the public can ask for '
                'a place on the agenda; 3, council meeting, by the council, where the public can speak during public '
                'comment; 4, decision published, by the council office.'),
        'table_caption': 'The four steps from a question to a published answer, in order',
        'table_head': ['Step', 'Name', 'Who acts', 'What happens', 'Where you can take part'],
        'public_empty': 'Not at this step',
        'phone_note': 'Where four lanes do not fit, the steps run down one column, each naming who acts.',
    },
    'S101': {
        'page': 'budget',
        'title': 'Public hours get 40 of the service’s 100 units.',
        'reader_question': 'How does the service’s budget split among its uses?',
        'alt': 'Bar chart of the service’s 100 units by use: public hours 40, the dark bar, facilities 35 and access 25.',
        'table_caption': 'The service’s 100 units by use',
    },
    'S102': {
        'page': 'budget',
        'alt': 'Table of the service’s 100 units by use: public hours 40, facilities 35, access 25, total 100.',
        'table_caption': 'The service’s 100 units by use',
    },
    'S103': {
        'page': 'revised_route',
        'title': 'The route now takes four recorded steps, one fewer than the earlier route’s five.',
        'reader_question': 'How did the route from a question to a published answer change in March 2026?',
        'measure_line': ('The two routes from a resident’s question to a published answer, before and after the '
                         'town’s March 2026 revision, each with its recorded steps and who acts'),
        'alt': ('Two cards side by side. The earlier route: 5 recorded steps, one of them, a committee hearing, never '
                'held. The route now: 4 recorded steps, each with a named owner, all of them held.'),
        'table_caption': 'The two routes, step by step',
    },
    # The figure in its context: the case study template's form for other issues (DV15-10).
    'S104': {
        'page': None,
        'title': 'One household keeps 20 of its 100 units after the bills.',
        'reader_question': 'How much does one household have left after the bills?',
        'measure_line': 'Units of one household’s income in one month, each one percent of what it brings in.',
        'alt': ('The figure 20, units left after the bills, beside three bars on a scale of 100: housing 35, other costs '
                '45 and left over 20.'),
        'bars_title': 'Where its 100 units go',
        'table_caption': 'One household’s month, in units of its 100',
    },
    'S105': {
        'page': 'household',
        'alt': 'Table of one household’s month in units of its 100: income 100, housing 35, other costs 45, left over 20.',
        'table_caption': 'One household’s month, in units of its 100',
    },
    'S108': {
        'page': 'household',
        'title': 'One household keeps 20 of its 100 units after the bills.',
        'reader_question': 'How much of one household’s income is left after the bills?',
        'steps': ['Income', 'Housing', 'Other costs', 'Left over'],
        'alt': ('A waterfall of one household’s month in units of its 100: income 100, then housing takes 35 and other '
                'costs take 45, leaving 20.'),
        'table_caption': 'One household’s month, in units of its 100',
    },
    'S109': {
        'page': 'day',
        'title': 'Open hours end before free hours begin.',
        'reader_question': 'When is the service open, and when is the household free?',
        'alt': ('A grid of one weekday in eight two-hour blocks from 7 a.m. to 11 p.m.: the service is open in the four '
                'blocks from 9 a.m. to 5 p.m. and the household is free in the block from 7 to 9 p.m., so no block '
                'holds both.'),
        'table_caption': 'One weekday in two-hour blocks',
    },
    'S110': {
        'page': 'timeline',
        'title': 'Eleven months separate the budget from the meeting.',
        'reader_question': 'When did each step happen, and what is still to come?',
        'alt': ('A timeline of seven dated steps from December 9, 2025 to January 12, 2027: the budget, the clerk’s '
                'revision of the route, the resident’s question, its place on the agenda, this brief, the council '
                'meeting of November 10, 2026 and our report, with the dates after October 26, 2026 marked as '
                'scheduled.'),
        'table_caption': 'The decision, date by date',
        'table_head': ['Date', 'Who acts', 'What happens'],
    },
}


def chart_words(sid):
    """One spec's words: its own keys, with its page's anatomy where the spec does not set them."""
    c = copy.deepcopy(CHARTS[sid])
    if c.get('page'):
        p = PAGES[c['page']]
        for k in ('evidence_label', 'grade_line', 'measure_line', 'reading_guide', 'notes', 'source_line',
                  'chart_label', 'table', 'bars', 'steps', 'lanes', 'cards', 'counts', 'events', 'rows', 'blocks',
                  'mark', 'today', 'scheduled', 'figure', 'figure_words', 'context_bars'):
            if k in p and k not in c:
                c[k] = p[k]
    return c


# ================================================================================================ the reader (DD15a-3)
READER = {
    'above': 'The brief runs to {N} pages of US Letter, 8.5 by 11 in. Wide screens show facing pages, as the printed '
             'booklet opens, and narrow screens show one page at a time.',
    'heading': 'Research brief 01, page by page',
    'group': 'Turn the pages',
    'previous': 'Previous page',
    'next': 'Next page',
    'first_reason': 'This is the first page.',
    'last_reason': 'This is the last page.',
    'status_one': 'Page {n} of {N}: {name}',
    'status_spread': 'Pages {a} and {b} of {N}: {name_a}, and {name_b}',
    'loading': 'Loading page {n} of {N}: {name}.',
    'failed': 'Page {n} of {N} did not load. Reload this page to try again.',
    'size_legend': 'Page size',
    'size_fit': 'Fit width',
    'size_full': 'Full size',
    'full_one': 'Page {n} at full size',
    'full_spread': 'Pages {a} and {b} at full size',
    'scroll_hint': 'Wider than this column. Scroll the frame sideways to see all of it.',
    'words_one': 'Page {n} as text',
    'words_spread': 'Pages {a} and {b} as text',
    'true_size': 'Open page {n} at true size',
    'file': '({type}, {size})',
    'show_button': 'Show page {n}: {name}',
    'show_button_words': '{n} {name}',
    'contents_row_alt': 'Pages 1 to {N} in order: {pages}.',
    'contents_row_item': '{n} {name}, {tone}',
    'full_screen_heading': 'Research brief 01, page by page',
    'full_screen_close': 'Close',
    'pdf_title': SERIES['pdf_title'],
}

# ================================================================================================ the kit sample A03
# Chat 15a's section 7, for specs/a03-report-page.json. Page 3's own words are the summary's above.
A03 = {
    'section_label': 'Key findings',
    'title': 'Oath & Action, Research brief 01, page 3: Key findings (studio sample)',
    'alt': ('A sample of page 3 of Oath & Action’s Research brief 01, key findings, on US Letter: the lockmark and the '
            'label Key findings at the head, the headline A useful question has a clear address., an intro about a '
            'town’s budget for one public service, and three findings side by side, headed Where the money goes, Who '
            'decides and Why the hours matter, each led by an invented figure, 40, 4 and 20, under one Illustrative '
            'data label.'),
    'plate_line': ('Every figure on the page is invented, as our fifth edition printed it, and the label at the '
                   'page’s head says so.'),
    'census_note': ('V5’s full words replace the four completions (chat 15a, '
                    '`work/handoffs/phase-4/20261201_Chapter-24-25-Words.md`, section 7), and chat 15 makes page 3 the '
                    'key findings of the twenty-page brief; every figure is invented and labeled (DR-353, DR-360).'),
}

# ================================================================================================ chapter words (item 4)
W = {}
R = {}


# ================================================================================================ helpers
def numbers():
    """Slug -> page number, from ORDER."""
    return {slug: i + 1 for i, slug in enumerate(ORDER)}


def _resolve(obj, nums):
    if isinstance(obj, str):
        return obj.format_map(nums) if '{' in obj else obj
    if isinstance(obj, list):
        return [_resolve(x, nums) for x in obj]
    if isinstance(obj, dict):
        return {k: _resolve(v, nums) for k, v in obj.items()}
    return obj


def _side(n):
    return 'recto' if n % 2 else 'verso'


def _page(slug):
    nums = numbers()
    total = len(ORDER)
    n = nums[slug]
    page = _resolve(copy.deepcopy(_PAGES[slug]), nums)
    page['number'] = n
    page['slug'] = slug
    page['side'] = _side(n)
    page['read_aloud'] = READER['status_one'].format(n=n, N=total, name=page['name'])
    page['bookmark'] = page['name']
    inside = [nums[x] for x in ORDER if x not in ('cover', 'contents', 'back')]
    fill = {'n': n, 'first_inside': min(inside), 'last_inside': max(inside)}
    page['alt'] = _ALTS[slug].format_map(fill)
    if slug in _ALTS_PHOTOGRAPH:
        page['alt_photograph'] = _ALTS_PHOTOGRAPH[slug].format_map(fill)
    if 'foot' not in page:
        # Rectos inside a part name the part; versos, and pages outside the parts, carry the publication line.
        part = next((a for a in ACTS if slug in a['pages']), None)
        line = f'{part["label"]}: {part["name"]}' if part and n % 2 else SERIES['foot_line']
        page['foot'] = {'line': line, 'folio': str(n)}
    if page.get('entries') == 'from ORDER':
        page['entries'] = [
            {'section': _PAGES[s].get('section_number'), 'name': _PAGES[s]['name'], 'page': str(nums[s])}
            for s in ORDER if s not in ('cover', 'contents', 'back')]
    if page.get('groups') == 'from ACTS':
        grouped = {x for a in ACTS for x in a['pages']}
        page['before_groups'] = [{'name': _PAGES[s]['name'], 'page': str(nums[s])}
                                 for s in ORDER if s not in grouped and s not in ('cover', 'contents', 'back')]
        page['after_groups'] = [{'name': _PAGES[s]['name'], 'page': str(nums[s])} for s in END_MATTER]
        page['before_groups'] = [x for x in page['before_groups'] if x['name'] not in
                                 {_PAGES[s]['name'] for s in END_MATTER}]
        page['groups'] = [{'numeral': a['numeral'], 'label': a['label'], 'name': a['name'],
                           'page': str(nums[a['pages'][0]]),
                           'entries': [{'name': _PAGES[s]['name'], 'page': str(nums[s])} for s in a['pages'][1:]]}
                          for a in ACTS]
    return page


def page_words(which='all'):
    """One page by slug or number, or every page in order with 'all'."""
    if which == 'all':
        return [_page(s) for s in ORDER]
    if isinstance(which, int) or str(which).isdigit():
        return _page(ORDER[int(which) - 1])
    return _page(which)


def reader_lists():
    """The reader's words for this edition: each page's status, and the contents row's alt."""
    total = len(ORDER)
    pages = page_words('all')
    tone = {'light': 'light', 'dark': 'dark', 'prussian': 'dark blue'}
    items = '; '.join(READER['contents_row_item'].format(n=p['number'], name=p['name'], tone=tone[p['tone']])
                      for p in pages)
    return {
        'above': READER['above'].format(N=total),
        'contents_row_alt': READER['contents_row_alt'].format(N=total, pages=items),
        'status': {p['number']: p['read_aloud'] for p in pages},
    }


PAGES = {s: _page(s) for s in ORDER}

# A03 is page 3 on the report's system (DD15a-2.9): its headline, intro, sections and figures are the summary's own.
A03.update({
    'sources': PAGES['summary']['source_line'],
    'headline': PAGES['summary']['headline'],
    'intro': PAGES['summary']['intro'],
    'sections': [{'head': x['head'], 'text': x['text']} for x in PAGES['summary']['parts']],
    'figures': [{'figure': x['figure'], 'words': x['words']} for x in PAGES['summary']['figures']],
    'chart_label': LABEL_DATA,
    'label': LABEL,
    'series': SERIES['foot_line'],
})

# ================================================================================================ A44, whole
# Engineer R reads the pages in this file's own shape (R15-C2 as amended at 01:26 UTC); the design director's
# generator takes `report` and `pacing_alt` from here (DD15-C1).
def a44_words():
    """The whole report: report, pages in reading order, the reader's words under R15-C2's names, pacing_alt."""
    lists = reader_lists()
    return {
        'report': {'title': SERIES['pdf_title'], 'foot': SERIES['foot_line'], 'illustrative': LABEL,
                   'illustrative_data': LABEL_DATA, 'placeholder': 'Placeholder'},
        'pages': page_words('all'),
        'reader': {
            'heading': READER['heading'], 'group': READER['group'], 'above': lists['above'],
            'previous': READER['previous'], 'next': READER['next'],
            'first': READER['first_reason'], 'last': READER['last_reason'],
            'size_legend': READER['size_legend'], 'fit': READER['size_fit'], 'full': READER['size_full'],
            'status_one': READER['status_one'].replace('{N}', '{total}'),
            'status_two': READER['status_spread'].replace('{N}', '{total}'),
            'loading': READER['loading'].replace('{N}', '{total}'),
            'failed': READER['failed'].replace('{N}', '{total}'),
            'frame_one': READER['full_one'], 'frame_two': READER['full_spread'], 'hint': READER['scroll_hint'],
            'words_one': READER['words_one'], 'words_two': READER['words_spread'], 'true_size': READER['true_size'],
            'file': READER['file'], 'show_button': READER['show_button'],
            'show_button_words': READER['show_button_words'], 'contents_row_alt': lists['contents_row_alt'],
        },
        'pacing_alt': pacing_alt(),
    }


def pacing_alt():
    """The pacing strip's one alt (DD15a-3.4): the pages in order, the spreads and the dark beats."""
    nums = numbers()
    dark = [s for s in ORDER if _PAGES[s]['tone'] != 'light']
    beats = []
    for s in dark:
        part = next((a for a in ACTS if a['pages'][0] == s), None)
        if part:
            ground = 'Prussian' if _PAGES[s]['tone'] == 'prussian' else 'Charcoal'
            beats.append(f'page {nums[s]} opens {part["label"].lower()} on {ground}'
                         + (', our dark blue' if ground == 'Prussian' else ''))
        else:
            beats.append(f'page {nums[s]}, the {_PAGES[s]["name"].lower()}, closes the brief on Charcoal')
    words = ', '.join(beats[:-1]) + ' and ' + beats[-1] if len(beats) > 1 else beats[0]
    return (f'The {len(ORDER)} pages of Research brief 01 in a row, small, paired as the booklet opens, with the cover '
            f'and the back cover alone. Four pages are dark: {words}.' if len(dark) == 4 else
            f'The {len(ORDER)} pages of Research brief 01 in a row, small, paired as the booklet opens: {words}.')


if __name__ == '__main__':
    arg = sys.argv[sys.argv.index('--page') + 1] if '--page' in sys.argv else 'all'
    out = page_words(arg) if arg not in ('A44', 'charts') else None
    if arg == 'all':
        out = {'series': SERIES, 'locked': LOCKED, 'pages': out, 'reader': dict(READER, **reader_lists()), 'a03': A03}
    if arg == 'A44':
        out = {'A44': a44_words()}
    if arg == 'charts':
        out = {sid: chart_words(sid) for sid in CHARTS}
    print(json.dumps(out, ensure_ascii=False, indent=1))
