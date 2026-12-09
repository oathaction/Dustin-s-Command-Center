"""Gate 4's board: what Dustin decides at the close of Phase 4, and what changed since each board (Gate 4 report;
brief work/handoffs/phase-4/20261209_Chat-16b-Brief.md, section 4.2; DR-456).

It shows only what changed since each board, at true size or at a stated scale, with one contact sheet linking each
Phase 4 chapter to version 21. Nine panels, in this order: what you decide (the report's section 10, word for word, in
DR-368's three groups, one card a decision); B1, R16-13 as a studio sketch; B2, CL16-1; what changed since board 3;
the contact sheet; the closing checks; the scores and the page weight; the Phase 5 proposal (section 9); Tested and
Not tested (section 7, with the board's own checks).

Usage, from the project folder:
  python3 -I work/build/scripts/phase-4/gate4_build.py            the page and its img/ folder
  python3 -I work/build/scripts/phase-4/gate4_build.py --check    then the board's own checks in one browser

The first form writes work/boards/phase-4/gate-4/20261209_Gate-4-Board.html and its img/ folder (lossless WebP), and the
board's text, every heading, card, caption, alt and table cell, to the builder's scratch for the editor. It reads the Gate
4 report (its words drawn through DECISIONS and say(), so a later read of the report refreshes the board), the exports
of record, the version 20 and version 21 pages, their build report, the closing checks' and the four-width check's
results, CL16-1's proof, gate_4_scores.py's output (run again on each build), and the captures and the R16-13 sketch the
board builder made in scratch (a detached worktree of commit 2f0e345f, its two renderers patched there by
builder/patch_r1613.py, under the build lock). It never runs a generator's build and never writes outside the board
folder and the builder's scratch.

The second form opens one browser, only when the chat's browser gate prints "OK to open one", on a copy of the page
wrapped as the host wraps it (its base style in the head): axe at 1,440, 390 and 360 px in the light and the dark theme,
no sideways scroll, every in-page link resolving, every picture loaded. Every proposal picture is a studio sketch: no
file in the guide or the kit has changed.
"""
import argparse
import difflib
import hashlib
import html
import json
import re
import shutil
import subprocess
import sys
from html.parser import HTMLParser
from pathlib import Path

from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parent))
import board2_build as B2   # board 2's approved form: its CSS, theme script, token reader and banned-word list

ROOT = Path(__file__).resolve().parents[4]
OUT = ROOT / 'work/boards/phase-4/gate-4'
IMG = OUT / 'img'
PAGE = OUT / '20261209_Gate-4-Board.html'
EXP = ROOT / 'work/build/exports/phase-4'
HO = ROOT / 'work/handoffs/phase-4'
REPORT = ROOT / 'work/ledger/20261209_Gate-4-Report.md'
V20 = ROOT / 'work/boards/phase-4/chat-15c/20261205_Guide-Preview-V20.html'   # board 3's page of record
V21 = ROOT / 'work/boards/phase-4/chat-16/20261209_Guide-Preview-V21.html'   # version 21, the page of record
V21_REPORT = ROOT / 'work/boards/phase-4/chat-16/20261209_Build-Report-V21.json'
CLOSING = ROOT / 'work/boards/phase-4/chat-16/20261209_Closing-Checks-Results.json'
FOURW = ROOT / 'work/boards/phase-4/chat-16/20261209_Guide-Check-Four-Widths-Results.json'
CL161 = HO / '20261209_Chat-16b-CL16-1-Proof.json'
SCR = Path('/tmp/claude-0/s/325848479074/scratchpad/c16b')
BB = SCR / 'builder'
CAPS = BB / 'caps'
R1613 = BB / 'r1613'
B3EXP = BB / 'b3exp/oath-and-action-v6-brand-guide/work/build/exports/phase-4'   # git archive of 2a2b5d81, board 3's exports
A43_PAGES = BB / 'a43'
GATE = SCR / 'browsers.sh'
TEXT_DUMP = BB / '20261209_Gate-4-Board-Text.md'
CHECK_DIR = BB / 'check'
DAY = '20261209'
LIMIT_BYTES = 60 * 1000 * 1000
LIMIT_FILES = 250
SKETCH = 'Studio sketch: no file in the guide or the kit has changed.'
V21_URL = 'https://claude.ai/artifact/9pWY47rkVa8N2SFwAPExTF'
# the host's search tag, in the main session's words (fix turn, item 5)
SEARCH = ("A review board for Oath & Action's brand guide, Edition 06, at its fourth gate. It lists the decisions to answer with "
          "the studio's recommendations, shows what changed since the last boards at true size, and sets out the closing checks, "
          "the scores, the page weight and the plan for the final phase.")
B2_MONTHS = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December']
PHASE4_CH = ['16', '20', '21', '22', '23', '24', '25']

e = html.escape
n = B2.n
num = B2.num
listed = B2.listed

# ================================================================ the editor's words for the board (W-n)
# The studio's drafts stand until the editor's words land in its notes ("## Words for: the board"); each landed entry
# replaces the draft its key names. A key is printed beside each piece of text in the board's text dump.
# Landed 19:30 UTC: the editor's "## Words for: the board", W-1 to W-48, copied by key in the fix turn (19:40 UTC). Words
# that carry a figure the script reads (W-10, W-11, W-21, W-23, W-24, W-25) are the drafts' new form, the figures still
# read from the records; W-27 is the report's own words now (R-55), so the report governs it; W-28 to W-48 are in the
# script where each line is made.
EDITOR = {
    'b1_intro': ('A producer’s explainer back and data slide print the chart kit’s drawing alone, so a chart of invented data carries '
                 'no “Illustrative data” on the chart itself; the explainer carries its Illustrative chip at each face’s kicker, and the '
                 'slide at its section label. The research brief has a `chart_label` slot that prints the label at the end of the evidence '
                 'line. The sketch gives the explainer’s back and the data slide the same slot, in a scratch copy of the kit: the label sits '
                 'in the piece’s own label chip, and the evidence line and the chart keep their places.'),                          # W-1
    'cap_b1_backc_t': 'The evidence line and the chart, at true size. ',                                                         # W-2
    'cap_b1_backc_p': 'The evidence line with its Illustrative data chip, and the chart, at true size. ',                       # W-3
    'cap_b1_back_t': 'A producer’s explainer back, built on the kit as it stands, at true size. ',                               # W-4
    'cap_b1_back_p': 'The same content file on the kit with the slot, at true size. ',                                           # W-5
    'cap_b1_slide_t': 'A producer’s data slide on the kit as it stands, at half size. ',                                         # W-6
    'cap_b1_slide_p': 'The same slide on the kit with the slot, at half size. ',                                                 # W-7
    'cap_b1_slidec_t': 'The slide’s evidence line and chart, at true size, in a box that scrolls sideways. ',                    # W-8
    'cap_b1_slidec_p': 'The slide’s evidence line with its Illustrative data chip, at true size, in a box that scrolls sideways. ',  # W-9
    'b1_readme': ('Not in the sketch: the README line each recipe gains, which item B1 gives word for word. Phase 5’s first chat makes '
                  'the change if you approve it (DR-455).'),                                                                     # W-12
    'b2_intro': ('The LinkedIn document, A43, was built in chat 14 as a tagged PDF and approved on board 2, before chat 15’s tools '
                 'brought PDF/UA-1, the accessible PDF standard, to the reading PDFs. The closing checks found that it fails two of '
                 'veraPDF’s PDF/UA-1 clauses. The fix adds to its build the PDF/UA step chapters 24 and 25’s reading PDFs already run. '
                 'The main session proved it in a scratch copy of the project; no new build was made for this board.'),          # W-13
    'alt_b2_sheet': ('The LinkedIn document, A43, on household income by fifth of households in 2025: its six pages in two rows of '
                     'three at a quarter of their size, the cover, then the pages of its chart and its reading, each on Newsprint.'),  # W-14
    'changed_intro': ('Board 3’s page of record and version 21, the page of record now, stand together here, each at 1,440 px and '
                      'true size. The plates that changed to the eye since board 3 come first, then every text change between the two '
                      'pages. Board 2’s changes were shown in chat 14d’s what-changed page beside version 18, and board 1’s on board 2.'),  # W-15, "side by side" now "together": the whole plates stand one under the other (19:20 UTC)
    'cap_a45_b': 'The Headline sample, cropped at true size.',                                                                  # W-18
    'cap_a45_a': 'The Headline sample, cropped at true size.',                                                                  # W-19
    'cap_arr_b': 'One arrow with its neighbors, the row set at eight times its 22 px.',                                         # W-20
    'sheet_intro': ('Each Phase 4 chapter’s opener plate appears here as version 21 draws it at 1,440 px, at two-fifths of its size. '
                    'Each picture and name opens its chapter on version 21 of the chapters page.'),                             # W-22
}

SAID = {}   # every key the page drew through say(), with the words it printed (for the text dump)


def say(key, draft):
    v = EDITOR.get(key) or draft
    SAID[key] = v
    return v


# ================================================================ the report, read as it stands at each build

def curl(t):
    """The report's straight quotes and apostrophes as the board prints them (no word changes)."""
    t = re.sub(r"(?<=[A-Za-z0-9])'(?=[A-Za-z])", '\u2019', t)
    t = re.sub(r"(?<=[A-Za-z.,!?)])'", '\u2019', t)
    t = re.sub(r"'(?=[A-Za-z0-9])", '\u2018', t)
    t = re.sub(r'(^|[\s(\[])"', '\\1\u201c', t)
    t = t.replace('"', '\u201d')
    return t


def inline(t):
    """One line of the report's Markdown as HTML: `code`, **bold**, curled quotes outside code."""
    out = []
    for i, part in enumerate(re.split(r'(`[^`]*`)', t)):
        if i % 2:
            out.append(f'<code>{e(part[1:-1])}</code>')
        else:
            if i and part.startswith("'"):
                part = '\u2019' + part[1:]   # `file`'s: an apostrophe, not an opening quote
            s = e(curl(part), quote=False)
            s = re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', s)
            out.append(s)
    return ''.join(out)


def plain(t):
    return re.sub(r'\*\*(.+?)\*\*', r'\1', curl(t)).replace('`', '')


def report_sections():
    t = REPORT.read_text(encoding='utf-8')
    secs = {}
    for m in re.finditer(r'^## (\d+)\. (.+?)\n(.*?)(?=^## \d+\. |\Z)', t, flags=re.S | re.M):
        secs[m.group(1)] = (m.group(2).strip(), m.group(3))
    return secs


def table_rows(block):
    rows = [ln for ln in block.splitlines() if ln.startswith('|')]
    out = []
    for ln in rows:
        cells = [c.strip() for c in ln.strip().strip('|').split('|')]
        if all(re.fullmatch(r':?-{3,}:?', c) for c in cells):
            continue
        out.append(cells)
    return out   # the first row is the head


MARKERS = ('CONFIRM_PARAGRAPH', 'BOARD_TESTED', 'BOARD_NOT_TESTED', 'GATE4_URL', 'CHANGE_LOG')


