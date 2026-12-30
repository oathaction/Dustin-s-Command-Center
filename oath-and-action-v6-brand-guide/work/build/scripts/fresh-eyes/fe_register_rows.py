"""Write the fresh-eyes review's findings into the deferred fixes register (DR-282, DR-458).

Usage, from the project folder:
  python3 -I work/build/scripts/fresh-eyes/fe_register_rows.py [--dry]

Reads work/handoffs/fresh-eyes/20261209_Synthesis-Map.json and the report's "Today and proposed, in brief" table, and
writes one section of work/ledger/20261116_Deferred-Fixes-Register.md (at its end on the first run): one row for each named decision
(codes FE-B01 to FE-B39 and FE-C1 to FE-C6, so they never repeat an earlier board's B1), and one row for each finding
the plan does not put in a named decision. A second run replaces the section it wrote, from its heading to the next line
that starts with "## ", and keeps every section before and after it byte for byte.
"""
import json
import re
import sys

REG = 'work/ledger/20261116_Deferred-Fixes-Register.md'
MAP = 'work/handoffs/fresh-eyes/20261209_Synthesis-Map.json'
REPORT = 'work/ledger/20261209_Fresh-Eyes-Elevation-Report.md'
HEAD = '## Fresh-eyes elevation review: the panel’s findings and the elevation plan (December 9, 2026)'
ROLE = {'FE1': 'brand strategist', 'FE2': 'identity designer', 'FE3': 'civic educator', 'FE4': 'storyteller', 'FE5': 'information designer', 'FE6': 'digital product designer',
        'FE7': 'motion director', 'FE8': 'editorial and print designer', 'FE9': 'social creative director', 'FE10': 'accessibility lead', 'FE11': 'trust red team',
        'FE12': 'simulated public panel', 'FE13': 'register analyst'}
WHY = {'A': 'Inside approved scope: approved with the plan (DR-465), and the apply pass makes it', 'A2': 'Inside approved scope, inside an approved export: approved with the plan (DR-465), and the apply pass makes it',
       'G': 'Dustin has already answered it and no chat has made it', 'D': 'Left for the finishing pass (DR-454)'}
STATUS = {'A': 'Approved with the plan (DR-465); open, the apply pass', 'A2': 'Approved with the plan (DR-465); open, the apply pass', 'G': 'Approved with the plan (DR-465); open, Apply 1', 'D': 'Open, the finishing pass',
          'X': 'Declined with the plan (DR-465); it returns on Dustin’s word'}
# Dustin's answers of December 10 (DR-465 to DR-469): which chat makes each named decision
APPLY = {**{f'B{n:02d}': 'Apply 2' for n in (1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 16, 23, 31, 32, 38)}, **{f'B{n:02d}': 'Apply 1' for n in (11, 12, 14, 15, 17, 18, 19, 33, 37)},
         **{f'B{n:02d}': 'Apply 3' for n in (13, 24, 25, 26, 27, 28, 29, 30, 35)}, 'B21': 'Apply 1 for its rule rows and chat 17 for the titles', 'B22': 'chat 17',
         **{f'C{n}': 'Apply 3' for n in range(1, 7)}}


def answered(b):
    if b == 'B20':
        return 'Option 4 (DR-468): the bio DR-100 names is built inside B03’s About page', 'Answered December 10; open, Apply 2'
    if b in ('B34', 'B39'):
        return 'Held by the plan Dustin approved (DR-469)', 'Held'
    if b == 'B36':
        return 'The studio did not recommend it, and the reply line leaves it out (DR-469)', 'Not approved; the Act icon stands'
    if b.startswith('C'):
        return 'Locked identity, approved by name (DR-467); the original stays in force until the proposed master is built and proved', f'Approved December 10; open, {APPLY[b]}'
    return 'Approved work, approved by name (DR-466); the apply pass makes it', f'Approved December 10; open, {APPLY[b]}'
