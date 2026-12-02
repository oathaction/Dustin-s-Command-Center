"""Chat 14's progress board (DR-303's and DR-322's form, chat 13b's pattern): it asks Dustin nothing.

Four sections: the closing check's failures fixed (QC13b-1 to QC13b-6), each with what it was and what changed, true-size
pictures before and after, and the quick check's pass; chapter 23's new channels at true size (the video frames A38,
YouTube A39, TikTok A40, LinkedIn A41 with A33's post, A37's link card and A43's document, and A22's new avatar views),
each export beside its safe-area view behind the kit's switch; two drawings Phase 4 board 2 shows in chat 14b (DR-350's
two upright S04 frames, DR-351's S95 story crop beside today's story A36), for information only; and the page's weight,
read from a strict build's report.

Usage, from the project folder:
  python3 -I work/build/scripts/phase-4/chat_14_progress_build.py --capture [--before PAGE] [--now PAGE] [--review PAGE] [--only qc,frames,A39]
  python3 -I work/build/scripts/phase-4/chat_14_progress_build.py [--out DIR] [--report JSON] [--before-report JSON] [--draft]
  python3 -I work/build/scripts/phase-4/chat_14_progress_build.py --verify [--out DIR]

The first form captures pictures in one browser, one tab at a time, and runs only when the chat's browser gate prints
"OK to open one" (run the gate in its own command first, and wait on WAIT). --before is a strict build of commit 3512bba2,
the tree as chat 13b closed it (git archive into scratch, work/extract linked in); --now is the board builder's strict
build of today's tree; --review is a page built with --chapters over chapters 14, 22 and 23 (chapter 14 brings the chart
kit's style), whose Google Fonts link is replaced with the --now page's embedded faces before capture.

The second form writes 20261201_Chat-14-Progress.html and its img/ folder (lossless WebP) into --out (the repository's
work/boards/phase-4/chat-14/ by default; it writes nothing else there and removes only its own img/ folder). It reads
the captures, the exports dated 20261201 in work/build/exports/phase-4/ and their manifest, the kit's plates for each
view's size, alt and legend, A43's PDF (each page rendered at 1,080 by 1,350 px by pdftoppm into the captures folder),
DR-351's proposal files, the quick check's results kept in chat-14, and two strict build reports: --report (today) for
every byte figure and --before-report (commit 3512bba2). A report with warnings stops the build unless --draft, which
prints a draft banner on the page. It never runs a generator. It exits 1, naming each fault, on an em or en dash, a
filler or corporate word, a gendered pronoun, a question or a request for a decision in the board's own words, a
straight apostrophe, an unfilled placeholder, an image without real alt text, a missing picture, or a code whose words
do not sit beside its first use.

The third form wraps the page as the Artifact publish does (doctype, charset, viewport with viewport-fit=cover, the
small reset) in scratch, and checks it in one browser at 1440 px light, 390 px light and 390 px dark, with every details
open, every switch on and every picture loaded: sideways scroll, broken pictures, each safe-area view's box against its
picture's, the faces loaded. It runs only after the gate's "OK to open one".

Pictures: before and after at device scale 2, shown at CSS size; an export at its own pixels (the 4K thumbnail at half,
the Shorts cover at a quarter), with its safe areas captured at device scale 1 on the export's own grid as a transparent
layer laid over it; A38's safe-area views are the kit's own twins; a frame with no export at device scale 2.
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
OUT_DEFAULT = ROOT / 'work/boards/phase-4/chat-14'
PAGE_NAME = '20261201_Chat-14-Progress.html'
EXP = ROOT / 'work/build/exports/phase-4'
MANIFEST = EXP / '20261121_Phase-4-Exports-Manifest.json'
PLATES = ROOT / 'work/build/app-kit/plates'
QC = ROOT / 'work/boards/phase-4/chat-14/20261201_Quick-Check-Results-QC13b-Fixes.json'
QC_REPORT = ROOT / 'work/boards/phase-4/chat-14/20261201_Build-Report-QC13b-Fixes.json'
QC_COMMIT = 'f4bd55e6'      # D4-739: the clean worktree the quick check's page was built from
BEFORE_COMMIT = '3512bba2'  # chat 13b's close (handoff V37)
PROPOSAL = ROOT / 'work/boards/phase-4/chat-14/dr-351-proposal'
SCRATCH = Path('/tmp/claude-0/-home-user-Dustin-s-Command-Center/3e13566b-d36f-51c2-b4d8-79d03d8d1293/scratchpad/c14')
BB = SCRATCH / 'board-builder'
GATE = SCRATCH / 'browsers.sh'
DAY = '20261201'
# The guide check's self-test after Engineer Q's step 2 (Engineer Q's notes, "Tested": selftest2.json, 20:51 to 21:09 UTC)
SELF_TEST = {'caught': 176, 'planted': 176, 'left': 72, 'allowed': 72, 'new': 26}

# Each approved Phase 4 chapter's section on the page, from its anchor to the next section's
CHAPTER_SPAN = {'16': ('photography', 'part-behavior'), '20': ('web', 'atlas'), '21': ('atlas', 'newsletter-and-email')}

OUT = OUT_DEFAULT
IMG = OUT / 'img'
PAGE = OUT / PAGE_NAME

e = html.escape
WORDS = ['zero', 'one', 'two', 'three', 'four', 'five', 'six', 'seven', 'eight', 'nine']
MONTHS = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November',
          'December']


def n(v):
    return f'{v:,}'


def num(v):
    """H06: one to nine in words in prose."""
    return WORDS[v] if 0 <= v < 10 else n(v)


def grew(v):
    """A change in bytes in words: 'grew by 5,725 bytes' or 'shrank by 102 bytes'."""
    return f'grew by {n(v)} bytes' if v > 0 else f'shrank by {n(-v)} bytes'


def signed(v):
    """H07: a true minus sign."""
    return ('−' if v < 0 else '+') + n(abs(v))


def day(stamp):
    """H05: a date in words, as 'December 1, 2026'."""
    y, m, d = stamp[:10].split('-')
    return f'{MONTHS[int(m) - 1]} {int(d)}, {y}'


def when(stamp):
    """H05: a time with its date in words, as 'December 1, 2026, 22:04 UTC'."""
    y, m, d = stamp[:10].split('-')
    return f'{MONTHS[int(m) - 1]} {int(d)}, {y}, {stamp[11:16]} UTC'


# ================================================================ what the board captures

# Views laid over their exports: the safe areas captured alone, transparent, on the export's own grid (device scale 1)
OVER = {
    'A33': ['linkedin'],
    'A36': ['story'],
    'A39': ['banner', 'thumbnail', 'shorts-cover'],
    'A40': [f'photo-{i}' for i in range(1, 6)],
    'A41': ['company-cover', 'personal-cover'],
    'A43': [f'page-{i}' for i in range(1, 7)],
}
# Frames with no export, drawn alone at true size (device scale 2), with their safe areas where they have them
FRAMES = {
    'A22': ['youtube-sizes', 'tiktok-sizes', 'linkedin-sizes'],
    'A33': ['linkedin-feed'],
    'A37': ['linkedin-card'],
    'A39': ['banner-devices', 'channel-390', 'thumbnail-feed-360', 'shorts-cover-4x5'],
    'A40': ['profile-390', 'photo-2-app-390'],
    'A41': ['company-390', 'personal-390'],
}
EXPORTS = {
    'A33': {'linkedin': '20261201_LinkedIn-Post-House-Campaign-Money-1080x1350.png'},
    'A36': {'story': '20261128_Instagram-Story-Imprisonment-Rates-1080x1920.png'},
    'A39': {'banner': '20261201_YouTube-Banner-2560x1440.png',
            'channel-1440': '20261201_YouTube-Channel-Page-1440x763.png',
            'thumbnail': '20261201_YouTube-Thumbnail-Which-Age-Groups-3840x2160.png',
            'shorts-cover': '20261201_YouTube-Shorts-Cover-Which-Age-Groups-2160x3840.png'},
    'A40': {f'photo-{i}': f'20261201_TikTok-Photo-{i}-Of-5-Homeownership-Under-35-1080x1920.webp' for i in range(1, 6)},
    'A41': {'company-cover': '20261201_LinkedIn-Company-Cover-1512x256.png',
            'personal-cover': '20261201_LinkedIn-Personal-Cover-1584x396.png',
            'company-1440': '20261201_LinkedIn-Company-Page-1440x485.png',
            'personal-1440': '20261201_LinkedIn-Personal-Profile-1440x555.png'},
}
PDF = '20261201_LinkedIn-Document-Household-Income-By-Fifth-2025.pdf'
# A38's exports and the kit's own safe-area twins, by the plate's view key
A38 = {
    '1920-title': 'Video-Title-Frame-{}1920x1080',
    '1920-host': 'Video-Host-Frame-Name-Plate-{}1920x1080',
    '1920-s04': 'Video-Frame-S04-Title-Safe-Width-{}1920x1080',
    '1920-end': 'Video-End-Frame-{}1920x1080',
    '1080-title': 'Video-Title-Frame-{}1080x1920',
    '1080-host': 'Video-Host-Frame-Name-Plate-{}1080x1920',
    '1080-s04-whole': 'Video-Frame-S04-Vertical-Whole-Source-Line-{}1080x1920',
    '1080-end': 'Video-End-Frame-{}1080x1920',
    '1080-s04-short': 'Video-Frame-S04-Vertical-Short-Source-Line-{}1080x1920',
}

# Before (commit 3512bba2) and after (today), at device scale 2: key, picture name, alt, caption
PAIRS = {
    'ov390': ('QC13b-1-Rule-22-7-Overlay-390',
              'Rule 22.7’s first row on a 390 px phone: the share image with its four crops drawn over it, the safe-area switch on'),
    'ov1440': ('QC13b-1-Rule-23-9-Overlay-1440',
               'Rule 23.9’s first row at 1440 px: chart S95’s portrait and square cards two to a row, the safe-area switch on'),
    't234': ('QC13b-2-Rule-23-4-Avatar-Row', 'Rule 23.4’s specification row for the avatar’s box on X’s header'),
    't23i': ('QC13b-2-Chapter-23-Opening-Words', 'The paragraph of chapter 23’s opening words that says how we label a measure'),
}
SAME = {
    'same-s23-2f': 'Rule 23.2’s failure plate, whose source line now sits inside its Charcoal band',
    'same-a30h': 'X’s header in Rule 23.4’s plate with the switch off, whose tagline gained its space and whose hatch id changed',
}


def frames_wanted():
    """Every frame the board captures from the kit's plates, with its mode and device scale."""
    out = []
    for app in sorted(set(OVER) | set(FRAMES)):
        d = json.loads((PLATES / f'{app.lower()}.json').read_text())
        views = {v['key']: v for v in d['views']}
        for key in OVER.get(app, []):
            v = views[key]
            out.append({'app': app, 'key': key, 'w': v['w'], 'h': v['h'], 'dpr': 1, 'mode': 'ov',
                        'safe': 'oa-app-safe' in v['html'], 'html': v['html']})
        for key in FRAMES.get(app, []):
            v = views[key]
            out.append({'app': app, 'key': key, 'w': v['w'], 'h': v['h'], 'dpr': 2, 'mode': 'fr',
                        'safe': 'oa-app-safe' in v['html'], 'html': v['html']})
    return out


# ================================================================ capture

def stages_1620(page_path):
    """Every plate placed in chapters 16 and 20 of a built page, in page order."""
    t = Path(page_path).read_text(encoding='utf-8')
    out = []
    for c in ('16', '20'):
        a, b = CHAPTER_SPAN[c]
        i = re.search(r'<section[^>]*id="' + a + r'"', t).start()
        j = re.search(r'<section[^>]*id="' + b + r'"', t).start()
        out += re.findall(r'<div class="plate-stage[^"]*" data-specimen="([^"]+)"', t[i:j])
    return out


