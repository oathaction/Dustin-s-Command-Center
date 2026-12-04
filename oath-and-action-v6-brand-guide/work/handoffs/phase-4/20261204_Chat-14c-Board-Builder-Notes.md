# Chat 14c board builder notes

Board builder (oa-design-director), chat 14c, December 4, 2026. Brief: `work/handoffs/phase-4/20261204_Chat-14c-Brief.md`, section 5.2. Scratch: `/tmp/claude-0/s/555877857922/scratchpad/c14c/board-builder/`.

## Where I am

17:05 UTC, the fix turn: the main session's brief (the editor's 46 rows, the creative director's CB-M1 to CB-M4 and CB-S1 to CB-S7, B7's W5b and PR-S3's line in C1). Part (a) done: "## L8 measures" and "## Rule 01.9 counts" below (main session told at 17:05). 17:20 UTC: parts (b) and (c) done, rebuilt and checked. 17:29 UTC: DR-191's short second pass done (CB-M5, CB2-S1, CB2-S2); replying.

16:05 UTC: started. 16:09 UTC (clock read in the same command as the write; a first write said 16:36 by hand and is corrected here): read everything section 1 names (CLAUDE.md, my role file, chapter 02's rules, V39 sections 1 and 2C, V38 2C, the log from line 8748, the rescore and first pass, the five "For Dustin" sections, the register from line 1032) and board 1's script. Writing `board2_build.py` next.

Plan, in order:
1. The script's frame on board 1's form: one build that reads (exports, manifest, `check-dimensions.py`'s output, the rescore JSON, the README's headings, the two build reports, the generators' `--page-words all`), a `--capture` form behind the gate, a `--kit` form for the scratch kit runs behind the gate and the lock.
2. What waits on nothing: every channel's exports at true size with their twins and sizes, the rescore table, the README's contents, the weight figures, the decisions in three groups with a slot for each W word.
3. One browser batch: the email at 600 and 375 px (images on and off, light and dark), the before and after plates, and the browser sketches (A8, B2 keys, B4 BR-1, B5, B6, B7, B10).
4. One scratch kit run: A23 at 1,344 by 256 px (21:4), A21's two proposals and the L8 sketches.
5. The phones for A3 and A4, composed from the exports at a 390 px phone's scale.
6. The W words when the main session says they have landed.

16:29 UTC: the script's frame, the capture form and the kit form are written; the browser batches (email, plates before and after, chapter 16 and 19 captures, the sketches for B2's keys, B4's BR-1, B5, B6, B7's S17, B10 and A8, and W1's 0:50 frame) and the scratch kit run (A23 at 21:4, A21's two proposals, L8's two places, A38 for the measures) are done. The main session said W1 to W8 landed (W5 as W5b); all placed in the script's `W`. Writing the board's sections next. 16:44 UTC: first full draft built and checked (below); replying to the main session.

## Routine calls

- D4-xxx | The scratch kit's sketches come from content-file copies in my scratch (`kit-specs/`) and five find-and-replace patches to the scratch copy's `substack.mjs` and `video-frame.mjs` (`KIT_PATCHES` in the script), each made to match once or stop | DR-367 asks the 21:4 wordmark from the kit; the kit has no key for a file's shape or L8's place, and the repository's kit is never written
- D4-xxx | A23's 21:4 fallback draws the 24 px master five times, 1,105 by 120 px, at x 120 and y 68 in the substack.wordmark row's 1,344 by 256 px, with 119 and 120 px of Charcoal at its sides | Whole multiples keep the master on whole pixels (craft check 2); the sides hold more than the 1.0x clear space (110 px); 1,344 less 1,105 is odd, so one side is a pixel wider
- D4-xxx | L8's landscape sketch moves the mark up to 18 px from the top (ink to y 52.6), its size and its 24 px from the right unchanged; the upright sketch sets it at the shared safe area's top right (x 792 to 888 from y 288) on the title frame | "Keep L8 wholly above y 54" with the least change; on the upright chart frame S04's top row runs to x 885 from y 288, so the title frame shows the place without a collision the recommendation does not ask about
- D4-xxx | The scratch kit's A38 run reproduces versions A and B byte for byte (`cmp` against the exports), so its facts give the phones' smallest words: A's chart and source line 24.38 px exported, 8.8 px on a 390 px phone; B's 30 px, 10.8 px | A3 asks each version's smallest word measured; the kit's own word list is the measure
- D4-xxx | B5's file name is "1200x630" (the share preview's file), the one size name in chapter 20's table; the brief's and the register's "1080x1350" names the same fault in chapters 22 and 23 | Read from the page of record's `s-20-files`; Inter draws it "1200×630" (captured)
- D4-xxx | B2's keys sketch keeps the plate's own label words in its legend lines, joined in one sentence per box, and sets key 1 above the safe area's top edge, clear of S04's words | DQ-4 places a numeral clear of every word; inside the box's corner it covered the "40" tick (first sketch, thrown away)
- D4-xxx | W1's sketch draws A38's host frame at 0:50 from the scratch kit's own export page with W1's first cue as its caption and the name plate hidden, since the plate names the host once, at 0:03 (Rule 23.14) | The coordinator's correction: W1 plays over the 0:50 host frame; the end frame keeps its cues
- D4-xxx | The README's headings print with typographic apostrophes on the board ("The guide’s own run orders") | The board's text check allows no straight apostrophe between letters; board 1 set the specification rows the same way
- D4-xxx | The board's body text sets Inter's contextual alternates off | Inter otherwise draws "1080x1350" in the board's own words as "1080×1350", B5's fault (seen in the first review shots)
- D4-xxx | "The live sizes still unread" lists the specifications rows marked not-found on the eight platform channels (Substack, email, X, Threads, Instagram, YouTube, TikTok, LinkedIn), not the website, print or slide rows | DR-366's checklist is for screenshots Dustin's accounts can take
- D4-xxx | A6's 3:4 cut and AL14-1's shared zone are drawn over the exports by the board script itself (Pillow: a Charcoal dashed edge with a Newsprint twin, TikTok's buttons hatched), each labeled a studio sketch | Neither needs the kit: a crop and an overlay on files that already exist
- D4-xxx | A4's phones put the story at full width under a 48 px status band in a 390 by 844 px black viewer, with Instagram's reply bar as outlined boxes (a message field and two buttons) under it, the places labeled our estimate | No measured layout of Instagram's viewer is on record; boxes with no words follow the kit's way of drawing a platform's parts
- D4-xxx | The email at 600 and 375 px is my own Chromium run of the export (eight captures, both color schemes, images on and off, PNG requests refused for off); the six that match an export's mode are byte for byte the kit's captures, and the two dark images-off ones are new | The brief asks the email in a browser in both schemes with images on and off; the kit exported six of the eight
- D4-xxx | The S95 card's new line (W5b) shows as words with the editor's table of what was tried, beside today's card at true size in A1, with no drawn card | The chart kit is approved; the editor's scratch check covers the fit, and the words go to an evidence reading first (the main session's word)
- D4-xxx | Each scrolling box's label names its file and says when the same file shows again | axe's landmark-unique rule (first full check: 3, then 5 duplicate labels)


- D4-xxx | CB-M1's sketches: the kit drew L8 at the shared safe area's top right on A38's five upright frame kinds and A21's chart frame on the shared row (`--kit --only l8`), and again with S04 59 px lower (`l8-moved`), which faults all three chart frames | The measures behind "## L8 measures"; the board shows each frame's top right, today beside the sketch
- D4-xxx | A slip, recorded: my first `--only` kit runs (l8, s95, a01) cleared the main sketch folders (`kit-exports`, `kit-out`), since the clearing ran for every run but A23-today; the main run was made again in this turn (version B again byte for byte the export), and each run now keeps its own folders | Found when the 21:4 file and the landscape L8 sketch were missing
- D4-xxx | CB-M2: the chart kit drew S95 from scratch copies of `s95.json` (today's matched A34's portrait and square byte for byte; W5b's passed, 0 faults), and the application kit drew A36 with the scratch copy's `s95.json` and its cut extended to "Chart:" in the scratch `social.mjs` (0 faults) | The chart kit is approved, so its scratch copy is the only place W5b can be drawn
- D4-xxx | CB-S3: the kit drew A01 from a scratch copy of its content file: today's copy faults once, "its short source line sets in 5 lines at 1080 px; Rule 23.2 asks three or fewer", and its staged PNG matches the export byte for byte; with the editor's line it draws with 0 faults | PR-S9's fault, measured by the kit itself
- D4-xxx | B3's pairs show each upright frame's top right, x 540 to 1,080 and y 0 to 960, at true size, today beside the sketch, so a pair fits the 1440 px column; the whole frames are in A1 | At 1,080 px each, a whole-frame pair needs sideways scrolling to reach the sketch's L8
- D4-xxx | B8's card keeps Rule 01.9's opening sentence and "Until you answer…" around the editor's facts, and drops "Chapter 22 holds four domains only if a step counts…", which the editor's facts restate | One statement of chapter 22's count
- D4-xxx | The scrolling rows and boxes take `position: relative` | The visually hidden stops after each label are absolutely placed and escaped the rows, widening the page to 2,241 px (the check's first run after CB-S2)
- D4-xxx | A2's A43 page 1 before keeps an alt written from its words (pdftotext), with the hinge headline as the file draws it; A27's and A36's befores take alts written from the files, the before manifest holding none for them | CB-M4
- D4-xxx | The wordmark test's two header pairs stay in a wrapping row | CB-S2 did not name them, and each view is a 1,440 px frame

- D4-xxx | CB-M5: Rule 16.10's sketch keeps the step label at its 19 px and lets the 0:50 cell grow from 113 to 170 px tall (five lines), and the changed rows print in the plate's own weights, with no bold | Set inside the 16:9 cell the label falls to 12.5 px, under the 13 px floor (measured in the sketch's first run); the caption says what the plate would need
- D4-xxx | CB2-S1: A38's upright title frame with L8 off is drawn from the scratch kit's own page of the frame with the mark hidden; it differs from the export only inside L8's box, x 960 to 1,055, y 25 to 57 (1,833 pixels, by script) | The recommended answer drawn beside today's frame at true size
- D4-xxx | CB2-S2: B8's facts and recommendation take the main session's words for S10 exactly | The record does not settle how S10 counts, and chapter 20 passes only under that reading

## L8 measures

Written 17:05 UTC, for CB-M1. Drawn by the application kit in a scratch copy (`--kit --only l8`, then `l8-moved`), from copies of A38's and A21's content files with L8 at the shared safe area's top right (`sign_at` / `sign` right 192, top 288: L8's box x 792 to 888, y 288 to 322.6, 96 by 34.6 px). What L8 meets comes from the kit's own word list (`facts.json`, word boxes in exported px; any word within 24 px of L8's box) and, for ink that is not a word, from the exports by script (pixels more than 40 levels from Newsprint inside L8's box; version B's top row by its ink).

| Frame | What L8 meets in that place | Kit faults |
|---|---|---|
| A38 upright title frame | Nothing: the question starts far below (its foot at y 912), so L8 stands alone about 370 px above it | 0 |
| A38 upright chart frame, version A (whole source line) | S04's top row: "80%" inks x 807 to 856, y 303 to 320, under L8; L8 sits on it | 0 (the kit checks no word against L8, Rule 12.3's own place) |
| A38 upright chart frame, version B (short source line) | No word under it: S04's top row ends at x 745 (ink y 306 to 328), so L8 stands 47 px past "80%" on the same line and reads as one more axis label | 0 |
| A38 upright host frame | Nothing within 24 px; the placeholder's words end about 50 px to its left and below | 0 |
| A38 upright end frame | Nothing within 24 px; the step's lines end left of x 780 | 0 |
| A21's chart frame on the shared row (B2's sketch) | The same as version A: S04 at 408 layout px from y 288, "80%" under L8 | 0 |

**What would have to move.** On the chart frames S04's top row would have to start under L8: 59 px lower (L8's 35 px and a 24 px gap, chart from y 347). Drawn that way (`l8-moved`), the kit faults all three chart frames: version A's source line ends at y 1,148 and B's at 1,157, inside the caption zone that starts at 1,128 (AL-58), and A21's source line runs 4 px into its captions. So the chart would also have to draw smaller (a smaller scale, which lowers the smallest word on a phone below today's 8.8 px for A, or 10.8 for B), or the source line would have to lose a line, which version A cannot. On the title, host and end frames nothing moves, but L8 floats well inside the frame, away from the corner Rule 12.3 names.

