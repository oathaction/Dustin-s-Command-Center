// Document renderer (chat 14, Engineer V; DD-4d in work/handoffs/phase-4/20261125_Chapter-22-23-Specs.md; DL14-8; AL-67
// to AL-69): A43, LinkedIn's document post on chart S18 as a tagged PDF of six pages, 1,080 by 1,350 px each (linkedin.document).
//
// Each page is laid out on a 384 by 480 page and drawn 2.8125 times (DL14-8), so the chart kit's 13 px words land at 36.6 px:
// here every size is the 384 px layout's times 2.8125, set at the page's 1,080 px, as A35's slides are, so one markup serves
// the guide's frames (kit-frame.mjs's build_views, imported, never edited) and the PDF. Every page takes A35's slide form:
// Newsprint, A01's 64 px margin, a Charcoal foot band 224 px tall holding the page's place in words and Rule 08.2's 96 px
// sign-off, the page's one dark panel. One whole thought a page; no sentence runs to the next (AL-67 item 8).
//
// The PDF: Chromium's PDF writer from an HTML source of the six pages (lang, a <title>, an h1 and h2s, the chart a figure
// with S18's alt, the table a table with header cells, the bands and the sign-off's lines hidden from the accessibility tree
// so they print as artifacts), through page.pdf({ tagged: true, outline: true }); then tools/pdf_tags.py sets
// /DisplayDocTitle and the XMP title where Chromium leaves them out, and reports the structure. check-dimensions.py checks
// the file against linkedin.document and AL-67's points; export_checks.py measures contrast on the PDF's own pages,
// rendered at 1,080 px by pdftoppm.
//
// Words: phase4_ch23_build.py --page-words all, entry A43, once the editor writes it (title, kicker, headline, pages,
// place, site, post, alt, alt_short, page_alts); until then, stand-ins from DD-4d's drafts, listed (kit-frame's COMPOSED).
// Every figure, label and source line comes from S18's spec, its data file and the chart kit's own drawing, with a stop.
import fs from 'fs';
import path from 'path';
import { spawnSync } from 'child_process';
import { ROOT, esc, pair_r, pair_unwrap, type_css } from '../lib.mjs';   // B26 (Apply 3b; Spec 17b, R15): pair_r() sets the r alone in each title, section and figure line this renderer draws
import { GEN23, ROW_MIN, build_views, chart_still, chip, composed, page_words, pick } from './kit-frame.mjs';
// the pages key their overlay for ROW_MIN, the 262 px a page draws alone in its row at a 360 px window (the four-width check)
import { sign_off, hinge_b, kicker, sized, word_overlaps, phrases_faults, block_words, name_mark } from './social.mjs';
// CR-11 (chat 15, Engineer P; DR-390): the PDF sets the guide's faces as static TrueType (tools/print_fonts.py), so Chromium
// embeds Inter as CID TrueType, never Type 3; the frames and the plate keep the WOFF2 faces
import { print_font_css } from './print-parts.mjs';

export const type = 'document';
const K = 2.8125, M = 64, SIGN = 96, BAND = 224;
// Apply 2 (B05, DR-466; the design director's Spec 3.5): the band keeps its 224 px and holds one row, as lockup L3 sets its
// parts: the wordmark at x 64, y 1,213, the place words right-aligned to x 872 on the wordmark's baseline (their line box
// from y 1,225), and the lockmark where it stood, each centered on the lockmark's middle
const WM_Y = 1213, PLACE_R = 872, PLACE_Y = 1225;
const px = (n) => +(n * K).toFixed(4);          // a 384 px layout's size, drawn at the page's 1,080 px
const FLOOR = px(13);                            // 36.5625 px: 13 px on the 384 px layout (kit-frame states a 384 px feed)
const r2 = (x) => +(+x).toFixed(2);
const DATA = 'work/build/data/census-acs-income-shares-by-quintile.csv';

