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
# CR-S14 (chat 15c): the data slide's measure line in one line, 90 characters at most, inside 1,680 px at the slide's
# caption size (Inter 400, 36 px; 1,599 px by Inter 4.0's advance widths), so the evidence line can move under the
# section label. It changes S04's form only: the measure, the population, the age groups, the period, the place and
# where the scale starts are S04's ("by age" as Table A-1 names it; "November 2020 and 2024" as its source line dates
# the two presidential elections). S04's whole measure line goes to the speaker notes after its title.
_SHORT_MEASURE = 'Citizens who reported voting, percent, by age, November 2020 and 2024, U.S.; scale from 40'
for _p in ('Citizens who reported voting', 'percent', 'by age group', '2020 and 2024 presidential elections',
           'United States', 'the scale runs from 40 to 80 percent'):
    if _p not in S04['measure_line']:
        raise SystemExit(f'S04’s measure line no longer holds “{_p}”: the data slide’s short measure line must change')
if len(_SHORT_MEASURE) > 90:
    raise SystemExit('The data slide’s short measure line runs past 90 characters (CR-S14)')

# DR-424 (chat 15d): the printed poster's alt, for A48's one export view and for Rule 25.7's plate, where it stands first.
# Apply 3, B13 and B11 (DR-466): the headline, the first label with its meaning and the access line
_POSTER_ALT = ('A tall poster on Newsprint for a free workshop on speaking at a public hearing for the first time, under '
               'the label Illustrative: we invented this workshop to show how a poster works, so no event is on this '
               'date. The headline You get 90 seconds. is set large at the top over a line on what the workshop covers, '
               'then the date Thursday, November 5, 6:30 to 8 p.m. at Wrenfield Public Library, a line on access, a '
               'three-part agenda and a card under a red band to save a seat.')

