# Chat 16b, creative director's review: K4 and C25-7 confirmed, the Gate 4 report read as red team, the Gate 4 board scored

Written December 9, 2026, 19:26 to 19:37 UTC, by the creative director (oa-creative-director), under section 4.3 of `20261209_Chat-16b-Brief.md`. The basis is version 21's page of record (`work/boards/phase-4/chat-16/20261209_Guide-Preview-V21.html`), the report as it stands with its five markers unfilled, and the board's build of 19:23 UTC (155,603 bytes, 34 pictures), its HTML, CSS and script, seen in two browser runs. Scores are also in `20261209_Chat-16b-CD-Scores.json`.

## Decision or verdict

- **K4 and C25-7 close.** Each scores 4 or more on all six criteria on version 21 at 1,440 and 390 px.
- **The report** keeps settled work in group B. It needs two Musts from the main session: an honest range for Phase 5's chats (A2) and B4's cost.
- **The board is not ready.** Craft and evidence honesty score 3. Four Musts for the builder, each a few lines of the script, lift both.

## Scores

| Item | Craft | Clarity | Brand fidelity | Usefulness | Evidence honesty | Accessibility |
|---|---|---|---|---|---|---|
| K4, `s-16-11-failure` | 4 | 4 | 4 | 4 | 5 | 4 |
| C25-7, `s-25-7-correct`, both switches on | 4 | 5 | 4 | 5 | 4 | 4 |
| The Gate 4 board as a page | **3** | 4 | 4 | 4 | **3** | 4 |

## Reasons

- **K4.** The caption zone now draws as a dashed outline, and "Citizens 18 to 24 reported voting / at 47.7 percent, down 37 points" reads clean in it on Charcoal at both widths (the frame is 270 px, a quarter, at each). The plate reads first as the misheard caption its caption names. Key 3's outline matches its legend (x 120 to 780, y 1,128 to 1,248). Clarity rises from 3 to 4; the rest stand as chat 14d scored them.
- **C25-7.** The photograph form's chip now ends at y 1,896, 24 px above the frame's foot. A pixel scan under the chip finds the foot line whole at 1,440 px (100 of 100 px dark) and at 390 px (94 of 94). The numeral keeps its size (46 px at 1,440, 39 at 390) and clears the notes. Craft rises from 3 to 4; the rest stand as chat 16 scored them. Neither width scrolls sideways.
- **Board, craft 3.** B1's explainer crops (`crop = (240, 190, 1600, 900)`) start below the evidence line and cut the left margin through "Staff". The two "true-size" crops are identical and show no chip. Every bordered picture draws 2 px under its file and is resampled (`* {box-sizing: border-box}` with `.pic img {border: 1px}`): the plates at 865 for 867 px, the pillar row at 1,088 for 1,090. The cards, the reply block and the tables are well set at both widths.
- **Board, clarity 4.** Eleven cards open on words, each with its facts, one recommendation and its reason. Group B is marked "Settled work: needs your answer by name", and the reply line counts every item.
- **Board, brand fidelity 4.** The guide's faces on Newsprint, with a dark theme. Red appears only in the wordmark and the plates' own pieces, and the kit draws every sketch.
- **Board, usefulness 4.** The Phase 5 proposal is printed word for word. The scores come by group, both checks' tables are drawn from their files, every text change is listed with the twelve answers named, and the 22 changed exports are listed.
- **Board, evidence honesty 3.** The four-width table prints "Sideways scroll 6, 15, 15" under a check that passed. Those are elements inside chapter 18's scroll-region and code-block specimens; the page's own scroll width equals the window at every width. "22 of 190 files" stands beside A1's 192. B1's crop alts describe a chip the picture does not hold. Every sketch is labeled, and B2's figures match the proof file.
- **Board, accessibility 4.** Every picture's alt carries its words, and the scroll regions take focus with a name. The builder reports axe at 0 at 1,440, 390 and 360 px in both themes; I did not run axe.

## Required changes

