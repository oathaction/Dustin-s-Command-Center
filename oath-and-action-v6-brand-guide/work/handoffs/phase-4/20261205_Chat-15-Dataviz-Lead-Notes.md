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

### DV15-8. The route drawing in print runs down one column (posted 01:30 UTC)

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

## Not fixed

| Code | Source | Where | What is wrong | Suggested fix | Why not made | Status |
|---|---|---|---|---|---|---|

## Tested

## Not tested
