// The website's shared parts (chat 11): the masthead with its parts and phone menu, the theme switch, the skip link and the
// site's script, each read from chapter 18's own files and changed only where the website's answers say (DR-307's seven
// parts, the accessibility lead's AL-05 to AL-11), never copied. The page renderers (web-site.mjs) put these around each
// page's content; the footer and the page bodies follow the design director's page specs.
//
// From c-18-masthead.html: the header, bar, home link with the 24 and 16 px wordmark masters, the parts' navigation, Menu,
// the dialog with its head, Close and its navigation; the Topics row and its list go (DR-307's parts hold no sublist), the
// parts become the site's, ids take the page's prefix, and every icon is a <use> of the guide's sprite (contract C4).
// From c-18-theme-switch.html: the fieldset alone, twice: in the menu after its head (AL-08), and in the footer as its fifth
// group, which the page shows from 64em (Apply 2, B02 with DR-480: FE6-08; the bar's own switch and its row are gone, so
// the bar is one row at every width). Each instance is its own radio group, both setting one target, so chapter 18's
// script keeps them showing one choice. The footer's instance is drawn by web-site.mjs's footer(), from theme_switch().
// DR-316 (AL11-1): a part's current value is the caller's, "page" on that part's own front page and "true" on the pages
// inside it (web-site.mjs); `true` alone still means "page".
import fs from 'fs';
import path from 'path';
import { CODE, esc } from '../lib.mjs';
import { sprite_icons } from './web-page.mjs';

const read = (f) => fs.readFileSync(path.join(CODE, f), 'utf8');
export const UTILITY_SPRITE = ['oa-sym-u-menu-24px', 'oa-sym-u-close-24px', 'oa-sym-u-selected-check-24px', 'oa-sym-u-another-site-16px'];

// chapter 18's switch, its fieldset alone, for one target and one radio group
// head: a heading element for the legend's word, where the switch stands as a group among headed groups (the footer's
// fifth group: the accessibility lead's R1.3, Apply 2), so a reader who moves by headings finds it and the radio group
// still takes its name from its legend. Apply 3 (DR-490, register row AL2-1; the accessibility lead's R1): the head holds
// its word twice, drawn and hidden from the accessibility tree, then in the tree and hidden from sight (the site's .vh),
// as web-site.mjs's foot_head() writes the footer's other heads, so a screen reader hears "Theme" and not its capitals
export function theme_switch({ theme = 'device', target = null, group = 'oa-theme', cls = '', head = null } = {}) {
  let f = read('c-18-theme-switch.html').match(/<fieldset class="oa-theme"[\s\S]*?<\/fieldset>/)[0];
  if (head) {
    if (!/<legend class="oa-theme-legend">[^<]+<\/legend>/.test(f)) throw new Error('the theme switch has no legend of plain words to head');
    f = f.replace(/(<legend class="oa-theme-legend">)([^<]+)(<\/legend>)/, `$1<${head}><span aria-hidden="true">$2</span><span class="vh">$2</span></${head}>$3`);
  }
  f = target ? f.replace(/data-oa-theme-for="[^"]*"/, `data-oa-theme-for="${target}"`) : f.replace(/\s*data-oa-theme-for="[^"]*"/, '');
  f = f.replace(/name="oa-theme"/g, `name="${group}"`).replace(/\s+checked>/g, '>').replace(new RegExp(`(value="${theme}")`), '$1 checked');
  if (cls) f = f.replace('class="oa-theme"', `class="oa-theme ${cls}"`);
  return sprite_icons(f).replace(/\s*\n\s*/g, ' ').replace(/<input\s+/g, '<input ');
}

