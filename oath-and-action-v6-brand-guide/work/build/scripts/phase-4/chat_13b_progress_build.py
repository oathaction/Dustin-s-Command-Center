"""Chat 13b's progress board (DR-303's and DR-322's form): it asks Dustin nothing.

Six sections: board 1's answers as applied, with true-size pictures before and after wherever pixels moved; the
page's weight, read from the strict build's report; chapter 22 (Substack and the working email) at true size from the
kit's exports dated 20261128, each beside its safe-area view where one exists; chapter 23's X, Threads and Instagram the
same way; what the studio checked and did not; and what comes to Phase 4 board 2.

Usage, from the project folder:
  python3 -I work/build/scripts/phase-4/chat_13b_progress_build.py --capture --now PAGE --review PAGE [--only a,b]
  python3 -I work/build/scripts/phase-4/chat_13b_progress_build.py [--report JSON] [--after-report JSON] [--caps DIR] [--a11y FILE]

The second form writes work/boards/phase-4/chat-13b/20261128_Chat-13b-Progress.html and its img/ folder (lossless
WebP). It reads the captures in --caps (made by the first form), the strict build's report (--report) for every byte
figure, version 16's report (work/boards/phase-4/chat-12b/20261124_Guide-Preview-V16-Build-Report.json), the exports
in work/build/exports/phase-4/ dated 20261128 and their manifest, and the kit's plates (work/build/app-kit/plates/a22.json
to a37.json) for each view's size and alt. --after-report is the report of the build the after pictures were captured
from, for its time. The accessibility lead's checks print from A11Y (they landed at 00:04 UTC, November 29); --a11y
names a text file to print instead, one check per line. It never runs a generator and never writes outside the board
folder.

The first form captures pictures in one browser, one tab at a time, and runs only when the chat's browser gate prints
"OK to open one". --now is the board builder's strict build of today's tree; the before pictures come from the
committed version 16 page (work/boards/phase-4/chat-12b/20261124_Guide-Preview-V16.html). --review is a page built with
--chapters over chapters 14, 22 and 23 only (chapter 14 brings the chart kit's style, D4-309); its Google Fonts link is
replaced with the --now page's embedded faces before capture, so the frames draw in the guide's own type. A01 is no
plate on the page, so its before is the export as committed with version 16 (git show 954ffe0a), read only.

Pictures: before and after at device scale 2, shown at CSS size; the eight-times zoom at device scale 8 with square
pixels; an export at its own pixels, and its safe-area view captured at device scale 1 on the same grid; a frame with
no export at device scale 2 (D4-506, D4-511).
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

from PIL import Image, ImageChops

Image.MAX_IMAGE_PIXELS = None
ROOT = Path(__file__).resolve().parents[4]
OUT = ROOT / 'work/boards/phase-4/chat-13b'
IMG = OUT / 'img'
PAGE = OUT / '20261128_Chat-13b-Progress.html'
EXP = ROOT / 'work/build/exports/phase-4'
MANIFEST = EXP / '20261121_Phase-4-Exports-Manifest.json'
PLATES = ROOT / 'work/build/app-kit/plates'
V16 = ROOT / 'work/boards/phase-4/chat-12b/20261124_Guide-Preview-V16.html'
V16_REPORT = ROOT / 'work/boards/phase-4/chat-12b/20261124_Guide-Preview-V16-Build-Report.json'
V16_COMMIT = '954ffe0a'
A01_FILE = 'work/build/exports/phase-4/20261121_Studio-Sample-Instagram-Portrait-1080x1350.png'
SCRATCH = Path('/tmp/claude-0/-home-user-Dustin-s-Command-Center/8ef25629-e16e-52f8-8c11-3387b872b013/scratchpad/c13b')
GATE = SCRATCH / 'browsers.sh'
DAY = '20261128'

e = html.escape
WORDS = ['zero', 'one', 'two', 'three', 'four', 'five', 'six', 'seven', 'eight', 'nine']


def n(v):
    return f'{v:,}'


def num(v):
    """H06: one to nine in words in prose."""
    return WORDS[v] if 0 <= v < 10 else n(v)


def signed(v):
    """H07: a true minus sign."""
    return ('−' if v < 0 else '+') + n(abs(v))


# ================================================================ what the board captures

# Board 1's answers, before (version 16) and after (today), each at 1440 px and device scale 2 unless named
PAIRS = [
    # key, picture name, what it shows (alt), short caption
    ('kl-043', 'Rule-04-3-Keyline', 'Rule 04.3’s correct plate: three hinge headlines on Newsprint at 56, 44 and 26 px, each with ampersand B in Pillar Red',
     'Rule 04.3’s three hinge headlines at true size.'),
    ('kl-zoom', 'Rule-04-3-B-26px-8x', 'Ampersand B from the 26 px headline drawn eight times larger, Pillar Red on Newsprint',
     'B from the 26 px headline at eight times; each square is one eighth of a pixel.'),
    ('kl-card', 'Link-Card-Keyline', 'The identity proofs’ link-preview card’s headline, The zoning code over the rent., with B at 110 px in Pillar Red',
     'The link-preview card’s headline, B at 110 px.'),
    ('kl347-0119', 'Rule-01-19-Correct-Keyline', 'Rule 01.19’s correct plate on Newsprint: two hinge headlines, each with a red ampersand B',
     'Rule 01.19’s correct plate, one of the eight in chapters 01 and 02.'),
    ('kl347-04op', 'Chapter-04-Opener-Keyline', 'Chapter 04’s opening figure on Newsprint: a hinge headline with a red ampersand B',
     'Chapter 04’s opening figure, one of the four in chapter 04.'),
    ('e11b1', 'Masthead-Current-Part-1440', 'Chapter 18’s masthead bar at 1440 px with the other parts marked not current',
     'The masthead bar with aria-current set to false on every part but Explainers.'),
    ('e11b2', 'Masthead-Menu-Open-390', 'Chapter 18’s masthead menu open at 390 px: the title row and the first row of the menu',
     'The open menu at 390 px: the gap between the title row and the first row.'),
    ('s66', 'S66-Source-Line', 'The source line under chart S66 in chapter 14',
     'S66’s source line in chapter 14.'),
    ('t1516', 'Rule-15-16-Text', 'Rule 15.16’s title and its two paragraphs',
     'Rule 15.16’s text.'),
    ('t0116', 'Rule-01-16-Length-Row', 'Rule 01.16’s Length row in its specifications',
     'Rule 01.16’s Length row.'),
    ('t132', 'Rule-13-2-Contested-Row', 'Rule 13.2’s Contested row in its specifications',
     'Rule 13.2’s Contested row.'),
    ('r207', 'Rule-20-7-390', 'Rule 20.7’s correct plate on a 390 px phone, the first 1,100 px of the plate',
     'Rule 20.7’s plate on a 390 px phone, its first 1,100 px.'),
]
PAIR_DPR = {'kl-zoom': 8}

# Plates compared before and after where no pixel should move: chapter 15's seven drawings with a case under a red
# target (DR-334), and a sample of plates C1 rewrote that no answer touched (3a, and 3c's s-20-11-correct)
SAME_15 = ['s-15-11-correct', 's-15-11-failure', 's-15-12-correct', 's-15-12-failure', 's-15-16-correct',
           's-15-20-correct', 's-15-20-failure']
SAME_C1 = ['s-02-1-pair', 's-03-1-correct', 's-05-2-correct', 's-06-1-correct', 's-09-1-correct', 's-10-1-correct',
           's-17-1-correct', 's-20-11-correct']

# The frames drawn from the kit's plates: (application, view key, device scale)
FRAMES = []


def frames_wanted():
    """Every view of A22 to A37 the board shows, with the device scale it is captured at."""
    out = []
    for p in sorted(PLATES.glob('a2[2-9].json')) + sorted(PLATES.glob('a3[0-7].json')):
        d = json.loads(p.read_text())
        exp_views = EXPORT_VIEWS.get(d['id'], {})
        for v in d['views']:
            dpr = 1 if v['key'] in exp_views else 2
            out.append({'app': d['id'], 'key': v['key'], 'w': v['w'], 'h': v['h'], 'dpr': dpr,
                        'safe': 'oa-app-safe' in v['html'], 'html': v['html']})
    return out


# The view each export is a picture of (from the exports manifest's `view`); the email's PNGs are its file views
EXPORT_VIEWS = {
    'A22': {'1080': '20261128_Avatar-Ampersand-B-Charcoal-Tile-1080x1080.png'},
    'A23': {'3180': '20261128_Substack-Wordmark-3180x288.png'},
    'A25': {'1100': '20261128_Substack-Email-Banner-1100x220.png'},
    'A27': {'1200': '20261128_Substack-Share-Image-1200x630.png'},
    'A29': {'600-light': '20261128_Email-Working-Issue-600-Light.png', '600-dark': '20261128_Email-Working-Issue-600-Dark.png',
            '600-images-off': '20261128_Email-Working-Issue-600-Images-Off.png',
            '375-light': '20261128_Email-Working-Issue-375-Light.png', '375-dark': '20261128_Email-Working-Issue-375-Dark.png',
            '375-images-off': '20261128_Email-Working-Issue-375-Images-Off.png'},
    'A30': {'header': '20261128_X-Header-1500x500.png'},
    'A33': {'x': '20261128_X-Post-Laws-By-Congress-1080x1350.png', 'threads': '20261128_Threads-Post-Minimum-Wage-1080x1350.png'},
    'A34': {'portrait': '20261128_Instagram-Post-Imprisonment-Rates-S95-1080x1350.png',
            'square': '20261128_Instagram-Post-Imprisonment-Rates-S95-Square-1080x1080.png'},
    'A35': {**{f'slide-{i}': f'20261128_Carousel-Take-It-Down-Act-Slide-{i}-1080x1350.png' for i in range(1, 7)},
            **{f'x-{i}': f'20261128_X-Post-Take-It-Down-Act-{i}-Of-4-1080x1080.png' for i in range(1, 5)}},
    'A36': {'story': '20261128_Instagram-Story-Imprisonment-Rates-1080x1920.png'},
}


# ================================================================ capture

def capture(args):
    words = subprocess.run(['bash', str(GATE)], capture_output=True, text=True).stdout.strip()
    print('browsers.sh:', words)
    if 'OK to open one' not in words:
        sys.exit('the browser gate says wait; run again later')
    caps = Path(args.caps)
    caps.mkdir(parents=True, exist_ok=True)
    # the review page with the guide's own faces in place of the Google Fonts link
    now = Path(args.now).read_text(encoding='utf-8')
    m = re.search(r'<style id="oa-fonts">.*?</style>', now, re.S)
    if not m:
        sys.exit('the --now page carries no embedded faces')
    rev = Path(args.review).read_text(encoding='utf-8')
    head, rest = rev.split('</head>', 1)
    head2 = re.sub(r'<link rel="preconnect" href="https://fonts.googleapis.com">.*?display=swap">', lambda _: m.group(0), head, flags=re.S)
    if head2 == head:
        sys.exit('the review page has no Google Fonts link to replace')
    review = caps / 'review-fonts.html'
    review.write_text(head2 + '</head>' + rest, encoding='utf-8')
    # A01: the export as committed with version 16, and today's
    a01 = subprocess.run(['git', 'show', f'{V16_COMMIT}:./{A01_FILE}'], cwd=ROOT, capture_output=True, check=True).stdout
    (caps / 'a01-before.png').write_bytes(a01)
    shutil.copyfile(ROOT / A01_FILE, caps / 'a01-after.png')
    js = caps / 'c13b_capture.js'
    js.write_text(CAPTURE_JS)
    cfg = {'out': str(caps), 'before': str(V16), 'after': args.now, 'review': str(review),
           'same': SAME_15 + SAME_C1, 'frames': frames_wanted()}
    if args.only:
        cfg['only'] = args.only.split(',')
    cf = caps / 'c13b_capture.json'
    cf.write_text(json.dumps(cfg))
    env = dict(os.environ, TMPDIR=str(caps.parent / 'tmp'))
    (caps.parent / 'tmp').mkdir(exist_ok=True)
    r = subprocess.run(['node', str(js), str(cf)], cwd=ROOT / 'work/build', env=env)
    sys.exit(r.returncode)


CAPTURE_JS = r'''// Chat 13b's progress board: the browser captures. Written by chat_13b_progress_build.py --capture and run from
// work/build (playwright resolves there). Reads a JSON of inputs (argv[2]); writes PNGs and caps.json into its out folder.
// One browser, one tab at a time; every page is a strict build or the committed version 16 page; nothing is edited but
// the browser's copy (the masthead's aria-current test and the frames' holder).
const { chromium } = require('playwright');
const fs = require('fs');
const path = require('path');

const cfg = JSON.parse(fs.readFileSync(process.argv[2], 'utf8'));
const OUT = cfg.out;
const ONLY = cfg.only ? new Set(cfg.only) : null;
const want = (k) => !ONLY || ONLY.has(k);
const metaPath = path.join(OUT, 'caps.json');
const meta = fs.existsSync(metaPath) ? JSON.parse(fs.readFileSync(metaPath, 'utf8')) : {};
const save = () => fs.writeFileSync(metaPath, JSON.stringify(meta, null, 1));

// The shell's sticky parts sit over a plate when a capture scrolls to it; set them in the flow while capturing.
const CALM = '.masthead,nav.rail,.chapter>.local-toc,.route-head,.rail-more{position:static!important}.skip{display:none!important}'
  + '*{animation:none!important;transition:none!important;caret-color:transparent!important}';

async function open(browser, file, width, height, dpr) {
  const ctx = await browser.newContext({ viewport: { width, height }, deviceScaleFactor: dpr, reducedMotion: 'reduce', colorScheme: 'light' });
  const page = await ctx.newPage();
  await page.goto('file://' + file, { waitUntil: 'load', timeout: 240000 });
  await page.addStyleTag({ content: CALM });
  await page.evaluate(() => document.fonts.ready);
  await page.waitForTimeout(400);
  return { ctx, page };
}

async function unionBox(page, js) {
  return page.evaluate((js) => {
    const els = (new Function(js))().filter(Boolean);
    let x0 = 1e9, y0 = 1e9, x1 = -1e9, y1 = -1e9;
    els.forEach((e) => { const r = e.getBoundingClientRect(); if (!r.width && !r.height) return;
      x0 = Math.min(x0, r.left + scrollX); y0 = Math.min(y0, r.top + scrollY); x1 = Math.max(x1, r.right + scrollX); y1 = Math.max(y1, r.bottom + scrollY); });
    return x1 < x0 ? null : { x: x0, y: y0, width: x1 - x0, height: y1 - y0 };
  }, js);
}

// A capture by boxes, as board 1 took them: the viewport grows to hold a tall box, the page scrolls the box into view,
// and the clip comes from the viewport (no full-page capture of a 14 MB page).
async function shotBox(page, js, name, pad, extra) {
  pad = pad || 0;
  const vp = page.viewportSize();
  let box = await unionBox(page, js);
  if (!box) { meta[name] = { missing: true }; save(); return null; }
  let grown = false;
  if (box.height + 2 * pad > vp.height) {
    await page.setViewportSize({ width: vp.width, height: Math.min(Math.ceil(box.height + 2 * pad), 14000) });
    grown = true; await page.waitForTimeout(300);
    box = await unionBox(page, js);
  }
  const x0 = Math.max(0, Math.floor(box.x - pad)), y0 = Math.max(0, Math.floor(box.y - pad));
  const sy = await page.evaluate((y) => { window.scrollTo(0, y); return window.scrollY; }, y0);
  await page.waitForTimeout(200);
  const sx = await page.evaluate(() => window.scrollX);
  const cur = page.viewportSize();
  const clip = { x: x0 - sx, y: y0 - sy, width: Math.min(Math.ceil(box.width + 2 * pad), cur.width - (x0 - sx)), height: Math.min(Math.ceil(box.height + 2 * pad), cur.height - (y0 - sy)) };
  await page.screenshot({ path: path.join(OUT, name + '.png'), clip, animations: 'disabled' });
  meta[name] = Object.assign({ w: Math.round(clip.width), h: Math.round(clip.height) }, extra || {});
  save();
  if (grown) { await page.setViewportSize(vp); await page.waitForTimeout(200); }
  return box;
}
async function shotClip(page, rect, name, pad, extra) {
  return shotBox(page, `return [{getBoundingClientRect(){return new DOMRect(${rect.x}-scrollX, ${rect.y}-scrollY, ${rect.width}, ${rect.height});}}];`, name, pad, extra);
}

// Pages built from two trees place a plate at different fractions of a pixel (text above it changed length), and a
// fraction changes how edges blend. So a stage is lifted out of the flow to the viewport's top left, a whole pixel in
// both pages, at its own width; it keeps its place in the document, so every scoped style still reaches it.
async function isolate(page, sel) {
  return page.evaluate((sel) => {
    document.querySelectorAll('[data-bb-iso]').forEach((el) => { el.style.cssText = el.dataset.bbIso; delete el.dataset.bbIso; });
    const st = document.querySelector(sel); if (!st) return null;
    // a fixed box is placed against its nearest ancestor with containment (the plate's scroll box is a size container),
    // so the outermost such ancestor is the one lifted, and the stage keeps its place and its container queries inside it
    let el = st;
    for (let a = st.parentElement; a && a !== document.body; a = a.parentElement) {
      const s = getComputedStyle(a);
      if (s.containerType !== 'normal' || s.contain !== 'none' || s.contentVisibility !== 'visible' || s.transform !== 'none' || s.filter !== 'none') el = a;
    }
    const r = el.getBoundingClientRect(), cs = getComputedStyle(el), rs = st.getBoundingClientRect();
    const was = { lifted: el === st ? 'stage' : el.className, pos: cs.position, x: +(rs.left + scrollX).toFixed(4), y: +(rs.top + scrollY).toFixed(4), w: rs.width };
    el.dataset.bbIso = el.style.cssText;
    el.style.cssText += `;position:fixed;left:0;top:0;width:${r.width}px;max-width:none;margin:0;box-sizing:border-box;z-index:2147483646;transform:none`;
    window.scrollTo(0, 0);   // a page a million pixels tall loses a fraction of a pixel in paint offsets far down
    const r2 = st.getBoundingClientRect();
    return Object.assign(was, { x2: r2.left, y2: r2.top, w2: r2.width, h: r2.bottom });
  }, sel);
}
// A stage isolated, then a clip of it (the whole stage, or the union of what js returns inside it), from the viewport
async function isoShot(page, sel, name, js, pad, extra) {
  const iso = await isolate(page, sel);
  if (!iso) { meta[name] = { missing: true }; save(); return null; }
  const vp = page.viewportSize();
  const need = Math.ceil(iso.h + 2);
  if (need > vp.height) await page.setViewportSize({ width: vp.width, height: Math.min(need, 14000) });
  await page.waitForTimeout(250);
  const box = await page.evaluate(({ sel, js }) => {
    const st = document.querySelector(sel);
    const els = js ? (new Function('st', js))(st).filter(Boolean) : [st];
    let x0 = 1e9, y0 = 1e9, x1 = -1e9, y1 = -1e9;
    els.forEach((e) => { const r = e.getBoundingClientRect(); if (!r.width && !r.height) return;
      x0 = Math.min(x0, r.left); y0 = Math.min(y0, r.top); x1 = Math.max(x1, r.right); y1 = Math.max(y1, r.bottom); });
    return x1 < x0 ? null : { x: x0, y: y0, width: x1 - x0, height: y1 - y0 };
  }, { sel, js: js || '' });
  if (!box) { meta[name] = { missing: true }; save(); return null; }
  pad = pad || 0;
  const cur = page.viewportSize();
  const x0 = Math.max(0, Math.floor(box.x - pad)), y0 = Math.max(0, Math.floor(box.y - pad));
  const clip = { x: x0, y: y0, width: Math.min(Math.ceil(box.x + box.width + pad) - x0, cur.width - x0), height: Math.min(Math.ceil(box.y + box.height + pad) - y0, cur.height - y0) };
  await page.screenshot({ path: path.join(OUT, name + '.png'), clip, animations: 'disabled' });
  meta[name] = Object.assign({ w: clip.width, h: clip.height, iso }, extra || {});
  save();
  await page.evaluate(() => document.querySelectorAll('[data-bb-iso]').forEach((el) => { el.style.cssText = el.dataset.bbIso; delete el.dataset.bbIso; }));
  if (cur.height !== vp.height) await page.setViewportSize(vp);
  return box;
}
const STAGE = (sid) => `div.plate-stage[data-specimen="${sid}"]`;
async function stageShot(page, sid, name, extra) {
  return isoShot(page, STAGE(sid), name, '', 0, Object.assign({ sid }, extra || {}));
}
const REDS = `const reds=(st)=>[...st.querySelectorAll('svg')].filter((s)=>getComputedStyle(s).color.replace(/\\s/g,'')==='rgb(230,57,70)');`;

const TEXTS = {
  t0116: "const r=document.querySelector('#rule-01-16'); const row=[...r.querySelectorAll('.spec-row')].find(x=>x.querySelector('dt').textContent.trim()==='Length'); return [...row.children];",
  t132: "const r=document.querySelector('#rule-13-2'); const row=[...r.querySelectorAll('.spec-row')].find(x=>x.querySelector('dt').textContent.trim()==='Contested'); return [...row.children];",
  t1516: "return [document.querySelector('#rule-15-16 .rule-h'), ...document.querySelectorAll('#rule-15-16 .rule-body > .rule-text')];",
  s66: "return [document.querySelector('div.plate-stage[data-specimen=\"s-14-s66\"] .oac-source')];",
};

async function pagePass(browser, which, file) {
  const tag = which;   // before | after
  // ---- 1440 px at device scale 2
  if (['kl', 'kl347', 'e11b', 'texts', 'same'].some(want)) {
    const { ctx, page } = await open(browser, file, 1440, 900, 2);
    if (want('kl')) {
      await stageShot(page, 's-04-3-correct', `kl-043-${tag}`);
      await isoShot(page, STAGE('s-proofs-social'), `kl-card-${tag}`,
        `${REDS} return reds(st).filter(s=>s.getBoundingClientRect().height>40).map(s=>s.closest('p')||s);`, 24);
    }
    if (want('kl347')) {
      await stageShot(page, 's-01-19-correct', `kl347-0119-${tag}`);
      await stageShot(page, 's-04-opener', `kl347-04op-${tag}`);
    }
    if (want('texts')) {
      for (const [k, js] of Object.entries(TEXTS)) {
        const box = await unionBox(page, js);
        if (!box) { meta[`${k}-${tag}`] = { missing: true }; save(); continue; }
        await shotClip(page, box, `${k}-${tag}`, { s66: 12, t0116: 8, t132: 8, t1516: 24 }[k]);
      }
    }
    if (want('e11b')) {
      const st = '[data-specimen="c-18-masthead--light"]';
      await page.evaluate((st) => document.querySelectorAll(st + ' .oa-masthead-part:not([aria-current]), ' + st + ' .oa-masthead-row-link:not([aria-current])').forEach((a) => a.setAttribute('aria-current', 'false')), st);
      await page.waitForTimeout(150);
      meta[`e11b1-${tag}-weights`] = await page.evaluate((st) => [...document.querySelectorAll(st + ' .oa-masthead-part')].map((a) => [a.textContent.trim(), getComputedStyle(a).fontWeight]), st); save();
      await shotBox(page, `return [document.querySelector('${st} .oa-masthead-bar')];`, `e11b1-${tag}`, 8);
    }
    if (want('same')) {
      for (const sid of cfg.same) await stageShot(page, sid, `same-${sid}-${tag}`);
    }
    await ctx.close();
  }
  // ---- 1440 px at device scale 8: B from the 26 px headline
  if (want('kl')) {
    const { ctx, page } = await open(browser, file, 1440, 900, 8);
    await isoShot(page, STAGE('s-04-3-correct'), `kl-zoom-${tag}`, `${REDS} const b=reds(st); return [b[b.length-1]];`, 3, { zoom: 8 });
    await ctx.close();
  }
  // ---- 390 px at device scale 2: Rule 20.7's plate, then the masthead's open menu
  if (['r207', 'e11b'].some(want)) {
    const { ctx, page } = await open(browser, file, 390, 844, 2);
    if (want('r207')) {
      const fig = '#fig-s-20-7-correct';
      await page.locator(fig).first().scrollIntoViewIfNeeded();
      const b = await unionBox(page, `return [document.querySelector('${fig}')];`);
      meta[`r207-${tag}-frames`] = await page.evaluate((fig) => [...document.querySelectorAll(fig + ' .oa-app-frame')].map((f) => ({ frame: f.dataset.oaPageFrame, shown: Math.round(f.getBoundingClientRect().width), visible: !!f.offsetParent })), fig); save();
      if (b) await shotClip(page, { x: b.x, y: b.y, width: b.width, height: Math.min(b.height, 1100) }, `r207-${tag}`, 0, { width: 390 });
    }
    if (want('e11b')) {
      const st = '[data-specimen="c-18-masthead--light"]';
      const menu = page.locator(st + ' .oa-masthead-menu').first();
      await menu.evaluate((e) => e.scrollIntoView({ block: 'center' }));
      await menu.focus(); await page.keyboard.press('Enter'); await page.waitForTimeout(500);
      const r = await page.evaluate(() => { const d = document.querySelector('dialog[open]'); if (!d) return null;
        const a = d.querySelector('.oa-masthead-dialog-head').getBoundingClientRect(), b = d.querySelector('.oa-masthead-list > li').getBoundingClientRect();
        return { x: Math.max(0, Math.min(a.left, b.left) - 6), y: Math.max(0, a.top - 6), width: Math.max(a.right, b.right) - Math.min(a.left, b.left) + 12, height: b.bottom - a.top + 12, gap: +(b.top - a.bottom).toFixed(2) }; });
      meta[`e11b2-${tag}-find`] = r; save();
      if (r) { await page.screenshot({ path: path.join(OUT, `e11b2-${tag}.png`), clip: { x: r.x, y: r.y, width: Math.min(r.width, 390 - r.x), height: r.height }, animations: 'disabled' });
        meta[`e11b2-${tag}`] = { w: Math.round(Math.min(r.width, 390 - r.x)), h: Math.round(r.height) }; save(); }
    }
    await ctx.close();
  }
}

// One frame of the kit's plate drawn alone at its true size in a holder over the review page, its safe areas off or on.
async function frameShot(page, f, name, safe) {
  await page.setViewportSize({ width: Math.max(f.w, 320), height: Math.max(f.h, 200) });
  await page.evaluate(({ html, w, h, safe }) => {
    let hold = document.getElementById('bb-hold');
    if (!hold) { hold = document.createElement('div'); hold.id = 'bb-hold'; document.body.appendChild(hold); }
    hold.style.cssText = `position:fixed;left:0;top:0;z-index:2147483647;width:${w}px;height:${h}px;margin:0;padding:0;overflow:hidden;background:#DCD9D2`;
    hold.innerHTML = html;
    const fr = hold.firstElementChild;
    fr.style.cssText += `;flex:none;width:${w}px;max-width:none;border:0;margin:0`;
    const sv = fr.querySelector('svg.oa-app-scale'); sv.style.width = w + 'px'; sv.style.height = h + 'px';
    fr.querySelectorAll('.oa-app-safe').forEach((g) => { g.style.display = safe ? 'inline' : 'none'; });
  }, { html: f.html, w: f.w, h: f.h, safe });
  await page.evaluate(() => document.fonts.ready);
  await page.waitForTimeout(150);
  await page.screenshot({ path: path.join(OUT, name + '.png'), clip: { x: 0, y: 0, width: f.w, height: f.h }, animations: 'disabled' });
  meta[name] = { w: f.w, h: f.h, dpr: f.dpr, safe };
  save();
}

async function reviewPass(browser, dpr) {
  const { ctx, page } = await open(browser, cfg.review, 1440, 900, dpr);
  meta[`review-fonts-${dpr}`] = await page.evaluate(() => ({ interTight: document.fonts.check('800 20px "Inter Tight"'), inter: document.fonts.check('400 16px "Inter"'),
    faces: [...document.fonts].filter((f) => f.status === 'loaded').length }));
  save();
  if (dpr === 2 && want('cover')) {
    await stageShot(page, 's-22-cover', 'cover-a24');
  }
  // the placed frames go, so the holder's ids are the page's only ones
  await page.evaluate(() => document.querySelectorAll('.oa-app-frame').forEach((f) => f.remove()));
  for (const f of cfg.frames) {
    if (f.dpr !== dpr || !want('frames') && !want(f.app)) continue;
    const base = `fr-${f.app}-${f.key}`;
    await frameShot(page, f, base, false);
    if (f.safe) await frameShot(page, f, base + '-safe', true);
  }
  await ctx.close();
}

(async () => {
  const browser = await chromium.launch();
  const t0 = Date.now();
  try {
    if (['kl', 'kl347', 'e11b', 'texts', 'same', 'r207', 'pages'].some(want)) {
      await pagePass(browser, 'before', cfg.before);
      await pagePass(browser, 'after', cfg.after);
    }
    if (['frames', 'cover'].some(want) || cfg.frames.some((f) => want(f.app))) {
      await reviewPass(browser, 1);
      await reviewPass(browser, 2);
    }
  } finally {
    await browser.close();
    meta._ran = { at: new Date().toISOString(), seconds: Math.round((Date.now() - t0) / 1000) };
    save();
  }
})().catch((err) => { console.error(err); process.exit(1); });
'''


# ================================================================ pictures

def save_webp(src, name, crop=None):
    """A lossless WebP in img/ (D4-511); returns (file name, pixel width, pixel height)."""
    im = Image.open(src)
    im = im.convert('RGBA') if im.mode in ('P', 'LA', 'RGBA') else im.convert('RGB')
    if crop:
        im = im.crop(crop)
    fn = f'{DAY}_{name}.webp'
    im.save(IMG / fn, 'WEBP', lossless=True, quality=80, method=4, exact=True)   # lossless; quality sets effort only
    return fn, im.width, im.height


def diff_stats(a, b):
    """Pixels that differ between two captures of one size, and their box; None when the sizes differ."""
    x, y = Image.open(a).convert('RGB'), Image.open(b).convert('RGB')
    if x.size != y.size:
        return {'same_size': False, 'a': x.size, 'b': y.size}
    d = ImageChops.difference(x, y)
    box = d.getbbox()
    if not box:
        return {'same_size': True, 'changed': 0, 'box': None, 'size': x.size}
    m = d.convert('L').point(lambda v: 255 if v else 0)
    return {'same_size': True, 'changed': sum(1 for v in m.getdata() if v), 'box': box, 'size': x.size}


def labels(*ls):
    return ''.join(f'<span class="label">{e(x)}</span>' for x in ls)


def fig(fn, css_w, css_h, alt, cap, cls='', pixel=False, link=True):
    style = ' class="px"' if pixel else ''
    img = f'<img src="img/{fn}" width="{css_w}" height="{css_h}" loading="lazy" decoding="async"{style} alt="{e(alt)}">'
    if link:
        img = f'<a class="imglink" href="img/{fn}" target="_blank" rel="noopener">{img}</a>'
    return f'<figure class="pic {cls}" style="--w:{css_w}px">{img}<figcaption>{cap}</figcaption></figure>'


def swap(base, base_w, base_h, alt, cap, over=None, over_alt=''):
    """A picture with the kit's switch: "Show the safe areas" lays the frame's safe-area view over it, the same size."""
    img = (f'<a class="imglink" href="img/{base}" target="_blank" rel="noopener"><img src="img/{base}" width="{base_w}" '
           f'height="{base_h}" loading="lazy" decoding="async" alt="{e(alt)}"></a>')
    if not over:
        return f'<figure class="pic" style="--w:{base_w}px"><div class="swbox">{img}</div><figcaption>{cap}</figcaption></figure>'
    return (f'<figure class="pic sw" style="--w:{base_w}px"><div class="swbox">{img}<img class="ov" src="img/{over}" '
            f'width="{base_w}" height="{base_h}" loading="lazy" decoding="async" alt="{e(over_alt)}"></div>'
            f'<label class="swl"><input type="checkbox">Show the safe areas</label><figcaption>{cap}</figcaption></figure>')


def slot(text):
    return f'<div class="slot" role="note"><p class="slot-k">To come</p><p>{text}</p></div>'


# ================================================================ section 1: board 1's answers

ANSWERS = [
    ('DR-329', 'Chapters 16, 20 and 21 approved as built.',
     'The build no longer counts them as chapters in progress, and chapter 15’s hold on the projection is gone. Chapter 14 left that list as well, since Gate 3 approved it and it held nothing.',
     'The build’s settings; no pixel'),
    ('DR-330', 'The 1 px Charcoal keyline inside ampersand B in a hinge headline on Newsprint, approved by name.',
     'Rule 04.3’s plate, the identity proofs’ link card and A01, the kit’s Instagram sample, now draw it. Rule 04.3 names it in a new specification row, its caption and its alt. On White and Charcoal, B takes none.',
     'Chapter 04, the proofs, A01'),
    ('DR-331', 'The page’s weight: combination C1, the four steps that keep every word, form and picture.',
     'Each plate style is drawn once, the page’s PNGs are packed again without loss, chapter 20’s repeated drawings are drawn once and reused, and three escaped characters are written as themselves. The forecast now prints beside the projection.',
     'The build; section 2'),
    ('DR-332', 'Wide page frames on a phone.',
     'Under 48em, the page plates of chapters 20 and 21 show the 390 and 360 px frames first, and each wide frame becomes a line that opens its export at true size: 21 lines in ten plates. From 48em the plates stay as approved.',
     'Chapters 20 and 21'),
    ('DR-333', 'Chapter 18’s masthead code.',
     'The current part matches <code>[aria-current]:not([aria-current="false"])</code>, and the open menu leaves 4 px between the title row and the first row. The website’s menu reads the same code.',
     'Chapter 18, the website'),
    ('DR-334', 'Chapter 15’s 6 px case under a red target takes the ink token for Newsprint.',
     'Chapter 15’s seven drawings with a case changed no pixel on Newsprint. On Charcoal the light rim beside the red line is gone.',
     'Chapter 15; no pixel on Newsprint'),
    ('DR-335', 'Rule 15.16’s added sentence.',
     '“Print the atlas’s confidence in these effects, quoted as stored, once under the four rows.” It prints after the effects and before the routes, word for word.',
     'Chapter 15'),
    ('DR-336', 'Rule 01.16’s Length row and Rule 13.2’s Contested row.',
     'Rule 01.16 gains your sentence, and Rule 13.2 cites it in the editor’s final words. The decision codes in your sentence stay off the page, since no row or caption in the guide prints one.',
     'Chapters 01 and 13'),
    ('DR-337', 'The fix that scoped each kit style to its own frames stays, with Rule 15.15’s plate as built.', 'No file changed.', 'Nothing to apply'),
    ('DR-338', 'Chapter 18’s selected look, the current step filled with Prussian, stays.', 'No file changed.', 'Nothing to apply'),
    ('DR-339', 'Both meanings of a dashed line stay.', 'Rule 13.4 gains its sentence at Phase 5, in the editor’s words then.', 'Held for Phase 5'),
    ('DR-340', 'The source line of chart S66, the steps a federal rule goes through.',
     'It now ends “Steps as the law sets them; how long an agency takes is its own practice.” It prints under S66 in chapter 14 and on the website’s Act page (A08).',
     'Chapters 14 and 20'),
    ('DR-347', 'Your answer of November 28: the keyline reaches the twelve hinge headlines on Newsprint built before DR-330.',
     'Eight plates in chapters 01 and 02 and four in chapter 04 now draw it. Each failure plate keeps its one fault, and Rule 04.3’s corrective card keeps its Charcoal B.',
     'Chapters 01, 02 and 04'),
]


def pair_row(caps, meta, key, name, alt, cap, results):
    a, b = caps / f'{key}-before.png', caps / f'{key}-after.png'
    if not (a.exists() and b.exists()):
        return slot(f'The pictures {e(key)} are captured with the next browser run.')
    dpr = PAIR_DPR.get(key, 2)
    st = diff_stats(a, b)
    results[key] = st
    fa, wa, ha = save_webp(a, f'{name}-Before')
    fb, wb, hb = save_webp(b, f'{name}-After')
    px = key == 'kl-zoom'
    sw = 1 if px else dpr   # the zoom is shown at its own pixels, eight times the mark
    moved = ('the same pixels' if st.get('changed') == 0 else
             f'{n(st["changed"])} device pixels differ' if st.get('same_size') else
             f'{n(round((hb - ha) / sw))} px taller, the added words' if hb > ha else 'a different size')
    return ('<div class="cmp">'
            + fig(fa, round(wa / sw), round(ha / sw), f'Before, version 16: {alt}.', labels('Before', 'Version 16') + e(cap), pixel=px)
            + fig(fb, round(wb / sw), round(hb / sw), f'After, today: {alt}.', labels('After', 'Today') + e(cap) + f' Against the before: {moved}.', pixel=px)
            + '</div>')


def a01_row(caps, results):
    a, b = caps / 'a01-before.png', caps / 'a01-after.png'
    if not (a.exists() and b.exists()):
        return slot('A01’s before and after are copied with the next capture run.')
    st = diff_stats(a, b)
    results['a01'] = st
    x0, y0, x1, y1 = st['box'] or (0, 0, 1080, 1350)
    crop = (0, max(0, y0 - 125), 1080, min(1350, y1 + 50))   # the two-line headline, under the kicker
    fa, wa, ha = save_webp(a, 'A01-Headline-Before', crop)
    fb, wb, hb = save_webp(b, 'A01-Headline-After', crop)
    fa2, _, _ = save_webp(a, 'A01-Whole-Before')
    fb2, _, _ = save_webp(b, 'A01-Whole-After')
    alt = 'A01, the kit’s Instagram sample: the band of the 1,080 by 1,350 px card that holds its hinge headline, The records law over & your answer., at true size'
    return ('<div class="cmp">'
            + fig(fa, wa, ha, f'Before, as committed with version 16: {alt}, B in Pillar Red with no edge.',
                  labels('Before', 'Version 16') + f'A01’s headline band at the file’s own pixels. <a href="img/{fa2}" target="_blank" rel="noopener">Open the whole card</a>.', link=False)
            + fig(fb, wb, hb, f'After, today: {alt}, B with its 1 px Charcoal keyline.',
                  labels('After', 'Today') + f'{n(st["changed"])} pixels differ, all within B’s box, x {x0} to {x1} and y {y0} to {y1}. '
                  f'<a href="img/{fb2}" target="_blank" rel="noopener">Open the whole card</a>.', link=False)
            + '</div>')


def sec_answers(caps, meta, results):
    S = ['<section id="answers"><h2>Board 1’s answers, applied</h2>',
         '<p>Each answer went in through the generator that writes its chapter. The “before” pictures come from version 16, '
         'the page you answered board 1 from, and the “after” ones from the board builder’s strict build of today’s tree, '
         f'made {AFTER_BUILT}. The later build that section 2 reads differs from it only in chapters 19 and 22, which no '
         'picture here shows. Both are captured at twice their size and shown at true size, so on a phone they shrink to the '
         'column. Open any picture to see it alone.</p>',
         '<div class="tablewrap"><table class="stack"><thead><tr><th>Answer</th><th>What it set</th><th>What changed</th><th>Where</th></tr></thead><tbody>']
    for code, what, changed, where in ANSWERS:
        S.append(f'<tr><th scope="row">{code}</th><td data-k="What it set">{e(what)}</td><td data-k="What changed">{changed if "<code>" in changed else e(changed)}</td><td data-k="Where">{e(where)}</td></tr>')
    S.append('</tbody></table></div>')
    P = {k: (nm, alt, cap) for k, nm, alt, cap in PAIRS}

    def row(k):
        nm, alt, cap = P[k]
        return pair_row(caps, meta, k, nm, alt, cap, results)

    S.append('<h3 id="a-keyline">Ampersand B with its keyline (DR-330)</h3>'
             '<p>B keeps its Pillar Red, its shape and its size. The keyline is a 1 px Charcoal edge drawn inside the mark, '
             '13.29 to 1 against the red.</p>')
    S.append(row('kl-043'))
    S.append('<p>The 26 px headline’s B at eight times, so the edge shows.</p>' + row('kl-zoom'))
    S.append(row('kl-card'))
    S.append('<p>A01, the kit’s Instagram sample, is an export and no plate on the page, so its before is the file as '
             'committed with version 16.</p>' + a01_row(caps, results))
    S.append('<h3 id="a-twelve">The twelve earlier hinge headlines (DR-347)</h3>'
             '<p>Two of the twelve plates, one from the editor’s chapters and one from chapter 04. The other ten change the '
             'same way, inside B alone.</p>')
    S.append(row('kl347-0119') + row('kl347-04op'))
    e1 = meta.get('e11b2-before-find') or {}
    e2 = meta.get('e11b2-after-find') or {}
    gap = ''
    if 'gap' in e1 and 'gap' in e2:
        gap = (f' Measured in the browser, the gap under the title row is {e1["gap"]:g} px before and {e2["gap"]:g} px '
               'after.')
    S.append('<h3 id="a-masthead">Chapter 18’s masthead (DR-333)</h3>'
             '<p>As built, the bar draws the same either way, since the code set writes no “false”. Both pictures set '
             'aria-current to “false” on every part but Explainers, as board 1’s test did: before, all four parts drew '
             f'bold; after, Explainers alone.{gap}</p>')
    S.append(row('e11b1') + row('e11b2'))
    S.append('<h3 id="a-words">Words (DR-340, DR-335, DR-336)</h3>')
    S.append(row('s66') + row('t1516') + row('t0116') + row('t132'))
    S.append('<h3 id="a-phone">Rule 20.7 on a phone (DR-332)</h3>'
             '<p>The first 1,100 px of the plate at 390 px. Before, the 1440 px article page came first at about a fifth of its '
             'size. After, the phone frames come first, and the wide frames become lines further down that open their exports.</p>')
    S.append(row('r207'))
    S.append(sec_same(caps, results))
    S.append('</section>')
    return ''.join(S)


def sec_same(caps, results):
    rows, all15, allc1 = [], [], []
    for sid in SAME_15 + SAME_C1:
        a, b = caps / f'same-{sid}-before.png', caps / f'same-{sid}-after.png'
        if not (a.exists() and b.exists()):
            rows.append((sid, None))
            continue
        st = diff_stats(a, b)
        results[f'same-{sid}'] = st
        rows.append((sid, st))
        (all15 if sid in SAME_15 else allc1).append(st.get('changed') == 0)
    out = ['<h3 id="a-same">Where no pixel moved</h3>',
           '<p>Chapter 15’s case (DR-334) and C1 were to leave every pixel on Newsprint as it was. The board builder captured '
           'these plates from version 16 and from today’s build at twice their size and compared them by script. The two pages '
           'place a plate at different fractions of a pixel, which changes how edges blend, so each plate was first lifted to '
           'the same whole pixel in both pages, keeping its place in the document.</p>',
           '<div class="tablewrap"><table class="narrow"><thead><tr><th>Plate</th><th>Why it is here</th><th class="num">Pixels that differ</th></tr></thead><tbody>']
    for sid, st in rows:
        why = 'A case under a red target (DR-334)' if sid in SAME_15 else 'Rewritten by C1’s steps, touched by no answer'
        val = 'Not captured' if st is None else ('0' if st.get('changed') == 0 else (n(st['changed']) if st.get('same_size') else 'Sizes differ'))
        out.append(f'<tr><td><code>{sid}</code></td><td>{why}</td><td class="num">{val}</td></tr>')
    out.append('</tbody></table></div>')
    n15, nc1 = sum(all15), sum(allc1)
    lead = ('All seven of chapter 15’s drawings and all eight C1 plates match' if (n15, nc1) == (len(SAME_15), len(SAME_C1))
            else f'{num(n15).capitalize()} of chapter 15’s {num(len(SAME_15))} drawings and {num(nc1)} of the {num(len(SAME_C1))} C1 plates match')
    out.append(f'<p>{lead} pixel for pixel. Engineer M’s own proof for C1 compared 2,368 captures of the 381 plates its '
               'steps touch, at 1440 and 390 px, and found every one identical.</p>')
    return ''.join(out)


# ================================================================ section 2: the page's weight

def sec_weight(rep, v16):
    w, w16 = rep['weight'], v16['weight']
    page, page16 = rep['bytes'], v16['bytes']
    c1 = w['c1']
    proj = w['projection']
    fc = w['forecast']
    ch, ch16 = w['chapters'], w16['chapters']
    added = sum(ch[k]['bytes'] for k in ('22', '23') if k in ch)
    S = ['<section id="weight"><h2>The page’s weight</h2>',
         '<div class="facts">',
         f'<div class="fact"><b>{n(page16)}</b><span>bytes, version 16, the page you answered board 1 from</span></div>',
         f'<div class="fact"><b>{n(page)}</b><span>bytes today, with chapters 22 and 23 on the page ({signed(page - page16)})</span></div>',
         f'<div class="fact"><b>{n(c1["bytes_saved"])}</b><span>bytes C1 takes off today’s page, keeping every word, form and picture</span></div>',
         f'<div class="fact"><b>{proj["projected_bytes"] / 1e6:.2f} MB</b><span>the page projected with every chapter still to come; the limit is 16 MB</span></div>',
         '</div>',
         f'<p>Today’s page holds {num(len(rep["chapters"]))} chapters, {n(rep["rules"])} rules and {n(rep["specimens_placed"])} '
         f'specimens. Chapters 22 and 23 add {n(added)} bytes and C1 takes off {n(c1["bytes_saved"])}, so with this chat’s '
         f'other changes the page weighs {n(page16 - page)} bytes less than version 16. Every figure in this section is read '
         'from the strict build’s report.</p>',
         '<h3>C1, step by step</h3><div class="tablewrap"><table class="narrow"><thead><tr><th>Step</th><th class="num">Bytes saved today</th></tr></thead><tbody>']
    steps = [('3a', 'Each plate style drawn once, its first block carrying the list of plates it serves'),
             ('3b', 'The page’s PNGs packed again without loss, from a cache the build reads'),
             ('3c', 'Chapter 20’s repeated drawings drawn once and placed again by reference'),
             ('3d', 'Quotation marks and angle brackets written as themselves where the page escaped them')]
    for k, words in steps:
        S.append(f'<tr><td>{e(words)}</td><td class="num">{n(c1[k]["bytes_saved"])}</td></tr>')
    S.append(f'<tr><th scope="row">All four</th><td class="num"><b>{n(c1["bytes_saved"])}</b></td></tr></tbody></table></div>')
    S.append('<p class="note">A switch builds the same tree without C1, the proof’s other page. Engineer M’s proof found the '
             'two pages the same pixel for pixel at 1440 and 390 px, the PNGs the same when decoded, and the document the '
             'same in Chromium with scripts off.</p>')
    S.append('<h3>The chapters built in Phase 4, against their allocations</h3><div class="tablewrap"><table class="narrow stack">'
             '<thead><tr><th>Chapter</th><th class="num">Version 16</th><th class="num">Today</th><th class="num">Allocation</th><th class="num">Room</th></tr></thead><tbody>')
    names = {'16': 'Photography, illustration and video', '20': 'Web', '21': 'The atlas', '22': 'Newsletter and email',
             '23': 'Social and video (X, Threads and Instagram so far)'}
    built = proj['phase_4_built']
    for k in ('16', '20', '21', '22', '23'):
        b = built[k]
        old = ch16.get(k, {}).get('bytes')
        S.append(f'<tr><th scope="row">{k}, {e(names[k])}</th><td class="num" data-k="Version 16">{n(old) if old else "Not built"}</td>'
                 f'<td class="num" data-k="Today">{n(b["bytes"])}</td><td class="num" data-k="Allocation">{n(b["allocation"])}</td>'
                 f'<td class="num" data-k="Room">{signed(b["room"])}</td></tr>')
    S.append('</tbody></table></div>')
    S.append('<p>Chapters 20 and 21 run over their allocations, as they did at board 1. Only the page’s 16 MB is fixed, and '
             'an allocation moves as content needs it (DR-271, your rule on weight), so nothing is cut to meet a figure. '
             'Chapter 22’s and chapter 23’s allocations were set this chat from the forecast’s middle figures.</p>')
    lo, mid, hi = (fc['projection_with_forecast'][k] for k in ('low', 'mid', 'high'))
    t = fc['totals']
    S.append('<h3>The projection and the forecast</h3>')
    S.append(f'<p>The build projects the finished page at {n(proj["projected_bytes"])} bytes: today’s page, chapters 24, 25, 27 '
             f'and 28 at their allocations, and the room left in chapters 22 and 23. That is {n(proj["projected_bytes"] - int(proj["budget"]))} '
             f'bytes past the 15.5 MB line, where the build gives its early warning, and {n(w["limit"] - proj["projected_bytes"])} '
             'under 16 MB.</p>')
    S.append('<p>The forecast measures units on today’s page (a rule’s words and frames, a failure plate, a page frame, a '
             'renderer’s style, a detail plate) and prices chapters 22 to 25, 27 and 28 with them. Put in place of the '
             'allocations, it gives three pages:</p>')
    S.append('<div class="tablewrap"><table class="narrow stack"><thead><tr><th>Forecast</th><th class="num">Six chapters</th><th class="num">The page</th><th class="num">Room under 16 MB</th></tr></thead><tbody>')
    for word, k, v in (('Low', 'low', lo), ('Middle', 'mid', mid), ('High', 'high', hi)):
        S.append(f'<tr><th scope="row">{word}</th><td class="num" data-k="Six chapters">{n(t[k])}</td><td class="num" data-k="The page">{n(v)}</td>'
                 f'<td class="num" data-k="Room under 16 MB">{signed(16000000 - v)}</td></tr>')
    S.append(f'<tr><th scope="row">The allocations</th><td class="num" data-k="Six chapters">{n(fc["allocated"])}</td>'
             f'<td class="num" data-k="The page">{n(proj["projected_bytes"])}</td>'
             f'<td class="num" data-k="Room under 16 MB">{signed(16000000 - proj["projected_bytes"])}</td></tr>')
    S.append('</tbody></table></div>')
    S.append(f'<p>In the high case the page passes 16 MB by {n(hi - 16000000)} bytes. The two reserves your board 1 answer held '
             '(the latin-ext faces, held until chapters 22 to 25 are written, and the compressed frames) would answer it then.</p>')
    S.append('</section>')
    return ''.join(S)


# ================================================================ sections 3 and 4: chapters 22 and 23 at true size

def plates():
    out = {}
    for p in sorted(PLATES.glob('a2[2-9].json')) + sorted(PLATES.glob('a3[0-7].json')):
        d = json.loads(p.read_text())
        out[d['id']] = {v['key']: v for v in d['views']}
    return out


def manifest_alt():
    m = json.loads(MANIFEST.read_text())
    return {f['file']: f.get('alt') for f in m['files'] if f.get('alt')}


class Kit:
    def __init__(self, caps):
        self.caps = caps
        self.P = plates()
        self.alts = manifest_alt()
        self.checks = {}   # export file -> how its frame without safe areas compares

    def view_alt(self, app, key):
        return self.P[app][key]['alt']

    def export(self, app, key, cap, dpr=1, label=None):
        """An export at true size; with the frame's safe-area view behind the switch where the view has one."""
        fn = EXPORT_VIEWS[app][key]
        src = EXP / fn
        name = Path(fn).stem.split('_', 1)[1]
        base, w, h = save_webp(src, name)
        v = self.P[app][key]
        alt = self.alts.get(fn) or v['alt']
        over = None
        safe_png = self.caps / f'fr-{app}-{key}-safe.png'
        off_png = self.caps / f'fr-{app}-{key}.png'
        if safe_png.exists():
            over, _, _ = save_webp(safe_png, name + '-Safe-Areas')
        if off_png.exists():
            st = diff_stats(src, off_png)
            if st.get('same_size') and st['changed']:
                x = Image.open(src).convert('RGB')
                y = Image.open(off_png).convert('RGB')
                d = ImageChops.difference(x, y).convert('L')
                hist = d.histogram()
                mean = sum(i * c for i, c in enumerate(hist)) / (x.width * x.height)
                st['mean'] = round(mean, 3)
                st['max'] = max(i for i, c in enumerate(hist) if c)
            self.checks[fn] = st
        size = f'{n(w)} by {n(h)} px'
        lab = labels(*(label or ['Export', size]))
        return swap(base, round(w / dpr), round(h / dpr), alt, lab + cap, over,
                    f'The same picture with its safe areas drawn over it: {v["alt"]}' if over else '')

    def frame(self, app, key, cap, label=None):
        """A frame of the kit's plate drawn alone at true size, with its safe areas behind the switch where it has them."""
        v = self.P[app][key]
        off = self.caps / f'fr-{app}-{key}.png'
        if not off.exists():
            return slot(f'{app}’s view {e(key)} is captured with the next browser run.')
        name = f'{app}-{key.title()}'
        base, w, h = save_webp(off, name)
        over = None
        on = self.caps / f'fr-{app}-{key}-safe.png'
        if on.exists():
            over, _, _ = save_webp(on, name + '-Safe-Areas')
        dpr = 2 if w == v['w'] * 2 else 1
        lab = labels(*(label or [f'{n(v["w"])} by {n(v["h"])} px', 'The studio’s drawing']))
        return swap(base, round(w / dpr), round(h / dpr), v['alt'], lab + cap, over,
                    f'The same frame with its safe areas drawn over it: {v["alt"]}' if over else '')

    def still(self, fn, alt, cap, dpr=2):
        name = Path(fn).stem.split('_', 1)[1]
        base, w, h = save_webp(EXP / fn, name)
        return fig(base, round(w / dpr), round(h / dpr), alt, labels('Export', f'{n(w)} by {n(h)} px', f'Shown at {n(round(w / dpr))} px') + cap)


