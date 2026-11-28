# Chat 13b, data visualization lead's notes

Data visualization lead (oa-dataviz-systems-lead), chat 13b, started November 28, 2026 at 21:53 UTC (read with `date -u`), after the container's restart. The file keeps the chat's date. Work: the brief's section 3.8. Turn 1: rulings on the design director's Requests R-4 (chapter 22's charts) and R-8 (chapter 23's charts and figures). Turn 2, when Engineer S writes "Chapter 22 drawn" or "Chapter 23 drawn": sign-off by name, in numbered batches. Scratch: `/tmp/claude-0/-home-user-Dustin-s-Command-Center/8ef25629-e16e-52f8-8c11-3387b872b013/scratchpad/c13b/dataviz-lead/`.

## Where I am

22:41 UTC. Turn 3 done (23:31 UTC): every batch ships on the editor's words. Turn 2 done: sign-off SO-1 to SO-7 (below), every chart and figure signed off on the exports and the plates, the word faults listed under Requests for the editor's turn. Turn 1, 22:10 UTC: rulings done. Read the role file, CLAUDE.md, the brief (sections 1, 2, 3.8, 4), the design director's notes (R-4, R-8), the specifications file (sections 0, 1, 2.5 to 2.8, 3, 6, 8 to 14), the research lead's F2 to F8, the accessibility lead's AL-38 to AL-52, DR-52 to DR-61, DR-64, DR-255, DR-211, DR-268, DR-291, DR-308, D3-489, Rules 01.9, 06.2, 06.3, 08.2, 11.2, 13.1, 13.6, 13.8 and 14.141, the specs of S17, S19, S20, S24, S28, S29, S62, S84 and S95 and their data files. Measured the kit's own drawings in Node and the stills' source block in one Chromium (Tested). Rulings below; turn 2 waits for Engineer S's "Chapter 22 drawn" or "Chapter 23 drawn".

## Rulings

Every measure here is the chart kit's own drawing, made in Node with no browser: `K.draw` on the spec and its rows, the kit's `check_drawing`, the kit's `K.figure` for the source block and the kit's metrics (`K.wrap`, `K.measure`, advance widths without kerning) for line counts, as the design director measured with `chart_parts()` (scripts in my scratch: `measure.mjs`, `card.mjs`, `fig.mjs`, `lines.mjs`). Every figure was read again by script from its data file today (Tested). A ruling binds the drawing, the figure, the source line, the measure and the labels; the words around them stay the editor's, and the layout the design director's.

### R-4: chapter 22's charts

