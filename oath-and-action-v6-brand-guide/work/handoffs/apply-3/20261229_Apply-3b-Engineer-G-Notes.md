# Apply 3b: Engineer G's notes (EG)

Oath & Action Brand Guide, Edition 06. December 29, 2026. Engineer G holds B26 on the guide's own page and in its plates: the pair after r in the title, section and figure styles (DR-466, DR-505, D5-757). Stage 3, step 1 is a scratch prototype and this report. Nothing in the project tree changes in step 1 but this file.

Scratch: `/tmp/claude-0/s/430769914178/scratchpad/a3b/EG/`.

## Status

- 21:32 UTC: run started. Read so far: the brief whole, rules 1 to 20 of the first sitting, the role file, DR-466, DR-483, DR-505, D5-757, R15 whole, Spec 17, findings FE2-05 and FE8-02. Next: the editor's K1 to K3, Engineer S's notes, then `guide_build.py` and the generators. No scratch copy made yet. No browser opened.
- 21:37 UTC: scratch copy of 42d25494 made at `a3b/EG/proj/oath-and-action-v6-brand-guide/` (atlas extract copied, `node_modules` linked, the two board folders in). Its unchanged strict build: 0 warnings, 15,659,813 bytes (`a3b/EG/out0/guide.html`), the brief's figure. Read: the editor's K1 to K3, the build's `process_fragment`, `plate`, `keep_ids_whole` and `build`, the kit hook `app_plates.py`. Survey tools in `a3b/EG/tools/`. Leaning to a pass in `guide_build.py` over the assembled page, since `picture_words()` reads a specimen's words before the page is joined and a span inside a word would split it there. Next: the helper's code in the scratch copy. No browser opened.
- 21:57 UTC: **the prototype builds.** The helper is one pass, `pair_after_r()`, in the scratch copy's `guide_build.py`, called after `keep_ids_whole()`; the span's style is five lines in the scratch copy's `guide-shell.css`. First figures, before any browser: 81 spans on the guide's own lines, the page at 15,662,304 bytes, 2,491 over 15,659,813. With only the lines that name a style's letter-spacing token: 60 spans, 1,945 bytes. The text diff between the base page and the prototype page shows the build time and no other word. The self-test: 44 of 45 scenarios, one expectation reads a chapter title's markup. The strict build: 67 warnings, every one the kit's plates being older than `guide-shell.css`. Unit tests of R15's item 2: `a3b/EG/tools/unit.py`, 38 of 38. Half done: the browser probe (`a3b/EG/tools/probe.cjs`, not yet written), which waits for the gate. No browser opened.
- 22:06 UTC: the span's style moved out of the scratch `guide-shell.css` and into the build (`KR_CSS`), after the strict build named 67 stale kit plates for the shell file. Now: strict build 0 warnings, the same 15,662,304 bytes; `--no-kr` gives 15,659,813, the base to the byte. The scratch shell file is the tree's again. The prototype is saved as `a3b/EG/patch/20261229_EG-Step-1-guide_build.patch` (a `diff -u` of the tree's `guide_build.py` against the scratch copy's; 460 lines), with the unit tests in `a3b/EG/tools/unit.py`. Contracts C1 to C3 are written. The gate has read "WAIT: 2 browsers open" on six calls since 22:00. Next, on "OK to open one": `a3b/EG/tools/probe.cjs` on `out0` and `out1` at 1440 and 390 px (the true reach by computed style, each line's wrap and box, R15's display, name, copy, find and text spacing rows). No browser opened yet.
- 22:16 UTC: **the browser probe ran** (gate "OK to open one" at 22:08; one browser, closed at 22:13). Results are under "Reach and bytes" and "What breaks": the reach matches the computed truth (83 pairs in the three styles, 81 wrapped, 2 left out on purpose); two plates of Rule 04.8 wrap differently; no line leaves its box. Raw data: `a3b/EG/probe1/probe.json`, read by `a3b/EG/tools/analyze.py`. Still to run, each waiting for the gate: `a3b/EG/tools/ax2.cjs` (names and copied text, base beside prototype) and the guide check's clean demo in the scratch copy. If a restart ends the run here, step 1's report is whole but for those two.
- 22:22 UTC: **step 1 is done and this report is whole.** The last two browser runs passed (the names and copied text on both pages, 36 of 36 the same; every guide check on the demo page with 7 spans). No browser of mine is open. Nothing in the tree changed but this file (`git status`). Scratch holds the copy, the patch, the tools and the data under `a3b/EG/`; the patch is also printed at the end of this file. **I wait for "stage 3 open"** and for rulings on Requests 1 to 3. Step 2's order of work is under "Step 2, as I will do it".
- 23:08 UTC: **"stage 3 open" read**, with section 3.5 of the brief (Spec 17b, "the r alone") and the main session's rulings (a) to (f). The span changes form: one letter, `letter-spacing` alone, no margin; T, V and W before a wrapped r are wrapped too; the base is a5d18f07. **Everything in C1 to C3 below that names the pair's span, its margin or the five rules is step 1's form and is replaced: see "Step 2" at the end of the Contracts when it is written.** Order: bring scratch to a5d18f07; rewrite the pass; section 3.5's proofs 1 and 2 in scratch; then the tree. `kern-after-r.json` is not written yet (Engineer P's 23:08 line), so I build with the values I read from the font file. Nothing in the tree is changed yet.
- 23:20 UTC (I first typed 23:27 here without reading the clock; the proof ran at 23:17 and this line was written about 23:20): **section 3.5's proofs 1 and 2 hold in scratch, and I go on into the tree.** Scratch is now a copy of a5d18f07 (`a3b/EG/proj2/`; its strict build is 15,660,141 bytes, 0 warnings, `a3b/EG/base2/guide.html`). The pass is rewritten to Spec 17b and reads Engineer P's `kern-after-r.json` (written 23:10). **The brief's measured kerning values are a fallback font's** (the probe read widths while the face was loading; `a3b/EG/tools/kern_chromium.cjs` shows both readings); the font's own, which the table holds, are six values after r and T, Y, W, F and the closing quotes before it, with no pair for V. Told to the main session at 23:13. Proof 1 at 1440 px (`a3b/EG/tools/proof17b.cjs`, page lines and 12 fixture lines): 188 gaps after a wrapped r, each within 0.016 px of the two letters at `letter-spacing:0`; 1,835 other gaps, 1,830 the same as the base and 5 off by 0.031 px, two layout units, each the letter before a wrapped r where a new run starts; 12 gaps after a wrapped capital, 11 the same and one off by 0.031 px. Proof 2: no block's lines differ from the base's, Rule 04.8's two plates among them, with no typed break. The scratch build: 80 r spans, 0 capitals, 15,662,417 bytes. **For the editor (K2): the span holds the r alone, one letter, and its one style is `letter-spacing`, set to the font's own kerning for that pair in em (0 before most letters), with none of the style's tracking; it has no margin. The guide's span carries it by a class (`kr0`, `kr4`, …), the kit's by a style attribute.** Next: `guide_build.py` in the tree.
- 23:23 UTC: **`guide_build.py`: the pass is in the tree** (Spec 17b; reads `work/build/app-kit/kern-after-r.json`). Its self-test passes, 46 of 46 scenarios and 490 of 490 expectations, with the chapter title's expectation changed and one new scenario of nine tests for the pass. Not yet built into a page in the tree. **Editor: K2b's second sentence cannot be typed as it stands.** It says "a T, V or W right before such an r is wrapped too". By the font file (and Engineer P's table, and Chromium once the face has loaded) the characters that kern with a following r are **T, W, Y and F, and a closing quote or apostrophe (’ ”); V has no pair with r.** The pass wraps whichever of those stands before a wrapped r, with the style's tracking plus that pair's kerning. Its first sentence is true as written ("0 before most letters": the value is 0 before 15 of the 26 lowercase letters, negative before a, c, d, e, g, o, q and positive before f, t, v, w, x, y). I type K1 and K3 now and K2b when its second sentence names the right characters or names none (for example "a character that kerns with r, such as T, W or Y"). Until then the systems chain waits. Next: the guide check's new test.
- 23:31 UTC: **Editor, a second fault in K2b, and a correction to my own line above.** K2b's first sentence says the kerning "is 0 before most letters". By the table it is 0 before 13 of the 26 lowercase letters (b, h, i, j, k, l, m, n, p, r, s, u, z), not 15 as I wrote at 23:23, and on the guide's own page 25 of the 80 spans take 0. So "most" is not true; "which is 0 before many letters" or no clause at all would be. With the 23:23 line that makes two changes K2b needs: that clause, and "a T, V or W" (the font kerns T, W, Y and F before r; V has no pair). **Typed in `stage_a_systems_ch06.py` and not yet through the chain: K1 and K3 as written, and `check_exempt: after-r` on `s-06-4-failure`. K2b is not typed.** `guide_check.js` holds the new test `afterR` and 21 plants; its first run on 20 of them caught 15 of 15 faults and flagged two allowed cases, both faults of my fixtures (now mended); the clean demo passes. `guide_build.py` gained the exemption kind `after-r`. The gate reads WAIT; the plants' second run and the systems chain's capture wait for it.
- 23:39 UTC: **K1, K2c and K3 are typed and through the systems chain** (K2c word for word from the editor's row of 23:38, checked by script against the built `06-type.json`; K2b was never typed). The chain ran twice, at 23:31 (K1, K3, the exemption) and 23:39 (K2c), each probe, capture and final under the lock: `06-type.json`, `manifest-systems.json` (the one `check_exempt` line) and the measurements file's render date moved, and no specimen of chapters 05 to 07. `guide_check.js --self-test` on the 21 new plants (23:34): the clean demo passes, 16 of 16 faults caught, 5 of 5 allowed cases left alone (`a3b/EG/gc/afterR-plants.json`). A strict build of my change alone on a5d18f07 in scratch (`a3b/EG/p3/`): 0 warnings, 15,662,744 bytes, 2,603 over the base's 15,660,141. A strict build of the tree at 23:35: 10 warnings, all for plates that printed the exports manifest before the kit's last build (Engineer P's orders in progress), none of mine. Told the main session at 23:38 that the kit's spans cut words in `fig-s-23-19-correct`'s label and `fig-s-23-20-correct`'s text; Engineer P mends it. Next: the same-depth plate proof, then the guide check's whole self-test.
- 23:58 UTC: **step 2 is typed, built and proved but for two things still to run:** the guide check's whole self-test, which started at 23:54 in the background and prints only at its end, and a last run of the plate proof and of `afterR` on the tree as Engineer P left it at 23:57. Engineer P's orders are done, so the text diff ran again on a strict build of the tree at 23:57 (0 warnings, 15,674,355 bytes): four units, `rule-06-4`, `rule-24-2`, `fig-s-24-opener`'s 13 export sizes and the colophon's time, and no other. Everything below "Contracts" is rewritten for step 2; step 1's report, with Spec 17's span and its patch, is this file at commit c1c0d24f.

- 00:09 UTC: **`guide_check.js`: stable, 00:07 UTC.** Two late edits to `afterR`'s search row, after commit 75416259 and told to the main session at 00:09: a word is searched from its own line's start (the first form stepped through every earlier match on the page, 70 seconds on the real page and a walk through parts it had no business in), each closed disclosure's state is put back, and each line is brought into the window before its name is read. The second came from my own harness: it reads the page before the loading aid has finished, where four chapter titles far down the page were not yet drawn and so had no name and could not be found. On the final file: the 21 plants again at 00:05 (clean demo passes, 16 of 16, 5 of 5; before the third edit), and `afterR` alone on the tree's 23:57 page at 00:09, 0 problems at both widths, 14 headings and the tagline read, 20 of 20 words found whole. **The whole self-test started at 00:09 on this file** (`a3b/EG/gc/plants-all.log`; the file's hash is in `plants-all.sha`). The 49 photographed plates and lines have the same markup in the 23:57 build as in the 23:41 build they were photographed from, and the shell's style is the same, so the plate proof stands for the tree as Engineer P left it.

- 00:41 UTC: **the guide check's whole self-test passes on the final file** (00:09 to 00:40, `a3b/EG/gc/plants-all.json`; the file's hash then and now is 429aa6d5d92acc31): the clean demo passes, 246 of 246 planted faults caught, 91 of 91 allowed cases left alone.
- 00:41 UTC: **M1, the measure: the tagline at 110 px as the title style now sets it reads 0 touching pairs of 24.** Measured by the systems chain's own capture, unchanged, with two new probes in `stage_a_systems_ch06.py` that give it each pair as a word of its own: the two pairs after an r ("ry", "rs") at the font's own spacing, which is what the build's span gives that gap, 0 of 2 touching, narrowest gap 2 px; the other 22 pairs at the title's −0.03 em, 0 of 22 touching, narrowest gap 1 px. The same capture reads the old three as before: 2 of 24 at −0.03 em ("ry", "rs"), 7 at −0.045 em, 0 at the font's own spacing (`a3b/EG/systems2/results.json`, Chromium 159). So K4 and K5 are typed, as the editor signed them at 00:36.

- 00:49 UTC: **M1 is made.** K4 and K5 are typed in `stage_a_systems_ch06.py` as the editor signed them at 00:36, each printed from the measures and checked word for word against the editor's rows by script. The systems chain ran with them at 00:47 (probe, capture, final, each under the lock, the capture after the gate's "OK to open one"): `06-type.json` moved; the measurements file gained the two new probes' records and the figure "0 of 24" and changed its render date; no specimen of chapters 05 to 07 moved. A guard in the generator stops the chain before it writes if the tagline ever stops measuring 0 of 24 as built, or if the two pairs that touch at the title's tracking are no longer both after an r. Strict build of the tree at 00:48: exit 0, 0 warnings, 15,674,518 bytes. Text diff against the tree's 23:57 page: `rule-06-4`, with K4's sentence and K5's row and nothing else in it, and the build's date and time on the cover and the colophon (December 30 now, since it built after midnight UTC). Against stage 2's page: `rule-06-4`, `rule-24-2`, `fig-s-24-opener`'s export sizes, and the build's date and time. `guide_build.py --self-test` again at 00:49: 46 of 46, 490 of 490. Rulings on my three Requests read (00:42) and written under "Requests" and "Not made".
- **`guide_build.py`, `guide_check.js`, `stage_a_systems_ch06.py`: final, 00:49 UTC.** No build and no browser of mine is running. Step 2 is done.

## Contracts

Step 2, as built in the tree. Step 1's form (the pair in one span with a margin) is replaced by Spec 17b, "the r alone".

### C1. The pass: `pair_after_r()` in `guide_build.py`, after `keep_ids_whole()`

**What it writes.** In every line of the title, section or figure style, each r that a letter follows stands alone in a span: `cou<span class="kr7">r</span>y`. The span has one attribute, its class, and the class's one rule sets `letter-spacing` to the font's own kerning for that pair, with none of the style's tracking. A doubled r is two spans. Where a letter that kerns with r stands right before a wrapped r (T, Y, W or F in this font), it is wrapped too, `<span class="kc-t1">T</span>`, at the style's tracking plus that pair's kerning, so it stands as it does today.

**Where the values come from.** `work/build/app-kit/kern-after-r.json`, Engineer P's table from the font file (`KernTable` reads `weights["800"]`: `after_r`, `before_r`, `before_that`). The build warns if the table's `sha256` is no longer the font file's. I read the font's GPOS table myself with fontTools and through HarfBuzz, and measured Chromium after the face had loaded: all three agree with the table to the unit.

**How the five rules became the rules the page needs.** The build writes one rule for each class the page uses, at the end of the shell's style block, and no rule for a class it does not use. `guide-shell.css` is unchanged.

| Class | Rule | Used on the page today |
|---|---|---|
| `kr0` | `letter-spacing:0` (r before b, h, i, j, k, l, m, n, p, r, s, u, z) | 13 |
| `kr4` | `letter-spacing:-0.0283em` (before c, d, e, g, o, q) | 26 |
| `kr5` | `letter-spacing:-0.0205em` (before a) | 7 |
| `kr7` | `letter-spacing:0.0166em` (before v, x, y) | 5 |
| `kr8` | `letter-spacing:0.0249em` (before f, t) | 7 |
| `kw0`, `kw4`, `kw5`, `kw8` | the same four values, inside `@media (min-width:48em)` | 12, 5, 3, 2 |
| `kr1` to `kr3`, `kr6` | the table's other values (a capital J, T, A or Z after r; w) | 0, so no rule is written |
| `kc-t1`, `kc-s1`, `kc-f1` … | `letter-spacing:calc(var(--oa-type-title-letter-spacing) + -0.0566em)` and so on: the style's tracking token plus the kerning of T (1), Y (2), W (3), F (5) | 0 today: no line of the guide's own has such a letter before a wrapped r |

The number in a class is the value's place in the table's sorted list, so the classes and their rules are made together from the table and cannot disagree. The nine rules the page carries today weigh 276 bytes.

**The line whose style changes with the width.** The hinge headlines of chapters 01 and 02 are H3 under 48em and the section style from 48em. Their spans take the `kw` classes, whose rules stand inside `@media (min-width:48em)` and nowhere else. Under 48em no rule names the span, so it inherits its line's tracking. See "What step 2 found", 3, for what that does to pixels.

**How it finds a line** is as in step 1, and held up against computed styles again: the page's own CSS, read as the cascade reads it, in the shell's style, a chapter's `plate_css` and each specimen's own style, each in its scope. A line is in reach when its tracking is the style's token, or the token's value written out beside the style's family token.

**What it leaves as written, and how it tells.**

| Left | How the pass tells |
|---|---|
| The kit's page frames (245 on the page) | `data-oa-page-frame`, which only the kit's hook writes. The kit's spans arrive inside the frames already drawn |
| Live code stages, `code`, `kbd`, `samp`, `pre`, `script`, `style`, `textarea`, `title` | The class `code-root` (DR-203), or the element |
| Every attribute | It rewrites text between tags and copies each tag through whole |
| SVG text | By element; counted in the record (none today) |
| A character reference; an r with a tag or a soft hyphen before its letter | The text is cut at tags, then at references; a pair is found inside one piece |
| Rule 06.4's failure plate, an H3 at an early draft's −3 percent | Its rule names the H3 font beside the value written out |
| A run that is a date and nothing else (`s-25-7-failure`, "Thursday, November 5") | A date pattern on the run: a weekday or none, a month, a day, a year or none (ruling b). "Comment … by January 4, 2027." is a sentence and keeps its span |
| An r with an apostrophe or a closing quote right before it ("we’re") | The mark kerns with r (−0.021 em) and is no letter, so it can take no span (R15). The r stays as written and no gap moves. The word is named in the build's notes |
| An r whose T, Y, W or F has a character before it that kerns with that capital ("ATrium"), or stands in another element or a reference | The table's `before_that`; the word stays as written and is named in the build's notes (Spec 17b: listed, none today) |
| H3 and smaller (rule titles, route and proof headings) | Outside D5-757's three styles |

A selector the pass cannot read whole, when it would decide a line, and any change of a line's tracking with the width but the one 48em form, is a build warning and the line stays as written. A strict build stops on either.

**The record.** The build report's `pair_after_r`: r spans, letters wrapped before r, by style, section, specimen and class, what was left and why, the rules written, the faults. `--no-kr` builds the page without the pass, for a before and after from one tree.

### C2. R15, as section 3.5 restates it

| R15 | The pass |
|---|---|
| The span's text is one letter | r, or the T, Y, W or F before it. Every span on the page is one letter (the guide check and the build's self-test read it) |
| It carries a class, or a style with `letter-spacing` alone | One attribute, `class`. Each rule sets `letter-spacing` and nothing else. No margin |
| No role, `aria-*`, `lang`, `title`, `tabindex`, `id`, generated content or `!important` | None. With `* { letter-spacing: 0.12em !important }` every span takes 0.12 em |
| Display `inline` | No rule sets it; read in Chromium on all 80 |
| Skips `&…;` and `<…>`; never a tag boundary or a soft hyphen | As C1's table. Unit tests and the self-test's scenario |
| Runs last, on drawn markup; never an alt, a label, a title, a `data-*`, an id | After every reader of a specimen's words. The text diff shows no word of the guide's own moved but Rule 06.4's |
| The count of r spans equals the count of pairs | 80 spans; in Chromium, 83 r stand before a letter in runs of the three styles outside kit frames, and the other three are Rule 06.4's failure plate (2) and the date (1) |
| Screen reader, copy, find | On the guide's 15 own lines with a span: see "Tested" |
| SVG text, reading PDFs, "Page N as text" | None in reach on the guide's own lines; the rest is the kit's |

### C3. The guide check's new test, `afterR`, and the exemption `after-r`

`guide_check.js` gains `afterR(page, readers)`, run at every width, with the reader rows at the first. It reads the page as drawn, by computed style, so it does not lean on the build's reading of the CSS:

- every span of the guide's: one class and no other attribute; one letter; `display: inline`; no margin or padding; in a line of one of the three styles its letter-spacing is the table's kerning for the letter after it (an r), or the line's tracking plus the kerning (a letter before r), within 0.02 px; in a line of another style only a `kw` span may stand, and its spacing must be the line's own; no reference cut; a letter that kerns with a wrapped r is wrapped, and nothing that kerns with that letter stands before it;
- every span of the kit's inside a page frame (`span[style]` whose style is `letter-spacing` alone): one attribute, one letter, `display: inline`, no `!important`;
- no r before a letter left bare in a run of the three styles, but in a plate marked `data-check-exempt="after-r"`, in a run that is a date, or where the build left the word for a kerning;
- a reader's text spacing wins on every span;
- on the guide's own lines that hold a span: no `aria-label`; a heading's name in Chromium's accessibility tree, or a paragraph's static text joined, is its words; the copied text is its words; `window.find()` finds each word that holds a span, whole, in its line.

**The exemption.** `EXEMPT_KINDS` in `guide_build.py` gains `after-r`, for a failure case only (a warning anywhere else). `s-06-4-failure` carries it through `stage_a_systems_ch06.py` and its manifest entry. It adds one word to that stage's `data-check-exempt` attribute and moves no pixel.

**21 plants**, 16 faults and 5 allowed cases: two letters in a span; a `title`; `aria-hidden`; `inline-block`; a right margin; `!important`; the tagline with its spans out; an r wrapped in an H3 line; a class with another pair's value; a reference cut; a T left unwrapped before a wrapped r; an `aria-label` on a line with a span; a title line with bare pairs in a plate with no exemption; a `kw` span that a rule outside its query names; a kit span with two letters; a kit span with a class. Allowed: the exempt plate; a date; an r after an apostrophe left as written; a `kw` span with no rule in an H3 line; the kit's span as the kit writes it.

### C4. Words

K1, K2c and K3 are typed in `stage_a_systems_ch06.py` as the editor wrote them: K1 and K3 as two specification rows after "Label", K2c as two sentences after "Leave body text at the font’s own spacing." in the builders note. K4 and K5, for the creative director's Must M1, are typed as the editor signed them: K4 is the last sentence of the why's first paragraph, and K5 is the row "Letter pairs that touch, tagline at 110 px". Both print their figures from the measures ("two", "0 of 24", "2", "7", "0"), and the generator stops if a measure stops matching the words. A script compared the built `06-type.json` with the editor's K2c, K4 and K5 rows, word for word. K2 and K2b were never typed.

## Reach and bytes

**My change alone on stage 2's base** (a5d18f07 in scratch with my files and Engineer P's table, strict build, 0 warnings): **15,663,243 bytes, 3,102 over 15,660,141.**

| Part of the page | r spans | Bytes |
|---|---|---|
| Head and shell (nine rules) | 0 | 276 |
| Front matter and part openers | 6 | 150 |
| Chapter 01 | 16 | 400 |
| Chapter 02 | 7 | 175 |
| Chapter 04 | 7 | 175 |
| Chapter 06 (K1, K2c, K3 and the exemption; no span) | 0 | 826 |
| Chapter 08 | 1 | 25 |
| Chapter 12 | 2 | 50 |
| Chapter 13 | 1 | 25 |
| Chapter 15 | 1 | 25 |
| Chapter 16 | 2 | 50 |
| Chapter 18 | 1 | 25 |
| Chapter 20 | 2 | 50 |
| Chapter 22 | 3 | 75 |
| Chapter 23 | 26 | 650 |
| Chapter 24 | 1 | 25 |
| Chapter 25 | 2 | 50 |
| Appendix | 2 | 50 |
| **All** | **80** | **3,102** |

80 spans at 25 bytes each: 13 title, 67 section, no figure. One fewer than step 1's 81: the date in `s-25-7-failure` takes none (ruling b). No letter before r is wrapped on the page today.

**The tree with both engineers' work:** at 23:57 UTC a strict build weighed 15,674,355 bytes (Engineer P's figure, and mine from a second build); the same tree built with `--no-kr` weighed 15,672,079, so the guide's spans and rules are 2,276 of it. **With K4 and K5, at 00:48 UTC: 15,674,518 bytes,** 14,377 over stage 2's page and 325,482 under 16 MB. Chapter 06's share of my change is then 989 bytes, and my change in all 3,265.

