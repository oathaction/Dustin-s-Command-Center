"""The fresh-eyes elevation board: what Dustin decides after the panel's review, shown by sight (DR-460; brief
work/handoffs/fresh-eyes/20261209_Board-Brief.md, section 6; D5-18).

Nine panels, in this order: what you decide (the report's section 8); what the brand says to a stranger today (section 2,
with pictures of today's work); the ten moves (section 3), each with its sketches, today beside the proposed; approved
work by name, one card for each B decision the report lists; locked identity by name, one card for each C decision; the
path to 5 (section 4's scorecard, with the creative director's projection beside the main session's when its file
exists); inside approved scope, the holds and the declines (section 5's other tables); the register's triage, the cost
and the plan (sections 6 and 7); Tested and Not tested (section 8, with the board's own checks).

Usage, from the project folder:
  python3 -I work/build/scripts/fresh-eyes/elevation_board_build.py            the page
  python3 -I work/build/scripts/fresh-eyes/elevation_board_build.py --check    then the board's own checks in one browser

It is written in the form of work/build/scripts/phase-4/gate4_build.py and takes that script's page frame, themes, Markdown
reader and browser check by import. On every build it reads the report (work/ledger/20261209_Fresh-Eyes-Elevation-Report.md),
the synthesis map, the three builders' manifests (work/boards/fresh-eyes/sketches-screens.json, -print.json and
-identity.json) and, when it exists, work/handoffs/fresh-eyes/20261209_CD-Projected-Scores.json. None of the report's
words is copied into this file: a change to the report reaches the board at the next build. A manifest or a picture that
is not there yet is drawn as a labeled gap and never stops the build.

It writes one file, work/boards/fresh-eyes/20261209_Fresh-Eyes-Elevation-Board.html. It never writes, moves or removes a
picture: the three builders own img/. Its check files and the board's text for the editor go to scratch (OA_BOARD_SCRATCH,
or the chat's scratch folder, or a temporary folder).

The second form opens one browser, only when the chat's browser gate prints "OK to open one", on a copy of the page
wrapped as the host wraps it: axe at 1440, 390 and 360 px in the light and the dark theme, no sideways scroll, every
in-page link resolving, every picture loaded. Every proposal picture is a studio sketch: no file in the guide, the kit
or the exports has changed.
"""
import argparse
import hashlib
import html
import json
import os
import re
import subprocess
import sys
import tempfile
from pathlib import Path

sys.dont_write_bytecode = True   # the import below must leave no file in the repository
from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'phase-4'))
import gate4_build as G4   # Gate 4's board: its Markdown reader, table stacking, host wrapper and browser check

B2 = G4.B2                 # board 2's approved form: its CSS, theme script, token reader and banned-word list

ROOT = Path(__file__).resolve().parents[4]
OUT = ROOT / 'work/boards/fresh-eyes'
PAGE = OUT / '20261209_Fresh-Eyes-Elevation-Board.html'
REPORT = ROOT / 'work/ledger/20261209_Fresh-Eyes-Elevation-Report.md'
HO = ROOT / 'work/handoffs/fresh-eyes'
MAP = HO / '20261209_Synthesis-Map.json'
CD = HO / '20261209_CD-Projected-Scores.json'
MANIFESTS = {'screens': OUT / 'sketches-screens.json', 'print': OUT / 'sketches-print.json', 'identity': OUT / 'sketches-identity.json'}
_CHAT = Path('/tmp/claude-0/s/609202627849/scratchpad/fe')
SCRATCH = Path(os.environ.get('OA_BOARD_SCRATCH') or (_CHAT / 'sketch/screens/w/board' if _CHAT.exists() else Path(tempfile.gettempdir()) / 'oa-elevation-board'))
GATE = Path(os.environ.get('OA_BROWSER_GATE') or (_CHAT / 'browsers.sh' if (_CHAT / 'browsers.sh').exists() else ROOT / 'work/build/scripts/phase-4/browsers_gate.sh'))
CHECK_DIR = SCRATCH / 'check'
TEXT_DUMP = SCRATCH / '20261209_Elevation-Board-Text.md'

# The brief's three slices (its section 4): which builder owes a decision's sketch, for the label on a gap.
SLICES = {'screens': 'B01 B02 B03 B04 B05 B06 B07 B08 B09 B10 B15 B16 B21 B23 B31 B32 B33'.split(),
          'print': 'B11 B13 B24 B25 B26 B28 B29 B39'.split(), 'identity': 'B30 C1 C2 C3 C4 C5 C6'.split()}
TODAY_PICKS = ['B01', 'B05', 'B10', 'B13']   # panel 2's pictures of today's work, each the first Today picture of its decision

SEARCH = ('A private review board for the Oath & Action brand guide, Edition 06, after a panel of thirteen simulated specialists read the '
          'whole rebuild. It lists the decisions Dustin Cathcart answers by name and shows each proposal as a studio sketch '
          'beside today’s work. Nothing in the guide, the kit or the exports has changed.')

e = html.escape
n, num, listed = B2.n, B2.num, B2.listed
curl, table_rows = G4.curl, G4.table_rows


def tidy(h):
    """A straight apostrophe or quote the Markdown reader left (before an ellipsis, say), curled; code keeps its own."""
    out, code = [], 0
    for part in re.split(r'(<[^>]+>)', h):
        if part.startswith('<'):
            m = re.match(r'<(/?)(code|pre)\b', part)
            if m:
                code += -1 if m.group(1) else 1
        elif not code:
            part = part.replace("'", '\u2019').replace('&#x27;', '\u2019').replace('"', '\u201d').replace('&quot;', '\u201d')
        out.append(part)
    return ''.join(out)


def inline(t):
    return tidy(G4.inline(t))

SAID = {}      # every board-written line, by key (the editor's words land in EDITOR)
EDITOR = {}    # the editor's words for the board, by key, once they are written
GAPS = []      # every labeled gap the page drew
PICS = 0
I = {}


def say(key, draft):
    v = EDITOR.get(key) or draft
    SAID[key] = v
    return v


def md(block, h=3):
    return tidy(G4.md(block, h=h).replace(' aria-label="The package’s tree"', ' aria-label="Code"'))


# ================================================================ the report, the map and the manifests, read at each build

def sections(t):
    secs = {}
    for m in re.finditer(r'^## (\d+)\. (.+?)\n(.*?)(?=^## \d+\. |\Z)', t, flags=re.S | re.M):
        secs[m.group(1)] = (m.group(2).strip(), m.group(3))
    return secs


def subsections(block):
    """A section's text before its first ### heading, then each ### heading with its text."""
    parts = re.split(r'(?m)^### (.+)\n', block)
    out = [(None, parts[0])]
    for i in range(1, len(parts), 2):
        out.append((parts[i].strip(), parts[i + 1]))
    return out


def blocks(text):
    """A text as its blocks in order: ('table', lines), ('list', lines), ('quote', line) or ('p', line)."""
    out, lines, i = [], text.splitlines(), 0
    while i < len(lines):
        s = lines[i].strip()
        if not s:
            i += 1
        elif s.startswith('|'):
            j = i
            while j < len(lines) and lines[j].strip().startswith('|'):
                j += 1
            out.append(('table', '\n'.join(lines[i:j])))
            i = j
        elif re.match(r'^(\d+\.|-) ', s):
            j = i
            while j < len(lines) and (re.match(r'^(\d+\.|-) ', lines[j].strip()) or lines[j].startswith('   ')):
                j += 1
            out.append(('list', '\n'.join(lines[i:j])))
            i = j
        elif s.startswith('> '):
            out.append(('quote', s[2:]))
            i += 1
        else:
            out.append(('p', s))
            i += 1
    return out


