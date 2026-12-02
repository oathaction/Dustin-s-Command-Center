# Chat 14b review: accessibility (AX)

Started December 1, 2026, 23:56 UTC (read with `date -u`). Reader: oa-ux-accessibility-lead, as a critic. Brief: `work/handoffs/phase-4/20261201_Chat-14b-Review-Brief.md`, sections 2, 4 (named places 1 for the AL rows, 7, 8, 9 and 13), 5 ("Accessibility (AX)"), 6 and 7. Page of record: the strict build of commit 195d7506's tree in `scratchpad/c14b/main/guide.html`. Scratch: `/tmp/claude-0/-home-user-Dustin-s-Command-Center/720e708c-26eb-5d5b-9f1c-9889b1d2f4f0/scratchpad/c14b/review/accessibility/`.

## Where I am

**Done, 00:28 UTC (December 2).** Every check in my lens has run; the report below is final unless the main session sends me on. Browser batches (each after the gate read "OK to open one", one browser, closed after): 00:03 to 00:05 UTC (the guide at 1440 px), 00:08 to 00:13 UTC (390, 360, 320 and 720 px, forced colors, text spacing), 00:22 to 00:26 UTC (the working email, the transcript, the overlays, Rule 23.21's lines at 390 px). No file edited but this report.

How I read the page of record's inputs while the fix pass edits the live files: at 23:57 UTC I took commit 195d7506's exports, kit, generators, chapter JSON files and chapter 19's generator into my scratch by `git archive`, and at 00:01 UTC I dumped both generators' `--page-words all` while they still matched HEAD. Every finding below is about the page of record; the fix pass's first turns (commits 7f4f2be1, d8af83ca, f514f675) may already have closed some rows, and I have not read them.

A note for the main session, not a finding about the chapters: at 23:59:42 UTC someone ran `tools/pdf_tags.py` on the repository's A43 PDF, and the rewrite (same size, 693 bytes differ: the tool renumbers the metadata object, 409 to 408, on a second pass) went into snapshot commit 7f4f2be1. I ran the tool only on copies in my scratch; my copy's output is byte for byte that file. The brief's section 5 tells readers to run `pdf_tags.py <pdf>`, and the tool rewrites the file it reads. The engineer's rebuild of A43 (AL14-4, AL14-5) replaces the file anyway; a later brief should tell readers to run the tool on a copy.

## 1. Score

**3 of 5.** Contrast on every export I measured, the caption files, the PDF's tags, the working email and the keyboard path through both chapters all pass. A screen reader still hears 19 sizes as measurements where the pictures say "our estimate, not measured", and on a phone two links with the same words open two different pages; most of the AL rows held for this fix pass are still open on the page of record.

## 2. Must fix

### AX-1. Nineteen frames tell a sighted reader a size is our estimate, and their alts state it as fact

- **Where:** the frames' alts, `PAGES[...]['view_alts']` and the frame words in `work/build/scripts/phase-4/phase4_ch22_build.py` and `phase4_ch23_build.py` (the editor's word fields); the labels themselves come from `kit-frame.mjs`'s `kf-est` lines.
- **What is wrong:** each of these frames prints a label inside the picture, such as "Every place and size here: our estimate, not measured", and the frame's alt, the only words a screen reader gets, gives the sizes and places with no word of estimate or measure. A reader who cannot see the picture takes our guesses for measurements. That fails 1.1.1 (the alt does not serve the equivalent purpose), AL-63's "an alt that carries every word it shows" (D4-211), and CLAUDE.md's honesty rule. The 19, read by script from the page of record at 1440 px:
  - `s-22-2-correct`: A25 `email-600` and `email-375` ("The banner drawn at the email’s width: our estimate, not measured").
  - `s-23-opener` and `s-23-8-correct`: A32 `profile-1440` and `profile-390` ("The grid’s 3:4 cut and every size here: our estimate, not measured").
  - `s-23-opener` and `s-23-4-correct`: A30 `profile-1440` and `profile-390` ("Every place and size here: our estimate, not measured").
  - `s-23-5-correct`: A35 `x-grid` ("Each square cut to 2:1 in X’s grid: our estimate, not measured") and A37 `x-card` ("The card cut to 2:1 at X’s column, 506 px: our estimate, not measured").
  - `s-23-6-correct`: A31 `profile-1440` and `profile-390` ("A portrait card 430 px tall: our estimate, not measured").
  - `s-23-16-correct`: A39 `thumbnail-feed-360` ("The title’s and the channel line’s sizes: our estimate, not measured").
  - `s-23-18-correct`: A40 `profile-390` ("… the grid’s 3:4 cut: our estimate, not measured").
  - `s-23-21-correct`: A41 `company-390`, `company-1440`, `personal-390`, `personal-1440` (two labels, "measured December 1, 2026" and "our estimate, not measured").
  - `s-23-24-correct`: A37 `linkedin-card` ("The card whole at 1.91:1, at 552 px and 390 px: our estimate, not measured").
  The plates' live text around these frames carries the label in three plates only (`s-23-4-correct`'s legend, `s-23-16-correct`'s legend, `s-23-21-correct`'s row labels).
