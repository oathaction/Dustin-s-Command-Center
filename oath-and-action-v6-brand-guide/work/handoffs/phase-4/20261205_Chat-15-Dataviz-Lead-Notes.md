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

## Routine calls

## Contracts

## Done

## Requests

## Not fixed

| Code | Source | Where | What is wrong | Suggested fix | Why not made | Status |
|---|---|---|---|---|---|---|

## Tested

## Not tested
