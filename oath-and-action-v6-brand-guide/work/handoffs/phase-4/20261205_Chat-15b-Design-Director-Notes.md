# Chat 15b: design director's notes (fix pass)

Started 04:10 UTC, December 5, 2026. Owner: oa-design-director (new run). Brief: `20261205_Chat-15b-Fix-Brief.md`, section 4.4. Scratch: `/tmp/claude-0/s/674283239149/scratchpad/c15b/fix/design-director/`.

## Where I am

- 04:10 UTC: read the role file, the fix brief, the review brief's sections 1, 3 and 8, the log from chat 15 on (searched) and chat 15's design director's notes. Starting DD15-8, then DD15-7.
- 04:12 UTC: DD15-8 and DD15-7 done (Done). Nothing written into the chapter, specimens or manifests: the readers are still reading. Waiting for the readers' addenda in the fix brief's section 6.
- `phase4_ch24_build.py --page-words A44`'s `hyphenation`: done, Engineer R's now, 04:12 UTC.
- 04:13 UTC: addendum 6.1 (CE-4, CE-9, DF-1) taken; 04:16 UTC: CE-4 and CE-9 recorded in the twenty-page specs, DF-1 answered under "Words for". Addenda 6.2 (ST-12) and 6.3 (CR-M1, CR-M4, CR-M5, CR-M6, CR-S2, CR-S3, CR-S9, CR-S10, CR-S11, CR-S13) taken at 04:17 UTC; working through them, generators run into scratch only.

## Routine calls

- D4-xxx | Page 13's offset (Should 10) is declined: S110 keeps its top on 280.5 and the build applies no offset | S110 runs across the page on one date axis (DV15-17), so no row of it can sit on page 12's 462; landing the March 3, 2026 label there pushes the drawing's foot to 650.6, and landing its dot there lifts its top to 224.7, above the chart label
- D4-xxx | `--page-words A44` prints the editor's `HYPHENATION` unchanged under `hyphenation`, and only for A44 | `report-page.mjs` reads `words_all().hyphenation` from A44's entry, and A03 draws through the same call; `print-piece.mjs` and `slide-deck.mjs` set `hyphens: manual` and read no break list, so chapter 25's generator needs no key

## Contracts

### DD15b-C1. `--page-words A44` (amends chat 15's DD15-C1, 04:12 UTC)

- `python3 -I work/build/scripts/phase-4/phase4_ch24_build.py --page-words A44` now prints `{"A44": {"series", "locked", "pages", "reader", "order", "report", "pacing_alt", "view_alts", "hyphenation"}}`.
- `hyphenation` is the editor's `HYPHENATION` from `phase4_ch24_words.py`, copied unchanged: `{word: the word with each allowed break as a plain hyphen}`. On the run of 04:11 UTC it holds 15 words, from "candidates": "candi-dates" to "unenrolled": "unen-rolled". If the module drops the dict, the key prints `{}`.
- `--page-words A03` and `all` are as before (A03 is the editor's `A03`; the renderer reads the break list from A44's entry for both).

## Words for

| Key | Where | What I need | Fit |
|---|---|---|---|
| DF-1, `R['25.6']` `rule` and `specs` "Chart" (answer to the editor) | Rule 25.6 | "The area" is the chart's area on the slide: the columns it spans on the 1,920 by 1,080 px slide, measured in slide pixels. On the data slide S04 spans columns 1 to 12, 1,680 px, so the kit draws it at 1,680 ÷ 2.8 = 600 kit px and the slide sets it 2.8 times. The 2.8 sets the kit's 13 px chart labels at 36.4 px, above the slide's 36 px floor for chart words (AL15a-10). A plain form: "draws an approved chart from the chart kit at its width on the slide divided by 2.8 (S04: 1,680 px of slide, 600 kit px), so its smallest labels print at 36 px or more" | The rule's sentence as the editor fits it |

## Done

### CE-4: page 9's band glosses all four labels, recorded 04:15 UTC

