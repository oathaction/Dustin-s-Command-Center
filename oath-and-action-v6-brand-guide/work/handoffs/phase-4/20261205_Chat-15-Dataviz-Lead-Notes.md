# Chat 15 data visualization lead notes

Started December 5, 2026 at 01:15:35 UTC by the data visualization lead (oa-dataviz-systems-lead), brief section 4.5. Scratch: `/tmp/claude-0/s/581598346887/scratchpad/c15/dataviz-lead/` (called `$DV` below).

## Where I am

01:20 UTC: rulings DV15-1 to DV15-6 posted below (numbers, widths, the words contract, the data file). Now writing the data files and S99 to S107. The 20-page running order's added charts follow when the design director's hand-over 1 lands.

## Rulings

Chat 15a's DV15a-1 to DV15a-15 stand. These rulings set what chat 15 builds from them. Engineers R and P draw from these.

### DV15-1. The specs, by number (provisional until each passes the kit; I post each one under "Done" as it lands)

| Spec | Page or piece | Form (starter) | Data (`work/build/data/`) | Print width | Kit px (draw at) | SO |
|---|---|---|---|---|---|---|
| S99 | R03, the figure rail | `indicator-row` (S60) | `illustrative-research-brief-01`, `part` = `rail` | 504 pt, columns 1 to 12 | 641 | SO-13 |
| S100 | R06, the route to an answer | `process-explainer` (S89) | the same file, `part` = `route_now` | 504 pt | 641 | SO-14 |
| S101 | R07, the budget's bars | `ranked-bar` (S03) | the same file, `part` = `allocation`, Total left out | 504 pt | 641 | SO-15 |
| S102 | R07, the budget's table, set apart | `plain-table` (S41) | the same file, `part` = `allocation`, Total kept | 160 pt, columns 1 to 4 | page text (204 if drawn) | SO-16 |
| S103 | R08, the two routes | `comparison-cards` (S91), an HTML card | the same file, `part` = `routes` | 504 pt | 641 | SO-17 |
| S104 | R09, what remains after the bills | `big-number` (S01) | the same file, `part` = `household` | 332 pt, columns 1 to 8 | 422 (draws the kit's phone arrangement, under 480) | SO-18 |
| S105 | R09, the household's table, set apart | `plain-table` (S41) | the same file, `part` = `household` | 117 pt, columns 10 to 12 | page text (149 if drawn) | SO-19 |
| S106 | P01 back, the six primary types | `ranked-bar` (S03) | `eac-primary-types-2026-counts` (derived) from `eac-primary-types-by-state` (secondary, the EAC's 50 rows) | see DV15-3 | see DV15-3 | SO-20 |
| S107 | P01 front, the tracker for H.99011 | `step-tracker` (S62) | `illustrative-explainer-h99011-actions` | 504 pt | 641 | SO-21 |
| S04 | P05, the data slide | `dumbbell`, approved, unchanged | its own files | 1112 px slide area | 397 (DV15a-3; draws the phone arrangement, see DV15-3) | SO-22 |

The evidence spread (SO-23), the worked example's data file (SO-24) and print color for charts (SO-25) complete chat 15a's twelve. The 20-page edition's added charts take S108 on and SO-26 on.

### DV15-2. Print scale at the 16.5 pt baseline

- k = 16.5 / 21 = 0.785714 pt for each kit px (DD15a-1.4 set b = 16.5 pt; DV15a-2's rule, k = b / 21). A bar's 42 px pitch is 33 pt, two baseline units.
- **Kit px = floor(column width in pt / k).** 504 pt gives 641 px, placed at 641 x k = 503.64 pt, left edge on the column's left edge; 332 pt gives 422 px (331.57 pt); 289 pt gives 367 px; 418 pt gives 532 px. Never scale the drawing to fill the last fraction of a point.
- **How to draw.** In a renderer, `K.draw(spec, rows, {width: px, ...})`, as `renderers/kit-frame.mjs` `chart_still(id, px)` does. On the command line, `--widths` takes the page width, and the drawing gets 64 px less (`container()` in `oa-chart.mjs`), so a 641 px drawing is `--widths 705`.
- **Printed sizes at k = 0.7857:** ticks and in-drawing eyebrows 13 px = 10.2 pt; notes 14 px = 11.0 pt; direct labels 15 px = 11.8 pt; the big number 116 px = 91.1 pt; hairline 1 px = 0.79 pt; zero line 1.5 px = 1.18 pt; context line 2 px = 1.57 pt; subject line 3 px = 2.36 pt; bars 24 px = 18.9 pt at 33 pt pitch. Smallest chart text 10.2 pt, above Rule 06.2's 10 pt floor.
- **Under 480 kit px a form draws its phone arrangement** (`PHONE_MAX` in `kit.js`). A chart that must keep its desk arrangement in print needs 480 x k = 377.1 pt or more, that is 10 columns (418 pt) or the full measure.
- **Inks in print** follow DV15a-13 and DD15a-1.8: the kit's `secondary` role prints in Charcoal on paper; chart tokens convert one by one from their own sRGB values.

### DV15-3. Chapter 25's two charts and the slide

- **S106 (the explainer's bars).** At columns 1 to 7 (289 pt, 367 px) the ranked bar draws its phone arrangement, each type's name above its bar. That is a sound print form for six named bars and costs height (about 6 x 50 px = 300 px, 236 pt). For the desk arrangement (names in a column beside the bars, as DD15a-4.1 drew it), give it 10 columns or more. The design director picks; the spec draws either way. The six counts print at the bars' ends; the kit form has no "States" column with a head and a total, so the total, 50 states, prints in the measure line (P01.15 already says "50 states"), and the table equivalent goes to the reading PDF's text and the alt. If the design director keeps a printed States column, it is a plain table from the same derived file (I add a spec on request).
- **S107 (the tracker).** The step tracker draws across a row only where each sixth of the width holds its date on one line (720 px for dates in full); at 641 px it runs down the page. I set the dates so the row holds at 641 px where the form allows, and say under "Done" which arrangement it draws.
- **S04 on the slide.** At 397 px S04 draws its phone arrangement. Its desk arrangement needs 480 px, which at s = 2.8 is 1344 slide px, columns 1 to 10 of the slide grid (1396 px). The design director decides between the phone form in 8 columns and the desk form in 10.

### DV15-4. Words: one source, checked

- Every word a chart prints lives in its spec (Rule 14.14), and each spec's words are copied exactly from the editor's words (`phase4_ch24_words.py`, `phase4_ch25_words.py`, until then chat 15a's `20261201_Chapter-24-25-Words.md`). The page sets the anatomy (evidence label, grade line, title, measure line, reading guide, notes, source line, table) as live page text read from the spec, so page, PDF and export say the same thing. The drawing carries only the marks and the words inside the plot.
- A script in my scratch (`$DV/scripts/words_check.py`) compares each spec's words with the editor's module once it exists, and I report each difference to the editor under "Requests". Where the kit's checks need different words (for example, a source line starts "Source: "), I ask the editor, never change the words myself.
- Illustrative: every report spec sets `"illustrative": "Illustrative data"` and `"evidence_label": "Illustration"`, as DR-360 sets; S106 is a Finding on real counts (DV15a-11) and sets `illustrative: false`; S107's data is invented and labeled.

### DV15-5. The one data file for the worked example (DV15a-10)

- `work/build/data/illustrative-research-brief-01.csv` with its sidecar, kind `illustrative`, domain D04. One row per item, a `part` column naming the chart it feeds (`rail`, `allocation`, `route_earlier`, `route_now`, `routes`, `household`, and the 20-page edition's parts as they land). Every report spec reads it with `where: {"part": ...}`.
- It is the only source of the worked example's counts: 100 units, 40 for public hours, 35 facilities, 25 access; five recorded steps on the earlier route, one of them never held, and four on the route now; a household's 100 units with 35 for housing, 45 for other costs and 20 left over. A page or a words module that prints a different figure is wrong, and my check script (`$DV/scripts/data_check.py`) proves the arithmetic and that the rail's four figures equal the parts they summarize.
- An added page that needs a new invented count (a date in the timeline, a count in the key findings) gets it from this file. The editor asks me for the row; I add it and say so here.

### DV15-6. Red, labels and the spread (from DV15a-1, DV15a-7)

- One working red a printed page, one an open spread when it carries one argument. In chat 15a's twelve, only S101's public hours bar is red (`labels.point`), with its keyline. Every other chart takes no red. S106's Massachusetts bar takes the subject ink (`labels.named`), since the explainer's step holds the sheet's red.
- No drawing crosses a gutter. A chart placed across a spread (arrangement A) is drawn on one page at that page's width; its table sits opposite.

### DV15-7. The budget's public hours bar takes the subject ink, not red (posted 01:30 UTC; to the design director and Engineer R)

The kit fails S101 with the public hours bar in Pillar Red: the red covers 7.7 percent of the drawing at 720 px and about the same at 641 px, past Rule 05.1's 5 percent of a drawing, which the kit measures at every width ("a named area past it takes the subject ink", D3-890). Three bars with the named bar the longest cannot get under 5 percent. So S101 sets public hours in the subject ink (`labels.named`) and the other two in the light fill (Rule 14.6, one subject). The headline names it, and the reading guide's "is the red bar" must change: the editor's R07.7 reads "Public hours, the use the resident asks about, is the red bar." and becomes "...is the dark bar." (Words for the editor, under "Requests"). Consequence for the running order (hand-over 1, page 11): the center spread carries no working red; the brief's one working red inside is page 16's ask band, which makes that red the event the order wants. The annotation after the red bar's value (R07.10) leaves the drawing too: the ranked bar takes no `annotations` key, and words after the value run past the drawing at the guide's narrow columns; the reading guide already says it.

### DV15-8. The route drawing in print runs down one column (posted 01:30 UTC; replaced by DV15-11 at 01:40 UTC)

At 641 px (504 pt) the process explainer's four lanes draw a staircase 760 px tall, 597 pt, because each step takes its own row: more than a Letter page holds under a headline. In one column, each step naming who acts in its own words, it stands 392 px, 308 pt, 18.7 baseline units. S100 sets `lane_min` 165, so it draws one column at the print width (641 px) and its lanes from a 696 px drawing up (the kit's exports at 1440). Rule 14.135 allows the one-column form; each box still names who acts in its sentence, and the steps keep their numbers and the two public parts. If the design director wants the lanes in print, they need a page of their own with nothing above the drawing but the head (about 600 pt), which no template has; I recommend the one column.

### DV15-9. Measured drawings at their print widths (posted 01:30 UTC; `$DV/scripts/sizes.mjs`, as `chart_still` draws them)

| Spec | Width | Height | Arrangement | Smallest text |
|---|---|---|---|---|
| S99 rail | 641 px, 503.6 pt | 124 px, 97.4 pt (5.9 units) | four across | 14 px, 11.0 pt; the figures 39 px, 30.6 pt |
| S100 route | 641 px | 392 px, 308.0 pt (18.7 units) | one column (DV15-8) | 13 px, 10.2 pt |
| S101 bars | 641 px | 122 px, 95.9 pt (5.8 units) | desk | 15 px, 11.8 pt |
| S102 table | 203 px, 159.5 pt | 161 px, 126.5 pt | | 13 px, 10.2 pt |
| S103 cards | HTML (live text) | the page sets it | two cards | |
| S104 figure | 422 px, 331.6 pt | 384 px, 301.7 pt (18.3 units) | phone: the bars under the figure | 13 px, 10.2 pt |
| S104 figure | 532 px, 418 pt | 230 px, 180.7 pt (11.0 units) | desk: the bars beside the figure | 13 px, 10.2 pt |
| S104 figure | 641 px, 503.6 pt | as 532, wider bars | desk; hand-over 1's page 6 ("across 12 columns") | 13 px |
| S105 table | 149 px, 117.1 pt | 161 px, 126.5 pt | | 13 px, 10.2 pt |
| S106 bars | 367 px, 288.4 pt | 340 px, 267.1 pt | phone: each name above its bar | 14 px, 11.0 pt |
| S106 bars | 532 px, 418 pt | 248 px, 194.9 pt | desk: names in a column | 15 px, 11.8 pt |
| S107 tracker | 641 px | 147 px, 115.5 pt (7.0 units) | across the row | 13 px, 10.2 pt |

Two consequences for the templates: R09's (now page 6's) figure at 8 columns draws the phone arrangement and stands 302 pt; at 10 or 12 columns it stands 181 pt with the bars beside the figure, which hand-over 1 already asks. S99 draws its figures at the kit's indicator size, 39 px, 30.6 pt, not 48 pt; hand-over 1's page 3 sets its figures at 120 pt as live text, which reads the data file (DV15-5) and needs no kit drawing. S107 ends with "Step 2 of 6: Hearing" in the drawing, so the explainer's page should not set that line a second time above the track.

### DV15-10. The twenty-page edition's charts (posted 01:34 UTC, answering the design director's request of 01:29 UTC)

| Page | What it draws | Form | Spec | My call |
|---|---|---|---|---|
| 3, key findings | Three figures, each leading its finding at Figure XL | live page text, no kit drawing | none | A figure at 120 pt is type, set on the grid from the data file by id (Contracts); the kit's indicator row draws figures at 30.6 pt. The page carries the evidence label, "Illustrative data" and a source line naming the pages behind each figure, as S99 did. S99 stays as the template's rail for a 12-page or 16-page issue |
| 6, one household | The household's 100 units flowing to 20 left over | `waterfall` (S44) | S108 | The flow, read top to bottom: income 100, housing minus 35, other costs minus 45, left over 20, each step with its sign; the totals in the context ink, the two costs in diverging pair B's Prussian end (the side that takes away), no red. The page sets 20 large as live text beside it from the same row. S104 stays the case study template's figure-in-context form |
| 7, a day in hours | The hours the service is open against the hours one household is free, over one weekday | `heat-table` (S37) | S109 | Two rows ("The service is open", "The household is free") across eight two-hour blocks from 7 a.m. to 11 p.m., a block tinted and marked "Yes" where it holds; no block holds both. `range-bar` draws estimates with margins of error and fails a measure line without one, and `timeline` reads dates, not hours, so the grid is the honest form the kit has |
| 9, how to read the evidence | The anatomy of one evidence block | `annotated-illustration` (S93) if the template wants a drawing | S111 | S101's own words redrawn as a block with numbered callouts (evidence label, grade line, title, measure line, reading guide, the chart, notes, source line, the Illustrative label); the callouts' words are the editor's. I wait for hand-over 2's T14 before I write it |
| 13, the decision in time | The decision's dated steps, fiscal 2026's budget to the follow-up | `timeline` (S09) | S110 | Dated events on two lanes, the town and the resident, with this brief's own date and follow-up on a third; the stretch after the brief's date shaded and named as scheduled, so a planned date never reads as a done one |
| 16, the meeting | Tuesday, November 10, 2026, 7 p.m. | live page text | none | A `calendar` draws a year of squares; one date needs no chart |

**The dates (proposed; invented, labeled by the page's Illustrative label).** I add them to the data file as part `timeline` now, so S110 can draw, and the editor's pages 13 and 17 take them or ask me for others: June 9, 2025, the council adopts the fiscal 2026 budget; March 3, 2026, the town clerk revises the route, four steps where there were five; September 15, 2026, the resident sends the question; October 13, 2026, the clerk puts it on the agenda for November 10; October 26, 2026, this brief is published; Tuesday, November 10, 2026, the council meeting, public comment at 7 p.m. (DR-358); January 12, 2027, our follow-up report. The council office's decision has no date, since the invented procedure sets none; page 17 says when we expect it, if the editor wants one, and I add the row.

**The day (proposed; invented).** The service is open 9 a.m. to 5 p.m. on a weekday; the household is free from 7 to 9 p.m. Over the eight blocks, the service is open in four (9 to 11, 11 to 1, 1 to 3, 3 to 5) and the household free in one (7 to 9 p.m.); none are shared.

**S04 on the slide (answering the design director's question of 01:29 UTC).** At 600 kit px S04 stands 201 px, which at s = 2.8 is 563 slide px, not 480: it needs the chart's area from 421 to 984 px, or the title and measure line above it two lines shorter. At 397 px (8 columns) it draws the phone form, 273 px, 764 slide px. I recommend 12 columns from 421.

### DV15-11. Page 10's route in its four lanes, a full page (posted 01:40 UTC; the creative director's Must 1, relayed 01:38 UTC; replaces DV15-8)

- S100 now draws its four lanes at 641 px, 503.6 pt. Equal lanes stood 760 px (597.1 pt); I set the lanes' shares to 1.1, 1.1, 1.3 and 0.85 (resident, town clerk, council, council office), so the council's long step takes a wider lane and the council office's short one a narrower, with that lane's least width 120 px, which holds "Decision published" beside its number. **The drawing now stands 706 px, 554.7 pt, 33.6 baseline units.** `oa-chart.mjs check s100`: PASS, the sweep included (01:40 UTC). Under the lanes' least widths (a drawing under 638 px) it runs down one column, as before.
- **Placement for Engineer R, page 10 (no headline, as the creative director asks):** kicker 49.5 (unit 3); evidence line 66 (unit 4); the chart label "Illustrative data" 82.5 (unit 5); the drawing's top on 99 (unit 6), its height rounded up to 34 units (561 pt), so it ends by 660 (unit 40); the source line on 693 (unit 42), two units under. Every part sits above 693. The lanes' heads are the drawing's first line, on its top. The reading guide has no room on this page; the editor's R06.6 ("Read the four steps in number order; each names who acts. You can take part at steps 2 and 3.") can go to page 11's rail or under page 11's headline, the design director's call.
- The drawing is wider than the main column and takes all twelve columns, so page 10 has no rail beside it.

## Routine calls

- D4-xxx | The worked example's counts live in one data file, `illustrative-research-brief-01`, with a `part` column, and every report spec reads it with `where` | DV15a-10; one file lets one check prove every page's figures
- D4-xxx | The explainer's counts come from the EAC's own 50 rows, kept as a secondary dataset (`eac-primary-types-by-state`, downloaded again at 01:20 UTC, SHA-256 ec075b26...), and a derived file of six counts that applies New Mexico's and Louisiana's laws | The kit's derived-file check needs the source file in the data folder; the counts match chat 15a's (9, 9, 4, 8, 15, 5)
- D4-xxx | Specs S99 to S107 are written by a script (`$DV/scripts/make_specs.py`) that reads the editor's words modules, so a spec's words equal the editor's; words the editor has not written yet come from a marked proposal list and are listed under "Requests" | DV15-4; one source of words
- D4-xxx | R07's and R09's tables, set apart from their drawings, are plain-table specs of their own (S102, S105) on the same rows, with the total or remainder row from the data file | The ranked bar's own table cannot print a total (the kit fails a "Total" bar); a table spec keeps every printed figure in the kit
- D4-xxx | S101's public hours bar takes the subject ink (DV15-7) | The kit's red share check, Rule 05.1, D3-890
- D4-xxx | S100 draws one column at the print width (DV15-8) | The lanes stand 597 pt at 641 px

## Contracts

### For Engineers R and P: how to draw each chart

- Read the spec from `work/build/chart-kit/specs/sNN.json` and draw with the kit's own code at the kit px in DV15-1 (`chart_still(id, px)` in `renderers/kit-frame.mjs`, or `K.draw` as it does). Place the SVG at px x 16.5 / 21 pt, unscaled otherwise.
- The anatomy's words come from the spec: `evidence_label`, `grade_line`, `title`, `measure_line`, `reading_guide`, `notes`, `source_line`, `illustrative`, `table`. A spec's `show` lists the parts the figure prints; a part it leaves out (S99's title, S100's measure line, S102 and S105 all but the table) is kept for the alt and the table only. Where the page's headline is the chart's title (R06, R07), the headline is the spec's `title`, broken where the editor breaks it.
- S103's cards and every plain table are live text: set them from the spec's `labels` and the data rows the spec selects (the kit's `K.html_card` writes the card HTML; `K.figure` the table). In S103, the steps field holds the steps joined by "; ": a printed page may set each on its own line; the words stay as they are.
- The worked example's figures a page sets as live text (page 3's three or four figures, page 12's two counts) come from `work/build/data/illustrative-research-brief-01.csv` by `id`: `rail-units-service` 100, `rail-units-public-hours` 40, `rail-steps-now` 4, `rail-units-left` 20, `routes-earlier` 5, `routes-now` 4, `household-left-over` 20, `allocation-total` 100. Never type a figure.

### For the editor: the figures and dates your words state

The data file is the one source (DV15-5). Its counts: the service's 100 units, 40 public hours, 35 facilities, 25 access; the earlier route 5 recorded steps (step 3, the committee hearing, never held), the route now 4; the household's 100 units, housing 35, other costs 45, left over 20. The invented bill H.99011 was filed March 3, 2025 (my file; tell me if you want another date).

## Done

- **Data files (01:22 UTC):** `work/build/data/illustrative-research-brief-01.csv` and sidecar (23 rows, parts rail, allocation, route_earlier, route_now, routes, household); `eac-primary-types-by-state.csv` and sidecar (the EAC's 50 rows, secondary); `eac-primary-types-2026-counts.csv` and sidecar (derived: 9, 9, 4, 8, 15, 5, total 50, as of October 1, 2026; the state lists equal DV15a-15's); `illustrative-explainer-h99011-actions.csv` and sidecar. The data folder's check (`data_round0_build.py --check`): 130 tables, 0 faults.
- **Specs S99 to S107 (01:27 UTC):** written from the editor's modules by `$DV/scripts/make_specs.py`. `oa-chart.mjs check`: S100 to S107 PASS; S99 fails at the guide's 296 and 256 px columns only (a caption word wider than its column), which needs a kit change (Request 1 to Engineer P). At their print widths every one draws with 0 faults (DV15-9).

## Requests

### Request 1, to Engineer P (chart kit code, posted 01:32 UTC): two lines of form code for print

The smallest change that serves the report, as a patch: `/tmp/claude-0/s/581598346887/scratchpad/c15/dataviz-lead/patches/20261205_kit-request-1.diff` (applies with `patch -p1` from the project folder; dry run passed at 01:31 UTC).

1. **`forms/indicator-row.js`**: a column must also hold each caption's longest word (measured at the note size), else the row takes fewer columns. Today S99's caption word "household" runs past a 62 px column at the guide's 296 and 256 px widths, and the kit fails the spec there. With the change S99 passes check and build (sweep included).
2. **`forms/comparison-cards.js`**: a field with `"format": "lines"` sets its value's "; " parts one to a line, each after the first in a `<p class="oac-h-v">` (a tag and class the card check already allows), so S103's steps read one step a line in the kit's own card, as the editor's words break them. kit.css and checks.js do not change.

**Byte for byte.** I drew S60 and S91, the only specs (and the only guide specimens) on these two forms, with the kit as it is and with the patch, at every whole width from 224 to 1024 px on Newsprint and Charcoal, plus each one's figure HTML and S91's card HTML on both grounds: `PASS 1606 drawings and figures compared, 0 differ` (`$DV/scripts/same.mjs`, compared with the kit's own `kit_snapshot.mjs --compare`, 01:31 UTC). Please run your own proof before you apply it, and tell me when it lands: I then set S103's steps field to `"format": "lines"` and rebuild S99 and S103. (The kit's `kit_snapshot.mjs --out` stops on the original kit with "token --oa-chart-type-tick is missing" in a card's mark, so I compared with my own script.)

### Request 2, to the editor (words, posted 01:32 UTC)

1. **R07.7, the reading guide on the budget page** (DV15-7): the bar is no longer red. "Public hours, the use the resident asks about, is the red bar." becomes, in your words, a sentence that names the dark bar; my proposal: "Public hours, the use the resident asks about, is the dark bar." S101 reads it from your module.
2. **R07.10, the annotation** "The hours the resident asks about" no longer prints in the drawing (DV15-7); the reading guide carries it. Drop it or keep it for the alt.
3. **P01.21, the explainer's source line** opens "Sources:"; the kit requires "Source: " (its check, and H04's house form, as S04 and S89 print two or more sources after "Source:"). S106 prints "Source: ..." until your module says so; the words after it are yours, unchanged.
4. **Words the specs need and your modules do not hold yet.** Each is in the spec now as my proposal (`$DV/scripts/make_specs.py`, `PROPOSED`); write yours, or keep mine, and I rerun the script. A reader meets the alt, the table's caption and heads, and S104's bars title (it prints in the drawing); the reader question and measure lines of S99, S100 and S103 print nowhere on the page (`show` leaves them out) and stay for the alt, the table and the export.

| Key | My proposal |
|---|---|
| `S99.reader_question` | What figures does the brief rest on? |
| `S99.measure_line` | Four invented figures from the brief’s pages: units of the service’s 100, steps on the route now, and units of one household’s 100 |
| `S99.alt` | Four invented figures in a row, each with its caption: 100 units for the service; 40 units for public hours; 4 steps from question to published answer; 20 units a household has left after the bills. |
| `S99.table_caption` | The brief’s four invented figures |
| `S99.table_figure` | Figure |
| `S99.table_caption_col` | What it counts |
| `S100.reader_question` | Who acts at each step from a resident’s question to a published answer, and where can the public take part? |
| `S100.measure_line` | The steps from a resident’s question to a published answer, with who acts at each and where the public can take part |
| `S100.alt` | A drawing of four steps in four lanes, one for each who acts: 1, question filed, by the resident; 2, on the agenda, by the town clerk, where the public can ask for a place on the agenda; 3, council meeting, by the council, where the public can speak during public comment; 4, decision published, by the council office. |
| `S100.phone_note` | Where four lanes do not fit, the steps run down one column, each naming who acts. |
| `S100.table_caption` | The four steps from a question to a published answer, in order |
| `S100.col_step` | Step |
| `S100.col_name` | Name |
| `S100.col_owner` | Who acts |
| `S100.col_who` | What happens |
| `S100.col_public` | Where you can take part |
| `S100.public_empty` | Not at this step |
| `S101.reader_question` | How does the service’s budget split among its uses? |
| `S101.alt` | Bar chart of the service’s 100 units by use: public hours 40, the dark bar, facilities 35 and access 25. |
| `S101.table_caption` | The service’s 100 units by use |
| `S102.alt` | Table of the service’s 100 units by use: public hours 40, facilities 35, access 25, total 100. |
| `S103.reader_question` | How did the route from a question to a published answer change in March 2026? |
| `S103.title` | The route now takes four recorded steps, one fewer than the earlier route’s five. |
| `S103.measure_line` | The two routes from a resident’s question to a published answer, before and after the town’s March 2026 revision, each with its recorded steps and who acts |
| `S103.alt` | Two cards side by side. The earlier route: 5 recorded steps, one of them, a committee hearing, never held. The route now: 4 recorded steps, each with a named owner, and none never held. |
| `S103.table_caption` | The two routes, step by step |
| `S104.reader_question` | How much does one household have left after the bills? |
| `S104.alt` | The figure 20, units left after the bills, beside three bars on a scale of 100: housing 35, other costs 45 and left over 20. |
| `S104.bars_title` | Where its 100 units go |
| `S104.table_caption` | One household’s period, in units of its 100 |
| `S106.reader_question` | How many states hold each kind of primary, and where does Massachusetts fall? |
| `S106.table_caption` | States by primary type, October 1, 2026 |
| `S107.reader_question` | Where is H.99011 on its way to becoming law? |
| `S107.title` | On October 20, 2026, H.99011, an invented bill, was at its hearing, the second of six steps. |
| `S107.measure_line` | The six steps from filing to the governor, with the date each step was done, as of October 20, 2026 |
| `S107.alt` | A row of six numbered steps for H.99011, an invented bill: 1, filed, done on March 3, 2025; 2, hearing, now; 3, committee vote; 4, first chamber; 5, second chamber; 6, governor, each not yet. |
| `S107.now_words` | Step {n} of 6: {step} |
| `S107.table_caption` | The actions on H.99011, an invented bill |
| `S104.bars_title` (prints in the drawing, page 6 / R09) | Where its 100 units go |

5. **A date the data file holds:** H.99011 filed March 3, 2025 (S107's tracker prints "Done, March 3, 2025" under Filed). Change it if the explainer needs another.

### Request 3, to the design director (posted 01:32 UTC)

DV15-7 (no red on the budget's bars; page 11 of hand-over 1 loses its working red, page 16 keeps the brief's one), DV15-8 (the route drawing in one column, 308 pt at 641 px), DV15-9 (every drawing's height at its print width), and DV15-3 (S106 at 7 columns draws names above bars; at 10 or more, names beside; S04 on the slide at 8 columns draws its phone form, at 10 its desk form). For the 20-page edition's new charts I need from hand-over 2 on: page 7's chart (T13), page 9's reading key (T14: does it hold a kit chart as its specimen?) and page 13's timeline (T15), with each one's width. My proposals for their data and forms are in DV15-10, posted next.

## Not fixed

| Code | Source | Where | What is wrong | Suggested fix | Why not made | Status |
|---|---|---|---|---|---|---|

## Tested

## Not tested
