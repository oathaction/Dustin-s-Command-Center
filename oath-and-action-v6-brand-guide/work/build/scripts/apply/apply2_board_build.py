"""The Apply 2 board: what was built from Dustin's fresh-eyes answers in the kit's screens (the website, the atlas, social,
video) and in the report reader, today beside built (section 2.5 of work/handoffs/apply-2/20261210_Apply-2-Brief.md).

Its panels, in this order: what Dustin decides by name, with the reply line and each place a built decision left its
sketch; one card for each decision, each pair of pictures side by side; the four charts before and after; each list the
main session's data file holds (the record, the rules, what was found and not made, the bytes, the exports, what moved
on); the editor's list of places the words left a finding; Tested and Not tested.

Usage, from the project folder:
  python3 -I work/build/scripts/apply/apply2_board_build.py                      the page
  python3 -I work/build/scripts/apply/apply2_board_build.py --shoot today        today's pictures, from the starting commit
  python3 -I work/build/scripts/apply/apply2_board_build.py --shoot built        the built pictures, from the exports and the closing build
  python3 -I work/build/scripts/apply/apply2_board_build.py --shoot built --only Atlas,B10    only the pictures whose names hold one of these
  python3 -I work/build/scripts/apply/apply2_board_build.py --prune              take out of img/ every file the manifest does not name
  python3 -I work/build/scripts/apply/apply2_board_build.py --check              the page, then the board's own checks in one browser

It is written in the form of apply1_board_build.py and takes that board's page frame, themes, Markdown reader, picture
styles and browser check by import (and through it the fresh-eyes board's, Gate 4's and board 2's).

What it reads at each build:
  work/boards/apply-2/board-manifest.json    the cards, their words and their pictures, and how each picture is taken
                                             (the design director's file)
  work/boards/apply-2/board-shots.json       what --shoot wrote: each picture's size, its source and the build it came from
  work/boards/apply-2/img/                   the pictures (--shoot writes WebP with no loss; the eighteen chart pictures
                                             are the data visualization lead's PNG files)
  work/boards/apply-2/board-data.json        the main session's file, written by apply2_board_data.py and never by hand:
                                             the asks and the reply line, and each list. Every list the file holds is
                                             drawn; the script holds no words for them but each panel's heading
  work/handoffs/apply-2/20261210_Apply-2-Editor-Notes.md    "For the board": the places the words left a finding, word for word
  work/build/exports/phase-4/                a file a card names by {file:NAME}, for its size
A picture, a list or a file that is not there yet is drawn as a labeled gap and never stops the build.

It writes one file, work/boards/apply-2/20261210_Apply-2-Board.html, and with --shoot the pictures and board-shots.json.
Its check files and the board's text for the editor go to scratch (OA_BOARD_SCRATCH, or the chat's scratch folder).

--shoot opens one browser, only when the chat's browser gate prints "OK to open one". Today's pictures come from the
exports at the starting commit and the starting build of the guide; the built ones from work/build/exports/phase-4 and
the closing run's strict build (OA_BOARD_GUIDE names another). The guide's page is loaded as a reader's browser gets
it (Engineer S's contract C4: the loading aid on, and a wait until it has finished). Every picture is taken at one
device pixel a CSS pixel, so a figure's width on the board is its picture's width.
"""
import argparse
import hashlib
import json
import os
import re
import subprocess
import sys
import tempfile
from pathlib import Path

sys.dont_write_bytecode = True   # the imports below must leave no file in the repository
from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parent))
import apply1_board_build as A1   # the Apply 1 board: its frame, its Markdown reader, its picture styles, its check

FE, G4, B2 = A1.FE, A1.G4, A1.B2
e, n, num, listed, inline, md = A1.e, A1.n, A1.num, A1.listed, A1.inline, A1.md
COLW, GAP = A1.COLW, A1.GAP

ROOT = Path(__file__).resolve().parents[4]
OUT = ROOT / 'work/boards/apply-2'
PAGE = OUT / '20261210_Apply-2-Board.html'
MANIFEST = OUT / 'board-manifest.json'
SHOTS = OUT / 'board-shots.json'
DATA = OUT / 'board-data.json'
HO = ROOT / 'work/handoffs/apply-2'
EXPORTS = ROOT / 'work/build/exports/phase-4'
_CHAT = Path('/tmp/claude-0/s/869966954917/scratchpad')
SCRATCH = Path(os.environ.get('OA_BOARD_SCRATCH') or (_CHAT / 'a2/DD/board' if _CHAT.exists() else Path(tempfile.gettempdir()) / 'oa-apply2-board'))
GATE = Path(os.environ.get('OA_BROWSER_GATE') or (_CHAT / 'browsers.sh' if (_CHAT / 'browsers.sh').exists() else ROOT / 'work/build/scripts/phase-4/browsers_gate.sh'))
SOURCES = {'today': {'exports': _CHAT / 'start/oath-and-action-v6-brand-guide/work/build/exports/phase-4', 'guide': _CHAT / 'build0/guide.html',
                     'label': 'the exports at the starting commit and the starting build of the guide'},
           'built': {'exports': EXPORTS, 'guide': Path(os.environ.get('OA_BOARD_GUIDE') or _CHAT / 'closing/guide.html'),
                     'label': 'the built exports and the closing run’s strict build of the guide'}}
CHECK_DIR = SCRATCH / 'check'
TEXT_DUMP = SCRATCH / '20261210_Apply-2-Board-Text.md'

SEARCH = ('A private review board for the Oath & Action brand guide, Edition 06. It shows what the second apply pass built from '
          'Dustin Cathcart’s answers on the fresh-eyes board, today beside built, and the things that need his word, by name.')
