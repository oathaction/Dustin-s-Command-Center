"""Chapter 25, Print and presentation: every word a reader meets, as Python data (the editor, chat 15, December 5, 2026).

The design director's generator (`phase4_ch25_build.py`) imports this file and prints its words with `--page-words`;
Engineer P's renderers read them from there. Nothing here draws or places anything. One writer: the editor.

Sources of the words:
    work/handoffs/phase-4/20261201_Chapter-24-25-Words.md, section 8 (chat 15a), carried across exactly, with Dustin's
    answers Q15a-5 to Q15a-8 (DR-357 to DR-360) in them; typographic apostrophes and quotation marks (D3-1595).
    S04's words on the data slide are read from the approved chart kit's spec, never typed here (DV15a-12).
    The editor's chat 15 notes log every change from chat 15a's words, with its reason.

Shape (the editor's contract until the "Contracts" of the design director and Engineer P name another):
    PIECES         piece id (P01 to P07, chat 15a's provisional ids) -> its words, by face or slide, with slots named as
                   the specs' DD15a-4 slot tables name them
    Runs           a slot that holds an invented item inside real words is a list of runs, each {'text': ...} with an
                   optional 'label': 'Illustrative' that prints right after that run's last word, glued to it, and is
                   read right after it (AL15a-11, Rule 13.8). plain(runs) joins them for an alt or a PDF's text.
    W, R           the chapter's own words and the rules' words, R['25.1'] on (item 4)
    piece_words(x) one piece by id, or every piece with 'all'; run this file with --piece ID|all to print JSON
"""
import copy
import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parents[4]
LABEL = 'Illustrative'
TAGLINE = 'A country that answers to its people.'
COMMITMENT = 'Clarity is our duty. Action is our promise.'
PILLARS = ['Explain', 'Track', 'Connect', 'Act']
ADDRESS = 'oathandaction.org'          # DR-308: labeled Illustrative wherever it prints
WORDMARK_READ = 'Oath & Action'
LOCKMARK_READ = 'Oath and Action mechanism grid'


def _run(text, label=None):
    return {'text': text, 'label': label} if label else {'text': text}


def _s04():
    """S04's own words from the approved chart kit (DV15a-12): the data slide prints them word for word."""
    spec = json.loads((ROOT / 'work/build/chart-kit/specs/s04.json').read_text(encoding='utf-8'))
    return {k: spec[k] for k in ('evidence_label', 'grade_line', 'title', 'alt', 'measure_line', 'notes',
                                 'source_line')}


S04 = _s04()
# The footer row's short line (60 characters at most): the publisher and the survey; the period and the place print in
# the measure line above it, and the whole line goes to the speaker notes and the reading PDF (DR-373's form).
_SHORT = 'Source: U.S. Census Bureau, Current Population Survey.'
for _p in ('U.S. Census Bureau', 'Current Population Survey'):
    if _p not in S04['source_line']:
        raise SystemExit(f'S04’s source line no longer holds “{_p}”: the data slide’s short line must change')

