# Apply 3b: Engineer P's notes (B26 in the kit, stage 3)

Oath & Action Brand Guide, Edition 06. December 29, 2026. Engineer P (EP), a fresh run for stage 3. Step 1 is a scratch prototype and this report. Step 1 changes nothing in the project tree but this file.

Scratch: `/tmp/claude-0/s/430769914178/scratchpad/a3b/EP/` (the copy of the tree at 42d25494 is its `proj/`).

## Status

- 21:32 UTC. Run started. Brief read whole (Part 3 is the task). Nothing built yet. Next: the role file, R15, Spec 17, Engineer K's notes, then the renderers.
- 21:37 UTC. Read: the brief, rules 1 to 20, the role file's head, DR-466, DR-483, DR-505, D5-757, FE8-02, FE2-05, FE8-14, Spec 17, R15 whole, Engineer K's Status, Contracts and Tested. Scratch copy made (`git archive 42d25494` of `work/build`, `work/boards/phase-2`, `work/boards/phase-3/round-0/palettes`, `work/research`, `work/handoffs`, `work/ledger`, `brief`; the atlas extract copied; `node_modules` linked): `a3b/EP/proj/oath-and-action-v6-brand-guide/`. The shared function `pair_r()` is written in the scratch `app-kit/lib.mjs` and passes my first cases (`a3b/EP/t_pair.mjs`). No build yet, no browser opened. Next: the report renderer (word space, pair, run reader, "Page N as text"), then `print-piece.mjs`, `slide-deck.mjs`, `pdf_tags.py`, then the screens.
- 21:44 UTC. **The prototype is typed in the scratch copy and every file parses** (`node --check`, `py_compile`); nothing in the tree is changed. In scratch: `lib.mjs` (`pair_r()`, `pair_unwrap()`, `plain_words()`, `PAIR_TRACK`, `KERN_SEL`); `report-page.mjs` (the word space on nine styles, `.rp-t.rp-tab{word-spacing:0}`, the pair in `T()`, the run reader's join, "Page N as text" unwraps the pair's span, the kerning list for the reading PDF); `print-piece.mjs` (the word space on the report's styles and on `sdisplay`, `sdisplaym`, `sheads`, `tdisplay`; the pair in `T()` for the report's title, section and figure styles and for `sdisplay`, `sdisplaym`, `tdisplay`); `slide-deck.mjs` (the word space and the pair on `display`, `title`, `figure`; `.sd-date{word-spacing:0}` on the ask slide's date lines); `print-parts.mjs` and `tools/pdf_tags.py` (`--kern`, the new step `kern_actual()`, R15's item 5); the screens: `web-page.mjs`, `web-site.mjs`, `atlas-page.mjs`, `document.mjs`, `share-image.mjs`, `social-post.mjs`, `social.mjs`, `video-frame.mjs` (one `pair_r()` call at each title, section and figure line); the readers that walk text nodes: `kit-frame.mjs` (`view_facts`), `video-frame.mjs` (`frame_facts`), `oa-app.mjs` (`page_facts`, `headline_breaks`). **No build yet:** the gate has read "WAIT: 2 browsers open" on each of five calls since 21:40 UTC. My build script is `a3b/EP/kb.sh <label> <ids>` (gate, lock, `--out`, `--exports` and `--plates` all under `a3b/EP/x/`). Next, when the gate opens: A44, A03, then A45 to A49 each alone, then the screens' orders.
- 21:47 UTC. Still no build: the gate read "WAIT" on eleven calls (two or three browsers open, load 3.3 to 5.4). Done while waiting, with no browser: every content file's `render()` run in scratch (`a3b/EP/static.mjs`), which counts the pair's spans by piece before a page is drawn; R15's markup test written and run on those renders (`a3b/EP/r15_markup.py`: 258 spans, 0 faults); R15's reading PDF test written (`a3b/EP/r15_pdf.py`) and run on today's approved files; the baseline line widths read from the closing run's own measures (`a3b/EP/lines.py` on `S/closeout/a44/facts.json`). The Contracts section below is written from the scratch code as it stands.

## Contracts

All of this is the scratch prototype (`a3b/EP/proj/.../work/build/app-kit/`). Step 2 types the same into the tree.

### The helper

One function in `lib.mjs` carries the pair for every renderer:

```js
export const PAIR_TRACK = { title: -0.03, section: -0.025, figure: -0.03 };
export function pair_r(html, style)   // style: 'title' | 'section' | 'figure', or a tracking in em (a print style's own)
```

- **What it writes.** Spec 17's span, exactly: `hou<span style="letter-spacing:0;margin-right:-0.025em">rs</span>`. The match is `r+\p{L}` (a lowercase r, a doubled r whole, then one letter). The span has one attribute, `style`, with `letter-spacing` and `margin-right` alone: no class, role, `aria-*`, `lang`, `title`, `id` or `!important`. It stays `display: inline` (no rule names it).
- **Why a style and not a class.** A class needs a rule in every renderer's style block, and a rule added to a shared block moves the bytes of every export that block serves, pair or no pair. The inline style moves an export only where a pair is drawn, so an export with no pair stays byte for byte. It is also the form the editor's K2 describes, so K2 stands as written.
- **Where it reads.** The text between tags and outside character references (`split(/(<[^>]*>|&[#\w]+;)/)`), so `&rsquo;`, `&larr;` and `&nbsp;` are never cut, a pair never spans a tag boundary (`r</b>e` stays), and an r before a soft hyphen stays (U+00AD is no letter).
- **Where it does not reach.** (a) The words of a label's box set inside a display line (`sd-chip`, `rp-chip`, `pp-chip*`, `*-illus`): the function skips the whole element, since the box sets the label style. (b) Any value that is not drawn markup: it is called only inside each renderer's text function, on the string that becomes the block's inner markup. Alts, `aria-label`s, titles, ids, manifest lines, the `.pptx` runs (`deck.push()` takes the words before the call) and "Page N as text" never pass through it.
- **Order.** In `report-page.mjs` and `slide-deck.mjs` the apostrophe's helper `apos()` runs first and `pair_r()` second, last before the block is written, so "chart’s" reads `cha<span …>rt</span><span class="rp-apos">’</span>s`.
- **For a reader in the page.** The pair's span is found by `span[style^="letter-spacing:0;margin-right:"]` (`KERN_SEL` in `lib.mjs` adds the two apostrophe classes). Each of the kit's text walkers that records runs of words carries one small function, `kjoin(n, t)`, typed the same in each (a walker runs in the page and closes over nothing): `report-page.mjs` `page_facts` and its crops' run reader; `kit-frame.mjs` `view_facts`, which the print pieces, the slides and the cards use; `video-frame.mjs` `frame_facts`; `oa-app.mjs` `page_facts`. It joins a piece to the run before it when only kerning spans stand between the two text nodes, with a space only where the pieces' own text holds one, and takes the piece's boxes into the run's, the no-break space that ends a line after a span among them, on a face turned 180 degrees too. A run, its boxes, the alt check and the facts a plate records then read exactly as they did before the span: every build's count of word runs is stage 2's. In `report-page.mjs` `page_facts` it joins the apostrophe's pieces as well and replaces FE8-14's own join there; everywhere else it joins the pair's pieces alone, so the slides' apostrophe pieces stay the separate runs they are today. The walkers that read letter by letter (line widths, baselines, overflow) need no change. Three more readers changed: the brief's crop box skips the pair's span (an inline box stands taller than a tight line and moved a crop's edge by 11 px); `oa-app.mjs` `headline_breaks` reads the sample page's headline across its text nodes; `social.mjs` `FIT_RE` lets a figure's markup hold the span. And `tools/atlas_test.py` reads a page with the pair's spans taken out, since its `text()` puts a space at every tag boundary.
- **"Page N as text"** (`report-page.mjs`, `words_block`): `.rp-apos` and the pair's span are both replaced by their text before `normalize()`.
- **The reading PDF, R15 item 5.** `tools/pdf_tags.py` takes a new flag `--kern '<json list>'` and a new step `kern_actual()`: each `/H`, `/H1` to `/H6` or `/P` that holds a kerning span (a structure kid whose whole text is r, or a doubled r, and one letter, or an apostrophe alone) and whose letters are one of the list's takes that entry as its `/ActualText` (white space collapsed, a no-break space as a space, no soft hyphen). It runs after `heading_actual()` and before `line_spaces()`. An element that already has `/ActualText` keeps it if it reads the same and is reported if it differs (`kern_actual_differ`); an entry no element matched is reported (`kern_actual_missing`). The spans' own `/NonStruct` elements take nothing. The list is each renderer's `KERN`: the source words of every block `T()` drew with a kerning span (the pair's or the apostrophe's), taken from the markup before any span by `plain_words()` (a label's box set off by a space, a mark that stands for a word read as that word), blocks hidden from a screen reader left out. `print-parts.mjs` `reading_pdf()` passes it as `o.kern`.

