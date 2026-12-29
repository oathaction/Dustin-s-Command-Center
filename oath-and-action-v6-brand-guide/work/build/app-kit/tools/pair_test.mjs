// The kit's test of B26's helper (Apply 3b, Engineer P; Spec 17b; the accessibility lead's R15). No browser.
//   node work/build/app-kit/tools/pair_test.mjs        exit 1 where a case fails
// It reads: lib.mjs's pair_r(), pair_unwrap() and PAIR_TRACK; the tokens' tracking for the title, section and figure
// styles; kern-after-r.json through kern_table(), which refuses a table read from another font file.
import { PAIR_TRACK, kern_table, pair_cost, pair_held, pair_r, pair_unwrap, plain_words, tokens_css } from '../lib.mjs';

const bad = [];
let n = 0;
const ok = (what, pass, got = '') => { n += 1; if (!pass) bad.push(`${what}${got ? ': ' + got : ''}`); };
const K = kern_table();
const S = (v, ch) => `<span style="letter-spacing:${v}">${ch}</span>`;
const r0 = S('0', 'r');

// the tracking the spans add to is the tokens' own
for (const [st, tr] of Object.entries(PAIR_TRACK)) {
  const m = tokens_css().match(new RegExp(`--oa-type-${st}-letter-spacing:\\s*(-?[\\d.]+)em`));
  ok(`PAIR_TRACK.${st} is the token's letter-spacing`, m && +m[1] === tr, m ? m[1] : 'no token');
}
// the table: the values the spans below rely on
ok('the table holds r then e', K.after_r.e === -0.0283, String(K.after_r.e));
ok('the table holds T then r', K.before_r.T === -0.0566, String(K.before_r.T));
ok('V and r have no pair', K.before_r.V === undefined);

const cases = [
  // [what, markup, style, expected]
  ['an r that a letter follows, no kerning', 'hours', 'title', `hou${r0}s`],
  ['the font\u2019s kerning of r and e on the span', 'record', 'section', `${S('-0.0283em', 'r')}eco${S('-0.0283em', 'r')}d`],
  ['a positive pair, r and t', 'party', 'title', `pa${S('0.0249em', 'r')}ty`],
  ['a doubled r is two spans', 'carry', 'title', `ca${r0}${S('0.0166em', 'r')}y`],
  ['an r at a word\u2019s end stays', 'her for', 'title', 'her for'],
  ['an r before a figure or a mark stays', 'r1 r. r\u2019s r-x', 'title', 'r1 r. r\u2019s r-x'],
  ['a capital R is no r', 'Rr Record', 'title', `Rr Reco${S('-0.0283em', 'r')}d`],
  ['T before r is wrapped with the tracking and its kerning', 'Tracker', 'title', `${S('-0.0866em', 'T')}${S('-0.0205em', 'r')}acker`],
  ['the section style\u2019s tracking on the capital', 'Write', 'section', `${S('-0.0587em', 'W')}${r0}ite`],
  ['V has no pair with r and takes no span', 'Vroom', 'title', `V${S('-0.0283em', 'r')}oom`],
  ['a letter that kerns before the capital holds the word', 'ATrium', 'title', 'ATrium'],
  ['an apostrophe before r takes no span; the r is wrapped', 'we\u2019re', 'title', `we\u2019${S('-0.0283em', 'r')}e`],
  ['a character reference is never cut', 'r&rsquo;s &larr; &rarr;x &hearts; r&amp;d', 'title', 'r&rsquo;s &larr; &rarr;x &hearts; r&amp;d'],
  ['a tag between r and its letter', 'r</b>e r<wbr>e', 'title', 'r</b>e r<wbr>e'],
  ['a soft hyphen after r', 'her\u00adself r&shy;e', 'title', 'her\u00adself r&shy;e'],
  ['an attribute that holds a pair', '<a title="record" href="#rule">hours</a>', 'title', `<a title="record" href="#rule">hou${r0}s</a>`],
  ['a no-break space and a break between words', 'for&nbsp;<br>record', 'section', `for&nbsp;<br>${S('-0.0283em', 'r')}eco${S('-0.0283em', 'r')}d`],
  ['a label\u2019s box inside the line is skipped', 'primary<span class="sd-chip">Illustrative</span> grows', 'title', `p${r0}ima${S('0.0166em', 'r')}y<span class="sd-chip">Illustrative</span> g${S('-0.0283em', 'r')}ows`],
  ['the apostrophe\u2019s span first, then the r', 'cha<span class="rp-apos">\u2019</span>rts', 'section', `cha<span class="rp-apos">\u2019</span>${S('0.0249em', 'r')}ts`],
  ['a style that takes no span', 'record', 'h3', 'record'],
  ['a tracking given as a number', 'hours', -0.03, `hou${r0}s`],
];
for (const [what, src, st, want] of cases) {
  const got = pair_r(src, st);
  ok(what, got === want, got);
  ok(`${what}: the spans out give the source back`, pair_unwrap(got) === src, pair_unwrap(got));
  for (const m of got.matchAll(/<span style="letter-spacing:[^"]*">([^<]*)<\/span>/g)) ok(`${what}: a span holds one letter`, /^\p{L}$/u.test(m[1]), m[1]);
  ok(`${what}: no margin, class, role or !important`, !/margin|!important|role=|aria-/.test(got.replace(src, '')) && !/<span class=/.test(got.replace(/<span class="(?:sd-chip|rp-apos)">/g, '')));
}
ok('the held word is listed', pair_held().includes('ATrium'), JSON.stringify(pair_held()));
ok('the word that costs a kerning is listed', pair_cost().includes('we\u2019re'), JSON.stringify(pair_cost()));
ok('a block\u2019s source words: a label\u2019s box set off, a break as a space', plain_words('Send on <span class="sd-glue">H.99011<span class="sd-chip">Illustrative</span></span> by&nbsp;<br>Monday') === 'Send on H.99011 Illustrative by Monday', plain_words('Send on <span class="sd-glue">H.99011<span class="sd-chip">Illustrative</span></span> by&nbsp;<br>Monday'));
console.log(bad.length ? `pair test: FAIL, ${bad.length} of ${n}\n  ` + bad.join('\n  ') : `pair test: PASS, ${n} checks`);
process.exit(bad.length ? 1 : 0);
