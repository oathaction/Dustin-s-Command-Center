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
// A producer's own brief (PR-3, chat 15b): a content file with an id from A90 to A99 carries everything itself, and this
// renderer reads it in place of the generator. Its keys (README.md, "A research brief"): "words", in the shape
// --page-words A44 prints (series, locked, order, pages, report, reader, view_alts, hyphenation; "order" required);
// "data", its data file's path from the content file's folder, with its .meta.json sidecar beside it; each page's
// "chart", a chart id whose spec (s190.json) and dataset the chart kit reads from the content file's folder first; each
// page's "data_part", the data file's part its printed figures are checked against. A brief with no opener has no parts,
// so its running foot prints the series' foot_line on every page.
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
import { createRequire } from 'module';
import path from 'path';
import { spawnSync } from 'child_process';
import { ROOT, esc, frame, identity_sprite, mark, pair_r, plain_words, plate, symbolize } from '../lib.mjs';
import { chart_still, self_close } from './kit-frame.mjs';
import { alt_misses, whole_runs } from './video-frame.mjs';
import { heading_words, print_font_css, press_pdf, reading_pdf, verapdf } from './print-parts.mjs';

export const type = 'report-page';
export const GEN24 = 'work/build/scripts/phase-4/phase4_ch24_build.py';
// Apply 3b (C1, DR-492): in print the lockmark at 0.25 in (18 pt) draws its smooth small master
const LOCKS = 'work/build/assets/identity/lockmark/20261229_Lockmark-Smooth-Small-Master.svg';
const L3P = 'work/build/assets/identity/lockups/20261229_L3-Horizontal-Print-Master.svg';   // viewBox 0 -55.09 1256.49 218.18; cap 4 to 104
const AMPB = 'work/build/assets/identity/ampersand/20261229_Amp-B-Display-Master.svg';      // viewBox 0 -1.34 93.29 102.69; cap 0 to 100
const WMD = 'work/build/assets/identity/wordmark/20261229_Wordmark-Display-Master.svg';     // viewBox 0 0 978.31 108; cap 4 to 104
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
  quotexxl: { tok: 'quote', face: 'lora', w: 400, size: 44, lh: 49.5, track: -0.02, italic: true },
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
    + `font-size:${s.size}pt;line-height:${s.lh}pt;letter-spacing:${s.track}em;${word_space(s)}${s.caps ? 'text-transform:uppercase;' : ''}${s.tab ? 'font-variant-numeric:tabular-nums;' : ''}}`).join('\n');
}
// B26 (Apply 3b; DR-466, DR-505; the design director's Spec 17): in print every display line of 32 pt and above takes a
// word space of +0.025 em: each Inter Tight style of the scale from 32 pt up (the four headline styles and the five figure
// styles), never H3 or H4, an Inter or a Lora style. A date set as a figure keeps its own spacing (.rp-tab below, DR-425's
// precedent). print-piece.mjs sets the same rule on the styles it takes from this table and on its sign scale
export const WORD_SPACE = 0.025;
export const takes_word_space = (face, size) => face === 'it' && size >= 32;
const word_space = (s) => (takes_word_space(s.face, s.size) ? `word-spacing:${WORD_SPACE}em;` : '');
// B26: the styles whose lines take the pair after r (lib.mjs, pair_r): the title, section and figure styles, by token
export const takes_pair = (s) => !!s && ['title', 'section', 'figure'].includes(s.tok);

