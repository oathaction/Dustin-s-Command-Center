"""Every word and every picture's recipe of the Apply 3 board (work/boards/apply-3/20261215_Apply-3-Board.html).

The board's build script, apply3_board_build.py, imports this file and holds no sentence of its own. To change a word
on the board, change it here and build again:

  python3 -I work/build/scripts/apply/apply3_board_build.py --check

What is here, in the order the board shows it:
  FIGURES     the one dict of byte and export counts. A sentence takes a figure as {name}. The main session sets the
              final figures here at the close and builds again.
  HEAD, TOC   the page's title, opening paragraph and contents line.
  SAY         every caption form, label and slot line the script places.
  PANEL1      what to know first: the reply line and any ask (the main session's), what Dustin approved from a
              description, and the studio's own rulings.
  SECTIONS    the cards: the identity landing, the first sitting, December 29's answers, and stage 3's slot
              (STAGE3_VIEWS and STAGE3_CARDS are the lists the main session fills).
  RECORD      the bytes, the exports, where the build left a finding, what moves on.
  TESTED      Tested and Not tested, as separate lists (the main session's at the close).
  PICS        each picture's recipe, by name: a box of an export, a plate of the guide's page, or an export page at a
              stated density. The script writes each to work/boards/apply-3/img/20261229_<name>-<side>.webp.

Writing rules: chapter 02's and CLAUDE.md's. Plain spoken prose, active voice, no em dashes, no filler words. A
sentence opens on a word and never on a code.
"""

DATE = '20261229'

# ================================================================ the pictures' recipes

_P = '20261205_Research-Brief-01-Page-{:02d}-Proof-1632x2112.png'
_IG = '20261128_Instagram-Post-Imprisonment-Rates-S95-1080x1350.png'
_POSTER = '20261205_Poster-Hearing-Workshop-Poster-Proof-2304x3456.png'
_EXF = '20261205_Explainer-Open-Primaries-Front-Proof-1632x2112.png'
_EXB = '20261205_Explainer-Open-Primaries-Back-Proof-1632x2112.png'
_LETTER = '20261205_Letterhead-Letter-Proof-1632x2112.png'
_HOME = '20261121_Web-Home-Page-{}.png'
_HOME_PAGE = '20261121_Web-Home-Page.html'
_EMAIL600 = '20261128_Email-Working-Issue-600-Light.png'
_AVATAR = '20261128_Avatar-Ampersand-B-Charcoal-Tile-1080x1080.png'


def _cut(name, box=None, scale=1, today='start', **kw):
    """A box (x, y, width, height) of an export, in the export's own pixels. A scale over 1 keeps pixels hard."""
    return dict(cut=name, box=box, scale=scale, today=today, **kw)


def _plate(pid, w=1440, dsf=1, today='start', **kw):
    """A plate of the guide's page, by its specimen id, at a window width and a device scale."""
    return dict(plate=pid, w=w, dsf=dsf, today=today, **kw)


def _page(name, w, dsf, clip, today='start', **kw):
    """An export page in a browser at a window width and a device scale, clipped to a box in CSS pixels."""
    return dict(page=name, w=w, dsf=dsf, clip=clip, today=today, **kw)


_L1_SIDES = {'Today': 'start', 'First-Built': 'c42', 'Built': 'built'}
_L3_PRINT = {'Original': 'work/build/assets/identity/lockups/20261229_L3-Horizontal-Print-Master.svg',
             'Proposed': 'work/boards/apply-3/candidate-masters/asks-20261230/20261230_L3-Horizontal-Print-Lockmark-Place-Candidate.svg'}


_L3_PRINT_WHITE = {'Original': 'work/build/assets/identity/prussian/20261229_L3-Horizontal-Print-Master-Prussian-White.svg',
                   'Proposed': 'work/boards/apply-3/candidate-masters/asks-20261230/20261230_L3-Horizontal-Print-Lockmark-Place-Prussian-White-Candidate.svg'}


def _svgw(height, dsf, clip, scale=1, **kw):
    """The White twins of the same two, on Prussian."""
    return dict(svg=_L3_PRINT_WHITE, ground='#1F2D5A', height=height, dsf=dsf, clip=clip, scale=scale, w=640, sides={'Original': 'tree', 'Proposed': 'tree'}, **kw)


def _svg(height, dsf, clip, scale=1, **kw):
    """L3's print master and its candidate, each drawn alone at a height in CSS pixels with its left edge on a whole
    pixel, on Newsprint, at a device scale, clipped to a box in CSS pixels."""
    return dict(svg=_L3_PRINT, height=height, dsf=dsf, clip=clip, scale=scale, w=640, sides={'Original': 'tree', 'Proposed': 'tree'}, **kw)


PICS = {
    # ---- the identity landing: today is 839c165a
    'C1-Card-Sign-Off': _cut(_IG, [904, 1174, 128, 128], 4),
    'C1-Card-Foot': _cut(_IG, [540, 1100, 540, 250]),
    'C1-Brief-Cover-Lockup': _cut(_P.format(1), [112, 90, 584, 128], note='note_proof'),
    'C1-Running-Head-Lockmark': _cut(_P.format(3), [112, 82, 80, 80], 8, note='note_proof'),
    'C1-Poster-Lockmark': _cut(_POSTER, [780, 78, 164, 164], 4),
    'C1-Email-Footer-Lockmark': _cut('20261128_Email-Footer-Lockmark-48x48.png', None, 8),
    'C1-Plate-S-08-1': _plate('s-08-1-correct'),
    'C2-Site-Bar-1440': _cut(_HOME.format('1440-Light'), [56, 8, 300, 64], 4),
    'C2-Site-Bar-390': _cut(_HOME.format('390-Light'), [12, 8, 240, 40], 5),
    'C2-Site-Bar-360': _cut(_HOME.format('360-Light'), [10, 12, 170, 32], 7),
    'C2-Plate-S-03-6': _plate('s-03-6-correct'),
    'C3-Plate-Lockups': _plate('s-03-lockups'),
    'C3-Plate-L6': _plate('s-03-l6'),
    'C4-Brief-Cover-B-Edge': _cut(_P.format(1), [1180, 1820, 340, 290], 2, note='note_proof'),
    'C4-Avatar-B-Edge': _cut(_AVATAR, [600, 540, 200, 140], 5),
    'C5-Plate-S-04-5': _plate('s-04-5-correct'),
    'C6-Plate-S-04-3-Correct': _plate('s-04-3-correct'),
    'C6-Plate-S-04-3-Failure': _plate('s-04-3-failure'),
    'C6-Phone-S-04-Opener': _plate('s-04-opener', 390),
    'C6-Phone-S-04-2-Correct': _plate('s-04-2-correct', 390),
    'C6-Phone-S-04-2-Failure': _plate('s-04-2-failure', 390),
    'C6-Phone-S-01-18-Correct': _plate('s-01-18-correct', 390),
    'C6-Phone-S-01-18-Failure': _plate('s-01-18-failure', 390),
    'C6-Phone-S-01-19-Correct': _plate('s-01-19-correct', 390),
    'C6-Phone-S-01-19-Failure': _plate('s-01-19-failure', 390),
    'C6-Phone-S-01-20-Correct': _plate('s-01-20-correct', 390),
    'C6-Phone-S-01-20-Failure': _plate('s-01-20-failure', 390),
    'C6-Phone-S-02-27-Correct': _plate('s-02-27-correct', 390),
    'C6-Phone-S-02-27-Failure': _plate('s-02-27-failure', 390),
    'B35-Plate-S-09-1-1x': _plate('s-09-1-correct'),
    'B35-Plate-S-09-1-2x': _plate('s-09-1-correct', 1440, 2),
    'B35-Plate-S-01-Pillars': _plate('s-01-pillars'),
    'B30-Site-Bar-360-1x': _page(_HOME_PAGE, 360, 1, [0, 0, 360, 56], scale=3),
    'B30-Site-Bar-360-1-5x': _page(_HOME_PAGE, 360, 1.5, [0, 0, 360, 56], scale=2),
    'B30-Site-Bar-360-2x': _page(_HOME_PAGE, 360, 2, [0, 0, 360, 56]),
    'T1-Plate-Watermark-Correct': _plate('s-12-watermark-correct'),
    'T1-Plate-Watermark-Failure': _plate('s-12-watermark-failure'),
    'L1-Email-Masthead': _cut(_EMAIL600, [0, 64, 600, 96], sides=_L1_SIDES),
    'L1-Email-Masthead-Lockmark': _cut(_EMAIL600, [244, 82, 64, 60], 10, sides=_L1_SIDES),
    'L1-Site-Bar-Lockmark-2x': _page(_HOME_PAGE, 1440, 2, [284, 8, 64, 64], scale=5),
    # ---- the first sitting: today is ed4f1708
    'DR487-End-Frame': _cut('20261201_Video-End-Frame-1920x1080.png', [460, 848, 1000, 232], today='ed4'),
    'DR487-End-Frame-Upright': _cut('20261201_Video-End-Frame-1080x1920.png', [0, 960, 1080, 288], today='ed4'),
    'DR489-Page-19': _cut(_P.format(19), [112, 750, 940, 600], today='ed4', note='note_proof'),
    'B11-Cover-Label': _cut(_P.format(1), [112, 226, 1400, 100], today='ed4', note='note_proof'),
    'B11-Poster-Label': _cut(_POSTER, [112, 262, 2080, 150], 0.6, today='ed4'),
    'B11-Explainer-Label': _cut(_EXF, [1040, 530, 470, 500], today='ed4', note='note_proof'),
    'B13-Poster': _cut(_POSTER, None, 0.25, today='ed4'),
    'B13-Poster-Headline': _cut(_POSTER, [96, 290, 2112, 1300], 0.5, today='ed4'),
    'B13-Poster-Access-Line': _cut(_POSTER, [112, 2350, 1890, 330], 0.6, today='ed4'),
    'B24-Page-10': _cut(_P.format(10), None, 0.4, today='ed4'),
    'B24-Page-13': _cut(_P.format(13), None, 0.4, today='ed4'),
    'B24-Page-12-Lists': _cut(_P.format(12), [144, 1300, 1376, 460], today='ed4', note='note_proof'),
    'B24-Page-16-Dates': _cut(_P.format(16), [860, 740, 700, 320], today='ed4', note='note_proof'),
    'B25-Cover': _cut(_P.format(1), None, 0.4, today='ed4'),
    'B25-Page-05': _cut(_P.format(5), None, 0.4, today='ed4'),
    'B27-Page-04-Foot-Line': _cut(_P.format(4), [180, 1940, 480, 60], 2, today='ed4', note='note_proof'),
    'B28-Explainer-Back': _cut(_EXB, None, 0.4, today='ed4'),
    'B28-Letter': _cut(_LETTER, None, 0.4, today='ed4'),
    'B28-Letter-Second-Sheet': _cut('20261215_Letterhead-Second-Sheet-Proof-1632x2112.png', None, 0.4, today=None),
    'B28-Slide-Section': _cut('20261215_Slides-Open-Primaries-Briefing-2-Section-1920x1080.png', None, 0.5, today=None),
    'B28-Slide-Ask': _cut('20261215_Slides-Open-Primaries-Briefing-5-Ask-1920x1080.png', None, 0.5, today=None),
    'B29-Cover-B': _cut(_P.format(1), [440, 900, 1192, 1212], 0.5, today='ed4'),
    'B29-Plate-S-04-8': _plate('s-04-8-correct', today='ed4'),
    'B30-Avatar-Tile': _cut(_AVATAR, None, 0.5, today='ed4'),
    'B35-Plate-S-10-9': _plate('s-10-9-correct', today='ed4', box=[0, 1180, 867, 420]),
    'S106-Guide-Line': _cut(_EXB, [140, 430, 1320, 170], today='ed4', note='note_proof'),
    'PA-Page-03': _cut(_P.format(3), [112, 226, 1250, 490], today='ed4', note='note_proof'),
    'PA-Page-09-Apostrophe': _cut(_P.format(9), [112, 250, 1040, 160], today='ed4', note='note_proof'),
    'PA-Page-12-Intro': _cut(_P.format(12), [144, 440, 1120, 320], today='ed4', note='note_proof'),
    'PA-Page-15-Rail': _cut(_P.format(15), [1140, 1280, 350, 520], today='ed4', note='note_proof'),
    'PA-Explainer-Front': _cut(_EXF, None, 0.4, today='ed4'),
    'PA-Slide-Source-Line': _cut({'Today': '20261205_Slides-Open-Primaries-Briefing-2-Content-1920x1080.png', 'Built': '20261205_Slides-Open-Primaries-Briefing-3-Content-1920x1080.png'}, [112, 500, 1340, 550], today='ed4'),
    'T9-Plate-S-25-7': _plate('s-25-7-correct', today='ed4', box=[0, 0, 867, 640]),
    # ---- the asks of December 30: nothing is built; original beside proposal (CLAUDE.md, gate rule 4)
    'Q1-L3-48px-1x': _svg(48, 1, [0, 0, 312, 80]),
    'Q1-L3-48px-2x': _svg(48, 2, [0, 0, 312, 80]),
    'Q1-L3-48px-3x': _svg(48, 3, [0, 0, 312, 80]),
    'Q1-Lockmark-1x': _svg(48, 1, [236, 8, 64, 64], 8),
    'Q1-Lockmark-2x': _svg(48, 2, [236, 8, 64, 64], 4),
    'Q1-Lockmark-3x': _svg(48, 3, [236, 8, 64, 64], 3),
    'Q1-L3-Print-Half-Inch': _svg(96, 1, [0, 0, 600, 128], note='note_print_192'),
    'Q1-White-L3-48px-1x': _svgw(48, 1, [0, 0, 312, 80]),
    'Q1-White-L3-48px-2x': _svgw(48, 2, [0, 0, 312, 80]),
    'Q1-White-L3-48px-3x': _svgw(48, 3, [0, 0, 312, 80]),
    'Q1-White-Lockmark-1x': _svgw(48, 1, [236, 8, 64, 64], 8),
    'Q1-White-Lockmark-2x': _svgw(48, 2, [236, 8, 64, 64], 4),
    'Q1-White-Lockmark-3x': _svgw(48, 3, [236, 8, 64, 64], 3),
    'Q1-White-L3-Print-Half-Inch': _svgw(96, 1, [0, 0, 600, 128], note='note_print_192'),
    'FW-Plate-S-16-11-Failure': _plate('s-16-11-failure', 360, 1, today='close4'),
    'FW-Plate-S-16-11-Keys': {'from': 'FW-Plate-S-16-11-Failure', 'box': [186, 440, 100, 112], 'scale': 4, 'sides': {'Today': 'close4', 'Built': 'built'}},
    'Q2-H3-Title': dict(page='guide', sel='#rule-06-2 .rule-h', pad=8, w=1440, dsf=1, wait=6000, sides={'Today': 'built'}),
    'Q2-H3-Title-Words': {'from': 'Q2-H3-Title', 'box': [160, 4, 200, 42], 'scale': 4, 'sides': {'Today': 'built'}},
    # ---- December 29's answers: today is 839c165a
    'DR509-Welcome-Image': _cut('20261128_Substack-Welcome-Image-1360x630.png', None, 0.5),
    'DR509-Welcome-Wordmark': _cut('20261128_Substack-Welcome-Image-1360x630.png', [310, 260, 740, 110]),
    'DR509-Welcome-Page': _cut('20261202_Substack-Welcome-Page-1440x900.png', [420, 180, 600, 150]),
    'DR510-Home-Pillars-1x': _cut(_HOME.format('1440-Light'), [64, 170, 1120, 96]),
    'DR510-Home-Icon-1x': _cut(_HOME.format('1440-Light'), [80, 186, 64, 64], 8),
    'DR510-Home-Pillars-2x': _page(_HOME_PAGE, 1440, 2, [64, 170, 560, 96]),
    'DR510-Home-Icon-2x': _page(_HOME_PAGE, 1440, 2, [80, 186, 64, 64], scale=4),
    'DR512-Row-1x': _plate('s-10-1-correct', box=[20, 124, 827, 134]),
    'DR512-Row-2x': _plate('s-10-1-correct', 1440, 2, box=[40, 248, 1654, 268]),
    'DR512-Icon-1x': _plate('s-10-1-correct', box=[109, 140, 64, 58], scale=8),
    'DR512-Icon-2x': _plate('s-10-1-correct', 1440, 2, box=[218, 280, 128, 116], scale=4),
}


