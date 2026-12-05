// Report renderer (chat 15, Engineer R; contract R15-C1 to R15-C4 in work/handoffs/phase-4/20261205_Chat-15-Engineer-R-Notes.md).
// Draws Research brief 01, the report of chapter 24, page by page on the report's page system (DD15a-1 and DD15a-2.1 in
// work/handoffs/phase-4/20261201_Chapter-24-25-Specs.md, with the design director's chat 15 corrections and the twenty-page
// specs, work/handoffs/phase-4/20261205_Chapter-24-Twenty-Page-Specs.md). It replaces chat 10's one-page studio sample.
//
// One content file draws the whole report (A44, specs/a44-research-brief-01.json): its "pages" list is the running order,
// one entry a page ({ n, template, form, chart }); a content file with "of" and "page" (A03) draws one page of it alone.
// Every word comes from the chapter 24 generator (phase4_ch24_build.py --page-words A44), which serves the editor's module;
// a word not written yet prints as its key in brackets, ⟦A44.pages.3.headline⟧, and the plate is marked provisional.
//
// Units: points at printed size from the trim's top-left corner (72 to the inch); the page draws at 96 px to the inch, so
// 1 pt is 4/3 px and the trim is 816 by 1056 px. Every text block is placed by its first baseline (bl), on the 16.5 pt grid
// or its 2.75 pt fine grid, and build() measures each block's first baseline in Chromium and faults one more than 0.1 pt
// off. Charts are the chart kit's own drawings at the print scale (k = 16.5 / 21 pt a kit px, DV15a-2), never redrawn.
//
// render(spec) returns the pages' markup; build(args) captures the exports (each page's proof PNG at 2x, the tagged reading
// PDF, the press PDF through Engineer P's tool), runs the checks and returns the plate's views: one C4 page frame a page
// (p01 to p20), the parts the rules show (p03-<part>), and the reader (DD15a-3, AL15a-1 to AL15a-7).
import fs from 'fs';
import path from 'path';
import { spawnSync } from 'child_process';
import { ROOT, esc, frame, identity_sprite, mark, plate, symbolize } from '../lib.mjs';
import { chart_still, self_close } from './kit-frame.mjs';
import { print_font_css, press_pdf, reading_pdf, verapdf } from './print-parts.mjs';

export const type = 'report-page';
export const GEN24 = 'work/build/scripts/phase-4/phase4_ch24_build.py';
const LOCK24 = 'work/build/assets/identity/lockmark/20261109_Lockmark-24px-Master-Outline.svg';
const L3P = 'work/build/assets/identity/lockups/20261110_L3-Horizontal-Print-Master.svg';   // viewBox 0 -55.09 1256.49 218.18; cap 4 to 104
const AMPB = 'work/build/assets/identity/ampersand/20261028_Amp-B-Display-Master.svg';      // viewBox 0 -1.34 93.29 102.69; cap 0 to 100
const WMD = 'work/build/assets/identity/wordmark/20261028_Wordmark-Display-Master.svg';     // viewBox 0 0 978.31 108; cap 4 to 104
const DATA = 'work/build/data/illustrative-research-brief-01.csv';

// ------------------------------------------------------------------------------------------------- the page system
// DD15a-1.1 to 1.4: Letter trim, 9 pt bleed, mirrored margins (60 outside, 48 inside), twelve columns of 31 pt with 12 pt
// gutters, a 16.5 pt baseline with a 2.75 pt fine grid
export const SYS = { trim: [612, 792], bleed: 9, b: 16.5, fine: 2.75, outside: 60, inside: 48, col: 31, gut: 12, safe: 18, live: 36 };
const PX = 4 / 3;                                   // px a point at 96 px to the inch
export const W_PX = 816, H_PX = 1056;               // the trim in px
const r3 = (x) => Math.round(x * 1000) / 1000;
export const U = (n) => r3(n * SYS.b);              // the y of baseline unit n
const verso = (n) => n % 2 === 0;
export const X0 = (n) => (verso(n) ? SYS.outside : SYS.inside);            // column 1's left edge
export const CX = (n, c) => X0(n) + (c - 1) * (SYS.col + SYS.gut);        // column c's left edge
export const SPAN = (k) => k * (SYS.col + SYS.gut) - SYS.gut;              // k columns' width
const LIVE_W = SPAN(12);                                                     // 504

// DD15a-1.5: the print point scale. face: it (Inter Tight), inter, lora; tok: the type token whose family the style takes
export const STYLES = {
  display: { tok: 'title', face: 'it', w: 800, size: 69, lh: 66, track: -0.03 },
  cover: { tok: 'title', face: 'it', w: 800, size: 59, lh: 55, track: -0.03 },
  headline: { tok: 'section', face: 'it', w: 800, size: 32, lh: 33, track: -0.025 },
  figl: { tok: 'figure', face: 'it', w: 800, size: 66, lh: 66, track: -0.03 },
  figm: { tok: 'figure', face: 'it', w: 800, size: 48, lh: 49.5, track: -0.03 },
  h3: { tok: 'h3', face: 'it', w: 800, size: 20, lh: 22, track: -0.01 },
  h4: { tok: 'h4', face: 'it', w: 800, size: 14, lh: 16.5, track: -0.005 },
  quote: { tok: 'quote', face: 'lora', w: 400, size: 21, lh: 27.5, track: -0.02, italic: true },
  intro: { tok: 'intro', face: 'inter', w: 400, size: 14, lh: 22, track: 0 },
  body: { tok: 'body', face: 'inter', w: 400, size: 11, lh: 16.5, track: 0 },
  strong: { tok: 'body', face: 'inter', w: 600, size: 11, lh: 16.5, track: 0 },
  table: { tok: 'data-label', face: 'inter', w: 400, size: 11, lh: 16.5, track: 0, tab: true },
  caption: { tok: 'caption', face: 'inter', w: 400, size: 10, lh: 13.75, track: 0 },
  label: { tok: 'label', face: 'inter', w: 700, size: 10, lh: 13.75, track: 0.06, caps: true },
  foot: { tok: 'caption', face: 'inter', w: 400, size: 10, lh: 16.5, track: 0 },
  // the twenty-page specs' hand-over 2.1 (raised): the act numeral, three figure sizes, the feature headline, the quote at
  // display size and the rail's head
  numeral: { tok: 'figure', face: 'it', w: 800, size: 264, lh: 264, track: -0.03 },
  figxxl: { tok: 'figure', face: 'it', w: 800, size: 198, lh: 198, track: -0.03 },
  figxl: { tok: 'figure', face: 'it', w: 800, size: 99, lh: 99, track: -0.03 },
  headxl: { tok: 'section', face: 'it', w: 800, size: 44, lh: 49.5, track: -0.03 },
  quotexl: { tok: 'quote', face: 'lora', w: 400, size: 33, lh: 38.5, track: -0.02, italic: true },
  railhead: { tok: 'caption', face: 'inter', w: 600, size: 10, lh: 13.75, track: 0 },
};
// the faces' ascent and descent in em, as Chromium lays them out (measured at 2,048 px, chat 15, 01:20 UTC)
const FACE = { it: [0.96875, 0.24121], inter: [0.96875, 0.24121], lora: [1.00586, 0.27393] };
// A line box's baseline under its top, in px, as Chromium places it: ascent and descent rounded to whole px, the half
// leading floored (measured on twelve styles of the scale, chat 15; build() checks every block on the page it draws)
export function blo(st) {
  const s = STYLES[st], [a, d] = FACE[s.face];
  const S = s.size * PX, L = s.lh * PX, ra = Math.round(a * S), rd = Math.round(d * S);
  return Math.floor((L - (ra + rd)) / 2) + ra;
}
const top_px = (st, bl) => r3(bl * PX - blo(st));

function style_css() {
  return Object.entries(STYLES).map(([k, s]) => `.rp-${k}{font-family:var(--oa-type-${s.tok}-font-family);font-style:${s.italic ? 'italic' : 'normal'};font-weight:${s.w};`
    + `font-size:${s.size}pt;line-height:${s.lh}pt;letter-spacing:${s.track}em;${s.caps ? 'text-transform:uppercase;' : ''}${s.tab ? 'font-variant-numeric:tabular-nums;' : ''}}`).join('\n');
}

// ------------------------------------------------------------------------------------------------- words
// The generator's A44 entry, or {} until it prints one; stand() records each key a page prints as a stand-in
let WORDS = null;
const STANDS = [];
function words_all() {
  if (WORDS) return WORDS;
  WORDS = {};
  // OA_REPORT_WORDS names a script that prints the same JSON, for a test before the generator exists; a plate drawn from
  // it is marked provisional (words_from)
  const gen = process.env.OA_REPORT_WORDS || (fs.existsSync(path.join(ROOT, GEN24)) ? path.join(ROOT, GEN24) : null);
  if (gen) {
    const r = spawnSync('python3', ['-I', gen, '--page-words', 'A44'], { encoding: 'utf8', cwd: ROOT, maxBuffer: 64 * 1024 * 1024 });
    if (r.status === 0 && r.stdout.trim()) {
      try { const j = JSON.parse(r.stdout); WORDS = j.A44 || j; } catch (e) { WORDS = {}; }
    }
  }
  return WORDS;
}
const at = (o, keys) => keys.reduce((v, k) => (v == null ? v : v[k]), o);
// One page's words, as the editor's module gives them (phase4_ch24_words.py page_words(); the generator serves them under
// A44.pages as a list in reading order, each with its "number", or as an object keyed by number)
function PG(n) {
  const ps = words_all().pages;
  const o = (words_all().order || []).find((x) => +x.n === +n);
  if (Array.isArray(ps)) return (o && ps.find((p) => p.slug === o.slug)) || (!o && ps.find((p) => +p.number === +n)) || null;
  return ps ? ps[String(n)] || null : null;
}
// a page's word by its key path; a stand-in where the editor has not written it yet
function wd(n, key, shape = 'text') {
  const v = at(PG(n), key.split('.'));
  if (v != null && v !== '' && !(Array.isArray(v) && !v.length)) return v;
  const k = `⟦A44.${n}.${key}⟧`;
  STANDS.push(k);
  if (shape === 'lines') return [k];
  if (shape === 'list') return [];
  return k;
}
// a word the editor may leave out on purpose (null): the slot prints nothing
const opt = (n, key) => { const v = at(PG(n), key.split('.')); return v == null || v === '' ? null : v; };
function rw(key) {
  const v = at(words_all(), key.split('.'));
  if (v != null && v !== '') return v;
  const k = `⟦A44.${key}⟧`;
  STANDS.push(k);
  return k;
}