// DD-4d's drafts, printed until the editor's words exist (each listed under "Composed")
const DRAFT = {
  title: 'Household income by fifth of households, 2025',
  kicker: ['Finding', ' · Income'],
  headline: ['Five fifths', 'one year.'],
  heads: ['', 'Each fifth’s share of income, 2025', 'What the figures measure', 'The figures as a table', 'Where the figures come from', 'Read it in full'],
  record: 'Record: Census Bureau, American Community Survey, 2025',
  place: '{n} of {total}',
  site: ['The chart, its table and this document are on our site at', 'oathandaction.org/charts/s18', 'Illustrative'],
};

function csv_rows() {
  const t = fs.readFileSync(path.join(ROOT, DATA), 'utf8').trim().split('\n');
  const h = t[0].split(',');
  return t.slice(1).map((l) => Object.fromEntries(l.split(',').map((v, i) => [h[i], v])));
}

function css() {
  return `
.dc{position:relative;box-sizing:border-box;overflow:hidden;width:1080px;height:1350px;background:var(--oa-color-surface-newsprint);color:var(--oa-color-text-primary-on-newsprint);font-kerning:normal;font-variant-ligatures:common-ligatures}
.dc p,.dc h1,.dc h2,.dc figure,.dc table{margin:0}
.dc-top{position:absolute;left:${M}px;top:${M}px;width:${1080 - 2 * M}px}
.dc .so-k{font-family:var(--oa-type-h3-font-family);font-weight:800;font-size:${FLOOR}px;line-height:1.08;letter-spacing:-0.01em;color:var(--oa-color-text-primary-on-newsprint)}
.dc .so-k .s{color:var(--oa-color-text-secondary-on-newsprint)}
.dc .so-hl{${type_css('title', { size: '110px' })};color:var(--oa-color-text-primary-on-newsprint)}
.dc .so-hl .ln{display:block;white-space:nowrap}
.dc .so-b{display:inline-block;color:var(--oa-color-palette-pillar-red)}
.dc-h2{${type_css('label')};font-size:${FLOOR}px;line-height:1.4;color:var(--oa-color-text-primary-on-newsprint)}
.dc-ev{font-family:var(--oa-type-body-font-family);font-size:${px(15)}px;line-height:1.5;color:var(--oa-color-text-primary-on-newsprint)}
.dc-ev b{font-weight:700}
.dc-body{font-family:var(--oa-type-body-font-family);font-size:${px(17)}px;line-height:1.4;color:var(--oa-color-text-primary-on-newsprint);text-wrap:pretty}
.dc-small{font-family:var(--oa-type-body-font-family);font-size:${px(15)}px;line-height:1.5;color:var(--oa-color-text-primary-on-newsprint);text-wrap:pretty}
.dc-rec{font-family:var(--oa-type-body-font-family);font-size:${FLOOR}px;line-height:47px;color:var(--oa-color-text-secondary-on-newsprint);text-wrap:balance}
.dc-tag{font-family:var(--oa-type-h3-font-family);font-weight:800;font-size:${px(26)}px;line-height:1.08;letter-spacing:-0.01em;color:var(--oa-color-text-primary-on-newsprint)}
.dc-tag .ln{display:block}
.dc-fig .oac-svg{display:block;max-width:none}
.dc-tb{border-collapse:collapse;width:100%;font-family:var(--oa-type-body-font-family);font-size:${px(15)}px;line-height:1.35;font-variant-numeric:tabular-nums;color:var(--oa-color-text-primary-on-newsprint)}
.dc-tb th{font-weight:700;text-align:left;vertical-align:bottom;padding:0 ${px(6)}px ${px(6)}px 0;border-bottom:2px solid var(--oa-color-border-strong)}
.dc-tb td{text-align:left;vertical-align:top;padding:${px(5)}px ${px(6)}px ${px(5)}px 0;border-bottom:1px solid var(--oa-color-border-hairline)}
.dc-tb th.n,.dc-tb td.n{text-align:right}
.dc-tb th[scope=row]{font-weight:700;white-space:nowrap;border-bottom:1px solid var(--oa-color-border-hairline);vertical-align:top;padding:${px(5)}px ${px(6)}px ${px(5)}px 0}
.dc-ill{${type_css('label')};font-size:${FLOOR}px;padding:0 ${px(2)}px;border:1px solid var(--oa-color-border-strong-on-newsprint);color:var(--oa-color-text-secondary-on-newsprint);white-space:nowrap}
.dc-band{position:absolute;left:0;right:0;top:${1350 - BAND}px;height:${BAND}px;box-sizing:border-box;background:var(--oa-color-surface-charcoal);color-scheme:dark}
.dc-place{position:absolute;right:${1080 - PLACE_R}px;top:${PLACE_Y - (1350 - BAND)}px;white-space:nowrap;font-family:var(--oa-type-body-font-family);font-size:${FLOOR}px;line-height:47px;color:var(--oa-color-text-secondary-on-charcoal)}
.dc .so-sign{color:var(--oa-color-text-primary-on-charcoal);--link:var(--oa-color-text-primary-on-charcoal);--lever:var(--oa-color-identity-signature-on-charcoal)}
.dc .so-wm{color:var(--oa-color-text-primary-on-charcoal);--amp:var(--oa-color-identity-signature-on-charcoal)}
.dc-sign{position:absolute;left:${M}px;bottom:${BAND + 64}px;width:${1080 - 2 * M}px;font-family:var(--oa-type-body-font-family);font-weight:600;font-size:${px(17)}px;line-height:1.4;color:var(--oa-color-text-primary-on-newsprint)}
`;
}

