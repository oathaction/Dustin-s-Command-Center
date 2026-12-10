"""The Apply 1 board: what was built from Dustin's answers on the fresh-eyes board, today beside the change (brief
work/handoffs/apply-1/20261210_Apply-1-Board-Brief.md; section 2.5 of 20261210_Apply-1-Brief.md).

Six panels, in this order: what Dustin decides by name (B37 as built, Rules 14.20 and 18.15, the short titles), with the
reply line; what a reader now sees, one card a decision, each pair of pictures side by side; what was made in a nearest
form; what was found and not made; the bytes; Tested and Not tested.

Usage, from the project folder:
  python3 -I work/build/scripts/apply/apply1_board_build.py                       the page
  python3 -I work/build/scripts/apply/apply1_board_build.py --shoot before        the pictures of today's page, from version 21's build
  python3 -I work/build/scripts/apply/apply1_board_build.py --shoot after --page PATH    the pictures of the build of record
  python3 -I work/build/scripts/apply/apply1_board_build.py --check               the page, then the board's own checks in one browser

It is written in the form of work/build/scripts/fresh-eyes/elevation_board_build.py and takes that board's page frame,
themes, Markdown reader, picture rows and browser check by import (and through it Gate 4's and board 2's).

What it reads at each build:
  work/boards/apply-1/board-manifest.json    the cards, their words and their pictures (the design director's file)
  work/boards/apply-1/board-shots.json       what --shoot wrote: each picture's size, the measures taken with it, the build it came from
  work/boards/apply-1/img/                   the pictures (--shoot writes the WebP files; the six charts' PNG files are the data visualization lead's)
  work/boards/apply-1/board-data.json        the main session's file, written by apply1_board_data.py and never by hand:
                                             panel 1's items and the reply line, panel 3's rows, panel 4's rows and
                                             what moved to later chats, panel 5's bytes, panel 6's two lists
  work/handoffs/apply-1/20261210_Apply-1-Measures.json          what the shorter descriptions returned, and B37's own rows
  work/handoffs/apply-1/20261210_Apply-1-Editor-Notes.md        the list of short titles (DR-473), word for word
A picture, a list or a file that is not there yet is drawn as a labeled gap and never stops the build.

It writes one file, work/boards/apply-1/20261210_Apply-1-Board.html, and with --shoot the pictures and board-shots.json.
Its check files and the board's text for the editor go to scratch (OA_BOARD_SCRATCH, or the chat's scratch folder).

--shoot opens one browser, only when the chat's browser gate prints "OK to open one", and takes each view the manifest
names for that side with work/build/scripts/apply/apply1_board_shots.cjs. The "after" side loads the page as a reader's
browser gets it (Engineer S's contract C4: the loading aid on, and a wait until it has finished).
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

sys.dont_write_bytecode = True   # the imports below must leave no file in the repository
from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'fresh-eyes'))
import elevation_board_build as FE   # the fresh-eyes board: its tidy Markdown, its picture styles and its browser check

G4, B2 = FE.G4, FE.B2

ROOT = Path(__file__).resolve().parents[4]
OUT = ROOT / 'work/boards/apply-1'
PAGE = OUT / '20261210_Apply-1-Board.html'
MANIFEST = OUT / 'board-manifest.json'
SHOTS = OUT / 'board-shots.json'
HO = ROOT / 'work/handoffs/apply-1'
MEASURES = HO / '20261210_Apply-1-Measures.json'
DATA = OUT / 'board-data.json'
OWNERS = {'Editor': 'The editor', 'Engineer-S': 'Engineer S', 'Engineer-C': 'Engineer C', 'Research': 'The research lead',
          'Dataviz': 'The data visualization lead', 'Accessibility': 'The accessibility lead', 'Design': 'The design director'}
_CHAT = Path('/tmp/claude-0/s/452455676017/scratchpad')
SCRATCH = Path(os.environ.get('OA_BOARD_SCRATCH') or (_CHAT / 'a1/DD/board' if _CHAT.exists() else Path(tempfile.gettempdir()) / 'oa-apply1-board'))
GATE = Path(os.environ.get('OA_BROWSER_GATE') or (_CHAT / 'browsers.sh' if (_CHAT / 'browsers.sh').exists() else ROOT / 'work/build/scripts/phase-4/browsers_gate.sh'))
BEFORE_PAGE = _CHAT / 'build0/guide.html'    # version 21's build, as the main session built it at the start of the chat
CHECK_DIR = SCRATCH / 'check'
TEXT_DUMP = SCRATCH / '20261210_Apply-1-Board-Text.md'
SHOOTER = Path(__file__).resolve().parent / 'apply1_board_shots.cjs'

SEARCH = ('A private review board for the Oath & Action brand guide, Edition 06. It shows what the first apply pass built from '
          'Dustin Cathcart’s answers on the fresh-eyes board, today’s page beside each change, and the things that need his word, by name.')

e = html.escape
n, num, listed = B2.n, B2.num, B2.listed
inline, md, tidy = FE.inline, FE.md, FE.tidy

SAID = {}      # every line this script writes itself, by key
GAPS = []      # every labeled gap the page drew
PICS = 0
I = {}
COLW, GAP = FE.COLW, FE.GAP
SIDES = {'before': 'Today', 'after': 'As built'}


def say(key, text):
    SAID[key] = text
    return text


def gap(what):
    GAPS.append(what)
    return f'<div class="slot gap"><p class="slot-k">Not here yet</p><p>{e(what)}</p></div>'


# ================================================================ what the board reads

def load():
    I['m'] = json.loads(MANIFEST.read_text(encoding='utf-8'))
    I['shots'] = json.loads(SHOTS.read_text(encoding='utf-8')) if SHOTS.is_file() else {'pictures': {}, 'builds': {}}
    I['measures'] = json.loads(MEASURES.read_text(encoding='utf-8')) if MEASURES.is_file() else None
    I['data'] = json.loads(DATA.read_text(encoding='utf-8')) if DATA.is_file() else {}
    names = set()
    for c in I['m']['cards']:
        for v in c.get('views', []):
            for side in SIDES:
                f = pic_file(v, side)
                if f in names:
                    sys.exit(f'the manifest names one picture twice: {f}')
                names.add(f)


def notes_section(owner_file, head):
    """One '## head' section of an owner's notes, or '' when the file or the section is not there."""
    f = HO / f'20261210_Apply-1-{owner_file}-Notes.md'
    if not f.is_file():
        return ''
    m = re.search(r'^## ' + re.escape(head) + r'[^\n]*\n(.*?)(?=^## |\Z)', f.read_text(encoding='utf-8'), flags=re.S | re.M)
    return m.group(1).strip() if m else ''


