// Slide deck renderer (chat 15, Engineer P; DD15a-4.3 with the design director's chat 15 corrections; AL15a-10; DV15a-3,
// DV15a-12; DV15-3): A47, the three slides of chapter 25 (P03 cover, P04 content, P05 data) as one deck.
//
// Each slide draws at 1,920 by 1,080 px on the slide grid (120 px side margins, 96 px top and foot, twelve columns of 118 px
// with 24 px gutters, a 24 px baseline) and the slide scale, every text block placed by its first baseline. Slides stay in
// sRGB (DV15a-3). Words: phase4_ch25_build.py --page-words A47 (the editor's P03 to P05); a word not written yet prints as
// its key in brackets and is listed. S04 is the chart kit's own drawing at 600 kit px, set 2.8 times (1,680 px).
//
// Exports: each slide's PNG at 1,920 by 1,080 px; the slide PDF, tagged (AL15a-10, AL15a-8), each slide a page followed by
// its notes page, so the whole source line and the speaker notes are text in the file, through tools/pdf_tags.py --ua and
// checked by veraPDF; the .pptx at 13.333 by 7.5 in by tools/slides_pptx.py (python-pptx): live text in the faces named
// Inter, Inter SemiBold, Inter Tight ExtraBold and Lora, every slide's title in its title placeholder, the shapes in reading
// order, alt text on the pictures, the lockmark and rules marked decorative, the speaker notes; then LibreOffice renders the
// .pptx headless, as the proof that it opens and draws.
//
// A producer's own deck (PR-3's slide half, chat 15c, DR-418): a content file with an id from A90 to A99 and a "words" key
// carries its words itself, in the shape phase4_ch25_build.py --page-words A47 prints (its "slides" list, one entry a
// slide, and the deck's title and switch), the entry under its id or under the guide deck's id it was copied from; this
// renderer reads them in place of chapter 25's generator and records no generator. Its "slides" key lists the slides' kinds
// in order ("cover", "content", "data"; A47's three when it is left out), so a deck may hold one slide. Its "chart" (the
// data slide's) names a spec in the content file's folder first (s192.json), its dataset read from that folder too.
// README.md, "A slide"
import fs from 'fs';
import path from 'path';
import { spawnSync } from 'child_process';
import { ROOT, esc, mark, pair_r, plain_words } from '../lib.mjs';
import { build_views, chart_still, page_words } from './kit-frame.mjs';
import { drop_measures, heading_words, share_faults, print_font_css, reading_pdf, verapdf } from './print-parts.mjs';
import { own_chart_still, own_table } from './own-chart.mjs';
import { whole_runs } from './video-frame.mjs';

export const type = 'slide-deck';
// the chart's own table, as the chart kit writes it in its figure (K.figure), for the data slide's notes page: the values
// beside the chart's alt (AL15a-10, Rule 19.2); nothing redrawn
async function kit_table(id) {
  const CK = path.join(ROOT, 'work/build/chart-kit');
  const m = await import(path.join(CK, 'oa-chart.mjs'));
  const K = m.load_kit();
  const sp = path.join(CK, 'specs', `${id}.json`);
  const spec = JSON.parse(fs.readFileSync(sp, 'utf8'));
  const res = m.run_spec(spec, { grounds: ['newsprint'], widths: [1440], spec_path: sp, sweep: false, no_narrow: true });
  const fig = K.figure(spec, res.rows, { id: `sd-${id}`, svg: '<!--x-->', guide: true });
  return (fig.match(/<table[\s\S]*?<\/table>/) || [''])[0];
}
const GEN25 = 'work/build/scripts/phase-4/phase4_ch25_build.py';
const WORDMARK = 'work/build/assets/identity/wordmark/20261229_Wordmark-Display-Master.svg';
// Apply 3b (C1, DR-492): a slide's picture is made at twice size and its PDF prints, so the lockmark at 48 px draws its
// smooth display master
const LOCKD = 'work/build/assets/identity/lockmark/20261229_Lockmark-Smooth-Display-Master.svg';
const W = 1920, H = 1080, S = 2.8;
const CX = (c) => 120 + (c - 1) * 142;
const SPAN = (k) => k * 142 - 24;
const r3 = (x) => Math.round(x * 1000) / 1000;
// the slide scale (px at 1,920; pt in the .pptx is px / 2)
const STY = {
  display: { face: 'it', w: 800, size: 120, lh: 120, track: -0.03 },
  title: { face: 'it', w: 800, size: 80, lh: 96, track: -0.025 },
  // B28 (Apply 3; Spec 12): the section slide's numeral and the ask slide's day, twelve baseline units
  figure: { face: 'it', w: 800, size: 288, lh: 288, track: -0.03 },
  body: { face: 'inter', w: 400, size: 48, lh: 72, track: 0 },
  caption: { face: 'inter', w: 400, size: 36, lh: 48, track: 0 },
  label: { face: 'inter', w: 700, size: 36, lh: 48, track: 0.06, caps: true },
  footer: { face: 'inter', w: 400, size: 28, lh: 48, track: 0 },
};
const FAM = { it: 'var(--oa-type-title-font-family)', inter: 'var(--oa-type-body-font-family)' };
// B26 (Apply 3b; DR-466, DR-505; Spec 17): the deck's three display styles (the title, section and figure styles at the
// slide's sizes) take print's word space of +0.025 em and the pair after r, each with its own tracking. A date set as a
// figure keeps its own spacing (.sd-date; DR-425's precedent)
const WORD_SPACE = 0.025;
const PAIR = { display: STY.display.track, title: STY.title.track, figure: STY.figure.track };
const FACE = { it: [0.96875, 0.24121], inter: [0.96875, 0.24121] };
function blo(st) {
  const s = STY[st], [a, d] = FACE[s.face], ra = Math.round(a * s.size), rd = Math.round(d * s.size);
  return Math.floor((s.lh - (ra + rd)) / 2) + ra;
}
const top_px = (st, bl) => r3(bl - blo(st));
// a style's record for the .pptx (weight as "weight": "w" is a block's width)
const SREC = (st) => { const s = STY[st]; return { face: s.face, weight: s.w, size: s.size, lh: s.lh, track: s.track, caps: !!s.caps }; };