// the six pages: each one root (.dc), its words in reading order, the band and the sign-off last
async function pages_of(spec) {
  let all = {};
  try { all = page_words(spec.words_generator || GEN23); } catch (e) { all = {}; }
  const W = all.A43 || {};
  const shared = all.A30 || {};
  const d = await chart_still(spec.chart, 338);
  const s = d.spec;
  const faults = d.faults.map((x) => `S18 at 338 px: ${x}`);
  const title = pick(W.title, 'A43 title (the PDF’s /Title and LinkedIn’s document title)', DRAFT.title);
  const kick = W.kicker || JSON.parse(composed('A43 kicker', JSON.stringify(DRAFT.kicker)));
  const head = W.headline || JSON.parse(composed('A43 headline (two lines, B joins them)', JSON.stringify(DRAFT.headline)));
  const heads = DRAFT.heads.map((h, i) => (W.pages && W.pages[i] && W.pages[i].heading) || (i ? composed(`A43 pages[${i}].heading`, h) : h));
  const record = pick(W.record, 'A43 record line (DL14-8)', DRAFT.record);
  // EV14-3: each of the record line's phrases runs whole in S18's line as the chart kit prints it
  const place = pick(W.place, 'A43 place', DRAFT.place);
  const site = W.site || JSON.parse(composed('A43 site (the address as DR-308 allows, Illustrative)', JSON.stringify(DRAFT.site)));
  const tl0 = W.tagline || shared.tagline || ['A country that answers', 'to its people.'];
  const tag = Array.isArray(tl0) ? tl0 : [tl0.replace(/\s+to its people\.$/, ''), 'to its people.'];
  if (tag.join(' ') !== 'A country that answers to its people.') faults.push('the tagline is not the locked line (H01)');
  faults.push(...phrases_faults(record, (d.src || '').replace(/<[^>]+>/g, '').replace(/&amp;/g, '&'), 'A43 record line'));
  // the record line under a page's words wherever the page prints a figure (the data lead's item 2: pages 1, 3 and 4)
  const rec = (top) => `<p class="dc-rec" style="margin-top:${top}px">${esc(record)}</p>`;
  // DL14-10: the figures, read from the data file, must be the drawing's own
  const rows = csv_rows();
  const drawn = d.svg.replace(/<[^>]+>/g, ' ');
  for (const r of rows.filter((x) => x.group !== 'top_5_percent')) {
    const pr = `${(+r.share_of_income_pct).toFixed(1)}%`;
    if (!drawn.includes(pr)) faults.push(`S18's drawing does not print ${pr} for ${r.label}, the data file's ${r.share_of_income_pct} (DL14-10)`);
  }
  const top5 = rows.find((x) => x.group === 'top_5_percent');
  if (!top5 || !s.notes.some((n) => n.includes(`${(+top5.share_of_income_pct).toFixed(1)} percent`))) faults.push('the top 5 percent’s share in the data file is not the note’s (DL14-10)');
  const lab = (c, v) => (c.words && c.words[v]) || v;
  const fmt = (c, v) => { const [k, n] = String(c.format || 'text').split(':'); if (k === 'percent') return `${(+v).toFixed(+n)}%`; if (k === 'number') return (+v).toFixed(+n); return lab(c, v); };
  const cols = s.table.columns;
  // the page's heading names the table (a clipped caption would read as words over its rows)
  const tb = `<table class="dc-tb"><thead><tr>${cols.map((c, i) => `<th scope="col"${i ? ' class="n"' : ''}>${esc(c.label)}</th>`).join('')}</tr></thead><tbody>`
    + rows.map((r) => `<tr>${cols.map((c, i) => (c.row_header ? `<th scope="row">${esc(fmt(c, r[c.field]))}</th>` : `<td class="n">${esc(fmt(c, r[c.field]))}</td>`)).join('')}</tr>`).join('') + `</tbody></table>`;
  const src_text = (d.src || '').replace(/<[^>]+>/g, '').replace(/&amp;/g, '&').replace(/\s+/g, ' ').trim();
  const svg = sized(d.svg, px(338), px(d.h));
  const P = [];
  // page 1: the kicker, the document's title as a hinge headline (an h1), S18's title with its evidence label and grade line
  P.push(kicker(kick).replace('<p class="so-k">', '<p class="so-k">')
    // CE1 (chat 14b): the headline as the editor writes it, B only where a line holds {B} (none today); PR-S6: the lines
    // part by a no-break space and a <br> (a plain space before a forced break collapses, and the bookmark read
    // "Household incomeby fifth, 2025."), so the PDF's bookmark and its H1 read the words with their spaces
    + `<h1 class="so-hl" style="margin-top:40px;font-size:110px;white-space:nowrap">${pair_r(head.map((l) => (/\{B\}/.test(l) ? esc(l).replace(/ /g, '&nbsp;').replace('{B}', hinge_b(110, 'a43-b')) : esc(l))).join('&nbsp;<br>'), 'title')}</h1>`
    + `<p class="dc-ev" style="margin-top:64px"><b>${esc(s.evidence_label)}</b> · ${esc(s.grade_line)}</p>`
    + `<p class="dc-body" style="margin-top:${px(8)}px">${esc(s.title)}</p>` + rec(32));
  // page 2: a one-line heading, S18 drawn by the chart kit at 338 layout px, nothing redrawn, a figure with S18's alt; the record line
  P.push(`<h2 class="dc-h2">${esc(heads[1])}</h2>`
    + `<div class="dc-fig" style="margin-top:8px">${svg.replace(/\s(role|aria-labelledby|aria-describedby|aria-label|aria-hidden)="[^"]*"/g, '').replace(/<title>[\s\S]*?<\/title>|<desc>[\s\S]*?<\/desc>/g, '').replace(/<svg\b/, `<svg role="img" aria-label="${esc(s.alt)}"`)}</div>`
    + `<p class="dc-rec" style="margin-top:8px">${esc(record)}</p>`);
  // page 3: the measure line and the notes
  P.push(`<h2 class="dc-h2">${esc(heads[2])}</h2>`
    + `<p class="dc-body" style="margin-top:16px">${esc(s.measure_line)}</p>`
    + s.notes.map((n) => `<p class="dc-body" style="margin-top:16px">${esc(n)}</p>`).join('') + rec(16));
  // page 4: the table as text (Rule 14.141 keeps the table with the chart)
  P.push(`<h2 class="dc-h2">${esc(heads[3])}</h2><div style="margin-top:24px">${tb}</div>` + rec(24));
  // page 5: S18's whole source line, as the chart kit prints it
  // AL14-4 (chat 14b): one run of words, so the PDF draws the space between its sentences; Chromium draws no space
  // between two spans, and pypdf read "United States.Retrieved" (the spans served kit-frame's 200-character runs, which
  // EV14-5 lifted)
  P.push(`<h2 class="dc-h2">${esc(heads[4])}</h2><p class="dc-small" style="margin-top:16px">${esc(src_text)}</p>`);
  // page 6: the tagline, and where to read the chart and its table on our site, in words
  // Apply 2 (B08; Spec 3.5): with a step, the page opens on it in the tagline's place and style, how to take it and the
  // site's lines follow as body, and the tagline closes the page as its sign-off, in the body's size at weight 600, its last
  // line 64 px over the band. No hinge divider here: the page turn is the break
  const site_p = (top, cls = 'dc-body') => `<p class="${cls}" style="margin-top:${top}px">${esc(site[0])} ${esc(site[1]).split('/').map((x) => (/-/.test(x) ? `<span style="white-space:nowrap">${x}</span>` : x)).join('/<wbr>')} <span class="dc-ill">${esc(site[2])}</span></p>`;
  let last_sign = '';
  if (W.step) {
    P.push(`<h2 class="dc-h2">${esc(heads[5])}</h2>`
      + `<p class="dc-tag" style="margin-top:32px;text-wrap:balance">${esc(W.step)}</p>`
      // the step's three lines, how to take it and the site's lines do not all fit over the sign-off at the body's 47.8 px
      // (the two paragraphs run eight lines, and seven fit), so both set in the page's small style, 42.2 px, as pages 4
      // and 5 set theirs; a docket number stays whole on its line
      + (W.step_how ? `<p class="dc-small" style="margin-top:32px">${esc(W.step_how).replace(/\b[A-Z]{2,}-\d{4}-\d{4}\b[.,]?/g, (m) => `<span style="white-space:nowrap">${m}</span>`)}</p>` : '') + site_p(W.step_how ? 24 : 48, W.step_how ? 'dc-small' : 'dc-body'));
    last_sign = `<p class="dc-sign">${esc(tag[0])} <br>${esc(tag[1])}</p>`;
  } else P.push(`<h2 class="dc-h2">${esc(heads[5])}</h2>`
    // AX-8 (chat 14b): the locked tagline one paragraph, its line broken by a <br>; the address broken only after a slash,
    // each of its parts that holds a hyphen kept whole
    + `<p class="dc-tag" style="margin-top:32px">${esc(tag[0])} <br>${esc(tag[1])}</p>` + site_p(48));
  const n = P.length;
  const html = P.map((body, i) => {
    const pl = place.replace('{n}', i + 1).replace('{total}', n);
    // the wordmark carries our name, once a page, as the PDF's figure with its alt; the lockmark beside it is drawn for
    // the eye alone (the accessibility lead's R24: the name once)
    return `<section class="dc" data-oa-application="A43" data-oa-view="page-${i + 1}"><div class="dc-top">${body}</div>${i === P.length - 1 ? last_sign : ''}`
      + `<div class="dc-band"><p class="dc-place">${esc(pl)}</p></div>`
      + name_mark(M, WM_Y) + sign_off(920, 1190) + `</section>`;
  });
  // AL-67's words in order, for check-dimensions.py: each page's first words and its place
  const order = P.map((b, i) => [pair_unwrap(b).replace(/<title>[\s\S]*?<\/title>|<desc>[\s\S]*?<\/desc>/g, '').replace(/<[^>]+>/g, ' ').replace(/&nbsp;/g, ' ').replace(/&amp;/g, '&').replace(/\s+/g, ' ').trim().split(' ').slice(0, 4).join(' '),
    place.replace('{n}', i + 1).replace('{total}', n)]).flat();
  return { W, s, d, title, head, tag, html, n, faults, src_text, rows, order, record, place, site, heads };
}

