# Apply 2: Engineer S notes (social and email)

Oath & Action Brand Guide, Edition 06. December 10, 2026. Written by ES, Engineer S, for the main session and the other owners of Apply 2.

Started 15:49 UTC. Paths that start with `work/` are relative to the project folder. Scratch is `S/a2/ES/`.

## Status

- 15:49 UTC: started. Reading the brief, the findings and the kit's run orders.
- 16:41 UTC: `lib.mjs` and `kit-frame.mjs` hold FE13-17's three parts and the data lead's contract C2 (the placed card). Both parse. Not yet proved by a kit build, so neither is marked stable yet; the marks follow below with their time.
- 16:41 UTC: the editor's words S1 to S48 are typed into `phase4_ch23_build.py` (46 replaces; `--page-words all` runs). The renderers follow. The file stays mine until the kit has drawn chapter 23 with it.
- 16:41 UTC: **for ED, the contract for DR-379's two recipes is under "Contracts" (ES-C1 and ES-C2).** The code follows it; I say here when it is built.
- **17:00 UTC: `lib.mjs`: stable. `kit-frame.mjs`: stable.** Both are proved by real kit builds of chapter 23 (A30 to A37, then A38 to A43, 0 faults at 16:54 to 16:58 UTC). What changed, for every owner whose plates read them: `lib.mjs` gained the overlay's `inside` option (off unless a layer asks) and two rules in `PLATE_CSS` that touch only a frame holding `.oa-app-foot` (A36's story today); `kit-frame.mjs` gained check L3d's shared line, `key_layers()`' pass for an `inside` layer, the placed card in `chart_card()` (the data lead's C2) and the foot strip for a view that says `foot`. No frame of yours changes unless it asks for one of these. I plan no further change to either file.
- **17:00 UTC: `work/build/scripts/phase-4/phase4_ch23_build.py`: done, EM's now.** My words S1 to S48 and S57 are in, the kit has drawn chapter 23 with them at 0 faults, and the generator ran last at 16:59 UTC. I edit it no more; a later word of mine goes to EM as a row under "Words for EM" below. For EM: the stop on `_QUESTION` reads `'question': '<the question>'` in `phase4_ch16_build.py` word for word, and A39's thumbnail and Shorts cover draw `PAGES['A38']['question']`, so a new question redraws A39's three pictures and A40's profile cell (rebuild A39 and A40 after it).
- **17:01 UTC: `work/build/app-kit/README.md`: done for now, EM's now** (the main session's word at 17:00 UTC). My two changes are in: chapter 23's run order names the placed S95 card's two commands (the data lead's C2), and the rotation log's A35 row reads "S. 146, titled the TAKE IT DOWN Act" (the editor's S56). The two recipes for DR-379 ("A chart still for a post", "A photo carousel") are still to come: they are the editor's words (S55) and wait on my code. EM: when your part is in, write `README.md: done, ES's now` and I take it back for the recipes.
- 17:01 UTC: `kit-frame.mjs` took one more option, at EM's request: a layer may name its key's place, `key_at: [x, y]` (contract ES-C3). Off unless a layer names it, so the file stays stable for every other owner.
- 17:00 UTC: **bytes, said at once (rule 11).** Chapter 23's frames grew by 22,389 bytes of markup in the kit's plates (A35 alone 10,932: eleven frames, each with the wordmark, the new band, the caret or the step), against the findings' estimates of "no new plate". The plate files show +51,972 because each also holds its own copy of the wordmark's symbol (27,536 bytes), which the page carries once and already carried for A37. The generator's two files grew 1,379. The row is under Measures.

## Contracts

**ES-C0. For EM: the graphics-safe line inside its box (FE13-17, register row A1-EC-1).** `lib.overlay()` now takes `inside: true` on an edge or solid box layer and draws the line inside the box, the stroke's outer side on the box's own edge. `kit-frame.mjs`'s `key_layers()` leaves such a layer's box where it is (every other line still sits just outside its box, CD12b-S2). No layer says `inside` yet, so no overlay moves until one does. The layer that needs it is yours: `L('title_safe', z.title_safe, 'edge')` in `video-frame.mjs` (line 974 at f2c641cf) becomes `{ ...L('title_safe', z.title_safe, 'edge'), inside: true }`. L8 ends at y 52 and the box starts at y 54, so the line then stands from y 54 down and clears L8 by 2 px at true size. It moves the line by its own width in A38's landscape frames and in their safe-area exports; list those under your moved exports with FE13-17.

**ES-C3. For EM: the watermark's key on a wide chart frame (your request).** `key_layers()` now reads `key_at: [x, y]` on a layer, in the view's px: the top left of the key's chip. It is taken whenever the chip there lies inside the frame and is clear of every word, every small mark and every other key, whatever line it meets, since chips draw last. If it is not clear there, the old search runs as before. For the watermark layer on the wide chart frames, give the place the second pass used to find (x 1,462, y 780 at the frame's layout scale, or the 22 px lower place you measured). I took this way over a shorter reach for the strict pass because a shorter reach would move keys on other owners' plates.

**ES-C1. For ED and a producer: a photo carousel from a content file (DR-379).** Type `social` with `"carousel": true`, an id from A90 to A99 and `"guide": false`. Keys: `chart` (the chart kit id), `chart_px` (the chart's width on the 387 px layout, 236 unless the chart needs more, 301 at most), `export_date`, `export_name` (with `{n}` where the photo's number goes, as `TikTok-Photo-{n}-Of-5-Child-Poverty-1080x1920`), `spec_source`, and `words`:
- `headline` (photo 1's short headline, three lines or fewer at 110 px);
- `chart_measure` (photo 2's line beside the evidence word) and `record_chart` (photo 2's record line);
- `heads`: `{"photo-3": "...", "photo-4": "..."}` and `notes`: two strings, photo 3's and photo 4's words;
- `step_head` (photo 5's headline, the step with its date) and `step` (how to take it);
- `source_short` (photo 5's source line, six lines or fewer; each phrase a run of the chart's whole source line, which the kit checks);
- `record` (the record line under photos 1, 3 and 4; each phrase a run of the chart's source line);
- `place` (`"{n} of {total}"`), and `alt_short`: `{"photo-1": "...", ...}`.
Photo 1 prints the chart's own evidence line and title under the headline, and photo 2 the chart kit's own drawing; neither is typed. Command: `node work/build/app-kit/oa-app.mjs build A90 --spec-dir MY-FOLDER --exports MY-EXPORTS --no-plates --out MY-OUT`. It writes five WebP files, `<date>_<export_name>.webp` with the number in place of `{n}`, and a manifest whose entries hold each photo's words in order, for the description (Rule 23.20). Checks: `check-dimensions.py --exports MY-EXPORTS` and `tools/export_checks.py MY-OUT MY-EXPORTS`.

**ES-C2. For ED and a producer: a chart still from a content file (DR-379).** Type `substack` with `"app": "still"`, an id from A90 to A99 and `"guide": false`. Keys: `chart`, `export_date`, `export_name` (as `Substack-Post-Chart-Child-Poverty`; the kit adds the size), `spec_source`, and `ground` (`newsprint`, the default, or `charcoal`). No words: the still is the chart kit's own drawing at its 327 px phone form with the kit's own source block under it. The same command. It writes one PNG 1,456 px wide, `<date>_<export_name>-1456x<height>.png`. A phone form taller than wide is set whole on a square ground, so Substack shows all of it; the kit stops the still if its words would then read under 13 px in Substack's 358 px phone column (a form more than 358 px tall on the 327 px layout), and names the measure.

## Requests

**For the editor.**
1. **S25 does not fit, and is not printed.** With "Spending by outside groups is a separate record." the LinkedIn card's band runs five lines at 36 px in its 824 px column, past Rule 23.2's "three lines or fewer"; the band then covers the card's last line ("more than any other source."), and Newsprint falls to 53.4 percent, under Rule 05.1's 60 (the kit's own measure). The band keeps today's two sentences, and the card passes at 60.3 percent with S24's three-line headline and the figure at 172 px. If you give a band of three lines that holds the sentence, I type it (through EM, who holds the generator now). The sentence stands in S76's first note, and the card's post could carry it; that is your call. Register row A2-ES-1.
2. **S51 is not made.** The creative director's verdict on FE3-19 is "Accept the headline alone", since the lead touches Rule 22.6's caption, "word for word" (the synthesis review, section 3's table of findings). The email also holds no second copy of the source as text under the picture's own. Register row A2-ES-3.
3. **Words I composed from yours, for you to read.** The step slides' short alts read "Step 1, January 16, 2025: A senator introduces the bill. The bill makes it a federal crime ...": the head, then what happened, since the head now holds the event. TikTok photo 3's short alt is its head and its new body. A43's six page alts and A40's five photo alts are the kit's own, now in R24's form: the place, the words in order, then "Oath & Action." where the words do not already end on it.
4. **Rows no word of yours covers, which the drawings now leave untrue or thin.** Rule 23.10's "Source" row says "in two lines at 36 px"; the line draws three lines, 950 px wide (it drew three before this chat too). Rule 23.7's "Tracker" row says nothing of the caret under a slide's own step (FE9-14). Rule 23.5 has no word on the squares' band, which now starts at y 758, inside the 2:1 band a grid may keep. A39's thumbnail alt does not say the name stands on the picture (YouTube prints it beside the title, as the finding says). Rule 23.19's second builders line still says the README "says how the photos are drawn today"; with the recipe it could send a producer to the content file.
5. **The research lead's "on this bill" in the step slides' alts** (the main session's message at 17:00 UTC): the tracker's words in every alt, `_TRACKER`, still read "steps 2 and 3, the hearing and the committee vote, never happened". Send the new words as a row for EM, who holds the generator.

**For the design director, four places where a drawing left your spec, each the nearest form that passes the kit.**
1. **X's four squares (Spec 3.3).** FE4-12's heads take two lines at 72 px, and the Senate's step takes five lines of 36 px text, where the spec counted four ("a step that needs a fifth line does not fit a square"). Built: every square's head on one line at one size, the largest at which the longest head holds the 952 px width, which the kit measures as 55 px; the step's words on 44 px lines in place of 47. Square 2's words end at y 745, 13 px over the band; the other three clear it by 57 px or more. The kit stops a square whose head would fall under 48 px, and now stops any card, slide or square whose words end within 8 px of its band.
2. **TikTok's photo 2 (Spec 3.7).** The spec says photos 1, 2 and 4 hold y 1,071 today. Photo 2 does not: the chart kit's drawing ends at y 1,111 and its record line at y 1,200. Between the chart and the lockmark's row there is no room for a record line, the place words and the wordmark with its clear space. Built: photo 2 keeps its foot as it was, the place words at y 1,216 and the lockmark alone, and its export prints "same". Photos 1, 3, 4 and 5 take the wordmark and the place words at y 1,095. FE1-02's own words allow it ("the slides between may keep the lockmark alone"). Register row A2-ES-2.
3. **The LinkedIn document's page 6 (Spec 3.5).** The step takes three lines at 73 px, as specified. Under it, how to take the step and the site's lines run eight lines at the body's 47.8 px, and seven fit over the tagline. Built: both paragraphs in the page's small style, 42.2 px, as pages 4 and 5 set theirs, with the docket number kept whole on its line. The site's lines end at y 877 and the tagline stands from y 932 to 1,057.
4. **TikTok's photo 5 (Spec 3.7).** The step's headline starts 16 px lower than specified, at y 256, as the heads of photos 3 and 4 do, so the title style's line box stays inside TikTok's safe box and the kit's live-box check passes. Its last line of source ends at y 1,046.

**For the main session.**
1. **Bytes.** See the 17:00 UTC Status line: chapter 23's frames cost 22,389 bytes of markup, with A35's eleven frames 10,932 of it.
2. **The hook that places frames, `work/build/app-kit/tools/app_plates.py`, has no writer in this chat.** I needed no change to it: the story's foot is mended in the frame the kit writes and two rules of `PLATE_CSS`.

## Words for EM

Rows for `phase4_ch23_build.py`, which EM holds from 17:00 UTC. None yet. The editor's answer on the band's sentence (my Request 1) or on the alts' "on this bill" (Request 5) would come here.

## Routine calls

- D5-xxx | The overlay's line inside its box is a layer's own choice (`inside: true`), off for every layer that does not ask | CD12b-S2 set every box's line just outside it so no line cuts a word at the box's inner edge; FE13-17 needs the reverse for one box with a mark against its outside. A change for every layer would move the lines of chapters 16, 20 and 21's overlays and A21's and A38's safe-area exports
- D5-xxx | The story's seam is mended in the guide's frame alone: a strip of the band's ground drawn over the frame's last 16 px and past its foot, cut at the frame's own edge by two rules of `PLATE_CSS` | Measured in the built page at six widths and three device scales: the seam is the frame's Newsprint ground showing through the band's last, part-covered row. A ground behind the frame did not remove it; the strip over it did, at 18 of 18 settings. The export is not touched
- D5-xxx | Check L3d takes fewer lines than notes only where the lines number the notes' different words, in the order each is first drawn | One line then serves the two "Typed by LinkedIn" notes, and a frame with one line too few for any other reason still faults
- D5-xxx | A01, the kit's approved sample card, keeps its drawing: the wordmark and the fitted figure are keys a content file sets (`name: 'band'`, `figure_fit: true`) | No answer names A01
- D5-xxx | A card's figure is sized from its width measured in the build's browser at 240 px | Spec 3.8 and the main session's ruling: by measured width, never by a count of characters. "274" and "30" set at 240 px, "$1.38 billion" at 172 px
- D5-xxx | The four squares' heads take one size, measured the same way (55 px) | A series reads as one set; the longest head sets the size
- D5-xxx | In X's grid of four, each cell draws its place words hidden | The 2:1 cut ends at y 810 and the place words now stand at y 834, so the cut hides them; drawn, the kit read them under the label below the grid and faulted
- D5-xxx | A43's lockmark is drawn for the eye alone, and the wordmark carries the page's name as the PDF's figure with its alt | The accessibility lead's R24: the name once. The PDF reports 7 figures, 7 with alts (six wordmarks and the chart)
- D5-xxx | The kit's legend for A39's thumbnail band reads 496 px | The renderer draws the band 496 px tall (Spec 7.4); the legend states the measure
- D5-xxx | A new check in `social.mjs`: on a card, a slide or a square with the wordmark, every word over the band ends 8 px or more above it | The taller band covered the LinkedIn card's last line and square 2's, and no check read it
- D5-xxx | The LinkedIn card's figure is worked out from the data file in both the generator and the renderer, with a stop that S76's title names the same sum in millions | The data lead's contract C1

## Measures

- B04, B05, B08, B23, FE9-12, FE9-14, FE4-08, FE9-03, FE4-11, FE4-14, FE12-05, FE13-17 (chapter 23: the generator's files and the kit's plates A30 to A37, A39 to A41, A43): +51,972 bytes in 12 changed file(s) of 14 named (ES). Of it, 27,536 bytes are eight plate files' own copies of the wordmark's symbol, which the page carries once and already carried; 22,389 are the frames' markup; 1,379 are the generator's two files.

## Moved exports

(none yet)

## Not made

| Code | Source | Where | What is wrong | Suggested fix | Why not made | Status |
|---|---|---|---|---|---|---|

## Tested

(none yet)

## Not tested

(none yet)