PIECES = {
    # ============================================================================== P01, the one-page explainer, two faces
    'P01': {
        'name': 'One-page explainer',
        'front': {
            'masthead_read_aloud': 'Oath & Action, Explain',
            'series_line': 'Reform 101 · October 2026',
            'headline': 'Open primaries, explained.',
            'standfirst': ('What the rule says, who it leaves out and how to tell the committee what you think of a bill '
                           'that would change it.'),
            'blocks': [
                {'label': '01 The rule now',
                 'text': [_run('In Massachusetts, a voter enrolled in a party votes only in that party’s primary, and '
                               'an unenrolled voter, who belongs to no party, chooses one party’s ballot. Eight states '
                               'ran their primaries this way on October 1, 2026.')]},
                {'label': '02 Who it leaves out',
                 'text': [_run('Where the general election is easy to predict, the primary decides the seat. A voter '
                               'enrolled in another party has no say in that primary.')]},
                {'label': '03 The bill',
                 'text': [_run('H.99011', LABEL),
                          _run(' would let a voter enrolled in one party choose any party’s primary ballot, as the 15 '
                               'states with open primaries do. The committee hears it on October 28, and written '
                               'testimony is due by October 27.')]},
            ],
            'pointer': 'The back counts states by primary type and names each source.',
            'tracker': {
                'bill': [_run('H.99011', LABEL)],
                'step': 'Step 2 of 6: Hearing',
                'hearing': ['The committee hears it on October 28 at 10 a.m. in Room A-1.',
                            'Written testimony is due by October 27.'],
                'checked': [_run('Checked October 20, 2026', LABEL)],
            },
            'your_move': {
                'label': 'Your move',
                'text': [_run('Tell the committee what you think, for or against, in 90 seconds of testimony. Our script '
                              'is at oathandaction.org/act/h99011.', LABEL)],
                'action': 'Send testimony by October 27',
            },
            # Rule 08.2's footer: the lockmark, then the tagline as live text, and the address at the right.
            'foot': {
                'tagline': TAGLINE,
                'address': [_run(ADDRESS, LABEL)],
                'lockmark_read_aloud': LOCKMARK_READ,
            },
        },
        'back': {
            'kicker': 'Primary types by state',
            'evidence_label': 'Finding',
            'grade_line': 'Documented: a federal table of state laws and two newer laws',
            'chart_title': ('On October 1, 2026, Massachusetts was one of eight states whose primaries were open to '
                            'unaffiliated voters.'),
            'chart_alt': ('Bar chart of the 50 states by primary type on October 1, 2026: closed 9, partially closed 9, '
                          'partially open 4, open to unaffiliated voters 8, Massachusetts among them, open 15 and '
                          'multi-party 5.'),
            'measure_line': ('States by primary type, 50 states, as of October 1, 2026; the District of Columbia is not '
                             'in the count.'),
            'reading_guide': ('The bars run from the most closed type to the most open, with primaries that put every '
                              'party on one ballot last. Massachusetts’s type is the dark bar. Open primaries, the type '
                              'the bill would bring, are the largest group.'),
            # The counts as of October 1, 2026 (DV15a-15); the data lead's derived file is their one source.
            'bars': [
                {'label': 'Closed', 'value': 9, 'massachusetts': False},
                {'label': 'Partially closed', 'value': 9, 'massachusetts': False},
                {'label': 'Partially open', 'value': 4, 'massachusetts': False},
                {'label': 'Open to unaffiliated voters', 'value': 8, 'massachusetts': True},
                {'label': 'Open', 'value': 15, 'massachusetts': False},
                {'label': 'Multi-party', 'value': 5, 'massachusetts': False},
            ],
            'table': {'head': ['Type', 'States'], 'total': ['Total', '50']},
            'notes': ('Closed: only a party’s members vote in its primary. Partially closed: each party decides whether '
                      'unaffiliated voters may vote in it. Partially open: a voter may choose another party’s primary '
                      'but must declare it, which may change the voter’s party. Open to unaffiliated voters: voters in '
                      'no party, unenrolled in Massachusetts, choose one party’s primary; members vote in their own. '
                      'Open: any voter chooses one party’s primary. Multi-party: one ballot lists every party’s '
                      'candidates, and the top two or four advance, or the state sets its own rules.'),
            'louisiana_note': ('Louisiana, multi-party: closed primaries for Congress, its top court, utility regulator '
                               'and school board.'),
            'source_line': (
                'Source: U.S. Election Assistance Commission, a secondary source compiling state laws, Primary Types '
                'and Laws by State, April 2024, 50 states. Retrieved December 1, 2026. New Mexico Legislature, Senate '
                'Bill 16 (2025), Laws 2025, chapter 54, in effect July 1, 2025, New Mexico. Retrieved December 1, 2026. '
                'Louisiana Legislature, Act 1 of the 2024 First Extraordinary Session, as the Louisiana Secretary of '
                'State describes it in Types of Elections, primaries from 2026, Louisiana. Retrieved December 1, 2026. '
                'Our count from the commission’s table, with New Mexico and Louisiana updated to their laws as of '
                'October 1, 2026; parties set some of these rules, and a state’s type can change between elections. '
                'Massachusetts’s rule is M.G.L. c. 53, §§ 37 and 38.'),
            'foot': None,   # as the front's
        },
    },
    # ============================================================================== P02, the letterhead
    'P02': {
        'name': 'Letterhead',
        'masthead': [[_run('Oath & Action')], [_run(ADDRESS, LABEL)]],
        'wordmark_read_aloud': WORDMARK_READ,
        'date': 'October 20, 2026',
        'salutation': [_run('Dear Chair Whitcomb,', LABEL)],
        'paragraphs': [
            [_run('Thank you for scheduling the hearing on H.99011', LABEL),
             _run(' for October 28. I enclose the one-page explainer we give residents and our 90-second testimony '
                  'script. Both explain the current rule and what the bill would change, and they show a resident how '
                  'to testify, whatever their view.')],
            [_run('Several of our readers plan to testify in person, some for the first time.')],
        ],
        'close': 'With respect,',
        'signature': ['Dustin Cathcart', 'Founder and Editor'],
        # Rule 08.2's footer: the lockmark and the tagline at the left, the commitment at the right.
        'foot': {
            'tagline': TAGLINE,
            'commitment': COMMITMENT,
            'lockmark_read_aloud': LOCKMARK_READ,
        },
    },
    # ============================================================================== P03, slide: cover
    'P03': {
        'name': 'Slide, cover',
        'wordmark_read_aloud': WORDMARK_READ,
        # Rule 01.21: a content label, then the topic after a middle dot; the hearing's date moves to the audience line.
        'kicker': 'Explainer · Open primaries',
        'title': ['Who votes in the primary', 'that decides the seat?'],
        'tagline': TAGLINE,
        'audience': [_run('For the committee’s hearing on H.99011', LABEL), _run(' on October 28, 2026')],
        'lockmark_read_aloud': LOCKMARK_READ,
        'speaker_notes': [
            [_run('This briefing asks who votes in the primary that decides the seat. It explains the rule '
                  'Massachusetts uses now and what H.99011', LABEL),
             _run(' would change, and it leaves each witness to decide where they stand on the bill.')],
        ],
    },
    # ============================================================================== P04, slide: content
    'P04': {
        'name': 'Slide, content',
        'section_number': '02',
        'title': ['A voter enrolled in one party', 'has no say in another party’s primary.'],
        'body': ('In most districts the general election is easy to predict, so the contest that decides the seat is a '
                 'low-turnout primary. In Massachusetts, a party’s members vote only in its primary.'),
        'source_line': 'Source: our systems atlas, “Whether voters can fire them”.',
        'foot': 'Oath & Action · 02 Who it leaves out',
        'lockmark_read_aloud': LOCKMARK_READ,
        'speaker_notes': [
            [_run('The first sentence on the slide is our atlas’s, word for word. Source: Oath & Action, an interactive '
                  'version of our systems atlas, the guided story, part “Whether voters can fire them”.')],
            [_run('Massachusetts’s rule is M.G.L. c. 53, § 37. A voter enrolled in a party votes only in that party’s '
                  'primary, and an unenrolled voter, who belongs to no party, chooses one party’s ballot. So a voter '
                  'enrolled in one party has no say where another party’s primary decides the seat.')],
        ],
    },
    # ============================================================================== P05, slide: data (S04)
    'P05': {
        'name': 'Slide, data',
        'evidence_label': S04['evidence_label'],
        'grade_line': S04['grade_line'],
        # DR-373's form, as Rule 23.13 sets it for S04: a two-line title and a short source line on the slide, with
        # S04's own title, its notes and its whole source line in the speaker notes and the reading PDF's text.
        'title': ['The gap in reported voting between citizens', '18 to 24 and 65 and over grew to 27 points.'],
        'chart_alt': S04['alt'],
        'measure_line': S04['measure_line'],
        'source_line': _SHORT,
        'source_line_full': S04['source_line'],
        'foot': '02 Who it leaves out · 5 of 12',
        'lockmark_read_aloud': LOCKMARK_READ,
        'speaker_notes': [[_run(S04['title'])]] + [[_run(x)] for x in S04['notes']] + [[_run(S04['source_line'])]],
    },
    # ============================================================================== P06, the event poster
    'P06': {
        'name': 'Event poster',
        # Rule 01.21 and Rule 01.22: an Act piece's kicker is its label alone; the workshop is invented, so the label
        # follows it, and "Free" moves to the time line.
        'kicker': [_run('Act · How to take part', LABEL)],
        'wordmark_read_aloud': WORDMARK_READ,
        'headline': ['The hearing', '& the vote.'],
        'standfirst': ('A workshop for anyone testifying for the first time: what to say, how long you get and where to '
                       'sit.'),
        'photograph': {
            'label': 'Placeholder',
            'lines': [
                'Photograph to commission',
                'A resident testifying at a microphone in a state house hearing room, seen from the side at eye level, '
                'with the committee’s dais in frame.',
                'About 2:1, cropped from a 3:2 original · Black and white · Shot list, row 4',
                'Focal point: the witness and the microphone on the left third, the dais across the top third.',
                'Light: available light, as the room has it.',
                'Caption to write from the record: who, what, where and when, then the credit.',
            ],
        },
        'date': [_run('Thursday, November 5', LABEL)],
        'time': '6:30 to 8 p.m. · Free',
        'place': [_run('Wrenfield Public Library', LABEL)],
        'room': 'Meeting Room',
        'bring': {'label': 'Bring a question', 'line': 'About any rule that shapes your week'},
        'agenda': [
            {'time': '6:30 p.m.', 'head': 'How a hearing works',
             'text': 'How a committee schedules a hearing, and who may speak.'},
            {'time': '7 p.m.', 'head': 'Your 90 seconds',
             'text': ('You get 90 seconds. Name the rule and where it falls short before you ask the committee for what '
                      'you want. Then practice in pairs.')},
            {'time': '7:40 p.m.', 'head': 'In the room',
             'text': 'Where witnesses sit and sign in, and what the committee hears from them.'},
        ],
        'ask': [_run('Save a seat at oathandaction.org/workshop.', LABEL)],
        'icon_read_aloud': 'Testify',
        'pillars': list(PILLARS),
        'masthead_read_aloud': WORDMARK_READ,
        'lockmark_read_aloud': LOCKMARK_READ,
    },
    # ============================================================================== P07, the table tent
    'P07': {
        'name': 'Table tent',
        'face_a': {
            'kicker': 'Sign in here',
            'message': ['Find your hearing', 'on the sign-in list.'],
            'venue': [_run('Community workshop · Wrenfield Public Library', LABEL)],
            'wordmark_read_aloud': WORDMARK_READ,
            'lockmark_read_aloud': LOCKMARK_READ,
        },
        'face_b': {
            'kicker': 'Testifying for the first time?',
            'message': ['Sign in here', 'before the workshop starts.'],
            'venue': [_run('Community workshop · Wrenfield Public Library', LABEL)],
            'wordmark_read_aloud': WORDMARK_READ,
            'lockmark_read_aloud': LOCKMARK_READ,
        },
    },
}

