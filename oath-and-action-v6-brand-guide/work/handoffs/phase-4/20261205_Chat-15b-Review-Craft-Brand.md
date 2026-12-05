# Chat 15b review: craft and brand (CR, BR)

Written December 5, 2026, 03:58 to 04:16 UTC, by the craft and brand reader of chat 15b. I read the work as the design director would if he had never seen it, with the creative director's brand knowledge. Sources: the kit's proofs in `work/build/exports/phase-4/20261205_*`, V5's twelve pages, chat 15a's comps, and the shared capture set of the page of record (`c15b/main/guide.html`, tip 2a2ee033). No browser was opened.

## 1. Score

**3 of 5.** The exported book and print pieces mostly hold at twice size and clearly pass V5 as a system. But the guide's own plates carry six faults a reader sees at once: a key stand-in, two lines of type printed over each other, clipped labels, a promised table that is missing, a view cropped short, and drawings that disappear on the Charcoal stage. The spreads also miss shared lines in three places.

## 2. Must fix

**CR-M1. Rule 24.12's failure drawing prints a key stand-in.**
- *Where:* `s-24-12-failure`, every width and both stages. Source: `phase4_ch24_build.py`, lines 441 and 442.
- *What is wrong:* the drawing reads "⟦R.24.12.fail_tagline⟧". The editor's module holds `'fail_tagline': 'A country that answers to the people.'` (line 1363) as a string, but the build only takes a list or tuple, so it falls back to the stand-in. The strict build passed with it.
- *Fix:* wrap a string in a list (`t = [t] if isinstance(t, str) else t`), so the drawing reads "A country that answers to the people.". Make the chapter generator's check fail on any "⟦" in its output.
- *Owner:* the design director. The main session may add the same test to the strict build.

**CR-M2. Rule 24.8's correct plate prints a head over its text.**
- *Where:* `s-24-8-correct`, page 5 in its photograph form, every width. Renderer: `report-page.mjs`, R05's photograph form. Words: `phase4_ch24_words.py`, page 5's first head.
- *What is wrong:* the first column's head, "The hours a service keeps shape her day", takes two lines. Its second line, "keeps shape her day", prints on top of the body's first line, "Her question asks who sets". This is a correct application.
- *Fix:* the editor writes a head that fits the column on one line, as the spec's "one-line H4 head" requires (for example "Hours shape her day"). Engineer R's renderer either moves all three columns down one unit when a head takes two lines, or faults the build when a head overlaps text.
- *Owner:* the editor, and Engineer R.

**CR-M3. Rule 24.13's correct plate shows less than its caption says.**
- *Where:* `s-24-13-correct`. The view's crop is in `plates/a44.json`.
- *What is wrong:* the caption reads "Page 18's first two records and their sources, at true size." The frame shows only the kicker and the headline, and the crop runs about 4 px under "comes from.".
- *Fix:* extend the view's crop down to the table's second row on page 18, about 290 pt, with one unit of room. Otherwise the editor's caption names only what the frame shows.
- *Owner:* Engineer R, or the editor.

**CR-M4. Rule 25.7's correct plate promises a distance table that is not drawn.**
- *Where:* `s-25-7-correct`. `phase4_ch25_build.py`, line 260, places only `('A48', ['poster'])`. Words: lines 636 to 638.
- *What is wrong:* the caption reads "The poster with its distance table: each line's size and the distance it reads from.", and the alt reads "beside a table of sizes". The plate holds no table: its HTML has no `<table>`, and neither does its SVG. The specs call for "P06 with the distance table" (`20261201_Chapter-24-25-Specs.md`, line 811), and the sign scale sits at line 628.
- *Fix:* draw the sign scale's table beside the poster: each style with its size in points, its cap height in inches and its distance under the ADA 703.5.5 benchmark. Board 3 needs this table for 15a-DD-1.
- *Owner:* the design director. If the table is not drawn, the editor cuts the claim from the caption and the alt.