# ================================================================ the figures, in one dict

_F = {
    # The main session sets these at the close and builds again. Every sentence below reads them by name.
    # At the close: set page_now and page_now_at, write TESTED's two lists, then set final to True, which takes
    # the three slot lines (the bytes, Tested, Not tested) off the page.
    'final': True,                  # True once the closing commit's figures and the test lists are in
    'base_page': 15400153,          # the page before the apply pass
    'page_sitting1_start': 15595414,   # the page at ed4f1708, where the first sitting opened
    'page_sitting1': 15640448,      # the page at the first sitting's close, 839c165a
    'page_stage2': 15660141,        # the page at stage 2's base, a5d18f07
    'page_stage3': 15674355,        # the page at stage 3's closing run
    'page_now': 15678882,           # the page this board reports
    'page_now_at': "at commit d43eaad4, the final page, which is version 22",   # where that page stands, as the sentence says it
    'host_limit': 16777216,         # the host's limit for one published file, 16 MiB
    'exports_all': 223,
    'stage2_same': 55, 'stage2_moved': 168, 'stage2_pictures_in_a_mark': 142,
    'sitting1_files': 225, 'sitting1_same': 158, 'sitting1_moved': 60, 'sitting1_new': 5, 'sitting1_gone': 2,
    'control_same': 216,
    'stage3_same': 103, 'stage3_moved': 120,           # against stage 2's base
    'pass2_same': 37, 'pass2_moved': 186,              # stage 3's close against 839c165a
}
_F['added_sitting1'] = _F['page_sitting1'] - _F['page_sitting1_start']
_F['added_stage2'] = _F['page_stage2'] - _F['page_sitting1']
_F['added_stage3'] = _F['page_stage3'] - _F['page_stage2']
_F['added_since_stage3'] = _F['page_now'] - _F['page_stage3']
_F['net_pass'] = _F['page_now'] - _F['base_page']
_F['under_16mb'] = 16000000 - _F['page_now']
_F['under_host'] = _F['host_limit'] - _F['page_now']
FIGURES = _F


# ================================================================ the page's head

HEAD = {
    'doc_title': "Oath & Action Edition 06: Apply 3 board",
    'search': "A private review board for the Oath & Action brand guide, Edition 06. It shows what the third apply pass built from Dustin Cathcart’s answers, in print, in the identity masters and in the display type, today beside built.",
    'mast': "Edition 06, Apply 3 board, December 30, 2026",
    'for': "For Dustin Cathcart, Founder and Editor. Private.",
    'h1': "Apply 3, as built",
    'lede': "Apply 3 is the last of the three passes that carry out the fresh-eyes plan you approved on December 10. It ran in two sittings: print and the guide’s rule rows on December 15 and 16, then the identity masters on December 29, with the display type after them. This board shows each decision the pass has built, with today’s picture beside the built one.",
    'toc_label': "On this board",
    'theme_group': "The board’s theme", 'theme_auto': "Match my device", 'theme_light': "Light", 'theme_dark': "Dark",
    'foot': "Built by `work/build/scripts/apply/apply3_board_build.py` from the words and recipes in `apply3_board_data.py`, beside it. The pictures are in `work/boards/apply-3/img/`, each a file with no loss.",
}

TOC = [('first', "What to know first"), ('landing', "The identity landing"), ('sitting', "The first sitting"), ('dec29', "December 29’s answers"),
       ('stage3', "Stage 3: the display type"), ('record', "The record"), ('tested', "Tested and Not tested")]

SIDES = {'Today': "Today", 'Built': "As built", 'First-Built': "As first built", 'No-Spans': "Built without the spans", 'Original': "Original", 'Proposed': "Proposed"}

SAY = {
    # captions
    'cap_own': "Shown at its own pixels, {w} px wide.",
    'cap_hard': "Enlarged {s} times with hard pixels, {w} px wide.",
    'cap_reduced': "Reduced to {pct} percent, {w} px wide. Press it to open the picture alone.",
    'cap_dsf': "Captured at {dsf} device pixels to each CSS pixel.",
    'cap_file': "Shown at its own pixels, {w} px wide.",
    'note_proof': "A proof holds 192 pixels to the inch, twice the size of the printed page on a 96 dpi screen.",
    'note_print_192': "Drawn 0.50 in tall at 192 pixels to the inch, as the proofs are.",
    'scroll_hint': "Scroll the picture sideways to see all of it.",
    'opens_alone': " (opens the picture alone)",
    # slots and gaps
    'gap_k': "Not here yet",
    'slot_k': "To come",
    'slot_stage3': "To come when stage 3 closes",
    'slot_main': "From the main session at the close",
    'gap_pic': "{kind}: {label}. This picture (img/{file}) has not been made.",
    'gap_recipe': "No recipe is written for the picture named {label}.",
    'gap_view': "{label}: no picture is named for this view.",
    'gap_editor': "The editor’s row {label} was not found in its notes.",
    'gap_scores': "The creative director’s scores are not there to read ({label}).",
    # panel 1
    'tag_ask': "For your answer",
    'rec_k': "The studio recommends.",
    'pick_k': "The studio’s pick.",
    'yes_k': "A yes lands.",
    'no_k': "A no leaves.",
    'asks_toc': "The five asks",
    'reply_k': "The reply",
    'reply_wait': "The reply line stands here.",
    'reply_wait_note': "The main session writes it at the close, with any ask above it.",
    # the board's own check
    'own_tested_h': "This board: tested",
    'own_not_h': "This board: not tested",
    'own_text': "The board’s text check on this build: {line}",
    'own_pics': "{pics} pictures placed on this build, each read from its file and set at the file’s own width and height.",
    'own_check': "The board in one browser ({ran}), on a copy wrapped as the host wraps it: axe found {axe} faults at {widths} px in the light and the dark theme; the page scrolls sideways by {overflow} px in all; {links} in-page links, {broken} unresolved; {imgs} pictures, {unloaded} not loaded and {scaled} drawn at any width but the file’s own.",
    'own_no_check': "The board’s browser check (axe, sideways scroll, links, pictures) has not run on this build.",
    'own_gaps': "{gaps} labeled gaps stand on this build, each a picture or a list that was not there to read.",
    'own_not': [
        "The board in Safari, Firefox or a screen reader, at 1024 px, and inside the host’s real wrapper. The check copies the wrapper’s base style.",
    ],
    'text_pass': "0 em or en dashes, 0 filler words in the board’s own lines, 0 straight apostrophes, every picture with an alt of 12 characters or more and its own size set, no heading skips, no duplicate ids, every in-page link resolving.",
    'text_fail': "it fails on {fails}.",
    'dump_h': "# The Apply 3 board’s text, for the copy editor",
    'dump_lede': "Written by `apply3_board_build.py` from the built page. Each line gives the panel (its section id), what the text is (a heading, a paragraph, a list item, a table cell, a caption or a picture’s alt) and the words. Every sentence is fixed in `work/build/scripts/apply/apply3_board_data.py`; the Today and As built cells of the sixteen rows are the editor’s, read from its notes at each build.",
}


# ================================================================ panel 1: what to know first

PANEL1 = {
    'title': "What to know first",
    'lede': "Five things need your word, and they come first. Under them are four things you approved on December 29 from a description, shown here for the first time, and four rulings the studio made on its own. Each links to its card. Two terms recur on this board: a master is the one drawing of a mark that every copy is made from, and a master has landed when it is put into use in the guide and the kit.",
    # The main session's slots. An ask is {'title', 'body', 'recommend'}; the reply line is one sentence Dustin can send back.
    'asks_lede': "Nothing is built for any of the five. The studio makes each change you say yes to in the next working session, chat 17, the first of Phase 5, before that session’s own work. One reply line after the fifth takes the studio’s pick on all five.",
    'asks': [
        {'id': 'q1', 'tag': "For your answer · ask 1", 'title': "The lockmark’s place inside L3’s print master", 'short': "1. The lockmark’s place in L3’s print master",
         'text': [
             "L3 is the lockup that sets the lockmark beside the wordmark. Today the email and the site’s bar on dense screens draw its print master 0.57 px to the right, so the lockmark’s upright links land on whole pixels. No rule tells a producer to do that. A producer who places the lockup as Rule 03.6 gives it gets soft upright links.",
             "The proposal moves the lockmark 2.6 units to the right inside the master, which is 0.57 px with the lockup 48 px tall. The space between the wordmark and the lockmark becomes 0.626 of the capitals’ height, where the master has 0.60, and the kit no longer needs to move the lockup.",
             "This changes a landed master, so the original stands beside the proposal at actual sizes. Each is drawn alone, 48 px tall, with its left edge on a whole pixel, at 1x, 2x and 3x, which is one, two and three device pixels to each CSS pixel. The master stands on Newsprint first, and its White twin on Prussian follows. It is row DD3b-1 in the register, the studio’s list of findings, and the studio’s first answer to the fault is on [the card for the email’s masthead](#c-l1).",
         ],
         'views': [
             {'label': "The lockup 48 px tall on a 1x screen", 'pair': 'Q1-L3-48px-1x'},
             {'label': "Its lockmark on a 1x screen", 'pair': 'Q1-Lockmark-1x'},
             {'label': "The lockup 48 px tall on a 2x screen", 'pair': 'Q1-L3-48px-2x'},
             {'label': "Its lockmark on a 2x screen", 'pair': 'Q1-Lockmark-2x'},
             {'label': "The lockup 48 px tall on a 3x screen", 'pair': 'Q1-L3-48px-3x'},
             {'label': "Its lockmark on a 3x screen", 'pair': 'Q1-Lockmark-3x'},
             {'label': "The lockup at print size, 0.50 in tall", 'pair': 'Q1-L3-Print-Half-Inch'},
             {'label': "The White twin on Prussian, 48 px tall on a 1x screen", 'pair': 'Q1-White-L3-48px-1x'},
             {'label': "The White twin’s lockmark on a 1x screen", 'pair': 'Q1-White-Lockmark-1x'},
             {'label': "The White twin on a 2x screen", 'pair': 'Q1-White-L3-48px-2x'},
             {'label': "The White twin’s lockmark on a 2x screen", 'pair': 'Q1-White-Lockmark-2x'},
             {'label': "The White twin on a 3x screen", 'pair': 'Q1-White-L3-48px-3x'},
             {'label': "The White twin’s lockmark on a 3x screen", 'pair': 'Q1-White-Lockmark-3x'},
             {'label': "The White twin at print size, 0.50 in tall", 'pair': 'Q1-White-L3-Print-Half-Inch'},
         ],
         'yes': "The two master files, L3’s print master and its White twin on Prussian. The email, the site’s bar and Rule 03.6’s email view stop moving the lockup, and the studio makes the exports of chapters 20 to 23 again.",
         'no': "Today’s master, and the 0.57 px move in the email and the site’s bar. If you ask, one sentence in Rule 03.6’s rows tells a producer to make the same move.",
         'pick': "Yes. The creative director and the design director both pick it."},
        {'id': 'q2', 'tag': "For your answer · ask 2", 'title': "“After r” in H3", 'short': "2. “After r” in H3",
         'text': [
             "B26, the display type you approved, repairs the space after an r in the title, section and figure styles. Rule titles are set in H3, which B26 leaves out, and there an r can still touch the letter after it. The studio’s own count finds 30 touching pairs in 708 across the rule titles of chapters 05 to 07, most of them after an r, and Rule 06.4’s correct plate shows one.",
             "The proposal gives H3 the same repair, tested as stage 3 was. Engineer G’s row for it is EG3b-1.",
         ],
         'views': [
             {'label': "One H3 rule title today, Rule 06.2’s, on the guide’s page at a 1440 px window", 'pair': 'Q2-H3-Title'},
             {'label': "Its words “every size”", 'pair': 'Q2-H3-Title-Words'},
         ],
         'yes': "The same repair in every H3 line of the guide, weighed in bytes first and proved as stage 3 was. Nothing is built, so no picture of the proposal exists; [the card for B26](#c-b26) shows the repair in the larger styles.",
         'no': "Rule titles as they are today. The finding stays in the register.",
         'pick': "Yes."},
        {'id': 'q3', 'tag': "For your answer · ask 3", 'title': "Rule 09.3’s row for an exported image and print, at 48 px", 'short': "3. Rule 09.3’s row at 48 px",
         'text': ["The row gives a producer the 16 px and 24 px cases and says nothing for 48 px, the size B35 gave its own drawing. The “fit” in the row is a pixel fit, a drawing set on whole pixels for one size."],
         'words': {'caption': "The row", 'head': ["Row", "Today", "Proposed"], 'rows': [
             ["Rule 09.3, Exported image and print", "At 24 px, the fit in an image exported at 1x; the master in an image exported at 2x or more and in print. At 16 px, the fit",
              "Today’s words, and one sentence more: “At 48 px, the fit in an image exported at 1x; the master with its line at 5.33 units in an image exported at 2x or more and in print.”"]]},
         'yes': "The one sentence, in Rule 09.3’s row.",
         'no': "The row as it is. A producer who exports an icon at 48 px has no line to follow.",
         'pick': "Yes."},
        {'id': 'q4', 'tag': "For your answer · ask 4", 'title': "Rule 03.4 and the wordmark’s minimum, said screen by screen", 'short': "4. Rule 03.4, screen by screen",
         'text': [
             "Rule 03.4’s sentence, and the minimum sizes cell for the wordmark that you approved on December 29, both give “every denser screen” the display master and then give screens under 2x the 16 px master. A reader has to undo the first half to follow the second.",
             "The proposal says it screen by screen, “On a 1x screen”, “Over 1x and under 2x” and “From 2x”, with no figure changed. The table’s cell takes all three parts. Rule 03.4’s sentence is about denser screens, since the sentence before it covers a 1x screen, so it takes the last two. “From 20 px” is written out for screens over 1x and under 2x, where today’s words only imply it. A copy editor wrote the proposed words on December 30, and the editor signs them before they go in.",
         ],
         'words': {'caption': "Today’s words beside the proposed words", 'head': ["Where", "Today", "Proposed"], 'rows': [
             ["Rule 03.4, the sentence", "On every denser screen, such as a phone, and in print, place the display master at every size from 16 px tall; a wordmark 16 to 19 px tall keeps its 16 px master on a screen under 2x, and the display master takes over from 2x.", "Over 1x and under 2x, a wordmark 16 to 19 px tall keeps the 16 px master, and the display master serves every size from 20 px. From 2x, as on a phone, and in print, place the display master at every size from 16 px tall."],
             ["The minimum sizes table, L1 Wordmark, Screen minimum", "16 px tall. On a 1x screen: 16 px master from 16 to 19 px tall (152 px wide), 24 px master from 20 to 39 px, display master from 40 px. On every denser screen: display master, and under 2x the 16 px master from 16 to 19 px tall", "16 px tall. On a 1x screen: 16 px master from 16 to 19 px tall (152 px wide), 24 px master from 20 to 39 px, display master from 40 px. Over 1x and under 2x: 16 px master from 16 to 19 px tall, display master from 20 px. From 2x: display master from 16 px tall"]]},
         'yes': "The proposed words above, in Rule 03.4 and in the table’s cell, once the editor has signed them. If the editor changes a word, the next board shows you the change.",
         'no': "Today’s words.",
         'pick': "Yes."},
        {'id': 'q5', 'tag': "For your answer · ask 5", 'title': "The video never says who made it", 'short': "5. The video’s spoken name",
         'text': [
             "The name plate at 0:03 shows the host’s name and role, and nobody says them. That holds the video’s accessibility score at 4 of 5 on the rubric. The accessibility lead’s row for it is AL3-1.",
             "The proposal is one spoken line at 0:03, in your own words, with your name, your role and “Oath & Action”. The video would then run a few seconds past the 69 seconds you approved (DR-487).",
         ],
         'yes': "Your line, spoken at 0:03, in the script, the captions and the transcript. Send the line with your reply or when the next session opens; nothing is recorded or built before it arrives.",
         'no': "The video as you approved it, at 69 seconds, with its accessibility score at 4.",
         'pick': "Yes, with your words. The studio has written no line for you, so a yes also needs the line you want to say."},
    ],
    'no_ask': "No new ask is open today.",
    'reply_line': "Apply 3 board: by name, the lockmark’s place inside L3’s print master: yes; “After r” in H3: yes; Rule 09.3’s row at 48 px: yes; Rule 03.4 and the wordmark’s minimum, screen by screen: yes; one spoken line at 0:03 in my words: yes.",
    'reply_note': "This line takes the studio’s pick on all five. To answer one differently, name it and say what you want. For ask 5, add the line you want to say, or send it when the next session opens.",
    'seen': {
        'title': "Approved on December 29 from a description, shown here for the first time",
        'lede': "You said yes to each of these before a picture of it existed. Each can come out on your word.",
        'items': [
            {'title': "Sixteen rule rows.", 'body': "The landing put their words out of date, and each now states what is drawn (DR-508).", 'card': 'dr508', 'link': "See the sixteen rows, today’s words beside the built words."},
            {'title': "The Substack welcome image.", 'body': "It now draws the wordmark from the display master. Before, it enlarged the 24 px master 3.2 times (DR-509).", 'card': 'dr509', 'link': "See the welcome image."},
            {'title': "The home page’s pillar icons at 48 px.", 'body': "They take the 48 px drawing that Rule 09.3 now sets for that size (DR-510).", 'card': 'dr510', 'link': "See the icons at 1x and at 2x."},
            {'title': "Rule 10.1’s pillar sample.", 'body': "The Track icon in the table of six families takes the same 48 px drawing (DR-512).", 'card': 'dr512', 'link': "See the sample at 1x and at 2x."},
        ],
    },
    'rulings': {
        'title': "The studio’s own rulings you should see",
        'lede': "No answer of yours names these four. The studio ruled on each inside the approved work, and the decision log holds each one.",
        'items': [
            {'title': "A plate keeps one drawing, and the live marks carry two.", 'body': "A plate in the guide is a picture of a master, so it keeps one drawing. The marks a reader meets live, such as the guide’s masthead and the site’s bar, carry two drawings with one shown (ruling R-B).", 'card': 'rb', 'link': "See the ruling."},
            {'title': "The hinge headline’s new floor reaches ten more plates than its decision row lists.", 'body': "The row for DR-497 names Rule 04.3’s plates and the chapter opener. The identity board’s card said a yes covers every plate that sets a small hinge headline on Newsprint, so ten more plates follow on a phone.", 'card': 'c6', 'link': "See all thirteen plates."},
            {'title': "The pair after r takes a new form.", 'body': "The code the plan described moved some headlines’ line breaks and cut the font’s kerning, the spacing it sets between two given letters, on both sides of the pair, so the build wraps the r alone (Spec 17b).", 'card': 'spec17b', 'link': "See the form."},
            {'title': "The email’s masthead and the site’s dense bar draw L3’s print lockup 0.57 px to the right.", 'body': "Rule 03.6’s email view shows the same. The design director found the lockmark’s upright links soft at 1x, where one CSS pixel is one device pixel. Its other row, a move of the lockmark inside the master, was not made, and no master changed (D5-759). That move is ask 1 above.", 'card': 'l1', 'link': "See today, first built and mended."},
        ],
    },
}


