// px.cjs: position test for s-20-6-correct at 390 px. One browser, one tab; both pages loaded in turn.
const fs = require('fs'), path = require('path');
const { chromium } = require('playwright');
const S = '/tmp/claude-0/s/631483370166/scratchpad';
const OUT = S + '/a3/PX/out';
const PAGES = { after: S + '/a3/EV/guide-after.html', start: S + '/build0/guide.html' };
const ID = 's-20-6-correct', W = 390;
const sleep = (ms) => new Promise((r) => setTimeout(r, ms));
fs.mkdirSync(OUT, { recursive: true });
const rec = {};
const log = (...a) => { console.log(...a); };

async function measure(page) {
  return page.evaluate((id) => {
    const e = document.querySelector(`[data-specimen="${id}"]`);
    const r = e.getBoundingClientRect(); const y = r.top + window.scrollY;
    const icons = [...e.querySelectorAll('.oa-app-frame svg')].slice(0, 400).map((s) => { const q = s.getBoundingClientRect(); return [+(q.left).toFixed(4), +(q.top + window.scrollY).toFixed(4), +q.width.toFixed(4), +q.height.toFixed(4)]; })
      .filter((a) => a[2] > 0);
    const frames = [...e.querySelectorAll('.oa-app-frame')].map((f) => { const q = f.getBoundingClientRect(); return [+q.left.toFixed(4), +(q.top + window.scrollY).toFixed(4), +q.width.toFixed(4), +q.height.toFixed(4)]; }).filter((a) => a[2] > 0);
    return { absY: +y.toFixed(4), frac: +(y - Math.floor(y)).toFixed(4), left: r.left, h: r.height, docH: document.documentElement.scrollHeight, frames, nIcons: icons.length, icons: icons.slice(0, 40) };
  }, ID);
}
// nudge stage top onto a whole pixel (as page_read.cjs), then shoot clipped in viewport
async function shoot(page, name, nudge = true) {
  const el = await page.$(`[data-specimen="${ID}"]`);
  await el.evaluate((e) => { e.style.position = ''; e.style.top = ''; });
  await el.evaluate((e) => e.scrollIntoView({ block: 'start' }));
  await sleep(300);
  if (nudge) {
    const f = await el.evaluate((e) => { const t = e.getBoundingClientRect().top + window.scrollY; return t - Math.floor(t); });
    await el.evaluate((e, f) => { if (f > 0.001) { e.style.position = 'relative'; e.style.top = (1 - f) + 'px'; } }, f);
  }
  await sleep(200);
  const m = await measure(page);
  const h = Math.ceil(m.h) + 200;
  await page.setViewportSize({ width: W, height: h });
  await sleep(600);
  await el.evaluate((e) => { const r = e.getBoundingClientRect(); window.scrollBy(0, Math.round(r.top) - 60); });
  await sleep(700);
  const r = await el.evaluate((e) => { const q = e.getBoundingClientRect(); return { x: q.left, y: q.top, w: q.width, h: q.height, sy: window.scrollY }; });
  const file = path.join(OUT, name + '.png');
  await page.screenshot({ path: file, clip: { x: Math.floor(r.x), y: Math.floor(r.y), width: Math.ceil(r.w), height: Math.ceil(r.h) }, timeout: 120000 });
  await page.setViewportSize({ width: W, height: 900 });
  await sleep(300);
  rec[name] = { ...m, icons: undefined, iconsHead: m.icons.slice(0, 12), viewTop: r.y, scrollY: r.sy };
  log(`shot ${name}: absY ${m.absY} frac ${m.frac} scrollY ${r.sy} docH ${m.docH}`);
}

(async () => {
  const browser = await chromium.launch();
  const ctx = await browser.newContext({ viewport: { width: W, height: 900 }, deviceScaleFactor: 1 });
  await ctx.addInitScript(() => { window.oaAid = 1; });
  const page = await ctx.newPage();
  try {
    let afterY = null;
    for (const side of ['after', 'start']) {
      await page.setViewportSize({ width: W, height: 900 });
      await page.goto('file://' + PAGES[side], { waitUntil: 'load', timeout: 300000 });
      await page.waitForFunction(() => !document.documentElement.classList.contains('oa-loading'), null, { timeout: 300000 });
      await sleep(1500);
      const el = await page.$(`[data-specimen="${ID}"]`);
      await el.evaluate((e) => e.scrollIntoView({ block: 'start' }));
      await sleep(500);
      rec[side + '-raw'] = await measure(page);
      log(side, 'raw', JSON.stringify({ ...rec[side + '-raw'], icons: rec[side + '-raw'].icons.slice(0, 8) }));
      await shoot(page, side + '-base');
      if (side === 'after') afterY = rec['after-raw'].absY;
      if (side === 'start') {
        // test 3: spacer above the plate so it sits at the after page's raw absolute y
        const d = afterY - rec['start-raw'].absY;
        await page.evaluate(([id, d]) => { const e = document.querySelector(`[data-specimen="${id}"]`); const sp = document.createElement('div'); sp.id = 'pxspacer'; sp.style.height = d + 'px'; e.parentNode.insertBefore(sp, e); }, [ID, d]);
        await sleep(800);
        const m = await measure(page);
        log('spacer', d, 'start now absY', m.absY, 'after raw', afterY);
        rec['start-spacer-raw'] = { d, absY: m.absY, frac: m.frac };
        await shoot(page, 'start-spacer');
        await page.evaluate(() => document.getElementById('pxspacer').remove());
        await sleep(800);
        await shoot(page, 'start-base2');
      }
      // test 2: hide every top-level section before chapter 20
      await page.evaluate(() => { const web = document.getElementById('web'); let s = web.previousElementSibling; while (s) { s.style.display = 'none'; s = s.previousElementSibling; } });
      await sleep(1500);
      rec[side + '-hidden-raw'] = await measure(page);
      log(side, 'hidden raw absY', rec[side + '-hidden-raw'].absY, 'frac', rec[side + '-hidden-raw'].frac);
      await shoot(page, side + '-hidden');
      await shoot(page, side + '-hidden-nonudge', false);
    }
  } finally {
    await page.close(); await ctx.close(); await browser.close();
    fs.writeFileSync(path.join(OUT, 'rec.json'), JSON.stringify(rec, null, 1));
  }
})();
