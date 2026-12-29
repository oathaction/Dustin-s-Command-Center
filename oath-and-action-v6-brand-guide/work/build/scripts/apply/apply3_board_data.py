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
