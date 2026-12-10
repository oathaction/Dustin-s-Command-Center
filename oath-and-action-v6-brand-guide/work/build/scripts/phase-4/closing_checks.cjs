// Phase 4's closing checks by script (chat 16, DR-438): the website's and the atlas's pages, the working email, the video's
// transcript and the report reader, read from the exports and the built guide. Run from work/build:
//   node ../build/scripts/phase-4/closing_checks.cjs --guide PAGE.html --out RESULTS.json [--shots DIR]
// One browser, one tab at a time. Exits 0 when every check passes, 1 otherwise; the results file says which.
//
// What it checks (the Gate 3 report's section 9 table, the rows a script can run):
//  1. Each web and atlas page (A04 to A20's nine HTML exports) at 1,440, 1,024, 390 and 360 px on its light theme, and
//     at 1,440 and 390 px in the dark theme: axe-core 4.10.2 with the guide check's tags (WCAG 2.0, 2.1 and 2.2 A and
//     AA), 0 violations; no sideways scroll.
//  2. A keyboard walk of each page at 1,440 and 390 px: Tab from the top through every control to the page's end, each
//     stop named (its accessible name is not empty) and drawn with a visible focus mark (an outline or a box shadow),
//     no stop repeated before the walk returns to the start.
//  3. The site's menu, wherever the page carries its button: at 390 px, Enter on the button opens the dialog with
//     aria-expanded="true", Tab never reaches the page behind the open dialog (one step to the browser's own controls
//     between cycles is the platform's), Escape closes it and focus returns to the button.
//  4. The theme switch, by keyboard, where the page draws it (Apply 2, B02 with DR-480; the accessibility lead's R1): from
//     64em in the footer's fifth group, under 64em at the top of the menu. Tab onto the theme radios, arrow to "dark"; the
//     root takes data-oa-theme="dark", the choice is stored as oa-theme, and it is still dark after a reload. The walk of
//     check 2 also counts the Tab presses from the top of the page to the switch.
//  5. The working email (A24's HTML) at 600 and 375 px, with images on and off: every link and every word still there,
//     each image's alt text present, no sideways scroll, axe at 0 violations, and the file under Gmail's 102 KB clip.
//  6. The video's transcript page: axe at 0 violations.
//  7. The report reader on the guide page (Rule 24's opener) at 1,440 and 390 px: every control reached by Tab and
//     named; Next turns the page and the status line says so; Previous then leaves its disabled state; the size radios
//     answer the arrow keys. The page is opened as a reader's browser gets it (Apply 1, Engineer S's contract C4: the
//     loading aid on, and the check waits for its pass to end).
// Apply 2 (Engineer W; the accessibility lead's R9, R10 and R11):
//  8. Forced colors (FE10-05): each web and atlas page at 1,440 and 390 px in a light and in a dark contrast theme,
//     captured one window at a time (a full-page capture draws the page's own ground where the browser gives the
//     system's). Every drawing outside a chart, 8 px or larger, is measured on the capture's pixels: its strongest
//     pixel against the ground around it, by the WCAG ratio; under 3 to 1 fails.
//  9. References (FE10-06): on every page and on the guide, every url(#id) in an attribute or a style, every href="#id"
//     and every ARIA or form reference by id finds its element.
// 10. The browser's default text size at 24 and 32 px (FE10-07), at 1,440 and 390 px: every numeral of a card's tracker
//     stays inside its disc (R11.6). Any sideways scroll at those sizes is written to the results and does not fail.
// Options: --only WORDS keeps the web and atlas pages whose file names hold any of the comma-separated words.
'use strict';
const { chromium } = require('playwright');
const fs = require('fs');
const path = require('path');

const ROOT = path.resolve(__dirname, '../../../..');
const EXP = path.join(ROOT, 'work/build/exports/phase-4');
const AXE = path.join(ROOT, 'work/build/node_modules/axe-core/axe.min.js');
const TAGS = ['wcag2a', 'wcag2aa', 'wcag21a', 'wcag21aa', 'wcag22aa'];
const args = process.argv.slice(2);
const opt = (k, d) => { const i = args.indexOf(k); return i >= 0 ? args[i + 1] : d; };
const GUIDE = opt('--guide');
const OUT = opt('--out', 'closing-checks.json');
const SHOTS = opt('--shots');

