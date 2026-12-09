// Fresh-eyes evidence pack, second capture (DR-458, D5-04). Run from work/build (playwright resolves there), after the browser gate says OK:
//   node scripts/fresh-eyes/fe_capture_web.cjs <guide page.html> <pack folder> [web] [shell] [identity]
// web:      the kit's nine web and atlas HTML exports, whole pages at 1440, 1024, 390 and 360 px in both themes at twice size,
//           and five pages' states: forced colors, 320 px, root type doubled (a stand-in for 200 percent text), the menu open,
//           two Tab stops. Writes <pack>/web/zoom/*.png and <pack>/web/index.json.
// shell:    the guide's own first screens (the top, the contents, Where to start, each part and chapter) as a reader meets
//           them, masthead and rail in place, at 1440 by 900 and 390 by 780, in the light theme, the only one the guide's own page has (D2-1133). Writes <pack>/shell/.
// identity: the identity masters drawn from their files at 16, 24, 48, 96 px and display size on Newsprint and Charcoal.
// One browser, one tab at a time.
const { chromium } = require('playwright');
const fs = require('fs'), path = require('path');
const [, , GUIDE, PACK, ...STEPS] = process.argv;
const ROOT = path.resolve(__dirname, '../../../..');
const EXP = path.join(ROOT, 'work/build/exports/phase-4');
const want = (s) => !STEPS.length || STEPS.includes(s);
const bare = (f) => f.replace(/^\d{8}_/, '').replace(/\.html$/, '');