HOLD = {'17': 'Open, Phase 5 (chat 17)', 'R': 'For relaunch', 'V': 'For the atlas V7.1 list', 'P': 'Open (waits on a printed proof)'}
# Apply 1's outcomes, December 10 (DR-470 to DR-473): a row named here takes this status; every other row keeps the status above
MADE = 'Made in Apply 1, December 10'
APPLY1 = {
    # the named decisions
    'FE-B11': 'Made in Apply 1 in part: Rule 13.8’s row and H03’s sentence are made; the first labels on the brief, the explainer and the poster go to Apply 3 (DR-470, A1-ED-10)',
    'FE-B12': 'Made in Apply 1 in part: the vocabulary sheet’s fifth part, the eleventh question, the new plate, the opener’s pair and the word fixes in chapters 11, 15 and 24 are made; “The atlas’s words” on A16 and the stepper’s step 1 go to Apply 2 (DR-470)',
    'FE-B14': MADE,
    'FE-B15': MADE,
    'FE-B17': 'Made in Apply 1 in part: chart S03’s key and headings, Rule 13.11’s plate and the sentence in S03’s and S08’s reading guides are made; chart S08’s key and its table’s Direction column go to chat 17 (A1-DV-1, A1-DV-4); chart S09 prints no direction and takes no change (A1-DV-2)',
    'FE-B18': 'Made in Apply 1 in part: H12’s three sentences, the tracker’s name and deck in chapter 01 (DR-473), chart S30’s four labels and chart S02’s note are made; the tracker’s name on A06 and the sentence on how the bill came to hold both parts go to Apply 2 (DR-470, A1-ED-17); the other short titles wait on Dustin’s word on the Apply 1 board (A1-ED-18)',
    'FE-B19': 'Made in Apply 1 in part: chart S27’s title and first note are made; chart S10’s title with S39’s and S76’s note with the LinkedIn card go to Apply 2, chart S106’s reading guide to Apply 3 (DR-470), and chart S25’s title to chat 17 (DR-466)',
    'FE-B21': 'Rule rows made in Apply 1; the titles, chat 17',
    'FE-B33': MADE,
    'FE-B37': 'Made in Apply 1, December 10; approved as built on the Apply 1 board (DR-474)',
    # the two answers already given
    'FE13-02': MADE,
    'FE13-04': 'Builders line made in Apply 1; the two file types, Apply 2',
    # package A, moved by Dustin (DR-470, DR-471)
    'FE12-17': 'Open, Apply 2',
    'FE10-13': 'Open, Apply 2',
    'FE5-21': 'Open, chat 17',
    # package A, no part made in Apply 1 (the main session's call D5-66)
    'FE13-17': 'Open, Apply 2: no part made in Apply 1, since the kit’s check refuses the one legend line and the stroke and the band live in kit files (D5-66, A1-EC-1 to A1-EC-3)',
    # package A, made in part or in a nearest form
    'FE1-11': 'Made in Apply 1 in part: built in a nearest form, with B standing on the rule that opens Contents and 79 px of it on a 1440 by 900 px first screen (D5-46, D5-61, A1-ES-11); nothing is left to make, and it is for Dustin’s eye on the Apply 1 board',
    'FE5-22': 'Made in Apply 1 in part: built in a nearest form, the sentence counting “what our atlas itself holds” (D5-51); nothing is left to make',
    'FE6-13': 'Made in Apply 1 in part: the link is made, and the fold is built in a nearest form, a crop in place where the finding asked for first screens at the six sizes (D5-38); nothing is left to make',
    'FE11-16': 'Made in Apply 1 in part: the kit’s rotation log is made; the line for chapter 28’s checklist goes to chat 18 (RL-A1-7), and four coalition cells rest on the research lead’s reading until Phase 5 (RL-A1-6)',
    'FE11-17': 'Made in Apply 1 in part: the source line prints the form the research lead read in full; the institute’s list of funders waits for a person to read its page (RL-A1-4)',
    'FE13-15': 'Made in Apply 1 in part: built in a nearest form, a span that does not wrap where the finding asked for U+00A0 (A1-ED-15); nothing is left to make, and it is for Dustin’s eye on the Apply 1 board',
    'FE13-19': 'Made in Apply 1 in part: built in a nearest form, with whole names, a floor on the words column and the plate’s breakout where the finding gave nowrap alone (D5-151); nothing is left to make',
}
for k in ['FE2-09', 'FE2-12', 'FE2-13', 'FE2-14', 'FE2-15', 'FE2-26', 'FE3-20', 'FE3-21', 'FE4-15', 'FE4-17', 'FE4-18', 'FE6-07', 'FE6-19', 'FE6-22',
          'FE6-23', 'FE6-25', 'FE6-28', 'FE6-29', 'FE7-14', 'FE7-17', 'FE8-10', 'FE8-18', 'FE10-03', 'FE10-04', 'FE10-14', 'FE10-15', 'FE10-17',
          'FE10-21', 'FE11-07', 'FE11-09', 'FE12-11', 'FE13-03', 'FE13-06', 'FE13-07', 'FE13-09', 'FE13-18']:
    APPLY1[k] = MADE