# ================================================================ the cards

_ED4 = "Today in this pair is ed4f1708, the commit the first sitting opened on."

LANDING = {
    'id': 'landing',
    'title': "The identity landing",
    'toc_label': "The identity cards",
    'lede': [
        "The first eleven cards in this part are your answers of December 16, given by name on the identity board (DR-492 to DR-503). The two cards after them are rulings of the studio’s own. The 58 candidate drawings landed as masters on December 29. That day’s sitting ran in two stages: stage 2 was the landing, and stage 3 is the display type. Today in this part is commit 839c165a, the saved copy of the files the December 29 sitting opened on. Built is the files as they stood at stage 3’s closing run, so a built picture also holds the display type wherever its page sets a headline.",
        "Each pair shows today first and built second. An enlargement draws each pixel as a hard square, and its caption says the scale.",
    ],
    'cards': [
        {'id': 'c1', 'tag': "C1 · DR-492", 'title': "The lockmark takes two smooth masters", 'short': "The lockmark (C1)",
         'text': [
             "The lockmark now has a smooth small master and a smooth display master, drawn on the proportions of the 24 px and 48 px pixel masters, with White twins and a print master for L3, the lockup that sets the lockmark beside the wordmark. A denser screen, a printed page and a picture made at twice size draw the smooth masters. Today’s 16 px master stays from 16 to 23 px on every screen, and the two pixel masters still serve 1x screens, where one CSS pixel is one device pixel.",
             "It stands in the social card’s 96 px sign-off, the brief’s cover and running heads, the poster, the email’s footer, and Rules 08.1 and 08.2.",
             "The export proof read the {stage2_pictures_in_a_mark} pictures that changed and found every changed pixel inside a mark’s box. The design director compared the brief’s cover lockup and the email footer’s lockmark with the identity board’s pictures by script, and no pixel differs. The new sign-off passed the feed test on four grounds, at 500 and 360 px.",
         ],
         'views': [
             {'label': "The social card’s 96 px sign-off, on an Instagram post of 1080 by 1350 px", 'pair': 'C1-Card-Sign-Off'},
             {'label': "The same card’s foot", 'pair': 'C1-Card-Foot'},
             {'label': "The lockup on the brief’s cover", 'pair': 'C1-Brief-Cover-Lockup'},
             {'label': "The lockmark in the brief’s running head, page 3", 'pair': 'C1-Running-Head-Lockmark'},
             {'label': "The poster’s lockmark", 'pair': 'C1-Poster-Lockmark'},
             {'label': "The email footer’s lockmark picture, 48 by 48 px", 'pair': 'C1-Email-Footer-Lockmark'},
             {'label': "Rule 08.1’s plate on the guide’s page, at a 1440 px window", 'pair': 'C1-Plate-S-08-1'},
         ]},
        {'id': 'c2', 'tag': "C2 · DR-493", 'title': "The small wordmarks are redrawn on whole pixels", 'short': "The small wordmarks (C2)",
         'text': [
             "The wordmark’s 16 px and 24 px masters are redrawn so every stem and bar sits on whole pixels. Each repeated letter is one drawing, and both A’s are one symmetric drawing. Ten files are cut from the two masters. Their sizes and boxes stay, and so do the ranges they serve.",
             "It stands in the site’s and the atlas’s bars, in the guide’s own masthead and in chapter 03’s plates.",
             "Engineer M compared L3’s masthead master with the earlier file on four grounds at 1x and 2x. Every changed pixel lies inside the wordmark’s 221 by 24 px box, and the lockmark’s box holds none. The design director matched the site’s bar at 1440 and 390 px to the identity board’s pictures by script, and no pixel differs.",
         ],
         'views': [
             {'label': "The site’s bar at a 1440 px window on a 1x screen: L3 with the 24 px wordmark", 'pair': 'C2-Site-Bar-1440'},
             {'label': "The bar on a 390 px phone at 1x: the 24 px wordmark", 'pair': 'C2-Site-Bar-390'},
             {'label': "The bar on a 360 px phone at 1x: the 16 px wordmark", 'pair': 'C2-Site-Bar-360'},
             {'label': "Rule 03.6’s plate, three mastheads at true size", 'look': "The email view now draws L3’s print master, as a picture made at twice size does.", 'pair': 'C2-Plate-S-03-6'},
         ]},
        {'id': 'c3', 'tag': "C3 · DR-494", 'title': "Lockups L4 to L7 get master files", 'short': "Lockup files (C3)",
         'text': [
             "Lockups L4, L5 and L6, and L7 for each of the four pillars, now have master files with White twins. That is seven files where Rule 03.2 told a builder to build each one, and the rule now lists them.",
             "Rule 03.2’s plate places L4 and L5 from their files, and the L6 plate places L6. On L6 the White lockmark is the smooth display master, which holds its place beside the wordmark.",
             "No plate on the guide’s page draws an L7 file. Each L7 file holds the display master, and the sheets show L7 at smaller sizes, where the rule builds it from the 24 px master. The gap is listed in [the record](#left).",
         ],
         'views': [
             {'label': "Rule 03.2’s plate of lockups, at a 1440 px window", 'pair': 'C3-Plate-Lockups'},
             {'label': "The L6 plate", 'look': "The plate is 932 px wide and runs past the figure’s 867 px column, so this capture cuts its left end. The lockmark at the right is what changed.", 'pair': 'C3-Plate-L6'},
         ]},
        {'id': 'c4', 'tag': "C4 · DR-495", 'title': "One edge inside ampersand B is straight", 'short': "Ampersand B’s edge (C4)",
         'text': [
             "One edge inside the arm of ampersand B bowed. It is now a straight line. The edge moves 0.127 units at most, where B’s master is drawn with capitals 100 units tall. It changes in every master in use that carries B’s display outline, with their White twins.",
             "The change shows where B is largest: the crop on the brief’s cover, the back cover and the avatar tile. On the poster B stands only inside the wordmark, where the export proof counts six changed pixels.",
         ],
         'views': [
             {'label': "The inner edge of B’s arm on the brief’s cover", 'pair': 'C4-Brief-Cover-B-Edge'},
             {'label': "The same edge on the avatar tile, 1080 by 1080 px", 'pair': 'C4-Avatar-B-Edge'},
         ]},
        {'id': 'c5', 'tag': "C5 · DR-496", 'title': "The hinge diagram says IMPROVE", 'short': "IMPROVE (C5)",
         'text': [
             "The hinge diagram’s second word reads IMPROVE in place of IMPACT, in its display master and its White twin. Rule 04.5, its plate’s label and alt, and every other line in the guide that said IMPACT follow. Chapter 12’s index plate now says of the diagram “understand, then improve”.",
             "The compact masters carry no word and did not change.",
         ],
         'views': [{'label': "Rule 04.5’s plate at a 1440 px window", 'pair': 'C5-Plate-S-04-5'}]},
        {'id': 'c6', 'tag': "C6 · DR-497 and DR-498", 'title': "A small hinge headline’s ampersand takes the headline’s ink on Newsprint", 'short': "The hinge headline’s floor (C6)",
         'text': [
             "In a hinge headline on Newsprint, ampersand B keeps Pillar Red with its keyline in the title and section styles. In H3 and smaller styles it now takes the headline’s ink, because the keyline covered B’s thin strokes at that size. On White and Charcoal it stays red. This changes DR-330.",
             "Rule 04.3 also gained the sentence you approved as the second question (DR-498): where a hinge headline sets smaller than large text, under 24 px, or under 18.66 px in a bold face, B takes the headline’s ink on every ground. No hinge style sets that small today.",
             "In Rule 04.3’s correct plate the third headline now draws B in Charcoal. The failure plate sets its headline in the section style, as the decision names. Its card and the twin beside it stand 390 px wide, 32 px wider than the chapter’s other cards, because the second phrase runs 337 px in that style. The design director passed the width as built.",
             "**The reach, a studio ruling.** The same floor reaches ten more plates that set an H3 hinge headline on Newsprint in a window under 48em: Rule 04.2’s two cards, and eight plates of chapters 01 and 02 (Rules 01.18, 01.19, 01.20 and 02.27, each correct and failure). The decision’s row lists fewer plates than the identity board’s card promised, so all thirteen plates stand below: Rule 04.3’s two at a 1440 px window, and eleven phone captures. At a 1440 px window the ten keep the section size and the red B. Each phone capture is the figure’s 350 px column at a 390 px window, so a 358 px card runs 8 px past its right edge.",
             "The accessibility lead measured the 17 phone ampersands at 13.29 to 1 against Newsprint. Engineer S compared the eight plates of chapters 01 and 02 before and after: at 1440 px every pixel is the same, and at 390 px only B moves.",
         ],
         'views': [
             {'label': "Rule 04.3’s correct plate at a 1440 px window", 'pair': 'C6-Plate-S-04-3-Correct'},
             {'label': "Rule 04.3’s failure plate at a 1440 px window", 'pair': 'C6-Plate-S-04-3-Failure'},
             {'label': "Chapter 04’s opener on a phone", 'pair': 'C6-Phone-S-04-Opener'},
             {'label': "Rule 04.2’s correct card on a phone", 'pair': 'C6-Phone-S-04-2-Correct'},
             {'label': "Rule 04.2’s failure card on a phone", 'pair': 'C6-Phone-S-04-2-Failure'},
             {'label': "Rule 01.18’s correct plate on a phone", 'pair': 'C6-Phone-S-01-18-Correct'},
             {'label': "Rule 01.18’s failure plate on a phone", 'look': "The plate teaches one fault, the red second phrase. Today a red ampersand stood beside it, and in the built plate the phrase is the card’s only red.", 'pair': 'C6-Phone-S-01-18-Failure'},
             {'label': "Rule 01.19’s correct plate on a phone", 'pair': 'C6-Phone-S-01-19-Correct'},
             {'label': "Rule 01.19’s failure plate on a phone", 'pair': 'C6-Phone-S-01-19-Failure'},
             {'label': "Rule 01.20’s correct plate on a phone", 'pair': 'C6-Phone-S-01-20-Correct'},
             {'label': "Rule 01.20’s failure plate on a phone", 'pair': 'C6-Phone-S-01-20-Failure'},
             {'label': "Rule 02.27’s correct plate on a phone", 'pair': 'C6-Phone-S-02-27-Correct'},
             {'label': "Rule 02.27’s failure plate on a phone", 'pair': 'C6-Phone-S-02-27-Failure'},
         ]},
        {'id': 'b35', 'tag': "B35 · DR-499", 'title': "The pillar icons get a 48 px drawing", 'short': "The 48 px pillar icons (B35)",
         'text': [
             "On every screen under 2x, the 48 px pillar row draws four new pixel fits, drawings set on whole pixels, with a 2 px line: Explain, Track, Connect and Act. Each comes in two editions, Black, and Red and Black. From 2x the row draws each master with its line at 5.33 units. The 24 px symbols take a line of 4.3 units from 2x, Market Power keeps its own line, and two 24 px fits and the Search ring are redrawn.",
             "It stands in chapter 09’s plates, chapter 01’s pillars figure, Rule 10.4 and the sprite. The first sitting added Rule 10.9’s seventh group, Explain beside Education, and its sentence on lists.",
             "The sprite check passed 210 symbols with 45 switches, four of them at 48 px. The pixel fit check passed the four fits at 1x and 2x. The studio’s likeness test scores how alike two drawings are, where 1 means the same drawing, and it flags a pair from 0.9091, the level that 99 of every 100 pairs in the set fall under. It put each fit closest to its own master. It flagged one pair, Explain’s fit beside Education at 0.931. Rule 10.9 already names that pair, and the fit is the drawing you approved, so nothing changed.",
         ],
         'views': [
             {'label': "Rule 09.1’s plate at a 1440 px window on a 1x screen", 'pair': 'B35-Plate-S-09-1-1x'},
             {'label': "The same plate on a 2x screen", 'pair': 'B35-Plate-S-09-1-2x'},
             {'label': "Chapter 01’s pillars figure at a 1440 px window", 'pair': 'B35-Plate-S-01-Pillars'},
             {'label': "Rule 10.9’s plate, the part that gained the seventh group", 'look': _ED4, 'pair': 'B35-Plate-S-10-9'},
         ]},
        {'id': 'b30', 'tag': "B30 · DR-500", 'title': "A wordmark 16 to 19 px tall keeps its pixel master on screens under 2x", 'short': "The 16 px wordmark by screen (B30)",
         'text': [
             "A wordmark 16 to 19 px tall keeps the 16 px master on every screen under 2x, and its display master takes over from 2x. That is option a on the identity board. From 20 px tall the display master serves every screen over 1x. Rules 03.4, 04.1 and 03.6 each gained one clause.",
             "It stands in the site’s bar on a 360 px phone and in the guide’s own masthead. The weakest case inside the option, a faint seam at 20 px tall on a 1.25x screen, was shown on the identity board.",
             "Engineer S read the three marks that carry more than one drawing in 13 cases, from 360 to 1440 px at 1x to 3x and under print. Each case shows the right drawing alone.",
             "The first sitting made the other parts of B30: the rule rows for dense screens and print, Rule 08.2’s “Never a control” row, and Rule 04.7’s raised B, with B raised 2 percent on the avatar tile.",
         ],
         'views': [
             {'label': "The site’s bar on a 360 px phone at 1x", 'pair': 'B30-Site-Bar-360-1x'},
             {'label': "The same bar at 1.5x, where the 16 px master still serves", 'pair': 'B30-Site-Bar-360-1-5x'},
             {'label': "The same bar at 2x, where the display master takes over", 'pair': 'B30-Site-Bar-360-2x'},
             {'label': "The avatar tile, 1080 by 1080 px, with B raised 2 percent", 'look': _ED4 + " The built tile also holds the straight edge of C4.", 'pair': 'B30-Avatar-Tile'},
         ]},
        {'id': 't1', 'tag': "T1 · DR-501", 'title': "The mock report page in Rule 12.2 is headed “Who wrote the contract?”", 'short': "Rule 12.2’s heading (T1)",
         'text': [
             "Rule 12.2’s two plates draw a mock report page. Its heading read “The decision behind the service.”, which was the title of Research brief 01 until you renamed the brief. It now reads “Who wrote the contract?”, and the correct plate’s alt changed with it.",
         ],
         'views': [
             {'label': "Rule 12.2’s correct plate at a 1440 px window", 'pair': 'T1-Plate-Watermark-Correct'},
             {'label': "Rule 12.2’s failure plate at a 1440 px window", 'pair': 'T1-Plate-Watermark-Failure'},
         ]},
        {'id': 't5', 'tag': "T5 · DR-502", 'title': "Two rule rows say which screen their masters are for", 'short': "Two master rows (T5)",
         'text': ["Both rows gave their masters by size and were silent on the screen. Each now says which screen it speaks for. No drawing changed."],
         'words': {'caption': "The two rows", 'head': ["Row", "Today", "As built"], 'rows': [
             ["Rule 04.3, Master", "16 px master for capitals 16 to 23 px tall, 24 px master from 24 to 47 px, display master from 48 px",
              "On a 1x screen, the 16 px master for capitals 16 to 23 px tall, the 24 px master from 24 to 47 px and the display master from 48 px; on every other screen and in print, the master Rule 04.1 sets"],
             ["Rule 04.6, Size, where the row ends", "In body text that puts B under its 16 px minimum, the end mark’s exception (Rule 03.4)",
              "In body text that puts B under its 16 px minimum, the end mark’s exception (Rule 03.4). The end mark keeps these drawings on every screen, apart from Rule 04.1’s choice of master by screen"],
         ]}},
        {'id': 't9', 'tag': "T9 · DR-503", 'title': "The poster’s photograph form takes a 4:1 frame", 'short': "The poster’s photograph frame (T9)",
         'text': [
             "On Rule 25.7’s correct plate the poster’s photograph form holds a frame of 1,536 by 384 pt, 4:1, where the approved plate drew 8:3. The design director’s second look found a corner tick of the first frame starting 2 pt under the deck. The main session, the studio’s lead in this pass, moved the frame in the first sitting, and you approved it by name on December 16.",
             _ED4 + " The pair also shows the poster’s new headline ([B13](#c-b13)).",
         ],
         'views': [{'label': "Rule 25.7’s correct plate at a 1440 px window: the printed poster at the left and the photograph form at the right", 'pair': 'T9-Plate-S-25-7'}]},
        {'id': 'rb', 'tag': "A studio ruling · R-B", 'title': "A plate keeps one drawing, and the live marks carry two", 'short': "One drawing or two (R-B)",
         'text': [
             "Two findings asked that a mark draw its pixel master on a 1x screen and its smooth drawing everywhere else (FE2-01, FE2-02). The studio ruled that the switch belongs in the live marks, which carry two drawings with one shown: the guide’s masthead and its colophon sign mark, the masthead code a builder copies, and the kit’s page mastheads and footers.",
             "A plate that shows a named master, or a lockup at a stated size, keeps one drawing, chosen as a 1x screen draws it, as plates do today. A second drawing in every plate that draws a small mark would add hundreds of kilobytes that no answer of yours covers.",
             "One switch serves every mark. A pixel master draws only where one CSS pixel is one device pixel, and the smooth drawing is the default everywhere else, print included. The main session tested a printed page in Chromium 159, and the smooth drawing prints. Safari and Firefox were not tested.",
             "The site’s bar at three densities is on [the card for B30](#c-b30).",
         ]},
        {'id': 'l1', 'tag': "A studio ruling · L1 and D5-759", 'title': "The email masthead and the site’s dense bar place the lockup 0.57 px to the right", 'short': "The 0.57 px placement (L1)",
         'text': [
             "The design director’s look at stage 2 found one fault that had to be fixed. At 1x, as Chromium draws the email at one device pixel to each CSS pixel, the email masthead’s lockmark drew each upright link as two half-strength columns, beside level links that were one whole row. The cause is where the lockmark sits inside L3’s print master: with the lockup 48 px tall its field starts 228.43 px from the left.",
             "The main session moved the lockup 0.57 px to the right where the email places it. Each upright link now fills whole columns, as the level links do. The site’s and the atlas’s dense bar and Rule 03.6’s email view take the same placement. Five exports changed, each inside the masthead’s box. The site’s bar was measured at 2x and 3x, and its links fill whole columns.",
             "No master changed. The design director had proposed a move of the lockmark by 2.6 units inside the master itself. That would change a landed drawing, so it would come to you first, original beside proposal at actual sizes. The placement reaches the same aim, so the studio left the master alone. The creative director’s later look asked that you see the move, and it is now [ask 1](#c-q1) at the head of this board.",
         ],
         'views': [
             {'label': "The 600 px email’s masthead as Chromium draws it at one device pixel to each CSS pixel", 'pair': 'L1-Email-Masthead'},
             {'label': "The lockmark in that masthead", 'pair': 'L1-Email-Masthead-Lockmark'},
             {'label': "The lockmark in the site’s bar at a 1440 px window on a 2x screen", 'look': "Today’s bar draws the pixel master at twice its size. The built bar draws L3’s print master, moved 0.57 px to the right.", 'pair': 'L1-Site-Bar-Lockmark-2x'},
         ]},
    ],
}