def row(*figs, cls='cmp'):
    return f'<div class="{cls}">' + ''.join(figs) + '</div>'


def sec_ch22(k, caps):
    S = ['<section id="ch22"><h2>Chapter 22, Substack and the working email, at true size</h2>',
         '<p>Every picture here is the application kit’s export dated November 28, 2026, at its own pixels (the chart stills at half, their size in the column), the guide’s plate for A24, the header cover, or a frame of the '
         'kit’s plate drawn alone at true size where a platform shows our file inside its own page. Where a frame has safe '
         'areas, the switch under the picture lays them over it, as the guide’s plates do. A platform’s own parts are drawn '
         'as labeled boxes, and a measure the studio could not take is labeled as its estimate. A picture wider than this page’s '
         'column, such as a 1440 px window or the 3,180 px wordmark, shrinks to the column; open it to see it at true size.</p>']
    S.append('<h3>A22, the logo and the avatar</h3><p>One file serves as Substack’s logo and as the avatar on X, Threads and '
             'Instagram: ampersand B on the Charcoal tile.</p>')
    S.append(row(k.export('A22', '1080', 'The file. The safe areas show the circle each app cuts and B’s box.')))
    S.append(row(k.frame('A22', 'substack-sizes', 'Substack’s sizes, the 40 and 32 px measured on a live Classic publication.'),
                 k.frame('A22', 'threads-sizes', 'Threads, measured.'),
                 k.frame('A22', 'x-sizes', 'X, the studio’s estimate.'),
                 k.frame('A22', 'instagram-sizes', 'Instagram, the studio’s estimate.')))
    S.append('<h3>A23, the wordmark in Substack’s header</h3><p>The 24 px master fills the file’s height on Charcoal, so '
             'Substack’s 20 px cap on a phone still draws the capitals over the 14 px minimum. The file is wider than this '
             'page; open it to see it whole.</p>')
    S.append(row(k.export('A23', '3180', 'The file, shown at the column’s width. The safe areas show the capitals’ box and the clear space at each side.')))
    S.append(row(k.frame('A23', 'header-1440', 'Substack’s header at a 1440 px window.'),
                 k.frame('A23', 'header-390', 'At a 390 px window.')))
    cover = caps / 'cover-a24.png'
    if cover.exists():
        fn, w, h = save_webp(cover, 'A24-Cover-Placeholder')
        S.append('<h3>A24, the header cover</h3><p>A photograph’s place, and none is commissioned, so the publication runs '
                 'without a cover. The guide draws its placeholder at the photograph’s 3 to 1 shape.</p>')
        S.append(row(fig(fn, round(w / 2), round(h / 2), 'Chapter 22’s placeholder for the header cover, a 1,920 by 640 px photograph’s place with its centered band.',
                         labels('Guide plate', 'True size') + 'The cover’s placeholder as chapter 22 draws it.')))
    S.append('<h3>A25, the email banner</h3>')
    S.append(row(k.export('A25', '1100', 'The banner file: L3 on Charcoal. The safe areas show its clear space and L3’s minimum at a phone’s column.')))
    S.append(row(k.frame('A25', 'email-600', 'The top of a Substack email at 600 px.'),
                 k.frame('A25', 'email-375', 'At 375 px.')))
    S.append('<h3>A26, a post with chart S28, civic and social organizations’ locations and payrolls</h3>'
             '<p>The post’s title is typed, so its hinge reads “and”. The chart is a still the kit draws at 327 px and exports '
             'at twice the 728 px column. The safe areas mark Substack’s column and its 1:1 limit on an image.</p>')
    S.append(row(k.frame('A26', '1440-screen', 'The first window at 1440 px.'),))
    S.append(row(k.frame('A26', '390-screen', 'The first window at 390 px.'),
                 k.frame('A26', '390-chart', 'The chart block at 390 px.'),
                 k.frame('A26', '390-end', 'The end at 390 px, with the dated step and its one button.')))
    S.append(row(k.frame('A26', '1440-chart', 'The chart block at 1440 px.'),
                 k.still('20261128_Substack-Post-Chart-S28-1456x1309.png',
                         'Chart S28 as the still in the post: the chart kit’s own drawing with its source line inside the picture.',
                         'S28’s still at 728 px, the width Substack draws it at 1440 px.')))
    S.append('<h3>A27, the share image</h3><p>Every word and mark sits inside the centered 630 px square that each of '
             'Substack’s crops keeps.</p>')
    S.append(row(k.export('A27', '1200', 'The file. The safe areas show the landscape, square, thumbnail and portrait crops.')))
    S.append(row(k.frame('A27', 'crops', 'The square and landscape crops at the sizes the studio estimates for Substack’s lists.')))
    S.append('<h3>A28, the welcome page and the two welcome emails</h3><p>Your answer DR-342 set free subscriptions only, so '
             'chapter 22 writes the free and imported welcome emails and names the paid and founding emails as not used.</p>')
    fn = '20261128_Substack-Welcome-Image-1360x630.png'
    S.append(row(k.still(fn, 'Substack’s welcome image: the Oath & Action wordmark, L1, centered on a wide Charcoal band.',
                         'The welcome image, drawn 680 by 315 px at 1440.')))
    S.append(row(k.frame('A28', '1440', 'The welcome page at 1440 px.')))
    S.append(row(k.frame('A28', '390', 'At 390 px.'),
                 k.frame('A28', 'free-375', 'The free welcome email at 375 px.'),
                 k.frame('A28', 'imported-375', 'The imported welcome email at 375 px.')))
    S.append(row(k.frame('A28', 'free-600', 'The free welcome email at 600 px.'),
                 k.frame('A28', 'imported-600', 'The imported welcome email at 600 px.')))
    html_b = (EXP / '20261128_Email-Working-Issue.html').stat().st_size
    txt_b = (EXP / '20261128_Email-Working-Issue.txt').stat().st_size
    S.append('<h3>A29, the working email</h3>'
             f'<p>One HTML file built for mail apps, {n(html_b)} bytes, well under the 102 KB at which Substack reports Gmail '
             f'clips a message, with a plain-text part of {n(txt_b)} bytes beside it. Its lead story carries chart S29, '
             'newspaper publishers’ paid employees from 1998 to 2023; its last story is the FDA comment step that closes '
             'January 19, 2027. The sender’s name, postal address and merge fields print as labeled Illustrative slots, as your '
             'answer DR-343 set for a sender-neutral email. The safe areas mark the 600 px body, the content column and a phone’s '
             'first screen.</p>')
    S.append(row(k.export('A29', '600-light', 'At 600 px, light.', label=['Export', '600 px', 'Light']),
                 k.export('A29', '600-dark', 'At 600 px in its dark treatment.', label=['Export', '600 px', 'Dark'])))
    S.append(row(k.export('A29', '600-images-off', 'At 600 px with every image refused: each alt stands where its image stood.', label=['Export', '600 px', 'Images off'])))
    S.append(row(k.export('A29', '375-light', 'At 375 px, light.', label=['Export', '375 px', 'Light']),
                 k.export('A29', '375-dark', 'At 375 px, dark.', label=['Export', '375 px', 'Dark']),
                 k.export('A29', '375-images-off', 'At 375 px, images off.', label=['Export', '375 px', 'Images off'])))
    S.append(row(k.frame('A29', '375-light-screen', 'The first screen on a 375 by 667 px phone.'),
                 k.frame('A29', '375-end', 'The end at 375 px.'),
                 k.frame('A29', 'plain-text', 'The plain-text part as a mail app shows it.')))
    S.append('<p>The email’s images, each drawn at half its pixels in the email, with a Charcoal twin for the dark treatment:</p>')
    S.append(row(k.still('20261128_Email-Chart-S29-1104x1624.png', 'Chart S29 as the email’s still on Newsprint, with its source line inside the picture.', 'S29 on Newsprint.'),
                 k.still('20261128_Email-Chart-S29-Charcoal-1104x1624.png', 'Chart S29 as the email’s still on Charcoal, for the dark treatment.', 'S29’s Charcoal twin.')))
    S.append(row(k.still('20261128_Email-Masthead-L3-564x96.png', 'The email’s masthead image: L3 on Charcoal.', 'The masthead, L3.'),
                 k.still('20261128_Email-Footer-Lockmark-48x48.png', 'The footer’s lockmark on Newsprint.', 'The lockmark.'),
                 k.still('20261128_Email-Footer-Lockmark-Charcoal-48x48.png', 'The footer’s lockmark on Charcoal.', 'Its twin.'),
                 k.still('20261128_Email-Hinge-Divider-B-96x48.png', 'The hinge divider’s ampersand B on Newsprint.', 'The divider’s B.'),
                 k.still('20261128_Email-Hinge-Divider-B-Charcoal-96x48.png', 'The hinge divider’s ampersand B on Charcoal.', 'Its twin.')))
    S.append('</section>')
    return ''.join(S)


