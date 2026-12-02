// Chat 14b's capture set for a review (work/build/scripts/phase-4/review_capture.cjs). Run from work/build (playwright resolves there):
//   node scripts/phase-4/review_capture.cjs <page.html> <out folder> <mode> [<mode> ...]
// mode = <theme>-<dpr>x-<width>, e.g. newsprint-1x-1440, charcoal-1x-390, newsprint-2x-390. Captures every plate
// (#fig-s-22-*, #fig-s-23-*; edit the two selectors below for other chapters) as <out>/<theme>-<dpr>x/<width>/<specimen>.png, and every whole rule at 1x 1440 and 390
// into <out>/<theme>-1x/rules-<width>/. One browser, one tab; index.json lists each file with its box and any failure.
const { chromium } = require('playwright');
const fs = require('fs'), path = require('path');
const [, , PAGE, OUT, ...MODES] = process.argv;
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
  const H = Math.min(Math.ceil(box.h) + 2, 16000);
  if (H > vp.height) { await page.setViewportSize({ width: vp.width, height: H }); await page.waitForTimeout(250); box = await measure(); }
  const sy = await page.evaluate((y) => { window.scrollTo(0, Math.floor(y)); return window.scrollY; }, box.y);
  await page.waitForTimeout(150);
  const b2 = await measure(); const dy = (b2.y - box.y); box = b2;
  const cur = page.viewportSize();
  const clip = { x: Math.max(0, box.x), y: box.y - sy, width: Math.min(Math.ceil(box.w), cur.width), height: Math.min(Math.ceil(box.h), cur.height - (box.y - sy)) };
  await page.screenshot({ path: file, clip, animations: 'disabled' });
  if (H > vp.height) await page.setViewportSize(vp);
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
    const figs = await page.evaluate(() => [...document.querySelectorAll('[id^="fig-s-22"],[id^="fig-s-23"]')].map((e) => e.id));
    const dir = path.join(OUT, `${theme}-${dpr}x`, String(width)); fs.mkdirSync(dir, { recursive: true });
    for (const id of figs) {
      const name = id.replace(/^fig-/, ''); const key = `${theme}-${dpr}x/${width}/${name}.png`;
      try { idx[key] = await shot(page, '#' + id, path.join(dir, name + '.png')); } catch (e) { idx[key] = { error: String(e).slice(0, 200) }; }
      save();
    }
    if (dpr === 1 && (width === 1440 || width === 390)) {
      const rules = await page.evaluate(() => [...document.querySelectorAll('[id^="rule-22-"],[id^="rule-23-"]')].filter((e) => /^rule-2[23]-\d+$/.test(e.id)).map((e) => e.id));
      const rdir = path.join(OUT, `${theme}-1x`, `rules-${width}`); fs.mkdirSync(rdir, { recursive: true });
      for (const id of rules) {
        const key = `${theme}-1x/rules-${width}/${id}.png`;
        try { idx[key] = await shot(page, '#' + id, path.join(rdir, id + '.png')); } catch (e) { idx[key] = { error: String(e).slice(0, 200) }; }
        save();
      }
    }
    idx[`_mode_${mode}`] = { seconds: Math.round((Date.now() - t0) / 1000), figures: figs.length, done: new Date().toISOString() };
    save();
    await ctx.close();
  }
  await browser.close();
})();