// ------------------------------------------------------------------------------------------------- type helpers
// DD15a-1.7.5: a figure never breaks from the word before it ("takes 25"); a no-break space joins them
const nbfig = (h) => h.replace(/(\S) (\d)/g, '$1\u00a0$2');
const tx = (s) => nbfig(esc(s));
const lines_html = (ls) => (Array.isArray(ls) ? ls : [ls]).map(tx).join('&nbsp;<br>');
// the Illustrative chip after an item, glued to its last word so it never starts a line alone (DD15a-2.1)
export function chip(words, cls = 'rp-chip') { return `<span class="${cls}">${esc(words)}</span>`; }
function glue_chip(html, words) {
  const m = html.match(/^([\s\S]*?)(\S+)$/);
  return m ? `${m[1]}<span class="rp-glue">${m[2]}${chip(words)}</span>` : html + chip(words);
}
// The page being drawn: what the build measured of it on the last pass (CTX.lines, each keyed block's line count) and the
// blocks it lets take a soft hyphen (CTX.hyph); the first pass knows neither
let CTX = { lines: {}, hyph: new Set() };
const LN = (k, dflt) => (CTX.lines[k] != null ? CTX.lines[k] : dflt);
// DD15a-1.7.2 (chat 15): a soft hyphen only at a break the editor's module lists (HYPHENATION), only in a word of eight
// letters or more with four on each side, never in the block's last word
function soft_hyphens(html) {
  const list = words_all().hyphenation || {};
  const lastw = html.search(/\S+\s*$/);
  let out = html;
  for (const [word, broken] of Object.entries(list)) {
    const i = broken.indexOf('-');
    if (word.length < 8 || i < 4 || word.length - i < 4 || broken.replace('-', '') !== word) continue;
    out = out.replace(new RegExp(`\\b${word}\\b`, 'g'), (m, off) => (off >= lastw ? m : m.slice(0, i) + '\u00ad' + m.slice(i)));
  }
  return out;
}
// one text block placed by its first baseline: x and w in pt, bl the baseline in pt; k names the block for the line check
function T(st, x, bl, w, html, o = {}) {
  const tag = o.tag || 'p';
  const at_ = (o.k ? ` data-k="${esc(o.k)}"` : '') + (o.attrs ? ' ' + o.attrs : '');
  const body = o.k && CTX.hyph.has(o.k) ? soft_hyphens(html) : html;
  return `<${tag} class="rp-t rp-${st}${o.cls ? ' ' + o.cls : ''}" data-bl="${r3(bl)}"${at_} style="left:${r3(x)}pt;top:${top_px(st, bl)}px;width:${r3(w)}pt${o.style ? ';' + o.style : ''}">${body}</${tag}>`;
}
// a rule: y its centre line in pt, from x over w pt, weight in pt, ink a token
const RULE = (x, y, w, wt, ink, cls = '') => `<i class="rp-rule${cls ? ' ' + cls : ''}" aria-hidden="true" style="left:${r3(x)}pt;top:${r3(y - wt / 2)}pt;width:${r3(w)}pt;height:${wt}pt;background:var(${ink})"></i>`;

// ------------------------------------------------------------------------------------------------- shared parts
// DD15a-2.1: the page head. A recto carries the lockmark (18 pt, x 48 to 66, its centre on the kicker's capitals); the kicker
// sits at x 60 on a verso, 9 pt after the lockmark on a recto, on unit 3 (49.5); the Illustrative chip 6 pt after it
function head(n, P, o = {}) {
  const rec = !verso(n) && !o.no_lockmark;
  const lm = rec ? mark(LOCK24, { cls: 'rp-lock', red: 'signature', attrs: `style="left:48pt;top:36.85pt"` }) : '';
  const kx = rec ? 75 : X0(n);
  const k = tx(o.kicker ?? wd(n, 'kicker'));
  const lw = opt(n, 'label');
  const lab = o.label !== false && lw ? glue_chip(k, lw) : k;
  return lm + T('label', kx, U(3), X0(n) + LIVE_W - kx, lab, { cls: 'rp-kicker', attrs: 'data-part="head"' });
}
// the evidence line on chart pages (DD15a-2.1): the evidence chip (Rule 13.1), 6 pt, the grade line in the caption style;
// a wrapped grade line starts under its own first letter
function evidence(n, bl, x = X0(n), w = LIVE_W, tail = '') {
  const lab = wd(n, 'evidence_label'), grade = opt(n, 'grade_line');
  return `<div class="rp-ev rp-caption" data-part="evidence" style="left:${r3(x)}pt;top:${top_px('caption', bl)}px;width:${r3(w)}pt" data-bl="${r3(bl)}">`
    + `<span class="rp-evchip rp-label">${tx(lab)}</span>${grade ? `<span class="rp-caption rp-evgrade">${tx(grade)}</span>` : ''}${tail}</div>`;
}
// DD15a-2.1: the running foot. A 0.75 pt Stone hairline across the live width on unit 44; the words on unit 45: the folio
// at the outside corner, 12 pt from the publication line
function foot(n) {
  const x = X0(n), line = tx(wd(n, 'foot.line'));
  const folio = `<span class="rp-folio">${n}</span>`, pub = `<span class="rp-pub">${line}</span>`;
  return RULE(x, U(44), LIVE_W, 0.75, '--oa-color-border-hairline-on-newsprint', 'rp-foot-rule')
    + T('foot', x, U(45), LIVE_W, verso(n) ? folio + pub : pub + folio, { tag: 'div', cls: `rp-foot ${verso(n) ? 'rp-foot-v' : 'rp-foot-r'}`, attrs: 'data-part="foot" data-artifact="pagination"' });
}

// ------------------------------------------------------------------------------------------------- the margin rail
// Hand-over 2.2: definitions, cross-references and notes in columns 10 to 12, each entry's first baseline on the baseline of
// the main-text line it serves (its anchor, a phrase the editor names), measured on the last pass; a later entry goes to the
// first unit 16.5 pt or more under the one above; the last line at or above 693. A phrase is marked in the text by anchor().
const RAIL_X = (n) => CX(n, 10), RAIL_W = SPAN(3);
// the main text with each rail entry's anchor phrase marked, so the build can read the line it sets on
function anchored(n, html) {
  const rail = opt(n, 'rail') || [];
  let out = html;
  rail.forEach((e, i) => {
    if (!e.anchor) return;
    const a = tx(e.anchor);
    const at_ = out.indexOf(a);
    if (at_ >= 0) out = out.slice(0, at_) + `<span data-anchor="${i}">${a}</span>` + out.slice(at_ + a.length);
  });
  return out;
}
function rail(n, ctx, dflt_bl = U(18)) {
  const rail_ = opt(n, 'rail') || [];
  if (!rail_.length) return '';
  let h = `<aside class="rp-grp rp-rail" data-part="rail">`, next = 0;
  rail_.forEach((e, i) => {
    const want = CTX.anchors && CTX.anchors[i] != null ? CTX.anchors[i] : dflt_bl;
    if (e.anchor && !(CTX.anchors && CTX.anchors[i] != null) && CTX.pass > 1) ctx.faults.push(`page ${n}: rail entry ${i + 1}'s anchor "${e.anchor}" is not in the page's text`);
    const bl = Math.max(want, next);
    const lines = LN(`rail.${i}`, 3);
    h += T('railhead', RAIL_X(n), bl, RAIL_W, tx(e.head), { k: `railhead.${i}`, cls: 'rp-railhead', attrs: `data-kind="${esc(e.kind || 'note')}"` });
    h += T('caption', RAIL_X(n), bl + 13.75, RAIL_W, tx(e.text), { k: `rail.${i}`, cls: 'rp-railtext' });
    const last = bl + 13.75 * lines;
    next = Math.ceil((last + SYS.b) / SYS.b - 1e-6) * SYS.b;
    if (last > U(42) + 0.01 && CTX.pass > 1) ctx.faults.push(`page ${n}: the rail's entry ${i + 1} ends on ${r3(last)} pt, under 693`);
  });
  return h + `</aside>`;
}

