// Print parts (chat 15, Engineer P): what a renderer needs to write the two PDFs of a printed piece (AL15a-8), shared by
// chapter 25's renderers and offered to chapter 24's (Engineer R's report-page.mjs). Not a renderer: oa-app.mjs never
// loads it by a content file's type.
//
//   print_font_css()        the guide's faces as static TrueType @font-face rules (tools/print_fonts.py; CR-11): put it in
//                           the HTML a PDF is printed from, in place of lib.mjs's font_css(), so Chromium embeds each face
//                           as CID TrueType, never Type 3. PNGs and plates keep font_css()'s WOFF2 faces.
//   press_pdf(src, dest, o) the press file (tools/press_pdf.py): src is Chromium's PDF drawn at the media size (trim plus
//                           o.bleed on every side, 9 pt by default); dest is the PDF/X-4 file. o.title (required), o.date
//                           (YYYYMMDD, the export's), o.bleed, o.rich_type_from (pt; the design director's call), o.work.
//                           Returns { ok, report, faults }: the preflight report as JSON and its faults.
//   reading_pdf(file, o)    the reading file's last step (tools/pdf_tags.py --write --ua): the PDF/UA-1 parts Chromium
//                           leaves out. o.title, o.w and o.h in px (trim at 96 px to the inch), o.date (YYYYMMDD),
//                           o.foot_zone (pt: content outside the tags in that band at each page's foot becomes a pagination
//                           artifact, above it a layout artifact), o.actual, o.outline, o.links (pdf_tags.py's flags).
//                           In the HTML Chromium prints, hide the running foot, the folio and decoration with
//                           aria-hidden="true": Chromium leaves them out of the tags, and this step marks them as artifacts.
//                           Returns { ok, report, faults }.
//   share_faults(out)       (chat 15b, DR-416) a second dark panel or red past 5 percent fails a view; Newsprint reported.
//   drop_measures(out)      (chat 15b, PR-9) the checks' measuring attributes out of build_views()'s guide views.
//   heading_words(page)     (chat 15b, AX-6) each heading's own words, lines joined by a space, for reading_pdf's o.outline.
//   verapdf(file)           veraPDF's PDF/UA-1 report (/opt/verapdf/verapdf --flavour ua1): { ok, failed: [{rule, clause,
//                           test, description, count}] }.
import fs from 'fs';
import path from 'path';
import { spawnSync } from 'child_process';
import { ROOT } from '../lib.mjs';

const TOOLS = path.join(ROOT, 'work/build/app-kit/tools');
let FONT_CSS = null;

export function print_font_css() {
  if (FONT_CSS) return FONT_CSS;
  const r = spawnSync('python3', ['-I', path.join(TOOLS, 'print_fonts.py'), '--css'], { encoding: 'utf8', maxBuffer: 64 << 20 });
  if (r.status !== 0) throw new Error('print_fonts.py: ' + (r.stderr || r.stdout).trim().slice(0, 300));
  FONT_CSS = r.stdout;
  return FONT_CSS;
}

function json_of(r, tool) {
  let report = null;
  try { report = JSON.parse(r.stdout); } catch (e) { return { ok: false, report: null, faults: [`${tool} printed no report: ${(r.stderr || r.stdout).trim().slice(0, 300)}`] }; }
  const faults = report.faults || [];
  return { ok: r.status === 0 && !faults.length, report, faults };
}

export function press_pdf(src, dest, o = {}) {
  if (!o.title) throw new Error('press_pdf: a title');
  const args = ['-I', path.join(TOOLS, 'press_pdf.py'), src, dest, '--title', o.title, '--bleed', String(o.bleed ?? 9)];
  if (o.date) args.push('--date', o.date);
  if (o.rich_type_from != null) args.push('--rich-type-from', String(o.rich_type_from));
  if (o.work) args.push('--work', o.work);
  if (o.no_proof) args.push('--no-proof');
  const r = spawnSync('python3', args, { encoding: 'utf8', maxBuffer: 64 << 20 });
  return json_of(r, 'press_pdf.py');
}

export function reading_pdf(file, o = {}) {
  const args = ['-I', path.join(TOOLS, 'pdf_tags.py'), file, o.title, String(o.w), String(o.h), '--write', '--ua', '--foot-zone', String(o.foot_zone ?? 0)];
  if (o.date) args.push('--date', o.date);
  if (o.actual) args.push('--actual', JSON.stringify(o.actual));
  if (o.outline) args.push('--outline', JSON.stringify(o.outline));
  if (o.links) args.push('--links', JSON.stringify(o.links));
  if (o.kern && o.kern.length) args.push('--kern', JSON.stringify(o.kern));   // B26 (R15, item 5): the blocks that hold a kerning span
  if (o.halo !== false) args.push('--halo-paths');   // a chart label's halo copy (Type 3) drawn as paths (CR-11)
  const r = spawnSync('python3', args, { encoding: 'utf8', maxBuffer: 64 << 20 });
  return json_of(r, 'pdf_tags.py');
}

