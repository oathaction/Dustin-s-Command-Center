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

## Contracts

### C1. The helper: one pass over the assembled page, `pair_after_r()` in `guide_build.py`

**What it writes.** `hou<span class="kr-s">rs</span>`. One of three classes, one for each style: `kr-t` (title), `kr-s` (section), `kr-f` (figure). The match is `r+` and one letter (a lowercase r, a doubled r whole, then one letter of any script), the regular expression Spec 17 and R15 give. The span has one attribute, `class`. Its style is five rules that the build writes at the end of the shell's style block (`KR_CSS` in `guide_build.py`, made from the same table of classes the pass writes):

```css
.kr-t,.kr-s,.kr-f{letter-spacing:0}
.kr-t{margin-right:var(--oa-type-title-letter-spacing)}
.kr-s{margin-right:var(--oa-type-section-letter-spacing)}
.kr-f{margin-right:var(--oa-type-figure-letter-spacing)}
@media (max-width:47.99em){.kr-w{letter-spacing:inherit;margin-right:0}}
```

So the right margin is the style's own tracking token and can never drift from Rule 06.4's value. No `!important`, no `display`, no generated content.

**Why the build writes the style, and `guide-shell.css` stays as it is.** I built it both ways. With the five rules typed into `guide-shell.css`, the page is the same to the byte, but the strict build gives 67 warnings: the kit's web renderer reads `guide-shell.css`, so every plate of A04 to A08, A11 to A20 and A50 is "older than 1 of its inputs" until the kit draws them again, and each of those plate files would then move in its input's hash alone. With the rules written by the build, the strict build gives 0 warnings, no kit plate goes stale, and Engineer P's proof has no plate that moved for a hash. The class names, the tokens and the 48em switch then have one source, beside the pass that reads them. The rules print in the page's shell style, where a builder who reads the page finds them. If the main session wants them typed in `guide-shell.css`, it is a five-line move, and Engineer P's orders must run after it.

**Where it sits.** In `build()`, straight after `keep_ids_whole()` and before the weight pass and C1: the last pass that adds markup. I measured both ideas:

| Idea | Against R15's "where the helper must not reach" |
|---|---|
| A call in every generator, or in `process_fragment()` | Fails. `plate()` reads a specimen's words after the fragment is processed: `picture_words()` parses the fragment and compares its words with the alt, word by word, to decide whether a stage is heard by its alt. A span inside a word gives it "hou" and "rs" for "hours". `tab_stops()`, `stray_end_tags()` and the fragment checks read the same string. Every generator's chain would also have to run again (identity, systems, editor, chapters 09 to 12, 17 and 18, and the phase 4 generators, which are Engineer P's), each writing specimen files, for 81 spans |
| One pass over the assembled page | Meets it. Every reader of a specimen's words has finished. It runs on markup that is drawn and on nothing else. No specimen file, chapter file or manifest changes; `git status` after step 2 will show `guide_build.py`, `guide_check.js` and chapter 06's files alone |

**How it finds a line.** By the page's own CSS, read as the cascade reads it. It collects every rule that sets `letter-spacing` in three places: the shell's style, a chapter's `plate_css` (`@scope (#chapter [data-specimen])`) and each specimen's own style (`@scope ([data-specimen="id"])`), each matched only inside its scope. For each element it takes the winner among the matching rules (a style attribute first, then `!important`, specificity, scope, order), or the parent's state if none matches, as `letter-spacing` inherits. A line is in reach when the winning value is:

1. the style's token, `var(--oa-type-title-letter-spacing)`, `-section-` or `-figure-`; or
2. the token's value written out in em (`-0.03em`, `-0.025em`) in a block that also sets the style's family by a token (`--oa-type-section-font-family`, `--oa-font-family-display`) and names no H3 or H4 token. Nine plates draw a line this way at a fixed size. Rule 06.4's failure plate, an H3 at an early draft's `-0.03em`, names the H3 font and stays out, as it must: the plate shows letters that touch.

A child with its own `letter-spacing` leaves the reach (the word "Part" in a part opener is a label, and stays as written). A child with none inherits (the `.t` span of a chapter title).

**Which lines, by class or style name.**

| Where | Selector or style | Style |
|---|---|---|
| The cover's tagline | `.tagline` | title |
| Chapter titles, the appendix's title, "Where to start", part openers | `.ch-title`, `.front-title`, `.part-title` | section |
| Hinge headlines in chapters 01 and 02 (10 plates) | `.ed .hh`, from 48em only | section, with `kr-w` |
| Chapter 04's and the proofs' hinge headlines | a style attribute with the title or section token | title, section |
| Chapters 20, 22 and 23, failure plates drawn by the phase 4 generators | `.sx-sl`, `.sx-card .sx-hl`, `.sx-cr .sx-hl`, `.sx-tc .sx-h`, `.sx-cd .sx-h`, a style attribute | title, section |
| Chapter 23, seven failure plates; chapter 25, one | `.sx-q`, `.sx-cd`, the value written out | section, title |
| Lines in the three styles with no r before a letter ("Edition 06", "05 Color", "Watch the vote.", every figure) | in reach, nothing to wrap | |

**What it leaves out, and how it tells.**

| Left out | How the pass tells |
|---|---|
| The kit's page frames, 245 on the page (Engineer P's) | The frame's own attribute, `data-oa-page-frame`, which only the kit's hook writes (`app_plates.FRAME_ATTR`). The pass reads nothing inside an element that carries it, and it does not read the kit's styles in the head (`<style data-oa-app-kit>`). The kit's spans arrive inside the frames already drawn |
| Live code stages (`.code-root`, DR-203) | The class. A builder copies that markup element for element, and the guide check compares it with a pasted copy element for element. No code set names one of the three tokens today: the pass would warn if one did |
| Rule titles (`.rule-h`), route and proof headings | They are H3 (−1 percent), outside D5-757's three styles |
| Chapter and menu names in the rail, the menu and Contents | H4 |
| `script`, `style`, `textarea`, `title`; `code`, `kbd`, `samp`, `pre` | By element |
| Every attribute | The pass rewrites text between tags and copies each tag through whole |
| SVG text | By element; counted in the record. None on the page today (R15, item 4) |

**The line whose style changes with the width.** The hinge headlines of chapters 01 and 02 set H3 under 48em and the section style from 48em (`guide_editor_common.py`). The pass sees that the rule that wins stands inside `@media (min-width:48em)` and gives those spans a second class, `kr-w`, which the last of the five rules switches off under 48em. So on a phone the H3 line is exactly as it is today. Any other line whose tracking changes with the width is a build warning and stays unwrapped; so is a selector the pass cannot read whole (a pseudo-class, a sibling combinator) when it would decide a line. A strict build stops on either, so a new specimen cannot be half reached in silence.

**The record.** The build report gains `pair_after_r`: spans in all, by style, by section and by specimen, what was left out and why, each written-out value met and not counted, and the faults. `--no-kr` builds the page without the pass, for step 2's before and after.

### C2. How it meets R15, line by line