**DL13b-1. S28 in the Substack post (A26), the post's still.** Allowed, in this form:
- **Form and ground.** S28's sparkline as `K.draw` draws it on Newsprint, its phone arrangement (the kit draws it under 480 px), nothing redrawn, no figure retyped. Its words in the drawing are the kit's 15 px sentences, which take every figure from the data.
- **Drawn width: 327 px, not 343.** The still's smallest word is its source line at 13 px. Substack serves one picture to every column, so the word draws at 13 times the column over the drawing's width. At 343 px it reads 27.6 px in the 728 px column, 13.6 at 358 (a 390 px window), 13.0 at 343 (375) and 12.4 at 328 (a 360 px window, the studio's narrowest phone in Rule 08.2's feed test and chapter 20's frames). At 327 px it reads 28.9, 14.2, 13.6 and 13.04: 13 px or more at every width the studio checks (Rule 06.3, AL-42). The kit draws S28 at 327 px with 0 faults on Newsprint and Charcoal, 151 px tall, as at 343; only the first sentence rewraps ("ran" moves to the second line), and every figure stays.
- **What the picture holds.** The drawing, then the kit's own figure foot under it: `K.figure`'s `div.oac-src` whole (its hairline, the source line with its "Source:" label, and the credit "Chart: Oath & Action"), set by `kit.css` on the ground's tokens. The picture holds no mark of ours, so the credit is the line that says who drew it; it is the kit's element, not a new one. No title, measure line, reading guide or notes in the pixels: they are live text. No lockmark: a still inside one of our applications follows A21's still (DD12b-R1), and DR-291's 16 px lockmark stays with the kit's own stand-alone files.
- **Height and the 1:1 limit.** 151 + 20 + 1 + 10 + 5 lines of 18 + 4 + 18 = 294 px at 327 by the kit's metrics. Measured in one Chromium (22:09 UTC, Tested): the source line sets in five lines, and the block runs 298 px with the drawing inline (4 px of line box under it) or 294 px with the drawing set `display:block`, as A21 sets the kit's drawing: 0.90 to 0.91 of its width, under Substack's 1:1 limit. Seven lines would not pass, so `check-dimensions.py`'s "no taller than wide" (`substack.post_chart`) stays the check of record.
- **Export.** 1,456 px wide, the 327 px page captured at a device scale of 4.4526, about 1,309 px tall (1,327 with the drawing inline; its height as drawn goes in the name); opaque Newsprint. The smallest word lands at 57.9 px in the file (AL-42 asks 53).
- **Live text, in the kit's figure order, word for word from S28's spec and sidecar:** the evidence line ("**Finding** · Documented: Census Bureau counts of employers and their payrolls"); the title as Heading 3; the measure line; the reading guide (`reading_guide`, whose last sentence says the two lines take their own scales, so the two heights do not compare: a reader of two stacked sparklines needs it); the image at Substack's normal size; the caption, the source line word for word as the image prints it, then the table link (AL-42, Rule 14.13). Note 2 prints in the paragraph after the chart, word for word: "County Business Patterns counts only places with paid employees, so groups run by volunteers alone are left out. Membership and volunteering lie outside the series."
- **Alt text.** S28's spec alt, word for word (287 characters): it names every figure the drawing prints.
- **The maker must not:** draw it wider and scale it down; set it at Substack's large or full width; crop it in Substack's editor; let it serve as the post's share image or thumbnail (every post sets A27's card, since Substack's 9:16, 1:1, 16:9 and 3:2 crops and its smart crop would cut the drawing from its source line); name the count without "with paid staff"; or let the post's words read it as membership, volunteering or taking part in civic life, which the series leaves out.

**DL13b-2. S29 in the working email (A29), light and dark.** Allowed, in this form:
- **Form and grounds.** S29's area as `K.draw` draws it, on Newsprint for the light treatment and on Charcoal for the dark twin (chart tokens exist on both grounds, D2-136), each the kit's own drawing on that ground, never a recolored copy. Opaque grounds, the cell's own color (AL-30 b).
- **Drawn width: 327 px, not 343.** The smallest words are the ticks and the source line at 13 px. The email's image draws at 552 px on a desktop, 343 px at 375 with the phone query, and 327 px at 375 where an app strips the query and keeps 24 px of padding (specs 6.1). At 343 px the words read 20.9, 13.0 and 12.4 px; at 327, 21.9, 13.6 and 13.0. The kit draws S29 at 327 px with 0 faults on both grounds, 338 px tall: it keeps the scale's six ticks (0 to 500,000), the area's label, both labeled values ("401,373 in 1998", "91,350 in 2023") and the years 1998 and 2023, and drops the four middle year ticks (2003 to 2018), the kit's own narrow arrangement, which the guide draws at its 326 px column.
- **What the picture holds.** As DL13b-1: the drawing and `K.figure`'s `div.oac-src` whole under it. 481 px by the kit's metrics; in Chromium the source line sets in five lines on both grounds, 481 px with the drawing as a block (485 inline). The source line reads in the secondary ink on each ground (rgb 78, 83, 91 on Newsprint; rgb 163, 161, 156 on Charcoal, computed in the page).
- **Export.** 1,104 px wide (twice the 552 px column), the 327 px page at a device scale of 3.3761, about 1,624 px tall; the Charcoal twin the same size. The smallest word lands at 43.9 px in the file.
- **Live text, word for word from S29's spec and sidecar:** before the image, the evidence line, the title, the measure line and the reading guide; after it, the source line word for word as the image prints it (so images off loses nothing, AL-28; read from the same sidecar, never retyped), then the table link. The lead story's words carry note 2's qualification: the count leaves out freelancers, the self-employed and newsrooms in other industries, among them news sites that publish only online.
- **Alt text.** S29's spec alt, word for word (204 characters).
- **The maker must not:** call the count journalists, reporters or newsroom or news jobs (it counts every paid employee of newspaper publishers, print and online, in mid-March, and leaves online-only news sites out); draw it wider and let the mail app shrink it; or swap in the light picture on the dark ground by recoloring.

**DL13b-3. No chart or figure on Substack's identity parts.** The share image (A27), logo, wordmark, cover, email banner and welcome image carry no chart and no figure: Substack writes their alt (AL-43), and the share card has no room inside its safe square for a source line. A figure on any of them needs a source line beside it, so none goes there.

**DL13b-4. S20 in the welcome words, if the editor uses it (F8).** In words only, with every part: "householders under 35", "37.0 percent in 2025", "up 2.0 points from 2015", "still the lowest of five age groups", that the figures are survey estimates, the U.S. Census Bureau's Housing Vacancy Survey, and that the 2025 average leaves out October 2025, when no data were collected. The rise passes its margin (2.0 points against 0.78, `census-hvs-homeownership-by-age-moe.csv`), so the words may state it (DR-64). Never "young people" or "young Americans": the measure is householders. Welcome words can run without a figure.

### R-8: chapter 23's charts and figures

**DL13b-5. S95's card on Instagram (A34).** Allowed, in this form:
- **The kit's own card, placed.** The PNGs `oa-chart.mjs build s95 --grounds newsprint` writes at true pixels, 1,080 by 1,350 and 1,080 by 1,080, copied under the studio's names byte for byte: never re-rendered, scaled, cropped, composited or overlaid in the file (Rule 14.141, DR-268). The kit draws both crops with 0 faults; every word is 36 px or more; the title sets at 56 px on the portrait and 40 px on the square; the 96 px sign-off sits at x 920, y 1,190 on the portrait.
- **The portrait for Instagram.** On the portrait every word sits between x 64 and x 1,016.6, inside the profile grid's centered 3:4 box (x 34 to 1,046), so the grid's cut keeps every word. A square in a 3:4 grid cell keeps only x 135 to 945; S95's square sets its words from x 64 to 1,016.6, so that cut would take the first words of the evidence line, the title and the source line, the axis's numbers, "Massachusetts 96" and "All states together: 318". So Instagram posts the portrait. The guide shows the square as the kit's approved second crop for a feed that shows a square whole, and its plate line says why Instagram takes the portrait. The grid's cut is the studio's reading of a reported 3:4 (`instagram.grid`, unconfirmed); if a live check shows Instagram keeps squares whole in the grid, this part reopens.
- **The grid (A32)** shows S95 once, as the portrait: one finding, one post. S95's card has no Charcoal foot band, and the grid's frame never adds one to make the row line up.
- **Words.** The post words are S95's `card.post`, word for word (267 characters). The alt pair is the editor's, under AL-45, and names only figures the card prints: 652, 96 and 318, the axis's 0 to 600, and the 50 dots.

**DL13b-6. The one-figure cards (A33), A01's approved layout.**
- **S17 on X.** Figure "274"; counts "public laws the 118th Congress enacted in 2023 and 2024" (read from `congress-gov-laws-by-congress.csv`). The context names its set in years, since the card draws no chart for "charted" to point at: "The fewest of the ten Congresses from 2005 to 2024" (or words to that effect from the editor, with the set and its years). The band's short source line holds the publisher, the record, the period and the one qualification that matters, in the spec's own words: "Library of Congress, Congress.gov, laws by Congress, 109th to 118th Congress (2005 to 2024). A count of laws, short or long." It runs three lines at 36 px in the band's 824 px (746, 745 and 635 px by the kit's metrics). D3-489 applies, since a reader ties a Congress to its majorities: the figure and every word that marks the 118th take the text's ink, as A01's figure does; B in the hinge headline stays the one working red. Must not: "fewest ever", "least productive" or any word on a Congress's work the count cannot carry (it says nothing of a law's length or reach); party names or majorities; the 119th's partial 138 set beside complete counts. The figure is also the fewest of all 26 complete Congresses in the file from 1973; the card claims only the ten.
- **S84 on Threads.** Figure "30"; counts "states and DC with a minimum wage above the federal $7.25 on January 1, 2024"; context "Up from 14 states and DC on January 1, 2010" (`dol-state-minimum-wage-classes.csv`: 31 above with DC in 2024, 15 in 2010). Never "31 states" (the kit's panel counts put DC among the 31), never "30 states" without "and DC", and the 30 keeps its date. The card draws no map, so its short source line names the Department of Labor's table alone: "U.S. Department of Labor, state minimum wages, January 1, 2010 and 2024. Some state rates cover only larger employers." (three lines: 703, 782 and 583 px). The alt and the linked page carry S84's full line, the Census Bureau's boundary file with it. No state is named and the figure takes the text's ink.
- **Post words** carry the finding, the publisher and the period (AL-46), and the qualification where the limit allows: a sample for S17 runs 246 characters with its link counted at 23, inside X's 280.

**DL13b-7. S62's record as six slides and X's four squares (A35).** Allowed, in this form:
- **The drawing.** Chapter 11's step tracker, drawn by chapter 11's own code (`tools/ch11_marks.py`, read-only), as chapter 20's Track card draws it, with every fact read by script from S62's data file and sidecar. It is the guide's tracker carrying S62's record, not S62 redrawn: S62's own drawing runs 528 px tall at 343 and cannot go on a slide, and the kit is not edited. Plate lines name it so. No red in the tracker (S62's ruling (e)); B in a hinge headline stays the one working red.
- **States, on every slide and square:** the record as it ends. 1 Filed, done; 2 Hearing and 3 Committee vote, never happened (Rule 11.2's slash, the numbers kept); 4 First chamber, 5 Second chamber and 6 President, done. Slide 1 takes the two slashes; it is never "every step done" (specs 12.3's first row says so, and its later paragraph says otherwise). Slides 2 to 5 never mark a past step "now" or a later one "not yet": a reader who stops on slide 3 would read a bill that became law as waiting for the House (AL-50). The slide's own step is named in its words and keeps chapter 11's number ("Step 4 of 6" for First chamber); no step's mark changes to point at it.
- **Numbers that cannot clash.** The band's place words name the slide ("Slide 2 of 6"), and X's squares never say "Step 2 of 4": the four squares hold steps 1, 4, 5 and 6, and the tracker above them numbers them so. A square that prints its place says "2 of 4" of the pictures, never of the steps.
- **The facts each slide may print**, from `congress-gov-take-it-down-act-actions.csv`: filed in the Senate on January 16, 2025; on February 13, 2025, the Senate discharged its Committee on Commerce, Science, and Transportation by unanimous consent and passed the bill without amendment by unanimous consent, with no recorded vote; on April 28, 2025, the House passed it 409 to 2 (roll call 104) on a motion to suspend the rules, which needs two-thirds of those voting; on May 19, 2025, the President signed it, Public Law 119-12. Slide 3 says in words that the committee held no hearing and no vote (Rule 11.2: the words say what the slashes show). Slide 4 keeps "under a suspension of the rules, which needs two-thirds" with the count.
- **Slide 6.** S62's evidence label and grade line ("Finding", "Documented: the bill’s record on Congress.gov") above its title at 36 px, as S95's card sets them (Rule 13.1), the title word for word, and the band's short source line: "Library of Congress, Congress.gov, S. 146, actions, January 16 to May 19, 2025. The Senate passed it with no recorded vote." (three lines at 36 px: 731, 696 and 677 px).
- **Slides 2 to 5 and the squares** each print a date and a fact from the record, so each band carries a one-line record line beside the place words, "Record: Congress.gov, S. 146, 2025" (613 px at 36 px), so a slide saved alone keeps where its fact comes from. The `x-grid` view's 2:1 cut may drop the band; a tap opens the whole square and the post's words carry the publisher and period (AL-46).
- **The maker must not:** call the Senate's passage a vote (S62's source line: "with no recorded vote"), so the draft headline "A Senate vote & four months." cannot run; add a party split to 409 to 2 (S62's file holds none), or call the House's vote unanimous; mark any step in red.

**DL13b-8. The Instagram story (A36).** Allowed as a figure story, in this form:
- **No chart.** Two figures from S95 and nothing drawn: no dots, no axis, no redrawn dot plot. DR-268's 1,080 by 1,920 frame of S95's card would need a third crop in S95's spec, which this chat does not edit (Not fixed, DL13b-NF1).
- **Each figure with its measure and state:** "96" for Massachusetts and "652" for Mississippi, in the title's order, each with "sentenced prisoners per 100,000 residents" and "the end of 2023" in its line or the line they share (`bjs-imprisonment-rate-by-state.csv`). Both figures in one ink, one size and one weight; neither state nor figure in red or in any pair of colors (D3-489, DR-64); B in the headline is the one working red.
- **Source on the story.** A story takes no alt and no caption (AL-45a), so it carries S95's card source line, less its credit, since the story draws no chart: "Every state’s rate: Bureau of Justice Statistics, Prisoners in 2023, Table 7." It sets in two lines at 36 px in the 822 px left of the sign-off, inside the safe box (y 269 to 1,248), and repeats words the S95 post already carries, so AL-45a holds.
- **Must not:** say "jail", "incarceration" or "crime" for this measure, or name any state beyond the two.

**DL13b-9. S24 in the text post beside the link card (A37).** Allowed in words only, with the finding (applications rose in every state and DC from 2019 to 2025, 62 percent nationwide and most in Wyoming, from 19,663 to 79,023, 4.02 times), the qualification (an application is a filing for a tax ID, not a business that opens or hires; many never hire), and the publisher and period. A sample runs 250 characters, 274 with its link, inside X's 280. Never "new businesses", "businesses opened" or "startups". **The link card does not match:** A37 draws A09, the share image of the special districts article (A07, which carries S86), so a post quoting S24 would send readers to a page that holds neither S24 nor its table (AL-46, Rule 14.13). The post links to the page that holds S24 with its table and full source line (its address Illustrative until DR-308), and its card is that page's share image; or the post's words carry the linked article's own finding. Until one of the two is chosen, A37 does not pair S24's words with A09's card (Requests).

**DL13b-10. Crops and feeds that could drop a label.** X shows a 4:5 card whole (F4, a November 21 search result). How Threads' feed cuts a tall picture is not stated (F5), so A33's Threads frame draws the 4:5 card whole as the studio's estimate, labeled so, and any live check must show its source band whole; a feed that cuts the band would take the card's source line off its figure. Every one-figure card and slide keeps its words in A01's 3:4 box (x 34 to 1,046), which the kit's overlay checks.

**DL13b-11. For every application in both chapters.** Every figure, date and count is read by script from its chart's data file, spec or sidecar at build, never typed; the editor changes the words around a figure, never the figure. Every export that prints a figure carries its source in its pixels, and every alt's figures match the picture's. Nothing here is an election graphic; no red and blue pair anywhere (DR-64, with DR-255's one exception confined to Sketch 14.124). Rule 01.9 holds as F8 counts it: chapter 22 four examples from four domains with no state (S28 D10, S29 D01, the FDA step D04, S20 D09 if used); chapter 23 five from five domains with three states named once each (S95 D05, S62 D01, S17 D04, S84 D07, S24 D06); the story and the grid repeat S95's example and count once, as the carousel and the squares count S62 once.