SITTING = {
    'id': 'sitting',
    'title': "The first sitting’s decisions",
    'toc_label': "The first sitting’s cards",
    'lede': [
        "The first sitting ran on December 15 and 16. It carried out your answers on the Apply 2 board (DR-486, DR-487, DR-489 and DR-490), under the plan you approved (DR-491), and the fresh-eyes decisions that live in print. One more answer on that board, the loop page’s read-aloud line (DR-488), is approved and waits for chat 17. Today in this part is commit ed4f1708, the one that sitting opened on.",
        "Built is the files after the landing, so a built picture here also holds the new lockmark and wordmark wherever its page draws them. Every person, place, bill and date in these print pieces is invented, and each piece labels them Illustrative. The one exception is the explainer’s chart, which counts real states and prints its source.",
    ],
    'cards': [
        {'id': 'dr486', 'tag': "DR-486", 'title': "Rule 12.7’s Place row agrees with Rule 21.1", 'short': "Rule 12.7’s Place row",
         'text': ["You ruled on the Apply 2 board that the atlas locator shows at every width. Rule 12.7’s twin row said the opposite, and it now agrees with Rule 21.1. A comparison of the page’s text before and after ties the row to your answer."],
         'words': {'caption': "The row", 'head': ["Row", "Today", "As built"], 'rows': [
             ["Rule 12.7, Place", "Top right of the view’s header; hidden on phones in the atlas, where the breadcrumb carries it",
              "Top right of the view’s header; in the atlas, at the breadcrumb row’s right end, and under it on a phone (Rule 21.1)"]]}},
        {'id': 'dr487', 'tag': "DR-487 · B07", 'title': "The voice says the docket number, and the cut runs 69 seconds", 'short': "The docket number, spoken",
         'text': [
             "The end frame prints “Go to Regulations.gov, docket USBC-2026-0760.”, and the voice now says every word of it. The script runs 183 spoken words in 69 seconds, which is 159.1 words a minute, under the rule’s 160. No approved sentence left the script. Your answer of December 10 named 65 seconds, and this adds four (DR-466).",
             "It stands in the script, the four caption files, the transcript, both end frames and Rule 23.12’s rows. Two new pace checks guard the length.",
             "The studio found one more fault and has not fixed it. The name plate at 0:03 shows the host’s name and role, and nobody says them. Because of it the accessibility lead scores the video’s accessibility at 4 of 5 on the rubric. The creative director’s rescore keeps it at 4, and the matter is [ask 5](#c-q5) above.",
         ],
         'views': [
             {'label': "The caption on the landscape end frame’s band, 1920 by 1080 px", 'pair': 'DR487-End-Frame'},
             {'label': "The same on the upright end frame, 1080 by 1920 px", 'pair': 'DR487-End-Frame-Upright'},
         ]},
        {'id': 'dr489', 'tag': "DR-489", 'title': "Page 19 of the brief gains “How to correct it” as a labeled slot", 'short': "Page 19’s slot",
         'text': ["Page 19 of Research brief 01 gains two blocks. “How to correct it” is a labeled slot that makes no commitment, as the About page’s slots are, and your own sentence goes in at relaunch. “What comes next” is labeled Illustrative and prints. The citation over them carries the brief’s new title."],
         'views': [{'label': "Page 19, from the citation down", 'pair': 'DR489-Page-19'}]},
        {'id': 'dr490', 'tag': "DR-490", 'title': "Three small changes to approved work, each tested alone", 'short': "Three small changes",
         'text': ["You approved three changes by name that no earlier answer covered. The studio tested each one alone, before the masters landed."],
         'words': {'caption': "The three changes", 'head': ["What", "Today", "As built"], 'rows': [
             ["The footer’s five heads, on every web and atlas page", "A screen reader hears each head in capitals",
              "The heads are typed so a screen reader hears them as words. Each page’s code changed in the heads alone, and every picture of those pages came out the same byte for byte, so no pixel moved"],
             ["Rule 18.21, Thumbnails, where the row ends", "… and Enter or Space turns to that page, with focus kept on the button",
              "… and Enter or Space turns to that page, with focus kept on the button; each button shows its page’s number under its thumbnail, and the button of a page in view carries a 3 px bar along its lower edge"],
             ["One rule in the guide’s own stylesheet, the reset that sets how boxes are sized inside each live code example", "The rule missed the small parts that CSS draws before and after an element. In four examples the page and the code a builder copies disagreed on that setting, though nothing yet drew differently", "The rule reaches those parts, so the page and the copied code agree. The test that compares each live example with its copied code passed on all 29 code sets at four widths, and the 58 pictures of the code plates came out the same byte for byte"],
         ]}},
        {'id': 'dr491', 'tag': "DR-491", 'title': "The plan, with two stops", 'short': "The plan",
         'text': [
             "You approved the first sitting’s plan as posted: facts, rulings and specs first, then the print build, with the identity candidates built beside it in a staging folder and no master touched. Stop 1 was the identity board, which you answered on December 16. Stop 2, the close, moved to this sitting (DR-504).",
             "Nothing under the assets folder changed until your answer was logged.",
         ]},
        {'id': 'b11', 'tag': "B11", 'title': "A first label says what was invented", 'short': "The first labels (B11)",
         'text': [
             "The first Illustrative label on the brief’s cover, the explainer and the poster now says in plain words what was invented. The cover reads “Illustrative: we invented everything in this brief, from the town to its figures, to show how a brief works.” The explainer takes a short form at block 03’s own label, “Illustrative: we invented this bill and its hearing.”",
         ],
         'views': [
             {'label': "The brief’s cover, the line over the title", 'pair': 'B11-Cover-Label'},
             {'label': "The explainer’s block 03", 'look': "The built block also keeps “testimony” whole, one of the package A findings.", 'pair': 'B11-Explainer-Label'},
             {'label': "The poster’s kicker", 'pair': 'B11-Poster-Label'},
         ]},
        {'id': 'b13', 'tag': "B13", 'title': "The poster’s headline is “You get 90 seconds.”", 'short': "The poster (B13)",
         'text': [
             "The poster’s headline reads “You get 90 seconds.” at 272 pt on two lines, the pick you made on December 10. The deck gains the question line as its last sentence. The date, time, place and room sit higher, and an access line under them says the room is step-free and how to ask for an interpreter or captions. “Bring a question” no longer has its own block, and the 7 p.m. agenda text is shorter.",
             "The workshop is invented. Its date, its place, its access line and its web address each carry an Illustrative label on the poster.",
         ],
         'views': [
             {'label': "The whole poster, 24 by 36 in", 'pair': 'B13-Poster'},
             {'label': "The headline and the deck", 'pair': 'B13-Poster-Headline'},
             {'label': "The room and the access line", 'pair': 'B13-Poster-Access-Line'},
         ]},
        {'id': 'b24', 'tag': "B24", 'title': "The brief’s charts carry their own titles and lists", 'short': "The brief’s chart pages (B24)",
         'text': [
             "Page 10 prints the route chart’s own title and reading guide over the drawing. Page 13 takes its six events off the drawing and sets them as a numbered list in time order under the axis. On page 12 the two lists hang under a head rule with no box, and on page 16 the date lines are tightened. Page 11 gains its guide, and page 19 its two blocks, which are on [the card for DR-489](#c-dr489).",
             "The data visualization lead signed pages 10 and 13 as built.",
         ],
         'views': [
             {'label': "Page 10 of Research brief 01: the route chart under its own title and reading guide", 'pair': 'B24-Page-10'},
             {'label': "Page 13 of the brief: the timeline, with its six events as a numbered list under the axis", 'pair': 'B24-Page-13'},
             {'label': "Page 12 of the brief: the two lists under their head rule", 'pair': 'B24-Page-12-Lists'},
             {'label': "Page 16 of the brief: the date lines", 'pair': 'B24-Page-16-Dates'},
         ]},
        {'id': 'b25', 'tag': "B25", 'title': "The brief is titled “Who sets the hours?”", 'short': "The brief’s title (B25)",
         'text': [
             "Research brief 01 is titled “Who sets the hours?”, your pick. The title stands on the cover, in the PDF’s title, in the citation and in the running feet. The cover’s paragraph names the service counter once. Page 5 sets the resident’s question across twelve columns in four lines, in the quotation’s place.",
             "This decision, B24 and the package A findings together changed the brief on pages 1, 3 to 7, 9 to 17 and 19.",
         ],
         'views': [
             {'label': "The cover of Research brief 01, with its new title and paragraph", 'look': "It also shows the first label (B11) and ampersand B’s new place (B29).", 'pair': 'B25-Cover'},
             {'label': "Page 5 of the brief: the resident’s question across twelve columns", 'pair': 'B25-Page-05'},
         ]},
        {'id': 'b27', 'tag': "B27", 'title': "Three press rows, in the press files alone", 'short': "The press rows (B27)",
         'text': [
             "The press PDFs follow three new rows. On the brief’s dark pages, 4, 8, 14 and 20, the ground stops 4.5 pt short of the spine. Stone hairlines print from black alone at 0.5 pt, and Charcoal rules up to 2 pt print from black alone. The dark pages’ foot line sets in a heavier weight, which is the one part of this decision that a proof or a reading page shows.",
             "The three figures are the studio’s own. Each row says the printer’s own specification governs, and all three wait on a printer.",
         ],
         'views': [{'label': "The foot line on page 4 of the brief", 'pair': 'B27-Page-04-Foot-Line'}]},
        {'id': 'b28', 'tag': "B28", 'title': "The explainer’s back, two new slides and the letter’s second sheet", 'short': "The explainer, slides and letter (B28)",
         'text': [
             "The explainer’s back sets its notes in two columns, and on its front the tracker’s stops sit on the blocks’ left edges. The slide deck gains a section slide and an ask slide, so it runs five slides. The letter gains an inside address, with everything under it 66 pt lower, and a second sheet as a new export.",
             "Two slide pictures were renamed so the files follow the deck’s order. The content slide is now slide 3 and the data slide is slide 4. Under its new name the data slide’s picture is the same file, byte for byte.",
             "The studio trimmed the explainer’s deck and the back’s record note to fit. Each is a nearest form, the closest the studio could come to what was asked.",
         ],
         'views': [
             {'label': "The explainer’s back, with its notes in two columns", 'pair': 'B28-Explainer-Back'},
             {'label': "The section slide, new, 1920 by 1080 px", 'figs': [{'stem': 'B28-Slide-Section', 'side': 'Built', 'kind': "New"}]},
             {'label': "The ask slide, new, 1920 by 1080 px", 'figs': [{'stem': 'B28-Slide-Ask', 'side': 'Built', 'kind': "New"}]},
             {'label': "The letter’s first sheet, with its inside address", 'pair': 'B28-Letter'},
             {'label': "The letter’s second sheet, new", 'figs': [{'stem': 'B28-Letter-Second-Sheet', 'side': 'Built', 'kind': "New"}]},
         ]},
        {'id': 'b29', 'tag': "B29", 'title': "Ampersand B moves left on the cover, with its beak inside the trim", 'short': "The cover’s ampersand (B29)",
         'text': [
             "On the brief’s cover ampersand B keeps today’s scale and moves left, so its beak stands inside the trim, and the contents list sits above it. Rule 04.8 says so, with its title and its row “The beak”, and Rules 12.2 and 12.4 repeat it. The studio placed the guide’s plates again with the beak inside.",
             "On a phone the true-size plates of Rules 04.8 and 12.2 open left of the beak, and a reader scrolls the frame sideways to reach it. That is listed in [the record](#left).",
         ],
         'views': [
             {'label': "The lower half of the brief’s cover", 'pair': 'B29-Cover-B'},
             {'label': "Rule 04.8’s plate at a 1440 px window", 'pair': 'B29-Plate-S-04-8'},
         ]},
        {'id': 's106', 'tag': "B19 · chart S106", 'title': "The explainer’s chart guide gives both counts", 'short': "Chart S106’s guide",
         'text': ["The reading guide of chart S106, on the explainer’s back, said that open primaries “are the largest group”. It now gives both counts: open primaries hold 15 states, and closed and partially closed primaries hold 18 between them. The data visualization lead signed the guide against the research lead’s reading of the chart’s source.",
                  "The counts are real. The chart’s measure line reads: “{s106_measure}” Its source line reads: “{s106_source}”"],
         'views': [{'label': "The guide’s last lines on the explainer’s back", 'pair': 'S106-Guide-Line'}]},
        {'id': 'pa', 'tag': "Package A · DR-465", 'title': "Eleven smaller findings inside the print pieces", 'short': "Eleven package A findings",
         'text': ["You approved package A with the plan on December 10. Eleven of its findings sit inside the report and the print pieces, so they waited for this pass. Some were made in a nearest form, and the table says which. Maria T. is an invented resident, and the brief labels her Illustrative."],
         'words': {'caption': "The eleven findings", 'head': ["What changed", "Where", "Finding"], 'rows': [
             ["Page 3’s headline, intro and first finding are rewritten so a reader can say the finding aloud. Nearest form: one intro serves three findings", "Brief, page 3", "FE12-06"],
             ["The intro counts the service’s budget as 100 units, each one percent of it. Nearest form: the words “such as a library” are left out", "Brief, page 3", "FE3-14"],
             ["Page 6’s intro says the units plainly. Nearest form: two lines, “Maria T.’s household brings in 100 units a month, and 20 are left.”", "Brief, page 6", "FE4-16"],
             ["Page 12’s intro leads with the hearing that was never held", "Brief, page 12", "FE4-07"],
             ["Page 9’s promise matches the pages after it, and its rail drops the second numerals", "Brief, page 9", "FE8-13"],
             ["The apostrophe is kerned in display styles", "Brief, pages 9 and 11, and slide 3", "FE8-14"],
             ["Page 15’s rail defines a fiscal year, in the design director’s form: “The 12 months a budget covers. Here, January to December 2026.”", "Brief, page 15", "FE3-23"],
             ["The explainer’s deck says what a primary is, and its ask says where to send testimony. Nearest form: the deck on two lines, and the ask as one step with the committee’s address above it", "Explainer, front", "FE3-12"],
             ["The explainer’s step card is headed “What you can do”", "Explainer, front", "FE1-15"],
             ["The explainer’s blocks keep “testimony” whole", "Explainer, front", "FE12-18"],
             ["The source line on slide 3 sets its full stop inside the quotation mark. The atlas title it quotes is not in the atlas’s model file, which is open for chat 17", "Slides", "FE8-20"],
         ]},
         'views': [
             {'label': "Page 3 of the brief, the headline and the intro", 'pair': 'PA-Page-03'},
             {'label': "Page 9’s headline", 'look': "The gap under the apostrophe in “chart’s” closes.", 'pair': 'PA-Page-09-Apostrophe'},
             {'label': "Page 12’s intro", 'pair': 'PA-Page-12-Intro'},
             {'label': "Page 15’s rail", 'pair': 'PA-Page-15-Rail'},
             {'label': "The explainer’s front: its deck, its tracker and its step card", 'pair': 'PA-Explainer-Front'},
             {'label': "The content slide, slide 2 today and slide 3 as built, with its source line at the foot", 'pair': 'PA-Slide-Source-Line'},
         ]},
    ],
}

