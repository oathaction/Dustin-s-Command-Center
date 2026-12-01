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
import { ROOT, esc, mark, platform, safe_boxes, type_css } from '../lib.mjs';
import { render as post_render } from './social-post.mjs';
import { render as share_render } from './share-image.mjs';
import { keyline } from './hinge-keyline.mjs';
import { GEN23, KF_CSS, OV, TG, VA, build_views, chart_card, chip, composed, est_tag, page_words, part_box, pick } from './kit-frame.mjs';

export const type = 'social';
const GEN20 = 'work/build/scripts/phase-4/phase4_ch20_build.py';
const AMP = 'work/build/assets/identity/ampersand/20261028_Amp-B-Display-Master.svg';
const LOCK48 = 'work/build/assets/identity/lockmark/20261109_Lockmark-48px-Master-Outline.svg';
const r2 = (x) => +(+x).toFixed(2);
const M = 64, SIGN = 96, FLOOR = 36;

// A ruling's form where the generator still prints the draft the ruling bars; the generator's word once the editor changes it
function ruled(where, gen, draft, form) { if (gen === draft) { composed(where, form); return form; } return gen; }

// ------------------------------------------------------------------------------------------------------------- parts
function sign_off(x, y, ground = 'charcoal') {
  return mark(LOCK48, { cls: `so-sign${ground === 'newsprint' ? ' so-sign--np' : ''}`, width: SIGN, height: SIGN, red: 'signature', attrs: `data-oa-sign-off="lockmark-48-at-96" shape-rendering="crispEdges" style="position:absolute;left:${x}px;top:${y}px"` });
}
// a hinge headline's B in the view's one working red with DR-330's keyline (the card is Newsprint)
function hinge_b(size, id) {
  const cap = 0.7275 * size, bw = r2(93.29 * cap / 100), bh = r2(102.69 * cap / 100);
  return keyline(mark(AMP, { cls: 'so-b', width: bw, height: bh, label: 'and', red: 'working', attrs: `data-red-job="the one point the headline names" style="vertical-align:${r2(-1.08 * size / 110)}px"` }), id)
    .replace(' data-oa-master=', ' data-oa-master-keyline=');
}
const hinge = (lines, size, id) => `<p class="so-hl" style="font-size:${size}px"><span class="ln">${esc(lines[0])}</span><span class="ln">${hinge_b(size, id)}&nbsp;${esc(lines[1]).replace(/ /g, '&nbsp;')}</span></p>`;
const kicker = (k) => `<p class="so-k">${esc(k[0])}<span class="s">${esc(k[1])}</span></p>`;
// the avatar: B on the Charcoal tile, cut to a circle, at px (DD-1 section 0; DD-2 section 9)
function avatar(px) {
  const bh = r2(0.58 * px), bw = r2(93.29 * bh / 102.69);
  return `<span class="so-av" style="width:${px}px;height:${px}px">${mark(AMP, { cls: 'so-av-b', width: bw, height: bh, red: 'signature' })}</span>`;
}
const illus = (F) => `<span class="so-illus">${esc(F.illustrative)}</span>`;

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
`;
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
  const alt = W.alt || composed(`A33 ${which} full alt`, `A Newsprint card headed ${k[0]} ${String(k[1]).trim()}. Headline: ${head[0]} and ${head[1]} The figure ${W.figure}: ${W.counts}. ${context} A dark band at the foot gives the source, “${source}”, and the lockmark.`);
  const r = post_render({ id: `a33-${which}`, platform: 'instagram.portrait', kicker: k, headline: head, hinge_job: 'the one point the headline names',
    figure: W.figure, counts: W.counts, context, source, alt, alt_short: W.alt_short, export_name: '' });
  // SO-3: the counts and context lines set balanced, by a class on a wrapper the card's own markup never carries, so
  // social-post.mjs and A01 stay byte for byte
  const html = `<div class="so-a33">${r.html.replace(/sp-b-keyline/g, `a33-${which}-b`).replace(' data-oa-master="20261028_Amp-B-Display-Master"', ' data-oa-master-keyline="20261028_Amp-B-Display-Master"')}</div>`;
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
  return { views, words_records: [{ generator: GEN23, id: 'A33' }, { generator: GEN23, id: 'A30:frame' }, { generator: GEN23, id: 'A30:profile' }] };
}

// A34: S95's card, the kit's drawing placed (frames) and its PNGs copied byte for byte (exports)
async function app_a34() {
  const W = page_words(GEN23).A34, g = page_words(GEN23).A30, F = g.frame, P = g.profile;
  const card = await chart_card('s95');
  const dir = process.env.OA_S95_CARDS || path.join(process.env.TMPDIR || '/tmp', 'oa-chart-s95', 's95');
  const png = (crop) => { const f = fs.existsSync(dir) ? fs.readdirSync(dir).filter((x) => x.endsWith(`_S95-Social-Data-Card-${crop}-Newsprint.png`)).sort().pop() : null; return f ? path.join(dir, f) : null; };
  const faults = card.faults.map((x) => `S95: ${x}`);
  const P1350 = png('1080x1350'), P1080 = png('1080x1080');
  if (!P1350 || !P1080) faults.push(`S95's card PNGs are not in ${dir}: run node work/build/chart-kit/oa-chart.mjs build s95 --grounds newsprint --no-sweep --out ${path.dirname(dir)} first (the run order, DL13b-5)`);
  const { ls, sw } = chip(1080);
  // DQ-3 and DQ-4 (chat 14): each crop is the chart kit's own card, read as its file (image), and the chapter places the two
  // in one row, so a frame draws 122 px wide at a 360 px window (min_draw)
  const pv = { key: 'portrait', w: 1080, h: 1350, theme: 'light', html: `<div class="so" style="width:1080px;height:1350px">${card.crops['1080x1350']}</div>`, alt: W.alt, judge: false, image: true, min_draw: 122,
    layers: [{ kind: 'shade', x: 34, y: 0, w: 1012, h: 1350, sw, ls, label: pick(OV(g, 'A34', 'grid'), 'A34 overlay', 'Profile grid crop, 3:4, centered'), lx: 48, ly: 1350 - 60 }],
    export: { name: 'Instagram-Post-Imprisonment-Rates-S95-1080x1350', platform: 'instagram.portrait', copy_from: P1350, alt_short: W.alt_short, note: 'the chart kit’s own PNG, copied byte for byte (DL13b-5)' } };
  const sv = { key: 'square', w: 1080, h: 1080, theme: 'light', html: `<div class="so" style="width:1080px;height:1080px">${card.crops['1080x1080']}</div>`, alt: W.alt, judge: false, image: true, min_draw: 122,
    layers: [{ kind: 'shade', x: 135, y: 0, w: 810, h: 1080, sw, ls, label: pick(OV(g, 'A34', 'cell'), 'A34 overlay', 'A 3:4 grid cell would keep this much'), lx: 149, ly: 1080 - 60 }],
    export: { name: 'Instagram-Post-Imprisonment-Rates-S95-Square-1080x1080', platform: 'instagram.square', copy_from: P1080, note: 'the chart kit’s own PNG, copied byte for byte; the approved second crop, which Instagram does not post (DL13b-5)' } };
  const fv = { key: 'feed', w: 390, h: 0, measure: true, pad_bottom: 16, theme: 'light', judge: false,
    html: feed(F, P, 'instagram', `<div class="so" style="width:1080px;height:1350px">${card.crops['1080x1350']}</div>`, 1080, 1350, W.post, 32),
    alt: pick(VA(W, 'feed'), 'A34 feed alt', `${W.alt} The card in Instagram’s feed at a 390 px phone width, with the post’s words and Instagram’s own parts as labeled boxes.`) };
  return { views: [pv, sv, fv], faults, kit_css: card.css, words_records: [{ generator: GEN23, id: 'A34' }, { generator: GEN23, id: 'A30:frame' }, { generator: GEN23, id: 'A30:profile' }] };
}