// B26 (Apply 3b; R15, item 5): the source words of every block drawn with a kerning span, for pdf_tags.py --kern
const KERN = new Set();
const STANDS = [];
const NOTES = [];
const TABLE = { html: '' };   // layout faults a provisional build reports and places (content file "provisional": true)
const ONE_LINE = [];   // chat 15c (CR-S14): blocks that must set on one line, read in the slide as drawn: { view, sel, what }
let ASK = null;        // Apply 3 (L5): the ask slide's words and place in the deck, for the build's second drawing of it
const MAX_LINES = [];  // Apply 3 (B28): blocks that may set so many lines and no more, read the same way: { view, sel, max, what }
function wd(o, key, where) {
  const v = key.split('.').reduce((x, k) => (x == null ? x : x[k]), o);
  if (v != null && v !== '' && !(Array.isArray(v) && !v.length)) return v;
  const k = `⟦${where}.${key}⟧`;
  STANDS.push(k);
  return k;
}
const nbfig = (h) => h.replace(/(\S) (\d)/g, '$1 $2');
const tx = (s) => nbfig(esc(s));
const chip = (w) => `<span class="sd-chip">${esc(w)}</span>`;
function runs(v) {
  if (typeof v === 'string') return tx(v);
  if (!Array.isArray(v)) return '';
  return v.map((r) => {
    if (typeof r === 'string') return tx(r);
    const t = tx(r.text || '');
    if (!r.label) return t;
    const m = t.match(/^([\s\S]*?)(\S+)$/);
    return m ? `${m[1]}<span class="sd-glue">${m[2]}${chip(r.label)}</span>` : t + chip(r.label);
  }).join('');
}
// the same runs for the .pptx: [{ text, label? }]
const runs_of = (v) => (typeof v === 'string' ? [{ text: v }] : Array.isArray(v) ? v.map((r) => (typeof r === 'string' ? { text: r } : r)) : []);
const plain = (v) => runs_of(v).map((r) => `${r.text || ''}${r.label ? ` (${r.label})` : ''}`).join('');

// FE8-14 (Apply 3), as report-page.mjs: in a display style (Inter Tight) an apostrophe between two letters is kerned to the
// letters round it by a span: letter-spacing APOS em after the mark and a margin of APOS_L em before it (the design
// director's Spec 15, tuned at 128 px). The span holds the mark alone and no space, so the word stays one word; the .pptx
// keeps its words as they are
const APOS = -0.10, APOS_L = -0.02;
const apos = (html) => html.split(/(<[^>]*>)/).map((p, i) => (i % 2 ? p : p.replace(/(?<=\p{L})\u2019(?=\p{L})/gu, '<span class="sd-apos">\u2019</span>'))).join('');
// one text block by its first baseline (px), and its record for the .pptx
function T(deck, st, x, bl, w, v, o = {}) {
  const lines = Array.isArray(v) && v.length && typeof v[0] === 'string' && o.lines ? v : null;
  const html0 = lines ? lines.map(tx).join(' <br>') : runs(v);   // PR-6 (chat 15b): a space before each break, so the tags read whole words
  const html1 = STY[st] && STY[st].face === 'it' ? apos(html0) : html0;
  // B26 (Apply 3b; Spec 17b, R15): the r alone in its span in the display, title and figure styles, after the apostrophe's span; the
  // .pptx keeps its runs whole (deck.push below takes the words, never this markup)
  // (the ask slide's date lines, a date set as a figure, take neither the word space nor a span: Spec 17b)
  const html = PAIR[st] && o.role !== 'date' ? pair_r(html1, PAIR[st]) : html1;
  if (html !== html0 && !/aria-hidden="true"/.test(o.attrs || '')) KERN.add(plain_words(html0));
  deck.push({ kind: 'text', style: st, x, bl, top: top_px(st, bl), w, lines: lines || null, runs: lines ? null : runs_of(v), align: o.align || 'left',
    role: o.role || 'text', ink: o.ink || null, ...SREC(st) });
  const tag = o.tag || 'p';
  return `<${tag} class="sd-t sd-${st}${o.cls ? ' ' + o.cls : ''}" data-bl="${bl}"${o.attrs ? ' ' + o.attrs : ''} style="left:${r3(x)}px;top:${top_px(st, bl)}px;width:${r3(w)}px${o.align === 'right' ? ';text-align:right' : ''}">${html}</${tag}>`;
}
function M(deck, rel, x, y, w, h, o = {}) {
  deck.push({ kind: 'mark', file: rel, x, y, w, h, alt: o.label || null, decorative: !o.label, ink: o.ink || null, key: o.key });
  return mark(rel, { cls: `sd-mk${o.cls ? ' ' + o.cls : ''}`, label: o.label || null, red: o.red || null, attrs: `data-part="${o.part || 'mark'}" style="left:${r3(x)}px;top:${r3(y)}px;width:${r3(w)}px;height:${r3(h)}px"` });
}