_N16 = [
    ('N1', "Rule 03.2, the builders lines for L3"), ('N2', "Rule 03.2, the row for L3"), ('N3', "Rule 20.10, Foot"), ('N4', "Rule 20.1, Bar, from 64em"),
    ('N5', "Rule 20.1, Under 48em"), ('N6', "Rule 20.3, Lockmark row"), ('N7', "Rule 22.2, Wordmark"), ('N8', "Rule 22.2, Wordmark size, its last clause"),
    ('N9', "Chapter 22, the overlay word on the Substack wordmark’s plate"), ('N10', "Rule 14.14.1, the builders line, its last clause"),
    ('N11', "Rule 01.18, the second sentence"), ('N12', "Rule 01.18, Ampersand"), ('N13', "Rule 05.3, A hinge headline"),
    ('N14', "The minimum sizes table, L1 Wordmark, Screen minimum"), ('N15', "The minimum sizes table, L3 horizontal with lockmark, Screen minimum, its second sentence"),
    ('N16', "The minimum sizes table, Ampersand B, freestanding, Screen minimum"),
]

DEC29 = {
    'id': 'dec29',
    'title': "December 29’s answers",
    'toc_label': "December 29’s cards",
    'lede': [
        "You replied four times on December 29. You approved this sitting’s plan first (DR-505 to DR-507), then sixteen rule rows, the welcome image and the home page’s icons (DR-508 to DR-510). After that you said again that no size limit holds back quality (DR-511), and your last reply approved Rule 10.1’s sample (DR-512).",
        "Today in this part is commit 839c165a, the one this sitting opened on.",
    ],
    'cards': [
        {'id': 'dr505', 'tag': "DR-505", 'title': "Rule 06.4 points a builder to print’s word space", 'short': "Rule 06.4’s new row",
         'text': [
             "Rule 06.4 gains one row: “Word space in print: +0.025 em in every display line at 32 pt and above (Rule 24.2)”. It stands beside the rule’s “After r” row and its builders note. Rule 24.2’s Headlines and Display rows carry the value.",
             "The row is part of stage 3. It stands in the table of rows on [the card for B26](#c-b26), today’s words beside the built words.",
         ]},
        {'id': 'dr506', 'tag': "DR-506", 'title': "Landing edits: none", 'short': "Landing edits",
         'text': [
             "You ruled that a landing edit which moves no pixel is no change to a candidate: the date in the file’s name, the title without its proposal sentence, or an attribute the sprite needs. Anything that moves a pixel stops and comes to you first.",
             "The 58 masters equal their candidates outside their title text. The notes of Engineers M, S and K and of the editor list no landing edit after that, and the sprite needed no attribute on a landed file. Three replaced icon files moved to an archive folder with no byte changed.",
             "One proposal would have moved pixels in a landed master, so the studio did not make it. It is on [the card for the email’s masthead](#c-l1).",
         ]},
        {'id': 'dr508', 'tag': "DR-508", 'title': "Sixteen rule rows state what is now drawn", 'short': "Sixteen rule rows",
         'text': [
             "After the landing, sixteen rows in approved chapters were out of date. Each stated a master that had changed, or gave a mark by one screen without saying which, or gave the hinge headline’s ampersand one ink where C6 now gives it two. The editor wrote each row’s new words, and you approved all sixteen from its list. No drawing changes with them.",
             "The table gives today’s words beside the built words, word for word from the editor’s list. The editor then read each row on the built page, and all sixteen landed as written. Any row goes back if you ask.",
         ],
         'dr508': {'caption': "The sixteen rows", 'head': ["Where", "Today", "As built"], 'where': _N16},
         'after': ["Two more rows of the same kind, in chapter 09’s introduction and Rule 09.1, were typed under DR-499, which names those rules."]},
        {'id': 'dr509', 'tag': "DR-509", 'title': "The Substack welcome image draws the display master", 'short': "The welcome image",
         'text': [
             "The welcome image is a picture made at twice the size Substack shows it. It drew the wordmark from the 24 px master at 3.2 times its size, where the pixel master’s whole-pixel stems turned to steps. It now draws the display master, centered: 336 px of ground at each side and 278 px above and below, measured on the 1,360 by 630 px file. Rule 22.3’s row follows.",
             "The change sits in a commit of its own, 3cd79d30. The export proof found the image’s two pictures changed only inside the old mark’s box.",
         ],
         'views': [
             {'label': "The welcome image, 1,360 by 630 px", 'pair': 'DR509-Welcome-Image'},
             {'label': "Its wordmark", 'pair': 'DR509-Welcome-Wordmark'},
             {'label': "The wordmark on the welcome page, 1440 by 900 px", 'pair': 'DR509-Welcome-Page'},
         ]},
        {'id': 'dr510', 'tag': "DR-510", 'title': "The home page’s pillar icons take the 48 px drawing", 'short': "The home page’s icons",
         'text': [
             "The website’s home page draws its four pillar icons at 48 px. It drew each master alone with its thin line, about 1.26 px, which Rule 09.3’s new row no longer allows at that size outside a tile. On a screen under 2x it now draws the 48 px pixel fit, and from 2x the master with its line at 5.33 units.",
             "The design director looked at both: each stands at the weight of the 28 px bold word beside it. The guide’s chapter 20 plates follow through the home page’s plate. The change sits in a commit of its own, 3412aae5.",
         ],
         'views': [
             {'label': "The pillar row at a 1440 px window on a 1x screen", 'pair': 'DR510-Home-Pillars-1x'},
             {'label': "Explain on a 1x screen", 'pair': 'DR510-Home-Icon-1x'},
             {'label': "The row’s first two cells on a 2x screen", 'pair': 'DR510-Home-Pillars-2x'},
             {'label': "Explain on a 2x screen", 'pair': 'DR510-Home-Icon-2x'},
         ]},
        {'id': 'dr512', 'tag': "DR-512", 'title': "Rule 10.1’s pillar sample takes the 48 px drawing", 'short': "Rule 10.1’s sample",
         'text': [
             "Rule 10.1’s plate is a table of the six icon families. Its Pillar icon sample, Track at 48 px, drew the master alone with its thin line. It now takes the switch every other 48 px pillar icon takes: the pixel fit under 2x, and the master with its line at 5.33 units from 2x. The topic and atlas symbols beside it keep their masters at 48 px by their own rules, so the pillar sample looks heavier than they do.",
             "This was the design director’s second ask after its look. The first, a move inside L3’s print master, was not made and is on [the card for the email’s masthead](#c-l1).",
         ],
         'views': [
             {'label': "The Pillar icon row of Rule 10.1’s plate, at a 1440 px window on a 1x screen", 'pair': 'DR512-Row-1x'},
             {'label': "Track on a 1x screen", 'pair': 'DR512-Icon-1x'},
             {'label': "The same row on a 2x screen", 'pair': 'DR512-Row-2x'},
             {'label': "Track on a 2x screen", 'pair': 'DR512-Icon-2x'},
         ]},
    ],
}