Rulings done, 22:10 UTC (written 21:58 to 22:07, the Chromium measure added to DL13b-1 and DL13b-2 at 22:09).

## Sign-off

Turn 2, from 22:35 UTC, after Engineer S's "Chapter 22 drawn, 22:23 UTC" and "Chapter 23 drawn, 22:23 UTC". Each batch is read on the export's pixels (`work/build/exports/phase-4/`, dated 20261128), on the build's export pages and frames (Engineer S's scratch, `r22/out/` and `r23/out/`, built 22:30:52 to 22:32:00 UTC) and on the plates (`work/build/app-kit/plates/a22.json` to `a37.json`), against each chart's spec and DL13b-1 to DL13b-11. The generators have not placed chapters 22 and 23 in the page yet, so "as placed" means the plate's frames. Words in the frames are stand-ins until the editor's turn: I sign off figures, labels, measures, source lines and marks, and list each word fault under Requests. "Signed off" means the drawing and every figure may ship; a batch's word faults must clear in the editor's turn before its exports ship.

**SO-1. A26, S28's still in the Substack post: signed off.**
- The drawing is the chart kit's own: the export page's SVG equals `K.draw` of S28 at 327 px on Newsprint, element for element once the browser's closing tags are normalized, and its foot equals `K.figure`'s `div.oac-src` byte for byte. A fresh capture of that page at a scale of 4.4526 equals `20261128_Substack-Post-Chart-S28-1456x1309.png` byte for byte (22:39 UTC).
- 1,456 by 1,309 px, 0.90 of its width, under the 1:1 limit. Every figure matches the data: 32,054 and 24,698 locations, 314,723 and 201,423 employees, the low of 166,962 in 2021. Source line and credit as the sidecar and spec print them, contrast 5.49 to 1 on the pixels' own inks.
- Measure: the sentences read 66.8 px and the source line 57.9 px in the file; in the frames, 33.4 and 28.9 px at 728 and 16.4 and 14.2 px at 358, and by arithmetic 13.6 at 343 and 13.0 at 328 px.
- The frames `1440-chart` and `390-chart` carry the live parts in the kit's order: evidence line, title, measure line, reading guide, the still, the caption (the sidecar's line word for word, then the table link), then note 2 word for word. Both frames hold the same drawing.
- Word faults (Requests): the post's title, "Civic groups with paid staff and the towns that lost them", claims towns, and S28 counts the United States only; the lead's examples ("a neighborhood association") must come from NAICS 813410's own definition.

