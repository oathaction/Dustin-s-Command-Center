"""The fresh-eyes synthesis: every finding's place in the plan, and the tables the report and the board read (DR-458).

Usage, from the project folder:
  python3 -I work/build/scripts/fresh-eyes/fe_synthesis.py [--check] [--json FILE] [--md FILE]

The main session wrote MAP, MOVES and BUNDLES below after reading all 253 findings. MAP gives each finding one outcome:
  A    inside approved scope; made in the apply pass after Dustin approves the plan
  A2   inside approved scope, example copy or spacing inside an approved export; the export is drawn again
  G    an answer Dustin has already given and no chat has made
  B    approved work, by name: the bundle it belongs to (B01 to B39)
  C    locked identity, by name (C1 to C6)
  D    left for Dustin's finishing pass (DR-454)
  H    held for another step: 17 (Phase 5's first chat), R (relaunch), V (the atlas's V7.1 list), P (a printed proof)
  X    declined, with the reason
--check proves every finding has exactly one outcome and every bundle has members. --json writes the merged data for the
board's builder; --md writes the tables the report includes.
"""
import argparse
import json
import re
import subprocess
import sys
from collections import OrderedDict, defaultdict

MOVES = OrderedDict([
    (1, 'Say what Oath & Action is at every door'),
    (2, 'Put the name on everything that travels'),
    (3, 'End every piece on the step, and show how to take it'),
    (4, 'Start from the reader’s question and words'),
    (5, 'Make the guide and the kit keep their own rules'),
    (6, 'Hold the brand’s labels to its own tests'),
    (7, 'Bring the drawing up to the reader'),
    (8, 'Finish the report and the print pieces at the level of their best pages'),
    (9, 'Draw each mark once for the screens people use, and protect the beak'),
    (10, 'Let motion direct the eye, and time the video by the voice'),
])

