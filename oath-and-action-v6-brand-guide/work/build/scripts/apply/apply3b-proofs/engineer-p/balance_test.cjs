// EP: does a kerning span stop Chromium's text-wrap: balance? One browser, one tab. The end frame's step as built, then
// the same block with its spans changed in the page: lines and their widths in each form.
const { chromium } = require('/opt/node-tools/node_modules/playwright');
(async () => {
  const file = process.argv[2], sel = process.argv[3];
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 1920, height: 1080 } });
  await page.goto('file://' + file, { waitUntil: 'load' });
  await page.evaluate(() => document.fonts.ready);
  const read = () => page.evaluate((sel) => {
    const el = document.querySelector(sel), tw = document.createTreeWalker(el, NodeFilter.SHOW_TEXT), lines = [];
    for (let n = tw.nextNode(); n; n = tw.nextNode()) for (let i = 0; i < n.length; i++) { const r = document.createRange(); r.setStart(n, i); r.setEnd(n, i + 1); const b = r.getClientRects()[0]; if (!b || !b.width) continue; let L = lines.find((l) => Math.abs(l.top - b.top) < 4); if (!L) { L = { top: b.top, text: '', left: b.left, right: b.right }; lines.push(L); } L.text += n.data[i]; L.left = Math.min(L.left, b.left); L.right = Math.max(L.right, b.right); }
    return { wrap: getComputedStyle(el).textWrap || getComputedStyle(el).textWrapStyle, lines: lines.map((l) => `${l.text.trim()} [${(l.right - l.left).toFixed(1)}]`) };
  }, sel);
  const S = 'span[style^="letter-spacing:0;margin-right:"]';
  console.log('as built (letter-spacing:0; margin-right):', JSON.stringify(await read()));
  await page.evaluate(([sel, S]) => document.querySelector(sel).querySelectorAll(S).forEach((s) => { s.dataset.t = s.style.marginRight; s.style.marginRight = ''; }), [sel, S]);
  console.log('letter-spacing:0 alone:', JSON.stringify(await read()));
  await page.evaluate(([sel]) => document.querySelector(sel).querySelectorAll('span[data-t]').forEach((s) => { s.style.letterSpacing = ''; s.style.marginRight = s.dataset.t; }), [sel]);
  console.log('margin-right alone:', JSON.stringify(await read()));
  await page.evaluate(([sel]) => document.querySelector(sel).querySelectorAll('span[data-t]').forEach((s) => { s.style.marginRight = ''; }), [sel]);
  console.log('a span with no style:', JSON.stringify(await read()));
  await page.evaluate(([sel]) => document.querySelector(sel).querySelectorAll('span[data-t]').forEach((s) => { s.style.letterSpacing = '0'; s.style.paddingRight = '0'; s.style.position = 'relative'; }), [sel]);
  console.log('letter-spacing:0 and position:relative:', JSON.stringify(await read()));
  await page.evaluate(([sel]) => { const el = document.querySelector(sel); el.querySelectorAll('span[data-t]').forEach((s) => s.replaceWith(s.textContent)); el.normalize(); }, [sel]);
  console.log('no span (as before B26):', JSON.stringify(await read()));
  await browser.close();
})();