**CR-M5. On the Charcoal stage, the booklet drawings lose their dark pages and their numbers.**
- *Where:* `s-24-3-correct`, `s-24-4-failure` and `s-24-7-failure` in `charcoal-1x/1440` and `390`. Source: `phase4_ch24_build.py`.
- *What is wrong:* `s-24-3-correct` loses all twenty page numbers and the dark pages 4, 14 and 20. `s-24-4-failure` loses the two facing dark pages, which are the very fault it shows. `s-24-7-failure` loses the opener's edge.
- *Fix:* set each booklet drawing on its own Newsprint card, as `s-24-4-correct` already does. Or draw the numbers in the stage's text token, and keyline the dark pages in the stage's border token.
- *Owner:* the design director.

**CR-M6. Rule 25.6's failure drawing clips its labels.**
- *Where:* `s-25-6-failure`, at 1,440 and 390 px. Source: `phase4_ch25_build.py`.
- *What is wrong:* both labels read "PART". The drawing's box cuts off "Party A" and "Party B" (D4-1117), so the failure reads as a build fault. The drawing's frame also stops short of the failure bar above it.
- *Fix:* widen the drawing's viewBox, or set the labels inside the plot. Run the frame the plate's width, as the other failure drawings do.
- *Owner:* the design director.

## 3. Should fix

**CR-S1. Page 3, the findings row.**
- *What is wrong:*
  - The heads take one, two and two lines, so column 2's text starts one line, 22 px at 1x, above columns 1 and 3.
  - Column 1 breaks "9 / p.m.".
  - The lower 180 px of the page is empty while page 2 runs to 915.
- *Fix:*
  - Engineer R's R03 gives every head a two-line slot, so each body hangs from one line.
  - The editor recasts the head "Open while Maria T. is free" (15-CD-1).
  - The editor puts a no-break space before every "a.m." and "p.m." in both words modules.
- *Owner:* Engineer R, and the editor.

**CR-S2. Page 9 promises parts that later pages skip.**
- *What is wrong:*
  - Page 9 says "Every chart that follows has these parts in this order."
  - Page 12 has no evidence line, the only chart page without one.
  - Pages 10, 12 and 13 skip the measure line or the reading guide.
  - Page 11's reading guide, "The lanes name who acts at each step, and you can take part at steps 2 and 3.", describes page 10's drawing.
- *Fix:*
  - The design director adds page 12's evidence line in R08, in the chart label's row.
  - The editor moves the lanes sentence to page 10 as its reading guide.
  - The editor recasts page 9's promise to match what the pages do.
- *Owner:* the design director, and the editor.

**CR-S3. The figure spread, pages 12 and 13, misses its shared lines.**
- *What is wrong:* page 13's headline is set at the raised size and page 12's at the standard size. The decks therefore sit at 235 and 264 px against 257 and 286 px, and the chart labels at 325 against 347 px, one unit apart across the gutter. Pages 6 and 7 share their lines.
- *Fix:* set both heads at one size.
- *Owner:* the design director, in T15 or R08, and Engineer R.

**CR-S4. The booklet map's page numbers run together.**
- *Where:* page 2, and `s-24-4-correct`.
- *What is wrong:* the two-digit numbers run together ("1011", "1213", "1415"). At 2x the gap between them is about 4 pt.
- *Fix:* set the numbers smaller, number only each spread's first page, or widen the boxes.
- *Owner:* Engineer R.

**CR-S5. The explainer's front, around the tracker.**
- *What is wrong:* the chip after "H.99011" sits 6 pt after it but about 3 pt before "Step 2 of 6". The line "The back counts states…" sits one tight unit over the tracker head, about 8 px from its baseline to the head's cap at 1x.
- *Fix:* give the chip equal space on both sides, or set a middle dot before "Step". Add one unit above the tracker head.
- *Owner:* Engineer P, in `print-piece.mjs`.

**CR-S6. The explainer's back splits its source line across the columns.**
- *What is wrong:* the source line flows across two columns and breaks between "Retrieved" and "December 1, 2026.". The right column then opens beside the Louisiana note as if it were a new item.
- *Fix:* break the source by item, or keep each retrieved date with its source.
- *Owner:* Engineer P, with the editor.