def load():
    I['report'] = REPORT.read_text(encoding='utf-8')
    I['secs'] = sections(I['report'])
    I['map'] = json.loads(MAP.read_text(encoding='utf-8')) if MAP.exists() else {'bundles': {}, 'findings': {}, 'moves': {}}
    I['entries'], I['missing_manifests'] = [], []
    for name, p in MANIFESTS.items():
        try:
            for x in json.loads(p.read_text(encoding='utf-8')):
                x['_by'] = name
                I['entries'].append(x)
        except (OSError, ValueError) as ex:
            I['missing_manifests'].append((name, 'not written yet' if isinstance(ex, OSError) else 'not readable as JSON at this build'))
    try:
        I['cd'] = json.loads(CD.read_text(encoding='utf-8')) if CD.exists() else None
    except ValueError:
        I['cd'] = None
    try:
        C = json.loads((CHECK_DIR / 'check-results.json').read_text())
    except (OSError, ValueError):
        C = None
    I['check'] = C
    # the reviewers' names, from the table in the report's section 1 (rows that open "FEn, name")
    I['who'] = {}
    for kind, b in blocks(I['secs'].get('1', ('', ''))[1]):
        if kind == 'table':
            for r in table_rows(b)[1:]:
                m = re.match(r'(FE\d+), (.+)', r[0])
                if m:
                    I['who'][m.group(1)] = m.group(2)
    load_decisions()
    I['reply_sets'] = reply_sets()


DEC = {}       # code -> {code, grp, title, names, panel, rec, today, proposed}
DEC_HEADS = {}  # grp -> the report's own column heads for the decisions table and the brief table
DEC_TEXT = {}  # grp -> the subsection's heading, its text before the tables and its paragraphs after them
OTHER5 = []    # section 5's other subsections, in order (panel 7)


def load_decisions():
    DEC.clear(), DEC_HEADS.clear(), DEC_TEXT.clear(), OTHER5.clear()
    title, text = I['secs'].get('5', ('', ''))
    for head, body in subsections(text):
        m = re.match(r'Package ([BC])\b', head or '')
        if not m:
            OTHER5.append((head, body))
            continue
        grp, before, after, seen = m.group(1), [], [], False
        for kind, b in blocks(body):
            rows = table_rows(b) if kind == 'table' else None
            if rows and rows[0][0] == '#' and len(rows[0]) >= 5:
                seen = True
                DEC_HEADS.setdefault(grp, {})['main'] = rows[0]
                for r in rows[1:]:
                    DEC[r[0]] = {'code': r[0], 'grp': grp, 'title': r[1], 'names': r[2], 'panel': r[3], 'rec': r[4], 'today': None, 'proposed': None}
            elif rows and rows[0][0] == '#' and len(rows[0]) == 3:
                seen = True
                DEC_HEADS.setdefault(grp, {})['brief'] = rows[0]
                for r in rows[1:]:
                    if r[0] in DEC:
                        DEC[r[0]]['today'], DEC[r[0]]['proposed'] = r[1], r[2]
            elif kind == 'p' and re.fullmatch(r'\*\*[^*]+\*\*.*', b) and seen and not after and 'brief' not in DEC_HEADS.get(grp, {}):
                pass   # the bold line that heads the brief table
            else:
                (after if seen else before).append((kind, b))
        DEC_TEXT[grp] = (head, before, after)


def render(bl):
    return md('\n\n'.join(b for _, b in bl)) if bl else ''


def expand(text):
    """The decision codes a run of the report's words names, with each "B01 to B19" opened into its codes."""
    out = []
    for m in re.finditer(r'\b([BC])(\d+)(?: to ([BC])(\d+))?', text):
        a, b = int(m.group(2)), int(m.group(4) or m.group(2))
        w = len(m.group(2))
        out += [f'{m.group(1)}{str(i).zfill(w)}' for i in range(a, b + 1)]
    return [c for c in out if c in DEC]


def reply_sets():
    """From the report's reply line: the codes it takes as recommended, and the codes it names apart after them."""
    title, text = I['secs'].get('8', ('', ''))
    q = re.search(r'(?m)^> (.+)$', text)
    if not q:
        return set(), set()
    line = q.group(1)
    cut = line.rfind('as recommended')
    return set(expand(line[:cut] if cut > 0 else line)), set(expand(line[cut:]) if cut > 0 else [])


def standing(d):
    """How a decision stands in the reply line: 'rec' (taken as recommended), 'alone' (named apart), 'no' (not
    recommended: its recommendation cell opens with No) or 'out' (left out for another reason, such as a hold)."""
    rec, alone = I['reply_sets']
    if d['code'] in rec:
        return 'rec'
    if d['code'] in alone:
        return 'alone'
    return 'no' if re.match(r'No\b', d['rec']) else 'out'


# ================================================================ pictures and sketches

def gap(what, who=None):
    GAPS.append(what)
    return (f'<div class="slot gap"><p class="slot-k">Not here yet</p><p>{e(what)}'
            + (f' The {e(who)} builder draws it.' if who else '') + '</p></div>')


COLW = 1408    # the column a 1440 px window gives the pictures
GAP = 24       # between two pictures of one row


def size_of(p):
    """A picture's drawn size in CSS px (half its pixels, or its own pixels where its manifest line says so); None if
    its file is not there or cannot be read."""
    f = OUT / p.get('file', '')
    if not p.get('file') or not f.is_file():
        return None
    try:
        with Image.open(f) as im:
            pw, ph = im.size
    except OSError:
        return None
    own = 'its own pixels' in p.get('shown_at', '')
    return (pw, ph) if own else (round(pw / 2), round(ph / 2))


def picture(p, alt, kind, reduced=None, brief=None):
    global PICS
    label = p.get('label') or kind
    wh = size_of(p)
    if not wh:
        return gap(f'The picture “{label}” ({p.get("file") or "no file named"}) is not in the board’s folder, or could not be read, at this build.')
    w, h = wh
    shown = p.get('shown_at', '')
    shown = re.sub(r'^(?:half its pixels|its own pixels):\s*', '', shown)    # the editor's ES-3: say the size, and leave the file's pixels out
    if kind == 'Today' and re.match(r'Today\b', label or ''):    # the editor's ES-1: the chip already says Today
        label = re.sub(r'^Today[:,.]?\s*', '', label)
        label = label[:1].upper() + label[1:]
    cls = ' class="px"' if 'one pixel' in shown else ''
    PICS += 1
    alt = p.get('alt') or alt
    chip = f'<span class="label">{e(kind)}</span><span class="vh">. </span>'
    stop = lambda t: '' if (not t.strip() or t.rstrip().endswith(('.', '?', '”'))) else '.'
    if brief is not None:
        cap = chip + brief
    else:
        cap = chip + inline(label) + stop(label)
        if reduced:
            cap += (f' <span class="note">{e(say("k_reduced", "Reduced here to stand side by side, about"))} {reduced} {e(say("k_reduced2", "percent at a 1440 px window; it opens alone at full size."))}'
                    + (f' {e(say("k_full", "At its stated size:"))} {inline(shown)}{stop(shown)}' if shown else '') + '</span>')
        elif shown:
            cap += f' <span class="note">{e(say("k_shown", "Shown at"))} {inline(shown)}{stop(shown)}</span>'
    return (f'<figure class="pic" style="--w:{w}px"><a class="imglink" href="{e(p["file"])}" target="_blank" rel="noopener">'
            f'<img src="{e(p["file"])}" width="{w}" height="{h}" loading="lazy" decoding="async" alt="{e(alt)}"{cls}>'
            f'<span class="vh"> (opens the picture alone)</span></a><figcaption>{cap}</figcaption></figure>')