def details(summary, body):
    return f'<details class="more"><summary>{e(summary)}</summary>{body}</details>'


def sec_ch23(k):
    S = ['<section id="ch23"><h2>Chapter 23’s X, Threads and Instagram, at true size</h2>',
         '<p>X and Instagram refused a capture without a login, so their profiles are the studio’s drawings from estimated '
         'sizes, labeled so; Threads’ profile was measured. YouTube, TikTok, LinkedIn and the video frames come in chat 14. '
         'Handles and addresses print as labeled Illustrative slots, and no platform mark is drawn.</p>']
    S.append('<h3>A30, X’s header and profile</h3><p>The tagline sits at the right in two lines, clear of the 60 px bands '
             'X may crop and of the avatar’s footprint at the lower left.</p>')
    S.append(row(k.export('A30', 'header', 'The header file. The safe areas show X’s crop bands and the avatar’s footprint.')))
    S.append(row(k.frame('A30', 'profile-1440', 'The profile at a 1440 px window.'),
                 k.frame('A30', 'profile-390', 'At 390 px.')))
    S.append('<h3>A31, the profile on Threads</h3>')
    S.append(row(k.frame('A31', 'profile-1440', 'At a 1440 px window, measured.'),
                 k.frame('A31', 'profile-390', 'At 390 px.')))
    S.append('<h3>A32, the profile on Instagram</h3><p>The grid holds four posts, each cut to its centered 3:4.</p>')
    S.append(row(k.frame('A32', 'profile-1440', 'At a 1440 px window.'),
                 k.frame('A32', 'profile-390', 'At 390 px.')))
    S.append('<h3>A33, the one-figure cards on X and Threads</h3><p>A01’s layout with chapter 23’s words: chart S17’s count '
             'of public laws by Congress on X, and chart S84’s state minimum wages on Threads. Each band prints the short '
             'source line, and the full line goes in the alt.</p>')
    S.append(row(k.export('A33', 'x', 'X’s card, 4:5. The safe areas show A01’s 3:4 box and its margins.'),))
    S.append(row(k.export('A33', 'threads', 'Threads’ card.'),))
    S.append(row(k.frame('A33', 'x-feed', 'The laws card in X’s feed at 390 px.'),
                 k.frame('A33', 'threads-feed', 'The minimum wage card in Threads’ feed at 390 px.')))
    S.append('<h3>A34, chart S95 on Instagram</h3><p>State imprisonment rates at the end of 2023, the chart kit’s own card, '
             'placed and never redrawn. Instagram posts the portrait; the square stays in the guide as the kit’s second crop.</p>')
    S.append(row(k.export('A34', 'portrait', 'The portrait, 1,080 by 1,350 px. The safe areas show the profile grid’s 3:4 cut.'),))
    S.append(row(k.export('A34', 'square', 'The square.'), k.frame('A34', 'feed', 'The card in Instagram’s feed at 390 px.')))
    S.append('<h3>A35, the TAKE IT DOWN Act’s record as six slides and four squares</h3><p>Chart S62’s record: the six '
             'slides for Instagram and Threads, and X’s four squares from the same words. Every tracker shows the record’s '
             'end, steps 2 and 3 struck, since the hearing and the committee vote never happened.</p>')
    S.append(row(k.export('A35', 'slide-1', 'Slide 1 of 6. The safe areas show the grid’s 3:4 cut, the margins and the band.'),))
    S.append(details('Slides 2 to 6 at true size', ''.join(row(k.export('A35', f'slide-{i}', f'Slide {i} of 6.')) for i in range(2, 7))))
    S.append(row(k.export('A35', 'x-1', 'X’s square 1 of 4. The safe areas show the centered 2:1 band a grid may keep.'),
                 k.frame('A35', 'x-grid', 'The four squares as X’s two by two grid, each cut to its band, the studio’s assumption.')))
    S.append(details('Squares 2 to 4 at true size', ''.join(row(k.export('A35', f'x-{i}', f'X’s square {i} of 4.')) for i in range(2, 5))))
    S.append('<h3>A36, the Instagram story</h3><p>A story takes no alt text and no caption, so it carries only words its S95 '
             'post also carries, with the source line inside the safe box.</p>')
    S.append(row(k.export('A36', 'story', 'The story, 1,080 by 1,920 px. The safe areas show the top, bottom and side zones Instagram keeps clear.'),))
    S.append('<h3>A37, the link cards on X and Threads</h3><p>A post linking to our chart page on business applications, '
             'chart S24’s page, whose card carries no figure.</p>')
    S.append(row(k.frame('A37', 'x-card', 'X’s large card, cut to 2:1.'),
                 k.frame('A37', 'threads-card', 'Threads’ link preview, whole.')))
    S.append('</section>')
    return ''.join(S)


