# Chat 15d, creative director's look at the apply pass

Written December 9, 2026 by the creative director (oa-creative-director), in DR-394's form, for the brief's section 6.1. The before files are commit 89457589's page (`c15d/open/guide.html`) and its exports and plates. The after files are the page of record `work/boards/phase-4/chat-15d/20261209_Guide-Preview-V20.html` (commit 97e7e02f, strict build, 0 warnings) and `work/build/exports/phase-4/`. Scores and one reason a score are in `20261209_Chat-15d-CD-Scores.json`.

## Decision or verdict

**9 of 10 changed items pass at 4 or more on all six criteria.** The printed poster carries its 288 pt headline across the measure and reads in the right order from across a room. Rule 25.7 shows both forms at one scale, and on a phone they stack, each at 0.127. The arrows now draw in Inter's own glyphs, weighted to the words beside them, on the shell's labels, in chapters 01, 02 and 11, on page 20 and on the poster. Forced colors give the reader's controls true button faces in both palettes.

**The explainer plate, s-25-3-correct, falls on craft, to 3.** The live-area key now reads at 13.3 px at 360 px, which closes 15c-GC-2. To find room for the larger key, the kit moved the back's "1" into the bar chart, beside the 9s of Closed and Partially closed. It is the largest numeral on that face, and a reader can take it for a value. One Must, CD15d-M1.

## Scores

| Item | Chat 15d | Note |
|---|---|---|
| C25-P, A48 printed form | 4 5 4 4 5 4 | Was 4 4 4 4 5 4 in chat 15c |
| C25-7, Rule 25.7's plate | 4 4 4 5 4 4 | CD15d-S1 |
| C24-3, Rule 24.3's folios | 4 4 4 4 4 4 | Same pixels |
| C25-8, the tent plate | 4 4 4 4 4 4 | |
| C25-3, the explainer plate | **3** 4 4 4 4 4 | CD15d-M1 |
| C25-G, A45's grid proof | 4 4 4 4 4 4 | CD15d-S2 |
| C24-O, s-24-opener, forced colors | 4 4 4 4 4 5 | |
| C24-12F, Rule 24.12's failure | 4 4 4 4 5 4 | |
| C25-O, chapter 25's opener | 4 4 4 4 4 4 | |
| B1, the arrow | 5 4 5 4 4 4 | |

Order: craft, clarity, brand fidelity, usefulness, evidence honesty, accessibility.

## What I looked at

All pictures are in `/tmp/claude-0/s/910317477988/scratchpad/c15d/cd/pics/`. The page pictures came from one script (`cd/shots.cjs`) with one browser at DPR 2, each view before beside after. True size is the 2x render halved.

- A48 (exports): `a48-pair-quarter.png` (both posters at 0.25, reading distance), `a48-after-head-half.png`, `a48-after-head-right-2x.png`, `a48-pillar-1x.png` and `a48-pillar-2x.png`.
- A44 page 20 (exports): `a44-p20-foot-true.png` (0.5 of the 192 dpi proof, true size) and `a44-p20-pillar-2x.png`.
- A45's grid proof: `a45-grid-half.png` and `a45-grid-samples-1x.png`.
- B1's 14 arrow crops: `arrows-sheet.png`, a contact sheet at 1x and 2x.
- Page plates in `pairs/`:
  - `s-25-7-correct` at 1,440 (1x) and 390 (1x), and the posters' heads at 2x.
  - `s-24-3-correct` at 1x and 2x.
  - `s-25-8-correct` at 1,440 and 390, with the before switch on.
  - `s-25-3-correct` at 1,440, 390 and 360 with the switch on, and the back at 2x.
  - `s-24-opener` under forced colors, dark and light, and in the dark scheme.
  - `s-24-12-failure`.
  - `s-25-opener` at 1,440 and 390.
  - `s-01-pillars` at 1,440 (1x and 2x) and 390. B1's survey had no crop of this plate: its arrows are CSS `::after` content.
- `pics/shots/measures.json`: each frame's drawn scale and each key's drawn size, read in the same pass.

## Each item, before and after

