// Chat 13b (Engineer S, contract ES-C1): the build loop the chapter 22 and 23 renderers share (substack.mjs, email.mjs,
// social.mjs). Not a renderer type of its own. It follows the video frame's pattern (chat 12b, renderers/video-frame.mjs):
// oa-app.mjs hands a renderer with build() its browser, manifest and output folder, and the renderer captures its exports,
// runs its checks and returns its plate, so oa-app.mjs, lib.mjs and tools/app_plates.py need no edit.
//
// A renderer's render(spec) returns { css, kit_css, views, words_records, switch_words, plate } where each view is
//   { key, w, h (the layout page, CSS px), scale (the export's device scale, default 1), html (the drawing, one root),
//     alt, layers (lib.overlay layers, in layout px), theme ('light' | 'dark'),
//     export: { name, platform, expect: {width, height}, note, also: [platform, ...] } | null,
//     floor_px (every word at this size or more, in export px), live ([x, y, w, h] every word and mark stays inside),
//     alt_words (true: every word the view prints must be in its alt, AL-45), sign_off ({x, y, size}, export px),
//     screen_vh (Rule 05.1 judged on the first screen of this height, in layout px; 0 judges the whole view),
//     judge (true: Rule 05.1's limits are faults), frame (false: an export with no guide frame),
//     foot ('charcoal': the ground the view's last rows are painted in, FE13-17) }
// and build() writes, per view: the export page, a capture at the view's pixels (and the export, with its manifest entry),
// the view's facts (every word's box, size, weight and inks; the marks; the reds; the dark panels), Rule 05.1's shares by
// tools/screen_shares.py, the checks, and the guide's frame with its overlay (lib.frame, lib.symbolize, and the video
// frame's overlay_two_inks, so an overlay line shows on Charcoal too).
import fs from 'fs';
import path from 'path';
import { spawnSync } from 'child_process';
import { createRequire } from 'module';
import { ROOT, esc, frame, identity_sprite, plate, symbolize } from '../lib.mjs';
import { overlay_two_inks, alt_misses } from './video-frame.mjs';

const require = createRequire(import.meta.url);
const CK = path.join(ROOT, 'work/build/chart-kit');

// ------------------------------------------------------------------------------------------------------------- words
// A generator's page words (--page-words all, read-only), once a build per generator
const GEN = {};
export function page_words(generator) {
  if (!GEN[generator]) {
    const r = spawnSync('python3', ['-I', path.join(ROOT, generator), '--page-words', 'all'], { encoding: 'utf8', cwd: ROOT, maxBuffer: 16 * 1024 * 1024 });
    if (r.status !== 0 || !r.stdout.trim()) throw new Error(`${generator} --page-words all: ${(r.stderr || r.stdout).trim().slice(0, 400)}`);
    GEN[generator] = JSON.parse(r.stdout);
  }
  return GEN[generator];
}
export const GEN22 = 'work/build/scripts/phase-4/phase4_ch22_build.py';
export const GEN23 = 'work/build/scripts/phase-4/phase4_ch23_build.py';

// The words a renderer prints that no key holds yet: each is listed in the notes' "Composed" and in the plate's facts
export const COMPOSED = [];
// DL13b-1, DL13b-2 (the data lead's rulings, which govern where they differ from DD-1): the stills draw at 327 px
export const STILL_PX = 327;
// a still: the kit's drawing as a block and the kit's source block under it, on its ground; nothing redrawn
export const still_html = (d, ground = 'newsprint', cls = 'ks-still') => `<div class="${cls} oa-surface-${ground}" style="width:${STILL_PX}px">${d.svg}${d.block}</div>`;
export const STILL_CSS = '.ks-still .oac-svg{display:block;max-width:none}.ks-still .oac-src{flex-direction:column}.ks-still .oac-source,.ks-still .oac-credit{max-width:none}';
export function composed(where, words) { COMPOSED.push({ where, words }); return words; }
// the generator's word where it prints one (editor 2's keys: view_alts, tags, FRAME['overlay']), else my stand-in, listed;
// {w}, {h} and {col} in a word take the number the renderer draws
export function pick(v, where, fallback, vars = {}) {
  const s = v != null && v !== '' ? v : composed(where, fallback);
  // AX-1 (chat 14b): the editor may write a number the kit draws as {w} or {{w}}
  return typeof s === 'string' ? s.replace(/\{\{(w|h|col)\}\}|\{(w|h|col)\}/g, (m, k1, k2) => { const k = k1 || k2; return vars[k] != null ? String(vars[k]) : m; }) : s;
}
export const VA = (W, k) => (W.view_alts || {})[k];
export const OV = (W, id, k) => (((W.frame || {}).overlay || {})[id] || {})[k];
export const TG = (W, k) => (W.tags || {})[k];

// ------------------------------------------------------------------------------------------------------------- chart
// The chart kit's own drawing of a spec at px wide on a ground, with the kit's own source-line element, as the video
// frame's chart_parts() calls it; nothing redrawn
let KITMOD = null;
const RUNS = {};
async function kit() {
  if (!KITMOD) {
    const m = await import(path.join(CK, 'oa-chart.mjs'));
    KITMOD = { m, K: m.load_kit(), C: require(path.join(CK, 'checks.js')) };
  }
  return KITMOD;
}
// a card form's own drawings (Rule 14.141, DR-268): the kit's Node drawing of each crop, which its PNGs match (the kit's
// parity check), for a frame; the PNGs themselves come from the kit's build (DL13b-5)
export async function chart_card(id) {
  const { m } = await kit();
  const sp = path.join(CK, 'specs', `${id}.json`);
  const spec = JSON.parse(fs.readFileSync(sp, 'utf8'));
  // B23 with DR-481 (Apply 2; the data lead's contract C2): a card as the kit places it takes the spec's card.placed.labels
  // over its labels (S95: the portrait's title at 48 px, so its plot stands 320 px tall or more). The chart kit reads no
  // key of card.placed, so chapter 14's own crop of the chart keeps its drawing
  const placed = spec.card && spec.card.placed;
  if (placed) { spec.labels = Object.assign(spec.labels || {}, placed.labels || {}); delete spec.card.placed; }
  const res = m.run_spec(spec, { grounds: ['newsprint'], widths: [1440, 390], spec_path: sp, sweep: false, no_narrow: true });
  return { spec, faults: res.faults, crops: Object.fromEntries(res.drawings.filter((d) => d.crop).map((d) => [d.crop, d.svg])), css: m.kit_parts().css };
}
export async function chart_still(id, px, ground = 'newsprint') {
  const { m, K, C } = await kit();
  if (!RUNS[id]) {
    const sp = path.join(CK, 'specs', `${id}.json`);
    const spec = JSON.parse(fs.readFileSync(sp, 'utf8'));
    RUNS[id] = { spec, res: m.run_spec(spec, { grounds: ['newsprint', 'charcoal'], widths: [1440, 390], spec_path: sp, sweep: false, no_narrow: true }) };
  }
  const { spec, res } = RUNS[id];
  const d = K.draw(spec, res.rows, { width: px, ground, tokens: m.TOK[ground], extra: m.extra_rows({ datasets: res.datasets }) });
  const faults = [...res.faults, ...C.check_drawing(spec, d, m.TOK[ground], `${px} px on ${ground}`)];
  const vb = d.svg.match(/viewBox="0 0 ([\d.]+) ([\d.]+)"/);
  const fig = K.figure(spec, res.rows, { id: `ks-${id}`, svg: '<!--ks-->', guide: true });
  const src = (fig.match(/<p class="oac-source"[^>]*>[\s\S]*?<\/p>/) || [null])[0];
  if (!src) faults.push('the chart kit wrote no source line (p.oac-source)');
  // DL13b-1 and DL13b-2: the picture's foot is the kit's own source block whole (its hairline, the source line with its
  // label, and the credit), as K.figure writes it
  const block = (fig.match(/<div class="oac-src">[\s\S]*?<\/div>/) || [null])[0];
  if (!block) faults.push('the chart kit wrote no source block (div.oac-src)');
  return { spec, svg: d.svg, w: vb ? +vb[1] : px, h: vb ? +vb[2] : d.height, faults, src, block, css: m.kit_parts().css };
}

