# Chat 14b creative director's review: chapters 22 and 23 and the application kit's exports A22 to A43

Written December 2, 2026, 00:15 UTC, by the creative director (oa-creative-director), a subagent of the main session, for `work/handoffs/phase-4/20261201_Chat-14b-Review-Brief.md`. First pass, scored without reading the five readers' reports. Every score's reason, the instruction that lifts each score under 4, and the test lists are in `20261202_Chat-14b-CD-Scores.json`.

## Decision or verdict

3 of 14 items ship: C23-A, C23-T and C23-Y. The other 11 each have a criterion at 3. Nine Must fixes and twelve Should fixes follow.

Chapters 22 and 23 are not yet finished chapters a leading firm would sign. They are close, and the gap is mostly in the plates, not the thinking. Chapter 22's working email and its Substack settings are the best application work in Phase 4 after chapter 20's pages. Chapter 23 is the most thorough social chapter I have seen in a brand guide: every zone is in pixels, and every size says whether we measured it or estimated it. Its opener is the strongest page of the two chapters. What stops a signature:

- Three correct plates show the very fault their rule teaches: a label printed over the email text (s-22-3), a crop clipped by its own frame (s-22-7), and a crop through the hinge divider's B (s-22-10).
- Four failure plates draw invented or empty charts, and Rule 23.20's demonstration does not match the photos it describes.
- Two exports run a break or a rule through words: "Public Law 119-" / "12." on A35, and S20's axis rules through the record line on A40's photo 2.
- Chapter 22's files table lists one file six times.

Once those are fixed I would sign both chapters. Before Phase 5 I would still ask for CD-S5 and CD-S7. The carousel slides and TikTok's text photos are correct templates but not yet signature work, and the upright video frames and the upright stills use two different bands.

## Scores

| Item | Craft | Clarity | Brand | Usefulness | Evidence | Access. | Ready |
|---|---|---|---|---|---|---|---|
| C22-S, 22.1 to 22.3 | 3 | 4 | 4 | 5 | 5 | 4 | No (CD-M1) |
| C22-P, 22.4 to 22.7 | 3 | 4 | 4 | 5 | 3 | 4 | No (CD-M2, CD-M8) |
| C22-E, 22.8 to 22.11 | 3 | 5 | 4 | 5 | 5 | 4 | No (CD-M3) |
| C22, whole | 3 | 4 | 4 | 3 | 4 | 4 | No |
| C23-A, 23.1 to 23.3 | 4 | 4 | 5 | 5 | 5 | 5 | Yes |
| C23-X, 23.4 and 23.5 | 3 | 4 | 4 | 5 | 5 | 4 | No (CD-M5) |
| C23-T, 23.6 | 4 | 4 | 4 | 4 | 5 | 4 | Yes |
| C23-I, 23.7 to 23.10 | 3 | 4 | 4 | 4 | 3 | 3 | No |
| C23-V, 23.11 to 23.14, captions | 3 | 4 | 4 | 5 | 5 | 3 | No |
| C23-Y, 23.15 to 23.17 | 4 | 4 | 4 | 5 | 5 | 5 | Yes |
| C23-K, 23.18 to 23.20 | 3 | 3 | 4 | 4 | 3 | 3 | No |
| C23-L, 23.21 to 23.24 | 4 | 4 | 4 | 5 | 5 | 3 | No (known rows) |
| C23, whole | 3 | 4 | 4 | 4 | 4 | 3 | No |
| AK2, exports A22 to A43 | 3 | 4 | 4 | 4 | 4 | 3 | No |

## Reasons

These are the scores under 4. The JSON gives one sentence for every score.

- **Craft, chapter 22.** The Must fixes CD-M1 to CD-M3 are each on a correct plate and were each seen at 2x. In the chapter as a whole, the opener's email crop also ends mid-line ("Paid employees of newspaper publishers, print and"), and its 1440 px frame draws its words near 6 px.
- **Usefulness, C22.** `s-22-files` lists `20261128_Avatar-Ampersand-B-Charcoal-Tile-1080x1080.png` six times and the email's HTML twice, and it holds chapter 23's 400 and 800 px avatars. Chapter 20's table has no repeats.
- **Craft, chapter 23.** A35's fourth X square and the carousel's slide 5 break "Public Law 119-12" at its hyphen. A40's photo 2 runs S20's axis rules through "Record: Census Bureau, Housing", seen at true size. Three of chapter 23’s failure plates are stand-ins (CD-M8).
- **Evidence honesty, C22-P, C23-I and C23-K.** In `s-22-6-failure` the line comes from `30 + (i * 7 % 11) + i * 1.6`, drawn above S28’s real source line. In `s-23-9-failure` the dots come from `cy = 20 + (i * 13 % 37)`, under the caption "The chart's page drawing posted as it is". In `s-23-19-failure` the bars are widths `20 + 4 * i`, although S20 is a slope chart. A brand that never fakes a chart should not fake one in a failure plate.
- **Clarity, C23-K.** `s-23-20-correct` gives photo 1's words as "Finding · Housing …". The photo itself draws "Finding · Documented: a Census Bureau survey", the headline and a record line. The record lines of photos 1, 3 and 4 are missing from both the table and the description.
- **Accessibility, chapter 23.** On a 390 px phone, the carousel's words land near 5 px. The upright chart frame sets S04's words at 8.8 px on a phone, as Rule 23.13 itself states. The PDF repeats page 2's values ("3.0%" twice, read with `pdftotext -raw`) and drops the "&" from page 1's text, the same way its alt drops it. The transcript names the host 35 times (AL14-2).

