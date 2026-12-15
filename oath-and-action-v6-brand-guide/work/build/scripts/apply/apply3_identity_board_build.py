"""The Apply 3 identity board: each original beside its proposal at actual sizes, for Dustin's answers by name on the
locked identity's six refinements (C1 to C6) and the four new pixel fits of B35 (section 2.5 of
work/handoffs/apply-3/20261215_Apply-3-Brief.md; CLAUDE.md gate rule 4).

Its panels, in this order: what Dustin decides by name, each ask one sentence with what a yes lands, the twins the editor
found outside his named places, and the reply line; one card for each decision, with the original beside the proposal
(a 1x capture at its own pixels, a 2x capture at true size, the pixels enlarged, and the proposal built in a real place
beside today's), what was measured, what the candidate replaces and what follows on a yes; a card of drawings shown for
sight that asks nothing; Tested and Not tested.

Usage, from the project folder:
  python3 -I work/build/scripts/apply/apply3_identity_board_build.py            the page
  python3 -I work/build/scripts/apply/apply3_identity_board_build.py --check    the page, then the board's own checks in one browser
  python3 -I work/build/scripts/apply/apply3_identity_board_build.py --gaps     print each labeled gap

It is written in the form of apply2_board_build.py and takes that board's page frame, themes, text reader, picture
styles and browser check by import (and through it the fresh-eyes board's, Gate 4's and board 2's).

What it reads at each build:
  work/boards/apply-3/identity-manifest.json   every word the board holds and every picture it places (the identity
                                               designer's file; the main session sets "reply_line")
  work/boards/apply-3/identity-shots.json      each picture's device scale, written by apply3_identity_measure.py and
                                               apply3_identity_places.py
  work/boards/apply-3/img/                     the pictures, lossless WebP
A picture that is not there yet is drawn as a labeled gap and never stops the build.

It writes one file, work/boards/apply-3/20261215_Apply-3-Identity-Board.html. Its check files go to scratch
(OA_BOARD_SCRATCH, or the chat's scratch folder). --check opens one browser, only when the chat's browser gate prints
"OK to open one".

How a picture is shown: a capture at one device pixel to the CSS pixel stands at its own pixels with
image-rendering: pixelated, so each of its pixels is one or a whole number of the screen's; a capture at two stands at
half its pixels, true size, sharp on a dense screen; an enlargement stands at its own pixels. No picture is ever scaled
to its column: one wider than its column stands in a box that scrolls sideways, at every window width, and its caption
says so.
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

sys.dont_write_bytecode = True
from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parent))
import apply2_board_build as A2   # the Apply 2 board: its frame, its text reader, its picture styles, its check

FE, G4, B2 = A2.FE, A2.G4, A2.B2
e, inline, n = A2.e, A2.inline, A2.n
COLW = A2.COLW

ROOT = Path(__file__).resolve().parents[4]
OUT = ROOT / 'work/boards/apply-3'
PAGE = OUT / '20261215_Apply-3-Identity-Board.html'
MANIFEST = OUT / 'identity-manifest.json'
SHOTS = OUT / 'identity-shots.json'
_CHAT = Path('/tmp/claude-0/s/631483370166/scratchpad')
SCRATCH = Path(os.environ.get('OA_BOARD_SCRATCH') or (_CHAT / 'a3/IDN/board' if _CHAT.exists() else Path(tempfile.gettempdir()) / 'oa-apply3-identity-board'))
GATE = Path(os.environ.get('OA_BROWSER_GATE') or (_CHAT / 'browsers.sh' if (_CHAT / 'browsers.sh').exists() else ROOT / 'work/build/scripts/phase-4/browsers_gate.sh'))
CHECK_DIR = SCRATCH / 'check'
SEARCH = ('A private review board for the Oath & Action brand guide, Edition 06. It shows each proposed refinement of the locked identity '
          'beside the original at actual sizes, and asks Dustin Cathcart for his answer by name. Nothing in the guide, the kit or the '
          'assets has changed.')
GAPS = []
PICS = [0]
M = {}
S = {}


def gap(what):
    GAPS.append(what)
    return f'<div class="slot gap"><p class="slot-k">Not here yet</p><p>{e(what)}</p></div>'


def stop(t):
    return '' if (not t.strip() or t.rstrip().endswith(('.', '?', '”', ':'))) else '.'


def figure(fig):
    """One picture. fig: file, kind (Original, Proposed, Today, Built ...), label, and optionally alt."""
    f = fig['file']
    p = OUT / 'img' / f
    if not p.is_file():
        return gap(f'{fig["kind"]}: {fig["label"]}. This picture (img/{f}) has not been taken.')
    with Image.open(p) as im:
        pw, ph = im.size
    info = S.get(f) or {}
    scale = info.get('device_scale', 1)
    hard = 'Hard-Pixels' in f or 'Eight-Times' in f or '24-Times' in f
    if info.get('reduce'):
        w, h = round(pw / info['reduce']), round(ph / info['reduce'])
        bit = f'Reduced here to half its size. Press it to see it at its own pixels, {n(pw)} px wide.'
        cls = ''
    elif scale == 2 and not hard:
        w, h = round(pw / 2), round(ph / 2)
        bit = f'A capture at two device pixels to the CSS pixel, shown at true size, {n(w)} px wide. Press it to see its own pixels, {n(pw)} px wide.'
        cls = ''
    elif hard:
        w, h = pw, ph
        bit = f'Each captured pixel drawn as a square, {n(pw)} px wide.'
        cls = ' class="px"'
    else:
        w, h = pw, ph
        bit = f'A capture at one device pixel to the CSS pixel, at its own pixels, {n(pw)} px wide.'
        cls = ' class="px"'
    wide = ' scrolls' if w > COLW else ''     # wider than the column at any window; the page's script marks the rest
    PICS[0] += 1
    label = fig['label']
    alt = fig.get('alt') or (fig['kind'] + '. ' + label.rstrip('.') + '.')
    cap = (f'<span class="label">{e(fig["kind"])}</span><span class="vh">. </span>' + inline(label) + stop(label) + f' <span class="note">{e(bit)}</span>'
           ' <span class="note hint">Scroll the picture sideways to see all of it.</span>')
    # a picture is never scaled: one wider than its column stands in a box that scrolls sideways, at every window width
    return (f'<figure class="pic{wide}" style="--w:{w}px"><div class="sbox"><a class="imglink" href="img/{e(f)}" target="_blank" rel="noopener">'
            f'<img{cls} src="img/{e(f)}" width="{w}" height="{h}" loading="lazy" decoding="async" alt="{e(alt)}">'
            f'<span class="vh"> (opens the picture alone)</span></a></div><figcaption>{cap}</figcaption></figure>')


def view(v):
    """One view: a line that says what it shows, then its pictures side by side, or one over the other when wide."""
    figs = v.get('figs') or []
    head = f'<p class="vlabel">{inline(v["label"])}{stop(v["label"])}{" " + inline(v["look"]) if v.get("look") else ""}</p>'
    if not figs:
        return head + gap(f'{v["label"]}: no picture is named for this view.')
    widths = []
    for x in figs:
        p = OUT / 'img' / x['file']
        if p.is_file():
            with Image.open(p) as im:
                sc = (S.get(x['file']) or {}).get('device_scale', 1)
                hard = any(k in x['file'] for k in ('Hard-Pixels', 'Eight-Times', '24-Times'))
                widths.append(im.size[0] // (2 if ((sc == 2 and not hard) or (S.get(x['file']) or {}).get('reduce')) else 1))
    stacked = v.get('stack') or (widths and sum(widths) + 32 * (len(widths) - 1) > COLW)
    return head + f'<div class="cmp{" col" if stacked else ""}">' + ''.join(figure(x) for x in figs) + '</div>'


def bullets(items):
    return '<ul>' + ''.join(f'<li>{inline(x)}</li>' for x in items) + '</ul>'


def card(c):
    out = [f'<div class="dcard" id="c-{e(c["id"])}">', f'<p class="tag">{e(c.get("tag") or "For your answer")}</p>' if c.get('tag', True) else '',
           f'<h3 id="h-{e(c["id"])}">{inline(c["title"])}</h3>']
    for t in c.get('text', []):
        out.append(f'<p>{inline(t)}</p>')
    for v in c.get('views', []):
        out.append(view(v))
    for key, head in (('measured', 'What was measured'), ('replaces', 'What it replaces'), ('follows', 'What follows on a yes'), ('departs', 'Where this leaves the finding’s measure')):
        if c.get(key):
            out.append(f'<h4>{e(head)}</h4>' + bullets(c[key]))
    if c.get('codes'):
        out.append(f'<p class="note">Findings, rules and decisions behind this card: {e(", ".join(c["codes"]))}.</p>')
    return ''.join(out) + '</div>'


def sec_decide():
    asks = M.get('asks') or []
    out = ['<section aria-labelledby="h-decide" id="decide"><h2 id="h-decide">What you decide, by name</h2>',
           f'<p class="lede">{inline(M["decide_lede"])}</p>']
    for a in asks:
        out.append(f'<div class="dcard" id="ask-{e(a["id"])}"><p class="tag">For your answer</p><h3>{inline(a["title"])}</h3>'
                   f'<p>{inline(a["ask"])}</p>'
                   + ('<ol class="opts" type="a">' + ''.join(f'<li>{inline(o)}</li>' for o in a['options']) + '</ol>' if a.get('options') else '')
                   + (f'<p class="rec"><strong>{inline(a["pick_k"])}</strong> {inline(a["pick"])}</p>' if a.get('pick') else '')
                   + (f'<p class="rec"><strong>A yes lands.</strong> {inline(a["yes"])}</p>' if a.get('yes') else '')
                   + ''
                   + (f'<p class="note">{inline(a["note"])}</p>' if a.get('note') else '')
                   + f'<p class="note">Its card: <a href="#c-{e(a["card"])}">{inline(a["card_name"])}</a>.</p></div>')
    tw = M.get('twins') or {}
    if tw:
        out.append(f'<h3 id="h-twins">{inline(tw["title"])}</h3><p>{inline(tw["lede"])}</p>')
        for a in tw['asks']:
            out.append(f'<div class="dcard" id="ask-{e(a["id"])}"><p class="tag">For your answer</p><h4>{inline(a["title"])}</h4><p>{inline(a["ask"])}</p>')
            if a.get('rows'):
                out.append('<table class="narrow"><thead><tr><th scope="col">Where</th><th scope="col">Today</th><th scope="col">Proposed</th></tr></thead><tbody>'
                           + ''.join(f'<tr><th scope="row">{inline(r[0])}</th><td>{inline(r[1])}</td><td>{inline(r[2])}</td></tr>' for r in a['rows']) + '</tbody></table>')
            for v in a.get('views', []):
                out.append(view(v))
            out.append(f'<p class="rec"><strong>A yes lands.</strong> {inline(a["yes"])}</p></div>')
    line = M.get('reply_line')
    out.append('<div class="reply" id="reply"><p class="reply-k">The reply</p>')
    if line:
        out.append(f'<p class="reply-t">{inline(line)}</p>')
        if M.get('reply_note'):
            out.append(f'<p class="note">{inline(M["reply_note"])}</p>')
    else:
        out.append('<p class="reply-t">The reply line stands here.</p><p class="note">The main session writes it into the manifest’s “reply_line”, and the page takes it at the next build.</p>')
    out.append('</div></section>')
    return ''.join(out)


def sec_cards():
    out = ['<section aria-labelledby="h-cards" id="cards"><h2 id="h-cards">Each original beside its proposal</h2>', f'<p>{inline(M["cards_lede"])}</p>']
    out += [card(c) for c in M['cards']]
    return ''.join(out) + '</section>'


def sec_sight():
    s = M.get('sight')
    if not s:
        return ''
    out = [f'<section aria-labelledby="h-sight" id="sight"><h2 id="h-sight">{inline(s["title"])}</h2>', f'<p>{inline(s["lede"])}</p>']
    out += [card(dict(c, tag=None)) for c in s['cards']]
    return ''.join(out) + '</section>'


def body_sha(page_html):
    b = re.search(r'<main>(.*)</main>', page_html, re.S)
    t = re.sub(r'<section aria-labelledby="h-tested".*?</section>', '', b.group(1) if b else page_html, flags=re.S)
    return hashlib.sha256(t.encode()).hexdigest()


def sec_tested():
    f = CHECK_DIR / 'check-results.json'
    lines = []
    if f.exists():
        R = json.loads(f.read_text())
        lines.append(f'The board’s own check, run {R["ran"]} at {", ".join(str(w) for w in R["widths"])} px in the light and dark themes: axe found {n(R["axe_total"])} '
                     f'faults; the page scrolls sideways by {n(R["overflow_total"])} px in all; {n(R["links"])} links, {n(R["broken"])} broken; {n(R["imgs"])} pictures, '
                     f'{n(R["unloaded"])} not loaded and {n(R["upscaled"])} drawn larger than their size.'
                     + ('' if R.get('body_sha') == M.get('_body_sha') else ' The page has changed since that run; run the check again.'))
    else:
        lines.append('The board’s own check has not run on this build.')
    out = ['<section aria-labelledby="h-tested" id="tested"><h2 id="h-tested">Tested and Not tested</h2>', '<h3>Tested</h3>', bullets(M['tested'] + ([lines[0]] if f.exists() else [])),
           '<h3>Not tested</h3>', bullets(M['not_tested'] + ([] if f.exists() else lines))]
    return ''.join(out) + '</section>'


CSS_EXTRA = A2.CSS_EXTRA + r'''
.dcard h4 { margin: 28px 0 6px }
.dcard ul { max-width: 60rem; margin: 0 0 8px; padding-left: 1.2em }
.dcard li { margin: 0 0 6px }
.pic img.px { image-rendering: pixelated }
.pic .sbox { max-width: 100%; overflow-x: auto }
.pic .sbox .imglink { display: block; width: max-content; max-width: none }
.pic .sbox img { max-width: none }
.pic .hint { display: none }
.pic.scrolls .hint { display: inline }
.mast .wm { display: block; color: var(--ink); --amp: var(--red) }
#decide ol.opts { max-width: 60rem; margin: 8px 0 12px; padding-left: 1.6em }
#decide ol.opts li { margin: 0 0 8px }
#decide table.narrow { max-width: 60rem; margin: 12px 0 }
#decide table.narrow td, #decide table.narrow th { vertical-align: top }
'''


def page(body):
    css = B2.CSS + CSS_EXTRA
    for k, v in B2.tokens().items():
        css = css.replace('{' + k + '}', v)
    toc = [('decide', 'What you decide'), ('reply', 'The reply'), ('cards', 'Each original beside its proposal'), ('sight', 'Shown for sight'), ('tested', 'Tested and Not tested')]
    return ('<!doctype html>\n<html lang="en">\n<head>\n<meta charset="utf-8">\n<title>Oath &amp; Action Edition 06: Apply 3 identity board</title>\n'
            f'<meta name="claude:search" content="{e(SEARCH)}">\n<meta name="robots" content="noindex, nofollow">\n'
            '<meta name="viewport" content="width=device-width, initial-scale=1">\n'
            '<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>\n'
            '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700&family=Inter+Tight:wght@700;800&display=swap">\n'
            f'<style>{css}</style>\n</head>\n<body>\n<div class="wrap">'
            f'<header class="mast">{wordmark_24()}'
            '<span class="kick">Edition 06, Apply 3 identity board, December 15, 2026</span>'
            '<div class="themes" role="group" aria-label="The board’s theme"><button type="button" data-t="auto" aria-pressed="true">Match my device</button>'
            '<button type="button" data-t="light" aria-pressed="false">Light</button><button type="button" data-t="dark" aria-pressed="false">Dark</button></div></header><main>'
            '<p class="kick" style="margin-top:32px">For Dustin Cathcart, Founder and Editor. Private.</p>'
            f'<h1>{inline(M["title"])}</h1>'
            f'<p class="lede">{inline(M["intro"])}</p>'
            '<nav class="toc" aria-label="On this board"><ol>' + ''.join(f'<li><a href="#{a}">{e(t)}</a></li>' for a, t in toc) + '</ol></nav>'
            + body +
            '</main><footer class="foot"><p>Built by <code>work/build/scripts/apply/apply3_identity_board_build.py</code> from '
            '<code>work/boards/apply-3/identity-manifest.json</code>. Every drawing shown as proposed is a candidate in '
            '<code>work/boards/apply-3/candidate-masters/</code>. No file under <code>work/build/assets/</code> has changed.</p></footer></div>\n'
            f'<script>{B2.THEME_JS}</script>\n<script>{SCROLL_JS}</script>\n</body>\n</html>\n')


def wordmark_24():
    """Today's 24 px wordmark master, inline, for the board's own masthead (the creative director's S1)."""
    s = (ROOT / 'work/build/assets/identity/wordmark/20261028_Wordmark-24px-Master.svg').read_text()
    s = re.sub(r'<title>[\s\S]*?</title>', '', s)
    return s.replace('<svg', '<svg class="wm" role="img" aria-label="Oath &amp; Action" focusable="false" width="221" height="24"', 1)


SCROLL_JS = ("(function(){function m(){document.querySelectorAll('.pic').forEach(function(p){var b=p.querySelector('.sbox');"
             "if(b){p.classList.toggle('scrolls',b.scrollWidth>b.clientWidth+1)}})}m();addEventListener('resize',m);addEventListener('load',m)})();")


def words():
    out = []

    def walk(o):
        if isinstance(o, dict):
            for k, v in o.items():
                if k not in ('file', 'id', 'card', 'codes') and not k.startswith('_'):
                    walk(v)
        elif isinstance(o, list):
            for v in o:
                walk(v)
        elif isinstance(o, str):
            out.append(o)
    walk(M)
    return ' '.join(out)


def check(page_html):
    report = {}
    vis = re.sub(r'<(style|script)\b.*?</\1>', '', page_html, flags=re.S)
    report['dashes'] = len(re.findall('[—–]', vis))
    text = B2.page_text(page_html)
    report['filler'] = sorted({m.group(0).lower() for m in re.finditer(B2.BANNED, words(), re.I)})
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
    return report, [k for k in ('dashes', 'filler', 'straight', 'alts_short', 'unsized', 'pictures_missing', 'heading_skips', 'ids_dup', 'links_unresolved') if report[k]]


def build(args):
    GAPS.clear()
    PICS[0] = 0
    M.clear()
    M.update(json.loads(MANIFEST.read_text(encoding='utf-8')))
    S.clear()
    S.update(json.loads(SHOTS.read_text()) if SHOTS.exists() else {})
    body = sec_decide() + sec_cards() + sec_sight()
    M['_body_sha'] = hashlib.sha256(re.sub(r'\s+', ' ', body).encode()).hexdigest()
    html_ = page(body + sec_tested())
    PAGE.write_text(html_, encoding='utf-8')
    report, fails = check(html_)
    used = set(re.findall(r'src="img/([^"]+)"', html_))
    spare = sorted(p.name for p in (OUT / 'img').glob('*') if p.name not in used)
    print(f'{PAGE.relative_to(ROOT)}: {len(html_.encode()):,} bytes, {PICS[0]} pictures placed, {len(GAPS)} gaps, {len(spare)} pictures in img/ not placed')
    if args.gaps:
        for g in GAPS:
            print('  gap:', g)
    if fails:
        print('TEXT CHECK FAILS:', fails)
    return html_


CHECK_JS = FE.CHECK_JS.replace('The elevation board', 'The Apply 3 identity board').replace('elevation_board_build.py', 'apply3_identity_board_build.py')


def gate_ok():
    r = subprocess.run(['bash', str(GATE)], capture_output=True, text=True)
    print(r.stdout.strip())
    return r.stdout.strip().startswith('OK')


def browser_check(args):
    if not gate_ok():
        sys.exit('the browser gate says wait; run again later')
    CHECK_DIR.mkdir(parents=True, exist_ok=True)
    src = PAGE.read_text(encoding='utf-8')
    wrapped = src.replace('<head>\n', '<head>\n' + G4.HOST_HEAD + f'<base href="file://{OUT}/">\n', 1)
    wp = CHECK_DIR / 'wrapped.html'
    wp.write_text(wrapped, encoding='utf-8')
    js = CHECK_DIR / 'apply3_identity_check.cjs'
    js.write_text(CHECK_JS)
    cf, raw = CHECK_DIR / 'apply3_identity_check.json', CHECK_DIR / 'check-raw.json'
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
            'page_sha256': hashlib.sha256(src.encode()).hexdigest(), 'body_sha': M.get('_body_sha')}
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
    ap.add_argument('--check', action='store_true', help='build, then run the board’s browser check on a wrapped copy and build again with its result')
    ap.add_argument('--gaps', action='store_true', help='print each labeled gap')
    a = ap.parse_args()
    build(a)
    if a.check:
        code = 1
        try:
            code = browser_check(a)
        finally:
            build(a)
        sys.exit(code)


if __name__ == '__main__':
    main()