**SO-2. A29, S29 in the working email, light and dark: signed off.**
- Both stills are the kit's own: each export page's SVG equals `K.draw` of S29 at 327 px on its ground, and the foot equals `K.figure`'s block. A fresh capture equals the light PNG byte for byte. The Charcoal PNG differs only in its last row of pixels (1,104 pixels, at most 14 levels), the box's edge, and not in the drawing.
- 1,104 by 1,624 px each. Ticks 0 to 500,000, the years 1998 and 2023, labels "401,373 in 1998" and "91,350 in 2023", the area's label; the source line reads 5.49 to 1 on Newsprint and 7.26 to 1 on Charcoal.
- Measure: 13 px words read 43.9 px in the file, 21.9 at 552, 13.6 at 343 and 13.0 at 327.
- The HTML carries S29's grade line, title, measure line and reading guide before the image and the sidecar's source line after it, word for word. Both images take S29's alt; the dark view shows the Charcoal twin. The plain-text part carries the title, the measure line, the reading guide, the alt as the finding, the source line and the table's address.
- Word faults (Requests): the headline's present tense "employ" for a 2023 count; the dek's "Paid jobs" for a count of paid employees; the kicker's topic "Local news" for a count of every newspaper publisher, national ones included; the qualification paragraph leaves out online-only news sites by name. The preview and the dek type 91,350 and 401,373 instead of reading them.

