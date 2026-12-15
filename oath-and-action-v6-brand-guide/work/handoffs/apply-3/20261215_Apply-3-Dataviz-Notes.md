# Apply 3: data visualization notes

Oath & Action Brand Guide, Edition 06. December 15, 2026. Written by DV, the data visualization lead, for Engineer P, the editor, the design director, the research lead, the accessibility lead and the main session. Started 21:04 UTC.

DV holds `work/build/chart-kit/specs/s100.json`, `s106.json` and `s110.json`, the timeline form's `listed` key, the brief's data file with its sidecar, and the three scripts `ch24_25_chart_data.py`, `ch24_25_chart_data_check.py` and `ch24_25_chart_specs.py`. The three specs are written by `ch24_25_chart_specs.py` from the editor's words modules, so a chart's words change in the editor's module first and reach the spec when I run the generator.

## Status

- 21:09 UTC: notes started. Rulings and Contracts below are final enough to build from. Each says where a later line could move it.
- **`timeline.js`: done, 21:17 UTC.** This is the chart kit's only form edit in this chat; `step-tracker.js` is not edited (Ruling 3). Engineers P and V can plan their run orders after it. With `listed` absent the form draws the same bytes as before: 3,240 drawings of the kit's 108 specs, hashed before and after, are identical.
- 21:15 UTC: `work/build/data/illustrative-research-brief-01.csv` holds the new row, `work-paid-hours`, value 200. The data check passes, 44 of 44.
- 21:16 UTC: `s106.json` and its sidecar `eac-primary-types-2026-counts.meta.json` rewritten by their generators, one line each: the chart's source line now ends at the Massachusetts statute, as the editor's module has held it since chat 15b (Request 1). The explainer's back prints its source lines from the words module, so no export should move; the export compare at my close says whether one did.
- **21:30 UTC, for Engineer P, three things.** (1) Your Request 1: S106 has passed the chart kit since 21:16 UTC, so A45 can build. (2) Your Request 2, the tracker: draw S107 at **656** kit px and place it 516 pt wide (Ruling 3 and Contract 4, both rewritten; my first figure, 657, was wrong). At 656 "First chamber" breaks after "First", as it does today, so the three two-word names break alike; at 657 it fits its measure exactly and runs to within 8 kit px of "Second". My first ruling said the breaks were the same at 657. I had compared the two drawings' heights and never read their lines. (3) Page 10: S100's row gap is **10**, the design director's own fallback, so the drawing goes from U(8.5), 140.25, and ends on 676.11 (Ruling 4). `s100.json` holds 10 from 21:31 UTC.
- **21:30 UTC, for the design director:** S100 at a row gap of 6 is clean in the four-lane drawing page 10 prints, and crowded in the kit's one-column drawing of the same spec, where the arrowhead between two steps is 7 kit px tall in a 6 px gap and its base sits inside the step above. One key sets both drawings, so the spec takes 10 (Ruling 4).
- **21:31 UTC: the three specs and the data file are in, from the generators.** `s100.json`: `labels.row_gap` 10. `s110.json`: `labels.listed` true and the editor's alt. `s106.json`: the editor's reading guide with both counts. `illustrative-research-brief-01.csv`: timeline-3's sentence names Maria T., and the six drawn rows' `short` cells hold the editor's six list lines, each with its own full stop. The data script now reads those words from the editor's module, so nobody types them twice. The kit's `check` passes all twelve of the report's and explainer's specs and S09; the data check passes 51 of 51 and reads page 7's sentence as 2 x 100 / 200 = 1 of the 20 units.
- S110 at 641 kit px now stands 50 kit px, 39.29 pt. Page 13 prints its list from this moment (Engineer P's C2 reads `labels.listed`).
- If the editor changes a chart's word after 21:40 UTC, the two generators must run again, in this order, from the project folder, each under the lock: `python3 -I work/build/scripts/phase-4/ch24_25_chart_data.py <the commission's workbook>`, then `python3 -I work/build/scripts/phase-4/ch24_25_chart_specs.py`, then `python3 -I work/build/scripts/phase-4/ch24_25_chart_data_check.py` and the kit's `check`. The workbook is `S/a3/DV/eac/Primary_Types_and_Laws_by_State.xlsx` (from `https://www.eac.gov/sites/default/files/2024-04/Primary_Types_and_Laws_by_State.xlsx`; its SHA-256 is the one the sidecar records). At 21:40 UTC a scratch run of both gave the files on disk byte for byte, so the specs and the data file are in step with the editor's modules as they stood then. Say so under your Status, or resume me.
- **21:39 UTC: I wait for Engineer P's build, and end this turn.** Everything of mine that needs no built page is done. `work/build/app-kit/plates/a44.json` was last written at 21:15 UTC and `a45.json` at 20:50 UTC, both before my specs landed at 21:31 UTC. When chapter 24's order (A44, A03) and chapter 25's A45 have run with `s100.json`, `s110.json`, `s106.json` and the tracker at 656 kit px, resume me for: my look at page 10, page 13, page 12 and the explainer's front and back in their exports and on a built page at 1440 and 390 px; the six after pictures (`work/build/scripts/apply/apply3_dv_capture.cjs`, into `work/boards/apply-3/img/`); the export compare for what should not have moved; and my sign-off of the pages as built.
- **`s107: done, 22:01 UTC`.** Engineer P can build A45. What "done" holds, plainly: `s107.json` did not change, because nothing I can write in a step's name forces a break. The kit's wrap (`K.wrap` in `kit.js`) breaks at spaces alone and reads a line break in a name as a space; I tried a newline, a newline between spaces and a line separator in a scratch copy at 657 and 720 kit px, and "First chamber" stayed on one line each time (the line separator joined the two words for good). The design director's ruling is met all the same, by the width: `print-piece.mjs` now draws the tracker at 656 kit px (its `TRACK_PX`), where each name's measure is 101.33 kit px and "First chamber", 101.5 wide, breaks after "First". All three two-word names break after their first word there, as on the approved front. A new check proves it and guards it: `node work/build/scripts/apply/apply3_dv_tracker_names.mjs` passes at 656 and faults at 657. The kit's `check` and `build --no-png` pass S107, and all 3,240 drawings hash as they did at 21:31 UTC; S107's are the chat's starting bytes. See Request 4 for the one way to a true forced break, which is the main session's to give.
- **23:01 UTC: "Sign-off, stage 1" is written below.** Signed as built: page 10, page 13, the explainer's back and its front. Sent back, one fault: page 12, step 3 of the earlier route's card, which ends on the one word "held" in the exports (for the design director and Engineer P; Request 5 for the main session). The twelve pictures for the closing board are in `work/boards/apply-3/img/`, six before and six after, all taken at one depth with the chapters ahead of each plate hidden.
- For the design director's closing board (first written 21:39 UTC; the six pictures were retaken at 22:53 and 22:54 UTC at the fixed depth, with the six after pictures at 22:54 and 22:55 UTC and keep their names): the six before pictures are in `work/boards/apply-3/img/`, named `20261215_S100-Page-10-Before-<width>.png`, `20261215_S110-Page-13-Before-<width>.png` and `20261215_S106-Explainer-Back-Before-<width>.png`, at 1440 and 390 px, 2x. Each shows the chart's whole page as the guide's page places it. The after pictures will take the same names with "After".

## Rulings

### Ruling 1. Maria T. is paid for 200 hours in the month, and two hours cost her one unit (FE4-10)

The figure I set is **200**. The row:

| Column | Value |
|---|---|
| `id` | `work-paid-hours` |
| `part` | `work` (a new part, so no chart's `where` picks the row up) |
| `key` | 1 |
| `name` | Hours Maria T. is paid for in one month, by the hour; her pay is her household’s 100 units |
| `value` | 200 |

The arithmetic the build runs, in the data file's own units (a unit is one percent of what her household brings in in the month):

- one paid hour brings in 100 units ÷ 200 hours = 0.5 unit;
- two hours of unpaid time off cost 2 × 100 ÷ 200 = **1 unit**, exactly;
- 1 unit is one of the 20 units her household has left after the bills (`household-left-over`), which is 5 percent of what it keeps.

`ch24_25_chart_data.py` asserts this when it writes the file. `ch24_25_chart_data_check.py` computes it again from the file and reads the editor's sentence on page 7 against it.

Why 200, where the reviewer's example was 160:

1. The cost comes out whole. At 160 hours two hours cost 1.25 units, and the page would print "about one" for a figure a quarter larger. At 200 the sentence states the figure the file holds, with no rounding to defend. Every other figure in the invented record is a whole number chosen the same way (100, 40, 35, 25, 45, 20, 3).
2. The file's `value` column is an integer. The cost is derived and is never stored, and it still agrees with the column's type.
3. It agrees with the brief's inside. Page 3 says the service is open "while Maria T. is at work", and the day's rows hold her free in one block alone, 7 to 9 p.m. A home health aide paid for 200 hours in a month works about 46 hours a week, which fits a weekday that leaves her free only after 7 p.m. Nothing in the file or the words states her weekly hours, and this row does not either.

What the row adds to the invented record, said plainly: her pay is by the hour, and it is her household's whole income of 100 units. Without both, two hours off would not cost one unit. The row's name says both, and the sidecar's qualification repeats them.

For the editor (the words are yours; these are the facts they must agree with): the sentence may say that two hours cost her **one** of the 20 units, with no "about". If the base prints anywhere, it is "200 hours a month". For the research lead's F2: the three lines of arithmetic above are the whole of it.

### Ruling 2. The `listed` key: the drawing keeps the axis and the numbered discs, and the page sets the list (FE8-04, FE5-15)

Name: `labels.listed`. Shape: a boolean. `"listed": true` on a timeline spec means the events' words are set as a list by the page that places the drawing.

With `listed` true the wide drawing holds, for each lane: the lane's line, a numbered disc at each event (its number is its place in date order within the lane, from 1), the axis baseline, the year labels, and a short tick on the axis at each January 1 the axis names. It draws no event label and no leader. The phone drawing is unchanged, since it is already a dated list. With `listed` absent or false the form draws exactly what it drew before, byte for byte. The proof is under Tested: every drawing of every spec in the kit, hashed before and after the form edit.

The page sets the list, for three reasons: the list then sits on the page's own baseline grid in the page's caption style, as FE8-04 specifies (10/13.75 pt); a reading PDF and the report reader can tag it as a list, where words inside the drawing reach a screen reader only through the picture's alt; and the page can set it across its eight text columns, which the drawing does not know.

A spec that sets `listed` must be placed by a page that prints the list. S110 is placed by page 13 alone.

### Ruling 3. The tracker's pitch is set from the piece; `step-tracker.js` is not edited (FE8-15)

The step tracker gives each of its six steps one sixth of the drawing's width, with each step's words flush left at its sixth's left edge, and wraps each step's name at that sixth less 8 kit px. Today page 1 of the explainer draws S107 at 641 kit px, which prints 503.6 pt wide and gives a pitch of 83.9 pt. A pitch of 86 pt is a drawing 516 pt wide. The piece asks the kit for a width and places the drawing at that size, so no form change is needed.

The width to ask for is **656 kit px, placed 516 pt wide**. Rewritten at 21:30 UTC after Engineer P's Request 2:

| Drawn at | Each name's measure | "First chamber" (101.5 kit px wide) | Height |
|---|---|---|---|
| 641 kit px, today | 98.8 | Two lines, with "Committee vote" and "Second chamber" | 115 |
| 656 kit px | 101.3 | Two lines, as today | 115 |
| 657 kit px | 101.5 | One line, ending 8 kit px before "Second" | 115 |

At 656 the six names break exactly as the approved front breaks them, so the pitch is the one thing that moves. The margin is 0.17 kit px, and it is safe: the kit measures a word from its own table of font measures (`metrics.js`), so the same words give the same lines on every run. If a step's name ever changes, read the breaks again.

My first form of this ruling named 657 and said the names broke the same. I had compared the drawings' heights and never read their lines. Engineer P's picture showed the difference.

### Ruling 4. S100's `labels.row_gap` is 10 (FE8-01, the design director's Spec 1)

The design director's Spec 1 asks for 6 and names 10 as the fallback if a link or an arrowhead crowds. Tested in scratch at 21:26 UTC, with the kit's own build in a browser at 6 and by drawing at 6, 10, 13 and 27:

| Row gap | Height at 641 kit px | On the page | The four-lane drawing (page 10) | The kit's one-column drawing (a phone) |
|---|---|---|---|---|
| 27, today | 733 kit px | 575.9 pt | As approved | A 27 px link between steps |
| 13 | 691 | 542.9 pt | Clean | A 6 px stem and its arrowhead |
| 10 | 682 | 535.9 pt | Clean | A 3 px stem and its arrowhead |
| 6 | 670 | 526.4 pt | Clean: each link leaves a step's side and runs down a long way to the next | The arrowhead is 7 px tall in a 6 px gap. It has no stem, its base sits 1 px inside the step above and its point touches the step below |

One key sets the gap in both drawings, and the process explainer's form is not mine to change. So the spec takes **10**, the least gap in the spec's options that draws both correctly. On page 10 the drawing then goes from U(8.5), 140.25 pt, and ends on 676.11, inside the 676.5 limit, with the title on U(7) and the guide on U(8) as Spec 1 sets them. The page prints the four-lane drawing alone; the one-column drawing is the kit's own, for a narrow column.

## Contracts

### Contract 1. Page 10 prints S100's title and guide from the spec (FE8-01)

`kit_chart(P.chart, 641, ctx.faults)` in `report-page.mjs` already returns the spec as `d.spec`. Page 10 reads two keys from it and no word of its own:

| What prints | Read from | Today's value |
|---|---|---|
| The title | `d.spec.title` | Every step belongs to someone. |
| The reading guide | `d.spec.reading_guide` | Read the four steps in number order; each names who acts. You can take part at steps 2 and 3. |

Both pass through the page's own `tx()` and nothing else. The page's words (`PAGES['route']`) gain no title and no guide, so the words have one home: `CHARTS['S100']` in the editor's module, then `s100.json`, then the page. If the editor changes either sentence, I run the generator and page 10 follows on its next build. Where the two keys print and at what size is the design director's spec.

### Contract 2. Page 13 prints S110's list from the spec and the data file (FE8-04)

Page 13 prints the list when `d.spec.labels.listed === true`. Everything it needs is in `d.spec` and in the data rows the renderer already reads with `data_rows()`:

| The list needs | Read from |
|---|---|
| Which rows | The rows of the data file that `d.spec.where` selects: `part` equal to `d.spec.where.part` (`timeline`), `kind` equal to `d.spec.where.kind` (`step`), and `id` not in `d.spec.where.id.not` (`timeline-5`). Six rows today |
| Their order | Ascending `key` (`d.spec.sort`), which the data check holds equal to date order |
| Each row's number | Its place in that order, from 1. The form numbers the discs the same way, so list line 3 is disc 3 |
| Each row's date | `row[d.spec.encode.date]` (`date`, as `2026-09-15`), printed whole as the kit's `date` format prints it: `September 15, 2026` (`d.spec.labels.date_format` is `date`) |
| Each row's words | `row[d.spec.encode.label]` (`short`), exactly as stored, with its own full stop where the editor gives one. The renderer adds the number, the date and the full stop after the date, and no other word or mark |

The words in `short` are the editor's six list lines. `ch24_25_chart_data.py` reads them from the editor's module, with each step's long sentence (`name`), so event 3 says "Maria T." in both. The data check holds both equal to the module.

The drawing's size with `listed`: 50 kit px at every wide width, which is 39.29 pt at 641 kit px, where it stood 330 kit px, 259.3 pt.

The picture's alt is `d.spec.alt` unless the page sets `chart_alt`. The spec holds the editor's new alt from 21:31 UTC: "A timeline from December 2025 to January 2027. Six events, numbered on the axis and listed in order under it." It follows the accessibility lead's R6.1.

Engineer P's C2 takes this contract as written. The editor's module held a second copy of the list for a few minutes (`timeline.list`, the design director's proposed slot) and has dropped it, so the six lines have one home: `CHARTS['S110']['short']` in the editor's module, which `ch24_25_chart_data.py` reads into the data file's `short` cells.

### Contract 3. S106's reading guide (FE11-18)

The guide is `PIECES['P01']['back']['reading_guide']` in `phase4_ch25_words.py`, the editor's file. The explainer's back prints it from there, and my generator writes the same sentence into `s106.json`. Done at 21:31 UTC; signed under "Sign-offs".

### Contract 4. The explainer's tracker on the grid (FE8-15)

In `print-piece.mjs`, the front draws `kit_chart(spec.chart_front, 641, faults)` and places it at 54 pt. The contract, rewritten at 21:30 UTC:

- Draw S107 at **656 kit px**: `kit_chart(spec.chart_front, 656, faults)`.
- Place it **516 pt wide**, which is a scale of 516 ÷ 656 pt a kit px for this drawing alone, in place of 16.5 ÷ 21. The six steps' words then start at 54, 140, 226, 312, 398 and 484 pt exactly, and steps 1, 3 and 5 stand on the three blocks' left edges.
- The drawing stands 115 kit px, 90.46 pt at that scale, where today's stands 90.36. The kit's 13 px words print at 10.226 pt in place of 10.214, and the 15 px names at 11.80 pt in place of 11.79.
- The drawing's box runs to 570 pt, 12 pt past the right margin at 558 pt. Its ink does not: "Governor" is 69.2 kit px wide and ends at 538.4 pt. If the piece's checks fault the box for that, say so and I will look again.

I also sign the same drawing placed at the kit's own scale, 16.5 ÷ 21, if the piece cannot take a scale of its own: the stops then stand at 54, 139.90, 225.81, 311.71, 397.62 and 483.52 pt, so steps 3 and 5 miss their blocks by 0.19 and 0.38 pt, where today they miss by 4 and 8.

Do not draw it at 657: see Ruling 3.

## Sign-offs

Two kinds. The words and the specs I can sign now, from the editor's modules, the data files and the kit. The pages as built wait for Engineer P's build (see the last Status line).

### Signed, 21:35 UTC: the words that state or frame a chart, read in the modules against the data

| Where | The words | Read against | Verdict |
|---|---|---|---|
| S100, title and guide, now printed on page 10 | "Every step belongs to someone." "Read the four steps in number order; each names who acts. You can take part at steps 2 and 3." | The four `route_now` rows: each has an owner; rows 2 and 3 alone hold a public part | Signed. The words are unchanged; the page now prints them |
| Page 11, the guide | "Public hours is the dark bar." | S101's `labels.named`, Public hours, 40 | Signed |
| Page 13, the six list lines (`short`) | 1 "The council adopts the budget for fiscal 2026." 2 "The clerk revises the route from five steps to four." 3 "Maria T. sends the clerk her question." 4 "The clerk puts it on the agenda." 5 "The council meets at 7 p.m., with public comment first." 6 "We report what the council decided." | The six rows' dates and long sentences; the routes' 5 and 4 steps | Signed. Each line is a short form of its row's sentence and adds no fact. Lines 5 and 6 are scheduled steps set in the present tense like the rest; the page's note says which dates are scheduled (see "Not made", row 1) |
| Page 13, event 3's sentence (the table and the page's reading text) | "Maria T. sends the town clerk her question about the hours." | timeline-3, September 15, 2026, who acts: Resident | Signed. The data file, the words module and the spec's table say the same |
| S110, the alt | "A timeline from December 2025 to January 2027. Six events, numbered on the axis and listed in order under it." | The drawing: one axis, domain November 2025 to February 2027, six numbered discs; the accessibility lead's R6.1 | Signed |
| Page 7, the intro | "A visit takes unpaid time off. Two hours cost her one of the 20 units she keeps each month." | `work-paid-hours` 200, `household-income` 100, `household-left-over` 20: 2 x 100 / 200 = 1 | Signed. The data check reads this sentence and fails if either figure moves |
| Page 3, the first finding | "0", "hours open each week while Maria T. is free", "The service closes at 5 p.m. on weekdays" | `week-shared-hours` 0; the service's hours, 9 a.m. to 5 p.m. | Signed |
| Page 6, the intro | "Of every 100 units Maria T.’s household brings in each month, 20 are left. Income is a flow, and savings build up as a stock." | The household's four rows: 100, 35, 45, 20 | Signed |
| Page 12, the intro | "Until March 2026 a question went to a committee that held no hearing on it. Now it goes on the council’s agenda in four recorded steps." | The earlier route's step 3, never held; the route now, 4 steps; the revision, March 3, 2026 | Signed |
| S106, the reading guide, on the explainer's back | "... Open primaries, the type the bill would bring, hold 15 states, and closed and partially closed primaries hold 18 between them." | `eac-primary-types-2026-counts.csv`: Open 15; Closed 9 and Partially closed 9; the six counts sum to 50. The research lead's F4, row 4.5: 15 confirmed against the commission's file; 18 confirmed with New Mexico's 2025 law, which the sidecar and the back's source line name (the commission's own file, not yet updated, gives 19) | **Signed against F4.** The guide now gives the comparison both ways. The measure line keeps "as of December 1, 2026", which the 18 needs. The data check now reads both counts against the derived file |

### Signed, 21:31 UTC: the three specs and the form

- `s100.json`: one key moved, `labels.row_gap` 27 to 10 (Ruling 4).
- `s110.json`: `labels.listed` true, the editor's alt, one internal note added.
- `s106.json`: the reading guide (above) and the source line (Request 1).
- `timeline.js`: the `listed` key (Ruling 2). S09, the one other chart on the form, draws the same bytes.

## Sign-off, stage 1

Written 23:01 UTC, from Engineer P's build of record (the exports of 22:33 and 22:34 UTC in `work/build/exports/phase-4/`) and the guide's strict build of 22:45 UTC (`S/look1/guide.html`). I read each proof at its own 1,632 by 2,112 px, each frame on the guide's page at 1440 and 390 px, and the reading files' text for pages 10, 12 and 13 and the explainer's back.

### Signed as built

| What | Owner of the page | What I checked | Verdict |
|---|---|---|---|
| Page 10, S100 at a row gap of 10 from 140.25 pt | Engineer P, to the design director's Spec 1 | The proof: the title "Every step belongs to someone." and the guide print word for word from the spec, the title under the evidence line, the guide on one line, the four lane names under it. The drawing's four steps, three links and three arrowheads are whole, each link with a long run into the next step; the drawing ends above the source line. Against the start's proof, pixels move between 100.9 and 675 pt and nowhere else. On the guide's page at 1440 and 390 px the frame shows the same page. The reading file gives the title, then the guide, then the drawing | **Signed** |
| Page 13, S110's axis with the page's list | Engineer P, to Spec 3 and my Contract 2 | The proof: one axis, a tick at January 1 of 2026 and of 2027 with its year under it, six numbered discs in date order, no label and no leader. The list under it holds the same six in two columns, 1 to 3 then 4 to 6, each number matching its disc, each date in full with its full stop, each line the editor's words, event 3 naming Maria T. Disc 6 stands clear of the 2027 tick. Against the start's proof, pixels move from 274.9 to 675.4 pt; the head is the same pixel for pixel. On the guide's page at 1440 and 390 px the frame shows the same page. The reading file reads the axis's six numbers, then the six lines in order, each once | **Signed** |
| The explainer's back, S106's guide | Engineer P, the editor's words | The proof: the guide's third line gives both counts, "hold 15 states, and closed and partially closed primaries hold 18 between them", over bars that read 9, 9, 4, 8, 15 and 5. The drawing did not move. The notes stand in two columns and still hold the Question 3 record with its figures, now opening "Question 3, on the front, is on record:" (three words the editor added under Spec 11). Against the start's proof, pixels move at the guide's third line and in the notes and nowhere else; the two pictures from the guide's page say the same | **Signed**, against the research lead's F4 |
| The explainer's front, the tracker at 656 kit px | Engineer P, my Contract 4 | The proof: "Committee", "First" and "Second" each stand over "vote", "chamber" and "chamber"; "Filed", "Committee" and "Second" start on the three blocks' left edges (144, 603 and 1,062 px of 1,632, which is 54, 226 and 398 pt). The same on the guide's page at 1440 px. The guard passes at 656 | **Signed** |

### Sent back

| What | To | The exact fault | The fix |
|---|---|---|---|
| Page 12, S103's cards under the 1.5 pt head rule | The design director (Spec 5) and Engineer P; the main session for the choice (Request 5) | The rule in place of the box is right, and I sign that part. But with the box gone the list's measure is wider, and in the earlier route's card step 3 now breaks "Committee hearing, committee, never" / "held". The approved page broke it "Committee hearing, committee," / "never held". The one word left on the second line is half of the card's finding. It is so in the proof, the reading PDF and the press PDF (read with `pdftotext`). The guide's own frame of the same page breaks it the old way at 1440 and 390 px, so the plate and the exports now disagree: the line sits on the edge of its measure | Either holds "never held" together. (a) Engineer P keeps the list's old measure in the page's style, 12 pt in from the right as the box's padding gave it. (b) I set a no-break space between "never" and "held" in the data file's `steps` cell, through `ch24_25_chart_data.py`, which holds the pair together at every width and in the kit's own drawing. I prefer (b), and it changes a word space in S103, a chart this brief does not give me, so it waits for the main session's word |

### The changed words that state or frame a chart

Read at 22:58 UTC in the two words modules as they stand, and on the built pages. The table under "Sign-offs" above holds my first reading of 21:35 UTC; every row of it stands but one, page 6's intro, which the editor has since reset.

| Piece | The words | Verdict |
|---|---|---|
| Brief, page 3 | Headline "The council sets the hours and hears the public on November 10."; the first finding, "0", "hours open each week while Maria T. is free", "The service closes at 5 p.m. on weekdays" | Signed: the meeting is timeline-7, and the zero is `week-shared-hours` |
| Brief, page 6 | "Maria T.’s household brings in 100 units a month, and 20 are left. Income is a flow, and savings build up as a stock." | Signed: 100, 35, 45, 20 |
| Brief, page 7 | "A visit takes unpaid time off. Two hours cost her one of the 20 units she keeps each month." | Signed: 2 x 100 / 200 = 1; the data check reads it |
| Brief, page 9 | "Each chart that follows is built from these parts. Red marks one thing: the step on page 16." | Signed for its first sentence, the one that changed: pages 10 to 13 keep the parts page 9 names. The sentence on red did not change and I did not read it again |
| Brief, page 10 | S100's title and guide; the page's alt | Signed |
| Brief, page 11 | "Public hours is the dark bar." | Signed |
| Brief, page 12 | "Until March 2026 a question went to a committee that held no hearing on it. Now it goes on the council’s agenda in four recorded steps." | Signed |
| Brief, page 13 | The six list lines, event 3's sentence, S110's alt, the page's alt | Signed |
| Brief, page 17 | "We also count again the hours a week the service is open while Maria T. is free, which page 7 puts at zero." | Signed: page 7's figure is 0 |
| Rule 24.9's row and Rule 24.12's System map and Timeline rows | "A route in its lanes across the whole page, under its own title and reading guide; the spread’s headline sits on the facing page"; "one axis with its numbered events, the events as a numbered list in date order" | Signed: each says what the page now draws |
| Explainer, back | S106's guide | Signed against F4 |
| Rule 25.3's Tracker row | "Six steps on a pitch of 86 pt, two grid columns, so steps 1, 3 and 5 start on the three blocks’ left edges" | Signed: 86 pt exactly, as built |
| Letter, second sheet | "or the sources behind the explainer’s chart, write to the editor and we will send them" | Signed: the back names each source |
| Slides | No word of the data slide changed (its title, measure line and source line are the start's). Slide 2's source line moved its full stop inside the quotation mark; it cites the atlas and no chart. The two new slides hold no chart | Nothing of mine to sign; none sent back |

### Run on the tree as it stands, 22:47 UTC

- `apply3_dv_tracker_names.mjs`: passes at 656 kit px.
- `apply3_dv_draw_all.mjs`: 3,240 drawings, each identical to the 21:31 UTC run; against the chat's start, S100's 30 and S110's 30 moved and no other.
- Both generators in a scratch copy: every spec and data file comes back byte for byte, so the editor has changed no chart's word since 21:31 UTC (the editor's own Status says the same at 22:03 and 22:50 UTC).
- `ch24_25_chart_data_check.py`: 51 passed, 0 faults. The kit's `check` on S99 to S110 and S09: 13 pass.

### The pictures

Twelve in `work/boards/apply-3/img/`, for the design director's closing board: `20261215_S100-Page-10-`, `20261215_S110-Page-13-` and `20261215_S106-Explainer-Back-`, each `Before-` and `After-` at `1440` and `390`, 2x. Before is `S/build0/guide.html`, after is `S/look1/guide.html`. Each shows the chart's whole page as the guide's page places it.

Depth, by the main session's ruling of 22:39 UTC: in both builds every chapter ahead of the plate's own is hidden (23 for the brief's reader, 24 for the explainer), and a spacer sets the frame's top edge 40,000.125 px down the document. The eighth of a pixel matters: aimed at 40,000 exactly, the edge measured 39,999.9995 in one build and 40,000.0004 in the other, and at 2x the two pictures of page 13 came out one device row apart. I retook all twelve.

What the pairs show, counted by script: the explainer's back differs between before and after in two bands of rows alone, the guide's third line and the notes. Pages 10 and 13 differ where they should and also, faintly, at hairline edges in parts that did not change: the kicker label's rules, the second line of page 13's headline, the foot rule. Those parts are identical pixel for pixel in the two exports, their markup is the same in both builds, and two takes of the same build are identical. So something in how the reader scales a page differs between the two builds by a fraction of a device pixel. A reader sees nothing of it and the pictures serve the board, and I did not find the cause (Request 6).

## Words for

None of mine. The editor writes every word a chart prints.

## Requests

1. **For the main session: S106's spec and its sidecar held a source line the generators no longer write.** Answered at 21:34 UTC: the generators' line stands, and the register row is A3-DV-5. Before any change of mine, I ran both generators in a scratch copy to prove they reproduce today's files. Every file came back the same but two: `work/build/chart-kit/specs/s106.json` (`source_line`) and `work/build/data/eac-primary-types-2026-counts.meta.json` (`printed_source_line`). Both ended with a sentence the editor moved out of the back's source line in chat 15b, into `back.front_source_line`:
   - On disk until 21:16 UTC, after "Massachusetts’s rule is M.G.L. c. 53, §§ 37 and 38.": "Secretary of the Commonwealth of Massachusetts, election statistics, Question 3, state election of November 3, 2026, Massachusetts. Retrieved December 5, 2026. Yes 1,036,345, no 1,613,458; the shares leave out blank ballots."
   - As the generators write it from the editor's module: the line ends at "Massachusetts’s rule is M.G.L. c. 53, §§ 37 and 38."
   What I did: my data row needs `ch24_25_chart_data.py` to run, and that script writes the sidecar, so the sidecar took the generator's line at 21:15 UTC. The kit then failed S106 ("the source line differs from ... printed_source_line"), which would have stopped Engineer P's build of the explainer, so I ran `ch24_25_chart_specs.py` at 21:16 UTC and the spec took the same line. The kit passes S106 again. Question 3 is not S106's data, so the shorter line is the right one for the chart, and the explainer's back prints its two source lines from the words module, where the Question 3 record keeps its own line. This is a change no finding names. If you want the old line kept, the place to keep it is a line in the editor's module, and I will run the generators again.
2. **For the editor: S110's alt.** Met at 21:28 UTC. The editor typed the alt in R6.1's form before I asked, and the spec holds it.
3. **For the main session: my scratch scripts.** Answered at 21:34 UTC and done at 21:36 UTC. The four stand in `work/build/scripts/apply/`: `apply3_dv_draw_all.mjs` (every kit drawing hashed; the proof that a form edit moved no other chart), `apply3_dv_draw_one.mjs`, `apply3_dv_still.mjs` (a spec drawn as the print renderers draw it) and `apply3_dv_capture.cjs` (the before and after pictures). Each parses and names its command in its head; three were run from the repository after the copy.
4. **For the main session, 22:01 UTC: the forced break as you ruled it cannot be written in S107's names.** The wrap that sets a step's name is `K.wrap` in `kit.js`, which this brief says nobody touches, and it has no forced break: it splits a name at spaces, tabs and line breaks alike and fills each line greedily. The step tracker's form passes the name straight to it. So the names break alike by the drawing's width and by nothing in the spec, with 0.17 kit px to spare at 656. That is a fixed sum (the kit measures words from its own table), and the new check fails the day a name, the font table, the form or the width moves it. If you want the break held by a key instead, it is one line in `step-tracker.js`, a `labels.name_max` that caps the names' measure at today's 98.8 kit px, with that key in S107's generator; it makes every kit plate stale once more, which is why I have not asked for it. Register row A3-DV-3 holds it for chat 17. Engineer P's front is right as it stands at 656.
5. **For the main session, 23:01 UTC: page 12's step 3 ends on "held".** The fault and two fixes are under "Sign-off, stage 1", "Sent back". Fix (b) is mine to run in one pass of the data generator, and it changes a word space in S103's steps, so I wait for your word. Fix (a) is Engineer P's and touches no chart.
6. **For the main session and Engineer P, 23:01 UTC: the report reader's pages differ faintly between two builds where nothing changed.** At one depth, with the earlier chapters hidden, pages 10 and 13 in the reader differ at hairline edges in their unchanged heads (page 13 at 1440 px: 682 pixels in the kicker's row, 2,392 at the headline's second line, 1,422 at the foot rule, by up to 202 of 255 levels), where the two exports are identical and two takes of one build are identical. The explainer's back, in Rule 25.3's plate, shows none of it. It may be the same kind of thing as the 90 pixels on Rule 20.6's plate, inside the reader's scaling. No reader sees it. A pixel proof of a reader page between two builds should be read from the exports.

## Routine calls

- D5-xxx | Maria T.'s paid hours in the month are 200 | Two hours then cost exactly one unit, a whole number like every other figure in the invented record; 160 gives 1.25 and a rounding the page would have to defend
- D5-xxx | The new row sits in a part of its own, `work` | Every chart reads the file with a `where` on `part`, so a row in `household` would join S104, S105 and S108
- D5-xxx | The row's name says her pay is by the hour and is her household's 100 units | The research lead's row 2.8: without both, two hours off do not cost one unit of the household's 100
- D5-xxx | `labels.listed` is a boolean and the page sets the list | The list takes the page's grid and caption style and a list's tags; the board's sketch of page 13 was drawn this way
- D5-xxx | With `listed`, discs are numbered whether or not the spec sets `dot_numbers`, and the form warns and draws plain dots where two events stand too close | A list keyed by number needs its numbers on the axis
- D5-xxx | `step-tracker.js` is not edited | The form's pitch is a sixth of the width it is asked to draw, so the piece sets 86 pt by asking for 656 kit px and placing the drawing 516 pt wide
- D5-xxx | The tracker is drawn at 656 kit px, where 657 is the nearer whole number to 516 pt at the kit's scale | At 657 "First chamber" fits its measure exactly and stops breaking as its two neighbours do
- D5-xxx | S100's row gap is 10, the design director's fallback, where Spec 1 asked for 6 | At 6 the kit's one-column drawing of the same spec sets a 7 px arrowhead in a 6 px gap
- D5-xxx | S107's spec takes no edit for the names' break, and a check script guards the break at 656 kit px | The kit's wrap has no forced break, and at the piece's width the three names already break after their first word
- D5-xxx | The data script reads the timeline's sentences and the six list lines from the editor's module | One home for the words (DV15-4); the script's own copies had drifted from the module in one line
- D5-xxx | Both generators were run for S106 and its sidecar at 21:16 UTC, before the editor's guide landed | The sidecar's line had moved with my data run, and the kit failed S106 until the spec took the same line, which stopped Engineer P's build of the explainer
- D5-xxx | The data check gains three lines for S106's guide and four for S110's list | Each new printed figure is read against its file by a script, as Rule 24.10 asks of the brief
- D5-xxx | The twelve pictures are taken with the earlier chapters hidden and the frame's top 40,000.125 px down the page | The main session's ruling on depth; an eighth of a pixel keeps the edge off a device pixel's boundary at 2x, where two builds had come out a row apart
- D5-xxx | Page 12 is sent back for one line break and S103's data is left as it is | The fix that holds "never held" together in the data file changes a chart this brief does not give me
- D5-xxx | The before and after pictures show each chart's whole page as the guide's page places it, at 1440 and 390 px, 2x | The three changes are to the page round the drawing as much as to the drawing

## Measures

None of mine to enter. My generators write under `work/build/chart-kit/specs/` and `work/build/data/`, and no file under `work/build/guide/`. The three charts reach the guide's page through the plates Engineer P's kit builds write (`app-kit/plates/a44.json` and `a45.json`), and those rows are Engineer P's.

For the record, the kit's drawings at the width the pages draw them, 641 kit px on Newsprint:

| Chart | Before | After |
|---|---|---|
| S100 | 5,966 bytes, 733 kit px tall | 5,966 bytes, 682 kit px tall |
| S110 | 4,983 bytes, 330 kit px tall | 2,429 bytes, 50 kit px tall; the page's list adds its own markup |
| S106 | Unchanged: the drawing holds neither the guide nor the source line | The same bytes |

## Moved exports

None written by me. My specs, form and data file move these exports of Engineer P's when the kit builds them; Engineer P lists them with their regions:

| Export | My change | Region |
|---|---|---|
| Research brief 01, page 10 (proof, reading PDF, press PDF, the reader) | S100's row gap; the page prints the spec's title and guide | The whole drawing, and the band over it |
| Research brief 01, page 13 | S110 `listed`; the six list lines; event 3 | From the evidence line to the source line |
| The explainer, back | S106's guide | The reading guide's third line |
| The explainer, front | The tracker at 656 kit px | The tracker's drawing |

## Not made

| Code | Source | Where | What is wrong | Suggested fix | Why not made | Status |
|---|---|---|---|---|---|---|
| A3-DV-1 | DV, Apply 3, on reading S110 with its labels gone | Chart S110 on page 13: `work/build/chart-kit/forms/timeline.js`, `s110.json` | Discs 5 and 6 are scheduled steps, after the brief's date of October 26, 2026, and they draw exactly as the four done steps do. The measure line and the note under the list say so in words; the axis does not. Chat 15's first form of the chart drew the brief's date as a dashed line "so a scheduled step never reads as a done one" | Draw a scheduled step as an open ring with its number in the label ink, as the step tracker draws a step ahead, and mark the brief's date on the axis; the list can then end lines 5 and 6 with the page's own word "Scheduled" | A redraw no finding names. Every chart redraw but the three changes named here waits for chat 17 | Open, for chat 17 |
| A3-DV-2 | DV, Apply 3, testing the design director's Spec 1 | `work/build/chart-kit/forms/process-explainer.js`, `labels.row_gap` | One key sets the space between steps in the four-lane drawing and in the one-column drawing. A page that needs the lanes closed up (page 10 wanted 6 px) crowds the one-column drawing, whose arrowhead is 7 px tall | Give the one-column arrangement a floor of 12 px whatever `row_gap` says, or a key of its own | The form is not among the files this chat gives me | Open, for chat 17. Page 10 takes a row gap of 10 and the half-unit top the design director named as the fallback |
| A3-DV-3 | DV, Engineer P and the design director's Spec 11, Apply 3, FE8-15 | `work/build/chart-kit/forms/step-tracker.js`; `kit.js`'s `K.wrap`; the explainer's front | The tracker's pitch and its names' measure both come from the drawing's width, and the kit's wrap has no forced break. So the three two-word names break alike at the 86 pt pitch only because the piece draws at 656 kit px, 0.17 kit px short of the width at which "First chamber" sets on one line. It holds and a check guards it (`apply3_dv_tracker_names.mjs`); a producer who changes a step's name has no key to hold a break | A `labels.name_max` key in the form for the names' measure (and a `pitch` key, so a piece need not widen the drawing past its margin), or a break mark the wrap honors | The main session's ruling of 21:58 UTC: `step-tracker.js` stays untouched; `kit.js` is nobody's in this chat | Open, for chat 17. The front is right as built at 656 |
| A3-DV-4 | DV, Apply 3 | `phase4_ch24_words.py`, `CHARTS['S110']['title']` | The module holds a chart title, "Eleven months separate the budget from the meeting.", that nothing prints: the spec takes the page's headline, "Eleven months pass from budget to meeting." | Drop the unused line or make it the headline's twin | A chart title, and the editor's file; chart titles wait for chat 17 | Open, for chat 17 |
| A3-DV-5 | DV, Apply 3, on proving the generators before a change; the main session's answer of 21:34 UTC | `work/build/chart-kit/specs/s106.json` (`source_line`) and `work/build/data/eac-primary-types-2026-counts.meta.json` (`printed_source_line`) | Both files held a source line their generators had not written since chat 15b: it ended with the Question 3 record's sentence, which the editor moved to `back.front_source_line` then. The files were never written again, so the stale pair agreed with each other and the kit passed | Run both generators whenever the words modules change, and prove before each chat that the generators reproduce the files on disk | Made, and so not held: both files took their generators' line at 21:15 and 21:16 UTC, on the main session's ruling that the spec follows its sidecar and the sidecar its generator (V29). The explainer's back prints the Question 3 record from the editor's module, which still holds it; Engineer P's compare of the back proves it | Closed when Engineer P's compare shows the record on the back, word for word |

## Tested

- Before any change, in a scratch copy: both generators run on the unchanged tree. Every data file, sidecar and spec came back byte for byte but two, `s106.json` and `eac-primary-types-2026-counts.meta.json` (Request 1). The Election Assistance Commission's workbook, downloaded at 21:10 UTC, has the SHA-256 the sidecar records.
- The form edit: every spec in the kit's `specs/` folder (108) drawn through `run_spec` and `K.draw` at 15 widths from 256 to 1440 px on Newsprint and Charcoal, 3,240 drawings, each hashed (`S/a3/DV/draw_all.mjs`; 150 of them are the four card forms, which draw as HTML and report the same error before and after). Two runs on the unchanged tree gave identical files. After the form edit, with no spec changed: all 3,240 identical. After the specs and the data file: 3,180 identical, and the 60 that moved are S100's 30 and S110's 30. S09, the other chart on the timeline form, and S106's drawing are among the identical.
- S110 with `listed`: 50 kit px tall at each of the eight wide widths drawn (510 to 1440); the seven phone widths draw the dated list, with the editor's new lines.
- The kit's `check` on S99 to S110 and S09, after the last generator run: 13 pass, 0 faults. The kit's `build --no-png`, which adds the sweep of every whole width from 256 to 720 px, on S100, S106, S110 and S09: 4 pass, 0 faults, 0 warnings.
- The kit's full `build` of S100 at a row gap of 6, in a browser, into scratch: 0 faults. Read by eye at 1440 and 390 px: the four-lane drawing clean, the one-column drawing crowded (Ruling 4). S100 drawn at row gaps of 27, 13, 10 and 6 at 641 and 358 kit px, with the one-column links read in the SVG.
- S107 drawn through `kit-frame.mjs`'s `chart_still` at 641, 656 and 657 kit px, with each name's lines read in the SVG, and the six names measured with the kit's own `K.measure` (Ruling 3).
- The tracker's names, 22:01 UTC: in a scratch copy of the kit, S107 with a newline, a newline between spaces and a line separator (U+2028) after each two-word name's first word, drawn at 657 and 720 kit px: no forced break in any. `apply3_dv_tracker_names.mjs`, which draws S107 through `chart_still` and reads each name's lines: passes at 656 and 641 kit px, faults at 657 ("First chamber" on one line). The kit's `check` on S107 and S62 and `build --no-png` on S107: pass, 0 faults. `apply3_dv_draw_all.mjs` again: 3,240 drawings, each identical to the 21:31 UTC run, and S107's identical to the chat's start.
- Stage 1's sign-off, 22:47 to 23:01 UTC: the five proofs read at full size (pages 10, 12 and 13, the explainer's back and front); each compared with the start's proof by script, with the bands of rows that moved; `pdftotext` on pages 10, 12 and 13 of the brief's reading file, page 12 of its press file and the start's reading file, and the explainer's back; the frames on the guide's built page at 1440 and 390 px for pages 10, 12 and 13 and the explainer's back and front (the front and page 12 looked at, the three charts' pairs also compared by script); the guard, the drawing hashes, the generators' scratch run, the data check and the kit's `check`, as listed under "Sign-off, stage 1". Two takes of the after pictures at 1440 px: identical, 0 pixels.
- `ch24_25_chart_data_check.py`: 51 passed, 0 faults, at 21:31 UTC. It now reads the paid hours, the cost sentence on page 7, the six list lines and S106's two counts.
- `node --check` on `timeline.js` and `python3 -I -m py_compile` on the three scripts after each save.
- `git status` after each generator run: `s100.json`, `s106.json`, `s110.json`, the brief's data file and its sidecar, the counts' sidecar, the three scripts and `timeline.js`, and no other file of the chart kit or the data folder.
- The six before pictures, from `S/build0/guide.html` at 21:26 UTC: each frame's box held steady for two readings, its top edge on a whole pixel, the document as wide as the window. I looked at four of the six: page 10 at 1440 px, page 13 at 1440 and 390 px, and the explainer's back at 1440 px.

## Not tested

- The kit's full `build` in a browser on the three specs as they stand. The same checks ran without a browser (`build --no-png`, with the sweep), and I gave the browser to the pictures.
- The whole export compare against the start commit (`apply_export_compare.py`). I compared five proofs by my own script; Engineer P's compare covers the rest.
- The reading PDF's tags for page 13 (the accessibility lead's R6 proof) and veraPDF: Engineer P's and the accessibility lead's.
- The press PDFs by eye, and the explainer's front on the guide's page at 390 px by eye (the frame there is 139 px wide).
- The cause of the faint edge differences in the reader between the two builds (Request 6).
- The slides' pictures: no chart word changed on them, and I opened none.
- New Mexico's Senate Bill 16 was not read again; the 18 rests on chat 15a's reading, as the research lead's F4 says.

## Change log

Created:

- `work/handoffs/apply-3/20261215_Apply-3-Dataviz-Notes.md` (this file)
- `work/build/scripts/apply/apply3_dv_draw_all.mjs`, `apply3_dv_draw_one.mjs`, `apply3_dv_still.mjs`, `apply3_dv_capture.cjs`, `apply3_dv_tracker_names.mjs`
- `work/boards/apply-3/img/`: twelve pictures, `20261215_S100-Page-10-`, `20261215_S110-Page-13-` and `20261215_S106-Explainer-Back-`, each `Before-` and `After-`, at `1440.png` and `390.png`

Modified:

- `work/build/chart-kit/forms/timeline.js` (the `listed` key)
- `work/build/chart-kit/specs/s100.json`, `s106.json`, `s110.json` (written by their generator)
- `work/build/data/illustrative-research-brief-01.csv` and `.meta.json`; `work/build/data/eac-primary-types-2026-counts.meta.json` (written by their generator)
- `work/build/scripts/phase-4/ch24_25_chart_data.py`, `ch24_25_chart_data_check.py`, `ch24_25_chart_specs.py`

No other file. I ran `git status` and `git diff` and no other git command.

