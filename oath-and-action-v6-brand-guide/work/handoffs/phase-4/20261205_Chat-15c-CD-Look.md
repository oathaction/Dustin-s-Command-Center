# Chat 15c, creative director's look at the short round

Written December 5, 2026, 06:56 to 07:07 UTC, by the creative director (oa-creative-director), in DR-394's form. The basis is the 13 changed exports set beside the before files at true size and 2x, and the page of record `c15c/final/guide.html` (commit 89eb2585, 15,389,986 bytes). Scores and one reason a score are in `20261205_Chat-15c-CD-Scores.json`.

## Decision or verdict

**8 of 9 items pass at 4 or more on all six criteria.** Every change the round made reads well. DR-417's block 01 sets to the old foot. Slide 3's evidence line now shares the family's left edge. The poster's labels read from across the room. Pages 10 and 12 settle, and Rule 25.9 prints the true ink.

**Chapter 25 whole falls on clarity, to 3.** Three of its plates say something their pictures contradict. One of the three is new this round, and two I missed in chat 15b's second look. One Must lifts it, and it is all words and one table.

## Scores

| Item | 15b second look | Chat 15c | Note |
|---|---|---|---|
| C24-P10 page 10 | 4 4 4 4 4 4 | 4 4 4 4 4 4 | Evidence line on 82.5, drawing from 99 |
| C24-P12 page 12 | 4 4 4 4 4 4 | 4 4 4 4 4 4 | Chip flush (CD-S14 closed) |
| C24-C Rules 24.9 to 24.13 | 4 4 4 4 4 4 | 4 4 4 4 4 4 | Caption names the crop (CD-S16 closed) |
| C24 whole | 4 4 4 4 4 4 | 4 4 4 4 4 4 | |
| C25-X explainer | 4 4 4 4 4 4 | 4 4 4 4 4 4 | CD-S15 ruled: full measure stands |
| C25-S slides | 4 4 4 4 4 4 | 4 4 4 4 4 4 | |
| C25-P poster | 4 4 4 4 4 4 | 4 4 4 4 5 4 | |
| C25 whole | 4 4 4 4 4 4 | 4 **3** 4 4 4 4 | CD15c-M1 |
| AK3 exports | 4 4 4 4 4 4 | 4 4 4 4 4 4 | |

Order: craft, clarity, brand fidelity, usefulness, evidence honesty, accessibility.

## Required changes

**CD15c-M1. Owners: the design director, then the editor (C25).**

1. **Rule 25.7's distance table** prints "Labels 30/48, close" under a poster whose labels are 64, 48 and 30 pt. `d_signscale` reads only `SIGN.slabel`, and AX-12's chips come from `chip_sign()`. The rule and its specs never say a label sets one step under its item, so a producer who follows the table brings back AX-12's fault. The table should print a row for each label size the poster sets, with its distance (64 pt reads from about 6.2 ft). The editor names the rows and adds the step-under rule to the "Date, time and place" spec.
2. **Rule 25.1's caption** says "true size", but at 1440 px the sheet draws at 0.496.
3. **Rule 25.6's caption** says "a quarter of true size", but the slide draws at 0.376 of its 1,920 px.

The design director measures every chapter 25 caption that names a scale at 1440 px, 25.4 and 25.5 included. The editor writes the scale each plate draws at, as 25.3 and 25.7 already do.

## Shoulds

- **CD15c-S1 (the editor), ED15c-1's answer.** The crop needs no fix: it shows page 11 as printed, and in the reader its guide reads the spread correctly. Add one clause to the caption and both alts saying the reading guide serves the whole spread, page 10's lanes included.
- **CD15c-S2 (the editor or the design director).** Rule 25.9's size cells break "PDF/X-4" at its hyphen in four rows. Use a no-break hyphen.
- **CD-S15** is closed by ruling. The two columns would take two units from S106 or the reading guide, and each citation already runs whole.
- **CD-S11 (part)** stays open.

## Risks for Dustin to weigh

At reading distance the poster's 64 pt label now weighs close to the time line. That is AX-12 working, but it makes the specimen's label loud, and a real poster would carry none.

## Tested

- Pixel diffs of all 13 changed exports.
- Before and after views at true size and 2x of these pieces:
  - A45's front
  - slide 3
  - pages 10 and 12, with page 12's chip edges measured
  - the poster at 0.3 scale, its date band at full resolution and its labels at 2x
- Slide 3 in the `.pptx`, read with python-pptx and rendered through LibreOffice.
- The changed words and Rule 25.9's table, compared before and after.
- One browser, opened after browsers.sh said "OK to open one" and closed at the end.
  - It ran at 1440 px 1x, plus three plates at 2x.
  - It covered the chapter 24 reader turned to pages 10 to 13, s-24-9-correct, and s-25-opener, 1, 3, 6, 7 and 9.
  - In the guide's own layout, block 01 sets 10 lines, the date 2 lines and the measure line 1 line, and the chips sit flush.
- The table's source code, read in `phase4_ch25_build.py` and `print-piece.mjs`.

## Not tested

