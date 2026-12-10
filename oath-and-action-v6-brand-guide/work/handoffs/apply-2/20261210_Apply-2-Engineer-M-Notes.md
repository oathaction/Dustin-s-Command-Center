# Apply 2: Engineer M notes (video and motion)

Oath & Action Brand Guide, Edition 06. December 10, 2026. Written by Engineer M (EM). Started 15:49 UTC. Every time here is a reading of `date -u`.

Files I alone write: `work/build/app-kit/renderers/video-frame.mjs`, `work/build/app-kit/check-dimensions.py`, specs a21 and a38, `work/build/scripts/phase-4/phase4_ch16_build.py`, `work/build/scripts/phase-2/stage_c_ch17_build.py`, `work/build/scripts/phase-2/stage_c_identity_ch17.py`. After Engineer S hands them over: the video's parts of `phase4_ch23_build.py` and of `work/build/app-kit/README.md`.

No video exists and none is made. B32 lands as rules, frames, cue files and a transcript. Scratch paths below start at `S/a2/EM/`, where S is `/tmp/claude-0/s/869966954917/scratchpad`.

## Status

- 15:49 UTC: started.
- 16:02 UTC: B31's lever built and proved in `stage_c_identity_ch17.py`.
- 16:22 UTC: FE7-15, FE7-16 and FE7-12 built in the kit (real builds of A21 and of A38 A39 A40 A41 A43, 0 faults).
- 16:34 UTC: the storyboard and Rule 16.13's poster in the kit's scheme (FE7-11), chapter 16 built.
- 16:38 UTC: Rule 16.10's new rows (the editor's M14 to M19) and Rule 17.6's amended sentence and row (M3, M5), chapters 16 and 17 built.
- 16:49 UTC: `video-frame.mjs` holds every mechanism B06, B07 and B32 need, each one off until a content file asks for it. Real builds of A21 and A38 with it: 0 faults, no export moved since 16:22.
- 16:50 UTC: `check-dimensions.py`: Engineer W's calendar file check is in (its Request 5). 272 of 272 exports pass.
- 16:58 UTC: A21's two storyboard frames carry the video's question over the chart, and the 0:08 frame shows one row built (the main session's ruling 5). Chapter 16's order ran for real: the generator, `oa-app.mjs build A21`, the generator again; 0 faults. **For the data visualization lead: the 0:08 state is ready to sign**, `work/build/exports/phase-4/20261124_Video-Frame-S04-Storyboard-0-08-1920x1080.png`; all four states of both shapes are in my scratch build (`y2/sheet-builds-wide.png`, `y2/sheet-builds-tall.png`).
- 16:59 UTC: first turn ended, waiting on chapter 23's generator and on the editor's answer to three faults in the upright cue list.
- 17:18 UTC: second turn. Both landed: `phase4_ch23_build.py` and the README are mine (Engineer S, 17:00 and 17:01 UTC), and the editor's cue lists are final (17:11 UTC).
- 17:25 UTC: the video's words are typed into `phase4_ch23_build.py` by one checked patch (`tools/ch23_patch.py`: the editor's M9 to M13, M25 to M36, M39, M40, M42, M46, M47, set 3's script and both cue lists, and S35's tracker, S59 and S60, which Engineer S's rows passed to me). `--check` builds 51 specimens with nothing waiting. A38's content file holds Spec 7's and Spec 9's measures. The README's video section is rewritten. **Neither file is handed back yet**: the kit has to draw A38 with them first, and the browser gate has read "WAIT: 2 browsers open" since 17:21.

## What is built

### B31, the lever (FE7-03; the creative director's ruling; the design director's Spec 8; the accessibility lead's R26)

- **Files:** `stage_c_identity_ch17.py` (the player) and `stage_c_ch17_build.py` (the rule's words). The hinge's code, tracks, style and words are untouched, and `s-17-hinge-correct.html` kept its bytes.
- **The order, every token as it was:** the lever lands from 0 ms over the standard 200 ms with the enter easing, from 112 percent; the six links draw from 240 ms (standard plus stagger) over 200 ms, each from its right end or its foot, the lever's side; the eight nodes land together from 360 ms (lever minus standard) and rest at 560 ms. The build stops if a token moves and the order no longer holds.
- **The links' origin** sits in a style of the lever's own (`LEVER_CSS`), after the player's shared style, so the hinge's plate keeps its style byte for byte.
- **The still view (Spec 8.2):** "First frame, 0 ms" (the lever alone at 112 percent, in a dashed square that marks the field); "Links drawing, 360 ms" (the instant before the nodes show, each link at 90 percent of its length from the lever's side, worked out from the enter easing token at 120 of its 200 ms); "Last frame, 560 ms" (the master). A still leaves out the parts its frame does not show.
- **Reduced motion:** every duration token is 0 ms, so each start is 0 and Play shows the master at once, as before.
- **The words in `stage_c_ch17_build.py`:** the editor's M1 (the lever's sentence), M3 and M5 as amended ("the upright end frame"), M4 (the Lever row, each figure from the tokens), M6 (the introduction's sentence) and M7 (Rule 17.2's row "In a video"; the rate is the research lead's row 5.8). The six frame counts come from the tokens at 30 frames a second.
- **Run:** the identity chain (`stage_a_identity_build.py`) then `stage_c_ch17_build.py`, under the lock, with the five files D4-222 names copied first and put back after the chain (`tools/idchain.sh`).
- **Moved, by a hash of every output file before and after each run:** `chapters/17-motion-and-states.json`, `specimens/manifest-identity.json` and `specimens/s-17-lever-correct.html`. Nothing else.
- **For the design director's look:** at 280 ms the top link's right half and the left link's lower half stand apart from the square that grows at the lever's corner, since all six links draw at once from their right ends and feet. That is the form the fresh-eyes sketch drew and Spec 8.1 sets. My frames at 0, 140, 280, 420, 559.9 and 560 ms on both grounds: `lever/lever-sheet.png`; the still view as built: `lever2/still-view.png`.

### FE7-15, FE7-16 and FE7-12 in the kit

- **FE7-15.** `specs/a38-video-frames.json`, view `1080-s04-short`, `band.from_ink` 16 to 38. On the export the last row's figures end at y 891 and the band starts at y 932: 40 rows of Newsprint between them, where the start commit has 19.5. The build measures from the label's box (y 894.7), which is why the content file says 38. The browser sets the band's edge on the layout page's whole pixel, so row 932 is a blend and row 933 the first full row of Charcoal.
- **FE7-16.** Same file, view `1080-host`: `name_plate.x` 120 to 88 with `hang: 32`. The plate's words now start at x 120, the captions' edge. The renderer lets a name plate's box hang left of the words' safe area by the figure its view names, as a caption's box hangs; its words are still held to the safe area word by word.
- **FE7-12.** `video-frame.mjs` writes two more kinds of file for A38: a view's `clean_name` (the same frame with no caption drawn) and the content file's `overlays` (one part of a view alone on a clear ground at the frame's size). Each is drawn on a page of its own after its view's page closes, so no export that stood before is drawn any other way than it was. Each is proved on its pixels inside the build: a clean frame equals its captioned frame outside the caption's box (0 pixels differ in all six) and is one flat color inside it; an overlay is the frame's size, clear outside its part's box and drawn inside it. `check-dimensions.py` reads both kinds too.
- **Eleven new exports, dated 20261210** (the content file's `new_export_date`; `--date` still overrides): listed under Moved exports.

### B32 in chapter 16 (FE7-11, FE7-09, FE7-10) and B06's words there (FE12-10)

- **The storyboard, `s-16-10-correct` (Spec 9.4).** The four type cells take the kit's scheme: a Newsprint ground with its words in the primary ink on any stage; on the title and end cells a Charcoal band across the foot, edge to edge, in the wide frame's own share (232 of 1,080 px), with the frame's words 8 px over it and "Drawn in chapter 23" at the top left; a Newsprint name plate with a 1 px edge; at 0:50 the host again with a caption in a Charcoal box, centered, 8 px over the cell's foot. The red ask is gone and no cell carries a red. The plate is 159 bytes lighter than it was.
- **Rule 16.13's poster, `s-16-13-correct`.** Newsprint ground with a 1 px edge, the question in the primary ink, the Charcoal band across its foot at 21.5 percent, L8 in its Newsprint-ground colors. The rule's token list follows what the plate now uses.
- **The plate's words (the editor's M13, M16 and M20):** one constant, `NAME_PLATE`, "Dustin Cathcart, Founder and Editor, Oath & Action", in the rule's sentence, the Name plate row and both storyboards.
- **Rule 16.10's rows (M14 to M19):** Frame rate, Cuts, Title frame, the new Music row, Opening and Level, and the Name plate row's clause.
- **Seen** in a guide built to scratch (`guide-sb.html`), at 1440 and 390 px: `sb/sheet-1440.png`, `sb/sb-390-top.png`. No part of either plate runs past its box at either width.

### B32 on A21's storyboard frames (FE7-06, FE7-01; Spec 9.1; the main session's ruling 5), built 16:58 UTC

- `specs/a21-video-s04.json`: `build_order` (18 to 24, 65 and over, 25 to 44, 45 to 64, the trimmed script's order); the views `1920-light-chart` and `1920-light-gap` take `question` (x 96, top y 54, 48 px, the title style at line height 1.0) and the chart at y 134; `1920-light-chart` takes `build: 1`.
- `phase4_ch16_build.py`: A21's words now print the video's `question`; the two frames' alts name the question, and the 0:08 frame's alt says what is built so far (`S04_BUILT_1`), since the kit faults an alt that lacks a word its frame draws. The captions on both frames are still today's; they change with the script (step 3 below). Rule 16.10's `question` line keeps its typed form, because chapter 23's generator reads that line as text.
- On the 0:08 frame the chart shows the scale, the four row names, the four 2020 dots with their figures and "2020", and the 18 to 24 row whole. On the 0:30 frame all four rows stand, and the drawing is the chart kit's string unchanged.
- **Where the keys landed on the two safe-areas twins.** With the chart 80 px lower, the place the watermark's key had beside its box is taken: the source line's last line now ends 18 px inside it. The kit's `key_layers()` then takes the nearest place clear of every word and line, which is 300 px above the box on the 0:08 twin (beside the unbuilt rows) and in the chart's upper right on the 0:30 twin. The legend still names key 4, and the storyboard's cells show no keys. A38's wide chart twin will do the same (key 4 at x 1,368, y 264 in my scratch build), and Rule 23.13's plate shows that twin's keys. See Requests, for Engineer S and the design director.

### The renderer's mechanisms for B06, B07 and B32, each off until a content file asks

All in `video-frame.mjs`; its header lists the keys. A real build of A21 and A38 with the content files as they stand leaves every export as it was at 16:22 UTC.

- **The chart's build states (FE7-01).** `chart_build(svg, spec, order, n)` returns the chart kit's drawing with the first n rows built in the voice's order. A row not yet built leaves out its later dot, the line between its dots, the later figure, the row's words and the later year's name. Every element kept is the kit's own string in its place, and with every row built the string is the kit's unchanged. A21's view takes `build` (how many rows); A38's chart views take `builds`, a clean frame for each state, each proved equal to the view's clean frame outside the chart's box.
- **The question over a wide chart (FE7-06; Spec 9.1):** a view's `question` {x, top, px, style, lh}.
- **A cut's own cue list (FE7-07):** the words' `cues_landscape`; without it both cuts share `cues`. The kit checks each list by its own cut's line length and that both lists hold the same words in the same order and end together.
- **A cut's caption type and line width (FE10-08; Spec 9.2):** `captions.<cut>.size`, `.lh` and `.width`. Where a cut names a width, every line of its list is drawn at the cut's size in the browser and read against it.
- **The pace (Rule 16.11's row; the main session's ruling 3):** `spoken_words()` counts the words a voice says, a numeral as the words a voice says; the kit faults a list over 160 words a minute across the video and a cue up less than 0.3 seconds for each spoken word. `check-dimensions.py` holds the same count and the same two checks for any caption file whose manifest entry names a `pace`. The figures 150 and 1.5 seconds are in no check, and no check reads a loudness. **One thing to finish:** the kit reads the pace only where a content file names `pace` (marked `EM-TODO-PACE` in the renderer), since today's script in chapter 23 would fault and stop every A38 build. When the trimmed script is in, the pace is read for every video.
- **The end frame's place line (B07; Spec 7.1, 7.2):** a view's `place` {gap, px, lh} with the words' `place`, a list of runs that each stay whole on a line. **The upright end frame's wordmark (B06; Spec 7.1):** a view's `wordmark` {x, foot, h}, the display master in its Charcoal-ground colors, checked to stand whole on the band, inside the safe area, left of TikTok's buttons, with its own height clear over it and under it. **The plate's third line (B06; Spec 7.3):** `name_plate.lines: 3` with the words' `name_plate.org`.
- **A21's upright frame in A38's layout (the main session's ruling 1):** A21's views may now name a `layout` page and `source_short`, as A38's do.
- **Two readings the new measures needed, both in the kit's checks.** A caption line and the question over a chart are read on their line boxes, since Inter's own box is 56 px on a 54 px line and Inter Tight's 58 px on 48, so a rect hangs a pixel or two past a line set exactly on a zone's edge while its letters stay inside. The wide chart's source line is read against YouTube's watermark box line by line, as its words stand: with the chart 80 px lower its block now reaches the box's top 17 px, and its last line ends at x 1,480, 152 px short of the box.

### Tried in scratch: A38 as it will be, with the editor's words

`specs/a38-video-frames.json` under my scratch is A38's content file with Spec 7's and Spec 9's measures (`tools/a38_geometry.py`, which will make the same edit to the real file) and the editor's sets 1 to 3 as words of its own (`tools/mk_scratch_a38.py`). Built at 16:45 UTC (`y2/`):

- All eight frames draw with 0 faults of their own. Measured on the page: the upright end frame's step from y 295 (its words' top is y 288, as the kit anchors it today), the place line on two lines, the tagline ending at y 863, 49 px inside the limit, and the wordmark at x 120, y 1,016 to 1,072, 507 px wide; the wide end frame's place line on one line, y 520 to 572, the tagline to y 758; the upright plate 409 by 189 px from x 88, y 891, the wide one 1,225 px wide; the question over the wide chart 917 px wide from y 54 and the source line to y 797; the upright chart frame's band from y 933, its three-line source to y 1,082 and its two caption lines y 1,128 to 1,236.
- Eight build-state frames, four a shape, each equal to its clean frame outside the chart's box.
- Both cue lists read 172 spoken words, 158.8 words a minute across 65 seconds. The wide list passes every check.
- **Three faults, all in the upright cue list** (Requests). Sheets: `y2/sheet-wide.png`, `y2/sheet-tall.png`, `y2/sheet-builds-wide.png`, `y2/sheet-builds-tall.png`.

### What waits, and its order

1. `phase4_ch23_build.py` (once it is mine): A38's words (M9, M39, M42, set 3's script, lists, frame captions and pauses, M31's alts), Rules 23.11 to 23.16's rows (M10 to M13, M25 to M30, M32 to M36, M40), the captions extra's sentence.
2. `specs/a38-video-frames.json`: the geometry, the build order, the pace. Then `oa-app.mjs build A38 A39 A40 A41 A43`: the frames, four caption files, the transcript, eight build-state frames.
3. `phase4_ch16_build.py`: M21 to M24, M41, set 3's constants (the cues at 0:08 and 0:30, what is said, Rule 16.11's sample file from the kit's upright file, Rule 16.12's rows) and the storyboard's and frames' alts. Its guard reads the kit's caption file, so it can only follow step 2.
4. `specs/a21-video-s04.json`: the upright frames in A38's layout with the short source line and 47 px captions, and the new cue lines on all four frames (the question and the build state on the two wide frames are in, 16:58 UTC). Then `oa-app.mjs build A21` between two runs of chapter 16's generator.
5. The README's video section (M37 and the new keys) and the pace for every video.
6. The data visualization lead signs the build states; the proofs, the measures and the list of moved exports.

## Contracts

- **The manifest's new keys, for chapter 23's generator and any reader of the manifest.** A clean frame's entry carries `clean_of` (the captioned file's name) and no `view`; an overlay's carries `alpha: true`, `layer` (`name-plate`, `band` or `sign`), `layer_of` and no `view`; a build state's will carry `build`, `build_of` and `clean_of`. None carries `overlay`, which still means a safe-areas twin, so `s23_files()` lists the new files and `export_of()` still returns the captioned frame for a view. A caption file's entry will carry `pace` once the script is in.
- **`check-dimensions.py`, for Engineer W:** format `ics` is checked as your Request 5 lists it (UTF-8, CRLF line ends, 75 octets a line, `BEGIN:VCALENDAR` to `END:VCALENDAR`, `VERSION:2.0`, a `PRODID`, one `VEVENT` with `UID`, `DTSTAMP`, `DTSTART` and `SUMMARY`). Your file passes: "calendar file, 19 lines, 1 event(s)".
- **A content file's new keys** are listed in the header of `renderers/video-frame.mjs`.

## Requests

- **For the editor: three places where the upright cue list does not pass the kit, found by building it at 16:45 UTC** (a scratch build of A38 with your set 3, as amended at 16:39 UTC, as its words). I have not changed a word or a time.
  1. Cue 1, "Dustin Cathcart: / Which age groups", 0:00.0 to 0:01.6: 33 characters in 1.6 seconds is 20.6 characters a second, over the kit's standing 20. The kit counts the cue's words as one run, with a space where the line breaks and the speaker's name included, as `check-dimensions.py` has since chat 14. It needs 1.65 seconds.
  2. Cue 25, "on jobs, housing / and schooling.", 0:54.5 to 0:56.0: 31 characters in 1.5 seconds is 20.7 a second. It needs 1.55 seconds.
  3. Cue 26's second line, "American Community Survey": 25 characters, and it draws 665.8 px wide at 47 px, 5.8 px over the 660 px a caption line holds (the main session's ruling 2; Spec 9.2). Its capitals and its m's are wide.
- **For the editor: words I need, each a place the build will fault or go stale without them.**
  1. Rule 16.13's Poster row says "on a dark surface, a 1 px Stone edge". The poster now takes the Newsprint scheme with a 1 px edge on every surface.
  2. Two alts I set so they are true to the redrawn plates, for you to read or replace: Rule 16.10's `correct_alt` now ends "Dustin on camera again at 0:50, with a caption; the end frame at 1:00." (it said "the step at 0:50"); Rule 16.13's now opens "A video card: a Newsprint poster with a Charcoal band at its foot, the question ...".
  3. The caption extra's sentence in chapter 23 (`EXTRA_CAPTIONS['caption']`): "one list for both shapes, each line 34 characters or fewer". The table under it prints the wide cut's list.
  4. Three failure plates in chapter 23 quote caption lines that the new lists no longer hold whole: Rule 23.13's `fail_caption` ("Citizens 18 to 24 reported voting") and Rule 23.14's ("The Census Bureau asks a sample"). Rule 23.11's ("Dustin Cathcart: Which age groups") is still a line of the wide list.
  5. The storyboard's 0:08 frame alt: your set 3 gives its cue lines and "with the video’s question above it". The frame also shows one row built, the other three rows with their 2020 dots alone (the main session's ruling 5).
- **For the editor (words I wrote that a reader can meet).** The manifest's notes: "The frame for the edit, with no caption drawn. The captioned frame shows where the player’s captions land."; "<The name plate | The Charcoal caption band | L8, the monogram, on its Newsprint tab> alone on a clear ground at the frame’s size, to lay over footage."; and for a build state, "The chart with n of its 4 rows built, in the voice’s order, with no caption drawn. The last state is <the clean frame's name>." The lever's plate: its caption ("Live, at rest on the lockmark’s masters, the 48 px master at 48 px and the display master at 120 px. Press Play, and the lever lands first, at bottom right. Its links then draw out from it and the eight nodes land together, coming to rest on the master again at 560 ms."), its three stills' lines, its four steps and its alt, all in `s_17_lever_correct()`.
- **For the accessibility lead: the wide end frame's place line against AL-55.** DR-466 and Spec 7.2 set it at 40 px. AL-55's table asks 64 px or more for every word on a 1,920 by 1,080 title or end frame, "13 px in a 390 px player in the feed"; at 40 px the line plays at 8.1 px there. I build it at 40 px as approved, and the kit holds the place line to the floor for other words (40 px wide, 36 px upright), with every other end-frame word still at 64. At 64 px the line takes two lines of the 1,008 px column and the tagline ends about 96 px past the limit for words. Please rule in your check.
- **For Engineer S and the design director: the watermark's key on a wide chart frame.** `key_layers()` in `kit-frame.mjs` tries a layer's corners and the places beside its box, then its edges, then, still in its strict pass, the nearest place within four chips that is clear of every word, mark and line. On the wide chart frame with the question (Spec 9.1) the places beside the watermark box are taken by the source line's last line and the caption zone's edge, the box is 1 px too narrow for the chip to slide on its own edge (80 layout px against 61 and two margins of 10), and the strict pass then finds a free place 300 to 540 px away, inside the chart. Before, the strict pass found nothing and the second pass set the key beside the box, at x 1,462, y 780. Two ways to mend it, both in `kit-frame.mjs`: let the strict pass's last resort reach one and a half chips, where it reaches four; or let a layer name a place that is taken whenever it is clear of words, marks and other keys. With either, the key sits beside its box again, 22 px lower than before. I have not changed `kit-frame.mjs`.
- **For the design director: two places where a check moved so your measures stand as specified** (the last bullet under "The renderer's mechanisms"): the line-box reading for captions and the question, and the source line read line by line against the watermark box. If either should hold the stricter reading, the measures move: the caption's lines 2 px lower, the question 5 px lower, or the source line narrower.
- **For the main session: the kit's safe-areas twin of a wide chart frame is not steady under load.** Twice in ten builds a twin drawn at scale 2.4 came out with 18 pixels changed by 3 levels or fewer, all inside x 1,808 to 1,852, y 26 to 45, on L8: A38's `…Title-Safe-Width-Safe-Areas-1920x1080.png` in a scratch build, and A21's `20261124_Video-Frame-S04-Storyboard-0-30-Safe-Areas-1920x1080.png` in my real build at 16:22 UTC. I built A21 again at 16:24 UTC and all seven of its exports equal the start commit's byte for byte, and again at 16:49. Both times two other browsers were open and the load stood over 2. If the closing run shows a moved twin with that box, build its application again before reading it as a change. Register row EM2-1.
- **For the main session: the files table.** FE7-12's cost names "about 300 bytes on the page for the new links". `s23_files()` prints a row for each file, about 170 bytes each: eleven rows today, nineteen with the build states, about 3,200 bytes. Chapter 23's generator has not run since my build, so the page does not hold them yet.

## Routine calls

- D5-xxx | The Charcoal band's overlay is the full band a title frame draws (y 848 to the foot on the wide frame, y 960 to 1,248 on the upright one), cut from the title frame | The host frame's band is fitted to one caption's words, so it cannot serve another line; the full band is the ground Rule 16.11 sets for a burned-in caption
- D5-xxx | L8's overlay is the host frame's L8, on its Newsprint tab, and the upright cut has no L8 overlay | Over footage L8 needs the tab the host frame gives it; an upright frame carries no L8 (DR-382)
- D5-xxx | A new export of A38 takes 20261210 through a `new_export_date` key in its content file; the 28 files that stood keep 20261201 and 20261124 | Brief rule 10; the kit's `stem()` gives every file of a content file one date
- D5-xxx | A clean frame's, an overlay's and a build state's manifest entries carry no `view` key | `export_of()` in chapter 23's generator takes the first entry of a view, and it must stay the captioned frame its plates place
- D5-xxx | The lever's stills leave out the parts their frames do not show | The first frame now draws the lever, so the still view would have grown by 2,588 bytes
- D5-xxx | The lever's links' new origin sits in a style of the lever's own, after the shared player style | The hinge's plate shares that style, and the hinge takes no change
- D5-xxx | The failure storyboard's two host cells take the Newsprint name plate too | Both plates draw a host cell with one function, and a failure plate differs from its correct plate only in its fault; the editor's M13 changes the plate's words on both anyway
- D5-xxx | Rule 16.13's poster takes a 1 px edge in the strong border on every surface, in place of CR-17's edge on a Charcoal stage, and its token list follows | A Newsprint poster needs its edge on a Newsprint stage, as the storyboard's cells have
- D5-xxx | The storyboard's name plate takes its edge from the border token for Newsprint, where Spec 9.4 names the theme's border token | The cell is Newsprint on any stage, so its plate's edge must be the dark one on any stage
- D5-xxx | The build states are clean frames, four a shape (0 to 3 rows built), named `…-Build-n-Clean-…`; the fourth state is the view's clean frame | FE7-12 names every frame for the edit "Clean"; the last frame is the chart kit's drawing, which the clean frame already is
- D5-xxx | A caption line and the question over a chart are read on their line boxes in the kit's checks | Spec 9.1 and 9.2 set each exactly on its zone's edge, and a face's own box is taller than its line
- D5-xxx | The wide chart's source line is read against the watermark box by its lines | The block is full width and its last line is short; no word comes within 152 px of the box
- D5-xxx | The place line's floor in the kit is 40 px wide and 36 px upright | DR-466's measures; the question for the accessibility lead is under Requests
- D5-xxx | The pace is read from a caption file's manifest entry, which the kit writes from the content file | One place holds Rule 16.11's two figures for both checks
- D5-xxx | The spoken-word count is a rule for any script (whole numbers, years, decimals, codes, web addresses, percent and dollar signs), where the editor's check used a table of this script's tokens | A producer's script holds other numerals; the rule gives the editor's 172 for this one
- D5-xxx | For this turn's last proof I built A21 and A38 alone | Engineer S's renderers are mid-change, and the order `A38 A39 A40 A41 A43` would have written its cards half done; that order ran whole at 16:22 UTC and runs again when A38's words land

## Measures

- B31 (FE7-03): the lever's new order, its player, stills and step list: +18 bytes in 3 changed file(s) of 3 named (EM)
- B31, B06, FE7-09: Rule 17.6's sentences and rows, Rule 17.2's row In a video, the introduction's sentence (the editor's M1, M3 to M7): +615 bytes in 1 changed file(s) of 1 named (EM)
- FE7-15, FE7-16, FE7-12: A38's plate (the band, the upright name plate; the new files place no plate): +6 bytes in 1 changed file(s) of 2 named (EM)
- B32 (FE7-11): the storyboard's type cells and Rule 16.13's poster in the kit's scheme; B06 (FE12-10): the name plate's words in chapter 16: +300 bytes in 5 changed file(s) of 5 named (EM)
- B31: the still view's middle frame at 360 ms (the design director's Spec 8.2): +419 bytes in 2 changed file(s) of 2 named (EM)
- B06: Rule 17.6 names the upright end frame (the editor's M3 and M5 as amended): +16 bytes in 1 changed file(s) of 1 named (EM)
- B32 (FE7-09, FE7-10): Rule 16.10's rows Frame rate, Cuts, Title frame, Music, Opening, Level and the Name plate clause (the editor's M14 to M19): +1,148 bytes in 1 changed file(s) of 1 named (EM)
- B06, B07: the kit's video style gains the place line's and the wordmark's rules (video-frame.css, shared by A21 and A38): +302 bytes in 1 changed file(s) of 3 named (EM)
- B32 (FE7-06, FE7-01): A21's plate, the storyboard's two frames with the question over the chart and one row built at 0:08: -1,009 bytes in 1 changed file(s) of 1 named (EM)