def side_alt(x, side, i, p):
    base = x.get('alt_today' if side == 'today' else 'alt_proposed') or ''
    label = p.get('label') or ''
    if i == 0 and base:
        return base
    return f'{label}. One of the pictures of the sketch “{x.get("title", "")}”; the first picture’s description sets out the change.'


def views_of(x):
    """A sketch's pictures as views, each one row: today's picture first, then each proposed picture of the same view.
    A manifest may name a picture's view ("view"); otherwise a proposed picture joins today's picture of its own place
    in the list when their pixel widths match, or the first of today's pictures of its width, or a row of its own width."""
    T = [('today', i, p) for i, p in enumerate(x.get('today') or [])]
    P = [('proposed', i, p) for i, p in enumerate(x.get('proposed') or [])]
    if any('view' in p for _, _, p in T + P):
        rows, order = {}, []
        for it in T + P:
            k = it[2].get('view') or f'_{it[0]}{it[1]}'
            if k not in rows:
                rows[k] = []
                order.append(k)
            rows[k].append(it)
        return [rows[k] for k in order]
    wid = lambda p: (p.get('px') or [0])[0]
    rows, extra = [[t] for t in T], []
    for it in P:
        _, j, p = it
        if j < len(T) and wid(T[j][2]) == wid(p):
            rows[j].append(it)
            continue
        r = next((r for r in rows if wid(r[0][2]) == wid(p)), None) or next((r for r in extra if wid(r[0][2]) == wid(p)), None)
        if r is not None:
            r.append(it)
        else:
            extra.append([it])
    return rows + extra


def row_html(x, row):
    """One view as one or more rows. Wide strips stand in a column, so the eye runs down them. Two pictures that are
    too wide for the column stand side by side reduced, and say so; three or more hold their row at three quarters of
    their size or more, or start a new row."""
    sized = [(it, size_of(it[2])) for it in row]
    fig = lambda it, red=None: picture(it[2], side_alt(x, it[0], it[1], it[2]), 'Today' if it[0] == 'today' else 'Studio sketch', reduced=red)
    known = [(it, wh) for it, wh in sized if wh]
    if any(w >= 900 and h <= 0.45 * w for _, (w, h) in known):
        return '<div class="cmp col">' + ''.join(fig(it) for it, _ in sized) + '</div>'
    out, chunk = [], []

    def total(c):
        return sum(w for _, (w, h) in c) + GAP * (len(c) - 1)

    def flush():
        if not chunk:
            return
        t = total(chunk)
        if t <= COLW or len(chunk) == 1:   # one picture wider than the column draws at the column's width, as its line says
            out.append('<div class="cmp">' + ''.join(fig(it) for it, _ in chunk) + '</div>')
        else:
            red = round(100 * (COLW - GAP * (len(chunk) - 1)) / sum(w for _, (w, h) in chunk))
            out.append('<div class="cmp fit">' + ''.join(fig(it, red) for it, _ in chunk) + '</div>')
        chunk.clear()
    for it, wh in sized:
        if not wh:
            flush()
            out.append('<div class="cmp">' + fig(it) + '</div>')
            continue
        trial = chunk + [(it, wh)]
        if len(trial) > 2 and total(trial) > COLW / 0.75:
            flush()
        chunk.append((it, wh))
    flush()
    return ''.join(out)


def pictures(x, first_only=False):
    rows = views_of(x)
    if first_only:
        first = rows[:1]
        if first:
            r = first[0]
            t = [it for it in r if it[0] == 'today'][:1]
            pr = [it for it in r if it[0] == 'proposed'][:1]
            first = [t + pr]
        rows = first
    return ''.join(row_html(x, r) for r in rows if r)


def sketch(x, h=4, full=True, anchor=False):
    sid = f' id="s-{e(x["id"].lower())}"' if anchor else ''
    out = [f'<div class="sk"{sid}><h{h}>{inline(x.get("title", x["id"]))}</h{h}>']
    out.append(pictures(x, first_only=not full))
    if x.get('caption'):
        out.append(f'<p class="skcap">{inline(x["caption"])}</p>')
    if full:
        if x.get('fits'):
            out.append(f'<p class="note"><strong>{e(say("k_fits", "Does it fit as specified?"))}</strong> {inline(x["fits"])}</p>')
        if x.get('how_made'):
            out.append(f'<p class="note"><strong>{e(say("k_made", "How it was made."))}</strong> {inline(x["how_made"])}</p>')
    else:
        pass
    out.append('</div>')
    return ''.join(out)


def entries_for(code):
    return [x for x in I['entries'] if x.get('decision') == code or code in (x.get('also') or [])]


def owes(code):
    return next((k for k, v in SLICES.items() if code in v), None)


# ================================================================ panels

def code_links(body):
    """Each decision code in the page's words links to its card (outside links, code, headings, summaries and its own card)."""
    codes = sorted(DEC, key=len, reverse=True)
    if not codes:
        return body
    rx = re.compile(r'(?<![\w-])(' + '|'.join(map(re.escape, codes)) + r')(?![\w-])')
    out, skip, own = [], 0, None
    for part in re.split(r'(<[^>]+>)', body):
        if part.startswith('<'):
            m = re.match(r'<(/?)(a|code|h[1-6]|summary|button|figcaption|pre|title|nav)\b', part)
            if m:
                skip += -1 if m.group(1) else 1
            m = re.match(r'<article class="dcard[^"]*" id="d-([a-z0-9]+)"', part)
            if m:
                own = m.group(1).upper()
            elif part.startswith('</article'):
                own = None
            out.append(part)
        elif skip > 0:
            out.append(part)
        else:
            out.append(rx.sub(lambda m: m.group(0) if m.group(1) == own else f'<a href="#d-{m.group(1).lower()}">{m.group(1)}</a>', part))
    return ''.join(out)