SIDES = {'today': 'Today', 'built': 'As built'}
# The panels the main session's lists stand in, by the file's key: (the panel's id, its heading). A key this table does
# not hold is drawn under its own name, so a new list in the file never waits on this script.
LISTS = {'the_record_changed': ('record', 'Where the record changed the words'), 'unmade_for_a_rule': ('unmade', 'Left unmade for a rule'),
         'found_not_made': ('notmade', 'Found and not made'), 'bytes': ('bytes', 'The bytes'), 'exports': ('exports', 'The exports'),
         'moved_on': ('moved', 'What moved to Apply 3 and chat 17')}
OWN_KEYS = {'asks', 'left_the_sketch', 'tested', 'not_tested', 'intro', 'reply_line'}

SAID = {}      # every line this script writes itself, by key
GAPS = []      # every labeled gap the page drew
PICS = 0
I = {}


def say(key, text):
    SAID[key] = text
    return text


def gap(what):
    GAPS.append(what)
    return f'<div class="slot gap"><p class="slot-k">Not here yet</p><p>{e(what)}</p></div>'


# ================================================================ what the board reads

def load():
    I['m'] = json.loads(MANIFEST.read_text(encoding='utf-8'))
    I['shots'] = json.loads(SHOTS.read_text(encoding='utf-8')) if SHOTS.is_file() else {}
    I['shots'].setdefault('pictures', {})
    I['shots'].setdefault('builds', {})
    I['data'] = json.loads(DATA.read_text(encoding='utf-8')) if DATA.is_file() else {}


def pic_name(stem, side):
    return f"{I['m']['date']}_{stem}-{'Today' if side == 'today' else 'Built'}.webp"


def editors_list():
    """The editor's table of places the words left a finding, from "For the board" in its notes, or ''."""
    f = HO / '20261210_Apply-2-Editor-Notes.md'
    if not f.is_file():
        return ''
    m = re.search(r'^## For the board[^\n]*\n(.*?)(?=^## |\Z)', f.read_text(encoding='utf-8'), flags=re.S | re.M)
    if not m:
        return ''
    k = re.search(r'^### Where the words[^\n]*\n(.*?)(?=^### |\Z)', m.group(1), flags=re.S | re.M)
    return k.group(1).strip() if k else ''


def fill(text):
    """{file:NAME} becomes the export's name and its size as it stands at this build."""
    def one(m):
        f = EXPORTS / m.group(1)
        if not f.is_file():
            GAPS.append(f'The export {m.group(1)} is not there to weigh.')
            return f'`{m.group(1)}`'
        return f'`{m.group(1)}`, {n(f.stat().st_size)} bytes'
    return re.sub(r'\{file:([^}]+)\}', one, text)


# ================================================================ pictures

def size_of(f):
    p = OUT / 'img' / f
    if not p.is_file():
        return None
    try:
        with Image.open(p) as im:
            return im.size
    except OSError:
        return None


def figure(f, kind, label, look=None, reduced=None, made_by=None, missing=None, quiet=False):
    """One picture at its own width, with its side, its label and its size in the caption."""
    global PICS
    wh = size_of(f)
    if not wh:
        return gap(missing or f'{kind}: {label}. This picture (img/{f}) has not been taken.')
    w, h = wh
    PICS += 1
    cap = f'<span class="label">{e(kind)}</span><span class="vh">. </span>' + inline(label) + ('' if label.rstrip().endswith(('.', '?', '”')) else '.')
    if look:
        cap += ' ' + inline(look)
    if reduced:
        bit = f'Reduced here to stand side by side, about {reduced} percent at a 1440 px window. Press the picture to see it alone at full size, {n(w)} px wide.'
    elif w > COLW:
        bit = f'Drawn at the column’s width here. Press it to see it alone at its true size, {n(w)} px wide.'
    else:
        bit = f'True size, {n(w)} px wide.'
    if made_by == 'DV':
        bit += ' Picture by the data visualization lead.'
    if not quiet:   # a row of three or more says its size once, over the row
        cap += f' <span class="note">{e(bit)}</span>'
    return (f'<figure class="pic" style="--w:{w}px"><a class="imglink" href="img/{e(f)}" target="_blank" rel="noopener">'
            f'<img src="img/{e(f)}" width="{w}" height="{h}" loading="lazy" decoding="async" alt="{e(kind + ". " + label.rstrip(".") + ".")}">'
            f'<span class="vh"> (opens the picture alone)</span></a><figcaption>{cap}</figcaption></figure>')


def figs_of(v):
    """A view's pictures as (file, kind, label, made_by): a pair of today and built, the data visualization lead's pair,
    or a row of pictures the view names one by one."""
    if v.get('figs'):
        return [(pic_name(x['stem'], x['side']), SIDES[x['side']], x['label'], None) for x in v['figs']]
    if v.get('files'):
        return [(v['files'][s], SIDES[s], v['label'], v.get('made_by')) for s in SIDES if v['files'].get(s)]
    taken = I['m']['_taken']
    return [(pic_name(v['stem'], s), SIDES[s], v['label'], None) for s in SIDES if (v['stem'], s) in taken]


def view_row(v):
    """One view: its pictures side by side. Pictures too wide for the column together stand reduced and say so; a wide
    strip stands over the other."""
    fs = figs_of(v)
    if not fs:
        return gap(f'{v["label"]}: the manifest names no picture for this view.')
    sized = [size_of(f) for f, *_ in fs]
    known = [wh for wh in sized if wh]
    head = f'<p class="vlabel">{inline(v["label"])}{"" if v["label"].rstrip().endswith((".", "?", "”")) else "."}{" " + inline(v["look"]) if v.get("look") else ""}</p>' if v.get('figs') else ''
    look = None if v.get('figs') else v.get('look')
    many = len(fs) >= 3
    def fig(i, reduced=None):
        f, kind, label, by = fs[i]
        return figure(f, kind, label, look=look if i == len(fs) - 1 else None, reduced=reduced, made_by=by, quiet=many)
    if len(fs) <= 2 and any(w >= 900 and h <= 0.45 * w for w, h in known):
        return head + '<div class="cmp col">' + ''.join(fig(i) for i in range(len(fs))) + '</div>'
    total = sum(w for w, h in known) + GAP * (len(known) - 1) if known else 0
    if len(known) >= 2 and total > COLW:
        red = round(100 * (COLW - GAP * (len(known) - 1)) / sum(w for w, h in known))
        if many:
            head += f'<p class="note">{e(f"Each is reduced here to stand side by side, about {red} percent at a 1440 px window. Press a picture to see it alone at full size, {n(known[0][0])} px wide.")}</p>'
        return head + '<div class="cmp fit">' + ''.join(fig(i, red) for i in range(len(fs))) + '</div>'
    return head + '<div class="cmp">' + ''.join(fig(i) for i in range(len(fs))) + '</div>'


