// DV, Apply 1: every kit chart title in chapter 14 with its word count and the lines it takes at 1440 and 390 px.
//   node <this file> <page.html> <out.json>     (run from work/build)
const { chromium } = require('playwright');
const fs = require('fs');
const [, , PAGE, OUT] = process.argv;
(async () => {
  const browser = await chromium.launch(); const res = {};
  for (const width of [1440, 390]) {
    const ctx = await browser.newContext({ viewport: { width, height: 1000 }, deviceScaleFactor: 1, reducedMotion: 'reduce', colorScheme: 'light' });
    const page = await ctx.newPage();
    await page.goto('file://' + PAGE, { waitUntil: 'load', timeout: 300000 });
    await page.evaluate(() => document.fonts.ready);
    await page.waitForTimeout(500);
    const rows = await page.evaluate(() => [...document.querySelectorAll('#data-visualization figure.oac-fig')].map((f) => {
      const t = f.querySelector('.oac-title'); if (!t) return null;
      const cs = getComputedStyle(t), lh = parseFloat(cs.lineHeight), r = t.getBoundingClientRect();
      return { id: f.getAttribute('data-oa-chart-id'), fig: f.id, title: t.textContent, h: r.height, lh, lines: Math.round(r.height / lh), w: r.width, size: cs.fontSize };
    }).filter(Boolean));
    rows.forEach((r) => { const k = r.fig; res[k] = res[k] || { id: r.id, title: r.title, words: r.title.trim().split(/\s+/).length }; res[k]['lines' + width] = r.lines; res[k]['size' + width] = r.size; res[k]['w' + width] = Math.round(r.w); });
    await ctx.close();
  }
  await browser.close();
  fs.writeFileSync(OUT, JSON.stringify(res, null, 1));
  console.log('titles', Object.keys(res).length);
})().catch((e) => { console.error('FAIL', e); process.exit(1); });