def sec_decide():
    title, text = I['secs'].get('8', ('', ''))
    sub = next(((h, b) for h, b in subsections(text) if re.search(r'(?m)^> ', b)), None)
    out = [f'<section aria-labelledby="h-decide" id="decide"><h2 id="h-decide">{e(say("h_decide", "What you decide"))}</h2>']
    if not sub:
        out.append(gap('The report’s section 8 holds no reply line at this build.'))
        return ''.join(out) + '</section>'
    bl = blocks(sub[1])
    qi = next(i for i, (k, _) in enumerate(bl) if k == 'quote')
    reply = bl[qi][1]
    reply_k = re.sub(r'[*:]', '', bl[qi - 1][1]).strip() if qi and bl[qi - 1][0] == 'p' else ''
    body = bl[:qi - 1] if reply_k else bl[:qi]
    # the block that names one decision alone (B20): its bold paragraph, its numbered courses and the paragraphs under them
    solo = next((i for i, (k, b) in enumerate(body) if k == 'p' and re.match(r'\*\*(B\d\d|C\d)\b', b)), None)
    main, alone = (body[:solo], body[solo:]) if solo is not None else (body, [])
    if main and main[0][0] == 'p' and not main[0][1].startswith('**'):
        out.append(f'<p class="lede">{inline(main[0][1])}</p>')
        main = main[1:]
    out.append(f'<div class="reply" id="reply"><p class="reply-k">{e(curl(reply_k))}</p><p class="reply-t">{inline(reply)}</p>'
               f'<p class="note">{e(say("reply_note", "Each code in this line links to its card on this board. Every proposal on the board is a studio sketch: nothing in the guide, the kit or the exports changes until you answer."))}</p></div>')
    out.append(render(main))
    # the choices the recommendation makes: the codes the report names after the word "choices"
    ch = []
    for k, b in main:
        m = re.search(r'\bchoices\b(.*?)(?:\. |$)', b)
        if m:
            ch = [c for c in re.findall(r'\b(B\d\d|C\d)\b', m.group(1)) if c in DEC]
    if ch:
        out.append(f'<h3 id="h-choices">{e(say("h_choices", f"The {num(len(ch))} choices the recommendation makes for you"))}</h3>'
                   f'<p class="note">{e(say("choices_note", "Each line gives the decision’s name and the studio’s recommendation as the report writes them. Each card shows the options drawn."))}</p>'
                   '<ul class="plain choices">' + ''.join(f'<li><strong>{c}, {inline(DEC[c]["title"])}.</strong> {inline(DEC[c]["rec"])}</li>' for c in ch) + '</ul>')
    # the counts by package: section 5's first table
    t5 = next((b for k, b in blocks(subsections(I['secs'].get('5', ('', ''))[1])[0][1]) if k == 'table'), None)
    if t5:
        out.append(f'<h3 id="h-counts">{e(say("h_counts", "The plan’s packages, by count"))}</h3>' + md(t5))
    left = [d for d in DEC.values() if standing(d) in ('no', 'out')]
    if left:
        out.append(f'<div class="solo apart" id="left-out"><p class="tag">{e(say("left_tag", "Set apart: the reply line leaves these out"))}</p>'
                   f'<h3 id="h-left">{e(say("h_left", "Not in the reply line"))}</h3><ul class="plain">'
                   + ''.join(f'<li><strong>{d["code"]}, {inline(d["title"])}.</strong> '
                             + inline(d['rec']) + '</li>' for d in left)
                   + '</ul></div>')
    if alone:
        code = re.match(r'\*\*(B\d\d|C\d)', alone[0][1]).group(1)
        d = DEC.get(code, {})
        out.append(f'<div class="solo" id="alone"><p class="tag">{e(say("solo_tag", "Set apart: “as recommended” never reaches this one"))}</p>'
                   f'<h3 id="h-alone">{code}{": " + inline(d["title"]) if d else ""}</h3>' + render(alone)
                   + (f'<p class="note"><a href="#d-{code.lower()}">{e(say("solo_link", "Its card, with what it names and the panel’s words"))}</a></p>' if d else '') + '</div>')
    return ''.join(out) + '</section>'


def sec_stranger():
    title, text = I['secs'].get('2', ('', ''))
    out = [f'<section aria-labelledby="h-stranger" id="stranger"><h2 id="h-stranger">{inline(title) if title else "Today"}</h2>']
    figs = ''
    for code in TODAY_PICKS:
        x = next((x for x in entries_for(code) if x.get('today')), None)
        if x:
            figs += picture(x['today'][0], side_alt(x, 'today', 0, x['today'][0]), 'Today',
                            brief=f'{inline(DEC[code]["title"]) if code in DEC else ""}. {e(say("stranger_cap", "Reduced here. It stands at its stated size on its card,"))} <a href="#d-{code.lower()}">{code}</a>.')
    if figs:
        out.append(f'<p class="note">{e(say("stranger_note", "Pictures of today’s work, as the kit draws it now, each reduced to one row. Each stands again beside its studio sketch on its card."))}</p><div class="cmp todayrow">{figs}</div>')
    else:
        out.append(gap('No picture of today’s work is in the manifests at this build.'))
    out.append(md(text))
    return ''.join(out) + '</section>'


def sec_moves():
    title, text = I['secs'].get('3', ('', ''))
    subs = subsections(text)
    out = [f'<section aria-labelledby="h-moves" id="moves"><h2 id="h-moves">{inline(title) if title else "The ten moves"}</h2>']
    for kind, b in blocks(subs[0][1]):
        m = re.match(r'\*\*(\d+)\. (.+?)\*\*\s*(.*)$', b) if kind == 'p' else None
        if not m:
            out.append(md(b))
            continue
        no = int(m.group(1))
        out.append(f'<div class="move" id="move-{no}"><h3><span class="dn">{no}</span> {inline(m.group(2).rstrip("."))}</h3><p>{inline(m.group(3))}</p>')
        xs = [x for x in I['entries'] if x.get('move') == no]
        codes = [c for c, v in I['map'].get('bundles', {}).items() if v.get('move') == no and c in DEC]
        drawn = {c for x in xs for c in [x.get('decision')] + list(x.get('also') or [])}
        if xs:
            out.append(sketch(xs[0], h=4, full=False))
            cards = []
            for c in codes:
                k = len(entries_for(c))
                if k:
                    cards.append(f'<a href="#d-{c.lower()}">{c}</a> ({num(k)})')
            if cards:
                out.append(f'<p class="note">{e(say("k_move_cards", "Each sketch of this move stands once, on its decision’s card. The cards, with their count of sketches"))}: ' + ', '.join(cards) + '.</p>')
        owed = [c for c in codes if c not in drawn and I['map']['bundles'][c].get('sketch') and owes(c)]
        if owed:
            out.append(gap(f'No sketch for {listed(owed)} is in the manifests at this build.'))
        out.append('</div>')
    for head, body in subs[1:]:
        out.append(f'<h3>{inline(head)}</h3>' + md(body, h=4))
    return ''.join(out) + '</section>'


def findings_block(d):
    F = I['map'].get('findings', {})
    ids = (I['map'].get('bundles', {}).get(d['code'], {}).get('members')) or re.findall(r'FE\d+-\d+', d['panel'])
    rows = []
    for fid in ids:
        f = F.get(fid)
        if not f:
            continue
        who = I['who'].get(f.get('who') or fid.split('-')[0], '')
        rows.append(f'<p class="fnd"><strong>{e(fid)}</strong>{", " + inline(who) if who else ""}. {inline(f.get("elevation", ""))}</p>')
    if not rows:
        return ''
    return (f'<details class="txt"><summary>{e(say("k_words", "The panel’s own words for the proposal"))} ({num(len(rows))} {"finding" if len(rows) == 1 else "findings"})</summary>'
            + ''.join(rows) + '</details>')


