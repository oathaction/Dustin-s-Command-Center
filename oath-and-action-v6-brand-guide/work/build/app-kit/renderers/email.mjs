// Working email renderer (chat 13b, Engineer S, contract ES-C1 and ES-C2): A29, one complete email for any sender other
// than Substack (DR-343), from the design director's DD-1 section 6 and the accessibility lead's AL-26 to AL-37:
//   the file      one HTML document built for mail apps (nested layout tables with role="presentation", inline styles,
//                 a 600 px body that holds at 375 px, the system stack and no web font, alt text on every image, a dark
//                 treatment under prefers-color-scheme and [data-ogsc]), and its plain-text part, built from the same
//                 word fields; its images (S29's still and its Charcoal twin, the masthead's L3, the footer's lockmark,
//                 the hinge divider's B and its twin) as PNGs beside it
//   the captures  the file itself in Chromium at 600 and 375 px, light, dark and with every image refused
//   the frames    the same document drawn for the guide's plates: its inline styles as classes (email.css), its images as
//                 the masters and the chart kit's own drawing inline (a frame loads no file), the dark and phone rules by
//                 a class on the frame's root, since a media query inside a frame reads the guide's window; the build
//                 proves every word of each frame sits where the file draws it (Tested)
// Every color in the file is the hex value lib.token_value() reads from its token at build (DD-1 section 0); a frame uses
// the tokens themselves. Words: phase4_ch22_build.py --page-words all, entry A29 (contract ES-C3); slots per DD-1 6.6.
import fs from 'fs';
import path from 'path';
import { esc, mark, token_value } from '../lib.mjs';
import { GEN22, KF_CSS, OV, STILL_CSS, STILL_PX, VA, build_views, self_close, chart_still, chip, composed, page_words, pick, still_html } from './kit-frame.mjs';

export const type = 'email';
// Apply 3b (C1, DR-492; FE2-01): each picture is made at twice size, which counts as a denser screen. The masthead's picture
// draws L3's print lockup 48 px tall (276.43 px wide), at the left of its 282 by 48 px box; the footer's lockmark draws the
// smooth small master, with no crisp edges. B's 24 px master in the hinge divider is unchanged
const L3P = 'work/build/assets/identity/lockups/20261229_L3-Horizontal-Print-Master.svg';   // viewBox 0 -55.09 1256.49 218.18
const L3P_W = +(1256.49 * 48 / 218.18).toFixed(2);
// The design director's L1 (Apply 3b, the look at stage 2): the lockmark is nested at x 1038.31 of the lockup's units, so with
// the lockup 48 px tall its field starts 228.43 px from the left and its vertical links fall across pixel edges; a 1x mail
// client then draws each as two gray columns. The lockup is drawn 0.57 px to the right, so the field starts at x 229 of 282
// and every link lands on whole pixels; by a transform, since the browser sets a margin of 0.57 px on a whole pixel. No master changes. It comes out again if the lockmark's place in the master moves (DD3b-1)
const L3P_DX = +(229 - 1038.31 * 48 / 218.18).toFixed(2);
const LOCKS = 'work/build/assets/identity/lockmark/20261229_Lockmark-Smooth-Small-Master.svg';   // 24 by 24
const AMP24 = 'work/build/assets/identity/ampersand/20261028_Amp-B-24px-Master.svg';            // 21 by 24
const FILE = 'Email-Working-Issue';

// ------------------------------------------------------------------------------------------------------------- style
// Each style a name; an element takes names and one-off spacing. In the file every name is written inline (with its
// class, for the head's rules); in a frame, as its class alone, with these declarations in email.css. {c:TOKEN} is a color
// and {ff}/{fq} the email's faces: the file writes the token's value, a frame the token.
const STY = {
  f: 'font-family:{ff}', np: 'background-color:{c:--oa-color-surface-newsprint}', chb: 'background-color:{c:--oa-color-surface-charcoal}',
  t1: 'color:{c:--oa-color-text-primary-on-newsprint}', t2: 'color:{c:--oa-color-text-secondary-on-newsprint}',
  tn: 'color:{c:--oa-color-text-primary-on-charcoal}', td: 'color:{c:--oa-color-text-secondary-on-charcoal}',
  cap: 'font-size:14px;line-height:21px', lab: 'font-size:13px;line-height:18px;font-weight:700;letter-spacing:0.06em;text-transform:uppercase',
  h: 'font-size:26px;line-height:1.2;font-weight:700', body: 'font-size:17px;line-height:27px', small: 'font-size:15px;line-height:24px',
  b: 'font-weight:700', m0: 'margin:0', a: 'text-decoration:underline;text-decoration-thickness:1px;text-underline-offset:2px',
  box: 'display:inline-block;padding:10px 0;line-height:24px',
  hr: 'border-top:1px solid {c:--oa-color-palette-stone};font-size:0;line-height:0',
  hl: 'border-bottom:1px solid {c:--oa-color-identity-hinge-divider-on-newsprint};font-size:0;line-height:0',
  ask: 'display:inline-block;padding:12px 16px;font-size:19px;line-height:24px;font-weight:700;text-decoration:none;background-color:{c:--oa-color-action-ask-fill-on-newsprint};color:{c:--oa-color-action-ask-label-on-newsprint};border:1px solid {c:--oa-color-border-strong-on-newsprint}',
  ill: 'font-size:13px;line-height:18px;font-weight:700;letter-spacing:0.06em;text-transform:uppercase;padding:0 4px;border:1px solid {c:--oa-color-text-secondary-on-newsprint};color:{c:--oa-color-text-secondary-on-newsprint}',
  illd: 'font-size:13px;line-height:18px;font-weight:700;letter-spacing:0.06em;text-transform:uppercase;padding:0 4px;border:1px solid {c:--oa-color-text-secondary-on-charcoal};color:{c:--oa-color-text-secondary-on-charcoal}',
  img: 'display:block;border:0;height:auto',
};
// the dark treatment (DD-1 6.5, AL-30 a), the same declarations under the query and [data-ogsc] in the file, under the
// frame's class in a frame
const DARK = {
  np: 'background-color:{c:--oa-color-surface-charcoal}', t1: 'color:{c:--oa-color-text-primary-on-charcoal}', t2: 'color:{c:--oa-color-text-secondary-on-charcoal}',
  a: 'color:{c:--oa-color-text-primary-on-charcoal}', hl: 'border-bottom-color:{c:--oa-color-identity-hinge-divider-on-charcoal}',
  mh: 'border-bottom:1px solid {c:--oa-color-palette-stone}', pn: 'border:1px solid {c:--oa-color-palette-stone}',
  ask: 'border-color:{c:--oa-color-surface-charcoal}', ill: 'border-color:{c:--oa-color-text-secondary-on-charcoal};color:{c:--oa-color-text-secondary-on-charcoal}',
  'oa-l': 'display:none', 'oa-d': 'display:block;max-height:none;overflow:visible',
};
// under 480 px (DD-1 6.1): 16 px of padding, the top line's two cells stacked, the lead's 32 px top, the panel's 20 px
const PHONE = { pad: 'padding-left:16px;padding-right:16px', stack: 'display:block;width:100%;text-align:left', top: 'padding-top:32px', pnp: 'padding:20px' };