# code: (move, title, what it changes by name, sketch on the board, the studio's recommendation)
BUNDLES = OrderedDict([
    ('B01', (1, 'The home page’s first screen', 'Rule 20.6 and export A06', True, 'Yes')),
    ('B02', (1, 'The home page’s frame', 'Rules 20.1, 18.4 and 20.6, DR-204, exports A04 and A06', True, 'Yes: the theme switch moves to a fifth footer group, each pillar cell becomes a link, each tracker gives its steps in words, and each card carries Rule 23.2’s short source line with the full line on the piece’s own page')),
    ('B03', (1, 'An About page, and the footer’s list', 'Chapter 20’s scope (a tenth page), Rule 20.3 and export A05', True, 'Yes, with labeled slots for the facts only you hold')),
    ('B04', (1, 'The profile bios and the table of places', 'Rule 23.4 and Rule 02.23’s table', False, 'Yes: the reader promise, then the tagline')),
    ('B05', (2, 'The name on every card', 'DR-372 (ampersand B on no card); Rules 08.2, 23.2 and 23.7; the cards of A33 to A36, A40 and A43', True, 'Yes: the wordmark in the foot band, the lockmark kept, and on a series’ last slide the slide count on the wordmark’s row. It brings the wordmark’s own ampersand onto every card, which DR-372 ruled out')),
    ('B06', (2, 'The name in video', 'Rules 23.14 and 23.16, Rule 12.3 as DR-382 set it; exports A38 and A39', True, 'Yes: the thumbnail carries the wordmark 80 px tall or more on its 1920 px layout, the upright end frame carries it, and the host’s plate names us')),
    ('B07', (3, 'The end frame says where to act', 'Rule 23.12’s "Address and handle" row; A38’s end frames', True, 'Yes, with the upright line at 36 px on two lines and the step at 72 px')),
    ('B08', (3, 'A series ends on a step', 'DR-372 (the hinge divider draws ampersand B on a card); Rules 02.24, 23.3, 23.7, 23.19 and 23.23; exports A35, A40 and A43', True, 'Yes')),
    ('B09', (3, 'An Act piece shows how', 'Rules 01.22, 20.7 and 20.8; exports A07 and A08', True, 'Yes, with "In short" in the intro’s place on a phone')),
    ('B10', (4, 'The atlas home turns to face the reader', 'Rules 21.1, 21.2 and 21.3; exports A11 and A20', True, 'Yes: the questions come before the drawing in the markup at every width, and a pressed question answers beside the reader')),
    ('B11', (4, '"Illustrative" says what it means the first time', 'Rule 13.8 and house rule H03; the first label on each published piece and kit specimen', True, 'Yes, for published pieces and the kit’s specimens, with a short form on the explainer’s front; the guide’s own plates keep the one word, which Where to start defines')),
    ('B12', (4, 'The reader’s words', 'Rule 02.26’s sheet, chapter 02’s opener and a new plate in chapter 02, export A16, Rule 15.22’s title and two approved code sets', False, 'Yes')),
    ('B13', (5, 'The poster', 'Export A48 (DR-424, DR-425, DR-436), Rule 25.7, and Rule 02.27’s failure plate', True, 'Yes: "You get 90 seconds." at 272 pt, an access line, the standfirst and the question line. The board draws three headlines, and "as recommended" takes this one')),
    ('B14', (5, 'Chapter 19 closes its open criteria and checks every product', 'Rules 19.1, 19.7 and 19.9 (DR-213), with one row each in chapters 02 and 20 and two in chapter 18', False, 'Yes')),
    ('B15', (5, 'The front pages', 'The colophon (DR-442), Where to start (DR-443), the cover, and the order of chapter 01’s opening plates', True, 'Yes')),
    ('B16', (6, 'The atlas’s three part questions', 'DR-35; Rule 21.2; exports A11, A17 and A20', True, 'Yes, with the three questions in the table below, which "as recommended" takes')),
    ('B17', (6, 'The atlas’s coded keys say whose words they are', 'Rule 13.11’s plate and the keys of charts S03, S08 and S09', False, 'Yes')),
    ('B18', (6, 'One form for every law and bill', 'House rule H12 (DR-82), Rule 01.24’s example, the tracker’s name on A06, and the labels of S02 and S30', False, 'Yes')),
    ('B19', (6, 'Titles that claim what their count holds', 'The approved titles and notes of S10, S25, S27, S76 and S106, house rule H09 (DR-64) and the LinkedIn card', False, 'Yes for S10, S27, S76, S106 and the card. S25’s title and H09’s sentence would be the first exception to DR-64, so both come to you on Phase 5 board 1 with the monthly series drawn')),
    ('B20', (6, 'The editor’s disclosure', 'DR-100, DR-223 and DR-357; Rules 01.22 and 01.23; exports A45, A46 and A47', False, 'Yours alone: four options in section 8. Your earlier answers stand until you say otherwise')),
    ('B21', (7, 'Charts: the drawing sooner', 'Rules 14.2 and 14.10; the approved titles and measure lines of the charts named; the kit’s title guard', True, 'Yes to the rule rows now, with a title’s aim at 16 words and its limit at 20; each moved title comes to you before and after on Phase 5 board 1, with the data refresh')),
    ('B22', (7, 'Charts: nine drawings and one target', 'The approved drawings of S11, S14, S15, S16, S34, S45, S56, S65 and S94, and kit.css', False, 'Yes to the direction; each redraw comes to you before and after on Phase 5 board 1')),
    ('B23', (7, 'Cards that carry the data', 'Rules 23.2, 23.7, 23.9 and 23.10; exports A33 to A36; D4-864’s headlines', True, 'Yes: the figure becomes the card’s largest type, the chart card’s plot grows, the story names its figures and three headlines state their finding. The comparison drawn on a one-figure card is left out')),
    ('B24', (8, 'Research brief 01: the record in order', 'Export A44, pages 10 to 13, 16 and 19; charts S100 and S110; Rules 24.9 and 24.12', True, 'Yes')),
    ('B25', (8, 'Research brief 01: the person kept to the last page', 'DR-353’s worked example; export A44, pages 1, 3 to 5, 7, 13, 14, 16 and 17; chart S110’s label; the brief’s title; Rule 24.10', True, 'Yes, with the cover’s title as "Who sets the hours?"')),
    ('B26', (8, 'Display type: a word space, and the letter after r', 'DR-425 (Rule 06.4 keeps its words; the poster’s spacing); Rules 06.4 and 24.2; every headline in the title, section and figure styles', True, 'Yes, at +0.025 em with the letter after r repaired')),
    ('B27', (8, 'The press files', 'Rules 24.7, 24.13 and 25.9; D4-1102; the press PDFs of A44 to A49', False, 'Yes')),
    ('B28', (8, 'The explainer, the slides and the letterhead', 'Exports A45, A46 and A47; Rules 25.3, 25.4 and 25.5', True, 'Yes')),
    ('B29', (9, 'Every large B keeps its beak', 'Rule 04.8 and its title, Rules 12.2, 12.4 and 24.5 (DR-117); export A44, page 1, and its contents list', True, 'Yes: the board draws the cover two ways beside today’s, and "as recommended" takes the one section 8 names')),
    ('B30', (9, 'The marks on dense screens and in print', 'Rules 03.4, 03.6, 04.1, 04.7 and 08.2; chapter 03’s opener', True, 'Yes')),
    ('B31', (10, 'Rule 17.6: the red mark moves first', 'Rule 17.6 and its two players', True, 'Yes for the lever. The hinge keeps today’s order, on sight of both orders as frames')),
    ('B32', (10, 'The video rules', 'Rules 16.10, 16.11 and 23.13; DR-380 and DR-381; exports A21 and A38 with their caption files', True, 'Yes, with one pace and one caption length once the research lead reads a published captioning guideline. "As recommended" trims about 25 words and holds 65 seconds, and you may choose a longer cut')),
    ('B33', (5, 'The guide’s own search, and a faster load', 'The guide’s shell and chapter 20’s long plates', False, 'Yes')),
    ('B34', (0, 'The loop page’s drawing at one and a half times', 'Exports A14 and A19; chapter 21’s loop plates', False, 'Hold until the apply pass weighs the page: it costs about 30,000 bytes for each set of frames')),
    ('B35', (9, 'The icons at the sizes they live at', 'The pillar icons CL-019 to CL-022 (DC-02, DR-111), Rules 09.3, 10.4 and 10.9 (DR-179, DR-209), the 24 px fits of CL-032 and CL-039, and the Search icon (DR-168)', True, 'Yes: the shapes stay as approved and Act keeps today’s size; the line and the pixel fit change')),
    ('B36', (9, 'The Act icon as a person taking part', 'The Act icon, CL-022, which you chose twice with its set', True, 'No, as drawn. The creative director refuses the raised palm: it is the gesture of an oath, on the pillar that stands for action, and a palm held forward also says stop. B35 gives Act the 2 px line at today’s size. If you want the picture reopened, the studio briefs two other drawings of a person taking part')),
    ('B37', (5, 'Chapter 26: the token table hands over the name the chapter teaches', 'Rules 06.10, 26.5 and 26.7 (Gate 2) and chapter 26’s opener', False, 'Yes; its apply chat shows you the drawing before it lands')),
    ('B38', (8, 'The report reader: a way to jump, a full size that shows a page, words first on a phone', 'The reader’s design, approved with chapter 24 (G4-01), and Rule 18.21’s control', True, 'Yes; its apply chat shows you the drawing before it lands')),
    ('B39', (8, 'Three covers side by side: the look of a series', 'A new plate beside Rule 24.5’s, with two invented issues labeled Illustrative', True, 'Hold: neither new cover passes Rule 05.1 as drawn. It returns when the one-figure form has a specification that passes and a photograph exists')),
    ('C1', (9, 'The lockmark: smooth masters on the approved proportions', 'Locked identity: the lockmark’s geometry (DR-131, DR-181)', True, 'Yes, with today’s 16 px master kept from 16 to 23 px')),
    ('C2', (9, 'The wordmark’s 16 px and 24 px masters redrawn', 'Locked identity: the wordmark’s small masters', True, 'Yes, on sight of the five sizes')),
    ('C3', (9, 'Master files for lockups L4, L5, L6 and L7', 'Locked identity: new master files drawn from the approved masters', True, 'Yes')),
    ('C4', (9, 'Ampersand B: one inner edge made straight', 'Locked identity: ampersand B’s display master, by 0.18 of its 100 units', True, 'Yes, with C2')),
    ('C5', (9, 'The hinge diagram’s second word', 'Locked identity: the hinge diagram’s labels', True, 'Yes: IMPROVE in place of IMPACT, so the diagram pairs the mission’s own words, understand and improve')),
    ('C6', (9, 'Ampersand B’s keyline has a floor', 'Locked identity: DR-330, the keyline inside B in a hinge headline on Newsprint, and Rule 04.3', True, 'Yes: the title and section styles keep the red B with its keyline; smaller styles on Newsprint take the headline’s ink, and stay red on White and Charcoal')),
])