- Twenty-page specs, page 9, the labels row, corrected in place and marked "(chat 15b, CE-4)": the band draws Finding, Association, Estimate and Illustration in the editor's order, in columns 1 to 3, 4 to 6, 7 to 9 and 10 to 12 (117 pt each, the rail's measure), chips on 660 and glosses on 676.5 and 690.25, at most 2 lines; `labels_head` is not printed.
- Measured with the guide's Inter at 10 pt (a static 400 instance of `20261111_Inter-Latin.woff2` in the accessibility reader's scratch, fontTools advance widths, greedy breaks at 117 pt): Finding's gloss (45 characters) and Estimate's (44) set in 2 lines; Association's (52) and Illustration's (45) set in 3. **For the editor:** cut those two to about 40 characters (two lines of about 23). **For Engineer R:** draw four where the renderer draws "the three other labels" (`report-page.mjs` near line 780: no filter on the specimen's own label, `labels.length !== 4` as the fault, columns `1 + 3 * i`, `SPAN(3)`); a third gloss line falls on 703.75, past 693, and stays a fault.

### CE-9: page 7's table and reading guide do not fit, recorded 04:16 UTC

- Twenty-page specs, pages 6 and 7, a paragraph marked "(chat 15b, CE-9)" under the slots table. Measured on the build of record (`plates/a44.json`, view `p07`): the rail (columns 10 to 12, 117 pt) holds its two notes and "See page 16" from 478.5 to 690.25; the drawing runs 528 to 642.7 and the source line sits on 693. The table needs ten rows (165 pt at the rail's pitch) and about 150 pt across ("11 a.m. to 1 p.m." measures 73.5 pt at 10 pt). The reading guide, in body at 332 pt as page 11 sets it, fits only if the drawing moves to 561, off page 6's 528 (Should 9's shared chart band), and with the two-line measure line the drawing would then end on 692.2, on the source line.
- So neither is drawn. **For the editor:** change the claim (page 18's Method, Rule 24.9) to say where the values print; S109 marks every two-hour block in both rows. If you want the guide printed, its sentence can join the measure line within that line's two lines of 332 pt (about 125 characters at caption 10 pt), which moves no datum. **For Engineer R:** nothing to draw.


### DD15-8: the break list reaches the renderer, 04:11 UTC

- `work/build/scripts/phase-4/phase4_ch24_build.py`, `a44()`: adds `d['hyphenation'] = dict(getattr(WD, 'HYPHENATION', {}) or {})`, and the docstring names the key. Nothing else in the file moved.
- Run under the lock: `--page-words A44` exits 0 and prints the key with the editor's 15 words; `--check` prints "running order of 20 pages checked; 13 rules, 27 specimens built (37,557 bytes before the kit's frames), 0 waiting, 0 words not written yet".
- **For Engineer R** (fix brief 4.2.2): the key is `A44.hyphenation`, the name `report-page.mjs` already reads in `soft_hyphens()` and in the second pass's `hyph` set. Two things I saw in the renderer while confirming the key, yours to judge:
  1. `soft_hyphens()` tests `broken.replace('-', '') !== word`, which removes the first hyphen only, so a word with more than one listed break is skipped whole. The list has one: "unaffiliated": "unaf-fil-i-ated". Under the 8 4 4 rule its breaks after "unaf" (4 and 8) and after "unaffil" (7 and 5) are allowed and the one after "unaffili" (3 after) is not. Either test with every hyphen removed and place the allowed breaks, or leave the word unbroken and say so.
  2. The rule's other limits (never two hyphenated lines in a row, never in a heading, label, figure or source line, never the same word at the same height in a neighbouring column) are the line check's; the first two are in `report-page.mjs` at lines 1452 to 1466. I did not find the neighbouring-column test there.
- I did not build A44 with the key, since the line check and the pages are Engineer R's to prove (4.2.2).

### DD15-7: page 13's offset declined, recorded 04:12 UTC

- `work/handoffs/phase-4/20261205_Chapter-24-Twenty-Page-Specs.md`, hand-over 4, page 13's "Drawing (full band)" row, corrected in place and marked "(chat 15b)":
  - The drawing's words now describe S110 as built: one date axis from November 2025 to January 2027 with six numbered events, each labeled with its whole date and short words on a leader to its dot (DV15-17), in place of chat 15's lanes and shaded stretch. Its height on the build of record, 259.3 pt, foot on 539.8.
  - Should 10 is declined, with the measures: on the build of record (`plates/a44.json`, view `p13`, S110's viewBox 641 by 330 drawn 503.643 pt wide) the March 3, 2026 label prints on 351.2 and its dot on 517.8. Landing the label on 462 would put the foot on 650.6, past 544.5; landing the dot there would lift the top to 224.7, above the chart label's 264. The top stays on 280.5 and the build applies no offset. `report-page.mjs` holds no offset code (searched for "462" and "Should 10"), so no build change follows.
- The words reader's CE-6 and its page 13 alt note (S110 draws neither this brief's date nor a scheduled mark) are not mine to rule; if the drawing changes, I correct this row again.

### CR-M1 and AX-1: no stand-in reaches the page, 04:20 UTC

- `phase4_ch24_build.py`, `f_wrong_tagline()`: a string from the editor (`R['24.12']['fail_tagline']` is one) is wrapped in a list, so `s-24-12-failure` reads "A country that answers to the people." (the chapter's specimens grow 11 bytes, 37,557 to 37,568, before the kit's frames). `phase4_ch25_build.py`, `f_address()`: the same for `R['25.4']['fail_lines']`.
- Both generators: a new `stand_ins(ch, specs)` scans the chapter JSON, every specimen's HTML and its manifest entry for "⟦"; the generator prints each one, `--check` exits 1 on any, and a write refuses while one is left. Tested on a planted fragment and on the live build (0 in each chapter).

### CR-S9 (DD15-8 for chapter 25), 04:21 UTC

- `phase4_ch25_build.py --page-words` prints `hyphenation` (the editor's chapter 25 `HYPHENATION`, unchanged) in every application's entry, A45 to A49, at the entry's top level beside `piece` or `slides`. Run under the lock: 15 words in each. **For Engineer P:** `print-piece.mjs` and `slide-deck.mjs` can read `words(id).hyphenation`; until a renderer places breaks, the pieces never hyphenate (`hyphens: manual`). **For the editor:** the craft reader asks that chapter 25's list import chapter 24's rather than copy it.

### CR-S2, CR-S3, CR-S13: the chart pages' heads, recorded 04:24 UTC

Twenty-page specs, pages 10 to 13, corrected in place and marked "(chat 15b)". One form for a chart page's evidence line: the evidence chip, the grade line, then the "Illustrative data" chip ending the line, 16.5 pt over the drawing's top (Rule 13.8), as page 10 already sets it; a page's head then holds its kicker and headline alone.
- Page 11: the evidence line moves from 66 to the chart label's row (330 in the specs), so its three labels no longer stack under the kicker.
- Page 12: gains that evidence line on 247.5, the chart label's row. **For the editor:** page 12 (`revised_route`) needs `evidence_label` and `grade_line`.
- Page 13: the headline drops from Headline XL 44/49.5 to page 12's Headline 32/33 (115.5, 148.5), the intro to 181.5 and 203.5, the evidence line to 247.5, so pages 12 and 13 share their head, intro and evidence baselines (CR-S3); the drawing starts on 264, its foot on 523.3; the notes on 561, the source line on 610.5, the rail's reason from 561 (at most 6 lines), "See page 16" on 676.5.
- Page 10 (no headline): its evidence line moves to 82.5 and the drawing to 99 only if S100 stands at most 577.5 pt (735 kit px); it stands 583 pt (742 kit px) on the build of record, so 66 holds until then (Requests, Engineer P; Not fixed).
- **For Engineer R:** draw the four pages so; `report-page.mjs` places these slots.

## Requests

None yet.

## Not fixed

| Code | Source | Where | What is wrong | Suggested fix | Why not made | Status |
|---|---|---|---|---|---|---|

## Tested

- `flock ... python3 -I work/build/scripts/phase-4/phase4_ch24_build.py --page-words A44` (04:11 UTC): exit 0; the JSON's keys are hyphenation, locked, order, pacing_alt, pages, reader, report, series, view_alts; `hyphenation` equals the editor's 15-word dict.
- `flock ... phase4_ch24_build.py --check` (04:11 UTC): exit 0, 13 rules, 27 specimens, 0 waiting, 0 stand-ins; it writes nothing.
- Page 13's measures read from `work/build/app-kit/plates/a44.json` (view `p13`): S110's box at top 280.5 pt, 503.643 by 259.286 pt; its viewBox 0 0 641 330; the March 3, 2026 label at y 90 and its dot at cy 302; the arithmetic checked by script.
- `git status`: my changes are `phase4_ch24_build.py`, the twenty-page specs and these notes; no chapter JSON, specimen or manifest moved.

## Not tested

- A44 built with the break list (Engineer R's item 4.2.2): which narrow blocks take a soft hyphen, and whether pages 1 to 20 still pass the line check.
- The strict guide build: no chapter output changed, so I did not run it.