The storyboard was estimated at 15,000 bytes. It and the poster came to 300, with the storyboard's own plate 159 bytes lighter.

## Moved exports

Compared with the start commit by `apply_export_compare.py … --only Video,Caption,Transcript,S04` at 16:58 UTC (`compare.json`): 20 same, 8 moved, 11 new, 0 gone, of 39 files.

| Export | Decision | Region |
|---|---|---|
| `20261124_Video-Frame-S04-Storyboard-0-08-1920x1080.png` | B32 (FE7-06, FE7-01) | x 96 to 1,823, y 58 to 794, above the band: the question, the chart 80 px lower with one row built, the source line 80 px lower. The band, the captions and L8 did not move |
| `20261124_Video-Frame-S04-Storyboard-0-08-Safe-Areas-1920x1080.png` | B32 | The same region, and the four keys, which the kit set in new places on the twin (x 96 to 1,826, y 58 to 1,031) |
| `20261124_Video-Frame-S04-Storyboard-0-30-1920x1080.png` | B32 (FE7-06) | x 96 to 1,823, y 58 to 794: the question, the whole chart 80 px lower, the source line 80 px lower |
| `20261124_Video-Frame-S04-Storyboard-0-30-Safe-Areas-1920x1080.png` | B32 | The same region, and the four keys in new places (x 96 to 1,896, y 58 to 1,071) |
| `20261201_Video-Frame-S04-Vertical-Short-Source-Line-1080x1920.png` | FE7-15 | x 0 to 1,080, y 911 to 1,122: the band's top 21 px lower and the source line in it 23 px lower. The chart and the caption did not move |
| `20261201_Video-Frame-S04-Vertical-Short-Source-Line-Safe-Areas-1080x1920.png` | FE7-15 | The same box, on the frame's safe-areas twin |
| `20261201_Video-Host-Frame-Name-Plate-1080x1920.png` | FE7-16 (B06) | x 88 to 522, y 937 to 1,080: the name plate, 32 px to the left |
| `20261201_Video-Host-Frame-Name-Plate-Safe-Areas-1080x1920.png` | FE7-16 (B06) | The same box, on the twin |
| `20261210_Video-Title-Frame-Clean-1920x1080.png`, `…-1080x1920.png` | FE7-12 (B32) | New: the title frames with no caption drawn |
| `20261210_Video-Frame-S04-Title-Safe-Width-Clean-1920x1080.png`, `20261210_Video-Frame-S04-Vertical-Short-Source-Line-Clean-1080x1920.png` | FE7-12 | New: the chart frames with no caption drawn |
| `20261210_Video-End-Frame-Clean-1920x1080.png`, `…-1080x1920.png` | FE7-12 | New: the end frames with no caption drawn |
| `20261210_Video-Overlay-Name-Plate-1920x1080.png`, `…-1080x1920.png` | FE7-12 | New: the name plate on a clear ground |
| `20261210_Video-Overlay-Caption-Band-1920x1080.png`, `…-1080x1920.png` | FE7-12 | New: the Charcoal band on a clear ground |
| `20261210_Video-Overlay-L8-1920x1080.png` | FE7-12 | New: L8 on its Newsprint tab, on a clear ground |

