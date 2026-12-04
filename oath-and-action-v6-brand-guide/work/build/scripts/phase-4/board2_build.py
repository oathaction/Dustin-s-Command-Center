"""Phase 4 board 2: the review board Dustin answers after chats 14 and 14b (Gate 3 report, section 9; brief
work/handoffs/phase-4/20261204_Chat-14c-Brief.md, section 3).

It shows chapters 22 and 23 as built: every channel's applications at true size with their safe-area twins and export
sizes, the working email at 600 and 375 px with images on and off in both color schemes, each Must fix that touched a
correct plate or an export before and after, the creative director's rescore and the kit README's contents. It asks only
what Dustin must decide, in the three groups of DR-368 (chapters 22 and 23; settled work, by name; the low items with
their defaults), each with its register codes, its original beside the proposal at true size, the studio's
recommendation and its reason, and one reply that takes every recommendation.

Usage, from the project folder:
  python3 -I work/build/scripts/phase-4/board2_build.py
  python3 -I work/build/scripts/phase-4/board2_build.py --capture [--only a,b]
  python3 -I work/build/scripts/phase-4/board2_build.py --kit

The first form writes work/boards/phase-4/board-2/20261204_Phase-4-Board-2.html and its img/ folder (lossless WebP). It
reads the exports and their manifest in work/build/exports/phase-4/, the before tree's exports (git archive of commit
195d7506 in the chat's scratch), `check-dimensions.py`'s report (run here; it reads and writes nothing), the two strict
builds' reports, the creative director's scores, the kit README's headings, the chapters' words (each generator's
`--page-words all`, which prints and writes nothing), and the captures and sketches the other two forms made in the
board builder's scratch. It never runs a generator's build and never writes outside the board folder.

The second form captures pictures in a browser, only when the chat's browser gate prints "OK to open one". Every
proposal picture it makes is a studio sketch: the change is made in the browser's copy of the page, never in a file.

The third form runs the application kit in a scratch copy of the project folder (`cp -r work CLAUDE.md`), under the
build lock and only on the gate's words, for the sketches that must come from the kit (DR-367): A23's 21:4 wordmark,
A21's two chapter 16 proposals and L8's two places. The repository's kit is never written.

Words the editor writes for the board (W1 to W8, section 5.1 of the brief) are slots until they land in the editor's
notes; each slot prints a marked line saying what will fill it, and the text check fails while any slot is open unless
--draft is given.
"""
import argparse
import html
import json
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[4]
OUT = ROOT / 'work/boards/phase-4/board-2'
IMG = OUT / 'img'
PAGE = OUT / '20261204_Phase-4-Board-2.html'
EXP = ROOT / 'work/build/exports/phase-4'
MANIFEST = EXP / '20261121_Phase-4-Exports-Manifest.json'
SCRATCH = Path('/tmp/claude-0/s/555877857922/scratchpad/c14c')
BB = SCRATCH / 'board-builder'
GATE = SCRATCH / 'browsers.sh'
LOCK = SCRATCH / 'build.lock'
NOW = SCRATCH / 'main/guide.html'                   # the page of record, commit ca707dd7's tree (guide inputs c1f320f7)
NOW_REPORT = SCRATCH / 'main/guide-Build-Report.json'
BEFORE = SCRATCH / 'before/guide.html'              # chat 14's page of record, commit 195d7506, before the review
BEFORE_REPORT = SCRATCH / 'before/guide-Build-Report.json'
BEFORE_EXP = SCRATCH / 'before/tree/oath-and-action-v6-brand-guide/work/build/exports/phase-4'
CAPS = BB / 'caps'                                  # the browser's captures and sketches
PROJ = BB / 'proj'                                  # the scratch copy of the project folder the kit runs in
KIT_EXP = BB / 'kit-exports'                        # the scratch kit's exports (sketches)
KIT_SPECS = BB / 'kit-specs'
KIT_OUT = BB / 'kit-out'
P351 = ROOT / 'work/boards/phase-4/chat-14/dr-351-proposal'
DAY = '20261204'
LIMIT_BYTES = 60 * 1000 * 1000
LIMIT_FILES = 250
SKETCH = 'Studio sketch: no file in the guide or the kit has changed.'

e = html.escape


def n(v):
    return f'{v:,}'


WORDS = ['zero', 'one', 'two', 'three', 'four', 'five', 'six', 'seven', 'eight', 'nine']


def num(v):
    """H06: one to nine in words in prose."""
    return WORDS[v] if 0 <= v < 10 else n(v)


def listed(xs):
    xs = [str(x) for x in xs]
    return xs[0] if len(xs) == 1 else ', '.join(xs[:-1]) + ' and ' + xs[-1]


# ================================================================ the editor's words (slots until they land)
# Copied by hand from work/handoffs/phase-4/20261204_Chat-14c-Editor-Notes.md, "Words for the board", once the main
# session says they have landed. None prints a slot.
W = {
    # W1: A38's voice line at 0:50 to 0:58, spoken as one run, and its six cues (start, end, words) with the editor's counts
    'W1': ('The Bureau that ran this survey asks what you think of the questions on another, the American Community '
           'Survey. Send yours by email or at Regulations.gov.'),
    'W1_cues': [(50.0, 51.6, 'The Bureau that ran this survey', 31, 19.4), (51.6, 52.7, 'asks what you think', 19, 17.3),
                (52.7, 54.2, 'of the questions on another,', 28, 18.7), (54.2, 55.8, 'the American Community Survey.', 30, 18.8),
                (55.8, 57.0, 'Send yours by email', 19, 15.8), (57.0, 58.2, 'or at Regulations.gov.', 22, 18.3)],
    'W1_first': 'The Bureau that ran this survey',
    'W1_today': ('The Bureau runs another survey, / the American Community Survey, / and asks what you think / of its '
                 'questions. / Send yours by email / or at Regulations.gov.'),
    'W1_16_caption': 'Dustin asks the question over the title frame from 0:00 to 0:03, and the step comes at 0:50.',
    # W2: chapter 19's 1.4.2 sentence; the row's rule list becomes 16.13 and 17.3
    'W2': 'No page of ours plays sound by itself. The video’s voice and music wait until a reader presses Play (Rule 16.13).',
    # W3: the form, and the worked example from s-22-1's 1440 px header frame
    'W3': ('A measure note drawn inside a frame shown below true size leaves the frame and becomes a line of its own under '
           'it, after the frame’s numbered legend lines, in the legend’s type. It takes no numeral, since no box in the '
           'frame keys it. Its words are the note’s own, ending in a period: the part and its figures, then, after a colon, '
           'where the figures come from. A note that names no part gains the part’s name before the colon.'),
    'W3_example': ('The wordmark 24 px tall, the size we set, in a bar 76 px tall: Substack’s bar runs the wordmark size plus '
                   '52 px, measured on two live Classic publications, November 28, 2026.'),
    # W4: S17's title, which the editor reads as passing with no change
    'W4': 'The 118th Congress, which sat in 2023 and 2024, produced 274 public laws, the fewest of the ten Congresses charted.',
    # W5 (W5b, 16:28 UTC): S95's card line and post words, for an evidence reading in the apply pass before anything changes
    'W5': 'States count prisoners in different ways.',
    'W5_card': ('Every state’s rate: Bureau of Justice Statistics, Prisoners in 2023, Table 7. States count prisoners in '
                'different ways. Chart: Oath & Action'),
    'W5_post': ('The rates count prisoners serving sentences of more than one year under each state’s authority. '
                'Massachusetts’ rate includes a few sentences of one year or less, and people serving 1 to 2.5 years in local '
                'jails. In six states, Alaska, Connecticut, Delaware, Hawaii, Rhode Island and Vermont, prisons and jails form '
                'one system, so their rates include jail populations.'),
    # what was tried before W5b (the editor's W5 table): card line, lines at 36 px, the chart kit's check
    'W5_tried': [('Today: “Every state’s rate: Bureau of Justice Statistics, Prisoners in 2023, Table 7. Chart: Oath & Action”', '2', 'Passes'),
                 ('The evidence reader’s whole wording, “Sentences of more than one year; in six states the rate includes jail populations.”', '4',
                  'Fails: the axis numbers 0, 200, 400 and 600 overlap on the square crop, on both grounds; Rule 23.2 also allows three lines at most'),
                 ('The first half alone, “Sentences of more than one year.”', '3', 'Passes, but Massachusetts, the card’s low end at 96, carries the table’s footnote “d,f”: its rate includes a few sentences of one year or less'),
                 ('W5b, “States count prisoners in different ways.”', '3', 'Passes, on both crops and both grounds')],
    # W6: Rule 01.9's sentence, and its specifications row
    'W6': 'A step counts as an example, and when it falls in the same domain as the post or email it ends, the two count as one.',
    'W6_row': ('A step', 'An example; one example with the post or email it ends when the two share a domain'),
    # W7: Rule 05.1's sentence, and the words its specification "Newsprint in each view" gains
    'W7': ('The three limits bind the layouts we compose. Where a view places one of the chart kit’s approved drawings whole, '
           'such as a chart card, or sits inside a platform’s own layout, such as Substack’s plain ground beside a post, we '
           'measure its Newsprint share and report it as it stands.'),
    'W7_spec': '; an approved chart placed whole, or a platform’s own layout, measured and reported as it stands',
    # W8: the line under version B's upright frame, with the recommendation, and the second sentence for AL-73's other options
    'W8': ('This upright frame shows a shorter source line, and the voice names the source. The chart’s whole source line '
           'runs word for word in the video’s description, in its transcript and on the chart’s page.'),
    'W8_voice': 'The voice reads the chart’s whole source line, which adds about 25 seconds, so the caption file carries it too.',
    # The editor's words for the creative director's fixes (17:01 to 17:08 UTC, "## Words for the CD's fixes")
    'A34_alt': ('Finding · Documented: counts the states report to the Bureau of Justice Statistics. State imprisonment rates at '
                'the end of 2023 ran from 96 sentenced prisoners per 100,000 residents in Massachusetts to 652 in Mississippi. A dot '
                'for each of the 50 states on a scale of sentenced prisoners per 100,000 marked 0, 200, 400 and 600, highest at the '
                'left: Mississippi 652 and Massachusetts 96 are labeled, and a dashed line marks All states together: 318. Open dots '
                'mark states where prisons and jails form one system, so the rate includes jail populations. Each dot is a state, '
                'highest at the left. Every state’s rate: Bureau of Justice Statistics, Prisoners in 2023, Table 7. States count '
                'prisoners in different ways. Chart: Oath & Action.'),
    'A01_source': 'Source: Freedom of Information Act, 5 U.S.C. 552(a)(6), United States Code, 2024 edition. Times are the law’s limits.',
    'A01_alt': ('A Newsprint card headed Explainer, Public records. Headline: The records law and your answer. The figure 20: working '
                'days for a federal agency to decide on your records request under the Freedom of Information Act. Unusual '
                'circumstances can add up to 10 more. A dark band at the foot gives the source, the Freedom of Information Act, 5 '
                'U.S.C. 552(a)(6), United States Code, 2024 edition, and says the times are the law’s limits. Signed at the lower '
                'right with the Oath & Action mark.'),
    'A3_sentence': ('DR-350 described version B with the whole line in the captions file and the video’s description; the '
                    'recommended B puts it in the description, the transcript and the chart’s page, with none in the captions file, '
                    'and its short line on screen keeps four of H04’s six parts (the publisher, the table, the period and the '
                    'qualification), the kind of short source line approved Rule 14.141 gives a card.'),
    'B8_facts': ('Counted by their charts, as the evidence reader counted, three chapters hold fewer than four examples. Approved '
                 'chapter 16 holds one, S04, reported voting by age (D10, Taking part, trust and shared norms). Approved chapter 20 '
                 'holds three: S66, how a federal agency makes a rule (D05, Checks on power and equal justice), S86, governments by '
                 'type (D04, Congress, agencies and public services), and S10, the atlas’s claims by evidence grade, spans all ten '
                 'domains; the studio reads it as counting toward none, and your answer to B8 settles that reading too. Chapter 22 holds two charts, S28 (D10) and S29 (D01), and four examples in '
                 'four domains once a step counts with the post or email it ends, with S20 (D09) in its welcome emails. Under one in '
                 'four, a unit of one, two or three examples fails however its subjects are chosen.'),
    'B8_sentence': 'In a unit with fewer than four examples, take each from a different domain; from four examples on, the one-in-four limit holds.',
    'B8_row': ('Fewer than four examples', 'Each from a different domain'),
    'B8_state': ('In a unit with fewer than four examples, take each from a different domain, and in one with fewer than five, let '
                 'no state supply more than one; past those counts, the two limits hold as written.'),
    'B8_rec': ('Count a step as an example, and in a unit with fewer than four examples, take each from a different domain; from four '
               'examples on, the one-in-four limit holds. Rule 01.9 gains the editor’s two sentences (W6), and chapters 16, 20 and 22 '
               'pass as they stand, chapter 20 under that reading of S10, with no example added or swapped.'),
    'B8_why': ('A unit of one to three examples cannot meet one in four by arithmetic, and taking each from a different domain keeps '
               'what the rule is for, no run of examples from one subject.'),
    'B3_facts': ('Rule 12.3 sets L8, our monogram, 24 px in from a video frame’s edges. On the upright frames of A21 and A38 its ink '
                 'runs from y 24 to 57, inside the top 14 percent Meta’s ad guide asks to keep free of logos, where the apps draw '
                 'their own top icons (the craft reader’s knowledge, not measured); on the landscape frames its foot crosses the safe '
                 'area’s top edge by 3 px, at y 57 against 54. Drawn by the kit inside the shared safe area’s top right, from y 288, '
                 'L8 sits on S04’s “80%” in version A and in A21’s chart frame, stands 47 px past S04’s top row in version B like one '
                 'more label, and floats about 370 px above the question on the title frame. Moving S04 down to clear it pushes the '
                 'source line into the caption zone on all three chart frames, unless the chart draws smaller. With L8 off the upright '
                 'frames, a video file saved and posted elsewhere carries no mark of ours on its upright cut: our name shows only in '
                 'the chart frames’ source line, “margins of error computed by Oath & Action”, the end frame carries the tagline, the '
                 'host frame Dustin’s name plate, and the title frame nothing of ours but the question.'),
    'B3_rec': ('On upright frames, leave L8 off and let each app sign the video with our avatar, B on the Charcoal tile, and our '
               'handle (the apps’ own layout, not measured); on landscape frames, keep L8 24 px from the side and wholly above y 54. '
               'Rule 12.3’s video sentence would then read: “In a landscape video, set it 24 px in from the frame’s side and wholly '
               'above the graphics-safe area, from y 18 on a 1,920 by 1,080 px frame, and leave it off an upright video, which the '
               'app signs with our avatar and handle.”'),
    'B3_why': ('No place inside the shared safe area holds L8 on every upright frame without sitting on S04 or shrinking it, and '
               'each app already shows our avatar and handle beside an upright video; on landscape frames L8 moves up 6 px and keeps '
               'its corner.'),
    'B3_row': 'Landscape: 24 px in from the side, from y 18 at 1,920 by 1,080 px, wholly above the graphics-safe area; upright: none, the app’s avatar and handle sign it',
    'B3_ch16': ('Approved chapter 16 follows: Rule 16.10 says “L8, the monogram, signs a top corner (Rule 12.3)” and its “Signature” '
                'row “L8, the monogram, 24 px in from the frame’s top and side edges (Rule 12.3)”; both take “a landscape frame’s top '
                'corner”. A21’s upright frame and A38’s upright frames drop L8, and every alt that names “the L8 monogram at its top '
                'right” on an upright frame changes with them.'),
    'W8_note': ('The chart’s whole source line runs word for word in the video’s description, in its transcript, on the '
                'chart’s page and in a note inside the caption file, which players leave off the screen.'),
}
W_WHAT = {
    'W1': 'the editor’s voice line for A38 at 0:50 to 0:58, which tells a viewer why a video about voting ends on the American Community Survey step, with its caption counts',
    'W2': 'the editor’s sentence for chapter 19’s 1.4.2 row, saying the video’s sound plays only on request',
    'W3': 'the editor’s form for a measure note set as a legend line under its frame, with one worked example',
    'W4': 'S17’s title as the editor reads it against chapter 02 and the chart kit’s title rules',
    'W5': 'S95’s qualification as the editor reads it, with the card line and post words it joins',
    'W6': 'the editor’s sentence for Rule 01.9 on counting a step with the post or email it ends',
    'W7': 'the editor’s sentence for Rule 05.1 on an approved chart placed whole',
    'W8': 'the line under DR-350’s second tall frame, as the editor reads the register’s draft',
}
# The register's draft of W8 (row "A line under DR-350's second tall frame"), quoted until the editor's reading lands
W8_DRAFT = ('A second tall frame, with a shorter line on screen and the whole line in the caption file and the description, '
            'is drawn for our founder and editor to choose between the two.')
SLOTS_OPEN = []


def w(key):
    """An editor's word, or a slot saying what will fill it."""
    v = W.get(key)
    if v:
        return e(v)
    SLOTS_OPEN.append(key)
    return (f'<span class="wslot" data-slot="{key}"><span class="wslot-k">To come, {key}</span> '
            f'{e(W_WHAT.get(key, key))}.</span>')


# ================================================================ the decisions, in DR-368's three groups
# Each item: its register codes, the sources' facts in a sentence or three, the recommendation (checked against the
# brief's section 2: a change to settled work is marked byname and named in the reply), and the anchor of its pictures.

GROUPS = [
    ('A', 'Chapters 22 and 23', 'g-a'),
    ('B', 'Settled work: the approved chapters and the chart kit', 'g-b'),
    ('C', 'Low and information-only items', 'g-c'),
]

