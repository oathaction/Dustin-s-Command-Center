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

## Requests

## Not fixed

| Code | Source | Where | What is wrong | Suggested fix | Why not made | Status |
|---|---|---|---|---|---|---|

## Tested

## Not tested
