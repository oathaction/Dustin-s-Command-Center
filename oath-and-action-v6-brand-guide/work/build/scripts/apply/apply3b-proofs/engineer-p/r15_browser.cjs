// EP: R15's rows that need a browser, on HTML exports. One browser, one tab at a time.
//   NODE_PATH=<work/build/node_modules> node r15_browser.cjs '<json: [{file, sel, words, find:[...]}]>'
const { chromium } = require('/opt/node-tools/node_modules/playwright');
const SEL = 'span[style^="letter-spacing:"]:not([class])';
const flat = (s) => String(s).replace(/[\s\u00a0]+/g, ' ').trim();
(async () => {
  const cases = JSON.parse(process.argv[2]);
  const browser = await chromium.launch();
  let bad = 0;
  for (const c of cases) {
    const page = await browser.newPage({ viewport: { width: c.width || 1440, height: 900 } });
    await page.goto('file://' + c.file, { waitUntil: 'load' });
    await page.evaluate(() => document.fonts.ready);
    const out = { file: c.file.split('/').pop(), width: c.width || 1440 };
    out.spans = await page.evaluate((SEL) => [...document.querySelectorAll(SEL)].filter((s) => s.attributes.length === 1 && s.textContent.length === 1).map((s) => ({ t: s.textContent, display: getComputedStyle(s).display, attrs: s.getAttributeNames().join(','), ls: getComputedStyle(s).letterSpacing, mr: getComputedStyle(s).marginRight, fs: getComputedStyle(s).fontSize })), SEL);
    out.display_inline = out.spans.every((s) => s.display === 'inline');
    out.attrs_style_only = out.spans.every((s) => s.attrs === 'style');
    // screen reader: the heading's name in Chromium's full accessibility tree
    const cdp = await page.context().newCDPSession(page);
    const ax = (await cdp.send('Accessibility.getFullAXTree')).nodes;
    const heads = ax.filter((n) => n.role && n.role.value === 'heading').map((n) => (n.name && n.name.value) || '');
    out.ax_heading = heads.find((h) => flat(h) === flat(c.words)) != null;
    out.ax_first_headings = heads.slice(0, 3);
    // the block's static text nodes in the tree, joined with nothing between them
    const hnode = ax.find((n) => n.role && n.role.value === 'heading' && flat((n.name && n.name.value) || '') === flat(c.words));
    if (hnode) { const byId = new Map(ax.map((n) => [n.nodeId, n])); const texts = []; const walk = (n) => { if (n.role && n.role.value === 'StaticText') texts.push(n.name.value); (n.childIds || []).forEach((id) => byId.get(id) && walk(byId.get(id))); }; walk(hnode); out.ax_static_joined = flat(texts.join('')) === flat(c.words); out.ax_static_count = texts.length; }
    // copy
    out.copy = await page.evaluate((sel) => { const h = document.querySelector(sel); const r = document.createRange(); r.selectNodeContents(h); const s = getSelection(); s.removeAllRanges(); s.addRange(r); return s.toString(); }, c.sel);
    out.copy_ok = flat(out.copy) === flat(c.words);
    // find in page
    out.find = {};
    for (const w of c.find || []) out.find[w] = await page.evaluate((w) => { getSelection().removeAllRanges(); window.scrollTo(0, 0); const ok = window.find(w, true, false, true); return [ok, getSelection().toString()]; }, w);
    out.find_ok = Object.entries(out.find).every(([w, [ok, got]]) => ok && got === w);
    // text spacing: a reader's own setting wins
    await page.addStyleTag({ content: '* { letter-spacing: .12em !important }' });
    const ts = await page.evaluate((SEL) => [...document.querySelectorAll(SEL)].filter((s) => s.attributes.length === 1 && s.textContent.length === 1).map((s) => [parseFloat(getComputedStyle(s).letterSpacing), parseFloat(getComputedStyle(s).fontSize)]), SEL);
    out.text_spacing_ok = ts.every(([ls, fs]) => Math.abs(ls - 0.12 * fs) < 0.01);
    out.text_spacing = ts.slice(0, 2);
    for (const k of ['display_inline', 'attrs_style_only', 'ax_heading', 'ax_static_joined', 'copy_ok', 'find_ok', 'text_spacing_ok']) if (out[k] === false) bad += 1;
    console.log(JSON.stringify(out));
    await page.close();
  }
  await browser.close();
  console.log(bad ? `FAULTS: ${bad}` : 'all rows pass');
})();
