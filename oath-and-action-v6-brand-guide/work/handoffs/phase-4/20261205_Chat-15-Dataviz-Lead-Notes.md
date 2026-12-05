# Chat 15 data visualization lead notes

Started December 5, 2026 at 01:15:35 UTC by the data visualization lead (oa-dataviz-systems-lead), brief section 4.5. Scratch: `/tmp/claude-0/s/581598346887/scratchpad/c15/dataviz-lead/` (called `$DV` below).

## Where I am

- 01:20 UTC: rulings DV15-1 to DV15-6 posted (numbers, widths, the words contract, the data file).
- 02:44 UTC: round 5 of the sign-offs: SO-14, SO-15, SO-17, SO-26, SO-28 and SO-29 signed; SO-27's drawing signed with one phrase for the editor; SO-20 and SO-21 wait on the explainer's next build (15-DV-6). All twelve specs PASS; data check 41 of 41. Handing back.
- 02:38 UTC: Request 1b landed; S109 (71.5 pt at 641) and S110 (one axis, 246.7 pt) in their final forms, all twelve specs PASS. Waiting on the report pages and the explainer to rebuild for SO-14, SO-17, SO-20, SO-21 and SO-26 to SO-29.
- 02:34 UTC: Chart fits: done (S100 742 px, S108 130.4 pt, S101's specimen at 480 px, S103 needs the page to start its cards on 495; S106's source line is the editor's 717-character line, PASS). Request 1b's items 3 and 4 still open.
- 02:23 UTC: Request 1 landed (Engineer P, 02:12); S103 sets one step a line; SO-13 and SO-18 signed on the kit's check. Request 1b's items 3 and 4 (S109's counts, S110's one axis) still open. Waiting on pages 3, 6, 7, 10, 12, 13, the explainer and the data slide to rebuild.
- 02:12 UTC: the creative director's first-look charts posted (DV15-16): S108 and S109 and S100 landed, S110's one axis waits on Request 1b; S106 and S107 dated December 1 (DV15-17). S100's equal lanes need the source line on 709.5 (DD15-4 reopened).
- 02:00 UTC: round 2 of the sign-offs on the 01:56 build: SO-14, SO-15, SO-16, SO-19 and SO-23 signed; SO-17, SO-26 to SO-29 wait on Request 4. Request 1 not yet applied.
- 01:46 UTC: S99 to S110 written from the editor's `chart_words()` (11 PASS; S99 waits on Request 1); the data file holds the twenty-page edition's day, dates and counts as the editor took them (ED15-R1); DV15-11 (page 10 in four lanes, a full page) and DV15-12 (the added charts) posted. Next: sign-offs from SO-13 as pages land, print color (DV15a-13), Request 1's landing.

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

### DV15-9. Measured drawings at their print widths (posted 01:30 UTC; `$DV/scripts/sizes.mjs`, as `chart_still` draws them; S100, S107 and the added charts' figures are superseded by DV15-11, DV15-13 and DV15-14)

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

### DV15-11a. DD15-4 answered: S100 already fits page 10 (posted 02:03 UTC; addendum 7.2; superseded at 02:12 UTC by DV15-16, where the equal lanes the creative director asks for stand 762 px)

DD15-4's 760 px is the equal-lanes drawing of 01:30 UTC. Since 01:40 UTC S100 draws its lanes at shares 1.1, 1.1, 1.3 and 0.85 (DV15-11), and measured again at 02:02 UTC it stands **706 px, 554.7 pt at 641 px wide, 50 px under the 756 px (594 pt) the full-page form holds from 82.5 to 676.5**. No trim is needed; the source line stays on 693. Engineer R's 01:56 UTC page 10 already draws this version (SO-14, signed), so nothing needs rebuilding for it. `oa-chart.mjs check s100`: PASS (01:59 UTC).

### DV15-12. The twenty-page edition's charts, as built (posted 01:46 UTC)

The editor took DV15-10's day and dates at 01:40 UTC (ED15-R1) with one change: the council adopts the fiscal 2026 budget on Tuesday, December 9, 2025 (fiscal 2026 runs January to December 2026). The data file holds them, and every spec's words come from the editor's `chart_words(id)` (`phase4_ch24_words.py`, `CHARTS`), with seven words still my proposals (Request 2).

| Spec | Page | Form | Data (`part`) | At 641 px (503.6 pt) | Notes |
|---|---|---|---|---|---|
| S108 | 6, one household | `waterfall` | `household` (signed `change`, `kind`) | 177 px, 139.1 pt (8.4 units) | Income 100 and left over 20 as totals in the context ink; housing −35 and other costs −45 in diverging pair B's Prussian end; no red. At 422 px (8 columns) 255 px, 200.4 pt, names over bars. The page sets 20 as type from `household-left-over` |
| S109 | 7, a day in hours | `heat-table` | `day` (and `day_week`: 40 hours a week, 0 shared) | 146 px, 114.7 pt (7.0 units) | Two rows, eight two-hour blocks from 7 a.m. to 11 p.m., a block marked "Yes" where its row holds; the service's four blocks and the household's one never meet. 40 hours a week = the 40 units (the creative director's note 9). At 422 px, 194 px, 152.4 pt |
| S110 | 13, the decision in time | `implementation-timeline` | `timeline` | 612 px, 480.9 pt (29.1 units) | Seven dated steps, each its date and who acts in bold over its words, a dot on a true time scale from December 2025 to February 2027; this brief's date (October 26, 2026) a dashed line down every row, named at the top. It is tall because each step prints the editor's full sentence; with the sentences on the page beside a shorter drawing it would halve, the design director's call |
| page 3 | key findings | type, no kit drawing | `day-shared-hours` 0, `allocation-public-hours` 40, `meeting-speaker-minutes` 3 | | The editor's three figures read from these rows (data_check) |
| page 12 | the two counts | type | `routes-earlier` 5, `routes-now` 4 | | Figure XXL, from the rows |
| page 16 | the date | type | | | No chart (DV15-10) |

S104 (the figure in context) and S99 (the four-figure rail) stay as the template's forms for shorter issues; no page of the twenty-page edition places them. S105 sets page 6's table (income, housing, other costs, left over under a hairline). The page's day table (blocks down, "Yes" or "No" across, "Blocks 4 and 1" as its total) is the editor's, checked against the data rows; S109's own table, for the alt and the export, lists the marked blocks.

### DV15-18. Request 1b landed: S109 and S110 in their final forms (posted 02:38 UTC; to Engineer R and the design director)

Engineer P applied the unit-chart and timeline parts of Request 1b (the kit's forms now equal my patch, `diff`, 02:37 UTC). `make_specs.py` now writes the patched specs by default. `oa-chart.mjs check` on all twelve, S99 to S110: PASS (02:37 UTC); `build s109 s110` with the sweep and the browser checks: PASS (02:37 UTC).

- **S109, page 7:** one clock, one square an hour, the service's eight hours in the subject ink and Maria T.'s two in the light fill (the editor's row words), no count row. **641 px: 91 px, 71.5 pt; 422 px: 146 px, 114.7 pt.** The clock's words thin where they would touch ("1 p.m." and "7 p.m." drop at 641 px); the alt, the table and the measure line give every hour.
- **S110, page 13:** one axis from November 2025 to January 2027, the six dated events labeled, each on a leader to its dot. **641 px: 314 px, 246.7 pt**, inside hand-over 4's 264 pt from 280.5 (it ends by 527.2). The six-track drawing is retired.

### Chart fits: done, 02:34 UTC (the main session's relays of 02:32 and 02:34 UTC; Engineer R's ER15-3; S106's source line at 02:34 UTC)

Measured with `$DV/scripts/sizes.mjs` (as `chart_still` draws) and `oa-chart.mjs check` (sweep included): S100, S101, S103 and S108 PASS (02:34 UTC). No word changes and nothing under a floor (smallest chart text 13 kit px, 10.2 pt).

| Chart, page | Was | Now | How |
|---|---|---|---|
| S100, page 10 (slot 756 kit px, 594 pt) | 762 px, 598.7 pt | **742 px, 583.0 pt** | The town clerk's lane 2 percent wider (157 px against 154; the lanes and boxes equal to within 3 px), so box 2 takes one line fewer. From 82.5 it ends by 665.5; the source line keeps 693 |
| S108, page 6 (8 columns, 422 kit px; slot 148.5 pt) | 224 px, 176.0 pt | **166 px, 130.4 pt** | Three bars, the parts of the 100: housing 35, other costs 45, left over 20 in the subject ink. Income, the whole, prints in the measure line, the title and the rail's table (S105), so the drawing need not repeat it. From 528 it ends by 658.4 |
| S101, page 9's specimen (slot 115.5 pt from 429) | 166 px, 130.4 pt at 422 px | **122 px, 95.9 pt at 480 px** | At 422 px the ranked bar draws its phone arrangement (each name over its bar); at 480 px or more it draws page 11's own arrangement. **Engineer R: draw the specimen at 480 kit px, 377.1 pt wide** (the 9-column field plus 2.1 pt of the 55 pt air beside it), and it ends by 524.9 and matches page 11. The spec does not change |
| S103, page 12 | past 693 | **one field since 01:58 UTC, one step a line since 02:22 UTC: each card 232 kit px, 182.3 pt at 641 px** (the kit's own card, measured in Chromium) | That is the card's name, one field label and five or six lines at the kit's sizes; the spec has no smaller form left. From 528 it ends at 710.3, past 693. **Design director and Engineer R (R-g):** start the cards on 495 (the notes under the counts on the counts' foot line, 478.5), and they end by 677.3 with the source on 693; or set the card names once (the cards print their own names, so the H4 names above the counts can go, and the counts and notes move up a unit). Either fits without a word changed |

**S106's source line (02:34 UTC):** the derived file's printed line is now the editor's cut P01 line, 717 characters, word for word (`make_data.py` reads it from `phase4_ch25_words.py`), and S106 copies it from the sidecar; it keeps all three publishers (the U.S. Election Assistance Commission, a secondary source; the New Mexico Legislature; the Louisiana Legislature), each record (Primary Types and Laws by State; Senate Bill 16 (2025), Laws 2025, chapter 54; Act 1 of the 2024 First Extraordinary Session as the Secretary of State describes it in Types of Elections), each period, place and retrieval date, the qualification and Massachusetts's statute. `data_round0_build.py --check`: 130 tables, 0 faults; `oa-chart.mjs check s106 s107`: PASS (02:34 UTC).

**Earlier asks, for the main session's summary (all in the notes above):** S106 is in the kit (PASS) with December 1, 2026 throughout (DV15-17), for Engineer P to draw from its spec at 641 px; SO-20 on that build. S107's data carries the editor's December 15 hearing and December 14 deadline, with Room A-1 gone (DV15-17). S108 redrawn: the 20 in the subject ink, no Prussian (DV15-16, now three bars). S109 redrawn: one clock, hour squares, the service in the subject ink and the household in the light fill, no Verdigris (DV15-16); its count row goes with Request 1b. S110's one axis: drawn, measured (246.7 pt) and checked in my mirror; it lands with Request 1b's timeline part, and until then S110 is the six-track drawing (285.2 pt). S100: equal lanes and the run-in "You can take part" (DV15-16), fitted above.

### DV15-16. The creative director's first look, the data lead's charts (posted 02:12 UTC; addendum 7.3; to Engineers R and P and the design director)

Every spec below is in `work/build/chart-kit/specs/` now and passes `oa-chart.mjs check` (sweep included, 02:10 UTC), unless it says it waits on Request 1b.

- **Change 5, S108 (page 6): landed.** A ranked bar of the household's month in its own order, Income 100, Housing 35, Other costs 45, Left over 20, each from one zero line with "units" at its end; Left over, the row the title names, in the subject ink (Rule 05.7), the rest in the light fill; no Prussian, no red, no key. 641 px: 164 px, 128.9 pt; 422 px (8 columns): 224 px, 176.0 pt, each name over its bar.
- **Change 4, S109 (page 7): landed; one count row to drop with Request 1b.** A unit chart on one clock: one column an hour from 7 a.m. to 11 p.m., one square an hour; the service's eight hours (9 a.m. to 5 p.m.) in the subject ink, the household's two (7 to 9 p.m.) in the light fill, so the empty columns from 5 to 7 p.m. are the picture; no Verdigris; under the columns the clock in words (7 a.m., 9, 11, 1 p.m. and so on, thinned where they would touch). The data file holds the hours as part `hours`. 641 or 532 px: 116 px, 91.1 pt; 422 px: 173 px, 135.9 pt. The form prints a row of counts over the columns (1 over each held hour, 0 over the others); Request 1b's `counts: false` takes it out (then 91 px, 71.5 pt).
- **Change 10, S100 (page 10): landed; the height reopens DD15-4.** Four equal lanes and boxes; the public's two places to take part marked by the run-in "You can take part" over steps 2 and 3 (the words before the editor's colon, in the form's semibold line over the step), the rest of each sentence under the step; no red. The form draws no icon in a box, so the Civic Line take-part icon is not there (declined: an icon in the process explainer is a new form part, more than print needs). **Equal lanes stand 762 px, 598.7 pt at 641 px, 6 px over the 756 px (594 pt) the full-page form holds from 82.5** (the unequal lanes of 01:40 stood 706). The kit gives a spec no switch for a box's padding or a row's gap, and the words are the editor's. **For the design director (DD15-4's own alternative): set page 10's source line on 709.5 for this form alone; the drawing then runs 82.5 to 681.2.** Or the editor shortens step 3's sentence by a line (about 25 characters).
- **Change 13, S110 (page 13): waits on Request 1b; drawn and measured in my mirror.** One axis from November 2025 to January 2027 with the six dated events labeled (each its whole date in bold, then its short words, on a leader to its dot), the timeline form with two new keys, `domain` and `date_format`. **314 px, 246.7 pt at 641 px**, inside the design director's 264 pt slot (the six tracks stand 363 px, 285.2 pt). Until Request 1b lands S110 stays the six-track drawing (it passes the kit today). The creative director's "halves the drawing" does not hold as measured; the one axis saves 38.5 pt, and it fits.
- **S106 (the explainer's back), drawn for real:** S106 is in the kit and passes; Engineer P draws it from `specs/s106.json` at 641 px (248 px, 194.9 pt). I sign it on the build that draws it (SO-20).

### DV15-17. The explainer dated December 1, 2026 (posted 02:12 UTC; the main session's relay of 02:10 UTC)

- **S106:** its derived file `eac-primary-types-2026-counts` now gives its counts as of December 1, 2026, and its printed source line is the editor's P01 line read from `phase4_ch25_words.py` (it says "as of December 1, 2026"). The title, measure line, alt and table caption come from the editor's words (December 1). The counts do not change: chat 15a's research lead found no state that changed type between October 1 and December 1 (15a-30).
- **S107:** the invented bill's second action is now "Hearing set for Tuesday, December 15, 2026; written testimony due Monday, December 14" on November 24, 2026 (invented), matching the editor's block 3; "Room A-1" leaves the data (the creative director's change 6). The tracker reads Filed (done, March 3, 2025) and Hearing (now) as before; its title, measure line and alt say December 1, 2026 (the editor's). 115 px, 90.4 pt at 641 px.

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
- **The data file, the twenty-page edition (01:45 UTC):** `illustrative-research-brief-01.csv` now 39 rows: the household's signed flow (`change`, `kind`), the decision's eight timeline rows (seven dated steps and this brief's own date), the day's five marked blocks, `day-service-week-hours` 40, `day-shared-hours` 0 and `meeting-speaker-minutes` 3; rail captions as the editor's S99. `data_round0_build.py --check`: 130 tables, 0 faults. `$DV/scripts/data_check.py`: 45 passed, 0 faults (the arithmetic; the cards' step lists; the rail; the day's blocks share none; the timeline in date order with November 10; 40 hours a week equals the 40 units; and the editor's words: page 3's 0, 40 and 3, page 11's bars and table, page 6's bars and table, page 7's table, page 13's seven events with their dates and who acts).
- **Specs S99 to S110 (01:46 UTC):** every one written by `$DV/scripts/make_specs.py` from the editor's `chart_words(id)` and P01's words; seven words are my proposals (Request 2). `oa-chart.mjs check`, the sweep included: S100 to S110 PASS (01:46 UTC). S99 fails at guide widths it never prints at until Request 1 lands; with Request 1 applied in my mirror it passes (01:44 UTC). S111 was written and withdrawn the same hour (a week's table the editor's day dropped); its file is gone.
- **SO-13 to SO-25 (chat 15a's twelve):** pending the pages. Engineer R has pages 10 and 11 drawn with S100 and S101 (01:34 UTC); I sign them once they draw from the specs as they stand now (S100's lanes changed at 01:40 UTC).

### DV15-13. S107 without its end line (posted 01:48 UTC; Engineer P's request of 01:41 UTC)

S107 now prints no end line (`now_words` empty): the explainer's tracker head sets "Step 2 of 6: Hearing" as page text, so the drawing does not say it twice. The states stay, in words under each step (Done, with the filing date; Now; Not yet), since the marks alone would carry the state by shape and fill, and chapter 11's tracker names each state in words; that row is the form's own and has no switch. **S107 at 641 px now stands 115 px, 90.4 pt (5.5 units), from 147 px.** "Committee vote", "First chamber" and "Second chamber" wrap to two lines in a sixth of 641 px; that is most of what remains. Placed from 455.5 it ends at 545.9; the design director fits the front (DD15a-4.1's rows) to that. `oa-chart.mjs check s107`: PASS (01:48 UTC).

### DV15-14. Answers to the design director's requests of 01:45 UTC (posted 01:50 UTC)

- **Page 10, S100:** 706 kit px, 554.7 pt, inside your 756 px (594 pt) from 82.5; it ends by 637.2, so the source line keeps 693 with room (DV15-11).
- **Page 6, S108 at 422 px (the rail band):** 212 px, **166.6 pt** from 495, ending by 661.6, inside your 676.5. To fit, S108 draws no key: each cost prints with its minus sign and the measure line names what is taken away. The phone arrangement sets each name over its bar.
- **Page 7, S109 at 422 px:** 194 px, **152.4 pt** from 495, ending by 647.4. The two drawings share their top on 495; their measure lines sit where you set them.
- **Page 7's figure, 0:** the data file's `week-shared-hours` (0: five weekdays with no shared block; the service is closed at the weekend) and `day-shared-hours` (0 on the weekday). Page 3's "0 hours in a weekday" reads `day-shared-hours`; page 7's "hours a week" reads `week-shared-hours`. Both 0, both rows in the file. The open hours are the 40 units' 40 hours a week (`day-service-week-hours`, checked equal to `allocation-public-hours`).
- **Page 13, S110 at 641 px:** your slot is 264 pt (280.5 to 544.5, 336 kit px). With each step's full sentence the drawing stands 612 px, 481 pt; with one line a step it stands **363 px, 285.2 pt (17.3 units)**, which is what S110 now draws: six dated rows, each "{date}: {short words}" on one line, a dot on a true time scale, and this brief's own date, October 26, 2026, as the dashed line named at the top, so "We publish this brief" is not a row of its own. The editor's full sentences stay in S110's table (the reading PDF and the alt). It is still 21 pt over your slot: start it on 264 with the chart label on the intro's last line, or end the notes on 610.5 and the source on 643.5 (your call). The short words are my proposals in the data file's `short` column; the editor confirms or rewrites them (Request 2c). Should 10: the March 3, 2026 row is the drawing's second; its title's baseline sits 120.7 px, 94.8 pt, under the drawing's top (measured, `$DV/scripts/text_y.mjs`), so for it to sit on 462 the drawing's top goes to 367.2 and its foot to 652.4, over the notes and source as you place them; your call whether the notes move.

## Sign-offs (SO-13 on, chat 14b's form)

Each reads the kit's check at the print width, the drawing at its printed size on the page's proof (1632 by 2112 px, 2x), and the words that state or frame a figure, the labels, the reading guide, the source line and the Illustrative label. A sign-off holds for the build it names; a later build of the page is read again.

**SO-15. Page 11's bars (S101), on Engineer R's 01:34 UTC proof: the drawing holds; the words around it are a build behind.** The bars run from a zero line, longest first, public hours in the subject ink and facilities and access in the light fill, with no red; each value sits at its bar's end as "40 units", "35 units", "25 units"; "Illustrative data" sits at the drawing's top-left edge; the source line, "Source: Town budget, table 4.", sits under the notes in its fixed place. The page's headline is the chart's title and states the finding. **To read again:** the proof's reading guide still says "is the red bar" (the editor changed it to "the dark bar" at 01:40 UTC), so the page must be rebuilt from the words as they stand.

**SO-16. Page 11's table (S102), same proof: signed off.** Use and Units, rows in the bars' order (40, 35, 25), right-aligned tabular figures under a right-aligned head, the total 100 under a rule, rows two units apart; every figure equals the data file's allocation rows (data_check).

**SO-14. Page 10's route (S100): not yet.** The 01:34 proof drew S100 in one column (DV15-8); the creative director's Must 1 and DV15-11 set it in four lanes at 641 px from 01:40 UTC. I sign the rebuilt page.

**SO-20. P01's back, the six types (S106), on Engineer P's 01:40 UTC proof: the drawing and every figure hold; two words a build behind.** Six bars in the types' own order, Closed 9, Partially closed 9, Partially open 4, Open to unaffiliated voters 8, Open 15, Multi-party 5, each the derived file's count (50 in all); Massachusetts's type the one dark bar, the rest in the light fill, no red (the front's step holds it); the title (eight states, October 1, 2026) agrees with the bars; Finding with its grade line; the measure line dates the count and says the District of Columbia is not in it; the type notes, then Louisiana's note above the three sources, each source in its parts. **To read again:** the source block opens "Sources:" (the editor's module now opens "Source:", as the kit requires), and Engineer P's notes call the back's drawing a stand-in until S106 is drawn from its spec; I sign the build that draws S106 itself.

**SO-25. Print color for every printed chart: signed off in simulation (01:47 UTC).** `$DV/scripts/chart_cmyk_check.py` on the CMYK the press file prints (Engineer P's `work/build/app-kit/color/20261205_Print-Inks.json`), simulated back through `GRACoL2013UNC_CRPC3.icc`, relative colorimetric: DV15a-13 items 3 to 7 pass (13 of 13). Sequential Verdigris L* 80.8 to 43.5, smallest gap 8.6; magnitude Stone 82.7 to 36.1, smallest gap 11.0; diverging pair B's arms darken outward, ends 18.4 apart in CIEDE2000, inner steps 13.8, each inner step 16.2 and 12.5 from the midpoint; the gridline 11.8 L* under the Newsprint ink, the track 4.7, the midpoint 3.9, the band 5.9; Pillar Red one solid build, C0 M96 Y80 K0, 28.4 from the nearest chart ink; Charcoal type as K100 over Newsprint 5.90 to 1. Items 8 to 10 (Verdigris marks at 2.77 to 1, Charcoal and Prussian as groups, fringes on fine lines) wait for the press proof. One more thing for the proof: S109's "Yes" is 10.2 pt Inter 700 knocked out to paper from a four-color Verdigris tint (C74 M32 Y46 K53, 205 percent); the proof checks that its counters hold.

### Round 2, on Engineer R's twenty-page build of 01:56 UTC (read 01:58 to 02:00 UTC)

Each page's proof read at 2x (`work/build/exports/phase-4/20261205_Research-Brief-01-Page-NN-Proof-1632x2112.png`). The figure checks against the data file are `data_check.py`'s (41 of 41, 01:59 UTC).

**SO-14. Page 10's route (S100): signed off on the 01:56 build; S100 changed at 02:10 UTC (equal lanes, the run-ins, DV15-16), so it is read again on the next build.** The four lanes at 641 px as the spec draws them (DV15-11): lanes named in words over a Charcoal rule (Resident, Town clerk, Council, Council office); four numbered steps, each in its owner's lane, descending, joined by arrows; the public's two parts inside steps 2 and 3; no icon, no red; the step text prints in Charcoal, as print takes the secondary ink (DV15a-13 item 7). The evidence line ends with "Illustrative data", 16.5 pt over the drawing; the source line sits on 693 under the drawing. Four steps, as pages 3 and 12 count.

**SO-15. Page 11's bars (S101): signed off, the drawing and every figure; one fault in the anatomy's order.** Public hours in the subject ink, facilities and access in the light fill, no red; 40, 35 and 25 units at the bars' ends from one zero line; "Illustrative data" at the top edge; the notes, then "Source: Town budget, table 4." in its fixed place; the reading guide now says "the dark bar". The headline, "The council sets the hours that 40 of 100 units buy.", names both pages of the spread and states what the bars show, so it stands as the chart's title (DV15a-1 item 3). **Fault (Engineer R, request R-a):** the reading guide prints above the measure line; Rule 14.2's order is measure line, then reading guide.

**SO-16. Page 11's table (S102): signed off.** Use and Units in the rail, 40, 35 and 25 right-aligned and tabular, Total 100 under its rule; every figure the data file's.

**SO-23. The center spread, pages 10 and 11: signed off.** No drawing crosses the gutter (page 10's lanes end inside its live area); no working red on the spread (DV15-7, Must 2); both pages hang from the same head (kicker and evidence line on 49.5 and 66). The route and the money read as one argument, which page 11's headline states.

**SO-19. Page 6's table (S105): signed off.** One month and Units in the rail: income 100, housing 35, other costs 45, and left over 20 under its rule; every figure the data file's.

**SO-26. Page 6's flow (S108): the drawing and every figure hold; not signed for one missing part.** Income 100 and left over 20 as totals in the context ink, housing −35 and other costs −45 in Prussian, each with its sign, no key, no red, the scale 0 to 100 at 422 px, "Illustrative data" over it; the figure 20 set large beside it is the data file's `household-left-over`. **Fault (Engineer R and the editor, R-b):** the chart has no source line on the page (DV15a-1 item 7: every chart's source line in its fixed place, under its notes). S108 prints the data file's own line, "Source: Oath & Action, Research brief 01’s worked example: ... one household’s month. Every figure, place, record and date is invented for this example."; if the editor wants a line for Maria T.'s month instead, I add it to the file as the `household` variant. **Typesetting (the editor and the design director):** the chart title breaks as "Maria T.’s household / keeps 20 / of its 100 units after the / bills.", the old break laid on new words, leaving "bills." alone.

**SO-27. Page 7's day (S109): not signed.** At 422 px (the rail band) the heat table draws its list form, "9 to 11 a.m.: Yes" and so on in chips, and the grid that shows the open blocks and the free block never meeting is lost. Measured: it draws its grid from 480 px; at 532 px (10 columns) it stands 163 px, 128.1 pt, and at 641 px (12 columns) 146 px, 114.7 pt. **Request (the design director, R-c):** give page 7's drawing a full band, 10 or 12 columns. The page has the room: the band between the headline and the evidence line holds nothing. The figure 0 is the data file's `week-shared-hours`.

**SO-28. Page 13's timeline (S110): the drawing and every date hold; not signed for the source line.** Six dated rows on a true time scale from 2025 to 2027, each date with its short words, this brief's date as the dashed line named at the top, no red, "Illustrative data" over it; every date the data file's, which the editor's events and intro agree with. **Faults (Engineer R, R-d):** the source line sits under the foot's hairline, and the rail's note runs past the foot to the trim; the page prints the editor's page 13 line, which names 2026 only, where S110's own line names December 2025 and January 2027 as the kit requires (Request 2b, item 1). Print the spec's line, or the editor's once it names the years.

**SO-17. Page 12's cards (S103) and counts: not signed.** The counts 5 and 4 at Figure XXL are the data file's `routes-earlier` and `routes-now`, with their notes. **Fault (Engineer R, R-e):** the cards run past the source line, the foot and the trim: the proof draws the earlier S103 (all three fields, at the kit's screen sizes). Since 01:58 UTC S103 holds one field, the steps with who acts (the design director's hand-over 4, page 12), and once Request 1 lands, one step a line.

**SO-29. The figures set as type from the data file: page 3 not signed.** Page 3's 0, 40 and 3 are the data file's `day-shared-hours`, `allocation-public-hours` and `meeting-speaker-minutes`. **Faults (Engineer R, R-f):** no figure prints its words, so 0 and 3 stand with nothing saying what they count, and 3, "minutes each speaker has at public comment", appears nowhere else on the page (Rule 14.85: a big number prints with its caption; the editor's `figures[].words` hold them); and the intro's fourth line runs under the evidence chips on about 238 pt. Pages 6, 7 and 12's figures (20, 0, 5 and 4) carry their words and are signed with their charts above.

### Round 3, on Engineer P's chapter 25 build of about 02:04 UTC (read 02:06 to 02:08 UTC)

**SO-21. The explainer's tracker (S107), front face: the drawing holds; the face around it does not yet.** Six numbered steps on one row, Filed done (filled, "Done, March 3, 2025"), Hearing now (heavy ring, "Now"), the other four open and "Not yet", no end line, no red, no grid and no "Stage" words; the head sets "H.99011 [Illustrative] Step 2 of 6: Hearing" once. **Faults (Engineer P, the creative director's change 6):** the hearing and testimony lines under the tracker run under the ask card's red band, and a chip shows above it; the face still carries two ⟦key⟧ stand-ins (the kicker and the foot's date). The tracker itself is now dated by the editor's December 1 words (DV15-17); I sign it on the rebuilt face.

**SO-22. The data slide (S04), on the 02:04 build: not signed (signed on the 02:35 build, below).** S04 is drawn at 600 kit px and 2.8 slide px a kit px, as ruled: ticks and labels at 36.4 px or more, Finding with "Documented: a Census Bureau survey", the two-line title the editor wrote under DR-373, the measure line whole. **Fault (Engineer P and the design director):** the chart starts about 515 px down and its last row, "65 and over", prints over the short source line and the footer at about 1,020 px. S04 at 600 px stands 201 kit px, 563 slide px (DV15-10): the chart's top must sit at 421 or higher for it to end by 984, so the title and measure line above it take one line less, or the measure line moves to the speaker notes with the full source. Also a ⟦A47.slides.2.section_label⟧ stand-in prints in the head.

### Round 4, after Request 1's first two items landed (Engineer P, 02:12 UTC; read 02:23 UTC)

**SO-13. S99, the summary template's rail: signed off on the kit's check.** With the indicator row's caption-word test, S99 passes check and build, the sweep and the browser checks included (02:23 UTC); four figures (100, 40, 4, 20) from the data file, the editor's captions, no fill, no red, "Illustrative data" over it. No page of the twenty-page edition places it.

**SO-18. S104, the case study template's figure in context: signed off on the kit's check.** PASS with the sweep (02:23 UTC); 20 set large, the three shares on the 0 to 100 track, the data file's figures; no red, no house icon. No page of this edition places it (page 6 draws S108).

**S103 now sets one step a line** (`format: "lines"`, 02:22 UTC): each route's steps, with who acts, one to a line in the kit's own card, "3 Committee hearing, committee, never held" keeping its number; build PASS with the browser's card checks (02:23 UTC). SO-17 waits on page 12's rebuild.

**SO-22. The data slide (S04), on Engineer P's 02:35 UTC build: signed off.** S04 as the kit draws it at 600 kit px, 2.8 slide px a kit px (DV15a-3): the four age groups, 2020 open and 2024 filled, each value at its dot, the row words ("Down 3.7 points", "Too close to call (−1.0)", "No clear change (+0.2)") the kit's own from S04's margins; ticks and labels at 36 px or more; no red and no blue. The chart now ends about 950 px, clear of the short source line ("Source: U.S. Census Bureau, Current Population Survey.") and the footer. Finding with "Documented: a Census Bureau survey"; the slide's one-line title, "The age gap in reported voting grew.", states what S04 shows (the gap grew 3.9 points, past its margin of about 2.0). The .pptx's speaker notes carry S04's own title, its notes and its whole six-part source line, word for word (read with python-pptx, 02:35 UTC), as DR-373 sets.

### S110 is on the timeline form (posted 02:44 UTC; the main session's relay of Engineer P's 02:43 note)

`work/build/chart-kit/specs/s110.json` has been the timeline form since 02:37 UTC: `"form": "timeline"`, one lane, `labels.domain` ["2025-11-01", "2027-02-01"], `axis_years` [2026, 2027], `date_format` "date" (read back 02:44 UTC). It stands 314 kit px, 246.7 pt at 641 px; `oa-chart.mjs check s110`: PASS (02:44 UTC). Engineer R's build of about 02:40 UTC already draws it on page 13, one axis with six labeled events (SO-28, signed below). **Engineer R:** rebuild page 13 once more only for the no-break space in "7 p.m." (data file, 02:43 UTC); nothing else in S110 changed.

### Round 5, on Engineer R's build of about 02:40 UTC (read 02:41 to 02:44 UTC)

**SO-14. Page 10's route (S100): signed off.** Four lanes equal to within 3 px, four numbered steps descending lane by lane, "You can take part" over steps 2 and 3 with the rest of each sentence under the step, no red, no icon; the evidence line ends with "Illustrative data"; the source line on 693 under a drawing that ends by 665.5.

**SO-15. Page 11's bars (S101): signed off.** The measure line now stands before the reading guide (R-a done); the drawing as signed in round 2; the reading guide names both halves of the spread, as the headline does.

**SO-17. Page 12's cards (S103) and counts: signed off.** 5 and 4 at Figure XXL with their words and notes; the two cards, one field each, one step a line, "3 Committee hearing, committee, never held" keeping its number; inside the live area, the source line on 693. One note for the design director, not a data fault: each card prints its route's name, and the H4 names above the counts say it again.

**SO-26. Page 6's month (S108): signed off.** Three bars from one zero line, housing 35 and other costs 45 in the light fill, left over 20 in the subject ink; no Prussian, no red; the figure 20 with "units of 100 left after the bills"; the source line, "Source: Her household’s budget, one month.", is the editor's and, since 02:42 UTC, S108's own (the data file's `household` variant), so page and export say the same.

**SO-27. Page 7's day (S109): the drawing and every figure signed off; one phrase to fix (the editor).** One clock, eight subject-ink hour squares for the service and two light-fill squares for Maria T., the empty hours between them the picture; no Verdigris; 0 with "hours a week, open while she is free" (`week-shared-hours`). **Words (Request 2d):** the measure line still says "in two-hour blocks"; the chart is now hour by hour.

**SO-28. Page 13's timeline (S110): signed off.** One axis from November 2025 to January 2027, six labeled events with their whole dates, every date the data file's; the note says what is scheduled; the source line names 2025 and 2027 and sits above the foot. "public comment at 7 / p.m." broke across a line in this build; the data file now holds "7 p.m." with a no-break space (02:43 UTC; kit build PASS, parity included), so the next build sets it whole.

**SO-29. Page 3's figures: signed off.** 0 "hours a week", 40 "units of 100" and 3 "minutes a speaker" (`week-shared-hours`, `allocation-public-hours`, `meeting-speaker-minutes`), each with its unit (R-f done); the evidence line clears the intro; the source line names pages 7, 11 and 16.

**Page 9's specimen (S101 at 480 kit px):** page 11's arrangement, 40, 35 and 25 units, the dark bar; inside its slot. Signed with SO-15.

**SO-24. The worked example’s data file: signed off (01:51 UTC).** `illustrative-research-brief-01` (kind illustrative, its sidecar's printed line ending "Every figure, place, record and date is invented for this example.") is the one source of the brief's counts and dates, and every report spec reads it. `data_check.py`: 44 of 44 pass: 100 = 40 + 35 + 25; 100 − 35 − 45 = 20, and the signed flow sums to it; the routes count 5 and 4, step 3 of the earlier route never held, and the cards' lists equal the step rows; the rail's figures equal their parts; the weekday's open blocks and free block share none, 40 hours a week equals the 40 units, 0 hours shared a weekday and a week; the timeline runs in date order through November 10, 2026; and the editor's words agree with it: page 3's 0, 40 and 3, the budget's bars and table, the household's bars and table, the day's table of Yes and No, the timeline's seven events with their dates and who acts. The data folder's own check: 130 tables, 0 faults.

**SO-13 (S99), SO-18 (S104), SO-21 (S107), SO-22 (S04 on the data slide):** each when its piece is built from the specs as they stand; S99 and S104 have no page in the twenty-page edition and are signed on the kit's check once Request 1 lands. SO-17, SO-26 to SO-29 are read again on the next build.

## Requests

### Request 6, to Engineer R and the design director (posted 02:34 UTC; "Chart fits" above)

- S100 (page 10) now 742 kit px, 583.0 pt; S108 (page 6) now 166 kit px at 422, 130.4 pt: rebuild from the specs as they stand.
- Page 9's specimen: draw S101 at 480 kit px (377.1 pt), 122 px, 95.9 pt tall; at 422 it draws the phone arrangement, 130.4 pt.
- Page 12 (R-g): S103's cards stand 182.3 pt each at 641 px with one field; start them on 495 (the notes under the counts on 478.5), or print the card names once, the cards' own.

### Request 1b, to Engineer P (posted 02:12 UTC; items 1 and 2 landed at 02:12 UTC as Request 1, items 3 and 4 still open): Request 1 grows by two form options; one patch for all four

`/tmp/claude-0/s/581598346887/scratchpad/c15/dataviz-lead/patches/20261205_kit-request-1b.diff` replaces Request 1's patch (applies with `patch -p1`; dry run passed 02:10 UTC). Four form files, each change only where a spec sets the new key:
1. `forms/indicator-row.js`: a column holds each caption's longest word (Request 1, item 1).
2. `forms/comparison-cards.js`: `format: "lines"` (Request 1, item 2).
3. `forms/unit-chart.js`: `labels.counts: false` leaves out the row of counts over the columns (S109, the creative director's change 4).
4. `forms/timeline.js`: `labels.domain: [from, to]` sets the scale's ends (dates or years), and `labels.date_format: "date"` prints each event's whole date in place of its year, in the desk and phone layouts (S110, change 13).

**Byte for byte:** S08, S09, S60 and S91, the only specs and guide specimens on these four forms besides mine, drawn with the kit and with the patch at every width from 224 to 1024 px on Newsprint and Charcoal, with their figure and card HTML: `PASS 4812 drawings and figures compared, 0 differ` (02:10 UTC). With the patch, S99, S103, S109 and S110 pass the kit's check in my mirror (02:11 UTC). When it lands, I run `make_specs.py --patched` (S103's steps one a line, S109 without the count row, S110 on one axis) and post the specs here. No app plate draws S08, S09, S60 or S91 (grep, 02:10 UTC); A44 draws S103, S109 and S110 and will rebuild for them anyway.

### Request 5, to Engineer R and the design director (posted 02:03 UTC; withdrawn 02:12 UTC: DD15-4 reopens with S100's equal lanes, DV15-16)

S100 stands 706 kit px, 554.7 pt, inside page 10's 756 px; it has since 01:40 UTC, and your 01:56 build draws it (DV15-11a). Please mark DD15-4 closed; nothing to rebuild for it.

### Request 4, to Engineer R and the design director (posted 02:00 UTC; from round 2 of the sign-offs, on the 01:56 build)

- **R-a, page 11:** set the measure line before the reading guide (Rule 14.2's order).
- **R-b, page 6:** print S108's source line under the drawing (its `source_line`), or the editor's household line once written.
- **R-c, page 7 (the design director):** give S109 a full band, 10 columns (532 kit px, 128.1 pt tall) or 12 (641 px, 114.7 pt); at 422 px it draws its list form and loses the grid.
- **R-d, page 13:** keep the source line and the rail's note above the foot; print S110's `source_line` (it names 2025 and 2027).
- **R-e, page 12:** redraw the cards from S103 as it stands (one field, the steps with who acts) inside the live area; the proof ran past the trim.
- **R-f, page 3:** print each figure's words (`figures[].words`) with its figure, and clear the intro's fourth line from the evidence line.
- All other chart pages read from the specs as they stand from 02:00 UTC (S100 lanes, S103 one field, S107 with no end line, S108 with no key, S110 one line a step); rebuild before the next sign-off.

### Request 1, to Engineer P (chart kit code, posted 01:32 UTC): two lines of form code for print

The smallest change that serves the report, as a patch: `/tmp/claude-0/s/581598346887/scratchpad/c15/dataviz-lead/patches/20261205_kit-request-1.diff` (applies with `patch -p1` from the project folder; dry run passed at 01:31 UTC).

1. **`forms/indicator-row.js`**: a column must also hold each caption's longest word (measured at the note size), else the row takes fewer columns. Today S99's caption word "household" runs past a 62 px column at the guide's 296 and 256 px widths, and the kit fails the spec there. With the change S99 passes check and build (sweep included).
2. **`forms/comparison-cards.js`**: a field with `"format": "lines"` sets its value's "; " parts one to a line, each after the first in a `<p class="oac-h-v">` (a tag and class the card check already allows), so S103's steps read one step a line in the kit's own card, as the editor's words break them. kit.css and checks.js do not change.

**Byte for byte.** I drew S60 and S91, the only specs (and the only guide specimens) on these two forms, with the kit as it is and with the patch, at every whole width from 224 to 1024 px on Newsprint and Charcoal, plus each one's figure HTML and S91's card HTML on both grounds: `PASS 1606 drawings and figures compared, 0 differ` (`$DV/scripts/same.mjs`, compared with the kit's own `kit_snapshot.mjs --compare`, 01:31 UTC). An application plate whose charts use either form hashes the form's file (`oa-app.mjs`, `code_inputs`), so the change stales those plates for a rebuild that draws the same bytes: among the specs today, A44 once it draws S103 (no other app spec names S60 or S91, by grep at 01:52 UTC). Please run your own proof before you apply it, and tell me when it lands: I then set S103's steps field to `"format": "lines"` and rebuild S99 and S103. (The kit's `kit_snapshot.mjs --out` stops on the original kit with "token --oa-chart-type-tick is missing" in a card's mark, so I compared with my own script.)

### Request 2d, to the editor (posted 02:44 UTC)

- **S109's measure line** (page 7): "One weekday, 7 a.m. to 11 p.m., in two-hour blocks: the service’s open hours and her free hours." The chart is now one square an hour (the creative director's change 4); please write "hour by hour" (or the like) in place of "in two-hour blocks". S109 reads it from your module.
- **S110's short words:** the six one-line labels in the data file's `short` column (Request 2c) are still my proposals; the page prints them.
- **The chart titles:** S109's spec now takes page 7's chart title, S110's and S103's their pages' headlines (02:42 UTC), so each chart's title is the sentence its page prints for it; your `CHARTS` titles for those three are no longer read.

### Request 2c, to the editor (posted 01:50 UTC): the timeline's short words

S110 prints one line a step so it fits page 13 (DV15-14). Its words are the data file's `short` column, my proposals, each beside its date; your full sentences print in the chart's table. Please confirm or rewrite, each at most about 45 characters: "The council adopts the fiscal 2026 budget"; "The clerk revises the route, five steps to four"; "The resident sends her question"; "The clerk puts it on the agenda"; "The council meets; public comment at 7 p.m."; "We report what the council decided". This brief's own date prints as the dashed line, "This brief, October 26, 2026", from your `today`. If you put the short words in `CHARTS['S110']` as a list `short`, I read them from there.

### Request 2b, to the editor (posted 01:46 UTC; your ED15-R1 answered items 1 to 5 of Request 2, thank you)

1. **S110's source line names the years it draws.** Your page 13 line, "Source: Town budget, fiscal 2026; Town clerk, public comment procedure, section 3; Council agenda for November 10, 2026.", names 2026 only, and the kit fails a line that leaves out a year the chart draws (December 2025, January 2027). S110 prints, until you write yours: "Source: Town budget for fiscal 2026, adopted December 9, 2025; Town clerk, public comment procedure, section 3; Council agenda for November 10, 2026; our plan for the follow-up, January 2027." (the data file's `timeline` variant).
2. **S110's measure line** (your CHARTS S110 has none): mine is "The dated steps of one invented decision, December 2025 to January 2027; steps after October 26, 2026, this brief’s date, are scheduled".
3. **Six small words still mine:** S106's third table head "States of this type"; S108's key "Takes away from it" and scale head "Units of the household’s 100"; S109's phone note "Where the eight blocks do not fit across, each row lists its marked blocks by name." and its table heads "Row" and "Hours". Add them to `CHARTS` or keep mine.
4. **Page 3's 3 minutes and page 16's times.** "3 minutes each speaker has" is now the data file's `meeting-speaker-minutes`. Your page 16 also states 7 p.m. and "sign in by 6:45 p.m."; tell me if any further count enters a page, and I add its row.

### Request 2, to the editor (words, posted 01:32 UTC; answered by ED15-R1 at 01:40 UTC)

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
| 15-DV-1 | DV15-7 | Page 11, S101 | The center spread carries no working red: the kit fails a red bar over 5 percent of its drawing (Rule 05.1, D3-890) | None: evidence takes the subject ink; page 16's ask holds the brief's red (the creative director's Must 2) | Approved kit rule | Closed, as ruled |
| 15-DV-2 | Request 1 | S99, S103 | S99 failed the kit's check at the guide's 256 to 447 px widths; S103's steps ran as one line | Engineer P applied Request 1 (02:12 UTC, all 96 approved specs proved identical) | | Closed: S99 and S103 pass (02:23 UTC) |
| 15-DV-5 | Request 1b, items 3 and 4 | S109, S110 | S109 printed a row of counts over its hours; S110 drew six tracks | Engineer P applied the unit-chart and timeline parts (about 02:36 UTC) | | Closed: S109 and S110 pass in their final forms (02:37 UTC) |
| 15-DV-3 | DV15-14 | Page 13, S110 | The timeline stood 285.2 pt against a 264 pt slot | One axis (Request 1b, DV15-18) | | Closed: 246.7 pt (02:37 UTC) |
| 15-DV-6 | SO-20, SO-21 | The explainer, both faces (A45) | The explainer has not been built since 02:04 UTC: its back still draws the stand-in for S106 and its front the October S107; S106 and S107 now carry December 1, 2026 and pass the kit (02:43 UTC) | Rebuild A45 (`oa-app.mjs build A45`), then the data lead signs SO-20 and SO-21 | Engineer P handed back at 02:16 UTC with A45's next build held on words and the back's fit (its EP15-1 and EP15-2) | Open, for the next build |
| 15-DV-7 | SO-27 | Page 7 | S109's measure line says "in two-hour blocks" over an hour-by-hour chart | The editor's phrase (Request 2d) | Words are the editor's | Open, with the editor |
| 15-DV-4 | DV15a-13 items 8 to 10, SO-25 | Print | Verdigris marks at 2.77 to 1, Charcoal and Prussian as groups, fringes on fine lines, and S109's knocked-out "Yes" are simulated only | Read them on the press proof | No press proof exists | Open, for the proof (DR-356) |

## Tested

- `$DV/scripts/eac_read.py` and `make_data.py` (01:20 to 01:21 UTC, `python3 -I`, openpyxl): the EAC file downloaded again at 01:20:36 UTC from the address the research lead read (SHA-256 ec075b26737fb6c59006487ff6101887b7928de8c89776341c3e7f6652481fd8, 28,584 bytes): 50 rows; with New Mexico moved to Open to Unaffiliated the counts are 9, 9, 4, 8, 15, 5, and each type's state list equals DV15a-15's.
- `data_round0_build.py --check` after every data write, last at 01:51 UTC: 130 tables, 0 faults.
- `$DV/scripts/data_check.py`, last at 01:51 UTC: 44 passed, 0 faults (SO-24).
- `oa-chart.mjs check` (sweep included) on S100 to S110, last at 01:50 UTC: 11 PASS. S99: FAIL at guide widths only (15-DV-2); PASS with Request 1 in the mirror (01:44 UTC).
- `oa-chart.mjs build` with PNGs (the browser gate read each time) at the print widths: S99, S100, S101, S102, S103, S107 at 641 (01:24 UTC); S104, S106 at 367, 422, 532 (01:25); S108 to S110 at 641 and S108, S109 at 422 (01:36 to 01:50); every one PASS, its parity included after S110's fix (01:38). I looked at each PNG at 2x.
- `$DV/scripts/sizes.mjs` (Node, `K.draw` as `chart_still` draws): every height in DV15-9, DV15-11, DV15-13 and DV15-14. `$DV/scripts/lane_search.mjs`: 4,096 share settings for S100's lanes at 641 px; the least height with lanes was 703 px. `$DV/scripts/text_y.mjs`: S110's March row at 120.7 px.
- Request 1's byte proof: `$DV/scripts/same.mjs` drew S60 and S91 with the kit and with the patch at every width from 224 to 1024 px on both grounds, with their figure and card HTML: 1,606 strings, 0 differ (`kit_snapshot.mjs --compare`, 01:31 UTC). The patch's dry run against the project: applies (01:31 UTC).
- `$DV/scripts/parity_dbg.mjs` (one browser, 01:38 UTC): S110's page and Node drawings differed only in a no-break space the page's typography put into "October 26"; with `typography.nbsp` off for S110 the build's parity passes.
- `$DV/scripts/chart_cmyk_check.py` on Engineer P's `20261205_Print-Inks.json` (01:47 UTC): 13 of 13 (SO-25).
- Request 1b's byte proof: S08, S09, S60 and S91 with the kit and with all four form changes, every width 224 to 1024 px on both grounds with figure and card HTML: 4,812 strings, 0 differ (02:10 UTC). After it landed the kit's forms equal my patch (`diff`, 02:37 UTC).
- `oa-chart.mjs check` on S99 to S110 at 02:44 UTC: 12 PASS. `build` with the sweep and the browser checks: S99, S103, S104 (02:23 UTC), S109, S110 (02:37 UTC), S108, S109, S110 (02:43 UTC): PASS.
- `$DV/scripts/card_h.mjs` (one browser, 02:33 UTC): S103's cards 232 kit px each at 641 px. `$DV/scripts/lane_search2.mjs` (02:33 UTC): 2,401 near-equal lane shares for S100; shares 1, 1.02, 1, 1 give 742 px.
- The data slide's .pptx read with python-pptx (02:35 UTC): slide 3's notes hold S04's title, notes and whole source line.
- Proofs read at 2x for rounds 2 to 5: report pages 3, 6, 7, 9, 10, 11, 12, 13 (01:56 and about 02:40 UTC builds), the explainer's front and back (02:03 UTC), the data slide (02:04 and 02:35 UTC).
- Proofs read at 2x: Engineer R's page 11 (01:34 UTC) and Engineer P's explainer back (01:40 UTC), for SO-15, SO-16 and SO-20.

## Not tested

- The explainer's faces with S106 drawn from its spec and S107 with its December dates: not built while I worked (15-DV-6).

- No press proof: every CMYK reading is a simulation through the profile (Pillow's LittleCMS, 8 bits a channel).
- Request 1 is proved only in my mirror of the kit (`$DV/mirror/`), not in the kit; Engineer P's own proof is to come.
- Pages 3, 6, 7, 10, 12, 13 and the slides are not yet built from the specs as they stand, so SO-13, SO-14, SO-17 to SO-19, SO-21 to SO-23 and SO-26 on are not signed.
- The guide's strict build and `guide_check.js`: not run by me (the main session runs them); S99 to S110 are not chapter 14 specimens, and adding them to `specs/` changed no plate I know of, which the strict build confirms or not.
- The editor's words for the twenty pages change as I work; my specs read them at each run of `make_specs.py`, last at 01:51 UTC.