- **A48, the printed poster.** Before: a 192 pt headline over the labeled placeholder. After: "The hearing" sets at 288 pt and its ink ends 12 pt inside the right margin. At 288 on 288 pt the g's tail ends 13.5 pt above the second line's tallest ink, and nothing in that line sits under it. Every line from the date down sits where it sat (the pixel change ends above the date). The pillar line's arrows were a thin fallback glyph sitting low. They now sit on the capitals' middle at the line's weight.
- **Rule 25.7's plate.** Before: one poster at 0.313. After: the printed form and then the photograph form, side by side at 0.152 at 1,440 px. The date band holds its height in both, so the difference reads at once. Under 35.5em they stack at 0.127 (390) and 0.114 (360), with no sideways scroll. The caption's "a seventh" and "an eighth" match the measure, and the table gives both headlines a row.
- **Rule 24.3's drawing, the folios.** Before and after are the same pixels at 2x. The numbers under pages 4, 8, 14 and 20 read in Charcoal on Newsprint. The fix gave the check a true ground and left the picture alone.
- **The tent, s-25-8-correct.** Before: keys of 11.9 to 23.9 px at 1,440 and 4.6 to 9.3 px at 390. After: no switch and no overlay. Both views read whole, and the caption names the faces.
- **The explainer, s-25-3-correct.** The keys measured 18.1, 7.1 and 6.3 px before and 38.3, 14.9 and 13.3 px after (1,440, 390, 360). The front's key keeps its corner. The back's key left the top corner for the chart (CD15d-M1).
- **A45's grid proof.** The H3, Quote and Body samples now set whole phrases, and the Body line ends well inside the panel. The Headline sample still ends on a comma, now directly above the whole line (CD15d-S2).
- **s-24-opener.** Before, under forced dark, "Next page" and the size choices drew Charcoal on a transparent face with a white border on Newsprint. After, they draw as black faces with white words. Under forced light they draw as white faces with black words. "Previous page" takes the disabled GrayText in both. The dark scheme draws this plate on Newsprint before and after, since the body keeps `oa-surface-newsprint`. The only change there is page 20's thumbnail, B1's arrow.
- **s-24-12-failure.** The plate is unchanged. The caption now names the change, "the people" for "its people", without setting the wrong line whole.
- **The chapter 25 opener.** The poster is now the printed form. Its headline is the strongest mark on the plate, and every name still sits inside its piece at 1,440 and 390.
- **The arrow (B1).** These places now draw Inter's arrow, centered and matched in weight:
  - the shell's corrective labels in chapters 04 and 05
  - chapter 01's hinge line and pillar plate
  - chapter 02's lines
  - chapter 11's "How to send testimony" links
  - page 20 and the poster.

  Chapter 09's only arrow sits in a code span in the monospace face, and it is unchanged, as code should be. The phone pillar row's down arrows were Inter's before B1, so the plate now matches at every width.

## Musts

| Code | Source | Where | What is wrong | Suggested fix | Why not made | Status |
|---|---|---|---|---|---|---|
| CD15d-M1 | This look, C25-3 craft 3 | `s-25-3-correct`, A45 `back` overlay key at 572,286 (`print-piece.mjs`; plate switch in `phase4_ch25_build.py` `RULES['25.3']`) | With the live area on, the back's "1" (38 px at 1,440) sits inside the bar chart beside two value labels. It is the largest numeral on the face and reads as a value. The guide prints no legend for the key | **Owner: the main session.** Take the switch off this plate, `switch='none'` as for 25.8 (DD12b-Q3): Rule 25.1's grid plate already draws the same sheet's 0.5 in line, and Rule 25.3's words never name the overlay. If the switch must stay, the engineer moves the back's key onto ground outside the chart's plot area and keeps 13 px at 360 | A creative director makes no edits | Made by the main session (`switch='none'`, commit 9f2ef36a); closed in the second pass |

## Shoulds

