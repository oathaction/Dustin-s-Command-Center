# Apply 3b: Engineer G's notes (EG)

Oath & Action Brand Guide, Edition 06. December 29, 2026. Engineer G holds B26 on the guide's own page and in its plates: the pair after r in the title, section and figure styles (DR-466, DR-505, D5-757). Stage 3, step 1 is a scratch prototype and this report. Nothing in the project tree changes in step 1 but this file.

Scratch: `/tmp/claude-0/s/430769914178/scratchpad/a3b/EG/`.

## Status

- 21:32 UTC: run started. Read so far: the brief whole, rules 1 to 20 of the first sitting, the role file, DR-466, DR-483, DR-505, D5-757, R15 whole, Spec 17, findings FE2-05 and FE8-02. Next: the editor's K1 to K3, Engineer S's notes, then `guide_build.py` and the generators. No scratch copy made yet. No browser opened.
- 21:37 UTC: scratch copy of 42d25494 made at `a3b/EG/proj/oath-and-action-v6-brand-guide/` (atlas extract copied, `node_modules` linked, the two board folders in). Its unchanged strict build: 0 warnings, 15,659,813 bytes (`a3b/EG/out0/guide.html`), the brief's figure. Read: the editor's K1 to K3, the build's `process_fragment`, `plate`, `keep_ids_whole` and `build`, the kit hook `app_plates.py`. Survey tools in `a3b/EG/tools/`. Leaning to a pass in `guide_build.py` over the assembled page, since `picture_words()` reads a specimen's words before the page is joined and a span inside a word would split it there. Next: the helper's code in the scratch copy. No browser opened.
- 21:57 UTC: **the prototype builds.** The helper is one pass, `pair_after_r()`, in the scratch copy's `guide_build.py`, called after `keep_ids_whole()`; the span's style is five lines in the scratch copy's `guide-shell.css`. First figures, before any browser: 81 spans on the guide's own lines, the page at 15,662,304 bytes, 2,491 over 15,659,813. With only the lines that name a style's letter-spacing token: 60 spans, 1,945 bytes. The text diff between the base page and the prototype page shows the build time and no other word. The self-test: 44 of 45 scenarios, one expectation reads a chapter title's markup. The strict build: 67 warnings, every one the kit's plates being older than `guide-shell.css`. Unit tests of R15's item 2: `a3b/EG/tools/unit.py`, 38 of 38. Half done: the browser probe (`a3b/EG/tools/probe.cjs`, not yet written), which waits for the gate. No browser opened.
- 22:06 UTC: the span's style moved out of the scratch `guide-shell.css` and into the build (`KR_CSS`), after the strict build named 67 stale kit plates for the shell file. Now: strict build 0 warnings, the same 15,662,304 bytes; `--no-kr` gives 15,659,813, the base to the byte. The scratch shell file is the tree's again. The prototype is saved as `a3b/EG/patch/20261229_EG-Step-1-guide_build.patch` (a `diff -u` of the tree's `guide_build.py` against the scratch copy's; 460 lines), with the unit tests in `a3b/EG/tools/unit.py`. Contracts C1 to C3 are written. The gate has read "WAIT: 2 browsers open" on six calls since 22:00. Next, on "OK to open one": `a3b/EG/tools/probe.cjs` on `out0` and `out1` at 1440 and 390 px (the true reach by computed style, each line's wrap and box, R15's display, name, copy, find and text spacing rows). No browser opened yet.
- 22:16 UTC: **the browser probe ran** (gate "OK to open one" at 22:08; one browser, closed at 22:13). Results are under "Reach and bytes" and "What breaks": the reach matches the computed truth (83 pairs in the three styles, 81 wrapped, 2 left out on purpose); two plates of Rule 04.8 wrap differently; no line leaves its box. Raw data: `a3b/EG/probe1/probe.json`, read by `a3b/EG/tools/analyze.py`. Still to run, each waiting for the gate: `a3b/EG/tools/ax2.cjs` (names and copied text, base beside prototype) and the guide check's clean demo in the scratch copy. If a restart ends the run here, step 1's report is whole but for those two.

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

(being written)

## Not tested

(being written)