| R15 | The helper |
|---|---|
| 1. May carry a class | One attribute, `class`: `kr-t`, `kr-s` or `kr-f`, with `kr-w` on 22 |
| 1. Never carries a role, `aria-*`, `lang`, `title`, `tabindex`, `translate`, an `id`, generated content or `!important` | None of them. The five rules set `letter-spacing` and `margin-right` alone |
| 1. Display `inline` | No rule sets its display |
| 1. Text is `r+` and one letter, with no white space added | The span is written round the match alone |
| 1. No `aria-label` on the block | The pass adds no attribute to any element |
| 2. Skips `&…;` as well as `<…>` | The page is cut at tags first; each text run is then cut at character references, and only the pieces between are searched. `&rsquo;`, `&larr;`, `&hearts;`, `&#8217;` and `&nbsp;` pass whole (unit tests) |
| 2. Never spans a tag boundary or a soft hyphen | A pair is found inside one text piece only. `r</b>e` and `r<wbr>e` stay; U+00AD is no letter, and `&shy;` is a reference. Each case left out is counted in the record (0 on the page today) |
| 2. The apostrophe's helper first | The guide's own markup has no apostrophe span: the five on the page are inside kit frames, which the pass does not enter. The order binds the kit alone |
| 2. Runs last, on drawn markup, never on an alt, a label, a title, a `data-*`, an id, a manifest line or a page's words as text | It runs after every reader of a specimen's words and rewrites text between tags only. The text diff of the base page against the prototype shows no changed word |
| 3. Screen reader, copy, find | For the guide's own headings (the plates are inert and hidden): see "Tested" |
| 3. "Page N as text" | The kit's (Engineer P) |
| 4. SVG text | None in reach on the guide's own page. The pass counts a pair in live SVG text set in one of the styles and wraps nothing there; if one appears, the record names its plate |
| 5. Reading PDFs | The kit's (Engineer P). The guide's page is no PDF |
| 6. Tests | Run in scratch for step 1 (see "Tested"); step 2 makes them a guide check with plants |

### C3. Words

- **K2 stands as the editor wrote it.** The span has `letter-spacing: 0` and a right margin equal to the style's tracking; it carries them by a class, where the kit's carries them in a style attribute. The sentence says neither "class" nor "style", so it is true of both.
- K1, K2 and K3 are typed in step 2, in `stage_a_systems_ch06.py`, through the systems chain (V46). They are not in the prototype's bytes: about 700 bytes more.

## Reach and bytes

Measured on three builds of the scratch copy of 42d25494, each a strict build: `out0b` (`--no-kr`, 15,659,813 bytes, the brief's figure to the byte), `out1` (the helper as C1 describes it) and `out2` (the narrower reading of "set in the style", below).

**The page: 15,662,304 bytes, 2,491 more than 15,659,813, and 337,696 under 16 MB.** 81 spans (2,216 bytes: 59 at 26 bytes and 22 with `kr-w` at 31) and the five rules (275 bytes as the weight pass leaves them). K1 to K3 add about 700 bytes in step 2. FE2-05 estimated 5,000 to 10,000 bytes for the page; the guide's own lines come to a quarter of that.

| Part of the page | Spans | Bytes |
|---|---|---|
| Head and shell (the five rules) | 0 | 275 |
| Front matter and part openers (the tagline 2, "Where to start" 2, two part openers 2) | 6 | 156 |
| Chapter 01 | 16 | 491 |
| Chapter 02 | 7 | 217 |
| Chapter 04 | 7 | 182 |
| Chapter 08 | 1 | 26 |
| Chapter 12 | 2 | 52 |
| Chapter 13 | 1 | 26 |
| Chapter 15 | 1 | 26 |
| Chapter 16 | 2 | 52 |
| Chapter 18 | 1 | 26 |
| Chapter 20 | 2 | 52 |
| Chapter 22 | 3 | 78 |
| Chapter 23 | 26 | 676 |
| Chapter 24 | 1 | 26 |
| Chapter 25 | 3 | 78 |
| Appendix | 2 | 52 |
| **All** | **81** | **2,491** |

Chapters 03, 05 to 07, 09 to 11, 14, 17, 19, 21 and 26 gain nothing: no line of theirs in the three styles holds an r before a letter outside a kit frame. By style: 14 title, 67 section, 0 figure (every figure line is digits). By pair: re 15, ri 13, ro 11, ra 10, rt 9, rs 7, ry 4, ru 3, rc 3, rd 2, and rp, rk, rn and rv once each.

**The reach is the true one.** In Chromium, on the base page at 1440 px, I walked every text run outside the kit's frames and kept those whose computed font is Inter Tight and whose tracking is −0.03 or −0.025 em: 83 pairs of r and a letter stand in such runs. The prototype wraps 81. The other two are Rule 06.4's failure plate ("Tighten tracking only as headings grow." set as an H3 at an early draft's −3 percent), left out on purpose. No span stands in a run of any other style: all 81 have a parent in one of the three styles, `display: inline`, tracking 0 and a right margin equal to the parent's tracking. At 390 px, 59 are on and the 22 with `kr-w` are off (tracking inherited, margin 0), since their lines are H3 there.

**Narrower reaches, if the main session wants one.** The approved reach is every line in the three styles (D5-757), which is the 81.

| Reach | Spans | Page bytes over 15,659,813 |
|---|---|---|
| Every line in the three styles (approved; the prototype) | 81 | 2,491 |
| Only lines that name a style's `letter-spacing` token (leaves out seven failure plates of chapter 23 and one of chapter 25, whose generator wrote the value out) | 60 | 1,945 |
| Only lines of 32 px and larger as drawn at 1440 px | 56 | about 1,840 |
| The same test at 390 px | 28 | |

The last two cannot be built as stated. A line's size on the page follows the window (the styles are `clamp()` values and the chapter 23 plates size in `cqi`), so a build cannot know it; 25 spans are under 32 px at 1440 and 53 at 390. The approved reach is also the one a build can keep exactly.

**The kit's frames on the guide's page are Engineer P's figure.** For the main session's sum: the same walk finds 233 pairs in 311 runs of the three styles inside the 245 frames. At the 59 or 60 bytes of the kit's span (Spec 17's style attribute) that is about 14,000 bytes on the guide's page, to be read from Engineer P's build and not from this estimate. Both together would leave the page near 15,677,000 bytes, about 323,000 under 16 MB.

## What breaks

**1. Two plates wrap differently: `s-04-8-correct` and `s-04-8-failure`** (Rule 04.8, the cover sketch "How a county budget gets written", 34 pt, `max-width: 10ch`, `text-wrap: balance`).

| | Line 1 | Line 2 | Line 3 |
|---|---|---|---|
| Today | How a county (275.7 px) | budget (146.5) | gets written (243.8) |
| With the pair "ri" at the font's own space (+1.13 px) | How a county (275.7) | budget gets (244.2) | written (147.2) |

The box is 308.75 px wide and both forms fit; the block keeps its height (138.7 px) and nothing leaves it. The two breaks were a near tie for the browser's balancing (243.8 against 244.2), and 1.13 px tipped it. The same at 1440 and 390 px, since the box is fixed. The fix, if today's break must hold, is a line break in the plate's own words in `stage_a_identity_s04.py` (Engineer M's file in stage 2, through the identity chain), or `text-wrap: balance` off there. It needs the design director's eye and a ruling: see Requests, 1.