DECISIONS = [
    # ---------------------------------------------------------------- group A
    {
        'id': 'A1', 'grp': 'A', 'title': 'Chapters 22 and 23 as built',
        'codes': 'Gate 3 report, section 9; the creative director’s rescore (DR-191)',
        'what': ('Chapter 22, Newsletter and email, sets our Substack publication and the working email. Chapter 23, '
                 'Social and video, sets the avatar, the posts, carousels and story, the video frames with their captions '
                 'and transcript, the YouTube channel, TikTok’s photos and the LinkedIn pages and document. The creative '
                 'director scored 14 items on six criteria: three passed at the first pass, 11 after the fix pass, and all '
                 '14 after the short second pass, each at 4 or more on every criterion.'),
        'rec': 'Approve chapters 22 and 23 with the application kit’s files A22 to A43, so they join the settled list.',
        'why': ('Every item now meets the bar, and every file passes its size check; the board shows each one at true size '
                'with its safe areas, and each Must fix that changed a correct plate or a file, before and after.'),
        'see': 'x-a1',
    },
    {
        'id': 'A2', 'grp': 'A', 'byname': True, 'title': 'Every social card takes a plain headline, so B appears only in the avatar',
        'codes': 'CE1 by name, and B on no card; the rescore’s board item 2',
        'what': ('Approved Rule 02.27 lets a headline take ampersand B only as a hinge, a rule joined to what it produces '
                 'in a reader’s life. None of the seven charts on our cards is a rule, so the fix pass gave every card a '
                 'plain headline from its finding or its subject. B now appears on no social card, only in the avatar, and '
                 'the creative director’s brand score for Rules 23.1 to 23.3 fell from 5 to 4 for that reason alone.'),
        'rec': ('Keep the plain headlines. At Phase 5, one card in each series may take a Rule 02.27 hinge headline where '
                'the record holds a true pair.'),
        'why': ('A hinge with no rule to name would break approved Rule 02.27; the cards still read as ours by their band, '
                'kicker and sign-off.'),
        'see': 'x-a2',
    },
    {
        'id': 'A3', 'grp': 'A', 'title': 'S04 on a phone: version A or version B (DR-350)',
        'codes': 'DR-350; the register’s rows Version B’s captions file, ED14-3, DD14-NF3 and A line under DR-350’s second tall frame',
        'what': None,   # filled from the phones' measures (sec_a3_words)
        'rec': 'Version B, with the source spoken, and S04’s whole source line in the description, the transcript and the chart’s page.',
        'why': ('Version B draws S04’s words at 10.8 px where A draws 8.8, and its whole line sits in the description, the '
                'transcript and the chart’s page; the creative director recommends B.'),
        'see': 'x-a3',
    },
    {
        'id': 'A4', 'grp': 'A', 'title': 'S95’s story crop beside today’s story (DR-351)',
        'codes': 'DR-351; DL14-NF2; DR-351 and the story’s alt',
        'what': ('Today’s story (A36) gives S95’s figures in words, without the chart. The proposal places the chart kit’s '
                 'S95 card in the story, cropped to 1,072 by 1,107 px. Instagram takes no alt text on a story, so every word '
                 'on either version must also sit in S95’s post words and alt.'),
        'rec': 'Keep A36.',
        'why': ('The proposal’s words run to the 65 px side zones Meta’s guide keeps clear, with no margin inside them, '
                'and a story points to the post, which carries the chart.'),
        'see': 'x-a4',
    },
    {
        'id': 'A5', 'grp': 'A', 'title': 'What the welcome promises, and how often an issue comes',
        'codes': 'ED2-NF4 with CE7',
        'what': ('The two welcome emails promise one step with its date in every issue, which chapter 22’s rules already '
                 'guarantee. Whether every issue carries all four pillars, and how often an issue comes, are commitments '
                 'only you can make, so the welcome names no schedule.'),
        'rec': 'No change. The welcome names a cadence once you set one at relaunch.',
        'why': 'The rules already guarantee one dated step in every issue, and no one has set how often an issue comes.',
        'see': 'x-a5',
    },
    {
        'id': 'A6', 'grp': 'A', 'title': 'Instagram’s 3:4 posts beside our 4:5',
        'codes': 'DD2-NF4; the specifications’ Instagram rows',
        'what': ('Instagram now takes posts 1,080 by 1,440 px, a 3:4 shape its grid is reported to show whole. Our cards '
                 'are 4:5, 1,080 by 1,350 px, the shape of the approved card layout (A01) and S95’s crops (DR-268), and '
                 'their words already sit inside the centered 3:4 box the grid cuts.'),
        'rec': 'Keep 4:5, 1,080 by 1,350 px.',
        'why': 'Every version of Instagram’s page accepts it, and the grid’s cut leaves every word whole.',
        'see': 'x-a6',
    },
    {
        'id': 'A7', 'grp': 'A', 'title': 'The email’s type (Rule 22.8)',
        'codes': 'The craft reader’s “For Dustin”; the register’s row The email’s type',
        'what': ('Rule 22.8 sets the working email in Helvetica, Arial or a sans-serif the reader’s system holds, so in an '
                 'inbox our own type shows only in the masthead image. Some mail apps draw web fonts and others fall back.'),
        'rec': 'Keep Helvetica and Arial now. At Phase 5, weigh Inter for the mail apps that draw web fonts, with Helvetica behind it.',
        'why': 'Every mail app draws the email in a font the reader’s system holds today, and Inter can be tried when the newsletter relaunches.',
        'see': 'x-a7',
    },
    {
        'id': 'A8', 'grp': 'A', 'title': 'Measure notes as legend lines under their frames',
        'codes': 'CD-S1, the rescore’s CD2-S3; the register’s row CD-S1 (CD2-S3)',
        'what': ('In six plates, the notes that say where a size was measured are drawn inside the 1440 px page frames. '
                 'The guide shows those frames at 50 percent, so the notes print at 3 to 6 px.'),
        'rec': 'Each note becomes a legend line under its frame, in the editor’s words, in the apply pass after board 2.',
        'why': 'At 3 to 6 px a sighted reader cannot read the note; a line under the frame prints at the text size.',
        'see': 'x-a8',
    },
    {
        'id': 'A9', 'grp': 'A', 'title': 'Content files that carry their own words for the carousel and the Substack still',
        'codes': 'PR-M1 part 2; the production reader’s “For Dustin”',
        'what': ('A producer can now make a card or a video from a content file of their own. To make a TikTok carousel '
                 'or a Substack still for another chart, a producer still needs the engineer, since only the video’s content '
                 'file carries its own words; the kit’s README says so.'),
        'rec': 'Chat 16, with the kit’s other Phase 5 work.',
        'why': 'Each is a new renderer type, safer built with the kit’s other Phase 5 work than in this board’s apply pass.',
        'see': 'x-a9',
    },
    # ---------------------------------------------------------------- group B (settled work, each by name)
    {
        'id': 'B1', 'grp': 'B', 'byname': True, 'title': 'The video’s opening and its ending, against chapter 16’s storyboard',
        'codes': 'ED14-1; A voice line for the step; the rescore’s board item 5',
        'what': ('Chapter 16’s approved storyboard (Rule 16.10) cuts from the title frame to the host at 0:02 and ends on '
                 'an undated registration step. A38, chapter 23’s video, holds the title frame three seconds with its '
                 'question spoken, brings in the host at 0:03, and ends on a dated step: a comment to the Census Bureau on '
                 'the American Community Survey’s questions by January 4, 2027. The one video reads two ways at its start '
                 'and its end.'),
        'rec': ('Chapter 16’s storyboard takes A38’s opening, the title frame from 0:00 to 0:03 and the host at 0:03, and '
                'A38’s dated ending, with the editor’s voice line tying the step to a video about voting (W1).'),
        'why': ('A spoken question serves a viewer who cannot see the frame, and Rule 02.24 asks a step with its date; the '
                'voice line says why the step follows a video about voting.'),
        'see': 'x-b1',
    },
    {
        'id': 'B2', 'grp': 'B', 'byname': True, 'title': 'Chapter 16’s video frames: keys, the chart’s width and the upright frame’s zone',
        'codes': 'DD14-NF1 with EQ14-2; DL14-NF1; AL14-1 with RL14-2',
        'what': ('Three proposals for A21, chapter 16’s video frames. Rule 16.11’s overlay labels are sized by hand and '
                 'are the loudest words in the frame, where chapter 23 draws numbered keys with a legend under the frame. '
                 'A21’s storyboard draws S04 452 px wide at scale 2, about half the width the frame allows, where A38 draws '
                 'it at scale 2.4 across the graphics-safe box. A21’s upright frame keeps TikTok’s and Instagram’s margins, '
                 'so posted as a YouTube Short its right-hand labels, ending at x 960, sit inside the right-hand 192 px that '
                 'Google’s guide for Shorts ads keeps clear; the organic player was not measured.'),
        'rec': ('All three, each as its register row suggests: numbered keys and a legend on Rule 16.11’s plates and '
                'A21’s overlays; S04 at scale 2.4 in A21’s storyboard; and A21’s upright frame inside the shared zone A38 '
                'uses, so the one frame posts to all four platforms.'),
        'why': 'Chapters 16 and 23 then draw the same video the same way.',
        'see': 'x-b2',
    },
    {
        'id': 'B3', 'grp': 'B', 'byname': True, 'title': 'L8 in a video frame’s top right corner (Rule 12.3)',
        'codes': 'The craft reader’s “For Dustin”; the register’s row L8 in a vertical video’s corner; CB-M1',
        'what': W['B3_facts'],
        'rec': W['B3_rec'],
        'why': W['B3_why'],
        'see': 'x-b3',
    },

    {
        'id': 'B4', 'grp': 'B', 'byname': True, 'title': 'Chapter 16’s leftovers: A01’s alt and source line, the switches, the scaled lockmark',
        'codes': 'AL13b-8 (A01), PR-S9 (A01), AL13b-7 (the approved chapters), BR-1 (the approved chapters)',
        'what': ('Four small faults in approved chapters, each already fixed in chapters 22 and 23. A01’s alt ends “and the '
                 'lockmark”, a term from our guide in an alt a platform posts. A01’s short source line sets in five lines, where '
                 'Rule 23.2 asks three or fewer. In chapters 16, 20 and 21, a plate with more than one “Show the safe '
                 'areas” switch gives them one name, so nothing says which picture each serves. In chapters 16 and 20’s '
                 'plates that draw a card below true size, the lockmark keeps crisp edges, which break its links on a 1x '
                 'screen.'),
        'rec': ('A01’s alt ends “Signed at the lower right with the Oath & Action mark.”; A01’s source line sets in three '
                'lines or fewer; chapters 16, 20 and 21 name their switches as chapters 22 and 23 do; and the lockmark '
                'draws with smooth edges (geometricPrecision) in scaled views, its exports unchanged.'),
        'why': 'The approved chapters then match chapters 22 and 23 on all four.',
        'see': 'x-b4',
    },
    {
        'id': 'B5', 'grp': 'B', 'byname': True, 'title': 'Chapter 20’s files table draws “1200x630” as “1200×630”',
        'codes': 'CD-S11 (chapter 20)',
        'what': ('Inter’s contextual alternates turn the x between two numbers into a multiplication sign, so the table '
                 'prints the share preview’s file name as one no file has. The register names the same fault as it showed in '
                 'chapters 22 and 23 (“1080x1350”), which now set file names with them off.'),
        'rec': 'The same setting on file names in chapter 20’s table, font-variant-ligatures: no-contextual.',
        'why': 'A producer who types the name from the table then finds the file.',
        'see': 'x-b5',
    },
    {
        'id': 'B6', 'grp': 'B', 'byname': True, 'title': 'Chapter 19: 2.3.1 moves to Met, and 1.4.2’s words',
        'codes': 'Chapter 19’s 2.3.1 move; Chapter 19’s 1.4.2 words; D4-935',
        'what': ('Chapter 19 maps WCAG 2.2’s criteria to the rules that meet them, and the map grows with each chapter. '
                 'Rule 23.12’s row on flashes moved 2.3.1 from part to Met, and the opener’s counts moved with it, from '
                 '45 to 46 met and from three to two in part; this is information, shown by name. 1.4.2’s words still '
                 'say no product plays sound, and A38’s video has a voice, which on our pages waits for Play (Rule 16.13).'),
        'rec': 'Accept the move, and give 1.4.2 the editor’s sentence (W2), with Rule 16.13 added to the row’s rules.',
        'why': 'The map then says what the guide does.',
        'see': 'x-b6',
    },
    {
        'id': 'B7', 'grp': 'B', 'byname': True, 'title': 'The chart kit: S17’s title, S95’s card line and the default folder',
        'codes': 'The evidence reader’s “For Dustin” 1 and 2; the production reader’s “For Dustin”; D4-927',
        'what': ('Three changes in the approved chart kit. S17’s title says the 118th Congress “enacted 274 public laws in '
                 '2023 and 2024”, and 65 of them became law in January 2025. S95’s card line and post words leave out the '
                 'qualification Rule 23.2 asks for, and Instagram’s post and story (A34, A36) carry the gap. A chart kit '
                 'build run without --out writes to an old session’s scratch folder (oa-chart.mjs, line 28).'),
        'rec': ('S17’s title in the evidence reader’s words as the editor reads them (W4); S95’s card line and post words '
                'gain the qualification (W5), and A34 and A36 follow; the default folder becomes $TMPDIR, which changes no '
                'chart.'),
        'why': 'Chapters 14 and 23 then state S17’s count the same way, and every card carries its one qualification.',
        'see': 'x-b7',
    },
    {
        'id': 'B8', 'grp': 'B', 'byname': True, 'title': 'Rule 01.9: how a chapter with fewer than four examples counts',
        'codes': 'NB-1; the evidence reader’s “For Dustin” 3; D4-926; CB-S5',
        'what': ('Rule 01.9 allows no more than one example in four from any one of the atlas’s ten domains, counted within a '
                 'chapter. ' + W['B8_facts'] + ' Until you answer, the count reads a step with the post or email it ends.'),
        'rec': W['B8_rec'],
        'why': W['B8_why'],
        'see': 'x-b8',
    },

    {
        'id': 'B9', 'grp': 'B', 'byname': True, 'title': 'Rule 05.1 and the approved 4:5 chart cards',
        'codes': 'DD2-NF1; the register’s row The 4:5 chart cards over 85 percent Newsprint',
        'what': ('Rule 05.1 asks that Newsprint cover 60 to 85 percent of every view. S95’s card (88.6 percent), its square '
                 '(89.0) and Substack’s S28 still (89.1) run over it; each is the chart kit’s approved drawing, placed '
                 'whole. Substack’s post page measures 85.9 to 88.3 percent under Substack’s own layout.'),
        'rec': ('Rule 05.1 binds the layouts we compose, and an approved chart placed whole is measured as information; '
                'Rule 05.1 gains the editor’s sentence (W7).'),
        'why': ('The cards’ shares follow from approved charts’ drawings, reviewed at Gate 3 (G3-02), and the post page’s from '
                'Substack’s own layout.'),
        'see': 'x-b9',
    },
    {
        'id': 'B10', 'grp': 'B', 'byname': True, 'title': 'Forced colors repaint every kit frame',
        'codes': 'The accessibility reader’s “For Dustin”; the register’s row Forced colors in the kit’s frames',
        'what': ('In a forced-colors mode, which Windows’ contrast themes use, the browser repaints every kit frame in system '
                 'colors, the approved chapters’ frames included. A frame’s Newsprint ground and its Charcoal band both take '
                 'the theme’s one background color, black in the accessibility reader’s run and white in the run made for this '
                 'board, so the band its alt names no longer shows. The words, overlays, numerals and switches stay readable.'),
        'rec': 'forced-color-adjust: none on .oa-app-art at the next shared kit change, so a frame shows as drawn, as an image does.',
        'why': 'A frame stands for a picture we post, and a picture keeps its colors in that mode.',
        'see': 'x-b10',
    },
    # ---------------------------------------------------------------- group C (one item, each line with its default)
    {
        'id': 'C1', 'grp': 'C', 'title': 'Low and information-only items, each with its default',
        'codes': 'DD14-NF2 with RL14-5; EQ14-1 and EQ14-3; CD2-S1 and CD2-S2; CD-S11; S04’s two labels; DF3 and CR-11; PR-S3',
        'what': None,   # the list below
        'rec': 'Each line’s default.',
        'why': 'None of these changes what a reader meets today, and each default names when it is done.',
        'see': 'x-c1',
        'lines': [
            ('DD14-NF2 with RL14-5', 'The YouTube banner on a TV, which no one has measured.', 'A photograph at relaunch; no change now.'),
            ('EQ14-1 and EQ14-3', 'Legend numbers run per view, so a row may start its legend at 2; A35’s keys sit mid-card.', 'Phase 5’s finishing pass.'),
            ('CD2-S1 and CD2-S2', 'Two file labels in chapter 22’s files table; A38’s key 2 sits about 120 px above the caption zone it keys.', 'The apply pass.'),
            ('CD-S11 (version B’s files)', 'Version B’s two files sit in the exports folder with nothing in their names to say they wait on DR-350.', 'A manifest note until DR-350’s answer.'),
            ('S04’s two labels in the voice', 'The simulated teacher asked what “Too close to call” and “No clear change” mean; the voice never says.', 'A cue saying what both labels mean, in the apply pass.'),
            ('DF3 and CR-11', 'The kit’s stand-ins still print “our estimate, not measured”; A43’s PDF embeds Inter as Type 3 glyphs.', 'Phase 5, and chat 15’s PDF work.'),
            ('PR-S3 (chapter 22’s Wordmark row)', 'Rule 22.2’s “Wordmark” row prints 3,180 by 288 px on Charcoal, and does not say that Substack asks for a wide 21:4 file or that the shape waits on the upload test (RL13b2-4).', 'The apply pass: a clause in the row naming Substack’s 21:4 and the test.'),
        ],
    },
]


# ================================================================ inputs

def run_json(cmd):
    r = subprocess.run(cmd, cwd=ROOT, capture_output=True, text=True)
    if r.returncode != 0:
        sys.exit(f'{" ".join(cmd[:4])} failed: {r.stderr[-400:]}')
    return json.loads(r.stdout)


def load_inputs():
    I = {}
    I['manifest'] = json.loads(MANIFEST.read_text())
    I['now'] = json.loads(NOW_REPORT.read_text())
    I['before'] = json.loads(BEFORE_REPORT.read_text())
    I['rescore'] = json.loads((ROOT / 'work/handoffs/phase-4/20261202_Chat-14b-CD-Rescore.json').read_text())
    I['first'] = json.loads((ROOT / 'work/handoffs/phase-4/20261202_Chat-14b-CD-Scores.json').read_text())
    I['specs'] = json.loads((ROOT / 'work/research/20261121_Platform-Specifications.json').read_text())
    I['readme'] = (ROOT / 'work/build/app-kit/README.md').read_text()
    # the chapters' words, as the kit reads them (each generator prints them and writes nothing)
    I['w22'] = run_json(['python3', '-I', 'work/build/scripts/phase-4/phase4_ch22_build.py', '--page-words', 'all'])
    I['w23'] = run_json(['python3', '-I', 'work/build/scripts/phase-4/phase4_ch23_build.py', '--page-words', 'all'])
    I['a01'] = json.loads((ROOT / 'work/build/app-kit/specs/a01-instagram-portrait.json').read_text())
    I['before_manifest'] = json.loads((BEFORE_EXP / '20261121_Phase-4-Exports-Manifest.json').read_text())   # CB-M4
    I['w16'] = run_json(['python3', '-I', 'work/build/scripts/phase-4/phase4_ch16_build.py', '--page-words', 'A21'])
    I['s28'] = json.loads((ROOT / 'work/build/chart-kit/specs/s28.json').read_text())
    I['plate_alts'] = {}
    for tag, page_ in (('now', NOW), ('before', BEFORE)):   # each plate's own alt, from its page (the editor's row 45)
        G = page_.read_text()
        I['plate_alts'][tag] = {sid: html.unescape(re.sub(r'<[^>]+>', '', m.group(1))).strip() for sid in
                                ('s-22-3-correct', 's-22-7-correct', 's-22-10-correct', 's-22-6-failure', 's-23-9-failure', 's-23-19-failure', 's-23-13-failure')
                                for m in [re.search(r'<p class="vh" id="' + re.escape(sid) + r'--alt"[^>]*>(.*?)</p>', G, flags=re.S)] if m}
    # check-dimensions.py: it reads every export against its platform row and writes nothing
    r = subprocess.run(['python3', '-I', 'work/build/app-kit/check-dimensions.py'], cwd=ROOT, capture_output=True, text=True)
    I['dims_text'] = r.stdout
    I['dims'] = {}
    for line in r.stdout.splitlines():
        m = re.match(r'^(PASS with waiver|PASS|FAIL)\s+(\S+)\s+\[([^\]]+)\]\s+(.*)$', line.strip())
        if m:
            I['dims'].setdefault(m.group(2), []).append({'verdict': m.group(1), 'row': m.group(3), 'measured': m.group(4).strip()})
    tail = [ln for ln in r.stdout.splitlines() if re.match(r'^\d+ of \d+ exports pass', ln.strip())]
    m = re.match(r'^(\d+) of (\d+) exports pass', tail[-1].strip()) if tail else None
    waived = len([1 for v in I['dims'].values() for r in v if 'waiver' in r['verdict']])
    I['dims_summary'] = (f'{m.group(1)} of {m.group(2)} manifest entries pass, one of them under a named waiver (D4-916)' if m else 'no summary line')
    I['dims_waived'] = waived
    caps = CAPS / 'caps.json'
    I['caps'] = json.loads(caps.read_text()) if caps.exists() else {}
    kitf = BB / 'kit-facts.json'
    I['kit'] = json.loads(kitf.read_text()) if kitf.exists() else {}
    return I


I = {}


def entries(file):
    return [x for x in I['manifest']['files'] if x['file'] == file]


def export_alt(file):
    """The words a picture shows: the manifest's alt, else the chapter's view alt, else the frame's alt and its legend."""
    es = entries(file)
    for x in es:
        if x.get('alt'):
            return x['alt']
    x = es[0] if es else {}
    spec, view = x.get('spec'), x.get('view')
    for wds in (I['w22'], I['w23']):
        va = (wds.get(spec) or {}).get('view_alts') or {}
        if view in va:
            return va[view]
    # the three files whose manifest holds no alt (the editor's row 46)
    if 'Substack-Post-Chart-S28' in file:
        return f'Chart S28 as a still for a Substack post: {I["s28"]["title"]} {I["s28"]["alt"]}'
    a21 = {'20261124_Video-Frame-S04-Storyboard-0-08-1920x1080.png': '1920-light-chart', '20261124_Video-Frame-S04-Vertical-1080x1920.png': '1080-light'}
    if file in a21:
        return (I['w16'].get('frames', {}).get(a21[file]) or {}).get('alt')
    if 'Substack-Welcome-Image' in file:
        return 'The welcome image, 1,360 by 630 px: our wordmark on a wide Charcoal band.'
    if x.get('overlay'):
        twin = file.replace('-Safe-Areas', '')
        base = export_alt(twin)
        legend = ' '.join(f'{k["n"]}: {k["words"]}' for k in x.get('legend', []))
        return f'{base} With the safe areas drawn over it, each numbered: {legend}'
    return None


# CB-M4: each before's alt from the before tree's manifest; the two files it holds none for, written from the files
BEFORE_WRITTEN = {
    '20261128_Substack-Share-Image-1200x630.png': ('Substack’s share image as chat 14 exported it, 1,200 by 630 px, on Newsprint: the kicker '
        '“Explainer · Taking part”, the hinge headline “Civic groups & their payrolls.” with ampersand B in red, and a Charcoal band '
        'with our name, Oath & Action, and our mark.'),
    '20261128_Instagram-Story-Imprisonment-Rates-1080x1920.png': ('The story as chat 14 exported it: Explainer · Prisons. The hinge '
        'headline “State prisons & their rates.” with ampersand B in red. 96: sentenced prisoners per 100,000 residents in '
        'Massachusetts at the end of 2023. 652: sentenced prisoners per 100,000 residents in Mississippi at the end of 2023. Every '
        'state’s rate: Bureau of Justice Statistics, Prisoners in 2023, Table 7. Signed with the Oath & Action mark under the words, '
        'over a Charcoal band where Instagram draws its reply bar.'),
}


def before_alt(file):
    if file in BEFORE_WRITTEN:
        return BEFORE_WRITTEN[file]
    for x in I['before_manifest']['files']:
        if x['file'] == file and x.get('alt'):
            return 'As chat 14 exported it: ' + x['alt']
    return None


DIMS_STATUS = {'read': 'read on the platform’s page', 'search-result': 'from a search result', 'not-found': 'no platform page states it',
               'measured': 'measured', 'studio-choice': 'our choice', 'platform': 'the platform’s figure'}
# rows whose figure is not a width and a height (the editor's words, row 23)
DIMS_SPECIAL = {'email.body_width': '600 px wide at most; read on Mailchimp’s page, our choice',
                'email.gmail_clip': '102,000 bytes; no Google page states it, so the figure is Substack’s',
                'email.phone_check': '375 px wide; no platform page states it, our choice'}


def dims_line(file):
    rows = I['dims'].get(file, [])
    if not rows:
        return ''
    parts = []
    for r in rows:
        m = re.match(r'([\w.]+|None): (.*?); (.*)$', r['row'])
        verdict = 'passes' if r['verdict'] == 'PASS' else ('passes with a named waiver' if 'waiver' in r['verdict'] else 'fails')
        if m and m.group(1) != 'None':
            rid = m.group(1)
            if rid in DIMS_SPECIAL:
                what = DIMS_SPECIAL[rid]
            else:
                size = m.group(2).replace(' x ', ' by ').replace(', max', ', at most').replace(', min', ', at least')
                st = ', '.join(DIMS_STATUS.get(x.strip(), x.strip()) for x in m.group(3).split(','))
                what = f'{size}; {st}'
            parts.append(f'<code>{e(rid)}</code> {verdict} ({e(what)})')
        else:
            parts.append(f'a proof for the guide, with no platform row; {verdict}')
    return 'Size check: ' + '; '.join(parts) + '.'


# ================================================================ pictures

SAVED = {}
REGIONS = {}   # each scrolling box's label is unique (axe: landmark-unique)


def save_webp(src, name, crop=None, scale=None):
    """A lossless WebP in img/; returns (file name, pixel width, pixel height)."""
    key = (str(src), name, crop, scale)
    if key in SAVED:
        return SAVED[key]
    im = Image.open(src)
    im = im.convert('RGBA') if im.mode in ('P', 'LA', 'RGBA') else im.convert('RGB')
    if crop:
        im = im.crop(crop)
    if scale:
        im = im.resize((round(im.width * scale), round(im.height * scale)), Image.LANCZOS)
    if im.mode == 'RGBA' and im.getextrema()[3][0] == 255:
        im = im.convert('RGB')
    fn = f'{DAY}_{name}.webp'
    im.save(IMG / fn, 'WEBP', lossless=True, quality=80, method=4, exact=True)   # lossless; quality sets effort only
    SAVED[key] = (fn, im.width, im.height)
    return SAVED[key]


def save_img(im, name):
    fn = f'{DAY}_{name}.webp'
    im.save(IMG / fn, 'WEBP', lossless=True, quality=80, method=4, exact=True)
    return fn, im.width, im.height


COL = 1440   # the widest picture the board's column shows at true size (1504 less the 32 px of margins, rounded down)


def fig(fn, css_w, css_h, alt, cap, cls='', link=True, eager=False):
    lazy = '' if eager else ' loading="lazy"'
    img = f'<img src="img/{fn}" width="{css_w}" height="{css_h}"{lazy} decoding="async" alt="{e(alt)}">'
    if link:
        img = f'<a class="imglink" href="img/{fn}" target="_blank" rel="noopener">{img}<span class="vh"> (opens the picture alone)</span></a>'
    return f'<figure class="pic {cls}">{img}<figcaption>{cap}</figcaption></figure>'


def wide_fig(fn, pw, ph, alt, cap, dpr=1, short=None):
    """A file wider than the column: at true size in a box that scrolls sideways, with a fitted view under it, its height
    capped at the window's (CB-S1). short names the picture for the box's label and the fitted view's alt (row 44)."""
    w, h = round(pw / dpr), round(ph / dpr)
    short = (short or re.sub(r'\s+', ' ', plain(alt)).split('. ')[0]).rstrip('.')
    REGIONS[fn] = REGIONS.get(fn, 0) + 1
    again = f', shown a {["", "", "second", "third", "fourth", "fifth"][min(REGIONS[fn], 5)]} time' if REGIONS[fn] > 1 else ''
    return (f'<figure class="pic widefile"><div class="scrollbox" tabindex="0" role="region" aria-label="{e(short)}, {n(w)} by {n(h)} px{again}, '
            f'at true size; scroll sideways to see all of it"><img src="img/{fn}" width="{w}" height="{h}" loading="lazy" decoding="async" '
            f'alt="{e(alt)}"></div><div class="fitted"><img src="img/{fn}" width="{w}" height="{h}" loading="lazy" decoding="async" '
            f'alt="The same file fitted to the column: {e(short)}."></div><figcaption>{cap} <span class="note">At true size in the box, '
            f'which scrolls sideways; fitted to the window under it.</span></figcaption></figure>')


PAIRS = {}


def pair(*figs, name='The original and the proposal'):
    """Two or more pictures side by side at true size in one row that scrolls sideways (CB-S2, CLAUDE.md gate rule 4)."""
    PAIRS[name] = PAIRS.get(name, 0) + 1
    nm = name + (f', {num(PAIRS[name])}' if PAIRS[name] > 1 else '')
    return (f'<div class="pairs" tabindex="0" role="region" aria-label="{e(nm)}, side by side at true size; scroll sideways to '
            f'see all of them">' + ''.join(figs) + '</div>')


def labels(*ls, hidden=False):
    ah = ' aria-hidden="true"' if hidden else ''
    return ''.join(f'<span class="label"{ah}>{e(x)}</span>' + ('' if hidden else '<span class="vh">. </span>') for x in ls)


def slot(text):
    SLOTS_OPEN.append('picture')
    return f'<div class="slot" role="note"><p class="slot-k">To come</p><p>{text}</p></div>'


def plain(s):
    return re.sub(r'<[^>]+>', '', s)


def stem(file):
    return re.sub(r'^\d{8}_', '', Path(file).stem)


def exp_fig(file, cap='', alt=None, before=False, tag=None, name=None, plain_=False, short=None):
    """An export at true size (file px = CSS px), with its alt and size line; before=True reads the before tree."""
    src = (BEFORE_EXP if before else EXP) / file
    if not src.exists():
        return slot(f'The file {e(file)} is not in {"the before tree" if before else "the exports folder"}.')
    fn, pw, ph = save_webp(src, stem(file) + ('-Before' if before else '') + (f'-{name}' if name else ''))
    a = alt or (before_alt(file) if before else export_alt(file)) or f'The file {file}.'
    sz = f'{n(pw)} by {n(ph)} px'
    lab = labels(*(tag or (['Before, chat 14’s file'] if before else [])))
    c = f'{lab}<span class="fname">{e(file)}</span>, {sz}. {cap} ' + ('' if before else dims_line(file))
    if pw > COL and not plain_:
        return wide_fig(fn, pw, ph, a, c, short=short or plain(cap).split('. ')[0] or stem(file))
    return fig(fn, pw, ph, a, c)


def cap_fig(key, name, alt, cap, dpr=1, tag=None, link=True, plain_=False, short=None):
    """A capture from the browser batch, at the size it was drawn (CSS px = capture px / dpr)."""
    p = CAPS / f'{key}.png'
    if not p.exists():
        return slot(f'The capture {e(key)} has not been made yet.')
    fn, pw, ph = save_webp(p, name)
    c = labels(*(tag or [])) + cap
    if pw / dpr > COL and not plain_:
        return wide_fig(fn, pw, ph, alt, c, dpr, short=short)
    return fig(fn, round(pw / dpr), round(ph / dpr), alt, c, link=link)


def row(*figs, cls='cmp'):
    return f'<div class="{cls}">' + ''.join(figs) + '</div>'


# ================================================================ measures the board makes itself

def newsprint_share(src):
    """Share of a file's pixels within 12 levels of Newsprint on every channel (this board's own measure)."""
    import numpy as np
    a = np.asarray(Image.open(src).convert('RGB')).astype(int)
    return 100 * float((np.abs(a - np.array([0xDC, 0xD9, 0xD2])).max(axis=2) <= 12).mean())


def pdf_pages(pdf, tag):
    """A43's pages as PNGs at 96 dpi: the PDF's 810 by 1,012.5 points at 1,080 by 1,350 px, the size a screen draws them
    and LinkedIn's row gives (CB-M3); into scratch; returns their paths."""
    d = BB / f'pdf-{tag}-96'
    d.mkdir(parents=True, exist_ok=True)
    if not list(d.glob('page-*.png')):
        subprocess.run(['pdftoppm', '-r', '96', '-png', str(pdf), str(d / 'page')], check=True, stderr=subprocess.DEVNULL)   # poppler warns on A43's Type 3 Inter (CR-11)
    return sorted(d.glob('page-*.png'), key=lambda p: int(re.search(r'(\d+)\.png$', p.name).group(1)))


def pdf_words(pdf, k):
    """A page's words as pdftotext reads them, in reading order, one run (CB-S7)."""
    r = subprocess.run(['pdftotext', '-f', str(k), '-l', str(k), str(pdf), '-'], capture_output=True, text=True)
    return re.sub(r'\s+', ' ', r.stdout).strip()


def kit_words(key):
    """The smallest word in exported px by part, from the scratch kit's facts for A38 (the run that matched the exports)."""
    f = KIT_OUT / 'a38/facts.json'
    if not f.exists():
        return None
    v = [x for x in json.loads(f.read_text())['views'] if x['key'] == key]
    if not v:
        return None
    out = {}
    for x in v[0]['words']:
        k = 'chart' if x.get('svg') else x.get('part')
        out[k] = min(out.get(k, 1e9), x['size'])
    return out


def phone_px(px):
    return round(px * 390 / 1080, 1)


# ================================================================ the decisions

