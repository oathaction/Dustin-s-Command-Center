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
    # Apply 3, B25 (FE12-07; DR-466): the brief's title, which the reading file, the reader and the citation repeat
    'pdf_title': 'Research brief 01: Who sets the hours?',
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
#     11 p.m. in eight two-hour blocks in the data file (S109 draws an hour a square): the service open in four (9 a.m. to 5 p.m.), the household free in one (7 to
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
# Rail entries (hand-over 2, section 2.1, as revised at 01:44 UTC): `kind` definition (head: the term), see (head:
# "See page N"; text one line of 22 characters at most), note (head: "Note") or source (head: "Source"); text 1 to 6
# lines of 22 characters; 1 to 6 entries a page; `anchor` names the main-field slot the entry sits beside. Pages 1, 3,
# 4, 8, 10, 12, 14, 16 and 20 take no rail.
_PAGES = {
    # ---------------------------------------------------------------------------------------------- 1, Cover
    'cover': {
        'name': 'Cover',
        'template': 'Cover',
        'tone': 'light',
        # Rule 01.21: the content label first, then the series' name after a middle dot.
        'kicker': 'Report · The Public Record',
        'label': LABEL,
        'issue_numeral': '01',
        # The three parts as cover lines (hand-over 3, R01 raised), and the date beside B.
        'acts': 'from ACTS',
        'date': 'October 2026',
        # Apply 3, B25 (FE12-07, FE4-09; DR-466): the title, and the paragraph with the service counter named once, in
        # the editor's trimmed form
        'title': ['Who sets', 'the hours?'],
        'dek': ('We follow one town’s budget for its service counter to the office that sets the hours, and to the '
                'meeting where you can ask about them.'),
        # Apply 3, B11 (FE12-02): the first label in the piece says what the word means. The page prints the label,
        # a colon and this sentence as one paragraph (the accessibility lead's R5); every later label stays one word
        'label_meaning': ('we invented everything in this brief, from the town to its figures, to show how a brief '
                          'works.'),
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
        # Hand-over 3: `entries` are the pages outside the parts (`section` None), each by its one name; `acts` are the
        # three parts, each its `numeral`, `name`, opener's `page` and `entries`. The booklet map brackets each part
        # by its name and the two pages after the parts by `map_end`.
        'entries': 'from ORDER',
        'acts': 'from ACTS',
        'map_end': 'Back pages',
    },
    # ---------------------------------------------------------------------------------------------- 3, Key findings
    # The executive summary template, named Key findings in this issue (hand-over 3): one finding for each part, led
    # by its figure, which the data lead's file holds (day_week, the budget's public hours, meeting-speaker-minutes).
    'summary': {
        'name': 'Key findings',
        'template': 'Executive summary',
        'tone': 'light',
        'kicker': 'Key findings',
        'label': LABEL,
        # Apply 3 (FE12-06): the headline states the brief's answer
        'headline': ['The council sets the hours', 'and hears the public', 'on November\u00a010.'],
        # Apply 3: one intro for four findings, in three lines of 418 pt (the design director's Spec 8). The service
        # counter is named once (FE4-09, which B25 approved by name), each unit is one percent of its budget (FE3-14's
        # small form, FE12-06), and the resident's question closes it (FE4-16)
        'intro': ('A town funds a service counter, where residents pay bills and file permits. We count its budget as '
                  '100 units, so each unit is one percent of it. A resident asks who set its hours.'),
        'evidence_label': 'Illustration',
        'grade_line': 'From the town’s records, as this brief draws them',
        'chart_label': LABEL_DATA,
        'findings': [
            # Apply 3 (FE12-06): the line under the numeral finishes the figure, and the head gives the reason
            {'figure': '0', 'unit': 'hours open each week while Maria\u00a0T. is free',
             'head': 'The service closes at 5\u00a0p.m. on weekdays',
             'text': ('The service keeps its hours from 9\u00a0a.m. to 5\u00a0p.m. on weekdays, while Maria T. is at work. She '
                      'is free from 7 to 9\u00a0p.m., after it closes.'),
             'pages': 'Part one, pages {opener_1} to {day}'},
            {'figure': '40', 'unit': 'units of 100', 'head': 'Pay for public hours',
             'text': ('The council sets the service’s hours, and 40 of its 100 units pay for them. Since March 2026, '
                      'a resident’s question reaches the council in four steps, one fewer than before.'),
             'pages': 'Part two, pages {opener_2} to {timeline}'},
            {'figure': '3', 'unit': 'minutes a speaker', 'head': 'At public comment on\u00a0November\u00a010',
             'text': ('Public comment opens the council’s meeting at 7\u00a0p.m. Sign in by 6:45\u00a0p.m. to speak, and page '
                      '{after} says what we check once the council decides.'),
             'pages': 'Part three, pages {opener_3} to {after}'},
        ],
        # Kept for the alt and the table.
        'rail_title': 'Each finding rests on one invented figure.',
        'source_line': 'Source: pages {day}, {budget} and {meeting} of this brief, which name their invented records.',
    },
    # ---------------------------------------------------------------------------------------------- 4, Part one
    'opener_1': {
        'name': 'The question',
        'template': 'Section opener',
        'tone': 'dark',
        'section_number': '01',
        'act': 'Part one',
        'kicker': 'The question',
        'label': LABEL,
        'title': ['Who do they', 'answer to?'],
        'pillar': 'Explain',
        'pillar_read_aloud': 'Explain pillar mark',
        # Apply 3, B25 (FE4-09): the service counter named once
        'dek': ('One resident wants to know who sets the hours at her town’s service counter. Her question comes '
                'first, then what those hours cost one household.'),
    },
    # ---------------------------------------------------------------------------------------------- 5, Narrative
    # Short form as published (hand-over 3): the quote heads the page, and chat 15a's headline becomes the first
    # part's head. `headline` serves the photograph form alone (Rule 24.8's plate).
    'question': {
        'name': 'A resident’s question',
        'template': 'Narrative',
        'tone': 'light',
        'kicker': 'A resident’s question',
        'label': LABEL,
        'headline': ['The hours a service keeps', 'shape a resident’s day.'],
        # Apply 3, B25 (FE4-03; DR-466): her question stands in the quotation's place
        'quote': ('“The doors close at 5\u00a0p.m., and I am not free until 7. Who set those hours, and what did they '
                  'look at?”'),
        'attribution': 'Maria T., a resident and home health aide',
        'columns': [
            {'head': 'Who sets the hours',
             'text': ('Her question asks who sets the hours and on what evidence, so an office can answer it. Page '
                      '{route} names that office and the steps its procedure sets.')},
            {'head': 'Where to take part',
             'text': ('The town clerk’s procedure gives a resident two ways in: a question placed on the council’s '
                      'agenda, and a turn to speak during public comment, which opens each meeting. The council '
                      'office, the council’s staff, then publishes the answer with its reasons.')},
            {'head': 'After the decision',
             'text': ('Once the council decides, we go back to the record and report whether the step it named '
                      'happened, as page {after} sets out.')},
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
            {'kind': 'definition', 'head': 'Agenda', 'anchor': 'columns[1]',
             'text': 'The council’s business for a meeting, which the clerk sets.'},
            {'kind': 'definition', 'head': 'Public comment', 'anchor': 'columns[1]',
             'text': 'When residents speak at a council meeting. It opens each one.'},
            {'kind': 'see', 'head': 'See page {route}', 'anchor': 'columns[0]', 'text': 'every step and owner'},
        ],
    },
    # ---------------------------------------------------------------------------------------------- 6, Case study
    # Hand-over 3: the case study's spread follows page 5's Maria T., named here once, her month on page 6 and her day
    # on page 7. Every word sits in a slot the page draws; the chat 15a notes became the intro and the rail.
    'household': {
        'name': 'One household',
        'template': 'Case study',
        'tone': 'light',
        'kicker': 'One household',
        'label': LABEL,
        'headline': ['What remains', 'after the bills?'],
        # Apply 3 (FE4-16), in two lines of 418 pt as page 7's intro beside it (the design director's Spec 8): the
        # headline above already says "after the bills". The kit set the first form in three lines, ending on
        # "a stock." (Engineer P, 21:46 UTC), so this one leaves 19 pt or more at the end of each line by advance widths
        'intro': ('Maria T.’s household brings in 100 units a month, and 20 are left. Income is a flow, and savings '
                  'build up as a stock.'),
        'evidence_label': 'Illustration',
        'grade_line': 'From her household’s budget for one month',
        'figure': '20',
        'unit': 'units of 100 left after the bills',
        'chart_title': ['Maria T.’s household', 'keeps 20 units of 100', 'after the bills.'],
        'measure_line': 'Units of her household’s income in one month, each one percent of what it brings in.',
        'chart_label': LABEL_DATA,
        'figure_words': 'units left after the bills',
        'context_bars': [
            {'label': 'Housing', 'value': 35},
            {'label': 'Other costs', 'value': 45},
            {'label': 'Left over', 'value': 20},
        ],
        'source_line': 'Source: Her household’s budget, October 2026.',
        # The table sits in the rail (hand-over 3), its names at most 14 characters.
        'table': {'head': ['One month', 'Units'],
                  'rows': [['Income', '100'], ['Housing', '35'], ['Other costs', '45']],
                  'total': ['Left over', '20']},
        'rail': [
            # The atlas glossary's words for the two terms (chat 15a's R09.13).
            {'kind': 'definition', 'head': 'Flow', 'anchor': 'intro', 'text': 'An amount arriving or leaving over a period.'},
            # One line, so the rail ends by 693 (Engineer R, 02:28 UTC): 92 pt of the rail's 117 (static Inter 400,
            # 10 pt). The glossary's "An amount built up over time" in Flow's form; the intro gives savings as the
            # example (CE-5).
            {'kind': 'definition', 'head': 'Stock', 'anchor': 'intro', 'text': 'An amount built up.'},
        ],
    },
    # ---------------------------------------------------------------------------------------------- 7, Case study, 2
    'day': {
        'name': 'One weekday',
        'template': 'Case study',
        'tone': 'light',
        'kicker': 'One weekday',
        'label': LABEL,
        'headline': ['Open hours end', 'before free hours begin.'],
        # Apply 3, B25 (FE4-10): what a visit costs, from the data file's row for her paid hours (200 a month, so two
        # hours cost one unit of her household's 100, exactly; the data check reads this sentence). Two lines of 418 pt
        # (the design director's Spec 8), so the finding's opening clause gives way to the headline above it
        'intro': 'A visit takes unpaid time off. Two hours cost her one of the 20 units she keeps each month.',
        'evidence_label': 'Illustration',
        'grade_line': 'From the service’s posted hours and her work schedule',
        'figure': '0',
        'unit': 'hours a week, open while she is free',
        'chart_title': ['She is free for none', 'of the 40 hours a week', 'the service is open.'],
        'measure_line': 'One weekday, 7\u00a0a.m. to 11\u00a0p.m., hour by hour: the service’s open hours and her free hours.',
        'chart_label': LABEL_DATA,
        'figure_words': 'hours a week when the service is open and she is free',
        'reading_guide': ('The top row marks each hour the service is open, and the row under it each hour she is free. '
                          'No hour holds both.'),
        'rows': ['The service is open', 'Maria T. is free'],
        'blocks': ['7 to 9 a.m.', '9 to 11 a.m.', '11 a.m. to 1 p.m.', '1 to 3 p.m.', '3 to 5 p.m.', '5 to 7 p.m.',
                   '7 to 9 p.m.', '9 to 11 p.m.'],
        'mark': 'Yes',
        'source_line': 'Source: Town website, the service’s posted hours, October 2026; her work schedule, October 2026.',
        'table': {'head': ['Two hours', 'Service open', 'She is free'],
                  'rows': [['7 to 9 a.m.', 'No', 'No'], ['9 to 11 a.m.', 'Yes', 'No'],
                           ['11 a.m. to 1 p.m.', 'Yes', 'No'], ['1 to 3 p.m.', 'Yes', 'No'],
                           ['3 to 5 p.m.', 'Yes', 'No'], ['5 to 7 p.m.', 'No', 'No'], ['7 to 9 p.m.', 'No', 'Yes'],
                           ['9 to 11 p.m.', 'No', 'No']],
                  'total': ['Hours', '8', '2']},
        'rail': [
            {'kind': 'note', 'head': 'Note', 'anchor': 'chart_title',
             'text': 'The 40 units for public hours keep the service open 40 hours a week (page {budget}).'},
            {'kind': 'note', 'head': 'Note', 'anchor': 'measure_line',
             'text': 'An ordinary weekday, with no holiday. The service keeps these hours every weekday.'},
            {'kind': 'see', 'head': 'See page {meeting}', 'anchor': 'measure_line', 'text': 'the 7\u00a0p.m. meeting'},
        ],
    },
    # ---------------------------------------------------------------------------------------------- 8, Part two
    'opener_2': {
        'name': 'The record',
        'template': 'Section opener',
        'tone': 'prussian',
        'section_number': '02',
        'act': 'Part two',
        'kicker': 'The record',
        'label': LABEL,
        'title': ['What does the', 'record show?'],
        'pillar': 'Track',
        'pillar_read_aloud': 'Track pillar mark',
        'dek': ('The next five pages read the town’s record: who decides, what the money buys, and what changed and '
                'when.'),
    },
    # ---------------------------------------------------------------------------------------------- 9, Reading key
    # Hand-over 3, T14: the specimen block is page 11's own parts, read from page 11's keys; here the eight parts'
    # names and run-in explanations (at most 44 characters with the name), the four labels and the pointer.
    'reading_key': {
        'name': 'Reading the evidence',
        'template': 'Reading key',
        'tone': 'light',
        'kicker': 'Reading the evidence',
        'label': LABEL,
        # Answers page 8's question across the spread (the creative director's Should 11).
        'headline': ['A label says how much', 'a chart’s record can show.'],
        # Apply 3 (FE8-13): the promise the pages keep
        'intro': ('Each chart that follows is built from these parts. Red marks one thing: the step on page '
                  '{meeting}.'),
        'example': 'page {budget}',
        # The specimen draws page 11's bars alone, so its reading guide names only what it shows (addendum 7.4);
        # page 11's own guide serves its spread with page 10.
        'specimen_reading_guide': 'Each bar is one use the budget names, drawn from zero; public hours is the dark bar.',
        'parts': [
            {'name': 'Evidence line', 'explain': 'its kind and its record'},
            {'name': 'Title', 'explain': 'the finding, in one sentence'},
            {'name': 'Measure line', 'explain': 'what is counted, in what unit'},
            {'name': 'Reading guide', 'explain': 'how to read the drawing'},
            {'name': 'Chart label', 'explain': 'marks invented numbers'},
            {'name': 'The drawing', 'explain': 'the marks, drawn to scale'},
            {'name': 'Notes', 'explain': 'what the chart can’t show'},
            {'name': 'Source line', 'explain': 'whose record it is'},
        ],
        'labels_head': 'Every chart opens on one of four labels.',
        # Rule 13.1's four, each with a plain gloss of two lines at most in the band's 117 pt (static Inter 400,
        # 10 pt, greedy wrap; CE-4: the band now draws all four).
        'labels': [
            {'label': 'Finding', 'gloss': 'A measured result, with a source and a period'},
            {'label': 'Association', 'gloss': 'A pattern, with no cause shown'},
            {'label': 'Estimate', 'gloss': 'A figure that rests on a model’s assumptions'},
            {'label': 'Illustration', 'gloss': 'Invented values that show how a brief works'},
        ],
        'invented_pointer': 'Page {sources} lists what in this brief is invented.',
    },
    # ---------------------------------------------------------------------------------------------- 10, System map
    # The full-page form (hand-over 4): the drawing in four lanes and no headline. Apply 3, B24 (FE8-01): the page
    # prints S100's own title and reading guide, read from the chart's spec (CHARTS['S100']), so they are typed once.
    'route': {
        'name': 'The route',
        'template': 'System map',
        'tone': 'light',
        'kicker': 'The route',
        'label': LABEL,
        'evidence_label': 'Illustration',
        'grade_line': 'From the town clerk’s procedure, revised March 2026',
        'headline': None,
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
        'source_line': 'Source: Town clerk, public comment procedure, section 3, revised March 2026.',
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
        # The center spread's headline (hand-over 4; the creative director's Must 1).
        'headline': ['The council sets the hours', 'that 40 of 100 units buy.'],
        # Apply 3, B24 (FE8-01): page 10 now carries its own guide, so this one reads page 11's bars alone
        'reading_guide': 'Public hours is the dark bar.',
        'chart_title': 'Public hours get 40 of the service’s 100 units.',
        'measure_line': 'Units of the service’s budget, each one percent of the 100 units the town sets aside.',
        'chart_label': LABEL_DATA,
        'bars': [
            {'label': 'Public hours', 'value': 40, 'value_text': '40 units', 'named': True},
            {'label': 'Facilities', 'value': 35, 'value_text': '35 units', 'named': False},
            {'label': 'Access', 'value': 25, 'value_text': '25 units', 'named': False},
        ],
        'notes': 'How much a town sets aside for a service does not, by itself, show how good the service is.',
        'source_line': 'Source: Town budget for fiscal 2026, table 4.',
        'aside': {'head': 'What the units can’t show',
                  'text': ('Pages {household} and {day} follow one resident who can’t use the hours the money buys. '
                           'The town’s counter log would count visits per open hour, and page {after} says we have '
                           'asked for it.')},
        # The table sits in the rail (hand-over 4), then one definition.
        'table': {'head': ['Use', 'Units'],
                  'rows': [['Public hours', '40'], ['Facilities', '35'], ['Access', '25']],
                  'total': ['Total', '100']},
        'rail': [
            # One entry fits under the table (610.5 to 693 pt; the main session's ruling, 04:41 UTC). CE-14: what the
            # third bar buys, in the invented record; Facilities reads as it says. The measure line and page 3 give a
            # unit's sense, so Unit's entry gives way, and its one other fact, the budget year, joins this one. Head
            # and five lines at 117 pt (static Inter 400, 10 pt, greedy wrap), the last on 679.25.
            {'kind': 'definition', 'head': 'Access', 'anchor': 'measure_line',
             'text': 'Help to reach the service, such as translation. Fiscal 2026 runs January to December.'},
        ],
    },
    # ---------------------------------------------------------------------------------------------- 12, Comparison
    'revised_route': {
        'name': 'The revised route',
        'template': 'Comparison',
        'tone': 'light',
        'kicker': 'The revised route',
        'label': LABEL,
        # CR-S2: page 12's evidence line, as pages 10, 11 and 13 carry one.
        'evidence_label': 'Illustration',
        'grade_line': 'From the town clerk’s procedure, before and after March 2026',
        'headline': ['One step shorter,', 'with the results still to check.'],
        # Apply 3 (FE4-07): the obstacle first
        'intro': ('Until March 2026 a question went to a committee that held no hearing on it. Now it goes on the '
                  'council’s agenda in four recorded steps.'),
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
        # Chat 15a's subhead and paragraph moved to page 17's second part (hand-over 4).
    },
    # ---------------------------------------------------------------------------------------------- 13, Timeline
    'timeline': {
        'name': 'The timeline',
        'template': 'Timeline',
        'tone': 'light',
        'kicker': 'The timeline',
        'label': LABEL,
        'evidence_label': 'Illustration',
        'grade_line': 'From the town’s records, December 2025 to October 2026',
        'headline': ['Eleven months pass from', 'budget to meeting.'],
        'intro': 'The council set the budget in December 2025, and the clerk changed the route in March 2026.',
        'chart_label': LABEL_DATA,
        'events': [
            {'date': 'December 9, 2025', 'who': 'Council',
             'text': ('The council adopts the town’s budget for fiscal 2026, with 100 units for the service and 40 of '
                      'them for public hours.')},
            {'date': 'March 3, 2026', 'who': 'Town clerk',
             'text': ('The town clerk revises the public comment procedure, and the route from a question to an answer '
                      'drops from five steps to four.')},
            {'date': 'September 15, 2026', 'who': 'Resident',
             # Apply 3, B25 (FE4-01): Maria T. by name; the data file's timeline-3 row says the same
             'text': 'Maria T. sends the town clerk her question about the hours.'},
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
        # The evidence reader's point: our January 2027 report is ours to move, so the note names the council's meeting.
        'notes': 'Dates after this brief’s date, October 26, 2026, are scheduled, and the council can move its meeting.',
        'source_line': ('Source: Town budget for fiscal 2026, adopted December 9, 2025; Town clerk, public comment '
                        'procedure, section 3; Council agenda for November 10, 2026; our plan for the follow-up, January '
                        '2027.'),
        'rail': [
            # The office's own account of its decision, as the invented record holds it (Rule 01.22; addendum 7.1).
            {'kind': 'note', 'head': 'Note', 'anchor': 'notes',
             'text': 'The March 2026 procedure gives the clerk’s reason: the committee heard none of its questions.'},
            {'kind': 'see', 'head': 'See page {meeting}', 'anchor': 'source_line', 'text': 'the meeting'},
        ],
    },
    # ---------------------------------------------------------------------------------------------- 14, Part three
    'opener_3': {
        'name': 'What you can do',
        'template': 'Section opener',
        'tone': 'dark',
        'section_number': '03',
        'act': 'Part three',
        'kicker': 'What you can do',
        'label': LABEL,
        'title': ['How do you', 'take part?'],
        'pillar': 'Act',
        'pillar_read_aloud': 'Act pillar mark',
        # Apply 3, B25 (FE4-01); the no-break spaces keep three words on the last line (the line check's widow test)
        'dek': ('Maria T.’s question is on the council’s agenda for November\u00a010, and four moves put yours on '
                'the\u00a0same\u00a0route.'),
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
            {'numeral': '1', 'head': 'Find the office that decides.',
             'text': ('For the hours, that office is the town council. Read the procedure its clerk publishes for '
                      'public comment, which says when a resident can speak and what to hand to the clerk.')},
            {'numeral': '2', 'head': 'Name the evidence.',
             'text': ('Choose one measure and its period, such as visits per open hour in fiscal 2025 and 2026. Then '
                      'say what the record shows and where it stops.')},
            {'numeral': '3', 'head': 'Write one question.',
             'text': ('Ask about one decision, the reasons for it or your next chance to take part. The council meets '
                      'on the second Tuesday of each month, and public comment opens every meeting.')},
            {'numeral': '4', 'head': 'Check what happened.',
             'text': ('After the meeting, read the published decision and see whether the council took the step it '
                      'named.')},
        ],
        # The ampersand divider sits between finding out (moves 1 and 2) and taking part (moves 3 and 4); no words.
        'hinge_after_move': 2,
        # This issue's action page takes the no-card form: the meeting has a page of its own.
        'meeting': None,
        'rail': [
            {'kind': 'see', 'head': 'See page {route}', 'anchor': 'moves[0]', 'text': 'who decides'},
            {'kind': 'see', 'head': 'See page {budget}', 'anchor': 'moves[1]', 'text': 'the budget’s figures'},
            {'kind': 'definition', 'head': 'Visits per open hour', 'anchor': 'moves[1]',
             'text': 'How many people use the service in each hour it is open. The town’s counter log keeps the '
                     'count.'},
            {'kind': 'see', 'head': 'See page {meeting}', 'anchor': 'moves[2]', 'text': 'date, time and room'},
            {'kind': 'see', 'head': 'See page {after}', 'anchor': 'moves[3]', 'text': 'what we will check'},
            # Apply 3 (FE3-23; the research lead's F2, row 2.6; the design director's fix L4 of the look, stage 1):
            # the definition stands last in the rail, under "See page 17", in its short form, so the two
            # cross-references keep the moves they serve. The rail has no room for it beside move 2, which uses the term
            {'kind': 'definition', 'head': 'Fiscal year', 'anchor': 'moves[3]',
             'text': 'The 12 months a budget covers. Here, January to December 2026.'},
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
        # The ask card (hand-over 4, T16): under the wordless red band, the meeting's name, the day as a figure, the
        # date and time, the place and the step.
        'meeting': {
            'name': 'Town council meeting',
            'day': '10',
            # The big "10" carries the day, so the lines beside it name the weekday, month and year, and the time; the
            # reading PDF reads the block once as `date` (the creative director's first look, change 9).
            'date_lines': ['Tuesday', 'November 2026', '7 p.m.'],
            'date': 'Tuesday, November 10, 2026, 7\u00a0p.m.',
            'place': 'Council chamber, second floor',
            'step': 'Sign in with the town clerk by 6:45\u00a0p.m. to speak during public comment.',
        },
        'bring': {'head': 'What to bring',
                  'items': ['Your question, written in a sentence or two, with your name.',
                            'The figure you want the council to give, such as visits per open hour in fiscal 2025 '
                            'and 2026.',
                            'A copy for the town clerk, who adds it to the meeting’s record.']},
        'comment': {'head': 'How public comment runs',
                    'text': ('Public comment opens the meeting, and each speaker has three minutes, as section 3 of the '
                             'clerk’s procedure sets. If you can’t be there, send your question to the town clerk by '
                             'Monday, November 9, and the clerk adds it to the meeting’s record. '
                             # Apply 3, B25 (FE4-01): what Maria T. did, cut to keep the block to eight lines of
                             # 246 pt (the design director's Spec 8); page 13's list says the clerk put it there
                             'Maria T. is not free until 7\u00a0p.m., too late to sign in. Her question, sent on '
                             'September 15, is on this agenda.')},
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
        'check_head': 'What we will check',
        'checks': ['The council office publishes the decision with its reasons.',
                   'The council takes the step it names.',
                   'If the hours change, the service’s posted hours match the decision.'],
        # Chat 15a's R08.27 and R08.28, moved here from the comparison page (hand-over 4).
        'open_head': 'What the count leaves open',
        'open_text': ('A count of steps can’t show whether more people reached the service or whether the answer '
                      'helped them. We have asked the town for its counter log, listed on page {sources}.'),
        'report_head': 'When we report',
        # Apply 3, B25 (FE4-01): the second sentence, so the brief closes on the zero it opened with
        'report_text': ('On January 12, 2027, we publish the decision, the step and the counter log’s figures, or say '
                        'the log has not come. We also count again the hours a week the service is open while '
                        'Maria T. is free, which page {day} puts at zero.'),
        'rail': [
            {'kind': 'see', 'head': 'See page {revised_route}', 'anchor': 'open_text', 'text': 'the two routes'},
            {'kind': 'see', 'head': 'See page {sources}', 'anchor': 'open_text', 'text': 'the counter log’s row'},
            {'kind': 'see', 'head': 'See page {timeline}', 'anchor': 'report_text', 'text': 'every date'},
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
            # ST-12: "Read", the date we read each record, invented and on or before this brief's date, under the
            # page's label; each one line at 117 pt. The counter log is asked for and not yet read.
            'head': ['Record', 'Source', 'Read'],
            'rows': [
                ['Public comment procedure', 'Town clerk, public comment procedure, section 3, revised March 2026',
                 'October 19, 2026'],
                ['The service’s budget',
                 'Town budget, fiscal 2026, table 4, shown in units of one percent of the service’s budget',
                 'October 19, 2026'],
                ['The service’s hours', 'Town website, the service’s posted hours, October 2026', 'October 19, 2026'],
                ['Household example', 'Her household’s budget and her work schedule, October 2026',
                 'October 20, 2026'],
                ['Council agenda', 'Town clerk, council agenda for November 10, 2026', 'October 19, 2026'],
                ['Use of the service',
                 'Counter log, visits per open hour and residents served, fiscal 2025 and 2026. We have asked the town '
                 'for it, for our follow-up.', 'Not yet'],
            ],
        },
        'method': {'head': 'Method',
                   'text': ('We name every quantity and give it a period or a budget line. Bars start at zero on one '
                            'scale, and each chart prints its values on its marks or in a table beside it. The budget’s dollars '
                            'become units of one percent of the service’s budget, and hours come from the posted times '
                            'of one weekday.')},
        'invented': {'head': 'What is invented',
                     'text': ('Every figure, place, person, date and source in this brief is invented to show how a '
                              'brief works, and the label at the head of each page says so. A brief built on real '
                              'records lists each one here, with the date we read it.')},
    },
    # ---------------------------------------------------------------------------------------------- 19, About
    'notes': {
        'name': 'About this brief',
        'template': 'About this brief',
        'tone': 'light',
        'kicker': 'About this brief',
        'label': LABEL,
        'headline': ['This brief is', 'a worked example.'],
        'made_head': 'How we made it',
        'made_text': ('Research brief 01 is an issue of The Public Record, our series that follows a decision through '
                      'its record. Oath & Action wrote and designed it as a worked example, and page {sources} says what '
                      'is invented.'),
        'cite_head': 'How to cite it',
        'citation': ('Oath & Action, “Who sets the hours?” Research brief 01, The Public Record, October '
                     '2026.'),
        # Apply 3, B24 (FE8-08) under DR-489: two blocks between the citation and the colophon. The first is a
        # labeled slot that makes no commitment, in the form of the About page's slots (DR-479): the head, the slot's
        # label, and one sentence on what the part will hold. Dustin's own sentence goes in at relaunch. The second is
        # Illustrative under the page's label and prints.
        'correct_head': 'How to correct it',
        'correct_slot': {'label': 'Waiting for our editor’s words',
                         # two lines of 308 pt; the no-break spaces keep three words on the last (the widow test)
                         'text': 'This part will say how to send us a correction and where\u00a0it\u00a0goes.'},
        'next_head': 'What comes next',
        # Apply 3 (the accessibility lead's S3; the main session's ruling of 23:25 UTC): the one-word label beside
        # the head, drawn only if Spec 4 holds it with no new line; the block's date is invented
        'next_label': LABEL,
        'next_text': ('On January 12, 2027, we publish what the council decided and whether the step it named '
                      'happened, as page {after} sets out.'),
        # DR-102 and DR-308: the colophon names the editor as the contact and prints no address until the web
        # address is settled. "Cover:" and the cover photograph's caption join it once a photograph is commissioned.
        'colophon': ['Research brief 01 · The Public Record · October 2026',
                     'Contact: the editor',
                     'Set in Inter Tight, Inter and Lora',
                     'Printed in four colors on uncoated text and cover stock',
                     'Made to the Oath & Action brand guide, Edition 06'],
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
        # BR-S1: the mark between the pillars, set aria-hidden as the middle dot was; the pillars read in order.
        'pillar_separator': '→',
        'foot': None,
    },
}

# Each page's alt (AL15a-1): two sentences at most, and the page's words follow as live text. Written against the
# running order and hand-over 2, with addendum 7.1's Musts, as the reader shows each page: the cover in its crop-of-B
# form and page 5 in its short form, since a published issue prints no placeholder (Rule 16.8). The photograph forms,
# which Rules 24.5 and 24.8 show as plates, take `alt_photograph`. Rewritten when a later hand-over moves a part.
_ALTS = {
    'cover': ('Page {n} of Research brief 01, the cover on Newsprint: our masthead with the issue number 01, the series '
              'line, the title Who sets the hours? over a line on what the brief follows, its three parts and its date, '
              'and a large ampersand at the lower right, sunk through the page’s foot with its beak inside the trim. '
              'Every figure, place and person in the brief is Illustrative, and the page’s words follow below.'),
    'contents': ('Page {n} of Research brief 01, the contents on Newsprint: the headline, one line on what the brief '
                 'follows, the entry for the key findings, the brief’s three parts side by side, each under its '
                 'numeral with its pages, the two back pages, and a small map of the booklet’s twenty pages. The brief '
                 'is Illustrative, and the page’s words follow below.'),
    'summary': ('Page {n} of Research brief 01, key findings on Newsprint: the headline, an intro and three findings, '
                'one for each part of the brief, each led by a large figure, 0, 40 and 3, under one Illustrative data '
                'label. The page’s words follow below.'),
    'opener_1': ('Page {n} of Research brief 01, the opener of part one on Charcoal: the question Who do they answer '
                 'to? set large, the numeral 01, the Explain pillar icon and a line on what the part covers. The '
                 'part is Illustrative, and the page’s words follow below.'),
    'question': ('Page {n} of Research brief 01, a narrative page on Newsprint: a resident’s question set large as the '
                 'page’s head, her name under it, three short sections headed Who sets the hours, Where to take '
                 'part and After the decision, and notes in the margin. The question and the resident are '
                 'Illustrative, and the page’s words follow below.'),
    'household': ('Page {n} of Research brief 01, one household on Newsprint: the figure 20 set large, the chart’s '
                  'title, and three bars, housing 35 units, other costs 45 and left over 20, the last one dark, with a '
                  'table of the month and two definitions in the margin. Every figure is Illustrative, and the page’s '
                  'words follow below.'),
    'day': ('Page {n} of Research brief 01, one day, hour by hour, on Newsprint: the figure 0 set large, and a grid '
            'of one weekday, hour by hour, with the service open from 9 a.m. to 5 p.m. and the resident free from '
            '7 to 9 p.m. Every figure is Illustrative, and the page’s words follow below.'),
    'opener_2': ('Page {n} of Research brief 01, the opener of part two on Prussian, our dark blue: the question What '
                 'does the record show? set large, the numeral 02, the Track pillar icon and a line on what the part '
                 'covers. The part is Illustrative, and the page’s words follow below.'),
    'reading_key': ('Page {n} of Research brief 01, how to read the evidence on Newsprint: a small copy of one chart '
                    'with its parts named in the margin, the four evidence labels with what each means, and a line on '
                    'what red marks. The chart’s figures are Illustrative, and the page’s words follow below.'),
    'route': ('Page {n} of Research brief 01, the route to an answer on Newsprint, the left half of the center spread: '
              'the drawing’s title, Every step belongs to someone., and its reading guide, over four numbered steps '
              'across the whole page in four lanes, for the resident, the town clerk, the council and the council '
              'office, joined by arrows, with notes at steps 2 and 3 where the public can take part. '
              'Every item is Illustrative, and the page’s words follow below.'),
    'budget': ('Page {n} of Research brief 01, the budget on Newsprint, the right half of the center spread: the '
               'spread’s headline, three bars from one zero line with Public hours the dark bar at 40 units, a short '
               'section on what the units can’t show, and the table in the margin. Every figure on it is Illustrative, '
               'and the page’s words follow below.'),
    'revised_route': ('Page {n} of Research brief 01, the revised route on Newsprint: the counts 5 and 4 set large '
                      'with a note under each, over two cards, the earlier route of five steps and the route now of '
                      'four, each listing its steps and who acts. Every figure is Illustrative, and the page’s words '
                      'follow below.'),
    'timeline': ('Page {n} of Research brief 01, the decision date by date on Newsprint: one axis from December 2025 '
                 'to January 2027 with six numbered events, the same six as a numbered list in date order under it, '
                 'the council meeting of November 10, 2026 among them, a note that dates after this brief’s date of '
                 'October 26, 2026 are scheduled, and the clerk’s reason for the March change in the margin. Every '
                 'date is Illustrative, and the page’s words follow below.'),
    'opener_3': ('Page {n} of Research brief 01, the opener of part three on Charcoal: the question How do you take '
                 'part? set large, the numeral 03, the Act pillar icon and a line on what the part covers. The part '
                 'is Illustrative, and the page’s words follow below.'),
    'action': ('Page {n} of Research brief 01, four moves on Newsprint: the headline and four numbered moves split by '
               'the ampersand divider, with a page to turn to beside each in the margin. The moves are Illustrative, '
               'and the page’s words follow below.'),
    'meeting': ('Page {n} of Research brief 01, the meeting on Newsprint: a card under a red band headed Town council '
                'meeting, with the day 10 set large beside Tuesday, November 2026 and 7 p.m., the room, and the step '
                'to sign in by 6:45 p.m., then what to bring and how public comment runs. The date and room are '
                'Illustrative, and the page’s words follow below.'),
    'after': ('Page {n} of Research brief 01, after the meeting on Newsprint: the headline, an intro, a short section '
              'on what the count leaves open, when we report with its date, January 12, 2027, set large, and a '
              'checklist of what we will check. The page is Illustrative, and the page’s words follow below.'),
    'sources': ('Page {n} of Research brief 01, sources and methods on Newsprint: a table of six records, their '
                'sources and when we read each across the page, and two short sections on our method and on what is invented. The sources '
                'are Illustrative, and the page’s words follow below.'),
    'notes': ('Page {n} of Research brief 01, about this brief on Newsprint: how we made it, how to cite it, a slot '
              'for how to correct it that waits for our editor’s words, what comes next, the colophon, and our '
              'editorial signature across the foot. The brief is Illustrative, and the page’s words follow below.'),
    'back': ('Page {n} of Research brief 01, the back cover on Charcoal: the wordmark, a large ampersand in signature '
             'red, our tagline set large, our reader promise and the four pillars. The page’s words follow below.'),
}
_ALTS_PHOTOGRAPH = {
    'cover': ('Page {n} of Research brief 01, the cover on Newsprint in its photograph form: our masthead with the issue '
              'number 01, the series line, the title Who sets the hours? over a line on what the brief '
              'follows, and a 3:2 placeholder for a photograph of a planning board meeting. Every figure, place and '
              'person in the brief is Illustrative, and the page’s words follow below.'),
    'question': ('Page {n} of Research brief 01, a narrative page on Newsprint in its photograph form: the headline, a '
                 'pull quote from an Illustrative resident with her name under it, a 3:1 placeholder for a photograph '
                 'of a kitchen table at night, and three short columns headed Who sets the hours, Where to take part '
                 'and After the decision. The page’s words follow below.'),
}

# ================================================================================================ hyphenation
# The design director's rule (the 15a specs, 1.7, item 2, chat 15): a word breaks only in a measure under 40
# characters whose block fails the rag test, only at a break listed here, in a word of eight letters or more with four
# or more letters each side, never twice in a row and never in a figure, name, heading, label, quote or source line.
# Each hyphen below marks an allowed break, at the word's dictionary syllables. Words of the narrow measures (the rail,
# page 3's findings, the explainer's blocks and notes, the poster's agenda) with no such break are left out, so they
# never break: arriving, committee, enrolled, evidence, invented, publishes, sentence, stronger, witnesses.
HYPHENATION = {
    'candidates': 'candi-dates',
    'election': 'elec-tion',
    'hearings': 'hear-ings',
    'ordinary': 'ordi-nary',
    'practice': 'prac-tice',
    'primaries': 'prima-ries',
    'procedure': 'proce-dure',
    'question': 'ques-tion',
    'questions': 'ques-tions',
    'resident': 'resi-dent',
    'residents': 'resi-dents',
    'schedules': 'sched-ules',
    'testimony': 'testi-mony',
    'unaffiliated': 'unaf-fil-i-ated',
    'unenrolled': 'unen-rolled',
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
        'reading_guide': 'Read the four steps in number order; each names who acts. You can take part at steps 2 and 3.',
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
        'reading_guide': ('Each bar is one use the budget names, drawn from zero. Public hours, the use the resident asks '
                          'about, is the dark bar.'),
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
        'title': 'Maria T.’s household keeps 20 units of 100 after the bills.',
        # Broken by sense, with hard breaks, so no word stands alone (the creative director's first look, change 5).
        'title_lines': ['Maria T.’s household', 'keeps 20 units of 100', 'after the bills.'],
        'reader_question': 'How much of one household’s income is left after the bills?',
        'steps': ['Income', 'Housing', 'Other costs', 'Left over'],
        'key_costs': 'Paid out',
        'scale_head': 'Units of her household’s 100',
        'alt': ('A waterfall of Maria T.’s household’s month in units of its 100: income 100, then housing takes 35 '
                'and other costs take 45, leaving 20.'),
        'table_caption': 'One household’s month, in units of its 100',
    },
    'S109': {
        'page': 'day',
        'title': 'Open hours end before free hours begin.',
        'reader_question': 'When is the service open, and when is Maria T. free?',
        'alt': ('A grid of one weekday, hour by hour from 7 a.m. to 11 p.m.: the service is open for the eight hours '
                'from 9 a.m. to 5 p.m. and Maria T. is free for the two hours from 7 to 9 p.m., so no hour holds '
                'both.'),
        'table_caption': 'One weekday, hour by hour',
        # CD-M3 (closing CR-S15 and AX-4): each marked span takes its hours as a label on the drawing, by the data
        # file's owner key, so the fill is not the only carrier.
        'span_labels': {'service': '9\u00a0a.m. to 5\u00a0p.m.', 'household': '7 to 9\u00a0p.m.'},
        'table_head': ['Row', 'Hours'],
        'phone_note': 'Where the hours do not fit across, each row lists its marked hours by name.',
    },
    'S110': {
        'page': 'timeline',
        'title': 'Eleven months separate the budget from the meeting.',
        'reader_question': 'When did each step happen, and what is still to come?',
        # The drawing holds six steps (its six short lines); this brief's own date stays in the measure line.
        # Apply 3, B24 (FE8-04; the accessibility lead's R6): the list under the drawing holds the six events, so the
        # alt names the chart and points to the list
        'alt': ('A timeline from December 2025 to January 2027. Six events, numbered on the axis and listed in '
                'order under it.'),
        'measure_line': ('The dated steps of one decision, December 2025 to January 2027; steps after October 26, 2026, '
                         'the date of this brief, are scheduled'),
        # Apply 3, B24 and B25 (FE8-04, FE4-01): the six list lines under the axis, in date order, each three lines of
        # 146 pt at most with its date. Their one home for the build is the data file's `short` column, which the data
        # lead types from this list and the page reads (Engineer P's contract C2); the page adds each line's number
        # and date. The full sentences print in the table.
        'short': ['The council adopts the budget for fiscal 2026.', 'The clerk revises the route from five steps to four.',
                  'Maria T. sends the clerk her question.', 'The clerk puts it on the agenda.',
                  'The council meets at 7\u00a0p.m., with public comment first.', 'We report what the council decided.'],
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
    # Apply 2 (B38: FE6-30, FE6-31, FE6-32; the accessibility lead's R19 to R23; the editor's A39 and A40). The reader's
    # script reads these from the opener's own element, since the kit's markup for the reader does not change here.
    # The sentence on full size, which the Full size choice points to; the line above the view under 48em
    'above_full': 'At full size the reader shows one page at a time.',
    'above_narrow': 'The brief runs to {N} pages of US Letter, 8.5 by 11 in. Wide screens show facing pages, as the '
                    'printed booklet opens, and narrow screens show one page at a time, with its words as text under it.',
    # the select's label (its options and the thumbnails take show_button_words), the thumbnails' toolbar, and the
    # button that goes to the page of the brief's one dated step
    'goto': 'Go to page',
    'toolbar': 'All pages',
    'step': 'Go to the step you can take, page {n}',
    # under 48em the two buttons show "Previous" and "Next": the script takes the last word of each name, 'previous'
    # and 'next' above, out of sight there, so the names stay "Previous page" and "Next page"
}

# ================================================================================================ the kit sample A03
# Chat 15a's section 7, for specs/a03-report-page.json. Page 3's own words are the summary's above.
A03 = {
    'section_label': 'Key findings',
    'title': 'Oath & Action, Research brief 01, page 3: Key findings (studio sample)',
    'alt': ('A sample of page 3 of Oath & Action’s Research brief 01, key findings, on US Letter: the lockmark and the '
            'label Key findings at the head, the headline The council sets the hours and hears the public on '
            'November 10., an intro about a town’s budget for its service counter, and three findings side by side, '
            'one for each part, each led by an invented figure, 0 hours open each week while Maria T. is free, 40 '
            'units of 100 and 3 minutes a speaker, under one Illustrative data label.'),
    'plate_line': ('Every figure on the page is invented, as our fifth edition printed it, and the label at the '
                   'page’s head says so.'),
    'census_note': ('V5’s full words replace the four completions (chat 15a, '
                    '`work/handoffs/phase-4/20261201_Chapter-24-25-Words.md`, section 7), and chat 15 makes page 3 the '
                    'key findings of the twenty-page brief; every figure is invented and labeled (DR-353, DR-360).'),
}

# ================================================================================================ chapter words (item 4)
# The chapter's own words and its rules, R['24.1'] to R['24.13'], on DD15a-6's plan as the twenty pages change it. The
# design director's rule list for the twenty pages sets the final numbers and plates; captions and alts name the plates
# hand-over 2, section 2.5 lists (`pNN-part`), and change with them.
W = {
    'title': 'Reports',
    'instruction': 'Build a report from named page templates on one grid, ending on one dated step a reader can take.',
    'intro': [
        'This chapter sets how Oath & Action prints a research brief, the numbered study we publish under the '
        'content label Report (Rule 01.21). A brief prints as a booklet of Letter pages stapled through the fold, '
        'which printers call saddle stitching, and goes to screens as a tagged PDF of the same pages, a file whose '
        'text carries the structure a screen reader follows. Research brief 01, our worked example, runs to '
        '20 pages in three parts, the question, the record and what you can do, and each of its pages is a template '
        'another issue can fill with its own decision.',
        'Every figure, place, person, date and source in Research brief 01 is invented to show how a brief works, so '
        'each page carries one Illustrative label at its head and each chart carries Illustrative data. The reader '
        'below shows the pages as the booklet opens, each spread, the two pages a reader sees at once, side by side '
        'on a wide screen and one page at a time on a phone, with each page’s words as text under it.',
    ],
    'groups': [
        ('24.1', 'The page', 'One grid, one baseline and one type scale on every page, with a rail for notes.'),
        ('24.3', 'The book', 'Spreads, three parts and the pace between them.'),
        ('24.5', 'The front and the openers', 'The cover, the contents and key findings, the openers and the shots.'),
        ('24.9', 'The evidence', 'Charts from the kit, counted from one file.'),
        ('24.11', 'The close and the press', 'The step, the back cover, the series and the files that go to press.'),
    ],
    'opener_caption': ('Research brief 01’s twenty pages as the booklet opens: three dark pages open its three parts '
                       'and a fourth closes it, and the record sits at the center spread.'),
    # Rule 24.3's code plate, in chapter 18's form (Rule 18.21's "Report reader").
    'reader_code': {
        'name': 'Report reader, spreads',
        # Apply 2 (B38; the editor's A42)
        'caption': ('A twenty-page brief, live, two pages at a time on a wide screen. Choose a page under Go to page, '
                    'or press Next page until the last page: the button keeps its place and says why it waits.'),
    },
    'related_chapters': [
        ('01', 'The content label that opens the cover’s kicker (Rule 01.21), and one standard of evidence.'),
        ('02', 'Plain words, the locked lines and the Illustrative label.'),
        ('03', 'L3 on the cover and L6, the editorial signature, at the close.'),
        ('04', 'The crop of ampersand B on a cover, and the hinge divider on the moves.'),
        ('05', 'Newsprint, the dark grounds and the one working red.'),
        ('06', 'Type in points, and the 10 pt floor in print.'),
        ('07', 'The 8 px steps that set every horizontal measure.'),
        ('09', 'The pillar icon on each part’s opener.'),
        ('13', 'Evidence labels, grade lines, source lines and the Illustrative label.'),
        ('14', 'The chart forms the brief draws.'),
        ('16', 'The placeholder and the shot list.'),
        ('18', 'The report reader (Rule 18.21).'),
        ('19', 'The tagged reading file.'),
        ('25', 'The brand’s colors in CMYK, and the print scale the brief shares.'),
    ],
    'sources': [
        'Source: U.S. Government Publishing Office, GPO Publishing Guidelines, for bleed; Programs 242-S and 520-S, '
        'for margins, saddle stitching and trim; Standard Form 1’s instructions, for page counts; Government Paper '
        'Specification Standards No. 13, for paper grades; read December 1, 2026. Behind Rules 24.1, 24.12 and 24.13.',
        'Source: U.S. Army Engineer Research and Development Center, ERDC/ITL SR-23-1 (2023), for the Letter and '
        '11 by 17 in sizes, read December 1, 2026. Behind Rules 24.1 and 24.13.',
        'Source: 4over4, a commercial printer, its guide to booklet page counts and creep, read December 1, 2026; a '
        'printer’s practice where no official page sets the figure. Behind Rules 24.12 and 24.13.',
        'Source: Library of Congress, Sustainability of Digital Formats, its pages on PDF/X-4 and PDF/UA, read December '
        '1, 2026. Behind Rule 24.13.',
        'Source: International Color Consortium, profile registry, GRACoL2013UNC_CRPC3 (CGATS21-2-CRPC3), read December '
        '1, 2026. Behind Rule 24.13 and chapter 25.',
    ],
}

R = {}

# ---- Group 1, the page
R['24.1'] = {
    'title': 'Build every page on Letter, with mirrored margins and twelve columns.',
    'rule': ['Set each page at US Letter, 612 by 792 pt, its trim, the edge where the printer cuts. Add 9 pt of '
             'bleed on every side, ink that runs past the trim so no white shows once the sheet is cut, and keep '
             'every word inside the live area, 36 pt in from the trim. The margins mirror across the fold, 48 pt at '
             'the spine and 60 pt at the outside edge, so a verso, the left-hand page, mirrors a recto, the '
             'right-hand page, and the two inside margins of an open spread read as one gutter of 96 pt. Twelve '
             'columns of 31 pt with 12 pt gutters fill the 504 pt between them. Running text takes eight columns, the '
             'rail, a narrow column for notes, takes the three at the outside edge, and the column between them stays '
             'empty.'],
    'why': ('A brief is read open, so the two pages of a spread work as one surface. Narrow inside margins keep the '
            'spread from splitting at the fold, and one grid on every page lets a reader who learns page 3 read page '
            '18 the same way.'),
    'basis': ('Rule 07.1’s 8 px steps for every horizontal measure, as our founder and editor read it for print on '
              'December 5, 2026; the Government Publishing Office’s pages on bleed and margins, read December 1, '
              '2026'),
    'specs': [('Trim', '8.5 by 11 in, 612 by 792 pt'),
              ('Bleed', '0.125 in, 9 pt, on every side'),
              ('Margins', '48 pt at the spine, 60 pt at the outside edge'),
              ('Live area', 'Every word 0.5 in, 36 pt, inside the trim'),
              ('Columns', 'Twelve of 31 pt, with 12 pt gutters, across 504 pt'),
              ('Running text', 'Eight columns, 332 pt, about 59 characters of 11 pt Inter a line'),
              ('Rail', 'The three columns at the outside edge, 117 pt, with one empty column beside it'),
              ('Creep', 'About 0.8 pt at the center sheet, as nested sheets push the inner pages outward; the printer '
                        'shingles, shifting each inner page toward the fold by as much')],
    # Apply 1, FE8-18: page 5's opening quotation mark hangs into the 48 pt beside the fold, so the note allows it
    'builders': ['Draw a new template on the twelve columns first, and set nothing but the ground and a hanging quotation '
                 'mark in the 48 pt beside the fold.'],
    # Apply 1, FE8-18, on the design director's Spec 8: six numbered markers over the drawing and a key under it, in the
    # caption style. The six labels live here, in the key's order, from the sheet's outer edge in to the fold. The
    # chapter's build draws the key from this list, and the alt below names it from this list, so the picture and its
    # description cannot part.
    # The kit's drawing shades the rail's three columns and the nine beside them, so the fifth label says what the nine
    # are by Rule 24.1's own rows: eight for running text and the one left empty beside the rail.
    # The creative director's S10: every label gives the part first and then its measure.
    'labels': ['Bleed, 9 pt', 'Outside margin, 60 pt', 'Live area, 36 pt in', 'Rail, three columns',
               'Text, eight columns, and one left empty beside the rail', 'Spine margin, 48 pt'],
    'correct_caption': ('A verso and a recto with the grid drawn over them: the trim, the bleed, the live area, the '
                        'mirrored margins and the twelve columns. Six numbered markers and the key under the drawing '
                        'give the measures.'),
    'correct_alt': ('Two facing pages of a brief under an overlay of thin lines: the trim and bleed edges, a 60 pt margin at '
                    'each outside edge and 48 pt at the fold, and twelve columns across each page. Six numbered markers '
                    'on the left page name the measures in a key under the drawing: 1, Bleed, 9 pt; 2, Outside margin, 60 pt; 3, '
                    'Live area, 36 pt in; 4, Rail, three columns; 5, Text, eight columns, and one left empty beside the rail; 6, '
                    'Spine margin, 48 pt.'),
    'failure_caption': ('<strong>Fails Rule 24.1.</strong> Equal margins of 54 pt put two wide margins side by side at '
                        'the fold, so the spread splits in two and the gutter outweighs the text.'),
    'failure_alt': ('Two facing pages with equal margins, the gap between them at the fold twice as wide as the margin '
                    'at either outside edge.'),
}
R['24.2'] = {
    'title': 'Set every line on the 16.5 pt baseline, in the print scale, at 10 pt or more.',
    'rule': ['Every line of text and every rule sits on a baseline grid, the lines the letters sit on, set 16.5 pt '
             'apart, so a Letter page holds exactly 48 units. Small text runs on a sixth of a unit, 2.75 pt, and returns to the grid by its last line. Type '
             'takes the print scale’s styles in points, from the 10 pt caption to the figures set at 198 pt, and '
             'nothing prints under Rule 06.2’s 10 pt floor. Print sets horizontal measures on Rule 07.1’s '
             'steps and vertical space in baseline units, as Rule 06.2 sends print type to points.',
             'A rail entry, a definition, a cross-reference, a note or a source, starts on the baseline of the line it '
             'serves, so the eye moves straight across from the text to it. The text carries no superior figures.'],
    'why': ('One grid lets a column of text, a chart’s bars and a table’s rows line up across a spread. At 16.5 pt the '
            'chart kit’s smallest words print at 10.2 pt, and two units still equal a bar’s pitch.'),
    'basis': ('Rules 06.2 and 07.1, as our founder and editor read them for print on December 5, 2026; '
              'chapter 06’s faces and tracking'),
    'specs': [('Baseline', '16.5 pt; 48 units a Letter page'),
              ('Fine step', '2.75 pt, a sixth of a unit, for small text and display lines'),
              ('Floor', '10 pt (Rule 06.2)'),
              ('Running text', 'Inter 11/16.5 pt; captions, notes and source lines Inter 10/13.75 pt'),
              ('Headlines', 'Inter Tight 800, 32/33 pt on working pages and 44/49.5 pt on feature pages, with a word space of +0.025 em'),
              ('Display', 'Inter Tight 800, 69/66 pt, with a word space of +0.025 em: an opener’s question and the back cover’s tagline'),
              ('Figures', '48, 66, 99 and 198 pt, set as type'),
              ('Quotes', 'Lora Italic, 21/27.5 pt, and larger where the quote heads the page'),
              ('Rail', 'Heads in Inter 600 and text in Inter 400, 10/13.75 pt; 22 characters a line'),
              ('Breaks', 'Headlines break by sense with hard breaks and never hyphenate; a word in a narrow measure '
                         'breaks only where the editor lists it, at eight letters or more with four each side')],
    'builders': ['Place each block by its first baseline, and check it against the grid at twice size before export.'],
    'correct_caption': ('Page 5’s main column beside its rail at true size, with the baseline grid over it: each rail '
                        'entry sits on the baseline of the line it serves.'),
    'correct_alt': ('A column of text with a narrow column of notes beside it and thin horizontal lines every 16.5 pt: '
                    'each note starts on the same line as the sentence it explains.'),
    'failure_caption': ('<strong>Fails Rule 24.2.</strong> A caption at 12 pt leading drifts off the grid, so by its '
                        'fourth line it falls between the next column’s lines.'),
    'failure_alt': ('Two columns of text under baseline lines; the right column’s lines sit between the grid’s lines by '
                    'their fourth line.'),
}

# ---- Group 2, the book
R['24.3'] = {
    'title': 'Design each spread as one view, with one lockmark and at most one working red.',
    'rule': ['Pages pair as the booklet opens: the cover alone, then pages 2 and 3, 4 and 5 and on, with the back '
             'cover alone. Each view shows the lockmark once, at the head of its recto, and spends at most one '
             'working red. The center spread prints whole on the inside of the innermost sheet, so it holds the '
             'brief’s evidence, and no drawing crosses the fold.',
             'In Research brief 01 the one working red inside the brief marks the step a reader can take, on page 16. '
             'The evidence takes the subject ink, since Rule 05.3 ranks the step above the point a headline names.'],
    'why': ('A reader sees two pages at once, so the spread is the unit a design is judged by. One lockmark and one '
            'red a view keep each mark doing its own job, and a red that appears once in a brief reads as the place '
            'to act.'),
    'basis': 'Rules 05.3 and 08.2; our data lead’s ruling of December 5, 2026, on the budget page’s bar',
    'specs': [('Views', 'Page 1 alone; then pages 2 and 3 to 18 and 19 as pairs; page 20 alone'),
              ('Lockmark', 'Once a view, at the head of the recto; L3, our print masthead, on the cover and L6, our '
                           'editorial signature, on page 19'),
              ('Working red', 'At most one a view; in Research brief 01, page 16’s ask band alone'),
              ('Center spread', 'Pages 10 and 11, printed whole on one side of the innermost sheet'),
              ('Fold', 'No drawing crosses it; a chart across a spread is drawn on one page with its table on the '
                       'other')],
    'builders': ['Lay out every spread side by side before you lay out its pages alone.'],
    'correct_caption': 'Research brief 01’s eleven views as the booklet opens, with the lockmark and the red marked.',
    'correct_alt': ('Twenty small page outlines paired as a booklet opens, the cover and the back cover alone; one red '
                    'mark falls on page 16.'),
    'failure_caption': ('<strong>Fails Rule 24.3.</strong> The evidence spread spends red on a bar and on a button, so '
                        'neither says where to look.'),
    'failure_alt': 'Two facing pages, each with a red mark: a red bar on the left and a red button on the right.',
}
R['24.4'] = {
    'title': 'Pace a brief in parts, each opened by a dark page, with its figures at scale.',
    'rule': ['A brief of 16 pages or more argues in parts. Each part opens on a dark verso that faces its first page, '
             'so no two dark pages ever face each other, and the back cover closes the book in Charcoal. Research '
             'brief 01 has three parts, the question, the record and what you can do, and the part that holds the '
             'record may open on Prussian, one opener an issue at most.',
             # DR-409, Rule 05.1 read for print, approved by name on December 5, 2026; chapter 05 keeps its words.
             'In print, the cover keeps Rule 05.1’s three limits on its own, each part’s dark opener is that part’s '
             'one dark panel, every page keeps Pillar Red within 5 percent, and Newsprint covers 60 to 85 percent of '
             'the whole brief; we measure every spread and report its shares as they stand.',
             'Large figures carry the pace between the openers: three findings at 99 pt on page 3, one figure at 198 '
             'pt on each of pages 6 and 7, two counts at 198 pt on page 12 and the meeting’s day at 198 pt on page '
             '16.'],
    'why': ('Twenty pages need turns a reader can feel in the hand. A dark page marks where an argument changes '
            'course, and a figure set at scale shows where its evidence lands.'),
    'basis': ('Rule 05.1, as our founder and editor read it for print on December 5, 2026; Rule 05.3; our creative '
              'director’s review of the running order, December 5, 2026'),
    'specs': [('Parts', 'Three in Research brief 01: pages 4 to 7, 8 to 13 and 14 to 17'),
              ('Openers', 'Dark versos facing their part’s first page; never two dark pages facing'),
              ('Prussian', 'The opener of the part that holds the record, one an issue, in a brief of 16 pages or '
                           'more'),
              ('Front and end', 'The cover, contents and key findings before the parts; sources and methods and About '
                                'this brief after them'),
              ('Scale', 'Figures at 99 and 198 pt where the evidence lands'),
              ('Color in print', 'The cover within Rule 05.1’s three limits on its own; one dark opener in each part; '
                                 'Pillar Red within 5 percent on every page; Newsprint 60 to 85 percent across the '
                                 'brief; every spread measured and reported')],
    'builders': ['Draw the booklet map first, with the dark pages filled, and check that no two face each other.'],
    'correct_caption': ('The booklet map: Research brief 01’s twenty pages in pairs, the four dark pages filled and '
                        'each part bracketed over its pages.'),
    'correct_alt': ('Twenty small page outlines in pairs, four filled dark, three of them on the left of a pair, with '
                    'a bracket over each part’s pages.'),
    'failure_caption': ('<strong>Fails Rule 24.4.</strong> Two dark pages face each other at the center, so the turn '
                        'between parts reads as a black slab.'),
    'failure_alt': 'A row of page outlines in which two dark pages sit side by side in one pair.',
}

# ---- Group 3, the front and the openers
R['24.5'] = {
    'title': 'Give a cover one focal element: a photograph, one figure or the crop of B.',
    'rule': ['A cover carries the masthead, the issue’s number, a kicker, the title, a short line on what the brief '
             'follows, and one focal element. Use a photograph when one of the decision being made is commissioned, '
             'one figure set large when the issue’s finding is a single number, and the crop of ampersand B, sunk '
             'through the foot of the page at the lower right, when there is neither. A cover never takes two. Its kicker opens with the '
             'content label Report and the series’ name (Rule 01.21).'],
    'why': ('A cover is read in a second, and one large thing tells a reader what kind of brief this is. Changing the '
            'form from issue to issue keeps a series from looking like one cover printed many times.'),
    'basis': 'Rules 01.21, 04.8 and 12.4; Rule 16.8 for a cover that waits for its photograph',
    'specs': [('Masthead', 'L3, the print master, its wordmark 16.5 pt tall'),
              ('Issue number', '48 pt, set flush with the right margin'),
              ('Kicker', 'Report · The Public Record'),
              ('Title', 'Inter Tight 800, the largest size from 48 to 69 pt at which its longest line fits 504 pt'),
              # Apply 3, B29 (FE8-07, with Rule 04.8's word for the part, the beak)
              ('Crop of B', 'In the surface’s ink, never red, with 25 to 40 percent of its ink outside the trim. The '
                            'bottom edge takes the cut, and the beak stays whole, 18 pt or more inside the trim '
                            '(Rule 04.8)'),
              ('In a series', 'No two issues in a row take the same form when the next can take another')],
    'builders': ['Until a photograph is commissioned, print the crop-of-B form, since a placeholder never prints.'],
    'correct_caption': ('The cover’s masthead, issue number, kicker and title, beside the whole cover in its '
                        'crop-of-B form, both reduced.'),
    'correct_alt': ('The top of a brief’s cover with the Oath & Action masthead, the number 01 and a two-line title, '
                    'beside the whole cover with a large ampersand at the lower right, cut by the page’s foot, its '
                    'beak inside the trim.'),
    'failure_caption': ('<strong>Fails Rule 24.5.</strong> A photograph and the crop of B on one cover pull the eye '
                        'two ways, and the title loses to both.'),
    'failure_alt': 'A brief’s cover with a photograph across its middle and a large ampersand cut by its corner.',
    # Rule 24.5's plate holds two views, each named by its own alt (the same words as VIEW_ALTS below).
    'view_alts': {
        'p01-masthead': ('The top of the cover: the Oath & Action masthead, the issue number 01 at the '
                         'right, the kicker Report · The Public Record with the label '
                         'Illustrative: we invented everything in this brief, from the town to its figures, to show how a brief works., '
                         'and the title Who sets the hours?'),
        'p01-crop': ('The cover in its crop-of-B form: the masthead, the title, a line on what the brief follows, the '
                     'three parts and the date, and a large Charcoal ampersand at the lower right, sunk through the '
                     'page’s foot with its beak inside the trim.'),
    },
}
R['24.6'] = {
    'title': 'Open with the contents and the key findings, one finding for each part.',
    'rule': ['Page 2 lists every page by its one name, grouped under the parts and their numerals, with a map of the '
             'booklet. Page 3 gives the answer first: one finding for each part, each led by its figure and naming '
             'the part’s pages, so the opening spread reads across from the map to the answer. Every figure comes '
             'from the brief’s data file, and the page names the pages that source it.'],
    'why': ('A reader who reads only the opening spread should still leave with the brief’s answer. A finding led by '
            'its figure is something that reader can repeat.'),
    'basis': 'Rule 14.86, the indicator row; chapter 02’s house rule H08 for each finding’s verb',
    'specs': [('Contents', 'Each entry the page’s name, word for word; the parts side by side, each under its numeral'),
              ('Findings', 'One for each part, led by its figure at 99 pt'),
              ('Figures', 'Read from the data file, never typed twice'),
              ('Source line', 'The brief’s own pages that hold each figure’s record'),
              ('Shorter issues', 'In 12 or 16 pages, the key findings may set four figures in the kit’s indicator '
                                 'row')],
    'builders': ['Write the findings last, from the pages they summarize.'],
    'correct_caption': 'Page 3’s first finding: its figure, its part’s pages, its head and its sentences.',
    'correct_alt': ('A large 0 above the words “hours open each week while Maria T. is free”, then the head “The '
                    'service closes at 5 p.m. on weekdays” and two sentences.'),
    'failure_caption': ('<strong>Fails Rule 24.6.</strong> The key findings say the budget “shows a clear pattern” '
                        'and give no figure, so a reader has nothing to check.'),
    'failure_alt': ('A key finding with no figure: the head A clear pattern in the budget over the sentence The '
                    'budget shows a clear pattern, and spending on the service leans away from the hours residents can '
                    'use.'),
    # CD-M5: the failure drawing's finding, set in words with no figure (the design director's fit: a head of 40
    # characters at most, a sentence of about 140).
    'fail_head': 'A clear pattern in the budget',
    'fail_text': ('The budget shows a clear pattern, and spending on the service leans away from the hours residents '
                  'can use.'),
}
R['24.7'] = {
    'title': 'Open each part on a dark page with its question, its numeral and no red.',
    'rule': ['An opener is a full dark verso: the part’s question set large, its numeral as structure, the pillar the '
             'part serves and one line on what the part covers. It spends no working red, and nothing on it is '
             'evidence. On Prussian every word and mark is White, since red never sits on Prussian (Rule 05.3).'],
    'why': ('An opener is the pause before a part, and a question gives the reader something to carry into the '
            'pages that follow.'),
    'basis': 'Rules 05.1, 05.3 and 09.4',
    'specs': [('Ground', 'Charcoal, or Prussian for the part that holds the record'),
              ('Question', 'Display, 69/66 pt, set low on the page'),
              ('Numeral', 'The part’s number, as structure'),
              ('Pillar', 'One a part, from the pillar’s all-light master: Explain, Track and Act in Research brief 01'),
              # Apply 3, B27 (FE8-06): small reversed type sets one weight heavier on every dark page
              ('Foot', 'In the ground’s type ink and Inter 600 on every dark page, since small reversed type can fill '
                       'in at a regular weight; no reversed rule under 1 pt, and no hairline on Prussian')],
    'builders': ['Write the question first, and keep it to two lines.'],
    'correct_caption': 'Page 4’s question and numeral on Charcoal, at true size.',
    'correct_alt': 'The words “Who do they answer to?” in large light type on a dark ground, over the numeral 01.',
    'failure_caption': ('<strong>Fails Rule 24.7.</strong> A red rule under an opener’s question spends the view’s '
                        'one red on a pause.'),
    'failure_alt': 'A dark page with a large question and a red line under it.',
}
R['24.8'] = {
    'title': 'Hold a photograph’s place with words a photographer can shoot from.',
    'rule': ['Until a photograph is commissioned, its frame on a template says Placeholder and gives the shot: the '
             'subject, the ratio and treatment, the focal point, the light and how to write the caption (Rule 16.8). '
             'A published issue prints no placeholder: its cover takes another form and its narrative page its short '
             'form.'],
    'why': 'Words in the frame give a photographer what the shoot needs: the subject, the crop and the light.',
    'basis': 'Rules 16.1 to 16.8 and chapter 16’s shot list',
    'specs': [('Frame', 'The photograph’s ratio and printed size, a 0.75 pt keyline, crop marks, no fill'),
              ('Words', 'Placeholder; Photograph to commission; the subject; ratio, treatment and shot list row; focal '
                        'point; light; caption'),
              ('Treatment', 'Black and white (Rule 16.2)'),
              ('Resolution', '300 pixels per inch at printed size')],
    'builders': ['Take the subject word for word from chapter 16’s shot list.'],
    'correct_caption': 'Page 5 in its photograph form, with the shot written in its frame.',
    'correct_alt': ('A narrative page with a wide frame marked Placeholder, its lines naming a kitchen table at night, '
                    'the ratio, the focal point and the light.'),
    'failure_caption': ('<strong>Fails Rule 24.8.</strong> A gray box stands in for the photograph and says nothing '
                        'about the shot.'),
    'failure_alt': 'A narrative page with a plain gray rectangle where a photograph would go.',
}

# ---- Group 4, the evidence
R['24.9'] = {
    'title': 'Draw the evidence with the chart kit, its anatomy whole and its headline a finding.',
    'rule': ['Every chart in a brief comes from the chart kit at the print scale and keeps its anatomy whole: the '
             'evidence label and grade line, a title that states the finding, the measure line, the reading guide, '
             'Illustrative data where the numbers are invented, the notes, the source line, and the values, printed '
             'on the marks or in a table beside the chart. A drawing '
             'that needs the kit’s full width takes all twelve columns; a page can give a whole page to one drawing '
             'and set the spread’s headline on the facing page.'],
    'why': ('A reader judges a chart by its parts before its marks. The kit draws the same parts in the same order on '
            'every page, so the reading key on page 9 holds for every chart after it.'),
    'basis': 'Rules 13.1, 13.6, 13.8, 14.2 and 14.135; our data lead’s print scale of December 5, 2026',
    'specs': [('Scale', '0.786 pt a kit px, so a bar’s 42 px pitch is 33 pt, two units'),
              ('Width', 'Twelve columns, 504 pt, for a chart that needs the kit’s desk arrangement; eight columns, '
                        '332 pt, beside the rail'),
              ('Smallest words', '10.2 pt'),
              ('Red', 'None in evidence; the subject ink marks the named bar'),
              # Apply 3, B24 (FE8-01)
              ('Full-page form', 'A route in its lanes across the whole page, under its own title and reading guide; '
                                 'the spread’s headline sits on the facing page')],
    'builders': ['Draw each chart from its spec with the kit, never by hand.'],
    # CD-S16 (chat 15c): the crop holds page 11 down to its source line (CD-S9), so the caption and alt name it all.
    'correct_caption': ('Page 11 from its kicker to its source line: the headline that states the chart’s finding, '
                        'the measure line and the reading guide, then the evidence line, the bars with their values, '
                        'the notes and the source line.'),
    # CD15c-S1 (chat 15c): the crop shows page 11 as printed, so the caption and both alts say why its guide names lanes.
    'correct_alt': ('An evidence page from its kicker to its source line: a two-line headline, a line naming the units '
                    'counted and a short reading guide, then a label reading Illustration with a line naming the '
                    'town’s budget, three bars with their values, a note and a source line.'),
    'failure_caption': ('<strong>Fails Rule 24.9.</strong> A bar chart drawn across the fold loses its middle bar to '
                        'the stitch.'),
    'failure_alt': 'Two facing pages with a bar chart running across the fold, one bar split by it.',
}
R['24.10'] = {
    'title': 'Count every figure in a brief from one data file, so every page agrees.',
    'rule': ['A brief keeps its figures, counts and dates in one data file. Every chart reads it, and every figure set '
             'as type on a page is read from it, so the route counts four steps on pages 3, 10 and 12 alike, and the '
             'household keeps 20 units wherever it appears. An invented record is still one record.'],
    'why': ('A reader who finds two pages that disagree stops trusting both. One file makes a disagreement a fault '
            'the build catches before a reader does.'),
    'basis': 'Our data lead’s ruling of December 1, 2026, that one file holds a brief’s figures; chapter 13',
    'specs': [('File', 'One data file and its sidecar for the brief, of kind illustrative where its records are '
                       'invented'),
              ('Readers', 'Every chart spec, and every figure set as type'),
              ('Check', 'The arithmetic holds, and each figure on a page equals its row'),
              # Apply 3, B25 (FE4-03): the row for the narrative page's quote
              ('Quote', 'The resident’s question or their account of the problem, in their own words')],
    'builders': ['Add a new count to the data file before any page prints it.'],
    'correct_caption': ('The case study spread: Maria T.’s month and her day, the figures 20 and 0 on one baseline, '
                        'both read from the data file.'),
    'correct_alt': ('Two facing pages, a large 20 on the left over a flow of units and a large 0 on the right over a '
                    'grid of the hours in one day.'),
    'failure_caption': ('<strong>Fails Rule 24.10.</strong> The key findings count four steps and page 12 counts '
                        'three for the same route.'),
    'fail_figures': ['4', '3'],
    'failure_alt': 'Two pages side by side, one printing the figure 4 and the other the figure 3 for the same route.',
}

# ---- Group 5, the close and the press
R['24.11'] = {
    'title': 'Give the step a reader can take its own page, its date large inside the one ask card.',
    'rule': ['A brief ends its argument on one step with its date, place and time. The step takes a page of its own '
             'and the brief’s one working red: a card with a 0.75 pt Charcoal keyline round it and a wordless red '
             'band across its top, with the date set large inside it. No words sit on the red. The page then says '
             'what to bring and what to do if the reader can’t be there, and the next page says what we will check '
             'after the meeting.'],
    'why': ('Our reader promise ends on taking part, so the brief gives the step a page of its own: “We explain how '
            'a decision is made and give you a practical way to take part.”'),
    'basis': 'Rules 02.24, 05.3 and 05.5; chapter 02’s rule W08',
    'specs': [('Card', 'A 0.75 pt Charcoal keyline round the whole card'),
              ('Band', 'Pillar Red, one baseline unit tall, wordless, with a 0.75 pt Charcoal rule at its foot'),
              ('Date', '198 pt, inside the card'),
              ('Step', 'One sentence that names the act, the place and the time'),
              ('No meeting', 'A brief with no dated step drops the card and the red with it')],
    'builders': ['Check the date’s day of the week against a calendar before the page prints.'],
    'correct_caption': 'Page 16’s ask card at true size: the band, the date and the step.',
    'correct_alt': ('A card under a thin red band, with the day 10 set large beside Tuesday, November 2026 and 7 p.m., '
                    'and the words “Sign in with the town clerk by 6:45 p.m. to speak during public comment.”'),
    'failure_caption': ('<strong>Fails Rule 24.11.</strong> The red band carries the words “Save the date” and no '
                        'keyline, so the type sits on red and the band bleeds into the page.'),
    'failure_alt': 'A card with a red band that holds the white words Save the date and has no dark edge.',
    'fail_band_words': 'Save the date',
}
R['24.12'] = {
    'title': 'Close with the back cover’s locked lines, and keep the series from issue to issue.',
    'rule': ['Page 19 tells how the brief was made, how to cite it, how to correct it and what comes next, with the '
             'colophon and L6, our editorial signature, across its foot. The back cover prints our tagline, our reader promise and the four pillars '
             'word for word, with ampersand B whole in signature red. Every issue keeps the grid, the scale, each '
             'page’s head and its running foot, the line along the page’s foot that names the brief or the part '
             'beside the folio, the page number. It keeps the order of the templates and the back cover too, and '
             'makes its own title, cover form, numeral, pillars and photographs.',
             'Every length draws from the same seventeen templates. The tables below give each length’s pages in '
             'order and what each template holds.'],
    'why': ('A reader who picks up the second issue should know the series at a glance, and the locked lines end '
            'every issue on the same promise.'),
    'basis': 'Chapter 02’s house rule H01; Rules 03.2, 04.2 and 08.2',
    'specs': [('Tagline', 'A country that answers to its people.'),
              ('Reader promise', 'We explain how a decision is made and give you a practical way to take part.'),
              ('Pillars', 'Explain, Track, Connect, Act'),
              ('Colophon', 'The issue, its date, the contact (the editor) and the typefaces'),
              ('Lengths', '4, 8, 12, 16, 20 or 24 pages, in fours for saddle stitching')],
    'builders': ['Copy the back cover from the template, never retype it.'],
    'correct_caption': ('Page 19’s colophon and L6 strip at true size, then the lengths a brief can take and the '
                        'seventeen templates.'),
    'correct_alt': ('The colophon’s five lines over the wordmark, the tagline and the lockmark in one strip, then a '
                    'table of the lengths a brief can take, from 4 to 24 pages, with each length’s pages in order, and '
                    'a table of the seventeen page templates with what each holds.'),
    # 15c-GC-5 (chat 15d): the caption and alt name the one changed word and never set the wrong line whole, so the
    # guide check meets no near miss of the tagline outside the drawing; the drawing keeps its misquote (`fail_tagline`),
    # which the generator marks `locked` as a failure case.
    'failure_caption': ('<strong>Fails Rule 24.12.</strong> The back cover’s tagline changes one word of the locked '
                        'line, printing “the people” for “its people”.'),
    'failure_alt': ('A dark back cover whose tagline changes one word of the locked line: it ends on the people, where '
                    'the locked line ends on its people.'),
    'fail_tagline': 'A country that answers to the people.',
    # CD-M7 and PR-4: the design director's hand-over 5.1 and template list, in the guide's words, for Rule 24.12's
    # plate (the design director's generator prints them; its Words-for row sets the shape). Saddle stitching takes
    # pages in fours, so each length is a multiple of four.
    'lengths': {
        'head': ['Pages', 'Sheets of 11 by 17 in', 'Pages in order'],
        'rows': [
        # PR-4 rerun (the design director's hand-over 5.1, 04:50 UTC): every length closes on the back cover, so the
        # four-page form keeps one dark page and its locked lines.
        ['4', 'One, its own cover',
         'Cover; Key findings; Evidence, each record named in its source line; Back cover on Charcoal with the locked '
         'lines, the brief’s one dark page'],
        ['8', 'Two',
         'Cover; Contents and Key findings on one page; Narrative; System map and Evidence as the center spread, each '
         'on one page; Action with its ask card; Sources and methods with our editorial signature; Back cover on '
         'Charcoal with the locked lines, the brief’s one dark page'],
        ['12', 'Three',
         'Cover; Contents; Key findings; Section opener; Narrative; System map and Evidence as the center spread; '
         'Comparison; Case study; Action with its ask card; Sources and methods with our editorial signature; Back '
         'cover'],
        ['16', 'Four',
         'Cover; Contents; Key findings; the opener of part one; Narrative; Case study on one page; Reading key; '
         'System map and Evidence as the center spread, pages 8 and 9; Comparison; Timeline; the opener of part '
         'three; Action; The ask; Sources and methods; About this brief; Back cover. Part two opens at the center '
         'spread with no opener of its own, and no page takes Prussian'],
        ['20', 'Five',
         'Cover; Contents; Key findings; the opener of part one; Narrative; Case study as a spread; the opener of part '
         'two, on Prussian; Reading key; System map and Evidence as the center spread, pages 10 and 11; Comparison; '
         'Timeline; the opener of part three; Action; The ask; Follow-through; Sources and methods; About this brief; '
         'Back cover. This is Research brief 01'],
        ['24', 'Six, or a four-page cover on cover stock and five text sheets',
         'As 20, with a second case study spread in part one and a two-page timeline or evidence spread in part two, '
         'so the center spread falls on pages 12 and 13 and holds the evidence'],
        ],
        'rules': ('Every length closes on the back cover, on Charcoal with our locked lines, so a brief with no opener '
                  'still has one dark page and keeps Newsprint at 60 to 85 percent across its pages. Page 2 holds the '
                  'key findings at 4 pages, the contents and key findings together at 8, and the contents from 12 '
                  'pages on. An opener sits on a verso and faces its part’s first page, and the evidence takes the '
                  'center spread where it can. Where a brief has both, sources and methods sits on a verso after the '
                  'last part, facing About this brief. At most one working red inside the brief marks the step a '
                  'reader can take now. A piece shorter than four pages is a one-page explainer (chapter 25).'),
    },
    'templates': {
        'head': ['Template', 'Pages in Research brief 01', 'What it holds, in reading order'],
        'rows': {
            'cover': ['Cover', 'The masthead, the issue number, the kicker with its label, the title, a line on what '
                               'the brief follows, its parts and date, and one focal element'],
            'contents': ['Contents', 'The kicker, the headline, an intro, the key findings, each part under its numeral '
                                     'with its pages, the back pages and the booklet map'],
            'summary': ['Key findings', 'The kicker, the headline, an intro, the evidence line, and one finding for '
                                        'each part, each a figure, its unit, a head, a sentence or two and its pages, '
                                        'then a source line'],
            'opener': ['Section opener', 'The part’s name as kicker, its question set large, its numeral, its pillar and '
                                         'a line on what the part covers, on a dark page'],
            'narrative': ['Narrative', 'A quote set large with its speaker, or a headline and a photograph, then three '
                                       'short sections with their heads, and the rail'],
            'case-study': ['Case study', 'The kicker, a headline, an intro, the evidence line, one figure set large '
                                         'with its unit, the chart with its title, measure line and source line, a '
                                         'table and the rail'],
            'reading-key': ['Reading key', 'The kicker, a headline, an intro, one chart with its parts numbered and '
                                           'named, the four evidence labels with what each means, and where the '
                                           'invented items are listed'],
            'system-map': ['System map', 'The kicker, the evidence line, the drawing’s own title and reading guide, the '
                                         'route in lanes across the page, each step with who acts and where the public '
                                         'can take part, and the source line; the spread’s headline sits on the facing '
                                         'page'],
            'evidence': ['Evidence', 'The kicker, the evidence line, the headline, the reading guide, the chart with '
                                     'its title, measure line, notes and source line, an aside on what the figures '
                                     'can’t show, and the table and a definition in the rail'],
            'comparison': ['Comparison', 'The kicker, a headline, an intro, two counts set large with a note under '
                                         'each, two cards side by side and a source line'],
            'timeline': ['Timeline', 'The kicker, the evidence line, a headline, an intro, one axis with its numbered '
                                     'events, the events as a numbered list in date order, a note on which dates are '
                                     'scheduled, the source line and the rail'],
            'action': ['Action', 'The kicker, a headline, four numbered moves split by the hinge, and the rail; a card '
                                 'form where the step has no page of its own'],
            'ask': ['The ask', 'The kicker, a headline, the ask card with the meeting’s name, day, date, time, place '
                               'and step, then what to bring and how to take part from away'],
            'follow-through': ['Follow-through', 'The kicker, a headline, an intro, what the count leaves open, when we '
                                                 'report with its date set large, what we will check, and the rail'],
            'sources': ['Sources and methods', 'The kicker, a headline, a table of every record with its source and the '
                                               'date we read it, the method and what is invented'],
            'about': ['About this brief', 'The kicker, a headline, how we made it, how to cite it, how to correct it, '
                                          'what comes next, the colophon and our editorial signature across the foot'],
            'back-cover': ['Back cover', 'The wordmark, ampersand B whole in signature red, our tagline, our reader '
                                         'promise and the four pillars'],
        },
    },
}
R['24.13'] = {
    'title': 'Print a stitched booklet and a tagged reading file from the same pages, with every record listed.',
    'rule': ['A brief goes to press as single pages in reading order in its press file, a PDF/X-4 file, the ISO '
             'standard for files sent to press. The file prints in CMYK, the four process inks, cyan, magenta, '
             'yellow and black, and names the GRACoL 2013 uncoated profile as its output intent, the profile that '
             'predicts how each color prints on this paper and press. Each page is 630 by 810 pt with its trim and '
             'bleed boxes. The printer imposes the pages, arranging them on 11 by 17 in sheets so they fall in order '
             'once folded, then stitches them in the fold and shingles for creep.',
             'The same pages go to screens as the reading file, a tagged PDF at trim with its title, language, '
             'bookmarks and reading order, aiming at PDF/UA, the ISO standard for accessible PDF files. Page 18 lists '
             'every record behind the brief with its source and the date we read it, then the method.'],
    'why': ('A press file carries color and bleed for the printer, and a screen reader needs tags; no source we read '
            'lets one file claim both standards. Listing every record lets a reader check any figure in a minute.'),
    'basis': ('The Library of Congress pages on PDF/X-4 and PDF/UA, the Government Publishing Office’s page counts and '
              'paper grades, and the International Color Consortium’s registry, read December 1, 2026'),
    'specs': [('Sheets', 'Five 11 by 17 in sheets for 20 pages, folded once and nested'),
              ('Stock', 'Uncoated text, 80 lb; uncoated cover, 65 lb, scored, creased along the fold, before '
                        'folding'),
              # Apply 1, B12 (FE13-16 e): "the printing plates, one for each ink", at the word's first use
              ('Ink', 'Four-color process, total ink 280 percent at most; Charcoal type from the black ink alone, '
                      'overprinting, printed over the inks below so no gap shows if the printing plates, one for each '
                      'ink, shift'),
              ('Press file', 'PDF/X-4, CMYK, GRACoL 2013 uncoated output intent, fonts embedded and never Type 3, an '
                             'older font form that draws each letter as a picture and that printers reject'),
              ('Reading file', 'Tagged, Letter pages at trim, RGB, aiming at PDF/UA-1'),
              # Apply 3, B27 (FE8-05; the research lead's F5: no printer's page states the figure, so it prints as our
              # starting figure and the printer's own governs)
              ('Fold', 'Where a dark page and a light page share one side of a sheet, the light ground crosses the '
                       'fold by 4.5 pt onto the dark page, our starting figure. Ask the printer for its folding '
                       'tolerance, and widen the lap to twice that figure if it is larger'),
              # Apply 1, FE8-10
              ('Proof', 'One press proof on the chosen stocks before the run. On it, read four things: the grounds of '
                        'pages 2 and 3 side by side, which come from two sheets, for one hue; page 6’s figure against its '
                        'dark bar, which print from different blacks; page 3 held to the light, for page 4’s ground '
                        'showing through; and the cover’s fold, for cracks in the ink')],
    'builders': ['Preflight both files, checking each against the list in Rule 25.9, before either goes to the '
                 'printer or online.'],
    'correct_caption': 'Page 18’s first two records, their sources and the dates we read them, at true size.',
    'correct_alt': 'The top of a table with two rows, each naming a record, its source and the date we read it.',
    'failure_caption': ('<strong>Fails Rule 24.13.</strong> The reading file is the press file’s imposed spreads, so a '
                        'screen reader meets page 20 beside page 1.'),
    'failure_alt': 'A PDF page showing the back cover beside the cover, as a printer’s sheet lays them out.',
}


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
        if slug in END_MATTER and n % 2:   # the recto after the parts names them as the contents do (addendum 7.4)
            line = _PAGES['contents']['map_end']
        page['foot'] = {'line': line, 'folio': str(n)}
    grouped = {x for a in ACTS for x in a['pages']}
    acts = [{'numeral': a['numeral'], 'label': a['label'], 'name': a['name'], 'page': str(nums[a['pages'][0]]),
             'entries': [{'name': _PAGES[x]['name'], 'page': str(nums[x])} for x in a['pages'][1:]]} for a in ACTS]
    if page.get('entries') == 'from ORDER':
        page['entries'] = [{'section': None, 'name': _PAGES[x]['name'], 'page': str(nums[x])}
                           for x in ORDER if x not in grouped and x not in ('cover', 'contents', 'back')]
    if page.get('acts') == 'from ACTS':
        page['acts'] = acts if slug == 'contents' else [{k: a[k] for k in ('numeral', 'label', 'name', 'page')}
                                                        for a in acts]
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
        # Apply 2 (B38): the phone's line, and the page that holds the brief's dated step, the council meeting
        'above_narrow': READER['above_narrow'].format(N=total),
        'step_page': ORDER.index('meeting') + 1,
        'contents_row_alt': READER['contents_row_alt'].format(N=total, pages=items),
        'status': {p['number']: p['read_aloud'] for p in pages},
    }