# ================================================================ section 5: what the studio checked

TESTED = [
    ('Engineer M, the weight',
     ['No script on the page reads a plate’s own style, checked in Chromium while every script ran: 0 reads.',
      'C1 proved on one copy of the tree, built with it and without it: 2,368 of 2,368 captures identical at 1440 and 390 px; 14 of 14 PNGs the same when decoded; the document the same, character for character, with scripts off.',
      'The build’s self-tests: 42 of 42 scenarios and 421 of 421 expectations; C1’s own six cases.']),
    ('Engineer A, board 1’s items',
     ['The keyline against board 1’s own sketch: 0 pixels differ at device scales 1 and 2, on Rule 04.3’s plate and the link card; A01’s changed pixels all inside B.',
      'Chapter 15’s seven drawings on Newsprint before and after the case change: 0 pixels differ at device scales 1 and 2.',
      'The masthead: the open menu’s gap measured 0 px before and 4 px after, and the capture equals board 1’s proposal pixel for pixel; focus lands on the current part.',
      'Every export of chapters 16, 20 and 21 before and after the rebuilds: 0 pixels differ except at the Act page’s new source line; the ten page plates at 1440 and 1024 px, 0 pixels differ after the phone layout.']),
    ('Engineer A2, the twelve headlines',
     ['240 comparisons of the twelve plates at 1440 and 390 px, at device scales 1 and 2: every changed pixel inside B; in the dark theme the editor’s eight plates show no edge and no change.',
      'Against board 1’s sketch applied to the same 31 headline B’s: 0 pixels differ in all 48 captures.']),
    ('The editor and editor 2, the words',
     ['Every word of chapters 22 and 23 checked by script: no em or en dash, filler, corporate verb, hedge, decision code, straight quote or exclamation mark in 15,837 words; the locked lines exact.',
      'Every post, bio and alt counted within its platform’s limit; every slide’s alt holds the words the slide prints.']),
    ('The research lead and research lead 2, the facts',
     ['Every Substack, X, Threads and Instagram page the specifications cite read again on November 25 and 28, with the time of each read; refusals recorded.',
      'Substack’s post column measured at 728 px at 1440 and 358 px at 390; Substack’s header, logo and welcome image measured on live Classic publications; Threads’ profile measured at both widths.',
      'The law on a commercial email’s postal address read from the statute and the regulation’s own text; NAICS 813410’s definition read from the Census Bureau’s two official files.']),
    ('The data visualization lead, the charts',
     ['Every chart and figure chapters 22 and 23 draw, signed off in seven batches on the exports’ pixels against its spec: S28, S29, S17, S84, S95, S62 and S24’s card.',
      'Each still the chart kit’s own drawing, equal element for element; S95’s two cards equal the chart kit’s own PNGs byte for byte; every figure read again from its data file.']),
    ('The design director and design director 2, the layout',
     ['Rule 05.1 measured on every new export, from 66.4 to 82.7 percent Newsprint, and on the email by section, which moved its footer to Newsprint.',
      'Both new generators run clean with their checks, and each page-words list read back byte for byte after the layout edits.']),
    ('Engineer S, the renderers',
     ['Every new view built with 0 faults in its renderer’s checks; 121 of 121 exports pass the dimensions check, and 13 of 13 and 16 of 16 views pass the export checks on their pixels.',
      'The email: no window wider than its document at 600 and 375 px, light, dark and with images refused; the smallest word 13 px; every link 44 px tall; every word of its frames within a quarter pixel of where Chromium draws the file.',
      'The strict build at 23:29 UTC: exit 0, 0 warnings.']),
]
NOT_TESTED = [
    'Real mail apps, a mail app’s own dark mode and image blocking, and Outlook: simulated in Chromium only, with no mail account here.',
    'Substack, X, Threads and Instagram with our files on them: every frame is the studio’s drawing from measures and estimates; no Substack account, so no test email and no upload.',
    'X’s and Instagram’s profiles as a reader meets them: both refused a capture without a login.',
    'A screen reader on the email, the plates, the frames’ alts and the switches; Windows forced colors; touch on a real phone.',
    'The guide at 360 and 320 px and at 200 percent zoom: the accessibility lead walked 1440 and 390 px.',
    'How Substack’s image server packs a PNG again, how Threads’ feed cuts a tall picture and whether Instagram’s grid cuts a square to 3:4.',
    'The guide check: the main session runs it.',
    'How the words read aloud to real readers; triplets and parallel runs were checked by reading, which no script can rule out.',
]


