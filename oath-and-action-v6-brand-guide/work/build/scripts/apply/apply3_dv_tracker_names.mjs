// DV, Apply 3 (FE8-15; the design director's Spec 11): the explainer's tracker sets its three two-word step names alike,
// each broken after its first word ("Committee" over "vote", "First" over "chamber", "Second" over "chamber").
// The chart kit's wrap breaks at spaces only and knows no forced break, so nothing in a step's name can hold the break.
// It holds by the width the piece draws S107 at: the step tracker gives each name a sixth of that width less 8 kit px,
// 101.33 at 656 kit px, and "First chamber" is 101.5 wide. At 657 it fits and sets on one line. This check draws S107 as
// the print piece does (kit-frame.mjs's chart_still), reads each step name's lines in the drawing, and exits 1 unless
// every name of two words sets in two lines with its first word alone on the first. Run it whenever a step's name, the
// kit's font measures, the step tracker's form or the piece's width for the tracker changes. No browser.
// The piece's width is print-piece.mjs's TRACK_PX: six pitches of 86 pt, 516 pt, over the print scale of 16.5 / 21 pt a kit
// px, rounded down, which is 656. Give another width to test it.
//   node work/build/scripts/apply/apply3_dv_tracker_names.mjs [kit px, default 656] [spec id, default s107]
import path from 'node:path';
const ROOT = process.cwd();
const px = +(process.argv[2] || Math.floor(6 * 86 / (16.5 / 21))), id = (process.argv[3] || 's107').toLowerCase();
const { chart_still } = await import(path.join(ROOT, 'work/build/app-kit/renderers/kit-frame.mjs'));
const d = await chart_still(id, px);
const names = d.spec.labels.steps.map((s) => s.name);
const un = (s) => s.replace(/&amp;/g, '&').replace(/&#39;|&apos;/g, '’').replace(/ /g, ' ');
const texts = [...d.svg.matchAll(/<text\b[^>]*>([\s\S]*?)<\/text>/g)].map((t) => {
  const spans = [...t[1].matchAll(/<tspan\b[^>]*>([^<]*)<\/tspan>/g)].map((x) => un(x[1]));
  return spans.length ? spans : [un(t[1])];
});
let bad = 0;
console.log(`${id.toUpperCase()} drawn at ${px} kit px: each name's measure is ${(px / names.length - 8).toFixed(2)} kit px`);
for (const name of names) {
  const lines = texts.find((l) => l.join(' ') === name);
  const words = name.split(' ');
  if (!lines) { console.log(`FAULT ${name}: not found in the drawing`); bad++; continue; }
  if (words.length === 1) { console.log(`PASS  ${name}: one word, one line`); continue; }
  const ok = lines.length === 2 && lines[0] === words[0];
  console.log(`${ok ? 'PASS ' : 'FAULT'} ${name}: ${lines.map((l) => `"${l}"`).join(' / ')}`);
  if (!ok) bad++;
}
console.log(bad ? `${bad} faults: the two-word names do not break alike at ${px} kit px` : `the two-word names break alike at ${px} kit px`);
process.exit(bad ? 1 : 0);