- **BM1 (builder).** Set B1's explainer crop to x 128 to 1,488 and y 140 to 880 of the 1,632 by 2,112 px back proofs. Both crops then hold the evidence line from the left margin, with "Illustrative data" on the proposed one, through the bars and "62 units", at 680 by 370 px true size. The alts and captions then match.
- **BM2 (builder).** In the four-width table, print the page's own sideways scroll (scroll width less client width: 0 at every width). If the overflow list stays, label it "inside chapter 18's scroll-region and code-block specimens, which scroll by design".
- **BM3 (builder).** Draw each picture at its file's pixels: `.pic img {box-sizing: content-box}`, or the rule as `outline` in place of `border`. Check one plate and the pillar row by pixel.
- **BM4 (builder).** `n_exp`'s filter drops the two `Web-Manifest-Icon` files. Match the exports manifest by its full name so the line reads "22 of 192 files". Both icons are byte for byte, so 22 stands.
- **RM1 (main session).** Section 9 plans Phase 5 in four chats after Phase 4 took nineteen against seven. Chat 19 holds five reviews of the assembled guide, two of them chapter by chapter at 1,440 and 390 px, then the fix pass and the register's sort. In Phase 4 a review chat covered two or three chapters (12, 14b, 15b), and each board's answers took a pass of their own (13b, 14d, 15d). Give a range sized from that record and name chat 19 as the likeliest to split, so A2 approves a cost Dustin can see.
- **RM2 (main session).** B4 sends the number form to "your finishing pass … by script" with no size. Say how many places change and in which chapters. It reaches chapter 02's H06 and chapter 06's own text ("Between 600 and 1,200 px", Rule 06.2), which runs through the systems chain (D4-1357). A script must also tell a size from other numbers: "1,080 by 1,350 px" has no unit after its first figure. Then make it in chat 17 with the other answers, or say why it is his work.

## Shoulds