// The masthead. parts: [{ label, href, current: false | 'page' | 'true' }]; pid prefixes every id; home: { href, name };
// sw: { theme, target, group } for the two switches
export function masthead({ pid, parts, home, sw }) {
  let h = read('c-18-masthead.html').match(/<header class="oa-masthead"[\s\S]*?<\/header>/)[0];
  const cur = (p) => (p.current ? ` aria-current="${p.current === true ? 'page' : p.current}"` : '');
  const bar = parts.map((p) => `<li><a class="oa-masthead-part" href="${esc(p.href)}"${cur(p)}>${esc(p.label)}</a></li>`).join('');
  const rows = parts.map((p) => `<li><a class="oa-masthead-row-link" href="${esc(p.href)}"${cur(p)}>${esc(p.label)}</a></li>`).join('');
  h = h.replace(/<ul class="oa-masthead-parts">[\s\S]*?<\/ul>/, `<ul class="oa-masthead-parts">${bar}</ul>`);
  h = h.replace(/<ul class="oa-masthead-list">[\s\S]*?<\/ul>/, `<ul class="oa-masthead-list">${rows}</ul>`);
  h = h.replace(/\s*<button\s+type="button"\s+class="oa-masthead-row"[\s\S]*?<\/button>\s*<ul class="oa-masthead-sub"[\s\S]*?<\/ul>/, '');
  h = h.replace(/href="#oa-masthead-page"/, `href="${esc(home.href)}"`);
  h = h.replace(/aria-label="Oath &amp; Action"/g, `aria-label="${esc(home.name)}"`);
  // Apply 2 (FE10-20): the name is marked so a browser's translator leaves it as it is
  h = h.replace(/<a class="oa-masthead-home"/, '<a class="oa-masthead-home" translate="no"');
  h = h.replace(/(id|aria-labelledby)="oa-masthead-dialog-name"/g, `$1="${pid}-menu-name"`).replace(/(id|aria-controls)="oa-masthead-dialog"/g, `$1="${pid}-menu"`);
  // AL-08: the switch at the top of the menu after its head (Apply 2, B02: the bar carries none; the footer holds it from 64em)
  h = h.replace(/(<\/div>\s*)(<nav\s+class="oa-masthead-dialog-nav")/, `$1${theme_switch({ ...sw, group: `${sw.group}-menu`, cls: 'oa-site-switch-menu' })}$2`);
  return sprite_icons(h).replace(/\s*\n\s*/g, ' ');
}