**SO-3. A33, the one-figure cards on X (S17) and Threads (S84), with A31's and A33's feed frames: signed off.**
- The X card prints 274, the 118th Congress, 2023 and 2024, "The fewest of the ten Congresses from 2005 to 2024." and the ruled short source line (three lines, the qualification "A count of laws, short or long." kept).
- The Threads card prints 30, "states and DC", January 1, 2024, "Up from 14 states and DC on January 1, 2010." and the ruled short source line ("Some state rates cover only larger employers.").
- Each figure is in the text's ink, with B the one red (D3-489), every word inside A01's 3:4 box, the band whole in the X feed, the Threads feed and A31's frame at 254.4 px.
- The generator reads 274 from the data with a stop if it changes. It types "30" but stops if the data reads anything other than 30 and 14 with DC.
- Word faults (Requests): the generator still holds "charted" and the long source lines, which print only because the renderer substitutes the ruled stand-ins; the X post words say "the fewest of the ten Congresses charted" and leave out the count's qualification; the Threads post words leave out "some rates apply only to larger employers". The counts line breaks "2023 and / 2024", leaving the second year alone on its line.

**SO-4. A34, S95's card at both crops, and A32's grid: signed off.**
- Both exports equal the chart kit's own build PNGs byte for byte (SHA-256, `20261128_S95-Social-Data-Card-1080x1350-Newsprint.png` and `-1080x1080-`), with every figure and label of the spec: 652, 96, 318, the axis 0 to 600, the open dots' key, the note and the card source line.
- The grid shows S95 once, as the portrait, its words whole inside the 3:4 cut, with no band added. The square frame stays in the guide only.
- For the design director (Requests): the grid draws the carousel twice, slide 1 and slide 6 in cells of their own, where a carousel takes one cell.