export async function render(spec) {
  const D = await pages_of(spec);
  const { ls, sw } = chip(1080);
  const W = D.W;
  const views = D.html.map((h, i) => {
    const key = `page-${i + 1}`;
    // BB14-1 and the editor's words (chat 14b): the hinge headline's B read as its own label, "and" (AL-69), where the tags
    // alone left "The top fifth the bottom fifth."; each drawn block ending with a stop; the Illustrative chip in brackets;
    // the sign-off in words (AL13b-8) unless the page's words already name Oath & Action
    // Apply 2 (the accessibility lead's R24): the page's place first, its words in the order the eye takes them, and the
    // name once at the end; no word about a band or a mark
    const pl = D.place.replace('{n}', i + 1).replace('{total}', D.n);
    const words = block_words(h.replace(/<span class="dc-ill">([^<]*)<\/span>/g, '($1)').replace(/<div class="dc-band">[\s\S]*?<\/div>/, '')) + (i === 1 ? ` The chart: ${D.s.alt}` : '');
    const alt = pick((W.page_alts || {})[key], `A43 ${key} alt`, `${pl}. ${words}${/Oath & Action\.?$/.test(words.trim()) ? '' : ' Oath & Action.'}`);
    return { key, w: 1080, h: 1350, theme: 'light', html: h, alt, alt_words: true, floor_px: FLOOR, judge: true, min_draw: ROW_MIN,
      live: [M, M, 1080 - 2 * M, 1350 - 2 * M], sign_off: { x: 920, y: 1190, size: SIGN },
      layers: [{ x: M, y: M, w: 1080 - 2 * M, h: 1350 - 2 * M, sw, ls, label: pick(((W.legend || {}).margin), 'A43 legend.margin', 'The margin, 64 px on every side') },
        { kind: 'solid', x: 0, y: 1350 - BAND, w: 1080, h: BAND, sw, ls, label: pick(((W.legend || {}).band), 'A43 legend.band', 'The Charcoal band, 224 px, holding our wordmark, the page’s place and the sign-off') }] };
  });
  // PR-S5 (chat 14b): the plate no longer carries the chart kit's style again (about 30,000 bytes the head's own
  // data-oa-chart-kit style already applies); the PDF's page and the export pages still take it from kit_css
  return { id: spec.id, type, css: css(), kit_css: D.d.css, place_kit_css: false, views, faults: D.faults,
    words_records: D.W && Object.keys(D.W).length ? [{ generator: GEN23, id: 'A43' }] : [{ generator: GEN23, id: 'A30:tagline' }],
    words_from: GEN23, switch_words: spec.switch_words || 'Show the margin and the band', plate: { head: spec.plate_head, line: spec.plate_line }, doc: D };
}

