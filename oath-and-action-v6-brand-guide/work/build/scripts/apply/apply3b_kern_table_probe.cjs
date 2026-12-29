// WARNING (December 29, 23:13 UTC): this probe measures before the font face has loaded, so its kerning figures are a fallback font's and are wrong.
// It is kept as the record of the main session's first measure. Use the font's GPOS table, or wait for document.fonts.load() of the face.
const { chromium } = require('playwright'); const fs = require('fs');
const font = fs.readFileSync('/home/user/Dustin-s-Command-Center/oath-and-action-v6-brand-guide/work/build/assets/fonts/inter-tight/20261111_Inter-Tight-Latin.woff2').toString('base64');
(async () => {
  const b = await chromium.launch(); const p = await b.newPage();
  await p.setContent(`<style>@font-face{font-family:IT;src:url(data:font/woff2;base64,${font}) format('woff2');font-weight:100 900}#m{font:800 200px/1 IT;white-space:nowrap;display:inline-block}</style><div id=m></div>`);
  await p.evaluate(() => document.fonts.ready);
  const out = await p.evaluate(() => {
    const m = document.getElementById('m'); const w = (s) => { m.textContent = s; return m.getBoundingClientRect().width; };
    const L = 'ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz'; const before = {}, after = {};
    for (const x of L) { const k = (w(x + 'r') - w(x) - w('r')) / 200; if (Math.abs(k) > 0.001) before[x] = +k.toFixed(4); const a = (w('r' + x) - w('r') - w(x)) / 200; if (Math.abs(a) > 0.001) after[x] = +a.toFixed(4); }
    const punct = {}; for (const x of ['’', '.', ',', '-', '–', ':', ';', '?', '!', ' ']) { const a = (w('r' + x) - w('r') - w(x)) / 200; if (Math.abs(a) > 0.001) punct[x] = +a.toFixed(4); }
    return { before, after, punct };
  });
  console.log('kerning before r (X then r), em:', JSON.stringify(out.before));
  console.log('kerning after r (r then X), em:', JSON.stringify(out.after));
  console.log('r then punctuation, em:', JSON.stringify(out.punct));
  await b.close();
})();
