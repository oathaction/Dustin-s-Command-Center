// plate_shot.cjs PAGE WIDTH DSF OUTDIR ID [ID...]: a figure of the guide's page (id="fig-<ID>"), scrolled into view and clipped in the viewport.
const { chromium } = require('playwright'); const fs = require('fs');
const [page_path, W, DSF, OUT, ...ids] = process.argv.slice(2);
const sleep = (ms) => new Promise((r) => setTimeout(r, ms));
(async () => {
  fs.mkdirSync(OUT, { recursive: true });
  const b = await chromium.launch();
  const c = await b.newContext({ viewport: { width: +W, height: 1000 }, deviceScaleFactor: +DSF });
  const p = await c.newPage();
  await p.goto('file://' + page_path, { waitUntil: 'load', timeout: 180000 });
  await sleep(4000);
  for (const id of ids) {
    const el = await p.$('#fig-' + id);
    if (!el) { console.log(id, 'NOT FOUND'); continue; }
    await el.evaluate((e) => e.scrollIntoView({ block: 'start' })); await sleep(1500);
    let h = await el.evaluate((e) => e.getBoundingClientRect().height);
    await p.setViewportSize({ width: +W, height: Math.min(Math.ceil(h) + 40, 4000) }); await sleep(800);
    await el.evaluate((e) => e.scrollIntoView({ block: 'start' })); await sleep(1200);
    const r = await el.evaluate((e) => { const q = e.getBoundingClientRect(); return { x: q.left, y: q.top, w: q.width, h: q.height }; });
    const clip = { x: Math.max(0, Math.floor(r.x)), y: Math.max(0, Math.floor(r.y)), width: Math.ceil(r.w), height: Math.min(Math.ceil(r.h), 4000) };
    await p.screenshot({ path: `${OUT}/${id}-${W}-${DSF}x.png`, clip });
    console.log(id, W, DSF, JSON.stringify(clip));
    await p.setViewportSize({ width: +W, height: 1000 });
  }
  await b.close();
})();
