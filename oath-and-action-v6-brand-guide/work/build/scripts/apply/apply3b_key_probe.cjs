const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch();
  for (const f of process.argv.slice(2)) {
    const p = await b.newPage({ viewport: { width: 360, height: 800 } });
    await p.goto('file://' + f, { waitUntil: 'domcontentloaded', timeout: 180000 }); await p.waitForTimeout(6000);
    const r = await p.evaluate(() => {
      const s = document.querySelector('[data-specimen="s-16-11-failure"]');
      const out = { stageW: s.getBoundingClientRect().width, items: [] };
      s.querySelectorAll('.oa-app-switch input[type="checkbox"]').forEach((i) => { i.checked = true; });
      const fr = s.querySelector('[data-oa-page-frame]');
      out.frame = fr ? { w: fr.getAttribute('data-w'), h: fr.getAttribute('data-h'), bw: fr.getBoundingClientRect().width, type: fr.getAttribute('data-oa-app-type') } : null;
      s.querySelectorAll('.oa-app-safe text').forEach((t) => { const sv = t.closest('svg'); const vb = sv.viewBox.baseVal; out.items.push([t.textContent, parseFloat(getComputedStyle(t).fontSize), sv.getBoundingClientRect().width, vb.width, !!t.closest('[data-oa-keyed]')]); });
      const all = [...document.querySelectorAll('[data-specimen^="s-16-"]')].map((x) => { const f = x.querySelector('[data-oa-page-frame]'); return f ? [x.getAttribute('data-specimen'), f.getAttribute('data-w'), +f.getBoundingClientRect().width.toFixed(2)] : null; }).filter(Boolean);
      out.all = all.filter((a) => /16-1[0-2]/.test(a[0]));
      return out;
    });
    console.log(f, JSON.stringify(r));
    await p.close();
  }
  await b.close();
})();