**CR-S7 (15-MS-2). The poster's "Bring a question" block sits on no shared column.**
- *What is wrong:* the label does share "Meeting Room"'s baseline: both end on pixel row 2,559 of the poster proof. The fault the eye sees is the column. The block starts at x 1,171 px (878 pt, column 7), under nothing. The agenda starts on columns 1, 5 and 9 (130, 822 and 1,516 px).
- *Fix:* move the block to column 5 (616 pt), so its edge lines up with "7 p.m. Your 90 seconds". Keep at least one 24 pt gutter after "Meeting Room".
- *Owner:* Engineer P.

**CR-S8 (15-MS-1). Slide 2's foot, and its doubled numeral.**
- *What is wrong:* slide 2's foot reads "Oath & Action · 02 Who it leaves out", while slide 3's reads "02 Who it leaves out · 5 of 12". Slide 2 also prints "02" in its header and again as the section numeral, about 70 px below.
- *Fix:* both feet read "02 Who it leaves out · n of 12". Drop one of the two "02"s.
- *Owner:* the editor, then Engineer P rebuilds A47.

**CR-S9 (DD15-8). The editor's hyphenation lists reach no renderer.**
- *What is wrong:* `--page-words A44` printed no `hyphenation` key on the page of record, so `soft_hyphens()` gets an empty list. Chapter 25's `HYPHENATION` is a copy of chapter 24's, and neither `phase4_ch25_build.py` nor `print-piece.mjs` reads it.
- *Fix:* the working tree at 04:13 UTC already adds the key to `a44()` (not reviewed). Engineer P wires the list for A45 to A49, or Rule 25.x says the pieces never hyphenate. Chapter 25's module imports chapter 24's list instead of copying it.
- *Owner:* the design director, Engineer P, and the editor.

**CR-S10. Captions say "at true size" where the frame is reduced.**
- *What is wrong:* at 1,440 px, `s-24-5-correct` draws at about half size, `s-25-3-correct` at about 0.43 and `s-25-4-correct` at about 0.88. At 390 px every page frame draws its words at about 3 to 6 css px (`s-24-2`, `s-24-4`, `s-24-5`, `s-25-3`), and no legend line shows the reduction (DR-378).
- *Fix:* keep "at true size" only where the frame is 1:1 at 1,440 px, and add DR-378's legend line where a frame shrinks.
- *Owner:* the editor, and the design director.

**CR-S11. The color table breaks apart on a phone.**
- *Where:* `s-25-2-correct` at 390 px.
- *What is wrong:* each RGB triple and each CMYK value breaks one number to a line ("220, / 217, / 210"). The head splits as "C / M Y K". The notice "Scroll the frame sideways" shows while the table wraps instead of scrolling. These are the values Dustin approves by name (DR-356).
- *Fix:* keep each value whole with no-break spaces, and let the table scroll in its frame.
- *Owner:* the design director.

**CR-S12. The preflight table says "1 pages".**
- *Where:* `s-25-9-correct`, the letterhead's and the poster's rows.
- *Fix:* print "1 page".
- *Owner:* Engineer P, in `preflight_summary.py`.

**CR-S13. Labels stack at the head of pages 10, 11 and 13.**
- *What is wrong:* the evidence line sits 22 px under the kicker's chip. Page 10 adds the "Illustrative data" chip on the same line, so three labels fall within 30 px.
- *Fix:* add one unit between the kicker and the evidence line, as pages 3, 6, 7 and 9 already have.
- *Owner:* the design director.

**CR-S14. Mark drift.**
- *What is wrong:* page 10 keys the four steps in black squares, while page 12's cards number the same steps in plain figures (S103). Slide 3 sets its evidence line right-aligned on the header row, while the report and the explainer set it left, under the kicker.
- *Fix:* one numeral key for one meaning, and one place for the evidence line.
- *Owner:* Engineer P, in S103 through `ch24_25_chart_specs.py` and in `slide-deck.mjs`.