// Apply 2 (B02, B09): the rules of a chapter 18 code set that a page uses, read from the set's own file and never copied.
// A selector stays when every class of the set it names is one the page draws (keep: the classes, without their dot); a
// rule stays with the selectors that stay, and an @media block with the rules that stay. The set's specimen frame, its
// labels and the forms the page does not draw are left in chapter 18. rename gives the kept classes the page's own prefix.
// part: 'still' keeps the selectors a picture can show; 'live' keeps the ones only a pointer, a key or a script brings
// (hover, focus, a marker a browser draws, a disabled or hidden state), which a guide frame, a picture, never needs
const LIVE = /:hover|:focus|:active|::-webkit-details-marker|\[aria-disabled|\[hidden\]/;
export function set_rules(name, keep, rename = null, part = 'all') {
  const css = read(`c-18-${name}.css`).replace(/\/\*[\s\S]*?\*\//g, '');
  const kept = new Set(keep);
  const own = new RegExp(`\\.(oa-${name}[a-z0-9-]*)`, 'g');
  const stays = (sel) => { const cs = [...sel.matchAll(own)].map((m) => m[1]);
    return cs.length > 0 && cs.every((c) => kept.has(c)) && (part === 'all' || (part === 'live') === LIVE.test(sel)); };
  const walk = (text) => {
    const out = [];
    let i = 0;
    while (i < text.length) {
      const open = text.indexOf('{', i);
      if (open < 0) break;
      const prelude = text.slice(i, open).trim();
      let depth = 1, j = open + 1;
      for (; j < text.length && depth; j++) { if (text[j] === '{') depth++; else if (text[j] === '}') depth--; }
      const body = text.slice(open + 1, j - 1);
      i = j;
      if (prelude.startsWith('@')) { const inner = walk(body); if (inner) out.push(`${prelude}{${inner}}`); continue; }
      const sels = prelude.split(',').map((s) => s.replace(/\s+/g, ' ').trim()).filter(stays);
      if (sels.length) out.push(`${sels.join(',')}{${body.replace(/\s*\n\s*/g, '').trim()}}`);
    }
    return out.join('\n');
  };
  const got = walk(css);
  if (part !== 'live') for (const c of kept) if (!got.includes('.' + c)) throw new Error(`chapter 18's set ${name} has no rule for .${c}`);
  // rename: the page's own prefix in place of the set's (oa-<name>), where a page must not carry the set's class names
  return rename ? got.replace(new RegExp(`\\.oa-${name}(?![a-z0-9])`, 'g'), `.${rename}`).replace(new RegExp(`\\.oa-${name}-`, 'g'), `.${rename}-`) : got;
}
// a utility icon of a chapter 18 set, as the set draws it, by <use> of the guide's sprite (the chevron of a disclosure)
export function set_icon(name, cls, rename = null) {
  const m = read(`c-18-${name}.html`).match(new RegExp(`<svg\\s+class="${cls}"[\\s\\S]*?<\\/svg>`));
  if (!m) throw new Error(`chapter 18's set ${name} draws no svg.${cls}`);
  const svg = sprite_icons(m[0]).replace(/\s*\n\s*/g, ' ');
  return rename ? svg.replace(`class="${cls}"`, `class="${cls.replace(`oa-${name}`, rename)}"`) : svg;
}

// Apply 2 (B09; the accessibility lead's R7): Rule 18.14's download and Rule 18.13's copy button, each as chapter 18's set
// draws it, with the page's own words and file. download_row: the set's first row, its link pointed at file under its
// name; copy_button and copy_status: the set's button with its label, and its status line, empty until a press.
// said: the words the set's script puts after "Copied" in the status line, hidden from a screen reader in the button,
// whose name is its label alone.
export function download_row({ href, name, label }) {
  const m = read('c-18-download.html').match(/<p class="oa-download-row"><a\s+class="oa-download"\s+href="[^"]*"\s+download="[^"]*">[\s\S]*?<\/a><\/p>/);
  if (!m) throw new Error('chapter 18\'s download set has no row to read');
  const row = m[0].replace(/href="[^"]*"/, `href="${esc(href)}"`).replace(/download="[^"]*"/, `download="${esc(name)}"`)
    .replace(/(<span class="oa-download-label">)[\s\S]*?(<\/span>)/, `$1${label}$2`);
  return sprite_icons(row).replace(/\s*\n\s*/g, ' ').replace(/<a /, '<a ');
}
export function copy_button({ label, said }) {
  const m = read('c-18-copy.html').match(/<button type="button" class="oa-copy-button">[\s\S]*?<\/button>/);
  if (!m) throw new Error('chapter 18\'s copy set has no button to read');
  const b = m[0].replace(/(<span class="oa-copy-label">)[\s\S]*?(<\/span>)/, `$1${esc(label)}$2`)
    .replace(/<span class="oa-copy-vh">[\s\S]*?<\/span>/, `<span class="oa-copy-vh" aria-hidden="true">${esc(said)}</span>`);
  return sprite_icons(b).replace(/\s*\n\s*/g, ' ');
}
export function copy_status() {
  const m = read('c-18-copy.html').match(/<p class="oa-copy-status" role="status">[\s\S]*?<\/p>/);
  if (!m) throw new Error('chapter 18\'s copy set has no status line to read');
  return sprite_icons(m[0]).replace(/\s*\n\s*/g, ' ');
}
export const copy_js = () => read('c-18-copy.js');

export const masthead_css = () => read('c-18-masthead.css');
export const switch_css = () => read('c-18-theme-switch.css');
export const masthead_js = () => read('c-18-masthead.js');
export const switch_js = () => read('c-18-theme-switch.js');
export const switch_head_js = () => read('c-18-theme-switch.head.js');

// AL-06, the website's addition to chapter 18's masthead script (not chapter 18's code set): when the window widens past
// the breakpoint while the menu is open, the menu closes and focus goes to the current part's link in the bar, or to the
// home link when no part is current, since Menu is then hidden. bp_em is the masthead's breakpoint in em.
// DR-317 (AL11-2): W1's scroll padding (2.4.11) is chapter 18's own now, in c-18-masthead.css and c-18-masthead.js, which
// masthead_css() and masthead_js() read; the site's copies of it (D4-161) went, so one rule holds it.
// DR-333 (chat 13b): the current part is [aria-current]:not([aria-current="false"]), as chapter 18's code set reads it.
export function close_on_widen_js(bp_em) {
  return `(function () {
  var mq = window.matchMedia('(min-width: ${bp_em}em)');
  function widened() {
    if (!mq.matches) return;
    document.querySelectorAll('[data-oa-masthead]').forEach(function (head) {
      var menu = head.querySelector('.oa-masthead-menu');
      var dialog = menu && document.getElementById(menu.getAttribute('aria-controls'));
      if (!dialog || !dialog.open) return;
      var to = head.querySelector('.oa-masthead-part[aria-current]:not([aria-current="false"])') || head.querySelector('.oa-masthead-home');
      dialog.addEventListener('close', function () { if (to) to.focus(); }, { once: true });
      dialog.close();
    });
  }
  if (mq.addEventListener) mq.addEventListener('change', widened); else mq.addListener(widened);
})();`;
}