export function css() {
  return `
.sd{position:relative;box-sizing:border-box;width:${W}px;height:${H}px;overflow:hidden;background:var(--oa-color-surface-newsprint);color:var(--oa-color-text-primary-on-newsprint);font-kerning:normal;font-variant-ligatures:common-ligatures;font-synthesis:none}
.sd.sd-prussian{background:var(--oa-color-surface-prussian);color:var(--oa-color-text-primary-on-prussian)}
.sd>*{position:absolute;margin:0}
.sd p,.sd h1,.sd h2{margin:0}
.sd-t{position:absolute;margin:0;white-space:normal;text-wrap:pretty;hyphens:manual}
${Object.entries(STY).map(([k, s]) => `.sd-${k}{font-family:${FAM[s.face]};font-style:normal;font-weight:${s.w};font-size:${s.size}px;line-height:${s.lh}px;letter-spacing:${s.track}em;${PAIR[k] ? `word-spacing:${WORD_SPACE}em;` : ''}${s.caps ? 'text-transform:uppercase;' : ''}}`).join('\n')}
.sd-date{word-spacing:0}
.sd-glue{white-space:nowrap}
.sd-apos{letter-spacing:${APOS}em;margin-left:${APOS_L}em}
.sd-secondary{color:var(--oa-color-text-secondary-on-newsprint)}
.sd-grp{position:absolute;left:0;top:0;width:100%;height:100%}
.sd-card{position:absolute;box-sizing:border-box;border:2px solid var(--oa-color-border-strong-on-newsprint)}
.sd-band{position:absolute;left:0;right:0;top:0;height:24px;background:var(--oa-color-action-ask-fill-on-newsprint);box-shadow:inset 0 -2px var(--oa-color-border-strong-on-newsprint)}
.sd-chip{display:inline-block;box-sizing:content-box;margin-left:18px;padding:6px 12px 3px;border:2px solid currentColor;font-family:var(--oa-type-label-font-family);font-weight:700;font-size:36px;line-height:28px;letter-spacing:0.06em;text-transform:uppercase;vertical-align:baseline;white-space:nowrap}
.sd-mk{position:absolute;display:block;overflow:visible;color:var(--oa-color-text-primary-on-newsprint);--amp:var(--oa-color-identity-signature-on-newsprint);--lever:var(--oa-color-identity-signature-on-newsprint);--link:var(--oa-color-palette-stone)}
.sd-prussian .sd-mk{color:var(--oa-color-palette-white);--amp:var(--oa-color-palette-white);--lever:var(--oa-color-palette-white);--link:var(--oa-color-palette-white)}
.sd-ev{white-space:nowrap}
.sd-evchip{display:inline-block;padding:6px 12px 3px;line-height:28px;background:var(--oa-chart-color-chip-fill-on-newsprint);color:var(--oa-chart-color-chip-label-on-newsprint);vertical-align:baseline}
.sd-evgrade{margin-left:18px}
.sd-chart{position:absolute}
.sd-chart .oac-svg{display:block;max-width:none}
.sd .sd-chart{--oa-chart-color-secondary:var(--oa-chart-color-label-on-newsprint)}
.sd-notes{position:relative;box-sizing:border-box;width:${W}px;height:${H}px;padding:96px 120px;background:var(--oa-color-surface-white);color:var(--oa-color-text-primary-on-newsprint);font-family:var(--oa-type-body-font-family)}
.sd-notes h2,.sd-notes h3{margin:0 0 24px;font-family:var(--oa-type-title-font-family);font-weight:800;font-size:48px;line-height:72px}
.sd-notes p{margin:0 0 16px;font-size:26px;line-height:36px;max-width:1680px}
.sd-notes{min-height:${H}px;height:auto;-webkit-box-decoration-break:clone;box-decoration-break:clone}
.sd-notes .sd-table{break-inside:avoid}
.sd-table table{border-collapse:collapse;font-size:26px;line-height:36px;font-variant-numeric:tabular-nums}
.sd-table caption{text-align:left;font-weight:700;padding-bottom:8px}
.sd-table th,.sd-table td{padding:4px 32px 4px 0;text-align:left;border-bottom:1px solid var(--oa-color-border-hairline-on-newsprint)}
`;
}