// A35: the slides and the squares
function steps_words() {
  const W = page_words(GEN23).A35;
  const headline = ruled('A35 headline (DL13b-7: no "vote")', JSON.stringify(W.headline), JSON.stringify(['A Senate vote', 'four months.']), JSON.stringify(['Filed in January', 'law by May.']));
  const place = ruled('A35 slide place (DL13b-7)', W.place, '{n} of {total}', 'Slide {n} of {total}');
  const source = ruled('A35 slide 6 source line (DL13b-7)', W.source, 'Source: Library of Congress, Congress.gov, S. 146, TAKE IT DOWN Act, 119th Congress, actions (Library of Congress summary actions), January 16 to May 19, 2025.',
    'Library of Congress, Congress.gov, S. 146, actions, January 16 to May 19, 2025. The Senate passed it with no recorded vote.');
  const record = W.record || composed('A35 record line (DL13b-7)', 'Record: Congress.gov, S. 146, 2025');
  const never = W.never || composed('A35 slide 1 line (SO-5)', 'Steps 2 and 3, a hearing and a committee vote, never happened.');
  return { W, headline: JSON.parse(headline), place, source, record, never };
}
const fmt = (s, n, total) => String(s).replace('{n}', n).replace('{total}', total);
function trk() {
  const t = tracker_row(END_STATES, ROW_W);
  return `<div class="so-trk" style="width:${ROW_W}px;transform:scale(${r2(ROW_K * 10000) / 10000})">${t.svgs[0]}</div>`;
}
function slide(n, S, s62) {
  const W = S.W, H = 1350;
  const id = `a35-s${n}`;
  let top = '', band_h = 224, band = '';
  const trow = `<div style="height:${r2(32 * ROW_K)}px">${trk()}</div>`;
  if (n === 1) {
    top = kicker(W.kicker) + `<div style="margin-top:40px">${hinge(S.headline, 110, `${id}-b`)}</div><div style="margin-top:80px">${trow}</div>`
      + `<p class="so-t" style="margin-top:24px">${esc(S.never)}</p>`;
  } else if (n <= 5) {
    const st = W.slides[n - 2];
    top = trow + `<p class="so-h3" style="margin-top:64px;font-size:72px">${esc(st.name)}</p>`
      + `<p class="so-t b" style="margin-top:16px">${esc(fmt(W.step_place, STEP_N[st.name] || n, 6))} · ${esc(st.date)}</p>`
      + `<p class="so-t" style="margin-top:24px">${esc(st.what)}</p>`;
  } else {
    top = `<p class="so-t"><span style="font-weight:700">${esc(s62.evidence_label)}</span> · ${esc(s62.grade_line)}</p>`
      + `<p class="so-t sb" style="margin-top:32px;font-size:48px;line-height:1.25">${esc(W.finding)}</p>`;
    band_h = 64 + 3 * 47 + 16 + 96 + 64;
  }
  const place = fmt(S.place, n, 6);
  band = `<div class="so-band" style="top:${H - band_h}px;height:${band_h}px">`
    + (n === 6 ? `<p class="so-t" style="position:absolute;left:${M}px;top:${M}px;width:${1080 - 2 * M}px">${esc(S.source)}</p>` : '')
    + `<div style="position:absolute;left:${M}px;bottom:${M}px;width:${1080 - 2 * M - SIGN - 32}px">${n < 6 ? `<p class="so-t">${esc(S.record)}</p>` : ''}<p class="so-t">${esc(place)}</p></div></div>`;
  return `<div class="so" style="width:1080px;height:${H}px"><div style="position:absolute;left:${M}px;top:${M}px;width:${1080 - 2 * M}px">${top}</div>${band}${sign_off(920, 1190)}</div>`;
}
function square(i, S) {
  const W = S.W, st = W.slides[i - 1];
  const top = `<div style="height:${r2(32 * ROW_K)}px">${trk()}</div>`
    + `<p class="so-h3" style="margin-top:32px;font-size:72px">${esc(st.name)}</p>`
    + `<p class="so-t b" style="margin-top:12px">${esc(fmt(W.step_place, STEP_N[st.name] || i, 6))} · ${esc(st.date)}</p>`
    + `<p class="so-t" style="margin-top:16px">${esc(st.what)}</p>`;
  const band = `<div class="so-band" style="top:856px;height:224px"><div style="position:absolute;left:${M}px;bottom:${M}px;width:${1080 - 2 * M - SIGN - 32}px"><p class="so-t">${esc(S.record)}</p><p class="so-t">${esc(fmt(W.square_place || W.place, i, 4))}</p></div></div>`;
  return `<div class="so" style="width:1080px;height:1080px"><div style="position:absolute;left:${M}px;top:270px;width:${1080 - 2 * M}px">${top}</div>${band}${sign_off(920, 920)}</div>`;
}
async function app_a35() {
  const S = steps_words(), W = S.W;
  const s62 = JSON.parse(fs.readFileSync(path.join(ROOT, 'work/build/chart-kit/specs/s62.json'), 'utf8'));
  const views = [];
  const { ls, sw } = chip(1080);
  const say = (x) => String(x).replace(/\{B\}/g, 'and');
  for (let n = 1; n <= 6; n++) {
    const st = W.slides[n - 2];
    const words = n === 1 ? `${W.kicker[0]}${W.kicker[1]}. ${S.headline[0]} and ${S.headline[1]} ${S.never}` : n <= 5 ? `${st.name}. ${fmt(W.step_place, STEP_N[st.name], 6)} · ${st.date}. ${st.what}` : `${s62.evidence_label} · ${s62.grade_line}. ${W.finding}`;
    const trk_words = n < 6 ? ' Under it, the bill’s path as six numbered steps: 1, 4, 5 and 6 done; 2 and 3, the hearing and the committee vote, struck through as steps that never happened.' : '';
    const alt = pick(VA(W, `slide-${n}`), `A35 slide-${n} alt`, `${words}${trk_words} The band at the foot reads ${n < 6 ? `${S.record}, ` : `${S.source} `}${fmt(S.place, n, 6)}, beside the lockmark.`);
    // DQ-4 (chat 14): the chapter places the slides two to a row, 122 px wide at a 360 px window
    views.push({ key: `slide-${n}`, w: 1080, h: 1350, theme: 'light', html: slide(n, S, s62), alt, alt_words: true, floor_px: FLOOR, judge: true, min_draw: 122,
      live: [34, 0, 1012, 1350], sign_off: { x: 920, y: 1190, size: SIGN },
      layers: [{ kind: 'shade', x: 34, y: 0, w: 1012, h: 1350, sw, ls, label: pick(OV(W, 'A35', 'grid'), 'A35 overlay', 'Profile grid crop, 3:4, centered'), lx: 48, ly: 8 }, { x: M, y: M, w: 1080 - 2 * M, h: 1350 - 2 * M, sw, ls, label: pick(OV(W, 'A35', 'margin'), 'A35 overlay', 'Margin, 64 px'), lx: M, ly: 48 }],
      export: { name: `Carousel-Take-It-Down-Act-Slide-${n}-1080x1350`, platform: 'instagram.carousel', also: ['threads.carousel'], alt_short: (W.view_alts_short || {})[`slide-${n}`] } });
  }
  for (let i = 1; i <= 4; i++) {
    const st = W.slides[i - 1];
    const alt = pick(VA(W, `x-${i}`), `A35 x-${i} alt`, `${st.name}. ${fmt(W.step_place, STEP_N[st.name], 6)} · ${st.date}. ${st.what} Above it, the bill’s path as six numbered steps: 1, 4, 5 and 6 done; 2 and 3 struck through as steps that never happened. The band at the foot reads ${S.record}, ${fmt(W.square_place || W.place, i, 4)}, beside the lockmark.`);
    views.push({ key: `x-${i}`, w: 1080, h: 1080, theme: 'light', html: square(i, S), alt, alt_words: true, floor_px: FLOOR, judge: true, live: [M, 270, 1080 - 2 * M, 540 + 270],
      sign_off: { x: 920, y: 920, size: SIGN },
      layers: [{ kind: 'shade', x: 0, y: 270, w: 1080, h: 540, sw, ls, label: pick(OV(W, 'A35', 'band'), 'A35 overlay', 'The centered 2:1 band a grid may keep'), lx: M, ly: 278 }],
      export: { name: `X-Post-Take-It-Down-Act-${i}-Of-4-1080x1080`, platform: 'x.post_four_square', alt_short: (W.view_alts_short || {})[`x-${i}`] } });
  }
  // X's grid of four, each cell cut to 2:1 (the studio's assumption, labeled), at X's column as the studio estimates it
  const cw = 251, chh = r2(cw / 2), k = cw / 1080;
  const cells = [1, 2, 3, 4].map((i) => `<div class="so-cell" style="width:${cw}px;height:${chh}px"><div style="left:0;top:${r2(-270 * k)}px;width:1080px;height:1080px;transform:scale(${r2(k * 100000) / 100000})">${square(i, S).replace(/a35-s\d-b/g, '')}</div></div>`).join('');
  const F = page_words(GEN23).A30.frame;
  views.push({ key: 'x-grid', w: 538, h: 0, measure: true, pad_bottom: 16, theme: 'light', judge: false,
    html: `<div class="so so--white" style="width:538px;height:HEIGHTpx"><div data-measure="block" style="position:absolute;left:16px;top:16px;width:506px;display:grid;gap:8px">`
      + `<div style="display:grid;grid-template-columns:${cw}px ${cw}px;gap:4px">${cells}</div>`
      + est_tag(pick(TG(W, 'x-grid'), 'A35 x-grid', `Each square cut to 2:1 in X’s grid: ${F.estimate}`), { ground: 'white' }) + `</div></div>`,
    alt: pick(VA(W, 'x-grid'), 'A35 x-grid alt', 'X’s four-image post as a two-by-two grid, each square cut to its centered 2:1 band, our assumption: each cell keeps the tracker row, the step’s name, its number and date, and what happened.') });
  return { views, words_records: [{ generator: GEN23, id: 'A35' }, { generator: GEN23, id: 'A30:frame' }] };
}

