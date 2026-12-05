# Chat 15c: design director's notes

Started 06:26 UTC, December 5, 2026. Owner: oa-design-director. Brief: `20261205_Chat-15c-Brief.md`, section 4.2. Scratch: `/tmp/claude-0/s/212966630483/scratchpad/c15c/design-director/`. After this round the main session resumes me as the builder of Phase 4 board 3.

## Where I am

- 06:26 UTC: read the role file, the brief's sections 1 to 5, Engineer P's chat 15b Requests (CR-S14's measures), `slide-deck.mjs`'s data slide and DD15a-4.3.
- 06:30 UTC: CR-S14's form recorded in DD15a-4.3 (P05 data row, marked "(chat 15c, CR-S14)"); the two Requests lines below written; the main session told.
- Between 06:30 and 06:36 UTC (no clock read between): PR-7 made in `phase4_ch25_build.py` (Done), `--check` under the lock, 0 waiting, 0 stand-ins; then 15b-MS-3 recorded in DD15a-4.1 (Done).
- 06:36 UTC: AX-12, the engineer's question of 06:34 answered (Requests, Words for; DD15a-4.4's photograph and date rows). Next: DD15b-1's check when A44 lands, CR-S14's and AX-12's proofs when drawn.
- 06:38 to 06:40 UTC: slide 3 (`engineer/b2`), the poster (`b5`) and page 10 (`b6`) checked against their rows on the engineer's scratch builds (Done); the keylines answered. All five items done; handing back. Left for the run orders: the repository's A44, A45, A47 and A48 and the rewritten preflight summary, which the creative director's look reads; I read them again when resumed for board 3.

- 07:16 UTC: resumed for the second pass (DR-191) on the creative director's look: CD15c-M1 parts 1 to 3 and CD15c-S2. Code made in `phase4_ch25_build.py`; scales measured on the page of record; words asked for under "Words for" (second pass). Waiting on the editor's `R['25.7']['scale_labels']` before the generator's run under the lock.

- 07:19 UTC: the editor's "second pass words done, 07:18 UTC" landed; `phase4_ch25_build.py` and `phase4_ch24_build.py` run under the lock (chapter 24 for CD15c-S1's caption; A44's plate, which reads the `p11-head` alt, waits on the engineer's run order). A scratch strict build and a check at 1,440, 390 and 360 px, 07:20 to 07:23 UTC. **Second pass: done, 07:23 UTC.**

## Routine calls

- D4-xxx | Slide 3's evidence line moves left, under the section label, on baseline 192, with the title on 288 and the measure line on one line on 360; S04 keeps 408 to 970.8 | One place for the evidence line in every piece (CR-S14); a one-line measure line frees the 48 px the move needs, while moving S04 down would end it on 1,018.8, past 984; baseline 180 would put the chip 2.9 px under the lockmark