## Required changes

### Must fix

- **CD-M1** (engineer). The label "Substack's standard ground" prints over the line "which would let products containing it be sold" in `s-22-3-correct`, in A28's imported email at 375 px. It comes from `renderers/substack.mjs`, `est_tag(... bottom:16px)`. Put the label in the frame's legend under the page, as DQ-4 did, and end the crop at a paragraph's end. Rerun A28.
- **CD-M2** (engineer). In `s-22-7-correct`, the landscape crop and its line are cut ("their payroll", "our estim"), even though the view's alt says every word stays whole. The cause is the `sb-sizes` view at `width:640px` in `substack.mjs`. Size the view to hold both crops whole, or stack them, then check at 1440, 1024 and 390 px.
- **CD-M3** (engineer). In `s-22-10-correct`, the crop cuts the hinge divider's B. `email.mjs` `settle()` starts the crop 16 px above the step. Start it clear of the divider instead.
- **CD-M4** (design director, from the generator's files extra; engineer if the manifest's carried_by rows cause it). Give `s-22-files` one row per file, and move chapter 23's avatars into `s-23-files`.
- **CD-M5** (editor for the words, engineer for the exports). Keep "119-12" together with a no-wrap span on A35 `x-4` and slide 5, rebalance the lines (D4-650), and rerun A35.
- **CD-M6** (engineer; the data lead signs off). On A40's photo 2, set the record line below the chart drawing's whole box, at least 14 px from the sign-off. Rerun A40. This is the same place as BB14-2's band.
- **CD-M7** (editor, then the design director). The editor settles photo 1's kicker once. Then build `s-23-20`'s rows and the description from the word list the renderer draws, in its order, with the record lines included.
- **CD-M8** (design director; the data lead signs off). Draw `s-22-6-failure`, `s-23-9-failure`, `s-23-19-failure` and `s-23-13-failure` from the chart kit's own drawings: S28 for the 728 px column, S95, S20 at 722 px, and S04 without its source line. Today `s-23-13-failure` is a box reading "Chart S04, drawn by the chart kit", the grey box Master Brief section 6 rules out.
- **CD-M9** (design director). Under 48em, show the carousel's slides one per line, as D4-816 does for the upright frames.

### Should fix

- **CD-S1** (engineer, editor). Move measure notes out of the drawn pages and into their legends. Inside a frame shown at 50 percent they draw at 3 to 6 px (s-22-opener, s-22-1, s-22-3, s-22-4, s-23-15, s-23-21).
- **CD-S2** (editor). Rule 22.7's title claims a square that "every crop keeps", but its plate shows the 9:16 crop cutting the headline. Change the title to say "each crop in Substack's lists keeps".
- **CD-S3** (editor, design director). Write one opening sentence for the whole of chapter 22. Today's speaks only for the email. Redraw the opener as the post at 390 px beside the email at 375 px, both at true size and each cropped at a paragraph's end.
- **CD-S4** (engineer). In the working email, wrap each docket number in a no-wrap span. Today "FDA-2025-N-" breaks from "2699.".
- **CD-S5** (design director, editor). Carousel slides 2 to 5 and TikTok photos 3 and 4 use only a third of their field. Set each step in the title style, and give photos 3 and 4 a short head.
- **CD-S6** (editor). Write "Step 4 · February 13, 2025", so no slide carries two counters.
- **CD-S7** (design director). Choose one upright band. The stills end in Charcoal from y 1,380, while A38's frames hold Newsprint under the apps' own white words. `s-23-18`'s grid shows both side by side.
- **CD-S8** (design director). Redraw `s-23-2-failure` and `s-23-8-failure` from their correct cards with only the one fault. Today they type "and" for B and drop other parts. Draw the circle on `s-23-1-failure`.
- **CD-S9** (engineer). The avatar labels sit on their frames' bottom rules in `s-23-1-correct`. Make each frame taller.
- **CD-S10** (editor). `s-23-10`'s caption says "at true size", but the plate shows the frame at 65 percent.
- **CD-S11** (design director, engineer). Add the avatar files to `s-23-files`, and mark version B's frame as waiting on Dustin. Turn off Inter's contextual alternates on file names: today "1080x1350" draws as "1080×1350", a name that does not exist.
- **CD-S12** (engineer, low). The overlay lines vanish over light frames when the stage is Charcoal. Draw both of `twin_lines`' inks whatever the stage.