**SO-5. A35, S62's record as six slides and X's four squares: signed off, the drawing and every fact.**
- Every tracker shows the record's end: 1, 4, 5 and 6 done, 2 and 3 struck, no red, no "now".
- Each step keeps its own number ("Step 4 of 6") and its date from the record: January 16, February 13, April 28 and May 19, 2025.
- Slide 4 prints 409 to 2 with the suspension and two-thirds, and slide 5 prints Public Law 119-12.
- Slide 6 carries the evidence label, the grade line, the title word for word and the ruled short source line. The bands read "Slide n of 6" and "n of 4", and slides 2 to 5 and the squares carry the record line.
- The `x-grid` cut keeps every tracker and word.
- Word faults (Requests), required before the exports ship:
  - Slide 1's tracker strikes two steps with no words to say so (Rule 11.2), and its headline names two dates from the record with no record line in its band.
  - Slide 3 does not say the committee held no hearing and no vote.
  - Slide 2's "Senators introduced" names sponsors the record file does not hold.
  - Slide 4 should keep S62's "two-thirds of those voting".
  - Slide 5 should say the bill became Public Law 119-12.
  - The post words leave out "with no recorded vote".
  - The generator's headline is still "A Senate vote & four months.", which the renderer replaces with the ruled stand-in "Filed in January & law by May.".

**SO-6. A36, the Instagram story: signed off.**
- Two figures in the title's order, 96 for Massachusetts and 652 for Mississippi, each with "sentenced prisoners per 100,000 residents" and "at the end of 2023". One ink, one size, one weight; no chart; B the one red.
- The source line "Every state’s rate: Bureau of Justice Statistics, Prisoners in 2023, Table 7." sits inside the safe box with the sign-off.
- Word faults (Requests): the generator types 652 and 96 with no check against the data (the renderer's ruled stand-in types them too), and still holds the draft figure lines.

**SO-7. Everything else that could carry a figure.**
- A27's share card, A22, A23, A25, A28 and A30 carry no chart and no figure (DL13b-3). A28 uses no S20 figure.
- A37 draws A09 with no post words, so DL13b-NF2 stays open; the generator's S24 post words still leave out the qualification (Requests).
- The FDA docket's dates in A29 are read from the docket file (DR-309) and are not a chart.

Sign-off done, 22:41 UTC: seven batches, every chart and figure signed off. The word faults go to the editor and the design director (Requests).

### Turn 3: the editor's words, rebuilt (23:28 UTC), read 23:31 UTC

Read on the rebuilt exports and frames (23:28 UTC) and both generators' `--page-words all`:
- **The charts did not move.** The S28 still and the light S29 still are byte for byte my 22:39 captures. The Charcoal S29 differs from that capture in its last pixel row only, as before. S95's two PNGs keep their SHA-256 (0078a088a35e..., 5e0a47b1219d...). Every figure, source line and mark reads as signed off.
- **SO-1 ships.** The title reads "Civic groups and their payrolls". The lead quotes NAICS's own definition and names alumni associations, parent-teacher associations, fraternal lodges and veterans' membership organizations.
- **SO-2 ships.** The headline is in the past tense with both years. The dek reads "paid employees" with March 1998 and March 2023, the kicker's topic "Newspapers", and the qualification names news sites that publish only online. The generator reads 401,373 and 91,350, with a stop.
- **SO-3 ships.** The ruled context and short source lines now sit in the generator. The X post (219 characters, 243 with its link) carries "A count of laws, short or long.", and the Threads post carries "Some state rates cover only larger employers.". The counts line keeps "2023 and 2024" together.
- **SO-4 ships.** The full alt names the card's own words and figures. The grid shows the carousel in one cell.
- **SO-5 ships.** Slide 1 says steps 2 and 3 never happened and carries the record line, under the headline "A bill in January & a law by May.". Slide 2 reads "was introduced in the Senate". Slide 3 names the committee, which held no hearing and no vote. Slide 4 keeps "two-thirds of those voting", slide 5 "it became Public Law 119-12", and the post says the Senate recorded no vote.
- **SO-6 ships.** The figure lines read in the title's order, and the generator reads 652 and 96 with a stop.
- **SO-7 ships, and DL13b-NF2 closes.** A37 now links to S24's own chart page (address Illustrative), whose card carries no figure. Its post words (253 characters, 277 with the link) carry the finding, the qualification, the publisher and the period.

## Routine calls

- D4-xxx | S28's and S29's stills are drawn at 327 px, not 343 | 327 keeps the kit's 13 px words at 13 px or more at a 360 px window's 328 px Substack column and in a mail app that strips the email's phone query (327 px at 375); at 343 both read 12.4 px. The kit draws both at 327 with 0 faults
- D4-xxx | Each still holds the kit's drawing and `K.figure`'s own `div.oac-src` whole (hairline, source line, credit), and no lockmark | The kit's own elements, nothing new; the credit names who drew a picture that holds no mark of ours; a still inside our application follows A21 (DD12b-R1), and DR-291's lockmark stays with the kit's stand-alone files
- D4-xxx | The post and the email print each chart's reading guide as live text, and note 2's qualification in the words near it | The kit's figure prints the reading guide with every chart; S28's says its two lines do not compare; each note 2 holds the qualification a reader most needs (volunteer groups; online-only news sites)
- D4-xxx | Instagram posts S95's portrait; the square stays in the guide as the kit's second crop | A 3:4 grid cell cuts a square's words (x 64 to 1,016.6 against the cell's 135 to 945); the portrait's words all sit inside the 3:4 box
- D4-xxx | On slides and squares the tracker shows the record's end states; no past step takes "now" | Rule 11.2's "now" on a past step would read a law as pending to a reader who stops on that slide (AL-50)
- D4-xxx | The one-figure cards' and the story's short source lines are given here in the specs' own words | Rule 14.141's short line (publisher, record, period, the qualification that matters), measured to three lines or fewer at 36 px
- D4-xxx | The story carries S95's card source line without its credit | AL-45a leaves the story no alt or caption, so its figures need their source in the pixels; the story draws no chart for "Chart:" to name

