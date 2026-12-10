// DV, Apply 1: a chart plate's table, opened, at 1440 and 390 px (2x). Run from work/build.
//   node <this file> <page.html> <img folder> <Before|After> <chart>
const { chromium } = require('playwright');
const path = require('path');
const [, , PAGE, IMG, STATE, CH] = process.argv;
const CALM = '.masthead,nav.rail,.chapter>.local-toc,.route-head,.rail-more{position:static!important}.skip{display:none!important}'
  + '*{animation:none!important;transition:none!important;caret-color:transparent!important}';
(async () => {
  const browser = await chromium.launch();
  for (const width of [1440, 390]) {
    const ctx = await browser.newContext({ viewport: { width, height: 1000 }, deviceScaleFactor: 2, reducedMotion: 'reduce', colorScheme: 'light' });
    const page = await ctx.newPage();
    await page.goto('file://' + PAGE, { waitUntil: 'load', timeout: 300000 });
    await page.addStyleTag({ content: CALM });
    await page.evaluate(() => document.fonts.ready);
    const sel = '#fig-s-14-' + CH.toLowerCase();
    const box = async (s) => page.evaluate((q) => { const e = document.querySelector(q); if (!e) return null; const r = e.getBoundingClientRect(); return { x: r.left + scrollX, y: r.top + scrollY, w: r.width, h: r.height }; }, s);
    let last = null;
    for (let i = 0; i < 12; i++) {            // let the plate draw and settle
      const b = await box(sel); await page.evaluate((y) => window.scrollTo(0, Math.floor(y)), b.y); await page.waitForTimeout(350);
      const b2 = await box(sel); if (last && Math.abs(b2.h - last.h) <= 1 && Math.abs(b2.y - last.y) <= 1) break; last = b2;
    }
    const opened = await page.evaluate((q) => { const d = document.querySelector(q + ' details.oac-eq'); if (!d) return false; d.open = true; return true; }, sel);
    await page.waitForTimeout(500);
    const d = await box(sel + ' details.oac-eq'), f = await box(sel);
    await page.setViewportSize({ width, height: Math.min(16000, Math.ceil(d.h) + 200) });
    let d2 = null, f2 = null, sy = 0, prev = null, steady = 0;
    for (let i = 0; i < 20 && steady < 3; i++) {   // the page above may still draw: scroll, wait, and measure until it holds
      const cur = await box(sel + ' details.oac-eq');
      await page.evaluate((y) => window.scrollTo(0, Math.floor(y) - 20), cur.y); await page.waitForTimeout(400);
      d2 = await box(sel + ' details.oac-eq'); f2 = await box(sel); sy = await page.evaluate(() => scrollY);
      steady = prev && Math.abs(d2.y - prev.y) <= 1 && Math.abs(d2.h - prev.h) <= 1 && Math.abs(d2.y - sy - 20) <= 2 ? steady + 1 : 0; prev = d2;
    }
    const tw = await page.evaluate((q) => { const t = document.querySelector(q + ' .oac-tw'); return t ? { sw: t.scrollWidth, cw: t.clientWidth } : null; }, sel);
    await page.screenshot({ path: path.join(IMG, `20261210_${CH}-Table-${STATE}-${width}.png`), clip: { x: Math.max(0, f2.x), y: d2.y - sy - 8, width: Math.min(Math.ceil(f2.w), width), height: Math.ceil(d2.h) + 16 }, animations: 'disabled' });
    console.log(CH, STATE, width, 'opened', opened, 'table box', Math.round(d2.w), Math.round(d2.h), 'table scroll width against its frame', JSON.stringify(tw));
    await ctx.close();
  }
  await browser.close();
})().catch((e) => { console.error('FAIL', e); process.exit(1); });
