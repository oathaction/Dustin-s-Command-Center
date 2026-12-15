// DV, Apply 3: one spec drawn by the chart kit's K.draw at a width on a ground, its SVG written to a file, to read a
// drawing's marks and lines before a spec or a form lands. No browser.
//   node work/build/scripts/apply/apply3_dv_draw_one.mjs <project root> <id> <px> <newsprint|charcoal> <out.svg>
import path from 'node:path'; import fs from 'node:fs';
const [root, id, px, ground, out] = process.argv.slice(2);
const CK = path.join(root, 'work/build/chart-kit'); const m = await import(path.join(CK, 'oa-chart.mjs')); const K = m.load_kit();
const sp = path.join(CK, 'specs', `${id}.json`); const spec = JSON.parse(fs.readFileSync(sp, 'utf8'));
const run = m.run_spec(spec, { grounds: ['newsprint', 'charcoal'], widths: [1440, 390], spec_path: sp, sweep: false, no_narrow: true });
const d = K.draw(spec, run.rows, { width: +px, ground, tokens: m.TOK[ground], extra: m.extra_rows({ datasets: run.datasets }) });
fs.writeFileSync(out, d.svg); console.log(id, px, ground, 'height', d.height, 'bytes', d.svg.length, 'faults', run.faults.length, 'warnings', (d.warnings || []).length);