# ================================================================ pictures

def pic_file(v, side):
    return f"img/{I['m']['date']}_{v['name']}-{side.capitalize()}-{v['w']}.{v.get('ext', 'webp')}"


def size_of(v, side):
    """A picture's drawn size in CSS px: its pixels over the scale it was taken at (two device pixels a CSS pixel unless
    the view says otherwise), or over 'shown_div' for a picture the board enlarges. None when the file is not there."""
    f = OUT / pic_file(v, side)
    if not f.is_file():
        return None
    try:
        with Image.open(f) as im:
            pw, ph = im.size
    except OSError:
        return None
    d = v.get('shown_div') or v.get('dsf') or 2
    return round(pw / d), round(ph / d)


def wanted(v, side):
    """Whether the view has a picture on this side at all."""
    if v.get('ext') == 'png':
        return True          # the six charts: both sides are the data visualization lead's files
    return v.get(side) is not None


def figure(c, v, side, reduced=None):
    global PICS
    f = pic_file(v, side)
    wh = size_of(v, side)
    kind = SIDES[side]
    if not wh:
        why = ('is taken from the build of record once the main session names it' if side == 'after'
               else 'was not found on today’s page, or has not been taken')
        return gap(f'{kind}: {v["label"]}. This picture ({f}) {why}.')
    w, h = wh
    PICS += 1
    alt = v.get(f'alt_{side}') or f'{kind}. {v["label"]}.'
    rec = I['shots']['pictures'].get(f, {})
    cap = f'<span class="label">{e(kind)}</span><span class="vh">. </span>' + inline(v['label']) + ('' if v['label'].rstrip().endswith(('.', '?', '”')) else '.')
    look = v.get(f'look_{side}') or v.get('look')   # S9: what to look for, said once in the caption
    if look:
        cap += ' ' + inline(look)
    bits = []
    d = v.get('shown_div') or v.get('dsf') or 2
    taken = v.get('dsf') or 2
    if reduced:
        bits.append(f'Reduced here to stand side by side, about {reduced} percent at a 1440 px window. Press the picture to see it alone at full size.')
    elif taken != d:
        bits.append(f'Enlarged {num(taken // d)} times, {n(w)} px wide here.')
    elif w > COLW:
        bits.append(f'Drawn at the column’s width here. Press it to see it alone at its true size, {n(w)} px wide.')
    else:
        bits.append(f'True size, {n(w)} px wide.')
    for k, words in (v.get('say') or {}).items():   # a measure taken with the picture, said in the view's own words
        mm = (rec.get('measure') or {}).get(k)
        if mm:
            bits.append(words.replace('{h}', n(round(mm['h']))).replace('{w}', n(round(mm['w']))))
    if v.get(f'note_{side}'):
        bits.append(v[f'note_{side}'])
    if v.get('made_by') == 'DV':
        bits.append('Picture by the data visualization lead.')
    cap += ' <span class="note">' + ' '.join(e(b) for b in bits) + '</span>'
    return (f'<figure class="pic" style="--w:{w}px"><a class="imglink" href="{e(f)}" target="_blank" rel="noopener">'
            f'<img src="{e(f)}" width="{w}" height="{h}" loading="lazy" decoding="async" alt="{e(alt)}">'
            f'<span class="vh"> (opens the picture alone)</span></a><figcaption>{cap}</figcaption></figure>')


def view_row(c, v):
    """One view: today's picture and the built one side by side. Two pictures too wide for the column stand reduced
    and say so; a wide strip stands over the other."""
    sides = [s for s in SIDES if wanted(v, s)]
    sized = {s: size_of(v, s) for s in sides}
    known = [wh for wh in sized.values() if wh]
    if not sides:
        return ''
    if any(w >= 900 and h <= 0.45 * w for w, h in known):
        return '<div class="cmp col">' + ''.join(figure(c, v, s) for s in sides) + '</div>'
    total = sum(w for w, h in known) + GAP * (len(known) - 1) if known else 0
    if len(known) == 2 and total > COLW:
        red = round(100 * (COLW - GAP) / sum(w for w, h in known))
        return '<div class="cmp fit">' + ''.join(figure(c, v, s, red) for s in sides) + '</div>'
    return '<div class="cmp">' + ''.join(figure(c, v, s) for s in sides) + '</div>'