def card(c, h=3):
    out = [f'<div class="dcard" id="c-{e(c["id"])}">', f'<h{h} id="h-{e(c["id"])}">{inline(c["title"])}</h{h}>']
    for t in c.get('text', []):
        out.append(f'<p>{inline(fill(t))}</p>')
    if c.get('codes'):
        out.append(f'<p class="note">Findings, rules and decisions behind this card: {e(", ".join(c["codes"]))}.</p>')
    t = c.get('table')
    if t:
        num_cls = ' class="num"'
        out.append(f'<p class="vlabel">{inline(t["caption"])}.</p><table class="narrow"><thead><tr>' + ''.join(f'<th scope="col"{num_cls if i else ""}>{inline(x)}</th>' for i, x in enumerate(t['head'])) + '</tr></thead><tbody>'
                   + ''.join(f'<tr><th scope="row">{inline(r[0])}</th>' + ''.join(f'<td class="num">{inline(x)}</td>' for x in r[1:]) + '</tr>' for r in t['rows']) + '</tbody></table>')
    for v in c.get('views', []):
        out.append(view_row(v))
    return ''.join(out) + '</div>'


# ================================================================ the panels

def rows_html(rows, h):
    """A list of the main session's rows: each a title and a body, in its words."""
    out = []
    for r in rows:
        out.append(f'<div class="drow"><h{h}>{inline(r.get("title") or "")}</h{h}>{md(r.get("body") or "", h=h + 1)}</div>')
    return ''.join(out)


def sec_decide():
    D = I['data']
    asks = D.get('asks') or []
    k = num(len(asks)) if asks else 'the'
    out = [f'<section aria-labelledby="h-decide" id="decide"><h2 id="h-decide">{e(say("h_decide", "What you decide, by name"))}</h2>']
    if not asks:
        out.append(gap('The asks and the reply line come from the main session’s data file (board-data.json, “asks”).'))
    else:
        out.append(f'<p class="lede">{e(say("decide_lede", f"{k.capitalize()} things need your word. Each stands below with what was built and what the studio recommends. One reply line at the end of this panel answers all {k}. Everything after it on this board is a report of what was built."))}</p>')
    for i, a in enumerate(asks):
        out.append(f'<div class="dcard" id="ask-{i + 1}"><p class="tag">{e(say("tag_decide", "For your answer"))}</p><h3>{inline(a.get("title") or "")}</h3>{md(a.get("body") or "", h=4)}'
                   + (f'<p class="rec"><strong>{e(say("rec_k", "The studio recommends."))}</strong> {inline(a["recommend"])}</p>' if a.get('recommend') else '')
                   + (f'<p class="note">{e(say("reply_part", "In the reply line:"))} {inline(a["reply"])}.</p>' if a.get('reply') else '') + '</div>')
    if D.get('reply_line'):
        out.append(f'<div class="reply" id="reply"><p class="reply-k">{e(say("reply_k", f"The reply, if you agree with all {k}"))}</p>'
                   f'<p class="reply-t">{inline(D["reply_line"])}</p>'
                   f'<p class="note">{e(say("reply_note", "To change a part, name it. If you say no to B38, the reader comes out in its own commits and the rest of this pass stays as it is."))}</p></div>')
    left = D.get('left_the_sketch')
    out.append(f'<h3 id="h-left">{e(say("h_left", "Where a built decision left its sketch"))}</h3>')
    if left:
        out.append(f'<p>{e(say("left_lede", "Each place where what was built differs from the drawing or the words you approved on the fresh-eyes board, and why. None needs an answer unless you want the sketch’s form back."))}</p>' + rows_html(left, 4))
    else:
        out.append(gap('The places a built decision left its sketch come from the main session’s data file (board-data.json, “left_the_sketch”).'))
    return ''.join(out) + '</section>'


def sec_cards():
    cs = [c for c in I['m']['cards'] if c['id'] != 'charts']
    out = [f'<section aria-labelledby="h-reader" id="reader"><h2 id="h-reader">{e(say("h_reader", "What a reader now sees, one decision a card"))}</h2>',
           f'<p class="lede">{e(say("reader_lede", "Today’s picture stands at the left of each pair and the built one at the right, each at its true size where the window allows. A view that is new in this pass stands alone. On a narrow screen today’s picture comes first and the built one stands under it."))}</p>',
           '<nav class="toc cardtoc" aria-label="The cards"><ol>' + ''.join(f'<li><a href="#c-{e(c["id"])}">{inline(c["title"])}</a></li>' for c in cs) + '</ol></nav>']
    return ''.join(out) + ''.join(card(c) for c in cs) + '</section>'


def sec_charts():
    cs = [c for c in I['m']['cards'] if c['id'] == 'charts']
    if not cs:
        return ''
    c = dict(cs[0])
    out = [f'<section aria-labelledby="h-charts" id="charts"><h2 id="h-charts">{inline(c["title"])}</h2>']
    for t in c.get('text', []):
        out.append(f'<p class="lede">{inline(t)}</p>')
    if c.get('codes'):
        out.append(f'<p class="note">Charts and decisions behind this panel: {e(", ".join(c["codes"]))}.</p>')
    return ''.join(out) + ''.join(view_row(v) for v in c['views']) + '</section>'


