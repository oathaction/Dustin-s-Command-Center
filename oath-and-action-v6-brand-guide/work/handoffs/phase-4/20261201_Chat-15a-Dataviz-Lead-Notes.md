# Chat 15a data visualization lead notes

Started December 1, 2026 at 20:38:25 UTC by the data visualization lead (oa-dataviz-systems-lead), brief section 5.4, with section 7's quality bar. Scratch: `/tmp/claude-0/-home-user-Dustin-s-Command-Center/c84eb5c8-0382-5543-85b1-cf4212ae6b19/scratchpad/c15a/dataviz-lead/` (called `$DV` below).

Status: Rulings DV15a-1 to DV15a-14 posted at 20:52 UTC for the design director. DV15a-11 (the explainer's chart) took the research lead's count at 20:55 UTC: real counts from the Election Assistance Commission. DV15a-15 (22:21 UTC) dates them to December 1, 2026 and rules on Louisiana. The print token list for Q15a-4 is under "Contracts".

## Routine calls

- 15a-__ | Every chart in chapters 24 and 25 is a chart-kit form drawn from its own spec, numbered from S99 (the kit's README keeps S97 and S98), and placed as the kit exports it | Rule 14.14; G3-02 makes the kit the one source of chart files
- 15a-__ | Page 06's drawing is chapter 14's process explainer (Rule 14.135, Rule 12.9); chapter 15's systems grammar stays for causal and authority figures | The page shows who acts and in what order and claims no causal link
- 15a-__ | The lockmark grid leaves pages 06 and 08 and the explainer's tracker line | DR-110 keeps the grid to four fixed places; D2-397's check fails "Signal Grid" and "Stage n of 9"
- 15a-__ | One print chart scale per report: k = b ÷ 21 points for each kit pixel, where b is the baseline unit | A bar's pitch (42 px) then equals two baseline units, so bars and table rows share the grid
- 15a-__ | A slide draws its chart at the chart area's width ÷ 2.8 | The kit's smallest text, 13 px, then meets the accessibility lead's 36 px floor for chart labels on slides (AL15a-10)
- 15a-__ | Chart tokens convert through `GRACoL2013UNC_CRPC3.icc` by relative colorimetric intent with black point compensation | My preview holds the light tints apart from the ground better than the perceptual intent does (DV15a-13)
- 15a-__ | Printed charts sit on the page's Newsprint ink, with no panel behind them, and never on Charcoal, Prussian or bare paper | Chart tokens exist on Newsprint and Charcoal only (D2-136); on uncoated stock the Charcoal set's steps close up (DV15a-13)
- 15a-__ | The worked example's figures come from one illustrative data file that every report chart reads | Pages 03, 06 and 08 disagree on the route's count today; one file makes the kit's table check catch it

## Facts

Read from V5's extracts and `v5-src/v5.html` (by `$DV/v5_chart_svgs.py`, run with `python3 -I` at about 20:40 UTC), and from the project's files.

- F1. **The data slide's numbers.** From the drawing's coordinates (0 at y 252, 80 at y 24): closed primary 52, 48, 44, 39, 33, 28 for 2014 to 2024 in two-year steps; general election 71, 68, 70, 69, 72, 70; axis 0 to 80. The fall from 52 to 28 is 24 points over ten years, and the title says "in twelve years". The general line is drawn in Prussian (#1F2D5A) and the closed primary's last point in Pillar Red: a red and a blue on an election graphic, which DR-64 and Rule 14.7 forbid.
- F2. **The explainer's chart.** Closed 15 (the red bar), Partly open 11, Open 18, Top two or top four 6, in that order, unsorted; they sum to 50; the axis runs 0 to 18. The heading "Closed primaries are the largest group." contradicts the bars, where Open is largest. Master Brief section 13 names the same specimen in V5's chapter: "Its first specimen contradicts its own title".
- F3. **The explainer's reds.** Three red marks on two jobs: the Closed bar (the point the heading names), the "Your move" bar and the "Submit testimony" button (the step). Rule 05.3 ranks the step above the point, so the bar loses the red.
- F4. **Page 07's bars** are HTML boxes on a 0 to 100 scale (40, 35 and 25 units drawn 282, 246 and 176 px of a 704 px track). The two bars the title does not name are Charcoal; Rule 14.6 sets them in the light fill. The table's head "Units" sits left-aligned over left-aligned figures.
- F5. **The retired grid.** Page 06 ("Where the public can take part"), page 08 (5 and 3) and the explainer ("H.4212 · Stage 3 of 9") use the lockmark grid as a code. DR-110 retired every use outside the masthead, page header, footer and sign-off.
- F6. **Counts that disagree** (the editor fixes the words): page 03 "4 handoffs to a published answer"; page 06 four steps with four owners, so three handoffs between them; page 08 "5" and "3" recorded steps.
- F7. **The kit** draws at any width given by `--widths` (README, "The commands"); its sketch rules hold text at 13 px or more; it sets tabular figures already (`kit.css` lines 66, 189 and 319); its illustrative charts set `illustrative: "Illustrative data"` and `evidence_label: "Illustration"` (S35).
- F8. **The press profile.** The research lead names `GRACoL2013UNC_CRPC3.icc` for white uncoated stock (their F1, posted 20:46 UTC), SHA-256 `0c0d5b0893c6637244a1d47108e50046c7e570c296dcf639aaa04ce2f884265c`, which I read and matched at 20:43 UTC.
- F9. **The accessibility lead's floors** (their notes, read 20:47 UTC): captions, notes and source lines 8 pt in print; chart labels an outer floor of 7 pt, set by me; on slides, chart labels, source lines and the Illustrative label 36 px (18 pt) or more.

## Rulings

### DV15a-1. What every chart in chapters 24 and 25 does

1. **Kit only.** Each chart is a chart-kit form drawn from a spec (S99 on, chat 15 numbers them) and placed as exported. Nothing is drawn by hand, including V5's HTML bars on page 07. The spec holds every word the chart prints, so page and export match (Rule 14.14).
2. **Integrated anatomy.** Rule 14.2's eight parts in order: evidence label and grade line, title, measure line, reading guide, chart, notes, source line, table. On a printed page the words of the anatomy are live page text, set in the design director's print point scale on the baseline grid and copied exactly from the spec. The kit's drawing carries the marks and the words inside the plot (direct labels, ticks, the annotation). The drawing has no box, panel or tint behind it; it sits on the page's own Newsprint ink and on the page's columns.
3. **One title per chart.** On an evidence page the page headline may serve as the chart's title when it is one full sentence that states the finding with H08's verb for its kind (Rules 13.1 and 13.2). Otherwise the chart takes its own title under the page headline. A page never prints two headings that say one thing.
4. **Direct labels** (Rules 14.3 and 12.6): each name beside its mark, each bar's value at its end, units once in the measure line, and no key unless a mark codes something a label cannot carry.
5. **The annotation layer.** The title states the finding; one annotation inside the drawing points to the mark that shows it. It is a short phrase in the note style beside the mark, or on a leader in the leader ink where it cannot sit beside it, and it names the mark and what it shows without repeating the title. It goes in the spec's `annotations` where the form takes that key, and in the reading guide where it does not.
6. **Numbers on the grid.** Every chart label and table figure is a tabular lining figure (the kit sets `tabular-nums`). In a table, values sit right-aligned under a right-aligned head, decimals align, units go in the head or the measure line and never in a cell, and a total row sits under a hairline. Table rows run at two baseline units, the same pitch as a bar (DV15a-2). A big number's baseline sits on a grid line and its caption on the next.
7. **The source line's fixed place.** The last line of the chart block, one baseline unit under the last note, starting "Source:", in the caption style at 8 pt or more, flush with the drawing's left edge. It never moves to the running foot, a margin or a sidebar, and it sits in the same place on every page that carries a chart. On a spread it sits on the drawing's page (DV15a-7).
8. **Illustrative.** Every figure in the report is invented (Q15a-1). Each chart prints "Illustrative data" beside its top edge through the spec's `illustrative` key, under the evidence label Illustration (Rules 13.1 and 13.8). Each big number and each table also carries Illustrative beside it, since a page or a spread is often copied alone. An invented source keeps its place and form in the source line with Illustrative right after its name (Q15a-1). The label prints at its item's size or 8 pt, whichever is larger (accessibility lead).
9. **The red.** One working red per printed page (Rule 05.3 counts a printed page as a view), and one per open spread when the spread carries one argument (DV15a-7). It goes to the step where a page holds one; otherwise to the one mark the title names, inside its keyline (Rule 05.5); otherwise to nothing. Never on a dark page, never on Prussian, never as a tint or screen.

### DV15a-2. Print scale: points, strokes and the baseline grid

- **One scale per report**, used by every chart in it and by chapter 25's Letter pieces: k = b ÷ 21 points for each kit pixel, where b is the design director's baseline unit in points. Then a bar's pitch, 42 px, equals two baseline units, and a bar row and a table row share one pitch. The smallest kit text, 13 px, must print at 8 pt or more (the caption floor), so b is at least 12.92 pt; I ask the design director for a baseline unit from 13 to 14 pt. At b = 13.125 pt, k = 0.625.
- **How it is drawn.** Width in kit pixels = the chart's column width in points ÷ k, given to the kit as `--widths`. The export is placed at exactly that size, with no further scaling. The drawing's height is rounded up to whole baseline units and its top sits on a grid line, so the notes and source line under it land on the grid. A form whose rows run at another pitch aligns its zero line or its first label to a grid line.
- **Sizes in print at k = 0.625** (b = 13.125 pt). For another b in the range, multiply the pixel value by b ÷ 21.

| Kit token | Kit px | Printed |
|---|---|---|
| `oa.chart.type.label`, direct labels | 15 | 9.4 pt |
| `oa.chart.type.note`, the annotation and notes in the drawing | 14 | 8.75 pt |
| `oa.chart.type.tick` and `.eyebrow`, ticks and in-drawing eyebrows (smallest chart text) | 13 | 8.1 pt |
| `oa.chart.type.big`, the big number | 116 | 72.5 pt |
| `oa.chart.line.hairline`, gridlines, leaders, and the 1 px keyline on red | 1 | 0.63 pt |
| `oa.chart.line.baseline`, the zero line and reference rules | 1.5 | 0.94 pt |
| `oa.chart.line.context`, context series | 2 | 1.25 pt |
| `oa.chart.line.subject`, the series the title names | 3 | 1.88 pt |
| `oa.chart.bar.height` and `.pitch` | 24 and 42 | 15 pt bars at 26.25 pt (two baseline units) |
| `oa.chart.bar.denseHeight` and `.densePitch`, past ten rows | 16 and 36 | 10 pt bars at 22.5 pt |
| `oa.chart.dot.subjectRadius`, `.openRadius`, `.vertexRadius` | 6.5, 5.5, 3 | 4.1, 3.4, 1.9 pt radius |
| `oa.chart.unit.size` and `.gap` | 14 and 3 | 8.75 pt squares, 1.9 pt gaps |

- **Smallest type in a printed chart:** 8.1 pt (ticks and in-drawing eyebrows). The smallest direct label is 9.4 pt. Both clear the accessibility lead's 7 pt outer floor and meet the 8 pt caption floor. The anatomy's words outside the drawing follow the design director's print scale with those floors.
- **Finest line:** 0.63 pt (gridlines, leaders, keylines), which a press holds; nothing in a chart prints thinner.

### DV15a-3. Slides at 1920 by 1080

- s = 2.8 slide pixels for each kit pixel: width in kit pixels = the chart area's width ÷ 2.8. A 1,680 px chart area (120 px side margins) draws at 600 px, the kit's mid artboard.
- Sizes on the slide, and in the 13.333 by 7.5 in .pptx at 2 px to the point: ticks 36.4 px (18.2 pt), notes and the annotation 39.2 px (19.6 pt), labels 42 px (21 pt), hairline 2.8 px, zero line 4.2 px, context 5.6 px, subject 8.4 px, bars 67 px tall. The ticks meet the accessibility lead's 36 px floor; the slide's title, source line and Illustrative label are slide text set by the design director at that floor or above.
- Slides stay in sRGB and never take a CMYK value. A chart on a Charcoal slide takes the Charcoal token set; one on Newsprint, the Newsprint set. A chart never sits on a Prussian slide (D2-136; red never sits on Prussian).
- The slide PDF and the .pptx place the kit's PNG at twice size or its SVG, with the chart's alt and its table in the notes (AL15a-10).

### DV15a-4. Page 03, the figure rail

- **Form:** indicator row (Rule 14.86, S60's form `indicator-row`), a new spec. Rule 14.86 asks for four to six figures, and V5 sets three. I ask the editor for a fourth, so each figure answers one part of the summary: units allocated (the allocation), units for public hours, the route's count (the decision, from the one data file, DV15a-10), and units left after the bills (the household, page 09). Each caption names its page, so the rail also leads into the report.
- Figures in the display face in the text ink, each under a hairline, with no fill and no red (Rule 14.86: "An indicator row reports a set").
- **Illustrative:** one label at the rail's head covers its four invented figures (Rule 13.8, "every item in a piece is invented"), with the evidence label Illustration. The printed title may be left out through the spec's `show` key, since the summary's paragraphs state the same figures above it; the spec keeps the title for the alt and the table.
- **Source line:** in its fixed place under the rail, naming the worked example's data file in the words the editor writes, with Illustrative beside the invented source.
- **Print:** figures at the kit's big-number size or the design director's display size for the rail, set on the grid; hairlines at 0.63 pt.

### DV15a-5. Page 06, the route to a decision

- **Form:** process explainer (Rule 14.135, S89's form `process-explainer`), a new spec. Columns named in words at their heads for those who act: the resident (the public), the clerk, the council and the council office. Steps numbered in the procedure's order, each in a box across the columns of those who act at it, joined by arrows in the text's ink. Each handoff names who owns the next step (Rule 12.9). The two places the public can take part (the agenda and the council meeting) sit in the public's column as steps of their own. They replace V5's coded grids, which DR-110 retired.
- **No red.** A diagram's path takes the text's ink at the subject weight (Rule 14.6), and this page holds no step a reader takes now.
- **Icons:** the Civic Line icons leave the drawing. Rule 14.135 names every actor in words, and the form's header says "no symbol stands for an actor".
- **Chapter 15:** the page draws a procedure, so it carries no plus or minus signs, no loop and no authority diamond (Rules 15.3 and 15.5 stay for causal and authority figures). In the template system, the "system map" page type holds either a process explainer or a chapter 15 systems figure drawn by its own rules.
- **Illustrative:** the procedure is invented (Q15a-1). "Illustrative data" beside the top edge, the evidence label Illustration, the procedure's date in the grade line (Rule 14.135) with Illustrative beside the invented document.
- **Print:** steps and arrows at the subject weight (1.88 pt), branch edges in the context ink at 1.25 pt, labels 9.4 pt.

### DV15a-6. Page 07, the budget's bars and table

- **Form:** ranked bar (Rule 14.15, S03's form `ranked-bar`), a new spec: public hours 40, facilities 35, access 25, longest first, from a zero line (Rule 14.4). The form scales from zero to the longest bar (`forms/ranked-bar.js` line 37 takes the largest value as the end), so V5's axis to 100 goes; the measure line says the units are parts of one 100-unit allocation, and the table prints the total.
- **The red:** the title names public hours, so its bar takes the working red inside its keyline (Rule 05.5), and facilities and access take the light fill (Rule 14.6), not Charcoal as V5 draws them. The page holds no step.
- **The table** is the chart's own table (Rule 14.13), printed open: Use, Units; rows in the bars' order; Total 100 under a hairline; figures right-aligned under a right-aligned head.
- **Measure line:** what is counted, in what unit, for which invented year, ending with the editor's Illustrative words. **Notes:** V5's qualification, "An allocation alone establishes no claim about service quality.", belongs in the notes or the source line's qualification part (Rule 13.6), in the editor's words.
- **Annotation:** one phrase at the red bar, such as what the question asks about it, in the editor's words.

### DV15a-7. The evidence spread

The twelve pages pair in print as 2 and 3, 4 and 5, 6 and 7, 8 and 9, 10 and 11, with 1 and 12 alone, so page 07, a right page, faces page 06.

Rules for any evidence spread:
1. No drawing crosses the gutter. A saddle-stitched spread loses a few points to the fold and to creep (the research lead's creep figures), and a bar or line cut by the fold misleads.
2. The anatomy runs left to right in its order: evidence label, title, measure line, reading guide, drawing, notes and source line on the drawing's page; the table opposite it.
3. Bars and table rows align across the gutter: bar 1's label and table row 1 sit on the same grid line, since both run at two baseline units (DV15a-2). The table's columns sit in the mirrored live area of its page.
4. One working red for the open spread, on the one mark the title names.
5. Both pages share the baseline grid and the measure; a spread's two pages never carry two charts with two reds.

Two arrangements, for the design director to choose in the twelve and to offer as the template:
- **A, one chart across the spread.** Left page: the drawing large, with its anatomy and source line. Right page: its table, the notes that need room, and what the figure leaves open. This is the template for a report whose evidence needs two pages. In the twelve it would move page 06's process explainer to another page, for instance beside page 08's comparison of the two routes.
- **B, two figures that make one argument.** Left page 06: who decides (the process explainer). Right page 07: what it funds (the bars and their table). The red goes to the public hours bar on page 07, and page 06 takes none.
- **My recommendation for the twelve: B.** It keeps V5's sequence and words, which Q15a-1 keeps, and the spread reads as one argument, the route and the money. A goes into the template system as the evidence spread for longer reports.

### DV15a-8. Page 08, the two routes

- **Form:** comparison cards (Rule 14.137, S91's form `comparison-cards`), a new spec: two cards, "Earlier route" and "Revised route", one width and one height, hairline edge, no fill and no ink by option (the form's header), on the same fields in the same order: recorded steps (the count), the steps in order with each owner, and steps that never happened. The hearing that never happened keeps its place in the earlier route's list with its number, and the field's note says in words that it was never held. The count comes from the one data file (DV15a-10), so it agrees with pages 03 and 06. The form prints its fields as live text; if the design director wants the two counts large, they set as the page's two big numbers above the cards, in the text's ink on the grid, each with Illustrative beside it.
- The coded grids leave (DR-110).
- **No red:** the title names no single mark, and two compared figures both take the text's ink (Rule 14.6, "Two findings").
- **Illustrative** beside the cards' top edge; the source line in its fixed place.
- "What the count leaves open" stays as the page's note: it is the qualification a reader needs, and the editor may move it into the cards' notes.

### DV15a-9. Page 09, what remains after the bills

- **Form:** big number with its context (Rule 14.85, S01's form `big-number`), a new spec: 20 units of period surplus set large, with `labels.bars` drawing its context beside it as shares on the form's 0 to 100 track (its header): housing 35, other costs 45 and the surplus 20 of an income of 100. The plain table (Rule 14.133) prints under it as the chart's table, with the surplus row under a hairline, since it is the remainder.
- The house icon leaves the figure: it carries no data. It may sit beside the kicker as the page's topic symbol (Rule 01.21).
- **No red:** the big number in the text's ink is the page's focal point.
- **Illustrative** beside the figure and the table; V5's flow and stock sentence goes in the notes.

### DV15a-10. One data file for the worked example

Chat 15 writes one illustrative dataset with its sidecar (for example `illustrative-research-brief-01`, kind illustrative, printed source line in the editor's words with Illustrative after each invented source). It holds the allocation (page 07), the route's steps for the earlier and revised routes with owners (pages 06 and 08), the household period (page 09) and the rail's four figures (page 03). Every report spec reads it, so the kit's table check fails any page whose figures differ from the file. The editor has settled the route's count (their routine call, read 20:53 UTC): four steps on the route the town uses now and five on the route it replaced, so page 08's "3" becomes 4 and page 03 counts steps. The file carries those two counts.

### DV15a-11. The explainer's chart: recommendation

V5's chart cannot stand as drawn: its heading contradicts its bars (F2), its bar takes a red the step holds (F3), and its invented counts of real states sit beside real claims about real states ("Massachusetts lets unenrolled voters choose a party ballot. Fifteen states do not.").

**Outcome (posted 20:55 UTC).** The research lead found an official compilation (their F7, posted 20:54 UTC): the U.S. Election Assistance Commission's spreadsheet "Primary Types and Laws by State", dated April 2024 by its path, linked from https://www.eac.gov/voters/primary-election-types. I counted their downloaded copy myself (`$DV/eac_count.py`, run 20:54:14 UTC): 50 rows, one a state, each with its statute; Closed 10, Partially Closed 9, Partially Open 4, Open to Unaffiliated 7 (Massachusetts among them), Open 15, Multi-Party 5. The file holds no row for the District of Columbia.

- **Recommended: the real counts, drawn as a bar chart of the six types** (Rule 14.15, S03's form `ranked-bar`), a new spec with a derived data file (the six counts, `derived_from` the EAC file, kind derived), not V5's invented bars.
  - **Order:** the types keep an order of their own, so the bars run from the most closed to the most open in the EAC's words, with Multi-Party last as a separate system (Rule 14.15: "longest first unless the categories keep an order of their own"): Closed 10, Partially Closed 9, Partially Open 4, Open to Unaffiliated 7, Open 15, Multi-Party 5. Six bars carry one ink and their names, so DR-234's four-group limit, which governs colors by group, does not split them.
  - **Inks:** the explainer's step holds the red (Rule 05.3), so the bar for Massachusetts's type, Open to Unaffiliated, takes the text's ink at the subject weight with its label, and the other five the light fill (Rule 14.6). No red on the chart.
  - **Words** (the editor's): evidence label Finding; grade line "Documented: an Election Assistance Commission compilation of state laws"; a title with a record verb that names Massachusetts's group and its count and agrees with the bars; a measure line naming states counted by primary type, 50 states, as of the file's date; a reading guide that glosses each type in a few words from the EAC's own definitions; a source line in its six parts (Rule 13.6), with "a secondary source" after the EAC's name since it compiles the states' laws, and the qualification that parties can set some rules and types change between elections. The explainer's "Fifteen states do not" matches no count in the file (research lead); the chart's figures let the editor write a sentence that does, such as the ten states the file lists as Closed.
  - **Size:** six bars at 26.25 pt pitch take about 158 pt of height at k = 0.625, plus the anatomy's words; the design director fits it to the one page.
  - **Date:** superseded by DV15a-15: the explainer prints the counts as of December 1, 2026, with New Mexico's and Louisiana's laws applied.
- The illustrative fallback is withdrawn, since a dated official count exists.
- The tile map (Rule 14.114, S07's form) would show where each state falls, at more than twice the height; I hold it for a two-page explainer or the web, where the 50 states and their statutes can sit in its table.

### DV15a-12. The data slide: recommendation

V5's chart cannot stand as drawn: its title says twelve years over a ten-year axis, and it pairs a red point with a Prussian line on an election graphic (F1). Labeling it Illustrative would fix the label, but an invented decline in turnout, on a deck addressed to a real committee and arguing for one primary rule, gives an argument evidence that does not exist (DR-93, DR-124), and slides are the format most often lifted into other decks.

- **Recommended: S04,** the guide's approved dumbbell, "The gap in reported voting between citizens 18 to 24 and those 65 and over grew from 23 points in 2020 to 27 in 2024." It is real (Census Bureau, Current Population Survey), graded Documented, carries its margins of error (Rule 14.9), touches no party, and sits under the deck's section "02 · The gap" in V5's own words. It shows how a slide carries uncertainty, which a plain line would not. Placement follows DV15a-3; its notes go to the speaker notes and its full source line to the slide's source line at 36 px or more.
- **Rule 01.9:** S04 sits in atlas domain D10 (taking part), and the explainer's primary rules sit in D02, where the studio files election rules (`work/handoffs/phase-3/20261111_Round-0-Engineer-Notes.md`, line 526: turnout tables "count under D10, Taking part, and election rules and results under D02"), so the two charts spread across two domains. If chapter 25's count by the rotation log still puts more than one example in four in D10, use **S58** (median household income, a line with its confidence band, D08), which keeps V5's line-and-end-point layout.
- **If the design director keeps V5's chart instead,** it carries "Illustrative data" beside its top edge and the evidence label Illustration; the title says ten years (or the data run 2012 to 2024 for twelve); the closed primary takes the subject ink at the subject weight and the general election the context ink; and no red falls on it (Rules 14.6 and 14.7, DR-64).

### DV15a-13. Print color: what must hold in CMYK (Q15a-4)

The design director converts; these are the conditions the converted values and the press proof must meet. The numbers marked "preview" come from my check run through the research lead's profile (`$DV/chart_cmyk_check.py`, output pasted under "Tested"). They are not the design director's conversion and are to be proofed.

1. **Convert each token from its own resolved sRGB value,** never as a percentage screen of a parent ink: the tints are mixes toward Newsprint or Charcoal, and a screen of the parent over white paper prints a different color. Relative colorimetric intent with black point compensation; each value marked "to be proofed".
2. **Ground.** A printed chart sits on the Newsprint ink. No printed chart sits on Charcoal, Prussian or bare paper. Preview: on this uncoated stock Charcoal prints at about L* 32, and the Charcoal set's sequential steps 1 and 2 close to 5.3 L* apart and its magnitude steps 1 and 2 to 5.9. The band and land tints are lighter than Newsprint, which only works on the Newsprint ink.
3. **Order of lightness.** Sequential Verdigris (five steps) and the Stone magnitude steps (four) keep a strict order from light to dark on the proof, with at least 8 L* between neighbours. Preview: smallest gaps 8.8 (sequential) and 10.6 (magnitude).
4. **Diverging pair B.** Each arm darkens outward from the midpoint on both sides. On the proof, the two ends stay at least 15 apart in CIEDE2000 (preview 20.3), the two inner steps at least 10 (preview 13.9), and each inner step at least 10 from the midpoint (preview 17.1 and 11.3, the tightest of the set). Every diverging step keeps its boxed arrow and word (Rule 01.3), so the arms never rely on hue.
5. **Faint lines and fills.** The gridline stays at least 8 L* darker than the Newsprint ink (preview 12.4); the track, the midpoint and the band stay at least 3 L* from it (preview 5.0, 4.1 and 5.4). Where a proof loses one, the mark's edge or label carries its job, and the design director tells me.
6. **The red.** Pillar Red prints as its one solid build (preview C0 M96 Y80 K0), never a tint. It stays the only warm, saturated hue in a printed chart, at least 20 in CIEDE2000 from every other chart ink on the proof (preview: 28.4 from the nearest, the light fill), and keeps its 0.63 pt Charcoal keyline, since its contrast with the Newsprint ink falls to 2.51 to 1 in the preview. One working red per printed page; never on Prussian.
7. **Chart words in print take the label ink.** Preview contrast with the Newsprint ink falls on uncoated stock: Charcoal 6.38 to 1, the secondary ink (`oa.color.derived.deepStone`) 3.95 to 1, under 4.5. So ticks, notes, the annotation, the source line and the Illustrative label print in Charcoal, with hierarchy carried by size, weight and place. Screens keep the secondary ink. The accessibility lead's check on the design director's values decides whether this holds.
8. **Verdigris marks.** Preview: the categorical Verdigris group measures 2.79 to 1 on the Newsprint ink, under Rule 05.5's 3 to 1. If the proof confirms it, a Verdigris fill that carries meaning takes the 0.63 pt Charcoal keyline Rule 05.5 gives red, and a Verdigris line keeps its direct label and square markers. None of the charts recommended for chapters 24 and 25 uses a Verdigris mark.
9. **Charcoal and Prussian as groups.** Preview: groups 1 and 3 come within 13.0 in CIEDE2000 and 6.1 L* on this stock. Their direct labels and marker shapes (circle and triangle) tell them apart, as the categorical tokens already require; the proof checks the pair.
10. **Fine lines and small type.** Charcoal type and every Charcoal line of 1 pt or less print from the black plate alone (preview K100) and overprint the Newsprint ink, and the evidence chip's Charcoal fill prints K100 with its words knocked out to the Newsprint ink; the preview's four-color Charcoal (C84 M58 Y27 K92) would fringe at 8 pt. This is printers' practice, not a measured rule, so the proof confirms it. Gridlines, leaders and context lines in the Stone family may follow if the proof shows fringes; the black-plate values that match their lightness in the preview are under "Contracts".

### DV15a-14. The explainer's tracker line

V5's "H.4212 · Stage 3 of 9" with its grid uses retired words and a retired grid (DR-110, D2-397). It becomes the step tracker (Rule 14.88, S62's form `step-tracker`) with DR-108's six steps (Filed, Hearing, Committee vote, First chamber, Second chamber, Governor), for the invented bill the editor numbers H.99011 (their routine call; Rule 13.8's one count from H.99001) with Illustrative beside it, and the date it was checked in place of "Updated weekly" (Rule 13.10). The step the reader can take holds the red, so the tracker takes the text's ink.

### DV15a-15. The explainer's counts as of today, and Louisiana (posted 22:21 UTC)

The research lead's fix pass (`work/research/20261201_Report-Figure-Check.md`, "Added at the fix pass", 22:11 to 22:18 UTC) found two states whose type changed by law after the EAC's April 2024 file. I applied both to the file myself (`$DV/eac_count_today.py`, run 22:20:01 UTC); the counts match theirs.

1. **The explainer prints today's counts, dated by the day they were checked,** not the April 2024 counts. Its first block is "The rule now", and April 2024's table would show New Mexico as closed after its law opened its primary on July 1, 2025. Rule 13.7 has a chart take a publisher's newer release, and the same holds when a state's law has changed since the table; Rule 13.10 dates what can change. The measure line says "as of December 1, 2026", the day the research lead checked the laws. Both changes took effect before the explainer's October 2026 date (New Mexico July 1, 2025; Louisiana's first closed party primaries in the spring of 2026), so the counts also hold at that date. The research lead found no other change through November's ballot measures, and could not read every state's 2025 and 2026 session laws.
2. **Louisiana counts as multi-party, with a one-line note on the chart.** The EAC file gives each state one type for the whole state. Act 1 of 2024 moved only Congress, the state Supreme Court, the Public Service Commission and the Board of Elementary and Secondary Education to closed party primaries; most state, parish and municipal offices keep one ballot for every party. Counting Louisiana by its congressional primaries alone would judge one state by one office and the other 49 by their whole system, which breaks one standard for everyone (DR-93). The note sits in the chart's notes, above the source line in its fixed place (DV15a-1 item 7), and names the offices that changed so a reader can count it the other way.
3. **The source line names three sources, each in its six parts (Rule 13.6, "a chart with two sources gives each its six parts"),** with one qualification at the end: the EAC file (a secondary source, since it compiles state laws), New Mexico's law, and Louisiana's law as its Secretary of State describes it. The facts are under "Contracts". In the kit, the six counts are a derived file (`kind: "derived"`, `derived_from` the EAC file, `derivation` naming the two changes), so its printed source line names each source's publisher (the kit's README).
4. **Massachusetts's bar stays in the text's ink at the subject weight,** and the other five bars take the light fill. The explainer's step, "Send testimony by October 27" (the editor's P01.25), holds the view's working red (Rule 05.3), so the bar the title names gives up the red (Rule 14.6). Its count is now 8.

## Contracts

### For the design director: every chart token print can use (Q15a-4)

Resolved from `work/build/tokens/tokens.json` by `$DV/chart_tokens.py` and `$DV/chart_cmyk_check.py`. Print uses the Newsprint set; the Charcoal set is listed for slides (sRGB only) and in case a printed dark panel ever carries a chart, which DV15a-13 item 2 rules out. Convert each distinct source value once. The CMYK column is my preview through `GRACoL2013UNC_CRPC3.icc`, relative colorimetric with black point compensation, for comparison with your conversion only.

| Source token (convert this) | sRGB | Chart roles on Newsprint | Preview CMYK, to be proofed |
|---|---|---|---|
| `oa.color.palette.newsprint` | #DCD9D2 | the ground; chip words; words on magnitude steps 3 and 4 | C14 M11 Y14 K0 |
| `oa.color.palette.white` | #FFFFFF | words on subject, categorical and dark diverging fills | paper |
| `oa.color.palette.charcoal` | #121212 | subject, label, baseline, red's keyline, party mark, chip fill, group 1 | C84 M58 Y27 K92 (black plate alone for type and fine lines: K100) |
| `oa.color.derived.deepStone` | #4E535B | secondary (screens; print takes Charcoal, DV15a-13 item 7) | C63 M47 Y31 K48 |
| `oa.color.palette.stone` | #5D636D | context, leader, group 4 (hatched) | C59 M43 Y29 K36 |
| `oa.color.palette.pillarRed` | #E63946 | the one point | C0 M96 Y80 K0 |
| `oa.color.palette.verdigris` | #4A7C74 | group 2 | C70 M21 Y43 K26 |
| `oa.color.palette.prussian` | #1F2D5A | diverging step 1, group 3 | C100 M79 Y2 K46 |
| `oa.color.tint.prussianN62` | #8E94A4 | diverging step 2 | C43 M30 Y17 K11 |
| `oa.color.tint.stoneN90` | #CECDC7 | diverging step 3, the midpoint | C19 M14 Y17 K1 |
| `oa.color.tint.verdigrisN55` | #9AAEA6 | diverging step 4 | C38 M17 Y28 K7 |
| `oa.color.tint.verdigrisC25` | #3C5F59 | diverging step 5 | C73 M29 Y45 K45 |
| `oa.color.tint.verdigrisN82` | #C1C8C0 | sequential step 1 | C24 M14 Y20 K2 |
| `oa.color.tint.verdigrisN52p75` | #97ACA4 | sequential step 2 | C39 M18 Y29 K7 |
| `oa.color.tint.verdigrisN23p5` | #6D9189 | sequential step 3 | C56 M20 Y36 K16 |
| `oa.color.tint.verdigrisC5p75` | #47756E | sequential step 4 | C71 M23 Y43 K31 |
| `oa.color.tint.verdigrisC35` | #36544F | sequential step 5, a sized circle's outline | C74 M32 Y46 K53 |
| `oa.color.tint.stoneN88` | #CCCAC5 | magnitude step 1, track | C20 M15 Y17 K1 |
| `oa.color.tint.stoneN55` | #A1A2A3 | magnitude step 2, light fill, ghost | C33 M25 Y23 K10 |
| `oa.color.tint.stoneC10` | #555A63 | magnitude step 3 | C61 M45 Y30 K42 |
| `oa.color.tint.stoneC60` | #2E3034 | magnitude step 4 | C73 M54 Y32 K75 |
| `oa.color.tint.stoneN70` | #B4B4B3 | gridline | C27 M20 Y20 K5 |
| `oa.color.tint.whiteN55` | #ECEAE6 | band, map land | C7 M6 Y7 K0 |

The two lighter Prussians of DR-236 are Charcoal-ground tokens: `oa.color.tint.prussianN56` #828A9D (diverging step 1 on Charcoal; preview C49 M34 Y17 K13) and `oa.color.tint.prussianN29` #505C7D (diverging step 2 on Charcoal; preview C74 M55 Y13 K26). They stay sRGB on slides. The other Charcoal-ground tints (`stoneC40`, `stoneC45`, `stoneC55`, `stoneC72`, `stoneC75`, `stoneC80`, `verdigrisC20`, `verdigrisC50`, `verdigrisC75`, `verdigrisN25`, `stoneN35`, `stoneN85`) are listed with preview values in `$DV/chart_cmyk_check_crpc3_relative.txt` for completeness.

Black-plate values that match each neutral's printed lightness in the preview (`$DV/k_only_match.py`), for type, keylines and any fine line that fringes on the proof: Charcoal K100 (L* 34.2 against the four-color 31.8, the closest the black plate reaches), deepStone K80, Stone K73, light fill K43, gridline K33.

The check script `$DV/chart_cmyk_check.py` takes your profile and intent (`python3 -I chart_cmyk_check.py work/build/tokens/tokens.json --profile <icc> --intent relative`) and prints each condition of DV15a-13 on the simulated values, so you or the main session can run it again on your final values.

### For the editor: the explainer's figures and facts (DV15a-15)

Counts as of December 1, 2026, in the chart's order, from the EAC file with New Mexico moved from Closed to Open to Unaffiliated, and Louisiana kept as Multi-Party. Total 50 states; the file has no District of Columbia row.

| Type (EAC's words) | Count | States |
|---|---|---|
| Closed | 9 | Delaware, Florida, Kentucky, Nevada, New Jersey, New York, Pennsylvania, Tennessee, Wyoming |
| Partially Closed | 9 | Connecticut, Idaho, Kansas, Maryland, Oklahoma, Oregon, South Dakota, Utah, West Virginia |
| Partially Open | 4 | Illinois, Indiana, Iowa, Ohio |
| Open to Unaffiliated | 8 | Arizona, Colorado, Maine, Massachusetts, New Hampshire, New Mexico, North Carolina, Rhode Island |
| Open | 15 | Alabama, Arkansas, Georgia, Hawaii, Michigan, Minnesota, Mississippi, Missouri, Montana, North Dakota, South Carolina, Texas, Vermont, Virginia, Wisconsin |
| Multi-Party | 5 | Alaska, California, Louisiana, Nebraska, Washington |

What changes in your P01 rows: Massachusetts is one of eight (P01.6, P01.13, P01.14), Closed is 9 and Open to Unaffiliated 8 (P01.14, P01.17), the measure line's date is December 1, 2026 (P01.15), and the source line takes the three sources below (P01.20). Open stays 15, so P01.10 and P01.16's "largest group" hold.

**Louisiana's note, facts for one line:** Louisiana is counted as multi-party. Beginning in 2026, its primaries for Congress, the state Supreme Court, the Public Service Commission and the Board of Elementary and Secondary Education are closed party primaries, and a "No Party" voter may choose the Democratic or the Republican one, but not both. Its other state, parish and municipal offices keep one ballot for every party. Source: Act 1 of the 2024 First Extraordinary Session, as the Louisiana Secretary of State's "Types of Elections" page describes it (read by the research lead at 22:12:46 UTC). Counted by its congressional primaries, Open to Unaffiliated would be 9 and Multi-Party 4.

**The three sources, each part in Rule 13.6's order** (publisher; title or table; observation period; geography; date retrieved), then one qualification:
1. U.S. Election Assistance Commission, a secondary source compiling state laws; "Primary Types and Laws by State", the spreadsheet linked from eac.gov's "Primary Election Types" page; April 2024; 50 states; retrieved December 1, 2026.
2. New Mexico Legislature; Senate Bill 16 (2025), Laws 2025, chapter 54, signed April 7, 2025, in effect July 1, 2025 (the New Mexico Secretary of State's date); New Mexico; retrieved December 1, 2026.
3. Louisiana Legislature; Act 1 of the 2024 First Extraordinary Session, as the Louisiana Secretary of State describes it in "Types of Elections"; primaries from 2026; Louisiana; retrieved December 1, 2026.
- Qualification: Oath & Action's count from the EAC table, with New Mexico and Louisiana updated to their laws as of December 1, 2026, and Louisiana counted as multi-party; parties set some of these rules, and a state's type can change between elections. Massachusetts's rule, M.G.L. c. 53, §§ 37 and 38, stays where your P01.20 puts it.

### For chat 15: the sign-off list (section 5.4, item 4)

Each chart the two chapters draw, to be signed off by name against its spec and these rulings once drawn. Provisional codes SO-15a-1 on; chat 15 numbers them from SO-8 after chat 14's last number. A sign-off reads the kit's check output at the print or slide width (DV15a-2, DV15a-3) and looks at the export at true size.

| Code | Piece and page | Form (kit) and starter | Signed against | What the sign-off checks |
|---|---|---|---|---|
| SO-15a-1 | R03, the figure rail | `indicator-row`, from S60 | Rule 14.86; DV15a-1, DV15a-4 | Four figures from the data file; no fill, no red; one Illustrative label at its head; source line in place |
| SO-15a-2 | R06, the route to a decision | `process-explainer`, from S89 | Rules 14.135, 12.9; DV15a-5 | Columns named in words; steps numbered; both public steps; no icons, no red; count agrees with R03 and R08 |
| SO-15a-3 | R07, the budget's bars | `ranked-bar`, from S03 | Rules 14.4, 14.6, 14.15; DV15a-6 | Longest first from zero; one red bar with its keyline, others in the light fill; Illustrative data at its top edge; one annotation |
| SO-15a-4 | R07, the budget's table | the chart's own table (Rule 14.13), as `plain-table` (S41) if set apart | Rules 14.13, 14.133; DV15a-1 item 6 | Rows match the data; right-aligned tabular figures; total under a hairline; rows at two baseline units |
| SO-15a-5 | R06 and R07, the evidence spread | the two charts above, as a spread | DV15a-7 | No drawing crosses the gutter; one red on the spread; rows aligned across the gutter where the bars face the table |
| SO-15a-6 | R08, the two routes | `comparison-cards`, from S91 | Rule 14.137; DV15a-8 | Same fields in the same order; the never-held hearing named in words; no red, no ink by option; no grid |
| SO-15a-7 | R09, what remains after the bills | `big-number`, from S01, with its table | Rules 14.85, 14.133; DV15a-9 | 20 set large in the text's ink; the three shares on the 0 to 100 track; table's remainder under a hairline; no red |
| SO-15a-8 | The worked example's data file | a dataset and sidecar of kind illustrative | DV15a-10, Q15a-1 | Every report chart reads it; the arithmetic holds (100 = 40 + 35 + 25; 100 = 35 + 45 + 20); the routes count 5 and 4 steps on every page |
| SO-15a-9 | P01, the explainer's chart | `ranked-bar`, from S03, on a derived file of the EAC's six counts | Rules 13.6, 13.7, 14.6, 14.15; DV15a-11 | Six bars in the types' own order; counts match the derived file (EAC with New Mexico and Louisiana, DV15a-15); title agrees with the bars; Finding with three six-part sources and the check date; Louisiana's note; Massachusetts's bar in the text's ink, no red |
| SO-15a-10 | P01, the explainer's tracker | `step-tracker`, from S62 | Rule 14.88, DR-108, DV15a-14 | Six steps; an invented bill number from Rule 11.1's range with Illustrative; a check date; no grid, no "Stage" words |
| SO-15a-11 | The data slide | S04 (`dumbbell`), or S58, or V5's chart redrawn | DV15a-3, DV15a-12 | Drawn at the area's width ÷ 2.8; ticks 36 px or more; source line and notes placed; no red and blue together |
| SO-15a-12 | Print color for every printed chart | the design director's CMYK values | DV15a-13 | `chart_cmyk_check.py` passes items 3 to 6 on the final values; items 7 to 10 confirmed on the press proof |

## Done

- **Item 1, rulings on every chart, number and diagram:** DV15a-1 (shared rules), DV15a-2 and DV15a-3 (print and slide scales), DV15a-4 to DV15a-9 (pages 03, 06, 07, the evidence spread, 08 and 09), DV15a-10 (one data file), DV15a-14 (the explainer's tracker). Posted 20:52 UTC, inside the 40 minutes.
- **Item 2, the two recommendations:** the explainer's chart takes the EAC's real counts as six bars (DV15a-11, outcome 20:55 UTC); the data slide takes S04, or S58 if Rule 01.9's count needs it (DV15a-12).
- **Item 3, print color:** every chart token print can use, with source values and a preview conversion, under "Contracts"; the conditions that must hold in CMYK in DV15a-13; the check script for the design director's final values.
- **Item 4, the sign-off list:** SO-15a-1 to SO-15a-12 under "Contracts".
- **DV15a-15 (coordinator's request, 22:19 UTC):** today's counts, Louisiana as multi-party with its note, the three sources, Massachusetts's bar in the text's ink; figures and facts for the editor under "Contracts".
- **Section 7's quality bar for charts:** direct labels, the annotation layer, numbers on the grid and the source line's fixed place (DV15a-1 items 4 to 7), strokes and type in points tied to the baseline grid (DV15a-2), and the evidence spread (DV15a-7).

## Requests

- **Editor:** (1) the route's count is settled in your notes (5 and 4); (2) a fourth figure for page 03's rail (DV15a-4); (3) H.99011 and the six steps in your notes cover the tracker line (DV15a-14); (4) Rule 01.9 counts states within chapter 25: the explainer, the poster's library and the letterhead all name Massachusetts, three examples in one state, against one in five at most.
- **Research lead:** your EAC count answers the explainer (DV15a-11). Two checks before it prints: whether any state changed its primary type after the file's April 2024 date (I name Louisiana from memory only), and where the District of Columbia's "plus D.C." in your F7 comes from, since the file I counted has no D.C. row.
- **Design director:** a baseline unit from 13 to 14 pt (DV15a-2); the choice between arrangements A and B of the evidence spread (DV15a-7); your CMYK values through `chart_cmyk_check.py` once converted.
- **Accessibility lead:** confirm DV15a-13 item 7 (chart words in print take Charcoal) on the design director's values, and that ticks at 8.1 pt meet your floor for chart labels.
- **Chat 15:** draw each new spec with `--widths` at the print width (DV15a-2) and read the check at that width; where a form faults there, the chart takes the next narrower column.

## Not fixed

| Code | Source | Where | What is wrong | Suggested fix | Why not made | Status |
|---|---|---|---|---|---|---|
| 15a-DV-1 | V5 data slide | chapter 25, data layout | Title says twelve years over a ten-year axis; red with Prussian on an election graphic | DV15a-12: S04, or V5's chart labeled and redrawn | This chat writes no spec or slide | For the design director and chat 15 |
| 15a-DV-2 | V5 explainer | chapter 25, explainer chart | Heading contradicts the bars; red on the bar while the step holds red; invented counts of real states | DV15a-11: the EAC's six counts as a bar chart | This chat writes no spec or data file | For the design director and chat 15 |
| 15a-DV-3 | Preview check | print, all charts | Secondary ink 3.95 to 1 and Verdigris group 2.79 to 1 on uncoated Newsprint in the preview | DV15a-13 items 7 and 8 | Preview only; the proof and the accessibility lead decide | Open |

## Tested

- `$DV/v5_chart_svgs.py` (run about 20:40 UTC, `python3 -I` over `v5-src/v5.html`): printed the data slide's and the explainer's SVGs; F1 and F2 read from their coordinates.
- `$DV/chart_tokens.py` (run about 20:42 UTC): resolved every chart color token to its source value.
- `$DV/chart_cmyk_check.py` on the sRGB values (run 20:43:44 UTC): no failures; sequential smallest gap 11.2 L*, magnitude 14.8, diverging ends 28.4 and inner steps 15.8 apart in CIEDE2000.
- The same script through `GRACoL2013UNC_CRPC3.icc`, relative colorimetric with black point compensation (run 20:43:50 UTC), and perceptual (run 20:44:56 UTC). Its relative output, condensed:

```
sequential onNewsprint L*: 81.3, 71.3, 61.6, 52.5, 43.7   smallest gap 8.8, order holds
sequential onCharcoal L*: 34.5, 39.8, 47.9, 62.4, 72.2    smallest gap 5.3
magnitude onNewsprint L*: 82.7, 69.6, 46.8, 36.1          smallest gap 10.6, order holds
magnitude onCharcoal L*: 34.0, 39.8, 69.6, 81.7           smallest gap 5.9
diverging onNewsprint L*: 37.9, 65.0, 83.7, 72.2, 46.5    arms hold; ends dE00 20.3; inner 13.9; step4 vs midpoint 11.3
subject 6.38 to 1; context 3.34; secondary 3.95 (under 4.5); point 2.51; group 2 2.79 (under 3); group 3 5.09
gridline dL* -12.4 vs ground; track -5.0; midpoint -4.1; band +5.4
red: nearest other ink dE00 28.4; hue 24.4 deg (27.5 in sRGB); chroma 60.5
group 1 vs group 3: dE00 13.0, dL* 6.1
FAILS: secondary below 4.5 to 1 on Newsprint; categorical group 2 below 3 to 1 on Newsprint
```

  The perceptual intent gave the same two failures, with the gridline 10.1 L* and the track 3.6 L* from the ground, and the Verdigris group at 2.62 to 1, which is why I rule the relative intent. Full outputs: `$DV/chart_cmyk_check_srgb.txt`, `$DV/chart_cmyk_check_crpc3_relative.txt`, `$DV/chart_cmyk_check_crpc3_perceptual.txt`.
- `$DV/k_only_match.py` (run 20:48:29 UTC): the black-plate values under "Contracts".
- `$DV/eac_count.py` (run 20:54:14 UTC, `python3 -I` over the research lead's downloaded `Primary_Types_and_Laws_by_State.xlsx`): 50 rows; Closed 10, Partially Closed 9, Partially Open 4, Open to Unaffiliated 7, Open 15, Multi-Party 5; Massachusetts under Open to Unaffiliated; no D.C. row.
- `$DV/eac_count_today.py` (run 22:20:01 UTC): the EAC file with New Mexico moved to Open to Unaffiliated gives Closed 9, Partially Closed 9, Partially Open 4, Open to Unaffiliated 8, Open 15, Multi-Party 5 (total 50); with Louisiana also moved, 9 and 4. Both match the research lead's script. I did not read the two state laws myself; their facts are the research lead's reads.

## Not tested

- No chart was drawn: this chat runs no kit build, so no spec named here has been checked at its print width.
- No press proof exists; every CMYK figure is a screen simulation through the profile.
- The design director's own conversion, which may differ in intent or settings from my preview.
- Form code was read only where named: `forms/ranked-bar.js` (its scale ends at the largest value), `forms/comparison-cards.js` (its header), and `kit-build.js` line 456 (`show` lists the parts a spec prints, so a printed title can be left out). The other forms named here were read through chapter 14's rules and the README, not their code.