**CR-S15. Page 7's free-hour marks are the faintest ink on the page.**
- *What is wrong:* Maria T.'s two free-hour squares carry the page's point, and they print in the light fill (RGB 161, 162, 163), which measures 1.81 to 1 on Newsprint. Informative marks need 3 to 1, and no words on page 7 give her hours.
- *Fix:* a Charcoal keyline on the free squares, or "7 to 9 p.m." as a direct label.
- *Owner:* Engineer P (S109), with the data lead's sign-off. The accessibility reader rules.

**CR-S16. Page 19's lockmark stops short of the measure.**
- *What is wrong:* in the L6 strip, the lockmark's right edge falls at 548.25 pt, against the foot rule's 551.6.
- *Fix:* fit the lockmark's ink to the measure.
- *Owner:* Engineer R.

**BR-S1. The pillar line drops its arrows.**
- *Where:* page 20 and the poster's top line.
- *What is wrong:* both read "Explain · Track · Connect · Act". The locked element, and the guide's own table of locked lines, read "Explain → Track → Connect → Act": the arrows give the order.
- *Fix:* set the arrows (Inter carries "→"), keeping them `aria-hidden` as the middle dot is now. Otherwise Dustin records that a set line may use the middle dot.
- *Owner:* the editor (page 20's `pillars` and the poster's line), with `rp-sep` in Engineer R's renderer and Engineer P's renderer.

## 4. The named places

1. **15-MS-1:** confirmed; the fix is CR-S8. **15-MS-2:** the shared baseline is confirmed (row 2,559). The fault the eye sees is the column; the sharpened fix is CR-S7, and the row closes once the block moves. **DD15-7:** close as declined. S110 runs across the page (DV15-18). The March 3 row sits at about 347 pt, against page 12's "4" on 462. Landing it there would push the axis from about 519 pt to 634 pt, and the source past the foot at 726 pt. **DD15-8:** confirmed and wider than registered, since chapter 25's list is read by nothing (CR-S9).
2. **The phone (9):** no plate is wider than its column at 390 px (350 css px) or at 360 px (328 css px), so there is no sideways scroll. Words are unreadable in reduced frames (CR-S10) and in `s-25-2`'s table (CR-S11). M1, M2 and M6 show at every width.
3. **Locked identity and red (10):** all checked:
   - The L3 on the cover and the poster comes from the print master (DR-210). The L7 masthead is on the explainer, and the L6 strip on page 19 (CR-S16).
   - The crop of B bleeds off the right and bottom in Charcoal. The back cover's tagline and reader promise are exact; the pillar line is BR-S1.
   - The poster's hinge headline sets B in Charcoal, as Rule 04.3 allows when the step holds the red. Page 15's hinge divider is Charcoal.
   - Every spread carries one lockmark. Each view carries one working red: page 16's band inside the brief, and the ask bands on the explainer and the poster. No red sits on Prussian (page 8 and slide 1 checked).
   - The pillar icons come from the `civic-line-v6` masters (`report-page.mjs`, line 563).
4. **Rule 05.1 on chapter 25 (11):** Newsprint measured with `export_checks.share()`: the explainer's front 91.1 and back 89.2, the poster 90.1, slides 2 and 3 92.99 and 92.7, the tent flat 92.9 and standing 91.1. Every light piece is over the 85 ceiling. Red: 1.66 on the explainer's front, 0.77 on the poster, and under 0.1 on the rest. Slide 1 is Prussian (92.4), and the letterhead White (97.6). No light piece holds a second dark panel. See For Dustin.
5. **V5 against Edition 06 (13):** as a system, Edition 06 is far beyond V5, and well beyond chat 15a's comps.
   - *What is better:* three acts with dark openers, scale beats (20 and 0, 5 and 4, 10 and 12), a case-study spread on six shared lines, a route drawn at full page, a page for the ask and one for the follow-through, the rail, and honest labels. V5 is one page repeated twelve times. Pages 1, 4 to 8, 14 and 16 read as the work of a strong studio.
   - *What falls short:* the book is not yet the even, top-firm finish Dustin asked for. Page 3's ragged findings, the misaligned figure spread, the label stacks, and page 11 (tidier than V5's page 7 but no more striking: a smaller chart with more dead space) hold it back. In chapter 25, the poster's largest element is a placeholder, and the guide's own plates carry M1 to M6. A top firm would ship none of those.