// ------------------------------------------------------------------------------------------------- charts
// The chart kit's own drawing of a spec at kit_px wide, set at its printed width in pt (k = 16.5 / 21); a spec the kit does
// not have yet stands as a keyline frame naming it, and faults
const K_PRINT = 16.5 / 21;
const KIT_CSS = { css: '' };
async function kit_chart(id, kit_px, faults) {
  if (!id || !fs.existsSync(path.join(ROOT, 'work/build/chart-kit/specs', `${String(id).toLowerCase()}.json`))) {
    faults.push(`chart ${id || '(none named)'}: the chart kit has no spec for it yet`);
    return null;
  }
  const d = await chart_still(String(id).toLowerCase(), kit_px);
  KIT_CSS.css = d.css;
  faults.push(...d.faults.map((x) => `${id} at ${kit_px} kit px: ${x}`));
  return d;
}
// a kit drawing placed at x, top in pt, at its print width; the drawing's own role and name kept (a figure in the PDF)
function place_chart(d, x, top, alt) {
  const wpt = r3(d.w * K_PRINT), hpt = r3(d.h * K_PRINT);
  let svg = d.svg.replace(/<svg\b/, `<svg style="width:${wpt}pt;height:${hpt}pt"`);
  svg = svg.replace(/\s(role|aria-labelledby|aria-describedby|aria-label|aria-hidden)="[^"]*"/, '').replace(/<svg\b/, `<svg role="img" aria-label="${esc(alt || d.spec.alt)}"`);
  return `<div class="rp-chart oa-surface-newsprint" data-part="chart" style="left:${r3(x)}pt;top:${r3(top)}pt;width:${wpt}pt;height:${hpt}pt">${svg}</div>`;
}
function chart_stand(id, x, top, w, h, what) {
  return `<div class="rp-chartstand" data-part="chart" style="left:${r3(x)}pt;top:${r3(top)}pt;width:${r3(w)}pt;height:${r3(h)}pt"><span class="rp-caption">⟦chart ${esc(id || 'to come')}: ${esc(what)}⟧</span></div>`;
}

// ------------------------------------------------------------------------------------------------- templates
// Each takes (n, P, ctx) and returns the page's inner markup in reading order. P is the running order's entry.
const TEMPLATES = {};

// R03, the executive summary (DD15a-2.2, with chat 15's corrections): headline, intro, three parts, the evidence line, the
// indicator row along the foot, the source line
TEMPLATES.summary = async (n, P, ctx) => {
  const x = X0(n);
  let h = head(n, P);
  h += T('headline', x, U(7), SPAN(10), lines_html(wd(n, 'headline', 'lines')), { tag: 'h2', attrs: 'data-part="headline"' });
  h += T('intro', x, U(11), SPAN(10), tx(wd(n, 'intro')), { k: 'intro', attrs: 'data-part="intro"' });
  const parts = wd(n, 'parts', 'list');
  const three = parts.length ? parts : [0, 1, 2].map((i) => ({ head: `⟦A44.${n}.parts.${i}.head⟧`, text: `⟦A44.${n}.parts.${i}.text⟧` }));
  const cols = three.length === 2 ? [[1, 6], [7, 6]] : [[1, 4], [5, 4], [9, 4]];
  h += `<div class="rp-grp" data-part="parts">` + three.map((pt, i) => T('h4', CX(n, cols[i][0]), U(17), SPAN(cols[i][1]), tx(pt.head), { tag: 'h3' })
    + T('body', CX(n, cols[i][0]), U(18), SPAN(cols[i][1]), tx(pt.text), { k: `parts.${i}` })).join('') + `</div>`;
  // chat 15 (R03): the rail follows the parts, three units under their last baseline wherever they end (396 for this issue)
  const last = U(18) + (Math.max(...three.map((_, i) => LN(`parts.${i}`, 7))) - 1) * SYS.b;
  h += evidence(n, last + U(3), x, LIVE_W, chip(wd(n, 'chart_label'), 'rp-chip rp-chip-data'));
  const d = P.chart ? await kit_chart(P.chart, 641, ctx.faults) : null;
  if (d) h += place_chart(d, x, last + U(4), opt(n, 'chart_alt'));
  else { const fg = wd(n, 'figures', 'list'); data_check(n, 'the figures', fg.map((f) => f.figure), 'rail', 'value', ctx); h += figure_row(n, fg, last + U(5), last + U(8), last + U(9)); }
  const src = Math.min(last + U(13), U(42));
  h += T('caption', x, src, LIVE_W, tx(wd(n, 'source_line')), { cls: 'rp-source', attrs: 'data-part="source"' });
  return h + foot(n);
};

// DD15a-1.5's Figure M row, set as live text where the kit does not draw the row (R03): each figure under its rule (0.79 pt,
// the kit's hairline at k) in a quarter of the live width, the figure at 48 pt in proportional figures, its ink shifted left
// by its first digit's side bearing (0.0156 em) to meet the rule's start, then its caption, at most 3 lines
function figure_row(n, figs, rule_y, fig_bl, cap_bl) {
  const list = figs.length ? figs : [0, 1, 2, 3].map((i) => ({ figure: `⟦A44.${n}.figures.${i}.figure⟧`, words: `⟦A44.${n}.figures.${i}.words⟧` }));
  const k = list.length, span = k === 4 ? 3 : k === 3 ? 4 : 6;
  return `<div class="rp-grp rp-figrow" data-part="figures">` + list.map((f, i) => {
    const cx = CX(n, 1 + i * span), w = SPAN(span);
    return `<div class="rp-grp">` + RULE(cx, rule_y, w, 0.79, '--oa-color-border-strong-on-newsprint')
      + T('figm', cx - 0.0156 * 48, fig_bl, w, tx(f.figure), { cls: 'rp-fig' })
      + T('caption', cx, cap_bl, w, tx(f.words), { k: `figures.${i}`, cls: 'rp-figcap' }) + `</div>`;
  }).join('') + `</div>`;
}

// ------------------------------------------------------------------------------------------------- the data file
// DV15-5: the worked example's one data file; every figure a page sets as live text is checked against it
let ROWS = null;
function data_rows(part) {
  if (!ROWS) {
    const t = fs.readFileSync(path.join(ROOT, DATA), 'utf8').trim().split('\n');
    const split = (l) => { const out = []; let cur = '', q = false; for (const ch of l) { if (ch === '"') q = !q; else if (ch === ',' && !q) { out.push(cur); cur = ''; } else cur += ch; } out.push(cur); return out; };
    const h = split(t[0]);
    ROWS = t.slice(1).map((l) => Object.fromEntries(split(l).map((v, i) => [h[i], v])));
  }
  return ROWS.filter((r) => r.part === part);
}
function data_check(n, what, words, part, field, ctx) {
  const rows = data_rows(part);
  const want = rows.map((r) => String(r[field]));
  const got = words.map((x) => String(x).replace(/\D/g, ''));
  const off_ = got.filter((g) => !want.includes(g));
  if (want.length && off_.length) ctx.faults.push(`page ${n}: ${what} print ${off_.join(', ')}, which the data file's ${part} rows (${want.join(', ')}) do not hold (DV15-5)`);
}

// an identity master placed in points; its paint variables take tokens through the class
function mk(rel, x, y, w, h, o = {}) {
  return mark(rel, { cls: `rp-mk${o.cls ? ' ' + o.cls : ''}`, label: o.label || null, red: o.red || null, attrs: `data-part="${o.part || 'mark'}" style="left:${r3(x)}pt;top:${r3(y)}pt;width:${r3(w)}pt;height:${r3(h)}pt"` });
}

// R01, the cover (DD15a-2.2 and 2.4): the L3 masthead with its wordmark's cap height at 16.5 pt, the issue numeral flush
// with the outside edge, the kicker, the title at the cover size, the dek; the published form takes the crop of B (480 pt
// cap height, its drawing's left edge at x 320, its baseline 48 pt under the trim, 34.6 percent of its ink outside), the
// photograph form the placeholder frame (Rule 16.8)
TEMPLATES.cover = async (n, P, ctx) => {
  const x = X0(n), k = 16.5 / 100;
  let h = mk(L3P, x, 66 - 159.09 * k, 1256.49 * k, 218.18 * k, { cls: 'rp-l3', label: rw('series.wordmark_read_aloud'), red: 'signature', part: 'masthead' });
  // the numeral's box ends 1.9 pt past x 552, the "1"'s right side bearing, so its ink is flush with the edge
  h += T('figm', 553.9 - 160, 75.75, 160, tx(wd(n, 'issue_numeral')), { cls: 'rp-num', attrs: 'data-part="numeral" aria-hidden="true"' });
  const lw = opt(n, 'label');
  h += T('label', x, U(7), LIVE_W, lw ? glue_chip(tx(wd(n, 'kicker')), lw) : tx(wd(n, 'kicker')), { cls: 'rp-kicker', attrs: 'data-part="kicker"' });
  h += T('cover', x, U(11), LIVE_W, lines_html(wd(n, 'title', 'lines')), { tag: 'h1', attrs: 'data-part="title"' });
  h += T('intro', x, U(17), SPAN(8), tx(wd(n, 'dek')), { k: 'dek', attrs: 'data-part="dek"' });
  if (P.form === 'photograph') h += placeholder(x, U(24.636), LIVE_W, 336, wd(n, 'photograph.label'), wd(n, 'photograph.lines', 'lines'));
  else h += mk(AMPB, 320, 840 - 101.34 * 4.8, 93.29 * 4.8, 102.69 * 4.8, { cls: 'rp-bcrop', part: 'crop-of-b' });
  return h;
};

