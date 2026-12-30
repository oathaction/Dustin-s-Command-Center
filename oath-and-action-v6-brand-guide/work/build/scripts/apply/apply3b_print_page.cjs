// print_page.cjs PAGE OUT.pdf: one print of the guide's whole page to PDF from the browser (A1-ES-12), with what it shows.
const { chromium } = require('playwright'); const fs = require('fs');
const [page_path, out] = process.argv.slice(2);
(async () => {
  const t0 = Date.now(); const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1440, height: 900 } });
  await p.goto('file://' + page_path, { waitUntil: 'load', timeout: 300000 });
  await p.waitForTimeout(8000);
  await p.emulateMedia({ media: 'print' });
  const facts = await p.evaluate(() => {
    const vis = (e) => e && getComputedStyle(e).display !== 'none' && getComputedStyle(e).visibility !== 'hidden';
    const q = (s) => document.querySelector(s);
    return { masthead_shown: vis(q('.masthead')), rail_shown: vis(q('.rail')) || vis(q('nav.rail')), chapters: document.querySelectorAll('section.chapter, article.chapter, [data-chapter]').length, details_closed: [...document.querySelectorAll('details')].filter((d) => !d.open).length, details: document.querySelectorAll('details').length, scrollW: document.documentElement.scrollWidth, scrollH: document.documentElement.scrollHeight };
  });
  await p.pdf({ path: out, format: 'Letter', printBackground: true, timeout: 900000 });
  await b.close();
  console.log(JSON.stringify({ facts, seconds: Math.round((Date.now() - t0) / 1000), bytes: fs.statSync(out).size }));
})().catch((e) => { console.log('FAILED', String(e).slice(0, 400)); process.exit(1); });
