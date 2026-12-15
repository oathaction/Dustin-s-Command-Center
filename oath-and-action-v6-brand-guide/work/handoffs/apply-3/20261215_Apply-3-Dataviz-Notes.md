# Apply 3: data visualization notes

Oath & Action Brand Guide, Edition 06. December 15, 2026. Written by DV, the data visualization lead, for Engineer P, the editor, the design director, the research lead, the accessibility lead and the main session. Started 21:04 UTC.

DV holds `work/build/chart-kit/specs/s100.json`, `s106.json` and `s110.json`, the timeline form's `listed` key, the brief's data file with its sidecar, and the three scripts `ch24_25_chart_data.py`, `ch24_25_chart_data_check.py` and `ch24_25_chart_specs.py`. The three specs are written by `ch24_25_chart_specs.py` from the editor's words modules, so a chart's words change in the editor's module first and reach the spec when I run the generator.

## Status

- 21:09 UTC: notes started. Rulings and Contracts below are final enough to build from. Each says where a later line could move it.
- **`timeline.js`: done, 21:17 UTC.** This is the chart kit's only form edit in this chat; `step-tracker.js` is not edited (Ruling 3). Engineers P and V can plan their run orders after it. With `listed` absent the form draws the same bytes as before: 3,240 drawings of the kit's 108 specs, hashed before and after, are identical.
- 21:15 UTC: `work/build/data/illustrative-research-brief-01.csv` holds the new row, `work-paid-hours`, value 200. The data check passes, 44 of 44.
- 21:16 UTC: `s106.json` and its sidecar `eac-primary-types-2026-counts.meta.json` rewritten by their generators, one line each: the chart's source line now ends at the Massachusetts statute, as the editor's module has held it since chat 15b (Request 1). The explainer's back prints its source lines from the words module, so no export should move; the export compare at my close says whether one did.
- S110's spec does not set `listed` yet. It follows with the editor's six list lines and event 3. Until then S110 draws as it did, so page 13 builds as today.
- Waiting on: the editor's six list lines, event 3 and S106's guide; the design director's spec for page 10 (`row_gap`) and page 13; the research lead's F2 and F4.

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

Why 200 and not the reviewer's example of 160:

1. The cost comes out whole. At 160 hours two hours cost 1.25 units, and the page would print "about one" for a figure a quarter larger. At 200 the sentence states the figure the file holds, with no rounding to defend. Every other figure in the invented record is a whole number chosen the same way (100, 40, 35, 25, 45, 20, 3).
2. The file's `value` column is an integer. The cost is derived and is never stored, and it still agrees with the column's type.
3. It agrees with the brief's inside. Page 3 says the service is open "while Maria T. is at work", and the day's rows hold her free in one block alone, 7 to 9 p.m. A home health aide paid for 200 hours in a month works about 46 hours a week, which fits a weekday that leaves her free only after 7 p.m. Nothing in the file or the words states her weekly hours, and this row does not either.

What the row adds to the invented record, said plainly: her pay is by the hour, and it is her household's whole income of 100 units. Without both, two hours off would not cost one unit. The row's name says both, and the sidecar's qualification repeats them.

For the editor (the words are yours; these are the facts they must agree with): the sentence may say that two hours cost her **one** of the 20 units, with no "about". If the base prints anywhere, it is "200 hours a month". For the research lead's F2: the three lines of arithmetic above are the whole of it.

### Ruling 2. The `listed` key: the drawing keeps the axis and the numbered discs, and the page sets the list (FE8-04, FE5-15)

Name: `labels.listed`. Shape: a boolean. `"listed": true` on a timeline spec means the events' words are set as a list by the page that places the drawing.

With `listed` true the wide drawing holds, for each lane: the lane's line, a numbered disc at each event (its number is its place in date order within the lane, from 1), the axis baseline, the year labels, and a short tick on the axis at each January 1 the axis names. It draws no event label and no leader. The phone drawing is unchanged, since it is already a dated list. With `listed` absent or false the form draws exactly what it draws today, byte for byte, which I prove for S09, S62 and S107 (no change expected in any: S107 is on another form) and for S110 with the key taken out.

The list is set by the page and not inside the drawing for three reasons: the list then sits on the page's own baseline grid in the page's caption style, as FE8-04 specifies (10/13.75 pt); a reading PDF and the report reader can tag it as a list, where words inside the drawing reach a screen reader only through the picture's alt; and the page can set it across its eight text columns, which the drawing does not know.

A spec that sets `listed` must be placed by a page that prints the list. S110 is placed by page 13 alone.

### Ruling 3. The tracker's pitch is set from the piece; `step-tracker.js` is not edited (FE8-15)

The step tracker gives each of its six steps one sixth of the drawing's width, with each step's words flush left at its sixth's left edge. Today page 1 of the explainer draws S107 at 641 kit px, which prints 503.6 pt wide and gives a pitch of 83.9 pt. A pitch of 86 pt is a drawing 516 pt wide. The piece asks the kit for that width, so no form change is needed.