def sec_tested(caps, meta, kit, results, a11y):
    S = ['<section id="tested"><h2>What the studio checked, and what it did not</h2><div class="twocol"><div><h4>Checked</h4>']
    for who, items in TESTED:
        S.append(f'<p class="who">{e(who)}</p><ul class="plain">' + ''.join(f'<li>{e(x)}</li>' for x in items) + '</ul>')
    S.append('<p class="who">Accessibility lead 2, the checks on what is built</p>')
    if a11y:
        S.append('<ul class="plain">' + ''.join(f'<li>{e(x)}</li>' for x in a11y) + '</ul>')
    else:
        S.append(slot('The accessibility lead’s checks on chapters 22 and 23 as built: axe and a walk of the email at 600 and '
                      '375 px with images off, contrast on every new export, and chapter 19’s map. They began at 23:31 UTC; '
                      'the main session fills this list when they land.'))
    S.append('<p class="who">The board builder, this board</p><ul class="plain">' + ''.join(f'<li>{x}</li>' for x in board_tested(meta, kit, results)) + '</ul>')
    S.append('<p class="who">Found while building this board, passed to the main session</p><ul class="plain">' + ''.join(f'<li>{e(x)}</li>' for x in FOUND) + '</ul>')
    S.append('</div><div><h4>Not checked</h4><ul class="plain">' + ''.join(f'<li>{e(x)}</li>' for x in NOT_TESTED) + '</ul></div></div></section>')
    return ''.join(S)


