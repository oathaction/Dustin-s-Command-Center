"""The Apply 3 board: every decision of the third apply pass, today beside built, for Dustin at the close of Apply 3b
(section 2.5 of work/handoffs/apply-3/20261215_Apply-3-Brief.md; the brief of December 29 in the same folder).

Its panels, in this order: what to know first, with the reply line, any ask, what Dustin approved from a description
and now sees, and the studio's own rulings; the identity landing, one card a decision; the first sitting's decisions;
December 29's answers; the slot for stage 3 (B26); the record (the bytes, the exports, every place the build left a
finding, a candidate or a nearest form, what moves on to chat 17); Tested and Not tested.

Usage, from the project folder:
  python3 -I work/build/scripts/apply/apply3_board_build.py                    the page
  python3 -I work/build/scripts/apply/apply3_board_build.py --check            the page, then the board's own checks in one browser
  python3 -I work/build/scripts/apply/apply3_board_build.py --gaps             the page, and each labeled gap printed
  python3 -I work/build/scripts/apply/apply3_board_build.py --cut [--only A,B] the pictures cut from exports (no browser), and each
                                                                               plate shaped again from its capture, where scratch still holds it
  python3 -I work/build/scripts/apply/apply3_board_build.py --shoot list       the browser runs the pictures need, numbered
  python3 -I work/build/scripts/apply/apply3_board_build.py --shoot 3          one of those runs: one browser, then it stops
  python3 -I work/build/scripts/apply/apply3_board_build.py --spare            the files in img/ dated 20261229 that no card places

It is written in the form of apply2_board_build.py and takes the frame, the themes, the text helpers, the picture
styles and the browser check of the boards before it by import (apply3_identity_board_build.py, and through it the
Apply 2 board's, the fresh-eyes board's, Gate 4's and board 2's).

Every word the board shows is in apply3_board_data.py, beside this file: the cards, the lists, the figures, the
captions' forms and each picture's recipe. This script holds no sentence of its own. The one text it reads from
elsewhere is the editor's table "Rows for Dustin by name" (work/handoffs/apply-3/20261229_Apply-3b-Editor-Notes.md),
whose Today and Proposed cells stand in DR-508's table word for word, and chart S106's measure line and source line
(work/build/chart-kit/specs/s106.json), which a sentence takes as {s106_measure} and {s106_source}. The creative
director's scores are read as figures from work/handoffs/apply-3/20261230_Apply-3b-CD-Scores.json; each item's name is
the data file's.

It writes one page, work/boards/apply-3/20261215_Apply-3-Board.html, and pictures into work/boards/apply-3/img/ under
names that start 20261229_, each a WebP with no loss. Its check files and the board's text for the copy editor go to
scratch (OA_BOARD_SCRATCH, or the chat's scratch folder).

How a picture is shown. Each stands at its own pixels: the width in the page is the width of the file, and nothing is
scaled by a style. A picture wider than its column stands in a box that scrolls sideways, and its caption says so. An
enlargement is made here with the nearest neighbor, so each source pixel is a hard square, and its caption says the
scale; a reduced picture is made here too and says its percent.

Where the pictures come from (each can be pointed elsewhere by its variable):
  today, the identity landing    the exports of 839c165a (S/start) and S/open/guide.html
  today, the first sitting       the exports of ed4f1708 (S/a3b/BB/ed4) and a strict build of a clean copy of it
  today, stage 3                 the exports of a5d18f07 (S/stage2) and S/close3/guide.html
  as first built, the L1 card    three email pictures of 42d25494 (S/a3b/BB/c42, by git show)
  stage 3's pairs                the design director's files in S/a3b/DD/pairs3 (OA_BOARD_PAIRS3): each pair two lossless
                                 crops of an export, stage 2's base and built; an enlargement is one sheet, stage 2 over
                                 built with an 8 px band between, which the recipe's "halves" cuts in two
  built                          OA_BOARD_BUILT_EXPORTS, or the tree's exports; OA_BOARD_GUIDE, or S/close5/guide.html
--shoot opens one browser a run, only when the chat's browser gate prints "OK to open one". A plate of the guide's
page is photographed by apply3b_plate_shot.cjs; an export page at a stated density by a small script this file writes
to scratch.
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
import apply3_identity_board_build as IDB   # the identity board: its picture styles (no picture scaled), its check
import apply3_board_data as D               # every word and every picture's recipe

A2 = IDB.A2
FE, G4, B2 = A2.FE, A2.G4, A2.B2
e, n, num, listed = A2.e, A2.n, A2.num, A2.listed
COLW = A2.COLW

ROOT = Path(__file__).resolve().parents[4]
OUT = ROOT / 'work/boards/apply-3'
IMG = OUT / 'img'
PAGE = OUT / '20261215_Apply-3-Board.html'
HO = ROOT / 'work/handoffs/apply-3'
EDITOR = HO / '20261229_Apply-3b-Editor-Notes.md'
SCORES = HO / '20261230_Apply-3b-CD-Scores.json'
_CHAT = Path('/tmp/claude-0/s/430769914178/scratchpad')
SCRATCH = Path(os.environ.get('OA_BOARD_SCRATCH') or (_CHAT / 'a3b/BB/board' if _CHAT.exists() else Path(tempfile.gettempdir()) / 'oa-apply3-board'))
GATE = Path(os.environ.get('OA_BROWSER_GATE') or (_CHAT / 'browsers.sh' if (_CHAT / 'browsers.sh').exists() else ROOT / 'work/build/scripts/phase-4/browsers_gate.sh'))
_EX = 'oath-and-action-v6-brand-guide/work/build/exports/phase-4'
SRC = {
    'start': {'exports': _CHAT / 'start' / _EX, 'guide': _CHAT / 'open/guide.html'},
    'ed4': {'exports': _CHAT / 'a3b/BB/ed4' / _EX, 'guide': _CHAT / 'a3b/BB/out-ed4/guide.html'},
    'c42': {'exports': _CHAT / 'a3b/BB/c42', 'guide': None},
    'stage2': {'exports': _CHAT / 'stage2' / _EX, 'guide': _CHAT / 'close3/guide.html'},
    'close4': {'exports': None, 'guide': _CHAT / 'close4/guide.html'},   # the page of stage 3's closing run, before the mends of December 30
    'pairs3': {'exports': Path(os.environ.get('OA_BOARD_PAIRS3') or _CHAT / 'a3b/DD/pairs3'), 'guide': None},
    'built': {'exports': Path(os.environ.get('OA_BOARD_BUILT_EXPORTS') or ROOT / 'work/build/exports/phase-4'),
              'guide': Path(os.environ.get('OA_BOARD_GUIDE') or _CHAT / 'close5/guide.html')},
}
CHECK_DIR = SCRATCH / 'check'
TEXT_DUMP = SCRATCH / '20261230_Apply-3-Board-Text.md'
SHOT_LOG = SCRATCH / 'pictures.json'     # where each picture came from and when; scratch, since the room allows no file beside the board
PLATE_SHOT = ROOT / 'work/build/scripts/apply/apply3b_plate_shot.cjs'

GAPS = []
PICS = [0]
I = {}
PX = ' class="px"'
HINT_FROM = 390   # a picture this wide or wider carries the line on scrolling sideways, shown only where its box scrolls
S106 = ROOT / 'work/build/chart-kit/specs/s106.json'


# ================================================================ small helpers

def inline(t):
    """One line of the data file as HTML: `code`, **bold**, curled quotes, and [words](#id) as a link inside the page."""
    h = A2.inline(t)
    return re.sub(r'\[([^\]]+)\]\(#([A-Za-z0-9_-]+)\)', r'<a href="#\2">\1</a>', h)


def plain(t):
    """The same line as text, for an alt."""
    return re.sub(r'\[([^\]]+)\]\(#[A-Za-z0-9_-]+\)', r'\1', t).replace('`', '').replace('**', '')


def stop(t):
    return '' if (not t.strip() or t.rstrip().endswith(('.', '?', '”', ':', '!'))) else '.'


def gap(what):
    GAPS.append(what)
    return f'<div class="slot gap"><p class="slot-k">{e(D.SAY["gap_k"])}</p><p>{inline(what)}</p></div>'


def slot(what, key='slot_k'):
    return f'<div class="slot"><p class="slot-k">{e(D.SAY[key])}</p>{"".join(f"<p>{inline(x)}</p>" for x in ([what] if isinstance(what, str) else what))}</div>'


def fill(text, extra=None):
    """{name} in a sentence becomes the figure of that name from the data file's one dict, with thousands separators."""
    vals = dict(D.FIGURES)
    vals.update(I.get('read') or {})
    vals.update(extra or {})

    def one(m):
        k = m.group(1)
        if k not in vals:
            return m.group(0)
        v = vals[k]
        return n(v) if isinstance(v, int) else str(v)
    return re.sub(r'\{([a-z0-9_]+)\}', one, text)


# ================================================================ the pictures' names and recipes

def sides_of(spec):
    """The sides a recipe makes, in order: {side: source}."""
    if spec.get('sides'):
        return dict(spec['sides'])
    out = {}
    if spec.get('today'):
        out['Today'] = spec['today']
    if spec.get('built', True):
        out['Built'] = 'built'
    return out


def pic_file(stem, side):
    return f'{D.DATE}_{stem}-{side}.webp'


def size_of(f):
    p = IMG / f
    if not p.is_file():
        return None
    try:
        with Image.open(p) as im:
            return im.size
    except OSError:
        return None


def save_webp(im, f):
    im = im.convert('RGBA') if im.mode in ('P', 'LA') else im if im.mode in ('RGB', 'RGBA') else im.convert('RGB')
    if im.mode == 'RGBA' and im.getextrema()[3] == (255, 255):
        im = im.convert('RGB')
    IMG.mkdir(parents=True, exist_ok=True)
    im.save(IMG / f, 'WEBP', lossless=True, quality=90, method=6)
    return list(im.size), (IMG / f).stat().st_size


def shape(im, spec):
    """A recipe's box and scale on a picture: the box in the picture's own pixels; a scale over 1 by the nearest
    neighbor, so pixels stay hard; a scale under 1 by Lanczos."""
    if spec.get('_half'):   # one half of a sheet that holds two pictures, one over the other with an 8 px band between
        h = (im.height - 8) // 2
        im = im.crop((0, 0, im.width, h)) if spec['_half'] == 'top' else im.crop((0, h + 8, im.width, 2 * h + 8))
    box = spec.get('box')
    if box:
        x, y, w, h = box
        im = im.crop((x, y, min(im.width, x + w), min(im.height, y + h)))
    s = spec.get('scale', 1)
    if s != 1:
        size = (max(1, round(im.width * s)), max(1, round(im.height * s)))
        im = im.convert('RGB').resize(size, Image.NEAREST if s > 1 else Image.LANCZOS)
    return im


def log_pic(f, how):
    SCRATCH.mkdir(parents=True, exist_ok=True)
    rec = json.loads(SHOT_LOG.read_text()) if SHOT_LOG.is_file() else {}
    now = subprocess.run(['date', '-u', '+%Y-%m-%dT%H:%M:%SZ'], capture_output=True, text=True).stdout.strip()
    rec[f] = dict(how, made=now)
    SHOT_LOG.write_text(json.dumps(rec, indent=1, ensure_ascii=False, sort_keys=True) + '\n', encoding='utf-8')


def wanted(stem, only):
    return not only or any(o in stem for o in only)


# ================================================================ --cut: pictures from the exports, no browser

def cut(args):
    only = [x for x in (args.only or '').split(',') if x]
    made = missing = 0
    for stem, spec in D.PICS.items():
        if 'cut' not in spec or not wanted(stem, only):
            continue
        for side, src in sides_of(spec).items():
            name = spec['cut'][side] if isinstance(spec['cut'], dict) else spec['cut']
            p = SRC[src]['exports'] / name
            if not p.is_file():
                missing += 1
                print('  no export to cut:', p)
                continue
            if spec.get('pdf_page'):
                pre = SCRATCH / 'pdf' / f'{stem}-{side}'
                pre.parent.mkdir(parents=True, exist_ok=True)
                subprocess.run(['pdftoppm', '-png', '-r', str(spec.get('dpi', 96)), '-f', str(spec['pdf_page']), '-l', str(spec['pdf_page']), '-singlefile', str(p), str(pre)], check=True)
                im = Image.open(str(pre) + '.png')
            else:
                im = Image.open(p)
            im.load()
            one = dict(spec, _half=('top' if side == list(sides_of(spec))[0] else 'bottom')) if spec.get('halves') else spec
            px, size = save_webp(shape(im, one), pic_file(stem, side))
            log_pic(pic_file(stem, side), {'from': f'{src}: {name}', 'box': spec.get('box'), 'scale': spec.get('scale', 1), 'px': px, 'bytes': size, 'sha256_of_source': hashlib.sha256(p.read_bytes()).hexdigest()})
            made += 1
    # a picture shaped from another picture of this board (a box of it, enlarged)
    for stem, spec in D.PICS.items():
        if 'from' not in spec or not wanted(stem, only):
            continue
        for side in sides_of(spec):
            p = IMG / pic_file(spec['from'], side)
            if not p.is_file():
                missing += 1
                print('  no picture to shape:', p.name)
                continue
            with Image.open(p) as im:
                im.load()
                px, size = save_webp(shape(im, spec), pic_file(stem, side))
            log_pic(pic_file(stem, side), {'from': p.name, 'box': spec.get('box'), 'scale': spec.get('scale', 1), 'px': px, 'bytes': size})
            made += 1
    # a plate whose capture is still in scratch is shaped again from it, so a new box needs no browser
    again = 0
    for stem, spec in D.PICS.items():
        if 'plate' not in spec or not wanted(stem, only):
            continue
        for side, src in sides_of(spec).items():
            w, dsf = spec.get('w', 1440), spec.get('dsf', 1)
            raw = SCRATCH / 'shoot' / f'{src}-{w}-{dsf}' / f'{spec["plate"]}-{w}-{dsf}x.png'
            if not raw.is_file():
                continue
            with Image.open(raw) as im:
                im.load()
                px, size = save_webp(shape(im, spec), pic_file(stem, side))
            log_pic(pic_file(stem, side), {'from': f'{src}: the guide’s page, plate {spec["plate"]} at {w} px, {dsf}x, shaped again from the capture in scratch', 'box': spec.get('box'), 'scale': spec.get('scale', 1), 'px': px, 'bytes': size})
            again += 1
    print(f'cut: {made} pictures written to {IMG.relative_to(ROOT)}, {missing} not made; {again} plates shaped again from their captures')


# ================================================================ --shoot: pictures that need a browser, one browser a run

PAGE_JS = r'''
// One browser, one page at a time: an export page at a stated width and density, clipped to a box in CSS pixels.
const fs = require('fs');
const { chromium } = require(require.resolve('playwright', { paths: [process.cwd()] }));
(async () => {
  const cfg = JSON.parse(fs.readFileSync(process.argv[2], 'utf8'));
  const b = await chromium.launch(); const res = [];
  for (const j of cfg.jobs) {
    const ctx = await b.newContext({ viewport: { width: j.w, height: j.h || 900 }, deviceScaleFactor: j.dsf || 1, colorScheme: j.scheme || 'light', reducedMotion: 'reduce' });
    const p = await ctx.newPage(); const r = { url: j.url, w: j.w, dsf: j.dsf, out: j.out };
    try {
      await p.goto('file://' + j.url, { waitUntil: 'load', timeout: 180000 });
      await p.evaluate(() => document.fonts && document.fonts.ready);
      await p.waitForTimeout(j.wait || 700);
      if (j.sel) { const el = await p.$(j.sel); if (!el) r.miss = j.sel; else { await el.scrollIntoViewIfNeeded(); await p.waitForTimeout(300); const bb = await el.boundingBox(); const pad = j.pad || 0;
        await p.screenshot({ path: j.out, clip: { x: Math.max(0, bb.x - pad), y: Math.max(0, bb.y - pad), width: Math.min(j.w, bb.width + 2 * pad), height: bb.height + 2 * pad } }); } }
      else await p.screenshot({ path: j.out, fullPage: true, clip: { x: j.clip[0], y: j.clip[1], width: j.clip[2], height: j.clip[3] } });
    } catch (err) { r.err = String(err).slice(0, 300); }
    await ctx.close(); res.push(r);
  }
  await b.close(); fs.writeFileSync(cfg.out, JSON.stringify({ ran: new Date().toISOString(), res }));
})();
'''


def gate_ok():
    words = subprocess.run(['bash', str(GATE)], capture_output=True, text=True).stdout.strip()
    print('browsers.sh:', words)
    return 'OK to open one' in words


def shoot_runs():
    """The browser runs the pictures need. A plate run is one page of the guide at one width and one density, with
    every plate it holds; the page run is every export page, one after the other, in one browser."""
    runs = {}
    for stem, spec in D.PICS.items():
        if 'plate' in spec:
            for side, src in sides_of(spec).items():
                runs.setdefault(('plates', src, spec.get('w', 1440), spec.get('dsf', 1)), []).append((stem, side))
        elif 'page' in spec or 'svg' in spec:
            for side, src in sides_of(spec).items():
                runs.setdefault(('pages',), []).append((stem, side))
    return sorted(runs.items(), key=lambda kv: tuple(str(x) for x in kv[0]))


def shoot(args):
    runs = shoot_runs()
    if args.shoot == 'list':
        for i, (k, v) in enumerate(runs, 1):
            print(i, k, len(v), 'pictures:', ' '.join(sorted({D.PICS[s].get('plate') or s for s, _ in v}))[:400])
        return
    key, items = runs[int(args.shoot) - 1]
    only = [x for x in (args.only or '').split(',') if x]
    items = [(s, side) for s, side in items if wanted(s, only)]
    tmp = SCRATCH / 'shoot'
    tmp.mkdir(parents=True, exist_ok=True)
    nt = tmp / 'tmp'
    nt.mkdir(exist_ok=True)
    if not items:
        sys.exit('nothing to shoot in this run')
    if not gate_ok():
        sys.exit('the browser gate says wait; run again later')
    made = missing = 0
    if key[0] == 'plates':
        _, src, w, dsf = key
        page = SRC[src]['guide']
        if not page or not Path(page).is_file():
            sys.exit(f'no page to shoot: {page}')
        ids = sorted({D.PICS[s]['plate'] for s, _ in items})
        out = tmp / f'{src}-{w}-{dsf}'
        out.mkdir(exist_ok=True)
        for i in ids:
            f = out / f'{i}-{w}-{dsf}x.png'
            if f.exists():
                f.unlink()
        r = subprocess.run(['node', str(PLATE_SHOT), str(page), str(w), str(dsf), str(out)] + ids, cwd=ROOT / 'work/build', env=dict(os.environ, TMPDIR=str(nt)))
        if r.returncode:
            print('  the plate run ended with', r.returncode)
        blob = Path(page).read_bytes()
        for stem, side in items:
            spec = D.PICS[stem]
            f = out / f'{spec["plate"]}-{w}-{dsf}x.png'
            if not f.is_file():
                missing += 1
                print('  not taken:', pic_file(stem, side))
                continue
            with Image.open(f) as im:
                im.load()
                px, size = save_webp(shape(im, spec), pic_file(stem, side))
            log_pic(pic_file(stem, side), {'from': f'{src}: the guide’s page, plate {spec["plate"]} at {w} px, {dsf}x', 'box': spec.get('box'), 'scale': spec.get('scale', 1), 'px': px, 'bytes': size,
                                           'page_bytes': len(blob), 'page_sha256': hashlib.sha256(blob).hexdigest()})
            made += 1
    else:
        jobs = []
        for stem, side in items:
            spec = D.PICS[stem]
            src = sides_of(spec)[side]
            if 'svg' in spec:   # a master file drawn alone: its left edge on a whole pixel, on Newsprint
                f = ROOT / spec['svg'][side]
                url = tmp / f'{stem}-{side}.html'
                url.write_text(f'<!doctype html><meta charset="utf-8"><title>{e(stem)}</title><body style="margin:0;background:{spec.get("ground", "#DCD9D2")}">'
                               f'<img src="file://{f}" alt="" style="position:absolute;left:{spec.get("left", 16)}px;top:{spec.get("top", 16)}px;height:{spec["height"]}px"></body>', encoding='utf-8')
                if not f.is_file():
                    url = f
            elif spec['page'] == 'guide':
                url = Path(SRC[src]['guide'])
            else:
                url = SRC[src]['exports'] / spec['page']
            if not url.is_file():
                missing += 1
                print('  no page to shoot:', url)
                continue
            png = tmp / (pic_file(stem, side)[:-5] + '.png')
            if png.exists():
                png.unlink()
            j = {'url': str(url), 'w': spec.get('w', 1440), 'dsf': spec.get('dsf', 1), 'scheme': spec.get('scheme', 'light'), 'out': str(png), 'wait': spec.get('wait', 700)}
            if spec.get('sel'):
                j['sel'], j['pad'] = spec['sel'], spec.get('pad', 0)
            else:
                j['clip'] = spec['clip']
            jobs.append((stem, side, src, j))
        js, cf, raw = tmp / 'apply3_board_pages.cjs', tmp / 'jobs.json', tmp / 'result.json'
        js.write_text(PAGE_JS)
        cf.write_text(json.dumps({'jobs': [j for *_, j in jobs], 'out': str(raw)}))
        if raw.exists():
            raw.unlink()
        r = subprocess.run(['node', str(js), str(cf)], cwd=ROOT / 'work/build', env=dict(os.environ, TMPDIR=str(nt)))
        if r.returncode or not raw.exists():
            sys.exit('the pictures were not taken: the browser did not finish')
        for x in json.loads(raw.read_text())['res']:
            for k in ('err', 'miss'):
                if x.get(k):
                    print(f'  {k} at {x["w"]} px, {x["dsf"]}x on {Path(x["url"]).name}: {x[k]}')
        for stem, side, src, j in jobs:
            spec = D.PICS[stem]
            if not Path(j['out']).is_file():
                missing += 1
                print('  not taken:', pic_file(stem, side))
                continue
            with Image.open(j['out']) as im:
                im.load()
                px, size = save_webp(shape(im, dict(spec, box=spec.get('crop'))), pic_file(stem, side))
            log_pic(pic_file(stem, side), {'from': f'{src}: {spec.get("page") or spec["svg"][side]} at {j["w"]} px, {j["dsf"]}x', 'clip': spec.get('clip') or spec.get('sel'), 'scale': spec.get('scale', 1), 'px': px, 'bytes': size})
            made += 1
    print(f'run {args.shoot} {key}: {made} pictures written to {IMG.relative_to(ROOT)}, {missing} not taken')


# ================================================================ a figure, a view, a card

def how_shown(spec, w):
    """The caption's sentence on how a picture stands, from the data file's forms."""
    s = spec.get('shown_scale', spec.get('scale', 1))   # shown_scale: the scale of a picture that came already enlarged
    dsf = spec.get('dsf', 1)
    S = D.SAY
    if spec.get('file_cap'):
        bit = fill(S[spec['file_cap']], {'w': w})
    elif s > 1:
        bit = fill(S['cap_hard'], {'s': f'{s:g}', 'w': w})
    elif s < 1:
        bit = fill(S['cap_reduced'], {'pct': f'{100 * s:g}', 'w': w})
    else:
        bit = fill(S['cap_own'], {'w': w})
    if dsf != 1 and ('plate' in spec or 'page' in spec or 'svg' in spec or spec.get('say_dsf')):
        bit += ' ' + fill(S['cap_dsf'], {'dsf': f'{dsf:g}'})
    if spec.get('note'):
        bit += ' ' + S[spec['note']]
    return bit


def figure(f, kind, label, spec, alt=None):
    """One picture at its own pixels. Wider than its column, it stands in a box that scrolls sideways."""
    wh = size_of(f)
    if not wh:
        return gap(fill(D.SAY['gap_pic'], {'kind': kind, 'label': plain(label).rstrip('.'), 'file': f}))
    w, h = wh
    PICS[0] += 1
    hard = spec.get('scale', 1) >= 1 and not spec.get('smooth')
    cap = f'<span class="label">{e(kind)}</span><span class="vh">. </span><span class="note">{e(how_shown(spec, w))}</span>'
    if w >= HINT_FROM:   # a narrower picture never needs the line (the copy editor's flag 25)
        cap += f' <span class="note hint">{e(D.SAY["scroll_hint"])}</span>'
    alt = alt or (kind + '. ' + plain(label).rstrip('.') + '.')
    return (f'<figure class="pic{" scrolls" if w > COLW else ""}" style="--w:{w}px"><div class="sbox"><a class="imglink" href="img/{e(f)}" target="_blank" rel="noopener">'
            f'<img{PX if hard else ""} src="img/{e(f)}" width="{w}" height="{h}" loading="lazy" decoding="async" alt="{e(alt)}">'
            f'<span class="vh">{e(D.SAY["opens_alone"])}</span></a></div><figcaption>{cap}</figcaption></figure>')


def view(v):
    """One view: a line that says what it shows, then its pictures, side by side where the column holds them."""
    label = v['label']
    head = f'<p class="vlabel">{inline(label)}{stop(label)}{" " + inline(v["look"]) if v.get("look") else ""}</p>'
    figs = []
    if v.get('pair'):
        spec = D.PICS.get(v['pair'])
        if not spec:
            return head + gap(fill(D.SAY['gap_recipe'], {'label': v['pair']}))
        for side in sides_of(spec):
            figs.append((pic_file(v['pair'], side), D.SIDES.get(side, side), spec))
    for x in v.get('figs') or []:
        if x.get('file'):
            figs.append((x['file'], x['kind'], {'file_cap': x.get('cap', 'cap_file'), 'smooth': x.get('smooth', False), 'scale': x.get('scale', 1)}))
        else:
            spec = D.PICS[x['stem']]
            figs.append((pic_file(x['stem'], x['side']), x.get('kind') or D.SIDES.get(x['side'], x['side']), spec))
    if not figs:
        return head + gap(fill(D.SAY['gap_view'], {'label': plain(label)}))
    widths = [wh[0] for wh in (size_of(f) for f, *_ in figs) if wh]
    stacked = v.get('stack') or (widths and sum(widths) + 32 * (len(widths) - 1) > COLW)
    return head + f'<div class="cmp{" col" if stacked else ""}">' + ''.join(figure(f, kind, label, spec) for f, kind, spec in figs) + '</div>'


def words_table(t, cls='words'):
    cap = f'<p class="vlabel">{inline(t["caption"])}{stop(t["caption"])}</p>' if t.get('caption') else ''
    return (cap + f'<table class="{cls}"><thead><tr>' + ''.join(f'<th scope="col">{inline(x)}</th>' for x in t['head']) + '</tr></thead><tbody>'
            + ''.join(f'<tr><th scope="row">{inline(r[0])}</th>' + ''.join(f'<td>{inline(x)}</td>' for x in r[1:]) + '</tr>' for r in t['rows']) + '</tbody></table>')


def editor_rows():
    """The editor's rows N1 to N16: {N: (today, proposed)}, word for word from its notes."""
    if not EDITOR.is_file():
        return {}
    m = re.search(r'^## Rows for Dustin by name\n(.*?)(?=^## )', EDITOR.read_text(encoding='utf-8'), flags=re.S | re.M)
    out = {}
    for line in (m.group(1) if m else '').splitlines():
        c = [x.strip() for x in line.strip().strip('|').split('|')]
        if len(c) >= 4 and re.fullmatch(r'N\d+', c[0]):
            out[c[0]] = (c[2], c[3])
    return out


def clean_cell(t):
    """A cell of the editor's table as the board prints it: its code tags as code, its line breaks kept."""
    t = re.sub(r'</?code>', '`', t)
    return t.replace('...', '…')


def dr508_table(t):
    rows = editor_rows()
    out = []
    for key, where in t['where']:
        if key not in rows:
            return gap(fill(D.SAY['gap_editor'], {'label': key}))
        today, new = rows[key]
        out.append([where, clean_cell(today), clean_cell(new)])
    return words_table({'caption': t.get('caption'), 'head': t['head'], 'rows': out})


def bullets(items, cls=''):
    return (f'<ul class="{cls}">' if cls else '<ul>') + ''.join(f'<li>{inline(fill(x))}</li>' for x in items) + '</ul>'


def card(c, h=3):
    out = [f'<div class="dcard" id="c-{e(c["id"])}">']
    if c.get('tag'):
        out.append(f'<p class="tag">{e(c["tag"])}</p>')
    out.append(f'<h{h} id="h-{e(c["id"])}">{inline(c["title"])}</h{h}>')
    for t in c.get('text', []):
        out.append(f'<p>{inline(fill(t))}</p>')
    if c.get('list'):
        out.append(bullets(c['list']))
    if c.get('words'):
        out.append(words_table(c['words']))
    if c.get('dr508'):
        out.append(dr508_table(c['dr508']))
    for v in c.get('views', []):
        out.append(view(v))
    for t in c.get('after', []):
        out.append(f'<p>{inline(fill(t))}</p>')
    for key in ('yes', 'no', 'pick'):
        if c.get(key):
            out.append(f'<p class="rec"><strong>{e(D.SAY[key + "_k"])}</strong> {inline(fill(c[key]))}</p>')
    if c.get('slot'):
        out.append(slot(c['slot']))
    return ''.join(out) + '</div>'


def rows_html(rows, h):
    return ''.join(f'<div class="drow"><h{h}>{inline(r["title"])}</h{h}><p>{inline(fill(r["body"]))}</p></div>' for r in rows)


# ================================================================ the panels

def sec_first():
    P = D.PANEL1
    out = [f'<section aria-labelledby="h-first" id="first"><h2 id="h-first">{inline(P["title"])}</h2>', f'<p class="lede">{inline(fill(P["lede"]))}</p>']
    asks = P.get('asks') or []
    if asks:
        out.append(f'<p>{inline(P["asks_lede"])}</p>')
        out.append(f'<nav class="toc cardtoc" aria-label="{e(D.SAY["asks_toc"])}"><ol>' + ''.join(f'<li><a href="#c-{e(a["id"])}">{inline(a.get("short") or a["title"])}</a></li>' for a in asks) + '</ol></nav>')
        out.extend(card(a) for a in asks)
    else:
        out.append(f'<p>{inline(P["no_ask"])}</p>')
    out.append(f'<div class="reply" id="reply"><p class="reply-k">{e(D.SAY["reply_k"])}</p>')
    if P.get('reply_line'):
        out.append(f'<p class="reply-t">{inline(P["reply_line"])}</p>' + (f'<p class="note">{inline(P["reply_note"])}</p>' if P.get('reply_note') else ''))
    else:
        out.append(f'<p class="reply-t">{e(D.SAY["reply_wait"])}</p><p class="note">{e(D.SAY["reply_wait_note"])}</p>')
    out.append('</div>')
    for key in ('seen', 'rulings'):
        G = P[key]
        out.append(f'<h3 id="h-{key}">{inline(G["title"])}</h3><p>{inline(G["lede"])}</p><ul class="first">')
        for it in G['items']:
            out.append(f'<li><strong>{inline(it["title"])}</strong> {inline(it["body"])} <a href="#c-{e(it["card"])}">{inline(it["link"])}</a>' + (f' <span class="out">{inline(G["out"])}</span>' if G.get('out') else '') + '</li>')
        out.append('</ul>')
    return ''.join(out) + '</section>'


def sec_cards(S):
    cs = S['cards']
    out = [f'<section aria-labelledby="h-{e(S["id"])}" id="{e(S["id"])}"><h2 id="h-{e(S["id"])}">{inline(S["title"])}</h2>']
    for t in S.get('lede', []):
        out.append(f'<p class="lede">{inline(fill(t))}</p>' if t is S['lede'][0] else f'<p>{inline(fill(t))}</p>')
    if len(cs) > 1:
        out.append(f'<nav class="toc cardtoc" aria-label="{e(S["toc_label"])}"><ol>' + ''.join(f'<li><a href="#c-{e(c["id"])}">{inline(c.get("short") or c["title"])}</a></li>' for c in cs) + '</ol></nav>')
    if S.get('slot'):
        out.append(slot(S['slot'], 'slot_stage3'))
    return ''.join(out) + ''.join(card(c) for c in cs) + '</section>'


def sec_record():
    R = D.RECORD
    out = [f'<section aria-labelledby="h-record" id="record"><h2 id="h-record">{inline(R["title"])}</h2>', f'<p class="lede">{inline(fill(R["lede"]))}</p>']
    for g in R['groups']:
        out.append(f'<h3 id="{e(g["id"])}">{inline(g["title"])}</h3>')
        if g.get('lede'):
            out.append(f'<p>{inline(fill(g["lede"]))}</p>')
        if g.get('slot') and not D.FIGURES.get('final'):   # the main session's slot, drawn until the final figures are in
            out.append(slot(g['slot'], 'slot_main'))
        if g.get('rows'):
            out.append(rows_html(g['rows'], 4))
        if g.get('table'):
            out.append(words_table(g['table'], 'left'))
        if g.get('scores'):
            out.append(scores_table(g['scores']))
        for v in g.get('views', []):
            out.append(view(v))
        if g.get('after_rows'):
            out.append(rows_html(g['after_rows'], 4))
    return ''.join(out) + '</section>'


def scores_table(s):
    """The creative director's scores, read from its scores file at each build; the items' names are the data file's."""
    if not SCORES.is_file():
        return gap(fill(D.SAY['gap_scores'], {'label': SCORES.name}))
    items = json.loads(SCORES.read_text(encoding='utf-8')).get('items') or {}
    crit = s['criteria']
    out = [f'<p class="vlabel">{inline(s["caption"])}{stop(s["caption"])}</p><table class="scores"><thead><tr><th scope="col">{inline(s["item_head"])}</th>'
           + ''.join(f'<th scope="col" class="num">{inline(label)}</th>' for _, label in crit) + '</tr></thead><tbody>']
    for key, name in s['items']:
        if key not in items:
            return gap(fill(D.SAY['gap_scores'], {'label': key}))
        sc = items[key]['scores']
        out.append(f'<tr><th scope="row">{inline(name)}</th>' + ''.join(f'<td class="num">{int(sc[k])}</td>' for k, _ in crit) + '</tr>')
    return ''.join(out) + '</tbody></table>'


def body_sha(page_html):
    return hashlib.sha256(re.sub(r'<section aria-labelledby="h-tested" id="tested">.*?</section>', '', page_html, flags=re.S).encode()).hexdigest()


def sec_tested():
    T = D.TESTED
    C = I.get('check')
    if C and C.get('body_sha') != I.get('body_sha'):
        C = None   # the check read an earlier build
    out = [f'<section aria-labelledby="h-tested" id="tested"><h2 id="h-tested">{inline(T["title"])}</h2>', f'<p>{inline(T["lede"])}</p>']
    for key in ('tested', 'not_tested'):
        out.append(f'<h3 id="list-{key.replace("_", "-")}">{inline(T[key + "_title"])}</h3>')
        if T.get(key + '_slot') and not D.FIGURES.get('final'):
            out.append(slot(T[key + '_slot'], 'slot_main'))
        out.append(rows_html(T[key], 4))
    S = D.SAY
    own = [fill(S['own_text'], {'line': I.get('text_line', '')}), fill(S['own_pics'], {'pics': PICS[0]})]
    if C:
        own.append(fill(S['own_check'], {'ran': C['ran'], 'axe': C['axe_total'], 'widths': listed([str(w) for w in C['widths']]), 'overflow': C['overflow_total'],
                                         'links': C['links'], 'broken': C['broken'], 'imgs': C['imgs'], 'unloaded': C['unloaded'], 'scaled': C['scaled']}))
    nt = list(S['own_not'])
    if not C:
        nt.insert(0, S['own_no_check'])
    if GAPS:
        nt.append(fill(S['own_gaps'], {'gaps': len(GAPS)}))
    out.append(f'<h3>{e(S["own_tested_h"])}</h3>' + bullets(own, 'plain') + f'<h3>{e(S["own_not_h"])}</h3>' + bullets(nt, 'plain'))
    return ''.join(out) + '</section>'


# ================================================================ the page

CSS_EXTRA = IDB.CSS_EXTRA + r'''
ul.first { max-width: 60rem; padding-left: 1.2em; margin: 8px 0 16px }
ul.first li { margin: 0 0 12px }
ul.first .out { display: inline-block; font-weight: 600 }
table.words, table.left { max-width: 76rem }
table.words td, table.words th, table.left td, table.left th { overflow-wrap: anywhere }
@media (min-width: 761px) {
  table.words { table-layout: fixed } table.words th[scope="row"] { width: 22% }
  table.left { table-layout: fixed } table.left th[scope="row"] { width: 26% }
}
table.words th[scope="row"], table.left th[scope="row"] { font-weight: 600 }
.drow p { max-width: 60rem }
.slot p { max-width: 60rem }
.dcard > ul { max-width: 60rem }
'''


def page(body):
    css = B2.CSS + CSS_EXTRA
    for k, v in B2.tokens().items():
        css = css.replace('{' + k + '}', v)
    H = D.HEAD
    toc = [(a, t) for a, t in D.TOC]
    return ('<!doctype html>\n<html lang="en">\n<head>\n<meta charset="utf-8">\n' + f'<title>{e(H["doc_title"])}</title>\n'
            f'<meta name="claude:search" content="{e(H["search"])}">\n<meta name="robots" content="noindex, nofollow">\n'
            '<meta name="viewport" content="width=device-width, initial-scale=1">\n'
            '<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>\n'
            '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700&family=Inter+Tight:wght@700;800&display=swap">\n'
            f'<style>{css}</style>\n</head>\n<body>\n<div class="wrap">'
            f'<header class="mast">{IDB.wordmark_24()}'
            f'<span class="kick">{e(H["mast"])}</span>'
            f'<div class="themes" role="group" aria-label="{e(H["theme_group"])}"><button type="button" data-t="auto" aria-pressed="true">{e(H["theme_auto"])}</button>'
            f'<button type="button" data-t="light" aria-pressed="false">{e(H["theme_light"])}</button><button type="button" data-t="dark" aria-pressed="false">{e(H["theme_dark"])}</button></div></header><main>'
            f'<p class="kick" style="margin-top:32px">{e(H["for"])}</p>'
            f'<h1>{inline(H["h1"])}</h1>'
            f'<p class="lede">{inline(fill(H["lede"]))}</p>'
            f'<nav class="toc" aria-label="{e(H["toc_label"])}"><ol>' + ''.join(f'<li><a href="#{a}">{e(t)}</a></li>' for a, t in toc) + '</ol></nav>'
            + body +
            f'</main><footer class="foot"><p>{inline(H["foot"])}</p></footer></div>\n'
            f'<script>{B2.THEME_JS}</script>\n<script>{IDB.SCROLL_JS}</script>\n</body>\n</html>\n')


def data_words():
    """Every string of the data file that reaches the page, for the filler check."""
    out = []

    def walk(o, k=''):
        if isinstance(o, dict):
            for kk, v in o.items():
                if kk not in ('id', 'card', 'pair', 'stem', 'side', 'file', 'cut', 'plate', 'page', 'sel', 'note', 'cap', 'today', 'sides', 'svg', 'from'):
                    walk(v, kk)
        elif isinstance(o, (list, tuple)):
            for v in o:
                walk(v, k)
        elif isinstance(o, str):
            out.append(o)
    for part in (D.HEAD, D.TOC, D.SAY, D.SIDES, D.PANEL1, D.SECTIONS, D.RECORD, D.TESTED):
        walk(part)
    return ' '.join(out)


def check(page_html):
    report = {}
    vis = re.sub(r'<(style|script)\b.*?</\1>', '', page_html, flags=re.S)
    report['dashes'] = len(re.findall('[—–]', vis))
    text = B2.page_text(page_html)
    report['filler'] = sorted({m.group(0).lower() for m in re.finditer(B2.BANNED, data_words(), re.I)})
    report['straight'] = [text[max(0, m.start() - 40):m.end() + 20] for m in re.finditer(r"'", text)][:5]
    report['alts_short'] = [m.group(0)[:120] for m in re.finditer(r'<img\b[^>]*>', page_html) if not re.search(r'\balt="[^"]{12,}"', m.group(0))]
    report['unsized'] = [m.group(0)[:120] for m in re.finditer(r'<img\b[^>]*>', page_html) if not re.search(r'\bwidth="\d+" height="\d+"', m.group(0))]
    refs = set(re.findall(r'src="(img/[^"]+)"', page_html))
    report['pictures_missing'] = sorted(r for r in refs if not (OUT / r).is_file())
    off = []
    for m in re.finditer(r'<img\b[^>]*src="img/([^"]+)"[^>]*width="(\d+)" height="(\d+)"', page_html):
        wh = size_of(m.group(1))
        if wh and (wh[0] != int(m.group(2)) or wh[1] != int(m.group(3))):
            off.append(m.group(1))
    report['not_at_own_pixels'] = off
    hs = [int(h) for h in re.findall(r'<h([1-6])\b', page_html)]
    report['heading_skips'] = [(a, b) for a, b in zip(hs, hs[1:]) if b > a + 1]
    ids = re.findall(r'\bid="([^"]+)"', page_html)
    report['ids_dup'] = sorted({k for k in ids if ids.count(k) > 1})
    report['links_unresolved'] = sorted({a for a in re.findall(r'href="#([^"]*)"', page_html) if a not in ids})
    report['unfilled'] = sorted(set(re.findall(r'\{[a-z0-9_]+\}', vis)))
    report['gaps'] = len(GAPS)
    print('text check:', json.dumps(report, ensure_ascii=False))
    keys = ('dashes', 'filler', 'straight', 'alts_short', 'unsized', 'pictures_missing', 'not_at_own_pixels', 'heading_skips', 'ids_dup', 'links_unresolved', 'unfilled')
    return report, [k for k in keys if report[k]]


def dump_text(page_html):
    d = G4.Dump()
    d.feed(page_html)
    out = [D.SAY['dump_h'], '', D.SAY['dump_lede'], '']
    seen = set()
    for sec, t, k, s in d.rows:
        if (sec, t, s) not in seen:
            seen.add((sec, t, s))
            out.append(f'- [{sec}] {t}: {s}')
    TEXT_DUMP.parent.mkdir(parents=True, exist_ok=True)
    TEXT_DUMP.write_text('\n'.join(out) + '\n', encoding='utf-8')
    return len(out)


def placed(page_html):
    return set(re.findall(r'src="img/([^"]+)"', page_html))


def build(args):
    cr = CHECK_DIR / 'check-results.json'
    if cr.is_file():
        I['check'] = json.loads(cr.read_text())
    # chart S106's own measure and source lines, word for word, for the card that prints its counts
    spec = json.loads(S106.read_text(encoding='utf-8')) if S106.is_file() else {}
    I['read'] = {'s106_measure': spec.get('measure_line', ''), 's106_source': spec.get('source_line', '')}
    out = rep = fails = None
    for _ in range(2):   # the first pass's text check goes into Tested on the second
        GAPS.clear()
        PICS[0] = 0
        body = sec_first() + ''.join(sec_cards(S) for S in D.SECTIONS) + sec_record()
        out = page(G4.stackify(body + sec_tested()))
        rep, fails = check(out)
        I['body_sha'] = body_sha(out)
        I['text_line'] = D.SAY['text_pass'] if not fails else fill(D.SAY['text_fail'], {'fails': listed(fails)})
    PAGE.write_text(out, encoding='utf-8')
    nd = dump_text(out)
    SCRATCH.mkdir(parents=True, exist_ok=True)
    used = placed(out)
    weight = sum((IMG / f).stat().st_size for f in used if (IMG / f).is_file())
    (SCRATCH / 'build-report.json').write_text(json.dumps({'page_bytes': len(out.encode()), 'pictures': PICS[0], 'picture_files': len(used), 'picture_bytes': weight, 'gaps': GAPS, 'check': rep, 'fails': fails}, indent=1, ensure_ascii=False))
    print('wrote', PAGE.relative_to(ROOT), f'{len(out.encode()):,} bytes;', f'{PICS[0]} pictures placed in {len(used)} files, {weight:,} bytes;', f'{len(GAPS)} labeled gaps;', f'text dump {nd} lines at {TEXT_DUMP}')
    if args.gaps or GAPS:
        for g in GAPS:
            print('  gap:', g)
    if fails:
        sys.exit(f'the text check fails: {fails}')
    return out


def spare(args):
    out = PAGE.read_text(encoding='utf-8') if PAGE.is_file() else ''
    used = placed(out)
    mine = sorted(p.name for p in IMG.glob(f'{D.DATE}_*') if p.name not in used)
    for f in mine:
        print('  not placed:', f)
    print(f'{len(mine)} files dated {D.DATE} in img/ that the page does not place; {len(used)} files placed')


# ================================================================ the board's own browser check

# The fresh-eyes board's check, with one more reading at every width: a picture drawn at any width but its file's own.
CHECK_JS = (FE.CHECK_JS.replace('The elevation board', 'The Apply 3 board').replace('elevation_board_build.py', 'apply3_board_build.py')
            .replace("narrowed: innerWidth >= 1440 ?", "scaled: imgs.filter((i) => Math.abs(i.clientWidth - +i.getAttribute('width')) > 0.5 || (i.naturalWidth && i.naturalWidth !== +i.getAttribute('width'))).map((i) => `${i.getAttribute('src')} ${i.clientWidth} for ${i.getAttribute('width')} (file ${i.naturalWidth})`), narrowed: innerWidth >= 1440 ?"))


def browser_check(args):
    if 'scaled:' not in CHECK_JS:
        sys.exit('the check script did not take the reading for scaled pictures')
    if not gate_ok():
        sys.exit('the browser gate says wait; run again later')
    CHECK_DIR.mkdir(parents=True, exist_ok=True)
    src = PAGE.read_text(encoding='utf-8')
    wrapped = src.replace('<head>\n', '<head>\n' + G4.HOST_HEAD + f'<base href="file://{OUT}/">\n', 1)
    wp = CHECK_DIR / 'wrapped.html'
    wp.write_text(wrapped, encoding='utf-8')
    js = CHECK_DIR / 'apply3_board_check.cjs'
    js.write_text(CHECK_JS)
    cf, raw = CHECK_DIR / 'apply3_board_check.json', CHECK_DIR / 'check-raw.json'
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
            'unloaded': max(len(x['unloaded']) for x in runs), 'scaled': max(len(x.get('scaled', [])) for x in runs),
            'heights': {str(x['width']): x.get('height') for x in runs if x['scheme'] == 'light'}, 'runs': runs,
            'page_sha256': hashlib.sha256(src.encode()).hexdigest(), 'body_sha': body_sha(src)}
    (CHECK_DIR / 'check-results.json').write_text(json.dumps(summ, indent=1))
    print(json.dumps({k: v for k, v in summ.items() if k != 'runs'}))
    for x in runs:
        for a in x['axe']:
            print(f'  axe at {x["width"]} {x["scheme"]}: {a}')
        for k in ('broken', 'unloaded', 'scaled'):
            if x.get(k):
                print(f'  {k} at {x["width"]} {x["scheme"]}: {x[k][:6]}')
    return 1 if (summ['axe_total'] or summ['overflow_total'] or summ['broken'] or summ['unloaded'] or summ['scaled']) else 0


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--check', action='store_true', help='build, then run the board’s browser check on a wrapped copy and build again with its result')
    ap.add_argument('--cut', action='store_true', help='make the pictures that are cut from exports, then stop')
    ap.add_argument('--shoot', help='"list" prints the browser runs; a number does one of them, then stops')
    ap.add_argument('--only', help='with --cut or --shoot: only the pictures whose names hold one of these words, comma separated')
    ap.add_argument('--spare', action='store_true', help='list the files in img/ of this board’s date that the page does not place')
    ap.add_argument('--gaps', action='store_true', help='print each labeled gap')
    a = ap.parse_args()
    if a.cut:
        return cut(a)
    if a.shoot:
        return shoot(a)
    if a.spare:
        return spare(a)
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