## What step 2 found

**1. Section 3.5's kerning values were a fallback font's.** `apply3b_kern_table_probe.cjs` reads widths while the face is still loading. The same measure run twice (`a3b/EG/tools/kern_chromium.cjs`): straight away, `document.fonts` reads "loading" and it gives the brief's values; after `document.fonts.load()` it gives the font's, which are the GPOS table's. Told to the main session at 23:13; the brief and the editor's K2c now follow the font.

**2. Proofs 1 and 2 hold.** `a3b/EG/tools/proof17b.cjs`, base beside the page with spans, every character's place read in Chromium 159 with the faces loaded, on every line of the three styles and on 12 fixture lines that reach every value the table holds and the letters before r:

| | 1440 px | 390 px |
|---|---|---|
| Gaps after a wrapped r, against the same two letters at `letter-spacing:0` | 188, all within 0.016 px | 165, all within 0.016 px |
| Every other gap, against the base | 1,835: 1,830 the same, 5 off by 0.031 px | 1,527: 1,519 the same, 8 off by 0.031 px |
| Gaps after a wrapped T, Y, W or F, against the base | 12: 11 the same, 1 off by 0.031 px | 12: 11 the same, 1 off by 0.031 px |
| Blocks whose lines hold other characters than the base's | 0 of 94 | 0 of 107 |

