// Social renderer (chat 13b, Engineer S, contract ES-C1 and ES-C2): chapter 23's X, Threads and Instagram, from the design
// director's DD-2 (work/handoffs/phase-4/20261125_Chapter-22-23-Specs.md, sections 8 to 14) and the data lead's rulings
// DL13b-5 to DL13b-11, which govern where the two differ (the main session's call, 22:10 UTC):
//   A30  X: the header, 1,500 by 500 px, and the profile as a reader meets it at 1440 and 390 px (10.1, 10.2)
//   A31  Threads: the profile, no banner, with one post (11)
//   A32  Instagram: the profile and its grid (12.1; DL13b-5: S95 once, as the portrait)
//   A33  the one-figure card, A01's layout through social-post.mjs unchanged, on X (S17) and Threads (S84) (13; DL13b-6)
//   A34  S95's card as the chart kit draws it, its PNGs copied byte for byte (12.2; DL13b-5)
//   A35  S62's record as six slides and X's four squares, chapter 11's tracker drawn by chapter 11's code (12.3; DL13b-7)
//   A36  the Instagram story, two figures and no chart (12.4; DL13b-8)
//   A37  the website's share image as X's and Threads' link cards (10.3, 11; DL13b-9 holds S24's words back)
// Every platform part is a plain box with a hairline edge and its name in words; no platform mark is drawn (D4-21).
// Words: phase4_ch23_build.py --page-words all (contract ES-C3). Where a ruling bars a draft word the generator still
// prints, the ruling's form prints as a stand-in until the editor's turn changes the word (ruled(), listed in "Composed").
import fs from 'fs';
import path from 'path';
import { spawnSync } from 'child_process';
import { ROOT, esc, mark, pair_r, pair_unwrap, platform, safe_boxes, type_css } from '../lib.mjs';   // B26 (Apply 3b; Spec 17b, R15): pair_r() sets the r alone in each title, section and figure line this renderer draws
import { FIG_MAX, FIG_MIN, WM, WORDMARK, render as post_render, wordmark } from './social-post.mjs';
import { render as share_render } from './share-image.mjs';
import { keyline } from './hinge-keyline.mjs';
import { GEN23, KF_CSS, OV, ROW_MIN, TG, VA, build_views, chart_card, chart_still, chip, composed, est_tag, page_words, part_box, pick } from './kit-frame.mjs';
import { VIDEO_CSS } from './video-frame.mjs';

export const type = 'social';
const GEN20 = 'work/build/scripts/phase-4/phase4_ch20_build.py';
const AMP = 'work/build/assets/identity/ampersand/20261229_Amp-B-Display-Master.svg';
const AMP_NAME = '20261229_Amp-B-Display-Master';   // the master's name as lib.mark() writes it on a drawing
// Apply 3b (C1, DR-492): the 96 px sign-off draws the lockmark's smooth display master, with no crisp edges
const LOCKD = 'work/build/assets/identity/lockmark/20261229_Lockmark-Smooth-Display-Master.svg';
const r2 = (x) => +(+x).toFixed(2);
const M = 64, SIGN = 96, FLOOR = 36;

// A ruling's form where the generator still prints the draft the ruling bars; the generator's word once the editor changes it
function ruled(where, gen, draft, form) { if (gen === draft) { composed(where, form); return form; } return gen; }

// ------------------------------------------------------------------------------------------------------------- parts
// chat 14 (Engineer V): the sign-off, the hinge headline's B and the kicker are exported for A43's pages (document.mjs)
export function sign_off(x, y, ground = 'charcoal') {
  return mark(LOCKD, { cls: `so-sign${ground === 'newsprint' ? ' so-sign--np' : ''}`, width: SIGN, height: SIGN, red: 'signature', attrs: `data-oa-sign-off="lockmark-smooth-display-at-96" style="position:absolute;left:${x}px;top:${y}px"` });
}
// a hinge headline's B in the view's one working red with DR-330's keyline (the card is Newsprint). Apply 3b (C6, DR-497):
// every caller's headline is .so-hl, the title style, which the floor keeps red
export function hinge_b(size, id) {
  const cap = 0.7275 * size, bw = r2(93.29 * cap / 100), bh = r2(102.69 * cap / 100);
  return keyline(mark(AMP, { cls: 'so-b', width: bw, height: bh, label: 'and', red: 'working', attrs: `data-red-job="the one point the headline names" style="vertical-align:${r2(-1.08 * size / 110)}px"` }), id, { style: 'title', size })
    .replace(' data-oa-master=', ' data-oa-master-keyline=');
}
// CE1 (chat 14b): a headline's lines as the editor writes them, B only where a line holds {B} (A35's slide 1 and A36's
// story are plain today)
const hinge = (lines, size, id) => `<p class="so-hl" style="font-size:${size}px">${pair_r(lines.map((l) => `<span class="ln">${/\{B\}/.test(l) ? esc(l).replace(/ /g, '&nbsp;').replace('{B}', hinge_b(size, id)) : esc(l)}</span>`).join(''), 'title')}</p>`;
const said_hl = (lines) => lines.join(' ').replace(/\{B\}/g, 'and').replace(/\s+/g, ' ').trim();
// BB13b-2, CD-M5 and CR-4 (the design director's R-2, chat 14b): a law's number kept on one line ("Public Law 119-12"), its
// hyphen ASCII (D2-975), so slide 5 and square 4 break before "Public Law"
const law_whole = (t) => esc(t).replace(/Public Law \d+-\d+/g, (m) => `<span style="white-space:nowrap">${m}</span>`);
export const kicker = (k) => `<p class="so-k">${esc(k[0])}<span class="s">${esc(k[1])}</span></p>`;
// chat 14b (the editor's ED14b-1, BB14-1): a view's words for the alt the kit builds, block by block, each block ending
// with a stop where its words lack one ("2025. 1 of 6."), and a hinge headline's B read as its own label, "and" (AL-69)
// blocks(h): the drawn blocks' words in order; with { chart: false } a chart drawing (svg.oac-svg) stands as null in the list
// B26 (Apply 3b; R15, item 2): the words are read with B26's spans taken out, since each tag reads as a space here and a
// span stands inside its word; an alt, a label and a manifest line then read as they did before the spans
export function blocks(h, { chart = true } = {}) {
  let t = pair_unwrap(h).replace(/<svg\b(?=[^>]*\bclass="so-b")(?=[^>]*\baria-label="([^"]*)")[^>]*>[\s\S]*?<\/svg>/g, (m, l) => ` ${l} `);
  if (!chart) t = t.replace(/<svg\b(?=[^>]*\bclass="oac-svg")[^>]*>[\s\S]*?<\/svg>/g, '\u0001\u0002\u0001');
  return t.replace(/<title>[\s\S]*?<\/title>|<desc>[\s\S]*?<\/desc>/g, '')
    .replace(/<\/(?:p|h1|h2|h3|table)>|<\/svg>(?=\s*<\/div>)/g, (m) => m + '\u0001')
    .split('\u0001').map((b) => (b === '\u0002' ? null : b.replace(/<[^>]+>/g, ' ').replace(/&nbsp;/g, ' ').replace(/&amp;/g, '&').replace(/\s+/g, ' ').trim()))
    .filter((b) => b !== '');
}
export const block_words = (h) => blocks(h).map((b) => (/[.?!]$/.test(b) ? b : b + '.')).join(' ');
// AL13b-8 (the editor, chat 14b): an alt the kit builds ends with the sign-off in words unless it already names Oath & Action
const signed = (t) => (/Oath & Action/.test(t) ? t : `${t} Signed at the lower right with the Oath & Action mark.`);
// the avatar: B on the Charcoal tile, cut to a circle, at px (DD-1 section 0; DD-2 section 9). Apply 3 (FE2-10, B30; Rule
// 04.7's row "B's position"): B stands 2 percent of the tile's side higher, unrounded, as substack.mjs's tile() draws the file
function avatar(px) {
  const bh = r2(0.58 * px), bw = r2(93.29 * bh / 102.69);
  return `<span class="so-av" style="width:${px}px;height:${px}px">${mark(AMP, { cls: 'so-av-b', width: bw, height: bh, red: 'signature', style: `transform:translateY(-${px / 50}px)` })}</span>`;
}
const illus = (F) => `<span class="so-illus">${esc(F.illustrative)}</span>`;
// Apply 2 (B05, DR-466; the design director's Spec 3.1): our wordmark at 456 px, on Charcoal (a band) or on Newsprint (a
// story, a photo), exported for A43's pages
export const name_mark = (x, y, ground = 'charcoal') => wordmark(`so-wm${ground === 'newsprint' ? ' so-wm--np' : ''}`, `position:absolute;left:${x}px;top:${y}px`);
// Spec 3.3: a series' band grows by the wordmark and its clear space; the wordmark stands 64 px under the band's top at the
// margin, and the place words stand on its row, right-aligned to the lockmark's right edge, their baseline the wordmark's
// (the 47 px line box starts 76 px under the band's top). lower: what stands at the band's lower left
export const SERIES_BAND = 224 + WM.add;
const CAROUSEL_BAND = 64 + WM.add + 3 * 47 + 64;
export function series_band(top, h, place, lower = '') {
  return `<div class="so-band" style="top:${top}px;height:${h}px">${name_mark(M, M)}`
    + `<p class="so-t" style="position:absolute;right:${M}px;top:76px;white-space:nowrap">${esc(place)}</p>${lower}</div>`;
}
// FE9-14 (Spec 3.10): a caret under the disc of the step a slide tells, a pointer that claims no status: a solid triangle
// in the text's ink, 24 px wide and 14 px tall, its point up, centered on the disc's middle, from 93 px under the row's top
// (10 px under the disc's foot). n: the step's number on the six-step row
const caret = (n) => `<svg class="so-caret" aria-hidden="true" focusable="false" width="24" height="14" viewBox="0 0 24 14" style="position:absolute;left:${r2(ROW_K * (12 + 63 * (n - 1)) - 12)}px;top:93px"><path d="M12 0L24 14H0Z"/></svg>`;

// chapter 11's tracker row, drawn by chapter 11's own code (tools/ch11_marks.py runs apply_systems_ch11.py, read-only)
let MARKS = null;
function tracker_row(states, W) {
  const key = `${states.join(',')}|${W}`;
  MARKS = MARKS || {};
  if (!MARKS[key]) {
    const f = path.join(process.env.TMPDIR || '/tmp', `oa-ch11-so-${process.pid}.json`);
    fs.writeFileSync(f, JSON.stringify([{ kind: 'row', states, W, d: 24 }]));
    const r = spawnSync('python3', ['-I', path.join(ROOT, 'work/build/app-kit/tools/ch11_marks.py'), f], { encoding: 'utf8' });
    fs.unlinkSync(f);
    if (r.status !== 0) throw new Error('chapter 11 marks: ' + (r.stderr || r.stdout).trim().slice(0, 400));
    fs.readFileSync(path.join(ROOT, 'work/build/scripts/phase-2/apply_systems_ch11.py'));   // an input of the plate (C4)
    MARKS[key] = JSON.parse(r.stdout);
  }
  return MARKS[key];
}
// S62's record as it ends (DL13b-7): Filed, done; Hearing and Committee vote, never happened; the three later steps done
const END_STATES = ['done', 'skipped', 'skipped', 'done', 'done', 'done'];
const STEP_N = { 'Filed': 1, 'Hearing': 2, 'Committee vote': 3, 'First chamber': 4, 'Second chamber': 5, 'President': 6 };
const ROW_W = 343, ROW_K = (1080 - 2 * M) / ROW_W;   // a 343 px row drawn 2.776 times: its 13 px numbers land at 36.1 px
const SQ_HEAD = 72, SQ_HEAD_MIN = 48;

// ------------------------------------------------------------------------------------------------------------- style
const MARK_VARS = '--ink:var(--oa-color-graphic-essential-on-newsprint);--sub:var(--oa-color-graphic-subtle-on-newsprint);--bg:var(--oa-color-surface-newsprint);'
  + '--txt:var(--oa-color-text-primary-on-newsprint);--txt2:var(--oa-color-text-secondary-on-newsprint);--red:var(--oa-color-palette-pillar-red);--key:var(--oa-component-button-ask-keyline-on-newsprint)';
function css() {
  const mk = tracker_row(END_STATES, ROW_W).css.replace(/\.mk\b/g, '.so .mk');
  return KF_CSS + mk + `
.so{position:relative;box-sizing:border-box;overflow:hidden;background:var(--oa-color-surface-newsprint);color:var(--oa-color-text-primary-on-newsprint);font-kerning:normal;font-variant-ligatures:common-ligatures}
.so p{margin:0}
.so--white{background:var(--oa-color-surface-white);color:var(--oa-color-text-primary-on-white)}
.so-trk{${MARK_VARS};transform-origin:0 0}
.so-k{font-family:var(--oa-type-h3-font-family);font-weight:800;font-size:${FLOOR}px;line-height:1.08;letter-spacing:-0.01em;color:var(--oa-color-text-primary-on-newsprint)}
.so-k .s{color:var(--oa-color-text-secondary-on-newsprint)}
.so-hl{${type_css('title', { size: '110px' })};color:var(--oa-color-text-primary-on-newsprint)}
.so-hl .ln{display:block;white-space:nowrap}
.so-b{display:inline-block;color:var(--oa-color-palette-pillar-red)}
.so-h3{font-family:var(--oa-type-h3-font-family);font-weight:800;line-height:1.08;letter-spacing:-0.01em;color:var(--oa-color-text-primary-on-newsprint)}
.so-fig{${type_css('figure', { size: '104px' })};color:var(--oa-color-text-primary-on-newsprint)}
.so-t{font-family:var(--oa-type-body-font-family);font-size:${FLOOR}px;line-height:47px;color:var(--oa-color-text-primary-on-newsprint)}
.so-t.b{font-weight:700}.so-t.sb{font-weight:600}
.so-band{position:absolute;left:0;right:0;box-sizing:border-box;background:var(--oa-color-surface-charcoal);color-scheme:dark}
.so-band .so-t{color:var(--oa-color-text-secondary-on-charcoal)}
.so-wm{color:var(--oa-color-text-primary-on-charcoal);--amp:var(--oa-color-identity-signature-on-charcoal)}
.so-wm--np{color:var(--oa-color-text-primary-on-newsprint);--amp:var(--oa-color-identity-signature-on-newsprint)}
.so-caret{fill:var(--oa-color-text-primary-on-newsprint)}
.so-hinge{display:flex;align-items:center;gap:24px;color:var(--oa-color-text-primary-on-newsprint)}
.so-hinge::before,.so-hinge::after{content:"";flex:1;height:2px;background:currentColor}
.so-hinge svg{display:block;flex:none}
.so-do{${type_css('label')};font-size:${FLOOR}px;line-height:1.4;color:var(--oa-color-text-primary-on-newsprint)}
.so-step{${type_css('section', { size: '56px', lh: '1.1' })};color:var(--oa-color-text-primary-on-newsprint);text-wrap:balance}
.so-sign{color:var(--oa-color-text-primary-on-charcoal);--link:var(--oa-color-text-primary-on-charcoal);--lever:var(--oa-color-identity-signature-on-charcoal)}
.so-sign--np{color:var(--oa-color-text-primary-on-newsprint);--link:var(--oa-color-text-primary-on-newsprint);--lever:var(--oa-color-identity-signature-on-newsprint)}
.so-av{display:inline-flex;align-items:center;justify-content:center;flex:none;border-radius:50%;overflow:hidden;background:var(--oa-component-app-icon-tile)}
.so-av-b{display:block;color:var(--oa-component-app-icon-accent)}
.so-illus{${type_css('label')};font-size:13px;padding:1px 6px;border:1px solid var(--oa-color-border-strong-on-newsprint);color:var(--oa-color-text-secondary-on-newsprint);white-space:nowrap;vertical-align:1px}
.so--white .so-illus{border-color:var(--oa-color-border-strong-on-white);color:var(--oa-color-text-secondary-on-white)}
.so-ui{font-family:var(--oa-font-family-reading);color:var(--oa-color-text-primary-on-white)}
.so-ui .nm{font-weight:700}.so-ui .hd{color:var(--oa-color-text-secondary-on-white)}
.so-pic{position:relative;overflow:hidden;flex:none}
.so-pic>div{position:absolute;left:0;top:0;transform-origin:0 0}
.so-pic .oac-svg{display:block}
.so-cell{position:relative;overflow:hidden;flex:none;background:var(--oa-color-surface-newsprint)}
.so-cell>div{position:absolute;transform-origin:0 0}
.so-cell .oac-svg{display:block}
.so-a33 .sp-what,.so-a33 .sp-ctx{text-wrap:balance}
.so-row{display:flex;align-items:center;gap:12px}
.so-col{display:grid;gap:4px}
.so-av--sq{border-radius:0}
.so-logo{display:block;line-height:0;padding:4px;background:var(--oa-color-surface-white);box-shadow:0 1px 3px rgb(0 0 0 / 0.25)}
.so-lab{${type_css('label')};color:var(--oa-color-text-primary-on-newsprint)}
.so-phc{display:flex;flex-direction:column;justify-content:center;align-items:center;gap:2px;box-sizing:border-box;padding:16px;border:1px solid var(--oa-color-border-strong-on-white);border-radius:50%;background:var(--oa-color-surface-white);font-family:var(--oa-type-body-font-family);font-size:13px;line-height:1.3;text-align:center;color:var(--oa-color-text-primary-on-white)}
.so-phc .b{font-weight:700}
` + VIDEO_CSS;
}

