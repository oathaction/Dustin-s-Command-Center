// Substack renderer (chat 13b, Engineer S, contract ES-C1 and ES-C2): the publication's parts on Substack's Classic theme
// and the views a reader meets them in, from the design director's DD-1 (work/handoffs/phase-4/20261125_Chapter-22-23-
// Specs.md, sections 0 to 3 and 7):
//   A22  ampersand B on the Charcoal tile: the Substack logo and the avatar on X, Threads and Instagram (2.1; DD-2 9)
//   A23  the wordmark, 2,688 by 512 px, and Substack's header as a reader meets it at 1440 and 390 px (2.2, 2.4)
//   A25  the email banner, 1,100 by 220 px, and the top of a Substack email at 600 and 375 px (2.5)
//   A26  a post as a reader meets it: its first window, its chart block and its end, with S28's still (3)
//   A27  the share image with Substack's crops (2.6), drawn by share-image.mjs's Substack layout (R-5)
//   A28  the welcome page and the free and imported welcome emails, with the welcome image (2.7, 2.8)
// Every part Substack draws itself (its buttons, navigation, byline, subscribe form, footer) is a plain box with a 1 px
// hairline edge and its name in words; no platform mark is drawn (D4-21). Words: phase4_ch22_build.py --page-words all
// (contract ES-C3); A22's chapter 23 views also read phase4_ch23_build.py's. The build loop is kit-frame.mjs's.
//
// Content keys: id, type "substack", app (logo | wordmark | banner | post | share | welcome), guide, export_date,
// words_generator, plate_head, plate_line; the geometry is DD-1's, set below.
import fs from 'fs';
import path from 'path';
import { esc, mark, platform, type_css } from '../lib.mjs';
import { GEN22, GEN23, KF_CSS, OV, STILL_CSS, STILL_PX, TG, VA, build_views, chart_still, chip, composed, est_tag, page_words, part_box, pick, still_html } from './kit-frame.mjs';
import { substack_card } from './share-image.mjs';

export const type = 'substack';
const AMP = 'work/build/assets/identity/ampersand/20261229_Amp-B-Display-Master.svg';     // viewBox 93.29 by 102.69
const WMD = 'work/build/assets/identity/wordmark/20261229_Wordmark-Display-Master.svg';     // viewBox 978.31 by 108, capitals 100 (y 4 to 104)
const L3P = 'work/build/assets/identity/lockups/20261229_L3-Horizontal-Print-Master.svg';  // 1,256.49 by 218.18
// DD-3 (2.2, 2.7): the wordmark file and the welcome image draw L1. Apply 3b (FE2-01, B30): the wordmark file, which
// Substack draws from a picture 12 times its size, draws the display master; so does the welcome image, a picture made at
// twice the size Substack shows it (R-C, DR-509)
const r2 = (x) => +(+x).toFixed(2);

// ------------------------------------------------------------------------------------------------------------- parts
// B on the Charcoal tile at px, 58 percent of its height (Rule 04.7), as favicon-set.mjs's app icon draws it; round: the
// circle an app cuts. Apply 3 (FE2-10, B30; Rule 04.7's row "B's position"): B stays centered left to right by its box and
// stands 2 percent of the tile's side higher, unrounded (B_RISE: 21.6 px on the 1,080 px file), since its ink sits low
// in its box; favicon-set.mjs's app icon and social.mjs's avatar() draw the same rise
const B_RISE = (px) => px / 50;
function tile(px, { round = false, radius = 0 } = {}) {
  const bh = r2(0.58 * px), bw = r2(93.29 * bh / 102.69);
  return `<div class="sb-tile" style="width:${px}px;height:${px}px${round ? ';border-radius:50%' : radius ? `;border-radius:${radius}px` : ''}">`
    + mark(AMP, { cls: 'sb-tile-b', width: bw, height: bh, red: 'signature', style: `transform:translateY(-${B_RISE(px)}px)` }) + `</div>`;
}
// the wordmark file as Substack shows it h px tall: DD-3 2.2, 3,180 by 288 px. Apply 3b (FE2-01): the display master with
// its capitals where the 24 px master's stood, 264 px tall on y 12 to 276 (so Substack still draws them 22 px tall in a
// 24 px header), which makes the mark 2,582.74 by 285.12 px; it is centered, 298.63 px of Charcoal at each side (1.13x)
const WMF_CAP = 264, WMF_K = WMF_CAP / 100;
const WMF = { w: 3180, h: 288, capy: 12, cap: WMF_CAP, mw: 978.31 * WMF_K, mh: 108 * WMF_K };
WMF.x = (WMF.w - WMF.mw) / 2; WMF.y = WMF.capy - 4 * WMF_K;
function wordmark_image(h) {
  const k = h / WMF.h;
  return `<div class="sb-wmi" style="width:${r2(WMF.w * k)}px;height:${r2(h)}px">`
    + mark(WMD, { cls: 'sb-on-ch', width: r2(WMF.mw * k), height: r2(WMF.mh * k), red: 'signature', style: `position:absolute;left:${r2(WMF.x * k)}px;top:${r2(WMF.y * k)}px` }) + `</div>`;
}
// the email banner as drawn at w px wide (the 1,100 by 220 file scaled)
function banner_image(w) {
  const k = w / 1100, mw = r2(660 * k), mh = r2(218.18 * 660 / 1256.49 * k);
  return `<div class="sb-bni" style="width:${r2(w)}px;height:${r2(220 * k)}px">`
    + mark(L3P, { cls: 'sb-on-ch', width: mw, height: mh, red: 'signature', style: `position:absolute;left:${r2(56 * k)}px;top:${r2(53 * k)}px` }) + `</div>`;
}
// the welcome image drawn w px wide: DD-3 2.7, 1,360 by 630 px on Charcoal. DD-3 drew L1 from the 24 px master at 3.2
// times, 707.2 by 76.8 px, centered. Apply 3b (DR-509): the display master, with its capitals and its baseline where the
// 24 px master's stood, capitals 70.4 px tall on y 279.8 to 350.2, and centered as before. The mark is then 688.73 by
// 76.03 px, with 335.63 px of Charcoal at each side where there were 326.4, and nothing else in the picture moves
const WL_CAP = 22 * 3.2, WL_K = WL_CAP / 100;
const WLF = { w: 1360, h: 630, mw: 978.31 * WL_K, mh: 108 * WL_K, y: (630 - 76.8) / 2 + 3.2 - 4 * WL_K };
WLF.x = (WLF.w - WLF.mw) / 2;
function welcome_image(w) {
  const k = w / WLF.w;
  return `<div class="sb-wli" style="width:${r2(w)}px;height:${r2(WLF.h * k)}px">`
    + mark(WMD, { cls: 'sb-on-ch', width: r2(WLF.mw * k), height: r2(WLF.mh * k), red: 'signature', style: `position:absolute;left:${r2(WLF.x * k)}px;top:${r2(WLF.y * k)}px` }) + `</div>`;
}
// research lead 2's R-1 (November 28, 2026): Substack's drawn sizes measured on live Classic publications
const MEASURED = 'measured on a live Classic publication, November 28, 2026';
const illus = (W) => `<span class="sb-illus">${esc(W.illustrative)}</span>`;
// a slot's sample words with the Illustrative label beside them (DR-302, DR-343): {{name}} in a word field
const slots = (s, W, vals) => esc(s).replace(/\{\{(\w+)\}\}/g, (m, k) => `<span data-slot="${k}">${esc(vals[k] || k)}</span> ${illus(W)}`);