def card(d, tag, alone=None):
    H = DEC_HEADS.get(d['grp'], {})
    main, brief = H.get('main', ['', '', '', '', '']), H.get('brief', ['', '', ''])
    code = d['code']
    st = standing(d)
    tag2 = {'no': say('k_notrec', 'Not recommended'), 'out': say('k_out', 'Left out of the reply line'), 'alone': say('k_yours', 'Yours alone: “as recommended” never reaches this one')}.get(st)
    out = [f'<article class="dcard{" apartcard" if st in ("no", "out") else ""}" id="d-{code.lower()}" aria-labelledby="h-{code.lower()}"><p class="tag">{e(tag)}</p>'
           + (f'<p class="tag tag2">{e(tag2)}</p>' if tag2 else '')
           + f'<h3 id="h-{code.lower()}"><span class="dn">{code}</span> {inline(d["title"])}</h3>'
           f'<p class="names"><strong>{inline(main[2])}:</strong> {inline(d["names"])}</p>']
    if d['today'] or d['proposed']:
        out.append(f'<div class="tp"><div class="tp-c"><p class="tp-k">{inline(brief[1])}</p><p>{inline(d["today"] or "")}</p></div>'
                   f'<div class="tp-c"><p class="tp-k">{inline(brief[2])}</p><p>{inline(d["proposed"] or "")}</p></div></div>')
    xs = entries_for(code)
    for x in xs:
        out.append(sketch(x, h=4, full=True, anchor=x.get('decision') == code))
    if not xs:
        wants = I['map'].get('bundles', {}).get(code, {}).get('sketch')
        who = owes(code)
        if who:
            out.append(gap(f'The sketch for {code} is not in the {who} builder’s manifest at this build.', who))
        else:
            out.append(f'<p class="listed"><span class="label">{e(say("k_listed", "Listed without a drawing"))}</span> '
                       + e(say('k_listed_note', 'The board’s brief asked its builders for no sketch of this decision. Its words above, from the report’s table, and the panel’s words below carry it.')) + '</p>')
    out.append(f'<p class="panel"><strong>{inline(main[3])}:</strong> {inline(d["panel"])}</p>')
    if alone:
        out.append(f'<div class="courses"><p class="note">{e(say("k_alone", "This decision carries no recommendation inside “as recommended”. Its options, as the report sets them out:"))}</p>{alone}</div>')
    else:
        out.append(f'<p class="rec"><strong>{inline(main[4])}:</strong> {inline(d["rec"])}</p>')
    out.append(findings_block(d))
    out.append('</article>')
    return ''.join(out)


def alone_block():
    """The decision the report sets apart (B20): its code and its courses, from section 8."""
    title, text = I['secs'].get('8', ('', ''))
    sub = next(((h, b) for h, b in subsections(text) if re.search(r'(?m)^> ', b)), None)
    if not sub:
        return None, ''
    bl = blocks(sub[1])
    qi = next(i for i, (k, _) in enumerate(bl) if k == 'quote')
    body = bl[:qi - 1] if qi and bl[qi - 1][0] == 'p' and bl[qi - 1][1].startswith('**') else bl[:qi]
    solo = next((i for i, (k, b) in enumerate(body) if k == 'p' and re.match(r'\*\*(B\d\d|C\d)\b', b)), None)
    if solo is None:
        return None, ''
    return re.match(r'\*\*(B\d\d|C\d)', body[solo][1]).group(1), render(body[solo:])


def sec_cards(grp, sid, h2, tag, lede):
    head, before, after = DEC_TEXT.get(grp, (None, [], []))
    out = [f'<section aria-labelledby="h-{sid}" id="{sid}"><h2 id="h-{sid}">{e(h2)}</h2><p class="note">{e(lede)}</p>']
    if not head:
        out.append(gap(f'The report’s section 5 holds no table for package {grp} at this build.'))
        return ''.join(out) + '</section>'
    out.append(render(before))
    ds = [d for d in DEC.values() if d['grp'] == grp]
    out.append('<nav class="toc cardtoc" aria-label="' + e(h2) + ', by code"><ol>' + ''.join(f'<li><a href="#d-{d["code"].lower()}">{d["code"]}</a></li>' for d in ds) + '</ol></nav>')
    acode, ablock = alone_block()
    for d in ds:
        out.append(card(d, tag, alone=ablock if d['code'] == acode else None))
    out.append(render(after))
    return ''.join(out) + '</section>'


def norm(s):
    return re.sub(r'[^a-z0-9]+', ' ', s.lower().replace('’', "'")).strip()


def sec_scores():
    title, text = I['secs'].get('4', ('', ''))
    out = [f'<section aria-labelledby="h-scores" id="scores"><h2 id="h-scores">{inline(title) if title else "The path to 5"}</h2>']
    cd = {norm(x.get('item', '')): x for x in (I['cd'] or {}).get('items', [])}
    used = set()
    crit = ['craft', 'clarity', 'brand_fidelity', 'usefulness', 'evidence_honesty', 'accessibility']
    done = False
    for head, body in subsections(text):
        if head:
            out.append(f'<h3>{inline(head)}</h3>')
        for kind, b in blocks(body):
            rows = table_rows(b) if kind == 'table' else None
            six = rows and len(rows) > 2 and sum(bool(re.fullmatch(r'(\d ){5}\d', c)) for c in rows[1]) >= 1
            if not (six and cd and not done):
                out.append(md(b))
                continue
            H = rows[0]
            at = max(i for i, c in enumerate(rows[1]) if re.fullmatch(r'(\d ){5}\d', c))   # the last column of six scores: after the plan
            pairs = [(r[at], ' '.join(str(cd[norm(r[0])].get(k, '')) for k in crit)) for r in rows[1:] if norm(r[0]) in cd]
            if pairs and all(a == b for a, b in pairs):
                # the report's own column already is the creative director's forecast: print the table as it stands
                done = True
                used.update(norm(r[0]) for r in rows[1:])
                out.append(md(b) + f'<p class="note">{e(say("cd_same", "Checked at this build: the creative director’s forecast file holds the same six figures as the table’s forecast column for"))} '
                           f'{num(len(pairs))} {e(say("cd_same2", "of its rows, matched by name"))}{"" if len(pairs) == len(rows) - 1 else e(say("cd_same3", "; the other rows have no row of that name in the file"))}.</p>')
                continue
            done = True
            cdh = say('cd_head', 'The creative director’s projection')
            th = ''.join(f'<th scope="col">{inline(c)}</th>' + (f'<th scope="col">{e(cdh)}</th>' if i == at else '') for i, c in enumerate(H))
            trs = []
            for r in rows[1:]:
                x = cd.get(norm(r[0]))
                if x:
                    used.add(norm(r[0]))
                    cell = ' '.join(str(x.get(k, '')) for k in crit) + (f'<span class="iname">{inline(x["note"])}</span>' if x.get('note') else '')
                else:
                    cell = e(say('cd_none', 'No row of this name in the creative director’s file'))
                tds = ''.join(f'<td data-k="{e(G4.plain(H[i + 1]))}">{inline(c)}</td>' + (f'<td data-k="{e(cdh)}">{cell}</td>' if i + 1 == at else '') for i, c in enumerate(r[1:]))
                trs.append(f'<tr><th scope="row">{inline(r[0])}</th>{tds}</tr>')
            out.append(f'<div class="tablewrap"><table class="stack rep scorecard"><thead><tr>{th}</tr></thead><tbody>{"".join(trs)}</tbody></table></div>')
            left = [x for k, x in cd.items() if k not in used]
            if left:
                out.append(f'<p class="note">{e(say("cd_left", "Rows in the creative director’s file that match no row of the report’s table by name"))}: '
                           + '; '.join(f'{inline(x.get("item", ""))}, ' + ' '.join(str(x.get(k, '')) for k in crit) for x in left) + '.</p>')
    out = [re.sub(r'<td([^>]*)>((?:\d ){5}\d)</td>', r'<td\1><span class="six">\2</span></td>', x) for x in out]   # six scores stay on one line
    if not I['cd']:
        out.append(f'<p class="note">{e(say("cd_missing", "The creative director’s projection file is not written at this build, so the table shows the main session’s projection alone."))}</p>')
    elif not done:
        out.append(gap('The report’s section 4 holds no scorecard table this script can read at this build.'))
    return ''.join(out) + '</section>'