// ------------------------------------------------------------------------------------------------------------- the cards
// A33: A01's layout, drawn by social-post.mjs's render() unchanged, with chapter 23's words and the data lead's ruled forms
function figure_card(which) {
  const W = page_words(GEN23).A33[which];
  const D = {
    x: { context: ['The fewest of the ten Congresses charted, from 2005.', 'The fewest of the ten Congresses from 2005 to 2024.'],
      source: [W.source, 'Library of Congress, Congress.gov, laws by Congress, 109th to 118th Congress (2005 to 2024). A count of laws, short or long.'] },
    threads: { source: [W.source, 'U.S. Department of Labor, state minimum wages, January 1, 2010 and 2024. Some state rates cover only larger employers.'] },
  }[which];
  // the drafts the data lead's DL13b-6 bars, as the generator printed them on November 25 (the S17 context and both long source lines)
  const DRAFT_SRC = { x: 'Source: Library of Congress, Congress.gov, Congress.gov API, law endpoint, count of measures that became public law and private law, by Congress, 109th to 118th Congress (2005 to 2024). A count of laws, short or long.',
    threads: 'Source: U.S. Department of Labor, Wage and Hour Division, Changes in Basic Minimum Wages in Non-Farm Employment Under State Law: Selected Years 1968 to 2024, columns 2010 to 2024, each state classed against the federal $7.25, January 1 rates, 2010 and 2024. Some rates apply only to larger employers.' }[which];
  const context = D.context ? ruled(`A33 ${which} context (DL13b-6)`, W.context, D.context[0], D.context[1]) : W.context;
  const source = ruled(`A33 ${which} source line (DL13b-6)`, W.source, DRAFT_SRC, D.source[1]);
  const head = W.headline;
  const k = [W.kicker[0], W.kicker[1]];
  const alt = W.alt || composed(`A33 ${which} full alt`, signed(`A Newsprint card headed ${k[0]} ${String(k[1]).trim()}. Headline: ${said_hl(head)} The figure ${W.figure}: ${W.counts}. ${context} A dark band at the foot gives the source, “${source}”.`));
  // Apply 2 (B05, B23): the wordmark in the foot band and the figure as the card's largest type
  const r = post_render({ id: `a33-${which}`, platform: 'instagram.portrait', kicker: k, headline: head, b_where: 'braces', hinge_job: 'the one point the headline names',
    figure: W.figure, counts: W.counts, context, source, alt, alt_short: W.alt_short, export_name: '', name: 'band', figure_fit: true });
  // SO-3: the counts and context lines set balanced, by a class on a wrapper the card's own markup never carries, so
  // social-post.mjs and A01 stay byte for byte
  const html = `<div class="so-a33">${r.html.replace(/sp-b-keyline/g, `a33-${which}-b`).replace(` data-oa-master="${AMP_NAME}"`, ` data-oa-master-keyline="${AMP_NAME}"`)}</div>`;
  return { W, r, html, alt, post: W.post, context, source };
}
// a card in a phone's feed at 390 px: the platform's own parts as labeled boxes, the post's words, the card at the column
function feed(F, P, plat, card_html, cw, ch, words, av) {
  const col = 358, k = col / cw;
  return `<div class="so so--white" style="width:390px;height:HEIGHTpx"><div data-measure="block" style="position:absolute;left:16px;top:16px;width:${col}px;display:grid;gap:12px">`
    + `<div class="so-row">${avatar(av)}<div class="so-col so-ui" style="font-size:15px;line-height:20px"><span class="nm">${esc(P.name)}</span><span class="hd">${esc(P.handle)} ${illus(F)}</span></div></div>`
    + est_tag(F[`${plat}_name`], { ground: 'white' })
    + (words ? `<p class="so-ui" style="font-size:15px;line-height:22px">${esc(words)}</p>` : '')
    + `<div class="so-pic" style="width:${col}px;height:${r2(ch * k)}px;outline:1px solid var(--oa-color-border-hairline-on-white)"><div style="width:${cw}px;height:${ch}px;transform:scale(${r2(k * 100000) / 100000})">${card_html}</div></div>`
    + part_box(F[`${plat}_buttons`], { ground: 'white', style: `width:${col}px;height:40px` })
    + `</div></div>`;
}

function app_a33() {
  const g = page_words(GEN23).A30, F = g.frame, P = g.profile;
  const views = [];
  for (const [which, file, also] of [['x', 'X-Post-Laws-By-Congress-1080x1350', null], ['threads', 'Threads-Post-Minimum-Wage-1080x1350', 'threads.image']]) {
    const c = figure_card(which);
    const { ls, sw } = chip(1080);
    const live = c.r.live;
    views.push({ key: which, w: 1080, h: 1350, theme: 'light', html: c.html, alt: c.alt, alt_words: true, floor_px: FLOOR, live, sign_off: c.r.sign_off, judge: true,
      layers: c.r.layers.map((L) => ({ ...L, sw, ls })),
      export: which === 'x' ? { name: file, platform: 'x.post_portrait', alt_short: c.W.alt_short } : { name: file, platform: also, alt_short: c.W.alt_short } });
    views.push({ key: `${which}-feed`, w: 390, h: 0, measure: true, pad_bottom: 16, theme: 'light', judge: false,
      html: feed(F, P, which, c.html.replace(new RegExp(`a33-${which}-b`, 'g'), `a33-${which}-feed-b`), 1080, 1350, c.post, which === 'x' ? 40 : 36),
      alt: pick(VA(page_words(GEN23).A33, `${which}-feed`), `A33 ${which}-feed alt`, `${c.alt} Shown in ${which === 'x' ? 'X’s' : 'Threads’'} feed at a 390 px phone width, under the post’s words, with the platform’s own parts as labeled boxes.`) });
  }
  // chat 14 (DD-4d, DL14-7): S76's card on LinkedIn, and the card in LinkedIn's feed at 552 and 390 px
  const li = a33_linkedin();
  views.push(...li.views);
  return { views, faults: li.faults, words_records: [{ generator: GEN23, id: 'A33' }, { generator: GEN23, id: 'A30:frame' }, { generator: GEN23, id: 'A30:profile' }] };
}

// A34: S95's card, the kit's drawing placed (frames) and its PNGs copied byte for byte (exports)
async function app_a34() {
  const W = page_words(GEN23).A34, g = page_words(GEN23).A30, F = g.frame, P = g.profile;
  const card = await chart_card('s95');
  const dir = process.env.OA_S95_CARDS || path.join(process.env.TMPDIR || '/tmp', 'oa-chart-s95', 's95');
  const png = (crop) => { const f = fs.existsSync(dir) ? fs.readdirSync(dir).filter((x) => x.endsWith(`_S95-Social-Data-Card-${crop}-Newsprint.png`)).sort().pop() : null; return f ? path.join(dir, f) : null; };
  const faults = card.faults.map((x) => `S95: ${x}`);
  const P1350 = png('1080x1350'), P1080 = png('1080x1080');
  // Apply 2 (B23 with DR-481, the data lead's contract C2): the PNGs are the chart kit's own drawing of the card as placed
  if (!P1350 || !P1080) faults.push(`S95's card PNGs are not in ${dir}: run python3 -I work/build/scripts/apply/apply2_dv_s95_placed.py work/build/chart-kit/specs/s95.json ${path.dirname(dir)}-placed/s95.json, then node work/build/chart-kit/oa-chart.mjs build ${path.dirname(dir)}-placed/s95.json --grounds newsprint --no-sweep --out ${path.dirname(dir)} first (the run order, DL13b-5 and the README)`);
  const { ls, sw } = chip(1080);
  // DQ-3 and DQ-4 (chat 14): each crop is the chart kit's own card, read as its file (image), and the chapter places the two
  // in one row, so a frame draws 122 px wide at a 360 px window (min_draw)
  const pv = { key: 'portrait', w: 1080, h: 1350, theme: 'light', html: `<div class="so" style="width:1080px;height:1350px">${card.crops['1080x1350']}</div>`, alt: W.alt, judge: false, image: true, min_draw: 122,
    layers: [{ kind: 'shade', x: 34, y: 0, w: 1012, h: 1350, sw, ls, label: pick(OV(g, 'A34', 'grid'), 'A34 overlay', 'Profile grid crop, 3:4, centered'), lx: 48, ly: 1350 - 60 }],
    export: { name: 'Instagram-Post-Imprisonment-Rates-S95-1080x1350', platform: 'instagram.portrait', copy_from: P1350, alt_short: W.alt_short, note: 'the chart kit’s own PNG, copied byte for byte (DL13b-5)' } };
  const sv = { key: 'square', w: 1080, h: 1080, theme: 'light', html: `<div class="so" style="width:1080px;height:1080px">${card.crops['1080x1080']}</div>`, alt: W.alt, judge: false, image: true, min_draw: 122,
    layers: [{ kind: 'shade', x: 135, y: 0, w: 810, h: 1080, sw, ls, label: pick(OV(g, 'A34', 'cell'), 'A34 overlay', 'A 3:4 grid cell would keep this much'), lx: 149, ly: 1080 - 60 }],
    export: { name: 'Instagram-Post-Imprisonment-Rates-S95-Square-1080x1080', platform: 'instagram.square', copy_from: P1080, alt_short: W.alt_short, note: 'the chart kit’s own PNG, copied byte for byte; the approved second crop, which Instagram does not post (DL13b-5)' } };
  const fv = { key: 'feed', w: 390, h: 0, measure: true, pad_bottom: 16, theme: 'light', judge: false,
    html: feed(F, P, 'instagram', `<div class="so" style="width:1080px;height:1350px">${card.crops['1080x1350']}</div>`, 1080, 1350, W.post, 32),
    alt: pick(VA(W, 'feed'), 'A34 feed alt', `${W.alt} The card in Instagram’s feed at a 390 px phone width, with the post’s words and Instagram’s own parts as labeled boxes.`) };
  return { views: [pv, sv, fv], faults, kit_css: card.css, words_records: [{ generator: GEN23, id: 'A34' }, { generator: GEN23, id: 'A30:frame' }, { generator: GEN23, id: 'A30:profile' }] };
}

// A35: the slides and the squares
function steps_words() {
  const W = page_words(GEN23).A35;
  const headline = ruled('A35 headline (DL13b-7: no "vote")', JSON.stringify(W.headline), JSON.stringify(['A Senate vote', 'four months.']), JSON.stringify(['Filed in January', 'law by May.']));
  // Apply 2 (FE9-12): the carousel's place reads as the other series' do, "1 of 6", the generator's own word
  const place = W.place;
  const source = ruled('A35 slide 6 source line (DL13b-7)', W.source, 'Source: Library of Congress, Congress.gov, S. 146, TAKE IT DOWN Act, 119th Congress, actions (Library of Congress summary actions), January 16 to May 19, 2025.',
    'Library of Congress, Congress.gov, S. 146, actions, January 16 to May 19, 2025. The Senate passed it with no recorded vote.');
  const record = W.record || composed('A35 record line (DL13b-7)', 'Record: Congress.gov, S. 146, 2025');
  const never = W.never || composed('A35 slide 1 line (SO-5)', 'Steps 2 and 3, a hearing and a committee vote, never happened.');
  return { W, headline: JSON.parse(headline), place, source, record, never };
}
// Apply 2 (FE4-12): the line under a step slide's head, the step's number, its name and its date
const step_line = (W, st, n) => String(W.step_line || '{step} · {date}').replace('{step}', fmt(W.step_place, n, 6)).replace('{n}', n).replace('{name}', st.name).replace('{date}', st.date);
const fmt = (s, n, total) => String(s).replace('{n}', n).replace('{total}', total);
function trk() {
  const t = tracker_row(END_STATES, ROW_W);
  return `<div class="so-trk" style="width:${ROW_W}px;transform:scale(${r2(ROW_K * 10000) / 10000})">${t.svgs[0]}</div>`;
}
function slide(n, S, s62) {
  const W = S.W, H = 1350;
  const id = `a35-s${n}`;
  // Apply 2 (B05 with B08; Spec 3.3 and 3.4): every slide's band takes the wordmark with the place words on its row
  // the creative director's S1: one band height through the carousel, the last slide's (the wordmark, then its three
  // lines of source), so the wordmark's row holds still as a reader swipes
  let top = '', band_h = CAROUSEL_BAND, band = '', exhibit = '';
  const st_n = n >= 2 && n <= 5 ? STEP_N[W.slides[n - 2].name] || n : 0;
  const trow = `<div style="position:relative;height:${r2(32 * ROW_K)}px">${trk()}${st_n ? caret(st_n) : ''}</div>`;
  if (n === 1) {
    top = kicker(W.kicker) + `<div style="margin-top:40px">${hinge(S.headline, 110, `${id}-b`)}</div><div style="margin-top:80px">${trow}</div>`
      + `<p class="so-t" style="margin-top:24px">${esc(S.never)}</p>`;
  } else if (n <= 5) {
    const st = W.slides[n - 2];
    // R-8 with CD-S5 and CR-7 (the design director, chat 14b): the step's name in the title style at 110 px, 16 px, its
    // place and date, 32 px, its sentence at 48 px on 60, 952 px wide and balanced; the tracker leaves the top and stands as
    // the slide's exhibit across the width, its foot 80 px above the band (each state as signed off, DQ-6)
    // Apply 2 (FE4-12): the head says what happened, and the step's name stands in the line under it
    top = `<p class="so-hl" style="font-size:110px;text-wrap:balance">${pair_r(esc(st.head || st.name), 'title')}</p>`
      + `<p class="so-t b" style="margin-top:16px">${esc(step_line(W, st, STEP_N[st.name] || n))}</p>`
      + `<p class="so-t" style="margin-top:32px;font-size:48px;line-height:60px;width:952px;text-wrap:balance">${law_whole(st.what)}</p>`;
    exhibit = `<div style="position:absolute;left:${M}px;top:${r2(H - band_h - 80 - 32 * ROW_K)}px;width:${1080 - 2 * M}px">${trow}</div>`;
  } else {
    // Apply 2 (B08; Spec 3.4): under the finding, the hinge divider in ink, "What you can do" in the label style and the
    // series' one step in the section style
    top = `<p class="so-t"><span style="font-weight:700">${esc(s62.evidence_label)}</span> · ${esc(s62.grade_line)}</p>`
      + `<p class="so-t sb" style="margin-top:32px;font-size:48px;line-height:1.25">${esc(W.finding)}</p>`
      + (W.step ? `<div class="so-hinge" style="margin-top:56px" aria-hidden="true">${mark(AMP, { width: r2(93.29 * 56 / 102.69), height: 56 })}</div>`
        + `<p class="so-do" style="margin-top:40px">${esc(W.do_label)}</p>`
        + `<p class="so-step" style="margin-top:20px">${pair_r(law_whole(W.step), 'section')}</p>` : '');
  }
  const place = fmt(S.place, n, 6);
  // the record line alone at the band's lower left; on the last slide the short source line, 824 px wide, beside the sign-off
  band = series_band(H - band_h, band_h, place, `<div style="position:absolute;left:${M}px;bottom:${M}px;width:${1080 - 2 * M - SIGN - 32}px"><p class="so-t">${esc(n < 6 ? S.record : S.source)}</p></div>`);
  return `<div class="so" style="width:1080px;height:${H}px"><div style="position:absolute;left:${M}px;top:${M}px;width:${1080 - 2 * M}px">${top}</div>${exhibit}${band}${sign_off(920, 1190)}</div>`;
}
function square(i, S) {
  const W = S.W, st = W.slides[i - 1];
  const top = `<div style="position:relative;height:${r2(32 * ROW_K)}px">${trk()}${caret(STEP_N[st.name] || i)}</div>`
    // Apply 2 (FE4-12 on a square): the head holds one line, at one size for the four squares, the largest whole px from
    // SQ_HEAD (72) down at which the longest head fits the 952 px width (the fit pass writes it in). On two lines a head
    // and a four-line step run under the band, which starts at y 758 with the wordmark (Spec 3.3)
    + `<p class="so-h3" data-fit="sqhead" style="margin-top:32px;font-size:${SQ_HEAD}px;white-space:nowrap">${esc(st.head || st.name)}</p>`
    + `<p class="so-t b" style="margin-top:12px">${esc(step_line(W, st, STEP_N[st.name] || i))}</p>`
    // Apply 2: the step's words set on 44 px lines, the leading TikTok's place line takes (R-10), so the Senate's step,
    // five lines at 952 px, ends over the band, which starts at y 758 with the wordmark (Spec 3.3)
    + `<p class="so-t" style="margin-top:16px;line-height:44px">${law_whole(st.what)}</p>`;
  const band = series_band(1080 - SERIES_BAND, SERIES_BAND, fmt(W.square_place || W.place, i, 4), `<div style="position:absolute;left:${M}px;bottom:${M}px;width:${1080 - 2 * M - SIGN - 32}px"><p class="so-t">${esc(S.record)}</p></div>`);
  return `<div class="so" style="width:1080px;height:1080px"><div style="position:absolute;left:${M}px;top:270px;width:${1080 - 2 * M}px">${top}</div>${band}${sign_off(920, 920)}</div>`;
}
async function app_a35() {
  const S = steps_words(), W = S.W;
  const PX = (page_words(GEN23).A30 || {}).profile || {};
  const s62 = JSON.parse(fs.readFileSync(path.join(ROOT, 'work/build/chart-kit/specs/s62.json'), 'utf8'));
  const views = [];
  const { ls, sw } = chip(1080);
  const say = (x) => String(x).replace(/\{B\}/g, 'and');
  for (let n = 1; n <= 6; n++) {
    const st = W.slides[n - 2];
    const words = n === 1 ? `${W.kicker[0]}${W.kicker[1]}. ${said_hl(S.headline)} ${S.never}` : n <= 5 ? `${st.name}. ${fmt(W.step_place, STEP_N[st.name], 6)} · ${st.date}. ${st.what}` : `${s62.evidence_label} · ${s62.grade_line}. ${W.finding}`;
    const trk_words = n < 6 ? ' Under it, the bill’s path as six numbered steps: steps 1, 4, 5 and 6 done; steps 2 and 3, the hearing and the committee vote, never happened.' : '';
    const alt = pick(VA(W, `slide-${n}`), `A35 slide-${n} alt`, `${words}${trk_words} The band at the foot reads ${n < 6 ? `${S.record}, ` : `${S.source} `}${fmt(S.place, n, 6)}. Signed at the lower right with the Oath & Action mark.`);
    // DQ-4 (chat 14): the chapter places the slides two to a row, 122 px wide at a 360 px window
    views.push({ key: `slide-${n}`, w: 1080, h: 1350, theme: 'light', html: slide(n, S, s62), alt, alt_words: true, floor_px: FLOOR, judge: true, min_draw: 122,
      live: [34, 0, 1012, 1350], sign_off: { x: 920, y: 1190, size: SIGN },
      layers: [{ kind: 'shade', x: 34, y: 0, w: 1012, h: 1350, sw, ls, label: pick(OV(W, 'A35', 'grid'), 'A35 overlay', 'Profile grid crop, 3:4, centered'), lx: 48, ly: 8 }, { x: M, y: M, w: 1080 - 2 * M, h: 1350 - 2 * M, sw, ls, label: pick(OV(W, 'A35', 'margin'), 'A35 overlay', 'Margin, 64 px'), lx: M, ly: 48 }],
      export: { name: `Carousel-Take-It-Down-Act-Slide-${n}-1080x1350`, platform: 'instagram.carousel', also: ['threads.carousel'], alt_short: (W.view_alts_short || {})[`slide-${n}`] } });
  }
  for (let i = 1; i <= 4; i++) {
    const st = W.slides[i - 1];
    const alt = pick(VA(W, `x-${i}`), `A35 x-${i} alt`, `${st.name}. ${fmt(W.step_place, STEP_N[st.name], 6)} · ${st.date}. ${st.what} Above it, the bill’s path as six numbered steps: steps 1, 4, 5 and 6 done; steps 2 and 3 never happened. The band at the foot reads ${S.record}, and ${fmt(W.square_place || W.place, i, 4)}. Signed at the lower right with the Oath & Action mark.`);
    views.push({ key: `x-${i}`, w: 1080, h: 1080, theme: 'light', html: square(i, S), alt, alt_words: true, floor_px: FLOOR, judge: true, live: [M, 270, 1080 - 2 * M, 540 + 270],
      sign_off: { x: 920, y: 920, size: SIGN },
      layers: [{ kind: 'shade', x: 0, y: 270, w: 1080, h: 540, sw, ls, label: pick(OV(W, 'A35', 'band'), 'A35 overlay', 'The centered 2:1 band a grid may keep'), lx: M, ly: 278 }],
      export: { name: `X-Post-Take-It-Down-Act-${i}-Of-4-1080x1080`, platform: 'x.post_four_square', alt_short: (W.view_alts_short || {})[`x-${i}`] } });
  }
  // X's grid of four, each cell cut to 2:1 (the studio's assumption, labeled), at X's column as the studio estimates it
  const cw = 251, chh = r2(cw / 2), k = cw / 1080;
  // Apply 2: the 2:1 cut ends at y 810 of a square, over the place words on the wordmark's row (from y 834), so a cell
  // draws them hidden, as the cut leaves them; the kit then reads no word the reader cannot see
  const cells = [1, 2, 3, 4].map((i) => `<div class="so-cell" style="width:${cw}px;height:${chh}px"><div style="left:0;top:${r2(-270 * k)}px;width:1080px;height:1080px;transform:scale(${r2(k * 100000) / 100000})">${square(i, S).replace(/a35-s\d-b/g, '').replace('top:76px;white-space:nowrap">', 'top:76px;white-space:nowrap;visibility:hidden">')}</div></div>`).join('');
  const F = page_words(GEN23).A30.frame;
  views.push({ key: 'x-grid', w: 538, h: 0, measure: true, pad_bottom: 16, theme: 'light', judge: false,
    html: `<div class="so so--white" style="width:538px;height:HEIGHTpx"><div data-measure="block" style="position:absolute;left:16px;top:16px;width:506px;display:grid;gap:8px">`
      // R-5 with AL13b-2 (the design director, chat 14b): X's post as X's feed shows it, the name and the handle, then the
      // post's own words (x_post, the link on its own line), above the grid
      + (W.x_post ? `<div class="so-row">${avatar(40)}<div class="so-col so-ui" style="font-size:15px;line-height:20px"><span class="nm">${esc(PX.name)}</span><span class="hd">${esc(PX.handle)} ${illus(F)}</span></div></div>`
        + `<p class="so-ui" style="font-size:15px;line-height:22px;white-space:pre-line">${esc(W.x_post)}</p>` : '')
      + `<div style="display:grid;grid-template-columns:${cw}px ${cw}px;gap:4px">${cells}</div>`
      + est_tag(pick(TG(W, 'x-grid'), 'A35 x-grid', `Each square cut to 2:1 in X’s grid: ${F.estimate}`), { ground: 'white' }) + `</div></div>`,
    alt: pick(VA(W, 'x-grid'), 'A35 x-grid alt', 'X’s four-image post as a two-by-two grid, each square cut to its centered 2:1 band, our assumption: each cell keeps the tracker row, the step’s name, its number and date, and what happened.') });
  return { views, words_records: [{ generator: GEN23, id: 'A35' }, { generator: GEN23, id: 'A30:frame' }, { generator: GEN23, id: 'A30:profile' }] };
}

