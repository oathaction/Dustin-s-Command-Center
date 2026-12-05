"""Phase 4 board 3: the review board Dustin answers after chats 15, 15b and 15c (Gate 3 report, section 9; brief
work/handoffs/phase-4/20261205_Chat-15c-Board-3-Brief.md, section 3).

It shows chapters 24 and 25 as built: Research brief 01's twenty pages at true size, spread by spread as the booklet
opens, each beside the V5 page it replaces; the reader at 1,440 and 390 px; the explainer, letterhead and tent at true size,
the slides and the poster at a stated scale with true-size crops; the CMYK table; the creative director's scores; the kit
README's new sections; the producer route. It asks only what Dustin must decide, in DR-368's three groups (chapters 24 and
25; settled work, by name; the low items with their defaults), each with its register codes, its original beside the
proposal at true size where something would change, the studio's recommendation and its reason, and one reply line.

Usage, from the project folder:
  python3 -I work/build/scripts/phase-4/board3_build.py
  python3 -I work/build/scripts/phase-4/board3_build.py --capture
  python3 -I work/build/scripts/phase-4/board3_build.py --press

The first form writes work/boards/phase-4/board-3/20261205_Phase-4-Board-3.html and its img/ folder (lossless WebP). It
reads the exports and their manifest, the before tree's exports (git archive of commit 9a788ed2 in the chat's scratch),
`check-dimensions.py`'s report (it reads and writes nothing), the page of record's build report, the creative director's
scores, the kit README, the producer route, the print inks and preflight files, the latest A44 to A49 facts in the
engineer's scratch, chapter 24's words (imported, read only), and the captures, renders and sketches the other forms and
the board builder's scratch kit made. It never runs a generator's build and never writes outside the board folder.

The second form opens one browser, only when the chat's browser gate prints "OK to open one", for the reader at 1,440 and
390 px and the arrow's sketch (B1); the third renders pages 8 and 14 of the press file through the GRACoL profile with
Ghostscript, into scratch. Every proposal picture is a studio sketch: no file in the guide or the kit has changed. The
poster sketches (A3, A4) come from the kit run in a scratch copy of the project (`board/proj/`, its print-piece.mjs patched
there by `board/patch_poster.py`), under the build lock.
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

from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parent))
import board2_build as B2   # board 2's approved form: its CSS, theme script, token reader and banned-word list

ROOT = Path(__file__).resolve().parents[4]
OUT = ROOT / 'work/boards/phase-4/board-3'
IMG = OUT / 'img'
PAGE = OUT / '20261205_Phase-4-Board-3.html'
EXP = ROOT / 'work/build/exports/phase-4'
MANIFEST = EXP / '20261121_Phase-4-Exports-Manifest.json'
HO = ROOT / 'work/handoffs/phase-4'
V5 = HO / 'chat-15-v5-report'
ROUTE = HO / 'chat-15c-producer-route'
C15C = Path('/tmp/claude-0/s/212966630483/scratchpad/c15c')
BB = C15C / 'board'
CAPS = BB / 'caps'
KIT = BB / 'kit'
GATE = C15C / 'browsers.sh'
LOCK = C15C / 'build.lock'
NOW = C15C / 'final/guide.html'                       # the page of record: commit 7ff791a4's clean worktree
NOW_REPORT = C15C / 'final/guide-Build-Report.json'
BEFORE_EXP = C15C / 'before/work/build/exports/phase-4'   # git archive of 9a788ed2, before this chat
ENG = C15C / 'engineer'
ICC = ROOT / 'work/build/app-kit/color/GRACoL2013UNC_CRPC3.icc'
DAY = '20261205'
LIMIT_BYTES = 60 * 1000 * 1000
LIMIT_FILES = 250
SKETCH = 'Studio sketch: no file in the guide or the kit has changed.'
VERSION_20 = None   # the chapters page's version 20 link, once the main session publishes it

e = html.escape
n = B2.n
num = B2.num
listed = B2.listed

# ================================================================ the editor's words for the board (W1 to W3)
# The studio's drafts stand until the editor's words land in its notes ("## Board 3", "Words for the board"); each landed
# entry replaces the draft it names. None keeps the draft.
# Landed 07:51 UTC, with A1_why (07:58) and A4_why (08:00) changed: the editor's "## Board 3", "Words for the board" (W1 to W3), copied by script.
EDITOR = {
    'A1_rec': 'Approve chapters 24 and 25 and the application kit’s files A44 to A49, with the poster as your answer to item A3 sets it, so they join the settled list.',
    'A1_why': 'The creative director scored every item of chapters 24 and 25 at 4 or more on all six criteria, and this chat’s three looks passed all nine items the short round changed. All 228 exports pass the kit’s size check. The pass that applies your answers also completes the list of words that ends each piece’s alt in chapter 25, which today leaves out a word glued to an Illustrative label.',
    'A2_rec': 'Approve the seven values as the values a printer proofs: Newsprint as a light ink on white uncoated stock, and no Pantone ink until a printed proof shows one is needed.',
    'A2_why': 'The values come from the published profile for this paper and leave every screen color as it is. Only a printed proof can show whether one needs to move.',
    'A3_rec': 'Print the poster with no photograph until one is commissioned. The guide keeps the placeholder as the poster’s photograph form, so a producer with a commissioned picture knows its frame.',
    'A3_why': 'Rule 16.8 already says a published piece with no photograph runs without one and keeps placeholders to the guide, templates and drafts. The placeholder’s words are notes for a photographer, and a resident at the library door has no use for them.',
    'A4_rec': 'Keep the headline in Inter Tight 800 at chapter 06’s spacing. The lines a reader acts on, the date, time and place, already set in Inter 700 and meet the benchmark.',
    'A4_why': 'At 192 pt the headline’s capitals stand 1.94 in tall and read from about 16.5 ft. On the poster with no photograph that item A3 recommends, the headline sets at 288 pt, with capitals 2.91 in tall that read from about 24 ft. Set in Inter 700, it would lose the display face that marks the poster as ours, and the change would rewrite Rules 06.1 and 06.4 for one kind of piece.',
    'A5_rec': 'Nothing to answer. A producer can now make a research brief, a print piece or a slide from the README’s recipes, and a new simulated producer tests the route again in chat 16.',
    'A5_why': 'The engineer built one explainer and one slide by the route, and both pass every check. Chat 16’s producer has never seen the kit, so its run tests the README on its own.',
    'B1_rec': 'Add Inter’s four arrows, left, up, right and down (U+2190 to U+2193), to the guide’s two Latin font files.',
    'B1_why': 'The pillar line’s arrow then draws in our own face on every screen. Engineer P measured the cost at 92 to 96 bytes for each static face; the cost in the page’s variable font files is not yet measured.',
    'B2_rec': 'At the next shared change to the kit, have the alt check count a run of words as carried only when the alt holds the whole run. Each approved alt the change would touch is listed for you before it lands.',
    'B2_why': 'An alt gives a reader who cannot see a picture the picture’s words. Today an alt can drop a word and still pass, as the explainer’s alt did when it dropped “bill” from “03 The bill”.',
    'B3_rec': 'Nothing to answer.',
    'B3_why': 'The engineer compared all 150 approved exports, A01 to A43, with their files from before this chat, and none changed by a byte.',
    'C1_rec': 'Take each line’s default.',
    'C1_why': 'Each default names when its work happens.',
    'W3': 'Board 3: items A1, A3, A4 and C1 as recommended; and by name, items A2, B1 and B2 as recommended.',
    'A1_check': 'The guide check ran on the final page at four screen widths and found 24 failures, the same six faults in chapters 24 and 25 at every width: print plates whose type sits off the screen scale without the note the build asks for, the live-area keys on two plates set under 13 px, page numbers set in their dark page’s own color, two names for one red job, a failure caption that quotes its wrong tagline whole, and one part of a drawing that a high-contrast display setting erases. None of them changes what you decide here. The pass that applies your answers fixes all six and runs the check again, and chapters 24 and 25 join the settled list once it passes.',
    'V20_note': 'Version 20 of the chapters page publishes after the pass that applies your answers, once that pass’s four-width guide check passes. The pictures on this board come from the page of record.',
}


def say(key, draft):
    return EDITOR.get(key) or draft


# ================================================================ the decisions, in DR-368's three groups

GROUPS = [
    ('A', 'Chapters 24 and 25', 'g-a'),
    ('B', 'Settled work: needs your answer by name', 'g-b'),
    ('C', 'Low and information-only items', 'g-c'),
]

DECISIONS = [
    {
        'id': 'A1', 'grp': 'A', 'title': 'Chapters 24 and 25 as built',
        'codes': 'Gate 3 report, section 9; the creative director’s first pass, rescore and second look; this chat’s look',
        'what': None,   # from the scores (sec_decisions)
        'rec': 'Approve chapters 24 and 25 with the application kit’s files A44 to A49, so they join the settled list.',
        'why': ('Every item meets the bar on all six criteria, every file passes its size check, and the board shows each '
                'page and piece at true size or at a stated scale.'),
        'see': 'x-a1',
    },
    {
        'id': 'A2', 'grp': 'A', 'byname': 'Needs your answer by name (DR-356)', 'title': 'The print values of the seven brand colors',
        'codes': 'DR-356; DD15a-5.2 and 5.3; the print inks file',
        'what': ('Every press file prints from one table: each color’s screen value converted through GRACoL 2013, the '
                 'printing industry’s profile for white uncoated stock, keeping colors as measured against the paper and '
                 'mapping screen black to the darkest the stock holds. Newsprint becomes a light ink flooded on white stock. '
                 'Charcoal prints its type and fine lines from the black plate alone, over the colors under it. Each value '
                 'is marked to be proofed.'),
        'rec': ('Approve the seven values as the values a printer proofs, Newsprint as a light ink on white uncoated stock, '
                'and no Pantone ink until a printer’s proof asks for one.'),
        'why': ('The values come from the published profile for this stock and change no screen color; only a printed proof '
                'can show whether one needs to move.'),
        'see': 'x-a2',
    },
    {
        'id': 'A3', 'grp': 'A', 'title': 'The poster’s photograph: a placeholder, or no photograph',
        'codes': '15b-CR-1; the craft reader’s “For Dustin” 2; the creative director’s risks; Q-04 stays open',
        'what': ('Today’s poster carries a labeled placeholder where a commissioned photograph would go: 1,536 by 576 pt, '
                 'about a fifth of the sheet (19.8 percent), holding notes for a photographer. The sketch takes it away. The headline '
                 'takes the sign scale’s size for a poster with no photograph, 288 pt, the line under it follows, and the '
                 'date, place, agenda and ask keep their places at the foot, so the sheet reads as two masses with a pause '
                 'between them.'),
        'rec': ('Print the poster with no photograph until one is commissioned. The guide keeps the placeholder as the '
                'poster’s photograph form, so a producer with a commissioned picture knows its frame.'),
        'why': ('A placeholder speaks to a photographer, and no one at a library door should read it; a published brief '
                'already drops its placeholder for the same reason, and the poster without one reads finished.'),
        'see': 'x-a3',
    },
    {
        'id': 'A4', 'grp': 'A', 'title': 'The poster’s headline beside a sign standard’s letter spacing',
        'codes': '15a-DD-1; 15a-AL-7’s measures; the craft and accessibility readers disagree',
        'what': ('ADA 703.5, the federal standard for permanent signs, asks 10 to 35 percent of a letter’s height between '
                 'letters. A poster is a temporary sign, which the standard leaves out (216.1), so we read it as a '
                 'benchmark. The date, time and place set in Inter 700 with a little space between letters and meet it. '
                 'The headline sets in Inter Tight 800 at chapter 06’s spacing, and its letters stand 0 to 15 percent '
                 'apart. The craft reader would set sign headlines in Inter 700, so a sign speaks in one voice; the '
                 'accessibility reader would keep chapter 06’s rules for display type read once from far away. The sketch '
                 'sets the headline both ways at true size.'),
        'rec': ('Keep the headline in Inter Tight 800 at chapter 06’s spacing; the lines a reader acts on, the date, time '
                'and place, already set in Inter 700 and meet the benchmark.'),
        'why': ('At 192 pt its capitals stand 1.94 in tall and read from about 16.5 ft, and in Inter 700 the headline loses '
                'the voice that marks it as ours; changing it would change Rules 06.1 and 06.4 for one kind of piece.'),
        'see': 'x-a4',
    },
    {
        'id': 'A5', 'grp': 'A', 'info': True, 'title': 'A producer’s own explainer and slide',
        'codes': 'DR-418; PR-3’s print and slide half; the producer route folder',
        'what': ('A producer can now make a print piece or a slide with their own words and charts, as they could a research '
                 'brief: the README has a recipe for each, beside “A research brief”. The engineer proved the route with '
                 'one explainer and one slide on the invented Wrenfield Public Library, and both pass every check.'),
        'rec': 'Information: the route exists for all three types, and a fresh simulated producer reruns the test in chat 16.',
        'why': 'Nothing to decide; the test that counts is a producer who has never seen the kit.',
        'see': 'x-a5',
    },
    {
        'id': 'B1', 'grp': 'B', 'byname': 'Settled work: needs your answer by name', 'title': 'The arrow in our own fonts',
        'codes': 'BR-S1; the register’s row BR-S1 (the page); Engineer P’s measure',
        'what': ('Our pillar line sets an arrow between the four pillars. The guide’s Inter and Inter Tight files hold no '
                 'rightward arrow, so the shell’s pillar row, page 20’s pillar line and the poster’s draw it in whatever '
                 'face the reader’s system supplies. The press files already embed Inter’s own arrow.'),
        'rec': 'Add the four arrows, U+2190 to U+2193, from Inter to the guide’s two Latin font files.',
        'why': ('Then the arrow draws in our face on every screen, for 92 to 96 bytes a static face by Engineer P’s measure; '
                'the variable files’ cost is not measured, likely a few hundred bytes on the page.'),
        'see': 'x-b1',
    },
    {
        'id': 'B2', 'grp': 'B', 'byname': 'Settled work: needs your answer by name', 'title': 'One rule for what an alt must carry',
        'codes': '15b-MS-1; AX-11',
        'what': ('The kit checks that each picture’s alt carries the words drawn in the picture. It counts a run of words as '
                 'carried when they appear anywhere in the alt, so an alt can lose a word and still pass, as “03 The” did '
                 'for “03 The bill”. Chapters 24 and 25 fixed their own alts. The stricter rule would check the approved '
                 'chapters’ alts too, and any that miss a word would gain it.'),
        'rec': ('At the next shared kit change, count a run as carried only when the alt holds it whole, with each approved '
                'alt it changes listed before it lands.'),
        'why': 'An alt is the picture’s words for a reader who cannot see it, and a word missing there goes unseen.',
        'see': 'x-b2',
    },
    {
        'id': 'B3', 'grp': 'B', 'info': True, 'title': 'Anything else in approved work',
        'codes': 'This chat’s notes; the board’s own reading',
        'what': ('Nothing else in approved work came up in this chat’s round or in building this board. The short round '
                 'changed chapters 24 and 25 only, and every approved export, A01 to A43, stayed byte for byte.'),
        'rec': 'Nothing to answer.',
        'why': 'The engineer’s run orders proved the approved files unchanged.',
        'see': 'x-b3',
    },
    {
        'id': 'C1', 'grp': 'C', 'title': 'Low and information-only items, each with its default',
        'codes': 'CD-S11, 15b-EV-1, ED15b-2, 15b-MS-2, ER15b-4, ST-6, EP15-4',
        'what': None,
        'rec': 'Each line’s default.',
        'why': 'None of these changes what a reader meets today, and each default says when it is done.',
        'see': 'x-c1',
        'lines': [
            ('CD-S11', 'The reader’s pacing strip stays one row of eleven views on a phone, where the specs ask rows of three.', 'Phase 5’s finishing pass.'),
            ('15b-EV-1', 'A data file’s note, which no page prints, says two states changed type by law; only New Mexico did.', 'At the file’s next write.'),
            ('ED15b-2', '“The black plate” and “if the plates shift” use a printer’s word with no gloss in two rules.', 'If a later review asks.'),
            ('15b-MS-2', 'With text alone zoomed to 200 percent, the shell’s contents rail clips its words and a rule’s number meets its headline.', 'The next shell change.'),
            ('ER15b-4', 'The atlas style’s line rules may reach other kit plates’ line elements on the page.', 'A check at Phase 5; any fix on your word.'),
            ('ST-6', 'The invented hearing’s dates do not follow the General Court’s real calendar.', 'A known limit, the sheet labeled as it is.'),
            ('EP15-4', 'The slide file embeds its fonts only when saved from PowerPoint.', 'Phase 5.'),
        ],
    },
]


# ================================================================ inputs

def run(cmd, **kw):
    return subprocess.run(cmd, cwd=ROOT, capture_output=True, text=True, **kw)


def newest(pattern):
    xs = sorted(ENG.glob(pattern), key=lambda p: p.stat().st_mtime)
    return xs[-1] if xs else None


def load_inputs():
    I = {}
    I['manifest'] = json.loads(MANIFEST.read_text())
    I['now'] = json.loads(NOW_REPORT.read_text())
    I['s15b'] = json.loads((HO / '20261205_Chat-15b-CD-Scores.json').read_text())
    I['s15c'] = json.loads((HO / '20261205_Chat-15c-CD-Scores.json').read_text())
    I['readme'] = (ROOT / 'work/build/app-kit/README.md').read_text()
    I['inks'] = json.loads((ROOT / 'work/build/app-kit/color/20261205_Print-Inks.json').read_text())
    I['preflight'] = json.loads((ROOT / 'work/build/app-kit/color/20261205_Preflight-Summary.json').read_text())
    I['facts'] = {}
    for a in ('a44', 'a45', 'a46', 'a47', 'a48', 'a49'):
        f = newest(f'*/out/{a}/facts.json')
        I['facts'][a] = (json.loads(f.read_text()), f) if f else (None, None)
    r = run(['python3', '-I', '-c', 'import sys, json; sys.path.insert(0, "work/build/scripts/phase-4"); '
             'import phase4_ch24_words as W; print(json.dumps(W.R["24.12"]["lengths"], ensure_ascii=False))'])
    I['lengths'] = json.loads(r.stdout) if r.returncode == 0 else None
    r = run(['python3', '-I', 'work/build/app-kit/check-dimensions.py'])
    I['dims'] = {}
    for line in r.stdout.splitlines():
        m = re.match(r'^(PASS with waiver|PASS|FAIL)\s+(\S+)\s+\[([^\]]+)\]\s+(.*)$', line.strip())
        if m:
            I['dims'][m.group(2)] = (m.group(1), m.group(3), m.group(4).strip())
    tail = [ln for ln in r.stdout.splitlines() if re.match(r'^\d+ of \d+ exports pass', ln.strip())]
    I['dims_summary'] = tail[-1].strip() if tail else 'no summary line'
    caps = CAPS / 'caps.json'
    I['caps'] = json.loads(caps.read_text()) if caps.exists() else {}
    return I


I = {}


PLATE_OF = [(r'Research-Brief-01-Page-(\d\d)-Proof', 'a44', lambda m: f'p{m.group(1)}'),
            (r'Explainer-Open-Primaries-Front', 'a45', 'front'), (r'Explainer-Open-Primaries-Back', 'a45', 'back'),
            (r'Letterhead-Letter-Proof', 'a46', 'letter'), (r'Slides-.*-1-Cover', 'a47', 'cover'),
            (r'Slides-.*-2-Content', 'a47', 'content'), (r'Slides-.*-3-Data', 'a47', 'data'),
            (r'Poster-Hearing-Workshop-Poster-Proof', 'a48', 'poster'), (r'Table-Tent-Sign-In-Flat', 'a49', 'flat'),
            (r'Table-Tent-Sign-In-Standing', 'a49', 'standing')]
PLATES = {}


def export_alt(file):
    """A file's alt: the manifest's, else its view's alt in the kit's plate (the words the guide's frame carries)."""
    for x in I['manifest']['files']:
        if x['file'] == file:
            a = x.get('alt') or (x.get('meta') or {}).get('alt')
            if a:
                return a
    for pat, pid, key in PLATE_OF:
        m = re.search(pat, file)
        if m:
            if pid not in PLATES:
                PLATES[pid] = json.loads((ROOT / f'work/build/app-kit/plates/{pid}.json').read_text())
            k = key(m) if callable(key) else key
            for v in PLATES[pid]['views']:
                if v['key'] == k and v.get('alt'):
                    return v['alt']
    return None


def dims_line(file):
    d = I['dims'].get(file)
    if not d:
        return '<span class="note">Not in check-dimensions.py’s report.</span>'
    verdict, row, measured = d
    return f'<span class="note">check-dimensions.py: {e(verdict)}, {e(measured)}.</span>'


# ================================================================ pictures

SAVED = {}
REGIONS = {}
SLOTS_OPEN = []


def save_webp(src, name, crop=None, scale=None):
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
    im.save(IMG / fn, 'WEBP', lossless=True, quality=80, method=4, exact=True)
    SAVED[key] = (fn, im.width, im.height)
    return SAVED[key]


COL = 1440


def fig(fn, css_w, css_h, alt, cap, cls='', link=True):
    img = f'<img src="img/{fn}" width="{css_w}" height="{css_h}" loading="lazy" decoding="async" alt="{e(alt)}">'
    if link:
        img = f'<a class="imglink" href="img/{fn}" target="_blank" rel="noopener">{img}<span class="vh"> (opens the picture alone)</span></a>'
    return f'<figure class="pic {cls}">{img}<figcaption>{cap}</figcaption></figure>'


def wide_fig(fn, w, h, alt, cap, short):
    REGIONS[short] = REGIONS.get(short, 0) + 1
    again = f', {num(REGIONS[short])}' if REGIONS[short] > 1 else ''
    return (f'<figure class="pic widefile"><div class="scrollbox" tabindex="0" role="region" aria-label="{e(short)}{again}, '
            f'{n(w)} by {n(h)} px at true size; scroll sideways to see all of it"><img src="img/{fn}" width="{w}" height="{h}" '
            f'loading="lazy" decoding="async" alt="{e(alt)}"></div><figcaption>{cap} <span class="note">At true size in a box '
            'that scrolls sideways.</span></figcaption></figure>')


PAIRS = {}


def pair(*figs, name='The original and the proposal'):
    PAIRS[name] = PAIRS.get(name, 0) + 1
    nm = name + (f', {num(PAIRS[name])}' if PAIRS[name] > 1 else '')
    return (f'<div class="pairs" tabindex="0" role="region" aria-label="{e(nm)}, side by side; scroll sideways to see all '
            f'of them">' + ''.join(figs) + '</div>')


def labels(*ls):
    return ''.join(f'<span class="label">{e(x)}</span><span class="vh">. </span>' for x in ls)


def slot(text):
    SLOTS_OPEN.append('picture')
    return f'<div class="slot" role="note"><p class="slot-k">To come</p><p>{text}</p></div>'


def row(*figs, cls='cmp'):
    return f'<div class="{cls}">' + ''.join(figs) + '</div>'


def stem(file):
    return re.sub(r'^\d{8}_', '', Path(file).stem)


def proof(file, cap='', alt=None, dpr=2, tag=None, crop=None, name=None, scale_note=None, before=False, short=None):
    """An export (or a crop of one) drawn at true size: a 2x proof shows at half its pixels."""
    src = (BEFORE_EXP if before else EXP) / file
    if not src.exists():
        return slot(f'The file {e(file)} is not in {"the before tree" if before else "the exports folder"}.')
    fn, pw, ph = save_webp(src, name or (stem(file) + ('-Before' if before else '')), crop=crop)
    w, h = round(pw / dpr), round(ph / dpr)
    a = alt or export_alt(file) or f'The file {file}.'
    c = labels(*(tag or [])) + (f'<span class="fname">{e(file)}</span>. ' if not crop else '') + cap
    if not crop and not before:
        c += ' ' + dims_line(file)
    if w > COL:
        return wide_fig(fn, w, h, a, c, short or stem(file))
    return fig(fn, w, h, a, c)


def scaled(src, name, k, alt, cap):
    """A file shown at a stated fraction of true size (its pixels at 1x CSS of its own width times k)."""
    fn, pw, ph = save_webp(src, name)
    return fig(fn, round(pw * k), round(ph * k), alt, cap)


def cap_fig(key, name, alt, cap, dpr=1, tag=None):
    p = CAPS / f'{key}.png'
    if not p.exists():
        return slot(f'The capture {e(key)} has not been made yet (the browser form, on the gate’s words).')
    fn, pw, ph = save_webp(p, name)
    w, h = round(pw / dpr), round(ph / dpr)
    c = labels(*(tag or [])) + cap
    if w > COL:
        return wide_fig(fn, w, h, alt, c, name)
    return fig(fn, w, h, alt, c)


# ================================================================ group A: the decisions

def scores_counts():
    items = I['s15b']['items']
    ok = lambda s: s and all(v >= 4 for v in s.values())
    first = sum(1 for x in items if x.get('ready'))
    resc = sum(1 for x in items if ok((x.get('rescore') or {}).get('scores')))
    final = sum(1 for x in items if ok(((x.get('second_look') or {}).get('scores')) or (x.get('rescore') or {}).get('scores')))
    look = I['s15c']['items']
    lk = [((x.get('third_look') or {}).get('scores')) or ((x.get('second_look') or {}).get('scores')) or x['scores'] for x in look]
    return len(items), first, resc, final, len(look), sum(1 for s in lk if ok(s))


def sec_decisions():
    tot, first, resc, final, nlook, look_ok = scores_counts()
    a1 = next(d for d in DECISIONS if d['id'] == 'A1')
    a1['what'] = (f'Chapter 24, Reports, sets Research brief 01 in twenty pages, the reader that turns them at 1,440 and 390 '
                  'px, and the rules a producer follows for a brief of 4 to 24 pages. Chapter 25, Print and presentation, '
                  'sets a one-page explainer printed on both sides, a letterhead, three slides, an event poster and a table '
                  f'tent. The creative director scored {tot} items on six criteria: {first} passed at the first pass, '
                  f'{resc} after the fix pass and {final} after the second look. This chat’s look scored the {num(nlook)} '
                  'items its short round changed, and after its second pass and the opener’s fix '
                  + (f'all {num(nlook)} pass' if look_ok == nlook else f'{num(look_ok)} of {num(nlook)} pass') + ' on every criterion.')
    plain_ = [d['id'] for d in DECISIONS if not d.get('byname') and not d.get('info')]
    named = [d['id'] for d in DECISIONS if d.get('byname')]
    reply = say('W3', f'Board 3: items {listed(plain_)} as recommended; and by name, items {listed(named)} as recommended.')
    out = []
    for g, gname, gid in GROUPS:
        items = []
        for d in [x for x in DECISIONS if x['grp'] == g]:
            lines = ''
            if d.get('lines'):
                lines = ('<table class="stack defaults"><thead><tr><th scope="col">Code</th><th scope="col">What it is</th>'
                         '<th scope="col">Default</th></tr></thead><tbody>' + ''.join(
                             f'<tr><th scope="row">{e(c)}</th><td data-k="What it is">{e(wt)}</td><td data-k="Default">{e(df)}</td></tr>'
                             for c, wt, df in d['lines']) + '</tbody></table>')
            what = f'<p>{e(d["what"])}</p>' if d['what'] else ''
            if EDITOR.get(d['id'] + '_check'):   # the editor's paragraph on the four-width guide check (08:45 UTC)
                what += f'<p>{e(EDITOR[d["id"] + "_check"])}</p>'
            badge = f'<p><span class="label">{e(d["byname"])}</span></p>' if d.get('byname') else ''
            if d.get('info'):
                badge = '<p><span class="label">Information, no answer asked</span></p>'
            items.append(
                f'<li class="dec" id="d-{d["id"].lower()}"><div class="dec-n" aria-hidden="true">{d["id"]}</div><div class="dec-b">'
                f'<h4 class="dec-h"><span class="vh">Item {d["id"]}: </span>{e(d["title"])}</h4><p class="code">{e(d["codes"])}</p>'
                + badge + what + lines +
                f'<p class="rec"><strong>The studio recommends:</strong> {e(say(d["id"] + "_rec", d["rec"]))}</p>'
                f'<p class="why">{e(say(d["id"] + "_why", d["why"]))}</p>'
                f'<p class="seelink"><a href="#{d["see"]}">See item {d["id"]}’s pictures and figures</a></p></div></li>')
        intro = {
            'A': 'Your answer approves chapters 24 and 25 and settles the questions they leave open.',
            'B': ('Items B1 and B2 change work you have already approved, the guide’s fonts and the kit’s alt check, so each needs '
                  'your answer by name and the reply line names them. Item B3 asks nothing.'),
            'C': 'One item with a default on each line; none changes what a reader meets today.',
        }[g]
        out.append(f'<section class="grp" aria-labelledby="h-{gid}"><h3 id="h-{gid}" class="grp-h">Group {g}: {e(gname)}</h3>'
                   f'<p>{e(intro)}</p><ol class="decs">{"".join(items)}</ol></section>')
    return (
        '<section aria-labelledby="h-decide" id="decide"><h2 id="h-decide">What you decide</h2>'
        f'<p>{num(len(DECISIONS)).capitalize()} items in three groups (DR-368): chapters 24 and 25 first, then the settled work they touch, '
        'then the low items gathered into one. Each gives its register codes, the facts, the studio’s recommendation and its '
        'reason; its pictures sit further down, with the original beside the proposal where something would change. Every '
        'proposal picture is a studio sketch: no file in the guide or the kit has changed. A1’s pictures, every page and '
        'piece at true size or a stated scale, come last as the board’s reference.</p>'
        + ''.join(out) +
        '<div class="reply" id="reply"><p class="reply-k">One reply that takes every recommendation</p>'
        f'<p class="reply-t">“{e(reply)}”</p>'
        f'<p class="note">Items {listed(named)} need your answer by name: A2 because you asked to see the print values by '
        'name (DR-356), B1 and B2 because they change approved work. A5 and B3 ask nothing.</p>'
        '<p class="note">To answer an item another way, name it and your answer, as in “A3: keep the placeholder”.</p></div></section>')


# ================================================================ the items' pictures

def sec_a2():
    inks = I['inks']['inks']
    by_tok = {t: (hx, v) for hx, v in inks.items() for t in v['tokens']}
    rows_ = []
    names = [('Newsprint', 'oa.color.palette.newsprint', 'A light ink flooded on white uncoated stock, the ground of every light page'),
             ('Charcoal', 'oa.color.palette.charcoal', 'Floods in four inks; type, rules and keylines of 1 pt or less from the black plate alone, overprinting'),
             ('Pillar Red', 'oa.color.palette.pillarRed', 'One solid build, never a tint, with its Charcoal keyline on Newsprint'),
             ('Prussian', 'oa.color.palette.prussian', 'Part two’s opener and charts; slides keep their screen value'),
             ('Stone', 'oa.color.palette.stone', 'Hairlines and the lockmark’s links'),
             ('Verdigris', 'oa.color.palette.verdigris', 'Not used in chapters 24 and 25'),
             ('White', 'oa.color.palette.white', 'The paper itself; the letterhead prints on it bare')]
    sim = simulate([by_tok[t][1]['cmyk'] for _, t, _ in names if t in by_tok])
    for i, (nm, tok, use) in enumerate(names):
        hx, v = by_tok.get(tok, ('#FFFFFF', {'cmyk': [0, 0, 0, 0], 'total_ink': 0}))
        c, m, y, k = v['cmyk']
        sh = sim[i] if sim else None
        sw = (f'<span class="sw" style="background:{hx}" role="img" aria-label="Screen color {hx}"></span>'
              + (f'<span class="sw" style="background:{sh}" role="img" aria-label="The print value simulated on this screen, {sh}"></span>' if sh else ''))
        rows_.append(f'<tr><th scope="row">{e(nm)}<span class="iname">{e(tok)}</span></th><td data-k="Screen">{hx}</td>'
                     f'<td data-k="Print, to be proofed">C{c} M{m} Y{y} K{k}</td><td class="num" data-k="Total ink">{v["total_ink"]}%</td>'
                     f'<td data-k="Swatches">{sw}</td><td data-k="In print">{e(use)}</td></tr>')
    return ('<section class="xitem" id="x-a2" aria-labelledby="h-x-a2"><h3 id="h-x-a2">A2: the print values</h3>'
            '<p class="code">DR-356; DD15a-5.2; work/build/app-kit/color/20261205_Print-Inks.json</p>'
            '<p>Each value in CMYK percent, from GRACoL 2013 for white uncoated stock, relative colorimetric with black point '
            'compensation; total ink is the sum of the four. Each pair of swatches is a screen picture: the left the screen '
            'color, the right the print value turned back to screen through the same profile, on the paper’s white. Neither '
            'is a proof.</p>'
            '<div class="tablewrap"><table class="stack inks"><thead><tr><th scope="col">Color</th><th scope="col">Screen</th>'
            '<th scope="col">Print, to be proofed</th><th scope="col" class="num">Total ink</th><th scope="col">Swatches</th>'
            '<th scope="col">In print</th></tr></thead><tbody>' + ''.join(rows_) + '</tbody></table></div>'
            '<p class="note">Charcoal’s four-ink build totals 261 percent, under the 280 percent the press check allows; its type '
            'prints from the black plate alone. The full table of chart tints sits in chapter 25’s Rule 25.2.</p></section>')


def simulate(cmyks):
    """The print values back to sRGB through the GRACoL profile (relative colorimetric), as screen pictures."""
    try:
        from PIL import ImageCms
        src = ImageCms.getOpenProfile(str(ICC))
        dst = ImageCms.createProfile('sRGB')
        t = ImageCms.buildTransform(src, dst, 'CMYK', 'RGB', renderingIntent=ImageCms.Intent.RELATIVE_COLORIMETRIC)
        out = []
        for c, m, y, k in cmyks:
            im = Image.new('CMYK', (1, 1), tuple(round(v * 2.55) for v in (c, m, y, k)))
            r, g, b = ImageCms.applyTransform(im, t).getpixel((0, 0))
            out.append(f'#{r:02X}{g:02X}{b:02X}')
        return out
    except Exception:
        return None


def sec_a3():
    today = EXP / '20261205_Poster-Hearing-Workshop-Poster-Proof-2304x3456.png'
    sk = KIT / 'nophoto/exp/20261205_Poster-Hearing-Workshop-Poster-Proof-2304x3456.png'
    k = 1 / 4
    left = scaled(today, 'A3-Poster-Today-Quarter', k, export_alt(today.name) or 'Today’s poster.',
                  labels('Today, A48') + 'The poster with its labeled photograph placeholder, at a quarter of true size (24 by 36 in at 96 px to the inch is 2,304 by 3,456 px).')
    if sk.exists():
        right = scaled(sk, 'A3-Poster-No-Photograph-Quarter', k,
                       ('The same poster with no photograph: the headline The hearing & the vote. at 288 pt across the top, the '
                        'line on what the workshop is under it, a pause, then the date Thursday, November 5, the time 6:30 to 8 '
                        'p.m., free, Wrenfield Public Library, Meeting Room, Bring a question, the three agenda items and the '
                        'card to save a seat, each invented item labeled Illustrative.'),
                       labels('Proposal, studio sketch') + 'No photograph: the headline at the sign scale’s 288 pt, at a quarter of true size. ' + SKETCH)
        crop_t = save_webp(today, 'A3-Poster-Today-Top', crop=(0, 0, 2304, 1600))
        crop_s = save_webp(sk, 'A3-Poster-No-Photograph-Top', crop=(0, 0, 2304, 1600))
        truesize = pair(fig(crop_t[0], crop_t[1], crop_t[2], 'The top of today’s poster at true size: masthead, kicker, the headline at 192 pt, the line under it and the placeholder’s upper part.',
                            labels('Today') + 'The top 1,600 px of the poster at true size.'),
                        fig(crop_s[0], crop_s[1], crop_s[2], 'The top of the sketch at true size: masthead, kicker, the headline at 288 pt and the line under it, then open Newsprint.',
                            labels('Proposal, studio sketch') + 'The same 1,600 px at true size. ' + SKETCH),
                        name='The poster’s top today and with no photograph, at true size')
    else:
        right = slot('The poster with no photograph, from the scratch kit.')
        truesize = ''
    return ('<section class="xitem" id="x-a3" aria-labelledby="h-x-a3"><h3 id="h-x-a3">A3: the poster with and without a photograph</h3>'
            '<p class="code">15b-CR-1; DD15a-4.4’s form with no photograph</p>'
            '<p>Both drawn by the kit at the same scale. The sketch patches only the scratch copy of the poster’s renderer: '
            'the headline in the scale’s 288 pt style on 528 and 816 pt, the line under it on 960 and 1,032, the frame gone; '
            'everything from the date down is today’s.</p>'
            + row(left, right) + truesize + '</section>')


def sec_a4():
    today = EXP / '20261205_Poster-Hearing-Workshop-Poster-Proof-2304x3456.png'
    sk = KIT / 'inter700/exp/20261205_Poster-Hearing-Workshop-Poster-Proof-2304x3456.png'
    if not sk.exists():
        return ('<section class="xitem" id="x-a4" aria-labelledby="h-x-a4"><h3 id="h-x-a4">A4: the headline two ways</h3>'
                + slot('The headline in Inter 700, from the scratch kit.') + '</section>')
    box = (0, 330, 2304, 900)   # the headline's two lines and the line under it, 1x px of the 24 by 36 in sheet
    t = save_webp(today, 'A4-Headline-Today', crop=box)
    s = save_webp(sk, 'A4-Headline-Inter-700', crop=box)
    k = 1 / 8
    far = row(scaled(today, 'A4-Poster-Today-Eighth', k, 'Today’s poster at one eighth of true size, its headline in Inter Tight 800.',
                     labels('Today') + 'Inter Tight 800 at chapter 06’s spacing, the whole poster at one eighth of true size.'),
              scaled(sk, 'A4-Poster-Inter-700-Eighth', k, 'The same poster at one eighth of true size with its headline in Inter 700 at +0.03 em.',
                     labels('Proposal, studio sketch') + 'Inter 700 at +0.03 em, at one eighth of true size. ' + SKETCH))
    return ('<section class="xitem" id="x-a4" aria-labelledby="h-x-a4"><h3 id="h-x-a4">A4: the headline two ways</h3>'
            '<p class="code">15a-DD-1; 15a-AL-7</p>'
            '<p>At true size, a band of the poster 2,304 px wide holding the headline’s two lines: today’s Inter Tight 800 at '
            '−0.03 em, then the sketch in Inter 700 at +0.03 em, the date’s setting, at the same 192 pt. Then both posters at '
            'one eighth of true size: on a screen about 2 ft away, about as each looks from 16 ft (an estimate, not measured).</p>'
            '<table class="narrow"><thead><tr><th scope="col">Measure (15a-AL-7, the accessibility reader)</th><th scope="col">Headline today</th>'
            '<th scope="col">Date, time and place</th><th scope="col">Benchmark</th></tr></thead><tbody>'
            '<tr><th scope="row">Space between letters, share of letter height</th><td>0 to 15 percent</td><td>11.0 to 24.4 percent</td><td>10 to 35 percent</td></tr>'
            '<tr><th scope="row">Stroke, share of letter height</th><td>24.1 percent</td><td>20.5 percent</td><td>10 to 30 percent</td></tr>'
            '<tr><th scope="row">Capital height</th><td>1.94 in, about 16.5 ft</td><td>0.97 and 0.65 in</td><td>5/8 in under 6 ft</td></tr>'
            '</tbody></table>'
            + wide_fig(t[0], t[1], t[2], 'Today’s headline at true size: The hearing & the vote. in Inter Tight 800, its letters set close.',
                       labels('Today') + 'Inter Tight 800 at −0.03 em, 192 pt.', 'Today’s headline')
            + wide_fig(s[0], s[1], s[2], 'The headline at true size in Inter 700 at +0.03 em: The hearing & the vote., its letters set apart.',
                       labels('Proposal, studio sketch') + 'Inter 700 at +0.03 em, 192 pt. ' + SKETCH, 'The headline in Inter 700')
            + far + '</section>')


def sec_a5():
    a = ROUTE / '20261205_Explainer-Library-Hours-Contact-Sheet.png'
    b = ROUTE / '20261205_Slide-Library-Hours-Contact-Sheet.png'
    figs = []
    if a.exists():
        fn, w, h = save_webp(a, 'A5-Producer-Explainer')
        figs.append(fig(fn, w, h, ('A producer’s explainer on the invented Wrenfield Public Library’s hours, front and back at half '
                                   'size, each face with its one Illustrative label.'), 'A91, the producer’s explainer, both faces at half size (the engineer’s contact sheet).'))
    if b.exists():
        fn, w, h = save_webp(b, 'A5-Producer-Slide')
        figs.append(fig(fn, w, h, ('A producer’s content slide on the same invented library, beside LibreOffice’s drawing of its '
                                   'slide file, both at half size.'), 'A92, the producer’s slide beside its slide file as LibreOffice draws it, at half size.'))
    return ('<section class="xitem" id="x-a5" aria-labelledby="h-x-a5"><h3 id="h-x-a5">A5: the producer route</h3>'
            '<p class="code">DR-418; work/handoffs/phase-4/chat-15c-producer-route/</p>'
            '<p>Built from the README alone into scratch: both pass the line check, the foot zone and the stand-in checks; '
            'both reading files pass veraPDF’s PDF/UA-1; the explainer’s press file embeds only TrueType faces with no '
            'preflight fault; check-dimensions.py passes 7 of 7 files. A44 to A49 drew byte for byte the same before and '
            'after the change (the engineer’s log).</p>' + row(*figs) + '</section>')


def sec_b1():
    figs = [cap_fig('b1-shell-today', 'B1-Shell-Pillars-Today', 'The shell’s pillar row today, Explain, Track, Connect, Act, its arrows drawn in a system face.',
                    labels('Today') + 'The shell’s pillar row on the page of record, at true size.'),
            cap_fig('b1-shell-inter', 'B1-Shell-Pillars-Inter', 'The same pillar row with Inter’s own arrows.',
                    labels('Proposal, studio sketch') + 'The same row with Inter’s arrows, at true size. ' + SKETCH),
            cap_fig('b1-shell-today-8x', 'B1-Shell-Arrow-Today-8x', 'One arrow of today’s pillar row at eight times, a system face’s arrow beside Inter’s letters.',
                    labels('Today') + 'One arrow and its neighbours at 8x.', dpr=1),
            cap_fig('b1-shell-inter-8x', 'B1-Shell-Arrow-Inter-8x', 'One arrow with Inter’s glyph at eight times.',
                    labels('Proposal, studio sketch') + 'The same at 8x with Inter’s arrow. ' + SKETCH, dpr=1)]
    # page 20 (M2): today's proof, and the kit's own page 20 drawn at the proof's 2x with Inter's arrows on its separators
    # (caps/p20-inter.png; caps/p20-today.png from the same page matches the proof pixel for pixel)
    p20 = EXP / '20261205_Research-Brief-01-Page-20-Proof-1632x2112.png'
    p20s = CAPS / 'p20-inter.png'
    crop, crop8 = (70, 1840, 760, 1920), (220, 1860, 330, 1900)
    t1 = save_webp(p20, 'B1-Page-20-Pillars-Today', crop=crop)
    t8 = save_webp(p20, 'B1-Page-20-Pillars-Today-8x', crop=crop8, scale=4)
    p20_today = fig(t1[0], t1[1] // 2, t1[2] // 2, 'Page 20’s pillar line on Charcoal today: EXPLAIN, TRACK, CONNECT, ACT with small arrows between.',
                    labels('Today') + 'Page 20’s pillar line from its proof, at true size.')
    p20_today8 = fig(t8[0], t8[1] // 2, t8[2] // 2, 'An arrow of page 20’s pillar line at eight times today, thin and short beside the capitals.',
                     labels('Today') + 'One arrow of page 20 at 8x.')
    if p20s.exists():
        s1 = save_webp(p20s, 'B1-Page-20-Pillars-Inter', crop=crop)
        s8 = save_webp(p20s, 'B1-Page-20-Pillars-Inter-8x', crop=crop8, scale=4)
        p20_inter = fig(s1[0], s1[1] // 2, s1[2] // 2, 'Page 20’s pillar line with Inter’s arrows: EXPLAIN, TRACK, CONNECT, ACT, the arrows drawn in our face.',
                        labels('Proposal, studio sketch') + 'The same line with Inter’s arrows, at true size. ' + SKETCH)
        p20_inter8 = fig(s8[0], s8[1] // 2, s8[2] // 2, 'An arrow of page 20’s pillar line at eight times with Inter’s glyph, its stroke the weight of the capitals around it.',
                         labels('Proposal, studio sketch') + 'The same arrow at 8x with Inter’s glyph. ' + SKETCH)
    else:
        p20_inter = p20_inter8 = slot('Page 20 with Inter’s arrows (the browser form, on the gate’s words).')
    return ('<section class="xitem" id="x-b1" aria-labelledby="h-x-b1"><h3 id="h-x-b1">B1: the arrow</h3>'
            '<p class="code">BR-S1</p><p>Today’s arrow comes from the reader’s system, so its weight and height follow '
            'that face. The sketch loads Inter’s own arrows for this picture only.</p>'
            + pair(figs[0], figs[1], name='The shell’s pillar row today and with Inter’s arrow')
            + pair(figs[2], figs[3], name='One arrow at 8x today and with Inter’s')
            + '<p>Page 20, where the arrow sits between tracked capitals on Charcoal: the kit’s own page drawn again with Inter’s '
            'arrows on its separators (the same page drawn without them matches the proof pixel for pixel).</p>'
            + pair(p20_today, p20_inter, name='Page 20’s pillar line today and with Inter’s arrow')
            + pair(p20_today8, p20_inter8, name='Page 20’s arrow at 8x today and with Inter’s') + '</section>')


def sec_b2():
    return ('<section class="xitem" id="x-b2" aria-labelledby="h-x-b2"><h3 id="h-x-b2">B2: what an alt must carry</h3>'
            '<p class="code">15b-MS-1</p><p>Two cases the accessibility reader found, both fixed in chapters 24 and 25 by '
            'their own words: the explainer’s block 03 label read “03 The” in its alt for “03 The bill”, and the back’s alt '
            'lost the second “9” of its counts. The kit passed both, since each word appeared somewhere in the alt.</p></section>')


def sec_b3():
    return ('<section class="xitem" id="x-b3" aria-labelledby="h-x-b3"><h3 id="h-x-b3">B3: approved work</h3>'
            '<p>The engineer’s run orders compared all 150 approved exports, A01 to A43, byte for byte with the files before '
            'this chat, and kit.css with its approved bytes; nothing moved.</p></section>')


def sec_items():
    return (sec_a2() + sec_a3() + sec_a4() + sec_a5() + sec_b1() + sec_b2() + sec_b3()
            + '<section class="xitem" id="x-c1" aria-labelledby="h-x-c1"><h3 id="h-x-c1">C1: the low items</h3>'
            '<p>Their codes, what each is and its default sit in item C1 above; each is in the register’s chat 15b section.</p></section>')


# ================================================================ information

PRESS_NAMES = {'A44': 'Research brief 01', 'A45': 'Explainer', 'A46': 'Letterhead', 'A48': 'Poster', 'A49': 'Table tent'}   # the editor's, 07:59 UTC


def sec_info():
    parts = []
    # DR-417, block 01 before and after
    f = '20261205_Explainer-Open-Primaries-Front-Proof-1632x2112.png'
    crop = (120, 515, 600, 1050)
    parts.append('<h3 id="i-dr417">DR-417 as applied</h3><p>Block 01 of the explainer’s front before this chat and now, at true '
                 'size: the Question 3 line names Congress and state office, and the first sentence lost “unenrolled” to keep '
                 'ten lines.</p>'
                 + pair(proof(f, 'Block 01 before, DR-414’s wording.', alt='Block 01 before: In Massachusetts, a party’s members vote only in its primary, and an unenrolled voter, in no party, chooses one party’s ballot. On November 3, 2026, voters rejected Question 3, which would have put every candidate on one primary ballot, 61 to 39 percent.',
                              crop=crop, name='DR417-Block-01-Before', tag=['Before'], before=True),
                        proof(f, 'Block 01 now, DR-417’s wording.', alt='Block 01 now: In Massachusetts, a party’s members vote only in its primary, and a voter in no party chooses one party’s ballot. On November 3, 2026, voters rejected Question 3, which would have put every candidate for Congress and state office on one primary ballot, 61 to 39 percent.',
                              crop=crop, name='DR417-Block-01-Now', tag=['Now']),
                        name='Block 01 before and after DR-417'))
    # DR-409 and DR-416: shares
    fa, src = I['facts']['a44']
    if fa and fa.get('rule_05_1'):
        R = fa['rule_05_1']
        sp = ''.join(f'<tr><th scope="row">Pages {x["pages"][0]} and {x["pages"][1]}</th><td class="num">{x["newsprint"]}</td>'
                     f'<td class="num">{x["charcoal"]}</td><td class="num">{x["prussian"]}</td><td class="num">{x["red"]}</td></tr>' for x in R['spreads'])
        cov, bk = R['cover'], R['booklet']
        parts.append('<h3 id="i-shares">Rule 05.1 in print, as measured (DR-409 and DR-416)</h3>'
                     f'<p>Measured on the build of record’s proofs, in percent of each view’s pixels. The cover holds {cov["newsprint"]} '
                     f'percent Newsprint, {"no dark panel" if not cov["panels"] else num(cov["panels"]) + " dark panels"} and {cov["red"]} '
                     'percent red. Each part holds one dark page: '
                     + listed([f'page {p["dark"][0]} in part {num(p["part"])}' for p in R['parts']]) +
                     f'. The booklet together holds {bk["newsprint"]} percent Newsprint, {bk["charcoal"]} percent Charcoal, '
                     f'{bk["prussian"]} percent Prussian and {bk["red"]} percent red, inside the 60 to 85 percent of Newsprint '
                     'DR-409 sets.</p>'
                     '<table class="narrow"><thead><tr><th scope="col">Spread</th><th scope="col" class="num">Newsprint</th>'
                     '<th scope="col" class="num">Charcoal</th><th scope="col" class="num">Prussian</th><th scope="col" class="num">Red</th></tr></thead>'
                     f'<tbody>{sp}</tbody></table>')
        pieces = []
        for a, name in (('a45', 'Explainer'), ('a46', 'Letterhead'), ('a47', 'Slides'), ('a48', 'Poster'), ('a49', 'Table tent')):
            fx, _ = I['facts'][a]
            sh = (fx or {}).get('shares')
            if isinstance(sh, dict):
                for k_, v in sh.items():
                    if isinstance(v, dict) and 'newsprint' in v:
                        pieces.append(f'<tr><th scope="row">{e(name)}, {e(str(k_))}</th><td class="num">{v.get("newsprint")}</td>'
                                      f'<td class="num">{v.get("red", "")}</td><td class="num">{v.get("panels", "")}</td></tr>')
        if pieces:
            parts.append('<p>Chapter 25’s pieces under DR-416, each view measured and reported, never failed for its Newsprint, in '
                         'percent. The letterhead prints on bare white stock, so it holds no Newsprint; the cover slide on Prussian '
                         'is its deck’s one dark panel; the explainer’s grid view is the guide’s own Rule 25.1 plate.</p>'
                         '<table class="narrow"><thead><tr><th scope="col">Piece and view</th><th scope="col" class="num">Newsprint</th>'
                         '<th scope="col" class="num">Red</th><th scope="col" class="num">Dark panels</th></tr></thead><tbody>'
                         + ''.join(pieces) + '</tbody></table>')
    else:
        parts.append('<h3 id="i-shares">Rule 05.1 in print (DR-409)</h3>' + slot('The shares from A44’s facts.'))
    # Rule 24.12's lengths as page plans
    L = I['lengths']
    if L and L.get('rows'):
        parts.append('<h3 id="i-lengths">Rule 24.12’s lengths as page plans</h3><p>Each length a multiple of four, each closing on '
                     'the back cover on Charcoal with the locked lines.</p><table class="stack"><thead><tr>'
                     + ''.join(f'<th scope="col">{e(h)}</th>' for h in L['head']) + '</tr></thead><tbody>'
                     + ''.join(f'<tr><th scope="row">{e(r[0])}</th>' + ''.join(f'<td data-k="{e(L["head"][i + 1])}">{e(c)}</td>' for i, c in enumerate(r[1:])) + '</tr>' for r in L['rows'])
                     + '</tbody></table>')
    # the press readings and the five rows waiting on a printed proof (DR-412)
    P = I['preflight']
    pr = ''
    for r_ in P.get('rows', []):
        ink = r_[4]
        if ink:
            pr += (f'<tr><th scope="row">{e(PRESS_NAMES.get(r_[0], r_[0]))}</th><td class="num">{ink["tac_max"]}</td><td class="num">{ink.get("tac_max_page") or ""}</td>'
                   f'<td class="num">{ink.get("black_plate_overprinting", "")}</td><td>{"Passes" if ink.get("passes") else "Fails"}</td></tr>')
    p8 = BB / 'press/page-08.png'
    p14 = BB / 'press/page-14.png'
    sim = ''
    if p8.exists() and p14.exists():
        a8 = save_webp(p8, 'Press-Simulated-Page-08')
        a14 = save_webp(p14, 'Press-Simulated-Page-14')
        sim = pair(fig(a8[0], a8[1] // 2, a8[2] // 2, 'Page 8, part two’s opener on Prussian, as the press file prints through the uncoated profile, simulated on screen.',
                       labels('Simulated, not a proof') + 'Page 8 from the press file through GRACoL 2013 uncoated, overprint simulated, at true size.'),
                   fig(a14[0], a14[1] // 2, a14[2] // 2, 'Page 14, part three’s opener on Charcoal, the same simulation.',
                       labels('Simulated, not a proof') + 'Page 14 the same way.'),
                   name='Pages 8 and 14 as the press file prints, simulated')
    else:
        sim = slot('Pages 8 and 14 rendered from the press file through the profile (the --press form).')
    parts.append('<h3 id="i-press">The press readings, simulated, and five rows that wait on a printed proof (DR-412)</h3>'
                 '<p>Each press file’s darkest point, read on its separations at 150 dpi with overprint simulated, against the '
                 '280 percent limit; and how many marks in black alone print over the inks under them.</p>'
                 '<table class="narrow"><thead><tr><th scope="col">Piece</th><th scope="col" class="num">Highest total ink, percent</th>'
                 '<th scope="col" class="num">On page</th><th scope="col" class="num">Black-only marks printed over</th><th scope="col">Press check</th></tr></thead>'
                 f'<tbody>{pr}</tbody></table>' + sim +
                 '<table class="stack"><thead><tr><th scope="col">Row</th><th scope="col">What only a printed proof can answer</th></tr></thead><tbody>'
                 '<tr><th scope="row">15a-DD-2</th><td data-k="Question">The light fill on pages 6 and 11 prints at about 1.68 to 1 on the Newsprint ink; each bar carries its value.</td></tr>'
                 '<tr><th scope="row">15a-DD-3</th><td data-k="Question">B in signature red on page 20’s Charcoal flood simulates at 2.46 to 1.</td></tr>'
                 '<tr><th scope="row">DD15-6</th><td data-k="Question">Whether the Prussian and Charcoal floods of pages 8 and 14 part clearly on uncoated stock; if not, part two’s opener goes Charcoal.</td></tr>'
                 '<tr><th scope="row">15-DV-4</th><td data-k="Question">Verdigris marks at 2.77 to 1, Charcoal and Prussian as groups, fringes on fine lines and a knocked-out “Yes”, all simulated only.</td></tr>'
                 '<tr><th scope="row">EP15-6</th><td data-k="Question">A printer’s preflight of the press proof, since no PDF/X-4 validator runs here.</td></tr>'
                 '</tbody></table>')
    # Rule 01.9 (DR-415)
    parts.append('<h3 id="i-019">Rule 01.9’s count (DR-415)</h3><p>Rule 01.9 now says pieces made for one event count as one '
                 'example, as a step counts with the post it ends. Chapter 25’s explainer, letterhead, slides, poster and tent '
                 'serve one hearing, so they count as one example; chapter 24’s twenty pages are one brief.</p>')
    # page weight
    W = I['now']['weight']
    ch = W['chapters']
    pj = W['projection']
    parts.append('<h3 id="i-weight">Page weight</h3>'
                 f'<p>The page of record weighs {n(W["bytes"])} bytes. Chapter 24 holds {n(ch["24"]["bytes"])} bytes of its '
                 f'{n(int(ch["24"]["budget"]))} allocation and chapter 25 {n(ch["25"]["bytes"])} of {n(int(ch["25"]["budget"]))}. '
                 f'With chapters 27 and 28 still to build, the projection is {n(pj["projected_bytes"])} bytes, '
                 f'{n(W["limit"] - pj["projected_bytes"])} under the 16 MB limit and past the 15.5 MB line; it is reported, and '
                 'nothing is cut to meet it (DR-271).</p>')
    # version 20
    parts.append('<h3 id="i-v20">Version 20 of the chapters page</h3>'
                 + (f'<p><a href="{e(VERSION_20)}">The chapters page, version 20</a>, with chapters 24 and 25.</p>' if VERSION_20
                    else f'<p>{e(EDITOR["V20_note"])}</p>' if EDITOR.get('V20_note')
                    else slot('The link to version 20, once the main session publishes it.')))
    return ('<section aria-labelledby="h-info" id="info"><h2 id="h-info">For your information, no answer asked</h2>'
            + ''.join(parts) + '</section>')


# ================================================================ A1: the reference

SPREADS = [(1,), (2, 3), (4, 5), (6, 7), (8, 9), (10, 11), (12, 13), (14, 15), (16, 17), (18, 19), (20,)]
V5_OF = {1: 1, 2: 2, 3: 3, 4: 4, 5: 5, 6: 9, 10: 6, 11: 7, 12: 8, 15: 10, 16: 10, 18: 11, 20: 12}
V5_WHAT = {1: 'the cover', 2: 'the reading route', 3: 'the executive summary', 4: 'the dark opener', 5: 'the question',
           6: 'the process', 7: 'the budget', 8: 'the process review', 9: 'the household perspective',
           10: 'questions to carry forward', 11: 'sources and methods', 12: 'the back cover'}


def sec_a1():
    parts = []
    for sp in SPREADS:
        figs = []
        for p in sp:
            f = f'20261205_Research-Brief-01-Page-{p:02d}-Proof-1632x2112.png'
            figs.append(proof(f, f'Page {p} at true size.', tag=['Edition 06']))
        v5s = []
        for p in sp:
            v = V5_OF.get(p)
            if v and v not in v5s:
                v5s.append(v)
        for v in v5s:
            src = V5 / f'20261205_V5-Report-Page-{v:02d}.webp'
            fn, w, h = save_webp(src, f'V5-Report-Page-{v:02d}')
            repl = listed([str(p) for p in sp if V5_OF.get(p) == v])
            figs.append(fig(fn, w, h, f'V5’s research brief, page {v}, {V5_WHAT[v]}.',
                            labels('V5') + f'V5’s page {v}, {V5_WHAT[v]}, which page {repl} replaces; at true size.'))
        new = [str(p) for p in sp if p not in V5_OF]
        note = ((f' Page {new[0]} has no V5 page before it.' if len(new) == 1 else f' Pages {listed(new)} have no V5 page before them.')
                if new else '')
        title = f'Page {sp[0]}' if len(sp) == 1 else f'Pages {sp[0]} and {sp[1]}'
        parts.append(f'<h4>{title}</h4><p class="note">Edition 06 at true size, then the V5 page each replaces.{note}</p>'
                     + pair(*figs, name=f'{title}, with V5'))
    reader = row(cap_fig('reader-1440', 'Reader-1440', 'The report reader at 1,440 px: its pacing strip over two pages side by side, the status line, the turn and size controls.',
                         'The reader as chapter 24 opens, in a 1,440 px window.'),
                 cap_fig('reader-390', 'Reader-390', 'The report reader at 390 px: one page at a time under the strip, with its controls.',
                         'The same at 390 px.'))
    pieces = (row(proof('20261205_Explainer-Open-Primaries-Front-Proof-1632x2112.png', 'The explainer’s front at true size (Letter, 8.5 by 11 in).'),
                  proof('20261205_Explainer-Open-Primaries-Back-Proof-1632x2112.png', 'Its back at true size.'))
              + row(proof('20261205_Letterhead-Letter-Proof-1632x2112.png', 'The letterhead at true size.'),
                    proof('20261205_Table-Tent-Sign-In-Flat-Proof-2112x3264.png', 'The table tent flat, one 11 by 17 in sheet, at true size.'))
              + proof('20261205_Table-Tent-Sign-In-Standing-Proof-2144x816.png', 'The tent standing, both faces, at true size.', dpr=1, short='The tent standing'))
    slides = []
    for i, nm in ((1, 'Cover'), (2, 'Content'), (3, 'Data')):
        f = EXP / f'20261205_Slides-Open-Primaries-Briefing-{i}-{nm}-1920x1080.png'
        slides.append(scaled(f, f'Slide-{i}-{nm}-Half', 0.5, export_alt(f.name) or f'Slide {i}.', f'Slide {i}, {nm.lower()}, at half of its 1,920 by 1,080 px. {dims_line(f.name)}'))
    s3 = EXP / '20261205_Slides-Open-Primaries-Briefing-3-Data-1920x1080.png'
    fn, w, h = save_webp(s3, 'Slide-3-Head-True-Size', crop=(0, 0, 1440, 420))
    slides_true = wide_fig(fn, w, h, 'Slide 3’s head at true size: the section label, the evidence chip Finding and its grade line, the title The age gap in reported voting grew. and the measure line.',
                           'Slide 3’s head at true size, 1,440 by 420 px of its 1,920.', 'Slide 3’s head')
    poster = EXP / '20261205_Poster-Hearing-Workshop-Poster-Proof-2304x3456.png'
    pst = row(scaled(poster, 'Poster-Third', 1 / 3, export_alt(poster.name) or 'The poster.', f'The poster at one third of true size. {dims_line(poster.name)}'))
    fn1, w1, h1 = save_webp(poster, 'Poster-Headline-True-Size', crop=(0, 250, 2304, 1000))
    fn2, w2, h2 = save_webp(poster, 'Poster-Date-Labels-True-Size', crop=(0, 1980, 2304, 2660))
    pst += wide_fig(fn1, w1, h1, 'The poster’s kicker, headline and the line under it at true size.', 'The poster’s headline at true size.', 'The poster’s headline')
    pst += wide_fig(fn2, w2, h2, 'The poster’s date in two lines with its 64 pt Illustrative label, the time, the library with its 48 pt label and the room, at true size.',
                    'The date, time and place with their labels at true size.', 'The poster’s date and labels')
    return ('<section aria-labelledby="h-a1" id="x-a1"><h2 id="h-a1">A1: every page and piece</h2>'
            '<h3>Research brief 01, as the booklet opens, beside V5</h3>'
            '<p>The twenty pages at true size, US Letter at 96 px to the inch (816 by 1,056 px), spread by spread, each spread '
            'followed by the V5 page or pages it replaces (the twenty-page specs’ running order, read against V5’s twelve).</p>'
            + ''.join(parts) +
            '<h3>The reader</h3>' + reader +
            '<h3>Chapter 25’s pieces</h3>' + pieces +
            '<h4>The slides</h4>' + row(*slides) + slides_true +
            '<h4>The poster</h4>' + pst + sec_scores() + sec_musts() + sec_readme() + '</section>')


PRE = BB / 'pre15b/exp'   # the review's exports, from commit 3e45fc43 (git show), before chat 15b's fix pass


def sec_musts():
    """What the reviews changed, before and after at true size (the creative director's "What board 3 must show", item 2)."""
    def ex(file, tag, name, alt, crop=None, before=False):
        src = (PRE if before else EXP) / file
        if not src.exists():
            return slot(f'{e(file)} before chat 15b’s fix pass.')
        fn, w, h = save_webp(src, name, crop=crop)
        return fig(fn, w // 2, h // 2, alt, labels(tag) + ('Before, the build chat 15b’s readers reviewed (commit 3e45fc43).' if before else 'Now.'))

    def cp(id_, alt_b, alt_a):
        return pair(cap_fig(f'must-before-{id_}', f'Must-{id_}-Before', alt_b, labels('Before') + f'{id_} on the page the review read, at 1,440 px.'),
                    cap_fig(f'must-after-{id_}', f'Must-{id_}-Now', alt_a, labels('Now') + f'{id_} on the page of record, at 1,440 px.'),
                    name=f'{id_} before and now')
    p3 = '20261205_Research-Brief-01-Page-03-Proof-1632x2112.png'
    p7 = '20261205_Research-Brief-01-Page-07-Proof-1632x2112.png'
    bk = '20261205_Explainer-Open-Primaries-Back-Proof-1632x2112.png'
    c7 = (100, 1240, 1100, 1730)
    return ('<h3 id="musts">What the reviews changed, before and now</h3><p>Chat 15b’s Musts that moved a page, a piece or a '
            'plate, at true size: the review’s build on the left, the page of record on the right.</p>'
            '<h4>Page 3 (CD-M2): the middle head breaks by sense and the three bodies start on one baseline</h4>'
            + pair(ex(p3, 'Before', 'Must-Page-03-Before', 'Page 3 before: key findings, the middle head ending on “free” alone and its body a line higher than the others.', before=True),
                   ex(p3, 'Now', 'Must-Page-03-Now', 'Page 3 now: key findings, the head “Open while Maria T. is free” in two lines and the three bodies on one baseline.'),
                   name='Page 3 before and now') +
            '<h4>Page 7’s chart (CD-M3): each span labeled in words</h4>'
            + pair(ex(p7, 'Before', 'Must-Page-07-Chart-Before', 'Page 7’s chart before: the service’s open hours and Maria T.’s two free hours as squares, with no words on them.', crop=c7, before=True),
                   ex(p7, 'Now', 'Must-Page-07-Chart-Now', 'Page 7’s chart now: 9 a.m. to 5 p.m. beside the open hours and 7 to 9 p.m. beside her free hours.', crop=c7),
                   name='Page 7’s chart before and now') +
            '<h4>Rule 24.8’s correct plate (CD-M1): no type over type</h4>'
            + cp('s-24-8-correct', ('Rule 24.8’s correct plate before: page 5’s photograph form, where the first column’s head, '
                                    '“The hours a service keeps shape her day”, runs its second line over the body under it.'),
                 'Rule 24.8’s correct plate now: the first column’s head, “Who sets the hours”, on one line with its body under it.') +
            '<h4>The explainer’s back (CD-M4): each citation whole</h4>'
            + pair(ex(bk, 'Before', 'Must-Explainer-Back-Before', 'The explainer’s back before: the sources in two columns, a citation broken across them.', before=True),
                   ex(bk, 'Now', 'Must-Explainer-Back-Now', 'The explainer’s back now: the note and the sources at the full measure, each citation whole.'),
                   name='The explainer’s back before and now') +
            '<h4>Rules 25.6 and 25.7’s failures (CD-M8): the fault shown whole</h4>'
            + cp('s-25-6-failure', ('Rule 25.6’s failure plate before: a red line and a blue line cross, and their labels print as '
                                    '“PART” and “PART”, clipped at the frame. Fails Rule 25.6. An election chart draws one party’s line in red and the other’s in blue.'),
                 ('Rule 25.6’s failure plate now: the same lines with their labels whole, Party A and Party B. Fails Rule 25.6. An election '
                  'chart draws one party’s line in red and the other’s in blue.'))
            + cp('s-25-7-failure', ('Rule 25.7’s failure plate before: the date broken mid-word in a narrow box, “Thursd”, “ay,”, '
                                    '“Novem”, “ber 5”. Fails Rule 25.7. The date sets in the display face at −0.03 em, and its letters crowd under the benchmark’s spacing.'),
                 ('Rule 25.7’s failure plate now: Thursday, November 5 in the display face, its letters crowded, and under it the same date '
                  'in Inter 700. Fails Rule 25.7. The date above sets in the display face at −0.03 em, and its letters crowd under the '
                  'benchmark’s spacing; under it, the same date in Inter 700 at +0.03 em, as the rule sets it.')))


def sec_scores():
    crit = [c['key'] for c in I['s15b']['criteria']]
    fmt = lambda s: ' '.join(str(s[c]) for c in crit) if s else ''
    look = {x['key']: x for x in I['s15c']['items']}
    rows_ = []
    for x in I['s15b']['items']:
        r = (x.get('rescore') or {}).get('scores')
        s2 = (x.get('second_look') or {}).get('scores')
        lk = look.get(x['key'])
        lks = ((lk.get('third_look') or {}).get('scores') or (lk.get('second_look') or {}).get('scores') or lk['scores']) if lk else None
        rows_.append(f'<tr><th scope="row">{e(re.sub(r"(?<=[A-Za-z])'(?=[A-Za-z])", "’", x["name"]))}<span class="iname">{e(x["key"])}</span></th><td data-k="First pass">{fmt(x["scores"])}</td>'
                     f'<td data-k="Rescore">{fmt(r)}</td><td data-k="Second look">{fmt(s2)}</td><td data-k="This chat">{fmt(lks)}</td></tr>')
    return ('<h3 id="scores">The creative director’s scores</h3>'
            '<p>Every item on six criteria, in this order: craft, clarity, brand fidelity, usefulness, evidence honesty and '
            'accessibility; 4 is the bar. The rescore followed the fix pass, the second look the short second pass, and this '
            'chat’s looks scored only what its short round changed (the latest score where an item was looked at again). An empty cell means '
            'the item was not scored again.</p>'
            '<table class="scores stack"><thead><tr><th scope="col">Item</th><th scope="col">First pass</th><th scope="col">Rescore</th>'
            '<th scope="col">Second look</th><th scope="col">This chat</th></tr></thead><tbody>' + ''.join(rows_) + '</tbody></table>')


def sec_readme():
    out = []
    for h in ('A research brief', 'A print piece', 'A slide'):
        m = re.search(r'^## ' + re.escape(h) + r'\n(.*?)(?=^## )', I['readme'], flags=re.S | re.M)
        body = m.group(1).strip() if m else ''
        out.append(f'<details class="txt"><summary>“{e(h)}”, the README’s section</summary><pre tabindex="0">{e(body)}</pre></details>')
    return ('<h3 id="readme">The kit README’s new sections</h3><p>Three recipes a producer follows, word for word from '
            '<code>work/build/app-kit/README.md</code>.</p>' + ''.join(out))


MONTHS = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December']


def words_dates(t):
    """H05: a date in words outside file names and data (2026-12-01 to December 1, 2026)."""
    return re.sub(r'(?<![\w-])(\d{4})-(\d{2})-(\d{2})(?![\w-])', lambda m: f'{MONTHS[int(m.group(2)) - 1]} {int(m.group(3))}, {m.group(1)}', t)


def sec_tested():
    return ('<section aria-labelledby="h-tested" id="tested"><h2 id="h-tested">What the studio checked for this board</h2>'
            f'<p>check-dimensions.py: {e(words_dates(I["dims_summary"]))}. The board’s own checks run on each build: no sideways scroll at '
            '1,440, 1,024, 390 and 360 px, axe, the text check (dashes, filler words, straight apostrophes, open slots) and the '
            'folder’s size; the board builder’s notes list each run and what was not tested.</p></section>')


# ================================================================ page

CSS_EXTRA = r'''
.sw { display: inline-block; width: 28px; height: 28px; border: 1px solid var(--rule); margin-right: 6px; vertical-align: middle }
table.inks td { vertical-align: middle }
'''


def stackify(body):
    """Every table on the board stacks under 760 px (board 2's table.stack), each cell named by its column's head: the
    narrow tables ran the page to 651 px at 390 (07:47 UTC)."""
    def one(m):
        t = m.group(0)
        heads = [re.sub(r'<[^>]+>', '', h).strip() for h in re.findall(r'<th scope="col"[^>]*>(.*?)</th>', t, flags=re.S)]
        t = re.sub(r'<table class="([^"]*)"', lambda mm: f'<table class="{mm.group(1)}{"" if "stack" in mm.group(1).split() else " stack"}"', t, count=1)

        def tr(mr):
            i = [0]

            def td(mt):
                i[0] += 1
                if 'data-k=' in mt.group(0) or i[0] >= len(heads):
                    return mt.group(0)
                return mt.group(0)[:3] + f' data-k="{e(heads[i[0]])}"' + mt.group(0)[3:]
            return re.sub(r'<td\b[^>]*>', td, mr.group(0))
        return re.sub(r'<tr>.*?</tr>', tr, t, flags=re.S)
    return re.sub(r'<table class="[^"]*">.*?</table>', one, body, flags=re.S)


def page(body):
    css = B2.CSS + CSS_EXTRA
    for k, v in B2.tokens().items():
        css = css.replace('{' + k + '}', v)
    na = sum(1 for d in DECISIONS if d['grp'] == 'A')
    return ('<!doctype html>\n<html lang="en">\n<head>\n<meta charset="utf-8">\n<title>Phase 4 board 3</title>\n'
            '<meta name="viewport" content="width=device-width, initial-scale=1">\n'
            '<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>\n'
            '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700&family=Inter+Tight:wght@700;800&display=swap">\n'
            f'<style>{css}</style>\n</head>\n<body>\n<div class="wrap">'
            '<header class="mast"><span class="word" role="img" aria-label="Oath &amp; Action">OATH<span class="amp">&amp;</span>ACTION</span>'
            '<span class="kick">Edition 06, Phase 4 board 3, December 5, 2026</span>'
            '<div class="themes" role="group" aria-label="The board’s theme"><button type="button" data-t="auto" aria-pressed="true">Match my device</button>'
            '<button type="button" data-t="light" aria-pressed="false">Light</button><button type="button" data-t="dark" aria-pressed="false">Dark</button></div></header><main>'
            '<p class="kick" style="margin-top:32px">For Dustin Cathcart, Founder and Editor</p>'
            '<h1>Phase 4 board 3: chapters 24 and 25, and the settled work they touch</h1>'
            '<p class="lede">Chats 15, 15b and 15c built, reviewed and finished two chapters: our research report in twenty pages, '
            'and the pieces that travel with it in print and on a screen. This board shows every page and piece and '
            f'sets out {num(len(DECISIONS))} items in three groups: {num(na)} on chapters 24 and 25, three on approved work, and '
            f'one that gathers the low items. {num(sum(1 for d in DECISIONS if not d.get("info"))).capitalize()} ask for your answer, '
            'and one reply at the end of the list takes every recommendation.</p>'
            '<nav class="toc" aria-label="On this board"><ol>'
            '<li><a href="#decide">What you decide</a></li><li><a href="#reply">The reply</a></li><li><a href="#items">The items’ pictures</a></li>'
            '<li><a href="#info">For your information</a></li><li><a href="#x-a1">A1: every page and piece</a></li>'
            '<li><a href="#scores">The scores</a></li><li><a href="#tested">Checked</a></li></ol></nav>'
            + body +
            '</main><footer class="foot"><p>Built by <code>work/build/scripts/phase-4/board3_build.py</code> from the exports, the page of '
            f'record’s strict build ({n(I["now"]["weight"]["bytes"])} bytes), the studio’s notes and sketches made in scratch. Board '
            'builder’s notes: <code>work/handoffs/phase-4/20261205_Chat-15c-Design-Director-Notes.md</code>, “Board 3”.</p></footer></div>\n'
            f'<script>{B2.THEME_JS}</script>\n</body>\n</html>\n')


def check(page_html, draft):
    report = {}
    report['dashes'] = len(re.findall('[—–]', re.sub(r'<(style|script)\b.*?</\1>', '', page_html, flags=re.S)))
    text = B2.page_text(page_html)
    bad = re.findall(B2.BANNED, text, re.I)
    report['filler'] = sorted(set(b[0] if isinstance(b, tuple) else b for b in bad))
    report['straight'] = [text[max(0, m.start() - 40):m.end() + 20] for m in re.finditer(r"[A-Za-z]'[A-Za-z]", text)][:5]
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
    report['slots'] = len(SLOTS_OPEN)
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
            '<p>For each item from A2 on: its original beside the proposal where something would change, and the figures it '
            'rests on. A1’s pictures come after the information section, as the board’s reference.</p>' + sec_items() + '</section>'
            + sec_info() + sec_a1() + sec_tested())
    out = page(stackify(body))
    rep = check(out, args.draft)
    PAGE.write_text(out)
    files = [p for p in OUT.rglob('*') if p.is_file()]
    size = sum(p.stat().st_size for p in files)
    if size > LIMIT_BYTES or len(files) > LIMIT_FILES:
        sys.exit(f'the board folder holds {len(files)} files and {size:,} bytes, past {LIMIT_FILES} files or {LIMIT_BYTES:,} bytes')
    (BB / 'build-report.json').write_text(json.dumps({'files': len(files), 'bytes': size, 'page_bytes': len(out.encode()), 'check': rep}, indent=1))
    print('wrote', PAGE.relative_to(ROOT), f'{len(out.encode()):,} bytes;', f'{len(list(IMG.iterdir()))} pictures;',
          f'folder {len(files)} files, {size:,} bytes; {len(SLOTS_OPEN)} slot(s) open')


# ================================================================ the browser form, and the press render

def gate_ok():
    words = subprocess.run(['bash', str(GATE)], capture_output=True, text=True).stdout.strip()
    print('browsers.sh:', words)
    return 'OK to open one' in words


CAPTURE_JS = r'''// Phase 4 board 3's captures, written by board3_build.py --capture and run from work/build (playwright resolves there).
// One browser, one tab at a time. The arrow's proposal is a studio sketch: Inter's arrows are loaded into the browser's
// copy of the page only, from the static Inter faces installed on this machine.
const { chromium } = require('playwright');
const fs = require('fs'), path = require('path');
const cfg = JSON.parse(fs.readFileSync(process.argv[2], 'utf8'));
const out = cfg.out, caps = {};
const CALM = '.masthead,nav.rail,.chapter>.local-toc,.route-head,.rail-more{position:static!important}.skip{display:none!important}*{animation:none!important;transition:none!important;caret-color:transparent!important}';
async function shotOf(page, sel, file) {
  const b = await page.evaluate((s) => { const e = document.querySelector(s); if (!e) return null; e.scrollIntoView({ block: 'start' }); const r = e.getBoundingClientRect(); return { x: r.left, y: r.top, w: r.width, h: r.height }; }, sel);
  if (!b) return { missing: true };
  const vp = page.viewportSize();
  if (b.h > vp.height) { await page.setViewportSize({ width: vp.width, height: Math.min(Math.ceil(b.h) + 40, 6000) }); }
  const c = await page.evaluate((s) => { const e = document.querySelector(s); e.scrollIntoView({ block: 'start' }); const r = e.getBoundingClientRect(); return { x: r.left, y: r.top, w: r.width, h: r.height }; }, sel);
  await page.screenshot({ path: file, clip: { x: Math.max(0, c.x), y: Math.max(0, c.y), width: Math.ceil(c.w), height: Math.ceil(c.h) }, animations: 'disabled' });
  await page.setViewportSize(vp);
  return { w: Math.ceil(c.w), h: Math.ceil(c.h) };
}
(async () => {
  const browser = await chromium.launch();
  try {
    if (cfg.only.includes('p20')) {
      // B1 on page 20 (M2): the kit's own page 20 (the engineer's build of record's page HTML, copied to scratch), drawn at
      // device scale 2 as its proof is, today and with Inter's arrows set on its separator spans (a studio sketch)
      for (const [tag, inter] of [['today', false], ['inter', true]]) {
        const c = await browser.newContext({ viewport: { width: 816, height: 1056 }, deviceScaleFactor: 2, reducedMotion: 'reduce' });
        const q = await c.newPage();
        await q.goto('file://' + cfg.p20, { waitUntil: 'load', timeout: 300000 });
        if (inter) {
          const fam = await q.evaluate(() => getComputedStyle(document.querySelector('.rp-sep')).fontFamily);
          await q.addStyleTag({ content: cfg.inter.map(([wt, file]) => `@font-face{font-family:"OA Inter Arrows";src:url("${file}") format("opentype");font-weight:${wt}}`).join('') + '.rp-sep{font-family:"OA Inter Arrows",' + fam + '}' });
        }
        await q.evaluate(() => document.fonts.ready);
        await q.waitForTimeout(300);
        await q.screenshot({ path: path.join(out, `p20-${tag}.png`), animations: 'disabled' });
        caps[`p20-${tag}`] = { dpr: 2 };
        await c.close();
      }
    }
    if (cfg.only.includes('musts')) {
      // chat 15b's Musts before and after (the creative director's "What board 3 must show", item 2): three plates from the
      // page the review read (built in scratch from commit 3e45fc43) and from the page of record, at 1,440 px
      for (const [tag, pg] of [['before', cfg.before_page], ['after', cfg.page]]) {
        const c = await browser.newContext({ viewport: { width: 1440, height: 1000 }, deviceScaleFactor: 1, reducedMotion: 'reduce', colorScheme: 'light' });
        const q = await c.newPage();
        await q.goto('file://' + pg, { waitUntil: 'load', timeout: 300000 });
        await q.addStyleTag({ content: CALM });
        await q.evaluate(() => document.fonts.ready);
        await q.waitForTimeout(400);
        for (const id of cfg.plates) caps[`must-${tag}-${id}`] = await shotOf(q, '#fig-' + id, path.join(out, `must-${tag}-${id}.png`));
        await c.close();
      }
    }
    for (const w of (cfg.only.length && !cfg.only.includes('reader') ? (cfg.only.includes('b1') ? [1440] : []) : [1440, 390])) {
      const ctx = await browser.newContext({ viewport: { width: w, height: 1000 }, deviceScaleFactor: 1, reducedMotion: 'reduce', colorScheme: 'light' });
      const p = await ctx.newPage();
      await p.goto('file://' + cfg.page, { waitUntil: 'load', timeout: 300000 });
      await p.addStyleTag({ content: CALM });
      await p.evaluate(() => document.fonts.ready);
      await p.waitForTimeout(400);
      if (!cfg.only.includes('b1')) caps[`reader-${w}`] = await shotOf(p, '#fig-s-24-opener', path.join(out, `reader-${w}.png`));
      if (w === 1440) {
        caps['b1-shell-today'] = await shotOf(p, 'p.pillars', path.join(out, 'b1-shell-today.png'));
        const fam = await p.evaluate(() => getComputedStyle(document.querySelector('p.pillars')).fontFamily);
        caps['b1-family'] = fam;
        await ctx.close();
        // the 8x pictures: the same row at device scale 8, cropped round the first arrow
        for (const [tag, inter] of [['today', false], ['inter', true]]) {
          const c8 = await browser.newContext({ viewport: { width: 1440, height: 1000 }, deviceScaleFactor: tag === 'x' ? 1 : 8, reducedMotion: 'reduce' });
          const q = await c8.newPage();
          await q.goto('file://' + cfg.page, { waitUntil: 'load', timeout: 300000 });
          await q.addStyleTag({ content: CALM });
          if (inter) {
            // Inter's arrow glyphs in a family of their own set on the arrow spans: a face added to the page's "Inter" family
            // was never tried, since the browser falls past a family whose face lacks the glyph (07:42 UTC, no change drawn)
            await q.addStyleTag({ content: cfg.inter.map(([wt, file]) => `@font-face{font-family:"OA Inter Arrows";src:url("${file}") format("opentype");font-weight:${wt}}`).join('') + 'p.pillars .arr{font-family:"OA Inter Arrows",' + fam + '}' });
          }
          await q.evaluate(() => document.fonts.ready);
          await q.waitForTimeout(300);
          const r = await q.evaluate(() => { const e = document.querySelector('p.pillars'); e.scrollIntoView({ block: 'center' }); const a = e.querySelector('.arr'); const rr = a.getBoundingClientRect(); const pr = e.getBoundingClientRect(); return { a: { x: rr.left, y: rr.top, w: rr.width, h: rr.height }, p: { x: pr.left, y: pr.top, w: pr.width, h: pr.height } }; });
          await q.screenshot({ path: path.join(out, `b1-shell-${tag}-8x.png`), clip: { x: Math.max(0, r.a.x - 40), y: r.p.y, width: r.a.w + 80, height: r.p.h }, animations: 'disabled' });
          caps[`b1-shell-${tag}-8x`] = { scale: 8 };
          if (inter) {
            await q.screenshot({ path: path.join(out, 'b1-shell-inter-8x-row.png'), clip: { x: r.p.x, y: r.p.y, width: r.p.w, height: r.p.h }, animations: 'disabled' });
          }
          await c8.close();
        }
        // the proposal at true size
        const c1 = await browser.newContext({ viewport: { width: 1440, height: 1000 }, deviceScaleFactor: 1, reducedMotion: 'reduce' });
        const q1 = await c1.newPage();
        await q1.goto('file://' + cfg.page, { waitUntil: 'load', timeout: 300000 });
        await q1.addStyleTag({ content: CALM });
        await q1.addStyleTag({ content: cfg.inter.map(([wt, file]) => `@font-face{font-family:"OA Inter Arrows";src:url("${file}") format("opentype");font-weight:${wt}}`).join('') + 'p.pillars .arr{font-family:"OA Inter Arrows",' + fam + '}' });
        await q1.evaluate(() => document.fonts.ready);
        await q1.waitForTimeout(300);
        caps['b1-shell-inter'] = await shotOf(q1, 'p.pillars', path.join(out, 'b1-shell-inter.png'));
        await c1.close();
      } else {
        await ctx.close();
      }
    }
  } finally {
    await browser.close();
  }
  const prev = fs.existsSync(path.join(out, 'caps.json')) ? JSON.parse(fs.readFileSync(path.join(out, 'caps.json'), 'utf8')) : {};
  fs.writeFileSync(path.join(out, 'caps.json'), JSON.stringify(Object.assign(prev, caps), null, 1));
  console.log(JSON.stringify(caps));
})();
'''


MUST_PLATES = ['s-24-8-correct', 's-25-6-failure', 's-25-7-failure']


def capture(args):
    if not gate_ok():
        sys.exit('the browser gate says wait; run again later')
    CAPS.mkdir(parents=True, exist_ok=True)
    js = CAPS / 'board3_capture.cjs'
    js.write_text(CAPTURE_JS)
    # Inter's four arrows, U+2190 to U+2193, subset from the static faces on this machine (fontTools, BB/arrows/) and passed
    # as data URLs: a file:// font is a cross-origin load the browser refuses on a file:// page (07:40 UTC, no change drawn)
    import base64
    inter = []
    for w in (400, 600, 700, 800):
        f = BB / f'arrows/arrows-{w}.otf'
        inter.append((w, 'data:font/otf;base64,' + base64.b64encode(f.read_bytes()).decode()))
    cf = CAPS / 'board3_capture.json'
    cf.write_text(json.dumps({'out': str(CAPS), 'page': str(NOW), 'inter': inter, 'only': args.only.split(',') if args.only else [],
                              'p20': str(BB / 'page-p20.html'), 'before_page': str(BB / 'pre15b/page/guide.html'),
                              'plates': MUST_PLATES}, indent=1))
    tmp = BB / 'tmp'
    tmp.mkdir(exist_ok=True)
    r = subprocess.run(['node', str(js), str(cf)], cwd=ROOT / 'work/build', env=dict(os.environ, TMPDIR=str(tmp)))
    sys.exit(r.returncode)


def press(args):
    """Pages 8 and 14 of the brief's press file, through the GRACoL profile, at 192 dpi, the trim only (a screen picture
    of a print, not a proof)."""
    d = BB / 'press'
    d.mkdir(parents=True, exist_ok=True)
    pdf = EXP / '20261205_Research-Brief-01-Press-PDFX4.pdf'
    for pg in (8, 14):
        r = subprocess.run(['gs', '-q', '-dNOPAUSE', '-dBATCH', '-dSAFER', '-sDEVICE=png16m', '-r192', '-dUseTrimBox',
                            f'-dFirstPage={pg}', f'-dLastPage={pg}', f'-sDefaultCMYKProfile={ICC}', '-dOverprint=/simulate',
                            f'-sOutputFile={d / f"page-{pg:02d}.png"}', str(pdf)], capture_output=True, text=True)
        print(pg, r.returncode, (r.stderr or '').strip()[:200])


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--capture', action='store_true')
    ap.add_argument('--press', action='store_true')
    ap.add_argument('--only', default='', help='with --capture: b1 for the arrow alone')
    ap.add_argument('--draft', action='store_true', help='build with slots open (the text check names them and passes)')
    a = ap.parse_args()
    if a.capture:
        capture(a)
    elif a.press:
        press(a)
    else:
        build(a)


if __name__ == '__main__':
    main()