**2. No other line wraps differently, and no line leaves its box.** 82 blocks at 1440 px and 95 at 390 px, each with its lines read character by character before and after: the same characters on the same lines but for the two plates above. No block's `scrollWidth` passes its width. No line's right edge passes its block's or its plate's. Heights move by 0.13 px or less (rounding at depth in a 1.4 million px page), never by a line. The tightest lines after the pair:

| Line | Size | Room left at 1440 px | At 390 px |
|---|---|---|---|
| `s-23-15-failure`, "A country that answers to its people." | 24.5 px | 3.2 px | 1.9 px |
| `s-23-21-failure`, the same line | 30.7 px | 4.2 px | 1.9 px |
| `s-23-23-failure`, "household income in 2025, and the lowest…" | 11.6 px | 7.1 px | 5.5 px |
| `s-04-3-failure` and `-corrective`, "The route plan … your commute." | 44 px | 9.5 px | 9.5 px |
| `s-23-12-failure`, "Comment on the American Community Survey…" | 27.9 px | 9.8 px | 6.0 px |

One line has no box to fill: `s-23-13-failure`'s "Which age groups reported voting in 2024?" is set `nowrap` at 11.95 px and grows from 228.1 to 229.3 px, 492 px inside its plate's edge. The cover's tagline keeps its three lines at both widths; "A country" and "that answers" each open by 3.3 px at 110 px (pictures in `a3b/EG/probe1/`, `tagline-1440-base.png` and `-proto.png`: the r and the y part).

**3. The build's self-test: 44 of 45 scenarios, 475 of 476 expectations.** One expectation reads a chapter title's markup, `<span class="t">The lockmark</span></h2>`, which now holds `lockma<span class="kr-s">rk</span>`. Step 2 changes that string and adds the pass's own scenarios.

**4. The strict build: 0 warnings** with the style written by the build. With the five rules typed into `guide-shell.css` instead: 67 warnings, one kind, for 16 kit plates (C1).

**5. Nothing else on the page moves.** The prototype page with its spans taken out is the base page byte for byte, outside the shell's style block and the build time; the style block gains the five rules and nothing else (`a3b/EG/tools/r15_file.py`). The text diff of the two pages shows the colophon's build time and no other word.

**6. Guide checks.** See "Tested" for what ran. Step 2 needs the new check for R15 before the quick check can prove the page.

## Requests

1. **Design director and main session: the two plates of Rule 04.8 that wrap differently** (`s-04-8-correct`, `s-04-8-failure`; "What breaks", 1). Which break stands: today's "How a county / budget / gets written", or the built "How a county / budget gets / written"? If today's, the plate's words need a line break in `stage_a_identity_s04.py`, a file this brief gives me no line for, through the identity chain with its five-file copies (D4-222). If the built one may stand, nothing more is typed. I recommend the built break goes to the design director's look with both pictures, since the plate is a sketch of a cover and the block's size does not move.
2. **Main session: the reach, to confirm before step 2.** I recommend the 81 as built. Two parts of it are calls a reader of D5-757 could make the other way:
   - **21 spans in eight failure plates of chapters 23 and 25** (`s-23-11`, `-12`, `-15`, `-17`, `-18`, `-21`, `-23-failure`, `s-25-7-failure`). Their generators (`phase4_ch23_build.py`, `phase4_ch25_build.py`, Engineer P's files) set the section or title family by its token and write the tracking out as `-0.025em` or `-0.03em`. They are drawn in the style, so the helper counts them. No generator changes either way.
   - **22 spans in ten plates of chapters 01 and 02** (`s-01-18`, `-19`, `-20`, `s-02-27`, correct and failure), the hinge headlines that are H3 on a phone and the section style from 48em. They take the pair from 48em only (`kr-w`). The other choice is to leave the ten plates out (59 spans, about 1,800 bytes).
3. **Main session: where the five rules live.** I recommend the build writes them (C1), so `guide-shell.css` does not change and no kit plate goes stale. If they should be typed in `guide-shell.css`, say so, and Engineer P's orders run after my Status line names the file stable.
4. **Engineer P, to know:** the guide's span is `<span class="kr-t">`, `kr-s` or `kr-f` (with `kr-w` on 22), styled by the page's shell style. The kit's span carries its own style attribute, so the two never meet: the pass never enters a frame, and no shell rule names the kit's span. Step 2's guide check reads the kit's spans inside the frames for R15's markup, references and display rows, by Engineer P's `KERN_SEL`, so that selector must not change after step 2 opens without a line to me.
5. **Editor, to know:** K2 stands as written (C3). And K1's reason is the measured one: the systems chain's record (`20261106_Stage-A-Systems-Measurements.json`, "pairs tagline token") names the tagline's two touching pairs at −3 percent as "ry" and "rs", the two the helper opens. Rule 06.4's row "Letter pairs that touch, tagline at 110 px" and its why paragraph state the tracking alone, measured without the span, and stay true as written. I change no word of them.
6. **Main session: Rule 06.4's failure plate needs one exemption in step 2.** `s-06-4-failure` is an H3 at −3 percent in Inter Tight, so the new guide check, which reads computed styles, will see a line at the title's tracking with two bare pairs. I will give its manifest entry `check_exempt: pair` in `stage_a_systems_ch06.py`, which runs through the systems chain with K1 to K3. It is a check's exemption for a plate whose subject is letters that touch; it moves no pixel.

## Step 2, as I will do it on "stage 3 open"

1. `guide_build.py`: apply `a3b/EG/patch/20261229_EG-Step-1-guide_build.patch` by hand (if scratch is gone, C1 and C2 describe every part, and the unit tests are listed under "Tested"); take out the scratch flag `--kr-tokens-only`; keep `--no-kr` for the before and after. `python3 -I -m py_compile` after each save.
2. The self-test: change the one expectation (`The lockma<span class="kr-s">rk</span>`); add a scenario for the pass with R15's plants (a reference, a tag between, a soft hyphen, a kit frame, a code stage, an attribute, a child with its own tracking, the 48em form, a written-out value with and without the style's family, a selector the pass cannot read, a second change with the width).
3. `stage_a_systems_ch06.py`: K1, K2, K3 as the editor wrote them, and the exemption of Request 6. The systems chain by V46 (`stage_a_systems_build.py probe --out-dir`, the capture from `work/build`, `final --out-dir`), each under the lock, the capture behind the gate; then prove only chapter 06's files moved and the measurements file changed its render date alone.
4. `guide_check.js`: a new check, `pairAfterR`, with plants. It reads computed styles: every run in Inter Tight at the title, section or figure tracking outside an exempt plate holds no bare pair; every span, the guide's and the kit's, has the allowed attributes, text of `r+` and one letter, `display: inline`, no `!important`, tracking 0 and a margin equal to its line's tracking (or is off under 48em with `kr-w`); no reference is cut; for the guide's own headings the name, the copied text and a search give the words whole. `--self-test --results <scratch>` after the plants. Not the whole page: the main session runs the quick check.
5. Strict build into `a3b/EG/`; `measure.sh row`; `apply_text_diff.py` against stage 2's page (Rule 06.4's words and no other); plates photographed before (`--no-kr`) and after at the same depth (V51) for every plate in the record's `by_specimen`, and the four kinds of shell line.

