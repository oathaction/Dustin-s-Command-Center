// The Apply 1 board's pictures (apply1_board_build.py --shoot before|after runs this file; it is not run by hand).
//
// node apply1_board_shots.cjs JOB.json
//
// JOB.json: { page, side: "before"|"after", aid: true|false, shots: [...], outdir, results }
// It opens one browser and one tab at a time, loads the guide's page once for each device scale the shots ask for,
// and writes one PNG a shot into outdir, then results (each shot's CSS size, the measures it asked for, and any target
// it could not find). It changes no file of the guide.
//
// A shot: { file, w, h, dsf, sel, at, offset, pad, maxh, steps, undo, measure, crop, fixed, fresh }
//   sel      the element whose box is the picture; with no sel the picture is the window itself
//   at       for a window picture: scroll this element to `offset` px under the window's top first (default: the top of the page)
//   pad      CSS px kept around the element (default 8)
//   maxh     the tallest picture taken of an element, from its top (default 1600)
//   steps    what a reader does first: {click}, {fill:[sel,text]}, {select:[sel,value]}, {focus}, {press}, {eval}, {wait}
//   undo     steps run after the picture, so the next shot meets the page as it loaded
//   measure  { name: selector } heights and widths to read into results, after the steps
//   also     a second element whose box joins the first
//   fixed    take the element where it stands at the top of the page, with no scroll (the masthead)
//   fresh    load the page again first, so the shot meets it as it loads
// The loading aid: with aid true the page loads as a reader's browser gets it (Engineer S's contract C4) and the
// script waits for the aid to finish before the first picture.
const fs = require('fs');
const path = require('path');
const { chromium } = require('playwright');

const sleep = (ms) => new Promise((r) => setTimeout(r, ms));

async function doSteps(page, steps) {
  for (const s of steps || []) {
    if (s.click) await page.click(s.click, { timeout: 8000 });
    else if (s.fill) { await page.fill(s.fill[0], s.fill[1], { timeout: 8000 }); }
    else if (s.type) { await page.focus(s.type[0], { timeout: 8000 }); await page.keyboard.type(s.type[1], { delay: 20 }); }
    else if (s.select) await page.selectOption(s.select[0], s.select[1], { timeout: 8000 });
    else if (s.focus) await page.focus(s.focus, { timeout: 8000 });
    else if (s.press) await page.keyboard.press(s.press);
    else if (s.eval) await page.evaluate(s.eval);
    else if (s.scroll) await page.evaluate((sel) => { const e = document.querySelector(sel); if (e) e.scrollIntoView({ block: 'center' }); }, s.scroll);
    if (s.wait) await sleep(s.wait); else await sleep(250);
  }
}