# Apply 2's outcomes, December 10 (DR-466, DR-478 to DR-484): a row named here takes this status over APPLY1's and the maps above
MADE2 = 'Made in Apply 2, December 10'
APPLY2 = {
    # the named decisions
    'FE-B01': MADE2,
    'FE-B02': MADE2 + ', on every page that draws the site’s masthead and footer (DR-480)',
    'FE-B03': MADE2 + ', in commits of its own (DR-482): the About page with its four labeled slots (DR-479) and the footer’s list on every page',
    'FE-B04': MADE2,
    'FE-B05': 'Made in Apply 2 in part: every card, slide, photo and document page carries the wordmark but two; the chart card keeps “Chart: Oath & Action” and the lockmark, since its foot is the chart kit’s drawing (DD2-1, chat 17 if Dustin wants it), and TikTok’s chart photo keeps the lockmark alone, by the design director’s L4 (A2-ES-2)',
    'FE-B06': MADE2 + '; the upright end frame’s wordmark is 56 px tall where the finding gave 64 px, to keep its clear space, and no size holds in YouTube’s 168 px column (DD2-4)',
    'FE-B07': MADE2 + '; the end frame’s docket number is shown and not spoken, and Dustin answered on December 15 that the voice says it, at 69 seconds (DR-487); Apply 3 makes it (A2-ED-8)',
    'FE-B08': MADE2,
    'FE-B09': MADE2 + '; the comment panel stands under the section’s heading, before the six steps, by the design director’s L1 (A2-EW-1), with the calendar file as a new export',
    'FE-B10': MADE2 + ', with the locator at every width (DR-478); Rule 12.7’s “Place” row takes the new words on Dustin’s yes of December 15 (DR-486), and Apply 3 makes it (A2-DV-6)',
    'FE-B12': 'Made: Apply 1 made the vocabulary sheet’s fifth part, the eleventh question, the new plate, the opener’s pair and the word fixes in chapters 11, 15 and 24 (DR-470); Apply 2 made “The atlas’s words” on A16 and the stepper’s step 1, December 10',
    'FE-B16': MADE2,
    'FE-B18': 'Made in part: Apply 1 made H12’s three sentences, the tracker’s name and deck in chapter 01, chart S30’s labels and chart S02’s note; Apply 2 made the tracker’s name and deck on A06, the sentence on how the bill came to hold both parts, and DR-477’s short titles in chapters 01, 02 and 20 and for S. 146 on the carousel; charts S01, S61 and S62 take theirs in chat 17 (DR-477, A2-ED-1)',
    'FE-B19': 'Made in part: Apply 1 made chart S27’s title and first note; Apply 2 made S10’s and S39’s titles in one form and S76’s note with the LinkedIn card (DR-481); S106’s reading guide goes to Apply 3 and S25’s title to chat 17, and S39’s length, S10’s alt, S76’s unit and S38’s title wait for chat 17’s title pass (A2-DV-1 to A2-DV-3, A2-DV-7)',
    'FE-B20': 'Made in Apply 2 as a labeled slot inside B03’s About page (DR-479); the editor’s own words go in at relaunch',
    'FE-B23': 'Made in Apply 2 in part: the figure, the chart card’s taller plot on the card alone, the story, the heads and two of the three headlines are made; the share image keeps today’s three lines (A2-ED-3), S95’s chapter 14 plate and its card stay drawn two ways and FE5-03’s key words wait for chat 17 (A2-DV-4, A2-DV-5), and the comparison is left out by DR-466 (A2-ES-4)',
    'FE-B31': MADE2,
    'FE-B32': MADE2 + ', as rules, frames, cue files and a transcript; no video is made',
    'FE-B38': 'Made in Apply 2, and Dustin answered by name on December 15 that it stays as built (DR-485)',
    # the rows Apply 1 passed on
    'FE12-17': MADE2,
    'FE10-13': 'Made in Apply 2 in part: the ID chip takes a 44 px target where it stands alone and keeps its own 24 px inside a sentence (Rule 18.24, the accessibility lead’s R18); the chart’s disclosure row goes to chat 17 (A2-EA-3)',
    'FE13-17': MADE2 + ': one legend line serves two notes, the graphics-safe line stands inside its box on A38’s wide frames, and the story’s foot is mended in the guide’s frame (A1-EC-1 to A1-EC-3)',
    'FE13-04': 'Made: the builders line in Apply 1; the two producer file types and the README’s two recipes in Apply 2 (DR-379). A chart whose phone form stands over 358 px gets no still, a chart kit question for chat 17 (A2-ES-7)',
    # package A inside the web, atlas, email, social and video exports
    'FE3-02': MADE2 + '; the comment panel stands before the six steps, by the design director’s L1 (A2-EW-1)',
    'FE3-19': 'Made in Apply 2 in part: the working email’s headline is made; the lead before the copyable source is left out by the creative director’s verdict, and nothing is left to make (A2-ES-3)',
    'FE3-22': MADE2 + '; the article’s step takes the editor’s shorter form (W71), so its box holds nine lines at 360 px (A2-EW-2)',
    'FE4-14': 'Made in Apply 2 in part: photo 4’s head is made; photo 3 takes FE9-06’s head in place of the question, since its body defines a margin of error (the editor’s call), and nothing is left to make',
    'FE5-11': MADE2 + ', with “stronger” and “fainter” where the finding said “dark” and “gray”, so the key holds in both themes',
    'FE5-20': 'Made in Apply 2 in part: the glosses are made; the read-aloud line names the variable first on Dustin’s yes of December 15 (DR-488), open for the chat that next opens the atlas pages (A2-EA-1)',
    'FE6-18': MADE2 + ', in FE10-07’s form (the accessibility lead’s R11)',
    'FE10-06': MADE2 + '; one more broken reference, in the report page’s frames, stood at the start and goes to Apply 3 (A2-EW-4)',
    'FE10-20': MADE2 + '; a tab’s title cannot carry the mark (A2-EW-3, closed by R12.6)',
    'FE12-14': 'Made in Apply 2 in part: the status line takes the record’s short form; the drawn state of step 2, with its label “never happened”, stays as approved at Gate 4 until Dustin’s word (RL2-2, D5-278)',
}
for k in ['FE1-04', 'FE1-13', 'FE3-06', 'FE3-13', 'FE3-16', 'FE4-08', 'FE4-11', 'FE4-19', 'FE6-06', 'FE6-11', 'FE6-12', 'FE6-20', 'FE6-21', 'FE7-15',
          'FE9-03', 'FE9-12', 'FE10-05', 'FE10-07', 'FE10-16', 'FE10-19', 'FE12-04', 'FE12-05', 'FE12-15']:
    APPLY2[k] = MADE2