- D4-xxx | Rule 25.9's ink cell prints the summary's `tac_max` (the separations' largest total, overprint simulated) and passes only where the summary's `passes` holds and `tac_max` is at or under `tac_limit` | PR-7: the largest single vector ink (261) understated A45's front (276.1); a cell never prints a figure over 280 beside "Passes."
- D4-xxx | A48's date sets in two lines, "Thursday," on 1584 and "November 5" with its 64 pt label on 1680, and the photograph frame shortens to 1536 by 576 pt (864 to 1440) | AX-12's 64 pt label cannot follow the date on one line (1,734 pt against 1,536), the poster has no slack under the time (the ask's card ends on the bottom margin), and a label alone on its own line would start a line, which DD15a-2.1 forbids
- D4-xxx | The opener keeps its scale formula (`--k` unchanged, no floor); its caption says the one scale holds on a wide screen and the letter-size pieces draw a little larger on a phone (the main session's ruling, 07:17 UTC, on 15c-DD-1) | V35: scale words say where they hold; a floor would change the plate the creative director scored for a phone view the caption can state
- D4-xxx | Rule 25.7's distance table stacks on phones in Rule 25.9's form | Its four columns held the plate at 317 px, so it scrolled sideways at 390 and 360 px on the page of record
- D4-xxx | A45's notes and sources keep the full measure (CD-S15 measured, not made) | The two columns need about two more units than the back holds; they would come from the reading guide's words or the glossary's band, and each citation already reads as its own paragraph

## Words for

| Key | Where | What I need | Fit |
|---|---|---|---|
| AX-12, `PIECES['P06']['photograph']['lines'][2]` ("About 2:1, cropped from a 3:2 original · Black and white · Shot list, row 4") | A48, the photograph placeholder | The frame is now 1536 by 576 pt, about 8:3 (2.67:1), from the same 3:2 original; the file needs at least 6,400 by 2,400 px at 300 ppi. Any other place that gives the poster photograph's ratio or file size (the shot list's row 4, Rule 25.7's words, the poster's alt) changes with it | One line in the frame (about 1,440 pt at 30 pt) |

### Words for, the second pass (07:16 UTC)

| Key | Where | What I need | Fit |
|---|---|---|---|
| CD15c-M1 part 1, `R['25.7']['scale_labels']` (new; a dict) | Rule 25.7's distance table, `s-25-7-correct`, three new rows after the styles | `{'64': name, '48': name, '30': name}`: one row name for each Illustrative label size the poster sets (64 pt on the date, 48 pt on the venue, 30 pt on the kicker and the web address). The build reads the sizes from the poster renderer itself and prints a stand-in for a size with no name, so the chapter is not written until all three are named; a name for a size the poster does not set stops the build. The size cell prints the size alone (a label sits on its item's line and has no leading of its own); its cap height and distance come out as 0.65 in, about 6.2 ft (64); 0.49 in, close (48); 0.30 in, close (30) | One line a cell at 1,440, as the other rows |
| CD15c-M1 part 1, `R['25.7']['scale_rows']['slabel']` ("Labels") | The same table | `slabel` (30/48) sets the pillars and the "Bring a question" label, not the Illustrative labels, so "Labels" now reads as the label rows' twin. A name for what it sets (such as the small capitals of the pillars and "Bring a question") | As now |
| CD15c-M1 parts 2 and 3, the captions that name a scale | `R['25.1']`, `['25.3']` to `['25.7']` `correct_caption` (and their alts if they name a scale); `W['opener_caption']` | The scale each plate draws its piece at on the page of record (89eb2585), measured as the drawing's width inside its frame against the piece's true width at 96 px to the inch (a slide's true width is its 1,920 px; its .pptx page, 13.333 in, is 1,280 px). Table below. The plates are fluid, so a scale holds at one window only: the caption can name the desk scale ("at about half of true size on a desktop screen") or name none ("reduced to fit the column") | |

| Plate | Caption now says | 1,440 px window | 390 px window |
|---|---|---|---|
| `s-25-opener` | "drawn at one scale" | One scale, 0.153 to 0.154 (about a seventh): explainer and letterhead 0.153, cover slide 0.154 of its 13.333 in page (0.102 of 1,920 px), poster 0.154, tent standing 0.154 | **Not one scale:** explainer and letterhead 0.081, cover slide 0.057 of its page (0.038 of 1,920 px), poster 0.058, tent 0.058 (Not fixed, below) |
| `s-25-1-correct` | "the scale's styles set at true size beside it" | 0.495 (about half), the sheet and the styles beside it alike | 0.201 (about a fifth) |
| `s-25-3-correct` | "about two-fifths of true size" | 0.431 (a little over two-fifths) | 0.168 (about a sixth) |
| `s-25-4-correct` | "a little under true size" | 0.883 (about nine-tenths) | 0.358 (about a third) |
| `s-25-5-correct` | "a quarter of true size" | 0.183 of 1,920 px (about a fifth); 0.274 of the 13.333 in page | 0.071 of 1,920 px; 0.107 of the page |
| `s-25-6-correct` | "a quarter of true size" | 0.375 of 1,920 px (three-eighths); 0.563 of the page | 0.152 of 1,920 px; 0.228 of the page |
| `s-25-7-correct` | "about a third of true size" | 0.313 (about a third) | 0.137 (about a seventh) |
| `s-25-8-correct` | (names none) | 0.220 | 0.086 |

The creative director's 0.496 (25.1) and 0.376 (25.6) are the frames' outer widths, their 1 px edges included; the figures above are the drawings inside them.

## Requests

- **Editor, `phase4_ch25_words.py`, `PIECES['P05']['measure_line']` (CR-S14):** slide 3's measure line on one line: at most 90 characters, and it must set inside 1,680 px at slide caption (Inter 400, 36 px; S04's whole line is 154 characters, 2,669 px, its first 91 characters 1,610 px). It frames S04, so the evidence reader signs it; S04's whole measure line goes to the speaker notes beside its whole title and source line (DR-373's form), and Rule 25.6's "In the notes" row may name it.
- **Engineer, `slide-deck.mjs` `data()` (CR-S14, DD15a-4.3 P05 row):** draw the evidence line (chip, 18 px, grade line, as today) left-aligned at x 120 on baseline 192, width `SPAN(12)`, no wrap, its deck record `x: 120, bl: 192, align: 'left'`; the header row keeps only the lockmark and the section label; the title on 288 (from 240); the measure line on 360 (from 312) in one line, with a build fault if it sets a second line; S04 from 408 and the footer row on 1032 unchanged. The .pptx follows at pt = px / 2 (x 60 pt; baselines 96, 144 and 180 pt).
- **Engineer, `print-piece.mjs` `p06_poster` (AX-12, your question of 06:34 UTC; DD15a-4.4's photograph and date rows, "(chat 15c, AX-12)"), 06:36 UTC:** your option 1, with the date in two lines in place of a label alone on its own line (DD15a-2.1: a chip never starts a line alone). The photograph frame 864 to 1440 (1536 by 576 pt; crop marks follow its corners). The date block's first baseline on 1584, its words as now with the 64 pt label (your scaled chip): the line breaks after "Thursday," and "November 5" (no-break space) carries the glued label on 1680; a build fault if the date takes other than two lines or its second line holds anything but "November 5" and the label. The venue's 48 pt label after the venue on 1848, the ask's 30 pt label as is. The time and everything under it stay where they are. Report each label's size, baseline and right edge, and the date's two lines' widths. The placeholder's ratio words are the editor's (Words for); draw with whatever words stand.
- **Engineer, AX-12's keylines (your Done item 2), 06:39 UTC:** 4.27 pt on the 64 pt label and 3.2 pt on the 48 pt label stand, the 30 pt chip's measures scaled by size / 30 (Done, AX-12). The poster on `b5` matches DD15a-4.4's rows.

## Done

### CR-S14, slide 3's evidence line: the form, 06:30 UTC

- Recorded in `20261201_Chapter-24-25-Specs.md`, DD15a-4.3, the P05 data row, marked "(chat 15c, CR-S14)". The evidence chip and grade line move from the header row's right end to the left, at x 120 on baseline 192 (unit 8); the title moves from 240 to 288 (unit 12); the measure line sets one line on 360 (unit 15), the slide's own short form; S04 keeps 408 to 970.8; the footer row keeps 1032.
- Measured (Inter 4.0 static faces, fontTools; the current line's widths checked against the export's pixels, 1,610 px computed against about 1,601 seen): the chip's box runs 33.1 px above its baseline to 3.9 px below (158.9 to 195.9 on 192), 14.9 px under the lockmark's foot and 26.9 px under the section label's baseline; the title's caps (0.728 em) start on 229.8, 30.3 px under the grade line's "y" (199.5) and 33.9 px under the chip; the measure line's caps sit 28.5 px under the title's descenders, the gap the slide has today.

- 06:38 UTC: slide 3 as the engineer drew it (scratch `engineer/b2`, 06:33 UTC, with the editor's 90-character measure line) read at true size and on a crop of its head: the chip's box at x 120 under the lockmark, the grade line beside it, the title on 288 and the measure line on one line ending about x 1,719 (1,599 px of words), S04 from 408 unchanged. Matches DD15a-4.3's row. The repository's A47 comes with chapter 25's run order; I read it again then.

### PR-7, Rule 25.9's ink cell, 06:30 to 06:36 UTC

- `phase4_ch25_build.py`, `_pf_fields` column 3: the cell's `tac` is the summary's `tac_max` (the separations' largest total, overprint simulated, read at 150 dpi) in place of the largest single vector ink; a new field `page` carries `tac_max_page` for the editor's template if wanted (`R['25.9']['cells']['ink']` holds `{count}` and `{tac}` today; an unused field is harmless); `ok` is the summary's `passes` and `tac_max` at or under `tac_limit` (280). A press cell with no `tac_max` stops the chapter as waiting, so a stale summary cannot print the old figure.
- On today's summary (written in chat 15b): A45 276.1 Passes, A46 261.2, A48 261.2, A49 261.2 Passes, A47 no press file; **A44 280.8 Fails** (page 2, the map's black-plate line over page 8's thumbnail, Engineer P's chat 15b request to Engineer R). The table reads true only after the engineer's builds and `preflight_summary.py --write` (brief 4.3, items 8 and 9); if A44 still reads over 280 then, the chapter page prints "Fails" for it, which is the truth and a fault for the engineer, not the table.
- Ran: `flock … phase4_ch25_build.py --check` (between 06:30 and 06:36 UTC): 9 rules, 19 specimens, 0 waiting, 0 words not written, no stand-ins; nothing written. The chapter's own outputs come from the engineer's run order.

### 15b-MS-3, the explainer's moves recorded in DD15a-4.1, 06:30 to 06:36 UTC

- Read from `print-piece.mjs` and the build of record (`20261205_Explainer-Open-Primaries-Reading-Letter.pdf`, `pdftotext -bbox-layout`; `plates/a45.json`'s chart boxes). Marked "(chat 15b)" in DD15a-4.1: the front's block labels on 214.5 (U 13) and their words from 231 (U 14), ending by 379.5 (U 23); the pointer on 412.5 (U 25, CR-S5); S106's top on 231 (U 14), 194.9 pt tall, its foot on 425.9; the notes from the first unit 16.5 pt or more under that foot, 445.5 (U 27); the Louisiana note and sources at the full measure, their first line 5.5 pt under the definitions (533.5), ending on 698.5. Also recorded as built: S107 from 455.5, 90.4 pt tall, and the check date on 577.5 (U 35), the ask card on 594.
- Added "(chat 15c)": CD-S15 measured and kept (the engineer's figures).

### AX-12, the poster's labels: the engineer's question answered, 06:36 UTC

- DD15a-4.4's photograph and date rows, marked "(chat 15c, AX-12)": the frame 864 to 1440 (1536 by 576 pt, about 8:3, file at least 6,400 by 2,400 px); the date on 1584 and 1680, the label glued to "November 5"; the no-photograph form's date on 1104 and 1200 with the rows under it 96 pt lower. Measured (fontTools, Inter 4.0 static Bold, no kerning, the chip's 30 pt numbers scaled): the date with a 64 pt label needs about 1,748 pt (the engineer's Chromium figure 1,734); "November 5" with the label about 1,168; a 48 pt label after the date still needs about 1,595. The placeholder's lines end about 1,255 (read on the proof), inside the shorter frame.
- 06:39 UTC: the drawn poster checked against the row on the engineer's scratch build `engineer/b5` (proof at a quarter size whole, and its lower third at half size): the frame ends on 1440 with its crop marks; "Thursday," and "November 5" with the 64 pt label on two lines; the venue's 48 pt label after the venue; the ask's 30 pt label; the time, the venue, the room, "Bring a question", the agenda and the card where they were. The engineer's figures: "November 5" ends on 700.4 and its label runs 738.8 to 1,302.7; the venue's label 922.8 to 1,346.2; the ask's 1,248 to 1,511.9. Matches the row.
- The keylines (the engineer's question): 4.27 pt on the 64 pt label and 3.2 on the 48, the 30 pt chip's 2 pt scaled by size / 30, **stand**. Each chip is the same chip at its size: the keyline stays about 9 percent of the label's cap height (2 on 21.8, 4.27 on 46.6), about half the Inter 700 stem beside it, as the 30 pt chip and the 10 pt print chip (0.75 on 7.3) already hold. A fixed 2 pt keyline would read lighter as the label grows.
- The repository's A48 comes with chapter 25's run order; I read it again then.

### DD15b-1, page 10 checked against the twenty-page specs' row, 06:40 UTC

- On the engineer's scratch build `engineer/b6` (A44, 06:38 UTC): `report-page.mjs`'s full-page `system-map` sets the evidence line on 82.5 (U 5; its reading PDF's box 72.8 to 84.9, as the kicker's 39.8 to 51.9 sits on 49.5) and S100 from 99 (U 6), 575.9 pt tall, its foot on 674.9, by 676.5; the source line on 693; a new build fault if S100 passes 577.5 pt. The kicker and the evidence line now stand two units apart, so the three labels no longer crowd (CR-S13). Matches the row; the row stands as written.
- Seen in passing on `b6`, page 12 (CD-S14, the engineer's): the wrapped "Illustrative data" chip now starts flush with the evidence chip, on 261.25; the two chips stand about 3.4 pt apart, one caption line, as DD15a-2.1's wrap rule sets. For the creative director's look, not a fault.

### CD15c-M1 and CD15c-S2, the second pass, 07:16 UTC (code made; the generator's run waits on the editor's words)

- **Part 1, the distance table** (`phase4_ch25_build.py`, `d_signscale` and the new `_poster_label_sizes`): after the styles, one row for each Illustrative label size the poster sets, read from `print-piece.mjs` itself: the chip classes `p06_poster` passes to `runs()` (`pp-chip-s` is the 30 pt chip, its size read from its rule; `pp-chip-sNN` must be one `SIGN_CHIPS` makes), never `SIGN.slabel`. Today it reads 64, 48 and 30. Names are the editor's `scale_labels` (Words for); a missing name prints a stand-in and the chapter is not written. Each row's cap height and distance use the styles' formula: 64 pt, 0.65 in, about 6.2 ft.
- **Found while measuring, and fixed in the same table:** on the page of record `s-25-7-correct` scrolls sideways at 390 and 360 px (its scroll box 413 px wide): the distance table's four columns hold the plate at 317 px (found by squeezing the plate's box in the browser; the poster frame shrinks to 66 px). The table now takes Rule 25.9's phone form, class `st`, each cell named by its head (`data-k`), and a stacked figure sets left (`.st td.n`, in the chapter's shared table style; Rule 25.9's cells carry no `.n`). Not yet seen built.
- **Parts 2 and 3:** the scales measured at 1,440 and 390 px (Words for, second pass). One browser at a time, each opened on browsers.sh's "OK to open one" and closed by its script.
- **CD15c-S2:** each hyphenated term in a Rule 25.9 cell ("PDF/X-4", and "en-US" in the reading cells) is held in the shell's `<span class="nw">` with its ASCII hyphen (`_whole()`, on escaped text), as the build writes IDs (D2-975); no U+2011.
- Ran: `phase4_ch25_build.py --check` under the lock (before 07:16 UTC and the editor's words): 0 waiting; the four keys of `scale_labels` reported unwritten and three stand-ins in `s-25-7-correct`, as designed. Not yet written into the repository.

### The second pass written and checked, 07:19 to 07:23 UTC

- 07:19 UTC, under the lock: `phase4_ch25_build.py` wrote `25-print.json`, its 19 specimens and `manifest-print.json` (0 waiting, 0 words unwritten). The first run showed the hyphenated terms in `<span class="sx-nw">`: the build scopes a specimen's classes, and the chapter's `.tb.nw` table rule scoped `.sx-nw` to a width, so the span would not have held. The span now takes the chapter's own `.keep{white-space:nowrap}` (`.sx-keep` as built), and a second run under the lock wrote the chapter again. Then `phase4_ch24_build.py` under the lock wrote `24-reports.json` and `manifest-reports.json` (CD15c-S1's caption and alts; 0 waiting).
- 07:20 UTC, scratch strict build (`guide_build.py --strict --out design-director/strict/guide.html`, under the lock): 15,393,015 bytes, 466 rules, 888 specimens; exit 1 on 14 warnings, every one "the kit's plate A44 is older than 2 of its inputs" (the words in `phase4_ch24_build.py` and `24-reports.json`), which chapter 24's run order (the engineer) clears; no other warning.
- 07:21 to 07:23 UTC, on that build (one browser after "OK to open one", closed): no chapter 25 plate scrolls sideways at 1,440 px; at 390 and 360 px only `s-25-2-correct` does (its named frame, as in chat 15b); `s-25-7-correct` no longer does, its table stacked (294 px at 390, 264 at 360). Rule 25.9's 11 held terms each set on one line at all three widths. Both stacked tables read at 390 px in screenshots (`strict/fig-s-25-7-correct-table-390.png`, `fig-s-25-9-correct-table-390.png`); the three label rows print 64, 0.65, about 6.2 ft; 48, 0.49, close; 30, 0.30, close.

## Not fixed

| Code | Source | Where | What is wrong | Suggested fix | Why not made | Status |
|---|---|---|---|---|---|---|
| 15c-GC-1 (the four-width check's scale and locked-line misses) | The main session's four-width guide check on 0a2a7db1 (`work/boards/phase-4/chat-15c/20261205_Guide-Check-Four-Widths-Results-Failed.json`, 24 failures in six kinds); its ruling of 08:44 UTC | `phase4_ch24_build.py` and `phase4_ch25_build.py`, the specimens' manifest entries | The plates that draw print at true points (s-24-opener, s-24-2, 4 and 5 correct and the rest the check lists, 13.33 to 78.67 px) read as type off the D2-254 screen sizes; `s-24-12-failure` prints a near miss of the locked tagline ("A country that answers to the people.") as its fault | Each plate that draws print at true points takes `check_exempt: ["scale"]` with a print note in its generator's manifest, in both generators; `s-24-12-failure` takes "locked" | Ruled for the apply pass after board 3, with one four-width check at its end; version 20 publishes only then | Open, the design director, the apply pass |
| 15c-DD-1 (the opener at 390 px) | My scale measure for CD15c-M1, page of record 89eb2585 | `s-25-opener`, `phase4_ch25_build.py` (`FAM`, `s_opener`) | At 390 px the explainer and the letterhead draw at 0.081 and the slide, poster and tent at 0.058, so "drawn at one scale" holds only at a desk. Each piece's width is `--k * --w` with `--k = (100cqi - 32px) / 4448`, but a flex item cannot shrink below its name's longest word ("explainer's", "Letterhead,"), which holds the two Letter pieces at about 68 px | A floor on `--k` so the smallest piece is at least its name's longest word wide (about 0.083 px a px at today's names): `--k: max(calc((100cqi - 32px) / 4448), 0.083px)`, and the pieces wrap to more rows on a phone, all at one scale; or the caption names the desk | Found in this pass; it changes the opener plate the creative director scored, so the main session decides | Ruled by the main session, 07:17 UTC: no change to `--k`; the editor's caption says where the one scale holds (Routine calls) |

## Tested

- 06:40 UTC: page 10 from `engineer/b6`: the proof at half size, its head and foot at true size, the reading PDF's line boxes, S100's box in the scratch plate; page 12's evidence line at true size.
- 06:39 UTC: A48 from the engineer's scratch build `b5` (the poster proof whole at a quarter size, its lower third at half size).
- 06:38 UTC: slide 3 from the engineer's scratch build `b2`, read at true size (1,920 by 1,080) and its head cropped at true size.
- Between 06:40 and 07:16 UTC (no clock read between): on the page of record `c15c/final/guide.html` (89eb2585), Playwright Chromium at 1,440 and 390 px, device scale 1: every chapter 25 correct plate's frames, drawn width against `data-w` (`js/scales.js`, `scales.json`); `s-25-7-correct`'s scroll box at 390 and 360 px and the element holding it wide (`js/wide4.js`); four browser runs, each after "OK to open one", one tab each.
- 07:16 UTC: `d_signscale()` and `_whole()` called in Python on today's files: the label rows read 64, 48 and 30 with stand-in names; "PDF/X-4" and "en-US" wrapped, the full stop left outside.
- 06:30 to 06:36 UTC: the poster's date, venue and ask lines with labels at 64, 48 and 30 pt (fontTools, Inter 4.0 static Bold); the placeholder's extent on the build of record's proof.
- 06:30 to 06:36 UTC: A45's line positions from its reading PDF (`pdftotext -bbox-layout`), and S106's and S107's boxes from `plates/a45.json`.
- 06:30 to 06:36 UTC: `phase4_ch25_build.py --check` under the lock; `_pf_fields(3, …)` on every row of today's preflight summary; the Rule 25.9 table's ink cells built in memory.
- 06:29 UTC: widths of S04's measure line and the grade line at 36 px from Inter 4.0's static Regular advance widths (no kerning), checked against `20261205_Slides-Open-Primaries-Briefing-3-Data-1920x1080.png`.

## Not tested

- Slide 3, the poster and page 10 as the repository's run orders build them (checked only on the engineer's scratch builds `b2`, `b5`, `b6`).
- Rule 25.9's table on the chapter page after `preflight_summary.py --write` (the engineer's item 8); the code is tested on today's summary only.
- The .pptx's slide 3 (positions in pt) and the slide PDF: not opened.
- The stacked distance table and the nowrap cells as built (the generator has not written the chapter; the page has not been rebuilt). Scales at 1,024 and 360 px: not measured.

### CD15c-M2, the opener at 390 and 360 px (07:30 to 07:33 UTC). CD15c-M2 done, 07:33 UTC

- `phase4_ch25_build.py`, `FAM`: under 35.5em the pieces keep one scale with the poster across the column (`--k: calc(100cqi / 2304)`), so the explainer and the letterhead stand side by side, the slide, the poster and the tent each on a row, and every name wraps inside its own piece. The wide formula (chat 15b's CD-S10) is unchanged. `s_opener` places each piece with `switch="none"` (DD12b-Q3: a frame too small for its overlay, which stays in the exports and on each rule's plate), so the opener has no "Show the live area" toggles; their words broke one to a line at 390 px.
- Ran under the lock: the generator (19 specimens, 0 waiting), then a scratch strict build (15,389,512 bytes, exit 0, 0 warnings).
- Checked on that build, one browser after "OK to open one", closed: at 1,440 px the five pieces at 0.153 to 0.154 (as before), at 1,024 px 0.116 to 0.117, at 390 px 0.125 to 0.127, at 360 px 0.112 to 0.114; at every width no name past its piece, no two names meeting, no switch, no sideways scroll (screenshots `design-director/strict/opener-*.png`, read at 390 and 1,440).
- **For the editor (via the main session):** the opener's caption says "on a phone the two Letter pieces draw larger than the other three", which is no longer true: on a phone all five now share one scale too, about an eighth of true size at 390 px (0.125), against about a seventh at 1,440 px (0.153).
- D4-xxx | The opener's pieces keep one scale on a phone, two Letter pieces to a row and the larger pieces one to a row, and its small frames carry no live-area switch | CD15c-M2: three pieces a row ran "Letterhead," into "Slide," and broke the toggles' words; the one scale now holds at every width

## Board 3

Board builder (DR-420), from 07:24 UTC. Brief: `20261205_Chat-15c-Board-3-Brief.md`, section 5.2. Scratch: `/tmp/claude-0/s/212966630483/scratchpad/c15c/board/`. Writes `work/build/scripts/phase-4/board3_build.py` and `work/boards/phase-4/board-3/` only.

### Where I am (board 3)

- 07:24 UTC: read the board brief whole, board 2's build (its form: words, decisions, helpers, CSS, check, capture), the creative director's chat 15b asks for board 3 and the craft reader's "For Dustin", V5's twelve pages (contact sheet), the twenty-page specs' running order and hand-over 1.5, the scores files, the README's sections, the producer route's log, the print inks file and DD15a-5.2, the DR-409 facts in the engineer's latest A44 facts.
- 07:26 UTC: a scratch copy of the project for the kit's sketches (`board/proj/`, work/build without exports and node_modules, which is linked; work/research, work/extract). The page of record landed (7ff791a4, 15,393,097 bytes). The browser gate said WAIT at 07:27 (two browsers open).

- 07:29 to 07:31 UTC: the poster sketches in the scratch kit (`board/proj/`, `print-piece.mjs` patched there by `board/patch_poster.py`, restored after; `oa-app.mjs build A48` with `--out`, `--exports` and `--plates` in `board/kit/`, under the lock, on the gate's words): A4's headline in Inter 700 at +0.03 em (0 faults) and A3's poster with no photograph (the first run faulted the line under the headline on 912 against the headline's line box; on 960 and 1,032, 0 faults).
- 07:30 to 07:33 UTC: paused for CD15c-M2 (above).
- 07:38 to 07:45 UTC: `board3_build.py` written; the press render of pages 8 and 14; the captures (the reader at 1,440 and 390 px from the page of record, 0a2a7db1; the arrow's sketch, which took three runs: a file:// font and a face added to the page's Inter family both drew nothing, so the sketch sets Inter's four arrows, subset by fontTools, in a family of their own on the arrow spans).
- 07:46 to 07:48 UTC: **the first build of the board stands**: `work/boards/phase-4/board-3/20261205_Phase-4-Board-3.html`, 126,822 bytes, 66 pictures, folder 67 files, 3.5 MB; one slot open (version 20's link). Built with `--draft` for that slot only.

### Drafts for the editor (W1; W2 for A3 and A4 once the creative director agrees; W3 the reply line)

The board prints these until the editor's words land (`EDITOR` in `board3_build.py`, keys `A1_rec`, `A1_why` and so on, and `W3`). The reply line today: "Board 3: items A1, A3, A4 and C1 as recommended; and by name, items A2, B1 and B2 as recommended." (A5 and B3 ask nothing.)

- **A1, Chapters 24 and 25 as built** (Gate 3 report, section 9; the creative director’s first pass, rescore and second look; this chat’s look).
  - Recommends: Approve chapters 24 and 25 with the application kit’s files A44 to A49, so they join the settled list.
  - Why: Every item meets the bar on all six criteria, every file passes its size check, and the board shows each page and piece at true size or at a stated scale.
- **A2, The print values of the seven brand colors** (DR-356; DD15a-5.2 and 5.3; the print inks file).
  - Facts: Every press file prints from one table: each color’s screen value converted through GRACoL 2013, the printing industry’s profile for white uncoated stock, keeping colors as measured against the paper and mapping screen black to the darkest the stock holds. Newsprint becomes a light ink flooded on white stock. Charcoal prints its type and fine lines from the black plate alone, over the colors under it. Each value is marked to be proofed.
  - Recommends: Approve the seven values as the values a printer proofs, Newsprint as a light ink on white uncoated stock, and no Pantone ink until a printer’s proof asks for one.
  - Why: The values come from the published profile for this stock and change no screen color; only a printed proof can show whether one needs to move.
- **A3, The poster’s photograph: a placeholder, or no photograph** (15b-CR-1; the craft reader’s “For Dustin” 2; the creative director’s risks; Q-04 stays open).
  - Facts: Today’s poster carries a labeled placeholder where a commissioned photograph would go: 1,536 by 576 pt, about a sixth of the sheet, holding notes for a photographer. The sketch takes it away. The headline takes the sign scale’s size for a poster with no photograph, 288 pt, the line under it follows, and the date, place, agenda and ask keep their places at the foot, so the sheet reads as two masses with a pause between them.
  - Recommends: Print the poster with no photograph until one is commissioned. The guide keeps the placeholder as the poster’s photograph form, so a producer with a commissioned picture knows its frame.
  - Why: A placeholder speaks to a photographer, and no one at a library door should read it; a published brief already drops its placeholder for the same reason, and the poster without one reads finished.
- **A4, The poster’s headline beside a sign standard’s letter spacing** (15a-DD-1; 15a-AL-7’s measures; the craft and accessibility readers disagree).
  - Facts: ADA 703.5, the federal standard for permanent signs, asks 10 to 35 percent of a letter’s height between letters. A poster is a temporary sign, which the standard leaves out (216.1), so we read it as a benchmark. The date, time and place set in Inter 700 with a little space between letters and meet it. The headline sets in Inter Tight 800 at chapter 06’s spacing, and its letters stand 0 to 15 percent apart. The craft reader would set sign headlines in Inter 700, so a sign speaks in one voice; the accessibility reader would keep chapter 06’s rules for display type read once from far away. The sketch sets the headline both ways at true size.
  - Recommends: Keep the headline in Inter Tight 800 at chapter 06’s spacing; the lines a reader acts on, the date, time and place, already set in Inter 700 and meet the benchmark.
  - Why: At 192 pt its capitals stand 1.94 in tall and read from about 16.5 ft, and in Inter 700 the headline loses the voice that marks it as ours; changing it would change Rules 06.1 and 06.4 for one kind of piece.
- **A5, A producer’s own explainer and slide** (DR-418; PR-3’s print and slide half; the producer route folder).
  - Facts: A producer can now make a print piece or a slide with their own words and charts, as they could a research brief: the README has a recipe for each, beside “A research brief”. The engineer proved the route with one explainer and one slide on the invented Wrenfield Public Library, and both pass every check.
  - Recommends: Information: the route exists for all three types, and a fresh simulated producer reruns the test in chat 16.
  - Why: Nothing to decide; the test that counts is a producer who has never seen the kit.
- **B1, The arrow in our own fonts** (BR-S1; the register’s row BR-S1 (the page); Engineer P’s measure).
  - Facts: Our pillar line sets an arrow between the four pillars. The guide’s Inter and Inter Tight files hold no rightward arrow, so the shell’s pillar row, page 20’s pillar line and the poster’s draw it in whatever face the reader’s system supplies. The press files already embed Inter’s own arrow.
  - Recommends: Add the four arrows, U+2190 to U+2193, from Inter to the guide’s two Latin font files.
  - Why: Then the arrow draws in our face on every screen, for 92 to 96 bytes a static face by Engineer P’s measure; the variable files’ cost is not measured, likely a few hundred bytes on the page.
- **B2, One rule for what an alt must carry** (15b-MS-1; AX-11).
  - Facts: The kit checks that each picture’s alt carries the words drawn in the picture. It counts a run of words as carried when they appear anywhere in the alt, so an alt can lose a word and still pass, as “03 The” did for “03 The bill”. Chapters 24 and 25 fixed their own alts. The stricter rule would check the approved chapters’ alts too, and any that miss a word would gain it.
  - Recommends: At the next shared kit change, count a run as carried only when the alt holds it whole, with each approved alt it changes listed before it lands.
  - Why: An alt is the picture’s words for a reader who cannot see it, and a word missing there goes unseen.
- **B3, Anything else in approved work** (This chat’s notes; the board’s own reading).
  - Facts: Nothing else in approved work came up in this chat’s round or in building this board. The short round changed chapters 24 and 25 only, and every approved export, A01 to A43, stayed byte for byte.
  - Recommends: Nothing to answer.
  - Why: The engineer’s run orders proved the approved files unchanged.
- **C1, Low and information-only items, each with its default** (CD-S11, 15b-EV-1, ED15b-2, 15b-MS-2, ER15b-4, ST-6, EP15-4).
  - Recommends: Each line’s default.
  - Why: None of these changes what a reader meets today, and each default says when it is done.

**A3 and A4, the studio's call from both drawings at true size (for the creative director's agreement, then the editor's W2):**
- A3: the form with no photograph until one is commissioned. Drawn, it reads as two masses, the headline at 288 pt with the line under it, then the date block, agenda and ask anchored at the foot as today, with a pause between them where the frame stood; the placeholder is a note to a photographer, and DD15a-2.1 already keeps a published brief free of placeholders. The guide keeps the placeholder form as the photograph form's template (Rule 16.8).
- A4: keep Inter Tight 800 at chapter 06's spacing. Drawn in Inter 700 at +0.03 em, the headline reads as one more information line and loses the display voice that marks the poster as ours; its capitals already read from about 16.5 ft, the benchmark binds no temporary sign, and the lines a reader acts on meet it. No change to Rules 06.1 and 06.4, so A4 sits in "as recommended", not by name.

### V5's twelve matched to the twenty (from the twenty-page specs' running order and hand-over 1.5, read against V5's pages)

| V5 page | What it was | Edition 06 page(s) that replace it |
|---|---|---|
| 1 | Cover, a black box for a photograph | 1, Cover (the crop of B, the three parts) |
| 2 | The reading route | 2, Contents (the three acts and the booklet map) |
| 3 | Executive summary, figures at 48 pt | 3, Key findings (figures at 99 pt) |
| 4 | Dark opener, "Who do they answer to?" | 4, Part one's opener |
| 5 | The question, a quote | 5, A resident's question (the quote at 44 pt) |
| 9 | Household perspective, a house icon and 20 | 6, One household (the 20 at 198 pt) |
| 6 | Process, every handoff | 10, The route in four lanes |
| 7 | Budget, 100 units | 11, The budget |
| 8 | Process review, 5 and 3 | 12, The revised route (5 and 4 at 198 pt) |
| 10 | Questions to carry forward, with a 160 pt meeting card | 15, Four moves; 16, The meeting |
| 11 | Sources and methods | 18, Sources and methods |
| 12 | Back cover | 20, Back cover |
| none | | 7, 8, 9, 13, 14, 17 and 19 are new: a day in hours, part two's Prussian opener, the reading key, the timeline, part three's opener, after the meeting, about this brief |

### Requests (board 3)

- **Creative director (via the main session):** A3 and A4's recommendations above, from the sketches at true size (`#x-a3`, `#x-a4` on the board; the scratch kit's proofs in `board/kit/nophoto/exp/` and `board/kit/inter700/exp/`): agree or give yours, so the editor can write W2.
- **Main session:** version 20's link for the information section (`VERSION_20` in `board3_build.py`); the board builds with `--draft` until it lands.
- **Editor:** W1 to W3 from the drafts above; a read of the board's text when the main session asks.

### Done (board 3)

- `work/build/scripts/phase-4/board3_build.py` (new), on board 2's form: it imports board 2's CSS, theme script, token reader and banned-word list; a build that reads, `--capture` (one browser, on the gate's words) and `--press` (Ghostscript). Every table stacks under 760 px with each cell named by its head.
- `work/boards/phase-4/board-3/20261205_Phase-4-Board-3.html` and `img/` (66 lossless WebP): the decisions in DR-368's groups (A1 to A5, B1 to B3, C1 with seven defaults) and the reply line; A2's table with screen and simulated print swatches (the print values back through the profile, relative colorimetric); A3's two posters at one third and their tops at true size; A4's headline at true size both ways with the 15a-AL-7 measures, and both posters at one eighth; A5's two contact sheets; B1's pillar row today and with Inter's arrow at true size and 8x, and page 20's line today; DR-417's block 01 before and after; DR-409's shares (cover, parts, every spread, the booklet) and DR-416's per piece; Rule 24.12's lengths; the press readings, pages 8 and 14 simulated through the profile, and the five rows waiting on a proof; Rule 01.9; the page weight; A1's twenty pages spread by spread with V5's matches, the reader at 1,440 and 390 px, the pieces at true size, the slides at half with slide 3's head at true size, the poster at a third with its headline and labels at true size; the scores table (first pass, rescore, second look, this chat); the README's three sections.

### Tested (board 3)

- Between 07:46 and 07:48 UTC (no clock read between), one browser after "OK to open one", closed: no sideways scroll at 1,440, 1,024, 390 and 360 px (the first run scrolled to 651 px at 390 and 360 on the narrow tables, which now stack); axe 0 violations at 1,440 and 390 px in light and dark, and at 1,024 and 360 px in light.
- Each build's text check: 0 dashes, 0 filler or corporate words, 0 straight apostrophes between letters, no heading skips, no duplicate ids; one slot (version 20).
- `check-dimensions.py`: 228 of 228 exports pass (read by the build).
- The crops read on a contact sheet at reduced size: A4's two headlines, the poster's headline and date block (re-cropped once: the first cut "Thursday,"), slide 3's head, page 20's pillar line and its arrow at 8x, DR-417's block 01 before and after (re-cropped once: a descender stub at the top).

### Not tested (board 3)

- The board in a browser after the last two crops and the shares' wording (rebuilt by 07:48 UTC; the scroll and axe run was on the build before them).
- A screen reader and a keyboard walk of the board; the Charcoal theme at 1,024 and 360 px.
- Whether the arrow in page 20's proof and the poster's comes from the same system face as the shell's (read by eye at 8x only).

### Words for (board 3), 07:51 UTC

| Key | Where | What I need | Fit |
|---|---|---|---|
| W2, A3 and A4 (if the editor's W2 lacks it) | Items A3 and A4 on the board | The creative director agrees with both calls (`20261205_Chat-15c-CD-Look.md`, "## Board 3, A3 and A4"). If Dustin takes A3, the poster that prints carries its headline at 288 pt: capitals 2.91 in tall (288 × 0.7275 ÷ 72), about 24 ft by the same ADA 703.5.5 benchmark (6 ft plus 1 ft for each 1/8 in over 5/8 in: 24.3), beside today's 192 pt, 1.94 in, about 16.5 ft. A4's words should give both | A sentence in A4's facts or reason |

### Done (board 3), continued

- 07:51 UTC: the creative director's two fixes. The board's A3 now says the placeholder is about a fifth of the sheet (19.8 percent; 1,536 by 576 pt of 1,728 by 2,592). DD15a-4.4's no-photograph column records the sketch, each row marked "(chat 15c, A3 sketch)": the headline on 528 and 816 as before; the line under it on 960 and 1,032; the date on 1584 and 1680, the time, venue and room on 1776, 1848 and 1920, "Bring a question" on 1920 and 1968, the agenda heads on 2064 and 2112 with text to 2304, the card 2352 to 2493 on the bottom margin, all as the photograph form; the earlier raise of the date to 1104 would leave the foot empty under a floating card.
- 07:52 UTC: the editor's words placed ("board 3 words and read done, 07:51 UTC"): its 18 `<item>_rec` and `_why` entries and `W3`, copied by script into `EDITOR` in `board3_build.py`; and its read's fixes 1 and 3 to 9 made in the build: the lede says nine items are set out and seven ask for an answer; group B's introduction names B3 as asking nothing; B1's "not ours" goes; "Pages 8 and 9 have no V5 page before them" (plural case); the weight's "it is reported, and nothing is cut to meet it"; the press table's "Black-only marks printed over"; the checked date in words (`words_dates()`). Fix 2 (A1's "eight of nine") reads from the scores file, so it follows the creative director's next look by itself. The weight figure is the page of record the board names (0a2a7db1, 15,389,482 bytes); 7ff791a4 was its predecessor. Rebuilt with `--draft` (one slot, version 20): text check clean, 127,557 bytes, 66 pictures.
- Not placed, for the main session: the editor's finding in the plates' alts ("Its words:" tails split at line ends: the poster's kicker loses "part"), for the engineer, the same family as B2. And the 288 pt headline's distance (about 24 ft) for A4's words waits on the editor (Words for, 07:51 UTC).
- 07:53 to 07:55 UTC: the editor's changed `A1_why` and `A4_why` placed (the latter with the 288 pt headline, 2.91 in, about 24 ft); A1's facts and the scores table read the creative director's `third_look` on C25, so A1 now says all nine changed items pass; the scores note says "the latest score where an item was looked at again". Rebuilt with `--draft` (one slot, version 20): text check clean, 127,834 bytes, 66 pictures, folder 67 files. Then, one browser after "OK to open one", closed: no sideways scroll at 1,440, 1,024, 390 and 360 px; axe 0 violations at 1,440 and 390 px in light and dark and at 1,024 and 360 px in light. (The editor's notes stamp these changes 07:58 and 08:00 UTC; my clock read 07:53 and 07:54 around them.)
- 07:59 to 08:04 UTC, the creative director's board review (`20261205_Chat-15c-CD-Board-Review.md`): **M2** made: B1 now shows page 20's pillar line today and with Inter's arrows, at true size and 8x, a labeled studio sketch: the kit's own page 20 HTML from the engineer's build of record (copied to `board/page-p20.html`), drawn at the proof's 2x with Inter's four arrows (subset, a family of their own) on its `.rp-sep` spans; the same page drawn without them matches the proof pixel for pixel, and the sketch differs only in the box (298, 1872) to (725, 1893), the arrows. **M1** (my lede joined two versions: "asks you sets out") fixed to the editor's words; the editor's `PRESS_NAMES` placed in the press table. **Shoulds** made: A3's two posters whole side by side at a quarter (576 px each); slide 3's true-size crop in a scroll box; a new "What the reviews changed, before and now" in A1: page 3, page 7's chart, A45's back (the review's exports from commit 3e45fc43 by `git show`, into `board/pre15b/exp/`) and Rules 24.8's correct, 25.6's and 25.7's failure plates (the review's page rebuilt in scratch from 3e45fc43's work/build, `board/pre15b/page/guide.html`, 15,343,218 bytes, exit 0, beside the page of record; captured at 1,440 px), each pair at true size with alts that carry the plates' words.
- Rebuilt with `--draft` (one slot, version 20): text check clean; 138,231 bytes, 80 pictures, folder 81 files, 4.1 MB. One browser on the gate's words, closed: no sideways scroll at 1,440, 1,024, 390 and 360 px; axe 0 at 1,440 and 390 px in light and dark and at 1,024 and 360 px in light.
- 08:44 to 08:46 UTC: the four-width check's ruling (the six faults fixed in the apply pass, version 20 after it). The editor's `A1_check` placed as a paragraph under A1's facts and its `V20_note` in place of version 20's slot. **The board built final** (no `--draft`): 0 slots, text check clean (0 dashes, 0 filler or corporate words, 0 straight apostrophes between letters, no heading skips, no duplicate ids); page 138,964 bytes, 80 pictures; the folder 81 files, 4,078,666 bytes. One browser on the gate's words, closed: no sideways scroll at 1,440, 1,024, 390 and 360 px; axe 0 violations at 1,440 and 390 px in light and dark and at 1,024 and 360 px in light. The apply pass's exemptions are in "Not fixed" (15c-GC-1).