// ------------------------------------------------------------------------------------------------------------- facts
// What a view tells the checks, in the page: every word with its text, boxes, size (an SVG word scaled to its drawn size),
// weight and inks; every mark's box; the reds with their jobs; the dark panels (the outermost element painted Charcoal or
// Prussian), as the kit gathers them
function view_facts() {
  const root = document.querySelector('.oa-app-art');
  const out = { words: [], marks: [], reds: [], red_marks: [], dark: [] };
  const bg = (el) => { for (let e = el; e; e = e.parentElement) { const c = getComputedStyle(e).backgroundColor; if (c && c !== 'rgba(0, 0, 0, 0)' && c !== 'transparent') return c; } return 'rgb(255, 255, 255)'; };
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
    let scale = 1;
    for (let e = el; e && e !== root; e = e.parentElement) { const tf = getComputedStyle(e).transform; if (tf && tf !== 'none') { const mm = tf.match(/matrix\(([-\d.e]+)/); if (mm) scale *= +mm[1]; } }
    if (svg && svg.viewBox && svg.viewBox.baseVal && svg.viewBox.baseVal.width) size *= svg.getBoundingClientRect().width / scale / svg.viewBox.baseVal.width;
    size *= scale;
    const lab = el.closest('[data-kit-label]');
    // ED15c-2 (chat 15d): a print piece's label chip (pp-chip) and a mark hidden from a screen reader (no letter or figure,
    // as the pillars' arrow, BR-S1), each flagged only where drawn; only chapters 24 and 25's whole-run reading reads the
    // flags (video-frame.mjs, line_runs), so no other application's alt or check changes
    const chip = !!el.closest('[class^="pp-chip"]'), hid = !!el.closest('[aria-hidden="true"]') && !/[\p{L}\p{N}]/u.test(t);
    // EV14-5 (chat 14): the run's whole text, so a run past 200 characters still matches its alt word for word
    out.words.push({ text: t, size: +size.toFixed(2), weight: cs.fontWeight, color: svg ? cs.fill : cs.color, bg: bg(el), svg: !!svg,
      tick: !!el.closest('.oac-t-tick') || /\boac-t-tick\b/.test(el.getAttribute('class') || ''), label: lab ? lab.getAttribute('data-kit-label') : null, rects,
      ...(chip ? { chip: true } : {}), ...(hid ? { hidden_mark: true } : {}) });
  }
  root.querySelectorAll('svg').forEach((s) => {
    if (s.closest('defs, symbol')) return;
    const b = s.getBoundingClientRect();
    if (b.width < 1 || b.height < 1 || getComputedStyle(s).display === 'none') return;
    out.marks.push({ cls: String(s.getAttribute('class') || ''), red: s.getAttribute('data-red'), rect: [b.left, b.top, b.width, b.height] });
  });
  root.querySelectorAll('[data-red]').forEach((e) => {
    const b = e.getBoundingClientRect();
    if (!b.width || getComputedStyle(e).display === 'none') return;
    out.reds.push(e.getAttribute('data-red'));
    out.red_marks.push({ red: e.getAttribute('data-red'), job: e.getAttribute('data-red-job') || '', rect: [b.left, b.top, b.width, b.height] });
  });
  out.sections = [...root.querySelectorAll('[data-oa-section]')].map((e) => ({ name: e.getAttribute('data-oa-section'), top: Math.round(e.getBoundingClientRect().top) }));
  const DARK = { 'rgb(18, 18, 18)': 'charcoal', 'rgb(31, 45, 90)': 'prussian' };
  const darkOf = (e) => DARK[getComputedStyle(e).backgroundColor];
  root.querySelectorAll('*').forEach((e) => {
    const k = darkOf(e); if (!k) return;
    for (let q = e.parentElement; q && q !== root.parentElement; q = q.parentElement) if (darkOf(q)) return;
    const b = e.getBoundingClientRect(); if (b.width < 1 || b.height < 1) return;
    out.dark.push({ color: k, tag: e.tagName.toLowerCase(), cls: String(e.getAttribute('class') || '').slice(0, 40), rect: [b.left, b.top, b.width, b.height] });
  });
  return out;
}

const lum = (c) => { const m = String(c).match(/[\d.]+/g); if (!m) return null; return m.slice(0, 3).map((x) => +x / 255).map((x) => (x <= 0.04045 ? x / 12.92 : ((x + 0.055) / 1.055) ** 2.4)).reduce((a, x, i) => a + x * [0.2126, 0.7152, 0.0722][i], 0); };
export const ratio = (a, b) => { const x = lum(a), y = lum(b); if (x == null || y == null) return null; return (Math.max(x, y) + 0.05) / (Math.min(x, y) + 0.05); };
const inside = (r, b, tol = 0.75) => r[0] >= b[0] - tol && r[1] >= b[1] - tol && r[0] + r[2] <= b[0] + b[2] + tol && r[1] + r[3] <= b[1] + b[3] + tol;

// SVG elements the browser serializes with a closing tag, written self-closed as the masters and lib.mark() write them
export const self_close = (html) => html.replace(/<(path|rect|circle|ellipse|line|polyline|polygon|use|stop)\b([^<>]*?)><\/\1>/g, '<$1$2/>');