**Recommendation.** On upright frames, the craft reader's second option: no L8, and the platform's avatar and name sign the frame. TikTok, Reels and Shorts draw the account's avatar and name beside every upright video, and our avatar is B on the Charcoal tile (A22), so each upright frame is still signed by our mark, by the app. L8 inside the shared safe area either sits on or beside S04's top row, or forces the chart smaller to keep the source line out of the caption zone; on the other three frames it floats. The cost: a file downloaded and posted elsewhere carries no mark of ours on its upright cut. On landscape frames, keep L8 and move it wholly above y 54, as drawn (ink y 18 to 52.6). Both halves change approved Rule 12.3 and A21, so B3 stays by name. The editor writes B3's words.

## Rule 01.9 counts

Written 17:05 UTC, for CB-S5. Counted as the evidence reader counted (NB-1): the charts each chapter draws or names, each by the `domain` field of its chart kit spec (`work/build/chart-kit/specs/s*.json`), within the chapter as its unit. Sources: each chapter's JSON (`work/build/guide/chapters/*.json`, chart ids by script), the page of record's chart drawings (each chart's title matched to its spec), the application kit's content files (`chart` keys), and, for chapters 22 and 23, the evidence reader's own counts.

Chapters with one to three examples today, so none can pass one in four:

| Chapter | Examples today, by domain | Note |
|---|---|---|
| 16, Photography, illustration and video (approved) | S04 (D10): one | Every video plate (A21, Rules 16.10 to 16.13) draws S04; no other chart |
| 20, Web (approved) | S10 (all ten domains), S66 (D05), S86 (D04): three | The home page, the Act page and the article page; S10 is the atlas's own summary across domains, so whether it counts as a domain example is not in the record |
| 22, Newsletter and email | S28 (D10) and S29 (D01): two charts | Four examples in four domains once a step counts with what it ends and S20 (D09) in the welcome emails is counted (W6; D4-926) |

Chapters that pass: 14 (96 charts, no domain over 14, 15 percent) and 23 (nine charts in nine domains, by the evidence reader).

Chapters that draw no chart: 01 to 13, 15, 17, 18, 19, 21 and 26. Several hold other examples, such as chapter 21's atlas records (register D04 and D10, reform R-23, loop R18), chapter 13's evidence claims and the Illustrative mocks in chapters 02 and 20; the record states no count for non-chart examples, so I count none.


## Done

- 17:29 UTC, DR-191's short second pass: CB-M5 (Rule 16.10's sketch redrawn, its cell grown, no bold, its caption saying what the plate needs), CB2-S1 (the L8-off title frame beside today's) and CB2-S2 (B8's words for S10). Board: 307,910 bytes, 166 pictures, 167 files, 6,078,290 bytes.
- 17:20 UTC, the fix turn: the editor's 46 rows (28 replaced by CB-M3), CB-M1 to CB-M4, CB-S1 to CB-S7, B7's W5b and PR-S3's line in C1, and the editor's five new items (A34's alt, A01's line, A3's sentence, B8, B3) placed. A1's gallery now follows the items and the information; fitted views stop at 85 percent of the window; every original and proposal named in CB-S2 sits in one row that scrolls sideways; A43 draws at 96 dpi with its words in each alt. Board: 304,527 bytes, 165 pictures, 166 files, 6,062,841 bytes; 203,357 px tall at 1440 px, from 252,093.
- 16:44 UTC: first full draft built and checked: `work/boards/phase-4/board-2/20261204_Phase-4-Board-2.html` (268,799 bytes) and 151 lossless WebP pictures, 152 files, 5,634,503 bytes. Every item of section 3 in its group and order (A1 to A9, B1 to B10, C1), the reply line in board 1's form, the information section (handles, the relaunch checklist with the wordmark test, CD-S7 with Newsprint shares, the weight table, the specifications write), A1's every channel at true size with twins and size checks, the email's eight captures, the Must fix befores and afters, the rescore table and the README's contents. W1 to W8 placed, W5 as W5b; no slot open.
- Sketches (DR-367), all in scratch: the kit drew A23 at 1,344 by 256 px (21:4), A21's storyboard at scale 2.4 and its upright frame on the shared row, and L8's two places on A38's frames, each with 0 faults; the browser drew B2's keys, B4's BR-1, B5, B6's 1.4.2 row, B7's S17 title, B10's forced colors, A8's legend line and W1's 0:50 frame. The kit's runs of today's A23, A38 version A and version B matched the exports byte for byte.

## Requests

- None blocking. For the editor's read: every word on the board is in the script (`DECISIONS`, the section functions); the words I composed outside W1 to W8 are the decisions' "what" and "why" lines, the captions and the alts.

## Not fixed

| Code | Where | What is wrong | Suggested fix | Why not made |
|---|---|---|---|---|
| BB14c-1 | A4's phones | Instagram's viewer (status band, reply bar) is drawn at places I estimate | A screenshot from Dustin's account at relaunch (DR-366) | No measured layout on record |
| BB14c-3 | B4, AL13b-7 | The approved chapters' switch names have no sketch | The editor's words in the apply pass | Section 4 asks no sketch, and no names are written |
| BB14c-4 | The board's length | 203,357 px tall at 1440 px after CB-S1 and CB-S2 (A1's gallery last) | Closed details per channel, the creative director's next step | The brief asks every file at true size |

