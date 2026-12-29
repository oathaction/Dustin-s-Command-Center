// Print piece renderer (chat 15, Engineer P; DD15a-4 in work/handoffs/phase-4/20261201_Chapter-24-25-Specs.md with the design
// director's chat 15 corrections, marked "(chat 15)"; AL15a-8 to AL15a-13; DV15a-11, DV15a-14; DV15-1 to DV15-3).
// Chapter 25's printed pieces, one content file each: A45 the one-page explainer (P01, two faces), A46 the letterhead (P02),
// A48 the event poster (P06), A49 the table tent (P07). The slides (A47) are renderers/slide-deck.mjs.
//
// Each piece draws on the print point scale of DD15a-1.5, the one report-page.mjs exports (STYLES, blo), placed by first
// baselines in points from the trim's top-left corner (1 pt = 4/3 px at 96 px to the inch). Every word comes from chapter
// 25's generator (phase4_ch25_build.py --page-words A45 and on, the editor's phase4_ch25_words.py); a word not written yet
// prints as its key in brackets, ⟦A45.front.pointer⟧, and is listed. Charts are the chart kit's own drawings at the print
// scale (k = 16.5 / 21 pt a kit px, DV15-2), never redrawn.
//
// Exports, for each piece: each face's proof PNG at 2x (1632 by 2112 px for Letter); the reading PDF, tagged, at trim, one
// page a face, through tools/pdf_tags.py; the press PDF, PDF/X-4 with 9 pt of bleed, through tools/press_pdf.py. Both PDFs
// set the static TrueType faces of tools/print_fonts.py (CR-11). The guide's plate: one frame a face, at 816 by 1,056 px.
//
// Content keys: id, type "print-piece", piece ("P01"...), faces (the faces to draw, in order), export_date, export_name,
// platform, plate_head, plate_line, chart_front, chart_back (the chart kit's ids), line_check ("fault" or "report").
//
// A producer's own piece (PR-3's print half, chat 15c, DR-418): a content file with an id from A90 to A99 and a "words" key
// carries its words itself, in the shape phase4_ch25_build.py --page-words A45 (A46, A48, A49) prints, the entry under its
// id or under the guide piece's id it was copied from, and this renderer reads them in place of chapter 25's generator and
// records no generator for them. Its chart ids (chart_front, chart_back) name a spec in the content file's folder first
// (s191.json), its dataset read from that folder too, else the chart kit's own. The explainer draws its two faces only (the
// grid view is the guide's). README.md, "A print piece"
import fs from 'fs';
import path from 'path';
import { spawnSync } from 'child_process';
import { ROOT, esc, mark, pair_r, plain_words } from '../lib.mjs';
import { build_views, chart_still, page_words } from './kit-frame.mjs';
import { STYLES, WORD_SPACE, blo, takes_pair, takes_word_space } from './report-page.mjs';
import { own_chart_still } from './own-chart.mjs';
import { whole_runs } from './video-frame.mjs';
import { drop_measures, heading_words, share_faults, print_font_css, press_pdf, reading_pdf, verapdf } from './print-parts.mjs';

export const type = 'print-piece';
export const GEN25 = 'work/build/scripts/phase-4/phase4_ch25_build.py';
const WORDMARK = 'work/build/assets/identity/wordmark/20261229_Wordmark-Display-Master.svg';   // cap line y 4, baseline y 104
// Apply 3b (C1, DR-492): in print the lockmark draws its smooth masters, the small one from 0.25 in (18 pt) and the display
// one from 0.50 in (36 pt, LOCKDP below)
const LOCKS = 'work/build/assets/identity/lockmark/20261229_Lockmark-Smooth-Small-Master.svg';
const PX = 4 / 3;
const K_PRINT = 16.5 / 21;          // DV15-2: pt a kit px
const BLEED = 9;
const r3 = (x) => Math.round(x * 1000) / 1000;
const U = (n) => r3(n * 16.5);
// DD15a-4.0: the single-sheet grid, twelve columns of 31 pt with 12 pt gutters from x 54 to 558
const SX = (c) => 54 + (c - 1) * 43;
const SPAN = (k) => k * 43 - 12;
const top_px = (st, bl) => r3(bl * PX - (ADHOC[st] ? blo_of(...ADHOC[st]) : blo(st)));
// styles a piece sets outside the scale's rows, as (size pt, leading pt, face): the ask's action line (DD15a-4.1, Inter 700
// at 14 pt on one unit). The baseline offset is report-page.mjs's blo() formula on these numbers
const FACE = { it: [0.96875, 0.24121], inter: [0.96875, 0.24121], lora: [1.00586, 0.27393] };
const ADHOC = { action: [14, 16.5, 'inter'] };
// DD15a-4.4 and 4.5: the sign scales of the poster (48 pt baseline) and the tent (18 pt baseline), as (face, weight, size,
// leading, tracking, caps, tabular)
const SIGN = {
  sdisplay: ['it', 800, 192, 192, -0.03], sdisplaym: ['it', 800, 272, 288, -0.03], sinfol: ['inter', 700, 96, 96, 0.03, false, true], sinfo: ['inter', 700, 64, 72, 0.03],
  sinfos: ['inter', 700, 48, 72, 0.03], skicker: ['inter', 700, 48, 48, 0.06, true], sread: ['inter', 400, 48, 72, 0],
  sheads: ['it', 800, 40, 48, -0.005], stext: ['inter', 400, 30, 48, 0], slabel: ['inter', 700, 30, 48, 0.06, true],
  sbring: ['inter', 400, 40, 48, 0], sph: ['inter', 400, 30, 36, 0],
  tdisplay: ['it', 800, 90, 90, -0.025], tinfo: ['inter', 700, 36, 36, 0.03], tkicker: ['inter', 700, 24, 36, 0.06, true],
  ttext: ['inter', 400, 24, 36, 0],
};
for (const [k, v] of Object.entries(SIGN)) ADHOC[k] = [v[2], v[3], v[0]];
// B26 (Apply 3b; Spec 17): the sign scale's title and section styles, whose lines take the pair after r, each with its own
// tracking. The agenda's heads (sheads) are set at H4's tracking, -0.005 em, and stay out, as H3 and H4 do
const SIGN_PAIR = { sdisplay: SIGN.sdisplay[4], sdisplaym: SIGN.sdisplaym[4], tdisplay: SIGN.tdisplay[4] };
function blo_of(size, lh, face) {
  const [a, d] = FACE[face], S = size * PX, L = lh * PX, ra = Math.round(a * S), rd = Math.round(d * S);
  return Math.floor((L - (ra + rd)) / 2) + ra;
}

// ------------------------------------------------------------------------------------------------- words
const STANDS = [];
// The fix turn (the accessibility lead's M1): a first label's word, in its own case, for the reading PDF's last step
// (pdf_tags.py --actual). The box sets the word in capitals by a style; a reader of the tags hears "Illustrative"
const ACTUAL = [];
// B26 (Apply 3b; R15, item 5): the source words of every block drawn with a kerning span, for pdf_tags.py --kern
const KERN = new Set();
let WORDS = null;
function words(id) {
  if (!WORDS) { try { WORDS = page_words(GEN25); } catch (e) { WORDS = {}; } }
  return WORDS[id] || {};
}
// PR-3 (chat 15c): a producer's content file (A90 to A99) with its own words, and its folder; set by render()
let OWN = null;
export function own_words(spec) {
  const w = spec.words || {};
  if (w[spec.id]) return w[spec.id];
  const ks = Object.keys(w);
  return ks.length === 1 && /^A\d\d$/.test(ks[0]) && w[ks[0]] && typeof w[ks[0]] === 'object' ? w[ks[0]] : w;
}
const at = (o, keys) => keys.reduce((v, k) => (v == null ? v : v[k]), o);
function wd(W, id, key) {
  const v = at(W, key.split('.'));
  if (v != null && v !== '' && !(Array.isArray(v) && !v.length)) return v;
  const k = `⟦${id}.${key}⟧`;
  STANDS.push(k);
  return k;
}