// A36: the story, two figures and no chart (DL13b-8)
async function app_a36() {
  const W = page_words(GEN23).A36;
  const s95 = JSON.parse(fs.readFileSync(path.join(ROOT, 'work/build/chart-kit/specs/s95.json'), 'utf8'));
  // S95's card source line less its credit (DL13b-8): the card's own words, read from its figure
  // DR-386: the cut runs to the credit, "Chart:", so a sentence the card's line gains after "Table 7." comes with it
  const card = await chart_card('s95');
  const card_text = card.crops['1080x1350'].replace(/<[^>]+>/g, ' ').replace(/&amp;/g, '&').replace(/\s+/g, ' ');
  const src_m = card_text.match(/Every state’s rate:.*?\.(?= Chart:)/);
  const faults = src_m ? [] : ['S95’s card prints no source line beginning “Every state’s rate:” to carry onto the story (DL13b-8)'];
  const source = src_m ? src_m[0] : '';
  // the title's order, each figure with its measure, state and date (DL13b-8), where the draft lines lack them
  const draft = JSON.stringify([['652', 'sentenced prisoners per 100,000 residents in Mississippi at the end of 2023'], ['96', 'in Massachusetts, the lowest of the 50 states']]);
  const figs = JSON.parse(ruled('A36 figure lines (DL13b-8)', JSON.stringify(W.figures), draft, JSON.stringify([
    ['96', 'sentenced prisoners per 100,000 residents in Massachusetts at the end of 2023'], ['652', 'sentenced prisoners per 100,000 residents in Mississippi at the end of 2023']])));
  // Apply 2 (B23: FE9-09; B05; Spec 3.6): one line says what both figures count, the figures stand side by side, each
  // over its place in bold; the source line takes the box's width, and the wordmark stands on the sign-off's row, on
  // Newsprint, centered on the lockmark's middle
  const html = `<div class="so" style="width:1080px;height:1920px"><div style="position:absolute;left:65px;top:269px;width:950px">`
    + kicker(W.kicker) + `<div style="margin-top:40px">${hinge(W.headline, 110, 'a36-b')}</div>`
    + (W.counts
      // the creative director's S2: the two figures taller than the headline that already prints them, one line each in
      // its column, at 155 px, which a 390 px phone draws at 56 px, a size of the type scale's phone floor (D2-254; the
      // review asked about 160 px, which sits on no size of the scale); the spaces over the line and over the source close
      // to 40 and 36 px to hold them
      ? `<p class="so-t" style="margin-top:40px">${esc(W.counts)}</p><div style="margin-top:24px;display:grid;grid-template-columns:459px 459px;column-gap:32px">`
        + figs.map(([f, w]) => `<div><p class="so-fig" style="font-size:155px;white-space:nowrap">${pair_r(esc(f), 'figure')}</p><p class="so-t b" style="margin-top:8px;font-size:56px;line-height:67px">${esc(w)}</p></div>`).join('') + `</div>`
      : figs.map(([f, w], i) => `<p class="so-fig" style="margin-top:${i ? 32 : 64}px">${pair_r(esc(f), 'figure')}</p><p class="so-t" style="margin-top:8px">${esc(w)}</p>`).join(''))
    + `</div><p class="so-t" style="position:absolute;left:65px;bottom:${1920 - 1127}px;width:950px">${esc(source)}</p>`
    + name_mark(65, 1175, 'newsprint') + sign_off(919, 1152, 'newsprint') + `<div class="so-band" style="top:1380px;height:540px"></div></div>`;
  const { ls, sw } = chip(1080);
  const alt = pick(VA(W, 'story'), 'A36 story alt', `${W.kicker[0]}${W.kicker[1]}. ${said_hl(W.headline)} ${figs.map(([f, w]) => `${f}: ${w}.`).join(' ')} ${source} Signed with the Oath & Action mark under the words, over a dark band where Instagram draws its reply bar.`);
  // FE13-17 (register row A1-EC-2): the story ends on its Charcoal band, so its guide frame names that ground for its foot
  return { views: [{ key: 'story', w: 1080, h: 1920, theme: 'light', html, alt, alt_words: true, floor_px: FLOOR, live: [65, 269, 950, 979], judge: true, foot: 'charcoal', sign_off: { x: 919, y: 1152, size: SIGN, ground: 'newsprint' },
    layers: [{ kind: 'hatch-in', x: 0, y: 0, w: 1080, h: 269, sw, ls, label: pick(OV(W, 'A36', 'top'), 'A36 overlay', 'Kept clear: top 269 px'), lx: 16, ly: 16 },
      { kind: 'hatch-in', x: 0, y: 1248, w: 1080, h: 672, sw, ls, label: pick(OV(W, 'A36', 'bottom'), 'A36 overlay', 'Kept clear: bottom 672 px'), lx: 16, ly: 1264 },
      { kind: 'hatch-in', x: 0, y: 269, w: 65, h: 979, sw, ls }, { kind: 'hatch-in', x: 1015, y: 269, w: 65, h: 979, sw, ls },
      { kind: 'label', x: 0, y: 0, w: 0, h: 0, ls, label: pick(OV(W, 'A36', 'sides'), 'A36 overlay', 'Kept clear: sides 65 px'), lx: 16, ly: 60 }],
    export: { name: 'Instagram-Story-Imprisonment-Rates-1080x1920', platform: 'instagram.story', carried_by: 'The post the story points to, with its words, its alt text and its source (AL-45a)' } }],
    kit_css: card.css, faults, words_records: [{ generator: GEN23, id: 'A36' }] };
}