## Tested

- Second pass: the build's text check (0 dashes, filler, straight apostrophes, slots); the board in Chromium at four widths, light and dark (`check/run7`, 17:29:13 to 17:29:40 UTC): document width equals the window at all eight, 208 pictures, 0 broken, axe 0 violations.
- Fix turn: the build's text check (0 dashes, filler, straight apostrophes, slots; headings in order; ids unique); the board in Chromium at 1440, 1024, 390 and 360 px, light and dark (`check/run6`, 17:19:37 to 17:20:04 UTC): document width equals the window at all eight, 206 pictures, 0 broken, axe 0 violations; a script sweep of the page for "studio’s choice", "None" as a size, "png.,", "grey", "1The", "72 dpi", "Rule 20’s" and "(W5),": none left.
- The kit runs in scratch, each under the lock after its own gate call: l8 (0 faults), l8-moved (6 faults, the source line in the caption zone), s95 (today's two PNGs = A34's byte for byte; W5b PASS, 0 faults), A36 (0 faults), A01 (today faults once as PR-S9 records, staged PNG = export byte for byte; three-line 0 faults), the main sketch run again (version B = export byte for byte).
- L8's ink measured by script on the exports and sketches (pixels over 60 levels from Newsprint): today y 25 to 57 on both frames, the landscape sketch y 20 to 52.
- `python3 -I work/build/scripts/phase-4/board2_build.py` (its text check on every word, alt and aria-label outside code and pre blocks): 0 em or en dashes, 0 filler or corporate words, 0 straight apostrophes between letters, 0 slots open, headings in order, ids unique, every picture with alt text of 12 or more characters, every referenced picture written.
- The board in Chromium at 1440, 1024, 390 and 360 px, light and dark (`check/board_check.cjs` in my scratch, 16:43:34 to 16:44:05 UTC, after the gate's "OK to open one"): document width equals the window at all eight, 0 elements past the right edge outside the scrolling boxes and code blocks, 203 pictures and 0 broken, axe-core 0 violations at all eight.
- Review shots of the decisions, information, A3, A4, B1, B2, B3, B4, B7, A6, A8 and the rescore at 1440 px and some at 390 px, read by eye; fixes made (phones side by side, labels, B5's file name, text).
- `check-dimensions.py` run by the build: 194 of 194 manifest entries pass, one under the named waiver.
- The kit in scratch under the lock: four runs, each after its own gate call; `cmp` of today's A23, A38's versions A and B against the exports: identical.
- `git status` after each run: only my script, my notes and the board folder.

## Not tested

- Real screen readers, Safari, Firefox and real mail apps.
- The board with Google's fonts loaded from the network in the check runs (they may have drawn in a fallback face).
- Each sketch's effect on the guide check, and its contrast everywhere it would appear.
- Instagram's real viewer and reply bar.
