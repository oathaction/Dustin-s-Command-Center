# Chat 14, design director's notes

Design director (oa-design-director), chat 14, December 1, 2026, started 20:03 UTC (read with `date -u`). Work: the brief's section 3.3 (rulings on Engineer Q's diagnosis, QC13b-4 and QC13b-5) and section 3.6 (DD-4 in `work/handoffs/phase-4/20261125_Chapter-22-23-Specs.md`, in hand-overs; the register's rows CD12b-S4, CL12b-1 with CD12b-S2 and DR-350; the rule plan for chapter 23's three channels and the video frames). Layout in the generators waits for the main session's word. Scratch: `/tmp/claude-0/-home-user-Dustin-s-Command-Center/3e13566b-d36f-51c2-b4d8-79d03d8d1293/scratchpad/c14/design-director/`.

## Where I am

20:20 UTC. Rulings for Engineer Q done (DQ-1 to DQ-6, QC13b-4, QC13b-5, which drawings stay live). Read the research lead's F1 to F7, the accessibility lead's AL-53 to AL-71 and the data lead's DL14-1 to DL14-11 (20:13 to 20:17 UTC). Writing DD-4a, the video frames, next.

## Routine calls

## Rulings for Engineer Q

Read at 20:18 UTC: Engineer Q's "Diagnosis" (written 20:13 to 20:17 UTC, DQ-1 to DQ-6), with the accessibility lead's AL-53 to AL-71 (AL-55, AL-63) and A-5 read first, as the main session asked. I checked the two causes that differ from the register's words myself before reading the diagnosis: `s23_4_failure()` writes `{a[0]}<br>{a[1]}`, and `card_html()` draws `.src` as a sibling of `.bd`, so the check's ground walk finds Newsprint. Both agree with Engineer Q.