### Reach: which styles and which lines

**The word space, +0.025 em (print only: three renderers).**

| Renderer | Styles that take `word-spacing:0.025em` | Out |
|---|---|---|
| `report-page.mjs`, `STYLES` (rule: `face === 'it' && size >= 32`) | `display` 69, `cover` 59, `headxl` 44, `headline` 32, `numeral` 264, `figxxl` 198, `figxl` 99, `figl` 66, `figm` 48 | `h3` 20, `h4` 14, every Inter and Lora style. `.rp-t.rp-tab{word-spacing:0}` holds page 16's date block and page 17's month |
| `print-piece.mjs` | The same nine from `STYLES` (it draws `headline` on the explainer), and on the sign scale `sdisplaym` 272, `sdisplay` 192, `sheads` 40, `tdisplay` 90 | Every Inter sign style; the poster's date is `sinfol`, Inter 700, and is untouched |
| `slide-deck.mjs`, `STY` | `display` 120, `title` 80, `figure` 288 | `body`, `caption`, `label`, `footer`; `.sd-date{word-spacing:0}` on the ask slide's date lines |

**The pair after r (every kit renderer that sets a title, section or figure line).**

| Renderer | Lines that take the pair, with the margin | Left out |
|---|---|---|
| `report-page.mjs` `T()` | Every block whose style's token is title, section or figure (`takes_pair`): `display`, `cover` (-0.03); `headline` (-0.025), `headxl` (-0.03); the five figure styles (-0.03). Page 16's date block takes its own -0.032 | `h3`, `h4`, `quote*`, every Inter style |
| `print-piece.mjs` `T()` | The same styles from `STYLES`; `sdisplay`, `sdisplaym` (-0.03), `tdisplay` (-0.025) | `sheads`: set at H4's tracking, -0.005 em |
| `slide-deck.mjs` `T()` | `display` (-0.03), `title` (-0.025), `figure` (-0.03) | The notes page's `h2`, `h3` (48 px, no tracking) |
| `web-page.mjs` | `.wa-h1` (title) | `.wa-h2` (H3) |
| `web-site.mjs` | The article's and About's `.ws-h1` (title); the Act page's `.ws-h1` (section); the home page's Atlas `h2` (section); `.fig` in the count and the fact (figure) | `.ws-h2`, `.ws-h3`, card heads (H3, H4) |
| `atlas-page.mjs` | `.wa-t1` on the loop, reform and how-to-read pages (section) | **The register's `h1` (A13, `.wa-rband .wa-t1`): see Requests, 1** |
| `social-post.mjs`, `social.mjs`, `document.mjs` | `.sp-hl`, `.so-hl` (title, 110 px); `.sp-fig`, `.so-fig` (figure); `.so-step`, the banner's and header's lines, `.so-q` (section) | The label and text styles |
| `share-image.mjs` (and `substack.mjs` through it) | `.sh-hl` (title); `.ss-hl` (section) | The kickers (H3) |
| `video-frame.mjs` | `.vf38-q.title` and `.vf38-q.section`: the question, the step, the chart's question | `.vf38-tag` (H3), captions, name plates |
| `email.mjs`, `substack.mjs`'s post body, `favicon-set.mjs` | none: they set no title, section or figure line | |

## Status, continued

- 22:05 UTC. **First build done: A44 in scratch (22:00 to 22:01 UTC, gate "OK to open one", under the lock), exit 0:** 0 faults on all 20 pages, every block on its baseline within 0.1 pt, craft clean, the same count of blocks and word runs on every page as stage 2's closing run, the reading PDF PDF/UA-1 compliant by veraPDF, the press PDF with 0 preflight faults. 18 of 20 page proofs moved (pages 5 and 10 did not), with both PDFs. Page 12's second line measures 417.12 pt on 418 (Spec 17 said 417.1). **Two faults of my prototype found in that build and fixed in scratch, not yet rebuilt:** (1) the crop of a part (`p01-masthead`) grew 11 px taller, since the crop's box read the pair's span as a box of its own; the box now skips it. (2) The crops' run reader did not join the pair's pieces, so two crops' alts gained broken runs ("14 to 18 run(s) the alt did not carry"); it now joins them, and every reader's join also takes the space that ends a line after a span, so a run's box is what it was. Waiting on the gate for the second A44 build, then A03, A45 to A49, then the screens.
- 22:13 UTC. **Chapters 24 and 25 built in scratch, each piece alone, each after the gate's "OK to open one", each under the lock: A44 (twice), A03, A45, A46, A47, A48, A49, all exit 0 with 0 faults; chapter 20 (A04 to A10, A50) exit 0 with 0 faults.** Logs `a3b/EP/x/log/kit-*.log`, exports `a3b/EP/x/exports/phase-4/`, working folders `a3b/EP/x/out/`, plates `a3b/EP/x/plates/`. Every build's log reads as stage 2's closing log but for the widths B26 adds (the poster's and the slides' line ends) and one Newsprint share (page 15, 93.3 to 93.4). Print: 37 of 45 exports moved, 8 the same (pages 5 and 10, the explainer's back, the letterhead's four files, the `.pptx`). Chapter 20: 15 of 38 moved (the Act and article pages, six captures and the HTML each, and the share preview), 23 the same. The two HTML exports with their spans taken out are byte for byte the exports at 42d25494. The six reading PDFs: every heading and paragraph that holds a kerning span has `/ActualText`, veraPDF compliant in each build's own check, and the word lists by `pdftotext` and `pypdf` match 42d25494's exactly. **Three more faults of my prototype found and fixed in scratch after these builds** (the readers, never the drawing): the join's box on a face turned 180 degrees (the tent's flat sheet), the join reaching the slides' apostrophe pieces (it now joins the pair's pieces alone outside `report-page.mjs`, so the slides' runs stay as they were), and a label's box read without its space in a block's source words. A47 and A49 are to be built again for their facts. Waiting on the gate (two browsers open) for chapter 21, then 16, 22, 23 and the two samples.
- 22:23 UTC. Chapter 21 built in scratch (22:15 to 22:18 UTC): every page 0 faults, but **the atlas test failed 18 rows and its self-test failed** (kit exit 1). Cause: `tools/atlas_test.py` reads a page's words with `get_text(" ")`, which puts a space at every tag boundary, so the span inside "rises" and "further" cut the stored names it compares. Fixed in the scratch `atlas_test.py` (the page is read with the pair's spans taken out); run again on the same built pages with no browser: **1,408 PASS, 0 FAIL, self-test PASS, 41 plants**. Chapter 21's exports: 13 of 26 moved (the loop index, loop R18 and reform R-23 pages), 13 the same; the three HTML pages equal 42d25494's with their spans out. **One line break moves:** on the loop page at 390 px (`text-wrap: balance`) the title's second line takes "lowers" from the third (line widths 205.6 and 281.0 px before, 300.8 and 187.6 after); the block stays four lines. A47 and A49 built again with the final readers (22:21, 22:22 UTC): the slides' word runs are stage 2's exactly, and the tent's flat sheet measures right. Chapter 23's two S95 steps ran in scratch; `kit 23a` is building. Still to build: 23b, A21, chapter 22, A01 and A02; chapters 20 and 21 once more with the final readers if time allows (their drawings do not depend on the readers).

## Results so far (22:23 UTC, kept current in case a restart ends the run)

Pages to watch, measured from each build's own facts (`a3b/EP/lines2.py`, stage 2's closing folder `S/closeout/<id>/facts.json` against `a3b/EP/x/out/<id>/facts.json`):

