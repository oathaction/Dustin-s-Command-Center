// DV, Apply 3: the proof that a chart kit form edit moved no other chart. Draws every spec in the kit's specs folder (or the
// ids given) as kit-frame.mjs's chart_still does (run_spec, then K.draw), at 15 widths on both grounds, and writes one
// sha256 a drawing, with its byte count and height, to a JSON file. No browser. Run it before the edit and after, then
// compare the two files: a drawing that did not move has the same line in both. The four card forms draw as HTML and
// report an error here, the same one before and after.
//   node work/build/scripts/apply/apply3_dv_draw_all.mjs <project root> <out.json> [ids, comma between]
import path from 'node:path'; import fs from 'node:fs'; import crypto from 'node:crypto';
const [root, out, only] = process.argv.slice(2);
const CK = path.join(root, 'work/build/chart-kit');
const m = await import(path.join(CK, 'oa-chart.mjs'));
const K = m.load_kit();
const WIDTHS = [1440, 869, 720, 657, 656, 641, 558, 510, 390, 358, 338, 329, 326, 296, 256];
const ids = only ? only.split(',') : fs.readdirSync(path.join(CK, 'specs')).filter((f) => /\.json$/.test(f)).map((f) => f.replace(/\.json$/, '')).sort();
const res = {};
for (const id of ids) {
  const sp = path.join(CK, 'specs', `${id}.json`);
  let spec, run;
  try { spec = JSON.parse(fs.readFileSync(sp, 'utf8')); run = m.run_spec(spec, { grounds: ['newsprint', 'charcoal'], widths: [1440, 390], spec_path: sp, sweep: false, no_narrow: true }); }
  catch (e) { res[id] = { error: String(e.message).slice(0, 200) }; continue; }
  const r = { form: spec.form, faults: run.faults.length, draws: {} };
  for (const g of ['newsprint', 'charcoal']) for (const w of WIDTHS) {
    try {
      const d = K.draw(spec, run.rows, { width: w, ground: g, tokens: m.TOK[g], extra: m.extra_rows({ datasets: run.datasets }) });
      r.draws[`${g}@${w}`] = crypto.createHash('sha256').update(d.svg).digest('hex').slice(0, 16) + ':' + d.svg.length + ':' + (d.height || '');
    } catch (e) { r.draws[`${g}@${w}`] = 'ERR ' + String(e.message).slice(0, 80); }
  }
  res[id] = r;
}
fs.writeFileSync(out, JSON.stringify(res, null, 1));
const n = Object.values(res).reduce((a, r) => a + Object.keys(r.draws || {}).length, 0);
console.log(`specs ${ids.length}, drawings ${n}, errors ${Object.values(res).filter((r) => r.error).length}, draw errors ${Object.values(res).reduce((a, r) => a + Object.values(r.draws || {}).filter((x) => /^ERR/.test(x)).length, 0)}`);