- **BS1 (builder; the editor for the words).** A48's pair: give each crop's scale to the poster (about a third at board 3, about a seventh now). Say what moved. At board 3 the key's chip broke the card's lower rule. Now the key stands at the frame's lower right on a chip that keeps the frame's foot whole. The heading's "(CD16-M2)" names a fault the board 3 picture never showed.
- **BS2 (builder).** Add a "Why" column to the exports table from the decision log, such as the nine web and atlas pages at 374 bytes more each, A43 at one byte, and the poster's three files (DR-424). A1 approves them.
- **BS3 (builder).** The slide's true-size crop ends at x 1,700 and cuts "62 units". Take it to x 1,780, and start it below the mark it slices at its top edge.
- **BS4 (builder).** Rule 25.8's tent plate lost its overlay and switch (15c-GC-2), a change to the eye like Rule 25.3's; show it before and after. In the text table, the rows that read "1", "12" and "34" at board 3 and "None" now are the keys removed with the overlays; say so in the row.
- **BS5 (builder).** The cards cite the report's sections 3, 4 and 9. Add one line under "What you decide" that maps each to its panel. Say once that a phone shrinks the plates captioned "true size" to about two-fifths and that "opens the picture alone" shows true size. Mend "Item C1: item C1" and the gloss's "L8, L8".
- **RS1 (main session).** A1 says every section 9 check "passes but one, A43's PDF/UA-1". The Gate 3 report never names PDF/UA-1, which entered with chat 15's tools (DR-402). Say the section 9 checks that ran all pass, and the PDF/UA-1 check added since fails on A43 alone (B2).
- **RS2 (main session).** The Phase 5 items that change chapters (DR-372's hinge cards, DR-398's L8 minimum, Rule 13.4's sentence) carry no bytes against the 199,850 left after chapters 27 and 28. Say chat 17 measures them before they land.
- **RS3 (main session).** Section 3 says the board's score will be "in section 7". Put it in section 3 beside the other boards' page scores.
- **Low, for the register (editor).** K4's legend at 390 px breaks "from y / 840" and "y / 1,128". Bind both with no-break spaces in A21's legend words, at the finishing pass.

## Checks against the brief

- **Settled work.** A1 to A5 and C1 change no settled work. B1 to B4 sit in group B and in the reply line by name, and B5 asks nothing. EN15d-3's default resets allocations, which are figures the build reports (DR-271), and CE5 keeps S20's approved note.
- **Sketches.** All eight B1 pictures say "Studio sketch" and "no file in the guide or the kit has changed". B2's six pages are today's export, labeled "Today".
- **From the board alone.** Dustin can answer A2 to A5, B2, B3 and C1 from it. A1 needs BM2 and BM4. B1 shows its chip only if he scrolls the whole backs sideways, until BM1 lands. He can answer B4 on its principle but not on its cost (RM2).

## Risks for Dustin to weigh

- B1 puts three labels within two lines of the explainer's back: the kicker's "Illustrative", the evidence line's "Illustration" and the new "Illustrative data". The research brief draws the label the same way, as DR-360 asks.
- On C25-7 the photograph form's key "1" sits inside the photograph frame, about 1.3 in from the live area it numbers. The legend under the frame says what it marks.

## Tested

- Read my role file, Master Brief sections 1 to 7 and 11, the brief's sections 1, 2, 4.3 and 5, handoff V46 sections 1 and 2, the decision log's chat 16 and 16b sections, the report whole, the builder's notes, board 3's review and chat 16's scores.
- Browser run 1, after browsers.sh said "OK to open one" (19:26 UTC): version 21, one tab, DPR 2, at 1,440 and 390 px. K4 with its switch on and C25-7 with both switches ticked; boxes of the caption, outlines, chip, frame and notes; sideways scroll; plate and close crops; a pixel scan of the frame's foot under the chip. Closed.
- Browser run 2, after the same words: the board, one tab, DPR 1, at 1,440 and 390 px. Each picture's file and drawn size, and full-page captures that I viewed in parts. Closed.
- Read the board's CSS, the builder's crop and export-count code and the four-width results file; compared the exports folders by script and B2's figures with the CL16-1 proof file.
- Checked report figures: the export kinds sum to 192; the Gate 3 report never names PDF/UA; DR-341, DR-346 and DR-348 say what section 1 says.

## Not tested

- axe, the keyboard and the dark theme on the board, and the board at 360 and 1,024 px.
- K4 and C25-7 at 1,024 and 360 px, in the dark theme, and with switches off.
- B4's counts, the register's counts, and `gate_4_scores.py` run on this file.
- Each text-change row against the two pages; the reason for each changed export.
- Chapter 02's writing rules: not read. The words of the report and the board are the editor's.

## Rescore

Written December 9, 2026, 19:45 to 19:48 UTC, on the builder's fix turn (commit 35cfb39b; the board 163,752 bytes, 36 pictures). I looked only at what changed: the fixed board's text by script, the B1 and slide crops as files, and one browser run after browsers.sh said "OK to open one" (one tab, DPR 1, 1,440 and 390 px, closed). In that run I measured every picture against its file and captured Rule 25.8's pair.

| Criterion | Score | Reason |
|---|---|---|
| Craft | 4 | Both explainer crops hold the evidence line from the margin, the chip on the proposed one and the bars through "62 units". The slide crop starts below the mark and holds "62 units". At 1,440 px the 32 one-to-one pictures draw at their files' pixels, and the four 2x files draw at half by design. |
| Clarity | 4 | A line under "What you decide" maps the report's sections 3, 4, 7 and 9 to their panels. A48's pair says what moved since board 3, and the removed keys are named in the text table. |
| Brand fidelity | 4 | Unchanged. |
| Usefulness | 4 | Rule 25.8's plate stands before and after. The exports table now gives a reason for each of the 22 files. |
| Evidence honesty | 4 | The four-width table prints the page's own sideways scroll (0 at every width) and labels the scroll-region count. The count reads 22 of 192 files, and the B1 alts now match their pictures. The exports' Why column needs BM5. |
| Accessibility | 4 | The alts are true to their pictures. Neither width scrolls sideways. The builder reports axe at 0 after the fix at 1,440, 390 and 360 px in both themes; I did not run axe. |

**Landed:** BM1 to BM4 and BS1 to BS5. Also landed in the report: RM1 (six to nine chats, with chat 19 the likeliest to split), RM2 (about 147 places, Phase 5's first chat, chapter 06 through the systems chain) and RS2. RS3 waits on the main session's fill.

**Still open, one Must:**
- **BM5 (builder).** BS2's Why column gives seven reasons that are not in the record. The six chapter 24 and 25 PDFs read "The embedded Inter and Inter Tight subsets alone, the arrow change (DR-427); every page's drawing is the same", and page 20's proof reads "Page 20's pillar line with Inter's own arrows (DR-427)". The record has no row for them: D4-1322 covers only the nine pages and A43. The PDFs' reason comes from the builder's own object comparison in this chat, and page 20's from the builder too. Add to those seven rows "found by the board builder's comparison in chat 16b", or cite its D4 number once the main session logs the builder's routine call. Then the board is ready.

**Not tested in the rescore:** axe, the dark theme, 360 and 1,024 px; the editor's W-1 to W-48 one by one; the new text-table rows beyond the removed keys.