- **DQ-1, the platform's own type (kind A): yes, the platform's sizes stay, marked `data-oa-type="platform"`, read against the 13 px floor and contrast at the frame's width and never against D2-254.** Reason: the frames teach how Substack sets our words, and R-1 measured those sizes; rounding them onto our scale would draw a page Substack never shows. Where a platform sets a word under 13 px, the frame draws a labeled box (`part_box`) in its place, never the small words. Our own words in the same frame keep D2-254.
- **DQ-2, our cards at their export size (kind B): option (a), a written card scale.** An export is an artboard for the width a phone's feed draws it at, 390 px: its words are D2-254's phone floor drawn at the export's width over 390 (13 to 36 px and 26 to 72 px at 1,080; 13 to 40 px at 1,200, A27's feed width also 390), or D2-254's column at the export's own width (A01's 104 and 110 px, X's header's 80 px at 1,500, which reads at its own width). The frame states its feed width in one attribute, and the check reads both sets. Reason: it is the rule DD-2 already drew by (13 px at a 390 px feed) and AL-47 and AL-54 already check on the files, so no export moves; option (b) would hide a real fault in the same stage, and (c) would redraw every checked card. A34's chart card (36 and 40 px) is the chart kit's approved drawing (G3-02, Rule 14.141), placed byte for byte (DL13b-5, DL14-7): its frame takes DQ-3's image mark, so the check reads it as the kit's file, which the chart kit already checks at its own sizes.
- **DQ-3, our exports inside a platform's page (kind C): yes, read as an image, marked `data-oa-image`, its words checked on the file itself.** Reason: Instagram's grid, X's feed and Substack's column draw a picture of our file at the platform's scale, and showing that scale is what Rules 22.6, 23.8 and 23.9 teach; the kit checks the same file at true size (`floor_px`, contrast, the live box, `check-dimensions.py`). Two conditions: the mark goes only on a box that draws a file the kit exports and checks (or a view of it the chapter shows at true size), and the frame's alt names what the image holds.
- **DQ-4, where an overlay label sits: option (a), a numbered key in the drawing and a live legend under the frame, for chapters 22 and 23 (and DD-4's new frames).** Each layer keeps its line and takes a numeral (1, 2, 3, in the legend's order) in the label face on a chip of the frame's ground, sized to read 13 px or more at the narrowest width the plate draws that frame at any of the four widths (a scaling frame never draws under 320 px; a fixed frame at its fixed width), placed in the layer's corner and never over a word of the frame (the kit checks the chip's box against the view's word boxes, AL-63). The legend is live text in the caption style (14 px) and the secondary ink, one entry a layer, the numeral in the label style then the layer's words from `FRAME['overlay']` (the editor's), with the figures and their basis there, not in the drawing (CD12b-S2); it shows and hides with the same switch. Lines sit just outside the box they mark, so they never cross a word or an axis number inside it (CD12b-S2), and every line, solid box and circle takes its Newsprint twin (AL-63, AL13b-3). A view smaller than about 160 px (the avatar sizes) takes no overlay; its 1,080 px file view carries it. `s-22-7-correct` keeps its switch on at load, since Rule 22.7 teaches the crops; every failure plate starts with its overlay off. Reason: a label drawn at the frame's scale cannot reach 13 px on a 1,080 px frame drawn 107 px wide (option c), a legend under 48em alone (b) leaves the 1,440 rows' labels at 6.51 px, and live legend words read at 14 px at every width, reach a screen reader when shown, and hold the basis sentences the frame had no room for. Chapter 16's A21 and Rule 16.11's plates stay as built (D4-734): CL12b-1 and CD12b-S2 stay open there for board 2.
- **DQ-5, `s-23-2-failure`'s source line (QC13b-4): nest the line in the band, no exemption.** Reason: the line already shows at its ink, 7.25 to 1 on Charcoal, and the plate's one fault is the line's size and its run past the 3:4 box; an exemption for contrast would claim a fault the picture does not have and hide one if a later edit made it real.
- **DQ-6, step marks in our cards: the cards stay as signed off (SO-5, DL13b-7); the alts carry each step's state in chapter 11's words.** Across the carousel every state is already in words on the slides (slide 1's line says steps 2 and 3, the hearing and the committee vote, never happened; slides 2 to 5 each name their step and its date), and each slide's tracker is a picture whose state the slide's alt gives: "steps 1, 4, 5 and 6 done; steps 2 and 3 never happened", never "struck through" (Rule 11.2's words, A-5's intent; AL-45, AL-50). A32's grid cells are DQ-3's images, and their alt names the posts. Reason: A-5 binds a live tracker; a picture's words reach a reader through its alt, so the alt must use the guide's state words, and redrawing signed-off slides for words the carousel already carries would add a second fault. The words are the editor's (Words for, below); the accessibility lead checks them.
- **QC13b-5: Engineer Q's fix stands (a space between the two `span.ln` in `x_header()`, and `{a[0]}<br> {a[1]}` in `s23_4_failure()`); no overlay word moves.** Reason: the near misses come from the joined text "answersto", not from overlay placement; the register's words for QC13b-5 should be corrected at the close (Requests).
- **Which drawings stay live: none of the kit's.** Every kit drawing in chapters 22 and 23 is a C4 picture (D4-136, D4-209), and every fault drawing is a picture with `readable=False`, an alt with every word it shows and its exemptions with their reason (D4-211, D4-299). Live text stays for what a builder copies or a reader must read in order: Rule 23.3's table of alts and post words, chapter 22's slots and files lists, the plates' heads, lines and captions, the new legends (DQ-4), and DD-4's caption cues and file lists. Reason: a picture's words reach a reader through one alt; words a builder copies must be selectable text, read in order, at D2-254's sizes.
- **Engineer Q's other fixes need no design call and I agree with them:** a suffix a view on the two hatch ids (W12b-1's "one pattern per plate" would leave a view placed alone with no pattern); the check reading tokens inside a page only where it restates them in cqi; the stage test counting only marks outside a frame's page.

Rulings for Engineer Q: done, 20:20 UTC.

## Specs

## Words for

**From the rulings for Engineer Q (20:20 UTC), for the editor:**
- `phase4_ch23_build.py`, `PAGES['A35']['view_alts']` for `slide-1` to `slide-5`, and `alt` and `alt_short` where they name the tracker: each step's state in chapter 11's words, "steps 1, 4, 5 and 6 done; steps 2 and 3 never happened", never "struck through" (DQ-6).
- Both generators, `FRAME['overlay']`: the legend's words, one entry a layer, each with its figure and its basis, since the drawing now carries only a numeral (DQ-4). Engineer Q's step 2 names the keys it reads.

## Done

## Requests

- **Main session, for the clerk at the close:** the register's QC13b-5 row reads "overlay words run into the tagline"; the cause is the missing space between the tagline's two line spans (Engineer Q's diagnosis), so its "What is wrong" and "Suggested fix" cells should say so when the row is closed.

## Not fixed

| Code | Source | Where | What is wrong | Suggested fix | Why not made | Status |
|---|---|---|---|---|---|---|

## Tested

## Not tested
