// afterR_page.cjs (EG): the guide check's one test afterR, taken from guide_check.js as written and run alone on a built
// page at 1440 and 390 px (a targeted probe; the whole check is the main session's). Run from work/build.
const fs = require('fs'), path = require('path');
const { chromium } = require('playwright');
const GC = path.resolve('scripts/phase-2/guide_check.js');
const src = fs.readFileSync(GC, 'utf8');
const a = src.indexOf("const KERN_TABLE = "); const b = src.indexOf('\n}\n', src.indexOf('async function afterR(page, readers) {')) + 3;
const ROOT = path.resolve(__dirname === undefined ? '.' : path.dirname(GC), '../../../..');
const afterR = new Function('fs', 'path', 'ROOT', src.slice(a, b) + '\nreturn afterR;')(fs, path, ROOT);
(async () => {
  const browser = await chromium.launch();
  try {
    for (const width of [1440, 390]) {
      const ctx = await browser.newContext({ viewport: { width, height: width === 1440 ? 900 : 844 }, deviceScaleFactor: 1 });
      await ctx.addInitScript(() => { window.oaAid = 1; });
      const page = await ctx.newPage();
      await page.goto('file://' + path.resolve(process.argv[2]), { waitUntil: 'load', timeout: 180000 });
      await page.evaluate(async () => { await document.fonts.ready; await Promise.all([...document.fonts].map((f) => f.load().catch(() => null))); });
      await page.waitForTimeout(800);
      const t0 = Date.now();
      const r = await afterR(page, width === 1440);
      console.log(`${width} px: ${r.spans} r spans, ${r.capitals} before r, ${r.lines} text runs of the three styles, ${r.off} neutral at this width, ${r.kit} kit spans in frames, exempt ${JSON.stringify(r.exempt)}, left ${JSON.stringify(r.left)}, own lines read ${r.read ? r.readers.length : 'not at this width'}, PROBLEMS ${r.problems.length} (${((Date.now() - t0) / 1000).toFixed(1)} s)`);
      for (const p of r.problems.slice(0, 12)) console.log('   ', JSON.stringify(p).slice(0, 300));
      if (r.read) console.log('    words searched:', r.readers.reduce((n, x) => n + Object.keys(x.found || {}).length, 0), 'found whole:', r.readers.reduce((n, x) => n + Object.values(x.found || {}).filter(Boolean).length, 0), '; headings:', r.readers.filter((x) => x.role === 'heading').length);
      fs.writeFileSync(process.argv[3] + `-${width}.json`, JSON.stringify(r, null, 1));
      await ctx.close();
    }
  } finally { await browser.close(); }
})().catch((e) => { console.error('FAILED', e); process.exit(1); });
