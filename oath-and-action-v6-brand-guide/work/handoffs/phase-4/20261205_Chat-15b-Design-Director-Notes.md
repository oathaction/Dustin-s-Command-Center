# Chat 15b: design director's notes (fix pass)

Started 04:10 UTC, December 5, 2026. Owner: oa-design-director (new run). Brief: `20261205_Chat-15b-Fix-Brief.md`, section 4.4. Scratch: `/tmp/claude-0/s/674283239149/scratchpad/c15b/fix/design-director/`.

## Where I am

- 04:10 UTC: read the role file, the fix brief, the review brief's sections 1, 3 and 8, the log from chat 15 on (searched) and chat 15's design director's notes. Starting DD15-8, then DD15-7.
- 04:12 UTC: DD15-8 and DD15-7 done (Done). Nothing written into the chapter, specimens or manifests: the readers are still reading. Waiting for the readers' addenda in the fix brief's section 6.
- `phase4_ch24_build.py --page-words A44`'s `hyphenation`: done, Engineer R's now, 04:12 UTC.
- 04:35 UTC: chapter 25 written under the lock (its generator after Engineer P's PR-1 kit build of 04:32 to 04:33 UTC and the editor's opener words of 04:35): `25-print.json`, `manifest-print.json` and `s-25-opener` moved against the main session's 04:35 snapshot, which already held my other chapter 25 changes from the PR-1 run. CD-S10 keeps all five pieces: the strict build's projection leaves 114,744 bytes under 16 MB, over the 50,000 line (Done).
- 04:31 UTC: chapter 24 written into the repository under the lock (the generator's first run of the run order): `24-reports.json`, 27 specimens, `manifest-reports.json`; 18 files moved, all chapter 24's. The editor's words for CD-M5 and CD-M7 landed in my contract's shape by 04:31. Waiting on: Engineer R's A44 and A03 kit build (then the generator's second run), and for chapter 25 the editor's `R['25.7']['scale_*']` words and Engineer P's PR-1 (then its run order).
- Fix pass: my code and specification items done at 04:31 UTC, except the runs and items that wait on other owners (Not fixed). Not "done" until chapter 25 is written and both second runs are made.
- 04:27 UTC: "Words for" holds the keys the generators now wait on (CD-M5, CD-M7, CR-M4); readers done (6.7).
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
| CD-M5, `R['24.6']['fail_head']` and `R['24.6']['fail_text']` (strings) | `s-24-6-failure`: a key finding as a vague summary sets it, H4 head over a body sentence, no figure | The head: one line of a finding with no figure (at most 40 characters). The sentence: the summary the failure caption quotes, "the budget shows a clear pattern", with no figure, one or two sentences | At most 24rem wide, about 140 characters |
| CD-M7 and PR-4, `R['24.12']['lengths']` | Rule 24.12's correct plate, under the L6 strip | `{"head": [3 heads: pages, sheets of 11 by 17 in, pages in order], "rows": [[pages, sheets, the pages in order] for 4, 8, 12, 16, 20 and 24], "rules": the rules for any length}` from hand-over 5.1 of the twenty-page specs, in the guide's words; spell out the 12-page row (chat 15a's order as corrected) instead of "as chat 15a's", and the 20-page row as Research brief 01's order. The first cell of each row is the page count as digits; the build checks each is a multiple of four and that 20 is there | Rows as long as they need; the table wraps on a phone |
| CD-M7 and PR-4, `R['24.12']['templates']` | The same plate, after the lengths | `{"head": [3 heads: template, pages in Research brief 01, what it holds], "rows": {slug: [name, slots]}}` with one row for each of the seventeen slugs: `cover`, `contents`, `summary`, `opener`, `narrative`, `case-study`, `reading-key`, `system-map`, `evidence`, `comparison`, `timeline`, `action`, `ask`, `follow-through`, `sources`, `about`, `back-cover`. The build prints the pages from the running order (opener: 4, 8, 14) and fails if a slug is missing or extra. "Slots" names each template's parts in reading order, from hand-overs 3 and 4 (PR-4 asks for the slots) | One cell each |
| Rule 24.12 and 24.5 captions and alts | `R['24.12']` correct caption and alt; `R['24.5']` caption and alt, `view_alts` | 24.12's plate now holds the strip, the lengths table and the templates table. 24.5's right frame is now the whole cover (view `p01`, whose alt the build takes from page 1's own alt; CD-S9), so "beside the cover in its crop" changes | |
| CR-S2, `_PAGES['revised_route']['evidence_label']` and `['grade_line']` | Page 12's new evidence line on 247.5, ended by the "Illustrative data" chip | As pages 10, 11 and 13: "Illustration" and a grade line naming the record and its period | At most 60 characters after the first chip |
| CE-4, `_PAGES['reading_key']['labels']` glosses | Page 9's band of four, 117 pt each | Association's (52 characters) and Illustration's (45) set in 3 lines at 117 pt; cut each to two lines | 30 to 42 characters, about 23 a line |
| CR-M4, `R['25.7']['scale_head']`, `['scale_rows']`, `['scale_close']`, `['scale_ft']` | `s-25-7-correct`: the sign scale table under the poster | `scale_head`: four heads (style; size and leading, in points; cap height, in inches; read from). `scale_rows`: `{key: name}` for the poster's nine styles, keys `sdisplay`, `sinfol`, `sinfo`, `sinfos`, `skicker`, `sread`, `sheads`, `stext`, `slabel` (the 15a specs, 4.4's sign scale: Sign display, Sign information large, and so on, or plainer names). `scale_close`: the cell for a cap height under the benchmark's 5/8 in floor (such as "Close, under the 6 ft benchmark"). `scale_ft`: the cell for a distance, with `{ft}` where the build puts the feet (such as "About {ft} ft"). The build computes each cap height (size × 0.7275 ÷ 72) and distance (ADA 703.5.5: 6 ft, plus 1 ft for each 1/8 in over 5/8 in) | One line a cell at 1,440 |
| CD-M8 and AX-13, `R['25.7']` failure caption and alt | `s-25-7-failure` | The drawing now sets the date on one line in Inter Tight 800 at −0.03 em (the caption's value) and, under it, the same date in Inter 700 at +0.03 em, the setting Rule 25.7 asks; the caption and alt can say "above" and "under it" | |
| AX-12, `R['25.7']['rule']` | Rule 25.7 | The poster keeps its sizes; the rule's distances follow them: the date (96 pt, 0.97 in caps) from about 9 ft, the time and place (64 pt, 0.65 in) from about 6 ft, the step's line (48 pt) close | |
| CD-S10, `W['opener_pieces']` (dict) and `W['opener_caption']`, `['opener_alt']` | `s-25-opener`, a name under each piece | `{"A45": ..., "A46": ..., "A47": ..., "A48": ..., "A49": ...}`: each piece's name with its size, such as "The explainer's front, Letter, 8.5 by 11 in". The opener shows five views, one each: the explainer's front (not both faces), the letterhead, the cover slide (13.333 by 7.5 in, one of three), the poster (24 by 36 in) and the tent standing (from an 11 by 17 in sheet); the caption and alt now name "the explainer's two faces" and "three slides", so they change to match | One line each under a piece as narrow as about 58 px at 390 px, so short: two or three words and the size |
| PR-4 rerun, `R['24.12']['lengths']` rows "4" and "8" and `rules` | Rule 24.12's lengths table | Row 4's pages in order: Cover; Key findings; Evidence, each record named in its source line; Back cover on Charcoal with the locked lines, the brief's one dark page (in place of "Sources and methods with our editorial signature across its foot, which serves as the back"). Row 8 keeps its pages and ends "Back cover on Charcoal with the locked lines, the brief's one dark page". `rules` gains: every length closes on the back cover, on Charcoal with the locked lines, so a brief with no opener still has one dark page | As now |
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

### Chapter 24 written, 04:31 UTC

- `flock ... phase4_ch24_build.py` (no option), 04:31 UTC: exit 0, "13 rules, 27 specimens built (48,821 bytes before the kit's frames), 0 waiting, 0 words not written yet"; wrote `work/build/guide/chapters/24-reports.json`, 27 specimens and `manifest-reports.json`. `git diff --stat work/build/guide/`: 18 files, all chapter 24's (the chapter, the manifest, 13 failures on their cards, `s-24-3-correct`, `s-24-5-correct`, `s-24-12-correct`); no other chapter moved. The specimens grew 11,264 bytes before the kit's frames (37,557 to 48,821), most of it Rule 24.12's two tables.
- `t_lengths()` reads the editor's `R['24.12']['lengths']` and `['templates']` in this contract's shape (the editor briefly held a flat shape, 04:29 UTC, then moved to this one).

### Chapter 24's generator: CR-M5, CD-M5, CD-M7 and PR-4, CD-S9, by 04:29 UTC

- **CR-M5:** every failure drawing and Rule 24.3's spreads sit on their own Newsprint card (`.nc`: the Newsprint surface token, Charcoal text token, 16 px padding), so on the Charcoal stage `s-24-3-correct` keeps its page numbers and dark pages, `s-24-4-failure` its two facing dark pages and `s-24-7-failure` its opener's edge. All thirteen failure drawings take the card, so the chapter's drawings read alike on both stages; on Newsprint the card adds only its padding.
- **CD-M5:** `s-24-6-failure` sets a key finding as the vague summary does, its head in H4 over a body sentence, with no figure (`R['24.6']['fail_head']`, `['fail_text']`, Words for), in place of the gray bars.
- **CD-M7 and PR-4:** Rule 24.12's correct plate keeps the L6 strip and adds two tables of the editor's words: the lengths table (4 to 24 pages, sheets, the pages in order, then the rules for any length; the build fails unless every count is a multiple of four and 20 is there) and the seventeen templates, each with the pages of Research brief 01 that show it, printed from the running order, and its slots (the build fails if a template in the order has no row, or a row names none). `R['24.12']['lengths']` and `['templates']`, Words for.
- **CD-S9, first half:** Rule 24.5's right frame is now the whole cover (view `p01` in place of `p01-crop`); `view_alts` gives a whole-page view its page's own alt, so no new word is needed for it. Second half (Rule 24.9's crop of page 11 down to the bars and the source line): Engineer R's view `p11-head` (Requests).
- `--check` under the lock, by 04:29 UTC: 13 rules, 27 specimens (39,475 bytes before the kit's frames, with the stand-ins), 4 words not written (`R.24.12.lengths`, `R.24.12.templates`, `R.24.6.fail_head`, `R.24.6.fail_text`), and it exits 1 on their stand-ins, as CR-M1 now asks. The chapter is not written until the editor's words land.

### Chapter 25's generator: CR-M6 and CD-M8, AX-13, CR-S11, CR-M4, by 04:29 UTC

- **CR-M6 and CD-M8 (`s-25-6-failure`):** the two lines end at x 150 and the labels start at x 156, inside the frame, so "Party A" and "Party B" print whole; the drawing runs the plate's width (`.sc.fw`, no 40rem cap).
- **CD-M8 and AX-13 (`s-25-7-failure`):** the date sets on one line (no `overflow-wrap:anywhere`, `white-space:nowrap`, sized to the frame by `min(48px, 6.8cqi)`) in Inter Tight 800 at −0.03 em, the failure caption's value (it was −0.08), and under it the same date in Inter 700 at +0.03 em, Rule 25.7's setting, at the same size. The caption and alt can say "above" and "under it" (Words for).
- **CR-S11 (`s-25-2-correct`):** each R, G, B triple and each CMYK value is joined by no-break spaces, and no cell of the table wraps (`.tb.nw`, width auto), so on a phone the table scrolls whole in its frame under the shell's notice.
- **CR-M4 (`s-25-7-correct`):** a sign scale table under the poster: each style's size and leading read from `print-piece.mjs`'s `SIGN` (so the table and the poster cannot drift), its cap height at Inter's 0.7275 em, and its distance under ADA 703.5.5 as a benchmark (6 ft plus 1 ft for each 1/8 in over 5/8 in; under 5/8 in, the editor's "close" cell): 192 pt 1.94 in 16.5 ft, 96 pt 0.97 in 8.8 ft, 64 pt 0.65 in 6.2 ft, 48, 40 and 30 pt close. Its words wait on the editor (`R['25.7']['scale_head']`, `['scale_rows']`, `['scale_close']`, `['scale_ft']`, Words for).
- `--check` under the lock, by 04:29 UTC: 9 rules, 19 specimens (31,843 bytes before the kit's frames, with the stand-ins), 4 words not written, exit 1 on the stand-ins. Not written until the editor's words land and Engineer P's PR-1 is in.

### Specifications: ST-12, AX-5, AX-12, by 04:29 UTC

- **ST-12** (twenty-page specs, page 18, marked "(chat 15b, ST-12)"): the sources table takes a third column, "Read": records in columns 1 to 3, sources in columns 4 to 9 (246 pt, about 44 characters a line, at most 4 lines), the date in full, tabular, in columns 10 to 12 (117 pt; "September 30, 2026" measures 107.4 pt at 11 pt), on the row's first baseline. In this issue the dates are invented, under the page's label. **For Engineer R:** draw it (and `p18-table` shows it). **For the editor:** a date on each row and the column's head.
- **AX-5** (twenty-page specs, the openers' numeral row): ruled decorative. The act's number and name print in words on each opener, so the numeral stays hidden from the words block and an artifact in the reading PDF; it keeps Dim Newsprint on all three openers (page 8's "02" at 2.89 to 1 in print on Prussian, pages 4 and 14 at 3.57). **For Engineer R:** confirm the numeral is `aria-hidden` in the words block (it is in the plate's markup) and an artifact in the reading PDF.
- **AX-12** (15a specs, the poster's date row, marked "(chat 15b, AX-12)"): each Illustrative label one step under its item on the sign scale's capital sizes (date 96 → 64 pt, venue 64 → 48 pt, address 48 → 30 pt), on the next baseline under the item where it does not fit after it; the rule's distances follow the sizes (date about 9 ft, time and place about 6 ft). **For Engineer P:** set and measure. **For the editor:** Rule 25.7's distances (Words for).

### CR-S10, CD-S5, CD-S10: calls, by 04:29 UTC

- **CR-S10:** no legend line is placed. DR-378 turns a measure note drawn inside a reduced frame into a legend line; these frames carry no measure notes, and the shell's own size line names each plate's scale. The fix is the editor's: "at true size" only where the frame is 1:1 at 1,440 px (the craft reader measured `s-24-5-correct` at about 0.5, `s-25-3-correct` 0.43, `s-25-4-correct` 0.88).
- **CD-S5:** the specs already say page 12's cards print no title of their own (S103's `show` leaves out the name, second look); the build still prints them, so it is Engineer R's (Requests).
- **CD-S10, the bytes first:** the kit views' own HTML on the plates of record: A45 `front` 12,557, A46 `letter` 4,595, A47 `cover` 2,701, A48 `poster` 8,540, A49 `standing` 5,039, so the family of five is 33,432 bytes before the kit's frame CSS, against 21,097 for today's opener (front and poster). Near 20,000 holds only with four pieces: the poster, the letterhead, the cover slide and the tent standing, 20,875 (the explainer's front shows in Rules 25.1 and 25.3). One scale needs the kit to draw the pieces at one physical scale (1 in to the same px), which Engineer P's renderers do not offer yet. Not placed: the main session rules between five at 33,432 and four at 20,875, and Engineer P says whether one scale can be drawn (Requests).

### CD-S10: the opener as the family of five, by 04:34 UTC (main session's ruling: all five)

- `phase4_ch25_build.py`, `s_opener()`: the five views (A45 `front`, A46 `letter`, A47 `cover`, A48 `poster`, A49 `standing`) on one stage at one physical scale. Each piece's width is its true width at 96 px an inch (the slide at 13.333 in, 1,280 px, since the kit draws slides 1,920 px wide), times one factor for the stage, `--k = (100cqi − 32px) / 4448`, so the poster and the tent fill row two and the explainer, the letterhead and the slide sit on row one, bottoms aligned, each with its name and size under it in caption (`W['opener_pieces']`, Words for). At 1,440 px the explainer draws about 128 px wide and the poster about 362; at 390 px, about 58 and 163.
- `OPENER_FOUR = False`; set to True it drops the explainer's front (20,875 bytes of views) if the strict build's projection leaves under 50,000 bytes under 16 MB.
- `--check`: the opener waits only on `W['opener_pieces']`. Not seen in a browser.

### Chapter 25 written and the strict build's projection, 04:35 to 04:36 UTC

- `flock ... phase4_ch25_build.py`, 04:35 UTC: exit 0, "9 rules, 19 specimens built (34,917 bytes before the kit's frames), 0 waiting, 0 words not written yet"; wrote `25-print.json`, 19 specimens and `manifest-print.json`. Against the main session's 04:35 snapshot (commit 1bb68116, which held the PR-1 run of my generator) three files moved: the chapter, its manifest and `s-25-opener` (the editor's opener words).
- Strict build into scratch (`guide_build.py --strict --out .../design-director/guide.html`), under the lock: 15,376,181 bytes, 466 rules, 888 specimens; exit 1 on 61 warnings, every one a stale plate (A43; A44, waiting on Engineer R's build; A45 to A49, older than `print-piece.mjs` and `slide-deck.mjs`, which Engineer P changed after the 04:32 build) or an exports manifest printed before the kit's last build (chapters 20 and 22, PR-S5). No warning names a chapter 24 or 25 word, color, heading or em dash.
- **Projection:** 15.89 MB, 114,744 bytes under 16 MB (385,256 over the 15.5 MB line, reported). That is over 50,000, so CD-S10 keeps **all five pieces** (`OPENER_FOUR = False`). `s-25-opener` weighs 36,130 bytes as placed with its frame (over the opener's 16,384, reported, DR-271).
- Chapter weights: chapter 24 416,570 bytes of its 520,000 (80 percent); chapter 25 234,355 of its 240,000 (98 percent, 5,645 to spare).

### PR-4 rerun: the four-page form ends on the back cover, recorded 04:50 UTC

- Twenty-page specs, hand-over 5.1, marked "(chat 15b, PR-4 rerun)": the 4-page row is now Cover; Key findings; Evidence, each record named in its source line; Back cover (R12) on Charcoal with the locked lines, the brief's one dark page. Chat 15's row closed on Sources and methods as the back, which left no dark page (90.2 percent Newsprint, past DR-409's 85) and no locked line. The 8-page row already ended on the R12 back cover; checked (8 pages, one dark) and marked as the brief's one dark page. The rules for any length now say every length closes on the R12 back cover. **For the editor:** rows "4" and "8" and `rules` in `R['24.12']['lengths']` (Words for); the build's check (counts in fours, 20 present) is unchanged.

### ER15b-1: page 11's rail holds one definition, under the table, ruled 04:51 UTC

- Engineer R's Request 1 (A44's build of record stopped on page 11's rail). Twenty-page specs, page 11's Rail row, marked "(chat 15b, ER15b-1)": the rail holds the table and **one** definition under it, from 610.5, at most 5 lines with its head (by 665.5), whatever its anchor names; a second entry is a build fault. Anchored to the measure line it would run onto the evidence line, which now spans the live width on the chart's row (CR-S13).
- The editor's words already hold one entry, "Access" (the measure line defines the unit, "each one percent of the 100 units"), anchored to `measure_line`; its text, "Help to reach the service, such as translation. Fiscal 2026 runs January to December.", measures about 86 characters, 4 lines at 117 pt plus its head, so it fits by 665.5. **For Engineer R:** place page 11's rail entry under the table from 610.5 regardless of its anchor (or the editor anchors it to the table), then rerun chapter 24's run order; I run the generator's second pass after your A44 build.

## Requests

- **Editor:** the keys under "Words for" (CD-M5, CD-M7 and PR-4, CR-M4, CR-S2, CE-4's two glosses, ST-12's dates and head, AX-12's distances, captions and alts for 24.5, 24.12, 25.7's failure). Both chapters wait on them: the generators refuse to write while a stand-in is left.
- **Engineer R** (`report-page.mjs`, `plates/report-page.css`, A44's views): CE-4's four labels on page 9; CR-S2, CR-S3 and CR-S13 on pages 11, 12 and 13 as the specs now set them; ST-12's third column on page 18 (and `p18-table`); CD-S5, page 12's cards without their titles; CD-S9, `p11-head` cropped down to page 11's bars and source line with one unit of room; AX-5, the numeral stays decorative; DD15-8's two observations under Done.
- **Engineer P:** S100 at most 577.5 pt (735 kit px at 641 kit px) through `ch24_25_chart_specs.py`, so page 10's evidence line can drop a unit (CR-S13); `words(id).hyphenation` for A45 to A49 (CR-S9); AX-12's labels on the poster; CD-S10, whether the kit can draw chapter 25's pieces at one physical scale for the opener.
- **Main session:** CD-S10, five pieces at 33,432 bytes or four at 20,875 (CD-S10 under Done).

## Not fixed

| Code | Source | Where | What is wrong | Suggested fix | Why not made | Status |
|---|---|---|---|---|---|---|
| DD15b-1 | CR-S13 | Page 10 | The evidence line still sits one unit under the kicker (66), its two chips under the kicker's | S100 at most 577.5 pt (735 kit px), then the evidence line on 82.5 and the drawing from 99 | S100 stands 583 pt; its height is Engineer P's spec | Open, with Engineer P |
| DD15b-2 | CD-S10 | `s-25-opener` | The opener stacked two pieces | Five at one physical scale | Placed 04:35 UTC; the projection leaves 114,744 bytes under 16 MB | Closed; not seen in a browser |
| DD15b-3 | CD-S9 | `s-24-9-correct` | The crop of page 11 stops above the drawing | `p11-head` down to the bars and the source line | Engineer R's view | Open, with Engineer R |
| DD15b-4 | Run order | Chapter 25 | Written 04:35 UTC; A45 to A49's plates are now older than Engineer P's renderers | The generator once more after Engineer P's next kit build of A45 to A49 | The kit build is Engineer P's | Open, with Engineer P |
| DD15b-6 | PR-4 rerun | Rule 24.12, row 4 | The table's words still close the 4-page brief on Sources and methods | The editor's rows 4 and 8 and `rules` (Words for), then the generator | The words are the editor's | Open, with the editor |
| DD15b-5 | Run order | Chapter 24 | The generator's second run after the kit | Run it after Engineer R's A44 and A03 build | The kit build is Engineer R's, after the renderer changes asked under Requests | Open |

## Tested

- Every generator run under the lock. Chapter 24 `--check` at 04:11 (37,557 bytes, 0 stand-ins), then after each change; the write at 04:31 (exit 0, 48,821 bytes, 0 stand-ins, 18 files, all chapter 24's). Chapter 25 `--check` after each change, last by 04:31: 31,854 bytes, 4 words not written (`R.25.7.scale_*`), exit 1 on their stand-ins; nothing written.
- `stand_ins()` in both generators on a planted fragment: it found both planted stand-ins and none in a clean one.
- `phase4_ch25_build.py --page-words all` (04:21 UTC): `hyphenation` with 15 words in A45 to A49.
- The sign scale's figures: `print-piece.mjs`'s SIGN read by the generator's regex (word-bounded after it first caught "splay" inside "tdisplay"); cap heights and ADA distances checked by hand against the 15a specs' table (1.94 in 16.5 ft, 0.97 in 8.8 ft, 0.65 in 6.2 ft).
- Page 9's glosses, page 7's words and page 18's dates measured with fontTools advance widths of a static Inter 400 instance of the guide's own face (the accessibility reader's scratch copy), greedy line breaks; not the browser's.

- `flock ... python3 -I work/build/scripts/phase-4/phase4_ch24_build.py --page-words A44` (04:11 UTC): exit 0; the JSON's keys are hyphenation, locked, order, pacing_alt, pages, reader, report, series, view_alts; `hyphenation` equals the editor's 15-word dict.
- `flock ... phase4_ch24_build.py --check` (04:11 UTC): exit 0, 13 rules, 27 specimens, 0 waiting, 0 stand-ins; it writes nothing.
- Page 13's measures read from `work/build/app-kit/plates/a44.json` (view `p13`): S110's box at top 280.5 pt, 503.643 by 259.286 pt; its viewBox 0 0 641 330; the March 3, 2026 label at y 90 and its dot at cy 302; the arithmetic checked by script.
- `git status`: my changes are `phase4_ch24_build.py`, the twenty-page specs and these notes; no chapter JSON, specimen or manifest moved.

## Not tested

- No kit build, PNG or browser view of any changed plate: the cards on the Charcoal stage (CR-M5), the widened `s-25-6-failure`, the one-line date in `s-25-7-failure` at 390 and 360 px, the color table's sideways scroll (CR-S11) and Rule 24.12's tables on a phone are unseen.
- The strict guide build: not run, since A44's plates are stale until Engineer R rebuilds them with the new `--page-words`; the main session's quick check and four-width check are its.
- A44 built with the break list (Engineer R's item 4.2.2): which narrow blocks take a soft hyphen, and whether pages 1 to 20 still pass the line check. Read from the renderer, not run: `rag_fails()` tests only running text (body, intro, or a caption six columns or wider), so rail notes and other narrow captions never take a soft hyphen; the list can reach only body and intro blocks under 40 characters a line (for Engineer R to confirm).