def sec_scope():
    out = [f'<section aria-labelledby="h-scope" id="scope"><h2 id="h-scope">{e(say("h_scope", "Inside approved scope, the holds and the declines"))}</h2>'
           f'<p class="note">{e(say("scope_note", "The report’s section 5, outside its two tables of named decisions, word for word."))}</p>']
    extra = [x for x in I['entries'] if not any(c in DEC for c in [x.get('decision')] + list(x.get('also') or []))]
    first = True
    for head, body in OTHER5:
        if head is None:
            bl = [(k, b) for k, b in blocks(body)]
            t = next((i for i, (k, _) in enumerate(bl) if k == 'table'), None)
            if t is not None:
                bl = bl[:t - 1 if t and bl[t - 1][0] == 'p' and len(bl[t - 1][1]) < 400 else t] + bl[t + 1:]   # its counts table stands in panel 1
            out.append(render(bl))
            continue
        out.append(f'<h3>{inline(head)}</h3>' + md(body, h=4))
        if first and extra:
            out.append(f'<h4>{e(say("h_scope_sk", "Sketches of inside-scope changes"))}</h4>' + ''.join(sketch(x, h=5, full=True, anchor=True) for x in extra))
            first = False
    return ''.join(out) + '</section>'


def sec_plan():
    out = [f'<section aria-labelledby="h-plan" id="plan"><h2 id="h-plan">{e(say("h_plan", "The register’s triage, the cost and the plan"))}</h2>']
    for k in ('6', '7'):
        title, text = I['secs'].get(k, ('', ''))
        out.append(f'<h3>{inline(title)}</h3>' + md(text, h=4) if title else gap(f'The report holds no section {k} at this build.'))
    return ''.join(out) + '</section>'


MONTHS = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December']


def body_sha(page_html):
    return hashlib.sha256(re.sub(r'<section aria-labelledby="h-tested" id="tested">.*?</section>', '', page_html, flags=re.S).encode()).hexdigest()


def board_lines():
    C = I.get('check')
    if C and C.get('body_sha') != I.get('body_sha'):
        C = None   # the check read an earlier build
    by = {}
    for x in I['entries']:
        by[x['_by']] = by.get(x['_by'], 0) + 1
    tested = [e(say('t_text', 'This board’s text check on this build: ') + I.get('text_line', ''))]
    tested.append(e(f'This board’s manifests on this build: {listed([f"{n(v)} sketches from the {k} builder" for k, v in by.items()]) if by else "none"}, {n(PICS)} pictures placed, each read from its file for its size.'))
    if C:
        m = re.match(r'(\d{4})-(\d{2})-(\d{2}) (\d\d:\d\d) UTC', C['ran'])
        ran = f'{MONTHS[int(m.group(2)) - 1]} {int(m.group(3))}, {m.group(1)}, {m.group(4)} UTC' if m else C['ran']
        tested.append(e(f'This board in one browser ({ran}), on a copy wrapped as the host wraps it: axe {C["axe_total"]} violations at '
                        f'{listed([n(w) for w in C["widths"]])} px in the light and the dark theme; sideways scroll {C["overflow_total"]}; '
                        f'{C["links"]} in-page links, {C["broken"]} unresolved; {C["imgs"]} pictures, {C["unloaded"]} not loaded, {C["upscaled"]} drawn larger than their stated size.'
                        + (' The page stands ' + listed([f'{n(h)} px tall at {n(int(w))} px' for w, h in C['heights'].items() if h]) + '.' if C.get('heights') else '')))
    not_tested = [e(say('nt_browsers', 'This board in Safari, Firefox or a screen reader, at 1024 px, and inside the host’s real wrapper (the check copies its base style).'))]
    if not C:
        not_tested.insert(0, e(say('nt_check', 'This board’s browser check (axe, sideways scroll, links, pictures): not yet run on this build.')))
    if GAPS:
        not_tested.append(e(f'{num(len(GAPS)).capitalize()} labeled {"gap" if len(GAPS) == 1 else "gaps"} on this build, each a sketch, a picture or a file that was not there to read.'))
    not_tested.append(e(say('nt_kit', 'Each sketch’s own tests are in its line “How it was made” and in its builder’s notes. A sketch drawn by hand in HTML was read by none of the kit’s checks.')))
    return tested, not_tested


def sec_tested():
    title, text = I['secs'].get('8', ('', ''))
    t, nt = board_lines()
    out = [f'<section aria-labelledby="h-tested" id="tested"><h2 id="h-tested">{e(say("h_tested", "Tested and Not tested"))}</h2>'
           f'<p class="note">{e(say("tested_note", "The report’s section 8, word for word, then this board’s own checks."))}</p>']
    for head, body in subsections(text):
        if head is None or re.search(r'(?m)^> ', body):
            continue   # the decisions open the board
        out.append(f'<h3>{inline(head)}</h3>' + md(body, h=4))
    out.append(f'<h3>{e(say("h_board_t", "This board: tested"))}</h3><ul class="plain">' + ''.join(f'<li>{x}</li>' for x in t) + '</ul>'
               f'<h3>{e(say("h_board_nt", "This board: not tested"))}</h3><ul class="plain">' + ''.join(f'<li>{x}</li>' for x in nt) + '</ul>')
    return ''.join(out) + '</section>'


# ================================================================ page

CSS_EXTRA = G4.CSS_EXTRA + r'''
.cmp { gap: 28px 24px }
/* BM-1 (the creative director's board review): a figure is as wide as its picture, its caption held inside it */
.cmp > .pic { flex: 0 1 auto; width: max(calc(var(--w) + 2px), min(240px, 100%)); max-width: 100%; min-width: 0 }
.cmp > .pic figcaption { max-width: none }
.cmp.col { flex-direction: column; flex-wrap: nowrap }
@media (min-width: 1100px) { .cmp.fit { flex-wrap: nowrap } .cmp.fit > .pic { flex: 0 1 calc(var(--w) + 2px); width: auto } }
.todayrow > .pic { flex: 0 1 300px; width: 300px }
.dn { display: inline-block; min-width: 2.2em; font-variant-numeric: tabular-nums }
.move { margin-top: 48px; padding-top: 4px; border-top: 1px solid var(--rule) }
.dcard { margin-top: 56px; padding: 20px 0 8px; border-top: 3px solid var(--ink) }
.dcard > h3, .solo > h3 { margin-top: 4px }
.tag { display: inline-block; font: 700 12px/1.3 var(--text); letter-spacing: 0.06em; text-transform: uppercase; background: var(--ink); color: var(--ground); padding: 4px 8px; margin: 0 0 8px; max-width: none }
.names, .panel, .rec { max-width: 60rem }
.rec { background: var(--card); padding: 12px 16px; border-left: 3px solid var(--ink) }
.courses { background: var(--card); padding: 12px 16px; border-left: 3px solid var(--ink); max-width: 60rem }
.sk { margin: 28px 0 8px; padding-top: 4px; border-top: 1px solid color-mix(in srgb, var(--rule) 55%, transparent) }
.sk > h4, .sk > h5 { font: 700 16px/1.35 var(--text); margin: 12px 0 4px; max-width: 46rem }
.skcap { margin-top: 8px }
.fnd { font-size: 15px; max-width: 52rem }
.solo { margin-top: 40px; padding: 20px 20px 8px; border: 3px solid var(--ink); max-width: 62rem }
.gap { border-style: dashed }
.apart { border-style: dashed }
.apartcard { border-top-style: dashed }
.tag2 { background: transparent; color: var(--ink); border: 1px solid var(--ink); margin-left: 6px }
.listed { max-width: 60rem }
.six { white-space: nowrap; font-variant-numeric: tabular-nums }
.reply { margin-bottom: 24px }
.choices li { max-width: 52rem }
.cardtoc ol { gap: 6px 14px; font-variant-numeric: tabular-nums }
nav.toc a { display: inline-block; padding: 4px 0; min-height: 24px }
table.scorecard td .iname { margin-top: 4px }
details.txt summary { min-height: 24px }
'''