## Done

- **Rulings on R-4 and R-8** (21:58 to 22:10 UTC): DL13b-1 to DL13b-11 above, with the Chromium measure of the stills' height (22:09).
- `work/handoffs/phase-4/20261125_Chat-13b-Dataviz-Lead-Notes.md`: this file, created 22:07 UTC.
- **Sign-off, turn 2** (22:35 to 22:41 UTC): SO-1 to SO-7 above, every chart and figure chapters 22 and 23 draw.

## Requests

Turn 2 (22:41 UTC), word faults found in the sign-off. Each must clear before its batch's exports ship:
- **Editor** (`phase4_ch22_build.py`, `phase4_ch23_build.py`, your turn):
  - **A26:**
    - The title names towns, and S28 counts the United States only.
    - The lead's examples must come from NAICS 813410's definition. The research lead checks "neighborhood association" against it.
  - **A29:**
    - The headline in the past tense with its year ("employed ... in 2023").
    - "Paid employees" in place of "Paid jobs".
    - A topic word other than "Local news", since the count covers every newspaper publisher.
    - Name the online-only news sites the count leaves out.
  - **A33:**
    - Write the ruled context and short source lines into the generator.
    - The X post: name the set in years in place of "charted", and add "A count of laws, short or long." (fits 280 with the link).
    - The Threads post: add "Some state rates cover only larger employers."
  - **A35:**
    - The headline without "vote".
    - "Slide {n} of {total}" in the generator.
    - Slide 2: "introduced in the Senate".
    - Slide 3: says the Senate's Committee on Commerce, Science, and Transportation held no hearing and no vote.
    - Slide 4: "two-thirds of those voting".
    - Slide 5: "and it became Public Law 119-12".
    - The post words add "with no recorded vote".
  - **A36:** the ruled figure lines.
  - **A37:** S24's post words add "an application is a filing for a tax ID; many never hire".
  - **A34:** the full alt per AL-45 names the card's own words (the key, the note, the source line), with figures as the card prints them.