PAGES = {s: _page(s) for s in ORDER}

# A03 is page 3 on the report's system (DD15a-2.9): its headline, intro, sections and figures are the summary's own.
A03.update({
    'sources': PAGES['summary']['source_line'],
    'headline': PAGES['summary']['headline'],
    'intro': PAGES['summary']['intro'],
    'findings': PAGES['summary']['findings'],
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


# The chapter's opener is the pacing strip above the reader (DD15a-3.4): its alt names the beats.
W['opener_alt'] = pacing_alt()

# Each rule plate's view (hand-over 2, 2.5, and Engineer R's views), named by its own alt (AL15a-1, addendum 7.2).
VIEW_ALTS = {
    'pacing': pacing_alt(),
    'system': ('A verso and a recto of the report with the grid drawn over them: the trim and bleed, a 60 pt margin at '
               'each outside edge and 48 pt at the fold, and twelve columns across each page.'),
    'p05-rail': ('Page 5’s main column beside its margin rail at true size, under the baseline grid: each definition '
                 'starts on the line of the sentence it explains, and the rail ends on the pointer See page 10, every '
                 'step and owner.'),
    'p02-map': ('The booklet map: Research brief 01’s twenty pages as small outlines in pairs, the four dark pages '
                'filled, each part’s pages bracketed under its numeral, 01, 02 or 03, the two last pages under the '
                'words Back pages, and each page’s number underneath.'),
    # ED15c-2 (chat 15d): each part view's alt names every line it draws, so no run hangs alone in the words list
    # the kit adds after it ("Its words:"): a kicker with its Illustrative label, a two-line headline whole, a bar's
    # value with its unit.
    'p01-masthead': ('The top of the cover: the Oath & Action masthead, the issue number 01 at the right, '
                     'the kicker Report · The Public Record with the label '
                     'Illustrative: we invented everything in this brief, from the town to its figures, to show how a brief works., '
                     'and the title Who sets the hours?'),
    'p01-crop': ('The cover in its crop-of-B form: the masthead, the title, a line on what the brief follows, the three '
                 'parts and the date, and a large Charcoal ampersand at the lower right, sunk through the page’s foot '
                 'with its beak inside the trim.'),
    'p03-finding': ('Page 3’s first finding at true size: the figure 0 with its unit, hours open each week while Maria '
                    'T. is free, the head The service closes at 5 p.m. on weekdays, two sentences and the line Part '
                    'one, pages 4 to 7.'),
    'p04-numeral': ('Page 4’s question and numeral on Charcoal at true size: the numeral 01 and the Explain pillar icon '
                    'with its name, then the kicker The question with its Illustrative label over Who do they answer '
                    'to? in large light type.'),
    'p05-photo': ('Page 5 in its photograph form: the kicker A resident’s question with its Illustrative label, the '
                  'headline The hours a service keeps shape a resident’s day., the quote and the resident’s name, a 3:1 '
                  'frame marked Placeholder with the shot written in it, three short columns of text, and the running '
                  'foot Part one: The question.'),
    # CD-S16 (chat 15c): the view runs from the kicker to the source line (CD-S9), in the page's order.
    'p11-head': ('Page 11 at true size from its kicker to its source line: the kicker The budget with its Illustrative '
                 'label, the spread’s headline The council sets the hours that 40 of 100 units buy., the measure line '
                 'and the reading guide, then the evidence label Illustration with its grade line and the Illustrative '
                 'data label, three bars, public hours 40 units, the dark bar, facilities 35 units and access 25 units, '
                 'the notes and the source line.'),
    's06-figures': ('The case study spread’s two figures on one baseline, each under the evidence label Illustration '
                    'with its grade line and beside its chart’s title: 20 on the left, beside Maria T.’s household '
                    'keeps 20 units of 100 after the bills., and 0 on the right, beside She is free for none of the 40 '
                    'hours a week the service is open.'),
    'p16-card': ('Page 16’s ask card at true size: a thin red band across its top, the head Town council meeting, the '
                 'day 10 set large beside Tuesday, November 2026 and 7 p.m., the place, and the step to sign in with '
                 'the town clerk by 6:45 p.m.'),
    'p19-strip': ('The foot of page 19 at true size: the colophon’s five lines over our editorial signature, the '
                  'wordmark and the tagline, with the lockmark at the right.'),
    'p18-table': ('The top of page 18 at true size: the kicker Sources and methods with its Illustrative label, the '
                  'headline Where each figure in this brief comes from., and the sources table’s first two rows under '
                  'its heads Record, Source and Read, each naming a record, its source and the date we read it.'),
}

if __name__ == '__main__':
    arg = sys.argv[sys.argv.index('--page') + 1] if '--page' in sys.argv else 'all'
    out = page_words(arg) if arg not in ('A44', 'charts') else None
    if arg == 'all':
        out = {'series': SERIES, 'locked': LOCKED, 'pages': out, 'reader': dict(READER, **reader_lists()), 'a03': A03,
               'chapter': W, 'rules': R}
    if arg == 'A44':
        out = {'A44': dict(a44_words(), view_alts=VIEW_ALTS)}
    if arg == 'charts':
        out = {sid: chart_words(sid) for sid in CHARTS}
    print(json.dumps(out, ensure_ascii=False, indent=1))
