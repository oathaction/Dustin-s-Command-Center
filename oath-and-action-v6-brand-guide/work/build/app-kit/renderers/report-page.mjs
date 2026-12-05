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

export const type = 'report-page';
export const GEN24 = 'work/build/scripts/phase-4/phase4_ch24_build.py';
const LOCK24 = 'work/build/assets/identity/lockmark/20261109_Lockmark-24px-Master-Outline.svg';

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
  if (Array.isArray(ps)) return ps.find((p) => +p.number === +n) || null;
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
  const folio = `<span class="rp-folio">${tx(wd(n, 'foot.folio'))}</span>`, pub = `<span class="rp-pub">${line}</span>`;
  return RULE(x, U(44), LIVE_W, 0.75, '--oa-color-border-hairline-on-newsprint', 'rp-foot-rule')
    + T('foot', x, U(45), LIVE_W, verso(n) ? folio + pub : pub + folio, { tag: 'div', cls: `rp-foot ${verso(n) ? 'rp-foot-v' : 'rp-foot-r'}`, attrs: 'data-part="foot" data-artifact="pagination"' });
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
  else h += figure_row(n, wd(n, 'figures', 'list'), last + U(5), last + U(8), last + U(9));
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
.rp{position:relative;box-sizing:border-box;width:${W_PX}px;height:${H_PX}px;background:var(--oa-color-surface-newsprint);color:var(--oa-color-text-primary-on-newsprint);box-shadow:0 0 0 ${SYS.bleed}pt var(--oa-color-surface-newsprint);font-kerning:normal;font-variant-ligatures:common-ligatures;font-feature-settings:"kern" 1,"liga" 1,"calt" 1;font-synthesis:none;-webkit-font-smoothing:antialiased}
.rp.rp-dark{background:var(--oa-color-surface-charcoal);color:var(--oa-color-text-primary-on-charcoal);box-shadow:0 0 0 ${SYS.bleed}pt var(--oa-color-surface-charcoal)}
.rp.rp-prussian{background:var(--oa-color-surface-prussian);color:var(--oa-color-palette-white);box-shadow:0 0 0 ${SYS.bleed}pt var(--oa-color-surface-prussian)}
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
.rp-dark .rp-chip{border-color:var(--oa-color-text-primary-on-charcoal);color:var(--oa-color-text-primary-on-charcoal)}
.rp-ev{display:block;white-space:nowrap}
.rp-ev .rp-evchip{display:inline-block;padding:2pt 4.5pt 1pt;line-height:7.25pt;background:var(--oa-chart-color-chip-fill-on-newsprint);color:var(--oa-chart-color-chip-label-on-newsprint);vertical-align:baseline}
.rp-ev .rp-evgrade{margin-left:6pt;line-height:13.75pt;white-space:normal}
.rp-foot{display:flex;align-items:baseline;gap:12pt;white-space:nowrap}
.rp-foot-r{justify-content:flex-end}
.rp-folio{font-weight:600;font-variant-numeric:tabular-nums}
.rp-dark .rp-foot{color:var(--oa-color-text-primary-on-charcoal)}
.rp-chart{display:block}
.rp-chart .oac-svg{display:block;max-width:none}
.rp-chartstand{box-sizing:border-box;border:0.75pt dashed var(--oa-color-border-strong-on-newsprint);display:flex;align-items:center;justify-content:center}
`;
}

// ------------------------------------------------------------------------------------------------- render
// The running order: the content file's own list, or, for a content file that draws one page of another ("of"), that
// file's entry for its page
function order(spec) {
  if (spec.of) {
    const dir = spec.__dir || path.join(ROOT, 'work/build/app-kit/specs');
    const f = fs.readdirSync(dir).find((x) => x.toLowerCase().startsWith(String(spec.of).toLowerCase() + '-'));
    const whole = JSON.parse(fs.readFileSync(path.join(dir, f), 'utf8'));
    return { report: whole, pages: whole.pages.filter((p) => p.n === spec.page) };
  }
  // build_pages: the pages drawn so far, while the rest wait on their specs and words (the weight checkpoint draws page 3)
  return { report: spec, pages: spec.pages.filter((P) => !spec.build_pages || spec.build_pages.includes(P.n)) };
}

export async function render(spec) {
  const { report, pages } = order(spec);
  const ctx = { faults: [], report };
  STANDS.length = 0;
  const html = [];
  for (const P of pages) html.push({ n: P.n, P, html: await page(P.n, P, ctx) });
  const total = report.pages.length;
  return {
    id: spec.id, type, css: css(), html: html.map((x) => x.html).join(''), pages: html, total, faults: ctx.faults, stands: [...new Set(STANDS)],
    words_records: Object.keys(words_all()).length && !process.env.OA_REPORT_WORDS ? [{ generator: GEN24, id: 'A44' }] : [],
    words_from: Object.keys(words_all()).length && !STANDS.length && !process.env.OA_REPORT_WORDS ? GEN24 : 'stand-ins (⟦key⟧) or a test script until the chapter 24 generator prints A44',
    switch_words: 'Show the page grid',
    plate: { head: spec.plate_head, line: spec.plate_line },
  };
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
  const faults = [...r.faults];
  if (r.stands.length) console.log(`  ${spec.id}: ${r.stands.length} word(s) stand in as keys until the generator prints them: ${r.stands.slice(0, 6).join(', ')}${r.stands.length > 6 ? ', …' : ''}`);
  const kit_css = KIT_CSS.css || '';
  const views = [], frames = [], symbols = {};
  facts.views = [];
  facts.stands = r.stands;
  const exporting = o.export && !spec.of;
  const name_of = (n) => ((PG(n) || {}).name || `Page ${n}`);
  const strict = spec.craft !== 'warn';
  for (const pg0 of r.pages) {
    const n = pg0.n, key = `p${String(n).padStart(2, '0')}`;
    const pf = path.join(dir, `page-${key}.html`);
    // DD15a-1.7 (chat 15): the page is set, its lines read, and set again with what they showed (a part's line count moves
    // what follows it; a narrow block that fails the rag test may take a listed soft hyphen), until a pass changes nothing
    let ctx = { faults: [], lines: {}, hyph: new Set(), report: r.report }, pg = pg0, p = null, f = null;
    for (let pass = 1; pass <= 4; pass++) {
      if (pass > 1) pg = { ...pg0, html: await page(n, pg0.P, ctx) };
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
      const same = JSON.stringify(lines) === JSON.stringify(ctx.lines) && hyph.size === ctx.hyph.size;
      ctx = { ...ctx, faults: [], lines, hyph };
      if (same) break;
    }
    pg.html = pg.html;
    r.pages[r.pages.indexOf(pg0)] = pg;
    const vf = [];
    for (const b of f.baselines) if (Math.abs(b.got - b.want) > 0.1) vf.push(`a block's first baseline sits at ${b.got} pt, not ${b.want} ("${b.text}")`);
    // DD15a-1.1: every word inside the live line (36 pt in from the trim), every mark inside the safe line (18 pt)
    const live = [36 * PX, 36 * PX, W_PX - 72 * PX, H_PX - 72 * PX];
    const inside = (q, b) => q[0] >= b[0] - 0.75 && q[1] >= b[1] - 0.75 && q[0] + q[2] <= b[0] + b[2] + 0.75 && q[1] + q[3] <= b[1] + b[3] + 0.75;
    const out_w = f.words.filter((x) => !x.rects.every((q) => inside(q, live))).map((x) => x.text.slice(0, 30));
    if (out_w.length) vf.push(`words outside the live line: ${out_w.slice(0, 3).join(' | ')}`);
    // Rule 06.2: no word under 10 pt (13.33 px)
    const small = f.words.filter((x) => x.size + 0.02 < 10 * PX).map((x) => `${x.text.slice(0, 20)} ${r3(x.size * 0.75)} pt`);
    if (small.length) vf.push(`words under 10 pt: ${small.slice(0, 3).join(' | ')}`);
    const working = f.reds.filter((x) => x === 'working').length;
    if (working > 1) vf.push(`${working} working reds on one page`);
    const cr = craft(f.blocks);
    if (strict) vf.push(...cr);
    faults.push(...vf.map((x) => `page ${n}: ${x}`));
    const png = stem(`${spec.export_name}-Page-${String(n).padStart(2, '0')}-Proof-1632x2112`) + '.png';
    const dest = exporting ? path.join(o.exports, png) : path.join(dir, png);
    await p.screenshot({ path: dest, clip: { x: 0, y: 0, width: W_PX, height: H_PX } });
    await p.close();
    if (exporting) manifest.files.push({ file: png, spec: spec.id, platform: null, format: 'png', theme: 'light', size: '1,632 by 2,112 px', expect: { width: 1632, height: 2112 }, note: `proof of page ${n} at 96 ppi, drawn at 2x, the trim without its bleed` });
    const X2 = (q) => q.map((v) => +(v * 2).toFixed(2));
    facts.views.push({ key, png: exporting ? png : null, w: W_PX * 2, h: H_PX * 2, page: n, live: X2(live), floor_px: +(10 * PX * 2).toFixed(2),
      words: f.words.map((x) => ({ ...x, size: +(x.size * 2).toFixed(2), rects: x.rects.map(X2) })), marks: f.marks.map((m) => ({ ...m, rect: X2(m.rect) })), reds: f.reds,
      baselines: f.baselines, craft: cr, faults: vf });
    const alt = (PG(n) || {}).alt || `⟦A44.${n}.alt⟧`;
    const sym = symbolize(pg.html);
    Object.assign(symbols, sym.symbols);
    const fr = frame({ w: W_PX, h: H_PX, html: sym.html, alt, layers: [], page: { id: spec.id, key, type } });
    views.push({ key, w: W_PX, h: H_PX, theme: 'light', alt, html: fr });
    frames.push(fr);
    console.log(`  ${spec.id} ${key} (${name_of(n)}): ${f.baselines.length} blocks on their baselines${vf.length ? '' : ', all within 0.1 pt'}; ${f.words.length} word runs; frame ${fr.length.toLocaleString('en-US')} bytes; ${vf.length} fault(s); craft ${cr.length ? cr.length + ' note(s): ' + cr[0] : 'clean'}`);
  }
  // ---- the reading PDF (AL15a-8, R15-C4): the pages in order at trim, tagged by Chromium from the pages' own markup, then
  // Engineer P's last step (tools/pdf_tags.py --write: the title shown, XMP, the PDF/UA marker, artifacts) and veraPDF
  if (exporting) {
    const title = rw('series.pdf_title');
    const own = [...new Set(r.pages.flatMap((pg) => [...pg.html.matchAll(/class="rp-t rp-label[^"]*"[^>]*>([^<]+)</g)].map((m) => m[1])))].filter((x) => !/⟦/.test(x));
    const rf = path.join(dir, 'reading.html');
    fs.writeFileSync(rf, export_html({ title, fonts, tokens, kit_css, body_css: r.css,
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
  facts.faults = faults;
  return {
    faults, kit_css, sprite: identity_sprite(symbols),
    plates: [{ id: spec.id, html: plate({ id: spec.id.toLowerCase(), head: r.plate.head || spec.id, line: r.plate.line, css: r.css, frames }) }],
    guide: spec.guide ? { type, css: r.css, views, words_from: r.words_from, symbols, switch_words: r.switch_words, ...(r.words_records.length ? { words_records: r.words_records } : {}) } : null,
  };
}