def sec_lists():
    """One panel for each list the main session's file holds, in the file's own order."""
    out, toc = [], []
    for key, rows in I['data'].items():
        if key in OWN_KEYS or not isinstance(rows, list) or not rows:
            continue
        sid, head = LISTS.get(key) or (re.sub(r'[^a-z0-9]+', '-', key.lower()), key.replace('_', ' ').capitalize())
        toc.append((sid, head))
        out.append(f'<section aria-labelledby="h-{sid}" id="{sid}"><h2 id="h-{sid}">{e(say("h_" + sid, head))}</h2>' + rows_html(rows, 3) + '</section>')
    for key, (sid, head) in LISTS.items():
        if not I['data'].get(key):
            toc.append((sid, head))
            out.append(f'<section aria-labelledby="h-{sid}" id="{sid}"><h2 id="h-{sid}">{e(say("h_" + sid, head))}</h2>'
                       + gap(f'This list comes from the main session’s data file (board-data.json, “{key}”).') + '</section>')
    I['list_toc'] = toc
    return ''.join(out)


def sec_words():
    t = editors_list()
    out = [f'<section aria-labelledby="h-words" id="words"><h2 id="h-words">{e(say("h_words", "Where the words left a finding’s or the sketch’s words"))}</h2>']
    if not t:
        out.append(gap('The editor’s list (“For the board” in its notes) is not there to read.'))
    else:
        out.append(f'<p class="lede">{e(say("words_lede", "The editor’s own list, word for word from its notes: each place where the words as written differ from the words a finding, a decision or the sketch gave, and why."))}</p>' + md(t, h=3))
    return ''.join(out) + '</section>'


def body_sha(page_html):
    return hashlib.sha256(re.sub(r'<section aria-labelledby="h-tested" id="tested">.*?</section>', '', page_html, flags=re.S).encode()).hexdigest()


def board_lines():
    C = I.get('check')
    if C and C.get('body_sha') != I.get('body_sha'):
        C = None   # the check read an earlier build
    tested = [e('This board’s text check on this build: ' + I.get('text_line', ''))]
    tested.append(e(f'{n(PICS)} pictures placed on this build, each read from its file for its size.'))
    for side, kind in (('today', 'Today’s pictures'), ('built', 'The built pictures')):
        b = (I['shots'].get('builds') or {}).get(side)
        if b:
            tested.append(e(f'{kind}: taken from {b["label"]}; the last were taken {b["ran"][:16].replace("T", " ")} UTC. The guide’s page then weighed {n(b["guide_bytes"])} bytes (SHA-256 {b["guide_sha256"][:12]}). '
                            f'{n(b["taken"])} pictures on record for this side.'))
    if C:
        m = re.match(r'(\d{4})-(\d{2})-(\d{2}) (\d\d:\d\d) UTC', C['ran'])
        ran = f'{FE.MONTHS[int(m.group(2)) - 1]} {int(m.group(3))}, {m.group(1)}, {m.group(4)} UTC' if m else C['ran']
        tested.append(e(f'This board in one browser ({ran}), on a copy wrapped as the host wraps it: axe {C["axe_total"]} violations at '
                        f'{listed([n(w) for w in C["widths"]])} px in the light and the dark theme; sideways scroll {C["overflow_total"]}; '
                        f'{C["links"]} in-page links, {C["broken"]} unresolved; {C["imgs"]} pictures, {C["unloaded"]} not loaded, {C["upscaled"]} drawn larger than their stated size.'))
    nt = [e('This board in Safari, Firefox or a screen reader, at 1024 px, and inside the host’s real wrapper (the check copies its base style).')]
    if not C:
        nt.insert(0, e('This board’s browser check (axe, sideways scroll, links, pictures): not yet run on this build.'))
    if GAPS:
        nt.append(e(f'{num(len(GAPS)).capitalize()} labeled {"gap" if len(GAPS) == 1 else "gaps"} on this build, each a picture, a list or a file that was not there to read.'))
    return tested, nt


def sec_tested():
    t, nt = board_lines()
    out = [f'<section aria-labelledby="h-tested" id="tested"><h2 id="h-tested">{e(say("h_tested", "Tested and Not tested"))}</h2>']
    for key, head in (('tested', 'Tested'), ('not_tested', 'Not tested')):
        rows = I['data'].get(key)
        if rows:
            out.append(f'<h3>{head}</h3>' + (rows_html(rows, 4) if isinstance(rows[0], dict) else '<ul class="plain">' + ''.join(f'<li>{inline(x)}</li>' for x in rows) + '</ul>'))
        else:
            out.append(f'<h3>{head}</h3><p class="note">{e(say("wait_" + key, "This list is written at the close of the chat, once the last checks have run. It is empty until then."))}</p>')
    out.append('<h3>This board: tested</h3><ul class="plain">' + ''.join(f'<li>{x}</li>' for x in t) + '</ul>'
               '<h3>This board: not tested</h3><ul class="plain">' + ''.join(f'<li>{x}</li>' for x in nt) + '</ul>')
    return ''.join(out) + '</section>'


# ================================================================ page

CSS_EXTRA = A1.CSS_EXTRA + r'''
.vlabel { font-weight: 600; margin: 28px 0 0; max-width: 60rem }
.vlabel + .cmp { margin-top: 12px }
.drow { margin-top: 20px; max-width: 62rem }
.drow > h3, .drow > h4 { margin-bottom: 4px }
.dcard table.narrow { margin-top: 16px }
.vlabel + .note { margin-top: 4px }
.vlabel + .note + .cmp { margin-top: 12px }
'''