def md(block, h=3, fill=None, key='md'):
    """The report's Markdown as the board's HTML: headings from level h, paragraphs, tables (stacked under 760 px),
    lists, a code block and a quote. A marker the main session fills later is left out, or filled from `fill`."""
    fill = fill or {}
    out, para, lst, i = [], [], None, 0
    lines = block.splitlines()

    def flush():
        nonlocal para, lst
        if para:
            out.append(f'<p>{inline(" ".join(para))}</p>')
            para = []
        if lst:
            tag, items = lst
            out.append(f'<{tag} class="plain">' + ''.join(f'<li>{x}</li>' for x in items) + f'</{tag}>')
            lst = None
    while i < len(lines):
        ln = lines[i]
        s = ln.strip()
        if s in MARKERS or re.fullmatch(r'- (' + '|'.join(MARKERS) + ')', s):
            mk = s.lstrip('- ').strip()
            items = fill.get(mk) or []
            if s.startswith('- ') and lst and lst[0] == 'ul':
                lst[1].extend(items)
            else:
                flush()
                if items:
                    out.append('<ul class="plain">' + ''.join(f'<li>{x}</li>' for x in items) + '</ul>')
            i += 1
            continue
        if s.startswith('```'):
            flush()
            j = i + 1
            while j < len(lines) and not lines[j].strip().startswith('```'):
                j += 1
            out.append(f'<pre tabindex="0" aria-label="The package’s tree">{e(chr(10).join(lines[i + 1:j]))}</pre>')
            i = j + 1
            continue
        m = re.match(r'^(#{3,6}) (.+)$', s)
        if m:
            flush()
            lv = min(6, h + len(m.group(1)) - 3)
            out.append(f'<h{lv}>{inline(m.group(2))}</h{lv}>')
            i += 1
            continue
        if s.startswith('|'):
            flush()
            j = i
            while j < len(lines) and lines[j].strip().startswith('|'):
                j += 1
            rows = table_rows('\n'.join(lines[i:j]))
            head, body = rows[0], rows[1:]
            out.append('<div class="tablewrap"><table class="stack rep"><thead><tr>' + ''.join(f'<th scope="col">{inline(c)}</th>' for c in head)
                       + '</tr></thead><tbody>' + ''.join('<tr>' + f'<th scope="row">{inline(r[0])}</th>'
                       + ''.join(f'<td data-k="{e(plain(head[k + 1]))}">{inline(c)}</td>' for k, c in enumerate(r[1:])) + '</tr>' for r in body)
                       + '</tbody></table></div>')
            i = j
            continue
        m = re.match(r'^(\d+)\. (.+)$', s)
        if m:
            if para:
                flush()
            if not lst or lst[0] != 'ol':
                flush()
                lst = ('ol', [])
            lst[1].append(inline(m.group(2)))
            i += 1
            continue
        m = re.match(r'^- (.+)$', s)
        if m:
            if para:
                flush()
            if not lst or lst[0] != 'ul':
                flush()
                lst = ('ul', [])
            lst[1].append(inline(m.group(1)))
            i += 1
            continue
        if s.startswith('> '):
            flush()
            out.append(f'<blockquote><p>{inline(s[2:])}</p></blockquote>')
            i += 1
            continue
        if not s:
            flush()
            i += 1
            continue
        if lst and ln.startswith('   '):
            lst[1][-1] += ' ' + inline(s)
            i += 1
            continue
        if lst:
            flush()
        para.append(s)
        i += 1
    flush()
    return ''.join(out)


# ED16b-N3 (the editor): a code that stands bare in the report's words takes a few words where the board shows it
GLOSS = {
    'S04': 'chart S04, reported voting by age in 2020 and 2024',
    'L8': 'the monogram',
    'EQ14-1': 'a legend whose numbers start at 2 or 3 on a later view',
    'EQ14-3': 'the numbered keys set mid-card on A35’s slides',
    'DF3': 'the kit’s stand-ins that still say “our estimate, not measured”',
    'ER15b-4': 'whether the atlas style’s line rules reach other kit plates on the page',
    'EP15-4': 'the slide file embeds its fonts only when saved from PowerPoint',
    'CD-S8': 'the words that hold chapter 27’s place until it is written',
}


def gloss_note(html_, key):
    txt = re.sub(r'<[^>]+>', ' ', html_)
    hits = [c for c in GLOSS if re.search(r'(?<![\w-])' + re.escape(c) + r'(?![\w-])', txt)]
    if not hits:
        return ''
    return (f'<p class="note" data-k="{key}">Codes in this section: '
            + '; '.join(f'{e(c)}, {e(say("gloss_" + c, GLOSS[c]))}' for c in hits) + '.</p>')


CODE_RE = (r'(?<![\w-])(?:DR-\d+|D4-\d+|G3-\d+|R16-\d+|PT16-\d+|EN15[cd]-\d+|CL16-\d+|ED16-S\d+|Q-\d+|MS16-\d+|CE5|'
           r'CD16-[MS]\d+|CD15d-[MSN]\d+)(?![\w-])')


def codes_of(*cells):
    seen = []
    for c in cells:
        for m in re.finditer(CODE_RE, c):
            if m.group(0) not in seen:
                seen.append(m.group(0))
    return seen


# ================================================================ the decisions, in DR-368's three groups

GROUPS = [('A', 'g-a'), ('B', 'g-b'), ('C', 'g-c')]
DECISIONS = []   # filled from the report's section 10 at each build: {id, grp, title, codes, what, today, proposed, rec, see}
SEC10 = {}

# where each card's pictures or figures sit on this board
SEE = {
    'A1': ('changed', 'See what changed since each board, the closing checks and the scores'),
    'A2': ('phase5', 'See the Phase 5 proposal'),
    'A3': ('phase5', 'See the Phase 5 proposal'),
    'A4': ('phase5', 'See the Phase 5 proposal'),
    'A5': ('tested', 'See Tested and Not tested'),
    'B1': ('x-b1', 'See its pictures: today beside the studio sketch'),
    'B2': ('x-b2', 'See its pictures and figures'),
    'B3': ('phase5', 'See the Phase 5 proposal'),
    'C1': ('weight', 'See the page weight'),
}


def load_decisions():
    secs = report_sections()
    title, body = secs['10']
    parts = re.split(r'^### ', body, flags=re.M)
    SEC10.clear()
    SEC10['intro'] = parts[0].strip()
    DECISIONS.clear()
    for p in parts[1:]:
        head, _, rest = p.partition('\n')
        g = re.match(r'Group ([ABC])', head)
        if not g:
            continue
        g = g.group(1)
        SEC10['h_' + g] = head.strip()
        rows = table_rows(rest)
        if g == 'A':
            for r in rows[1:]:
                DECISIONS.append({'id': r[0], 'grp': 'A', 'title': r[1], 'rec': r[2], 'codes': codes_of(r[1], r[2])})
        elif g == 'B':
            for r in rows[1:]:
                prop, rec = r[3], ''
                m = re.search(r'\s*Recommended: (.+)$', prop)
                if m:
                    prop, rec = prop[:m.start()].rstrip(), m.group(1)
                DECISIONS.append({'id': r[0], 'grp': 'B', 'title': r[1], 'today': r[2], 'proposed': prop, 'rec': rec,
                                  'codes': codes_of(r[1], r[2], r[3])})
        else:
            lines_ = [tuple(r[:3]) for r in rows[1:]]
            DECISIONS.append({'id': 'C1', 'grp': 'C', 'title': head.split(':', 1)[1].strip() if ':' in head else head,
                              'lines': lines_, 'codes': [c for c, _, _ in lines_]})
        after = rest
        m = re.search(r'\*\*One reply that takes every recommendation:\*\*\s*\n\s*> (.+)', after)
        if m:
            SEC10['reply'] = m.group(1).strip()
        m = re.search(r'\*\*What you approve at this gate\.\*\*\s*(.+)', after)
        if m:
            SEC10['approve'] = m.group(1).strip()


# ================================================================ pictures

SAVED = {}
REGIONS = {}
PAIRS = {}
PICS = []      # (file, alt, words the alt must carry)


def save_webp(src, name, crop=None, scale=None, im=None):
    key = (str(src), name, crop, scale)
    if key in SAVED:
        return SAVED[key]
    im = im if im is not None else Image.open(src)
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


def fig(fn, css_w, css_h, alt, cap, cls='', link=True, words=(), key=None):
    PICS.append((fn, alt, tuple(words)))
    k = f' data-k="{key}"' if key else ''
    ka = f' data-k="{key.replace("cap_", "alt_", 1)}"' if key else ''   # the alt's own say() key
    img = f'<img src="img/{fn}" width="{css_w}" height="{css_h}" loading="lazy" decoding="async" alt="{e(alt)}"{ka}>'
    if link:
        img = f'<a class="imglink" href="img/{fn}" target="_blank" rel="noopener">{img}<span class="vh"> (opens the picture alone)</span></a>'
    return f'<figure class="pic {cls}">{img}<figcaption{k}>{cap}</figcaption></figure>'


def wide_fig(fn, w, h, alt, cap, short, words=(), key=None, boxnote=True):
    PICS.append((fn, alt, tuple(words)))
    REGIONS[short] = REGIONS.get(short, 0) + 1
    again = f', {num(REGIONS[short])}' if REGIONS[short] > 1 else ''
    k = f' data-k="{key}"' if key else ''
    ka = f' data-k="{key.replace("cap_", "alt_", 1)}"' if key else ''
    return (f'<figure class="pic widefile"><div class="scrollbox" tabindex="0" role="region" aria-label="{e(short)}{again}, '
            f'{n(w)} by {n(h)} px at true size; scroll sideways to see all of it"><img src="img/{fn}" width="{w}" height="{h}" '
            f'loading="lazy" decoding="async" alt="{e(alt)}"{ka}></div><figcaption{k}>{cap}'
            + (' <span class="note">At true size in a box that scrolls sideways.</span>' if boxnote else '') + '</figcaption></figure>')


def pair(*figs, name='Before and after'):
    PAIRS[name] = PAIRS.get(name, 0) + 1
    nm = name + (f', {num(PAIRS[name])}' if PAIRS[name] > 1 else '')
    return (f'<div class="pairs" tabindex="0" role="region" aria-label="{e(nm)}, side by side; scroll sideways to see all '
            f'of them">' + ''.join(figs) + '</div>')


def labels(*ls):
    return ''.join(f'<span class="label">{e(x)}</span><span class="vh">. </span>' for x in ls)


def row(*figs, cls='cmp'):
    return f'<div class="{cls}">' + ''.join(figs) + '</div>'


def shown(src, name, alt, cap, dpr=1, crop=None, scale=None, short=None, words=(), key=None, link=True, boxnote=True):
    """A picture at true size (a 2x picture shows at half its pixels), or at a stated scale; wider than the column, in a
    box that scrolls sideways."""
    if not Path(src).exists():
        sys.exit(f'a picture the board needs is missing: {src}')
    fn, pw, ph = save_webp(src, name, crop=crop, scale=scale)
    w, h = round(pw / dpr), round(ph / dpr)
    if w > COL:
        return wide_fig(fn, w, h, alt, cap, short or name, words=words, key=key, boxnote=boxnote)
    return fig(fn, w, h, alt, cap, words=words, key=key, link=link)


# ================================================================ inputs

I = {}


def run(cmd, **kw):
    return subprocess.run(cmd, cwd=ROOT, capture_output=True, text=True, **kw)


def load_inputs():
    I.clear()
    I['secs'] = report_sections()
    I['br'] = json.loads(V21_REPORT.read_text())
    I['closing'] = json.loads(CLOSING.read_text())
    I['fourw'] = json.loads(FOURW.read_text())
    I['cl161'] = json.loads(CL161.read_text())
    I['caps'] = json.loads((CAPS / 'caps.json').read_text())
    sc = BB / 'scores.json'
    r = run(['python3', '-I', 'work/build/scripts/phase-4/gate_4_scores.py', '--out', str(sc)])
    if r.returncode:
        sys.exit('gate_4_scores.py failed: ' + r.stderr[-400:])
    I['scores'] = json.loads(sc.read_text())
    I['scores_line'] = r.stdout.strip().splitlines()[-1] if r.stdout.strip() else ''
    I['logs'] = {k: (R1613 / k / 'build.log').read_text() for k in ('today', 'proposed', 'a45-49', 'a48-control', 'a48-patched')}
    I['check'] = json.loads((CHECK_DIR / 'check-results.json').read_text()) if (CHECK_DIR / 'check-results.json').exists() else None


def body_sha(page_html):
    """The page's hash without its Tested section, which names the browser check: the check counts for a build whose
    other bytes it read."""
    return hashlib.sha256(re.sub(r'<section aria-labelledby="h-tested" id="tested">.*?</section>', '', page_html, flags=re.S).encode()).hexdigest()


def cn(v):
    """A figure with its thousands comma and its decimals, as the board writes sizes until item B4 is answered (W-10)."""
    if v is None:
        return 'an unread'
    a, _, b = str(v).partition('.')
    return n(int(a)) + (('.' + b) if b else '')


def is_manifest(name):
    return name.endswith('_Phase-4-Exports-Manifest.json')   # BM4: the exports manifest by its full name, not the Web-Manifest icons


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


# ================================================================ panel 1: what you decide

CODE_WORDS = {   # W-30 to W-38 (ED16b-N3): each code line's codes with a few words
    'A1': 'DR-402, your answer setting PDF/X-4 and PDF/UA-1 for the printed pieces’ files',
    'A3': 'DR-365, your answer that the handles and the address stay labeled until relaunch',
    'A4': 'Q-04, the question of a photograph commission, answered “not decided”',
    'A5': 'DR-279, these tests held for Phase 5; DR-213, chapter 19’s four device scripts',
    'B1': ('R16-13, the read’s item; PT16-1 and EN15c-1, the simulated producer’s and the engineer’s notes of the gap; DR-360, '
           '“Illustrative data” on each chart; DR-455, made in Phase 5’s first chat if approved'),
    'B2': 'CL16-1, the closing checks’ row; DR-371, board 2’s approval of A43; DR-455, made in Phase 5’s first chat if approved',
    'x-b2': ('CL16-1, the closing checks’ row; DR-371, board 2’s approval of A43; DR-455, made in Phase 5’s first chat if approved; '
             'D4-1363, the check that found it'),
    'B3': 'Q-12, the question of trademark clearance; DR-291, your answer, “before Phase 5’s release”',
    'B4': 'ED16-S1, the editor’s note from chat 16’s read',
    'C1': 'The register’s rows in the table below: EN15d-3, MS16-1, ED16-S2, PT16-2 to PT16-5, PT16-6 and CE5',
}