async function web(browser) {
  const out = path.join(PACK, 'web/zoom'); fs.mkdirSync(out, { recursive: true });
  const idx = {};
  const pages = fs.readdirSync(EXP).filter((f) => /^\d{8}_(Web|Atlas)-.*\.html$/.test(f)).sort();
  const STATES = /Web-Home-Page|Web-Article-Page|Web-Act-Page|Atlas-Home-Page|Atlas-Reform/;
  for (const f of pages) {
    for (const width of [1440, 1024, 390, 360]) {
      const ctx = await browser.newContext({ viewport: { width, height: width >= 1024 ? 900 : 844 }, deviceScaleFactor: 2, reducedMotion: 'reduce' });
      const page = await ctx.newPage();
      await page.goto('file://' + path.join(EXP, f), { waitUntil: 'load' });
      await page.evaluate(() => document.fonts.ready);
      for (const theme of ['light', 'dark']) {
        await page.evaluate((t) => document.documentElement.setAttribute('data-oa-theme', t), theme);
        await page.waitForTimeout(150);
        const name = `${bare(f)}-${width}-${theme}.png`;
        try { await page.screenshot({ path: path.join(out, name), fullPage: true, animations: 'disabled' });
          idx[name] = { source: `work/build/exports/phase-4/${f}`, width, dpr: 2, theme };
        } catch (e) { idx[name] = { error: String(e).slice(0, 200) }; }
      }
      await ctx.close();
    }
    if (!STATES.test(f)) continue;
    // forced colors at 1440 and 390
    for (const width of [1440, 390]) {
      const ctx = await browser.newContext({ viewport: { width, height: width >= 1024 ? 900 : 844 }, deviceScaleFactor: 2, forcedColors: 'active', reducedMotion: 'reduce' });
      const page = await ctx.newPage();
      await page.goto('file://' + path.join(EXP, f), { waitUntil: 'load' });
      await page.evaluate(() => document.fonts.ready);
      const name = `${bare(f)}-${width}-forced-colors.png`;
      try { await page.screenshot({ path: path.join(out, name), fullPage: true, animations: 'disabled' });
        idx[name] = { source: `work/build/exports/phase-4/${f}`, width, dpr: 2, state: 'forced colors emulated in Chromium' };
      } catch (e) { idx[name] = { error: String(e).slice(0, 200) }; }
      await ctx.close();
    }
    // 320 px reflow; root type doubled; the menu open; two Tab stops
    {
      const ctx = await browser.newContext({ viewport: { width: 320, height: 640 }, deviceScaleFactor: 2, reducedMotion: 'reduce' });
      const page = await ctx.newPage();
      await page.goto('file://' + path.join(EXP, f), { waitUntil: 'load' });
      await page.evaluate(() => { document.documentElement.setAttribute('data-oa-theme', 'light'); return document.fonts.ready; });
      const sw = await page.evaluate(() => ({ scroll: document.documentElement.scrollWidth, client: document.documentElement.clientWidth }));
      const name = `${bare(f)}-320-light.png`;
      try { await page.screenshot({ path: path.join(out, name), fullPage: true, animations: 'disabled' });
        idx[name] = { source: `work/build/exports/phase-4/${f}`, width: 320, dpr: 2, state: `320 px reflow; scroll width ${sw.scroll}, window ${sw.client}` };
      } catch (e) { idx[name] = { error: String(e).slice(0, 200) }; }
      await ctx.close();
    }
    {
      const ctx = await browser.newContext({ viewport: { width: 1440, height: 900 }, deviceScaleFactor: 1, reducedMotion: 'reduce' });
      const page = await ctx.newPage();
      await page.goto('file://' + path.join(EXP, f), { waitUntil: 'load' });
      await page.evaluate(() => { document.documentElement.setAttribute('data-oa-theme', 'light'); document.documentElement.style.fontSize = '200%'; return document.fonts.ready; });
      await page.waitForTimeout(200);
      const sw = await page.evaluate(() => ({ scroll: document.documentElement.scrollWidth, client: document.documentElement.clientWidth }));
      let name = `${bare(f)}-1440-type-doubled.png`;
      try { await page.screenshot({ path: path.join(out, name), fullPage: true, animations: 'disabled' });
        idx[name] = { source: `work/build/exports/phase-4/${f}`, width: 1440, dpr: 1, state: `root font size doubled, a stand-in for 200 percent text; scroll width ${sw.scroll}, window ${sw.client}` };
      } catch (e) { idx[name] = { error: String(e).slice(0, 200) }; }
      await page.evaluate(() => { document.documentElement.style.fontSize = ''; window.scrollTo(0, 0); });
      await page.keyboard.press('Tab'); await page.keyboard.press('Tab'); await page.keyboard.press('Tab');
      const foc = await page.evaluate(() => { const e = document.activeElement; return e ? (e.tagName + ' ' + (e.textContent || e.getAttribute('aria-label') || '').trim().slice(0, 40)) : 'none'; });
      name = `${bare(f)}-1440-third-tab-stop.png`;
      try { await page.screenshot({ path: path.join(out, name), animations: 'disabled' });
        idx[name] = { source: `work/build/exports/phase-4/${f}`, width: 1440, dpr: 1, state: `the first screen after three Tab presses; focus on: ${foc}` };
      } catch (e) { idx[name] = { error: String(e).slice(0, 200) }; }
      await ctx.close();
    }
    if (/^.{9}Web-/.test(f)) {
      for (const theme of ['light', 'dark']) {
        const ctx = await browser.newContext({ viewport: { width: 390, height: 780 }, deviceScaleFactor: 2, reducedMotion: 'reduce' });
        const page = await ctx.newPage();
        await page.goto('file://' + path.join(EXP, f), { waitUntil: 'load' });
        await page.evaluate((t) => { document.documentElement.setAttribute('data-oa-theme', t); return document.fonts.ready; }, theme);
        const btn = await page.$('button[aria-controls], button[aria-haspopup], header button');
        let state = 'no menu button found';
        if (btn) { await btn.click().catch(() => {}); await page.waitForTimeout(250); state = 'the menu open at 390 px'; }
        const name = `${bare(f)}-390-${theme}-menu-open.png`;
        try { await page.screenshot({ path: path.join(out, name), animations: 'disabled' });
          idx[name] = { source: `work/build/exports/phase-4/${f}`, width: 390, dpr: 2, theme, state };
        } catch (e) { idx[name] = { error: String(e).slice(0, 200) }; }
        await ctx.close();
      }
    }
    fs.writeFileSync(path.join(PACK, 'web/index.json'), JSON.stringify(idx, null, 1));
  }
  fs.writeFileSync(path.join(PACK, 'web/index.json'), JSON.stringify(idx, null, 1));
  console.log('web:', Object.keys(idx).length, 'pictures;', Object.values(idx).filter((v) => v.error).length, 'failed');
}