// the frames by kit-frame.mjs; then the PDF from the same pages, its tags set and read, its pages rendered for the pixel checks
export async function build(args) {
  const { r, spec, o, browser, dir, facts, manifest, stem, fonts, tokens } = args;
  const out = await build_views(args);
  const D = r.doc;
  for (const v of facts.views) out.faults.push(...word_overlaps(v).map((x) => `${v.key}: ${x}`));
  // every word but the page's place ends above the band (DD-4d's budget; DL14-8's fallback is the heading's 8 px gap)
  for (const v of facts.views) for (const w of v.words || []) {
    if (/^\d+ of \d+$/.test(w.text)) continue;
    const foot = Math.max(...w.rects.map((rr) => rr[1] + rr[3]));
    if (foot > 1350 - BAND - 16 + 0.5) { out.faults.push(`${v.key}: "${w.text.slice(0, 40)}" ends ${Math.round(1350 - BAND - foot)} px above the band, under 16 (craft check 9)`); break; }
  }
  const title = D.title;
  const page = `<!doctype html>
<html lang="en-US" data-oa-theme="light">
<head>
<meta charset="utf-8">
<title>${esc(title)}</title>
<style>${print_font_css()}</style>
<style>${tokens}</style>
<style>${r.kit_css}</style>
<style>@page{size:1080px 1350px;margin:0}html,body{margin:0;padding:0;background:var(--oa-color-surface-newsprint)}.dc{break-after:page}.dc:last-child{break-after:auto}${r.css}</style>
</head>
<body>
<main>
${D.html.join('\n')}
</main>
</body>
</html>
`;
  const pf = path.join(dir, 'document.html');
  fs.writeFileSync(pf, page);
  const file = stem(spec.export_name) + '.pdf';
  const dest = o.export ? path.join(o.exports, file) : path.join(dir, file);
  const p = await browser.newPage({ viewport: { width: 1080, height: 1350 } });
  await p.goto('file://' + pf, { waitUntil: 'load' });
  await p.evaluate(() => document.fonts.ready);
  await p.pdf({ path: dest, width: '1080px', height: '1350px', printBackground: true, tagged: true, outline: true, preferCSSPageSize: true });
  await p.close();
  const faults = [...out.faults];
  // AL14-5 (chat 14b): the words the label style sets in capitals (each page's heading and the Illustrative chip) reach the
  // text in their own case through /ActualText, and each chart label's halo copy becomes a drawing, so the label is text once
  const own = [...D.heads.slice(1), D.site[2]].filter(Boolean);
  const tr = spawnSync('python3', ['-I', path.join(ROOT, 'work/build/app-kit/tools/pdf_tags.py'), dest, title, '1080', '1350', '--write', '--actual', JSON.stringify(own), '--halo-paths'], { encoding: 'utf8' });
  if (tr.status !== 0) faults.push('pdf_tags.py: ' + (tr.stderr || tr.stdout).trim().slice(0, 300));
  let tags = null;
  try { tags = JSON.parse(tr.stdout); } catch (e) { faults.push('pdf_tags.py printed no report'); }
  facts.pdf = { file, bytes: fs.statSync(dest).size, tags };
  // each page rendered at 1,080 px from the PDF itself, for export_checks.py's contrast on the file's own pixels
  const pr = spawnSync('pdftoppm', ['-r', '96', '-png', dest, path.join(dir, 'pdf-page')], { encoding: 'utf8' });
  if (pr.status !== 0) faults.push('pdftoppm: ' + (pr.stderr || '').trim().slice(0, 200));
  else {
    const pngs = fs.readdirSync(dir).filter((x) => /^pdf-page-\d+\.png$/.test(x)).sort();
    facts.views.forEach((v, i) => { if (pngs[i]) v.png = path.join(dir, pngs[i]); });
    if (pngs.length !== D.n) faults.push(`the PDF renders ${pngs.length} pages, not ${D.n}`);
  }
  if (o.export) manifest.files.push({ file, spec: spec.id, platform: spec.platform, format: 'pdf', tagged: true, title, pages: D.n, words: D.order,
    alt: `${title}: six pages on chart S18. ${D.s.alt}`, alt_short: `${title}: chart S18 in six pages.`, carried_by: spec.carried_by, layout: '384 by 480 px at 2.8125' });
  console.log(`  ${spec.id} PDF: ${file}, ${facts.pdf.bytes.toLocaleString('en-US')} bytes, ${D.n} pages${tags ? `; tagged ${tags.marked}, lang ${tags.lang}, title ${JSON.stringify(tags.title)}, figures ${tags.figures.join('/')}, headings ${tags.headings.join(' ')}, table ${tags.table}` : ''}`);
  return { ...out, faults };
}
