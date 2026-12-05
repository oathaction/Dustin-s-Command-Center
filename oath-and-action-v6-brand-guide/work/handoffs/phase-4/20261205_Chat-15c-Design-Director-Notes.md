# Chat 15c: design director's notes

Started 06:26 UTC, December 5, 2026. Owner: oa-design-director. Brief: `20261205_Chat-15c-Brief.md`, section 4.2. Scratch: `/tmp/claude-0/s/212966630483/scratchpad/c15c/design-director/`. After this round the main session resumes me as the builder of Phase 4 board 3.

## Where I am

- 06:26 UTC: read the role file, the brief's sections 1 to 5, Engineer P's chat 15b Requests (CR-S14's measures), `slide-deck.mjs`'s data slide and DD15a-4.3.
- 06:30 UTC: CR-S14's form recorded in DD15a-4.3 (P05 data row, marked "(chat 15c, CR-S14)"); the two Requests lines below written; the main session told.
- Between 06:30 and 06:36 UTC (no clock read between): PR-7 made in `phase4_ch25_build.py` (Done), `--check` under the lock, 0 waiting, 0 stand-ins; then 15b-MS-3 recorded in DD15a-4.1 (Done).
- 06:36 UTC: AX-12, the engineer's question of 06:34 answered (Requests, Words for; DD15a-4.4's photograph and date rows). Next: DD15b-1's check when A44 lands, CR-S14's and AX-12's proofs when drawn.
- 06:38 to 06:40 UTC: slide 3 (`engineer/b2`), the poster (`b5`) and page 10 (`b6`) checked against their rows on the engineer's scratch builds (Done); the keylines answered. All five items done; handing back. Left for the run orders: the repository's A44, A45, A47 and A48 and the rewritten preflight summary, which the creative director's look reads; I read them again when resumed for board 3.

## Routine calls

- D4-xxx | Slide 3's evidence line moves left, under the section label, on baseline 192, with the title on 288 and the measure line on one line on 360; S04 keeps 408 to 970.8 | One place for the evidence line in every piece (CR-S14); a one-line measure line frees the 48 px the move needs, while moving S04 down would end it on 1,018.8, past 984; baseline 180 would put the chip 2.9 px under the lockmark

- D4-xxx | Rule 25.9's ink cell prints the summary's `tac_max` (the separations' largest total, overprint simulated) and passes only where the summary's `passes` holds and `tac_max` is at or under `tac_limit` | PR-7: the largest single vector ink (261) understated A45's front (276.1); a cell never prints a figure over 280 beside "Passes."
- D4-xxx | A48's date sets in two lines, "Thursday," on 1584 and "November 5" with its 64 pt label on 1680, and the photograph frame shortens to 1536 by 576 pt (864 to 1440) | AX-12's 64 pt label cannot follow the date on one line (1,734 pt against 1,536), the poster has no slack under the time (the ask's card ends on the bottom margin), and a label alone on its own line would start a line, which DD15a-2.1 forbids
- D4-xxx | A45's notes and sources keep the full measure (CD-S15 measured, not made) | The two columns need about two more units than the back holds; they would come from the reading guide's words or the glossary's band, and each citation already reads as its own paragraph

## Words for

| Key | Where | What I need | Fit |
|---|---|---|---|
| AX-12, `PIECES['P06']['photograph']['lines'][2]` ("About 2:1, cropped from a 3:2 original · Black and white · Shot list, row 4") | A48, the photograph placeholder | The frame is now 1536 by 576 pt, about 8:3 (2.67:1), from the same 3:2 original; the file needs at least 6,400 by 2,400 px at 300 ppi. Any other place that gives the poster photograph's ratio or file size (the shot list's row 4, Rule 25.7's words, the poster's alt) changes with it | One line in the frame (about 1,440 pt at 30 pt) |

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

## Not fixed

| Code | Source | Where | What is wrong | Suggested fix | Why not made | Status |
|---|---|---|---|---|---|---|

## Tested

- 06:40 UTC: page 10 from `engineer/b6`: the proof at half size, its head and foot at true size, the reading PDF's line boxes, S100's box in the scratch plate; page 12's evidence line at true size.
- 06:39 UTC: A48 from the engineer's scratch build `b5` (the poster proof whole at a quarter size, its lower third at half size).
- 06:38 UTC: slide 3 from the engineer's scratch build `b2`, read at true size (1,920 by 1,080) and its head cropped at true size.
- 06:30 to 06:36 UTC: the poster's date, venue and ask lines with labels at 64, 48 and 30 pt (fontTools, Inter 4.0 static Bold); the placeholder's extent on the build of record's proof.
- 06:30 to 06:36 UTC: A45's line positions from its reading PDF (`pdftotext -bbox-layout`), and S106's and S107's boxes from `plates/a45.json`.
- 06:30 to 06:36 UTC: `phase4_ch25_build.py --check` under the lock; `_pf_fields(3, …)` on every row of today's preflight summary; the Rule 25.9 table's ink cells built in memory.
- 06:29 UTC: widths of S04's measure line and the grade line at 36 px from Inter 4.0's static Regular advance widths (no kerning), checked against `20261205_Slides-Open-Primaries-Briefing-3-Data-1920x1080.png`.

## Not tested

- Slide 3, the poster and page 10 as the repository's run orders build them (checked only on the engineer's scratch builds `b2`, `b5`, `b6`).
- Rule 25.9's table on the chapter page after `preflight_summary.py --write` (the engineer's item 8); the code is tested on today's summary only.
- The .pptx's slide 3 (positions in pt) and the slide PDF: not opened.