def words_table(rows, now='Now'):
    if not rows:
        return ''
    body = ''.join(f'<tr><th scope="row">{inline(r["where"])}</th><td>{inline(r.get("before") or "Nothing here today.")}</td><td>{inline(r["after"])}</td></tr>' for r in rows)
    return (f'<table class="words"><thead><tr><th scope="col">Where</th><th scope="col">Today</th><th scope="col">{now}</th></tr></thead>'
            f'<tbody>{body}</tbody></table>')


def bytes_for(label):
    M = I['measures']
    if not M:
        return None
    rows = [r for r in M['rows'] if r.get('label', '').startswith(label)]   # a row that only mentions the code among others is another change's
    return (sum(r['bytes'] for r in rows), len(rows)) if rows else None


def card(c, h=3, tag=None):
    out = [f'<div class="dcard" id="c-{e(c["id"])}">']
    if tag:
        out.append(f'<p class="tag">{e(tag)}</p>')
    item = c.get('_item') or {}    # panel 1: the main session's words for this decision
    title = (f'{c["n"]}. ' if c.get('n') else '') + (item.get('title') or c['title'])
    out.append(f'<h{h} id="h-{e(c["id"])}">{inline(title)}</h{h}>')
    if item.get('asks'):
        out.append(f'<p>{inline(item["asks"])}</p>')
    for t in c.get('text', []):
        out.append(f'<p>{inline(t)}</p>')
    if c.get('codes'):
        out.append(f'<p class="note">Findings and decisions behind this card: {e(", ".join(c["codes"]))}.</p>')
    if c.get('bytes_label'):
        b = bytes_for(c['bytes_label'])
        if b:
            out.append(f'<p class="rec">In the files its generators wrote, {e(c["bytes_label"])} measures {e(signed(b[0]))} bytes across {num(b[1])} measured {"change" if b[1] == 1 else "changes"}, by the owners’ own count. A count that names {e(c["bytes_label"])} beside other changes is left out.</p>')
        else:
            out.append(gap(f'The bytes of {c["bytes_label"]}: no measure carries its name yet.'))
    words = c.get('words')
    if item.get('today') and item.get('proposed'):
        pairs = [{'where': item.get('code') or c['title'], 'before': item['today'], 'after': item['proposed']}]
        pairs += [{'where': x['label'], 'before': x['today'], 'after': x['proposed']} for x in item.get('more') or []]
        out.append(words_table(pairs, now='Proposed'))
        words = None
    if words and not c.get('words_last'):
        out.append(words_table(words))
    if c.get('together'):   # two built pictures to compare with each other, such as the search in the masthead and in the phone menu
        out.append('<div class="cmp">' + ''.join(figure(c, v, c['together']) for v in c.get('views', [])) + '</div>')
    else:
        for v in c.get('views', []):
            out.append(view_row(c, v))
    if words and c.get('words_last'):   # a card whose pictures are its subject: the words that changed beside them follow
        out.append(f'<h{h + 1}>The words that changed with it</h{h + 1}>' + words_table(words))
    if c.get('words_from'):
        rows = (I['m'].get('word_lists') or {}).get(c['words_from'])
        out.append(words_table(rows) if rows else gap(f'The list of word changes for this card ({c["words_from"]}) is not in the manifest yet.'))
    if c.get('reads_from'):
        rd = (I['m'].get('lists') or {}).get(c['reads_from'])
        if rd:
            out.append(f'<h{h + 1}>{inline(rd["title"])}</h{h + 1}>' + (f'<p class="note">{inline(rd["note"])}</p>' if rd.get('note') else '')
                       + '<ol class="plain">' + ''.join(f'<li>{inline(x)}</li>' for x in rd['items']) + '</ol>')
        else:
            out.append(gap(f'The list for this card ({c["reads_from"]}) is not in the manifest yet.'))
    if c.get('table_from') == 'editor:dr473':
        sec = notes_section('Editor', 'DR-473')
        i = sec.find('**Changed in Apply 1**')
        if i < 0:
            out.append(gap('The editor’s list of short titles (its notes, “DR-473: where a bill’s or a law’s short title prints”) was not found at this build.'))
        else:
            if item.get('h12'):
                out.append(f'<p>{e(say("h12_k", "House rule H12’s new words, which each row of the list is read against:"))}</p><blockquote><p>{inline(item["h12"])}</p></blockquote>')
            out.append(f'<h{h + 1}>The editor’s list, word for word</h{h + 1}>' + short_titles(sec[i:], c.get('split') or {}, h + 2))
    out.append('</div>')
    return ''.join(x for x in out if x)


