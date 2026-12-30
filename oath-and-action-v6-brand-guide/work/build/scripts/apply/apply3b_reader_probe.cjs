const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch();
  for (const w of [1440, 360]) {
    const p = await b.newPage({ viewport: { width: w, height: 900 } });
    await p.goto('file://' + process.argv[2], { waitUntil: 'domcontentloaded', timeout: 180000 }); await p.waitForTimeout(8000);
    const r = await p.evaluate(() => {
      const picWordSet = (txt) => new Set((String(txt || '').toLowerCase().replace(/\u2011/g, '-').replace(/\u00a0/g, ' ').match(/[a-z0-9]+(?:[.,'\u2019][a-z0-9]+)*/g)) || []);
      const picShut = (el, root) => { for (let e = el; e && e !== root; e = e.parentElement) { const n = e.tagName.toLowerCase(); if (n === 'style' || n === 'script' || n === 'defs' || e.getAttribute('aria-hidden') === 'true' || e.hasAttribute('hidden')) return true; } return false; };
      const picKern = (el) => el.attributes.length === 1 && !el.childElementCount && [...el.textContent].length === 1
        && (/^(?:k[rw]\d+|kw?c-[tsf]\d+)$/.test(el.getAttribute('class') || '') || /^letter-spacing:(?:0|-?[\d.]+em)$/.test(el.getAttribute('style') || ''));
      const words = (root0, mend) => {
        let root = root0;
        if (mend) { root = root0.cloneNode(true); root.querySelectorAll('span').forEach((x) => { if (picKern(x)) x.replaceWith(document.createTextNode(x.textContent)); }); root.normalize(); }
        const out = new Set(); const w = document.createTreeWalker(root, NodeFilter.SHOW_TEXT);
        for (let n = w.nextNode(); n; n = w.nextNode()) if (n.parentElement && !picShut(n.parentElement, root)) picWordSet(n.textContent).forEach((x) => out.add(x));
        root.querySelectorAll('[aria-label]').forEach((el) => { if (!picShut(el, root)) picWordSet(el.getAttribute('aria-label')).forEach((x) => out.add(x)); });
        return out;
      };
      const res = { hidden: 0, oldShort: [], newShort: [] };
      document.querySelectorAll('[data-specimen][role="img"]').forEach((s) => {
        const kids = [...s.childNodes].filter((n) => n.nodeType === 1 || (n.nodeType === 3 && n.textContent.trim()));
        const wrap = s.querySelector(':scope > [data-oa-picture]'); if (!wrap) return;
        const pic = kids.length === 1 && kids[0] === wrap && wrap.getAttribute('aria-hidden') === 'true' ? wrap : null; if (!pic) return;
        res.hidden++;
        const alt = picWordSet(s.getAttribute('aria-label'));
        const o = [...words(pic, false)].filter((x) => !alt.has(x)), n = [...words(pic, true)].filter((x) => !alt.has(x));
        if (o.length) res.oldShort.push(s.getAttribute('data-specimen')); if (n.length) res.newShort.push([s.getAttribute('data-specimen'), n.slice(0, 6)]);
      });
      const st = document.querySelector('[data-specimen="s-23-11-correct"]');
      res.step = [...st.querySelectorAll('*')].filter((el) => [...el.childNodes].some((n) => n.nodeType === 3 && n.textContent.trim()) && Math.abs(parseFloat(getComputedStyle(el).fontSize) - 38.4) < 0.05)
        .map((el) => [el.tagName, el.getAttribute('class'), el.getAttribute('style'), el.parentElement.matches('p.vf38-q[data-vf21-part="step"]'), el.matches('p.vf38-q[data-vf21-part="step"]'), el.textContent.slice(0, 30)]);
      return res;
    });
    console.log(w, JSON.stringify(r));
    await p.close();
  }
  await b.close();
})();