// Substack's header, w px wide: the Charcoal band with the wordmark image at its left and Substack's buttons as a box at
// its right, Substack's navigation as a box on Newsprint under it (the studio's drawing; sizes the studio's estimate)
function header(w, W, nav = true) {
  const narrow = w < 600;
  // DD-3 2.4 (R-1): a 76 px bar with the wordmark at our Wordmark size, 24 px, on a desktop (the size plus 52 px,
  // measured); a 56 px bar with Substack's 20 px cap at x 12 on a phone; a post page's header is the bar alone
  const bh = narrow ? 56 : 76, wh = narrow ? 20 : 24, pad = narrow ? 12 : 25, nh = narrow ? 44 : 48;
  return `<div class="sb-head oa-surface-charcoal" style="height:${bh}px;padding:0 ${pad}px">`
    + `<div style="position:absolute;left:${pad}px;top:${(bh - wh) / 2}px">${wordmark_image(wh)}</div>`
    + part_box(W.frame.substack_buttons, { ground: 'charcoal', style: `position:absolute;right:${pad}px;top:${(bh - (narrow ? 32 : 40)) / 2}px;width:${narrow ? 150 : 220}px;height:${narrow ? 32 : 40}px;border-radius:8px` })
    + `</div>`
    + (nav ? `<div class="sb-nav" style="height:${nh}px">` + part_box(W.frame.substack_nav, { style: `width:${narrow ? w - 32 : 480}px;height:${nh - 16}px` }) + `</div>` : '');
}

// ------------------------------------------------------------------------------------------------------------- style
// One style for every Substack application (the guide's head takes one file a type); geometry sits inline
const CSS = KF_CSS + STILL_CSS + `
.sb{position:relative;box-sizing:border-box;overflow:hidden;background:var(--oa-color-surface-newsprint);color:var(--oa-color-text-primary-on-newsprint);font-kerning:normal;font-variant-ligatures:common-ligatures}
.sb p{margin:0}
.sb--white{background:var(--oa-color-surface-white);color:var(--oa-color-text-primary-on-white)}
.sb-tile{display:flex;align-items:center;justify-content:center;flex:none;overflow:hidden;background:var(--oa-component-app-icon-tile)}
.sb-tile-b{display:block;color:var(--oa-component-app-icon-accent)}
.sb-on-ch{display:block;color:var(--oa-color-text-primary-on-charcoal);--amp:var(--oa-color-identity-signature-on-charcoal);--lever:var(--oa-color-identity-signature-on-charcoal);--link:var(--oa-color-text-primary-on-charcoal)}
.sb-wmi,.sb-bni,.sb-wli{position:relative;flex:none;background:var(--oa-color-surface-charcoal)}
.sb-sizes{display:flex;align-items:flex-end;gap:32px;padding:32px}
.sb-size{display:grid;justify-items:start;align-content:end;gap:12px;flex:none}
.sb-cap{font:var(--oa-type-caption-font-weight) 13px/1.35 var(--oa-type-caption-font-family);color:var(--oa-color-text-secondary-on-newsprint)}
.sb-head{position:relative;box-sizing:border-box}
.sb-nav{display:flex;align-items:center;justify-content:center;border-bottom:1px solid var(--oa-color-border-hairline-on-newsprint)}
.sb-col{position:absolute}
.sb-body .sb-title,.sb-title{font-family:var(--oa-font-family-display);font-weight:var(--oa-font-weight-extrabold);letter-spacing:-0.01em;color:var(--oa-color-text-primary-on-newsprint)}
.sb-body .sb-sub,.sb-sub{font-family:var(--oa-font-family-reading);font-weight:var(--oa-font-weight-regular);color:var(--oa-color-text-secondary-on-newsprint)}
.sb-body p,.sb-body li{font-family:var(--oa-font-family-reading);font-weight:var(--oa-font-weight-regular);color:var(--oa-color-text-primary-on-newsprint)}
.sb-body .b{font-weight:var(--oa-font-weight-bold)}
.sb-body h2,.sb-body h3{margin:0;font-family:var(--oa-font-family-display);font-weight:var(--oa-font-weight-extrabold);letter-spacing:-0.01em;color:var(--oa-color-text-primary-on-newsprint)}
.sb-body a{color:inherit;text-decoration:underline;text-decoration-thickness:1px;text-underline-offset:0.15em}
.sb-body hr{margin:0;border:0;border-top:1px solid var(--oa-color-border-hairline-on-newsprint)}
.sb-body a.sb-btn,.sb-btn{display:inline-block;font-family:var(--oa-font-family-reading);font-weight:var(--oa-font-weight-semibold);background:var(--oa-color-action-primary-fill-on-newsprint);color:var(--oa-color-action-primary-label-on-newsprint);text-decoration:none}
.sb-img{position:relative;overflow:hidden}
.sb-capt{font-family:var(--oa-font-family-reading);font-weight:var(--oa-font-weight-regular);color:var(--oa-color-text-secondary-on-newsprint);text-align:center}
.sb-capt a{color:inherit;text-decoration:underline;text-decoration-thickness:1px}
.sb-illus{${type_css('label')};font-size:13px;padding:1px 6px;border:1px solid var(--oa-color-border-strong-on-newsprint);color:var(--oa-color-text-secondary-on-newsprint);white-space:nowrap}
.sb--white .sb-illus{border-color:var(--oa-color-border-strong-on-white);color:var(--oa-color-text-secondary-on-white)}
.sb-em{font-family:var(--oa-font-family-email-sans);color:var(--oa-color-text-primary-on-white)}
.sb-em h1{margin:0;font:var(--oa-font-weight-bold) 26px/1.25 var(--oa-font-family-email-sans);color:var(--oa-color-text-primary-on-white)}
.sb-em p{font:var(--oa-font-weight-regular) 17px/27px var(--oa-font-family-email-sans);color:var(--oa-color-text-primary-on-white)}
.sb-wl{display:grid;justify-items:center;text-align:center}
.sb-wl .d{font-family:var(--oa-font-family-reading);color:var(--oa-color-text-primary-on-newsprint)}
.sb-wl a{font-family:var(--oa-font-family-reading);font-weight:var(--oa-font-weight-semibold);color:var(--oa-color-text-secondary-on-newsprint);text-decoration:underline;text-decoration-thickness:1px}
` ;

