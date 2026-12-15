// DV's chart capture for Apply 3, after apply2_dv_capture.cjs (V48: a plate draws as it scrolls into view, so scroll first,
// wait until its box holds steady, set its top edge on a whole pixel, then clip). The three charts stand inside kit frames:
// S100 on page 10 and S110 on page 13 of the report reader in chapter 24's opener (the reader shows a page only after its
// thumbnail button is pressed), and S106 on the explainer's back in Rule 25.3's plate.
// Run from work/build (playwright resolves there), after the browser gate says "OK to open one":
//   node scripts/apply/apply3_dv_capture.cjs <page.html> <img folder> <Before|After> [widths, comma between]
// Writes <img>/20261215_<Name>-<Before|After>-<width>.png at 2x and <img>/dv-index-<state>.json. One browser, one tab.
const { chromium } = require('playwright');
const fs = require('fs'), path = require('path');
const [, , PAGE, IMG, STATE, WL] = process.argv;
const WIDTHS = (WL || '1440,390').split(',').map(Number);
const TARGETS = [
  { name: 'S100-Page-10', fig: '#fig-s-24-opener', frame: '[data-oa-page-frame="A44 p10"]', thumb: 10 },
  { name: 'S110-Page-13', fig: '#fig-s-24-opener', frame: '[data-oa-page-frame="A44 p13"]', thumb: 13 },
  { name: 'S106-Explainer-Back', fig: '#fig-s-25-3-correct', frame: '[data-oa-page-frame="A45 back"]' },
];
const CALM = '.masthead,nav.rail,.chapter>.local-toc,.route-head,.rail-more{position:static!important}.skip{display:none!important}'
  + '*{animation:none!important;transition:none!important;caret-color:transparent!important}';
const idxPath = path.join(IMG, 'dv-index-' + STATE.toLowerCase() + '.json');
const idx = fs.existsSync(idxPath) ? JSON.parse(fs.readFileSync(idxPath, 'utf8')) : {};
const box_of = (page, sel) => page.evaluate((s) => { const e = document.querySelector(s); if (!e) return null; const r = e.getBoundingClientRect(); return { x: r.left + scrollX, y: r.top + scrollY, w: r.width, h: r.height }; }, sel);
async function settle(page, sel, width) {
  let box = await box_of(page, sel);
  if (!box || !box.w) return null;
  let steady = 0;
  for (let i = 0; i < 14 && steady < 2; i++) {
    await page.evaluate((y) => window.scrollTo(0, Math.max(0, Math.floor(y) - 8)), box.y);
    await page.waitForTimeout(i ? 300 : 600);
    let b2 = await box_of(page, sel);
    const need = Math.min(Math.ceil(b2.h) + 60, 16000);
    if (need > page.viewportSize().height) { await page.setViewportSize({ width, height: need }); await page.waitForTimeout(400); b2 = await box_of(page, sel); }
    steady = Math.abs(b2.h - box.h) <= 0.5 && Math.abs(b2.y - box.y) <= 0.5 ? steady + 1 : 0;
    box = b2;
  }
  return box;
}
(async () => {
  const browser = await chromium.launch();
  for (const width of WIDTHS) {
    const ctx = await browser.newContext({ viewport: { width, height: 1000 }, deviceScaleFactor: 2, reducedMotion: 'reduce', colorScheme: 'light' });
    await ctx.addInitScript(() => { try { localStorage.setItem('oa-theme', 'light'); } catch (e) {} });
    const page = await ctx.newPage();
    await page.goto('file://' + PAGE, { waitUntil: 'load', timeout: 300000 });
    await page.addStyleTag({ content: CALM });
    await page.evaluate(() => document.fonts.ready);
    await page.waitForTimeout(800);
    for (const t of TARGETS) {
      const sel = `${t.fig} ${t.frame}`;
      await page.setViewportSize({ width, height: 1000 });
      const figbox = await settle(page, t.fig, width);
      if (!figbox) { idx[`${t.name}-${width}`] = { missing: 'figure' }; continue; }
      let pressed = null;
      if (t.thumb) {
        // the reader shows one page or one spread: press the page's own thumbnail button, then wait for its frame
        pressed = await page.evaluate(({ fig, n }) => { const b = [...document.querySelectorAll(fig + ' button.oa-spreads-thumb')].find((x) => (x.textContent || '').trim().split(/\s+/)[0] === String(n)); if (b && b.getBoundingClientRect().width > 0) { b.click(); return (b.textContent || '').trim(); }
          // a phone has no thumbnail strip: the "Go to page" select takes its place
          const g = document.querySelector(fig + ' select.oa-spreads-goto'); if (!g) return false;
          const o = [...g.options].find((x) => (x.textContent || '').trim().split(/\s+/)[0] === String(n) || x.value === String(n)); if (!o) return false;
          g.value = o.value; g.dispatchEvent(new Event('input', { bubbles: true })); g.dispatchEvent(new Event('change', { bubbles: true })); return 'select ' + (o.textContent || '').trim(); }, { fig: t.fig, n: t.thumb });
        await page.waitForTimeout(900);
      }
      let box = await settle(page, sel, width);
      if (!box) { idx[`${t.name}-${width}`] = { missing: 'frame', pressed }; continue; }
      let frac = 0;
      for (let k = 0; k < 3; k++) {
        frac = await page.evaluate((s) => { const r = document.querySelector(s).getBoundingClientRect(); const top = r.top + scrollY; return top - Math.floor(top); }, sel);
        if (frac < 0.004 || frac > 0.996) break;
        await page.evaluate((f) => { let sp = document.getElementById('dv-snap'); if (!sp) { sp = document.createElement('div'); sp.id = 'dv-snap'; sp.style.height = '0px'; document.body.insertBefore(sp, document.body.firstChild); }
          sp.style.height = (parseFloat(sp.style.height) + (1 - f)) + 'px'; }, frac);
        await page.waitForTimeout(150);
        box = await settle(page, sel, width);
      }
      const facts = await page.evaluate((s) => { const f = document.querySelector(s); const r = f.getBoundingClientRect();
        const charts = [...f.querySelectorAll('[data-part="chart"] svg')].map((v) => { const b = v.getBoundingClientRect(); return { vb: v.getAttribute('viewBox'), form: v.getAttribute('data-oa-form'), w: +b.width.toFixed(2), h: +b.height.toFixed(2), top: +(b.top - r.top).toFixed(2), left: +(b.left - r.left).toFixed(2) }; });
        return { sy: scrollY, left: r.left + scrollX, top: r.top + scrollY, w: r.width, h: r.height, native: [f.getAttribute('data-w'), f.getAttribute('data-h')], charts, doc: document.documentElement.scrollWidth, win: innerWidth }; }, sel);
      const file = path.join(IMG, `20261215_${t.name}-${STATE}-${width}.png`);
      const clip = { x: Math.max(0, Math.floor(facts.left)), y: Math.round(facts.top - facts.sy), width: Math.min(Math.ceil(facts.w), width), height: Math.ceil(facts.h) };
      await page.screenshot({ path: file, clip, animations: 'disabled' });
      idx[`${t.name}-${width}`] = { file: path.basename(file), pressed, frac: +frac.toFixed(4), clip, facts };
      fs.writeFileSync(idxPath, JSON.stringify(idx, null, 1));
    }
    await ctx.close();
  }
  await browser.close();
  console.log('done', STATE, WIDTHS.join(','), Object.keys(idx).length, 'entries');
})().catch((e) => { console.error('FAIL', e); process.exit(1); });
