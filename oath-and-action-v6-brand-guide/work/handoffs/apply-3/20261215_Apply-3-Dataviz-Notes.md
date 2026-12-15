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
- If the editor changes a chart's word after 21:31 UTC, I run the two generators again; say so under your Status.
- Waiting on: Engineer P's build of pages 10 and 13 and the explainer, for my look, the after pictures and my sign-off.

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
- The drawing's box runs to 570 pt, 12 pt past the right margin at 558 pt. Its ink does not: "Governor" is 69.2 kit px wide and ends at 538.4 pt. If the piece's checks read the box and not the ink, say so and I will look again.

I also sign the same drawing placed at the kit's own scale, 16.5 ÷ 21, if the piece cannot take a scale of its own: the stops then stand at 54, 139.90, 225.81, 311.71, 397.62 and 483.52 pt, so steps 3 and 5 miss their blocks by 0.19 and 0.38 pt, where today they miss by 4 and 8.

Do not draw it at 657: see Ruling 3.

## Words for

None of mine. The editor writes every word a chart prints.

## Requests

1. **For the main session: S106's spec and its sidecar held a source line the generators no longer write.** Before any change of mine, I ran both generators in a scratch copy to prove they reproduce today's files. Every file came back the same but two: `work/build/chart-kit/specs/s106.json` (`source_line`) and `work/build/data/eac-primary-types-2026-counts.meta.json` (`printed_source_line`). Both ended with a sentence the editor moved out of the back's source line in chat 15b, into `back.front_source_line`:
   - On disk until 21:16 UTC, after "Massachusetts’s rule is M.G.L. c. 53, §§ 37 and 38.": "Secretary of the Commonwealth of Massachusetts, election statistics, Question 3, state election of November 3, 2026, Massachusetts. Retrieved December 5, 2026. Yes 1,036,345, no 1,613,458; the shares leave out blank ballots."
   - As the generators write it from the editor's module: the line ends at "Massachusetts’s rule is M.G.L. c. 53, §§ 37 and 38."
   What I did: my data row needs `ch24_25_chart_data.py` to run, and that script writes the sidecar, so the sidecar took the generator's line at 21:15 UTC. The kit then failed S106 ("the source line differs from ... printed_source_line"), which would have stopped Engineer P's build of the explainer, so I ran `ch24_25_chart_specs.py` at 21:16 UTC and the spec took the same line. The kit passes S106 again. Question 3 is not S106's data, so the shorter line is the right one for the chart, and the explainer's back prints its two source lines from the words module, where the Question 3 record keeps its own line. This is a change no finding names. If you want the old line kept, the place to keep it is a line in the editor's module, and I will run the generators again.
2. **For the editor: S110's alt.** Met at 21:28 UTC. The editor typed the alt in R6.1's form before I asked, and the spec holds it.
3. **For the main session: my scratch scripts.** The brief's file table gives me no line for new scripts, so the four I wrote stand in `S/a3/DV/`: `draw_all.mjs` (every kit drawing hashed, the proof that the form edit moved nothing), `draw_one.mjs`, `still.mjs` and `capture.cjs` (the before and after pictures). Say if you want them kept as `work/build/scripts/apply/apply3_dv_*`, and I will copy them.

## Routine calls

- D5-xxx | Maria T.'s paid hours in the month are 200 | Two hours then cost exactly one unit, a whole number like every other figure in the invented record; 160 gives 1.25 and a rounding the page would have to defend
- D5-xxx | The new row sits in a part of its own, `work` | Every chart reads the file with a `where` on `part`, so a row in `household` would join S104, S105 and S108
- D5-xxx | `labels.listed` is a boolean and the page sets the list | The list takes the page's grid and caption style and a list's tags; the board's sketch of page 13 was drawn this way
- D5-xxx | `step-tracker.js` is not edited | The form's pitch is a sixth of the width it is asked to draw, so the piece sets 86 pt by asking for 657 kit px

## Measures

## Moved exports

## Not made

| Code | Source | Where | What is wrong | Suggested fix | Why not made | Status |
|---|---|---|---|---|---|---|

## Tested

- 21:08 UTC, in scratch: S107 drawn through `kit-frame.mjs`'s `chart_still` at 641, 656.73 and 657 kit px. The kit rounds 656.73 to 657; all three stand 115 kit px with the same two no-source faults; at 657 the six steps' words start at 0, 109.5, 219, 328.5, 438 and 547.5 kit px.

## Not tested

- Everything else, so far.