// Every id in a frame takes the view's suffix, with every reference to it, so two frames that draw the same chart or the
// same keyline on one page never share an id
export function uniq_ids(html, suffix) {
  const ids = [...new Set([...html.matchAll(/\sid="([^"]+)"/g)].map((m) => m[1]))];
  let out = html;
  for (const id of ids) {
    const e = id.replace(/[.*+?^${}()|[\]\\]/g, '\\$&');
    out = out.replace(new RegExp(`(\\sid=")${e}(")`, 'g'), `$1${id}-${suffix}$2`)
      .replace(new RegExp(`(href="#|url\\(#|aria-labelledby="|aria-describedby=")${e}([")\\s])`, 'g'), `$1${id}-${suffix}$2`);
  }
  return out;
}

// The overlay's label size and line width for a frame w px wide, so a chip reads at 13 px or more where the guide's 722 px
// stage shows the frame (one frame a row), and a line at about 1 px
export const chip = (w) => ({ ls: Math.max(13, Math.ceil(13 * w / Math.min(w, 720))), sw: Math.max(1, +(w / 720).toFixed(2)) });

// ------------------------------------------------------------------------------------------------------------- chat 14
const r2 = (x) => Math.round(x * 100) / 100;
const NC = 'var(--oa-color-surface-newsprint)';
// The narrowest a frame alone in its row draws: the guide's plate at a 360 px window (measured on the page, chat 14). A view
// the chapter places two to a row says its own narrowest width (min_draw)
export const ROW_MIN = 262;
const meets = (a, b, pad = 2) => a[0] < b[0] + b[2] + pad && b[0] < a[0] + a[2] + pad && a[1] < b[1] + b[3] + pad && b[1] < a[1] + a[3] + pad;

// DQ-4 (the design director's ruling, chat 14): each overlay layer keeps its line and takes a numeral in the label face on a
// chip of the frame's ground, sized to read 13 px or more at the narrowest width the plate draws the frame, in the layer's
// corner and never over a word or a small mark of the frame; the layer's words go to the legend the chapter prints under
// the frame as live text. A box's line sits just outside the box it marks (CD12b-S2), held inside the drawing; a crop's
// shade or hatch keeps its edge on the crop itself
export function key_layers(layers, o) {
  const ls = Math.max(13, Math.ceil(13.2 * o.W / o.min_draw));
  const avoid = [...o.words.flatMap((x) => x.rects), ...o.marks.filter((m) => m.rect[2] * m.rect[3] < 0.25 * o.W * o.H && !/oac-svg/.test(m.cls)).map((m) => m.rect)];
  // CR-2 (chat 14b): a key stays clear of every layer's line and of every other layer's hatch or shade as well, so no line
  // crosses its chip and no hatch covers its numeral (the chips also draw last, chips_last())
  const strokes = layers.flatMap((L, i) => {
    const t = Math.max(2, (L.sw || 2)) + 2;
    if (L.kind === 'circle') return [{ i, r: [L.cx - L.r - t, L.cy - L.r - t, 2 * (L.r + t), 2 * (L.r + t)], ring: true }];
    if (!(L.w > 0 && L.h > 0)) return [];
    const area = /hatch|shade/.test(L.kind || '') ? [{ i, r: [L.x, L.y, L.w, L.h], area: true }] : [];
    return [...area, { i, r: [L.x - t, L.y - t, L.w + 2 * t, 2 * t] }, { i, r: [L.x - t, L.y + L.h - t, L.w + 2 * t, 2 * t] },
      { i, r: [L.x - t, L.y - t, 2 * t, L.h + 2 * t] }, { i, r: [L.x + L.w - t, L.y - t, 2 * t, L.h + 2 * t] }];
  });
  const chips = [];
  let li = -1;
  return layers.map((L0) => {
    li += 1;
    const me = li;
    const L = { ...L0 };
    const sw = L.sw || 2, hw = sw / 2;
    // FE13-17 (Apply 2, register row A1-EC-1): a layer that says inside: true keeps its box, and lib.overlay() draws its
    // line inside it, so the line never meets a mark that stands against the box's outside; every other line sits just
    // outside its box, as before
    if ((!L.kind || L.kind === 'edge' || L.kind === 'solid') && !L0.inside) {
      const x0 = Math.max(hw, L.x - hw), y0 = Math.max(hw, L.y - hw), x1 = Math.min(o.W - hw, L.x + L.w + hw), y1 = Math.min(o.H - hw, L.y + L.h + hw);
      Object.assign(L, { x: r2(x0), y: r2(y0), w: r2(x1 - x0), h: r2(y1 - y0) });
    }
    if (L.kind === 'circle') L.r = r2(L.r + hw);
    if (!L.label) return L;
    // AX-11 (chat 14b): a layer may name the key it shares with its kin in other views (num_key), whatever its words
    const kw = L0.num_key ? `key:${L0.num_key}` : String(L.label).replace(/\d[\d.,]*/g, '#');
    if (!o.nums.has(kw)) o.nums.set(kw, o.nums.size + 1);
    const n = o.nums.get(kw);
    if (!o.legend.some((e) => e.n === n && e.words === L.label)) o.legend.push({ n, words: L.label });
    // CD16-M2 (chat 16): a layer may name a shorter chip (chip_h, in the view's px), where its one free place lies between a
    // line of words and a frame's line; the numeral keeps its size and centres in it (lib.mjs). No other layer names one
    const cw = Math.round(String(n).length * ls * 0.68 + ls * 0.8), ch = L0.chip_h ? Math.round(L0.chip_h) : Math.round(ls * 1.6), m = Math.max(4, Math.round(ls / 4));
    const b = L0.kind === 'circle' ? { x: L0.cx - L0.r, y: L0.cy - L0.r, w: 2 * L0.r, h: 2 * L0.r } : L0;
    const cands = [];
    if (L0.lx !== undefined || L0.ly !== undefined) cands.push([L0.lx ?? b.x + m, L0.ly ?? b.y + m]);
    if (b.w > 0 && b.h > 0) cands.push([b.x + m, b.y + m], [b.x + b.w - cw - m, b.y + m], [b.x + m, b.y + b.h - ch - m], [b.x + b.w - cw - m, b.y + b.h - ch - m],
      [b.x, b.y - ch - m], [b.x + b.w - cw, b.y - ch - m], [b.x, b.y + b.h + m], [b.x + b.w - cw, b.y + b.h + m],
      [b.x - cw - m, b.y], [b.x + b.w + m, b.y], [b.x - cw - m, b.y + b.h - ch], [b.x + b.w + m, b.y + b.h - ch]);
    const crosses = (c) => strokes.some((st) => !st.ring && (st.area ? st.i !== me : true) && meets(c, st.r, 0));
    // CR-2: first a place clear of every layer as well; where a crowded frame has none, the old rule (clear of words, marks
    // and other keys), since the chip draws last and covers a line under it
    let at = null;
    // Apply 2 (Engineer M's request, the wide chart frame with the question, Spec 9.1): a layer may name its key's place
    // (key_at: [x, y], in the view's px). It is taken whenever the chip there lies inside the frame and is clear of every
    // word, mark and other key, whatever line it meets, since the chip draws last; else the places below are tried as
    // before. No layer names one unless its renderer says so
    if (Array.isArray(L0.key_at)) {
      const [x, y] = L0.key_at;
      if (x >= 0 && y >= 0 && x + cw <= o.W && y + ch <= o.H && !avoid.some((r) => meets([x, y, cw, ch], r)) && !chips.some((c) => meets([x, y, cw, ch], c, m))) at = [x, y];
    }
    if (!at) for (const strict of o.clear_layers ? [true, false] : [false]) {
      const ok = ([x, y]) => x >= 0 && y >= 0 && x + cw <= o.W && y + ch <= o.H && !avoid.some((r) => meets([x, y, cw, ch], r)) && !chips.some((c) => meets([x, y, cw, ch], c, m))
        && (!strict || !crosses([x, y, cw, ch]));
      at = cands.find(ok);
      if (!at && o.edge_slide && strict && b.w > 0 && b.h > 0) {
        // CD2-S2 (DR-390, chat 14d; the video frames alone pass edge_slide): where no corner holds the key, it sits on its own
        // box's edge, centered on the line, slid along the top edge from the left, then the foot, then the left and right
        // sides from the top; it may cover its own line (it draws last), never another layer's, and keeps m clear of words
        const xs = [], ys = [];
        for (let x = b.x + m; x + cw <= b.x + b.w - m + 1e-6; x += m) xs.push(x);
        for (let y = b.y + m; y + ch <= b.y + b.h - m + 1e-6; y += m) ys.push(y);
        const slide = [...xs.map((x) => [x, b.y - ch / 2]), ...xs.map((x) => [x, b.y + b.h - ch / 2]),
          ...ys.map((y) => [b.x - cw / 2, y]), ...ys.map((y) => [b.x + b.w - cw / 2, y])];
        const others = strokes.filter((st) => st.i !== me);
        const fits = ([x, y]) => x >= 0 && y >= 0 && x + cw <= o.W && y + ch <= o.H && !avoid.some((r) => meets([x, y, cw, ch], r, m))
          && !chips.some((c) => meets([x, y, cw, ch], c, m)) && !others.some((st) => !st.ring && meets([x, y, cw, ch], st.r, 0));
        at = slide.find(fits) || null;
      }
      if (!at) {
        // else the free place nearest the layer's corner, on a grid a quarter of the chip apart
        const [ax, ay] = cands[0] || [b.x, b.y], st = m;
        let best = null;
        for (let y = 0; y + ch <= o.H; y += st) for (let x = 0; x + cw <= o.W; x += st) { if (!ok([x, y])) continue; const d = (x - ax) ** 2 + (y - ay) ** 2; if (!best || d < best[2]) best = [x, y, d]; }
        if (best && (!strict || best[2] <= (4 * Math.max(cw, ch)) ** 2)) at = [best[0], best[1]];
      }
      if (at) break;
    }
    if (!at) { o.faults.push(`the overlay's key ${n} ("${String(L.label).slice(0, 40)}") finds no place clear of the frame's words`); at = cands[0] || [Math.max(0, b.x), Math.max(0, b.y)]; }
    chips.push([at[0], at[1], cw, ch]);
    return { ...L, label: String(n), ls, lx: r2(at[0]), ly: r2(at[1]) };
  });
}

// CR-2 (chat 14b): every key's chip and numeral draw last in the overlay, above every layer's lines and hatch
export function chips_last(svg) {
  const keys = [];
  const out = svg.replace(/<rect class="chip"[^>]*\/><text\b[^>]*>[^<]*<\/text>/g, (m) => { keys.push(m); return ''; });
  if (!keys.length) return svg;
  const at = out.lastIndexOf('</g></g>');
  return at < 0 ? svg : out.slice(0, at) + keys.join('') + out.slice(at);
}

// AL-63 with DQ-4: a solid box's line and a circle take their Newsprint twin, as overlay_two_inks() gives an edge and a
// hatched box theirs: the solid box's twin just outside it, the circle's in the gaps of its dashes
export function twin_lines(svg) {
  return svg
    .replace(/(<rect class="hatch"[^>]*\/>)?<rect class="solid" x="([\d.-]+)" y="([\d.-]+)" width="([\d.-]+)" height="([\d.-]+)" stroke-width="([\d.]+)"\/>/g,
      (m, hatch, x, y, w, h, sw) => (hatch ? m : m + `<rect x="${r2(+x - +sw)}" y="${r2(+y - +sw)}" width="${r2(+w + 2 * sw)}" height="${r2(+h + 2 * sw)}" style="fill:none;stroke:${NC};stroke-width:${sw}"/>`))
    .replace(/<circle class="edge" cx="([\d.-]+)" cy="([\d.-]+)" r="([\d.]+)" stroke-width="([\d.]+)" stroke-dasharray="([\d.]+) ([\d.]+)"\/>/g,
      (m, cx, cy, r, sw, on, off) => m + `<circle cx="${cx}" cy="${cy}" r="${r}" style="fill:none;stroke:${NC};stroke-width:${sw};stroke-dasharray:${off} ${on};stroke-dashoffset:${off}"/>`);
}

// DQ-1 and DQ-3 (the design director's rulings, chat 14), in the guide's frame alone (an export never carries them): the
// platform's own text, set in the platform's sizes, takes data-oa-type="platform" (Substack's column and welcome page); a
// box that draws a file the kit exports and checks takes data-oa-image (a card in a feed, a grid's cells, the chart still in
// Substack's column, the email's images; a view that is the chart kit's own card, v.image). The guide check reads a
// platform's words against the floor and contrast only, and an image's words not at all, since the kit checks the file
export function frame_marks(html, v = {}) {
  let out = html.replace(/ class="(so-pic|so-cell|sb-img|sb-crop)"/g, ' class="$1" data-oa-image')
    .replace(/ data-img="/g, ' data-oa-image data-img="')
    .replace(/ class="(sb-col sb-body|sb-wl)"/g, ' class="$1" data-oa-type="platform"');
  if (v.image) out = out.replace('<div class="so"', '<div class="so" data-oa-image');
  return out;
}

// ------------------------------------------------------------------------------------------------------------- build
// DR-378 (chat 14d, the design director's contract L): a view the chapter's generator gives legend lines
// (PAGES[aid]['legend_lines'][view], read through --page-words all) is placed in the guide without its notes. Each note
// (est_tag's paragraph) keeps its box at the width and height it draws, with no words and no ink, so every other part of
// the frame sits where the export draws it; the export, its page and its manifest entry keep their notes (L3a, L3b)
function legend_lines(r, spec) {
  const out = {};
  for (const g of new Set((r.words_records || []).filter((x) => x.id === spec.id).map((x) => x.generator))) {
    Object.assign(out, ((page_words(g)[spec.id] || {}).legend_lines) || {});
  }
  return out;
}
const NOTE_RE = /<p class="(kf-est[^"]*)" data-kit-label="estimate"(?: style="([^"]*)")?>[\s\S]*?<\/p>/g;
// every element's box in the frame, in layout px, document order
const GEO = () => [...document.querySelectorAll('.oa-app-art *')].map((e) => { const b = e.getBoundingClientRect(); return [b.x, b.y, b.width, b.height].map((x) => +x.toFixed(2)); });

export async function build_views({ r, spec, o, browser, dir, facts, manifest, stem, fonts, tokens }) {
  const faults = [...(r.faults || [])];
  const views = [], frames = [], symbols = {};
  const LL = legend_lines(r, spec);
  for (const key of Object.keys(LL)) {
    const rv = r.views.find((x) => x.key === key);
    if (!rv || rv.frame === false) faults.push(`${key}: the generator gives legend lines for a view ${spec.id} ${rv ? 'places in no frame' : 'does not draw'}`);
  }
  // DQ-4 (chat 14): one numeral a layer's words across the application's views, so a row of views keys alike
  const nums = new Map(), kf = [];
  facts.views = facts.views || [];
  facts.composed = COMPOSED.filter((c) => c.where.startsWith(spec.id));
  for (const v of r.views) {
    const vf = [];
    const W = Math.round(v.w), H = Math.round(v.h || 0), k = v.scale || 1;
    const PW = Math.round(W * k);
    const head = `<!doctype html>
<html lang="en" data-oa-theme="${v.theme || 'light'}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>${esc(`${spec.id} ${v.key}`)}</title>
<style>${fonts}</style>
<style>${tokens}</style>
<style>${r.kit_css || ''}</style>
<style>html,body{margin:0;padding:0}body{background:var(--oa-color-surface-newsprint)}.oa-app-art{position:relative;overflow:hidden;width:${W}px;height:${H}px}
${r.css}</style>
</head>
`;
    const pf = path.join(dir, `export-${v.key}.html`);
    if (v.measure) {
      // a view whose height follows its words: laid out in a tall window, each scaled still's box set to its drawing's
      // height times its scale, the block measured, and the markup taken back from the page with those heights written in
      fs.writeFileSync(pf, head.replace(`height:${H}px}`, 'height:auto}') + `<body><div class="oa-app-art">${v.html}</div></body>\n</html>\n`);
      const pm = await browser.newPage({ viewport: { width: W, height: 4000 }, deviceScaleFactor: 1 });
      await pm.goto('file://' + pf, { waitUntil: 'load' });
      await pm.evaluate(() => document.fonts.ready);
      const m = await pm.evaluate((pad) => {
        document.querySelectorAll('[data-scale-wrap]').forEach((w) => { const k = +w.getAttribute('data-scale-wrap'); const c = w.firstElementChild; w.style.height = `${+(c.offsetHeight * k).toFixed(3)}px`; });
        const b = document.querySelector('[data-measure="block"]').getBoundingClientRect();
        const img = document.querySelector('[data-measure="img"]');
        const H = Math.ceil(b.bottom + pad - 0.001);
        const root = document.querySelector('.oa-app-art').firstElementChild;
        root.style.height = `${H}px`;
        return { H, img_top: img ? +img.getBoundingClientRect().top.toFixed(2) : null, html: root.outerHTML };
      }, v.pad_bottom ?? 32);
      await pm.close();
      // DD2-NF2: the browser writes an SVG element it read as <path .../> back as <path ...></path>; written self-closed
      // again, so a master's symbol is the same string in every plate and the guide carries it once
      v.html = self_close(m.html); v.h = m.H;
      if (v.layers_fn) v.layers = v.layers_fn(m.H, m.img_top);
    }
    if (v.crop_para) {
      // R-6 (the design director, chat 14b): a phone's first screen ended 24 px under the last whole paragraph above the
      // screen's foot, at the same width (chapter 22's opener)
      fs.writeFileSync(pf, head + `<body><div class="oa-app-art">${v.html}</div></body>\n</html>\n`);
      const pc = await browser.newPage({ viewport: { width: W, height: Math.round(v.h) }, deviceScaleFactor: 1 });
      await pc.goto('file://' + pf, { waitUntil: 'load' });
      await pc.evaluate(() => document.fonts.ready);
      const foot = await pc.evaluate((h) => {
        const top = document.querySelector('.oa-app-art').getBoundingClientRect().top;
        const blocks = [...document.querySelectorAll('.oa-app-art p, .oa-app-art h1, .oa-app-art h2, .oa-app-art li')].filter((e) => e.textContent.trim())
          .map((e) => e.getBoundingClientRect()).filter((b) => b.height > 0 && b.bottom - top <= h + 0.01);
        return blocks.length ? Math.max(...blocks.map((b) => b.bottom - top)) : null;
      }, v.h);
      await pc.close();
      if (foot != null) {
        const nh = Math.ceil(foot + 24);
        v.html = v.html.replace(new RegExp(`height:\\s*${Math.round(v.h)}px`), `height:${nh}px`);
        v.h = nh;
      }
    }
    const H_ = Math.round(v.h), PH_ = Math.round(H_ * k);
    if (v.export && v.export.name) v.export.name = v.export.name.replace('HEIGHT', String(PH_));
    const head2 = head.replace(`height:${H}px}`, `height:${H_}px}`);
    fs.writeFileSync(pf, head2 + `<body><div class="oa-app-art">${v.html}</div></body>\n</html>\n`);
    const p = await browser.newPage({ viewport: { width: W, height: H_ }, deviceScaleFactor: k });
    await p.goto('file://' + pf, { waitUntil: 'load' });
    await p.evaluate(() => document.fonts.ready);
    const f = await p.evaluate(view_facts);
    const X = (b) => b.map((x) => +(x * k).toFixed(2));
    const words = f.words.map((x) => ({ ...x, size: +(x.size * k).toFixed(2), rects: x.rects.map(X) }));
    const shot = path.join(dir, `frame-${v.key}.png`);
    await p.screenshot({ path: shot, clip: { x: 0, y: 0, width: W, height: H_ } });
    // DR-378 (contract L3): the notes' drawn boxes and every element's place, for the guide's frame without the notes
    const lines = v.frame !== false && Array.isArray(LL[v.key]) ? LL[v.key] : null;
    // the browser lays out in 64ths of a pixel and prints a computed length rounded, so each is taken back to its 64th
    const notes = lines ? await p.evaluate(() => [...document.querySelectorAll('.oa-app-art [data-kit-label="estimate"]')].map((e) => { const c = getComputedStyle(e); return [c.width, c.height].map((x) => Math.round(parseFloat(x) * 64) / 64); })) : null;
    const geo = lines ? await p.evaluate(GEO) : null;
    await p.close();
    let blank = null;
    if (lines) {
      const lf = [];
      // L3d: one line a note. FE13-17 (Apply 2, register row A1-EC-3): where the generator gives fewer lines than the frame
      // draws notes, one line may serve every note that draws the same words (LinkedIn's typed name, drawn at 552 and at
      // 390 px in one frame), so the lines must then number the notes' different words, in the order each is first drawn
      const said = [...v.html.matchAll(NOTE_RE)].map((m) => m[0].replace(/<[^>]+>/g, '').replace(/\s+/g, ' ').trim());
      const firsts = [...new Set(said)];
      const shared = lines.length !== notes.length && said.length === notes.length && lines.length === firsts.length;
      if (lines.length !== notes.length && !shared) lf.push(`${lines.length} legend line(s) for the ${notes.length} note(s) the frame draws${firsts.length !== notes.length ? `, ${firsts.length} with words of their own` : ''}`);
      let i = 0;
      blank = v.html.replace(NOTE_RE, (m, cls, st) => {
        const [nw, nh] = notes[i] || [NaN, NaN];
        i += 1;
        if (!Number.isFinite(nw) || !Number.isFinite(nh)) { lf.push(`note ${i} has no drawn box`); return m; }
        return `<p class="${cls}" data-kit-label="estimate" data-oa-legend-line="${shared ? firsts.indexOf(said[i - 1]) + 1 : i}" style="${st ? st.replace(/;?\s*$/, ';') : ''}width:${nw}px;height:${nh}px;flex:none"></p>`;
      });
      if (i !== notes.length) lf.push(`${i} note(s) found in the markup, ${notes.length} drawn`);
      // L3a: with the notes taken out, every element of the frame (each note's own box included) sits where it did
      const bf = path.join(dir, `export-${v.key}-lines.html`);
      fs.writeFileSync(bf, head2 + `<body><div class="oa-app-art">${blank}</div></body>\n</html>\n`);
      const pb = await browser.newPage({ viewport: { width: W, height: H_ }, deviceScaleFactor: 1 });
      await pb.goto('file://' + bf, { waitUntil: 'load' });
      await pb.evaluate(() => document.fonts.ready);
      const geo2 = await pb.evaluate(GEO);
      const left = await pb.evaluate(() => [...document.querySelectorAll('.oa-app-art [data-kit-label="estimate"]')].filter((e) => e.textContent.trim()).length);
      await pb.close();
      if (geo2.length !== geo.length) lf.push(`the frame without its notes holds ${geo2.length} elements, the export ${geo.length}`);
      else {
        const moved = geo.findIndex((a, j) => a.some((x, n) => Math.abs(x - geo2[j][n]) > 0.01));
        if (moved >= 0) lf.push(`without its notes, element ${moved + 1} moves from [${geo[moved]}] to [${geo2[moved]}]`);
      }
      if (left) lf.push(`${left} note(s) keep words in the frame`);
      vf.push(...lf.map((x) => `legend lines: ${x}`));
    }
    // the checks: the floor and the live box (our words only: a label on a platform's own part is the frame's, not ours),
    // contrast of each live word on its ground, the alt, one working red
    const ours = words.filter((x) => !x.label);
    if (v.floor_px) for (const x of ours) if (x.size < v.floor_px - 0.01) { vf.push(`"${x.text.slice(0, 40)}" at ${x.size} px, under the ${v.floor_px} px floor`); }
    // a word's line box may reach past the live box where its letters do not (export_checks.py reads the ink); a line box
    // is allowed 12 percent of its size over the edge
    if (v.live) for (const x of ours) for (const rr of x.rects) if (!inside(rr, v.live, Math.max(0.75, 0.12 * x.size))) { vf.push(`"${x.text.slice(0, 40)}" leaves the live box at [${rr.map(Math.round)}]`); break; }
    if (v.live) for (const mk of f.marks) { const rr = X(mk.rect); if (!/oac-svg/.test(mk.cls) && !inside(rr, v.live, 1)) vf.push(`a mark (${mk.cls || 'svg'}) leaves the live box at [${rr.map(Math.round)}]`); }
    for (const x of words) { if (x.svg) continue; const cr = ratio(x.color, x.bg); if (cr !== null && cr < (x.size >= 24 || (x.size >= 18.66 && +x.weight >= 700) ? 3 : 4.5)) vf.push(`"${x.text.slice(0, 40)}" at ${cr.toFixed(2)} to 1 (${x.color} on ${x.bg})`); }
    // R-1 (the design director, chat 14b): an estimate's label never meets a word of the frame it sits in
    for (const tg of words.filter((x) => x.label === 'estimate')) {
      const hit = ours.find((x) => x.rects.some((a) => tg.rects.some((b) => a[0] < b[0] + b[2] - 0.5 && b[0] < a[0] + a[2] - 0.5 && a[1] < b[1] + b[3] - 0.5 && b[1] < a[1] + a[3] - 0.5)));
      if (hit) vf.push(`the label "${tg.text.slice(0, 40)}" meets the words "${hit.text.slice(0, 40)}"`);
    }
    const working = f.red_marks.filter((x) => x.red === 'working');
    if (working.length > 1 && !v.same_card) vf.push(`${working.length} working reds in one view (${working.map((x) => x.job).join('; ')})`);
    // AX-3 (chat 14b, the editor's "Words for" 8): a framed view's alt ends with every run it draws that the alt does not
    // carry yet, in drawing order ("Its words: “run”; “run”."): our labels and measure lines, the platform's part labels,
    // names, handles and post words; the whole-page frames of A26, A28 and A29 take the editor's own alts
    if (v.frame !== false && v.alt && !['A26', 'A28', 'A29'].includes(spec.id)) {
      const miss = alt_misses(words, v.alt);
      if (miss.length) v.alt = `${String(v.alt).trim().replace(/([^.?!”’)])$/, '$1.')} Its words: ${miss.map((x) => `“${x}”`).join('; ')}.`;
      const still = alt_misses(words, v.alt);
      if (still.length) vf.push(`the alt still lacks ${still.length} of the view's words (AX-3): ${still.slice(0, 4).map((x) => `"${x.slice(0, 40)}"`).join(', ')}`);
    }
    if (v.alt_words) { const am = alt_misses(ours, v.alt); if (am.length) vf.push(`the alt lacks ${am.length} of the view's words: ${am.slice(0, 6).map((x) => `"${x.slice(0, 40)}"`).join(', ')}`); }
    if (v.frame !== false && (!v.alt || String(v.alt).trim().length < 15)) vf.push('no alt of 15 characters or more');
    // Rule 05.1 on the view's pixels (its first screen where it names one), by tools/screen_shares.py
    const rec = { key: v.key, w: W, h: H_, scale: k, px: [PW, PH_], theme: v.theme || 'light', words, marks: f.marks.map((m) => ({ ...m, rect: X(m.rect) })),
      reds: f.reds, red_marks: f.red_marks.map((m) => ({ ...m, rect: X(m.rect) })), live: v.live || null, floor_px: v.floor_px || null, sign_off: v.sign_off || null,
      sizes: [...new Set(ours.map((x) => x.size))].sort((a, b) => a - b) };
    const bi = path.join(dir, `shares-${v.key}.in.json`), bo = path.join(dir, `shares-${v.key}.out.json`);
    const vh = v.screen_vh ? Math.min(v.screen_vh, H_) : H_;
    // EV14-6 (chat 14): the capture is at the view's device scale k, so the screen, the width, the panels and the sections
    // are given in the capture's pixels (at k = 1, exactly as before)
    fs.writeFileSync(bi, JSON.stringify([{ png: shot, vh: Math.round(vh * k), width: PW, theme: v.theme || 'light',
      sections: v.sections === false ? [] : (f.sections || []).map((x) => ({ ...x, top: Math.round(x.top * k) })),
      dark: f.dark.map((d) => ({ ...d, rect: d.rect.map((x) => Math.round(x * k)) })) }]));
    const sr = spawnSync('python3', ['-I', path.join(ROOT, 'work/build/app-kit/tools/screen_shares.py'), '--batch', bi, bo], { encoding: 'utf8' });
    if (sr.status !== 0) vf.push('the Rule 05.1 measure did not run: ' + (sr.stderr || sr.stdout).trim().slice(0, 200));
    else {
      const all = JSON.parse(fs.readFileSync(bo, 'utf8'))[0];
      const scr = all[0];
      rec.rule_05_1 = { screen: v.screen_vh ? `first ${vh} px` : 'the whole view', newsprint: scr.newsprint, dark: scr.dark, red: scr.red, panels: scr.panels, faults: scr.faults };
      // DD-3 6.7: a view with sections is judged on its first screen and on each section's opening screen
      if (all.length > 1) rec.screens = all.map((x) => ({ screen: x.screen, newsprint: x.newsprint, dark: x.dark, red: Math.round(x.red * 100) / 100, panels: x.panels, faults: x.faults }));
      if (v.judge) for (const x of all) vf.push(...x.faults.map((y) => `Rule 05.1, ${x.screen}: ${y}`));
    }
    // the export, at the view's pixels, with its manifest entry (and one entry for each further row it meets)
    if (v.export && o.export) {
      const ex = v.export;
      const ext = ex.ext || 'png';
      // chat 14: a new export in an older application names its own date stem (ex.date, DD-4's 20261201)
      const file = (ex.date ? `${ex.date}_${ex.name}` : stem(ex.name)) + '.' + ext;
      if (ext === 'png') {
        // DL13b-5: a file another kit drew is copied byte for byte, never captured again
        if (ex.copy_from) fs.copyFileSync(ex.copy_from, path.join(o.exports, file));
        else if (k === 1) fs.copyFileSync(shot, path.join(o.exports, file));
        else {
          const p2 = await browser.newPage({ viewport: { width: W, height: H_ }, deviceScaleFactor: k });
          await p2.goto('file://' + pf, { waitUntil: 'load' });
          await p2.evaluate(() => document.fonts.ready);
          await p2.screenshot({ path: path.join(o.exports, file), clip: { x: 0, y: 0, width: W, height: H_ } });
          await p2.close();
        }
      }
      for (const plat of [ex.platform, ...(ex.also || [])]) {
        manifest.files.push({ file, spec: spec.id, platform: plat, format: ext, theme: v.theme || 'light', size: `${PW.toLocaleString('en-US')} by ${PH_.toLocaleString('en-US')} px`,
          view: v.key, ...(ex.alt_short ? { alt: v.alt, alt_short: ex.alt_short } : {}), ...(k !== 1 ? { device_scale: +k.toFixed(4) } : {}), ...(ex.expect || !plat ? { expect: ex.expect || { width: PW, height: PH_ } } : {}), ...(ex.note ? { note: ex.note } : {}) });
      }
      rec.png = file;
    }
    facts.views.push(rec);
    faults.push(...vf.map((x) => `${v.key}: ${x}`));
    if (v.frame === false) { console.log(`  ${spec.id} ${v.key}: ${W} by ${H_} px${k !== 1 ? ` at ${+k.toFixed(4)} (${PW} by ${PH_})` : ''}, no frame; ${rec.png || ''}; ${vf.length} fault(s)`); continue; }
    // the guide's frame: each identity master by <use> of one symbol (step 4), the overlay in two inks
    const sym = symbolize(uniq_ids(blank || v.html, `${spec.id.toLowerCase()}-${v.key}`));
    Object.assign(symbols, sym.symbols);
    // QC13b-3 (chat 14): each frame's hatch patterns take the view's suffix, id and every url(#…), as uniq_ids() gives the
    // page's own ids, so a plate that places two or three views of one application never repeats a pattern id; the fills
    // stay named inline (W12b-1), and a view placed alone still carries its own pattern
    const hsfx = `${spec.id.toLowerCase()}-${v.key}`;
    // DQ-4 (chat 14): each overlay label becomes a numeral keyed to a live legend the chapter prints under the frame
    const legend = [];
    const layers = key_layers(v.layers || [], { W, H: H_, words: f.words, marks: f.marks, min_draw: v.min_draw || Math.min(W, ROW_MIN), nums, legend, faults: kf, clear_layers: true });
    faults.push(...kf.splice(0).map((x) => `${v.key}: ${x}`));
    const feed = v.feed_w || (v.floor_px ? Math.round(13 * W / v.floor_px) : null);
    // Apply 3b (C1, DR-492): the sign-off is the lockmark's smooth display master and carries no crisp edges, so a frame the
    // guide scales draws it as its export does (BR-1's swap to geometricPrecision is gone with the crisp edges)
    const fhtml = frame_marks(sym.html, v);
    const fr = chips_last(twin_lines(overlay_two_inks(frame({ w: W, h: H_, html: fhtml, alt: v.alt, layers, page: { id: spec.id, key: v.key, type: spec.type } })
      .replace(/<rect class="hatch" /g, '<rect class="hatch" style="fill:url(#oa-app-hatch)" ')))
      .replace(/(id="|url\(#)(oa-app-hatch(?:-nc)?)([")])/g, `$1$2-${hsfx}$3`))
      // CR-9 with CD-S12 (chat 14b): the frame's page takes its own ground's surface, so its words, marks and the overlay
      // keep their inks on any stage the guide sets around it
      .replace('<div xmlns="http://www.w3.org/1999/xhtml" class="oa-app-art"', `<div xmlns="http://www.w3.org/1999/xhtml" class="oa-app-art ${v.theme === 'dark' ? 'oa-surface-charcoal' : 'oa-surface-newsprint'}"`)
      // DQ-4: the overlay's numerals are keys to the chapter's legend; the guide check holds a keyed overlay to the floor
      .replace('<g class="oa-surface-newsprint" data-oa-theme="light">', '<g class="oa-surface-newsprint" data-oa-theme="light" data-oa-keyed>')
      // DQ-2 (chat 14): a card made for a phone's feed states the width the feed draws it at, so the guide check reads its
      // words at that width against D2-254's phone floor as well as at the frame's own width
      .replace(` data-w="${W}" data-h="${H_}"`, ` data-w="${W}" data-h="${H_}"${feed ? ` data-feed-w="${feed}"` : ''}`)
      // FE13-17 (Apply 2, register row A1-EC-2): a view whose drawing ends on a dark band names that ground (foot:
      // 'charcoal'). The guide scales a frame to a height that is seldom a whole pixel, and the frame's Newsprint ground
      // then shows through the band's last row as a light seam. The frame draws a strip of the band's ground over its last
      // 16 px and 16 px past its foot, and PLATE_CSS cuts the strip at the frame's own edge, which sits on a whole pixel
      .replace(/<\/foreignObject>(?![\s\S]*<\/foreignObject>)/, (m) => (v.foot ? `${m}<rect class="oa-app-foot" x="-4" y="${H_ - 16}" width="${W + 8}" height="32" style="fill:var(--oa-color-surface-${v.foot})"/>` : m));
    frames.push(fr);
    const r5 = rec.rule_05_1 || {};
    views.push({ key: v.key, w: W, h: H_, theme: v.theme || 'light', alt: v.alt, html: fr, ...(legend.length ? { legend } : {}), ...(lines ? { lines: [...lines] } : {}),
      ...(rec.screens ? { screens: rec.screens.map(({ faults, ...x }) => x) } : rec.rule_05_1 ? { screens: [{ screen: r5.screen, newsprint: r5.newsprint, dark: r5.dark, red: r5.red, panels: r5.panels }] } : {}) });
    console.log(`  ${spec.id} ${v.key}: ${W} by ${H_} px${k !== 1 ? ` at ${+k.toFixed(4)} (${PW} by ${PH_})` : ''}; words ${rec.sizes.length ? `${rec.sizes[0]} to ${rec.sizes[rec.sizes.length - 1]} px` : 'none'}; `
      + `Newsprint ${r5.newsprint}, dark ${r5.dark}, red ${r5.red}, ${r5.panels} panel(s)${r5.faults && r5.faults.length && !v.judge ? ' (not judged here)' : ''}`
      + `${rec.screens ? '; ' + rec.screens.slice(1).map((x) => `${x.screen}: Newsprint ${x.newsprint}, red ${x.red}${x.faults.length ? ' (' + x.faults.join('; ') + ')' : ''}`).join('; ') : ''}; ${rec.png ? rec.png + '; ' : ''}${lines ? `${lines.length} legend line(s) for ${notes.length} note(s), the frame without them; ` : ''}${vf.length} fault(s)`);
  }
  // DD2-NF2: a master drawn by another plate on the page takes that plate's own string for its symbol, where the two differ
  // only in how an empty SVG element is closed (the browser writes <path></path>, lib.mark() <path/>), so the page carries
  // one drawing under each id and the guide hook sees no two
  const canon = {};
  if (o.plates && fs.existsSync(o.plates)) for (const f of fs.readdirSync(o.plates).filter((x) => /^a\d+\.json$/.test(x) && x !== `${spec.id.toLowerCase()}.json`).sort()) {
    // read with fs.promises, which the kit's read record (lib.track) does not count: another plate is no input of this one
    try { for (const [k, v] of Object.entries(JSON.parse(await fs.promises.readFile(path.join(o.plates, f), 'utf8')).symbols || {})) if (!canon[k]) canon[k] = v; } catch (e) { /* a plate being written */ }
  }
  for (const [k, v] of Object.entries(symbols)) if (canon[k] && canon[k] !== v && self_close(canon[k]) === self_close(v)) symbols[k] = canon[k];
  facts.faults = faults;
  const sprite = identity_sprite(symbols);
  return {
    faults, kit_css: r.kit_css || '', sprite,
    plates: [{ id: spec.id, html: plate({ id: spec.id.toLowerCase(), head: r.plate.head || spec.id, line: r.plate.line, css: r.css, frames, switch_words: r.switch_words }) }],
    guide: { type: spec.type, css: r.css + (r.kit_css && r.place_kit_css ? r.kit_css : ''), views, words_from: r.words_from, symbols, switch_words: r.switch_words,
      ...(r.words_records ? { words_records: r.words_records } : {}) },
  };
}