// A36: the story, two figures and no chart (DL13b-8)
async function app_a36() {
  const W = page_words(GEN23).A36;
  const s95 = JSON.parse(fs.readFileSync(path.join(ROOT, 'work/build/chart-kit/specs/s95.json'), 'utf8'));
  // S95's card source line less its credit (DL13b-8): the card's own words, read from its figure
  const card = await chart_card('s95');
  const card_text = card.crops['1080x1350'].replace(/<[^>]+>/g, ' ').replace(/&amp;/g, '&').replace(/\s+/g, ' ');
  const src_m = card_text.match(/Every state’s rate:.*?Table 7\./);
  const faults = src_m ? [] : ['S95’s card prints no source line beginning “Every state’s rate:” to carry onto the story (DL13b-8)'];
  const source = src_m ? src_m[0] : '';
  // the title's order, each figure with its measure, state and date (DL13b-8), where the draft lines lack them
  const draft = JSON.stringify([['652', 'sentenced prisoners per 100,000 residents in Mississippi at the end of 2023'], ['96', 'in Massachusetts, the lowest of the 50 states']]);
  const figs = JSON.parse(ruled('A36 figure lines (DL13b-8)', JSON.stringify(W.figures), draft, JSON.stringify([
    ['96', 'sentenced prisoners per 100,000 residents in Massachusetts at the end of 2023'], ['652', 'sentenced prisoners per 100,000 residents in Mississippi at the end of 2023']])));
  const html = `<div class="so" style="width:1080px;height:1920px"><div style="position:absolute;left:65px;top:269px;width:950px">`
    + kicker(W.kicker) + `<div style="margin-top:40px">${hinge(W.headline, 110, 'a36-b')}</div>`
    + figs.map(([f, w], i) => `<p class="so-fig" style="margin-top:${i ? 32 : 64}px">${esc(f)}</p><p class="so-t" style="margin-top:8px">${esc(w)}</p>`).join('')
    + `</div><p class="so-t" style="position:absolute;left:65px;bottom:${1920 - 1248}px;width:822px">${esc(source)}</p>`
    + sign_off(919, 1152, 'newsprint') + `<div class="so-band" style="top:1380px;height:540px"></div></div>`;
  const { ls, sw } = chip(1080);
  const alt = pick(VA(W, 'story'), 'A36 story alt', `${W.kicker[0]}${W.kicker[1]}. ${W.headline[0]} and ${W.headline[1]} ${figs.map(([f, w]) => `${f}: ${w}.`).join(' ')} ${source} The lockmark at the foot of the words, over a dark band where Instagram draws its reply bar.`);
  return { views: [{ key: 'story', w: 1080, h: 1920, theme: 'light', html, alt, alt_words: true, floor_px: FLOOR, live: [65, 269, 950, 979], judge: true, sign_off: { x: 919, y: 1152, size: SIGN, ground: 'newsprint' },
    layers: [{ kind: 'hatch-in', x: 0, y: 0, w: 1080, h: 269, sw, ls, label: pick(OV(W, 'A36', 'top'), 'A36 overlay', 'Kept clear: top 269 px'), lx: 16, ly: 16 },
      { kind: 'hatch-in', x: 0, y: 1248, w: 1080, h: 672, sw, ls, label: pick(OV(W, 'A36', 'bottom'), 'A36 overlay', 'Kept clear: bottom 672 px'), lx: 16, ly: 1264 },
      { kind: 'hatch-in', x: 0, y: 269, w: 65, h: 979, sw, ls }, { kind: 'hatch-in', x: 1015, y: 269, w: 65, h: 979, sw, ls },
      { kind: 'label', x: 0, y: 0, w: 0, h: 0, ls, label: pick(OV(W, 'A36', 'sides'), 'A36 overlay', 'Kept clear: sides 65 px'), lx: 16, ly: 60 }],
    export: { name: 'Instagram-Story-Imprisonment-Rates-1080x1920', platform: 'instagram.story' } }],
    kit_css: card.css, faults, words_records: [{ generator: GEN23, id: 'A36' }] };
}