HOLDS = {'17': 'Phase 5’s first chat', 'R': 'the relaunch checklist', 'V': 'the atlas’s V7.1 list', 'P': 'the rows that wait on a printed proof'}

# finding: (move, outcome, bundle or hold, note)
_ = None
MAP = {
 'FE1-01': (1, 'B', 'B01', ''), 'FE1-02': (2, 'B', 'B05', ''), 'FE1-03': (3, 'B', 'B08', ''),
 'FE1-04': (5, 'A2', _, 'A fault: the article ends on two end marks. With FE6-06'),
 'FE1-05': (3, 'B', 'B09', 'The article gains the hinge divider before its last section'),
 'FE1-06': (1, 'B', 'B03', ''), 'FE1-07': (5, 'B', 'B13', ''), 'FE1-08': (6, 'B', 'B16', ''), 'FE1-09': (1, 'B', 'B04', ''),
 'FE1-10': (1, 'B', 'B15', 'Chapter 01 shows its idea before its conduct: two plates move up, ids unchanged'),
 'FE1-11': (1, 'A', _, 'The cover’s sentence; its drawing half is part of B15'),
 'FE1-12': (2, 'H', '17', 'DR-372 already sets one hinge headline a series for Phase 5; the cropped B for first frames joins it there'),
 'FE1-13': (6, 'A2', _, 'The bill’s two measures in two sections; the research lead reads the bill again. With FE12-15'),
 'FE1-14': (0, 'H', 'R', 'G4-04 holds the photographs; the first set is named now so it is ready'),
 'FE1-15': (3, 'A2', _, 'The explainer’s card is headed "What you can do"'),
 'FE1-16': (5, 'B', 'B15', 'With FE13-01'), 'FE1-17': (9, 'C', 'C5', ''),
 'FE1-18': (0, 'B', 'B15', 'The newcomer’s seven steps in a new order, no word changed'),
 'FE1-19': (1, 'B', 'B04', 'Rule 02.23’s table matches the kit'),
 'FE2-01': (9, 'B', 'B30', ''), 'FE2-02': (9, 'C', 'C1', ''), 'FE2-03': (9, 'B', 'B29', ''), 'FE2-04': (9, 'C', 'C2', ''),
 'FE2-05': (8, 'B', 'B26', ''), 'FE2-06': (9, 'C', 'C6', ''),
 'FE2-07': (9, 'C', 'C3', 'With FE13-10'), 'FE2-08': (9, 'B', 'B30', 'Chapter 03’s opener leads with four lockups'),
 'FE2-09': (9, 'A', _, 'Rule 03.1’s Width row corrected to match the approved files'),
 'FE2-10': (9, 'B', 'B30', 'B raised 2 percent on the avatar tile'), 'FE2-11': (9, 'C', 'C4', ''),
 'FE2-12': (0, 'A', _, 'Chapter 06’s opener labels on one line each'), 'FE2-13': (0, 'A', _, 'A line break in two plates'),
 'FE2-14': (0, 'A', _, 'A month joined to its year in two plates'), 'FE2-15': (0, 'A', _, 'The opening mark hangs in chapter 13’s opener'),
 'FE2-16': (9, 'B', 'B30', 'Rule 08.2 gains "Never a control"'), 'FE2-17': (8, 'X', _, 'The print designer, who owns the poster, leaves its date at +0.03 em, and you set that spacing in DR-425. It returns on your word'),
 'FE2-18': (0, 'D', _, 'Worth doing only if tokens 6.0.0 reopens line heights'),
 'FE2-19': (9, 'B', 'B35', 'A drawing for the pillar row at 48 px with a 2 px line'), 'FE2-20': (9, 'B', 'B36', ''),
 'FE2-21': (9, 'B', 'B35', 'From 2x, the 24 px symbols draw with a heavier line'), 'FE2-22': (9, 'B', 'B35', 'Rule 10.9 gains a seventh look-alike group'),
 'FE2-23': (9, 'B', 'B35', 'Rule 10.9: in a list where three rows carry a page or a card, the words stand alone'),
 'FE2-24': (9, 'B', 'B35', 'Two 24 px fits brought toward the rest'), 'FE2-25': (9, 'B', 'B35', 'The Search ring on whole pixels'),
 'FE2-26': (0, 'A', _, 'A caption for chapter 10’s opener'),
 'FE2-27': (0, 'D', _, 'Household income as a banknote in place of an envelope: one reviewer’s reading of an approved drawing'),
 'FE3-01': (1, 'B', 'B01', ''),
 'FE3-02': (3, 'A2', _, 'The Act page’s "How to send a comment" in six steps; the research lead confirms the statute’s words'),
 'FE3-03': (4, 'B', 'B10', 'Its intro words and link are inside scope (FE12-04, FE6-20)'), 'FE3-04': (3, 'B', 'B09', ''), 'FE3-05': (5, 'B', 'B13', ''),
 'FE3-06': (3, 'A2', _, 'The Act page’s record opens each paragraph with one plain sentence'),
 'FE3-07': (1, 'B', 'B02', ''), 'FE3-08': (1, 'B', 'B03', ''), 'FE3-09': (4, 'B', 'B12', 'How to read gains "The atlas’s words"'),
 'FE3-10': (4, 'B', 'B12', ''), 'FE3-11': (3, 'B', 'B10', 'Each short answer ends on who can change this'),
 'FE3-12': (3, 'A2', _, 'The explainer’s deck says what a primary is, and its ask says where to send testimony'),
 'FE3-13': (3, 'A2', _, 'The video’s voice gives the step a reason; the research lead confirms; the caption files follow'),
 'FE3-14': (4, 'A2', _, 'Page 3’s intro explains the units; the larger form, a named service with dollars, is B25'),
 'FE3-15': (3, 'B', 'B09', ''), 'FE3-16': (4, 'A2', _, 'The welcome emails set the finding apart and gloss the margin of error'),
 'FE3-17': (6, 'B', 'B16', ''), 'FE3-18': (3, 'B', 'B13', ''),
 'FE3-19': (7, 'A2', _, 'The working email’s headline as a count of people'), 'FE3-20': (0, 'A', _, 'Chapter 13’s opener caption reads as one sentence'),
 'FE3-21': (4, 'A', _, 'Three plates in chapter 01 gloss "rate case" and name the meeting'),
 'FE3-22': (4, 'A2', _, 'The Act page and the article tie their steps together in words'),
 'FE3-23': (4, 'A2', _, 'Page 15’s rail defines a fiscal year'),
 'FE4-01': (8, 'B', 'B25', 'Maria T. is carried through pages 13, 14, 16 and 17; it changes chart S110’s label'),
 'FE4-02': (5, 'B', 'B13', ''), 'FE4-03': (8, 'B', 'B25', ''), 'FE4-04': (10, 'B', 'B32', 'The finding arrives by 0:15 (DR-380)'),
 'FE4-05': (3, 'B', 'B15', 'The front’s sentence is made true; whether "every piece" covers a card is B08'),
 'FE4-06': (4, 'B', 'B12', 'A new plate in chapter 02, "What a piece of ours holds", about 8,000 bytes; its opening line must claim no rule asks for each thing'),
 'FE4-07': (8, 'A2', _, 'Page 12’s intro leads with the hearing that was never held'),
 'FE4-08': (4, 'A2', _, 'Slide 2 says what the law does; the research lead writes it from the law’s text. With FE9-03'),
 'FE4-09': (8, 'B', 'B25', ''), 'FE4-10': (8, 'B', 'B25', ''),
 'FE4-11': (3, 'A2', _, 'TikTok photo 5 says why the step follows from the chart; the research lead confirms'),
 'FE4-12': (7, 'B', 'B23', 'The carousel’s heads name the event'), 'FE4-13': (4, 'B', 'B12', 'A before and after pair in chapter 02’s opener'),
 'FE4-14': (7, 'A2', _, 'Two TikTok photo heads say what each answers'),
 'FE4-15': (10, 'A', _, 'The storyboard takes the caption file’s words; register row E12b-1'),
 'FE4-16': (4, 'A2', _, 'Pages 3 and 6 say the units plainly'), 'FE4-17': (0, 'A', _, 'Three opener sentences define their term'),
 'FE4-18': (0, 'A', _, 'Two reasons in chapter 02 reworded to claim what we know'),
 'FE4-19': (0, 'A2', _, 'The home card’s headline takes its question mark'),
 'FE5-01': (7, 'B', 'B21', ''), 'FE5-02': (7, 'B', 'B21', ''), 'FE5-03': (7, 'B', 'B23', ''), 'FE5-04': (7, 'B', 'B23', 'The comparison drawn on a one-figure card is not recommended: the card’s job is one figure'),
 'FE5-05': (7, 'B', 'B21', 'Large amounts in the largest unit'),
 'FE5-06': (7, 'B', 'B22', ''), 'FE5-07': (7, 'B', 'B22', ''), 'FE5-08': (7, 'B', 'B22', ''), 'FE5-09': (7, 'B', 'B22', ''), 'FE5-10': (7, 'B', 'B22', ''),
 'FE5-11': (4, 'A2', _, 'The atlas home’s key reads as one sentence'),
 'FE5-12': (4, 'X', _, 'B10 puts the questions first on a phone; a second drawing ahead of them would push them down again. Say the word and the strip is sketched'),
 'FE5-13': (6, 'B', 'B18', 'A law by its year and what it did on S02 and S30'), 'FE5-14': (6, 'B', 'B19', ''),
 'FE5-15': (8, 'B', 'B24', 'With FE8-04'), 'FE5-16': (7, 'B', 'B22', ''), 'FE5-17': (7, 'B', 'B22', ''), 'FE5-18': (7, 'B', 'B21', 'An Estimate chart’s record line opens on its verb'),
 'FE5-19': (7, 'B', 'B22', ''), 'FE5-20': (4, 'A2', _, 'Glosses on the reform and loop pages; the research lead checks the atlas’s glossary'),
 'FE5-21': (7, 'A', _, 'Small spacing in six charts and the email’s chart; any that moves a mark joins B22'),
 'FE5-22': (6, 'A', _, 'One sentence in chapter 14’s introduction; giving three charts public data first is the data refresh’s call'),
 'FE5-23': (7, 'B', 'B22', ''),
 'FE6-01': (1, 'B', 'B01', ''), 'FE6-02': (1, 'B', 'B01', 'The open step, on one line under the promise'), 'FE6-03': (4, 'B', 'B10', ''), 'FE6-04': (0, 'B', 'B33', ''),
 'FE6-05': (5, 'B', 'B33', 'One style rule that halved the guide’s load time in a trial; it lands with the search, since it hides far chapters from the browser’s own find'),
 'FE6-06': (5, 'A2', _, 'The article’s end mark draws once; a build check counts it. With FE1-04'),
 'FE6-07': (0, 'A', _, 'The guide’s menu works before the long script runs'),
 'FE6-08': (1, 'B', 'B02', ''), 'FE6-09': (4, 'B', 'B10', 'Its link in the title band is inside scope'), 'FE6-10': (1, 'B', 'B02', ''),
 'FE6-11': (3, 'A2', _, 'A link under the Act page’s first ask to its steps'), 'FE6-12': (0, 'A2', _, 'Print styles for the site’s three pages'),
 'FE6-13': (0, 'A', _, 'A "Skip to the failure case" link on every plate over 3000 px; the fold is part of B33'),
 'FE6-14': (0, 'H', 'R', 'A tracker page is new scope for chapter 20; it joins the relaunch list'),
 'FE6-15': (1, 'B', 'B02', 'The board draws the Track card three ways: today’s, Rule 23.2’s short source line, and the fold FE6 proposed. The studio takes the short line, in sight'),
 'FE6-16': (3, 'B', 'B09', 'A calendar file and an address block on the Act page'),
 'FE6-17': (5, 'B', 'B10', 'Rule 21.1 and the built pages disagree on the locator under 48em; Dustin picks'),
 'FE6-18': (5, 'A2', _, 'The tracker’s digits hold at 13 px. With FE10-07'), 'FE6-19': (0, 'A', _, 'The rail keeps its current row in view'),
 'FE6-20': (4, 'A2', _, 'The atlas intro leads with the reader. With FE12-04'), 'FE6-21': (0, 'A2', _, 'Escape closes the atlas’s Views list'),
 'FE6-22': (0, 'A', _, 'Rule 18.6’s caption and one specimen size'), 'FE6-23': (0, 'A', _, 'The cover line holds its break at 320 px'),
 'FE6-24': (0, 'B', 'B37', 'One sentence above the table is inside scope; what Copy hands over is by name'),
 'FE6-25': (0, 'A', _, 'Chapter 26 prints the token version its files carry, and the build stops when the two differ'),
 'FE6-26': (0, 'B', 'B37', 'The opener’s answer line names its surface class (inside scope); the five boxes as five choices are by name'),
 'FE6-27': (0, 'B', 'B37', 'A product serves the package’s own font files'),
 'FE6-28': (0, 'A', _, 'A fifth worked row in Rule 26.4’s table: the ask on Newsprint with its states'),
 'FE6-29': (0, 'A', _, 'Examples under the token search, and whole-word matches first'),
 'FE6-30': (8, 'B', 'B38', ''), 'FE6-31': (8, 'B', 'B38', 'It answers FE8-21'), 'FE6-32': (8, 'B', 'B38', ''),
 'FE7-01': (10, 'B', 'B32', ''), 'FE7-02': (10, 'B', 'B32', ''), 'FE7-03': (10, 'B', 'B31', ''), 'FE7-04': (2, 'B', 'B06', ''), 'FE7-05': (3, 'B', 'B07', ''),
 'FE7-06': (10, 'B', 'B32', ''), 'FE7-07': (10, 'B', 'B32', ''),
 'FE7-08': (2, 'H', 'R', 'It needs one screenshot from a live account before a build (with FE9-10)'),
 'FE7-09': (10, 'B', 'B32', ''), 'FE7-10': (10, 'B', 'B32', 'The research lead confirms the sound level'), 'FE7-11': (10, 'B', 'B32', ''), 'FE7-12': (10, 'B', 'B32', ''),
 'FE7-13': (10, 'H', '17', 'The research lead reads each platform’s caption default when Phase 5 reads the platforms again'),
 'FE7-14': (0, 'A', _, 'Rule 17.6’s rows name two intervals'), 'FE7-15': (0, 'A2', _, 'The upright chart frame’s band starts nearer the chart'),
 'FE7-16': (2, 'B', 'B06', 'The host frame’s plate and caption share one edge; it moves Rule 23.14’s Place row'), 'FE7-17': (0, 'A', _, 'Rule 23.13’s Landscape row gives the size on a phone'),
 'FE8-01': (8, 'B', 'B24', ''), 'FE8-02': (8, 'B', 'B26', ''),
 'FE8-03': (8, 'B', 'B39', ''),
 'FE8-04': (8, 'B', 'B24', ''), 'FE8-05': (8, 'B', 'B27', ''), 'FE8-06': (8, 'B', 'B27', ''), 'FE8-07': (9, 'B', 'B29', ''), 'FE8-08': (8, 'B', 'B24', ''),
 'FE8-09': (8, 'H', 'P', 'The printer proofs the ground three ways; it joins the five rows that wait on a printed proof (DR-412)'),
 'FE8-10': (8, 'A', _, 'Rule 24.13’s Proof row says what to read on the proof'),
 'FE8-11': (8, 'B', 'B28', ''), 'FE8-12': (8, 'B', 'B28', ''), 'FE8-13': (8, 'A2', _, 'Page 9’s promise matches the pages; the rail drops its second numerals'),
 'FE8-14': (8, 'A2', _, 'The apostrophe is kerned in display styles'), 'FE8-15': (8, 'B', 'B28', ''), 'FE8-16': (8, 'B', 'B13', ''), 'FE8-17': (8, 'B', 'B28', ''),
 'FE8-18': (8, 'A', _, 'Labels on Rule 24.1’s drawing and a builder’s note'), 'FE8-19': (8, 'B', 'B24', ''),
 'FE8-20': (8, 'A2', _, 'Slide 2’s source line'), 'FE8-21': (8, 'B', 'B38', 'FE6’s second turn ran the reader and answers this in FE6-31'),
 'FE9-01': (2, 'B', 'B05', ''), 'FE9-02': (3, 'B', 'B08', ''), 'FE9-03': (4, 'A2', _, 'With FE4-08'),
 'FE9-04': (7, 'D', _, 'A state chart as a short carousel is a new export; weigh it at the finishing pass'),
 'FE9-05': (2, 'B', 'B06', ''), 'FE9-06': (3, 'B', 'B08', 'Photo 3’s words are inside scope; photo 5’s order is by name'),
 'FE9-07': (7, 'B', 'B23', ''), 'FE9-08': (7, 'B', 'B23', ''), 'FE9-09': (7, 'B', 'B23', ''),
 'FE9-10': (2, 'H', 'R', 'It needs one screenshot from a live account before a build (with FE7-08)'),
 'FE9-11': (2, 'H', '17', 'DR-372 already sets it for Phase 5'), 'FE9-12': (0, 'A2', _, 'The carousel says "1 of 6" as the other series do'),
 'FE9-13': (1, 'B', 'B04', 'It sets the promise first; FE1-09 sets the tagline first'), 'FE9-14': (7, 'B', 'B23', 'A caret under the slide’s own step'),
 'FE10-01': (5, 'B', 'B14', ''), 'FE10-02': (5, 'B', 'B14', ''), 'FE10-03': (5, 'A', _, 'Chapter 19’s results plate prints today’s files'),
 'FE10-04': (0, 'A', _, '34 hidden descriptions cut to a sentence each; returns about 56,000 bytes. With FE13-06'),
 'FE10-05': (5, 'A2', _, 'Three drawings vanish in a light contrast theme; the closing checks gain that theme'),
 'FE10-06': (5, 'A2', _, 'The home chart’s "Contested" hatch draws again; a check finds every broken reference'),
 'FE10-07': (5, 'A2', _, 'The tracker’s numerals and discs grow together. With FE6-18'),
 'FE10-08': (10, 'B', 'B32', 'Upright captions at 47 px'), 'FE10-09': (10, 'B', 'B32', 'With FE7-02'), 'FE10-10': (3, 'B', 'B09', 'An "In short" block on the Act page'),
 'FE10-11': (0, 'H', '17', 'A higher-contrast block rides with tokens 6.0.0, by name there'),
 'FE10-12': (5, 'B', 'B14', ''), 'FE10-13': (0, 'A', _, '44 px hit areas that move nothing; the chart’s summary is part of B22'),
 'FE10-14': (0, 'A', _, 'The rail’s foot label'), 'FE10-15': (5, 'A', _, 'The size switch as Rule 18.3’s radio group. With FE13-09'),
 'FE10-16': (0, 'A2', _, 'The atlas’s tables are named'), 'FE10-17': (0, 'A', _, 'A 44 px search field in chapter 19'),
 'FE10-18': (0, 'B', 'B10', 'The locator’s sentence in sight'), 'FE10-19': (0, 'A2', _, 'A parenthesis on the reform page'),
 'FE10-20': (0, 'A2', _, 'The name and each ID marked so a browser does not translate them'), 'FE10-21': (0, 'A', _, 'A skip link before a long specimen'),
 'FE11-01': (6, 'B', 'B20', ''),
 'FE11-02': (6, 'H', 'V', 'The atlas holds no field for who backs a reform, so the row and the count go to its next version; Rule 01.12’s log covers the guide’s own examples'),
 'FE11-03': (6, 'B', 'B17', ''), 'FE11-04': (6, 'B', 'B16', ''),
 'FE11-05': (6, 'H', 'V', '"Rejected option" is the atlas’s own stored label, in 33 places in its data; the guide quotes it as stored (DR-37)'),
 'FE11-06': (6, 'H', 'V', 'A review of reforms the other coalition usually sponsors, each at its real grade'),
 'FE11-07': (6, 'A', _, 'Rule 13.8’s two plates name the 2022 law by number; the research lead confirms'),
 'FE11-08': (6, 'B', 'B18', ''),
 'FE11-09': (6, 'A', _, 'Rule 01.11’s Texas sentence names no governor, still 22 words, and the count says where its window starts'),
 'FE11-10': (6, 'X', _, 'A second finding added so a plate shows both parties is the counterweight DR-93 rules out. Rule 01.12 logs each example’s backing coalition, and FE11-16 adds that log to the kit; read the plate again when the log exists'),
 'FE11-11': (6, 'B', 'B19', 'S25’s title and one sentence for H09'), 'FE11-12': (6, 'B', 'B03', 'The footer’s list'),
 'FE11-13': (6, 'B', 'B19', ''), 'FE11-14': (6, 'H', 'V', 'The pathway’s title is the atlas’s own'),
 'FE11-15': (6, 'B', 'B19', ''), 'FE11-16': (6, 'A', _, 'The kit keeps a rotation log in its README; the checklist line goes to chapter 28 in chat 18'),
 'FE11-17': (6, 'A', _, 'Rule 01.16’s source line says each source’s kind; the research lead confirms'),
 'FE11-18': (6, 'B', 'B19', ''),
 'FE12-01': (1, 'B', 'B01', ''), 'FE12-02': (4, 'B', 'B11', ''), 'FE12-03': (4, 'B', 'B10', ''),
 'FE12-04': (4, 'A2', _, 'The atlas intro leads with the reader. With FE6-20 and FE3-03'),
 'FE12-05': (4, 'A2', _, 'Slide 1 names its bill'),
 'FE12-06': (4, 'A2', _, 'Page 3’s first finding and intro; FE4 would keep today’s headline, and the report says which the studio takes'),
 'FE12-07': (4, 'B', 'B25', 'The cover’s title, which is also the PDF’s title, the citation and the running feet'),
 'FE12-08': (4, 'B', 'B13', 'The poster’s standfirst says the workshop is free and for speaking at a hearing'),
 'FE12-09': (2, 'B', 'B05', 'It would print the name in words; FE1 and FE9 would draw the wordmark'), 'FE12-10': (2, 'B', 'B06', ''),
 'FE12-11': (1, 'A', _, 'With FE1-11'), 'FE12-12': (3, 'B', 'B13', ''),
 'FE12-13': (0, 'H', 'R', 'DR-375: the welcome page names a cadence once you set one'),
 'FE12-14': (1, 'A2', _, '"Step 2, the hearing, never happened." With FE3-07'), 'FE12-15': (6, 'A2', _, 'With FE1-13'),
 'FE12-16': (8, 'X', _, 'DR-424 settled that the printed poster carries no placeholder. A QR code joins the poster once the web address is set'), 'FE12-17': (0, 'A', _, 'Two frame alts say what the page holds'),
 'FE12-18': (0, 'A2', _, 'The explainer’s blocks keep "testimony" whole. With FE8-15'),
 'FE13-01': (5, 'B', 'B15', ''), 'FE13-02': (4, 'G', _, 'DR-291, Phase 3 board 3’s reply 5: sixteen example questions for "Choose a chart", set there for the finishing pass and brought forward'),
 'FE13-03': (5, 'A', _, 'The check mark on 437 plates, and three shapes, drawn as shapes the guide owns'),
 'FE13-04': (0, 'G', _, 'DR-379: the carousel and chart still types for producers; one builders line is inside scope'),
 'FE13-05': (7, 'B', 'B21', 'The kit’s guard against a split pair or a stranded word, as a list first'),
 'FE13-06': (0, 'A', _, 'With FE10-04'), 'FE13-07': (0, 'A', _, 'Chapter 11’s tracker plates read item by item'),
 'FE13-08': (5, 'B', 'B14', ''), 'FE13-09': (5, 'A', _, 'One shell pass: the switch, the rail at larger text, the token chip. With FE10-14 and FE10-15'),
 'FE13-10': (9, 'C', 'C3', ''), 'FE13-11': (0, 'B', 'B15', 'A fourth route in Where to start, for a writer'),
 'FE13-12': (0, 'B', 'B34', ''), 'FE13-13': (5, 'B', 'B22', 'A 44 px target for "The table and notes"'),
 'FE13-14': (0, 'H', '17', 'The token file’s header rides with release 6.0.0'),
 'FE13-15': (0, 'A', _, 'A no-break space holds the tagline’s last two words'),
 'FE13-16': (4, 'B', 'B12', 'Five word fixes; two are inside scope'),
 'FE13-17': (0, 'A', _, 'Three small faults in chapter 23’s plates'), 'FE13-18': (0, 'A', _, 'Rule 21.2’s caption names the pressed question'),
 'FE13-19': (0, 'A', _, 'Token names stay whole in chapter 11’s table'),
}