// Rule 16.8 at print size: a keyline frame, four corner crop marks, 18 pt in, "Placeholder" and the art direction lines
function placeholder(x, top, w, hgt, label, lines) {
  const m = (cx, cy, dx, dy) => `<i class="rp-crop" style="left:${r3(cx + (dx < 0 ? -13.5 : 4.5))}pt;top:${r3(cy - 0.375)}pt;width:9pt;height:0.75pt"></i><i class="rp-crop" style="left:${r3(cx - 0.375)}pt;top:${r3(cy + (dy < 0 ? -13.5 : 4.5))}pt;width:0.75pt;height:9pt"></i>`;
  let ls = `<p class="rp-label rp-ph-l">${tx(label)}</p>` + lines.map((l) => `<p class="rp-caption">${tx(l)}</p>`).join('');
  return `<figure class="rp-ph" data-part="placeholder" style="left:${r3(x)}pt;top:${r3(top)}pt;width:${r3(w)}pt;height:${r3(hgt)}pt">${ls}</figure>`
    + `<div class="rp-grp" aria-hidden="true">${m(x, top, -1, -1)}${m(x + w, top, 1, -1)}${m(x, top + hgt, -1, 1)}${m(x + w, top + hgt, 1, 1)}</div>`;
}

// the "Illustrative data" chip at a chart's top-left edge, on its own baseline (Rule 13.8)
const chart_chip = (n, x, bl) => `<p class="rp-t rp-caption rp-chartchip" data-bl="${r3(bl)}" data-part="chart-label" style="left:${r3(x)}pt;top:${top_px('caption', bl)}px">${chip(wd(n, 'chart_label'), 'rp-chip rp-chip-alone')}</p>`;

// R06, the system map (DD15a-2.2): evidence line on 66, headline, reading guide under it on 181.5, the chart label on 280.5
// and the kit's process explainer from 297 (S100, one column at the print width, DV15-8), the source line on 693
TEMPLATES['system-map'] = async (n, P, ctx) => {
  const x = X0(n);
  let h = head(n, P) + evidence(n, U(4));
  h += T('headline', x, U(7), SPAN(10), lines_html(wd(n, 'headline', 'lines')), { tag: 'h2', attrs: 'data-part="headline"' });
  h += T('body', x, U(11), SPAN(8), tx(wd(n, 'reading_guide')), { k: 'reading_guide', attrs: 'data-part="reading-guide"' });
  h += chart_chip(n, x, U(17));
  const d = P.chart ? await kit_chart(P.chart, 641, ctx.faults) : null;
  h += d ? place_chart(d, x, U(18), opt(n, 'chart_alt')) : chart_stand(P.chart, x, U(18), LIVE_W, 308, 'the route, the kit’s process explainer (S100)');
  h += T('caption', x, U(42), LIVE_W, tx(wd(n, 'source_line')), { cls: 'rp-source', attrs: 'data-part="source"' });
  return h + foot(n);
};

// a table set on the grid: each row two units, its baseline 16.5 pt under the row's top; the head in the label style over a
// 1.5 pt Charcoal rule, rows over 0.75 pt Stone hairlines, the total in Inter 600 under a 0.75 pt Charcoal rule; figures
// right-aligned in tabular figures (DD15a-1.7.6); a real table, so the reading PDF tags its header cells
function table(x, head_bl, w, cols, t, o = {}) {
  const pad = (st) => r3(SYS.b - blo(st) / PX);
  const cell = (tag, st, v, i, extra = '') => `<${tag}${tag === 'th' ? ` scope="${o.row_head && i === 0 && st !== 'label' ? 'row' : 'col'}"` : ''} class="rp-${st}${i ? ' rp-num-c' : ''}" style="width:${r3(cols[i])}pt;padding-top:${pad(st)}pt"${extra}>${tx(v)}</${tag}>`;
  const bl_at = (bl) => ` data-bl="${r3(bl)}"`;
  let rows = `<thead><tr class="rp-tr-head">${t.head.map((v, i) => cell('th', 'label', v, i, i ? '' : bl_at(head_bl))).join('')}</tr></thead><tbody>`;
  t.rows.forEach((r, j) => { rows += `<tr>${r.map((v, i) => cell(i === 0 ? 'th' : 'td', 'table', v, i, i ? '' : bl_at(head_bl + (j + 1) * 2 * SYS.b))).join('')}</tr>`; });
  if (t.total) rows += `<tr class="rp-tr-total">${t.total.map((v, i) => cell(i === 0 ? 'th' : 'td', 'strong', v, i, i ? '' : bl_at(head_bl + (t.rows.length + 1) * 2 * SYS.b))).join('')}</tr>`;
  // the rules, each centred on the half unit under its row's baseline: 1.5 pt Charcoal under the head, 0.75 pt Stone under each
  // row, 0.75 pt Charcoal over the total
  const nrow = t.rows.length;
  let rules = RULE(x, head_bl + SYS.b, w, 1.5, '--oa-color-border-strong-on-newsprint');
  for (let j = 1; j <= nrow; j++) rules += RULE(x, head_bl + (2 * j + 1) * SYS.b, w, 0.75, t.total && j === nrow ? '--oa-color-border-strong-on-newsprint' : '--oa-color-border-hairline-on-newsprint');
  return `<table class="rp-tbl" data-part="${o.part || 'table'}" style="left:${r3(x)}pt;top:${r3(head_bl - SYS.b)}pt;width:${r3(w)}pt">${o.caption ? `<caption class="rp-vh">${tx(o.caption)}</caption>` : ''}${rows}</tbody></table>`
    + `<div class="rp-grp" aria-hidden="true">${rules}</div>`;
}

// R07, the evidence page (DD15a-2.2): evidence line, the headline that is the chart's title, the measure line and the
// reading guide, the chart label on 280.5 and the kit's ranked bar from 297 (S101), notes and source line, then the table
// in columns 1 to 4 with its head on 511.5
TEMPLATES.evidence = async (n, P, ctx) => {
  const x = X0(n);
  let h = head(n, P) + evidence(n, U(4));
  h += T('headline', x, U(7), SPAN(10), lines_html(wd(n, 'headline', 'lines')), { tag: 'h2', attrs: 'data-part="headline"' });
  h += T('caption', x, U(11), SPAN(8), tx(wd(n, 'measure_line')), { k: 'measure_line', attrs: 'data-part="measure"' });
  h += T('body', x, U(14), SPAN(8), tx(wd(n, 'reading_guide')), { k: 'reading_guide', attrs: 'data-part="reading-guide"' });
  h += chart_chip(n, x, U(17));
  const d = P.chart ? await kit_chart(P.chart, 641, ctx.faults) : null;
  h += d ? place_chart(d, x, U(18), opt(n, 'chart_alt')) : chart_stand(P.chart, x, U(18), LIVE_W, U(24) - U(18), 'the budget’s bars, the kit’s ranked bar (S101)');
  h += T('caption', x, U(26), SPAN(8), tx(wd(n, 'notes')), { k: 'notes', attrs: 'data-part="notes"' });
  h += T('caption', x, U(28), SPAN(8), tx(wd(n, 'source_line')), { cls: 'rp-source', attrs: 'data-part="source"' });
  const t = wd(n, 'table');
  if (t && t.head) {
    data_check(n, 'the table\'s figures', [...t.rows.map((r) => r[1]), t.total ? t.total[1] : null].filter((v) => v != null), 'allocation', 'value', ctx);
    h += table(x, U(31), SPAN(4), [SPAN(4) - 60, 60], t, { part: 'table', row_head: true });
  }
  return h + foot(n);
};

// A template the renderer does not draw yet: the page stands as its name, and the build faults
const missing = (n, P, ctx) => { ctx.faults.push(`page ${n}: template ${P.template} is not drawn yet`); return head(n, P) + T('headline', X0(n), U(7), SPAN(10), `⟦template: ${esc(P.template)}⟧`) + foot(n); };

// ------------------------------------------------------------------------------------------------- the page
const DARK = new Set(['opener', 'back-cover']);
const GROUND = { newsprint: '', charcoal: ' rp-dark', prussian: ' rp-dark rp-prussian' };
async function page(n, P, ctx) {
  CTX = { lines: {}, hyph: new Set(), ...ctx };
  const fn = TEMPLATES[P.template] || missing;
  const inner = await fn(n, P, ctx);
  const ground = GROUND[P.ground || (DARK.has(P.template) ? 'charcoal' : 'newsprint')];
  const name = (PG(n) || {}).name || `⟦A44.${n}.name⟧`;
  return `<section class="rp ${verso(n) ? 'rp-verso' : 'rp-recto'}${ground}" data-oa-application="A44" data-oa-page="${n}" data-oa-title="${esc(name)}" data-template="${esc(P.template)}" lang="en-US">${inner}</section>`;
}