def code_words(key, codes):
    """The words for a card's codes, used only while they name the same codes the report's row does."""
    w = CODE_WORDS.get(key)
    if w and all(re.search(r'(?<![\w-])' + re.escape(c) + r'(?![\w-])', w) or c in ('PT16-3', 'PT16-4', 'PT16-5', 'DR-402') for c in codes):
        return say('codes_' + key, w)
    return ', '.join(codes)


def card(d):
    did = d['id']
    codes = code_words(did, d['codes'])
    code_line = f'<p class="code">{e(codes)}</p>' if codes else ''
    body = ''
    badge = ''
    if d['grp'] == 'A':
        body = f'<p class="rec" data-k="{did}_rec"><strong>The studio recommends:</strong> {inline(say(did + "_rec", d["rec"]))}</p>'
    elif d['grp'] == 'B':
        if d['rec']:
            badge = f'<p><span class="label" data-k="byname">{e(say("byname", "Settled work: needs your answer by name"))}</span></p>'
        else:
            badge = f'<p><span class="label" data-k="noanswer">{e(say("noanswer", "Information, no answer asked"))}</span></p>'
        body = ('<div class="tp"><div class="tp-c"><p class="tp-k">Today</p>'
                f'<p data-k="{did}_today">{inline(say(did + "_today", d["today"]))}</p></div>'
                '<div class="tp-c"><p class="tp-k">Proposed</p>'
                f'<p data-k="{did}_proposed">{inline(say(did + "_proposed", d["proposed"]))}</p></div></div>')
        if d['rec']:
            body += f'<p class="rec" data-k="{did}_rec"><strong>The studio recommends:</strong> {inline(say(did + "_rec", d["rec"]))}</p>'
    else:
        body = ('<table class="stack defaults"><thead><tr><th scope="col">Code</th><th scope="col">What it is</th>'
                '<th scope="col">Default</th></tr></thead><tbody>' + ''.join(
                    f'<tr><th scope="row">{inline(c)}</th><td data-k="What it is">{inline(wt)}</td><td data-k="Default">{inline(df)}</td></tr>'
                    for c, wt, df in d['lines']) + '</tbody></table>'
                f'<p class="rec" data-k="C1_rec"><strong>The studio recommends:</strong> {e(say("C1_rec", "each line’s default."))}</p>')
    see = SEE.get(did)
    why = say(did + '_why', '')
    whyp = f'<p class="why" data-k="{did}_why">{e(why)}</p>' if why else ''
    seep = f'<p class="seelink"><a href="#{see[0]}" data-k="see_{did}">{e(say("see_" + did, see[1]))}</a></p>' if see else ''
    return (f'<li class="dec" id="d-{did.lower()}"><div class="dec-n" aria-hidden="true">{e(did)}</div><div class="dec-b">'
            f'<h4 class="dec-h"><span class="vh">Item {e(did)}: </span>{inline(d["title"])}</h4>{code_line}{badge}{body}{whyp}{seep}</div></li>')


def sec_decide():
    out = []
    for g, gid in GROUPS:
        items = [card(d) for d in DECISIONS if d['grp'] == g]
        head = SEC10.get('h_' + g, f'Group {g}')
        out.append(f'<section class="grp" aria-labelledby="h-{gid}"><h3 id="h-{gid}" class="grp-h">{inline(head)}</h3>'
                   f'<ol class="decs">{"".join(items)}</ol></section>')
    reply = say('reply', SEC10.get('reply', ''))
    approve = SEC10.get('approve', '')
    named = [d['id'] for d in DECISIONS if d['grp'] == 'B' and d.get('rec')]
    return ('<section aria-labelledby="h-decide" id="decide"><h2 id="h-decide">What you decide</h2>'
            f'<p data-k="decide_intro">{inline(say("decide_intro", SEC10.get("intro", "")))}</p>'
            f'<p class="note" data-k="decide_note">{e(say("decide_note", "The cards carry the Gate 4 report’s section 10 word for word. Each card links to its pictures or figures further down. Every proposal picture is a studio sketch: no file in the guide or the kit has changed."))}</p>'
            f'<p class="note" data-k="decide_map">{e(say("decide_map_a", "Where the report’s sections stand on this board: section 3’s scores in "))}<a href="#scores">the scores and the page weight</a>'
            f'{e(say("decide_map_b", ", section 4’s checks in "))}<a href="#checks">the closing checks</a>{e(say("decide_map_c", ", section 7 in "))}<a href="#tested">Tested and Not tested</a>'
            f'{e(say("decide_map_d", " and section 9 in "))}<a href="#phase5">the Phase 5 proposal</a>. '
            f'{e(say("decide_phone", "On a phone, a picture captioned “true size” shrinks to fit the screen, an 867 px plate to about two-fifths; each picture opens alone at its true size."))}</p>'
            + ''.join(out) +
            '<div class="reply" id="reply"><p class="reply-k">One reply that takes every recommendation</p>'
            f'<p class="reply-t" data-k="reply">“{inline(reply)}”</p>'
            f'<p class="note" data-k="reply_note">{e(say("reply_note", f"Items {listed(named)} change approved work or read one of your answers a new way, so the reply line names them. To answer an item another way, name it and your answer."))}</p>'
            + (f'<p class="note" data-k="approve"><strong>What you approve at this gate.</strong> {inline(say("approve", approve))}</p>' if approve else '')
            + '</div></section>')


# ================================================================ panel 2: B1, R16-13 as a studio sketch

def log_fact(k, pat):
    m = re.search(pat, I['logs'][k])
    return m.group(1) if m else None


def sec_b1():
    T, P = R1613 / 'today/exports', R1613 / 'proposed/exports'
    back = '20261209_Explainer-Library-Hours-Back-Proof-1632x2112.png'
    slide = '20261209_Slide-Library-Budget-1-Data-1920x1080.png'
    tag_t, tag_p = labels('Today'), labels('Proposed')   # W-2 to W-9: the caption's own sentence says it is a studio sketch
    alt_back_t = ('The back of a producer’s explainer on an invented library budget, under an Illustrative label: the evidence '
                  'line reads Illustration, An invented library budget, for this example, then the chart title Staff hours get 62 '
                  'of the library’s 100 units, the measure line, the reading guide, a bar chart of staff hours 62, books and media '
                  '23 and building 15, the definitions and the sources. No label on the chart says Illustrative data.')
    alt_back_p = ('The same back with the chart label slot: the evidence line reads Illustration, An invented library budget, for '
                  'this example, and ends with a chip reading Illustrative data; the chart title, the bars, the definitions and the '
                  'sources stand where they stood.')
    backs = pair(
        shown(T / back, 'B1-Explainer-Back-Today', say('alt_b1_back_t', alt_back_t),
              tag_t + e(say('cap_b1_back_t', 'A producer’s explainer back, built on the kit as it stands, at true size. ')) + SKETCH,
              dpr=2, words=('Illustration', 'Staff hours'), key='cap_b1_back_t'),
        shown(P / back, 'B1-Explainer-Back-Proposed', say('alt_b1_back_p', alt_back_p),
              tag_p + e(say('cap_b1_back_p', 'The same content file on the kit with the slot, at true size. ')) + SKETCH,
              dpr=2, words=('Illustrative data',), key='cap_b1_back_p'),
        name='The explainer’s back today and with the chart label')
    crop = (128, 140, 1488, 880)   # BM1: the evidence line from the left margin, its chip, the bars and 62 units
    backs_crop = pair(
        shown(T / back, 'B1-Explainer-Back-Chart-Today', say('alt_b1_backc_t', 'A true-size crop of today’s back: the evidence line, Illustration, An invented library budget, for this example, with no chart label, over the chart title and the three bars.'),
              tag_t + e(say('cap_b1_backc_t', 'The evidence line and the chart, at true size. ')) + SKETCH, dpr=2, crop=crop, words=('Illustration',), key='cap_b1_backc_t'),
        shown(P / back, 'B1-Explainer-Back-Chart-Proposed', say('alt_b1_backc_p', 'The same crop with the slot: the evidence line ends with the chip Illustrative data, 6 pt after the grade line, as the research brief sets it; the chart title and the bars stand where they stood.'),
              tag_p + e(say('cap_b1_backc_p', 'The evidence line with its Illustrative data chip, and the chart, at true size. ')) + SKETCH, dpr=2, crop=crop, words=('Illustrative data',), key='cap_b1_backc_p'),
        name='The explainer’s evidence line and chart today and with the label')
    alt_sl_t = ('A data slide on Newsprint headed Library budget, under an Illustrative label: the evidence line reads Illustration, '
                'An invented library budget, for this example, then the title Staff hours get 62 of the library’s 100 units, a bar '
                'chart of staff hours 62, books and media 23 and building 15, and a source line. No label on the chart says Illustrative data.')
    alt_sl_p = ('The same slide with the chart label slot: the evidence line ends with a chip reading Illustrative data, 18 px '
                'after the grade line; the title, the chart and the source line stand where they stood.')
    slides = pair(
        shown(T / slide, 'B1-Slide-Half-Today', say('alt_b1_slide_t', alt_sl_t),
              tag_t + e(say('cap_b1_slide_t', 'A producer’s data slide on the kit as it stands, at half size. ')) + SKETCH,
              scale=0.5, words=('Illustration',), key='cap_b1_slide_t'),
        shown(P / slide, 'B1-Slide-Half-Proposed', say('alt_b1_slide_p', alt_sl_p),
              tag_p + e(say('cap_b1_slide_p', 'The same slide on the kit with the slot, at half size. ')) + SKETCH,
              scale=0.5, words=('Illustrative data',), key='cap_b1_slide_p'),
        name='The data slide today and with the chart label, at half size')
    scrop = (100, 150, 1810, 760)   # BS3: clear of the lockmark above, through 62 units to the slide grid's margin
    slide_crops = (
        shown(T / slide, 'B1-Slide-Chart-Today', say('alt_b1_slidec_t', 'A true-size crop of today’s slide: the evidence line, Illustration, An invented library budget, for this example, with no chart label, the title and the top of the bar chart.'),
              tag_t + e(say('cap_b1_slidec_t', 'The slide’s evidence line and chart, at true size. ')) + SKETCH, crop=scrop,
              short='Today’s slide, its evidence line and chart', words=('Illustration',), key='cap_b1_slidec_t', boxnote=False)
        + shown(P / slide, 'B1-Slide-Chart-Proposed', say('alt_b1_slidec_p', 'The same crop with the slot: the evidence line ends with the chip Illustrative data; the title and the chart stand where they stood.'),
                tag_p + e(say('cap_b1_slidec_p', 'The slide’s evidence line with its Illustrative data chip, at true size. ')) + SKETCH, crop=scrop,
                short='The proposed slide, its evidence line and chart', words=('Illustrative data',), key='cap_b1_slidec_p', boxnote=False))
    ends_t = log_fact('today', r'A91 data: the evidence line on one line, its words ending at ([\d.]+) px')
    ends_p = log_fact('proposed', r'A91 data: the evidence line on one line, its words ending at ([\d.]+) px')
    faults = ' '.join(re.findall(r'(\d+) fault\(s\)', I['logs']['proposed']))
    nf = sum(int(x) for x in faults.split()) if faults else None
    # the A45 to A49 proof: the five-piece run on the patched kit, and A48 alone on each kit
    run5 = R1613 / 'a45-49/exports'
    files = sorted(p.name for p in run5.iterdir() if p.is_file() and not is_manifest(p.name))
    same = [f for f in files if (EXP / f).exists() and sha(run5 / f) == sha(EXP / f)]
    differ = [f for f in files if f not in same]
    a48 = sorted(p.name for p in (R1613 / 'a48-patched/exports').iterdir() if not is_manifest(p.name))
    a48_same = [f for f in a48 if sha(R1613 / 'a48-patched/exports' / f) == sha(EXP / f)]
    if len(a48_same) != len(a48):
        sys.exit('A48 alone on the patched kit: not every file byte for byte')
    proof = say('b1_proof', (
        f'Built on the patched kit in scratch, A45 to A49 match the exports of record byte for byte in {num(len(same))} of their '
        f'{num(len(files))} files. The poster’s press PDF matched in every byte but its three identifiers, which the press step '
        'seeds from the browser’s intermediate PDF, and that intermediate differs from run to run. Built again alone on the same '
        f'patched kit, A48’s {num(len(a48))} files match byte for byte, as they do on the kit without the patch, so every approved '
        'export of chapter 25 stays byte for byte with the slot in place.'))
    if differ and not all('Poster-Hearing-Workshop-Press' in f for f in differ):
        sys.exit(f'A45 to A49 on the patched kit: unexpected differences {differ}')
    return ('<section aria-labelledby="h-x-b1" id="x-b1"><h2 id="h-x-b1">B1: R16-13, a chart label for a producer’s explainer and data slide</h2>'
            f'<p class="code" data-k="codes_B1">{e(code_words("B1", ["R16-13", "PT16-1", "EN15c-1", "DR-360", "DR-455"]))}</p>'
            f'<p data-k="b1_intro">{inline(say("b1_intro", "A producer’s explainer back and data slide print the chart kit’s drawing alone, so a chart of invented data carries no “Illustrative data” on the chart itself; the piece carries its Illustrative label at the kicker and the section label. The research brief has a `chart_label` slot that prints the label at the end of the evidence line. The sketch gives the explainer’s back and the data slide the same slot, in a scratch copy of the kit: the label sits where the research brief sets it, at the end of the evidence line, in the piece’s own label chip, and the evidence line and the chart keep their places."))}</p>'
            f'<p data-k="b1_how">{inline(say("b1_how", "How it was made: two content files from the README’s recipes, A90 (an explainer on an invented library, chat 15c’s worked example with an id of its own) and A91 (one data slide on the same invented budget), each naming `chart_label` as Illustrative data, built twice in scratch, on the kit as it stands and on the kit with the slot. Only a piece whose words name `chart_label` draws it, so A45 and A47 draw what they drew."))}</p>'
            '<h3 id="b1-back">The explainer’s back</h3>' + backs_crop + backs +
            '<h3 id="b1-slide">The data slide</h3>' + slides + slide_crops +
            '<h3 id="b1-proof">What the sketch proves</h3><ul class="plain">'
            f'<li data-k="b1_build">{e(say("b1_build", f"Both pieces built at {nf if nf is not None else "an uncounted number of"} faults on the patched kit, as on the kit as it stands, and both reading PDFs pass veraPDF’s PDF/UA-1. With the chip, the slide’s evidence line stays on one line: its words end at {cn(ends_p)} px, inside the slide grid’s margin at 1,800 px, and at {cn(ends_t)} px without the chip."))}</li>'
            f'<li data-k="b1_proof">{e(proof)}</li>'
            f'<li data-k="b1_readme">{e(say("b1_readme", "Not in the sketch: the README’s two recipes would name the key, and the change would be made in Phase 5’s first chat if you approve it (DR-455)."))}</li>'
            '</ul></section>')


