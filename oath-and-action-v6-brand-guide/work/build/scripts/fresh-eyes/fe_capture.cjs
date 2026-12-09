// Fresh-eyes evidence pack capture, copied from work/build/scripts/phase-4/review_capture.cjs (chat 14b) and widened to every chapter.
// Run from work/build (playwright resolves there):
//   CH=03,04 node <scratch>/tools/fe_capture.cjs <page.html> <out folder> <mode> [<mode> ...]
// mode = <theme>-<dpr>x-<width>, e.g. newsprint-2x-1440, newsprint-2x-390, charcoal-1x-1440.
// Captures every plate (#fig-s-NN-*) of the chapters in CH (all when unset) as <out>/<theme>-<dpr>x-<width>/<specimen>.png.
// One browser, one tab; index.json lists each file with its box and any failure. Tall plates are cut at 16,000 px.
const { chromium } = require('playwright');
const fs = require('fs'), path = require('path');
const [, , PAGE, OUT, ...MODES] = process.argv;
const CH = (process.env.CH || '').split(',').filter(Boolean);
const idxPath = path.join(OUT, 'index.json');
const idx = fs.existsSync(idxPath) ? JSON.parse(fs.readFileSync(idxPath, 'utf8')) : {};
const save = () => fs.writeFileSync(idxPath, JSON.stringify(idx, null, 1));
const CALM = '.masthead,nav.rail,.chapter>.local-toc,.route-head,.rail-more{position:static!important}.skip{display:none!important}'
  + '*{animation:none!important;transition:none!important;caret-color:transparent!important}';
async function shot(page, sel, file) {
  const vp = page.viewportSize();
  const measure = () => page.evaluate((s) => { const e = document.querySelector(s); if (!e) return null;
    const r = e.getBoundingClientRect(); return { x: r.left + scrollX, y: r.top + scrollY, w: r.width, h: r.height }; }, sel);
  let box = await measure();
  if (!box || !box.w) return { missing: true };
  // A chart plate draws when it scrolls into view and grows, so scroll first, let the height settle, then size the window to it.
  let sy = 0, grew = false;
  for (let i = 0; i < 6; i++) {
    sy = await page.evaluate((y) => { window.scrollTo(0, Math.floor(y)); return window.scrollY; }, box.y);
    await page.waitForTimeout(i ? 250 : 350);
    let b2 = await measure();
    const need = Math.min(Math.ceil(b2.h) + 2, 16000);
    if (need > page.viewportSize().height) { await page.setViewportSize({ width: vp.width, height: need }); grew = true; await page.waitForTimeout(300); b2 = await measure(); }
    const steady = Math.abs(b2.h - box.h) <= 1 && Math.abs(b2.y - box.y) <= 1;
    box = b2;
    if (steady && i) break;
  }
  sy = await page.evaluate((y) => { window.scrollTo(0, Math.floor(y)); return window.scrollY; }, box.y);
  await page.waitForTimeout(150);
  box = await measure();
  const cur = page.viewportSize();
  const clip = { x: Math.max(0, box.x), y: box.y - sy, width: Math.min(Math.ceil(box.w), cur.width), height: Math.min(Math.ceil(box.h), cur.height - (box.y - sy)) };
  await page.screenshot({ path: file, clip, animations: 'disabled' });
  if (grew) await page.setViewportSize(vp);
  return { w: Math.round(clip.width), h: Math.round(clip.height), truncated: box.h > clip.height + 1 };
}
(async () => {
  const browser = await chromium.launch();
  for (const mode of MODES) {
    const [theme, dprs, ws] = mode.split('-'); const dpr = parseInt(dprs), width = parseInt(ws);
    const ctx = await browser.newContext({ viewport: { width, height: 1000 }, deviceScaleFactor: dpr, reducedMotion: 'reduce', colorScheme: 'light' });
    await ctx.addInitScript((t) => { try { localStorage.setItem('oa-theme', t); } catch (e) {} }, theme === 'charcoal' ? 'dark' : 'light');
    const page = await ctx.newPage();
    const t0 = Date.now();
    await page.goto('file://' + PAGE, { waitUntil: 'load', timeout: 300000 });
    if (theme === 'charcoal') await page.evaluate(() => { document.documentElement.setAttribute('data-oa-theme', 'dark');
      document.querySelectorAll('[data-oa-theme="light"]').forEach((e) => e.setAttribute('data-oa-theme', 'dark'));
      document.querySelectorAll('.plate-stage.oa-surface-newsprint').forEach((e) => { e.classList.remove('oa-surface-newsprint'); e.classList.add('oa-surface-charcoal'); }); });
    await page.addStyleTag({ content: CALM });
    await page.evaluate(() => document.fonts.ready);
    await page.waitForTimeout(500);
    const loaded = Date.now();
    let figs = await page.evaluate(() => [...document.querySelectorAll('[id^="fig-s-"]')].map((e) => e.id));
    if (CH.length) figs = figs.filter((id) => CH.includes(id.split('-')[2]));
    const dir = path.join(OUT, mode); fs.mkdirSync(dir, { recursive: true });
    let n = 0;
    for (const id of figs) {
      const name = id.replace(/^fig-/, ''); const key = `${mode}/${name}.png`;
      if (idx[key] && idx[key].w && !idx[key].truncated && fs.existsSync(path.join(dir, name + '.png'))) continue;
      try { idx[key] = await shot(page, '#' + id, path.join(dir, name + '.png')); } catch (e) { idx[key] = { error: String(e).slice(0, 200) }; }
      if (++n % 10 === 0) save();
    }
    idx[`_mode_${mode}_${CH.join('+') || 'all'}`] = { load_seconds: Math.round((loaded - t0) / 1000), seconds: Math.round((Date.now() - t0) / 1000), figures: figs.length, done: new Date().toISOString() };
    save();
    await ctx.close();
  }
  await browser.close();
})();
