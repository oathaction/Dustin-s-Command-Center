# Chat 14d creative director's look: the items the apply pass changed (DR-394)

Written December 4, 2026, 20:39 UTC, by the creative director (oa-creative-director). Judged from the main session's before and after pictures (version 17 against today's page, 1,440 px window) and from the exports before and after commit 48826c7b. One turn. I changed no file but this one, and opened no browser.

## Verdict

8 of the 9 items ship. K4 holds at 3 on clarity alone. Its failure plate, `s-16-11-failure`, exists to show a misheard caption, "down 37 points". The pass brought A21 into DQ-4's form, and the caption zone's hatch now lies over that caption. The one thing the failure shows is now the hardest thing on the plate to read, and the plate reads first as a safe-areas diagram. The fix is one word in A21's spec. Everything else landed as board 2 asked. L8 leaves the upright frames and clears the graphics-safe line on the landscape ones. The storyboard's cells hold every word, and version B replaces version A. The measure notes that drew at 3 to 6 px now print as legend lines at full size, which closes CD2-S3.

## Scores

| Item | Craft | Clarity | Brand | Usefulness | Evidence | Access. | Ready |
|---|---|---|---|---|---|---|---|
| K1 | 4 | 4 | 4 | 4 | 5 | 4 | Yes |
| K2 | 4 | 4 | 4 | 5 | 5 | 4 | Yes |
| K3 | 4 | 5 | 4 | 5 | 4 | 4 | Yes |
| K4 | 4 | **3** | 4 | 4 | 5 | 4 | No |
| K5 | 4 | 4 | 4 | 4 | 5 | 5 | Yes |
| K6 | 4 | 4 | 4 | 5 | 5 | 4 | Yes |
| K7 | 4 | 4 | 4 | 4 | 5 | 4 | Yes |
| K8 | 4 | 4 | 4 | 4 | 4 | 5 | Yes |
| K9 | 4 | 4 | 4 | 5 | 5 | 4 | Yes |

## Reasons

- **K1.** The cell shows the frame's top right quarter at half size: L8 at 48 px, 12 px in from the edge, with the dashed line 1 to 2 px under its foot (seen at 2x). The caption names every measure.
- **K2.** On the landscape exports, L8's ink runs from x 1,800 to 1,895 and y 19 to 51 (measured by script). It sits 24 px from the side and wholly above y 54; before, the line ran through its foot. The six upright exports lose it and nothing else moves. Key 2 now sits on the caption zone's edge, which closes CD2-S2.
- **K3.** The 0:03 row and the dated 0:50 step read whole, and the step's five lines fit the red box. The 0:50 cell stands taller than its row, as board 2's sketch drew it.
- **K4.** S04 at scale 2.4 fills the graphics-safe box and reads at video size. The upright chart keeps to the shared zone, and the correct plate's keys and legend match chapter 23. The failure plate is the fault.
- **K5.** In all eleven plates, each note now prints under its frame at about 15 px in the legend's type, and the true-size frames keep theirs inside. This is the pass's largest gain for low-vision readers.
- **K6.** The upright frame shows the short source line on four lines, and W8's line under it says where the whole line lives. The exports drop L8 and keep their keys.
- **K7.** S17's new title sets on three lines. S95's three-line source line fits the post, the square and the story, and the alt table carries the new words. The square's plot pays for it (see risks).
- **K8.** A01's source line now keeps to Rule 23.2's three lines, and the band shrinks to fit. The alt names the mark, which closes the rescore's item 7. The lockmark with `geometricPrecision` in `s-20-1-correct` looks the same at 2x.
- **K9.** Rule 1.4.2's row names Rules 16.13 and 17.3, CD2-S1's two labels are right, and version A's rows leave `s-23-files`. On the longest names the file column's gutter narrows to about 15 px, still clear.

## K4: required change

