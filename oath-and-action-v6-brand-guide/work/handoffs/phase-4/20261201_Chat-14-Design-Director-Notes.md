# Chat 14, design director's notes

Design director (oa-design-director), chat 14, December 1, 2026, started 20:03 UTC (read with `date -u`). Work: the brief's section 3.3 (rulings on Engineer Q's diagnosis, QC13b-4 and QC13b-5) and section 3.6 (DD-4 in `work/handoffs/phase-4/20261125_Chapter-22-23-Specs.md`, in hand-overs; the register's rows CD12b-S4, CL12b-1 with CD12b-S2 and DR-350; the rule plan for chapter 23's three channels and the video frames). Layout in the generators waits for the main session's word. Scratch: `/tmp/claude-0/-home-user-Dustin-s-Command-Center/3e13566b-d36f-51c2-b4d8-79d03d8d1293/scratchpad/c14/design-director/`.

## Where I am

21:28 UTC. Turn 2 done (section "Turn 2" at the end): Rules 23.11 to 23.17 placed with the caption files' extra and Rule 23.1's new rows; 23.18 to 23.24 built and waiting for the editor's A40 words; rulings on ED14-1, S76's link, the end frames' step and EV14-2; DD-4f in the specs. `phase4_ch23_build.py` is the editor's now. Before that: step 1's rulings (20:20 UTC), DD-4a to DD-4e (20:23 to 20:32 UTC).

## Routine calls

Each is a call inside approved rules; the clerk numbers them. The rulings for Engineer Q above are calls too (DQ-1 to DQ-6).

