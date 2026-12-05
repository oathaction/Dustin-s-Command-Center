# Chat 15c editor notes

Written December 5, 2026 by the editor. Brief: `20261205_Chat-15c-Brief.md`, section 4.1.

phase4_ch25_words.py: DR-417 done, 06:27 UTC

AX-12 words done, 06:38 UTC

Second pass words: the spec row and CD15c-S1 done, 07:09 UTC

second pass words done, 07:18 UTC

CD15c-S3 done, 07:30 UTC

opener caption done, 07:34 UTC

## Where I am

- 07:18 UTC: the second pass is done. The design director's figures (its "Words for, the second pass", 07:16 UTC) are in: the distance table's rows and every chapter 25 caption that names a scale. Handing back.
- 07:09 UTC, the second pass (DR-191, the creative director's look): CD15c-M1's spec row in Rule 25.7 and CD15c-S1's clause in Rule 24.9 are written. CD15c-M1's distance table rows and the chapter 25 captions' scales wait on the design director's figures under its "Words for".
- 06:27 UTC: item 1 (DR-417) written; `phase4_ch25_build.py --page-words A45` prints the new block 01.
- 06:38 UTC: AX-12's words (the poster's placeholder ratio line), at the design director's request relayed by the main session. Handing back.
- 06:34 UTC: item 1's read-through, item 2 (CD-S16), item 3's CR-S14 (the main session's relay of the design director's request) and item 4 (ED15b-1) done. Item 3's CD-S14 waits on a request from the engineer; AX-12 and CD-S15 need no words. Handing back.

## Routine calls

- D4-xxx | Slide 3's measure line reads "Citizens who reported voting, percent, by age, November 2020 and 2024, U.S.; scale from 40", one line of 90 characters, and S04's whole measure line joins the speaker notes after S04's title | CR-S14, the design director's one-line form. The line changes S04's form only: "by age" is Table A-1's own name, "November 2020 and 2024" is the source line's period for the two presidential elections, and chapter 14 asks the measure line to say where a scale above zero starts, so "scale from 40" stays
- D4-xxx | Rule 25.6 now says the slide's measure line takes one line and names what the chart counts, its period, its place and where its scale starts; its "On the slide" and "In the notes" rows say the same | The rule and its plate must agree once slide 3 prints the short form
- D4-xxx | ED15b-1: Rule 24.4's "Color in print" row keeps no measured figure, and D4-1206 stands | This round rebuilds A44 (DD15b-1, CD-S14), so 04:54 UTC's build stops being the build of record, and nothing checks a figure in a rule against the build that follows. The build already fails outside 60 to 85 percent, which is what the rule asks, and board 3 shows the shares from the new build of record
- D4-xxx | CD-S16: Rule 24.9's caption, its correct alt and the `p11-head` view's alt name the crop from the kicker to the source line, in the page's order | CD-S9 took the crop down to the source line; the alts follow the caption so a screen reader hears what the picture shows
- D4-xxx | The poster's placeholder ratio line reads "8:3, cropped from a 3:2 original · Black and white · Shot list, row 4" and names no file size | AX-12 makes the frame 1536 by 576 pt, exactly 8:3, so "About" goes. Rule 16.8's placeholder words are the ratio and the treatment, as A44's placeholders print them; the 6,400 by 2,400 px file stays in the specs' row
- D4-xxx | `HYPHENATION` keeps "unenrolled", which the explainer no longer prints | The list goes into every chapter 25 piece's words, so removing an entry changes every piece's words for no change in any drawing

## Words for