# ---- stage 3. B26 is built: the card's pictures are the design director's pairs (S/a3b/DD/pairs3/, its INDEX.md),
# each two lossless crops of one export at the export's own pixels: stage 2's base (commit a5d18f07) and built.
# An enlargement there is one sheet, stage 2 over built; "halves" cuts it in two. Run the builder with --cut to copy them.
STAGE3_OPEN = True


def _p3(name, box=None, scale=1, **kw):
    """A pair of the design director's stage 3 files: <name>-stage2.png and <name>-built.png."""
    return dict(cut={'Today': name + '-stage2.png', 'Built': name + '-built.png'}, box=box, scale=scale, sides={'Today': 'pairs3', 'Built': 'pairs3'}, **kw)


def _p3x(name, n, box=None):
    """An enlargement of the design director's, n times with hard pixels: one sheet, stage 2 over built."""
    f = '%s-enlarged-x%d-stage2-over-built.png' % (name, n)
    return dict(cut=f, box=box, halves=True, shown_scale=n, sides={'Today': 'pairs3', 'Built': 'pairs3'})


PICS_STAGE3 = {
    # Spec 17's pages to watch. A proof's crop is trimmed at the right where it would pass the column.
    'B26-Page-12-Headline': _p3('watch-brief-p12-headline', [0, 0, 1240, 330], note='note_proof'),
    'B26-Page-12-Line-End': _p3x('watch-brief-p12-headline', 5),
    'B26-Page-03-Headline': _p3('watch-brief-p03-headline', [0, 0, 1240, 330], note='note_proof'),
    'B26-Page-06-Headline': _p3('watch-brief-p06-headline', [0, 0, 1240, 330], note='note_proof'),
    'B26-Page-09-Headline': _p3('watch-brief-p09-headline', [0, 0, 1240, 330], note='note_proof'),
    'B26-Page-09-Words': _p3x('watch-brief-p09-headline', 3),
    'B26-Cover-Title': _p3('watch-brief-p01-cover-title', note='note_proof'),
    'B26-Page-04-Question': _p3('watch-brief-p04-question', [0, 0, 1240, 420], note='note_proof'),
    'B26-Page-08-Question': _p3('watch-brief-p08-question', [0, 0, 1240, 420], note='note_proof'),
    'B26-Page-14-Question': _p3('watch-brief-p14-question', [0, 0, 1240, 440], note='note_proof'),
    'B26-Poster-Two-Lines': _p3('watch-poster-two-lines', None, 0.5),
    'B26-Explainer-Headline': _p3('watch-explainer-headline', [0, 0, 1240, 200], note='note_proof'),
    'B26-Tent-Message': _p3('watch-tent-message', None, 0.7),
    'B26-Slide-Content-Title': _p3('watch-slide-content-title', [0, 0, 1400, 300]),
    'B26-Slide-Section-Title': _p3('watch-slide-2-section-title'),
    # the pair after r where a reader meets it
    'B26-Tagline-X-Header': _p3('pair-tagline-x-header'),
    'B26-Tagline-Country': _p3x('pair-tagline-x-header', 4, [0, 0, 1400, 360]),
    'B26-Video-Title-Frame': _p3('pair-video-title-frame', [0, 0, 1400, 300]),
    'B26-Site-Article-Heading': _p3('pair-site-article-heading-1440'),
    'B26-Site-Article-Words': _p3x('pair-site-article-heading-1440', 3),
    # the wrapped capitals
    'B26-From-Bill-To-Law': _p3('pair-fr-carousel-slide-1'),
    'B26-From': _p3x('pair-fr-carousel-slide-1', 4),
    'B26-Write-Your-Name': _p3('pair-wr-tent-write'),
    'B26-Write': _p3x('pair-wr-tent-write', 3),
    # balanced blocks, and dates
    'B26-Video-End-Frame': _p3('balance-video-end-frame'),
    'B26-Carousel-Slide-6': _p3('balance-carousel-slide-6'),
    'B26-Ask-Slide-Dates': _p3('ask-slide-step-and-dates', None, 0.75),
    'B26-Page-16-Dates': _p3('dates-brief-p16', [0, 0, 1240, 1000], 0.5),
    # a guide plate, Engineer G's photographs at one depth: the tree built without the spans, then with them
    'B26-Plate-S-04-8': dict(cut={'No-Spans': 'guide-s-04-8-correct-1440-no-spans-EG.png', 'Built': 'guide-s-04-8-correct-1440-built-EG.png'}, box=[0, 0, 867, 560], scale=1,
                             sides={'No-Spans': 'pairs3', 'Built': 'pairs3'}),
}

_STAGE3_READY = [
    {'label': "The brief’s page 12, whose second line is the tightest print line in the kit", 'pair': 'B26-Page-12-Headline'},
    {'label': "The end of that line, “check.”", 'pair': 'B26-Page-12-Line-End'},
    {'label': "The brief’s page 3, the headline’s three lines", 'pair': 'B26-Page-03-Headline'},
    {'label': "The brief’s page 6, the headline’s two lines", 'pair': 'B26-Page-06-Headline'},
    {'label': "The brief’s page 9, where the second line takes the word space, a pair after r and the apostrophe’s kerning", 'pair': 'B26-Page-09-Headline'},
    {'label': "The words “record can” in that line", 'pair': 'B26-Page-09-Words'},
    {'label': "The title on the brief’s cover", 'pair': 'B26-Cover-Title'},
    {'label': "The question on page 4 of the brief", 'pair': 'B26-Page-04-Question'},
    {'label': "The question on page 8 of the brief", 'pair': 'B26-Page-08-Question'},
    {'label': "The question on page 14 of the brief", 'pair': 'B26-Page-14-Question'},
    {'label': "The poster’s headline and deck", 'pair': 'B26-Poster-Two-Lines'},
    {'label': "The explainer’s headline", 'pair': 'B26-Explainer-Headline'},
    {'label': "The table tent’s two faces, “Write your name” and “Sign in here”", 'pair': 'B26-Tent-Message'},
    {'label': "The title of the content slide", 'pair': 'B26-Slide-Content-Title'},
    {'label': "The title of the section slide", 'pair': 'B26-Slide-Section-Title'},
    {'label': "The tagline at title size on the X header", 'pair': 'B26-Tagline-X-Header'},
    {'label': "The word “country” in the tagline", 'pair': 'B26-Tagline-Country'},
    {'label': "The video’s title frame, with “groups” and “reported”", 'pair': 'B26-Video-Title-Frame'},
    {'label': "The article heading on the site at a 1440 px window", 'pair': 'B26-Site-Article-Heading'},
    {'label': "The end of that heading, “district does”", 'pair': 'B26-Site-Article-Words'},
    {'label': "A capital wrapped before r: “From bill to law”, on the first slide of the carousel", 'pair': 'B26-From-Bill-To-Law'},
    {'label': "The word “From”", 'pair': 'B26-From'},
    {'label': "The other wrapped capital: “Write your name”, on the table tent", 'pair': 'B26-Write-Your-Name'},
    {'label': "The word “Write”", 'pair': 'B26-Write'},
    {'label': "A balanced block: the video’s end frame, whose four lines break where they broke before", 'pair': 'B26-Video-End-Frame'},
    {'label': "A second balanced block, on the carousel’s sixth slide", 'pair': 'B26-Carousel-Slide-6'},
    {'label': "The ask slide: the date lines took nothing, and the step under them took the word space", 'pair': 'B26-Ask-Slide-Dates'},
    {'label': "Page 16 of the brief: the headline moved and the date block did not", 'pair': 'B26-Page-16-Dates'},
    {'label': "Rule 04.8’s plate on the guide’s page at a 1440 px window, where the headline keeps its break", 'look': "Engineer G photographed both at one depth: the same tree built without the spans, then with them.", 'pair': 'B26-Plate-S-04-8'},
]
# A view is {'label': ..., 'pair': <a name in PICS>} or {'label': ..., 'figs': [...]}.
STAGE3_VIEWS = list(_STAGE3_READY) if STAGE3_OPEN else []
# A card is {'id', 'tag', 'title', 'text': [...], 'views': [...]}, drawn after the two cards below.
STAGE3_CARDS = []
if STAGE3_OPEN:
    PICS.update(PICS_STAGE3)

_STAGE3_WAITS = [
    "This part fills when stage 3 closes.",
]

_B26_ROWS = {'caption': "The rows and sentences of Rules 06.4 and 24.2 that changed", 'head': ["Row", "Today", "As built"], 'rows': [
    ["Rule 06.4, After r", "No such row", "0 in the title, section and figure styles, so the arm of the r clears the next letter"],
    ["Rule 06.4, Word space in print", "No such row", "+0.025 em in every display line at 32 pt and above (Rule 24.2)"],
    ["Rule 06.4, the builders note, where it ends", "… Leave body text at the font’s own spacing.",
     "… Leave body text at the font’s own spacing. In the title, section and figure styles, the build wraps each r that a letter follows in a span of its own and sets that span’s `letter-spacing` to the font’s own kerning for the pair, so the gap after the r takes no tracking. A span cuts the font’s kerning at its edges, so a capital the font kerns against r, such as T, is wrapped too when it stands right before such an r, with the style’s tracking plus the font’s kerning, and it stays as close to the r as it stands today."],
    ["Rule 06.4, the reason, the last sentence of its first paragraph", "At the title’s −3 percent, two do.", "At the title’s −3 percent two do, both after an r, so the title style sets the gap after an r at the font’s own spacing, and then none touch."],
    ["Rule 06.4, Letter pairs that touch, tagline at 110 px", "2 of 24 at −3 percent; 7 at −4.5 percent; 0 at the font’s own spacing", "0 of 24 as the title style sets it; 2 at −3 percent without the After r row; 7 at −4.5 percent; 0 at the font’s own spacing"],
    ["Rule 24.2, Headlines", "Inter Tight 800, 32/33 pt on working pages and 44/49.5 pt on feature pages", "Inter Tight 800, 32/33 pt on working pages and 44/49.5 pt on feature pages, with a word space of +0.025 em"],
    ["Rule 24.2, Display", "Inter Tight 800, 69/66 pt: an opener’s question and the back cover’s tagline", "Inter Tight 800, 69/66 pt, with a word space of +0.025 em: an opener’s question and the back cover’s tagline"],
]}

STAGE3 = {
    'id': 'stage3',
    'title': "Stage 3: the display type",
    'toc_label': "Stage 3’s cards",
    'lede': [
        "Stage 3 makes one decision, B26. In print, every display line at 32 pt and above takes a word space of +0.025 em, which widens each space by 2.5 percent of the type size. In the title, section and figure styles, in the guide and the kit, an r and the letter after it take the font’s own spacing. The change moves a headline in most exports, so it went in last and alone. Today in this part is stage 2’s base, commit a5d18f07.",
    ],
    'cards': [
        dict({'id': 'b26', 'tag': "B26 · DR-466 and DR-505", 'title': "The word space in print and the pair after r", 'short': "The display type (B26)",
              'text': [
                  "You approved the measure on December 10: a word space of +0.025 em with the letter after r repaired. Both are built. Dates set as figures took neither change, so the poster’s date keeps its own spacing. H3 and smaller styles stay out.",
                  "The headlines the design director named as pages to watch all fit. The tightest print line, on the brief’s page 12, measures 417.11 pt on a line of 418 by Engineer P’s measure, and 415.9 pt of ink by the design director’s own. The poster’s second line has 16.7 pt to spare. Every balanced block, a headline whose lines the browser keeps close to one length, breaks at the same words as before.",
                  "The font tucks some capitals, such as T, close against an r. No word that starts “Tr” stands in the title, section or figure style today, so the pictures show two other capitals the font treats the same way, in “From bill to law” and “Write your name”.",
                  "Engineer P measured 402 letter gaps in Chromium once the font had loaded. Of them 394 are within 0.02 px of the font’s own gap, five differ by 0.031 px and three are an apostrophe before r in a test word. The repair puts a span, a piece of code a reader never sees, around a letter. The accessibility lead found that a heading with a span still reads, copies and turns up in a search as whole words, and that all 25 headings and paragraphs with a span in the PDFs carry their whole words.",
                  "Two things were not tested: a real screen reader, and any browser but Chromium 159.",
                  "Rule 06.4 gained two rows and two sentences in its builders note, and Rule 24.2’s two rows carry the value. The first of the Rule 06.4 rows below is the “After r” row, and the second is the row you approved by name on December 29 (DR-505).",
                  "Two more lines of Rule 06.4 changed after the creative director’s look. The rule said that two of the tagline’s 24 letter pairs touch at the title’s tracking, and its row read 2 of 24. Both pairs start with an r, “ry” in “country” and “rs” in “answers”, and the “After r” row now gives them the font’s own spacing. Engineer G measured the tagline as the title style now sets it: 0 of 24 touch. The main session first ruled that the row stay as it was. The creative director then made the change a Must, a required fix, and that overruled the main session. The editor signed the words, and the sentence and the row now give the count as built.",
              ],
              'words': _B26_ROWS,
              'views': STAGE3_VIEWS}, **({} if STAGE3_VIEWS else {'slot': _STAGE3_WAITS})),
        {'id': 'spec17b', 'tag': "A studio ruling · Spec 17b", 'title': "The pair after r is built as the r alone", 'short': "The r alone (Spec 17b)",
         'text': [
             "The plan wrapped each r and the letter after it in one span with no tracking and a right margin. The two engineers’ prototypes and the main session’s measure found three faults in that form. First, the margin stopped balanced headlines from balancing, so a line broke at a new word in ten exports and in two plates of the guide. Second, a span that starts at r cut the font’s kerning before it. The font tucks T against r by 0.057 em, so a word that opens on “Tr”, the tracker’s own name among them, would have opened up. Third, the letter after the pair lost its kerning to whatever follows it.",
             "The form now built wraps the r alone and sets that span’s letter spacing to the font’s own kerning for the pair. Where a capital the font kerns against r, such as T, stands right before such an r, it is wrapped too, so the capital stays as close as it stands today. Rule 06.4’s builders note states the form in the editor’s words.",
             "The main session’s first kerning figures came from a stand-in font, because it measured before our font had loaded. Engineer G caught that before anything was built, and the build reads the font file’s own table, which serves the kit and the guide (`work/build/app-kit/kern-after-r.json`).",
             "The studio left one case alone. Rule titles are set in H3, which is outside the approved reach, so their touching pairs after r stay as they are. It is [ask 2](#c-q2) at the head of this board.",
         ]},
    ] + STAGE3_CARDS,
}

