# Chat 15c: design director's notes

Started 06:26 UTC, December 5, 2026. Owner: oa-design-director. Brief: `20261205_Chat-15c-Brief.md`, section 4.2. Scratch: `/tmp/claude-0/s/212966630483/scratchpad/c15c/design-director/`. After this round the main session resumes me as the builder of Phase 4 board 3.

## Where I am

- 06:26 UTC: read the role file, the brief's sections 1 to 5, Engineer P's chat 15b Requests (CR-S14's measures), `slide-deck.mjs`'s data slide and DD15a-4.3.
- 06:30 UTC: CR-S14's form recorded in DD15a-4.3 (P05 data row, marked "(chat 15c, CR-S14)"); the two Requests lines below written. Next: PR-7, 15b-MS-3, AX-12, DD15b-1.

## Routine calls

- D4-xxx | Slide 3's evidence line moves left, under the section label, on baseline 192, with the title on 288 and the measure line on one line on 360; S04 keeps 408 to 970.8 | One place for the evidence line in every piece (CR-S14); a one-line measure line frees the 48 px the move needs, while moving S04 down would end it on 1,018.8, past 984; baseline 180 would put the chip 2.9 px under the lockmark

## Requests

- **Editor, `phase4_ch25_words.py`, `PIECES['P05']['measure_line']` (CR-S14):** slide 3's measure line on one line: at most 90 characters, and it must set inside 1,680 px at slide caption (Inter 400, 36 px; S04's whole line is 154 characters, 2,669 px, its first 91 characters 1,610 px). It frames S04, so the evidence reader signs it; S04's whole measure line goes to the speaker notes beside its whole title and source line (DR-373's form), and Rule 25.6's "In the notes" row may name it.
- **Engineer, `slide-deck.mjs` `data()` (CR-S14, DD15a-4.3 P05 row):** draw the evidence line (chip, 18 px, grade line, as today) left-aligned at x 120 on baseline 192, width `SPAN(12)`, no wrap, its deck record `x: 120, bl: 192, align: 'left'`; the header row keeps only the lockmark and the section label; the title on 288 (from 240); the measure line on 360 (from 312) in one line, with a build fault if it sets a second line; S04 from 408 and the footer row on 1032 unchanged. The .pptx follows at pt = px / 2 (x 60 pt; baselines 96, 144 and 180 pt).

## Done

### CR-S14, slide 3's evidence line: the form, 06:30 UTC

- Recorded in `20261201_Chapter-24-25-Specs.md`, DD15a-4.3, the P05 data row, marked "(chat 15c, CR-S14)". The evidence chip and grade line move from the header row's right end to the left, at x 120 on baseline 192 (unit 8); the title moves from 240 to 288 (unit 12); the measure line sets one line on 360 (unit 15), the slide's own short form; S04 keeps 408 to 970.8; the footer row keeps 1032.
- Measured (Inter 4.0 static faces, fontTools; the current line's widths checked against the export's pixels, 1,610 px computed against about 1,601 seen): the chip's box runs 33.1 px above its baseline to 3.9 px below (158.9 to 195.9 on 192), 14.9 px under the lockmark's foot and 26.9 px under the section label's baseline; the title's caps (0.728 em) start on 229.8, 30.3 px under the grade line's "y" (199.5) and 33.9 px under the chip; the measure line's caps sit 28.5 px under the title's descenders, the gap the slide has today.

## Not fixed

| Code | Source | Where | What is wrong | Suggested fix | Why not made | Status |
|---|---|---|---|---|---|---|

## Tested

- 06:29 UTC: widths of S04's measure line and the grade line at 36 px from Inter 4.0's static Regular advance widths (no kerning), checked against `20261205_Slides-Open-Primaries-Briefing-3-Data-1920x1080.png`.

## Not tested

- The drawn slide 3 (the engineer draws it; I check the proof when it lands).