// ------------------------------------------------------------------------------------------------- the three slides
function cover(s, deck, where) {
  let h = '';
  const k = 36 / 100;      // L1's display master at cap height 36 px
  h += M(deck, WORDMARK, 120, 144 - 104 * k, r3(978.31 * k), r3(108 * k), { label: plain(wd(s, 'wordmark_read_aloud', where)), part: 'wordmark', ink: 'white', key: 'wordmark-white' });
  h += T(deck, 'label', 120, 336, SPAN(12), wd(s, 'kicker', where), { role: 'kicker', ink: 'white' });
  h += T(deck, 'display', 120, 456, SPAN(12), wd(s, 'title', where), { tag: 'h1', lines: true, role: 'title', ink: 'white' });
  h += T(deck, 'body', 120, 672, SPAN(12), wd(s, 'tagline', where), { role: 'body', ink: 'white' });
  h += T(deck, 'caption', 120, 912, SPAN(12), wd(s, 'audience', where), { role: 'body', ink: 'white' });
  h += M(deck, LOCKD, 1752, 936, 48, 48, { part: 'sign-off', ink: 'white', key: 'lockmark-white' });
  return { html: h, ground: 'prussian' };
}
function head(s, deck, where, key = 'section_label') {
  // Rule 08.2's page header: the lockmark's smooth display master, 48 px, at x 120, y 96 to 144, the section label beside it on 132
  return M(deck, LOCKD, 120, 96, 48, 48, { part: 'lockmark', ink: 'newsprint', key: 'lockmark' })
    + T(deck, 'label', 192, 132, SPAN(7), wd(s, key, where), { role: 'header' });
}
// B28 (Apply 3; FE8-12, the design director's Spec 12): two more layouts, both on Newsprint.
// The section slide opens a section: the header; the section's numeral at the figure size in the ground's secondary ink,
// its ink on the left margin (the figure's side bearing is 4.5 px at 288 px), baseline 480, hidden from a screen reader as
// the content slide's number is; the section's question in Display on 744 and 864, the slide's title; the footer. No source
// line, no red but the lockmark's own, no Prussian
function section(s, deck, where) {
  let h = head(s, deck, where);
  h += T(deck, 'figure', 120 - 4.5, 480, SPAN(6), wd(s, 'section_number', where), { role: 'number', cls: 'sd-secondary', ink: 'secondary', attrs: 'aria-hidden="true"' });
  h += T(deck, 'display', 120, 744, SPAN(12), wd(s, 'title', where), { tag: 'h1', lines: true, role: 'title', attrs: 'data-part="question"' });
  MAX_LINES.push({ view: 'section', sel: '[data-part="question"]', max: 2, what: 'the question' });
  h += T(deck, 'footer', 1800 - SPAN(4), 1032, SPAN(4), wd(s, 'foot', where), { role: 'footer', align: 'right' });
  return { html: h, ground: 'newsprint' };
}
// The ask slide ends a deck on one step with its date: the header, with the kicker as its label; a card with a 2 px Charcoal
// keyline from 120, 216 to 1800, 912 and, inside the keyline at its head, the wordless red band, 24 px tall with its 2 px
// Charcoal foot rule (the poster's card at the slide's scale; the slide's one working red); in the card the day at the
// figure size on 504, the weekday and the month in Title on 408 and 504 from x 576, and the step in Title from 648, three
// lines at most, its Illustrative label the 36 px chip glued to the word it labels; under the card one line in Caption on
// 984; the footer. The day and the date lines read once, as the full date (one picture named by it, as the report's page 16
// tags its own); the step is the slide's title. The card, the band and its rule are drawing
// The fix turn (the design director's L5 and L6): where the step takes two lines, every block inside the card sits 48 px
// lower (the day on 552, the date lines on 456 and 552, the step on 696 and 792), so the card's words stand centred in it;
// with three lines Spec 12's places stand. The slide is drawn for three lines first, the build counts the step's lines in
// the browser and draws it again where it counts two. The line under the card is body text, 48 on 72, one line
function ask(s, deck, where, lines = 3) {
  const dy = lines === 2 ? 48 : 0;
  let h = head(s, deck, where, 'kicker');
  deck.push({ kind: 'rect', x: 120, y: 216, w: 1680, h: 696, line: 'ink', line_w: 2, key: 'card' },
    { kind: 'rect', x: 122, y: 218, w: 1676, h: 22, fill: 'red', key: 'band' }, { kind: 'rect', x: 122, y: 240, w: 1676, h: 2, fill: 'ink', key: 'band-rule' });
  h += `<div class="sd-card" data-part="card" style="left:120px;top:216px;width:1680px;height:696px"><i class="sd-band" aria-hidden="true" data-red="working" data-red-job="the step a reader can take"></i></div>`;
  const dl = Array.isArray(s.date_lines) ? s.date_lines : [wd(s, 'date_lines', where)];
  const day = plain(wd(s, 'day', where)), my = String(dl[1] || '').match(/^(\S+)\s+(\d{4})$/);
  const full = s.date || (my ? `${dl[0]}, ${my[1]} ${day}, ${my[2]}` : `${dl.join(' ')} ${day}`);
  h += `<div class="sd-grp" role="img" aria-label="${esc(full)}" data-part="date-block">`
    + T(deck, 'figure', 168 - 4.5, 504 + dy, 400, day, { role: 'day', attrs: 'aria-hidden="true" data-part="day"' })
    + T(deck, 'title', 576, 408 + dy, 1176, dl, { tag: 'p', lines: true, role: 'date', cls: 'sd-date', attrs: 'aria-hidden="true" data-part="date"' }) + `</div>`;
  h += T(deck, 'title', 168, 648 + dy, 1584, wd(s, 'step', where), { tag: 'h1', role: 'title', attrs: 'data-part="step"' });
  MAX_LINES.push({ view: 'ask', sel: '[data-part="step"]', max: 3, what: 'the step' }, { view: 'ask', sel: '[data-part="date"]', max: 2, what: 'the date lines' });
  h += T(deck, 'body', 120, 984, SPAN(12), wd(s, 'foot_line', where), { role: 'body', attrs: 'data-part="foot-line"' });
  ONE_LINE.push({ view: 'ask', sel: '[data-part="foot-line"]', what: 'the line under the card' });
  h += T(deck, 'footer', 1800 - SPAN(4), 1032, SPAN(4), wd(s, 'foot', where), { role: 'footer', align: 'right' });
  return { html: h, ground: 'newsprint' };
}
function content(s, deck, where) {
  let h = head(s, deck, where);
  h += T(deck, 'display', 120, 360, SPAN(4), wd(s, 'section_number', where), { role: 'number', attrs: 'aria-hidden="true"' });
  h += T(deck, 'title', 120, 480, SPAN(10), wd(s, 'title', where), { tag: 'h1', lines: true, role: 'title' });
  h += T(deck, 'body', 120, 672, SPAN(8), wd(s, 'body', where), { role: 'body', attrs: 'data-k="body"' });
  h += T(deck, 'caption', 120, 1032, SPAN(8), wd(s, 'source_line', where), { role: 'source', cls: 'sd-nowrap' });
  h += T(deck, 'footer', 1800 - SPAN(4), 1032, SPAN(4), wd(s, 'foot', where), { role: 'footer', align: 'right' });
  return { html: h, ground: 'newsprint' };
}
async function data(s, deck, where, faults, spec, key = 'data') {
  let h = head(s, deck, where);
  // chat 15c (CR-S14, DD15a-4.3's P05 row): the evidence chip and grade line leave the header row's right end and set at the
  // left, under the section label, at x 120 on baseline 192 (unit 8), one line in columns 1 to 12, as the report and the
  // explainer set theirs under the kicker; the header row keeps the lockmark and the section label only
  const ev = `${tx(wd(s, 'evidence_label', where))}`, gl = tx(wd(s, 'grade_line', where));
  deck.push({ kind: 'text', style: 'caption', x: 120, bl: 192, top: top_px('caption', 192), w: SPAN(12), runs: [{ text: plain(s.evidence_label), chip: true }, { text: '  ' + plain(s.grade_line) }], align: 'left', role: 'evidence', ...SREC('caption') });
  h += `<p class="sd-t sd-caption sd-ev" data-bl="192" data-part="evidence" style="left:120px;top:${top_px('caption', 192)}px;width:${SPAN(12)}px"><span class="sd-evchip sd-label">${ev}</span><span class="sd-evgrade">${gl}</span></p>`;
  // "A47 fit" (the design director, 02:32 UTC), with chat 15c's CR-S14: the title in one line on 288 (was 240), the measure
  // line in one line on 360 (was two, on 312 and 360; the slide's own short form, a second line a build fault), S04 at its
  // full 600 kit px from 408 (it stands 201 kit px at every width), ending 970.8, by 984
  h += T(deck, 'title', 120, 288, SPAN(12), wd(s, 'title', where), { tag: 'h1', lines: true, role: 'title' });
  h += T(deck, 'caption', 120, 360, SPAN(12), wd(s, 'measure_line', where), { role: 'measure', attrs: 'data-part="measure"' });
  ONE_LINE.push({ view: key, sel: '[data-part="measure"]', what: 'the measure line' }, { view: key, sel: '[data-part="evidence"]', what: 'the evidence line' });
  const id = String(spec.chart || 's04').toLowerCase();
  // EP15-3 (the design director, chat 15): S04 at 498 kit px across columns 1 to 10 (1,396 px) from 504; if it passes 984,
  // the next narrower width that ends by 984, never under the desk arrangement's 480 kit px
  // PR-3 (chat 15c): a producer's chart spec in the content file's folder comes first, its dataset read from that folder
  const own_sp = OWN ? path.join(OWN.dir, `${id}.json`) : null;
  const kpx = 600, d = own_sp && fs.existsSync(own_sp) ? await own_chart_still(own_sp, kpx, OWN.dir) : await chart_still(id, kpx), TOP = 408;
  faults.push(...d.faults.map((x) => `${id} at ${kpx} kit px: ${x}`));
  const cw = r3(d.w * S), ch = r3(d.h * S);
  if (TOP + ch > 984 + 0.5) faults.push(`data: ${id} draws ${ch} px tall at ${kpx} kit px from ${TOP}, past 984 (A47 fit)`);
  let svg = d.svg.replace(/<svg\b/, `<svg style="width:${cw}px;height:${ch}px"`);
  svg = svg.replace(/\s(role|aria-labelledby|aria-describedby|aria-label|aria-hidden)="[^"]*"/g, '').replace(/<title>[\s\S]*?<\/title>|<desc>[\s\S]*?<\/desc>/g, '')
    .replace(/<svg\b/, `<svg role="img" aria-label="${esc(plain(wd(s, 'chart_alt', where)))}"`);
  h += `<div class="sd-chart oa-surface-newsprint" data-part="chart" style="left:120px;top:${TOP}px;width:${cw}px;height:${ch}px">${svg}</div>`;
  deck.push({ kind: 'chart', x: 120, y: TOP, w: cw, h: ch, alt: plain(wd(s, 'chart_alt', where)), key: 'chart' });
  h += T(deck, 'caption', 120, 1032, SPAN(8), wd(s, 'source_line', where), { role: 'source', cls: 'sd-nowrap' });
  h += T(deck, 'footer', 1800 - SPAN(4), 1032, SPAN(4), wd(s, 'foot', where), { role: 'footer', align: 'right' });
  return { html: h, ground: 'newsprint', kit_css: d.css };
}