export function css() {
  return `
.rp{position:relative;box-sizing:border-box;width:${W_PX}px;height:${H_PX}px;background:var(--oa-color-surface-newsprint);color:var(--oa-color-text-primary-on-newsprint);font-kerning:normal;font-variant-ligatures:common-ligatures;font-feature-settings:"kern" 1,"liga" 1,"calt" 1;font-synthesis:none;-webkit-font-smoothing:antialiased}
.rp.rp-dark{background:var(--oa-color-surface-charcoal);color:var(--oa-color-text-primary-on-charcoal)}
.rp.rp-prussian{background:var(--oa-color-surface-prussian);color:var(--oa-color-palette-white)}
.rp>*{position:absolute;margin:0}
.rp p,.rp h1,.rp h2,.rp h3,.rp h4{margin:0}
.rp-t{position:absolute;margin:0;display:block;white-space:normal;text-wrap:pretty;hyphens:manual;overflow-wrap:normal}
.rp h2.rp-t,.rp h3.rp-t{text-wrap:wrap;hyphens:manual}
${style_css()}
.rp-rule{position:absolute;display:block}
.rp-grp{position:absolute;left:0;top:0;width:100%;height:100%}
.rp-lock{position:absolute;width:18pt;height:18pt;color:var(--oa-color-text-primary-on-newsprint);--link:var(--oa-color-palette-stone);--lever:var(--oa-color-identity-signature-on-newsprint)}
.rp-glue{white-space:nowrap}
.rp-chip{display:inline-block;box-sizing:content-box;margin-left:6pt;padding:2pt 4.5pt 1pt;border:0.75pt solid var(--oa-color-border-strong-on-newsprint);font-family:var(--oa-type-label-font-family);font-style:normal;font-weight:700;font-size:10pt;line-height:7.25pt;letter-spacing:0.06em;text-transform:uppercase;color:var(--oa-color-text-primary-on-newsprint);vertical-align:baseline;white-space:nowrap}
.rp-dark .rp-chip{border-width:1pt;padding:1.75pt 4.25pt 0.75pt;border-color:var(--oa-color-text-primary-on-charcoal);color:var(--oa-color-text-primary-on-charcoal)}
.rp-prussian .rp-chip{border-color:var(--oa-color-palette-white);color:var(--oa-color-palette-white)}
.rp-prussian .rp-foot{color:var(--oa-color-palette-white);font-weight:600}
.rp-prussian .rp-foot-rule{display:none}
.rp-railhead{font-variant-numeric:tabular-nums}
.rp-ev{display:block;white-space:nowrap}
.rp-ev .rp-evchip{display:inline-block;padding:2pt 4.5pt 1pt;line-height:7.25pt;background:var(--oa-chart-color-chip-fill-on-newsprint);color:var(--oa-chart-color-chip-label-on-newsprint);vertical-align:baseline}
.rp-ev .rp-evgrade{margin-left:6pt;line-height:13.75pt;white-space:normal}
.rp-foot{display:flex;align-items:baseline;gap:12pt;white-space:nowrap}
.rp-foot-r{justify-content:flex-end}
.rp-folio{font-weight:600;font-variant-numeric:tabular-nums}
.rp-dark .rp-foot{color:var(--oa-color-text-primary-on-charcoal)}
.rp-chart{display:block}
.rp-mk{position:absolute;display:block;overflow:visible;color:var(--oa-color-text-primary-on-newsprint);--amp:var(--oa-color-identity-signature-on-newsprint);--lever:var(--oa-color-identity-signature-on-newsprint);--link:var(--oa-color-palette-stone)}
.rp-bcrop{color:var(--oa-color-text-primary-on-newsprint)}
.rp-num{text-align:right}
.rp-chartchip{white-space:nowrap}
.rp-chip-alone{margin-left:0}
.rp-ph{position:absolute;box-sizing:border-box;margin:0;padding:18pt;border:0.75pt solid var(--oa-color-border-strong-on-newsprint)}
.rp-ph p{margin:0}
.rp-ph .rp-ph-l{margin-bottom:2.75pt}
.rp-crop{position:absolute;display:block;background:var(--oa-color-border-strong-on-newsprint)}
.rp-tbl{position:absolute;border-collapse:separate;border-spacing:0;table-layout:fixed;margin:0}
.rp-tbl th,.rp-tbl td{box-sizing:border-box;height:33pt;padding:0;vertical-align:top;text-align:left}
.rp-tbl th.rp-num-c,.rp-tbl td.rp-num-c{text-align:right;font-variant-numeric:tabular-nums}
.rp-vh{position:absolute;width:1px;height:1px;overflow:hidden;clip-path:inset(50%);white-space:nowrap}
.rp-chart .oac-svg{display:block;max-width:none}
.rp .rp-chart{--oa-chart-color-secondary:var(--oa-chart-color-label-on-newsprint)}
.rp-chartstand{box-sizing:border-box;border:0.75pt dashed var(--oa-color-border-strong-on-newsprint);display:flex;align-items:center;justify-content:center}
`;
}

// ------------------------------------------------------------------------------------------------- render
// The running order: the content file's own list, or, for a content file that draws one page of another ("of"), that
// file's entry for its page
function merged(whole) {
  const go = words_all().order;
  if (!Array.isArray(go) || !go.length) return whole.pages;
  return go.map((g) => ({ ...(whole.pages.find((p) => p.n === g.n) || {}), n: g.n, template: g.template, slug: g.slug, ground: g.tone === 'dark' ? 'charcoal' : g.tone === 'prussian' ? 'prussian' : 'newsprint' }));
}
function order(spec) {
  if (spec.of) {
    const dir = spec.__dir || path.join(ROOT, 'work/build/app-kit/specs');
    const f = fs.readdirSync(dir).find((x) => x.toLowerCase().startsWith(String(spec.of).toLowerCase() + '-'));
    const whole = JSON.parse(fs.readFileSync(path.join(dir, f), 'utf8'));
    return { report: whole, pages: merged(whole).filter((p) => p.n === spec.page) };
  }
  // build_pages: the pages drawn so far, while the rest wait on their specs and words (the weight checkpoint draws page 3)
  return { report: spec, pages: merged(spec).filter((P) => !spec.build_pages || spec.build_pages.includes(P.n)) };
}

export async function render(spec) {
  const { report, pages } = order(spec);
  STANDS.length = 0;
  const html = [], all = [];
  for (const P of pages) {
    const ctx = { faults: [], report };
    html.push({ n: P.n, P, html: await page(P.n, P, ctx), faults: ctx.faults });
    all.push(...ctx.faults);
  }
  const total = report.pages.length;
  return {
    id: spec.id, type, css: css(), html: html.map((x) => x.html).join(''), pages: html, total, faults: all, stands: [...new Set(STANDS)],
    words_records: Object.keys(words_all()).length && !process.env.OA_REPORT_WORDS ? [{ generator: GEN24, id: 'A44' }] : [],
    words_from: Object.keys(words_all()).length && !STANDS.length && !process.env.OA_REPORT_WORDS ? GEN24 : 'stand-ins (⟦key⟧) or a test script until the chapter 24 generator prints A44',
    switch_words: 'Show the page grid',
    plate: { head: spec.plate_head, line: spec.plate_line },
  };
}

// ------------------------------------------------------------------------------------------------- the reader
// The reader's markup, every word the editor's (READER): the heading and the line above it; the view of page frames (each a
// C4 picture, data-oa-page and its name); the controls row (Previous page, Next page, the status line, the Page size group)
// and the reason line; the words disclosure, one block a page; under 48em the line that opens the page's proof at true size
// (Rule 18.14's file type and size). The script turns pages; with scripts off every page shows in order (AL15a-7's print).
const fill = (t, o) => String(t).replace(/\{(\w+)\}/g, (m, k) => (o[k] != null ? o[k] : m));
function reader_html(spec, pages, total) {
  const R = words_all().reader || {};
  const w = (k) => (R[k] != null ? R[k] : `⟦A44.reader.${k}⟧`);
  const id = `oa-rr-${spec.id.toLowerCase()}`;
  const arrow = (flip) => `<svg class="oa-reader-icon" viewBox="0 0 24 24" width="24" height="24" aria-hidden="true" focusable="false" data-icon="U-arrow" data-icon-family="utility"><path${flip ? ' transform="matrix(-1 0 0 1 24 0)"' : ''} d="M5 12 L19 12 M12 5 L19 12 L12 19"/></svg>`;
  const check = '<svg class="oa-reader-check" viewBox="0 0 24 24" width="24" height="24" aria-hidden="true" focusable="false" data-icon="U-selected-check" data-icon-family="utility"><path d="M4 12.5 L9 17.5 L20 6.5"/></svg>';
  const first = pages[0];
  const kb = (b) => `${Math.round(b / 1024).toLocaleString('en-US')} KB`;
  const attrs = { 'status-one': w('status_one'), 'status-two': w('status_spread'), 'full-one': w('full_one'), 'full-two': w('full_spread'), 'words-one': w('words_one'), 'words-two': w('words_spread'), first: w('first_reason'), last: w('last_reason'), total };
  return `<div class="oa-reader oa-reader--report" data-oa-reader-spreads ${Object.entries(attrs).map(([k, v]) => `data-oa-${k}="${esc(v)}"`).join(' ')}>`
    + `<h3 class="oa-reader-h">${tx(w('heading'))}</h3><p class="oa-reader-above">${tx(w('above'))}</p>`
    + `<div class="oa-reader-view" data-oa-size="fit" aria-describedby="${id}-hint"><div class="oa-reader-sheet">`
    + pages.map((pg, i) => `<div class="oa-reader-page oa-reader-page--${pg.tone}" data-oa-page="${pg.n}" data-oa-title="${esc(pg.name)}">${pg.frame}</div>`).join('')
    + `</div></div><p class="oa-reader-hint" id="${id}-hint" hidden>${tx(w('scroll_hint'))}</p>`
    + `<div class="oa-reader-controls"><div class="oa-reader-turn" role="group" aria-label="${esc(w('group'))}">`
    + `<button type="button" class="oa-reader-prev" aria-disabled="true" aria-describedby="${id}-why">${arrow(true)}<span>${tx(w('previous'))}</span></button>`
    + `<button type="button" class="oa-reader-next"><span>${tx(w('next'))}</span>${arrow(false)}</button></div>`
    + `<p class="oa-reader-status" role="status">${tx(fill(w('status_one'), { n: first.n, N: total, name: first.name }))}</p>`
    + `<fieldset class="oa-reader-size"><legend class="oa-reader-legend">${tx(w('size_legend'))}</legend><div class="oa-reader-size-row">`
    + `<label class="oa-reader-size-item"><input class="oa-reader-size-input" type="radio" name="${id}-size" value="fit" checked><span class="oa-reader-size-face">${check}<span>${tx(w('size_fit'))}</span></span></label>`
    + `<label class="oa-reader-size-item"><input class="oa-reader-size-input" type="radio" name="${id}-size" value="full"><span class="oa-reader-size-face">${check}<span>${tx(w('size_full'))}</span></span></label>`
    + `</div></fieldset></div><p class="oa-reader-why" id="${id}-why">${tx(w('first_reason'))}</p>`
    + `<details class="oa-reader-words-box"><summary class="oa-reader-words-sum">${tx(fill(w('words_one'), { n: first.n }))}</summary>`
    + pages.map((pg, i) => `<div class="oa-reader-words" data-oa-page="${pg.n}">${pg.words}</div>`).join('') + `</details>`
    + `<div class="oa-reader-trues">` + pages.map((pg, i) => `<p class="oa-reader-true" data-oa-page="${pg.n}"><a href="exports/${esc(pg.png)}">${tx(fill(w('true_size'), { n: pg.n }))}</a> ${tx(fill(w('file'), { type: 'PNG', size: kb(pg.bytes) }))}</p>`).join('') + `</div>`
    + `</div>`;
}