def page(body):
    css = B2.CSS + CSS_EXTRA
    for k, v in B2.tokens().items():
        css = css.replace('{' + k + '}', v)
    nb, nc = sum(d['grp'] == 'B' for d in DEC.values()), sum(d['grp'] == 'C' for d in DEC.values())
    ns = len(I['entries'])
    lede = say('lede', f'A panel of thirteen simulated specialists, each an agent and none a real person, read the whole rebuild, and the studio turned what they found into a plan. This board shows that plan by sight. '
                       f'It opens on what you decide, then sets out the ten moves and each named decision, {num(nb)} that change approved work and {num(nc)} that refine locked identity, '
                       f'with {num(ns)} studio sketches beside today’s work. Every sketch was made in a scratch copy: nothing in the guide, the kit or the exports has changed.')
    miss = ''.join(gap(f'The {k} builder’s manifest (sketches-{k}.json) is {why}, so its sketches are gaps on this build.', k) for k, why in I['missing_manifests'])
    toc = [('decide', say('toc1', 'What you decide')), ('reply', say('toc1b', 'The reply')), ('stranger', say('toc2', 'A stranger today')), ('moves', say('toc3', 'The ten moves')),
           ('approved', say('toc4', 'Approved work, by name')), ('identity', say('toc5', 'Locked identity, by name')), ('scores', say('toc6', 'The path to 5')),
           ('scope', say('toc7', 'Inside scope, holds and declines')), ('plan', say('toc8', 'The triage, the cost and the plan')), ('tested', say('toc9', 'Tested and Not tested'))]
    return ('<!doctype html>\n<html lang="en">\n<head>\n<meta charset="utf-8">\n<title>Oath &amp; Action Edition 06: fresh-eyes elevation board</title>\n'
            f'<meta name="claude:search" content="{e(SEARCH)}">\n<meta name="robots" content="noindex, nofollow">\n'
            '<meta name="viewport" content="width=device-width, initial-scale=1">\n'
            '<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>\n'
            '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700&family=Inter+Tight:wght@700;800&display=swap">\n'
            f'<style>{css}</style>\n</head>\n<body>\n<div class="wrap">'
            '<header class="mast"><span class="word" role="img" aria-label="Oath &amp; Action">OATH<span class="amp">&amp;</span>ACTION</span>'
            f'<span class="kick">{e(say("mast", "Edition 06, fresh-eyes elevation board, December 9, 2026"))}</span>'
            '<div class="themes" role="group" aria-label="The board’s theme"><button type="button" data-t="auto" aria-pressed="true">Match my device</button>'
            '<button type="button" data-t="light" aria-pressed="false">Light</button><button type="button" data-t="dark" aria-pressed="false">Dark</button></div></header><main>'
            f'<p class="kick" style="margin-top:32px">{e(say("for", "For Dustin Cathcart, Founder and Editor. Private."))}</p>'
            f'<h1>{e(say("h1", "The fresh-eyes elevation plan, by sight"))}</h1>'
            f'<p class="lede">{e(lede)}</p>'
            f'<nav class="toc" aria-label="On this board"><ol>' + ''.join(f'<li><a href="#{a}">{e(t)}</a></li>' for a, t in toc) + '</ol></nav>'
            + miss + body +
            '</main><footer class="foot"><p>Built by <code>work/build/scripts/fresh-eyes/elevation_board_build.py</code> from the report '
            '(<code>work/ledger/20261209_Fresh-Eyes-Elevation-Report.md</code>) as it stands at this build, the synthesis map and the three '
            'builders’ manifests. Builders’ notes: <code>work/handoffs/fresh-eyes/20261209_Board-Builder-Screens-Notes.md</code>, '
            '<code>-Print-Notes.md</code> and <code>-Identity-Notes.md</code>.</p></footer></div>\n'
            f'<script>{B2.THEME_JS}</script>\n</body>\n</html>\n')


def check(page_html):
    report = {}
    vis = re.sub(r'<(style|script)\b.*?</\1>', '', page_html, flags=re.S)
    report['dashes'] = len(re.findall('[—–]', vis))
    text = B2.page_text(page_html)
    own = ' '.join(SAID.values())
    report['filler_in_board_words'] = sorted({m.group(0).lower() for m in re.finditer(B2.BANNED, own, re.I)})
    report['filler_in_read_words'] = sorted({m.group(0).lower() for m in re.finditer(B2.BANNED, text, re.I)} - set(report['filler_in_board_words']))
    report['straight'] = [text[max(0, m.start() - 40):m.end() + 20] for m in re.finditer(r"'", text)][:5]
    report['straight'] += ['&#x27; in the page'] if '&#x27;' in re.sub(r'<(style|script)\b.*?</\1>|<code>.*?</code>|<pre\b.*?</pre>|<meta\b[^>]*>', '', page_html, flags=re.S) else []
    report['straight_quotes'] = len(re.findall(r'(?<![=\w])"[A-Za-z]', re.sub(r'<[^>]+>', ' ', re.sub(r'<code>.*?</code>', ' ', vis, flags=re.S))))
    report['alts_short'] = [m.group(0)[:120] for m in re.finditer(r'<img\b[^>]*>', page_html) if not re.search(r'\balt="[^"]{12,}"', m.group(0))]
    report['unsized'] = [m.group(0)[:120] for m in re.finditer(r'<img\b[^>]*>', page_html) if not re.search(r'\bwidth="\d+" height="\d+"', m.group(0))]
    refs = set(re.findall(r'src="(img/[^"]+)"', page_html))
    report['pictures_missing'] = sorted(r for r in refs if not (OUT / r).is_file())
    hs = [int(h) for h in re.findall(r'<h([1-6])\b', page_html)]
    report['heading_skips'] = [(a, b) for a, b in zip(hs, hs[1:]) if b > a + 1]
    ids = re.findall(r'\bid="([^"]+)"', page_html)
    report['ids_dup'] = sorted({k for k in ids if ids.count(k) > 1})
    report['links_unresolved'] = sorted({a for a in re.findall(r'href="#([^"]*)"', page_html) if a not in ids})
    report['gaps'] = len(GAPS)
    print('text check:', json.dumps(report, ensure_ascii=False))
    fails = [k for k in ('dashes', 'filler_in_board_words', 'straight', 'straight_quotes', 'alts_short', 'unsized', 'pictures_missing', 'heading_skips', 'ids_dup', 'links_unresolved') if report[k]]
    if fails:
        sys.exit(f'the text check fails: {fails}')
    return report


def dump_text(page_html):
    d = G4.Dump()
    d.feed(page_html)
    out = ['# The elevation board’s text, for the editor', '',
           f'Written by `elevation_board_build.py` from the built page, {PAGE.relative_to(ROOT)}. Each line: the panel (its section id), what the text is '
           '(a heading, a paragraph, a list item, a table cell, a caption or a picture’s alt). A board-written line takes the editor’s words through the '
           'script’s EDITOR dict, by the key in the second list below. A line from the report is fixed in the report; a sketch’s title, caption, alt, '
           '“fits” and “how made” lines are fixed in its builder’s manifest. The board reads all of them again at each build.', '']
    seen = set()
    for sec, t, k, s in d.rows:
        if (sec, t, s) not in seen:
            seen.add((sec, t, s))
            out.append(f'- [{sec}] {t}: {s}')
    out += ['', '## Board-written lines, by key', ''] + [f'- `{k}`: {v}' for k, v in SAID.items()]
    TEXT_DUMP.parent.mkdir(parents=True, exist_ok=True)
    TEXT_DUMP.write_text('\n'.join(out) + '\n', encoding='utf-8')
    return len(out)


