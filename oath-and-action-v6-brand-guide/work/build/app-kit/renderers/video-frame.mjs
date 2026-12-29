// Video frame renderer (chat 12b, CD-S7; contracts W-C1 to W-C4 in work/handoffs/phase-4/20261124_Chat-12b-Engineer-W-Notes.md,
// rulings DD12b-R1 in 20261124_Chat-12b-Design-Director-Notes.md): stills of the video on chart S04 that chapter 16's
// storyboard and vertical frame show (Rules 16.10 and 16.11), each exported at the true size of its row in the platform
// specifications table (video.vertical, 1080 by 1920; video.landscape, 1920 by 1080).
//
// A frame is laid out as a page at its pixels divided by its device scale (DD12b-R1: scale 2, a 540 by 960 page for the
// vertical frame, 960 by 540 for the storyboard's) and shown at that scale, so every part keeps the type tokens' proportions
// to the others: the export is that page captured at the device scale, and the guide's frame is that page, which the plate
// scales to its wrapper. Top to bottom, as the ruling orders them:
//   L8, the monogram, top right, 24 px in from the frame's right edge (Rule 12.3), the one mark outside the safe area; DR-382
//     (chat 14d): from y 18 on a landscape frame, wholly above the graphics-safe area, and none on an upright frame (sign false);
//   the chart, drawn by the chart kit's own code (K.draw on work/build/chart-kit/specs/<id>.json and its rows) at the
//     view's width on the layout page: the drawing K.draw returns, nothing redrawn, no title, measure line or notes;
//   the chart's source line, the kit's own element (K.figure's p.oac-source) in the kit's source-line type, under the chart;
//   the caption band, Charcoal, Inter 600 in Newsprint, two lines at most (Rule 16.11), its foot on the caption-safe foot;
//   no name plate unless a view asks for one;
//   the safe areas as an overlay a reader switches on (lib.mjs overlay), and drawn on in an export of their own.
// Every place and size in the content file is in the exported frame's pixels, as the ruling gives them; the renderer
// divides by the view's scale. The checks (oa-app.mjs, video_checks) run on the export page.
//
// Content keys: id, type "video-frame", guide, export_date, chart (a chart kit spec id, "s04"), charts ({id: [px]}, the
// plate's chart inputs), words_generator (default chapter 16's), views [{key, platform, scale, moment, export_name,
// safe (insets with exclude, for a row that has none), safe_basis ("platform" or "studio"), basis_key (the safe_labels key
// naming the basis), chart {px (on the layout page), x, y}, source {gap, x, w}, band {x, w | center, max_w; bottom, size,
// lh, pad_y, pad_x}, sign {w, edge, right, top} or false, name_plate (bool), floor_px}], plate_head, plate_line.
// DR-381 (chat 14d): a content file with keys: true draws DQ-4's numbered keys, as A38 does: each view's keys [[legend key, box
// in exported px, kind]], its caption_zone (captions alone; no other word may meet it), its orientation (ori) and the narrowest
// width the guide draws it (min_draw); the words of each key are the generator's legend.<key>
// Apply 2 (B32, FE7-12; B06, FE7-16): a dd4 view may name clean_name (the same frame with no caption drawn, for the edit)
// and name_plate.hang (the px its plate's box may hang left of the words' safe area, so its words share the captions'
// edge); the content file may name overlays [{from (a view's key), part (name-plate, band or sign), name}], each that part
// alone on a clear ground at the frame's size, and new_export_date, the date a file first made in this pass takes.
// B32: build_order (the chart's row keys in the voice's order); a view's build (A21: how many rows its chart has built) or
// builds [{n, name}] (A38: a clean frame for each build state). A dd4 chart view draws the chart as it stands at its own
// time (the words' frames.<view>.time): a row is built from the start of the first cue that names it, in the view's
// own cut's list. Its clean_name is then the whole chart, the last state, and the build state it shows is its clean twin.
// A build's name may carry its row's time as At-M-SS, which the kit holds to the cue list. The words' build_alts
// {<cut>: {<rows built>: alt}} give each state frame its alt in the manifest, {at} standing for the state's time, the
// cue's own start to the tenth of a second. keep_whole lists the phrases a caption line keeps whole (a name, a figure
// with its unit, a date); keep_whole_breaks [{phrase, cut, at}] records each break a ruling lets stand, by its cue's time. A wide chart view's question {x, top, px, style} (the
// video's question above the chart, in exported px); captions.<cut>.size and .lh (a cut's caption type); the words'
// cues_landscape (the wide cut's own cue list; without it both cuts share cues); captions.<cut>.width (the px a caption
// line may run, read against each line as drawn).
// B06 and B07 (the design director's Spec 7): an end view's place {gap, px, lh} (the line under the step that names where
// to act, from the words' place, a list of runs that each stay whole on a line) and wordmark {x, foot, h} (the display
// master on the Charcoal band, on an upright end frame alone); a name plate's lines 3 (name, role and our name, the
// words' name_plate.org, broken after each comma)
// Words (W-C2): `phase4_ch16_build.py --page-words all`, entry "A21": frames.<key>.caption, frames.<key>.alt,
// frames.<key>.time, source, name_plate, signature, safe_labels {vertical, landscape, buttons, controls}, switch. Until the
// generator prints them, the file OA_PAGE_WORDS_A21 names (a stand-in), and the plate records provisional_words.
import fs from 'fs';
import path from 'path';
import { createRequire } from 'module';
import { spawnSync } from 'child_process';
import { ROOT, esc, mark, pair_r, platform, safe_boxes, symbolize } from '../lib.mjs';   // B26 (Apply 3b; Spec 17b, R15): pair_r() sets the r alone in each title, section and figure line this renderer draws

export const type = 'video-frame';
const require = createRequire(import.meta.url);
const GEN16 = 'work/build/scripts/phase-4/phase4_ch16_build.py';
const CK = path.join(ROOT, 'work/build/chart-kit');
const L8 = 'work/build/assets/identity/lockups/20261229_L8-Monogram-Master.svg';
const L8_RATIO = 108 / 299.67;   // the master's viewBox, height to width
// Apply 2, B06 (FE7-04): the wordmark's display master, for an upright end frame's sign-off on its Charcoal band
const WM = 'work/build/assets/identity/wordmark/20261229_Wordmark-Display-Master.svg';
const WM_RATIO = 978.31 / 108;   // the master's viewBox, width to height

// ------------------------------------------------------------------------------------------------------------- words
let WORDS = null;
export function video_words(id, generator = GEN16) {
  if (WORDS && WORDS.__id === id) return WORDS;
  let got = null, from = null;
  if (fs.existsSync(path.join(ROOT, generator))) {
    const r = spawnSync('python3', ['-I', path.join(ROOT, generator), '--page-words', 'all'], { encoding: 'utf8', cwd: ROOT, maxBuffer: 16 * 1024 * 1024 });
    if (r.status === 0 && r.stdout.trim()) {
      const all = JSON.parse(r.stdout);
      if (all[id]) { got = all[id]; from = generator; }
    }
  }
  if (!got && process.env.OA_PAGE_WORDS_A21) {
    const all = JSON.parse(fs.readFileSync(process.env.OA_PAGE_WORDS_A21, 'utf8'));
    got = all[id] || null;
    from = process.env.OA_PAGE_WORDS_A21;
  }
  if (!got) throw new Error(`no words for ${id}: ${generator} prints none (--page-words all), and OA_PAGE_WORDS_A21 names no stand-in`);
  WORDS = { ...got, __id: id, __from: from };
  return WORDS;
}

// ------------------------------------------------------------------------------------------------------------- chart
let KITMOD = null;
const RUNS = {};
async function kit() {
  if (!KITMOD) {
    const m = await import(path.join(CK, 'oa-chart.mjs'));
    KITMOD = { m, K: m.load_kit(), C: require(path.join(CK, 'checks.js')) };
  }
  return KITMOD;
}
// the chart kit's run of a spec (its rows and faults), once a build
async function run_of(id) {
  if (!RUNS[id]) {
    const { m } = await kit();
    const sp = path.join(CK, 'specs', `${id}.json`);
    const spec = JSON.parse(fs.readFileSync(sp, 'utf8'));
    RUNS[id] = { spec, res: m.run_spec(spec, { grounds: ['newsprint'], widths: [1440, 390], spec_path: sp, sweep: false, no_narrow: true }) };
  }
  return RUNS[id];
}
// the kit's drawing at px wide with its faults by the kit's own checks, and the kit's own source-line element
export async function chart_parts(id, px) {
  const { m, K, C } = await kit();
  const { spec, res } = await run_of(id);
  const d = K.draw(spec, res.rows, { width: px, ground: 'newsprint', tokens: m.TOK.newsprint, extra: m.extra_rows({ datasets: res.datasets }) });
  const faults = [...res.faults, ...C.check_drawing(spec, d, m.TOK.newsprint, `${px} px for the video frame`)];
  const vb = d.svg.match(/viewBox="0 0 ([\d.]+) ([\d.]+)"/);
  // K.figure writes the source line as the guide prints it; the drawing goes in after, as web-page.mjs does
  const fig = K.figure(spec, res.rows, { id: 'vf21', svg: '<!--vf21-->', guide: true });
  const src = (fig.match(/<p class="oac-source"[^>]*>[\s\S]*?<\/p>/) || [null])[0];
  if (!src) faults.push('the chart kit wrote no source line (p.oac-source)');
  return { spec, svg: d.svg, w: vb ? +vb[1] : px, h: vb ? +vb[2] : d.height, faults, src, css: m.kit_parts().css };
}

// Apply 2, B32 (FE7-01, December 10, 2026), Engineer M: a chart frame's build states. The voice reads a dumbbell chart
// row by row, so a frame may show the chart with the first n rows of `order` built (the voice's order, row keys). The
// scale, every row's name, its gridline and the earlier year's dot and figure stand from the first frame. A row not yet
// built leaves out its later dot, the line between its two dots, the later figure with the patch behind it, the row's
// words and, in the row that carries it, the later year's name. Every element kept is the chart kit's own string, in
// its place, and with every row built the drawing is the kit's string unchanged: the last frame is the chart kit's
// drawing, pixel for pixel. Nothing is redrawn and nothing moves.
const rx = (t) => String(t).replace(/[.*+?^${}()|[\]\\]/g, '\\$&');
export function chart_build(svg, cs, order, n) {
  const L = cs.labels || {}, cats = L.categories, words = L.row_words || {};
  if (!/data-oa-form="dumbbell"/.test(svg) || !cats || L.to == null) throw new Error(`${cs.id}: a chart builds row by row only where it is a dumbbell with named rows and a later year`);
  const keys = Object.keys(cats);
  if (!Array.isArray(order) || order.length !== keys.length || new Set(order).size !== keys.length || order.some((k) => !(k in cats)))
    throw new Error(`${cs.id}: the build's order [${order}] is not the chart's rows [${keys}], each once`);
  if (!Number.isInteger(n) || n < 0 || n > keys.length) throw new Error(`${cs.id}: no build state ${n}; the chart has ${keys.length} rows`);
  if (n === keys.length) return svg;
  // each row's run of the drawing, from its name to the next row's name, in the drawing's own order
  const at = keys.map((k) => { const m = svg.indexOf(`>${esc(cats[k])}</text>`); return m < 0 ? -1 : svg.lastIndexOf('<text ', m); });
  const end = svg.lastIndexOf('</svg>');
  if (at.some((x, i) => x < 0 || (i && x <= at[i - 1])) || end < at[at.length - 1]) throw new Error(`${cs.id}: the drawing does not hold its rows' names in order, so its build cannot be read from it`);
  let out = svg.slice(0, at[0]);
  keys.forEach((k, i) => {
    let run = svg.slice(at[i], i + 1 < keys.length ? at[i + 1] : end);
    if (order.indexOf(k) >= n) {
      const cut = (re, what, least = 1) => {
        const c = (run.match(new RegExp(re.source, 'g')) || []).length;
        if (c < least || c > 1) throw new Error(`${cs.id}: the row ${k} holds ${c} of "${what}"; its build expects ${least ? 'one' : 'one or none'}`);
        run = run.replace(re, '');
      };
      if (words[k]) cut(new RegExp(`<text [^>]*>${rx(esc(words[k]))}</text>`), 'the row’s words');
      cut(/<line [^>]*class="oac-s-subject"[^>]*\/>/, 'the line between its dots');
      cut(new RegExp(`<circle [^>]*data-key="${rx(k)}\\|${rx(L.to)}"[^>]*/>`), 'the later dot');
      cut(/<rect [^>]*class="oac-f-surface"[^>]*\/>\s*<text [^>]*\boac-w7\b[^>]*>[^<]*<\/text>/, 'the later figure');
      cut(new RegExp(`<text [^>]*\\boac-t-tick\\b[^>]*>${rx(esc(L.to_label || L.to))}</text>`), 'the later year’s name', 0);
    }
    out += run;
  });
  return out + svg.slice(end);
}

// ------------------------------------------------------------------------------------------------------------- render
const r2 = (x) => +x.toFixed(3);
// A21's style (chat 12b), lifted from render() unchanged in chat 14 so A21 and A38 write the one video-frame.css the guide
// places once a type (the union of both; A38's rules are scoped to .vf38 and match nothing in A21's frames)
const VF21_CSS = `
.vf21{position:relative;box-sizing:border-box;overflow:hidden;background:var(--oa-color-surface-newsprint);color:var(--oa-color-text-primary-on-newsprint);font-kerning:normal;font-variant-ligatures:common-ligatures}
.vf21 p{margin:0}
.vf21-stack{position:absolute}
.vf21-stack .oac-svg{display:block;max-width:none}
.vf21 .oac-source{max-width:none}
.vf21 .ws-nb{white-space:nowrap}
.vf21-band{position:absolute;box-sizing:border-box;background:var(--oa-color-surface-charcoal);color:var(--oa-color-text-primary-on-charcoal)}
.vf21-band.c{left:0;right:0;margin:0 auto;width:fit-content}
.vf21-cap{font-family:var(--oa-type-body-font-family);font-weight:600;color:var(--oa-color-text-primary-on-charcoal);text-align:center}
.vf21-cap .ln{display:block;white-space:nowrap}
.vf21-np{position:absolute;box-sizing:border-box;background:var(--oa-color-surface-charcoal);color:var(--oa-color-text-primary-on-charcoal);font-family:var(--oa-type-body-font-family);font-weight:600}
.vf21-sign{position:absolute;display:block;color:var(--oa-color-text-primary-on-newsprint);--amp:var(--oa-color-identity-signature-on-newsprint)}
`;

// DR-381 (chat 14d): a key's legend words, the generator's legend.<key>, else A38's stand-in (SAID, below), listed as composed
const COMPOSED21 = [];
function said21(W, key) {
  const own = (W.legend || {})[key];
  if (own) return own;
  const x = SAID.legend[key];
  if (!x) throw new Error(`${W.__id}: no legend words for the key ${key}, and no stand-in`);
  COMPOSED21.push({ where: `${W.__id} legend.${key}`, words: x });
  return x;
}

// Apply 2, B32 (FE7-06): the video's question on a wide chart frame, one line in the title style's face; Q is the view's
// question {x, top, px, style, lh}, each in exported px, and q turns exported px into the layout page's
function chart_question(Q, text, q) {
  return `<p class="vf38-q ${Q.style || 'title'}" data-vf21-part="chart-question" style="left:${q(Q.x)}px;top:${q(Q.top)}px;font-size:${q(Q.px)}px;white-space:nowrap${Q.lh ? `;line-height:${Q.lh}` : ''}">${pair_r(esc(text), Q.style || 'title')}</p>`;
}