// ------------------------------------------------------------------------------------------------------------- profiles
// A30: X's header and profile (every position our estimate: X refused the capture, F4)
// QC13b-5 (chat 14): a space between the tagline's two line spans, so its text reads whole wherever the page's words are
// joined (the spans are blocks, so the space draws nothing)
function x_header(W, F) {
  const t = W.tagline;
  return `<div class="so" style="width:1500px;height:500px"><p class="so-hl" style="position:absolute;right:64px;top:168px;text-align:right;${type_css('section', { size: '80px', lh: '1.03' })};color:var(--oa-color-text-primary-on-newsprint)"><span class="ln">${pair_r(esc(t[0]), 'section')}</span> <span class="ln">${pair_r(esc(t[1]), 'section')}</span></p>`
    + `<div class="so-band" style="top:440px;height:60px"></div></div>`;
}
function app_a30() {
  const W = page_words(GEN23).A30, F = W.frame, P = W.profile;
  const { ls, sw } = chip(1500);
  const hv = { key: 'header', w: 1500, h: 500, theme: 'light', html: x_header(W, F), floor_px: 50, live: [0, 60, 1500, 380], judge: true,
    alt: pick(VA(W, 'header'), 'A30 header alt', `X’s header, 1,500 by 500 px, on Newsprint: the tagline “${W.tagline.join(' ')}” at the right, over a Charcoal strip at the foot.`),
    layers: [{ kind: 'hatch-in', x: 0, y: 0, w: 1500, h: 60, sw, ls, label: pick(OV(W, 'A30', 'crop'), 'A30 overlay', 'X may crop 60 px'), lx: 16, ly: 72 },
      { kind: 'hatch-in', x: 0, y: 440, w: 1500, h: 60, sw, ls },
      { kind: 'hatch-in', x: 0, y: 300, w: 400, h: 200, sw, ls, label: pick(OV(W, 'A30', 'footprint'), 'A30 overlay', `The avatar’s footprint, ${F.estimate}`), lx: 16, ly: 252 }],
    export: { name: 'X-Header-1500x500', platform: 'x.header', carried_by: 'The bio, which repeats the tagline word for word (AL-49)' } };
  const prof = (w) => {
    const narrow = w < 600, cw = narrow ? 390 : 600, hh = cw / 3, av = narrow ? 80 : 134, k = cw / 1500;
    const html = `<div class="so so--white" style="width:${cw}px;height:HEIGHTpx"><div data-measure="block">`
      + `<div class="so-pic" style="width:${cw}px;height:${hh}px"><div style="width:1500px;height:500px;transform:scale(${r2(k * 100000) / 100000})">${x_header(W, F)}</div></div>`
      + `<div style="position:relative;height:${av / 2 + 12}px"><span style="position:absolute;left:16px;top:${-av / 2 - 4}px;border:4px solid var(--oa-color-surface-white);border-radius:50%;display:block;line-height:0">${avatar(av)}</span>`
      + part_box(F.x_buttons, { ground: 'white', style: `position:absolute;right:16px;top:12px;width:${narrow ? 150 : 220}px;height:36px` }) + `</div>`
      + `<div class="so-ui" style="padding:0 16px 16px;display:grid;gap:8px">`
      + `<p class="nm" style="font-size:20px;line-height:24px">${esc(P.name)} </p>` + est_tag(F.x_name, { ground: 'white' })
      + `<p class="hd" style="font-size:15px;line-height:20px">${esc(P.handle)} ${illus(F)}</p>`
      + `<p style="font-size:15px;line-height:20px">${esc(P.bio.x)}</p>`
      + `<p class="hd" style="font-size:15px;line-height:20px">${esc(P.address)} ${illus(F)}</p>`
      + part_box(F.x_buttons, { ground: 'white', style: `width:${cw - 32}px;height:36px` })
      + est_tag(pick(TG(W, 'profile'), 'A30 profile', `Every place and size here: ${F.estimate}`), { ground: 'white' }) + `</div></div></div>`;
    const { ls: l2, sw: s2 } = chip(cw);
    return { key: `profile-${w}`, w: cw, h: 0, measure: true, pad_bottom: 0, theme: 'light', html, judge: false,
      alt: pick(VA(W, `profile-${w}`), `A30 profile-${w} alt`, `Oath & Action’s profile on X at a ${w} px window, as we drew it: the header across X’s column, the avatar, ampersand B on the Charcoal tile, in a ${av} px circle over its lower left, the name typed by X, the handle and the address labeled Illustrative, the bio, which repeats the tagline, and X’s buttons as labeled boxes.`),
      layers_fn: () => [{ kind: 'hatch-in', x: 0, y: 0, w: cw, h: r2(60 * k), sw: s2, ls: l2 }, { kind: 'hatch-in', x: 0, y: r2(hh - 60 * k), w: cw, h: r2(60 * k), sw: s2, ls: l2 },
        { x: 0, y: r2(300 * k), w: r2(400 * k), h: r2(200 * k), sw: s2, ls: l2, label: pick(OV(W, 'A30', 'box'), 'A30 overlay', 'The footprint box'), lx: r2(400 * k) + 8, ly: r2(300 * k) }] };
  };
  return { views: [hv, prof(1440), prof(390)], words_records: [{ generator: GEN23, id: 'A30' }] };
}
// A31: Threads' profile (measured, F5), with one post carrying the S84 card at the size the studio estimates
function app_a31() {
  const g = page_words(GEN23).A30, F = g.frame, P = g.profile, W31 = page_words(GEN23).A31;
  const c = figure_card('threads');
  const prof = (w) => {
    const narrow = w < 600, cw = narrow ? 358 : 638, av = narrow ? 64 : 84, ch = narrow ? 254.4 : 430, cwid = r2(ch * 1080 / 1350);
    const html = `<div class="so so--white" style="width:${narrow ? 390 : 670}px;height:HEIGHTpx"><div data-measure="block" style="position:absolute;left:16px;top:24px;width:${cw}px;display:grid;gap:12px">`
      + `<div style="display:flex;justify-content:space-between;align-items:flex-start;gap:16px"><div class="so-ui" style="display:grid;gap:6px"><p class="nm" style="font-size:24px;line-height:30px">${esc(P.name)}</p>`
      + est_tag(F.threads_name, { ground: 'white' }) + `<p class="hd" style="font-size:15px;line-height:20px">${esc(P.handle)} ${illus(F)}</p></div>${avatar(av)}</div>`
      + `<p class="so-ui" style="font-size:15px;line-height:21px">${esc(P.bio.threads)}</p>`
      + `<p class="so-ui hd" style="font-size:15px;line-height:21px">${esc(P.address)} ${illus(F)}</p>`
      + part_box(F.threads_buttons, { ground: 'white', style: `width:${cw}px;height:36px` })
      + `<div style="border-top:1px solid var(--oa-color-border-hairline-on-white);padding-top:12px;display:grid;grid-template-columns:36px 1fr;gap:12px">${avatar(36)}<div style="display:grid;gap:8px">`
      + `<p class="so-ui nm" style="font-size:15px;line-height:20px">${esc(P.handle)} ${illus(F)}</p><p class="so-ui" style="font-size:15px;line-height:21px">${esc(c.post)}</p>`
      + `<div class="so-pic" style="width:${cwid}px;height:${ch}px;outline:1px solid var(--oa-color-border-hairline-on-white)"><div style="width:1080px;height:1350px;transform:scale(${r2(ch / 1350 * 100000) / 100000})">${c.html.replace(/a33-threads-b/g, `a31-${w}-b`)}</div></div>`
      + est_tag(pick(TG(W31, 'card'), 'A31 profile', `A portrait card ${ch} px tall: ${F.estimate}`, { h: ch }), { ground: 'white' }) + `</div></div>`
      + est_tag(pick(TG(W31, 'measured'), 'A31 profile', `The column, the avatar and the landscape image: ${F.measured}`), { ground: 'white' }) + `</div></div>`;
    return { key: `profile-${w}`, w: narrow ? 390 : 670, h: 0, measure: true, pad_bottom: 24, theme: 'light', html, judge: false,
      alt: pick(VA(W31, `profile-${w}`), `A31 profile-${w} alt`, `Oath & Action’s profile on Threads at a ${w} px window, with no banner: the name typed by Threads and the handle labeled Illustrative at the left, the avatar in a ${av} px circle at the right, the bio, the address labeled Illustrative, Threads’ buttons as a labeled box, then one post with the minimum wage card.`, { h: ch, w: cwid }) };
  };
  return { views: [prof(1440), prof(390)], words_records: [{ generator: GEN23, id: 'A30:frame' }, { generator: GEN23, id: 'A30:profile' }, { generator: GEN23, id: 'A33' }] };
}
// A32: Instagram's profile and grid (estimates, F6): six cells at 3:4, S95 once as the portrait (DL13b-5)
async function app_a32() {
  const g = page_words(GEN23).A30, F = g.frame, P = g.profile, W32 = page_words(GEN23).A32;
  const card = await chart_card('s95');
  const S = steps_words();
  const s62 = JSON.parse(fs.readFileSync(path.join(ROOT, 'work/build/chart-kit/specs/s62.json'), 'utf8'));
  // DD-3 12.1 (SO-4): four posts, newest first, one cell each: the carousel (its first slide), S95's portrait, the laws card,
  // the minimum wage card
  const posts = [
    { html: slide(1, S, s62), h: 1350 },
    { html: `<div class="so" style="width:1080px;height:1350px">${card.crops['1080x1350']}</div>`, h: 1350 },
    { html: figure_card('x').html, h: 1350 },
    { html: figure_card('threads').html, h: 1350 },
  ];
  const prof = (w) => {
    const narrow = w < 600, colw = narrow ? 390 : 935, cell = narrow ? 128 : 307, gap = narrow ? 2 : 4, av = narrow ? 77 : 150;
    const ch = r2(cell * 4 / 3), k = cell / 1012;
    const cells = posts.map((p, i) => `<div class="so-cell" style="width:${cell}px;height:${ch}px"><div style="left:${r2(-34 * k)}px;top:${r2(-(p.h - 1350) / 2 * k)}px;width:1080px;height:${p.h}px;transform:scale(${r2(k * 100000) / 100000})">${p.html.replace(/(a33-[a-z]+-b|a35-s\d-b)/g, `$1-g${w}-${i}`)}</div></div>`).join('');
    const head = narrow
      ? `<div style="display:grid;gap:12px;padding:16px">${avatar(av)}<div class="so-ui" style="display:grid;gap:6px"><p class="nm" style="font-size:15px;line-height:20px">${esc(P.name)}</p>${est_tag(F.instagram_name, { ground: 'white' })}<p class="hd" style="font-size:14px;line-height:19px">${esc(P.handle)} ${illus(F)}</p><p style="font-size:14px;line-height:19px">${esc(P.bio.instagram)}</p><p class="hd" style="font-size:14px;line-height:19px">${esc(P.address)} ${illus(F)}</p></div>${part_box(F.instagram_buttons, { ground: 'white', style: 'width:358px;height:36px' })}</div>`
      : `<div style="display:flex;gap:64px;align-items:center;padding:32px 64px">${avatar(av)}<div class="so-ui" style="display:grid;gap:8px"><p class="hd" style="font-size:20px;line-height:26px">${esc(P.handle)} ${illus(F)}</p>${part_box(F.instagram_buttons, { ground: 'white', style: 'width:420px;height:36px' })}<p class="nm" style="font-size:14px;line-height:19px">${esc(P.name)}</p>${est_tag(F.instagram_name, { ground: 'white' })}<p style="font-size:14px;line-height:19px">${esc(P.bio.instagram)}</p><p class="hd" style="font-size:14px;line-height:19px">${esc(P.address)} ${illus(F)}</p></div></div>`;
    const html = `<div class="so so--white" style="width:${colw}px;height:HEIGHTpx"><div data-measure="block">${head}`
      + `<div style="display:grid;grid-template-columns:repeat(3,${cell}px);gap:${gap}px;padding:0 ${narrow ? 0 : 0}px">${cells}</div>`
      + `<div style="padding:12px 16px">${est_tag(pick(TG(W32, 'profile'), 'A32 profile', `The grid’s 3:4 cut and every size here: ${F.estimate}`), { ground: 'white' })}</div></div></div>`;
    return { key: `profile-${w}`, w: colw, h: 0, measure: true, pad_bottom: 0, theme: 'light', html, judge: false, same_card: true,
      alt: pick(VA(W32, `profile-${w}`), `A32 profile-${w} alt`, `Oath & Action’s profile on Instagram at a ${w} px window, as we drew it: the avatar in a ${av} px circle, the handle and the address labeled Illustrative, the name typed by Instagram, the bio, Instagram’s buttons as a labeled box, then the grid of four posts, each cut to its centered 3:4: the carousel’s first slide, the prison rates card, the laws card and the minimum wage card.`) };
  };
  // DR-378 (chat 14d): A32's own entry (its tags, alts and legend lines) joins the words its plate is checked against
  return { views: [prof(1440), prof(390)], kit_css: card.css, words_records: [{ generator: GEN23, id: 'A32' }, { generator: GEN23, id: 'A30:frame' }, { generator: GEN23, id: 'A30:profile' }, { generator: GEN23, id: 'A33' }, { generator: GEN23, id: 'A35' }] };
}
// A37 (DD-3 10.3, 11; DL13b-9): the link card for S24's own chart page, A09's layout drawn by share-image.mjs's render()
// with S24's words (A09's own plate does not change), as X's large card and Threads' preview draw it, the post's words beside it
function app_a37() {
  const W = page_words(GEN23).A37, g = page_words(GEN23).A30, F = g.frame, P = g.profile;
  const kick = W.card_kicker || JSON.parse(composed('A37 card kicker (DD-3)', JSON.stringify(['Explainer', 'Business'])));
  const head = W.card_headline || JSON.parse(composed('A37 card headline (DD-3)', JSON.stringify(['Applications rose', 'in every state.'])));
  const card_alt = W.card_alt || composed('A37 card alt', `The share image of the chart page on business applications: ${kick.join(', ')}. ${head.join(' ')}`);
  const c = share_render({ id: 'A37', platform: 'website.share_preview', band: 200, kicker: kick, headline: head, alt: card_alt });
  const card = (cw, cut) => {
    const k = cw / 1200, h = cut ? 600 : 630;
    return `<div class="so-pic" style="width:${cw}px;height:${r2(h * k)}px;outline:1px solid var(--oa-color-border-hairline-on-white)"><div style="top:${cut ? r2(-15 * k) : 0}px;width:1200px;height:630px;transform:scale(${r2(k * 100000) / 100000})">${c.html.replace(/sh-b-keyline/g, `a37-${cut ? 'x' : 't'}-b`)}</div></div>`;
  };
  const view = (key, plat, cw, cut, av) => ({ key, w: cw + 32, h: 0, measure: true, pad_bottom: 16, theme: 'light', judge: false,
    html: `<div class="so so--white" style="width:${cw + 32}px;height:HEIGHTpx"><div data-measure="block" style="position:absolute;left:16px;top:16px;width:${cw}px;display:grid;gap:10px">`
      + `<div class="so-row">${avatar(av)}<div class="so-col so-ui" style="font-size:15px;line-height:20px"><span class="nm">${esc(P.name)}</span><span class="hd">${esc(P.handle)} ${illus(F)}</span></div></div>`
      + `<p class="so-ui" style="font-size:15px;line-height:22px">${esc(W.post)}</p>` + card(cw, cut)
      + `<p class="so-ui hd" style="font-size:13px;line-height:18px">${esc(P.address)} ${illus(F)}</p>`
      + est_tag(pick(TG(W, key), `A37 ${key}`, plat === 'x' ? `The card cut to 2:1 at X’s column, 506 px: ${F.estimate}` : `The card whole at 537.5 px, the landscape width ${F.measured}; that Threads draws a link card so: ${F.estimate}`), { ground: 'white' })
      + part_box(F[`${plat}_buttons`], { ground: 'white', style: `width:${cw}px;height:36px` }) + `</div></div>`,
    alt: pick(VA(W, key), `A37 ${key} alt`, `A post linking to the chart page on business applications, as ${plat === 'x' ? 'X’s large card draws it, cut to 2:1' : 'Threads draws its link preview, whole'}: the post’s words, then the page’s share image (“${kick.join(' · ')}”, “${head.join(' ')}”), the address labeled Illustrative and the platform’s buttons as a labeled box.`) });
  // chat 14 (DD-4d): the same card as LinkedIn draws a link preview, whole at 1.91:1
  // R-9 with AX-5 (the design director, chat 14b): the share image the link cards draw, exported whole at 1,200 by 630 px,
  // so each card's phone-width line opens it at true size
  const share = { key: 'share', w: 1200, h: 630, theme: 'light', frame: false, html: c.html, alt: card_alt,
    export: { name: 'Share-Image-Business-Applications-S24-1200x630', date: '20261202', platform: 'website.share_preview',
      alt_short: pick(W.card_alt_short, 'A37 card_alt_short', `${head.join(' ')}`), note: 'the chart page’s share image, which the link cards draw (DR-332, AX-5)' } };
  return { views: [view('x-card', 'x', 506, true, 40), view('threads-card', 'threads', 537.5, false, 36), a37_linkedin(c.html, kick, head, W), share],
    words_records: [{ generator: GEN23, id: 'A37' }, { generator: GEN23, id: 'A30:frame' }, { generator: GEN23, id: 'A30:profile' }] };
}

const APPS = { a30: app_a30, a31: app_a31, a32: app_a32, a33: app_a33, a34: app_a34, a35: app_a35, a36: app_a36, a37: app_a37, a39: app_a39, a40: app_a40, a41: app_a41 };