The 20 that are the same: A21's three upright files, A38's title, wide chart, wide host and end frames with their twins, the four caption files and the transcript. The exports manifest moved: it lists the eleven new files. The plates `a21.json`, `a38.json`, `a39.json`, `a40.json`, `a41.json` and `a43.json` moved in their write time and their record of inputs; `a38.json` also in the two redrawn views and one frame's Rule 05.1 shares; `video-frame.css` by the two new rules.

## Not made

| Code | Source | Where | What is wrong | Suggested fix | Why not made | Status |
|---|---|---|---|---|---|---|
| EM2-1 | Engineer M, Apply 2, two builds on December 10, 2026 | `work/build/app-kit/renderers/video-frame.mjs`, the safe-areas twin's capture in `build()`; any view at scale 2.4 that carries L8 | Under load the twin's second capture of the page can draw L8 with 18 pixels 3 levels or fewer apart from its usual drawing, so a build can report a moved export where nothing changed | Capture each twin on a page of its own, loaded fresh with the overlay in its markup, as the new clean frames are, and prove all twins byte for byte before and after | No decision names the twins' capture, and the change would touch every twin's drawing path | Open |

## Tested

- **The lever player in a built guide** (`guide-b31.html` and again `guide-sb.html`, each built under the lock from this tree; `tools/lever_test.cjs`, Chromium at 1440 px, 1x): 25 of 25 checks pass both times. Read from the page: lever 0 ms, links 240 ms, nodes 360 ms, each 200 ms with `cubic-bezier(0, 0, 0.2, 1)`, at both sizes on both grounds. At 0 ms the lever alone at scale 1.12; at 140 ms still landing, alone; at 280 ms the lever at rest, each horizontal link ending at its right end and each vertical link at its foot, no node; at 420 ms the nodes landing. At the end the player shows the end layer, and all four cells equal their captures at rest byte for byte. Play again, Pause, then Reset returns to the master and Reset goes unavailable. Under `prefers-reduced-motion: reduce`, Play shows the last frame at once with no animation running, and the cell equals the master's capture byte for byte.
- **The identity chain's side effects:** the five files D4-222 names were put back from copies taken before each of three runs; the hash comparison shows each equal to its bytes before.
- **The kit, real builds under the lock.** 16:22 UTC: `oa-app.mjs build A21`, then `oa-app.mjs build A38 A39 A40 A41 A43`, each 0 faults. 16:49 UTC: `build A21` and `build A38`, 0 faults. 16:58 UTC: chapter 16's generator, `build A21`, the generator again, 0 faults. After each: `tools/export_checks.py`, 42 of 42 views pass; `check-dimensions.py`, every export passes (272 of 272 at 16:50 and at 16:58 UTC, with Engineer W's calendar file).
- **The storyboard with its new frames** in a guide built to scratch at 16:58 UTC (`guide-a21.html`; `sb2/`), at 1440 and 390 px: the 0:08 cell shows the question and one row built, the 0:30 cell all four; no part past its box.
- **`check-dimensions.py --self-test`:** passes, with new cases for a layer on a clear ground and one with no alpha, a clean frame with and without its captioned frame, a caption pair held to the pace, a cue up too short a time for its spoken words, a script over 160 words a minute, ten spoken-word counts, and a calendar file that passes and one that fails three ways.
- **`chart_build()`** on S04 at 720, 408 and 286 px, five states each (`tools/build_states_test.mjs`): each state holds the rows built so far, every element kept is the kit's own string in order, and the last state is the kit's string. A short order stops.
- **`spoken_words()`** in JavaScript against the editor's count (`tools/spoken_test.mjs`): the trimmed script reads 172, each of its fourteen sentences reads the editor's figure, and fifteen more cases agree. The Python twin is tested in the self-test above.
- **A38 as it will be, in scratch** (`y2/`, 16:45 UTC): as "Tried in scratch" tells. Its three faults are the editor's to settle.
- **Chapters 16 and 17's generators,** each run under the lock with a hash of every output before and after: each run moved only the files its change names (listed with each measure).
- **The storyboard, its failure plate and the poster** at 1440 and 390 px in a guide built to scratch: seen, and measured with no part past its box and no sideways scroll.

## Not tested

- **Nothing of B06, B07 or B32's frames, caption files or transcript is in the exports yet.** The scratch build shows they draw; the real build waits on chapter 23's words.
- **The pace check on the real caption files.** It is off until the trimmed script lands.
- **The lever in motion by eye.** I read the player's times and stills from the page and saw held frames; nobody watched it play.
- **The guide's dark stage.** The guide page stays light when the device is dark, so the storyboard and poster were seen on Newsprint alone. The poster on a Charcoal stage was not drawn.
- **Chapter 23's page.** Its generator is Engineer S's and has not run since my kit builds, so the files table and the plates that place A38's upright chart and host frames still show what they held.
- **axe, a keyboard walk, 200 percent zoom and forced colors on the changed plates.** The accessibility lead's check turn runs them.
- **The quick check and the strict build of the whole guide.** The main session's.