def page(body):
    css = B2.CSS + CSS_EXTRA
    for k, v in B2.tokens().items():
        css = css.replace('{' + k + '}', v)
    lede = I['data'].get('intro') or say('lede', 'You approved the fresh-eyes plan on December 10. This board shows what Apply 2, the second of three passes that carry out that plan, '
                                                 'built in the kit’s screens and in the report reader: today beside built.')
    toc = ([('decide', 'What you decide'), ('reply', 'The reply'), ('reader', 'What a reader now sees'), ('charts', 'The four charts')]
           + list(I.get('list_toc') or []) + [('words', 'Where the words left a finding'), ('tested', 'Tested and Not tested')])
    if not I['data'].get('reply_line'):
        toc = [t for t in toc if t[0] != 'reply']
    return ('<!doctype html>\n<html lang="en">\n<head>\n<meta charset="utf-8">\n<title>Oath &amp; Action Edition 06: Apply 2 board</title>\n'
            f'<meta name="claude:search" content="{e(SEARCH)}">\n<meta name="robots" content="noindex, nofollow">\n'
            '<meta name="viewport" content="width=device-width, initial-scale=1">\n'
            '<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>\n'
            '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700&family=Inter+Tight:wght@700;800&display=swap">\n'
            f'<style>{css}</style>\n</head>\n<body>\n<div class="wrap">'
            '<header class="mast"><span class="word" role="img" aria-label="Oath &amp; Action">OATH<span class="amp">&amp;</span>ACTION</span>'
            f'<span class="kick">{e(say("mast", "Edition 06, Apply 2 board, December 10, 2026"))}</span>'
            '<div class="themes" role="group" aria-label="The board’s theme"><button type="button" data-t="auto" aria-pressed="true">Match my device</button>'
            '<button type="button" data-t="light" aria-pressed="false">Light</button><button type="button" data-t="dark" aria-pressed="false">Dark</button></div></header><main>'
            f'<p class="kick" style="margin-top:32px">{e(say("for", "For Dustin Cathcart, Founder and Editor. Private."))}</p>'
            f'<h1>{e(say("h1", "Apply 2, as built"))}</h1>'
            f'<p class="lede">{inline(lede)}</p>'
            '<nav class="toc" aria-label="On this board"><ol>' + ''.join(f'<li><a href="#{a}">{e(say("toc_" + a, t))}</a></li>' for a, t in toc) + '</ol></nav>'
            + body +
            '</main><footer class="foot"><p>Built by <code>work/build/scripts/apply/apply2_board_build.py</code> from '
            '<code>work/boards/apply-2/board-manifest.json</code>, the main session’s <code>board-data.json</code> and the editor’s notes in '
            '<code>work/handoffs/apply-2/</code>, as each stands at this build.</p></footer></div>\n'
            f'<script>{B2.THEME_JS}</script>\n</body>\n</html>\n')


def own_words():
    """Every word this board writes itself: the script's lines and the manifest's."""
    out = list(SAID.values())
    for c in I['m']['cards']:
        out += [c['title']] + c.get('text', [])
        for v in c.get('views', []):
            out += [v['label'], v.get('look') or ''] + [x['label'] for x in v.get('figs') or []]
        if c.get('table'):
            out += [c['table']['caption']] + c['table']['head'] + [x for r in c['table']['rows'] for x in r]
    return ' '.join(out)


def check(page_html):
    report = {}
    vis = re.sub(r'<(style|script)\b.*?</\1>', '', page_html, flags=re.S)
    report['dashes'] = len(re.findall('[—–]', vis))
    text = B2.page_text(page_html)
    own = own_words()
    report['filler_in_board_words'] = sorted({m.group(0).lower() for m in re.finditer(B2.BANNED, own, re.I)})
    report['filler_in_read_words'] = sorted({m.group(0).lower() for m in re.finditer(B2.BANNED, text, re.I)} - set(report['filler_in_board_words']))
    report['straight'] = [text[max(0, m.start() - 40):m.end() + 20] for m in re.finditer(r"'", text)][:5]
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
    fails = [k for k in ('dashes', 'filler_in_board_words', 'straight', 'alts_short', 'unsized', 'pictures_missing', 'heading_skips', 'ids_dup', 'links_unresolved') if report[k]]
    return report, fails


def dump_text(page_html):
    d = G4.Dump()
    d.feed(page_html)
    out = ['# The Apply 2 board’s text, for the editor', '',
           f'Written by `apply2_board_build.py` from the built page, {PAGE.relative_to(ROOT)}. Each line: the panel (its section id) and what the text is '
           '(a heading, a paragraph, a list item, a table cell, a caption or a picture’s alt). A card’s title, its paragraphs and each picture’s label '
           'are fixed in `work/boards/apply-2/board-manifest.json`. A panel’s heading or opening line is fixed in the script. The asks, the reply line and '
           'the lists are the main session’s words, in `board-data.json`. The list of places the words left a finding is the editor’s, read from its notes at each build.', '']
    seen = set()
    for sec, t, k, s in d.rows:
        if (sec, t, s) not in seen:
            seen.add((sec, t, s))
            out.append(f'- [{sec}] {t}: {s}')
    TEXT_DUMP.parent.mkdir(parents=True, exist_ok=True)
    TEXT_DUMP.write_text('\n'.join(out) + '\n', encoding='utf-8')
    return len(out)


def taken_set():
    S = I['m']['shots']
    return ({(b['out'], b['side']) for b in S['browser'] if b.get('out')} | {(s[1], b['side']) for b in S['browser'] for s in b['steps'] if s[0] == 'shot'}
            | {(c['out'], c['side']) for c in S['copies']})


def named_files():
    """Every file in img/ the manifest names."""
    out = {pic_name(st, side) for st, side in taken_set()}
    for c in I['m']['cards']:
        for v in c.get('views', []):
            out |= set((v.get('files') or {}).values())
    return out


