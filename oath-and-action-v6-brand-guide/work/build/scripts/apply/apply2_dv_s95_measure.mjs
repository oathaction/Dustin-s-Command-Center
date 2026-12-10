// DV, Apply 2 (B23, FE5-03 part 2): draw a card spec's crops with the chart kit (read only) and print, for each crop, the
// title's size and lines, the title block's height, the plot's span from the 600 line to the zero line, and the kit's
// faults and warnings. A list of label overrides tries other settings without writing a file.
//   node apply2_dv_s95_measure.mjs <kit folder> <spec.json> ['[{}, {"card_title":[48,40]}]']
// It writes nothing. After apply1_dv_s08_measure.mjs.
import fs from 'fs';
import path from 'path';
import { createRequire } from 'module';
const require = createRequire(import.meta.url);
const [KIT, SPEC, TRIES] = process.argv.slice(2);
if (!KIT || !SPEC) { console.error('usage: node apply2_dv_s95_measure.mjs <kit folder> <spec.json> [\'[{...labels}]\']'); process.exit(2); }
const main = await import(path.join(path.resolve(KIT), 'oa-chart.mjs'));
const C = require(path.join(path.resolve(KIT), 'checks.js'));
const K = globalThis.OAChart;
const base = JSON.parse(fs.readFileSync(SPEC, 'utf8'));
const r1 = (v) => Math.round(v * 10) / 10;
for (const ov of JSON.parse(TRIES || '[{}]')) {
  const spec = JSON.parse(JSON.stringify(base));
  Object.assign(spec.labels, ov);
  const chk = C.check_spec(K, spec, {});
  for (const cr of spec.card.crops) {
    const d = K.draw(spec, JSON.parse(JSON.stringify(chk.rows)), { width: cr[0], crop: cr, ground: 'newsprint', tokens: main.TOK.newsprint, extra: main.extra_rows(chk) });
    const word = (w) => d.texts.find((x) => x.words === w);
    const T = d.texts.find((x) => x.words === K.typeset(spec, spec.title)) || d.texts.find((x) => x.role === 'label' && x.size >= 40 && x.h > x.size);
    const lh = Math.round(T.size * 1.12), lines = Math.round((T.h - T.size) / lh) + 1;
    const y600 = word('600'), y0 = word('0');
    const faults = C.check_drawing(spec, d, main.TOK.newsprint, cr.join(' by '));
    console.log(`${JSON.stringify(ov)} ${cr.join(' by ')}: title ${T.size} px on ${lines} lines, block ${Math.round(T.bottom - T.top)} px (y ${Math.round(T.top)} to ${Math.round(T.bottom)}); `
      + (y600 && y0 ? `plot ${r1(y0.y - y600.y)} px from the 600 line to the zero line; ` : '')
      + `${d.warnings.length} warning(s), ${faults.length} fault(s)${d.warnings.concat(faults).length ? ': ' + d.warnings.concat(faults).join(' | ') : ''}`);
  }
}
