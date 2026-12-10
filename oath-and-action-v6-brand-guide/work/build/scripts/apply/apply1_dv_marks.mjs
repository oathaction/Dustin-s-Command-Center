// DV, Apply 1: draw a "before" and an "after" copy of a spec with the chart kit (read only) at every whole width the kit
// checks, and say whether any mark moved. Modeled on work/build/chart-kit/tools/kit_snapshot.mjs.
//   node dv_marks.mjs <kit folder> <before.json> <after.json> [--json OUT]
import fs from 'fs';
import path from 'path';
import { createRequire } from 'module';
const require = createRequire(import.meta.url);
const [KIT, BEFORE, AFTER] = process.argv.slice(2);
const jsonOut = process.argv.includes('--json') ? process.argv[process.argv.indexOf('--json') + 1] : null;
const main = await import(path.join(KIT, 'oa-chart.mjs'));
const C = require(path.join(KIT, 'checks.js'));
const K = globalThis.OAChart;
const load = (f) => JSON.parse(fs.readFileSync(f, 'utf8'));
const A = load(BEFORE), B = load(AFTER);
const drawAll = (spec) => {
  const chk = C.check_spec(K, spec, {});
  const rows = chk.rows, extra = main.extra_rows(chk);
  const [lo, hi] = main.sweep_range(spec);
  const out = {};
  for (let w = lo; w <= hi; w++) {
    const d = K.draw(spec, JSON.parse(JSON.stringify(rows)), { width: w, ground: 'newsprint', tokens: main.TOK.newsprint, extra: JSON.parse(JSON.stringify(extra)) });
    out[w] = d;
  }
  return { out, lo, hi, faults: chk.faults || [] };
};
const r1 = (v) => Math.round(v * 10) / 10;
const geom = (m) => [m.kind || '', r1(m.x), r1(m.y), r1(m.w), r1(m.h)];
const a = drawAll(A), b = drawAll(B);
const res = { id: A.id, lo: a.lo, hi: a.hi, same: [], dy: {}, moved: [], count: [], height: {}, textsChanged: {} };
const span = (ws) => { const o = []; let s = null, p = null; ws.forEach((w) => { if (s === null) { s = p = w; } else if (w === p + 1) p = w; else { o.push(s === p ? '' + s : s + ' to ' + p); s = p = w; } }); if (s !== null) o.push(s === p ? '' + s : s + ' to ' + p); return o.join(', '); };
for (let w = a.lo; w <= a.hi; w++) {
  const da = a.out[w], db = b.out[w];
  if (da.height !== db.height) res.height[w] = [da.height, db.height];
  if (da.marks.length !== db.marks.length) { res.count.push(w); continue; }
  let dys = new Set(), moved = false;
  for (let i = 0; i < da.marks.length; i++) {
    const ga = geom(da.marks[i]), gb = geom(db.marks[i]);
    if (ga[0] !== gb[0] || ga[1] !== gb[1] || ga[3] !== gb[3] || ga[4] !== gb[4]) { moved = true; break; }
    dys.add(r1(gb[2] - ga[2]));
  }
  if (moved || dys.size > 1) { res.moved.push(w); continue; }
  const dy = dys.size ? [...dys][0] : 0;
  if (dy === 0) res.same.push(w); else (res.dy[dy] = res.dy[dy] || []).push(w);
  // the non-mark ink (axes, gridlines, key swatches): does it keep its place against the marks?
}
const texts = (d) => d.texts.map((t) => t.words);
const say = [];
say.push(`${A.id}: widths ${a.lo} to ${a.hi} px, ${a.hi - a.lo + 1} drawings each`);
say.push(`  marks in the same place: ${res.same.length} widths${res.same.length ? ' (' + span(res.same) + ')' : ''}`);
Object.keys(res.dy).forEach((k) => say.push(`  every mark moved down by ${k} px together, none sideways, no size changed: ${res.dy[k].length} widths (${span(res.dy[k])})`));
say.push(`  marks moved against each other or sideways: ${res.moved.length} widths${res.moved.length ? ' (' + span(res.moved) + ')' : ''}`);
if (res.count.length) say.push(`  mark count differs: ${res.count.length} widths (${span(res.count)})`);
const hs = Object.keys(res.height).map(Number);
say.push(`  drawing height differs at ${hs.length} widths${hs.length ? ': ' + [720, 869, 656, 558, 358, 326, 296, 256].filter((w) => res.height[w]).map((w) => `${w}: ${res.height[w][0]} to ${res.height[w][1]}`).join('; ') : ''}`);
// words on the drawing that changed, at the widest and at 358
for (const w of [a.hi, 358]) {
  const ta = texts(a.out[w]), tb = texts(b.out[w]);
  const gone = ta.filter((x) => !tb.includes(x)), came = tb.filter((x) => !ta.includes(x));
  say.push(`  words on the drawing at ${w} px: left ${JSON.stringify(gone)}; arrived ${JSON.stringify(came)}`);
}
// guard faults on the after copy
const gf = {};
for (let w = b.lo; w <= b.hi; w++) { const g = b.out[w].guard; const list = (g && (g.faults || g)) || []; (Array.isArray(list) ? list : []).forEach((f) => { const k = typeof f === 'string' ? f : JSON.stringify(f); (gf[k] = gf[k] || []).push(w); }); }
Object.keys(gf).forEach((k) => say.push(`  guard on the after copy: ${k.slice(0, 200)} (${span(gf[k])})`));
console.log(say.join('\n'));
if (jsonOut) fs.writeFileSync(jsonOut, JSON.stringify(res, null, 1));