def build(args):
    global PICS
    load()
    OUT.mkdir(parents=True, exist_ok=True)
    out = rep = None
    for _ in range(2):   # the first pass's text check goes into Tested on the second
        GAPS.clear(), SAID.clear()
        PICS = 0
        body = (sec_decide() + sec_stranger() + sec_moves()
                + sec_cards('B', 'approved', say('h_b', 'Approved work, by name'), say('tag_b', 'Settled work: needs your answer by name'),
                            say('lede_b', 'One card for each decision that changes work you approved, in the report’s order. Each card gives what it names, today’s and the proposed words from the report, its sketches, the findings behind it and the studio’s recommendation.'))
                + sec_cards('C', 'identity', say('h_c', 'Locked identity, by name'), say('tag_c', 'Locked identity: the original stays in force until you answer'),
                            say('lede_c', 'One card for each refinement of a locked mark. Each shows the original beside the proposal at actual sizes. C1, C2 and C4 stand at 16, 24, 48 and 96 px and at display size, on Newsprint and on Charcoal. C3’s lockups stand at their minimum and at display size, C5’s diagram at 533, 600 and 1320 px, and C6’s headline at 26 px, at true size, twice and eight times.'))
                + sec_scores() + sec_scope() + sec_plan())
        tested = sec_tested()
        out = page(code_links(G4.stackify(body + tested)))
        rep = check(out)
        I['body_sha'] = body_sha(out)
        I['text_line'] = ('0 em or en dashes, 0 filler or corporate words in the board’s own lines, 0 straight quotes, every picture with an alt of 12 characters '
                          'or more and its size set, no heading skips, no duplicate ids, every in-page link resolving.')
    PAGE.write_text(out, encoding='utf-8')
    nd = dump_text(out)
    SCRATCH.mkdir(parents=True, exist_ok=True)
    (SCRATCH / 'build-report.json').write_text(json.dumps({'page_bytes': len(out.encode()), 'pictures': PICS, 'gaps': GAPS, 'check': rep,
                                                           'decisions': sorted(DEC), 'sketches': len(I['entries'])}, indent=1, ensure_ascii=False))
    print('wrote', PAGE.relative_to(ROOT), f'{len(out.encode()):,} bytes;', f'{PICS} pictures placed;', f'{len(I["entries"])} sketches;',
          f'{len(GAPS)} labeled gaps;', f'text dump {nd} lines at {TEXT_DUMP}')
    for g in GAPS:
        print('  gap:', g)


# ================================================================ the board's own browser check (Gate 4's, with one line changed)

_SIZED = "sized_off: innerWidth >= 1440 ? imgs.filter((i) => Math.abs(i.clientWidth - +i.getAttribute('width')) > 0.5).map((i) => `${i.getAttribute('src')} ${i.clientWidth} for ${i.getAttribute('width')}`) : [],"
assert _SIZED in G4.CHECK_JS, 'Gate 4’s check changed its picture-size line'
# a picture as wide as the window draws at the column's width, so this board counts only a picture drawn larger than its size
CHECK_JS = G4.CHECK_JS.replace(_SIZED, "sized_off: imgs.filter((i) => i.clientWidth - +i.getAttribute('width') > 0.5).map((i) => `${i.getAttribute('src')} ${i.clientWidth} for ${i.getAttribute('width')}`),"
                               " narrowed: innerWidth >= 1440 ? imgs.filter((i) => +i.getAttribute('width') - i.clientWidth > 0.5).length : 0,").replace('The Gate 4 board', 'The elevation board').replace('gate4_build.py', 'elevation_board_build.py')
_OVER = 'return { overflow: de.scrollWidth - de.clientWidth,'
assert _OVER in CHECK_JS, 'Gate 4’s check changed its result line'
CHECK_JS = CHECK_JS.replace(_OVER, 'return { height: de.scrollHeight, overflow: de.scrollWidth - de.clientWidth,')   # the page's height at each width


def browser_check(args):
    words = subprocess.run(['bash', str(GATE)], capture_output=True, text=True).stdout.strip()
    print('browsers.sh:', words)
    if 'OK to open one' not in words:
        sys.exit('the browser gate says wait; run again later')
    CHECK_DIR.mkdir(parents=True, exist_ok=True)
    src = PAGE.read_text(encoding='utf-8')
    wrapped = src.replace('<head>\n', '<head>\n' + G4.HOST_HEAD + f'<base href="file://{OUT}/">\n', 1)
    wp = CHECK_DIR / 'wrapped.html'
    wp.write_text(wrapped, encoding='utf-8')
    js = CHECK_DIR / 'elevation_check.cjs'
    js.write_text(CHECK_JS)
    cf, raw = CHECK_DIR / 'elevation_check.json', CHECK_DIR / 'check-raw.json'
    if raw.exists():
        raw.unlink()
    cf.write_text(json.dumps({'page': str(wp), 'widths': [1440, 390, 360], 'out': str(raw), 'axe': str(ROOT / 'work/build/node_modules/axe-core/axe.min.js')}))
    tmp = CHECK_DIR / 'tmp'
    tmp.mkdir(exist_ok=True)
    r = subprocess.run(['node', str(js), str(cf)], cwd=ROOT / 'work/build', env=dict(os.environ, TMPDIR=str(tmp)))
    if r.returncode or not raw.exists():
        sys.exit('the browser check did not finish')
    R = json.loads(raw.read_text())
    runs = R['runs']
    summ = {'ran': R['ran'][:16].replace('T', ' ') + ' UTC', 'widths': sorted({x['width'] for x in runs}, reverse=True),
            'axe_total': sum(len(x['axe']) for x in runs), 'overflow_total': sum(max(0, x['overflow']) for x in runs),
            'links': runs[0]['links'], 'broken': max(len(x['broken']) for x in runs), 'imgs': runs[0]['imgs'],
            'unloaded': max(len(x['unloaded']) for x in runs), 'upscaled': max(len(x.get('sized_off', [])) for x in runs),
            'narrowed_at_1440': max(x.get('narrowed', 0) for x in runs), 'heights': {str(x['width']): x.get('height') for x in runs if x['scheme'] == 'light'}, 'runs': runs, 'page_sha256': hashlib.sha256(src.encode()).hexdigest(), 'body_sha': body_sha(src)}
    (CHECK_DIR / 'check-results.json').write_text(json.dumps(summ, indent=1))
    print(json.dumps({k: v for k, v in summ.items() if k != 'runs'}))
    for x in runs:
        for a in x['axe']:
            print(f'  axe at {x["width"]} {x["scheme"]}: {a}')
    return 1 if (summ['axe_total'] or summ['overflow_total'] or summ['broken'] or summ['unloaded'] or summ['upscaled']) else 0


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--check', action='store_true', help='build, then run the board’s browser check on the wrapped copy and build again with its result')
    a = ap.parse_args()
    build(a)
    if a.check:
        code = 1
        try:
            code = browser_check(a)
        finally:
            build(a)   # Tested names the check as it ran
        sys.exit(code)


if __name__ == '__main__':
    main()
