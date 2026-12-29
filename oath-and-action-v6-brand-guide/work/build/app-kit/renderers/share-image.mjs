// Share preview renderer (chat 11, contract C6): the website's link-preview card, the Open Graph image, at the size of the
// specifications table's row (website.share_preview, 1200 by 630 px). Layout from the page specs' section 8
// (work/handoffs/phase-4/20261121_Web-Page-Specs.md): the identity proofs' link-preview card (s-proofs-social) on Newsprint
// with a Charcoal foot band, the card's one dark panel. The kicker at the H3 style's 32 px, its lead in the text's ink and its
// tail in the secondary ink; the headline at the title style's 110 px, line height 0.95, where {B} would set ampersand B as
// its "and" in the card's one working red, with Rule 05.3's keyline inside it on Newsprint (DR-330); in the band, the wordmark's display master 44 px tall at the left, centered on the
// sign-off, and Rule 08.2's sign-off at the right, the lockmark's smooth display master at 96 px (Apply 3b: C1, DR-492), its
// box on whole pixels, in the dark card's paints (the links take the nodes' color).
//
// Content keys: id, type "share-image", platform (default website.share_preview), band (the foot band's height, default
// 200), export_name, plate_head, plate_line; words (kicker [lead, tail], headline [lines], alt) from the chapter generator's
// key for this id (DD-3), or from the content file itself.
import { esc, mark, pair_r, platform, type_css } from '../lib.mjs';   // B26 (Apply 3b; Spec 17b, R15): pair_r() sets the r alone in each title, section and figure line this renderer draws
import { words } from './web-site.mjs';
import { keyline } from './hinge-keyline.mjs';

export const type = 'share-image';
const AMP_DISPLAY = 'work/build/assets/identity/ampersand/20261229_Amp-B-Display-Master.svg';
const WORDMARK = 'work/build/assets/identity/wordmark/20261229_Wordmark-Display-Master.svg';
const LOCKD = 'work/build/assets/identity/lockmark/20261229_Lockmark-Smooth-Display-Master.svg';
const M = 72;           // the margin on every side
const SIGN = 96;        // Rule 08.2: the smooth display master at 96 px
const KICK = 32;        // the H3 style at 32 px
const HL = 110;         // the title style at 110 px
const WM_H = 44;        // the wordmark's display master, 44 px tall

