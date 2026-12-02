# Chat 14b: design director's notes

Design director (oa-design-director), chat 14b's fix pass on chapters 22 and 23. Started December 1, 2026, 23:56 UTC (date -u). Brief: `work/handoffs/phase-4/20261201_Chat-14b-Fix-Brief.md`, section 3.2, under sections 2, 4 and 5. Scratch: `/tmp/claude-0/-home-user-Dustin-s-Command-Center/720e708c-26eb-5d5b-9f1c-9889b1d2f4f0/scratchpad/c14b/design-director/`.

Turn 1 (from 23:56 UTC): the editor holds both chapter generators. I write to neither. I measure and rule items 4, 5 and 6 (BB13b-3, the hinge headlines' widths, AL13b-6), plan AL13b-4 (chapter 22's DR-332 treatment) and AL14-6 (the transcript line) in scratch copies of the generators (`plan/`, copied from HEAD 66ec3cf4 at 23:57 UTC, byte for byte the tree's), and write "Words for" and "Requests".

## Routine calls

- D4-xxx | Chapter 22 takes DR-332's phone treatment in chapter 23's form (AL13b-4, D4-720, D4-846): under 48em a page or its first screen at 1440 px (A26 `1440-screen`, A28 `1440`) gives way to a line that opens the kit's PNG of that page once the kit exports one, and stays a frame until then; a frame of a landscape file over 1,000 px wide (A23 `3180`, A25 `1100`, A27 `1200`) keeps its frame and gains a line to the file; a frame of a part with no file of its own (A23 `header-1440`, A26 `1440-chart`) stays a frame | DR-332, AL-71, D4-557 and D4-817; a line opens only a file that exists; the square avatar tile (A22 `1080`), like chapter 23's cards and tiles, reads whole at a phone's width
- D4-xxx | The working email's two lines, its HTML file and its plain-text part, print at every width under each plate that draws the email at 600 px: Rules 22.8, 22.9 and 22.11 | A phone draws those frames at about half size, and the HTML narrows to the phone's own width; the 375 px plates (the opener, 22.10) need no line
- D4-xxx | X's header file (A30 `header`, 1,500 by 500 px) gains its line under 48em in Rule 23.4's plate; X's, Threads' and Instagram's `profile-1440` views stay frames | D4-720 names chapter 23's chat 13b plates too, and the header is a file we upload (`20261128_X-Header-1500x500.png`); a profile at 1440 is a column of a page, a part with no file
- D4-xxx | A page's line names its page in both chapters ("Open the welcome page at 1440 px, at true size"), in place of D4-564's one form | Rule 23.21's plate gave way to two lines that read alike, "Open the 1440 px page in the light theme at true size", to two files, with their rows' labels hidden under 48em (2.4.4); chapter 22's opener and Rule 22.3 mix two applications; chapter 20's approved lines keep D4-564's form
- D4-xxx | Under 48em every row before the lines keeps 32 px to the next (24 px under it and the 8 px gap), in chapters 22 and 23 | Chat 14's rule gave the phone rows 24 px and every other row none, so on Rules 23.15 and 23.21 at 390 px a wide frame's own line sat 8 px over the next row's label and read as part of it (seen in the review's 390 px captures); D4-560's 32 px between rows holds
- D4-xxx | The lines' style sits in a block of its own after the legend's, in both chapters | Folded into the rows' block it made each plate's block unique, so C1's step 3a could no longer draw the shared block once: chapter 22 rose 7,739 bytes in my first build; set before the legend's block, the cascade check kept 15 plates whole; after it, every plate shares again and chapter 23's chat 14 plates share too (strict build at 00:16 UTC: chapter 22 356,844, chapter 23 749,395)
- D4-xxx | The video's transcript opens from the caption files' extra, a fifth line after the four caption files, at every width (AL14-6) | AL-63 and AL-71 put the caption files' lines there, so a reader finds the video's text files in one place; the extra's label, caption and alt name it (the editor's words)
- D4-xxx | Rule 23.5's plate shows X's four-picture post with its words: A35 `x-grid` draws the handle row and `x_post` above the grid, as A33's X feed view draws its card's post (the editor's question) | Rule 23.3 asks the finding and its source in each post's words; a key no plate prints would leave AL13b-2's fix unseen; a fifth row in Rule 23.3's table would need one full alt for four pictures
- D4-xxx | BB13b-2: "Public Law 119-12" stays on one line whole, a no-wrap span over the law's name and number, so the line breaks before "Public Law" | No-wrap on the number alone would leave "119-12." alone on the last line, a widow (craft check 9); the ASCII hyphen stays (D2-975)

## Rulings

- **BB13b-3, the hinge divider's B: not clipped; closed with no change.** The divider draws B from the ampersand's 24 px master (`20261028_Amp-B-24px-Master.svg`, viewBox 0 0 21 24), as spec 6.3 and the identity sizes table ask for a freestanding B 24 to 47 px tall; the display master's overshoot (its viewBox from −1.34) belongs to the display drawing, which this file does not use. The 24 px master is drawn on the pixel grid with no overshoot: its path's bounds are exactly its viewBox (x 0 to 21, y 0 to 24), and the flat runs at the top of the loop (y 0, x 6.6 to 10.6) and the foot of the bowl (y 24, x 7.4 to 9) are the master's own. My rasterizer of the master at 2x (pixel-centre sampling, as `crispEdges` draws) matches both PNGs to 21 of 4,608 pixels at x offset 28 and y offset 0, and at that offset no pixel of the master falls outside the 96 by 48 file. B sits 28 px from the left edge and 26 from the right at 2x: the renderer's 13.5 px offset snapped to 14, which puts B on whole pixels when the file draws at 48 by 24 on a 1x screen. Nothing to ask of the engineer.
- **The new hinge headlines' widths: both fit their boxes, and both B carry DR-330's keyline; no change.** Measured on the exports' pixels against A01's content box, x 64 to 1,016 (952 px; `M = 64` in `social-post.mjs` and `document.mjs`):
  - A33 `linkedin` (`20261201_LinkedIn-Post-House-Campaign-Money-1080x1350.png`): line 1, "House campaigns", ink x 68 to 945 (71 px to spare); line 2, "& their money.", x 64 to 818 (198 to spare); the descender of "money" ends at y 361, 76 px above the next words. B 74 by 82 px at x 64 to 137, y 258 to 339 (A01's 74.66 by 82.18); of its 436 red edge pixels, none touches bare Newsprint, so the 1 px Charcoal keyline runs all the way round.
  - A43 page 1 (the PDF's page 1 drawn by `pdftoppm` at 96 dpi, 1,080 by 1,350 px): line 1, "The top fifth", x 65 to 652 (364 to spare); line 2, "& the bottom fifth.", x 64 to 939 (77 to spare). B at x 64 to 138, y 259 to 340; at 4x (384 dpi), 1,750 red edge pixels and none on bare Newsprint, so the keyline is whole in the vector; at 1x, 10 pixels at the tail's right end blend red, Charcoal and Newsprint, since the mark ends at x 138.66, a part pixel.
  - Each headline breaks at the hinge with each phrase whole (Rule 04.3). A43's lines differ by 288 px of ink (588 and 876), short over long; the break is the hinge's, set by the words, so it stands.
- **AL13b-6, A30 `header`'s footprint label: confirmed closed by DQ-4; no change.** With the switch on, the footprint's key is the numeral 2 on a chip at x 16 to 128, y 252 to 374 (read from `plates/a30.json`), and its words, "The avatar’s footprint, our estimate, not measured", print in the live legend under the frame. The tagline's ink in `20261128_X-Header-1500x500.png` runs x 601 to 1,436, y 179 to 336, so 473 px of ground lie between the chip and the nearest word; the footprint box itself (x 0 to 400) ends 201 px short of the tagline. The chip straddles the box's top edge (48 px of it above y 300), the kit's placement clear of the crop band; it reads as keyed to that corner, and I leave it.

- **BB13b-1 (with CD-M1), the label over the welcome email's last words: end the words above it.** In A28's email views the label "Substack’s standard ground" sits at the frame's foot (`est_tag`, right 16 or 24 px, bottom 12 px) while the email's words run on past the frame, so at 375 px it prints over "which would let products containing it be sold" (seen in the review's 1440 px capture of `s-22-3-correct`). The label keeps its place; the email's words end at the last whole line whose foot sits 16 px or more above the label's box, the window's ground showing under it. Every email view takes the same rule (`free-375`, `imported-375`, `imported-600`; `free-600` already ends clear). Engineer, R-1.
- **BB13b-2 (with CD-M5), "Public Law 119-12" on one line.** A no-wrap span over "Public Law 119-12" in slide 5 and square 4 (`social.mjs`, `slide()` and `square()`), so the line breaks before "Public Law": "The President signed it, and it became / Public Law 119-12." The words do not change; the hyphen stays ASCII (D2-975). Engineer, R-2.
- **BB13b-4 (with CD-S9), the sizes labels off the frame's foot.** `sizes_view()` sets each view's height from a guess at three lines of label (`12 + 54`), and Threads' labels run five, so "2026" sits on the frame's bottom edge (seen in the review's capture of `s-23-1-correct`). Each sizes view takes its height from the tallest item as drawn, with 32 px under it as above it. The words stay. Engineer, R-3.
- **The editor's question, A35's `x_post`: Rule 23.5's plate shows it** (routine call above). Engineer, R-5; the editor writes `view_alts['x-grid']` with the post's words.

## Words for

My drafts sit in each field, under chapter 02's rules, for the editor to rewrite in place.

- `phase4_ch22_build.py`, `VIEW_WORDS`: `page_line` (`A26`, `A28`: each names its page, since the opener and Rule 22.3 show two applications), `file_line` (`{size}` is the manifest's "3,180 by 288 px"), `email_line`, `plain_line` (each must make sense alone: they print as a pair, and a reader may tab to the second).
- `phase4_ch23_build.py`, `VIEW_WORDS['page_lines']`: `channel-1440`, `company-1440`, `personal-1440`. `VIEW_WORDS['frame_line']` now serves X's header file too ("Open the 1,500 by 500 px frame at true size"), as it serves the banners and covers; "file" in place of "frame" is your call for both chapters.
- `phase4_ch23_build.py`, `EXTRA_CAPTIONS`: `transcript_line` (AL14-6's own words as the draft); `caption` and `alt`, which say four files and lines, now that a fifth line opens the transcript; `label` if it should name the transcript.
- `phase4_ch23_build.py`, `PAGES['A35']['view_alts']['x-grid']`: the post's words, once the kit draws them over the grid (R-5).

## Done

Turn 1, from 00:08 UTC (the main session's word that both generators were mine; the editor wrote both done at 00:07 UTC).

1. **AL13b-4, chapter 22's DR-332 treatment** (`phase4_ch22_build.py`): the manifest reader (`_manifest`, `export_of`, `views_of`), `page_line()`, `file_line()`, `email_lines()`, `NARROW` and `NARROW_STYLE`, and `rows()`, `kit_correct()` (a `tail` for lines after the rows) and `s_opener()` rewritten to place them; each plate that links an export now hashes the exports manifest (`plate_inputs`). Placed today: the file lines under A23 `3180` and A25 `1100` (Rule 22.2) and A27 `1200` (Rule 22.7), shown under 48em; the working email's two lines under Rules 22.8, 22.9 and 22.11 at every width. Waiting on the kit: the page lines of A26 `1440-screen` (the opener, Rule 22.4) and A28 `1440` (Rule 22.3), which the generator writes with no change once the PNGs exist (R-4). Proved in memory with two stand-in manifest rows: those rows take `rw2 wln` and their lines name their pages.
2. **AL13b-4 in chapter 23's chat 13b plates** (`phase4_ch23_build.py`): Rule 23.4's plate through `kit_correct2` and `frows`, with `header` in `WIDE_KEYS`, so X's header file gains its line under 48em. `wide_line()` reads `VIEW_WORDS['page_lines']` first, so Rules 23.15 and 23.21's page lines name their pages. `NARROW`: the rows before the lines keep 32 px under 48em. `NARROW_STYLE` after `LG_STYLE` in `kit_correct2`.
3. **AL14-6, the transcript's line**: a fifth line in `s23_captions()`, after the four caption files', opening `20261201_Video-S04-Transcript.html` at every width (stops with `Waiting` if the kit has not exported it).
4. **BB13b-3, the hinge headlines' widths, AL13b-6:** ruled above, no file changed.
5. **BB13b-1, BB13b-2, BB13b-4 and the x_post question:** ruled above; the changes are the kit's (R-1, R-2, R-3, R-5).

Runs, each under the lock: `--check` of chapter 22 at 00:10:44 and of chapter 23 at 00:11:29 and 00:11:54 UTC (exit 0); both generators written at 00:12:08, 00:13:22 and 00:14:20 UTC (exit 0; 11 rules, 25 specimens; 24 rules, 51 specimens). Against my record of every guide file's SHA-256 taken at 00:08:51 UTC and `git status` after the last write, the files that moved are chapter 22's `s-22-2-correct`, `s-22-7-correct`, `s-22-8-correct`, `s-22-9-correct`, `s-22-11-correct` and `manifest-newsletter.json`, and chapter 23's `s-23-4-correct`, `s-23-11-correct` to `s-23-17-correct`, `s-23-19-correct`, `s-23-21-correct`, `s-23-23-correct`, `s-23-captions` and `manifest-social.json`. Neither chapter file moved, and no other chapter's file moved.

Bytes on the page (strict builds to scratch under the lock): the editor's build at 00:05 UTC, chapter 22 354,691 and chapter 23 765,933 of 386,000 and 875,000; mine at 00:14:20 to 00:16:04 UTC, chapter 22 356,844 (+2,153, the lines) and chapter 23 749,395 (−16,538: the chat 14 plates' rows block drawn once again by C1's step 3a); the page 14,653,274 bytes, 444 rules, 842 specimens. Exit 1, 41 warnings, every one a plate of A31 to A40 older than the editor's chapter 23 words, which the engineer is redrawing; none is mine.

## Requests

To the engineer, through the main session:

- **R-1 (BB13b-1, CD-M1), `renderers/substack.mjs`, `welcome()`'s `email()`:** end the email's words at the last whole line whose foot sits 16 px or more above the "Substack’s standard ground" label's box, in `free-375`, `imported-375` and `imported-600` (and `free-600` by the same rule, where nothing changes); the label stays where it is. Please have the kit's overlap check read the label's box against the view's word boxes, so it fails if they meet. Then A28's rebuild and chapter 22's generator.
- **R-2 (BB13b-2, CD-M5), `renderers/social.mjs`, `slide()` and `square()`:** after escaping `st.what`, wrap each `Public Law \d+-\d+` in `<span style="white-space:nowrap">`, so slide 5 and square 4 read "The President signed it, and it became / Public Law 119-12." No word or alt changes; the hyphen stays ASCII (D2-975). Then A35's rebuild; please prove that only `slide-5`, `x-4` and the views that place them moved.
- **R-3 (BB13b-4, CD-S9), `renderers/substack.mjs`, `sizes_view()`:** the view's height from its tallest item as drawn (the label measured, as `x-grid`'s `measure: true` does), with 32 px under it as above it, for every sizes view. Then A22's rebuild and both chapters' generators (Rules 22.2 and 23.1).
- **R-4 (AL13b-4):** PNG exports of A26 `1440-screen` (1,440 by 900, the post's first screen) and A28 `1440` (1,440 by 900, the welcome page), each in the manifest with `spec`, `view`, `format: png`, `theme: light` and a note as Engineer V's three page PNGs carry. Chapter 22's generator then writes their lines with no change.
- **R-5 (the editor's question; AL13b-2), `renderers/social.mjs`, A35's `x-grid`:** draw X's post as X's feed shows it, the handle row and `x_post` above the grid, as A33's X feed view draws its card's post (`feed()`); the editor writes the view's alt. Then A35's rebuild and chapter 23's generator.

To the editor: "Words for" above.

## For turn 2 (the review's addenda, after the editor's words land)

- Addendum 1: CE1's widths (measure the new card headlines again at export size, with DR-330's keyline, once the editor's words and the engineer's rebuild land; my turn 1 measures above are of today's headlines); ST-7's fit (A40's photo 4 with S20's note at the 36 px floor); NB-1 if a plate moves.
- Addendum 2: CD-M4 (the files extras one row a file; the avatars to `s-23-files`; read in turn 1: `s22_files()` lists the manifest's 29 rows for chapter 22's applications, 23 files, the 1,080 px avatar six times, once a platform, and the working email's HTML twice, and A22's YouTube and LinkedIn avatars, 800 and 400 px, are chapter 23's; the fix is in both generators, one row a file, A22's Substack rows in chapter 22 and its other platforms' in chapter 23), CD-M7's second half (`s-23-20`'s rows from the renderer's word list), CD-M8 (four failure plates from the chart kit's own drawings), CD-M9 (the carousel one slide a line under 48em), CD-S3's opener (the post at 390 beside the email at 375), CD-S5 with CR-7 (step type on slides 2 to 5 and photos 3 and 4), CD-S7 (one upright band), CD-S8 (three failure plates redrawn from their correct cards), CD-S11 (version B's frame marked as waiting on Dustin).
- Addendum 3: CR-12 (one overlay vocabulary, as a ruling for the engineer), CR-10's layout with the editor (TikTok photo 1). BB13b-3: confirmed closed in turn 1 (above), as the craft reader recommends.

## Not fixed

| Code | Source | Where | What is wrong | Suggested fix | Why not made | Status |
|---|---|---|---|---|---|---|

## Tested

- BB13b-3: my rasterizer of the 24 px master at 2x (pixel-centre sampling) against both divider PNGs, at nine offsets; the master path's bounds read from its own coordinates (`bb13b3/raster.py` in scratch).
- The hinge headlines: ink extents and the keyline's continuity read from the pixels of `20261201_LinkedIn-Post-House-Campaign-Money-1080x1350.png` and of the LinkedIn PDF's page 1 drawn by `pdftoppm` at 96 and 384 dpi (`keyline_check.py` in scratch).
- AL13b-6: the chip's box read from `plates/a30.json`; the tagline's ink read from `20261128_X-Header-1500x500.png`.
- BB13b-1, BB13b-2, BB13b-4 seen in the review's shared captures (`c14b/captures/`, newsprint 2x at 1440: `s-22-3-correct`, `s-23-1-correct`; the review's 1x 390 capture of `s-23-21-correct` for the 8 px gap) and in the A35 exports (slide 5, square 4).
- Each generator's `--check` and write under the lock, exit 0; every guide file's SHA-256 before my runs against `git status` after; the specimens dumped to scratch (`dump22/`, `dump23/`) and each line's address and words read there; the page lines' markup with two stand-in manifest rows, in memory (`dump_pages.py`).
- Strict builds to scratch under the lock at 00:12:15, 00:13:22 and 00:14:20 UTC; C1's record read from the build report (`specimens_kept_whole_by_the_cascade_check`: 15 of my plates in the second build, none in the third; `s-07-2-failure` and `s-07-3-failure`, chapter 07's, in all three).
- One browser on the gate's "OK to open one" (00:16 UTC; 1 open, 13.5 GB free, load 2.07), one tab, closed at 00:21 UTC (`lines.cjs` in scratch), on my strict build of 00:14:20 UTC: nine plates at 390, 360 and 1,440 px. Every line opens a file that exists in `work/build/exports/phase-4/`; no sideways scroll at any width (scroll width 390, 360, 1,440); under 48em every `fl` and `wl` line shows, each link 24 px tall or more (48 px where it wraps to two lines), 8 px between lines and 32 px from a frame's line to the next row's label (Rules 22.2, 22.7, 23.4, 23.15, 23.21); at 1,440 px every `fl` and `wl` line is hidden and the working email's and the caption extra's lines show. Looked at the 390 px captures of Rules 22.2, 22.8, 23.4, 23.15, 23.21 and the captions extra (`shots/` in scratch).

## Not tested

- The page lines of A26 `1440-screen` and A28 `1440` on the page: they wait for R-4's PNGs; only their markup was read, from stand-in manifest rows in memory.
- The welcome emails, the slides and the sizes views after R-1 to R-3: the kit's changes are not made yet.
- The charcoal theme and 1,024 px; the guide check (the main session's); a screen reader on the lines.
- The A43 headline on LinkedIn's own document viewer, which draws the PDF at its own scale.

Turn 1 done, 00:21 UTC. The editor's turn: "Words for" above, and its addenda words; turn 2 is listed under "For turn 2".

- `work/build/scripts/phase-4/phase4_ch22_build.py`: done, the editor's now, 00:21 UTC.
- `work/build/scripts/phase-4/phase4_ch23_build.py`: done, the editor's now, 00:21 UTC.

## Turn 2 (from 00:35 UTC; the main session's word at 00:35 that the editor wrote both generators done at 00:34 UTC)

### Routine calls (turn 2)

- D4-xxx | AX-5: under 48em the files we post that a phone shows at about a quarter of their size keep their frame and gain a line that names the file and opens it at true size: X's header, the three cards (A33), S95's portrait and square (A34) and the story (A36); A37's link cards open the share image they draw once the kit exports it (R-9) | DR-332, AL-71 and D4-817's form; each line names its file ("Open the card for X, 1,080 by 1,350 px, at true size"), since Rule 23.9's plate holds two files and AX-2 showed what two lines that read alike cost
- D4-xxx | CD-M9: under 48em a row of two posts stands one under another, each as wide as the column: the carousel's three rows and Rule 23.9's portrait and square | The slides drew 139 px wide at 390 px (AX-5); stacked, each draws at the column's width, about 290 px, as a phone's feed shows one; from 48em nothing moves. The slides take no line, as AX-5's fix allows
- D4-xxx | CD-M4: each files extra lists a file once; A22's logo file is chapter 22's for Substack, and its rows for X, Threads, Instagram, YouTube, TikTok and LinkedIn are chapter 23's | Chapter 22 listed 29 rows for 23 files (the 1,080 px avatar six times, the working email's HTML twice) and chapter 23 none of its avatars
- D4-xxx | CD-S11: a file name prints with Inter's contextual alternates off (`font-variant-ligatures: no-contextual`), and version B's still is marked in chapter 23's files as waiting on Dustin's choice | Inter drew "1080x1350" as "1080×1350", a name no file has; DR-350
- D4-xxx | CD-S8: Rules 23.2 and 23.8's failure cards are the correct cards redrawn whole in A01's layout (kicker, headline, figure, counts line, context, band, source line, sign-off), each with one fault: the source line at 24 px across the card's width (23.2), the words' 64 px margin dropped to 8 px (23.8); each alt carries every word the card shows | The sketches typed "and" for a B the cards no longer draw (CE1) and dropped half the card; a failure teaches one fault
- D4-xxx | CD-S8: Rule 23.1's failure draws the circle the app cuts as a dashed edge | On the Charcoal stage the circle was invisible, so the cut letters read as a drawing fault of our own
- D4-xxx | CD-S3: chapter 22's opener shows the post at 390 px beside the working email at 375 px, at one scale for both (90 percent at a 1440 px window), stacked under 48em; each a view the kit crops at a paragraph's end once it draws one (R-6), its first screen until then | The chapter is about both forms as a phone meets them; the 1440 px post frame drew at 0.20 on a phone
- D4-xxx | CD-M7: Rule 23.20's table reads each photo's words from the kit's manifest (`words`, the blocks the renderer drew, in order, the chart named where it stands), falling back to the editor's list while the kit records none | The table then says what each photo shows, record lines included, and cannot drift from the drawing
- D4-xxx | AX-9: Rule 22.1's failure drawing is `inert` as well as hidden | As every kit frame is (D4-136); a tool's plain axe run then skips its three red labels
- D4-xxx | CE10: Rule 22.4's token row leaves the rule | Substack sets the kicker in its own bold body type, and no token of ours draws it
- D4-xxx | CR-12: one overlay vocabulary for chapters 22 and 23 (the table below), applied by Engineer R to A27, A38 and A39, the three views that broke it | A27 drew its crops dashed and its keep-square solid while A38 drew its safe area dashed and a platform's boxes solid
- D4-xxx | CD-S7: each upright frame keeps one Charcoal band, placed by its job: a video frame's band under its captions, above the 672 px the apps keep (A38, Rule 23.11); a still's at its foot, under TikTok's own caption (A40, Rule 23.18) | Measured on the exports: A38's upright frames hold 74 to 79 percent Newsprint and A40's photo 1 62 percent; A38's band run to the foot would leave 39 to 44 percent (Rule 05.1 asks 60 to 85), and A40's photos with no band would pass 85

### Rulings (turn 2)

- **CR-12, the overlay vocabulary (for the specs as DD-5, and for Engineer R).** Every overlay layer in chapters 22 and 23 takes one of five forms, each one meaning:

  | Form | Means | Kit kind |
  |---|---|---|
  | Dashed edge, no fill | Where our words and marks stay: a margin, a safe area, the word box, the square every crop keeps | `edge` |
  | The ground dimmed outside an edge | What a platform cuts away, where a view shows one cut: the grid's 3:4, X's 2:1 band, the band every screen shows of a banner | `shade` |
  | Solid edge, no fill | A size: one of several crops in a view (A27), a platform's limit (Substack's 1:1), or a measured part of our own drawing (B, the capitals, a band, the email's width, a phone's first screen) | `solid` |
  | Hatched box with a solid edge | A platform's own controls, captions or marks, which cover what lies under them: buttons, player controls, the watermark, the end screen, the caption zone, an avatar's or logo's footprint, X's cut bands, LinkedIn's trims, a story's kept-clear zones | `hatch-in` |
  | Dashed circle | The circle an app cuts from the avatar | `circle` |

  Three views break it today; Engineer R changes their kinds, legend words unchanged (R-7): A27 `1200` (the landscape, thumbnail and portrait crops to `solid`, the square every crop keeps to `edge`); A38's dd4 frames (the caption zone in both shapes, the watermark box and the end-screen box to `hatch-in`; the safe areas stay `edge`, the controls and TikTok's buttons `hatch-in`; A21 untouched, D4-734); A39 `banner` (the band every screen shows to `shade`, the word box to `edge`). No change to `lib.mjs`. The editor states the vocabulary once in each chapter's opening, where CE4 already says how a plate's switch and legend read.
- **CR-10 with CD-M7, TikTok's photo 1 (for Engineer R, `social.mjs`, `a40_photos()`).** From the words box's top (x 120, y 240, 840 px wide): S20's evidence line as now (36.56 px); 24 px; `PAGES['A40']['headline']` in the title style (Inter Tight 800, line height 0.95, tracking −0.03 em) at 110 px, 840 px wide, `text-wrap: balance`, ending above y 840 (three lines, about y 311 to 625); 32 px; S20's title in the reading style at 36.56 px (13 px on the 384 px feed), line height 47 px, 660 px wide, `text-wrap: pretty`; 24 px; the record line as now (590 px, balanced, the secondary ink). If the headline needs a fourth line, it steps to 96 px, then 88; the kit's ink guard (14 px from the sign-off, EV14-2) and TikTok's column (x 780 to 960 from y 840) hold. The floats that let the old title run 840 px wide go.
- **CD-S5 with CR-7, the step type (for Engineer R).** Carousel slides 2 to 5 (`slide()`): the step's name in the title style at 110 px (line height 0.95), then 16 px, "Step n · date" as now, then 32 px, the step's sentence at the card scale's larger step, 48 px with line height 60 px, 952 px wide, balanced; the tracker leaves the top and stands as the slide's exhibit across the width (952 px, as drawn now), its foot 80 px above the band, every state as signed off (DQ-6). X's four squares keep their layout, since their words must stay inside the centered 2:1 band (Rule 23.5). TikTok's photos 3 and 4: `PAGES['A40']['heads']` in the title style at 110 px, 840 px wide, balanced, then 32 px, the note as now (47.8 px, line height 64, 660 px wide), then the record line; if photo 4's two notes and record line would cross y 1,140 (24 px above the place line's 1,164 guard), its notes step to 36.56 px with line height 47 (ST-7's floor), and if they still cross, the head to 96 px.
- **CD-S7, the upright band:** ruled above (routine call); no change. For the creative director's second pass.
- **CD-S11, version B:** chapter 23's files table marks its still "version B, which waits on Dustin’s choice" (the editor's words to settle); the frame itself is placed on no plate (Rule 23.13's plate shows version A only, as DR-350 has it).

### Done (turn 2)

- `phase4_ch22_build.py`: AX-9 (`inert` on Rule 22.1's failure drawing); CE10 (Rule 22.4's token row out); CD-M4 and CD-S11 (`s22_files()` one row a file, A22's Substack rows only, file names with contextual alternates off); CD-S3 (`s_opener()`, `OPENER`, `OP`: the post at 390 px beside the email at 375 px).
- `phase4_ch23_build.py`: AX-5 (`POST_FILES`, `frame_line()` naming each file, Rules 23.2, 23.4, 23.9, 23.10 and 23.22 through `frows()`, Rule 23.5 and 23.24's link cards ready for R-9); CD-M9 (`frows(stack=True)` and the `cs` rule under 48em: Rules 23.7 and 23.9); CD-M4 and CD-S11 (`s23_files()` with A22's other platforms, `EXTRA_FILES['waiting']` for version B, `FN`); CD-S8 (`CARD`, `card_words()`, `card_html()` and `_card_fail_alt()`: Rules 23.2 and 23.8's failure cards redrawn whole with one fault each; `CIRC` draws Rule 23.1's circle); CD-M7 (`_photo_words()`: Rule 23.20's rows from the kit's manifest, which already holds each photo's `words`, so the table now prints what each photo draws, with S20's chart named where it stands).
- Runs, each under the lock: `--check` after each batch (exit 0); both generators written at 00:42:47 and 00:47:35 UTC (11 rules, 25 specimens; 24 rules, 51 specimens). Against my record of every guide file's SHA-256 taken at 00:35 UTC, the files that moved are `chapters/22-newsletter-and-email.json` (the token row), `manifest-newsletter.json`, `manifest-social.json`, `s-22-opener`, `s-22-1-failure`, `s-22-files`, `s-23-1-failure`, `s-23-2-correct`, `s-23-2-failure`, `s-23-4-correct`, `s-23-7-correct`, `s-23-8-failure`, `s-23-9-correct`, `s-23-10-correct`, `s-23-20-correct`, `s-23-22-correct` and `s-23-files`. No other chapter's file moved.
- Bytes (strict build at 00:47:35 to 00:48:14 UTC, the kit's plates as they stood): chapter 22 356,589 of 386,000 (the editor's turn 2 build 357,854: the opener's 390 px frame in place of the 1440 px one, one row a file); chapter 23 763,032 of 875,000 (753,504: the two whole failure cards, 1,453 and 1,695 bytes more with the sign-off drawn from its master, the new lines and the avatars' seven rows); the page 14,666,732 bytes, 444 rules, 842 specimens. Exit 1 with 53 warnings, every one a kit plate (A25 to A41) older than our words, for the engineers' rebuild; C1 keeps every plate of mine shared.

### Requests (turn 2), to Engineer R through the main session

- **R-6 (CD-S3):** two views for chapter 22's opener: A26 `390-opener` and A29 `375-opener`, each the phone's first screen ended 24 px under the last whole paragraph above the screen's foot, at the same width. The generator places them in place of the full screens with no change.
- **R-7 (CR-12):** the overlay kinds in A27 `1200`, A38's dd4 frames and A39 `banner`, as the table in "Rulings (turn 2)" sets them; legend words unchanged; A21 untouched.
- **R-8 (CR-10, CD-S5 with CR-7, ST-7):** TikTok's photo 1, the carousel's slides 2 to 5 and TikTok's photos 3 and 4, laid out as "Rulings (turn 2)" sets them, with the kit's fit checks and ink guard holding.
- **R-9 (AX-5):** an export of the share image A37's link cards draw, S24's chart page card at 1,200 by 630 px, in the manifest with `spec: 'A37'`, `view: 'share'` and its alt pair. The generator then writes both link cards' lines with no change.
- R-1 to R-5 of turn 1 stand where the engineer's notes do not close them (R-5: X's post words over A35's grid).

### Words for (turn 2)

My drafts sit in each field, for the editor to rewrite in place.

- `phase4_ch22_build.py`: `VIEW_WORDS['opener']` (`A26`, `A29`, the two labels); `W['opener_alt']` and `W['opener_caption']`, which still describe the 1440 px post and must describe the post at 390 px beside the email at 375 px (and CD-S3's one opening sentence).
- `phase4_ch23_build.py`: `VIEW_WORDS['post_line']` and `VIEW_WORDS['line_names']` (nine names, AX-5); `VIEW_WORDS['chart_block']` (Rule 23.20's table, CD-M7); `EXTRA_FILES['apps']['A22']` and `EXTRA_FILES['waiting']` (CD-S11), and `EXTRA_FILES['caption']` if it should say the avatars now list here.
- `R['23.2']['failure_alt']` and `failure_caption`: the card is now the correct card with its source line at 24 px across the whole width; `R['23.8']['failure_alt']` and `failure_caption`: the words start 8 px from the left edge and the counts line runs to the right edge, so the dashed 3:4 box cuts both ends (the headline itself no longer passes the box); `R['23.1']['failure_alt']`: the circle is drawn as a dashed edge. The generator appends every word each card shows ("Its words: …").
- Both chapters' openings: CR-12's vocabulary, once, beside CE4's words on the switch and legend.
- Turn 1's `x-grid` alt waits on R-5, as your notes say.

### For turn 3

- **CD-M8** (four failure plates drawn from the chart kit's own drawings: S28 at the 728 px column shown at a phone's 358 px, S95's page chart at a feed's scale, S20 at 722 px in a photo, S04 with no source line): not started. The generator would call the chart kit as `oa-chart.mjs` does (`kit.js`'s draw at the named width, through `node`), never editing it, and embed each drawing; the evidence reader signs off. About 30 to 60 KB across the two chapters, inside both allowances.
- **CE1's widths, ST-7's fit and the editor's request 6** (slide 3 and square 2's longer step, photo 4's two notes, photo 5's longer step, A27's three lines at 80 px, the cards, slide 1, the story, A43's page 1 and photo 1): measured on the exports once Engineer R rebuilds with the editor's turn 2 and turn 3 words; turn 1's measures were of the old hinge headlines.
- **NB-1:** no plate of mine moves; the welcome emails' new paragraph runs inside A28's frames, which R-1 ends at a whole line.

### Tested (turn 2)

- Each `--check` and write under the lock; the guide files' SHA-256 before and after; `git status`; two strict builds (00:42:56 to 00:43:14 and 00:47:35 to 00:48:14 UTC) with C1's record read.
- One browser on the gate's "OK to open one" (00:43 UTC; 0 open, 14.2 GB free), one tab, closed by 00:47 UTC (`t2/look.cjs`), on the 00:43 strict build: at 390 px the carousel's six slides each 294 px wide (139 before), Rule 23.9's portrait and square 294 px, the opener's two frames 294 px stacked; at 1440 px the opener's frames 360 and 346 px side by side (one scale, 90 percent as the label says); no sideways scroll at either width; every new line shows under 48em and opens a file in the exports folder. Looked at the 1440 px captures of Rules 23.1, 23.2 and 23.8's failures and the opener; the 23.2 card's faulty line then ran under the sign-off, so its band now keeps the correct card's height (fixed and rebuilt at 00:47 UTC; that last change was not seen in a browser).
- Upright frames' shares by pixel (A38's 1080 by 1,920 px stills, A40's photo 1), for CD-S7.

### Not tested (turn 2)

- Rule 23.2's failure card after the band fix, in a browser; the charcoal theme; 360 and 1,024 px.
- The page lines of A26 and A28 and the link cards' lines: they wait for R-4 and R-9.

Turn 2 done, 00:49 UTC. CD-M8 and the measures that wait on the kit's rebuild are listed under "For turn 3".

- `work/build/scripts/phase-4/phase4_ch22_build.py`: done, the editor's now, 00:49 UTC.
- `work/build/scripts/phase-4/phase4_ch23_build.py`: done, the editor's now, 00:49 UTC.

## Turn 3 (from 00:55 UTC; the editor wrote both generators done at 00:54 UTC)

CD-M8 was prepared in scratch from 00:49 UTC while the editor held the generators (`m8/apply.py`, a patch tested on scratch copies of both generators with `--check`), then applied to the real files at 00:55:49 UTC; the patched files match the tested copies byte for byte.

### Routine calls (turn 3)

- D4-xxx | CD-M8: four failure plates draw the chart kit's own drawings, made as `kit-frame.mjs`'s `chart_still()` makes them (the kit's `run_spec` and `draw` through `node`, the kit never edited), with the kit's style pruned to the rules each drawing uses; each plate's one fault is the size it shows the drawing at, or the part it leaves out | CD-M8; a grey box or a hand-drawn sparkline stood for the kit's charts
- D4-xxx | Rule 23.9's failure draws S19, the page chart of S95's figures (the same Bureau of Justice Statistics dataset), at the guide's 656 px column | S95 is a social card form with no page drawing; "the chart's page drawing posted as it is" is S19
- D4-xxx | The sign-off in turn 2's failure cards is sized by its box as an svg | The build inlines a master as an svg, so turn 2's `.cd .sg img` rule reached nothing and the mark drew 96 px wide in a 384 px card; now 34 px, 96 of 1,080
- D4-xxx | R-8 amended: TikTok's photos 3 and 4 set their notes at the 36.56 px floor (13 px on the 384 px feed) under a 110 px head | Measured in the guide's fonts: with the head, photo 3's note runs 12 lines at 47.8 px and photo 4's 10, past the place line's guard; at 36.56 px they end at y 1,022 and 928

### Done (turn 3)

- `phase4_ch22_build.py` and `phase4_ch23_build.py`: the CD-M8 helpers (`CK_JS`, `kit_drawing()`, `kit_inputs_of()`, `bare_svg()`, `svg_words()`, `kit_fail_alt()`, `kit_block()`, `KS`), and the plates: `s22_6_failure()` (S28 drawn for the 728 px column with the kit's source block, in a phone's 358 px column: words 8.3 px, source line 6.4 px, measured in the browser), `s23_9_failure()` (S19 at 656 px with its source block at a feed's 358 px: smallest word 7.05 px), `s23_13_failure()` (A38's wide chart frame: S04 by the kit at 720 layout px, L8, the caption band, no source line), `s23_19_failure()` (TikTok's photo 2 with S20 drawn for 722 px across its 840 px words box: about 5.5 px on a 390 px phone; 3.33 px in the plate's 240 px frame). Each plate hashes its chart's spec and data files, and each alt ends with every word its picture shows.
- The card sign-off fix in `CARD` (chapter 23).
- Runs under the lock: both generators at 00:55:49 UTC (exit 0; 11 rules, 25 specimens; 24 rules, 51 specimens). The files that moved, against my record of every guide file's SHA-256 at 00:55 UTC: `manifest-newsletter.json`, `manifest-social.json`, `s-22-6-failure`, `s-23-2-failure`, `s-23-8-failure`, `s-23-9-failure`, `s-23-13-failure` and `s-23-19-failure`. No chapter file moved.
- Bytes (strict build at 00:56:50 to 00:57:42 UTC): chapter 22 361,641 of 386,000 (356,589 at turn 2); chapter 23 799,867 of 875,000 (763,032 at turn 2: S19's 50-state drawing is 20.7 KB of it, S04's 5.7 and S20's 4.3, each plate's pruned kit style about 1 KB); the page 14,708,619 bytes, 444 rules, 842 specimens. Exit 1 with 92 warnings, every one a kit plate (A22 to A43) older than its inputs, for the engineers' rebuild; C1 keeps every plate of mine shared.

### CE1's widths, ST-7 and the editor's request 6 (measured before Engineer R's rebuild)

The exports still hold the words of 00:30 UTC, so I measured each new line in the guide's own fonts and type tokens on my strict build's page (one browser, 00:59 to 01:00 UTC), against each words box. Each fits; a check on the rebuilt exports stays for the review's second pass.

| Where | Lines (width in px) | Box | Spare |
|---|---|---|---|
| A33 `x`, title style 110 px | "Fewest laws in" 705; "ten Congresses." 804 | 952 | 148 |
| A33 `threads` | "More states top" 756; "the federal $7.25." 841 | 952 | 111 |
| A33 `linkedin` | "Individuals gave" 783; "the most money." 815 | 952 | 137 |
| A35 slide 1 | 712; 737 | 952 | 215 |
| A36 story | 579; 731 | 950 | 219 |
| A43 page 1 | "Household income" 914; "by fifth, 2025." 683 | 952 | 38 |
| A27, section style 80 px | 448; 528; 498 (three lines, y 115 to 362, band at 444) | 582, inside the 630 px square | 54 |
| A40 photo 1, 110 px balanced | three lines, the widest 815, 314 px tall (y 311 to 625) | 840 above y 840 | 25 |

- ST-7 and request 6 (photo frame words from y 240; my guard 24 px above the place line, y 1,140): photo 4 with its 110 px head, two lines, then the two notes at 36.56 px, 7 lines, and the record line ends at y 928 (at 47.8 px it would end at 1,239); photo 3 the same way ends at 1,022 (1,367 at 47.8 px); photo 5's short line, 7 lines at 42.19 px, and its step, 7 lines at 47.8 px, end at 1,112, 28 px inside the guard. Slide 3's longer step, 6 lines at 48 px in R-8's layout, ends at y 624, clear of the tracker at 957. Square 2's, 5 lines at 36 px in today's layout, ends at y 779, 31 px inside the 2:1 band's foot at 810.

### For sign-off (turn 3)

For the evidence reader: the four drawings CD-M8 places are the chart kit's own, each drawn with no fault from the kit (`faults` empty), at 728 px (S28), 656 px (S19), 720 px (S04) and 722 px (S20); no figure, label or source line is written by the generator. S04's source line is left out on purpose: it is Rule 23.13's fault.

### Words for (turn 3)

- `R['23.9']['failure_caption']`: "about 5 px" is about 7 px as drawn (7.05 px at a 358 px feed); the plate now shows S19, the page chart of S95's figures.
- `R['23.13']['failure_alt']`: the frame now draws chart S04 itself, L8 and the caption band; "a box standing for chart S04" no longer holds. `R['23.13']['fail_chart']` is no longer printed.
- The generator appends every word each of the four pictures shows ("Its words: …"); the first sentence of each `failure_alt` is the editor's.

### Not tested (turn 3)

- The rebuilt exports: every measure above was taken in the guide's fonts on my page, not on the kit's PNGs, which still hold the words of 00:30 UTC.
- The four CD-M8 plates at 390 px and in the charcoal theme.

Turn 3 done, 01:01 UTC.

- `work/build/scripts/phase-4/phase4_ch22_build.py`: done, the main session's to assign, 01:01 UTC.
- `work/build/scripts/phase-4/phase4_ch23_build.py`: done, the main session's to assign, 01:01 UTC.

## Second pass (DR-191), 02:26 UTC

The creative director's rescore keeps C23-K and AK2 at 3 on craft: TikTok's photo 2's record line ends 5 px above "2 of 5".

### Measured (the export `20261201_TikTok-Photo-2-Of-5-Homeownership-Under-35-1080x1920.webp`, written 01:34 UTC, by script)

- The kicker's two lines, ink y 244 to 318. S20's drawing: its box from y 330.5 (240 + 79 + 12) to 1,118.5 (the kit draws S20 280 layout px tall at any width, 787.5 px here); its ink ends at y 1,098 (the slope's axis rules, about 40 px under the Under 35 label). The kit's drawing is 280 px tall at 236, 300 and every width I tried, and narrower than 236 the kit faults ("the slope has under 60 px between its axes"), so a shorter chart layout would mean editing S20's spec, which this pass does not do (G3-02).
- The record line ("Record: Census Bureau, Housing Vacancy Survey", the editor's `record_chart`, signed off) sets 16 px under the drawing's box in two balanced lines on 47 px: ink y 1,137 to 1,170 and 1,183 to 1,218, x 123 to 547. "2 of 5" starts at y 1,223. The sign-off sits at x 686 to 777, y 1,166 to 1,257.
- One line will not do: the words run about 840 px at 36.56 px, so the line would fill the whole 840 px box and cross TikTok's button column (x 780 to 960 below y 840) and the sign-off.

### Ruling: R-10, for Engineer R (`renderers/social.mjs`, `a40_photos()`, photo 2's record line only)

- The record line starts where the drawing's box ends (margin-top 0 in place of 16), since that box already holds 20 px of empty ground under the axis rules, and sets on 44 px lines, as the place line does, in place of 47. Its size stays 36.56 px (13 px on the 384 px feed), its width 590 px, balanced, its words as signed off.
- Expected, from the measures above: ink y about 1,119.5 to 1,197.5, so about 21.5 px under the axis rules' ink and 25.5 px above "2 of 5"'s ink; x 123 to 547, 137 px clear of the sign-off (EV14-2 asks 14). Please measure the export by script: if "2 of 5" sits less than 24 px under the record line's ink, take the margin to −2 px, which still keeps the line clear of the axis rules' ink by about 20 px.
- Photos 1, 3, 4 and 5, the chart and every word stay as they are. No generator edit: no plate's layout moves; chapter 23's generator runs again after A40's rebuild for the plate hashes alone.