export async function render(spec) {
  if (spec.dd4) return render_dd4(spec);   // chat 14, DD-4a: A38 (below); A21 never sets dd4
  const css = VF21_CSS + VF38_CSS;
  const W = video_words(spec.id, spec.words_generator || GEN16);
  const views = [];
  let kit_css = '';
  const chart_faults = [], symbols = {};
  for (const v of spec.views) {
    const fw = W.frames && W.frames[v.key];
    if (!fw) throw new Error(`${spec.id}: the words print no frame ${v.key} (frames.${v.key})`);
    const row = platform(v.platform);
    const PW = row.width, PH = row.height;                 // the exported frame, px
    // its device scale; Apply 2 (Spec 9.2): from the layout page's width where the view names one, as A38's views do
    const k = v.layout ? PW / v.layout[0] : (v.scale || 2);
    const w = r2(PW / k), h = r2(PH / k);                  // the layout page, CSS px
    const q = (x) => r2(x / k);                            // a ruling's px on the layout page
    // the safe area: the row's own, or the content file's for a row that has none (video.landscape), in exported px
    const srow = v.safe ? { safe_area: v.safe } : row;
    const safe = safe_boxes(srow, PW, PH).safe || [0, 0, PW, PH];
    const excl = ((srow.safe_area && srow.safe_area.exclude) || []).map((e) => [e.x, e.y, e.width, e.height]);
    const c = v.chart || {};
    const dr = await chart_parts(spec.chart, c.px || 420);
    chart_faults.push(...dr.faults.map((f) => `${v.key}: ${f}`));
    kit_css = dr.css;
    // Apply 2, B32 (FE7-01): a view may show the chart with its first rows built, in the voice's order
    if (v.build != null) dr.svg = chart_build(dr.svg, dr.spec, spec.build_order || [], v.build);
    const s = v.source || {};
    const parts = [];
    // Apply 2, B32 (FE7-06): the video's question above a wide chart, for as long as the chart shows
    if (v.question) {
      if (!W.question) throw new Error(`${spec.id} ${v.key}: the view sets the question above its chart, and the words print no question`);
      parts.push(chart_question(v.question, W.question, q));
    }
    // DD12b-R1a: the frame's copy of the source line holds a table's code together ("Table A-1"), the words as the spec has them
    let src = (dr.src || '').replace(/\b([A-Z])-(\d+)\b/g, '<span class="ws-nb">$1-$2</span>');
    // Apply 2, B32 (Spec 9.2; the main session's ruling of December 10, 2026): an upright frame may carry a short source
    // line, the publisher, the record and the period, each phrase a run of the chart's whole line (DL14-10), as A38's
    // upright chart frame does; the whole line stays in the words (source) and is still checked against the chart's spec
    if (v.source_short) {
      if (!W.source_short) throw new Error(`${spec.id} ${v.key}: the view sets a short source line, and the words print none (source_short)`);
      const whole = dr.spec.source_line;
      for (const ph of W.source_short.replace(/^Source:\s*/, '').split(/(?:,\s|;\s|\.\s)/).map((x) => x.replace(/\.$/, '').trim()).filter(Boolean))
        if (!norm(whole).includes(norm(ph))) chart_faults.push(`${v.key}: the short source line's phrase "${ph}" is not in ${spec.chart}.json's source_line (DL14-10)`);
      src = `<p class="oac-source" data-role="source"><span class="oac-src-k">Source:</span> ${esc(W.source_short.replace(/^Source:\s*/, '')).replace(/\b([A-Z])-(\d+)\b/g, '<span class="ws-nb">$1-$2</span>')}</p>`;
    }
    const b = v.band || {};
    const cap = fw.caption || [];
    if (cap.length > 2) throw new Error(`${spec.id} ${v.key}: ${cap.length} caption lines; Rule 16.11 allows two`);
    // D4-1033 (chat 14d): A21's captions are the platform's words, marked as A38's are (DQ-1), so the guide reads their size
    // against the floor and contrast, as it reads A38's
    const capp = `<p class="vf21-cap" data-vf21-part="captions" data-oa-type="platform" STYLE>${cap.map((l) => `<span class="ln">${esc(l)}</span>`).join('')}</p>`;
    const cap_type = `font-size:${q(b.size || 32)}px;line-height:${q(b.lh || 44)}px`;
    if (b.full && s.in_band) {
      // the vertical frame (DD12b-R1a): one full-bleed Charcoal band from 16 px under the chart's last ink to the safe foot,
      // holding the source line 24 px down and the captions 16 px above its foot, each from x 120 to 780; the band's top is
      // set from the ink the build measures (build(), the second pass); here from the drawing's box
      parts.push(`<div class="vf21-stack" data-vf21-part="stack" style="left:${q(c.x ?? safe[0])}px;top:${q(c.y ?? safe[1])}px">`
        + `<div data-vf21-part="chart" style="width:${dr.w}px;height:${dr.h}px">${dr.svg}</div></div>`);
      const top = r2(q(c.y ?? safe[1]) + dr.h + q(b.from_ink ?? 16));
      const foot = q(b.foot);
      parts.push(`<div class="vf21-band oa-surface-charcoal" data-vf21-part="band" style="left:0;top:${top}px;width:${w}px;height:${r2(foot - top)}px">`
        + `<div data-vf21-part="source" style="position:absolute;left:${q(b.x)}px;top:${q(b.src_top ?? 24)}px;width:${q(b.w)}px">${src}</div>`
        + capp.replace('STYLE', `style="position:absolute;left:${q(b.x)}px;width:${q(b.w)}px;bottom:${q(b.pad_foot ?? 16)}px;${cap_type}${b.align ? `;text-align:${b.align}` : ''}"`) + `</div>`);
    } else {
      // the chart and its source line in one column on Newsprint, so the line sits its gap under the drawing
      parts.push(`<div class="vf21-stack" data-vf21-part="stack" style="left:${q(c.x ?? safe[0])}px;top:${q(c.y ?? safe[1])}px;width:${q(s.w ?? safe[2])}px">`
        + `<div data-vf21-part="chart" style="width:${dr.w}px;height:${dr.h}px">${dr.svg}</div>`
        + `<div data-vf21-part="source" style="margin-top:${q(s.gap ?? 24)}px;width:${q(s.w ?? safe[2])}px">${src}</div></div>`);
      if (cap.length && b.full) {
        // the storyboard's (DD12b-R1a): a full-bleed Charcoal band from 16 px above the first caption line's box to the
        // frame's foot, the lines centered, the last line's box ending at lines_foot
        const lh = b.lh || 44;
        const top = b.lines_foot - cap.length * lh - (b.pad_top ?? 16);
        parts.push(`<div class="vf21-band oa-surface-charcoal" data-vf21-part="band" style="left:0;top:${q(top)}px;width:${w}px;height:${r2(h - q(top))}px">`
          + capp.replace('STYLE', `style="position:absolute;left:${q(safe[0])}px;width:${q(safe[2])}px;top:${q(b.pad_top ?? 16)}px;${cap_type}"`) + `</div>`);
      } else if (cap.length) {
        const place = b.center ? `bottom:${q(PH - b.bottom)}px;max-width:${q(b.max_w)}px` : `left:${q(b.x)}px;width:${q(b.w)}px;bottom:${q(PH - b.bottom)}px`;
        parts.push(`<div class="vf21-band oa-surface-charcoal${b.center ? ' c' : ''}" data-vf21-part="band" style="${place};padding:${q(b.pad_y ?? 16)}px ${q(b.pad_x ?? 24)}px">`
          + capp.replace('STYLE', `style="${cap_type}"`) + `</div>`);
      }
    }
    if (v.name_plate && W.name_plate) {
      const np = v.name_plate === true ? {} : v.name_plate;
      parts.push(`<p class="vf21-np" data-vf21-part="name-plate" style="left:${q(np.x ?? safe[0])}px;bottom:${q(PH - (np.bottom ?? safe[1] + safe[3]))}px;font-size:${q(np.size || 32)}px;line-height:${q(np.lh || 44)}px;padding:${q(16)}px ${q(24)}px">${esc(W.name_plate)}</p>`);
    }
    let sign = null;
    const sg = v.sign === false ? null : (v.sign || {});
    if (sg) {
      // DR-382 (chat 14d): right and top, where a view gives them, else the edge on both
      const sw = sg.w || 96, edge = sg.edge ?? 24, sh = r2(sw * L8_RATIO), sr = sg.right ?? edge, st = sg.top ?? edge;
      parts.push(mark(L8, { cls: 'vf21-sign', width: q(sw), height: q(sh), label: W.signature || 'Oath & Action', red: 'signature',
        attrs: `data-vf21-part="sign" style="right:${q(sr)}px;top:${q(st)}px"` }));
      sign = [PW - sr - sw, st, sw, sh];
    }
    const raw = `<div class="vf21 oa-surface-newsprint" data-oa-theme="light" data-oa-application="${esc(spec.id)}" data-oa-view="${esc(v.key)}" style="width:${w}px;height:${h}px">`
      + parts.join('') + `</div>`;
    const sym = symbolize(raw);
    Object.assign(symbols, sym.symbols);
    // the overlay, on the layout page: the safe area's outline (2 px dashed at the exported size), each excluded box
    // hatched, each inset's figure in exported px, and the basis the page words name
    const L = W.safe_labels || {};
    if (spec.keys) {
      // DR-381 (chat 14d): DQ-4's layers, as A38 draws them (render_dd4): the safe box a dashed edge, the platform's own
      // parts and the caption zone hatched boxes, each with its legend words; the build keys them once the words are measured
      // Apply 2 (ES-C3): a key's entry may carry a fourth part, {key_at: [x, y]}, the place of its chip in exported px
      const layers = (v.keys || []).map(([key, bx, kind, opt]) => ({ x: q(bx[0]), y: q(bx[1]), w: q(bx[2]), h: q(bx[3]), kind, sw: q(2),
        label: said21(W, key), key, ...(key === 'watermark' ? { num_key: 'watermark' } : {}), ...(opt && opt.key_at ? { key_at: opt.key_at.map(q) } : {}) }));
      const clear = (v.keys || []).filter(([key, , kind]) => kind !== 'edge' && !/^caption_zone/.test(key)).map(([, bx]) => bx);
      views.push({ key: v.key, w, h, px: [PW, PH], scale: k, theme: 'light', platform: row.id, moment: fw.time || v.moment || null,
        html: sym.html, raw, alt: fw.alt, layers, live: safe, exclude: clear, caption_zone: v.caption_zone || null, sign, floor_px: v.floor_px || null,
        chart_px: dr.w, chart_h: dr.h, export_name: v.export_name, overlay_name: v.overlay_name || null, caption: cap, safe_basis: v.safe_basis || 'platform',
        source_gap: q(s.gap ?? 24), min_gap_band: v.min_gap_band ?? 16, band_from_ink: b.full && s.in_band ? q(b.from_ink ?? 16) : null, gap_src_cap: b.gap ?? 24,
        keyed: true, ori: v.ori || (PW > PH ? 'landscape' : 'vertical'), min_draw: v.min_draw || 262 });
      continue;
    }
    // the chips' words at overlay_label exported px (DD12b-Q3: a plate that opens with its overlay shown keeps them at 13 px
    // or more at its scale, so 16.11's frame, placed at half its layout page, sets them at 52 exported px, 26 on the page)
    const ls = q(v.overlay_label || 28);
    const chip_w = (t) => Math.round(t.length * ls * 0.68 + ls * 0.8);
    const chip_h = r2(ls * 1.6);
    const [sx, sy, sw_, sh_] = safe.map(q);
    const basis = L[v.basis_key || (v.platform === 'video.vertical' ? 'vertical' : 'landscape')] || (v.safe_basis !== 'studio' ? L.safe : null) || null;
    const ins = srow.safe_area || {};
    const fig = (n) => `${n} px`;
    // the figures' row in the top inset: the sides' figure at the left, the top's centered
    const row1 = r2(Math.max(q(2), sy / 2 - chip_h / 2));
    const layers = [{ x: sx, y: sy, w: sw_, h: sh_, kind: 'edge', sw: q(2), ls }];
    if (ins.left) layers.push({ x: 0, y: 0, w: 0, h: 0, kind: 'label', ls, label: fig(ins.left), lx: q(8), ly: row1 });
    if (ins.right && ins.right !== ins.left) layers.push({ x: 0, y: 0, w: 0, h: 0, kind: 'label', ls, label: fig(ins.right), lx: r2(w - q(8) - chip_w(fig(ins.right))), ly: row1 });
    if (ins.top) layers.push({ x: 0, y: 0, w: 0, h: 0, kind: 'label', ls, label: fig(ins.top), lx: r2(w / 2 - chip_w(fig(ins.top)) / 2), ly: row1 });
    if (ins.bottom) layers.push({ x: 0, y: 0, w: 0, h: 0, kind: 'label', ls, label: fig(ins.bottom), lx: r2(w / 2 - chip_w(fig(ins.bottom)) / 2), ly: r2(h - q(8) - chip_h) });
    // the basis: in the bottom inset, a chip a line, under any excluded box's name, where the inset has room; else on the
    // figures' row after the sides' figure
    if (basis) {
      const per = Math.max(8, Math.floor((w - 2 * q(16)) / (ls * 0.68)) - 2);
      const lines = [];
      for (const word of basis.split(' ')) { const last = lines[lines.length - 1]; if (last && (last + ' ' + word).length <= per) lines[lines.length - 1] = last + ' ' + word; else lines.push(word); }
      const below = Math.max(sy + sh_, ...excl.map((e) => q(e[1] + e[3]) + q(8) + chip_h)) + q(16);
      if (h - below - q(16) - chip_h >= lines.length * (chip_h + q(8))) {
        lines.forEach((t, i) => layers.push({ x: 0, y: 0, w: 0, h: 0, kind: 'label', ls, label: t, lx: q(8), ly: r2(below + i * (chip_h + q(8))) }));
      } else {
        layers.push({ x: 0, y: 0, w: 0, h: 0, kind: 'label', ls, label: basis, lx: r2(q(8) + (ins.left ? chip_w(fig(ins.left)) + q(16) : 0)), ly: row1 });
      }
    }
    for (const e of excl) {
      const [ex, ey, ew, eh] = e.map(q);
      const what = ew >= w * 0.9 ? (L.controls || null) : (L.buttons || null);
      layers.push({ x: ex, y: ey, w: ew, h: eh, kind: 'hatch-in', sw: q(2), ls, label: what,
        lx: what ? r2(Math.max(q(8), Math.min(w - chip_w(what) - q(8), ex + ew - chip_w(what)))) : null, ly: what ? r2(ey + (ew >= w * 0.9 ? q(8) : eh + q(8))) : null });
    }
    views.push({ key: v.key, w, h, px: [PW, PH], scale: k, theme: 'light', platform: row.id, moment: fw.time || v.moment || null,
      html: sym.html, raw, alt: fw.alt, layers, live: safe, exclude: excl, sign, floor_px: v.floor_px || null, chart_px: dr.w, chart_h: dr.h,
      export_name: v.export_name, overlay_name: v.overlay_name || null, caption: cap, safe_basis: v.safe_basis || 'platform',
      source_gap: q(s.gap ?? 24), min_gap_band: v.min_gap_band ?? 16,
      band_from_ink: b.full && s.in_band ? q(b.from_ink ?? 16) : null, gap_src_cap: b.gap ?? 24 });
  }
  const gen = spec.words_generator || GEN16;
  const from_gen = WORDS.__from === gen;
  const { spec: cs } = await run_of(spec.chart);
  return {
    id: spec.id, type, css, kit_css, views, symbols, chart_faults, source: W.source, chart_source: cs.source_line, keyed: !!spec.keys,
    composed: COMPOSED21.splice(0),
    switch_words: W.switch || 'Show the safe areas', words_from: WORDS.__from,
    ...(from_gen ? { words_records: [{ generator: gen, id: spec.id }] } : {}),
    plate: { head: spec.plate_head, line: spec.plate_line },
  };
}

// ------------------------------------------------------------------------------------------------------------- build
// Called by oa-app.mjs (R.build) for each content file of this type: per view, the export page, its facts and checks, the
// PNG at the row's pixels and the PNG with the safe areas drawn on, and the guide's frame; then the kit's plate.
// What a frame tells the checks, in the page: every word with its whole text, boxes, size and inks, and each part's box
function frame_facts() {
  const out = { words: [], parts: {} };
  const bg = (el) => { for (let e = el; e; e = e.parentElement) { const c = getComputedStyle(e).backgroundColor; if (c && c !== 'rgba(0, 0, 0, 0)' && c !== 'transparent') return c; } return 'rgb(255, 255, 255)'; };
  const root = document.querySelector('.vf21');
  const w = document.createTreeWalker(root, NodeFilter.SHOW_TEXT);
  // B26 (Apply 3b; R15): the pair's span (lib.mjs, pair_r) cuts its word's text into pieces for the
  // drawing, never for a reader. kjoin() joins a piece to the run before it when only kerning spans stand between the two
  // text nodes, with a space only where the pieces' own text holds one, and takes the piece's boxes into the run's (the
  // space that ends a line after a span among them), so every run and its boxes read as they did before the span
  const isK = (e) => !!e && e.nodeType === 1 && (e.tagName === 'SPAN' && e.attributes.length === 1 && /^letter-spacing:(?:0|-?[\d.]+em)$/.test(e.getAttribute('style') || ''));
  let kln = null;   // the text node the last run ends on
  const kjoin = (n, t) => {
    const last = out.words[out.words.length - 1];
    let kb = n.previousSibling; if (!kb && isK(n.parentNode)) kb = n.parentNode.previousSibling; while (kb && isK(kb)) kb = kb.lastChild;
    if (!(last && kb && kb === kln && (isK(n.parentNode) || isK(n.previousSibling)))) return false;
    const kr = document.createRange(); kr.selectNodeContents(n);
    const rects = [...kr.getClientRects()].filter((x) => x.width > 0.5 && x.height > 0.5).map((x) => [x.left, x.top, x.width, x.height]);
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
    const rects = [...r.getClientRects()].filter((x) => x.width > 0.5 && x.height > 0.5).map((x) => [x.left, x.top, x.width, x.height]);
    if (!rects.length) continue;
    kln = n;
    const svg = el.closest('svg');
    let size = parseFloat(cs.fontSize);
    if (svg && svg.viewBox && svg.viewBox.baseVal && svg.viewBox.baseVal.width) size *= svg.getBoundingClientRect().width / svg.viewBox.baseVal.width;
    const part = el.closest('[data-vf21-part]');
    out.words.push({ text: t, size: +size.toFixed(2), lh: svg || isNaN(parseFloat(cs.lineHeight)) ? null : parseFloat(cs.lineHeight), weight: cs.fontWeight, color: svg ? cs.fill : cs.color, bg: bg(el), svg: !!svg, tick: !!el.closest('.oac-t-tick') || /\boac-t-tick\b/.test(el.getAttribute('class') || ''),
      part: part ? part.getAttribute('data-vf21-part') : null, rects });
  }
  root.querySelectorAll('[data-vf21-part]').forEach((e) => {
    const b = e.getBoundingClientRect();
    out.parts[e.getAttribute('data-vf21-part')] = [b.left, b.top, b.width, b.height];
  });
  // the chart's ink: the drawing's own box of marks and words, inside its svg
  const svg = root.querySelector('[data-vf21-part="chart"] svg');
  if (svg) {
    const sb = svg.getBoundingClientRect(); let x0 = 1e9, y0 = 1e9, x1 = -1, y1 = -1;
    svg.querySelectorAll('text, circle, rect, line, path, polyline').forEach((x) => { const b = x.getBoundingClientRect(); if (b.height || b.width) { x0 = Math.min(x0, b.left); y0 = Math.min(y0, b.top); x1 = Math.max(x1, b.right); y1 = Math.max(y1, b.bottom); } });
    out.chart_ink_bottom = y1; out.chart_box = [sb.left, sb.top, sb.width, sb.height]; out.parts.ink = [x0, y0, x1 - x0, y1 - y0];
  }
  // Rule 05.1's dark panels: each element painted Charcoal or Prussian, the outermost of nested ones, as the kit gathers them
  const DARK = { 'rgb(18, 18, 18)': 'charcoal', 'rgb(31, 45, 90)': 'prussian' };
  const darkOf = (e) => DARK[getComputedStyle(e).backgroundColor];
  out.dark = [];
  root.querySelectorAll('*').forEach((e) => {
    const k = darkOf(e); if (!k) return;
    for (let q = e.parentElement; q && q !== root.parentElement; q = q.parentElement) if (darkOf(q)) return;
    const b = e.getBoundingClientRect(); if (b.width < 1 || b.height < 1) return;
    out.dark.push({ color: k, tag: e.tagName.toLowerCase(), cls: String(e.getAttribute('class') || '').slice(0, 40), rect: [b.left, b.top, b.width, b.height] });
  });
  return out;
}

const norm = (s) => String(s || '').normalize('NFKC').replace(/[‘’]/g, "'").replace(/[“”]/g, '"').replace(/−/g, '-')
  .replace(/[  ]/g, ' ').replace(/\s+/g, ' ').trim().toLowerCase();