// ------------------------------------------------------------------------------------------------------------- profiles
// A30: X's header and profile (every position our estimate: X refused the capture, F4)
// QC13b-5 (chat 14): a space between the tagline's two line spans, so its text reads whole wherever the page's words are
// joined (the spans are blocks, so the space draws nothing)
function x_header(W, F) {
  const t = W.tagline;
  return `<div class="so" style="width:1500px;height:500px"><p class="so-hl" style="position:absolute;right:64px;top:168px;text-align:right;${type_css('section', { size: '80px', lh: '1.03' })};color:var(--oa-color-text-primary-on-newsprint)"><span class="ln">${esc(t[0])}</span> <span class="ln">${esc(t[1])}</span></p>`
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
    export: { name: 'X-Header-1500x500', platform: 'x.header' } };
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
      alt: pick(VA(W31, `profile-${w}`), `A31 profile-${w} alt`, `Oath & Action’s profile on Threads at a ${w} px window, with no banner: the name typed by Threads and the handle labeled Illustrative at the left, the avatar in a ${av} px circle at the right, the bio, the address labeled Illustrative, Threads’ buttons as a labeled box, then one post with the minimum wage card.`) };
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
  return { views: [prof(1440), prof(390)], kit_css: card.css, words_records: [{ generator: GEN23, id: 'A30:frame' }, { generator: GEN23, id: 'A30:profile' }, { generator: GEN23, id: 'A33' }, { generator: GEN23, id: 'A35' }] };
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
  return { views: [view('x-card', 'x', 506, true, 40), view('threads-card', 'threads', 537.5, false, 36)],
    words_records: [{ generator: GEN23, id: 'A37' }, { generator: GEN23, id: 'A30:frame' }, { generator: GEN23, id: 'A30:profile' }] };
}

const APPS = { a30: app_a30, a31: app_a31, a32: app_a32, a33: app_a33, a34: app_a34, a35: app_a35, a36: app_a36, a37: app_a37 };

export async function render(spec) {
  const f = APPS[spec.id.toLowerCase()];
  if (!f) throw new Error(`${spec.id}: no social application`);
  const out = await f(spec);
  // one style for the type, whatever application is drawn last: the one-figure card's and the share card's rules ride with all
  const post_css = post_render({ id: 'x', platform: 'instagram.portrait', kicker: ['', ''], headline: ['', ''], figure: '', counts: '', context: '', source: '' }).css;
  const share_css = share_render({ id: 'A09', platform: 'website.share_preview', band: 200 }).css;
  return { id: spec.id, type, css: css() + post_css + share_css, kit_css: out.kit_css || '', views: out.views, faults: out.faults || [],
    words_records: out.words_records, words_from: GEN23, switch_words: spec.switch_words || 'Show the safe areas', plate: { head: spec.plate_head, line: spec.plate_line } };
}
export async function build(args) { return build_views(args); }