// the five layouts; a deck whose content file names no "slides" draws the first three, as A47 did before B28
const KEYS = ['cover', 'content', 'data', 'section', 'ask'];
const KEYS3 = ['cover', 'content', 'data'];
// PR-3 (chat 15c): a producer's content file (A90 to A99) with its own words, and its folder; set by render()
let OWN = null;
function own_words(spec) {
  const w = spec.words || {};
  if (w[spec.id]) return w[spec.id];
  const ks = Object.keys(w);
  return ks.length === 1 && /^A\d\d$/.test(ks[0]) && w[ks[0]] && typeof w[ks[0]] === 'object' ? w[ks[0]] : w;
}
export async function render(spec) {
  // ED15c-2 (chat 15d): chapter 25's renderers read their alts by whole runs (video-frame.mjs, alt_misses)
  whole_runs();
  STANDS.length = 0;
  NOTES.length = 0;
  KERN.clear();
  ONE_LINE.length = 0;
  MAX_LINES.length = 0;
  ASK = null;
  TABLE.html = '';
  OWN = /^A9\d$/.test(String(spec.id)) && spec.words ? { spec, dir: spec.__dir || process.cwd() } : null;
  let all = {};
  if (!OWN) { try { all = page_words(GEN25); } catch (e) { all = {}; } }
  const Wd = OWN ? own_words(spec) : (all[spec.id] || {});
  // the slides' kinds in order: the content file's "slides" (a producer's deck), else A47's three
  const kinds = Array.isArray(spec.slides) && spec.slides.length ? spec.slides : KEYS3;
  const faults = [], views = [], decks = [], html = {};
  for (const k of kinds) if (!KEYS.includes(k)) faults.push(`${spec.id}: "slides" names ${JSON.stringify(k)}; a slide is "cover", "content", "data", "section" or "ask"`);
  const slides = Wd.slides || kinds.map(() => ({}));
  let kit_css = '';
  for (let i = 0; i < kinds.length; i++) {
    const kind = KEYS.includes(kinds[i]) ? kinds[i] : 'content';
    // a kind drawn twice takes its place in the deck after its name, so each view and export keeps its own key
    const key = kinds.filter((k) => k === kinds[i]).length > 1 ? `${kind}-${i + 1}` : kind;
    const s = slides[i] || {}, deck = [], where = `${spec.id}.slides.${i}`;
    const out = kind === 'cover' ? cover(s, deck, where) : kind === 'content' ? content(s, deck, where) : kind === 'section' ? section(s, deck, where)
      : kind === 'ask' ? ask(s, deck, where) : await data(s, deck, where, faults, spec, key);
    // B28 (Apply 3; the main session's ruling of 21:58 UTC): a slide's picture is numbered by its place in the deck, so a
    // producer's files stand in the deck's order (1 Cover, 2 Section, 3 Content, 4 Data, 5 Ask). A slide first drawn after
    // the deck's own date takes the date its content file gives it ("new_exports": { kind: "20261215" }); the others keep
    // the deck's date
    const ex = { date: (spec.new_exports || {})[kinds[i]] || null };
    if (out.kit_css) kit_css = out.kit_css;
    html[key] = `<div class="sd${out.ground === 'prussian' ? ' sd-prussian' : ''}" data-oa-application="${esc(spec.id)}" data-oa-view="${key}">${out.html}</div>`;
    const alt = s.alt || `⟦${where}.alt⟧`;
    if (!s.alt) STANDS.push(`⟦${where}.alt⟧`);
    if (kind === 'data') {
      const cid = String(spec.chart || 's04').toLowerCase(), own_sp = OWN ? path.join(OWN.dir, `${cid}.json`) : null;
      TABLE.html = own_sp && fs.existsSync(own_sp) ? await own_table(own_sp, OWN.dir) : await kit_table(cid);
    }
    if (kind === 'ask') ASK = { s, where, i, key, id: spec.id };
    decks.push({ key, ground: out.ground, title: plain(Array.isArray(s.title) ? s.title.join(' ') : s.title || `⟦${where}.title⟧`), notes: (s.speaker_notes || []).map(plain), shapes: deck, name: s.name || key });
    // 15c-GC-2 (chat 15d): Rule 25.5's plate sets the cover and the content slide two to a row, about 122 px each at a 360 px
    // window, so their overlay keys are sized to that width (min_draw); a data slide drawn alone keeps ROW_MIN
    views.push({ key, w: W, h: H, theme: out.ground === 'prussian' ? 'dark' : 'light', alt, html: html[key], live: [120, 96, 1680, 888 + 96], floor_px: 28,
      ...(kind === 'data' ? {} : { min_draw: 122 }),
      export: { name: `${spec.export_name}-${i + 1}-${key[0].toUpperCase()}${key.slice(1)}-1920x1080`, platform: 'slides.png_export', ...(ex.date ? { date: ex.date } : {}) },
      // the legend line is the editor's (ED15-R5: each slide's `legends`, by view)
      layers: [{ x: 120, y: 96, w: 1680, h: 888, label: ((s.legends || {})[key] || [])[0] || (STANDS.push(`⟦${where}.legends.${key}.0⟧`), `⟦${where}.legends.${key}.0⟧`) }] });
  }
  return { id: spec.id, type, css: css(), kit_css, place_kit_css: false, views, faults, html, decks, W: Wd, stands: [...new Set(STANDS)],
    one_line: [...ONE_LINE, ...MAX_LINES], ask: ASK,
    words_records: OWN ? [] : [{ generator: GEN25, id: spec.id }], words_from: OWN ? `${spec.id}'s content file` : GEN25, plate: { head: spec.plate_head, line: spec.plate_line }, switch_words: Wd.switch || (Wd.deck && Wd.deck.switch) || (STANDS.push(`⟦${spec.id}.switch⟧`), `⟦${spec.id}.switch⟧`) };
}