// ------------------------------------------------------------------------------------------------- build
// What a page tells the checks, in the page: each block's first baseline measured against the one it was placed on; every
// word's text, boxes, size (an SVG word at its drawn size) and inks; every mark's box; the reds
function page_facts() {
  const root = document.querySelector('.oa-app-art');
  const page = root.querySelector('.rp');
  const o = page.getBoundingClientRect();
  const out = { baselines: [], words: [], marks: [], reds: [] };
  page.querySelectorAll('[data-bl]').forEach((el) => {
    const pr = document.createElement('span');
    pr.style.cssText = 'display:inline-block;width:0;height:0;vertical-align:baseline';
    const first = el.querySelector('.rp-evchip, .rp-folio, .rp-pub') || el;
    first.insertBefore(pr, first.firstChild);
    const y = (pr.getBoundingClientRect().top - o.top) * 0.75;
    pr.remove();
    out.baselines.push({ want: +el.getAttribute('data-bl'), got: Math.round(y * 1000) / 1000, text: el.textContent.trim().slice(0, 40) });
  });
  const bg = (el) => { for (let e = el; e; e = e.parentElement) { const c = getComputedStyle(e).backgroundColor; if (c && c !== 'rgba(0, 0, 0, 0)' && c !== 'transparent') return c; } return 'rgb(255, 255, 255)'; };
  const w = document.createTreeWalker(page, NodeFilter.SHOW_TEXT);
  for (let n = w.nextNode(); n; n = w.nextNode()) {
    const t = n.textContent.replace(/\s+/g, ' ').trim();
    if (!t) continue;
    const el = n.parentElement;
    if (el.closest('title, desc, defs, style, script')) continue;
    const cs = getComputedStyle(el);
    if (cs.visibility === 'hidden' || cs.display === 'none') continue;
    const r = document.createRange(); r.selectNodeContents(n);
    const rects = [...r.getClientRects()].filter((x) => x.width > 0.5 && x.height > 0.5).map((x) => [x.left - o.left, x.top - o.top, x.width, x.height]);
    if (!rects.length) continue;
    const svg = el.closest('svg');
    let size = parseFloat(cs.fontSize);
    if (svg && svg.viewBox && svg.viewBox.baseVal && svg.viewBox.baseVal.width) size *= svg.getBoundingClientRect().width / svg.viewBox.baseVal.width;
    out.words.push({ text: t, size: Math.round(size * 100) / 100, weight: cs.fontWeight, color: svg ? cs.fill : cs.color, bg: bg(el), svg: !!svg, cls: String(el.getAttribute('class') || ''), rects });
  }
  page.querySelectorAll('svg').forEach((s) => {
    if (s.closest('defs, symbol') || s.parentElement.closest('svg')) return;
    const b = s.getBoundingClientRect();
    if (b.width < 1 || b.height < 1) return;
    out.marks.push({ cls: String(s.getAttribute('class') || ''), red: s.getAttribute('data-red'), rect: [b.left - o.left, b.top - o.top, b.width, b.height] });
  });
  page.querySelectorAll('[data-red]').forEach((e) => { out.reds.push(e.getAttribute('data-red')); });
  out.anchors = {};
  page.querySelectorAll('[data-anchor]').forEach((el) => {
    const pr = document.createElement('span');
    pr.style.cssText = 'display:inline-block;width:0;height:0;vertical-align:baseline';
    el.insertBefore(pr, el.firstChild);
    out.anchors[el.getAttribute('data-anchor')] = Math.round((pr.getBoundingClientRect().top - o.top) * 0.75 * 1000) / 1000;
    pr.remove();
  });
  // each block's lines, for the craft checks: a line's text and its width, read character by character
  out.blocks = [...page.querySelectorAll('.rp-t')].map((el) => {
    const lines = [];
    const tw = document.createTreeWalker(el, NodeFilter.SHOW_TEXT);
    let cur = null;
    for (let n = tw.nextNode(); n; n = tw.nextNode()) {
      if (n.parentElement.closest('.rp-chip')) continue;
      for (let i = 0; i < n.length; i++) {
        const r = document.createRange(); r.setStart(n, i); r.setEnd(n, i + 1);
        const b = r.getClientRects()[0];
        if (!b) continue;
        const top = Math.round(b.top);
        if (!cur || Math.abs(cur.top - top) > 2) { cur = { top, text: '', left: b.left, right: b.right }; lines.push(cur); }
        cur.text += n.data[i]; cur.right = Math.max(cur.right, b.right);
      }
    }
    return { k: el.getAttribute('data-k'), cls: el.className, size: getComputedStyle(el).fontSize, w: el.getBoundingClientRect().width, lines: lines.map((l) => ({ text: l.text, w: Math.round((l.right - l.left) * 100) / 100 })) };
  });
  return out;
}

// AL15a-1: a page's words as live text in reading order, for the reader's words block: headings one level under the
// reader's own heading (base), the label read right after its item (AL15a-11), the table as a table, a chart by its alt,
// the rail's entries as asides; the running foot and folio, and every drawing's inner words, stay out
function words_block(base) {
  const page = document.querySelector('.oa-app-art .rp');
  const esc = (t) => t.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;');
  const text = (el) => {
    const c = el.cloneNode(true);
    c.querySelectorAll('.rp-chip').forEach((ch) => { const s = document.createElement('span'); s.className = 'oa-reader-label'; s.textContent = ch.textContent.trim(); ch.replaceWith(' ', s); });
    c.querySelectorAll('br').forEach((b) => b.replaceWith(' '));
    return c.innerHTML.replace(/­|&shy;/g, '').replace(/<(?!\/?span\b)[^>]+>/g, '').replace(/\s+/g, ' ').replace(/&nbsp;/g, ' ').trim();
  };
  const out = [];
  const els = [...page.querySelectorAll('.rp-t, .rp-ev, .rp-tbl, .rp-chart, .rp-ph, .rp-chartstand')];
  for (const el of els) {
    if (el.closest('[data-artifact], [aria-hidden="true"]') || el.parentElement.closest('.rp-tbl, .rp-ph, .rp-ev')) continue;
    if (el.classList.contains('rp-chartchip') && !el.textContent.trim()) continue;
    const tag = el.tagName;
    if (el.classList.contains('rp-tbl')) {
      const t = el.cloneNode(true);
      t.removeAttribute('style'); t.removeAttribute('class'); t.removeAttribute('data-part');
      t.querySelectorAll('*').forEach((x) => { x.removeAttribute('style'); x.removeAttribute('data-bl'); x.removeAttribute('class'); });
      out.push(t.outerHTML);
    } else if (el.classList.contains('rp-ev')) {
      const chip_ = el.querySelector('.rp-evchip'), grade = el.querySelector('.rp-evgrade'), lab = el.querySelector('.rp-chip');
      out.push(`<p><span class="oa-reader-label">${esc(chip_ ? chip_.textContent.trim() : '')}</span>${grade ? ' ' + esc(grade.textContent.trim()) : ''}${lab ? ` <span class="oa-reader-label">${esc(lab.textContent.trim())}</span>` : ''}</p>`);
    } else if (el.classList.contains('rp-chart')) {
      const svg = el.querySelector('svg[role="img"]');
      if (svg) out.push(`<p>${esc(svg.getAttribute('aria-label') || '')}</p>`);
    } else if (el.classList.contains('rp-ph')) {
      out.push(`<p>${[...el.querySelectorAll('p')].map((q) => esc(q.textContent.trim())).join(' ')}</p>`);
    } else if (tag === 'H1' || tag === 'H2') out.push(`<h${base}>${text(el)}</h${base}>`);
    else if (tag === 'H3') out.push(`<h${base + 1}>${text(el)}</h${base + 1}>`);
    else if (el.classList.contains('rp-railhead')) out.push(`<aside class="oa-reader-aside"><p><b>${text(el)}</b>`);
    else if (el.classList.contains('rp-railtext')) out.push(` ${text(el)}</p></aside>`);
    else out.push(`<p>${text(el)}</p>`);
  }
  return out.join('').replace(/<p><\/p>/g, '');
}