async function shell(browser) {
  const out = path.join(PACK, 'shell'); fs.mkdirSync(out, { recursive: true });
  const idx = {};
  // The guide's own page stays on Newsprint whatever the device asks (D2-1133), so there is no dark shell to capture;
  // the plates' dark theme is fe_capture.cjs's charcoal mode.
  const SETS = [[1440, 900, 'light'], [390, 780, 'light']];
  for (const [width, height, theme] of SETS) {
    const ctx = await browser.newContext({ viewport: { width, height }, deviceScaleFactor: width >= 1024 ? 1 : 2, reducedMotion: 'reduce', colorScheme: 'light' });
    await ctx.addInitScript((t) => { try { localStorage.setItem('oa-theme', t); } catch (e) {} }, theme);
    const page = await ctx.newPage();
    await page.goto('file://' + GUIDE, { waitUntil: 'load', timeout: 300000 });
    if (theme === 'dark') await page.evaluate(() => document.documentElement.setAttribute('data-oa-theme', 'dark'));
    await page.evaluate(() => document.fonts.ready);
    await page.waitForTimeout(500);
    let anchors = await page.evaluate(() => [...document.querySelectorAll('main > section[id], main section.chapter[id], section.part[id], [id^="part-"]')].map((e) => e.id)
      .filter((id, i, a) => a.indexOf(id) === i && !/^(rule-|s-|fig-)/.test(id)));
    anchors = ['top', 'contents', 'start', ...anchors.filter((a) => !['top', 'contents', 'start', 'main'].includes(a))];
    if (theme === 'dark') anchors = anchors.filter((a) => ['top', 'contents', 'start', 'purpose', 'color', 'data-visualization', 'components', 'web', 'reports'].includes(a));
    let n = 0;
    for (const a of anchors) {
      const ok = await page.evaluate((id) => { const e = document.getElementById(id); if (!e) return false; e.scrollIntoView({ block: 'start' }); return true; }, a);
      if (!ok) continue;
      await page.waitForTimeout(250);
      const name = `${String(++n).padStart(2, '0')}-${a}-${width}-${theme}.png`;
      try { await page.screenshot({ path: path.join(out, name), animations: 'disabled' });
        idx[`shell/${name}`] = { source: `version 21 page, the first screen at #${a}, with the masthead and rail as a reader meets them`, scale: width >= 1024 ? `true size, ${width} by ${height} px window, ${theme} theme` : `twice size, ${width} by ${height} px window, ${theme} theme` };
      } catch (e) { idx[`shell/${name}`] = { error: String(e).slice(0, 200) }; }
    }
    // a second screen at the top, and on the phone the menu open
    if (theme === 'light') {
      await page.evaluate(() => window.scrollTo(0, 0)); await page.waitForTimeout(200);
      await page.evaluate((h) => window.scrollTo(0, h), height - 80); await page.waitForTimeout(250);
      let name = `00-top-second-screen-${width}-${theme}.png`;
      try { await page.screenshot({ path: path.join(out, name), animations: 'disabled' });
        idx[`shell/${name}`] = { source: 'version 21 page, one screen below the top', scale: width >= 1024 ? 'true size' : 'twice size' };
      } catch (e) { idx[`shell/${name}`] = { error: String(e).slice(0, 200) }; }
      if (width < 1024) {
        await page.evaluate(() => window.scrollTo(0, 0));
        const btn = await page.$('.masthead button, header button');
        if (btn) { await btn.click().catch(() => {}); await page.waitForTimeout(300);
          name = `00-menu-open-${width}-${theme}.png`;
          try { await page.screenshot({ path: path.join(out, name), animations: 'disabled' });
            idx[`shell/${name}`] = { source: 'version 21 page, the guide\'s menu open on a phone', scale: 'twice size' };
          } catch (e) { idx[`shell/${name}`] = { error: String(e).slice(0, 200) }; }
        }
      }
    }
    fs.writeFileSync(path.join(out, 'index-shell.json'), JSON.stringify(idx, null, 1));
    await ctx.close();
  }
  // forced colors and 320 px on the guide's own top and three chapters
  for (const [width, height, label, opts] of [[1440, 900, 'forced-colors', { forcedColors: 'active' }], [320, 640, '320', {}]]) {
    const ctx = await browser.newContext({ viewport: { width, height }, deviceScaleFactor: width >= 1024 ? 1 : 2, reducedMotion: 'reduce', ...opts });
    const page = await ctx.newPage();
    await page.goto('file://' + GUIDE, { waitUntil: 'load', timeout: 300000 });
    await page.evaluate(() => document.fonts.ready); await page.waitForTimeout(500);
    const sw = await page.evaluate(() => ({ scroll: document.documentElement.scrollWidth, client: document.documentElement.clientWidth }));
    for (const a of ['top', 'start', 'identity', 'color', 'data-visualization', 'web']) {
      const ok = await page.evaluate((id) => { const e = document.getElementById(id); if (!e) return false; e.scrollIntoView({ block: 'start' }); return true; }, a);
      if (!ok) continue;
      await page.waitForTimeout(250);
      const name = `90-${a}-${label}.png`;
      try { await page.screenshot({ path: path.join(out, name), animations: 'disabled' });
        idx[`shell/${name}`] = { source: `version 21 page, the first screen at #${a}`, scale: `${label === '320' ? `a 320 px window at twice size; page scroll width ${sw.scroll}, window ${sw.client}` : 'forced colors emulated in Chromium, true size at 1440 px'}` };
      } catch (e) { idx[`shell/${name}`] = { error: String(e).slice(0, 200) }; }
    }
    fs.writeFileSync(path.join(out, 'index-shell.json'), JSON.stringify(idx, null, 1));
    await ctx.close();
  }
  console.log('shell:', Object.keys(idx).length, 'pictures;', Object.values(idx).filter((v) => v.error).length, 'failed');
}