PIECES = {
    # ============================================================================== P01, the one-page explainer, two faces
    'P01': {
        'name': 'One-page explainer',
        # The reading PDF's title (AL15a-8, item 3).
        'title': 'Reform 101: Open primaries, explained',
        'front': {
            'masthead': 'Explain',
            # ED15c-2 (chat 15d): the alt names each line the front draws, so the kit's list after it ("Its words:")
            # holds no word cut from its line: the tracker's six steps in S107's form, the as-of date and the card's
            # head with their labels, and the footer's labeled web address.
            'alt': ('The front of a one-page explainer on Newsprint: our Explain masthead, the headline Open primaries, '
                    'explained., and three numbered blocks headed 01 The rule now, 02 Which primary and 03 The bill, '
                    'the last under the label Illustrative: we invented this bill and its hearing. A tracker for H.99011, an Illustrative bill, follows at Step '
                    '2 of 6: Hearing, with six numbered steps: 1, filed, done on March 3, 2025; 2, hearing, now; 3, '
                    'committee vote; 4, first chamber; 5, second chamber; 6, governor, each not yet, as of December 1, '
                    '2026, under an Illustrative label. A card under a red band, headed What you can do with an '
                    'Illustrative label, asks for written testimony by email by Monday, December 14, and a footer holds '
                    'our tagline, the date and our web address with its Illustrative label.'),
            'masthead_read_aloud': 'Oath & Action, Explain',
            # Rule 01.21 (addendum 7.2, ED15-1): the short line above the headline is the kicker; the date moves to the
            # foot. The sheet is dated December 5, 2026, the day its last source was read (Louisiana's page, ST-1),
            # so none postdates it; the counts stay as of December 1, 2026.
            'kicker': 'Explainer · Reform 101',
            'headline': 'Open primaries, explained.',
            # NB-1: the rule as a supporter of it would accept, with the step § 38 allows.
            # Apply 3 (FE3-12; the research lead's F4, row 4.3): the deck says what a primary is, in the finding's own
            # first sentence, then who may vote and how to tell the committee. Two lines of 504 pt, 144 characters (the
            # design director's Spec 11: the front holds two lines; the finding's whole deck set four)
            'standfirst': ('A primary is the election that chooses each party’s candidate. This sheet says who may vote '
                           'in one and how to tell the committee what you think.'),
            'blocks': [
                {'label': '01 The rule now',
                 # ST-3, CE-10 and ST-4: "As of" before a status (Rule 13.10); the 15 is a real count, so it sits
                 # here, outside block 03's label.
                 # DR-414 (Dustin, December 5, by name): the Question 3 line, real and so unlabeled. DR-417 applied
                 # (Q15b-8, "As recommended", chat 15c): the evidence reader's scope, "every candidate for Congress
                 # and state office", since a Massachusetts state election includes Congress (M.G.L. c. 50, § 1), with
                 # the first sentence trimmed to "a voter in no party" so the block keeps ten lines of 160 pt (static
                 # Inter 400, 11 pt, greedy wrap; "an unenrolled voter, in no party," would set eleven). The block no
                 # longer says "unenrolled"; slide 2's speaker notes define it on their own.
                 # The state counts leave the front for the back, whose chart title gives the eight and whose bars
                 # give the 15 (the pointer sends the reader there).
                 'text': [_run('In Massachusetts, a party’s members vote only in its primary, and a voter in no party '
                               'chooses one party’s ballot. On November 3, 2026, voters rejected Question 3, which '
                               'would have put every candidate for Congress and state office on one primary ballot, '
                               '61 to 39 percent.')]},
                # Blocks 01 to 03 set 10, 7 and 9 lines at 160 pt (static Inter 400, 11 pt, greedy wrap), within the
                # slot's ten lines (text from 247.5 to 412.5 pt).
                # NB-1's head, "02 Who votes in which primary", sets 194 pt in the label style's capitals against the
                # block's 160 pt column (static Inter 700, 10 pt, +0.06 em), so the block and slide 2 take "Which primary".
                {'label': '02 Which primary',
                 'text': [_run('Where the general election is easy to predict, the primary decides the seat. A voter '
                               'enrolled in another party can vote in that primary only by leaving their party 20 days '
                               'or more before it.')]},
                # Every item in block 03 is invented (the bill, its hearing, its deadline), so the block takes one
                # Illustrative label at its head, on the block label's line, and each date keeps its day with a no-break space (the main
                # session's ruling, 02:34 UTC, after DR-97 and DR-360); invented items elsewhere keep their own.
                # Apply 3, B11 (FE12-02, in the short form DR-466 took): the sheet's first label says what the word
                # means. The label, a colon and `label_meaning` print as one paragraph (the accessibility lead's R5).
                # The label takes two more rows, so the text gives up one line: "primary ballot" is now "ballot",
                # and the block sets eight lines of 160 pt (static Inter 400, 11 pt, greedy wrap).
                {'label': '03 The bill', 'label_chip': LABEL,
                 'label_meaning': 'we invented this bill and its hearing.',
                 'text': [_run('H.99011 would bring open primaries to Massachusetts, letting a voter enrolled in one '
                               'party choose any party’s ballot. The committee hears it on '
                               'Tuesday, December\u00a015. Written testimony is due by Monday, December\u00a014.')]},
            ],
            'pointer': 'The back counts states by primary type and names each source.',
            'tracker': {
                'bill': [_run('H.99011', LABEL)],
                'step': 'Step 2 of 6: Hearing',
                # The hearing's date and the deadline print in block 3 and on the ask; the stepper repeats neither.
                'checked': [_run('As of December 1, 2026', LABEL)],
            },
            # ST-5: every item on the card is invented (the script's address and the deadline), so the card takes
            # one Illustrative label at its head, printed after "Your move" as block 03's is (D4-1159). CE-11: the
            # step names its place.
            # Apply 3: the card's head is Rule 01.22's label (FE1-15); the step says how to send testimony and where
            # the address is, and ends on its full stop (FE3-12, FE8-15). The step is one line of 480 pt at 14 pt, and
            # the text two lines at 11 pt (static Inter, greedy wrap). The key keeps its name, `your_move`.
            'your_move': {
                'label': 'What you can do',
                'label_chip': LABEL,
                'text': [_run('The committee’s address is on its hearing notice and at oathandaction.org/act/h99011, '
                              'where our script helps you say what you think, for or against, in 90 seconds.')],
                'action': 'Email written testimony to the committee by Monday, December\u00a014.',
            },
            # Rule 08.2's footer: the lockmark, then the tagline as live text, and the address at the right.
            'foot': {
                'tagline': TAGLINE,
                'date': 'December 5, 2026',
                'address': [_run(ADDRESS, LABEL)],
                'lockmark_read_aloud': LOCKMARK_READ,
            },
        },
        'back': {
            'alt': ('The back of the explainer on Newsprint: a bar chart of the 50 states by primary type on December 1, '
                    '2026, closed 9, partially closed 9, partially open 4, open to unaffiliated voters 8, the dark bar '
                    'for Massachusetts’s type, open 15 and multi-party 5, then what each type means, a note on '
                    'Louisiana and the sources, and a footer with our tagline, the date and our web address with its '
                    'Illustrative label.'),
            'kicker': 'Primary types by state',
            'evidence_label': 'Finding',
            'grade_line': 'Documented: a federal table of state laws and two newer laws',
            'chart_title': ('On December 1, 2026, Massachusetts was one of eight states whose primaries were open to '
                            'unaffiliated voters.'),
            'chart_alt': ('Bar chart of the 50 states by primary type on December 1, 2026: closed 9, partially closed 9, '
                          'partially open 4, open to unaffiliated voters 8, Massachusetts among them, open 15 and '
                          'multi-party 5.'),
            'measure_line': ('States by primary type, 50 states, as of December 1, 2026; the District of Columbia is not '
                             'in the count.'),
            'reading_guide': ('The bars run from the most closed type to the most open, with primaries that put every '
                              'party on one ballot last. Massachusetts’s type is the dark bar. Open primaries, the type '
                              # Apply 3, B19 (FE11-18; the research lead's F4, row 4.5): the comparison both ways
                              'the bill would bring, hold 15 states, and closed and partially closed primaries hold '
                              '18 between them.'),
            # The counts as of December 1, 2026, the day the research lead verified them (DV15a-15); the data lead's
            # derived file is their one source.
            'bars': [
                {'label': 'Closed', 'value': 9, 'massachusetts': False},
                {'label': 'Partially closed', 'value': 9, 'massachusetts': False},
                {'label': 'Partially open', 'value': 4, 'massachusetts': False},
                {'label': 'Open to unaffiliated voters', 'value': 8, 'massachusetts': True},
                {'label': 'Open', 'value': 15, 'massachusetts': False},
                {'label': 'Multi-party', 'value': 5, 'massachusetts': False},
            ],
            'table': {'head': ['Type', 'States'], 'total': ['Total', '50']},
            # EP15-2 (02:19 UTC): about 90 characters cut across the glossary and the source line, so the back's
            # flow ends by 709.5; no publisher, record, period, date or qualification left either.
            'notes': ('Closed: only a party’s members vote in its primary. Partially closed: each party decides whether '
                      'unaffiliated voters may vote in it. Partially open: a voter may choose another party’s primary by '
                      'declaring it, which may change their party. Open to unaffiliated voters: voters in no party '
                      'choose one party’s primary. Open: any voter picks one party’s primary. Multi-party: one ballot '
                      'lists all candidates; the top two or four advance, or the state sets its rules.'),
            # ST-1 and CE-12: Act 7 of 2026 moved Louisiana's House races to the open primary; the party primaries
            # left are for the U.S. Senate, the Supreme Court, the Public Service Commission and BESE, the state
            # school board, and voters in no party choose one. The six counts do not change.
            'louisiana_note': ('Louisiana, multi-party: from 2026, its primaries for the U.S. Senate, top court, utility '
                               'regulator and state school board are party primaries, where voters in no party choose '
                               'one.'),
            'source_line': (
                'Source: U.S. Election Assistance Commission, a secondary source, Primary Types '
                'and Laws by State, April 2024, 50 states. Retrieved December 1, 2026. New Mexico Legislature, Senate '
                'Bill 16 (2025), Laws 2025, chapter 54, in effect July 1, 2025, New Mexico. Retrieved December 1, 2026. '
                'Louisiana Legislature, Act 1 of the 2024 First Extraordinary Session and Act 7 of the 2026 Regular '
                'Session, as its Secretary of State describes them in Types of Elections, primaries from 2026, '
                'Louisiana. Retrieved December 5, 2026. '
                'Our count from the commission’s table, updated for New Mexico’s and Louisiana’s laws as of '
                'December 1, 2026; parties set some of these rules, and a state’s type can change between elections. '
                'Massachusetts’s rule is M.G.L. c. 53, §§ 37 and 38.'),
            # DR-414: the front's Question 3 line takes its own line on the back, after the source line (Engineer P
            # sets it), in H04's order; the shares count yes and no, without blanks.
            # Apply 3, B11 (the creative director's ruling; the main session's ruling of 21:58 UTC): the front's short
            # first label leaves out what is real, so this line says the vote is on record. Three words before the
            # colon; every word of the record after it stands as approved. Six lines of 246 pt, as before
            'front_source_line': ('Question 3, on the front, is on record: Secretary of the Commonwealth of Massachusetts, election '
                                  'statistics, ballot questions, state election of November 3, 2026, Massachusetts. '
                                  'Retrieved December 5, 2026. Yes 1,036,345, no 1,613,458; the shares leave out blank '
                                  'ballots.'),
            'foot': None,   # as the front's
        },
        # The plate's one overlay layer and its switch (chapter 23's form).
        'switch': 'Show the live area',
        'legend': 'Live area: every word sits 0.5 in or more inside the trim.',
        # The grid view (Rule 25.1's plate): its alt and each style's name, printed with its size and leading.
        'grid': {
            # ED15c-2 (chat 15d): the view draws a blank Letter sheet, not the front; the alt says so.
            'alt': ('A blank Letter sheet beside the print scale: twelve columns from x 54 to 558, the 16.5 pt baselines '
                    'and a line 0.5 in inside the trim drawn over the sheet, and each type style named with its size and '
                    'leading in points, its sample set in the explainer’s own words.'),
            'styles': {'display': 'Display', 'headline': 'Headline', 'h3': 'Subhead H3', 'quote': 'Quote',
                       'intro': 'Intro', 'h4': 'Subhead H4', 'body': 'Body', 'caption': 'Caption', 'label': 'Label'},
            # ED15c-2 (chat 15d): three samples set whole. Quote: the cut to two words left What the hanging; 18
            # characters, under the engineer's estimate of about 30 at 21 pt in 360 pt. Subhead H3 and Body: their cuts
            # repeated the Headline's and the Intro's words, which the kit's list keeps once, so each name stood in it
            # with no sample; H3 takes the whole headline (26 characters at 20 pt) and Body a block's own words (60
            # characters at 11 pt). The other samples keep the cut. CD15d-S2 (chat 15d, set by the main session after the
            # editor's run): the Headline's cut ended on the comma, "Open primaries,", just above H3's whole line, so it
            # takes the same words without the comma.
            # Apply 3 (FE3-12): the Quote sample follows the deck's new words, 25 characters
            'samples': {'headline': 'Open primaries', 'h3': 'Open primaries, explained.',
                        'quote': 'A primary is the election',
                        'body': 'In Massachusetts, a party’s members vote only in its primary'},
        },
        # One line for each overlay layer, by view, in the order the renderer draws them.
        'legends': {'front': ['Live area: every word sits 0.5 in or more inside the trim.'], 'back': ['Live area: every word sits 0.5 in or more inside the trim.'],
                    # R16-08 option A (DR-449): the kit draws the grid's live area first, so it takes key 1; CD16-S2: a
                    # no-break space keeps "to 558" on one line
                    'grid': ['Live area: every word sits 0.5 in or more inside the trim.',
                             'Twelve columns of 31 pt, from x 54 to\u00a0558.']},
    },
    # ============================================================================== P02, the letterhead
    'P02': {
        'name': 'Letterhead',
        # ED15c-2 (chat 15d): the alt names our name beside the web address and each of the three Illustrative labels.
        'alt': ('A Letter page on white: the wordmark at its head, with our name and web address at the right; a letter '
                'dated December 5, 2026 to a committee chair, with the chair’s address under the date, about the hearing '
                'on H.99011, signed by Dustin Cathcart, Founder and Editor; and a footer with our tagline and our '
                'editorial commitment. The web address, the chair’s address, the chair and the bill carry Illustrative '
                'labels.'),
        'switch': 'Show the live area',
        'legends': {'letter': ['Live area: every word sits 0.5 in or more inside the trim.'],
                    'second_sheet': ['Live area: every word sits 0.5 in or more inside the trim.']},
        'masthead': [[_run('Oath & Action')], [_run(ADDRESS, LABEL)]],
        'wordmark_read_aloud': WORDMARK_READ,
        'date': 'December 5, 2026',
        # Apply 3, B28 (FE8-17): the inside address, under the date at the left margin, three lines of the four the
        # rule allows; invented, so one Illustrative label follows its last line (the accessibility lead's R8)
        # The second line names no committee (the main session's ruling of 21:34 UTC): a made-up name beside a real
        # building would read as an error
        'inside_address': {'lines': ['Chair Whitcomb', 'The committee hearing H.99011',
                                     'State House, Boston, Massachusetts'],
                           'label': LABEL},
        'salutation': [_run('Dear Chair Whitcomb,', LABEL)],
        'paragraphs': [
            [_run('Thank you for scheduling the hearing on H.99011', LABEL),
             _run(' for December 15. I enclose the one-page explainer we give residents and our 90-second testimony '
                  'script. Both explain the current rule and what the bill would change, and they show residents how '
                  'to testify for or against the bill.')],
            # CE-13 and NB-4: the sentence on our readers' plans is cut, since it put an invented claim in a real
            # signer's voice.
        ],
        'close': 'With respect,',
        'signature': ['Dustin Cathcart', 'Founder and Editor'],
        # Apply 3, B28 (FE8-17; the design director's Spec 13; Engineer P's contract C6): the second sheet, the last
        # sheet of a longer letter, as a view of its own. One paragraph that runs on from a first sheet, then the
        # letter's own close and signature, and the page number's words for the footer. The bill is invented, so the
        # sheet carries its own label
        'second_sheet': {
            'paragraphs': [
                [_run('If the committee would like more copies of either before the hearing on H.99011', LABEL),
                 _run(', or the sources behind the explainer’s chart, write to the editor and we will send them.')],
            ],
            'page': 'Page 2',
            # The alt holds the paragraph whole, either side of the bill's label, so the kit's list keeps no half of it
            'alt': ('The second sheet of a longer letter, on white with no wordmark. Its last paragraph, on a bill '
                    'labeled Illustrative, reads: If the committee would like more copies of either before the '
                    'hearing on H.99011, or the sources behind the explainer’s chart, write to the editor and we will '
                    'send them. Under it come the close With respect, the signature of Dustin Cathcart, Founder and '
                    'Editor, and a footer with the lockmark at the left and Page 2 at the right.'),
        },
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
        # ED15c-2 (chat 15d): the alt holds the hearing's line whole, as the slide draws it either side of the bill's
        # label, so the kit's list keeps no half of it.
        'alt': ('A slide on Prussian, our dark blue, with the wordmark, the kicker Explainer · Open primaries, the title '
                'Who votes in the primary that decides the seat?, our tagline and the line For the committee’s hearing '
                'on H.99011, an Illustrative bill, on December 15, 2026.'),
        'legends': {'cover': ['The slide grid’s margins: 120 px at the sides, 96 px at the top and foot.']},
        'wordmark_read_aloud': WORDMARK_READ,
        # Rule 01.21: a content label, then the topic after a middle dot; the hearing's date moves to the audience line.
        'kicker': 'Explainer · Open primaries',
        'title': ['Who votes in the primary', 'that decides the seat?'],
        'tagline': TAGLINE,
        'audience': [_run('For the committee’s hearing on H.99011', LABEL), _run(' on December 15, 2026')],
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
        # NB-1: the section names what it covers; CR-S8: the numeral prints once, large, so the head drops it.
        'section_label': 'Which primary',
        'alt': ('A slide on Newsprint headed Which primary, with the section number 02, the title A voter '
                'enrolled in one party can’t vote in another party’s primary., a sentence on why the primary decides '
                'the seat in most districts and one on Massachusetts’s rule, and a source line.'),
        'legends': {'content': ['The slide grid’s margins: 120 px at the sides, 96 px at the top and foot.']},
        'section_number': '02',
        'title': ['A voter enrolled in one party', 'can’t vote in another party’s primary.'],
        'body': ('In most districts the general election is easy to predict, so the contest that decides the seat is a '
                 'low-turnout primary. In Massachusetts, a party’s members vote only in its primary.'),
        # Apply 3 (FE8-20)
        'source_line': 'Source: our systems atlas, “Whether voters can fire them.”',
        # The same form as slide 3's: the section, then the slide's place in the twelve-slide deck (15-MS-1).
        'foot': '02 Which primary · 4 of 12',
        'lockmark_read_aloud': LOCKMARK_READ,
        'speaker_notes': [
            # ST-7: the atlas's own evidence for the sentence, as the atlas words it (CL1700 and its indicator note).
            [_run('The first sentence on the slide is our atlas’s, word for word. Source: Oath & Action, an interactive '
                  'version of our systems atlas, the guided story, part “Whether voters can fire them”. The atlas '
                  'rests it on Unite America Institute, a reform advocacy group, which counted 383 of 435 U.S. House '
                  'seats as effectively decided in the 2026 primaries, from Cook Political Report ratings and by its '
                  'own definition of a decided seat.')],
            # NB-1: the rule in full, with § 38's 20-day step.
            [_run('Massachusetts’s rule is in the Massachusetts General Laws, chapter 53, sections 37 and 38. A voter '
                  'enrolled in a party votes only in that party’s primary, and an unenrolled voter, who belongs to no '
                  'party, chooses one party’s ballot. A voter may change or cancel their enrollment at any time but the '
                  '20 days before a primary, so an enrolled voter can vote in another party’s primary by leaving their '
                  'party 20 days or more before it.')],
        ],
    },
    # ============================================================================== P05, slide: data (S04)
    'P05': {
        'name': 'Slide, data',
        # NB-2: the section names what the chart shows, national general elections, and the notes open on its scope.
        'section_label': '03 Who votes',
        # ST-10 and CE-2: the slide's own title; the figures stay in the chart's sentence.
        'alt': ('A slide on Newsprint headed 03 Who votes, with the evidence label Finding, the title The age gap in '
                'reported voting grew., a dumbbell chart of reported voting by age group in the 2020 and 2024 general '
                'elections, in which the gap between the youngest and the oldest groups grows from 23 to 27 points, '
                'and a short source line naming the Census Bureau’s survey.'),
        'legends': {'data': ['The slide grid’s margins: 120 px at the sides, 96 px at the top and foot.']},
        'evidence_label': S04['evidence_label'],
        'grade_line': S04['grade_line'],
        # DR-373's form, as Rule 23.13 sets it for S04: a two-line title and a short source line on the slide, with
        # S04's own title, its whole measure line (CR-S14, chat 15c), its notes and its whole source line in the
        # speaker notes and the reading PDF's text.
        # One line of 38 characters at most (the design director's A47 fit, 02:32 UTC); S04's whole title opens the
        # speaker notes, and its whole source line closes them (DR-373's form).
        'title': ['The age gap in reported voting grew.'],
        'chart_alt': S04['alt'],
        # CR-S14 (chat 15c): one line on 360, the short form above; S04's whole line is in the speaker notes.
        'measure_line': _SHORT_MEASURE,
        'source_line': _SHORT,
        'source_line_full': S04['source_line'],
        'foot': '03 Who votes · 5 of 12',
        'lockmark_read_aloud': LOCKMARK_READ,
        'speaker_notes': ([[_run('This chart counts reported voting in the November general elections of 2020 and '
                                 '2024 across the United States, so it says nothing about primaries or any state’s '
                                 'primary rule.')]]
                          + [[_run(S04['title'])]] + [[_run(S04['measure_line'])]]
                          + [[_run(x)] for x in S04['notes']] + [[_run(S04['source_line'])]]),
    },
    # ============================================================================== P08, slide: section
    # Apply 3, B28 (FE8-12; the design director's Spec 12; Engineer P's contract C5): two more layouts, both on
    # Newsprint. The deck's order is cover, section, content, data, ask (P03, P08, P04, P05, P09).
    'P08': {
        'name': 'Slide, section',
        'section_label': 'Which primary',
        'alt': ('A slide on Newsprint that opens section 02, Which primary: the numeral 02 set large over the question '
                'Which primary can you vote in?'),
        'legends': {'section': ['The slide grid’s margins: 120 px at the sides, 96 px at the top and foot.']},
        'section_number': '02',
        # Two lines of Display, 787 and 853 px on 1,680 by the design director's measure
        'title': ['Which primary', 'can you vote in?'],
        'foot': '02 Which primary · 3 of 12',
        'lockmark_read_aloud': LOCKMARK_READ,
        'speaker_notes': [
            [_run('Section two asks which primary a Massachusetts voter can vote in. The next slide gives the rule.')],
        ],
    },
    # ============================================================================== P09, slide: the ask
    # The deck's last slide: the one ask card under its wordless red band, the day set large, and one step. The head is
    # Rule 01.22's label, as on the explainer (FE1-15). `date` names the day and the date lines once for a screen
    # reader; `title` is the step as plain words, for the slide's title in the tags and the .pptx, with the label read
    # right after the bill's number. The research lead's F4, row 4.6, holds each weekday.
    'P09': {
        'name': 'Slide, the ask',
        'kicker': 'What you can do',
        'alt': ('A slide on Newsprint headed What you can do: a card under a red band with the day 14 set large beside '
                'Monday, December 2026, the step Send written testimony on H.99011, an Illustrative bill, to the '
                'committee by Monday, December 14., and under the card the line The committee hears the bill on '
                'Tuesday, December 15, 2026.'),
        'legends': {'ask': ['The slide grid’s margins: 120 px at the sides, 96 px at the top and foot.']},
        'day': '14',
        'date_lines': ['Monday', 'December 2026'],
        'date': 'Monday, December 14, 2026',
        'step': [_run('Send written testimony on H.99011', LABEL),
                 _run(' to the committee by Monday, December\u00a014.')],
        'title': 'Send written testimony on H.99011 (Illustrative) to the committee by Monday, December 14.',
        'foot_line': 'The committee hears the bill on Tuesday, December 15, 2026.',
        'foot': 'What you can do · 12 of 12',
        'lockmark_read_aloud': LOCKMARK_READ,
        'speaker_notes': [
            [_run('The deck ends on one step with its date. Written testimony on H.99011', LABEL),
             _run(' is due the day before the hearing, and the explainer’s front says where to send it.')],
        ],
    },
    # ============================================================================== P06, the event poster
    'P06': {
        'name': 'Event poster',
        # DR-424 (board 3, A3, chat 15d): the poster prints with no photograph until one is commissioned, so A48 and its
        # `poster` view are the printed form, with today's headline and the line under it; the guide keeps the labeled
        # placeholder as the photograph form, a view of its own on Rule 25.7's plate. `alt` is the printed form's, and
        # `alts` carries both views by key (the view keys are the engineer's; `photograph` until its Contracts name one).
        'alt': _POSTER_ALT,
        'alts': {
            'poster': _POSTER_ALT,
            # The alt names the first label's line whole, so the kit's list keeps no run of it (ED15c-2)
            'photograph': ('The poster’s photograph form on Newsprint, for the same free workshop, under the same label, '
                           'Illustrative: we invented this workshop to show how a poster works, so no event is on this '
                           'date. It holds the '
                           'headline You get 90 seconds. and a line on what the workshop covers, a labeled '
                           'placeholder for a photograph of a resident at a hearing microphone with notes for the '
                           'photographer, then the date Thursday, November 5, 6:30 to 8 p.m. at Wrenfield Public '
                           'Library, a line on access, a three-part agenda and a card under a red band to save a seat.'),
        },
        'switch': 'Show the live area',
        'legends': {'poster': ['Live area: every word sits 0.5 in or more inside the trim.'],
                    'photograph': ['Live area: every word sits 0.5 in or more inside the trim.']},
        # Rule 01.21 and Rule 01.22: an Act piece's kicker is its label alone; the workshop is invented, so the label
        # follows it, and "Free" moves to the time line.
        'kicker': [_run('Act · How to take part', LABEL)],
        # Apply 3, B11 (FE12-02): the poster's first label says what the word means; one paragraph with the label
        'label_meaning': 'we invented this workshop to show how a poster works, so no event is on this date.',
        'wordmark_read_aloud': WORDMARK_READ,
        # Apply 3, B13 (DR-466): chapter 02's own W12 rewrite as the headline, on two lines (FE4-02)
        'headline': ['You get', '90 seconds.'],
        # FE12-08's standfirst, with the question line as its last sentence (FE8-16): four lines of nine columns
        # (1,146 pt; static Inter 400, 48 pt, greedy wrap)
        'standfirst': ('A free workshop for anyone speaking at a public hearing for the first time: what to say, how '
                       'long you get and where to sit. Bring a question about any rule you live with.'),
        'photograph': {
            'label': 'Placeholder',
            'lines': [
                'Photograph to commission',
                'A resident testifying at a microphone in a state house hearing room, seen from the side at eye level, '
                'with the committee’s dais in frame.',
                # AX-12 (chat 15c): Rule 16.8's words name the ratio and the treatment, and no file size. Apply 3
                # (the design director's Spec 9b; the main session's ruling of 21:58 UTC): the frame as built is 1,536
                # by 408 pt, 64:17, which the line gave as 15:4; since the design director's L13 (December 16, typed by the main
                # session) it is 1,536 by 384 pt, 4:1; Dustin is asked by name at the next stop
                '4:1, cropped from a 3:2 original · Black and white · Shot list, row 4',
                # Apply 3 (the creative director's condition on the 15:4 frame): written for a shallow band, which
                # has thirds across it and none down it; the same 93 characters, so the frame's lines hold
                'Focal point: the witness and the microphone on the left third, the dais across the other two.',
                'Light: available light, as the room has it.',
                'Caption to write from the record: who, what, where and when, then the credit.',
            ],
        },
        'date': [_run('Thursday, November 5', LABEL)],
        'time': '6:30 to 8\u00a0p.m. · Free',
        'place': [_run('Wrenfield Public Library', LABEL)],
        'room': 'Meeting Room',
        # Apply 3, B13 (FE3-18; the accessibility lead's R9; the research lead's F3, row 3.2): the access line, read
        # straight after the date, time and place, with its one-word label
        'access': [_run('The room is step-free. To ask for an interpreter or captions, write to us by Thursday, '
                        'October\u00a029, at oathandaction.org/workshop.', LABEL)],
        # Apply 3, B13 (FE8-16): "Bring a question" closes the deck now, and no form reads the old `bring` key, which
        # left this module once Engineer P had typed the design director's Specs 9 and 9b.
        'agenda': [
            {'time': '6:30\u00a0p.m.', 'head': 'How a hearing works',
             'text': 'How a committee schedules a hearing, and who may speak.'},
            {'time': '7\u00a0p.m.', 'head': 'Your 90 seconds',
             # NB-3: coaching that serves a witness for the rule as well as one against it. Four lines in the 496 pt
             # column, as the old words set (Engineer P, 04:31 UTC); the last line 28 characters (static Inter 400,
             # 30 pt, greedy wrap: "You get 90 seconds. Name the / rule and say how it affects you, / then ask
             # the committee for what / you want. Practice in pairs.").
             # Apply 3, B13 (FE4-02): the headline says the first sentence now, so the agenda does not repeat it
             'text': ('Name the rule and say how it affects you, then ask the committee for what you want. Practice '
                      'in pairs.')},
            {'time': '7:40\u00a0p.m.', 'head': 'In the room',
             'text': 'Where witnesses sit and sign in, and how the committee hears each witness.'},
        ],
        'ask': [_run('Save a seat at oathandaction.org/workshop.', LABEL)],
        'icon_read_aloud': 'Testify',
        'pillars': list(PILLARS),
        # BR-S1: the mark between the pillars, set aria-hidden as the middle dot was (Master Brief section 3).
        'pillar_separator': '→',
        'masthead_read_aloud': WORDMARK_READ,
        'lockmark_read_aloud': LOCKMARK_READ,
    },
    # ============================================================================== P07, the table tent
    'P07': {
        'name': 'Table tent',
        'alts': {
            # ED15c-2 (chat 15d): each face's kicker named on its own face, so Sign in here and Testifying for the first
            # time? each read where they print.
            'flat': ('The tent’s flat sheet, 11 by 17 in: face A upside down above the dashed score at 8.5 in, its '
                     'kicker Sign in here over Write your name beside the hearing you will speak at., and face B upright '
                     'below it, its kicker Testifying for the first time? over Sign in here before the workshop starts., '
                     'each with the Illustrative workshop’s place and our wordmark.'),
            'standing': ('The tent’s two faces standing upright side by side. Face A, for people arriving, has the kicker '
                         'Sign in here over Write your name beside the hearing you will speak at. Face B, toward the '
                         'room, has the kicker Testifying for the first time? over Sign in here before the workshop '
                         'starts. Each names the Illustrative workshop at Wrenfield Public Library.'),
        },
        'switch': 'Show the two faces',
        'legends': {'flat': ['Face A, turned upside down above the score.', 'Face B, upright; the score at 8.5 in.'],
                    'standing': ['Face A, toward arrivals.', 'Face B, toward the room.']},
        'face_a': {
            'kicker': 'Sign in here',
            # CE-15: a newcomer learns the list is kept by hearing. Measured on static Inter Tight 800 at 90 pt and
            # Inter 700 at 36 pt: 664 and 679 pt of the face's 720.
            'message': ['Write your name', 'beside the hearing you will speak at.'],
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

# The slides as one deck (A47): its document title, for the slide PDF and the .pptx's properties, and its switch.
DECK = {
    'title': 'Who votes in the primary that decides the seat?',
    'switch': 'Show the slide grid',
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
# For the data lead's specs (DV15-4), keyed by spec id; the anatomy is the explainer's own, above.
CHARTS = {
    'S106': {
        'piece': 'P01',
        'reader_question': 'How many states hold each kind of primary, and where does Massachusetts fall?',
        'table_caption': 'States by primary type, December 1, 2026',
    },
    'S107': {
        'piece': 'P01',
        'reader_question': 'Where is H.99011 on its way to becoming law?',
        'title': 'On December 1, 2026, H.99011 was at step 2 of 6, its hearing.',
        'measure_line': 'The six steps from filing to the governor, with the date each step was done, as of December 1, 2026',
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
# The chapter's own words and its rules, R['25.1'] to R['25.9'], on DD15a-6.2's plan. The design director's rule list
# sets the final numbers and plates; captions and alts change with the plates.
W = {
    'title': 'Print and presentation',
    'instruction': 'Print each piece in the brand’s CMYK values on the shared scale, and set slides on their own grid.',
    'intro': [
        'This chapter sets the pieces we print and present beside a report: a one-page explainer printed on both '
        'sides, a letterhead, five slide layouts, a poster for a workshop and a table tent. Each printed piece takes '
        'the report’s 10 pt floor and prints in four-color process through the GRACoL 2013 uncoated profile, with '
        '0.125 in of bleed wherever its ground reaches an edge. The Letter pieces share the report’s print scale, the '
        'poster and the tent take sign sizes, and the slides take a grid of their own.',
        'These pieces set real records beside invented examples. A real count, such as our count of primary types '
        'from the Election Assistance Commission’s table, carries its full source, and each invented bill, date, place and web '
        'address carries the Illustrative label beside it. Every color value here is the profile’s prediction, to be '
        'proofed on press before a run.',
    ],
    # CD-S10: the design director draws five views on one stage at one physical scale, each named with its size
    # under it (one line each, as short as the explainer's 58 px at 390 px allows).
    # CD15c-M1 and CD15c-M2 (chat 15c): the design director's opener keeps one scale at every width (07:33 UTC): 0.153
    # at 1,440 px, 0.116 at 1,024, 0.125 at 390 and 0.112 at 360, rows rewrapping under 35.5em. The caption names the
    # scale at 1,440 and 390 px, where it holds.
    'opener_caption': ('The pieces that travel with a report, drawn at one scale: the explainer’s front, the letterhead, '
                       'the cover slide, the poster and the table tent standing, each named with its size. The scale is '
                       'about a seventh of true size on a 1,440 px screen and about an eighth on a 390 px phone.'),
    'opener_alt': ('Five printed and presented pieces drawn at one scale, each named with its size: the '
                   'explainer’s front and the letterhead on Letter sheets, the cover slide at 13.333 by 7.5 in, the '
                   'poster at 24 by 36 in and the table tent standing, each face 11 by 8.5 in.'),
    'opener_pieces': {'A45': 'Explainer, 8.5 by 11 in', 'A46': 'Letterhead, 8.5 by 11 in',
                      'A47': 'Slide, 13.333 by 7.5 in', 'A48': 'Poster, 24 by 36 in',
                      'A49': 'Table tent, 11 by 8.5 in a face'},
    # CD15d-S1 (chat 16, DR-436): Rule 25.7's two pieces, each named under its frame in the opener's form, the printed
    # poster first, then the photograph form a commissioned picture fills (DR-424). The names are the rule's own terms,
    # as its specification rows and distance table use them. `switch` reads after "Show the live area: " (AL13b-7).
    'poster_forms': {'poster': {'name': 'Printed poster, 24 by 36 in', 'switch': 'the printed poster'},
                     'photograph': {'name': 'Photograph form, 24 by 36 in', 'switch': 'the photograph form'}},
    'groups': [
        ('25.1', 'Print', 'The shared scale and the brand’s colors in CMYK.'),
        ('25.3', 'The pieces', 'The explainer, the letterhead, the slides, the poster and the tent.'),
        ('25.9', 'The files', 'What goes to press and what goes to a screen, each checked before it leaves.'),
    ],
    'related_chapters': [
        ('01', 'Content labels for each kicker (Rule 01.21), and the Act piece’s one step (Rule 01.22).'),
        ('02', 'Plain words, the locked lines and the Illustrative label.'),
        ('03', 'The lockups each piece signs with, and their print minimums.'),
        ('05', 'The palette whose print values Rule 25.2 sets.'),
        ('06', 'Type in points, and the 10 pt floor.'),
        ('08', 'The lockmark’s footer and sign-off places.'),
        ('11', 'The bill tracker the explainer carries (Rule 11.1).'),
        ('13', 'Source lines and the Illustrative label beside an invented item.'),
        ('14', 'The charts the explainer and the data slide draw.'),
        # DR-424 (chat 15d): the printed poster carries no placeholder; the photograph form keeps it.
        ('16', 'Why the poster prints with no photograph until one is commissioned, and the shot its photograph form '
               'names.'),
        ('19', 'The tagged reading file and the slides’ titles.'),
        ('24', 'The report these pieces travel with, and its page grid.'),
    ],
    'sources': [
        'Source: U.S. Government Publishing Office, GPO Publishing Guidelines, for bleed and for image resolution, read '
        'December 1, 2026. Behind Rules 25.1 and 25.9.',
        'Source: U.S. Army Engineer Research and Development Center, ERDC/ITL SR-23-1 (2023), for the Letter and 11 by '
        '17 in sizes, and the National Park Service, its Historic American Buildings Survey guidelines for measured '
        'drawings, for the 24 by 36 in size, read December 1, 2026. Behind Rules 25.1, 25.7 and 25.8.',
        'Source: International Color Consortium, profile registry, GRACoL2013UNC_CRPC3 (CGATS21-2-CRPC3), read December '
        '1, 2026. Behind Rule 25.2.',
        'Source: Microsoft Support, its pages on slide size, saving a slide as a picture, embedding fonts and making '
        'presentations accessible; Ecma International, ECMA-376, the .pptx format; read December 1, 2026. Behind Rules '
        '25.5, 25.6 and 25.9.',
        'Source: U.S. Department of Justice, 2010 ADA Standards for Accessible Design, and the U.S. Access Board, '
        'chapters 2 and 7 of its guide to the standards, read December 1, 2026; a benchmark for a poster, which the '
        'standards exempt as a temporary sign. Behind Rules 25.7 and 25.8.',
        'Source: 4over4, a commercial printer, its page on setting up a table tent for printing, read December 1, 2026; '
        'a printer’s practice where no official page sets the figure. Behind Rule 25.8.',
        'Source: Library of Congress, Sustainability of Digital Formats, its pages on PDF/X-4 and PDF/UA, read December '
        '1, 2026. Behind Rule 25.9.',
    ],
}

R = {}

# ---- Group 1, print
R['25.1'] = {
    'title': ('Set every Letter piece on the shared print scale, and every printed piece at 10 pt or more, with '
              '0.125 in of bleed.'),
    'rule': ['A Letter piece takes the report’s print scale and its 16.5 pt baseline. A single sheet has no spine, so '
             'its margins are 54 pt on both sides, with twelve columns of 31 pt and 12 pt gutters between them. Every '
             'ground that reaches an edge runs 0.125 in past it, every word sits 0.5 in or more inside the trim, and '
             'no text prints under 10 pt. A poster and a tent take sign sizes of their own (Rules 25.7 and 25.8).',
             # DR-416 (Dustin, December 5, by name): Rule 05.1 on a single sheet, as Rule 24.4 reads a brief's text pages.
             'We measure each printed piece as Rule 24.4 reads a brief’s text pages and report its Newsprint share as '
             'it stands; a piece holds one dark panel at most and keeps Pillar Red within 5 percent, and we add no ink '
             'only to meet a figure.'],
    'why': ('A handout is read at arm’s length, often photocopied, so its smallest words need the same floor as the '
            'report’s. One scale for every Letter piece keeps a handout and a brief from looking like two '
            'organizations.'),
    'basis': ('Rule 06.2; Rule 05.1, as our founder and editor read it for printed pieces on December 5, 2026; the '
              'Government Publishing Office’s page on bleed, read December 1, 2026'),
    'specs': [('Margins', '54 pt on both sides of a single sheet'),
              ('Columns', 'Twelve of 31 pt with 12 pt gutters, x 54 to 558'),
              ('Baseline', '16.5 pt'),
              ('Floor', '10 pt'),
              ('Bleed', '0.125 in, 9 pt, on every edge the ground reaches'),
              ('Words', 'Every word 0.5 in or more inside the trim'),
              ('Color', 'Newsprint measured and reported as it stands; one dark panel at most; Pillar Red within 5 '
                        'percent; no ink added only to meet a figure')],
    'builders': ['Print a proof on an office printer: nothing inside the live area should clip.'],
    # CD15c-M1 (chat 15c): each caption's scale as the plate draws it at 1,440 px (the design director, 07:16 UTC).
    'correct_caption': ('The single-sheet grid on Letter, with the scale’s styles beside it, both at about half of true '
                        'size on a 1,440 px screen.'),
    'correct_alt': ('A Letter sheet with twelve columns and baseline lines drawn over it, beside a column of type '
                    'samples from 10 pt up.'),
    'failure_caption': ('<strong>Fails Rule 25.1.</strong> A handout sets its notes at 8 pt to fit one side, under the '
                        '10 pt floor.'),
    'failure_alt': 'A handout with a block of small type along its foot, set under the floor.',
}
R['25.2'] = {
    'title': 'Print the brand in its CMYK values through GRACoL 2013 uncoated, to be proofed.',
    'rule': ['Every printed piece runs in four-color process on white uncoated stock. Each brand color and chart token '
             'converts from its own screen value through the GRACoL 2013 uncoated profile by relative colorimetric '
             'intent with black point compensation, a conversion that keeps each color the press can reach, measured '
             'against the paper’s white, moves any other to the nearest one it can print and sets our darkest black '
             # DR-423 (board 3, A2, by name, chat 15d): the seven values approved as the values a printer proofs, still
             # to be proofed; Newsprint as a light ink on white uncoated stock; no Pantone ink until a proof needs one.
             # No figure changes.
             'at the darkest the paper holds. Our founder and editor approved the seven brand colors’ print values on '
             'December 9, 2026, as the values a printer proofs, and each stays marked to be proofed until a press proof '
             'measures it. Newsprint prints as a light ink on white uncoated stock, and we use no Pantone ink until a '
             'printed proof shows one is needed. Text in print takes the primary ink, so '
             'captions, notes and source lines print in Charcoal on Newsprint and in Newsprint on Charcoal.'],
    'why': ('A screen color sent to press unconverted prints dull or wrong. The secondary text inks fall under 4.5 to '
            '1 once printed on uncoated paper, so print sets hierarchy by size and weight.'),
    'basis': ('The International Color Consortium’s registry, read December 1, 2026; our founder and editor’s answers '
              'of December 1, 2026, on print values marked to be proofed, and of December 9, 2026, approving the seven '
              'brand colors’ values as the values a printer proofs; our accessibility lead’s ruling of December 1, '
              '2026, on contrast in print'),
    'specs': [('Profile', 'GRACoL2013UNC_CRPC3, GRACoL 2013 uncoated'),
              ('Intent', 'Relative colorimetric, with black point compensation'),
              ('Values', 'The seven brand colors and every chart token, by script, each to be proofed; the seven '
                         'approved as the values a printer proofs'),
              ('Spot colors', 'No Pantone ink until a printed proof shows one is needed'),
              ('Text in print', 'The primary ink only'),
              ('Total ink', '280 percent at most')],
    'builders': ['Take a value from the table, never from a color picker on a screen.'],
    'correct_caption': ('The seven brand colors with their screen values and their approved CMYK values, each to be '
                        'proofed.'),
    'correct_alt': 'Seven color swatches, each labeled with its name, its screen value and its four print values.',
    'failure_caption': ('<strong>Fails Rule 25.2.</strong> Stone at 40 percent stands in for a light tint of it, and '
                        'prints as a gray screen of dots.'),
    'failure_alt': 'A swatch of a tint beside a swatch of its parent color printed as a screen of dots.',
    # The swatch table's words: each color's name by its palette key, and the heads of its four columns (the swatch,
    # the name, the screen value, the print value).
    'names': {'newsprint': 'Newsprint', 'charcoal': 'Charcoal', 'pillarRed': 'Pillar Red', 'prussian': 'Prussian',
              'stone': 'Stone', 'verdigris': 'Verdigris', 'white': 'White'},
    'table_head': ['Swatch', 'Color', 'Screen, R G B', 'Print, C M Y K, to be proofed'],
}

# ---- Group 2, the pieces
R['25.3'] = {
    'title': 'Explain one rule on one sheet: the rule and the step on the front, the evidence on the back.',
    'rule': ['A one-page explainer prints on both sides of one Letter sheet. The front gives the rule now, whom it '
             'affects and the bill that would change it, then the step in the one ask card, with its date; a line '
             'sends the reader to the back. The back carries the whole chart: its evidence label, title, measure line, '
             'reading guide, bars with their values on them or in a table beside them, notes and source line. An invented bill takes a number from Rule 11.1’s '
             'range and its label, and the piece explains the rule and takes no side on the bill.'],
    'why': ('A reader who keeps only the front still has the rule, the bill and the step. Anyone who doubts a count '
            'can turn the sheet and find its source.'),
    'basis': ('Rules 01.22, 11.1, 13.6 and 13.8; our founder and editor’s answer of December 1, 2026, on the '
              'explainer’s subject and its invented bill'),
    # Apply 3, B28 (FE8-15, FE8-11) and B11: the tracker on the grid, the back's notes in two columns, the first label
    'specs': [('Front', 'Three numbered blocks, the tracker, the ask card and the footer'),
              ('Tracker', 'Six steps on a pitch of 86 pt, two grid columns, so steps 1, 3 and 5 start on the three '
                          'blocks’ left edges'),
              ('Back', 'The chart in its anatomy, its values printed on the bars or in a table beside them'),
              ('Notes on the back', 'Two columns of six grid columns each, 246 pt, about 50 characters a line'),
              ('Red', 'One, on the front’s ask band; the chart takes none'),
              ('Labels', 'One at the head of a block or card whose every item is invented; elsewhere one beside each '
                         'invented item, such as the bill, the check date and the web address. The first label on '
                         'the sheet says what the word means (Rule 13.8)')],
    'builders': ['Write the chart’s title from its bars, and check that the title and the bars agree.'],
    'correct_caption': ('The explainer’s two faces, the front and the back, at a little over two-fifths of true size '
                        'on a 1,440 px screen.'),
    'correct_alt': ('Two Letter pages side by side: the front with three numbered blocks, a bill tracker and a card '
                    'under a red band; the back with a bar chart of states by primary type and its notes.'),
    'failure_caption': ('<strong>Fails Rule 25.3.</strong> The chart’s title says closed primaries are the largest '
                        'group, and its own bars show open primaries the longest.'),
    'failure_alt': ('A bar chart titled Closed primaries are the largest group., while another bar is longer than '
                    'the one the title names.'),
    'fail_title': 'Closed primaries are the largest group.',
}
R['25.4'] = {
    'title': 'Write on the letterhead with the office app’s margins, and print no address until it is settled.',
    'rule': ['The letterhead prints on bare white stock with no bleed, so an office printer and a pen work on it. The '
             'wordmark heads it, the web address with its label sits at the right, and the footer carries the '
             'lockmark, the tagline and our editorial commitment, word for word. A letter typed in an office app '
             'takes its margins from the sheet’s text area. No street address or email address prints until our '
             'founder and editor settles the contact.'],
    'why': 'A letter is often the first thing an office reads from us, and it has to print on any office’s machine.',
    'basis': ('Rule 08.2; our founder and editor’s answers of November 6, 2026, on the colophon’s contact, and of '
              'November 21, 2026, on the web address'),
    'specs': [('Stock', 'White uncoated, no flood and no bleed'),
              ('Margins in the app', 'Top 1.5 in, left and right 0.75 in, bottom 1.1 in'),
              ('Footer', 'The lockmark and the tagline at the left, the editorial commitment at the right'),
              ('Contact', 'The editor, with the web address labeled Illustrative'),
              # Apply 3, B28 (FE8-17). The research lead found no published standard that places the address on the
              # sheet, so the row cites the Postal Service's clearance and prints no sheet measure
              ('Inside address', 'Under the date at the left margin, four lines at most. For a window envelope, '
                                 'match the envelope maker’s window and keep 1/8 in clear of each window edge however '
                                 'the sheet shifts, as the Postal Service’s Publication 25 asks'),
              ('Second sheet', 'White stock with the lockmark and the page number in the footer and no wordmark; top '
                               'margin 1 in, the other margins as the first sheet')],
    'builders': ['Set the office app’s margins from the table before typing the first line.'],
    # Apply 3, B28 (FE8-17): the plate shows the two sheets, each 720.7 px wide of its 816 at 1,440 px, stacked at
    # full width (the design director's L7; Engineer P's measure, 00:14 UTC December 16; typed by the main session)
    'correct_caption': ('The letterhead with a letter set in its text area, and the second sheet of a longer letter, '
                        'which carries no wordmark and numbers its page in the footer, each at a little under '
                        'nine-tenths of true size on a 1,440 px screen.'),
    'correct_alt': ('Two Letter pages. The first has the wordmark at its head, a dated letter with the chair’s address '
                    'under the date, and a footer with the tagline and the editorial commitment. The second has no '
                    'wordmark: a letter’s last paragraph, its close and signature, and a footer with the lockmark and '
                    'Page 2.'),
    'failure_caption': ('<strong>Fails Rule 25.4.</strong> The letterhead prints a street address and an email address '
                        'the colophon has not settled.'),
    'failure_alt': ('A letterhead whose head prints, under the wordmark, Oath & Action, the street address 14 Elm '
                    'Street, Wrenfield, Massachusetts, Illustrative, and the email address hello@oathandaction.org.'),
    # The failure's unsettled lines: an invented street in our invented town (D2-300), and the email V5 printed.
    'fail_lines': ['Oath & Action', '14 Elm Street, Wrenfield, Massachusetts', 'hello@oathandaction.org'],
}
R['25.5'] = {
    'title': 'Set slides at 1920 by 1080 on the slide grid, with Prussian for covers alone.',
    # Apply 3, B28 (FE8-12): the first sentence names the five layouts, and the scale gains its figure size
    'rule': ['A deck draws from five layouts: a cover, a section opener, a content slide, a data slide and the ask, '
             'which closes the deck on one step with its date. '
             'A slide is 1920 by 1080 px, and the .pptx file sets it at 13.333 by 7.5 in. Its margins are 120 px at the sides and 96 px '
             'at the top and foot, twelve columns of 118 px with 24 px gutters run across it, and its words sit on a '
             '24 px baseline. Titles set at 72 px or more, body text at 48, chart words at 36 and the footer at 28, and '
             'a section’s numeral and the ask’s day set as figures at 288 px. A '
             'cover slide may take Prussian, with every word and mark in White and no red; every other slide is '
             'Newsprint. Each slide has its own title, and the speaker notes, the text under each slide that the '
             'presenter reads and a screen reader reaches, carry what the slide has no room for.'],
    'why': ('A slide is read from across a room, then often sent on as a file. Titles that each say what a slide holds '
            'let a screen reader list the deck.'),
    'basis': ('Rule 05.3; Microsoft’s pages on slide size and accessible presentations, read December 1, 2026; our '
              'accessibility lead’s floors for slides, December 1, 2026'),
    'specs': [('Layouts', 'Five: the cover, the section opener, the content slide, the data slide and the ask, which '
                          'comes last'),
              ('Size', '1920 by 1080 px; 13.333 by 7.5 in'),
              ('Grid', 'Margins 120 px and 96 px; twelve columns of 118 px with 24 px gutters; a 24 px baseline'),
              ('Floors', 'Titles 72 px, body 48, chart words 36, footer 28'),
              ('Figures', '288 px, twelve baseline units: a section’s numeral and the ask’s day'),
              ('Section opener', 'The section’s numeral and its question, on Newsprint'),
              ('The ask', 'The one ask card with its wordless red band, the day set large and one step, which is the '
                          'slide’s title; on Newsprint'),
              ('Prussian', 'Covers only, every mark White, no red'),
              ('File', 'A .pptx with live text, titles in their placeholders and speaker notes, naming its fonts, '
                       'which embed when the file is saved from PowerPoint; PNGs and a tagged PDF from the same file')],
    'builders': ['Save the .pptx from PowerPoint with its fonts embedded, then open it in a second app before sending '
                 'it and check that its fonts and titles hold.'],
    # Apply 3, B28: the plate draws four of the five layouts, in the deck's order; Rule 25.6's plate holds the data
    # slide. Each slide draws 351.3 px wide of its 1,920 at 1,440 px, two to a row (L8; Engineer P's measure, 00:14 UTC
    # December 16; typed by the main session)
    'correct_caption': ('The cover slide on Prussian, then the section opener, the content slide and the ask on '
                        'Newsprint, each at a little under a fifth of its 1,920 px width on a 1,440 px screen.'),
    'correct_alt': ('Four slides: a dark blue cover with a white title and the wordmark; a light section opener with '
                    'the numeral 02 over a question; a light slide with a two-line title, a short paragraph and a '
                    'source line; and a light slide with a card under a red band, the day 14 set large beside its '
                    'date, and one step.'),
    'failure_caption': '<strong>Fails Rule 25.5.</strong> A red button sits on a Prussian cover slide.',
    'failure_alt': 'A dark blue slide with a red button in its lower right corner.',
}
R['25.6'] = {
    'title': 'Put a real chart on a data slide, its short source on the slide and its whole source in the notes.',
    'rule': ['A data slide draws an approved chart from the chart kit at its width on the slide divided by 2.8, so '
             'its smallest labels print at 36 px or more, with its evidence label and grade line. Its title states the finding in a line or two, and its '
             'section names what the chart measures. On the slide, the measure line takes one line and names what the '
             'chart counts, its period, its place and where its scale starts. A short source line names the publisher '
             'and the survey. The speaker notes and the reading file’s text open on the chart’s scope, then carry its '
             'own title, its whole measure line, its notes and its whole source line. An election chart never pairs a '
             'red line with a blue one.'],
    'why': ('People in the room read the title and the bars, and anyone who opens the file later needs the whole '
            'source, so the speaker notes carry it.'),
    'basis': ('Rules 13.6, 14.7 and 23.13; our founder and editor’s answers of November 6, 2026, on party colors, '
              'and of December 4, 2026, on a chart’s whole source line; our data lead’s ruling of December 1, 2026, on '
              'the chart a data slide draws'),
    'specs': [('Chart', 'An approved spec, drawn by the kit at its width on the slide divided by 2.8: the age-gap '
                        'chart spans 1,680 px of slide and draws at 600 kit px'),
              ('Title', 'A line or two, stating the finding'),
              ('Section', 'Named for what the chart measures'),
              ('On the slide', 'The measure line in one line, 90 characters or fewer; the publisher and the survey, '
                               'in 60 characters or fewer'),
              ('In the notes', 'The chart’s scope first, then its own title, its whole measure line, its notes and its '
                               'whole source line')],
    'builders': ['Paste the whole source line into the speaker notes before you shorten the slide’s.'],
    'correct_caption': ('The data slide with our chart of the gap in reported voting by age, at about three-eighths of '
                        'its 1,920 px width on a 1,440 px screen.'),
    'correct_alt': ('A light slide with the one-line title The age gap in reported voting grew., a dumbbell chart of '
                    'four age groups and a short source line.'),
    'failure_caption': ('<strong>Fails Rule 25.6.</strong> An election chart draws one party’s line in red and the '
                        'other’s in blue.'),
    'failure_alt': 'A line chart with a red line named Party A and a blue line named Party B.',
    # Stand-in party names, so the failure drawing makes no claim about a real party's figures.
    'fail_labels': ['Party A', 'Party B'],
}
R['25.7'] = {
    'title': 'Size a poster’s lines for the distance they are read from.',
    # DR-424 (board 3, A3, chat 15d): the poster prints with no photograph until one is commissioned, its headline at the
    # sign scale's 288 pt (2.91 in capitals, about 24 ft by 703.5.5's table); the guide keeps the photograph form, whose
    # labeled frame was 1,536 by 576 pt (8:3, AX-12) until Apply 3 and is 1,536 by 384 pt, 4:1, since (Spec 9b, then L13), with the headline at 192 pt (about 16 ft). DD15a-4.4's no-photograph
    # column (chat 15c, A3 sketch) keeps the masthead, the kicker and every line from the date down where the photograph
    # form sets them.
    'rule': ['A poster is 24 by 36 in, with 96 pt margins and a 48 pt baseline, and it prints with no photograph until '
             'one is commissioned. Each line takes a size from the sign scale by the distance it is read from: the '
             'headline, at 272 pt, from about 23 ft, the date from about 9 ft, the time and place from about 6 ft, and '
             'the agenda close up. The date, time and place set in Inter 700, tracked at +0.03 em, so '
             'their letters meet the ADA standards’ spacing as a benchmark; nothing on the poster prints under 30 pt.',
             'The guide keeps the poster’s photograph form for a producer with a commissioned picture. A labeled frame '
             'of 1,536 by 384 pt, 4:1, holds the picture’s place across the twelve columns, below the line under the '
             'headline, and the headline sets at 192 pt, read from about 16 ft. The masthead, the kicker and every '
             'line from the date down keep their places in both forms.'],
    'why': ('A poster is read from across a room by someone deciding whether to stop, so its headline reaches farthest '
            'and the date and place they act on read next. A placeholder’s words are notes for a photographer, and a '
            'passerby has no use for them. Until a picture is commissioned, the printed poster leaves the frame out, '
            'and the guide keeps it to show a producer where the picture goes.'),
    'basis': ('The 2010 ADA Standards for Accessible Design, sections 703.5.5 and 703.5.8, as a benchmark, read '
              'December 1, 2026; Rules 06.1, 06.4 and 16.8; our founder and editor’s answer of December 9, 2026, on '
              'the poster with no photograph'),
    'specs': [('Size', '24 by 36 in, 1728 by 2592 pt, with 9 pt of bleed'),
              ('Grid', 'Margins 96 pt; twelve columns of 106 pt with 24 pt gutters; a 48 pt baseline'),
              # Apply 3, B13 (DR-466): 272 pt, the size at which the second line clears the right margin
              ('Headline', 'Inter Tight 800: 272 pt on the printed poster, read from about 23 ft; 192 pt in the '
                           'photograph form, from about 16 ft'),
              ('Photograph', 'None on the printed poster until one is commissioned; in the photograph form, a labeled '
                             'frame of 1,536 by 384 pt, 4:1, across the twelve columns'),
              # CD15c-M1 (chat 15c): AX-12's step-under labels, so a producer who follows the row keeps them.
              ('Date, time and place', 'Inter 700 at +0.03 em: the date 96 pt, read from about 9 ft; the time and '
                                       'place 64 pt, from about 6 ft. Each Illustrative label sets one step under '
                                       'its item on the sign scale, 64 pt on the 96 pt date, 48 pt on the 64 pt venue '
                                       'and 30 pt on the 48 pt kicker and web address, after its item on the same line. Where it '
                                       'does not fit, it moves to the next baseline with the item’s last words, so '
                                       'it never starts a line alone'),
              # Apply 3, B13 (FE3-18)
              ('Access line', 'Whether the room is step-free, and how to ask for an interpreter, with a date; 40 pt, '
                              'under the room'),
              ('Smallest', '30 pt'),
              ('Ask', 'The one ask card, its band wordless, inside the 96 pt margin')],
    'builders': ['Print a corner of the poster at full size and read it from across the room.'],
    # DR-424 and the main session's call (chat 15d): the plate draws the two forms at one scale, the printed form first,
    # then the distance table. ED15d-1 (the main session's measure on a built page, 01:19 UTC): each view draws at 0.152
    # of true size at 1,440 px, 0.117 at 1,024, 0.127 at 390 (one to a row under 35.5em) and 0.114 at 360. The caption
    # names the scale at 1,440 and 390 px, in the opener caption's words for its 0.153 and 0.125.
    'correct_caption': ('First the printed poster, with no photograph and its headline at 272 pt, then its photograph '
                        'form, whose labeled frame holds a commissioned picture’s place, both at one scale: about a '
                        'seventh of true size on a 1,440 px screen and about an eighth on a 390 px phone. Under them, '
                        'the distance table gives each line’s size and the distance it reads from.'),
    'correct_alt': ('Two tall posters at one scale. The printed poster comes first, with a two-line headline set large '
                    'at the top, then the date, time and place in large type, a line on access, a three-part agenda and a '
                    'card under a red band. Its photograph form follows, with a smaller headline over a labeled placeholder for a '
                    'photograph and the same date, agenda and card. A table of each line’s size and the distance it '
                    'reads from comes last.'),
    'failure_caption': ('<strong>Fails Rule 25.7.</strong> The date above sets in the display face at −0.03 em, and '
                        'its letters crowd under the benchmark’s spacing; under it, the same date in Inter 700 at +0.03 '
                        'em, as the rule sets it.'),
    'failure_alt': ('The poster’s date, Thursday, November 5, Illustrative, set twice: above in heavy display type '
                    'with its letters nearly touching, and under it in bold type with room between its letters.'),
    'fail_date': 'Thursday, November 5',
    # CR-M4: the sign scale's distance table under the poster. The build computes each cap height (size times
    # 0.7275, over 72) and its distance by the ADA standards' table 703.5.5, read as a benchmark.
    'scale_head': ['Style', 'Size and leading, pt', 'Cap height, in', 'Read from'],
    # DR-424 (chat 15d): the printed poster's headline was `sdisplayl`, 288 pt, until Apply 3 set it in `sdisplaym`, 272 pt (the engineer's key, relayed by the main
    # session); `sdisplay` stays the photograph form's 192 pt. The printed form's row comes first, as on the plate.
    # Apply 3, B13: the printed headline's style is `sdisplaym`, 272 pt on the 288 pt line (Engineer P, 21:40 UTC)
    'scale_rows': {'sdisplaym': 'Headline, printed poster', 'sdisplay': 'Headline, photograph form', 'sinfol': 'Date',
                   'sinfo': 'Time, place and room', 'sinfos': 'The step',
                   'skicker': 'Kicker', 'sread': 'Line under the headline', 'sheads': 'Agenda heads',
                   'stext': 'Agenda text', 'slabel': 'Small heads and pillars',
                   # Apply 3, B13 (FE3-18): the 40 pt reading style the access line sets in
                   'sbring': 'Access line'},
    # CD15c-M1 (chat 15c): one row for each Illustrative label size the poster sets, after the styles; the build reads
    # the sizes from the poster renderer and prints each one's cap height and distance. "Labels" above became "Small
    # heads and pillars", what that style sets (Placeholder, Bring a question and the pillars).
    'scale_labels': {'64': 'Illustrative label on the date', '48': 'Illustrative label on the venue',
                     '30': 'Illustrative label on the kicker, the access line and the web address'},
    'scale_close': 'Close, under the 6 ft benchmark',
    'scale_ft': 'About {ft} ft',
}
R['25.8'] = {
    'title': 'Fold a tent from one 11 by 17 in sheet, so both faces stand upright.',
    'rule': ['A table tent prints on one 11 by 17 in sheet, scored and folded at 8.5 in, with the score at its top. '
             'On the flat sheet face B, toward the room, reads upright and face A, toward arrivals, is set upside '
             'down, so both stand upright once folded. Every word keeps 1 in from the fold and 0.5 in from the other '
             'edges, and each face carries its kicker, its message, the venue and the wordmark, with the lockmark in '
             'its sign-off place.'],
    'why': 'A tent is read from both sides of a table. Set the flat sheet wrong and one face stands upside down.',
    'basis': 'A printer’s page on setting up table tents, read December 1, 2026; Rules 03.2 and 08.2',
    'specs': [('Sheet', '11 by 17 in, folded to two 11 by 8.5 in faces'),
              ('Fold', 'At 8.5 in, the top of both faces'),
              ('Margins', '1 in from the fold, 0.5 in at the sides and foot'),
              ('Message', 'Inter Tight 800, 90 pt, read from about 8 ft'),
              ('Venue', 'The invented place with its label')],
    'builders': ['Fold a proof and stand it on a table before printing the run.'],
    'correct_caption': 'The tent flat, face A upside down above the fold and face B upright below it, and standing.',
    'correct_alt': ('A tall sheet with two faces, the upper one upside down, and the same sheet folded into a tent '
                    'with both faces upright.'),
    'failure_caption': ('<strong>Fails Rule 25.8.</strong> Both faces print upright on the flat sheet, so one stands '
                        'upside down once folded.'),
    'failure_alt': 'A folded tent with one face upside down.',
}

# ---- Group 3, the files
R['25.9'] = {
    'title': 'Preflight every file, the press file and the reading file, before it goes to the printer or online.',
    'rule': ['Every printed piece goes to press as a PDF/X-4 file in CMYK with the GRACoL 2013 uncoated profile as its '
             'output intent, with its trim and bleed boxes, its fonts embedded and never as Type 3, and its images '
             'at 300 pixels per inch at printed size. Charcoal type and fine rules print from the black plate alone '
             'and overprint. The same piece goes to screen as a tagged PDF at trim, with its title, language, '
             'bookmarks and reading order. Check each against the list below and record the result.'],
    'why': 'Each line on the list is a reason a printer rejects a file or a screen reader can’t read one.',
    'basis': ('The Library of Congress pages on PDF/X-4 and PDF/UA, and the Government Publishing Office’s page on '
              'image resolution, read December 1, 2026; our accessibility lead’s ruling of December 1, 2026, on the '
              'two files'),
    'specs': [('Size and boxes', 'Trim and bleed boxes on every page'),
              ('Fonts', 'Every font embedded, TrueType or OpenType, never Type 3'),
              ('Images', '300 pixels per inch at printed size'),
              # Apply 3, B27 (FE8-06). No printer's page the research lead read states the 2 pt or the 12 pt line, so
              # each prints as our starting figure, and the printer's own specification governs
              ('Ink', 'Every ink by token with its CMYK value; total ink 280 percent at most; Charcoal type at K 100, '
                      'overprinting; no RGB in the press file. Every rule of 2 pt or less at K 100, a Stone hairline '
                      'at 0.5 pt; on a ground of more than one ink, reversed type under 12 pt in Inter 600 or heavier. '
                      'The 2 pt and 12 pt lines are our starting figures: ask the printer for its own specification '
                      'before the proof, and follow it where the two differ'),
              ('Reading file', 'Tagged, with its title, language, bookmarks and reading order')],
    'builders': ['Run the preflight script on both files and keep its output with the job.'],
    'correct_caption': 'The preflight table for each piece, with every line checked.',
    'correct_alt': 'A table listing each piece down its side and each preflight check across its top, every cell filled.',
    # One head a column of Engineer P's preflight summary (its `columns`), with the piece first.
    'table_head': ['Piece', 'Size and boxes', 'Fonts', 'Images', 'Ink', 'Reading file'],
    # Each cell's words, filled with the summary's figures by the generator, then "Passes." or "Fails."
    'cells': {
        'size': '{trim} in; pages: {pages}; bleed {bleed} in; {pdfx}.',
        'fonts': 'Fonts embedded: {count}; as Type 3: {type3}.',
        'images': 'Images placed: {count}.',
        'ink': 'Inks: {count}; highest total ink: {tac} percent.',
        'reading': 'Tagged; pages: {pages}; language {lang}; bookmarks: {bookmarks}.',
        'pass': 'Passes.',
        'fail': 'Fails.',
        'none': 'No press file',
    },
    'pieces': {'A44': 'Research brief 01', 'A45': 'One-page explainer', 'A46': 'Letterhead', 'A47': 'Slides',
               'A48': 'Event poster', 'A49': 'Table tent'},
    # The failure drawing's one failed row.
    'fail_row': 'Explainer, press file: Inter embedded as Type 3. Fails.',
    'failure_caption': ('<strong>Fails Rule 25.9.</strong> The press file embeds Inter as Type 3 glyphs, so a printer’s '
                        'preflight rejects it.'),
    'failure_alt': 'A preflight report with one row marked as failed: Explainer, press file: Inter embedded as Type 3. Fails.',
}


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
    out = piece_words(arg)
    if arg == 'all':
        out = {'pieces': out, 'charts': CHARTS, 'chapter': W, 'rules': R}
    print(json.dumps(out, ensure_ascii=False, indent=1))