// DD15a-1.7 (chat 15): the line check, on each block's rendered lines. Running text (body, intro, a caption six columns or
// wider) passes the rag test (every line but the last fills 60 percent of the measure or more) and the widow test (the last
// line holds two words and 12 characters); no block hyphenates two lines in a row, or more than once; a heading, label,
// figure or source line never hyphenates
const running = (b) => /\brp-(body|intro)\b/.test(b.cls) || (/\brp-caption\b/.test(b.cls) && !/rp-figcap|rp-source/.test(b.cls) && b.w >= SPAN(6) * PX - 1);
const clean = (t) => t.replace(/\s+$/, '');
function rag_fails(b) { return running(b) && b.lines.length > 1 && b.lines.slice(0, -1).some((l) => l.w < 0.6 * b.w); }
function craft(blocks) {
  const out = [];
  for (const b of blocks) {
    const L = b.lines;
    const hy = L.map((l) => /\u00ad$/.test(clean(l.text)));
    const head = `"${clean(L[0] ? L[0].text : '').slice(0, 28)}…"`;
    if (hy.some(Boolean) && !/\brp-(body|intro|caption)\b/.test(b.cls)) out.push(`${head} hyphenates in a heading, label, figure or source line`);
    if (hy.filter(Boolean).length > 1) out.push(`${head} hyphenates ${hy.filter(Boolean).length} lines; the build places one soft hyphen at most`);
    hy.forEach((h, i) => { if (h && hy[i + 1]) out.push(`${head} hyphenates two lines in a row`); });
    if (!running(b) || L.length < 2) continue;
    const last = clean(L[L.length - 1].text).trim();
    if (last.split(/\s+/).length < 2 || last.length < 12) out.push(`${head} ends on a widow, "${last}" (two words and 12 characters)`);
    L.slice(0, -1).forEach((l, i) => { if (l.w < 0.6 * b.w) out.push(`${head} line ${i + 1} fills ${Math.round(100 * l.w / b.w)} percent of its measure (the rag test: 60 or more)`); });
  }
  return out;
}

function export_html({ title, fonts, tokens, kit_css, body_css, body, page_css = '' }) {
  return `<!doctype html>
<html lang="en-US" data-oa-theme="light">
<head>
<meta charset="utf-8">
<title>${esc(title)}</title>
<style>${fonts}</style>
<style>${tokens}</style>
<style>${kit_css || ''}</style>
<style>html,body{margin:0;padding:0}body{background:var(--oa-color-surface-newsprint)}${page_css}
${body_css}</style>
</head>
<body>${body}</body>
</html>
`;
}