SECTIONS = [LANDING, SITTING, DEC29, STAGE3]


# ================================================================ the record

RECORD = {
    'title': "The record",
    'lede': "This part gives the page’s size and its exports, what the build left open, and what moves on to chat 17.",
    'groups': [
        {'id': 'bytes', 'title': "The bytes",
         'slot': "The final figures come from the main session after chapter 19’s results plate is printed. The figures here are those of the page named below.",
         'rows': [
             {'title': "The page", 'body': "{page_now} bytes {page_now_at}. That is {under_16mb} under 16,000,000 and {under_host} under the host’s limit for one published file, {host_limit}."},
             {'title': "The pass", 'body': "The apply pass stands at a net {net_pass} bytes over the base page of {base_page}. Apply 1 added 19,634 and Apply 2 added 175,627. The first sitting of Apply 3 added {added_sitting1}, stage 2 added {added_stage2}, stage 3 added {added_stage3}, and the work after stage 3’s closing run added {added_since_stage3}."},
             {'title': "What it means", 'body': "Nothing approved was cut, slimmed or held for size (DR-483, DR-511). If the page would pass the host’s limit, it is split, and you see a preview first."},
         ]},
        {'id': 'exports', 'title': "The exports",
         'rows': [
             {'title': "The first sitting, against ed4f1708", 'body': "Of {sitting1_files} files, {sitting1_same} are the same byte for byte, {sitting1_moved} changed, {sitting1_new} are new and {sitting1_gone} are gone. The two gone files are the slide pictures that were renamed."},
             {'title': "Stage 2, against 839c165a", 'body': "Of {exports_all} files, {stage2_same} are the same byte for byte and {stage2_moved} changed. None is new and none is gone."},
             {'title': "Stage 3, against stage 2’s base", 'body': "Of {exports_all} files, {stage3_same} are the same byte for byte and {stage3_moved} changed."},
             {'title': "The whole December 29 sitting, against 839c165a", 'body': "Of {exports_all} files, {pass2_same} are the same byte for byte and {pass2_moved} changed."},
             {'title': "How the proof reads a changed picture", 'body': "A script compares each changed picture with its starting copy and boxes the changed pixels. It then reads each box against the box of the mark that changed. All {stage2_pictures_in_a_mark} changed pictures hold every changed pixel inside a mark’s box."},
             {'title': "The other changed files", 'body': "The welcome image’s two pictures change inside the old mark’s box, which is DR-509. The PDFs change on the pages that draw a mark, and their text is the same. The web and atlas pages gain two lines each, the names of the second drawings."},
             {'title': "One byte in each reading PDF", 'body': "This container’s Chromium is version 159, and December 16’s was 158. Chromium writes its version into each PDF’s Producer line, so an unchanged reading PDF differs from its starting copy by one byte. A control run on the unchanged tree showed it: {control_same} of {exports_all} exports came out the same byte for byte, and the other seven were the seven reading PDFs. Each reading PDF’s proof is read against the control run’s copy."},
             {'title': "The reading PDFs’ standard", 'body': "The reading PDFs are checked against PDF/UA-1, the standard for accessible PDFs, by the checker veraPDF. Six of the seven pass. The seventh is the LinkedIn document, which is chat 17’s."},
             {'title': "After the looks", 'body': "The fix for the email masthead changed five exports, each inside the masthead’s box. The second closing run changed ten web and atlas pages by one line each, and no picture."},
             {'title': "The two studio samples", 'body': "The sample article and the sample Instagram post belong to no chapter’s order. Engineer K rebuilt both so they draw the landed marks, and they are proved like every other export."},
         ]},
        {'id': 'left', 'title': "Where the build left a finding, a candidate or a nearest form",
         'lede': "Each row is in the register or goes into it at the close. Three are asks at the head of this board, and their rows say so. None of the others needs an answer, unless you want one reopened.",
         'table': {'head': ["What", "Where it stands", "Row"], 'rows': [
             ["The name plate at 0:03 of the video is never spoken", "It is ask 5 at the head of this board", "AL3-1"],
             ["The atlas title that slide 3 quotes is not in the atlas’s model file", "Open for chat 17’s data refresh", "A3-RL-1"],
             ["The three press figures are the studio’s own", "They wait on a printer", "B27"],
             ["The true-size plates of Rules 04.8 and 12.2 open left of the beak on a phone", "A reader scrolls the frame sideways", "EI3-8"],
             ["On the explainer’s front, the tracker’s three two-word step names each break onto two lines. They do so only because of the width the piece draws the tracker at, since the chart kit has no setting that holds a line break in a name", "A check guards that width. A setting that holds the break is listed for chat 17", "A3-DV-3"],
             ["The explainer’s deck and the back’s record note were trimmed to fit", "Nearest forms", "A3-ED-12, A3-ED-13"],
             ["Rule 04.7 says “weight” where the finding said “ink”", "The editor’s word, typed in stage 2", "D5-589"],
             ["Chapter 16’s video card and chapter 25’s introduction changed with the facts beside them", "Twins of approved changes, ruled by the main session", "D5-578"],
             ["Two slide pictures were renamed", "The files follow the deck’s order", "D5-578"],
             ["Chapter 03’s opener drew its wide wordmark by a reference to a drawing that another plate no longer carries", "The closing checks found it. The main session mended it, and the opener now places the display master itself", "Commit 42d25494"],
             ["The lockmark’s Stone links print in four inks under 1 pt wide on the press PDFs of the brief", "The landed lockmark draws its links as filled bars, which the press rule for hairlines does not read. Preflight, the check a press file goes through before a printer gets it, reads 0 faults. A printer has to say whether the line holds, and any change after that needs your approval by name", "EK3b-1, DD3b-5"],
             ["Since C1, Rule 25.9’s plate counts five inks on the poster, where it counted four", "Today the line reads “Inks: 4; highest total ink: 276.1 percent. Passes.” Built, it reads “Inks: 5; highest total ink: 276.1 percent. Passes.” The count is of the colors in the press file. It held four: Pillar Red, black alone, Charcoal and Newsprint. The fifth is Stone. While the lockmark’s links were hairlines, B27’s press row sent them to the black plate alone; in the landed master they are filled bars, part of a mark, and print as Stone. The plate prints the count the press check gives. It stands with the row above, as a printer’s question", "EK3b-1, DD3b-5"],
             ["A move of the lockmark inside L3’s print master", "A candidate, not made. It is ask 1 at the head of this board", "DD3b-1"],
             ["Rule 10.4’s 24 px cell is labeled “pixel fit, line 1 px”, which is true of a 1x screen alone", "Older than the December 29 sitting, and no answer names it", "DD3b-3"],
             ["Rule 04.3’s failure card and its twin stand 390 px wide", "A nearest form, passed by the design director. A shorter second phrase would bring them back to 358 px", "DD3b-4, EM3b-3"],
             ["No plate on the guide’s page draws an L7 file", "A wide plate or a row in the sheet would show one", "EM3b-5"],
             ["Where the guide builds lockup L7 from its parts at a small size, it reserves a box 294 px wide from an estimate of the pillar word’s width, and the measured word needs 289 px", "The measured width would shift three plates by a few pixels, and no answer covers that", "EM3b-6"],
             ["November’s letterhead print proof and five scripts of closed boards still hold November’s masters", "Records of their day. Nothing changed", "EM3b-1, EM3b-7"],
             ["One step of the identity promotion check cannot run on today’s page", "Its captures give up before the page lays out. The part that reports the wordmark ran alone", "EM3b-4"],
             ["The eleven icon files of B35 have no preview picture", "No preview was landed or listed", "ES3b-3"],
             ["A lockup’s master carries its own wordmark and lockmark at the lockup’s proportion, where Rule 08.1 gives the lockmark alone a small weight", "Today’s behavior. One sentence in Rule 03.2 would say so", "A3b-ED-1"],
             ["The titles inside the seven landed lockup files are production notes", "A person who pastes a file into a page gets the note as its name. A title change moves no pixel", "AL3b-1"],
             ["The brief’s back strip is read aloud as “Oath & Action, our editorial signature: A country that answers to its people.”", "It fails no criterion. The register holds a shorter wording for a later pass, and it needs no answer now", "AL3b-2"],
             ["When a reader’s computer forces its own dark, high-contrast colors and the reader picks the site’s Light theme, the masthead’s words vanish", "Older than the December 29 sitting: the starting exports do the same", "AL3b-3"],
             ["The studio sample article fails the kit’s Newsprint share on its four light first screens", "Older than the December 29 sitting. The closing run leaves the sample out of that check", "EK3b-4"],
             ["Rule titles in H3 keep their touching pairs after r", "H3 is outside the approved reach of B26. It is ask 2 at the head of this board", "EG3b-1"],
             ["The heading of the atlas’s register does not get the repair after r", "The heading changes style with the window’s width, and the repair cannot change with it. No r in its words stands before a letter today", "EP3b-1"],
             ["One build drew 18 faint pixels that do not belong in one video picture, the storyboard frame at 0:08 with its safe areas shown", "Three later builds did not repeat them, and the closing run’s picture is the one kept", "MS-A3b-3"],
             ["In a print of the whole page, the report reader’s text box prints the text of the report’s page 1 and of no other page", "The box shows one page at a time on a screen too, so this may be right as built. It is a question for Phase 5", "MS-A3b-7"],
             ["The page sets no paper margin of its own, and on 46 of 1,727 printed pages a word’s box runs past an edge of the paper", "Forty-two are long code lines at the right edge and four are list numbers at the left. A script read the boxes, and nobody looked at the 46 pages. A print style is outside this pass’s answers, so it is listed for chat 17 or Phase 5", "MS-A3b-8"],
             ["The quick check reads the page at 1440 and 390 px, and never at 360 px", "That is how the keys of Rule 16.11’s failure plate went unseen from Apply 2 to this chat. Chat 17’s plan closes each chat that changes a frame on the four-width check, or gives the quick check that one test at 360 px", "MS-A3b-10"],
             ["With the browser’s own text size raised to 32 px, the ten working pages of the website and the atlas scroll sideways at a 390 px window, by 92 to 125 px", "Older than the December 29 sitting. The closing checks record it and do not fail it. Listed for chat 17’s plan", "MS-A3b-11"],
         ]}},
        {'id': 'fourwidth', 'title': "What the four-width check found",
         'rows': [
             {'title': "The first run failed", 'body': "The guide check reads the whole page at four window widths. Its first run ran from 00:19 to 02:00 UTC on December 30, on the page of commit fccc62a2, and failed on three faults. It is kept as a failed run."},
             {'title': "Two faults were the check’s own", 'body': "Two parts of the check took the new code around an r for a break in the word. One reported 17 pictures’ alts, their written descriptions, as too short at every width. The other reported the step on the upright end frame as set in a size the guide does not use. The alts and the step were right. The main session mended the check and added five planted cases, errors and near-errors put in on purpose to see whether the check catches the first and leaves the second alone. It ran those five with twelve older ones, and all 17 came out as expected. The check’s whole self-test was not run again."},
             {'title': "One fault was in the page, and older than the December 29 sitting", 'body': "With “Show the safe areas” ticked, Rule 16.11’s failure plate drew its three key numerals at 12.88 px at a 360 px window, under the 13 px floor for text on a screen. Apply 1 and Apply 2 closed on checks at two widths, which never read 360 px. The mend is the one made on December 4 for the same fault elsewhere (D4-1033): the keys are now 24 px on the frame’s own layout, up from 23, and they draw at 13.44 px in that window. No export changed."},
             {'title': "A routine mend, and yours to put back", 'body': "The mend is logged and needs no approval from you. If you ask, the studio puts the keys back at 23 px, and the check then fails at 360 px."},
         ],
         'views': [
             {'label': "Rule 16.11’s failure plate at a 360 px window, with “Show the safe areas” ticked", 'look': "Today here is the page of stage 3’s closing run, and built is the page of commit 178b175d.", 'pair': 'FW-Plate-S-16-11-Failure'},
             {'label': "Two of the plate’s three keys, 2 and 3", 'pair': 'FW-Plate-S-16-11-Keys'},
         ],
         'after_rows': [
             {'title': "Two more runs, both passed", 'body': "The second run read a clean copy of the mended commit, 178b175d, from 02:10 to 03:48 UTC on December 30, and passed: four widths, 466 rules, 948 specimens, 5,740 same-page links, 0 failures. Chapter 19’s results plate prints that run. The third run read a clean copy of the final commit, d43eaad4, from 03:53 to 05:34 UTC, and passed with the same counts and 0 failures. It is the closing proof, and the page it read is version 22."},
         ]},
        {'id': 'scores', 'title': "The creative director’s scores",
         'rows': [
             {'title': "The verdict", 'body': "The creative director signs Apply 3 with one Must, a required fix, and nine Shoulds, the fixes it recommends. It scored 33 items on the rubric’s six criteria, each from 1 to 5, where 4 is the level to ship. In its second look, on December 30, it read the one Must as made. Every item now scores 4 or more on every criterion."},
             {'title': "Under 4, and mended", 'body': "The display type’s evidence honesty and chapter 06’s each scored 3 until M1, the one Must, was made. It is made, and [the card for B26](#c-b26) shows it. The creative director read the built words, and both scores are now 4. Each stays under 5 because one browser took the measure."},
             {'title': "What moved up", 'body': "From 4 to 5: the brief’s clarity, brand fidelity and evidence honesty; the poster’s usefulness; chapter 04’s craft and brand fidelity; chapter 08’s craft; the identity masters’ usefulness; the usefulness of C5; the evidence honesty of C6. From 3 to 4: the video’s accessibility, and the usefulness of the press rows in Rules 24.13, 24.7 and 25.9, which the fresh-eyes panel had read at 3."},
             {'title': "What stands lower than before", 'body': "Chapter 09’s brand fidelity, 4 where it was 5, by the fresh-eyes panel’s reading. The video frames’ usefulness, 4 where it was 5, by the forecast of December 9: the frames’ pace and sound level have no source. This pass changed nothing in either."},
             {'title': "The one Must, made", 'body': "Rule 06.4 said two of the tagline’s pairs touch and counted 2 of 24, where the build now clears both. The sentence and the row state the measure as built, 0 of 24."},
             {'title': "This board", 'body': "The creative director scored this board in its second look: craft 4, clarity 5, brand fidelity 4, usefulness 4, evidence honesty 4, accessibility 4. It asked for one required fix, to these sentences on its scores, which is made, and it recommended two more, both made: the proposed words for [ask 4](#c-q4), and this board’s date. It also read the mend to Rule 16.11’s failure plate and would sign it as routine."},
             {'title': "How it looked", 'body': "The creative director read the exports and this board’s pictures, and read the guide’s page by script. It opened no PDF. In its second look it opened one browser, on this board, and saw nine screens of about ninety."},
         ],
         'table': {'caption': "The nine Shoulds, and where each went", 'head': ["What", "Where it went", "Should"], 'rows': [
             ["Rule 09.3’s row for an exported image and print has no 48 px case", "[Ask 3](#c-q3) at the head of this board", "S1"],
             ["The 0.57 px placement of L3’s print lockup is in the kit’s code and in no rule", "[Ask 1](#c-q1)", "S2"],
             ["Rule 03.4 and the wordmark’s minimum say “every denser screen” and then except screens under 2x", "[Ask 4](#c-q4)", "S3"],
             ["The display type leaves H3 out", "[Ask 2](#c-q2)", "S4"],
             ["The video never says who made it", "[Ask 5](#c-q5)", "S5"],
             ["The site’s masthead words vanish under a dark system contrast palette with the Light theme chosen", "A register row, AL3b-3", "S6"],
             ["The letter’s first sheet labels one invented name twice, two lines apart", "A register row", "S7"],
             ["Rule 10.4’s 24 px cell reads “pixel fit, line 1 px”, which is true of a 1x screen alone", "A register row, DD3b-3", "S8"],
             ["Page 12’s second headline line fits its box by 0.89 pt", "A register row: measure before any change to that headline or to the font file ships", "S9"],
         ]},
         'scores': {'caption': "The scores, item by item", 'item_head': "Item",
                    'criteria': [('craft', "Craft"), ('clarity', "Clarity"), ('brand_fidelity', "Brand fidelity"), ('usefulness', "Usefulness"), ('evidence_honesty', "Evidence honesty"), ('accessibility', "Accessibility")],
                    'items': [
                        ('A44_research_brief_01', "Research brief 01"), ('A45_explainer', "The explainer"), ('A46_letter_and_second_sheet', "The letter and its second sheet"),
                        ('A47_slides', "The slides"), ('A48_poster', "The poster"), ('A48_poster_photograph_form_rule_25_7_plate', "The poster’s photograph form, on Rule 25.7’s plate"),
                        ('A49_table_tent', "The table tent"), ('press_rows_rules_24_13_24_7_25_9', "The press rows of Rules 24.13, 24.7 and 25.9"),
                        ('chapters_24_and_25_plates_on_the_page', "The plates of chapters 24 and 25 on the guide’s page"), ('rule_12_7_place_row', "Rule 12.7’s Place row"),
                        ('B07_end_frame_and_script', "The video’s end frame and script"), ('B32_video_rules', "The video’s rules"),
                        ('C1_landed', "The lockmark’s smooth masters (C1)"), ('C2_landed', "The small wordmarks (C2)"), ('C3_landed', "The lockup files (C3)"),
                        ('C4_landed', "Ampersand B’s straight edge (C4)"), ('C5_landed', "IMPROVE in the hinge diagram (C5)"), ('C6_landed', "The hinge headline’s floor (C6)"),
                        ('C6_second_question_landed', "The floor’s second question (DR-498)"), ('B35_Explain_landed', "Explain’s 48 px fit"), ('B35_Track_landed', "Track’s 48 px fit"),
                        ('B35_Connect_landed', "Connect’s 48 px fit"), ('B35_Act_landed', "Act’s 48 px fit"), ('B35_line_from_2x', "The icons’ line from 2x"),
                        ('B30_masthead_by_screen_option_a', "The masthead by screen, option a (B30)"), ('kit_exports_that_draw_the_marks', "The kit’s exports that draw the marks"),
                        ('DR509_substack_welcome_image', "The Substack welcome image (DR-509)"), ('DR510_home_page_pillar_icons', "The home page’s pillar icons (DR-510)"),
                        ('DR512_rule_10_1_sample', "Rule 10.1’s pillar sample (DR-512)"), ('DR508_sixteen_rule_rows', "The sixteen rule rows (DR-508)"),
                        ('C6_reach_to_phone_forms', "The floor’s reach to the phone forms"), ('placement_0_57_px_email_and_site_bar', "The 0.57 px placement in the email and the site’s bar"),
                        ('B26_display_type_spec_17b', "The display type (B26)"),
                    ]}},
        {'id': 'moved', 'title': "What moves on to chat 17",
         'rows': [
             {'title': "The chart pass", 'body': "Every chart title and redraw under B19, B21 and B22, each shown to you before and after on Phase 5’s first board. Rule 14.20’s new words (DR-475) go with it."},
             {'title': "The atlas pages", 'body': "The loop page’s read-aloud line (DR-488)."},
             {'title': "The data refresh", 'body': "The atlas title that slide 3 quotes, and the tracker’s true key in its form."},
             {'title': "The LinkedIn document", 'body': "Its PDF is the one reading PDF of seven that does not yet pass the standard."},
             {'title': "Held, as you left them", 'body': "The loop page’s drawing (B34) and the three covers (B39) stay held, and the Act icon as a raised palm (B36) is not made."},
         ]},
    ],
}