def build(args):
    global PICS
    load()
    I['m']['_taken'] = taken_set()
    cr = CHECK_DIR / 'check-results.json'
    if cr.is_file():
        I['check'] = json.loads(cr.read_text())
    out = rep = fails = None
    for _ in range(2):   # the first pass's text check goes into Tested on the second
        GAPS.clear(), SAID.clear()
        PICS = 0
        body = sec_decide() + sec_cards() + sec_charts() + sec_lists() + sec_words()
        out = page(G4.stackify(body + sec_tested()))
        rep, fails = check(out)
        I['body_sha'] = body_sha(out)
        I['text_line'] = ('0 em or en dashes, 0 filler or corporate words in the board’s own lines, 0 straight apostrophes, every picture with an alt of 12 '
                          'characters or more and its size set, no heading skips, no duplicate ids, every in-page link resolving.') if not fails else f'it fails on {listed(fails)}.'
    PAGE.write_text(out, encoding='utf-8')
    nd = dump_text(out)
    SCRATCH.mkdir(parents=True, exist_ok=True)
    (SCRATCH / 'build-report.json').write_text(json.dumps({'page_bytes': len(out.encode()), 'pictures': PICS, 'gaps': GAPS, 'check': rep, 'fails': fails}, indent=1, ensure_ascii=False))
    print('wrote', PAGE.relative_to(ROOT), f'{len(out.encode()):,} bytes;', f'{PICS} pictures placed;', f'{len(GAPS)} labeled gaps;', f'text dump {nd} lines at {TEXT_DUMP}')
    if args.gaps or GAPS:
        for g in GAPS:
            print('  gap:', g)
    if fails:
        sys.exit(f'the text check fails: {fails}')


# ================================================================ the pictures (--shoot)

# One browser, one page at a time, each closed when its pictures are taken. A job: { url, w, h, scheme, steps, out, clip }.
# Verbs: click, hover, focus (keyboard focus ring), open (details), scroll (a selector to the window's top, less arg2 px),
# wait, eval, aid (set window.oaAid before the page's scripts and wait for oa-loading to go), shot (a file, a clip).
# A clip: 'viewport', 'full', { sel, maxh, pad, fullw } on the whole page, { sel, inview, top, pad, maxh } inside the
# window (for the guide's long page), { union, pad, fullw } round every match of a selector, or { y0, y1 }.
SHOOT_JS = r'''
const fs = require('fs');
const { chromium } = require(require.resolve('playwright', { paths: [process.cwd()] }));
async function shoot(p, j, out, c, r) {
  if (c === 'viewport') await p.screenshot({ path: out });
  else if (c === 'full') await p.screenshot({ path: out, fullPage: true });
  else if (c.union) { const bb = await p.evaluate((s) => { const es = [...document.querySelectorAll(s)]; if (!es.length) return null; const bs = es.map((e) => e.getBoundingClientRect()); return { x: Math.min(...bs.map((b) => b.left)), y: Math.min(...bs.map((b) => b.top)) + scrollY, r: Math.max(...bs.map((b) => b.right)), b: Math.max(...bs.map((b) => b.bottom)) + scrollY }; }, c.union);
    if (!bb) { r.miss = (r.miss || []).concat(c.union); return; } const pad = c.pad || 0; const x = c.fullw ? 0 : Math.max(0, bb.x - pad); const y = Math.max(0, bb.y - pad);
    await p.screenshot({ path: out, fullPage: true, clip: { x, y, width: c.fullw ? j.w : Math.min(j.w - x, bb.r - bb.x + 2 * pad), height: bb.b - bb.y + 2 * pad } }); }
  else if (c.sel && c.inview) { const e = await p.$(c.sel); if (!e) { r.miss = (r.miss || []).concat(c.sel); return; }
    const pad = c.pad || 0; await p.evaluate(([s, off]) => { const el = document.querySelector(s); scrollTo(0, el.getBoundingClientRect().top + scrollY - off); }, [c.sel, (c.top || 0) + pad]); await p.waitForTimeout(500);
    const bb = await e.boundingBox(); const vh = p.viewportSize().height; const y = Math.max(0, bb.y - pad); const h = Math.min(c.maxh || 1568, bb.height + 2 * pad, vh - y); const x = c.fullw ? 0 : Math.max(0, bb.x - pad); const w = c.fullw ? j.w : Math.min(j.w - x, bb.width + 2 * pad);
    if (bb.height + 2 * pad > h + 1) (r.cut = r.cut || []).push([out.split('/').pop(), Math.round(bb.height + 2 * pad), Math.round(h)]);
    await p.screenshot({ path: out, clip: { x, y, width: w, height: h } }); }
  else if (c.sel) { const e = await p.$(c.sel); if (!e) { r.miss = (r.miss || []).concat(c.sel); return; } const bb = await e.boundingBox(); const sy = await p.evaluate(() => scrollY); const pad = c.pad || 0; const y = Math.max(0, bb.y + sy - pad); const h = Math.min(c.maxh || 1568, bb.height + 2 * pad); const x = c.fullw ? 0 : Math.max(0, bb.x - pad); const w = c.fullw ? j.w : Math.min(j.w - x, bb.width + 2 * pad); await p.screenshot({ path: out, fullPage: true, clip: { x, y, width: w, height: h } }); }
  else await p.screenshot({ path: out, fullPage: true, clip: { x: 0, y: c.y0, width: j.w, height: c.y1 - c.y0 } });
}
(async () => {
  const cfg = JSON.parse(fs.readFileSync(process.argv[2], 'utf8'));
  const b = await chromium.launch(); const res = [];
  for (const j of cfg.jobs) {
    const ctx = await b.newContext({ viewport: { width: j.w, height: j.h || 900 }, deviceScaleFactor: 1, colorScheme: j.scheme || 'light' });
    const p = await ctx.newPage(); const r = { url: j.url, w: j.w };
    try {
      if ((j.steps || []).some((s) => s[0] === 'aid')) await p.addInitScript(() => { window.oaAid = 1; });
      await p.goto('file://' + j.url, { waitUntil: 'load', timeout: 180000 });
      await p.evaluate(() => document.fonts && document.fonts.ready);
      for (const [verb, a, a2] of (j.steps || [])) {
        if (verb === 'aid') { await p.waitForFunction(() => !document.documentElement.classList.contains('oa-loading'), null, { timeout: 180000 }).catch(() => {}); await p.waitForTimeout(1200); }
        else if (verb === 'click') { const e = await p.$(a); if (e) await e.click(); else r.miss = (r.miss || []).concat(a); }
        else if (verb === 'hover') { const e = await p.$(a); if (e) await e.hover(); else r.miss = (r.miss || []).concat(a); }
        else if (verb === 'focus') { await p.keyboard.press('Tab'); const ok = await p.evaluate((s) => { const e = document.querySelector(s); if (!e) return false; e.focus(); return true; }, a); if (!ok) r.miss = (r.miss || []).concat(a); }
        else if (verb === 'open') await p.evaluate((s) => document.querySelectorAll(s).forEach((d) => { d.open = true; }), a);
        else if (verb === 'scroll') await p.evaluate(([s, off]) => { const e = document.querySelector(s); if (e) scrollTo(0, e.getBoundingClientRect().top + scrollY - (off || 0)); }, [a, a2]);
        else if (verb === 'wait') await p.waitForTimeout(a);
        else if (verb === 'eval') r.eval = await p.evaluate(a);
        else if (verb === 'shot') await shoot(p, j, a, a2 || 'viewport', r);
        await p.waitForTimeout(120);
      }
      if (j.out) await shoot(p, j, j.out, j.clip || 'viewport', r);
    } catch (e) { r.err = String(e).slice(0, 300); }
    await ctx.close(); res.push(r);
  }
  await b.close(); fs.writeFileSync(cfg.out, JSON.stringify({ ran: new Date().toISOString(), res }));
})();
'''


