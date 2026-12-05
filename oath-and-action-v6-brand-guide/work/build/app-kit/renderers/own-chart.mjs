// A producer's own chart (PR-3's print and slide half, chat 15c, DR-418): the chart kit's drawing of a spec that sits in a
// producer's content file's folder (an id such as S191, its file s191.json), its dataset and sidecar read from that folder
// before work/build/data/, drawn, checked and given its source line and block as kit-frame.mjs's chart_still draws the
// guide's own. Loaded by print-piece.mjs and slide-deck.mjs for a content file from A90 to A99; the guide's own pieces never
// reach it. (report-page.mjs keeps its own route for a research brief, chat 15b's own_chart.)
import fs from 'fs';
import path from 'path';
import { createRequire } from 'module';
import { ROOT } from '../lib.mjs';

const require = createRequire(import.meta.url);
const CK = path.join(ROOT, 'work/build/chart-kit');
let KIT = null;
async function kit() {
  if (!KIT) {
    const m = await import(path.join(CK, 'oa-chart.mjs'));
    KIT = { m, K: m.load_kit(), C: require(path.join(CK, 'checks.js')) };
  }
  return KIT;
}
const RUNS = {};
function run(m, sp_path, data_dir) {
  if (!RUNS[sp_path]) {
    const spec = JSON.parse(fs.readFileSync(sp_path, 'utf8'));
    RUNS[sp_path] = { spec, res: m.run_spec(spec, { grounds: ['newsprint', 'charcoal'], widths: [1440, 390], spec_path: sp_path, sweep: false, no_narrow: true, data_dir }) };
  }
  return RUNS[sp_path];
}

// the drawing at px wide on a ground: { spec, svg, w, h, faults, src, block, css }, chart_still's shape
export async function own_chart_still(sp_path, px, data_dir, ground = 'newsprint') {
  const { m, K, C } = await kit();
  const { spec, res } = run(m, sp_path, data_dir);
  const d = K.draw(spec, res.rows, { width: px, ground, tokens: m.TOK[ground], extra: m.extra_rows({ datasets: res.datasets }) });
  const faults = [...res.faults, ...C.check_drawing(spec, d, m.TOK[ground], `${px} px on ${ground}`)];
  const vb = d.svg.match(/viewBox="0 0 ([\d.]+) ([\d.]+)"/);
  const fig = K.figure(spec, res.rows, { id: `ks-${spec.id.toLowerCase()}`, svg: '<!--ks-->', guide: true });
  const src = (fig.match(/<p class="oac-source"[^>]*>[\s\S]*?<\/p>/) || [null])[0];
  if (!src) faults.push('the chart kit wrote no source line (p.oac-source)');
  const block = (fig.match(/<div class="oac-src">[\s\S]*?<\/div>/) || [null])[0];
  if (!block) faults.push('the chart kit wrote no source block (div.oac-src)');
  return { spec, svg: d.svg, w: vb ? +vb[1] : px, h: vb ? +vb[2] : d.height, faults, src, block, css: m.kit_parts().css };
}

// the chart's own table, as the kit writes it in its figure, for a slide's notes page (slide-deck.mjs's kit_table)
export async function own_table(sp_path, data_dir) {
  const { m, K } = await kit();
  const { spec, res } = run(m, sp_path, data_dir);
  const fig = K.figure(spec, res.rows, { id: `sd-${spec.id.toLowerCase()}`, svg: '<!--x-->', guide: true });
  return (fig.match(/<table[\s\S]*?<\/table>/) || [''])[0];
}
