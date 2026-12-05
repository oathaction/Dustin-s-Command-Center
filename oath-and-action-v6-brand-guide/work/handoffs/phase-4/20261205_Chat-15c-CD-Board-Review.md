# Chat 15c, creative director's review of Phase 4 board 3

Written December 5, 2026, 07:52 to 07:59 UTC, by the creative director (oa-creative-director), under section 5.3 of `20261205_Chat-15c-Board-3-Brief.md`. The basis is `work/boards/phase-4/board-3/20261205_Phase-4-Board-3.html` (draft build), its 66 pictures, its HTML and CSS, and one short browser check at 1,440 px.

## Decision or verdict

**The board is ready once two Musts and the version 20 link land.**

- It scores 4 or more on all six criteria.
- Dustin can answer eight of its nine items from the board alone. He would answer B1 without seeing the change on page 20 (M2).
- Every recommendation keeps settled work out of "as recommended".
- The groups and the reply line follow DR-368.
- Every item V43 section 2E names is on the board.
- One item from my own list, the chat 15b Musts shown before and after, is missing, and I ask for it as a Should.

## Scores

| Criterion | Score | Reason |
|---|---|---|
| Craft | 4 | Every picture I compared matches its export pixel for pixel (page 12, the explainer's front, the poster and slide 3). True-size images hold their size, but A3's two posters stack at 1,440 px and the slide 3 crop shrinks to 1,408 px (Shoulds). |
| Clarity | 4 | Each item opens on words and gives the facts, one recommendation and its reason, and the reply line counts seven answers. The board's first sentence is broken (M1). |
| Brand fidelity | 4 | The board is set in the guide's faces on Newsprint, with a dark theme, and the sketches are drawn by the kit itself. |
| Usefulness | 4 | Every page sits beside the V5 page it replaces, with all twelve V5 pages used. The scores table, the lengths as page plans and the three README recipes are all present. |
| Evidence honesty | 5 | Every sketch says "no file in the guide or the kit has changed", and every simulation says it is not a proof. The board marks what was not measured: the eighth-scale distance and the variable font's cost. A1 says the alts of chapter 25 still drop a word glued to an Illustrative label. |
| Accessibility | 4 | Every picture has an alt that carries its words, and the scroll regions take focus with a name. The builder reports axe at 0 in both themes; I did not run axe. |

## Required changes

- **M1 (the editor).** The opening paragraph reads "This board shows every page and piece and asks you sets out nine items in three groups". Cut "asks you" so it reads "This board shows every page and piece and sets out nine items in three groups".
- **M2 (the builder).** B1 shows page 20's pillar line only as it is today. The brief asks for today's arrow and Inter's at true size and 8x, "in the shell's pillar row and on page 20". Add page 20's line with Inter's arrow as a studio sketch beside today's, at true size and 8x. Page 20 is where Inter's larger arrow meets tracked capitals on Charcoal, the case Dustin should see before he answers B1 by name.
- **Version 20's link (the main session).** The slot must be filled before the board is published.

## Shoulds

- **The builder: A3 side by side.** At 1,440 px, A3's two posters at a third stack 1,230 px apart. The true-size tops sit 2,336 px apart in a sideways row. Add both posters whole, side by side, at a quarter of true size (576 px each, 1,184 px together), so the choice reads at a glance.
- **The builder: slide 3's crop.** "Slide 3's head at true size" draws at 1,408 px, not 1,440, because it sits in a wrapping row with a 100 percent cap. Put it in a scroll box as the poster's crops are.
- **The editor: the press table.** It names pieces by code (A45, A46). Name them as the DR-416 table does: "Explainer", "Letterhead" and so on.
- **The builder: my "What board 3 must show", item 2.** Add a short strip showing what the reviews changed, before and after at true size: page 3, page 7's chart, `s-24-8-correct`, A45's back, and the failures of 25.6 and 25.7. The before exports are in git from before chat 15b's fix pass. A1's scores alone do not show Dustin what moved.

## Checks against the brief

- **Section 2 (settled work).**
  - A1, A3, A4 and C1 change no settled work. A3 follows Rule 16.8. A4 keeps Rules 06.1 and 06.4. C1's defaults defer every fix to a stated time or to his word.
  - A2 (DR-356), B1 and B2 sit in the by-name half of the reply line.
  - The board says the A1 pass completes chapter 25's alts. That chapter is not yet approved, so the change is allowed.
- **Originals beside proposals at true size.**
  - A3's tops, A4's headlines, B1's shell row and its 8x crops, and DR-417's block each sit as a true-size pair.
  - A3 at a third and B1's page 20 do not (see M2 and the Shoulds).
- **DR-368.**
  - The board has three groups, ranked.
  - The reply line reads "Board 3: items A1, A3, A4 and C1 as recommended; and by name, items A2, B1 and B2 as recommended."
  - A5 and B3 ask nothing.
  - There is an example line for answering an item another way.
- **V43 section 2E.** All present.
  - The twenty pages beside V5, matched.
  - The pieces at true size or a stated scale.
  - The CMYK values by name.
  - A4.
  - The press readings with the five rows.
  - DR-409's shares.
  - The lengths as page plans.
  - A3.
  - BR-S1.
  - Q15b-8, answered by DR-417 and shown as applied.
  - The scores.
  - Version 20, as a slot.
- **My list (chat 15b).** Items 1 and 3 to 8 are present. Item 2 is missing (a Should).

## Risks for Dustin to weigh

- Inter's arrow is larger and darker than the system arrow it replaces in the shell row. That is the point of B1, but it changes how the pillar line reads.
- On A3, the poster without a photograph puts a pause of about 470 pt between the headline and the date. It reads as a choice at reading distance and as an empty frame up close.

## Tested

- I read the board's text whole (every item, the reply line, the information section, the A1 captions and the scores table), and scanned it by script for repeated words, banned words, stand-ins and straight apostrophes. The only straight apostrophes sit inside the README's quoted text.
- I checked every image's displayed size against its file and stated scale.
- I compared four board pictures with their exports pixel for pixel; none differs.
- I read the layout CSS for `.pairs` and `.cmp`.
- I viewed A3's, A4's and B1's pictures, both readers and the top of the board.
- I opened one browser after browsers.sh said "OK to open one" and closed it at the end. At 1,440 px it took a screenshot of the board's top and the A3 section, and read the box of every paired picture.

## Not tested

- I did not run axe and did not view the dark theme or the widths of 1,024, 390 and 360 px; the builder reports those.
- I did not read the editor's ten fixes against their notes.
- I did not view the README recipes beyond the text.
- I did not re-view the V5 pages at true size beyond their match.