def short_titles(text, split, h):
    """The editor's list, word for word. The creative director's S9: its table of numbered rows prints as two tables, the
    rows the studio recommends changing and the rows that would stand, each row under its own number. If the list no
    longer holds a numbered table, or a number the manifest names is gone, it prints as it stands."""
    lines = text.split('\n')
    k = next((i for i, l in enumerate(lines) if l.startswith('| # |')), None)
    change = set(split.get('change') or [])
    if k is None or not change:
        return md(text, h=h)
    j = k + 2
    while j < len(lines) and lines[j].startswith('|'):
        j += 1
    head, rows = lines[k:k + 2], lines[k + 2:j]

    def number(line):
        m = re.match(r'\|\s*(\d+)\s*\|', line)
        return int(m.group(1)) if m else None

    a = [l for l in rows if number(l) in change]
    b = [l for l in rows if number(l) not in change]
    if len(a) != len(change) or not b:
        return md(text, h=h)
    return (md('\n'.join(lines[:k]), h=h)
            + f'<h{h}>{e(say("st_change", split["change_head"]))}</h{h}>' + md('\n'.join(head + a), h=h)
            + f'<h{h}>{e(say("st_stand", split["stand_head"]))}</h{h}>' + md('\n'.join(head + b), h=h)
            + md('\n'.join(lines[j:]), h=h))


def signed(v):
    return ('+' if v > 0 else '\u2212' if v < 0 else '') + n(abs(v))


# ================================================================ the six panels

def cards_of(panel):
    return [c for c in I['m']['cards'] if c['panel'] == panel]


def sec_decide():
    D = I['data'].get('decisions') or {}
    items = {x.get('code'): x for x in D.get('items') or []}
    k = num(len(items)) if items else 'three'
    out = [f'<section aria-labelledby="h-decide" id="decide"><h2 id="h-decide">{e(say("h_decide", "What you decide, by name"))}</h2>',
           f'<p class="lede">{e(say("decide_lede", f"{k.capitalize()} things need your word. Each stands below with today’s words or drawing beside the change. One reply line at the end of this panel answers all {k}. Everything after it on this board is a report of what was built."))}</p>']
    if not items:
        out.append(gap('The three items and the reply line come from the main session’s data file (board-data.json, “decisions”).'))
    for c in cards_of('decide'):
        c['_item'] = items.get(c.get('data_code')) or {}
        out.append(card(c, tag=say('tag_decide', 'For your answer')))
    reply = D.get('reply_line') or I['m'].get('reply') or ''
    out.append(f'<div class="reply" id="reply"><p class="reply-k">{e(say("reply_k", f"The reply, if you agree with all {k}"))}</p>'
               f'<p class="reply-t">{inline(reply)}</p>'
               f'<p class="note">{e(say("reply_note", "To change a part, name it. If you say no to B37, we take that work out and the rest of this pass stays as it is."))}</p></div>')
    return ''.join(out) + '</section>'


def sec_reader():
    cs = cards_of('reader')
    out = [f'<section aria-labelledby="h-reader" id="reader"><h2 id="h-reader">{e(say("h_reader", "What a reader now sees"))}</h2>',
           f'<p class="lede">{e(say("reader_lede", "One card for each part of the guide this pass changed. Today’s page stands at the left of each pair and the built page at the right, each at its true size where the window allows."))}</p>',
           '<nav class="toc cardtoc" aria-label="The cards"><ol>' + ''.join(f'<li><a href="#c-{e(c["id"])}">{inline(c["title"])}</a></li>' for c in cs) + '</ol></nav>']
    for c in cs:
        out.append(card(c))
    return ''.join(out) + '</section>'


def sec_nearest():
    out = [f'<section aria-labelledby="h-nearest" id="nearest"><h2 id="h-nearest">{e(say("h_nearest", "Made in a nearest form"))}</h2>',
           f'<p class="lede">{e(say("nearest_lede", "Where a change could not be made as specified, its owner made the nearest form that keeps its meaning. Each row says what was specified, what was built and why."))}</p>']
    rows = I['data'].get('nearest_form')
    if rows:
        out.append('<table class="nf"><thead><tr><th scope="col">The change</th><th scope="col">Specified</th><th scope="col">Built</th><th scope="col">Why</th></tr></thead><tbody>'
                   + ''.join(f'<tr><th scope="row">{inline(r["change"])}</th><td>{inline(r["specified"])}</td><td>{inline(r["built"])}</td><td>{inline(r["why"])}</td></tr>' for r in rows)
                   + '</tbody></table>')
    else:
        out.append(gap('The table of nearest forms comes from the main session’s data file (board-data.json, “nearest_form”).'))
    for c in cards_of('nearest'):
        out.append(card(c))
    return ''.join(out) + '</section>'


# Where a row that was found and not made goes next, read from its status first and then from its fix and its reason.
DEST = [('Apply 2', r'Apply 2'), ('Apply 3', r'Apply 3'), ('Chat 17, the chart pass', r'chat 17'), ('Chat 18', r'chat 18'),
        ('The atlas’s next version', r'atlas’s next version|next version of the atlas|the atlas’s own (file|data|words)'),
        ('Phase 5, the finishing pass', r'Phase 5|finishing pass')]
EYE, DONE, OPEN = 'For your eye on this board', 'Made or closed since it was flagged', 'Open, with no chat named yet'


def dest_of(r):
    st = r.get('status') or ''
    if re.match(r'(Made|Closed)\b', st):
        return DONE
    for name, pat in DEST:
        if re.search(pat, st, re.I):
            return name
    if re.search(r'Dustin', st):
        return EYE
    blob = ' '.join([r.get('fix') or '', r.get('why') or ''])
    for name, pat in DEST:
        if re.search(pat, blob, re.I):
            return name
    return OPEN