// ------------------------------------------------------------------------------------------------------------- views
function sizes_view(spec, W, key, list, est) {
  // the tile at the sizes a platform shows it, each with its words (the generator's tags, largest first): square for
  // Substack, the circle for the others
  const round = key !== 'substack-sizes' && key !== 'linkedin-sizes';   // LinkedIn draws the logo as a square tile (F1)
  const tg = TG(W, key);
  if (Array.isArray(tg) && tg.length === list.length) list = list.map(([px, , r], i) => [px, tg[i], r]);
  else list.forEach(([, words]) => composed('A22 sizes', words));
  if (!VA(W, key)) composed(`A22 ${key} alt`, `${String(W.alt).replace(/\.?$/, '.')} ${est}`);
  const items = list.map(([px, words, radius]) => `<div class="sb-size" style="width:${Math.max(px, 150)}px">${tile(px, { round, radius })}<p class="sb-cap" data-kit-label="size">${esc(words)}</p></div>`).join('');
  const w = 32 + list.reduce((a, [px]) => a + Math.max(px, 150), 0) + 32 * (list.length - 1) + 32;
  // R-3 with BB13b-4, CD-S9 and CR-8 (chat 14b): the view as tall as its tallest item as drawn, its label measured, with
  // the row's 32 px under it as above it (the padding), so no label sits on the frame's foot
  return { key, w: Math.max(w, 560), h: 0, measure: true, pad_bottom: 0, html: `<div class="sb" style="width:${Math.max(w, 560)}px;height:HEIGHTpx"><div class="sb-sizes" data-measure="block">${items}</div></div>`,
    alt: VA(W, key) || `${String(W.alt).replace(/\.?$/, '.')} ${est}`, theme: 'light', layers: [] };
}

// chat 14 (DD-4c, AL-65): the TikTok row's overlay draws the circle TikTok cuts on its 172 px tile (the row's first, at the
// sizes row's 32 px padding) and, as information, the ads template's circle, 66/98 of the width: an ads margin, since the
// profile draws the full circle (B keeps 58 percent of the tile)
function tiktok_sizes(v, W) {
  const c = 32 + 86, sw = 1;
  v.layers = [{ kind: 'circle', cx: c, cy: c, r: 86, sw, x: 0, y: 0, w: 0, h: 0, label: pick(OV(W, 'A22', 'tiktok_circle'), 'A22 overlay', 'The circle TikTok cuts, at 172 px') },
    { kind: 'circle', cx: c, cy: c, r: r2(86 * 66 / 98), sw, x: 0, y: 0, w: 0, h: 0, label: pick(OV(W, 'A22', 'tiktok_ads'), 'A22 overlay', 'TikTok’s ads circle, 66/98 of the width: an ads margin; the profile draws the full circle') }];
  return v;
}

function logo(spec) {
  const W = page_words(GEN22).A22, W23 = page_words(GEN23).A30 || {};
  const F23 = W23.frame || {};
  const est = W.frame.estimate, mea = F23.measured || 'measured';
  const { ls, sw } = chip(1080);
  const v1080 = { key: '1080', w: 1080, h: 1080, theme: 'light', html: tile(1080), alt: pick(VA(W, '1080'), 'A22 1080 alt', `${String(W.alt).replace(/\.?$/, '.')} The file, 1,080 by 1,080 px.`),
    layers: [{ kind: 'circle', cx: 540, cy: 540, r: 540, sw, ls, x: 0, y: 0, w: 0, h: 0 },
      { kind: 'label', x: 0, y: 0, w: 0, h: 0, ls, lx: 24, ly: 24, label: pick(OV(W, 'A22', 'circle'), 'A22 overlay', 'The circle each app cuts') },
      { kind: 'solid', x: r2(540 - 569.05 / 2), y: r2(540 - B_RISE(1080) - 626.4 / 2), w: 569.05, h: 626.4, sw, ls, label: pick(OV(W, 'A22', 'b'), 'A22 overlay', 'B, 58 percent of the tile'), lx: r2(540 - 569.05 / 2), ly: r2(540 - B_RISE(1080) + 626.4 / 2 + 8) }],
    export: { name: 'Avatar-Ampersand-B-Charcoal-Tile-1080x1080', platform: 'substack.logo', also: ['x.avatar', 'threads.avatar', 'instagram.avatar', 'youtube.watermark', 'tiktok.avatar'], carried_by: CARRIED_AVATAR } };
  const S = (a, b) => `${a} px: ${b}`;
  const MEA14 = 'measured December 1, 2026';
  const views = [v1080,
    sizes_view(spec, W, 'substack-sizes', [[256, S(256, 'the size Substack asks for, at least')], [40, (`40 px with 8 px corners: Substack’s header, ${MEASURED}`), 8], [32, (`32 px with 8 px corners: the smallest Substack draws it, ${MEASURED}`), 8]], ('At 256 px, and at 40 and 32 px with the 8 px corners Substack draws.')),
    sizes_view(spec, W, 'x-sizes', [[134, S(134, `X’s profile at 1440, ${est}`)], [80, S(80, `X’s profile on a phone, ${est}`)], [40, S(40, `beside a post, ${est}`)]], ('Cut to a circle at 134, 80 and 40 px, the sizes we estimate for X.')),
    sizes_view(spec, W, 'threads-sizes', [[84, S(84, `Threads’ profile at 1440, ${mea}`)], [64, S(64, `Threads’ profile at 390, ${mea}`)], [36, S(36, `beside each post, ${mea}`)]], ('Cut to a circle at 84, 64 and 36 px, the sizes measured on Threads.')),
    // chat 14 (DD-4b to DD-4d; AL-65): YouTube's, TikTok's and LinkedIn's sizes, B's drawn height beside each
    sizes_view(spec, W, 'youtube-sizes', [[160, S(160, `the channel page at 1,440 and 1,024, ${MEA14}; B 92.8 px`)], [98, S(98, 'the size YouTube states; B 56.8 px')], [72, S(72, `the channel page at 390, ${MEA14}; B 41.8 px`)]], ('Cut to YouTube’s circle at 160, 98 and 72 px.')),
    tiktok_sizes(sizes_view(spec, W, 'tiktok-sizes', [[172, S(172, `the web profile at 1,440, ${MEA14}; B 99.8 px`)], [140, S(140, `the web profile at 390, ${MEA14}; B 81.2 px`)]], ('Cut to TikTok’s circle at 172 and 140 px.')), W),
    sizes_view(spec, W, 'linkedin-sizes', [[128, S(128, `the company page at 1,440 and 390, ${MEA14}; B 74.2 px`)], [64, S(64, `the sign-in prompt, ${MEA14}; B 37.1 px`)], [48, S(48, `the Affiliated pages list, ${MEA14}; B 27.8 px`)]], ('A square tile at 128, 64 and 48 px, as LinkedIn draws a company logo.')),
    { key: '800', w: 800, h: 800, theme: 'light', frame: false, html: tile(800), alt: pick(VA(W, '800'), 'A22 800 alt', `${String(W.alt).replace(/\.?$/, '.')} The file, 800 by 800 px, for YouTube.`), export: { name: 'Avatar-Ampersand-B-Charcoal-Tile-800x800', platform: 'youtube.avatar', date: '20261201', alt_short: (W.view_alts_short || {})['800'] || 'Oath & Action', carried_by: CARRIED_AVATAR } },
    { key: '400', w: 400, h: 400, theme: 'light', frame: false, html: tile(400), alt: pick(VA(W, '400'), 'A22 400 alt', `${String(W.alt).replace(/\.?$/, '.')} The file, 400 by 400 px, for LinkedIn.`), export: { name: 'Avatar-Ampersand-B-Charcoal-Tile-400x400', platform: 'linkedin.page_logo', date: '20261201', alt_short: (W.view_alts_short || {})['400'] || 'Oath & Action', carried_by: CARRIED_AVATAR } },
    sizes_view(spec, W, 'instagram-sizes', [[150, S(150, `Instagram’s profile at 1440, ${est}`)], [77, S(77, `Instagram’s profile on a phone, ${est}`)], [32, S(32, `beside a post, ${est}`)]], ('Cut to a circle at 150, 77 and 32 px, the sizes we estimate for Instagram.')),
  ];
  return { views, words_records: [{ generator: GEN22, id: 'A22' }, { generator: GEN23, id: 'A30:frame' }] };
}