# ================================================================ Tested and Not tested

TESTED = {
    'title': "Tested and Not tested",
    'lede': "Checks that ran come first, then those that did not.",
    'tested_title': "Tested",
    'not_tested_title': "Not tested",
    'tested_slot': "The main session completes this list at the close, from the closing checks’ logs. The lines here are what the record holds after stage 3’s closing run.",
    'not_tested_slot': "The main session completes this list at the close.",
    'tested': [
        {'title': "The opening build", 'body': "A strict build of the unchanged tree: 0 warnings, 466 rules, 890 specimens, {page_sitting1} bytes, the weight the first sitting closed on. The export compare on the unchanged tree read {exports_all} of {exports_all} the same."},
        {'title': "A control closing run on the unchanged tree", 'body': "Every order ran with 0 faults, and the atlas test passed 1,408 of 1,408. It showed the one-byte difference in the seven reading PDFs before any work began."},
        {'title': "Stage 2’s closing run", 'body': "Every chapter’s order and both studio samples ran with 0 faults. The atlas test passed 1,408 of 1,408, the strict build had 0 warnings, the export checks passed 169 of 169 views, and the dimension checks and the tracker guard passed."},
        {'title': "The closing checks", 'body': "They found one fault: chapter 03’s opener drew a wordmark by a reference whose drawing was gone. After the mend they read ten web and atlas pages, the email, the transcript, the reader and the guide with 0 failures."},
        {'title': "The pixel proof of stage 2", 'body': "All {stage2_pictures_in_a_mark} changed pictures hold every changed pixel inside a mark’s box."},
        {'title': "A clean copy", 'body': "A fresh copy of stage 2’s closing commit, 42d25494, builds the same page as the working folder but for the build time."},
        {'title': "The quick check", 'body': "It passed on that clean copy at 1440 and 390 px: 466 rules, 948 specimens, 5,740 same-page links, 0 failures. The build counts the 890 specimens it places and the guide check counts 948 on the page, and both figures are the same as before this pass. Its test of the icon switch read 122 switches, 41 of them at 48 px. It did not read the fixes made after that commit."},
        {'title': "The second closing run, after the looks", 'body': "Every order ran with 0 faults, the strict build had 0 warnings at {page_stage2} bytes, every check passed and the closing checks read 0 failures."},
        {'title': "The words", 'body': "The editor mapped 66 of 66 changed units of stage 2’s text diff to the decision that made each, and read the sixteen rows of DR-508 word for word."},
        {'title': "The accessibility lead’s check of stage 2", 'body': "No fault that had to be fixed. One drawing shows in each mark with two, the phone ampersands of C6 measure 13.29 to 1, the lockups’ names read as written, and three reading PDFs’ tags pass."},
        {'title': "The design director’s look at stage 2", 'body': "Twenty-nine pairs of exports, today beside built, and captures of the clean build. One fault had to be fixed, the email masthead’s, and it is fixed."},
        {'title': "Stage 3’s closing run", 'body': "Every order and both studio samples ran with 0 faults. The strict build had 0 warnings at {page_stage3} bytes, the export checks passed 169 of 169 views, the dimension checks and the tracker guard passed, and the closing checks read 0 failures."},
        {'title': "Stage 3’s words", 'body': "The editor mapped 5 of 5 changed units of stage 3’s text diff: Rule 06.4’s two rows and its builders note word for word, Rule 24.2’s two rows, the picture weights in chapter 24’s opener and the build time. The spans changed no word."},
        {'title': "The letter gaps", 'body': "Engineer P read 402 gaps in Chromium after the face had loaded: 394 within 0.02 px of the font’s own, five that differ by 0.031 px, and three that are an apostrophe before r in a test word."},
        {'title': "The accessibility lead’s check of stage 3", 'body': "Every heading with a span reads, copies and is found whole, and all 25 headings and paragraphs with a span in the PDFs carry their whole words."},
        {'title': "The design director’s look at stage 3", 'body': "The pages to watch fit, the pair after r clears, balanced blocks break at the same words and dates took nothing. It looked at about 20 of the 120 changed exports."},
        {'title': "A printed page", 'body': "In Chromium 159, under print media and in a page printed to PDF, the smooth drawing of each mark prints."},
        {'title': "The four-width check, first run", 'body': "It failed on three faults and counts for nothing. [What the four-width check found](#fourwidth) gives each fault and its mend."},
        {'title': "The mends to the check", 'body': "Seventeen planted cases, five of them new, came out as expected. On the built page the mended reader found 0 of 149 hidden pictures with a description that lacks a word, at 1440 and at 360 px, where the old reader found 17. The keys of Rule 16.11’s failure plate measured 13.44 px at a 360 px window."},
        {'title': "The four-width check, second run", 'body': "On a clean copy of commit 178b175d, at 1440, 1024, 390 and 360 px, from 02:10 to 03:48 UTC on December 30: 466 rules, 948 specimens, 5,740 same-page links, 0 failures. It read the fixes the quick check had not: the email masthead’s five pictures, the dense bar’s placement and Rule 10.1’s sample."},
        {'title': "The four-width check, third run", 'body': "On a clean copy of the final commit, d43eaad4, from 03:53 to 05:34 UTC: the same four widths and counts, 0 failures. That page holds chapter 19’s new results plate, and it is version 22."},
        {'title': "The final page against the second run’s page", 'body': "A text compare of the two pages found two changed units of 1,610: chapter 19’s results plate and the build time."},
        {'title': "The closing checks on both clean copies", 'body': "Ten web and atlas pages, the email, the transcript, the reader and the guide: 0 failures on the clean copy of 178b175d, and 0 again on the final page."},
        {'title': "The token tests", 'body': "All pass, run in the clean copy of 178b175d."},
        {'title': "The reading PDFs’ standard", 'body': "veraPDF 1.30.4 read the seven reading PDFs of the clean copy against PDF/UA-1. Six pass, and the LinkedIn document fails two rules, which is chat 17’s work."},
        {'title': "One print of the whole page", 'body': "The final page printed to PDF from Chromium 159 on Letter paper: 1,727 pages, 53,565,417 bytes, with the masthead and the rail hidden. A script then read the PDF’s text. Of the page’s 220 disclosures, the parts a reader opens and closes, 153 hold words that stand nowhere else on the page, and the print holds the words of all 153. An earlier report from the main session said most disclosures print closed. That was a miscount, corrected in the record (D5-876, D5-878)."},
        {'title': "The creative director’s second look", 'body': "On December 30 it read the one Must as made, scored every item 4 or more on every criterion, signed the mend to Rule 16.11’s failure plate as routine and scored this board. [Its scores](#scores) are in the record."},
        {'title': "The copy editors’ reads", 'body': "Two copy editors read this board’s words in 97 rows, and one read chapter 19’s results plate in 16. The main session applied the rows, read the plate’s lines as printed and changed none."},
        {'title': "Version 22 against the studio’s files", 'body': "After publishing, the studio listed the 72 published files and compared each one’s hash with its own copy. All 71 exports match. The host sets 364 bytes of its own around every page it serves, and the published page is the studio’s page inside them: the studio rebuilt that file and its hash matches too."},
    ],
    'not_tested': [
        {'title': "Any real reader", 'body': "No one outside the studio has seen this work. Every audience reading is simulated."},
        {'title': "Other browsers and real devices", 'body': "Chromium alone. The studio did not test Safari, Firefox, a screen reader, a real phone or a mail app. Each density on this board is Chromium’s device scale factor."},
                {'title': "Most guide plates on the clean build, by eye", 'body': "The design director read many plates on the engineers’ captures of their own builds, and did not open Rule 08.2’s plate or chapter 08’s opener in any build."},
        {'title': "The press PDFs on a press", 'body': "No printer has seen a press file, and the design director turned none into a picture to check."},
        {'title': "Stage 3 beyond Chromium", 'body': "No real screen reader read a heading with a span, and no browser but Chromium 159 drew one."},
        {'title': "Stage 3’s other exports and its PDFs, by eye", 'body': "The design director did not open about 100 of the 120 changed exports or any PDF, and read the guide’s plates from Engineer G’s photographs."},
        {'title': "The check’s whole self-test, after its mends", 'body': "Seventeen chosen planted cases ran. The whole self-test did not, and it is chat 17’s first check (MS-A3b-9)."},
        {'title': "The print, by eye", 'body': "Nobody read the printed pages. A script found 46 pages where a word’s box crosses an edge of the paper, and nobody looked at them. For 67 disclosures whose words also stand elsewhere on the page, the script cannot tell whether they printed open. Whether the report’s pages 2 to 20 reach the print as pictures was not checked. No print ran from a browser’s own print window."},
        {'title': "This board, screen by screen", 'body': "The creative director saw nine of about ninety screens. The main session read the changed blocks on screenshots. Nobody read every screen after the last build, and no browser but Chromium drew the board."},
        {'title': "The published pages in a browser", 'body': "The studio compared version 22’s published files with its own by hash. It did not open version 22 at its published address, and this board was built before it was published."},
    ],
}