// A platform's own part in a frame: a plain box with a 1 px hairline edge and its name in words, in the caption style and
// the secondary ink (DD-1 section 0); data-kit-label keeps its words out of the checks that hold our own words
export function part_box(words, { cls = '', style = '', ground = 'newsprint' } = {}) {
  return `<div class="kf-part kf-part--${ground}${cls ? ' ' + cls : ''}" data-kit-label="platform"${style ? ` style="${style}"` : ''}><span>${esc(words)}</span></div>`;
}
// The studio's estimate, a tag beside the part it names
export function est_tag(words, { style = '', ground = 'newsprint' } = {}) {
  return `<p class="kf-est kf-est--${ground}" data-kit-label="estimate"${style ? ` style="${style}"` : ''}>${esc(words)}</p>`;
}
export const KF_CSS = `
.kf-part{box-sizing:border-box;display:flex;align-items:center;justify-content:center;padding:4px 8px;border:1px solid var(--oa-color-border-hairline-on-newsprint);font:var(--oa-type-caption-font-weight) 13px/1.3 var(--oa-type-caption-font-family);color:var(--oa-color-text-secondary-on-newsprint);text-align:center;overflow:hidden}
.kf-part--white{border-color:var(--oa-color-border-hairline-on-white);color:var(--oa-color-text-secondary-on-white)}
.kf-part--charcoal{border-color:var(--oa-color-border-hairline-on-charcoal);color:var(--oa-color-text-secondary-on-charcoal)}
.kf-est{margin:0;font:var(--oa-type-caption-font-weight) 13px/1.3 var(--oa-type-caption-font-family);font-style:italic;color:var(--oa-color-text-secondary-on-newsprint)}
.kf-est--white{color:var(--oa-color-text-secondary-on-white)}
.kf-est--charcoal{color:var(--oa-color-text-secondary-on-charcoal)}
`;