- **Fix:** each alt ends with the frame's label words, as printed ("Every place and size here is our estimate, not measured."). Then the word-by-word check of AX-3 finds no `kf-est` line missing from any alt.
- **Owner:** the editor.

### AX-2. Two lines with the same words open two different pages (Rule 23.21)

- **Where:** `s-23-21-correct`; the line template for wide page frames in `phase4_ch23_build.py` (D4-564's form, filled from width and theme), with the editor's words.
- **What is wrong:** the plate holds two links, each reading "Open the 1440 px page in the light theme at true size". One opens `20261201_LinkedIn-Company-Page-1440x485.png`, the other `20261201_LinkedIn-Personal-Profile-1440x555.png`. Both sit in the same figure under the same heading, and under 48em the row labels that name the company page and the founder's profile hide with their frames (D4-560), so a phone reader sees and hears the same line twice. A list of links shows two identical names. That fails 2.4.4 (Level A): neither the link's words nor its programmatically determined context say where it goes. D4-564's form works in chapters 20 and 21 because each page plate shows one page; here one plate shows two pages at the same width and theme. Read at 390 px in the browser, the plate's visible sequence ends: the company page's 390 px frame, the founder's profile's 390 px frame, then "Open the 1440 px page in the light theme at true size" twice. Rule 23.15's one page line (YouTube's channel page) passes 2.4.4 on its own but tells the reader nothing about which page.
- **Fix:** name the page in the line: "Open the company page, 1440 px, light theme, at true size" and "Open Dustin Cathcart’s profile, 1440 px, light theme, at true size"; Rule 23.15's line names the YouTube channel page the same way.
- **Owner:** the editor (words) and the design director (the template in `phase4_ch23_build.py`).

## 3. Should fix

### AX-3. Most frames' alts leave out words the frame shows (AL-63)

- **Where:** the view alts in both generators (the editor's fields); A40's alts in `work/build/app-kit/renderers/social.mjs`, line 735.
- **What is wrong:** 54 of the 96 frames in chapters 22 and 23 show words their alt does not carry (script: every text run in a frame, compared word by word with the frame's `aria-label`; `out/altcheck.txt`). Beyond AX-1's estimate labels, they fall in three kinds:
  1. Our own part labels and measurement notes drawn in the frame, such as A22 `threads-sizes` ("84 px: Threads’ profile at 1440, measured on a public Threads profile, November 25 and 28, 2026", where the alt says only "the sizes measured on Threads"), A23 `header-1440`, A28 `1440` and `390`, A39 `channel-1440`, A41's pages.
  2. Words of our own export shown inside a platform frame, where the alt names the export but not its words: A40 `photo-2-app-390` ("The chart’s photo full screen on a 390 px phone in TikTok … every word of the photo clear of them": none of the photo's 21 runs, values, record line or "2 of 5"), A35 `x-grid`, A34 `feed`, A33 `x-feed`, `threads-feed` and `linkedin-feed`.
  3. Whole pages of words (the working email's frames A29 `600-light`, `375-light`, `375-dark`, `600-images-off`, `375-light-screen`; Substack's post screens A26 `1440-screen`, `390-screen`, `390-end`, `1440-chart`, `390-chart`; A28's welcome emails). An alt cannot hold an email. AL-51 sends the reader to the export by a line, and chapter 22 has no such line yet (AL13b-4).
- **Fix:** kind 1, the alt ends with the label words; kind 2, the alt adds "Its words: …" from the export's own full alt (the same words A40 `photo-2`'s alt already has); kind 3, the alt says the frame shows the working email's (or the post's) first screen, "every word as in the email file", and AL13b-4's line opens that file at every width. Then run the same word-by-word check as a build test, as `alt_misses` already does for A38.
- **Owner:** the editor; the engineer for A40's alt join (AX-6).

### AX-4. Chat 13b's eleven failure pictures carry short alts without their words

- **Where:** `phase4_ch22_build.py` and `phase4_ch23_build.py`, the failure alts of `s-22-4`, `s-22-6`, `s-22-7`, `s-22-8`, `s-23-2` and `s-23-4` to `s-23-10`.
- **What is wrong:** each is a `role="img"` picture (D4-211, D4-299: "a picture's alt says all its words"), and each alt describes the fault without the words the picture shows. Example, `s-22-8-failure`: the alt reads "Failure case: do not publish. An email shrunk on a phone screen, its words too small to read.", and the picture shows "Explainer · Newspapers", the headline "Newspaper publishers employed fewer than a quarter as many people in 2023 as in 1998" and its deck. Chapter 23's chat 14 failures (`s-23-11` to `s-23-24`) all end "Its words: …" and pass the same check, so the two halves of the chapter now differ.
- **Fix:** each of the eleven alts ends "Its words: “…”; “…”." in chat 14's form.
- **Owner:** the editor.

### AX-5. Chapter 23's X, Threads and Instagram plates and its LinkedIn link frames shrink on a phone with no line to their files

- **Where:** layout in `phase4_ch23_build.py` (the design director), line words (the editor).
- **What is wrong:** D4-720 and D4-846 give chapters 22 and 23 DR-332's phone treatment "wherever they show a wide frame". Chapter 23's chat 14 plates have it (D4-817: eight frame lines, three page lines, the PDF's line and four caption-file lines). Chapter 23's chat 13b plates and two chat 14 LinkedIn frames have none. At 390 px, measured: A35's six slides draw 139 px wide (scale 0.129; the tracker's numerals at 1.7 px, the kicker at 4.6 px), A34 `portrait` and `square` 139 px (0.129), A32 `profile-1440` at 0.314 (4.1 px words), A30 `header` at 0.196, A36 `story` and A33's cards at 0.272, A37 `linkedin-card` and A33 `linkedin-feed` at 0.292 (3.8 px). AL-71 names "LinkedIn's … link card" among the wide frames that take a line. No criterion fails (each is a named picture), so this is the guide's own standard, as AL13b-4 was.
- **Fix:** under 48em, a line under each of these rows that opens its export at true size (A30's header, A33's three cards, A34's two files, A35's six slides and four squares, A36's story; for A37's link card, the share image it draws), in D4-817's form; or stack A35's slides one to a row at phone width, so each draws at the column's width.
- **Owner:** the design director (layout) and the editor (words).

### AX-6. A40's alts run the photo's words together

- **Where:** `work/build/app-kit/renderers/social.mjs`, line 735: `words = strip(h)` joins every text run with a space.
- **What is wrong:** photo 1's alt reads "Finding · Documented: a Census Bureau survey The homeownership rate …" and "… 2015 and 2025 1 of 5."; photo 2's lists its labels in drawing order, "2015 2025 35.0 58.5 70.0 75.4 78.9 37.0 Under 35 60.8 35 to 44 …", values parted from their groups. A screen reader hears "2025 1 of 5" as one figure. The guide's frames read these alts (TikTok gives a photo no alt field, so the guide is where they are read).
- **Fix:** join runs with ". " where a run ends without a stop, and for photo 2 give the chart's labels in pairs ("Under 35, 35.0 in 2015 and 37.0 in 2025; …") or leave them to the chart's own alt that follows ("The chart: …").
- **Owner:** the engineer (the join), the editor if a written alt replaces it.

### AX-7. The transcript sets its "On screen" lines after the words, not at their times

- **Where:** `renderers/video-frame.mjs` (the transcript writer), `20261201_Video-S04-Transcript.html`; with AL14-2.
- **What is wrong:** AL-59 asks "in order every spoken word …, an 'On screen:' line for every word a frame shows that nobody says". The file prints the 34 cues as a list, then an "On screen" heading with three lines (0:00, 0:03, 0:08). A reader meets the chart's values and its source line 26 cues after the voice reaches the chart. The 0:00 line also names "The Oath & Action monogram, L8", a studio code (AL13b-8's kind).
- **Fix:** in AL14-2's rewrite (one paragraph a frame, with its start time), each frame's "On screen" line closes that frame's paragraph; "L8" goes ("The Oath & Action monogram at the top right of every frame").
- **Owner:** the engineer (the writer) and the editor (`PAGES['A38']['transcript']['on_screen']`).

### AX-8. The PDF's last page breaks the locked tagline and the address

- **Where:** `renderers/document.mjs`, A43 page 6.
- **What is wrong:** the tagline "A country that answers to its people." reaches the structure tree as two `NonStruct` runs outside any `P` ("A country that answers" / "to its people."), so it reads as two fragments. The address breaks after its own hyphen, "oathandaction.org/charts/household-" over "income-by-fifth", so a reader cannot tell whether the hyphen belongs to the address; `pdftotext` already reads it as "householdincome-by-fifth".
- **Fix:** the tagline as one `P` (the line break by layout only); the address broken after a slash, never at its own hyphen.
- **Owner:** the engineer.

### AX-9. Rule 22.1's failure picture is aria-hidden but not inert, so a plain axe run still fails it

- **Where:** `phase4_ch22_build.py`, `s22_1_failure()`.
- **What is wrong:** axe 4.10.2 on chapter 22 reports 3 color-contrast violations at 1440 and 390 px, the three red buttons (2.95 to 1). AL13b-1 asked for the drawing to be `inert` and `aria-hidden`; the fix (commit 885dde09) set `aria-hidden` only. With `inert` added in the browser, axe finds 0 (tested). The guide check exempts the plate, so nothing fails there, but any reviewer's tool will report it.
- **Fix:** `inert` on the drawing's wrapper, as on every kit frame (D4-136).
- **Owner:** the design director.

### AX-10. Exports with no alt field carry no `carried_by` in the manifest (AL14-9, widened)

- **Where:** the exports manifest, written by the kit.
- **What is wrong:** AL14-9 names the three page PNGs and A22's 400 and 800 px avatars. Chat 13b's exports for fields that take no alt carry neither an alt nor `carried_by` either: A22 `1080` (the avatar), A23 (the wordmark), A25 (the email banner), A27 (the share image), A28 (the welcome image), A30 (X's header) and A36 (the story). AL-69 asks `carried_by` wherever a platform gives no alt field, so a builder knows which text must carry the picture's words.
- **Fix:** `carried_by` on each, from AL-43, AL-45a and AL-49's words (for example A30: "the bio, which repeats the tagline word for word").
- **Owner:** the engineer.

### AX-11. A38's landscape end frame numbers its legend 1, 2, 3, 5

- **Where:** A38 `1920-end`'s overlay legend.
- **What is wrong:** layer 4 (YouTube's watermark) is left out because YouTube hides it during end screens, so the key jumps from 3 to 5; a reader looks for a 4.
- **Fix:** number the end frame's layers 1 to 4, or keep the watermark's box with the words "hidden while the end screen shows".
- **Owner:** the engineer and the editor.

### AX-12. A29's content line runs through the first letter of every line

- **Where:** the overlay of A29's 375 px frames (`s-22-opener`, `s-22-8-correct`, `s-22-10-correct`), drawn by `work/build/app-kit/renderers/kit-frame.mjs`; layer 2, "Content, 343 px".
- **What is wrong:** with the switch on, the dashed line marking the content box sits on the text's own left edge, so its dashes run over the first glyph of every line ("The Census Bureau…", "employees…", "Finding…" in `s-22-8-correct`; "Oath & Action, 100 Example…" and "Unsubscribe…" in `s-22-10-correct`), seen in all three frames at twice size. DQ-4 sets each line "on the outer side of the box it marks, so it never crosses a word". A reader who turns the overlay on to see the margin loses the left edge of the letters it marks.
- **Fix:** draw the content line 2 px outside the box, in the padding, as DQ-4 draws the other layers' lines.
- **Owner:** the engineer.

## 4. The named places

1. **The register's AL rows.**
   - AL13b-2 stands: `PAGES['A35']` has no `x_post`; the one post runs 444 characters.
   - AL13b-4 stands for chapter 22 (no line at any width; at 390 px A26's, A23's and A28's 1440 px frames draw at 0.204 of size, 2.7 px words; A23's 3,180 px wordmark at 0.092). Sharpened: chapter 23's chat 13b plates and A37's link card need the same (AX-5).
   - AL13b-5 stands: the outer table and the body carry `background-color:#DCD9D2` inline and no `e-np` class; rendered at 800 px with a dark color scheme, the gutter at x 20 is #DCD9D2 beside the #121212 column.
   - AL13b-3 (closed in chat 14 by DQ-4) confirmed on the four plates chat 14 did not measure: with each row's own switch on at twice size, 91, 89 and 94 percent of the overlay's pixels on A22 `1080`, A23 `3180` and A25 `1100` stand at 3 to 1 or more against the pixel under them, and 78 percent on A29 `375-dark`; the circle, B's box and the capitals box show their Newsprint twins on Charcoal.
   - AL13b-6 closed: DQ-4's numeral "2" sits inside the footprint box at the lower left and the words sit in the legend under the frame ("The avatar’s footprint, our estimate, not measured"); the tagline is clear (seen in the forced-colors capture of `s-23-4-correct` and the capture set).
   - AL13b-7 stands and has grown: chat 13b counted 27 "Show the safe areas" switches in 9 plates; the page of record has 53 switches in chapters 22 and 23 (47 "Show the safe areas", 6 "Show the margin and the band"), and 41 of them sit two to six to a plate under one name: `s-23-23-correct` 6, `s-23-19-correct` 5, `s-22-2-correct`, `s-23-4-correct`, `s-23-7-correct` and `s-23-11-correct` 3 each, nine plates 2 each. Each switches only its own row (all 53 checked by keyboard), so 4.1.2 passes; 2.4.6 asks a label to describe its purpose, and six identical labels in one figure do not. The fix brief's item 8 stands as written.
   - AL13b-8 stands, sharpened: "the lockmark" appears 31 times in the generators' words, in 16 export alts (A33's three cards, A34, A35's six slides and four squares) and A40's five photos; A38's nine frame alts say "the L8 monogram", and those alts serve the video's poster on our pages (AL-69); the transcript says "L8"; A23 and A25's alts say "L3". Each is a studio code a reader outside the studio does not know. A38's three chart-frame alts also print "Table A-1 , reported" with a space before the comma.
   - AL13b-9 stands: the manifest's A34 `square` entry has no alt pair.
   - AL13b-10 stands on all three counts: Rule 22.9's row names 1.4.1 and its words say nothing of underlined links; Rule 22.6's names 1.4.3 and 1.4.11 and its words state no contrast; Rule 22.8's leaves out 2.4.2.
   - AL14-2 stands (34 cues, each a list item opening "Dustin Cathcart:"), sharpened by AX-7.
   - AL14-3 stands: no rule in chapter 23 holds the word "flash"; Rule 23.12's row still names 2.3.1.
   - AL14-4 stands: page 5's sentences reach the text as "United States.Retrieved" and "2026.Survey".
   - AL14-5 stands: page 2's Figure holds "3.0%3.0%" to "51.6%51.6%"; heads reach the text in capitals ("EACH FIFTHʼS SHARE OF INCOME, 2025" through pypdf).
   - AL14-6 stands: chapter 23's export links open the four caption files, the PDF, eight frames and three pages, and none opens the transcript.
   - AL14-7 stands: "The step: Comment on the American Community Survey by January 4, 2027." with no docket or address.
   - AL14-8 stands: Rule 23.13's row names 1.1.1 and 1.4.3, Rule 23.19's 1.4.3.
   - AL14-9 stands, widened (AX-10).
7. **The video frames and their files.** Pass, with AL14-2, AL14-6, AL14-7 and AX-7 open. Both caption formats hold the same 34 cues, words and times; UTF-8, no BOM; one line a cue at 34 characters or fewer; 1.0 to 2.7 s a cue; 19.4 characters a second at most; no overlap, no cue settings, no `STYLE` or `::cue`; "Dustin Cathcart:" and the voice tag on cue 1 only (AL-72). The title frame's question and the end frame's step set large (112 px landscape, 82.5 px upright, bold) at 13.29 to 1; every word on the eight frames the chapter draws and their safe-area twins passes (Tested 4; DR-350's version B, `1080-s04-short`, is on no plate and was not measured); captions sit on the opaque Charcoal band.
8. **LinkedIn's document post (A43).** Pass, with AL14-4, AL14-5 and AX-8 open. `pdf_tags.py` on a scratch copy: marked, `/Lang en-US`, the title in the info dictionary and XMP, `DisplayDocTitle true`, not encrypted, 6 pages, 8 Figures all with alts, one H1 and five H2, a table with `TH` (scope) and `TD` (headers). The tree's order is the page's order on all six pages; nothing untagged. Every one of the 303 words passes contrast (lowest 5.49 to 1).
9. **The phone.** No page scrolls sideways at 390, 360 or 320 px, nor at 720 px (200 percent of 1440). Every live word outside a picture is 13 px or more. Chapter 22 has no line under any wide frame (AL13b-4). Chapter 23's new plates carry their lines and hide the three wide page frames under 48em; its chat 13b plates and the link card do not (AX-5); Rule 23.21's two page lines read the same (AX-2). Plates wider than the column (`s-22-2`, `s-22-3`, `s-22-9`, `s-22-11` failures, the files tables, `s-23-3-correct`, the captions extra, `s-23-20-correct` at 320) scroll inside their frame, each with `tabindex="0"` and its hint shown.
13. **Chapter 19's map.** The rows chats 13b and 14 added are in `MAP` as their notes say (C-212, C-223). 2.3.1 still reads "part", "chapter 23 owes the flash test for video" (AL14-3). For my chapter 19 turn (fix brief 3.4), once the owners' rows land: 23.12 joins 2.3.1, which then reads Met; 22.9 joins 1.4.1 if its row gains the underline; 22.6 joins 1.4.3 and 1.4.11 if its row gains its inks' contrast; 23.13 and 23.19 as AL14-8's fix lands. Two things the map already says that the chapters now contradict: 1.4.2's reason reads "No product plays sound; chapter 23 if a page ever does", and chapter 23's video has sound, which on our pages waits for Play (Rule 16.13), so the reason needs new words; and 2.4.2's row already lists 22.8, while Rule 22.8's own row leaves 2.4.2 out (AL13b-10).

## 5. For Dustin

- **Forced colors repaint the kit's frames.** In Chromium's forced-colors emulation the plate stage keeps its Newsprint, but every kit frame inside it takes system colors, because the surface classes set `forced-color-adjust: auto`: a frame's Newsprint ground and its Charcoal band both turn black, so the band its alt names no longer shows. The words stay readable and the overlays, numerals and switches stay visible. The same CSS draws the approved chapters' frames (16, 20 and 21). Recommendation: at the next shared kit change, `forced-color-adjust: none` on `.oa-app-art`, so a frame shows as drawn, as an image does; board 2 by name, since it touches approved chapters' plates.
- **A01's approved alt** names the sign-off "the lockmark" (AL13b-8). Recommendation: board 2 shows it beside the fixed alts of chapters 22 and 23, so one word serves every card.
- **DR-350 (S04 on a phone):** board 2 shows version B's caption file without the whole source line beside AL-73's three options (description and transcript only; a WebVTT `NOTE`; the voice reading the line, with its length). Version A's captions pass every check above.
- **DR-351 (S95's story crop):** Instagram takes no alt text on a story (AL-45a), so board 2 should say beside the proposal that every word on it also sits in the S95 post's words and alt.

## 6. Tested

All in my scratch; Chromium through Playwright 1.63.0 with axe-core 4.10.2, one browser at a time after the gate read "OK to open one", one context at a time, closed after each batch.

1. **Caption files** (script, 00:00 UTC): both `.vtt` and both `.srt` parsed; the results under named place 7.
2. **Transcript** (read and parsed): `lang="en"`, `h1` the question, `h2` "Transcript" and "On screen", 34 list items each opening "Dustin Cathcart:", three "On screen" lines after the list, the table link labeled "(Illustrative address)", the step line without its docket.
3. **Frame alts against their words** (browser at 1440 px, 00:03 to 00:05 UTC; script after): 96 frames, every visible text run inside each frame's drawing compared word by word with the frame's accessible name; 54 frames miss words; 19 miss an estimate or measure label (AX-1). 26 top-level pictures outside frames: chat 14's 15 failure pictures miss no word; chat 13b's 11 miss theirs (AX-4); `s-22-1-failure` misses none.
4. **Contrast on the exports' pixels:** word boxes measured in the guide's frames at 1440 px and scaled to each export, ground the box's most common colour, ink the 90th percentile of the differing pixels: 446 runs, 335 distinct word and export pairs, on 41 export views (A27, A30, A33 x3, A35 slides 1 to 6, A36, A38's eight frames on the chapter's plates and their eight safe-area twins, A39 banner, channel page, Shorts cover and thumbnail, A40's five photos, A41's two covers and two pages), Newsprint, White and Charcoal grounds, the Charcoal bands included. 0 under threshold; lowest 5.49 to 1 (Deep Stone on Newsprint); Charcoal-band runs 7.26 and 13.29. A43's six pages rendered at 1,080 px by `pdftoppm`, word boxes from `pdftotext -bbox`: 303 words, 0 under 4.5, lowest 5.49. Identity images (A22, A23, A25, A27, A28, the email's five pictures): opaque RGB, letters 13.29 to 1 on their own ground, red 4.49 on Charcoal.
5. **The guide at 1440 px** (00:03 to 00:05 UTC): axe on each chapter, chapter 22 3 color-contrast violations (AX-9), chapter 23 0; 20 and 60 incomplete color-contrast items, the most common "only non-text characters" (the plate glyphs) and "background could not be determined". No landmark inside any plate (six unnamed `section` elements inside A43's hidden frame drawing). 1,218 and 2,019 live text runs, none under 13 px. Tab walk from each chapter's heading: 156 and 240 stops, none inside a frame, none covered, every one with its ring. All 53 switches 44 px tall (label), each toggled by Space only its own row's overlay and legend, and back.
6. **The guide at 390, 360, 320 and 720 px** (00:08 to 00:11 UTC): no document wider than its window; 0 live words under 13 px; frames' drawn scale and smallest drawn word per frame; every export line's address resolves to a file in the exports folder; axe at 390 px as at 1440; tab walk at 390 px: 153 and 243 stops, none entirely hidden by the masthead (1 and 3 partly under it at the moment of focus), all with a ring. The inert test for AX-9.
7. **Forced colors** (emulated, 1440 px, 00:12 to 00:13 UTC): six plates captured with every switch on and looked at (`s-22-2`, `s-22-9`, `s-23-4`, `s-23-11`, `s-23-23` correct and `s-23-19-failure`).
8. **Text spacing** (1.4.12's four values on both chapters' live text, 1440 px): no clipped element, no sideways scroll.
9. **The working email, static:** `lang="en"` on `html` and the wrapper; the title equals the subject; 12 layout tables, all `role="presentation"`, no `th`, `scope` or `summary`; no `outline:none`, `nowrap`, `text-size-adjust:none`, `@font-face` or `<link>`; every image with alt, width and height, decoration `alt=""`; 7 links, each named by its words; the plain-text part holds every address the HTML links, each web address labeled Illustrative, no line of symbols; no zero-width character.
10. **The working email in the browser** (00:22 UTC), served from my snapshot of the exports: 600 and 375 px, light and dark color schemes, images on and off (every image request refused), eight cases: axe 0 violations and 0 incomplete in each; the visible text identical in all eight (2,933 characters), so nothing is lost with images off; the masthead's alt "Oath & Action" and the chart's alt show in place; no document wider than its window, at 320 and 300 px (200 percent of 600) too; the smallest word 13 px; every link 44 px tall or more (the explainer link 68, the ask 50); one `h1` and one `h2`. 800 px dark: AL13b-5's Newsprint gutter, measured on the pixels. Looked at the 375 px dark images-off capture: one column, each alt where its image stood, the ask a filled box with words.
11. **The transcript in the browser** (1440 and 390 px): axe 0 violations, 0 incomplete; no sideways scroll; smallest word 17 px; one link, 47 px tall at 390; the accessibility tree reads the heading, the summary paragraph with "(Illustrative)", then a list of 34 items, the name read 35 times (AL14-2).
12. **Overlays of A22, A23, A25 and A29** (00:25 to 00:26 UTC, 2x): ten frames, each captured with its own row's switch off and on; changed pixels compared with the pixels under them (named place 1, AL13b-3). Looked at A22 `1080` and A29 `375-light` at twice size (AX-12 found there).
13. **Rule 23.21 and 23.15's lines at 390 px** (00:24 UTC): the visible sequence of labels, frames and lines read in the browser (AX-2).
14. **Chapter 19's map,** read from my snapshot of `stage_c_ch19_build.py` against each rule's WCAG row and words in the chapter JSON files.

## 7. Not tested

- Screen readers (VoiceOver, NVDA, JAWS), Safari, Firefox and real mail apps (DR-279): the accessibility tree's text stands in (`out/aria-*.yaml`, `out/transcript-*.yaml`).
- Windows High Contrast itself: Chromium's forced-colors emulation only.
- A PDF/UA validator (veraPDF is not installed) and the PDF in a real reader.
- YouTube, TikTok, LinkedIn, X, Threads, Instagram and Substack live with our files.
- The finished video: no cut exists, so no flash analysis and no captions against a cut.
- The caption zones and safe-area boxes by script on the video frames' word records: chat 14's check, not re-run; I read the frames' pixels for contrast only.
- The fix pass's work: I read nothing the owners changed after commit 195d7506.
- A keyboard walk of the working email and the transcript: both carry only links, measured above; no Tab walk run.
- Real mail apps' own dark modes and image blocking: Chromium's color-scheme emulation and refused image requests stand in.
- The guide check (never run by readers).

## Second pass

Started December 2, 2026, 02:02 UTC, on the main session's word (read with `date -u`); done 02:14 UTC. Read the fixed page (`scratchpad/c14b/final/guide.html`, commit 9d442a64, 14,646,798 bytes), the exports and manifest at 9d442a64 and both generators' `--page-words all` (run read only at 02:05 UTC). Three browser batches, each after the gate read "OK to open one", one browser, closed after: 02:05:27 to 02:07:34 (1440 px), 02:08:11 to 02:11:18 (390 and 360 px, forced colors, text spacing), 02:11:47 to 02:12:42 (the email, the transcript, the overlays, Rule 23.21's lines). Scripts and results in my scratch, `review/accessibility/p2/`.

### My findings

- AX-1 holds as fixed: no frame shows "our estimate" or "not measured" that its alt leaves out (0 of 96 frames).
- AX-2 holds as fixed: Rule 23.21's lines read "Open the company page, 1440 px wide, at true size" and "Open the founder’s profile, 1440 px wide, at true size" (seen in that order at 390 px), Rule 23.15's "Open the channel page, 1440 px wide, at true size"; no figure holds two export links with the same words.
- AX-3 holds in part: 12 of 96 frames now miss words, down from 54. The seven email frames say every word is as in the email's HTML and plain-text files, and lines open both, so they pass. Five small gaps remain in chapter 22, each a label or note the alt leaves out: A28 `1440` and `390` (the image's size "measured on a live Classic …"), A26 `390-screen` (two labels), and A26 `1440-chart` and `390-chart` (the reading guide, the credit "Chart: Oath & Action" and the note on what the count leaves out). Low; the editor's.
- AX-4 holds as fixed: all 26 pictures outside frames carry every word they show.
- AX-5 holds as fixed: X's, Threads' and LinkedIn's cards, X's header, the portrait and square cards, the story and both share images each have a line at 390 px, and A35's slides now draw one to a row at the column's width. A32's `profile-1440` page frame still draws at 0.314 at 390 px with no line, as D4-817 allows while that page has no export.
- AX-6 holds as fixed: A40's alts are sentences, with photo 2's values in pairs ("Under 35, 35.0 in 2015 and 37.0 in 2025; …").
- AX-7 holds as fixed: the transcript runs one paragraph a frame with its time, each "On screen" line under its frame, the name twice in the file, no "L8".
- AX-8 holds as fixed: the tagline sits in one `P`; the address breaks after its slashes ("oathandaction.org/" "charts/" "household-income-by-fifth"), and `pdftotext` reads it whole.
- AX-9 holds as fixed: axe finds 0 violations in chapter 22 and chapter 23 at 1440 and 390 px.
- AX-10 holds as fixed: A22 `1080`, A23, A25, A27, A28's welcome image, A30's header and A36's story each carry `carried_by`.
- AX-11 holds as fixed: the landscape end frame's legend runs 1 to 5, layer 4 "hidden while the end screen shows".
- AX-12 holds as fixed: A29's content line now sits about 3 px left of the text in the 375 px frames, clear of every letter (seen at twice size in `s-22-8-correct` and `s-22-10-correct`).

### Named place 1's AL rows

- AL13b-2 closed: `PAGES['A35']['x_post']`, 230 characters before the link line, the link on its own line.
- AL13b-3 still holds (closed in chat 14): overlay pixels at 3 to 1 or more over dark grounds 91 to 95 percent on A22, A23 and A25.
- AL13b-4 closed for chapter 22's export frames: the email's HTML and `.txt` lines in `s-22-8`, `s-22-9` and `s-22-11`, the welcome page's line, the three file lines in `s-22-2` and `s-22-7`; A28 `1440` and A26 `1440-screen` give way under 48em. Two wide frames still draw small at 390 px with no line, since their pages have no export (D4-817): A23 `header-1440` at 0.204 and A26 `1440-chart` at 0.364.
- AL13b-5 closed: at 800 px with a dark color scheme the gutter is #121212 like the column; the body takes Charcoal in the dark scheme. The email still passes everything: axe 0 in eight cases, the same 3,005 characters with images on and off, no sideways scroll at 375, 320 or 300 px, nothing under 13 px.
- AL13b-6 closed (unchanged since the first pass).
- AL13b-7 closed: 51 switches, none sharing a name inside its plate ("Show the safe areas: the logo file"); each switches only its own row, by keyboard.
- AL13b-8 closed for every public alt: no export alt in the manifest says "lockmark" or a code such as L3 or L8, and the transcript says "monogram". The guide's own email frame alts still say "the lockmark" and A25's legend "L3", both terms the guide defines (chapters 03 and 08).
- AL13b-9 closed: A34 `square` carries the alt pair.
- AL13b-10 closed: Rule 22.9's row names 1.4.1 and its Links row says "Underlined in both treatments"; Rule 22.6's row names 1.1.1 only; Rule 22.8's adds 2.4.2.
- AL14-2 closed (as AX-7).
- AL14-3 closed: Rule 23.12's Flashes row states the limit, the seam of a loop included; chapter 19's map now reads Met (below).
- AL14-4 closed: page 5 reads "… United States. Retrieved November 11, 2026. Survey estimates …".
- AL14-5 closed: each value drawn once ("3.0%"); `pdftotext` reads the heads in their own case with U+2019 ("Each fifth’s share of income, 2025"). `pypdf`'s text extraction still returns the heads in capitals; a screen reader reading the tags may do either, so this goes to the device script with the PDF.
- AL14-6 closed: "Open the video’s transcript" in the captions extra (`s-23-captions`).
- AL14-7 closed: the transcript's step gives the email address and Regulations.gov, docket USBC-2026-0760.
- AL14-8 closed: Rule 23.13's row names 1.2.5 only; Rule 23.19 carries no WCAG row.
- AL14-9 closed: the three page PNGs carry alt pairs and both avatar files `carried_by`.

Also on the fixed page, in the same runs: no document wider than its window at 390 and 360 px; no live word under 13 px; tab walks of 160 and 247 stops at 1440 px and 161 and 259 at 390 px, every stop with its ring, none covered or entirely hidden; 37 export links, each opening a file that exists; the transcript axe 0 at both widths.

### Chapter 19's map (fix brief 3.4)

- **File changed:** `work/build/scripts/phase-2/stage_c_ch19_build.py`, two rows of `MAP`, edited 02:03 UTC:
  - 1.4.1 gains Rule 22.9 (its Links row, "Underlined in both treatments"), marked "# chat 14b".
  - 2.3.1 moves from part to met, with Rule 23.12 added after 17.1 and 17.3; its words now read "Motion plays only on request, and a video holds no two cuts between a light and a dark full frame inside one second." Rule 23.12 is the only rule whose WCAG row names 2.3.1 (searched across every chapter file), and its Flashes row holds.
  - No other row moves: Rules 22.6, 22.8, 23.13 and 23.19's aligned rows name only criteria the map already lists them under (22.6 under 1.1.1; 22.8 under 1.3.1, 1.3.2, 1.4.4, 1.4.10, 2.4.2 and 3.1.1; 23.13 under 1.2.5), and 23.19 names none.
- **Run:** under the lock at 02:03:39 UTC: exit 0, "chapter 19: 9 rules, 19 specimens, 101,223 bytes of specimens"; `--check` then printed "chapter 19: current".
- **What moved, by `git diff --stat`:** five files, eight lines, not the two the main session expected. The status move changes the map's counts, which chapter 19 prints in three more places, so they moved with it:
  - the generator, 2 lines;
  - `s-19-criteria.html`, the two rows (47,792 to 47,891 bytes);
  - `s-19-opener.html`, the tiles 45 to 46 met and 3 to 2 in part (1,627 bytes, unchanged);
  - `19-accessibility.json`, the same counts in Rule 19.1's words and the specifications (22,777 to 22,775 bytes);
  - `manifest-accessibility.json`, the opener's alt counts (19,921 bytes, unchanged).
  Nothing outside chapter 19 moved. The generator rewrote its 21 own files by their times; only these four outputs differ.
- **Strict build** to my scratch under the lock, 02:03:51 to 02:04:10 UTC: exit 0, no warnings, 14,646,895 bytes (97 more than the fixed page), 444 rules, 842 specimens.
- The main session's commit cad0f965 (02:04:24 UTC) took these five files with the evidence reader's sign-off. I committed nothing.
- **Left for the main session, outside the fix brief:** 1.4.2's words still read "No product plays sound; chapter 23 if a page ever does", and chapter 23's video has sound, which on our pages waits for Play (Rule 16.13). New words there change chapter 19's prose, so I left them.

### Not tested in the second pass

- Screen readers, real mail apps, Windows High Contrast, a PDF/UA validator and the live platforms, as in the first pass.
- Contrast on the rebuilt exports' pixels: not run again. The fixes I checked touched alts, words, lines, the PDF's text and the email's dark gutter, not inks.