6. **Board 3 (16):** it should show:
   - the eleven views at true size, beside V5's twelve at the same scale
   - each print piece at a stated fraction, with 1:1 crops of the poster's headline, date block and agenda
   - `s-25-2`'s CMYK table, legible, for Dustin's word by name
   - the poster headline and both tent faces against ADA 703.5.8, beside the Inter 700 +0.03 em option at true size (15a-DD-1)
   - pages 8 and 14 side by side for DD15-6
   - the five rows that wait on a printed proof.

**Drift, marks.**
- The Illustrative chip, the evidence label, the ask card (red band with a Charcoal keyline), the rail's "See page" and "Note" entries, and the source lines read as one system across chapters 24 and 25.
- The lockmark uses its dot master at small sizes and its line master at large ones.
- Two drifts: the numeral keys and the evidence line's place (CR-S14), and the pillar line (BR-S1).

## 5. For Dustin

1. **Rule 05.1 on chapter 25's pieces.** DR-409 rules only on the twenty pages, and every light piece in chapter 25 measures 89 to 93 percent Newsprint. Red sits under the 1 percent floor on the poster, the slides and the tent. I recommend extending DR-409's reading by name: measure and report each single-sheet piece, hold it to no second dark panel and to red at 5 percent at most, and waive the Newsprint ceiling, as DR-409 does for text pages. Rule 25.x would say so. Add no ink only to meet the figure (DR-271).
2. **The poster's photograph placeholder.** It fills about a quarter of the poster, the same gap the studio faulted in V5 (a black box where a photograph should be). I recommend a commissioned photograph before the poster ships. For board 3, a second form with no photograph, where the type rises into the space, so the specimen reads finished.
3. **15a-DD-1.** The poster's headline and both tent headlines are set tight in Inter Tight 800, next to tracked Inter lines. A sign therefore speaks in two voices, and its largest line is the one set under ADA's spacing benchmark. I recommend that board 3 shows the Inter 700 +0.03 em form for sign headlines, as the row proposes.

## 6. Tested

- The twenty proofs as eleven spreads at 1x, with 2x crops of pages 1, 2, 3, 16 and 20. A3x crop of the poster's B. Page 11 beside V5's page 7. V5's contact sheet and chat 15a's comps contact sheet.
- Both faces of A45, A46, A47's three PNGs, A48 at a third of size with 1:1 crops, and A49 flat and standing.
- The capture set:
  - every plate at Newsprint 1x 390 px
  - the 22 correct plates at Newsprint 1x 1,440 px (at 0.55)
  - Charcoal 1x 1,440 px, three of four sheets (at 0.4)
  - 2x 390 px for `s-24-2`, `s-24-5` and the opener
  - a 2x 1,440 px crop of `s-24-8`
  - plate widths at 360 px and 390 px, from `index.json`.
- Measured:
  - Rule 05.1's shares on chapter 25's proofs, with the kit's `share()`
  - the poster's block edges and baselines
  - page 13's March 3 row
  - page 19's L6 strip against the foot rule
  - page 7's light fill against Newsprint (1.81 to 1).
- Read:
  - the stand-in's search in `guide.html` (one: `⟦R.24.12.fail_tagline⟧`)
  - `s-25-7`'s plate HTML
  - `--page-words A44`'s keys
  - the hyphenation path in both generators and the three renderers
  - Rules 04.3 and 05.3 in the page of record.

## 7. Not tested

- No browser was opened. Whether a reduced frame scrolls at true size in a live page is the accessibility reader's to see.
- Not viewed: the 1,024 px captures, the 360 px pictures, Charcoal at 390 px, the fourth Charcoal sheet, the whole-rule captures, and 2x at 1,440 px except `s-24-8`.
- The PDFs, the `.pptx` and the press files were not opened for craft; I read the proofs only.
- The ADA 703.5 letter measures were not run (15a-AL-7 is the accessibility reader's).
- Plate bytes (named place 14) were not measured.