# ================================================================ panel 3: B2, CL16-1

def sec_b2():
    J = I['cl161']
    a, p = J['approved'], J['proposed']
    clauses = lambda x: ''.join(f'<li>Clause {e(r["clause"])}, test {r["test"]}: {e(r["description"])}; {n(r["failed_checks"])} '
                                f'{"check" if r["failed_checks"] == 1 else "checks"} failed</li>' for r in x['failed_rules']) or '<li>None</li>'
    rows = (f'<tr><th scope="row">veraPDF, PDF/UA-1</th><td data-k="Today">{e("Fails" if not a["compliant"] else "Passes")}</td><td data-k="Proposed">{e("Passes" if p["compliant"] else "Fails")}</td></tr>'
            f'<tr><th scope="row">Clauses failed</th><td data-k="Today"><ul class="plain">{clauses(a)}</ul></td><td data-k="Proposed"><ul class="plain">{clauses(p)}</ul></td></tr>'
            f'<tr><th scope="row">Bytes</th><td data-k="Today" class="tab">{n(a["bytes"])}</td><td data-k="Proposed" class="tab">{n(p["bytes"])}</td></tr>'
            f'<tr><th scope="row">SHA-256</th><td data-k="Today"><code>{e(a["sha256"][:16])}…</code></td><td data-k="Proposed"><code>{e(p["sha256"][:16])}…</code></td></tr>')
    # the contact sheet: A43's six pages from today's export at 96 dpi, each at a quarter of its pixels
    pages = sorted(A43_PAGES.glob('page-*.png'), key=lambda q: int(re.search(r'(\d+)', q.stem).group(1)))
    ims = [Image.open(q).convert('RGB') for q in pages]
    k = 0.25
    tw, th = round(ims[0].width * k), round(ims[0].height * k)
    gap = 16
    sheet = Image.new('RGB', (3 * tw + 2 * gap, 2 * th + gap), (220, 217, 210))
    for i, im in enumerate(ims):
        sheet.paste(im.resize((tw, th), Image.LANCZOS), ((i % 3) * (tw + gap), (i // 3) * (th + gap)))
    fn, w, h = save_webp(None, 'B2-A43-Six-Pages', im=sheet)
    f = fig(fn, w, h, say('alt_b2_sheet', 'A43, the LinkedIn document on household income by fifth of households in 2025, its six pages in two rows of three at a quarter of their size: the cover, then the pages of its chart and its reading, each on Newsprint.'),
            labels('Today') + e(say('cap_b2_sheet', f'A43’s six pages from today’s export, each {n(ims[0].width)} by {n(ims[0].height)} px at 96 dpi, shown at a quarter of that size. The proposed file’s six pages are identical to these pixel for pixel, in all four channels (the main session’s proof).')),
            words=('A43',), key='cap_b2_sheet')
    return ('<section aria-labelledby="h-x-b2" id="x-b2"><h2 id="h-x-b2">B2: CL16-1, the LinkedIn document and PDF/UA-1</h2>'
            f'<p class="code" data-k="codes_x-b2">{e(code_words("x-b2", ["CL16-1", "DR-371", "DR-455", "D4-1363"]))}</p>'
            f'<p data-k="b2_intro">{e(say("b2_intro", "A43, the LinkedIn document, was built in chat 14 as a tagged PDF and approved on board 2, before chat 15’s tools brought PDF/UA-1, the accessible PDF standard, to the reading PDFs. The closing checks found that it fails two of veraPDF’s PDF/UA-1 clauses. The fix adds to its build the PDF/UA step chapters 24 and 25’s reading PDFs already run. The main session proved it in a scratch copy of the project; no new build was made for this board."))}</p>'
            '<table class="stack b2"><thead><tr><th scope="col">The file</th><th scope="col">Today</th><th scope="col">Proposed</th></tr></thead><tbody>'
            + rows + '</tbody></table>'
            f'<ul class="plain"><li data-k="b2_change">{inline(say("b2_change", "The change: the kit’s document renderer, `document.mjs`, adds `--ua` to its call of `pdf_tags.py`. That step marks the file as PDF/UA-1, marks the content outside the tags as artifacts and tags the links’ contents, as chapters 24 and 25’s reading PDFs already run it (15a-119)."))}</li>'
            f'<li data-k="b2_baseline">{inline(say("b2_baseline", "The baseline: the scratch copy built without the change writes the approved file byte for byte, so the one added step is the whole difference."))}</li>'
            f'<li data-k="b2_pixels">{inline(say("b2_pixels", "The pages: drawn at 96 dpi, the six pages of both files measure " + ("1,080 by 1,350 px" if "1,080 by 1,350" in J["pixels"] else "the same") + " and match pixel for pixel in all four channels."))}</li></ul>'
            + row(f) + '</section>')


# ================================================================ panel 4: what changed since each board

ANSWERS = [   # the read's twelve answers (DR-442 to DR-453), found by the words each one wrote
    ('DR-442', lambda c, r, b, a: c == '26' and r == '26.8' and 'Inter' in a and 'arrow' in a),
    ('DR-443', lambda c, r, b, a: c == 'front' and 'in chapters 20 to 25' in a),
    ('DR-451', lambda c, r, b, a: r == '16.10' and 'above the caption zone' in a),
    ('DR-444', lambda c, r, b, a: r in ('16.10', '16.11', '23.11') and ('caption zone' in a or 'caption-safe' in b)),
    ('DR-445', lambda c, r, b, a: c == '06'),
    ('DR-446', lambda c, r, b, a: c == '25' and (r == '' and 'Each printed piece' in a or 'Set every Letter piece' in a)),
    ('DR-449', lambda c, r, b, a: r == '25.1' and re.match(r'^[12] ', a or '') is not None),
    ('DR-447', lambda c, r, b, a: c in ('24', '25') and 'live area' in a.lower() and ('live line' in b.lower() or '0.5 in line' in b)),
    ('DR-448', lambda c, r, b, a: r == '22.10'),
    ('DR-450', lambda c, r, b, a: r == '23.4'),
    ('DR-452', lambda c, r, b, a: r == '20.10'),
    ('DR-453', lambda c, r, b, a: '13.333' in a),
]
BLOCK = r'(?:p|li|td|th|h[1-6]|figcaption|dt|dd|caption|summary|div|section|article|figure|tr|br|ol|ul|table|header|footer|nav|blockquote|pre|label|button|legend)'


def page_units(path):
    """A page's visible text, block by block, each with its chapter and rule: no style, script, drawing or template."""
    t = path.read_text(encoding='utf-8')
    t = re.sub(r'<(style|script|svg|template|noscript|title)\b.*?</\1\s*>', ' ', t, flags=re.S | re.I)
    t = re.sub(r'<!--.*?-->', ' ', t, flags=re.S)
    body = t[t.find('<body'):]
    out, buf = [], []
    ch, rule = 'front', ''

    def flush():
        s = re.sub(r'\s+', ' ', html.unescape(''.join(buf))).strip()
        if s:
            out.append((ch, rule, s))
        buf.clear()
    for tok in re.split(r'(<[^>]+>)', body):
        if tok.startswith('<'):
            m = re.match(r'<section class="chapter[^"]*" id="[^"]+"[^>]*data-chapter="(\d+)"', tok)
            if m:
                flush()
                ch, rule = m.group(1), ''
            m = re.match(r'<div class="rule" id="[^"]+" data-rule="([^"]+)"', tok)
            if m:
                flush()
                rule = m.group(1)
            if re.match(r'</?' + BLOCK + r'\b', tok, flags=re.I):
                flush()
            elif re.match(r'<(a|span)\b', tok) and buf and buf[-1] and not re.search(r'[\s(\[“‘/]$', buf[-1]):
                buf.append(' ')   # an inline run (a chip, a link) set apart from the word before it
        else:
            buf.append(tok)
    flush()
    return out


def trim_pair(b, a, ctx=10):
    """The words that differ, with a few words of context on each side."""
    bw, aw = b.split(' '), a.split(' ')
    i = 0
    while i < min(len(bw), len(aw)) and bw[i] == aw[i]:
        i += 1
    j = 0
    while j < min(len(bw), len(aw)) - i and bw[-1 - j] == aw[-1 - j]:
        j += 1
    s = max(0, i - ctx)
    def part(ws):
        end = len(ws) - j
        core = ws[s:min(len(ws), end + ctx)]
        return ('… ' if s else '') + ' '.join(core) + (' …' if end + ctx < len(ws) else '')
    return part(bw) if b else '', part(aw) if a else ''


def text_changes():
    cache = BB / 'textdiff.json'
    key = f'v3-{V20.stat().st_size}-{V21.stat().st_size}'
    if cache.exists():
        c = json.loads(cache.read_text())
        if c.get('key') == key:
            return c['rows']
    ua, ub = page_units(V20), page_units(V21)
    la = [f'{c}|{r}|{s}' for c, r, s in ua]
    lb = [f'{c}|{r}|{s}' for c, r, s in ub]
    rows = []
    for op, i1, i2, j1, j2 in difflib.SequenceMatcher(None, la, lb, autojunk=False).get_opcodes():
        if op == 'equal':
            continue
        A_, B_ = ua[i1:i2], ub[j1:j2]
        m = min(len(A_), len(B_))
        for k in range(m):
            rows.append([B_[k][0], B_[k][1], A_[k][2], B_[k][2]])
        # blocks with no partner, one row for each rule, their texts in order with a slash between them
        for side, rest in ((0, A_[m:]), (1, B_[m:])):
            grp = []
            for c, r, s in rest:
                if grp and grp[-1][0] == (c, r):
                    grp[-1][1].append(s)
                else:
                    grp.append(((c, r), [s]))
            for (c, r), ss in grp:
                rows.append([c, r, '' if side else ' / '.join(ss), ' / '.join(ss) if side else ''])
    cache.write_text(json.dumps({'key': key, 'rows': rows}, ensure_ascii=False))
    return rows


OVERLAY_GONE = {'25.3': 'CD15d-M1', '25.8': '15c-GC-2'}   # BS4: the plates whose overlay and keys went


def answer_of(c, r, b, a):
    for dr, f in ANSWERS:
        try:
            if f(c, r, b, a):
                return dr
        except Exception:
            pass
    return ''


def cap(name):
    p = CAPS / f'{name}.png'
    if not p.exists():
        sys.exit(f'the capture {name} is missing; run the captures (builder/caps/gate4_capture.cjs)')
    return p


def stacked(*figs):
    return '<div class="stackpair">' + ''.join(figs) + '</div>'


def ba(fid, title, alt_b, alt_a, cap_b, cap_a, key, words_b=(), words_a=()):
    return stacked(
        shown(cap(f'before-{fid}'), f'Changed-{key}-Board-3', say(f'alt_{key}_b', alt_b), labels('Board 3') + e(say(f'cap_{key}_b', cap_b)),
              words=words_b, key=f'cap_{key}_b'),
        shown(cap(f'after-{fid}'), f'Changed-{key}-V21', say(f'alt_{key}_a', alt_a), labels('Version 21') + e(say(f'cap_{key}_a', cap_a)),
              words=words_a, key=f'cap_{key}_a'))


def sec_changed():
    C = I['caps']
    h = ['<h3 id="ch-plates">The plates that changed to the eye</h3>']
    h.append(ba('s-25-3-correct', 'Rule 25.3’s plate at board 3 and on version 21',
                'Rule 25.3’s correct plate at board 3 with its switch on: the explainer’s front and back with the live area drawn, its key 1 inside the back’s bar chart beside two value labels.',
                'Rule 25.3’s correct plate on version 21: the explainer’s front and back with no switch and no overlay; the back’s chart shows its six bars and their values alone.',
                'Rule 25.3’s plate with its switch ticked, at 1,440 px, true size.',
                'The same plate with no overlay (CD15d-M1), at 1,440 px, true size.', '253', ('1',), ()))
    h.append(ba('s-25-7-correct', 'Rule 25.7’s plate at board 3 and on version 21',
                'Rule 25.7’s correct plate at board 3 with its switch on: one tall poster with a photograph placeholder under its headline, the live area drawn, and the distance table under it.',
                'Rule 25.7’s correct plate on version 21 with both switches on: the printed poster with no photograph and its headline at 288 pt, then the photograph form with its labeled frame, each named under its frame with its legend, 1 Live area, and the distance table under them.',
                'Rule 25.7’s plate with its switch ticked, at 1,440 px, true size.',
                'The plate with its two named pieces and their legends, both switches ticked (DR-424, CD15d-S1, CD15d-N1), at 1,440 px, true size.',
                '257', ('placeholder',), ('Printed poster', 'Photograph form', 'Live area')))
    # A48's photograph form with its key on the shorter chip (CD16-M2): the frame cropped from each capture
    pb = C['before-s-25-7-correct']['subs']['posters'][0]
    pa = C['after-s-25-7-correct']['subs']['posters']
    pa = sorted([x for x in pa if x[2] > 300], key=lambda x: x[0])[-1]
    pad = 8
    cb = (max(0, pb[0] - pad), max(0, pb[1] - pad), pb[0] + pb[2] + pad, pb[1] + pb[3] + pad)
    ca = (max(0, pa[0] - pad), max(0, pa[1] - pad), pa[0] + pa[2] + pad, pa[1] + pa[3] + pad)
    kb, ka_ = pb[2] / 2304, pa[2] / 2304   # the poster is 24 in, 2,304 px at 96 px an inch
    frac = lambda k: {3: 'a third', 4: 'a quarter', 5: 'a fifth', 6: 'a sixth', 7: 'a seventh', 8: 'an eighth'}.get(round(1 / k), f'1/{round(1 / k)}')
    h.append(f'<h4 id="ch-a48" data-k="h_a48">{e(say("h_a48", "The poster’s photograph form and its key (A48)"))}</h4>'
             f'<p data-k="a48_note">{e(say("a48_note", "The photograph form at board 3 and on version 21, each cropped at true size from its plate above with the switch on. At board 3 the key’s chip broke the ask card’s lower rule. On version 21 the key stands at the photograph frame’s lower right, on a chip 321 px tall in the poster’s pixels that keeps the frame’s foot line whole (CD16-S1, CD16-M2)."))}</p>'
             + pair(shown(cap('before-s-25-7-correct'), 'Changed-A48-Photo-Board-3', say('alt_a48_b', 'The poster’s photograph form at board 3 with its switch on, at a third of its true size on the page: the live area drawn, its key 1 on a chip at the foot.'),
                          labels('Board 3') + e(say('cap_a48_b', f'The photograph form, cropped from its plate at 1,440 px, where the poster draws at about {frac(kb)} of its true size.')), crop=cb, words=(), key='cap_a48_b'),
                    shown(cap('after-s-25-7-correct'), 'Changed-A48-Photo-V21', say('alt_a48_a', 'The photograph form on version 21 with its switch on: the labeled frame for a commissioned picture under the headline, the live area drawn, its key 1 on a shorter chip clear of the frame’s foot line.'),
                          labels('Version 21') + e(say('cap_a48_a', f'The photograph form, cropped from its plate at 1,440 px, where the poster draws at about {frac(ka_)} of its true size.')), crop=ca, words=(), key='cap_a48_a'),
                    name='A48’s photograph form at board 3 and on version 21'))
    h.append(ba('s-25-1-correct', 'Rule 25.1’s plate at board 3 and on version 21',
                'Rule 25.1’s correct plate at board 3 with its switch on: A45’s grid proof, the twelve columns drawn, and the type samples.',
                'Rule 25.1’s correct plate on version 21 with its switch on: the live area drawn as key 1 and the twelve columns as key 2, with the legend under the frame reading 1 Live area and 2 Twelve columns, and the samples.',
                'Rule 25.1’s plate with its switch ticked, at 1,440 px, true size.',
                'The plate with keys 1 and 2 and its legend (DR-449), at 1,440 px, true size.', '251', (), ('Live area', 'Twelve columns')))
    sb = C['before-s-25-1-correct']['subs'].get('sample')
    sa = C['after-s-25-1-correct']['subs'].get('sample')
    if sb and sa:
        cr = lambda s_: (max(0, s_[0] - 40), max(0, s_[1] - 24), s_[0] + s_[2] + 60, s_[1] + s_[3] + 40)
        h.append(f'<h4 id="ch-a45" data-k="h_a45">{e(say("h_a45", "The explainer’s Headline sample (A45, CD15d-S2)"))}</h4>'
                 + pair(shown(cap('before-s-25-1-correct'), 'Changed-A45-Sample-Board-3', say('alt_a45_b', 'A45’s Headline sample at board 3, reading Open primaries with a comma after it.'),
                              labels('Board 3') + e(say('cap_a45_b', 'The Headline sample at board 3, cropped at true size.')), crop=cr(sb), words=('Open primaries',), key='cap_a45_b'),
                        shown(cap('after-s-25-1-correct'), 'Changed-A45-Sample-V21', say('alt_a45_a', 'A45’s Headline sample on version 21, reading Open primaries with no comma.'),
                              labels('Version 21') + e(say('cap_a45_a', 'The Headline sample on version 21, cropped at true size.')), crop=cr(sa), words=('Open primaries',), key='cap_a45_a'),
                        name='A45’s Headline sample at board 3 and on version 21'))
    h.append(ba('s-25-8-correct', 'Rule 25.8’s plate at board 3 and on version 21',
                'Rule 25.8’s correct plate at board 3 with its switch, Show the two faces, ticked: the table tent flat, face A upside down above the fold and face B upright below it, and standing, its faces keyed 1 to 4.',
                'Rule 25.8’s correct plate on version 21: the same tent flat and standing, with no switch and no keys.',
                'Rule 25.8’s plate with its switch ticked, at 1,440 px, true size.',
                'The plate with no overlay (15c-GC-2), at 1,440 px, true size.', '258', (), ()))
    h.append(ba('s-25-opener', 'Chapter 25’s opener at board 3 and on version 21',
                'Chapter 25’s opener at board 3: five printed and presented pieces at one scale, the poster with its photograph placeholder.',
                'Chapter 25’s opener on version 21: the same five pieces, the poster in its printed form with no photograph and its larger headline.',
                'Chapter 25’s opener, at 1,440 px, true size.', 'The opener with the printed poster (DR-424), at 1,440 px, true size.', 'Opener', (), ()))
    h.append(ba('s-24-3-correct', 'Rule 24.3’s plate at board 3 and on version 21',
                'Rule 24.3’s correct plate at board 3: the brief’s pages in a row, the folios of the dark pages 4, 8, 14 and 20 set on the dark page’s own ground.',
                'Rule 24.3’s correct plate on version 21: the same pages, each folio on its own Newsprint ground, so the numbers 4, 8, 14 and 20 read.',
                'Rule 24.3’s plate, at 1,440 px, true size.', 'The plate with its folios on Newsprint (15c-GC-3), at 1,440 px, true size.', '243', (), ()))
    h.append('<h4 id="ch-arrow">The arrow in our own font (DR-427)</h4>'
             + row(shown(cap('before-pillars'), 'Changed-Pillars-Board-3', say('alt_pil_b', 'The shell’s pillar row at board 3: Explain, Track, Connect, Act, its arrows drawn in a face the system supplies.'),
                         labels('Board 3') + e(say('cap_pil_b', 'The shell’s pillar row, at true size.')), words=('Explain', 'Track', 'Connect', 'Act'), key='cap_pil_b'),
                   shown(cap('after-pillars'), 'Changed-Pillars-V21', say('alt_pil_a', 'The same row on version 21, its arrows Inter’s own.'),
                         labels('Version 21') + e(say('cap_pil_a', 'The same row, at true size.')), words=('Inter',), key='cap_pil_a'))
             + pair(shown(cap('before-arrow-8x'), 'Changed-Arrow-8x-Board-3', say('alt_arr_b', 'The first arrow of the pillar row at board 3, drawn at eight times its size between the n of Explain and the T of Track: a thin, low arrow from a system face.'),
                          labels('Board 3') + e(say('cap_arr_b', 'One arrow with its neighbours, the row set at eight times its 22 px.')), words=(), key='cap_arr_b'),
                    shown(cap('after-arrow-8x'), 'Changed-Arrow-8x-V21', say('alt_arr_a', 'The same arrow on version 21 at eight times: Inter’s own arrow, its stroke near the weight of the letters beside it.'),
                          labels('Version 21') + e(say('cap_arr_a', 'The same arrow, the row at eight times its size.')), words=('Inter',), key='cap_arr_a'),
                    name='One arrow at eight times, board 3 and version 21'))
    # every text change between the two pages, by script
    rows = text_changes()
    trs = []
    named = set()
    nrow = 0
    for c, r, b, a in rows:
        dr = answer_of(c, r, b, a)
        if dr:
            named.add(dr)
        if b.strip() == a.strip():
            continue   # the same words; only the space between two runs moved
        tb, ta = trim_pair(b, a) if (a and b) else (b, a)
        gone = OVERLAY_GONE.get(r)
        if gone and not a and all(re.fullmatch(r'\d+|Show the .+', x.strip()) for x in b.split(' / ')):
            ta = say('overlay_gone', 'None: removed with the plate’s overlay and its switch') + f' ({gone})'
        chn = 'Front matter' if c == 'front' else f'{c}'
        nrow += 1
        trs.append(f'<tr><th scope="row">{e(chn)}</th><td data-k="Rule">{e(r) if r else '<span class="note">Outside a rule</span>'}</td><td data-k="Board 3">{e(tb) or '<span class="note">None</span>'}</td>'
                   f'<td data-k="Version 21">{e(ta) or '<span class="note">None</span>'}</td><td data-k="Your answer">{e(dr)}</td></tr>')
    miss = [dr for dr, _ in ANSWERS if dr not in named]
    # the exports that changed by a byte since board 3
    exp_rows = []
    for f in sorted(p.name for p in B3EXP.iterdir()):
        if is_manifest(f):
            continue
        g = EXP / f
        if not g.exists():
            exp_rows.append((f, 'gone', ''))
        elif sha(B3EXP / f) != sha(g):
            exp_rows.append((f, n((B3EXP / f).stat().st_size), n(g.stat().st_size)))
    for g in sorted(EXP.iterdir()):
        if not is_manifest(g.name) and not (B3EXP / g.name).exists():
            exp_rows.append((g.name, 'new', n(g.stat().st_size)))
    n_exp = len([p for p in EXP.iterdir() if not is_manifest(p.name)])
    man = [p.name for p in EXP.iterdir() if is_manifest(p.name)]
    man_same = bool(man) and (B3EXP / man[0]).exists() and sha(B3EXP / man[0]) == sha(EXP / man[0])
    exp_table = ('<div class="tablewrap"><table class="stack exps"><thead><tr><th scope="col">Export</th><th scope="col" class="num">Bytes at board 3</th><th scope="col" class="num">Bytes now</th><th scope="col">Why</th></tr></thead><tbody>'
                 + ''.join(f'<tr><th scope="row"><span class="fname">{e(f)}</span></th><td class="num" data-k="Bytes at board 3">{e(x)}</td><td class="num" data-k="Bytes now">{e(y)}</td>'
                           f'<td data-k="Why">{e(say("why_" + why_key(f), why_of(f)))}</td></tr>' for f, x, y in exp_rows)
                 + '</tbody></table></div>')
    return ('<section aria-labelledby="h-changed" id="changed"><h2 id="h-changed">What changed since each board</h2>'
            f'<p data-k="changed_intro">{e(say("changed_intro", "Board 3’s page of record beside version 21, the page of record now, each at 1,440 px and true size: the plates that changed to the eye since board 3, then every text change between the two pages. Board 2’s changes were shown in chat 14d’s what-changed page beside version 18, and board 1’s on board 2."))}</p>'
            + ''.join(h) +
            '<h3 id="ch-text">Every text change between the two pages</h3>'
            f'<p data-k="changed_text">{e(say("changed_text", f"Made by script from each page’s visible text, block by block, with no style, script or drawing: {n(nrow)} changed blocks, each cut to the words that differ with a few words either side. The read’s twelve answers (DR-442 to DR-453) are named beside their rows; an unnamed row comes from board 3’s answers and their apply pass, or from chat 16’s items before the read. The build’s own date and time change on every build."))}</p>'
            + (f'<p class="note">Not found in the text by script: {e(listed(miss))}.</p>' if miss else '')
            + '<div class="tablewrap"><table class="stack changes"><thead><tr><th scope="col">Chapter</th><th scope="col">Rule</th><th scope="col">Board 3</th>'
            '<th scope="col">Version 21</th><th scope="col">Your answer</th></tr></thead><tbody>' + ''.join(trs) + '</tbody></table></div>'
            '<h3 id="ch-exports">The exports that changed since board 3</h3>'
            f'<p data-k="changed_exp">{e(say("changed_exp", f"Board 3’s exports (commit 2a2b5d81) against the exports of record, byte for byte: {num(len(exp_rows))} of the {n(n_exp)} files differ, the manifest is {"unchanged" if man_same else "changed"}, and no file is new or gone."))}</p>'
            + exp_table + '</section>')


# ================================================================ panel 5: the contact sheet

ANCH = {}


# BS2: why each export moved since board 3, from the record: D4-1322 proved the nine pages' and A43's differences are the
# fonts' embedded data alone; for the other PDFs the board's own object comparison finds only the embedded Inter and
# Inter Tight subsets changed, every page's drawing the same (19:45 UTC). BM5 (the creative director's rescore; made by the main
# session, 19:46 UTC): the rows that rest on that comparison say so
WHY = [
    (r'_(Web|Atlas)-.*\.html$', 'web', 'The guide’s Inter and Inter Tight files with Inter’s own arrows (DR-427): only the fonts’ embedded data and their character range changed, 374 bytes a page (D4-1322)'),
    (r'LinkedIn-Document.*\.pdf$', 'a43', 'The same font change (DR-427): one object, the embedded Inter Tight ExtraBold, one byte (D4-1322)'),
    (r'Explainer-Open-Primaries-Grid-Proof', 'grid', 'Rule 25.1’s keys, the live area as 1 and the twelve columns as 2 (DR-449), and the Headline sample without its comma (CD15d-S2)'),
    (r'Poster-Hearing-Workshop', 'poster', 'The printed poster with no photograph (DR-424)'),
    (r'Research-Brief-01-Page-20-Proof', 'p20', 'Page 20’s pillar line with Inter’s own arrows (DR-427), found by the board builder’s comparison in chat 16b'),
    (r'\.pdf$', 'pdf', 'The embedded Inter and Inter Tight subsets alone, the arrow change (DR-427); every page’s drawing is the same, found by the board builder’s comparison in chat 16b'),
]


def why_key(f):
    return next((k for pat, k, _ in WHY if re.search(pat, f)), 'other')


def why_of(f):
    return next((w for pat, _, w in WHY if re.search(pat, f)), 'Not traced by this board')


def chapter_anchors():
    if ANCH:
        return ANCH
    t = V21.read_text(encoding='utf-8')
    out = {}
    for m in re.finditer(r'<section class="chapter[^"]*" id="([^"]+)"[^>]*data-label="([^"]+)" data-chapter="(\d+)"', t):
        out[m.group(3)] = (m.group(1), html.unescape(m.group(2)))
    ANCH.update(out)
    return out


def sec_sheet():
    anchors = chapter_anchors()
    figs = []
    for c in PHASE4_CH:
        aid, label = anchors[c]
        fn, w, h = save_webp(cap(f'after-s-{c}-opener'), f'Sheet-Chapter-{c}-Opener', scale=0.4)
        alt = say(f'alt_sheet_{c}', f'Chapter {label}: its opener plate on version 21 at 1,440 px, at two-fifths of its size.')
        PICS.append((fn, alt, (label.split(' ', 1)[1],)))
        figs.append(f'<figure class="pic sheetfig"><a class="imglink" href="{V21_URL}#{e(aid)}" target="_blank" rel="noopener">'
                    f'<img src="img/{fn}" width="{w}" height="{h}" loading="lazy" decoding="async" alt="{e(alt)}" data-k="alt_sheet_{c}"><span class="vh"> (opens chapter {e(c)} on version 21)</span></a>'
                    f'<figcaption><a href="{V21_URL}#{e(aid)}" target="_blank" rel="noopener">{e(label)}</a></figcaption></figure>')
    return ('<section aria-labelledby="h-sheet" id="sheet"><h2 id="h-sheet">The seven chapters on version 21</h2>'
            f'<p data-k="sheet_intro">{e(say("sheet_intro", "Each Phase 4 chapter’s opener plate as version 21 draws it at 1,440 px, shown at two-fifths of its size. Each picture and name opens its chapter on version 21 of the chapters page."))}</p>'
            '<div class="sheet">' + ''.join(figs) + '</div></section>')


# ================================================================ panel 6: the closing checks

def words_date(iso):
    y, m, d = iso.split('-')
    return f'{B2_MONTHS[int(m) - 1]} {int(d)}, {y}'


def sec_checks():
    J = I['closing']
    W4 = ['1440', '1024', '390', '360']
    trs = []
    for page, d in J['pages'].items():
        axe = sum(len(d[w].get('axe') or []) for w in W4 if w in d)
        dark = sum(len(d[w].get('dark_axe') or []) for w in ('1440', '390') if w in d)
        ovf = sum(int(d[w].get('overflow') or 0) + int(d[w].get('dark_overflow') or 0) for w in W4 if w in d)
        walks = '; '.join(f'{n(int(w))} px: {d[w]["walk"]["stops"]} stops, {d[w]["walk"]["unnamed"]} unnamed, {d[w]["walk"]["unmarked"]} unmarked'
                          for w in ('1440', '390') if w in d and d[w].get('walk'))
        menu = d.get('390', {}).get('menu', {})
        theme = d.get('1440', {}).get('theme', {})
        mt = ('menu ' + ('opened and closed by keyboard, focus returned' if menu.get('menu') == 'walked' and menu.get('closed', {}).get('focus') else str(menu.get('menu')))
              + '; ' + (f'the {theme.get("after_reload")} theme kept after a reload' if theme.get('after_reload') else 'theme ' + str(theme.get('theme'))))
        trs.append(f'<tr><th scope="row"><span class="fname">{e(re.sub(r"^[0-9]{8}_", "", page))}</span></th><td data-k="axe, four widths" class="num">{axe}</td>'
                   f'<td data-k="axe, dark theme" class="num">{dark}</td><td data-k="Sideways scroll" class="num">{ovf}</td><td data-k="Keyboard walk">{e(walks)}</td><td data-k="Menu and theme">{e(mt)}</td></tr>')
    em = J['email']
    erow = ''.join(f'<li>The working email at {w} px: {em[w]["links_off"]} of {em[w]["links_on"]} links with images off, {em[w]["words_lost_with_images_off"]} words lost, '
                   f'{em[w]["alts_empty"]} empty alts, axe {len(em[w]["axe"])}, sideways scroll {em[w]["overflow"]}.</li>' for w in ('600', '375'))
    rd = J['reader']
    rrow = ''.join(f'<li>The report reader at {n(int(w))} px: {len(rd[w]["stops"])} stops, every one named and marked: {e(", ".join(s["name"] for s in rd[w]["stops"]))}; '
                   f'Next turns “{e(rd[w]["turn"]["before"])}” to “{e(rd[w]["turn"]["after"])}”.</li>' for w in ('1440', '390'))
    trow = f'<li>The transcript ({e(J["transcript"]["file"])}): axe {len(J["transcript"]["axe"])}.</li>'
    F = I['fourw']
    frows = []
    for r in F['runs']:
        st = r['structure']
        an = r['anchors']
        ov = r['overflow']
        page_scroll = max(0, int(ov['scrollWidth']) - int(ov['clientWidth']))
        frows.append(f'<tr><th scope="row" class="num">{n(r["width"])} px</th><td class="num" data-k="Rules">{n(st["rules"])}</td>'
                     f'<td class="num" data-k="Specimen stages">{n(r["specimens"]["stages"])}</td><td class="num" data-k="Same-page links">{n(an["links"])}</td>'
                     f'<td class="num" data-k="Broken links">{len(an["broken"])}</td><td class="num" data-k="axe">{r["axe"] if isinstance(r["axe"], int) else len(r["axe"])}</td>'
                     f'<td class="num" data-k="The page scrolls sideways">{page_scroll}</td><td class="num" data-k="Inside scroll regions">{len(ov["overflowing"])}</td></tr>')
    sec4 = I['secs']['4'][1]
    s4_table = sec4.split('### Page weight')[0]
    return ('<section aria-labelledby="h-checks" id="checks"><h2 id="h-checks">The closing checks</h2>'
            f'<p data-k="checks_intro">{e(say("checks_intro", f"A script reads the tables below from the closing checks’ results and the four-width check’s, both run on version 21’s page of record on {words_date(J["ran"][:10])}, {"each a pass with 0 failures" if J["pass"] and F["pass"] and not J["failures"] and not F["failures"] else "one of them failing"}. The report’s section 4 follows, with each check and its result."))}</p>'
            '<h3 id="checks-pages">The nine web and atlas pages</h3>'
            '<div class="tablewrap"><table class="stack"><thead><tr><th scope="col">Page</th><th scope="col">axe, four widths</th><th scope="col">axe, dark theme</th>'
            '<th scope="col">Sideways scroll</th><th scope="col">Keyboard walk</th><th scope="col">Menu and theme</th></tr></thead><tbody>' + ''.join(trs) + '</tbody></table></div>'
            f'<ul class="plain">{erow}{trow}{rrow}</ul>'
            '<h3 id="checks-four">The four-width guide check</h3>'
            '<table class="stack"><thead><tr><th scope="col">Width</th><th scope="col">Rules</th><th scope="col">Specimen stages</th><th scope="col">Same-page links</th>'
            '<th scope="col">Broken links</th><th scope="col">axe</th><th scope="col">The page scrolls sideways, px</th><th scope="col">Inside scroll regions</th></tr></thead><tbody>' + ''.join(frows) + '</tbody></table>'
            f'<p class="note" data-k="four_note">{e(say("four_note", "The page never scrolls sideways at any width: its scroll width equals the window at all four. The last column counts the elements inside chapter 18’s scroll-region and code-block specimens, which scroll sideways on purpose."))}</p>'
            '<h3 id="checks-report">Each check and its result, from the report’s section 4</h3>'
            + md(s4_table, h=4) + gloss_note(md(s4_table), 'gloss_checks') + '</section>')


# ================================================================ panel 7: the scores and the page weight

CRIT = [('craft', 'Cr'), ('clarity', 'Cl'), ('brand_fidelity', 'BF'), ('usefulness', 'U'), ('evidence_honesty', 'EH'), ('accessibility', 'A')]


def under_line(S):
    conf = [x['key'] for x in S['items'] if x['last'].startswith('Chat 16b confirmation')]
    if S['under_4']:
        s = f'{listed(S["under_4"])} last scored under 4 with the creative director'
        return s + (', and each closed on the main session’s look.' if S.get('closed_on_main_session_look') else '.')
    if conf:
        return (f'{listed(conf)}, each last held under 4 by a look, scored 4 or more on all six at the creative director’s '
                'confirmation in this chat.')
    return 'No item stands under 4.'


def sec_scores():
    S = I['scores']
    groups = []
    for it in S['items']:
        if it['board'] not in groups:
            groups.append(it['board'])
    out = []
    for g in groups:
        trs = []
        for it in [x for x in S['items'] if x['board'] == g]:
            sc = it['scores']
            cells = ''.join(f'<td class="num" data-k="{lab}">{sc[k]}</td>' for k, lab in CRIT)
            note = (it.get('note') or '').strip()
            nm = curl(it['name'])
            trs.append(f'<tr><th scope="row">{e(nm)}<span class="iname">{e(it["key"])}</span></th>{cells}'
                       f'<td data-k="Last scored in">{e(curl(it["last"]))}{(" " + e(curl(note))) if note else ""}</td></tr>')
        out.append(f'<h4>{e(g)}</h4><div class="tablewrap"><table class="stack scores7"><thead><tr><th scope="col">Item</th>'
                   + ''.join(f'<th scope="col" class="num">{lab}</th>' for _, lab in CRIT) + '<th scope="col">Last scored in</th></tr></thead><tbody>'
                   + ''.join(trs) + '</tbody></table></div>')
    W = I['br']['weight']
    P = W['projection']['phase_4_built']
    names = {c: lab for c, (_, lab) in chapter_anchors().items()}
    wr = []
    tb = ta = 0
    for c in PHASE4_CH:
        b, a = P[c]['bytes'], P[c]['allocation']
        tb += b
        ta += a
        wr.append(f'<tr><th scope="row">{e(names.get(c, c))}</th><td class="num" data-k="Bytes">{n(b)}</td><td class="num" data-k="Allocation">{n(a)}</td><td class="num" data-k="Share">{round(100 * b / a)} percent</td></tr>')
    wr.append(f'<tr><th scope="row">The seven together</th><td class="num" data-k="Bytes">{n(tb)}</td><td class="num" data-k="Allocation">{n(ta)}</td><td class="num" data-k="Share">{round(100 * tb / ta)} percent</td></tr>')
    wr.append(f'<tr><th scope="row">The page</th><td class="num" data-k="Bytes">{n(W["bytes"])}</td><td class="num" data-k="Allocation">{n(W["limit"])}, the one fixed limit</td><td class="num" data-k="Share">{round(100 * W["bytes"] / W["limit"])} percent</td></tr>')
    parts = ''.join(f'<tr><th scope="row">{e(k.capitalize())}</th><td class="num" data-k="Bytes">{n(v)}</td></tr>' for k, v in W['parts'].items())
    pj = W['projection']
    return ('<section aria-labelledby="h-scores" id="scores"><h2 id="h-scores">The scores and the page weight</h2>'
            '<h3 id="scores-items">Every Phase 4 item’s last score</h3>'
            f'<p data-k="scores_intro">{e(say("scores_intro", f"The table gives each item’s last score from the creative director on six criteria, read by gate_4_scores.py from the score files in time order when this board was built: craft (Cr), clarity (Cl), brand fidelity (BF), usefulness (U), evidence honesty (EH) and accessibility (A). The bar is 4 on each, and {"all " + n(S["count"]) if S["passing"] == S["count"] else n(S["passing"]) + " of the " + n(S["count"])} items meet it on all six."))}</p>'
            f'<p class="note" data-k="scores_under">{e(say("scores_under", under_line(S)))}</p>'
            + ''.join(out) +
            '<h3 id="weight">The page weight</h3>'
            f'<p data-k="weight_intro">{e(say("weight_intro", f"From version 21’s build report: the page is one file under the one fixed limit of 16 MB (DR-271), {n(W["limit"] - W["bytes"])} bytes under it. Every allocation is a figure the build reports; a chapter over its allocation is reported and never stops the build."))}</p>'
            '<table class="stack"><thead><tr><th scope="col">Chapter or part</th><th scope="col" class="num">Bytes</th><th scope="col" class="num">Allocation</th><th scope="col" class="num">Share</th></tr></thead><tbody>'
            + ''.join(wr) + '</tbody></table>'
            '<h4>The page’s shared parts</h4><table class="stack narrow"><thead><tr><th scope="col">Part</th><th scope="col" class="num">Bytes</th></tr></thead><tbody>' + parts + '</tbody></table>'
            f'<p data-k="weight_proj">{e(say("weight_proj", f"With chapters 27 and 28 at Gate 3’s {n(pj["unbuilt"]["27"])} bytes each, the page projects to {n(W["bytes"] + pj["unbuilt"]["27"] + pj["unbuilt"]["28"])} bytes. The build’s own projection reads {n(pj["projected_bytes"])}, because it still counts chapter 24’s unused allocation, {n(pj["held_to_allocation"]["24"])} bytes, as bytes to come."))}</p>'
            '</section>')


# ================================================================ panels 8 and 9: the Phase 5 proposal; Tested and Not tested

def sec_phase5():
    title, body = I['secs']['9']
    h_ = md(body, h=3)
    return (f'<section aria-labelledby="h-phase5" id="phase5"><h2 id="h-phase5">The Phase 5 proposal</h2>'
            f'<p class="note" data-k="phase5_note">{e(say("phase5_note", "The Gate 4 report’s section 9, word for word, as it stands at this build."))}</p>'
            + h_ + gloss_note(h_, 'gloss_phase5') + '</section>')


def board_checks_lines():
    """The board's own checks, as they ran (BOARD_TESTED) and as they did not (BOARD_NOT_TESTED)."""
    C = I['check']
    if C and C.get('body_sha') != I.get('body_sha'):
        C = None   # the check read an earlier build
    tested = [f'The Gate 4 board’s text check on its last build: {e(I.get("text_line", ""))}.']
    if C:
        ran = re.sub(r'^(\d{4})-(\d{2})-(\d{2}) (\d\d:\d\d) UTC$', lambda m: f'{B2_MONTHS[int(m.group(2)) - 1]} {int(m.group(3))}, {m.group(1)}, {m.group(4)} UTC', C['ran'])
        tested.append(e(f'The Gate 4 board in one browser ({ran}), on a copy wrapped as the host wraps it: axe {C["axe_total"]} violations at '
                        f'{listed([n(w) for w in C["widths"]])} px in the light and the dark theme; sideways scroll {C["overflow_total"]}; '
                        f'{C["links"]} in-page links, {C["broken"]} unresolved; {C["imgs"]} pictures, {C["unloaded"]} not loaded, '
                        f'{C.get("sized_off", "an unmeasured number")} drawn off their file’s size at 1,440 px.'))
    tested.append(e('The chart label sketch, R16-13, in a scratch worktree: the explainer back and data slide built at 0 faults on the kit as it stands and with the slot; A45 to A49 built byte for byte on the patched kit (the poster’s press PDF on a second run, its identifiers seeded from a run-to-run intermediate).'))
    not_tested = [e('The board in Safari, Firefox or a screen reader, and at 1,024 px.')]
    if not C:
        not_tested.insert(0, e('The board’s browser check (axe, sideways scroll, links, pictures): not yet run on this build.'))
    return tested, not_tested


def sec_tested():
    title, body = I['secs']['7']
    t, nt = board_checks_lines()
    return (f'<section aria-labelledby="h-tested" id="tested"><h2 id="h-tested">Tested and Not tested</h2>'
            f'<p class="note" data-k="tested_note">{e(say("tested_note", "The Gate 4 report’s section 7, word for word, with this board’s own checks added at the end of each list."))}</p>'
            + md(body, h=3, fill={'BOARD_TESTED': t, 'BOARD_NOT_TESTED': nt}) + '</section>')


# ================================================================ page

CSS_EXTRA = r'''
.stackpair { display: flex; flex-direction: column; gap: 28px; margin: 20px 0 8px }
.stackpair > .pic { display: grid; grid-template-columns: max-content minmax(14rem, 22rem); gap: 8px 24px; align-items: start }
.stackpair > .pic figcaption { margin-top: 0 }
@media (max-width: 1180px) { .stackpair > .pic { display: block } .stackpair > .pic figcaption { margin-top: 8px } }
section > p.code { font: 700 13px/1.4 var(--text); letter-spacing: 0.04em; text-transform: uppercase; color: var(--quiet) }
table.b2 { max-width: 60rem; table-layout: fixed } table.b2 th:first-child { width: 11rem }
td.tab { font-variant-numeric: tabular-nums }
.label { line-height: 1.25 }
.pic img, .scrollbox img { box-sizing: content-box }
.tp { display: grid; grid-template-columns: repeat(auto-fit, minmax(min(260px, 100%), 1fr)); gap: 12px 24px; margin: 8px 0 4px }
.tp-c { border-top: 1px solid var(--rule); padding-top: 8px }
.tp-k { font: 700 13px/1.3 var(--text); letter-spacing: 0.06em; text-transform: uppercase; color: var(--quiet); margin-bottom: 6px }
.sheet { display: grid; grid-template-columns: repeat(auto-fill, minmax(min(347px, 100%), 1fr)); gap: 28px 24px; margin: 20px 0; align-items: start }
.sheet .pic img { max-width: 100%; height: auto }
table.changes td { font-size: 14px }
table.rep { margin-top: 8px }
pre { white-space: pre }
'''


def stackify(body):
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
    nb = [d['id'] for d in DECISIONS if d['grp'] == 'B' and d.get('rec')]
    return ('<!doctype html>\n<html lang="en">\n<head>\n<meta charset="utf-8">\n<title>Oath &amp; Action Edition 06: Gate 4 board</title>\n'
            f'<meta name="claude:search" content="{e(SEARCH)}">\n'
            '<meta name="viewport" content="width=device-width, initial-scale=1">\n'
            '<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>\n'
            '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700&family=Inter+Tight:wght@700;800&display=swap">\n'
            f'<style>{css}</style>\n</head>\n<body>\n<div class="wrap">'
            '<header class="mast"><span class="word" role="img" aria-label="Oath &amp; Action">OATH<span class="amp">&amp;</span>ACTION</span>'
            '<span class="kick">Edition 06, Gate 4, December 9, 2026</span>'
            '<div class="themes" role="group" aria-label="The board’s theme"><button type="button" data-t="auto" aria-pressed="true">Match my device</button>'
            '<button type="button" data-t="light" aria-pressed="false">Light</button><button type="button" data-t="dark" aria-pressed="false">Dark</button></div></header><main>'
            '<p class="kick" style="margin-top:32px">For Dustin Cathcart, Founder and Editor</p>'
            f'<h1 data-k="h1">{e(say("h1", "Gate 4: Phase 4 as built, and the Phase 5 proposal"))}</h1>'
            f'<p class="lede" data-k="lede">{e(say("lede", f"Phase 4 built chapters 16 and 20 to 25 and the application kit behind them. This board sets out what you decide at Gate 4, from the Gate 4 report: {num(len(DECISIONS))} items in three groups, with items {listed(nb)} by name. It then shows only what changed since each board, at true size, with one contact sheet that opens each chapter on version 21, and the checks, the scores and the Phase 5 proposal behind your answer. One reply at the end of the list takes every recommendation."))}</p>'
            '<nav class="toc" aria-label="On this board"><ol>'
            '<li><a href="#decide">What you decide</a></li><li><a href="#reply">The reply</a></li><li><a href="#x-b1">B1: the chart label slot (R16-13)</a></li>'
            '<li><a href="#x-b2">B2: the LinkedIn document’s PDF (CL16-1)</a></li><li><a href="#changed">What changed</a></li><li><a href="#sheet">The seven chapters</a></li>'
            '<li><a href="#checks">The closing checks</a></li><li><a href="#scores">The scores and the weight</a></li>'
            '<li><a href="#phase5">The Phase 5 proposal</a></li><li><a href="#tested">Tested and Not tested</a></li></ol></nav>'
            + body +
            '</main><footer class="foot"><p>Built by <code>work/build/scripts/phase-4/gate4_build.py</code> from the Gate 4 report '
            '(<code>work/ledger/20261209_Gate-4-Report.md</code>) as it stands at this build, version 21’s page of record '
            f'({n(I["br"]["weight"]["bytes"])} bytes) and board 3’s, the exports, the checks’ results and the studio’s sketches made in '
            'scratch. Board builder’s notes: <code>work/handoffs/phase-4/20261209_Chat-16b-Board-Builder-Notes.md</code>.</p></footer></div>\n'
            f'<script>{B2.THEME_JS}</script>\n</body>\n</html>\n')


def check(page_html):
    report = {}
    vis = re.sub(r'<(style|script)\b.*?</\1>', '', page_html, flags=re.S)
    report['dashes'] = len(re.findall('[—–]', vis))
    text = B2.page_text(page_html)
    bad = re.findall(B2.BANNED, text, re.I)
    report['filler'] = sorted(set(b[0] if isinstance(b, tuple) else b for b in bad))
    report['straight'] = [text[max(0, m.start() - 40):m.end() + 20] for m in re.finditer(r"'", text)][:5]
    report['straight'] += ['&#x27; in the page'] if '&#x27;' in re.sub(r'<(style|script)\b.*?</\1>|<code>.*?</code>|<pre\b.*?</pre>|<meta\b[^>]*>', '', page_html, flags=re.S) else []
    report['straight_quotes'] = len(re.findall(r'(?<![=\w])"[A-Za-z]', re.sub(r'<[^>]+>', ' ', re.sub(r'<code>.*?</code>', ' ', vis, flags=re.S))))
    report['markers'] = [m for m in MARKERS if m in re.sub(r'<[^>]+>', ' ', vis)]
    for m in re.finditer(r'<img\b[^>]*>', page_html):
        if not re.search(r'\balt="[^"]{12,}"', m.group(0)):
            sys.exit(f'an image without real alt text: {m.group(0)[:160]}')
    report['alt_words'] = [f'{fn}: {w}' for fn, alt, ws in PICS for w in ws if w.lower() not in alt.lower()]
    refs = set(re.findall(r'(?:src|href)="img/([^"]+)"', page_html))
    files = {p.name for p in IMG.iterdir()}
    missing, unused = refs - files, files - refs
    if missing:
        sys.exit(f'pictures referenced but not written: {sorted(missing)[:5]}')
    for f in unused:
        (IMG / f).unlink()
    hs = [int(h) for h in re.findall(r'<h([1-6])\b', page_html)]
    report['heading_skips'] = [(a, b) for a, b in zip(hs, hs[1:]) if b > a + 1]
    ids = re.findall(r'\bid="([^"]+)"', page_html)
    report['ids_dup'] = sorted({k for k in ids if ids.count(k) > 1})
    report['links_unresolved'] = sorted({a for a in re.findall(r'href="#([^"]*)"', page_html) if a not in ids})
    print('text check:', json.dumps(report, ensure_ascii=False))
    fails = [k for k in ('dashes', 'filler', 'straight', 'straight_quotes', 'markers', 'alt_words', 'heading_skips', 'ids_dup', 'links_unresolved') if report[k]]
    if fails:
        sys.exit(f'the text check fails: {fails}')
    return report


# ================================================================ the text dump for the editor

class Dump(HTMLParser):
    KEEP = {'h1', 'h2', 'h3', 'h4', 'h5', 'p', 'li', 'td', 'th', 'figcaption', 'caption', 'summary', 'a', 'pre', 'button'}

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.sec, self.stack, self.rows = 'top', [], []

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == 'section' and a.get('id'):
            self.sec = a['id']
        if tag == 'img':
            self.rows.append((self.sec, 'alt', a.get('data-k') or a.get('src', ''), a.get('alt', '')))
        if tag in ('style', 'script'):
            self.stack.append([tag, None, [], False])
            return
        if tag in self.KEEP and not (tag == 'a' and any(s[0] in self.KEEP for s in self.stack)):
            self.stack.append([tag, a.get('data-k'), [], False])

    def handle_endtag(self, tag):
        for i in range(len(self.stack) - 1, -1, -1):
            if self.stack[i][0] == tag:
                t, k, buf, child = self.stack.pop(i)
                if t in ('style', 'script'):
                    return
                s = re.sub(r'\s+', ' ', ''.join(buf)).strip()
                if s and not child:   # a block that holds other blocks is dumped as those blocks
                    self.rows.append((self.sec, t, k or '', s))
                for f in self.stack:
                    f[3] = True
                return

    def handle_data(self, data):
        if self.stack:
            if self.stack[-1][0] in ('style', 'script'):
                return
            for s in self.stack:
                s[2].append(data)


def dump_text(page_html):
    d = Dump()
    d.feed(page_html)
    out = ['# The Gate 4 board\'s text, for the editor', '',
           f'Written by `gate4_build.py` from the built page, {PAGE.relative_to(ROOT)}. Each line: the panel (its section id), what the '
           'text is (a heading, a paragraph, a list item, a table cell, a caption or a picture\'s alt) and its key. A key the board '
           'draws through say() can take the editor\'s words in the script\'s EDITOR dict; a line with no key is the Gate 4 report\'s '
           'own words (fix them in the report) or a figure the script reads from the records.', '']
    seen = set()
    for sec, t, k, s in d.rows:
        if (sec, t, k, s) in seen:
            continue
        seen.add((sec, t, k, s))
        out.append(f'- [{sec}] {t}{" " + k if k else ""}: {s}')
    TEXT_DUMP.write_text('\n'.join(out) + '\n', encoding='utf-8')
    return len(out)


def build(args):
    load_inputs()
    load_decisions()
    OUT.mkdir(parents=True, exist_ok=True)
    if IMG.exists():
        shutil.rmtree(IMG)
    IMG.mkdir(parents=True)
    SAVED.clear(), REGIONS.clear(), PAIRS.clear(), PICS.clear(), SAID.clear()
    # two passes: the first writes the page, the text check's line goes into Tested, the second writes it again
    for _ in range(2):
        body = (sec_decide() + sec_b1() + sec_b2() + sec_changed() + sec_sheet() + sec_checks() + sec_scores() + sec_phase5() + sec_tested())
        out = page(stackify(body))
        rep = check(out)
        I['body_sha'] = body_sha(out)
        I['text_line'] = (f'0 em or en dashes, 0 filler or corporate words, 0 straight quotes, every picture’s alt at 12 characters '
                          f'or more and carrying its named words, no heading skips, no duplicate ids, every in-page link resolving')
        PICS.clear(), REGIONS.clear(), PAIRS.clear()
    PAGE.write_text(out)
    files = [p for p in OUT.rglob('*') if p.is_file()]
    size = sum(p.stat().st_size for p in files)
    if size > LIMIT_BYTES or len(files) > LIMIT_FILES:
        sys.exit(f'the board folder holds {len(files)} files and {size:,} bytes, past {LIMIT_FILES} files or {LIMIT_BYTES:,} bytes')
    nd = dump_text(out)
    (BB / 'build-report.json').write_text(json.dumps({'files': len(files), 'bytes': size, 'page_bytes': len(out.encode()), 'check': rep,
                                                       'scores': I['scores_line'], 'said': SAID}, indent=1, ensure_ascii=False))
    print('wrote', PAGE.relative_to(ROOT), f'{len(out.encode()):,} bytes;', f'{len(list(IMG.iterdir()))} pictures;',
          f'folder {len(files)} files, {size:,} bytes; text dump {nd} lines at {TEXT_DUMP}')


# ================================================================ the board's own browser check

CHECK_JS = r'''// The Gate 4 board's check (gate4_build.py --check), run from work/build (playwright and axe-core resolve there).
// One browser, one tab at a time, on a copy of the page wrapped as the host wraps it.
const { chromium } = require('playwright');
const fs = require('fs'), path = require('path');
const cfg = JSON.parse(fs.readFileSync(process.argv[2], 'utf8'));
const axeSrc = fs.readFileSync(cfg.axe, 'utf8');
(async () => {
  const browser = await chromium.launch();
  const res = { ran: new Date().toISOString(), runs: [] };
  try {
    for (const w of cfg.widths) for (const scheme of ['light', 'dark']) {
      const ctx = await browser.newContext({ viewport: { width: w, height: 900 }, deviceScaleFactor: 1, colorScheme: scheme, reducedMotion: 'reduce' });
      const p = await ctx.newPage();
      await p.goto('file://' + cfg.page, { waitUntil: 'load', timeout: 180000 });
      await p.evaluate(async () => { for (const i of document.images) { i.loading = 'eager'; } await Promise.all([...document.images].map((i) => i.complete ? 0 : new Promise((r) => { i.onload = i.onerror = r; }))); });
      await p.addScriptTag({ content: axeSrc });
      const axe = await p.evaluate(async () => { const r = await axe.run(document, { resultTypes: ['violations'] }); return r.violations.map((v) => `${v.id} (${v.nodes.length}): ${v.nodes.slice(0, 2).map((x) => x.target.join(' ')).join('; ')}`); });
      const o = await p.evaluate(() => {
        const ids = new Set([...document.querySelectorAll('[id]')].map((e) => e.id));
        const links = [...document.querySelectorAll('a[href^="#"]')];
        const imgs = [...document.images];
        const de = document.documentElement;
        return { overflow: de.scrollWidth - de.clientWidth, links: links.length, broken: links.filter((a) => !ids.has(decodeURIComponent(a.getAttribute('href').slice(1)))).map((a) => a.getAttribute('href')),
          imgs: imgs.length, unloaded: imgs.filter((i) => !i.naturalWidth).map((i) => i.getAttribute('src')),
          // BM3: at the widest window each picture draws at its width attribute, its border outside it
          sized_off: innerWidth >= 1440 ? imgs.filter((i) => Math.abs(i.clientWidth - +i.getAttribute('width')) > 0.5).map((i) => `${i.getAttribute('src')} ${i.clientWidth} for ${i.getAttribute('width')}`) : [],
          theme: getComputedStyle(document.body).backgroundColor };
      });
      res.runs.push({ width: w, scheme, axe, ...o });
      console.log(`${w} ${scheme}: axe ${axe.length}, overflow ${o.overflow}, links ${o.links} (${o.broken.length} broken), pictures ${o.imgs} (${o.unloaded.length} not loaded, ${o.sized_off.length} off their size)`);
      await ctx.close();
    }
  } finally { await browser.close(); }
  fs.writeFileSync(cfg.out, JSON.stringify(res, null, 1));
})();
'''

# the host's base-style wrapper (364 bytes on the chapters page, D4-1368), as chat 14's progress page emulated it
HOST_HEAD = ('<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">'
             '<style>:root{color-scheme:light;padding-top:env(safe-area-inset-top);padding-bottom:env(safe-area-inset-bottom)}'
             'body{margin:0;font:14px system-ui,sans-serif}img{max-width:100%}[hidden]{display:none!important}</style>')


def browser_check(args):
    words = subprocess.run(['bash', str(GATE)], capture_output=True, text=True).stdout.strip()
    print('browsers.sh:', words)
    if 'OK to open one' not in words:
        sys.exit('the browser gate says wait; run again later')
    CHECK_DIR.mkdir(parents=True, exist_ok=True)
    src = PAGE.read_text(encoding='utf-8')
    wrapped = src.replace('<head>\n', '<head>\n' + HOST_HEAD + f'<base href="file://{OUT}/">\n', 1)
    wp = CHECK_DIR / 'wrapped.html'
    wp.write_text(wrapped, encoding='utf-8')
    js = CHECK_DIR / 'gate4_check.cjs'
    js.write_text(CHECK_JS)
    cf = CHECK_DIR / 'gate4_check.json'
    raw = CHECK_DIR / 'check-raw.json'
    cf.write_text(json.dumps({'page': str(wp), 'widths': [1440, 390, 360], 'out': str(raw),
                              'axe': str(ROOT / 'work/build/node_modules/axe-core/axe.min.js')}))
    tmp = CHECK_DIR / 'tmp'
    tmp.mkdir(exist_ok=True)
    r = subprocess.run(['node', str(js), str(cf)], cwd=ROOT / 'work/build', env=dict(__import__('os').environ, TMPDIR=str(tmp)))
    if r.returncode or not raw.exists():
        sys.exit('the browser check did not finish')
    R = json.loads(raw.read_text())
    runs = R['runs']
    summ = {'ran': R['ran'][:16].replace('T', ' ') + ' UTC', 'widths': sorted({x['width'] for x in runs}, reverse=True),
            'axe_total': sum(len(x['axe']) for x in runs), 'overflow_total': sum(max(0, x['overflow']) for x in runs),
            'links': runs[0]['links'], 'broken': max(len(x['broken']) for x in runs), 'imgs': runs[0]['imgs'],
            'unloaded': max(len(x['unloaded']) for x in runs), 'sized_off': max(len(x.get('sized_off', [])) for x in runs), 'runs': runs, 'page_sha256': hashlib.sha256(src.encode()).hexdigest(),
            'body_sha': body_sha(src)}
    (CHECK_DIR / 'check-results.json').write_text(json.dumps(summ, indent=1))
    print(json.dumps({k: v for k, v in summ.items() if k != 'runs'}))
    bad = summ['axe_total'] or summ['overflow_total'] or summ['broken'] or summ['unloaded'] or summ['sized_off']
    sys.exit(1 if bad else 0)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--check', action='store_true', help='build, then run the board’s browser check on the wrapped copy and build again with its result')
    a = ap.parse_args()
    build(a)
    if a.check:
        try:
            browser_check(a)
        finally:
            build(a)   # Tested names the check as it ran


if __name__ == '__main__':
    main()