def gate_ok():
    words = subprocess.run(['bash', str(GATE)], capture_output=True, text=True).stdout.strip()
    print('browsers.sh:', words)
    return 'OK to open one' in words


def save_webp(im, f):
    """A picture into img/ as WebP with no loss, so the board shows each pixel as it was taken."""
    im = im.convert('RGBA') if im.mode in ('P', 'LA') else im if im.mode in ('RGB', 'RGBA') else im.convert('RGB')
    im.save(OUT / 'img' / f, 'WEBP', lossless=True, quality=80, method=4)
    return list(im.size), (OUT / 'img' / f).stat().st_size


def shoot(args):
    load()
    sides = list(SIDES) if args.shoot == 'all' else [args.shoot]
    only = [x for x in args.only.split(',') if x] if args.only else None
    want = lambda names: not only or any(o in nm for nm in names for o in only)
    M = I['m']['shots']
    tmp = SCRATCH / 'shoot'
    tmp.mkdir(parents=True, exist_ok=True)
    (OUT / 'img').mkdir(parents=True, exist_ok=True)
    rec = I['shots']
    rec.update({'board': str(PAGE.relative_to(ROOT)), 'written_by': 'apply2_board_build.py --shoot', 'note': 'One entry a picture in img/, with its side (today: the starting commit; built: the work at the closing run), its size, where it came from and when it was taken.'})
    rec.pop('shots', None)    # the list the two looks kept by hand; this file is now written by --shoot alone
    jobs, expect = [], []
    for b in M['browser']:
        if b['side'] not in sides:
            continue
        names = [b['out']] if b.get('out') else [s[1] for s in b['steps'] if s[0] == 'shot']
        if not want(names):
            continue
        src = SOURCES[b['side']]
        url = src['guide'] if b['page'] == 'guide' else src['exports'] / b['page'].split('/', 1)[1]
        if not Path(url).is_file():
            print('  no page to shoot:', url)
            continue
        png = lambda st: str(tmp / (pic_name(st, b['side'])[:-5] + '.png'))
        j = {'url': str(url), 'w': b['w'], 'h': b['h'], 'scheme': b.get('scheme', 'light'), 'steps': [[s[0], png(s[1]), s[2] if len(s) > 2 else 'viewport'] if s[0] == 'shot' else s for s in b['steps']]}
        if b.get('out'):
            j['out'], j['clip'] = png(b['out']), b.get('clip') or 'viewport'
        jobs.append(j)
        expect += [(st, b['side'], b['page']) for st in names]
    ran = None
    if jobs:
        if not gate_ok():
            sys.exit('the browser gate says wait; run again later')
        for st, side, _ in expect:
            p = tmp / (pic_name(st, side)[:-5] + '.png')
            if p.exists():
                p.unlink()
        js, cf, raw = tmp / 'apply2_shoot.cjs', tmp / 'jobs.json', tmp / 'result.json'
        js.write_text(SHOOT_JS)
        cf.write_text(json.dumps({'jobs': jobs, 'out': str(raw)}))
        nt = tmp / 'tmp'
        nt.mkdir(exist_ok=True)
        r = subprocess.run(['node', str(js), str(cf)], cwd=ROOT / 'work/build', env=dict(os.environ, TMPDIR=str(nt)))
        if r.returncode or not raw.exists():
            sys.exit('the pictures were not taken: the browser did not finish')
        R = json.loads(raw.read_text())
        ran = R['ran']
        for x in R['res']:
            for k in ('err', 'miss', 'cut'):
                if x.get(k):
                    print(f'  {k} at {x["w"]} px on {Path(x["url"]).name}: {x[k]}')
    taken = missing = 0
    for st, side, page in expect:
        p = tmp / (pic_name(st, side)[:-5] + '.png')
        f = pic_name(st, side)
        if not p.is_file():
            missing += 1
            print('  not taken:', f)
            continue
        with Image.open(p) as im:
            px, size = save_webp(im, f)
        rec['pictures'][f] = {'side': side, 'px': px, 'bytes': size, 'from': 'the guide’s page' if page == 'guide' else 'phase-4/' + page.split('/', 1)[1], 'taken': ran}
        taken += 1
    now = subprocess.run(['date', '-u', '+%Y-%m-%dT%H:%M:%SZ'], capture_output=True, text=True).stdout.strip()
    for c in M['copies']:
        if c['side'] not in sides or not want([c['out']]):
            continue
        src = SOURCES[c['side']]['exports'] / c['from']
        f = pic_name(c['out'], c['side'])
        if not src.is_file():
            missing += 1
            print('  no export to copy:', src)
            continue
        if c.get('pdf_page'):
            pre = tmp / f'pdf-{c["out"]}-{c["side"]}'
            subprocess.run(['pdftoppm', '-png', '-f', str(c['pdf_page']), '-l', str(c['pdf_page']), '-scale-to-x', str(c['resize'][0]), '-scale-to-y', '-1', '-singlefile', str(src), str(pre)], check=True)
            im = Image.open(str(pre) + '.png')
        else:
            im = Image.open(src)
            im.load()
            if c.get('crop'):
                x, y, w, h = c['crop']
                im = im.crop((x, y, x + w, y + h))
            if c.get('resize') and list(im.size) != list(c['resize']):
                im = im.convert('RGB').resize(tuple(c['resize']), Image.LANCZOS)
        px, size = save_webp(im, f)
        how = (f', page {c["pdf_page"]}' if c.get('pdf_page') else '') + (', its foot band' if c.get('crop') else '') + (', resized' if c.get('resize') and not c.get('pdf_page') else '')
        rec['pictures'][f] = {'side': c['side'], 'px': px, 'bytes': size, 'from': 'phase-4/' + c['from'] + how, 'taken': now}
        taken += 1
    for side in sides:
        g = SOURCES[side]['guide']
        blob = g.read_bytes() if g.is_file() else b''
        rec['builds'][side] = {'label': SOURCES[side]['label'], 'guide': str(g), 'guide_bytes': len(blob), 'guide_sha256': hashlib.sha256(blob).hexdigest(), 'ran': ran or now,
                               'taken': sum(1 for x in rec['pictures'].values() if x.get('side') == side)}
    SHOTS.write_text(json.dumps(rec, indent=1, ensure_ascii=False, sort_keys=True) + '\n', encoding='utf-8')
    print(f'{"+".join(sides)}: {taken} pictures written to {OUT.relative_to(ROOT)}/img, {missing} not taken; {SHOTS.relative_to(ROOT)} updated')


