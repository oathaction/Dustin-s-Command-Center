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
                   print them as JSON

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

# The design director's running order sets this list; until it lands, chat 15a's twelve pages stand.
ORDER = ['cover', 'contents', 'summary', 'opener_1', 'question', 'route', 'budget', 'revised_route', 'household',
         'action', 'sources', 'back']

# Words below may name another page by its slug in braces, as {budget}; page_words() gives the page's number.
_PAGES = {
    # ---------------------------------------------------------------------------------------------- Cover (R01)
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
    # ---------------------------------------------------------------------------------------------- Contents (R02)
    'contents': {
        'name': 'Contents',
        'template': 'Contents',
        'tone': 'light',
        'kicker': 'Contents',
        'label': LABEL,
        'headline': ['Start with a question', 'and follow the record.'],
        'intro': 'We follow one resident’s question from the town’s budget to the council that can answer it.',
        'list_head': {'entries': 'In this brief', 'page': 'Page'},
        # Each entry is its page's name, word for word; an opener's entry takes its section number before it.
        'entries': 'from ORDER',
    },
    # ---------------------------------------------------------------------------------------------- Summary (R03)
    'summary': {
        'name': 'Summary',
        'template': 'Executive summary',
        'tone': 'light',
        'kicker': 'Summary',
        'label': LABEL,
        'headline': ['A useful question', 'has a clear address.'],
        'intro': ('A town sets aside 100 units of its budget for one public service, and each unit is one percent of '
                  'that money. A resident wants to know whether the service is open at the hours people can use it.'),
        'parts': [
            {'head': 'Where the money goes',
             'text': ('Of the 100 units, 40 pay for public hours, the time the service is open. Facilities take 35 '
                      'and access 25. The amounts show what the town meant to buy, and page {revised_route} asks '
                      'whether it worked.')},
            {'head': 'Who decides',
             'text': ('The resident sends a question to the town clerk, who puts it on the council’s agenda. The '
                      'council weighs it at a public meeting, and the council office publishes the decision with its '
                      'reasons.')},
            {'head': 'Why the hours matter',
             'text': ('A shift at work or someone to care for can keep a resident away during the hours a service '
                      'publishes. Knowing which hours they miss helps a resident ask a specific question.')},
        ],
        'evidence_label': 'Illustration',
        'chart_label': LABEL_DATA,
        # Kept for the alt and the table; the design director may leave it unprinted (DV15a-4).
        'rail_title': 'The brief rests on four invented figures.',
        'figures': [
            {'figure': '100', 'words': 'units for the service, page {budget}'},
            {'figure': '40', 'words': 'units for public hours, page {budget}'},
            {'figure': '4', 'words': 'steps from question to published answer, page {route}'},
            {'figure': '20', 'words': 'units a household has left after the bills, page {household}'},
        ],
        'source_line': 'Source: pages {route}, {budget} and {household} of this brief, which name their invented '
                       'records.',
    },
    # ---------------------------------------------------------------------------------------------- Opener (R04)
    'opener_1': {
        'name': 'The decision on the hours',
        'template': 'Section opener',
        'tone': 'dark',
        'section_number': '01',
        'kicker': '01 / The decision on the hours',
        'label': LABEL,
        'title': ['Who do they', 'answer to?'],
        'pillar': 'Explain',
        'pillar_read_aloud': 'Explain pillar mark',
        'dek': 'The next six pages name the office that sets the hours and show you when to ask it about them.',
    },
    # ---------------------------------------------------------------------------------------------- Narrative (R05)
    'question': {
        'name': 'The question',
        'template': 'Narrative',
        'tone': 'light',
        'kicker': 'The question',
        'label': LABEL,
        'headline': ['The hours a service keeps', 'shape a resident’s day.'],
        'quote': '“I finally understood why the council meeting mattered while there was still time to speak.”',
        'attribution': 'Maria T., a resident and home health aide',
        'columns': [
            {'head': 'What she asks',
             'text': ('Her question asks who sets the hours and on what evidence, so an office can answer it. The '
                      'next pages name that office and point to its published process.')},
            {'head': 'Where to take part',
             'text': ('The town clerk’s procedure gives a resident two ways in: a question placed on the council’s '
                      'agenda, and a turn to speak during public comment, which opens each meeting. The council '
                      'office then publishes the answer with its reasons.')},
            {'head': 'After the decision',
             'text': ('We go back to the record once the council decides, and report whether the step it named '
                      'happened and what it left open.')},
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
    },
    # ---------------------------------------------------------------------------------------------- System map (R06)
    'route': {
        'name': 'The route to an answer',
        'template': 'System map',
        'tone': 'light',
        'kicker': 'The route to an answer',
        'label': LABEL,
        'evidence_label': 'Illustration',
        'grade_line': 'From the town clerk’s procedure, revised March 2026',
        'headline': ['Every step', 'belongs to someone.'],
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
    },
    # ---------------------------------------------------------------------------------------------- Evidence (R07)
    'budget': {
        'name': 'The budget',
        'template': 'Evidence',
        'tone': 'light',
        'kicker': 'The budget',
        'label': LABEL,
        'evidence_label': 'Illustration',
        'grade_line': 'From the town’s budget for fiscal 2026',
        'headline': ['Public hours get 40', 'of the service’s 100 units.'],
        'measure_line': 'Units of the service’s budget, each one percent of the 100 units the town sets aside.',
        'reading_guide': ('Each bar is one use the budget names, drawn from zero. Public hours, the use the resident '
                          'asks about, is the red bar.'),
        'chart_label': LABEL_DATA,
        'bars': [
            {'label': 'Public hours', 'value': 40, 'value_text': '40 units', 'red': True},
            {'label': 'Facilities', 'value': 35, 'value_text': '35 units', 'red': False},
            {'label': 'Access', 'value': 25, 'value_text': '25 units', 'red': False},
        ],
        'annotation': 'The hours the resident asks about',
        'notes': 'How much a town sets aside for a service does not, by itself, show how good the service is.',
        'source_line': 'Source: Town budget, table 4.',
        'table': {'head': ['Use', 'Units'],
                  'rows': [['Public hours', '40'], ['Facilities', '35'], ['Access', '25']],
                  'total': ['Total', '100']},
    },
    # ---------------------------------------------------------------------------------------------- Comparison (R08)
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
    },
    # ---------------------------------------------------------------------------------------------- Case study (R09)
    'household': {
        'name': 'One household',
        'template': 'Case study',
        'tone': 'light',
        'kicker': 'One household',
        'label': LABEL,
        'headline': ['What remains', 'after the bills?'],
        'intro': 'A household brings in 100 units of income in one period. Housing takes 35 and other costs take 45.',
        'evidence_label': 'Illustration',
        'chart_title': ['One household keeps 20 of its 100 units', 'after the bills.'],
        'measure_line': 'Units of one household’s income in one period, each one percent of what it brings in.',
        'chart_label': LABEL_DATA,
        'figure': '20',
        'figure_words': 'units left after the bills',
        'context_bars': [
            {'label': 'Housing', 'value': 35},
            {'label': 'Other costs', 'value': 45},
            {'label': 'Left over', 'value': 20},
        ],
        'notes': ('Those 20 units are a flow, an amount that arrives over a period. Saved, they add to a stock, an '
                  'amount built up over time, such as savings. When the service is closed at the only hours a '
                  'household is free, a substitute comes out of what is left over.'),
        'table': {'head': ['One period', 'Units'],
                  'rows': [['Income', '100'], ['Housing', '35'], ['Other costs', '45']],
                  'total': ['Left over', '20']},
    },
    # ---------------------------------------------------------------------------------------------- Action (R10)
    'action': {
        'name': 'What you can do',
        'template': 'Action',
        'tone': 'light',
        'kicker': 'What you can do',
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
        'meeting': {
            'date': 'Tuesday, November 10, 2026, 7 p.m.',
            'date_lines': ['Tuesday,', 'November 10,', '2026, 7 p.m.'],
            'place': 'Council chamber, second floor. Sign in by 6:45 p.m. to speak during public comment.',
        },
    },
    # ---------------------------------------------------------------------------------------------- Sources (R11)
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
                ['Household example', 'Illustrative arithmetic, one period'],
                ['Use of the service',
                 'Counter log, visits per open hour and residents served, fiscal 2025 and 2026. We have asked the town '
                 'for it, for our follow-up.'],
            ],
        },
        'method': {'head': 'Method',
                   'text': ('We name every quantity and give it a period or a budget line. Bars start at zero on one '
                            'scale, and a table beside each chart gives its values as text.')},
        'invented': {'head': 'What is invented',
                     'text': ('Every figure, place, person, date and source in this brief is invented to show how a '
                              'brief works, and the label at the head of each page says so. A brief built on real '
                              'records lists each one here, with the date we read it.')},
        # DR-102 and DR-308: the colophon names the editor as the contact and prints no address until the web
        # address is settled. "Cover:" and the cover photograph's caption join it once a photograph is commissioned.
        'colophon': ['Research brief 01 · October 2026 · Contact: the editor', 'Set in Inter Tight, Inter and Lora.'],
        'cover_caption': None,
        'strip_read_aloud': 'Oath & Action, our editorial signature: A country that answers to its people.',
    },
    # ---------------------------------------------------------------------------------------------- Back cover (R12)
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
# specs (DD15a-2 with the chat 15 corrections) as the reader shows each page: the cover in its crop-of-B form and page
# 5 in its short form, since a published issue prints no placeholder (Rule 16.8). The photograph forms, which Rules
# 24.5 and 24.8 show as plates, take `alt_photograph`.
_ALTS = {
    'cover': ('Page {n} of Research brief 01, the cover on Newsprint: our masthead with the issue number 01, the series '
              'line, the headline The decision behind the service., a line on what the brief follows, and a large '
              'ampersand running off the lower right corner. Every figure, place and person in the brief is '
              'Illustrative, and the page’s words follow below.'),
    'contents': ('Page {n} of Research brief 01, the contents on Newsprint: the headline, one line on what the brief '
                 'follows, and a list of pages {first_inside} to {last_inside}, each by its name and number. The '
                 'page’s words follow below.'),
    'summary': ('Page {n} of Research brief 01, the summary on Newsprint: the headline, an intro, three short sections '
                'side by side and a row of four large figures, 100, 40, 4 and 20, under one Illustrative data label. '
                'The page’s words follow below.'),
    'opener_1': ('Page {n} of Research brief 01, a section opener on Charcoal: the Explain pillar icon at large size, '
                 'and low on the page the section’s number and name, the headline Who do they answer to? and a line '
                 'on what the section covers. The page’s words follow below.'),
    'question': ('Page {n} of Research brief 01, a narrative page on Newsprint: the headline, a pull quote from an '
                 'Illustrative resident with her name under it, and three short columns of text. The page’s words '
                 'follow below.'),
    'route': ('Page {n} of Research brief 01, the route to an answer on Newsprint: four numbered steps in four lanes, '
              'for the resident, the town clerk, the council and the council office, joined by arrows, with notes at '
              'steps 2 and 3 where the public can take part. Every item is Illustrative, and the page’s words follow '
              'below.'),
    'budget': ('Page {n} of Research brief 01, the budget on Newsprint: the headline, three bars from one zero line '
               'with Public hours the red bar at 40 units, and a table of the same values with their total of 100. '
               'Every figure on it is Illustrative, and the page’s words follow below.'),
    'revised_route': ('Page {n} of Research brief 01, the revised route on Newsprint: the counts 5 and 4 set large over '
                      'two cards, the earlier route of five steps and the route now of four, each listing its steps '
                      'and who acts, then a closing section. Every figure is Illustrative, and the page’s words follow '
                      'below.'),
    'household': ('Page {n} of Research brief 01, one household on Newsprint: the headline, the figure 20 at large size '
                  'with bars for housing, other costs and what is left over, and a table of the household’s income '
                  'and costs. Every figure is Illustrative, and the page’s words follow below.'),
    'action': ('Page {n} of Research brief 01, what you can do on Newsprint: four short moves split by the ampersand '
               'divider, and beside them a card under a red band with the council meeting’s date, time and room. The '
               'date and room are Illustrative, and the page’s words follow below.'),
    'sources': ('Page {n} of Research brief 01, sources and methods on Newsprint: a table of four records and their '
                'sources, two short sections, the colophon, and our editorial signature across the foot. The sources '
                'are Illustrative, and the page’s words follow below.'),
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

# ================================================================================================ the reader (DD15a-3)
READER = {
    'above': '{N} pages on US Letter, 8.5 by 11 in. Wide screens show facing pages, as the printed booklet opens, and '
             'narrow screens show one page at a time.',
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
    'section_label': 'Summary',
    'title': 'Oath & Action, Research brief 01, page 3: Summary (studio sample)',
    'sources': ('Sources: Town budget, fiscal 2026, table 4; Town clerk, public comment procedure, section 3, revised '
                'March 2026.'),
    'alt': ('A sample of page 3 of Oath & Action’s Research brief 01, the summary, on US Letter: the lockmark and the '
            'label Summary at the head, the headline A useful question has a clear address., an intro about a town’s '
            'budget for one public service, three short sections headed Where the money goes, Who decides and Why the '
            'hours matter, and a rail of invented figures, 100 units for the service, 40 units for public hours and 4 '
            'steps from question to published answer, under one Illustrative data label.'),
    'plate_line': ('Every figure on the page is invented, as our fifth edition printed it, and carries the '
                   'Illustrative label beside it.'),
    'census_note': ('V5’s full words replace the four completions (chat 15a, '
                    '`work/handoffs/phase-4/20261201_Chapter-24-25-Words.md`, section 7); every figure is invented and '
                    'labeled Illustrative (Q15a-1).'),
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
        page['foot'] = {'line': SERIES['foot_line'], 'folio': str(n)}
    if page.get('entries') == 'from ORDER':
        page['entries'] = [
            {'section': _PAGES[s].get('section_number'), 'name': _PAGES[s]['name'], 'page': str(nums[s])}
            for s in ORDER if s not in ('cover', 'contents', 'back')]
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
    items = '; '.join(READER['contents_row_item'].format(n=p['number'], name=p['name'], tone=p['tone'])
                      for p in pages)
    return {
        'above': READER['above'].format(N=total),
        'contents_row_alt': READER['contents_row_alt'].format(N=total, pages=items),
        'status': {p['number']: p['read_aloud'] for p in pages},
    }


PAGES = {s: _page(s) for s in ORDER}

# A03 is page 3 on the report's system (DD15a-2.9): its headline, intro, sections and figures are the summary's own.
A03.update({
    'headline': PAGES['summary']['headline'],
    'intro': PAGES['summary']['intro'],
    'sections': [{'head': x['head'], 'text': x['text']} for x in PAGES['summary']['parts']],
    'figures': [{'figure': x['figure'], 'words': x['words']} for x in PAGES['summary']['figures']],
    'chart_label': LABEL_DATA,
    'label': LABEL,
    'series': SERIES['foot_line'],
})

# ================================================================================================ Engineer R's shape
# R15-C2 (Engineer R's notes, "Contracts", 01:18 UTC): what `phase4_ch24_build.py --page-words A44` prints. Each
# template's slot keys as R15-C2 names them; `label` is True where the page takes the Illustrative label after its kicker.
_TEMPLATE_KEY = {'Cover': 'cover', 'Contents': 'contents', 'Executive summary': 'summary', 'Section opener': 'opener',
                 'Narrative': 'narrative', 'System map': 'system-map', 'Evidence': 'evidence',
                 'Comparison': 'comparison', 'Case study': 'case-study', 'Action': 'action',
                 'Sources and methods': 'sources', 'Back cover': 'back-cover'}


def _evidence(p):
    return [p['evidence_label'], p.get('grade_line')] if p.get('evidence_label') else None


def _r15(p):
    t = _TEMPLATE_KEY.get(p['template'], p['template'].lower().replace(' ', '-'))
    out = {'template': t, 'name': p['name'], 'alt': p['alt'], 'label': bool(p.get('label'))}
    if p.get('kicker'):
        out['kicker'] = p['kicker']
    if p.get('alt_photograph'):
        out['alt_photograph'] = p['alt_photograph']
    if t == 'cover':
        out.update(numeral=p['issue_numeral'], title=p['title'], dek=p['dek'], placeholder=p['photograph']['lines'])
    elif t == 'contents':
        out.update(headline=p['headline'], intro=p['intro'],
                   list_head=[p['list_head']['entries'], p['list_head']['page']],
                   entries=[[e['name'], e['page']] + ([e['section']] if e['section'] else []) for e in p['entries']])
    elif t == 'summary':
        out.update(headline=p['headline'], intro=p['intro'], parts=[[x['head'], x['text']] for x in p['parts']],
                   evidence=_evidence(p), chart_label=p['chart_label'], title=p['rail_title'],
                   figures=[[x['figure'], x['words']] for x in p['figures']], source=p['source_line'])
    elif t == 'opener':
        out.update(title=p['title'], dek=p['dek'], pillar=p['pillar'].lower(), section=p['section_number'])
    elif t == 'narrative':
        out.update(headline=p['headline'], quote=p['quote'], attribution=p['attribution'],
                   placeholder=p['photograph']['lines'], columns=[[x['head'], x['text']] for x in p['columns']])
    elif t == 'system-map':
        out.update(evidence=_evidence(p), headline=p['headline'], reading_guide=p['reading_guide'],
                   chart_label=p['chart_label'], lanes=p['lanes'], steps=p['steps'], source=p['source_line'])
    elif t == 'evidence':
        out.update(evidence=_evidence(p), headline=p['headline'], measure=p['measure_line'],
                   reading_guide=p['reading_guide'], chart_label=p['chart_label'], bars=p['bars'],
                   annotation=p['annotation'], notes=p['notes'], source=p['source_line'], table=p['table'])
    elif t == 'comparison':
        out.update(headline=p['headline'], intro=p['intro'], chart_label=p['chart_label'],
                   counts=[[x['figure'], x['words']] for x in p['counts']],
                   cards=[[c['name'], c['fields'][0]['value'], c['fields'][0]['note']] for c in p['cards']],
                   card_fields=p['cards'], source=p['source_line'], subhead=p['subhead'], paragraph=p['paragraph'])
    elif t == 'case-study':
        out.update(headline=p['headline'], intro=p['intro'], evidence=_evidence(p), chart_title=p['chart_title'],
                   measure=p['measure_line'], chart_label=p['chart_label'], figure=p['figure'],
                   figure_words=p['figure_words'], context_bars=p['context_bars'], table=p['table'], notes=p['notes'])
    elif t == 'action':
        out.update(headline=p['headline'], moves=[[x['head'], x['text']] for x in p['moves']],
                   hinge_after_move=p['hinge_after_move'],
                   card={'date': p['meeting']['date_lines'], 'place': p['meeting']['place']})
    elif t == 'sources':
        out.update(headline=p['headline'], table_head=p['table']['head'], records=p['table']['rows'],
                   method=[p['method']['head'], p['method']['text']],
                   invented=[p['invented']['head'], p['invented']['text']], colophon=p['colophon'],
                   strip_read_aloud=p['strip_read_aloud'])
    elif t == 'back-cover':
        out.update(tagline=p['tagline'], promise=p['promise'], pillars=p['pillars'])
    else:   # a template the 20-page order adds: its slots as written, every key but the shared ones
        out.update({k: v for k, v in p.items() if k not in ('number', 'slug', 'side', 'read_aloud', 'bookmark',
                                                            'template', 'tone', 'foot', 'kicker', 'label', 'alt',
                                                            'alt_photograph', 'name')})
    if p.get('rail'):
        out['rail'] = [[x['kind'], x.get('head'), x['text']] for x in p['rail']]
    return out


def a44_words():
    """The whole report in R15-C2's shape: report, pages by number, reader, pacing_alt."""
    lists = reader_lists()
    return {
        'report': {'title': SERIES['pdf_title'], 'foot': SERIES['foot_line'], 'illustrative': LABEL,
                   'illustrative_data': LABEL_DATA, 'placeholder': 'Placeholder'},
        'pages': {str(p['number']): _r15(p) for p in page_words('all')},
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
    pages = page_words('all')
    dark = [p for p in pages if p['tone'] == 'dark']
    dark_words = ', '.join(f'{p["number"]} {p["name"]}' for p in dark[:-1]) + (' and ' if len(dark) > 1 else '') + \
        (f'{dark[-1]["number"]} {dark[-1]["name"]}' if dark else '')
    return (f'The {len(pages)} pages of Research brief 01 in a row, small, paired as the booklet opens: the cover alone, '
            f'then facing pages, then the back cover alone. The dark pages are {dark_words}, and the rest are light.')


if __name__ == '__main__':
    arg = sys.argv[sys.argv.index('--page') + 1] if '--page' in sys.argv else 'all'
    out = page_words(arg) if arg != 'A44' else None
    if arg == 'all':
        out = {'series': SERIES, 'locked': LOCKED, 'pages': out, 'reader': dict(READER, **reader_lists()), 'a03': A03}
    if arg == 'A44':
        out = {'A44': a44_words()}
    print(json.dumps(out, ensure_ascii=False, indent=1))