0.031 px is two sixty-fourths of a pixel, Chromium's layout unit: a letter that starts a new run is placed on that grid. It is over the brief's 0.02 px by a hundredth and is no kerning (the smallest kerning in the table is 0.9 px at 110 px). Engineer P measured the same eight in the kit.

**Rule 04.8's two plates keep today's break** ("How a county / budget / gets written") with no typed break. Step 1's rewrap was the margin, as the main session judged. `stage_a_identity_s04.py` is not touched.

**3. Under 48em the hinge headlines' spans are neutral in style, and four of the seven plates still do not draw the same pixels.** Section 3.5 asks that outside its range the span "be neutral and proved to draw the same pixels as no span". Measured at 390 px (`a3b/EG/tools/hh390.cjs`, 13 headlines): every `kw` span computes the line's own tracking, −0.26 px, and no rule names it. No box changes size and no line breaks elsewhere. But a letter after a span starts a new run and lands on the sixty-fourth grid, so in 8 of the 13 headlines some letters stand 0.031 to 0.047 px to the right. That is enough to move a glyph to its next subpixel drawing. Photographed at the same depth: `s-01-18-correct`, `s-01-18-failure` and `s-01-20-failure` are the same to the pixel; `s-01-19-correct`, `s-01-20-correct`, `s-02-27-correct` and `s-02-27-failure` differ in 167 to 214 pixels each, inside the headline's box, by up to 55 of 255 in a channel. The cause is the element, not a style: any markup inside the word does it, so no rule can take it away. The choice is Request 1.