const ONLY = (opt('--only', '') || '').split(',').filter(Boolean);
const PAGES = fs.readdirSync(EXP).filter((f) => /^\d{8}_(Web|Atlas)-.*\.html$/.test(f) && (!ONLY.length || ONLY.some((w) => f.includes(w)))).sort();
const EMAIL = fs.readdirSync(EXP).find((f) => /Email-Working-Issue\.html$/.test(f));
const TRANSCRIPT = fs.readdirSync(EXP).find((f) => /Transcript\.html$/.test(f));

const results = { ran: new Date().toISOString(), guide: GUIDE, pages: {}, email: {}, transcript: {}, reader: {}, failures: [] };
const fail = (where, what) => results.failures.push(`${where}: ${what}`);

async function axe(page, where) {
  await page.addScriptTag({ path: AXE });
  const r = await page.evaluate(async (tags) => {
    const a = await window.axe.run(document, { runOnly: { type: 'tag', values: tags } });
    return a.violations.map((v) => ({ id: v.id, n: v.nodes.length, first: v.nodes[0] && v.nodes[0].target.join(' ') }));
  }, TAGS);
  if (r.length) fail(where, `axe: ${r.map((v) => `${v.id} (${v.n}, ${v.first})`).join('; ')}`);
  return r;
}

async function overflow(page) {
  return page.evaluate(() => document.documentElement.scrollWidth - document.documentElement.clientWidth);
}

// One Tab stop: what has focus, its name, and whether a focus mark is drawn
async function stop(page) {
  return page.evaluate(() => {
    const e = document.activeElement;
    if (!e || e === document.body) return null;
    const cs = getComputedStyle(e);
    // Apply 2 (B02; R3.5): a link whose target is a whole cell draws its ring on the box that covers the cell (its ::after)
    const drawn = (s) => (s.outlineStyle !== 'none' && parseFloat(s.outlineWidth) > 0) || (s.boxShadow && s.boxShadow !== 'none');
    const mark = drawn(cs) || ['::after', '::before'].some((x) => { const s = getComputedStyle(e, x); return s.content !== 'none' && drawn(s); });
    const lab = e.labels && e.labels[0] ? e.labels[0].textContent : '';
    const by = (e.getAttribute('aria-labelledby') || '').split(/\s+/).map((i) => (document.getElementById(i) || {}).textContent || '').join(' ');
    // a link or button named by its picture (the wordmark's home link: an svg with role="img" and aria-label)
    const pic = [...e.querySelectorAll('[aria-label], img[alt], svg title')].map((x) => x.getAttribute('aria-label') || x.getAttribute('alt') || x.textContent || '').join(' ');
    const name = (e.getAttribute('aria-label') || by || lab || ((e.innerText || '') + ' ' + pic).trim() || e.getAttribute('title') || e.getAttribute('alt') || e.value || '').replace(/\s+/g, ' ').trim();
    const path = [];
    for (let x = e; x && x !== document.body && path.length < 4; x = x.parentElement) path.unshift(x.tagName.toLowerCase() + (x.id ? '#' + x.id : '') + (x.className && typeof x.className === 'string' ? '.' + x.className.trim().split(/\s+/)[0] : ''));
    // Apply 2: a stop is its element, counted once. Two controls may share a place in the markup, a name and an address
    // (the home page's two "The six steps in words"), and a key made of those three read the second as the first again
    // and ended the walk early
    if (!e.__oaStop) { window.__oaStops = (window.__oaStops || 0) + 1; e.__oaStop = window.__oaStops; }
    return { key: String(e.__oaStop), where: path.join('>'), tag: e.tagName.toLowerCase(), name: name.slice(0, 80), mark,
      theme: !!(e.classList && e.classList.contains('oa-theme-input')) };
  });
}

async function walk(page, where, max = 400) {
  await page.evaluate(() => { document.activeElement && document.activeElement.blur(); window.scrollTo(0, 0); });
  const seen = new Map();
  const stops = [];
  for (let i = 0; i < max; i++) {
    await page.keyboard.press('Tab');
    const s = await stop(page);
    if (!s) { if (stops.length) break; continue; }
    if (seen.has(s.key)) break;
    seen.set(s.key, 1);
    stops.push(s);
    if (!s.name) fail(where, `Tab stop ${stops.length} (${s.tag}) has no name`);
    if (!s.mark) fail(where, `Tab stop ${stops.length} (${s.tag} "${s.name}") draws no focus mark`);
  }
  if (!stops.length) fail(where, 'no Tab stop');
  // R1.6: the presses from the top of the page to the theme switch, where the page shows one outside the menu
  const at = stops.findIndex((s) => s.theme);
  return { stops: stops.length, unnamed: stops.filter((s) => !s.name).length, unmarked: stops.filter((s) => !s.mark).length,
    ...(at >= 0 ? { tabs_to_theme_switch: at + 1 } : {}) };
}