def prune(args):
    load()
    keep = named_files()
    gone = [p for p in sorted((OUT / 'img').iterdir()) if p.name not in keep]
    for p in gone:
        p.unlink()
        I['shots']['pictures'].pop(p.name, None)
        print('  taken out:', p.name)
    left = sorted(p.name for p in (OUT / 'img').iterdir())
    for k in [k for k in I['shots']['pictures'] if k not in left]:
        I['shots']['pictures'].pop(k)
    SHOTS.write_text(json.dumps(I['shots'], indent=1, ensure_ascii=False, sort_keys=True) + '\n', encoding='utf-8')
    print(f'{len(gone)} files taken out; img/ holds {len(left)} files, {sum((OUT / "img" / x).stat().st_size for x in left):,} bytes')


# ================================================================ the board's own browser check (the fresh-eyes board's)

CHECK_JS = FE.CHECK_JS.replace('The elevation board', 'The Apply 2 board').replace('elevation_board_build.py', 'apply2_board_build.py')


def browser_check(args):
    if not gate_ok():
        sys.exit('the browser gate says wait; run again later')
    CHECK_DIR.mkdir(parents=True, exist_ok=True)
    src = PAGE.read_text(encoding='utf-8')
    wrapped = src.replace('<head>\n', '<head>\n' + G4.HOST_HEAD + f'<base href="file://{OUT}/">\n', 1)
    wp = CHECK_DIR / 'wrapped.html'
    wp.write_text(wrapped, encoding='utf-8')
    js = CHECK_DIR / 'apply2_check.cjs'
    js.write_text(CHECK_JS)
    cf, raw = CHECK_DIR / 'apply2_check.json', CHECK_DIR / 'check-raw.json'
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
            'heights': {str(x['width']): x.get('height') for x in runs if x['scheme'] == 'light'}, 'runs': runs,
            'page_sha256': hashlib.sha256(src.encode()).hexdigest(), 'body_sha': body_sha(src)}
    (CHECK_DIR / 'check-results.json').write_text(json.dumps(summ, indent=1))
    print(json.dumps({k: v for k, v in summ.items() if k != 'runs'}))
    for x in runs:
        for a in x['axe']:
            print(f'  axe at {x["width"]} {x["scheme"]}: {a}')
        for k in ('broken', 'unloaded', 'sized_off'):
            if x.get(k):
                print(f'  {k} at {x["width"]} {x["scheme"]}: {x[k][:6]}')
    return 1 if (summ['axe_total'] or summ['overflow_total'] or summ['broken'] or summ['unloaded'] or summ['upscaled']) else 0


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--check', action='store_true', help='build, then run the board’s browser check on the wrapped copy and build again with its result')
    ap.add_argument('--shoot', choices=['today', 'built', 'all'], help='take the manifest’s pictures of one side or both, then stop')
    ap.add_argument('--only', help='shoot only the pictures whose names hold one of these words, comma separated')
    ap.add_argument('--prune', action='store_true', help='take out of img/ every file the manifest does not name, then stop')
    ap.add_argument('--gaps', action='store_true', help='print each labeled gap')
    a = ap.parse_args()
    if a.shoot:
        shoot(a)
        return
    if a.prune:
        prune(a)
        return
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