export function verapdf(file) {
  const r = spawnSync('/opt/verapdf/verapdf', ['--flavour', 'ua1', '--format', 'json', file], { encoding: 'utf8', maxBuffer: 64 << 20 });
  let j = null;
  try { j = JSON.parse(r.stdout); } catch (e) { return { ok: false, failed: [], error: (r.stderr || r.stdout).slice(0, 300) }; }
  const failed = [];
  const walk = (x) => {
    if (!x || typeof x !== 'object') return;
    if (Array.isArray(x)) { x.forEach(walk); return; }
    if (x.ruleSummaries) for (const s of x.ruleSummaries) if (s.ruleStatus === 'FAILED' || s.failedChecks > 0) failed.push({ rule: `${s.specification} ${s.clause}-${s.testNumber}`, clause: s.clause, test: s.testNumber, description: s.description, count: s.failedChecks });
    for (const v of Object.values(x)) if (v && typeof v === 'object') walk(v);
  };
  walk(j);
  return { ok: !failed.length, failed };
}

// AX-6 (chat 15b): each heading's words as the page holds them, in their own case, its lines joined by a space and a label
// chip set off by one: Chromium's bookmark joins a heading's lines with nothing ("the primarythat decides") and takes a
// style's capitals. Pass the list to reading_pdf() as o.outline, and pdf_tags.py gives each bookmark whose letters match
// these words as its title (chat 14b's PR-S6 step). Call it on the page Chromium prints the reading file from.
export async function heading_words(page) {
  return page.evaluate(() => [...document.querySelectorAll('h1,h2,h3,h4,h5,h6')].map((h) => {
    const c = h.cloneNode(true);
    c.querySelectorAll('br').forEach((b) => b.replaceWith(' '));
    c.querySelectorAll('[class*="chip"]').forEach((x) => x.replaceWith(' ' + x.textContent + ' '));
    // a mark that stands for a word (the poster's ampersand B, role img, aria-label "and") reads as that word
    c.querySelectorAll('[role="img"][aria-label], img[alt]').forEach((x) => x.replaceWith(x.getAttribute('aria-label') || x.getAttribute('alt') || ''));
    return c.textContent.replace(/\s+/g, ' ').trim();
  }).filter(Boolean));
}

// PR-9 (chat 15b): the measuring attributes the checks read in Chromium (data-bl, data-artifact, data-template) leave each
// guide view's markup once the checks have run; no script or style on the guide's page reads them. Returns the bytes saved.
export function drop_measures(out) {
  let saved = 0;
  for (const v of (out && out.guide && out.guide.views) || []) {
    const before = v.html.length;
    v.html = v.html.replace(/ data-(?:bl|artifact|template)="[^"]*"/g, '');
    saved += before - v.html.length;
    // the second pass (chat 15b): an alt that build_views() completed from the page's own words ("Its words: ...") takes
    // the soft hyphens the text carries for its line breaks; a reader never hears them, so the alt leaves them out
    if (typeof v.alt === 'string') v.alt = v.alt.replace(/\u00ad/g, '');
    v.html = v.html.replace(/\b(aria-label|alt|title)="([^"]*)"/g, (m, a, t) => `${a}="${t.replace(/\u00ad|&shy;/g, '')}"`);
  }
  return saved;
}

// DR-416 (chat 15b): chapter 25's single-sheet pieces are measured and reported as DR-409 treats a text page: a view fails
// only on a second dark panel or on red past 5 percent of it; its Newsprint share is reported and never fails. Reads
// build_views()'s guide views (each view's measured screens) and returns { faults, shares } for the renderer to add.
export function share_faults(out) {
  const faults = [], shares = {};
  for (const v of (out && out.guide && out.guide.views) || []) {
    for (const x of v.screens || []) {
      shares[v.key] = { newsprint: x.newsprint, dark: x.dark, red: x.red, panels: x.panels };
      if (x.panels > 1) faults.push(`${v.key}: ${x.panels} dark panels; a piece holds one at most (DR-416)`);
      if (x.red > 5) faults.push(`${v.key}: red ${x.red} percent, past 5 (DR-416)`);
    }
  }
  return { faults, shares };
}

export const exists = (p) => fs.existsSync(p);