def gate_ok():
    words = subprocess.run(['bash', str(GATE)], capture_output=True, text=True).stdout.strip()
    print('browsers.sh:', words)
    return 'OK to open one' in words


def capture(args):
    if not gate_ok():
        sys.exit('the browser gate says wait; run it again later')
    caps = Path(args.caps)
    caps.mkdir(parents=True, exist_ok=True)
    now = Path(args.now).read_text(encoding='utf-8')
    m = re.search(r'<style id="oa-fonts">.*?</style>', now, re.S)
    if not m:
        sys.exit('the --now page carries no embedded faces')
    rev = Path(args.review).read_text(encoding='utf-8')
    head, rest = rev.split('</head>', 1)
    head2 = re.sub(r'<link rel="preconnect" href="https://fonts.googleapis.com">.*?display=swap">', lambda _: m.group(0), head,
                   flags=re.S)
    if head2 == head:
        sys.exit('the review page has no Google Fonts link to replace')
    review = caps / 'review-fonts.html'
    review.write_text(head2 + '</head>' + rest, encoding='utf-8')
    js = caps / 'c14_capture.js'
    js.write_text(CAPTURE_JS)
    cfg = {'out': str(caps), 'before': args.before, 'after': args.now, 'review': str(review), 'frames': frames_wanted(),
           'same1620': stages_1620(args.now)}
    if stages_1620(args.before) != cfg['same1620']:
        sys.exit('chapters 16 and 20 place different plates in the two pages')
    if args.only:
        cfg['only'] = args.only.split(',')
    cf = caps / 'c14_capture.json'
    cf.write_text(json.dumps(cfg))
    tmp = BB / 'tmp'
    tmp.mkdir(parents=True, exist_ok=True)
    r = subprocess.run(['node', str(js), str(cf)], cwd=ROOT / 'work/build', env=dict(os.environ, TMPDIR=str(tmp)))
    sys.exit(r.returncode)