function wordmark(spec) {
  const W = page_words(GEN22).A23;
  const { ls, sw } = chip(WMF.w);
  const capy = WMF.capy, caph = WMF.cap;   // the capitals run from y 12 to 276, as the 24 px master's did at 12 times
  const v = { key: String(WMF.w), w: WMF.w, h: WMF.h, theme: 'light', html: `<div class="sb" style="width:${WMF.w}px;height:${WMF.h}px">${wordmark_image(WMF.h)}</div>`,
    alt: pick(VA(W, String(WMF.w)), `A23 ${WMF.w} alt`, `${String(W.alt).replace(/\.?$/, '.')} The file, 3,180 by 288 px.`),
    layers: [{ kind: 'solid', x: r2(WMF.x), y: capy, w: r2(WMF.mw), h: caph, sw, ls, label: pick(OV(W, 'A23', 'capitals'), 'A23 overlay', 'Capitals, 264 px'), lx: r2(WMF.x) + 16, ly: capy + 8 },
      { x: 0, y: 0, w: r2(WMF.x), h: WMF.h, sw, ls, label: pick(OV(W, 'A23', 'sides'), 'A23 overlay', 'Clear space, 1.0x'), lx: 8, ly: WMF.h - Math.round(ls * 1.6) - 8 },
      { x: r2(WMF.x + WMF.mw), y: 0, w: r2(WMF.x), h: WMF.h, sw, ls }],
    export: { name: 'Substack-Wordmark-3180x288', platform: 'substack.wordmark', carried_by: 'The publication’s name, Oath & Action, which Substack prints as text beside it (AL-43)' } };
  const hv = (w) => {
    const narrow = w < 600, h = narrow ? 56 + 44 + 68 : 76 + 48 + 48;
    const html = `<div class="sb" style="width:${w}px;height:${h}px">${header(w, W)}`
      + est_tag(pick(TG(W, `header-${w}`), 'A23 header', narrow ? `The wordmark at Substack’s 20 px cap on a phone, in a 56 px bar: ${MEASURED}` : `Our Wordmark size, 24 px, in a 76 px bar, the size plus 52 px: the rule ${MEASURED}`), { style: `position:absolute;left:${narrow ? 16 : 24}px;bottom:16px` }) + `</div>`;
    return { key: `header-${w}`, w, h, theme: 'light', html, alt: pick(VA(W, `header-${w}`), `A23 header-${w} alt`, `Substack’s header at a ${w} px window, in Charcoal, with the Oath & Action wordmark at its left and Substack’s buttons and navigation as labeled boxes.`), layers: [] };
  };
  return { views: [v, hv(1440), hv(390)], words_records: [{ generator: GEN22, id: 'A23' }] };
}

function banner(spec) {
  const W = page_words(GEN22).A25;
  const { ls, sw } = chip(1100);
  const mw = 660, mh = r2(218.18 * 660 / 1256.49), cap = 52.5, minw = r2(196 * 1100 / 343);
  const v = { key: '1100', w: 1100, h: 220, theme: 'light', html: `<div class="sb" style="width:1100px;height:220px">${banner_image(1100)}</div>`,
    alt: pick(VA(W, '1100'), 'A25 1100 alt', `${String(W.alt).replace(/\.?$/, '.')} The file, 1,100 by 220 px.`),
    layers: [{ x: r2(56 - cap), y: r2(53 - cap), w: r2(mw + 2 * cap), h: r2(mh + 2 * cap), sw, ls, label: pick(OV(W, 'A25', 'clear'), 'A25 overlay', 'Clear space, 1.0x'), lx: r2(56 + mw + cap + 16), ly: 16 },
      { kind: 'solid', x: 56, y: 53, w: minw, h: mh, sw, ls, label: pick(OV(W, 'A25', 'minimum'), 'A25 overlay', 'L3’s minimum at a 343 px column'), lx: r2(56 + mw + cap + 16), ly: 60 }],
    export: { name: 'Substack-Email-Banner-1100x220', platform: 'substack.email_banner', carried_by: 'The publication’s name, Oath & Action, which each email carries as text (AL-43)' } };
  const ev = (w) => {
    const bw = w < 480 ? w - 32 : w, x = w < 480 ? 16 : 0, bh = r2(220 * bw / 1100), h = r2(bh + 24 + 18 + 16 + 48 + 16 + 18 + 24);
    const html = `<div class="sb sb--white" style="width:${w}px;height:${h}px">`
      + `<div style="position:absolute;left:${x}px;top:0">${banner_image(bw)}</div>`
      + est_tag(pick(TG(W, 'email'), 'A25 email', `The banner drawn at the email’s width: ${W.frame.estimate}`), { ground: 'white', style: `position:absolute;left:${w < 480 ? 16 : 24}px;top:${r2(bh + 16)}px` })
      + part_box(W.frame.substack_byline, { ground: 'white', style: `position:absolute;left:${w < 480 ? 16 : 24}px;top:${r2(bh + 58)}px;width:${w - (w < 480 ? 32 : 48)}px;height:48px` })
      + est_tag(W.frame.substack_ground, { ground: 'white', style: `position:absolute;left:${w < 480 ? 16 : 24}px;bottom:16px` }) + `</div>`;
    return { key: `email-${w}`, w, h, theme: 'light', html, alt: pick(VA(W, `email-${w}`), `A25 email-${w} alt`, `The top of a Substack email at ${w} px, on Substack’s standard White ground: the banner across the email, then Substack’s byline as a labeled box.`), layers: [] };
  };
  return { views: [v, ev(600), ev(375)], words_records: [{ generator: GEN22, id: 'A25' }] };
}