## What board 2 must show Dustin

1. Every channel's applications at true size with their overlays, after the fix pass. Each Must fix that touched a correct plate or an export should be shown before and after.
2. **DR-350.** Versions A and B at a 390 px phone's true scale, each with its smallest word measured. By eye, A's chart words land near 9 px and its whole source line near 8 px; B's chart words land near 11 px. Show B's caption options (AL-73) and the line under the second frame. **My recommendation is B**, with the whole line in the description and on the chart's page, and the source spoken. A line no phone can read is not a source a viewer meets.
3. **DR-351.** Today's story (A36) beside the S95 proposal, in a phone with Instagram's reply bar. **My recommendation is to keep A36.** The proposal's words run to the 65 px side zones with no margin inside them, and a story is only a pointer to the post, which already carries the chart.
4. **ED14-1 by name.** Chapter 16's 0:00 to 0:03 beside A38's held title frame. Show both endings, with a voice line that ties the American Community Survey step to a voting video.
5. **Chapter 16 by name.** DD14-NF1 with EQ14-2, DL14-NF1, and AL14-1 with RL14-2, each with the original beside the proposal.
6. **The Substack questions.** RL13b2-4, with A23 and a 21:4 fallback drawn so either answer works; ED2-NF4; DD2-NF1; DD2-NF4.
7. **The screenshots only his accounts can take.** RL13b-1, RL13b-2, RL14-1, RL14-3 and the live sizes still unread, as a checklist that names where each answer lands.
8. DD14-NF2 with RL14-5. EQ14-1 and EQ14-3, low. The × in file names in chapter 20's approved table.
9. The rescore table, with every item still under 4 named with its reason.

## Named places in passing

- **Place 1.** I sharpen BB14-1: the PDF's own text also drops the "&". AL14-5 stands.
- **Place 2.** By eye, both headlines fit at their export sizes, with B keylined. I took no measurements.
- **Place 9.** AL13b-4 stands, and CD-M9 adds the carousel.
- **Place 11.** B on the tile, the 96 px sign-off, the keyline on A27 and A33, and the tagline are all exact.
- **Place 14.** Yes, some plates carry bytes a reader never meets: unreadable notes in frames shown at 50 percent, and the carousel's 2-up layout on phones. Nothing is cut (DR-271). CD-S1 and CD-M9 turn those bytes into words a reader can read.

## Risks for Dustin to weigh

- **The channel headers carry the tagline alone.** With the avatar covered they read as any publication's. I would judge them with the avatar in place and change nothing now.
- **A chart still in a Substack post looks oversized on a desktop.** Its words run 1.6 times the body size there, and its source line prints twice. Both follow from one picture serving every width and from Rule 13.6, and I would keep both.
- **The video's step is the American Community Survey.** It is real, national and dated, but the voice should say why it follows a video about voting.

## Decisions

- D4-xxx | The creative director scores the items as the brief defines them, with C23-I as Rules 23.7 to 23.10, though the chapter places 23.7 in its Threads group | The brief names the items, and the grouping changes no score

## Tested

- I read the brief's whole reading list (the JSON names each part).
- I read both chapters' words whole from their JSON files.
- I looked at all 76 plates at 1440 px on Newsprint, 11 at 390 px, and 7 on Charcoal. I looked at crops of six plates at 2x.
- I looked at the exports A27, A33, A35, A36 and its proposal, A38's upright frames, both S04 versions at phone scale, and A40's five photos.
- I read the A43 PDF with `pdfinfo` and `pdftotext`.
- I counted the three files tables' rows by script. I read the generator and renderer lines behind CD-M1 to CD-M3, CD-M7 and CD-M8.

## Not tested

- I opened no browser.
- I took no pixel measurements of contrast, Newsprint shares or widths. Sizes at phone scale are by eye unless a spec states them.
- `tools/pdf_tags.py` asks for more arguments than the PDF path alone, so I did not run it.
- I made the wall test by eye, without covered copies.
- I did not look at the 1024 and 360 px captures, the rule captures other than 22.1, 65 of the 76 plates at 390 px, or 69 on Charcoal.
- I checked no figures against their sources.