## Routine calls

- D5-xxx | The pair after r is one pass over the assembled page in `guide_build.py`, after `keep_ids_whole()` | A span written earlier splits a word for `picture_words()`, which compares a plate's words with its alt; one pass reaches every generator's lines once and changes no specimen file
- D5-xxx | The guide's span carries a class (`kr-t`, `kr-s`, `kr-f`), and its margin is the style's own tracking token | R15 allows a class; the margin cannot drift from Rule 06.4's value; 26 bytes a span against 59
- D5-xxx | The build writes the span's five rules into the shell's style block; `guide-shell.css` is unchanged | Typed in the file they made 16 kit plates stale for a hash and gave the strict build 67 warnings
- D5-xxx | A line is in the title, section or figure style when its tracking is the style's token, or the token's value written out beside the style's family token | Eight failure plates of chapters 23 and 25 write the value out; Rule 06.4's failure plate, an H3 at −3 percent, names the H3 font and stays out
- D5-xxx | A hinge headline that is H3 under 48em takes the pair from 48em only, by a second class the last rule switches off | On a phone the line is H3 and must stay as it is; a style attribute could not follow the width
- D5-xxx | A selector the pass cannot read whole, or a second kind of change with the width, is a build warning and the line stays unwrapped | A new specimen cannot be half reached in silence, and the strict build stops on it
- D5-xxx | The pass does not enter `.code-root`, `code`, `kbd`, `samp`, `pre` or SVG text | DR-203 for the code a builder copies; a margin does nothing on a `tspan` (R15, item 4), and none is in reach today

## Not made

| Code | Source | Where | What is wrong | Suggested fix | Why not made | Status |
|---|---|---|---|---|---|---|
| EG3b-1 | Found in step 1 | Rule titles, route and proof headings (`.rule-h`, `.route-h`, `.proof-h`), H3 at −1 percent | The systems chain's own record counts 30 touching pairs in 708 across the rule titles of chapters 05 to 07 at the H3 tracking, most after an r ("ry", "re", "rd", "ro"). B26's three styles do not include H3, so those pairs stay | Extend "After r" to H3 if Dustin wants it; the same pass would reach it by one more token | D5-757 names the title, section and figure styles; H3 is outside the approved reach | Open |

## Tested

All in the scratch copy of 42d25494 (`a3b/EG/proj/`), every build under the lock, every browser run after the gate read "OK to open one". Nothing in the project tree changed but this file.

- **The base.** The scratch copy's unchanged strict build: 0 warnings, 15,659,813 bytes. With the helper in and `--no-kr`: the same 15,659,813.
- **The prototype's strict build:** exit 0, 0 warnings, 15,662,304 bytes, 81 spans, no fault from the pass. The narrower build (`--kr-tokens-only`): exit 0, 15,661,758 bytes, 60 spans.
- **Unit tests of the helper, 38 of 38** (`a3b/EG/tools/unit.py`): a pair, a doubled r, two pairs in a word, r at a word's end, r before a digit or a mark, `&rsquo;`, `&larr;`, `&hearts;`, `&#8217;`, `&#x2019;`, `r&amp;d`, `&nbsp;` between words, a soft hyphen and `&shy;` after r, a capital R, an accented letter, a combining mark, an attribute that holds a pair, a tag and a `<wbr>` between the letters, a child with its own tracking, a child with none, text outside the line, an unclosed `p`, a kit frame, a code stage, `code` inside a line, SVG text, script text, the token in a style attribute, a written-out value with and without the style's family, the 48em form and a specimen's scope, another change with the width (a fault), specificity over order, a selector the pass cannot read (a fault).
- **R15's markup and reference rows, on the built page** (`a3b/EG/tools/r15_file.py`): 81 spans, each with the one attribute and a text of `r+` and one letter; no reference cut by a tag; no span inside any of the 245 kit frames or the 58 code stages; the page with its spans taken out equals the base page byte for byte outside the shell's style block and the build time.
- **The text diff** (`apply_text_diff.py`, base against prototype): 1,610 units, one changed run, the colophon's build time.
- **In Chromium 159, at 1440 and 390 px, 1x, base beside prototype** (`a3b/EG/tools/probe.cjs`, data in `a3b/EG/probe1/probe.json`):
  - the reach against computed styles: 83 pairs in runs of Inter Tight at −0.03 or −0.025 em outside kit frames, 81 wrapped, 2 left in Rule 06.4's failure plate; no span in a run of another style; no pair in live SVG text or a code stage in those styles;
  - R15's display row: `inline` on 81 of 81, tracking 0 and a right margin equal to the line's tracking on every span that is on, and the 22 `kr-w` spans off at 390 px;
  - R15's text spacing row: with `* { letter-spacing: 0.12em !important }`, 0.12 em on 81 of 81;
  - every block's lines, character by character, and each line's right edge against its block and its plate: the results under "What breaks", 1 and 2;
  - pictures of the tagline, a chapter title, a hinge headline and a chapter 23 line, before and after at both widths. I looked at the tagline's pair at 1440 px: the r and the y part.
