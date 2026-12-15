// DV, Apply 3: a kit spec drawn at a width exactly as the print renderers draw it (kit-frame.mjs's chart_still), with its
// width, height and faults printed and its SVG saved. Run from the project folder. No browser.
//   node work/build/scripts/apply/apply3_dv_still.mjs <id> <kit px> [out.svg]
import path from 'node:path'; import fs from 'node:fs';
const ROOT = process.cwd();
const { chart_still } = await import(path.join(ROOT, 'work/build/app-kit/renderers/kit-frame.mjs'));
const [id, px, out] = process.argv.slice(2);
const d = await chart_still(id, +px);
console.log(JSON.stringify({ id, px: +px, w: d.w, h: d.h, faults: d.faults, bytes: d.svg.length }));
if (out) fs.writeFileSync(out, d.svg);