def sec_decisions():
    a3 = next(d for d in DECISIONS if d['id'] == 'A3')
    A, B = kit_words('1080-s04-whole'), kit_words('1080-s04-short')
    if A and B:
        a3['what'] = (f'Rule 23.13 sets chart S04 in an upright video frame with its whole source line on screen. On a 390 px '
                      f'phone, version A draws S04’s words and its source line at {phone_px(A["chart"])} px and its captions '
                      f'at {phone_px(A["captions"])} px. Version B draws the chart larger under a short source line, so its '
                      f'smallest word reaches {phone_px(B["chart"])} px, and S04’s whole line moves to the description, the '
                      'transcript and the chart’s page. Version B’s caption file carries the source as the voice says it, '
                      'so a viewer who reads captions alone never meets the whole line; AL-73 gives three ways to carry it. '
                      'Choosing version B also changes Rule 23.13’s rule sentence and its “Source line” row. ' + W['A3_sentence'])
    else:
        a3['what'] = slot('The smallest words of versions A and B, from the scratch kit’s facts.')
    b7 = next(d for d in DECISIONS if d['id'] == 'B7')
    b7['rec'] = ('S17’s title in the evidence reader’s words as the editor reads them (W4). S95’s card line takes '
                 '“States count prisoners in different ways.” and its post words take three sentences from S95’s measure '
                 'line, its table’s footnote and S19’s note (W5b), for an evidence reading in the apply pass before anything '
                 'changes; A34 and A36 follow. The default folder becomes $TMPDIR, which changes no chart.')
    plain_ = [d['id'] for d in DECISIONS if not d.get('byname')]
    named = [d['id'] for d in DECISIONS if d.get('byname')]
    reply = f'Board 2: items {listed(plain_)} as recommended; and by name, items {listed(named)} as recommended.'
    out = []
    for g, gname, gid in GROUPS:
        items = []
        for d in [x for x in DECISIONS if x['grp'] == g]:
            lines = ''
            if d.get('lines'):
                lines = ('<table class="stack defaults"><thead><tr><th scope="col">Codes</th><th scope="col">What it is</th>'
                         '<th scope="col">Default</th></tr></thead><tbody>' + ''.join(
                             f'<tr><th scope="row">{e(c)}</th><td data-k="What it is">{e(wt)}</td><td data-k="Default">{e(df)}</td></tr>'
                             for c, wt, df in d['lines']) + '</tbody></table>')
            what = d['what'] if d['what'] and d['what'].startswith('<div') else (f'<p>{e(d["what"])}</p>' if d['what'] else '')
            items.append(
                f'<li class="dec" id="d-{d["id"].lower()}"><div class="dec-n" aria-hidden="true">{d["id"]}</div><div class="dec-b">'
                f'<h4 class="dec-h"><span class="vh">Item {d["id"]}: </span>{e(d["title"])}</h4><p class="code">{e(d["codes"])}</p>'
                + ('<p><span class="label">Settled work: needs your answer by name</span></p>' if d.get('byname') else '')
                + what + lines +
                f'<p class="rec"><strong>The studio recommends:</strong> {e(d["rec"])}</p>'
                f'<p class="why">{e(d["why"])}</p>'
                f'<p class="seelink"><a href="#{d["see"]}">See item {d["id"]}’s pictures and figures</a></p></div></li>')
        intro = {
            'A': 'Your answer approves chapters 22 and 23 and settles the questions they leave open.',
            'B': ('Each item here changes work you have already approved: chapters 16, 19, 20 or 21, chapter 01 or 05’s rules, or the '
                  'chart kit. Each needs your answer by name, so the reply line names them.'),
            'C': 'One item with a default on each line; the low items change nothing a reader meets today.',
        }[g]
        out.append(f'<section class="grp" aria-labelledby="h-{gid}"><h3 id="h-{gid}" class="grp-h">Group {g}: {e(gname)}</h3>'
                   f'<p>{e(intro)}</p><ol class="decs">{"".join(items)}</ol></section>')
    return (
        '<section aria-labelledby="h-decide" id="decide"><h2 id="h-decide">What you decide</h2>'
        f'<p>{n(len(DECISIONS))} items in three groups (DR-368): chapters 22 and 23 first, then the settled work they touch, '
        'then the low items gathered into one. Each gives its register codes, the facts, the studio’s recommendation and '
        'its reason; its pictures sit further down the board, with the original beside the proposal at true size. Every '
        'proposal picture is a studio sketch: no file in the guide or the kit has changed. A1’s pictures, every file at true size, '
        'come last, as the board’s reference.</p>'
        + ''.join(out) +
        '<div class="reply" id="reply"><p class="reply-k">One reply that takes every recommendation</p>'
        f'<p class="reply-t">“{e(reply)}”</p>'
        f'<p class="note">Items {listed(named)} change settled work: an approved chapter or rule, or the chart kit, or, for A2, '
        'how the brand’s hinge shows on social. Each needs your answer by name, so the reply names them.</p>'
        '<p class="note">To answer an item another way, name it and your answer, as in “A3: version A”.</p></div></section>')


# ================================================================ information, no answer asked

CHECKLIST = [
    ('RL13b-1', 'X’s profile: where the profile photo sits over the header, and its shown size', ['x.header', 'x.avatar'], 'Rule 23.4'),
    ('RL13b-2', 'Instagram’s profile and grid: the avatar’s size and the grid’s crop', ['instagram.avatar', 'instagram.grid'], 'Rules 23.1 and 23.8'),
    ('RL14-1', 'LinkedIn’s personal cover: where the profile photo sits over it, at a desktop and a phone width', ['linkedin.banner_personal', 'linkedin.avatar_personal'], 'Rule 23.21'),
    ('RL14-3', 'YouTube’s player: where its controls, captions and watermark land on an organic video', ['youtube.video', 'video.landscape'], 'Rule 23.11'),
    ('RL13b2-4', 'The Substack wordmark upload: whether Substack keeps the 3,180 by 288 px file whole; the 21:4 fallback is drawn below', ['substack.wordmark'], 'Rule 22.2'),
    ('RL14-4', 'TikTok’s support center, read in the app: the organic avatar size, the cover and caption files', ['tiktok.avatar', 'tiktok.cover'], 'Rules 23.1 and 23.18'),
    ('RL14-7', 'The LinkedIn company page as members see it: where the logo sits over the cover', ['linkedin.page_cover', 'linkedin.page_logo'], 'Rule 23.21'),
    ('RL14-9', 'The regulations.gov page for docket USBC-2026-0760, opened by hand before a post goes out; the step closes January 4, 2027', ['FU1, the video’s step'], 'Rule 23.12'),
]


def sec_info():
    rows = {r['id']: r for r in I['specs']['rows']}
    trs = []
    for code, what, ids, rule in CHECKLIST:
        for i_ in ids:
            if '.' in i_ and i_ not in rows:
                sys.exit(f'the checklist names a specifications row that does not exist: {i_}')
        cell = ', '.join(f'<code>{e(i_)}</code>' if i_ in rows else e(i_) for i_ in ids)
        trs.append(f'<tr><th scope="row">{e(code)}</th><td data-k="What your account shows">{e(what)}</td>'
                   f'<td data-k="Specifications row">{cell}</td><td data-k="The rule it changes">{e(rule)}</td></tr>')
    nf = [r for r in I['specs']['rows'] if r['status'] == 'not-found' and r['channel'] in ('substack', 'email', 'x', 'threads', 'instagram', 'youtube', 'tiktok', 'linkedin')]
    trs.append(f'<tr><th scope="row">The live sizes still unread</th><td data-k="What your account shows">The {num(len(nf))} '
               'platform rows that no platform page states, each now our choice</td><td data-k="Specifications row">'
               + ', '.join(f'<code>{e(r["id"])}</code>' for r in nf) + '</td><td data-k="The rule it changes">The rule that '
               'cites each row</td></tr>')
    # CD-S7: the upright frames and stills side by side at a quarter of their size, with their Newsprint shares
    ups = ['20261201_Video-Title-Frame-1080x1920.png', '20261201_Video-Frame-S04-Vertical-Whole-Source-Line-1080x1920.png',
           '20261201_Video-Host-Frame-Name-Plate-1080x1920.png', '20261201_Video-End-Frame-1080x1920.png']
    stills = [f'20261201_TikTok-Photo-{k}-Of-5-Homeownership-Under-35-1080x1920.webp' for k in range(1, 6)] + ['20261128_Instagram-Story-Imprisonment-Rates-1080x1920.png']
    figs = []
    for f in ups + stills:
        fn, pw, ph = save_webp(EXP / f, stem(f))
        share = newsprint_share(EXP / f)
        extra = ', most of it the placeholder that stands where the footage will go' if 'Host-Frame' in f else ''
        figs.append(fig(fn, 270, 480, export_alt(f) or f, f'<span class="fname">{e(f)}</span>, shown at a quarter of its size. '
                        f'Newsprint {share:.1f} percent{extra}.', cls='quarter'))
    weight = sec_weight()
    return (
        '<section aria-labelledby="h-info" id="info"><h2 id="h-info">For your information: no answer asked</h2>'
        '<h3 id="h-handles">The handles and the web address</h3>'
        '<p>The handles and the web address oathandaction.org stay labeled Illustrative until you relaunch the newsletter '
        'and the website (DR-365). Once you name them, each goes into one line of its chapter’s generator: the handle into '
        'chapter 23’s <code>HANDLE</code>; the web address into chapters 20, 22 and 23’s <code>ADDRESS</code>, which '
        'chapter 20’s masthead and the cards’ links print; and the Substack address into chapter 22’s '
        '<code>SUBSTACK_ADDRESS</code>. The kit then redraws the content files that print them.</p>'
        '<h3 id="h-checklist">The checklist for relaunch</h3>'
        '<p>Screenshots only your accounts can take, and one upload test (DR-366). Until then the chapters keep each figure '
        'labeled our estimate, and nothing in Phase 4 waits on them. Each line names the specifications row its answer '
        'changes and the chapter rule that row sets.</p>'
        '<div class="tablewrap"><table class="stack"><thead><tr><th scope="col">Code</th><th scope="col">What your account shows</th>'
        '<th scope="col">Specifications row</th><th scope="col">The rule it changes</th></tr></thead><tbody>'
        + ''.join(trs) + '</tbody></table></div>'
        + sec_wordmark() +
        '<h3 id="h-cds7">One band for each upright picture (CD-S7)</h3>'
        '<p>The creative director accepted the design director’s ruling: a video frame keeps its Charcoal band under its '
        'captions, above the 672 px the apps keep, and a still keeps its band at its foot. Run to the foot, the band would '
        'leave A38’s frames at 39 to 44 percent Newsprint, under Rule 05.1’s 60. A38’s four upright frames, then TikTok’s '
        'five photos and the story, each at a quarter of its size; each opens at true size. The Newsprint shares are this '
        'board’s own measure, the share of pixels within 12 levels of Newsprint; the design director’s measure gave A38’s '
        'upright frames 74 to 79 percent and photo 1 62 percent (D4-894).</p>'
        f'<div class="quarters">{"".join(figs)}</div>'
        + weight +
        '<h3 id="h-specwrite">The platform specifications</h3>'
        f'<p>Chat 14b made the specifications file’s one write this phase: 80 rows became 110 (C-233), with four word limits '
        f'and chat 15a’s print and slide rows, and no size, safe area or limit moved on the rows it did not name. The file '
        f'{e(I["dims_summary"])}.</p></section>')


def sec_wordmark():
    """RL13b2-4 with DR-366: today's 3,180 by 288 px wordmark beside the 21:4 fallback the kit drew in scratch, and each in
    Substack's header at 1440 and 390 px as the kit draws the header (the bar and the wordmark sizes measured by the research
    lead; Substack's parts as labeled boxes)."""
    today = BB / 'kit-out-a23-today/a23'
    fall = KIT_OUT / 'a23'
    out = ['<h3 id="h-wordmark">The wordmark upload test: today’s file and the 21:4 fallback (RL13b2-4)</h3>'
           '<p>Substack asks for a wordmark “1344×256 px or larger (a wide, horizontal image)”, and none of the 382 wordmarks '
           'in its public lists is wider than 21:4. Our file is 11:1, so whether Substack keeps it whole is seen only on your '
           'account’s first upload. The fallback is ready either way: the application kit drew it in a scratch copy, from a '
           'copy of A23’s content file at the <code>substack.wordmark</code> row’s 1,344 by 256 px, the 24 px master drawn five '
           'times with Charcoal around it.</p>', sketch_note(),
           exp_fig('20261128_Substack-Wordmark-3180x288.png', 'Today’s file, A23.', tag=['Today']),
           kit_fig(f'{DAY}_Substack-Wordmark-Fallback-21x4-1344x256.png', 'Substack-Wordmark-Fallback-21x4-1344x256',
                   'The fallback wordmark file, 1,344 by 256 px, 21:4: the Oath & Action wordmark in Newsprint letters with a red '
                   'ampersand, 1,105 by 120 px, centered on Charcoal, with 119 and 120 px at its sides and 68 px above and below.',
                   'The 21:4 fallback, drawn by the kit in scratch; 0 faults in its checks.')]
    pairs = []
    for w_ in (1440, 390):
        a, b = today / f'frame-header-{w_}.png', fall / f'frame-header-{w_}.png'
        if a.exists() and b.exists():
            hs = 24 if w_ == 1440 else 20
            fa = cap_fig_path(a, f'Substack-Header-{w_}-Today-Wordmark', f'Substack’s header at a {w_} px window with today’s wordmark file drawn {hs} px tall, so the wordmark’s letters fill it, on the Charcoal bar, with Substack’s buttons and navigation as labeled boxes and the measure note under them.',
                              labels('Today') + f'The header at {w_} px: the file {hs} px tall, the wordmark {hs} px tall.')
            fb = cap_fig_path(b, f'Substack-Header-{w_}-Fallback-Wordmark', f'Substack’s header at a {w_} px window with the 21:4 file drawn {hs} px tall, so the wordmark inside it draws about {round(hs * 120 / 256, 1)} px tall, on the Charcoal bar, with Substack’s buttons and navigation as labeled boxes.',
                              labels('The fallback', 'Studio sketch') + f'The file {hs} px tall, the wordmark inside it about {round(hs * 120 / 256, 1)} px tall.')
            pairs.append(row(fa, fb))
    out.append('<p>Each file in Substack’s header, as the kit draws the header at the size we set, 24 px on a desktop and Substack’s 20 px '
               'cap on a phone. The fallback’s wordmark draws at under half the height unless you set the publication’s wordmark size '
               'larger.</p>' + ''.join(pairs))
    return ''.join(out)


def cap_fig_path(path_, name, alt, cap):
    fn, pw, ph = save_webp(path_, name)
    return wide_fig(fn, pw, ph, alt, cap) if pw > COL else fig(fn, pw, ph, alt, cap)


def sec_weight():
    w, wb = I['now']['weight'], I['before']['weight']
    pr = w['projection']
    rows = []
    for ch, name in (('16', 'Photography, illustration and video'), ('20', 'Web'), ('21', 'The atlas'),
                     ('22', 'Newsletter and email'), ('23', 'Social and video')):
        b = pr['phase_4_built'][ch]
        before = wb['chapters'][ch]['bytes']
        rows.append(f'<tr><th scope="row">{ch}, {e(name)}</th><td class="num" data-k="Chat 14’s page">{n(before)}</td>'
                    f'<td class="num" data-k="Page of record">{n(b["bytes"])}</td><td class="num" data-k="Allocation">{n(b["allocation"])}</td>'
                    f'<td class="num" data-k="Room">{"−" + n(-b["room"]) if b["room"] < 0 else n(b["room"])}</td></tr>')
    un = pr['unbuilt']
    return (
        '<h3 id="h-weight">The page’s weight</h3>'
        f'<p>The page of record weighs {n(w["bytes"])} bytes, against {n(wb["bytes"])} on chat 14’s page before the review. '
        f'With chapters {listed(sorted(un))} at their allocations and chapters 22 and 23 held to theirs, the build projects '
        f'{n(pr["projected_bytes"])} bytes, {n(w["limit"] - pr["projected_bytes"])} under the page’s 16 MB limit '
        f'({n(w["limit"])} bytes), the one figure that stops a build (DR-271). From the strict build’s report.</p>'
        '<div class="tablewrap"><table class="narrow stack"><thead><tr><th scope="col">Chapter</th><th scope="col" class="num">Chat 14’s page</th>'
        '<th scope="col" class="num">Page of record</th><th scope="col" class="num">Allocation</th><th scope="col" class="num">Room</th></tr></thead>'
        f'<tbody>{"".join(rows)}</tbody></table></div>'
        '<p class="note">The projection counts chapters 20 and 21 as built, over their allocations.</p>')


# ================================================================ A1: every channel at true size

CHANNELS = [
    ('ch-substack', 'Substack', 'Chapter 22, Rules 22.1 to 22.7', [
        ('20261128_Avatar-Ampersand-B-Charcoal-Tile-1080x1080.png', 'A22, the logo: B on the Charcoal tile, the one avatar every platform takes (Rule 23.1).'),
        ('20261128_Substack-Wordmark-3180x288.png', 'A23, the wordmark that takes the place of the publication’s typed name in Substack’s header.'),
        ('20261128_Substack-Email-Banner-1100x220.png', 'A25, the banner at the head of every email Substack sends.'),
        ('20261202_Substack-Post-First-Screen-1440x900.png', 'A26, a post’s first screen as a reader meets it at a 1,440 px window.'),
        ('20261128_Substack-Post-Chart-S28-1456x1309.png', 'A26, chart S28 as a still for a post, drawn at twice the 728 px column.'),
        ('20261128_Substack-Share-Image-1200x630.png', 'A27, the share image a feed shows beside a post’s link.'),
        ('20261202_Substack-Welcome-Page-1440x900.png', 'A28, the welcome page at a 1,440 px window.'),
        ('20261128_Substack-Welcome-Image-1360x630.png', 'A28, the welcome image.'),
    ]),
    ('ch-email', 'The working email', 'Chapter 22, Rules 22.8 to 22.11', None),
    ('ch-x', 'X', 'Chapter 23, Rules 23.4 and 23.5', [
        ('20261128_X-Header-1500x500.png', 'A30, X’s header.'),
        ('20261128_X-Post-Laws-By-Congress-1080x1350.png', 'A33, a one-figure card for X.'),
        ('20261128_X-Post-Take-It-Down-Act-1-Of-4-1080x1080.png', 'A35, the four-picture post, picture 1.'),
        ('20261128_X-Post-Take-It-Down-Act-2-Of-4-1080x1080.png', 'A35, picture 2.'),
        ('20261128_X-Post-Take-It-Down-Act-3-Of-4-1080x1080.png', 'A35, picture 3.'),
        ('20261128_X-Post-Take-It-Down-Act-4-Of-4-1080x1080.png', 'A35, picture 4.'),
    ]),
    ('ch-threads', 'Threads', 'Chapter 23, Rule 23.6', [
        ('20261128_Threads-Post-Minimum-Wage-1080x1350.png', 'A33, a one-figure card for Threads. Threads also posts the six carousel slides shown under Instagram.'),
    ]),
    ('ch-instagram', 'Instagram', 'Chapter 23, Rules 23.7 to 23.10', [
        ('20261128_Instagram-Post-Imprisonment-Rates-S95-1080x1350.png', 'A34, chart S95 as the chart kit’s social card, the portrait.'),
        ('20261128_Instagram-Post-Imprisonment-Rates-S95-Square-1080x1080.png', 'A34, the card’s square crop.'),
    ] + [(f'20261128_Carousel-Take-It-Down-Act-Slide-{k}-1080x1350.png', f'A35, the carousel, slide {k} of 6.') for k in range(1, 7)] + [
        ('20261128_Instagram-Story-Imprisonment-Rates-1080x1920.png', 'A36, the story that points to S95’s post.'),
    ]),
    ('ch-youtube', 'YouTube', 'Chapter 23, Rules 23.15 to 23.17', [
        ('20261201_YouTube-Banner-2560x1440.png', 'A39, the channel banner.'),
        ('20261201_YouTube-Channel-Page-1440x763.png', 'A39, the channel page as we drew it at a 1,440 px window.'),
        ('20261201_YouTube-Thumbnail-Which-Age-Groups-3840x2160.png', 'A39, the video’s thumbnail.'),
        ('20261201_YouTube-Shorts-Cover-Which-Age-Groups-2160x3840.png', 'A39, the Short’s cover.'),
        ('20261201_Avatar-Ampersand-B-Charcoal-Tile-800x800.png', 'A22, the avatar at YouTube’s 800 px.'),
    ]),
    ('ch-tiktok', 'TikTok', 'Chapter 23, Rules 23.18 to 23.20', [
        (f'20261201_TikTok-Photo-{k}-Of-5-Homeownership-Under-35-1080x1920.webp', f'A40, photo {k} of 5.') for k in range(1, 6)
    ]),
    ('ch-linkedin', 'LinkedIn', 'Chapter 23, Rules 23.21 to 23.24', [
        ('20261201_LinkedIn-Post-House-Campaign-Money-1080x1350.png', 'A33, a one-figure card for LinkedIn.'),
        ('20261201_LinkedIn-Company-Cover-1512x256.png', 'A41, the company page’s cover.'),
        ('20261201_LinkedIn-Personal-Cover-1584x396.png', 'A41, the founder’s personal cover.'),
        ('20261201_LinkedIn-Company-Page-1440x485.png', 'A41, the company page as we drew it at a 1,440 px window.'),
        ('20261201_LinkedIn-Personal-Profile-1440x555.png', 'A41, the founder’s profile as we drew it at a 1,440 px window.'),
        ('20261201_Avatar-Ampersand-B-Charcoal-Tile-400x400.png', 'A22, the avatar at LinkedIn’s 400 px.'),
        ('20261202_Share-Image-Business-Applications-S24-1200x630.png', 'A37, the chart page’s share image, which LinkedIn and X draw as the link card.'),
    ]),
    ('ch-video', 'The video frames, captions and transcript', 'Chapter 23, Rules 23.11 to 23.14', None),
    ('ch-document', 'A43, the LinkedIn document', 'Chapter 23, Rule 23.23', None),
]

VIDEO_FRAMES = [
    ('20261201_Video-Title-Frame-1920x1080.png', 'A38, the title frame, 0:00 to 0:03, landscape.'),
    ('20261201_Video-Frame-S04-Title-Safe-Width-1920x1080.png', 'A38, chart S04 at 0:08, landscape, across the graphics-safe width.'),
    ('20261201_Video-Host-Frame-Name-Plate-1920x1080.png', 'A38, the host with his name plate at 0:03, landscape.'),
    ('20261201_Video-End-Frame-1920x1080.png', 'A38, the end frame with the step, landscape.'),
    ('20261201_Video-Title-Frame-1080x1920.png', 'A38, the title frame, upright.'),
    ('20261201_Video-Frame-S04-Vertical-Whole-Source-Line-1080x1920.png', 'A38, chart S04 at 0:08, upright, version A: the whole source line on screen.'),
    ('20261201_Video-Frame-S04-Vertical-Short-Source-Line-1080x1920.png', 'A38, chart S04 at 0:08, upright, version B: the short source line (DR-350, board 2 only).'),
    ('20261201_Video-Host-Frame-Name-Plate-1080x1920.png', 'A38, the host with his name plate, upright.'),
    ('20261201_Video-End-Frame-1080x1920.png', 'A38, the end frame, upright.'),
]


def twin_of(f):
    t = re.sub(r'-(1920x1080|1080x1920)\.png$', r'-Safe-Areas-\1.png', f)
    return t if (EXP / t).exists() else None


def vtt_text(f):
    return (EXP / f).read_text()