**4. The same-depth plate proof** (`a3b/EG/tools/plateproof.cjs` and `.py`; V51: every other section hidden in both builds, the target nudged onto a whole pixel; the tree built with `--no-kr` and with the spans under one lock). 49 targets at each width: the 28 plates and 15 shell lines that hold a span, and six controls (`s-06-4-failure`, `s-06-4-correct`, `s-25-7-failure`, `s-06-2-correct`, `s-09-4-correct`, `s-24-10-failure`).

| | 1440 px | 390 px |
|---|---|---|
| Controls, the same to the pixel | 6 of 6 | 6 of 6 |
| Plates and lines whose changed pixels all lie in the box of a line that holds a span (8 rows under it allowed for a descender) | 43 of 43 | 38 of 43 |
| Plates the same to the pixel | 0 | 5 (`s-01-18-correct`, `-failure`, `s-01-20-failure`; `s-04-opener`, whose wide headline is not shown at this width; `s-proofs-social`) |
| A changed pixel outside a display line | 0 | 0 |

With only 2 px allowed round a line's box, two plates at 1440 px show 11 and 12 pixels in one row under their headline: the descender of the g in "hearing" and its like, which hangs under the box at a line height of 1.03. I looked at the crop.

**5. The build.** `guide_build.py --self-test`: 46 of 46 scenarios, 490 of 490 expectations (the chapter title's expectation now reads `The lockma<span class="kr0">r</span>k`; one new scenario of nine tests). Strict build of my change alone on a5d18f07: 0 warnings. Strict build of the tree at 23:57: 0 warnings. At 23:35, while Engineer P's orders ran, the same build gave 10 warnings for plates that printed the exports manifest before the kit's last build; they went when its generators ran.

**6. The text diff** (`apply_text_diff.py`, stage 2's page against each): my change alone moves `rule-06-4` (K1 and K3's rows, K2c's two sentences) and the colophon's time. The tree at 23:57 moves four units: `rule-06-4`, `rule-24-2` (the editor's two rows), `fig-s-24-opener` (13 export sizes in KB) and the colophon's time. No other unit. At 23:35 it also showed the kit's spans cutting words in `fig-s-23-19-correct`'s label and `fig-s-23-20-correct`'s text ("Homeowne r ship"); I told the main session at 23:38, Engineer P mended its reader, and the two units are gone from the 23:57 diff.

**7. The guide check.** The new plants alone (23:34 and 00:05): clean demo passes, 16 of 16 faults caught, 5 of 5 allowed cases left alone. `afterR` taken from `guide_check.js` as written and run alone on the tree's built page (`a3b/EG/tools/afterR_page.cjs`, 00:09, the tree's 23:57 build): 0 problems at 1440 and at 390 px; 80 r spans; 22 neutral at 390 px; 240 kit spans read inside frames; the two exempt runs; 15 own lines read, 20 words searched and 20 found whole. The whole self-test: see the last Status line.

**8. M1: the tagline as the title style sets it measures 0 touching pairs of 24.** The systems chain's capture, unchanged, with two probes added in the chapter's generator: "ry" and "rs" at the font's own spacing, 0 of 2, narrowest gap 2 px; the other 22 pairs at −0.03 em, 0 of 22, narrowest gap 1 px. At −0.03 em alone the same capture still reads 2 of 24, "ry" and "rs". Rule 06.4 now says so (K4, K5).

## Requests

None open. The main session ruled on the three I raised (00:42 UTC):

1. **The hinge headlines under 48em: the spans stay as built.** The shift at 390 px is register row EG3b-3.
2. **An r after an apostrophe or a closing quote: the guide's rule is the one to keep** (the r stays as written). The kit is not changed in this chat; register row EG3b-4 carries "one rule for both, the guide's" to chat 17.
3. **Proof 1's figure is 0.032 px,** the layout grid; "What step 2 found", 2, says so.

For the design director's look: the tagline, the chapter titles and every plate with a span, before and after at 1440 and 390 px, are in `a3b/EG/plates/` (`<id>-<width>-base.png` and `-proto.png`).

## Routine calls

- D5-xxx | The space after r is one pass over the assembled page in `guide_build.py`, after `keep_ids_whole()` | A span written earlier splits a word for `picture_words()`, which compares a plate's words with its alt; one pass reaches every generator's lines once and changes no specimen file
- D5-xxx | The guide's span carries a class and the build writes one rule for each class the page uses; `guide-shell.css` is unchanged | R15 allows a class; typed in the shell's file the rules made 16 kit plates stale for a hash; a rule only for a class in use keeps the page's style free of dead rules
- D5-xxx | A class is named by its value's place in the kerning table's sorted list | The classes and their rules are made together from `kern-after-r.json`, so a new font file changes both at once
- D5-xxx | A line is in the title, section or figure style when its tracking is the style's token, or the token's value written out beside the style's family token | Seven failure plates of chapter 23 write the value out; Rule 06.4's failure plate, an H3 at −3 percent, names the H3 font and stays out
- D5-xxx | A run that is a date and nothing else takes no span, by a pattern on its words | Ruling (b) and DR-425's precedent; `s-25-7-failure`'s date is the one on the guide's own lines, and its plate shows letters that crowd
- D5-xxx | An r after an apostrophe or a closing quote stays as written | The mark kerns with r and can take no span (R15), so wrapping the r would open that gap by 0.021 em
- D5-xxx | The letters wrapped before r are those the font kerns against it, T, Y, W and F, read from the table, and not T, V and W | The font has no pair for V; section 3.5's list came from a fallback face
- D5-xxx | A hinge headline that is H3 under 48em takes classes whose rules stand only inside `@media (min-width:48em)` | Under 48em no rule names the span, which is neutral without a second rule to undo the first
- D5-xxx | A selector the pass cannot read whole, or a second kind of change with the width, is a build warning and the line stays as written | A new specimen cannot be half reached in silence, and the strict build stops on it
- D5-xxx | `after-r` joins the plate exemptions, for a failure case only, and `s-06-4-failure` carries it | The guide check reads computed styles and cannot tell an H3 set at the title's tracking from a title; the plate's subject is letters that touch
- D5-xxx | The guide check reads the kit's spans inside frames for one attribute, one letter, `inline` and no `!important`, and nothing more | On the guide's page a plate is inert and hidden (R15); the kit's own tests read the rest

## Measures

- `B26 in the guide (DR-466, DR-505, D5-757; Spec 17b): Rule 06.4's rows K1 and K3, its builders sentences K2c, and the after-r exemption on s-06-4-failure: +842 bytes in 2 changed file(s) of 2 named (EG)` (`measure.sh row`, 23:56 UTC: `06-type.json` +804, `manifest-systems.json` +38).
- `B26, the creative director's Must M1: Rule 06.4's why sentence K4 and its tagline row K5, from the measure of the tagline as the title style sets it: +163 bytes in 1 changed file(s) of 1 named (EG)` (00:48 UTC).
- The spans and their rules are written by the build and sit in no output file under `work/build/guide/`: 2,276 bytes on the page, measured by building the tree with and without the pass.

## Not made

| Code | Source | Where | What is wrong | Suggested fix | Why not made | Status |
|---|---|---|---|---|---|---|
| EG3b-1 | Found in step 1 | Rule titles, route and proof headings (`.rule-h`, `.route-h`, `.proof-h`), H3 at −1 percent | The systems chain's own record counts 30 touching pairs in 708 across the rule titles of chapters 05 to 07 at the H3 tracking, most after an r ("ry", "re", "rd", "ro"). B26's three styles do not include H3, so those pairs stay | Extend "After r" to H3 if Dustin wants it; the same pass would reach it by one more token | D5-757 names the title, section and figure styles; H3 is outside the approved reach | Open |
| EG3b-2 | Spec 17b; found in step 2 | A word in a display line with an apostrophe or a closing quote right before an r ("we’re"), or a T, Y, W or F before r with a character that kerns with it in front ("ATrium") | The r takes no span, so its gap keeps the style's tracking. None on the guide's own lines today; the build names each in its notes when one appears | Reword the line, or accept it | The span would cut a kerning it cannot give back (R15: a mark takes no span) | Open, none today |
| EG3b-3 | Section 3.5 ("outside that range the span must be neutral and proved to draw the same pixels as no span"); the main session's ruling of 00:42 UTC | The hinge headlines of chapters 01 and 02 under 48em, where the line is H3: `s-01-19-correct`, `s-01-20-correct`, `s-02-27-correct`, `s-02-27-failure` at 390 px | The spans are neutral there: no rule names them, each computes the line's own tracking (−0.26 px), and no box, line or word changes. But a letter after a span starts a new run on Chromium's sixty-fourth of a pixel grid, so some letters stand 0.031 to 0.047 px to the right, and a glyph or two is drawn on its next subpixel step: 167 to 214 pixels differ in each of the four plates, inside the headline's box, by up to 55 of 255 in a channel. Three other plates with the same spans (`s-01-18-correct`, `s-01-18-failure`, `s-01-20-failure`) are the same to the pixel | None in CSS: any element inside the word does it. The other course is to leave these headlines out of the pass, which leaves them unmended from 48em | Ruled: the spans stay, since the largest shift is 0.047 px and from 48em the seven plates take the font's space after r as ruling (b) asks | Open, accepted |
| EG3b-4 | Spec 17b; ruling R15 (a span holds a letter); the main session's ruling of 00:42 UTC | The kit's `lib.mjs` (`pair_word`, `pair_cost()`), for chat 17 | The guide and the kit differ on an r with an apostrophe or a closing quote right before it ("we’re"). The font kerns the mark against r by −0.021 em and the mark can take no span. The guide leaves that r as written, so no gap moves. The kit wraps the r and lists the word under `pair_cost()`, so the r stands 0.021 em further from the mark | One rule for both, the guide's: leave that r as written | No display line of the kit or the guide holds such a word today, and a change to `lib.mjs` would run every order again | Open, for chat 17 |

## Tested

Every build under the lock; every browser run after the gate read "OK to open one", one browser at a time.

- **The font's kerning round r:** fontTools on the GPOS table; HarfBuzz through Pillow on the same file; Chromium 159 after the face loaded (`kern_chromium.cjs`). The three agree, and they are Engineer P's table.
- **Unit tests of the pass, 50 of 50** (`a3b/EG/tools/unit2.py`, on the tree's file): the r alone, a doubled r, the table's classes, references, a soft hyphen, a combining mark, T, Y, W and F before r, V with no pair, "ATrium", "we’re" both ways, the 48em classes and their rules, an attribute, a tag between, a child with its own tracking, a kit frame, a code stage, SVG text, a script, a written-out value both ways, a date and a sentence with a date, a second change with the width, specificity, an unreadable selector, the span count.
- **`guide_build.py --self-test`:** 46 of 46 scenarios, 490 of 490 expectations, run four times in the tree, the last at 00:49 on the final code.
- **The systems chain,** three times (23:31, 23:39 and 00:47), probe, capture and final: V46's test holds each time. The third run also wrote the new measure's three records into the measurements file, as meant.
- **The guide check's whole self-test, on the final file** (00:09 to 00:40, `a3b/EG/gc/plants-all.json`): clean demo passes; 246 of 246 planted faults caught; 91 of 91 allowed cases left alone.
- **`guide_check.js --self-test` on the 21 new plants** (23:34, and again at 00:05 after the search row changed; `a3b/EG/gc/afterR-plants.json`): clean demo passes; 16 of 16; 5 of 5.
- **Section 3.5's proofs 1 and 2** in scratch at 1440 px (23:17) and on the tree's two builds at 1440 and 390 px (23:49): the table under "What step 2 found", 2. The fixture lines in that run were written before the apostrophe rule changed and still wrap the mark in "we’re"; the page's own lines are as built.
- **The hinge headlines at 390 px,** character by character (`hh390.cjs`).
- **The same-depth plate proof** at 1440 and 390 px on the tree as it stood at 23:41 (49 targets each).
- **`afterR` alone on the built page,** on the final file and the tree's 23:57 build (00:09): 0 problems at 1440 and 390 px; 80 r spans; 240 kit spans read in frames; the name, copy and find rows on 15 own lines, 20 of 20 words found whole. An earlier run at 00:07, before each line was brought into the window, gave 9 problems on four chapter titles that the loading aid had not yet drawn in my harness; that was the harness and the row's own order, and the run above is after the mend.
- **Strict builds:** my change alone on a5d18f07 (before K4 and K5), 0 warnings, 15,663,243 bytes; the tree at 23:57, 0 warnings, 15,674,355 bytes; the tree at 00:48 with K4 and K5, 0 warnings, 15,674,518 bytes.
- **Text diffs** against stage 2's page: my change alone; the tree at 23:35; the tree at 23:57; the tree at 00:48. And the tree at 00:48 against the tree at 23:57: Rule 06.4's two changes and the build's date and time.
- `node --check` and `py_compile` after each save of `guide_check.js`, `guide_build.py` and `stage_a_systems_ch06.py`.
- `git status`: of my files, `guide_build.py`, `guide_check.js`, `stage_a_systems_ch06.py`, `06-type.json`, `manifest-systems.json`, the measurements file (its date) and this file. `guide-shell.css` and `stage_a_identity_s04.py` are unchanged.

## Not tested

- **`guide_check.js` on the whole page:** the main session's quick check. `afterR` ran alone on it.
- The plate proof was photographed from the tree of 23:41, not of 23:57. A script shows each of its 49 targets has the same markup in both builds, and the shell's style is the same.
- The page at 1024 and 360 px, at 2x or 3x, in print, in forced colors, at 200 percent zoom, and in any browser but this container's Chromium 159. A span's effect on kerning is Chromium's; Safari and Firefox may shape across a span differently.
- Any real screen reader. The tagline is the one line of the guide's own that is no heading and is open to a reader; it is now five pieces of static text where it was one, and VoiceOver on an iPhone may stop at each.
- A letter wrapped before r on a real line: the page has none. The fixture and the unit tests cover it.