async function menu(page, where) {
  const has = await page.$('button.oa-masthead-menu');
  if (!has) return { menu: 'none on this page' };
  const vis = await has.isVisible();
  if (!vis) return { menu: 'button hidden at this width' };
  await page.focus('button.oa-masthead-menu');
  await page.keyboard.press('Enter');
  await page.waitForTimeout(300);
  const open = await page.evaluate(() => {
    const b = document.querySelector('button.oa-masthead-menu');
    const d = document.getElementById(b.getAttribute('aria-controls'));
    return { expanded: b.getAttribute('aria-expanded'), open: !!(d && d.open) };
  });
  if (open.expanded !== 'true' || !open.open) fail(where, `menu: Enter left aria-expanded="${open.expanded}", open ${open.open}`);
  let outside = 0;
  for (let i = 0; i < 40; i++) {
    await page.keyboard.press('Tab');
    // a modal dialog keeps focus inside it; between cycles Chromium passes focus to its own controls, which the page sees
    // as the body, so only a stop on the page's content behind the dialog counts as leaving it
    const inside = await page.evaluate(() => { const d = document.querySelector('dialog[open]'); const e = document.activeElement; return e === document.body || !!(d && d.contains(e)); });
    if (!inside) outside++;
  }
  if (outside) fail(where, `menu: ${outside} of 40 Tab presses left the open dialog`);
  await page.keyboard.press('Escape');
  await page.waitForTimeout(300);
  const back = await page.evaluate(() => {
    const b = document.querySelector('button.oa-masthead-menu');
    return { expanded: b.getAttribute('aria-expanded'), focus: document.activeElement === b, open: !!document.querySelector('dialog[open]') };
  });
  if (back.open || back.expanded !== 'false' || !back.focus) fail(where, `menu: Escape left open ${back.open}, aria-expanded "${back.expanded}", focus on the button ${back.focus}`);
  return { menu: 'walked', opened: open, closed: back, tab_outside: outside };
}

async function theme(page, where) {
  // R1.9: from 64em the switch is the footer's (.oa-site-switch-foot); under 64em it is the menu's (.oa-site-switch-menu).
  // A page of another kind keeps any switch it shows
  await page.evaluate(() => { document.activeElement && document.activeElement.blur(); window.scrollTo(0, 0); });
  const foot = await page.$('.oa-site-switch-foot input.oa-theme-input:visible');
  let radio = foot || await page.$('input.oa-theme-input[value="light"]:visible, input.oa-theme-input[value="device"]:visible');
  let via = foot ? 'the footer' : 'the page';
  let presses = 0;
  if (foot) {
    // the keyboard's way in from the control before it: focus the last link of the footer's lists, then Tab
    const from = await page.evaluate(() => { const a = [...document.querySelectorAll('.ws-foot nav a')].pop(); if (a) a.focus(); return !!a; });
    if (!from) { fail(where, 'theme: the footer holds the switch and no link before it'); return { theme: 'not reached' }; }
  } else if (!radio && await page.$('button.oa-masthead-menu:visible')) {
    // on a phone the switch sits in the menu, so the walk opens the menu by keyboard first and Tabs inside it
    await page.focus('button.oa-masthead-menu');
    await page.keyboard.press('Enter');
    await page.waitForTimeout(300);
    radio = await page.$('dialog[open] .oa-site-switch-menu input.oa-theme-input, dialog[open] input.oa-theme-input');
    via = 'the menu';
  }
  if (!radio) return { theme: 'no switch at this width' };
  let reached = false;
  for (let i = 0; i < (foot ? 3 : 200) && !reached; i++) {
    await page.keyboard.press('Tab');
    presses++;
    reached = await page.evaluate(() => { const e = document.activeElement; return !!(e && e.classList && e.classList.contains('oa-theme-input')); });
  }
  if (!reached) { fail(where, `theme: Tab never reached the switch in ${via}`); return { theme: 'not reached', via }; }
  const inside = await page.evaluate(() => { const e = document.activeElement; return e.closest('.oa-site-switch-foot') ? 'the footer' : e.closest('dialog[open]') ? 'the menu' : 'the page'; });
  if (inside !== via) fail(where, `theme: Tab reached the switch in ${inside}, and this width shows it in ${via}`);
  for (let i = 0; i < 3; i++) {
    const v = await page.evaluate(() => document.activeElement.value);
    if (v === 'dark') break;
    await page.keyboard.press('ArrowRight');
  }
  const now = await page.evaluate(() => ({ root: document.documentElement.getAttribute('data-oa-theme'), stored: localStorage.getItem('oa-theme') }));
  await page.reload({ waitUntil: 'load' });
  const after = await page.evaluate(() => document.documentElement.getAttribute('data-oa-theme'));
  if (now.root !== 'dark' || now.stored !== 'dark' || after !== 'dark') fail(where, `theme: root ${now.root}, stored ${now.stored}, after reload ${after}`);
  await page.evaluate(() => localStorage.removeItem('oa-theme'));
  return { theme: 'walked', via, tabs_from_the_control_before: presses, chosen: now, after_reload: after };
}

