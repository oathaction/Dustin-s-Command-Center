# Chat 14b creative director's rescore: chapters 22 and 23 and the exports A22 to A43, after the fix pass

Written December 2, 2026, 02:24 UTC, by the creative director (oa-creative-director), resumed by the main session. The scores are in `20261202_Chat-14b-CD-Rescore.json`; the first pass is in `20261202_Chat-14b-CD-Review.md`. Judged on commit 5a2a6c73 (page 14,646,798 bytes), from the final capture set and the exports.

## Decision or verdict

11 of 14 items ship, up from 3. The three still under 4 are each at 3 on craft alone, and each comes down to one spacing slip small enough for DR-191's short second pass:

- **C22, craft.** On chapter 22's opener, the email's first screen still ends through a line. The frame's edge cuts the letters of "Paid employees of newspaper publishers, print and" at 1440 and 390 px (seen at 2x).
- **C23-K and AK2, craft.** TikTok photo 2's record line now clears S20's axis rules, but it ends 5 px above "2 of 5". By script, its ink ends at row 1,218 and the place line starts at 1,223. Photos 1, 3, 4 and 5 leave 188 to 282 px there.

Eight of my nine Must fixes closed in full, and CD-M6 closed by half. The redrawn carousel, TikTok's headed photos, the four failures now drawn by the chart kit, and the corrected Rule 23.20 table are work a leading firm would sign. After the two slips, I would sign both chapters.

## Scores

| Item | Craft | Clarity | Brand | Usefulness | Evidence | Access. | First pass | Ready |
|---|---|---|---|---|---|---|---|---|
| C22-S | 4 | 4 | 4 | 5 | 5 | 4 | craft 3 | Yes |
| C22-P | 4 | 4 | 4 | 5 | 5 | 4 | craft 3, evidence 3 | Yes |
| C22-E | 4 | 5 | 4 | 5 | 5 | 4 | craft 3 | Yes |
| C22 | **3** | 5 | 4 | 4 | 5 | 4 | craft 3, usefulness 3 | No |
| C23-A | 4 | 4 | 4 | 5 | 5 | 5 | brand 5 | Yes |
| C23-X | 4 | 4 | 4 | 5 | 5 | 4 | craft 3 | Yes |
| C23-T | 4 | 4 | 4 | 4 | 5 | 4 | unchanged | Yes |
| C23-I | 4 | 4 | 4 | 4 | 5 | 4 | craft, evidence, access. 3 | Yes |
| C23-V | 4 | 4 | 4 | 5 | 5 | 4 | craft, access. 3 | Yes |
| C23-Y | 4 | 4 | 4 | 5 | 5 | 5 | unchanged | Yes |
| C23-K | **3** | 4 | 4 | 4 | 5 | 4 | four criteria at 3 | No |
| C23-L | 4 | 4 | 4 | 5 | 5 | 4 | access. 3 | Yes |
| C23 | 4 | 4 | 4 | 4 | 5 | 4 | craft, access. 3 | Yes |
| AK2 | **3** | 4 | 4 | 5 | 4 | 4 | craft, access. 3 | No |

C23-A's brand score falls from 5 to 4, though nothing is wrong. Every card now takes a plain headline with no B (CE1, approved Rules 02.27 and 14.141). The cards are correct, but they are less distinct, and I put that to Dustin.

## The short second pass

