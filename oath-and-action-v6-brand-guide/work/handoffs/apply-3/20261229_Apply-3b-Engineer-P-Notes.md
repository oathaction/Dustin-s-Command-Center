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
- **For a reader in the page.** `KERN_SEL = 'span[style^="letter-spacing:0;margin-right:"], .rp-apos, .sd-apos'` names every kerning span. Each of the kit's text walkers that records runs of words (`report-page.mjs` `page_facts`; `kit-frame.mjs` `view_facts`, which the print pieces, the slides and the cards use; `video-frame.mjs` `frame_facts`; `oa-app.mjs` `page_facts`) joins a piece to the run before it when only kerning spans stand between the two text nodes, with a space only where the pieces' own text holds one. A run, its boxes, the alt check and the facts a plate records then read as they did before the span. This replaces the apostrophe's own join in `report-page.mjs` (FE8-14) with the general one. The walkers that read letter by letter (line widths, baselines, overflow) need no change.
- **"Page N as text"** (`report-page.mjs`, `words_block`): `.rp-apos` and the pair's span are both replaced by their text before `normalize()`.
- **The reading PDF, R15 item 5.** `tools/pdf_tags.py` takes a new flag `--kern '<json list>'` and a new step `kern_actual()`: each `/H`, `/H1` to `/H6` or `/P` that holds a structure kid and whose letters are one of the list's takes that entry as its `/ActualText` (white space collapsed, a no-break space as a space, no soft hyphen). It runs after `heading_actual()` and before `line_spaces()`. An element that already has `/ActualText` keeps it if it reads the same and is reported if it differs (`kern_actual_differ`); an entry no element matched is reported (`kern_actual_missing`). The spans' own `/NonStruct` elements take nothing. The list is each renderer's `KERN`: the source words of every block `T()` drew with a kerning span (the pair's or the apostrophe's), taken from the markup before any span by `plain_words()`, blocks hidden from a screen reader left out. `print-parts.mjs` `reading_pdf()` passes it as `o.kern`.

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
- 22:24 UTC. Chapter 21 built in scratch (22:15 to 22:18 UTC): every page 0 faults, but **the atlas test failed 18 rows and its self-test failed** (kit exit 1). Cause: `tools/atlas_test.py` reads a page's words with `get_text(" ")`, which puts a space at every tag boundary, so the span inside "rises" and "further" cut the stored names it compares. Fixed in the scratch `atlas_test.py` (the page is read with the pair's spans taken out); run again on the same built pages with no browser: **1,408 PASS, 0 FAIL, self-test PASS, 41 plants**. Chapter 21's exports: 13 of 26 moved (the loop index, loop R18 and reform R-23 pages), 13 the same; the three HTML pages equal 42d25494's with their spans out. **One line break moves:** on the loop page at 390 px (`text-wrap: balance`) the title's second line takes "lowers" from the third (line widths 205.6 and 281.0 px before, 300.8 and 187.6 after); the block stays four lines. A47 and A49 built again with the final readers (22:21, 22:22 UTC): the slides' word runs are stage 2's exactly, and the tent's flat sheet measures right. Chapter 23's two S95 steps ran in scratch; `kit 23a` is building. Still to build: 23b, A21, chapter 22, A01 and A02; chapters 20 and 21 once more with the final readers if time allows (their drawings do not depend on the readers).

## Results so far (22:24 UTC, kept current in case a restart ends the run)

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