def board_tested(meta, kit, results):
    out = [e(f'Two strict builds of today’s tree, {AFTER_BUILT} for the pictures and {BUILT} for section 2: each exit 0, 0 '
             'warnings; split chapter by chapter, they differ only in chapters 19 and 22 and the build date.')]
    near = {f: st for f, st in kit.checks.items() if st.get('same_size')}
    exact = [f for f, st in near.items() if st['changed'] == 0]
    mail = [st for f, st in near.items() if 'Email-Working' in f]
    small = [st for f, st in near.items() if st['changed'] and 'Email-Working' not in f]
    if near:
        out.append(e(f'Each export beside its frame drawn alone with the safe areas off: {num(len(exact))} of {num(len(near))} match '
                     f'pixel for pixel; {num(len(small))} more differ in {n(max((st["changed"] for st in small), default=0))} pixels '
                     f'or fewer; the email’s {num(len(mail))} differ at the edges of words, a mean of '
                     f'{max((st.get("mean", 0) for st in mail), default=0):.1f} levels in 255 at most, since its frames redraw the '
                     'file’s own structure. So the switch lays each safe-area view over its export in place.'))
    same = [k for k, st in results.items() if k.startswith('same-') and st.get('changed') == 0]
    out.append(e(f'The fifteen plates where no pixel should move, captured from version 16 and today’s build at twice their '
                 f'size, each lifted to the same whole pixel in both pages: {num(len(same))} of 15 match pixel for pixel.'))
    out.append(e('Every picture looked at before it was placed; the page’s words checked by script for em and en dashes, '
                 'filler words, gendered pronouns and codes printed without their words; the page at 390 and 1440 px in one '
                 'browser for sideways scroll and broken pictures.'))
    return out