async function identity(browser) {
  const out = path.join(PACK, 'identity'); fs.mkdirSync(out, { recursive: true });
  const ID = path.join(ROOT, 'work/build/assets/identity');
  const ROWS = [
    ['Wordmark (L1)', [['wordmark/20261028_Wordmark-16px-Master.svg', 16], ['wordmark/20261028_Wordmark-24px-Master.svg', 24], ['wordmark/20261028_Wordmark-Display-Master.svg', 48], ['wordmark/20261028_Wordmark-Display-Master.svg', 96]]],
    ['Ampersand B', [['ampersand/20261028_Amp-B-16px-Master.svg', 16], ['ampersand/20261028_Amp-B-24px-Master.svg', 24], ['ampersand/20261028_Amp-B-Display-Master.svg', 48], ['ampersand/20261028_Amp-B-Display-Master.svg', 96], ['ampersand/20261028_Amp-B-Display-Master.svg', 240]]],
    ['Lockmark', [['lockmark/20261028_Lockmark-16px-Master.svg', 16], ['lockmark/20261028_Lockmark-24px-Master.svg', 24], ['lockmark/20261108_Lockmark-48px-Master.svg', 48], ['lockmark/20261107_Lockmark-Display-Master.svg', 96], ['lockmark/20261107_Lockmark-Display-Master.svg', 240]]],
    ['L8 monogram', [['lockups/20261028_L8-Monogram-Master.svg', 16], ['lockups/20261028_L8-Monogram-Master.svg', 24], ['lockups/20261028_L8-Monogram-Master.svg', 48], ['lockups/20261028_L8-Monogram-Master.svg', 96]]],
    ['L3 horizontal lockup', [['lockups/20261110_L3-Horizontal-Master.svg', 48], ['lockups/20261110_L3-Horizontal-Master.svg', 96]]],
    ['S1 stacked lockup', [['lockups/20261107_S1-Stacked-Master-16px.svg', 33], ['lockups/20261107_S1-Stacked-Master-24px-Charcoal.svg', 50], ['lockups/20261107_S1-Stacked-Master-Charcoal.svg', 96], ['lockups/20261107_S1-Stacked-Master-Charcoal.svg', 240]]],
    ['Hinge badge', [['badge/20261028_Hinge-Badge-16px-Master.svg', 16], ['badge/20261028_Hinge-Badge-24px-Master.svg', 24], ['badge/20261028_Hinge-Badge-Display-Master.svg', 48], ['badge/20261028_Hinge-Badge-Display-Master.svg', 96]]],
    ['Hinge diagram', [['hinge/20261028_Hinge-Diagram-V2-Compact-Master.svg', 96], ['hinge/20261028_Hinge-Diagram-V2-Display-Master.svg', 240]]],
  ];
  const cell = (file, h) => {
    const p = path.join(ID, file);
    if (!fs.existsSync(p)) return `<div class="c"><div class="m">missing: ${file}</div></div>`;
    let svg = fs.readFileSync(p, 'utf8').replace(/<\?xml[^>]*>/, '');
    svg = svg.replace('<svg ', `<svg style="height:${h}px;width:auto;display:block" `);
    return `<div class="c">${svg}<div class="m">${h} px tall · ${file.split('/').pop().replace(/^\d{8}_/, '')}</div></div>`;
  };
  const block = (bg, ink, label) => `<section style="background:${bg};color:${ink};--link:${ink === '#121212' ? '#5D636D' : '#DCD9D2'}"><h2>${label}</h2>` +
    ROWS.map(([name, cells]) => `<h3>${name}</h3><div class="r">${cells.map(([f, h]) => cell(f, h)).join('')}</div>`).join('') + '</section>';
  const html = `<!doctype html><meta charset="utf-8"><style>body{margin:0;font:13px/1.4 system-ui,sans-serif}section{padding:24px 32px}h2{font-size:16px;margin:0 0 12px}h3{font-size:13px;margin:18px 0 8px;opacity:.75}
    .r{display:flex;gap:40px;align-items:flex-end;flex-wrap:wrap}.c{display:flex;flex-direction:column;gap:6px}.m{font-size:11px;opacity:.7;max-width:260px}</style>
    ${block('#DCD9D2', '#121212', 'Identity masters from work/build/assets/identity, drawn from their files in the ink of the text: Charcoal on Newsprint. The red ampersand and the keyline are chapter 03 and 04\'s plates.')}
    ${block('#121212', '#DCD9D2', 'The same files, Newsprint on Charcoal')}`;
  const file = path.join(out, 'identity-masters.html'); fs.writeFileSync(file, html);
  const idx = {};
  for (const dpr of [1, 2]) {
    const ctx = await browser.newContext({ viewport: { width: 1400, height: 900 }, deviceScaleFactor: dpr });
    const page = await ctx.newPage();
    await page.goto('file://' + file, { waitUntil: 'load' });
    const name = `identity-masters-${dpr}x.png`;
    await page.screenshot({ path: path.join(out, name), fullPage: true });
    idx[`identity/${name}`] = { source: 'work/build/assets/identity masters, drawn by fe_capture_web.cjs', scale: dpr === 1 ? 'true size; crop and enlarge with tools/crop.py --nearest to see the pixels' : 'twice size' };
    await ctx.close();
  }
  fs.writeFileSync(path.join(out, 'index-identity.json'), JSON.stringify(idx, null, 1));
  console.log('identity:', Object.keys(idx).length, 'pictures');
}

(async () => {
  const browser = await chromium.launch();
  if (want('identity')) await identity(browser);
  if (want('web')) await web(browser);
  if (want('shell')) await shell(browser);
  await browser.close();
})();