def transcript_text():
    h = (EXP / '20261201_Video-S04-Transcript.html').read_text()
    body = re.sub(r'<(style|script|svg|head)\b.*?</\1>', ' ', h, flags=re.S)
    paras = [re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', p))).strip() for p in re.findall(r'<(?:p|h1|h2|li)\b[^>]*>(.*?)</(?:p|h1|h2|li)>', body, flags=re.S)]
    return [p for p in paras if p]


def sec_a1():
    toc = ''.join(f'<li><a href="#{cid}">{e(name)}</a></li>' for cid, name, _, _ in CHANNELS)
    heads = [h.replace("'", '’') for h in re.findall(r'^## (.+)$', I['readme'], flags=re.M)]   # typographic apostrophes, as board 1 set the specification rows
    readme = ''.join(f'<li>{e(h)}</li>' for h in heads)
    S = [
        '<section aria-labelledby="h-a1" id="x-a1"><h2 id="h-a1">A1. Chapters 22 and 23 as built</h2>'
        '<p>Every file the application kit exports for chapters 22 and 23, at true size: one pixel of the file to one pixel '
        'of the board, so a 1,080 px card shows 1,080 px wide on a desktop, and a phone fits it to the screen. A file wider '
        'than the board’s column shows at true size in a box that scrolls sideways, with a fitted view under it. Each video '
        'frame shows beside its safe-area twin, the same frame with the platforms’ zones drawn and numbered. Under each file: '
        'its name, its size, and what <code>check-dimensions.py</code> found against its platform row, run for this board: '
        f'{e(I["dims_summary"])}.</p>'
        '<div class="twocol toc2"><nav aria-label="The channels"><h3 id="h-channels">The channels</h3><ol>' + toc + '</ol></nav>'
        '<div class="readmebox"><h3 id="h-readme">The kit’s README, its contents</h3>'
        '<p>The sections of <code>work/build/app-kit/README.md</code>, with a recipe for each kind of application a producer makes:</p>'
        f'<ol class="readme">{readme}</ol></div></div>']
    for cid, name, rules, items in CHANNELS:
        S.append(f'<section class="chan" aria-labelledby="h-{cid}" id="{cid}"><h3 id="h-{cid}">{e(name)}</h3><p class="code">{e(rules)}</p>')
        if cid == 'ch-email':
            S.append(sec_email())
        elif cid == 'ch-video':
            S.append(sec_video())
        elif cid == 'ch-document':
            pages = pdf_pages(EXP / '20261201_LinkedIn-Document-Household-Income-By-Fifth-2025.pdf', 'now')
            pdf = EXP / '20261201_LinkedIn-Document-Household-Income-By-Fifth-2025.pdf'
            figs = []
            for k, pth in enumerate(pages, 1):
                fn, pw, ph = save_webp(pth, f'LinkedIn-Document-Page-{k}-Of-{len(pages)}-1080x1350')
                figs.append(fig(fn, pw, ph, f'A43’s page {k} of {len(pages)}. Its words, as the PDF holds them: {pdf_words(pdf, k)}',
                                f'Page {k} of {len(pages)}, {n(pw)} by {n(ph)} px.'))
            S.append('<p>The tagged PDF LinkedIn posts as a document: six pages of 810 by 1,012.5 points, which a screen draws at '
                     '1,080 by 1,350 px, the size LinkedIn’s row gives. Each is drawn here at 96 dots an inch, that size. '
                     f'{dims_line("20261201_LinkedIn-Document-Household-Income-By-Fifth-2025.pdf")}</p>')
            S.append(row(*figs))
        else:
            S.append(row(*[exp_fig(f, c) for f, c in items]))
        S.append('</section>')
    S.append(sec_mustfix())
    S.append(sec_rescore())
    S.append('</section>')
    return ''.join(S)


def sec_email():
    caps = I['caps']
    figs = []
    for w_ in (600, 375):
        for scheme in ('light', 'dark'):
            for img in ('on', 'off'):
                key = f'email-{w_}-{scheme}-images-{img}'
                m = caps.get(key, {})
                alt = (f'The working email at {w_} px in a {scheme} color scheme with images {img}: the date and a link to the '
                       'web version, the Charcoal masthead with Oath & Action, the lead story with chart S29, the last story with '
                       'the docket’s deadline in a Charcoal panel, the hinge divider and the ask, then the Charcoal footer with the '
                       'tagline and the lines the law asks for.' + (' Every image is refused, so each alt stands where its image stood.' if img == 'off' else ''))
                cap = (f'{w_} px, {scheme} color scheme, images {img}. {n(m.get("w", w_))} by {n(m.get("h", 0))} px; the page is '
                       f'{n(m.get("sw", w_))} px wide; smallest word {m.get("smallest", "?")} px; Helvetica in the email’s code, '
                       'drawn here in Liberation Sans.')
                figs.append(cap_fig(key, f'Email-Working-Issue-{w_}-{scheme.title()}-Images-{img.title()}', alt, cap))
    imgs = ['20261128_Email-Masthead-L3-564x96.png', '20261128_Email-Hinge-Divider-B-96x48.png', '20261128_Email-Hinge-Divider-B-Charcoal-96x48.png',
            '20261128_Email-Footer-Lockmark-48x48.png', '20261128_Email-Footer-Lockmark-Charcoal-48x48.png',
            '20261128_Email-Chart-S29-1104x1624.png', '20261128_Email-Chart-S29-Charcoal-1104x1624.png']
    alts = {'Masthead': 'The email’s masthead image: Oath & Action in Newsprint letters with a red ampersand, and the mark at its right, on Charcoal.',
            'Divider-B-96x48': 'The hinge divider: ampersand B in red on Newsprint, between two short rules.',
            'Divider-B-Charcoal': 'The hinge divider for a dark mail app: ampersand B in red on Charcoal.',
            'Lockmark-48x48': 'The footer’s mark, the lockmark, on Newsprint.', 'Lockmark-Charcoal': 'The footer’s mark on Charcoal.'}
    ifigs = []
    for f in imgs:
        a = export_alt(f)
        if not a:
            a = next((v for k, v in alts.items() if k in f), None)
        if not a and 'Chart-S29' in f:
            a = ('Chart S29 as the email’s image, ' + ('on Charcoal for a dark mail app' if 'Charcoal' in f else 'on Newsprint')
                 + ': an area chart of paid employees at newspaper publishers each March, with its title, its source line and its notes.')
        ifigs.append(exp_fig(f, 'An image of the working email, exported at twice the size the email draws it.', alt=a))
    plain_txt = (EXP / '20261128_Email-Working-Issue.txt').read_text()
    m6 = caps.get('email-600-light-images-on', {})
    return ('<p>The email file itself, <span class="fname">20261128_Email-Working-Issue.html</span>, opened in Chromium for this '
            'board at 600 and 375 px wide, in a light and a dark color scheme, with its images loaded and with every image '
            f'refused. {dims_line("20261128_Email-Working-Issue.html")}</p>'
            + row(*figs, cls='cmp emails') +
            '<h4>Its images, at the size each file holds</h4>' + row(*ifigs) +
            '<details class="txt"><summary>The plain-text part, every word in order (Rule 22.11)</summary>'
            f'<pre tabindex="0">{e(plain_txt)}</pre></details>')


def sec_video():
    S = ['<p>Each frame beside its safe-area twin. The frames are stills of a video not yet made, so its script is Illustrative; '
         'every figure in it is real and sourced.</p>']
    for f, c in VIDEO_FRAMES:
        t = twin_of(f)
        S.append(pair(exp_fig(f, c, plain_=True), *([exp_fig(t, 'Its safe-area twin.', plain_=True)] if t else []), name=plain(c).rstrip('.')))
    vtt = vtt_text('20261201_Video-S04-Captions-Vertical.vtt')
    paras = transcript_text()
    S.append('<h4>The caption files and the transcript</h4>'
             '<p>Four caption files, WebVTT and SRT for each cut; <code>check-dimensions.py</code> passes all four against their '
             'rows, <code>video.landscape</code> and <code>video.vertical_shared</code>. The upright cut’s WebVTT file, whole:</p>'
             f'<pre class="vtt" tabindex="0">{e(vtt)}</pre>'
             '<details class="txt"><summary>The transcript, every paragraph in order</summary>'
             + ''.join(f'<p>{e(p)}</p>' for p in paras) + '</details>')
    return ''.join(S)


MUSTFIX = [
    ('s-22-3-correct', 'CD-M1', 'Rule 22.3’s correct plate', 'the label “Substack’s standard ground” prints over the imported email’s words',
     'the label stands under the imported email’s last whole line'),
    ('s-22-7-correct', 'CD-M2', 'Rule 22.7’s correct plate', 'the landscape crop and its line are cut by the view’s edge',
     'both crops and their lines show whole'),
    ('s-22-10-correct', 'CD-M3', 'Rule 22.10’s correct plate', 'the crop cuts the hinge divider’s B', 'the crop starts clear of the divider'),
    ('s-22-6-failure', 'CD-M8', 'Rule 22.6’s failure plate', 'it draws a line from a formula above S28’s real source line',
     'it draws the chart kit’s S28 at the 728 px column'),
    ('s-23-9-failure', 'CD-M8', 'Rule 23.9’s failure plate', 'its dots come from a formula in place of S95’s figures', 'it draws S19, the page chart of S95’s figures'),
    ('s-23-19-failure', 'CD-M8', 'Rule 23.19’s failure plate', 'it draws invented bars for S20, a slope chart', 'it draws S20 from the chart kit at 722 px'),
    ('s-23-13-failure', 'CD-M8', 'Rule 23.13’s failure plate', 'a gray box stands for S04', 'it draws S04 from the chart kit without its source line'),
]


def sec_mustfix():
    S = ['<section aria-labelledby="h-mustfix" id="mustfix"><h3 id="h-mustfix">Each Must fix that touched a correct plate or a file, before and after</h3>'
         '<p>Before: chat 14’s page of record (commit 195d7506) and its exports, built again in scratch from <code>git archive</code>. '
         'After: the page of record and today’s exports. Each plate at 1440 px, as the guide draws it, the two side by side in a '
         'row that scrolls sideways.</p>']
    for sid, code, plate, was, now in MUSTFIX:
        S.append(f'<h4>{e(code)}: {e(plate)}</h4><p>Before the fix pass, {e(was)}; after it, {e(now)}.</p>')
        ab, an = I['plate_alts']['before'].get(sid, ''), I['plate_alts']['now'].get(sid, '')
        S.append(pair(
            cap_fig(f'plate-before-{sid}', f'Plate-{sid}-Before', f'{plate} before the fix pass: {was}. {ab}', f'{labels("Before")}Chat 14’s page.', plain_=True),
            cap_fig(f'plate-now-{sid}', f'Plate-{sid}-After', f'{plate} after the fix pass: {now}. {an}', f'{labels("After")}The page of record.', plain_=True),
            name=f'{plate}, before and after'))
        if sid == 's-22-3-correct':
            S.append('<p>The imported email’s 375 px view around the label, at true size, before and after:</p>' + pair(
                cap_fig('crop223-before', 'Plate-s-22-3-Imported-375-Label-Before', 'The imported welcome email at 375 px on chat 14’s page, around the label “Substack’s standard ground”, which prints across a line of the email’s words.',
                        f'{labels("Before")}The label over a line of words.', plain_=True),
                cap_fig('crop223-now', 'Plate-s-22-3-Imported-375-Label-After', 'The same view on the page of record: the email’s words end at a whole line, and the label “Substack’s standard ground” stands under it on its own ground.',
                        f'{labels("After")}The label under the last whole line.', plain_=True),
                name='Rule 22.3’s 375 px view around the label'))
    for f, code, what, was in (('20261128_X-Post-Take-It-Down-Act-4-Of-4-1080x1080.png', 'CD-M5',
                                'A35’s fourth square: “Public Law 119-12.” now stays whole on one line.',
                                'A35’s fourth square before the fix pass: “Public Law 119-12.” breaks across two lines. '),
                               ('20261201_TikTok-Photo-2-Of-5-Homeownership-Under-35-1080x1920.webp', 'CD-M6',
                                'A40’s photo 2: the record line now clears S20’s axis rules and keeps 25 px above “2 of 5”.',
                                'A40’s photo 2 before the fix pass: its record line sits close under S20’s axis rules. ')):
        S.append(f'<h4>{e(code)}: {e(what.split(":")[0])}</h4><p>{e(what)}</p>')
        S.append(pair(exp_fig(f, '', before=True, alt=was + (before_alt(f) or ''), plain_=True), exp_fig(f, '', tag=['After'], plain_=True),
                      name=f'{what.split(":")[0]}, before and after'))
    S.append('</section>')
    return ''.join(S)


def sec_rescore():
    rs = I['rescore']
    first = {it['key']: it for it in I['first'].get('items', [])}
    crit = [('craft', 'Craft'), ('clarity', 'Clarity'), ('brand_fidelity', 'Brand'), ('usefulness', 'Useful'),
            ('evidence_honesty', 'Evidence'), ('accessibility', 'Access')]
    rows = []
    for it in rs['items']:
        sc = it['scores']
        f = first.get(it['key'], {}).get('scores', {})
        low = [h for k, h in crit if f.get(k, 5) < 4]
        cells = ''.join(f'<td class="num" data-k="{h}">{sc[k]}</td>' for k, h in crit)
        rows.append(f'<tr><th scope="row">{e(it["key"])}<span class="iname">{e(it["name"])}</span></th>{cells}'
                    f'<td data-k="First pass">{e(", ".join(low) + " at 3" if low else "Passed")}</td></tr>')
    th = ''.join(f'<th scope="col" class="num">{h}</th>' for _, h in crit)
    sp = rs['second_pass']['items']
    return ('<section aria-labelledby="h-rescore" id="rescore"><h3 id="h-rescore">The creative director’s rescore</h3>'
            '<p>Each item scored from 1 to 5 on six criteria; an item ships at 4 or more on all six. Three items passed at the '
            'first pass, 11 after the fix pass, and all 14 after DR-191’s short second pass, which lifted '
            f'{listed(sorted(sp))} from 3 to 4 on craft. C stands for chapter, then its number and its group of rules; AK2 '
            'is the application kit’s exports A22 to A43.</p>'
            f'<div class="tablewrap"><table class="scores"><thead><tr><th scope="col">Item</th>{th}<th scope="col">First pass</th></tr></thead>'
            f'<tbody>{"".join(rows)}</tbody></table></div>'
            '<p>The creative director’s verdict, from the rescore: “' + e(re.sub(r'^Yes\.\s*', '', rs['chapters_22_23_finished'])) + '”</p></section>')


# ================================================================ the items' pictures, A2 to C1

def art(did, title, body):
    return (f'<article class="xitem" id="x-{did.lower()}" aria-labelledby="h-x-{did.lower()}"><h3 id="h-x-{did.lower()}">{e(did)}. {e(title)}</h3>'
            + body + f'<p class="back"><a href="#d-{did.lower()}">Back to item {did}</a></p></article>')


def sketch_note():
    return f'<p class="sketchnote">{labels("Studio sketch", hidden=True)}{e(SKETCH)}</p>'   # the chip is heard once, in the sentence (row 42)


def quote(t, cls='w'):
    return f'<blockquote class="{cls}"><p>{t}</p></blockquote>'


def phone(src, name, reply_bar=False):
    """A 1,080 by 1,920 frame at a 390 px phone's true scale, drawn at twice for detail (780 px, shown 390 CSS px wide).
    With reply_bar, the story sits in Instagram's viewer on an 844 px tall screen, its reply bar drawn as boxes (our estimate)."""
    im = Image.open(src).convert('RGB')
    fw, fh = 780, round(1920 * 780 / 1080)
    fr = im.resize((fw, fh), Image.LANCZOS)
    if not reply_bar:
        return save_img(fr, name)
    H = 844 * 2
    c = Image.new('RGB', (780, H), (0, 0, 0))
    top = 96                                  # the status bar, 48 px, our estimate
    c.paste(fr, (0, top))
    d = ImageDraw.Draw(c)
    y0 = top + fh + 24                         # the reply bar: a message field and two buttons, each an outlined box
    d.rounded_rectangle((32, y0, 560, y0 + 88), radius=44, outline=(220, 217, 210), width=3)
    for x in (600, 690):
        d.rounded_rectangle((x, y0 + 8, x + 72, y0 + 80), radius=12, outline=(220, 217, 210), width=3)
    return save_img(c, name)


def dashed_box(d, box, dash=16, gap=10, w=4):
    """A dashed edge in Charcoal with a Newsprint twin inside it, so it shows on a light or a dark ground."""
    x0, y0, x1, y1 = box
    for inset, col in ((0, (18, 18, 18)), (w, (220, 217, 210))):
        a0, b0, a1, b1 = x0 + inset, y0 + inset, x1 - inset, y1 - inset
        for t in range(a0, a1, dash + gap):
            d.line((t, b0, min(t + dash, a1), b0), fill=col, width=w)
            d.line((t, b1, min(t + dash, a1), b1), fill=col, width=w)
        for t in range(b0, b1, dash + gap):
            d.line((a0, t, a0, min(t + dash, b1)), fill=col, width=w)
            d.line((a1, t, a1, min(t + dash, b1)), fill=col, width=w)


def shared_zone(src, name):
    """A frame with the four platforms' shared zone drawn over it: the dashed safe area (x 120 to 888, y 288 to 1,248) and
    TikTok's buttons (x 780 to 960 from y 840) hatched, as chapter 23's overlays draw them (the board's own drawing)."""
    im = Image.open(src).convert('RGB')
    d = ImageDraw.Draw(im)
    dashed_box(d, (120, 288, 888, 1248))
    hatch = Image.new('RGBA', im.size, (0, 0, 0, 0))
    hd = ImageDraw.Draw(hatch)
    for k in range(-420, 180, 16):
        hd.line((780 + k, 840, 780 + k + 420, 1260), fill=(18, 18, 18, 110), width=5)
    mask = Image.new('L', im.size, 0)
    ImageDraw.Draw(mask).rectangle((780, 840, 960, 1260), fill=255)
    im.paste(Image.alpha_composite(im.convert('RGBA'), hatch).convert('RGB'), (0, 0), mask)
    d = ImageDraw.Draw(im)
    d.rectangle((780, 840, 960, 1260), outline=(18, 18, 18), width=3)
    return save_img(im, name)


def b1_cap():
    """CB-M5: what Rule 16.10's plate would need, from the sketch's own measure."""
    m = I['caps'].get('b1-1610-edit') or {}
    if not isinstance(m, dict) or 'to_h' not in m:
        return 'The plate with the editor’s rows.'
    return (f'The plate with the editor’s rows, set in the plate’s own weights. The step’s label keeps its {n(round(m["size"]))} px and runs to '
            f'{num(m["lines"])} lines, so the 0:50 cell grows from {m["from_h"]} to {m["to_h"]} px tall, past the 16:9 its other frames '
            'keep; set inside the 16:9 cell, the label would fall to 12.5 px, under the 13 px floor. The plate would need that taller '
            'cell, or the label alone on the frame with its date under it.')


def sec_items():
    S = []
    PDF = '20261201_LinkedIn-Document-Household-Income-By-Fifth-2025.pdf'
    # ---- A2
    cards = [('20261128_X-Post-Laws-By-Congress-1080x1350.png', 'A33, X’s card'), ('20261128_Threads-Post-Minimum-Wage-1080x1350.png', 'A33, Threads’ card'),
             ('20261201_LinkedIn-Post-House-Campaign-Money-1080x1350.png', 'A33, LinkedIn’s card'), ('20261128_Carousel-Take-It-Down-Act-Slide-1-1080x1350.png', 'A35, slide 1'),
             ('20261128_Instagram-Story-Imprisonment-Rates-1080x1920.png', 'A36, the story'), ('20261128_Substack-Share-Image-1200x630.png', 'A27, Substack’s share image')]
    body = ['<p>Each card as chat 14 exported it, with its hinge headline and B, beside the same card after CE1, both at true size in a row '
            'that scrolls sideways. The befores come from chat 14’s tree (commit 195d7506), built again in scratch, with the alts its '
            'manifest gave them.</p>']
    for f, what in cards:
        body.append(f'<h4>{e(what)}</h4>' + pair(exp_fig(f, '', before=True, plain_=True), exp_fig(f, '', tag=['After, the plain headline'], plain_=True),
                                                 name=f'{what}, before and after'))
    pb, pn = pdf_pages(BEFORE_EXP / PDF, 'before')[0], pdf_pages(EXP / PDF, 'now')[0]
    fb, bw, bh = save_webp(pb, 'LinkedIn-Document-Page-1-Of-6-Before')
    fa, aw, ah = save_webp(pn, 'LinkedIn-Document-Page-1-Of-6-1080x1350')
    body.append('<h4>A43, the document’s page 1</h4>' + pair(
        fig(fb, bw, bh, 'A43’s page 1 as chat 14 exported it: Explainer · Household income. The hinge headline “The top fifth & the bottom fifth.” '
            'with ampersand B in red. Finding · Documented: a Census Bureau survey. The highest-income fifth of households received 51.6 percent '
            'of all household income in 2025, and the lowest fifth received 3.0 percent. Record: Census Bureau, American Community Survey, 2025. 1 of 6.',
            labels('Before, chat 14’s file') + f'Page 1, {n(bw)} by {n(bh)} px, at 96 dots an inch.'),
        fig(fa, aw, ah, 'A43’s page 1 today. Its words, as the PDF holds them: ' + pdf_words(EXP / PDF, 1),
            labels('After, the plain headline') + f'Page 1, {n(aw)} by {n(ah)} px, at 96 dots an inch.'), name='A43’s page 1, before and after'))
    S.append(art('A2', 'Every social card takes a plain headline', ''.join(body)))
    # ---- A3
    A, B = kit_words('1080-s04-whole') or {}, kit_words('1080-s04-short') or {}
    fa_, wa, ha = phone(EXP / '20261201_Video-Frame-S04-Vertical-Whole-Source-Line-1080x1920.png', 'A3-Version-A-On-A-390-Px-Phone')
    fb_, wb, hb = phone(EXP / '20261201_Video-Frame-S04-Vertical-Short-Source-Line-1080x1920.png', 'A3-Version-B-On-A-390-Px-Phone')
    alt_a = export_alt('20261201_Video-Frame-S04-Vertical-Whole-Source-Line-1080x1920.png')
    alt_b = export_alt('20261201_Video-Frame-S04-Vertical-Short-Source-Line-1080x1920.png')
    meas = lambda X: (f'Smallest words on the phone: S04’s {phone_px(X.get("chart", 0))} px, the source line '
                      f'{phone_px(X.get("source", 0))} px, the captions {phone_px(X.get("captions", 0))} px, from the kit’s own word '
                      f'list ({X.get("chart", 0)}, {X.get("source", 0)} and {X.get("captions", 0)} px in the 1,080 px file).')
    vtt = vtt_text('20261201_Video-S04-Captions-Vertical.vtt')
    keep = [b for b in vtt.split('\n\n') if not re.match(r'^(\d\d):(\d\d):(\d\d)', b) or int(b[3:5]) * 60 + int(b[6:8]) < 46]
    body = ['<p>Both upright frames at a 390 px phone’s true scale: 390 px wide on this board, as a phone draws a 1,080 px frame. '
            'The kit drew both; its run in scratch matched both exports byte for byte, so its word list gives the sizes.</p>',
            row(fig(fa_, 390, round(ha / 2), alt_a, labels('Version A') + 'The whole source line on screen. ' + meas(A), cls='phonefig'),
                fig(fb_, 390, round(hb / 2), alt_b, labels('Version B', 'Recommended') + 'The short source line on screen. ' + meas(B), cls='phonefig')),
            '<h4>Version B’s caption file, beside AL-73’s three options</h4>'
            '<p>The upright cut’s caption file, which both versions share, 0:00 to 0:46: the voice names the source at 0:40, and '
            'S04’s whole line is in no cue, so a viewer who reads captions alone never meets it. AL-73 gives three ways to carry it:</p>'
            f'<pre class="vtt" tabindex="0">{e(chr(10).join([""]) + (chr(10) * 2).join(keep).rstrip())}</pre>'
            '<ol class="opts"><li><strong>The description and the transcript, with the chart’s page</strong>, and the source '
            'spoken (the recommendation).</li><li><strong>A note inside the caption file</strong> (a WebVTT NOTE), which players '
            'leave off the screen.</li><li><strong>The voice reads the whole line</strong>, about 25 seconds more, so the caption '
            'file carries it too.</li></ol>'
            '<h4>The line under version B’s upright frame (W8)</h4>'
            f'<p>The register’s draft read: “{e(W8_DRAFT)}” The editor’s line, with the recommendation:</p>' + quote(w('W8')) +
            '<p>With AL-73’s other options, its second sentence becomes one of these:</p>' + quote(e(W['W8_voice'])) + quote(e(W['W8_note'])) +
            '<p>Choosing version B also changes Rule 23.13’s rule sentence (“Set the chart’s whole source line under it for as '
            'long as the chart shows”) and its “Source line” row, which need words for the upright frame; the editor writes them '
            'once you choose.</p>']
    S.append(art('A3', 'S04 on a phone: version A or version B', ''.join(body)))
    # ---- A4
    story = EXP / '20261128_Instagram-Story-Imprisonment-Rates-1080x1920.png'
    prop = P351 / '20261201_Instagram-Story-S95-Card-Proposal-1080x1920.png'
    f1, w1_, h1 = phone(story, 'A4-Story-Today-In-Instagram-390', reply_bar=True)
    f2, w2_, h2 = phone(prop, 'A4-Story-Proposal-In-Instagram-390', reply_bar=True)
    reply = (' Under it, Instagram’s reply bar drawn as outlined boxes, a message field and two buttons, on the viewer’s black '
             'ground; their places are our estimate.')
    body = ['<p>Both stories in Instagram’s viewer on a 390 by 844 px phone, at its true scale.</p>',
            row(fig(f1, 390, 844, 'Today’s story, A36, in a phone: ' + (export_alt(story.name) or '') + reply,
                    labels('Today, A36', 'Recommended') + 'The figures in words; the post carries the chart.', cls='phonefig'),
                fig(f2, 390, 844, 'The proposal in a phone: the chart kit’s S95 card cropped to 1,072 by 1,107 px, placed at x 4, y 205 '
                    'in the story, its dot plot, title and source line running near the story’s edges, with the sign-off under it.' + reply,
                    labels('The proposal (DR-351)') + 'S95’s card in the story; its words run to the 65 px side zones.', cls='phonefig')),
            '<p><strong>Instagram takes no alt text on a story</strong> (AL-45a), so every word on either version must also sit in '
            'S95’s post words and alt. Today’s story beside the proposal at true size, then the proposal with its safe areas, as chat 14 drew it:</p>',
            pair(exp_fig(story.name, 'Today’s story, A36.', tag=['Today'], plain_=True),
                 fig(save_webp(prop, 'Instagram-Story-S95-Card-Proposal-1080x1920')[0], 1080, 1920,
                     'The proposal at true size: the chart kit’s S95 card cropped to 1,072 by 1,107 px in the 1,080 by 1,920 px story.',
                     labels('The proposal') + '<span class="fname">20261201_Instagram-Story-S95-Card-Proposal-1080x1920.png</span>, chat 14’s drawing for DR-351.'),
                 fig(save_webp(P351 / '20261201_Instagram-Story-S95-Card-Proposal-Safe-Areas-1080x1920.png', 'Instagram-Story-S95-Card-Proposal-Safe-Areas-1080x1920')[0], 1080, 1920,
                     'The proposal with Meta’s safe zones drawn: 269 px at the top, 672 px at the foot and 65 px at each side; the card’s words reach the side zones.',
                     'Its safe areas: Meta’s zones at the top, the foot and each side.'), name='Today’s story and the proposal')]
    S.append(art('A4', 'S95’s story crop beside today’s story', ''.join(body)))
    # ---- A5
    welcome = next((t for t in re.findall(r'Our work follows four pillars[^“”"]*', json.dumps(I['w22']['A28'], ensure_ascii=False))), '')
    S.append(art('A5', 'What the welcome promises', '<p>The pillars paragraph of both welcome emails, as chapter 22 prints it:</p>'
                 + quote(e(welcome.strip())) + '<p>The emails name no schedule. Once you set one at relaunch, a line on how often an '
                 'issue comes goes after this paragraph (ED2-NF4).</p>'))
    # ---- A6
    card = EXP / '20261128_Instagram-Post-Imprisonment-Rates-S95-1080x1350.png'
    im = Image.open(card).convert('RGB')
    marked = im.copy()
    dashed_box(ImageDraw.Draw(marked), (34, 0, 1046, 1349))
    f1, a1, b1 = save_img(marked, 'A6-S95-Card-4x5-With-The-3x4-Cut')
    f2, a2, b2 = save_img(im.crop((34, 0, 1046, 1350)), 'A6-S95-Card-The-3x4-Cut-1012x1350')
    S.append(art('A6', 'Instagram’s 3:4 posts beside our 4:5', sketch_note() + pair(
        fig(f1, a1, b1, 'S95’s card at 1,080 by 1,350 px with a dashed box over its centered 1,012 by 1,350 px, the 3:4 cut Instagram’s grid is reported to take. ' + (export_alt(card.name) or ''),
            labels('Ours, 4:5') + '1,080 by 1,350 px, with the grid’s 3:4 cut dashed.'),
        fig(f2, a2, b2, 'The same card cut to 3:4, 1,012 by 1,350 px: every word stays whole, and 34 px of the card’s ground goes at each side.',
            labels('The 3:4 cut', 'Studio sketch') + '1,012 by 1,350 px: what the grid shows.'), name='Our 4:5 card and its 3:4 cut')
        + '<p>A 3:4 card would be 1,080 by 1,440 px, 90 px taller, and would need the approved card layout and S95’s crops redrawn (DR-268).</p>'))
    # ---- A7
    S.append(art('A7', 'The email’s type', '<p>The working email in A1 sets every word in Helvetica, which this machine’s font settings '
                 'send to Liberation Sans, a font with Arial’s widths; the masthead is an image of our wordmark and mark. '
                 '<a href="#ch-email">See the email at 600 and 375 px</a>.</p>'))
    # ---- A8
    body = ['<p>Rule 22.1’s 1440 px header frame, shown at 50 percent, today and as a sketch with its note as a line under the frame. '
            'Both at the size the guide draws them on a 1440 px screen.</p>', sketch_note(),
            pair(cap_fig('a8-frame-today', 'A8-Rule-22-1-Header-Frame-Today', 'Rule 22.1’s 1440 px header frame shown at 50 percent: the Charcoal bar with the wordmark and Substack’s buttons as a box, Substack’s navigation as a box, and inside the frame, at about 6 px, the note: The wordmark 24 px tall, the size we set, in a bar 76 px tall: Substack’s bar runs the wordmark size plus 52 px, measured on two live Classic publications, November 28, 2026',
                         'The note inside the frame prints at about 6 px.', dpr=2, tag=['Today'], plain_=True),
                 cap_fig('a8-frame-sketch', 'A8-Rule-22-1-Header-Frame-Sketch', 'The same frame with the note taken out of it, and under the frame, at the text size, the line: ' + W['W3_example'],
                         'The note as a line under the frame, in the legend’s type.', dpr=2, tag=['Proposed', 'Studio sketch'], plain_=True), name='Rule 22.1’s header frame, today and the sketch'),
            '<h4>The form, in the editor’s words (W3)</h4>' + quote(w('W3')) + '<p>The worked example, under the frame above:</p>' + quote(w('W3_example')),
            '<p class="note">The same change reaches the notes in <code>s-22-opener</code>, <code>s-22-1</code>, <code>s-22-3</code>, '
            '<code>s-22-4</code>, <code>s-23-15</code> and <code>s-23-21</code>, in the apply pass.</p>']
    S.append(art('A8', 'Measure notes as legend lines', ''.join(body)))
    # ---- A9
    S.append(art('A9', 'Content files for the carousel and the Substack still', '<p>The kit’s README lists a recipe for each kind of '
                 'application (<a href="#h-readme">its contents</a>); its sections “A chart still for a post” and “A photo carousel” '
                 'send a producer to the engineer for another chart today.</p>'))
    # ---- B1
    land = ['20261201_Video-Title-Frame-1920x1080.png', '20261201_Video-Host-Frame-Name-Plate-1920x1080.png', '20261201_Video-End-Frame-1920x1080.png']
    ctab = ''.join(f'<tr><td class="num" data-k="Start, s">{a:.1f}</td><td class="num" data-k="End, s">{b:.1f}</td><th scope="row">{e(t)}</th>'
                   f'<td class="num" data-k="Characters">{c}</td><td class="num" data-k="Characters a second">{r}</td></tr>' for a, b, t, c, r in W['W1_cues'])
    body = ['<h4>Chapter 16’s storyboard, today and with B1’s rows</h4><p>Rule 16.10’s plate today: the title frame, the host at 0:02, '
            'the chart, and an undated registration step at 0:50. The sketch takes A38’s opening and ending in the editor’s rows: the '
            'host at 0:03 with A38’s host line, the dated step at 0:50 with W1, and the caption’s new sentence.</p>', sketch_note(),
            pair(cap_fig('ch16-s-16-10-correct', 'B1-Rule-16-10-Storyboard', 'Rule 16.10’s correct plate as the guide draws it: a storyboard for a one-minute video on chart S04, with the question in the first two seconds, the host at 0:02, the chart’s frames at 0:08 and 0:30, and the step “Check your registration” at 0:50.',
                         'Rule 16.10’s plate at 1440 px.', dpr=2, tag=['Chapter 16 today'], plain_=True),
                 cap_fig('b1-1610-sketch', 'B1-Rule-16-10-Storyboard-Sketch', 'The same plate with B1’s rows: the host at 0:03 saying “The Census Bureau asks a sample of citizens whether they voted after each federal election.”, the step at 0:50 in a red box reading “Comment on the American Community Survey by January 4, 2027.” in five lines, its cell grown taller than the other frames to hold it, with W1 spoken under it, and the caption: ' + W['W1_16_caption'],
                         b1_cap(), dpr=2, tag=['Proposed', 'Studio sketch'], plain_=True), name='Rule 16.10’s plate, today and with B1’s rows'),
            '<h4>A38’s opening and ending, chapter 23</h4><p>The title frame holds 0:00 to 0:03 with its question spoken, the host comes '
            'in at 0:03, and the video ends on the dated step.</p>',
            *[exp_fig(f, c) for f, c in zip(land, ['The opening: the title frame, 0:00 to 0:03.', 'The host at 0:03, with his name plate.', 'The ending: the dated step, 0:59 to 1:05.'])],
            '<h4>The voice line at 0:50 to 0:58 (W1)</h4>'
            '<p>W1 plays over A38’s host frame from 0:50 to 0:58; the end frame keeps its own cues. Spoken as one run:</p>' + quote(w('W1')) +
            f'<p>Today’s six cues: “{e(W["W1_today"])}” W1’s six cues each set in one line of 34 characters or fewer and run at 20 '
            'characters a second or fewer; the editor’s script, which applies the renderer’s cue rules, found 0 faults in all 35 cues '
            'with W1 in place:</p>'
            '<div class="tablewrap"><table class="narrow stack"><thead><tr><th scope="col" class="num">Start, s</th><th scope="col" class="num">End, s</th>'
            '<th scope="col">Cue</th><th scope="col" class="num">Characters</th><th scope="col" class="num">Characters a second</th></tr></thead>'
            f'<tbody>{ctab}</tbody></table></div>', sketch_note(),
            pair(cap_fig('w1-1920-host-sketch', 'B1-A38-Host-Frame-0-50-W1-Sketch-1920x1080', f'A38’s landscape host frame at 0:50: the placeholder for Dustin Cathcart on camera, the L8 monogram at the top right, and the caption “{W["W1_first"]}” on a Charcoal band at the foot.',
                         'The host frame at 0:50, 1,920 by 1,080 px, with W1’s first cue as its caption. The name plate shows once, at 0:03 (Rule 23.14), so this frame draws none.', tag=['Proposed', 'Studio sketch'], plain_=True),
                 cap_fig('w1-1080-host-sketch', 'B1-A38-Host-Frame-0-50-W1-Sketch-1080x1920', f'A38’s upright host frame at 0:50 with the caption “{W["W1_first"]}”.',
                         'The upright host frame at 0:50, 1,080 by 1,920 px.', tag=['Proposed', 'Studio sketch'], plain_=True), name='A38’s host frame at 0:50 with W1')]
    S.append(art('B1', 'The video’s opening and its ending', ''.join(body)))
    # ---- B2
    a21v = EXP / '20261124_Video-Frame-S04-Vertical-1080x1920.png'
    skv = KIT_EXP / f'{DAY}_Video-Frame-S04-Vertical-Shared-Zone-Sketch-1080x1920.png'
    kl = I['caps'].get('keys-legend', {}).get('words') or []
    legend_txt = (f'1 The safe area: {kl[1]} from the top, {kl[2]} from the foot and {kl[0]} from each side, from {" ".join(kl[3:6])}. 2 {kl[6]}.'
                  if len(kl) >= 7 else '')
    body = ['<h4>DD14-NF1 with EQ14-2: numbered keys and a legend on Rule 16.11’s plate</h4>'
            '<p>Rule 16.11’s correct plate as the guide draws it, at 1440 px, and the sketch: each hand-sized label becomes a numeral '
            'clear of every word, and its words move to a legend under the frame, as chapter 23’s frames draw them.</p>', sketch_note(),
            pair(cap_fig('keys-today', 'B2-Rule-16-11-Overlay-Today', 'A21’s upright frame in Rule 16.11’s plate with its safe areas on: chart S04, its source line and captions on a Charcoal band, a dashed safe area labeled 120 px, 269 px and 672 px, a hatched box labeled TikTok’s buttons, and the labels TikTok’s and Instagram’s ad guides, retrieved November 21, 2026, in capitals, the largest words in the frame.',
                         'The labels sized by hand, in capitals.', dpr=2, tag=['Chapter 16 today'], plain_=True),
                 cap_fig('keys-sketch', 'B2-Rule-16-11-Overlay-Keys-Sketch', 'The same frame with two numerals in place of the labels, 1 above the dashed safe area and 2 on the hatched box, and under the frame a legend: ' + legend_txt,
                         'Numbered keys and a legend under the frame.', dpr=2, tag=['Proposed', 'Studio sketch'], plain_=True), name='Rule 16.11’s overlay, today and with keys'),
            '<h4>DL14-NF1: A21’s storyboard with S04 at scale 2.4</h4><p>Today S04 draws 452 layout px wide at scale 2, ending at x 1,000 of '
            '1,920. The sketch is drawn by the application kit in a scratch copy, from a copy of A21’s content file with A38’s chart '
            'settings: scale 2.4, S04 720 layout px wide from x 96 to 1,824, the whole source line at 680 layout px. The two sit side by '
            'side at true size in a row that scrolls sideways.</p>',
            pair(exp_fig('20261124_Video-Frame-S04-Storyboard-0-08-1920x1080.png', 'A21’s storyboard frame at 0:08 today.', tag=['Chapter 16 today'], plain_=True),
                 kit_fig(f'{DAY}_Video-Frame-S04-Storyboard-0-08-Scale-2-4-Sketch-1920x1080.png', 'B2-A21-Storyboard-0-08-Scale-2-4-Sketch-1920x1080',
                         'A21’s storyboard frame at 0:08 redrawn at scale 2.4: chart S04 across the frame from x 96 to 1,824, its whole source line under it in four lines, and the captions Citizens 18 to 24 reported voting at 47.7 percent, down 3.7 points on a Charcoal band at the foot.',
                         'Drawn by the application kit in scratch; 0 faults in its checks.', plain_=True), name='A21’s storyboard frame, today and at scale 2.4'),
            '<h4>AL14-1 with RL14-2: A21’s upright frame under the shared zone</h4><p>The four platforms’ shared zone drawn over each '
            'frame by this board: the dashed safe area from x 120 to 888 and y 288 to 1,248, and TikTok’s buttons hatched, x 780 to 960 '
            'from y 840. Today S04’s right-hand labels end at x 960, past the zone’s right edge at 888. The sketch is A21’s frame drawn by '
            'the kit on the shared row, <code>video.vertical_shared</code>, with S04 at A38’s 408 layout px from y 288.</p>', sketch_note()]
    if a21v.exists() and skv.exists():
        fa, aw, ah = shared_zone(a21v, 'B2-A21-Vertical-Today-Under-The-Shared-Zone')
        fb, bw2, bh2 = shared_zone(skv, 'B2-A21-Vertical-Shared-Zone-Sketch')
        body.append(pair(fig(fa, aw, ah, 'A21’s upright frame today, 1,080 by 1,920 px, with the shared zone drawn over it: S04’s right-hand labels Down 3.7 points, Down 2.4 points, Too close to call (−1.0) and No clear change (+0.2) end at x 960, past the dashed edge at x 888, and the chart starts at y 269, above the edge at 288.',
                             labels('Chapter 16 today') + 'A21’s frame, with the shared zone drawn by this board.'),
                         fig(fb, bw2, bh2, 'The sketch, 1,080 by 1,920 px: S04 drawn 765 px wide from x 120, its labels ending inside the dashed edge at 888, the chart from y 288, and the band with the whole source line and the captions under it, clear of the hatched buttons.',
                             labels('Proposed', 'Studio sketch') + 'Drawn by the kit in scratch on the shared row; 0 faults in its checks.'), name='A21’s upright frame under the shared zone'))
    else:
        body.append(slot('The scratch kit’s upright frame on the shared zone.'))
    S.append(art('B2', 'Chapter 16’s video frames', ''.join(body)))
    # ---- B3 (CB-M1): L8 at the shared safe area's top right on every upright frame kind, and its landscape place
    meas = json.loads((BB / 'l8-measures.json').read_text()) if (BB / 'l8-measures.json').exists() else {}
    up = [('20261201_Video-Title-Frame-1080x1920.png', 'Video-Title-Frame-L8-Sketch-1080x1920.png', 'A38 1080-title', 'A38’s upright title frame',
           'L8 meets nothing; the question starts far below, its foot at y 912.'),
          ('20261201_Video-Frame-S04-Vertical-Whole-Source-Line-1080x1920.png', 'Video-Frame-S04-Vertical-Whole-Source-Line-L8-Sketch-1080x1920.png', 'A38 1080-s04-whole',
           'A38’s upright chart frame, version A', 'L8 sits on S04’s “80%”, whose ink runs x 807 to 856, y 303 to 320.'),
          ('20261201_Video-Frame-S04-Vertical-Short-Source-Line-1080x1920.png', 'Video-Frame-S04-Vertical-Short-Source-Line-L8-Sketch-1080x1920.png', 'A38 1080-s04-short',
           'A38’s upright chart frame, version B', 'L8 stands 47 px past S04’s top row, which ends at x 745, and reads as one more label on it.'),
          ('20261201_Video-Host-Frame-Name-Plate-1080x1920.png', 'Video-Host-Frame-Name-Plate-L8-Sketch-1080x1920.png', 'A38 1080-host', 'A38’s upright host frame',
           'L8 meets no word within 24 px.'),
          ('20261201_Video-End-Frame-1080x1920.png', 'Video-End-Frame-L8-Sketch-1080x1920.png', 'A38 1080-end', 'A38’s upright end frame',
           'L8 meets no word within 24 px; the step’s lines end left of x 780.')]
    body = ['<p>The kit drew L8 at the shared safe area’s top right, x 792 to 888 from y 288, on every upright frame kind, from copies '
            'of A38’s and A21’s content files in a scratch copy. Each pair shows the frame’s top right, x 540 to 1,080 and y 0 to 960, at '
            'true size, today beside the sketch; the whole frames are in A1. What L8 meets comes from the kit’s own word list and, for ink that is not a '
            'word, from the files by script.</p>', sketch_note()]
    for today, sk, key, name, said in up:
        skp = BB / 'kit-exports-l8' / f'{DAY}_{sk}'
        if not skp.exists():
            body.append(slot(f'The scratch kit’s {e(name)} with L8 inside the safe area.'))
            continue
        c1 = save_webp(EXP / today, f'B3-{stem(today)}-Top-Today', crop=(540, 0, 1080, 960))
        c2 = save_webp(skp, f'B3-{Path(sk).stem}-Top', crop=(540, 0, 1080, 960))
        flt = meas.get(key, {}).get('faults', [])
        body.append(f'<h4>{e(name)}</h4><p>{e(said)} The kit’s checks: {len(flt)} faults.</p>' + pair(
            fig(c1[0], c1[1], c1[2], f'The top right of {name} today, x 540 to 1,080: L8 24 px in from the top and the right, its ink at y 24 to 57. ' + (export_alt(today) or ''),
                labels('Today') + f'{name}, x 540 to 1,080, y 0 to 960.'),
            fig(c2[0], c2[1], c2[2], f'The top right of {name} with L8 inside the shared safe area’s top right, x 792 to 888 from y 288. {said}',
                labels('L8 inside the safe area', 'Studio sketch') + 'Drawn by the kit in scratch.'), name=f'{name}, today and with L8 inside the safe area'))
    a21sk = BB / 'kit-exports-l8' / f'{DAY}_Video-Frame-S04-Vertical-Shared-Zone-L8-Sketch-1080x1920.png'
    if a21sk.exists():
        c = save_webp(a21sk, 'B3-A21-Vertical-Shared-Zone-L8-Sketch-Top', crop=(540, 0, 1080, 960))
        body.append('<h4>A21’s chart frame under the shared zone (B2’s sketch)</h4><p>L8 sits on S04’s “80%”, as in version A.</p>'
                    + row(fig(c[0], c[1], c[2], 'The top right of A21’s upright chart frame, x 540 to 1,080, on the shared row with L8 at x 792 to 888 from y 288, over S04’s “80%”.',
                              labels('L8 inside the safe area', 'Studio sketch') + 'Drawn by the kit in scratch.')))
    lm = json.loads((BB / 'l8-moved-measures.json').read_text()) if (BB / 'l8-moved-measures.json').exists() else {}
    body.append('<h4>What would have to move</h4><p>Drawn again with S04 59 px lower, so its top row clears L8, the kit faults all three '
                'chart frames: ' + '; '.join(f'{e(k)}, “{e(v["faults"][0])}”' for k, v in lm.items() if v.get('faults')) +
                '. The source line runs into the caption zone, which starts at y 1,128, so the chart would also have to draw smaller.</p>')
    la_today, la_sk = EXP / '20261201_Video-Frame-S04-Title-Safe-Width-1920x1080.png', KIT_EXP / f'{DAY}_Video-Frame-S04-Title-Safe-Width-L8-Sketch-1920x1080.png'
    if la_sk.exists():
        c3 = save_webp(la_today, 'B3-Landscape-Corner-Today', crop=(1400, 0, 1920, 160))
        c4 = save_webp(la_sk, 'B3-Landscape-Corner-Sketch', crop=(1400, 0, 1920, 160))
        body.append('<h4>The landscape frame’s top right corner</h4>' + pair(
            fig(c3[0], c3[1], c3[2], 'The top right corner of A38’s landscape chart frame, x 1,400 to 1,920 and y 0 to 160: L8’s ink at y 24 to 57, its foot past the safe area’s top edge at y 54.', labels('Today') + 'L8’s foot crosses y 54.'),
            fig(c4[0], c4[1], c4[2], 'The same corner in the sketch: L8 placed from y 18, its ink at y 20 to 52, wholly above y 54, 24 px from the right.', labels('Proposed', 'Studio sketch') + 'L8 wholly above y 54.'),
            name='The landscape corner, today and the sketch'))
    if (CAPS / 'l8off-1080-title-sketch.png').exists():
        body.append('<h4>The recommended answer on the upright title frame</h4><p>A38’s upright title frame today beside the same frame '
                    'with L8 off, both at true size; with L8 off, the frame carries nothing of ours but the question, and the app’s '
                    'avatar and handle sign the video beside it.</p>' + sketch_note() + pair(
            exp_fig('20261201_Video-Title-Frame-1080x1920.png', 'A38’s upright title frame today, L8 at its top right.', tag=['Today'], plain_=True),
            cap_fig('l8off-1080-title-sketch', 'B3-A38-Upright-Title-Frame-L8-Off-Sketch-1080x1920',
                    'A38’s upright title frame with L8 off: Newsprint, the question “Which age groups reported voting in 2024?” in large type, and the Charcoal band with the caption “Dustin Cathcart: Which age groups”; no mark at the top right.',
                    'L8 off; drawn from the scratch kit’s own page of the frame, the mark hidden, every other pixel the export’s.', tag=['Recommended', 'Studio sketch'], plain_=True),
            name='A38’s upright title frame, today and with L8 off'))
    body.append('<h4>If you take the recommendation</h4><p>Rule 12.3’s “In a video” row would read:</p>' + quote(e(W['B3_row']))
                + '<p>' + e(W['B3_ch16']) + '</p>')
    S.append(art('B3', 'L8 in a video frame’s top right corner', ''.join(body)))
    # ---- B4
    a01 = I['a01']
    new_alt = re.sub(r',? and the lockmark\.$', '. Signed at the lower right with the Oath & Action mark.', a01['alt'])
    a01sk = BB / 'kit-exports-a01-three-line' / f'{DAY}_Studio-Sample-Instagram-Portrait-Three-Line-Source-Sketch-1080x1350.png'
    body = ['<h4>A01’s source line and alt (PR-S9, AL13b-8)</h4>'
            '<p>Chat 10’s approved sample card, the one chapter 16 shows, beside the same card drawn by the kit in scratch with the editor’s '
            'three-line source line. Today the kit faults A01: “its short source line sets in 5 lines at 1080 px; Rule 23.2 asks three '
            'or fewer”. With the new line it draws with 0 faults.</p>', sketch_note(),
            pair(exp_fig('20261121_Studio-Sample-Instagram-Portrait-1080x1350.png', 'Its source line sets in five lines.', alt=a01['alt'], tag=['Today'], plain_=True),
                 (fig(save_webp(a01sk, 'B4-A01-Three-Line-Source-Sketch-1080x1350')[0], 1080, 1350, W['A01_alt'],
                      labels('Proposed', 'Studio sketch') + 'The source line in three lines; drawn by the kit in scratch.') if a01sk.exists() else slot('The scratch kit’s A01.')),
                 name='A01, today and with a three-line source line'),
            '<p>The source line today:</p>' + quote(e(a01['source'])) + '<p>The editor’s line:</p>' + quote(e(W['A01_source'])) +
            '<p>Its alt today:</p>' + quote(e(a01['alt'])) + '<p>With the words chapters 22 and 23’s posted alts end in (DF5), and the '
            'shorter line:</p>' + quote(e(W['A01_alt'])),
            '<h4>The scaled lockmark (BR-1)</h4><p>The sign-off of the share card Rule 20.10’s correct plate draws below true size, '
            'captured at 1x as a desktop screen draws it. Today the mark keeps crisp edges; the sketch sets smooth edges in this '
            'scaled view alone. Shown at true size, then four times larger with each pixel kept square.</p>', sketch_note(),
            row(cap_fig('br1-today', 'B4-BR-1-Lockmark-Crisp-Today', 'The lockmark at about 58 px on a 1x screen, drawn with crisp edges: some of its links between the nodes break or thin to a single pixel.', 'Crisp edges, true size.', tag=['Today']),
                cap_fig('br1-sketch', 'B4-BR-1-Lockmark-Smooth-Sketch', 'The same lockmark drawn with smooth edges: its links run whole between the nodes.', 'Smooth edges, true size.', tag=['Proposed', 'Studio sketch'])),
            zoom_row([('br1-today', 'B4-BR-1-Lockmark-Crisp-Today'), ('br1-sketch', 'B4-BR-1-Lockmark-Smooth-Sketch')], 4),
            '<h4>The safe-area switches (AL13b-7)</h4><p>In the approved chapters a plate with more than one switch gives each the same '
            'words; Rule 20.11’s correct plate, for one, holds two that both read “Show the safe areas”. Chapters 22 and 23 name each '
            'switch after its picture, as in “Show the safe areas: X’s header, 1,500 by 500”. The same opt-in names the approved '
            'chapters’ switches, and their pictures stay as they are.</p>']
    S.append(art('B4', 'Chapter 16’s leftovers', ''.join(body)))
    # ---- B5
    S.append(art('B5', 'Chapter 20’s file names', sketch_note() + pair(
        cap_fig('files20-today', 'B5-Chapter-20-Files-Row-Today', 'A row of chapter 20’s files table: Share preview, 20261121_Web-Share-Preview-Special-Districts-1200×630.png with a multiplication sign, 1,200 by 630 px.',
                'Inter turns the x into ×.', dpr=2, tag=['Today'], plain_=True),
        cap_fig('files20-sketch', 'B5-Chapter-20-Files-Row-Sketch', 'The same row with contextual alternates off: 20261121_Web-Share-Preview-Special-Districts-1200x630.png, the file’s own name.',
                'The file’s own name, with contextual alternates off.', dpr=2, tag=['Proposed', 'Studio sketch'], plain_=True), name='Chapter 20’s file name, today and the sketch')))
    # ---- B6
    body = ['<h4>2.3.1, moved from part to Met (information)</h4>',
            pair(cap_fig('ch19-before-2-3-1', 'B6-Chapter-19-2-3-1-Before', '2.3.1 Three Flashes or Below Threshold on chat 14’s page: Met in part, Rules 17.1 and 17.3. Motion plays only on request; chapter 23 owes the flash test for video.', 'Chat 14’s page.', dpr=2, tag=['Before'], plain_=True),
                 cap_fig('ch19-now-2-3-1', 'B6-Chapter-19-2-3-1-Now', '2.3.1 on the page of record: Met, Rules 17.1, 17.3 and 23.12. Motion plays only on request, and a video holds no two cuts between a light and a dark full frame inside one second.', 'The page of record.', dpr=2, tag=['After'], plain_=True), name='Chapter 19’s 2.3.1 row, before and after'),
            pair(cap_fig('ch19-before-opener', 'B6-Chapter-19-Opener-Before', 'Chapter 19’s opener on chat 14’s page: 45 met, 3 met in part, 2 gaps and 5 not used today, of WCAG 2.2’s 55 criteria at levels A and AA.', 'The opener’s counts before.', dpr=2, tag=['Before'], plain_=True),
                 cap_fig('ch19-now-opener', 'B6-Chapter-19-Opener-Now', 'Chapter 19’s opener on the page of record: 46 met, 2 met in part, 2 gaps and 5 not used today.', 'The opener’s counts after.', dpr=2, tag=['After'], plain_=True), name='Chapter 19’s opener, before and after'),
            '<h4>1.4.2’s words (W2)</h4>', sketch_note(),
            pair(cap_fig('ch19-now-1-4-2', 'B6-Chapter-19-1-4-2-Today', '1.4.2 Audio Control on the page of record: Not used today, Rule 17.3. No product plays sound; chapter 23 if a page ever does.', 'Chapter 19’s 1.4.2 row.', dpr=2, tag=['Today'], plain_=True),
                 cap_fig('ch19-sketch-1-4-2', 'B6-Chapter-19-1-4-2-Sketch', '1.4.2 in the sketch: Not used today, Rules 16.13 and 17.3. ' + W['W2'], 'The editor’s sentence, and Rule 16.13 joins the row’s rules.', dpr=2, tag=['Proposed', 'Studio sketch'], plain_=True), name='Chapter 19’s 1.4.2 row, today and the sketch'),
            quote(w('W2')),
            '<p>The row stays “Not used today”, so the opener’s counts and Rule 19.1’s lists do not move.</p>']
    S.append(art('B6', 'Chapter 19’s map', ''.join(body)))
    # ---- B7
    tried = ''.join(f'<tr><th scope="row">{e(a)}</th><td class="num" data-k="Lines at 36 px">{b}</td><td data-k="Chart kit check">{e(c)}</td></tr>'
                    for a, b, c in W['W5_tried'])
    cw = BB / 'chart-out-w5b/s95'
    sq_alt = W['A34_alt']
    body = ['<h4>S17’s title (W4)</h4>', sketch_note(),
            pair(cap_fig('s17-today', 'B7-S17-Today', 'Chart S17 in chapter 14 as approved, titled: The 118th Congress enacted 274 public laws in 2023 and 2024, the fewest of the ten Congresses charted.', 'Chapter 14’s S17 today.', dpr=2, tag=['Today'], plain_=True),
                 cap_fig('s17-sketch', 'B7-S17-Title-Sketch', 'The same chart with the title: ' + W['W4'], 'The title in the editor’s reading; no ink moves in the chart.', dpr=2, tag=['Proposed', 'Studio sketch'], plain_=True), name='S17, today and with its new title'),
            quote(w('W4')),
            '<p>Of the 274 laws, 65 became law in January 2025, so the years now say when the Congress sat. Chapter 23’s alt and post '
            'already say the same (ST-1).</p>',
            '<h4>S95’s card line and post words (W5 and W5b)</h4>',
            '<p><strong>For an evidence reading in the apply pass before anything changes.</strong> Today the card carries no qualification '
            'in its short source line. What was tried, measured with the chart kit’s own metrics in the 824 px the sign-off leaves, and '
            'checked by the kit on both crops and both grounds:</p>'
            '<div class="tablewrap"><table class="stack"><thead><tr><th scope="col">Card line</th><th scope="col" class="num">Lines at 36 px</th>'
            f'<th scope="col">Chart kit check</th></tr></thead><tbody>{tried}</tbody></table></div>'
            '<p>The card’s line, with the recommendation:</p>' + quote(w('W5_card')) +
            '<p>The chart kit drew the card in a scratch copy, from a copy of <code>s95.json</code> with this line; its run of today’s '
            'spec matched A34’s two files byte for byte, and the card with W5b passes its check with 0 faults. Today beside the sketch, '
            'the portrait and the square, each at true size:</p>', sketch_note(),
            pair(exp_fig('20261128_Instagram-Post-Imprisonment-Rates-S95-1080x1350.png', 'A34’s portrait today.', tag=['Today'], plain_=True),
                 (fig(save_webp(cw / f'{DAY}_S95-Social-Data-Card-1080x1350-Newsprint.png', 'B7-S95-Card-W5b-Sketch-1080x1350')[0], 1080, 1350, sq_alt,
                      labels('Proposed', 'Studio sketch') + 'The portrait with W5b’s line; drawn by the chart kit in scratch, 0 faults.')
                  if (cw / f'{DAY}_S95-Social-Data-Card-1080x1350-Newsprint.png').exists() else slot('The chart kit’s S95 with W5b.')),
                 name='S95’s portrait card, today and with W5b'),
            pair(exp_fig('20261128_Instagram-Post-Imprisonment-Rates-S95-Square-1080x1080.png', 'A34’s square today.', tag=['Today'], plain_=True),
                 (fig(save_webp(cw / f'{DAY}_S95-Social-Data-Card-1080x1080-Newsprint.png', 'B7-S95-Card-W5b-Sketch-1080x1080')[0], 1080, 1080, sq_alt,
                      labels('Proposed', 'Studio sketch') + 'The square with W5b’s line; drawn by the chart kit in scratch, 0 faults.')
                  if (cw / f'{DAY}_S95-Social-Data-Card-1080x1080-Newsprint.png').exists() else slot('The chart kit’s S95 square with W5b.')),
                 name='S95’s square card, today and with W5b'),
            '<p>A34’s alt with W5b’s line, in the editor’s words, for both crops:</p>' + quote(e(W['A34_alt'])),
            '<p>The post words gain three sentences, from S95’s measure line, its table’s footnote “d,f” and S19’s note 2:</p>' + quote(w('W5_post')),
            '<p>A34 and A36 take the new line once their copies change with it: A34’s alt quotes the card’s line through <code>_S95_SIGN</code>, '
            'and A36’s story cuts its line from the card in <code>social.mjs</code>, where it grows from two lines to three, which the '
            'kit’s fit check decides. The application kit drew A36 in scratch with its cut extended to “Chart:”: 0 faults, the line in '
            'three lines, 47 px nearer the figures.</p>',
            pair(exp_fig('20261128_Instagram-Story-Imprisonment-Rates-1080x1920.png', 'A36 today.', tag=['Today'], plain_=True),
                 (fig(save_webp(BB / 'kit-exports-a36' / f'{DAY}_Instagram-Story-Imprisonment-Rates-1080x1920.png', 'B7-A36-Story-W5b-Sketch-1080x1920')[0], 1080, 1920,
                      'The story with W5b’s line: Explainer · Prisons. Prison rates by state, 2023. 96: sentenced prisoners per 100,000 residents in Massachusetts at the end of 2023. 652: sentenced prisoners per 100,000 residents in Mississippi at the end of 2023. Every state’s rate: Bureau of Justice Statistics, Prisoners in 2023, Table 7. States count prisoners in different ways. Signed with the Oath & Action mark under the words, over a Charcoal band where Instagram draws its reply bar.',
                      labels('Proposed', 'Studio sketch') + 'The story’s line in three lines; drawn by the application kit in scratch, 0 faults.')
                  if (BB / 'kit-exports-a36' / f'{DAY}_Instagram-Story-Imprisonment-Rates-1080x1920.png').exists() else slot('The scratch kit’s A36.')),
                 name='A36, today and with W5b’s line'),
            '<h4>The chart kit’s default folder</h4><p>A chart kit build run without <code>--out</code> writes to a scratch folder of a '
            'session in Phase 3 (<code>work/build/chart-kit/oa-chart.mjs</code>, line 28). The application kit already defaults to '
            '<code>$TMPDIR</code> (chat 12); the same one-line change here moves no chart.</p>']
    S.append(art('B7', 'The chart kit', ''.join(body)))
    # ---- B8
    rw, rw2 = W['W6_row'], W['B8_row']
    S.append(art('B8', 'Rule 01.9’s count', '<p>Rule 01.9 today: “Draw no more than one example in four from any one of our systems '
                 'atlas’s ten domains, and no more than one in five from any one state. Count them within one unit: a chapter of this '
                 'guide, a report, or a month of newsletter issues.” The editor’s two sentences go after it (W6):</p>' + quote(w('W6'))
                 + quote(e(W['B8_sentence'])) +
                 f'<p>Its specifications gain two rows: <strong>{e(rw[0])}</strong>: {e(rw[1])}; and <strong>{e(rw2[0])}</strong>: {e(rw2[1])}.</p>'
                 '<p>Chapter 23’s step, the comment on the American Community Survey, joins its count, and chapter 23 still passes: nine '
                 'charts in nine domains, so no domain holds more than two of ten or eleven examples.</p>'
                 '<p>One gap the same arithmetic leaves: under one in five, a unit with fewer than five examples cannot name a state even '
                 'once. No chapter is caught today, since chapters 16, 20 and 22 name no state. If you want the rule whole for later '
                 'units, this sentence takes the place of the second one above:</p>' + quote(e(W['B8_state']))))
    # ---- B9
    shares = [(f, newsprint_share(EXP / f)) for f in ('20261128_Instagram-Post-Imprisonment-Rates-S95-1080x1350.png',
              '20261128_Instagram-Post-Imprisonment-Rates-S95-Square-1080x1080.png', '20261128_Substack-Post-Chart-S28-1456x1309.png')]
    sh = ''.join(f'<li><span class="fname">{e(f)}</span>: {s_:.1f} percent by this board’s measure</li>' for f, s_ in shares)
    S.append(art('B9', 'Rule 05.1 and the approved chart cards', '<p>The three chart kit drawings, each shown at true size in A1, '
                 f'measured again for this board (pixels within 12 levels of Newsprint):</p><ul class="plain">{sh}</ul>'
                 '<p>The craft reader measured 88.6, 89.0 and 89.1 percent. The editor’s sentence for Rule 05.1 (W7):</p>' + quote(w('W7'))
                 + f'<p>Its specification “Newsprint in each view” gains, after its value: “{w("W7_spec")}”.</p>'))
    # ---- B10
    body = ['<p>A21’s frame in Rule 16.11’s plate, and Rule 23.13’s plate, in Chromium with forced colors on, as a contrast theme sets '
            'them, beside the same frames as drawn. The sketch adds one line to the browser’s copy of the page, '
            '<code>.oa-app-art{forced-color-adjust:none}</code>.</p>', sketch_note(),
            row(cap_fig('forced-off', 'B10-Rule-16-11-Frame-As-Drawn', 'A21’s upright frame as drawn: Newsprint ground, chart S04, and the Charcoal band holding the source line and the captions.', 'Forced colors off.', dpr=2, tag=['As drawn']),
                cap_fig('forced-today', 'B10-Rule-16-11-Frame-Forced-Colors-Today', 'The same frame with forced colors on: the ground and the band both take the system’s background, so the Charcoal band no longer shows; the words, the overlay and the switch stay readable.', 'Forced colors on: the band is gone.', dpr=2, tag=['Today']),
                cap_fig('forced-sketch', 'B10-Rule-16-11-Frame-Forced-Colors-Sketch', 'The same frame with forced colors on and the frame kept as drawn: Newsprint ground and the Charcoal band, as in the picture as drawn.', 'Forced colors on, the frame kept as drawn.', dpr=2, tag=['Proposed', 'Studio sketch'])),
            pair(cap_fig('forced-today-23', 'B10-Rule-23-13-Forced-Colors-Today', 'Rule 23.13’s plate with forced colors on: each frame’s ground and band take the system’s background.', 'Rule 23.13’s plate, forced colors on.', dpr=2, tag=['Today'], plain_=True),
                 cap_fig('forced-sketch-23', 'B10-Rule-23-13-Forced-Colors-Sketch', 'Rule 23.13’s plate with forced colors on and the frames kept as drawn.', 'The frames kept as drawn.', dpr=2, tag=['Proposed', 'Studio sketch'], plain_=True), name='Rule 23.13’s plate in forced colors, today and the sketch')]
    S.append(art('B10', 'Forced colors in the kit’s frames', ''.join(body)))
    # ---- C1
    S.append(art('C1', 'Low and information-only items', '<p>The lines and their defaults are in the list above. None needs a picture '
                 'to answer; CD2-S1’s two labels sit in chapter 22’s files table, and A38’s key 2 in its landscape title frame’s twin in A1.</p>'))
    return ''.join(S)

def kit_fig(file, name, alt, cap, plain_=False):
    src = KIT_EXP / file
    if not src.exists():
        return slot(f'The scratch kit’s {e(file)}.')
    fn, pw, ph = save_webp(src, name)
    c = labels('Proposed', 'Studio sketch') + f'{n(pw)} by {n(ph)} px. {cap}'
    return wide_fig(fn, pw, ph, alt, c, short=plain(cap).split('. ')[0]) if (pw > COL and not plain_) else fig(fn, pw, ph, alt, c)


def zoom_row(items, k):
    figs = []
    for key, name in items:
        p = CAPS / f'{key}.png'
        if not p.exists():
            continue
        fn, pw, ph = save_webp(p, name)
        figs.append(f'<figure class="pic"><img class="px" src="img/{fn}" width="{pw * k}" height="{ph * k}" loading="lazy" decoding="async" '
                    f'alt="The {"crisp" if "today" in key else "smooth"} lockmark from the picture before, drawn {num(k)} times larger with each pixel kept square, so its links show.">'
                    f'<figcaption>{labels("Four times") + ("Crisp edges." if "today" in key else "Smooth edges.")}</figcaption></figure>')
    return row(*figs)


def sec_tested():
    return ('<section aria-labelledby="h-tested" id="tested"><h2 id="h-tested">What the studio checked for this board</h2>'
            '<div class="twocol"><div><h3>Tested</h3><ul class="plain">'
            f'<li>The page of record’s strict build report: {len(I["now"]["warnings"])} warnings, {n(I["now"]["weight"]["bytes"])} bytes. '
            'Every plate from the guide on this board comes from that page, and every before from chat 14’s page, built again in '
            'scratch from <code>git archive</code> of commit 195d7506, with no checkout.</li>'
            f'<li><code>check-dimensions.py</code>, run for this board: {e(I["dims_summary"])}.</li>'
            '<li>The working email opened in Chromium at 600 and 375 px, light and dark, with images on and off: each page as wide as '
            'its window, its smallest word 13 px.</li>'
            '<li>The application kit run in a scratch copy of the project folder, under the build lock: A23 at 1,344 by 256 px, A21’s '
            'two proposals and L8’s two places drew with 0 faults, and its run of A38 matched versions A and B byte for byte.</li>'
            '<li>The board itself, opened at 1440, 1024, 390 and 360 px in both themes: no sideways scroll, and axe found no violation. '
            'The script that writes it stops on an em or en dash, chapter 02’s filler and corporate words, a straight apostrophe '
            'between letters, a picture without alt text, and a slot left open.</li></ul></div>'
            '<div><h3>Not tested</h3><ul class="plain">'
            '<li>Real screen readers, Safari, Firefox and real mail apps were not tried (DR-279).</li>'
            '<li>Each proposal is a sketch: its code, its contrast in every place it appears and its effect on the guide check are '
            'tested when the change is made.</li>'
            '<li>Instagram’s reply bar and status bar in A4’s phones are drawn as boxes at places we estimate.</li></ul></div></div></section>')


# ================================================================ page

CSS = r'''
:root {
  --ground: {newsprint};   /* oa.color.palette.newsprint */
  --ink: {charcoal};       /* oa.color.palette.charcoal */
  --quiet: {deep_stone};   /* oa.color.derived.deep-stone */
  --rule: {stone};         /* oa.color.palette.stone */
  --red: {red};            /* oa.color.palette.pillar-red: the wordmark's ampersand only */
  --card: {tint_white};    /* oa.color.tint.white-n55 */
  --panel: {charcoal};
  --on-panel: {newsprint};
  --focus: {verdigris};    /* oa.color.palette.verdigris */
  --display: "Inter Tight", "Inter", system-ui, sans-serif;
  --text: "Inter", system-ui, -apple-system, "Segoe UI", sans-serif;
}
@media (prefers-color-scheme: dark) { :root:not([data-theme="light"]) {
  --ground: {charcoal}; --ink: {newsprint}; --quiet: {dim_newsprint}; --rule: {prussian_n56}; --card: #1E1F21;
  --panel: #1E1F21; --on-panel: {newsprint}; --focus: #7FB3A9; color-scheme: dark } }
:root[data-theme="dark"] {
  --ground: {charcoal}; --ink: {newsprint}; --quiet: {dim_newsprint}; --rule: {prussian_n56}; --card: #1E1F21;
  --panel: #1E1F21; --on-panel: {newsprint}; --focus: #7FB3A9; color-scheme: dark }
* { box-sizing: border-box }
html { -webkit-text-size-adjust: 100% }
body { margin: 0; background: var(--ground); color: var(--ink); font: 400 16px/1.55 var(--text); overflow-wrap: break-word; font-variant-ligatures: no-contextual }   /* Inter draws 1080x1350 as 1080×1350 otherwise (CD-S11) */
.wrap { max-width: 1504px; margin: 0 auto; padding: 32px max(16px, env(safe-area-inset-right, 0px)) 80px max(16px, env(safe-area-inset-left, 0px)) }
a { color: inherit; text-underline-offset: 3px }
a:focus-visible, summary:focus-visible, .scrollbox:focus-visible, pre:focus-visible { outline: 3px solid var(--focus); outline-offset: 3px }
.vh { position: absolute; width: 1px; height: 1px; overflow: hidden; clip: rect(0 0 0 0); white-space: nowrap }
.mast { display: flex; flex-wrap: wrap; align-items: baseline; justify-content: space-between; gap: 8px 24px; border-bottom: 1px solid var(--rule); padding-bottom: 12px }
.word { font: 800 22px/1 var(--display); letter-spacing: -0.01em }
.word .amp { color: var(--red) }
.kick { font: 700 13px/1.3 var(--text); letter-spacing: 0.06em; text-transform: uppercase; color: var(--quiet) }
.themes { display: flex; gap: 8px; align-items: center; font-size: 14px }
.themes button { font: inherit; color: inherit; background: transparent; border: 1px solid var(--rule); padding: 6px 10px; min-height: 32px; cursor: pointer }
.themes button[aria-pressed="true"] { background: var(--ink); color: var(--ground); border-color: var(--ink) }
h1 { font: 800 clamp(34px, 6vw, 60px)/1.03 var(--display); letter-spacing: -0.02em; margin: 32px 0 16px; text-wrap: balance; max-width: 22ch }
h2 { font: 800 clamp(26px, 3.6vw, 36px)/1.1 var(--display); letter-spacing: -0.015em; margin: 72px 0 12px; padding-top: 16px; border-top: 3px solid var(--ink); text-wrap: balance }
h3 { font: 800 clamp(20px, 2.2vw, 24px)/1.2 var(--display); letter-spacing: -0.01em; margin: 40px 0 8px; text-wrap: balance }
h4 { font: 700 15px/1.35 var(--text); margin: 28px 0 8px; max-width: 46rem }
p { margin: 0 0 12px; max-width: 46rem }
.lede { font-size: 19px; line-height: 1.5 }
.note { font-size: 14px; color: var(--quiet) }
code { font: 400 0.9em/1.4 ui-monospace, "SF Mono", Menlo, Consolas, monospace; overflow-wrap: anywhere }
.fname { font-variant-ligatures: no-contextual; overflow-wrap: anywhere; font-weight: 600 }
nav.toc ol { list-style: none; padding: 0; margin: 16px 0 0; display: flex; flex-wrap: wrap; gap: 8px 20px; font-size: 15px }
.grp-h { margin-top: 48px }
.decs { list-style: none; padding: 0; margin: 16px 0 0; display: grid; gap: 16px; max-width: 60rem }
.dec { display: grid; grid-template-columns: 56px minmax(0, 1fr); gap: 0 16px; background: var(--card); padding: 20px 20px 16px; border-left: 3px solid var(--ink) }
.dec-n { font: 800 28px/1 var(--display); font-variant-numeric: tabular-nums }
.dec-h { font: 800 21px/1.25 var(--display); margin: 0 0 4px }
.dec .code { font: 700 13px/1.4 var(--text); letter-spacing: 0.04em; text-transform: uppercase; color: var(--quiet); margin-bottom: 10px }
.dec .rec { padding-top: 10px; border-top: 1px solid color-mix(in srgb, var(--rule) 50%, transparent) }
.dec .why { font-size: 15px }
.dec .seelink { margin: 0; font-size: 14px }
@media (max-width: 480px) { .dec { grid-template-columns: minmax(0, 1fr); padding: 16px } .dec-n { font-size: 22px; margin-bottom: 6px } }
.reply { background: var(--panel); color: var(--on-panel); padding: 24px; margin-top: 24px; max-width: 60rem }
.reply .reply-k { font: 700 13px/1.3 var(--text); letter-spacing: 0.06em; text-transform: uppercase; margin-bottom: 8px }
.reply .reply-t { font: 800 clamp(19px, 2.4vw, 24px)/1.3 var(--display); margin: 0 0 12px }
.reply .note { color: inherit; opacity: 0.85; margin: 0 0 8px }
.xitem { margin-top: 56px; padding-top: 8px; border-top: 1px solid var(--rule) }
.chan { margin-top: 48px; padding-top: 8px; border-top: 1px solid var(--rule) }
.chan > .code, .xitem .code { font: 700 13px/1.4 var(--text); letter-spacing: 0.04em; text-transform: uppercase; color: var(--quiet) }
figure { margin: 0; min-width: 0 }
.pic img { display: block; max-width: 100%; height: auto; border: 1px solid var(--rule); background: #DCD9D2 }
.pic img.px { image-rendering: pixelated }
.pic .imglink { display: block; width: fit-content; max-width: 100% }
figcaption { font-size: 14px; color: var(--quiet); margin-top: 8px; max-width: 46rem }
.label { display: inline-block; font: 700 12px/1 var(--text); letter-spacing: 0.06em; text-transform: uppercase; border: 1px solid currentColor; padding: 3px 6px; margin: 0 6px 4px 0; color: var(--ink) }
.cmp { display: flex; flex-wrap: wrap; gap: 24px 32px; align-items: flex-start; margin: 20px 0 8px }
.cmp > .pic { flex: 0 1 auto; max-width: 100% }
.cmp > .widefile { flex: 1 1 100% }
.widefile { margin: 20px 0 8px }
.scrollbox { position: relative; overflow-x: auto; max-width: 100%; border: 1px solid var(--rule) }
.scrollbox img { display: block; max-width: none; border: 0 }
.fitted { margin-top: 8px }
.fitted img { width: auto; max-width: 100%; max-height: 85vh; height: auto }
.pairs { position: relative; display: flex; flex-wrap: nowrap; gap: 32px; overflow-x: auto; align-items: flex-start; margin: 20px 0 8px; padding-bottom: 8px; max-width: 100% }
.pairs > .pic { flex: none; width: min-content }
.pairs .pic img { max-width: none }
.pairs figcaption { min-width: 16rem }
.quarters { display: flex; flex-wrap: wrap; gap: 16px; margin: 20px 0 }
.quarters .pic { flex: 0 1 270px }
.quarters figcaption { max-width: 270px }
.cmp > .phonefig, .phonefig { flex: 0 1 390px; max-width: 390px }
blockquote { margin: 12px 0 16px; padding: 4px 0 4px 16px; border-left: 3px solid var(--ink); max-width: 46rem }
blockquote p { margin: 0 }
.sketchnote { margin: 16px 0 0 }
.wslot { display: inline; border: 2px dashed var(--rule); padding: 0 4px }
.wslot-k { font-weight: 700 }
.slot { border: 2px dashed var(--rule); padding: 16px 20px; margin: 16px 0; max-width: 46rem }
.slot .slot-k { font: 700 13px/1.3 var(--text); letter-spacing: 0.06em; text-transform: uppercase; color: var(--quiet); margin-bottom: 6px }
.twocol { display: grid; grid-template-columns: repeat(auto-fit, minmax(min(300px, 100%), 1fr)); gap: 8px 40px }
.toc2 ol { margin: 0; padding-left: 22px } .toc2 li { margin-bottom: 4px }
.readme li { margin-bottom: 4px }
pre { font: 400 13px/1.5 ui-monospace, "SF Mono", Menlo, Consolas, monospace; white-space: pre; overflow: auto; max-width: 100%; max-height: 28rem; padding: 12px; border: 1px solid var(--rule); background: var(--card) }
details.txt { margin: 16px 0; max-width: 60rem } details.txt summary { cursor: pointer; font-weight: 700; padding: 8px 0 }
.opts li { margin-bottom: 6px; max-width: 44rem }
table { border-collapse: collapse; width: 100%; font-size: 15px; margin: 8px 0 16px }
table.narrow { max-width: 44rem }
th, td { text-align: left; padding: 8px 12px 8px 0; border-bottom: 1px solid color-mix(in srgb, var(--rule) 45%, transparent); vertical-align: top }
thead th { font: 700 12px/1.3 var(--text); letter-spacing: 0.06em; text-transform: uppercase; color: var(--quiet); border-bottom: 1px solid var(--rule) }
td.num, th.num { font-variant-numeric: tabular-nums; text-align: right; white-space: nowrap }
tbody th { font-weight: 600 }
.iname { display: block; font-weight: 400; font-size: 13px; color: var(--quiet) }
@media (max-width: 760px) {
  table.stack, table.stack tbody, table.stack tr, table.stack th, table.stack td { display: block; width: 100% }
  table.stack thead { display: none }
  table.stack tr { padding: 10px 0; border-bottom: 1px solid var(--rule) }
  table.stack th, table.stack td { border: 0; padding: 2px 0; text-align: left; white-space: normal }
  table.stack td[data-k]::before { content: attr(data-k) ": "; font-weight: 700 }
  table.scores thead { display: none }
  table.scores, table.scores tbody { display: block }
  table.scores tr { display: grid; grid-template-columns: repeat(auto-fill, minmax(96px, 1fr)); gap: 2px 12px; padding: 10px 0; border-bottom: 1px solid var(--rule) }
  table.scores th { grid-column: 1 / -1; border: 0; padding: 0 0 4px }
  table.scores td { border: 0; padding: 0; text-align: left; font-size: 14px; white-space: normal }
  table.scores td[data-k]::before { content: attr(data-k) " "; color: var(--quiet); font-weight: 400 }
  table.scores td[data-k="First pass"] { grid-column: 1 / -1 }
}
@media (max-width: 480px) { table { font-size: 14px } th, td { padding-right: 8px } }
.tablewrap { max-width: 100% }
ul.plain { padding-left: 20px; margin: 0 0 12px } ul.plain li { margin-bottom: 6px; max-width: 44rem }
.back { font-size: 14px; margin-top: 16px }
.foot { margin-top: 72px; padding-top: 16px; border-top: 1px solid var(--rule); font-size: 14px; color: var(--quiet) }
'''

THEME_JS = r'''(function(){var r=document.documentElement,b=document.querySelectorAll('.themes button');function set(t){if(t==='auto'){r.removeAttribute('data-theme')}else{r.setAttribute('data-theme',t)}b.forEach(function(x){x.setAttribute('aria-pressed',String(x.dataset.t===t))});try{localStorage.setItem('oa-board-theme',t)}catch(e){}}var s='auto';try{s=localStorage.getItem('oa-board-theme')||'auto'}catch(e){}set(s);b.forEach(function(x){x.addEventListener('click',function(){set(x.dataset.t)})})})();'''


def tokens():
    css = (ROOT / 'work/build/tokens/tokens.css').read_text()

    def tok(name):
        m = re.search(r'--' + re.escape(name) + r':\s*(#[0-9A-Fa-f]{6})', css)
        if not m:
            sys.exit(f'token --{name} not found in tokens.css')
        return m.group(1)
    return {
        'newsprint': tok('oa-color-palette-newsprint'), 'charcoal': tok('oa-color-palette-charcoal'),
        'red': tok('oa-color-palette-pillar-red'), 'stone': tok('oa-color-palette-stone'),
        'verdigris': tok('oa-color-palette-verdigris'), 'deep_stone': tok('oa-color-derived-deep-stone'),
        'dim_newsprint': tok('oa-color-derived-dim-newsprint'), 'prussian_n56': tok('oa-color-tint-prussian-n56'),
        'tint_white': tok('oa-color-tint-white-n55'),
    }


def page(body):
    css = CSS
    for k, v in tokens().items():
        css = css.replace('{' + k + '}', v)
    na = sum(1 for d in DECISIONS if d['grp'] == 'A')
    nb = sum(1 for d in DECISIONS if d['grp'] == 'B')
    return ('<!doctype html>\n<html lang="en">\n<head>\n<meta charset="utf-8">\n<title>Phase 4 board 2</title>\n'
            '<meta name="viewport" content="width=device-width, initial-scale=1">\n'
            '<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>\n'
            '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700&family=Inter+Tight:wght@700;800&display=swap">\n'
            f'<style>{css}</style>\n</head>\n<body>\n<div class="wrap">'
            '<header class="mast"><span class="word" role="img" aria-label="Oath &amp; Action">OATH<span class="amp">&amp;</span>ACTION</span>'
            '<span class="kick">Edition 06, Phase 4 board 2, December 4, 2026</span>'
            '<div class="themes" role="group" aria-label="The board’s theme"><button type="button" data-t="auto" aria-pressed="true">Match my device</button>'
            '<button type="button" data-t="light" aria-pressed="false">Light</button><button type="button" data-t="dark" aria-pressed="false">Dark</button></div></header><main>'
            '<p class="kick" style="margin-top:32px">For Dustin Cathcart, Founder and Editor</p>'
            '<h1>Phase 4 board 2: chapters 22 and 23, and the settled work they touch</h1>'
            '<p class="lede">Chats 14 and 14b built and reviewed two chapters: our newsletter and email on Substack, and our social '
            'and video channels. This board shows every file they export at true size and asks you to decide '
            f'{n(len(DECISIONS))} items in three groups: {num(na)} on chapters 22 and 23, {num(nb)} on approved work, and one '
            'gathering the low items. One reply at the end of the list takes every recommendation.</p>'
            '<nav class="toc" aria-label="On this board"><ol>'
            '<li><a href="#decide">What you decide</a></li><li><a href="#reply">The reply</a></li><li><a href="#items">The items’ pictures</a></li>'
            '<li><a href="#info">For your information</a></li><li><a href="#x-a1">A1: every channel at true size</a></li>'
            '<li><a href="#mustfix">Before and after</a></li><li><a href="#rescore">The rescore</a></li><li><a href="#tested">Checked</a></li></ol></nav>'
            + body +
            '</main><footer class="foot"><p>Built by <code>work/build/scripts/phase-4/board2_build.py</code> from the exports, the page of '
            f'record’s strict build ({n(I["now"]["weight"]["bytes"])} bytes), chat 14’s page built again in scratch, and the studio’s '
            'notes. Board builder’s notes: <code>work/handoffs/phase-4/20261204_Chat-14c-Board-Builder-Notes.md</code>.</p></footer></div>\n'
            f'<script>{THEME_JS}</script>\n</body>\n</html>\n')


# ================================================================ checks on the written page

BANNED = (r'\b(genuinely|really|truly|actually|simply|just|leverage[sd]?|leveraging|underscores?|underscored|reflects?|reflected|very|'
          r'extremely|incredibly|seamless(ly)?|robust|delve|utilize[sd]?|crucial|vital|pivotal|showcases?|empowers?)\b')


def page_text(page_html):
    text = re.sub(r'<(style|script)\b.*?</\1>', ' ', page_html, flags=re.S)
    text = re.sub(r'<code>.*?</code>', ' ', text, flags=re.S)
    text = re.sub(r'<pre\b.*?</pre>', ' ', text, flags=re.S)
    alts = ' '.join(html.unescape(a) for a in re.findall(r'\b(?:alt|aria-label)="([^"]*)"', text))
    return html.unescape(re.sub(r'<[^>]+>', ' ', text)) + ' ' + alts


def check(page_html, draft):
    report = {}
    if re.search(r'\{\{|\{[a-z_]+\}', re.sub(r'<(style|script)\b.*?</\1>', '', page_html, flags=re.S)):
        sys.exit('an unfilled placeholder is on the page')
    report['dashes'] = len(re.findall('[—–]', page_html))
    text = page_text(page_html)
    bad = re.findall(BANNED, text, re.I)
    report['filler'] = sorted(set(b[0] if isinstance(b, tuple) else b for b in bad))
    report['straight'] = [text[max(0, m.start() - 40):m.end() + 20] for m in re.finditer(r"[A-Za-z]'[A-Za-z]", text)][:5]
    report['straight_quotes'] = len(re.findall(r'(?<![=\w])"[A-Za-z]', re.sub(r'<[^>]+>', ' ', text)))
    for m in re.finditer(r'<img\b[^>]*>', page_html):
        if not re.search(r'\balt="[^"]{12,}"', m.group(0)):
            sys.exit(f'an image without real alt text: {m.group(0)[:160]}')
    refs = set(re.findall(r'(?:src|href)="img/([^"]+)"', page_html))
    files = {p.name for p in IMG.iterdir()}
    missing, unused = refs - files, files - refs
    if missing:
        sys.exit(f'pictures referenced but not written: {sorted(missing)[:5]}')
    for f in unused:
        (IMG / f).unlink()
    report['unused_removed'] = len(unused)
    report['slots'] = sorted(set(SLOTS_OPEN))
    hs = [int(h) for h in re.findall(r'<h([1-6])\b', page_html)]
    report['heading_skips'] = [(a, b) for a, b in zip(hs, hs[1:]) if b > a + 1]
    report['ids_dup'] = [k for k in set(re.findall(r'\bid="([^"]+)"', page_html)) if len(re.findall(rf'\bid="{re.escape(k)}"', page_html)) > 1]
    print('text check:', json.dumps(report, ensure_ascii=False))
    fails = [k for k in ('dashes', 'filler', 'straight', 'heading_skips', 'ids_dup') if report[k]]
    if report['slots'] and not draft:
        fails.append('slots')
    if fails:
        sys.exit(f'the text check fails: {fails}')
    return report


def build(args):
    global I
    I = load_inputs()
    OUT.mkdir(parents=True, exist_ok=True)
    if IMG.exists():
        shutil.rmtree(IMG)
    IMG.mkdir(parents=True)
    body = (sec_decisions()
            + '<section aria-labelledby="h-items" id="items"><h2 id="h-items">The items’ pictures and figures</h2>'
            '<p>For each item from A2 on: its original beside the proposal at true size, where something would change, and the words '
            'or figures it rests on. Item A1’s pictures, every file of chapters 22 and 23 at true size, come after the information '
            'section, as the board’s reference.</p>' + sec_items() + '</section>' + sec_info() + sec_a1() + sec_tested())
    out = page(body)
    rep = check(out, args.draft)
    PAGE.write_text(out)
    files = [p for p in OUT.rglob('*') if p.is_file()]
    size = sum(p.stat().st_size for p in files)
    if size > LIMIT_BYTES or len(files) > LIMIT_FILES:
        sys.exit(f'the board folder holds {len(files)} files and {size:,} bytes, past {LIMIT_FILES} files or {LIMIT_BYTES:,} bytes')
    (BB / 'build-report.json').write_text(json.dumps({'files': len(files), 'bytes': size, 'page_bytes': len(out.encode()), 'check': rep}, indent=1))
    print('wrote', PAGE.relative_to(ROOT), f'{len(out.encode()):,} bytes;', f'{len(list(IMG.iterdir()))} pictures;',
          f'folder {len(files)} files, {size:,} bytes')


# ================================================================ capture (the browser, on the gate's words)

def gate_ok():
    words = subprocess.run(['bash', str(GATE)], capture_output=True, text=True).stdout.strip()
    print('browsers.sh:', words)
    return 'OK to open one' in words


def capture(args):
    if not gate_ok():
        sys.exit('the browser gate says wait; run again later')
    CAPS.mkdir(parents=True, exist_ok=True)
    js = CAPS / 'board2_capture.cjs'
    js.write_text(CAPTURE_JS)
    cfg = dict(CAPTURE_CFG, out=str(CAPS), now=str(NOW), before=str(BEFORE), kitout=str(KIT_OUT),
               email=str(EXP / '20261128_Email-Working-Issue.html'), words=W)
    if args.only:
        cfg['only'] = args.only.split(',')
    cf = CAPS / 'board2_capture.json'
    cf.write_text(json.dumps(cfg, indent=1, ensure_ascii=False))
    tmp = BB / 'tmp'
    tmp.mkdir(exist_ok=True)
    r = subprocess.run(['node', str(js), str(cf)], cwd=ROOT / 'work/build', env=dict(os.environ, TMPDIR=str(tmp)))
    sys.exit(r.returncode)


# What the capture script reads besides the pages: the plates shown before and after, and the sketches' targets.
CAPTURE_CFG = {
    'plates': ['s-22-3-correct', 's-22-7-correct', 's-22-10-correct', 's-22-6-failure', 's-23-9-failure', 's-23-19-failure',
               's-23-13-failure'],
    'ch16': ['s-16-10-correct', 's-16-11-correct'],
    'a8': 's-22-1-correct',
    'measure': {'spec': 's-23-13-correct', 'frame': 'A38 1080-s04-whole', 'layout_w': 576},
}

CAPTURE_JS = r'''// Phase 4 board 2: the browser captures. Written by board2_build.py --capture and run from work/build (playwright
// resolves there). Reads a JSON of inputs (argv[2]); writes PNGs and caps.json into its out folder. One browser, one tab
// at a time. Every proposal picture is a studio sketch: the change is made in the browser's copy of the page.
const { chromium } = require('playwright');
const fs = require('fs');
const path = require('path');
const cfg = JSON.parse(fs.readFileSync(process.argv[2], 'utf8'));
const OUT = cfg.out;
const ONLY = cfg.only ? new Set(cfg.only) : null;
const want = (k) => !ONLY || ONLY.has(k);
const metaPath = path.join(OUT, 'caps.json');
const meta = fs.existsSync(metaPath) ? JSON.parse(fs.readFileSync(metaPath, 'utf8')) : {};
const save = () => fs.writeFileSync(metaPath, JSON.stringify(meta, null, 1));
const CALM = '.masthead,nav.rail,.chapter>.local-toc,.route-head,.rail-more{position:static!important}.skip{display:none!important}'
  + '*{animation:none!important;transition:none!important;caret-color:transparent!important}';

async function open(browser, file, width, height, dpr, extra) {
  const ctx = await browser.newContext(Object.assign({ viewport: { width, height }, deviceScaleFactor: dpr, reducedMotion: 'reduce', colorScheme: 'light' }, extra || {}));
  const page = await ctx.newPage();
  await page.goto('file://' + file, { waitUntil: 'load', timeout: 300000 });
  await page.addStyleTag({ content: CALM });
  await page.evaluate(() => document.fonts.ready);
  await page.waitForTimeout(400);
  return { ctx, page };
}
async function unionBox(page, js) {
  return page.evaluate((js) => {
    const els = (new Function(js))().filter(Boolean);
    let x0 = 1e9, y0 = 1e9, x1 = -1e9, y1 = -1e9;
    els.forEach((e) => { const r = e.getBoundingClientRect(); if (!r.width && !r.height) return;
      x0 = Math.min(x0, r.left + scrollX); y0 = Math.min(y0, r.top + scrollY); x1 = Math.max(x1, r.right + scrollX); y1 = Math.max(y1, r.bottom + scrollY); });
    return x1 < x0 ? null : { x: x0, y: y0, width: x1 - x0, height: y1 - y0 };
  }, js);
}
async function shotBox(page, js, name, pad, extra) {
  pad = pad || 0;
  const vp = page.viewportSize();
  let box = await unionBox(page, js);
  if (!box) { meta[name] = { missing: true }; save(); return null; }
  let grown = false;
  if (box.height + 2 * pad > vp.height) {
    await page.setViewportSize({ width: vp.width, height: Math.min(Math.ceil(box.height + 2 * pad), 15000) });
    grown = true; await page.waitForTimeout(300);
    box = await unionBox(page, js);
  }
  const x0 = Math.max(0, Math.floor(box.x - pad)), y0 = Math.max(0, Math.floor(box.y - pad));
  const sy = await page.evaluate((y) => { window.scrollTo(0, y); return window.scrollY; }, y0);
  await page.waitForTimeout(200);
  const sx = await page.evaluate(() => window.scrollX);
  const cur = page.viewportSize();
  const clip = { x: x0 - sx, y: y0 - sy, width: Math.min(Math.ceil(box.width + 2 * pad), cur.width - (x0 - sx)), height: Math.min(Math.ceil(box.height + 2 * pad), cur.height - (y0 - sy)) };
  await page.screenshot({ path: path.join(OUT, name + '.png'), clip, animations: 'disabled' });
  meta[name] = Object.assign({ w: Math.round(clip.width), h: Math.round(clip.height) }, extra || {});
  save();
  if (grown) { await page.setViewportSize(vp); await page.waitForTimeout(200); }
  return box;
}
const el = (sel) => `return [document.querySelector(${JSON.stringify(sel)})];`;

(async () => {
  const browser = await chromium.launch();
  const t0 = Date.now();
  try {
    // ------------------------------------------------------------ the working email: 600 and 375 px, images on and off, light and dark
    if (want('email')) {
      for (const w of [600, 375]) for (const scheme of ['light', 'dark']) for (const img of ['on', 'off']) {
        const ctx = await browser.newContext({ viewport: { width: w, height: 800 }, deviceScaleFactor: 1, colorScheme: scheme, reducedMotion: 'reduce' });
        const page = await ctx.newPage();
        if (img === 'off') await page.route('**/*.png', (rt) => rt.abort());
        await page.goto('file://' + cfg.email, { waitUntil: 'load' });
        await page.waitForTimeout(300);
        const m = await page.evaluate(() => {
          const texts = [...document.querySelectorAll('body *')].filter((e) => [...e.childNodes].some((n) => n.nodeType === 3 && n.textContent.trim()) && getComputedStyle(e).display !== 'none');
          return { sw: document.documentElement.scrollWidth, h: document.documentElement.scrollHeight,
            smallest: Math.min(...texts.map((e) => parseFloat(getComputedStyle(e).fontSize))),
            fonts: [...new Set(texts.map((e) => getComputedStyle(e).fontFamily.split(',')[0].trim()))].slice(0, 4),
            imgs: [...document.images].map((i) => ({ src: i.getAttribute('src'), ok: i.complete && i.naturalWidth > 0, alt: i.alt })) };
        });
        const name = `email-${w}-${scheme}-images-${img}`;
        await page.screenshot({ path: path.join(OUT, name + '.png'), fullPage: true });
        meta[name] = Object.assign({ w, h: m.h }, m); save();
        await ctx.close();
      }
    }
    // ------------------------------------------------------------ plates before and after, at 1440 px, 1x
    if (want('plates')) {
      for (const [tag, file] of [['now', cfg.now], ['before', cfg.before]]) {
        const { ctx, page } = await open(browser, file, 1440, 900, 1);
        for (const id of cfg.plates) await shotBox(page, el('#fig-' + id), `plate-${tag}-${id}`, 0, { width: 1440 });
        await ctx.close();
      }
    }
    // ------------------------------------------------------------ chapter 16's video plates, chapter 19's rows, S17, A8's plate
    if (['ch16', 'keys', 'forced', 'ch19', 's17', 'a8', 'br1', 'files20', 'measure'].some(want)) {
      const { ctx, page } = await open(browser, cfg.now, 1440, 900, 2);
      if (want('ch16')) for (const id of cfg.ch16) await shotBox(page, el('#fig-' + id), `ch16-${id}`, 0, { width: 1440, dpr: 2 });
      // A3's measure: the smallest words in A38's upright chart frame as the page of record draws it (version A)
      if (want('measure')) {
        const m = await page.evaluate((c) => {
          const f = document.querySelector(`[data-specimen="${c.spec}"] [data-oa-page-frame="${c.frame}"]`);
          if (!f) return null;
          const art = f.querySelector('.oa-app-art');
          const out = { chart: 1e9, source: 1e9, captions: 1e9, other: 1e9, lw: c.layout_w };
          art.querySelectorAll('text, p, span').forEach((t) => {
            if (!t.textContent.trim() || [...t.children].some((k) => k.textContent.trim() === t.textContent.trim())) return;
            const fs = parseFloat(getComputedStyle(t).fontSize);
            const part = t.closest('[data-vf21-part]');
            const k = t.closest('svg.oac-svg') ? 'chart' : part ? (part.dataset.vf21Part === 'source' ? 'source' : part.dataset.vf21Part === 'captions' ? 'captions' : 'other') : 'other';
            out[k] = Math.min(out[k], fs);
          });
          return out;
        }, cfg.measure);
        meta['measure-a'] = m; save();
      }
      // B2, DD14-NF1: Rule 16.11's plate with numbered keys and a legend under the frame (the sketch)
      if (want('keys')) {
        const sel = '#fig-s-16-11-correct';
        await shotBox(page, el(sel + ' .sx-v9'), 'keys-today', 8, { dpr: 2 });
        const legend = await page.evaluate((sel) => {
          const svg = document.querySelector(sel + ' svg.oa-app-scale');
          const g = svg.querySelector('.oa-app-safe g');
          const chips = [...g.querySelectorAll('rect.chip')];
          const groups = [];   // words of each label, by the box they sit by: the dashed edge's margins and source, and the buttons
          chips.forEach((c) => { const t = c.nextElementSibling; groups.push({ y: +c.getAttribute('y'), x: +c.getAttribute('x'), text: t ? t.textContent : '' }); c.remove(); if (t) t.remove(); });
          const ns = 'http://www.w3.org/2000/svg';
          const key = (n, x, y) => { const r = document.createElementNS(ns, 'rect'); r.setAttribute('class', 'chip'); r.setAttribute('x', x); r.setAttribute('y', y); r.setAttribute('width', 43); r.setAttribute('height', 46);
            const t = document.createElementNS(ns, 'text'); t.setAttribute('x', x + 11.6); t.setAttribute('y', y + 32.5); t.setAttribute('font-size', 29); t.textContent = n; g.appendChild(r); g.appendChild(t); };
          const edge = g.querySelector('rect.edge'), hatch = g.querySelector('rect.solid');
          key('1', +edge.getAttribute('x'), +edge.getAttribute('y') - 52);   // above the box's top edge, clear of the chart's words (DQ-4)
          key('2', +hatch.getAttribute('x') + 7, +hatch.getAttribute('y') + 7);
          const words = groups.map((x) => x.text);
          const ul = document.createElement('ul');
          ul.setAttribute('style', 'list-style:none;margin:12px 0 0;padding:0;font:var(--oa-type-body-small);max-width:270px');
          const li = (k, s) => `<li style="display:flex;align-items:flex-start;gap:8px;margin:0 0 6px"><span style="flex:none;min-width:1.6em;text-align:center;border:1px solid currentColor;font-weight:700">${k}</span><span>${s}</span></li>`;
          ul.innerHTML = li('1', `The safe area: ${words[1]} from the top, ${words[2]} from the foot and ${words[0]} from each side, from ${words.slice(3, 6).join(' ').replace(/\s+/g, ' ')}.`) + li('2', `${words[6]}.`);
          document.querySelector(sel + ' .sx-v9').appendChild(ul);
          return { words, legend: ul.textContent };
        }, sel);
        meta['keys-legend'] = legend; save();
        await page.waitForTimeout(150);
        await shotBox(page, el(sel + ' .sx-v9'), 'keys-sketch', 8, { dpr: 2 });
      }
      // B6: chapter 19's rows today
      if (want('ch19')) {
        for (const k of ['1.4.2', '2.3.1']) {
          const js = `const f=document.querySelector('#fig-s-19-criteria'); const c=[...f.querySelectorAll('tr, li')].filter(r=>[...r.querySelectorAll('th,td,p,span,dt,dd,b,strong')].some(x=>x.textContent.trim()==='${k}')); return [c[c.length-1]];`;
          await shotBox(page, js, `ch19-now-${k.replace(/\./g, '-')}`, 6, { dpr: 2 });
        }
        await shotBox(page, el('[data-specimen="s-19-opener"]'), 'ch19-now-opener', 0, { dpr: 2 });
      }
      if (want('s17')) await shotBox(page, el('#fig-s-14-s17'), 's17-today', 0, { dpr: 2 });
      if (want('a8')) await shotBox(page, el('#fig-' + cfg.a8), 'a8-today', 0, { dpr: 2 });
      // B5: the file name in chapter 20's table, before and with contextual alternates off (the sketch)
      if (want('files20')) {
        const js = `const t=[...document.querySelectorAll('#fig-s-20-files td')].find(x=>/1200x630/.test(x.textContent)); return [t.closest('tr')];`;
        await shotBox(page, js, 'files20-today', 6, { dpr: 2 });
        await page.evaluate(() => document.querySelectorAll('#fig-s-20-files td[data-k="File"]').forEach((t) => { t.style.fontVariantLigatures = 'no-contextual'; }));
        await page.waitForTimeout(100);
        await shotBox(page, js, 'files20-sketch', 6, { dpr: 2 });
      }
      await ctx.close();
    }
    // ------------------------------------------------------------ the sketches that carry the editor's words (W1 to W4)
    if (want('wsketch')) {
      const W = cfg.words;
      const ins = (t) => `<ins style="font-weight:700;text-decoration:none">${t}</ins>`;
      const { ctx, page } = await open(browser, cfg.now, 1440, 900, 2);
      // W2 with B6: chapter 19's 1.4.2 row with the editor's sentence and the rule list 16.13 and 17.3
      if (W.W2) {
        const js = `const f=document.querySelector('#fig-s-19-criteria'); const c=[...f.querySelectorAll('tr, li')].filter(r=>[...r.querySelectorAll('th,td,p,span,dt,dd,b,strong')].some(x=>x.textContent.trim()==='1.4.2')); return [c[c.length-1]];`;
        const done = await page.evaluate(({ js, w2 }) => {
          const r = (new Function(js))()[0];
          const t = [...r.querySelectorAll('*')].find((x) => [...x.childNodes].some((n) => n.nodeType === 3 && n.textContent.includes('No product plays sound')));
          if (!t) return false;
          const a = t.querySelector('a');
          const href = a ? a.getAttribute('href').replace(/17-3/, '16-13') : '#rule-16-13';
          t.innerHTML = t.innerHTML.replace(/Rule(\s*<a[^>]*>17\.3<\/a>)/, '<ins style="font-weight:700;text-decoration:none">Rules <a class="xref" href="' + href + '">16.13</a> and</ins>$1')
            .replace(/\.\s*No product plays sound; chapter 23 if a page ever does\./, '. <ins style="font-weight:700;text-decoration:none">' + w2 + '</ins>');
          return true;
        }, { js, w2: W.W2 });
        meta['w2-edit'] = done; save();
        await page.waitForTimeout(150);
        await shotBox(page, js, 'ch19-sketch-1-4-2', 6, { dpr: 2 });
      }
      // W3 with A8: the 1440 px header frame of Rule 22.1 with its measure note as a line under the frame
      if (W.W3_example) {
        const js = `return [document.querySelector('#fig-s-22-1-correct .sx-rw2')];`;
        await shotBox(page, js, 'a8-frame-today', 6, { dpr: 2 });
        await page.evaluate((line) => {
          const blk = document.querySelector('#fig-s-22-1-correct .sx-rw2');
          const est = blk.querySelector('.oa-app-frame .kf-est');
          if (est) est.style.visibility = 'hidden';
          const p = document.createElement('p');
          p.setAttribute('style', 'font:var(--oa-type-body-small);letter-spacing:var(--oa-type-body-small-letter-spacing);margin:12px 0 0;max-width:46rem;color:var(--oa-color-text-primary)');
          p.innerHTML = '<ins style="text-decoration:none">' + line + '</ins>';
          blk.appendChild(p);
        }, W.W3_example);
        await page.waitForTimeout(150);
        await shotBox(page, js, 'a8-frame-sketch', 6, { dpr: 2 });
      }
      // W4 with B7: S17's figure with the editor's title
      if (W.W4) {
        await page.evaluate((t) => { const e = document.querySelector('#oac-s-14-s17-t'); if (e) e.innerHTML = '<ins style="text-decoration:none">' + t + '</ins>'; }, W.W4);
        await page.waitForTimeout(150);
        await shotBox(page, el('#fig-s-14-s17'), 's17-sketch', 0, { dpr: 2 });
      }
      await ctx.close();
      // W1 with B1: A38's host frame at 0:50 with W1's first cue as its caption, drawn from the scratch kit's own page
      if (W.W1_first) {
        for (const [key, vw, vh, dpr] of [['1920-host', 960, 540, 2], ['1080-host', 576, 1024, 1.875]]) {
          const f = path.join(cfg.kitout, 'a38', `export-${key}.html`);
          if (!fs.existsSync(f)) continue;
          const c2 = await browser.newContext({ viewport: { width: vw, height: vh }, deviceScaleFactor: dpr, reducedMotion: 'reduce' });
          const p2 = await c2.newPage();
          await p2.goto('file://' + f, { waitUntil: 'load' });
          await p2.evaluate(() => document.fonts.ready);
          await p2.screenshot({ path: path.join(OUT, `w1-${key}-today.png`), clip: { x: 0, y: 0, width: vw, height: vh } });
          await p2.evaluate((cue) => {
            const np = document.querySelector('[data-vf21-part="name-plate"]'); if (np) np.style.visibility = 'hidden';
            const cap = document.querySelector('[data-vf21-part="captions"]');
            cap.innerHTML = '<span class="ln">' + cue + '</span>';
          }, W.W1_first);
          await p2.waitForTimeout(150);
          await p2.screenshot({ path: path.join(OUT, `w1-${key}-sketch.png`), clip: { x: 0, y: 0, width: vw, height: vh } });
          meta[`w1-${key}`] = { w: Math.round(vw * dpr), h: Math.round(vh * dpr), dpr: 1 }; save();
          await c2.close();
        }
      }
    }
    // ------------------------------------------------------------ the fix turn: Rule 16.10's plate with B1's rows (CB-S4), and
    // s-22-3's 375 px view around the label, before and after (CB-S2)
    if (want('fix2')) {
      const W = cfg.words;
      const { ctx, page } = await open(browser, cfg.now, 1440, 900, 2);
      const done = await page.evaluate((W) => {
        const f = document.querySelector('#fig-s-16-10-correct');
        const ins = (t) => '<ins style="text-decoration:none">' + t + '</ins>';
        const cells = [...f.querySelectorAll('.sx-num')];
        const at = (t) => cells.find((c) => c.textContent.trim() === t);
        const c2 = at('0:02'), c50 = at('0:50');
        if (!c2 || !c50) return false;
        c2.innerHTML = ins('0:03');
        const said2 = c2.parentElement.querySelector('.sx-said'); if (said2) said2.innerHTML = ins(W.host03);
        const ask = c50.parentElement.querySelector('.sx-ask');
        let fit = null;
        if (ask) {
          ask.innerHTML = ins(W.step);
          // CB-M5: the label keeps its size (set to fit the 16:9 cell it would fall to 12.5 px, under the 13 px floor), and
          // the cell grows to hold the whole step
          const cell = ask.closest('.sx-vf');
          const h0 = Math.round(cell.getBoundingClientRect().height);
          cell.style.aspectRatio = 'auto'; cell.style.minHeight = h0 + 'px'; cell.style.overflow = 'visible';
          const lh = parseFloat(getComputedStyle(ask).lineHeight) || parseFloat(getComputedStyle(ask).fontSize) * 1.2;
          fit = { size: parseFloat(getComputedStyle(ask).fontSize), from_h: h0, to_h: Math.round(cell.getBoundingClientRect().height),
                  lines: Math.round((ask.getBoundingClientRect().height - 12) / lh), w: Math.round(cell.getBoundingClientRect().width) };
        }
        const said50 = c50.parentElement.querySelector('.sx-said'); if (said50) said50.innerHTML = ins(W.W1);
        const cap = f.querySelector('figcaption');
        cap.innerHTML = cap.innerHTML.replace('The question comes in the first two seconds and the step at 0:50.', ins(W.W1_16_caption));
        return fit || true;
      }, Object.assign({}, W, { host03: 'The Census Bureau asks a sample of citizens whether they voted after each federal election.', step: 'Comment on the American Community Survey by January 4, 2027.' }));
      meta['b1-1610-edit'] = done; save();
      await page.waitForTimeout(200);
      await shotBox(page, el('#fig-s-16-10-correct'), 'b1-1610-sketch', 0, { dpr: 2 });
      await ctx.close();
      {
        const f = path.join(cfg.kitout, 'a38', 'export-1080-title.html');
        if (fs.existsSync(f)) {
          const c2 = await browser.newContext({ viewport: { width: 576, height: 1024 }, deviceScaleFactor: 1.875, reducedMotion: 'reduce' });
          const p2 = await c2.newPage();
          await p2.goto('file://' + f, { waitUntil: 'load' });
          await p2.evaluate(() => document.fonts.ready);
          await p2.screenshot({ path: path.join(OUT, 'l8off-1080-title-today.png'), clip: { x: 0, y: 0, width: 576, height: 1024 } });
          await p2.evaluate(() => document.querySelectorAll('[data-vf21-part="sign"]').forEach((e) => { e.style.visibility = 'hidden'; }));
          await p2.waitForTimeout(100);
          await p2.screenshot({ path: path.join(OUT, 'l8off-1080-title-sketch.png'), clip: { x: 0, y: 0, width: 576, height: 1024 } });
          meta['l8off'] = { w: 1080, h: 1920 }; save();
          await c2.close();
        }
      }
      for (const [tag, file] of [['now', cfg.now], ['before', cfg.before]]) {
        const { ctx, page } = await open(browser, file, 1440, 900, 1);
        const js = `const fr=document.querySelector('#fig-s-22-3-correct [data-oa-page-frame="A28 imported-375"]'); const l=[...fr.querySelectorAll('.kf-est, [data-kit-label="estimate"]')].find(x=>/standard ground/.test(x.textContent)) || fr; const r=l.getBoundingClientRect(), R=fr.getBoundingClientRect(); return [{getBoundingClientRect(){return new DOMRect(R.left, Math.max(R.top, r.top-260), R.width, Math.min(R.bottom, r.bottom+120)-Math.max(R.top, r.top-260));}}];`;
        await page.locator('#fig-s-22-3-correct').first().scrollIntoViewIfNeeded();
        await shotBox(page, js, `crop223-${tag}`, 0, { dpr: 1 });
        await ctx.close();
      }
    }
    // ------------------------------------------------------------ B6's before: chapter 19 on chat 14's page
    if (want('ch19')) {
      const { ctx, page } = await open(browser, cfg.before, 1440, 900, 2);
      for (const k of ['1.4.2', '2.3.1']) {
        const js = `const f=document.querySelector('#fig-s-19-criteria'); const c=[...f.querySelectorAll('tr, li')].filter(r=>[...r.querySelectorAll('th,td,p,span,dt,dd,b,strong')].some(x=>x.textContent.trim()==='${k}')); return [c[c.length-1]];`;
        await shotBox(page, js, `ch19-before-${k.replace(/\./g, '-')}`, 6, { dpr: 2 });
      }
      await shotBox(page, el('[data-specimen="s-19-opener"]'), 'ch19-before-opener', 0, { dpr: 2 });
      await ctx.close();
    }
    // ------------------------------------------------------------ B4, BR-1: the lockmark at 1x in a scaled card, crisp and smooth
    if (want('br1')) {
      const { ctx, page } = await open(browser, cfg.now, 1440, 900, 1);
      const found = await page.evaluate(() => {
        const s = [...document.querySelectorAll('[data-specimen^="s-16-"] svg[shape-rendering="crispEdges"], [data-specimen^="s-20-"] svg[shape-rendering="crispEdges"]')]
          .filter((v) => { const r = v.getBoundingClientRect(); return r.width > 4 && r.width < 96; });
        if (!s.length) return null;
        s[0].setAttribute('data-bb-br1', '');
        const r = s[0].getBoundingClientRect();
        return { spec: s[0].closest('[data-specimen]').dataset.specimen, w: r.width, h: r.height, n: s.length };
      });
      meta['br1-find'] = found; save();
      if (found) {
        const js = `const s=document.querySelector('[data-bb-br1]'); return [s];`;
        await page.locator('[data-bb-br1]').first().scrollIntoViewIfNeeded();
        await shotBox(page, js, 'br1-today', 6, { dpr: 1 });
        await page.evaluate(() => document.querySelectorAll('[data-bb-br1]').forEach((s) => s.setAttribute('shape-rendering', 'geometricPrecision')));
        await page.waitForTimeout(150);
        await shotBox(page, js, 'br1-sketch', 6, { dpr: 1 });
        // the card the sign-off sits in, at 1x, for context
        await page.evaluate(() => document.querySelectorAll('[data-bb-br1]').forEach((s) => s.setAttribute('shape-rendering', 'crispEdges')));
        await shotBox(page, `const s=document.querySelector('[data-bb-br1]'); return [s.closest('.oa-app-frame')||s.parentElement];`, 'br1-card-today', 0, { dpr: 1 });
      }
      await ctx.close();
    }
    // ------------------------------------------------------------ B10: forced colors, today and with the frames kept as drawn
    if (want('forced')) {
      for (const [name, fc, css] of [['forced-off', 'none', ''], ['forced-today', 'active', ''], ['forced-sketch', 'active', '.oa-app-art{forced-color-adjust:none}']]) {
        const { ctx, page } = await open(browser, cfg.now, 1440, 900, 2, { forcedColors: fc });
        if (css) await page.addStyleTag({ content: css });
        await page.waitForTimeout(200);
        await shotBox(page, el('#fig-s-16-11-correct .sx-v9'), name, 8, { dpr: 2, forced: fc });
        await shotBox(page, el('#fig-s-23-13-correct .oa-app-plate'), name + '-23', 8, { dpr: 2, forced: fc });
        await ctx.close();
      }
    }
  } finally {
    await browser.close();
    meta._ran = { at: new Date().toISOString(), seconds: Math.round((Date.now() - t0) / 1000), only: cfg.only || null };
    save();
  }
})().catch((e) => { console.error(e); process.exit(1); });
'''


# ================================================================ the kit in scratch (the sketches DR-367 asks from the kit)
# Each patch is made in the scratch copy of the project folder (PROJ), never in the repository; each is a find and replace
# that must match once, so a changed kit stops the run instead of drawing something else.
KIT_PATCHES = [
    ('work/build/app-kit/renderers/substack.mjs', [
        # the wordmark file's shape from the content file (file_shape), so a 21:4 file draws from the same master
        ("const WMF = { w: 3180, h: 288, x: 264, mw: 2652 };", "let WMF = { w: 3180, h: 288, x: 264, mw: 2652 };"),
        ("height: r2(h), red: 'signature', style: `position:absolute;left:${r2(WMF.x * k)}px;top:0` }) + `</div>`;",
         "height: r2((WMF.mh || WMF.h) * k), red: 'signature', style: `position:absolute;left:${r2(WMF.x * k)}px;top:${r2((WMF.y || 0) * k)}px` }) + `</div>`;"),
        ("function wordmark(spec) {\n  const W = page_words(GEN22).A23;",
         "function wordmark(spec) {\n  if (spec.file_shape) WMF = spec.file_shape;\n  const W = page_words(GEN22).A23;"),
        ("`${String(W.alt).replace(/\\.?$/, '.')} The file, 3,180 by 288 px.`",
         "`${String(W.alt).replace(/\\.?$/, '.')} The file, ${WMF.w.toLocaleString('en-US')} by ${WMF.h} px.`"),
        ("export: { name: 'Substack-Wordmark-3180x288',", "export: { name: spec.export_name || 'Substack-Wordmark-3180x288',"),
    ]),
    ('work/build/app-kit/renderers/video-frame.mjs', [
        # L8's place from the content file: sign {top, right} on A21's frames, sign_at {top, right} on A38's
        ("attrs: `data-vf21-part=\"sign\" style=\"right:${q(edge)}px;top:${q(edge)}px\"` }));\n      sign = [PW - edge - sw, edge, sw, sh];",
         "attrs: `data-vf21-part=\"sign\" style=\"right:${q(sg.right ?? edge)}px;top:${q(sg.top ?? edge)}px\"` }));\n      sign = [PW - (sg.right ?? edge) - sw, sg.top ?? edge, sw, sh];"),
        ("const sw = 96, edge = 24, sh = r2(sw * L8_RATIO);\n    parts.push(mark(L8, { cls: 'vf21-sign', width: q(sw), height: q(sh), label: 'Oath & Action', red: 'signature', attrs: `data-vf21-part=\"sign\" style=\"right:${q(edge)}px;top:${q(edge)}px\"` }));",
         "const sw = 96, edge = 24, sh = r2(sw * L8_RATIO), sa = v.sign_at || {};\n    parts.push(mark(L8, { cls: 'vf21-sign', width: q(sw), height: q(sh), label: 'Oath & Action', red: 'signature', attrs: `data-vf21-part=\"sign\" style=\"right:${q(sa.right ?? edge)}px;top:${q(sa.top ?? edge)}px\"` }));"),
        ("const sign = [PW - edge - sw, edge, sw, sh];\n    views.push({ key: v.key,",
         "const sign = [PW - (sa.right ?? edge) - sw, sa.top ?? edge, sw, sh];\n    views.push({ key: v.key,"),
    ]),
]


def kit_specs():
    """The scratch content files: copies of A23, A21 and A38 with the one change each sketch shows."""
    KIT_SPECS.mkdir(parents=True, exist_ok=True)
    for f in KIT_SPECS.glob('*.json'):
        f.unlink()
    specs = ROOT / 'work/build/app-kit/specs'
    a23 = json.loads((specs / 'a23-substack-wordmark.json').read_text())
    # the substack.wordmark row's 1,344 by 256 px (21:4): the 24 px master drawn five times, 1,105 by 120, with 119 and
    # 120 px of Charcoal at its sides (more than the 1.0x clear space, 110 px) and 68 px above and below
    a23.update({'export_date': DAY, 'export_name': 'Substack-Wordmark-Fallback-21x4-1344x256',
                'file_shape': {'w': 1344, 'h': 256, 'x': 120, 'y': 68, 'mw': 1105, 'mh': 120},
                'spec_source': a23['spec_source'] + '; chat 14c board 2 sketch (DR-367): the substack.wordmark row, 1344 by 256 px, 21:4'})
    (KIT_SPECS / 'a23-substack-wordmark-fallback.json').write_text(json.dumps(a23, indent=1, ensure_ascii=False))
    a21 = json.loads((specs / 'a21-video-s04.json').read_text())
    keep = []
    for v in a21['views']:
        if v['key'] == '1920-light-chart':      # DL14-NF1: S04 at scale 2.4 across the graphics-safe box, as A38 draws it
            v = dict(v, scale=2.4, chart={'px': 720, 'x': 96, 'y': 54}, source={'gap': 24, 'x': 96, 'w': 1632},
                     export_name='Video-Frame-S04-Storyboard-0-08-Scale-2-4-Sketch-1920x1080',
                     overlay_name='Video-Frame-S04-Storyboard-0-08-Scale-2-4-Sketch-Safe-Areas-1920x1080')
            keep.append(v)
        if v['key'] == '1080-light':             # AL14-1: the upright frame inside the four platforms' shared zone
            v = dict(v, platform='video.vertical_shared', chart={'px': 408, 'x': 120, 'y': 288},
                     export_name='Video-Frame-S04-Vertical-Shared-Zone-Sketch-1080x1920',
                     overlay_name='Video-Frame-S04-Vertical-Shared-Zone-Sketch-Safe-Areas-1080x1920')
            keep.append(v)
    a21.update({'export_date': DAY, 'views': keep})
    (KIT_SPECS / 'a21-video-s04-sketch.json').write_text(json.dumps(a21, indent=1, ensure_ascii=False))
    a38 = json.loads((specs / 'a38-video-frames.json').read_text())
    views = []
    for v in a38['views']:
        if v['key'] == '1080-title':             # B3: L8 inside the shared safe area's top right, x 792 to 888 from y 288
            views.append(dict(v, sign_at={'right': 192, 'top': 288}, export_name='Video-Title-Frame-L8-Sketch-1080x1920',
                              overlay_name='Video-Title-Frame-L8-Sketch-Safe-Areas-1080x1920'))
        elif v['key'] == '1920-s04':             # B3: L8 wholly above y 54, 18 px from the top, its size unchanged
            views.append(dict(v, sign_at={'right': 24, 'top': 18}, export_name='Video-Frame-S04-Title-Safe-Width-L8-Sketch-1920x1080',
                              overlay_name='Video-Frame-S04-Title-Safe-Width-L8-Sketch-Safe-Areas-1920x1080'))
        else:
            views.append(dict(v, export_name=v['export_name'].replace('-1080x1920', '-Scratch-1080x1920').replace('-1920x1080', '-Scratch-1920x1080'),
                              overlay_name=v['overlay_name'].replace('-Safe-Areas', '-Scratch-Safe-Areas')))
    a38.update({'export_date': DAY, 'views': views})
    (KIT_SPECS / 'a38-video-frames-sketch.json').write_text(json.dumps(a38, indent=1, ensure_ascii=False))


L8_IN = {'right': 192, 'top': 288}     # CB-M1: L8 at the shared safe area's top right, x 792 to 888 from y 288
L8_DROP = 59                             # the chart moved down by L8's 35 px and a 24 px gap, where L8 meets S04's top row


def kit_l8(moved):
    """CB-M1: L8 inside the shared safe area on every upright frame kind, A38's five and A21's chart frame on the shared
    row; with moved, the chart frames' S04 starts 59 px lower, under L8. Writes its own spec, out and export folders."""
    tag = 'l8-moved' if moved else 'l8'
    d = BB / f'kit-specs-{tag}'
    shutil.rmtree(d, ignore_errors=True)
    d.mkdir(parents=True)
    specs = ROOT / 'work/build/app-kit/specs'
    a38 = json.loads((specs / 'a38-video-frames.json').read_text())
    views = []
    for v in a38['views']:
        if not v['key'].startswith('1080-'):
            continue
        if moved and 's04' not in v['key']:
            continue
        v = dict(v, sign_at=L8_IN, export_name=v['export_name'].replace('-1080x1920', f'-{tag.title()}-Sketch-1080x1920'),
                 overlay_name=v['overlay_name'].replace('-Safe-Areas', f'-{tag.title()}-Sketch-Safe-Areas'))
        if moved and v.get('chart'):
            v['chart'] = dict(v['chart'], y=v['chart']['y'] + L8_DROP)
        views.append(v)
    a38.update({'export_date': DAY, 'views': views})
    (d / 'a38-video-frames-l8.json').write_text(json.dumps(a38, indent=1, ensure_ascii=False))
    a21 = json.loads((specs / 'a21-video-s04.json').read_text())
    keep = []
    for v in a21['views']:
        if v['key'] == '1080-light':
            v = dict(v, platform='video.vertical_shared', chart={'px': 408, 'x': 120, 'y': 288 + (L8_DROP if moved else 0)},
                     sign=dict(v.get('sign') or {}, **L8_IN),
                     export_name=f'Video-Frame-S04-Vertical-Shared-Zone-{tag.title()}-Sketch-1080x1920',
                     overlay_name=f'Video-Frame-S04-Vertical-Shared-Zone-{tag.title()}-Sketch-Safe-Areas-1080x1920')
            keep.append(v)
    a21.update({'export_date': DAY, 'views': keep})
    (d / 'a21-video-s04-l8.json').write_text(json.dumps(a21, indent=1, ensure_ascii=False))
    out, exp = BB / f'kit-out-{tag}', BB / f'kit-exports-{tag}'
    for x in (out, exp):
        shutil.rmtree(x, ignore_errors=True)
        x.mkdir(parents=True)
    cmd = ['flock', str(LOCK), 'node', 'work/build/app-kit/oa-app.mjs', 'build', 'A38', 'A21', '--spec-dir', str(d),
           '--exports', str(exp), '--no-plates', '--out', str(out), '--date', DAY]
    print(' '.join(cmd))
    return subprocess.run(cmd, cwd=PROJ, env=dict(os.environ, TMPDIR=str(BB / 'tmp'))).returncode


def l8_measures(tag):
    """What L8 meets on each frame: the words whose boxes come within 24 px of L8's box, from the kit's own word list."""
    out = {}
    for app in ('a38', 'a21'):
        f = BB / f'kit-out-{tag}' / app / 'facts.json'
        if not f.exists():
            continue
        for v in json.loads(f.read_text())['views']:
            sg = v['parts'].get('sign')
            if not sg:
                continue
            x0, y0, x1, y1 = sg[0], sg[1], sg[0] + sg[2], sg[1] + sg[3]
            near = []
            words = v['words']
            if isinstance(words, int):    # A21's facts count its words; its chart is A38's version A drawing at the same place
                a38 = json.loads((BB / f'kit-out-{tag}' / 'a38' / 'facts.json').read_text())['views']
                words = [w_ for x in a38 if x['key'] == '1080-s04-whole' for w_ in x['words'] if w_.get('part') == 'chart' or w_.get('svg')]
            for wd in words:
                if wd.get('part') == 'sign':
                    continue
                for r in wd['rects']:
                    gx = max(r[0] - x1, x0 - (r[0] + r[2]), 0)
                    gy = max(r[1] - y1, y0 - (r[1] + r[3]), 0)
                    gap = max(gx, gy)
                    if gap < 24:
                        near.append({'text': wd['text'][:40], 'part': wd.get('part'), 'gap': round(gap, 1), 'rect': [round(c) for c in r]})
                        break
            ink = v['parts'].get('ink')
            out[f'{app.upper()} {v["key"]}'] = {'sign': [round(c, 1) for c in sg], 'near': near, 'faults': v.get('faults', []),
                                                'ink_top': round(ink[1], 1) if ink else None,
                                                'caption_top': round(v['parts']['captions'][1], 1) if v['parts'].get('captions') else None,
                                                'source_end': v.get('source_end')}
    return out


def kit_s95():
    """CB-M2: S95's card with W5b's line, drawn by the chart kit from scratch copies of s95.json (today's, to prove the
    run, and W5b's), and A36 drawn by the application kit with its cut extended to "Chart:" in the scratch copy's
    social.mjs and s95.json. Each folder is the board builder's scratch; the repository's kits are never written."""
    s95 = json.loads((ROOT / 'work/build/chart-kit/specs/s95.json').read_text())
    w5b = json.loads(json.dumps(s95))
    w5b['labels']['card_source'] = W['W5_card']
    w5b['card']['post'] = s95['card']['post'] + ' ' + W['W5_post']
    rc = 0
    for tag, spec in (('today', s95), ('w5b', w5b)):
        d = BB / f'chart-specs-{tag}'
        shutil.rmtree(d, ignore_errors=True)
        d.mkdir(parents=True)
        (d / 's95.json').write_text(json.dumps(spec, indent=1, ensure_ascii=False))
        out = BB / f'chart-out-{tag}'
        shutil.rmtree(out, ignore_errors=True)
        cmd = ['flock', str(LOCK), 'node', 'work/build/chart-kit/oa-chart.mjs', 'build', str(d / 's95.json'), '--grounds', 'newsprint',
               '--no-sweep', '--out', str(out)]
        print(' '.join(cmd))
        rc |= subprocess.run(cmd, cwd=PROJ, env=dict(os.environ, TMPDIR=str(BB / 'tmp'))).returncode
    # A36: the scratch copy's s95.json takes W5b's card, and app_a36() cuts the card's line up to "Chart:"
    (PROJ / 'work/build/chart-kit/specs/s95.json').write_text(json.dumps(w5b, indent=1, ensure_ascii=False))
    f = PROJ / 'work/build/app-kit/renderers/social.mjs'
    t = f.read_text()
    old, new = "card_text.match(/Every state’s rate:.*?Table 7\\./)", "card_text.match(/Every state’s rate:.*?(?=\\s*Chart:)/)"
    if new not in t:
        if t.count(old) != 1:
            sys.exit('social.mjs: the A36 cut matches %d times' % t.count(old))
        f.write_text(t.replace(old, new))
    d = BB / 'kit-specs-a36'
    shutil.rmtree(d, ignore_errors=True)
    d.mkdir(parents=True)
    a36 = json.loads((ROOT / 'work/build/app-kit/specs/a36-instagram-story.json').read_text())
    a36['export_date'] = DAY
    (d / 'a36-instagram-story.json').write_text(json.dumps(a36, indent=1, ensure_ascii=False))
    out, exp = BB / 'kit-out-a36', BB / 'kit-exports-a36'
    for x in (out, exp):
        shutil.rmtree(x, ignore_errors=True)
        x.mkdir(parents=True)
    cmd = ['flock', str(LOCK), 'node', 'work/build/app-kit/oa-app.mjs', 'build', 'A36', '--spec-dir', str(d), '--exports', str(exp),
           '--no-plates', '--out', str(out), '--date', DAY]
    print(' '.join(cmd))
    rc |= subprocess.run(cmd, cwd=PROJ, env=dict(os.environ, TMPDIR=str(BB / 'tmp'))).returncode
    return rc


def kit_a01():
    """CB-S3: A01 drawn by the application kit from scratch copies of its content file, today's (to prove the run) and
    one with the editor's three-line source line and alt."""
    a01 = json.loads((ROOT / 'work/build/app-kit/specs/a01-instagram-portrait.json').read_text())
    rc = 0
    for tag in ('today', 'three-line'):
        spec = dict(a01, export_date=DAY)
        if tag == 'three-line':
            spec.update(source=W['A01_source'], alt=W['A01_alt'], export_name='Studio-Sample-Instagram-Portrait-Three-Line-Source-Sketch-1080x1350')
        d, out, exp = BB / f'kit-specs-a01-{tag}', BB / f'kit-out-a01-{tag}', BB / f'kit-exports-a01-{tag}'
        for x in (d, out, exp):
            shutil.rmtree(x, ignore_errors=True)
            x.mkdir(parents=True)
        (d / 'a01-instagram-portrait.json').write_text(json.dumps(spec, indent=1, ensure_ascii=False))
        cmd = ['flock', str(LOCK), 'node', 'work/build/app-kit/oa-app.mjs', 'build', 'A01', '--spec-dir', str(d), '--exports', str(exp),
               '--no-plates', '--out', str(out), '--date', DAY]
        print(' '.join(cmd))
        rc |= subprocess.run(cmd, cwd=PROJ, env=dict(os.environ, TMPDIR=str(BB / 'tmp'))).returncode
    return rc


def kit(args):
    if not (PROJ / 'work/build/app-kit/oa-app.mjs').exists():
        sys.exit(f'no scratch copy at {PROJ}: cp -r work CLAUDE.md into it first')
    for rel, subs in KIT_PATCHES:
        f = PROJ / rel
        s = f.read_text()
        for old, new in subs:
            if new in s:
                continue
            if s.count(old) != 1:
                sys.exit(f'{rel}: a patch matches {s.count(old)} times: {old[:80]}')
            s = s.replace(old, new)
        f.write_text(s)
    kit_specs()
    if not gate_ok():
        sys.exit('the browser gate says wait; run again later')
    (BB / 'tmp').mkdir(exist_ok=True)
    if args.only == 'a01':
        sys.exit(kit_a01())
    if args.only == 's95':
        sys.exit(kit_s95())
    if args.only in ('l8', 'l8-moved'):
        rc = kit_l8(args.only == 'l8-moved')
        (BB / f'{args.only}-measures.json').write_text(json.dumps(l8_measures(args.only), indent=1, ensure_ascii=False))
        sys.exit(rc)
    if args.only == 'A23-today':
        # today's A23, its content file copied unchanged, so the header views of both files come from the same kit
        d = BB / 'kit-specs-a23-today'
        shutil.rmtree(d, ignore_errors=True)
        d.mkdir(parents=True)
        shutil.copy(ROOT / 'work/build/app-kit/specs/a23-substack-wordmark.json', d / 'a23-substack-wordmark.json')
        out, exp = BB / 'kit-out-a23-today', BB / 'kit-exports-a23-today'
        for x in (out, exp):
            shutil.rmtree(x, ignore_errors=True)
            x.mkdir(parents=True)
        cmd = ['flock', str(LOCK), 'node', 'work/build/app-kit/oa-app.mjs', 'build', 'A23', '--spec-dir', str(d),
               '--exports', str(exp), '--no-plates', '--out', str(out), '--date', DAY]
        print(' '.join(cmd))
        sys.exit(subprocess.run(cmd, cwd=PROJ, env=dict(os.environ, TMPDIR=str(BB / 'tmp'))).returncode)
    for d in ((KIT_EXP, KIT_OUT) if args.only in ('', 'A23,A21,A38') else ()):   # the other runs keep their own folders
        shutil.rmtree(d, ignore_errors=True)
        d.mkdir(parents=True)
    ids = args.only.split(',') if args.only else ['A23', 'A21', 'A38']
    cmd = ['flock', str(LOCK), 'node', 'work/build/app-kit/oa-app.mjs', 'build', *ids, '--spec-dir', str(KIT_SPECS),
           '--exports', str(KIT_EXP), '--no-plates', '--out', str(KIT_OUT), '--date', DAY]
    tmp = BB / 'tmp'
    tmp.mkdir(exist_ok=True)
    print(' '.join(cmd))
    r = subprocess.run(cmd, cwd=PROJ, env=dict(os.environ, TMPDIR=str(tmp)))
    sys.exit(r.returncode)


# ================================================================ main

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--capture', action='store_true')
    ap.add_argument('--kit', action='store_true')
    ap.add_argument('--only', default='')
    ap.add_argument('--draft', action='store_true', help='build with slots open (the text check names them and passes)')
    args = ap.parse_args()
    if args.capture:
        capture(args)
        return
    if args.kit:
        kit(args)
        return
    build(args)


if __name__ == '__main__':
    main()