- **Engineer, A47 (CR-S14):** `PIECES['P05']['measure_line']` is "Citizens who reported voting, percent, by age, November 2020 and 2024, U.S.; scale from 40". It is 90 characters and 1,598.9 px at Inter 400, 36 px (Inter 4.0's advance widths, no kerning), 81 px inside the 1,680 px line. `speaker_notes` gain one paragraph, S04's whole measure line (154 characters), as the third, after S04's title and before its notes. The slide PDF's notes page, the `.pptx` notes and the reading PDF's text grow by it; D4-1231 lets notes run to a second page. The module stops with an error if S04's measure line loses any part the short form names, or if the short form passes 90 characters.
- **Engineer, A45 (DR-417):** block 01 sets ten lines by a greedy wrap at 160 pt (Inter 4.0 Regular, 11 pt, no kerning). The tightest line is the fifth, "ballot. On November 3, 2026," at 153.6 pt, and "voters rejected Question 3," sits whole on the sixth. If the proof splits "November 3" or "Question 3" across lines, or breaks "Ques-tion" at the soft hyphen (a name, which the hyphenation rule never breaks), tell me and I glue them with no-break spaces, as block 03's dates are.
- **Engineer, A48 (AX-12):** `PIECES['P06']['photograph']['lines'][2]` is "8:3, cropped from a 3:2 original · Black and white · Shot list, row 4": one line of 935.8 pt in the frame's 1,440 pt (Inter 4.0 Regular, 30 pt, no kerning), 86.5 pt shorter than the old line. No other line changes, so the placeholder's flow keeps its height.
- **Design director, chapter 25:** Rule 25.6's rule text and its "On the slide" and "In the notes" rows changed (CR-S14). The "In the notes" row names the whole measure line, as your Requests line suggested.
- **Evidence reader (later):** sign slide 3's short measure line against S04 (above) and DR-417's block 01. S04's own words and figures did not change.

## Done

Every change is in `work/build/scripts/phase-4/phase4_ch25_words.py` or `phase4_ch24_words.py`.

1. **Item 1, DR-417.** `PIECES['P01']['front']['blocks'][0]` (`'01 The rule now'`). Was: "In Massachusetts, a party’s members vote only in its primary, and an unenrolled voter, in no party, chooses one party’s ballot. On November 3, 2026, voters rejected Question 3, which would have put every candidate on one primary ballot, 61 to 39 percent." Now: "In Massachusetts, a party’s members vote only in its primary, and a voter in no party chooses one party’s ballot. On November 3, 2026, voters rejected Question 3, which would have put every candidate for Congress and state office on one primary ballot, 61 to 39 percent." The comment above it says DR-417 is applied, why "Congress and state office" (M.G.L. c. 50, § 1) and why the first sentence was trimmed (ten lines). Reason: DR-417, Dustin's "As recommended" on Q15b-8.
   - Read on the explainer for anything that quotes or leans on block 01. The front's alt names the three block heads only and stays. The grid view's alt quotes no block text and stays. Rule 25.3 says "the rule now" and quotes nothing, so it stays. No chapter 25 caption quotes block 01.
   - "Unenrolled": the explainer no longer prints it. Block 01 now says "a voter in no party", and the back's glossary already says "voters in no party" for the open-to-unaffiliated type, so the front and back use one term. No gloss is needed. "Enrolled" first appears in block 02 ("A voter enrolled in another party ... by leaving their party"), which glosses itself. Slide 2's speaker notes define "unenrolled" on their own and stay.
   - `front_source_line` keeps its figures and source: Yes 1,036,345 and No 1,613,458 give 39.1 and 60.9 percent, so "61 to 39 percent" holds.
2. **Item 2, CD-S16.** `R['24.9']` in `phase4_ch24_words.py`.
   - `correct_caption` was "Page 11’s head: the kicker, the evidence line, the spread’s headline and the measure line." It now reads "Page 11 from its kicker to its source line: the headline that states the chart’s finding, the measure line and the reading guide, then the evidence line, the bars with their values, the notes and the source line."
   - `correct_alt` now reads "An evidence page from its kicker to its source line: a two-line headline, a line naming the units counted and a short reading guide, then a label reading Illustration with a line naming the town’s budget, three bars with their values, a note and a source line."
   - `VIEW_ALTS['p11-head']` now reads "Page 11 at true size from its kicker to its source line: the spread’s headline The council sets the hours that 40 of 100 units buy., the measure line and the reading guide, then the evidence label Illustration with its grade line, three bars, public hours 40 units, the dark bar, facilities 35 and access 25, the notes and the source line."
   - The parts and their order come from `specs/a44-research-brief-01.json`'s `p11-head` parts, the words `a44.json` draws in that view and page 11's proof.
3. **Item 3.**
   - **CR-S14:** written as the design director asked (Words for, above). Rule 25.6's rule now reads "...with its evidence label and grade line. ... On the slide, the measure line takes one line and names what the chart counts, its period, its place and where its scale starts. A short source line names the publisher and the survey. The speaker notes and the reading file’s text open on the chart’s scope, then carry its own title, its whole measure line, its notes and its whole source line." The row "On the slide" now reads "The measure line in one line, 90 characters or fewer; the publisher and the survey, in 60 characters or fewer", and "In the notes" now reads "The chart’s scope first, then its own title, its whole measure line, its notes and its whole source line".
   - **CD-S14:** no request yet. The engineer starts page 12's chip flush first.
   - **AX-12 (06:38 UTC):** the poster's placeholder ratio line was "About 2:1, cropped from a 3:2 original · Black and white · Shot list, row 4" and now reads "8:3, cropped from a 3:2 original · Black and white · Shot list, row 4". I checked every place in both modules that names the photograph: the poster's alt ("a placeholder for a photograph of a resident at a hearing microphone") and Rule 25.7's correct alt ("a placeholder for a photograph") give no ratio or size and stay. No rule text or caption in chapters 24 and 25 names the poster photograph's ratio or file size, and chapter 16's shot list row gives no ratio. The poster's own size, 24 by 36 in, does not change.
   - **CD-S15:** no words needed, and none asked for.
4. **Item 4, ED15b-1.** I kept D4-1206: a figure in a rule changes with each build, and this round's A44 rebuild replaces the build of record the figure would come from (routine call above).

## Requests

None. The main session already relayed CR-S14.

### Second pass (DR-191), from `20261205_Chat-15c-CD-Look.md`

- **CD15c-M1, the rule (07:09 UTC).** Rule 25.7's "Date, time and place" row was "Inter 700 at +0.03 em: the date 96 pt, read from about 9 ft; the time and place 64 pt, from about 6 ft". It now adds: "Each Illustrative label sets one step under its item on the sign scale, 64 pt on the 96 pt date, 48 pt on the 64 pt venue and 30 pt on the 48 pt address, after its item on the same line. Where it does not fit, it moves to the next baseline with the item’s last words, so it never starts a line alone." The last sentence follows the drawn poster: the date breaks after "Thursday,", and "November 5" carries its label, since DD15a-2.1 never lets a chip start a line. The distance table's row names wait on the design director.
- **CD15c-M1, the distance table (07:18 UTC).** `R['25.7']['scale_labels']` is new: `{'64': 'Illustrative label on the date', '48': 'Illustrative label on the venue', '30': 'Illustrative label on the kicker and address'}`. The table prints each size's cap height and distance. `scale_rows['slabel']` was "Labels" and is now "Small heads and pillars", since that style sets Placeholder, Bring a question and the pillars. The spec row's 30 pt label now sits "on the 48 pt kicker and address", since the design director's row puts the 30 pt label on the kicker too.
- **CD15c-M1, the captions (07:18 UTC).** Each scale is the design director's figure at 1,440 px, and each caption says where it holds:
  - 25.1 (0.495) was "…with the scale’s styles set at true size beside it." It now ends "…with the scale’s styles beside it, both at about half of true size on a 1,440 px screen."
  - 25.3 (0.431): "…at a little over two-fifths of true size on a 1,440 px screen."
  - 25.4 (0.883): "…at about nine-tenths of true size on a 1,440 px screen."
  - 25.5 (0.183 of 1,920 px): "…each at about a fifth of its 1,920 px width on a 1,440 px screen."
  - 25.6 (0.375 of 1,920 px): "…at about three-eighths of its 1,920 px width on a 1,440 px screen."
  - 25.7 (0.313): "The poster at about a third of true size on a 1,440 px screen, with its distance table…"
  - The opener (0.153 to 0.154; at 390 px, 0.081 for the Letter pieces and 0.058 for the rest, by the main session's ruling on 15c-DD-1): "The pieces that travel with a report: the explainer’s front, the letterhead, the cover slide, the poster and the table tent standing, each named with its size. On a 1,440 px screen all five share one scale, about a seventh of true size; on a phone the two Letter pieces draw larger than the other three." The opener's alt drops "at one small scale" for "reduced to fit".
  - No other alt names a scale. Rule 25.8's caption names none, so it stays as it is.
- **CD15c-S3 (07:30 UTC), from the creative director's second look.** The poster prints no street address, so Rule 25.7 now says "web address" in two places: `scale_labels['30']` reads "Illustrative label on the kicker and web address", and the "Date, time and place" row reads "…and 30 pt on the 48 pt kicker and web address…". No other chapter 25 string mentions the poster's address.
- **The opener after CD15c-M2 (07:34 UTC).** The design director's opener now keeps one scale at every width: 0.153 at 1,440 px, 0.116 at 1,024, 0.125 at 390 and 0.112 at 360. That replaces 15c-DD-1's caption. The caption now reads "The pieces that travel with a report, drawn at one scale: the explainer’s front, the letterhead, the cover slide, the poster and the table tent standing, each named with its size. The scale is about a seventh of true size on a 1,440 px screen and about an eighth on a 390 px phone." The alt was "side by side, reduced to fit", and the pieces no longer sit side by side on a phone, so it now reads "Five printed and presented pieces drawn at one scale, each named with its size: …".
- **CD15c-S1 (07:09 UTC).** Rule 24.9's caption and the `p11-head` view's alt end with "The reading guide serves the whole spread, so it also names the lanes on page 10." The correct alt ends with "…so it also names the lanes drawn on the facing page", since that alt does not name page 11. This closes ED15c-1.
- **DR-417, after the build.** The engineer's A45 proof sets block 01 in ten lines as my wrap did, and "Question 3," is whole on line 6. The soft hyphen in "Question" is in the markup but does not break, so the name stays whole.

## Not fixed

| Code | Source | Where | What is wrong | Suggested fix | Why not made | Status |
|---|---|---|---|---|---|---|
| ED15b-1 | Fix brief 4.1, item 1 | Rule 24.4's "Color in print" row | No measured figure in the row | None: D4-1206 stands (routine call above) | A figure in a rule drifts with each build, and this round replaces the build of record | Closed by the call above, unless Dustin asks for the figure at board 3 |
| ED15c-1 | My read for CD-S16 | `s-24-9-correct`, page 11's reading guide inside the crop | The crop's reading guide opens "The lanes name who acts at each step", and the lanes are page 10's drawing, outside the crop | The creative director's CD15c-S1: keep the crop and say so in the caption and alts | None | Closed, 07:09 UTC (CD15c-S1, under Done) |

## Tested

- `python3 -I work/build/scripts/phase-4/phase4_ch25_build.py --page-words A45`, 06:27 UTC: block 01 prints the new text exactly. Later `--page-words A47`: slide 3's `measure_line` is the short form, and its notes' third paragraph is S04's whole measure line.
- Both word modules run with `python3 -I` after every edit, the new guards included.
- A sweep in my scratch (`c15c/editor/sweep.py`) checked 1,249 strings printed by both modules (pieces, pages, charts, chapter words, rules) and 16 more strings (view alts and the deck) read by import. It found no em or en dashes, no straight quotes, no exclamation marks and no filler or corporate words from the list (genuinely, really, truly, actually, leverage, underscore, reflect and others). I also read every changed string by eye against chapter 02's rules.
- I measured widths with fontTools on Inter 4.0 Regular (`/usr/share/fonts/opentype/inter/`, version 4.000) using a greedy wrap.
  - DR-414's printed wording sets 10 lines. The Congress wording with the old first sentence sets 11. DR-417's wording sets 10. These match chat 15b's figures.
  - S04's whole measure line measures 2,668.8 px at 36 px, the design director's 2,669.
- I viewed page 11's proof (`20261205_Research-Brief-01-Page-11-Proof-1632x2112.png`, reduced). I read `p11-head`'s parts in the A44 spec and the words `a44.json` draws in that view.
- Approved Rule 23.13 says nothing about a slide's measure line, so the short form does not conflict with it.

## Not tested

- I ran no kit build, generator `--check` or browser. A45, A47 and `s-24-9-correct` have not been seen with the new words, and the engineer's line checks decide the fit.
- My line counts come from a greedy wrap on advance widths. They ignore kerning, the browser's line breaking and the renderer's soft hyphens.
- "At true size" in the `p11-head` alt comes from the earlier alt. I did not measure it again.
- I did not open any source again. M.G.L. c. 50, § 1 and the Question 3 figures come from the evidence reader's chat 15b sign-off and the module.

## Board 3

Written 07:51 UTC from the board brief (`20261205_Chat-15c-Board-3-Brief.md`, sections 1 to 3 and 5.1), the builder's drafts ("## Board 3" in `20261205_Chat-15c-Design-Director-Notes.md`) and the first build, `work/boards/phase-4/board-3/20261205_Phase-4-Board-3.html`.

### Words for the board

Each entry is keyed as `board3_build.py`'s `EDITOR` reads it (`say(key, draft)`): `<item>_rec` replaces the item's "The studio recommends" line and `<item>_why` its reason. `W3` is the reply line. Each fact is kept as its source holds it. A3's and A4's entries (W2) follow the builder's calls as the main session relayed them.

- **A1, Chapters 24 and 25 as built.**
  - `A1_rec`: "Approve chapters 24 and 25 and the application kit’s files A44 to A49, with the poster as your answer to item A3 sets it, so they join the settled list."
  - `A1_why` (changed 07:58 UTC, after the creative director's third look): "The creative director scored every item of chapters 24 and 25 at 4 or more on all six criteria, and this chat’s three looks passed all nine items the short round changed. All 228 exports pass the kit’s size check. The pass that applies your answers also completes the list of words that ends each piece’s alt in chapter 25, which today leaves out a word glued to an Illustrative label."
- **A2, The print values of the seven brand colors.**
  - `A2_rec`: "Approve the seven values as the values a printer proofs: Newsprint as a light ink on white uncoated stock, and no Pantone ink until a printed proof shows one is needed."
  - `A2_why`: "The values come from the published profile for this paper and leave every screen color as it is. Only a printed proof can show whether one needs to move."
- **A3, The poster’s photograph (W2).**
  - `A3_rec`: "Print the poster with no photograph until one is commissioned. The guide keeps the placeholder as the poster’s photograph form, so a producer with a commissioned picture knows its frame."
  - `A3_why`: "Rule 16.8 already says a published piece with no photograph runs without one and keeps placeholders to the guide, templates and drafts. The placeholder’s words are notes for a photographer, and a resident at the library door has no use for them."
- **A4, The poster’s headline (W2).**
  - `A4_rec`: "Keep the headline in Inter Tight 800 at chapter 06’s spacing. The lines a reader acts on, the date, time and place, already set in Inter 700 and meet the benchmark."
  - `A4_why` (changed 08:00 UTC, the creative director's ask through the builder): "At 192 pt the headline’s capitals stand 1.94 in tall and read from about 16.5 ft. On the poster with no photograph that item A3 recommends, the headline sets at 288 pt, with capitals 2.91 in tall that read from about 24 ft. Set in Inter 700, it would lose the display face that marks the poster as ours, and the change would rewrite Rules 06.1 and 06.4 for one kind of piece." (288 × 0.7275 ÷ 72 = 2.91 in; 6 ft plus 1 ft for each 1/8 in over 5/8 in gives 24.3 ft, the benchmark the board's A4 table uses.)
- **A5, The producer route.**
  - `A5_rec`: "Nothing to answer. A producer can now make a research brief, a print piece or a slide from the README’s recipes, and a new simulated producer tests the route again in chat 16."
  - `A5_why`: "The engineer built one explainer and one slide by the route, and both pass every check. Chat 16’s producer has never seen the kit, so its run tests the README on its own."
- **B1, The arrow in our own fonts.**
  - `B1_rec`: "Add Inter’s four arrows, left, up, right and down (U+2190 to U+2193), to the guide’s two Latin font files."
  - `B1_why`: "The pillar line’s arrow then draws in our own face on every screen. Engineer P measured the cost at 92 to 96 bytes for each static face; the cost in the page’s variable font files is not yet measured."
- **B2, What an alt must carry.**
  - `B2_rec`: "At the next shared change to the kit, have the alt check count a run of words as carried only when the alt holds the whole run. Each approved alt the change would touch is listed for you before it lands."
  - `B2_why`: "An alt gives a reader who cannot see a picture the picture’s words. Today an alt can drop a word and still pass, as the explainer’s alt did when it dropped “bill” from “03 The bill”."
- **B3, Anything else in approved work.**
  - `B3_rec`: "Nothing to answer."
  - `B3_why`: "The engineer compared all 150 approved exports, A01 to A43, with their files from before this chat, and none changed by a byte."
- **C1, The low items.**
  - `C1_rec`: "Take each line’s default."
  - `C1_why`: "Each default names when its work happens."
- **W3, the reply line** (`W3`): "Board 3: items A1, A3, A4 and C1 as recommended; and by name, items A2, B1 and B2 as recommended." Items A5 and B3 ask nothing. A2 is named because Dustin asked to see the print values by name (DR-356), and B1 and B2 because they change approved work.

Reasons for the changes from the drafts:
- A1's draft reason, "Every item meets the bar on all six criteria", contradicted its own facts ("eight of nine pass") and named no reviewer. The recommendation now ties the poster to A3, since approving the chapters "as built" while A3 removes the placeholder would contradict itself. At 07:58 UTC the reason took the creative director's third look (all nine pass) and the main session's ruling on the alt word lists: they are completed in chapter 25's own renderers in the apply pass after board 3. The tent's standing alt also drops "Library" from "Wrenfield Public Library", so the sentence says "each piece’s alt in chapter 25" and gives no count.
- A2: "until a printer’s proof asks for one" made the proof the actor. It now reads "until a printed proof shows one is needed".
- A3: the reason now rests on approved Rule 16.8 ("A published piece with no photograph runs without one, and placeholders stay in this guide, in templates and in drafts"). It drops "reads finished", which is a judgment with no measure.
- A4: the same facts, split into two sentences.
- A5: "Information:" no longer opens the recommendation. "The test that counts is a producer who has never seen the kit" was a setup and payoff; it now says what chat 16's run tests.
- B1: "likely a few hundred bytes" was a guess and a hedge. It now says the cost is not yet measured.
- B2: the closing line "a word missing there goes unseen" read as a slogan. The reason now gives the case.
- B3: the reason now names what was compared.
- C1: "None of these changes what a reader meets today" repeated group C's introduction word for word, so it goes.

Checked by script: no em or en dash, straight quote, exclamation mark, or listed filler, hedge or corporate word in any entry. Each entry was also read by eye against chapter 02.

### The board's text, read for chapter 02

I read all 719 text lines and 67 alts of the first build, extracted to my scratch (`c15c/editor/board3.txt`), by eye and by script. The README sections are code and quoted as the README prints them, so they were left out of this read. Each fix below quotes the board, gives the change and names the rule it breaks. The builder owns `board3_build.py`.

1. **The opening paragraph**, "This board shows every page and piece and asks you to decide nine items in three groups". Two of the nine, A5 and B3, ask nothing, and the reply section says so. Write: "This board shows every page and piece and sets out nine items in three groups: five on chapters 24 and 25, three on approved work, and one that gathers the low items. Seven ask for your answer." (A contradiction between the board and itself.)
2. **A1's facts**, "and after its second pass eight of nine pass on every criterion". The creative director's third look passed the redrawn opener, so write "and after its second pass and third look all nine pass on every criterion". (Changed 07:58 UTC.)
3. **A3's facts**, "1,536 by 576 pt, about a sixth of the sheet". 1,536 by 576 pt is 19.8 percent of the 1,728 by 2,592 pt sheet, so write "about a fifth of the sheet". (A figure.)
4. **Group B's introduction**, "Each item here changes work you have already approved: the guide’s fonts and the kit’s alt check." B3 changes nothing. Write: "Items B1 and B2 change work you have already approved, the guide’s fonts and the kit’s alt check, so each needs your answer by name and the reply line names them. Item B3 asks nothing." (Accuracy.)
5. **B1's pictures**, "so its weight and height follow that face, not ours". Write "so its weight and height follow that face." (A contrasting pair; the next sentence already says the sketch loads Inter's own arrows.)
6. **A1, pages 8 and 9**, "Page 8 and 9 has no V5 page before it." Write "Pages 8 and 9 have no V5 page before them." The template's plural case is probably the cause. (Grammar.)
7. **Page weight**, "past the 15.5 MB line, reported and not cut to meet it (DR-271)". Write "past the 15.5 MB line; it is reported, and nothing is cut to meet it (DR-271)." (A corrective negation.) Also check the figure: the board prints the page of record at 15,389,482 bytes, while the builder's notes name 7ff791a4's page at 15,393,097. The board should print the page of record it names.
8. **The press readings**, "and the count of black-plate paints that overprint", with the head "Black-plate paints overprinting". "Paints" is the PDF's word for a drawing operation. Write "and how many marks in black alone print over the inks under them", with the head "Black-only marks printed over". (A term undefined at first use, H02.)
9. **"What the studio checked"**, "20261121_Platform-Specifications.json, checked 2026-12-01". Write "checked December 1, 2026". (H05: dates in words outside file names and data.)
10. **The draft reasons**: A5's setup and payoff, B1's hedge, B2's slogan close and C1's repeat of group C's introduction. Each is replaced by W1 above.

Left as they are: A4's "(an estimate, not measured)" states a limit honestly. ER15b-4's "may reach" matches a check that has not run yet. "Byte for byte" is the term the studio and the board use throughout.

**Found in the pictures' alts, for the engineer (not a board fix):** the kit's "Its words:" tail on chapter 25's plates splits runs at line ends and drops a word that is glued to a label. The poster's alt reads "Act · How to take" for the kicker "Act · How to take part". The letterhead's reads "Dear Chair"; "Whitcomb,". The tent's reads "Community workshop · Wrenfield Public"; "Library". The explainer's reads "As of December 1,"; "2026" and "Your"; "move". A screen reader hears the kicker without its last word. This is the same family as B2 (15b-MS-1). It is a kit change for the engineer at the next shared change, or now for chapter 25's plates if the main session rules it in.

"board 3 words and read done, 07:51 UTC"

"board 3 words updated: A1_why and fix 2, 07:58 UTC"

"board 3 words updated: A4_why, 08:00 UTC"

### After the creative director's board review (07:59 UTC)

- **M1, the opening paragraph** (the builder's opening text): the first build joined two versions of my fix 1 ("asks you sets out"). The paragraph should read: "Chats 15, 15b and 15c built, reviewed and finished two chapters: our research report in twenty pages, and the pieces that travel with it in print and on a screen. This board shows every page and piece and sets out nine items in three groups: five on chapters 24 and 25, three on approved work, and one that gathers the low items. Seven ask for your answer, and one reply at the end of the list takes every recommendation." I read it whole: each sentence parses, and the counts match the items (five, three and one) and the reply line (seven answers).
- **The Should, the press readings table** (the row heads `board3_build.py` prints from the preflight rows): name each press file by its piece, as the DR-416 table does. `PRESS_NAMES`: `{'A44': 'Research brief 01', 'A45': 'Explainer', 'A46': 'Letterhead', 'A48': 'Poster', 'A49': 'Table tent'}`. The head "Piece" stays. My fix 8 for the head "Black-plate paints overprinting" ("Black-only marks printed over") still stands if it has not been placed.

### After the four-width guide check (08:45 UTC)

The check ran on 0a2a7db1 and failed: `work/boards/phase-4/chat-15c/20261205_Guide-Check-Four-Widths-Results-Failed.json`. The main session ruled that all six faults are fixed in the apply pass after board 3.

- **`A1_check`**, a paragraph under item A1's facts: "The guide check ran on the final page at four screen widths and found 24 failures, the same six faults in chapters 24 and 25 at every width: print plates whose type sits off the screen scale without the note the build asks for, the live-area keys on two plates set under 13 px, page numbers set in their dark page’s own color, two names for one red job, a failure caption that quotes its wrong tagline whole, and one part of a drawing that a high-contrast display setting erases. None of them changes what you decide here. The pass that applies your answers fixes all six and runs the check again, and chapters 24 and 25 join the settled list once it passes."
- **`V20_note`**, the version 20 slot in place of its link: "Version 20 of the chapters page publishes after the pass that applies your answers, once that pass’s four-width guide check passes. The pictures on this board come from the page of record."
- **For the apply pass, a proposal; the words module changes then.** Rule 24.12's failure caption and alt in `phase4_ch24_words.py` stop quoting the misquoted tagline whole. The check found the misquote twice, the first time as the plate's drawn line running into its caption. The drawing's own misquote (`fail_tagline`) is the demonstration and stays; whether the check exempts the drawing is the builder's and engineer's call.
  - `R['24.12']['failure_caption']`: was "<strong>Fails Rule 24.12.</strong> The back cover’s tagline reads “A country that answers to the people,” one word off the locked line." Proposed: "<strong>Fails Rule 24.12.</strong> The back cover’s tagline changes one word of the locked line: “its people” becomes “the people”."
  - `R['24.12']['failure_alt']`: was "A dark back cover with the tagline A country that answers to the people., whose last words differ from the locked line." Proposed: "A dark back cover whose tagline changes one word of the locked line, ending on the people where the locked line ends on its people."
  - Neither proposal holds the misquoted line whole, and each names the one changed word. The script found no dashes, straight quotes or listed words in them.