def sec_notmade():
    out = [f'<section aria-labelledby="h-notmade" id="notmade"><h2 id="h-notmade">{e(say("h_notmade", "Found and not made"))}</h2>']
    moved = I['data'].get('moved')
    rows = I['data'].get('not_made')
    if moved:
        out.append(f'<h3 id="h-moved">{e(say("h_moved", "What you moved out of this chat"))}</h3>'
                   '<table class="narrow mv"><thead><tr><th scope="col">To</th><th scope="col">What</th><th scope="col">By</th></tr></thead><tbody>'
                   + ''.join(f'<tr><th scope="row">{inline(r["to"])}</th><td>{inline(r["what"])}</td><td>{inline(r["by"])}</td></tr>' for r in moved)
                   + '</tbody></table>')
    if not rows:
        out.append(gap('The rows found and not made come from the main session’s data file (board-data.json, “not_made”).'))
        return ''.join(out) + '</section>'
    out.append(f'<p class="lede">{e(say("notmade_lede", f"The owners flagged {num(len(rows))} things in this chat that they could not make as asked. Each row is in its owner’s words, and two letters stand for an owner: ED the editor, DD the design director, DV the data visualization lead, RL the research lead, AL the accessibility lead, EC and ES Engineers C and S, CD the creative director. The rows stand below in groups, by where each goes next; the last group holds the rows made or closed since."))}</p>')
    groups = {}
    for r in rows:
        groups.setdefault(dest_of(r), []).append(r)
    order = [d for d, _ in DEST] + [EYE, OPEN, DONE]
    out.append('<nav class="toc cardtoc" aria-label="Where the rows go"><ol>' + ''.join(f'<li><a href="#nm-{i}">{e(d)} ({n(len(groups[d]))})</a></li>' for i, d in enumerate(order) if d in groups) + '</ol></nav>')
    for i, dest in enumerate(order):
        if dest not in groups:
            continue
        out.append(f'<h3 id="nm-{i}">{e(dest)} ({n(len(groups[dest]))})</h3><table class="nm"><thead><tr><th scope="col">Code</th><th scope="col">Where</th>'
                   '<th scope="col">What is wrong</th><th scope="col">Suggested fix</th><th scope="col">Why not made</th><th scope="col">Status</th><th scope="col">From</th></tr></thead><tbody>'
                   + ''.join(f'<tr><th scope="row">{inline(r["code"])}</th><td>{inline(r["where"])}</td><td>{inline(r["wrong"])}</td><td>{inline(r["fix"])}</td><td>{inline(r["why"])}</td>'
                             f'<td>{inline(r["status"])}</td><td>{e(OWNERS.get(r["owner"], r["owner"]))}</td></tr>' for r in groups[dest])
                   + '</tbody></table>')
    return ''.join(out) + '</section>'


def sec_bytes():
    out = [f'<section aria-labelledby="h-bytes" id="bytes"><h2 id="h-bytes">{e(say("h_bytes", "The bytes"))}</h2>']
    B = I['data'].get('bytes')
    if not B:
        out.append(gap('The bytes come from the main session’s data file (board-data.json, “bytes”).'))
        return ''.join(out) + '</section>'
    out.append(f'<p class="lede">{e(say("bytes_lede", "The guide is one page. It weighed"))} {n(B["base_page"])} bytes before this pass and weighs {n(B["page"])} now, '
               f'a net change of {e(signed(B["net"]))} bytes. The pass stops if the net passes {n(B["stop_net"])}. The page stands {n(B["under_16_mb"])} bytes under 16 MB.</p>')
    ws = B.get('weigh_ins') or []
    if ws:
        out.append('<h3>Each weigh-in</h3><table class="narrow"><thead><tr><th scope="col">Weigh-in</th><th scope="col" class="num">Page, bytes</th><th scope="col" class="num">Net</th></tr></thead><tbody>'
                   + ''.join(f'<tr><th scope="row">{inline(p["label"][:1].upper() + p["label"][1:])}</th><td class="num">{n(p["page_bytes"])}</td><td class="num">{e(signed(p["net_bytes"]))}</td></tr>' for p in ws)
                   + '</tbody></table>')
    moved = {k: v for k, v in (B.get('chapters_moved') or {}).items() if v}
    if moved:
        out.append('<h3>Each chapter’s change</h3><table class="narrow"><thead><tr><th scope="col">Chapter</th><th scope="col" class="num">Bytes</th></tr></thead><tbody>'
                   + ''.join(f'<tr><th scope="row">{e(k)}</th><td class="num">{e(signed(v))}</td></tr>' for k, v in sorted(moved.items()))
                   + '</tbody></table>')
    parts = {k: v for k, v in (B.get('parts_moved') or {}).items() if v}
    if parts:
        out.append('<h3>Outside the chapters</h3><table class="narrow"><thead><tr><th scope="col">Part of the page</th><th scope="col" class="num">Bytes</th></tr></thead><tbody>'
                   + ''.join(f'<tr><th scope="row">{e(k[:1].upper() + k[1:])}</th><td class="num">{e(signed(v))}</td></tr>' for k, v in sorted(parts.items()))
                   + '</tbody></table>')
    M = I['measures']
    short = [r for r in (M or {}).get('rows', []) if re.search(r'FE10-04|FE13-06|short description', r.get('label', ''), re.I) and r['bytes'] < 0]
    if short:
        out.append(f'<p>The shorter descriptions (FE10-04 with FE13-06) changed the files their generators wrote by {e(signed(sum(r["bytes"] for r in short)))} bytes, across {num(len(short))} measured {"change" if len(short) == 1 else "changes"}.</p>')
    out.append(f'<p class="note">{e(say("bytes_note", "Figures from the main session’s weigh-ins of the built page. An owner’s own measure counts the files a generator wrote, which runs over what reaches the page."))}</p>')
    return ''.join(out) + '</section>'