# Apply 3's first sitting and the identity board, December 15 and 16 (DR-486 to DR-504): a row named here takes this status over APPLY2's and APPLY1's
MADE3 = 'Made in Apply 3, December 15 and 16'
LAND3 = 'Approved by name on December 16 (DR-492 to DR-498); the masters land in Apply 3b'
APPLY3 = {
    # the named decisions
    'FE-B07': 'Made in Apply 2, December 10; the end frame’s docket number is spoken and the cut runs 69 seconds (DR-487, A2-ED-8), made in Apply 3, December 15 and 16',
    'FE-B10': 'Made in Apply 2, December 10, with the locator at every width (DR-478); Rule 12.7’s “Place” row takes the new words (DR-486, A2-DV-6), made in Apply 3, December 15 and 16',
    'FE-B11': MADE3 + ': the first labels on the brief’s cover, the explainer’s front in the short form (DR-466) and the poster, each with its meaning; Rule 13.8’s row and H03’s sentence were made in Apply 1 (DR-470)',
    'FE-B13': MADE3 + '; nearest form: the photograph form on Rule 25.7’s plate takes a frame of 1,536 by 384 pt, 4:1, where the approved plate drew 8:3, approved by name on December 16 (DR-503, D5-594). The date keeps its +0.03 em and the printed poster carries no code placeholder (DR-424, DR-425)',
    'FE-B19': 'Made in part: Apply 1 made chart S27’s title and first note; Apply 2 made S10’s and S39’s titles in one form and S76’s note with the LinkedIn card (DR-481); Apply 3 made S106’s reading guide, December 15 and 16; S25’s title goes to chat 17, and S39’s length, S10’s alt, S76’s unit and S38’s title wait for chat 17’s title pass (A2-DV-1 to A2-DV-3, A2-DV-7)',
    'FE-B24': MADE3 + '; nearest forms: page 13’s list rows and page 16’s sentence in the editor’s shorter words, and chart S100’s row gap at 10 where Spec 1 gave 6 (D5-581); page 19’s “How to correct it” is a labeled slot (DR-489)',
    'FE-B25': MADE3 + '; nearest forms: one intro on page 3 for three aims with no “such as a library”, pages 6 and 7’s intros on two lines with no “about”, and page 15’s fiscal year entry in the design director’s short form, last in the rail (D5-577, D5-587)',
    'FE-B26': 'Approved December 10; open, Apply 3b, last and alone (DR-504)',
    'FE-B27': MADE3 + ': the three press rows print the studio’s own starting figures, which the printer’s specification replaces, with no source line (D5-577); the figures wait on a printer’s answer (MS-A3-1)',
    'FE-B28': MADE3 + '; nearest forms: the explainer’s deck on two lines and the back’s record note folded into the Question 3 line (A3-ED-12, A3-ED-13); the ask slide’s kicker “What you can do”; the letter’s inside address “The committee hearing H.99011” (D5-578); the slides’ files numbered in the deck’s order (D5-580); the tracker’s names break alike by the piece’s width, and the key is chat 17’s (A3-DV-3)',
    'FE-B29': MADE3 + ', but for the cover’s ampersand B master, which lands with C4 in Apply 3b (DR-495)',
    'FE-B30': 'Made in Apply 3 in part, December 15 and 16: the rule rows that change no drawing, and B raised 2 percent on the tile (D5-579); the drawings were approved by name on December 16, with option a at 16 px (DR-500), and land in Apply 3b',
    'FE-B35': 'Made in Apply 3 in part, December 15 and 16: the rule rows that change no drawing; the four 48 px fits and the other drawings B35 changes were approved by name on December 16 (DR-499) and land in Apply 3b',
    **{f'FE-C{n}': LAND3 for n in range(1, 7)},
    # the row Apply 2 passed on
    'FE10-06': 'Made in Apply 2, December 10; the last broken reference, in the report page’s frames, is closed in Apply 3, December 15 and 16 (A2-EW-4)',
    # package A inside the report and print exports
    'FE3-12': MADE3 + '; nearest form: the explainer’s deck on two lines, without “in Massachusetts” and the bill, and the ask as one step with the committee’s address above it (A3-ED-12)',
    'FE3-14': MADE3 + '; nearest form: one intro on page 3 for FE4-09, FE3-14 and FE12-06, with no “such as a library”',
    'FE3-23': MADE3 + ' in the design director’s form (L4): the definition stands last in page 15’s rail, “The 12 months a budget covers. Here, January to December 2026.” (A3-ED-14, D5-587)',
    'FE4-16': MADE3 + '; nearest form: page 6’s intro on two lines, “Maria T.’s household brings in 100 units a month, and 20 are left.”',
    'FE8-20': MADE3 + ', as the finding gives it; the atlas title slide 2 quotes is not in the V7 model, open for chat 17’s data refresh (A3-RL-1)',
    'FE12-06': MADE3 + '; nearest form: one intro on page 3 for three aims',
}
for k in ['FE1-15', 'FE4-07', 'FE8-13', 'FE8-14', 'FE12-18']:
    APPLY3[k] = MADE3