export async function render(spec) {
  // DR-379: a producer's carousel is drawn by its own content file, under an id of its own
  const f = spec.carousel ? app_carousel : APPS[spec.id.toLowerCase()];
  if (!f) throw new Error(`${spec.id}: no social application; for a photo carousel of your own, set "carousel": true (README.md, "A photo carousel")`);
  const out = await f(spec);
  // one style for the type, whatever application is drawn last: the one-figure card's and the share card's rules ride with all
  const post_css = post_render({ id: 'x', platform: 'instagram.portrait', kicker: ['', ''], headline: ['', ''], figure: '', counts: '', context: '', source: '', name: 'band', figure_fit: true }).css;
  const share_css = share_render({ id: 'A09', platform: 'website.share_preview', band: 200 }).css;
  return { id: spec.id, type, css: css() + post_css + share_css, kit_css: out.kit_css || '', views: out.views, faults: out.faults || [],
    words_records: out.words_records, words_from: GEN23, switch_words: spec.switch_words || 'Show the safe areas', plate: { head: spec.plate_head, line: spec.plate_line } };
}
// two runs of words whose boxes meet, which no other check reads (a part that overflows its budget onto the next)
export function word_overlaps(rec, tol = 1) {
  const ws = (rec.words || []).filter((w) => !w.label), out = [];
  for (let i = 0; i < ws.length; i++) for (let j = i + 1; j < ws.length; j++) {
    for (const a of ws[i].rects) for (const b of ws[j].rects) {
      // each box trimmed to its line's core, 18 percent off its top and foot, since a font's box runs past a tight line height
      const ta = a[3] * 0.18, tb = b[3] * 0.18;
      if (a[0] < b[0] + b[2] - tol && b[0] < a[0] + a[2] - tol && a[1] + ta < b[1] + b[3] - tb - tol && b[1] + tb < a[1] + a[3] - ta - tol) { out.push(`"${ws[i].text.slice(0, 30)}" meets "${ws[j].text.slice(0, 30)}"`); break; }
    }
  }
  return [...new Set(out)];
}
// R-8 (the design director, chat 14b): TikTok's photo 1 headline steps from 110 to 96, then 88 px, past three lines; photos
// 3 and 4 step their note to 36.56 px on 47 px, then their head to 96 px, if the record line would end past y 1,140. Each
// photo is laid out once at each step, in a page like the export's, before the views are drawn
async function fit_a40(args) {
  const { browser, fonts, tokens, dir, r } = args;
  const lay = async (v) => {
    const pf = path.join(dir, `fit-${v.key}.html`);
    fs.writeFileSync(pf, `<!doctype html><html lang="en"><head><meta charset="utf-8"><style>${fonts}</style><style>${tokens}</style><style>${r.kit_css || ''}</style><style>html,body{margin:0}${r.css}</style></head>`
      + `<body><div class="oa-app-art" style="position:relative;width:${v.w}px;height:${v.h}px;overflow:hidden">${v.html}</div></body></html>`);
    const p = await browser.newPage({ viewport: { width: v.w, height: v.h } });
    await p.goto('file://' + pf, { waitUntil: 'load' });
    await p.evaluate(() => document.fonts.ready);
    const m = await p.evaluate(() => {
      const hl = document.querySelector('[data-fit="hl"]');
      const ps = [...document.querySelectorAll('.so > div:first-child p')];
      const last = ps[ps.length - 1];
      return { lines: hl ? Math.round(hl.getBoundingClientRect().height / (parseFloat(getComputedStyle(hl).fontSize) * 0.95)) : 0, foot: last ? last.getBoundingClientRect().bottom : 0 };
    });
    await p.close();
    return m;
  };
  for (const v of r.views.filter((x) => x.key === 'photo-1' && /data-fit="hl"/.test(x.html))) {
    for (const size of [96, 88]) {
      const m = await lay(v);
      if (m.lines <= 3) break;
      v.html = v.html.replace(/(data-fit="hl" style="[^"]*font-size:)\d+px/, `$1${size}px`);
    }
    const m = await lay(v);
    if (m.lines > 3) args.r.faults = [...(args.r.faults || []), `photo-1: the headline runs ${m.lines} lines at 88 px; R-8 allows three`];
  }
  // Apply 2 (B05; Spec 3.7): the place words stand 48 px over the wordmark, from y 1,095, so a photo's own words end at
  // y 1,071 or above (1,140 before); photo 5 joins the pass, its source line the last of its words
  for (const v of r.views.filter((x) => /^photo-[345]$/.test(x.key))) {
    let m = await lay(v);
    if (m.foot > A40_FOOT) { v.html = v.html.replace(/(data-fit="note" style="font-size:)[\d.]+px;line-height:\d+px/, `$1${k40(13)}px;line-height:47px`); m = await lay(v); }
    if (m.foot > A40_FOOT && /data-fit="head"/.test(v.html)) { v.html = v.html.replace(/(data-fit="head" style="margin-top:16px;font-size:)\d+px/, '$196px'); m = await lay(v); }
    if (m.foot > A40_FOOT) args.r.faults = [...(args.r.faults || []), `${v.key}: its last line of words ends at y ${Math.round(m.foot)}, past ${A40_FOOT.toLocaleString('en-US')} (R-8, ST-7; Spec 3.7)`];
  }
}
// Apply 2 (B23, FE9-08; Spec 3.8): each fitted figure laid out once at FIG_MAX on one line, in a page like the export's,
// and its size written into every view that draws it: the largest whole px from FIG_MIN to FIG_MAX at which it holds one
// line of the card's 952 px live box. A figure that would need less than FIG_MIN stops the card
const FIT_RE = /(<p class="sp-fig sp-fig--fit" data-fit="fig" style="font-size:)(\d+)(px">)((?:[^<]|<span class="sp-fig-1">1<\/span>|<span style="letter-spacing:(?:0|-?[\d.]+em)">[^<]<\/span>)*)(<\/p>)/g;
const fig_said = (f) => f.replace(/<[^>]+>/g, '');
async function fit_figures(args) {
  const { browser, fonts, tokens, dir, r } = args;
  // each figure with its ceiling, the size its card wrote (FIG_MAX, or the content file's figure_max)
  const cap = {};
  for (const v of r.views) for (const m of v.html.matchAll(FIT_RE)) cap[m[4]] = Math.min(cap[m[4]] || FIG_MAX, +m[2]);
  const figs = Object.keys(cap);
  if (!figs.length) return;
  const pf = path.join(dir, 'fit-figures.html');
  fs.writeFileSync(pf, `<!doctype html><html lang="en"><head><meta charset="utf-8"><style>${fonts}</style><style>${tokens}</style><style>html,body{margin:0}${r.css}</style></head>`
    + `<body><div class="sp" style="width:auto;height:auto;overflow:visible">${figs.map((f) => `<p class="sp-fig sp-fig--fit" style="font-size:${FIG_MAX}px;margin:0 !important;width:max-content">${f}</p>`).join('')}</div></body></html>`);
  const p = await browser.newPage({ viewport: { width: 1080, height: 1350 } });
  await p.goto('file://' + pf, { waitUntil: 'load' });
  await p.evaluate(() => document.fonts.ready);
  const widths = await p.evaluate(() => [...document.querySelectorAll('.sp-fig')].map((e) => e.getBoundingClientRect().width));
  await p.close();
  const live = 1080 - 2 * M, size = {};
  figs.forEach((f, i) => {
    size[f] = Math.min(cap[f], Math.floor(FIG_MAX * live / widths[i]));
    if (size[f] < FIG_MIN) args.r.faults = [...(args.r.faults || []), `the figure “${fig_said(f)}” holds one line of the ${live} px live box only at ${size[f]} px, under the ${FIG_MIN} px floor (Rule 23.2's Figure row)`];
    console.log(`  ${args.spec.id} figure “${fig_said(f)}”: ${r2(widths[i])} px wide at ${FIG_MAX} px, set at ${size[f]} px${cap[f] < FIG_MAX ? ` (its card's ceiling ${cap[f]} px)` : ''}`);
  });
  for (const v of r.views) v.html = v.html.replace(FIT_RE, (m, a, n, b, f, c) => `${a}${size[f]}${b}${f}${c}`);
}
// Apply 2 (FE4-12): the four squares' heads, each laid out once on one line at SQ_HEAD, take one size: the largest whole
// px at which the longest holds the square's 952 px width; under SQ_HEAD_MIN the squares stop
const SQ_RE = /(<p class="so-h3" data-fit="sqhead" style="margin-top:32px;font-size:)\d+(px;white-space:nowrap">)([^<]*)(<\/p>)/g;
async function fit_square_heads(args) {
  const { browser, fonts, tokens, dir, r } = args;
  const heads = [...new Set(r.views.flatMap((v) => [...v.html.matchAll(SQ_RE)].map((m) => m[3])))];
  if (!heads.length) return;
  const pf = path.join(dir, 'fit-square-heads.html');
  fs.writeFileSync(pf, `<!doctype html><html lang="en"><head><meta charset="utf-8"><style>${fonts}</style><style>${tokens}</style><style>html,body{margin:0}${r.css}</style></head>`
    + `<body><div class="so">${heads.map((h) => `<p class="so-h3" style="font-size:${SQ_HEAD}px;white-space:nowrap;width:max-content">${h}</p>`).join('')}</div></body></html>`);
  const p = await browser.newPage({ viewport: { width: 1080, height: 1080 } });
  await p.goto('file://' + pf, { waitUntil: 'load' });
  await p.evaluate(() => document.fonts.ready);
  const widths = await p.evaluate(() => [...document.querySelectorAll('.so-h3')].map((e) => e.getBoundingClientRect().width));
  await p.close();
  const live = 1080 - 2 * M, size = Math.min(SQ_HEAD, Math.floor(SQ_HEAD * live / Math.max(...widths)));
  if (size < SQ_HEAD_MIN) args.r.faults = [...(args.r.faults || []), `a square's head holds one line of the ${live} px width only at ${size} px, under ${SQ_HEAD_MIN} px`];
  console.log(`  ${args.spec.id} the squares' heads: the longest ${r2(Math.max(...widths))} px wide at ${SQ_HEAD} px, each set at ${size} px`);
  for (const v of r.views) v.html = v.html.replace(SQ_RE, (m, a, b, h, c) => `${a}${size}${b}${h}${c}`);
}
export async function build(args) {
  if (args.spec.id === 'A40' || args.spec.carousel) await fit_a40(args);
  await fit_figures(args);
  await fit_square_heads(args);
  const out = await build_views(args);
  // Apply 2 (B05; the design director's F5): on a card, a slide or a square whose band holds the wordmark, every word set
  // over the band ends 24 px or more above it. The band's top is 64 px over the wordmark. No other check reads a word the band covers
  for (const rec of args.facts.views || []) {
    const wm = (rec.marks || []).find((m) => /\b(sp|so)-wm\b/.test(m.cls) && !/so-wm--np/.test(m.cls));
    if (!wm || !/^(x|threads|linkedin|slide-\d|x-\d)$/.test(rec.key)) continue;
    const top = wm.rect[1] - M;
    const under = (rec.words || []).filter((w) => !w.label && !/rgb\(18, 18, 18\)/.test(w.bg) && w.rects.some((q) => q[1] < top && q[1] + q[3] > top - 24));
    if (under.length) out.faults.push(`${rec.key}: “${under[0].text.slice(0, 40)}” ends ${Math.round(top - Math.max(...under[0].rects.map((q) => q[1] + q[3])))} px over the band's top at y ${Math.round(top)}, under 24, or runs beneath the band`);
  }
  const { r, spec, o, manifest, facts } = args;
  // chat 14: the new applications' exports and cards, whose words sit in fixed budgets
  if (['A39', 'A40', 'A41'].includes(spec.id) || spec.id === 'A33' || spec.carousel) for (const rec of facts.views || []) {
    if (!rec.png || (spec.id === 'A33' && rec.key !== 'linkedin')) continue;
    out.faults.push(...word_overlaps(rec).map((x) => `${rec.key}: ${x}`));
  }
  for (const v of r.views) {
    if (!v.export || !o.export) continue;
    const ents = manifest.files.filter((e) => e.spec === spec.id && e.view === v.key);
    for (const e of ents) if (v.export.carried_by) e.carried_by = v.export.carried_by;
    // CE2 and CD-M7 (chat 14b): each TikTok photo's words as the export draws them, block by block in order, record lines
    // included, the chart as null where it stands, for the generator's table and description to read
    if ((spec.id === 'A40' || spec.carousel) && /^photo-\d$/.test(v.key)) for (const e of ents) e.words = blocks(v.html, { chart: false });
    if (v.export.date && ents.length && !ents[0].file.startsWith(v.export.date + '_')) {
      const was = ents[0].file, now = was.replace(/^\d{8}_/, `${v.export.date}_`);
      fs.renameSync(path.join(o.exports, was), path.join(o.exports, now));
      for (const e of ents) e.file = now;
      const rec = (facts.views || []).find((x) => x.key === v.key);
      if (rec) rec.png = now;
    }
    if (v.export.webp && ents.length) {
      const png = path.join(o.exports, ents[0].file), webp = png.replace(/\.png$/, '.webp');
      const cv = spawnSync('python3', ['-I', '-c', 'import sys\nfrom PIL import Image\nImage.open(sys.argv[1]).convert("RGB").save(sys.argv[2], "WEBP", lossless=True, quality=100, method=6)', png, webp], { encoding: 'utf8' });
      if (cv.status !== 0) { out.faults.push(`${v.key}: the WebP did not write: ${(cv.stderr || '').trim().slice(0, 200)}`); continue; }
      fs.unlinkSync(png);
      for (const e of ents) { e.file = path.basename(webp); e.format = 'webp'; e.bytes = fs.statSync(webp).size; }
      const rec = (facts.views || []).find((x) => x.key === v.key);
      if (rec) rec.png = path.basename(webp);
    }
  }
  // EV14-2 (the design director's turn 2): on each TikTok photo, no word's ink within 14 px of the sign-off's box, read on the
  // export's own pixels (export_checks.py's ink_box), whatever its line box does
  if ((spec.id === 'A40' || spec.carousel) && o.export) {
    const items = (facts.views || []).filter((x) => x.png && /^photo-\d$/.test(x.key)).map((x) => ({ key: x.key, png: path.join(o.exports, x.png), sign: (r.views.find((v) => v.key === x.key) || {}).sign_off, rects: x.words.filter((w) => !w.label).flatMap((w) => w.rects.map((rr) => [w.text.slice(0, 30), rr])) }));
    const py = 'import sys, json\nsys.path.insert(0, sys.argv[1])\nimport numpy as np\nfrom PIL import Image\nfrom export_checks import ink_box\nout = []\nfor it in json.load(sys.stdin):\n  px = np.asarray(Image.open(it["png"]).convert("RGB")).astype(int)\n  s = it["sign"]; b = [s["x"], s["y"], s["size"], s["size"]]\n  near = None\n  for t, r in it["rects"]:\n    k = ink_box(px, r)\n    if not k: continue\n    dx = max(b[0] - (k[0] + k[2]), k[0] - (b[0] + b[2]), 0); dy = max(b[1] - (k[1] + k[3]), k[1] - (b[1] + b[3]), 0)\n    d = (dx * dx + dy * dy) ** 0.5\n    if near is None or d < near[0]: near = [round(float(d), 1), t]\n  out.append({"key": it["key"], "nearest": near})\nprint(json.dumps(out))\n';
    const g = spawnSync('python3', ['-I', '-c', py, path.join(ROOT, 'work/build/app-kit/tools')], { input: JSON.stringify(items), encoding: 'utf8' });
    if (g.status !== 0) out.faults.push(`the ink guard did not run: ${(g.stderr || '').trim().slice(0, 200)}`);
    else for (const x of JSON.parse(g.stdout)) {
      const rec = facts.views.find((v) => v.key === x.key); if (rec) rec.ink_to_sign_off = x.nearest;
      if (x.nearest && x.nearest[0] < 14) out.faults.push(`${x.key}: "${x.nearest[1]}" has ink ${x.nearest[0]} px from the sign-off's box, under 14 (EV14-2)`);
      console.log(`  ${spec.id} ${x.key}: nearest ink to the sign-off ${x.nearest ? x.nearest[0] + ' px ("' + x.nearest[1] + '")' : '-'}`);
    }
  }
  return out;
}

// ============================================================================================================= chat 14
// DD-4b to DD-4d (the design director, chat 14, December 1, 2026; AL-54, AL-64 to AL-71; DL14-6, DL14-7, DL14-9; DQ-1 to
// DQ-4), Engineer V: YouTube (A39), TikTok (A40), LinkedIn's two pages (A41), S76's card on LinkedIn (A33 `linkedin`,
// `linkedin-feed`) and S24's link card as LinkedIn draws it (A37 `linkedin-card`). The words are phase4_ch23_build.py's
// (PAGES['A39'] and on) once the editor writes them; until then each prints a stand-in from DD-4's drafts, listed.
// Every channel header takes one form (DD-4d): the tagline alone, right-aligned in two lines broken after "answers", in the
// section style's face, over a Charcoal foot strip that carries nothing, under the platform's avatar or logo.
const PW23 = (id) => page_words(GEN23)[id] || {};
// an application's own words record once the generator prints its entry, so the editor's words stale its plate
const REC23 = (...ids) => ids.filter((id) => page_words(GEN23)[id]).map((id) => ({ generator: GEN23, id }));
// the chart kit's drawing drawn at a size on the page: its root's width and height replaced, its viewBox kept
export const sized = (svg, w, h) => svg.replace(/<svg\b[^>]*>/, (t) => t.replace(/\s(width|height)="[\d.]+"/g, '').replace('<svg', `<svg width="${w}" height="${h}"`));
const TAG2 = (g) => (Array.isArray(g.tagline) ? g.tagline : ['A country that answers', 'to its people.']);
const QUESTION = () => PW23('A38').question || composed('A39 the video’s question (A38’s key)', 'Which age groups reported voting in 2024?');
const PLAT = (F, key, fallback) => (F[key] != null ? F[key] : composed(`FRAME['${key}']`, fallback));
function channel_header(w, h, tag, size, right, strip, center = null) {
  const top = r2((center != null ? center : strip[0] / 2) - 1.03 * size);
  return `<div class="so" style="width:${w}px;height:${h}px"><p class="so-hl" style="position:absolute;right:${r2(w - right)}px;top:${top}px;text-align:right;${type_css('section', { size: `${size}px`, lh: '1.03' })};color:var(--oa-color-text-primary-on-newsprint)"><span class="ln">${pair_r(esc(tag[0]), 'section')}</span> <span class="ln">${pair_r(esc(tag[1]), 'section')}</span></p>`
    + `<div class="so-band" style="top:${strip[0]}px;height:${strip[1]}px"></div></div>`;
}
// a picture of one of our files inside a platform's page (DQ-3: kit-frame marks .so-pic data-oa-image)
const pic = (html, fw, fh, w, { top = 0, left = 0, h = null, radius = 0, outline = true } = {}) => {
  const k = w / fw, hh = h != null ? h : r2(fh * k);
  return `<div class="so-pic" style="width:${w}px;height:${hh}px${radius ? `;border-radius:${radius}px` : ''}${outline ? ';outline:1px solid var(--oa-color-border-hairline-on-white)' : ''}"><div style="left:${r2(left * k)}px;top:${r2(top * k)}px;width:${fw}px;height:${fh}px;transform:scale(${r2(k * 100000) / 100000})">${html}</div></div>`;
};
// a platform's own typed words, at sizes we estimate where none is measured (DQ-1: marked as the platform's)
const typed = (t, size, lh, { cls = '', style = '' } = {}) => `<p class="so-ui${cls ? ' ' + cls : ''}" data-oa-type="platform" style="font-size:${size}px;line-height:${lh}px${style ? ';' + style : ''}">${t}</p>`;
// a still's words: the question laid out in the section style, balanced
const q_html = (q, { left, width, bottom, size }) => `<p class="so-q" style="position:absolute;left:${left}px;bottom:${bottom}px;width:${width}px;${type_css('section', { size: `${size}px`, lh: '1.03' })};text-wrap:balance;color:var(--oa-color-text-primary-on-newsprint)">${pair_r(esc(q), 'section')}</p>`;

// ------------------------------------------------------------------------------------------------------------- A39
// A wide frame alone in its row keys its overlay for ROW_MIN (kit-frame.mjs: the plate's narrowest draw, at a 360 px window),
// so each numeral reads 13 px or more at every width (the closing check, 22:58 UTC)
const THUMB_BAND = 496, THUMB_WM = [1565, 172.8];
function a39_parts() {
  const g = PW23('A30'), F = g.frame, P = g.profile, W = PW23('A39');
  const tag = TAG2(g), q = QUESTION();
  const banner = channel_header(2560, 1440, tag, 131.3, 2028, [870, 56], 720);
  // DD-4b lays each out on a page half the file's size, exported at device scale 2; here at the file's pixels with every size
  // doubled, the same pixels, so the words, the boxes and Rule 05.1's measure share one scale
  // Apply 2 (B06, FE9-05; the design director's Spec 7.4): the wordmark stands at the band's left, its capitals 160 px on
  // the 3,840 px file (80 px on the 1,920 px layout), so the display master draws 172.8 px tall and 1,565 px wide; the band
  // grows from 432 to 496 px, so the wordmark keeps its clear space inside it; the lower right stays empty for the length
  const thumb = `<div class="so" style="width:3840px;height:2160px">${q_html(q, { left: 192, width: 3456, bottom: 2 * (1080 - 776), size: 433.2 })}<div class="so-band" style="top:${2160 - THUMB_BAND}px;height:${THUMB_BAND}px"></div>`
    + mark(WORDMARK, { cls: 'so-wm', width: THUMB_WM[0], height: THUMB_WM[1], label: 'Oath & Action', red: 'signature', style: `position:absolute;left:192px;top:1824px` }) + `</div>`;
  const shorts = `<div class="so" style="width:2160px;height:3840px">${q_html(q, { left: 128, width: 1904, bottom: 2 * (1920 - 1316), size: 243.6 })}<div class="so-band" style="top:2760px;height:1080px"></div></div>`;
  return { g, F, P, W, tag, q, banner, thumb, shorts };
}
function app_a39() {
  const { F, P, W, tag, q, banner, thumb, shorts } = a39_parts();
  const est = F.estimate;
  const mea = W.measured || composed('A39 measured', 'measured December 1, 2026');
  const L = (W.legend || {});
  const lg = (k, d) => pick(L[k], `A39 legend.${k}`, d);
  const views = [];
  const c25 = chip(2560);
  views.push({ key: 'banner', w: 2560, h: 1440, theme: 'light', html: banner, floor_px: 85.3, live: [508, 514, 1544, 412], judge: false, min_draw: ROW_MIN,
    alt: pick(VA(W, 'banner'), 'A39 banner alt', `YouTube’s channel banner, 2,560 by 1,440 px, on Newsprint: the tagline “${tag.join(' ')}” right-aligned in two lines in the middle band, over a Charcoal strip, the rest of the file empty.`),
    layers: [{ x: 508, y: 508.5, w: 1544, h: 423, sw: c25.sw, label: lg('safe', 'YouTube’s stated safe area, 1,544 by 423 px at the file’s center') },
      // R-7 with CR-12 (chat 14b): the band every screen shows dims what the others cut (shade); the word box is where our
      // words stay (a dashed edge)
      { kind: 'shade', x: 0, y: 514, w: 2560, h: 412, sw: c25.sw, label: lg('band', `The band every computer, tablet and phone shows, 2,560 by 412 px: ${mea}`) },
      { x: 508, y: 514, w: 1544, h: 412, sw: c25.sw, label: lg('words', 'The word box: the safe area cut to that band') }],
    export: { name: 'YouTube-Banner-2560x1440', platform: 'youtube.banner', alt_short: `The banner: ${tag.join(' ')}`, carried_by: 'The channel’s description, which opens with the tagline (AL-66)' } });
  // Rule 05.1 on the band every web reader meets (DD-4b), the whole file not judged (RL14-5)
  views.push({ key: 'banner-web', w: 2560, h: 412, theme: 'light', frame: false, judge: true, html: `<div class="so" style="width:2560px;height:412px">${banner.replace('<div class="so" style="width:2560px;height:1440px">', '<div style="position:absolute;left:0;top:-514px;width:2560px;height:1440px">')}</div>`, alt: 'The banner’s web band.' });
  const dev = [[1070, '1,440 and above', '1,070 by 172.5'], [856, '1,024', '856 by 138'], [374, '390', '374 by 60.3']];
  views.push({ key: 'banner-devices', w: 1102, h: 0, measure: true, pad_bottom: 16, theme: 'light', judge: false,
    html: `<div class="so so--white" style="width:1102px;height:HEIGHTpx"><div data-measure="block" style="position:absolute;left:16px;top:16px;width:1070px;display:grid;gap:12px">`
      + dev.map(([w, at, s]) => pic(banner, 2560, 1440, w, { top: -514, h: r2(w * 412 / 2560), radius: w > 400 ? 16 : 8 }) + est_tag(pick(TG(W, `devices-${w}`), 'A39 banner-devices', `At a ${at} px window, drawn ${s} px: ${mea}`), { ground: 'white' })).join('')
      + `</div></div>`,
    alt: pick(VA(W, 'banner-devices'), 'A39 banner-devices alt', `The banner’s middle band as YouTube’s web pages draw it at true size: 1,070 by 172.5 px at a 1,440 px window, 856 by 138 at 1,024 and 374 by 60.3 at 390, the tagline “${tag.join(' ')}” whole in each.`) });
  const chan = (w) => {
    const narrow = w < 600;
    const bw = narrow ? 374 : 1070, bx = narrow ? 8 : 305, by = narrow ? 76 : 56, av = narrow ? 72 : 160, avy = narrow ? 152.3 : 262.5;
    const head = pic(banner, 2560, 1440, bw, { top: -514, h: r2(bw * 412 / 2560), radius: narrow ? 8 : 16, outline: false });
    const words = `<div style="display:grid;gap:6px">${typed(`<span class="nm">${esc(P.name)}</span>`, narrow ? 20 : 36, narrow ? 26 : 44)}`
      + est_tag(PLAT(F, 'youtube_name', 'Typed by YouTube'), { ground: 'white' })
      + typed(`<span class="hd">${esc(P.handle)}</span> ${illus(F)}`, 14, 20)
      + typed(esc(tag.join(' ')), 14, 20) + part_box(PLAT(F, 'youtube_buttons', 'YouTube’s buttons'), { ground: 'white', style: `width:${narrow ? 358 : 300}px;height:36px` }) + `</div>`;
    const cell = narrow ? 358 : 246, th = r2(cell * 1080 / 1920);
    const grid = `<div style="display:grid;gap:8px;width:${cell}px">${pic(thumb, 3840, 2160, cell, { radius: 8 })}${typed(esc(q), 14, 20, { cls: 'nm' })}${est_tag(pick(TG(W, 'grid'), 'A39 grid', `Each thumbnail at ${cell} px: ${est}`), { ground: 'white' })}</div>`;
    const html = narrow
      ? `<div class="so so--white" style="width:390px;height:HEIGHTpx"><div data-measure="block" style="position:absolute;left:0;top:0;width:390px">`
        + part_box(PLAT(F, 'youtube_top', 'YouTube’s top bar'), { ground: 'white', style: `position:absolute;left:8px;top:16px;width:374px;height:44px` })
        + `<div style="position:absolute;left:${bx}px;top:${by}px">${head}</div><div style="position:absolute;left:${bx}px;top:${avy}px">${avatar(av)}</div>`
        + `<div style="padding:${r2(avy + av + 12)}px 16px 16px;display:grid;gap:12px">${words}${part_box(PLAT(F, 'youtube_tabs', 'YouTube’s tabs'), { ground: 'white', style: 'width:358px;height:40px' })}${grid}</div></div></div>`
      : `<div class="so so--white" style="width:1440px;height:HEIGHTpx"><div data-measure="block" style="position:absolute;left:0;top:0;width:1440px">`
        + part_box(PLAT(F, 'youtube_top', 'YouTube’s top bar'), { ground: 'white', style: 'position:absolute;left:0;top:0;width:1440px;height:48px' })
        + part_box(PLAT(F, 'youtube_menu', 'YouTube’s menu'), { ground: 'white', style: 'position:absolute;left:16px;top:64px;width:240px;height:320px' })
        + `<div style="position:absolute;left:${bx}px;top:${by}px">${head}</div><div style="position:absolute;left:${bx}px;top:${avy}px">${avatar(av)}</div>`
        + `<div style="position:absolute;left:${bx + av + 24}px;top:${avy}px;width:${1070 - av - 24}px">${words}</div>`
        + `<div style="padding:${r2(avy + av + 24)}px 0 16px ${bx}px;display:grid;gap:16px">${part_box(PLAT(F, 'youtube_tabs', 'YouTube’s tabs'), { ground: 'white', style: 'width:1070px;height:40px' })}${grid}</div></div></div>`;
    return { key: `channel-${w}`, w: narrow ? 390 : 1440, h: 0, measure: true, pad_bottom: 16, theme: 'light', judge: false, min_draw: narrow ? 360 : 320, html,
      ...(narrow ? {} : { export: { name: 'YouTube-Channel-Page-1440xHEIGHT', platform: null, alt_short: pick((W.view_alts_short || {})['channel-1440'], 'A39 channel-1440 alt_short', 'Oath & Action’s YouTube channel page, as we drew it at a 1,440 px window.'), note: 'the channel page as we drew it at a 1,440 px window, opened at true size by its phone-width line (DR-332, AL-71)' } }),
      alt: pick(VA(W, `channel-${w}`), `A39 channel-${w} alt`, `Oath & Action’s YouTube channel at a ${w} px window, as YouTube’s web page draws it, measured December 1, 2026 where it says so and our estimate elsewhere: the banner’s middle band, ${bw} px wide, with the tagline; under it the avatar, ampersand B on the Charcoal tile, in a ${av} px circle; the name typed by YouTube; the handle labeled Illustrative; the description’s first line, the tagline; YouTube’s buttons and tabs as labeled boxes; then one thumbnail with the video’s title, “${q}”.`) };
  };
  views.push(chan(1440), chan(390));
  const c19 = chip(3840);
  views.push({ key: 'thumbnail', w: 3840, h: 2160, theme: 'light', html: thumb, floor_px: 256, feed_w: 390, live: [192, 108, 3456, 1944], judge: true, alt_words: true, min_draw: ROW_MIN,
    alt: pick(VA(W, 'thumbnail'), 'A39 thumbnail alt', `The video’s thumbnail, 3,840 by 2,160 px, on Newsprint: the question “${q}” in large type, over a Charcoal band along the foot, where YouTube draws the video’s length.`),
    layers: [{ x: 192, y: 108, w: 3456, h: 1944, sw: c19.sw, label: lg('title_safe', 'The title-safe insets, 192 px at the sides and 108 px at the top and foot of the 3,840 px file') },
      { kind: 'solid', x: 0, y: 2160 - THUMB_BAND, w: 3840, h: THUMB_BAND, sw: c19.sw, label: lg('thumb_band', `The Charcoal band, ${THUMB_BAND} px, under YouTube’s length badge and progress bar`) },
      { kind: 'hatch-in', x: 3072, y: 1728, w: 768, h: 432, sw: c19.sw, label: lg('kept_clear', 'Kept clear of words: the lower right fifth, where YouTube draws over a thumbnail, our estimate') }],
    export: { name: 'YouTube-Thumbnail-Which-Age-Groups-3840x2160', platform: 'youtube.thumbnail', alt_short: q, carried_by: 'The video’s title and description (AL-64)' } });
  views.push({ key: 'thumbnail-feed-360', w: 360, h: 0, measure: true, pad_bottom: 16, theme: 'light', judge: false, min_draw: 360,
    html: `<div class="so so--white" style="width:360px;height:HEIGHTpx"><div data-measure="block" style="position:absolute;left:0;top:0;width:360px;display:grid;gap:8px">`
      + pic(thumb, 3840, 2160, 360, { outline: false })
      + `<div style="display:grid;grid-template-columns:36px 1fr;gap:12px;padding:0 12px">${avatar(36)}<div style="display:grid;gap:4px">${typed(esc(q), 16, 22, { cls: 'nm' })}${typed(`${esc(P.name)}`, 13, 18, { cls: 'hd' })}</div></div>`
      + `<div style="padding:0 12px;display:grid;gap:6px">${est_tag(pick(TG(W, 'feed'), 'A39 thumbnail-feed-360', `YouTube’s title and channel line at the sizes we estimate; the question draws ${r2(433.2 * 360 / 3840)} px a line`), { ground: 'white' })}</div></div></div>`,
    alt: pick(VA(W, 'thumbnail-feed-360'), 'A39 thumbnail-feed-360 alt', `The thumbnail in a 360 px phone feed, under it the avatar, the video’s title, “${q}”, and the channel’s name, as YouTube types them.`) });
  views.push({ key: 'shorts-cover', w: 2160, h: 3840, theme: 'light', html: shorts, floor_px: 112, feed_w: 390, live: [128, 570, 1904, 2700], judge: true, alt_words: true, min_draw: ROW_MIN,
    alt: pick(VA(W, 'shorts-cover'), 'A39 shorts-cover alt', `The Short’s cover, 2,160 by 3,840 px, on Newsprint: the question “${q}” in large type, inside the centered 4:5 box, over a Charcoal band at the foot.`),
    layers: [{ x: 0, y: 570, w: 2160, h: 2700, sw: chip(2160).sw, label: lg('box_4x5', 'The centered 4:5 box YouTube may cut a vertical video’s thumbnail to, our reading of its help page') },
      { kind: 'solid', x: 0, y: 2760, w: 2160, h: 1080, sw: chip(2160).sw, label: lg('shorts_band', 'The Charcoal band, 1,080 px of the 3,840 px file') }],
    export: { name: 'YouTube-Shorts-Cover-Which-Age-Groups-2160x3840', platform: 'youtube.shorts_thumbnail', alt_short: q, carried_by: 'The Short’s title and description (AL-64)' } });
  views.push({ key: 'shorts-cover-4x5', w: 1080, h: 1350, theme: 'light', judge: true, min_draw: ROW_MIN, alt_words: true,
    html: `<div class="so" style="width:1080px;height:1350px">${pic(shorts, 2160, 3840, 1080, { top: -570, h: 1350, outline: false })}</div>`,
    alt: pick(VA(W, 'shorts-cover-4x5'), 'A39 shorts-cover-4x5 alt', `The Short’s cover cut to 4:5, as we read YouTube’s help page on vertical videos: the question “${q}” whole, and the top of the Charcoal band.`) });
  return { views, words_records: [...REC23('A39', 'A38'), { generator: GEN23, id: 'A30' }] };
}

// ------------------------------------------------------------------------------------------------------------- A41
function app_a41() {
  const g = PW23('A30'), F = g.frame, W = PW23('A41');
  const tag = TAG2(g);
  const L = (W.legend || {});
  const lg = (k, d) => pick(L[k], `A41 legend.${k}`, d);
  const co = W.company || {}, pe = W.personal || {};
  const cname = co.name || g.profile.name, ctag = pick(co.tagline_field, 'A41 company.tagline_field', tag.join(' '));
  const pname = pick(pe.name, 'A41 personal.name', 'Dustin Cathcart'), phead = pick(pe.headline, 'A41 personal.headline', 'Founder and Editor, Oath & Action');
  const ph = pe.placeholder || JSON.parse(composed('A41 personal.placeholder', JSON.stringify(['Placeholder', 'Dustin Cathcart’s photograph'])));
  const company = channel_header(1512, 256, tag, 77.5, 1440, [216, 40]);
  const personal = channel_header(1584, 396, tag, 81.2, 1512, [340, 56]);
  const views = [];
  const c15 = chip(1512);
  views.push({ key: 'company-cover', w: 1512, h: 256, theme: 'light', html: company, floor_px: 50.4, live: [572, 9, 931, 207], judge: true, alt_words: true, min_draw: ROW_MIN,
    alt: pick(VA(W, 'company-cover'), 'A41 company-cover alt', `The company page’s cover, 1,512 by 256 px, on Newsprint: the tagline “${tag.join(' ')}” right-aligned in two lines, over a Charcoal strip at the foot, under the logo.`),
    layers: [{ kind: 'hatch-in', x: 55, y: 111, w: 509, h: 145, sw: c15.sw, label: lg('footprint', 'The logo’s footprint at 1,440 and 390 px, measured December 1, 2026') },
      { kind: 'hatch-in', x: 0, y: 0, w: 9, h: 256, sw: c15.sw, label: lg('trim', 'About 9 px LinkedIn trims at each side, measured') }, { kind: 'hatch-in', x: 1503, y: 0, w: 9, h: 256, sw: c15.sw, label: lg('trim', 'About 9 px LinkedIn trims at each side, measured') },
      { x: 1134, y: 192, w: 369, h: 64, sw: c15.sw, label: lg('lower_right', 'The lower right, which LinkedIn asks to keep free of key details') }],
    export: { name: 'LinkedIn-Company-Cover-1512x256', platform: 'linkedin.page_cover', alt_short: `The company cover: ${tag.join(' ')}`, carried_by: 'The page’s name, its tagline field and its About text (AL-66, AL-69)' } });
  views.push({ key: 'personal-cover', w: 1584, h: 396, theme: 'light', html: personal, floor_px: 52.8, live: [608, 0, 976, 340], judge: true, alt_words: true, min_draw: ROW_MIN,
    alt: pick(VA(W, 'personal-cover'), 'A41 personal-cover alt', `The founder’s profile cover, 1,584 by 396 px, on Newsprint: the tagline “${tag.join(' ')}” right-aligned in two lines, over a Charcoal strip at the foot, under the photograph.`),
    layers: [{ kind: 'hatch-in', x: 0, y: 180, w: 600, h: 216, sw: chip(1584).sw, label: lg('photo', `The profile photograph’s box: ${F.estimate}`) }],
    export: { name: 'LinkedIn-Personal-Cover-1584x396', platform: 'linkedin.banner_personal', alt_short: `The founder’s cover: ${tag.join(' ')}`, carried_by: 'The profile’s name, headline and About text (AL-66, AL-69)' } });
  const logo = (px) => `<span class="so-logo">${avatar(px).replace('class="so-av"', 'class="so-av so-av--sq"')}</span>`;
  const phbox = (px) => `<span class="so-phc" style="width:${px}px;height:${px}px">${ph.map((x, i) => `<span${i ? '' : ' class="b"'}>${esc(x)}</span>`).join('')}</span>`;
  const page = (kind, w) => {
    const narrow = w < 600, comp = kind === 'company';
    const cw = narrow ? (comp ? 388 : 390) : 782, cx = narrow ? (comp ? 1 : 0) : 157, cy = narrow ? 137 : 97;
    const ch = comp ? r2(cw * 256 / 1512 * (narrow ? 66.5 / 65.66 : 134 / 132.4)) : r2(cw / 4);
    const head = comp ? pic(company, 1512, 256, cw, { h: ch, outline: false, left: -9 * 0 }) : pic(personal, 1584, 396, cw, { h: ch, outline: false });
    const mark = comp ? `<div style="position:absolute;left:${narrow ? 17 : 181}px;top:${narrow ? 170 : 155}px">${logo(narrow ? 120 : 120)}</div>`
      : `<div style="position:absolute;left:${narrow ? 16 : 181}px;top:${r2(cy + ch - (narrow ? 56 : 92))}px">${phbox(narrow ? 112 : 152)}</div>`;
    const below = comp ? (narrow ? 170 + 128 + 16 : 155 + 128 + 16) : r2(cy + ch + (narrow ? 72 : 76));
    const lines = comp
      ? typed(`<span class="nm">${esc(cname)}</span>`, narrow ? 20 : 24, narrow ? 26 : 32) + est_tag(PLAT(F, 'linkedin_name', 'Typed by LinkedIn'), { ground: 'white' })
        + typed(esc(ctag), 14, 20) + part_box(PLAT(F, 'linkedin_buttons', 'LinkedIn’s buttons and counts'), { ground: 'white', style: `width:${narrow ? 358 : 400}px;height:36px` })
      : typed(`<span class="nm">${esc(pname)}</span>`, narrow ? 20 : 24, narrow ? 26 : 32) + est_tag(PLAT(F, 'linkedin_name', 'Typed by LinkedIn'), { ground: 'white' })
        + typed(esc(phead), 14, 20) + part_box(PLAT(F, 'linkedin_buttons', 'LinkedIn’s buttons and counts'), { ground: 'white', style: `width:${narrow ? 358 : 400}px;height:36px` });
    const tagline = est_tag(pick(TG(W, `${kind}-${w}`), `A41 ${kind}-${w}`, comp ? 'The cover, the logo and their places: measured December 1, 2026; the column’s parts: our estimate' : `Every place and size here: ${F.estimate}`), { ground: 'white' });
    const fw = narrow ? 390 : 1440;
    return { key: `${kind}-${w}`, w: fw, h: 0, measure: true, pad_bottom: 16, theme: 'light', judge: false, min_draw: narrow ? 360 : 320,
      ...(narrow ? {} : { export: { name: comp ? 'LinkedIn-Company-Page-1440xHEIGHT' : 'LinkedIn-Personal-Profile-1440xHEIGHT', platform: null,
        alt_short: pick((W.view_alts_short || {})[`${kind}-1440`], `A41 ${kind}-1440 alt_short`, comp ? 'Oath & Action’s company page on LinkedIn, as we drew it at a 1,440 px window.' : 'Dustin Cathcart’s profile on LinkedIn, as we drew it at a 1,440 px window.'), note: `the ${comp ? 'company page' : 'personal profile'} as we drew it at a 1,440 px window, opened at true size by its phone-width line (DR-332, AL-71)` } }),
      html: `<div class="so so--white" style="width:${fw}px;height:HEIGHTpx"><div data-measure="block" style="position:absolute;left:0;top:0;width:${fw}px">`
        + part_box(PLAT(F, 'linkedin_top', 'LinkedIn’s top bar'), { ground: 'white', style: `position:absolute;left:0;top:0;width:${fw}px;height:${narrow ? 56 : 52}px` })
        + `<div style="position:absolute;left:${cx}px;top:${cy}px">${head}</div>${mark}`
        + (narrow ? '' : part_box(PLAT(F, 'linkedin_rail', 'LinkedIn’s right column'), { ground: 'white', style: 'position:absolute;left:955px;top:97px;width:328px;height:320px' }))
        + `<div style="padding:${below}px ${narrow ? 16 : 0}px 16px ${narrow ? 16 : cx + 24}px;display:grid;gap:8px;width:${narrow ? 358 : 734}px">${lines}${tagline}</div></div></div>`,
      alt: pick(VA(W, `${kind}-${w}`), `A41 ${kind}-${w} alt`, comp
        ? `Oath & Action’s company page on LinkedIn at a ${w} px window: the cover, ${cw} px wide, with the tagline at its right; the logo, ampersand B on the Charcoal tile, a square tile over the cover’s lower left; the page’s name typed by LinkedIn; its tagline field, “${ctag}”; LinkedIn’s buttons and counts as a labeled box.`
        : `Dustin Cathcart’s profile on LinkedIn at a ${w} px window, as we drew it: the cover with the tagline at its right; over its lower left, a placeholder in LinkedIn’s circle for his photograph, “${ph.join(', ')}”; his name and headline, “${phead}”, typed by LinkedIn; LinkedIn’s buttons as a labeled box.`) };
  };
  views.push(page('company', 390), page('personal', 390), page('company', 1440), page('personal', 1440));
  return { views, words_records: [...REC23('A41'), { generator: GEN23, id: 'A30' }] };
}

// ------------------------------------------------------------------------------------------------------------- A40
// TikTok (DD-4c; DL14-6): the profile at 390 px, and S20 in five photos at 1,080 by 1,920, each laid out at 387 by 688 and
// drawn 2.7907 times (DL14-6), set here at 1,080 px with every size the layout's times 2.7907, as A43's pages are, so the
// chart kit's 13 px words land at 36.3 px (a 387 px feed, which kit-frame states from the floor)
const K40 = 1080 / 387, k40 = (n) => +(n * K40).toFixed(3);
// Apply 2 (Spec 3.7): a photo's own words end at y 1,071 or above, 24 px over the place words
const A40_FOOT = 1071;
// the four-width check (chat 14b, 03:31 UTC): the design director's phone layout under 48em draws a 1,080 px still alone in
// its row at a 360 px window, 262 px wide (ROW_MIN), so the views once keyed for 270 px key for ROW_MIN
const R10_MT = 0;   // R-10: photo 2's record line margin under S20's box (the design director, chat 14b's second pass)
const S20_SHORT = 'Source: U.S. Census Bureau, Current Population Survey/Housing Vacancy Survey, Tables 17 and B-5, 2015 and 2025, United States. Survey estimates; the 2025 average leaves out October; margins of the changes computed by Oath & Action.';
// DL14-10 with EV14-3 (the data lead's ruling, 21:29 UTC): each phrase of a short or record line runs whole in the chart's source line
export function phrases_faults(short, whole, where) {
  const n = (x) => String(x).toLowerCase().replace(/[’']/g, "'").replace(/\u00a0/g, ' ').replace(/\s+/g, ' ').trim();
  const W = n(whole);
  return n(short).replace(/^(source|record):\s*/, '').split(/(?:,\s|;\s|\.\s)/).map((p) => p.replace(/\.$/, '').trim()).filter(Boolean)
    .filter((p) => !W.includes(p))
    .map((p) => `${where}: the phrase "${p}" is not a run of the chart's whole source line (DL14-10, EV14-3)`);
}
// DR-379 (Apply 2, FE13-04): the five photos are drawn from the words and the chart they are given, so a producer's
// content file (a carousel, app_carousel() below) draws its own; without them, A40's words and chart S20, as before
async function a40_photos(own = null) {
  const g = PW23('A30'), F = g.frame, W = own ? own.words : PW23('A40');
  const cid = own ? own.chart : 's20', cpx = own ? own.chart_px : 236;
  const d = await chart_still(cid, cpx);
  const s = d.spec, faults = d.faults.map((x) => `${cid.toUpperCase()} at ${cpx} px: ${x}`);
  const place = pick(W.place, 'A40 place', '{n} of {total}');
  const record = pick(W.record, 'A40 record line (DL14-6)', 'Record: Census Bureau, Housing Vacancy Survey, 2015 and 2025');
  const short = pick(W.source_short, 'A40 short source line (DL14-6)', S20_SHORT);
  faults.push(...phrases_faults(short, s.source_line, 'A40 short line'), ...phrases_faults(record, s.source_line, 'A40 record line'),
    ...(W.record_chart ? phrases_faults(W.record_chart, s.source_line, 'A40 photo 2 record line') : []));
  const notes = W.notes || JSON.parse(composed('A40 photos 3 and 4 (S20’s notes 1 and 3)', JSON.stringify([s.notes[0], s.notes[2]])));
  const svg = sized(d.svg, k40(cpx), k40(d.h));
  const T = (t, size, lh, extra = '') => `<p class="so-t" style="font-size:${k40(size)}px;line-height:${lh}px${extra}">${t}</p>`;
  const measure = pick(W.chart_measure, 'A40 chart_measure (the data lead’s item 3)', 'Homeownership rate, percent of households, by age of the householder');
  // the record line under a photo's words, so a photo saved alone keeps where its figures come from (DL13b-7; the data
  // lead's item 2); 590 px holds DL14-6's two lines (EV14-2: the guard is on the ink, 14 px from the sign-off)
  const rec = (top) => T(esc(record), 13, 47, `;margin-top:${top}px;width:590px;text-wrap:balance;color:var(--oa-color-text-secondary-on-newsprint)`);
  // photo 1's title takes TikTok's whole safe width above y 840 and the narrower width under it, so its ten lines at 660 px
  // become seven and the record line fits above the place line: two floats at the right, the first as tall as the lines
  // that end above y 840 (from the title's top at y 311), the second 180 px wide from there down
  // photo 2's record line 24 px under the chart's lowest label (its baseline in the kit's drawing plus 4 px of descent),
  // not under the drawing's box, whose foot is empty; a drawing with transforms keeps the box's foot
  const low = /transform=/.test(d.svg) ? null : Math.max(...[...d.svg.matchAll(/<text\b[^>]*?\sy="([\d.]+)"/g)].map((m) => +m[1]));
  const ink_gap = low == null ? 0 : r2(24 - k40(d.h - (low + 4)));
  const t_top = 240 + 47 + 24, t_lh = r2(k40(26) * 1.08), above = Math.floor((840 - t_top) / t_lh) * t_lh;
  const H34 = W.heads || {};
  // the head sits 16 px down, so the title style's line box (taller than its 0.95 leading) stays inside the words box
  const head_of = (k) => (H34[k] ? `<p class="so-hl" data-fit="head" style="margin-top:16px;font-size:110px;width:840px;text-wrap:balance">${pair_r(esc(H34[k]), 'title')}</p>` : '');
  // the design director's turn 3 (R-8 amended): under the 110 px head, the note sets at the 36.56 px floor on 47 px
  // Apply 2 (Spec 3.7): photo 3's body sets at the photo's middle size, 41.86 px on 56 px (mid), and steps to the floor
  // in the fit pass if its record line would pass y 1,071
  const note_of = (t, after_head, mid = false) => (after_head
    ? `<p class="so-t" data-fit="note" style="font-size:${mid ? k40(15) : k40(13)}px;line-height:${mid ? 56 : 47}px;margin-top:32px;width:660px">${esc(t)}</p>`
    : `<p class="so-t" data-fit="note" style="font-size:${k40(17)}px;line-height:64px;width:660px">${esc(t)}</p>`);
  const body = [
    `<p class="so-t" style="font-size:${k40(13)}px;line-height:47px"><span style="font-family:var(--oa-type-h3-font-family);font-weight:800;color:var(--oa-color-text-primary-on-newsprint)">${esc(s.evidence_label)}</span> · <span style="color:var(--oa-color-text-secondary-on-newsprint)">${esc(s.grade_line)}</span></p>`
      // R-8 with CR-10 and CD-M7 (the design director, chat 14b): the editor's short headline in the title style at 110 px,
      // 840 px wide and balanced (it steps to 96, then 88, past three lines; the fit pass in build()), 32 px, S20's title in
      // the reading style, 660 px wide, 24 px, the record line; without the headline, the old float layout
      + (W.headline
        ? `<p class="so-hl" data-fit="hl" style="margin-top:24px;font-size:110px;width:840px;text-wrap:balance">${pair_r(esc(W.headline), 'title')}</p>`
          + T(esc(s.title), 13, 47, ';margin-top:32px;width:660px;text-wrap:pretty') + rec(24)
        : `<div style="margin-top:24px;width:840px"><span style="float:right;width:0;height:${r2(above)}px"></span><span style="float:right;clear:right;width:180px;height:1400px"></span>`
          + `<p class="so-h3" style="font-size:${k40(26)}px;text-wrap:pretty">${esc(s.title)}</p>` + rec(24) + `</div>`),
    kicker([s.evidence_label, ` · ${measure}`]).replace('<p class="so-k">', `<p class="so-k" style="font-size:${k40(13)}px;width:840px">`)
      // BB14-2 (chat 14b): the drawing as a block, so its box is the drawing's own height; drawn inline, it stood on a line box
      // 4 px taller in the export and about 1.7 px taller again in the guide's frame, and the record line under it moved
      + `<div style="margin-top:12px;width:${k40(cpx)}px">${svg.replace('<svg ', '<svg style="display:block" ')}</div>`
      // CD-M6 (chat 14b): with the editor's shorter record_chart, the record line stands under the drawing's whole box
      // R-10 (the design director, the second pass): the record line starts where the drawing's box ends (that box holds
      // 20 px of empty ground under the axis rules) and sets on 44 px lines, as the place line does; R10_MT is the margin,
      // 0, or -2 where the script finds "2 of 5" under 24 px below the record line's ink
      + (W.record_chart ? T(esc(W.record_chart), 13, 44, `;margin-top:${R10_MT}px;width:590px;text-wrap:balance;color:var(--oa-color-text-secondary-on-newsprint)`) : rec(ink_gap)),
    // R-8 with CD-S5, CR-7 and ST-7 (chat 14b): photos 3 and 4 open on the editor's short head in the title style at 110 px,
    // 840 px wide and balanced, then 32 px and the note; the fit pass steps the note to 36.56 px on 47, then the head to 96,
    // if the record line would pass y 1,140
    head_of('photo-3') + note_of(notes[0], !!H34['photo-3'], !!W.step_head) + rec(24),
    head_of('photo-4') + note_of(notes[1], !!H34['photo-4']) + rec(24),
    // Apply 2 (B08, FE9-06; Spec 3.7): photo 5 leads with the step as its headline, then how to take it at the floor across
    // the safe width, then the source line in the secondary ink, 660 px wide; without a step_head, the old order
    W.step_head
      ? `<p class="so-hl" data-fit="head" style="margin-top:16px;font-size:110px;width:840px;text-wrap:balance">${pair_r(esc(W.step_head), 'title')}</p>`
        + (W.step ? T(esc(W.step), 13, 47, ';margin-top:32px;width:840px') : '')
        + T(short.split(/(?<=[a-z0-9]\.)\s+(?=[A-Z])/).map((x) => `<span>${esc(x)}</span>`).join(' '), 13, 47, ';margin-top:32px;width:660px;color:var(--oa-color-text-secondary-on-newsprint)')
      : T(short.split(/(?<=[a-z0-9]\.)\s+(?=[A-Z])/).map((x) => `<span>${esc(x)}</span>`).join(' '), 15, 56, ';width:840px') + (W.step ? T(esc(W.step), 17, 64, ';margin-top:32px;width:660px') : ''),
  ];
  // Apply 2 (B05; Spec 3.7): the wordmark on the sign-off's row at x 120, on Newsprint, centered on the lockmark's middle;
  // the place words 48 px over it, from y 1,095
  // The chart's photo (photo 2) keeps its foot as it was, the place words at the safe area's foot and the lockmark alone:
  // S20's drawing ends at y 1,111 and its record line at y 1,200, so no row is free for the wordmark with its clear space
  // or for the place words over it (FE1-02 lets a series' middle pictures keep the lockmark alone; register row A2-ES-2)
  const html = body.map((b, i) => `<div class="so" style="width:1080px;height:1920px"><div style="position:absolute;left:120px;top:240px;width:840px">${b}</div>`
    + `<p class="so-t" style="position:absolute;left:120px;bottom:${i === 1 ? 660 : 1920 - 1139}px;font-size:${k40(13)}px;line-height:44px;color:var(--oa-color-text-secondary-on-newsprint)">${esc(place.replace('{n}', i + 1).replace('{total}', body.length))}</p>`
    + (i === 1 ? '' : name_mark(120, 1187, 'newsprint')) + sign_off(684, 1164, 'newsprint') + `<div class="so-band" style="top:1380px;height:540px"></div></div>`);
  // AX-6: the drawing's labels as pairs, read from its own text in drawing order (the two years, the earlier values in
  // the categories' order, then each later value with its category's name); the labels as drawn where that order fails
  const tx = [...d.svg.matchAll(/<text\b[^>]*>([^<]*)<\/text>/g)].map((m) => m[1].replace(/&amp;/g, '&').trim()).filter(Boolean);
  const cats = Object.values((s.labels || {}).categories || {});
  let pairs = null;
  if (tx.length === 2 + 3 * cats.length && /^\d{4}$/.test(tx[0]) && /^\d{4}$/.test(tx[1])) {
    const early = tx.slice(2, 2 + cats.length), rest = tx.slice(2 + cats.length);
    const late = {}; for (let i = 0; i < rest.length; i += 2) late[rest[i + 1]] = rest[i];
    if (cats.every((c) => late[c] != null)) pairs = cats.map((c, i) => `${c}, ${early[i]} in ${tx[0]} and ${late[c]} in ${tx[1]}`).join('; ');
  }
  // a producer's chart may be of any form, so its labels are listed as drawn with no fault; A40's slope chart must pair
  if (!pairs) { if (!own) faults.push('A40 photo 2: the chart’s labels did not read as pairs; the alt lists them as drawn (AX-6)'); pairs = tx.join(' '); }
  return { g, F, W, d, s, html, faults, place, short, record, notes, pairs };
}
// the five photos as views, each with its export; name(n): the export's name for photo n
function photo_views(A, name, id = 'A40') {
  const { W, s } = A;
  const L = (W.legend || {});
  const lg = (k, d) => pick(L[k], `${id} legend.${k}`, d);
  const views = [];
  const c = chip(1080);
  A.html.forEach((h, i) => {
    const n = i + 1, key = `photo-${n}`;
    // AX-6 (chat 14b): photo 2's chart labels read in pairs ("Under 35, 35.0 in 2015 and 37.0 in 2025; …"), each block
    // with its stop, then the chart's own alt
    // Apply 2 (the accessibility lead's R24): the photo's place first, its words in the order the eye takes them, and the
    // name once at the end; no word about a band or a mark
    const bl = blocks(h, { chart: false }).map((b) => (b === null ? A.pairs : b)).filter(Boolean);
    const pl = A.place.replace('{n}', n).replace('{total}', A.html.length);
    const words = bl.filter((b, j) => !(j === bl.length - 1 && b === pl)).map((b) => (/[.?!]$/.test(b) ? b : b + '.')).join(' ')
      + (n === 2 ? ` The chart: ${s.alt}` : '');
    const alt = pick(VA(W, key), `A40 ${key} alt`, `${pl}. ${words}${/Oath & Action\.?$/.test(words.trim()) ? '' : ' Oath & Action.'}`);
    views.push({ key, w: 1080, h: 1920, theme: 'light', html: h, alt, alt_words: true, floor_px: k40(13), live: [120, 240, 840, 1020], judge: true, min_draw: ROW_MIN,
      sign_off: { x: 684, y: 1164, size: SIGN, ground: 'newsprint' },
      layers: [{ x: 120, y: 240, w: 840, h: 1020, sw: c.sw, label: lg('safe', 'TikTok’s safe box: 240 px in at the top, 660 at the foot and 120 at each side') },
        { kind: 'hatch-in', x: 780, y: 840, w: 180, h: 420, sw: c.sw, label: lg('buttons', 'TikTok’s buttons, x 780 to 960 from y 840') },
        { kind: 'solid', x: 0, y: 1260, w: 1080, h: 660, sw: c.sw, label: lg('bottom', 'The bottom zone under TikTok’s caption, holding the Charcoal band') }],
      export: { name: name(n), platform: 'tiktok.photo', alt_short: (W.alt_short || {})[key] || `Photo ${n} of 5: ${s.title}`, webp: true, carried_by: `The post’s description, which carries every photo’s words and ${String(s.id || 'the chart').toUpperCase()}’s whole source line; TikTok gives a photo no alt field (AL-69)` } });
  });
  return views;
}
// DR-379 (Apply 2, FE13-04; DR-465): a photo carousel from a producer's own content file: type "social" with "carousel":
// true, its chart's id, and every word it prints under "words" (README.md, "A photo carousel"). It draws the five photos
// as A40 does and writes five WebP files; it reads no word of chapter 23's generator but the frame's shared labels
const CAROUSEL_KEYS = ['headline', 'chart_measure', 'record_chart', 'heads', 'notes', 'step_head', 'step', 'source_short', 'record'];
async function app_carousel(spec) {
  const W = spec.words || {};
  const faults = [];
  const miss = CAROUSEL_KEYS.filter((k) => W[k] == null || W[k] === '' || (k === 'heads' && !(W.heads['photo-3'] && W.heads['photo-4'])) || (k === 'notes' && !(Array.isArray(W.notes) && W.notes.length === 2)));
  if (!spec.chart) faults.push('a carousel names its chart by its chart kit id ("chart": "s02")');
  if (miss.length) faults.push(`its words lack ${miss.join(', ')}: a carousel carries every word it prints under "words" (README.md, "A photo carousel")`);
  if (!/\{n\}/.test(spec.export_name || '')) faults.push('its export_name holds no {n} for the photo’s number, as in TikTok-Photo-{n}-Of-5-Child-Poverty-1080x1920');
  const cpx = +spec.chart_px || 236;
  if (!(cpx >= 200 && cpx <= 236)) faults.push(`chart_px is ${spec.chart_px}; the chart draws 200 to 236 px wide on the 387 px layout, left of TikTok’s buttons`);
  if (faults.length) return { views: [], faults, words_records: [] };
  const A = await a40_photos({ words: { place: '{n} of {total}', ...W }, chart: String(spec.chart).toLowerCase(), chart_px: cpx });
  return { views: photo_views(A, (n) => spec.export_name.replace('{n}', n), spec.id), faults: A.faults, kit_css: A.d.css, words_records: [] };
}
async function app_a40() {
  const A = await a40_photos(), { F, W, s } = A, P = A.g.profile;
  const views = photo_views(A, (n) => `TikTok-Photo-${n}-Of-5-Homeownership-Under-35-1080x1920`);
  // the chart's photo as a 390 px phone shows it full screen, TikTok's own parts as labeled boxes over the bottom zone
  const k = 390 / 1080;
  views.push({ key: 'photo-2-app-390', w: 390, h: 693, theme: 'light', judge: false, min_draw: ROW_MIN,
    html: `<div class="so so--white" style="width:390px;height:693px">${pic(A.html[1], 1080, 1920, 390, { outline: false })}`
      + part_box(PLAT(F, 'tiktok_buttons', 'TikTok’s buttons'), { ground: 'white', style: `position:absolute;left:${r2(780 * k)}px;top:${r2(840 * k)}px;width:${r2(180 * k)}px;height:${r2(420 * k)}px` })
      + part_box(PLAT(F, 'tiktok_caption', 'TikTok’s caption and the post’s name'), { ground: 'white', style: `position:absolute;left:${r2(120 * k)}px;top:${r2(1290 * k)}px;width:${r2(660 * k)}px;height:${r2(200 * k)}px` }) + `</div>`,
    alt: pick(VA(W, 'photo-2-app-390'), 'A40 photo-2-app-390 alt', `The chart’s photo as a 390 px phone shows it full screen in TikTok, with TikTok’s buttons and caption as labeled boxes over the Charcoal band: the chart and its record line stay clear of both.`) });
  // the profile at 390 px (F1's measure of the web profile at a 390 px window), three cells of the grid at 3:4 (our estimate)
  const VF = await import('./video-frame.mjs');
  const cover = await VF.a38_view('1080-title');
  const cell = 128, ch = r2(cell * 4 / 3);
  const cut = (html, fw, fh, top) => pic(html, fw, fh, cell, { top: -top, h: ch, outline: false });
  // the shared PROFILE keys each bio by platform (bio.x, bio.threads, bio.instagram): TikTok's is bio.tiktok
  const bio0 = (W.profile || {}).bio;
  const bio = typeof bio0 === 'string' ? bio0 : pick(bio0 && bio0.tiktok, 'A40 profile.bio.tiktok', P.bio.threads);
  views.push({ key: 'profile-390', w: 390, h: 0, measure: true, pad_bottom: 16, theme: 'light', judge: false, min_draw: 360,
    html: `<div class="so so--white" style="width:390px;height:HEIGHTpx"><div data-measure="block" style="position:absolute;left:0;top:0;width:390px">`
      + `<div style="position:absolute;left:161px;top:24px">${avatar(140)}</div>`
      + `<div style="padding:180px 16px 16px;display:grid;gap:8px;justify-items:start">${typed(`<span class="nm">${esc(P.name)}</span>`, 20, 26)}${est_tag(PLAT(F, 'tiktok_name', 'Typed by TikTok'), { ground: 'white' })}`
      + typed(`<span class="hd">${esc(P.handle)}</span> ${illus(F)}`, 15, 20) + part_box(PLAT(F, 'tiktok_buttons', 'TikTok’s buttons and counts'), { ground: 'white', style: 'width:358px;height:40px' })
      + typed(esc(bio), 15, 21) + `<div style="display:grid;grid-template-columns:repeat(3,${cell}px);gap:3px;margin-left:-15px">`
      + `<div class="so-cell" style="width:${cell}px;height:${ch}px">${cut(cover.html, cover.w, cover.h, r2(240 / cover.scale))}</div>`
      + `<div class="so-cell" style="width:${cell}px;height:${ch}px">${cut(A.html[0], 1080, 1920, 240)}</div>`
      + part_box(PLAT(F, 'tiktok_earlier', 'Earlier posts'), { ground: 'white', style: `width:${cell}px;height:${ch}px` }) + `</div>`
      + est_tag(pick(TG(W, 'profile'), 'A40 profile', `The avatar’s circle and place: measured December 1, 2026 on TikTok’s web page at 390 px; the grid’s 3:4 cut: ${F.estimate}`), { ground: 'white' }) + `</div></div></div>`,
    kit_css_extra: cover.css,
    alt: pick(VA(W, 'profile-390'), 'A40 profile-390 alt', `Oath & Action’s profile on TikTok at a 390 px window: the avatar, ampersand B on the Charcoal tile, in a 140 px circle; the name typed by TikTok; the handle labeled Illustrative; TikTok’s buttons and counts as a labeled box; the bio, “${bio}”; then the grid, each cell cut to 3:4: the video’s cover, its title frame with the question “${QUESTION()}”, and the carousel’s first photo.`) });
  return { views, faults: A.faults, kit_css: A.d.css, extra_css: cover.css, words_records: [...REC23('A40', 'A38'), { generator: GEN23, id: 'A30' }] };
}

// ------------------------------------------------------------------------------------------------------------- A33, A37 on LinkedIn
// S76's one-figure card (DL14-7), A01's layout through social-post.mjs unchanged; its figures read from the data files
function s76_card() {
  const W = (PW23('A33').linkedin) || {};
  const rows = fs.readFileSync(path.join(ROOT, 'work/build/data/fec-house-campaigns-2024-money-in-out.csv'), 'utf8').trim().split('\n').slice(1)
    .map((l) => { const m = l.match(/^(\d+),(in|out),([a-z_]+),(?:"[^"]*"|[^,]*),([\d.]+)$/); return m ? { side: m[2], id: m[3], v: +m[4] } : null; }).filter(Boolean);
  const ind = rows.find((x) => x.id === 'individuals');
  const recv = rows.filter((x) => x.side === 'in' && x.id !== 'cash_start').reduce((a, x) => a + x.v, 0);
  const n = fs.readFileSync(path.join(ROOT, 'work/build/data/fec-house-campaigns-2024-by-candidate.csv'), 'utf8').trim().split('\n').length - 1;
  const faults = [];
  // Apply 2 (B23 with B21's unit, DR-466; the data lead's contract C1 and sign-off 1): the sum from the data file, rounded
  // last, in the largest unit that leaves 1 or more before the point; S76's title keeps it in millions until chat 17
  const fig = `$${(ind.v / 1e9).toFixed(2)} billion`;
  const pct = Math.round(ind.v / recv * 100);
  const s76 = JSON.parse(fs.readFileSync(path.join(ROOT, 'work/build/chart-kit/specs/s76.json'), 'utf8'));
  // DL14-7's figures, with a stop if the data moves
  if (fig !== '$1.38 billion') faults.push(`S76's individuals line reads ${fig}, not $1.38 billion (DL14-7's $1,384.1 million in Rule 14.2's unit)`);
  if (n !== 1926) faults.push(`S76's candidates file holds ${n} campaigns, not DL14-7's 1,926`);
  if (pct !== 61) faults.push(`individuals' share of receipts is ${pct} percent, not DL14-7's 61`);
  const kick = W.kicker || JSON.parse(composed('A33 linkedin kicker', JSON.stringify(['Finding', ' · Campaign money'])));
  const head = W.headline || JSON.parse(composed('A33 linkedin headline', JSON.stringify(['House campaigns', 'their money.'])));
  const counts = pick(W.counts, 'A33 linkedin counts (DL14-7)', `given by individuals to the campaigns of all ${n.toLocaleString('en-US')} House candidates, 2023 to 2024`);
  const context = pick(W.context, 'A33 linkedin context (DL14-7)', `${pct} percent of all they took in, more than any other source`);
  const source = pick(W.source, 'A33 linkedin source (DL14-7)', 'Federal Election Commission, current campaigns file, 2023 to 2024 cycle, all House candidates. Summed by Oath & Action.');
  // C1: the band's last sentence is a run of S76's first note, so the band is read against the source line and that note
  faults.push(...phrases_faults(source, `${s76.source_line} ${(s76.notes || [])[0] || ''}`, 'A33 linkedin source line'));
  const alt = pick(W.alt, 'A33 linkedin full alt', signed(`A Newsprint card headed ${kick[0]}${kick[1]}. Headline: ${said_hl(head)} The figure ${fig}: ${counts}. ${context}. A dark band at the foot gives the source, “${source}”.`));
  const r = post_render({ id: 'a33-linkedin', platform: 'linkedin.image_portrait', kicker: kick, headline: head, b_where: 'braces', hinge_job: 'the one point the headline names',
    // the creative director's M1: with the 1 before the point mended, the figure's one-line fit would be 180 px, and the
    // card's Newsprint then reads 59.9 percent, under Rule 05.1's 60; it holds the 172 px the main session ruled
    figure: fig, counts, context, source, alt, alt_short: W.alt_short, export_name: '', name: 'band', figure_fit: true, figure_max: 172 });
  const html = `<div class="so-a33">${r.html.replace(/sp-b-keyline/g, 'a33-linkedin-b').replace(` data-oa-master="${AMP_NAME}"`, ` data-oa-master-keyline="${AMP_NAME}"`)}</div>`;
  const post = pick(W.post, 'A33 linkedin post (AL-70)', `Individuals gave the campaigns of all ${n.toLocaleString('en-US')} House candidates ${fig} in the 2023 to 2024 cycle, ${pct} percent of all the campaigns took in. Source: Federal Election Commission, current campaigns for House and Senate file, 2023 to 2024 cycle. Summed by Oath & Action.`);
  return { W, r, html, alt, post, faults, alt_short: W.alt_short || `${said_hl(head)} ${fig}, ${counts}.` };
}
function linkedin_column(F, P, card_html, cw, ch, words, col) {
  return `<div style="width:${col}px;display:grid;gap:10px">`
    + `<div class="so-row">${avatar(48).replace('class="so-av"', 'class="so-av so-av--sq"')}<div class="so-col so-ui" style="font-size:14px;line-height:20px"><span class="nm">${esc(P.name)}</span>${est_tag(PLAT(F, 'linkedin_name', 'Typed by LinkedIn'), { ground: 'white' })}</div></div>`
    + (words ? `<p class="so-ui" style="font-size:14px;line-height:20px">${esc(words).replace(/\n/g, '<br>')}</p>` : '')
    + pic(card_html, cw, ch, col)
    + part_box(PLAT(F, 'linkedin_buttons', 'LinkedIn’s buttons and counts'), { ground: 'white', style: `width:${col}px;height:36px` }) + `</div>`;
}
function a33_linkedin() {
  const g = PW23('A30'), F = g.frame, P = g.profile;
  const c = s76_card();
  const views = [{ key: 'linkedin', w: 1080, h: 1350, theme: 'light', html: c.html, alt: c.alt, alt_words: true, floor_px: FLOOR, live: c.r.live, sign_off: c.r.sign_off, judge: true,
    layers: c.r.layers.map((L) => ({ ...L, sw: chip(1080).sw })),
    export: { name: 'LinkedIn-Post-House-Campaign-Money-1080x1350', platform: 'linkedin.image_portrait', alt_short: c.alt_short, date: '20261201', carried_by: 'LinkedIn’s ALT field takes the full alt (AL-69); the post’s words carry the finding and its source' } }];
  const W33 = PW23('A33');
  views.push({ key: 'linkedin-feed', w: 1006, h: 0, measure: true, pad_bottom: 16, theme: 'light', judge: false, min_draw: 320, same_card: true,
    html: `<div class="so so--white" style="width:1006px;height:HEIGHTpx"><div data-measure="block" style="position:absolute;left:16px;top:16px;width:974px;display:flex;gap:32px;align-items:flex-start">`
      + linkedin_column(F, P, c.html.replace(/a33-linkedin-b/g, 'a33-linkedin-f1-b'), 1080, 1350, c.post, 552)
      + linkedin_column(F, P, c.html.replace(/a33-linkedin-b/g, 'a33-linkedin-f2-b'), 1080, 1350, c.post, 390) + `</div></div>`,
    alt: pick(VA(W33, 'linkedin-feed'), 'A33 linkedin-feed alt', `${c.alt} Shown whole at 4:5 in LinkedIn’s feed, at our estimate of the desktop column, 552 px, and at a 390 px phone width, each under the post’s words, with LinkedIn’s own parts as labeled boxes.`) });
  return { views, faults: c.faults };
}
function a37_linkedin(c_html, kick, head, W) {
  const g = PW23('A30'), F = g.frame, P = g.profile;
  const words = pick((W.linkedin || {}).post, 'A37 linkedin post', W.post);
  const col = (w) => `<div style="width:${w}px;display:grid;gap:10px">`
    + `<div class="so-row">${avatar(48).replace('class="so-av"', 'class="so-av so-av--sq"')}<div class="so-col so-ui" style="font-size:14px;line-height:20px"><span class="nm">${esc(P.name)}</span>${est_tag(PLAT(F, 'linkedin_name', 'Typed by LinkedIn'), { ground: 'white' })}</div></div>`
    + `<p class="so-ui" style="font-size:14px;line-height:20px">${esc(words).replace(/\n/g, '<br>')}</p>`
    + pic(c_html.replace(/sh-b-keyline/g, `a37-l${w}-b`), 1200, 630, w)
    + part_box(PLAT(F, 'linkedin_card_title', 'LinkedIn’s title line and domain, typed from the page'), { ground: 'white', style: `width:${w}px;height:52px` })
    + part_box(PLAT(F, 'linkedin_buttons', 'LinkedIn’s buttons and counts'), { ground: 'white', style: `width:${w}px;height:36px` }) + `</div>`;
  return { key: 'linkedin-card', w: 1006, h: 0, measure: true, pad_bottom: 16, theme: 'light', judge: false, min_draw: 320, same_card: true,
    html: `<div class="so so--white" style="width:1006px;height:HEIGHTpx"><div data-measure="block" style="position:absolute;left:16px;top:16px;width:974px;display:grid;gap:12px">`
      + `<div style="display:flex;gap:32px;align-items:flex-start">${col(552)}${col(390)}</div>`
      + est_tag(pick(TG(W, 'linkedin-card'), 'A37 linkedin-card', `The card whole at 1.91:1, at 552 px and 390 px: ${F.estimate}`), { ground: 'white' }) + `</div></div>`,
    alt: pick(VA(W, 'linkedin-card'), 'A37 linkedin-card alt', `A LinkedIn post linking to the chart page on business applications, as LinkedIn draws its link preview, whole at 1.91:1, at our estimate of the desktop column, 552 px, and at 390 px: the post’s words, then the page’s share image (“${kick.join(' · ')}”, “${head.join(' ')}”), LinkedIn’s title line and domain and its buttons as labeled boxes.`) };
}