- D4-xxx | Chapter 23's vertical frames take the research lead's new row `video.vertical_shared` (top 288, right 192, bottom 672, left 120, TikTok's column); A21 keeps `video.vertical` | The four platforms post one vertical cut, so its words must clear the largest zone on each side (F5); chapter 16 is approved (DR-329, D4-734)
- D4-xxx | The landscape frames' title-safe area is EBU R 95's graphics-safe box (x 96 to 1,824, y 54 to 1,026), with the bottom tenth kept for the player's controls and AL-58's caption zone above it | The only published 16:9 title-safe area found today (F5); YouTube's player could not be measured (RL14-3), so A21's control band stays as our estimate
- D4-xxx | One full-bleed Charcoal band holds the caption zone on every video frame but the host frames, and stays as the vertical chart frames' ground | Any app's or player's captions then land on a dark ground and never on our words (AL-58); it is each frame's one dark panel (Rule 05.1); without it a vertical chart frame ran 93 percent Newsprint (DD12b-R1a)
- D4-xxx | One S04 video runs through the title, chart, host and end frames, the YouTube thumbnail, the Shorts cover and the TikTok cover, all carrying the question "Which age groups reported voting in 2024?" | Rule 16.10's own example; a thumbnail stands for its video (DL14-12 refused S44); one key keeps the title and the pictures' words the same
- D4-xxx | The title frames carry the question alone, with L8; no kicker and no wordmark | AL-60 has every word on a title frame spoken, and the platform prints our name beside the video
- D4-xxx | The host frames' name plate sits on an opaque Newsprint plate with a 1 px edge, one line where it fits, the name in Inter 600 | AL-61 allows Newsprint or Charcoal; a Charcoal plate over the Charcoal caption band would read as two dark panels, and the light plate reads on any footage
- D4-xxx | The end frames keep YouTube's end screen box (x 1,152 to 1,824) empty and print no address or handle | AL-60; DR-55 and DR-308; the step's link goes in the description in words
- D4-xxx | The YouTube thumbnail carries the question alone, at 216.6 px on a 1,920 layout, with no L8, and a Charcoal band under YouTube's badge | AL-64 (the title's words or fewer), DL14-9 (no figure), DQ-2's card scale; YouTube prints our avatar and name beside every thumbnail
- D4-xxx | The Shorts cover, the TikTok photos and the vertical stills take A36's band, y 1,380 to 1,920 | One form for every vertical still under an app's own words; Rule 05.1 holds in the 4:5 crop too
- D4-xxx | TikTok's cover is A38's vertical title frame, chosen as the cover's moment; no new export | TikTok sets a cover from a moment of the video and states no size (F3)
- D4-xxx | Every channel header (X, YouTube, both LinkedIn covers) carries the tagline alone, right-aligned in two lines broken after "answers", over a Charcoal foot strip, and no wordmark | Each platform types our name beside the header; one form reads alike on every channel; X's header set it (10.1)
- D4-xxx | A22's one drawing exports at 1,080 (most platforms), 800 (`youtube.avatar`'s exact row) and 400 (`linkedin.page_logo`'s); B stays 58 percent of the tile everywhere | Rule 23.1's one avatar is one drawing; each row names an exact size; identity geometry does not move for TikTok's ads circle (AL-65)
- D4-xxx | LinkedIn's single image is S76's one-figure card (A33's form), and its document is S18 in six pages | S76 adds the chapter's ninth domain (DL14-2, DL14-7); S18 keeps every domain once where S90 would make D09 two (DL14-12)
- D4-xxx | The LinkedIn document's pages take A35's slide form, the whole source line on page 5 and the record line under the drawing on page 2 | DL14-8's own fallback; one form for every page, with its place in words in the band (AL-67 item 8)
- D4-xxx | TikTok's photos export as lossless WebP if the container writes it, else JPEG at quality 95 | `tiktok.photo` takes JPEG and WebP only (F3)

## Rulings for Engineer Q

Read at 20:18 UTC: Engineer Q's "Diagnosis" (written 20:13 to 20:17 UTC, DQ-1 to DQ-6), with the accessibility lead's AL-53 to AL-71 (AL-55, AL-63) and A-5 read first, as the main session asked. I checked the two causes that differ from the register's words myself before reading the diagnosis: `s23_4_failure()` writes `{a[0]}<br>{a[1]}`, and `card_html()` draws `.src` as a sibling of `.bd`, so the check's ground walk finds Newsprint. Both agree with Engineer Q.

- **DQ-1, the platform's own type (kind A): yes, the platform's sizes stay, marked `data-oa-type="platform"`, read against the 13 px floor and contrast at the frame's width and never against D2-254.** Reason: the frames teach how Substack sets our words, and R-1 measured those sizes; rounding them onto our scale would draw a page Substack never shows. Where a platform sets a word under 13 px, the frame draws a labeled box (`part_box`) in its place, never the small words. Our own words in the same frame keep D2-254.
- **DQ-2, our cards at their export size (kind B): option (a), a written card scale.** An export is an artboard for the width a phone's feed draws it at, 390 px: its words are D2-254's phone floor drawn at the export's width over 390 (13 to 36 px and 26 to 72 px at 1,080; 13 to 40 px at 1,200, A27's feed width also 390), or D2-254's column at the export's own width (A01's 104 and 110 px, X's header's 80 px at 1,500, which reads at its own width). The frame states its feed width in one attribute, and the check reads both sets. Reason: it is the rule DD-2 already drew by (13 px at a 390 px feed) and AL-47 and AL-54 already check on the files, so no export moves; option (b) would hide a real fault in the same stage, and (c) would redraw every checked card. A34's chart card (36 and 40 px) is the chart kit's approved drawing (G3-02, Rule 14.141), placed byte for byte (DL13b-5, DL14-7): its frame takes DQ-3's image mark, so the check reads it as the kit's file, which the chart kit already checks at its own sizes.
- **DQ-3, our exports inside a platform's page (kind C): yes, read as an image, marked `data-oa-image`, its words checked on the file itself.** Reason: Instagram's grid, X's feed and Substack's column draw a picture of our file at the platform's scale, and showing that scale is what Rules 22.6, 23.8 and 23.9 teach; the kit checks the same file at true size (`floor_px`, contrast, the live box, `check-dimensions.py`). Two conditions: the mark goes only on a box that draws a file the kit exports and checks (or a view of it the chapter shows at true size), and the frame's alt names what the image holds.
- **DQ-4, where an overlay label sits: option (a), a numbered key in the drawing and a live legend under the frame, for chapters 22 and 23 (and DD-4's new frames).** Each layer keeps its line and takes a numeral (1, 2, 3, in the legend's order) in the label face on a chip of the frame's ground, sized to read 13 px or more at the narrowest width the plate draws that frame at any of the four widths (a scaling frame never draws under 320 px; a fixed frame at its fixed width), placed in the layer's corner and never over a word of the frame (the kit checks the chip's box against the view's word boxes, AL-63). The legend is live text in the caption style (14 px) and the secondary ink, one entry a layer, the numeral in the label style then the layer's words from `FRAME['overlay']` (the editor's), with the figures and their basis there, not in the drawing (CD12b-S2); it shows and hides with the same switch. Each line sits on the outer side of the box it marks, so it never crosses a word or an axis number inside it (CD12b-S2), and every line, solid box and circle takes its Newsprint twin (AL-63, AL13b-3). A view smaller than about 160 px (the avatar sizes) takes no overlay; its 1,080 px file view carries it. `s-22-7-correct` keeps its switch on at load, since Rule 22.7 teaches the crops; every failure plate starts with its overlay off. Reason: a label drawn at the frame's scale cannot reach 13 px on a 1,080 px frame drawn 107 px wide (option c), a legend under 48em alone (b) leaves the 1,440 rows' labels at 6.51 px, and live legend words read at 14 px at every width, reach a screen reader when shown, and hold the basis sentences the frame had no room for. Chapter 16's A21 and Rule 16.11's plates stay as built (D4-734): CL12b-1 and CD12b-S2 stay open there for board 2.
- **DQ-5, `s-23-2-failure`'s source line (QC13b-4): nest the line in the band, no exemption.** Reason: the line already shows at its ink, 7.25 to 1 on Charcoal, and the plate's one fault is the line's size and its run past the 3:4 box; an exemption for contrast would claim a fault the picture does not have and hide one if a later edit made it real.
- **DQ-6, step marks in our cards: the cards stay as signed off (SO-5, DL13b-7); the alts carry each step's state in chapter 11's words.** Across the carousel every state is already in words on the slides (slide 1's line says steps 2 and 3, the hearing and the committee vote, never happened; slides 2 to 5 each name their step and its date), and each slide's tracker is a picture whose state the slide's alt gives: "steps 1, 4, 5 and 6 done; steps 2 and 3 never happened", never "struck through" (Rule 11.2's words, A-5's intent; AL-45, AL-50). A32's grid cells are DQ-3's images, and their alt names the posts. Reason: A-5 binds a live tracker; a picture's words reach a reader through its alt, so the alt must use the guide's state words, and redrawing signed-off slides for words the carousel already carries would add a second fault. The words are the editor's (Words for, below); the accessibility lead checks them.
- **QC13b-5: Engineer Q's fix stands (a space between the two `span.ln` in `x_header()`, and `{a[0]}<br> {a[1]}` in `s23_4_failure()`); no overlay word moves.** Reason: the near misses come from the joined text "answersto", not from overlay placement; the register's words for QC13b-5 should be corrected at the close (Requests).
- **Which drawings stay live: none of the kit's.** Every kit drawing in chapters 22 and 23 is a C4 picture (D4-136, D4-209), and every fault drawing is a picture with `readable=False`, an alt with every word it shows and its exemptions with their reason (D4-211, D4-299). Live text stays for what a builder copies or a reader must read in order: Rule 23.3's table of alts and post words, chapter 22's slots and files lists, the plates' heads, lines and captions, the new legends (DQ-4), and DD-4's caption cues and file lists. Reason: a picture's words reach a reader through one alt; words a builder copies must be selectable text, read in order, at D2-254's sizes.
- **Engineer Q's other fixes need no design call and I agree with them:** a suffix a view on the two hatch ids (W12b-1's "one pattern per plate" would leave a view placed alone with no pattern); the check reading tokens inside a page only where it restates them in cqi; the stage test counting only marks outside a frame's page.

Rulings for Engineer Q: done, 20:20 UTC.

## Specs

The hand-overs live in `work/handoffs/phase-4/20261125_Chapter-22-23-Specs.md`, section "DD-4" at the end, with a line each in the hand-over list at the top:
- **DD-4a ready, 20:23 UTC.** The rules every DD-4 application follows (overlays by DQ-4, type, red, pictures, alts, no mark, no figure on identity parts, exports), and the video frames A38 (`video-frame.mjs` extended; A21 unchanged): the safe areas and zones from `video.landscape_graphics_safe` and `video.vertical_shared`, the band, nine views (title, S04, host and end frames at 1,920 by 1,080 and 1,080 by 1,920, and DR-350's version B for board 2), the overlay's layers, the exports with four caption files, the checks, and four items to confirm.
- **DD-4b ready, 20:25 UTC.** YouTube: the avatar and watermark as A22's one file (`youtube-sizes` at 160, 98 and 72 px); A39's banner (the tagline at 131.3 px, right-aligned, in the web band YouTube shows at every width, a Charcoal foot strip), the channel page at 1,440 and 390 px from F1, the thumbnail (the question at 216.6 px on a 1,920 layout, no mark, a Charcoal band under YouTube's badge) and the Shorts cover (inside the centered 4:5 box, A36's band).
- **DD-4c ready, 20:29 UTC.** TikTok: the avatar's `tiktok-sizes` (172 and 140 px, the ads circle as information); the cover as A38's `1080-title` moment (no new export); A40's profile at 390 px; the carousel on S20 in five photos at scale 2.7907, A36's band, the sign-off at x 684, WebP or JPEG exports.
- **DD-4d ready, 20:30 UTC.** LinkedIn: the logo square at 128, 64 and 48 px, exported 400 by 400; the company cover (tagline at 77.5 px clear of the measured footprint, a 40 px strip) and the personal cover (81.2 px, our estimate of the photo's box, a 56 px strip); the profile pages; S76's one-figure card in A33; A43's tagged PDF on S18 in six pages in A35's slide form; A37's card as LinkedIn draws it. DD-4b amended at the same time: A22 exports the same drawing at 800 by 800 for `youtube.avatar`'s exact row.
- **DD-4e ready, 20:32 UTC.** The rule plan: 14 new rules, 23.11 to 23.24, in four groups (video frames 4, YouTube 3, TikTok 3, LinkedIn 4), each with its correct plate and one-fault failure, extras for the caption files and the files list, Rule 23.1's new rows, group lines, the examples' count, suggested WCAG rows and a bytes estimate (about 800,000 of 875,000).

## Words for

**From the rulings for Engineer Q (20:20 UTC), for the editor:**
- `phase4_ch23_build.py`, `PAGES['A35']['view_alts']` for `slide-1` to `slide-5`, and `alt` and `alt_short` where they name the tracker: each step's state in chapter 11's words, "steps 1, 4, 5 and 6 done; steps 2 and 3 never happened", never "struck through" (DQ-6).
- Both generators, `FRAME['overlay']`: the legend's words, one entry a layer, each with its figure and its basis, since the drawing now carries only a numeral (DQ-4). Engineer Q's step 2 names the keys it reads.

**From DD-4 (20:23 to 20:32 UTC), for the editor, in `phase4_ch23_build.py`'s word fields once the keys exist (the engineer of the new renderers names them as it builds; my layout turn adds the rules' keys):**
- `PAGES['A38']`: `question` ("Which age groups reported voting in 2024?" is Rule 16.10's own; one key for the frames, the thumbnail, the covers and the video's title, 100 characters or fewer); `step` (read from the research notes with a stop); `tagline` fixed; `name_plate` fixed, "Dustin Cathcart, Founder and Editor"; `placeholder`; for each view `caption` (two lines, 42 or 34 characters), `alt` (every word it shows) and `time`; `cues` (the cue list, AL-57: speakers, brackets, figures as spoken); `source_short`, DL14-4's line word for word; `legend`; `signature`.
- `PAGES['A39']`: the channel's description (opening with the tagline), the video's description (finding, S04's publisher, title and period, the transcript's link, the whole source line read), `alt`, `alt_short`, `carried_by` and `view_alts` for each view, `legend`.
- `PAGES['A40']`: the profile's name, handle (Illustrative) and bio; each photo's words in DL14-6's order and its place ("n of 5"); the post's title (90 UTF-16 units) and description (4,000, every photo's words, the whole source line); alts; `legend`. DL14-6's "must not" list.
- `PAGES['A41']`: the company page's tagline field (repeating the tagline) and About text; the personal headline ("Founder and Editor, Oath & Action"); the placeholder's words for Dustin's photograph; alts; `legend`.
- `PAGES['A33']['linkedin']`: `kicker`, `headline` (two lines, B joins them), `counts`, `context` and `source` word for word from DL14-7, `alt`, `alt_short`, `post`. DL14-7's "must not" list.
- `PAGES['A43']`: the document's title (the PDF's `/Title` and LinkedIn's document title), page 1's hinge headline, each page's heading, the notes' and table's words, the place lines, page 6's words, the post words (AL-68), alts. DL14-8's "must not" list.
- `PAGES['A37']['linkedin']`: the post's words (S24's finding, qualification, publisher and period, the link last).
- `R['23.11']` to `R['23.24']`: every key, with the failure plates' drawn words; `R['23.1']` naming all seven platforms and the 800 and 400 px copies; `W['intro']` and `W['groups']` (four new group lines, DD-4e); `VIEW_WORDS` for every new row.

## Done

- **Part A rulings (brief 3.3), 20:18 to 20:20 UTC:** read Engineer Q's diagnosis, AL-55, AL-63 and A-5, and checked two of its causes in the code myself (`s23_4_failure()`'s `<br>`; `card_html()`'s sibling band); ruled DQ-1 to DQ-6, QC13b-4 (nest the line), QC13b-5 (the space), which drawings stay live, and agreed Engineer Q's other fixes. "Rulings for Engineer Q: done, 20:20 UTC."
- **DD-4 (brief 3.6), in `work/handoffs/phase-4/20261125_Chapter-22-23-Specs.md`:** five hand-over lines at the top of the file and a section "DD-4" at its end: the rules for every new application; DD-4a the video frames (A38, ready 20:23 UTC); DD-4b YouTube (20:25); DD-4c TikTok (20:29); DD-4d LinkedIn (20:30; DD-4b's avatar paragraph amended at the same time); DD-4e the rule plan (20:32). No other part of the file changed. The register's rows: CD12b-S4 settled for chapter 23 by `1920-s04` (DL14-3); CL12b-1 with CD12b-S2 settled for chapter 23's frames by DQ-4's keys and legend; DR-350's two versions drawn as `1080-s04-whole` (in the chapter) and `1080-s04-short` (board 2 only), placed side by side at 390 px on board 2; Rule 16.11's plates and A21 untouched (D4-734), each carried under "Not fixed" for board 2.
- **Notes:** this file, written from 20:04 UTC.

## Requests

- **Engineer of the new renderers (brief 3.7), by hand-over:** build from DD-4a to DD-4d. `video-frame.mjs` extended under keys only A38 sets, then A21's run order with its four exports 0 pixels differing; `social.mjs` extended for A22's new views and exports (800 and 400 px), A33 `linkedin`, A37 `linkedin-card`, A39, A40 and A41; A43's tagged PDF (a new `document.mjs` if needed). Before installing anything for WebP, tell the main session (DD-4c).
- **Research lead (to confirm, each with a stand-in in DD-4):** where YouTube's player draws its controls and captions (RL14-3), and the watermark's place and size; the end screen elements' sizes on YouTube Studio's grid; a YouTube channel description's limit; TikTok's bio limit and its profile grid's cut (RL14-4); LinkedIn's post limit and the company page's tagline field limit; the personal cover's footprint (RL14-1). **With the editor:** a real step with its date and place for A38's end frames, written into the research notes so the generator reads it with a stop (as chapter 22's `STEP`).
- **Data lead:** sign-off from SO-8 on A38's S04 frames (`1920-s04` at 2.4; `1080-s04-whole` at 408 layout px; `1080-s04-short`), A40's photos on S20, A33's S76 card and A43's S18 pages, when the main session sends them.
- **Accessibility lead:** a look at four calls that meet your rulings: the host frames' Newsprint name plate (AL-61), the title frames without a kicker (AL-60), the band kept on the vertical chart frames (AL-58), and DQ-4's keys and legend (AL-63).
- **Main session:** DQ-4's keys and legend change every overlay label in chapters 22 and 23, so Engineer Q's step 2 is larger than a placement fix; and AL-71 (DR-332's treatment for chapter 23's new page plates) asks for D4-720's treatment in this chat for the new plates, which the main session schedules. For board 2: DR-350's pair; "Not fixed" below; AL14-1, RL14-2 and DL14-NF1 from the other owners.
- **Main session, for the clerk at the close:** the register's QC13b-5 row reads "overlay words run into the tagline"; the cause is the missing space between the tagline's two line spans (Engineer Q's diagnosis), so its "What is wrong" and "Suggested fix" cells should say so when the row is closed.


## Not fixed

| Code | Source | Where | What is wrong | Suggested fix | Why not made | Status |
|---|---|---|---|---|---|---|
| DD14-NF1 | Design director | Rule 16.11's plates (`s-16-11-correct`, `s-16-11-failure`) and A21's overlay, chapter 16 | CL12b-1 and CD12b-S2: the overlay's labels are sized by hand and are the loudest words in the frame | DQ-4's numbered keys with a live legend, as chapter 23's frames now take them; then A21's run order | Chapter 16 is approved (DR-329) and does not change in this chat (D4-734) | Open, for board 2 by name |
| DD14-NF2 | Design director, from the research lead's F2 and RL14-5 | A39 `banner`, the whole file as a TV may show it | Rule 05.1 is judged on the web band (about 79 percent Newsprint); the whole file would run about 92 percent, and how a TV shows it is not measured | Dustin's photograph of the channel on a TV; if a TV shows the whole file, a Charcoal field under the web band | The web band is what every computer, tablet and phone shows (measured); a field drawn for an unmeasured view would change what the web shows | Open, a question for board 2 |
| DD14-NF3 | Design director | `1080-s04-short` (DR-350's version B) | Its captions at Rule 16.11's 37.5 px sit at 16.25 px on its 468 px layout page, off D2-254, so if Dustin chooses it the check reads them as the player's type (DQ-1) | Nothing until Dustin chooses; then the captions keep `data-oa-type="platform"` | Board 2 decides (DR-350) | Open, information for board 2 |

## Tested

- Read by me in the code, 20:05 to 20:10 UTC: `guide_check.js`'s `pageArt`, `frameOk`, the text and locked-line passes and the `SCALE_FLOOR` and `SCALE_CEIL` lists; `phase4_ch23_build.py`'s `card_html()` (the band `.bd` a sibling of `.src`) and `s23_4_failure()` (`{a[0]}<br>{a[1]}`); `lib.mjs`'s `overlay()`, `frame()` and `PLATE_CSS`; `kit-frame.mjs` and `video-frame.mjs` whole. Both of Engineer Q's corrected causes match what I read.
- The specifications JSON's rows for YouTube, TikTok, LinkedIn and the video frames, read by script after the research lead's write (20:18:05 UTC), including `video.landscape_graphics_safe`, `video.vertical_shared`, `tiktok.avatar`'s circle and `linkedin.page_cover`'s footprint; `instagram.reel` confirmed as a row id.
- S04's, S20's, S18's and S76's titles, evidence labels and source lines read by script from their specs.
- Arithmetic by hand for every size in DD-4 (DQ-2's card scale, the safe boxes, the drawn sizes at each width, the budgets); text widths scaled from X's header's measured 835 px for "A country that answers" at 80 px.
- My new text in the specs file and these notes scanned by script for em dashes, en dashes and the listed fillers and corporate verbs: none left (two uses of "just" recast).

## Not tested

- No browser opened and no build, generator or kit run: no DD-4 drawing exists yet, so every "shares to expect" and every drawn size is my estimate by area and arithmetic, and every text width is scaled from one measured line without kerning.
- Whether DQ-4's numeral keys find a clear corner in every existing chapter 22 and 23 frame, and whether the legend's switch works with the plate's `:has()` rule without a shared kit file: Engineer Q's step 2.
- The live platforms: YouTube's player and watermark, TikTok's app, LinkedIn's signed-in pages and personal profile, a TV.

## Turn 2, the layout of Rules 23.11 to 23.24 (December 1, from 21:12 UTC)

The main session's word at 21:12 UTC. Read: Engineer Q's "Done" (the markers `data-oa-type="platform"`, `data-feed-w`, `data-oa-image`, the overlay's numerals and live legend), Engineer V's notes and contract EV-C1 to EV-C5 (its view keys), the editor's ED14-1 and its calls on S76's link and the end frame's step, the research lead's FU1 and RL14-11, and the generator as committed.

### Rulings

- **ED14-1: confirmed.** Chapter 23's title frame holds three seconds with its question spoken (AL-60), so A38's opening differs from chapter 16's storyboard at 0:00 to 0:03. Chapter 16 does not change in this chat (D4-734), so the editor's row goes to board 2 by name, as written.
- **S76's LinkedIn post: reversed.** The post keeps its link, last on its own line (AL-70, AL-46, DD-4d), so a reader reaches the chart's page and its table. The clash the editor found is settled on Rule 23.24's side: its failure becomes a link post to a page with no share image in its tags, which LinkedIn draws as a card with no picture (DD-4f). An image post may end on its link as words; a post that exists to send readers to our page carries the link alone.
- **The end frames' step: FU1 serves.** Comment to the Census Bureau on the American Community Survey's questions by January 4, 2027 (FR Doc. 2026-22322, docket USBC-2026-0760). It has the date Rule 02.24 asks, any reader in any state can take it past this month, and it comes from the agency whose survey the video's figures rest on. Its tie is the agency and the act of answering its questions, not the voting supplement (RL14-11), so the frame names the American Community Survey by name. AmeriCorps' step is chapter 22's already and closes December 29; chapter 16's registration step has no date. The generator reads FU1's facts with a stop (`STEP`); the sentence is the editor's.
- **EV14-2, for Engineer V: the guard gives.** Photo 2's record line takes a 590 px measure (x 120 to 710) and stays two lines, its ink ending at x 670. For every photo the guard is now on the ink: no word's ink within 14 px of the sign-off's box (x 684 to 780, y 1,164 to 1,260); please check it on the ink and fail below 14 px. Reason: the words are DL14-6's, word for word, so shortening them reopens the data lead's ruling; at DD-4c's 540 px the line runs to three lines and over "2 of 5", a word on a word; Rule 08.2's masthead row already sets the lockmark 13 px from words, and the sign-off keeps Rule 08.2's place. DD-4f records it.

### Routine calls

- D4-xxx | A new group of chapter 23 joins the chapter only when every plate it needs builds, after the groups before it; an unplaced group's plates are built and checked by `--check` and left out of the write | The generator writes nothing while a plate waits; a group placed out of order would leave a gap in the rule numbers
- D4-xxx | Each upright frame, photo and page sits in its own 280 px item (`vp`, `vi`), two or more a line from 48em and one a line on a phone | The overlay's keys read 13 px at 270 px (DQ-4); frames sharing one row shrink to about 160 px on a phone
- D4-xxx | Wide frames that are not pages carry a line under 48em that opens their PNG (`fl`, AL-71); a wide page frame gives way to its line only once the kit exports that page; A43's PDF has its line at every width | DR-332 and AL-71; a line opens only a file that exists
- D4-xxx | The caption files' extra (`s-23-captions`, after 23.14) prints the cues from the wide cut's WebVTT export | The guide prints what the file holds, and the group waits on no word of its own
- D4-xxx | The rows' line for an upright item names its drawn width, "drawn 278 px wide", in place of a percent | A frame's layout width and its exported width differ by its device scale, so a percent would mislead
- D4-xxx | A short or record line in a failure plate is checked phrase by phrase against its chart's whole source line (`phrases_in`, DL14-10, Engineer V's reading) | DL14-7's band line shortens "current campaigns for House and Senate file" to "current campaigns file"

### Done

- `work/build/scripts/phase-4/phase4_ch23_build.py` (my layout turn; no word field of chat 13b's rules changed): the facts S04, S20, S18 and S76 read with stops (the gap's 27, S76's "$1,384.1 million" with its no-break space, S20's five groups) and FU1's step (`STEP`); drafts of every key for Rules 23.11 to 23.24 and the four group lines; `VIEW_WORDS` for every new view and the three lines; WCAG, token and related rows; `app()` with a switch; the layout helpers (`views_of`, `appv`, `frows`, `prows`, `vrows`, `frame_line`, `wide_line`, `pdf_line`, `NARROW`); 14 correct plates on Engineer V's view keys, the safe areas showing at load on 23.11, 23.15 and 23.17; 14 failure plates drawn from the tokens, each a picture with an alt that carries its words; the two extras; Rule 23.1's three new rows once A22 holds them; the groups' staging in `build_chapter()`; A38 to A43 in `APPS`, with A38's `step_record`.
- Runs under the lock: `--check` at 21:22:53 (stopped: S76's no-break space, fixed), 21:23 (exit 0); written at 21:23:34 (it moved `s-23-6-failure.html`: my set of wide views had taken the name `WIDE` of that plate's style; renamed `WIDE_KEYS`, rerun, the file back byte for byte); `--check` and the write at 21:26:00 with the captions extra reading the export: 17 rules, 36 specimens, 2 groups not placed yet.
- What moved, by hash against my record of every guide file taken at 21:22:53 before any run: `chapters/23-social-and-video.json`, `specimens/manifest-social.json`, `specimens/s-23-1-correct.html` (A22's three new rows), and 15 new specimens, `s-23-11-correct` to `s-23-17-failure` and `s-23-captions`. No file of another chapter moved; `manifest-web.json` was already changed by another owner before my first run.
- **Placed:** groups 5 (video frames, 23.11 to 23.14, with the caption files' extra) and 6 (YouTube, 23.15 to 23.17), and Rule 23.1's YouTube, TikTok and LinkedIn rows. **Waiting:** group 7 (TikTok) for the editor's `PAGES['A40']['photos']` and `['post_description']`, which Rule 23.20's table prints, and group 8 (LinkedIn) behind it; every plate of both builds and passes `--check` today.
- `work/handoffs/phase-4/20261125_Chapter-22-23-Specs.md`: DD-4f and its hand-over line.
- Bytes: chapter 23 at 519,309 of 875,000 in my strict build of 21:26 (356,187 before the new groups were placed, in my strict build of 21:23:56 to 21:24:15; 347,837 in D4-732's record); chapter 22 at 354,011 of 386,000.

### Requests

- **Engineer V (through the main session):** EV14-2 above (photo 2's measure; the ink guard on every photo). PNG exports of the three wide page views, `channel-1440` (A39), `company-1440` and `personal-1440` (A41), each with its `view` in the manifest, so their DR-332 lines can open them (AL-71). Until then they stay frames.
- **Main session:** my strict build of 21:26 UTC exits 1 on 90 warnings: every kit plate from A22 to A39 reads as older than `work/build/app-kit/renderers/kit-frame.mjs` (and A22 than `substack.mjs`), which changed after the kit's 21:18 build; chapter 22's six plates were printed before that build (PR-S5); chapter 20's `s-20-files` reads the exports manifest as it was. None is my layout: the kit's run orders after the last `kit-frame.mjs` edit, then chapters 20, 22 and 23's generators, clear them. Chapter 23's generator must run again after the editor's turn (groups 7 and 8) and after any kit rebuild.
- **Editor:** "Words for" below.
- **Accessibility lead:** the WCAG rows I suggested for 23.11 to 23.23 (`WCAG`), for chapter 19's map; the 14 px ink guard by the sign-off (EV14-2).

### Not fixed

| Code | Source | Where | What is wrong | Suggested fix | Why not made | Status |
|---|---|---|---|---|---|---|
| DD14-NF4 | Design director, turn 2 (closed in turn 3, 21:55 UTC: the PNGs exist and the lines print) | `s-23-15-correct`, `s-23-21-correct` | The three wide page frames have no page export, so under 48em they stay frames instead of giving way to lines (DR-332, AL-71) | Engineer V exports the three pages as PNGs; the generator then writes their lines with no change | The kit's file | Closed |

### Tested

- `--check` and the writes above, each under the lock, exit 0; every new plate passes `Ctx.spec()`'s checks (no heading or landmark, no dash, no literal color, no px font size) and its alt passes `check_copy()`; `B.check_chapter()` passes with 17 rules.
- The specimens dumped to scratch (`dump/`): each wide frame's line opens its file (`20261201_Video-Title-Frame-1920x1080.png` and the rest), A43's PDF line reads "a tagged PDF of 6 pages", the files extra lists 42 files.
- My record of every guide file's SHA-256 before the first run and after each write (`guide-before.sha`, `guide-after.sha`), and `git diff --stat` and `git status` on `work/build/guide/`.
- Strict builds to scratch under the lock: 21:23:56 to 21:24:15 (before placing; exit 1, 17 warnings, all chapter 22's) and 21:26:13 to 21:26:32 (exit 1, 90 warnings, the stale kit plates above; 14,418,461 bytes, 437 rules, 827 specimens).
- Rule 08.2's specification rows read for the sign-off's clear space (none stated; the masthead row sets 13 px).

### Not tested

- No browser: the plates at 1,440, 390 and 360 px, the items' wrap, the keys' drawn size in a 278 px frame, the legends and the lines under 48em are not seen.
- The failure plates' pixels: drawn in cqi to their frames' scale, not looked at.
- The guide check on chapter 23's new plates (the main session's).

### Words for

Every field below is in `work/build/scripts/phase-4/phase4_ch23_build.py`. My drafts sit in each, under chapter 02's rules, for the editor to rewrite in place. Facts read with a stop stay as read: `STEP` (FU1), `GAP_2024`, `S76_FIGURE`, `S20_GROUPS`, S18's title, S24's title, `TAGLINE`, `ADDRESS`.

- **`R['23.11']` to `R['23.24']`:** `title`, `rule`, `why`, `basis`, `specs`, `builders`, `correct_caption`, `correct_alt`, `failure_caption`, `failure_alt` for each; and the words the failure plates draw: 23.11 `fail_question`, `fail_caption`, `fail_buttons`; 23.12 `fail_step` (keep FU1's date from `STEP`), `fail_element`; 23.13 `fail_caption`, `fail_chart`; 23.14 `fail_name` (Rule 16.10's words, exact), `fail_caption`, `fail_placeholder`; 23.15 `fail_band`; 23.16 `fail_counts` and `fail_source` (each phrase checked against S04's whole line; `fail_figure` is read); 23.17 `fail_box`; 23.18 `fail_box`; 23.20 `table_head`, `fail_label`, `fail_desc`; 23.22 `fail_cut` and `fail_source` (DL14-7's band line, phrase checked); 23.24 `fail_box`. 23.19, 23.21 and 23.23 draw only read words. 23.24's failure is now the page with no share image (DD-4f).
- **`R['23.1']`:** `rule`, `specs`, `correct_caption` and `correct_alt` for seven platforms, since its plate now shows YouTube's, TikTok's and LinkedIn's rows; the 800 and 400 px copies of the one drawing.
- **`W`:** `intro` (the four new channels are in), the four new `groups` lines (drafts in place), `related_chapters` (02, 12 and 16's lines, as your draft has them), `sources` (YouTube's, TikTok's and LinkedIn's pages, EBU R 95, the Federal Register notice FR Doc. 2026-22322, and the S04, S20, S18 and S76 lines read from their specs).
- **`VIEW_WORDS`:** every new key (`youtube-sizes` to `linkedin-card`), `drawn`, `frame_line`, `wide_line`, `pdf_line`.
- **`EXTRA_CAPTIONS`:** `label`, `caption`, `alt`, `head`, `file_line`, `cuts`. **`EXTRA_FILES`:** `label`, `caption`, `head`, `alt`, `apps`, `formats`.
- **`PAGES`, the kit's words** (Engineer V's R-V4 and EV-C3 name each key): `A38` (`question`, `step` built on `STEP`, `name_plate`, `placeholder`, `source_short`, `frames.<key>`, `cues`, `transcript`, `legend`, `view_alts`, `switch`), `A39`, `A40` (`photos` and `post_description` place groups 7 and 8), `A41`, `A43`, `A33['linkedin']`, `A37['linkedin']` (its post); S76's post keeps its link last (ruling above). After the editor's turn: the kit's builds for the applications whose words moved, then this generator, then the strict build.

Turn 2 done, 21:28 UTC.

- `work/build/scripts/phase-4/phase4_ch23_build.py`: done, the editor's now, 21:28 UTC.

## Turn 3, groups 7 and 8 checked (December 1, from 21:43 UTC)

The main session's word at 21:45 UTC (the editor wrote "done, design director's now, 21:42 UTC").

### Checked against DD-4e

The editor's run placed Rules 23.18 to 23.24 through the generator's staging, and its turn changed none of my layout code (only `EXTRA_CAPTIONS`' words), diffed against my turn 2 source. Each placed plate holds DD-4e's views on Engineer V's keys: 23.18 A40 `profile-390`; 23.19 the five photos in 280 px items and `photo-2-app-390`; 23.20 the table of five photos and the description (six rows); 23.21 both covers with their phone lines, then the four pages, each its own row; 23.22 A33 `linkedin` and `linkedin-feed`; 23.23 the six pages two a line and the PDF's line; 23.24 A37 `linkedin-card`. No plate of groups 7 and 8 opens its overlay at load, as DD-4e sets. The three wide page frames still stay frames until Engineer V's PNGs land (DD14-NF4); the generator writes their lines with no change once they do.

### Rulings

- **The data lead's item, A40's photo 1:** photo 1 opens on Rule 13.1's evidence line, "Finding · Documented: a Census Bureau survey", the evidence word in A01's kicker style and the primary ink, a middle dot, the grade line in the secondary ink, at 13 layout px (36.3 exported); S20's title 24 px under it. (Amended 21:55 UTC: the record line stays under the title, below.) The topic kicker ("Finding · Housing") goes, and the description carries the topic. Reason: Rule 13.1 and S95's card set the grade line beside the evidence word, above the title, and A35's slide 6 draws it so already. DD-4f records it.
- **The data lead's item, A43's page 2:** the record line sets balanced, so "2025" no longer stands alone on its second line, and ends 16 px or more above the band (craft check 9; DD-4d's budget and overflow order). DD-4f records it.

### Requests

- **Engineer V, `renderers/social.mjs`, A40's photo 1 (the drawing at about line 687):** draw the evidence line above the title in place of the kicker, as A35's slide 6 draws its `so-t` line (`evidence_label · grade_line`, read from S20's spec), and drop the grade line under the title; photo 1's alt follows the new order.
- **Engineer V, `renderers/document.mjs`, A43's page 2:** `text-wrap: balance` on the record line, and its foot 16 px or more above the band.
- **Editor:** `PAGES['A40']['photos'][0]` in the drawing's new order, the evidence line first and no "Housing"; Rule 23.20's table prints that list. `PAGES['A40']['kicker']` stops printing on photo 1.

### Ruling, 21:55 UTC: A40's photo 1, the record line

- **Accepted: Engineer V's layout.** Photo 1 keeps its record line under the title, as the data lead's item 2 asks, and the title runs across TikTok's full safe width above y 840 (x 120 to 960, and x 120 to 780 below it), seven lines in place of ten. My turn 3 words "nothing under the title but the place line" are withdrawn. Reason: the title prints figures (37.0 percent, 2.0 points), and a figure keeps its source in the same picture (DL13b-11, DL14-6, Rule 13.6); the wider measure is the zone DD-4c already allows above y 840, and the kit's checks hold every word clear of TikTok's column. DD-4f's photo 1 row says so.

### Done (turn 3)

- Checked groups 7 and 8 against DD-4e (above): no layout change was needed in `phase4_ch23_build.py`; the data lead's two items went to Engineer V as requests and DD-4f rows, and photo 1's record line was settled at 21:55 UTC.
- `--check` under the lock at 21:44:37 UTC: 24 rules, 51 specimens, nothing waiting.
- After Engineer V's R-V5 round: the generator under the lock at 21:55:52 UTC, 24 rules, 51 specimens. Against my record of every guide file's SHA-256 taken just before (`guide-before3.sha`, `guide-after3.sha`), 14 files moved, all chapter 23's: `manifest-social.json`, `s-23-1-correct`, `s-23-11-correct` to `s-23-17-correct`, `s-23-19-correct`, `s-23-21-correct`, `s-23-23-correct`, `s-23-captions` and `s-23-files` (the rebuilt plates' hashes, the manifest, and the new lines); the chapter file did not move. The three wide page frames now give way to their lines under 48em: `20261201_YouTube-Channel-Page-1440x763.png`, `20261201_LinkedIn-Company-Page-1440x485.png`, `20261201_LinkedIn-Personal-Profile-1440x555.png` (DD14-NF4 closed).
- Strict build to scratch under the lock, 21:55:59 to 21:56:18 UTC: exit 0, 0 warnings, 14,666,226 bytes, 24 chapters, 444 rules, 842 specimens; chapter 23 at 765,899 of 875,000 (88 percent), chapter 22 at 354,442 of 386,000. Chapter 23 stays `IN_PROGRESS`.

### Not tested (turn 3)

- No browser: the plates of groups 7 and 8, the photo 1 and page 2 changes and the lines under 48em were read in markup, not seen.
- The guide check on the full page (the main session's).

Turn 3 done, 21:56 UTC.

- `work/build/scripts/phase-4/phase4_ch23_build.py`: done, the main session's to assign, 21:56 UTC.