def body_sha(page_html):
    return hashlib.sha256(re.sub(r'<section aria-labelledby="h-tested" id="tested">.*?</section>', '', page_html, flags=re.S).encode()).hexdigest()


def board_lines():
    C = I.get('check')
    if C and C.get('body_sha') != I.get('body_sha'):
        C = None   # the check read an earlier build
    B = I['shots'].get('builds') or {}
    tested = [e('This board’s text check on this build: ' + I.get('text_line', ''))]
    tested.append(e(f'{n(PICS)} pictures placed on this build, each read from its file for its size.'))
    for side, kind in (('before', 'Today’s pictures'), ('after', 'The built pictures')):
        b = B.get(side)
        if b:
            tested.append(e(f'{kind}: taken {b["ran"][:16].replace("T", " ")} UTC from {b["label"]} ({n(b["bytes"])} bytes, SHA-256 {b["sha256"][:12]}), '
                            f'{n(b["taken"])} pictures, {n(b["missing"])} targets not found.'))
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
        out.append(f'<h3>{head}</h3>' + ('<ul class="plain">' + ''.join(f'<li>{inline(x)}</li>' for x in rows) + '</ul>' if rows
                                         else f'<p class="note">{e(say("wait_" + key, "This list is written at the close of the chat, once the last checks have run. It is empty until then."))}</p>'))
    out.append('<h3>This board: tested</h3><ul class="plain">' + ''.join(f'<li>{x}</li>' for x in t) + '</ul>'
               '<h3>This board: not tested</h3><ul class="plain">' + ''.join(f'<li>{x}</li>' for x in nt) + '</ul>')
    return ''.join(out) + '</section>'


# ================================================================ page

CSS_EXTRA = FE.CSS_EXTRA + r'''
table.words td, table.words th, table.nf td, table.nm td { overflow-wrap: anywhere }
@media (min-width: 761px) {
  table.words { table-layout: fixed }
  table.words th[scope="row"] { width: 20% }
  table.words td { width: 40% }
  table.nf th[scope="row"] { width: 18% }
  table.nm th[scope="row"], table.mv th[scope="row"] { white-space: nowrap }
  table.nm td:nth-child(6) { min-width: 8rem }
  table.nm td:nth-child(7) { min-width: 7rem }
}
table.words th[scope="row"], table.nf th[scope="row"] { font-weight: 600 }
.dcard .cmp { margin-top: 20px }
.reply { margin-top: 48px }
ol.asks { margin: 12px 0 8px; padding-left: 1.5em; max-width: 46rem; font-size: 17px; line-height: 1.4 }
ol.asks li { margin: 0; padding: 0 }
ol.asks a { display: inline-block; padding: 10px 0; font-weight: 600; vertical-align: top }   /* a row 44 px tall where the question holds one line */
'''


def ask_lines(items):
    """The creative director's S9: each thing Dustin decides as one linked line under the opening paragraph, in the
    question that opens its own asking line (the main session's words)."""
    cards = {c.get('data_code'): c for c in cards_of('decide')}
    out = []
    for it in items:
        c = cards.get(it.get('code'))
        if not c:
            continue
        m = re.match(r'[^?]*\?', it.get('asks') or '')
        out.append(f'<li><a href="#c-{e(c["id"])}">{inline(m.group(0) if m else it.get("title") or c["title"])}</a></li>')
    return '<ol class="asks">' + ''.join(out) + '</ol>' if out else ''


def page(body):
    css = B2.CSS + CSS_EXTRA
    for k, v in B2.tokens().items():
        css = css.replace('{' + k + '}', v)
    items = (I['data'].get('decisions') or {}).get('items') or []
    k = num(len(items)) if items else 'three'
    lede = say('lede', 'You approved the fresh-eyes plan on December 10. This board shows what Apply 1, the first of three passes that carry out that plan, built in the '
                       'guide’s chapters and in its shell, the page around them: today’s page beside each change. On a narrow screen today’s picture comes first and '
                       f'the built one stands under it. The board opens on the {k} things that need your word.')
    toc = [('decide', 'What you decide'), ('reply', 'The reply'), ('reader', 'What a reader now sees'), ('nearest', 'Made in a nearest form'),
           ('notmade', 'Found and not made'), ('bytes', 'The bytes'), ('tested', 'Tested and Not tested')]
    return ('<!doctype html>\n<html lang="en">\n<head>\n<meta charset="utf-8">\n<title>Oath &amp; Action Edition 06: Apply 1 board</title>\n'
            f'<meta name="claude:search" content="{e(SEARCH)}">\n<meta name="robots" content="noindex, nofollow">\n'
            '<meta name="viewport" content="width=device-width, initial-scale=1">\n'
            '<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>\n'
            '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700&family=Inter+Tight:wght@700;800&display=swap">\n'
            f'<style>{css}</style>\n</head>\n<body>\n<div class="wrap">'
            '<header class="mast"><span class="word" role="img" aria-label="Oath &amp; Action">OATH<span class="amp">&amp;</span>ACTION</span>'
            f'<span class="kick">{e(say("mast", "Edition 06, Apply 1 board, December 10, 2026"))}</span>'
            '<div class="themes" role="group" aria-label="The board’s theme"><button type="button" data-t="auto" aria-pressed="true">Match my device</button>'
            '<button type="button" data-t="light" aria-pressed="false">Light</button><button type="button" data-t="dark" aria-pressed="false">Dark</button></div></header><main>'
            f'<p class="kick" style="margin-top:32px">{e(say("for", "For Dustin Cathcart, Founder and Editor. Private."))}</p>'
            f'<h1>{e(say("h1", "Apply 1, as built"))}</h1>'
            f'<p class="lede">{e(lede)}</p>' + ask_lines(items) +
            '<nav class="toc" aria-label="On this board"><ol>' + ''.join(f'<li><a href="#{a}">{e(say("toc_" + a, t))}</a></li>' for a, t in toc) + '</ol></nav>'
            + body +
            '</main><footer class="foot"><p>Built by <code>work/build/scripts/apply/apply1_board_build.py</code> from '
            '<code>work/boards/apply-1/board-manifest.json</code>, the main session’s <code>board-data.json</code> and the editor’s notes in '
            '<code>work/handoffs/apply-1/</code>, as each stands at this build.</p></footer></div>\n'
            f'<script>{B2.THEME_JS}</script>\n</body>\n</html>\n')


