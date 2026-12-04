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
        'why': 'A source line no phone can read is not one a viewer meets; the creative director recommends B.',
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
        'why': 'A promise the rules guarantee is safe to print; a schedule no one has set is not.',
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
        'what': ('Rule 22.8 sets the working email in Helvetica and Arial, the fonts every mail app has, so in an inbox '
                 'our own type shows only in the masthead image. Some mail apps draw web fonts and others fall back.'),
        'rec': 'Keep Helvetica and Arial now. At Phase 5, weigh Inter for the mail apps that draw web fonts, with Helvetica behind it.',
        'why': 'The email reads the same in every app today, and Inter can be tried when the newsletter relaunches.',
        'see': 'x-a7',
    },
    {
        'id': 'A8', 'grp': 'A', 'title': 'Measure notes as legend lines under their frames',
        'codes': 'CD-S1, the rescore’s CD2-S3; the register’s row CD-S1 (CD2-S3)',
        'what': ('In six plates, the notes that say where a size was measured are drawn inside the 1440 px page frames. '
                 'The guide shows those frames at 50 percent, so the notes print at 3 to 6 px.'),
        'rec': 'Each note becomes a legend line under its frame, in the editor’s words, in the apply pass after board 2.',
        'why': 'A note a reader cannot read carries no information; a line under the frame prints at the text size.',
        'see': 'x-a8',
    },
    {
        'id': 'A9', 'grp': 'A', 'title': 'Content files that carry their own words for the carousel and the Substack still',
        'codes': 'PR-M1 part 2; the production reader’s “For Dustin”',
        'what': ('A producer can now make a card or a video from a content file of their own. A TikTok carousel or a '
                 'Substack chart still for another chart still needs the engineer, since only the video’s content file '
                 'carries its own words; the kit’s README says so.'),
        'rec': 'Chat 16, with the kit’s other Phase 5 work.',
        'why': 'Each is a new renderer type, safer built with the kit’s other Phase 5 work than inside an approval board.',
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
        'why': ('A spoken question serves a viewer who cannot see the frame, and a dated step is one a viewer can still '
                'take; the voice line says why it follows a video about voting.'),
        'see': 'x-b1',
    },
    {
        'id': 'B2', 'grp': 'B', 'byname': True, 'title': 'Chapter 16’s video frames: keys, the chart’s width and the upright frame’s zone',
        'codes': 'DD14-NF1 with EQ14-2; DL14-NF1; AL14-1 with RL14-2',
        'what': ('Three proposals for A21, chapter 16’s video frames. Rule 16.11’s overlay labels are sized by hand and '
                 'are the loudest words in the frame, where chapter 23 draws numbered keys with a legend under the frame. '
                 'A21’s storyboard draws S04 452 px wide at scale 2, about half the width the frame allows, where A38 draws '
                 'it at scale 2.4 across the graphics-safe box. A21’s upright frame keeps TikTok’s and Instagram’s margins, '
                 'so posted as a YouTube Short its right-hand labels, ending at x 960, sit inside the 192 px Google keeps '
                 'clear at the right.'),
        'rec': ('All three, each as its register row suggests: numbered keys and a legend on Rule 16.11’s plates and '
                'A21’s overlays; S04 at scale 2.4 in A21’s storyboard; and A21’s upright frame inside the shared zone A38 '
                'uses, so the one frame posts to all four platforms.'),
        'why': 'Chapters 16 and 23 then draw the same video the same way.',
        'see': 'x-b2',
    },
    {
        'id': 'B3', 'grp': 'B', 'byname': True, 'title': 'L8 in a video frame’s top right corner (Rule 12.3)',
        'codes': 'The craft reader’s “For Dustin”; the register’s row L8 in a vertical video’s corner',
        'what': ('Rule 12.3 sets L8, our monogram, 24 px in from a video frame’s edges. On the upright frames of A21 and '
                 'A38 it sits at y 24 to 57, inside the top 14 percent Meta’s ad guide asks to keep free of logos, where '
                 'the apps draw their own top icons (the craft reader’s knowledge, not measured). On the landscape frames '
                 'its foot crosses the safe area’s top edge by 3 px, at y 57 against 54.'),
        'rec': 'On upright frames, sign inside the shared safe area’s top right; on landscape frames, keep L8 wholly above y 54.',
        'why': 'The mark then stays clear of what each app draws over a frame.',
        'see': 'x-b3',
    },
    {
        'id': 'B4', 'grp': 'B', 'byname': True, 'title': 'Chapter 16’s leftovers: A01’s alt and source line, the switches, the scaled lockmark',
        'codes': 'AL13b-8 (A01), PR-S9 (A01), AL13b-7 (the approved chapters), BR-1 (the approved chapters)',
        'what': ('Four small faults in approved chapters, each already fixed in chapters 22 and 23. A01’s alt ends “and the '
                 'lockmark”, a studio word in an alt a platform posts. A01’s short source line sets in five lines, where '
                 'Rule 23.2 asks three or fewer. In chapters 16, 20 and 21, a plate with more than one “Show the safe '
                 'areas” switch gives them one name, so nothing says which picture each serves. In chapters 16 and 20’s '
                 'plates that draw a card below true size, the lockmark keeps crisp edges, which break its links on a 1x '
                 'screen.'),
        'rec': ('A01’s alt ends “Signed at the lower right with the Oath & Action mark.”; A01’s source line sets in three '
                'lines or fewer; chapters 16, 20 and 21 name their switches as chapters 22 and 23 do; and the lockmark '
                'draws with smooth edges (geometricPrecision) in scaled views, its exports unchanged.'),
        'why': 'One word, one source-line limit and one switch form then serve every chapter.',
        'see': 'x-b4',
    },
    {
        'id': 'B5', 'grp': 'B', 'byname': True, 'title': 'Chapter 20’s files table draws “1080x1350” as “1080×1350”',
        'codes': 'CD-S11 (chapter 20)',
        'what': ('Inter’s contextual alternates turn the x between two numbers into a multiplication sign, so the table '
                 'prints a file name no file has. Chapters 22 and 23 set file names with them off.'),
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
        'rec': 'Accept the move, and give 1.4.2 the editor’s sentence (W2).',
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
        'codes': 'NB-1; the evidence reader’s “For Dustin” 3; D4-926',
        'what': ('Rule 01.9 allows no more than one example in four from any one of the atlas’s ten domains, counted '
                 'within a chapter. Chapter 22 holds four domains only if a step counts with the post or email it ends, as '
                 'chat 13b counted. Counted as five separate examples, one domain holds two of five, and counted as '
                 'charts alone, the chapter holds three. Until you answer, the count reads a step with what it ends.'),
        'rec': ('Count a step as an example, hold every chapter to the limits, and bring chapter 22 to four domains with '
                'S20’s finding in a welcome email (D4-573); Rule 01.9 gains the editor’s sentence (W6).'),
        'why': 'One way of counting then holds in every chapter, with no example swapped to even a side (DR-93).',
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
        'why': 'A chart’s ground is set by its data, and the approved kit already passed its own review.',
        'see': 'x-b9',
    },
    {
        'id': 'B10', 'grp': 'B', 'byname': True, 'title': 'Forced colors repaint every kit frame',
        'codes': 'The accessibility reader’s “For Dustin”; the register’s row Forced colors in the kit’s frames',
        'what': ('In a forced-colors mode, which Windows’ contrast themes use, the browser repaints every kit frame in system '
                 'colors, the approved chapters’ frames included. A frame’s Newsprint ground and its Charcoal band both '
                 'turn black, so the band its alt names no longer shows. The words, overlays, numerals and switches stay '
                 'readable.'),
        'rec': 'forced-color-adjust: none on .oa-app-art at the next shared kit change, so a frame shows as drawn, as an image does.',
        'why': 'A frame stands for a picture we post, and a picture keeps its colors in that mode.',
        'see': 'x-b10',
    },
    # ---------------------------------------------------------------- group C (one item, each line with its default)
    {
        'id': 'C1', 'grp': 'C', 'title': 'Low and information-only items, each with its default',
        'codes': 'DD14-NF2 with RL14-5; EQ14-1 and EQ14-3; CD2-S1 and CD2-S2; CD-S11; S04’s two labels; DF3 and CR-11',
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
    # check-dimensions.py: it reads every export against its platform row and writes nothing
    r = subprocess.run(['python3', '-I', 'work/build/app-kit/check-dimensions.py'], cwd=ROOT, capture_output=True, text=True)
    I['dims_text'] = r.stdout
    I['dims'] = {}
    for line in r.stdout.splitlines():
        m = re.match(r'^(PASS with waiver|PASS|FAIL)\s+(\S+)\s+\[([^\]]+)\]\s+(.*)$', line.strip())
        if m:
            I['dims'].setdefault(m.group(2), []).append({'verdict': m.group(1), 'row': m.group(3), 'measured': m.group(4).strip()})
    tail = [ln for ln in r.stdout.splitlines() if re.match(r'^\d+ of \d+ exports pass', ln.strip())]
    I['dims_summary'] = tail[-1].strip() if tail else ''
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
    if x.get('overlay'):
        twin = file.replace('-Safe-Areas', '')
        base = export_alt(twin)
        legend = ' '.join(f'{k["n"]}: {k["words"]}' for k in x.get('legend', []))
        return f'{base} With the safe areas drawn over it, each numbered: {legend}'
    return None


DIMS_STATUS = {'read': 'read on the platform’s page', 'search-result': 'from a search result', 'not-found': 'not found, so the studio chose',
               'measured': 'measured', 'studio-choice': 'the studio’s choice', 'platform': 'the platform’s figure'}


def dims_line(file):
    rows = I['dims'].get(file, [])
    if not rows:
        return ''
    parts = []
    for r in rows:
        m = re.match(r'([\w.]+|None): (.*?); (.*)$', r['row'])
        verdict = 'passes' if r['verdict'] == 'PASS' else ('passes with a named waiver' if 'waiver' in r['verdict'] else 'fails')
        if m and m.group(1) != 'None':
            st = ', '.join(DIMS_STATUS.get(s.strip(), s.strip()) for s in m.group(3).split(','))
            parts.append(f'<code>{e(m.group(1))}</code> {verdict} ({e(m.group(2).replace(" x ", " by "))}; {e(st)})')
        else:
            parts.append(f'a studio proof with no platform row, {verdict}')
    return 'Size check: ' + '; '.join(parts) + '.'


# ================================================================ pictures

SAVED = {}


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


def wide_fig(fn, pw, ph, alt, cap, dpr=1):
    """A file wider than the column: at true size in a box that scrolls sideways, with a fitted view beside it."""
    w, h = round(pw / dpr), round(ph / dpr)
    short = re.sub(r'\s+', ' ', alt.split(':')[0])[:120]
    return (f'<figure class="pic widefile"><div class="scrollbox" tabindex="0" role="region" aria-label="{e(short)}, at true size; '
            f'scroll sideways to see all of it"><img src="img/{fn}" width="{w}" height="{h}" loading="lazy" decoding="async" '
            f'alt="{e(alt)}"></div><div class="fitted"><img src="img/{fn}" width="{w}" height="{h}" loading="lazy" decoding="async" '
            f'alt="The same file fitted to the column: {e(short)}."></div><figcaption>{cap} <span class="note">At true size in the box, '
            f'which scrolls sideways; fitted to the column under it.</span></figcaption></figure>')


def labels(*ls):
    return ''.join(f'<span class="label">{e(x)}</span>' for x in ls)


def slot(text):
    SLOTS_OPEN.append('picture')
    return f'<div class="slot" role="note"><p class="slot-k">To come</p><p>{text}</p></div>'


def plain(s):
    return re.sub(r'<[^>]+>', '', s)


def stem(file):
    return re.sub(r'^\d{8}_', '', Path(file).stem)


def exp_fig(file, cap='', alt=None, before=False, tag=None, name=None):
    """An export at true size (file px = CSS px), with its alt and size line; before=True reads the before tree."""
    src = (BEFORE_EXP if before else EXP) / file
    if not src.exists():
        return slot(f'The file {e(file)} is not in {"the before tree" if before else "the exports folder"}.')
    fn, pw, ph = save_webp(src, stem(file) + ('-Before' if before else '') + (f'-{name}' if name else ''))
    a = alt or export_alt(file) or f'The file {file}.'
    sz = f'{n(pw)} by {n(ph)} px'
    lab = labels(*(tag or (['Before, chat 14’s file'] if before else [])))
    c = f'{lab}<span class="fname">{e(file)}</span>, {sz}. {cap} ' + ('' if before else dims_line(file))
    if pw > COL:
        return wide_fig(fn, pw, ph, a, c)
    return fig(fn, pw, ph, a, c)


def cap_fig(key, name, alt, cap, dpr=1, tag=None, link=True):
    """A capture from the browser batch, at the size it was drawn (CSS px = capture px / dpr)."""
    p = CAPS / f'{key}.png'
    if not p.exists():
        return slot(f'The capture {e(key)} has not been made yet.')
    fn, pw, ph = save_webp(p, name)
    c = labels(*(tag or [])) + cap
    if pw / dpr > COL:
        return wide_fig(fn, pw, ph, alt, c, dpr)
    return fig(fn, round(pw / dpr), round(ph / dpr), alt, c, link=link)


def row(*figs, cls='cmp'):
    return f'<div class="{cls}">' + ''.join(figs) + '</div>'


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
    for d in (KIT_EXP, KIT_OUT):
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