export function render(spec) {
  const w = spec.kicker ? spec : words()[spec.id];
  const row = platform(spec.platform || 'website.share_preview');
  const W = row.width, H = row.height, BAND = spec.band || 200;
  const sign_x = W - M - SIGN, sign_y = H - M - SIGN;
  const wm_w = +(398.57 * WM_H / 44).toFixed(2), wm_y = Math.round(sign_y + SIGN / 2 - WM_H / 2);
  const cap = 0.7275 * HL;
  const bw = +(93.29 * cap / 100).toFixed(2), bh = +(102.69 * cap / 100).toFixed(2);
  // chat 13b (DR-330): the card is Newsprint, so a hinge headline's B takes Rule 05.3's keyline
  const B = keyline(mark(AMP_DISPLAY, { cls: 'sh-b', width: bw, height: bh, label: 'and', red: 'working', attrs: `data-red-job="${esc(spec.hinge_job || 'the one point the headline names')}"` }), 'sh-b-keyline', { style: 'title', size: HL });
  const wm = mark(WORDMARK, { cls: 'sh-wm', width: wm_w, height: WM_H, label: 'Oath & Action', red: 'signature' });
  const sign = mark(LOCKD, { cls: 'sh-sign', width: SIGN, height: SIGN, red: 'signature', attrs: 'data-oa-sign-off="lockmark-smooth-display-at-96"' });
  const line = (s) => `<span class="ln">${s.split('{B}').map((x) => esc(x).replace(/ /g, '&nbsp;')).join(B)}</span>`;
  const css = `
.sh{position:relative;width:${W}px;height:${H}px;box-sizing:border-box;overflow:hidden;background:var(--oa-color-surface-newsprint);color:var(--oa-color-text-primary-on-newsprint);font-kerning:normal;font-variant-ligatures:common-ligatures}
.sh p{margin:0}
.sh-k{position:absolute;left:${M}px;top:${M}px;${type_css('h3', { size: `${KICK}px` })};color:var(--oa-color-text-primary-on-newsprint);white-space:nowrap}
.sh-k .t{color:var(--oa-color-text-secondary-on-newsprint)}
.sh-hl{position:absolute;left:${M}px;top:131px;width:${W - 2 * M}px;${type_css('title', { size: `${HL}px`, lh: '0.95' })};color:var(--oa-color-text-primary-on-newsprint)}
.sh-hl .ln{display:block;white-space:nowrap}
.sh-b{display:inline-block;vertical-align:-1.08px;color:var(--oa-color-palette-pillar-red)}
.sh-band{position:absolute;left:0;top:${H - BAND}px;width:${W}px;height:${BAND}px}
.sh-wm{position:absolute;left:${M}px;top:${wm_y}px;color:var(--oa-color-text-primary-on-charcoal);--amp:var(--oa-color-identity-signature-on-charcoal);--lever:var(--oa-color-identity-signature-on-charcoal);--link:var(--oa-color-text-primary-on-charcoal);--line:var(--oa-color-text-primary-on-charcoal)}
.sh-sign{position:absolute;left:${sign_x}px;top:${sign_y}px;color:var(--oa-color-text-primary-on-charcoal);--lever:var(--oa-color-identity-signature-on-charcoal);--link:var(--oa-color-text-primary-on-charcoal);--line:var(--oa-color-text-primary-on-charcoal)}
`;
  const html = `<div class="sh" data-oa-application="${esc(spec.id)}">`
    + `<p class="sh-k">${esc(w.kicker[0])}${w.kicker[1] ? `<span class="t"> · ${esc(String(w.kicker[1]).replace(/^\s*·\s*/, ''))}</span>` : ''}</p>`
    + `<p class="sh-hl">${pair_r(w.headline.map(line).join(''), 'title')}</p>`
    + `<div class="sh-band oa-surface-charcoal"></div>`
    + wm + sign + `</div>`;
  const layers = [{ x: M, y: M, w: W - 2 * M, h: H - 2 * M, label: 'Margin, 72 px', lx: M, ly: 24 }];
  return {
    id: spec.id, type, w: W, h: H, unit: 'px', css, html, layers, alt: w.alt, alt_short: w.alt,
    live: [M, M, W - 2 * M, H - 2 * M], floor_px: KICK, panel: '.sh-band',
    sign_off: { x: sign_x, y: sign_y, size: SIGN, ground: 'charcoal' },
    exports: [{ kind: 'png', name: spec.export_name, platform: row.id, theme: 'light', viewport: [W, H] }],
    plate: { head: spec.plate_head, line: spec.plate_line, feed_px: 500 },
    meta: { 'og:image:width': String(W), 'og:image:height': String(H), 'og:image:alt': w.alt },
  };
}