Measured in scratch at 21:08 UTC (`chart_still('s107', 657)`): the kit rounds a width to a whole pixel, 657 kit px draws with the same faults as 641 (the two no-source lines the piece already filters), the same height of 115 kit px, and the same line breaks in the step names.

See Contract 4 for the two ways Engineer P can set it and which I sign.

### Ruling 4. S100's `labels.row_gap`

It moves only if the design director's spec for page 10 asks for it. The key takes any whole number of kit px. I test the drawing at the value the spec names before the generator writes it, and I report the height at 641 kit px here.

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

The words in `short` are the editor's six list lines. I type them into `ch24_25_chart_data.py` when the editor's notes give them, with event 3 in the editor's words, and the data check holds the long sentences (`name`) equal to the words module's `events`.

The drawing's size with `listed`: I report the measured height at 641 kit px under Status when the form is in. The sketch's drawing stood 50 kit px, 39.3 pt.

The picture's alt stays `d.spec.alt` unless the page sets `chart_alt`. With the words in the list, the alt can describe the axis and its six numbered discs alone; that is the editor's line and the accessibility lead's ruling, and I ask for it under Requests.

### Contract 3. S106's reading guide (FE11-18)

The guide is `PIECES['P01']['back']['reading_guide']` in `phase4_ch25_words.py`, the editor's file. When the editor types it, I run the generator, which writes it into `s106.json` word for word, and I check both counts against the derived data file (open 15; closed 9 and partially closed 9, 18 between them) and against the research lead's F4 before I sign.

### Contract 4. The explainer's tracker on the grid (FE8-15)

In `print-piece.mjs`, the front draws `kit_chart(spec.chart_front, 641, faults)` and places it at 54 pt. Two ways to set the pitch, both from the piece:

| Way | Call | Stops start at (pt) | Miss at stops 3 and 5 |
|---|---|---|---|
| A, which I prefer | Draw at 657 kit px and place it 516 pt wide (the scale is 516 ÷ 657 pt a kit px in place of 16.5 ÷ 21, for this drawing alone) | 54, 140, 226, 312, 398, 484 | 0 |
| B | Draw at 657 kit px and place it at the kit's print scale, 16.5 ÷ 21 | 54, 140.04, 226.07, 312.11, 398.14, 484.18 | 0.07 and 0.14 pt |

I sign either. Way A puts the kit's 13 px type at 10.210 pt in place of 10.214 pt, which no proof shows. In both, the drawing's box runs to 570 pt, 12 pt past the right margin at 558 pt; its ink does not, since the sixth step's widest word, "Governor", ends near 536 pt. If the piece's checks read the box and not the ink, say so under Requests and I will look again. The drawing's height stays 115 kit px.

## Words for

None of mine. The editor writes every word a chart prints.

## Requests

1. **For the main session: S106's spec and its sidecar held a source line the generators no longer write.** Before any change of mine, I ran both generators in a scratch copy to prove they reproduce today's files. Every file came back the same but two: `work/build/chart-kit/specs/s106.json` (`source_line`) and `work/build/data/eac-primary-types-2026-counts.meta.json` (`printed_source_line`). Both ended with a sentence the editor moved out of the back's source line in chat 15b, into `back.front_source_line`:
   - On disk until 21:16 UTC, after "Massachusetts’s rule is M.G.L. c. 53, §§ 37 and 38.": "Secretary of the Commonwealth of Massachusetts, election statistics, Question 3, state election of November 3, 2026, Massachusetts. Retrieved December 5, 2026. Yes 1,036,345, no 1,613,458; the shares leave out blank ballots."
   - As the generators write it from the editor's module: the line ends at "Massachusetts’s rule is M.G.L. c. 53, §§ 37 and 38."
   What I did: my data row needs `ch24_25_chart_data.py` to run, and that script writes the sidecar, so the sidecar took the generator's line at 21:15 UTC. The kit then failed S106 ("the source line differs from ... printed_source_line"), which would have stopped Engineer P's build of the explainer, so I ran `ch24_25_chart_specs.py` at 21:16 UTC and the spec took the same line. The kit passes S106 again. Question 3 is not S106's data, so the shorter line is the right one for the chart, and the explainer's back prints its two source lines from the words module, where the Question 3 record keeps its own line. This is a change no finding names. If you want the old line kept, the place to keep it is a line in the editor's module, and I will run the generators again.
2. **For the editor, with the accessibility lead's R6.1: S110's alt.** With `listed`, the drawing holds the axis and six numbered discs, and the list under it carries the events. R6.1 gives the alt's form: it names the chart and says "Six events, numbered on the axis and listed in order under it." The alt is `CHARTS['S110']['alt']` in `phase4_ch24_words.py`; my generator carries it into `s110.json`, and the page reads `d.spec.alt` unless it sets `chart_alt`.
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