function fill(decl, mode) {
  return decl.replace(/\{c:(--oa-[a-z0-9-]+)\}/g, (m, t) => (mode === 'file' ? token_value(t).toUpperCase() : `var(${t})`))
    .replace(/\{ff\}/g, mode === 'file' ? token_value('--oa-font-family-email-sans').replace(/"/g, '') : 'var(--oa-font-family-email-sans)');
}
const rules = (map, mode, pre, imp) => Object.entries(map).map(([k, d]) => `${pre}.${k.startsWith('oa-') ? k : 'e-' + k}{${fill(d, mode).split(';').filter(Boolean).map((x) => x + (imp ? '!important' : '')).join(';')}}`).join('');

// ------------------------------------------------------------------------------------------------------------- the email
// One document in either mode. mode: 'file' (inline styles, images by file) or 'frame' (classes, images drawn inline).
// o: { images (file names and sizes), still (frame: the still's markup and height), cw (frame: content width), dark,
//      off (frame: images refused) }
function email(W, mode, o) {
  const F = mode === 'file';
  const at = (names, extra = '', more = '') => {
    const ks = names.split(' ').filter(Boolean);
    const cls = ks.map((k) => (k.startsWith('oa-') ? k : `e-${k}`)).join(' ') + (more ? ' ' + more : '');
    const st = F ? ks.filter((k) => STY[k]).map((k) => fill(STY[k], 'file')).join(';') + (extra ? (ks.some((k) => STY[k]) ? ';' : '') + extra : '') : extra;
    return ` class="${cls}"${st ? ` style="${st}"` : ''}`;
  };
  const T = (attrs = '') => `<table role="presentation" cellpadding="0" cellspacing="0" border="0"${attrs}>`;
  const ill = (dark = false) => `<span${at(dark ? 'f illd' : 'f ill')}>${esc(W.illustrative)}</span>`;
  const slot = (name, words, label = true, dark = false) => `<!-- slot: ${name}; replace with your sending service's merge tag --><span data-slot="${name}">${esc(words)}</span>${label ? ' ' + ill(dark) : ''}`;
  const D = W.docket, L = W.lead, X = W.last, FT = W.footer, IM = W.images;
  const U = o.urls;
  // an image: the file's <img> with its alt styled for the images-off case (AL-28); in a frame, the master or the chart
  // kit's drawing at the image's size, or with images refused, the alt where the image stood
  const img = (key, alt, alt_style, cls = '', extra = '') => {
    // PR-S5 (chat 14b): a guide frame leaves out the twin its treatment hides (display:none, no space), about 30,000 bytes
    // of chapter 22 no reader meets; the file keeps both, for the reader's own mail app to choose
    if (!F && cls === (o.dark ? 'oa-l' : 'oa-d')) return '';
    const im = o.images[key];
    if (F) return `<img src="${esc(im.file)}" width="${im.w}" height="${im.h}" alt="${esc(alt)}"${at(`img ${alt_style}`, `width:100%;max-width:${im.w}px${extra}`, cls)}>`;
    if (o.off) return alt ? `<span${at(`img ${alt_style}`, `width:100%;max-width:${im.w}px;aspect-ratio:${im.w}/${im.h}${extra}`, cls)}>${esc(alt)}</span>` : `<span${at('img', `width:${im.w}px;max-width:100%;aspect-ratio:${im.w}/${im.h}${extra}`, cls)}></span>`;
    return `<span${at('img', `width:100%;max-width:${im.w}px${extra}`, cls)} data-img="${key}">${im.draw(o)}</span>`;
  };
  const pad = (top, bottom, extra = '') => `padding:${top}px 24px ${bottom}px 24px${extra}`;
  const kick = (k) => { const [a, ...b] = Array.isArray(k) ? k : String(k).split(' · '); return `<p${at('f lab t1 m0')}>${esc(a)}${b.length ? `<span${at('t2')}> · ${esc(b.join(' · '))}</span>` : ''}</p>`; };
  const P = (t, names = 'f body t1 m0', extra = '') => `<p${at(names, extra)}>${t}</p>`;
  const linkp = (words, url, slotname, names = 'f body t1 a') => `<p${at('f body t1 m0')}>${slotname ? `<!-- slot: ${slotname}; replace with your sending service's merge tag -->` : ''}<a href="${esc(url)}"${at(`${names} box`)}>${esc(words)}</a></p>`;
  // CD-S4 (chat 14b): a docket number kept whole on its line ("FDA-2025-N-" broke from "2699." at 375 px), by an inline
  // block, since the file's own check bars white-space:nowrap (AL-30 e)
  const whole = (t) => esc(t).replace(/\b([A-Z]{2,6}-\d{4}-[A-Z]{1,3}-\d{3,6})\b/g, '<span style="display:inline-block">$1</span>');
  const rows = [];
  // the top line: the date at the left, the web version at the right; under 480 px stacked, the link second
  rows.push(`<tr><td${at('np pad', pad(12, 12))}>${T(' width="100%"')}<tr>`
    + `<td${at('stack f cap t2', 'text-align:left;vertical-align:middle')}>${esc(W.date)}</td>`
    + `<td${at('stack f cap', 'text-align:right;vertical-align:middle')}><!-- slot: web_version_url; replace with your sending service's merge tag --><a href="${esc(U.web_version_url)}"${at('f cap t1 a box')}>${esc(W.web_link)}</a></td>`
    + `</tr></table></td></tr>`);
  // the masthead: L3 on Charcoal, 88 px (DD-1 6.2)
  rows.push(`<tr><td${at('chb pad mh', pad(20, 20))}>${img('masthead', IM.masthead || 'Oath & Action', 'f tn', '', ';font-size:17px;line-height:24px;font-weight:700')}</td></tr>`);
  // the lead story
  const chart = `<p${at('f small t1 m0')}><span${at('b')}>${esc(L.evidence[0])}</span> · ${esc(L.evidence[1])}</p>`
    + `<p${at('f body t1 b m0', 'padding-top:8px')}>${esc(L.chart_title)}</p>`
    + `<p${at('f small t2 m0', 'padding-top:8px')}>${esc(L.measure)}</p>`
    + (o.guide ? `<p${at('f small t2 m0', 'padding-top:8px')}>${esc(o.guide)}</p>` : '')
    + `<div style="height:16px;font-size:0;line-height:0">&nbsp;</div>`
    + img('chart', L.alt, 'f small t1', 'oa-l') + img('chart_dark', L.alt, 'f small t1', 'oa-d', ';display:none;max-height:0;overflow:hidden;mso-hide:all')
    + `<p${at('f cap t2 m0', 'padding-top:8px')}>${esc(L.source)}</p>`
    + linkp(L.table_link, U.table_url, 'table_url', 'f cap t1 a');
  rows.push(`<tr><td${at('np pad top', pad(40, 0))}>`
    + kick(L.kicker)
    + `<h1${at('f h t1 m0', 'padding-top:8px')}>${esc(L.headline)}</h1>`
    + P(esc(L.dek), 'f body t1 m0', 'padding-top:12px;padding-bottom:24px')
    + chart
    + L.body.map((x, i) => P(esc(x), 'f body t1 m0', `padding-top:${i ? 16 : 24}px`)).join('')
    + `<div style="padding-top:8px">${linkp(L.link, U.piece_url, 'piece_url')}</div>`
    + `</td></tr>`);
  // the divider: Rule 12.1's hairline, 24 px above and below
  rows.push(`<tr${F ? '' : ' data-oa-section="last story"'}><td${at('np pad', pad(24, 24))}>${T(' width="100%"')}<tr><td${at('hr')}>&nbsp;</td></tr></table></td></tr>`);
  // the last story: the record, the panel, the hinge divider, the step and the ask
  const [k1, ...k2] = String(X.kicker).split(' · ');
  rows.push(`<tr><td${at('np pad', pad(0, 40))}>`
    + kick([k1, ...k2])
    + `<h2${at('f h t1 m0', 'padding-top:8px')}>${esc(X.headline)}</h2>`
    + X.record.map((x, i) => P(esc(x), 'f body t1 m0', `padding-top:${i ? 16 : 12}px`)).join('')
    + `<div style="padding-top:24px">${T(' width="100%"')}<tr><td${at('chb pn pnp', 'padding:24px')}>`
    + `<p${at('f lab td m0')}>${whole(X.panel_label)}</p><p${at('f body tn b m0', 'padding-top:8px')}>${esc(X.panel_fact)}</p></td></tr></table></div>`
    + `<div style="padding-top:24px">${T(' width="100%"')}<tr>`
    + `<td style="vertical-align:top">${T(' width="100%"')}<tr><td${at('hl', 'height:12px')}>&nbsp;</td></tr><tr><td style="height:12px;font-size:0;line-height:0">&nbsp;</td></tr></table></td>`
    + `<td style="width:48px;vertical-align:top">${img('divider', IM.divider || '', 'f small t1', 'oa-l')}${img('divider_dark', IM.divider || '', 'f small t1', 'oa-d', ';display:none;max-height:0;overflow:hidden;mso-hide:all')}</td>`
    + `<td style="vertical-align:top">${T(' width="100%"')}<tr><td${at('hl', 'height:12px')}>&nbsp;</td></tr><tr><td style="height:12px;font-size:0;line-height:0">&nbsp;</td></tr></table></td>`
    + `</tr></table></div>`
    + P(whole(X.step), 'f body t1 b m0', 'padding-top:24px').replace('<p ', '<p data-part="step" ')
    + `<div style="padding-top:16px">${T('')}<tr><td><!-- slot: step_url; the record's own page --><a href="${esc(D.comment_url)}"${at('f ask')}>${esc(X.ask)}</a></td></tr></table></div>`
    + `</td></tr>`);
  // the footer (DD-3 6.2): on Newsprint under a 1 px Stone hairline, 32 px above and below; Rule 08.2's row with the lockmark
  // on Newsprint (its Charcoal twin in the dark treatment), the tagline in the primary ink, the lines in the secondary ink,
  // the links in the primary ink, underlined, each its own 44 px row
  const why = esc(FT.why).replace(/\{\{signup_place\}\}/, () => slot('signup_place', FT.signup_place, true));
  const flink = (words, url, name) => `<p${at('f cap t2 m0')}><!-- slot: ${name}; replace with your sending service's merge tag --><a href="${esc(url)}"${at('f cap t1 a box')}>${esc(words)}</a></p>`;
  rows.push(`<tr${F ? '' : ' data-oa-section="footer"'}><td${at('np pad', pad(0, 32))}>${T(' width="100%"')}<tr><td${at('hr')}>&nbsp;</td></tr></table>`
    + `<div style="padding-top:32px">${T('')}<tr><td style="width:24px;vertical-align:middle">${img('lockmark', IM.lockmark || '', 'f t1', 'oa-l')}${img('lockmark_dark', IM.lockmark || '', 'f t1', 'oa-d', ';display:none;max-height:0;overflow:hidden;mso-hide:all')}</td>`
    + `<td style="width:12px;font-size:0;line-height:0">&nbsp;</td><td${at('f small t1', 'vertical-align:middle;max-width:260px')}>${esc(FT.tagline)}</td></tr></table></div>`
    + `<p${at('f cap t2 m0', 'padding-top:24px')}>${why}</p>`
    + `<p${at('f cap t2 m0', 'padding-top:8px')}>${slot('sender_name', FT.sender, false)}, ${slot('postal_address', FT.postal_address, true)}</p>`
    + `<div style="padding-top:8px">${flink(FT.unsubscribe, U.unsubscribe_url, 'unsubscribe_url')}${flink(FT.preferences, U.preferences_url, 'preferences_url')}${flink(W.web_link, U.web_version_url, 'web_version_url')}</div>`
    + `</td></tr>`);
  const body = `<div lang="en" dir="ltr"${at('np', 'margin:0;padding:0')}>`
    // AL13b-5 (chat 14b): the outer table takes class e-np in the file too, so the dark treatment reaches a reading pane
    // wider than 600 px and leaves no Newsprint gutters beside the Charcoal column
    + `${T(` width="100%"${F ? ` class="e-np" style="${fill(STY.np, 'file')}"` : ` class="e-np"`}`)}<tr><td align="center" style="padding:0">`
    + (F ? `<!--[if mso]><table role="presentation" width="600" cellpadding="0" cellspacing="0" border="0"><tr><td><![endif]-->` : '')
    + `${T(' style="width:100%;max-width:600px;margin:0 auto"')}${rows.join('')}</table>`
    + (F ? `<!--[if mso]></td></tr></table><![endif]-->` : '')
    + `</td></tr></table></div>`;
  if (!F) return body;
  const head_css = `@media (max-width:480px){${rules(PHONE, 'file', '', true)}}`
    + `@media (prefers-color-scheme:dark){body{${fill(DARK.np, 'file')}!important}${rules(DARK, 'file', '', true)}}`
    + rules(DARK, 'file', '[data-ogsc] ', true)
    + `a[x-apple-data-detectors]{color:inherit!important;text-decoration:none!important}`;
  return `<!DOCTYPE html>
<html lang="en" dir="ltr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="color-scheme" content="light dark">
<meta name="supported-color-schemes" content="light dark">
<meta name="x-apple-disable-message-reformatting">
<title>${esc(W.subject)}</title>
<style>${head_css}</style>
</head>
<body style="margin:0;padding:0;${fill(STY.np, 'file')}">
<div style="display:none;max-height:0;overflow:hidden;mso-hide:all">${esc(W.preview)}</div>
<!-- slot: image_base; every image's src names a file beside this one: host them together and write their folder in front of each name -->
${body}
</body>
</html>
`;
}

// the plain-text part (DD-1 6.1, AL-31): the same words in the same order, each paragraph one line, each link its words, a
// colon and its address, the chart as its title, its finding, its source line and its table's address
function plain(W, U, guide = null) {
  const L = W.lead, X = W.last, FT = W.footer, D = W.docket, ILL = `(${W.illustrative})`;
  // ED2-NF1 (DR-308, AL-31): an address on the stand-in domain carries the Illustrative label, as the HTML's worded slots do
  U = Object.fromEntries(Object.entries(U).map(([k, u]) => [k, String(u).startsWith(`https://${W.address}`) ? `${u} ${ILL}` : u]));
  const k = (x) => (Array.isArray(x) ? x.join(' · ').replace(/ · ·/, ' ·') : x);
  const out = [W.date, `${W.web_link}: ${U.web_version_url}`, '',
    k(L.kicker), L.headline, '', L.dek, '',
    `${L.evidence[0]} · ${L.evidence[1]}`, `${W.plain.chart}: ${L.chart_title}`, L.measure, ...(guide ? [guide] : []), L.alt, L.source, `${L.table_link}: ${U.table_url}`, '',
    ...L.body.flatMap((x) => [x, '']), `${L.link}: ${U.piece_url}`, '',
    X.kicker, X.headline, '', ...X.record.flatMap((x) => [x, '']), X.panel_label, X.panel_fact, '', X.step, `${X.ask}: ${D.comment_url}`, '',
    FT.tagline, '', FT.why.replace('{{signup_place}}', `${FT.signup_place} ${ILL}`), `${FT.sender}, ${FT.postal_address} ${ILL}`,
    `${FT.unsubscribe}: ${U.unsubscribe_url}`, `${FT.preferences}: ${U.preferences_url}`, `${W.web_link}: ${U.web_version_url}`];
  return out.join('\n').replace(/\n{3,}/g, '\n\n') + '\n';
}

// ------------------------------------------------------------------------------------------------------------- render
let STATE = null;
export async function render(spec) {
  const W = page_words(GEN22).A29;
  // DL13b-2: S29 at 327 px on Newsprint and on Charcoal, each the kit's own drawing on its ground
  const light = await chart_still('s29', STILL_PX, 'newsprint'), dark = await chart_still('s29', STILL_PX, 'charcoal');
  const faults = [...light.faults.map((x) => `S29 on Newsprint: ${x}`), ...dark.faults.map((x) => `S29 on Charcoal: ${x}`)];
  // the address slots' sample addresses (DD-1 6.6): the Illustrative stand-in domain (DR-308); the step's page is real
  const base = `https://${W.address}`;
  // the address slots (DD-1 6.6): the generator's `slots` (editor 2), on the Illustrative stand-in domain (DR-308)
  const SL = W.slots || {};
  const urls = { web_version_url: pick(SL.web_version_url, 'A29 slot', `${base}/email/2026-11-25`), piece_url: pick(SL.piece_url, 'A29 slot', `${base}/explainers/newspaper-jobs`),
    table_url: pick(SL.table_url, 'A29 slot', `${base}/charts/s29#table`), unsubscribe_url: pick(SL.unsubscribe_url, 'A29 slot', `${base}/email/unsubscribe`), preferences_url: pick(SL.preferences_url, 'A29 slot', `${base}/email/preferences`) };
  const still = (d, ground) => still_html(d, ground);
  STATE = { W, urls, light, dark, still, faults, spec };
  // the image exports first (each a view with no frame): their pixel sizes set the file's attributes
  const imgv = (key, w, h, scale, html, alt, name, ground = 'charcoal') => ({ key, w, h, scale, theme: 'light', frame: false, alt: alt || '',
    html: `<div class="em-pic oa-surface-${ground}" style="width:${w}px;height:${h}px">${html}</div>`, measure: h === 0, pad_bottom: 0,
    export: { name, platform: null, expect: null, note: 'an image of the working email; no row of the specifications table covers it yet (Request R-S1)' } });
  const l3 = mark(L3P, { cls: 'em-mk', width: L3P_W, height: 48, red: 'signature', style: `transform:translateX(${L3P_DX}px)` });
  const lk = mark(LOCKS, { cls: 'em-mk', width: 24, height: 24, red: 'signature' });
  const lkN = mark(LOCKS, { cls: 'em-mk-np', width: 24, height: 24, red: 'signature' });
  const bN = mark(AMP24, { cls: 'em-b', width: 21, height: 24, attrs: 'shape-rendering="crispEdges"' });
  const views = [
    imgv('img-masthead', 282, 48, 2, l3, W.images.masthead, 'Email-Masthead-L3-564x96'),
    imgv('img-lockmark', 24, 24, 2, lkN, '', 'Email-Footer-Lockmark-48x48', 'newsprint'),
    imgv('img-lockmark-dark', 24, 24, 2, lk, '', 'Email-Footer-Lockmark-Charcoal-48x48'),
    imgv('img-divider', 48, 24, 2, `<span style="position:absolute;left:13.5px;top:0">${bN}</span>`, '', 'Email-Hinge-Divider-B-96x48', 'newsprint'),
    imgv('img-divider-dark', 48, 24, 2, `<span style="position:absolute;left:13.5px;top:0">${bN}</span>`, '', 'Email-Hinge-Divider-B-Charcoal-96x48', 'charcoal'),
    { ...imgv('img-chart', STILL_PX, 0, 1104 / STILL_PX, `<div data-measure="block">${still(light, 'newsprint')}</div>`, W.lead.alt, 'Email-Chart-S29-1104xHEIGHT', 'newsprint'), floor_px: +(13 * 1104 / STILL_PX).toFixed(2) },
    { ...imgv('img-chart-dark', STILL_PX, 0, 1104 / STILL_PX, `<div data-measure="block">${still(dark, 'charcoal')}</div>`, W.lead.alt, 'Email-Chart-S29-Charcoal-1104xHEIGHT', 'charcoal'), floor_px: +(13 * 1104 / STILL_PX).toFixed(2) },
  ];
  return { id: spec.id, type, css: CSS, kit_css: light.css, views, faults, words_records: [{ generator: GEN22, id: 'A29' }], words_from: GEN22,
    switch_words: spec.switch_words || 'Show the safe areas', plate: { head: spec.plate_head, line: spec.plate_line } };
}

const CSS = KF_CSS + STILL_CSS + `
.em{position:relative;box-sizing:border-box;overflow:hidden;text-size-adjust:auto}
.em table{border-collapse:separate}
.em-pic{position:relative;overflow:hidden}
.em-mk{display:block;color:var(--oa-color-text-primary-on-charcoal);--amp:var(--oa-color-identity-signature-on-charcoal);--lever:var(--oa-color-identity-signature-on-charcoal);--link:var(--oa-color-text-primary-on-charcoal)}
.em-mk-np{display:block;color:var(--oa-color-text-primary-on-newsprint);--lever:var(--oa-color-identity-signature-on-newsprint);--link:var(--oa-color-text-primary-on-newsprint)}
.em-b{display:block;color:var(--oa-color-identity-hinge-divider)}
.em-pt{box-sizing:border-box;margin:0;padding:24px;white-space:pre-wrap;overflow-wrap:anywhere;font:var(--oa-font-weight-regular) 15px/24px var(--oa-font-family-reading);color:var(--oa-color-text-primary-on-white);background:var(--oa-color-surface-white)}
` + rules(STY, 'frame', '.em ', false) + rules(DARK, 'frame', '.em--dark ', true) + rules(PHONE, 'frame', '.em--phone ', true);

// ------------------------------------------------------------------------------------------------------------- build
// the facts of the file as Chromium draws it: every word's box, for the comparison with the frames
function file_words() {
  const out = [];
  const w = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
  for (let n = w.nextNode(); n; n = w.nextNode()) {
    const t = n.textContent.replace(/\s+/g, ' ').trim();
    if (!t || n.parentElement.closest('style, title, [style*="display:none"]')) continue;
    if (getComputedStyle(n.parentElement).display === 'none') continue;
    const r = document.createRange(); r.selectNodeContents(n);
    const rects = [...r.getClientRects()].filter((x) => x.width > 0.5).map((x) => [x.left, x.top, x.width, x.height].map((v) => Math.round(v * 2) / 2));
    if (rects.length) out.push({ text: t.slice(0, 80), rects });
  }
  return out;
}

export async function build(args) {
  const { o, browser, dir, facts, manifest, stem } = args;
  const S = STATE, W = S.W;
  // 1. the images: exports with no frame
  const first = await build_views({ ...args, r: { ...args.r, views: args.r.views } });
  const ex = Object.fromEntries(facts.views.map((v) => [v.key, v]));
  const im = (k) => ex[`img-${k}`];
  const file_of = (k) => im(k).png || `${stem(k)}.png`;
  const chart_css_h = im('chart').h;   // the still's height at 327 px
  const pxw = (k) => im(k).px;
  // 2. the file and its plain-text part
  const images = {
    masthead: { file: file_of('masthead'), w: 282, h: 48, draw: () => mark(L3P, { cls: 'em-mk', width: L3P_W, height: 48, red: 'signature', style: `transform:translateX(${L3P_DX}px)` }) },
    lockmark: { file: file_of('lockmark'), w: 24, h: 24, draw: () => `<span class="oa-surface-newsprint" style="display:block;width:24px;height:24px">${mark(LOCKS, { cls: 'em-mk-np', width: 24, height: 24, red: 'signature' })}</span>` },
    lockmark_dark: { file: file_of('lockmark-dark'), w: 24, h: 24, draw: () => `<span class="oa-surface-charcoal" style="display:block;width:24px;height:24px">${mark(LOCKS, { cls: 'em-mk', width: 24, height: 24, red: 'signature' })}</span>` },
    divider: { file: file_of('divider'), w: 48, h: 24, draw: () => `<span class="oa-surface-newsprint" style="position:relative;display:block;width:48px;height:24px"><span style="position:absolute;left:13.5px;top:0">${mark(AMP24, { cls: 'em-b', width: 21, height: 24, attrs: 'shape-rendering="crispEdges"' })}</span></span>` },
    divider_dark: { file: file_of('divider-dark'), w: 48, h: 24, draw: () => `<span class="oa-surface-charcoal" style="position:relative;display:block;width:48px;height:24px"><span style="position:absolute;left:13.5px;top:0">${mark(AMP24, { cls: 'em-b', width: 21, height: 24, attrs: 'shape-rendering="crispEdges"' })}</span></span>` },
    chart: { file: file_of('chart'), w: 552, h: Math.round(chart_css_h * 552 / STILL_PX), draw: (oo) => scaled(S.still(S.light, 'newsprint'), oo.cw) },
    chart_dark: { file: file_of('chart-dark'), w: 552, h: Math.round(chart_css_h * 552 / STILL_PX), draw: (oo) => scaled(S.still(S.dark, 'charcoal'), oo.cw) },
  };
  // the still in the frame takes the box the file's image takes: its PNG's height at the drawn width, to the pixel
  const chart_px = im('chart').px;
  function scaled(html, cw) { const k = cw / STILL_PX; return `<span style="display:block;width:${cw}px;height:${+(chart_px[1] * cw / chart_px[0]).toFixed(3)}px;overflow:hidden"><span style="display:block;width:${STILL_PX}px;transform:scale(${k});transform-origin:0 0">${html}</span></span>`; }
  const html = email(W, 'file', { images, urls: S.urls, guide: S.light.spec.reading_guide });
  const txt = plain(W, S.urls, S.light.spec.reading_guide);
  const faults = [...first.faults];
  const bytes = Buffer.byteLength(html);
  if (bytes >= 40000) faults.push(`the email's HTML is ${bytes} bytes, over the studio's 40,000 (DD-1 6.1)`);
  if (/@font-face|fonts\.googleapis|-webkit-text-size-adjust\s*:\s*none|outline\s*:\s*(none|0)|white-space\s*:\s*nowrap/i.test(html)) faults.push('the file loads a web font, stops text resizing, removes an outline or holds a word with nowrap (AL-33, AL-34, AL-30 e)');
  if (o.export) {
    fs.writeFileSync(path.join(o.exports, stem(FILE) + '.html'), html);
    fs.writeFileSync(path.join(o.exports, stem(FILE) + '.txt'), txt);
    manifest.files.push({ file: stem(FILE) + '.html', spec: S.spec.id, platform: 'email.body_width', format: 'html', width: 600, size: `the working email, 600 px wide and fluid to 375; ${bytes.toLocaleString('en-US')} bytes`, view: 'file' });
    manifest.files.push({ file: stem(FILE) + '.html', spec: S.spec.id, platform: 'email.gmail_clip', format: 'html', size: `${bytes.toLocaleString('en-US')} bytes, under Gmail's reported clip`, view: 'file' });
    manifest.files.push({ file: stem(FILE) + '.txt', spec: S.spec.id, platform: 'email.body_width', format: 'txt', size: `${Buffer.byteLength(txt).toLocaleString('en-US')} bytes, the plain-text part`, view: 'plain-text' });
  }
  console.log(`  A29 file: ${bytes.toLocaleString('en-US')} bytes of HTML, ${Buffer.byteLength(txt).toLocaleString('en-US')} of plain text`);
  facts.file = { bytes, txt_bytes: Buffer.byteLength(txt) };
  // 3. the file in Chromium: 600 and 375 px, light, dark, and every image refused; a full-length PNG of each
  const fp = path.join(o.export ? o.exports : dir, stem(FILE) + '.html');
  if (!o.export) fs.writeFileSync(fp, html);
  const caps = {};
  for (const w of [600, 375]) for (const mode of ['light', 'dark', 'images-off']) {
    const p = await browser.newPage({ viewport: { width: w, height: 800 }, deviceScaleFactor: 1, colorScheme: mode === 'dark' ? 'dark' : 'light' });
    if (mode === 'images-off') await p.route('**/*.png', (rt) => rt.abort());
    await p.goto('file://' + fp, { waitUntil: 'load' });
    const words = await p.evaluate(file_words);
    const doc = await p.evaluate(() => ({ w: document.documentElement.scrollWidth, h: document.documentElement.scrollHeight }));
    const name = `${FILE}-${w}-${mode === 'light' ? 'Light' : mode === 'dark' ? 'Dark' : 'Images-Off'}`;
    let png = null;
    if (o.export) { png = stem(name) + '.png'; await p.screenshot({ path: path.join(o.exports, png), fullPage: true });
      manifest.files.push({ file: png, spec: S.spec.id, platform: w === 600 ? 'email.body_width' : 'email.phone_check', format: 'png', theme: mode === 'dark' ? 'dark' : 'light', size: `${w} by ${doc.h.toLocaleString('en-US')} px`, view: `file-${w}-${mode}`, note: 'a capture of the working file in Chromium' }); }
    // the links' boxes (AL-35) and the smallest type (AL-34), from the file as drawn
    const lk = await p.evaluate(() => [...document.querySelectorAll('a')].map((a) => { const b = a.getBoundingClientRect(); return { text: a.textContent.trim(), h: +b.height.toFixed(1), w: +b.width.toFixed(1) }; }));
    const small = await p.evaluate(() => Math.min(...[...document.querySelectorAll('body *')].filter((e) => e.childNodes.length && [...e.childNodes].some((n) => n.nodeType === 3 && n.textContent.trim()) && getComputedStyle(e).display !== 'none').map((e) => parseFloat(getComputedStyle(e).fontSize))));
    caps[`${w}-${mode}`] = { words, doc, png, links: lk, smallest: small };
    if (doc.w > w) faults.push(`file ${w} ${mode}: the document is ${doc.w} px wide, wider than the window`);
    if (small < 13) faults.push(`file ${w} ${mode}: a word at ${small} px, under 13`);
    for (const l of lk) if (l.h < 24) faults.push(`file ${w} ${mode}: the link "${l.text.slice(0, 30)}" is ${l.h} px tall`);
    await p.close();
    console.log(`  A29 file ${w} ${mode}: ${doc.w} by ${doc.h} px; smallest word ${small} px; links ${lk.map((x) => x.h).join(', ')} px tall${png ? '; ' + png : ''}`);
  }
  facts.file.captures = Object.fromEntries(Object.entries(caps).map(([k, v]) => [k, { doc: v.doc, png: v.png, links: v.links, smallest: v.smallest }]));
  // 4. the frames: the same document, drawn for the guide
  const frame_html = (w, mode) => {
    const phone = w < 480, cw = phone ? w - 32 : 552;
    return `<div class="em${mode === 'dark' ? ' em--dark' : ''}${phone ? ' em--phone' : ''}" style="width:${w}px;height:HEIGHTpx"><div data-measure="block">`
      + email(W, 'frame', { images, urls: S.urls, cw, off: mode === 'images-off', dark: mode === 'dark', guide: S.light.spec.reading_guide }) + `</div></div>`;
  };
  const alt = (w, mode, extra = '', key = `${w}-${mode}`) => pick(VA(W, key), `A29 ${key} alt`, `The working email at ${w} px, ${mode === 'dark' ? 'in its dark treatment' : mode === 'images-off' ? 'with every image refused, each alt where its image stood' : 'in the light'}${extra}: the date and a link to the web version, the Charcoal masthead with Oath & Action, the lead story “${W.lead.headline}” with S29’s chart, a hairline, the last story with the docket’s deadline in a Charcoal panel, the hinge divider and the ask “${W.last.ask}” in red, then the Charcoal footer with the tagline and the lines the law asks for.`);
  const lay = (w, H, screen = false) => {
    const { ls, sw } = chip(w);
    // AX-12 (chat 14b): the content line drawn 2 px outside the content box, in the padding, so it never runs through the
    // first letter of a line; its words still name the content's own width
    const out = w < 480 ? [{ x: 14, y: 0, w: w - 28, h: H, sw, ls, label: pick(OV(W, 'A29', 'content'), 'A29 overlay', `Content, ${w - 32} px`, { w: w - 32 }), lx: 20, ly: 4 }]
      : [{ kind: 'solid', x: 0, y: 0, w, h: H, sw, ls, label: pick(OV(W, 'A29', 'body'), 'A29 overlay', 'Email body, 600 px'), lx: 4, ly: 4 }, { x: 22, y: 0, w: 556, h: H, sw, ls, label: pick(OV(W, 'A29', 'content'), 'A29 overlay', 'Content, 552 px', { w: 552 }), lx: 28, ly: 44 }];
    if (screen) out.push({ kind: 'solid', x: 0, y: 0, w, h: 667, sw, ls, label: pick(OV(W, 'A29', 'screen'), 'A29 overlay', 'First screen on a 375 by 667 phone'), lx: 20, ly: 667 - Math.round(ls * 1.6) - 6 });
    return out;
  };
  const fv = (w, mode) => ({ key: `${w}-${mode}`, w, h: 0, theme: mode === 'dark' ? 'dark' : 'light', html: frame_html(w, mode), measure: true, pad_bottom: 0, judge: mode !== 'dark',
    screen_vh: w < 480 ? 667 : 800, alt: alt(w, mode), layers_fn: (H) => lay(w, H) });
  const views = [];
  for (const w of [600, 375]) for (const mode of ['light', 'dark', 'images-off']) views.push(fv(w, mode));
  // the first window at 375 by 667 (Rule 05.1's measure), and the last story's step to the footer's last line (Rule 22.10)
  views.push({ key: '375-light-screen', w: 375, h: 667, theme: 'light', html: frame_html(375, 'light').replace('height:HEIGHTpx', 'height:667px'), judge: true, screen_vh: 667,
    alt: alt(375, 'light', ', its first screen of 667 px', '375-light-screen'), layers: lay(375, 667, true), prepare: true, sections: false });
  // R-6 with CD-S3 (the design director, chat 14b): the phone's first screen ended 24 px under its last whole paragraph, for
  // chapter 22's opener beside the post's (A26 390-opener)
  views.push({ key: '375-opener', w: 375, h: 667, theme: 'light', html: frame_html(375, 'light').replace('height:HEIGHTpx', 'height:667px'), judge: false, sections: false, prepare: true, opener_crop: true,
    alt: pick(VA(W, '375-opener'), 'A29 375-opener alt', alt(375, 'light', ', its first screen to the last whole paragraph', '375-opener')), layers: [] });
  views.push({ key: '375-end', w: 375, h: 0, theme: 'light', html: frame_html(375, 'light'), end_crop: true, judge: false, sections: false,
    alt: pick(VA(W, '375-end'), 'A29 375-end alt', `The end of the working email at 375 px: the step “${W.last.step}”, the ask “${W.last.ask}” in red, then the Charcoal footer with the lockmark and the tagline, why the reader gets the email, the sender’s name and postal address labeled Illustrative, and the links to unsubscribe, to choose which emails come, and to read the email on the web.`) });
  views.push({ key: 'plain-text', w: 600, h: 0, theme: 'light', measure: true, pad_bottom: 0, judge: false,
    html: `<div class="em" style="width:600px;height:HEIGHTpx"><p class="em-pt" data-measure="block">${esc(txt)}</p></div>`,
    alt: pick(VA(W, 'plain-text'), 'A29 plain-text alt', 'The working email’s plain-text part as a mail app shows it, every word of the HTML in the same order, each heading on its own line, each link written out after its words.') });
  // the scaled stills' boxes and the end's crop are set in the page before the frames are drawn
  await settle(browser, args, views, S);
  const second = await build_views({ ...args, r: { ...args.r, views } });
  // 5. the proof: every word of each light, dark and phone frame sits where the file draws it, to half a pixel
  const fx = Object.fromEntries(facts.views.map((v) => [v.key, v]));
  facts.file.same_words = {};
  for (const w of [600, 375]) for (const mode of ['light', 'dark']) {
    const a = caps[`${w}-${mode}`].words, b = (fx[`${w}-${mode}`] || {}).words || [];
    // a word run matches when the frame holds the same words in boxes within half a pixel of the file's
    const near = (r1, r2) => r1.length === r2.length && r1.every((r, i) => r.every((v, j) => Math.abs(v - r2[i][j]) <= 0.5));
    const miss = a.filter((x) => !b.some((y) => y.text.slice(0, 80) === x.text && near(x.rects, y.rects)));
    let worst = 0;
    for (const x of a) {
      const d = b.filter((z) => z.text.slice(0, 80) === x.text && z.rects.length === x.rects.length).map((y) => Math.max(...x.rects.flatMap((r, i) => r.map((v, j) => Math.abs(v - y.rects[i][j])))));
      if (d.length) worst = Math.max(worst, Math.min(...d));
    }
    facts.file.same_words[`${w}-${mode}`] = { file: a.length, frame: b.length, missing: miss.length, largest_shift_px: +worst.toFixed(3), first: miss.slice(0, 3).map((x) => x.text) };
    if (miss.length) faults.push(`frame ${w}-${mode}: ${miss.length} word run(s) placed unlike the file (first "${miss[0].text.slice(0, 40)}")`);
    console.log(`  A29 frame ${w}-${mode} against the file: ${a.length} word runs, ${miss.length} placed differently, largest shift ${worst.toFixed(3)} px`);
  }
  return { faults: [...faults, ...second.faults], kit_css: first.kit_css, sprite: second.sprite, plates: second.plates, guide: second.guide };
}

// The frames' heights: each scaled still's box, the end's crop, all set in a page once, so build_views draws them as is
async function settle(browser, args, views, S) {
  const { fonts, tokens, dir } = args;
  for (const v of views) {
    if (!v.end_crop && !v.prepare) continue;
    const pf = path.join(dir, `settle-${v.key}.html`);
    fs.writeFileSync(pf, `<!doctype html><html lang="en"><head><meta charset="utf-8"><style>${fonts}</style><style>${tokens}</style><style>${args.r.kit_css}</style><style>html,body{margin:0}${args.r.css}</style></head>`
      + `<body><div class="oa-app-art" style="width:${v.w}px">${v.html.replace('height:HEIGHTpx', 'height:auto').replace('height:667px', 'height:auto')}</div></body></html>`);
    const p = await browser.newPage({ viewport: { width: v.w, height: 4000 } });
    await p.goto('file://' + pf, { waitUntil: 'load' });
    await p.evaluate(() => document.fonts.ready);
    const m = await p.evaluate(() => {
      document.querySelectorAll('[data-scale-wrap]').forEach((w) => { const k = +w.getAttribute('data-scale-wrap'); w.style.height = `${+(w.firstElementChild.offsetHeight * k).toFixed(3)}px`; });
      const root = document.querySelector('.oa-app-art').firstElementChild;
      const step = document.querySelector('[data-part="step"]');
      // the opener's crop (R-6, and the creative director's C22 in the second pass): 24 px under the last whole paragraph above
      // the first screen's foot (667 px), and never past the top of the next line of words, so no line is cut through
      const top = root.getBoundingClientRect().top;
      const blocks = [...root.querySelectorAll('p, h1, h2, li')].filter((e) => e.textContent.trim() && getComputedStyle(e).display !== 'none')
        .map((e) => e.getBoundingClientRect()).filter((b) => b.height > 0 && b.bottom - top <= 667 + 0.01);
      const foot = blocks.length ? Math.max(...blocks.map((b) => b.bottom - top)) : null;
      let next = null;
      const tw = document.createTreeWalker(root, NodeFilter.SHOW_TEXT);
      for (let n = tw.nextNode(); n; n = tw.nextNode()) {
        if (!n.textContent.trim() || getComputedStyle(n.parentElement).display === 'none') continue;
        const rg = document.createRange(); rg.selectNodeContents(n);
        for (const r of rg.getClientRects()) { const t = r.top - top; if (r.height > 0.5 && foot != null && t >= foot - 0.5 && (next == null || t < next)) next = t; }
      }
      // CD-M3 (chat 14b): the crop starts at the step's own box, under the hinge divider, never 16 px up through its B
      return { html: root.outerHTML, H: Math.ceil(root.getBoundingClientRect().height), step: step ? Math.floor(step.getBoundingClientRect().top) : 0,
        opener: foot == null ? null : (next != null ? Math.min(Math.ceil(foot + 24), Math.floor(next)) : Math.ceil(foot + 24)) };
    });
    await p.close();
    m.html = self_close(m.html);
    if (v.prepare) v.html = m.html.replace(/height:\s*auto;?/, `height:${v.opener_crop && m.opener ? m.opener : 667}px;`);
    if (v.opener_crop && m.opener) v.h = m.opener;
    if (v.end_crop) {
      v.h = m.H - m.step;
      v.html = `<div class="em" style="width:${v.w}px;height:${v.h}px">${m.html.replace(/^<div class="em([^"]*)" style="[^"]*"/, `<div class="em$1" style="width:${v.w}px;margin-top:-${m.step}px"`)}</div>`;
      const { ls, sw } = chip(v.w);
      v.layers = [{ x: 14, y: 0, w: v.w - 28, h: v.h, sw, ls, label: pick(OV(S.W, 'A29', 'content'), 'A29 overlay', `Content, ${v.w - 32} px`, { w: v.w - 32 }), lx: 20, ly: 4 }];
    }
  }
}