- **R15's name, copy and find rows, on the guide's own lines** (the plates are inert and hidden). `a3b/EG/tools/ax2.cjs`, both pages at 1440 px: all 35 headings in the section style and the tagline, 15 of them with a span. The accessibility tree's name, the copied text, the text and the static text joined are the same on both pages for 36 of 36. A heading's name is its words on 29 of 35; the other six are the part openers, whose label "Part" the label style sets in capitals in the name on both pages alike. `window.find()` on each word that holds a pair in those 15 lines (20 words): found in its line, with the selection the whole word, every time.
- **Every guide check on a small page with spans.** `guide_check.js --self-test` in the scratch copy with no plant chosen (`OA_PLANTS` matching none), results in `a3b/EG/gc/clean-demo-proto.json`: the demo page, built by the prototype with 7 spans (the tagline's two, "Where to start", three chapter titles), passes every check at 1440 and 390 px.
- **`guide_build.py --self-test`:** 44 of 45 scenarios, 475 of 476 expectations, twice; the one miss is the chapter title's markup ("What breaks", 3).
- **The other place for the five rules:** typed into the scratch `guide-shell.css`, the page came out at the same 15,662,304 bytes and the strict build gave 67 warnings for 16 kit plates. The scratch file is the tree's again (`diff -q`).
- Read, not run: `process_fragment`, `plate`, `picture_words`, `keep_ids_whole`, `weigh` and `build` in `guide_build.py`; `app_plates.py`; the shell's script for how it reads text (`textContent` throughout); `guide_check.js` for a check that reads tracking or a title's markup (the code plate's style comparison alone, which the pass does not enter); Engineer P's Contracts for its span's form.

## Not tested

- The whole page under `guide_check.js`: the brief keeps that for the main session's quick check. The clean demo holds 7 spans in shell lines and no plate with one.
- The page at 1024 and 360 px, at 2x or 3x, in print, in forced colors, at 200 percent zoom, and in any browser but this container's Chromium 159.
- Any real screen reader. In the accessibility tree the tagline, the one line of the guide's own that is no heading and is open to a reader, is now five pieces of static text where it was one. The pieces join to the words. The accessibility lead's note that VoiceOver on an iPhone may stop at each piece of a line that is no heading applies to it; this container cannot show it.
- K1 to K3: not typed, and the systems chain not run. Their bytes are an estimate.
- The new guide check and its plants: step 2.
- Pixel pictures of each plate before and after at the same depth (V51): step 2's proof. Step 1 measured boxes and lines and took four pictures for the eye.
- The kit's spans inside the frames on the guide's page: Engineer P's build. The 233 pairs are my count of what stands in the frames today.
- Whether the build's own balancing of `s-04-8`'s title is the same in Safari or Firefox.

## Appendix: the prototype, in case scratch is lost

`a3b/EG/patch/20261229_EG-Step-1-guide_build.patch`, a `diff -u` of the tree's `work/build/scripts/phase-2/guide_build.py` at 42d25494 against the scratch copy's. Step 2 takes out `--kr-tokens-only` and the `literal` switch that serves it.

```diff
--- /home/user/Dustin-s-Command-Center/oath-and-action-v6-brand-guide/work/build/scripts/phase-2/guide_build.py	2026-12-29 18:45:39.820295450 +0000
+++ proj/oath-and-action-v6-brand-guide/work/build/scripts/phase-2/guide_build.py	2026-12-29 22:02:42.782315831 +0000
@@ -3760,6 +3760,416 @@
     return "".join(out), n_ids
 
 
+# ---------------------------------------------------------------------------------------------------------------
+# Apply 3b, stage 3 (B26: DR-466, D5-757; the design director's Spec 17; the accessibility lead's ruling R15): the pair
+# after r. In every line the page sets in the title, section or figure style, each r that a letter follows goes with
+# that letter in one span, <span class="kr-t">ry</span>. The shell's style gives the span letter-spacing 0 and a right
+# margin equal to the style's tracking (.kr-t, .kr-s, .kr-f in guide-shell.css), so the pair keeps the font's own space
+# and kerning and the letter after it keeps the style's space to the next.
+#
+# One pass over the assembled page, last of the passes that add markup, so nothing that reads a specimen's words (the
+# picture's alt check, the Tab stops, the IDs held whole) meets a span inside a word. It finds a line by the page's own
+# CSS: a rule or a style attribute whose letter-spacing is the title, section or figure token, or the token's value in
+# em. A rule is read in the shell's style, in a chapter's plate_css and in a specimen's own style, each in its scope.
+# It reads text between tags only, never an attribute, and never:
+#   - the application kit's page frames ([data-oa-page-frame]), which the kit draws and wraps itself;
+#   - a live code stage (.code-root, DR-203), which holds the code a builder copies, element for element;
+#   - script, style, textarea, title, and code, kbd, samp and pre;
+#   - SVG text (counted in the record, R15 item 4; a margin does nothing on a tspan);
+#   - a character reference (&rsquo; and &larr; would be cut), a pair with a tag or a soft hyphen between its letters.
+# A line whose style holds only from 48em (the hinge headlines of chapters 01 and 02 set H3 on a phone) takes a second
+# class, kr-w, which the shell switches off under 48em. Any other line whose tracking changes with the width, and any
+# selector the pass cannot read that would decide a line, is a warning, so a strict build stops on it.
+# ---------------------------------------------------------------------------------------------------------------
+KR_CLASS = {"title": "kr-t", "section": "kr-s", "figure": "kr-f"}
+KR_WIDE = "kr-w"
+KR_WIDE_AT = "@media(min-width:48em)"          # the one condition the .kr-w rule answers
+# The span's style, written into the shell's style block by the build, so the classes, the tokens and the 48em switch have
+# one source beside the pass that writes them. The right margin is the style's own tracking token. No !important: a
+# reader's own text spacing wins (WCAG 1.4.12; ruling R15).
+KR_CSS = ("\n/* B26 (Rule 06.4, After r): the pair after r takes the font's own space; the margin gives the next letter the style's tracking */\n"
+          + ",".join("." + c for c in KR_CLASS.values()) + "{letter-spacing:0}\n"
+          + "".join(f".{c}{{margin-right:var(--oa-type-{k}-letter-spacing)}}\n" for k, c in KR_CLASS.items())
+          + f"@media (max-width:47.99em){{.{KR_WIDE}{{letter-spacing:inherit;margin-right:0}}}}\n")
+_KR_REF = re.compile(r"&(?:#\d+|#[xX][0-9A-Fa-f]+|[A-Za-z][A-Za-z0-9]*);")
+_KR_PAIR = re.compile(r"r+[^\W\d_](?![\u0300-\u036f])")
+_KR_DECL = re.compile(r"(?:^|[;{\s])letter-spacing\s*:\s*([^;}]+)", re.I)
+_KR_VAR = re.compile(r"^var\(\s*--oa-type-(title|section|figure)-letter-spacing\s*\)$")
+_KR_VOID = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta", "param", "source", "track", "wbr"}
+_KR_SKIP = {"code", "kbd", "samp", "pre", "template", "option", "select"}   # text the pass leaves as written
+_KR_ENDS_P = {"address", "article", "aside", "blockquote", "details", "div", "dl", "fieldset", "figcaption", "figure", "footer",
+              "form", "h1", "h2", "h3", "h4", "h5", "h6", "header", "hr", "main", "nav", "ol", "p", "pre", "section", "table", "ul"}
+_KR_INLINE = {"a", "abbr", "b", "bdi", "cite", "em", "i", "mark", "q", "s", "small", "span", "strong", "sub", "sup", "u", "wbr"}
+_KR_COMPOUND = re.compile(r"::?[A-Za-z-]+(?:\((?:[^()]|\((?:[^()]|\([^()]*\))*\))*\))?|\[[^\]]*\]|[.#]-?[A-Za-z_][\w-]*|\*|[A-Za-z][\w-]*")
+
+
+_KR_FAMILY = re.compile(r"--oa-type-(title|section|figure)(?:-font-family)?\s*\)|--oa-font-family-display\s*\)")
+
+
+def kr_track(value, em, block="", literal=True):
+    """The style a letter-spacing value names (title, section or figure), or None: the style's own token, or the
+    token's value written out in em in a block that also sets the display family by a token (a plate drawn at a fixed
+    size). A written-out value beside another style's font, such as Rule 06.4's failure plate, an H3 at an early draft's
+    tracking, names no style. Returns (style, !important, written out and not counted)."""
+    v = value.strip()
+    imp = v.endswith("!important")
+    if imp:
+        v = v[:-10].strip()
+    m = _KR_VAR.match(v)
+    if m:
+        return m.group(1), imp, False
+    m = re.fullmatch(r"(-?(?:\d+\.?\d*|\.\d+))em", v)
+    if m:
+        hits = [n for n in ("title", "section", "figure") if abs(float(m.group(1)) - em[n]) < 1e-9]
+        if hits:
+            fam = _KR_FAMILY.search(block)
+            if literal and fam and "--oa-type-h" not in block:
+                return (fam.group(1) if fam.group(1) in hits else hits[0]), imp, False
+            return None, imp, True
+    return None, imp, False
+
+
+def kr_selector(sel):
+    """One complex selector as a list of (combinator, compound); a compound is a dict. None when it can never match text
+    the markup holds (a pseudo-element)."""
+    out, comb, i, s = [], " ", 0, sel.strip()
+    while i < len(s):
+        m = re.match(r"\s*([>+~])\s*|\s+", s[i:])
+        if m and m.end():
+            comb = m.group(1) or " "
+            i += m.end()
+            continue
+        c = {"tag": None, "cls": set(), "id": None, "attr": [], "scope": False, "fuzzy": False, "spec": [0, 0, 0]}
+        j = i
+        while j < len(s):
+            t = _KR_COMPOUND.match(s, j)
+            if not t:
+                break
+            tok = t.group(0)
+            if tok.startswith("::") or tok in (":before", ":after", ":first-line", ":first-letter"):
+                return None
+            if tok.startswith("."):
+                c["cls"].add(tok[1:]); c["spec"][1] += 1
+            elif tok.startswith("#"):
+                c["id"] = tok[1:]; c["spec"][0] += 1
+            elif tok.startswith("["):
+                a = re.fullmatch(r"\[\s*([\w:-]+)\s*(?:([~|^$*]?=)\s*[\"']?([^\"'\]]*)[\"']?\s*)?\]", tok)
+                c["attr"].append(a.groups() if a else None)
+                c["fuzzy"] = c["fuzzy"] or not a or a.group(2) not in (None, "=", "~=")
+                c["spec"][1] += 1
+            elif tok == ":scope":
+                c["scope"] = True; c["spec"][1] += 1
+            elif tok.startswith(":"):
+                c["fuzzy"] = True
+                c["spec"][1] += 0 if tok.startswith(":where(") else 1
+            elif tok != "*":
+                c["tag"] = tok.lower(); c["spec"][2] += 1
+            j = t.end()
+        if j == i:
+            return [(" ", {"tag": None, "cls": set(), "id": None, "attr": [], "scope": False, "fuzzy": True, "spec": [0, 0, 0], "bad": True})]
+        if comb in "+~":
+            c["fuzzy"] = True       # a sibling is not on the stack: taken as a match, and named if it decides a line
+            comb = " "
+        out.append((comb, c))
+        comb, i = " ", j
+    return out
+
+
+_KR_SEQ = [0]
+
+
+def kr_rules(css, rank, em, literal=True):
+    """Every style rule that sets letter-spacing, at any depth: dicts with the parsed selectors, the style the value
+    names, the conditions round it (@media, @container, @supports) and its place in the cascade."""
+    text = re.sub(r"/\*.*?\*/", "", css, flags=re.S)
+    out, stack, i, start = [], [], 0, 0
+    while i < len(text):
+        ch = text[i]
+        if ch in "\"'":
+            j = text.find(ch, i + 1)
+            i = (j if j > 0 else len(text)) + 1
+            continue
+        if ch == "{":
+            prelude = text[start:i].strip().split(";")[-1].strip()
+            stack.append(prelude)
+            start = i + 1
+            if not prelude.startswith("@") and not any(x.startswith(("@keyframes", "@font-face", "@property", "@page")) for x in stack[:-1]):
+                end = text.find("}", i)
+                body = text[i + 1:end if end > 0 else len(text)]
+                d = _KR_DECL.findall(body) if "{" not in body else []
+                if d:
+                    _KR_SEQ[0] += 1
+                    n = _KR_SEQ[0]
+                    track, imp, lit = kr_track(d[-1], em, body, literal)
+                    cond = tuple(re.sub(r"\s+", "", x) for x in stack[:-1] if x.startswith("@") and not x.startswith(("@scope", "@layer")))
+                    for sel in split_selectors(prelude):
+                        parsed = kr_selector(sel)
+                        if parsed:
+                            spec = [sum(c["spec"][k] for _, c in parsed) for k in range(3)]
+                            out.append({"sel": sel, "parts": parsed, "track": track, "imp": imp, "cond": cond,
+                                        "key": (imp, spec[0], spec[1], spec[2], rank, n), "value": d[-1].strip(), "lit": lit,
+                                        "fuzzy": any(c["fuzzy"] for _, c in parsed)})
+        elif ch == "}":
+            if stack:
+                stack.pop()
+            start = i + 1
+        elif ch == ";":
+            start = i + 1
+        i += 1
+    return out
+
+
+def _kr_compound_hit(c, el):
+    if c["scope"]:
+        return el.get("root", False)
+    if c["tag"] and c["tag"] != el["name"]:
+        return False
+    if c["id"] and c["id"] != el["id"]:
+        return False
+    if c["cls"] and not c["cls"] <= el["cls"]:
+        return False
+    for a in c["attr"]:
+        if a and a[1] in (None, "=", "~="):
+            v = el["attrs"].get(a[0])
+            if v is None or (a[1] == "=" and v != a[2]) or (a[1] == "~=" and a[2] not in v.split()):
+                return False
+    return True
+
+
+def kr_match(rule, stack, floor):
+    """Does the rule's selector match the element on top of the stack? floor is the index of the scope's root (a scoped
+    selector's compounds match inside it; :scope matches the root), or 0 for the shell's rules."""
+    parts = rule["parts"]
+    if not _kr_compound_hit(parts[-1][1], stack[-1]) or (floor and len(stack) - 1 == floor and not parts[-1][1]["scope"]):
+        return False
+
+    def up(pi, si):
+        # parts[pi] must match an ancestor at or above stack index si, by the combinator that follows it
+        if pi < 0:
+            return True
+        comb = parts[pi + 1][0]
+        c = parts[pi][1]
+        lo = floor if c["scope"] else floor + (1 if floor else 0)
+        if comb == ">":
+            return si >= lo and _kr_compound_hit(c, stack[si]) and up(pi - 1, si - 1)
+        while si >= lo:
+            if _kr_compound_hit(c, stack[si]) and up(pi - 1, si - 1):
+                return True
+            si -= 1
+        return False
+
+    return up(len(parts) - 2, len(stack) - 2)
+
+
+def kr_wrap(text, cls):
+    """One run of text between two tags: each r, or run of r, with the letter after it in one span. A character
+    reference is stepped over whole, and no pair reaches across one."""
+    out, pos, n = [], 0, 0
+
+    def piece(t):
+        nonlocal n
+
+        def one(m):
+            nonlocal n
+            n += 1
+            return f'<span class="{cls}">{m.group(0)}</span>'
+        return _KR_PAIR.sub(one, t)
+
+    for m in _KR_REF.finditer(text):
+        out.append(piece(text[pos:m.start()]))
+        out.append(m.group(0))
+        pos = m.end()
+    out.append(piece(text[pos:]))
+    return "".join(out), n
+
+
+def pair_after_r(page, shell_css, em, wrap=True, literal=True):
+    """The page with the pair after r spanned in every title, section and figure line (see the note above), and the record:
+    spans by style, by section of the page and by specimen, what was left out and why, and what the pass was unsure of."""
+    rec = {"spans": 0, "by_style": {}, "by_section": {}, "by_specimen": {}, "wide_only": 0, "runs": 0,
+           "left_out": {"tag_between": 0, "soft_hyphen": 0, "reference_between": 0, "svg_text": 0, "svg_text_in": [], "code": 0, "kit_frames": 0},
+           "written_out": [], "faults": [], "bytes": 0}
+    def index(rules):
+        ix = {}
+        for r in rules:
+            c = r["parts"][-1][1]
+            ix.setdefault(sorted(c["cls"])[0] if c["cls"] else ("<" + c["tag"] if c["tag"] else ""), []).append(r)
+        return ix
+
+    shell_ix = index(kr_rules(shell_css, 0, em, literal))
+    # the scoped style blocks: a specimen's own (@scope ([data-specimen="id"])) and a chapter's plate_css (@scope (#id [data-specimen]))
+    by_spec, by_chapter, loose = {}, {}, []
+    for m in re.finditer(r"<style\b([^>]*)>(.*?)</style>", page, re.S | re.I):
+        attrs, css = m.group(1), m.group(2)
+        if "letter-spacing" not in css or re.search(r'\sid="oa-(?:tokens|guide-shell|fonts|photos)"|\sdata-oa-app-kit', attrs):
+            continue
+        s1 = re.match(r'\s*@scope\s*\(\s*\[data-specimen="([^"]+)"\]\s*\)\s*\{', css)
+        s2 = re.match(r"\s*@scope\s*\(\s*#([\w-]+)\s+\[data-specimen\]\s*\)\s*\{", css)
+        if s1:
+            by_spec.setdefault(s1.group(1), []).extend(kr_rules(css, 2, em, literal))
+        elif s2:
+            by_chapter.setdefault(s2.group(1), []).extend(kr_rules(css, 1, em, literal))
+        else:
+            loose.append((m.start(), kr_rules(css, 0.5, em, literal)))
+    for at, rules in loose:
+        for r in rules:
+            if r["track"]:
+                rec["faults"].append(f"a style block with no scope sets a title, section or figure tracking ({r['sel']}); the pass reads the "
+                                     "shell's style, a chapter's plate_css and a specimen's own style")
+    spec_ix = {k: index(v) for k, v in by_spec.items()}
+    chap_ix = {k: index(v) for k, v in by_chapter.items()}
+
+    out, pos = [], 0
+    stack = [{"name": "#root", "cls": set(), "id": None, "attrs": {}, "state": (None, False), "skip": None}]
+    sec, spec, spec_floor, chap = "head and shell", None, 0, None
+    pend_r = False    # the last tracked run ended with r, and only inline tags have come since
+
+    def state_of(el_stack, inline_ls):
+        """(style, wide only) for the element on top: the cascade's winner among the rules that set letter-spacing, read
+        once with every condition off and once with every condition on."""
+        el = el_stack[-1]
+        parent = el_stack[-2]["state"]
+        if inline_ls is not None:
+            t, _, lit = kr_track(inline_ls, em, el["attrs"].get("style", ""), literal)
+            if lit:
+                rec["written_out"].append(f"{spec or sec}: style attribute, {inline_ls.strip()}")
+            return (t, False)
+        keys = el["cls"] | {"", "<" + el["name"]}
+        cands = [r for k in keys for r in shell_ix.get(k, ()) if kr_match(r, el_stack, 0)]
+        if spec is not None:
+            for ix in (chap_ix.get(chap), spec_ix.get(spec)):
+                if ix:
+                    cands += [r for k in keys for r in ix.get(k, ()) if kr_match(r, el_stack, spec_floor)]
+        if not cands:
+            return parent
+        base = max((r for r in cands if not r["cond"]), key=lambda r: r["key"], default=None)
+        full = max(cands, key=lambda r: r["key"])
+        for r in (base, full):
+            if r and r["lit"]:
+                rec["written_out"].append(f"{spec or sec}: {r['sel']}, {r['value']}")
+        b = (base["track"], False) if base else parent
+        f = (full["track"], False)
+        for r in {id(x): x for x in (base, full) if x}.values():
+            if r["fuzzy"] and (r["track"] or parent[0]):
+                rec["faults"].append(f"{spec or sec}: the selector {r['sel']} decides a line and the pass cannot read all of it")
+        if b[0] == f[0]:
+            return b if base else (f if not full["cond"] else b)
+        if f[0] and not b[0] and full["cond"] == (KR_WIDE_AT,):
+            return (f[0], True)
+        rec["faults"].append(f"{spec or sec}: {full['sel']} changes a line's tracking under {' '.join(full['cond'])}; the pass knows one such form, "
+                             f"a title, section or figure style from 48em over another style ({KR_WIDE_AT})")
+        return (None, False)
+
+    while True:
+        m = _TAG.search(page, pos)
+        text = page[pos:m.start()] if m else page[pos:]
+        if text:
+            top = stack[-1]
+            style, wide = top["state"]
+            skip = top["skip"]
+            if style and text.strip():
+                if skip == "svg":
+                    k = len(_KR_PAIR.findall(_KR_REF.sub(" ", text)))
+                    if k:
+                        rec["left_out"]["svg_text"] += k
+                        if spec not in rec["left_out"]["svg_text_in"]:
+                            rec["left_out"]["svg_text_in"].append(spec)
+                elif skip == "code":
+                    rec["left_out"]["code"] += len(_KR_PAIR.findall(_KR_REF.sub(" ", text)))
+                elif skip == "kit":
+                    pass
+                elif skip is None:
+                    if pend_r and re.match(r"[^\W\d_]", text):
+                        rec["left_out"]["tag_between"] += 1
+                    rec["left_out"]["soft_hyphen"] += len(re.findall(r"r(?:\u00ad|&shy;|&#173;|&#[xX][aA][dD];)[^\W\d_]", text))
+                    # an r with a letter written as a character reference after it (r&eacute;): left as written
+                    rec["left_out"]["reference_between"] += sum(1 for x in re.findall(r"r(&(?:#\d+|#[xX][0-9A-Fa-f]+|[A-Za-z][A-Za-z0-9]*);)", text)
+                                                                if re.fullmatch(r"[^\W\d_]", html.unescape(x)))
+                    if wrap:
+                        cls = KR_CLASS[style] + (" " + KR_WIDE if wide else "")
+                        text, k = kr_wrap(text, cls)
+                    else:
+                        k = len(_KR_PAIR.findall(_KR_REF.sub(" ", text)))
+                    if k:
+                        rec["spans"] += k
+                        rec["wide_only"] += k if wide else 0
+                        rec["by_style"][style] = rec["by_style"].get(style, 0) + k
+                        rec["by_section"][sec] = rec["by_section"].get(sec, 0) + k
+                        if spec:
+                            rec["by_specimen"][spec] = rec["by_specimen"].get(spec, 0) + k
+                    rec["runs"] += 1
+                    pend_r = page[pos:m.start() if m else len(page)].endswith("r")
+            elif text.strip():
+                pend_r = False
+            out.append(text)
+        if not m:
+            break
+        tok = m.group(0)
+        out.append(tok)
+        pos = m.end()
+        if tok.startswith("<!--"):
+            continue
+        close, name, rest = m.group(1), m.group(2).lower(), m.group(3)
+        if name not in _KR_INLINE:
+            pend_r = False
+        if close:
+            for i in range(len(stack) - 1, 0, -1):
+                if stack[i]["name"] == name:
+                    if spec is not None and i <= spec_floor:
+                        spec, spec_floor = None, 0
+                    del stack[i:]
+                    break
+            continue
+        if name in _KR_ENDS_P and stack[-1]["name"] == "p":
+            stack.pop()
+        elif name in ("li", "dt", "dd", "tr", "td", "th") and stack[-1]["name"] in ({"dt", "dd"} if name in ("dt", "dd") else {"td", "th"} if name in ("td", "th") else {name}):
+            stack.pop()
+        attrs = {k.lower(): html.unescape(v1 if v1 is not None else v2 if v2 is not None else v3 or "")
+                 for k, v1, v2, v3 in re.findall(r"""([^\s"'=<>/]+)(?:\s*=\s*(?:"([^"]*)"|'([^']*)'|([^\s"'>]+)))?""", rest)}
+        el = {"name": name, "cls": set(attrs.get("class", "").split()), "id": attrs.get("id"), "attrs": attrs, "skip": stack[-1]["skip"]}
+        if name == "section" and attrs.get("id") and re.match(r"(chapter|part|contents|appendix|cover|start)\b", attrs.get("class", "")):
+            kind = attrs["class"].split()[0]
+            sec = ("chapter " + attrs.get("data-chapter", attrs["id"])) if kind == "chapter" else ("appendix" if kind == "appendix" else "front matter and part openers")
+            chap = attrs["id"] if kind == "chapter" else None
+        elif name == "footer" and "colophon" in el["cls"]:
+            sec, chap = "head and shell", None
+        void = name in _KR_VOID or tok.endswith("/>")
+        if "data-specimen" in attrs and not void:
+            spec, spec_floor, el["root"] = attrs["data-specimen"], len(stack), True
+        if FRAME_ATTR_KR in attrs:
+            el["skip"] = "kit"
+            rec["left_out"]["kit_frames"] += 1
+        elif el["skip"] != "kit":
+            if "code-root" in el["cls"] or name in _KR_SKIP:
+                el["skip"] = "code"
+            elif name == "svg":
+                el["skip"] = "svg"
+            elif name == "foreignobject" and el["skip"] == "svg":
+                el["skip"] = None
+        stack.append(el)
+        if el["skip"] == "kit":
+            el["state"] = (None, False)
+        else:
+            ls = _KR_DECL.findall(attrs.get("style", ""))
+            own = ls[-1] if ls else (attrs.get("letter-spacing") if el["skip"] == "svg" and "letter-spacing" in attrs else None)
+            el["state"] = state_of(stack, own)
+        if void:
+            stack.pop()
+        elif name in _RAW:
+            end = re.compile(rf"</{name}\s*>", re.I).search(page, pos)
+            stop = end.start() if end else len(page)
+            out.append(page[pos:stop])
+            pos = stop
+    new = "".join(out)
+    rec["bytes"] = len(new.encode()) - len(page.encode())
+    rec["faults"] = sorted(set(rec["faults"]))
+    rec["written_out"] = sorted(set(rec["written_out"]))
+    return new, rec
+
+
+FRAME_ATTR_KR = "data-oa-page-frame"   # app_plates.FRAME_ATTR: the kit's page frames, drawn and wrapped by the kit
+
+
 def place_photos(page):
     """Chat 10 (P4-5, contract C1): one rule per photograph the page names, in <style id="oa-photos"> in the head, which draws
     it through every <img data-oa-photo> that names it (CSS content replacement, no script). Each photograph's data must sit
@@ -4105,6 +4515,8 @@
             R.note(msg)
 
     css = (SHELL / "guide-shell.css").read_text()
+    if not getattr(args, "no_kr", False):
+        css += KR_CSS   # Apply 3b, stage 3 (B26): the span's style, beside the shell's own
     js = (SHELL / "guide-shell.js").read_text()
     if not getattr(args, "no_weight_pass", False):
         js = js_min(js)   # Apply 1: the script's comments stay in its file
@@ -4309,6 +4721,13 @@
         bi = page.find(">", page.find("<body")) + 1
         page = page[:bi] + app_sprite + page[bi:]
     page, n_whole = keep_ids_whole(page)   # D2-975
+    # Apply 3b, stage 3 (B26): the pair after r in every title, section and figure line, last of the passes that add markup
+    kr_em = {k: float(v) for k, v in re.findall(r"--oa-type-(title|section|figure)-letter-spacing:\s*(-?[\d.]+)em", tok_css)}
+    kr_record = None
+    if len(kr_em) == 3 and not getattr(args, "no_kr", False):
+        page, kr_record = pair_after_r(page, css, kr_em, literal=not getattr(args, "kr_tokens_only", False))
+        for f in kr_record["faults"]:
+            R.warn("pair after r", f)
     if tokens.final:
         unread = [n for n in unread if n not in sprites.parity(tokens)]
         if unread:
@@ -4389,6 +4808,8 @@
         "skip_links": {"over": SKIP_SPEC_OVER, "skip_this_specimen": list(SKIP_SPEC), "skip_to_failure": [{"specimen": a, "to": b} for _, a, b in SKIP_TO]},
         # chat 10 (P4-5): each photograph the page carries once, its uses and the plates that show it
         "photographs": photo_rec,
+        # Apply 3b, stage 3 (B26): the pair after r, spans by style, by section and by specimen, and what the pass left out
+        "pair_after_r": kr_record,
     }
     rep_path = out_path.with_name(out_path.stem + "-Build-Report.json")
     rep_path.write_text(json.dumps(report, indent=1, ensure_ascii=False))
@@ -5701,6 +6122,8 @@
     ap.add_argument("--no-c1", action="store_true", help="chat 13b (DR-331): build without C1's four steps (3a, 3b, 3c, 3d), the proof's "
                                                          "other page (they change no pixel)")
     ap.add_argument("--chart-method", choices=guide_charts.METHODS, help=f"Phase 3: how charts are drawn (default {guide_charts.DEFAULT_METHOD})")
+    ap.add_argument("--no-kr", action="store_true", help="Apply 3b (B26): build without the pair after r, the proof's other page")
+    ap.add_argument("--kr-tokens-only", action="store_true", help="scratch measure: only lines that name a style's letter-spacing token")
     ap.add_argument("--app-plates", help="chat 11: the folder of the application kit's plates (default work/build/app-kit/plates)")
     args = ap.parse_args()
     if args.sprite_root:
```