| Code | Source | Where | What is wrong | Suggested fix | Why not made | Status |
|---|---|---|---|---|---|---|
| CD15d-S1 | This look, C25-7 | `s-25-7-correct` at 390 and 360 px | Stacked, the two posters carry no names, and the caption that tells them apart comes only after the 13-row table | Name each form under its frame, as the opener names its pieces: the printed poster first, then the photograph form. Main session for the markup, the editor for the words | No edits in a look | Open; to the register for chat 16 (main session's call) |
| CD15d-S2 | This look, C25-G | A45 `grid`, `grid.samples` in `phase4_ch25_words.py` | The Headline sample reads "Open primaries," and its trailing comma now sits over the whole line in H3 | Editor: set the Headline sample to "Open primaries" | No edits in a look | Made (`grid.samples.headline`, commit 9f2ef36a); closed in the second pass |

## Not fixed

| Code | Source | Where | What is wrong | Suggested fix | Why not made | Status |
|---|---|---|---|---|---|---|
| CD15d-N1 | This look, a text search of the page of record | Every chapter 25 plate with "Show the live area" | The A45 plate's legend, "Live area: every word sits 0.5 in or more inside the trim.", never prints on the page, so the key "1" names nothing a reader can read. This was true before this pass | Print the legend beside the switch, or draw the overlay with no numeral where it has one key. Main session to decide | Outside this pass's changes; not checked in chapters 16 to 23 | Open; to the register for chat 16 (main session's call) |

## Risks for Dustin to weigh

The printed poster leaves about 470 pt of Newsprint between the line under the headline and the date. At reading distance it reads as a pause, and it keeps the date where the photograph form puts it. A passerby could still read it as a missing picture. I would keep it: it is the A3 sketch Dustin approved.

## Tested

- Read the brief's sections 2, 5 and 6.1, my role file, chapter 02's rules, the chat 15c look and scores, and the three owners' notes.
- Listed every export that differs from the before files. Of the PNGs, three moved: the poster, page 20 and A45's grid. I boxed each one's pixel change by script.
- Viewed the poster at 0.25, its head at half size and 2x, and its pillar line at 1x and 2x. I measured the headline's ink against the margin.
- Viewed page 20's foot at true size and 2x, and the grid proof at 0.5 and 1x.
- Viewed B1's 14 arrow crops at 1x and 2x, and diffed run 13's pair (identical).
- Read both Latin font files' character maps for U+2190 to U+2193, after and before (before: only the up and down arrows).
- Opened one browser after browsers.sh said "OK to open one", one tab at a time, and closed it.
  - It covered 17 views before and after at DPR 2 (listed above), with forced colors emulated dark and light.
  - It read each frame's scale, each key's drawn size and the controls' computed colors.
- Opened a second browser after browsers.sh said "OK to open one" again, and closed it.
  - It set the guide's dark theme, which a picture could not show, and covered `s-24-opener` (plain, forced dark and forced light) and `s-24-3-correct`, before and after.
- Text searches of the page of record for the live-area legend and Rule 25.8's switch words.

## Not tested

- I did not view the live-area overlays of A47 (s-25-6) or A48 (s-25-7), whose keys also moved.
- I did not view Rule 25.1's plate on the page, only A45's grid proof.
- I opened no PDF and did not check the A43 LinkedIn PDF or the nine HTML exports B1 changed.
- I did not read the editor's alts against their plates, since none looked wrong in a picture.
- No keyboard walk, no screen reader, no 1,024 px view.
- No contrast probe of my own beyond the computed colors. The figures quoted are the main session's.

## Second pass

Written December 9, 2026, finished at 02:24 UTC by `date -u`, on commit 9f2ef36a and its page of record (15,395,211 bytes, strict, 0 warnings). DR-394 allows a second look at an item under 4, and this one covers two items, C25-3 and C25-G.

**CD15d-M1 is closed.** `s-25-3-correct` now carries `data-oa-app-switch="none"`. At 1,440, 390 and 360 px the plate places A45's front and back with no switch and no overlay, at the same scales as before (0.431, 0.168, 0.150), with no sideways scroll. The back's chart now shows its six bars and their values and nothing else. Rule 25.1's grid plate still teaches the 0.5 in line.

**CD15d-S2 is closed.** A45's grid proof sets the Headline sample as "Open primaries", with no trailing comma, above the whole line in H3.

| Item | First look | Second pass | Why |
|---|---|---|---|
| C25-3, the explainer plate | 3 4 4 4 4 4 | 4 4 4 4 4 4 | No mark sits in the chart, and no control is left whose result a reader cannot read |
| C25-G, A45's grid proof | 4 4 4 4 4 4 | 4 4 4 4 4 4 | Every sample now ends on a word |

**All 10 changed items now pass.** S1 and N1 go to the register for chat 16, by the main session's call.

Pictures, in `/tmp/claude-0/s/910317477988/scratchpad/c15d/cd/pics/`:

- `pairs/pass2-s-25-3-all-1x.png`, the plate at all three widths at true size
- `pairs/pass2-s-25-3-1440-back-2x.png`, the back at 2x
- `a45-grid-samples-pass2-1x.png` and `a45-grid-pass2-half.png`, the grid proof
- `shots-pass2/measures.json`

**Tested.**

- Read the specimen file's attributes.
- Viewed the new grid proof's samples at 1x.
- Opened one browser after browsers.sh said "OK to open one" and closed it at the end.
  - It covered `s-25-3-correct` at 1,440, 390 and 360 px at DPR 2.
  - It read each frame's scale, the count of switches and keys (0 and 0) and any sideways scroll.

**Not tested.**

- The half-size grid picture, which I wrote but did not open.
- Rule 25.1's plate on the page.
- The grid proof's PDFs.