| Instruction | File | Owner | Short pass |
|---|---|---|---|
| In view `1080-light-misheard`, change key `caption_zone_vertical` from `hatch-in` to `edge`, an outline kind `kit-frame.mjs` already draws (line 214). "down 37 points" then reads clean with the safe areas on. Keep key 3, the legend and the switch's approved start. Rebuild A21 by chapter 16's run order, prove the misheard export keeps its bytes (it draws no overlay), and check `s-16-11-failure` at 1440 px. | `work/build/app-kit/specs/a21-video-s04.json` | Engineer | Yes |

## Low items, not holding a score

- **CD14d-S1** (design director with the engineer's `est_tag`). A note that leaves a frame leaves its slot empty: a blank strip under Substack's navigation in `s-22-1`'s 1440 header, and a blank line under the name where "Typed by" stood in `s-23-opener`, `s-23-8`, `s-23-22` and `s-23-24`. Close the slot if the frame's measured places allow.
- **CD14d-S2** (editor). `s-23-22` and `s-23-24` print two legend lines that differ only in the width. One line naming 552 and 390 px reads better.
- **CD14d-S3** (engineer). At 75 percent in `s-23-11`, the graphics-safe line's stroke touches the foot of L8's O, though L8 clears y 54 by 2 px at true size. Drawing the overlay's stroke inside the box would show the clearance.
- **CD14d-S4** (engineer). `s-23-10` shows a 1 px Newsprint seam under the story's Charcoal band. It is the same sub-pixel seam six plates showed before this pass, at other places.

## Risks for Dustin to weigh

- **S95's square card.** The plot is about 140 px tall at true size, 20 percent shorter than before, so the slope reads flatter and the axis labels sit close. The kit's fit check passed.
- **The label cues.** "Too close to call: at its margin." and "No clear change: inside it." fit the cue rules and the silence at 0:27 to 0:30. Both lean on "its" and "it" without naming the margin of error. Plainer words need about half a second more of the video.
- **S17's title** breaks "2023 / and 2024" and ends its second line on "the", as the kit wraps it.

## Seen

- At 1x, before and after: `s-12-signature-correct`, `s-14-s17`, `s-14-s95`, `s-16-10-correct`, `s-16-11-correct`, `s-16-11-failure`, `s-19-criteria` (the changed row), `s-20-1-correct`, `s-20-files`, `s-22-opener`, `s-22-1-correct`, `s-22-3-correct`, `s-22-4-correct`, `s-22-files`, `s-23-opener`, `s-23-2-correct`, `s-23-3-correct`, `s-23-4-correct`, `s-23-8-correct`, `s-23-9-correct`, `s-23-10-correct`, `s-23-11-correct`, `s-23-13-correct`, `s-23-13-failure`, `s-23-14-correct`, `s-23-15-correct`, `s-23-21-correct`, `s-23-22-correct`, `s-23-24-correct`, `s-23-captions`, `s-23-files`. For the tall plates I looked at the bands that changed, found by script.
- At 2x: the L8 corners of `s-12-signature-correct` and `s-23-11-correct`, the misheard caption in `s-16-11-failure`, the foot of `s-23-10-correct`, and the lockmark in `s-20-1-correct`.
- The exports, before and after: the title, host and end frames in both shapes, with and without safe areas (corners at true size); A21's seven frames; version B's two files; S95's post, square (chart at true size) and story; A01. I also read A01's spec diff and the diffs of the landscape WebVTT file and the transcript.
- Note on the brief's plate list: `s-23-9` and `s-23-10` carry S95 (scored under K7), `s-23-14` carries the host frame (K2), and `s-20-1-correct` is chapter 20's masthead, not A01's card.

## Not seen

- The 1024, 390 and 360 px captures, the Charcoal stage, and the rule captures.
- The upright caption files, the SubRip files, and any page that shows A01's card in the guide.
- The changed plates outside the nine items (`s-22-2`, `-5` to `-10`, `s-23-1`, `-7`, `-12`, `-16` to `-19`, `-23`).
- I measured no contrast, checked no figure or word against its source (the evidence reader's E1 to E5), and ran no build or kit command.