export async function build({ r, spec, o, browser, dir, facts, manifest, stem, fonts, tokens }) {
  const faults = [];   // each page's own, from its last setting
  if (r.stands.length) console.log(`  ${spec.id}: ${r.stands.length} word(s) stand in as keys until the generator prints them: ${r.stands.slice(0, 6).join(', ')}${r.stands.length > 6 ? ', …' : ''}`);
  const kit_css = KIT_CSS.css || '';
  const views = [], frames = [], symbols = {};
  facts.views = [];
  facts.stands = r.stands;
  const exporting = o.export && !spec.of;
  const name_of = (n) => ((PG(n) || {}).name || `Page ${n}`);
  const strict = spec.craft !== 'warn';
  const reader_pages = [];
  for (const pg0 of r.pages) {
    const n = pg0.n, key = `p${String(n).padStart(2, '0')}`;
    const pf = path.join(dir, `page-${key}.html`);
    // DD15a-1.7 (chat 15): the page is set, its lines read, and set again with what they showed (a part's line count moves
    // what follows it; a narrow block that fails the rag test may take a listed soft hyphen), until a pass changes nothing
    let ctx = { faults: [], lines: {}, hyph: new Set(), anchors: {}, pass: 1, report: r.report }, pg = pg0, p = null, f = null, pfaults = pg0.faults || [];
    for (let pass = 1; pass <= 4; pass++) {
      if (pass > 1) { ctx.faults = []; pg = { ...pg0, html: await page(n, pg0.P, ctx) }; pfaults = ctx.faults; }
      fs.writeFileSync(pf, export_html({ title: `${spec.id} ${key}`, fonts, tokens, kit_css: KIT_CSS.css || kit_css, body_css: r.css, page_css: `.oa-app-art{position:relative;overflow:hidden;width:${W_PX}px;height:${H_PX}px}`, body: `<div class="oa-app-art">${pg.html}</div>` }));
      if (p) await p.close();
      p = await browser.newPage({ viewport: { width: W_PX, height: H_PX }, deviceScaleFactor: 2 });
      await p.goto('file://' + pf, { waitUntil: 'load' });
      await p.evaluate(() => document.fonts.ready);
      f = await p.evaluate(page_facts);
      const lines = {}, hyph = new Set(ctx.hyph);
      for (const b of f.blocks) if (b.k) {
        lines[b.k] = b.lines.length;
        const chars = b.w * 0.75 / (0.516 * (parseFloat(b.size) * 0.75));
        if (chars < 40 && rag_fails(b) && Object.keys(words_all().hyphenation || {}).length) hyph.add(b.k);
      }
      const same = JSON.stringify(lines) === JSON.stringify(ctx.lines) && hyph.size === ctx.hyph.size && JSON.stringify(f.anchors) === JSON.stringify(ctx.anchors || {});
      ctx = { ...ctx, lines, hyph, anchors: f.anchors, pass: pass + 1 };
      if (same) break;
    }
    faults.push(...pfaults);
    r.pages[r.pages.indexOf(pg0)] = pg;
    const vf = [];
    for (const b of f.baselines) if (Math.abs(b.got - b.want) > 0.1) vf.push(`a block's first baseline sits at ${b.got} pt, not ${b.want} ("${b.text}")`);
    // DD15a-1.1: every word inside the live line (36 pt in from the trim), every mark inside the safe line (18 pt)
    const live = [36 * PX, 36 * PX, W_PX - 72 * PX, H_PX - 72 * PX];
    const inside = (q, b) => q[0] >= b[0] - 0.75 && q[1] >= b[1] - 0.75 && q[0] + q[2] <= b[0] + b[2] + 0.75 && q[1] + q[3] <= b[1] + b[3] + 0.75;
    const inkish = (x, q) => { const e = 0.24 * x.size; return [q[0], q[1] + e, q[2], Math.max(0, q[3] - 2 * e)]; };
    const out_w = f.words.filter((x) => !x.rects.every((q) => inside(inkish(x, q), live))).map((x) => x.text.slice(0, 30));
    if (out_w.length) vf.push(`words outside the live line: ${out_w.slice(0, 3).join(' | ')}`);
    // Rule 06.2: no word under 10 pt (13.33 px)
    const small = f.words.filter((x) => x.size + 0.02 < 10 * PX).map((x) => `${x.text.slice(0, 20)} ${r3(x.size * 0.75)} pt`);
    if (small.length) vf.push(`words under 10 pt: ${small.slice(0, 3).join(' | ')}`);
    const working = f.reds.filter((x) => x === 'working').length;
    if (working > 1) vf.push(`${working} working reds on one page`);
    const cr = craft(f.blocks);
    const words_html = await p.evaluate(words_block, 4);
    pg.words = words_html;
    const png = stem(`${spec.export_name}-Page-${String(n).padStart(2, '0')}-Proof-1632x2112`) + '.png';
    const dest = exporting ? path.join(o.exports, png) : path.join(dir, png);
    await p.screenshot({ path: dest, clip: { x: 0, y: 0, width: W_PX, height: H_PX } });
    await p.close();
    // Rule 05.1 on the page as one view: the Newsprint, Charcoal, Prussian and red shares, measured on the proof's pixels
    const sh = spawnSync('python3', ['-I', '-c', `import sys, json; sys.path.insert(0, ${JSON.stringify(path.join(ROOT, 'work/build/app-kit/tools'))}); import numpy as np; from PIL import Image; import export_checks as E
px = np.asarray(Image.open(sys.argv[1]).convert('RGB')).astype(int)
print(json.dumps({'newsprint': round(E.share(px, E.NEWSPRINT) * 100, 1), 'charcoal': round(E.share(px, E.CHARCOAL) * 100, 1), 'prussian': round(E.share(px, E.hexrgb('prussian')) * 100, 1), 'red': round(E.share(px, E.RED, tol=24) * 100, 2)}))`, dest], { encoding: 'utf8' });
    let shares = null;
    try { shares = JSON.parse(sh.stdout); } catch (e) { shares = { error: (sh.stderr || '').slice(0, 200) }; }
    const light = !/rp-dark/.test(pg.html.slice(0, 200));
    if (light && shares.newsprint != null && (shares.newsprint < 60 || shares.newsprint > 85)) cr.push(`Newsprint covers ${shares.newsprint} percent of the page, outside Rule 05.1's 60 to 85 for a light view`);
    if (shares.red != null && shares.red > 5) vf.push(`red covers ${shares.red} percent of the page, over Rule 05.1's 5`);
    if (strict) vf.push(...cr);
    faults.push(...vf.map((x) => `page ${n}: ${x}`));
    if (exporting) manifest.files.push({ file: png, spec: spec.id, platform: null, format: 'png', theme: 'light', size: '1,632 by 2,112 px', expect: { width: 1632, height: 2112 }, note: `proof of page ${n} at 96 ppi, drawn at 2x, the trim without its bleed` });
    const X2 = (q) => q.map((v) => +(v * 2).toFixed(2));
    facts.views.push({ key, png: exporting ? png : null, w: W_PX * 2, h: H_PX * 2, page: n, live: X2(live), floor_px: +(10 * PX * 2).toFixed(2),
      words: f.words.map((x) => ({ ...x, size: +(x.size * 2).toFixed(2), rects: x.rects.map(X2) })), marks: f.marks.map((m) => ({ ...m, rect: X2(m.rect) })), reds: f.reds,
      baselines: f.baselines, craft: cr, faults: vf, shares });
    const alt = (PG(n) || {}).alt || `⟦A44.${n}.alt⟧`;
    const sym = symbolize(pg.html);
    Object.assign(symbols, sym.symbols);
    const fr = frame({ w: W_PX, h: H_PX, html: sym.html, alt, layers: [], page: { id: spec.id, key, type } });
    views.push({ key, w: W_PX, h: H_PX, theme: 'light', alt, html: fr });
    reader_pages.push({ n, name: name_of(n), tone: /rp-prussian/.test(pg.html.slice(0, 200)) ? 'prussian' : /rp-dark/.test(pg.html.slice(0, 200)) ? 'charcoal' : 'newsprint', frame: fr, words: pg.words || '', png, bytes: fs.existsSync(dest) ? fs.statSync(dest).size : 0 });
    frames.push(fr);
    console.log(`  ${spec.id} ${key} (${name_of(n)}): ${f.baselines.length} blocks on their baselines${vf.length ? '' : ', all within 0.1 pt'}; ${f.words.length} word runs; frame ${fr.length.toLocaleString('en-US')} bytes; Newsprint ${shares.newsprint}, Charcoal ${shares.charcoal}, red ${shares.red}; ${vf.length} fault(s); craft ${cr.length ? cr.length + ' note(s): ' + cr[0] : 'clean'}`);
  }
  // ---- the reading PDF (AL15a-8, R15-C4): the pages in order at trim, tagged by Chromium from the pages' own markup, then
  // Engineer P's last step (tools/pdf_tags.py --write: the title shown, XMP, the PDF/UA marker, artifacts) and veraPDF
  if (exporting) {
    const title = rw('series.pdf_title');
    const own = [...new Set(r.pages.flatMap((pg) => [...pg.html.matchAll(/class="rp-t rp-label[^"]*"[^>]*>([^<]+)</g)].map((m) => m[1])))].filter((x) => !/⟦/.test(x));
    const rf = path.join(dir, 'reading.html');
    const pfonts = print_font_css();
    fs.writeFileSync(rf, export_html({ title, fonts: pfonts, tokens, kit_css: KIT_CSS.css || kit_css, body_css: r.css,
      page_css: `@page{size:8.5in 11in;margin:0}.rp{box-shadow:none !important;break-after:page;overflow:hidden}.rp:last-child{break-after:auto}`,
      body: `<main>${r.pages.map((pg) => pg.html).join('\n')}</main>` }));
    const file = stem(`${spec.export_name}-Reading-Letter`) + '.pdf';
    const dest = path.join(o.exports, file);
    const p = await browser.newPage({ viewport: { width: W_PX, height: H_PX } });
    await p.goto('file://' + rf, { waitUntil: 'load' });
    await p.evaluate(() => document.fonts.ready);
    await p.pdf({ path: dest, width: '8.5in', height: '11in', printBackground: true, tagged: true, outline: true, preferCSSPageSize: true, margin: { top: 0, right: 0, bottom: 0, left: 0 } });
    await p.close();
    const tr = spawnSync('python3', ['-I', path.join(ROOT, 'work/build/app-kit/tools/pdf_tags.py'), dest, title, String(W_PX), String(H_PX), '--write', ...(own.length ? ['--actual', JSON.stringify(own)] : [])], { encoding: 'utf8' });
    if (tr.status !== 0) faults.push('reading PDF, pdf_tags.py: ' + (tr.stderr || tr.stdout).trim().slice(0, 300));
    let tags = null;
    try { tags = JSON.parse(tr.stdout); } catch (e) { faults.push('reading PDF: pdf_tags.py printed no report'); }
    // veraPDF's PDF/UA-1 machine checks, reported; each rule that fails is listed in the facts and in the notes
    const vp = spawnSync('/opt/verapdf/verapdf', ['--flavour', 'ua1', '--format', 'json', dest], { encoding: 'utf8', maxBuffer: 64 * 1024 * 1024 });
    let ua = null;
    try {
      const j = JSON.parse(vp.stdout);
      const job = j.report.jobs[0].validationResult[0] || j.report.jobs[0].validationResult;
      ua = { compliant: job.compliant, failed_rules: (job.details.ruleSummaries || []).map((x) => `${x.specification || ''} ${x.clause}-${x.testNumber}: ${x.description} (${x.failedChecks})`) };
    } catch (e) { ua = { error: (vp.stderr || vp.stdout || String(e)).slice(0, 300) }; }
    facts.reading_pdf = { file, bytes: fs.statSync(dest).size, tags, verapdf_ua1: ua };
    manifest.files.push({ file, spec: spec.id, platform: 'print.office_pdf', format: 'pdf', tagged: true, title, pages: r.pages.length, size: '612 by 792 pt a page, the trim',
      note: 'the reading file: single Letter pages at trim, tagged, aiming at PDF/UA-1 (AL15a-8); also the office file' });
    console.log(`  ${spec.id} reading PDF: ${file}, ${facts.reading_pdf.bytes.toLocaleString('en-US')} bytes, ${r.pages.length} page(s); veraPDF ua1: ${ua.compliant === true ? 'compliant' : ua.error ? 'not run: ' + ua.error : `${ua.failed_rules.length} rule(s) fail`}`);
    if (ua.failed_rules) ua.failed_rules.slice(0, 12).forEach((x) => console.log('    ' + x));
  }
  // ---- the press PDF (R15-C4; Engineer P's contract): each page drawn at the media size, 630 by 810 pt, its trim's corner at
  // (12, 12) px and its ground run to the page's edge, printed by Chromium with the print faces, then tools/press_pdf.py
  // (PDF/X-4, CMYK through the GRACoL 2013 uncoated profile, TrimBox and BleedBox, black-plate type overprinting)
  if (exporting) {
    const title = rw('series.pdf_title');
    const ground = (h) => (/rp-prussian/.test(h.slice(0, 200)) ? 'prussian' : /rp-dark/.test(h.slice(0, 200)) ? 'charcoal' : 'newsprint');
    const sheets = r.pages.map((pg) => `<div class="rp-sheet" style="background:var(--oa-color-surface-${ground(pg.html)})">${pg.html}</div>`).join('\n');
    const xf = path.join(dir, 'press.html');
    fs.writeFileSync(xf, export_html({ title, fonts: print_font_css(), tokens, kit_css: KIT_CSS.css || kit_css, body_css: r.css,
      page_css: `@page{size:8.75in 11.25in;margin:0}.rp-sheet{position:relative;width:840px;height:1080px;overflow:hidden;break-after:page}.rp-sheet:last-child{break-after:auto}.rp-sheet>.rp{position:absolute;left:12px;top:12px}`,
      body: sheets }));
    const src = path.join(dir, 'press-src.pdf');
    const p = await browser.newPage({ viewport: { width: 840, height: 1080 } });
    await p.goto('file://' + xf, { waitUntil: 'load' });
    await p.evaluate(() => document.fonts.ready);
    await p.pdf({ path: src, width: '8.75in', height: '11.25in', printBackground: true, preferCSSPageSize: true, margin: { top: 0, right: 0, bottom: 0, left: 0 } });
    await p.close();
    const file = stem(`${spec.export_name}-Press-PDFX4`) + '.pdf';
    const dest = path.join(o.exports, file);
    const pr = press_pdf(src, dest, { title, date: spec.export_date, bleed: SYS.bleed, work: path.join(dir, 'press-work') });
    // "press": "warn" in the content file reports the preflight's faults without stopping the build, while Engineer P's tool
    // and the pages settle; the final build runs without it
    if (!pr.ok && spec.press !== 'warn') faults.push(...pr.faults.map((x) => 'press PDF: ' + x));
    facts.press_pdf = { file, report: pr.report };
    if (fs.existsSync(dest)) manifest.files.push({ file, spec: spec.id, platform: 'print.pdf_x4', format: 'pdf', pages: r.pages.length, size: '630 by 810 pt a page, TrimBox 9 9 621 801, BleedBox the page',
      note: 'the press file: PDF/X-4, CMYK through GRACoL2013UNC_CRPC3.icc, black-plate type overprinting (Engineer P\'s tools/press_pdf.py)' });
    const rep = pr.report || {};
    console.log(`  ${spec.id} press PDF: ${file}, ${fs.existsSync(dest) ? fs.statSync(dest).size.toLocaleString('en-US') + ' bytes' : 'not written'}; ${pr.faults.length} preflight fault(s)${pr.faults.length ? ': ' + pr.faults.slice(0, 3).join(' | ') : ''}${rep.vector_tac_max != null ? `; largest total ink ${rep.vector_tac_max}` : ''}`);
  }
  // ---- the reader (DD15a-3, AL15a-1 to AL15a-7): every page's frame once, its words beside it, the controls; a plate view
  // the guide's hook places whole (data-oa-app-mode="reader"), whose script is the report reader's opt-in branch
  if (spec.guide && !spec.of && reader_pages.length) {
    const rh = reader_html(spec, reader_pages, r.total);
    views.push({ key: 'reader', w: 2 * W_PX, h: H_PX, theme: 'light', alt: rw('reader.heading'), html: rh });
    console.log(`  ${spec.id} reader: ${reader_pages.length} page(s), ${Buffer.byteLength(rh).toLocaleString('en-US')} bytes with every frame and words block; controls and words ${(Buffer.byteLength(rh) - reader_pages.reduce((a, x) => a + Buffer.byteLength(x.frame), 0)).toLocaleString('en-US')} bytes`);
  }
  facts.faults = faults;
  return {
    faults, kit_css, sprite: identity_sprite(symbols),
    plates: [{ id: spec.id, html: plate({ id: spec.id.toLowerCase(), head: r.plate.head || spec.id, line: r.plate.line, css: r.css, frames }) }],
    guide: spec.guide ? { type, css: r.css, views, words_from: r.words_from, symbols, switch_words: r.switch_words, ...(r.words_records.length ? { words_records: r.words_records } : {}) } : null,
  };
}