// Chat 13b (Engineer S, R-5; DD-1 section 2.6): Substack's share image, a second layout beside A09's, drawn by the same
// parts (the H3 kicker, a section-style headline whose {B} takes the card's one working red with DR-330's keyline, the
// Charcoal foot band, the wordmark's display master and Rule 08.2's 96 px sign-off). Every word and mark sits inside the
// centered 630 by 630 square that Substack's square, landscape and thumbnail crops all keep (the row's safe area). Its
// classes take the prefix ss-, so A09's rules (sh-) never meet them on the guide's page. A09's render() is unchanged.
// w: { kicker: [lead, tail], headline: [line, ...] }; opts: { id (for the keyline's ids), hinge_job }
export function substack_card(w, { id = 'ss', hinge_job = 'the one point the headline names' } = {}) {
  const row = platform('substack.social_preview');
  const W = row.width, H = row.height;
  const sq = (W - row.safe_area.width) / 2;            // the safe square's left edge, 285
  const IN = 24, X = sq + IN, TW = row.safe_area.width - 2 * IN;   // words from 309, 582 px wide
  const KS = 40, HS = 80, BAND_Y = 444, SIGN_X = sq + row.safe_area.width - IN - SIGN, SIGN_Y = 462;
  const cap = 0.7275 * HS;
  const bw = +(93.29 * cap / 100).toFixed(2), bh = +(102.69 * cap / 100).toFixed(2);
  const B = keyline(mark(AMP_DISPLAY, { cls: 'ss-b', width: bw, height: bh, label: 'and', red: 'working', attrs: `data-red-job="${esc(hinge_job)}"` }), `${id}-b-keyline`, { style: 'section', size: HS })
    .replace(' data-oa-master=', ' data-oa-master-keyline=');
  const wm_w = +(398.57 * WM_H / 44).toFixed(2), wm_y = Math.round(SIGN_Y + SIGN / 2 - WM_H / 2);
  const wm = mark(WORDMARK, { cls: 'ss-wm', width: wm_w, height: WM_H, label: 'Oath & Action', red: 'signature' });
  const sign = mark(LOCKD, { cls: 'ss-sign', width: SIGN, height: SIGN, red: 'signature', attrs: 'data-oa-sign-off="lockmark-smooth-display-at-96"' });
  const line = (s) => `<span class="ln">${s.split('{B}').map((x) => esc(x).replace(/ /g, '&nbsp;')).join(B)}</span>`;
  const css = `
.ss{position:relative;width:${W}px;height:${H}px;box-sizing:border-box;overflow:hidden;background:var(--oa-color-surface-newsprint);color:var(--oa-color-text-primary-on-newsprint);font-kerning:normal;font-variant-ligatures:common-ligatures}
.ss p{margin:0}
.ss-k{position:absolute;left:${X}px;top:48px;${type_css('h3', { size: `${KS}px`, lh: '1.08' })};color:var(--oa-color-text-primary-on-newsprint);white-space:nowrap}
.ss-k .t{color:var(--oa-color-text-secondary-on-newsprint)}
.ss-hl{position:absolute;left:${X}px;top:115px;width:${TW}px;${type_css('section', { size: `${HS}px`, lh: '1.03' })};color:var(--oa-color-text-primary-on-newsprint)}
.ss-hl .ln{display:block;white-space:nowrap}
.ss-b{display:inline-block;vertical-align:${+(-1.08 * HS / 110).toFixed(3)}px;color:var(--oa-color-palette-pillar-red)}
.ss-band{position:absolute;left:0;top:${BAND_Y}px;width:${W}px;height:${H - BAND_Y}px}
.ss-wm{position:absolute;left:${X}px;top:${wm_y}px;color:var(--oa-color-text-primary-on-charcoal);--amp:var(--oa-color-identity-signature-on-charcoal)}
.ss-sign{position:absolute;left:${SIGN_X}px;top:${SIGN_Y}px;color:var(--oa-color-text-primary-on-charcoal);--lever:var(--oa-color-identity-signature-on-charcoal);--link:var(--oa-color-text-primary-on-charcoal);--line:var(--oa-color-text-primary-on-charcoal)}
`;
  const html = `<div class="ss" data-oa-application="${esc(id)}">`
    + `<p class="ss-k">${esc(w.kicker[0])}${w.kicker[1] ? `<span class="t"> · ${esc(String(w.kicker[1]).replace(/^\s*·\s*/, ''))}</span>` : ''}</p>`
    + `<p class="ss-hl">${pair_r(w.headline.map(line).join(''), 'section')}</p>`
    + `<div class="ss-band oa-surface-charcoal"></div>`
    + wm + sign + `</div>`;
  // Substack's crops on a 1,200 by 630 card, centered on the focal point (DD-1 section 2.6, the row substack.social_preview)
  const crops = { square: [sq, 0, row.safe_area.width, H], landscape: [(W - 1120) / 2, 0, 1120, H], thumbnail: [(W - 945) / 2, 0, 945, H], portrait: [(W - 354) / 2, 0, 354, H] };
  return { id, w: W, h: H, css, html, crops, live: [X, 0, TW, H], safe: crops.square, floor_px: KS, sign_off: { x: SIGN_X, y: SIGN_Y, size: SIGN, ground: 'charcoal' }, platform: row.id };
}
