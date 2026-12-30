// hh390.cjs (EG): the hinge headlines of chapters 01 and 02 at 390 px, where their line is H3 and the kw spans must be
// neutral: each character's place in the base page and the page with spans, and the spans' computed spacing.
const path = require('path'); const { chromium } = require('playwright');
const [BASE, PROTO, W] = process.argv.slice(2);
(async () => {
  const b = await chromium.launch(); const res = {};
  for (const [name, file] of [['base', BASE], ['proto', PROTO]]) {
    const ctx = await b.newContext({ viewport: { width: +W, height: 844 }, deviceScaleFactor: 1 }); await ctx.addInitScript(() => { window.oaAid = 1; });
    const p = await ctx.newPage(); await p.goto('file://' + path.resolve(file), { waitUntil: 'load', timeout: 180000 });
    await p.evaluate(async () => { await document.fonts.ready; await Promise.all([...document.fonts].map((f) => f.load().catch(() => null))); });
    await p.waitForTimeout(800);
    res[name] = await p.evaluate(() => [...document.querySelectorAll('[data-specimen] .ed .hh')].map((h) => {
      const st = h.closest('[data-specimen]').getAttribute('data-specimen'); const r0 = h.getBoundingClientRect(); const cs = getComputedStyle(h);
      const chars = []; const tw = document.createTreeWalker(h, NodeFilter.SHOW_TEXT, { acceptNode: (n) => (n.parentElement.closest('svg') ? NodeFilter.FILTER_REJECT : NodeFilter.FILTER_ACCEPT) });
      for (let n = tw.nextNode(); n; n = tw.nextNode()) for (let i = 0; i < n.nodeValue.length; i++) { if (/\s/.test(n.nodeValue[i])) continue; const g = document.createRange(); g.setStart(n, i); g.setEnd(n, i + 1); const q = g.getBoundingClientRect(); chars.push([n.nodeValue[i], +(q.left - r0.left).toFixed(3), +(q.top - r0.top).toFixed(2)]); }
      const sp = [...h.querySelectorAll('span[class^="kw"], span[class^="kr"]')].map((s) => [s.className, getComputedStyle(s).letterSpacing]);
      const svgs = [...h.querySelectorAll('svg')].map((s) => { const q = s.getBoundingClientRect(); return [+(q.left - r0.left).toFixed(3), +(q.top - r0.top).toFixed(2), +q.width.toFixed(2), getComputedStyle(s).display]; });
      return { st, text: h.textContent.trim().slice(0, 40), fs: cs.fontSize, ls: cs.letterSpacing, w: +r0.width.toFixed(2), h: +r0.height.toFixed(2), chars, sp, svgs };
    }));
    await ctx.close();
  }
  await b.close();
  let n = 0, moved = 0;
  res.base.forEach((a, i) => { const c = res.proto[i]; n++;
    const d = a.chars.map((x, k) => [x[0], +(c.chars[k][1] - x[1]).toFixed(3), +(c.chars[k][2] - x[2]).toFixed(2)]).filter((x) => Math.abs(x[1]) > 0.02 || Math.abs(x[2]) > 0.02);
    const sv = a.svgs.map((x, k) => [+(c.svgs[k][0] - x[0]).toFixed(3), +(c.svgs[k][1] - x[1]).toFixed(2)]).filter((x) => Math.abs(x[0]) > 0.02 || Math.abs(x[1]) > 0.02);
    if (d.length || sv.length || a.w !== c.w || a.h !== c.h) { moved++; console.log(a.st, '|', a.text, '| fs', a.fs, 'ls', a.ls, '| chars moved', d.length, JSON.stringify(d.slice(0, 6)), '| marks moved', JSON.stringify(sv), '| box', a.w, a.h, '->', c.w, c.h, '| spans', JSON.stringify(c.sp)); } });
  console.log(W, 'px: hinge headlines', n, '; with a character or a mark that moved more than 0.02 px:', moved, '; span spacings seen:', JSON.stringify([...new Set(res.proto.flatMap((x) => x.sp.map((s) => s.join(' '))))]));
})().catch((e) => { console.error(e); process.exit(1); });