async function post(spec) {
  const W = page_words(GEN22).A26;
  const ch = await chart_still('s28', STILL_PX, 'newsprint');
  const faults = ch.faults.map((x) => `S28: ${x}`);
  // the still: the kit's drawing at 327 px and the kit's source block under it (DL13b-1), nothing redrawn; a frame scales it to the
  // column (data-scale-wrap: the build sets the box's height to the still's times the scale)
  const still = () => still_html(ch, 'newsprint');
  // F2 and R-1: the column and body measured on November 25; the title 32 px on 36 at both widths, the subtitle 18 on 24
  // and a Heading 2 30.9 px (27.6 on a phone), measured on November 28
  const sizes = (w) => w < 600 ? { col: 358, x: 16, body: 18, lh: 28.8, title: 32, tl: 1.125, sub: 18, sl: 24, h2: 27.6, h3: 21 } : { col: 728, x: 356, body: 20, lh: 32, title: 32, tl: 1.125, sub: 18, sl: 24, h2: 30.9, h3: 24 };
  const opener = (w) => {
    const s = sizes(w), vh = w < 600 ? 844 : 900;
    const top = (w < 600 ? 56 : 76) + (w < 600 ? 24 : 48);
    const html = `<div class="sb" style="width:${w}px;height:${vh}px">${header(w, W, false)}`
      + `<div class="sb-col sb-body" style="left:${s.x}px;top:${top}px;width:${s.col}px">`
      + est_tag(pick(TG(W, 'screen'), 'A26 screen', `The bar, the wordmark and the title’s size: ${MEASURED}; the title’s face Substack’s nearest to ours (R-2)`), { style: 'margin-bottom:8px' })
      + `<p class="sb-title" style="font-size:${s.title}px;line-height:${s.tl}">${esc(W.title)}</p>`
      + `<p class="sb-sub" style="margin-top:12px;font-size:${s.sub}px;line-height:${s.sl}px">${esc(W.subtitle)}</p>`
      + part_box(W.frame.substack_byline, { style: `margin-top:20px;width:${s.col}px;height:56px` })
      + `<p class="b" style="margin-top:28px;font-size:${s.body}px;line-height:${s.lh}px">${esc(W.kicker)}</p>`
      + W.lead.map((x) => `<p style="margin-top:${r2(s.lh * 0.6)}px;font-size:${s.body}px;line-height:${s.lh}px">${esc(x)}</p>`).join('')
      + `</div></div>`;
    const { ls, sw } = chip(w);
    return { key: `${w}-screen`, w, h: vh, theme: 'light', html, screen_vh: vh, judge: false, ...page_png(W, 'A26', `${w}-screen`, w, vh, 'Substack-Post-First-Screen', 'the post’s first screen as we drew it at a 1,440 px window, opened at true size by its phone-width line (DR-332, AL13b-4)', 'Our Substack post’s first screen, as we drew it at a 1,440 px window.'),
      alt: pick(VA(W, `${w}-screen`), `A26 ${w}-screen alt`, `A Substack post’s first window at ${w} px: the Charcoal header with the wordmark, the typed title “${W.title}”, the subtitle, Substack’s byline as a labeled box, the kicker “${W.kicker}” in bold, and the lead.`),
      layers: [{ x: s.x, y: 0, w: s.col, h: vh, sw, ls, label: pick(OV(W, 'A26', 'column'), 'A26 overlay', `Substack’s column, ${s.col} px`, { col: s.col }), lx: s.x + 8, ly: vh - Math.round(ls * 1.6) - 16 }] };
  };
  const chart_block = (w) => {
    const s = sizes(w), k = s.col / STILL_PX, pad = w < 600 ? 16 : 40, fw = w < 600 ? w : s.col + 2 * pad;
    const html = `<div class="sb" style="width:${fw}px;height:HEIGHTpx"><div class="sb-col sb-body" data-measure="block" style="left:${pad}px;top:32px;width:${s.col}px">`
      + `<p style="font-size:${s.body}px;line-height:${s.lh}px"><span class="b">${esc(W.evidence[0])}</span> · ${esc(W.evidence[1])}</p>`
      + `<h3 style="margin-top:12px;font-size:${s.h3}px;line-height:1.25">${esc(W.chart_title)}</h3>`
      + `<p style="margin-top:12px;font-size:${s.body}px;line-height:${s.lh}px">${esc(W.measure)}</p>`
      + (ch.spec.reading_guide ? `<p style="margin-top:12px;font-size:${s.body}px;line-height:${s.lh}px">${esc(ch.spec.reading_guide)}</p>` : '')
      + `<div class="sb-img" data-measure="img" data-scale-wrap="${k}" style="margin-top:${w < 600 ? 20 : 28}px;width:${s.col}px"><div style="width:${STILL_PX}px;transform:scale(${k});transform-origin:0 0">${still()}</div></div>`
      + `<p class="sb-capt" style="margin-top:12px;font-size:${w < 600 ? 14 : 15}px;line-height:1.5">${esc(W.caption)} <a>${esc(W.table_link)}</a></p>`
      + ((ch.spec.notes || [])[1] ? `<p style="margin-top:${r2(s.lh * 0.8)}px;font-size:${s.body}px;line-height:${s.lh}px">${esc(ch.spec.notes[1])}</p>` : '')
      + `</div></div>`;
    const { ls, sw } = chip(fw);
    return { key: `${w}-chart`, w: fw, h: 0, theme: 'light', html, measure: true, judge: false,
      alt: pick(VA(W, `${w}-chart`), `A26 ${w}-chart alt`, `The chart block of a Substack post at ${w} px: the evidence line, the chart’s title as a heading, its measure line, S28’s still at the column’s width, and the caption with the source line and a link to the chart’s table.`),
      layers_fn: (H, img_top) => [{ x: pad, y: 0, w: s.col, h: H, sw, ls, label: pick(OV(W, 'A26', 'column'), 'A26 overlay', `Substack’s column, ${s.col} px`, { col: s.col }), lx: pad + 8, ly: 4 },
        { kind: 'solid', x: pad, y: img_top, w: s.col, h: s.col, sw, ls, label: pick(OV(W, 'A26', 'square'), 'A26 overlay', 'Substack’s 1:1 limit'), lx: pad + 8, ly: img_top + 8 }] };
  };
  const end = (w) => {
    const s = sizes(w);
    const html = `<div class="sb" style="width:${w}px;height:HEIGHTpx"><div class="sb-col sb-body" data-measure="block" style="left:${s.x}px;top:32px;width:${s.col}px">`
      + `<h2 style="font-size:${s.h2}px;line-height:1.2">${esc(W.section_head)}</h2>`
      + W.body.map((x) => `<p style="margin-top:16px;font-size:${s.body}px;line-height:${s.lh}px">${esc(x)}</p>`).join('')
      + `<hr style="margin-top:32px">`
      + `<p class="b" style="margin-top:32px;font-size:${s.body}px;line-height:${s.lh}px">${esc(W.step)}</p>`
      + `<p style="margin-top:20px;text-align:center"><a class="sb-btn" style="padding:12px 24px;font-size:${s.body - 2}px;line-height:24px">${esc(W.ask)}</a></p>`
      + `<p style="margin-top:28px;font-size:${s.body}px;line-height:${s.lh}px">${esc(W.signoff)}</p>`
      + part_box(W.frame.substack_buttons, { style: `margin-top:32px;width:${s.col}px;height:48px` })
      + `</div></div>`;
    const { ls, sw } = chip(w);
    return { key: `${w}-end`, w, h: 0, theme: 'light', html, measure: true, judge: false,
      alt: pick(VA(W, `${w}-end`), `A26 ${w}-end alt`, `The end of a Substack post at ${w} px: a section head, a paragraph, Substack’s divider, the step in bold, one Charcoal button with the ask, the tagline “${W.signoff}”, and Substack’s buttons as a labeled box.`),
      layers_fn: (H) => [{ x: s.x, y: 0, w: s.col, h: H, sw, ls, label: pick(OV(W, 'A26', 'column'), 'A26 overlay', `Substack’s column, ${s.col} px`, { col: s.col }), lx: s.x + 8, ly: 4 }] };
  };
  // the still itself, for the export: 327 px wide, drawn at 1,456 px (Substack serves up to w_1456, F2; DL13b-1)
  const sv = { key: 'still', w: STILL_PX, h: 0, scale: 1456 / STILL_PX, theme: 'light', frame: false, measure: true, floor_px: +(13 * 1456 / 358).toFixed(2),
    pad_bottom: 0, html: `<div class="sb" style="width:${STILL_PX}px;height:HEIGHTpx"><div data-measure="block">${still()}</div></div>`, alt: ch.spec.alt,
    export: { name: 'Substack-Post-Chart-S28-1456xHEIGHT', platform: 'substack.post_chart' } };
  // R-6 with CD-S3 (the design director, chat 14b): chapter 22's opener shows the post's phone screen ended 24 px under its
  // last whole paragraph, beside the email's (A29 375-opener)
  const o390 = opener(390);
  const op = { ...o390, key: '390-opener', crop_para: true, layers: [], export: undefined,
    alt: pick(VA(W, '390-opener'), 'A26 390-opener alt', `${String(o390.alt).replace(/\.$/, '')}, to its last whole paragraph on a phone’s first screen.`) };
  delete op.export;
  return { views: [opener(1440), o390, op, chart_block(1440), chart_block(390), end(390), sv], kit_css: ch.css, faults, words_records: [{ generator: GEN22, id: 'A26' }] };
}