# Apply 3b, December 29 and 30 (DR-505 to DR-512): a row named here takes this status over APPLY3's, APPLY2's and APPLY1's
MADE3B = 'Made in Apply 3b, December 29 and 30'
APPLY3B = {
    'FE-B26': MADE3B + ' (DR-505, D5-757), in the guide and the kit; nearest form: the space after r is set on the r alone, by the font’s own kerning (Spec 17b), and dates set as figures take neither change. H3 stays out and is an ask for the closing board (CD3b-S4). The tagline as built reads 0 touching pairs of 24 (Engineer G, 00:41 UTC on December 30), so Rule 06.4 takes the words of the creative director’s M1; the chapter was not yet built with them when the clerk marked this row',
    'FE-B29': 'Made in Apply 3, December 15 and 16; the cover’s ampersand B master landed with C4 in Apply 3b, December 29 (DR-495)',
    'FE-B30': 'Made in Apply 3 and Apply 3b, December 15 to 29: the rule rows and B’s rise on the tile (D5-579), then the drawings by screen, with option a at 16 px (DR-500)',
    'FE-B35': 'Made in Apply 3 and Apply 3b, December 15 to 29: the rule rows, then the four 48 px fits, the two 24 px fits, the Search icon and the line from 2x (DR-499), with the home page and Rule 10.1’s sample on the 48 px drawing (DR-510, DR-512). No row says which 48 px drawing an export or a printed page takes, an ask for the closing board (CD3b-S1)',
    'FE-C1': MADE3B + ' (DR-492): the two smooth masters landed and every place that draws the lockmark follows Rule 08.1. The lockmark’s place inside L3’s print master is an ask for the closing board (DD3b-1)',
    'FE-C2': MADE3B + ' (DR-493): the redrawn 16 px and 24 px masters landed; A3-IDN-1 and A3-IDN-2 stay open',
    'FE-C3': MADE3B + ' (DR-494): the files for L4 to L7 landed; no plate draws an L7 file (EM3b-5)',
    'FE-C4': MADE3B + ' (DR-495)',
    'FE-C5': MADE3B + ' (DR-496)',
    'FE-C6': MADE3B + ' (DR-497, DR-498): the floor goes by type style, so B takes the headline’s ink in H3 on Newsprint',
}


