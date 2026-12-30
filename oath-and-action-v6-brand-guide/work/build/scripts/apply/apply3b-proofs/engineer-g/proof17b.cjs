// proof17b.cjs (EG): section 3.5's proofs 1 and 2 in Chromium. node <this> BASE.html PROTO.html FIXTURE.json OUT.json [widths]
// Proof 1: every gap between two neighbouring characters on one line. After a wrapped r the gap must equal the same two
// letters set at letter-spacing:0; every other gap must equal the base page's. Read on every title, section and figure
// line of the page outside kit frames, and on fixture lines that reach every value of the kerning table and the capitals.
// Proof 2: each block's lines hold the same characters on both pages.
const fs = require('fs'), path = require('path');
const { chromium } = require('playwright');
const [BASE, PROTO, FIX, OUT, WIDTHS] = process.argv.slice(2);
const fix = JSON.parse(fs.readFileSync(FIX, 'utf8'));
const sleep = (ms) => new Promise((r) => setTimeout(r, ms));
function measure(fix) {
  const TR = [-0.03, -0.025]; const KR = /^(kr\d+|kw\d+|kc-[tsf]\d+|kwc-[tsf]\d+)$/;
  const norm = (s) => s.replace(/[\s\u00a0]+/g, ' ').trim();
  const info = new Map();
  const inf = (el) => { let v = info.get(el); if (!v) { const cs = getComputedStyle(el); const f = parseFloat(cs.fontSize); const ls = cs.letterSpacing === 'normal' ? 0 : parseFloat(cs.letterSpacing);
    v = { fs: f, ls, ratio: f ? ls / f : 0, fam: cs.fontFamily.split(',')[0].replace(/["']/g, '').trim(), disp: cs.display }; info.set(el, v); } return v; };
  const tracked = (i) => /^Inter Tight/i.test(i.fam) && TR.some((t) => Math.abs(i.ratio - t) < 0.0007);
  const isKr = (el) => el.tagName === 'SPAN' && KR.test(el.className);
  const blockOf = (el) => { let b = el; while (b && b !== document.body && /^(inline|contents)$/.test(inf(b).disp)) b = b.parentElement; return b; };
  // the fixture, in the cover, in the title and the section style
  let host = null;
  if (fix) {
    host = document.createElement('div'); host.id = 'kr-fixture'; host.setAttribute('data-kr-fixture', '');
    const st = document.createElement('style'); st.textContent = fix.css; host.appendChild(st);
    for (const [i, ln] of fix.lines.entries()) {
      const p = document.createElement('p'); p.className = ln.style === 'title' ? 'tagline' : 'ch-title';
      p.style.cssText = 'white-space:nowrap;max-width:none;margin:0;text-wrap:nowrap'; p.setAttribute('data-fix', i);
      p.innerHTML = fix.mode === 'plain' ? ln.plain : ln.wrapped; host.appendChild(p);
    }
    document.querySelector('.cover').appendChild(host);
  }
  const blocks = new Map(); const order = [];
  const w = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT, { acceptNode: (n) => {
    const p = n.parentElement; if (!p || !n.nodeValue.trim() || p.closest('script,style,title,desc,template,svg,[data-oa-page-frame],.code-root')) return NodeFilter.FILTER_REJECT; return NodeFilter.FILTER_ACCEPT; } });
  for (let n = w.nextNode(); n; n = w.nextNode()) {
    const p = n.parentElement; const span = isKr(p); const el = span ? p.parentElement : p;
    if (!tracked(inf(el)) && !span) continue;
    const b = blockOf(el); if (!blocks.has(b)) { blocks.set(b, 1); order.push(b); }
  }
  const out = [];
  for (const b of order) {
    const st = b.closest('[data-specimen]'); const sec = b.closest('section[id]');
    const o = { sid: st ? st.getAttribute('data-specimen') : null, sec: sec ? sec.id : null, cls: b.getAttribute('class') || '', fixIx: b.getAttribute('data-fix'), text: norm(b.textContent).slice(0, 120),
      fs: inf(b).fs, shown: b.getClientRects().length > 0, chars: [], badSpans: [] };
    const tw = document.createTreeWalker(b, NodeFilter.SHOW_TEXT, { acceptNode: (n) => (n.parentElement.closest('svg,script,style') ? NodeFilter.FILTER_REJECT : NodeFilter.FILTER_ACCEPT) });
    let gap = false;
    for (let n = tw.nextNode(); n; n = tw.nextNode()) {
      const p = n.parentElement; const span = isKr(p); const host2 = span ? p.parentElement : p; const hi = inf(host2);
      if (span) {
        const si = inf(p); const attrs = [...p.attributes].map((a) => a.name).join(',');
        const one = [...n.nodeValue].length === 1;
        o.spans = (o.spans || 0) + 1;
        if (si.disp !== 'inline' || attrs !== 'class' || !one) o.badSpans.push({ t: n.nodeValue, cls: p.className, disp: si.disp, attrs });
      }
      const s = n.nodeValue;
      for (let i = 0; i < s.length; i++) {
        if (/[\s\u00a0]/.test(s[i])) { gap = true; continue; }
        const rg = document.createRange(); rg.setStart(n, i); rg.setEnd(n, i + 1); const q = rg.getBoundingClientRect();
        const rec = { c: s[i], x: q.left, top: q.top, w: q.width, sp: gap ? 1 : 0, k: span ? p.className : null, ls: span ? inf(p).ls : hi.ls, pls: hi.ls, fs: hi.fs, tr: tracked(hi) ? 1 : 0 };
        o.chars.push(rec); gap = false;
      }
    }
    // the reference for each wrapped r: the same two letters at letter-spacing 0, in this block's font
    for (let i = 0; i < o.chars.length - 1; i++) {
      const c = o.chars[i];
      if (c.k && /^k[rw]\d/.test(c.k) && !o.chars[i + 1].sp) {
        const m = document.createElement('span'); m.style.cssText = 'position:absolute;visibility:hidden;white-space:nowrap;letter-spacing:0;left:0;top:0';
        m.textContent = c.c + o.chars[i + 1].c; b.appendChild(m);
        const t = m.firstChild; const r1 = document.createRange(); r1.setStart(t, 0); r1.setEnd(t, 1); const r2 = document.createRange(); r2.setStart(t, 1); r2.setEnd(t, 2);
        c.ref = r2.getBoundingClientRect().left - r1.getBoundingClientRect().left; m.remove();
      }
    }
    out.push(o);
  }
  if (host) host.remove();
  return out;
}
(async () => {
  const browser = await chromium.launch(); const res = {};
  try {
    for (const width of (WIDTHS || '1440').split(',').map(Number)) {
      res[width] = {};
      for (const [name, file] of [['base', BASE], ['proto', PROTO]]) {
        const ctx = await browser.newContext({ viewport: { width, height: width === 1440 ? 900 : 844 }, deviceScaleFactor: 1 });
        await ctx.addInitScript(() => { window.oaAid = 1; });
        const page = await ctx.newPage();
        await page.goto('file://' + path.resolve(file), { waitUntil: 'load', timeout: 180000 });
        await page.evaluate(async () => { await document.fonts.ready; await Promise.all([...document.fonts].map((f) => f.load().catch(() => null))); await document.fonts.ready; });
        await sleep(800);
        res[width][name] = await page.evaluate(measure, { ...fix, mode: name === 'base' ? 'plain' : 'wrapped' });
        res[width][name + 'Fonts'] = await page.evaluate(() => [...document.fonts].filter((f) => /Inter Tight/.test(f.family)).map((f) => f.status));
        await ctx.close();
      }
    }
  } finally { await browser.close(); }
  fs.writeFileSync(OUT, JSON.stringify(res));
  // the verdicts
  const TOL = 0.02;
  for (const width of Object.keys(res)) {
    const B = res[width].base, P = res[width].proto;
    console.log(`== ${width} px: blocks base ${B.length}, proto ${P.length}; Inter Tight faces ${res[width].protoFonts.join(',')}`);
    const key = (o) => [o.fixIx !== null ? 'fix' + o.fixIx : o.sid, o.sec, o.cls, o.text].join('|');
    const pb = new Map(); for (const o of P) { const k = key(o); if (!pb.has(k)) pb.set(k, []); pb.get(k).push(o); }
    let cmp = 0, afterR = 0, afterRbad = [], other = 0, otherBad = [], wraps = [], spans = 0, caps = 0, badSpans = [], unmatched = 0, bare = [], capBad = [], capN = 0, maxR = 0, maxO = 0, offSpans = 0;
    for (const o0 of B) {
      const o1 = (pb.get(key(o0)) || []).shift(); if (!o1) { unmatched++; continue; }
      if (!o0.shown || !o1.shown) continue;
      const s0 = o0.chars.map((c) => c.c).join(''), s1 = o1.chars.map((c) => c.c).join('');
      if (s0 !== s1) { wraps.push({ where: key(o0).slice(0, 70), why: 'the characters differ' }); continue; }
      cmp++; badSpans.push(...o1.badSpans.map((x) => ({ where: key(o0).slice(0, 60), ...x })));
      // lines
      const lines = (o) => { const L = []; let cur = ''; o.chars.forEach((c, i) => { if (i && Math.abs(c.top - o.chars[i - 1].top) > c.fs * 0.5) { L.push(cur); cur = ''; } cur += c.c; }); L.push(cur); return L; };
      const l0 = lines(o0), l1 = lines(o1);
      if (l0.join('/') !== l1.join('/')) wraps.push({ where: key(o0).slice(0, 70), base: l0, proto: l1 });
      for (let i = 0; i < o0.chars.length - 1; i++) {
        const a0 = o0.chars[i], b0 = o0.chars[i + 1], a1 = o1.chars[i], b1 = o1.chars[i + 1];
        if (a1.k) { if (/^k[rw]\d/.test(a1.k)) spans++; else caps++; }
        if (Math.abs(a0.top - b0.top) > a0.fs * 0.5 || Math.abs(a1.top - b1.top) > a1.fs * 0.5) continue;
        const d0 = b0.x - a0.x, d1 = b1.x - a1.x;
        const active = a1.k && Math.abs(a1.ls - a1.pls) > 1e-6 || (a1.k && a1.tr && Math.abs(a1.ls - a1.pls) <= 1e-6 && /^k[rw]0$/.test(a1.k) === false && false);
        if (a1.k && /^k[rw]\d/.test(a1.k) && a1.tr) {
          // a wrapped r in a line that is in the style at this width
          afterR++; const e = Math.abs(d1 - a1.ref); maxR = Math.max(maxR, e);
          if (!(e <= TOL)) afterRbad.push({ where: key(o0).slice(0, 50), pair: a1.c + b1.c, cls: a1.k, got: +d1.toFixed(3), ref: a1.ref === undefined ? null : +a1.ref.toFixed(3), today: +d0.toFixed(3) });
        } else {
          if (a1.k && !a1.tr) offSpans++;
          other++; const e = Math.abs(d1 - d0); maxO = Math.max(maxO, e);
          if (/^kw?c-/.test(a1.k || '')) { capN++; if (!(e <= TOL)) capBad.push({ pair: a1.c + b1.c, cls: a1.k, got: +d1.toFixed(3), today: +d0.toFixed(3) }); }
          else if (!(e <= TOL)) otherBad.push({ where: key(o0).slice(0, 50), pair: a1.c + b1.c, at: i, got: +d1.toFixed(3), today: +d0.toFixed(3), k: a1.k });
        }
        // an r before a letter, in the style, with no span
        if (a1.c === 'r' && !a1.k && a1.tr && !b1.sp && /\p{L}/u.test(b1.c)) bare.push({ where: key(o0).slice(0, 60), word: a1.c + b1.c });
      }
    }
    console.log(`   blocks compared ${cmp} (not matched ${unmatched}); r spans ${spans}, capital spans ${caps}; spans with a fault ${badSpans.length}`);
    console.log(`   PROOF 1a, the gap after a wrapped r against the two letters at letter-spacing 0: ${afterR} gaps, ${afterRbad.length} off by more than ${TOL} px, largest difference ${maxR.toFixed(4)} px`);
    console.log(`   PROOF 1b, every other gap against the base: ${other} gaps, ${otherBad.length} off, largest difference ${maxO.toFixed(4)} px; spans that are off at this width (their line is in another style) ${offSpans}`);
    console.log(`   PROOF 1c, the gap after a wrapped capital against the base: ${capN} gaps, ${capBad.length} off`);
    console.log(`   PROOF 2, blocks whose lines hold other characters than the base's: ${wraps.length}`);
    console.log(`   r before a letter left with no span in a line of the three styles: ${bare.length} ${JSON.stringify(bare.slice(0, 8))}`);
    for (const x of [...afterRbad.slice(0, 8), ...otherBad.slice(0, 8), ...capBad.slice(0, 6), ...wraps.slice(0, 6), ...badSpans.slice(0, 4)]) console.log('     ', JSON.stringify(x));
  }
})().catch((e) => { console.error('FAILED', e); process.exit(1); });