def load():
    tmp = '/tmp/fe-findings.json'
    subprocess.run([sys.executable, '-I', 'work/build/scripts/fresh-eyes/fe_findings.py', '--out', tmp], check=True, capture_output=True)
    return json.load(open(tmp, encoding='utf-8'))


def check(data):
    ids = [f['id'] for f in data['findings']]
    missing = [i for i in ids if i not in MAP]
    extra = [i for i in MAP if i not in ids]
    members = defaultdict(list)
    for i, (mv, out, bun, note) in MAP.items():
        assert out in ('A', 'A2', 'G', 'B', 'C', 'D', 'H', 'X'), (i, out)
        if out in ('B', 'C'):
            assert bun in BUNDLES, (i, bun)
            members[bun].append(i)
        if out == 'H':
            assert bun in HOLDS, (i, bun)
    empty = [b for b in BUNDLES if not members[b]]
    counts = defaultdict(int)
    for i in ids:
        if i in MAP:
            counts[MAP[i][1]] += 1
    return missing, extra, empty, dict(counts), members


def cut(s, n):
    return s if len(s) <= n else s[:n - 1].rstrip() + '…'


def key(i):
    m = re.match(r'FE(\d+)-(\d+)', i)
    return (int(m.group(1)), int(m.group(2)))