function share(spec) {
  const W = page_words(GEN22).A27;
  const c = substack_card({ kicker: W.kicker, headline: W.headline }, { id: 'a27' });
  const { ls, sw } = chip(1200);
  const L = (k, lab, ly, lx, kind = 'edge') => ({ kind, x: c.crops[k][0], y: c.crops[k][1], w: c.crops[k][2], h: c.crops[k][3], sw: 2, ls, label: pick(OV(W, 'A27', k), 'A27 overlay', lab), lx, ly });
  // R-7 with CR-12 (the design director's vocabulary, chat 14b): each of several crops a solid edge (a size); the square
  // every crop keeps a dashed edge (where our words stay)
  const layers = [L('landscape', 'Landscape, 16:9', 8, 48, 'solid'), L('square', 'Square, 630 by 630, Top Posts', 8, 293, 'edge'), L('thumbnail', 'Thumbnail, 3:2', 400, 136, 'solid'), L('portrait', 'Portrait, 9:16, the Share Center only', 590, 431, 'solid')];
  const v = { key: '1200', w: 1200, h: 630, theme: 'light', html: c.html, layers, live: [c.live[0], 0, c.live[2], 630], floor_px: c.floor_px, sign_off: c.sign_off, judge: true,
    alt: pick(VA(W, '1200'), 'A27 1200 alt', `Substack’s share image, 1,200 by 630 px, on Newsprint: the kicker “${W.kicker.join(' · ')},” the headline “${W.headline.join(' ').replace('{B}', 'and')},” and a Charcoal band with the Oath & Action wordmark and the lockmark, all inside the centered square every crop keeps.`),
    alt_words: false, export: { name: 'Substack-Share-Image-1200x630', platform: 'substack.social_preview', carried_by: 'The post’s title, which a feed shows as text beside the image (AL-43)' } };
  // the crops at the sizes a reader meets them in Substack's lists (the studio's guesses): the square at 160 px, the
  // landscape at 360 px, each the card drawn whole and cut by its box
  const crop = (k, shown, words) => {
    const [x, , cw] = c.crops[k], sc = shown / cw, ch_ = r2(630 * sc);
    // DQ-3 (chat 14): the crop draws the share image's file as Substack's lists show it, so the guide reads it as an image
    return `<div class="sb-size" style="width:${shown}px"><div class="sb-crop" style="position:relative;width:${shown}px;height:${ch_}px;overflow:hidden;outline:1px solid var(--oa-color-border-hairline-on-newsprint)"><div style="position:absolute;left:${r2(-x * sc)}px;top:0;width:1200px;height:630px;transform:scale(${r2(sc * 100000) / 100000});transform-origin:0 0">${c.html.replace(/a27-b-keyline/g, `a27-${k}-b-keyline`)}</div></div>`
      + `<p class="sb-cap" data-kit-label="size">${esc(words)}</p></div>`;
  };
  // CD-M2 with CR-1 (chat 14b): each crop's item as wide as the crop, so its label wraps under it, and the view as tall as
  // its tallest item, so neither crop nor label is cut
  const crops = { key: 'crops', w: 640, h: 0, measure: true, pad_bottom: 0, theme: 'light', same_card: true,
    html: `<div class="sb" style="width:640px;height:HEIGHTpx"><div class="sb-sizes" data-measure="block">${crop('square', 160, pick(TG(W, 'square'), 'A27 crops', `The square crop at 160 px: ${page_words(GEN22).A27.frame.estimate}`))}${crop('landscape', 360, pick(TG(W, 'landscape'), 'A27 crops', `The landscape crop at 360 px: ${page_words(GEN22).A27.frame.estimate}`))}</div></div>`,
    alt: pick(VA(W, 'crops'), 'A27 crops alt', 'Substack’s share image cut to its square crop at 160 px and its landscape crop at 360 px, the sizes we estimate for Substack’s lists; every word and mark stays whole in both.'), layers: [] };
  return { views: [v, crops], words_records: [{ generator: GEN22, id: 'A27' }] };
}