// ------------------------------------------------------------------------------------------------- build
export async function build(args) {
  const { r, spec, o, browser, dir, manifest, stem, facts, tokens } = args;
  // L5 (Apply 3, the fix turn): the ask slide's step is counted as the browser sets it, with the slide's own faces, before
  // any view is captured; at two lines the slide is drawn again with its card's blocks 48 px lower, and the step is then held
  // to the count the drawing took
  if (r.ask) {
    const mf = path.join(dir, 'measure-ask.html');
    fs.writeFileSync(mf, `<!doctype html><html lang="en-US"><head><meta charset="utf-8"><style>${args.fonts || ''}</style><style>${tokens}</style><style>${r.kit_css}</style><style>html,body{margin:0;padding:0}${r.css}</style></head><body>${r.html[r.ask.key]}</body></html>`);
    const mp = await browser.newPage({ viewport: { width: W, height: H } });
    await mp.goto('file://' + mf, { waitUntil: 'load' });
    await mp.evaluate(() => document.fonts.ready);
    const n = await mp.evaluate(() => {
      const el = document.querySelector('[data-part="step"]'), tops = [], tw = document.createTreeWalker(el, NodeFilter.SHOW_TEXT);
      for (let t = tw.nextNode(); t; t = tw.nextNode()) {
        if (t.parentElement.closest('.sd-chip')) continue;
        for (let i = 0; i < t.length; i++) { if (!t.data[i].trim()) continue; const rr = document.createRange(); rr.setStart(t, i); rr.setEnd(t, i + 1); const b = rr.getBoundingClientRect(); if (b.width && !tops.some((q) => Math.abs(q - b.top) < 4)) tops.push(b.top); }
      }
      return tops.length;
    });
    await mp.close();
    if (n === 2) {
      const deck = [], keep = [ONE_LINE.length, MAX_LINES.length];
      const again = ask(r.ask.s, deck, r.ask.where, 2);
      ONE_LINE.length = keep[0]; MAX_LINES.length = keep[1];
      r.html[r.ask.key] = `<div class="sd" data-oa-application="${esc(r.ask.id)}" data-oa-view="${r.ask.key}">${again.html}</div>`;
      r.views[r.ask.i].html = r.html[r.ask.key];
      r.decks[r.ask.i].shapes = deck;
    }
    r.one_line.push({ view: r.ask.key, sel: '[data-part="step"]', max: n === 2 ? 2 : 3, exact: n === 2 ? 2 : null, what: 'the step, as the card was drawn for it' });
    console.log(`  ${spec.id} ask: the step sets ${n} line(s); the card's blocks ${n === 2 ? 'sit 48 px lower (L5)' : 'keep Spec 12\u2019s places'}`);
  }
  const out = await build_views(args);
  const faults = [...out.faults];
  // DR-416 (chat 15b): a second dark panel or red past 5 percent fails the piece; its Newsprint share is reported only
  const sh = share_faults(out);
  faults.push(...sh.faults);
  facts.shares = sh.shares;
  // the creative director's ranked item 1 (addendum 7.3): a stand-in fails the build, never warns
  if (r.stands.length) faults.push(`${r.stands.length} stand-in(s) where words are not written yet: ${r.stands.join(' ')}`);
  facts.layout_notes = [...NOTES];
  if (NOTES.length) { console.log(`  ${spec.id} provisional, layout notes: ${NOTES.length}`); NOTES.forEach((x) => console.log('    ' + x)); }
  facts.stands = r.stands;
  // chat 15c (CR-S14): a block that must set on one line (slide 3's evidence line and measure line), its lines counted in the
  // slide as drawn: each letter's box outside a chip, grouped by its line's top; a second line fails the build
  for (const c of r.one_line || []) {
    const p = await browser.newPage({ viewport: { width: W, height: H } });
    await p.goto('file://' + path.join(dir, `export-${c.view}.html`), { waitUntil: 'load' });
    await p.evaluate(() => document.fonts.ready);
    const got = await p.evaluate((sel) => {
      const el = document.querySelector(sel);
      if (!el) return null;
      const tops = [], tw = document.createTreeWalker(el, NodeFilter.SHOW_TEXT);
      for (let n = tw.nextNode(); n; n = tw.nextNode()) {
        if (n.parentElement.closest('.sd-chip, .sd-evchip')) continue;
        for (let i = 0; i < n.length; i++) {
          if (!n.data[i].trim()) continue;
          const rr = document.createRange(); rr.setStart(n, i); rr.setEnd(n, i + 1);
          const b = rr.getBoundingClientRect();
          if (b.width && !tops.some((t) => Math.abs(t - b.top) < 4)) tops.push(b.top);
        }
      }
      const rr = document.createRange(); rr.selectNodeContents(el);
      const xs = [...rr.getClientRects()].filter((b) => b.width > 0.5);
      return { lines: tops.length, right: xs.length ? Math.round(Math.max(...xs.map((b) => b.right)) * 10) / 10 : null };
    }, c.sel);
    await p.close();
    facts[`one_line_${c.view}_${c.what}`] = got;
    if (!got) faults.push(`${c.view}: ${c.what} is missing`);
    else if (c.exact && got.lines !== c.exact) faults.push(`${c.view}: ${c.what} sets ${got.lines} lines, not the ${c.exact} it was drawn for (L5)`);
    else if (c.max && got.lines > c.max) faults.push(`${c.view}: ${c.what} sets ${got.lines} lines, over ${c.max} (B28)`);
    else if (c.max) console.log(`  ${spec.id} ${c.view}: ${c.what} in ${got.lines} line(s) of ${c.max} at most, its words ending at ${got.right} px (the live area to 1800)`);
    else if (got.lines > 1) faults.push(`${c.view}: ${c.what} sets ${got.lines} lines, not one (CR-S14)`);
    else console.log(`  ${spec.id} ${c.view}: ${c.what} on one line, its words ending at ${got.right} px (the live area to 1800)`);
  }
  const date = o.date_set ? o.date : (spec.export_date || o.date);
  const title = plain(r.W.title || (r.W.deck && r.W.deck.title) || `⟦${spec.id}.title⟧`);
  if (!(r.W.title || (r.W.deck && r.W.deck.title))) faults.push(`a stand-in where words are not written yet: ⟦${spec.id}.title⟧`);
  // the pictures the .pptx places, each drawn by Chromium from the slide's own markup at twice size: the marks and the chart
  const pics = path.join(dir, 'pptx-pictures');
  fs.mkdirSync(pics, { recursive: true });
  const fonts = print_font_css();
  const page = (body, w, h) => `<!doctype html><html lang="en-US"><head><meta charset="utf-8"><title>${esc(title)}</title><style>${fonts}</style><style>${tokens}</style><style>${r.kit_css}</style><style>html,body{margin:0;padding:0;background:transparent}${r.css}</style></head><body>${body}</body></html>`;
  for (const [i, d] of r.decks.entries()) {
    const key = d.key;
    const f = path.join(dir, `pics-${key}.html`);
    fs.writeFileSync(f, page(r.html[key], W, H));
    const p = await browser.newPage({ viewport: { width: W, height: H }, deviceScaleFactor: 2 });
    await p.goto('file://' + f, { waitUntil: 'load' });
    await p.evaluate(() => document.fonts.ready);
    // hide everything but one shape, then capture its box on a transparent ground
    for (const [j, sh] of d.shapes.entries()) {
      if (sh.kind !== 'mark' && sh.kind !== 'chart') continue;
      const sel = sh.kind === 'chart' ? '.sd-chart' : `.sd-mk[data-part]`;
      const file = path.join(pics, `${key}-${j}.png`);
      // the picture keeps the slide's own ground behind it (opaque), so it sits on the .pptx's background as on the slide
      await p.evaluate(({ sel, x, y }) => {
        document.querySelectorAll('.sd > *').forEach((e) => { e.style.visibility = 'hidden'; });
        const el = [...document.querySelectorAll(sel)].find((e) => Math.abs(parseFloat(e.style.left) - x) < 0.5 && Math.abs(parseFloat(e.style.top) - y) < 0.5);
        if (el) el.style.visibility = 'visible';
      }, { sel, x: sh.x, y: sh.y });
      await p.screenshot({ path: file, clip: { x: sh.x, y: sh.y, width: sh.w, height: sh.h } });
      sh.png = file;
    }
    await p.close();
  }
  // the .pptx
  const deck_json = path.join(dir, 'deck.json');
  fs.writeFileSync(deck_json, JSON.stringify({ title, date, w: W, h: H, slides: r.decks }, null, 1));
  const pptx = stem(spec.export_name) + '.pptx';
  const pptx_dest = o.export ? path.join(o.exports, pptx) : path.join(dir, pptx);
  const pr = spawnSync('python3', ['-I', path.join(ROOT, 'work/build/app-kit/tools/slides_pptx.py'), deck_json, pptx_dest], { encoding: 'utf8' });
  if (pr.status !== 0) faults.push('slides_pptx.py: ' + (pr.stderr || pr.stdout).trim().slice(0, 400));
  let prep = null;
  try { prep = JSON.parse(pr.stdout); } catch (e) { faults.push('slides_pptx.py printed no report'); }
  if (prep) faults.push(...(prep.faults || []).map((x) => `pptx: ${x}`));
  facts.pptx = prep;
  // LibreOffice opens the .pptx headless and renders it, with the print faces in a fonts folder of its own
  if (fs.existsSync(pptx_dest)) {
    const home = path.join(dir, 'lo-home');
    const fdir = path.join(home, '.fonts');
    fs.mkdirSync(fdir, { recursive: true });
    const fr = spawnSync('python3', ['-I', path.join(ROOT, 'work/build/app-kit/tools/print_fonts.py'), '--json'], { encoding: 'utf8' });
    // one file a face, the Latin subset (the words' every character): two subset files under one family name let fontconfig
    // pick the Latin-Ext one, whose missing letters LibreOffice then draws from another face
    for (const x of JSON.parse(fr.stdout || '[]')) if (!/Latin-Ext/.test(x.file)) fs.copyFileSync(x.file, path.join(fdir, path.basename(x.file)));
    const lo = path.join(dir, 'lo');
    fs.rmSync(lo, { recursive: true, force: true });
    fs.mkdirSync(lo, { recursive: true });
    const lr = spawnSync('soffice', ['--headless', '--norestore', `-env:UserInstallation=file://${path.join(home, 'profile')}`, '--convert-to', 'pdf', '--outdir', lo, pptx_dest], { encoding: 'utf8', env: { ...process.env, HOME: home }, timeout: 240000 });
    const lpdf = path.join(lo, path.basename(pptx_dest).replace(/\.pptx$/, '.pdf'));
    const ok = lr.status === 0 && fs.existsSync(lpdf);
    facts.libreoffice = { ok, status: lr.status, stderr: (lr.stderr || '').slice(0, 300), pdf: ok ? lpdf : null };
    if (!ok) faults.push(`LibreOffice could not render the .pptx: ${(lr.stderr || lr.stdout || '').trim().slice(0, 200)}`);
    else {
      spawnSync('pdftoppm', ['-r', '72', '-png', lpdf, path.join(lo, 'slide')]);
      const pf = spawnSync('pdffonts', [lpdf], { encoding: 'utf8' });
      facts.libreoffice.fonts = (pf.stdout || '').split('\n').slice(2).filter(Boolean).map((l) => l.split(/\s+/)[0]);
      const pi = spawnSync('pdfinfo', [lpdf], { encoding: 'utf8' });
      facts.libreoffice.pages = +(((pi.stdout || '').match(/Pages:\s+(\d+)/) || [])[1] || 0);
      console.log(`  ${spec.id} .pptx: ${pptx}, ${fs.statSync(pptx_dest).size.toLocaleString('en-US')} bytes; LibreOffice renders ${facts.libreoffice.pages} slide(s), fonts ${facts.libreoffice.fonts.join(', ')}`);
    }
    if (o.export) manifest.files.push({ file: pptx, spec: spec.id, platform: 'slides.powerpoint', format: 'pptx', slides: r.decks.length, note: 'live text, the faces named, titles in their placeholders, speaker notes (AL15a-10)' });
  }
  // the slide PDF: each slide, then its notes page, tagged (AL15a-10, AL15a-8)
  // headings: the cover's title is the file's one H1; each other slide's title an H2; each notes page's head one level under
  // its slide's (veraPDF 7.4.2: H1 first, no level skipped)
  const pdfbody = r.decks.map((d, i) => `<section aria-label="${esc(`Slide ${i + 1}`)}">${i ? r.html[d.key].replace(/<h1 /g, '<h2 ').replace(/<\/h1>/g, '</h2>') : r.html[d.key]}</section>`
    + `<section class="sd-notes"><h${i ? 3 : 2}>${esc(`Notes for slide ${i + 1}`)}</h${i ? 3 : 2}>${d.notes.map((n) => `<p>${esc(n)}</p>`).join('') || `<p>${esc(`⟦${spec.id}.slides.${i}.speaker_notes⟧`)}</p>`}${/^data/.test(d.key) && TABLE.html ? `<div class="sd-table">${TABLE.html}</div>` : ''}</section>`).join('');
  const pdfhtml = `<!doctype html><html lang="en-US"><head><meta charset="utf-8"><title>${esc(title)}</title><style>${fonts}</style><style>${tokens}</style><style>${r.kit_css}</style><style>@page{size:${W}px ${H}px;margin:0}html,body{margin:0;padding:0}section{break-after:page}section:last-child{break-after:auto}${r.css}</style></head><body><main>${pdfbody}</main></body></html>`;
  const pf = path.join(dir, 'slides-pdf.html');
  fs.writeFileSync(pf, pdfhtml);
  const file = stem(spec.export_name) + '.pdf';
  const dest = o.export ? path.join(o.exports, file) : path.join(dir, file);
  const p = await browser.newPage({ viewport: { width: W, height: H } });
  await p.goto('file://' + pf, { waitUntil: 'load' });
  await p.evaluate(() => document.fonts.ready);
  await p.pdf({ path: dest, width: `${W}px`, height: `${H}px`, printBackground: true, tagged: true, outline: true, preferCSSPageSize: true });
  const heads = await heading_words(p);   // AX-6 (chat 15b): the bookmarks keep a space where a title breaks its line
  await p.close();
  const npages = +(((spawnSync('pdfinfo', [dest], { encoding: 'utf8' }).stdout || '').match(/Pages:\s+(\d+)/) || [])[1] || 0);
  // chat 15b: a slide's notes may run to a second page (the data slide's notes and its table); each slide still opens its own
  // page, then its notes, so the file holds at least two pages a slide
  if (npages < r.decks.length * 2) faults.push(`slide PDF: ${npages} pages; each slide and its notes page make ${r.decks.length * 2} at least`);
  const ur = reading_pdf(dest, { title, w: W, h: H, date, foot_zone: 0, outline: heads, kern: [...KERN] });
  faults.push(...ur.faults.map((x) => `slide PDF: ${x}`));
  const vp = verapdf(dest);
  if (!vp.ok) faults.push(...(vp.failed.length ? vp.failed.map((x) => `slide PDF, veraPDF ua1: ${x.rule} (${x.count}) ${x.description}`) : [`slide PDF, veraPDF: ${vp.error || 'no report'}`]));
  const pdff = spawnSync('pdffonts', [dest], { encoding: 'utf8' }).stdout || '';
  if (/Type 3/.test(pdff)) faults.push('slide PDF: a Type 3 font');
  facts.slide_pdf = { file, bytes: fs.statSync(dest).size, verapdf_ua1: vp.ok ? 'compliant' : vp.failed, tags: ur.report };
  // PR-3 (chat 15c): the data slide's notes carry the chart's table, so the entry says a table only where the deck holds a
  // data slide; a deck that draws no picture with a name (a lone content slide: its lockmark is decoration) says so
  // ("figures": 0), and check-dimensions.py then asks for no Figure
  const has_data = r.decks.some((d) => /^data/.test(d.key));
  const named_pics = r.decks.reduce((n, d) => n + d.shapes.filter((x) => x.kind === 'chart' || (x.kind === 'mark' && !x.decorative)).length, 0);
  if (o.export) manifest.files.push({ file, spec: spec.id, platform: null, format: 'pdf', tagged: true, ...(has_data ? { table: true } : {}), ...(named_pics ? {} : { figures: 0 }), title, pages: npages, expect: { width: W, height: H }, note: 'each slide, then its notes page; tagged, aiming at PDF/UA-1 (AL15a-10)' });
  console.log(`  ${spec.id} slide PDF: ${file}, ${facts.slide_pdf.bytes.toLocaleString('en-US')} bytes, ${npages} pages; veraPDF PDF/UA-1 ${vp.ok ? 'compliant' : 'fails ' + vp.failed.length + ' rule(s)'}`);
  // PR-9 (chat 15b): the plate's views drop the checks' measuring attributes, after every check above has read them
  facts.measures_dropped_bytes = drop_measures(out);
  if (facts.measures_dropped_bytes) console.log(`  ${spec.id}: ${facts.measures_dropped_bytes.toLocaleString('en-US')} bytes of measuring attributes left out of the plate`);
  return { ...out, faults };
}
