// Apply 3, the identity designer's capture tool (December 15, 2026).
//
// One browser, one page at a time, closed when done. Run the browser gate first, on its own call (the brief's rule 8):
//   bash <scratch>/browsers.sh        and open a browser only on "OK to open one"
//   node work/build/scripts/apply/apply3_identity_capture.cjs <jobs.json>
//
// jobs.json is a list. Each job:
//   { "url": "file:///...", or "html": "/abs/path.html",
//     "width": 1440, "height": 900, "scale": 1 | 2, "scheme": "light" | "dark" (optional),
//     "media": "print" (optional), "wait": ms (optional),
//     "shots": [ { "out": "/abs/x.png", "selector": "#id" (optional), "clip": {x,y,width,height} (optional, CSS px),
//                  "full": true (optional), "scroll": "#id" (optional: scroll it to the top first) } ],
//     "eval": "js returning JSON" (optional), "eval_out": "/abs/x.json" (optional) }
// A PNG is stored at device pixels: a 1x capture at its own pixels, a 2x capture at twice the CSS size.
const fs = require('fs');
const path = require('path');
let chromium;
try { ({ chromium } = require('playwright')); } catch (e) { ({ chromium } = require(require.resolve('playwright', { paths: [process.cwd(), '/opt/node22/lib/node_modules'] }))); }

(async () => {
  const jobs = JSON.parse(fs.readFileSync(process.argv[2], 'utf8'));
  const browser = await chromium.launch();
  const log = [];
  try {
    for (const job of jobs) {
      const ctx = await browser.newContext({
        viewport: { width: job.width || 1440, height: job.height || 900 },
        deviceScaleFactor: job.scale || 1,
        colorScheme: job.scheme || 'light',
        forcedColors: job.forced ? 'active' : 'none',
      });
      const page = await ctx.newPage();
      const url = job.url || ('file://' + job.html);
      await page.goto(url, { waitUntil: 'load', timeout: 180000 });
      if (job.media) await page.emulateMedia({ media: job.media });
      await page.evaluate(() => document.fonts && document.fonts.ready);
      if (job.pre) await page.evaluate(job.pre);
      await page.waitForTimeout(job.wait || 150);
      for (const s of job.shots || []) {
        fs.mkdirSync(path.dirname(s.out), { recursive: true });
        if (s.scroll) await page.evaluate((sel) => { const e = document.querySelector(sel); if (e) e.scrollIntoView({ block: 'start' }); }, s.scroll);
        if (s.selector && s.page_clip) {
          // one picture of the whole page, cut at the element's own box: the page is never scrolled, so every element keeps
          // the place on the device's pixels that the layout gave it, and two blocks of one sheet are drawn alike
          const b = await page.evaluate((sel) => { const r = document.querySelector(sel).getBoundingClientRect(); return { x: r.left + scrollX, y: r.top + scrollY, width: r.width, height: r.height }; }, s.selector);
          const x = Math.floor(b.x), y = Math.floor(b.y);
          await page.screenshot({ path: s.out, fullPage: true, clip: { x, y, width: Math.ceil(b.x + b.width) - x, height: Math.ceil(b.y + b.height) - y } });
        } else if (s.selector) {
          const el = page.locator(s.selector).first();
          if (s.viewport_clip) {
            await el.scrollIntoViewIfNeeded();
            const b = await el.boundingBox();
            await page.screenshot({ path: s.out, clip: { x: Math.max(0, Math.floor(b.x)), y: Math.max(0, Math.floor(b.y)), width: Math.ceil(b.width), height: Math.min(Math.ceil(b.height), (job.height || 900) - Math.max(0, Math.floor(b.y))) } });
          } else {
            await el.screenshot({ path: s.out });
          }
        } else if (s.clip) {
          await page.screenshot({ path: s.out, clip: s.clip, fullPage: !!s.full });
        } else {
          await page.screenshot({ path: s.out, fullPage: !!s.full });
        }
        log.push(s.out);
      }
      if (job.eval) {
        const r = await page.evaluate(job.eval);
        if (job.eval_out) { fs.mkdirSync(path.dirname(job.eval_out), { recursive: true }); fs.writeFileSync(job.eval_out, JSON.stringify(r, null, 1)); }
        else console.log(JSON.stringify(r));
      }
      await ctx.close();
    }
  } finally {
    await browser.close();
  }
  console.log(`captured ${log.length} pictures`);
})().catch((e) => { console.error(e); process.exit(1); });