- **Generator holders** (DL13b-11), for both generators:
  - Read 91,350 and 401,373 (A29's preview and dek), 30 and 14 (A33) and 652 and 96 (A36) from their data files, with a stop, as 274 is read.
  - Typed figures in Engineer S's ruled stand-ins go when the editor's words land.
- **Design director:**
  - A32's grid shows the carousel in two cells (slides 1 and 6); a carousel takes one.
  - A35 slide 1 needs a line under its tracker that says steps 2 and 3 never happened (Rule 11.2), and the record line in its band, since its headline names two dates from the record.
  - The A33 counts line leaves "2024" alone on its line.
- **Accessibility lead** (information, not a data fault): in A29's images-off views the S29 image keeps its full box, so about 400 px of empty ground falls between the alt text and the live source line at 375 px.

Turn 1 (22:10 UTC):

- **Design director** (`work/handoffs/phase-4/20261125_Chapter-22-23-Specs.md`, your file): 3.4 and 6.4, the drawn width 327 px, the picture's foot as DL13b-1 sets it, and the export heights (about 1,309 and 1,624 px); 3.4 and 6.4, the reading guide and note 2 as live text; 12.1, the grid shows S95 once, as the portrait, and its band line does not hold for S95; 12.2, Instagram posts the portrait; 12.3, slide 1 takes the slashes, slides 2 to 5 keep the end states, the place words name the slide and X's squares keep the steps' own numbers, slide 6 takes the evidence label and grade line, each band its record line; 12.4, the story's measure words and source line; 13, S17's context names its set in years; 10.3 and A37, the link card for S24's words (DL13b-9).
- **Editor** (the generators' word fields, in your turn): S17's context (DL13b-6); the slides' headline in place of "A Senate vote & four months." and their place words (DL13b-7); the story's figure lines (DL13b-8); the post's and the email's paragraphs that carry note 2 (DL13b-1, DL13b-2); S24's post words (DL13b-9). The figures, the source lines and the chart's own words stay as the specs hold them.
- **Engineer S** (your renderers): `K.draw` at 327 px and `K.figure`'s `div.oac-src` under it for A26 and A29, at device scales 4.4526 and 3.3761; S95's card PNGs from the kit's own build, byte for byte; no figure typed in a renderer or content file.
- **Accessibility lead** (for your walk): the stills' smallest word now reads 13.04 px at a 328 px column and 13.0 px at 327 (DL13b-1, DL13b-2).

## Not fixed

| Code | Source | Where | What is wrong | Suggested fix | Why not made | Status |
|---|---|---|---|---|---|---|
| DL13b-NF1 | Data lead | S95's spec, `card.crops`; DR-268 | DR-268 held a 1,080 by 1,920 frame of S95's card for chapter 23; the kit draws only two crops, and the story (A36) carries S95's figures without its chart | A third crop, `[1080, 1920]`, in S95's spec with the story's safe zones, approved by name, then the story places the kit's card | The chart kit is called and never edited this chat (brief section 2); a new crop changes an approved chart | Open, for the main session to put to Dustin if wanted |
| DL13b-NF2 | Data lead | A37 (X's and Threads' link cards) | S24's words would ride beside A09, the special districts article's card, which holds neither S24 nor its table | DL13b-9's two choices | The specification and the words are the design director's and the editor's | Closed 23:31 UTC: A37 links to S24's own chart page |

## Tested

- The chart kit's own drawings in Node, no browser (`measure.mjs`, 21:58 UTC): S28 at 311, 327, 343 and 358 px and S29 at 311, 327 and 343 px, each on Newsprint and Charcoal, 0 faults by `check_drawing`; every text's size (S28's sentences 15 px; S29's ticks 13 px, its labels 14 px); the source line from `K.figure`; the source block's height from `kit.css` (`.oac-src`: 20 px margin, 1 px hairline, 10 px padding, 13 px on 18 px lines, a 4 px gap, the credit).
- S95's card at both crops in Node (`card.mjs`): 0 faults on Newsprint and Charcoal; every text box's left and right edge, size and baseline; the sign-off's place.
- `K.figure`'s markup for S28 and S29 (`fig.mjs`): the order evidence, title, measure, reading guide, notes, then `div.oac-src` with source and credit.
- Short source lines and post words wrapped and counted with the kit's metrics (`lines.mjs`, `lines2.mjs`).
- Every figure the rulings name, read again by script from its data file: 24,698 and 32,054 locations (−22.9 percent) and the employees' low of 166,962 in 2021 (S28); 401,373, 91,350 (0.228) and the 2001 peak of 413,951 (S29); 274 the fewest of the ten and of all 26 complete Congresses (S17); 31 above with DC in 2024 and 15 in 2010 (S84); 652, 96 and 318, Mississippi the highest and Massachusetts the lowest of 50 (S95); S. 146's seven actions, their dates, 409 to 2 and Public Law 119-12 (S62); 62.1 percent nationwide, Wyoming 4.02 times and the highest, every state up by 21.7 percent or more (S24); 37.0, 2.0 and its margin 0.78 (S20).
- Alt and title lengths of S17, S28, S29, S62, S84 and S95 counted.
- One Chromium, one tab, after the gate's "OK to open one" (22:08:28 UTC), closed at 22:09:01 (`still.mjs`, Playwright, device scale 1, the guide's fonts, `tokens.css` and `kit.css`): `K.draw`'s drawing and `K.figure`'s `div.oac-src` in an `.oac-fig` at 327 and 343 px, on Newsprint and Charcoal. S28: five source lines, 298 px at both widths (ratio 0.911 at 327, 0.869 at 343). S29: five lines, 485 px (1.483 and 1.414; the email has no 1:1 limit). The credit sits 4 px under the source line; the source line is 13 px in the secondary ink on each ground.

- **Turn 2** (22:35 to 22:41 UTC):
  - `parity.mjs`, Node: each still's SVG on Engineer S's export pages against `K.draw` at 327 px on its ground, equal once closing tags are normalized; the foot against `K.figure`'s `div.oac-src`, byte for byte; the plates A26 and A29 hold the same drawing in their chart frames.
  - `pixels.mjs`, one Chromium, one tab, after "OK to open one" (22:39:36 UTC), closed 22:39:51: each export page captured again at its scale. The S28 still and the light S29 still are byte for byte their exports. The Charcoal still differs in its last pixel row only, measured with PIL.
  - SHA-256 of S95's two exports against the chart kit's own build PNGs: equal.
  - Looked at every chart and figure export at full size: the S28 still, both S29 stills, both S95 crops, both one-figure cards, slides 1 to 6, square 2 and the story. Also the frames: A26 `390-chart`, A29 375 dark and images off (cropped), A32 `profile-1440`, A33 `threads-feed`, A31 `profile-390`, A35 `x-grid`, A27 `1200`.
  - The build's facts (`facts.json`) read for every word, its size and each alt in A26, A33, A34, A35 and A36. The email's HTML and plain text read for every chart word against S29's spec and sidecar. Both generators' `--page-words all` read for every figure.
  - Contrast of the stills' source line from its computed colors: 5.49 to 1 on Newsprint, 7.26 on Charcoal.

## Not tested

- The frames as the page places them: the generators have not written chapters 22 and 23, so I read the plates' frames, not the built page.
- Squares 1, 3 and 4 were read from the build's facts and the `x-grid` frame, not looked at one by one at full size.
- No live platform: Substack's recompression of the still, Threads' and Instagram's crops, and real mail apps with images off and in dark mode.
- The editor's final words: every word fault above is checked again when they land, and the exports are not signed for shipping until then.
- How Substack's image server recompresses a PNG, how Threads' feed cuts a tall picture and whether Instagram's grid cuts a square to 3:4: not measured (F2, F5, F6).