| Line | Box | Before | After | To spare |
|---|---|---|---|---|
| Brief, page 12, line 2, "with the results still to check." | 418 pt | 412.30 | 417.12 | 0.88 pt |
| Brief, page 3, three lines | 418 pt | 380.40, 293.05, 238.86 | 385.22, 297.07, 240.47 (each but the last counts its closing no-break space) | 32.8 pt on the widest |
| Brief, page 6, two lines | 504 pt | 280.33, 272.61 | 283.88, 274.81 | 220 pt |
| Brief, cover title; pages 4, 8, 14 | 504 pt | widest 455.58 (page 8, "What does the") | 460.75 | 43.2 pt |
| Brief, page 9, line 2, "a chart’s record can show." | 418 pt | 371.82 | 377.46 | 40.5 pt |
| Brief, the widest display line of all: page 7, "before free hours begin." | 504 pt | 462.87 | 470.19 | 33.8 pt |
| Poster, line 2, "90 seconds." | 1,536 pt | 1,512.47 | 1,519.27 | 16.7 pt |
| Explainer's headline, one line | 504 pt | 383.22 | 386.44 | 117.6 pt |
| Tent's message, "Write your name", one line | 720 pt | 663.57 | 673.36 | 46.6 pt |
| Slides, the content slide's title, line 2 | 1,396 px | 1,305.61 | 1,324.55 | 71.5 px |
| Slides, the ask slide's step, line 2 | 1,584 px | 1,541.06 | 1,553.06 | 30.9 px |

No display line wraps or gains a line in chapters 24 and 25.

