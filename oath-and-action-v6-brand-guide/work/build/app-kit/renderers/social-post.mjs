// Social post renderer (DR-297, chat 10): a one-figure Explainer card on Newsprint with a Charcoal foot band that holds the
// source line and Rule 08.2's 96 px sign-off. Layout from work/handoffs/phase-4/20261121_Kit-Sample-Specs.md, section 1;
// sizes from the platform row the content file names (instagram.portrait for the studio sample: 1080 by 1350 px).
// render(spec) returns the application at true size as static markup with its CSS, its overlay layers and its exports.
import { esc, mark, pair_r, platform, safe_boxes, type_css } from '../lib.mjs';   // B26 (Apply 3b; Spec 17b, R15): pair_r() sets the r alone in each title, section and figure line this renderer draws
import { keyline } from './hinge-keyline.mjs';

export const type = 'social-post';
const AMP_DISPLAY = 'work/build/assets/identity/ampersand/20261229_Amp-B-Display-Master.svg';
// Apply 3b (C1, DR-492): the 96 px sign-off draws the lockmark's smooth display master, with no crisp edges
const LOCKD = 'work/build/assets/identity/lockmark/20261229_Lockmark-Smooth-Display-Master.svg';
const M = 64;          // the margin on every side (--oa-space-800, S95's card_margin)
const SIGN = 96;       // Rule 08.2's sign-off: the smooth display master at 96 px, its box on whole pixels (DR-211, DR-492)
const GAP = 32;        // between the source line and the sign-off (--oa-space-400)
const FLOOR = 36;      // every word at 36 px or more (Rule 14.141; R4-4)
// Apply 2 (B05, DR-466; the design director's Spec 3.1): our name on a card is L1, the wordmark's display master, drawn
// 456 px wide (so a 360 px feed draws it at L1's 152 px minimum) and 50.34 px tall, with Rule 03.3's clear space, 48 px,
// kept on every side; a band that takes it grows by 98 px (50.34 + 48, to the whole pixel). social.mjs and document.mjs
// draw the same mark on their own cards
export const WORDMARK = 'work/build/assets/identity/wordmark/20261229_Wordmark-Display-Master.svg';
export const WM = { w: 456, h: 50.34, clear: 48, add: 98 };
// the wordmark on a ground: its letters in the text's ink and its ampersand in the signature red (no ampersand moment,
// Rule 04.2); cls carries the ground's tokens
export const wordmark = (cls, style = '') => mark(WORDMARK, { cls, width: WM.w, height: WM.h, label: 'Oath & Action', red: 'signature', ...(style ? { style } : {}) });
// Apply 2 (B23, FE9-08; Spec 3.8): a figure that says figure_fit sets at the largest whole px size from 106 to 240 at
// which it holds one line of the live box. The size is taken from the figure's measured width (social.mjs's build lays
// it out at FIG_MAX and writes the size in), never from a count of characters
export const FIG_MAX = 240, FIG_MIN = 106;
// Apply 2 (the creative director's M1): the figure style sets tabular figures, whose "1" stands in a full figure's width,
// so before a point it leaves a hole wider than a word space ("$1 .38"). In a fitted figure a 1 that stands before a point
// or a comma takes the font's own proportional 1; every other figure keeps the style's tabular drawing, so a figure with
// no such pair ("274", "30") is written and drawn as before. The proportional 1 alone leaves 15 px to the point at 172 px;
// its tracking, -0.055em in place of the style's -0.03em, closes the pair to the 10 or 11 px the other figures keep
// A content file may hold its figure under the fit's size (figure_max, px), where the card's Newsprint share needs it;
// the size written here is the figure's ceiling, and the fit pass sets the size under it
export const fig_html = (t) => pair_r(esc(t).replace(/1(?=[.,]\d)/g, '<span class="sp-fig-1">1</span>'), 'figure');

