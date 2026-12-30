// plateproof.cjs (EG): plates and shell lines photographed at the same depth in two builds (V51: every other section is
// hidden in both, and the target's top is nudged onto a whole pixel). node <this> BASE.html PROTO.html OUTDIR WIDTH [control ids]
// Targets: every figure that holds a span after r in PROTO, every guide line outside a plate that holds one, and controls.
const fs = require('fs'), path = require('path');
const { chromium } = require('playwright');
const [BASE, PROTO, OUT, W, ...CONTROLS] = process.argv.slice(2);
const sleep = (ms) => new Promise((r) => setTimeout(r, ms));
fs.mkdirSync(OUT, { recursive: true });
const SPAN = 'span[class^="kr"], span[class^="kw"], span[class^="kc-"]';
(async () => {
  const browser = await chromium.launch(); const rec = { width: +W, targets: [] };
  try {
    let targets = null;
    for (const [name, file] of [['proto', PROTO], ['base', BASE]]) {
      const ctx = await browser.newContext({ viewport: { width: +W, height: 1000 }, deviceScaleFactor: 1 });
      await ctx.addInitScript(() => { window.oaAid = 1; });
      const page = await ctx.newPage();
      await page.goto('file://' + path.resolve(file), { waitUntil: 'load', timeout: 180000 });
      await page.evaluate(async () => { await document.fonts.ready; await Promise.all([...document.fonts].map((f) => f.load().catch(() => null))); });
      await sleep(1500);
      if (!targets) {
        targets = await page.evaluate(({ SPAN, CONTROLS }) => {
          const out = []; const seen = new Set();
          const push = (el, kind) => { if (!el || seen.has(el)) return; seen.add(el); if (!el.id) el.id = 'kr-target-' + out.length; out.push({ id: el.id, kind, sec: (el.closest('main > section, footer') || {}).id || null, tagline: el.classList.contains('tagline') }); };
          for (const sp of document.querySelectorAll(SPAN)) { if (sp.closest('[data-oa-page-frame]')) continue; const fig = sp.closest('figure.plate'); if (fig) push(fig, 'plate'); else push(sp.closest('h1,h2,h3,p,li,div'), 'line'); }
          for (const c of CONTROLS) push(document.getElementById('fig-' + c), 'control');
          return out;
        }, { SPAN, CONTROLS });
      } else {
        await page.evaluate((targets) => { for (const t of targets) if (t.tagline) document.querySelector('.tagline').id = t.id; }, targets);
      }
      for (const t of targets) {
        const ok = await page.evaluate(({ t }) => {
          const el = document.getElementById(t.id); if (!el) return null;
          let st = document.getElementById('kr-hide'); if (!st) { st = document.createElement('style'); st.id = 'kr-hide'; document.head.appendChild(st); }
          const sec = el.closest('main > section');
          st.textContent = (sec ? `main > section:not(#${CSS.escape(sec.id)}){display:none !important}` : 'main > section{display:none !important}') + ' html{scroll-behavior:auto !important} .masthead,.rail{visibility:hidden !important}';
          return true;
        }, { t });
        if (!ok) { console.log(name, t.id, 'NOT FOUND'); continue; }
        await sleep(300);
        const h = await page.evaluate(({ t }) => { const el = document.getElementById(t.id); el.scrollIntoView({ block: 'start' }); return el.getBoundingClientRect().height; }, { t });
        await page.setViewportSize({ width: +W, height: Math.min(Math.ceil(h) + 200, 6000) });
        await sleep(400);
        const info = await page.evaluate(({ t, SPAN }) => {
          const el = document.getElementById(t.id); el.scrollIntoView({ block: 'start' }); window.scrollBy(0, -60);
          let r = el.getBoundingClientRect(); const top = r.top + window.scrollY; const f = top - Math.floor(top);
          if (f > 0.001) { el.style.position = 'relative'; el.style.top = (1 - f) + 'px'; }
          r = el.getBoundingClientRect();
          const boxes = [...new Set([...el.querySelectorAll(SPAN)].filter((s) => !s.closest('[data-oa-page-frame]')).map((s) => { let b = s.parentElement; while (b && /^(inline|contents)$/.test(getComputedStyle(b).display)) b = b.parentElement; return b; }))]
            .map((b) => { const q = b.getBoundingClientRect(); return [q.left - r.left, q.top - r.top, q.width, q.height]; });
          if (!el.matches('figure')) boxes.push([0, 0, r.width, r.height]);
          return { x: r.left, y: r.top, w: r.width, h: r.height, absY: r.top + window.scrollY, boxes };
        }, { t, SPAN });
        await sleep(450);
        const clip = { x: Math.max(0, Math.floor(info.x)), y: Math.max(0, Math.round(info.y)), width: Math.ceil(info.w), height: Math.min(Math.ceil(info.h), 5800) };
        await page.screenshot({ path: path.join(OUT, `${t.id}-${W}-${name}.png`), clip });
        t[name] = { clip, absY: +info.absY.toFixed(3), boxes: info.boxes.map((b) => b.map((v) => +v.toFixed(2))) };
        await page.evaluate(({ t }) => { const el = document.getElementById(t.id); el.style.position = ''; el.style.top = ''; }, { t });
        await page.setViewportSize({ width: +W, height: 1000 });
      }
      console.log(name, W, 'targets', targets.length);
      await ctx.close();
    }
    rec.targets = targets;
  } finally { await browser.close(); }
  fs.writeFileSync(path.join(OUT, `plateproof-${W}.json`), JSON.stringify(rec, null, 1));
})().catch((e) => { console.error('FAILED', e); process.exit(1); });