function welcome(spec) {
  const W = page_words(GEN22).A28;
  const { ls, sw } = chip(1200);
  const v = { key: 'welcome-image', w: WLF.w, h: WLF.h, theme: 'light', frame: false, html: `<div class="sb" style="width:${WLF.w}px;height:${WLF.h}px">${welcome_image(WLF.w)}</div>`,
    alt: W.alt, export: { name: 'Substack-Welcome-Image-1360x630', platform: 'substack.welcome_image', carried_by: 'The publication’s name and the welcome page’s own text, which Substack prints beside it (AL-43)' } };
  const page = (w) => {
    // DD-3 2.7: Substack's box, 680 by 315 px at 1440 by 900; the phone's column, 358 px wide, 165.8 px tall
    const vh = w < 600 ? 844 : 900, img = w < 600 ? w - 32 : 680, col = w < 600 ? w - 32 : 680;
    const html = `<div class="sb" style="width:${w}px;height:${vh}px"><div class="sb-wl" style="position:absolute;left:${(w - col) / 2}px;top:${w < 600 ? 56 : 96}px;width:${col}px;gap:24px">`
      + welcome_image(img)
      + est_tag(pick(TG(W, 'page'), 'A28 page', `The image in Substack’s box, ${img} by ${r2(WLF.h * img / WLF.w)} px: ${MEASURED}`, { w: img, h: r2(WLF.h * img / WLF.w) }))
      + `<p class="d" style="font-size:${w < 600 ? 18 : 20}px;line-height:1.5">${esc(W.description)}</p>`
      + part_box(W.frame.substack_form, { style: `width:${col}px;height:56px` })
      + `<a style="font-size:15px;line-height:24px">${esc(W.skip)}</a>`
      + `</div></div>`;
    return { key: String(w), w, h: vh, theme: 'light', html, judge: false, ...page_png(W, 'A28', String(w), w, vh, 'Substack-Welcome-Page', 'the welcome page as we drew it at a 1,440 px window, opened at true size by its phone-width line (DR-332, AL13b-4)', 'Our Substack welcome page, as we drew it at a 1,440 px window.'),
      alt: pick(VA(W, String(w)), `A28 ${w} alt`, `Substack’s welcome page at ${w} px, on Newsprint: the welcome image with the wordmark on Charcoal, the reader promise “${W.description}”, Substack’s subscribe form as a labeled box, and the skip link “${W.skip}”.`, { w: img, h: r2(WLF.h * img / WLF.w) }), layers: [] };
  };
  const email = (kind, w) => {
    const E = W[kind], x = w < 480 ? 16 : 24, vh = w < 480 ? 667 : 760, bw = w < 480 ? w - 32 : w;
    const vals = { signup_place: E.signup_place };
    const html = `<div class="sb sb--white" style="width:${w}px;height:${vh}px">`
      + `<div style="position:absolute;left:${w < 480 ? 16 : 0}px;top:0">${banner_image(bw)}</div>`
      + `<!--clip-->` + `<div class="sb-em" data-clip-above-label style="position:absolute;left:${x}px;top:${r2(220 * bw / 1100 + 28)}px;width:${w - 2 * x}px">`
      + `<h1>${esc(E.heading)}</h1>`
      + E.body.map((p) => `<p style="margin-top:16px">${slots(p, W, vals)}</p>`).join('')
      + `<p style="margin-top:16px">${esc(E.signoff)}</p>`
      + part_box(W.frame.substack_footer, { ground: 'white', style: `margin-top:28px;width:${w - 2 * x}px;height:56px` })
      + `</div><!--/clip-->` + est_tag(W.frame.substack_ground, { ground: 'white', style: `position:absolute;right:${x}px;bottom:12px` }) + `</div>`;
    return { key: `${kind}-${w}`, w, h: vh, theme: 'light', html, judge: false, clip_above_label: true,
      alt: pick(VA(W, `${kind}-${w}`), `A28 ${kind}-${w} alt`, `The ${kind === 'free' ? 'free' : 'imported'} welcome email’s first window at ${w} px, in Substack’s template on its standard White ground: the banner, the heading “${E.heading}”, ${E.body.length} paragraphs and the tagline, then Substack’s footer as a labeled box.`), layers: [] };
  };
  return { views: [page(1440), page(390), email('free', 600), email('free', 375), email('imported', 600), email('imported', 375), v],
    words_records: [{ generator: GEN22, id: 'A28' }] };
}

// DR-379 (Apply 2, FE13-04; DR-465): a chart still from a producer's own content file: type "substack" with "app":
// "still" and the chart's id (README.md, "A chart still for a post"). It is the chart kit's own drawing at its 327 px phone
// form with the kit's own source block under it, nothing redrawn and no word typed, exported 1,456 px wide for Substack's
// post body (substack.post_chart: at most 1,456 px wide, never taller than wide). A form taller than wide is set whole on
// a square ground, centered, so Substack shows all of it (the fit pass in build() measures it and sets the ground); if its
// words would then read under 13 px in Substack's 358 px phone column, the floor check stops it
const COL_390 = 358;
async function still(spec) {
  if (!spec.chart) return { views: [], faults: ['a still names its chart by its chart kit id ("chart": "s05")'], words_records: [] };
  const id = String(spec.chart).toLowerCase(), ground = spec.ground === 'charcoal' ? 'charcoal' : 'newsprint';
  const ch = await chart_still(id, STILL_PX, ground);
  const faults = ch.faults.map((x) => `${id.toUpperCase()}: ${x}`);
  const name = spec.export_name || `Substack-Post-Chart-${id.toUpperCase()}`;
  const sv = { key: 'still', w: STILL_PX, h: 0, scale: 1456 / STILL_PX, theme: 'light', frame: false, measure: true, floor_px: +(13 * 1456 / COL_390).toFixed(2),
    pad_bottom: 0, still_fit: true, alt: ch.spec.alt,
    html: `<div class="sb" style="width:${STILL_PX}px;height:HEIGHTpx${ground === 'charcoal' ? ';background:var(--oa-color-surface-charcoal)' : ''}"><div data-measure="block" data-still style="width:${STILL_PX}px;margin:0 auto">${still_html(ch, ground)}</div></div>`,
    export: { name: `${name}-1456xHEIGHT`, platform: 'substack.post_chart' } };
  return { views: [sv], kit_css: ch.css, faults, words_records: [] };
}
// a still is laid out once at 327 px; where it stands taller than wide, its view takes a square ground as wide as the
// still is tall, with the still centered on it, and the export's scale follows, so the file is 1,456 px wide and square
async function fit_still(browser, args) {
  const { fonts, tokens, dir, r } = args;
  for (const v of r.views.filter((x) => x.still_fit)) {
    const pf = path.join(dir, `fit-${v.key}.html`);
    fs.writeFileSync(pf, `<!doctype html><html lang="en"><head><meta charset="utf-8"><style>${fonts}</style><style>${tokens}</style><style>${r.kit_css || ''}</style><style>html,body{margin:0}${r.css}</style></head>`
      + `<body><div class="oa-app-art" style="position:relative;width:${v.w}px">${v.html.replace('height:HEIGHTpx', 'height:auto')}</div></body></html>`);
    const p = await browser.newPage({ viewport: { width: v.w, height: 2000 } });
    await p.goto('file://' + pf, { waitUntil: 'load' });
    await p.evaluate(() => document.fonts.ready);
    const h = await p.evaluate(() => document.querySelector('[data-still]').getBoundingClientRect().height);
    await p.close();
    const side = Math.ceil(h - 0.001);
    console.log(`  ${args.spec.id} still: ${v.w} by ${Math.round(h * 100) / 100} px on the layout${side > v.w ? `, taller than wide, so set on a ${side} px square ground` : ''}`);
    if (side <= v.w) continue;
    v.html = v.html.replace(`<div class="sb" style="width:${v.w}px`, `<div class="sb" style="width:${side}px`);
    v.w = side; v.scale = 1456 / side;
    if (side > COL_390) args.r.faults = [...(args.r.faults || []), `still: the chart’s phone form with its source block is ${side} px tall on the ${STILL_PX} px layout; on the square ground Substack needs, its 13 px words would read ${(13 * COL_390 / side).toFixed(1)} px in the ${COL_390} px phone column, under 13 (Rule 22.6). A form up to ${COL_390} px tall fits`];
  }
}

