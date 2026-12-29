// WARNING (December 29, 23:13 UTC): this probe measures before the font face has loaded, so its kerning figures are a fallback font's and are wrong.
// It is kept as the record of the main session's first measure. Use the font's GPOS table, or wait for document.fonts.load() of the face.
// Form K against Spec 17's span: letter positions, and whether a balanced block still balances.
const { chromium } = require('playwright'); const fs = require('fs');
const font = fs.readFileSync('/home/user/Dustin-s-Command-Center/oath-and-action-v6-brand-guide/work/build/assets/fonts/inter-tight/20261111_Inter-Tight-Latin.woff2').toString('base64');
const TEXT = 'A country that answers to its people after the first reported service record';
const css = `@font-face{font-family:IT;src:url(data:font/woff2;base64,${font}) format('woff2');font-weight:100 900}
.h{font:800 80px/1 IT;letter-spacing:-0.03em;width:900px;margin:0 0 40px}
.bal{text-wrap:balance}`;
(async () => {
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1200, height: 2400 } });
  await p.setContent(`<style>${css}</style><div id=m class=h style="white-space:nowrap;width:auto;display:inline-block"></div>`);
  await p.evaluate(() => document.fonts.ready);
  // kerning of r+x at this size, in em: width(rx) - width(r) - width(x), each measured with letter-spacing 0
  const kern = await p.evaluate(() => {
    const m = document.getElementById('m'); m.style.letterSpacing = '0';
    const w = (s) => { m.textContent = s; return m.getBoundingClientRect().width; };
    const out = {}; for (const x of 'abcdefghijklmnopqrstuvwxyz') { out[x] = +((w('r' + x) - w('r') - w(x)) / 80).toFixed(5); } return out;
  });
  console.log('kern r+x in em:', JSON.stringify(kern));
  const wrapPair = (t) => t.replace(/(r+\p{L})/gu, '<span style="letter-spacing:0;margin-right:-0.03em">$1</span>');
  const wrapB = (t) => t.replace(/(r+\p{L})/gu, '<span style="letter-spacing:0">$1</span>');
  const wrapK = (t) => t.replace(/r(?=(\p{L}))/gu, (m, x) => `<span style="letter-spacing:${kern[x.toLowerCase()] ?? 0}em">r</span>`);
  const forms = { plain: TEXT, spec17: wrapPair(TEXT), b: wrapB(TEXT), K: wrapK(TEXT) };
  const BAL = 'Send your comment to the docket before the first reported record closes';
  let html = `<style>${css}</style>`;
  for (const [k, f] of Object.entries({ plain: (t) => t, spec17: wrapPair, b: wrapB, K: wrapK })) html += `<p class="h" style="white-space:nowrap;width:auto" id="n-${k}">${f(TEXT)}</p><p class="h bal" style="width:1000px" id="b-${k}">${f(BAL)}</p><p class="h" style="width:1000px" id="f-${k}">${f(BAL)}</p>`;
  await p.setContent(html); await p.evaluate(() => document.fonts.ready);
  const res = await p.evaluate(() => {
    const out = {};
    for (const el of document.querySelectorAll('p.h')) {
      const r = document.createRange(); const xs = []; const lines = []; let last = null;
      const tw = document.createTreeWalker(el, NodeFilter.SHOW_TEXT); let n;
      while ((n = tw.nextNode())) for (let i = 0; i < n.data.length; i++) { r.setStart(n, i); r.setEnd(n, i + 1); const q = r.getBoundingClientRect(); xs.push([n.data[i], +q.left.toFixed(2)]); const y = Math.round(q.top); if (y !== last) { lines.push(''); last = y; } lines[lines.length - 1] += n.data[i]; }
      out[el.id] = { xs, lines, w: +el.getBoundingClientRect().width.toFixed(2) };
    }
    return out;
  });
  const cmp = (a, b) => { let mx = 0, n = 0, where = ''; for (let i = 0; i < a.length; i++) { const d = Math.abs(a[i][1] - b[i][1]); if (d > 0.011) n++; if (d > mx) { mx = d; where = a.slice(Math.max(0, i - 3), i + 2).map((c) => c[0]).join(''); } } return `${n} of ${a.length} letters differ, most ${mx.toFixed(2)} px at "${where}"`; };
  for (const k of ['plain', 'spec17', 'b', 'K']) console.log(k, '| one line, width', res['n-' + k].w, '| first-fit:', res['f-' + k].lines.map((l) => l.trim()).join(' / '), '| balanced:', res['b-' + k].lines.map((l) => l.trim()).join(' / '));
  console.log('one line, K against spec17:', cmp(res['n-K'].xs, res['n-spec17'].xs));
  console.log('one line, b against spec17:', cmp(res['n-b'].xs, res['n-spec17'].xs));
  console.log('one line, plain against spec17:', cmp(res['n-plain'].xs, res['n-spec17'].xs));
  await p.screenshot({ path: 'forms.png', fullPage: true });
  await b.close();
})();