FOUND = [
    'In A28’s welcome-email frames at 375 px, and in the imported one at 600 px, the label “Substack’s standard ground” prints over the email’s last words.',
    'Slide 5 of the carousel and X’s square 4 of 4 break “Public Law 119-12” after its hyphen.',
    'The ampersand in the email’s divider PNG, and in its Charcoal twin, touches the file’s top and bottom edges, where its bowls look cut flat; worth a check at eight times.',
    'In A22’s Threads sizes frame, the last line of each label sits on the frame’s bottom edge.',
]
A11Y = [
    'The working email in 24 cases: 600, 375 and 320 px, light and dark, images on and off, a 300 px window, two fallback faces with wider spacing, its style block stripped, and a mail app’s repaint simulated. axe found 0 violations in every case; nothing ran wider than its window; the smallest word was 13 px and every link 44 px tall or more.',
    'With every image refused, the email’s visible text equals its text with images on, 2,990 characters; the plain-text part holds 502 of the HTML’s 503 words, in the same order.',
    'Contrast on the pixels of 26 new export views: 0 failures. The lowest pair is the ask’s white on Pillar Red, 4.17 to 1, at 19 px bold.',
    'Ampersand B’s keyline on Newsprint in five exports: no red pixel touches Newsprint, and the edge reads 13.29 to 1.',
    'Chapters 22 and 23 in the guide at 1440 and 390 px: axe found 0 faults in chapter 23 and three color-contrast faults in chapter 22, all in Rule 22.1’s failure plate. A keyboard walk reached every control with its focus ring showing, and the switch, tried on two plates, lit only its own row.',
    'Chapter 19’s map of the accessibility criteria gained chapters 22 and 23’s rules in fourteen rows.',
    'Ten findings in other owners’ files, ranked. The main session has since drawn Rule 22.1’s failure plate as a picture, the first of them.',
]


# ================================================================ section 6: board 2

BOARD2 = [
    ('RL13b2-4, the wordmark upload test',
     'Substack’s uploader sits behind a login, so whether our 3,180 by 288 px wordmark file is stored whole, cut or refused '
     'is unseen. The research lead uploads it once Oath & Action’s publication exists and captures the header at 1440 and 390 px.'),
    ('ED2-NF4, how often the welcome emails say an issue comes',
     'The welcome emails print no publishing cadence, since none is set. The line goes after the pillars once you name one.'),
    ('DD2-NF1, the Substack post’s share of Newsprint',
     'Substack lays a post in a 728 px column on its own ground, so at 1440 px the first screen runs past Rule 05.1’s 85 percent '
     'Newsprint, and Substack offers no dark part to add above the first image. Two ways come to board 2: a commissioned '
     'photograph at the top of the post, or a reading of Rule 05.1 that counts a platform’s own layout as information.'),
    ('DD2-NF4, Instagram’s 3:4 posts beside our 4:5',
     'Instagram now takes 1,080 by 1,440 px posts, which its grid’s 3:4 cell would show whole. Our cards are 4:5, as A01’s '
     'layout and S95’s crops were approved. The studio weighs a 3:4 card in chat 14.'),
    ('DL13b-NF1, DR-268’s vertical frame of S95',
     'DR-268 held a 1,080 by 1,920 px frame of S95’s card for chapter 23. The chart kit draws two crops, and the story '
     'carries S95’s figures without its chart. A third crop changes an approved chart, so it waits for your word by name.'),
]


def sec_board2():
    S = ['<section id="board2"><h2>Coming to Phase 4 board 2</h2><p>Listed here so nothing is lost. Board 2 asks about each, '
         'with the studio’s recommendation, after chat 14’s review and scores.</p><ul class="b2">']
    for head, body in BOARD2:
        S.append(f'<li><p class="b2h">{e(head)}</p><p>{e(body)}</p></li>')
    S.append('</ul></section>')
    return ''.join(S)


# ================================================================ the page

def tokens():
    css = (ROOT / 'work/build/tokens/tokens.css').read_text()

    def tok(name):
        m = re.search(r'--' + re.escape(name) + r':\s*(#[0-9A-Fa-f]{6})', css)
        if not m:
            sys.exit(f'token --{name} not found in tokens.css')
        return m.group(1)
    return {'newsprint': tok('oa-color-palette-newsprint'), 'charcoal': tok('oa-color-palette-charcoal'),
            'red': tok('oa-color-palette-pillar-red'), 'stone': tok('oa-color-palette-stone'),
            'verdigris': tok('oa-color-palette-verdigris'), 'deep_stone': tok('oa-color-derived-deep-stone'),
            'dim_newsprint': tok('oa-color-derived-dim-newsprint'), 'prussian_n56': tok('oa-color-tint-prussian-n56'),
            'tint_white': tok('oa-color-tint-white-n55')}


BUILT = ''
AFTER_BUILT = ''
MONTHS = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December']


def when(stamp):
    """H05: a build time with its date in words, as 'November 28, 2026, 23:35 UTC'."""
    y, m, d = stamp[:10].split('-')
    return f'{MONTHS[int(m) - 1]} {int(d)}, {y}, {stamp[11:16]} UTC'


def page(body, rep):
    css = CSS
    for k, v in tokens().items():
        css = css.replace('{' + k + '}', v)
    # The Artifact publish wraps the file in its own document skeleton (doctype, charset, viewport), so the file starts
    # with its title, the viewport-fit promise its max() side gutters keep, the font link and the style
    return ('<title>Chat 13b Progress</title>\n<meta name="claude:viewport-fit-sides" content="cover">\n'
            '<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>\n'
            '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700&family=Inter+Tight:wght@700;800&display=swap">\n'
            f'<style>{css}</style>\n<div class="wrap" lang="en">'
            '<header class="mast"><span class="word" role="img" aria-label="Oath &amp; Action">OATH<span class="amp">&amp;</span>ACTION</span>'
            '<span class="kick">Edition 06 · Phase 4 · Chat 13b · November 28, 2026</span></header><main>'
            '<h1>Chat 13b: board 1’s answers in the guide, and chapters 22 and 23 drawn</h1>'
            '<p class="lede">Your board 1 answers are in the guide, and chapter 22 (Substack and the working email) and '
            'chapter 23’s first three channels, X, Threads and Instagram, are on the page. Nothing here asks you for a '
            'decision. The review, the scores and the questions come on Phase 4 board 2.</p>'
            '<nav class="toc" aria-label="On this board"><ol>'
            '<li><a href="#answers">Board 1’s answers</a></li><li><a href="#weight">The page’s weight</a></li>'
            '<li><a href="#ch22">Chapter 22</a></li><li><a href="#ch23">Chapter 23</a></li>'
            '<li><a href="#tested">Checked and not checked</a></li><li><a href="#board2">Coming to board 2</a></li></ol></nav>'
            + body +
            f'</main><footer class="foot"><p>Built by <code>work/build/scripts/phase-4/chat_13b_progress_build.py</code> from the '
            f'kit’s exports, version 16, the board builder’s strict build of today’s tree ({n(rep["bytes"])} bytes, {e(BUILT)}) '
            'and the studio’s notes. Board builder’s notes: <code>work/handoffs/phase-4/20261128_Chat-13b-Board-Builder-Notes.md</code>.</p>'
            '</footer></div>\n')


# ================================================================ checks on the written page

BANNED = (r'\b(genuinely|really|truly|actually|simply|just|leverage[sd]?|underscores?|reflects?|very|extremely|'
          r'incredibly|seamless(ly)?|robust|delve|literally|definitely|totally|absolutely|basically|essentially)\b')
GENDERED = r'\b(he|she|him|his|her|hers|himself|herself)\b'
# every code a reader meets, with the words that must sit beside its first use on the page
CODE_RE = r'\b(DR-\d+|D4-\d+|AL-\d+|DL13b-NF\d|DD2-NF\d|ED2-NF\d|RL13b2?-\d|E11b-\d|EA13b-\d|ED13b-\d|C1|A\d\d|S\d\d)\b'
CODE_WORDS = {}


def define_codes():
    for code, what, _, _ in ANSWERS:
        CODE_WORDS[code] = None   # each answer's row gives its words beside it
    CODE_WORDS.update({'DR-342': 'free and imported welcome emails', 'DR-343': 'sender-neutral email', 'DR-271': 'your rule on weight',
                       'DR-268': 'vertical frame of S95', 'C1': 'four steps',
                       'RL13b2-4': 'wordmark upload test', 'ED2-NF4': 'how often', 'DD2-NF1': 'share of Newsprint',
                       'DD2-NF4': 'Instagram’s 3:4', 'DL13b-NF1': 'vertical frame'})
    apps = {'A01': 'Instagram sample', 'A08': 'Act page', 'A22': 'logo and the avatar', 'A23': 'wordmark', 'A24': 'header cover',
            'A25': 'email banner', 'A26': 'a post with chart', 'A27': 'share image', 'A28': 'welcome page',
            'A29': 'working email', 'A30': 'X’s header', 'A31': 'profile on Threads', 'A32': 'profile on Instagram',
            'A33': 'one-figure cards', 'A34': 'chart S95', 'A35': 'record as six slides', 'A36': 'Instagram story',
            'A37': 'link cards'}
    charts = {'S66': 'steps a federal rule', 'S28': 'civic and social organizations', 'S29': 'newspaper publishers',
              'S17': 'public laws by Congress', 'S84': 'state minimum wages', 'S95': 'State imprisonment rates',
              'S62': 'record', 'S24': 'business applications'}
    CODE_WORDS.update(apps)
    CODE_WORDS.update(charts)


def visible_text(page_html):
    t = re.sub(r'<style.*?</style>', ' ', page_html, flags=re.S)
    t = re.sub(r'<code>.*?</code>', ' ', t, flags=re.S)
    alts = ' '.join(html.unescape(a) for a in re.findall(r'\balt="([^"]*)"', t))
    t = html.unescape(re.sub(r'<[^>]+>', ' ', t))
    return re.sub(r'\s+', ' ', t + ' ' + alts)