(async () => {
  const job = JSON.parse(fs.readFileSync(process.argv[2], 'utf8'));
  fs.mkdirSync(job.outdir, { recursive: true });
  const results = { side: job.side, page: job.page, ran: new Date().toISOString(), shots: {} };
  const scales = [...new Set(job.shots.map((s) => s.dsf || 2))].sort((a, b) => a - b);
  const browser = await chromium.launch();
  try {
    for (const dsf of scales) {
      const mine = job.shots.filter((s) => (s.dsf || 2) === dsf);
      const context = await browser.newContext({ viewport: { width: mine[0].w, height: mine[0].h }, deviceScaleFactor: dsf });
      try { await context.grantPermissions(['clipboard-read', 'clipboard-write']); } catch (e) { /* Copy then shows the page's own refusal line */ }
      if (job.aid) await context.addInitScript(() => { window.oaAid = 1; });
      const page = await context.newPage();
      await page.goto('file://' + job.page, { waitUntil: 'load', timeout: 240000 });
      if (job.aid) await page.waitForFunction(() => !document.documentElement.classList.contains('oa-loading'), null, { timeout: 240000 });
      await sleep(1500);
      // widest first, so the page is laid out once a width
      mine.sort((a, b) => (b.w - a.w) || (b.h - a.h));
      let cur = null;
      for (const s of mine) {
        const rec = { file: s.file, w: s.w, h: s.h, dsf };
        results.shots[s.file] = rec;
        try {
          if (!cur || cur.w !== s.w || cur.h !== s.h) {
            await page.setViewportSize({ width: s.w, height: s.h });
            await sleep(900);
            cur = { w: s.w, h: s.h };
          }
          if (s.fresh) {   // a shot that must meet the page as it loads, after an earlier shot pressed or chose something
            await page.reload({ waitUntil: 'load', timeout: 240000 });
            if (job.aid) await page.waitForFunction(() => !document.documentElement.classList.contains('oa-loading'), null, { timeout: 240000 });
            await sleep(1500);
          }
          // each shot starts as the page loads: the window and the rail at their tops, the pointer off every control
          await page.mouse.move(0, 0);
          await page.evaluate(() => { window.scrollTo(0, 0); const r = document.querySelector('nav.rail'); if (r) r.scrollTop = 0; });
          await sleep(150);
          await page.evaluate(() => { const r = document.querySelector('nav.rail'); if (r) r.scrollTop = 0; });
          if (s.sel || s.at) {
            const probe = s.pre || s.sel || s.at;
            const found = await page.$(probe);
            if (!found) { rec.missing = probe; console.log('MISSING', s.file, probe); continue; }
          }
          if (s.pre) { await page.evaluate((sel) => { const e = document.querySelector(sel); const r = e.getBoundingClientRect(); window.scrollBy(0, r.top - 140); }, s.pre); await sleep(350); }
          await doSteps(page, s.steps);
          let clip;
          if (s.sel) {
            const el = await page.$(s.sel);
            if (!el) { rec.missing = s.sel; console.log('MISSING', s.file, s.sel); await doSteps(page, s.undo); continue; }
            const pad = s.pad == null ? 8 : s.pad;
            const maxh = s.maxh || 1600;
            let box = await el.boundingBox();
            if (!box) { rec.missing = s.sel + ' (no box)'; console.log('NO BOX', s.file); await doSteps(page, s.undo); continue; }
            const want = Math.min(maxh, box.height + 2 * pad);
            const top = s.top == null ? 124 : s.top;
            if (want + top > s.h && !s.fixed) {
              await page.setViewportSize({ width: s.w, height: Math.min(9000, Math.ceil(want + top + 24)) });
              await sleep(700);
              cur = null;
            }
            if (!s.fixed) {
              await el.evaluate((e, t) => { const r = e.getBoundingClientRect(); window.scrollBy(0, r.top - t); }, top + pad);
              await sleep(450);
            }
            box = await el.boundingBox();
            if (s.also) {   // a second element whose box joins the first, such as a row's label beside its value
              const el2 = await page.$(s.also);
              const b2 = el2 && await el2.boundingBox();
              if (b2) {
                const x0 = Math.min(box.x, b2.x), y0 = Math.min(box.y, b2.y);
                box = { x: x0, y: y0, width: Math.max(box.x + box.width, b2.x + b2.width) - x0, height: Math.max(box.y + box.height, b2.y + b2.height) - y0 };
              }
            }
            const vp = page.viewportSize();
            const x = Math.max(0, box.x - pad), y = Math.max(0, box.y - pad);
            clip = { x, y, width: Math.min(vp.width - x, box.width + 2 * pad), height: Math.min(want, vp.height - y) };
            rec.box = [Math.round(box.width), Math.round(box.height)];
          } else {
            if (s.at) {
              await page.evaluate(([sel, off]) => { const e = document.querySelector(sel); const r = e.getBoundingClientRect(); window.scrollBy(0, r.top - off); }, [s.at, s.offset || 0]);
              await sleep(450);
            }
            clip = { x: 0, y: 0, width: s.w, height: s.h };
            if (s.crop) clip = { x: s.crop[0], y: s.crop[1], width: s.crop[2], height: s.crop[3] };
          }
          if (s.measure) {
            rec.measure = await page.evaluate((m) => {
              const out = {};
              for (const [k, sel] of Object.entries(m)) {
                const e = document.querySelector(sel);
                if (!e) { out[k] = null; continue; }
                const r = e.getBoundingClientRect();
                out[k] = { w: Math.round(r.width * 10) / 10, h: Math.round(r.height * 10) / 10, top: Math.round((r.top + scrollY) * 10) / 10, left: Math.round(r.left * 10) / 10, hidden: !!e.hidden };
              }
              return out;
            }, s.measure);
          }
          await page.mouse.move(0, 0);   // a step's click leaves the pointer on its control, and a hover is no part of the picture
          await sleep(120);
          await page.screenshot({ path: path.join(job.outdir, s.file + '.png'), clip });
          rec.css = [Math.round(clip.width), Math.round(clip.height)];
          console.log('shot', s.file, rec.css.join('x'));
          await doSteps(page, s.undo);
        } catch (err) {
          rec.error = String(err).slice(0, 300);
          console.log('ERROR', s.file, rec.error);
          try { await doSteps(page, s.undo); } catch (e2) { /* the next shot scrolls to the top anyway */ }
        }
      }
      await page.close();
      await context.close();
    }
  } finally {
    await browser.close();
    fs.writeFileSync(job.results, JSON.stringify(results, null, 1));
  }
})();