CAPTURE_JS = r'''// Chat 14's progress board: the browser captures. Written by chat_14_progress_build.py --capture and run from
// work/build (playwright resolves there). Reads a JSON of inputs (argv[2]); writes PNGs and caps.json into its out folder.
// One browser, one tab at a time; every page is a strict build or the review page; nothing is edited but the browser's
// copy (the plates' switches and the frames' holder).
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

// A capture by boxes: the viewport grows to hold a tall box, the page scrolls the box into view, and the clip comes
// from the viewport (no full-page capture of a 14 MB page).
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

// Pages built from two trees place a plate at different fractions of a pixel, and a fraction changes how edges blend. So a
// stage is lifted out of the flow to the viewport's top left, a whole pixel in both pages, at its own width; it keeps its
// place in the document, so every scoped style still reaches it (chat 13b's method).
async function isolate(page, sel) {
  return page.evaluate((sel) => {
    document.querySelectorAll('[data-bb-iso]').forEach((el) => { el.style.cssText = el.dataset.bbIso; delete el.dataset.bbIso; });
    const st = document.querySelector(sel); if (!st) return null;
    let el = st;
    for (let a = st.parentElement; a && a !== document.body; a = a.parentElement) {
      const s = getComputedStyle(a);
      if (s.containerType !== 'normal' || s.contain !== 'none' || s.contentVisibility !== 'visible' || s.transform !== 'none' || s.filter !== 'none') el = a;
    }
    const r = el.getBoundingClientRect(), rs = st.getBoundingClientRect();
    const was = { lifted: el === st ? 'stage' : el.className, x: +(rs.left + scrollX).toFixed(4), y: +(rs.top + scrollY).toFixed(4), w: rs.width };
    el.dataset.bbIso = el.style.cssText;
    el.style.cssText += `;position:fixed;left:0;top:0;width:${r.width}px;max-width:none;margin:0;box-sizing:border-box;z-index:2147483646;transform:none`;
    window.scrollTo(0, 0);
    const r2 = st.getBoundingClientRect();
    return Object.assign(was, { x2: r2.left, y2: r2.top, w2: r2.width, h: r2.bottom });
  }, sel);
}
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

async function setSwitch(page, sid, on) {
  await page.evaluate(({ sid, on }) => {
    document.querySelectorAll(`div.plate-stage[data-specimen="${sid}"] .oa-app-switch input`).forEach((i) => {
      if (i.checked !== on) { i.checked = on; i.dispatchEvent(new Event('input', { bubbles: true })); i.dispatchEvent(new Event('change', { bubbles: true })); }
    });
  }, { sid, on });
  await page.waitForTimeout(250);
}
// The size each overlay word draws at: its font size in the frame's units times the frame's drawn scale
async function overlaySizes(page, js) {
  return page.evaluate((js) => {
    const root = (new Function(js))()[0]; if (!root) return null;
    const out = [];
    root.querySelectorAll('g.oa-app-safe text').forEach((t) => {
      const sv = t.ownerSVGElement; const vb = sv.viewBox && sv.viewBox.baseVal; const r = sv.getBoundingClientRect();
      if (!vb || !vb.width || !r.width) return;
      const fs = parseFloat(t.getAttribute('font-size') || getComputedStyle(t).fontSize);
      out.push({ text: t.textContent.trim().slice(0, 60), drawn: +(fs * r.width / vb.width).toFixed(2) });
    });
    return out;
  }, js);
}

const ROW = (sid) => `return [document.querySelector('div.plate-stage[data-specimen="${sid}"] .sx-rw2')];`;
const TEXTS = {
  t234: "const r=document.querySelector('#rule-23-4'); const row=r&&[...r.querySelectorAll('.spec-row')].find(x=>x.querySelector('dt')&&x.querySelector('dt').textContent.trim().startsWith('Avatar')); return row?[...row.children]:[];",
  t23i: "const p=[...document.querySelectorAll('#social-and-video p')].find(x=>/label(s)? it so/.test(x.textContent)); return [p];",
};

async function pagePass(browser, tag, file) {
  {
    const { ctx, page } = await open(browser, file, 390, 844, 2);
    await setSwitch(page, 's-22-7-correct', true);
    meta[`ov390-${tag}-sizes`] = await overlaySizes(page, ROW('s-22-7-correct')); save();
    await shotBox(page, ROW('s-22-7-correct'), `ov390-${tag}`, 8);
    await ctx.close();
  }
  {
    const { ctx, page } = await open(browser, file, 1440, 900, 2);
    await setSwitch(page, 's-23-9-correct', true);
    meta[`ov1440-${tag}-sizes`] = await overlaySizes(page, ROW('s-23-9-correct')); save();
    await shotBox(page, ROW('s-23-9-correct'), `ov1440-${tag}`, 8);
    await setSwitch(page, 's-23-9-correct', false);
    for (const [k, js] of Object.entries(TEXTS)) {
      const box = await unionBox(page, js);
      if (!box) { meta[`${k}-${tag}`] = { missing: true }; save(); continue; }
      await shotClip(page, box, `${k}-${tag}`, { t234: 8, t23i: 16 }[k]);
    }
    await setSwitch(page, 's-23-4-correct', false);
    await isoShot(page, STAGE('s-23-2-failure'), `same-s23-2f-${tag}`, '', 0);
    await isoShot(page, STAGE('s-23-4-correct'), `same-a30h-${tag}`, `return [st.querySelector('.oa-app-frame[data-oa-page-frame="A30 header"]')];`, 0);
    await ctx.close();
  }
}

// One frame of the kit's plate drawn alone at its true size in a holder over the review page, its safe areas off or on.
async function frameShot(page, f, name, safe) {
  await page.setViewportSize({ width: Math.max(f.w, 320), height: Math.max(f.h, 200) });
  await page.evaluate(({ html, w, h, safe }) => {
    const clear = document.getElementById('bb-clear'); if (clear) clear.textContent = '';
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
// The same frame's safe areas alone, on a transparent ground, to lay over the export on its own pixel grid.
async function overlayShot(page, f, name) {
  await page.setViewportSize({ width: Math.max(f.w, 320), height: Math.max(f.h, 200) });
  await page.evaluate(({ html, w, h }) => {
    let clear = document.getElementById('bb-clear');
    if (!clear) { clear = document.createElement('style'); clear.id = 'bb-clear'; document.head.appendChild(clear); }
    clear.textContent = 'html,body{background:transparent!important}body>*:not(#bb-hold){visibility:hidden!important}';
    let hold = document.getElementById('bb-hold');
    if (!hold) { hold = document.createElement('div'); hold.id = 'bb-hold'; document.body.appendChild(hold); }
    hold.style.cssText = `position:fixed;left:0;top:0;z-index:2147483647;width:${w}px;height:${h}px;margin:0;padding:0;overflow:hidden;background:transparent`;
    hold.innerHTML = html;
    const fr = hold.firstElementChild;
    fr.style.cssText += `;flex:none;width:${w}px;max-width:none;border:0;margin:0;background:transparent;box-shadow:none;outline:0`;
    const sv = fr.querySelector('svg.oa-app-scale'); sv.style.width = w + 'px'; sv.style.height = h + 'px'; sv.style.background = 'transparent';
    [...fr.children].forEach((c) => { if (c !== sv) c.style.visibility = 'hidden'; });
    [...sv.children].forEach((c) => { if (!c.matches('g.oa-app-safe, defs')) c.style.display = 'none'; });
    fr.querySelectorAll('.oa-app-safe').forEach((g) => { g.style.display = 'inline'; });
  }, { html: f.html, w: f.w, h: f.h });
  await page.waitForTimeout(150);
  await page.screenshot({ path: path.join(OUT, name + '.png'), clip: { x: 0, y: 0, width: f.w, height: f.h }, omitBackground: true, animations: 'disabled' });
  await page.evaluate(() => { const c = document.getElementById('bb-clear'); if (c) c.textContent = ''; });
  meta[name] = { w: f.w, h: f.h, dpr: 1, overlay: true };
  save();
}

async function reviewPass(browser, dpr) {
  const { ctx, page } = await open(browser, cfg.review, 1440, 900, dpr);
  meta[`review-fonts-${dpr}`] = await page.evaluate(() => ({ interTight: document.fonts.check('800 20px "Inter Tight"'), inter: document.fonts.check('400 16px "Inter"'),
    faces: [...document.fonts].filter((f) => f.status === 'loaded').length }));
  save();
  // the placed frames go, so the holder's ids are the page's only ones
  await page.evaluate(() => document.querySelectorAll('.oa-app-frame').forEach((f) => f.remove()));
  for (const f of cfg.frames) {
    if (f.dpr !== dpr || !(want('frames') || want(f.app))) continue;
    const base = `fr-${f.app}-${f.key}`;
    await frameShot(page, f, base, false);
    if (f.mode === 'ov') await overlayShot(page, f, `ov-${f.app}-${f.key}`);
    else if (f.safe) await frameShot(page, f, base + '-safe', true);
  }
  await ctx.close();
}

// Chapters 16 and 20, every plate in both pages at 1440 and 390 px, device scale 1, each lifted to the same whole pixel
async function samePass(browser, tag, file) {
  for (const width of [1440, 390]) {
    const { ctx, page } = await open(browser, file, width, width === 1440 ? 900 : 844, 1);
    for (const sid of cfg.same1620) await isoShot(page, STAGE(sid), `s1620-${width}-${sid}-${tag}`, '', 0);
    await ctx.close();
  }
}

(async () => {
  const browser = await chromium.launch();
  const t0 = Date.now();
  try {
    if (want('same1620')) {
      await samePass(browser, 'before', cfg.before);
      await samePass(browser, 'after', cfg.after);
    }
    if (want('qc')) {
      await pagePass(browser, 'before', cfg.before);
      await pagePass(browser, 'after', cfg.after);
    }
    if (want('frames') || cfg.frames.some((f) => want(f.app))) {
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

SAVED = {}


def save_webp(src, name, crop=None):
    """A lossless WebP in img/ (D4-511); returns (file name, pixel width, pixel height). One file a name."""
    if name in SAVED:
        return SAVED[name]
    im = Image.open(src)
    im = im.convert('RGBA') if im.mode in ('P', 'LA', 'RGBA') else im.convert('RGB')
    if crop:
        im = im.crop(crop)
    if im.mode == 'RGBA' and im.getextrema()[3] == (255, 255):
        im = im.convert('RGB')
    fn = f'{DAY}_{name}.webp'
    im.save(IMG / fn, 'WEBP', lossless=True, quality=80, method=4, exact=True)   # lossless; quality sets effort only
    SAVED[name] = (fn, im.width, im.height)
    return SAVED[name]


def diff_stats(a, b):
    """Pixels that differ between two pictures of one size, with their mean and largest difference; None sizes differ."""
    x, y = Image.open(a).convert('RGB'), Image.open(b).convert('RGB')
    if x.size != y.size:
        return {'same_size': False, 'a': x.size, 'b': y.size}
    d = ImageChops.difference(x, y).convert('L')
    hist = d.histogram()
    changed = x.width * x.height - hist[0]
    out = {'same_size': True, 'changed': changed, 'size': x.size}
    if changed:
        out['mean'] = round(sum(i * c for i, c in enumerate(hist)) / (x.width * x.height), 3)
        out['max'] = max(i for i, c in enumerate(hist) if c)
        out['box'] = d.getbbox()
    return out


def labels(*ls):
    return ''.join(f'<span class="label">{e(x)}</span>' for x in ls)


def fig(fn, css_w, css_h, alt, cap, cls='', pixel=False, link=True):
    style = ' class="px"' if pixel else ''
    img = f'<img src="img/{fn}" width="{css_w}" height="{css_h}" loading="lazy" decoding="async"{style} alt="{e(alt)}">'
    if link:
        img = f'<a class="imglink" href="img/{fn}" target="_blank" rel="noopener">{img}</a>'
    return f'<figure class="pic {cls}" style="--w:{css_w}px">{img}<figcaption>{cap}</figcaption></figure>'


def legend_html(legend):
    if not legend:
        return ''
    return '<ol class="lg">' + ''.join(f'<li><span class="lgn">{x["n"]}</span> {e(x["words"])}</li>' for x in legend) + '</ol>'


def legend_alt(legend):
    if not legend:
        return 'The same picture with its safe areas drawn over it.'
    return 'The safe areas drawn over the same picture: ' + '; '.join(
        (f'{x["n"]}, ' if x['n'] != '' else '') + x['words'].rstrip('.') for x in legend) + '.'


def swap(base, base_w, base_h, alt, cap, over=None, legend=None, cls=''):
    """A picture with the kit's switch: "Show the safe areas" lays its safe-area view over it, at the same size, and
    shows the legend that names each numbered layer."""
    img = (f'<a class="imglink" href="img/{base}" target="_blank" rel="noopener"><img src="img/{base}" width="{base_w}" '
           f'height="{base_h}" loading="lazy" decoding="async" alt="{e(alt)}"></a>')
    if not over:
        return f'<figure class="pic {cls}" style="--w:{base_w}px"><div class="swbox">{img}</div><figcaption>{cap}</figcaption></figure>'
    return (f'<figure class="pic sw {cls}" style="--w:{base_w}px"><div class="swbox">{img}<img class="ov" src="img/{over}" '
            f'width="{base_w}" height="{base_h}" loading="lazy" decoding="async" alt="{e(legend_alt(legend))}"></div>'
            f'<label class="swl"><input type="checkbox">Show the safe areas</label>{legend_html(legend)}'
            f'<figcaption>{cap}</figcaption></figure>')


def slot(text):
    return f'<div class="slot" role="note"><p class="slot-k">To come</p><p>{text}</p></div>'


def row(*figs, cls='cmp'):
    return f'<div class="{cls}">' + ''.join(figs) + '</div>'


def details(summary, body):
    return f'<details class="more"><summary>{e(summary)}</summary>{body}</details>'


SHOWN = {1: None, 2: 'Shown at half', 4: 'Shown at a quarter', 5: 'Shown at a fifth'}


# ================================================================ the kit's files and frames

def plates():
    out = {}
    for p in sorted(PLATES.glob('a*.json')):
        if p.name == 'atlas-test.json':
            continue
        d = json.loads(p.read_text())
        out[d['id']] = {v['key']: v for v in d['views']}
    return out


def manifest_alts():
    m = json.loads(MANIFEST.read_text())
    out = {}
    for f in m['files']:
        if f.get('alt') and f['file'] not in out:
            out[f['file']] = f['alt']
    return out


class Kit:
    def __init__(self, caps):
        self.caps = caps
        self.P = plates()
        self.alts = manifest_alts()
        self.checks = {}   # export file -> how the frame drawn alone with its safe areas off compares with it
        self.pdf = {}

    def view(self, app, key):
        return self.P[app][key]

    def _check(self, fn, src, app, key):
        off = self.caps / f'fr-{app}-{key}.png'
        if off.exists():
            self.checks[fn] = diff_stats(src, off)

    def export(self, app, key, cap, label=None, show=1):
        """An export at its own pixels (or shown at a half or a quarter), its safe areas behind the switch."""
        fn = EXPORTS[app][key]
        src = EXP / fn
        name = Path(fn).stem.split('_', 1)[1]
        base, w, h = save_webp(src, name)
        v = self.view(app, key)
        alt = self.alts.get(fn) or v['alt']
        over = None
        ov = self.caps / f'ov-{app}-{key}.png'
        if ov.exists():
            over, _, _ = save_webp(ov, name + '-Safe-Areas')
            self._check(fn, src, app, key)
        ls = label or ['Export', f'{n(w)} by {n(h)} px']
        if SHOWN.get(show):
            ls = ls + [SHOWN[show]]
        return swap(base, round(w / show), round(h / show), alt, labels(*ls) + cap, over, v.get('legend') if over else None)

    def a38(self, key, cap, label=None, show=1, cls=''):
        """A38's export with the kit's own safe-area twin."""
        stem = A38[key]
        src, twin = EXP / f'{DAY}_{stem.format("")}.png', EXP / f'{DAY}_{stem.format("Safe-Areas-")}.png'
        base, w, h = save_webp(src, stem.format(''))
        over, _, _ = save_webp(twin, stem.format('Safe-Areas-'))
        v = self.view('A38', key)
        alt = self.alts.get(src.name) or v['alt']
        ls = label or ['Export', f'{n(w)} by {n(h)} px']
        if SHOWN.get(show):
            ls = ls + [SHOWN[show]]
        return swap(base, round(w / show), round(h / show), alt, labels(*ls) + cap, over, v.get('legend'), cls=cls)

    def frame(self, app, key, cap, label=None, show_div=None):
        """A frame of the kit's plate drawn alone at true size, its safe areas behind the switch where it has them."""
        v = self.view(app, key)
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
        div = show_div or dpr
        ls = label or [f'{n(v["w"])} by {n(v["h"])} px', 'Our drawing']
        if show_div and show_div != dpr:
            ls = ls + [SHOWN.get(show_div // dpr) or f'Shown at 1/{show_div // dpr}']
        return swap(base, round(w / div), round(h / div), v['alt'], labels(*ls) + cap, over, v.get('legend') if over else None)

    def pdf_page(self, i, cap, show=1):
        """A page of A43's PDF, rendered at 1,080 by 1,350 px, with the frame's safe areas behind the switch."""
        src = self.pdf[i]
        base, w, h = save_webp(src, f'LinkedIn-Document-Page-{i}-Of-6')
        v = self.view('A43', f'page-{i}')
        over = None
        ov = self.caps / f'ov-A43-page-{i}.png'
        if ov.exists():
            over, _, _ = save_webp(ov, f'LinkedIn-Document-Page-{i}-Of-6-Safe-Areas')
            self._check(f'{PDF} page {i}', src, 'A43', f'page-{i}')
        ls = ['PDF page', f'{n(w)} by {n(h)} px']
        if SHOWN.get(show):
            ls = ls + [SHOWN[show]]
        return swap(base, round(w / show), round(h / show), v['alt'], labels(*ls) + cap, over, v.get('legend') if over else None)

    def file(self, path, name, alt, cap, show=1, label=None):
        base, w, h = save_webp(path, name)
        ls = label or ['File', f'{n(w)} by {n(h)} px']
        if SHOWN.get(show):
            ls = ls + [SHOWN[show]]
        return fig(base, round(w / show), round(h / show), alt, labels(*ls) + cap)

    def thumb(self, path, name, alt, cap, show):
        """The same file again, small, in a strip that shows a sequence at a glance."""
        base, w, h = save_webp(path, name)
        return fig(base, round(w / show), round(h / show), alt, cap, cls='th')


def render_pdf(caps):
    """A43's PDF, each page rendered at 1,080 by 1,350 px (96 dpi) by pdftoppm, into the captures folder."""
    out = caps / 'pdf'
    out.mkdir(parents=True, exist_ok=True)
    for p in out.glob('page-*.png'):
        p.unlink()
    subprocess.run(['pdftoppm', '-png', '-r', '96', str(EXP / PDF), str(out / 'page')], check=True)
    pages = {}
    for p in sorted(out.glob('page-*.png')):
        i = int(re.search(r'page-0*(\d+)\.png$', p.name).group(1))
        pages[i] = p
    return pages


# ================================================================ section 1: the closing check's failures

QC_ROWS = [
    ('QC13b-1',
     'Type off the guide’s type scale in 17 specimens at 1440 px and 18 at 390, and words under the 13 px floor in both.',
     'The frames draw a platform’s own type sizes, our cards at their export size and our files inside a platform’s page, '
     'and the check read all of it as the guide’s own text. Overlay labels drawn at a frame’s scale reached 5.35 px on a phone.',
     'Each frame now marks a platform’s own type, a card’s feed width and a file drawn inside a page, and the check reads '
     'each as the design director ruled, keeping the 13 px floor. Each overlay label became a numeral on its layer, named in '
     'live text under the frame.',
     'The kit’s frame code, both chapter generators, the guide check'),
    ('QC13b-2',
     '“The studio” in 46 places a reader meets.',
     'The guide speaks as we and our, and these labels and source lines named the studio.',
     'The editor recast each in the guide’s own voice, as in “our estimate, not measured” and “our measure of”.',
     'Both chapter generators; the stand-in words in two renderers and the kit’s specs'),
    ('QC13b-3',
     'One id three times in Rule 23.4’s plate, at each width.',
     'Each of the three frames of A30, X’s header and profile, carried its own hatch pattern under the same id.',
     'Each frame’s pattern now takes the frame’s name in its id, so every id on the page is single.',
     'The kit’s frame code'),
    ('QC13b-4',
     'A source line read at 1.83 to 1 in Rule 23.2’s failure plate.',
     'The line sits at 7.25 to 1 on its Charcoal band, but the band was drawn beside the line, so the check read the '
     'card’s Newsprint behind it.',
     'The line now sits inside its band, so the check finds the Charcoal.',
     'Chapter 23’s generator'),
    ('QC13b-5',
     'Five near misses of the tagline.',
     'X’s header set the tagline in two spans with no space between them, so the page’s text read “answersto”.',
     'A space now sits between the two spans, in the header and in Rule 23.4’s failure plate, and the check finds the tagline exact.',
     'The social renderer; chapter 23’s generator'),
    ('QC13b-6',
     'Step marks with no state in words, in four specimens.',
     'The check counted the step marks inside a frame’s picture as a live tracker on the page.',
     'The check counts only marks outside a frame’s picture. The slides’ alts now give each step’s state in chapter 11’s '
     'words, done or never happened.',
     'The guide check; chapter 23’s generator'),
]


def min_drawn(meta, key):
    s = meta.get(key) or []
    return min((x['drawn'] for x in s), default=None)


def pair_row(caps, key, results, note_before='', note_after=''):
    name, alt = PAIRS[key]
    a, b = caps / f'{key}-before.png', caps / f'{key}-after.png'
    if not (a.exists() and b.exists()):
        return slot(f'The pictures {e(key)} are captured with the next browser run.')
    results[key] = diff_stats(a, b)
    fa, wa, ha = save_webp(a, f'{name}-Before')
    fb, wb, hb = save_webp(b, f'{name}-After')
    return ('<div class="cmp">'
            + fig(fa, round(wa / 2), round(ha / 2), f'Before, at chat 13b’s close: {alt}.', labels('Before', 'Chat 13b’s close') + note_before)
            + fig(fb, round(wb / 2), round(hb / 2), f'After, today: {alt}.', labels('After', 'Today') + note_after)
            + '</div>')


def sec_qc(caps, meta, results):
    qc = json.loads(QC.read_text())
    qrep = json.loads(QC_REPORT.read_text())
    runs = {r['width']: r for r in qc['runs']}
    S = ['<section id="check"><h2>The closing check’s failures, fixed</h2>',
         '<p>At chat 13b’s close the quick check failed 14 times, seven at each of 1440 and 390 px, all in chapters 22 and 23. '
         'The quick check runs the guide check in a browser without screenshots: it reads every rule, specimen and link on the '
         'page at both widths, and it found nothing wrong anywhere else. The register filed the 14 failures as QC13b-1 to '
         'QC13b-6. Engineer Q traced each one to its cause in the page and in the check before changing a file, and the design '
         'director ruled on every design call the fixes raised.</p>',
         '<div class="tablewrap"><table class="stack"><thead><tr><th>Failure</th><th>What the check found</th><th>Why</th>'
         '<th>What changed</th><th>Where</th></tr></thead><tbody>']
    for code, found, why, changed, where in QC_ROWS:
        S.append(f'<tr><th scope="row">{code}</th><td data-k="What the check found">{e(found)}</td><td data-k="Why">{e(why)}</td>'
                 f'<td data-k="What changed">{e(changed)}</td><td data-k="Where">{e(where)}</td></tr>')
    S.append('</tbody></table></div>')
    t = SELF_TEST
    S.append(f'<p class="note">The check changed only where it misread a correct picture. Its self-test plants known faults on '
             f'a test page and must catch every one: after the changes it caught {t["caught"]} of {t["planted"]}, the '
             f'{t["new"]} new plants among them, and left {t["left"]} of {t["allowed"]} allowed cases alone.</p>')

    S.append('<h3 id="check-keys">Overlay labels became numbered keys</h3>')
    b390, a390 = min_drawn(meta, 'ov390-before-sizes'), min_drawn(meta, 'ov390-after-sizes')
    s390 = (f' At chat 13b’s close its smallest label drew at {b390:g} px; today its smallest numeral draws at {a390:g} px.'
            if b390 and a390 else '')
    S.append('<p>Rule 22.7’s plate shows the share image (A27) with its four crops, and its switch starts on. These pictures '
             f'show its first row on a 390 px phone, captured at twice their size and shown at true size.{s390} The legend under '
             'the frame names each numeral in live text.</p>')
    S.append(pair_row(caps, 'ov390', results, 'The crops’ names drawn inside the frame.', 'A numeral on each crop and the legend under the frame.'))
    b14, a14 = min_drawn(meta, 'ov1440-before-sizes'), min_drawn(meta, 'ov1440-after-sizes')
    s14 = (f' With the switch on, the smallest label drew at {b14:g} px at chat 13b’s close, and the smallest numeral now draws '
           f'at {a14:g} px.' if b14 and a14 else '')
    S.append('<p>At 1440 px, Rule 23.9’s plate draws chart S95, state imprisonment rates at the end of 2023, as two cards to a '
             f'row.{s14}</p>')
    S.append(pair_row(caps, 'ov1440', results, 'The labels at the frame’s scale.', 'The numerals and their legend.'))

    S.append('<h3 id="check-words">Our voice in place of “the studio”</h3>'
             '<p>Two of the 46 places, at 1440 px: Rule 23.4’s row for the avatar’s box on X’s header, and chapter 23’s opening '
             'words on how we label a measure.</p>')
    S.append(pair_row(caps, 't234', results, '“the studio’s estimate”', '“our estimate”'))
    S.append(pair_row(caps, 't23i', results, '“the guide gives the studio’s estimate”', '“we give our estimate”'))

    S.append('<h3 id="check-same">Where no pixel should move</h3>'
             '<p>Three fixes changed markup alone. The board builder captured these two from chat 13b’s page and today’s at '
             'twice their size, each lifted to the same whole pixel in both pages, and compared them by script.</p>'
             '<div class="tablewrap"><table class="narrow"><thead><tr><th>Plate</th><th>Failures it held</th>'
             '<th class="num">Pixels that differ</th></tr></thead><tbody>')
    held = {'same-s23-2f': 'QC13b-4', 'same-a30h': 'QC13b-3 and QC13b-5'}
    for k, words in SAME.items():
        a, b = caps / f'{k}-before.png', caps / f'{k}-after.png'
        if a.exists() and b.exists():
            st = diff_stats(a, b)
            results[k] = st
            val = n(st['changed']) if st.get('same_size') else 'Sizes differ'
        else:
            val = 'Not captured'
        S.append(f'<tr><td>{e(words)}</td><td>{held[k]}</td><td class="num">{val}</td></tr>')
    S.append('</tbody></table></div>')

    w1440, w390 = runs[1440], runs[390]
    ok = qc['pass'] and not qc['failures']
    ok_k = all(not r['overlayKeys']['under13'] for r in (w1440, w390))
    S.append('<h3 id="check-pass">The quick check passes</h3><div class="facts">'
             f'<div class="fact"><b>{len([f for f in qc["failures"] if f["msg"].startswith("1440")])}</b><span>failures at 1440 px</span></div>'
             f'<div class="fact"><b>{len([f for f in qc["failures"] if f["msg"].startswith("390")])}</b><span>failures at 390 px</span></div>'
             f'<div class="fact"><b>{n(w1440["specimens"]["stages"])}</b><span>specimens read at each width</span></div>'
             f'<div class="fact"><b>{n(w1440["anchors"]["links"])}</b><span>links on the page, none broken</span></div></div>')
    if ok:
        S.append(f'<p>The main session ran it on {day(qc["checked"])}, from {qc["checked"][11:16]} UTC, on a page of '
                 f'{n(qrep["bytes"])} bytes built from commit {QC_COMMIT}. That commit holds Engineer Q’s fixes and comes before '
                 'chapter 23’s new rules. At both widths it listed none of chat 13b’s faults: type off the scale, words under 13 '
                 'px, “the studio” in a reader’s text, a repeated id, words under their contrast, a near miss of a locked line or '
                 'step marks without their state in words.'
                 + (f' With all {w1440["overlayKeys"]["switches"]} switches on, none of the {w1440["overlayKeys"]["labels"]} '
                    'numbered keys drew under 13 px.' if ok_k else '')
                 + ' The main session runs the check again on the final page at this chat’s close.</p>')
    else:
        S.append('<p>The kept results do not record a pass; this section waits for a passing run.</p>')
    u14, u39 = w1440['overlayKeys'], w390['overlayKeys']
    if u14['unkeyed']:
        S.append(f'<p class="note">Chapters 16, 20 and 21 hold {num(u14["unkeyed"])} overlay labels with no numeral yet, since '
                 'those chapters were approved as they stand and this chat leaves them so. The check lists them '
                 f'without failing them: with every switch on, {num(u14["unkeyedUnder13"])} draws under 13 px at 1440 and '
                 f'{num(u39["unkeyedUnder13"])} at 390. They come to board 2 by name.</p>')
    S.append('</section>')
    return ''.join(S)


# ================================================================ section 2: chapter 23's new channels

def caption_files():
    out = []
    for cut, word in (('Landscape', 'landscape'), ('Vertical', 'upright')):
        for ext, fmt in (('vtt', 'WebVTT'), ('srt', 'SubRip')):
            p = EXP / f'{DAY}_Video-S04-Captions-{cut}.{ext}'
            out.append((p, fmt, word))
    return out


def sec_ch23(k):
    S = ['<section id="channels"><h2>Chapter 23’s new channels, at true size</h2>',
         '<p>Every picture here is the application kit’s export dated December 1, 2026, at its own pixels, or a frame of the '
         'kit’s plate drawn alone at true size where a platform shows our file inside its own page. A picture wider than this '
         'column shrinks to fit, and the two largest files show at a half and a quarter, labeled so. Open any picture to see '
         'it at true size. Where a file has safe areas, the switch under it lays them over the file, with a numeral on each '
         'layer and the numerals named under the picture, as the guide’s plates now do. A platform’s own parts are drawn as '
         'labeled boxes, a measure we could not take is labeled as our estimate, and handles and web addresses print as '
         'labeled Illustrative slots. No platform’s mark is drawn.</p>']

    # ---- A38
    S.append('<h3 id="video">The video frames (A38)</h3>'
             '<p>The frames come from one video of about a minute on chart S04, reported voting by age group in 2020 and 2024, '
             'cut twice: landscape '
             'at 1,920 by 1,080 px for YouTube and LinkedIn, and upright at 1,080 by 1,920 px for YouTube’s Shorts, TikTok, '
             'Instagram’s Reels and LinkedIn. Each frame keeps its words inside the area every app leaves clear. The captions '
             'drawn on each frame show where a player puts them, and the host’s picture is a placeholder until the video is '
             'filmed.</p>')
    S.append('<h4>Landscape, 1,920 by 1,080 px</h4>')
    S.append(row(k.a38('1920-title', 'The title frame at 0:00, with the video’s question.')))
    S.append(row(k.a38('1920-host', 'The name plate at 0:03, over a placeholder for the host’s picture.')))
    S.append(row(k.a38('1920-s04', 'S04 at 0:08, drawn across the title-safe width with its whole source line.')))
    S.append(row(k.a38('1920-end', 'The end frame at 1:00: the step with its date, and the right part left clear for YouTube’s end screen.')))
    S.append('<h4>Upright, 1,080 by 1,920 px</h4>')
    ups = [('1080-title', 'The title frame, 0:00.'), ('1080-host', 'The name plate, 0:03.'),
           ('1080-s04-whole', 'S04 with its whole source line, 0:08.'), ('1080-end', 'The end frame, 1:00.')]
    S.append(row(*[k.thumb(EXP / f'{DAY}_{A38[key].format("")}.png', A38[key].format(''), k.view('A38', key)['alt'], c, 4)
                   for key, c in ups], cls='strip'))
    S.append('<p class="note">The four upright frames at a quarter of their size. Below, the title frame shows at true size with '
             'its safe areas, and the other three wait in the closed list under it.</p>')
    S.append(row(k.a38('1080-title', 'The title frame at 0:00.')))
    S.append(details('The upright name plate, chart and end frames at true size',
                     row(k.a38('1080-host', 'The name plate at 0:03.'))
                     + row(k.a38('1080-s04-whole', 'S04 at 0:08 with its whole source line, the version in the chapter.'))
                     + row(k.a38('1080-end', 'The end frame at 1:00.'))))
    files = caption_files()
    same = len({p.read_bytes() for p, fmt, _ in files if fmt == 'WebVTT'}) == 1 and len({p.read_bytes() for p, fmt, _ in files if fmt == 'SubRip'}) == 1
    tr = EXP / f'{DAY}_Video-S04-Transcript.html'
    vtt = files[0][0].read_text(encoding='utf-8')
    cues = len(re.findall(r'-->', vtt))
    S.append('<p>Each cut has two caption files, WebVTT and SubRip, with the same words and times'
             + (', and the landscape and upright files hold the same cues' if same else '')
             + f': {cues} cues in all. A transcript page, {n(tr.stat().st_size)} bytes, carries the whole video in words.</p>')
    S.append('<ul class="plain files">' + ''.join(f'<li><code>{e(p.name)}</code>, {fmt}, {n(p.stat().st_size)} bytes</li>' for p, fmt, _ in files)
             + f'<li><code>{e(tr.name)}</code>, {n(tr.stat().st_size)} bytes</li></ul>')
    S.append(details('The landscape WebVTT file, as written', f'<pre class="vtt"><code>{e(vtt)}</code></pre>'))

    # ---- A39
    S.append('<h3 id="youtube">YouTube (A39)</h3>'
             '<p>The channel banner keeps its words in the band every screen shows, inside YouTube’s safe area. The thumbnail '
             'and the Shorts cover carry the video’s question in large words and nothing the title does not say.</p>')
    S.append(row(k.export('A39', 'banner', 'The banner file.')))
    S.append(row(k.frame('A39', 'banner-devices', 'The middle band as YouTube’s web pages draw it at 1440, 1024 and 390 px windows.')))
    S.append(row(k.export('A39', 'channel-1440', 'The channel at a 1440 px window, as we drew it. The handle is a labeled Illustrative slot.',
                          label=['Export', '1,440 by 763 px', 'Our drawing'])))
    S.append(row(k.frame('A39', 'channel-390', 'The channel at a 390 px window.'),
                 k.frame('A39', 'thumbnail-feed-360', 'The thumbnail in a phone’s feed, 360 px wide, as we drew it.')))
    S.append(row(k.export('A39', 'thumbnail', 'The thumbnail file, made at twice the video’s 1,920 px width.', show=2)))
    S.append(row(k.export('A39', 'shorts-cover', 'The Shorts cover, made at twice the upright frame.', show=4),
                 k.frame('A39', 'shorts-cover-4x5', 'The cover cut to 4:5, as we read YouTube’s lists.', show_div=4)))

    # ---- A40
    S.append('<h3 id="tiktok">TikTok (A40)</h3>'
             '<p>The video’s upright title frame serves as its cover. The photo carousel carries chart S20, the homeownership '
             'rate by age of the householder in 2015 and 2025, one whole thought a photo. TikTok takes no alt text, so the '
             'post’s description carries every photo’s words and the whole source line.</p>')
    S.append(row(k.frame('A40', 'profile-390', 'The profile at a 390 px window. The handle is a labeled Illustrative slot.'),
                 k.frame('A40', 'photo-2-app-390', 'The chart’s photo full screen in TikTok on a 390 px phone.')))
    S.append(row(*[k.thumb(EXP / EXPORTS['A40'][f'photo-{i}'], Path(EXPORTS['A40'][f'photo-{i}']).stem.split('_', 1)[1],
                           k.view('A40', f'photo-{i}')['alt'], f'Photo {i} of 5.', 5) for i in range(1, 6)], cls='strip'))
    S.append('<p class="note">The five photos in order, at a fifth of their size; open one to see it whole.</p>')
    S.append(row(k.export('A40', 'photo-1', 'Photo 1 of 5.'), k.export('A40', 'photo-2', 'Photo 2 of 5, the chart.')))
    S.append(details('Photos 3 to 5 at true size', row(*[k.export('A40', f'photo-{i}', f'Photo {i} of 5.') for i in range(3, 6)])))

    # ---- LinkedIn
    S.append('<h3 id="linkedin">LinkedIn (A41)</h3>'
             '<p>The company page and the founder’s profile each take their own cover, with the tagline clear of the logo and '
             'the photograph. The posts follow the two pages.</p>')
    S.append(row(k.export('A41', 'company-cover', 'The company page’s cover.')))
    S.append(row(k.export('A41', 'personal-cover', 'The profile’s cover.')))
    S.append(row(k.export('A41', 'company-1440', 'The company page at a 1440 px window.', label=['Export', '1,440 by 485 px', 'Our drawing'])))
    S.append(row(k.export('A41', 'personal-1440', 'Dustin Cathcart’s profile at a 1440 px window, as we drew it, with a placeholder for the photograph.',
                          label=['Export', '1,440 by 555 px', 'Our drawing'])))
    S.append(row(k.frame('A41', 'company-390', 'The company page at a 390 px window.'),
                 k.frame('A41', 'personal-390', 'The profile at a 390 px window.')))
    S.append('<h4>A post and a link post</h4>'
             '<p>A33’s card for LinkedIn carries chart S76, House campaigns and the money individuals gave them in the 2023 to '
             '2024 cycle. A37’s link post sends readers to our chart page on business applications.</p>')
    S.append(row(k.export('A33', 'linkedin', 'The post’s card.'),
                 k.frame('A33', 'linkedin-feed', 'The card in LinkedIn’s feed at 552 px, our estimate of the desktop column, and at 390 px.')))
    S.append(row(k.frame('A37', 'linkedin-card', 'The link post, its card drawn from our page’s share image, at 552 and 390 px.')))
    pdf_bytes = (EXP / PDF).stat().st_size
    S.append('<h4>The document post (A43)</h4>'
             f'<p>The document is a tagged PDF of six pages on chart S18, household income by fifth of households in 2025, with '
             f'one whole thought a page, and it weighs {n(pdf_bytes)} bytes. Its tags give a screen reader the title, the headings, the table and an alt for each '
             'picture, as Engineer V’s check of the file found. These are its pages as a PDF reader draws them, rendered at '
             '1,080 by 1,350 px. The web address on the last page is a labeled Illustrative slot.</p>')
    S.append(row(*[k.thumb(k.pdf[i], f'LinkedIn-Document-Page-{i}-Of-6', k.view('A43', f'page-{i}')['alt'], f'Page {i} of 6.', 5)
                   for i in range(1, 7)], cls='strip'))
    S.append('<p class="note">The six pages in order at a fifth. Pages 1 and 2 follow at true size with their safe areas, and '
             'pages 3 to 6 sit in the closed list under them.</p>')
    S.append(row(k.pdf_page(1, 'Page 1 of 6.'), k.pdf_page(2, 'Page 2 of 6, the chart.')))
    S.append(details('Pages 3 to 6 at true size', row(*[k.pdf_page(i, f'Page {i} of 6.') for i in range(3, 7)])))

    # ---- A22
    S.append('<h3 id="avatar">The avatar on the three new channels (A22)</h3>'
             '<p>Ampersand B on the Charcoal tile still serves every platform, whole inside the circle or square each app '
             'cuts. YouTube asks for an 800 px file and LinkedIn’s company page for a 400 px one, both drawn from the '
             'same master.</p>')
    S.append(row(k.frame('A22', 'youtube-sizes', 'YouTube.'), k.frame('A22', 'tiktok-sizes', 'TikTok.'),
                 k.frame('A22', 'linkedin-sizes', 'LinkedIn.')))
    S.append(row(k.file(EXP / f'{DAY}_Avatar-Ampersand-B-Charcoal-Tile-800x800.png', 'Avatar-Ampersand-B-Charcoal-Tile-800x800',
                        k.alts.get(f'{DAY}_Avatar-Ampersand-B-Charcoal-Tile-800x800.png', 'The logo file, 800 by 800 px.'), 'For YouTube.',
                        label=['Export', '800 by 800 px']),
                 k.file(EXP / f'{DAY}_Avatar-Ampersand-B-Charcoal-Tile-400x400.png', 'Avatar-Ampersand-B-Charcoal-Tile-400x400',
                        k.alts.get(f'{DAY}_Avatar-Ampersand-B-Charcoal-Tile-400x400.png', 'The logo file, 400 by 400 px.'), 'For LinkedIn’s company page.',
                        label=['Export', '400 by 400 px'])))
    S.append('</section>')
    return ''.join(S)


# ================================================================ section 3: shown again on board 2

def sec_board2(k):
    S = ['<section id="board2"><h2>Shown again on Phase 4 board 2</h2>',
         '<p>Two of your answers of December 1 asked for drawings that Phase 4 board 2 shows in chat 14b. They are here early '
         'so you can see them, and this board asks nothing about them.</p>']
    S.append('<h3 id="dr350">S04’s words on a phone (DR-350)</h3>'
             '<p>Your answer DR-350 asked for S04’s upright frame drawn both ways, side by side at true size. The first prints '
             'S04’s whole source line on screen, as Rule 13.6 asks. In the second, a shorter line sits on screen, and the '
             'captions file and the video’s description carry the whole line. The whole line stands in the chapter until board 2.</p>')
    S.append(row(k.a38('1080-s04-whole', 'The whole source line on screen, the version in the chapter today.',
                       label=['Export', '1,080 by 1,920 px', 'In the chapter']),
                 k.a38('1080-s04-short', 'A shorter line on screen, drawn for board 2.',
                       label=['Export', '1,080 by 1,920 px', 'For board 2']), cls='two'))
    w = k.view('A38', '1080-s04-whole')['alt']
    s = k.view('A38', '1080-s04-short')['alt']
    fw = SAVED[A38['1080-s04-whole'].format('')][0]
    fs = SAVED[A38['1080-s04-short'].format('')][0]
    S.append('<p>Below, the same two frames show at 390 px, the width of a phone held upright that plays them full screen.</p>')
    S.append(row(fig(fw, 390, 693, w, labels('Shown at 390 px') + 'The whole source line.'),
                 fig(fs, 390, 693, s, labels('Shown at 390 px') + 'The shorter line.'), cls='cmp'))

    S.append('<h3 id="dr351">S95 in an Instagram story (DR-351)</h3>'
             '<p>Your answer DR-351 asked for chart S95’s card, state imprisonment rates at the end of 2023, drawn in a 1,080 by '
             '1,920 px story as a proposal beside S95’s approved spec, which does not change. Today’s story (A36) carries S95’s '
             'figures without the chart. The chart kit draws one margin on all four edges, and Meta’s story zones differ at the '
             'top, the foot and the sides. So the data lead drew S95’s card at 1,072 by 1,107 px, the story’s safe box with the '
             'card’s own 64 px margin, and placed it whole in the story at true size.</p>')
    # PR-S8 (chat 14b): DR-351's proposal lives beside its JSON, out of the exports folder Phase 5 packages
    PROP = ROOT / 'work/boards/phase-4/chat-14/dr-351-proposal'
    prop = PROP / f'{DAY}_Instagram-Story-S95-Card-Proposal-1080x1920.png'
    prop_sa = PROP / f'{DAY}_Instagram-Story-S95-Card-Proposal-Safe-Areas-1080x1920.png'
    pb, pw, ph = save_webp(prop, 'Instagram-Story-S95-Card-Proposal-1080x1920')
    po, _, _ = save_webp(prop_sa, 'Instagram-Story-S95-Card-Proposal-Safe-Areas-1080x1920')
    palt = ('The proposed story, 1,080 by 1,920 px, on Newsprint: chart S95’s card as the chart kit draws it at 1,072 by 1,107 '
            'px, placed whole inside Meta’s safe box, with its evidence line, title, dot plot of the 50 states, note, source line '
            'and sign-off, over a Charcoal band at the foot that carries nothing.')
    S.append(row(k.export('A36', 'story', 'Today’s story, A36, as approved in chat 13b’s chapter.',
                          label=['Export', '1,080 by 1,920 px', 'Today']),
                 swap(pb, pw, ph, palt, labels('Proposal', '1,080 by 1,920 px', 'For board 2')
                      + 'The proposal: S95’s card whole inside the story’s safe box.', po,
                      [{'n': '', 'words': 'Meta’s story zones, drawn and named by the data lead on the picture itself.'}]),
                 cls='two'))
    a_draw = PROPOSAL / f'{DAY}_S95-Story-Crop-A-Kit-Drawing-1072x1107.png'
    b_draw = PROPOSAL / f'{DAY}_S95-Story-Crop-B-Kit-Drawing-1080x1920.png'
    b_sa = PROPOSAL / f'{DAY}_S95-Story-Crop-B-Safe-Areas-1080x1920.png'
    ab, aw, ah = save_webp(a_draw, 'S95-Story-Crop-A-Kit-Drawing-1072x1107')
    bb, bw, bh = save_webp(b_draw, 'S95-Story-Crop-B-Kit-Drawing-1080x1920')
    bo, _, _ = save_webp(b_sa, 'S95-Story-Crop-B-Safe-Areas-1080x1920')
    S.append(details('The chart kit’s own drawing, and a card drawn on the whole frame',
                     '<p>The first picture is the chart kit’s drawing of S95 at 1,072 by 1,107 px, the one the proposal places. '
                     'The second is the kit’s card drawn on the whole 1,080 by 1,920 px frame: its words run into Meta’s top and '
                     'bottom zones, so the data lead does not propose it.</p>'
                     + row(fig(ab, aw, ah, 'Chart S95’s card as the chart kit draws it at 1,072 by 1,107 px: the evidence line, '
                               'the title, the dot plot of the 50 states, the note, the source line and the sign-off.',
                               labels('Kit drawing', '1,072 by 1,107 px') + 'The drawing the proposal places.'),
                           swap(bb, bw, bh, 'Chart S95’s card as the chart kit draws it on the whole 1,080 by 1,920 px frame.',
                                labels('Kit drawing', '1,080 by 1,920 px', 'Not proposed') + 'The card on the whole frame.', bo,
                                [{'n': '', 'words': 'Meta’s story zones, drawn and named by the data lead on the picture itself.'}]))))
    S.append('</section>')
    return ''.join(S)


# ================================================================ section 4: the page's weight

STYLE_NOTE = r'application kit: its ([a-z-]+) style, ([\d,]+) bytes in the head, weighs in chapter (\d+)'


def styles(rep):
    out = {}
    for note in rep.get('notes', []):
        m = re.match(STYLE_NOTE, note)
        if m:
            out[m.group(1)] = (int(m.group(2).replace(',', '')), m.group(3))
    return out


def chapter_markup(t, c):
    a, b = CHAPTER_SPAN[c]
    i = re.search(r'<section[^>]*id="' + a + r'"', t).start()
    j = re.search(r'<section[^>]*id="' + b + r'"', t).start()
    return t[i:j]


def scope_lists(page_path, c):
    """The specimen lists of the shared plate styles (C1's step 3a) inside one chapter's section of a built page."""
    t = Path(page_path).read_text(encoding='utf-8')
    a, b = CHAPTER_SPAN[c]
    i = re.search(r'<section[^>]*id="' + a + r'"', t).start()
    j = re.search(r'<section[^>]*id="' + b + r'"', t).start()
    return re.findall(r'<style>@scope \(([^)]*)\)\{', t[i:j])


def compare_1620(caps):
    """Each plate of chapters 16 and 20, before against after, at 1440 and 390 px: None when not captured."""
    cfgp = caps / 'c14_capture.json'
    if not cfgp.exists():
        return None
    sids = json.loads(cfgp.read_text()).get('same1620') or []
    out = {}
    for w in (1440, 390):
        for sid in sids:
            a, b = caps / f's1620-{w}-{sid}-before.png', caps / f's1620-{w}-{sid}-after.png'
            out[f'{w} {sid}'] = diff_stats(a, b) if a.exists() and b.exists() else None
    return out


def sec_weight(rep, before, pages, same1620=None):
    w = rep['weight']
    proj = w['projection']
    built, built0 = proj['phase_4_built'], before['weight']['projection']['phase_4_built']
    page, page0 = rep['bytes'], before['bytes']
    lim = w['limit']
    S = ['<section id="weight"><h2>The page’s weight</h2>', '<div class="facts">',
         f'<div class="fact"><b>{n(page0)}</b><span>bytes at chat 13b’s close</span></div>',
         f'<div class="fact"><b>{n(page)}</b><span>bytes today ({signed(page - page0)})</span></div>',
         f'<div class="fact"><b>{n(built["23"]["bytes"])}</b><span>bytes in chapter 23, of its {n(built["23"]["allocation"])}</span></div>',
         f'<div class="fact"><b>{proj["projected_bytes"] / 1e6:.2f} MB</b><span>the page projected with every chapter still to come; the limit is 16 MB</span></div>',
         '</div>',
         f'<p>Every figure here is read from a strict build’s report: chat 13b’s closing tree, commit {BEFORE_COMMIT}, and the '
         f'board builder’s strict build of today’s tree, made {BUILT}. Today’s page holds {n(len(rep["chapters"]))} chapters, '
         f'{n(rep["rules"])} rules and {n(rep["specimens_placed"])} specimens, against {n(before["rules"])} rules and '
         f'{n(before["specimens_placed"])} specimens at chat 13b’s close.</p>',
         '<h3>Chapters 22 and 23 against their allocations</h3><div class="tablewrap"><table class="narrow stack">'
         '<thead><tr><th>Chapter</th><th class="num">Chat 13b’s close</th><th class="num">Today</th><th class="num">Allocation</th>'
         '<th class="num">Room</th></tr></thead><tbody>']
    names = {'22': 'Newsletter and email', '23': 'Social and video'}
    for c in ('22', '23'):
        b, b0 = built[c], built0[c]
        S.append(f'<tr><th scope="row">{c}, {e(names[c])}</th><td class="num" data-k="Chat 13b’s close">{n(b0["bytes"])}</td>'
                 f'<td class="num" data-k="Today">{n(b["bytes"])}</td><td class="num" data-k="Allocation">{n(b["allocation"])}</td>'
                 f'<td class="num" data-k="Room">{signed(b["room"])}</td></tr>')
    S.append('</tbody></table></div>')
    d23 = built['23']['bytes'] - built0['23']['bytes']
    d22 = built['22']['bytes'] - built0['22']['bytes']
    st, st0 = styles(rep), styles(before)
    parts = [f'Chapter 23 {grew(d23)} with its new rules and their frames']
    if 'document' in st and 'document' not in st0:
        parts[0] += f', the document style’s {n(st["document"][0])} bytes among them'
    parts.append(f'chapter 22 {grew(d22)}' if d22 else 'chapter 22 weighs what it did')
    S.append('<p>' + ', and '.join(parts) + '. Only the page’s 16 MB is fixed, and an allocation moves as content needs it, '
             'so nothing is cut to meet a figure (DR-271, your rule on weight).</p>')
    others = []
    for c in ('16', '20', '21'):
        dv = built[c]['bytes'] - built0[c]['bytes']
        if dv == 0:
            others.append((c, 0, ''))
            continue
        why = ''
        sa, sb = scope_lists(pages[0], c), scope_lists(pages[1], c)
        grown = sum(map(len, sb)) - sum(map(len, sa))
        if len(sa) == len(sb) and grown == dv:
            added = sorted(set(re.findall(r'data-specimen="([^"]+)"', ''.join(sb))) - set(re.findall(r'data-specimen="([^"]+)"', ''.join(sa))))
            ch23 = [x for x in added if x.startswith('s-23-')]
            if added and len(ch23) == len(added):
                why = (f' in a plate style the page draws once for many plates, whose list of the plates it serves now names '
                       f'{num(len(ch23))} of chapter 23’s new plates')
        if c == '16' and 'video-frame' in st and 'video-frame' in st0 and st['video-frame'][0] - st0['video-frame'][0] == dv:
            why = (f', all of it the video frames’ style, which A38’s rules joined and which weighs in chapter 16, the first '
                   f'chapter to draw it ({n(st0["video-frame"][0])} bytes then, {n(st["video-frame"][0])} now)')
        others.append((c, dv, why))
    same = [c for c, dv, _ in others if dv == 0]
    moved = [(c, dv, why) for c, dv, why in others if dv]
    txt = []
    if len(same) == 1:
        txt.append(f'Chapter {same[0]} weighs what it did at chat 13b’s close, to the byte.')
    elif same:
        txt.append(f'Chapters {", ".join(same[:-1])} and {same[-1]} weigh what they did at chat 13b’s close, to the byte.')
    for c, dv, why in moved:
        txt.append(f'Chapter {c} {grew(dv)}{why}.')
    if moved:
        txt.append('Both are build attributions: the build counts a shared style in the first chapter that draws it, so '
                   'chapters 16 and 20 now carry bytes that serve chapter 23’s new plates.')
        eq = [c for c in ('16', '20') if c in [m[0] for m in moved]]
        same_markup = []
        for c in eq:
            ta, tb = (Path(p).read_text(encoding='utf-8') for p in pages)
            sa, sb = (chapter_markup(t, c) for t in (ta, tb))
            if sa == sb:
                same_markup.append(f'chapter {c}’s markup on the page is the same byte for byte')
            elif re.sub(r'<style>@scope \([^)]*\)\{', '', sa) == re.sub(r'<style>@scope \([^)]*\)\{', '', sb):
                same_markup.append(f'chapter {c}’s differs only in that list')
        if same_markup:
            txt.append(same_markup[0][0].upper() + same_markup[0][1:] + (', and ' + ', and '.join(same_markup[1:]) if same_markup[1:] else '') + '.')
        if same1620:
            got = [v for v in same1620.values() if v is not None]
            ok = [v for v in got if v.get('changed') == 0]
            plates = len(same1620) // 2
            if got and len(got) == len(same1620):
                txt.append(f'The board builder captured all {n(plates)} plates of chapters 16 and 20 from chat 13b’s page and '
                           f'today’s at 1440 and 390 px, each lifted to the same whole pixel in both pages: '
                           + ('every one matches pixel for pixel, so no pixel in either approved chapter moved.' if len(ok) == len(got)
                              else f'{n(len(ok))} of {n(len(got))} captures match pixel for pixel.'))
    S.append('<p>' + ' '.join(txt) + '</p>')
    fc = w['forecast']
    lo, mid, hi = (fc['projection_with_forecast'][x] for x in ('low', 'mid', 'high'))
    t = fc['totals']
    over = proj['projected_bytes'] - int(proj['budget'])
    unb = ', '.join(sorted(proj['unbuilt']))
    unb = unb.rsplit(', ', 1)
    unb = ' and '.join(unb)
    S.append('<h3>The projection</h3>'
             f'<p>The build projects the finished page at {n(proj["projected_bytes"])} bytes: today’s page, chapters {unb} at '
             'their allocations, and the room left in chapters 22 and 23, which the projection holds while they are in progress. '
             + (f'That is {n(over)} bytes past the 15.5 MB line, where the build gives its early warning, and '
                if over > 0 else f'That is {n(-over)} bytes under the 15.5 MB line, where the build gives its early warning, and ')
             + f'{n(lim - proj["projected_bytes"])} under 16 MB.</p>')
    S.append('<p>Beside it the forecast measures units on today’s page, such as a rule’s words and frames or a renderer’s style, '
             'and prices chapters 22 to 25, 27 and 28 with them. Put in place of the allocations, it gives three pages:</p>')
    S.append('<div class="tablewrap"><table class="narrow stack"><thead><tr><th>Forecast</th><th class="num">Six chapters</th>'
             '<th class="num">The page</th><th class="num">Room under 16 MB</th></tr></thead><tbody>')
    for word, key, v in (('Low', 'low', lo), ('Middle', 'mid', mid), ('High', 'high', hi)):
        S.append(f'<tr><th scope="row">{word}</th><td class="num" data-k="Six chapters">{n(t[key])}</td><td class="num" data-k="The page">{n(v)}</td>'
                 f'<td class="num" data-k="Room under 16 MB">{signed(lim - v)}</td></tr>')
    S.append(f'<tr><th scope="row">The allocations</th><td class="num" data-k="Six chapters">{n(fc["allocated"])}</td>'
             f'<td class="num" data-k="The page">{n(proj["projected_bytes"])}</td>'
             f'<td class="num" data-k="Room under 16 MB">{signed(lim - proj["projected_bytes"])}</td></tr>')
    S.append('</tbody></table></div>')
    if hi > lim:
        S.append(f'<p>In the high case the page passes 16 MB by {n(hi - lim)} bytes, as it did at board 1. The two reserves '
                 'your board 1 answer held, the latin-ext faces and the compressed frames, would answer it then.</p>')
    S.append('</section>')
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


def faces(now_page):
    """The guide's own Inter and Inter Tight, latin range, as embedded data URIs read from the strict page."""
    t = Path(now_page).read_text(encoding='utf-8')
    m = re.search(r'<style id="oa-fonts">(.*?)</style>', t, re.S)
    if not m:
        sys.exit('the strict page carries no embedded faces')
    keep = []
    for f in re.finditer(r'@font-face\{.*?\}', m.group(1), re.S):
        b = f.group(0)
        if ("'Inter'" in b or "'Inter Tight'" in b) and 'U+0000-00FF' in b:
            keep.append(b)
    if len(keep) != 2:
        sys.exit(f'expected the latin faces of Inter and Inter Tight, found {len(keep)}')
    return ''.join(keep)


BUILT = ''
DRAFT = ''


def page(body, rep, font_css, n_pics):
    css = CSS
    for k, v in tokens().items():
        css = css.replace('{' + k + '}', v)
    draft = (f'<div class="draft" role="note"><b>Draft.</b> {e(DRAFT)}</div>' if DRAFT else '')
    # The Artifact publish wraps the file in its own document skeleton (doctype, charset, viewport), so the file starts
    # with its title, the viewport-fit promise its max() side gutters keep, and the style
    return ('<title>Chat 14 Progress</title>\n<meta name="claude:viewport-fit-sides" content="cover">\n'
            f'<style>{font_css}{css}</style>\n<div class="wrap" lang="en">'
            '<header class="mast"><span class="word" role="img" aria-label="Oath &amp; Action">OATH<span class="amp">&amp;</span>ACTION</span>'
            '<span class="kick">Edition 06 · Phase 4 · Chat 14 · December 1, 2026</span></header><main>' + draft +
            '<h1>Chat 14: the closing check passes, and chapter 23 draws YouTube, TikTok, LinkedIn and the video frames</h1>'
            '<p class="lede">The quick check that failed at chat 13b’s close now passes, and chapter 23 holds its last three '
            'channels and the video frames they share. Nothing here asks you for a decision. The review, the scores and the '
            'questions come on Phase 4 board 2, in chat 14b.</p>'
            '<nav class="toc" aria-label="On this board"><ol>'
            '<li><a href="#check">The closing check</a></li><li><a href="#channels">Chapter 23’s new channels</a></li>'
            '<li><a href="#board2">Shown again on board 2</a></li><li><a href="#weight">The page’s weight</a></li></ol></nav>'
            + body +
            f'</main><footer class="foot"><p>Built by <code>work/build/scripts/phase-4/chat_14_progress_build.py</code> from the '
            f'kit’s exports, chat 13b’s closing tree (commit {BEFORE_COMMIT}), the board builder’s strict build of today’s tree '
            f'({n(rep["bytes"])} bytes, {e(BUILT)}), the quick check’s kept results and the studio’s notes, with {n_pics} pictures '
            'beside it as lossless WebP. Board builder’s notes: <code>work/handoffs/phase-4/20261201_Chat-14-Board-Builder-Notes.md</code>.</p>'
            '</footer></div>\n')


# ================================================================ checks on the written page

BANNED = (r'\b(genuinely|really|truly|actually|simply|just|leverage[sd]?|underscores?|reflects?|very|extremely|'
          r'incredibly|seamless(ly)?|robust|delve|literally|definitely|totally|absolutely|basically|essentially)\b')
GENDERED = r'\b(he|she|him|his|her|hers|himself|herself)\b'
ASKING = (r'\b(you (?:can|could|may|might|should|will) (?:decide|choose|pick|approve)|your (?:decision|choice|call|approval)|'
          r'please|let us know|tell us|do you|would you|should we|which do you|we recommend|our recommendation)\b')
# every studio code a reader meets, with the words that must sit beside its first use in the board's own words
CODE_RE = (r'\b(DR-\d+|D[0-9]-\d+|QC13b-\d|DQ-\d|AL-\d+|DL14-\d+|EQ14-\d|EV14-\d|SO-\d+|BB14-\d|CD12b-S\d|CL12b-\d|'
           r'H\d\d|W\d\d|C1|A\d\d|S\d\d)\b')
CODE_WORDS = {
    'QC13b-1': 'failures', 'QC13b-2': '“The studio”', 'QC13b-3': 'hatch pattern', 'QC13b-4': 'source line',
    'QC13b-5': 'tagline', 'QC13b-6': 'failures', 'DR-350': 'source line', 'DR-351': 'story', 'DR-271': 'rule on weight',
    'A22': 'avatar', 'A27': 'share image', 'A30': 'X’s header', 'A33': 'card', 'A36': 'story', 'A37': 'link post',
    'A38': 'video frames', 'A39': 'YouTube', 'A40': 'TikTok', 'A41': 'cover', 'A43': 'document',
    'S04': 'reported voting', 'S95': 'imprisonment', 'S18': 'household income', 'S20': 'homeownership', 'S76': 'House campaigns',
}


def prose_and_alts(page_html):
    t = re.sub(r'<style.*?</style>', ' ', page_html, flags=re.S)
    t = re.sub(r'<title>.*?</title>', ' ', t, flags=re.S)
    t = re.sub(r'<pre.*?</pre>', ' ', t, flags=re.S)
    t = re.sub(r'<code>.*?</code>', ' ', t, flags=re.S)
    alts = [html.unescape(a) for a in re.findall(r'\balt="([^"]*)"', t)]
    t = re.sub(r'<img\b[^>]*>', ' ', t)
    legends = ' '.join(html.unescape(re.sub(r'<[^>]+>', ' ', x)) for x in re.findall(r'<ol class="lg">.*?</ol>', t, flags=re.S))
    t = re.sub(r'<ol class="lg">.*?</ol>', ' ', t, flags=re.S)
    prose = html.unescape(re.sub(r'<[^>]+>', ' ', t))
    return re.sub(r'\s+', ' ', prose), re.sub(r'\s+', ' ', ' '.join(alts) + ' ' + legends)


def check(page_html):
    problems, notes = [], []
    if re.search(r'\{\{|\{[a-z_]+\}', re.sub(r'<style.*?</style>', '', page_html, flags=re.S)):
        problems.append('an unfilled placeholder is on the page')
    if '—' in page_html or '–' in page_html:
        problems.append('an em or en dash is on the page')
    prose, kit = prose_and_alts(page_html)
    bad = re.findall(BANNED, prose, re.I)
    if bad:
        problems.append(f'filler or corporate words: {sorted(set(b[0] if isinstance(b, tuple) else b for b in bad))}')
    kbad = re.findall(BANNED, kit, re.I)
    if kbad:
        notes.append(f'in the kit’s alts and legends (not the board’s words): {sorted(set(b[0] if isinstance(b, tuple) else b for b in kbad))}')
    g = re.findall(GENDERED, prose, re.I)
    if g:
        problems.append(f'gendered pronouns: {sorted(set(g))}')
    ask = re.findall(ASKING, prose, re.I)
    if ask:
        problems.append(f'a request for a decision: {sorted(set(a if isinstance(a, str) else a[0] for a in ask))}')
    q = [prose[max(0, m.start() - 40):m.start() + 2] for m in re.finditer(r'\?(?!”)', prose)]
    if q:
        problems.append(f'a question in the board’s own words: {q[:3]}')
    for code in sorted(set(re.findall(CODE_RE, prose))):
        if code not in CODE_WORDS:
            problems.append(f'a code with no words on record: {code}')
            continue
        i = prose.find(code)
        window = prose[max(0, i - 160): i + 220]
        if CODE_WORDS[code].lower() not in window.lower():
            problems.append(f'{code} first appears without its words ("{CODE_WORDS[code]}")')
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
    straight = re.findall(r"[A-Za-z]'[A-Za-z]", prose + ' ' + kit)
    if straight:
        problems.append(f'a straight apostrophe in the text: {straight[:5]}')
    return problems, notes


CSS = r'''
:root {
  --ground: {newsprint};   /* oa.color.palette.newsprint */
  --ink: {charcoal};       /* oa.color.palette.charcoal */
  --quiet: {deep_stone};   /* oa.color.derived.deep-stone */
  --rule: {stone};         /* oa.color.palette.stone */
  --red: {red};            /* oa.color.palette.pillar-red: the wordmark's ampersand only */
  --card: {tint_white};    /* oa.color.tint.white-n55 */
  --focus: {verdigris};    /* oa.color.palette.verdigris */
  --pic: #DCD9D2;          /* the ground behind a picture while it loads */
  --display: "Inter Tight", "Inter", system-ui, sans-serif;
  --text: "Inter", system-ui, -apple-system, "Segoe UI", sans-serif;
}
@media (prefers-color-scheme: dark) { :root:not([data-theme="light"]) {
  --ground: {charcoal}; --ink: {newsprint}; --quiet: {dim_newsprint}; --rule: {prussian_n56}; --card: #1E1F21;
  --focus: #7FB3A9; --pic: #2A2B2D; color-scheme: dark } }
:root[data-theme="dark"] {
  --ground: {charcoal}; --ink: {newsprint}; --quiet: {dim_newsprint}; --rule: {prussian_n56}; --card: #1E1F21;
  --focus: #7FB3A9; --pic: #2A2B2D; color-scheme: dark }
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
h1 { font: 800 clamp(32px, 5.6vw, 56px)/1.05 var(--display); letter-spacing: -0.02em; margin: 32px 0 16px; text-wrap: balance; max-width: 26ch }
h2 { font: 800 clamp(26px, 3.6vw, 36px)/1.1 var(--display); letter-spacing: -0.015em; margin: 72px 0 12px; padding-top: 16px; border-top: 3px solid var(--ink); text-wrap: balance }
h3 { font: 800 clamp(20px, 2.2vw, 24px)/1.2 var(--display); letter-spacing: -0.01em; margin: 48px 0 8px; text-wrap: balance }
h4 { font: 700 13px/1.3 var(--text); letter-spacing: 0.06em; text-transform: uppercase; color: var(--quiet); margin: 32px 0 8px }
p { margin: 0 0 12px; max-width: 46rem }
.lede { font-size: 19px; line-height: 1.5 }
.note { font-size: 14px; color: var(--quiet) }
.draft { border: 2px solid var(--ink); padding: 12px 16px; margin: 24px 0 0; max-width: 46rem; font-size: 15px }
code { font: 400 0.9em/1.4 ui-monospace, "SF Mono", Menlo, Consolas, monospace; overflow-wrap: anywhere }
pre.vtt { max-width: 46rem; max-height: 28rem; overflow: auto; background: var(--card); border: 1px solid var(--rule); padding: 12px 16px; margin: 12px 0; font-size: 14px; white-space: pre-wrap }
nav.toc ol { list-style: none; padding: 0; margin: 16px 0 0; display: flex; flex-wrap: wrap; gap: 8px 20px; font-size: 15px }
figure { margin: 0; min-width: 0 }
.pic { flex: 0 1 auto; width: max(var(--w), min(240px, 100%)); max-width: 100% }
.pic img { display: block; width: 100%; height: auto; border: 1px solid var(--rule); background: var(--pic) }
.pic .imglink, .pic .swbox, .pic > img { width: var(--w); max-width: 100% }
.pic img.px { image-rendering: pixelated }
.pic .imglink { display: block }
.swbox { position: relative }
.swbox .ov { position: absolute; inset: 0; visibility: hidden; pointer-events: none; background: transparent }
.sw:has(.swl input:checked) .swbox .ov { visibility: visible }
.swl { display: inline-flex; align-items: center; gap: 8px; min-height: 24px; margin-top: 8px; font: 600 14px/1.3 var(--text); cursor: pointer }
.swl input { width: 18px; height: 18px; margin: 0; accent-color: var(--ink) }
ol.lg { list-style: none; padding: 0; margin: 8px 0 0; display: none; gap: 4px; font-size: 14px; max-width: 46rem }
.sw:has(.swl input:checked) ol.lg { display: grid }
ol.lg li { display: flex; gap: 8px; align-items: baseline }
.lgn { flex: none; display: inline-block; min-width: 22px; text-align: center; font: 700 12px/1 var(--text); border: 1px solid currentColor; padding: 3px 4px }
.lgn:empty { display: none }
figcaption { font-size: 14px; color: var(--quiet); margin-top: 8px; max-width: 46rem }
.label { display: inline-block; font: 700 12px/1 var(--text); letter-spacing: 0.06em; text-transform: uppercase; border: 1px solid currentColor; padding: 3px 6px; margin: 0 6px 4px 0; color: var(--ink) }
.cmp { display: flex; flex-wrap: wrap; gap: 28px 32px; align-items: flex-start; margin: 20px 0 8px }
.two { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 28px 32px; align-items: start; margin: 20px 0 8px }
.two .pic { width: auto }
@media (max-width: 600px) { .two { grid-template-columns: minmax(0, 1fr) } }
.strip { display: grid; grid-template-columns: repeat(auto-fill, minmax(min(100%, 150px), 216px)); gap: 16px; margin: 20px 0 4px }
.strip .pic { width: auto }
.strip .pic .imglink { width: 100% }
.strip figcaption { margin-top: 4px }
.facts { display: grid; grid-template-columns: repeat(auto-fit, minmax(min(200px, 100%), 1fr)); gap: 16px; margin: 20px 0 }
.fact { border-top: 3px solid var(--ink); padding-top: 10px; min-width: 0 }
.fact b { display: block; font: 800 30px/1.05 var(--display); font-variant-numeric: tabular-nums }
.fact span { font-size: 14px; color: var(--quiet) }
.slot { border: 2px dashed var(--rule); padding: 16px 20px; margin: 16px 0; max-width: 46rem }
.slot .slot-k { font: 700 13px/1.3 var(--text); letter-spacing: 0.06em; text-transform: uppercase; color: var(--quiet); margin-bottom: 6px }
.slot p:last-child { margin: 0 }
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
.foot { margin-top: 72px; padding-top: 16px; border-top: 1px solid var(--rule); font-size: 14px; color: var(--quiet) }
'''


# ================================================================ the page in a browser

VERIFY_JS = r'''// Chat 14's progress board in one browser: sideways scroll, broken pictures, each safe-area view over its picture.
const { chromium } = require('playwright');
const fs = require('fs');
const path = require('path');
const cfg = JSON.parse(fs.readFileSync(process.argv[2], 'utf8'));
(async () => {
  const browser = await chromium.launch();
  const out = {};
  try {
    for (const [name, width, height, scheme] of [['1440-light', 1440, 900, 'light'], ['390-light', 390, 844, 'light'], ['390-dark', 390, 844, 'dark']]) {
      const ctx = await browser.newContext({ viewport: { width, height }, deviceScaleFactor: 1, colorScheme: scheme });
      const page = await ctx.newPage();
      const failed = [];
      page.on('requestfailed', (r) => failed.push(r.url().slice(-80)));
      await page.goto('file://' + cfg.page, { waitUntil: 'load', timeout: 120000 });
      await page.screenshot({ path: path.join(cfg.shots, `${name}-top.png`) });
      await page.evaluate(() => { document.querySelectorAll('details').forEach((d) => { d.open = true; });
        document.querySelectorAll('img').forEach((i) => { i.loading = 'eager'; });
        document.querySelectorAll('.swl input').forEach((i) => { i.checked = true; }); });
      await page.evaluate(async () => { for (let y = 0; y < document.documentElement.scrollHeight; y += 800) { window.scrollTo(0, y); await new Promise((r) => setTimeout(r, 15)); } window.scrollTo(0, 0); });
      await page.waitForFunction(() => [...document.images].every((i) => i.complete), null, { timeout: 120000 });
      const r = await page.evaluate(() => {
        const de = document.documentElement;
        const wide = [...document.querySelectorAll('body *')].filter((el) => { const b = el.getBoundingClientRect(); return b.right > de.clientWidth + 0.5 && !el.closest('.tablewrap, pre'); })
          .slice(0, 8).map((el) => el.tagName + '.' + el.className + ' ' + Math.round(el.getBoundingClientRect().right));
        const imgs = [...document.images];
        const broken = imgs.filter((i) => !i.naturalWidth).map((i) => i.getAttribute('src'));
        let off = 0, pairs = 0;
        document.querySelectorAll('.swbox').forEach((b) => { const base = b.querySelector('img:not(.ov)'), ov = b.querySelector('img.ov'); if (!ov) return; pairs++;
          const x = base.getBoundingClientRect(), y = ov.getBoundingClientRect();
          off = Math.max(off, Math.abs(x.left - y.left), Math.abs(x.top - y.top), Math.abs(x.width - y.width), Math.abs(x.height - y.height)); });
        const lgShown = [...document.querySelectorAll('ol.lg')].filter((l) => getComputedStyle(l).display !== 'none').length;
        return { scrollWidth: de.scrollWidth, clientWidth: de.clientWidth, height: de.scrollHeight, wide, images: imgs.length, broken,
          overlays: pairs, overlayOffPx: +off.toFixed(2), legends: document.querySelectorAll('ol.lg').length, legendsShown: lgShown,
          inter: document.fonts.check('400 16px "Inter"'), interTight: document.fonts.check('800 20px "Inter Tight"'),
          bg: getComputedStyle(document.body).backgroundColor };
      });
      r.failed = failed;
      for (const id of ['check', 'channels', 'board2', 'weight']) {
        await page.evaluate((id) => document.getElementById(id).scrollIntoView(), id);
        await page.waitForTimeout(100);
        await page.screenshot({ path: path.join(cfg.shots, `${name}-${id}.png`) });
      }
      out[name] = r;
      await ctx.close();
    }
  } finally { await browser.close(); }
  fs.writeFileSync(path.join(cfg.shots, 'verify.json'), JSON.stringify(out, null, 1));
  console.log(JSON.stringify(out, null, 1));
})().catch((err) => { console.error(err); process.exit(1); });
'''


def verify(args):
    if not gate_ok():
        sys.exit('the browser gate says wait; run it again later')
    vdir = BB / 'verify'
    shots = vdir / 'shots'
    shots.mkdir(parents=True, exist_ok=True)
    body = PAGE.read_text(encoding='utf-8')
    wrapped = ('<!doctype html><html lang="en"><head><meta charset="utf-8">'
               '<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">'
               f'<base href="file://{OUT}/">'
               '<style>:root{color-scheme:light;padding-top:env(safe-area-inset-top);padding-bottom:env(safe-area-inset-bottom)}'
               'body{margin:0;font:14px system-ui,sans-serif}img{max-width:100%}[hidden]{display:none!important}</style>'
               f'</head><body>{body}</body></html>')
    (vdir / 'wrapped.html').write_text(wrapped, encoding='utf-8')
    js = vdir / 'c14_verify.js'
    js.write_text(VERIFY_JS)
    cf = vdir / 'c14_verify.json'
    cf.write_text(json.dumps({'page': str(vdir / 'wrapped.html'), 'shots': str(shots)}))
    tmp = BB / 'tmp'
    tmp.mkdir(parents=True, exist_ok=True)
    r = subprocess.run(['node', str(js), str(cf)], cwd=ROOT / 'work/build', env=dict(os.environ, TMPDIR=str(tmp)))
    sys.exit(r.returncode)


# ================================================================ main

def main():
    global OUT, IMG, PAGE, BUILT, DRAFT
    ap = argparse.ArgumentParser()
    ap.add_argument('--capture', action='store_true')
    ap.add_argument('--verify', action='store_true')
    ap.add_argument('--caps', default=str(BB / 'caps'))
    ap.add_argument('--before', default=str(BB / 'before/guide.html'))
    ap.add_argument('--now', default=str(BB / 'now/guide.html'))
    ap.add_argument('--review', default=str(BB / 'review/review.html'))
    ap.add_argument('--report', default=str(BB / 'now/guide-Build-Report.json'))
    ap.add_argument('--before-report', default=str(BB / 'before/guide-Build-Report.json'))
    ap.add_argument('--out', default=str(OUT_DEFAULT))
    ap.add_argument('--only', default='')
    ap.add_argument('--draft', action='store_true')
    args = ap.parse_args()
    OUT = Path(args.out).resolve()
    IMG = OUT / 'img'
    PAGE = OUT / PAGE_NAME
    if args.capture:
        return capture(args)
    if args.verify:
        return verify(args)
    rep = json.loads(Path(args.report).read_text())
    before = json.loads(Path(args.before_report).read_text())
    if before.get('warnings'):
        sys.exit('the before report holds warnings: the board reads only strict builds that passed')
    if rep.get('warnings'):
        if not args.draft:
            sys.exit('the report holds warnings: the board reads only a strict build that passed (or pass --draft)')
        DRAFT = (f'This page reads a build of a tree still in progress, with {len(rep["warnings"])} warnings, so its figures '
                 'and pictures will change before the final board.')
    BUILT = when(rep['built'])
    caps = Path(args.caps)
    meta = json.loads((caps / 'caps.json').read_text()) if (caps / 'caps.json').exists() else {}
    OUT.mkdir(parents=True, exist_ok=True)
    if IMG.exists():
        shutil.rmtree(IMG)
    IMG.mkdir()
    results = {}
    kit = Kit(caps)
    kit.pdf = render_pdf(caps)
    same1620 = compare_1620(caps)
    results['same1620'] = same1620
    body = (sec_qc(caps, meta, results) + sec_ch23(kit) + sec_board2(kit)
            + sec_weight(rep, before, (args.before, args.now), same1620))
    out = page(body, rep, faces(args.now), len(SAVED))
    PAGE.write_text(out, encoding='utf-8')
    problems, notes = check(out)
    (caps / 'board-results.json').write_text(json.dumps({'pairs': results, 'exports': kit.checks}, indent=1, default=str))
    pics = sorted(IMG.iterdir())
    size = PAGE.stat().st_size + sum(p.stat().st_size for p in pics)
    print(f'wrote {PAGE} ({n(PAGE.stat().st_size)} bytes) and {len(pics)} pictures, {n(size)} bytes in all')
    for x in notes:
        print('NOTE:', x)
    if problems:
        for p in problems:
            print('CHECK:', p)
        sys.exit(1)
    print('checks: no em or en dash, no filler word, no gendered pronoun, no question or request, every code with its words, '
          'every picture present')


if __name__ == '__main__':
    main()