def check(page_html):
    problems = []
    if re.search(r'\{\{|\{[a-z_]+\}', re.sub(r'<style.*?</style>', '', page_html, flags=re.S)):
        problems.append('an unfilled placeholder is on the page')
    if '—' in page_html or '–' in page_html:
        problems.append('an em or en dash is on the page')
    text = visible_text(page_html)
    bad = re.findall(BANNED, text, re.I)
    if bad:
        problems.append(f'filler or corporate words: {sorted(set(b[0] if isinstance(b, tuple) else b for b in bad))}')
    g = re.findall(GENDERED, text, re.I)
    if g:
        problems.append(f'gendered pronouns: {sorted(set(g))}')
    for code in sorted(set(re.findall(CODE_RE, text))):
        if code not in CODE_WORDS:
            problems.append(f'a code with no words on record: {code}')
            continue
        words = CODE_WORDS[code]
        if words:
            i = text.find(code)
            window = text[max(0, i - 160): i + 220]
            if words.lower() not in window.lower():
                problems.append(f'{code} first appears without its words ("{words}")')
    for m in re.finditer(r'<img\b[^>]*>', page_html):
        if not re.search(r'\balt="[^"]{12,}"', m.group(0)):
            problems.append(f'an image without real alt text: {m.group(0)[:160]}')
    refs = set(re.findall(r'(?:src|href)="img/([^"]+)"', page_html))
    files = {p.name for p in IMG.iterdir()}
    missing, unused = refs - files, files - refs
    if missing:
        problems.append(f'pictures referenced but not written: {sorted(missing)[:5]}')
    for f in unused:
        (IMG / f).unlink()
    straight = re.findall(r"[A-Za-z]'[A-Za-z]", text)
    if straight:
        problems.append(f'a straight apostrophe in the text: {straight[:5]}')
    return problems


CSS = r'''
:root {
  --ground: {newsprint};   /* oa.color.palette.newsprint */
  --ink: {charcoal};       /* oa.color.palette.charcoal */
  --quiet: {deep_stone};   /* oa.color.derived.deep-stone */
  --rule: {stone};         /* oa.color.palette.stone */
  --red: {red};            /* oa.color.palette.pillar-red: the wordmark's ampersand only */
  --card: {tint_white};    /* oa.color.tint.white-n55 */
  --focus: {verdigris};    /* oa.color.palette.verdigris */
  --display: "Inter Tight", "Inter", system-ui, sans-serif;
  --text: "Inter", system-ui, -apple-system, "Segoe UI", sans-serif;
}
@media (prefers-color-scheme: dark) { :root:not([data-theme="light"]) {
  --ground: {charcoal}; --ink: {newsprint}; --quiet: {dim_newsprint}; --rule: {prussian_n56}; --card: #1E1F21;
  --focus: #7FB3A9; color-scheme: dark } }
:root[data-theme="dark"] {
  --ground: {charcoal}; --ink: {newsprint}; --quiet: {dim_newsprint}; --rule: {prussian_n56}; --card: #1E1F21;
  --focus: #7FB3A9; color-scheme: dark }
* { box-sizing: border-box }
html { -webkit-text-size-adjust: 100% }
body { margin: 0; background: var(--ground); color: var(--ink); font: 400 16px/1.55 var(--text); overflow-wrap: break-word }
.wrap { max-width: 1504px; margin: 0 auto; padding-block: 32px 80px; padding-left: max(16px, env(safe-area-inset-left, 0px)); padding-right: max(16px, env(safe-area-inset-right, 0px)) }
a { color: inherit; text-underline-offset: 3px }
a:focus-visible, summary:focus-visible, input:focus-visible { outline: 3px solid var(--focus); outline-offset: 3px }
.mast { display: flex; flex-wrap: wrap; align-items: baseline; justify-content: space-between; gap: 8px 24px; border-bottom: 1px solid var(--rule); padding-bottom: 12px }
.word { font: 800 22px/1 var(--display); letter-spacing: -0.01em }
.word .amp { color: var(--red) }
.kick { font: 700 13px/1.3 var(--text); letter-spacing: 0.06em; text-transform: uppercase; color: var(--quiet) }
h1 { font: 800 clamp(34px, 6vw, 58px)/1.04 var(--display); letter-spacing: -0.02em; margin: 32px 0 16px; text-wrap: balance; max-width: 24ch }
h2 { font: 800 clamp(26px, 3.6vw, 36px)/1.1 var(--display); letter-spacing: -0.015em; margin: 72px 0 12px; padding-top: 16px; border-top: 3px solid var(--ink); text-wrap: balance }
h3 { font: 800 clamp(20px, 2.2vw, 24px)/1.2 var(--display); letter-spacing: -0.01em; margin: 48px 0 8px; text-wrap: balance }
h4 { font: 700 13px/1.3 var(--text); letter-spacing: 0.06em; text-transform: uppercase; color: var(--quiet); margin: 24px 0 8px }
p { margin: 0 0 12px; max-width: 46rem }
.lede { font-size: 19px; line-height: 1.5 }
.note { font-size: 14px; color: var(--quiet) }
code { font: 400 0.9em/1.4 ui-monospace, "SF Mono", Menlo, Consolas, monospace; overflow-wrap: anywhere }
nav.toc ol { list-style: none; padding: 0; margin: 16px 0 0; display: flex; flex-wrap: wrap; gap: 8px 20px; font-size: 15px }
figure { margin: 0; min-width: 0 }
.pic { flex: 0 1 auto; width: max(var(--w), min(240px, 100%)); max-width: 100% }
.pic img { display: block; width: 100%; height: auto; border: 1px solid var(--rule); background: #DCD9D2 }
.pic .imglink, .pic .swbox, .pic > img { width: var(--w); max-width: 100% }
.pic img.px { image-rendering: pixelated }
.pic .imglink { display: block }
.swbox { position: relative }
.swbox .ov { position: absolute; inset: 0; visibility: hidden; pointer-events: none }
.sw:has(.swl input:checked) .swbox .ov { visibility: visible }
.swl { display: inline-flex; align-items: center; gap: 8px; min-height: 24px; margin-top: 8px; font: 600 14px/1.3 var(--text); cursor: pointer }
.swl input { width: 18px; height: 18px; margin: 0; accent-color: var(--ink) }
figcaption { font-size: 14px; color: var(--quiet); margin-top: 8px; max-width: 46rem }
.label { display: inline-block; font: 700 12px/1 var(--text); letter-spacing: 0.06em; text-transform: uppercase; border: 1px solid currentColor; padding: 3px 6px; margin: 0 6px 4px 0; color: var(--ink) }
.cmp { display: flex; flex-wrap: wrap; gap: 28px 32px; align-items: flex-start; margin: 20px 0 8px }
.facts { display: grid; grid-template-columns: repeat(auto-fit, minmax(min(220px, 100%), 1fr)); gap: 16px; margin: 20px 0 }
.fact { border-top: 3px solid var(--ink); padding-top: 10px; min-width: 0 }
.fact b { display: block; font: 800 30px/1.05 var(--display); font-variant-numeric: tabular-nums }
.fact span { font-size: 14px; color: var(--quiet) }
.slot { border: 2px dashed var(--rule); padding: 16px 20px; margin: 16px 0; max-width: 46rem }
.slot .slot-k { font: 700 13px/1.3 var(--text); letter-spacing: 0.06em; text-transform: uppercase; color: var(--quiet); margin-bottom: 6px }
.slot p:last-child { margin: 0 }
.twocol { display: grid; grid-template-columns: repeat(auto-fit, minmax(min(320px, 100%), 1fr)); gap: 8px 48px }
.who { font-weight: 700; margin: 16px 0 4px }
table { border-collapse: collapse; width: 100%; font-size: 15px; margin: 8px 0 16px }
table.narrow { max-width: 52rem }
th, td { text-align: left; padding: 8px 12px 8px 0; border-bottom: 1px solid color-mix(in srgb, var(--rule) 45%, transparent); vertical-align: top }
thead th { font: 700 12px/1.3 var(--text); letter-spacing: 0.06em; text-transform: uppercase; color: var(--quiet); border-bottom: 1px solid var(--rule) }
td.num, th.num { font-variant-numeric: tabular-nums; text-align: right; white-space: nowrap }
tbody th { font-weight: 700; white-space: nowrap }
@media (max-width: 760px) {
  table.stack, table.stack tbody, table.stack tr, table.stack th, table.stack td { display: block; width: 100% }
  table.stack thead { display: none }
  table.stack tr { padding: 10px 0; border-bottom: 1px solid var(--rule) }
  table.stack th, table.stack td { border: 0; padding: 2px 0 }
  table.stack td[data-k]::before { content: attr(data-k) ": "; font-weight: 700 }
  table.stack td.num { text-align: left; white-space: normal }
  table.stack th { white-space: normal }
}
@media (max-width: 480px) { table { font-size: 14px } th, td { padding-right: 8px } td.num, th.num { white-space: normal } }
.tablewrap { max-width: 100%; overflow-x: auto }
ul.plain { padding-left: 20px; margin: 0 0 12px } ul.plain li { margin-bottom: 6px; max-width: 44rem }
details.more { margin: 16px 0; border-top: 1px solid var(--rule); border-bottom: 1px solid var(--rule) }
details.more summary { cursor: pointer; padding: 12px 0; font-weight: 700; min-height: 24px }
ul.b2 { list-style: none; padding: 0; margin: 16px 0 0; display: grid; gap: 16px; max-width: 52rem }
ul.b2 li { background: var(--card); border-left: 3px solid var(--ink); padding: 16px 20px }
ul.b2 .b2h { font: 800 19px/1.3 var(--display); margin-bottom: 6px }
ul.b2 li p:last-child { margin: 0 }
.foot { margin-top: 72px; padding-top: 16px; border-top: 1px solid var(--rule); font-size: 14px; color: var(--quiet) }
'''


def main():
    global BUILT, AFTER_BUILT
    ap = argparse.ArgumentParser()
    ap.add_argument('--caps', default=str(SCRATCH / 'board-builder/caps'))
    ap.add_argument('--report', default=str(SCRATCH / 'board-builder/build2/guide-Build-Report.json'))
    ap.add_argument('--capture', action='store_true')
    ap.add_argument('--now', default=str(SCRATCH / 'board-builder/guide.html'))
    ap.add_argument('--review', default=str(SCRATCH / 'board-builder/review/review.html'))
    ap.add_argument('--only', default='')
    ap.add_argument('--a11y', default='')
    ap.add_argument('--after-report', default=str(SCRATCH / 'board-builder/guide-Build-Report.json'))
    args = ap.parse_args()
    if args.capture:
        return capture(args)
    rep = json.loads(Path(args.report).read_text())
    v16 = json.loads(V16_REPORT.read_text())
    if rep.get('warnings'):
        sys.exit('the report holds warnings: the board reads only a strict build that passed')
    BUILT = when(rep['built'])
    AFTER_BUILT = when(json.loads(Path(args.after_report).read_text())['built'])
    caps = Path(args.caps)
    meta = json.loads((caps / 'caps.json').read_text()) if (caps / 'caps.json').exists() else {}
    a11y = [x.strip() for x in Path(args.a11y).read_text().splitlines() if x.strip()] if args.a11y else A11Y
    if OUT.exists():
        shutil.rmtree(OUT)
    IMG.mkdir(parents=True)
    define_codes()
    results = {}
    kit = Kit(caps)
    body = (sec_answers(caps, meta, results) + sec_weight(rep, v16) + sec_ch22(kit, caps) + sec_ch23(kit)
            + sec_tested(caps, meta, kit, results, a11y) + sec_board2())
    out = page(body, rep)
    PAGE.write_text(out)
    problems = check(out)
    (caps / 'board-results.json').write_text(json.dumps({'pairs': results, 'exports': kit.checks}, indent=1, default=str))
    size = sum(p.stat().st_size for p in OUT.rglob('*') if p.is_file())
    print(f'wrote {PAGE} ({n(PAGE.stat().st_size)} bytes) and {len(list(IMG.iterdir()))} pictures, {n(size)} bytes in all')
    if problems:
        for p in problems:
            print('CHECK:', p)
        sys.exit(1)
    print('checks: no em or en dash, no filler word, no gendered pronoun, every code with its words, every picture present')


if __name__ == '__main__':
    main()