def own_words():
    """Every word this board writes itself: the script's lines and the manifest's."""
    out = list(SAID.values())
    for c in I['m']['cards']:
        out += [c['title']] + c.get('text', [])
        for v in c.get('views', []):
            out += [v['label'], v.get('alt_before') or '', v.get('alt_after') or '', v.get('note_before') or '', v.get('note_after') or '',
                    v.get('look') or '', v.get('look_before') or '', v.get('look_after') or ''] + list((v.get('say') or {}).values())
        for w in c.get('words') or []:
            out += [w['where']]
    for rows in (I['m'].get('word_lists') or {}).values():
        out += [r['where'] for r in rows]
    for rd in (I['m'].get('lists') or {}).values():
        out += [rd['title'], rd.get('note') or '']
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
    if fails:
        sys.exit(f'the text check fails: {fails}')
    return report


def dump_text(page_html):
    d = G4.Dump()
    d.feed(page_html)
    out = ['# The Apply 1 board’s text, for the editor', '',
           f'Written by `apply1_board_build.py` from the built page, {PAGE.relative_to(ROOT)}. Each line: the panel (its section id) and what the text is '
           '(a heading, a paragraph, a list item, a table cell, a caption or a picture’s alt). A card’s title, its paragraphs, each picture’s label and alt '
           'and each word list are fixed in `work/boards/apply-1/board-manifest.json`. A panel’s heading or opening line is fixed in the script. Panel 1’s '
           'titles and asking lines, the reply line and panels 3 to 6 are the main session’s words, in `board-data.json`. The list of short titles is the '
           'editor’s, read from its notes at each build.', '']
    seen = set()
    for sec, t, k, s in d.rows:
        if (sec, t, s) not in seen:
            seen.add((sec, t, s))
            out.append(f'- [{sec}] {t}: {s}')
    TEXT_DUMP.parent.mkdir(parents=True, exist_ok=True)
    TEXT_DUMP.write_text('\n'.join(out) + '\n', encoding='utf-8')
    return len(out)


def build(args):
    global PICS
    load()
    cr = CHECK_DIR / 'check-results.json'
    if cr.is_file():
        I['check'] = json.loads(cr.read_text())
    out = rep = None
    for _ in range(2):   # the first pass's text check goes into Tested on the second
        GAPS.clear(), SAID.clear()
        PICS = 0
        body = sec_decide() + sec_reader() + sec_nearest() + sec_notmade() + sec_bytes()
        out = page(G4.stackify(body + sec_tested()))
        rep = check(out)
        I['body_sha'] = body_sha(out)
        I['text_line'] = ('0 em or en dashes, 0 filler or corporate words in the board’s own lines, 0 straight apostrophes, every picture with an alt of 12 '
                          'characters or more and its size set, no heading skips, no duplicate ids, every in-page link resolving.')
    PAGE.write_text(out, encoding='utf-8')
    nd = dump_text(out)
    SCRATCH.mkdir(parents=True, exist_ok=True)
    (SCRATCH / 'build-report.json').write_text(json.dumps({'page_bytes': len(out.encode()), 'pictures': PICS, 'gaps': GAPS, 'check': rep}, indent=1, ensure_ascii=False))
    print('wrote', PAGE.relative_to(ROOT), f'{len(out.encode()):,} bytes;', f'{PICS} pictures placed;', f'{len(GAPS)} labeled gaps;', f'text dump {nd} lines at {TEXT_DUMP}')
    if args.gaps:
        for g in GAPS:
            print('  gap:', g)


# ================================================================ the pictures (--shoot)

def gate_ok():
    words = subprocess.run(['bash', str(GATE)], capture_output=True, text=True).stdout.strip()
    print('browsers.sh:', words)
    return 'OK to open one' in words


