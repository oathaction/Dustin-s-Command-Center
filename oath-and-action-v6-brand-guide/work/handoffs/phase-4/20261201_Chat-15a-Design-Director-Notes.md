# Chat 15a: design director notes

Role: oa-design-director. Outputs: work/handoffs/phase-4/20261201_Chapter-24-25-Specs.md (hand-overs DD15a-1 to DD15a-7), these notes, and the comps in the scratch folder.

Started 20:54 UTC.

## Log

- 21:04 UTC. Read the brief, the role file, CLAUDE.md, chapter 02's rules, the research lead's Facts, the accessibility lead's Rulings and the data lead's Rulings and Contracts. The editor's words file is not written yet; I start on the page system.
- 21:04 UTC. The coordinator relayed the accessibility lead's Requests item 5: (a) my final print values and every text and mark pair as a JSON list in my scratch folder, for the main session's contrast run; (b) ADA 703.5.7 and 703.5.8 measured on poster and tent comps. Both are on my list (DD15a-5 and the comps).
- Turn 1 done, 21:08 UTC. DD15a-1 (foundations) written to the specs file.
- Turn 2 done, 21:15 UTC. DD15a-2 (the twelve templates, spreads, series, lengths, production, A03) written; comps still to render and check against it.
- 21:27 UTC. Comps of the report rendered and looked at; faults fixed in the spec (its section 2.10).
- Turn 3 done, 21:28 UTC. DD15a-3 (the reader at four widths) written.
- Turn 4 done, 21:30 UTC. DD15a-4 (chapter 25's pieces) written; explainer, poster and tent comps next.
- Turn 5 done, 21:36 UTC. DD15a-5 (print color) written; final pairs JSON for the main session at `/tmp/claude-0/-home-user-Dustin-s-Command-Center/c84eb5c8-0382-5543-85b1-cf4212ae6b19/scratchpad/c15a/design-director/cmyk/final-print-pairs.json`.
- Turn 6 done and turn 7 done, 21:39 UTC. DD15a-6 (rule plans, bytes) and DD15a-7 (numbers check, 69 passed, 0 failed) written.
- All seven hand-overs done, 21:41 UTC.

## Facts I measured (Chromium 158 through Playwright, the guide's own WOFF2 files)

Script: `$DD/measure/measure.js` and `$DD/measure/onum.js`, where `$DD` is `/tmp/claude-0/-home-user-Dustin-s-Command-Center/c84eb5c8-0382-5543-85b1-cf4212ae6b19/scratchpad/c15a/design-director`. Run 21:02 to 21:03 UTC.

- Cap height 0.73 em and x-height 0.55 em for Inter and Inter Tight; Lora Italic 0.70 and 0.52.
- The served files carry tabular figures (`tnum` widens the ten digits from 591.5 to 648.4 px at 100 px in Inter 400) and no oldstyle figures: `onum`, `lnum`, `ss01` and `zero` render pixel for pixel as the default in all three faces. So running text sets proportional lining figures (the default) and tables and charts set tabular lining figures.
- Characters a line, measured on V5's report prose: Inter 400 at 11 pt, 59.5 on 332 pt, 51.8 on 289, 43.4 on 246, 28.2 on 160; Inter 400 at 10 pt, 22 on 117, 31.5 on 160, 64.2 on 332; Inter 400 at 14 pt, 48.7 on 332; Inter Tight 800 at 32 pt (−0.025 em), 20.3 on 332, 32.8 on 504; at 69 pt (−0.03 em), 14.5 on 504; Lora Italic at 21 pt (−0.02 em), 32.8 on 332.
- The label "ILLUSTRATIVE" in Inter 700 capitals at 10 pt with +0.06 em measures 77.9 pt; "100" in Inter Tight 800 at 66 pt measures 111.3 pt.
- Stroke of the capital I against the cap height (ADA 703.5.7 asks 10 to 30 percent): Inter Tight 800 24.7 percent, Inter 700 21.9 percent, Inter 400 15.1 percent (I's ink width 0.18, 0.16 and 0.11 em over a 0.73 em cap height).

## Routine calls

- 15a-83 | The baseline unit is 16.5 pt (22 px), so the Letter page is 48 units and the data lead's k = b ÷ 21 prints the kit's 13 px ticks at 10.2 pt | Rule 06.2 sets print text at 10 pt or more; at the data lead's 13.125 pt the ticks print at 8.1 pt
- 15a-84 | Body 11/16.5, captions and labels 10/13.75 (six lines in five units), intro 14/22 (three in four), quote 21/27.5 (three in five); every block's first baseline on a unit | One grid every line and rule sits on, with leading suited to each size
- 15a-85 | Margins mirror (inside 48 pt, outside 60 pt) and content keeps one left-to-right order on both pages | Two inside margins read as one 96 pt gutter; one order keeps the tagged reading order equal to what the eye sees on every page
- 15a-86 | Running text, headlines and intros span 8, 10 and 10 columns (59.5, 26.3 and 59.5 characters a line) | Measured in Chromium with the guide's fonts; every editor headline line fits 418 pt (longest 412.3)
- 15a-87 | The lockmark signs the recto's page head only, and page 11's L6 strip carries it on that spread | Rule 08.2: once in a view; a printed spread is one view
- 15a-88 | The running foot is "Oath & Action / Research brief 01" and the folio, the folio at the outside corner | The editor's words; a thumb finds the outside corner
- 15a-89 | A cover holds one focal element: a photograph, a lead figure or the crop of B, never two; a report carries the crop once at most; a published issue with no commissioned photograph runs the crop-of-B form | The register's Rule 12.4 row asked chapter 24 for the "when"; placeholders never publish (Rule 16.8)
- 15a-90 | The crop of B on Research brief 01's cover: 480 pt cap height, drawing at x 320, baseline at y 840, 34.6 percent of ink outside | Found by script on B's master against Rule 04.8's three measures; 528 pt left a piece alone at the trim
- 15a-91 | Pages 4 and 12 are the two dark beats; the evidence spread is the booklet's centre spread, 6 and 7 | D4-143 judges a dark page on red alone; the centre spread is the only one printed whole on one sheet side
- 15a-92 | The twelve pages use the data lead's arrangement B for the evidence spread; arrangement A is the template for longer reports | DV15a-7; it keeps V5's sequence and the editor's words
- 15a-93 | Printed secondary text takes the primary ink | AL15a-13: Deep Stone on Newsprint prints at 3.86 and Dim Newsprint on Charcoal at 3.57 with my values
- 15a-94 | The action page's red is a wordless band across the top of the dated meeting card, which sits level with move 3 | Rule 05.3's second claim; no label or word has to sit on red; the card belongs with the moves that take part
- 15a-95 | The back cover's freestanding B is 198 pt | B at 264 pt covered 7.0 percent of the page in red, over Rule 05.1's 5 percent; 198 pt covers about 3.9
- 15a-96 | The section opener's icon is the all-Newsprint pillar master | An opener spends no red
- 15a-97 | Text stock 80 lb uncoated (JCP A60, opacity 94 percent), cover 65 lb uncoated cover (JCP L23), both white | Page 4's full Charcoal flood backs page 3; 94 percent opacity holds show-through down better than 70 lb's 92
- 15a-98 | CMYK by relative colorimetric intent with black point compensation through GRACoL2013UNC_CRPC3; type and fine lines in K100 | Newsprint becomes a light ink on white stock and the paper stands in for White; the data and accessibility leads previewed with the same intent
- 15a-99 | The one-page explainer is one sheet printed on both sides | Its words, with the chart's notes and six-part source, need about 1.6 pages at the 10 pt floor
- 15a-100 | The letterhead prints on bare white stock with no flood | An office printer and a pen must work on it
- 15a-101 | On signs, the date, time and place set in Inter 700 at +0.03 em; headlines keep Inter Tight 800 at chapter 06's tracking | Measured: tracked Inter 700 meets ADA 703.5.8's 10 percent spacing; changing headline type would change Rules 06.1 and 06.4
- 15a-102 | The tent's top face is set upside down on the flat sheet | Both faces' tops meet at the fold when the tent stands
- 15a-103 | Slides: 120 px side margins, 12 columns of 118 px, a 24 px baseline; titles 80 px, body 48 | Above AL15a-10's floors; the data lead's 1,680 px chart area
- 15a-104 | Byte allocations: chapter 24 to 500,000 and chapter 25 to 300,000, from chapter 23's unspent 527,163 | Estimates 501,966 and 276,679 against 338,000 and 214,000 (DR-271)

## Words for (the editor)

| Slot | Where | What it needs |
|---|---|---|
| Issue numeral | R01, top right | "01": the editor's R01.3 now drops the number from the kicker, so it prints once, here |
| Pointer to the back | P01 face A, columns 1 to 8, on 429, one line of 64 characters at most | A line that sends the reader to the chart on the back (still unwritten at 22:22 UTC; the comp leaves the slot empty) |
| The back's kicker | P01 face B, page head | The back face's name (the comp borrowed P01.1) |
| L6 read aloud | R11.18 | The strip's name for a screen reader, in place of V5's "L4 box and tagline" |
| Footer read aloud | P01.27, P02.10, P06.23 | The footer place (lockmark and tagline) replaces V5's L4 |
| Colophon additions | R11.19 | The contact as "the editor" (DR-102), the web address with its label (DR-308), and a "Cover:" caption slot for the cover photograph once commissioned |
| Pacing strip alt | Chapter 24's opener | One alt naming the pages in order and the two dark beats (AL15a-2) |
| Rule titles and rule words | 24.1 to 24.13, 25.1 to 25.9 | DD15a-6 gives working titles and one line each |
| Back cover tagline break | R12.3 | Done: the editor restored V5's three-line break, set at 69 pt |
| Data slide | P05.3 or a new slide | A two-line title, or the words of a notes-and-source slide (15a-DD-6) |
| R03 rail order | R03.11 to R03.13 | The rail's "Illustrative data" label reads after the grade line, at the line's end, as the review placed it; the words file lists it before |

## Requests

0. **Fix pass (22:05 to 22:40 UTC):** the explainer's chart counts change again (DV15a-15); the explainer comp renders after the editor's "Explainer words done" line. The explainer's pointer to the back and the back face's kicker still wait for words (Words for).

1. **Main session:** rerun the accessibility lead's contrast script on my final pairs: `/tmp/claude-0/-home-user-Dustin-s-Command-Center/c84eb5c8-0382-5543-85b1-cf4212ae6b19/scratchpad/c15a/design-director/cmyk/final-print-pairs.json` (16 pairs; my run's output is `/tmp/claude-0/-home-user-Dustin-s-Command-Center/c84eb5c8-0382-5543-85b1-cf4212ae6b19/scratchpad/c15a/design-director/cmyk/pairs-run-output.txt`, 6 rows under their level, each explained in DD15a-5, section 5.4).
2. **Main session and chat 15:** move the allocations as DD15a-6 recommends (chapter 24 to 500,000, chapter 25 to 300,000, chapter 23 to 627,000) in `work/build/scripts/phase-3/guide_charts.py`; not mine to edit.
3. **Data lead and chat 15:** DV15a-2's print table at b = 16.5 pt (k = 0.7857): labels 11.8 pt, notes 11.0, ticks 10.2, big number 91.1, hairline 0.79, zero line 1.18, context 1.57, subject 2.36, bar 18.9 at 33 pt pitch. Chat 15 confirms the kit's `indicator-row` figure size at this k fits a 117 pt slot (the comp used 48 pt), and whether `comparison-cards` can draw a value large.
4. **Accessibility lead:** AL15a-9's floors sit under Rule 06.2's 10 pt; the specs use 10 pt everywhere in print.
5. **Chat 15:** rebuild A03 as R03 (section 2.9) with the editor's section 7 words.
6. **The comps** are in `/tmp/claude-0/-home-user-Dustin-s-Command-Center/c84eb5c8-0382-5543-85b1-cf4212ae6b19/scratchpad/c15a/design-director/comps/` for the main session to copy to `work/handoffs/phase-4/chat-15a-comps/`: ten PNGs, listed in the specs' section 2.10.

## Not fixed

| Code | Source | Where | What is wrong | Suggested fix | Why not made | Status |
|---|---|---|---|---|---|---|
| 15a-DD-1 | ADA 703.5.8 benchmark, measured | P06 and P07 headlines | Inter Tight 800 at chapter 06's tracking sets neighbouring letters 1.1 to 5.5 percent of the cap height apart at the closest (median about 5 percent), under the benchmark's 10 percent | Set sign headlines in Inter 700 at +0.03 em, which measured inside the benchmark | It would change Rules 06.1 and 06.4 for signs, an approved chapter; 216.1 exempts temporary signs | For Dustin |
| 15a-DD-2 | Press simulation | Page 7's light-fill bars | The light fill prints at 1.68 to 1 on the Newsprint ink | Keep: each bar carries its value and the table repeats it (Rule 14.6 sets the light fill) | A chart-system rule, not mine | Open |
| 15a-DD-3 | Press simulation | Page 12's B | Signature red on the Charcoal flood prints at 2.46 to 1 (4.49 on screen) | Proof it; an identity mark has no minimum | Only a press proof settles it | Open |
| 15a-DD-4 | Brief section 5.5, item 7 | Every comp chart | Drawn by hand to the kit's sizes; the kit draws them in chat 15 | Chat 15 signs each off (the data lead's SO list) | No generator runs in this chat (DR-352) | Open |
| 15a-DD-5 | Scope | Pages 2, 5, 8, 9, 11; P02 to P05 | Not comped; positions checked by script only | Render them | | Fixed in the fix pass: all drawn |
| 15a-DD-6 | Fix pass comp | P05, the data slide | Its 117-character title, measure line, S04 and 401-character six-part source line need about 1,190 px of an 888 px column at AL15a-10's floors; the comp sets the source at 28 px, under the 36 px floor | The editor writes a two-line title, or the slide is followed by a notes-and-source slide that carries the full source line at 36 px | A change to words or to the deck's slide count, which are the editor's and Dustin's | Open |
| 15a-DD-7 | Creative director, fault 18 | Rule 07.1 in print | The 16.5 pt vertical unit is no step of Rule 07.1 | Keep, as DD15a-1 records; or an 18 pt unit (refits every template, ticks at 11.1 pt) | A reading of an approved rule, for the main session | Open |

