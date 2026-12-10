// DV's chart capture for Apply 2, after apply1_dv_capture.cjs (V48's note: a chart plate draws as it scrolls into view and
// grows, so scroll first, wait until its height holds steady, then clip). One change from Apply 1's: before each picture
// the plate's top edge is set on a whole pixel (a spacer at the head of the page takes up the fraction), so two pages
// whose plates hold the same markup give the same pixels, whatever stands above the plate in each page.
// Run from work/build (playwright resolves there):
//   node <this file> <page.html> <board img folder> <scratch folder for whole plates> <Before|After> <chart>[,<chart>...]
// For each chart at 1440 and 390 px (2x): the plate from its top to the end of the source and credit lines as
//   <img>/20261210_<Chart>-<Before|After>-<width>.png, the table's head and first rows as ...-Table-..., and the whole
//   plate in the scratch folder. One browser, one tab at a time. index JSON beside the whole plates.
const { chromium } = require('playwright');
const fs = require('fs'), path = require('path');
const [, , PAGE, IMG, FULL, STATE, LIST] = process.argv;
const CHARTS = LIST.split(',');
const WIDTHS = (process.env.WIDTHS || '1440,390').split(',').map(Number);
const CALM = '.masthead,nav.rail,.chapter>.local-toc,.route-head,.rail-more{position:static!important}.skip{display:none!important}'
  + '*{animation:none!important;transition:none!important;caret-color:transparent!important}';
const idxPath = path.join(FULL, 'index-' + STATE + '.json');
const idx = fs.existsSync(idxPath) ? JSON.parse(fs.readFileSync(idxPath, 'utf8')) : {};
async function settle(page, sel) {
  const vp = page.viewportSize();
  const measure = () => page.evaluate((s) => { const e = document.querySelector(s); if (!e) return null;
    const r = e.getBoundingClientRect(); return { x: r.left + scrollX, y: r.top + scrollY, w: r.width, h: r.height }; }, sel);
  let box = await measure();
  if (!box || !box.w) return null;
  let steadyRuns = 0;
  for (let i = 0; i < 12; i++) {
    await page.evaluate((y) => { window.scrollTo(0, Math.floor(y)); }, box.y);
    await page.waitForTimeout(i ? 300 : 500);
    let b2 = await measure();
    const need = Math.min(Math.ceil(b2.h) + 40, 16000);
    if (need > page.viewportSize().height) { await page.setViewportSize({ width: vp.width, height: need }); await page.waitForTimeout(400); b2 = await measure(); }
    const steady = Math.abs(b2.h - box.h) <= 1 && Math.abs(b2.y - box.y) <= 1;
    box = b2;
    steadyRuns = steady ? steadyRuns + 1 : 0;
    if (steadyRuns >= 2) break;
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
    await page.waitForTimeout(600);
    for (const ch of CHARTS) {
      const id = 'fig-s-14-' + ch.toLowerCase(), sel = '#' + id;
      await page.setViewportSize({ width, height: 1000 });
      let box = await settle(page, sel);
      if (!box) { idx[`${ch}-${width}`] = { missing: true }; continue; }
      // the drawing must be there
      const drawn = await page.evaluate((s) => { const a = document.querySelector(s + ' [data-oa-art]'); return a ? a.querySelectorAll('svg').length : -1; }, sel);
      await page.evaluate((y) => { window.scrollTo(0, Math.floor(y)); }, box.y);
      await page.waitForTimeout(200);
      box = await settle(page, sel);
      // the plate's top on a whole pixel: a spacer at the head of the page takes up the fraction (tried three times)
      let frac = 0;
      for (let k = 0; k < 3; k++) {
        frac = await page.evaluate((s) => { const r = document.querySelector(s).getBoundingClientRect(); const top = r.top + scrollY; return top - Math.floor(top); }, sel);
        if (frac < 0.004 || frac > 0.996) break;
        await page.evaluate((f) => { let sp = document.getElementById('dv-snap'); if (!sp) { sp = document.createElement('div'); sp.id = 'dv-snap'; sp.style.height = '0px'; document.body.insertBefore(sp, document.body.firstChild); }
          sp.style.height = (parseFloat(sp.style.height) + (1 - f)) + 'px'; }, frac);
        await page.waitForTimeout(150);
        box = await settle(page, sel);
      }
      const geo = await page.evaluate((s) => {
        const f = document.querySelector(s), r = f.getBoundingClientRect();
        const q = (x) => { const e = f.querySelector(x); if (!e) return null; const b = e.getBoundingClientRect(); return { top: b.top + scrollY, bottom: b.bottom + scrollY, left: b.left + scrollX, right: b.right + scrollX }; };
        const art = f.querySelector('[data-oa-art]'); const svg = art && art.querySelector('svg');
        const rows = [...f.querySelectorAll('details.oac-eq tbody tr')];
        const r6 = rows.length ? rows[Math.min(rows.length, 6) - 1].getBoundingClientRect() : null;
        return { sy: scrollY, fig: { top: r.top + scrollY, bottom: r.bottom + scrollY, left: r.left + scrollX, right: r.right + scrollX },
          src: q('.oac-src'), eq: q('details.oac-eq'), art: q('[data-oa-art]'), title: q('.oac-title'), guide: q('.oac-guide'), measure: q('.oac-measure'), notes: q('[data-role="notes"]'),
          title_lh: (() => { const e = f.querySelector('.oac-title'); return e ? parseFloat(getComputedStyle(e).lineHeight) : null; })(),
          svg: svg ? { w: svg.getBoundingClientRect().width, h: svg.getBoundingClientRect().height, vb: svg.getAttribute('viewBox') } : null,
          row6: r6 ? r6.bottom + scrollY : null, rows: rows.length, doc: document.documentElement.scrollWidth, win: innerWidth };
      }, sel);
      const sy = geo.sy, pad = 16;
      const cw = Math.min(Math.ceil(geo.fig.right - geo.fig.left), width);
      const shoot = async (file, top, bottom) => {
        const vh = page.viewportSize().height;
        const clip = { x: Math.max(0, geo.fig.left), y: top - sy, width: cw, height: Math.min(Math.ceil(bottom - top), vh - (top - sy)) };
        await page.screenshot({ path: file, clip, animations: 'disabled' });
        return { w: clip.width, h: clip.height, cut: (bottom - top) > clip.height + 1 };
      };
      const out = { drawn, geo, frac };
      out.chart = await shoot(path.join(IMG, `20261210_${ch}-${STATE}-${width}.png`), geo.fig.top, Math.min(geo.fig.bottom, (geo.src ? geo.src.bottom : geo.fig.bottom) + pad));
      if (geo.eq && geo.rows) out.table = await shoot(path.join(FULL, `${ch}-Table-${STATE}-${width}.png`), geo.eq.top - 8, Math.min(geo.fig.bottom, (geo.row6 || geo.eq.bottom) + 8));
      out.whole = await shoot(path.join(FULL, `${ch}-Whole-${STATE}-${width}.png`), geo.fig.top, geo.fig.bottom);
      idx[`${ch}-${width}`] = out;
      fs.writeFileSync(idxPath, JSON.stringify(idx, null, 1));
    }
    await ctx.close();
  }
  await browser.close();
  console.log('done', STATE, CHARTS.join(','), WIDTHS.join(','));
})().catch((e) => { console.error('FAIL', e); process.exit(1); });
