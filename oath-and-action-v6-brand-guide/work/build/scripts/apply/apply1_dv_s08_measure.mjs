// DV, Apply 1: measure S08's label column with today's key words and with B17's (read only).
import fs from 'fs'; import path from 'path'; import { createRequire } from 'module';
const require = createRequire(import.meta.url);
const [KIT, A, B] = process.argv.slice(2);
const main = await import(path.join(KIT, 'oa-chart.mjs'));
const C = require(path.join(KIT, 'checks.js')); const K = globalThis.OAChart;
for (const f of [A, B]) {
  const spec = JSON.parse(fs.readFileSync(f, 'utf8')); const chk = C.check_spec(K, spec, {});
  for (const w of [869, 720, 656, 558, 480]) {
    const d = K.draw(spec, JSON.parse(JSON.stringify(chk.rows)), { width: w, ground: 'newsprint', tokens: main.TOK.newsprint, extra: main.extra_rows(chk) });
    const xs = d.marks.filter((m) => m.kind === 'unit').map((m) => m.x);
    const lab = d.texts.filter((t) => /voters$|atlas$/.test(t.words) && t.role === 'label');
    const lines = [...d.svg.matchAll(/<line x1="([\d.]+)" y1="([\d.]+)" x2="([\d.]+)"/g)].map((m) => +m[1]);
    console.log(path.basename(path.dirname(f)), w, 'height', d.height, 'first square x', Math.min(...xs).toFixed(1), 'rule starts x', Math.min(...lines.filter((x) => x > 0)), 'labels', lab.map((t) => `${t.words}: ${t.w.toFixed(1)} px wide at ${t.size} px`).join(' | '), 'squares', xs.length);
  }
}