// 9: every reference by id finds its element (R10.2). Runs in the page, so an id a script makes counts.
// A paint's url(#id) is read wherever it stands: in an attribute, in an element's own style, and in a style sheet's rule
// when an element the rule matches takes its paint from it (a rule that matches nothing, or whose elements point
// elsewhere by their own style, draws nothing). A link to a place
// on the page and an ARIA or form reference are read outside the guide's page frames alone: a frame is a picture, inert
// and hidden from assistive technology, and its links lead nowhere by design.
async function refs(page, where) {
  const bad = await page.evaluate(() => {
    const out = [];
    const has = (id) => { try { return !!document.getElementById(decodeURIComponent(id)); } catch (e) { return !!document.getElementById(id); } };
    const IDREFS = /^(aria-(labelledby|describedby|controls|owns|details|errormessage|flowto|activedescendant)|headers|list|form)$/;
    const urls = (v, at) => { for (const m of String(v).matchAll(/url\(\s*["']?#([^)"'\s]+)["']?\s*\)/g)) if (!has(m[1])) out.push(`url(#${m[1]}) in ${at}`); };
    for (const e of document.querySelectorAll('*')) {
      const picture = !!e.closest('[inert], [data-oa-picture]');
      for (const a of e.attributes) {
        const n = a.name, v = a.value;
        if (v.includes('url(')) urls(v, `${n} on ${e.tagName.toLowerCase()}`);
        if (picture) continue;
        if (IDREFS.test(n) || (n === 'for' && (e.tagName === 'LABEL' || e.tagName === 'OUTPUT'))) { for (const id of v.split(/\s+/).filter(Boolean)) if (!has(id)) out.push(`${n}="${id}" on ${e.tagName.toLowerCase()}`); }
        else if ((n === 'href' || n === 'xlink:href') && v.length > 1 && v[0] === '#' && v !== '#top' && e.tagName.toLowerCase() !== 'use') { if (!has(v.slice(1))) out.push(`${n}="${v}" on ${e.tagName.toLowerCase()}`); }
      }
      // a drawing's <use> is read in a picture too: it draws
      if (e.tagName.toLowerCase() === 'use') { const h = e.getAttribute('href') || e.getAttribute('xlink:href') || ''; if (h[0] === '#' && !has(h.slice(1))) out.push(`use href="${h}"`); }
    }
    const rules = (list) => { for (const r of list) { try {
      if (r.cssRules && r.cssRules.length && !r.selectorText) { rules(r.cssRules); continue; }
      if (r.selectorText && r.cssText.includes('url(') && /url\(\s*["']?#/.test(r.cssText)) {
        // the rule counts where an element it matches takes the paint from it: an element's own style may point elsewhere
        let els = []; try { els = [...document.querySelectorAll(r.selectorText)]; } catch (e) { els = []; }
        const PAINTS = ['fill', 'stroke', 'clipPath', 'mask', 'filter', 'markerStart', 'markerMid', 'markerEnd'];
        for (const m of r.cssText.matchAll(/url\(\s*["']?#([^)"'\s]+)["']?\s*\)/g)) {
          if (has(m[1])) continue;
          if (els.some((el) => { const cs = getComputedStyle(el); return PAINTS.some((k) => String(cs[k] || '').includes('#' + m[1])); })) out.push(`url(#${m[1]}) in the rule ${r.selectorText.slice(0, 60)}`);
        }
      }
    } catch (e) { /* a sheet the page may not read */ } } };
    for (const s of document.styleSheets) { try { rules(s.cssRules); } catch (e) { /* the same */ } }
    return out;
  });
  if (bad.length) fail(where, `${bad.length} reference(s) by id find no element: ${[...new Set(bad)].slice(0, 6).join('; ')}`);
  return { broken: bad.length, first: [...new Set(bad)].slice(0, 12) };
}

// 8: forced colors. Every drawing outside a chart, measured on a capture of the window it stands in (R9.3)
async function forced(browser, f, w, scheme) {
  const where = `${f} ${w} forced colors, ${scheme}`;
  const ctx = await browser.newContext({ viewport: { width: w, height: 900 }, forcedColors: 'active', colorScheme: scheme, deviceScaleFactor: 1 });
  const page = await ctx.newPage();
  await page.goto('file://' + path.join(EXP, f), { waitUntil: 'load' });
  await page.evaluate(() => document.fonts.ready);
  const boxes = await page.evaluate(() => [...document.querySelectorAll('svg')].filter((s) => !s.closest('.oa-sprite, symbol, defs, .oac-fig, [hidden]') && !s.ownerSVGElement)
    .map((s) => { const r = s.getBoundingClientRect(); const cs = getComputedStyle(s);
      return { x: r.left + scrollX, y: r.top + scrollY, w: r.width, h: r.height, shown: cs.display !== 'none' && cs.visibility !== 'hidden' && r.width >= 8 && r.height >= 8,
        what: (s.getAttribute('data-icon') || s.getAttribute('data-oa-master') || s.getAttribute('class') || 'svg') + ' in ' + ((s.parentElement && (s.parentElement.getAttribute('class') || s.parentElement.tagName.toLowerCase())) || '') }; })
    .filter((b) => b.shown && b.x >= 0 && b.x + b.w <= innerWidth + 0.5));
  const docH = await page.evaluate(() => document.documentElement.scrollHeight);
  const out = [];
  const done = new Set();
  for (let top = 0; top < docH; top += 700) {
    await page.evaluate((y) => window.scrollTo(0, y), top);
    const at = await page.evaluate(() => scrollY);
    const mine = boxes.map((b, i) => ({ ...b, i })).filter((b) => !done.has(b.i) && b.y - 3 >= at && b.y + b.h + 3 <= at + 900);
    if (!mine.length) continue;
    const png = (await page.screenshot()).toString('base64');
    const got = await page.evaluate(async ({ png, list, at }) => {
      const bmp = await createImageBitmap(await (await fetch('data:image/png;base64,' + png)).blob());
      const c = document.createElement('canvas'); c.width = bmp.width; c.height = bmp.height;
      const g = c.getContext('2d', { willReadFrequently: true }); g.drawImage(bmp, 0, 0);
      const lum = (r, gg, b) => { const f = (v) => { v /= 255; return v <= 0.04045 ? v / 12.92 : Math.pow((v + 0.055) / 1.055, 2.4); }; return 0.2126 * f(r) + 0.7152 * f(gg) + 0.0722 * f(b); };
      const ratio = (a, b) => { const [hi, lo] = a > b ? [a, b] : [b, a]; return (hi + 0.05) / (lo + 0.05); };
      return list.map((b) => {
        const x0 = Math.max(0, Math.floor(b.x) - 2), y0 = Math.max(0, Math.floor(b.y - at) - 2), x1 = Math.min(c.width, Math.ceil(b.x + b.w) + 2), y1 = Math.min(c.height, Math.ceil(b.y - at + b.h) + 2);
        const d = g.getImageData(x0, y0, x1 - x0, y1 - y0).data, W = x1 - x0, H = y1 - y0;
        // the ground: the commonest color on the ring two pixels outside the drawing's box
        const ring = {};
        for (let y = 0; y < H; y++) for (let x = 0; x < W; x++) { if (y > 1 && y < H - 2 && x > 1 && x < W - 2) continue; const k = (y * W + x) * 4; const key = d[k] + ',' + d[k + 1] + ',' + d[k + 2]; ring[key] = (ring[key] || 0) + 1; }
        const ground = Object.entries(ring).sort((p, q) => q[1] - p[1])[0][0].split(',').map(Number);
        const gl = lum(...ground);
        let best = 1;
        for (let k = 0; k < d.length; k += 4) { const r = ratio(lum(d[k], d[k + 1], d[k + 2]), gl); if (r > best) best = r; }
        return { i: b.i, ratio: Math.round(best * 100) / 100, ground: ground.join(' ') };
      });
    }, { png, list: mine, at });
    for (const r of got) { done.add(r.i); out.push({ ...r, what: boxes[r.i].what, y: Math.round(boxes[r.i].y) }); }
  }
  const low = out.filter((r) => r.ratio < 3);
  for (const r of low.slice(0, 8)) fail(where, `a drawing measures ${r.ratio} to 1 against the system's ground (${r.ground}): ${r.what}, at y ${r.y}`);
  if (low.length > 8) fail(where, `${low.length - 8} more drawing(s) under 3 to 1`);
  if (SHOTS) { await page.evaluate(() => window.scrollTo(0, 0)); await shot(page, `${f.replace(/\.html$/, '')}-${w}-forced-${scheme}`); }
  await ctx.close();
  return { drawings: out.length, not_measured: boxes.length - out.length, under_3: low.length, lowest: out.length ? Math.min(...out.map((r) => r.ratio)) : null };
}

// 10: the browser's default text size (FE10-07; R11.6)
async function text_size(browser, f, w, px) {
  const where = `${f} ${w} default text ${px} px`;
  const ctx = await browser.newContext({ viewport: { width: w, height: 900 }, deviceScaleFactor: 1 });
  const page = await ctx.newPage();
  const cdp = await ctx.newCDPSession(page);
  await cdp.send('Page.setFontSizes', { fontSizes: { standard: px, fixed: Math.round(px * 13 / 16) } });
  await page.goto('file://' + path.join(EXP, f), { waitUntil: 'load' });
  await page.evaluate(() => document.fonts.ready);
  const got = await page.evaluate(() => {
    const root = parseFloat(getComputedStyle(document.documentElement).fontSize);
    const out = { root, overflow: document.documentElement.scrollWidth - document.documentElement.clientWidth, numerals: 0, outside: [] };
    for (const g of document.querySelectorAll('.ws-trk svg.mk g[data-icon]')) {
      const c = g.querySelector('circle'), t = g.querySelector('text');
      if (!c || !t) continue;
      const a = c.getBoundingClientRect(), b = t.getBoundingClientRect();
      if (!a.width) continue;
      out.numerals++;
      // the ink of a numeral is narrower than its line box; the box leaving the disc's box by more than a pixel fails
      if (b.left < a.left - 1 || b.right > a.right + 1 || b.top < a.top - 1 || b.bottom > a.bottom + 1) out.outside.push(`${t.textContent}: numeral ${Math.round(b.width)} by ${Math.round(b.height)} px in a disc ${Math.round(a.width)} px`);
    }
    return out;
  });
  if (Math.abs(got.root - px) > 0.5) fail(where, `the page's root text size is ${got.root} px; the browser's default did not take`);
  // sideways scroll at these sizes is recorded and not failed: R11.6 fails a numeral that leaves its disc, and the pages
  // as approved already scroll at 390 px with the default at 32 px (the footer's address, the Act page's table; my notes)
  if (got.outside.length) fail(where, `${got.outside.length} tracker numeral(s) leave their disc: ${got.outside.slice(0, 3).join('; ')}`);
  await ctx.close();
  return got;
}

async function shot(page, name) {
  if (!SHOTS) return;
  fs.mkdirSync(SHOTS, { recursive: true });
  await page.screenshot({ path: path.join(SHOTS, name + '.png') });
}

(async () => {
  const browser = await chromium.launch();
  // 1 to 4: the website's and the atlas's pages
  for (const f of PAGES) {
    const r = results.pages[f] = {};
    for (const w of [1440, 1024, 390, 360]) {
      const ctx = await browser.newContext({ viewport: { width: w, height: 900 } });
      const page = await ctx.newPage();
      await page.goto('file://' + path.join(EXP, f), { waitUntil: 'load' });
      await page.evaluate(() => localStorage.removeItem('oa-theme'));
      await page.evaluate(() => document.documentElement.setAttribute('data-oa-theme', 'light'));
      const where = `${f} ${w} light`;
      const x = { axe: await axe(page, where), overflow: await overflow(page) };
      if (x.overflow > 0) fail(where, `sideways scroll of ${x.overflow} px`);
      await shot(page, `${f.replace(/\.html$/, '')}-${w}-light`);
      if (w === 1440 || w === 390) {
        await page.evaluate(() => document.documentElement.setAttribute('data-oa-theme', 'dark'));
        x.dark_axe = await axe(page, `${f} ${w} dark`);
        x.dark_overflow = await overflow(page);
        if (x.dark_overflow > 0) fail(`${f} ${w} dark`, `sideways scroll of ${x.dark_overflow} px`);
        await shot(page, `${f.replace(/\.html$/, '')}-${w}-dark`);
        await page.evaluate(() => document.documentElement.setAttribute('data-oa-theme', 'light'));
        if (w === 1440) x.refs = await refs(page, `${f} references`);
        x.walk = await walk(page, `${f} ${w} walk`);
        x.menu = await menu(page, `${f} ${w}`);
        x.theme = await theme(page, `${f} ${w}`);
      }
      r[w] = x;
      await ctx.close();
    }
    // 8 and 10: forced colors in both schemes, and the browser's default text size, each in a context of its own
    r.forced = {}; r.text_size = {};
    for (const w of [1440, 390]) {
      for (const scheme of ['light', 'dark']) r.forced[`${w}-${scheme}`] = await forced(browser, f, w, scheme);
      for (const px of [24, 32]) r.text_size[`${w}-${px}`] = await text_size(browser, f, w, px);
    }
  }
  // 5: the working email
  {
    const size = fs.statSync(path.join(EXP, EMAIL)).size;
    results.email = { file: EMAIL, bytes: size };
    if (size >= 102 * 1024) fail(EMAIL, `${size} bytes, at or past Gmail's 102 KB clip`);
    for (const w of [600, 375]) {
      const read = async (images) => {
        const ctx = await browser.newContext({ viewport: { width: w, height: 900 } });
        const page = await ctx.newPage();
        if (!images) await page.route('**/*.{png,jpg,jpeg,gif,webp}', (r) => r.abort());
        await page.goto('file://' + path.join(EXP, EMAIL), { waitUntil: 'load' });
        const got = await page.evaluate(() => ({
          words: document.body.innerText.replace(/\s+/g, ' ').trim(),
          links: [...document.querySelectorAll('a[href]')].map((a) => a.getAttribute('href')),
          alts: [...document.querySelectorAll('img')].map((i) => i.getAttribute('alt')),
        }));
        got.overflow = await overflow(page);
        got.axe = images ? await axe(page, `${EMAIL} ${w}`) : [];
        got.refs = images && w === 600 ? await refs(page, `${EMAIL} references`) : null;
        await shot(page, `email-${w}-${images ? 'images' : 'images-off'}`);
        await ctx.close();
        return got;
      };
      const on = await read(true);
      const off = await read(false);
      const missing = on.words.split(' ').filter((t) => !off.words.includes(t));
      const r = results.email[w] = { links_on: on.links.length, links_off: off.links.length, alts_empty: on.alts.filter((a) => a === null).length,
        words_lost_with_images_off: missing.length, overflow: on.overflow, axe: on.axe, ...(on.refs ? { refs: on.refs } : {}) };
      if (on.links.join() !== off.links.join()) fail(`${EMAIL} ${w}`, 'links differ with images off');
      if (missing.length) fail(`${EMAIL} ${w}`, `${missing.length} words lost with images off`);
      if (r.alts_empty) fail(`${EMAIL} ${w}`, `${r.alts_empty} images with no alt attribute`);
      if (on.overflow > 0) fail(`${EMAIL} ${w}`, `sideways scroll of ${on.overflow} px`);
    }
  }
  // 6: the transcript
  {
    const ctx = await browser.newContext({ viewport: { width: 1440, height: 900 } });
    const page = await ctx.newPage();
    await page.goto('file://' + path.join(EXP, TRANSCRIPT), { waitUntil: 'load' });
    results.transcript = { file: TRANSCRIPT, axe: await axe(page, TRANSCRIPT), refs: await refs(page, `${TRANSCRIPT} references`) };
    await ctx.close();
  }
  // 7: the report reader on the guide page
  if (GUIDE) {
    for (const w of [1440, 390]) {
      const ctx = await browser.newContext({ viewport: { width: w, height: 900 } });
      // contract C4 (Apply 1, Engineer S): the page as a reader's browser gets it, and the pass ended before anything is read
      await ctx.addInitScript(() => { window.oaAid = 1; });
      const page = await ctx.newPage();
      await page.goto('file://' + path.resolve(GUIDE), { waitUntil: 'load', timeout: 300000 });
      await page.waitForFunction(() => !document.documentElement.classList.contains('oa-loading'), null, { timeout: 300000 });
      await page.waitForTimeout(2000);
      if (w === 1440) results.guide_refs = await refs(page, 'the guide, references');
      const where = `reader ${w}`;
      const r = results.reader[w] = {};
      // start the walk from the element just before the reader, so Tab enters it as a reader would
      const ok = await page.evaluate(() => {
        const rd = document.querySelector('.oa-spreads');
        if (!rd) return false;
        rd.scrollIntoView({ block: 'center' });
        const t = document.createElement('button'); t.id = 'closing-check-start'; t.textContent = 'start';
        rd.parentNode.insertBefore(t, rd); t.focus();
        return true;
      });
      if (!ok) { fail(where, 'no reader on the page'); await ctx.close(); continue; }
      const stops = [];
      for (let i = 0; i < 12; i++) {
        await page.keyboard.press('Tab');
        const s = await page.evaluate(() => {
          const e = document.activeElement, rd = document.querySelector('.oa-spreads');
          if (!rd.contains(e)) return null;
          const cs = getComputedStyle(e);
          const name = (e.getAttribute('aria-label') || (e.labels && e.labels[0] && e.labels[0].textContent) || e.innerText || '').replace(/\s+/g, ' ').trim();
          return { cls: e.className, name, mark: (cs.outlineStyle !== 'none' && parseFloat(cs.outlineWidth) > 0) || cs.boxShadow !== 'none' };
        });
        if (!s) break;
        stops.push(s);
        if (!s.name) fail(where, `reader stop ${stops.length} (${s.cls}) has no name`);
        if (!s.mark) fail(where, `reader stop ${stops.length} (${s.cls}) draws no focus mark`);
      }
      r.stops = stops;
      const names = stops.map((s) => s.cls).join(' ');
      for (const c of ['oa-spreads-prev', 'oa-spreads-next', 'oa-spreads-size-input', 'oa-spreads-view']) {
        if (!names.includes(c) && c !== 'oa-spreads-view') fail(where, `Tab never reached .${c}`);
      }
      const status = () => page.evaluate(() => { const s = document.querySelector('.oa-spreads [role="status"], .oa-spreads [aria-live]'); return s ? s.textContent.replace(/\s+/g, ' ').trim() : ''; });
      const before = await status();
      await page.focus('.oa-spreads-next');
      await page.keyboard.press('Enter');
      await page.waitForTimeout(400);
      const after = await status();
      const prev = await page.evaluate(() => document.querySelector('.oa-spreads-prev').getAttribute('aria-disabled'));
      r.turn = { before, after, prev_disabled_after: prev };
      if (!after || after === before) fail(where, `Next: the status line read "${before}" and then "${after}"`);
      if (prev === 'true') fail(where, 'Previous stayed disabled after a turn');
      await page.focus('.oa-spreads-size-input[value="fit"]');
      await page.keyboard.press('ArrowRight');
      const size = await page.evaluate(() => (document.querySelector('.oa-spreads-size-input:checked') || {}).value);
      r.size_after_arrow = size;
      if (size !== 'full') fail(where, `the size radios: ArrowRight left "${size}"`);
      await ctx.close();
    }
  }
  await browser.close();
  results.pass = results.failures.length === 0;
  fs.writeFileSync(OUT, JSON.stringify(results, null, 1));
  console.log(`${results.pass ? 'PASS' : 'FAIL'}: ${PAGES.length} pages, the email, the transcript${GUIDE ? ', the reader' : ''}; ${results.failures.length} failure(s)`);
  results.failures.slice(0, 40).forEach((f) => console.log('  ' + f));
  process.exit(results.pass ? 0 : 1);
})();