const lum = (c) => { const m = String(c).match(/[\d.]+/g); if (!m) return null; return m.slice(0, 3).map((x) => +x / 255).map((x) => (x <= 0.04045 ? x / 12.92 : ((x + 0.055) / 1.055) ** 2.4)).reduce((a, x, i) => a + x * [0.2126, 0.7152, 0.0722][i], 0); };
const ratio = (a, b) => { const x = lum(a), y = lum(b); if (x == null || y == null) return null; return (Math.max(x, y) + 0.05) / (Math.min(x, y) + 0.05); };
const inside = (r, b, tol = 0.75) => r[0] >= b[0] - tol && r[1] >= b[1] - tol && r[0] + r[2] <= b[0] + b[2] + tol && r[1] + r[3] <= b[1] + b[3] + tol;
// Apply 2, B32 (the design director's Spec 9.1 and 9.2): a caption line and the question over a chart are set by their
// line boxes, a caption's two lines filling the caption zone's first 108 px and the question's line starting on the safe
// area's top. A face's own box is taller than such a line (Inter's 56 px on a 54 px line, Inter Tight's 58 px on 48),
// so its rect hangs a pixel or two past the line above and below while its letters stay inside. For these two parts a
// word is read on its line box: its rect cut back to its line's height, about its middle.
const line_box = (x, rr, scale = 1) => (x.lh && (x.part === 'captions' || x.part === 'chart-question') && rr[3] > x.lh * scale
  ? [rr[0], rr[1] + (rr[3] - x.lh * scale) / 2, rr[2], x.lh * scale] : rr);
const hits = (a, b, tol = 0.5) => a[0] < b[0] + b[2] - tol && b[0] < a[0] + a[2] - tol && a[1] < b[1] + b[3] - tol && b[1] < a[1] + a[3] - tol;

// DD12b-Q5b (W12b-3): the overlay that lib.mjs draws in Charcoal ink vanishes where it crosses A21's full-bleed Charcoal
// band. The overlay sits in the frame's outer svg, outside the page (.oa-app-art), where the renderer's own style cannot
// reach it (the guide holds every kit style to .oa-app-art, PR-M1), so the renderer adds a Newsprint twin to each line in
// the overlay's markup, with inline styles from tokens: the dashed outline's twin dashes in its gaps, the hatched box's
// twin hatch between its lines and a Newsprint edge just inside its Charcoal one. Over Newsprint the twins are Newsprint
// on Newsprint and change nothing; over the band they draw the outline and the hatch in Newsprint. lib.mjs is untouched.
const NC = 'var(--oa-color-surface-newsprint)';
export function overlay_two_inks(svg) {
  // CD12b-R8: the overlay takes the frame's light theme, never the guide's: its chips and inks resolve Newsprint's tokens,
  // from a group inside the overlay's own, whose class the plate's switch and data-oa-app-switch="none" find as written
  const open = '<g class="oa-app-safe" aria-hidden="true">';
  let out = svg;
  const i = out.indexOf(open), j = out.lastIndexOf('</g>');
  if (i >= 0 && j > i) out = out.slice(0, i + open.length) + '<g class="oa-surface-newsprint" data-oa-theme="light">' + out.slice(i + open.length, j) + '</g>' + out.slice(j);
  out = out.replace(/<rect class="edge" x="([\d.-]+)" y="([\d.-]+)" width="([\d.-]+)" height="([\d.-]+)" stroke-width="([\d.]+)" stroke-dasharray="([\d.]+) ([\d.]+)"\/>/g,
    (m, x, y, w, h, sw, on, off) => m + `<rect x="${x}" y="${y}" width="${w}" height="${h}" style="fill:none;stroke:${NC};stroke-width:${sw};stroke-dasharray:${off} ${on};stroke-dashoffset:${off}"/>`);
  out = out.replace(/<rect class="hatch" style="fill:url\(#oa-app-hatch\)" x="([\d.-]+)" y="([\d.-]+)" width="([\d.-]+)" height="([\d.-]+)"\/><rect class="solid" x="[\d.-]+" y="[\d.-]+" width="[\d.-]+" height="[\d.-]+" stroke-width="([\d.]+)"\/>/g,
    (m, x, y, w, h, sw) => m + `<rect x="${x}" y="${y}" width="${w}" height="${h}" style="fill:url(#oa-app-hatch-nc)"/>`
      + `<rect x="${+x + 2 * sw}" y="${+y + 2 * sw}" width="${Math.max(0, w - 4 * sw)}" height="${Math.max(0, h - 4 * sw)}" style="fill:none;stroke:${NC};stroke-width:${sw}"/>`);
  if (out.includes('url(#oa-app-hatch-nc)')) out = out.replace('</pattern></defs>', `</pattern><pattern id="oa-app-hatch-nc" width="8" height="8" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><rect x="4" width="3" height="8" style="fill:${NC};fill-opacity:.6"/></pattern></defs>`);
  return out;
}

// every word the frame shows must be in its alt (D4-211, D4-299); axis numbers between the first and last tick count as
// carried when the alt gives both ends of the scale
const pct = (s) => s.replace(/(\d)\s*%/g, '$1 percent');
// a word is carried when the alt holds it whole: "50" is not carried by "2050", nor "4.7" by "47.7"
const carried = (A, t) => { const x = pct(norm(t)); const e = x.replace(/[.*+?^${}()|[\]\\]/g, '\\$&');
  return new RegExp(`(^|[^\\w.])${e}(?![\\w]|\\.\\d)`).test(A) || (/^\W|\W$/.test(x) && A.includes(x)); };

// B2 (DR-428, chat 15d; on by default since chat 16, DR-435): the whole-run rule. The pieces a line draws side by side
// in one style join into one run first, and the alt must hold the whole run, as the line draws it: "03 The" with "bill"
// elsewhere fails. Off, a word is each text node the frame draws, as above, so a run split by markup ("03 The" and "bill"
// glued to its label chip) passes when its pieces stand anywhere in the alt. The rule is on for every application; set
// OA_ALT_WHOLE_RUN=0 for one build only to compare against the old reading (oa-app.mjs passes the environment to each
// application's process). alt_misses(words, alt, { whole: true }) turns it on for one call.
export const WHOLE_RUN = !/^(0|off|false|no)$/i.test(process.env.OA_ALT_WHOLE_RUN || '');
// ED15c-2 (chat 15d): chapters 24 and 25's renderers (report-page.mjs for A44, print-piece.mjs, slide-deck.mjs) use the
// rule now, whatever the switch says: each calls whole_runs() as it renders, in its application's own process, so every
// alt_misses() call of that build (kit-frame.mjs's AX-3 list and alt check included) reads whole runs
let WHOLE_NOW = WHOLE_RUN;
// ED15c-2 (chat 15d, the editor's two asks): with whole_runs() the rule also reads a line as the page reads it. A label
// chip set inside a line (A46's "H.99011 [ILLUSTRATIVE] for December 15") stays a run of its own, and the line's pieces
// on either side of it join as one run, so the sentence reads whole and the chip's word is left to the description; a
// mark hidden from a screen reader between two pieces (the pillars' arrow, BR-S1) leaves the run, which reads its pieces
// as a list, a comma between each. B2's switch alone (OA_ALT_WHOLE_RUN) reads neither, so the list sent to Dustin stands
let AS_PAGE = false;
export function whole_runs(on = true) { WHOLE_NOW = !!on || WHOLE_RUN; AS_PAGE = !!on; }
// Two drawn pieces are one run when neither is an axis tick, they share size, weight, ink, ground, part and label, and the
// second starts on the line the first ends on (their boxes overlap by half the shorter's height), at most 0.35 of that
// height after the first's last letter (a word space is about 0.23 of it; a label chip's margin, keyline and padding put
// its words further off, so a chip stays a run of its own). Pieces with no boxes never join.
const RUN_GAP = 0.35;
const same_style = (a, b) => ['size', 'weight', 'color', 'bg', 'svg', 'part', 'label'].every((k) => (a[k] ?? null) === (b[k] ?? null));
// b after a on a's last line: the space between a's last letter and b's first (gap) and the shorter line's height (h), or
// null where b does not start on that line (their boxes overlap by less than half the shorter's height), starts before a
// ends, or either has no box
function after(a, b) {
  const ra = a.rects && a.rects[a.rects.length - 1], rb = b.rects && b.rects[0];
  if (!ra || !rb) return null;
  const h = Math.min(ra[3], rb[3]);
  const over = Math.min(ra[1] + ra[3], rb[1] + rb[3]) - Math.max(ra[1], rb[1]);
  if (over < 0.5 * h) return null;
  // a face turned 180 degrees (the tent's face A on its flat sheet, its sizes read negative) draws its line right to left
  const gap = a.size < 0 && b.size < 0 ? ra[0] - (rb[0] + rb[2]) : rb[0] - (ra[0] + ra[2]);
  return gap > -0.5 ? { gap, h } : null;
}
function joins(a, b) {
  if (a.tick || b.tick || !same_style(a, b)) return false;
  const g = after(a, b);
  return g !== null && g.gap <= RUN_GAP * g.h;
}
// a label chip's word sits its margin, keyline and padding after the run's last letter (0.90 to 0.95 of the shorter line
// on every chip of A45 to A49 as built), and the line's next piece continues the run when it starts within the chip's
// padding and keyline and a word space after the chip's word (A46's "for December 15", 0.44); a piece set further off
// (A45's tracker head, "Step 2 of 6: Hearing" 0.94 after the bill's chip) stays a run of its own
const CHIP_BEFORE = 1.25, CHIP_AFTER = 0.7;
const near = (a, b, k) => { const g = after(a, b); return g !== null && g.gap <= k * g.h; };
// the drawn pieces as runs: [{ text, parts, tick }], in drawing order; a run's text puts a space between its pieces unless
// the second opens on a closing mark or the first ends on a hyphen, slash or opening mark. A soft hyphen (a break the
// renderer allows, drawn only where the line breaks there) is no letter of the run
const shy = (t) => String(t).replace(/\u00ad/g, '');
export function line_runs(words) {
  const out = [];
  let cur = null, last = null, held = null;
  const add = (run, t, sep) => {
    const sp = sep || (/^[,.;:!?)\]’”]/.test(t) || /[-‐/(\[‘“]$/.test(run.text) ? '' : ' ');
    run.text += sp + t;
    if (sep) run.parts.push(sep.trim());
    run.parts.push(t);
  };
  for (const x of words) {
    const t = shy(x.text);
    // as the page reads it (whole_runs()): the piece after a chip or a hidden mark joins the run before it
    if (held) {
      const h = held; held = null;
      if (!x.tick && same_style(h.last, x) && (h.mark ? joins(h.mark, x) : near(h.chip, x, CHIP_AFTER))) {
        add(h.run, t, h.mark ? ', ' : ''); cur = h.run; last = x;
        continue;
      }
      if (h.chip) { cur = h.chip_run; last = h.chip; }
    }
    if (AS_PAGE && x.hidden_mark) {
      // a hidden mark is never a run; one set after a run's last piece holds the run open for the piece after it
      if (cur && last && !last.chip && !last.tick && joins(last, x)) held = { run: cur, last, mark: x };
      continue;
    }
    if (AS_PAGE && x.chip && cur && last && !last.chip && !last.tick && near(last, x, CHIP_BEFORE)) {
      // a chip set on a run's line, its margin after the run's last letter: a run of its own, the line's run held open
      const chip_run = { text: t, parts: [t], tick: false };
      out.push(chip_run);
      held = { run: cur, last, chip: x, chip_run };
      continue;
    }
    if (cur && last && joins(last, x)) add(cur, t);
    else {
      cur = { text: t, parts: [t], tick: !!x.tick };
      out.push(cur);
    }
    last = x;
  }
  return out;
}
// a run is carried when the alt holds its pieces in order, a space or none between each, bounded as carried() bounds a word
const carried_run = (A, parts) => {
  if (parts.length === 1) return carried(A, parts[0]);
  const xs = parts.map((p) => pct(norm(p)));
  const e = xs.map((x) => x.replace(/[.*+?^${}()|[\]\\]/g, '\\$&')).join(' ?');
  const re = new RegExp(`(^|[^\\w.])${e}(?![\\w]|\\.\\d)`);
  return re.test(A) || ((/^\W/.test(xs[0]) || /\W$/.test(xs[xs.length - 1])) && new RegExp(e).test(A));
};
export function alt_misses(words, alt, o = {}) {
  const whole = o.whole ?? WHOLE_NOW;
  const A = pct(norm(whole ? shy(alt) : alt));
  const ticks = words.filter((x) => x.tick).map((x) => x.text);
  const ends = ticks.length >= 2 && carried(A, ticks[0]) && carried(A, ticks[ticks.length - 1]);
  const miss = [];
  if (whole) {
    for (const r of line_runs(words)) {
      if (r.tick && ends) continue;
      if (!carried_run(A, r.parts)) miss.push(r.text);
    }
    return [...new Set(miss)];
  }
  for (const x of words) {
    if (x.tick && ends) continue;
    if (!carried(A, x.text)) miss.push(x.text);
  }
  return [...new Set(miss)];
}