## Tested

- Font facts, 21:02 to 21:03 UTC: cap and x-heights, figure features (`tnum` present; `onum`, `lnum`, `ss01`, `zero` render the default in all three faces), characters a line by style and width, label and figure widths (`/tmp/claude-0/-home-user-Dustin-s-Command-Center/c84eb5c8-0382-5543-85b1-cf4212ae6b19/scratchpad/c15a/design-director/measure/`).
- Headline and display line widths in points for every editor line I set (`/tmp/claude-0/-home-user-Dustin-s-Command-Center/c84eb5c8-0382-5543-85b1-cf4212ae6b19/scratchpad/c15a/design-director/measure/widths.js`), 21:08 and 21:13 UTC.
- The CMYK conversion (`/tmp/claude-0/-home-user-Dustin-s-Command-Center/c84eb5c8-0382-5543-85b1-cf4212ae6b19/scratchpad/c15a/design-director/cmyk/convert_cmyk.py`), 21:16:23 UTC, and the accessibility lead's contrast script on my pairs, 21:16:46 UTC.
- The crop of B by script on the master (`/tmp/claude-0/-home-user-Dustin-s-Command-Center/c84eb5c8-0382-5543-85b1-cf4212ae6b19/scratchpad/c15a/design-director/comp-src/bcrop.py`), 21:23 UTC: 17 placements meet Rule 04.8; the chosen one has 34.6 percent of ink outside and one piece inside.
- B's red share by script (`/tmp/claude-0/-home-user-Dustin-s-Command-Center/c84eb5c8-0382-5543-85b1-cf4212ae6b19/scratchpad/c15a/design-director/comp-src/b-red-share.txt`): 7.0 percent at 264 pt, about 3.9 at 198.
- Ten comps rendered in Chromium 158 through Playwright, 21:22 to 21:39 UTC, each looked at by me, with overlay twins for the report pages; faults found and fixed are in the specs' section 2.10. The render script flags any text block outside its page: none at the end.
- ADA 703.5.8 spacing on twelve rendered lines (`/tmp/claude-0/-home-user-Dustin-s-Command-Center/c84eb5c8-0382-5543-85b1-cf4212ae6b19/scratchpad/c15a/design-director/comp-src/ada_measure.py`, output `/tmp/claude-0/-home-user-Dustin-s-Command-Center/c84eb5c8-0382-5543-85b1-cf4212ae6b19/scratchpad/c15a/design-director/ada/ada-output.txt`), 21:35 UTC; 703.5.7 stroke from the font measures.
- The numbers check (`/tmp/claude-0/-home-user-Dustin-s-Command-Center/c84eb5c8-0382-5543-85b1-cf4212ae6b19/scratchpad/c15a/design-director/check/numbers_check.py`): 69 passed, 0 failed, output pasted in DD15a-7.