**The largest finding (22:27 UTC): Spec 17's span stops `text-wrap: balance`.** In Chromium 159 an inline box with a margin turns the balancer off for its whole block, and the block falls back to first-fit lines. Proved on the video's end frame step (`a3b/EP/balance_test.cjs`, `carrier_test.cjs`, one browser each, on `a3b/EP/x/out/a38/edit-1920-end-clean.html`): with no span, or a span with `letter-spacing:0` alone, the step breaks "Comment on / the American / Community Survey / by January 4, 2027."; with `margin-right` on the span (alone or with `letter-spacing:0`) it breaks "Comment on the / American / …". Four kit pieces break a line at a new word today for this reason: the loop page's title at 390 px (A14), the steps sequence's sixth slide (A35), the video's end frames at both sizes (A38) and the TikTok photo set's first photo (A40). Print is clear: no display line in chapters 24 and 25 breaks at a new word, since their lines are set by the words module or fit on one line. Measured in the same test, pen to pen at 56 px ("Survey", tracking -0.03 em, 1.68 px): r to v 21.27 px today, 22.94 with the Spec's span or with `letter-spacing:0` alone (the font's own), 22.02 with a span round the r alone; v to e 29.13 today, 30.11 with the Spec's span (the boundary drops the pair's own kern of 0.98 px), 31.78 with `letter-spacing:0` alone. This goes to the main session as Requests, 2, and Engineer G should read it: the guide's own headings balance too.
- 22:28 UTC. Built since: `kit 23a` (A30 to A37), `kit 23b` (A38 to A41, A43), `kit 16` (A21): all exit 0, 0 faults, logs equal to stage 2's but for three shares by 0.1. `kit 22` is building; A01 and A02 follow.
- 22:30 UTC. A correction to my own lines above: three of them carried a time I had reckoned and not read from the clock (22:24, 22:31 and 22:34). They now read 22:23, 22:27 and 22:28, from the builds' own log times (`a3b/EP/x/log/run.log`). `kit 22` ended at 22:29 UTC, exit 0, 0 faults.
- 22:36 UTC. **Every chapter's order has been built once in scratch** (16, 20, 21, 22, 23 with its two S95 steps, 24, 25, then A01 and A02), every build after the gate's "OK to open one" and under the lock, every one exit 0 with 0 faults at its last build. Built again with the final scratch code: A44 (22:31 UTC; its reading PDF now takes 17 `/ActualText`, one for each of the 17 blocks that hold a kerning span), chapter 21 (22:35 UTC: **the atlas test 1,408 PASS, 0 FAIL, self-test PASS** inside the kit's own run), and chapter 20 (building now). All 220 exports of 42d25494 are built: **119 moved, 101 the same** (moved: 102 PNG, 3 WebP, 5 HTML, 9 PDF). Ten of the moved exports break a line at a new word, all from the balance fault. Still to run: R15's browser rows on the HTML exports, `export_checks.py`, `check-dimensions.py`.
- 22:45 UTC. **Step 1 is done; the report follows.** After the last builds: R15's browser rows pass on the five HTML exports that hold a pair; `export_checks.py` 169 of 169 views; `check-dimensions.py` exit 0; veraPDF PDF/UA-1 compliant on six reading PDFs and not on the LinkedIn document, as at the start (G4-07); a strict page build in scratch with the scratch plates weighs 15,674,462 bytes. The prototype is saved as a patch, `a3b/EP/patch/20261229_EP-Step-1-App-Kit.patch` (17 files, a `diff -u` against 42d25494's `app-kit/`). **It lives in scratch alone and a restart can clear it; this file is written so step 2 can type it again without the patch.** The scratch tree's `app-kit/plates/` now holds the prototype's plates (42d25494's are kept in `a3b/EP/x/page/plates-at-42d25494/`). Nothing in the project tree changed but this file (`git status`). I wait for "stage 3 open".
- 22:47 UTC. Report written and read through once against the measures. No kit build of mine is running and no browser of mine is open (checked by process). Run ended; I hold nothing open.

## Reach and bytes, measured

Every figure is against the exports at 42d25494 (the scratch copy's own `work/build/exports/phase-4/`, 220 files without the manifest), by SHA-256 (`a3b/EP/moved.py`; the list by file is `a3b/EP/x/moved.txt`, the pixel boxes `a3b/EP/x/cmp-all.json`).

**Exports: 119 moved, 101 the same, of 220.** By kind: 102 PNG, 3 WebP, 5 HTML, 9 PDF.

| Order | Moved | Same | Which moved |
|---|---|---|---|
| Chapter 24 (A44; A03 draws a plate and no export) | 20 | 2 | 18 page proofs, the reading PDF, the press PDF. Pages 5 and 10 hold no display line with a space or a pair |
| Chapter 25 (A45 to A49) | 17 | 6 | The explainer's front and grid proofs and both PDFs; the slides' five pictures and PDF; the poster's proof and both PDFs; the tent's two proofs and both PDFs. The same: the explainer's back, the letterhead's two proofs and two PDFs, the `.pptx` |
| Chapter 16 (A21) | 4 | 3 | Two storyboard frames, each with its safe-area twin |
| Chapter 20 (A04 to A10, A50) | 15 | 21 | The article page and the Act page (six captures and the HTML each; the Act page's `.ics` is the same), the share preview. The home page, the About page, the menu and the favicons are the same |
| Chapter 21 (A11 to A20) | 13 | 13 | The loop index (two captures, HTML), loop R18 and reform R-23 (four captures and the HTML each). The atlas home, the register and how-to-read are the same |
| Chapter 22 (A22 to A29) | 1 | 24 | The Substack share image |
| Chapter 23 (A30 to A43) | 40 | 32 | The X header; two one-figure cards; five carousel slides; the story; one share image; 19 of the video's 40 frames (the title and end frames with their clean and safe-area twins, and the title-safe-width builds); four YouTube pictures; three TikTok photos; four LinkedIn pictures |
| The two samples (A01, A02) | 9 | 0 | The card; the sample article's eight captures |

- **The five HTML exports differ from 42d25494's by their spans alone:** with the spans taken out each is byte for byte the old file. 8 spans in all, 479 bytes (59 or 60 a span): Act page 2, article 1, loop index 1, loop R18 3, reform 1.
- **Every export with no title, section or figure line that holds a pair, and no print display line, is byte for byte the same,** the letterhead's press PDF and reading PDF among them (so a press PDF built in another `--out` folder can still match to the byte).
- **Where the pictures moved** (`a3b/EP/boxproof.py`, the changed pixel boxes against the kit's own boxes of the runs that moved, 6 px of grace): of 105 moved pictures, 88 have every changed box inside a display line that moved; 16 are video twins whose view the facts do not hold (the clean and safe-area copies of frames that pass); 1, the ask slide, has one box that reaches past the line's words, since the "Illustrative" box after "H.99011" rides its line 10 px to the right.
- **The PDFs, page by page at 96 dpi** (`a3b/EP/pdfcmp.py`): explainer, page 1, one box (the headline); poster, 13 boxes (the headline's two lines and the three agenda heads); tent, the two messages; slides, 5 of 11 pages, the titles. The words are the same in every one by `pdftotext`.
- **Spans by piece** (each content file's `render()`, `a3b/EP/static.mjs`; a web page's are in its HTML above): A44 66, A47 26, A39 32, A38 30, A21 12, A40 12, A41 12, A37 10, A32 8, A35 8, A30 6, A33 6, A45 6, A49 6, A03 4, A31 4, A36 4, A27 3, A01 2, A09 1.
- **On the guide's page: 233 spans and 14,649 bytes from the kit's plates.** A strict build of the scratch copy with the scratch plates and the phase 4 generators run again: 15,674,462 bytes against 15,659,813. With Engineer G's 2,491 the page would stand near 15,676,953, about 323,000 under 16 MB. That build exits 1 on nine warnings that are my prototype's order of work and not B26's: A45, A46 and A48 were drawn before my last reader fix ("older than its inputs"), and A27 holds a lockmark symbol in another written form, since I built into an empty plates folder (the kit keeps a symbol's first written form, `kit-frame.mjs` line 607; 90 bytes a plate). Step 2's one run of every order in the tree clears both.
- **The plate files:** of 46 plate files, 23 change in what they draw (265 spans among them, before the page shares the frames that are alike); the other 23 change in their `inputs` hashes and `written` time alone (the atlas plates in their test's time too). Of the 12 plate style files, 3 change, for the word space: `print-piece.css` +273, `report-page.css` +218, `slide-deck.css` +88 bytes. So every kit plate is drawn again in step 2, since `lib.mjs` is an input of each.

## What breaks

**1. `text-wrap: balance` stops in any block that holds the span (Requests, 1).** Ten exports break a line at a new word: the loop R18 page at 390 px, light and dark (A14); the carousel's slide 6 (A35); the video's end frame at both sizes with its clean and safe-area twins, six files (A38); the TikTok set's photo 1 (A40). Measured: A38's step at 1920, line 1 645.4 to 828.0 px and line 2 671.4 to 492.2; A40's photo 1, 474.0 to 704.2 and 643.1 to 416.2; A35's slide 6, 712.7, 754.8, 871.6 to 868.1, 807.2, 669.5; A14 at 390 px, 205.6 and 281.0 to 300.8 and 187.6. No block gains or loses a line and no fault is raised; the kit has no check that reads a balanced block's breaks. The other balanced headlines that hold a pair (the article, the Act page, the reform page, the loop index, the cards) keep their breaks today only because first-fit and balance agree on them.

**2. Print: nothing breaks.** Every line of Spec 17's "pages to watch" fits (the table under "Results so far"): page 12's second line has 0.88 pt, the poster's second line 16.7 pt. No display line in chapters 24 and 25 wraps, gains a line or breaks at a new word; every block sits on its baseline within 0.1 pt; craft clean on all 20 pages; 0 preflight faults in each press PDF. Two things to know when reading a measure: a line that ends on a pair reads one tracking wide (the span's margin lies outside the letters' box), and a line that ends on the brief's no-break space counts that space and its word space.

**3. Checks that failed on the prototype's first builds, each mended in scratch and built again clean.**

| Check | What failed | The measure | The mend |
|---|---|---|---|
| The atlas test, inside chapter 21's kit run | 18 rows of T1 and the self-test: a record's stored name was not found after its chip | `text()` reads "r i ses" for "rises" | `atlas_test.py` reads a page with the pair's spans out: 1,408 PASS, 0 FAIL, self-test PASS |
| The brief's part crops | `p01-masthead` grew from 723 by 327 to 723 by 338 px | The span's inline box hangs 11 px under the cover title's tight line | The crop box skips the pair's span: 723 by 327 again |
| The crops' alt | "14 run(s) the alt did not carry" became 18 on `p05-photo`, 5 became 7 on `p18-table` | The run reader cut words at the span | The reader joins the pieces: 14 and 5 again |
| The tent's flat sheet, facts alone | "Write your name" read -56 pt wide | The join's box on a face turned 180 degrees | The box is merged by its two ends: 673.36 pt |
| The slides' facts | The content slide's apostrophe pieces merged into one run, where stage 2 holds four | My join reached `.sd-apos` | Outside `report-page.mjs` the join takes the pair's pieces alone: the runs are stage 2's |
| The slides' reading PDF | `kern_actual_differ`: "H.99011Illustrative" against the heading's "H.99011 Illustrative" | A label's box read without its space in the block's source words | `plain_words()` sets a label's box off by a space: no difference reported |
| `pdf_tags.py`, the brief | 19 `/ActualText` written where 17 blocks hold a span | The step took any heading with a structure kid and the same letters | It takes only an element that holds a kerning span: 17 |

**4. No fault the kit raises stands at the end:** every order exit 0 with 0 faults; `export_checks.py` 169 of 169 views; `check-dimensions.py` exit 0; veraPDF PDF/UA-1 compliant on the six reading PDFs (the LinkedIn document is not, as at the start). Each build's log reads as stage 2's but for the widths B26 adds and four shares that move by 0.1 (the brief's page 15, the video's end frame, the YouTube banner, a LinkedIn capture).

**5. Words in the tags: none joined, none split.** In each of the six reading PDFs the word list by `pdftotext` and by `pypdf` is 42d25494's exactly (the brief 2,545 words). Every heading and paragraph that holds a kerning span carries `/ActualText` (brief 17, slides 5, tent 2, explainer 1, poster and letterhead 0); no span element carries `/ActualText`, `/Alt` or `/Lang`. The two headings the accessibility lead found without one in today's brief ("a chart’s record…" and "What the units can’t show") now carry theirs. One report line to clear in step 2: the explainer's list names "Open primaries", a block of its grid view, which the reading PDF does not print (`kern_actual_missing`); the list will be scoped to the faces printed.

**6. The strict page build** warns as "Reach and bytes" says, for my order of work.

## Requests

1. **Main session, with the design director and the accessibility lead: the form of the span where a block balances.** Spec 17's `margin-right` turns `text-wrap: balance` off for the block in Chromium 159 (proved, with the measures, in the Status line of 22:27 UTC). The choices I can build:
   - **(a) Spec 17 as written, everywhere.** Ten exports break a line at a new word today, and any balanced headline that later holds a pair sets first-fit: the end frame's step reads "Comment on the / American / Community Survey / by January 4, 2027."
   - **(b) Spec 17 as written in print, and `letter-spacing:0` alone on the span in a block that balances.** Balance holds and no line break moves. The cost: the letter after the pair stands one tracking further off (at 56 px, v to e 31.78 px against 30.11 with the margin and 29.13 today). The editor's K2 clause would then say so.
   - **(c) Spec 17 as written in print, and no pair yet in a block that balances,** until a form is found that carries the tracking without a margin. I found none in this run: a span round the r alone keeps balance but opens the pair 0.92 px short of the font's own at 56 px, the loss Spec 17 names.
   I recommend (b) or (c) over (a), and the design director's eye on the four pieces chooses between them: the end frame's step is a measure the creative director set (B07). Print needs no ruling: it is clean as specified. **Engineer G should hear this:** its two plates that "wrap differently" (`s-04-8-correct` and `-failure`, a balanced block) are most likely this fault and not a near tie; taking the margin off the span in the page will show it.
2. **Main session: the register's `h1` (A13).** It is set in the section style under the desktop width and in H3 from it (`.wa-rband .wa-t1`), and an inline style cannot follow a style that changes with the width. Today's words, "The Register", hold no pair, so nothing is drawn wrong either way. The prototype leaves the block out. The other form is a class on this one block with a rule at each width, which moves the bytes of every atlas page's style. Say which.
3. **Design director: do dates set as figures take the pair?** Spec 17 holds them out of the word space and says nothing of the pair. The prototype gives it to them: page 17's month "January 2027" widens 0.82 pt (205.19 to 206.00 on its line), and page 16's date block would take its own -0.032 em as the margin; no other date in the kit holds a pair today.
4. **Main session: the commit step 2 compares with.** The tree's `renderers/email.mjs`, five email pictures and plate A29 have moved since 42d25494 (not by me). The email holds no pair, so my counts stand against 42d25494; step 2's proof needs the commit you name.
5. **Main session: the patch is in scratch alone** (`a3b/EP/patch/20261229_EP-Step-1-App-Kit.patch`, 92,515 bytes). If it should outlive a restart, it needs a place in the tree that only you can give it.
6. **For information, no ruling asked: the cost of the inline style.** The kit's span costs 59 or 60 bytes against the guide's 27 or so for a class, so the kit's 233 spans on the page weigh 14,649 bytes where a class would weigh about 7,000 less. A class would cost the proof that an export with no pair is byte for byte the same. DR-483 holds nothing back for size, so I kept Spec 17's form.

## For Engineer G and the editor

- Engineer G: the kit's spans arrive inside the frames already drawn, each with its own `style` attribute and no class; your pass must stay out of a frame, as your contract says. The selector for a guide check is `span[style^="letter-spacing:0;margin-right:"]`. Eight failure plates of chapters 23 and 25 that your pass wraps are drawn by my generators; they need no change from me.
- Editor: K2 stands as written if Request 1 is answered (a); under (b) the clause "and a right margin equal to the style’s tracking" would be true of print alone.

## Step 2, as I will type it on "stage 3 open"

1. `lib.mjs`: `PAIR_TRACK` (checked against the tokens in a unit test), `pair_r()`, `pair_unwrap()`, `plain_words()`, `KERN_SEL`.
2. `report-page.mjs`, `print-piece.mjs`, `slide-deck.mjs`: the word space and its two date rules; the pair in each `T()`; the kerning list; `print-parts.mjs`'s `o.kern`.
3. `tools/pdf_tags.py`: `--kern` and `kern_actual()`; the list scoped to the faces a reading PDF prints.
4. The screens: one `pair_r()` call at each title, section and figure line of `web-page.mjs`, `web-site.mjs`, `atlas-page.mjs`, `document.mjs`, `share-image.mjs`, `social-post.mjs`, `social.mjs`, `video-frame.mjs`, in the form Request 1's answer gives.
5. The readers: `kjoin()` in the five walkers; the crop box; `headline_breaks`; `FIT_RE`; `tools/atlas_test.py`, with a plant for a pair inside a stored name.
6. `README.md`: one paragraph on the pair and the word space. The phase 4 generators: no change found yet; Rule 24.2's two rows are the editor's.
7. Every chapter's order once in the tree with `--out S/closeout`, each press PDF alone; R15's tests on the HTML exports and the reading PDFs; the proof by `moved.py`, `boxproof.py` and `pdfcmp.py` against the commit named; measures by `measure.sh`.

## Routine calls

- D5-xxx | The kit's span is Spec 17's inline style with no class | A class needs a rule in each shared style block, which moves every export the block serves; inline, an export with no pair stays byte for byte
- D5-xxx | The poster's agenda heads (`sheads`) take the word space and not the pair | Spec 17's table names the style for the word space; its tracking is H4's, -0.005 em, and H3 and H4 stay out of the pair
- D5-xxx | A label's box set inside a display line takes no pair | The box sets the label style, not the line's
- D5-xxx | Outside `report-page.mjs` the readers join the pair's pieces and leave the apostrophe's as they are | Joining the slides' apostrophe pieces would change facts no answer names
- D5-xxx | `pdf_tags.py` gives `/ActualText` only to an element that holds a kerning span | R15's item 5 names those elements; a heading with the same letters and no span keeps today's tags
- D5-xxx | The atlas test reads a page with the pair's spans taken out | Its `text()` puts a space at each tag boundary; a reader gets the word whole (R15, item 3)
- D5-xxx | In the prototype a date line takes the pair and not the word space | Spec 17 names the word space alone for dates; Request 3 asks
- D5-xxx | The crop of a part of the brief skips the pair's span | The span is a piece of its line; its inline box is taller than a tight line and moved a crop's edge

## Not made

| Code | Source | Where | What is wrong | Suggested fix | Why not made | Status |
|---|---|---|---|---|---|---|
| EP3b-1 | B26, D5-757 | `atlas-page.mjs`, the register's `h1` (A13) | The block is in the section style under the desktop width and takes no pair in the prototype | A class on this block with a rule at each width, or leave it out by rule | An inline style cannot follow a style that changes with the width; today's words hold no pair | Open, Requests 2 |
| EP3b-2 | B26, Spec 17 | Every kit block with `text-wrap: balance` that holds a pair | The span's margin turns balancing off in Chromium 159 | Requests 1, (b) or (c) | It needs a ruling on the span's form | Open, Requests 1 |

## Tested

Every line is a check I ran in this run, in scratch.

- `node --check` after each save of every `.mjs` and `.cjs` file, `python3 -I -m py_compile` after each save of `pdf_tags.py` and `atlas_test.py`.
- The helper by cases (`a3b/EP/t_pair.mjs`): a pair, a doubled r, two pairs in a word, r at a word's end, r before a figure or a mark, a capital R, `&rsquo;`, `&larr;`, `&rarr;` before a letter, `&nbsp;`, a tag between r and its letter, a soft hyphen after r, an apostrophe's span beside the pair, a label's box inside the line; and `pair_unwrap()` gives each source back.
- R15's markup and reference rows (`r15_markup.py`) on every content file's `render()` (258 spans, 0 faults) and on the ten HTML exports (8 spans, 0 faults): one attribute, a letters-only text, no broken reference.
- **One build of every chapter's order,** each kit build after the gate's "OK to open one" and under the lock, all inside `a3b/EP/x/`: A44 three times, A03, A45, A46, A47 twice, A48, A49 twice, chapters 20 and 21 twice each, chapter 16, chapter 22, 23a and 23b after the two S95 steps, A01, A02. Every last build exit 0, 0 faults.
- Each build's log against stage 2's (`a3b/EK/run1/log/`), sizes aside: the same but for B26's widths and four shares by 0.1.
- The exports against 42d25494 by SHA-256, by pixel box (`apply_export_compare.py`, `boxproof.py`) and, for the PDFs, page by page at 96 dpi with their words (`pdfcmp.py`).
- The display lines before and after from the kit's own facts (`lines2.py`), for every piece that holds one.
- R15's browser rows (`r15_browser.cjs`, one browser, six cases: the article page at 1440 and 390 px, the Act page, loop R18 at 390 px, the reform page, the loop index): every span `display: inline` with one `style` attribute; each heading's name in Chromium's full accessibility tree equals the source words; its static text nodes joined with nothing between equal them; a copy of the heading equals them; `window.find()` finds "district", "proposed", "rule", "further", "unilateral", "rises" and "Every" whole; with `* { letter-spacing: .12em !important }` each span computes 0.12 em.
- R15's reading PDF rows (`r15_pdf.py`) on the six reading PDFs: the tags, and the word lists by `pdftotext` and `pypdf` against 42d25494's.
- veraPDF, PDF/UA-1, on the seven tagged PDFs, in each build and by hand.
- `export_checks.py` (169 of 169) and `check-dimensions.py` (exit 0) on the scratch exports; the atlas test and its self-test inside chapter 21's second run.
- The `.pptx`: byte for byte 42d25494's.
- The balance fault and the three other forms of the span, on the end frame's working page (`balance_test.cjs`, `carrier_test.cjs`).
- A strict page build of the scratch copy with the scratch plates, for its weight.
- `git status` at the end: this file alone is changed in the tree.

## Not tested

- Any browser but Chromium 159. Whether Safari or Firefox balance a block that holds the span is not known to me.
- A screen reader itself. I read Chromium's accessibility tree, as R15 asks.
- R15's browser rows on the atlas pages at 1440 px for loop R18 and at 390 px for the reform page and the loop index, and on any plate inside the guide's page (Engineer G's check reads those).
- `text-wrap: pretty` apart from balance: one case, which set first-fit lines with the margin; I did not prove what pretty would have set without it. No print or slide block changed its breaks.
- R15's live SVG row: I found no title, section or figure line drawn as live SVG text in the renderers I changed (the brief's map numbers and pacing figures are caption and label styles), and did not search the chart kit, which is not mine.
- A box by box proof of the 16 video twins, and of each plate on the guide's page at 1440 and 390 px (rule 20); the design director's look is the read of record after step 2.
- The press files on a press. The `.pptx` opened in PowerPoint or Keynote.
- `guide_check.js` and `closing_checks.cjs`: the main session's.
- A control build of the unchanged scratch copy: I compared with the committed exports at 42d25494 and with stage 2's logs and working folders instead.

## Status, step 2 (stage 3 open)

- 23:08 UTC. The main session's "stage 3 open" read, with its five rulings and section 3.5 of the brief (Spec 17b, "the r alone"). The span is now one letter with `letter-spacing` alone, no margin; T, V and W before a wrapped r are wrapped too; dates take neither the word space nor a span; the base is a5d18f07. First: `work/build/app-kit/kern-after-r.json` from the font file, since Engineer G waits for it. Then section 3.5's three proofs in scratch, then the tree.
- **kern-after-r.json: written, 23:10 UTC** (`work/build/app-kit/kern-after-r.json`, 12,188 bytes, by `work/build/app-kit/tools/kern_after_r.py --write`; `--check` and `--self-test` pass). **Engineer G, its shape:**
  ```
  { "about": "...",
    "font": { "family": "Inter Tight", "weight": 800, "file": "work/build/assets/fonts/inter-tight/20261111_Inter-Tight-Latin.woff2", "sha256": "...", "units_per_em": 2048, "unicode_range": "..." },
    "styles": ["title", "section", "figure"],
    "weights": { "800": {
      "after_r":     { "e": -0.0283, "v": 0.0166, ... },   // r, then this letter: the r span's letter-spacing in em. A letter not listed is 0
      "before_r":    { "T": -0.0566, "W": -0.0337, ... },  // this character, then r: its span's letter-spacing is the style's tracking plus this
      "before_that": { "T": { "A": -0.0908, ... }, ... }   // for each character of before_r, the characters that kern before it: where one stands before it, leave the word unwrapped
    } } }
  ```
  **The font's own table differs from the main session's measures, in both lists. Read this before typing a rule from them.** By the face's GPOS `kern` feature (2,048 units to the em):
  - **r, then a letter.** -0.0283 em before c, d, e, g, o and q (the measure said -0.0181 before c, e, o, q and 0 before d and g); -0.0205 before a; **+0.0249 before f and t; +0.0166 before v, x and y; +0.0083 before w** (the measure said 0 for all of these); and before the capitals A, J, T, Z and the accented forms of a, c, e, o, y. 47 letters in all. Every other letter is 0.
  - **A character, then r.** T -0.0566 (the measure said -0.0743); W -0.0337 (it said -0.0181); **V has no pair** (it said -0.0743); and four the measure did not name: **F -0.0103, Y and Ý -0.0396, the apostrophe and the closing double quote (’ ”) -0.021,** with the underscore at +0.0454.
  - My own measure in Chromium 159 at step 1, on the kit's page with the kit's font (`carrier_test.cjs`, 56 px), agrees with the font's table and not with the probe: r to v stood 0.92 px (0.0164 em) wider with its kerning than without, where the table holds +0.0166; v to e lost 0.98 px (0.0175 em), where the table holds -0.0171. I think the probe measured a fallback face: it reads `document.fonts.ready` before any text uses the face, so the face may not have loaded when the widths were read. Section 3.5's proof 1 settles it in the browser; I run it next and write the result here.
  - So the characters to wrap before r are, by the font, **F, T, W, Y, Ý, ’ and ”** (and the underscore), not T, V and W. In `report-page.mjs` and `slide-deck.mjs` the apostrophe already stands in its own span (FE8-14), so nothing is lost there. Words like "we’re" on a screen are the case.
  - A pair is kerned only where one face draws both characters. The table is the Latin face's; a letter of the Latin Extended face after r meets it with no kerning, so it takes 0.
- 23:20 UTC. The main session's correction read (its section 3.5 figures were a fallback face's; Engineer G's reading of the font is the one above, pair for pair). **Section 3.5's three proofs, in a second scratch copy brought to a5d18f07 (`a3b/EP/proj2/`, builds into `a3b/EP/y/`), all hold; I go on to the tree.**
  1. **Gaps, in Chromium 159 after `document.fonts.load()` of the face at each size** (`a3b/EP/proof1.mjs`; 30 words in the title style at 110 px, the section style at 80 px and the figure style at 104 px; each word set three ways: today, at `letter-spacing:0`, and with the spans). 402 gaps read, 105 of them after a wrapped r. The gap after every wrapped r equals the same two letters at `letter-spacing:0`, and every other gap equals today's, within 0.02 px, but for eight: five differ by 0.031 px (two sixty-fourths of a pixel, Chromium's layout unit; 0.0003 em: "Tr" in "Tracker" and "Trr" at 110 and 104 px, and "or" in "reported" at 110 px), and three are the apostrophe before r in "we’re" (0.0212 em, the kerning a mark cannot carry). "Tr", "Wr", "Yr" and "Fr" stand as today; "Vr" has no pair and takes no span on the V. "ATrium" stays unwrapped (A kerns before T).
  2. **Balance.** A14, A35, A38 and A40 built with the spans: every one of the ten exports breaks its lines where stage 2 broke them. Loop R18 at 390 px 223.2, 205.6, 281.0, 190.5 px to 223.2, 206.7, 282.1, 191.6; the carousel's slide 6 712.7, 754.8, 871.6 to 715.5, 756.2, 873.1; the end frame's step at 1920, 645.4 and 671.4 to 645.4 and 674.8; the TikTok photo 1, 814.7, 474.0, 643.1 to 818.0, 474.0, 646.4.
  3. **Pages to watch,** A44, A45, A47, A48 and A49 built, each press PDF alone, all exit 0 with 0 faults: page 12's second line 417.11 pt on 418 (0.89 to spare); the poster's second line 1,519.27 on 1,536 (16.7); the brief's widest, page 7, 470.18 on 504; page 9's second line 377.46 on 418; the explainer's headline 386.45 on 504; the tent's "Write your name" 670.34 on 720; the content slide's second line 1,321.65 px on 1,396; the ask slide's step 1,553.06 on 1,584. No line wraps or gains a line. Page 17's month and page 16's date block are unchanged (dates take neither the word space nor a span).
  - **The cost where a mark stands before a wrapped r:** an apostrophe or a closing quotation mark is no letter and takes no span (R15), so the r loses the font's -0.021 em to it and stands 2.3 px further off at 110 px. `pair_cost()` in `lib.mjs` lists each such word a build draws. Every content file's `render()` lists none today, and none held unwrapped; the web pages' are read from their built markup after the orders run. In the brief and the slides the apostrophe already stands in its own span (FE8-14), so nothing changes there.
- 23:22 UTC. **Typed into the tree, every file parsing** (`node --check`, `py_compile`): `lib.mjs`, `oa-app.mjs`, `renderers/atlas-page.mjs`, `document.mjs`, `kit-frame.mjs`, `print-parts.mjs`, `print-piece.mjs`, `report-page.mjs`, `share-image.mjs`, `slide-deck.mjs`, `social-post.mjs`, `social.mjs`, `video-frame.mjs`, `web-page.mjs`, `web-site.mjs`, `tools/pdf_tags.py`, `tools/atlas_test.py`, the new `tools/pair_test.mjs` (93 checks, PASS) and one paragraph in `README.md`; `kern-after-r.json` and `tools/kern_after_r.py` stand as written at 23:10 UTC (`--check` and `--self-test` pass). Stage 2's facts are saved from the closing folder to `a3b/EP/base-facts/` before my builds overwrite it. **The run of every order in the tree starts now,** in parts (`a3b/EP/orders3.sh <part>`: 16, 20, 21, 22, 23, 24, 25, samples, end; log `a3b/EP/run3/log/run.log`). If a restart ends it, run the parts not in the log again: each is safe to repeat. Until the log reads `done`, the tree's plates and exports are part old and part new.
- 23:27 UTC. **Engineer G: the kit's selector changed with Spec 17b; `KERN_SEL` is gone.** The kit's span is `<span style="letter-spacing:0">r</span>` or `<span style="letter-spacing:-0.0283em">r</span>` (and the same on a T, W, Y or F before it): one attribute, `style`, holding `letter-spacing` alone, and one letter. Find it in a frame with `span[style^="letter-spacing:"]` kept to those whose `attributes.length` is 1 and whose style matches `/^letter-spacing:(?:0|-?[\d.]+em)$/` (`lib.mjs` exports that as `KERN_STYLE`); the kit's readers use exactly this test. No other span in a kit frame has a style attribute that starts with `letter-spacing:` and no class. In the tree: chapters 16 and 20 are built (exit 0, 0 faults); chapter 21 is building.
- 23:36 UTC (the run's own log time). **One run of every chapter's order in the tree is done** (23:22 to 23:36 UTC, `a3b/EP/run3/log/run.log`): 37 steps, every one exit 0; 0 faults in every piece; each press PDF built alone with 0 preflight faults; the atlas test 1,408 PASS, 0 FAIL, self-test PASS; `--out S/closeout`; A01 and A02 last, their working folders moved to `a3b/EP/run3/closeout-samples/`.
- 23:40 UTC. **The main session's note read: a reader I had missed.** `social.mjs` `blocks()` turns a card's drawn markup into words with a space at each tag, so the TikTok set's alts (plate A40, three views) read "Homeowne r ship", "The r ise is la r ger", "Janua r y 4", and chapter 23's text plate took them from the manifest. That was R15's item 2 broken by my reader, and my step 1 proof had not read a plate's values, only its drawings. **Mended in the reader, never the words:** `blocks()` reads the markup with B26's spans taken out (`pair_unwrap()`), and `document.mjs`'s list of first words does the same. Chapter 23's two groups built again (23:42 and 23:50 UTC, exit 0, 0 faults), then the generators of chapters 23, 22, 20, 24 and 25.
- **"Janua r y 4" is no date set as a figure.** It is the fifth TikTok photo's headline, "Comment by January 4, 2027.", running words in the title style at 110 px (`.so-hl`), so it keeps its span, as the video's end frame step does ("…by January 4, 2027."). The dates set as figures are the brief's page 16 date block and page 17 month and the ask slide's two date lines: none takes a span or the word space, and all four measure as at a5d18f07.
- 23:52 UTC. **A strict build of the tree into scratch: exit 0, 0 warnings, 466 rules, 890 specimens, 15,674,355 bytes** (`a3b/EP/run3/guide.html`; a5d18f07's page is 15,660,141, so both engineers' work adds 14,214). **Its words against a5d18f07's page** (`apply_text_diff.py a3b/EG/base2/guide.html a3b/EP/run3/guide.html`, `a3b/EP/run3/text-diff.json`): 1,610 units compared, 4 with words that moved and no other change: `rule-06-4` (K1, K2c, K3, Engineer G's), `rule-24-2` (the editor's two rows), `fig-s-24-opener` (13 export sizes in KB) and the colophon's build time.
- 23:55 UTC. **Step 2 is done but for one check still running** (`export_checks.py`, started 23:52; its result goes in the line after this). The report is "Step 2: the tree, and the proof" below. `app-kit/` and the phase 4 generators hold nothing half done; no build of mine is running.
- 23:57 UTC. **The last check is in: `export_checks.py` 169 of 169 views pass; `check-dimensions.py` exit 0 (314 exports); the tracker guard passes.** Step 2 is done. `work/build/app-kit/` and the phase 4 generators: done, the main session's now, 23:57 UTC. No build and no browser of mine is running (checked by process). The measure row is written to the measures file by `measure.sh`.

## Step 2: the tree, and the proof

### What is in the tree

- **Spec 17's word space** as step 1 set it (`word-spacing:0.025em` on the nine `STYLES` rows of 32 pt and above, on `sdisplaym`, `sdisplay`, `sheads` and `tdisplay`, and on the slides' `display`, `title` and `figure`), with `.rp-t.rp-tab{word-spacing:0}` and `.sd-date{word-spacing:0}` for dates.
- **Spec 17b's spans, one form in every renderer.** `lib.mjs` `pair_r(markup, style)` writes `<span style="letter-spacing:{k}">r</span>` for each r that a letter follows, where `{k}` is `0` or the font's kerning of r and that letter in em; a T, W, Y or F right before the r is wrapped too, with the style's tracking plus its kerning with r (`<span style="letter-spacing:-0.0866em">T</span>` in the title style). A doubled r is two spans. No margin, class, role or `!important`. Called at every title, section and figure line of the eleven renderers step 1 lists; a date set as a figure is passed by (`.rp-tab` in the brief, the ask slide's date role).
- **The table,** `kern-after-r.json`, written from the font file by `tools/kern_after_r.py --write`. **The kit's check:** `lib.mjs` `kern_table()` refuses to build if the font file's SHA-256 is not the one the table was read from, and `kern_after_r.py --check` compares every value with the font's GPOS table and names the ones that moved. `tools/pair_test.mjs` tests the helper (93 checks: each rule of R15's item 2 as a plant, the inverse, the tokens' tracking).
- **Two rules of my own, where the font left a case Spec 17b did not name.** (1) A word stays unwrapped, and `pair_held()` lists it, where a letter kerns before the capital the build would have to wrap ("ATrium": A kerns with T). None in today's words. (2) A mark that kerns before r (’ and ”, -0.021 em) takes no span, by the main session's word; the r is wrapped, stands 0.021 em further from the mark (2.3 px at 110 px), and `pair_cost()` lists the word. **No export, working page or plate holds such a line today** (searched for ’ or ” right before a wrapped r in all three).
- **The readers.** `kjoin()` in the five run readers, now finding the span by its one attribute (`KERN_STYLE`); the brief's crop box; `headline_breaks`; `FIT_RE`; "Page N as text"; `tools/atlas_test.py`; `tools/pdf_tags.py --kern` with the list kept to the blocks a file prints; and, new in step 2, `social.mjs` `blocks()` and `document.mjs`'s first words.
- **Not in the tree: the atlas register's `h1` (A13).** I did not run the proof ruling 2 asks for (the neutral state against no span, pixel for pixel), so the block takes no span and no class, and row EP3b-1 stands. Its words, "The Register", hold no r that a letter follows.

### Moved exports, against a5d18f07

By SHA-256 (`a3b/EP/moved.py`, list in `a3b/EP/run3/moved.txt`; boxes in `a3b/EP/run3/cmp-all.json`). **119 of 220 moved (102 PNG, 3 WebP, 5 HTML, 9 PDF); 101 are byte for byte the same.** The decision for every one is B26 (DR-466, DR-505, D5-757), and the region is its display lines.

| Order | Moved | Same | Which moved |
|---|---|---|---|
| 16 (A21) | 4 | 3 | Two storyboard frames, each with its safe-area twin |
| 20 (A04 to A10, A50) | 15 | 21 | The article page and the Act page (six captures and the HTML each), the share preview |
| 21 (A11 to A20) | 13 | 13 | The loop index (two captures, HTML); loop R18 and reform R-23 (four captures and the HTML each) |
| 22 (A22 to A29) | 1 | 24 | The Substack share image |
| 23 (A30 to A43) | 40 | 32 | The X header; two one-figure cards; five carousel slides; the story; one share image; 19 video frames; four YouTube pictures; three TikTok photos; four LinkedIn pictures |
| 24 (A44) | 20 | 2 | 18 page proofs and both PDFs (pages 5 and 10 are the same) |
| 25 (A45 to A49) | 17 | 6 | The explainer's front and grid and both PDFs; the slides' five pictures and PDF; the poster's proof and both PDFs; the tent's two proofs and both PDFs. The same: the explainer's back, the letterhead's four files, the `.pptx` |
| A01, A02 | 9 | 0 | The card; the sample article's eight captures |

- **Each moved picture moves only inside its display lines' boxes** (`a3b/EP/boxproof3.py`: the changed pixel boxes against the kit's own boxes of the runs that moved, stage 2's facts against the tree's, 6 px of grace): 88 of 105 pictures, every box inside; 16 are the video's clean and safe-area twins, whose views the facts do not hold (their frames pass); 1, the ask slide, has a box that reaches past the words, since the "Illustrative" box after "H.99011" rides its line 10 px right.
- **No line breaks at a new word** (`a3b/EP/lines3.py` on every piece's facts): no display run changes its count of lines, and none moves by half an em. The ten exports that rewrapped under Spec 17's span break where stage 2 broke them.
- **The five HTML exports are a5d18f07's with their spans out,** byte for byte: 8 spans, 334 bytes (38 to 45 a span, where Spec 17's cost 59 or 60).
- **Every export with no such line is byte for byte the same,** the letterhead's two PDFs, the LinkedIn document and the `.pptx` among them.
- **The PDFs, page by page at 96 dpi** (`pdfcmp.py`): brief 18 of 20 pages, explainer 1 of 2, poster 1 of 1, tent, slides 5 of 11; the words are the same by `pdftotext` in each (the tent's press file by plain `pdftotext`; with `-layout` one line starts a space further left).
- **Every value beside a drawing reads as at a5d18f07** (`a3b/EP/values_proof.py`): in the 46 plates, 3,847 values are the same and 103 are the same once the spans are out; 4 differ otherwise and each is a measure or my date class (the video overlay's key 12 px right, the brief's miniature bars, the reader's "236 KB" for "234 KB", `sd-date` on the ask slide's date lines). The exports' manifest, the captions, the plain-text parts and the calendar file: 2,604 values, all the same. Chapters 16 and 20 to 25: 3,688 values the same and 2 that differ, Rule 24.2's two rows.
- **On the guide's page:** 269 spans in 23 plates (5 on a capital), 11,655 bytes in the plates' markup and 579 in three style files; the built page holds 240 of them after it shares frames that are alike.

### Pages to watch, in the tree

Page 12's second line 417.11 pt on 418 (0.89 to spare); the poster's second line 1,519.27 on 1,536 (16.7); page 3's lines 385.22, 297.07, 240.47 on 418; page 6's 283.86 and 274.81 on 504; page 8's widest 460.75 on 504; page 9's second line 377.46 on 418; page 7's "before free hours begin." 470.18 on 504, the brief's widest; the explainer's headline 386.45 on 504; the tent's "Write your name" 670.34 on 720; the content slide's second line 1,321.65 px on 1,396; the ask slide's step 1,553.06 on 1,584. Every block on its baseline within 0.1 pt, craft clean on 20 pages, the same count of word runs on every page as the closing run at a5d18f07.

### R15's tests, with its one change

| Row | Result |
|---|---|
| Markup (`a3b/EP/r15_markup2.py`) | HTML exports: 8 spans, 0 faults. Plates: 269 spans (264 on an r, 5 on the letter before one), 0 faults. One attribute, `letter-spacing` alone, one letter, a letter or another r span after each r span |
| Broken references | None in any export or plate |
| Display, screen reader, copy, find, text spacing (`r15_browser.cjs`, nine cases: the article page, loop R18, the reform page and the loop index at 1440 and 390 px, the Act page at 1440) | Every span `inline`; each heading's name in Chromium's accessibility tree is the source's words, and so are its static text nodes joined; a copy is the source's words; `window.find()` finds "district", "proposed", "rule", "further", "unilateral", "rises", "Every" whole; a reader's `letter-spacing: .12em !important` wins on every span |
| Live SVG text | None in the three styles in the kit's renderers |
| Reading PDF, tags (`r15_pdf.py`) | Every heading and paragraph that holds a span has `/ActualText` equal to its source words: brief 17, slides 5, tent 2, explainer 1; no span element carries `/ActualText`, `/Alt` or `/Lang` |
| Reading PDF, copy and search | The word lists by `pdftotext` and `pypdf` are a5d18f07's in all six files (the brief, 2,545 words); none joined, none split |
| Reading PDF, standard | veraPDF PDF/UA-1: six compliant; the LinkedIn document not, as at the start (G4-07) |
| `.pptx` | Byte for byte a5d18f07's |

### Routine calls, step 2

- D5-xxx | The table holds every pair the font has for r then a letter and for a character then r, read from GPOS; the letters wrapped before r are T, W, Y and F, and V is not | The font holds no pair of V and r; the figures first printed in section 3.5 were a fallback face's
- D5-xxx | The table is the Latin face's alone | The browser shapes each face's run apart, so r and a Latin Extended letter meet with no kerning
- D5-xxx | A word stays unwrapped where a letter kerns before the capital the build would wrap | Wrapping the capital would drop that kerning; Spec 17b says leave the word and list it
- D5-xxx | The kit's check on the table is the font file's SHA-256 at every build, with `kern_after_r.py --check` for the values | A build cannot go on with a table read from another font file, and the hash costs no browser
- D5-xxx | `social.mjs` `blocks()` and `document.mjs` read drawn markup with B26's spans out | Each tag reads as a space there; an alt and a manifest line must read as before (R15, item 2)
- D5-xxx | The atlas register's `h1` takes no span | Ruling 2 allows it only with a pixel proof of the neutral state, which I did not run; its words hold no pair
- D5-xxx | `pdf_tags.py`'s kerning list is kept to the blocks whose letters a file prints | The explainer's grid view draws blocks the reading PDF does not hold

### Not made, step 2

| Code | Source | Where | What is wrong | Suggested fix | Why not made | Status |
|---|---|---|---|---|---|---|
| EP3b-1 | B26, D5-757; ruling 2 | `atlas-page.mjs`, the register's `h1` (A13) | In the section style under the desktop width it takes no span | A class on the span with its rule inside the section style's own width, neutral (`letter-spacing: inherit`) from the desktop width, proved pixel for pixel against no span | The proof was not run in this sitting; today's words hold no r that a letter follows, so nothing is drawn wrong | Open |
| EP3b-2 | B26, Spec 17 | Balanced blocks | Closed by Spec 17b: no margin, and every balanced block breaks where stage 2 broke it | | | Closed |
| EP3b-3 | B26, Spec 17b | A mark that kerns before r (’ ”) in a title, section or figure line outside the brief and the slides | The r would stand 0.021 em further from the mark | Give the mark a span of its own, if the accessibility lead allows a span that holds a mark | A mark is no letter (R15); no line in today's exports holds the case | Open |
| EP3b-4 | R15, item 5 | `pdf_tags.py`'s report for the explainer | `kern_actual_missing` still names "Open primaries", a grid-view block whose letters the reading PDF's headline also holds | Key the list by the face a block is drawn on | It is a report line and raises no fault; the tags are right | Open |

### Tested, step 2

- Everything under "Moved exports", "Pages to watch" and "R15's tests" above, each by the tool named, on the tree's own files.
- Section 3.5's three proofs in scratch (Status, 23:20 UTC).
- `node --check` and `py_compile` after every save; `pair_test.mjs` 93 of 93; `kern_after_r.py --check` and `--self-test`.
- One run of every chapter's order in the tree (37 steps exit 0), then chapter 23 twice more after the reader's mend, then the closing generators; every log against the closing run's at a5d18f07 for the brief (the same but for one share by 0.1).
- The atlas test and its self-test inside chapter 21's run: 1,408 PASS, 0 FAIL, PASS. I added no plant for a span inside a stored name: a plant is made in the parsed page after the spans are out, so the clean pages staying quiet with their spans in (loop R18, reform R-23, the loop index) is the proof.
- A strict build of the tree, 0 warnings, and its text diff against a5d18f07's page.
- `check-dimensions.py`, the tracker guard and `export_checks.py`: see the next Status line.
- The measure: `measure.sh row` reads +64 bytes in `24-reports.json` (the editor's two rows) for the files under `work/build/guide/` that my generators rewrote; the plates' own growth is the figure above.

### Not tested, step 2

- The guide's page at 1440 and 390 px, plate by plate (rule 20): I proved the plates' markup and values and built the page strictly, and did not photograph the frames. The design director's look and the main session's quick check are the reads of record.
- Any browser but Chromium 159; a screen reader itself; the press files on a press; the `.pptx` opened in PowerPoint or Keynote.
- `guide_check.js` and `closing_checks.cjs`: the main session's.
- Proof 1's gaps at the poster's 272 pt and the brief's 264 pt numeral: I read 110, 104 and 80 px. The table's four decimal places are 0.00004 em off the font's own units, 0.015 px at 272 pt.
- The pixel proof ruling 2 asks for A13.