// ------------------------------------------------------------------------------------------------- type
const nbfig = (h) => h.replace(/(\S) (\d)/g, '$1 $2');       // DD15a-1.7.5: a figure never breaks from the word before it
const tx = (s) => nbfig(esc(s));
const chip = (w, cls = 'pp-chip') => `<span class="${cls}">${esc(w)}</span>`;
// a run list [{text, label}]: each label glued to its run's last word (AL15a-11, DD15a-2.1)
function runs(v, cls = 'pp-chip') {
  if (typeof v === 'string') return tx(v);
  if (!Array.isArray(v)) return '';
  return v.map((r) => {
    if (typeof r === 'string') return tx(r);
    const t = tx(r.text || '');
    if (!r.label) return t;
    const m = t.match(/^([\s\S]*?)(\S+)$/);
    return m ? `${m[1]}<span class="pp-glue">${m[2]}${chip(r.label, cls)}</span>` : t + chip(r.label, cls);
  }).join('');
}
const plain = (v) => (typeof v === 'string' ? v : Array.isArray(v) ? v.map((r) => (typeof r === 'string' ? r : `${r.text || ''}${r.label ? ` (${r.label})` : ''}`)).join('') : '');
// one text block placed by its first baseline: x and w in pt, bl the baseline in pt
function T(st, x, bl, w, html, o = {}) {
  const tag = o.tag || 'p';
  const at_ = (o.k ? ` data-k="${esc(o.k)}"` : '') + (o.attrs ? ' ' + o.attrs : '');
  // CR-S9 (chat 15b): a running-text block takes the editor's breaks. FE12-18 (Apply 3): a block that says `whole` takes
  // none, so every word in it stays whole and its right edge runs ragged (the explainer's three blocks)
  const body0 = o.k && !o.whole ? soft_hyphens(html) : html;
  // B26 (Apply 3b; Spec 17b, R15): the r alone in its span in the title, section and figure styles, last, on the markup being drawn
  const ptrack = STYLES[st] ? (takes_pair(STYLES[st]) ? STYLES[st].track : 0) : (SIGN_PAIR[st] || 0);
  const body = ptrack ? pair_r(body0, ptrack) : body0;
  if (body !== body0 && !/aria-hidden="true"/.test(o.attrs || '')) KERN.add(plain_words(body0));
  return `<${tag} class="pp-t pp-${st}${o.cls ? ' ' + o.cls : ''}" lang="en-US" data-bl="${r3(bl)}"${at_} style="left:${r3(x)}pt;top:${top_px(st, bl)}px;width:${r3(w)}pt${o.style ? ';' + o.style : ''}">${body}</${tag}>`;
}
// CR-S9, DD15-8 (chat 15b): a soft hyphen only at a break the editor's chapter 25 list allows (the generator's
// `hyphenation`, {word: the word with each allowed break as a hyphen}), only in a word of eight letters or more with four
// on each side, never in the block's last word; report-page.mjs's rule, so the two chapters break words alike
let HYPH = {};
function hyph_breaks(list) {
  const out = {};
  for (const [word, broken] of Object.entries(list || {})) {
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
  if (!Object.keys(HYPH).length) return html;
  const parts = html.split(/(<[^>]*>|&[#\w]+;)/);
  let li = -1, lo = -1;
  for (let i = parts.length - 1; i >= 0 && li < 0; i -= 1) {
    if (i % 2 || !/\p{L}/u.test(parts[i])) continue;
    li = i; lo = parts[i].search(/[\p{L}\u2019'\u00ad]+[^\p{L}]*$/u);
  }
  for (let i = 0; i < parts.length; i += 2) {
    parts[i] = parts[i].replace(/(?<![\p{L}\u00ad])\p{L}+(?![\p{L}\u00ad])/gu, (m, off) => {
      const at = HYPH[m.toLowerCase()];
      if (!at || (i === li && off >= lo)) return m;
      let s = m;
      for (const j of [...at].sort((a, b) => b - a)) s = s.slice(0, j) + '\u00ad' + s.slice(j);
      return s;
    });
  }
  return parts.join('');
}
// a rule: y its centre line in pt; from x over w pt; weight in pt; ink a token. Decoration: an artifact in the reading PDF
const RULE = (x, y, w, wt, ink, o = {}) => `<i class="pp-rule" aria-hidden="true" data-artifact="layout" style="left:${r3(x)}pt;top:${r3(y - wt / 2)}pt;width:${r3(w)}pt;height:${wt}pt;background:var(${ink})${o.style ? ';' + o.style : ''}"></i>`;
const VRULE = (x, top, h, wt, ink) => `<i class="pp-rule" aria-hidden="true" data-artifact="layout" style="left:${r3(x - wt / 2)}pt;top:${r3(top)}pt;width:${wt}pt;height:${r3(h)}pt;background:var(${ink})"></i>`;
function mk(rel, x, y, w, h, o = {}) {
  return mark(rel, { cls: `pp-mk${o.cls ? ' ' + o.cls : ''}`, label: o.label || null, red: o.red || null, attrs: `data-part="${o.part || 'mark'}"${o.artifact ? ` data-artifact="${o.artifact}"` : ''} style="left:${r3(x)}pt;top:${r3(y)}pt;width:${r3(w)}pt;height:${r3(h)}pt"` });
}

function style_css() {
  return Object.entries(STYLES).map(([k, s]) => `.pp-${k}{font-family:var(--oa-type-${s.tok}-font-family);font-style:${s.italic ? 'italic' : 'normal'};font-weight:${s.w};`
    + `font-size:${s.size}pt;line-height:${s.lh}pt;letter-spacing:${s.track}em;${takes_word_space(s.face, s.size) ? `word-spacing:${WORD_SPACE}em;` : ''}${s.caps ? 'text-transform:uppercase;' : ''}${s.tab ? 'font-variant-numeric:tabular-nums;' : ''}}`).join('\n');
}

const sign_css = () => Object.entries(SIGN).map(([k, [f, w, size, lh, tr, caps, tab]]) => `.pp-${k}{font-family:var(--oa-type-${f === 'it' ? 'title' : 'body'}-font-family);font-style:normal;font-weight:${w};font-size:${size}pt;line-height:${lh}pt;letter-spacing:${tr}em;${takes_word_space(f, size) ? `word-spacing:${WORD_SPACE}em;` : ''}${caps ? 'text-transform:uppercase;' : ''}${tab ? 'font-variant-numeric:tabular-nums;' : ''}}`).join('\n');

// chat 15c (AX-12): a sign label one step under its item on the sign scale (the design director's row "(chat 15b, AX-12)"):
// the 30 pt chip (.pp-chip-s) with every measure scaled by size / 30, so its padding, keyline and space keep their proportion;
// a rule for each size a piece sets (the venue's 48 pt, the date's 64), none for a size no piece sets
const SIGN_CHIPS = [48, 64];
const chip_sign = (size) => {
  const k = size / 30, n = (v) => r3(v * k);
  return `.pp-chip-s${size}{display:inline-block;box-sizing:content-box;margin-left:${n(18)}pt;padding:${n(6)}pt ${n(13.5)}pt ${n(3)}pt;border:${n(2)}pt solid var(--oa-color-border-strong-on-newsprint);font-family:var(--oa-type-label-font-family);font-style:normal;font-weight:700;font-size:${size}pt;line-height:${n(21.75)}pt;letter-spacing:0.06em;text-transform:uppercase;color:var(--oa-color-text-primary-on-newsprint);vertical-align:baseline;white-space:nowrap}`;
};
export function css() {
  return `
.pp-piece{position:relative;box-sizing:border-box;width:816px;height:1056px;overflow:hidden;background:var(--oa-color-surface-newsprint);color:var(--oa-color-text-primary-on-newsprint);font-kerning:normal;font-variant-ligatures:common-ligatures;font-feature-settings:"kern" 1,"liga" 1,"calt" 1;font-synthesis:none}
.pp-piece>*{position:absolute;margin:0}
.pp-piece p,.pp-piece h1,.pp-piece h2,.pp-piece h3,.pp-piece ol,.pp-piece li{margin:0;padding:0}
.pp-t{position:absolute;margin:0;display:block;white-space:normal;text-wrap:pretty;hyphens:manual;overflow-wrap:normal}
.pp-piece h1.pp-t,.pp-piece h2.pp-t{text-wrap:wrap}
${style_css()}
${sign_css()}
.pp-chip-s{display:inline-block;box-sizing:content-box;margin-left:18pt;padding:6pt 13.5pt 3pt;border:2pt solid var(--oa-color-border-strong-on-newsprint);font-family:var(--oa-type-label-font-family);font-style:normal;font-weight:700;font-size:30pt;line-height:21.75pt;letter-spacing:0.06em;text-transform:uppercase;color:var(--oa-color-text-primary-on-newsprint);vertical-align:baseline;white-space:nowrap}
${SIGN_CHIPS.map(chip_sign).join('\n')}
.pp-chip-t{display:inline-block;box-sizing:content-box;margin-left:12pt;padding:3.5pt 8pt 2pt;border:1.25pt solid var(--oa-color-border-strong-on-newsprint);font-family:var(--oa-type-label-font-family);font-style:normal;font-weight:700;font-size:18pt;line-height:13pt;letter-spacing:0.06em;text-transform:uppercase;color:var(--oa-color-text-primary-on-newsprint);vertical-align:baseline;white-space:nowrap}
.pp-b{display:inline-block;vertical-align:baseline}
.pp-ph{position:absolute;box-sizing:border-box;margin:0;border:2pt solid var(--oa-color-border-strong-on-newsprint)}
.pp-ph p{margin:0}
.pp-crop{position:absolute;display:block;background:var(--oa-color-border-strong-on-newsprint)}
.pp-flip{transform:rotate(180deg);transform-origin:50% 50%}
.pp-face{position:absolute;left:0;width:100%;overflow:hidden}
.pp-piece.pp-white{background:var(--oa-color-surface-white)}
.pp-rule{position:absolute;display:block}
.pp-flow p{margin:0}
.pp-flow p+p{margin-top:16.5pt}
.pp-flow .pp-close{margin-top:16.5pt}
.pp-flow .pp-sig{margin-top:49.5pt;font-weight:600}
.pp-flow .pp-sig+p{margin-top:0}
.pp-glue{white-space:nowrap}
.pp-chip{display:inline-block;box-sizing:content-box;margin-left:6pt;padding:2pt 4.5pt 1pt;border:0.75pt solid var(--oa-color-border-strong-on-newsprint);font-family:var(--oa-type-label-font-family);font-style:normal;font-weight:700;font-size:10pt;line-height:7.25pt;letter-spacing:0.06em;text-transform:uppercase;color:var(--oa-color-text-primary-on-newsprint);vertical-align:baseline;white-space:nowrap}
.pp-mk{position:absolute;display:block;overflow:visible;color:var(--oa-color-text-primary-on-newsprint);--amp:var(--oa-color-identity-signature-on-newsprint);--lever:var(--oa-color-identity-signature-on-newsprint);--link:var(--oa-color-palette-stone)}
.pp-right{text-align:right}
.pp-foot{display:flex;align-items:baseline;justify-content:space-between;white-space:nowrap}
.pp-ask{position:absolute;box-sizing:border-box;border:0.75pt solid var(--oa-color-border-strong-on-newsprint)}
.pp-ask-band{position:absolute;left:0;right:0;top:0;background:var(--oa-color-action-ask-fill-on-newsprint);box-shadow:inset 0 -0.75pt var(--oa-color-border-strong-on-newsprint)}
.pp-action{font-family:var(--oa-type-body-font-family);font-style:normal;font-weight:700;font-size:14pt;line-height:16.5pt;letter-spacing:0}
.pp-chart{display:block}
.pp-chart .oac-svg{display:block;max-width:none}
.pp-piece .pp-chart{--oa-chart-color-secondary:var(--oa-chart-color-label-on-newsprint)}
.pp-stand{box-sizing:border-box;border:0.75pt dashed var(--oa-color-border-strong-on-newsprint);display:flex;align-items:center;justify-content:center}
.pp-ev{display:block;white-space:nowrap}
.pp-ev .pp-evchip{display:inline-block;padding:2pt 4.5pt 1pt;line-height:7.25pt;background:var(--oa-chart-color-chip-fill-on-newsprint);color:var(--oa-chart-color-chip-label-on-newsprint);vertical-align:baseline}
.pp-ev .pp-evgrade{margin-left:6pt;line-height:13.75pt;white-space:normal}
.pp-cols{column-count:2;column-gap:12pt;column-fill:balance}
.pp-gloss{display:grid;grid-template-columns:246pt 246pt;column-gap:12pt}
.pp-gloss .pp-gl{margin:0}
.pp-gloss .pp-gl+.pp-gl{margin-top:0}
.pp-gl b{font-weight:600}
.pp-phflow p{margin:0}
.pp-phflow p+p{margin-top:12pt}
.pp-backflow .pp-sources{margin-top:5.5pt}
.pp-cols p+p{margin-top:13.75pt}
.pp-sources.pp-cols p+p{margin-top:0}
.pp-sources.pp-cols{widows:1;orphans:1}
.pp-sources p{margin:0}
.pp-sources p+p{margin-top:0}
.pp-sp{word-spacing:calc(6pt - 0.1825em)}
.pp-meaning{font-weight:400;font-size:30pt;line-height:30pt;letter-spacing:0;text-transform:none}
.pp-inl{display:inline;margin:0}
.pp-z{display:inline-block;width:0;white-space:pre}
.pp-phflow.pp-phsolid p+p{margin-top:0}
.pp-vh{position:absolute;width:1px;height:1px;overflow:hidden;clip-path:inset(50%);white-space:nowrap}
`;
}

// ------------------------------------------------------------------------------------------------- charts
const KCSS = { css: '' };
const facts_front = {};
const NOTES = [];   // layout faults a provisional build reports and places (content file "provisional": true)
async function kit_chart(id, kit_px, faults) {
  // PR-3 (chat 15c): a producer's chart spec in the content file's folder comes first, its dataset read from that folder
  const own_sp = OWN && id ? path.join(OWN.dir, `${String(id).toLowerCase()}.json`) : null;
  if (own_sp && fs.existsSync(own_sp)) {
    const d = await own_chart_still(own_sp, kit_px, OWN.dir);
    KCSS.css = d.css;
    const nosrc = Array.isArray(d.spec.show) && !d.spec.show.includes('source');
    faults.push(...d.faults.filter((x) => !(nosrc && /wrote no source (line|block)/.test(x))).map((x) => `${id} at ${kit_px} kit px: ${x}`));
    return d;
  }
  if (!id || !fs.existsSync(path.join(ROOT, 'work/build/chart-kit/specs', `${String(id).toLowerCase()}.json`))) {
    STANDS.push(`⟦chart ${id || 'to come'}⟧`);   // a stand-in until the data lead's spec lands; the plate is provisional
    return null;
  }
  const d = await chart_still(String(id).toLowerCase(), kit_px);
  KCSS.css = d.css;
  // a spec that shows no source (the tracker: its record is the page's check line) asks for no source block
  const nosrc = Array.isArray(d.spec.show) && !d.spec.show.includes('source');
  faults.push(...d.faults.filter((x) => !(nosrc && /wrote no source (line|block)/.test(x))).map((x) => `${id} at ${kit_px} kit px: ${x}`));
  return d;
}
function place_chart(d, x, top, alt, k = K_PRINT) {
  const wpt = r3(d.w * k), hpt = r3(d.h * k);
  let svg = d.svg.replace(/<svg\b/, `<svg style="width:${wpt}pt;height:${hpt}pt"`);
  svg = svg.replace(/\s(role|aria-labelledby|aria-describedby|aria-label|aria-hidden)="[^"]*"/g, '').replace(/<title>[\s\S]*?<\/title>|<desc>[\s\S]*?<\/desc>/g, '')
    .replace(/<svg\b/, `<svg role="img" aria-label="${esc(alt || d.spec.alt)}"`);
  return { html: `<div class="pp-chart oa-surface-newsprint" data-part="chart" style="left:${r3(x)}pt;top:${r3(top)}pt;width:${wpt}pt;height:${hpt}pt">${svg}</div>`, h: hpt };
}
const stand = (id, x, top, w, h, what) => `<div class="pp-stand" data-part="chart" style="left:${r3(x)}pt;top:${r3(top)}pt;width:${r3(w)}pt;height:${r3(h)}pt"><span class="pp-caption">${esc(`⟦chart ${id}: ${what}⟧`)}</span></div>`;

// ------------------------------------------------------------------------------------------------- P01, the explainer
// DD15a-4.0: Rule 08.2's footer on a single sheet. The lockmark's smooth small master at 0.25 in (18 pt), its centre on the
// caption's capitals, 9 pt, the tagline; at the right the web address and its label. An artifact in the reading PDF
function sheet_foot(W, id, pre = 'front.', date = false) {
  const cap = 10 * 0.7275, y0 = 742.5 - cap / 2 - 9;
  return RULE(54, U(44), 504, 0.75, '--oa-color-border-hairline-on-newsprint')
    + mk(LOCKS, 54, y0, 18, 18, { red: 'signature', part: 'lockmark', artifact: 'pagination', label: null })
    + T('caption', 81, U(45), 240, tx(wd(W, id, pre + 'foot.tagline')), { attrs: 'data-part="foot" data-artifact="pagination"', style: 'white-space:nowrap' })
    + T('caption', 558 - 300, U(45), 300, (date ? `${tx(wd(W, id, pre + 'foot.date'))}<span style="margin-left:12pt">` : '') + runs(wd(W, id, pre + 'foot.address')) + (date ? '</span>' : ''),
      { cls: 'pp-right', attrs: 'data-part="foot" data-artifact="pagination"', style: 'white-space:nowrap' });
}

async function p01_front(spec, W0, faults) {
  const id = spec.id, W = W0.front || {};
  const F = (k) => wd(W0, id, `front.${k}`);
  let h = '';
  // the masthead, L7 (Rule 03.6): the wordmark's display master at cap height 16.5 pt, baseline 66; 12 pt; a 0.75 pt
  // Charcoal hairline 16.5 pt tall on the capitals; 12 pt; the word in Inter 600 capitals at 10 pt
  const k = 16.5 / 100, wmw = r3(978.31 * k);
  const read = plain(F('masthead_read_aloud'));
  h += mk(WORDMARK, 54, 66 - 104 * k, wmw, 108 * k, { red: 'signature', part: 'masthead', label: read });
  const hx = 54 + wmw + 12;
  h += VRULE(hx, 49.5, 16.5, 0.75, '--oa-color-border-strong-on-newsprint');
  const word = W.masthead || (read.includes(', ') ? read.split(', ').pop() : F('masthead'));
  h += T('label', hx + 12, 66, 120, tx(word), { cls: 'pp-masthead-word', attrs: 'aria-hidden="true" data-part="masthead"', style: 'font-weight:600;letter-spacing:0.06em' });
  // ED15-1 (addendum 7.2): the short line above the headline is its kicker, in the label style, opening with the content
  // label ("Explainer · Reform 101"); the masthead keeps no series line and the date moves to the foot
  h += T('label', 54, U(6), 504, runs(W.kicker || F('kicker')), { attrs: 'data-part="kicker"' });
  h += RULE(54, 82.5, 504, 0.75, '--oa-color-border-hairline-on-newsprint');
  h += T('headline', 54, U(8), 504, tx(F('headline')), { tag: 'h1', attrs: 'data-part="headline"', style: 'white-space:nowrap' });
  // B28 (Apply 3; FE3-12, Spec 11): the deck takes the twelve columns, as the headline over it does, and holds two lines
  h += T('intro', 54, 165, 504, tx(F('standfirst')), { k: 'standfirst', attrs: 'data-part="standfirst"' });
  CHECKS.push({ sel: '[data-k="standfirst"]', last_max: 187, what: 'the deck (two lines)' });
  const blocks = Array.isArray(W.blocks) && W.blocks.length ? W.blocks : [0, 1, 2].map((i) => ({ label: `⟦${id}.front.blocks.${i}.label⟧`, text: `⟦${id}.front.blocks.${i}.text⟧` }));
  blocks.forEach((b, i) => {
    const x = SX(1 + 4 * i);
    // the editor's block 03 (02:35 UTC): one Illustrative label for the whole block, its chip on the block label's line
    // (`label_chip`), glued to the label's last word so it never starts a line alone (AL15a-11, DD15a-2.1)
    // chat 15b (DR-414): block 01 gained the Question 3 line, so the blocks start one unit higher (labels U 13, words U 14;
    // DD15a-4.1 set U 14 and U 15), the labels 27.5 pt under the standfirst's last baseline (187), and the blocks still end
    // two units over the pointer
    // B11 (Apply 3; FE12-02, the design director's Spec 10, the accessibility lead's R5): a block whose words hold the first
    // label's meaning (`label_meaning`, with `label_chip`) sets its label alone; under it, in the caption style on two lines
    // (231 and 244.75), the boxed word, a colon and the meaning, one paragraph; and its text starts two units lower, on 264.
    // The block still ends by unit 23, so it holds eight lines
    const first = !!(b.label_chip && b.label_meaning);
    h += T('label', x, U(13), SPAN(4), b.label_chip && !first ? runs([{ text: b.label, label: b.label_chip }]) : tx(b.label), { tag: 'h2', attrs: 'data-part="block-label"' });
    if (first) {
      // the fix turn (L9, M1): the colon in one unbreakable run with the boxed word, the meaning after a space
      h += T('caption', x, U(14), SPAN(4), `<span class="pp-glue"><span class="pp-chip" style="margin-left:0">${esc(b.label_chip)}</span>:</span>${tx(' ' + b.label_meaning)}`, { attrs: 'data-part="label-meaning"' });
      ACTUAL.push(String(b.label_chip));
      CHECKS.push({ sel: '[data-part="label-meaning"]', last_max: U(14) + 13.75, what: 'the first label and its meaning (two lines)' });
    }
    h += T('body', x, first ? U(16) : U(14), SPAN(4), runs(b.text), { k: `blocks.${i}`, whole: true, attrs: 'data-part="block"' });
  });
  // chat 15b (CR-S5): one more unit above the tracker head. The front has none to spare below it (the ask card ends on 708,
  // the foot zone starts at 709.75), so the pointer moves up to U 25, two units over the tracker head; every block must end
  // one unit above it, by U 23 (a build fault past it), as the editor's words now do (379.5 at most)
  const POINTER = U(25);
  h += T('caption', 54, POINTER, SPAN(8), tx(F('pointer')), { attrs: 'data-part="pointer"' });
  blocks.forEach((b, i) => CHECKS.push({ sel: `[data-k="blocks.${i}"]`, last_max: POINTER - 33, what: `block 0${i + 1}` }));
  // the tracker (DV15a-14, S107): its head (the bill and its label in H4, the step in body strong), the kit's drawing of the
  // six steps, the hearing line in body with its hard break, the check date in caption
  const t = W.tracker || {};
  // chat 15b (CR-S5): the space after the bill's label chip measures the chip's own 6 pt before it (Inter Tight 800's space is
  // 0.1875 em, less 0.005 em of tracking; word-spacing makes up the rest), so the chip stands centred between its neighbours
  h += T('h4', 54, U(27), 504, `${runs(t.bill || F('tracker.bill'))}<span class="pp-step"><span class="pp-sp"> </span>${tx(t.step || F('tracker.step'))}</span>`, { tag: 'h2', attrs: 'data-part="tracker-head"' });
  CHIPS.push({ sel: '[data-part="tracker-head"] .pp-chip', what: 'the tracker head\u2019s chip' });
  // FE8-15 (Apply 3; the data lead's Contract 4): the tracker's pitch is two grid columns, 86 pt, so its steps 1, 3 and 5
  // start on the three blocks' left edges (54, 226 and 398 pt). The kit draws a sixth of its width a step and rounds a width
  // to a whole kit px, so the piece asks for 656 kit px (it asked for the live width, 641, a pitch of 83.94 pt) and places
  // the drawing exactly six pitches wide, 516 pt: 516 / 656 pt a kit px for this drawing alone, where the print scale is
  // 16.5 / 21, so its 13 px type sets at 10.226 pt in place of 10.214. The whole px under six pitches, never the one over:
  // at 657 "First chamber" fits one line where "Committee vote" and "Second chamber" take two, and at 656 the three break
  // alike, as they do today (the data lead's reading, 21:30 UTC). The drawing's box ends at 570 pt; its last step's words
  // end inside the live width, which the live-area check reads as it reads every word
  const TRACK_PT = 6 * (SX(3) - SX(1)), TRACK_PX = Math.floor(TRACK_PT / K_PRINT);
  const d = spec.chart_front ? await kit_chart(spec.chart_front, TRACK_PX, faults) : null;
  let foot = 507.5;
  if (d) {
    const c = place_chart(d, 54, 455.5, d.spec.alt, TRACK_PT / d.w);
    h += c.html;
    foot = 455.5 + c.h;
  } else h += stand(spec.chart_front || 'S107', 54, 455.5, 504, 52, 'the six steps of H.99011, from the data lead');
  // DD15a-4.1 sets the hearing line on 528 under a 52 pt drawing; it follows the drawing's foot by the first unit 16.5 pt
  // or more under it, wherever the kit's drawing ends. The editor's fix round (ED15-R4) cut the hearing sentence: where the
  // words hold none, the check line takes its place
  let lb = Math.max(528, Math.ceil((foot + 16.5) / 16.5) * 16.5);
  facts_front.tracker = { drawing_foot_pt: r3(foot), first_bl: lb };
  if (Array.isArray(t.hearing) && t.hearing.length) {
    h += T('body', 54, lb, 504, t.hearing.map(tx).join(' <br>'), { attrs: 'data-part="hearing"' });
    lb += 16.5 * t.hearing.length + 16.5;
  }
  h += T('caption', 54, lb, 504, runs(t.checked || F('tracker.checked')), { attrs: 'data-part="checked"' });
  // the ask (DD15a-2.1's form): keyline round the card, the wordless band one unit tall with its Charcoal foot rule, 12 pt
  // of padding, the label, the text with its label, the action line in Inter 700 at 14 pt. The creative director's change 6
  // (addendum 7.3): the card's top sits one unit under the last text line above it, never over text; its rows keep their
  // places inside it (DD15a-4.1: band 16.5 pt, label +36, text +52.5, action +99, foot +114)
  const ct = Math.ceil((lb + 16.5) / 16.5 - 1e-9) * 16.5;
  facts_front.ask_top = ct;
  const y = W.your_move || {};
  h += `<div class="pp-ask" data-part="ask" style="left:54pt;top:${r3(ct)}pt;width:504pt;height:114pt"><i class="pp-ask-band" aria-hidden="true" data-artifact="layout" data-red="working" data-red-job="the step a reader can take" style="height:16.5pt"></i></div>`;
  // chat 15b (ST-5): the card's one Illustrative label at its head, glued to the label's last word, when the editor's words
  // give it (`your_move.label_chip`), as block 03's label takes `label_chip`
  const yl = y.label || F('your_move.label');
  h += T('label', 66, ct + 36, 480, y.label_chip ? runs([{ text: yl, label: y.label_chip }]) : tx(yl), { tag: 'h2', attrs: 'data-part="ask-label"' });
  h += T('body', 66, ct + 52.5, 480, runs(y.text || F('your_move.text')), { k: 'ask', attrs: 'data-part="ask-text"' });
  h += T('action', 66, ct + 99, 480, tx(y.action || F('your_move.action')), { attrs: 'data-part="ask-action"' });
  h += sheet_foot(W0, id, 'front.', true);   // ED15-1: the issue's date in the foot
  return h;
}

async function p01_back(spec, W0, faults) {
  const id = spec.id, B = W0.back || {};
  const F = (k) => wd(W0, id, `back.${k}`);
  let h = '';
  // PR-3 (chat 15c): the back's kicker takes a run list as the front's does, so a producer's piece sets its one Illustrative
  // label there (DR-360); a plain string draws as before
  h += T('label', 54, U(3), 504, runs(F('kicker')), { tag: 'h2', attrs: 'data-part="kicker"' });
  h += `<div class="pp-t pp-ev pp-caption" data-bl="66" data-part="evidence" style="left:54pt;top:${top_px('caption', 66)}px;width:504pt"><span class="pp-evchip pp-label">${tx(F('evidence_label'))}</span><span class="pp-caption pp-evgrade">${tx(F('grade_line'))}</span></div>`;
  // EP15-2 (the design director's re-fit, chat 15): the head one unit higher, chart title 99, measure 148.5, guide 181.5
  h += T('h4', 54, U(6), 504, tx(F('chart_title')), { tag: 'h2', attrs: 'data-part="chart-title"' });
  h += T('caption', 54, U(9), 504, tx(F('measure_line')), { attrs: 'data-part="measure"' });
  h += T('body', 54, U(11), 504, tx(F('reading_guide')), { k: 'reading_guide', attrs: 'data-part="reading-guide"' });
  const d = spec.chart_back ? await kit_chart(spec.chart_back, 641, faults) : null;
  let foot_y = 462;
  // the second pass (chat 15b, DR-414): the Question 3 record's own line needs a unit, so S106 starts on U 14 (was U 15), one
  // unit under the reading guide's third line (the collision check faults it if the guide ever takes a fourth)
  const CT = U(14);
  if (d) { const c = place_chart(d, 54, CT, B.chart_alt || d.spec.alt); h += c.html; foot_y = CT + c.h; }
  else h += stand(spec.chart_back || 'S106', 54, CT, 504, 198, 'the six primary types, from the data lead');
  // the creative director's change 7 (addendum 7.3): the types' definitions as a two-column glossary, columns 1 to 6 and
  // 7 to 12, each term in bold (the bars' own names, as the editor's notes open each definition with them); then the
  // Louisiana note and the sources in two balanced columns. One flow from the first unit 33 pt under the drawing's foot, so
  // the sources always follow the glossary on the fine grid (13.75 pt lines, 5.5 pt between entries, 27.5 pt between blocks)
  // chat 15b (DR-414): the source block grew by the Question 3 record, so the flow starts on the first unit 16.5 pt or more
  // under the drawing's foot (was 33), and the sources follow the definitions 5.5 pt under them (was 13.75)
  const nb = Math.ceil((foot_y + 16.5) / 16.5 - 1e-9) * 16.5;
  const notes = String(B.notes || F('notes'));
  const labels = (B.bars || []).map((b) => b.label);
  const entries = [];
  let rest = notes;
  for (let i = 0; i < labels.length; i++) {
    const at = rest.indexOf(`${labels[i]}: `);
    const nx = i + 1 < labels.length ? rest.indexOf(`${labels[i + 1]}: `, at + 1) : -1;
    if (at < 0) { entries.length = 0; break; }
    entries.push([labels[i], rest.slice(at + labels[i].length + 2, nx < 0 ? undefined : nx).trim()]);
  }
  const half = Math.ceil(entries.length / 2);
  const col = (es) => es.map(([term, def]) => `<p class="pp-gl"><b>${tx(term)}:</b> ${tx(def)}</p>`).join('');
  const glossary = entries.length
    ? `<div class="pp-gloss"><div>${col(entries.slice(0, half))}</div><div>${col(entries.slice(half))}</div></div>`
    : `<p>${tx(notes)}</p>`;
  h += `<div class="pp-t pp-caption pp-backflow" data-bl="${nb}" data-part="notes" style="left:54pt;top:${top_px('caption', nb)}px;width:504pt">`
    // chat 15b (ST-2, CR-S6): the definitions stay one band across both columns; the Louisiana note and then the source line
    // follow it at the full measure, one block each, so the source reads in one order and each retrieved date stays with
    // its record (the balanced columns split the source mid-sentence under the note)
    // DR-414 (chat 15b, the second pass): the front's Question 3 record on its own line after the source line
    // chat 15c (CD-S15): measured and kept. In the glossary's two columns (246 pt), one paragraph a citation and a column
    // breaking only between citations, the note and the sources take 16 lines in the taller column (11 and 16 as built,
    // ending 44 pt into the foot zone); run on inside each column, the best whole-citation split takes about 15 by those
    // lines, against the 13 lines of the full measure, where the back has about 9 pt left above the foot zone (Not fixed)
    // B28 (Apply 3; FE8-11, the design director's Spec 11): the Louisiana note, the source line and the Question 3 record in
    // two balanced columns of 246 pt at the caption's 10/13.75, under the glossary's own two columns and on its 12 pt gutter.
    // The paragraphs run on with no space between them, so the columns balance by lines: the note; the source line up to "Our
    // count from"; the source line from there; the Question 3 record; then the note on what is on the record, its first
    // sentence alone (two lines are all the block has before the foot zone). The right column may open in mid-sentence
    + glossary + (() => {
      const src = String(F('source_line')), cut = src.indexOf('Our count from');
      const parts = [F('louisiana_note'), ...(cut > 0 ? [src.slice(0, cut).trim(), src.slice(cut)] : [src]), ...(B.front_source_line ? [B.front_source_line] : []),
        ...(B.record_note ? [(String(B.record_note).match(/^.*?[.!?](?=\s|$)/) || [String(B.record_note)])[0]] : [])];
      return `<div class="pp-sources pp-cols" data-part="sources">${parts.map((t) => `<p>${tx(t)}</p>`).join('')}</div></div>`;
    })();
  // the caption's line box keeps 3.25 pt under its baseline (10/13.75: the baseline 10.5 pt under the line's top)
  CHECKS.push({ sel: '[data-part="sources"]', last_max: 709.75, foot_under: 3.25, what: 'the back\u2019s notes (the foot zone starts on 709.75)' });
  // DD15a-4.1: the back's foot is face A's
  h += sheet_foot(W0, id, B.foot ? 'back.' : 'front.', true);
  return h;
}


// ------------------------------------------------------------------------------------------------- P02, the letterhead
// DD15a-4.2: bare white stock, no flood and no bleed; L1's display master at cap height 13.75 pt; the masthead block right;
// the date, the salutation, the paragraphs, the close and the signature in one flow on the 16.5 pt grid from 214.5 (one empty
// line between paragraphs, 33 pt to the close, 49.5 pt left for a hand signature), the text area to 660; Rule 08.2's footer
async function p02_sheet(spec, W, faults) {
  const id = spec.id;
  let h = '';
  const k = 13.75 / 100;
  h += mk(WORDMARK, 54, 66 - 104 * k, r3(978.31 * k), 108 * k, { red: 'signature', part: 'wordmark', label: plain(wd(W, id, 'wordmark_read_aloud')) });
  const mh = Array.isArray(W.masthead) ? W.masthead : [[{ text: `⟦${id}.masthead.0⟧` }], [{ text: `⟦${id}.masthead.1⟧` }]];
  h += T('caption', 558 - 280, 52.25, 280, mh.map((x) => runs(x)).join(' <br>'), { cls: 'pp-right', attrs: 'data-part="masthead"' });
  h += T('body', 54, U(9), SPAN(9), tx(wd(W, id, 'date')), { attrs: 'data-part="date"' });
  // B28 (Apply 3; FE8-17, the design director's Spec 13, the accessibility lead's R8): the inside address under the date at
  // the left margin, one empty line under it, from 181.5, a line a unit, four lines at most, one paragraph with a break a
  // line and its one Illustrative label glued to its last word; then one empty line, the salutation; then the letter two
  // units under the salutation. With no inside address in the words, the salutation and the letter keep 181.5 and 214.5
  const ia = W.inside_address && Array.isArray(W.inside_address.lines) && W.inside_address.lines.length ? W.inside_address : null;
  const ial = ia ? ia.lines.length : 0, sal = ia ? 181.5 + ial * 16.5 + 16.5 : 181.5, let_bl = sal + 33;
  if (ia) {
    if (ial > 4) faults.push(`the inside address holds ${ial} lines; the letter sets four at most (B28)`);
    // The fix turn (the accessibility lead's M3): the address is one paragraph whose lines are bare text with a break between
    // them and no element round a line, so the reading PDF's last step gives it a space at each line's end; its label is the
    // next paragraph, set inline after the last line's last word
    h += T('body', 54, U(11), SPAN(9), `<p class="pp-inl" role="paragraph">${ia.lines.map(tx).join('<span class="pp-z"> </span><br>')}</p>` + (ia.label ? `<p class="pp-inl" role="paragraph">${chip(ia.label, 'pp-chip')}</p>` : ''), { tag: 'div', attrs: 'data-part="inside-address"' });
    CHECKS.push({ sel: '[data-part="inside-address"]', last_max: 181.5 + (ial - 1) * 16.5, what: `the inside address (${ial} lines, one a unit)` });
  }
  h += T('body', 54, sal, SPAN(9), runs(wd(W, id, 'salutation')), { attrs: 'data-part="salutation"' });
  const paras = Array.isArray(W.paragraphs) ? W.paragraphs : [`⟦${id}.paragraphs⟧`];
  const sig = Array.isArray(W.signature) ? W.signature : [wd(W, id, 'signature')];
  h += `<div class="pp-t pp-body pp-flow" data-bl="${let_bl}" data-k="letter" data-part="letter" style="left:54pt;top:${top_px('body', let_bl)}px;width:${SPAN(9)}pt">`
    + paras.map((x, i) => `<p data-k="paragraphs.${i}">${runs(x)}</p>`).join('')
    + `<p class="pp-close">${tx(wd(W, id, 'close'))}</p><p class="pp-sig">${tx(sig[0])}</p>${sig.slice(1).map((x) => `<p>${tx(x)}</p>`).join('')}</div>`;
  // Rule 08.2's footer: the lockmark at 0.25 in, 9 pt, the tagline; the commitment right-aligned on the same baseline
  const cap = 10 * 0.7275, y0 = 742.5 - cap / 2 - 9;
  h += RULE(54, U(44), 504, 0.75, '--oa-color-border-hairline-on-newsprint')
    + mk(LOCKS, 54, y0, 18, 18, { red: 'signature', part: 'lockmark', artifact: 'pagination' })
    + T('caption', 81, U(45), 240, tx(wd(W, id, 'foot.tagline')), { attrs: 'data-part="foot" data-artifact="pagination"', style: 'white-space:nowrap' })
    + T('caption', 558 - 260, U(45), 260, tx(wd(W, id, 'foot.commitment')), { cls: 'pp-right', attrs: 'data-part="foot" data-artifact="pagination"', style: 'white-space:nowrap' });
  CHECKS.push({ sel: '[data-k="letter"]', last_max: 660, what: 'the letter' });
  return h;
}
// B28 (Apply 3; FE8-17, Spec 13): the second sheet of a longer letter, on the same bare white stock. No wordmark and no
// masthead block; the text in one flow at body from x 54 across nine columns, its first baseline on unit 5 (82.5), so the
// capitals start a little over one inch down; the paragraphs, the close and the signature with the first sheet's spaces,
// ending by 660; the first sheet's hairline on unit 44 and the lockmark at 0.25 in, and the page number in the caption
// style, right-aligned to 558 on unit 45, with no tagline and no commitment line. Its words are `second_sheet` in the
// letter's words (paragraphs, close, signature, page). The guide shows it beside the first sheet, and it is a proof of its
// own; the letter's two PDFs stay the first sheet's alone, since the sample letter closes on its first sheet
async function p02_second(spec, W0, faults) {
  const id = spec.id, W = W0.second_sheet || {};
  const k2 = (k) => (W[k] != null && W[k] !== '' ? W[k] : (STANDS.push(`⟦${id}.second_sheet.${k}⟧`), `⟦${id}.second_sheet.${k}⟧`));
  const paras = Array.isArray(W.paragraphs) && W.paragraphs.length ? W.paragraphs : [k2('paragraphs')];
  const sig = Array.isArray(W.signature) && W.signature.length ? W.signature : (Array.isArray(W0.signature) ? W0.signature : [k2('signature')]);
  let h = `<div class="pp-t pp-body pp-flow" data-bl="${U(5)}" data-k="letter2" data-part="letter" style="left:54pt;top:${top_px('body', U(5))}px;width:${SPAN(9)}pt">`
    + paras.map((x, i) => `<p data-k="second.${i}">${runs(x)}</p>`).join('')
    + `<p class="pp-close">${tx(W.close || W0.close || k2('close'))}</p><p class="pp-sig">${tx(sig[0])}</p>${sig.slice(1).map((x) => `<p>${tx(x)}</p>`).join('')}</div>`;
  const cap = 10 * 0.7275, y0 = 742.5 - cap / 2 - 9;
  h += RULE(54, U(44), 504, 0.75, '--oa-color-border-hairline-on-newsprint')
    + mk(LOCKS, 54, y0, 18, 18, { red: 'signature', part: 'lockmark', artifact: 'pagination' })
    + T('caption', 558 - 260, U(45), 260, tx(k2('page')), { cls: 'pp-right', attrs: 'data-part="foot" data-artifact="pagination"', style: 'white-space:nowrap' });
  CHECKS.push({ sel: '[data-k="letter2"]', last_max: 660, what: 'the second sheet\u2019s letter' });
  return h;
}
const CHECKS = [];   // blocks whose last baseline a piece caps: { sel, last_max (pt), what }
const CHIPS = [];    // chat 15b (CR-S5): a label chip whose space before and after must match: { sel, what }
const GUTTERS = [];  // chat 15b (CR-S7): two blocks side by side and the least space (pt) between their words: { left, right, min, what }
const LINESETS = []; // chat 15c (AX-12): a block's lines as set, each line's words and its labels' boxes: { sel, lines, texts, what }

// ------------------------------------------------------------------------------------------------- P06, the poster
// DD15a-4.4 with chat 15's corrections: 24 by 36 in, trim 1728 by 2592 pt, 9 pt of bleed, 96 pt margins, twelve columns of
// 106 pt with 24 pt gutters, a 48 pt baseline; the photograph form (the placeholder frame, Rule 16.8 at poster size)
const AMPB = 'work/build/assets/identity/ampersand/20261229_Amp-B-Display-Master.svg';   // viewBox 0 -1.34 93.29 102.69, cap 0 to 100
const L3P = 'work/build/assets/identity/lockups/20261229_L3-Horizontal-Print-Master.svg'; // viewBox 0 -55.09 1256.49 218.18, cap 4 to 104
const PX6 = (c) => 96 + (c - 1) * 130;
const PS6 = (k) => k * 130 - 24;
function hinge(line, cap) {
  // ampersand B from its display master at the type's cap height, in the headline's ink (Rule 04.3); its baseline on the line's
  const k = cap / 100;
  const b = mark(AMPB, { cls: 'pp-b', label: 'and', attrs: `style="width:${r3(93.29 * k)}pt;height:${r3(102.69 * k)}pt;vertical-align:${r3(-1.35 * k)}pt;color:var(--oa-color-text-primary-on-newsprint)"` });
  return line.split('&').map(tx).join(b);
}
function placeholder6(x, top, w, hgt, label, lines, solid = false) {
  const m = (cx, cy, dx, dy) => `<i class="pp-crop" style="left:${r3(cx + (dx < 0 ? -36 : 12))}pt;top:${r3(cy - 1)}pt;width:24pt;height:2pt"></i><i class="pp-crop" style="left:${r3(cx - 1)}pt;top:${r3(cy + (dy < 0 ? -36 : 12))}pt;width:2pt;height:24pt"></i>`;
  const body = T('slabel', x + 48, top + 48 + 30, w - 96, tx(label), { tag: 'p', attrs: 'data-part="placeholder-label"' })
    // the art direction lines in one flow, 12 pt between them, so a line that wraps pushes the next down (inside the frame)
    // the design director's L2 (the fix turn): a frame that asks for it sets its lines solid, 36 pt a line, with no 12 pt
    // between them, so the poster's 384 pt frame (L13; 408 pt before it) holds its seven lines 42 pt over its foot
    + `<div class="pp-t pp-sph pp-phflow${solid ? ' pp-phsolid' : ''}" data-bl="${r3(top + 48 + 30 + 48)}" data-part="placeholder-lines" style="left:${r3(x + 48)}pt;top:${top_px('sph', top + 48 + 30 + 48)}px;width:${r3(w - 96)}pt">`
    + lines.map((l) => `<p>${tx(l)}</p>`).join('') + `</div>`;
  // the frame and its crop marks are decoration (artifacts in the reading PDF); its words are the placeholder's content
  return `<div class="pp-ph" aria-hidden="true" data-artifact="layout" data-part="placeholder" style="left:${r3(x)}pt;top:${r3(top)}pt;width:${r3(w)}pt;height:${r3(hgt)}pt"></div>${body}`
    + `<div aria-hidden="true" data-artifact="layout">${m(x, top, -1, -1)}${m(x + w, top, 1, -1)}${m(x, top + hgt, -1, 1)}${m(x + w, top + hgt, 1, 1)}</div>`;
}
// A3 (DR-424, chat 15d): the poster prints with no photograph until one is commissioned. Its content file's "form":
// "no-photograph" draws the printed form, DD15a-4.4's no-photograph column ("(chat 15c, A3 sketch)"): the headline at the sign
// scale's 288 pt (sdisplayl) on 528 and 816, the line under it on 960 and 1032, no frame, and the date, time, venue, room,
// "Bring a question", the agenda and the ask where the photograph form keeps them. With no "form" the poster draws the
// photograph form, the labeled placeholder holding a commissioned picture's frame (1,536 by 576 pt, 8:3). The guide's A48
// draws both: its view "poster" is the printed form (its PNG and both PDFs), "photograph" the photograph form (the guide's
// plate only, no export), for Rule 25.7's correct plate
const NO_PHOTO = 'no-photograph';
const p06_photograph = (spec, W, faults) => p06_poster(spec, W, faults, 'photograph');
async function p06_poster(spec, W, faults, form = spec.form === NO_PHOTO ? NO_PHOTO : 'photograph') {
  const id = spec.id;
  const printed = form === NO_PHOTO;
  let h = '';
  const k = 48 / 100;
  h += mk(L3P, 96, 144 - 159.09 * k, r3(1256.49 * k), r3(218.18 * k), { red: 'signature', part: 'masthead', label: plain(wd(W, id, 'masthead_read_aloud')) });
  // BR-S1 (chat 15b): the locked line's own mark between the pillars, the editor's `pillar_separator` ("→"), hidden from a
  // screen reader as the report's is, so it reads the four words; the print faces carry U+2192 (print_fonts.py SUPPLEMENT)
  const sep = W.pillar_separator || '·';
  const pil = Array.isArray(W.pillars) ? W.pillars.map(tx).join(` <span class="pp-sep" aria-hidden="true">${esc(sep)}</span> `) : tx(wd(W, id, 'pillars'));
  h += T('slabel', 1632 - 700, 144, 700, pil, { cls: 'pp-right', attrs: 'data-part="pillars"' });
  // B11 (Apply 3; FE12-02, Spec 9): the first label keeps its box in the kicker's block on 240, and its meaning follows it in
  // the sign scale's text size (Inter 400, 30 pt, its own case, no tracking), on two lines, 240 and 288. One paragraph, so a
  // reader hears the label and its meaning together (the accessibility lead's R5)
  // The fix turn (the accessibility lead's S1 and M1, the design director's L9): the kicker is one paragraph and the first
  // label the next, both set as one run of two lines (each paragraph inline in the block), so the tags read the label
  // alone; the colon stands in one unbreakable run with the boxed word, and the meaning follows after a space
  const kw = wd(W, id, 'kicker'), krun = Array.isArray(kw) ? kw.map((r) => (typeof r === 'string' ? { text: r } : r)) : [{ text: String(kw) }];
  const klab = (krun.find((r) => r.label) || {}).label, meaning = W.label_meaning && klab ? W.label_meaning : '';
  const kicker = meaning
    ? T('skicker', 96, 240, PS6(12), `<p class="pp-inl" role="paragraph">${tx(krun.map((r) => r.text || '').join(''))}</p><p class="pp-inl" role="paragraph"><span class="pp-glue">${chip(klab, 'pp-chip-s')}<span class="pp-meaning">:</span></span>`
      + `<span class="pp-meaning" data-part="label-meaning">${tx(' ' + meaning)}</span></p>`, { tag: 'div', attrs: 'data-part="kicker"' })
    : T('skicker', 96, 240, PS6(12), runs(kw, 'pp-chip-s'), { attrs: 'data-part="kicker"' });
  if (meaning) ACTUAL.push(String(klab));
  if (meaning) CHECKS.push({ sel: '[data-part="kicker"]', last_max: 288, what: 'the kicker, the first label and its meaning (two lines)' });
  const hl = Array.isArray(W.headline) ? W.headline : [wd(W, id, 'headline')];
  // the photograph form's headline at 192 pt from 432. B13 (Apply 3; DR-466, Spec 9): the printed form's at 272 pt on the
  // 288 pt line (sdisplaym), baselines 528 and 816, where it stood at 288 pt; ampersand B at the type's cap
  const hs = printed ? 'sdisplaym' : 'sdisplay', cap = r3(0.7275 * SIGN[hs][2]);
  // Spec 9b: the photograph form's headline one unit lower, on 480 and 672, clear of the first label's second line
  const head1 = T(hs, 96, printed ? 528 : 480, PS6(12), hl.map((l) => hinge(l, cap)).join(' <br>'), { tag: 'h1', attrs: 'data-part="headline"', style: 'white-space:nowrap' });
  // B13: the printed form's deck takes four lines of nine columns, 960 to 1176, and closes on the question line. Spec 9b:
  // the photograph form's takes three lines of the twelve columns, 768 to 912
  const deck = T('sread', 96, printed ? 960 : 768, PS6(printed ? 9 : 12), tx(wd(W, id, 'standfirst')), { k: 'standfirst', attrs: 'data-part="standfirst"' });
  // R5.2: where the first label carries its meaning it is read straight after the headline and the deck, before any fact of
  // the piece; a kicker with no meaning keeps its place before the headline
  h += meaning ? head1 + deck + kicker : kicker + head1 + deck;
  LINESETS.push({ sel: '[data-part="headline"]', lines: hl.length, what: 'the headline' });
  LINESETS.push({ sel: '[data-part="standfirst"]', lines: printed ? 4 : 3, view: printed ? 'poster' : 'photograph', what: 'the line under the headline' });
  if (!printed) {
    const ph = W.photograph || {};
    // chat 15c (AX-12, DD15a-4.4's photograph row): the frame 96 pt shorter, 864 to 1440 (1536 by 576 pt, about 8:3), so the
    // date takes two lines with its 64 pt label. Spec 9b (Apply 3): the frame from 960 to 1368 (1536 by 408 pt, 64:17), 48 pt
    // under the deck's last baseline and clear of the date's capitals, since the first label's second line, the deck's third
    // line and the access line take the height. The design director's L13 (its second look, December 16; typed by the main
    // session): the frame from 984 to 1368 (1536 by 384 pt, 4:1), so the head's corner ticks, which run 36 pt out, sit 36 pt
    // under the deck's last baseline, the approved form's own space; at 960 the left tick started 2 pt under a descender
    h += placeholder6(96, 984, 1536, 384, ph.label || wd(W, id, 'photograph.label'), Array.isArray(ph.lines) ? ph.lines : [wd(W, id, 'photograph.lines')], true);
    CHECKS.push({ sel: '[data-part="placeholder-lines"]', last_max: 984 + 342, view: 'photograph', what: 'the frame\u2019s art direction lines (seven lines, the last 42 pt over the frame\u2019s foot)' });
  }
  // chat 15c (AX-12, DD15a-4.4's date row): each Illustrative label one step under its item on the sign scale. The date and
  // its 64 pt label need 1,734 pt on one line against 1,536, so the date sets two lines, on 1584 and 1680: it breaks after
  // its first comma ("Thursday,") and the rest ("November 5", a no-break space) carries the label glued to it, so the chip
  // never starts a line alone (DD15a-2.1). A build fault if it sets other than those two lines
  const dt = wd(W, id, 'date');
  const dr = Array.isArray(dt) ? dt.map((r) => (typeof r === 'string' ? { text: r } : r)) : [{ text: String(dt) }];
  const d0 = dr[0].text || '', cut = d0.indexOf(', ');
  const date_html = cut < 0 ? runs(dr, 'pp-chip-s64') : `${tx(d0.slice(0, cut + 1))} <br>${runs([{ ...dr[0], text: d0.slice(cut + 2) }, ...dr.slice(1)], 'pp-chip-s64')}`;
  // B13 (Apply 3; Specs 9 and 9b): on both forms the date, the time, the place and the room each rise 96 pt (the date on 1488
  // and 1584, the time on 1680, the place on 1752, the room on 1824), and the access line takes the two lines under them.
  // The date keeps its +0.03 em (DR-425)
  const up = 96;
  h += T('sinfol', 96, 1584 - up, PS6(12), date_html, { attrs: 'data-part="date"' });
  LINESETS.push({ sel: '[data-part="date"]', lines: cut < 0 ? 1 : 2, texts: cut < 0 ? null : [d0.slice(0, cut + 1), d0.slice(cut + 2)], what: 'the date and its label' });
  h += T('sinfo', 96, 1776 - up, PS6(12), tx(wd(W, id, 'time')), { attrs: 'data-part="time"' });
  // chat 15c (AX-12): the venue's label one step under the venue, 48 pt, after it on its line (it ends on 1,346 pt of 1,632);
  // the line may not wrap (a build fault)
  h += T('sinfo', 96, 1848 - up, PS6(12), runs(wd(W, id, 'place'), 'pp-chip-s48'), { attrs: 'data-part="place"' });
  CHECKS.push({ sel: '[data-part="place"]', last_max: 1848 - up, what: 'the venue and its label (one line)' });
  LINESETS.push({ sel: '[data-part="place"]', lines: 1, what: 'the venue and its label' });
  h += T('sinfo', 96, 1920 - up, PS6(8), tx(wd(W, id, 'room')), { attrs: 'data-part="room"' });
  // B13 (Apply 3; FE3-18, Specs 9 and 9b, the accessibility lead's R9): the access line straight after the date, time, place
  // and room, in the 40 pt reading style on 48, two lines across the twelve columns, its one-word label glued to its last
  // word, on 1920 and 1968 on both forms (the design director's L1). "Bring a question" leaves both
  // forms: its words close the deck (FE8-16), so no form reads `bring`
  if (W.access) {
    const ab = 1920;   // the design director's L1 (the fix turn): one place on both forms, a line of air under the room
    // no `k`: the kit's line check reads a label set smaller than its line as a line of its own and calls it a widow; the
    // line set below holds the block to its two lines
    h += T('sbring', 96, ab, PS6(12), runs(W.access, 'pp-chip-s'), { attrs: 'data-part="access"' });
    CHECKS.push({ sel: '[data-part="access"]', last_max: ab + 48, view: printed ? 'poster' : 'photograph', what: 'the access line' });
    LINESETS.push({ sel: '[data-part="access"]', lines: 2, what: 'the access line and its label' });
  } else faults.push('the poster\u2019s words hold no access line (B13, FE3-18)');
  const ag = Array.isArray(W.agenda) ? W.agenda : [0, 1, 2].map((i) => ({ time: `⟦${id}.agenda.${i}.time⟧`, head: `⟦${id}.agenda.${i}.head⟧`, text: `⟦${id}.agenda.${i}.text⟧` }));
  ag.forEach((a, i) => {
    const x = PX6(1 + 4 * i);
    h += T('sheads', x, 2064, PS6(4), `${tx(a.time)} <br>${tx(a.head)}`, { tag: 'h2', attrs: 'data-part="agenda-head"' });
    h += T('stext', x, 2160, PS6(4), tx(a.text), { k: `agenda.${i}`, attrs: 'data-part="agenda"' });
    CHECKS.push({ sel: `[data-k="agenda.${i}"]`, last_max: 2304, what: `agenda ${i + 1}` });
  });
  // the ask (DD15a-2.1's form at poster size, chat 15's numbers): card 2352 to 2493, band 2352 to 2376 with its 2 pt Charcoal
  // foot rule, a 2 pt keyline round the card, the ask on 2447 in sign information, small
  h += `<div class="pp-ask" data-part="ask" style="left:96pt;top:2352pt;width:1536pt;height:141pt;border-width:2pt"><i class="pp-ask-band" aria-hidden="true" data-artifact="layout" data-red="working" data-red-job="the step a reader can take" style="height:24pt;box-shadow:inset 0 -2pt var(--oa-color-border-strong-on-newsprint)"></i></div>`;
  h += T('sinfos', 96 + 36, 2447, 1536 - 72, runs(wd(W, id, 'ask'), 'pp-chip-s'), { attrs: 'data-part="ask-text"' });
  LINESETS.push({ sel: '[data-part="ask-text"]', lines: 1, what: 'the ask and its label' });
  return h;
}

// ------------------------------------------------------------------------------------------------- P07, the table tent
// DD15a-4.5 with chat 15's corrections: one 11 by 17 in sheet scored at y 612; each face 792 by 612 pt, its top the fold;
// face A (toward arrivals) set rotated 180 degrees in the sheet's top half, face B upright in the bottom half; margins 36 pt
// at the sides, 54 at the foot, 72 from the fold; an 18 pt baseline. The guide and the reading PDF show each face upright
const LOCKDP = 'work/build/assets/identity/lockmark/20261229_Lockmark-Smooth-Display-Master.svg';   // 0.50 in
function tent_face(key) {
  return async (spec, W0, faults) => {
    const id = spec.id, W = W0[key] || {};
    const F = (k) => wd(W0, id, `${key}.${k}`);
    let h = '';
    h += T('tkicker', 36, 126, 720, tx(W.kicker || F('kicker')), { attrs: 'data-part="kicker"' });
    const msg = Array.isArray(W.message) ? W.message : [F('message'), ''];
    h += T('tdisplay', 36, 234, 720, tx(msg[0]), { tag: 'h1', attrs: 'data-part="message"', style: 'white-space:nowrap' });
    h += T('tinfo', 36, 306, 720, tx(msg[1] || ''), { tag: 'p', attrs: 'data-part="message-2"', style: 'white-space:nowrap' });
    h += T('ttext', 36, 396, 720, runs(W.venue || F('venue'), 'pp-chip-t'), { attrs: 'data-part="venue"' });
    const k = 22 / 100;
    h += mk(WORDMARK, 36, 540 - 104 * k, r3(978.31 * k), r3(108 * k), { red: 'signature', part: 'wordmark', label: plain(W.wordmark_read_aloud || F('wordmark_read_aloud')) });
    h += mk(LOCKDP, 720, 504, 36, 36, { red: 'signature', part: 'lockmark', artifact: 'layout' });
    return h;
  };
}

// ------------------------------------------------------------------------------------------------- A45's grid view
// DD15-C4 and Rule 25.1's correct plate: the single-sheet grid on Letter (twelve columns of 31 pt with 12 pt gutters from
// x 54 to 558, the 16.5 pt baseline, the 0.5 in live line) and, beside it at true size, the scale's styles, each set in the
// explainer's own words with its size and leading in points. The style names are the editor's (Words for)
function grid_view(W, spec) {
  const id = spec.id, G = W.grid || {};
  let h = '';
  for (let c = 1; c <= 12; c++) h += `<i class="pp-rule" aria-hidden="true" data-artifact="layout" style="left:${SX(c)}pt;top:0;width:31pt;height:792pt;background:var(--oa-color-tint-white-n55)"></i>`;
  for (let u = 1; u < 48; u++) h += RULE(0, U(u), 612, 0.5, '--oa-color-tint-stone-n70');
  h += `<i class="pp-rule" aria-hidden="true" data-artifact="layout" style="left:36pt;top:36pt;width:540pt;height:720pt;box-shadow:inset 0 0 0 0.75pt var(--oa-color-border-strong-on-newsprint);background:none"></i>`;
  // the styles at true size, from 69 pt down, each on its own baseline in the column beside the sheet
  const F = W.front || {};
  const rows = [['display', F.headline], ['headline', F.headline], ['h3', F.headline], ['quote', F.standfirst], ['intro', F.standfirst],
    ['h4', (F.blocks || [{}])[0].label], ['body', F.standfirst], ['caption', F.pointer], ['label', (F.your_move || {}).label]];
  let side = '', prev = 36, prev_size = 0;
  for (const [st, words] of rows) {
    const S = STYLES[st];
    // each name under the sample above it (its descenders cleared), each sample one ascent under its name
    // line boxes, not just ink, clear each other: a sample's box reaches 0.97 em above its baseline and 0.25 em under it
    const name_bl = r3(prev + 0.25 * prev_size + 12);
    const bl = r3(name_bl + 3.5 + 0.97 * S.size);
    const name = (G.styles || {})[st] || `⟦${id}.grid.styles.${st}⟧`;
    if (!(G.styles || {})[st]) STANDS.push(`⟦${id}.grid.styles.${st}⟧`);
    // each sample the explainer's own words, its first words only where the style is display size, so it fits 360 pt;
    // ED15c-2 (chat 15d): the editor may set a style's sample whole (grid.samples[style]), where the first words leave a
    // phrase hanging ("What the")
    const ws = String(words || `⟦${id}.front⟧`).split(' ');
    const sample = (G.samples || {})[st] || (S.size >= 20 ? ws.slice(0, S.size >= 60 ? 1 : 2).join(' ') : ws.slice(0, 7).join(' '));
    side += T('caption', 660, name_bl, 360, `${tx(name)} · ${S.size}/${S.lh} pt`, { attrs: 'data-part="grid-name"' });
    side += T(st, 660, bl, 360, tx(sample), { attrs: 'data-part="grid-sample"', style: 'white-space:nowrap' });
    prev = bl; prev_size = S.size;
  }
  return { key: 'grid', w: 1092, h: 792, scale: 1, inner: `<div class="pp-face" style="left:0;top:0;width:${r3(612 * PX)}px;height:${r3(792 * PX)}px;background:var(--oa-color-surface-newsprint);box-shadow:0 0 0 0.75pt var(--oa-color-border-hairline-on-newsprint)">${h}</div>${side}`,
    // R16-08 (chat 16, DR-449, option A): the live area first, 36 pt in from the page's trim, keyed 1 as on the front and
    // back (the kit numbers a key by its words across an application's views), then the twelve columns, keyed 2, so the
    // switch "Show the live area" shows the box it names and the legend reads from 1
    layers: [{ x: 36 * PX, y: 36 * PX, w: 540 * PX, h: 720 * PX, label: '⟦legend: the live area⟧' },
      { x: 54 * PX, y: 0, w: 504 * PX, h: 792 * PX, label: '⟦legend: twelve columns, x 54 to 558⟧' }] };
}

// 15c-GC-2 (chat 15d): a view chapter 25's plate sets beside an equal one draws narrower than ROW_MIN at a 360 px window,
// about 122 px (the row's 260 px less its 16 px gap, halved), so its overlay key is sized to that width (min_draw, as
// social.mjs's slides). The tent keeps ROW_MIN: keys sized to its 80.6 and 163.4 px draws find no place clear of the
// standing faces' words, so Rule 25.8's plate places it with no overlay (DD12b-Q3, the chapter's generator)
const TWO_UP = 122;
const PIECES = {
  P01: { faces: { front: p01_front, back: p01_back }, size: [612, 792], bleed: 9, ground: 'newsprint', foot_zone: 74,
    // a producer's explainer (PR-3, chat 15c) draws its two faces only: the grid view is the guide's plate of Rule 25.1
    views: (h, W, spec) => [{ key: 'front', w: 612, h: 792, inner: h.front, min_draw: TWO_UP }, { key: 'back', w: 612, h: 792, inner: h.back, min_draw: TWO_UP }, ...(OWN ? [] : [grid_view(W, spec)])] },
  P02: { faces: { letter: p02_sheet }, size: [612, 792], bleed: 9, ground: 'white', foot_zone: 74,   // bleed of bare paper: nothing bleeds, the press file keeps the row's 9 pt
    // B28 (Apply 3): where the letter's words hold a second sheet, the guide's letterhead draws it beside the first, with a
    // proof of its own under the date its content file gives (`new_exports`); it is never a page of the letter's PDFs. A
    // producer's letterhead (A90 to A99) draws its own sheet alone
    extra: (spec, W) => (!OWN && W && W.second_sheet ? { second_sheet: p02_second } : {}),
    views: (h, W, spec) => [{ key: 'letter', w: 612, h: 792, inner: h.letter, alt: typeof W.alt === 'string' ? W.alt : null, ...(h.second_sheet ? { min_draw: TWO_UP } : {}) },
      ...(h.second_sheet ? [{ key: 'second_sheet', w: 612, h: 792, inner: h.second_sheet, min_draw: TWO_UP, export_date: (spec.new_exports || {}).second_sheet || null }] : [])] },
  P07: { faces: { face_a: tent_face('face_a'), face_b: tent_face('face_b') }, size: [792, 612], bleed: 9, ground: 'newsprint', foot_zone: 0, live: 36,
    sheet: { size: [792, 1224], place: [['face_a', 0, true], ['face_b', 612, false]] },
    // DD15-C4: "flat", the sheet as it prints (face A turned, the score at 612); "standing", the two faces upright side by
    // side as each side of the table reads them, face A (toward arrivals) at the left
    views: (h) => [
      // the floor is read on "standing", where both faces stand upright; a turned face reads its sizes negative here
      { key: 'flat', w: 792, h: 1224, turned: true, inner: `<div class="pp-face pp-flip" style="top:0;height:${r3(612 * PX)}px">${h.face_a}</div><div class="pp-face" style="top:${r3(612 * PX)}px;height:${r3(612 * PX)}px">${h.face_b}</div>`
        + `<i class="pp-rule" aria-hidden="true" data-artifact="layout" style="left:0;top:${r3(612 - 0.375)}pt;width:792pt;height:0.75pt;background:repeating-linear-gradient(90deg,var(--oa-color-border-strong-on-newsprint) 0 6pt,transparent 6pt 12pt)"></i>`,
        layers: [{ x: 0, y: 0, w: 792 * PX, h: 612 * PX, label: '⟦legend: face A, turned⟧' }, { x: 0, y: 612 * PX, w: 792 * PX, h: 612 * PX, label: '⟦legend: face B, upright; the score at 8.5 in⟧' }] },
      { key: 'standing', w: 1608, h: 612, scale: 1, inner: `<div class="pp-face" style="left:0;top:0;width:${r3(792 * PX)}px;height:${r3(612 * PX)}px">${h.face_a}</div><div class="pp-face" style="left:${r3(816 * PX)}px;top:0;width:${r3(792 * PX)}px;height:${r3(612 * PX)}px">${h.face_b}</div>`
        + `<i class="pp-rule" aria-hidden="true" data-artifact="layout" style="left:792pt;top:0;width:24pt;height:612pt;background:var(--oa-color-surface-white)"></i>`,
        layers: [{ x: 0, y: 0, w: 792 * PX, h: 612 * PX, label: '⟦legend: face A, toward arrivals⟧' }, { x: 816 * PX, y: 0, w: 792 * PX, h: 612 * PX, label: '⟦legend: face B, toward the room⟧' }] },
    ] },
  P06: { faces: { poster: p06_poster }, size: [1728, 2592], bleed: 9, ground: 'newsprint', foot_zone: 0, scale: 1, live: 36,
    // A3 (DR-424, chat 15d): a printed form also draws the photograph form, for the guide's plate only (no export); a
    // producer's poster (A90 to A99) draws its own form alone
    extra: (spec) => (spec.form === NO_PHOTO && !OWN ? { photograph: p06_photograph } : {}),
    // CD16-S1 (chat 16, inside CD15d-N1, DR-436): the photograph form's key sat on the headline's cap line and read as a
    // footnote mark; it is named a place on open ground at the placeholder frame's lower right (the frame 96 to 1632 by 864
    // to 1440 pt). The kit still tests the place against every word and mark, and takes its next free place if this one
    // meets one
    views: (h) => [{ key: 'poster', w: 1728, h: 2592, inner: h.poster, ...(h.photograph ? { min_draw: TWO_UP } : {}) }, ...(h.photograph ? [{ key: 'photograph', w: 1728, h: 2592, inner: h.photograph, export: false, min_draw: TWO_UP,
      // CD16-M2 (the creative director's second look): the full 400 px chip covered 370 px of the frame's foot line, so the
      // chip is named at x 1,764, y 1,575 and 321 px tall, clear of the notes above by about 7 px and of the line by 20
      layers: [{ x: 36 * PX, y: 36 * PX, w: 1656 * PX, h: 2520 * PX, label: '⟦legend: the live area⟧', lx: 1764, ly: 1575, chip_h: 321 }] }] : [])] },
};

// ------------------------------------------------------------------------------------------------- render
export async function render(spec) {
  const P = PIECES[spec.piece];
  if (!P) throw new Error(`print-piece: no piece ${spec.piece}`);
  // ED15c-2 (chat 15d): chapter 25's renderers read their alts by whole runs (video-frame.mjs, alt_misses), so a run glued
  // to its label chip ("part", "Library") stays in its line's run in the alt's list of words
  whole_runs();
  OWN = /^A9\d$/.test(String(spec.id)) && spec.words ? { spec, dir: spec.__dir || process.cwd() } : null;
  const W = OWN ? own_words(spec) : words(spec.id);
  const faults = [];
  HYPH = hyph_breaks(W.hyphenation);
  STANDS.length = 0;
  ACTUAL.length = 0;
  KERN.clear();
  const faces = spec.faces || Object.keys(P.faces);
  CHECKS.length = 0;
  GUTTERS.length = 0;
  CHIPS.length = 0;
  LINESETS.length = 0;
  const [tw, th] = P.size;
  const views = [];
  const html = {};
  const g = P.ground === 'white' ? ' pp-white' : '';
  for (const f of faces) html[f] = await P.faces[f](spec, W, faults);
  // A3 (chat 15d): a form the guide shows beside the piece's own (the poster's photograph form); never a page of the PDFs,
  // which print r.faces. Its checks are the same blocks', so each is kept once
  for (const [f, fn] of Object.entries(P.extra ? P.extra(spec, W) : {})) html[f] = await fn(spec, W, faults);
  for (const A of [CHECKS, GUTTERS, CHIPS, LINESETS]) { const seen = new Set(); const keep = A.filter((x) => { const k = JSON.stringify(x); if (seen.has(k)) return false; seen.add(k); return true; }); A.length = 0; A.push(...keep); }
  // the views the guide places (DD15-C4): a piece's faces as they print, or the piece's own views (the tent's flat sheet and
  // the two faces standing; the explainer's grid)
  const vdefs = P.views ? P.views(html, W, spec) : faces.map((f) => ({ key: f, w: tw, h: th, inner: html[f] }));
  for (const vd of vdefs) {
    const f = vd.key;
    const aw = vd.alt || (W[f] && W[f].alt) || (W.alts && W.alts[f]) || (vdefs.length === 1 && typeof W.alt === 'string' ? W.alt : null);
    const alt = aw || `⟦${spec.id}.${f}.alt⟧`;
    if (!aw) STANDS.push(`⟦${spec.id}.${f}.alt⟧`);
    const sc = vd.scale || P.scale || 2, lv = P.live || 36, vw = vd.w, vh = vd.h;
    views.push({ key: f, w: vw * PX, h: vh * PX, scale: sc, theme: 'light', alt, ...(vd.min_draw ? { min_draw: vd.min_draw } : {}),
      html: `<div class="pp-piece${g}" data-oa-application="${esc(spec.id)}" data-oa-view="${f}" style="width:${r3(vw * PX)}px;height:${r3(vh * PX)}px">${vd.inner}</div>`,
      // the live box and the floor at the view's scale (build_views reads words at the view's scale): 36 pt in, 10 pt
      live: [lv * PX * sc, lv * PX * sc, (vw - 2 * lv) * PX * sc, (vh - 2 * lv) * PX * sc], floor_px: vd.turned ? null : r3((P.floor || 10) * PX * sc),
      export: vd.export === false ? null : { name: `${spec.export_name}-${f.split(/[_-]/).map((x) => x[0].toUpperCase() + x.slice(1)).join('-')}-Proof-${Math.round(vw * PX * sc)}x${Math.round(vh * PX * sc)}`, platform: null, ...(vd.export_date ? { date: vd.export_date } : {}), expect: { width: Math.round(vw * PX * sc), height: Math.round(vh * PX * sc) }, note: `the view at ${sc}x (${96 * sc} px to the inch), a proof of the printed piece` },
      layers: vd.layers || [{ x: lv * PX, y: lv * PX, w: (vw - 2 * lv) * PX, h: (vh - 2 * lv) * PX, label: '⟦legend: the live area⟧' }] });
    // the overlay's legend lines are the editor's (ED15-R5: `legends`, by view, in the layers' order)
    const lg = (W.legends || {})[f] || [];
    views[views.length - 1].layers.forEach((ly, i) => {
      if (lg[i]) ly.label = lg[i];
      else STANDS.push(`⟦${spec.id}.legends.${f}.${i}⟧`);
    });
  }
  if (!W.switch) STANDS.push(`⟦${spec.id}.switch⟧`);
  const stands = [...new Set(STANDS)];
  return { id: spec.id, type, css: css(), kit_css: KCSS.css, place_kit_css: false, views, faults, faces, html, W, stands, size: P.size, piece: P, checks: [...CHECKS], gutters: [...GUTTERS], chips: [...CHIPS], linesets: [...LINESETS], actual: [...new Set(ACTUAL)],
    words_records: OWN ? [] : [{ generator: GEN25, id: spec.id }], words_from: OWN ? `${spec.id}'s content file` : GEN25,
    plate: { head: spec.plate_head, line: spec.plate_line }, switch_words: W.switch || '⟦legend switch⟧' };
}

// ------------------------------------------------------------------------------------------------- the PDFs
function pdf_page({ title, fonts, tokens, kit_css, body_css, pages, w_pt, h_pt, bleed, ground = 'newsprint' }) {
  const mw = w_pt + 2 * bleed, mh = h_pt + 2 * bleed;
  const gv = `var(--oa-color-surface-${ground})`;
  const page_css = `@page{size:${mw / 72}in ${mh / 72}in;margin:0}html,body{margin:0;padding:0;background:${gv}}
.pp-sheet{position:relative;width:${r3(mw * PX)}px;height:${r3(mh * PX)}px;overflow:hidden;background:${gv};break-after:page}
.pp-sheet:last-child{break-after:auto}.pp-sheet>.pp-piece{position:absolute;left:${r3(bleed * PX)}px;top:${r3(bleed * PX)}px}`;
  return `<!doctype html>
<html lang="en-US" data-oa-theme="light">
<head>
<meta charset="utf-8">
<title>${esc(title)}</title>
<style>${fonts}</style>
<style>${tokens}</style>
<style>${kit_css || ''}</style>
<style>${page_css}
${body_css}</style>
</head>
<body>
<main>
${pages.map((p) => `<div class="pp-sheet">${p}</div>`).join('\n')}
</main>
</body>
</html>
`;
}

// the line check (DD15a-1.7, chat 15): each running block's rendered lines, read in the page
function lines_of() {
  // the leaf blocks: a flow's paragraphs each count as a block (DD15a-1.7's tests are a paragraph's)
  return [...document.querySelectorAll('.pp-piece [data-k]')].filter((el) => !el.querySelector('[data-k]')).map((el) => {
    const lines = [];
    const tw = document.createTreeWalker(el, NodeFilter.SHOW_TEXT);
    let cur = null;
    for (let n = tw.nextNode(); n; n = tw.nextNode()) {
      const ch = n.parentElement.closest('.pp-chip');
      if (ch) {
        // a label counts for its line's width (its box), never for the line's words
        const b = ch.getBoundingClientRect();
        if (cur) cur.right = Math.max(cur.right, b.right);
        continue;
      }
      for (let i = 0; i < n.length; i++) {
        const r = document.createRange(); r.setStart(n, i); r.setEnd(n, i + 1);
        // chat 15b: a letter that opens a line after a soft hyphen reports the hyphen's box on the line before first, then
        // its own: the last box with a width is the letter's
        const rs = [...r.getClientRects()], b = rs.filter((x) => x.width > 0).pop() || rs[0];
        if (!b) continue;
        const top = Math.round(b.top);
        if (!cur || Math.abs(cur.top - top) > 2) { cur = { top, text: '', left: b.left, right: b.right }; lines.push(cur); }
        cur.text += n.data[i]; cur.right = Math.max(cur.right, b.right);
      }
    }
    return { k: el.getAttribute('data-k'), w: el.getBoundingClientRect().width, lines: lines.map((l) => ({ text: l.text, w: Math.round((l.right - l.left) * 100) / 100 })) };
  });
}
function baselines_of() {
  const out = [];
  document.querySelectorAll('.pp-piece [data-bl]').forEach((el) => {
    if (el.closest('.pp-flip')) return;   // a turned face is measured where it stands upright, in its own view
    const page = (el.closest('.pp-face') || el.closest('.pp-piece')).getBoundingClientRect();
    const pr = document.createElement('span');
    pr.style.cssText = 'display:inline-block;width:0;height:0;vertical-align:baseline';
    const first = el.querySelector('.pp-evchip') || (getComputedStyle(el).display === 'flex' ? el.firstElementChild : null) || el;
    first.insertBefore(pr, first.firstChild);
    const y = (pr.getBoundingClientRect().top - page.top) * 0.75;
    pr.remove();
    out.push({ want: +el.getAttribute('data-bl'), got: Math.round(y * 1000) / 1000, text: el.textContent.trim().slice(0, 40) });
  });
  return out;
}

// The creative director's ranked item 1 (addendum 7.3): a piece fails, never warns, where a text box meets another box,
// a drawing, a mark or a card it does not belong to, or a box other than the foot's enters the foot zone. Read in the page
// on each block's drawn line boxes (and each label's box), in pt from the piece's top-left corner
// chat 15b (CR-S7): the space between the last ink of the left block's words and the first of the right block's (pt)
function gutters_of(list) {
  const root = document.querySelector('.pp-piece');
  const ext = (sel) => {
    const els = [...root.querySelectorAll(sel)];
    if (!els.length) return null;
    const xs = els.flatMap((el) => { const rr = document.createRange(); rr.selectNodeContents(el); return [...rr.getClientRects()].filter((b) => b.width > 0.5); });
    const o = root.getBoundingClientRect();
    return [Math.min(...xs.map((b) => b.left)) - o.left, Math.max(...xs.map((b) => b.right)) - o.left].map((v) => v * 0.75);
  };
  return list.map((g) => { const a = ext(g.left), b = ext(g.right); return { ...g, gap: a && b ? Math.round((b[0] - a[1]) * 10) / 10 : null }; });
}

// chat 15c (AX-12): each listed block's lines as set (pt from the piece's corner): a line's words (a label's letters left
// out), where its words start and end, and each label's size, baseline and right edge
function line_sets_of(list) {
  const root = document.querySelector('.pp-piece'), o = root.getBoundingClientRect();
  const r1 = (v) => Math.round(v * 0.75 * 10) / 10;
  return list.map((c) => {
    const el = root.querySelector(c.sel);
    if (!el) return { ...c, got: null };
    const lines = [];
    const tw = document.createTreeWalker(el, NodeFilter.SHOW_TEXT);
    for (let n = tw.nextNode(); n; n = tw.nextNode()) {
      if (n.parentElement.closest('[class^="pp-chip"]')) continue;
      for (let i = 0; i < n.length; i++) {
        const rr = document.createRange(); rr.setStart(n, i); rr.setEnd(n, i + 1);
        const b = [...rr.getClientRects()].filter((x) => x.width > 0).pop();
        if (!b) continue;
        let L = lines.find((l) => Math.abs(l.top - b.top) < 4);
        if (!L) { L = { top: b.top, text: '', left: b.left, right: b.right }; lines.push(L); }
        L.text += n.data[i]; L.left = Math.min(L.left, b.left); L.right = Math.max(L.right, b.right);
      }
    }
    const labels = [...el.querySelectorAll('[class^="pp-chip"]')].map((ch) => {
      const b = ch.getBoundingClientRect(), pr = document.createElement('span');
      pr.style.cssText = 'display:inline-block;width:0;height:0;vertical-align:baseline';
      ch.appendChild(pr); const bl = pr.getBoundingClientRect().top; pr.remove();
      return { size: Math.round(parseFloat(getComputedStyle(ch).fontSize) * 0.75 * 10) / 10, baseline: r1(bl - o.top), left: r1(b.left - o.left), right: r1(b.right - o.left), top: r1(b.top - o.top), bottom: r1(b.bottom - o.top) };
    });
    return { ...c, got: { lines: lines.map((l) => ({ text: l.text.replace(/\s+/g, ' ').trim(), from: r1(l.left - o.left), to: r1(l.right - o.left), width: r1(l.right - l.left) })), labels } };
  });
}

// chat 15b (CR-S5): the space (pt) between a chip's border and the words before and after it on its line
function chip_gaps_of(list) {
  const root = document.querySelector('.pp-piece');
  return list.map((c) => {
    const el = root.querySelector(c.sel);
    if (!el) return { ...c, before: null, after: null };
    const b = el.getBoundingClientRect();
    const walker = document.createTreeWalker(el.closest('.pp-t'), NodeFilter.SHOW_TEXT);
    let prev = null, next = null, n;
    while ((n = walker.nextNode())) {
      if (el.contains(n) || !n.textContent.trim()) continue;
      const rr = document.createRange(); rr.selectNodeContents(n);
      const rs = [...rr.getClientRects()].filter((x) => x.width > 0.5 && x.bottom > b.top && x.top < b.bottom);
      if (!rs.length) continue;
      if (n.compareDocumentPosition(el) & Node.DOCUMENT_POSITION_FOLLOWING) prev = rs[rs.length - 1];
      else if (!next) next = rs[0];
    }
    const r1 = (v) => Math.round(v * 0.75 * 10) / 10;
    return { ...c, before: prev ? r1(b.left - prev.right) : null, after: next ? r1(next.left - b.right) : null };
  });
}

function boxes_of(foot_top) {
  const out = { items: [], faults: [] };
  const root = document.querySelector('.pp-piece');
  if (!root || root.querySelector('.pp-flip')) return out;
  const o = root.getBoundingClientRect();
  const pt = (r) => [(r.left - o.left) * 0.75, (r.top - o.top) * 0.75, (r.right - o.left) * 0.75, (r.bottom - o.top) * 0.75];
  let id = 0;
  root.querySelectorAll('.pp-t').forEach((el) => {
    const k = ++id, part = el.getAttribute('data-part') || '';
    const rr = document.createRange(); rr.selectNodeContents(el);
    // a line's box is its type's extent, the ascenders (0.77 em) over the baseline and the descenders (0.22 em) under it,
    // not the font's whole ascent and descent (0.97 and 0.24 em), which would make a 192 pt line meet the kicker over it
    const fs = parseFloat(getComputedStyle(el).fontSize) * 0.75;
    [...rr.getClientRects()].filter((b) => b.width > 0.5 && b.height > 0.5).forEach((b) => {
      const q = pt(b), lf = Math.min(fs, (q[3] - q[1]) / 1.21);
      out.items.push({ k, kind: 'text', part, box: [q[0], q[1] + 0.2 * lf, q[2], q[3] - 0.02 * lf], text: el.textContent.trim().slice(0, 30) });
    });
  });
  root.querySelectorAll('.pp-chart, .pp-mk, .pp-ask, .pp-ph').forEach((el) => {
    const kind = el.classList.contains('pp-ask') ? 'card' : el.classList.contains('pp-ph') ? 'frame' : el.classList.contains('pp-chart') ? 'chart' : 'mark';
    out.items.push({ k: ++id, kind, part: el.getAttribute('data-part') || '', box: pt(el.getBoundingClientRect()) });
  });
  const hit = (a, b) => a[0] < b[2] - 0.5 && b[0] < a[2] - 0.5 && a[1] < b[3] - 0.5 && b[1] < a[3] - 0.5;
  const member = (t, c) => (c.kind === 'card' && /^ask/.test(t.part)) || (c.kind === 'frame' && /^placeholder/.test(t.part));
  const T = out.items.filter((x) => x.kind === 'text'), B = out.items.filter((x) => x.kind !== 'text');
  const seen = new Set();
  for (let i = 0; i < T.length; i++) for (let j = i + 1; j < T.length; j++) {
    const a = T[i], b = T[j];
    if (a.k === b.k || !hit(a.box, b.box)) continue;
    const key = `${a.k}-${b.k}`; if (seen.has(key)) continue; seen.add(key);
    out.faults.push(`"${a.text}" meets "${b.text}" at ${a.box.map((v) => Math.round(v))} pt`);
  }
  for (const t of T) for (const b of B) {
    if (!hit(t.box, b.box) || member(t, b)) continue;
    const key = `${t.k}-${b.k}`; if (seen.has(key)) continue; seen.add(key);
    out.faults.push(`"${t.text}" meets a ${b.kind} (${b.part || b.kind}) at ${t.box.map((v) => Math.round(v))} pt`);
  }
  for (let i = 0; i < B.length; i++) for (let j = i + 1; j < B.length; j++) {
    const a = B[i], b = B[j];
    if (a.kind === 'mark' || b.kind === 'mark' || !hit(a.box, b.box)) continue;
    out.faults.push(`a ${a.kind} (${a.part}) meets a ${b.kind} (${b.part}) at ${a.box.map((v) => Math.round(v))} pt`);
  }
  if (foot_top) for (const x of out.items) if (x.part !== 'foot' && x.part !== 'lockmark' && x.box[3] > foot_top + 0.5)
    out.faults.push(`${x.kind === 'text' ? `"${x.text}"` : `a ${x.kind} (${x.part})`} enters the foot zone, ending on ${Math.round(x.box[3] * 10) / 10} pt (the zone from ${foot_top})`);
  return out;
}

function craft(blocks) {
  const out = [];
  for (const b of blocks) {
    const L = b.lines;
    if (L.length < 2) continue;
    const head = `"${L[0].text.replace(/\u00ad/g, '').trim().slice(0, 28)}…"`;
    const last = L[L.length - 1].text.replace(/\u00ad/g, '').trim();
    if (last.split(/\s+/).length < 2 || last.length < 12) out.push(`${head} ends on a widow, "${last}"`);
    // CR-S9 (chat 15b): never two hyphenated lines in a row (DD15a-1.7.2)
    L.slice(0, -1).forEach((l, i) => { if (i && /\u00ad\s*$/.test(l.text) && /\u00ad\s*$/.test(L[i - 1].text)) out.push(`${head} lines ${i} and ${i + 1} both end on a hyphen`); });
    L.slice(0, -1).forEach((l, i) => { if (l.w < 0.6 * b.w) out.push(`${head} line ${i + 1} fills ${Math.round(100 * l.w / b.w)} percent of its measure (the rag test: 60 or more)`); });
  }
  return out;
}

export async function build(args) {
  const { r, spec, o, browser, dir, facts, manifest, stem, fonts, tokens } = args;
  const out = await build_views(args);
  const faults = [...out.faults];
  // DR-416 (chat 15b): a second dark panel or red past 5 percent fails the piece; its Newsprint share is reported only
  const sh = share_faults(out);
  faults.push(...sh.faults);
  facts.shares = sh.shares;
  const [tw, th] = r.size;
  // the PDFs' title: the editor's (title), else the front's headline (Words for)
  const title = plain(r.W.title || (r.W.front && r.W.front.headline) || spec.plate_head);
  // the line check and the baselines, on the faces as the PNG draws them
  const check = [];
  for (const v of r.views) {
    const f = v.key;
    const pf = path.join(dir, `export-${f}.html`);
    const p = await browser.newPage({ viewport: { width: Math.round(v.w), height: Math.round(v.h) } });
    await p.goto('file://' + pf, { waitUntil: 'load' });
    await p.evaluate(() => document.fonts.ready);
    const bl = await p.evaluate(baselines_of);
    const blocks = await p.evaluate(lines_of);
    const bx = await p.evaluate(boxes_of, r.piece.foot_zone ? r.size[1] - r.piece.foot_zone - 8.25 + 0 : 0);
    const gu = (r.gutters || []).length ? await p.evaluate(gutters_of, r.gutters) : [];
    const cg = (r.chips || []).length ? await p.evaluate(chip_gaps_of, r.chips) : [];
    // Apply 3 (B13): an entry that names a view (`view`) is read in that view alone, so two forms of one piece may hold one
    // block to different lines (the poster's deck: four lines printed, three in the photograph form)
    const ls_list = (r.linesets || []).filter((c) => !c.view || c.view === f);
    const ls = ls_list.length ? await p.evaluate(line_sets_of, ls_list) : [];
    await p.close();
    for (const c of ls) {
      facts[`lines_${f}_${c.what}`] = c.got;
      if (!c.got) { faults.push(`${f}: ${c.what}: the block is missing`); continue; }
      const L = c.got.lines;
      if (L.length !== c.lines) faults.push(`${f}: ${c.what} sets ${L.length} line(s), not ${c.lines}`);
      else if (c.texts && c.texts.some((t, i) => t.replace(/\s+/g, ' ').trim() !== L[i].text)) faults.push(`${f}: ${c.what} sets "${L.map((l) => l.text).join(' / ')}", not "${c.texts.join(' / ')}"`);
      console.log(`  ${spec.id} ${f}: ${c.what}: ${L.map((l) => `"${l.text}" ${l.from} to ${l.to} pt (${l.width})`).join('; ')}; ${c.got.labels.map((x) => `label ${x.size} pt on ${x.baseline}, ${x.left} to ${x.right} pt`).join('; ') || 'no label'}`);
    }
    for (const c of cg) {
      facts[`chip_${f}_${c.what}`] = [c.before, c.after];
      if (c.before == null) continue;   // the view does not draw it
      if (Math.abs(c.before - c.after) > 0.5) faults.push(`${f}: ${c.what} stands ${c.before} pt after its word and ${c.after} pt before the next`);
    }
    for (const g of gu) {
      facts[`gutter_${f}_${g.what}`] = g.gap;
      if (g.gap == null) faults.push(`${f}: ${g.what}: a block is missing`);
      else if (g.gap < g.min - 0.1) faults.push(`${f}: ${g.what} stand ${g.gap} pt apart, under ${g.min}`);
    }
    faults.push(...bx.faults.map((x) => `${f}: ${x}`));
    for (const b of bl) if (Math.abs(b.got - b.want) > 0.1) faults.push(`${f}: "${b.text}" sits its first baseline at ${b.got} pt, not ${b.want}`);
    for (const c of r.checks) {
      if (c.view && c.view !== f) continue;
      const last = await (async () => { const p2 = await browser.newPage({ viewport: { width: Math.round(v.w), height: Math.round(v.h) } });
        await p2.goto('file://' + pf, { waitUntil: 'load' }); await p2.evaluate(() => document.fonts.ready);
        const got = await p2.evaluate((sel) => { const el = document.querySelector(sel); if (!el) return null; const pg = (el.closest('.pp-face') || el.closest('.pp-piece')).getBoundingClientRect();
          const ps = [...el.querySelectorAll('p')]; const lastp = ps[ps.length - 1] || el; const pr = document.createElement('span'); pr.style.cssText = 'display:inline-block;width:0;height:0;vertical-align:baseline';
          lastp.appendChild(pr); const y = (pr.getBoundingClientRect().top - pg.top) * 0.75; pr.remove();
          // B28 (Apply 3): a block set in columns ends where its lowest column ends, which its last paragraph may not be; its
          // box's foot less `foot_under` (the space a last line keeps under its baseline) is its lowest baseline
          const yb = (el.getBoundingClientRect().bottom - pg.top) * 0.75;
          return { y: Math.round(y * 100) / 100, bottom: Math.round(yb * 100) / 100 }; }, c.sel);
        await p2.close(); return got == null ? null : (c.foot_under != null ? Math.round((got.bottom - c.foot_under) * 100) / 100 : got.y); })();
      facts[`last_${f}_${c.what}`] = last;
      if (last != null && last > c.last_max + 0.1) faults.push(`${f}: ${c.what} ends on ${last} pt, past ${c.last_max}`);
    }
    check.push(...craft(blocks).map((x) => `${f}: ${x}`));
    facts[`blocks_${f}`] = blocks;
  }
  facts.line_check = check;
  facts.layout_notes = [...NOTES];
  if (NOTES.length) { console.log(`  ${spec.id} provisional, layout notes: ${NOTES.length}`); NOTES.forEach((x) => console.log('    ' + x)); }
  facts.stands = r.stands;
  if (check.length) {
    console.log(`  ${spec.id} line check: ${check.length} block line(s) for the editor`);
    check.forEach((x) => console.log('    ' + x));
    if (spec.line_check === 'fault') faults.push(...check.map((x) => `line check: ${x}`));
  }
  // ranked item 1 (addendum 7.3): a stand-in fails the build
  if (r.stands.length) faults.push(`${r.stands.length} stand-in(s) where words are not written yet: ${r.stands.slice(0, 12).join(' ')}`);
  // the PDFs, from the same faces, with the static TrueType faces (CR-11)
  const pfonts = print_font_css();
  const date = o.date_set ? o.date : (spec.export_date || o.date);
  for (const kind of ['reading', 'press']) {
    const bleed = kind === 'press' ? (r.piece.bleed ?? BLEED) : 0;
    // the reading file: the running foot and the decoration leave the tags (aria-hidden), and pdf_tags.py --ua marks them as
    // artifacts (AL15a-8)
    const face = (f) => (kind === 'reading' ? r.html[f].replace(/ data-artifact="(pagination|layout)"(?! aria-hidden)/g, ' data-artifact="$1" aria-hidden="true"') : r.html[f]);
    const g = r.piece.ground === 'white' ? ' pp-white' : '';
    const sh = kind === 'press' && r.piece.sheet;
    // a folded piece prints as its flat sheet: each face in its place, face A turned 180 degrees so both stand upright
    const pages = sh ? [`<div class="pp-piece${g}" data-oa-view="sheet" style="width:${r3(sh.size[0] * PX)}px;height:${r3(sh.size[1] * PX)}px">`
      + sh.place.map(([f, y, flip]) => `<div class="pp-face${flip ? ' pp-flip' : ''}" style="top:${r3(y * PX)}px;height:${r3(th * PX)}px">${face(f)}</div>`).join('') + `</div>`]
      : r.faces.map((f) => `<div class="pp-piece${g}" data-oa-view="${f}" style="width:${r3(tw * PX)}px;height:${r3(th * PX)}px">${face(f)}</div>`);
    const [pw, ph] = sh ? sh.size : [tw, th];
    const page = pdf_page({ title, fonts: pfonts, tokens, kit_css: r.kit_css, body_css: r.css, ground: r.piece.ground, pages, w_pt: pw, h_pt: ph, bleed });
    const pf = path.join(dir, `pdf-${kind}.html`);
    fs.writeFileSync(pf, page);
    const p = await browser.newPage({ viewport: { width: Math.round((pw + 2 * bleed) * PX), height: Math.round((ph + 2 * bleed) * PX) } });
    await p.goto('file://' + pf, { waitUntil: 'load' });
    await p.evaluate(() => document.fonts.ready);
    const raw = path.join(dir, `chromium-${kind}.pdf`);
    await p.pdf({ path: raw, width: `${(pw + 2 * bleed) / 72}in`, height: `${(ph + 2 * bleed) / 72}in`, printBackground: true, tagged: kind === 'reading', outline: kind === 'reading', preferCSSPageSize: true });
    const heads = kind === 'reading' ? await heading_words(p) : null;   // AX-6 (chat 15b): the bookmarks' own words
    // B26 (R15, item 5): the kerning list, kept to the blocks this file prints (the explainer's grid view draws others)
    const letters_ = (t) => String(t).toLowerCase().replace(/[^0-9a-z]/g, '');
    const printed_ = kind === 'reading' ? letters_(await p.evaluate(() => document.body.textContent)) : '';
    const kern_here = [...KERN].filter((k) => printed_.includes(letters_(k)));
    await p.close();
    if (kind === 'reading') {
      const letter = tw === 612 && th === 792;
      const file = stem(spec.export_name) + (letter ? '-Reading-Letter.pdf' : '-Reading.pdf');
      const dest = o.export ? path.join(o.exports, file) : path.join(dir, file);
      fs.copyFileSync(raw, dest);
      // AL15a-8: the PDF/UA-1 step (pdf_tags.py --ua); the foot zone is the band under the foot's hairline (726 pt), 74 pt
      const ur = reading_pdf(dest, { title, w: Math.round(tw * PX), h: Math.round(th * PX), date, foot_zone: spec.foot_zone ?? r.piece.foot_zone ?? 0, outline: heads, actual: (r.actual || []).length ? r.actual : null, kern: kern_here });
      const tags = ur.report;
      faults.push(...ur.faults.map((x) => `reading PDF: ${x}`));
      const vp = verapdf(dest);
      if (!vp.ok) faults.push(...(vp.failed.length ? vp.failed.map((x) => `reading PDF, veraPDF ua1: ${x.rule} (${x.count}) ${x.description}`) : [`reading PDF, veraPDF: ${vp.error || 'no report'}`]));
      facts.reading_pdf = { file, bytes: fs.statSync(dest).size, tags, verapdf_ua1: vp.ok ? 'compliant' : vp.failed };
      if (o.export) manifest.files.push({ file, spec: spec.id, platform: letter ? 'print.office_pdf' : null, ...(letter ? {} : { expect: { width: Math.round(tw * PX), height: Math.round(th * PX) } }), format: 'pdf', tagged: true, title, pages: r.faces.length, kind: 'reading', note: 'the reading file: tagged, at trim, one page a face (AL15a-8)' });
      console.log(`  ${spec.id} reading PDF: ${file}, ${facts.reading_pdf.bytes.toLocaleString('en-US')} bytes, ${r.faces.length} page(s); veraPDF PDF/UA-1 ${vp.ok ? 'compliant' : 'fails ' + vp.failed.length + ' rule(s)'}${tags && tags.ua ? `; artifacts ${tags.ua.artifacts_pagination} pagination, ${tags.ua.artifacts_layout} layout` : ''}`);
    } else {
      const file = stem(spec.export_name) + '-Press-PDFX4.pdf';
      const dest = o.export ? path.join(o.exports, file) : path.join(dir, file);
      const pr = press_pdf(raw, dest, { title, date, bleed, work: path.join(dir, 'press') });
      facts.press_pdf = { file, bytes: fs.existsSync(dest) ? fs.statSync(dest).size : 0, report: pr.report };
      faults.push(...pr.faults.map((x) => `press PDF: ${x}`));
      if (o.export) manifest.files.push({ file, spec: spec.id, platform: spec.platform, format: 'pdf', kind: 'press', pages: r.piece.sheet ? 1 : r.faces.length, note: 'the press file: PDF/X-4 parts, CMYK through GRACoL2013UNC_CRPC3.icc, 9 pt bleed (DD15a-2.8, DD15a-4.0)' });
      const rep = pr.report || {};
      console.log(`  ${spec.id} press PDF: ${file}, ${facts.press_pdf.bytes.toLocaleString('en-US')} bytes; fonts ${(rep.fonts || []).map((x) => x.type).join(', ')}; TAC ${rep.proof ? rep.proof.pages.map((x) => x.tac_max).join('/') : '?'}; ${pr.faults.length} fault(s)`);
    }
  }
  // PR-9 (chat 15b): the plate's views drop the checks' measuring attributes, after every check above has read them
  facts.measures_dropped_bytes = drop_measures(out);
  if (facts.measures_dropped_bytes) console.log(`  ${spec.id}: ${facts.measures_dropped_bytes.toLocaleString('en-US')} bytes of measuring attributes left out of the plate`);
  return { ...out, faults };
}