## Not tested

- No PDF was made: no press file, no reading file, no tags, no PDF/X or PDF/UA validation (no validator installed; chat 15's work).
- No press proof: every CMYK value is the profile's prediction, to be proofed.
- The kit did not draw any chart; the comps' charts are hand-drawn to its sizes.
- The reader was not built or walked; DD15a-3's sizes come from the guide shell's grid by arithmetic.
- No .pptx was made; PowerPoint, Keynote and Google Slides font behaviour stays untested (research lead).
- The tent was not printed or folded; its orientation rests on the fold's geometry.
- The office printer's unprintable edge (no source read; the 0.5 in live line is my margin of safety).

## Done

- DD15a-1 foundations: page and spread, mirrored margins, bleed, safe and live lines, the grid, the 16.5 pt baseline, the print point scale, spacing, typesetting rules, inks.
- DD15a-2 the twelve templates with slots, styles, positions, fitted lengths and short and long behaviour; the art direction for both photographs; the crop-of-B rule (the register's Rule 12.4 row); spreads; the series; 4, 8, 16 and 24 pages; production; A03 corrected; the comps table.
- DD15a-3 the reader at 1440, 1024, 390 and 360 px.
- DD15a-4 the explainer (two faces), letterhead, three slides and the .pptx, poster and tent, with the ADA measures.
- DD15a-5 CMYK for the seven brand colors and every chart and tint token, by script, to be proofed; the final pairs JSON.
- DD15a-6 rule plans (13 and 9) and bytes (501,966 and 276,679 against 338,000 and 214,000), with where to move them.
- DD15a-7 the numbers check, run, output pasted.
- Comps: `/tmp/claude-0/-home-user-Dustin-s-Command-Center/c84eb5c8-0382-5543-85b1-cf4212ae6b19/scratchpad/c15a/design-director/comps/20261201_Comp-Report-Cover.png`, `-Report-Cover-Crop-Of-B`, `-Report-Executive-Summary`, `-Report-Section-Opener`, `-Report-Evidence-Spread`, `-Report-Action-Page`, `-Report-Back-Cover`, `-Explainer` (Q15a-5, answered as recommended December 1), `-Event-Poster`, `-Table-Tent`.
- 22:10 UTC. Fix pass started: DD15a-8's fault table written; in-place corrections and comps next.

## Fix pass (22:05 to 22:26 UTC)

From the creative director's 18 faults and the main session's provisional answers Q15a-8, Q15a-6 and Q15a-7. Written up as DD15a-8 in the specs, with each hand-over corrected in place where a number moved ("fix pass").

### Routine calls, fix pass

- 15a-105 | One Illustrative label at the end of each report page's kicker line (pages 1 to 11, as the editor placed them) and "Illustrative data" on each chart; nothing else on a report page takes a chip | Q15a-8, answered as recommended December 1, DR-97, Rule 13.8; the brief drops from 34 chips to 16
- 15a-106 | One ask form for every piece: a keylined card under a wordless red band with a Charcoal foot rule | Rule 05.5's keyline on all four sides of the red; the review's fault 3
- 15a-107 | The evidence spread shares its chart labels (280.5) and drawings (297), and the first line under each headline (181.5) | The review's datums, except page 6's reading guide, which at 231 left a two-unit hole
- 15a-108 | Back cover tagline at display 69/66 in V5's three lines; B at 198 pt on 346.5 | Rule 06.2's scale; fault 5
- 15a-109 | Spread 8 and 9 is the figure spread: page 8's two counts in Figure L | A scale beat beside the two dark beats; fault 15
- 15a-110 | Sign scales for the poster (48 pt grid) and the tent (18 pt grid), each style with its cap height and benchmark distance | Fault 11
- 15a-111 | The tent's face sets line 1 at 90 pt, line 2 at 36 pt, L1 at the foot and the lockmark at the sign-off place | Fault 6; Rules 03.2, 08.1 and 08.2
- 15a-112 | The poster's frame is 1536 by 672 pt, the venue runs full width with its label, and the pillars move to the masthead's row | The editor's venue line with its label needs 1,180 pt; the comp showed the review's 720 pt frame left no room
- 15a-113 | The explainer's full sources stay on its back face under the chart, in a two-column block; the back's title is H4 and its bars and table are one drawing | The editor's DD-5 request; Rule 14.2 keeps the anatomy on one face
- 15a-114 | The reader and the contact sheet show the report as it prints today: the crop-of-B cover and page 5's short form | Fault 9; placeholders never publish (Rule 16.8)

### Done, fix pass

- All 18 faults answered in DD15a-8's table; numbers corrected in DD15a-1 (Rule 07.1 note, typesetting rules 2 and 5), 2.1 (label and ask rules), R01, R03 to R12, 2.3 (the poster's photograph), 2.8 (reversed type and traps), DD15a-3 (pages the reader shows), DD15a-4 (P01, P02, P06 and P07 rebuilt on the sign scales) and DD15a-6 (Rules 24.4, 24.11 and 25.3).
- 21 comps in `/tmp/claude-0/-home-user-Dustin-s-Command-Center/c84eb5c8-0382-5543-85b1-cf4212ae6b19/scratchpad/c15a/design-director/comps/`: the ten earlier ones re-rendered under their names, plus `20261201_Comp-Report-Contents.png`, `-Report-Narrative.png`, `-Report-Narrative-Short-Form.png`, `-Report-Comparison.png`, `-Report-Case-Study.png`, `-Report-Sources-And-Methods.png`, `-Letterhead.png`, `-Slide-Cover.png`, `-Slide-Content.png`, `-Slide-Data.png` and `-Report-Spreads-Contact-Sheet.png`. Every comp reads its words from the words file by script (`/tmp/claude-0/-home-user-Dustin-s-Command-Center/c84eb5c8-0382-5543-85b1-cf4212ae6b19/scratchpad/c15a/design-director/comp-src/words.py`). I looked at each; what each showed is in DD15a-8, 8.1.
- `numbers_check.py` rerun: 77 passed, 1 failed (the data slide's source line, 15a-DD-6); output pasted in DD15a-8, 8.3.
- `final-print-pairs.json` updated to 18 pairs (the worded band pair out; the ask band's keyline, the red against it and sign type in) and rerun with the accessibility lead's script; output `/tmp/claude-0/-home-user-Dustin-s-Command-Center/c84eb5c8-0382-5543-85b1-cf4212ae6b19/scratchpad/c15a/design-director/cmyk/pairs-run-output.txt`, summarized in DD15a-8, 8.4.

### Tested, fix pass

- Every comp rendered in Chromium through Playwright between 22:14 and 22:25 UTC and looked at by me; the render script reported no text block outside its page at the end.
- Figure side bearings in Inter Tight 800 measured in Chromium (`/tmp/claude-0/-home-user-Dustin-s-Command-Center/c84eb5c8-0382-5543-85b1-cf4212ae6b19/scratchpad/c15a/design-director/measure/bearings.js`): "1" 0.0156 em left, 0.0391 em right, used for the cover numeral and the big figures.
- The numbers check and the contrast run, as above.

### Not tested, fix pass

- The "?" kern on page 4 was set by eye on the comp (−0.12 em) and not measured; the builder measures the gap.
- No PDF, no press proof, no kit drawing, as before.

Fix pass done, 22:26 UTC.