export async function build({ r, spec, o, browser, dir, facts, manifest, stem, fonts, tokens }) {
  const L = await import('../lib.mjs');
  const faults = [...r.chart_faults];
  if (norm(r.source) !== norm(r.chart_source)) faults.push(`the words' source line is not ${spec.chart}.json's source_line (Rule 16.10: the source line as the chart's spec carries it)`);
  const sprite = L.identity_sprite(r.symbols);
  const views = [], frames = [];
  facts.views = facts.views || [];
  // chat 14 (DD-4a, DQ-4): A38's keys and twins come from kit-frame.mjs; one numbering for each shape's views; DR-381
  // (chat 14d): A21's too
  const KF = r.dd4 || r.keyed ? await kitframe() : null;
  if (r.composed && r.composed.length) facts.composed = r.composed;
  const NUMS = { landscape: new Map(), vertical: new Map() };
  for (const v of r.views) {
    const vf = [];
    const W = Math.round(v.w), H = Math.round(v.h);
    if (Math.abs(W - v.w) > 1e-6 || Math.abs(H - v.h) > 1e-6) vf.push(`the layout page ${v.w} by ${v.h} px is not whole pixels at scale ${v.scale}`);
    const head = (extra = '') => `<!doctype html>
<html lang="en" data-oa-theme="light">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>${esc(`${spec.id} ${v.key}`)}</title>
<style>${fonts}</style>
<style>${tokens}</style>
<style>${r.kit_css}</style>
<style>html,body{margin:0;padding:0}body{background:var(--oa-color-surface-newsprint)}.oa-app-art{position:relative;overflow:hidden;width:${W}px;height:${H}px}
${r.css}${extra}</style>
</head>
`;
    const pf = path.join(dir, `export-${v.key}.html`);
    fs.writeFileSync(pf, head() + `<body>${sprite}<div class="oa-app-art">${v.html}</div></body>\n</html>\n`);
    const p = await browser.newPage({ viewport: { width: W, height: H }, deviceScaleFactor: v.scale });
    await p.goto('file://' + pf, { waitUntil: 'load' });
    await p.evaluate(() => document.fonts.ready);
    let f = await p.evaluate(frame_facts);
    // DD12b-R1: the source line sits its gap under the chart's last ink, not under the drawing's box, which the kit pads;
    // the margin is set from the ink measured here, the page written again and measured again
    // DD12b-R1a: on the vertical frame the band's top sits from_ink under the ink, its foot where it was
    const band_re = /(data-vf21-part="band" style="left:0;top:)(-?[\d.]+)(px;width:[\d.]+px;height:)(-?[\d.]+)(px)/;
    if (f.chart_ink_bottom > 0 && v.band_from_ink != null && f.parts.band && band_re.test(v.html)) {
      const want = +(f.chart_ink_bottom + v.band_from_ink).toFixed(3), now = f.parts.band[1];
      if (Math.abs(want - now) > 0.01) {
        const m = v.html.match(band_re); const foot = +m[2] + +m[4];
        const fix = (h) => h.replace(band_re, `$1${want}$3${+(foot - want).toFixed(3)}$5`);
        v.html = fix(v.html); v.raw = fix(v.raw);
        fs.writeFileSync(pf, head() + `<body>${sprite}<div class="oa-app-art">${v.html}</div></body>\n</html>\n`);
        await p.goto('file://' + pf, { waitUntil: 'load' });
        await p.evaluate(() => document.fonts.ready);
        f = await p.evaluate(frame_facts);
      }
    }
    const src_re = /(data-vf21-part="source" style="margin-top:)(-?[\d.]+)(px)/;
    if (f.chart_ink_bottom > 0 && f.parts.source && src_re.test(v.html)) {
      const want = +(f.chart_ink_bottom + v.source_gap).toFixed(3), now = f.parts.source[1];
      if (Math.abs(want - now) > 0.01) {
        const re = src_re;
        const m0 = +v.html.match(re)[2];
        const fix = (h) => h.replace(re, `$1${+(m0 + want - now).toFixed(3)}$3`);
        v.html = fix(v.html); v.raw = fix(v.raw);
        fs.writeFileSync(pf, head() + `<body>${sprite}<div class="oa-app-art">${v.html}</div></body>\n</html>\n`);
        await p.goto('file://' + pf, { waitUntil: 'load' });
        await p.evaluate(() => document.fonts.ready);
        f = await p.evaluate(frame_facts);
      }
    }
    if (v.dd4 && v.anchor) {
      const A = v.anchor, rs = f.words.filter((x) => x.part === A.part).flatMap((x) => x.rects);
      if (rs.length) {
        const cur = A.edge === 'top' ? Math.min(...rs.map((rr) => rr[1])) : Math.max(...rs.map((rr) => rr[1] + rr[3]));
        const d = +(A.at / v.scale - cur).toFixed(3);
        const re = new RegExp(`(data-vf21-part="${A.el}" style="[^"]*?${A.edge}:)(-?[\\d.]+)(px)`);
        if (Math.abs(d) > 0.01 && re.test(v.html)) {
          const fix = (hh) => hh.replace(re, (m0, a, n, b) => `${a}${+(+n + (A.edge === 'top' ? d : -d)).toFixed(3)}${b}`);
          v.html = fix(v.html); v.raw = fix(v.raw);
          fs.writeFileSync(pf, head() + `<body>${sprite}<div class="oa-app-art">${v.html}</div></body>\n</html>\n`);
          await p.goto('file://' + pf, { waitUntil: 'load' });
          await p.evaluate(() => document.fonts.ready);
          f = await p.evaluate(frame_facts);
        }
      }
    }
    const X = (b) => b.map((x) => +(x * v.scale).toFixed(2));          // layout px to the exported frame's px
    const live = v.live;
    const words = f.words.map((x) => ({ ...x, lh: x.lh != null ? +(x.lh * v.scale).toFixed(2) : null, rects: x.rects.map(X) }));
    const parts = Object.fromEntries(Object.entries(f.parts).map(([k, b]) => [k, X(b)]));
    // the checks: every word inside the live box and clear of every excluded box (L8 is Rule 12.3's, outside it); the parts
    // clear of each other; each HTML word 4.5 to 1 or more on its ground; the floor, where the view names one; the alt
    for (const x of words) {
      if (x.part === 'sign') continue;
      if (v.dd4) { vf.push(...dd4_word_faults(v, x)); if (!x.svg) { const cr = ratio(x.color, x.bg); if (cr !== null && cr < 4.5) vf.push(`"${x.text.slice(0, 40)}" at ${cr.toFixed(2)} to 1`); } continue; }
      for (const rr0 of x.rects) {
        const rr = line_box(x, rr0);
        // DR-381 (chat 14d): where a view names its caption zone, the captions stand for the player's own and are judged by
        // that zone alone, and the zone holds nothing else (AL-58, as A38's frames keep it)
        if (v.caption_zone && x.part === 'captions') { if (!inside(rr, v.caption_zone)) { vf.push(`"${x.text.slice(0, 40)}" (captions) leaves the caption zone at [${rr.map(Math.round)}]`); break; } continue; }
        if (!inside(rr, live)) { vf.push(`"${x.text.slice(0, 40)}" leaves the safe area at [${rr.map(Math.round)}]`); break; }
        if (v.exclude.some((e) => hits(rr, e))) { vf.push(`"${x.text.slice(0, 40)}" sits in an excluded box at [${rr.map(Math.round)}]`); break; }
        if (v.caption_zone && hits(rr, v.caption_zone)) { vf.push(`"${x.text.slice(0, 40)}" sits in the caption zone at [${rr.map(Math.round)}] (AL-58)`); break; }
      }
      if (v.floor_px && x.size * v.scale < v.floor_px - 0.01) vf.push(`"${x.text.slice(0, 40)}" at ${x.size * v.scale} px, under the ${v.floor_px} px floor`);
      if (!x.svg) { const cr = ratio(x.color, x.bg); if (cr !== null && cr < 4.5) vf.push(`"${x.text.slice(0, 40)}" at ${cr.toFixed(2)} to 1`); }
    }
    // the parts that hold words (the chart's ink, the source line, the captions, a name plate) keep clear of each other; the
    // band is a ground, so it may run to the frame's edges and under the app's buttons (DD12b-R1a), and is judged by its gaps
    const pnames = ['ink', 'source', 'captions', 'name-plate', 'chart-question', ...(v.dd4 ? ['question', 'end-words', 'placeholder'] : [])].filter((k) => parts[k]);
    for (let i = 0; i < pnames.length; i++) for (let j = i + 1; j < pnames.length; j++) {
      if (hits(parts[pnames[i]], parts[pnames[j]])) vf.push(`the ${pnames[i]} and the ${pnames[j]} overlap`);
    }
    if (v.dd4) vf.push(...dd4_part_faults(v, parts, words));
    for (const k of pnames.filter((x) => x !== 'ink' && !v.dd4)) {
      if (k === 'captions' && v.caption_zone) { if (!inside(parts[k], v.caption_zone, 1)) vf.push('the captions leave the caption zone'); continue; }
      if (!inside(parts[k], live)) vf.push(`the ${k} leaves the safe area`);
      // Apply 2, B32 (Spec 9.1): the source line against the boxes a platform covers, line by line as its words stand,
      // as dd4_part_faults reads A38's (its block runs the full width while its last line stops short)
      const src_lines = k === 'source' ? words.filter((x) => x.part === 'source').flatMap((x) => x.rects) : [];
      if (v.exclude.some((e) => (src_lines.length ? src_lines.some((rr) => hits(rr, e)) : hits(parts[k], e)))) vf.push(`the ${k} meets an excluded box`);
      if (v.caption_zone && hits(parts[k], v.caption_zone)) vf.push(`the ${k} meets the caption zone`);
    }
    const from_ink = v.band_from_ink != null ? v.band_from_ink * v.scale : 16;   // exported px
    if (parts.band && parts.ink && parts.band[1] < parts.ink[1] + parts.ink[3] + from_ink - 0.5) vf.push(`the band starts ${(parts.band[1] - parts.ink[1] - parts.ink[3]).toFixed(1)} px under the chart's ink, under ${from_ink}`);
    if (parts.captions && parts.source && parts.source[1] < parts.captions[1] && parts.captions[1] - (parts.source[1] + parts.source[3]) < (v.gap_src_cap ?? 24) - 0.5)
      vf.push(`the source line ends ${(parts.captions[1] - parts.source[1] - parts.source[3]).toFixed(1)} px above the captions, under ${v.gap_src_cap ?? 24}: the stack overflows; take the next scale (DD12b-R1a)`);
    if (v.dd4 && !v.alt) v.alt = dd4_alt(v, words, r);
    const am = alt_misses(words, v.alt);
    if (am.length) vf.push(`the alt lacks ${am.length} of the frame's words: ${am.slice(0, 8).map((x) => `"${x.slice(0, 50)}"`).join(', ')}`);
    if (!v.alt || norm(v.alt).length < 15) vf.push('no alt of 15 characters or more');
    const src_words = words.filter((x) => x.part === 'source');
    const src_end = src_words.length ? Math.max(...src_words.flatMap((x) => x.rects.map((rr) => rr[1] + rr[3]))) : null;
    if (parts.band && src_end != null && src_end <= parts.band[1] + 0.5 && parts.band[1] - src_end < v.min_gap_band - 0.01) vf.push(`the source line ends ${(parts.band[1] - src_end).toFixed(1)} px above the caption band, under ${v.min_gap_band}`);
    const rec = { key: v.key, platform: v.platform, layout: [W, H], scale: v.scale, px: v.px, live, exclude: v.exclude, parts,
      chart_ink_bottom: f.chart_ink_bottom != null ? +(f.chart_ink_bottom * v.scale).toFixed(2) : null, source_end: src_end,
      source_lines: src_words.length ? new Set(src_words.flatMap((x) => x.rects.map((rr) => Math.round(rr[1])))).size : 0,
      gap_source_band: parts.band && src_end != null ? +(parts.band[1] - src_end).toFixed(2) : null,
      sizes: [...new Set(words.map((x) => +(x.size * v.scale).toFixed(2)))].sort((a, b) => a - b), words: words.length, faults: vf };
    // DD12b-R1a: Rule 05.1 on the light frame, as C5 judges a page: Newsprint 60 to 85 percent of the whole frame, one dark
    // panel at most, Pillar Red within 5 percent (L8's red counted), by tools/screen_shares.py on the frame at its pixels
    const shot = path.join(dir, `frame-${v.key}.png`);
    await p.screenshot({ path: shot, clip: { x: 0, y: 0, width: W, height: H } });
    const bi = path.join(dir, `shares-${v.key}.in.json`), bo = path.join(dir, `shares-${v.key}.out.json`);
    fs.writeFileSync(bi, JSON.stringify([{ png: shot, vh: v.px[1], width: v.px[0], theme: 'light', dark: f.dark.map((d) => ({ ...d, rect: X(d.rect).map(Math.round) })) }]));
    const sr = spawnSync('python3', ['-I', path.join(ROOT, 'work/build/app-kit/tools/screen_shares.py'), '--batch', bi, bo], { encoding: 'utf8' });
    if (sr.status !== 0) vf.push('the Rule 05.1 measure did not run: ' + (sr.stderr || sr.stdout).trim().slice(0, 200));
    else {
      const scr = JSON.parse(fs.readFileSync(bo, 'utf8'))[0][0];
      rec.rule_05_1 = { newsprint: scr.newsprint, dark: scr.dark, red: scr.red, panels: scr.panels };
      if (!(v.dd4 && v.kind === 'host')) vf.push(...scr.faults.map((x) => `Rule 05.1: ${x}`));
    }
    let legend = null;
    if (v.keyed) {
      // DR-381 (chat 14d): A21's words for tools/export_checks.py and its keys, as A38's below
      rec.words = words.map((x) => ({ text: x.text, size: +(x.size * v.scale).toFixed(2), weight: x.weight, part: x.part, svg: x.svg, rects: x.rects }));
      rec.marks = [];
      rec.reds = await p.evaluate(() => [...document.querySelectorAll('.vf21 [data-red]')].map((e) => e.getAttribute('data-red')));
      if (v.caption_zone) rec.caption_zone = v.caption_zone;
      const kf = []; legend = [];
      const marks = await p.evaluate(dd4_marks);
      v.layers = KF.key_layers(v.layers, { W, H, words: f.words, marks, min_draw: v.min_draw, nums: NUMS[v.ori], legend, faults: kf, clear_layers: true, edge_slide: true });
      vf.push(...kf);
      rec.keys = v.layers.filter((x) => x.label).map((x) => ({ n: x.label, at: [x.lx, x.ly], size_px: +(x.ls * v.scale).toFixed(1), drawn_px: +(x.ls * v.min_draw / W).toFixed(1) }));
      rec.legend = legend;
    }
    if (v.dd4) {
      // chat 14: A38's words for tools/export_checks.py, which measures each word's contrast on the export's pixels
      rec.words = words.map((x) => ({ text: x.text, size: +(x.size * v.scale).toFixed(2), weight: x.weight, part: x.part, svg: x.svg, rects: x.rects }));
      rec.marks = [];
      rec.zones = v.zones; delete rec.live;   // the renderer checks each word against its zones above (AL-58)
      rec.reds = await p.evaluate(() => [...document.querySelectorAll('.vf21 [data-red]')].map((e) => e.getAttribute('data-red')));
      const kf = []; legend = [];
      const marks = await p.evaluate(dd4_marks);
      // CD2-S2 (DR-390, chat 14d): a key the corners cannot hold seeks a place on its own box's edge before the nearest free place
      v.layers = KF.key_layers(v.layers, { W, H, words: f.words, marks, min_draw: v.min_draw, nums: NUMS[v.ori], legend, faults: kf, clear_layers: !!v.dd4, edge_slide: true });
      vf.push(...kf);
      rec.keys = v.layers.map((x) => ({ n: x.label, at: [x.lx, x.ly], size_px: +(x.ls * v.scale).toFixed(1), drawn_px: +(x.ls * v.min_draw / W).toFixed(1) }));
      rec.legend = legend;
    }
    // the exports: the frame at the row's pixels, and the same with the safe areas drawn on
    if (o.export && v.export_name) {
      const file = stem(v.export_name) + '.png';
      fs.copyFileSync(shot, path.join(o.exports, file));
      for (const plat of [v.platform, ...(v.dd4 ? v.also : [])]) manifest.files.push({ file, spec: spec.id, platform: plat, format: 'png', theme: 'light', size: `${v.px[0].toLocaleString('en-US')} by ${v.px[1].toLocaleString('en-US')} px`,
        view: v.key, device_scale: v.scale, ...(v.safe_basis === 'studio' ? { safe_basis: 'studio' } : {}), ...(v.dd4 ? dd4_manifest(v, r) : {}) });
      rec.png = file;
      if (v.overlay_name) {
        await p.addStyleTag({ content: L.PLATE_CSS + '.oa-app-safe{display:inline}' });
        let ov = overlay_two_inks(L.overlay(W, H, v.layers).replace(/<rect class="hatch" /g, '<rect class="hatch" style="fill:url(#oa-app-hatch)" '));
        if (v.dd4 || v.keyed) ov = KF.chips_last(KF.twin_lines(ov));   // CR-2 (chat 14b): the keys draw last
        await p.evaluate(({ svg }) => { document.querySelector('.oa-app-art').insertAdjacentHTML('beforeend', svg); }, { svg: `<svg viewBox="0 0 ${W} ${H}" width="${W}" height="${H}" style="position:absolute;left:0;top:0" aria-hidden="true">${ov}</svg>` });
        const of = stem(v.overlay_name) + '.png';
        await p.screenshot({ path: path.join(o.exports, of), clip: { x: 0, y: 0, width: W, height: H } });
        manifest.files.push({ file: of, spec: spec.id, platform: v.platform, format: 'png', theme: 'light', size: `${v.px[0].toLocaleString('en-US')} by ${v.px[1].toLocaleString('en-US')} px`,
          view: v.key, device_scale: v.scale, overlay: 'safe areas', ...(v.safe_basis === 'studio' ? { safe_basis: 'studio' } : {}), ...(v.dd4 ? { still: true, legend } : v.keyed ? { legend } : {}),
          // DR-390, DR-393 (chat 14d): the safe-areas file's own note, the editor's words, where the content file gives one
          ...(v.overlay_note ? { note: v.overlay_note } : {}) });
        rec.overlay_png = of;
      }
    }
    await p.close();
    // Apply 2, B32 (FE7-12): the files an editor cuts with, each drawn on a page of its own once the view's page is closed,
    // so no export that stood before is drawn any other way than it was
    if (o.export && v.export_name && v.dd4 && (v.clean_name || (v.cuts || []).length || v.builds)) vf.push(...(await edit_files({ browser, head, sprite, v, W, H, o, spec, stem, manifest, rec, shot, parts, dir })));
    facts.views.push(rec);
    faults.push(...vf.map((x) => `${v.key}: ${x}`));
    // the guide build gives every id in a specimen its specimen's prefix and rewrites url(#...) in the fragment, but not the
    // plate style's .hatch rule in the head, so a hatched box names its pattern inline (an inline style beats that rule)
    let fr = overlay_two_inks(L.frame({ w: W, h: H, html: v.html, alt: v.alt, layers: v.layers, page: { id: spec.id, key: v.key, type: spec.type } })
      .replace(/<rect class="hatch" /g, '<rect class="hatch" style="fill:url(#oa-app-hatch)" '));
    if (v.dd4 || v.keyed) fr = KF.chips_last(KF.twin_lines(fr).replace(/(id="|url\(#)(oa-app-hatch(?:-nc)?)([")])/g, `$1$2-${spec.id.toLowerCase()}-${v.key}$3`))
      .replace('<g class="oa-surface-newsprint" data-oa-theme="light">', '<g class="oa-surface-newsprint" data-oa-theme="light" data-oa-keyed>')
      // CR-9 (chat 14b): A38's frame holds its own ground's inks on any stage
      .replace('<div xmlns="http://www.w3.org/1999/xhtml" class="oa-app-art"', '<div xmlns="http://www.w3.org/1999/xhtml" class="oa-app-art oa-surface-newsprint"');
    frames.push(fr);
    views.push({ key: v.key, w: W, h: H, theme: 'light', alt: v.alt, html: fr, ...(legend && legend.length ? { legend } : {}), ...(rec.rule_05_1 ? { screens: [{ screen: 'the whole frame', ...rec.rule_05_1 }] } : {}) });
    const r5 = rec.rule_05_1 || {};
    console.log(`  ${spec.id} ${v.key}: ${W} by ${H} px at ${v.scale} (${v.px.join(' by ')}); ink to ${rec.chart_ink_bottom}, band ${parts.band ? parts.band.map(Math.round).join(',') : '-'}, source ${parts.source ? Math.round(parts.source[1]) + ' to ' + src_end : '-'} (${rec.source_lines} lines), captions ${parts.captions ? Math.round(parts.captions[1]) + ' to ' + Math.round(parts.captions[1] + parts.captions[3]) : '-'}; Newsprint ${r5.newsprint}, dark ${r5.dark}, red ${r5.red}, ${r5.panels} panel(s); ${vf.length} fault(s)`);
  }
  if (r.dd4) faults.push(...(await dd4_files({ r, spec, o, manifest, stem, facts, tokens, browser, fonts, dir })));
  facts.faults = faults;
  return {
    faults, kit_css: r.kit_css, sprite,
    plates: [{ id: spec.id, html: L.plate({ id: spec.id.toLowerCase(), head: r.plate.head || spec.id, line: r.plate.line, css: r.css, frames, switch_words: r.switch_words }) }],
    guide: { type: spec.type, css: r.css, views, words_from: r.words_from, symbols: r.symbols, switch_words: r.switch_words,
      ...(r.words_records ? { words_records: r.words_records } : {}) },
  };
}

// ============================================================================================================= chat 14
// DD-4a (the design director, chat 14, December 1, 2026; AL-55 to AL-63; DL14-3 to DL14-5; DQ-1 and DQ-4), Engineer V:
// A38, the video frames YouTube, TikTok, Instagram's Reels and LinkedIn share. Every line below is read only when the
// content file sets dd4, which A21's never does, so A21 draws, exports and places as it did (its run order proves 0 pixels
// differing). A38 takes:
//   views with no chart (kind "title", "host", "end") beside the chart frames (kind "chart", A21's own structure with A38's
//     figures); the parts question, step, tagline, name plate (a Newsprint plate), placeholder (Rule 16.8's frame over the
//     whole picture) and a caption band fitted to its lines;
//   a per-view safe area from a row (video.landscape_graphics_safe, video.vertical_shared) and zones no frame word may
//     meet (the caption zone, the control band, YouTube's watermark box, the end screen's box, TikTok's column);
//   DQ-4's numeral keys (kit-frame.mjs's key_layers, read by a dynamic import, so A21's inputs stay as they were) with a
//     live legend each view hands the plate; captions marked data-oa-type="platform" (DQ-1);
//   the caption files (AL-57: WebVTT and SubRip from one cue list) and the transcript (AL-59).
const GEN23 = 'work/build/scripts/phase-4/phase4_ch23_build.py';
const VF38_CSS = `
.vf38-q{position:absolute;margin:0;color:var(--oa-color-text-primary-on-newsprint);text-wrap:balance}
.vf38-q.title{font-family:var(--oa-type-title-font-family);font-weight:var(--oa-type-title-font-weight);line-height:var(--oa-type-title-line-height);letter-spacing:var(--oa-type-title-letter-spacing)}
.vf38-q.section{font-family:var(--oa-type-section-font-family);font-weight:var(--oa-type-section-font-weight);line-height:var(--oa-type-section-line-height);letter-spacing:var(--oa-type-section-letter-spacing)}
.vf38-tag{margin:0;font-family:var(--oa-type-h3-font-family);font-weight:var(--oa-type-h3-font-weight);line-height:var(--oa-type-h3-line-height);letter-spacing:var(--oa-type-h3-letter-spacing);color:var(--oa-color-text-primary-on-newsprint)}
.vf38-tag .ln,.vf38-np .ln{display:block}
.vf38-band{position:absolute;box-sizing:border-box;background:var(--oa-color-surface-charcoal)}
.vf38-cap{position:absolute;margin:0;font-family:var(--oa-type-body-font-family);font-weight:600;color:var(--oa-color-text-primary-on-charcoal)}
.vf38-cap .ln{display:block;white-space:nowrap}
.vf38-ph{position:absolute;box-sizing:border-box;border:1px solid var(--oa-color-border-strong)}
.vf38-ph .cm{position:absolute;background:var(--oa-color-border-strong)}
.vf38-ph .cmh{width:12px;height:1px}.vf38-ph .cmv{width:1px;height:12px}
.vf38-ph .tlh{top:-1px;left:-19px}.vf38-ph .tlv{top:-19px;left:-1px}.vf38-ph .trh{top:-1px;right:-19px}.vf38-ph .trv{top:-19px;right:-1px}
.vf38-ph .blh{bottom:-1px;left:-19px}.vf38-ph .blv{bottom:-19px;left:-1px}.vf38-ph .brh{bottom:-1px;right:-19px}.vf38-ph .brv{bottom:-19px;right:-1px}
.vf38-phw{position:absolute;margin:0;font-family:var(--oa-type-body-font-family);font-weight:var(--oa-type-body-font-weight);line-height:1.35;color:var(--oa-color-text-primary-on-newsprint)}
.vf38-phw .ln{display:block}.vf38-phw .ln:first-child{font-weight:600}
.vf38-np{position:absolute;margin:0;box-sizing:border-box;background:var(--oa-color-surface-newsprint);border:1px solid var(--oa-color-border-strong);color:var(--oa-color-text-primary-on-newsprint);font-family:var(--oa-type-body-font-family);font-weight:400;line-height:1.25;white-space:nowrap}
.vf38-np b{font-weight:600}
.vf38.host .vf21-sign{background:var(--oa-color-surface-newsprint);box-shadow:0 0 0 8px var(--oa-color-surface-newsprint)}
.vf38-pl{margin:0;font-family:var(--oa-type-body-font-family);font-weight:400;color:var(--oa-color-text-primary-on-newsprint)}
.vf38-pl .nb{white-space:nowrap}
.vf38-wm{position:absolute;display:block;color:var(--oa-color-text-primary-on-charcoal);--amp:var(--oa-color-identity-signature-on-charcoal)}
`;