def cell(s, n=260):
    s = re.sub(r'\s+', ' ', s.replace('|', '/')).strip()
    return s if len(s) <= n else s[:n - 1].rstrip() + '…'


def key(i):
    m = re.match(r'FE(\d+)-(\d+)', i)
    return (int(m.group(1)), int(m.group(2)))


def main():
    d = json.load(open(MAP, encoding='utf-8'))
    rep = open(REPORT, encoding='utf-8').read()
    # the table under "Today and proposed, in brief" alone: later tables in the report also open their rows with a decision's code
    part = rep.split('**Today and proposed, in brief.**', 1)[1].split('\n### ', 1)[0]
    brief = {m.group(1): (m.group(2).strip(), m.group(3).strip()) for m in re.finditer(r'^\| (B\d\d) \| (.+?) \| (.+?) \|$', part, re.M)}
    L = [HEAD, '',
         'Thirteen outside reviewers read the whole rebuild between Gate 4 and Phase 5’s first chat (DR-458). Their findings are in `work/handoffs/fresh-eyes/`, one review for each of FE1 to FE13, and '
         '`work/handoffs/fresh-eyes/20261209_Synthesis-Map.json` gives each finding its full words and its place in the plan. The plan is `work/ledger/20261209_Fresh-Eyes-Elevation-Report.md`. '
         'Dustin answered on December 10 (DR-465 to DR-469 in the decision log). Apply 1 and Apply 2 made their rows on December 10, 2026 and marked each here; Apply 3 and the chats after it make the rest and mark theirs.The decisions carry the codes FE-B01 to FE-B39 and FE-C1 to FE-C6 here, so they never repeat an earlier board’s B1.', '',
         '### The named decisions', '', '| Code | Source | Where | What is wrong | Suggested fix | Why not made | Status |', '|---|---|---|---|---|---|---|']
    for b, v in d['bundles'].items():
        today, prop = brief.get(b, ('See the report’s section 5', 'See the report’s section 5'))
        locked = b.startswith('C')
        if locked:
            f0 = d['findings'][v['members'][0]]
            today, prop = cell(f0['meets'], 240), cell(f0['elevation'], 240)
        L.append(f'| FE-{b} | Fresh-eyes panel: {", ".join(v["members"])} | {cell(v["names"], 200)} | {cell(today)} | {cell(v["title"] + ". " + prop, 300)} | '
                 f'{answered(b)[0]} | {APPLY3B.get("FE-" + b, APPLY3.get("FE-" + b, APPLY2.get("FE-" + b, APPLY1.get("FE-" + b, answered(b)[1]))))} |')
    L += ['', '### The findings outside the named decisions', '', '| Code | Source | Where | What is wrong | Suggested fix | Why not made | Status |', '|---|---|---|---|---|---|---|']
    for i in sorted(d['findings'], key=key):
        f = d['findings'][i]
        o = f['outcome']
        if o in ('B', 'C'):
            continue
        who = i.split('-')[0]
        why = WHY.get(o) or f['note']
        status = HOLD[f['bundle']] if o == 'H' else STATUS[o]
        status = APPLY3B.get(i, APPLY3.get(i, APPLY2.get(i, APPLY1.get(i, status))))
        L.append(f'| {i} | Fresh-eyes panel, the {ROLE[who]} | {cell(f["where"], 150)} | {cell(f["meets"], 220)} | {cell(f["note"] or f["elevation"], 240)} | {cell(why, 240)} | {status} |')
    L += ['', '### The register analyst’s triage of the 381 rows that stood before this review', '',
          'FE13 gave each standing row one outcome, with its proof or reason and a decision number: 99 already fixed, 35 to elevate now (they feed FE13-01 to FE13-19 above), 142 for the finishing pass, 74 to decline and 31 that need Dustin’s word, 18 of them the relaunch checklist. '
          'The triage is section 7 of `work/handoffs/fresh-eyes/20261209_FE13-Register-Analyst-Review.md`. No earlier row of this register is marked yet: Phase 5’s sort writes each outcome back from that table before the register comes to Dustin (DR-454).', '']
    block = '\n'.join(L)
    t = open(REG, encoding='utf-8').read()
    i = t.find(HEAD)
    after = ''
    if i >= 0:
        # replace this section alone: from its heading to the next line that starts with "## ", or to the end of the file
        m = re.search(r'^## ', t[i + len(HEAD):], re.M)
        after = t[i + len(HEAD) + m.start():] if m else ''
        t = t[:i].rstrip('\n') + '\n'
    out = t.rstrip('\n') + '\n\n' + block + ('\n' + after if after else '')
    rows = sum(1 for l in L if l.startswith('| FE'))
    print(f'{rows} rows: {sum(1 for l in L if l.startswith("| FE-"))} decisions, {rows - sum(1 for l in L if l.startswith("| FE-"))} findings; em dashes {block.count(chr(0x2014))}')
    if '--dry' not in sys.argv:
        open(REG, 'w', encoding='utf-8').write(out)


if __name__ == '__main__':
    main()