def shoot(args):
    load()
    side = args.shoot
    src = Path(args.page) if args.page else (BEFORE_PAGE if side == 'before' else None)
    if not src or not src.is_file():
        sys.exit('name the page to shoot with --page (the build of record for "after")')
    only = set(args.only.split(',')) if args.only else None
    shots = []
    for c in I['m']['cards']:
        for v in c.get('views', []):
            spec = v.get(side)
            if spec is None or v.get('ext') == 'png':
                continue
            if only and v['name'] not in only and c['id'] not in only:
                continue
            s = dict(spec)
            s.update(file=Path(pic_file(v, side)).stem, w=v['w'], h=v['h'], dsf=v.get('dsf', 2))
            shots.append(s)
    if not shots:
        sys.exit('no view asks for a picture on that side')
    if not gate_ok():
        sys.exit('the browser gate says wait; run again later')
    work = SCRATCH / 'shots' / side
    work.mkdir(parents=True, exist_ok=True)
    job = {'page': str(src), 'side': side, 'aid': side == 'after' and not args.no_aid, 'shots': shots, 'outdir': str(work), 'results': str(SCRATCH / f'shots-{side}.json')}
    jf = SCRATCH / f'job-{side}.json'
    jf.write_text(json.dumps(job, indent=1, ensure_ascii=False))
    tmp = SCRATCH / 'tmp'
    tmp.mkdir(exist_ok=True)
    r = subprocess.run(['node', str(SHOOTER), str(jf)], cwd=ROOT / 'work/build', env=dict(os.environ, TMPDIR=str(tmp)))
    res = json.loads(Path(job['results']).read_text()) if Path(job['results']).is_file() else None
    if r.returncode or not res:
        sys.exit('the pictures were not all taken; read the lines above')
    rec = json.loads(SHOTS.read_text(encoding='utf-8')) if SHOTS.is_file() else {'pictures': {}, 'builds': {}}
    (OUT / 'img').mkdir(parents=True, exist_ok=True)
    taken = missing = 0
    for stem, x in res['shots'].items():
        png = work / f'{stem}.png'
        key = f'img/{stem}.webp'
        if x.get('missing') or x.get('error') or not png.is_file():
            missing += 1
            rec['pictures'].pop(key, None)
            (OUT / key).unlink(missing_ok=True)
            print('  not taken:', stem, x.get('missing') or x.get('error') or 'no file')
            continue
        with Image.open(png) as im:
            im = im.convert('RGB')
            im.save(OUT / key, 'WEBP', quality=92, method=6)
            px = list(im.size)
        taken += 1
        rec['pictures'][key] = {'side': side, 'px': px, 'css': x.get('css'), 'dsf': x.get('dsf'), 'box': x.get('box'), 'measure': x.get('measure')}
    blob = src.read_bytes()
    prev = rec['builds'].get(side) or {}
    asked = sum(1 for c in I['m']['cards'] for v in c.get('views', []) if v.get(side) is not None and v.get('ext') != 'png')
    have = sum(1 for x in rec['pictures'].values() if x.get('side') == side)
    rec['builds'][side] = {'label': args.label or prev.get('label') or ('version 21’s build' if side == 'before' else str(src)), 'path': str(src), 'bytes': len(blob),
                           'sha256': hashlib.sha256(blob).hexdigest(), 'ran': res['ran'], 'taken': have, 'missing': asked - have}
    SHOTS.write_text(json.dumps(rec, indent=1, ensure_ascii=False, sort_keys=True) + '\n', encoding='utf-8')
    print(f'{side}: {taken} pictures written to {OUT.relative_to(ROOT)}/img, {missing} not taken; {SHOTS.relative_to(ROOT)} updated')


# ================================================================ the board's own browser check (the fresh-eyes board's)

CHECK_JS = FE.CHECK_JS.replace('The elevation board', 'The Apply 1 board').replace('elevation_board_build.py', 'apply1_board_build.py')


def browser_check(args):
    if not gate_ok():
        sys.exit('the browser gate says wait; run again later')
    CHECK_DIR.mkdir(parents=True, exist_ok=True)
    src = PAGE.read_text(encoding='utf-8')
    wrapped = src.replace('<head>\n', '<head>\n' + G4.HOST_HEAD + f'<base href="file://{OUT}/">\n', 1)
    wp = CHECK_DIR / 'wrapped.html'
    wp.write_text(wrapped, encoding='utf-8')
    js = CHECK_DIR / 'apply1_check.cjs'
    js.write_text(CHECK_JS)
    cf, raw = CHECK_DIR / 'apply1_check.json', CHECK_DIR / 'check-raw.json'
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
    return 1 if (summ['axe_total'] or summ['overflow_total'] or summ['broken'] or summ['unloaded'] or summ['upscaled']) else 0


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--check', action='store_true', help='build, then run the board’s browser check on the wrapped copy and build again with its result')
    ap.add_argument('--shoot', choices=['before', 'after'], help='take the manifest’s pictures of one side, then stop')
    ap.add_argument('--page', help='the guide’s page to shoot (for "after": the build of record)')
    ap.add_argument('--label', help='how the board names that build, such as “the strict build of 04:10 UTC”')
    ap.add_argument('--only', help='shoot only these views or cards, by name or id, comma separated')
    ap.add_argument('--no-aid', action='store_true', help='shoot the "after" page with the loading aid off')
    ap.add_argument('--gaps', action='store_true', help='print each labeled gap')
    a = ap.parse_args()
    if a.shoot:
        shoot(a)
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