// The words: chapter 23's generator prints A38 (--page-words all, read-only); until it does, each word a frame shows is a
// stand-in from DD-4a's drafts and chapter 16's approved captions, listed (composed) and named in the notes' "Composed"
const SAID = {
  question: 'Which age groups reported voting in 2024?',
  step: 'Our step, with its date and place, waits on the research lead.',
  name: 'Dustin Cathcart', role: 'Founder and Editor',
  placeholder: { landscape: ['Placeholder', 'Dustin Cathcart on camera, from the chest up', '16:9, the whole frame'],
    vertical: ['Placeholder', 'Dustin Cathcart on camera, from the chest up', '9:16, the whole frame'] },
  host: 'Here is what the Census Bureau’s survey shows.',
  chart: 'Citizens 18 to 24 reported voting at 47.7 percent, down 3.7 points.',
  older: 'Those 65 and over stayed near 75 percent.',
  gap: 'So the gap between the youngest and the oldest grew from 23 points to 27.',
  source_short: 'Source: U.S. Census Bureau, Current Population Survey, Table A-1, November 2020 and 2024. Self-reported voting; margins of error computed by Oath & Action.',
  legend: {
    title_safe: 'The title-safe area, EBU R 95’s graphics-safe box: 96 px in at each side, 54 px at the top and the foot',
    caption_zone_landscape: 'The caption zone, x 96 to 1,824 and y 848 to 972, where the player’s captions land: captions and nothing else',
    controls: 'The player’s controls, the bottom 108 px: our estimate, not measured',
    watermark: 'YouTube’s watermark, 192 by 192 px at the lower right of the title-safe area: our estimate, not measured',
    end_screen: 'YouTube’s end screen, x 1,152 to 1,824 and y 54 to 824, left empty for the elements a creator places in YouTube Studio',
    shared_safe: 'The area every app leaves clear: 288 px in at the top, 192 at the right, 672 at the foot and 120 at the left, the larger of YouTube Shorts’, TikTok’s, Reels’ and LinkedIn’s on each side',
    tiktok_buttons: 'TikTok’s buttons, x 780 to 960 from y 840',
    caption_zone_vertical: 'The caption zone, x 120 to 780 and y 1,128 to 1,248, where the app’s captions land: captions and nothing else',
  },
};
const COMPOSED38 = [];
const said = (W, where, v, fallback) => { if (v != null && v !== '') return v; COMPOSED38.push({ where, words: fallback }); return fallback; };

// one line of words, broken into lines of at most n characters at word boundaries
export function wrap_chars(text, n) {
  const out = [];
  for (const w of String(text).split(/\s+/).filter(Boolean)) {
    const last = out[out.length - 1];
    if (last != null && (last + ' ' + w).length <= n) out[out.length - 1] = last + ' ' + w; else out.push(w);
  }
  return out;
}
// AL-57: a spoken text cut at its own phrases into cues of one or two lines of n characters at most
export function cues_of(text, n) {
  const words = String(text).split(/\s+/).filter(Boolean), cues = [];
  let cur = [];
  const fits = (ws) => wrap_chars(ws.join(' '), n).length <= 2;
  for (let i = 0; i < words.length; i++) {
    const next = [...cur, words[i]];
    if (cur.length && !fits(next)) {
      // back up to the last phrase end (a comma, semicolon, colon or stop) inside the cue, where one exists
      let cut = -1;
      for (let j = cur.length - 1; j > 0; j--) if (/[,;:.?!]$/.test(cur[j - 1]) && j >= Math.ceil(cur.length / 2)) { cut = j; break; }
      if (cut > 0) { cues.push(cur.slice(0, cut).join(' ')); cur = [...cur.slice(cut), words[i]]; } else { cues.push(cur.join(' ')); cur = [words[i]]; }
    } else cur = next;
  }
  if (cur.length) cues.push(cur.join(' '));
  return cues;
}
// Apply 2, B32 (FE7-02, FE10-09; Rule 16.11's row "Pace", the research lead's F5 and the main session's ruling of December
// 10, 2026): the words a voice says for a run of script. A plain word is one. A numeral counts as the words a voice says,
// a hyphened number one word: "47.7" is forty-seven point seven (3), "2024" twenty twenty-four (2), "1.0" one point zero
// (3), "12,353" twelve thousand three hundred fifty-three (5), "A-1" A one (2), "Regulations.gov" Regulations dot gov (3),
// "USBC-2026-0760" U S B C twenty twenty-six zero seven six zero (10); "%" and "$" each add their word. The same count,
// in Python, is check-dimensions.py's spoken_words(); the two are tested on one list of cases.
const int_words = (v) => (v < 100 ? 1 : v < 1000 ? 2 + (v % 100 ? 1 : 0) : v < 1e6 ? int_words(Math.floor(v / 1000)) + 1 + (v % 1000 ? int_words(v % 1000) : 0)
  : int_words(Math.floor(v / 1e6)) + 1 + (v % 1e6 ? int_words(v % 1e6) : 0));