def tables(data, members):
    byid = {f['id']: f for f in data['findings']}
    L = []
    # the bundles, by move
    L += ['<!-- bundles -->', '| # | Decision | What it changes, by name | The panel | The studio recommends |', '|---|---|---|---|---|']
    for b, (mv, title, names, sketch, rec) in BUNDLES.items():
        mem = sorted(members[b], key=key)
        who = sorted({m.split('-')[0] for m in mem}, key=lambda w: int(w[2:]))
        L.append(f'| {b} | {title} | {names} | {", ".join(mem)} ({len(who)} reviewer{"s" if len(who) != 1 else ""}) | {rec} |')
    # A and A2
    for code, head in (('A', '<!-- A -->'), ('A2', '<!-- A2 -->'), ('G', '<!-- G -->'), ('D', '<!-- D -->'), ('X', '<!-- X -->')):
        third = 'Why the studio declines it, and what brings it back' if code == 'X' else 'What changes'
        L += ['', head, f'| Finding | Where | {third} | Owner and cost, as the reviewer gave them |', '|---|---|---|---|']
        for i in sorted((i for i in MAP if MAP[i][1] == code), key=key):
            f = byid[i]
            L.append(f'| {i} | {cut(f["where"].split(";")[0].split(". File")[0].split(" (`")[0], 110)} | {MAP[i][3] or cut(f["elevation"], 160)} | {cut(f["cost"], 110)} |')
    L += ['', '<!-- H -->', '| Finding | Held for | Why |', '|---|---|---|']
    for i in sorted((i for i in MAP if MAP[i][1] == 'H'), key=lambda i: (MAP[i][2], key(i))):
        L.append(f'| {i} | {HOLDS[MAP[i][2]]} | {MAP[i][3]} |')
    return '\n'.join(L) + '\n'


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--check', action='store_true')
    ap.add_argument('--json')
    ap.add_argument('--md')
    a = ap.parse_args()
    data = load()
    missing, extra, empty, counts, members = check(data)
    print(f'{len(data["findings"])} findings; mapped {len(MAP)}; outcomes {counts}')
    if missing or extra or empty:
        print('missing from the map:', missing)
        print('in the map and in no review:', extra)
        print('bundles with no member:', empty)
        sys.exit(1)
    by_move = defaultdict(int)
    for i, v in MAP.items():
        by_move[v[0]] += 1
    print('by move:', dict(sorted(by_move.items())))
    if a.json:
        byid = {f['id']: f for f in data['findings']}
        out = {'moves': MOVES, 'holds': HOLDS,
               'bundles': {b: {'move': v[0], 'title': v[1], 'names': v[2], 'sketch': v[3], 'recommendation': v[4], 'members': sorted(members[b], key=key)} for b, v in BUNDLES.items()},
               'findings': {i: dict(byid[i], move=MAP[i][0], outcome=MAP[i][1], bundle=MAP[i][2], note=MAP[i][3]) for i in sorted(MAP, key=key)}}
        json.dump(out, open(a.json, 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
    if a.md:
        open(a.md, 'w', encoding='utf-8').write(tables(data, members))


if __name__ == '__main__':
    main()