| Item | Instruction | Owner | Short pass |
|---|---|---|---|
| C22, craft | In `kit-frame.mjs` `crop_para` for A29 `375-opener`, end the view 24 px under the last whole paragraph and take out every later node, as R-1 already does for A28's windows. Then rerun A29 and chapter 22's generator, and check `s-22-opener` at 1440 and 390 px. | Engineer R | Yes |
| C23-K, craft | Give photo 2's record line 24 px or more above "2 of 5", the space the other photos keep. Either draw S20 on a layout about 30 px shorter (about 65 px of axis runs below its Under 35 row), or write a one-line record line in the evidence reader's words. Then rerun A40 and chapter 23's generator. | Design director chooses; Engineer R applies in `social.mjs` `a40_photos()`; the evidence reader signs off if the words change | Yes |
| AK2, craft | The same fix (A40 photo 2's export). CR-11's Type 3 Inter in A43 stays with chat 15's PDF work and does not hold the score. | Engineer R | Yes |

## Should fix (not holding a score)

- **CD2-S1** (editor, low). `s-22-files` names two files' application wrongly: "Chart in a post" for `20261202_Substack-Post-First-Screen-1440x900.png`, and "Welcome image" for the welcome page's 1440 px PNG. Write "A post's first screen" and "Welcome page".
- **CD2-S2** (Engineer R, low). In A38's wide title frame with the safe areas on, key 2 sits about 120 layout px above the caption zone it keys, where it reads as keying the question. Look for the key's place on the zone's own edge first.
- **CD2-S3** (for board 2). CD-S1 is Not fixed: the measure notes still draw at 3 to 6 px inside the 1440 px frames shown at 50 percent. I propose a legend line for a note with no box, in a later pass.

What I accept from the owners' calls:

- **CD-S7.** I accept the design director's measured ruling: a video frame's band sits under its captions, and a still's sits at its foot. Run to the foot, the band would leave A38's frames at 39 to 44 percent Newsprint.
- **CD-S6.** I accept that "Slide 3 of 6" stays in the band, as Rule 23.7 asks.

## What board 2 must show Dustin

The first pass's nine items stand, with these changes:

1. **Every channel at true size**, now after the fix pass. Show before and after for s-22-3, s-22-7, s-22-10, A35's fourth square, A40's photo 2 and the four redrawn failures.
2. **New: CE1 by name.** Show the cards before (hinge headlines with B) and after (plain headlines) at true size. B has left every social card. My recommendation is to keep the plain headlines, and at Phase 5 let one card in each series take a Rule 02.27 hinge headline where the record holds a true pair.
3. **New: CD-S7 as information.** Show A38's upright frames beside A40's photos and the story, with the design director's Newsprint shares.
4. **New: CD-S1**, with the proposed legend line.
5. **DR-350.** My recommendation is unchanged: version B. **DR-351.** My recommendation is unchanged: keep A36. ED14-1, chapter 16 by name, the Substack questions, the screenshots, and DD14-NF2 with the low items, all as in the first pass.
6. **New: the evidence reader's three items.**
   - S17's approved title ("enacted 274 public laws in 2023 and 2024").
   - S95's card qualification.
   - How Rule 01.9 counts steps.
7. **New: chapter 16 by name, from the editor and Engineer T.**
   - A01's alt, which still says "the lockmark".
   - A01's five-line source line, against Rule 23.2's limit of three.
8. **The rescore table after the short second pass.**

## Risks for Dustin to weigh

- **B now appears in no social card, only the avatar.** The rules allow it, but the brand's hinge is less visible where most new readers will meet us.
- The first pass's risks on the channel headers and the video's step still stand. The risk on the Substack still's size and doubled source line also stands.

## Tested

- I read the fix brief's addenda 1 to 5, the four owners' notes, SB-1 and SB-2, and the accessibility reader's second pass.
- I compared the 76 plates at 1440 px between the first and final capture sets, pixel for pixel by script. 71 changed and 5 did not.
- I looked at every changed plate at 1440 px. I looked at the carousel and the opener at 390 px, two plates on the Charcoal stage, and `s-22-opener` and `s-22-10-correct` at 2x.
- I looked at these exports:
  - the six slides;
  - X square 4;
  - the LinkedIn card;
  - A43 page 1, with `pdftoppm`, `pdftotext` and `pdffonts`;
  - the five TikTok photos, and photo 2 at true size, with its ink rows measured by script.
- I read the chapters' new instructions and intros, and the opener's placed views.

## Not tested

- I opened no browser.
- I measured no contrast or Newsprint shares.
- I did not look at the 1024 and 360 px captures, the rule captures, or most plates at 390 px and on Charcoal.
- I did not measure the headline widths myself. I took them from the design director's table and checked them by eye.
- I checked no figure against its source. That is SB-2's job.

## Second pass

Written December 2, 2026, 02:35 UTC, after DR-191's short second pass (commit 6f01e99c; closing page 14,646,893 bytes). **14 of 14 items now ship.**

| Item | Craft | What I saw |
|---|---|---|
| C22 | 3 to 4 | The email's view in the opener now ends 24 px under its last whole paragraph ("… 401,373 they employed in 1998."), and no part of a later line shows. I captured `s-22-opener` from the closing page at 1440 and 390 px at 2x, in one browser opened after the gate said "OK to open one" (02:32 to 02:33 UTC) and closed after. |
| C23-K | 3 to 4 | Photo 2's record line now runs from y 1,120 to 1,198. That leaves 22 px under S20's axis rules and 25 px of clear space above "2 of 5" (ink rows measured by script on the rebuilt export, and seen at true size). |
| AK2 | 3 to 4 | The same export. CR-11 stays with chat 15. |

I accept the engineer's reasons for moving the record line within today's layout. A shorter chart would change S20's approved spec, and a one-line record line would cross TikTok's buttons. No other criterion changes.

**Verdict:** I sign chapters 22 and 23 and the exports A22 to A43 as finished. CD2-S1 to CD2-S3 stay open as low items, and board 2 carries Dustin's choices.