const APPS = { logo, wordmark, banner, post, share, welcome, still };

export async function render(spec) {
  const f = APPS[spec.app];
  if (!f) throw new Error(`${spec.id}: no Substack application "${spec.app}" (${Object.keys(APPS).join(', ')})`);
  const out = await f(spec);
  // one style for the type: the Substack card's rules ride with every Substack plate, whichever is drawn last
  const card_css = substack_card({ kicker: ['', ''], headline: [''] }).css;
  return { id: spec.id, type, css: CSS + card_css, kit_css: out.kit_css || '', views: out.views, faults: out.faults || [],
    words_records: out.words_records, words_from: GEN22, switch_words: spec.switch_words || 'Show the safe areas',
    plate: { head: spec.plate_head, line: spec.plate_line } };
}

// R-4 (the design director, chat 14b; AL13b-4): a page view at a 1,440 px window exports as a PNG for its phone-width line to
// open at true size, with the view's alt pair (AL14-9); the short alt is the editor's (view_alts_short), a stand-in till then
function page_png(W, id, key, w, h, name, note, short) {
  if (w !== 1440) return {};
  return { export: { name: `${name}-${w}x${h}`, date: '20261202', platform: null, note, alt_short: pick((W.view_alts_short || {})[key], `${id} ${key} alt_short`, short) } };
}
// AL14-9 (chat 14b): the avatar files a platform shows with no alt field name what carries their words (AL-69)
const CARRIED_AVATAR = 'The account’s name, Oath & Action (AL-69)';
// R-1 with BB13b-1, CD-M1 and CR-3 (the design director, chat 14b): a welcome email's first window ends its words at the
// last whole line whose foot sits 16 px or more above the "Substack's standard ground" label; the label stays where it is.
// Each such view is laid out once, the first line too low found, and the words' box cut just above it
async function clip_above_label(browser, args) {
  const { fonts, tokens, dir, r } = args;
  for (const v of r.views.filter((x) => x.clip_above_label)) {
    const pf = path.join(dir, `clip-${v.key}.html`);
    fs.writeFileSync(pf, `<!doctype html><html lang="en"><head><meta charset="utf-8"><style>${fonts}</style><style>${tokens}</style><style>${r.kit_css || ''}</style><style>html,body{margin:0}${r.css}</style></head>`
      + `<body><div class="oa-app-art" style="position:relative;width:${v.w}px;height:${v.h}px;overflow:hidden">${v.html}</div></body></html>`);
    const p = await browser.newPage({ viewport: { width: v.w, height: v.h } });
    await p.goto('file://' + pf, { waitUntil: 'load' });
    await p.evaluate(() => document.fonts.ready);
    // the words end at the first character whose line foot passes the limit, at its line's start: the text node is cut
    // there and every later node in the box taken out, so the frame holds only the words it shows
    const html = await p.evaluate(() => {
      const box = document.querySelector('[data-clip-above-label]'), lab = document.querySelector('[data-kit-label="estimate"]');
      if (!box || !lab) return null;
      const limit = lab.getBoundingClientRect().top - 16;
      const nodes = [];
      const w = document.createTreeWalker(box, NodeFilter.SHOW_TEXT | NodeFilter.SHOW_ELEMENT);
      for (let n = w.nextNode(); n; n = w.nextNode()) nodes.push(n);
      let hit = null;
      for (const n of nodes) {
        if (n.nodeType === 1) { if (n.matches('[data-kit-label]') && n.getBoundingClientRect().bottom > limit) { hit = { el: n }; break; } continue; }
        const t = n.textContent;
        for (let i = 0; i < t.length; i++) {
          if (!t[i].trim()) continue;
          const rg = document.createRange(); rg.setStart(n, i); rg.setEnd(n, i + 1);
          const r = rg.getBoundingClientRect();
          if (r.height > 0.5 && r.bottom > limit) {
            // back to the start of this character's line
            let j = i; const top = r.top;
            while (j > 0) { const r2 = document.createRange(); r2.setStart(n, j - 1); r2.setEnd(n, j); const q = r2.getBoundingClientRect(); if (q.height > 0.5 && q.top < top - 1) break; j -= 1; }
            hit = { node: n, at: j }; break;
          }
        }
        if (hit) break;
      }
      if (!hit) return null;
      const cut_after = (el) => { for (let e = el; e && e !== box; e = e.parentNode) while (e.nextSibling) e.parentNode.removeChild(e.nextSibling); };
      if (hit.el) { const prev = hit.el; cut_after(prev); prev.parentNode.removeChild(prev); }
      else { hit.node.textContent = hit.node.textContent.slice(0, hit.at).replace(/\s+$/, ''); cut_after(hit.node); }
      // a paragraph left empty goes too
      box.querySelectorAll('p').forEach((p) => { if (!p.textContent.trim()) p.remove(); });
      return box.outerHTML;
    });
    await p.close();
    if (html) v.html = v.html.replace(/<!--clip-->[\s\S]*?<!--\/clip-->/, html);
  }
}

export async function build(args) {
  await clip_above_label(args.browser, args);
  await fit_still(args.browser, args);
  const out = await build_views(args);
  const { r, spec, o, manifest } = args;
  if (o.export) for (const v of r.views) {
    if (!v.export || !v.export.carried_by) continue;
    for (const e of manifest.files.filter((x) => x.spec === spec.id && x.view === v.key)) e.carried_by = v.export.carried_by;
  }
  return out;
}