function number_words(part) {
  const [int, dec] = part.replace(/,/g, '').split('.');
  if (dec === undefined && /^0\d+$/.test(int)) return int.length;                    // a leading zero: digit by digit
  const v = parseInt(int, 10);
  if (dec === undefined && !part.includes(',') && int.length === 4 && v >= 1100 && v <= 2099) {   // a year, said in two halves
    const yy = v % 100;
    return v % 1000 === 0 || yy === 0 ? 2 : yy < 10 ? 3 : 2;
  }
  return int_words(v) + (dec !== undefined ? 1 + dec.length : 0);                   // "point" and each digit after it
}
export function spoken_words(text) {
  let n = 0;
  for (const raw of String(text).split(/\s+/)) {
    let t = raw.replace(/^[“"‘'(\[]+/, '').replace(/[”"’')\],.?:;!]+$/, '');
    if (!t) continue;
    if (!/\d/.test(t)) { n += /^[A-Za-z][\w-]*(\.[A-Za-z]{2,})+$/.test(t) ? 2 * t.split('.').length - 1 : 1; continue; }
    if (t.startsWith('$')) { n += 1; t = t.slice(1); }
    if (t.endsWith('%')) { n += 1; t = t.slice(0, -1); }
    const code = /[A-Za-z]/.test(t) && /-/.test(t);                                  // letters and figures joined by hyphens: a code
    for (const part of t.split(/[-–/]/)) {
      if (!part) continue;
      if (/^[A-Za-z]+$/.test(part)) n += code && part.length > 1 && part === part.toUpperCase() ? part.length : 1;
      else if (/^\d[\d,]*(\.\d+)?$/.test(part)) n += number_words(part);
      else n += 1;
    }
  }
  return n;
}
// Rule 16.11's pace, where a content file names none: 160 words a minute or fewer across the video (the low end of the
// BBC Subtitle Guidelines' 160 to 180), and 0.3 seconds on screen for each spoken word. Apply 3 (DR-487): a content file
// may also set the length its video holds to (pace.seconds) and the spoken words its script holds to (pace.spoken_words);
// each cut's list is then held to both, and the kit writes them into the caption files' manifest entries with the pace
export const PACE = { words_a_minute: 160, seconds_a_word: 0.3 };
// a cue's spoken words: its text without the speaker's name a caption sets before the first words
const cue_spoken = (c, who) => spoken_words(cue_text(c).replace(who ? new RegExp(`^${rx(who)}:\\s*`) : /^$/, ''));

// a cue's own lines where the editor breaks it at a phrase (a lines list, or a line break in its text), else its text
// broken at n characters; and its words as one run, for the timing and the transcript (the editor's request, chat 14)
export const cue_lines = (c, n) => (Array.isArray(c.lines) && c.lines.length ? c.lines : /\n/.test(c.text || '') ? String(c.text).split(/\n/).map((x) => x.trim()).filter(Boolean) : wrap_chars(c.text, n));
export const cue_text = (c) => (Array.isArray(c.lines) && c.lines.length ? c.lines.join(' ') : String(c.text || '').replace(/\s*\n\s*/g, ' ')).trim();
// Apply 2, B32 (the main session's answer of December 10, 2026): when each row of a chart's build lands in one cut's cue
// list, in the build's order: the start of the first cue that names the row. A frame draws the chart as it stands at its
// own time, so a row counts as built from the second its cue starts.
const secs_of = (x) => String(x).split(':').reduce((a, n) => a * 60 + +n, 0);
const mmss = (t) => `${Math.floor(t / 60)}:${String(Math.floor(t % 60)).padStart(2, '0')}`;
// the research lead's U2: a state's time is its cue's own start, with its tenth where it has one (0:13.8)
const mmss_t = (t) => { const d = Math.round(t * 10) % 10; return mmss(Math.round(t * 10) / 10) + (d ? `.${d}` : ''); };
export function build_times(cs, order, list) {
  const cats = (cs.labels || {}).categories || {};
  return order.map((k) => { const c = cats[k] ? list.find((x) => norm(cue_text(x)).includes(norm(cats[k]))) : null; return c ? c.start : null; });
}
const ts = (s, sep) => { const ms = Math.round(s * 1000); const h = Math.floor(ms / 3600000), m = Math.floor(ms / 60000) % 60, x = Math.floor(ms / 1000) % 60, r = ms % 1000;
  return `${String(h).padStart(2, '0')}:${String(m).padStart(2, '0')}:${String(x).padStart(2, '0')}${sep}${String(r).padStart(3, '0')}`; };
// AL-57's timing: each cue on screen 1 to 7 seconds at 20 characters a second or fewer; here 15, with a floor of 1.5 s
const dur = (t) => Math.min(7, Math.max(1.5, +(t.length / 15).toFixed(1)));
// CE3 and ST-3 (chat 14b): a WebVTT file may carry a NOTE block after its header (the script's Illustrative label);
// SubRip takes no comment, so its manifest note carries the label
export function write_cues(cues, n, note = null) {
  const vtt = ['WEBVTT', '', ...(note ? [`NOTE ${String(note).replace(/-->/g, '->')}`, ''] : [])], srt = [];
  cues.forEach((c, i) => {
    const lines = cue_lines(c, n);
    vtt.push(`${ts(c.start, '.')} --> ${ts(c.end, '.')}`, ...(c.speaker ? [`<v ${c.speaker}>${lines[0]}`, ...lines.slice(1)] : lines), '');
    srt.push(String(i + 1), `${ts(c.start, ',')} --> ${ts(c.end, ',')}`, ...lines, '');
  });
  return { vtt: vtt.join('\n'), srt: srt.join('\n') };
}
// the stand-in cue list, one for both cuts (each file breaks the lines at its own width): the question, the host, the
// chart's words as chapter 16 captions them and the whole source line as spoken (Rule 16.12, DL14-5), then the step
export function stand_in_cues(W38, src_line, step) {
  // every text cut into cues of two lines at the vertical cut's 34 characters, so each fits two lines in both files
  const said = [
    { text: `Dustin Cathcart: ${W38.question}`, speaker: 'Dustin Cathcart', frame: 'title', at: 0 },
    { text: SAID.host, frame: 'host' },
    { text: SAID.chart, frame: 'chart', at: 8 },
    { text: SAID.older, frame: 'chart' },
    { text: SAID.gap, frame: 'chart' },
    { text: src_line.replace(/^Source:\s*/, 'Our source: '), frame: 'chart', source: true },
    { text: step, frame: 'end' },
  ];
  const seq = said.flatMap((c) => cues_of(c.text, 34).map((t, i) => ({ ...c, text: t, ...(i ? { at: undefined, speaker: undefined } : {}) })));
  let t = 0;
  return seq.map((c) => { if (c.at != null && c.at > t) t = c.at; const d = dur(c.text); const { at, ...x } = c; const out = { ...x, start: +t.toFixed(3), end: +(t + d).toFixed(3) }; t += d; return out; });
}

async function kitframe() { return import('./kit-frame.mjs'); }
export function code_inputs(spec) { return spec.dd4 || spec.keys ? ['work/build/app-kit/renderers/kit-frame.mjs'] : []; }

const box_in = (b, k) => b.map((x) => r2(x / k));
async function render_dd4(spec) {
  const KF = await kitframe();
  let all = {};
  try { all = KF.page_words(spec.words_generator || GEN23); } catch (e) { all = {}; }
  // PR-M1 part 2 and PR-M2's renderer half (chat 14b): a content file may carry its own words (spec.words, the keys
  // PAGES['A38'] holds), so a producer's video draws its own question, cues and transcript; without them only A38 itself
  // reads chapter 23's words, and any other id faults rather than drawing A38's words under its own name
  const own = spec.words && typeof spec.words === 'object' ? spec.words : null;
  const W = own || (spec.id === 'A38' ? (all.A38 || {}) : {});
  const words_fault = !own && spec.id !== 'A38' ? [`${spec.id}: its content file holds no words and chapter 23's generator prints none for it; A38's question, cues and transcript are not drawn under another id (PR-M2)`] : [];
  const shared = all.A30 || {};
  const from_gen = !own && spec.id === 'A38' && !!all.A38;
  const Z = spec.zones;
  const question = said(W, 'A38 question', W.question, SAID.question);
  const step = said(W, 'A38 step', W.step, SAID.step);
  // the locked line exactly (H01), in two lines broken after "answers" as X's header breaks it (A30's two lines)
  const tl0 = W.tagline || shared.tagline || ['A country that answers', 'to its people.'];
  const tag_lines = Array.isArray(tl0) ? tl0 : [tl0.replace(/\s+to its people\.$/, ''), 'to its people.'];
  const tagline = tag_lines.join(' ');
  if (tagline !== 'A country that answers to its people.') throw new Error(`A38: the tagline reads "${tagline}", not the locked line (H01)`);
  const np = W.name_plate || {};
  const np_name = said(W, 'A38 name_plate.name', np.name, SAID.name), np_role = said(W, 'A38 name_plate.role', np.role, SAID.role);
  // Apply 2, B06 (FE12-10): our name after the title, where the words give it (name_plate.org)
  const np_org = np.org || null;
  // Apply 2, B07 (FE7-05): the end frame's line that names where to act, a list of runs that each stay whole on a line
  const place = W.place ? (Array.isArray(W.place) ? W.place : [W.place]) : null;
  const views = [], symbols = {};
  let kit_css = '';
  const chart_faults = [...words_fault];
  const { spec: cs } = await run_of(spec.chart);
  const src_line = cs.source_line;
  const short = said(W, 'A38 source_short', W.source_short, SAID.source_short);
  // DL14-10: each phrase of the short line is the whole line's own
  const phrases = short.replace(/^Source:\s*/, '').split(/(?:,\s|;\s|\.\s)/).map((x) => x.replace(/\.$/, '').trim()).filter(Boolean);
  const short_faults = phrases.filter((p) => !norm(src_line).includes(norm(p))).map((p) => `the short source line's phrase "${p}" is not in s04.json's source_line (DL14-10)`);
  // the cue list: the editor's (W.cues), else the stand-in; each frame shows the cue spoken at its moment
  const cues = (W.cues && W.cues.length) ? W.cues : (COMPOSED38.push({ where: 'A38 cues', words: '(the stand-in cue list, below)' }), stand_in_cues({ question }, src_line, step));
  // Apply 2, B32 (FE7-07): the wide cut may take a cue list of its own (cues_landscape), set in two-line cues at its own
  // width; without one both cuts share cues, as they did. A frame shows the cue its own cut holds at its moment.
  const cue_lists = { vertical: cues, landscape: (W.cues_landscape && W.cues_landscape.length) ? W.cues_landscape : cues };
  const cue_for = (kind, cut) => cue_lists[cut].find((c) => c.frame === kind) || null;
  const leg = (key) => said(W, `A38 legend.${key}`, (W.legend || {})[key], SAID.legend[key]);
  for (const v of spec.views) {
    const fw = (W.frames || {})[v.key] || {};
    const row = platform(v.platform);
    const PW = row.width, PH = row.height;
    const k = v.layout ? PW / v.layout[0] : v.scale;
    const w = r2(PW / k), h = r2(PH / k);
    const q = (x) => r2(x / k);
    const ori = v.zones, z = Z[ori];
    const parts = [];
    const cap_n = spec.captions[ori].chars;
    const cue = fw.caption ? null : cue_for(v.kind, ori);
    const cap = fw.caption || (cue ? cue_lines(cue, cap_n) : []);
    if (!fw.caption) COMPOSED38.push({ where: `A38 frames.${v.key}.caption`, words: cap.join(' / ') });
    if (cap.length > 2) throw new Error(`A38 ${v.key}: ${cap.length} caption lines; Rule 16.11 allows two`);
    // Apply 2, B32 (FE10-08): a cut's caption size and line where the content file sets them, else Rule 16.11's first sizes
    const csz = spec.captions[ori].size || (ori === 'landscape' ? 40 : 37.5), clh = spec.captions[ori].lh || (ori === 'landscape' ? 46 : 43.125);
    const capp = (style) => `<p class="vf38-cap" data-vf21-part="captions" data-oa-type="platform" style="${style};font-size:${q(csz)}px;line-height:${q(clh)}px">${cap.map((l) => `<span class="ln">${esc(l)}</span>`).join('')}</p>`;
    const full_band = (top) => {
      // one full-bleed Charcoal band from top to the frame's foot (landscape) or the safe foot (vertical), the captions at
      // its foot: centered in the title-safe width, the last line's box ending at y 956; flush left at x 120, ending 1,232
      const foot = ori === 'landscape' ? PH : z.band_foot;
      const cstyle = ori === 'landscape'
        ? `left:${q(96 - 0)}px;width:${q(1728)}px;text-align:center;bottom:${q(foot - z.lines_foot)}px`
        : `left:${q(120)}px;width:${q(660)}px;text-align:left;bottom:${q(foot - z.lines_foot)}px`;
      return `<div class="vf38-band oa-surface-charcoal" data-vf21-part="band" style="left:0;top:${q(top)}px;width:${w}px;height:${r2(q(foot) - q(top))}px">${cap.length ? capp('position:absolute;' + cstyle.replace(/left:([\d.]+)px/, (m0, x) => `left:${x}px`)) : ''}</div>`;
    };
    let alt_lead = '', src_html = null, chart = null, anchor = null, builds = null;
    // DR-382 (chat 14d): L8 on a landscape frame 24 px from the side and from y 18, wholly above the graphics-safe area; none
    // on an upright frame, which each app signs with our avatar and handle (sign false)
    const sg = v.sign === false ? null : { right: 24, top: 24, ...(v.sign || {}) };
    const l8 = sg ? ', with the L8 monogram at its top right' : '';
    if (v.kind === 'title' || v.kind === 'end') {
      const Q = v.kind === 'title' ? v.question : v.step, text = v.kind === 'title' ? question : step;
      const pos = v.kind === 'title' ? `bottom:${r2(h - q(Q.foot))}px` : `top:${q(Q.top)}px`;
      anchor = v.kind === 'title' ? { part: 'question', el: 'question', edge: 'bottom', at: Q.foot } : { part: 'step', el: 'end-words', edge: 'top', at: Q.top };
      if (v.kind === 'title') parts.push(`<p class="vf38-q ${Q.style}" data-vf21-part="question" style="left:${q(Q.x)}px;${pos};width:${q(Q.w)}px;font-size:${Q.size}px${Q.lh ? `;line-height:${Q.lh}` : ''}">${pair_r(esc(text), Q.style)}</p>`);
      else {
        const T = v.tagline, P = v.place;
        if (P && !place) throw new Error(`A38 ${v.key}: the view sets a place line under the step, and the words give no place`);
        parts.push(`<div data-vf21-part="end-words" style="position:absolute;left:${q(Q.x)}px;${pos};width:${q(Q.w)}px">`
          + `<p class="vf38-q ${Q.style}" data-vf21-part="step" style="position:static;font-size:${Q.size}px">${pair_r(esc(text), Q.style)}</p>`
          + (P ? `<p class="vf38-pl" data-vf21-part="place" style="margin-top:${q(P.gap)}px;font-size:${q(P.px)}px;line-height:${q(P.lh)}px">${place.map((x) => `<span class="nb">${esc(x)}</span>`).join(' ')}</p>` : '')
          + `<p class="vf38-tag" data-vf21-part="tagline" style="margin-top:${q(T.gap)}px;font-size:${T.size}px"><span class="ln">${esc(tag_lines[0])}</span> <span class="ln">${esc(tag_lines[1])}</span></p></div>`);
      }
      parts.push(full_band(v.band_top || z.band_top));
      // Apply 2, B06 (FE7-04; Spec 7.1): the wordmark's display master on the band, where the hinge comes to rest
      if (v.kind === 'end' && v.wordmark) {
        const M = v.wordmark, mw = r2(M.h * WM_RATIO);
        parts.push(mark(WM, { cls: 'vf38-wm', width: q(mw), height: q(M.h), label: 'Oath & Action', red: 'signature', attrs: `data-vf21-part="wordmark" style="left:${q(M.x)}px;top:${q(M.foot - M.h)}px"` }));
      }
      alt_lead = v.kind === 'title' ? `The video’s title frame, ${PW.toLocaleString('en-US')} by ${PH.toLocaleString('en-US')} px, on Newsprint${l8}.`
        : `The video’s end frame, ${PW.toLocaleString('en-US')} by ${PH.toLocaleString('en-US')} px, on Newsprint${l8}.`;
    } else if (v.kind === 'host') {
      // Rule 16.8's placeholder over the whole picture: a 1 px keyline 24 px in from each edge, its crop marks, live words
      const ph = SAID.placeholder[ori].map((x, i) => (W.placeholder && W.placeholder[ori] && W.placeholder[ori][i]) || x);
      if (!(W.placeholder && W.placeholder[ori])) COMPOSED38.push({ where: `A38 placeholder.${ori}`, words: ph.join(' / ') });
      const marks = ['tlh', 'tlv', 'trh', 'trv', 'blh', 'blv', 'brh', 'brv'].map((d) => `<span class="cm cm${d[2]} ${d}"></span>`).join('');
      parts.push(`<div class="vf38-ph" data-vf21-part="placeholder-frame" style="left:24px;top:24px;width:${r2(w - 48)}px;height:${r2(h - 48)}px">${marks}</div>`);
      const sx = ori === 'landscape' ? 96 : 120, sy = ori === 'landscape' ? Math.max(54, (24 + 24) * k) : 288;
      parts.push(`<p class="vf38-phw" data-vf21-part="placeholder" style="left:${q(sx)}px;top:${q(sy)}px;width:${q(ori === 'landscape' ? 1200 : 660)}px;font-size:20px">${ph.map((x) => `<span class="ln">${esc(x)}</span>`).join('')}</p>`);
      const N = v.name_plate;
      if (N.lines === 3 && !np_org) throw new Error(`A38 ${v.key}: the name plate is set on three lines, and the words give no name_plate.org`);
      const npl = N.lines === 3 ? `<span class="ln"><b>${esc(np_name)}</b>,</span><span class="ln">${esc(np_role)},</span><span class="ln">${esc(np_org)}</span>`
        : N.lines === 2 ? `<span class="ln"><b>${esc(np_name)}</b>,</span><span class="ln">${esc(np_role)}</span>` : `<b>${esc(np_name)}</b>, ${esc(np_role)}${np_org ? `, ${esc(np_org)}` : ''}`;
      parts.push(`<p class="vf38-np" data-vf21-part="name-plate" style="left:${q(N.x)}px;bottom:${r2(h - q(N.foot))}px;font-size:${N.size}px;padding:12px 16px">${npl}</p>`);
      const B = v.band;
      if (cap.length) {
        const place = B.center ? `left:0;right:0;margin:0 auto;width:fit-content;bottom:${q(PH - B.lines_foot - B.pad_y)}px`
          : `left:${q(B.x - B.pad_x)}px;width:fit-content;bottom:${q(PH - B.lines_foot - B.pad_y)}px`;
        parts.push(`<div class="vf38-band oa-surface-charcoal" data-vf21-part="band" style="${place};padding:${q(B.pad_y)}px ${q(B.pad_x)}px">`
          + capp(`position:static;text-align:${B.center ? 'center' : 'left'}`) + `</div>`);
      }
      alt_lead = `A host frame from the video, ${PW.toLocaleString('en-US')} by ${PH.toLocaleString('en-US')} px${l8}. The camera picture is a placeholder frame with corner crop marks and no fill.`;
    } else {
      // the chart frames: A21's structure (DD12b-R1, DD12b-R1a) with A38's figures (DL14-3, DL14-4)
      const c = v.chart, s = v.source || {}, b = v.band || {};
      const dr = await chart_parts(spec.chart, c.px);
      chart_faults.push(...dr.faults.map((f) => `${v.key}: ${f}`));
      kit_css = dr.css;
      // Apply 2, B32 (FE7-01): each build state the view asks a clean frame for, the kit's drawing with fewer rows built;
      // (FE7-06) the video's question above a wide chart
      // The main session's answer to EM2-2: the frame draws the chart as it stands at its own time
      let shown = dr.svg, land = null, state = null;
      if (spec.build_order) {
        land = build_times(dr.spec, spec.build_order, cue_lists[ori]);
        const lost = spec.build_order.filter((x, i) => land[i] == null);
        if (lost.length) throw new Error(`A38 ${v.key}: no cue of the ${ori} cut names the row(s) ${lost.join(', ')}, so the chart's build has no time for them`);
        if (land.some((t, i) => i && t < land[i - 1])) throw new Error(`A38 ${v.key}: the ${ori} cut's cues name the chart's rows in another order than build_order [${spec.build_order}]`);
        state = v.build != null ? v.build : land.filter((t) => t <= secs_of(fw.time || v.moment || '0:00') + 1e-9).length;
        shown = chart_build(dr.svg, dr.spec, spec.build_order, state);
      }
      if (v.builds) {
        const open = (cue_lists[ori].find((c) => c.frame === 'chart') || { start: 0 }).start;
        // the editor's M52: each state frame's alt, by its cut and the count of rows built, with the state's time set in
        const alts = (W.build_alts || {})[ori] || {};
        const alt_of = (n, at) => (alts[n] ? { alt: String(alts[n]).replace(/\{at\}/g, at) } : {});
        builds = { alt_of, full: shown, whole: dr.svg, state, rows: (spec.build_order || []).length, open: mmss_t(open), whole_at: land && land.length ? mmss_t(land[land.length - 1]) : null,
          states: v.builds.map((b) => ({ ...b, at: b.n && land ? mmss_t(land[b.n - 1]) : mmss_t(open), named: b.n && land ? mmss(land[b.n - 1]) : mmss(open), svg: chart_build(dr.svg, dr.spec, spec.build_order || [], b.n) })) };
        for (const b of builds.states) {
          const m = String(b.name).match(/-At-(\d+)-(\d\d)-/);
          if (m && `${+m[1]}:${m[2]}` !== b.named) chart_faults.push(`${v.key}: the build state ${b.name} names ${+m[1]}:${m[2]}, and its row lands at ${b.at} in the ${ori} cut's cue list`);
        }
      }
      if (v.question) parts.push(chart_question(v.question, question, q));
      let src = (dr.src || '').replace(/\b([A-Z])-(\d+)\b/g, '<span class="ws-nb">$1-$2</span>');
      if (v.source_short) src = `<p class="oac-source" data-role="source"><span class="oac-src-k">Source:</span> ${esc(short.replace(/^Source:\s*/, '')).replace(/\b([A-Z])-(\d+)\b/g, '<span class="ws-nb">$1-$2</span>')}</p>`;
      src_html = src;
      if (s.in_band) {
        parts.push(`<div class="vf21-stack" data-vf21-part="stack" style="left:${q(c.x)}px;top:${q(c.y)}px">`
          + `<div data-vf21-part="chart" style="width:${dr.w}px;height:${dr.h}px">${shown}</div></div>`);
        const top = r2(q(c.y) + dr.h + q(b.from_ink ?? 16));
        const foot = q(b.foot);
        parts.push(`<div class="vf21-band oa-surface-charcoal" data-vf21-part="band" style="left:0;top:${top}px;width:${w}px;height:${r2(foot - top)}px">`
          + `<div data-vf21-part="source" style="position:absolute;left:${q(b.x)}px;top:${q(b.src_top ?? 24)}px;width:${q(b.w)}px">${src}</div>`
          + capp(`position:absolute;left:${q(b.x)}px;width:${q(b.w)}px;bottom:${q(b.pad_foot ?? 16)}px;text-align:left`) + `</div>`);
      } else {
        parts.push(`<div class="vf21-stack" data-vf21-part="stack" style="left:${q(c.x)}px;top:${q(c.y)}px;width:${q(s.w)}px">`
          + `<div data-vf21-part="chart" style="width:${dr.w}px;height:${dr.h}px">${shown}</div>`
          + `<div data-vf21-part="source" style="margin-top:${q(s.gap ?? 24)}px;width:${q(s.w)}px">${src}</div></div>`);
        parts.push(full_band(b.top));
      }
      chart = { w: dr.w, h: dr.h, in_band: !!s.in_band, from_ink: s.in_band ? q(b.from_ink ?? 16) : null, gap: q(s.gap ?? 24),
        state, rows: (spec.build_order || []).length };
      alt_lead = `A still from the video at ${fw.time || v.moment}, ${ori === 'landscape' ? 'a landscape' : 'an upright'} frame ${PW.toLocaleString('en-US')} by ${PH.toLocaleString('en-US')} px${l8}.`;
    }
    const sw = 96, sh = r2(sw * L8_RATIO);
    if (sg) parts.push(mark(L8, { cls: 'vf21-sign', width: q(sw), height: q(sh), label: 'Oath & Action', red: 'signature', attrs: `data-vf21-part="sign" style="right:${q(sg.right)}px;top:${q(sg.top)}px"` }));
    const raw = `<div class="vf21 vf38${v.kind === 'host' ? ' host' : ''} oa-surface-newsprint" data-oa-theme="light" data-oa-application="${esc(spec.id)}" data-oa-view="${esc(v.key)}" style="width:${w}px;height:${h}px">`
      + parts.join('') + `</div>`;
    const sym = symbolize(raw);
    Object.assign(symbols, sym.symbols);
    // the zones, in exported px: the words box, the boxes no frame word may meet, and the caption zone (captions alone)
    const zones = ori === 'landscape'
      ? { words: z.words, caption: z.caption_zone, clear: [['the control band', z.controls], ...(v.kind === 'end' ? [['YouTube’s end screen box', z.end_screen]] : [['YouTube’s watermark box', z.watermark]])] }
      : { words: z.words, caption: z.caption_zone, clear: [['TikTok’s buttons', z.tiktok_buttons]], below: z.below, below_right: z.below_right };
    // the overlay's layers (DQ-4), each with its legend words; the build keys them once the frame's words are measured
    // Apply 2 (Engineer S's contract ES-C3): a view may name the place of a layer's key (key_at {<layer>: [x, y]}, the
    // chip's top left in exported px), taken wherever it is clear of every word, mark and other key
    const L = (key, b, kind) => ({ x: q(b[0]), y: q(b[1]), w: q(b[2]), h: q(b[3]), kind, sw: q(2), label: leg(key), key,
      ...(v.key_at && v.key_at[key] ? { key_at: v.key_at[key].map(q) } : {}) });
    const layers = ori === 'landscape'
      // R-7 with CR-12 (chat 14b): the safe areas a dashed edge; the caption zone, the controls, the watermark and the end
      // screen, a platform's own parts that cover what lies under them, each a hatched box
      // Apply 2, FE13-17 (Engineer S's contract ES-C0): the graphics-safe line draws inside its box, from y 54 down, so it
      // clears L8, which ends at y 52
      ? [{ ...L('title_safe', z.title_safe, 'edge'), inside: true }, L('caption_zone_landscape', z.caption_zone, 'hatch-in'), L('controls', z.controls, 'hatch-in'),
        // AX-11 (chat 14b): the end frame keeps the watermark's box, named as hidden while the end screen shows, so its legend
        // runs 1 to 5 in order with the other frames' numbers
        ...(v.kind === 'end' ? [{ ...L('watermark', z.watermark, 'hatch-in'), num_key: 'watermark', label: said(W, 'A38 legend.watermark_end', (W.legend || {}).watermark_end, `${leg('watermark').replace(/\.$/, '')}; hidden while the end screen shows.`) }, L('end_screen', z.end_screen, 'hatch-in')]
          : [{ ...L('watermark', z.watermark, 'hatch-in'), num_key: 'watermark' }])]
      : [L('shared_safe', z.shared_safe, 'edge'), L('tiktok_buttons', z.tiktok_buttons, 'hatch-in'), L('caption_zone_vertical', z.caption_zone, 'hatch-in')];
    const sign = sg ? [PW - sg.right - sw, sg.top, sw, sh] : null;
    views.push({ key: v.key, w, h, px: [PW, PH], scale: k, theme: 'light', platform: row.id, also: v.also || [], moment: fw.time || (cue ? ts(cue.start, '.').slice(3, 8).replace(/^0/, '') : v.moment),
      html: sym.html, raw, alt: fw.alt || null, alt_lead, layers, live: zones.words, exclude: [], zones, sign, floor_px: null, dd4: true, kind: v.kind, ori, board2: !!v.board2,
      chart_px: chart ? chart.w : null, chart_h: chart ? chart.h : null, export_name: v.export_name, overlay_name: v.overlay_name || null, caption: cap,
      safe_basis: 'platform', source_gap: chart ? chart.gap : q(24), min_gap_band: 16, band_from_ink: chart && chart.in_band ? chart.from_ink : null, gap_src_cap: 24,
      min_draw: v.min_draw, source_html: src_html, anchor, note: v.note || null, overlay_note: v.overlay_note || null,
      // Apply 2 (FE7-12, FE7-16): the clean frame's name, the overlays cut from this view, the plate's hang
      clean_name: v.clean_name || null, cuts: (spec.overlays || []).filter((x) => x.from === v.key), np_hang: (v.name_plate || {}).hang || 0,
      builds, build_state: chart && chart.state != null && chart.state < chart.rows ? [chart.state, chart.rows] : null, cap_px: csz });
  }
  return {
    id: spec.id, type, dd4: true, css: VF21_CSS + VF38_CSS, kit_css, views, symbols, chart_faults: [...chart_faults, ...short_faults], source: src_line, chart_source: src_line,
    switch_words: W.switch || 'Show the safe areas', words_from: GEN23,
    words_records: from_gen ? [{ generator: GEN23, id: 'A38' }] : [{ generator: GEN23, id: 'A30:frame' }, { generator: GEN23, id: 'A30:tagline' }],
    composed: COMPOSED38.splice(0), cues, cue_lists, question, step, tagline, tag_lines, short, frame_words: W, shared,
    plate: { head: spec.plate_head, line: spec.plate_line },
  };
}

// A38's checks on one word (DD-4a "Checks"; AL-55's tiers; AL-58's caption zone), every box in exported px
function dd4_word_faults(v, x) {
  const out = [], Z = v.zones, px = +(x.size * v.scale).toFixed(2), t = `"${x.text.slice(0, 40)}"`;
  const land = v.ori === 'landscape';
  for (const rr0 of x.rects) {
    const rr = line_box(x, rr0);
    if (x.part === 'captions') { if (!inside(rr, Z.caption)) { out.push(`${t} (captions) leaves the caption zone at [${rr.map(Math.round)}]`); break; } continue; }
    if (!inside(rr, Z.words)) { out.push(`${t} leaves the words' safe area at [${rr.map(Math.round)}]`); break; }
    if (Z.below != null && rr[1] + rr[3] > Z.below + 0.5 && rr[0] + rr[2] > Z.below_right + 0.75) { out.push(`${t} runs right of x ${Z.below_right} below y ${Z.below}, under TikTok's buttons`); break; }
    if (hits(rr, Z.caption)) { out.push(`${t} sits in the caption zone at [${rr.map(Math.round)}] (AL-58)`); break; }
    const c = Z.clear.find(([, b]) => hits(rr, b));
    if (c) { out.push(`${t} meets ${c[0]} at [${rr.map(Math.round)}]`); break; }
  }
  // AL-55's tiers for each part
  let need = null, why = '';
  if (x.part === 'captions') { need = v.cap_px || (land ? 40 : 37.5); why = 'Rule 16.11’s caption size'; }
  else if (x.svg || x.part === 'source') { need = 13 * v.scale; why = 'the chart kit’s 13 px at the frame’s scale'; }
  else if (x.part === 'question' || x.part === 'step') { need = land ? 100 : 56; why = 'the large size, bold (AL-55)'; }
  // Apply 2, B07 (Spec 7.2) and the accessibility lead's R30, a row of its own in AL-55's tiers:
  // The end frame's place line: 36 px upright, 40 px wide (DR-466)
  else if (x.part === 'place') { need = land ? 40 : 36; why = 'the end frame’s place line: 36 px upright, 40 px wide (DR-466)'; }
  else if (v.kind === 'title' || v.kind === 'end') { need = land ? 64 : 36; why = 'a title or end frame’s floor (AL-55)'; }
  else { need = land ? 40 : 36; why = 'the floor for other words (AL-55)'; }
  if (px < need - 0.05) out.push(`${t} at ${px} px, under ${+need.toFixed(2)} px, ${why}`);
  return out;
}
// the parts that hold words, against the zones (the chart's ink may run to x 888 above y 840, DD-4a)
function dd4_part_faults(v, parts, words = []) {
  const out = [], Z = v.zones;
  // Apply 2, B32 (Spec 9.1): with the question over it the wide chart sits 80 px lower, and its source line's last line
  // now stands beside YouTube's watermark box. The source line is read against the boxes a platform covers line by
  // line, as its words stand, since its block runs the full width while its last line stops short
  const src_lines = words.filter((x) => x.part === 'source').flatMap((x) => x.rects);
  for (const k of ['ink', 'source', 'question', 'chart-question', 'end-words', 'placeholder', 'name-plate']) {
    const b = parts[k]; if (!b) continue;
    const tol = k === 'ink' ? 1 : 0.5;
    // Apply 2, B06 (FE7-16): a name plate's box may hang left of the words' safe area by its own edge and padding, as a
    // caption's box hangs left of its words, where the view says so; dd4_word_faults holds its words to the safe area
    const zone = k === 'name-plate' && v.np_hang ? [Z.words[0] - v.np_hang, Z.words[1], Z.words[2] + v.np_hang, Z.words[3]] : Z.words;
    if (!inside(b, zone, 1)) out.push(`the ${k} [${b.map(Math.round)}] leaves the words' safe area`);
    if (hits(b, Z.caption, tol)) out.push(`the ${k} meets the caption zone`);
    for (const [n, c] of Z.clear) if (k === 'source' && src_lines.length ? src_lines.some((rr) => hits(rr, c, tol)) : hits(b, c, tol)) out.push(`the ${k} meets ${n}`);
  }
  if (parts.captions && !inside(parts.captions, Z.caption, 1)) out.push(`the captions [${parts.captions.map(Math.round)}] leave the caption zone`);
  // Apply 2, B06 (Spec 7.1): the wordmark stands whole on the Charcoal band, inside the safe area, left of TikTok's
  // buttons, and keeps its own height clear over it to the band's top and under it to the caption zone (Rule 03.3)
  const wm = parts.wordmark, band = parts.band;
  if (wm) {
    if (!inside(wm, Z.words, 1)) out.push(`the wordmark [${wm.map(Math.round)}] leaves the words' safe area`);
    if (!band || !inside(wm, band, 1)) out.push(`the wordmark [${wm.map(Math.round)}] does not stand on the band`);
    if (hits(wm, Z.caption)) out.push('the wordmark meets the caption zone');
    for (const [n, c] of Z.clear) if (hits(wm, c)) out.push(`the wordmark meets ${n}`);
    if (Z.below != null && wm[1] + wm[3] > Z.below + 0.5 && wm[0] + wm[2] > Z.below_right + 0.75) out.push(`the wordmark runs right of x ${Z.below_right} below y ${Z.below}, under TikTok's buttons`);
    if (band && wm[1] - band[1] < wm[3] - 0.75) out.push(`the wordmark stands ${(wm[1] - band[1]).toFixed(1)} px under the band's top, less than its own ${wm[3].toFixed(1)} px`);
    if (Z.caption[1] - (wm[1] + wm[3]) < wm[3] - 0.75) out.push(`the wordmark ends ${(Z.caption[1] - wm[1] - wm[3]).toFixed(1)} px over the caption zone, less than its own ${wm[3].toFixed(1)} px`);
  }
  return out;
}
// the frame's marks a key's chip keeps clear of, in layout px: the chart's dots and lines, L8, the name plate's edge; and
// (CD2-S2, chat 14d) a caption band fitted to its lines, so a key set on the caption zone's edge keeps off the band's end
function dd4_marks() {
  const out = [];
  const fw = document.querySelector('.vf21').getBoundingClientRect().width;
  document.querySelectorAll('.vf21 [data-vf21-part="chart"] svg circle, .vf21 [data-vf21-part="chart"] svg line, .vf21 [data-vf21-part="chart"] svg path, .vf21 [data-vf21-part="sign"], .vf21 [data-vf21-part="wordmark"], .vf21 [data-vf21-part="name-plate"], .vf21 .cm, .vf21 [data-vf21-part="band"]').forEach((e) => {
    const b = e.getBoundingClientRect();
    if (e.getAttribute('data-vf21-part') === 'band' && b.width >= 0.9 * fw) return;
    if (b.width || b.height) out.push({ cls: '', rect: [b.left, b.top, Math.max(1, b.width), Math.max(1, b.height)] });
  });
  return out;
}
// a stand-in alt (the editor's frames.<key>.alt replaces it): the lead, then every word the frame shows, part by part
function dd4_alt(v, words, r) {
  // CE9 (chat 14b): runs parted by a span ("Table A-1" kept whole) join without a space before their punctuation
  const by = (p) => words.filter((x) => x.part === p).map((x) => x.text).join(' ').replace(/\s+/g, ' ').replace(/ ([,.;:])/g, '$1').trim();
  const cap = v.caption.join(' ');
  const capw = v.kind === 'host' || v.kind === 'chart' || v.kind === 'title' || v.kind === 'end'
    ? ` A Charcoal band holds the player’s closed captions, drawn to show where they land: “${cap}”` : '';
  let body = '';
  if (v.kind === 'title') body = ` The question, in large type: “${by('question')}”`;
  else if (v.kind === 'end') body = ` The step, in large type: “${by('step')}”${by('place') ? ` Under it, where to act: “${by('place')}”` : ''} Under it, the tagline: “${by('tagline')}”`;
  else if (v.kind === 'host') body = ` Its words: “${by('placeholder')}”. A name plate on Newsprint reads “${by('name-plate')}”.`;
  else {
    const chart = words.filter((x) => x.svg).map((x) => x.text).join(', ');
    body = `${by('chart-question') ? ` Above the chart, the video’s question: “${by('chart-question')}”` : ''} Chart S04, drawn by the chart kit, shows reported voting by age group in 2020 and 2024${v.build_state ? `, with ${v.build_state[0]} of its ${v.build_state[1]} rows built so far` : ''}; its labels read ${chart}. Under it, the source line: “${by('source')}”`;
  }
  // the editor's item 9 (chat 14d): the caption is quoted as it shows, and the sentence closes after the quotation, so the
  // alt adds no period the caption never shows ("…: “Citizens 18 to 24 reported voting”.")
  const alt = `${v.alt_lead}${body}${/[.”]$/.test(body) ? '' : '.'}`.replace(/”\./g, '.”').replace(/\?”\./g, '?”')
    + (capw ? capw + (/[.?!]$/.test(cap) ? '' : '.') : '');
  r.composed.push({ where: `A38 frames.${v.key}.alt`, words: alt });
  return alt;
}
function dd4_manifest(v, r) {
  return { still: true, alt: v.alt, alt_short: v.kind === 'chart' ? `A still from the video: ${r.question.replace(/\?$/, '')}, chart S04 with its source line.` : `The video’s ${v.kind} frame: ${v.kind === 'end' ? r.step : r.question}`,
    carried_by: 'The video’s captions file, its description and its transcript', ...(v.board2 ? { board2: 'DR-350 version B, for board 2 only' } : {}), ...(v.note ? { note: v.note } : {}) };
}
// AL-57 and AL-59: the caption files, one cue list written as WebVTT and SubRip for each cut's line width, and the
// transcript as live HTML; each enters the manifest and is checked by check-dimensions.py
// Apply 2, B32 (the design director's Spec 9.2): each caption line as a frame draws it, Inter 600 at its cut's size, measured
// in the browser on one page, so a line is held to the px its cut gives a line and not to a count of characters alone
async function cue_widths(browser, fonts, tokens, dir, jobs) {
  const pf = path.join(dir, 'cue-widths.html');
  fs.writeFileSync(pf, `<!doctype html>\n<html lang="en"><head><meta charset="utf-8"><title>cue widths</title><style>${fonts}</style><style>${tokens}</style>`
    + `<style>span{position:absolute;left:0;top:0;white-space:nowrap;font-family:var(--oa-type-body-font-family);font-weight:600}</style></head><body></body></html>\n`);
  const p = await browser.newPage({ viewport: { width: 1920, height: 400 }, deviceScaleFactor: 1 });
  await p.goto('file://' + pf, { waitUntil: 'load' });
  const out = await p.evaluate(async (js) => {
    const els = js.map((j) => j.lines.map((t) => { const e = document.createElement('span'); e.style.fontSize = j.px + 'px'; e.textContent = t; document.body.appendChild(e); return e; }));
    await document.fonts.ready;
    return els.map((row) => row.map((e) => +e.getBoundingClientRect().width.toFixed(2)));
  }, jobs);
  await p.close();
  return out;
}

async function dd4_files({ r, spec, o, manifest, stem, facts, tokens, browser, fonts, dir }) {
  const faults = [];
  const cues = r.cues;
  // Apply 2, B32 (FE7-07): each cut's list, the one list for both where the words give the wide cut none of its own
  const lists = r.cue_lists || { vertical: cues, landscape: cues };
  const own = lists.landscape !== lists.vertical;
  // Rule 16.11's pace is read for every video; a content file may set its own figures (pace: {words_a_minute,
  // seconds_a_word}) or, for a script the rule does not bind, say pace: false
  const pace = spec.pace === false ? null : { ...PACE, ...(spec.pace || {}) };
  // AL-57's checks on each list itself
  for (const [cut, list] of own ? Object.entries(lists) : [[null, cues]]) {
    const who = cut ? `the ${cut} cut’s ` : '';
    list.forEach((c, i) => {
      const d = c.end - c.start;
      if (d < 1 - 1e-6 || d > 7 + 1e-6) faults.push(`${who}cue ${i + 1} lasts ${d.toFixed(2)} s, outside 1 to 7 (AL-57)`);
      const t = cue_text(c);
      if (t.length / d > 20 + 1e-6) faults.push(`${who}cue ${i + 1} runs ${(t.length / d).toFixed(1)} characters a second, over 20 (AL-57)`);
      for (const [cut2, c2] of Object.entries(spec.captions)) { if (cut && cut2 !== cut) continue; const ls = cue_lines(c, c2.chars); if (ls.length > 2 || ls.some((x) => x.length > c2.chars)) faults.push(`${who}cue ${i + 1} does not set in two lines of ${c2.chars} characters for the ${cut2} cut (AL-57)`); }
      if (i && c.start < list[i - 1].end - 1e-6) faults.push(`${who}cue ${i + 1} overlaps cue ${i}`);
    });
    // The accessibility lead's R25, item 2, with R32: a line never breaks inside a phrase the content file keeps whole
    // (keep_whole: a name, a figure with its unit, a date), and the phrase stands inside one cue. A phrase longer than a
    // line breaks once, where a ruling's record names it by its cut and its cue's time (keep_whole_breaks)
    const cutname = cut || 'both';
    for (const ph of spec.keep_whole || []) {
      const has = (t) => norm(t).includes(norm(ph));
      list.forEach((c, i) => {
        const cuts2 = cut ? [cut] : Object.keys(spec.captions);
        if (has(cue_text(c))) {
          for (const c2 of cuts2) {
            if (cue_lines(c, spec.captions[c2].chars).some(has)) continue;
            const let_ = (spec.keep_whole_breaks || []).some((r) => norm(r.phrase) === norm(ph) && (!r.cut || r.cut === c2) && Math.abs(secs_of(r.at) - c.start) < 0.05);
            if (!let_) faults.push(`${who}cue ${i + 1} breaks a line inside “${ph}” for the ${c2} cut, and no record lets that break stand`);
          }
        } else if (i && !has(cue_text(list[i - 1])) && has(cue_text(list[i - 1]) + ' ' + cue_text(c))) faults.push(`${who}cues ${i} and ${i + 1} part “${ph}” between them; a phrase kept whole stands inside one cue`);
      });
    }
    for (const r of spec.keep_whole_breaks || []) {
      if (r.cut && cut && r.cut !== cut) continue;
      if (!list.some((c) => Math.abs(secs_of(r.at) - c.start) < 0.05 && norm(cue_text(c)).includes(norm(r.phrase)))) faults.push(`the record of a break inside “${r.phrase}” at ${r.at} names no cue of the ${cutname} list that holds it`);
    }
    // Apply 2, B32 (Rule 16.11's row "Pace"): the script's spoken words a minute across the video, and each cue's time
    // on screen for its spoken words; the speaker's name in a caption is not spoken
    let speaker = null, total = 0;
    if (pace) list.forEach((c, i) => {
      speaker = c.speaker || speaker;
      const w = cue_spoken(c, speaker), d = c.end - c.start;
      total += w;
      if (d < pace.seconds_a_word * w - 1e-6) faults.push(`${who}cue ${i + 1} holds ${w} spoken words for ${d.toFixed(2)} s, under the ${(pace.seconds_a_word * w).toFixed(1)} s that ${pace.seconds_a_word} s a word asks (Rule 16.11)`);
    });
    const len = list.length ? list[list.length - 1].end : 0, wpm = len ? total / len * 60 : 0;
    if (pace) (facts.pace = facts.pace || {})[cut || 'both'] = { spoken_words: total, seconds: len, words_a_minute: +wpm.toFixed(1), limit: pace.words_a_minute, seconds_a_word: pace.seconds_a_word };
    if (pace && wpm > pace.words_a_minute + 1e-6) faults.push(`${who}script runs ${total} spoken words in ${len} s, ${wpm.toFixed(1)} words a minute, over ${pace.words_a_minute} (Rule 16.11)`);
    // Apply 3 (DR-487): the length and the spoken words the content file sets for this video
    if (pace && pace.seconds != null && len > pace.seconds + 1e-6) faults.push(`${who}cues run to ${len} s, past the ${pace.seconds} s the video holds to`);
    if (pace && pace.spoken_words != null && total > pace.spoken_words) faults.push(`${who}script holds ${total} spoken words, over the ${pace.spoken_words} the video holds to`);
  }
  // one video takes one script: both lists hold the same words in the same order, and end together
  if (own) {
    const flat = (l) => norm(l.map(cue_text).join(' '));
    if (flat(lists.landscape) !== flat(lists.vertical)) faults.push('the wide cut’s cue list and the upright cut’s do not hold the same words in the same order');
    const last = (l) => (l.length ? l[l.length - 1].end : 0);
    if (Math.abs(last(lists.landscape) - last(lists.vertical)) > 1e-6) faults.push(`the wide cut’s cues end at ${last(lists.landscape)} s and the upright cut’s at ${last(lists.vertical)} s`);
    facts.cues_landscape = lists.landscape;
  }
  facts.cues = cues;
  // Spec 9.2: where a cut names the px a caption line may run (captions.<cut>.width), every line of its list is drawn and read
  const wj = Object.entries(spec.captions).filter(([, c]) => c.width).map(([cut, c]) => ({ cut, px: c.size || (cut === 'landscape' ? 40 : 37.5), width: c.width,
    at: lists[cut].flatMap((cu, i) => cue_lines(cu, c.chars).map(() => i + 1)), lines: lists[cut].flatMap((cu) => cue_lines(cu, c.chars)) }));
  if (wj.length && browser) {
    const got = await cue_widths(browser, fonts, tokens, dir, wj);
    facts.cue_widths = {};
    wj.forEach((j, k) => {
      const ws = got[k], top = ws.indexOf(Math.max(...ws));
      facts.cue_widths[j.cut] = { px: j.px, limit: j.width, lines: ws.length, widest: ws[top], widest_line: j.lines[top], by_line: j.lines.map((t, i) => [t, ws[i]]) };
      ws.forEach((w, i) => { if (w > j.width + 0.5) faults.push(`the ${j.cut} cut’s cue ${j.at[i]} line “${j.lines[i]}” draws ${w} px wide at ${j.px} px, over the ${j.width} px a caption line holds`); });
    });
  }
  facts.composed = r.composed;
  // CE3 and ST-3 (chat 14b): the script is Illustrative (Dustin has not said these words); the editor's sentence under the
  // transcript's title, in a NOTE block in each WebVTT file and in the manifest's note on all five files
  const T0 = (r.frame_words || {}).transcript || {};
  const ill = T0.label || T0.illustrative || (r.composed.push({ where: 'A38 transcript.label', words: '(the script’s Illustrative line, below)' }),
    'Illustrative: the video is not yet made, and this script is a sample; every figure in it is real.');
  if (!o.export) return faults;
  const row = { landscape: 'video.landscape', vertical: 'video.vertical_shared' };
  for (const [ori, c] of Object.entries(spec.captions)) {
    const { vtt, srt } = write_cues(lists[ori], c.chars, ill);
    for (const [ext, text] of [['vtt', vtt], ['srt', srt]]) {
      const file = stem(c.name) + '.' + ext;
      fs.writeFileSync(path.join(o.exports, file), text);
      manifest.files.push({ file, spec: spec.id, platform: row[ori], format: ext, chars: c.chars, cues: lists[ori].length, ...(pace ? { pace } : {}), pair: stem(c.name) + (ext === 'vtt' ? '.srt' : '.vtt'),
        note: (ori === 'landscape' ? 'closed captions for the landscape cut (YouTube, LinkedIn)' : 'closed captions for the vertical cut (YouTube Shorts where Studio takes a file, LinkedIn); TikTok and Reels take the app’s own captions, corrected (AL-56)') + `. ${ill}` });
    }
  }
  // the transcript (AL-59): the title, the length and date, the finding, every cue with its speaker, an "On screen" line
  // for the words a frame shows that nobody says, the chart's table, the step
  const W = r.frame_words || {}, T = W.transcript || {};
  const len = cues.length ? cues[cues.length - 1].end : 0;
  const mmss = `${Math.floor(len / 60)} minute${Math.floor(len / 60) === 1 ? '' : 's'} ${Math.round(len % 60)} seconds`;
  const { spec: cs } = await run_of(spec.chart);
  const finding = T.finding || cs.title;
  if (!T.finding) r.composed.push({ where: 'A38 transcript.finding', words: finding });
  const table = T.table_link || 'https://oathandaction.org/charts/s04#table';
  // AL14-2 (chat 14b): the cues joined into sentences, one paragraph for each run of a frame as the video cuts (the title,
  // the host, the chart, the host again for the step, the end frame), each with its start time; a change of voice inside a
  // frame starts a paragraph too. The speaker is named at the first paragraph and again only where the voice changes
  // (AL-72). Every spoken word stays, in order.
  // AX-7 and the editor's pauses (chat 14b): a stretch with no speech (transcript.pauses) stands at its time as its own
  // line and parts the frame's paragraph around it; each "On screen" line closes the paragraph whose frame shows at its time
  const secs = (x) => String(x).split(':').reduce((a, n) => a * 60 + +n, 0);
  const pauses = (Array.isArray(T.pauses) ? T.pauses : []).map((x) => ({ ...x, t: secs(x.at) })).sort((a, b) => a.t - b.t);
  const paras = [];
  // Apply 2, B32: where the wide cut has its own list the paragraphs follow it, since its cues start where the frames cut
  // (the upright list breaks the same words into shorter cues, so its first cue on a frame can start after the cut)
  let speaker = null, named = null, prev = null;
  for (const c of own ? lists.landscape : cues) {
    const who = c.speaker || speaker || 'Dustin Cathcart'; speaker = who;
    const t = cue_text(c).replace(new RegExp(`^${who}:\\s*`), '');
    const last = paras[paras.length - 1];
    const paused = prev && pauses.some((x) => x.t >= Math.floor(prev.end + 1e-6) - 1e-6 && x.t <= c.start + 1e-6);
    if (last && !paused && last.frame === c.frame && last.who === who) last.words.push(t); else paras.push({ frame: c.frame, who, start: c.start, words: [t] });
    prev = c;
  }
  // AL14-7 (chat 14b): the step's last paragraph with the ways to take it, in the editor's words (transcript.step, whole,
  // "The step: " included); until they exist, the end frame's step with the record's ways, listed as a stand-in
  const SR = W.step_record || {};
  const step_p = T.step || (r.composed.push({ where: 'A38 transcript.step', words: '(the step with its ways, below)' }),
    `The step: ${String(r.step).replace(/\.$/, '')}${SR.email ? `, by email to ${SR.email}` : ''}${SR.docket ? ` or at Regulations.gov, docket ${SR.docket}` : ''}.`);
  // the words a frame shows that nobody says (AL-59): the editor's entries in time order, each "On screen at {at}: {words}",
  // with the table's link after the entry that names it (link: "table"); a stand-in until the editor writes them
  const table_p = `<p><a href="${esc(table)}">${esc(T.table_words || 'The table behind chart S04, reported voting by age, 2020 and 2024')}</a> (Illustrative address).</p>`;
  if (!T.table_words) r.composed.push({ where: 'A38 transcript.table_words', words: 'The table behind chart S04, reported voting by age, 2020 and 2024' });
  const OS = Array.isArray(T.on_screen) && T.on_screen.length ? T.on_screen
    : (r.composed.push({ where: 'A38 transcript.on_screen', words: '(the stand-in line)' }), [{ at: '0:08', link: 'table', words: 'The Oath & Action monogram at the top right of every frame; on the chart frames, chart S04 with its labels, as the chart kit draws it, and its source line.' }]);
  // one timeline: each paragraph at its start, each "On screen" line after the paragraph it closes, each pause at its time
  const line_of = (p) => { const name = p.who !== named; named = p.who;
    return `<p class="tp"><span class="tc">${ts(p.start, '.').slice(3, 8)}</span> ${name ? `<b>${esc(p.who)}:</b> ` : ''}${esc(p.words.join(' '))}</p>`; };
  const timeline = [...paras.map((p) => ({ t: p.start, k: 0, html: () => line_of(p) })),
    ...OS.map((e) => ({ t: secs(e.at), k: 1, html: () => `<p class="tp">On screen at ${esc(e.at)}: ${esc(e.words)}</p>` + (e.link === 'table' ? '\n' + table_p : '') })),
    ...pauses.map((x) => ({ t: x.t, k: 2, html: () => `<p class="tp"><span class="tc">${ts(x.t, '.').slice(3, 8)}</span> ${esc(x.words)}</p>` }))]
    .sort((a, b) => a.t - b.t || a.k - b.k);
  const lines = timeline.map((x) => x.html());
  if (!OS.some((e) => e.link === 'table')) lines.push(table_p);
  const html = `<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>${esc(T.title || r.question)} Transcript</title>
<style>${tokens}
body{margin:0;background:var(--oa-color-surface-newsprint);color:var(--oa-color-text-primary-on-newsprint);font:var(--oa-type-body)}
main{max-width:40rem;margin:0 auto;padding:24px 16px}h1{font:var(--oa-type-h3)}.tp{margin:0 0 16px}
.tc{font-variant-numeric:tabular-nums;color:var(--oa-color-text-secondary-on-newsprint)}a{color:inherit}</style>
</head>
<body>
<main>
<h1>${esc(T.title || r.question)}</h1>
<p>${esc(ill)}</p>
<p>A video of ${esc(mmss)}, published ${esc(T.date || 'December 2026')}. ${esc(finding)}</p>
<h2>Transcript</h2>
${lines.join('\n')}
<p>${esc(step_p)}</p>
</main>
</body>
</html>
`;
  if (!T.title) r.composed.push({ where: 'A38 transcript (title, date, table_link)', words: 'the question as the title; "December 2026"; the Illustrative table address' });
  const tf = stem(spec.transcript.name) + '.html';
  fs.writeFileSync(path.join(o.exports, tf), html);
  manifest.files.push({ file: tf, spec: spec.id, platform: 'website.page_1440', format: 'html', width: 1440, size: 'the transcript, at any width', note: `the video’s transcript (AL-59), live HTML for the video’s page on our site. ${ill}` });
  return faults;
}

// ============================================================================================================= Apply 2
// B32 (FE7-12, December 10, 2026), Engineer M: the files an editor cuts with. Every exported frame draws a caption line, to
// show where a player's captions land, so a frame dropped into a timeline would ship that line under the player's own.
// A view may name clean_name: the same frame with no caption drawn. The content file may name overlays, each one part of
// a view (the name plate, the caption band, L8) alone on a clear ground at the frame's size, to lay over footage. The
// captioned frames stay as they were, for the guide's plates. A file first made in this pass takes the content file's
// new_export_date (an export keeps its name for good, so its date is the day it was first made) unless --date is given.
// Each is proved on its pixels: a clean frame equals its captioned frame outside the caption's box and is one flat
// color inside it; an overlay is the frame's size, clear outside its part's box and drawn inside it.
const PIX_PY = `
import json, sys
import numpy as np
from PIL import Image
out = []
for j in json.load(open(sys.argv[1])):
    r = {"png": j["png"]}
    if j["kind"] == "clean":
        a = np.asarray(Image.open(j["frame"]).convert("RGB")).astype(int)
        b = np.asarray(Image.open(j["png"]).convert("RGB")).astype(int)
        if a.shape != b.shape:
            r["fault"] = "its size is not its captioned frame's"
        else:
            d = np.abs(a - b).max(axis=2) > 0
            x, y, w, h = [int(round(v)) for v in j["box"]]
            m = np.zeros(d.shape, bool)
            m[max(0, y - 2):y + h + 2, max(0, x - 2):x + w + 2] = True
            box = b[max(0, y):y + h, max(0, x):x + w].reshape(-1, 3)
            r.update(outside=int((d & ~m).sum()), inside=int((d & m).sum()), spread=int((box.max(axis=0) - box.min(axis=0)).max()) if len(box) else 0)
    else:
        im = Image.open(j["png"])
        r["size"] = list(im.size)
        if im.mode != "RGBA":
            r["fault"] = "it has no alpha channel"
        else:
            al = np.asarray(im)[:, :, 3]
            ys, xs = np.nonzero(al)
            r.update(clear=int((al == 0).sum()), drawn=int((al > 0).sum()),
                     box=[int(xs.min()), int(ys.min()), int(xs.max() - xs.min() + 1), int(ys.max() - ys.min() + 1)] if len(ys) else None)
    out.append(r)
print(json.dumps(out))
`;
const LAYER_WORDS = { 'name-plate': 'The name plate', band: 'The Charcoal caption band', sign: 'L8, the monogram, on its Newsprint tab' };
async function edit_files({ browser, head, sprite, v, W, H, o, spec, stem, manifest, rec, shot, parts, dir }) {
  const faults = [], jobs = [];
  const stem_new = (n) => (!o.date_set && spec.new_export_date ? `${spec.new_export_date}_${n}` : stem(n));
  const size = `${v.px[0].toLocaleString('en-US')} by ${v.px[1].toLocaleString('en-US')} px`;
  const rows = [v.platform, ...(v.also || [])];
  // the view's own page with one more style, loaded fresh and captured once
  const shoot = async (name, css, file, clear, html = v.html) => {
    const pf = path.join(dir, `edit-${v.key}-${name}.html`);
    fs.writeFileSync(pf, head(css) + `<body>${sprite}<div class="oa-app-art">${html}</div></body>\n</html>\n`);
    const p = await browser.newPage({ viewport: { width: W, height: H }, deviceScaleFactor: v.scale });
    await p.goto('file://' + pf, { waitUntil: 'load' });
    await p.evaluate(() => document.fonts.ready);
    await p.screenshot({ path: path.join(o.exports, file), clip: { x: 0, y: 0, width: W, height: H }, omitBackground: !!clear });
    await p.close();
  };
  // The main session's answer to EM2-2: a chart view that shows a build state short of the whole chart. Its clean_name is
  // the whole chart, the last state; the state it shows is its clean twin, read against the captioned frame below
  const B = v.builds, part = B && B.state != null && B.full !== B.whole;
  const twin = part ? B.states.find((b) => b.n === B.state) : null;
  if (part && !twin) faults.push(`the frame draws the chart with ${B.state} of its ${B.rows} rows built, and no build state of that count is asked for, so nothing proves its clean frame`);
  if (v.clean_name) {
    if (!parts.captions) faults.push('a clean frame is asked for, and the frame draws no caption');
    else {
      const file = stem_new(v.clean_name) + '.png';
      await shoot('clean', '[data-vf21-part="captions"]{visibility:hidden!important}', file, false, part ? v.html.replace(B.full, () => B.whole) : v.html);
      for (const plat of rows) manifest.files.push({ file, spec: spec.id, platform: plat, format: 'png', theme: 'light', size, device_scale: v.scale, still: true, clean_of: rec.png,
        ...(part ? { build: B.rows, at: B.whole_at, ...B.alt_of(B.rows, B.whole_at), note: `The whole chart, all ${B.rows} rows built, as it stands from ${B.whole_at}, with no caption drawn. It is the last of the chart’s build states.` }
          : { note: 'The frame for the edit, with no caption drawn. The captioned frame shows where the player’s captions land.' }) });
      if (part && twin) jobs.push({ kind: 'clean', png: path.join(o.exports, file), frame: path.join(o.exports, stem_new(twin.name) + '.png'), box: parts.chart, file, build: B.rows });
      else if (!part) jobs.push({ kind: 'clean', png: path.join(o.exports, file), frame: shot, box: parts.captions, file });
      rec.clean_png = file;
    }
  }
  for (const c of v.cuts || []) {
    const b = parts[c.part];
    if (!b || !LAYER_WORDS[c.part]) { faults.push(`the overlay ${c.name} asks for the part ${c.part}, and the frame draws none`); continue; }
    const file = stem_new(c.name) + '.png';
    const sel = `.vf21>[data-vf21-part="${c.part}"]`;
    await shoot(c.part, `html,body,.oa-app-art,.vf21{background:transparent!important}.vf21>*{visibility:hidden!important}${sel}{visibility:visible!important}${c.part === 'band' ? `${sel} *{visibility:hidden!important}` : ''}`, file, true);
    for (const plat of rows) manifest.files.push({ file, spec: spec.id, platform: plat, format: 'png', theme: 'light', size, device_scale: v.scale, still: true, alpha: true, layer: c.part, layer_of: rec.png,
      note: `${LAYER_WORDS[c.part]} alone on a clear ground at the frame’s size, to lay over footage.` });
    // L8's tab on a host frame is its box and 8 layout px of Newsprint around it
    jobs.push({ kind: 'layer', png: path.join(o.exports, file), box: b, pad: (c.part === 'sign' ? 8 * v.scale : 0) + 1.5, file, part: c.part });
    (rec.layer_pngs = rec.layer_pngs || []).push({ part: c.part, png: file });
  }
  // B32 (FE7-01): a clean frame for each build state, the view's own page with the chart's drawing changed for the state's
  if (v.builds) {
    if (!rec.clean_png || !v.html.includes(v.builds.full)) faults.push(!rec.clean_png ? 'build states are asked for, and the view names no clean frame to read them against' : 'the frame does not hold the chart kit’s drawing as drawn, so its build states cannot be set in it');
    else for (const b of v.builds.states) {
      const file = stem_new(b.name) + '.png';
      await shoot(`build-${b.n}`, '[data-vf21-part="captions"]{visibility:hidden!important}', file, false, v.html.replace(v.builds.full, () => b.svg));
      const shows = part && b === twin;
      for (const plat of rows) manifest.files.push({ file, spec: spec.id, platform: plat, format: 'png', theme: 'light', size, device_scale: v.scale, still: true, clean_of: rec.png, build: b.n, build_of: rec.clean_png, at: b.at, ...v.builds.alt_of(b.n, b.at),
        note: (b.n ? `The chart at ${b.at} with ${b.n} of its ${v.builds.rows} rows built, in the voice’s order, with no caption drawn.` : `The chart as it opens at ${b.at}, before a row is built, with no caption drawn.`)
          + ` The last state is ${rec.clean_png}.` + (shows ? ` The captioned frame ${rec.png} shows this state.` : '') });
      // the state the captioned frame shows is read against that frame, as any clean frame is; every other against the whole chart
      jobs.push(shows ? { kind: 'clean', png: path.join(o.exports, file), frame: shot, box: parts.captions, file }
        : { kind: 'clean', png: path.join(o.exports, file), frame: path.join(o.exports, rec.clean_png), box: parts.chart, file, build: b.n });
      (rec.build_pngs = rec.build_pngs || []).push({ n: b.n, at: b.at, png: file, ...(shows ? { shown_by: rec.png } : {}) });
    }
  }
  if (!jobs.length) return faults;
  const ji = path.join(dir, `edit-${v.key}.in.json`);
  fs.writeFileSync(ji, JSON.stringify(jobs));
  const pr = spawnSync('python3', ['-I', '-c', PIX_PY, ji], { encoding: 'utf8' });
  if (pr.status !== 0) { faults.push('the edit files’ pixel check did not run: ' + (pr.stderr || pr.stdout).trim().slice(-200)); return faults; }
  const got = JSON.parse(pr.stdout);
  rec.edit_files = got.map((g, i) => ({ ...g, png: jobs[i].file }));
  got.forEach((g, i) => {
    const j = jobs[i];
    if (g.fault) { faults.push(`${j.file}: ${g.fault}`); return; }
    if (j.build != null) {
      // a build state against the whole chart's clean frame (or the whole chart against the state its frame shows): the same
      // outside the chart's box, and another state inside it
      if (g.outside) faults.push(`${j.file}: ${g.outside} pixel(s) differ from ${path.basename(j.frame)} outside the chart's box`);
      if (!g.inside) faults.push(`${j.file}: no pixel differs from ${path.basename(j.frame)} inside the chart's box, so the two show one state`);
    } else if (j.kind === 'clean') {
      if (g.outside) faults.push(`${j.file}: ${g.outside} pixel(s) differ from the captioned frame outside the caption's box`);
      if (!g.inside) faults.push(`${j.file}: no pixel differs from the captioned frame inside the caption's box, so the caption is still drawn`);
      if (g.spread > 0) faults.push(`${j.file}: the caption's box is not one flat color (${g.spread} levels apart), so something is still drawn there`);
    } else {
      if (g.size[0] !== v.px[0] || g.size[1] !== v.px[1]) faults.push(`${j.file}: ${g.size.join(' by ')} px, not the frame's ${v.px.join(' by ')}`);
      if (!g.box || !g.clear) faults.push(`${j.file}: ${!g.box ? 'nothing is drawn on it' : 'no pixel of it is clear'}`);
      else if (!inside(g.box, [j.box[0] - j.pad, j.box[1] - j.pad, j.box[2] + 2 * j.pad, j.box[3] + 2 * j.pad], 0)) faults.push(`${j.file}: it draws at [${g.box}], outside its part's box [${j.box.map(Math.round)}]`);
      else if (g.box[2] < j.box[2] - 3 || g.box[3] < j.box[3] - 3) faults.push(`${j.file}: it draws [${g.box}], less than its part's box [${j.box.map(Math.round)}]`);
    }
  });
  return faults;
}

// chat 14: the one style both video frame applications write (video-frame.css), and A38's views for other renderers that
// show one of its frames inside a platform's page (A40's profile grid shows the vertical title frame as TikTok's cover)
export const VIDEO_CSS = VF21_CSS + VF38_CSS;
export async function a38_view(key) {
  const spec = JSON.parse(fs.readFileSync(path.join(ROOT, 'work/build/app-kit/specs/a38-video-frames.json'), 'utf8'));
  const r = await render_dd4({ ...spec, views: spec.views.filter((v) => v.key === key) });
  const v = r.views[0];
  if (!v) throw new Error(`A38 has no view ${key}`);
  return { html: v.raw, w: v.w, h: v.h, scale: v.scale, css: r.css };
}