export function render(spec) {
  const row = platform(spec.platform);
  const W = row.width, H = row.height;
  const cap = 0.7275 * 110;                         // ampersand B's cap height at the headline's 110 px
  const bw = +(93.29 * cap / 100).toFixed(2), bh = +(102.69 * cap / 100).toFixed(2);
  // chat 13b (DR-330): the card is Newsprint, so its hinge headline's B takes Rule 05.3's keyline; Apply 3b (C6, DR-497): in
  // the title style, which the floor keeps red
  const B = keyline(mark(AMP_DISPLAY, { cls: 'sp-b', width: bw, height: bh, label: 'and', red: 'working',
    attrs: `data-red-job="${esc(spec.hinge_job)}"` }), 'sp-b-keyline', { style: 'title', size: 110 });
  // the sign-off: the smooth display master's own paints set to tokens for a dark ground (Rule 08.2's dark card: the links
  // take the nodes' color), as the chart kit's social card paints it, its box on whole pixels
  const sign = mark(LOCKD, { cls: 'sp-sign', width: SIGN, height: SIGN, red: 'signature',
    attrs: 'data-oa-sign-off="lockmark-smooth-display-at-96"' });
  // Apply 2: a content file opts in (name: 'band', figure_fit: true), so A01, the approved sample, draws as it did
  const named = spec.name === 'band', fit = spec.figure_fit === true;
  const css = `
.sp{position:relative;width:${W}px;height:${H}px;box-sizing:border-box;overflow:hidden;background:var(--oa-color-surface-newsprint);color:var(--oa-color-text-primary-on-newsprint);font-kerning:normal;font-variant-ligatures:common-ligatures}
.sp p{margin:0}
.sp-top{position:absolute;left:${M}px;top:${M}px;width:${W - 2 * M}px}
.sp-k{font-family:var(--oa-type-h3-font-family);font-style:normal;font-weight:800;font-size:${FLOOR}px;line-height:1.08;letter-spacing:-0.01em;color:var(--oa-color-text-primary-on-newsprint)}
.sp-k .s{color:var(--oa-color-text-secondary-on-newsprint)}
.sp-hl{margin-top:40px !important;${type_css('title', { size: '110px' })};color:var(--oa-color-text-primary-on-newsprint)}
.sp-hl .ln{display:block;white-space:nowrap}
.sp-b{display:inline-block;vertical-align:-1.08px;color:var(--oa-color-palette-pillar-red)}
.sp-fig{margin-top:80px !important;${type_css('figure', { size: '104px' })};color:var(--oa-color-text-primary-on-newsprint)}
.sp-what{margin-top:16px !important;font-family:var(--oa-type-body-font-family);font-weight:600;font-size:${FLOOR}px;line-height:47px;color:var(--oa-color-text-primary-on-newsprint)}
.sp-ctx{margin-top:8px !important;font-family:var(--oa-type-body-font-family);font-weight:400;font-size:${FLOOR}px;line-height:47px;color:var(--oa-color-text-primary-on-newsprint)}
.sp-band{position:absolute;left:0;right:0;bottom:0;box-sizing:border-box;padding:${M}px ${M}px ${M}px ${M}px;background:var(--oa-color-surface-charcoal);color-scheme:dark}
.sp-src{width:${W - 2 * M - SIGN - GAP}px;font-family:var(--oa-type-body-font-family);font-weight:400;font-size:${FLOOR}px;line-height:47px;color:var(--oa-color-text-secondary-on-charcoal)}
.sp-sign{position:absolute;left:${W - M - SIGN}px;top:${H - M - SIGN}px;color:var(--oa-color-text-primary-on-charcoal);--link:var(--oa-color-text-primary-on-charcoal);--lever:var(--oa-color-identity-signature-on-charcoal)}
` + (named ? `.sp-band--named{padding-top:${M + WM.add}px}
.sp-wm{position:absolute;left:${M}px;top:${M}px;color:var(--oa-color-text-primary-on-charcoal);--amp:var(--oa-color-identity-signature-on-charcoal)}
` : '') + (fit ? `.sp-fig--fit{margin-top:64px !important;white-space:nowrap}
.sp-fig-1{font-variant-numeric:proportional-nums;letter-spacing:-0.055em}
` : '');
  const html = `<div class="sp" data-oa-application="${esc(spec.id)}">`
    + `<div class="sp-top">`
    + `<p class="sp-k">${esc(spec.kicker[0])}<span class="s">${esc(spec.kicker[1])}</span></p>`
    // CE1 (chat 14b): a content file that says b_where "braces" sets B only where a line holds {B}, so a plain headline draws
    // with no B; without it (A01, chat 10's sample, approved) B joins the two lines as before
    + (spec.b_where === 'braces'
      ? `<p class="sp-hl">${pair_r(spec.headline.map((l) => `<span class="ln">${/\{B\}/.test(l) ? esc(l).replace(/ /g, '&nbsp;').replace('{B}', B) : esc(l)}</span>`).join(''), 'title')}</p>`
      : `<p class="sp-hl">${pair_r(`<span class="ln">${esc(spec.headline[0])}</span><span class="ln">${B}&nbsp;${esc(spec.headline[1]).replace(/ /g, '&nbsp;')}</span>`, 'title')}</p>`)
    + (fit ? `<p class="sp-fig sp-fig--fit" data-fit="fig" style="font-size:${Math.min(FIG_MAX, +spec.figure_max || FIG_MAX)}px">${fig_html(spec.figure)}</p>` : `<p class="sp-fig">${pair_r(esc(spec.figure), 'figure')}</p>`)
    + `<p class="sp-what">${esc(spec.counts)}</p>`
    + `<p class="sp-ctx">${esc(spec.context)}</p>`
    + `</div>`
    + (named ? `<div class="sp-band sp-band--named">${wordmark('sp-wm')}<p class="sp-src">${esc(spec.source)}</p></div>` : `<div class="sp-band"><p class="sp-src">${esc(spec.source)}</p></div>`)
    + sign
    + `</div>`;
  // the overlay's layers: the margin, and the grid's centered crop from the platform row's safe area
  const box = safe_boxes(row, W, H).safe;
  // each name sits where no word does: the margin's in the top margin, the crop's in the card's rest above the band
  const layers = [{ x: M, y: M, w: W - 2 * M, h: H - 2 * M, label: 'Margin, 64 px', lx: M, ly: 11 }];
  if (box) layers.push({ x: box[0], y: box[1], w: box[2], h: box[3], kind: 'shade', label: 'Profile grid crop, 3:4, centered', lx: M, ly: 840 });
  return {
    id: spec.id, type, w: W, h: H, unit: 'px', css, html, layers, alt: spec.alt, alt_short: spec.alt_short,
    // what the export checks read: the live box no word or mark may leave, and the floor every word keeps
    live: [M, M, W - 2 * M, H - 2 * M], floor_px: FLOOR, panel: '.sp-band',
    sign_off: { x: W - M - SIGN, y: H - M - SIGN, size: SIGN },
    exports: [{ kind: 'png', name: spec.export_name, platform: spec.platform, theme: 'light', viewport: [W, H] }],
    plate: { head: spec.plate_head, line: spec.plate_line, feed_px: 390 },
  };
}
