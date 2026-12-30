// EP, section 3.5's proof 1: on a line with no wrap, the gap after each wrapped r equals the same two letters set at
// letter-spacing 0, every other gap equals today's, and the capitals before r stand as today. One browser, one tab.
// The face is loaded (document.fonts.load at the size and weight measured) before any width is read.
import fs from 'fs'; import path from 'path'; import { createRequire } from 'module';
const require = createRequire(import.meta.url);
const { chromium } = require('/opt/node-tools/node_modules/playwright');
const KIT = process.argv[2], OUT = process.argv[3];
const lib = await import(path.join(KIT, 'lib.mjs'));
const words = ['Tracker', 'Write', 'Yrs', 'From', 'Vroom', 'hours', 'country', 'record', 'Survey', 'carry', 'error', 'district', 'party', 'first', 'work', 'arrive', 'American', 'January', 'primary', 'reported', 'groups', 'results', 'we\u2019re', '\u201crecord\u201d', 'ATrium', 'Art', 'for', 'Trr', 'Wrap', 'Fry'];
const styles = [['title', 110], ['section', 80], ['figure', 104]];
let body = '';
for (const [st, px] of styles) for (const w of words) {
  const css = `${lib.type_css(st, { size: px + 'px' })};white-space:nowrap;margin:0`;
  body += `<div class="row" data-style="${st}" data-px="${px}" data-word="${lib.esc(w)}"><p class="a" style="${css}">${lib.esc(w)}</p><p class="b" style="${css};letter-spacing:0">${lib.esc(w)}</p><p class="c" style="${css}">${lib.pair_r(lib.esc(w), st)}</p></div>`;
}
const html = `<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><style>${lib.font_css()}</style><style>${lib.tokens_css()}</style><style>body{margin:20px}.row p{font-kerning:normal}</style></head><body>${body}</body></html>`;
fs.writeFileSync(OUT, html);
const browser = await chromium.launch();
const page = await browser.newPage({ viewport: { width: 1600, height: 1000 } });
await page.goto('file://' + OUT, { waitUntil: 'load' });
const loaded = await page.evaluate(async () => { const r = []; for (const px of [110, 80, 104]) { const f = await document.fonts.load(`800 ${px}px "Inter Tight"`, 'Tracker hours \u2019\u201c\u201d'); r.push(f.length); } await document.fonts.ready; return [r, getComputedStyle(document.querySelector('.a')).fontFamily, document.fonts.check('800 110px "Inter Tight"')]; });
const rows = await page.evaluate(() => [...document.querySelectorAll('.row')].map((row) => {
  const pens = (p) => { const out = []; const tw = document.createTreeWalker(p, NodeFilter.SHOW_TEXT); for (let n = tw.nextNode(); n; n = tw.nextNode()) for (let i = 0; i < n.length; i++) { const r = document.createRange(); r.setStart(n, i); r.setEnd(n, i + 1); const b = r.getClientRects()[0]; out.push([n.data[i], b.left, !!n.parentElement.closest('span')]); } return out; };
  return { style: row.dataset.style, px: +row.dataset.px, word: row.dataset.word, a: pens(row.querySelector('.a')), b: pens(row.querySelector('.b')), c: pens(row.querySelector('.c')), html: row.querySelector('.c').innerHTML, wa: row.querySelector('.a').getBoundingClientRect().width };
}));
await browser.close();
console.log('face loaded:', JSON.stringify(loaded));
let bad = 0, gaps = 0, rgaps = 0; const notes = [];
for (const r of rows) {
  for (let i = 0; i < r.a.length - 1; i++) {
    const ga = r.a[i + 1][1] - r.a[i][1], gb = r.b[i + 1][1] - r.b[i][1], gc = r.c[i + 1][1] - r.c[i][1];
    const wrapped_r = r.c[i][0] === 'r' && r.c[i][2];
    const want = wrapped_r ? gb : ga; gaps += 1; if (wrapped_r) rgaps += 1;
    if (Math.abs(gc - want) > 0.02) { bad += 1; notes.push(`${r.style} ${r.px}px "${r.word}" ${r.c[i][0]}${r.c[i + 1][0]}: drawn ${gc.toFixed(3)}, ${wrapped_r ? 'the font\u2019s own' : 'today'} ${want.toFixed(3)} (${((gc - want) / r.px).toFixed(4)} em)`); }
  }
}
console.log(`gaps read: ${gaps} (${rgaps} after a wrapped r); outside 0.02 px: ${bad}`);
for (const n of notes) console.log('  ' + n);
const t = rows.find((r) => r.word === 'Tracker' && r.style === 'title'); console.log('Tracker, title, 110 px, T to r:', (t.a[1][1] - t.a[0][1]).toFixed(3), 'today,', (t.c[1][1] - t.c[0][1]).toFixed(3), 'drawn;', 'r to a:', (t.a[2][1] - t.a[1][1]).toFixed(3), 'today,', (t.b[2][1] - t.b[1][1]).toFixed(3), 'own,', (t.c[2][1] - t.c[1][1]).toFixed(3), 'drawn');
console.log('held', lib.pair_held(), 'cost', lib.pair_cost());