- I did not open any PDF and did not run veraPDF or separations.
- I did not check DR-417 or the measure line against their sources. That is the evidence reader's job.
- I did not measure the scales of 25.4 and 25.5.
- I did not look at 390 px, Charcoal, the keyboard or a screen reader.
- I did not rerun A01 to A43 or `kit.css`, and I did not review the producer route.

## Second look

Written 07:26 to 07:30 UTC on commit 7ff791a4 and its page of record (15,393,097 bytes). No export moved, so only C24-C, C24 and C25 are scored again. The scores sit under each item's `second_look` key.

**CD15c-M1 is closed.**

- Rule 25.7's table prints a row for each label size: 64 pt reads from about 6.2 ft, and 48 and 30 pt read close up.
- Its spec says each label sets one step under its item.
- Every caption that names a scale now matches the plate at 1,440 px, as I measured it: 25.1 at 0.496, 25.3 at 0.433, 25.4 at 0.886, 25.5 at 0.184, 25.6 at 0.376, 25.7 at 0.314, and the opener at 0.155.
- At 390 px the table stacks, and no cell runs past the figure.

CD15c-S1 is closed: Rule 24.9's caption and the view's alt carry the spread clause. CD15c-S2 is closed: "PDF/X-4" and "en-US" set whole in every row.

| Item | Second look | Why |
|---|---|---|
| C24-C | 4 4 4 4 4 4 | The caption now accounts for the line that points outside the crop |
| C24 | 4 4 4 4 4 4 | Only Rule 24.9's words changed |
| C25 | **3** 4 4 4 4 4 | CD15c-M2 |

**CD15c-M2. Owner: the design director (C25, craft).**

- **The fault.** At 390 px, chapter 25's opener sets the explainer, the letterhead and the slide three to a row. "Letterhead," overruns its column, and its comma prints on the S of "Slide,". The three toggles above break as "Show / the / live / area", one word to a line.
- **Not new.** The specimen has not changed since chat 15b (ff47a5f4). I passed this plate in that rescore and second look without seeing it.
- **Fix.** Under 35.5em, set the small pieces two to a row, or one. Keep each name inside its column with no word broken, and set each toggle's label on one line. Check at 390 and 360 px.

**CD15c-S3 (the editor).** Rule 25.7's third label row and its spec say "kicker and address". The poster prints no street address. Write "the kicker and the web address".

**Tested.**

- Read the diff of chapters 24 and 25 and the 25.7 and 25.9 specimens.
- Opened one browser after browsers.sh said "OK to open one", one tab at a time, and closed it at the end.
  - At 1440 px: s-24-9-correct, the opener, and 25.4, 25.5, 25.7 and 25.9.
  - At 390 px: s-24-9-correct, the opener, 25.7 and 25.9.
  - At both widths, the drawn scale of every chapter 25 frame, the line boxes of each term held whole, and any cells past the figure.

**Not tested.**

- 360 and 1024 px.
- The Charcoal theme, a keyboard walk and a screen reader.
- Plates the second pass did not touch, beyond their scale.

## Third look

Written 07:35 to 07:37 UTC on commit 0a2a7db1 (15,389,482 bytes). CD15c-M2 is closed. I checked the opener at 1,440, 390 and 360 px.

- It keeps one scale at every width. I measured 0.155, 0.128 and 0.115.
- Every name sits inside its piece, and a live check found no text over text.
- The caption's "about a seventh" and "about an eighth" hold.

CD15c-S3 is closed: the row and spec say "kicker and web address". C25 now scores 4 4 4 4 4 4, so all 9 items pass, and only CD-S11 (part) stays open. I did not check 1024 px.

## Board 3, A3 and A4: the builder's calls

Written 07:45 to 07:51 UTC, from the board's pictures: both posters at 0.3 scale, the top at half size, the headline bands at half size, and both posters at an eighth. I agree with both recommendations.

**A3. I agree: the poster prints with no photograph, and the guide keeps the placeholder as the photograph form.**

- A placeholder is a note to a photographer and must not hang on a library door.
- At 288 pt the headline's capitals stand 2.91 in tall, which reads from about 24 ft by the same benchmark.
- The headline's ink ends 12.8 pt inside the right margin.
- The gap of about 470 pt between the line under the headline and the date reads as a pause at reading distance, and the ask card stays anchored on the bottom margin.

Three notes:

- **The board's figure.** The placeholder is about a fifth of the sheet (19.8 percent), not "about a sixth".
- **The sketch and the specs disagree.** The specs' no-photograph column, DD15a-4.4, raises the date to 1104, which would leave the foot empty under a floating card. The sketch keeps the date at 1584 and 1680. The design director should record the sketch's positions before anyone builds the form.
- **A4's distance.** If Dustin takes A3, the poster that prints carries its headline at 288 pt, so A4 should give that distance too.

**A4. I agree: keep Inter Tight 800 at chapter 06's spacing.**

- At an eighth of true size, today's headline holds its mass and stands apart from the information lines.
- The Inter 700 sketch matches the date in face and weight, so the poster loses its first step of hierarchy and the voice that marks it as ours.
- The lines a reader acts on already meet the benchmark.
- The recommendation changes no settled rule, so it needs no answer by name.