// ------------------------------------------------------------------------------------------------- words
// The generator's A44 entry, or {} until it prints one; stand() records each key a page prints as a stand-in
let WORDS = null;
const STANDS = [];
// PR-3 (chat 15b): a producer's content file (A90 to A99) and its folder, set by render() before any word is read
let OWN = null;
function words_all() {
  if (WORDS) return WORDS;
  WORDS = {};
  if (OWN) { const w = OWN.spec.words || {}; WORDS = w.A44 || w[OWN.spec.id] || w; return WORDS; }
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
  if (Array.isArray(ps)) return (o && ps.find((p) => p.slug === o.slug)) || ps.find((p) => +p.number === +n) || null;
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
// the Illustrative chip after a kicker, glued to it so it never starts a line alone (DD15a-2.1). CE-16 (chat 15b): the glue
// holds the whole kicker, so its words stay one text run, which the reading PDF gives its own case as one /ActualText (a last
// word glued alone, "Record" on the cover and "record" on page 8, shared one key in pdf_tags.py's capitals and read alike).
// A kicker is one line on the live width; one past it is a fault (the live line)
export function chip(words, cls = 'rp-chip') { return `<span class="${cls}">${esc(words)}</span>`; }
function glue_chip(html, words) {
  return `<span class="rp-glue">${html}${chip(words)}</span>`;
}
// The page being drawn: what the build measured of it on the last pass (CTX.lines, each keyed block's line count) and the
// blocks it lets take a soft hyphen (CTX.hyph); the first pass knows neither
let CTX = { lines: {}, hyph: new Set() };
const LN = (k, dflt) => (CTX.lines[k] != null ? CTX.lines[k] : dflt);
// DD15a-1.7.2 (chat 15): a soft hyphen only at a break the editor's module lists (HYPHENATION), only in a word of eight
// letters or more with four on each side, never in the block's last word
// DD15-8 (chat 15b): the list is the generator's `A44.hyphenation`, the editor's HYPHENATION unchanged ({word: the word with
// each allowed break as a hyphen}); a word may list several breaks ("unaf-fil-i-ated"), each taken where four letters
// stand on each side; a word matches in any case ("Question" takes "ques-tion"), in the text between tags only
function hyph_breaks() {
  const out = {};
  for (const [word, broken] of Object.entries(words_all().hyphenation || {})) {
    const w = String(word).toLowerCase();
    if (String(broken).replace(/-/g, '').toLowerCase() !== w || w.length < 8) continue;
    const at = []; let k = 0;
    for (const ch of String(broken)) { if (ch === '-') at.push(k); else k++; }
    const ok = at.filter((i) => i >= 4 && w.length - i >= 4);
    if (ok.length) out[w] = ok;
  }
  return out;
}
function soft_hyphens(html) {
  const brk = hyph_breaks();
  const parts = html.split(/(<[^>]*>|&[#\w]+;)/);
  // the block's last word never takes one: the last text part that holds a letter, from its last word's start
  let li = -1, lo = -1;
  for (let i = parts.length - 1; i >= 0 && li < 0; i -= 1) {
    if (i % 2 || !/\p{L}/u.test(parts[i])) continue;
    li = i; lo = parts[i].search(/[\p{L}\u2019'\u00ad]+[^\p{L}]*$/u);
  }
  for (let i = 0; i < parts.length; i += 2) {
    parts[i] = parts[i].replace(/(?<![\p{L}\u00ad])\p{L}+(?![\p{L}\u00ad])/gu, (m, off) => {
      const at = brk[m.toLowerCase()];
      if (!at || (i === li && off >= lo)) return m;
      let s = m;
      for (const j of [...at].sort((a, b) => b - a)) s = s.slice(0, j) + '\u00ad' + s.slice(j);
      return s;
    });
  }
  return parts.join('');
}
// FE8-14 (Apply 3): in a display style (every style set in Inter Tight) an apostrophe between two letters is kerned to the
// letters round it, so no hole wider than a word space opens under it ("chart's", "can't"). The mark alone sits in a span;
// the word stays one word for a reader, a search and a copy, since the span holds no space and names no role (the
// accessibility lead's R10). The design director's Spec 15, tuned at 128 px: letter-spacing APOS em after the mark and a
// margin of APOS_L em before it, so the space either side of the mark matches the word's own letter gaps (0.03 to 0.06 em).
// Only between two letters: after a full stop ("T.'s") a span would cut the face's own kerning of the stop and the mark.
// Read in the text between tags only
const APOS = -0.10, APOS_L = -0.02;
const apos = (html) => html.split(/(<[^>]*>)/).map((p, i) => (i % 2 ? p : p.replace(/(?<=\p{L})\u2019(?=\p{L})/gu, '<span class="rp-apos">\u2019</span>'))).join('');
// B26 (Apply 3b; R15, item 5): the source words of every block drawn with a kerning span, for pdf_tags.py --kern
export const KERN = new Set();
// S4 (Apply 3, the fix turn): the space a typed number takes after it for a reader of the tags, drawn in a box of no width
const NUMSP = '<span class="rp-z"> </span>';
// one text block placed by its first baseline: x and w in pt, bl the baseline in pt; k names the block for the line check
function T(st, x, bl, w, html, o = {}) {
  const tag = o.tag || 'p';
  const at_ = (o.k ? ` data-k="${esc(o.k)}"` : '') + (o.attrs ? ' ' + o.attrs : '');
  const hy = o.k && CTX.hyph.has(o.k) ? soft_hyphens(html) : html;
  const body0 = STYLES[st] && STYLES[st].face === 'it' ? apos(hy) : hy;
  // B26 (Spec 17b): the r alone in its span, last, on the markup being drawn, after the apostrophe's span (R15, item 2)
  // (a date set as a figure, .rp-tab, takes neither the word space nor a span: DR-425's precedent, Spec 17b)
  const body = takes_pair(STYLES[st]) && !/\brp-tab\b/.test(o.cls || '') ? pair_r(body0, STYLES[st].track) : body0;
  // R15, item 5: a block a reader of the tags meets that holds a kerning span, by its own source words, for the reading PDF
  if (body !== hy && !/aria-hidden="true"/.test(o.attrs || '')) KERN.add(plain_words(hy));
  if (o.k && CTX.blocks) CTX.blocks[o.k] = bl;
  // a block's part names a slot a rail entry may anchor to (data-part="source" is the slot source_line, and so on)
  const part = (o.attrs || '').match(/data-part="([^"]+)"/);
  if (part && CTX.blocks) { const k = { source: 'source_line', measure: 'measure_line', 'chart-title': 'chart_title', 'reading-guide': 'reading_guide' }[part[1]] || part[1].replace(/-/g, '_'); if (CTX.blocks[k] == null) CTX.blocks[k] = bl; }
  return `<${tag} class="rp-t rp-${st}${o.cls ? ' ' + o.cls : ''}" data-bl="${r3(bl)}"${at_} style="left:${r3(x)}pt;top:${top_px(st, bl)}px;width:${r3(w)}pt${o.style ? ';' + o.style : ''}">${body}</${tag}>`;
}
// a rule: y its centre line in pt, from x over w pt, weight in pt, ink a token
const RULE = (x, y, w, wt, ink, cls = '') => `<i class="rp-rule${cls ? ' ' + cls : ''}" aria-hidden="true" style="left:${r3(x)}pt;top:${r3(y - wt / 2)}pt;width:${r3(w)}pt;height:${wt}pt;background:var(${ink})"></i>`;

// ------------------------------------------------------------------------------------------------- shared parts
// DD15a-2.1: the page head. A recto carries the lockmark (18 pt, x 48 to 66, its centre on the kicker's capitals); the kicker
// sits at x 60 on a verso, 9 pt after the lockmark on a recto, on unit 3 (49.5); the Illustrative chip 6 pt after it
function head(n, P, o = {}) {
  const rec = !verso(n) && !o.no_lockmark;
  const lm = rec ? mark(LOCKS, { cls: 'rp-lock', red: 'signature', attrs: `data-part="head" style="left:48pt;top:36.85pt"` }) : '';
  const kx = rec ? 75 : X0(n);
  const k = tx(o.kicker ?? wd(n, 'kicker'));
  const lw = opt(n, 'label');
  const lab = o.label !== false && lw ? glue_chip(k, lw) : k;
  return lm + T('label', kx, U(3), X0(n) + LIVE_W - kx, lab, { cls: 'rp-kicker', attrs: 'data-part="head"' });
}
// the evidence line on chart pages (DD15a-2.1): the evidence chip (Rule 13.1), 6 pt, the grade line in the caption style;
// a wrapped grade line starts under its own first letter. Chat 15c (CD-S14): the 6 pt before the tail (the "Illustrative
// data" chip) is a space set 6 pt wide (Inter 400's space is 0.28125 em), not the chip's margin, so where the chip wraps the
// space hangs at the line's end and the chip starts flush with the evidence chip above it
function evidence(n, bl, x = X0(n), w = LIVE_W, tail = '') {
  const lab = wd(n, 'evidence_label'), grade = opt(n, 'grade_line');
  if (CTX.blocks) { CTX.blocks.evidence_label = bl; CTX.blocks.grade_line = bl; }
  return `<div class="rp-ev rp-caption" data-part="evidence" style="left:${r3(x)}pt;top:${top_px('caption', bl)}px;width:${r3(w)}pt" data-bl="${r3(bl)}">`
    + `<span class="rp-evchip rp-label">${tx(lab)}</span>${grade ? `<span class="rp-caption rp-evgrade">${tx(grade)}</span>` : ''}${tail ? `<span class="rp-evsp"> </span>${tail}` : ''}</div>`;
}
// DD15a-2.1: the running foot. A 0.75 pt Stone hairline across the live width on unit 44; the words on unit 45: the folio
// at the outside corner, 12 pt from the publication line
function foot(n) {
  // PR-3: a brief with no opener has no parts, so no page's foot names one: every page prints the series' foot line
  const parted = (words_all().order || []).some((o) => o.template === 'opener');
  const fl = !parted && at(words_all(), ['series', 'foot_line']);
  const x = X0(n), line = tx(fl || wd(n, 'foot.line'));
  const folio = `<span class="rp-folio">${n}</span>`, pub = `<span class="rp-pub">${line}</span>`;
  return RULE(x, U(44), LIVE_W, 0.75, '--oa-color-border-hairline-on-newsprint', 'rp-foot-rule')
    + T('foot', x, U(45), LIVE_W, verso(n) ? folio + pub : pub + folio, { tag: 'div', cls: `rp-foot ${verso(n) ? 'rp-foot-v' : 'rp-foot-r'}`, attrs: 'data-part="foot" data-artifact="pagination" aria-hidden="true"' });
}

// ------------------------------------------------------------------------------------------------- the margin rail
// Hand-over 2.2: definitions, cross-references and notes in columns 10 to 12, each entry's first baseline on the baseline of
// the main-text line it serves (its anchor, a phrase the editor names), measured on the last pass; a later entry goes to the
// first unit 16.5 pt or more under the one above; the last line at or above 693. A phrase is marked in the text by anchor().
// hand-over 2.1 (rewritten 01:44 UTC, addendum 7.1): the rail at the outside edge, columns 1 to 3 on a verso and 10 to 12 on
// a recto, column 4 or 9 left as air; the main field beside it, columns 5 to 12 on a verso and 1 to 8 on a recto
const RAIL_X = (n) => (verso(n) ? CX(n, 1) : CX(n, 10)), RAIL_W = SPAN(3);
export const MAIN_X = (n) => (verso(n) ? CX(n, 5) : CX(n, 1));
const MAIN_W = SPAN(8);
// the main text with each rail entry's anchor phrase marked, so the build can read the line it sets on
function anchored(n, html) {
  const rail = opt(n, 'rail') || [];
  let out = html;
  rail.forEach((e, i) => {
    if (!e.anchor || /^[a-z_]+(\[\d+\])?$/.test(e.anchor)) return;
    const a = tx(e.anchor);
    const at_ = out.indexOf(a);
    if (at_ >= 0) out = out.slice(0, at_) + `<span data-anchor="${i}">${a}</span>` + out.slice(at_ + a.length);
  });
  return out;
}
function rail(n, ctx, dflt_bl = U(18), floor = 0) {
  const rail_ = opt(n, 'rail') || [];
  if (!rail_.length) return '';
  let h = `<aside class="rp-grp rp-rail" data-part="rail">`, next = floor;
  rail_.forEach((e, i) => {
    // an anchor names a slot ("intro", "columns[1]": the slot's first line) or a phrase in the text (the line it sets on)
    const slot = String(e.anchor || '').replace(/\[(\d+)\]/g, '.$1');
    const want = CTX.blocks[slot] != null ? CTX.blocks[slot] : CTX.anchors && CTX.anchors[i] != null ? CTX.anchors[i] : dflt_bl;
    if (e.anchor && CTX.blocks[slot] == null && !(CTX.anchors && CTX.anchors[i] != null) && CTX.pass > 1) ctx.faults.push(`page ${n}: rail entry ${i + 1}'s anchor "${e.anchor}" is neither a slot nor a phrase on the page`);
    const bl = Math.max(want, next);
    const lines = LN(`rail.${i}`, 3);
    h += T('railhead', RAIL_X(n), bl, RAIL_W, tx(e.head), { k: `railhead.${i}`, cls: 'rp-railhead', attrs: `data-kind="${esc(e.kind || 'note')}"` });
    h += T('caption', RAIL_X(n), bl + 13.75, RAIL_W, tx(e.text), { k: `rail.${i}`, cls: 'rp-railtext' });
    const last = bl + 13.75 * lines;
    // the next entry one empty unit under this one's last line (the creative director's change 3), on a unit
    next = Math.ceil((last + 13.75 + SYS.b) / SYS.b - 1e-6) * SYS.b;
    if (last > U(42) + 0.01 && CTX.pass > 1) ctx.faults.push(`page ${n}: the rail's entry ${i + 1} ends on ${r3(last)} pt, past 693`);
  });
  return h + `</aside>`;
}

// ------------------------------------------------------------------------------------------------- charts
// The chart kit's own drawing of a spec at kit_px wide, set at its printed width in pt (k = 16.5 / 21); a spec the kit does
// not have yet stands as a keyline frame naming it, and faults
const K_PRINT = 16.5 / 21;
const KIT_CSS = { css: '' };
async function kit_chart(id, kit_px, faults) {
  // PR-3: a producer's chart spec in the content file's folder comes first, its dataset read from that folder too
  const own_sp = OWN && id ? path.join(OWN.dir, `${String(id).toLowerCase()}.json`) : null;
  if (own_sp && fs.existsSync(own_sp)) return own_chart(own_sp, kit_px, faults);
  if (!id || !fs.existsSync(path.join(ROOT, 'work/build/chart-kit/specs', `${String(id).toLowerCase()}.json`))) {
    faults.push(`chart ${id || '(none named)'}: the chart kit has no spec for it yet`);
    return null;
  }
  const sp = JSON.parse(fs.readFileSync(path.join(ROOT, 'work/build/chart-kit/specs', `${String(id).toLowerCase()}.json`), 'utf8'));
  if (/cards$|^step-by-step$|^calendar$|^by-the-numbers$/.test(sp.form)) return kit_card(sp, kit_px, faults);
  const d = await chart_still(String(id).toLowerCase(), kit_px);
  KIT_CSS.css = d.css;
  faults.push(...d.faults.map((x) => `${id} at ${kit_px} kit px: ${x}`));
  return d;
}
// a kit drawing placed at x, top in pt, at its print width; the drawing's own role and name kept (a figure in the PDF)
// a card form (R4-3): the kit's own HTML for the cards, from K.html_card on the spec's rows, set at kit_px wide
let KITM = null;
async function kitm() {
  if (!KITM) { const m = await import(path.join(ROOT, 'work/build/chart-kit/oa-chart.mjs')); KITM = { m, K: m.load_kit(), C: createRequire(import.meta.url)(path.join(ROOT, 'work/build/chart-kit/checks.js')) }; }
  return KITM;
}
// PR-3: a producer's chart, drawn by the chart kit from the content file's folder as kit-frame.mjs's chart_still draws the
// guide's own (the same run, drawing, checks, source line and block)
async function own_chart(sp_path, kit_px, faults) {
  const { m, K, C } = await kitm();
  const sp = JSON.parse(fs.readFileSync(sp_path, 'utf8'));
  const o = { grounds: ['newsprint'], widths: [1440, 390], spec_path: sp_path, sweep: false, no_narrow: true, data_dir: OWN.dir };
  if (/cards$|^step-by-step$|^calendar$|^by-the-numbers$/.test(sp.form)) return kit_card(sp, kit_px, faults, o);
  const res = m.run_spec(sp, o);
  const d = K.draw(sp, res.rows, { width: kit_px, ground: 'newsprint', tokens: m.TOK.newsprint, extra: m.extra_rows({ datasets: res.datasets }) });
  const fl = [...res.faults, ...C.check_drawing(sp, d, m.TOK.newsprint, `${kit_px} px on newsprint`)];
  const vb = d.svg.match(/viewBox="0 0 ([\d.]+) ([\d.]+)"/);
  const fig = K.figure(sp, res.rows, { id: `ks-${sp.id.toLowerCase()}`, svg: '<!--ks-->', guide: true });
  const src = (fig.match(/<p class="oac-source"[^>]*>[\s\S]*?<\/p>/) || [null])[0];
  const block = (fig.match(/<div class="oac-src">[\s\S]*?<\/div>/) || [null])[0];
  if (!src) fl.push('the chart kit wrote no source line (p.oac-source)');
  KIT_CSS.css = m.kit_parts().css;
  faults.push(...fl.map((x) => `${sp.id} at ${kit_px} kit px: ${x}`));
  return { spec: sp, svg: d.svg, w: vb ? +vb[1] : kit_px, h: vb ? +vb[2] : d.height, faults: [], src, block, css: KIT_CSS.css };
}
async function kit_card(sp, kit_px, faults, own_o = null) {
  const { m, K } = await kitm();
  const res = m.run_spec(sp, own_o ? { ...own_o, widths: [1440] } : { grounds: ['newsprint'], widths: [1440], spec_path: path.join(ROOT, 'work/build/chart-kit/specs', `${sp.id.toLowerCase()}.json`), sweep: false, no_narrow: true });
  faults.push(...res.faults.map((x) => `${sp.id}: ${x}`));
  const html = K.html_card(sp, res.rows, { ground: 'newsprint', tokens: m.TOK.newsprint, id: `rp-${sp.id.toLowerCase()}` });
  KIT_CSS.css = KIT_CSS.css || m.kit_parts().css;
  // PDF/UA-1 7.2-20: a list item holds only Lbl and LBody, and Chromium tags a card's name paragraph inside its <li> as P.
  // The name keeps its look (the kit's class) and is read as the item's own text: role="presentation" on the paragraphs
  // inside each item (the kit's file is not this renderer's to edit)
  let card = typeof html === 'string' ? html : html.html;
  card = card.replace(/<li\b[^>]*>[\s\S]*?<\/li>/g, (li) => li.replace(/<p\b(?![^>]*\brole=)/g, '<p role="presentation"'));
  return { spec: sp, svg: card, w: kit_px, h: 0, card: true };
}
function place_chart(d, x, top, alt) {
  if (!/^\s*<svg\b/.test(d.svg)) {
    // a card form writes HTML at kit px: set at the print scale by zoom (1 kit px = 16.5 / 21 pt = 1.0476 px)
    // CSS zoom scales the element's own left and top as well, so they are given divided by it
    const z = r3(K_PRINT * PX * 1000) / 1000;
    return `<div class="rp-chart rp-cards oa-surface-newsprint" data-part="chart" style="left:${r3(x / z)}pt;top:${r3(top / z)}pt;width:${r3(d.w)}px;zoom:${z}">${d.svg}</div>`;
  }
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

// ------------------------------------------------------------------------------------------------- the data file
// DV15-5: the worked example's one data file; every figure a page sets as live text is checked against it
let ROWS = null;
function data_rows(part) {
  if (!ROWS) {
    // PR-3: a producer's brief reads its own data file, named from its content file's folder
    const file = OWN && OWN.spec.data ? path.resolve(OWN.dir, OWN.spec.data) : path.join(ROOT, DATA);
    const t = fs.readFileSync(file, 'utf8').trim().split('\n');
    const split = (l) => { const out = []; let cur = '', q = false; for (const ch of l) { if (ch === '"') q = !q; else if (ch === ',' && !q) { out.push(cur); cur = ''; } else cur += ch; } out.push(cur); return out; };
    const h = split(t[0]);
    ROWS = t.slice(1).map((l) => Object.fromEntries(split(l).map((v, i) => [h[i], v])));
  }
  return part === '*' ? ROWS : ROWS.filter((r) => r.part === part);
}
function data_check(n, what, words, part, field, ctx) {
  // PR-3: a page's "data_part" in the content file names the part its figures come from; a figure is held when a row of
  // that part carries it as its value or as its printed figure
  const own = ((OWN && OWN.spec.pages) || []).find((q) => q.n === n);
  if (own && own.data_part) part = own.data_part;
  const rows = data_rows(part);
  const want = [...new Set(rows.flatMap((r) => [String(r[field]), ...(r.figure != null && r.figure !== '' ? [String(r.figure).replace(/\D/g, '')] : [])]))];
  // a printed total is held when it is the sum of the part's values (PR-3: a producer's data file need not carry the total)
  if (part !== '*' && rows.length > 1 && rows.every((r) => /^\d+(\.\d+)?$/.test(String(r[field])))) want.push(String(rows.reduce((a, r) => a + +r[field], 0)));
  const got = words.map((x) => String(x).replace(/\D/g, ''));
  const off_ = got.filter((g) => !want.includes(g));
  if (want.length && off_.length) ctx.faults.push(`page ${n}: ${what} print ${off_.join(', ')}, which the data file's ${part} rows (${want.join(', ')}) do not hold (DV15-5)`);
}

// an identity master placed in points; its paint variables take tokens through the class
function mk(rel, x, y, w, h, o = {}) {
  return mark(rel, { cls: `rp-mk${o.cls ? ' ' + o.cls : ''}`, label: o.label || null, red: o.red || null, attrs: `data-part="${o.part || 'mark'}"${o.ink ? ` data-ink="${o.ink.join(' ')}"` : ''} style="left:${r3(x)}pt;top:${r3(y)}pt;width:${r3(w)}pt;height:${r3(h)}pt"` });
}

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

// ------------------------------------------------------------------------------------------------- the twenty-page templates
// Hand-over 3 of work/handoffs/phase-4/20261205_Chapter-24-Twenty-Page-Specs.md, raising chat 15a's R01 to R05 and R09, and
// the new T13; positions are first baselines in points. Words by the editor's keys; a slot the editor has not written
// prints its key in brackets.
const SB = 0.0156;   // a lining figure's left side bearing in em, so a large figure's ink meets its rule or edge
const the_openers = () => (words_all().order || []).filter((o) => o.template === 'opener').map((o) => PG(o.n) || {});

// R01 raised: the 15a cover, then the three acts in the open lower left beside B, and the issue's date on unit 44
TEMPLATES.cover = async (n, P, ctx) => {
  const x = X0(n), k = 16.5 / 100;
  let h = mk(L3P, x, 66 - 159.09 * k, 1256.49 * k, 218.18 * k, { cls: 'rp-l3', label: rw('series.wordmark_read_aloud'), red: 'signature', part: 'masthead' });
  // the numeral's box ends 1.9 pt past x 552, the "1"'s right side bearing, so its ink is flush with the edge
  h += T('figm', 553.9 - 160, 75.75, 160, tx(wd(n, 'issue_numeral')), { cls: 'rp-num', attrs: 'data-part="numeral" aria-hidden="true"' });
  const lw = opt(n, 'label'), lm = lw ? opt(n, 'label_meaning') : null;
  const title = T('cover', x, U(11), LIVE_W, lines_html(wd(n, 'title', 'lines')), { tag: 'h1', attrs: 'data-part="title"' });
  if (lm) {
    // B11 (Apply 3; FE12-02, Spec 7, the accessibility lead's R5): the brief's first label keeps its box after the kicker and
    // its meaning follows it after a colon, in the caption style and its own case, on two lines from unit 6 (99 and 112.75).
    // One paragraph, so a reader hears the label with its meaning, and it is read straight after the title, before any
    // fact of the brief; on the page it stands where the kicker stands, over the title
    // The fix turn (the accessibility lead's S1, the design director's L9): the kicker is one paragraph and the first label
    // the next, both set as one run of two lines (each paragraph inline in the block), so the tags read the label alone;
    // the colon stands in one unbreakable run with the boxed word, and the meaning follows after a space
    h += title + T('label', x, U(6), LIVE_W, `<p class="rp-inl" role="paragraph">${tx(wd(n, 'kicker'))}</p><p class="rp-inl" role="paragraph"><span class="rp-glue">${chip(lw)}<span class="rp-meaning">:</span></span>`
      + `<span class="rp-meaning" data-part="label-meaning">${tx(' ' + lm)}</span></p>`, { tag: 'div', k: 'first_label', cls: 'rp-kicker rp-first', attrs: 'data-part="kicker"' });
    if (CTX.pass > 1 && LN('first_label', 2) > 2) ctx.faults.push(`page ${n}: the kicker with the first label's meaning sets in ${LN('first_label', 2)} lines, over 2 (B11)`);
  } else h += T('label', x, U(7), LIVE_W, lw ? glue_chip(tx(wd(n, 'kicker')), lw) : tx(wd(n, 'kicker')), { cls: 'rp-kicker', attrs: 'data-part="kicker"' }) + title;
  h += T('intro', x, U(17), SPAN(8), tx(wd(n, 'dek')), { k: 'dek', attrs: 'data-part="dek"' });
  if (P.form === 'photograph') return h + placeholder(x, U(24.636), LIVE_W, 336, wd(n, 'photograph.label'), wd(n, 'photograph.lines', 'lines'));
  // B29 (Apply 3; DR-466, FE2-03, Spec 7): B at today's scale, 4.8 pt to the unit, moved left and down, so its beak's right
  // end falls on x 594, 18 pt inside the trim, and the bottom trim alone cuts its ink, 75 units under B's top. The box's
  // left on 190 and its top on 432, where they stood on 320 and 353.57
  h += mk(AMPB, 190, 432, 93.29 * 4.8, 102.69 * 4.8, { cls: 'rp-bcrop', part: 'crop-of-b' });
  // the acts, from the openers' own words: a 0.75 pt Charcoal hairline 24.75 pt over each line, the numeral in the label
  // style (10 pt, Rule 06.2's floor), then the act's name in H4. B29: the list stands above B, on units 25, 27 and 29 (two
  // acts: 27 and 29), where it stood on 38, 40 and 42
  const acts = the_openers();
  const start = 31 - 2 * acts.length;
  h += `<div class="rp-grp" data-part="acts">` + acts.map((a, i) => {
    const bl = U(start + 2 * i);
    return RULE(x, bl - 24.75, SPAN(5), 0.75, '--oa-color-border-strong-on-newsprint')
      + T('h4', x, bl, SPAN(5), `<span class="rp-label rp-actnum">${tx(a.section_number || '')}</span>${tx(a.name || '')}`, { cls: 'rp-act' });
  }).join('') + `</div>`;
  // PR-3: the cover's own date where its words give one, else the series'
  h += T('label', x, U(44), SPAN(5), tx(opt(n, 'date') || rw('series.date')), { attrs: 'data-part="date"' });
  return h;
};

// R02 raised: headline and intro; one row of the front and end entries; the three acts side by side, each under its 66 pt
// numeral; the booklet map along the foot (hand-over 2, 2.4)
TEMPLATES.contents = async (n, P, ctx) => {
  const x = X0(n);
  let h = head(n, P);
  h += T('headline', x, U(7), SPAN(10), lines_html(wd(n, 'headline', 'lines')), { tag: 'h2', attrs: 'data-part="headline"' });
  h += T('intro', x, U(11), SPAN(10), tx(wd(n, 'intro')), { k: 'intro', attrs: 'data-part="intro"' });
  const entry = (st, pst, cx, w, bl, e, k) => T(st, cx, bl, w - 24, tx(e.name), { cls: 'rp-entry', k })
    + T(pst, cx + w - 24, bl, 24, tx(e.page), { cls: 'rp-entry-p' }) + RULE(cx, bl + 8.25, w, 0.75, '--oa-color-border-hairline-on-newsprint');
  const groups = opt(n, 'acts') || opt(n, 'groups') || [];
  const in_acts = new Set(groups.flatMap((g) => [String(g.page), ...(g.entries || []).map((e) => String(e.page))]));
  const first_act = Math.min(...groups.map((g) => +g.page));
  const loose = (opt(n, 'entries') || []).filter((e) => !in_acts.has(String(e.page)));
  const front = loose.filter((e) => +e.page < first_act), end = loose.filter((e) => +e.page > first_act);
  // (first look) Key findings alone above the acts, on 247.5
  h += `<div class="rp-grp" data-part="front">` + front.slice(0, 3).map((e, i) => entry('h4', 'h4', CX(n, 1 + 4 * i), SPAN(4), U(15), e, `front.${i}`)).join('') + `</div>`;
  // the three acts side by side: rules on 280.5, numerals on 346.5, names on 379.5, entries two units apart from 429
  h += `<div class="rp-grp" data-part="acts">` + groups.map((g, i) => {
    const cx = CX(n, 1 + 4 * i), w = SPAN(4);
    let c = RULE(cx, U(17), w, 1.5, '--oa-color-border-strong-on-newsprint');
    c += T('figl', cx - SB * 66, U(21), w, tx(g.numeral), { cls: 'rp-actnum-l', attrs: 'aria-hidden="true"' });
    c += T('h3', cx, U(23), w - 36, tx(g.name), { tag: 'h3', k: `groups.${i}.name` }) + T('h3', cx + w - 36, U(23), 36, tx(g.page), { cls: 'rp-entry-p' });
    c += (g.entries || []).map((e, j) => entry('body', 'strong', cx, w, U(26 + 2 * j), e, `act.${i}.${j}`)).join('');
    return c;
  }).join('') + `</div>`;
  // (first look) the end matter under the acts: its label on 594, its entries on 610.5 in columns 1 to 4 and 5 to 8
  if (end.length) h += `<div class="rp-grp" data-part="end">` + T('label', x, U(36), SPAN(4), tx(wd(n, 'map_end'))) + end.slice(0, 3).map((e, i) => entry('body', 'strong', CX(n, 1 + 4 * i), SPAN(4), U(37), e, `end.${i}`)).join('') + `</div>`;
  h += booklet_map(n);
  return h + foot(n);
};

// Hand-over 2, 2.4: the booklet map, one drawing in points (1 unit a point): each page a 17 by 22 pt outline (Newsprint
// pages a 0.75 pt Charcoal outline, dark pages filled Charcoal, the Prussian page Prussian), spreads paired with no gap, 6 pt
// between views; page numbers under each in caption figures; each act bracketed above its pages with its numeral
function booklet_map(n) {
  const ord = words_all().order || [];
  if (!ord.length) return '';
  // (first look) each page 15 by 19.4 pt, views of 30 pt 6 pt apart; labels on 643.5, brackets on 651.75, outlines from 660
  // to 679.4, numbers on 690.25 at each page's outer edge (CR-S4, chat 15b)
  const x = X0(n), PW_ = 15, PH_ = 19.4, LAB = U(39), BR = 651.75, OT = U(40), NUM = 690.25;
  const y0 = LAB - 9.5;                           // the drawing's top: the labels' caps sit under it
  const vx = [];                                   // each page's x in the drawing
  let cur = 0, prev_view = null;
  for (const o of ord) {
    const view = Math.floor(o.n / 2);
    if (prev_view !== null && view !== prev_view) cur += 2 * PW_ + 6;
    vx[o.n] = cur + (o.n % 2 ? PW_ : 0);
    prev_view = view;
  }
  const W = cur + 2 * PW_, H = NUM + 4 - y0;
  const Y = (y) => r3(y - y0);
  let g = '';
  // PR-7 (chat 15b): the light pages' outlines first and the dark pages over them, so where a light page's Charcoal keyline
  // meets a dark neighbour the dark ground knocks it out, and no black-plate line overprints Prussian (280.8 percent on the
  // press proof at page 8's edge); the numbers last
  const tone_of = (o) => (o.tone === 'prussian' ? 'rp-map-pr' : o.tone === 'dark' ? 'rp-map-dk' : 'rp-map-lt');
  for (const o of [...ord.filter((q) => tone_of(q) === 'rp-map-lt'), ...ord.filter((q) => tone_of(q) !== 'rp-map-lt')]) {
    const fill = tone_of(o), lt = fill === 'rp-map-lt';
    g += `<rect class="${fill}" x="${r3(vx[o.n] + (lt ? 0.375 : 0))}" y="${r3(Y(OT) + (lt ? 0.375 : 0))}" width="${lt ? PW_ - 0.75 : PW_}" height="${r3(lt ? PH_ - 0.75 : PH_)}"/>`;
  }
  for (const o of ord) {
    // CR-S4 (chat 15b): each number at its page's outer edge, as a folio sits (a verso's flush left, a recto's flush right),
    // so a spread's two numbers stand a page's width less their own apart, never run together ("1011")
    g += o.n % 2 ? `<text class="rp-map-n rp-map-r" x="${r3(vx[o.n] + PW_)}" y="${r3(Y(NUM))}">${o.n}</text>`
      : `<text class="rp-map-n rp-map-v" x="${r3(vx[o.n])}" y="${r3(Y(NUM))}">${o.n}</text>`;
  }
  // the acts: a hairline over each act's pages, its numeral and name on unit 38 at the hairline's left end
  const acts = {};
  for (const o of ord) if (o.act) (acts[o.act] = acts[o.act] || []).push(o.n);
  // an act with an opener takes a bracket and its numeral; the end matter, with none, takes neither
  Object.entries(acts).forEach(([a, ns]) => {
    const op = ord.find((o) => o.template === 'opener' && String(o.act) === String(a));
    const x0 = vx[Math.min(...ns)], x1 = vx[Math.max(...ns)] + PW_;
    if (!op) {
      // the end matter: its bracket and its words, the editor's (contents.map_end)
      g += `<rect class="rp-map-dk" x="${r3(x0)}" y="${r3(Y(BR) - 0.375)}" width="${r3(x1 - x0)}" height="0.75"/>`;
      g += `<text class="rp-map-a" x="${r3(x0)}" y="${r3(Y(LAB))}">${esc(wd(n, 'map_end'))}</text>`;
      return;
    }
    g += `<rect class="rp-map-dk" x="${r3(x0)}" y="${r3(Y(BR) - 0.375)}" width="${r3(x1 - x0)}" height="0.75"/>`;
    g += `<text class="rp-map-a" x="${r3(x0)}" y="${r3(Y(LAB))}">${esc((PG(op.n) || {}).section_number || a)}</text>`;
  });
  return `<svg class="rp-map" data-part="map" aria-hidden="true" viewBox="0 0 ${W} ${r3(H)}" style="left:${x}pt;top:${r3(y0)}pt;width:${W}pt;height:${r3(H)}pt">${g}</svg>`;
}

// R03 raised (Key findings; hand-over 3, rewritten 01:55 UTC): the head as page 2's (headline 115.5, intro 181.5), the evidence
// line on 247.5, then one finding an act in three columns, each under a 1.5 pt Charcoal rule on 280.5: the figure at Figure
// XL on 379.5 (with page 2's act names), the head from 412.5, the text from 445.5, its act and pages on 610.5
TEMPLATES.summary = async (n, P, ctx) => {
  const x = X0(n);
  let h = head(n, P);
  // FE12-06 (Apply 3; Spec 15): a third headline line moves the intro, and all that hangs from it, down two units, as the
  // timeline's head does (115.5, 148.5 and 181.5, then the intro from 214.5)
  const hl = wd(n, 'headline', 'lines'), dd = Math.max(0, (Array.isArray(hl) ? hl.length : 1) - 2) * U(2);
  h += T('headline', x, U(7), SPAN(10), lines_html(hl), { tag: 'h2', attrs: 'data-part="headline"' });
  h += T('intro', x, U(11) + dd, SPAN(10), tx(wd(n, 'intro')), { k: 'intro', attrs: 'data-part="intro"' });
  const ev_bl = Math.ceil(Math.max(U(15), U(11) + dd + (LN('intro', 2) - 1) * 22 + U(2)) / SYS.b - 1e-6) * SYS.b, dy = ev_bl - U(15);
  h += evidence(n, ev_bl, x, LIVE_W, chip(wd(n, 'chart_label'), 'rp-chip rp-chip-data'));
  // the editor's findings ({figure, head, text, pages}); an older module's parallel parts, figures and acts are read alike
  const F = opt(n, 'findings') || (opt(n, 'parts') || []).map((pt, i) => ({ ...pt, figure: ((opt(n, 'figures') || [])[i] || {}).figure, pages: (opt(n, 'acts') || [])[i] }));
  const parts = F, figs = F, acts = F.map((f) => f.pages);
  if (!F.length) wd(n, 'findings', 'list');
  data_check(n, 'the findings\' figures', figs.map((f) => f.figure), '*', 'value', ctx);
  const cols = parts.length === 2 ? [[1, 6], [7, 6]] : [[1, 4], [5, 4], [9, 4]];
  // (first look) each figure's unit line one unit under it (at most 2 lines); the head on the first unit 33 pt or more under
  // the unit's last line; the text one unit under the head's last line; the act-and-pages lines level across the three, on
  // the first unit 16.5 pt or more under the longest text's last line. A figure with no unit is a fault: a figure names its
  // quantity
  // CR-S1 (chat 15b): the heads share one slot, on the lowest head baseline the unit lines allow and as tall as the longest
  // head (two lines at most), so the three texts start on one line whatever each head's own count
  const slot = Math.max(1, ...parts.slice(0, 3).map((_, i) => LN(`parts.${i}.head`, 1)));
  const heads_bl = Math.max(...parts.slice(0, 3).map((_, i) => Math.ceil((U(24) + dy + (LN(`unit.${i}`, 1) - 1) * 13.75 + 33) / SYS.b - 1e-6) * SYS.b));
  const geo = parts.slice(0, 3).map((pt, i) => {
    const unit_bl = U(24) + dy, head_bl = heads_bl, text_bl = heads_bl + slot * SYS.b;
    return { unit_bl, head_bl, text_bl, end: text_bl + (LN(`parts.${i}`, 6) - 1) * SYS.b };
  });
  const acts_bl = Math.ceil((Math.max(...geo.map((g) => g.end)) + SYS.b) / SYS.b - 1e-6) * SYS.b;
  h += parts.slice(0, 3).map((pt, i) => {
    const cx = CX(n, cols[i][0]), w = SPAN(cols[i][1]), G = geo[i];
    const unit = pt.unit || (figs[i] || {}).unit;
    if (!unit) ctx.faults.push(`page ${n}: finding ${i + 1}'s figure has no unit line (a figure names its quantity)`);
    // AX-7 (chat 15b): the head comes first in the markup, so the reading PDF's tags and the words block read the heading,
    // then its figure; every block keeps its drawn place (each is placed by its baseline)
    return `<div class="rp-grp" data-part="finding-${i}">` + RULE(cx, U(17) + dy, w, 1.5, '--oa-color-border-strong-on-newsprint')
      + T('h4', cx, G.head_bl, w, tx(pt.head), { tag: 'h3', k: `parts.${i}.head` })
      + T('figxl', cx - SB * 99, U(23) + dy, w + SB * 99, tx((figs[i] || {}).figure || `⟦A44.${n}.findings.${i}.figure⟧`), { cls: 'rp-fig' })
      + T('caption', cx, G.unit_bl, w, tx(unit || `⟦A44.${n}.findings.${i}.unit⟧`), { k: `unit.${i}`, cls: 'rp-figcap' })
      + T('body', cx, G.text_bl, w, tx(pt.text), { k: `parts.${i}` })
      + T('caption', cx, acts_bl, w, tx(acts[i] || `⟦A44.${n}.findings.${i}.pages⟧`), { k: `acts.${i}`, cls: 'rp-figcap' }) + `</div>`;
  }).join('');
  if (acts_bl > U(40) && CTX.pass > 1) ctx.faults.push(`page ${n}: the findings' act-and-pages lines fall on ${acts_bl}, too near the source line on 693`);
  if (parts.some((_, i) => LN(`parts.${i}.head`, 1) > 2)) ctx.faults.push(`page ${n}: a finding's head takes more than two lines`);
  if (CTX.pass > 1) parts.slice(0, 3).forEach((_, i) => { if (LN(`unit.${i}`, 1) > 2) ctx.faults.push(`page ${n}: finding ${i + 1}'s unit line sets in ${LN(`unit.${i}`, 1)} lines, over 2`); if (LN(`parts.${i}`, 1) > 8) ctx.faults.push(`page ${n}: finding ${i + 1}'s text sets in ${LN(`parts.${i}`, 1)} lines, over 8`); });
  // the source line one block space (33 pt) under the findings' last line, closing their band (addendum 7.4)
  h += T('caption', x, Math.min(U(42), acts_bl + 33), LIVE_W, tx(wd(n, 'source_line')), { cls: 'rp-source', attrs: 'data-part="source"' });
  return h + foot(n);
};

// R04 raised: the act numeral at 264 pt, the pillar's icon at 96 pt with its word, the kicker, the title low at Display,
// the dek; on Charcoal or Prussian, no red, no head
const PILLAR = {   // each master's ink box in its 128 px drawing, measured in Chromium (chat 15, 01:44 UTC)
  explain: ['CL-019-Explain', [12.85, 25.28, 115.15, 103.2]], track: ['CL-020-Track', [10.34, 24.45, 118.19, 104.36]],
  connect: ['CL-021-Connect', [10.37, 32.2, 117.94, 96.03]], act: ['CL-022-Act', [34.48, 22.92, 93.7, 105.36]],
};
TEMPLATES.opener = async (n, P, ctx) => {
  const x = X0(n), right = x + LIVE_W;
  let h = T('numeral', x - SB * 264, U(18), LIVE_W, tx(wd(n, 'section_number')), { cls: 'rp-actnum-xl', attrs: 'aria-hidden="true" data-part="numeral"' });
  const pk = String(opt(n, 'pillar') || 'explain').toLowerCase(), pil = PILLAR[pk];
  if (pil) {
    const s_ = 96 / 128, [ix0, iy0, ix1] = pil[1], cap_top = U(18) - 0.7273 * 264;
    h += mk(`work/build/assets/civic-line-v6/newsprint/20261029_Oath-And-Action-Civic-Line-${pil[0]}-Newsprint.svg`, right - ix1 * s_, cap_top - iy0 * s_, 96, 96, { cls: 'rp-pillar', part: 'pillar', ink: pil[1] });
    h += T('label', right - SPAN(4), U(14), SPAN(4), tx(wd(n, 'pillar')), { cls: 'rp-right', attrs: 'data-part="pillar-word"' });
  }
  const title = wd(n, 'title', 'lines'), three = LN('title', title.length) > 2;
  const lw = opt(n, 'label'), k = tx(wd(n, 'kicker'));
  h += T('label', x, three ? U(23) : U(27), LIVE_W, lw ? glue_chip(k, lw) : k, { cls: 'rp-kicker', attrs: 'data-part="kicker"' });
  // the design director's change 1: the question may take all twelve columns, so it sets by sense in two lines
  h += T('display', x, three ? U(27) : U(31), LIVE_W, lines_html(title), { tag: 'h2', k: 'title', attrs: 'data-part="title"' });
  h += T('intro', x, U(39), SPAN(8), tx(wd(n, 'dek')), { k: 'dek', attrs: 'data-part="dek"' });
  return h + foot(n);
};

// R05 raised, its short form as published (hand-over 3, rewritten): no headline; the quote heads the page at Quote XXL (44/49.5),
// three units a line from 115.5, its mark hung 17.2 pt into the margin; the attribution on the first unit 33 pt under it;
// the main column (a rail band) three units under the attribution; the rail beside it, from the main column's first line
TEMPLATES.narrative = async (n, P, ctx) => {
  if (P.form === 'photograph') return narrative_photo(n, P, ctx);
  const x = X0(n), mx = MAIN_X(n);
  let h = head(n, P);
  const ql = LN('quote', 5), qlast = U(7) + (ql - 1) * U(3);
  // B25 (Apply 3; FE4-03, Spec 6): the quotation takes all twelve columns, so the resident's question sets in four lines
  h += T('quotexxl', x, U(7), LIVE_W, tx(wd(n, 'quote')), { tag: 'blockquote', k: 'quote', cls: 'rp-hang', attrs: 'data-part="quote"' });
  const att = Math.ceil((qlast + 33) / SYS.b - 1e-6) * SYS.b;
  h += T('caption', x, att, SPAN(10), tx(wd(n, 'attribution')), { attrs: 'data-part="attribution"' });
  let y = att + U(3);
  const top = y;
  h += `<div class="rp-grp" data-part="main">` + wd(n, 'columns', 'list').map((c, i) => {
    let s_ = '';
    if (c.head) { s_ += T('h4', mx, y, MAIN_W, tx(c.head), { tag: 'h3', k: `columns.${i}.head` }); y += SYS.b; }
    s_ += T('body', mx, y, MAIN_W, tx(c.text), { k: `columns.${i}` });
    y += (LN(`columns.${i}`, 4) - 1) * SYS.b + U(2);
    return s_;
  }).join('') + `</div>`;
  if (y - U(2) > U(42) + 0.01 && CTX.pass > 1) ctx.faults.push(`page ${n}: the main column ends on ${r3(y - U(2))} pt, under 693`);
  h += rail(n, ctx, top, top);
  return h + foot(n);
};

// R05's photograph form (Rule 24.8's plate; 15a R05 with chat 15's corrections): the headline, the quote at 21/27.5 with its
// mark hung, the attribution on the first unit 33 pt under it, the 3:1 placeholder from 330 to 498, three columns under it
// with heads on 528 and text from 544.5; no rail
function narrative_photo(n, P, ctx) {
  const x = X0(n);
  let h = head(n, P);
  h += T('headline', x, U(7), SPAN(10), lines_html(wd(n, 'headline', 'lines')), { tag: 'h2', attrs: 'data-part="headline"' });
  const ql = LN('quote', 2), qlast = U(12) + (ql - 1) * 27.5;
  h += T('quote', x, U(12), SPAN(10), tx(wd(n, 'quote')), { tag: 'blockquote', k: 'quote', cls: 'rp-hang', attrs: 'data-part="quote"' });
  h += T('caption', x, Math.ceil((qlast + 33) / SYS.b - 1e-6) * SYS.b, SPAN(10), tx(wd(n, 'attribution')), { attrs: 'data-part="attribution"' });
  h += placeholder(x, U(20), LIVE_W, 168, wd(n, 'photograph.label'), wd(n, 'photograph.lines', 'lines'));
  // CR-M2 (chat 15b): every head hangs from 528; where one head takes more lines than one, all three texts start one unit
  // under the longest head's last line, so the columns stay level and no head runs onto its text (the build measures each)
  const cols = wd(n, 'columns', 'list').slice(0, 3);
  const hl = Math.max(1, ...cols.map((c, i) => LN(`pcol.${i}.head`, 1)));
  h += `<div class="rp-grp" data-part="columns">` + cols.map((c, i) => T('h4', CX(n, 1 + 4 * i), U(32), SPAN(4), tx(c.head || ''), { tag: 'h3', k: `pcol.${i}.head` })
    + T('body', CX(n, 1 + 4 * i), U(32 + hl), SPAN(4), tx(c.text), { k: `pcol.${i}` })).join('') + `</div>`;
  return h + foot(n);
}

// R09 raised (hand-over 3, rewritten): one page or a spread whose pages share every datum. Headline XL; the intro; the evidence
// line on 264; the figure band (full): the figure at Figure XXL on 429 in columns 1 to 6, the chart title in H3 and the
// measure line in columns 7 to 12; the chart band (a rail band): the chart label on 478.5 and the kit's drawing from 495 in
// the main field, the source line on 693; the rail at the outside edge: a two-column table first (head 478.5), then entries
TEMPLATES['case-study'] = async (n, P, ctx) => {
  const x = X0(n), mx = MAIN_X(n);
  let h = head(n, P);
  h += T('headxl', x, U(7), LIVE_W, lines_html(wd(n, 'headline', 'lines')), { tag: 'h2', attrs: 'data-part="headline"' });
  const intro = opt(n, 'intro');
  if (intro) h += T('intro', x, U(12), SPAN(10), tx(intro), { k: 'intro', attrs: 'data-part="intro"' });
  h += evidence(n, U(16));
  const fig = wd(n, 'figure');
  data_check(n, 'the figure', [fig], P.figure_part || 'household', 'value', ctx);
  // (first look) the figure on 429 with its unit line one unit under it; its caption (the chart title) at the figure's foot,
  // 24 pt after the figure's ink (measured), never left of column 4, its last line on the figure's baseline
  // AX-7 (chat 15b): the chart title (the figure's heading) comes first in the markup, then the figure and its unit line, so
  // the tags and the words block read the heading first; each keeps its drawn place
  const ct = opt(n, 'chart_title');
  if (ct) {
    const lines = Array.isArray(ct) ? ct : [ct];
    const ink_r = CTX.inks && CTX.inks.figure ? CTX.inks.figure.r : x + String(fig).length * 0.6 * 198;
    const cx_ = Math.max(CX(n, 4), ink_r + 24), cl = LN('chart_title', lines.length);
    h += T('h3', cx_, U(26) - (cl - 1) * 22, x + LIVE_W - cx_, lines_html(lines), { tag: 'h3', k: 'chart_title', attrs: 'data-part="chart-title"' });
  }
  h += T('figxxl', x - SB * 198, U(26), SPAN(6) + SB * 198, tx(fig), { cls: 'rp-fig', k: 'figure', attrs: 'data-part="figure"' });
  const unit = opt(n, 'unit');
  if (!unit) ctx.faults.push(`page ${n}: the figure has no unit line (a figure names its quantity)`);
  h += T('caption', x, U(27), SPAN(6), tx(unit || `⟦A44.${n}.unit⟧`), { k: 'unit', cls: 'rp-figcap', attrs: 'data-part="unit"' });
  // the chart band: the measure line on 478.5, the chart label on 511.5, the drawing from 528 to 676.5, the source on 693
  h += T('caption', mx, U(29), MAIN_W, tx(wd(n, 'measure_line')), { k: 'measure_line', attrs: 'data-part="measure"' });
  h += chart_chip(n, mx, U(31));
  const d = P.chart ? await kit_chart(P.chart, 422, ctx.faults) : null;
  if (d && d.h * K_PRINT > U(41) - U(32) + 0.01) ctx.faults.push(`page ${n}: ${P.chart} stands ${r3(d.h * K_PRINT)} pt at 422 kit px, past the 148.5 pt from 528 to 676.5`);
  h += d ? place_chart(d, mx, U(32), opt(n, 'chart_alt')) : chart_stand(P.chart, mx, U(32), MAIN_W, U(41) - U(32), 'the data lead’s spec');
  const src = opt(n, 'source_line') || (d && d.src ? d.src.replace(/<[^>]+>/g, '').replace(/&amp;/g, '&').trim() : null);
  if (src) h += T('caption', mx, U(42), MAIN_W, tx(src), { cls: 'rp-source', attrs: 'data-part="source"' });
  const t = opt(n, 'table');
  let floor = U(29);
  if (t && t.head && t.head.length === 2) { h += rail_table(n, U(29), t); floor = U(29) + (rt_lines(t) + 3) * SYS.b + U(2); }
  h += rail(n, ctx, floor, floor);
  return h + foot(n);
};

// a two-column table in the rail (hand-over 3, page 6): the head in the label style over a 1.5 pt Charcoal rule 8.25 pt
// under it; rows one unit apart from two units under the head, figures tabular at the rail's right edge; the total in
// Inter 600 one unit under a 0.75 pt Charcoal rule
// the rail table's rows' lines in all, as measured (a row name may wrap)
const rt_lines = (t) => t.rows.reduce((a, _, j) => a + LN(`rt.${j}`, 1), 0);
function rail_table(n, head_bl, t) {
  const x = RAIL_X(n), w = RAIL_W, fw = 36;
  const bt = blo('table') / PX, bl_ = blo('label') / PX;   // each line's baseline under its line box's top, pt
  const T0 = head_bl - bt;                                 // the table's top: the first row's baseline sits two units under the head's
  const cell = (st, v, i, style) => (i === 0 ? `<th scope="${st === 'label' ? 'col' : 'row'}"` : st === 'label' ? '<th scope="col"' : '<td') + ` class="rp-${st}${i ? ' rp-num-c' : ''}" style="width:${i ? fw : w - fw}pt;${style}">${tx(v)}` + (i === 0 || st === 'label' ? '</th>' : '</td>');
  let rows = `<thead><tr>${t.head.map((v, i) => cell('label', v, i, `height:33pt;padding-top:${r3(bt - bl_)}pt`)).join('')}</tr></thead><tbody>`;
  // PR-3 (chat 15b): each row as tall as its head's measured lines, so a row name that wraps ("Books and media") pushes the
  // rows under it and the total's rule down with it; each row's first baseline is checked
  let yb = head_bl + 2 * SYS.b;
  t.rows.forEach((r, j) => {
    const ln = LN(`rt.${j}`, 1);
    rows += `<tr>${r.map((v, i) => cell('table', v, i, `height:${r3(ln * SYS.b)}pt;padding-top:0`).replace(/^<th scope="row" class="/, `<th scope="row" data-k="rt.${j}" data-bl="${r3(yb)}" class="rp-cell `)).join('')}</tr>`;
    yb += ln * SYS.b;
  });
  if (t.total) rows += `<tr>${t.total.map((v, i) => cell('strong', v, i, 'height:33pt;padding-top:16.5pt')).join('')}</tr>`;
  const tot = head_bl + (rt_lines(t) + 3) * SYS.b;
  const rules = RULE(x, head_bl + 8.25, w, 1.5, '--oa-color-border-strong-on-newsprint') + (t.total ? RULE(x, tot - SYS.b, w, 0.75, '--oa-color-border-strong-on-newsprint') : '');
  // the baselines the build checks: the head's and the total's
  return `<table class="rp-tbl rp-tbl-1u" data-part="rail-table" style="left:${r3(x)}pt;top:${r3(T0)}pt;width:${r3(w)}pt">${rows}</tbody></table>`
    + `<div class="rp-grp" aria-hidden="true">${rules}</div>`;
}

// T13 Feature chart (new, page 7): one chart across twelve columns under a headline that states its finding, the anatomy in
// columns 1 to 8, notes in the rail
TEMPLATES['feature-chart'] = async (n, P, ctx) => {
  const x = X0(n);
  let h = head(n, P) + evidence(n, U(4));
  h += T('headxl', x, U(7), LIVE_W, lines_html(wd(n, 'headline', 'lines')), { tag: 'h2', attrs: 'data-part="headline"' });
  h += T('caption', x, U(12), SPAN(8), tx(wd(n, 'measure_line')), { k: 'measure_line', attrs: 'data-part="measure"' });
  h += T('body', x, U(14), SPAN(8), tx(wd(n, 'reading_guide')), { k: 'reading_guide', attrs: 'data-part="reading-guide"' });
  h += chart_chip(n, x, U(18));
  const d = P.chart ? await kit_chart(P.chart, 641, ctx.faults) : null;
  h += d ? place_chart(d, x, U(19), opt(n, 'chart_alt')) : chart_stand(P.chart, x, U(19), LIVE_W, U(34) - U(19), 'one day in hours, the data lead’s spec');
  h += T('caption', x, U(36), SPAN(8), tx(wd(n, 'notes')), { k: 'notes', attrs: 'data-part="notes"' });
  h += T('caption', x, U(40), SPAN(8), tx(wd(n, 'source_line')), { cls: 'rp-source', attrs: 'data-part="source"' });
  h += rail(n, ctx, U(12));
  return h + foot(n);
};

// T14 Reading key (page 9; hand-over 3 as redrawn at the first look): page 11's evidence block drawn again in the main field
// from page 11's own words (never typed), each part at its printed style but the title (H3); a numbered callout in column 9
// on each part's first baseline; each number's explanation run in, in the rail, on the same baseline; the four labels
// across the foot (CE-4, chat 15b). The parts sit on the specs' baselines and move down only where the part above runs longer (measured)
TEMPLATES['reading-key'] = async (n, P, ctx) => {
  const x = X0(n), mx = MAIN_X(n);
  let h = head(n, P);
  h += T('headline', x, U(7), SPAN(10), lines_html(wd(n, 'headline', 'lines')), { tag: 'h2', attrs: 'data-part="headline"' });
  h += T('intro', x, U(11), SPAN(10), tx(wd(n, 'intro')), { k: 'intro', attrs: 'data-part="intro"' });
  const ex = (words_all().order || []).find((o) => o.template === 'evidence');
  const E = ex ? PG(ex.n) || {} : {}, EN = ex ? ex.n : 11, EP = ex ? (words_all().order || []).find((o) => o.n === EN) || {} : {};
  const ev = (k) => (E[k] != null ? E[k] : `⟦A44.${EN}.${k}⟧`);
  const snap = (y) => Math.ceil(y / SYS.b - 1e-6) * SYS.b;
  const ul = (k, d, lh) => (LN(k, d) - 1) * lh;
  // the specs' first baselines: evidence 247.5, title 280.5, measure 330, reading guide 363, chart label 412.5, drawing from
  // 429, notes 577.5, source 610.5; the gaps between parts as page 11 sets them
  const B = [];
  B[0] = U(15);
  B[1] = Math.max(U(17), snap(B[0] + 33));
  B[2] = Math.max(U(20), snap(B[1] + ul('spec.1', 2, 22) + 27.5));
  B[3] = Math.max(U(22), snap(B[2] + ul('spec.2', 2, 13.75) + 19.25));
  B[4] = Math.max(U(25), snap(B[3] + ul('spec.3', 2, 16.5) + 33));
  const top6 = B[4] + SYS.b;
  // the data lead's fit (Chart fits, 02:34 UTC): S101 at 480 kit px draws page 11's own arrangement, 377.1 pt wide and 95.9
  // pt tall, so it ends by 524.9; at 422 it draws its phone arrangement, 130.4 pt, past the slot
  const d = await kit_chart('S101', 480, ctx.faults);
  const h6 = d ? d.h * K_PRINT : 115.5;
  if (d && h6 > 115.5 + 0.01) ctx.faults.push(`page ${n}: S101 at 480 kit px stands ${r3(h6)} pt, past the specimen's 115.5 pt from 429 to 544.5`);
  B[6] = Math.max(U(35), snap(top6 + h6 + 33));
  B[7] = Math.max(U(37), snap(B[6] + ul('spec.6', 2, 13.75) + 19.25));
  const hl = ev('headline');
  let sp = `<div class="rp-grp" data-part="specimen">`;
  sp += `<p class="rp-t rp-ev rp-caption" data-bl="${B[0]}" style="left:${mx}pt;top:${top_px('caption', B[0])}px;width:${MAIN_W}pt"><span class="rp-evchip rp-label">${tx(ev('evidence_label'))}</span><span class="rp-caption rp-evgrade">${tx(ev('grade_line'))}</span></p>`;
  sp += T('h3', mx, B[1], MAIN_W, lines_html(Array.isArray(hl) ? hl : [hl]), { tag: 'p', cls: 'rp-spec-title', k: 'spec.1' });
  sp += T('caption', mx, B[2], MAIN_W, tx(ev('measure_line')), { k: 'spec.2' });
  // the specimen's reading guide is page 9's own (`specimen_reading_guide`, the editor's, 02:49 UTC): page 11's names the
  // spread's lanes, which the specimen does not draw
  sp += T('body', mx, B[3], MAIN_W, tx(opt(n, 'specimen_reading_guide') || ev('reading_guide')), { k: 'spec.3' });
  sp += `<p class="rp-t rp-caption rp-chartchip" data-bl="${B[4]}" style="left:${mx}pt;top:${top_px('caption', B[4])}px">${chip(ev('chart_label'), 'rp-chip rp-chip-alone')}</p>`;
  sp += d ? place_chart(d, mx, top6, E.chart_alt || null) : chart_stand('S101', mx, top6, MAIN_W, 115.5, 'the budget’s bars at 480 kit px');
  sp += T('caption', mx, B[6], MAIN_W, tx(ev('notes')), { k: 'spec.6' });
  sp += T('caption', mx, B[7], MAIN_W, tx(ev('source_line')), { cls: 'rp-source', k: 'spec.7' });
  h += sp + `</div>`;
  // the explanations: the editor's eight parts, each on its callout's baseline (part 6 on the drawing's first unit, or the
  // first unit under the entry above it); invented_pointer joins part 5's explanation on a line of its own
  // callout 6 level with the bars it names (addendum 7.4): on the centre of the lowest bar whose value label ends inside the
  // main field (read from the kit's drawing: each bar's rect and its value label), so its circle and leader touch no mark;
  // its baseline on the fine grid
  let bar6 = null;
  if (d && d.svg) {
    const sv = d.svg, k_ = K_PRINT, fr = sv.search(/<rect\b[^>]*data-field="value"/);
    const tr = fr > 0 ? [...sv.slice(0, fr).matchAll(/translate\(\s*([-\d.]+)[ ,]+([-\d.]+)\s*\)/g)].pop() : null;
    const ox = tr ? +tr[1] : 0, oy = tr ? +tr[2] : 0;
    const bars = [...sv.matchAll(/<rect\b[^>]*\sy="([-\d.]+)"[^>]*\sheight="([-\d.]+)"[^>]*data-field="value"[^>]*>(?:\s*<text\b[^>]*\sx="([-\d.]+)"[^>]*font-size="([\d.]+)"[^>]*>([^<]*)<\/text>)?/g)];
    for (const m of bars) {
      const lab_end = m[3] != null ? mx + (ox + +m[3] + m[5].length * 0.58 * +m[4]) * k_ : mx;
      if (lab_end <= mx + MAIN_W) bar6 = Math.round((top6 + (oy + +m[1] + +m[2] / 2) * k_ + 3.5) / 2.75) * 2.75;
    }
  }
  const parts = opt(n, 'parts') || [];
  const ptr = opt(n, 'invented_pointer');
  let next = 0, rh = `<aside class="rp-grp rp-rail" data-part="rail">`, calls = `<div class="rp-grp" data-part="callouts" aria-hidden="true">`;
  parts.slice(0, 8).forEach((pt, i) => {
    // part 6's callout: on the drawing's first unit, or, where the drawing runs into column 9 (wider than the main field), on
    // the first unit under the drawing's foot, so the circle never sits on the drawing
    const wide = d && d.w * K_PRINT > MAIN_W + 0.5;
    const want = i === 5 ? (wide ? (bar6 != null ? bar6 : snap(top6 + h6 + SYS.b)) : top6 + SYS.b) : B[i];
    const bl = Math.max(want, next);
    if (i !== 5 && bl > want + 0.01 && CTX.pass > 1) ctx.faults.push(`page ${n}: part ${i + 1}'s explanation falls to ${r3(bl)} pt, off its callout on ${r3(want)}: the entry above it runs ${LN(`parts.${i - 1}`, 2)} lines`);
    if (i === 5 && !wide && bl > top6 + h6 - 3.5 && CTX.pass > 1) ctx.faults.push(`page ${n}: part 6's explanation falls to ${r3(bl)} pt, under the drawing's foot at ${r3(top6 + h6)}`);
    const more = i === 4 && ptr ? `<br>${tx(ptr)}` : '';
    // FE8-13 (Apply 3; Spec 15): the entry opens with its part's name, and the circled numeral in column 9 is the entry's
    // only number. The numeral is the entry's first child in the markup, drawn where it stood (in its circle, Inter 600 10 pt
    // tabular, on the part's baseline), so a reader of the tags hears each number once, before its entry; the callouts group
    // keeps the circle and the leader alone, as decoration
    const cx = CX(n, 9) + SPAN(1) / 2, cy = bl - 3.5;
    // The fix turn (the accessibility lead's S4): a no-break space after the numeral, inside its span, in a box of no width,
    // so the tags read "1 Evidence line" and no pixel moves
    const num = `<span class="rp-t rp-railhead rp-callnum" data-bl="${r3(bl)}"${i === 5 && wide && bar6 != null ? ' data-over-marks' : ''} style="left:${r3(cx - 7 - RAIL_X(n))}pt;top:0;width:14pt">${i + 1}${NUMSP}</span>`;
    rh += T('caption', RAIL_X(n), bl, RAIL_W, `${num}<b class="rp-runin">${tx(pt.name || '')}</b> ${tx(pt.explain || '')}${more}`, { k: `parts.${i}`, cls: 'rp-railtext' });
    // page 9's own rule (hand-over 3, run-in heads): no entry meets the next, so the next stands one caption line and 5.5 pt
    // under this one's last line (callouts 33 pt apart hold two-line entries), not the rail's empty unit of hand-over 2.1
    next = snap(bl + 13.75 * (LN(`parts.${i}`, 2) - 1) + 19.25);
    // the callout: a 14 pt circle with a 0.75 pt Charcoal keyline in column 9, centred on the baseline less 3.5 pt; the
    // number in Inter 600 10 pt tabular on the part's baseline; a 0.75 pt Stone hairline to it from 6 pt clear of the main
    // field's edge, so it never meets a line that runs to the edge (addendum 7.4)
    calls += RULE(mx + MAIN_W + 6, cy, cx - 7 - (mx + MAIN_W + 6), 0.75, '--oa-color-border-hairline-on-newsprint')
      + `<i class="rp-callout" style="left:${r3(cx - 7)}pt;top:${r3(cy - 7)}pt"></i>`;
  });
  if (parts.length && next - 19.25 > U(42) + 0.01 && CTX.pass > 1) ctx.faults.push(`page ${n}: the explanations run past 693`);
  if (LN('intro', 2) > 2 && CTX.pass > 1) ctx.faults.push(`page ${n}: the intro sets in ${LN('intro', 2)} lines, over 2 (the specimen's evidence line sits on 247.5)`);
  if (LN('spec.3', 2) > 2 && CTX.pass > 1) ctx.faults.push(`page ${n}: the specimen's reading guide sets in ${LN('spec.3', 2)} lines at the main field's 332 pt, over the specimen's 2 (363 and 379.5); the parts under it move down a unit`);
  if (parts.length !== 8) ctx.faults.push(`page ${n}: the editor's parts hold ${parts.length} entries; the specimen numbers 8`);
  h += calls + `</div>` + rh + `</aside>`;
  // the four labels (full band) on 660, the specimen's own among them (CE-4, chat 15b: the main session's ruling, so the key
  // that teaches labels glosses Illustration too): each chip in its evidence style in columns 1, 4, 7 and 10, three columns
  // wide, its gloss in caption on 676.5, at most 2 lines
  const labels = opt(n, 'labels') || [];
  if (labels.length !== 4) ctx.faults.push(`page ${n}: the labels band holds ${labels.length} labels; it draws 4`);
  h += `<div class="rp-grp" data-part="labels">` + labels.slice(0, 4).map((L, i) => {
    const lx = CX(n, 1 + 3 * i);
    if (LN(`labels.${i}`, 1) > 2 && CTX.pass > 1) ctx.faults.push(`page ${n}: ${L.label}'s gloss sets in ${LN(`labels.${i}`, 1)} lines at ${SPAN(3)} pt, over 2`);
    return `<p class="rp-t rp-caption rp-ev" data-bl="${U(40)}" style="left:${lx}pt;top:${top_px('caption', U(40))}px;width:${SPAN(3)}pt"><span class="rp-evchip rp-label">${tx(L.label)}</span></p>`
      + T('caption', lx, U(41), SPAN(3), tx(L.gloss || ''), { k: `labels.${i}` });
  }).join('') + `</div>`;
  return h + foot(n);
};

// ------------------------------------------------------------------------------------------------- hand-over 4: pages 10 to 19
// R06, full-page form (page 10): the evidence line ending with the "Illustrative data" chip, the kit's route in its four
// lanes across twelve columns, the source line on 693; no headline (page 11's is the spread's), no rail. Chat 15c (DD15b-1,
// the twenty-page specs' page 10 row "(chat 15b, CR-S13)"): the evidence line on 82.5 (unit 5), two units under the kicker,
// and the drawing from 99 (unit 6), now that S100 stands 575.9 pt (733 kit px at 641); it must end by 676.5 (577.5 pt).
// A page whose words carry a headline keeps chat 15a's one-page form
const sysmap_one = TEMPLATES['system-map'];
TEMPLATES['system-map'] = async (n, P, ctx) => {
  if (opt(n, 'headline')) return sysmap_one(n, P, ctx);
  const x = X0(n);
  let h = head(n, P) + evidence(n, U(5), x, LIVE_W, chip(wd(n, 'chart_label'), 'rp-chip rp-chip-data'));
  const d = P.chart ? await kit_chart(P.chart, 641, ctx.faults) : null;
  // B24 (Apply 3; FE8-01, the design director's Spec 1, the data lead's Contract 1): the drawing stands under its own title
  // and reading guide, each read from the chart's spec at build, so the page types no word of them. The title in H3 on unit
  // 7 (115.5, level with page 11's headline), the guide in the caption style on unit 8, each one line; the drawing from
  // 140.25, half a unit under the guide's baseline, and ending by unit 41, 536.25 pt of room. This is Spec 1's fallback,
  // which the data lead's Ruling 4 takes: S100's row gap is 10 kit px, not 6, since one key sets its one-column drawing too,
  // and the drawing then stands 535.9 pt. A spec with no reading guide keeps the form of chat 15b, from unit 6
  const titled = !!(d && d.spec.title && d.spec.reading_guide);
  const ctop = titled ? U(8.5) : U(6);
  if (titled) {
    h += T('h3', x, U(7), LIVE_W, tx(d.spec.title), { tag: 'h2', k: 'chart_title', attrs: 'data-part="chart-title"' });
    h += T('caption', x, U(8), LIVE_W, tx(d.spec.reading_guide), { k: 'reading_guide', attrs: 'data-part="reading-guide"' });
    if (CTX.pass > 1) for (const [k, what] of [['chart_title', 'title'], ['reading_guide', 'reading guide']]) {
      if (LN(k, 1) > 1) ctx.faults.push(`page ${n}: ${P.chart}'s ${what} sets in ${LN(k, 1)} lines on the live width; the page holds one (B24)`);
    }
  }
  if (d && d.h * K_PRINT > U(41) - ctop + 0.01) ctx.faults.push(`page ${n}: ${P.chart} stands ${r3(d.h * K_PRINT)} pt at 641 kit px, past the ${r3(U(41) - ctop)} pt from ${ctop} to 676.5 (DD15b-1)`);
  h += d ? place_chart(d, x, ctop, opt(n, 'chart_alt')) : chart_stand(P.chart, x, ctop, LIVE_W, U(41) - ctop, 'the route in its four lanes');
  h += T('caption', x, U(42), LIVE_W, tx(wd(n, 'source_line')), { cls: 'rp-source', attrs: 'data-part="source"' });
  return h + foot(n);
};

// R07 raised (page 11): the spread's headline, its reading guide and the measure line; the bars across twelve columns; then
// a rail band: notes, the source line and the aside in columns 1 to 8, the table and its definition in the rail
TEMPLATES.evidence = async (n, P, ctx) => {
  const x = X0(n);
  // CR-S13 (chat 15b): the evidence line leaves the head for the chart label's row, ending in the "Illustrative data" chip as
  // page 10's does, 16.5 pt over the drawing (Rule 13.8); the head holds the kicker and the headline alone
  let h = head(n, P);
  const hl = wd(n, 'headline', 'lines'), d2 = hl.length < 3 ? -U(2) : 0;
  h += T('headline', x, U(7), SPAN(10), lines_html(hl), { tag: 'h2', attrs: 'data-part="headline"' });
  // Rule 14.2's order (the data lead's R-a): the measure line, then the reading guide under it
  const ml = LN('measure_line', 2);
  h += T('caption', x, U(13) + d2, SPAN(8), tx(wd(n, 'measure_line')), { k: 'measure_line', attrs: 'data-part="measure"' });
  h += T('body', x, Math.ceil((U(13) + d2 + (ml - 1) * 13.75 + U(2)) / SYS.b - 1e-6) * SYS.b, SPAN(8), tx(wd(n, 'reading_guide')), { k: 'reading_guide', attrs: 'data-part="reading-guide"' });
  h += evidence(n, U(20) + d2, x, LIVE_W, chip(wd(n, 'chart_label'), 'rp-chip rp-chip-data'));
  const d = P.chart ? await kit_chart(P.chart, 641, ctx.faults) : null;
  h += d ? place_chart(d, x, U(21) + d2, opt(n, 'chart_alt')) : chart_stand(P.chart, x, U(21) + d2, LIVE_W, 96, 'the budget’s bars');
  h += T('caption', x, U(29), MAIN_W, tx(wd(n, 'notes')), { k: 'notes', attrs: 'data-part="notes"' });
  h += T('caption', x, U(31), MAIN_W, tx(wd(n, 'source_line')), { cls: 'rp-source', attrs: 'data-part="source"' });
  const aside = opt(n, 'aside');
  if (aside) h += `<div class="rp-grp" data-part="aside">` + T('h4', x, U(34), MAIN_W, tx(aside.head), { tag: 'h3' }) + T('body', x, U(35), MAIN_W, tx(aside.text), { k: 'aside' }) + `</div>`;
  const t = opt(n, 'table');
  let floor = U(29);
  // the design director's ruling (chat 15b, ER15b-1): the rail holds the table and one definition under it, from 610.5, at
  // most five lines; a second entry is a fault
  const rl = opt(n, 'rail') || [];
  if (rl.length > 1) ctx.faults.push(`page ${n}: the rail holds ${rl.length} entries; under the table it holds one`);
  if (rl.length && LN('rail.0', 1) > 5 && CTX.pass > 1) ctx.faults.push(`page ${n}: the rail's definition sets in ${LN('rail.0', 1)} lines, over 5`);
  if (t && t.head) {
    data_check(n, 'the table\'s figures', [...t.rows.map((r) => r[1]), t.total ? t.total[1] : null].filter((v) => v != null), 'allocation', 'value', ctx);
    h += rail_table(n, U(29), t); floor = U(29) + (rt_lines(t) + 3) * SYS.b + U(2);
  }
  h += rail(n, ctx, floor, floor);
  return h + foot(n);
};

// R08 raised (page 12): the head and intro; the chart label; the two card names and their counts at Figure XXL; the notes
// under the counts; the kit's comparison cards (S103) from 528; the source line on 693
TEMPLATES.comparison = async (n, P, ctx) => {
  const x = X0(n);
  let h = head(n, P);
  h += T('headline', x, U(7), SPAN(10), lines_html(wd(n, 'headline', 'lines')), { tag: 'h2', attrs: 'data-part="headline"' });
  h += T('intro', x, U(11), SPAN(10), tx(wd(n, 'intro')), { k: 'intro', attrs: 'data-part="intro"' });
  // CR-S2 (chat 15b): the evidence line on the chart label's row, 247.5, level with page 13's, ending in the chart label.
  // FE4-07 (Apply 3; Spec 15): under a third intro line it stands on the first unit 33 pt or more under that line (264)
  const il12 = LN('intro', 2), cl12 = Math.max(U(15), Math.ceil((U(11) + (il12 - 1) * 22 + 33) / SYS.b - 1e-6) * SYS.b);
  h += evidence(n, cl12, x, LIVE_W, chip(wd(n, 'chart_label'), 'rp-chip rp-chip-data'));
  const cards = wd(n, 'cards', 'list'), counts = opt(n, 'counts') || [];
  data_check(n, 'the counts', counts.map((c) => c.figure), 'routes', 'value', ctx);
  // the main session's call (02:34 UTC, on the data lead's Chart fits): each card's note one unit under its count, on 478.5,
  // and the cards from 495, so S103's cards (182.3 pt at 641 kit px) end by 677.3. The count words, where the editor sets
  // them, stand beside the figure at its foot, 24 pt after its measured ink, their last line on the figure's baseline (the
  // spread's own figure-caption form, pages 6 and 7), so nothing under the counts moves
  h += `<div class="rp-grp" data-part="counts">` + [0, 1].map((i) => {
    const cx = CX(n, 1 + 6 * i), c = cards[i] || {}, k = counts[i] || {};
    const note = ((c.fields || []).find((f) => f.note) || {}).note;
    const ink_r = CTX.inks && CTX.inks[`count.${i}`] ? CTX.inks[`count.${i}`].r : cx + String(k.figure || '').length * 0.6 * 198;
    const wx = ink_r + 24, ww = cx + SPAN(6) - wx, wl = LN(`count_words.${i}`, 1);
    if (k.words && ww < 60 && CTX.pass > 1) ctx.faults.push(`page ${n}: count ${i + 1}'s words have ${r3(ww)} pt beside the figure`);
    if (note && LN(`note.${i}`, 1) > 1 && CTX.pass > 1) ctx.faults.push(`page ${n}: card ${i + 1}'s note sets in ${LN(`note.${i}`, 1)} lines, over 1 (the cards start on 495)`);
    // the cards print their own names, so the counts carry no head of their own (addendum 7.4)
    return T('figxxl', cx - SB * 198, U(28), SPAN(6) + SB * 198, tx(k.figure || ''), { cls: 'rp-fig', k: `count.${i}` })
      + (k.words ? T('caption', wx, U(28) - (wl - 1) * 13.75, ww, tx(k.words), { k: `count_words.${i}` }) : '')
      + (note ? T('caption', cx, U(29), SPAN(6), tx(note), { k: `note.${i}` }) : '');
  }).join('') + `</div>`;
  const d = P.chart ? await kit_chart(P.chart, 641, ctx.faults) : null;
  // CD-S5 (chat 15b): the count words over each card name it ("steps on the earlier route"), so the cards drop their own
  // names, which repeated them; each card's list follows its name in the reading order
  if (d && d.card) d.svg = d.svg.replace(/<p\b[^>]*class="oac-h-name"[^>]*>[\s\S]*?<\/p>/g, '');
  h += d ? place_chart(d, x, U(30), opt(n, 'chart_alt')) : chart_stand(P.chart, x, U(30), LIVE_W, U(41) - U(30), 'the two routes, the kit’s comparison cards');
  h += T('caption', x, U(42), LIVE_W, tx(wd(n, 'source_line')), { cls: 'rp-source', attrs: 'data-part="source"' });
  return h + foot(n);
};

// T15 Timeline (page 13): the head and evidence line; Headline XL; the intro; the chart label and the kit's timeline across
// twelve columns; then notes and the source line in columns 1 to 8 with the rail beside them. A three-line headline moves
// what follows it down three units
TEMPLATES.timeline = async (n, P, ctx) => {
  const x = X0(n);
  // CR-S3 and CR-S13 (chat 15b): page 12's head, so the figure spread's heads, intros and evidence lines share their
  // baselines: Headline 32/33 on 115.5 and 148.5, the intro on 181.5 and 203.5, the evidence line (ending in the chart label)
  // 44 pt under the intro on 247.5 and 16.5 pt over the drawing; a third headline line moves what follows down a line (33)
  let h = head(n, P);
  const hl = wd(n, 'headline', 'lines'), dd = Math.max(0, hl.length - 2) * U(2);
  const snap = (y) => Math.ceil(y / SYS.b - 1e-6) * SYS.b;
  h += T('headline', x, U(7), SPAN(10), lines_html(hl), { tag: 'h2', attrs: 'data-part="headline"' });
  h += T('intro', x, U(11) + dd, SPAN(10), tx(wd(n, 'intro')), { k: 'intro', attrs: 'data-part="intro"' });
  const il = LN('intro', 2), cl = Math.max(U(15) + dd, snap(U(11) + dd + (il - 1) * 22 + 44));
  h += evidence(n, cl, x, LIVE_W, chip(wd(n, 'chart_label'), 'rp-chip rp-chip-data'));
  const d = P.chart ? await kit_chart(P.chart, 641, ctx.faults) : null;
  h += d ? place_chart(d, x, cl + SYS.b, opt(n, 'chart_alt')) : chart_stand(P.chart, x, cl + SYS.b, LIVE_W, U(33) - cl - SYS.b, 'the decision in time');
  // B24 (Apply 3; FE8-04, FE5-15, the design director's Spec 3, the data lead's Contract 2, the accessibility lead's R6): where
  // the chart's spec says its events are listed (labels.listed), the page sets them under the axis as a numbered list in
  // time order. Two columns of three across the eight text columns, column B 172 pt from column A; each row's number in a
  // 12 pt box in the rail head's style, then from 14 pt in, 146 pt wide, its date in full in Inter 600 with a full stop and
  // its words in the caption style, three lines at most. The rows, their order, their dates and their words are the chart's
  // own: the data file's rows the spec's `where` selects, sorted as the spec sorts them, each row's number its place in that
  // order (the form numbers the discs the same way) and its words the spec's label field, as stored. One list for a reader:
  // the number typed once in each item, and the list's own numbers off
  let list_end = 0;
  if (d && d.spec.labels && d.spec.labels.listed === true) {
    const wh = d.spec.where || {}, enc = d.spec.encode || {}, not = (wh.id && wh.id.not) || [];
    const sorts = d.spec.sort || [{ field: 'key', order: 'asc' }];
    const cmp = (a, b) => { for (const s_ of sorts) { const u = a[s_.field], v = b[s_.field]; const c = /^-?\d+(\.\d+)?$/.test(u) && /^-?\d+(\.\d+)?$/.test(v) ? +u - +v : String(u).localeCompare(String(v)); if (c) return s_.order === 'desc' ? -c : c; } return 0; };
    const evs = data_rows(wh.part).filter((r) => (!wh.kind || r.kind === wh.kind) && !not.includes(r.id)).sort(cmp);
    const l0 = snap(cl + SYS.b + d.h * K_PRINT + 22), pitch = U(3), per = Math.ceil(evs.length / 2);
    if (evs.length !== 6) ctx.faults.push(`page ${n}: ${P.chart} lists ${evs.length} events; the page sets six, three to a column (B24)`);
    h += `<ol class="rp-tlist" role="list" data-part="timeline-list">` + evs.map((r, i) => {
      const m = String(r[enc.date || 'date']).match(/^(\d{4})-(\d{2})-(\d{2})$/);
      if (!m) ctx.faults.push(`page ${n}: the list's row ${i + 1} (${r.id}) holds no date the page can print`);
      const date = m ? `${MONTHS[+m[2] - 1]} ${+m[3]}, ${m[1]}.` : '';
      const cx = x + (i < per ? 0 : 172), bl = l0 + (i % per) * pitch, ll = LN(`timeline.${i}`, 2);
      if (ll > 3 && CTX.pass > 1) ctx.faults.push(`page ${n}: the list's row ${i + 1} sets in ${ll} lines, over 3 (B24)`);
      list_end = Math.max(list_end, bl + (ll - 1) * 13.75);
      return `<li>` + T('railhead', cx, bl, 12, String(i + 1) + NUMSP, { tag: 'span', cls: 'rp-tab' })
        + T('caption', cx + 14, bl, 146, `<b class="rp-tdate">${tx(date)}</b> ${tx(r[enc.label || 'short'])}`, { tag: 'span', k: `timeline.${i}` }) + `</li>`;
    }).join('') + `</ol>`;
  }
  // the notes on the first unit 33 pt or more under the drawing's foot (561 on S110 as built), the source line 49.5 pt under;
  // under a list, on the first unit 33 pt or more under the list's lowest line
  const nb = list_end ? snap(list_end + 33) : Math.max(U(34), d ? snap(cl + SYS.b + d.h * K_PRINT + 33) : U(34));
  if (nb > U(35) && CTX.pass > 1) ctx.faults.push(`page ${n}: the timeline ends at ${r3(cl + SYS.b + (d ? d.h * K_PRINT : 0))} pt, so the notes start on ${nb}, under the specs' 561 and crowding the foot`);
  h += T('caption', x, nb, MAIN_W, tx(wd(n, 'notes')), { k: 'notes', attrs: 'data-part="notes"' });
  h += T('caption', x, nb + U(3), MAIN_W, tx(wd(n, 'source_line')), { cls: 'rp-source', attrs: 'data-part="source"' });
  h += rail(n, ctx, nb, nb);
  return h + foot(n);
};

// R10 raised, no-card form (page 15): Headline XL; four moves in the main field, each led by its numeral at Figure M in
// column 1, the head and text in columns 2 to 8; the hinge divider after the second; the rail's cross-references beside them
const AMPB24 = 'work/build/assets/identity/ampersand/20261028_Amp-B-24px-Master.svg';   // viewBox 0 0 21 24
TEMPLATES.action = async (n, P, ctx) => {
  const x = X0(n), mx = MAIN_X(n), tx0 = mx + 43, tw = MAIN_W - 43;
  let h = head(n, P);
  h += T('headxl', x, U(7), LIVE_W, lines_html(wd(n, 'headline', 'lines')), { tag: 'h2', attrs: 'data-part="headline"' });
  const moves = wd(n, 'moves', 'list'), after = opt(n, 'hinge_after_move') || 2;
  const HEADS = [U(14), U(20), U(28), U(34)];
  h += `<div class="rp-grp" data-part="moves">` + moves.slice(0, 4).map((m, i) => {
    const hb = HEADS[i] != null ? HEADS[i] : U(34) + (i - 3) * U(6);
    return T('figm', mx - SB * 48, hb + 24.75, 43, tx(m.numeral || String(i + 1)), { cls: 'rp-fig', attrs: 'aria-hidden="true"' })
      + T('h4', tx0, hb, tw, tx(m.head), { tag: 'h3', k: `moves.${i}.head` })
      + T('body', tx0, hb + SYS.b, tw, tx(m.text), { k: `moves.${i}` });
  }).join('') + `</div>`;
  // Rule 04.4's hinge divider: B's 24 px master at 18 pt on a 0.75 pt Charcoal line across the main field, 9 pt clear each side
  const ly = U(26), bw = 18 * 21 / 24, bx = mx + MAIN_W / 2 - bw / 2;
  h += `<div class="rp-grp" data-part="hinge" aria-hidden="true">` + RULE(mx, ly, bx - 9 - mx, 0.75, '--oa-color-identity-hinge-divider-on-newsprint')
    + RULE(bx + bw + 9, ly, mx + MAIN_W - (bx + bw + 9), 0.75, '--oa-color-identity-hinge-divider-on-newsprint')
    + mk(AMPB24, bx, ly - 9, bw, 18, { cls: 'rp-hinge', part: 'hinge-b' }) + `</div>`;
  if (after !== 2) ctx.faults.push(`page ${n}: the hinge divider after move ${after}; the template draws it after move 2`);
  h += rail(n, ctx, U(14), U(14));
  return h + foot(n);
};

// T16 The ask (page 16): Headline XL; the one ask card (keyline round it, the wordless red band one unit tall with its
// Charcoal foot rule, 12 pt padding): the day at Figure XXL, the date and time at Headline, the place, the step; under the
// card two parts side by side, what to bring and how public comment runs
TEMPLATES.ask = async (n, P, ctx) => {
  // the date column from column 7 (the creative director's change 9: "Tuesday / November 2026 / 7 p.m." beside the day)
  const x = X0(n), ix = x + 12, iw = LIVE_W - 24, rx = CX(n, 7);
  let h = head(n, P);
  h += T('headxl', x, U(7), LIVE_W, lines_html(wd(n, 'headline', 'lines')), { tag: 'h2', attrs: 'data-part="headline"' });
  const M = opt(n, 'meeting') || {};
  const full = M.date || `⟦A44.${n}.meeting.date⟧`;
  const day = M.day || (String(full).match(/\b(\d{1,2}),/) || [, ''])[1];
  const step_l = LN('step', 2), card_foot = U(29) + (step_l - 1) * 22 + 0.24 * 20 + 12;
  h += `<div class="rp-grp rp-card" data-part="card">`
    + `<i class="rp-cardbox" aria-hidden="true" style="left:${x}pt;top:${U(13)}pt;width:${LIVE_W}pt;height:${r3(card_foot - U(13))}pt"></i>`
    + `<i class="rp-band" aria-hidden="true" data-red="working" data-red-job="the step a reader can take now" style="left:${x + 0.75}pt;top:${U(13) + 0.75}pt;width:${LIVE_W - 1.5}pt;height:${SYS.b - 0.75}pt"></i>`
    + RULE(x, U(14), LIVE_W, 0.75, '--oa-color-border-strong-on-newsprint')
    + (M.name ? T('label', ix, U(16), iw, tx(M.name), { attrs: 'data-part="meeting-name"' }) : '')
    // the day and the date lines read once, as the editor's full date (the creative director's change 9): one picture named
    // by it, so the reading PDF tags it a Figure with that /Alt and the words block prints it once
    + `<div class="rp-grp" role="img" aria-label="${esc(full)}" data-part="date-block">`
    + (day ? T('figxxl', ix - SB * 198, U(27), rx - ix, tx(day), { cls: 'rp-fig', attrs: 'aria-hidden="true" data-part="day"' }) : '')
    // B24 (Apply 3; FE8-19, Spec 5): the date lines at -0.032 em, so "November 2026" ends 12.4 pt inside the keyline's
    // outer edge, the mirror of the step's text at the left. A date set as a figure, so it keeps out of any word spacing
    + T('headline', rx, U(19), x + LIVE_W - 12 - rx, lines_html(M.date_lines || [full]), { tag: 'p', cls: 'rp-tab', style: 'letter-spacing:-0.032em', attrs: 'data-part="date"' }) + `</div>`
    + T('intro', rx, U(25), x + LIVE_W - 12 - rx, tx(M.place || wd(n, 'meeting.place')), { k: 'place', attrs: 'data-part="place"' })
    + T('h3', ix, U(29), iw, tx(M.step || wd(n, 'meeting.step')), { tag: 'p', k: 'step', attrs: 'data-part="step"' })
    + `</div>`;
  // two parts under the card: what to bring (a list in the 12 pt hang) and how public comment runs
  const bring = opt(n, 'bring') || {}, how = opt(n, 'comment') || opt(n, 'how') || {};
  h += `<div class="rp-grp" data-part="parts">`
    + T('h4', x, U(34), SPAN(6), tx(bring.head || wd(n, 'bring.head')), { tag: 'h3' })
    + `<ul class="rp-t rp-body rp-list" data-k="bring" data-bl="${U(35)}" style="left:${x}pt;top:${top_px('body', U(35))}px;width:${SPAN(6)}pt">${(bring.items || []).map((it) => `<li>${tx(it)}</li>`).join('')}</ul>`
    + T('h4', CX(n, 7), U(34), SPAN(6), tx(how.head || wd(n, 'comment.head')), { tag: 'h3' })
    + T('body', CX(n, 7), U(35), SPAN(6), tx(how.text || wd(n, 'comment.text')), { k: 'how' }) + `</div>`;
  // B25 (Apply 3; Spec 8): each of the two parts holds eight lines, the last on 693; a ninth stands in the foot zone
  if (CTX.pass > 1) for (const [k, what] of [['bring', 'the list under the card'], ['how', 'the text beside it']]) {
    if (LN(k, 1) > 8) ctx.faults.push(`page ${n}: ${what} sets in ${LN(k, 1)} lines, over 8 (its ninth falls in the foot zone)`);
  }
  return h + foot(n);
};

// T17 Follow-through (page 17; re-set at the first look): what the count leaves open (head 264, text from 280.5, at most
// 3 lines); when we report (head 346.5; the follow-up's day at Figure XL on 445.5, level with page 16's "10", its ink on the
// column's edge, and its month in Headline 24 pt after the day's ink; the text from 478.5, at most 2 lines); what we will
// check (head 528, items on 561, 610.5 and 660, each a 9 pt keyline box and the text in a 21 pt hang); the rail beside them.
// The day and month come from the data file's follow-up date (DV15-10: the timeline's last dated step) and read once, as
// the date in full
const MONTHS = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December'];
function follow_up() {
  const steps = data_rows('timeline').filter((r) => r.kind === 'step' && /^\d{4}-\d{2}-\d{2}$/.test(r.date)).sort((a, b) => a.date.localeCompare(b.date));
  const last = steps[steps.length - 1];
  if (!last) return null;
  const [y, m, d] = last.date.split('-').map(Number);
  return { day: String(d), month: `${MONTHS[m - 1]} ${y}`, full: `${MONTHS[m - 1]} ${d}, ${y}`, date: last.date };
}
TEMPLATES['follow-through'] = async (n, P, ctx) => {
  const x = X0(n), mx = MAIN_X(n);
  let h = head(n, P);
  h += T('headxl', x, U(7), LIVE_W, lines_html(wd(n, 'headline', 'lines')), { tag: 'h2', attrs: 'data-part="headline"' });
  h += T('intro', x, U(12), SPAN(10), tx(wd(n, 'intro')), { k: 'intro', attrs: 'data-part="intro"' });
  h += `<div class="rp-grp" data-part="open">` + T('h4', mx, U(16), MAIN_W, tx(wd(n, 'open_head')), { tag: 'h3' })
    + T('body', mx, U(17), MAIN_W, tx(wd(n, 'open_text')), { k: 'open_text' }) + `</div>`;
  if (LN('open_text', 3) > 3 && CTX.pass > 1) ctx.faults.push(`page ${n}: open_text sets in ${LN('open_text', 3)} lines, over 3 (the report head sits on 346.5)`);
  const F = follow_up();
  const rt = wd(n, 'report_text');
  if (!F) ctx.faults.push(`page ${n}: the data file holds no dated follow-up step (DV15-10)`);
  else if (!String(rt).includes(F.full)) ctx.faults.push(`page ${n}: report_text does not name the data file's follow-up date, ${F.full}`);
  const day = F ? F.day : `⟦A44.${n}.report_day⟧`, month = F ? F.month : `⟦A44.${n}.report_month⟧`;
  const ink_r = CTX.inks && CTX.inks.report_day ? CTX.inks.report_day.r : mx + day.length * 0.6 * 99;
  h += `<div class="rp-grp" data-part="report">` + T('h4', mx, U(21), MAIN_W, tx(wd(n, 'report_head')), { tag: 'h3' })
    + `<div class="rp-grp" role="img" aria-label="${esc(F ? F.full : month)}" data-part="date-block">`
    + T('figxl', mx - SB * 99, U(27), SPAN(3) + SB * 99, tx(day), { cls: 'rp-fig', k: 'report_day', attrs: 'aria-hidden="true" data-part="day"' })
    + T('headline', ink_r + 24, U(27), mx + MAIN_W - (ink_r + 24), tx(month), { tag: 'p', cls: 'rp-tab', style: 'white-space:nowrap', attrs: 'aria-hidden="true" data-part="month"' }) + `</div>`
    + T('body', mx, U(29), MAIN_W, tx(rt), { k: 'report_text' }) + `</div>`;
  // B25 (Apply 3; Spec 8): the text may take four lines; the check head hangs from it, two units under its last line and
  // never over 528; each check starts two units under the last line of the one above (the fixed pitch of three units goes);
  // no check's last line falls under 693
  const rl = LN('report_text', 2);
  if (rl > 4 && CTX.pass > 1) ctx.faults.push(`page ${n}: report_text sets in ${rl} lines, over 4`);
  const chk = Math.max(U(32), U(29) + (rl - 1) * SYS.b + U(2));
  const items = opt(n, 'checks') || [];
  if (items.length < 2 || items.length > 3) ctx.faults.push(`page ${n}: the checks hold ${items.length} items; the template draws 2 or 3`);
  let cbl = chk + U(2);
  h += `<div class="rp-grp" data-part="checklist">` + T('h4', mx, chk, MAIN_W, tx(wd(n, 'check_head')), { tag: 'h3' })
    + `<ul class="rp-checks">` + items.slice(0, 3).map((it, i) => {
      const bl = cbl, il = LN(`checks.${i}`, 1), last = bl + (il - 1) * SYS.b;
      cbl = last + U(2);
      if (last > U(42) + 0.01 && CTX.pass > 1) ctx.faults.push(`page ${n}: check ${i + 1} ends on ${r3(last)} pt, under 693`);
      return `<li>` + `<i class="rp-box" aria-hidden="true" style="left:${mx}pt;top:${r3(bl - 9)}pt"></i>` + T('body', mx + 21, bl, MAIN_W - 21, tx(it), { tag: 'span', k: `checks.${i}` }) + `</li>`;
    }).join('') + `</ul></div>`;
  h += rail(n, ctx, U(16), U(16));
  return h + foot(n);
};

// R11 raised (page 18): the sources table across twelve columns (records in Inter 600 in columns 1 to 3, sources in body in
// 4 to 12, each row's lines a unit apart, a Stone hairline 16.5 pt under each row's last line); method and what is invented
// in two halves from 528; no lockmark, no strip
TEMPLATES.sources = async (n, P, ctx) => {
  const x = X0(n), sx = CX(n, 4), sw = SPAN(9);
  let h = head(n, P, { no_lockmark: true });
  h += T('headline', x, U(7), SPAN(10), lines_html(wd(n, 'headline', 'lines')), { tag: 'h2', attrs: 'data-part="headline"' });
  const t = opt(n, 'table') || { head: [], rows: [] };
  // a real table on the grid: the head row 33 pt with its baseline on 181.5 over a 1.5 pt rule on 198; each row as tall as
  // its lines plus one unit, its first baseline one unit under its top, a Stone hairline at its foot (measured line counts)
  const pad = (st) => r3(SYS.b - blo(st) / PX);
  let y = U(13), rows = '', rules = RULE(x, U(12), LIVE_W, 1.5, '--oa-color-border-strong-on-newsprint');
  // ST-12 (chat 15b): where the words give a third column ("Read", the date each record was read), the sources take
  // columns 4 to 9 (246 pt) and the date columns 10 to 12 (117 pt), in body, tabular, on the row's first baseline
  const read = (t.head || []).length >= 3;
  // the specs' row (twenty-page specs, page 18): where the rows do not fit by 495, the sources set in caption, 10/13.75, and
  // the rows sit on the fine grid; the choice holds for the page's later passes (ctx.sticky), and making it sets the page once
  // more, so the page is never left in the form that overflows
  const cap = !!(ctx.sticky && ctx.sticky.src_caption), sst = cap ? 'caption' : 'body', slh = cap ? 13.75 : SYS.b;
  t.rows.forEach((r, i) => {
    const last = Math.max((LN(`src.${i}.r`, 1) - 1) * SYS.b, (LN(`src.${i}.s`, 1) - 1) * slh, read ? (LN(`src.${i}.d`, 1) - 1) * SYS.b : 0);
    const hgt = Math.ceil((last + 2 * SYS.b) / SYS.fine - 1e-6) * SYS.fine;
    if (read && LN(`src.${i}.d`, 1) > 1 && CTX.pass > 1) ctx.faults.push(`page ${n}: row ${i + 1}'s date sets in ${LN(`src.${i}.d`, 1)} lines, over 1`);
    rows += `<tr><th scope="row" class="rp-cell rp-strong" data-k="src.${i}.r" data-bl="${r3(y)}" style="height:${r3(hgt)}pt;padding-top:${pad('strong')}pt">${tx(r[0])}</th>`
      + `<td class="rp-cell rp-${sst}" data-k="src.${i}.s" style="padding-top:${pad(sst)}pt${read ? ';padding-right:12pt' : ''}">${tx(r[1])}</td>`
      + (read ? `<td class="rp-cell rp-body" data-k="src.${i}.d" style="padding-top:${pad('body')}pt;font-variant-numeric:tabular-nums">${tx(r[2] || `⟦A44.${n}.table.rows.${i}.2⟧`)}</td>` : '') + `</tr>`;
    rules += RULE(x, y - SYS.b + hgt, LIVE_W, 0.75, '--oa-color-border-hairline-on-newsprint');
    y += hgt;
  });
  if (y - SYS.b > U(30) + 0.01 && CTX.pass > 1) {
    if (!cap) ctx.sticky = { ...(ctx.sticky || {}), src_caption: true };
    else ctx.faults.push(`page ${n}: the sources table's last rule falls on ${r3(y - SYS.b)} pt, past 495, with the sources in caption`);
  }
  h += `<table class="rp-srctbl" data-part="table" style="left:${x}pt;top:${U(10)}pt;width:${LIVE_W}pt"><colgroup><col style="width:${SPAN(3) + SYS.gut}pt">${read ? `<col style="width:${SPAN(6) + SYS.gut}pt"><col style="width:${SPAN(3)}pt">` : `<col style="width:${sw}pt">`}</colgroup>`
    + `<thead><tr><th scope="col" class="rp-cell rp-label" data-bl="${U(11)}" style="height:33pt;padding-top:${pad('label')}pt">${tx(t.head[0] || '')}</th><th scope="col" class="rp-cell rp-label" style="padding-top:${pad('label')}pt">${tx(t.head[1] || '')}</th>${read ? `<th scope="col" class="rp-cell rp-label" style="padding-top:${pad('label')}pt">${tx(t.head[2])}</th>` : ''}</tr></thead>`
    + `<tbody>${rows}</tbody></table><div class="rp-grp" data-part="table" aria-hidden="true">${rules}</div>`;
  const m = opt(n, 'method') || {}, inv = opt(n, 'invented') || {};
  h += `<div class="rp-grp" data-part="method">` + T('h4', x, U(32), SPAN(6), tx(m.head || ''), { tag: 'h3' }) + T('body', x, U(33), SPAN(6), tx(m.text || ''), { k: 'method' }) + `</div>`;
  h += `<div class="rp-grp" data-part="invented">` + T('h4', CX(n, 7), U(32), SPAN(6), tx(inv.head || ''), { tag: 'h3' }) + T('body', CX(n, 7), U(33), SPAN(6), tx(inv.text || ''), { k: 'invented' }) + `</div>`;
  return h + foot(n);
};

// T18 About this brief (page 19): how it was made, how to cite it, the colophon in the main field; the L6 editorial
// signature across the foot, placed by its ink (the wordmark's ink on x 48, the lockmark's ending on x 552, its foot on
// 693), from the parts s-03-l6.html composes at its minimum (884 by 189.4 px), drawn about 1.20 times that
const LOCKD = 'work/build/assets/identity/lockmark/20261229_Lockmark-Smooth-Display-Master.svg';
const TAG1 = 'work/build/assets/identity/reexport/20261028_Tagline-1-Line-Reexported.svg';
TEMPLATES['notes-colophon'] = TEMPLATES.about = async (n, P, ctx) => {
  const x = X0(n);
  let h = head(n, P, { no_lockmark: true });
  h += T('headline', x, U(7), SPAN(10), lines_html(wd(n, 'headline', 'lines')), { tag: 'h2', attrs: 'data-part="headline"' });
  // (first look) two masses: the upper hangs from the headline on 33 pt spaces (made head 181.5, its text from 198, at most 6
  // lines; the cite head 33 pt under the made text's last line, the citation one unit under it, at most 3 lines); the lower
  // hangs from the strip (the colophon's last line 33 pt above the L6 strip's ink top, its first on the latest unit that
  // keeps it there); the band between stays open
  const snap = (y) => Math.ceil(y / SYS.b - 1e-6) * SYS.b;
  const ml = LN('made_text', 6), made_end = U(12) + (ml - 1) * SYS.b;
  if (ml > 6 && CTX.pass > 1) ctx.faults.push(`page ${n}: made_text sets in ${ml} lines, over 6`);
  const ch = snap(made_end + 33), cl = LN('citation', 2);
  if (cl > 3 && CTX.pass > 1) ctx.faults.push(`page ${n}: the citation sets in ${cl} lines, over 3`);
  h += `<div class="rp-grp" data-part="made">` + T('h4', x, U(11), MAIN_W, tx(wd(n, 'made_head')), { tag: 'h3' }) + T('body', x, U(12), MAIN_W, tx(wd(n, 'made_text')), { k: 'made_text' }) + `</div>`;
  h += `<div class="rp-grp" data-part="cite">` + T('h4', x, ch, MAIN_W, tx(wd(n, 'cite_head')), { tag: 'h3' }) + T('body', x, ch + SYS.b, MAIN_W, tx(wd(n, 'citation')), { k: 'citation' }) + `</div>`;
  // B24 (Apply 3; FE8-08, DR-489, the design director's Spec 4, the accessibility lead's R7): two more blocks hang from the
  // citation on the upper mass's 33 pt spaces, each drawn only where the page's words hold it. The first is a labeled slot
  // that makes no commitment (correct_head, correct_slot.label, correct_slot.text): its head, then a box with a 0.75 pt
  // dashed Charcoal edge from 13.75 pt under the head's baseline to 13.75 pt under the sentence's last, and inside it, 12 pt
  // in, the label on the second unit and the sentence from the third, two lines at most. The box is drawing; the label and
  // the sentence are read. The second is a head and its text, three lines at most (next_head, next_text)
  let hung = ch + SYS.b + (cl - 1) * SYS.b, hung_what = 'the citation\u2019s last';
  const c_head = opt(n, 'correct_head'), c_slot = opt(n, 'correct_slot');
  if (c_head && c_slot) {
    const sb = snap(hung + 33), sl = LN('correct_slot', 2), foot_ = sb + U(3) + (sl - 1) * SYS.b + 13.75;
    if (CTX.pass > 1 && sl > 2) ctx.faults.push(`page ${n}: the slot's sentence sets in ${sl} lines, over 2`);
    if (CTX.pass > 1 && LN('correct_label', 1) > 1) ctx.faults.push(`page ${n}: the slot's label sets in ${LN('correct_label', 1)} lines; it holds one`);
    h += `<div class="rp-grp" data-part="correct">` + T('h4', x, sb, MAIN_W, tx(c_head), { tag: 'h3' })
      + `<i class="rp-slot" aria-hidden="true" style="left:${x}pt;top:${r3(sb + 13.75)}pt;width:${MAIN_W}pt;height:${r3(foot_ - sb - 13.75)}pt"></i>`
      + T('label', x + 12, sb + U(2), MAIN_W - 24, tx(c_slot.label || `⟦A44.${n}.correct_slot.label⟧`), { k: 'correct_label', attrs: 'data-part="slot-label"' })
      + T('body', x + 12, sb + U(3), MAIN_W - 24, tx(c_slot.text || `⟦A44.${n}.correct_slot.text⟧`), { k: 'correct_slot' }) + `</div>`;
    hung = foot_; hung_what = 'the slot\u2019s foot';
  }
  const n_head = opt(n, 'next_head'), n_text = opt(n, 'next_text');
  if (n_head && n_text) {
    const sb2 = snap(hung + 33), nl = LN('next_text', 2);
    if (CTX.pass > 1 && nl > 3) ctx.faults.push(`page ${n}: next_text sets in ${nl} lines, over 3`);
    // The fix turn (the accessibility lead's S3): the block's date is invented, so its heading carries the page's one-word
    // label beside it, on the heading's own line: the heading and the label are two elements set inline in one block, so the
    // heading keeps its own words in the tags and the bookmarks and the label is read directly after it
    const n_lab = opt(n, 'next_label');
    const n_h = n_lab ? T('h4', x, sb2, MAIN_W, `<h3 class="rp-inl">${tx(n_head)}</h3><p class="rp-inl" role="paragraph">${chip(n_lab)}</p>`, { tag: 'div', k: 'next_head', cls: 'rp-inlw' }) : T('h4', x, sb2, MAIN_W, tx(n_head), { tag: 'h3' });
    if (CTX.pass > 1 && n_lab && LN('next_head', 1) > 1) ctx.faults.push(`page ${n}: next_head with its label sets in ${LN('next_head', 1)} lines; it holds one`);
    h += `<div class="rp-grp" data-part="next">` + n_h + T('body', x, sb2 + SYS.b, MAIN_W, tx(n_text), { k: 'next_text' }) + `</div>`;
    hung = sb2 + SYS.b + (nl - 1) * SYS.b; hung_what = 'next_text\u2019s last line';
  }
  const col = wd(n, 'colophon', 'list') || [];
  // CR-S16 (chat 15b): the strip was placed by the ink of the fifth edition's display lockmark, which ran from 7.95 to 116.5
  // of its 123.5 viewBox, so in the composition's 93.45 px box from 6.016 to 88.153. Apply 3b (C1, DR-492): the smooth display
  // master stands in that same box, which does not move (the identity designer's contract), so the two figures stay as the
  // box's own; the new master's ink fills more of it, from 1 to 47 of its 48 units
  const LK = 93.45, LK_I0 = LK * 7.95 / 123.5, LK_I1 = LK * 116.5 / 123.5;
  const s0 = (552 - 48) / (739.1 + LK_I1 - 50.5), ink_top = U(42) - (LK_I1 - LK_I0) * s0;
  const cn = LN('colophon', col.length || 1), c_last = ink_top - 33, c_first = Math.floor((c_last - (cn - 1) * 13.75) / SYS.b + 1e-6) * SYS.b;
  if (cn > 7 && CTX.pass > 1) ctx.faults.push(`page ${n}: the colophon sets in ${cn} lines, over 7`);
  if (c_first < hung + 33 && CTX.pass > 1) ctx.faults.push(`page ${n}: the colophon's first line (${r3(c_first)}) comes within 33 pt of ${hung_what} (${r3(hung)})`);
  h += T('caption', x, c_first, MAIN_W, col.map(tx).join('<br>'), { k: 'colophon', attrs: 'data-part="colophon"' });
  // L6: s pt a minimum px, from the ink's span (wordmark left 50.5, the lockmark's ink right 739.1 + 88.153) onto x 48 to 552,
  // the lockmark's ink foot on 693
  const s_ = s0, x0 = 48 - 50.5 * s_, y0 = U(42) - (47.3 + LK_I1) * s_;
  h += `<div class="rp-grp rp-l6" data-part="strip" role="img" aria-label="${esc(wd(n, 'strip_read_aloud'))}">`
    + mk(WMD, x0 + 50.5 * s_, y0 + 61.4 * s_, 290.56 * s_, 32.08 * s_, { cls: 'rp-l6-wm', red: 'signature', part: 'l6-wordmark' })
    + mk(TAG1, x0 + 50.5 * s_, y0 + 116.9 * s_, 229.42 * s_, 12.63 * s_, { cls: 'rp-l6-tag', part: 'l6-tagline' })
    + mk(LOCKD, x0 + 739.1 * s_, y0 + 47.3 * s_, 93.45 * s_, 93.45 * s_, { cls: 'rp-l6-lock', red: 'signature', part: 'l6-lockmark' }) + `</div>`;
  return h + foot(n);
};

// R12, the back cover (15a specs, unchanged): the wordmark, ampersand B in signature red (198 pt cap height, right edge on
// x 564, baseline 346.5), the tagline at Display in three lines, the reader promise, the pillars; Charcoal, no head or foot
const WMD_K = 16.5 / 100;
TEMPLATES['back-cover'] = async (n, P, ctx) => {
  const x = X0(n), right = x + LIVE_W;
  let h = mk(WMD, x, 66 - 104 * WMD_K, 978.31 * WMD_K, 108 * WMD_K, { cls: 'rp-wm-dark', label: rw('series.wordmark_read_aloud'), red: 'signature', part: 'wordmark' });
  const bk = 198 / 100;
  h += mk(AMPB, right - 93.29 * bk, U(21) - 101.34 * bk, 93.29 * bk, 102.69 * bk, { cls: 'rp-b-red', red: 'signature', part: 'ampersand' });
  h += T('display', x, U(27), LIVE_W, lines_html(wd(n, 'tagline', 'lines')), { tag: 'p', cls: 'rp-tagline', attrs: 'data-part="tagline"' });
  h += T('intro', x, U(38), SPAN(8), tx(wd(n, 'promise')), { attrs: 'data-part="promise"' });
  // BR-S1 (chat 15b): the locked line's arrows give the order ("Explain → Track → Connect → Act"); AX-9: each arrow is hidden
  // from the tags and the words block, with a plain space kept outside it, so the four words never run together
  h += T('label', x, U(43), LIVE_W, (wd(n, 'pillars', 'list') || []).map(tx).join(' <span class="rp-sep" aria-hidden="true">\u2192</span> '), { attrs: 'data-part="pillars"' });
  return h;
};

// A template the renderer does not draw yet: the page stands as its name, and the build faults
const missing = (n, P, ctx) => { ctx.faults.push(`page ${n}: template ${P.template} is not drawn yet`); return head(n, P) + T('headline', X0(n), U(7), SPAN(10), `⟦template: ${esc(P.template)}⟧`) + foot(n); };

// ------------------------------------------------------------------------------------------------- the page
const DARK = new Set(['opener', 'back-cover']);
const GROUND = { newsprint: '', charcoal: ' rp-dark', prussian: ' rp-dark rp-prussian' };
async function page(n, P, ctx) {
  CTX = { lines: {}, hyph: new Set(), ...ctx, blocks: {} };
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
.rp-meaning{font-weight:400;letter-spacing:0;text-transform:none}
.rp-inl{display:inline;margin:0;font:inherit;letter-spacing:inherit}
.rp-z{display:inline-block;width:0;white-space:pre}
.rp-chip{display:inline-block;box-sizing:content-box;margin-left:6pt;padding:2pt 4.5pt 1pt;border:0.75pt solid var(--oa-color-border-strong-on-newsprint);font-family:var(--oa-type-label-font-family);font-style:normal;font-weight:700;font-size:10pt;line-height:7.25pt;letter-spacing:0.06em;text-transform:uppercase;color:var(--oa-color-text-primary-on-newsprint);vertical-align:baseline;white-space:nowrap}
.rp-dark .rp-chip{border-width:1pt;padding:1.75pt 4.25pt 0.75pt;border-color:var(--oa-color-text-primary-on-charcoal);color:var(--oa-color-text-primary-on-charcoal)}
.rp-prussian .rp-chip{border-color:var(--oa-color-palette-white);color:var(--oa-color-palette-white)}
.rp-prussian .rp-foot{color:var(--oa-color-palette-white);font-weight:600}
.rp-prussian .rp-foot-rule{display:none}
.rp-railhead{font-variant-numeric:tabular-nums}
.rp-ev{display:block;white-space:nowrap}
.rp-ev .rp-evchip{display:inline-block;padding:2pt 4.5pt 1pt;line-height:7.25pt;background:var(--oa-chart-color-chip-fill-on-newsprint);color:var(--oa-chart-color-chip-label-on-newsprint);vertical-align:baseline}
.rp-ev .rp-evgrade{margin-left:6pt;line-height:13.75pt;white-space:normal}
.rp-ev .rp-evsp{white-space:normal;word-spacing:calc(6pt - 0.28125em)}
.rp-ev .rp-evsp+.rp-chip{margin-left:0}
.rp-foot{display:flex;align-items:baseline;gap:12pt;white-space:nowrap}
.rp-foot-r{justify-content:flex-end}
.rp-folio{font-weight:600;font-variant-numeric:tabular-nums}
.rp-dark .rp-foot{color:var(--oa-color-text-primary-on-charcoal);font-weight:600}
.rp-chart{display:block}
.rp-chart,.rp-chartstand{position:absolute}
.rp-mk{position:absolute;display:block;overflow:visible;color:var(--oa-color-text-primary-on-newsprint);--amp:var(--oa-color-identity-signature-on-newsprint);--lever:var(--oa-color-identity-signature-on-newsprint);--link:var(--oa-color-palette-stone)}
.rp-bcrop{color:var(--oa-color-text-primary-on-newsprint)}
.rp-num{text-align:right}
.rp-chartchip{white-space:nowrap}
.rp-pacing{color:var(--oa-color-text-primary)}
.rp-pacing .rp-pc-lt{fill:var(--oa-color-surface-newsprint);stroke:var(--oa-color-border-strong-on-newsprint);stroke-width:1}
.rp-pacing .rp-pc-dk{fill:var(--oa-color-surface-charcoal)}
.rp-pacing .rp-pc-pr{fill:var(--oa-color-surface-prussian)}
.rp-pacing .rp-pc-ink-lt{fill:var(--oa-color-text-primary-on-newsprint)}
.rp-pacing .rp-pc-ink-dk{fill:var(--oa-color-text-primary-on-charcoal)}
.rp-pacing .rp-pc-ink-pr{fill:var(--oa-color-palette-white)}
.rp-pacing .rp-pc-mark-lt{fill:var(--oa-color-tint-stone-n55)}
.rp-pacing .rp-pc-mark-dk,.rp-pacing .rp-pc-mark-pr{fill:none}
.rp-pacing .rp-pc-cur{fill:currentColor;visibility:hidden}
.rp-pacing .rp-pc-cur[data-oa-current]{visibility:visible}
.rp-pacing .rp-pc-n{font-family:var(--oa-type-caption-font-family);font-size:13px;fill:currentColor;text-anchor:middle;font-variant-numeric:tabular-nums}
.rp-system .rp-sys-hatchline{fill:var(--oa-color-tint-stone-n70)}
.rp-system .rp-sys-page{fill:var(--oa-color-surface-newsprint)}
.rp-system .rp-sys-col{fill:var(--oa-color-tint-stone-n88)}
.rp-system .rp-sys-rail{fill:var(--oa-color-tint-stone-n55)}
.rp-system .rp-sys-live{fill:none;stroke:var(--oa-color-border-strong-on-newsprint);stroke-width:2}
.rp-system .rp-sys-safe{fill:none;stroke:var(--oa-color-border-strong-on-newsprint);stroke-width:2;stroke-dasharray:12 8}
.rp-system .rp-sys-trim{fill:none;stroke:var(--oa-color-border-strong-on-newsprint);stroke-width:3}
.rp-cards{transform-origin:0 0}
.rp .rp-cards .oac-h-cards>.oac-h-item{border:0;border-top:1.432pt solid var(--oa-color-border-strong-on-newsprint);padding:14px 34px 0 0}
.rp-cardbox{position:absolute;display:block;box-sizing:border-box;border:0.75pt solid var(--oa-color-border-strong-on-newsprint)}
.rp-band{position:absolute;display:block;background:var(--oa-color-action-ask-fill-on-newsprint)}
.rp-tab{font-variant-numeric:tabular-nums}
.rp-t.rp-tab{word-spacing:0}
.rp-list{list-style:none;padding:0}
.rp-list li{position:relative;padding-left:12pt}
.rp-list li::before{content:"";position:absolute;left:0;top:7.5pt;width:4pt;height:0.75pt;background:currentColor}
.rp-checks,.rp-tlist{list-style:none;margin:0;padding:0}
.rp-tdate{font-weight:600}
.rp-slot{position:absolute;display:block;box-sizing:border-box;border:0.75pt dashed var(--oa-color-border-strong-on-newsprint)}
.rp-box{position:absolute;display:block;box-sizing:border-box;width:9pt;height:9pt;border:0.75pt solid var(--oa-color-border-strong-on-newsprint)}
.rp-hinge{color:var(--oa-color-identity-hinge-divider-on-newsprint)}
.rp-srctbl{position:absolute;margin:0;border:0;border-collapse:separate;border-spacing:0;table-layout:fixed}
.rp-srctbl th,.rp-srctbl td{box-sizing:border-box;text-align:left;vertical-align:top;padding:0;padding-right:12pt}
.rp-srctbl td{padding-right:0}
.rp-l6{position:absolute;left:0;top:0;width:100%;height:100%}
.rp-l6 .rp-mk{color:var(--oa-color-text-primary-on-newsprint)}
.rp-keynum{font-variant-numeric:tabular-nums}
.rp-callout{position:absolute;display:block;box-sizing:border-box;width:14pt;height:14pt;border-radius:50%;border:0.75pt solid var(--oa-color-border-strong-on-newsprint)}
.rp-callnum{text-align:center;font-variant-numeric:tabular-nums}
/* the reader (c-24-report-reader): each page's frame fills its page of the opening, with no frame edge of its own */
.oa-spreads-page .oa-app-frame{border:0;max-width:none}
.oa-spreads-page .oa-app-scale{display:block;width:100%;height:auto}
.rp-keyframe{position:absolute;display:block;box-sizing:border-box;border:0.75pt solid var(--oa-color-border-hairline-on-newsprint)}
.rp-runin{font-weight:600}
.rp-apos{letter-spacing:${APOS}em;margin-left:${APOS_L}em}
.rp-actnum{margin-right:9pt;vertical-align:baseline;font-variant-numeric:tabular-nums}
.rp-entry-p{text-align:right;font-variant-numeric:tabular-nums}
.rp-right{text-align:right}
.rp-fig{white-space:nowrap}
.rp-hang{text-indent:-0.39em}
.rp-actnum-xl{color:var(--oa-color-text-secondary-on-charcoal)}
.rp-prussian .rp-actnum-xl{color:var(--oa-color-text-secondary-on-prussian)}
.rp-pillar path,.rp-pillar line,.rp-pillar circle,.rp-pillar rect,.rp-pillar polyline{stroke:var(--oa-color-text-primary-on-charcoal)}
.rp-prussian .rp-pillar path,.rp-prussian .rp-pillar line,.rp-prussian .rp-pillar circle,.rp-prussian .rp-pillar rect,.rp-prussian .rp-pillar polyline{stroke:var(--oa-color-palette-white)}
.rp-wm-dark{color:var(--oa-color-text-primary-on-charcoal);--amp:var(--oa-color-identity-signature-on-charcoal)}
.rp-b-red{color:var(--oa-color-identity-signature-on-charcoal)}
.rp-map{position:absolute;overflow:visible}
.rp-map .rp-map-lt{fill:none;stroke:var(--oa-color-border-strong-on-newsprint);stroke-width:0.75}
.rp-map .rp-map-dk{fill:var(--oa-color-surface-charcoal)}
.rp-map .rp-map-pr{fill:var(--oa-color-surface-prussian)}
.rp-map text{font-family:var(--oa-type-caption-font-family);font-size:10px;fill:var(--oa-color-text-primary-on-newsprint);font-variant-numeric:tabular-nums}
.rp-map .rp-map-n{text-anchor:middle}
.rp-map .rp-map-n.rp-map-v{text-anchor:start}
.rp-map .rp-map-n.rp-map-r{text-anchor:end}
.oac-h-key{display:inline-block;min-width:22px;height:22px;margin-right:2px;padding:0 5px;box-sizing:border-box;vertical-align:1px;background:var(--oa-chart-color-subject);color:var(--oa-chart-color-label-on-subject);font:var(--oa-font-weight-bold) var(--oa-chart-type-tick)/22px var(--oa-font-family-reading);text-align:center;font-variant-numeric:tabular-nums;text-indent:0}
.oac-h-keyed{padding-left:28px;text-indent:-28px}
.rp-map .rp-map-a{font-family:var(--oa-type-label-font-family);font-weight:700;letter-spacing:0.06em}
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
/* the kit's cards set their field labels in the screen's secondary ink, which DD15a-1.8 keeps off printed text: in print the
   cards' secondary text takes the primary ink (addendum 7.4) */
.rp .rp-cards{--oa-color-text-secondary:var(--oa-color-text-primary)}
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
  // PR-3: a producer's content file (A90 to A99) with its own words reads them, its data and its charts from its own folder
  OWN = /^A9\d$/.test(String(spec.id)) && spec.words ? { spec, dir: spec.__dir || process.cwd() } : null;
  if (OWN) { WORDS = null; ROWS = null; }
  // ED15c-2 (chat 15d): chapter 24's brief (and a producer's) reads its alts by whole runs; A03 keeps the kit's switch
  if (spec.id === 'A44' || OWN) whole_runs();
  const { report, pages } = order(spec);
  STANDS.length = 0;
  KERN.clear();
  const html = [], all = [];
  for (const P of pages) {
    const ctx = { faults: [], report };
    html.push({ n: P.n, P, html: await page(P.n, P, ctx), faults: ctx.faults });
    all.push(...ctx.faults);
  }
  const total = report.pages.length;
  if (OWN && !(words_all().order || []).length) all.push(`${spec.id}: its words carry no "order" (the running order, as --page-words A44 prints it; README.md, "A research brief")`);
  if (OWN && OWN.spec.data && !fs.existsSync(path.resolve(OWN.dir, OWN.spec.data))) all.push(`${spec.id}: its data file ${OWN.spec.data} is not in its content file's folder`);
  return {
    id: spec.id, type, css: css(), html: html.map((x) => x.html).join(''), pages: html, total, faults: all, stands: [...new Set(STANDS)],
    words_records: OWN ? [] : Object.keys(words_all()).length && !process.env.OA_REPORT_WORDS ? [{ generator: GEN24, id: 'A44' }] : [],
    words_from: OWN ? `${spec.id}'s content file` : Object.keys(words_all()).length && !STANDS.length && !process.env.OA_REPORT_WORDS ? GEN24 : 'stand-ins (⟦key⟧) or a test script until the chapter 24 generator prints A44',
    switch_words: 'Show the page grid',
    plate: { head: spec.plate_head, line: spec.plate_line },
  };
}

// A fragment's top-level elements, each whole (an element's text with its children), in order; text between them is dropped
function top_children(h) {
  const out = [];
  const re = /<(\/?)([a-zA-Z][\w-]*)\b[^>]*?(\/?)>/g;
  // CR-M3 (chat 15b): every HTML void element; page 18's <col> missing here kept its table out of the p18-table view
  const VOID = new Set(['area', 'base', 'br', 'col', 'embed', 'hr', 'img', 'input', 'link', 'meta', 'source', 'track', 'wbr']);
  let depth = 0, start = -1, m;
  while ((m = re.exec(h))) {
    const close = m[1] === '/', self = m[3] === '/' || VOID.has(m[2].toLowerCase());
    if (!close && !self) { if (depth === 0) start = m.index; depth++; }
    else if (close) { depth--; if (depth === 0 && start >= 0) { out.push(h.slice(start, re.lastIndex)); start = -1; } }
    else if (self && depth === 0) out.push(h.slice(m.index, re.lastIndex));
  }
  return out;
}

// ------------------------------------------------------------------------------------------------- the reader
// The reader's markup, every word the editor's (READER): the heading and the line above it; the view of page frames (each a
// C4 picture, data-oa-page and its name); the controls row (Previous page, Next page, the status line, the Page size group)
// and the reason line; the words disclosure, one block a page; under 48em the line that opens the page's proof at true size
// (Rule 18.14's file type and size). The script turns pages; with scripts off every page shows in order (AL15a-7's print).
const fill = (t, o) => String(t).replace(/\{(\w+)\}/g, (m, k) => (o[k] != null ? o[k] : m));
// The reader's code is chapter 24's own code set, work/build/guide/code/c-24-report-reader.{html,css,js} (the main session's
// route (b), 02:43 UTC; chapter 18's set untouched). The guide loads the set's style and script once chapter 24's reader rule
// names it ("code": {"set": "c-24-report-reader", ...}, Contracts); until then the view carries both itself, and the script
// reaches only the reader it sits in. The set's script starts each reader once (data-oa-ready), so both may meet on a page
const READER_SET = 'work/build/guide/code/c-24-report-reader';
const set_named = () => { try { return /"c-24-report-reader"/.test(fs.readFileSync(path.join(ROOT, 'work/build/guide/chapters/24-reports.json'), 'utf8')); } catch (e) { return false; } };
function reader_html(spec, pages, total) {
  const R = words_all().reader || {};
  const w = (k) => (R[k] != null ? R[k] : `⟦A44.reader.${k}⟧`);
  const id = `oa-spreads-${spec.id.toLowerCase()}`;
  const arrow = (flip) => `<svg class="oa-spreads-icon" viewBox="0 0 24 24" width="24" height="24" aria-hidden="true" focusable="false" data-icon="U-arrow" data-icon-family="utility"><path${flip ? ' transform="matrix(-1 0 0 1 24 0)"' : ''} d="M5 12 L19 12 M12 5 L19 12 L12 19"/></svg>`;
  const check = '<svg class="oa-spreads-check" viewBox="0 0 24 24" width="24" height="24" aria-hidden="true" focusable="false" data-icon="U-selected-check" data-icon-family="utility"><path d="M4 12.5 L9 17.5 L20 6.5"/></svg>';
  const first = pages[0];
  const kb = (b) => `${Math.round(b / 1024).toLocaleString('en-US')} KB`;
  const attrs = { 'status-one': w('status_one'), 'status-two': w('status_spread'), 'full-one': w('full_one'), 'full-two': w('full_spread'), 'words-one': w('words_one'), 'words-two': w('words_spread'), first: w('first_reason'), last: w('last_reason'), total, ...(spec.parts && spec.parts.pacing ? { strip: spec.id } : {}) };
  const own = set_named() ? '' : `<style>${fs.readFileSync(path.join(ROOT, READER_SET + '.css'), 'utf8').replace(/\/\*[\s\S]*?\*\//g, '').replace(/\s*\n\s*/g, '')}</style>`
    + `<script>${fs.readFileSync(path.join(ROOT, READER_SET + '.js'), 'utf8').replace(/^\s*\/\/.*$/gm, '').replace(/\n\s*\n/g, '\n')}</script>`;
  return `<div class="oa-spreads" data-oa-spreads ${Object.entries(attrs).map(([k, v]) => `data-oa-${k}="${esc(v)}"`).join(' ')}>`
    + `<h3 class="oa-spreads-h">${tx(w('heading'))}</h3><p class="oa-spreads-above">${tx(w('above'))}</p>`
    + `<div class="oa-spreads-view" data-oa-size="fit" aria-describedby="${id}-hint"><div class="oa-spreads-sheet">`
    + pages.map((pg) => `<div class="oa-spreads-page" data-oa-page="${pg.n}" data-oa-title="${esc(pg.name)}">${pg.frame}</div>`).join('')
    + `</div></div><p class="oa-spreads-hint" id="${id}-hint" hidden>${tx(w('scroll_hint'))}</p>`
    + `<div class="oa-spreads-controls"><div class="oa-spreads-turn" role="group" aria-label="${esc(w('group'))}">`
    + `<button type="button" class="oa-spreads-prev" aria-disabled="true" aria-describedby="${id}-why">${arrow(true)}<span>${tx(w('previous'))}</span></button>`
    + `<button type="button" class="oa-spreads-next"><span>${tx(w('next'))}</span>${arrow(false)}</button></div>`
    + `<p class="oa-spreads-status" role="status">${tx(fill(w('status_one'), { n: first.n, N: total, name: first.name }))}</p>`
    + `<fieldset class="oa-spreads-size"><legend class="oa-spreads-legend">${tx(w('size_legend'))}</legend><div class="oa-spreads-size-row">`
    + `<label class="oa-spreads-size-item"><input class="oa-spreads-size-input" type="radio" name="${id}-size" value="fit" checked><span class="oa-spreads-size-face">${check}<span>${tx(w('size_fit'))}</span></span></label>`
    + `<label class="oa-spreads-size-item"><input class="oa-spreads-size-input" type="radio" name="${id}-size" value="full"><span class="oa-spreads-size-face">${check}<span>${tx(w('size_full'))}</span></span></label>`
    + `</div></fieldset></div><p class="oa-spreads-why" id="${id}-why">${tx(w('first_reason'))}</p>`
    + `<details class="oa-spreads-words-box"><summary class="oa-spreads-words-sum">${tx(fill(w('words_one'), { n: first.n }))}</summary>`
    + pages.map((pg) => `<div class="oa-spreads-words" data-oa-page="${pg.n}">${pg.words}</div>`).join('') + `</details>`
    + `<div class="oa-spreads-trues">` + pages.map((pg) => `<p class="oa-spreads-true" data-oa-page="${pg.n}"><a href="exports/${esc(pg.png)}">${tx(fill(w('true_size'), { n: pg.n }))}</a> ${tx(fill(w('file'), { type: 'PNG', size: kb(pg.bytes) }))}</p>`).join('') + `</div>`
    + own + `</div>`;
}

// ------------------------------------------------------------------------------------------------- build
// What a page tells the checks, in the page: each block's first baseline measured against the one it was placed on; every
// word's text, boxes, size (an SVG word at its drawn size) and inks; every mark's box; the reds
function page_facts() {
  const root = document.querySelector('.oa-app-art');
  const page = root.querySelector('.rp');
  const o = page.getBoundingClientRect();
  const out = { baselines: [], words: [], marks: [], reds: [], nblk: 0, boxes: [] };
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
  // FE8-14 (Apply 3), B26 (Apply 3b; R15): a kerning span (the pair after r, a display apostrophe's) cuts its word's text into pieces for the
  // drawing, never for a reader. kjoin() joins a piece to the run before it when only kerning spans stand between the two
  // text nodes, with a space only where the pieces' own text holds one, and takes the piece's boxes into the run's (the
  // space that ends a line after a span among them), so every run and its boxes read as they did before the span
  const isK = (e) => !!e && e.nodeType === 1 && ((e.tagName === 'SPAN' && e.attributes.length === 1 && /^letter-spacing:(?:0|-?[\d.]+em)$/.test(e.getAttribute('style') || '')) || e.matches('.rp-apos, .sd-apos'));
  let kln = null;   // the text node the last run ends on
  const kjoin = (n, t) => {
    const last = out.words[out.words.length - 1];
    let kb = n.previousSibling; if (!kb && isK(n.parentNode)) kb = n.parentNode.previousSibling; while (kb && isK(kb)) kb = kb.lastChild;
    if (!(last && kb && kb === kln && (isK(n.parentNode) || isK(n.previousSibling)))) return false;
    const kr = document.createRange(); kr.selectNodeContents(n);
    const rects = [...kr.getClientRects()].filter((x) => x.width > 0.5 && x.height > 0.5).map((x) => [x.left - o.left, x.top - o.top, x.width, x.height]);
    if (t) last.text = (last.text + (/\s$/.test(kb.data) || /^\s/.test(n.data) ? ' ' : '') + t);
    if (rects.length) { const lr = last.rects[last.rects.length - 1], f = rects[0]; if (Math.abs(lr[1] - f[1]) < 0.5) { const x0 = Math.min(lr[0], f[0]), x1 = Math.max(lr[0] + lr[2], f[0] + f[2]); lr[0] = x0; lr[2] = x1 - x0; rects.shift(); } last.rects.push(...rects); }
    kln = n;
    return true;
  };
  for (let n = w.nextNode(); n; n = w.nextNode()) {
    const t = n.textContent.replace(/\s+/g, ' ').trim();
    if (kjoin(n, t)) continue;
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
    // a card form set by zoom (the kit's HTML cards): the size as drawn
    for (let e = el; e && e !== page; e = e.parentElement) { const z = parseFloat(getComputedStyle(e).zoom || '1'); if (z && z !== 1) size *= z; }
    if (svg && svg.viewBox && svg.viewBox.baseVal && svg.viewBox.baseVal.width) size *= svg.getBoundingClientRect().width / svg.viewBox.baseVal.width;
    if (el.closest('.rp-hang') && rects.length) { const hang = 0.39 * size; rects[0] = [rects[0][0] + hang, rects[0][1], rects[0][2] - hang, rects[0][3]]; }
    const blk = el.closest('[data-bl], .rp-chart, .rp-ph, .rp-chartstand, .rp-tbl, .rp-srctbl, .rp-map, .rp-l6, svg');
    if (blk && !blk.__rpid) blk.__rpid = ++out.nblk;
    const last = out.words[out.words.length - 1];
    // L9 (Apply 3): the first label's colon is glued to its box in a span of its own; it joins the meaning after it, so the
    // run is ": we invented ..." as it was before the glue
    if (last && last.blk === (blk ? blk.__rpid : 0) && last.text === ':' && /\brp-meaning\b/.test(last.cls) && el.classList.contains('rp-meaning')) {
      last.text += ' ' + t;
      const lr = last.rects[last.rects.length - 1], f = rects[0];
      if (Math.abs(lr[1] - f[1]) < 0.5) { lr[2] = f[0] + f[2] - lr[0]; rects.shift(); }
      last.rects.push(...rects);
      kln = n;
      continue;
    }
    kln = n;
    out.words.push({ blk: blk ? blk.__rpid : 0, over: !!el.closest('[data-over-marks]'), foot: !!el.closest('[data-artifact="pagination"]'), text: t, size: Math.round(size * 100) / 100, weight: cs.fontWeight, color: svg ? cs.fill : cs.color, bg: bg(el), svg: !!svg, cls: String(el.getAttribute('class') || ''), rects });
  }
  page.querySelectorAll('svg').forEach((s) => {
    if (s.closest('defs, symbol') || s.parentElement.closest('svg') || s.getAttribute('data-part') === 'crop-of-b') return;
    const b = s.getBoundingClientRect();
    if (b.width < 1 || b.height < 1) return;
    let rect = [b.left - o.left, b.top - o.top, b.width, b.height];
    const ink = s.getAttribute('data-ink');
    if (ink) { const [x0, y0, x1, y1] = ink.split(' ').map(Number), k = b.width / 128; rect = [rect[0] + x0 * k, rect[1] + y0 * k, (x1 - x0) * k, (y1 - y0) * k]; }
    out.marks.push({ cls: String(s.getAttribute('class') || ''), red: s.getAttribute('data-red'), rect });
  });
  page.querySelectorAll('[data-red]').forEach((e) => { out.reds.push(e.getAttribute('data-red')); });
  // Rule 05.1's dark panels (DR-409, chat 15b), by the kit's definition for a web view (chat 11, contract C5): each element of
  // the page painted Charcoal or Prussian, the page's own ground included, the outermost of nested ones, in px from the
  // page's top left; tools/screen_shares.py joins those that meet and keeps those of 1 percent of the page or more
  out.dark = [];
  { const probe = document.createElement('i'); page.appendChild(probe);
    const tone = {};
    for (const k of ['charcoal', 'prussian']) { probe.style.background = `var(--oa-color-palette-${k})`; tone[getComputedStyle(probe).backgroundColor] = k; }
    probe.remove();
    const darkOf = (e) => tone[getComputedStyle(e).backgroundColor];
    [page, ...page.querySelectorAll('*')].forEach((e) => {
      const k = darkOf(e);
      if (!k) return;
      for (let q = e.parentElement; q && e !== page; q = q.parentElement) { if (darkOf(q)) return; if (q === page) break; }
      const b = e.getBoundingClientRect();
      if (b.width < 1 || b.height < 1 || getComputedStyle(e).visibility === 'hidden') return;
      out.dark.push({ color: k, cls: String(e.getAttribute('class') || '').slice(0, 40), rect: [b.left - o.left, b.top - o.top, b.width, b.height].map((v) => Math.round(v)) });
    }); }
  // each drawing's box, and for a kit drawing each of its marks' boxes (a bar, a label, a line), which a word placed level with
  // the marks (data-over-marks: page 9's callout 6, addendum 7.4) is tested against in place of the whole box
  page.querySelectorAll('.rp-chart, .rp-chartstand, .rp-ph').forEach((e) => {
    const b = e.getBoundingClientRect(); if (!e.__rpid) e.__rpid = ++out.nblk;
    const marks = [...e.querySelectorAll('svg rect, svg text, svg path, svg line, svg polygon, svg polyline, svg circle')].map((m) => m.getBoundingClientRect()).filter((m) => m.width > 0 || m.height > 0).map((m) => [m.left - o.left, m.top - o.top, m.width, m.height]);
    out.boxes.push({ blk: e.__rpid, rect: [b.left - o.left, b.top - o.top, b.width, b.height], marks });
  });
  out.anchors = {};
  page.querySelectorAll('[data-anchor]').forEach((el) => {
    const pr = document.createElement('span');
    pr.style.cssText = 'display:inline-block;width:0;height:0;vertical-align:baseline';
    el.insertBefore(pr, el.firstChild);
    out.anchors[el.getAttribute('data-anchor')] = Math.round((pr.getBoundingClientRect().top - o.top) * 0.75 * 1000) / 1000;
    pr.remove();
  });
  // each block's lines, for the craft checks: a line's text and its width, read character by character
  out.blocks = [...page.querySelectorAll('.rp-t, .rp-cell')].map((el) => {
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
    return { k: el.getAttribute('data-k'), cls: el.className, brk: !!el.querySelector('br, li'), size: getComputedStyle(el).fontSize, w: el.getBoundingClientRect().width, lines: lines.map((l) => ({ text: l.text, top: l.top, w: Math.round((l.right - l.left) * 100) / 100 })) };
  });
  // every run of words a style sets in capitals (text-transform), each text node as Chromium marks it, in its own case: the
  // reading PDF gives each its own words as /ActualText (pdf_tags.py --actual), so a screen reader hears "Key findings"
  out.caps = [];
  { const tw = document.createTreeWalker(page, NodeFilter.SHOW_TEXT);
    for (let t = tw.nextNode(); t; t = tw.nextNode()) {
      if (!/\S/.test(t.data) || t.parentElement.closest('svg, [aria-hidden="true"]')) continue;
      if (getComputedStyle(t.parentElement).textTransform === 'uppercase') out.caps.push(t.data.replace(/\u00ad/g, ''));
    } }
  // each keyed large figure's ink (its first glyph's left edge, its last glyph's right edge, in pt from the page's left):
  // the layout gives each glyph's pen position, the face's own glyph box (canvas, the same face and size) its ink
  out.inks = {};
  page.querySelectorAll('.rp-fig[data-k]').forEach((el) => {
    const cs = getComputedStyle(el), cv = document.createElement('canvas').getContext('2d');
    cv.font = `${cs.fontStyle} ${cs.fontWeight} ${cs.fontSize} ${cs.fontFamily}`;
    const ch = [], tw = document.createTreeWalker(el, NodeFilter.SHOW_TEXT);
    for (let t = tw.nextNode(); t; t = tw.nextNode()) for (let i = 0; i < t.length; i++) if (/\S/.test(t.data[i]) && t.data[i] !== '\u00ad') ch.push([t, i]);
    if (!ch.length) return;
    const pen = ([t, i]) => { const r = document.createRange(); r.setStart(t, i); r.setEnd(t, i + 1); return r.getClientRects()[0]; };
    const a = ch[0], z = ch[ch.length - 1], ra = pen(a), rz = pen(z);
    if (!ra || !rz) return;
    const ma = cv.measureText(a[0].data[a[1]]), mz = cv.measureText(z[0].data[z[1]]);
    const pt = (v) => Math.round(v * 0.75 * 100) / 100;
    out.inks[el.getAttribute('data-k')] = { l: pt(ra.left - o.left - ma.actualBoundingBoxLeft), r: pt(rz.left - o.left + mz.actualBoundingBoxRight) };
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
    c.querySelectorAll('.rp-chip').forEach((ch) => { const s = document.createElement('span'); s.className = 'oa-spreads-label'; s.textContent = ch.textContent.trim(); ch.replaceWith(' ', s); });
    c.querySelectorAll('br').forEach((b) => b.replaceWith(' '));
    // A2-EA-6 (Apply 3): an act's numeral stands off its name by a margin on the page; as text it takes a space ("01 The question")
    c.querySelectorAll('.rp-actnum, .rp-callnum').forEach((s) => s.after(' '));
    // FE8-14 (Apply 3): the kerning span round a display apostrophe is the drawing's alone; the words as text go without it
    // B26 (Apply 3b; R15, item 3): B26's spans go the same way, before normalize()
    [...c.querySelectorAll('span')].filter((e) => e.matches('.rp-apos') || (e.attributes.length === 1 && /^letter-spacing:(?:0|-?[\d.]+em)$/.test(e.getAttribute('style') || ''))).forEach((s) => s.replaceWith(s.textContent));
    c.normalize();
    return c.innerHTML.replace(/­|&shy;/g, '').replace(/<(?!\/?span\b)[^>]+>/g, '').replace(/\s+/g, ' ').replace(/&nbsp;/g, ' ').trim();
  };
  const out = [];
  let rail_open = false;
  const els = [...page.querySelectorAll('.rp-t, .rp-ev, .rp-tbl, .rp-chart, .rp-ph, .rp-chartstand')];
  const said = new Set();
  for (const el of els) {
    if (el.closest('[data-artifact], [aria-hidden="true"]') || el.parentElement.closest('.rp-tbl, .rp-ph, .rp-ev')) continue;
    const pic = el.closest('[role="img"][aria-label]');
    if (pic && pic !== el && !el.classList.contains('rp-chart')) { if (!said.has(pic)) { said.add(pic); out.push(`<p>${esc(pic.getAttribute('aria-label'))}</p>`); } continue; }
    if (el.classList.contains('rp-chartchip') && !el.textContent.trim()) continue;
    if (el.classList.contains('rp-callnum')) continue;   // FE8-13 (Apply 3): the numeral reads with its entry, never alone
    // The fix turn (S1, L9): the cover's kicker is one paragraph and its first label the next; the label and its colon are
    // one run that never breaks (the reader's style lets a span wrap, so the run carries its own rule), then the meaning
    if (el.classList.contains('rp-first')) {
      const ps = [...el.children].filter((c) => c.tagName === 'P'), ch = el.querySelector('.rp-chip'), mean = el.querySelector('[data-part="label-meaning"]');
      if (ps[0]) out.push(`<p>${text(ps[0])}</p>`);
      if (ch && mean) out.push(`<p><span style="white-space:nowrap"><span class="oa-spreads-label" style="margin-left:0">${esc(ch.textContent.trim())}</span>:</span> ${esc(mean.textContent.trim())}</p>`);
      continue;
    }
    // The fix turn (S3): a heading with its one-word label beside it reads as the heading, then the label
    if (el.classList.contains('rp-inlw')) {
      for (const c of el.children) out.push(c.tagName === 'H3' ? `<h5 class="oa-spreads-wh2">${text(c)}</h5>` : `<p>${text(c)}</p>`);
      continue;
    }
    const tag = el.tagName;
    if (el.classList.contains('rp-tbl')) {
      const t = el.cloneNode(true);
      t.removeAttribute('style'); t.removeAttribute('class'); t.removeAttribute('data-part');
      t.querySelectorAll('*').forEach((x) => { x.removeAttribute('style'); x.removeAttribute('data-bl'); x.removeAttribute('class'); });
      out.push(t.outerHTML);
    } else if (el.classList.contains('rp-ev')) {
      const chip_ = el.querySelector('.rp-evchip'), grade = el.querySelector('.rp-evgrade'), lab = el.querySelector('.rp-chip');
      out.push(`<p><span class="oa-spreads-label">${esc(chip_ ? chip_.textContent.trim() : '')}</span>${grade ? ' ' + esc(grade.textContent.trim()) : ''}${lab ? ` <span class="oa-spreads-label">${esc(lab.textContent.trim())}</span>` : ''}</p>`);
    } else if (el.classList.contains('rp-chart')) {
      const svg = el.querySelector('svg[role="img"]');
      if (svg) out.push(`<p>${esc(svg.getAttribute('aria-label') || '')}</p>`);
    } else if (el.classList.contains('rp-ph')) {
      out.push(`<p>${[...el.querySelectorAll('p')].map((q) => esc(q.textContent.trim())).join(' ')}</p>`);
    // AX-2 (chat 15b; D4-1184, the main session opened s-24-opener to headings at levels 3 to 5): under the reader's own head
    // (an h3), each page's head is an h4 and its subheads h5; a list is a list; the quote a blockquote with its speaker in
    // the figure's caption; a rail note a div, never an aside
    } else if (tag === 'H1' || tag === 'H2') out.push(`<h4 class="oa-spreads-wh">${text(el)}</h4>`);
    else if (tag === 'H3') out.push(`<h5 class="oa-spreads-wh2">${text(el)}</h5>`);
    else if (tag === 'BLOCKQUOTE') {
      const att = page.querySelector('[data-part="attribution"]');
      if (att) said.add(att);
      out.push(`<figure class="oa-spreads-quote"><blockquote><p>${text(el)}</p></blockquote>${att ? `<figcaption>${text(att)}</figcaption>` : ''}</figure>`);
    } else if (said.has(el)) continue;
    // B24 (Apply 3): page 13's numbered list as one ordered list, each row's date and words once; the list's own numbers
    // stand for the numbers the page types, so no row is numbered twice
    else if (el.closest('.rp-tlist')) {
      const ol = el.closest('.rp-tlist');
      if (said.has(ol)) continue;
      said.add(ol);
      out.push(`<ol>${[...ol.querySelectorAll('li')].map((li) => `<li>${text(li.querySelector('[data-k]'))}</li>`).join('')}</ol>`);
    }
    else if (el.querySelector('li')) out.push(`<ul>${[...el.querySelectorAll('li')].map((li) => `<li>${text(li)}</li>`).join('')}</ul>`);
    // RS-1 (chat 15b): a rail note opens its div where its head is, and a run-in note (page 9's, no head of its own) opens
    // its own, so every closing tag has its opening one
    else if (el.classList.contains('rp-railhead')) { out.push(`${rail_open ? '</p></div>' : ''}<div class="oa-spreads-aside"><p><b>${text(el)}</b>`); rail_open = true; }
    else if (el.classList.contains('rp-railtext')) { out.push(rail_open ? ` ${text(el)}</p></div>` : `<div class="oa-spreads-aside"><p>${text(el)}</p></div>`); rail_open = false; }
    else out.push(`<p>${text(el)}</p>`);
  }
  if (rail_open) out.push('</p></div>');
  return out.join('').replace(/<p><\/p>/g, '');
}

// DD15a-1.7 (chat 15): the line check, on each block's rendered lines. Running text (body, intro, a caption six columns or
// wider) passes the rag test (every line but the last fills 60 percent of the measure or more) and the widow test (the last
// line holds two words and 12 characters); no block hyphenates two lines in a row, or more than once; a heading, label,
// figure or source line never hyphenates
// running text: a block whose lines the words break themselves (a list, or lines set with <br>) is never rag-tested
const running = (b) => !b.brk && (/\brp-(body|intro)\b/.test(b.cls) || (/\brp-caption\b/.test(b.cls) && !/rp-figcap|rp-source/.test(b.cls) && b.w >= SPAN(6) * PX - 1));
const clean = (t) => t.replace(/\s+$/, '');
// the word a line ending on a soft hyphen breaks, where it breaks it, and whether the editor's list gives that break
function hyph_word(L, i) {
  const a = (clean(L[i].text).replace(/\u00ad$/, '').match(/[\p{L}\u00ad]+$/u) || [''])[0].replace(/\u00ad/g, '');
  const b = (L[i + 1] ? (L[i + 1].text.match(/^[\p{L}\u00ad]+/u) || [''])[0] : '').replace(/\u00ad/g, '');
  const word = (a + b).toLowerCase(), at = a.length;
  return { word, at, allowed: (hyph_breaks()[word] || []).includes(at), shown: `${a}-${b}` };
}
const hyphenated = (blocks) => blocks.flatMap((b) => b.lines.map((l, i) => (/\u00ad$/.test(clean(l.text)) ? hyph_word(b.lines, i).shown : null)).filter(Boolean));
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
    // DD15-8 (chat 15b): each line that ends on a soft hyphen breaks its word where the editor's list allows
    hy.forEach((h, i) => {
      if (!h) return;
      const x = hyph_word(L, i);
      if (!x.allowed) out.push(`${head} breaks "${x.word}" after ${x.at} letters, a break the editor's list does not give`);
    });
    // the specs' DD15a-1.7.2: never the same word broken on the same line as the same word in a neighbouring column
    hy.forEach((h, i) => {
      if (!h) return;
      const x = hyph_word(L, i);
      for (const b2 of blocks) if (b2 !== b) b2.lines.forEach((l2, j) => {
        if (/\u00ad$/.test(clean(l2.text)) && Math.abs((l2.top ?? -99) - (L[i].top ?? 99)) <= 2 && hyph_word(b2.lines, j).word === x.word && b2.k > (b.k || ''))
          out.push(`${head} breaks "${x.word}" on the same line as the neighbouring column does`);
      });
    });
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

// the creative director's ranked item 1 as a function (chat 15b), so a page drawn in another form for a rule plate (CR-M2)
// takes the same test as the twenty pages: f, a page's facts (page_facts); html, the page's markup; inkish, a line box to its ink
function collisions(f, html, inkish) {
  // the creative director's ranked item 1: a text box that meets another block's text or a drawing, or reaches into the
  // foot zone (under the foot's hairline less 2 pt), is a fault, never held
  const coll = [];
  const meet = (a, b) => a[0] < b[0] + b[2] - 0.5 && b[0] < a[0] + a[2] - 0.5 && a[1] < b[1] + b[3] - 0.5 && b[1] < a[1] + a[3] - 0.5;
  const inks = f.words.filter((w) => !w.svg).map((w) => ({ w, r: w.rects.map((q) => inkish(w, q)) }));
  for (let i = 0; i < inks.length; i++) for (let j = i + 1; j < inks.length; j++) {
    const A = inks[i], Bw = inks[j];
    if (A.w.blk === Bw.w.blk) continue;
    if (A.r.some((a) => Bw.r.some((b) => meet(a, b)))) coll.push(`"${A.w.text.slice(0, 24)}" meets "${Bw.w.text.slice(0, 24)}"`);
  }
  for (const x of inks) for (const bx of f.boxes) {
    if (x.w.blk === bx.blk) continue;
    if (x.w.over && bx.marks && bx.marks.length) { if (x.r.some((a) => bx.marks.some((m) => meet(a, m)))) coll.push(`"${x.w.text.slice(0, 24)}" meets a drawing's mark`); }
    else if (x.r.some((a) => meet(a, bx.rect))) coll.push(`"${x.w.text.slice(0, 24)}" meets a drawing's box`);
  }
  const foot_top = /data-artifact="pagination"/.test(html) ? (U(44) - 2) * PX : 1e9;
  for (const x of inks) if (!x.w.foot && !/rp-dark/.test(html.slice(0, 200)) && x.r.some((a) => a[1] + a[3] > foot_top)) coll.push(`"${x.w.text.slice(0, 24)}" reaches into the foot zone`);
  for (const x of inks) if (!x.w.foot && /rp-dark/.test(html.slice(0, 200)) && x.r.some((a) => a[1] + a[3] > foot_top)) coll.push(`"${x.w.text.slice(0, 24)}" reaches into the foot zone`);
  return [...new Set(coll)].slice(0, 6);
}

export async function build({ r, spec, o, browser, dir, facts, manifest, stem, fonts, tokens }) {
  const faults = [];   // each page's own, from its last setting
  // "craft": "warn" (a draft while the words and specs settle): each page's layout and line faults are held, listed in the
  // build's output and the facts, and the plate is marked a draft, so the guide build warns where a chapter places it
  const held = [];
  // the creative director's ranked item 1: a ⟦key⟧ stand-in in any page is a fault, never held
  const stand_fault = () => { const st = [...new Set(STANDS)]; if (st.length) faults.push(`${st.length} word(s) print as ⟦key⟧ stand-ins: ${st.slice(0, 6).join(', ')}`); };
  if (r.stands.length) console.log(`  ${spec.id}: ${r.stands.length} word(s) stand in as keys until the generator prints them: ${r.stands.slice(0, 6).join(', ')}${r.stands.length > 6 ? ', …' : ''}`);
  const kit_css = KIT_CSS.css || '';
  const views = [], frames = [], symbols = {};
  facts.views = [];
  facts.stands = r.stands;
  const exporting = o.export && !spec.of;
  const name_of = (n) => ((PG(n) || {}).name || `Page ${n}`);
  const strict = spec.craft !== 'warn';
  const reader_pages = [];
  const r05 = [];   // Rule 05.1 in print (DR-409): each page's ground and shares, in the running order
  for (const pg0 of r.pages) {
    const n = pg0.n, key = `p${String(n).padStart(2, '0')}`;
    const pf = path.join(dir, `page-${key}.html`);
    // DD15a-1.7 (chat 15): the page is set, its lines read, and set again with what they showed (a part's line count moves
    // what follows it; a narrow block that fails the rag test may take a listed soft hyphen), until a pass changes nothing
    let ctx = { faults: [], lines: {}, hyph: new Set(), anchors: {}, pass: 1, report: r.report }, pg = pg0, p = null, f = null, pfaults = pg0.faults || [];
    for (let pass = 1; pass <= 4; pass++) {
      const sticky0 = JSON.stringify(ctx.sticky || {});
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
      // a template's sticky choice made on this pass (page 18's sources in caption) sets the page once more
      const same = JSON.stringify(lines) === JSON.stringify(ctx.lines) && hyph.size === ctx.hyph.size && JSON.stringify(f.anchors) === JSON.stringify(ctx.anchors || {}) && JSON.stringify(ctx.sticky || {}) === sticky0;
      ctx = { ...ctx, lines, hyph, anchors: f.anchors, inks: f.inks, pass: pass + 1 };
      if (same) break;
    }
    for (const x of pfaults) ((spec.craft === 'warn' && !/ends on .* under 693|past 693|stand/.test(x)) ? held : faults).push(x);
    pg.caps = f.caps || [];
    r.pages[r.pages.indexOf(pg0)] = pg;
    const vf = [];
    for (const b of f.baselines) if (Math.abs(b.got - b.want) > 0.1) vf.push(`a block's first baseline sits at ${b.got} pt, not ${b.want} ("${b.text}")`);
    // DD15a-1.1: every word inside the live line (36 pt in from the trim), every mark inside the safe line (18 pt)
    const live = [36 * PX, 36 * PX, W_PX - 72 * PX, H_PX - 72 * PX];
    const inside = (q, b) => q[0] >= b[0] - 0.75 && q[1] >= b[1] - 0.75 && q[0] + q[2] <= b[0] + b[2] + 0.75 && q[1] + q[3] <= b[1] + b[3] + 0.75;
    const inkish = (x, q) => { const e = 0.24 * x.size; return [q[0], q[1] + e, q[2], Math.max(0, q[3] - 2 * e)]; };
    const out_w = f.words.filter((x) => !x.rects.every((q) => inside(inkish(x, q), live))).map((x) => x.text.slice(0, 30));
    if (out_w.length) vf.push(`words outside the live line: ${out_w.slice(0, 3).join(' | ')}`);
    const hard = collisions(f, pg.html, inkish);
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
    // Rule 05.1 on the page as one view: the Newsprint, Charcoal, Prussian and red shares, measured on the proof's pixels by
    // export_checks.share() (the kit's own), with each tone's pixel count, so a spread's and the booklet's shares are
    // counted from pixels, never averaged from rounded figures; the dark panels joined and kept by tools/screen_shares.py
    const sh = spawnSync('python3', ['-I', '-c', `import sys, json; sys.path.insert(0, ${JSON.stringify(path.join(ROOT, 'work/build/app-kit/tools'))}); import numpy as np; from PIL import Image; import export_checks as E, screen_shares as S
px = np.asarray(Image.open(sys.argv[1]).convert('RGB')).astype(int)
n = px.shape[0] * px.shape[1]
c = {'newsprint': E.share(px, E.NEWSPRINT), 'charcoal': E.share(px, E.CHARCOAL), 'prussian': E.share(px, E.hexrgb('prussian')), 'red': E.share(px, E.RED, tol=24)}
dark = json.loads(sys.argv[2]); W, H = float(sys.argv[3]), float(sys.argv[4])
panels = [p for p in S.join_panels(dark) if p['rect'][2] * p['rect'][3] >= S.PANEL_MIN * W * H]
print(json.dumps({'newsprint': round(c['newsprint'] * 100, 1), 'charcoal': round(c['charcoal'] * 100, 1), 'prussian': round(c['prussian'] * 100, 1), 'red': round(c['red'] * 100, 2),
  'px': n, 'count': {k: int(round(v * n)) for k, v in c.items()}, 'panels': [{'color': p['color'], 'cls': p['cls'], 'rect': p['rect'], 'joined': p['joined']} for p in panels]}))`,
    dest, JSON.stringify(f.dark || []), String(W_PX), String(H_PX)], { encoding: 'utf8' });
    let shares = null;
    try { shares = JSON.parse(sh.stdout); } catch (e) { shares = { error: (sh.stderr || '').slice(0, 200) }; }
    if (shares.error != null || shares.newsprint == null) faults.push(`page ${n}: Rule 05.1's shares could not be measured: ${shares.error || 'no figures'}`);
    // Rule 05.1 in print (DR-409, chat 15b): every page's shares are facts, never faults, but for two limits: a page past 5
    // percent red fails the build (here), and the cover, page 1, meets all three limits on its own (after the pages); the
    // parts' dark pages, the spreads and the booklet are counted once every page is measured
    const ground = /rp-prussian/.test(pg.html.slice(0, 200)) ? 'prussian' : /rp-dark/.test(pg.html.slice(0, 200)) ? 'charcoal' : 'newsprint';
    r05.push({ n, ground, shares });
    if (shares.red != null && shares.red > 5) faults.push(`page ${n}: red covers ${shares.red} percent of the page, over Rule 05.1's 5 (DR-409)`);
    if (strict) vf.push(...cr);
    // collisions, the live line and the rail past 693 are faults in every build; a draft holds only the line check's notes
    const always = (x) => /meets|foot zone|outside the live line|ends on .* under 693|past 693|first baseline sits/.test(x);
    faults.push(...hard.map((x) => `page ${n}: ${x}`));
    for (const x of vf) ((spec.craft === 'warn' && !always(x)) ? held : faults).push(`page ${n}: ${x}`);
    if (exporting) manifest.files.push({ file: png, spec: spec.id, platform: null, format: 'png', theme: 'light', size: '1,632 by 2,112 px', expect: { width: 1632, height: 2112 }, note: `proof of page ${n} at 96 ppi, drawn at 2x, the trim without its bleed` });
    const X2 = (q) => q.map((v) => +(v * 2).toFixed(2));
    facts.views.push({ key, png: exporting ? png : null, w: W_PX * 2, h: H_PX * 2, page: n, live: X2(live), floor_px: +(10 * PX * 2).toFixed(2),
      words: f.words.map((x) => ({ ...x, size: +(x.size * 2).toFixed(2), rects: x.rects.map(X2) })), marks: f.marks.map((m) => ({ ...m, rect: X2(m.rect) })), reds: f.reds,
      baselines: f.baselines, craft: cr, faults: vf, shares, hyphens: hyphenated(f.blocks) });
    const alt = (PG(n) || {}).alt || `⟦A44.${n}.alt⟧`;
    const sym = symbolize(pg.html);
    Object.assign(symbols, sym.symbols);
    const fr = frame({ w: W_PX, h: H_PX, html: sym.html, alt, layers: [], page: { id: spec.id, key, type } });
    views.push({ key, w: W_PX, h: H_PX, theme: 'light', alt, html: fr });
    reader_pages.push({ n, name: name_of(n), tone: /rp-prussian/.test(pg.html.slice(0, 200)) ? 'prussian' : /rp-dark/.test(pg.html.slice(0, 200)) ? 'charcoal' : 'newsprint', frame: fr, words: pg.words || '', png, bytes: fs.existsSync(dest) ? fs.statSync(dest).size : 0 });
    frames.push(fr);
    console.log(`  ${spec.id} ${key} (${name_of(n)}): ${f.baselines.length} blocks on their baselines${vf.length ? '' : ', all within 0.1 pt'}; ${f.words.length} word runs; frame ${fr.length.toLocaleString('en-US')} bytes; ${vf.length} fault(s); craft ${cr.length ? cr.length + ' note(s): ' + cr[0] : 'clean'}; soft hyphens: ${hyphenated(f.blocks).join(', ') || 'none'}`);
  }
  // ---- Rule 05.1 in print (DR-409, chat 15b; contract R15b-C1): the cover meets the three limits on its own; each part's
  // dark opener is that part's one dark panel; spreads are measured and reported; the twenty pages together hold Newsprint
  // at 60 to 85 percent. The build fails if the cover leaves a limit, a part holds two dark pages, any page passes 5 percent
  // red (above, page by page), or the booklet's Newsprint leaves 60 to 85. Every other share is printed as a fact.
  {
    const TONES = ['newsprint', 'charcoal', 'prussian', 'red'];
    const pct = (k, v) => (k === 'red' ? Math.round(v * 10000) / 100 : Math.round(v * 1000) / 10);
    const pool = (rs) => { const px = rs.reduce((a, x) => a + (x.shares.px || 0), 0) || 1;
      return Object.fromEntries(TONES.map((k) => [k, pct(k, rs.reduce((a, x) => a + ((x.shares.count || {})[k] || 0), 0) / px)])); };
    const line = (s) => `Newsprint ${s.newsprint}, Charcoal ${s.charcoal}, Prussian ${s.prussian}, red ${s.red} percent`;
    const ok = r05.filter((x) => x.shares && x.shares.count);
    const built = new Set(ok.map((x) => x.n));
    const ord = (words_all().order || []).filter((o) => o.n != null);
    const R = facts.rule_05_1 = { pages: [], spreads: [], parts: [], cover: null, booklet: null };
    const tag = `  ${spec.id} Rule 05.1 (DR-409):`;
    for (const x of ok) {
      const pn = (x.shares.panels || []).length;
      R.pages.push({ n: x.n, ground: x.ground, ...Object.fromEntries(TONES.map((k) => [k, x.shares[k]])), panels: pn });
      console.log(`${tag} page ${x.n} (${x.ground} ground): ${line(x.shares)}; ${pn} dark panel(s)`);
    }
    // spreads as the reader pairs them: page 1 alone, then each verso with the recto after it, a last verso alone
    const views_ = {};
    for (const x of ok) (views_[Math.floor(x.n / 2)] = views_[Math.floor(x.n / 2)] || []).push(x);
    for (const vs of Object.values(views_)) {
      if (vs.length < 2) continue;
      const s = pool(vs), ns = vs.map((x) => x.n);
      R.spreads.push({ pages: ns, ...s });
      console.log(`${tag} spread ${ns.join(' and ')}: ${line(s)}`);
    }
    // the parts: each act whose pages include an opener, counted only where the build drew every page of it
    const acts = {};
    for (const o of ord) if (o.act != null) (acts[o.act] = acts[o.act] || []).push(o);
    for (const [a, os] of Object.entries(acts)) {
      if (!os.some((o) => o.template === 'opener') || !os.every((o) => built.has(o.n))) continue;
      const ns = os.map((o) => o.n), dark = ok.filter((x) => ns.includes(x.n) && x.ground !== 'newsprint').map((x) => x.n);
      R.parts.push({ part: +a, pages: [Math.min(...ns), Math.max(...ns)], dark });
      console.log(`${tag} part ${a}, pages ${Math.min(...ns)} to ${Math.max(...ns)}: ${dark.length} dark page(s)${dark.length ? ' (' + dark.join(', ') + ')' : ''}`);
      if (dark.length > 1) faults.push(`Rule 05.1 (DR-409): part ${a}, pages ${Math.min(...ns)} to ${Math.max(...ns)}, holds ${dark.length} dark pages (${dark.join(', ')}); its opener is its one dark panel`);
    }
    // the cover, page 1: the three limits on its own
    const cv = ok.find((x) => x.n === 1 && ord.some((o) => o.n === 1 && o.template === 'cover'));
    if (cv) {
      const s = cv.shares, pn = (s.panels || []).length;
      const miss = [];
      if (!(s.newsprint >= 60 && s.newsprint <= 85)) miss.push(`Newsprint ${s.newsprint} percent, outside 60 to 85`);
      if (pn > 1) miss.push(`${pn} dark panels (${s.panels.map((p) => p.cls || p.color).join(', ')}), over one`);
      if (s.red > 5) miss.push(`red ${s.red} percent, over 5`);
      R.cover = { newsprint: s.newsprint, panels: pn, red: s.red, holds: !miss.length };
      console.log(`${tag} the cover, page 1: Newsprint ${s.newsprint} percent (60 to 85), ${pn} dark panel(s) (one at most), red ${s.red} percent (5 at most): ${miss.length ? 'leaves ' + miss.join('; ') : 'inside all three limits'}`);
      miss.forEach((m) => faults.push(`Rule 05.1 (DR-409): the cover, page 1: ${m}`));
    }
    // the booklet: every page of the running order drawn and measured
    if (ord.length && ord.every((o) => built.has(o.n))) {
      const s = pool(ok.filter((x) => ord.some((o) => o.n === x.n)));
      const holds = s.newsprint >= 60 && s.newsprint <= 85;
      R.booklet = { pages: ord.length, ...s, holds };
      console.log(`${tag} the booklet, ${ord.length} pages together: ${line(s)}; Newsprint ${holds ? 'inside' : 'outside'} 60 to 85`);
      if (!holds) faults.push(`Rule 05.1 (DR-409): the booklet's ${ord.length} pages together hold Newsprint at ${s.newsprint} percent, outside 60 to 85`);
    } else if (ok.length) console.log(`${tag} ${ok.length} of ${ord.length} pages drawn: the booklet, the parts and the cover are judged only where every page they hold is drawn; the shares above are facts`);
  }
  // ---- the reading PDF (AL15a-8, R15-C4): the pages in order at trim, tagged by Chromium from the pages' own markup, then
  // Engineer P's last step (tools/pdf_tags.py --write: the title shown, XMP, the PDF/UA marker, artifacts) and veraPDF
  if (exporting) {
    const title = rw('series.pdf_title');
    const own = [...new Set(r.pages.flatMap((pg) => pg.caps || []))].filter((x) => !/⟦/.test(x));
    // CE-16 (chat 15b): pdf_tags.py finds each run by its capitals, so two runs whose capitals match and whose own case differs
    // would both read as one of them; the build fails on such a pair rather than tag either wrongly
    const by_caps = {};
    for (const w of own) { const key = w.toUpperCase().replace(/\s+/g, ''); (by_caps[key] = by_caps[key] || new Set()).add(w.trim().replace(/\s+/g, ' ')); }
    for (const ws of Object.values(by_caps)) if (ws.size > 1) faults.push(`reading PDF: the capitalised runs ${[...ws].map((w) => `"${w}"`).join(' and ')} share their capitals, so pdf_tags.py would read them alike`);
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
    // PR-6 (chat 15b): each heading's own words, its lines joined by a space, for the bookmarks (Engineer P's heading_words, AX-6)
    const outline = await heading_words(p);
    await p.pdf({ path: dest, width: '8.5in', height: '11in', printBackground: true, tagged: true, outline: true, preferCSSPageSize: true, margin: { top: 0, right: 0, bottom: 0, left: 0 } });
    await p.close();
    // Engineer P's last step (print-parts.mjs reading_pdf: pdf_tags.py --write --ua): content outside the tags becomes an
    // artifact (the running foot and folio, which the page hides with aria-hidden, as pagination in the 74 pt band under the foot's hairline at 726, Engineer P's contract),
    // the XMP says PDF/UA-1, links get their words; then veraPDF's PDF/UA-1 checks
    const rp = reading_pdf(dest, { title, w: W_PX, h: H_PX, date: spec.export_date, actual: own.length ? own : null, outline: outline.length ? outline : null, foot_zone: 74, kern: [...KERN] });
    if (!rp.ok) faults.push(...rp.faults.map((x) => 'reading PDF, pdf_tags.py: ' + x));
    const tags = rp.report;
    const vr = verapdf(dest);
    const ua = vr.error ? { error: vr.error } : { compliant: vr.ok, failed_rules: vr.failed.map((x) => `${x.rule}: ${x.description} (${x.count})`) };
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
    // B27 (Apply 3; FE8-05, the design director's Spec 14), in the press file alone: where a dark page shares a side of a
    // sheet with a light one, its dark ground stops 4.5 pt short of the spine trim on all of the sheet's height, and the
    // strip from there to the spine edge, with the spine's bleed, takes Newsprint, as the facing page prints it. A fold
    // that drifts then shows a light edge beside a light page. In a booklet of N pages, page n shares its side with page
    // N + 1 - n; an even page's spine is its right edge and an odd page's its left. The proofs and the reading file keep
    // the full ground. The figure is the studio's starting figure; the printer's folding tolerance governs
    const LAP = 4.5, ORD = words_all().order || [], NP = ORD.length;
    const tone_of = (n) => (ORD.find((q) => +q.n === +n) || {}).tone || 'light';
    const lapped = [];
    const sheets = r.pages.map((pg) => {
      const g = ground(pg.html), lap = g !== 'newsprint' && NP >= 4 && NP % 2 === 0 && tone_of(NP + 1 - pg.n) === 'light';
      if (!lap) return `<div class="rp-sheet" style="background:var(--oa-color-surface-${g})">${pg.html}</div>`;
      lapped.push(pg.n);
      // the sheet is 630 by 810 pt with the trim 9 pt in: the dark box runs from the sheet's far edge to 4.5 pt short of
      // the spine trim; the page's own ground is taken off, so the box and the strip are the only grounds
      const box = verso(pg.n) ? `left:0;width:${r3(SYS.bleed + SYS.trim[0] - LAP)}pt` : `left:${r3(SYS.bleed + LAP)}pt;right:0`;
      return `<div class="rp-sheet rp-sheet-lap" style="background:var(--oa-color-surface-newsprint)"><i class="rp-lapground" aria-hidden="true" style="${box};background:var(--oa-color-surface-${g})"></i>${pg.html}</div>`;
    }).join('\n');
    const xf = path.join(dir, 'press.html');
    fs.writeFileSync(xf, export_html({ title, fonts: print_font_css(), tokens, kit_css: KIT_CSS.css || kit_css, body_css: r.css,
      // B27: the lapped sheets' grounds; and a light rule under 1 pt on a dark ground (the foot rule of a Charcoal page)
      // prints 1 pt wide, centred on its own line, in the ground's rule ink
      page_css: `@page{size:8.75in 11.25in;margin:0}.rp-sheet{position:relative;width:840px;height:1080px;overflow:hidden;break-after:page}.rp-sheet:last-child{break-after:auto}.rp-sheet>.rp{position:absolute;left:12px;top:12px}`
        + `.rp-lapground{position:absolute;top:0;bottom:0;display:block}.rp-sheet-lap>.rp.rp-dark{background:transparent !important}.rp-sheet .rp-dark .rp-foot-rule{height:1pt !important;margin-top:-0.125pt}`,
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
    facts.press_pdf = { file, report: pr.report, lapped_pages: lapped };
    if (lapped.length) console.log(`  ${spec.id} press PDF: the dark ground stops ${LAP} pt short of the spine on page(s) ${lapped.join(', ')} (B27)`);
    if (fs.existsSync(dest)) manifest.files.push({ file, spec: spec.id, platform: 'print.pdf_x4', format: 'pdf', pages: r.pages.length, size: '630 by 810 pt a page, TrimBox 9 9 621 801, BleedBox the page',
      note: 'the press file: PDF/X-4, CMYK through GRACoL2013UNC_CRPC3.icc, black-plate type overprinting (Engineer P\'s tools/press_pdf.py)' });
    const rep = pr.report || {};
    console.log(`  ${spec.id} press PDF: ${file}, ${fs.existsSync(dest) ? fs.statSync(dest).size.toLocaleString('en-US') + ' bytes' : 'not written'}; ${pr.faults.length} preflight fault(s)${pr.faults.length ? ': ' + pr.faults.slice(0, 3).join(' | ') : ''}${rep.vector_tac_max != null ? `; largest total ink ${rep.vector_tac_max}` : ''}`);
  }
  // ---- the rule plates' parts (hand-over 2.5, R15-C3; V33): each part view draws a page's named parts alone, from their own
  // markup, cropped to their box with the page's grid around it (pad pt), never the whole page a second time. The content
  // file names them: "parts": {"p01-masthead": {"page": 1, "parts": ["masthead", "numeral", "kicker", "title"], "pad": 18}}
  // each view's alt: the generator's (A44.view_alts, the editor's words) where it prints one, else the pacing strip's own
  const view_alt = (key) => { const v = (words_all().view_alts || {})[key] || (key === 'pacing' ? words_all().pacing_alt : null); if (v) return v; STANDS.push(`⟦A44.view_alts.${key}⟧`); return `⟦A44.view_alts.${key}⟧`; };
  const part_page = async (n, form) => {
    const pg = r.pages.find((x) => x.n === n);
    if (!pg) return null;
    if (!form) return pg;
    const P = { ...pg.P, form };
    // CR-M2 (chat 15b): a page drawn in another form for a rule plate (Rule 24.8's photograph form) is set, its lines read and
    // set again until a pass changes nothing, as the twenty pages are, and takes their collision test and their template
    // faults, so a head that runs onto its text fails the build
    let ctx = { faults: [], lines: {}, hyph: new Set(), anchors: {}, pass: 1, report: r.report }, html = '', f = null;
    const pf = path.join(dir, `form-${form}-p${String(n).padStart(2, '0')}.html`);
    for (let pass = 1; pass <= 4; pass++) {
      ctx.faults = [];
      html = await page(n, P, ctx);
      fs.writeFileSync(pf, export_html({ title: `${spec.id} page ${n}, ${form} form`, fonts, tokens, kit_css: KIT_CSS.css || kit_css, body_css: r.css, page_css: `.oa-app-art{position:relative;overflow:hidden;width:${W_PX}px;height:${H_PX}px}`, body: `<div class="oa-app-art">${html}</div>` }));
      const p = await browser.newPage({ viewport: { width: W_PX, height: H_PX } });
      await p.goto('file://' + pf, { waitUntil: 'load' });
      await p.evaluate(() => document.fonts.ready);
      f = await p.evaluate(page_facts);
      await p.close();
      const lines = {};
      for (const b of f.blocks) if (b.k) lines[b.k] = b.lines.length;
      if (JSON.stringify(lines) === JSON.stringify(ctx.lines)) break;
      ctx = { ...ctx, lines, pass: pass + 1 };
    }
    const inkish = (x, q) => { const e = 0.24 * x.size; return [q[0], q[1] + e, q[2], Math.max(0, q[3] - 2 * e)]; };
    for (const x of [...ctx.faults, ...collisions(f, html, inkish)]) faults.push(`page ${n} in its ${form} form: ${String(x).replace(/^page \d+: /, '')}`);
    return { ...pg, html };
  };
  for (const [key, def] of Object.entries(spec.parts || {})) {
    if (def.kind === 'pacing' || def.kind === 'system') continue;
    const pnums = def.pages || [def.page];
    const pgs = [];
    for (const pn of pnums) pgs.push(await part_page(pn, def.form));
    if (pgs.some((x) => !x)) { faults.push(`part view ${key}: page ${pnums.join(' and ')} is not drawn`); continue; }
    // keep each page's root and only the top-level children whose data-part is named (all of them for a whole page)
    const want = new Set(def.parts || []);
    const filtered = pgs.map((pg) => {
      const root = pg.html.match(/^<section\b[^>]*>/)[0];
      const kids = top_children(pg.html.slice(root.length, -'</section>'.length));
      const kept = def.whole ? kids : kids.filter((k) => want.has((k.match(/\sdata-part="([^"]+)"/) || [])[1]));
      return { kept: kept.length, html: root + kept.join('') + '</section>' };
    });
    if (filtered.some((x) => !x.kept)) { faults.push(`part view ${key}: page ${pnums.join(' and ')} draws none of ${[...want].join(', ')}`); continue; }
    // CR-M3 (chat 15b): every part a view names must be drawn, never only some of them
    if (!def.whole) {
      const got = new Set(filtered.flatMap((x) => top_children(x.html.slice(x.html.match(/^<section\b[^>]*>/)[0].length, -'</section>'.length)).map((k) => (k.match(/\sdata-part="([^"]+)"/) || [])[1])));
      const lost = [...want].filter((w) => !got.has(w));
      if (lost.length) { faults.push(`part view ${key}: page ${pnums.join(' and ')} draws no ${lost.join(', ')}`); continue; }
    }
    // RS-2 (chat 15b): a view that names "rows" keeps only its table's first rows, so the unit of room under the last kept
    // row's rule is empty and no later row is cut by the frame; the rows kept do not move
    if (def.rows) for (const x of filtered) x.html = x.html.replace(/(<tbody>)([\s\S]*?)(<\/tbody>)/, (m0, a0, body, c0) => a0 + (body.match(/<tr\b[\s\S]*?<\/tr>/g) || []).slice(0, def.rows).join('') + c0);
    const SW = W_PX * pgs.length;
    const part_html = `<div class="rp-spreadrow" style="display:flex;width:${SW}px">${filtered.map((x) => x.html).join('')}</div>`;
    const pf = path.join(dir, `part-${key}.html`);
    fs.writeFileSync(pf, export_html({ title: `${spec.id} ${key}`, fonts, tokens, kit_css: KIT_CSS.css || kit_css, body_css: r.css, page_css: `.oa-app-art{position:relative;width:${SW}px;height:${H_PX}px}`, body: `<div class="oa-app-art">${part_html}</div>` }));
    const p = await browser.newPage({ viewport: { width: SW, height: H_PX } });
    await p.goto('file://' + pf, { waitUntil: 'load' });
    await p.evaluate(() => document.fonts.ready);
    const box = await p.evaluate((until) => {
      const o = document.querySelector('.rp-spreadrow').getBoundingClientRect();
      let x0 = 1e9, y0 = 1e9, x1 = -1e9, y1 = -1e9;
      const SKIP = new Set(['rp-grp', 'rp-l6', 'rp-spreadrow', 'rp']);
      // B26 (Apply 3b): a span of B26 is a piece of its block's line, never a box of its own (an inline box stands taller
      // than its line where the leading is tight, so it would move the crop's edge)
      const take = (e) => { if ((e.tagName === 'SPAN' && e.attributes.length === 1 && /^letter-spacing:(?:0|-?[\d.]+em)$/.test(e.getAttribute('style') || ''))) return; if (!e.closest('svg') && String(e.getAttribute('class') || '').split(/\s+/).some((c) => SKIP.has(c))) return; const b = e.getBoundingClientRect(); if (b.width && b.height) { x0 = Math.min(x0, b.left - o.left); y0 = Math.min(y0, b.top - o.top); x1 = Math.max(x1, b.right - o.left); y1 = Math.max(y1, b.bottom - o.top); } };
      document.querySelectorAll('.rp > *').forEach((e) => { take(e); e.querySelectorAll('*').forEach((c) => { if (!c.closest('svg') || c.tagName.toLowerCase() === 'svg') take(c); }); });
      let found = true;
      if (until) { const u = document.querySelector(until); if (u) y1 = u.getBoundingClientRect().bottom - o.top; else found = false; }
      return [x0, y0, x1, y1, found];
    }, def.until || null);
    if (!box[4]) { await p.close(); faults.push(`part view ${key}: its crop's end, ${def.until}, is not on page ${pnums.join(' and ')}`); continue; }
    const pad = (def.pad ?? 18) * PX;
    let X = Math.max(0, Math.floor(box[0] - pad)), Y = Math.max(0, Math.floor(box[1] - pad));
    let X1 = Math.min(SW, Math.ceil(box[2] + pad)), Y1 = Math.min(H_PX, Math.ceil(box[3] + (def.until ? (def.until_pad != null ? def.until_pad * PX : 2) : pad)));
    if (def.whole) { X = 0; Y = 0; X1 = SW; Y1 = H_PX; }
    if (def.y) { Y = Math.round(def.y[0] * PX); Y1 = Math.round(def.y[1] * PX); }
    if (def.x_full) { X = 0; X1 = SW; }
    const Wd = X1 - X, Hd = Y1 - Y;
    // AX-3 (chat 15b): every run of words the crop draws, in drawing order, for its alt (D4-211, D4-299); the arrows between
    // the pillars are separators, not words. ED15c-2 (chat 15d): each piece with its boxes and its type, so the whole-run
    // rule (video-frame.mjs, line_runs) joins the pieces a line draws side by side in one style; a drawing's <text>
    // elements are each a run of their own (the map's page numbers sit close but name separate pages)
    const runs = await p.evaluate(([cx0, cy0, cx1, cy1]) => {
      const o = document.querySelector('.rp-spreadrow').getBoundingClientRect(), out = [], texts = new Map();
      const tw = document.createTreeWalker(document.querySelector('.rp-spreadrow'), NodeFilter.SHOW_TEXT);
      // B26 (Apply 3b; R15): a piece a kerning span cuts from its word joins the run before it (the pair after r; a display
      // apostrophe's pieces stay as FE8-14 left them here, joined by the whole-run rule), so an alt takes whole words
      const isK = (e) => !!e && e.nodeType === 1 && (e.tagName === 'SPAN' && e.attributes.length === 1 && /^letter-spacing:(?:0|-?[\d.]+em)$/.test(e.getAttribute('style') || ''));
      let kln = null;   // the text node the last run ends on
      const kjoin = (n, t) => {
        const last = out[out.length - 1];
        let kb = n.previousSibling; if (!kb && isK(n.parentNode)) kb = n.parentNode.previousSibling; while (kb && isK(kb)) kb = kb.lastChild;
        if (!(last && kb && kb === kln && (isK(n.parentNode) || isK(n.previousSibling)))) return false;
        const kr = document.createRange(); kr.selectNodeContents(n);
        const rects = [...kr.getClientRects()].filter((x) => x.width > 0.5 && x.height > 0.5).map((q) => [q.left - o.left, q.top - o.top, q.width, q.height].map((v) => Math.round(v * 100) / 100));
        if (t) last.text = (last.text + (/\s$/.test(kb.data) || /^\s/.test(n.data) ? ' ' : '') + t);
        if (rects.length) { const lr = last.rects[last.rects.length - 1], f = rects[0]; if (Math.abs(lr[1] - f[1]) < 0.5) { const x0 = Math.min(lr[0], f[0]), x1 = Math.max(lr[0] + lr[2], f[0] + f[2]); lr[0] = x0; lr[2] = x1 - x0; rects.shift(); } last.rects.push(...rects); }
        kln = n;
        return true;
      };
      for (let t = tw.nextNode(); t; t = tw.nextNode()) {
        const text = t.data.replace(/\u00ad/g, '').replace(/\s+/g, ' ').trim();
        if (kjoin(t, text)) continue;
        if (!text || t.parentElement.closest('.rp-sep, defs, symbol, title, desc')) continue;
        const r = document.createRange(); r.selectNodeContents(t);
        const qs = [...r.getClientRects()].filter((q) => q.width > 0.5 && q.height > 0.5);
        if (!qs.some((q) => q.left - o.left < cx1 && q.right - o.left > cx0 && q.top - o.top < cy1 && q.bottom - o.top > cy0)) continue;
        kln = t;
        const cs = getComputedStyle(t.parentElement), te = t.parentElement.closest('svg text');
        if (te && !texts.has(te)) texts.set(te, `text-${texts.size}`);
        out.push({ text, size: Math.round(parseFloat(cs.fontSize) * 100) / 100, weight: cs.fontWeight, color: cs.color, part: te ? texts.get(te) : null,
          rects: qs.map((q) => [q.left - o.left, q.top - o.top, q.width, q.height].map((v) => Math.round(v * 100) / 100)) });
      }
      return out;
    }, [X, Y, X1, Y1]);
    await p.close();
    const inner = `<div style="position:relative;width:${Wd}px;height:${Hd}px;overflow:hidden"><div style="position:absolute;left:${-X}px;top:${-Y}px">${part_html}</div></div>`;
    const sym = symbolize(inner);
    Object.assign(symbols, sym.symbols);
    let alt = view_alt(key);
    if (!/⟦/.test(alt)) {
      const miss = alt_misses(runs, alt);
      if (miss.length) alt = `${String(alt).trim().replace(/([^.?!”’)])$/, '$1.')} Its words: ${miss.map((x) => `“${x}”`).join('; ')}.`;
      const still = alt_misses(runs, alt);
      if (still.length) faults.push(`part view ${key}: the alt still lacks ${still.length} of the view's words (AX-3): ${still.slice(0, 4).map((x) => `"${x.slice(0, 40)}"`).join(', ')}`);
      if (miss.length) console.log(`  ${spec.id} ${key}: ${miss.length} run(s) the alt did not carry, appended (AX-3)`);
    }
    let fr = frame({ w: Wd, h: Hd, html: sym.html, alt, layers: [], page: { id: spec.id, key, type } });
    // a view with the baseline grid (Rule 24.2's p05-rail): a hairline on every unit and the columns, as an overlay its plate's
    // switch shows (lib.mjs's .oa-app-safe, the last child of the frame's drawing)
    if (def.grid) {
      const rows = [];
      for (let u = 1; u < 48; u++) { const y = u * SYS.b * PX - Y; if (y > 0 && y < Hd) rows.push(`<rect class="solid" x="0" y="${r3(y)}" width="${Wd}" height="0" stroke-width="1"/>`); }
      const n0 = pnums[0];
      const cols = Array.from({ length: 12 }, (_, i) => `<rect class="col" x="${r3(CX(n0, i + 1) * PX - X)}" y="0" width="${r3(SYS.col * PX)}" height="${Hd}"/>`);
      fr = fr.replace(/<\/svg><\/div>$/, `<g class="oa-app-safe" aria-hidden="true">${cols.join('')}${rows.join('')}</g></svg></div>`);
    }
    views.push({ key, w: Wd, h: Hd, theme: 'light', alt, html: fr });
    console.log(`  ${spec.id} ${key}: page ${pnums.join(' and ')}${def.form ? ` (${def.form} form)` : ''}'s ${def.whole ? 'whole page' : [...want].join(', ')}, ${Wd} by ${Hd} px from (${X}, ${Y}); frame ${fr.length.toLocaleString('en-US')} bytes`);
  }
  // the pacing strip (DD15a-3.4): the twenty pages in a row, each drawn from its own measured lines and marks as small blocks
  // (a picture of the booklet's rhythm, never the pages drawn again), 48 px a page, spreads paired with no gap, 8 px between
  // views, dark pages dark, each page's number under it at 13 px
  if (spec.parts && spec.parts.pacing && facts.views.length) {
    const PW = 48, k = PW / W_PX, PH = Math.round(H_PX * k), GAP = 8;
    let x = 0, prev = null, g = '';
    const ord = (words_all().order || []).filter((o) => facts.views.some((v) => v.page === o.n));
    const spans = {};   // CD-S11 (chat 15b): each view's pages and its x span, for the current-view bar under it
    for (const o of ord) {
      const v = facts.views.find((q) => q.page === o.n);
      const view = Math.floor(o.n / 2);
      if (prev !== null && view !== prev) x += GAP;
      prev = view;
      (spans[view] = spans[view] || { x0: x, x1: x, pages: [] }).pages.push(o.n);
      spans[view].x1 = x + PW;
      const dark = o.tone !== 'light', ground = o.tone === 'prussian' ? 'pr' : dark ? 'dk' : 'lt';
      const lines = v.words.flatMap((w) => w.rects.map((q) => [q[0] / 2, q[1] / 2, q[2] / 2, q[3] / 2, w.size / 2]));
      const r1 = (t) => Math.round(t * 10) / 10;
      const d = lines.map(([qx, qy, qw, qh, sz]) => { const hh = Math.max(0.5, sz * 0.62 * k); return `M${r1(x + qx * k)} ${r1((qy + qh * 0.62) * k - hh)}h${r1(qw * k)}v${r1(hh)}h${r1(-qw * k)}z`; }).join('');
      const m = v.marks.filter((mm) => mm.rect[2] * mm.rect[3] > 4000 * 4).map((mm) => { const q = mm.rect.map((t) => t / 2); return `M${r3(x + q[0] * k)} ${r3(q[1] * k)}h${r3(q[2] * k)}v${r3(q[3] * k)}h${r3(-q[2] * k)}z`; }).join('');
      g += `<rect class="rp-pc-${ground}" x="${r3(x)}" y="0" width="${PW}" height="${PH}"/>` + (m ? `<path class="rp-pc-mark-${ground}" d="${m}"/>` : '') + `<path class="rp-pc-ink-${ground}" d="${d}"/>`
        + `<text class="rp-pc-n" x="${r3(x + PW / 2)}" y="${PH + 17}">${o.n}</text>`;
      x += PW;
    }
    // CD-S11 (chat 15b): a 3 px bar under each view's numbers, shown by the reader's script (c-24-report-reader.js) under the
    // view the reader has open, so the strip marks where the reader stands
    for (const sp of Object.values(spans)) g += `<rect class="rp-pc-cur" data-oa-pages="${sp.pages.join(' ')}" x="${r3(sp.x0)}" y="${PH + 22}" width="${r3(sp.x1 - sp.x0)}" height="3"/>`;
    const Wd = Math.ceil(x), Hd = PH + 26;
    const html = `<svg class="rp-pacing" data-oa-pacing="${esc(spec.id)}" viewBox="0 0 ${Wd} ${Hd}" width="${Wd}" height="${Hd}" aria-hidden="true" style="display:block">${g}</svg>`;
    const alt = view_alt('pacing');
    const fr = frame({ w: Wd, h: Hd, html, alt, layers: [], page: { id: spec.id, key: 'pacing', type } });
    views.push({ key: 'pacing', w: Wd, h: Hd, theme: 'light', alt, html: fr });
    console.log(`  ${spec.id} pacing: ${ord.length} pages, ${Wd} by ${Hd} px; frame ${fr.length.toLocaleString('en-US')} bytes`);
  }
  // Rule 24.1's grid (hand-over 2.5, "system"): a verso and a recto as bare grids at 96 px to the inch: the bleed hatched,
  // the trim, the live line (36 pt), the mirrored margins, the twelve columns, the rail's three columns at the outside edge
  if (spec.parts && spec.parts.system) {
    const B = SYS.bleed * PX, PWp = W_PX, Wd = 2 * PWp + 2 * B, Hd = H_PX + 2 * B;
    // A2-EW-4 (Apply 3): the bleed takes its hatch by its own style, never by a rule in the shared style. The guide's build
    // gives every id in a specimen the specimen's name and renames the references it finds in that specimen's markup; a rule
    // in plates/report-page.css kept the bare id, so the hatch never drew on the guide's page (closing_checks.cjs, check 9)
    let g = `<rect class="rp-sys-bleed" style="fill:url(#rp-sys-hatch)" x="0" y="0" width="${r3(Wd)}" height="${r3(Hd)}"/>`;
    [2, 3].forEach((n, i) => {
      const ox = B + i * PWp, oy = B;
      g += `<rect class="rp-sys-page" x="${r3(ox)}" y="${r3(oy)}" width="${PWp}" height="${H_PX}"/>`;
      for (let c = 1; c <= 12; c++) {
        const rail = verso(n) ? c <= 3 : c >= 10;
        g += `<rect class="${rail ? 'rp-sys-rail' : 'rp-sys-col'}" x="${r3(ox + CX(n, c) * PX)}" y="${r3(oy + 36 * PX)}" width="${r3(SYS.col * PX)}" height="${r3(H_PX - 72 * PX)}"/>`;
      }
      g += `<rect class="rp-sys-live" x="${r3(ox + X0(n) * PX)}" y="${r3(oy + 36 * PX)}" width="${r3(LIVE_W * PX)}" height="${r3(H_PX - 72 * PX)}"/>`;
      g += `<rect class="rp-sys-safe" x="${r3(ox + 18 * PX)}" y="${r3(oy + 18 * PX)}" width="${r3(PWp - 36 * PX)}" height="${r3(H_PX - 36 * PX)}"/>`;
      g += `<rect class="rp-sys-trim" x="${r3(ox)}" y="${r3(oy)}" width="${PWp}" height="${H_PX}"/>`;
    });
    const html = `<svg class="rp-system" viewBox="0 0 ${r3(Wd)} ${r3(Hd)}" width="${r3(Wd)}" height="${r3(Hd)}" aria-hidden="true" style="display:block">`
      + `<defs><pattern id="rp-sys-hatch" width="8" height="8" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><rect width="2" height="8" class="rp-sys-hatchline"/></pattern></defs>${g}</svg>`;
    const alt = view_alt('system');
    const fr = frame({ w: Math.ceil(Wd), h: Math.ceil(Hd), html, alt, layers: [], page: { id: spec.id, key: 'system', type } });
    views.push({ key: 'system', w: Math.ceil(Wd), h: Math.ceil(Hd), theme: 'light', alt, html: fr });
    console.log(`  ${spec.id} system: a verso and a recto, ${Math.ceil(Wd)} by ${Math.ceil(Hd)} px; frame ${fr.length.toLocaleString('en-US')} bytes`);
  }
  // ---- the reader (DD15a-3, AL15a-1 to AL15a-7): every page's frame once, its words beside it, the controls; a plate view
  // the guide's hook places whole (data-oa-app-mode="reader"), whose script is the report reader's opt-in branch
  if (spec.guide && !spec.of && reader_pages.length) {
    const rh = reader_html(spec, reader_pages, r.total);
    views.push({ key: 'reader', w: 2 * W_PX, h: H_PX, theme: 'light', alt: rw('reader.heading'), html: rh });
    console.log(`  ${spec.id} reader: ${reader_pages.length} page(s), ${Buffer.byteLength(rh).toLocaleString('en-US')} bytes with every frame and words block; controls and words ${(Buffer.byteLength(rh) - reader_pages.reduce((a, x) => a + Buffer.byteLength(x.frame), 0)).toLocaleString('en-US')} bytes`);
  }
  stand_fault();
  // every view as drawn, kept beside the build's other working files (the out folder, never the plates), so a draft the
  // faults hold back can still be looked at and its reader walked
  // DD2-NF2, as kit-frame.mjs's build_views does (the strict build of 03:00 UTC: "A44 draws ... unlike another plate"): a
  // master another plate draws takes that plate's own string for its symbol, where the two differ only in how an empty SVG
  // element is closed, so the page carries one drawing under each id. Other plates are read with fs.promises, which the
  // kit's read record does not count: another plate is no input of this one
  const canon = {};
  if (o.plates && fs.existsSync(o.plates)) for (const f of fs.readdirSync(o.plates).filter((x) => /^a\d+\.json$/.test(x) && x !== `${spec.id.toLowerCase()}.json`).sort()) {
    try { for (const [k, v] of Object.entries(JSON.parse(await fs.promises.readFile(path.join(o.plates, f), 'utf8')).symbols || {})) if (!canon[k]) canon[k] = v; } catch (e) { /* a plate being written */ }
  }
  for (const [k, v] of Object.entries(symbols)) if (canon[k] && canon[k] !== v && self_close(canon[k]) === self_close(v)) symbols[k] = canon[k];
  fs.writeFileSync(path.join(dir, 'views-as-drawn.json'), JSON.stringify({ written: new Date().toISOString(), views, symbols, css: r.css }));
  // PR-9 (chat 15b): the measuring attributes (data-bl, data-artifact, data-template) serve the checks in Chromium, which have
  // run; no script or style on the guide's page reads them, so the plate's views and frames go without them
  const unmeasure = (h) => h.replace(/ data-(?:bl|artifact|template)="[^"]*"/g, '');
  const before = views.reduce((a, v) => a + Buffer.byteLength(v.html), 0);
  for (const v of views) v.html = unmeasure(v.html);
  for (let i = 0; i < frames.length; i++) frames[i] = unmeasure(frames[i]);
  console.log(`  ${spec.id}: the measuring attributes left the views: ${(before - views.reduce((a, v) => a + Buffer.byteLength(v.html), 0)).toLocaleString('en-US')} bytes saved (PR-9)`);
  facts.faults = faults;
  facts.held = held;
  if (held.length) {
    console.log(`  ${spec.id}: ${held.length} page fault(s) held while the content file says "craft": "warn" (a draft plate):`);
    held.forEach((x) => console.log('    held: ' + x));
  }
  const words_from = held.length ? `a draft: ${held.length} page fault(s) held ("craft": "warn" in ${spec.id}'s content file)` : r.words_from;
  return {
    faults, kit_css, sprite: identity_sprite(symbols),
    plates: [{ id: spec.id, html: plate({ id: spec.id.toLowerCase(), head: r.plate.head || spec.id, line: r.plate.line, css: r.css, frames }) }],
    guide: spec.guide ? { type, css: r.css, views, words_from, symbols, switch_words: r.switch_words, ...(r.words_records.length ? { words_records: r.words_records } : {}) } : null,
  };
}