# ================================================================================================ the charts' words
# For the data lead's specs (DV15-4), keyed by spec id; the anatomy is the explainer's own, above.
CHARTS = {
    'S106': {
        'piece': 'P01',
        'reader_question': 'How many states hold each kind of primary, and where does Massachusetts fall?',
        'table_caption': 'States by primary type, October 1, 2026',
    },
    'S107': {
        'piece': 'P01',
        'reader_question': 'Where is H.99011 on its way to becoming law?',
        'title': 'On October 20, 2026, H.99011 was at its hearing, the second of six steps.',
        'measure_line': 'The six steps from filing to the governor, with the date each step was done, as of October 20, 2026',
        'steps': ['Filed', 'Hearing', 'Committee vote', 'First chamber', 'Second chamber', 'Governor'],
        'now_words': 'Step {n} of 6: {step}',
        'done_words': 'Done, {date}',
        'filed': 'March 3, 2025',
        'alt': ('A row of six numbered steps for H.99011, an Illustrative bill: 1, filed, done on March 3, 2025; 2, '
                'hearing, now; 3, committee vote; 4, first chamber; 5, second chamber; 6, governor, each not yet.'),
        'table_caption': 'The actions on H.99011',
        'chart_label': 'Illustrative data',
    },
}


# ================================================================================================ chapter words (item 4)
W = {}
R = {}


# ================================================================================================ helpers
def plain(runs):
    """Runs as one string, each label read right after its run: for an alt, a PDF's text or a speaker's notes."""
    if isinstance(runs, str):
        return runs
    return ''.join(r['text'] + (f' ({r["label"]})' if r.get('label') else '') for r in runs)


def piece_words(which='all'):
    if which == 'all':
        return copy.deepcopy(PIECES)
    return copy.deepcopy(PIECES[which])


if __name__ == '__main__':
    arg = sys.argv[sys.argv.index('--piece') + 1] if '--piece' in sys.argv else 'all'
    print(json.dumps(piece_words(arg), ensure_ascii=False, indent=1))
