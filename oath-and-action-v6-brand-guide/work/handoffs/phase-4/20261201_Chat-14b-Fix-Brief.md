# Chat 14b fix brief: chapters 22 and 23

Written December 1, 2026 by the main session. Phase 4 is active (Gate 3, G3-01 to G3-09); Dustin approved this chat's plan on December 1 (DR-361 to DR-364). The fix pass starts on the register's rows already assigned to it while the review of chapters 22 and 23 runs; the review's findings reach you as an addendum (section 6) as each report lands. Every path is relative to the project folder `oath-and-action-v6-brand-guide/`. Write your calls as `- D4-xxx | decision | reason`; the clerk numbers them.

## 1. Read first, every owner

1. Your role file in `.claude/agents/`, `CLAUDE.md`, and chapter 02's writing rules, `work/handoffs/phase-2/20261106_Voice-Writing-Rules.md`.
2. Handoff V38, `work/handoffs/phase-4/20261201_Next-Session-Handoff_V38.md`, sections 1 to 3.
3. The decision log from "## Chat 13b, November 25 to 29, 2026 (Phase 4)" to the end of `work/ledger/20261020_Decision-Log.md` (line 8098 on). Never read the whole log; search it for older numbers.
4. The deferred fixes register's sections for chats 13b and 14, `work/ledger/20261116_Deferred-Fixes-Register.md` (line 946 on): every row named below in full.
5. Chat 14's notes for your files: Engineer Q's and Engineer V's (`work/handoffs/phase-4/20261201_Chat-14-Engineer-Q-Notes.md`, `-Engineer-V-Notes.md`), the design director's, the editor's and the accessibility lead's (AL-53 to AL-74), and the specs, `work/handoffs/phase-4/20261125_Chapter-22-23-Specs.md` (DD-1 to DD-3, DD-4a to DD-4f).
6. The review brief, `work/handoffs/phase-4/20261201_Chat-14b-Review-Brief.md`, sections 3 and 8 (what is settled; who owns what).
7. Your section below and section 5.

## 2. Settled and not to be changed

As the review brief's section 3 sets it. Chapters 22 and 23 are not yet approved, so their files may change; every change goes through its generator or renderer, never into an output file. Chapters 16, 20 and 21 are approved (DR-329): their plates, exports and chapter files do not move, except a plate record's write time and input hashes when a shared input stales it, proved by its exports byte for byte. A fix that belongs in an approved chapter goes under "Not fixed" for board 2. DR-350's two tall frames and DR-351's proposal stay as drawn.

## 3. Owners and their items

One writer per file. A need in another owner's file goes in your notes under "Requests" (file, key, what to do); the main session relays. The two chapter generators, `work/build/scripts/phase-4/phase4_ch22_build.py` and `phase4_ch23_build.py`, pass between the editor and the design director in turns; the main session says whose turn it is, and the one finishing writes "<file>: done, <next owner>'s now, HH:MM UTC" in its notes. The editor goes first in both.

### 3.1 Engineer (new run)
Files: `work/build/app-kit/` (renderers, specs, tools, plates, `check-dimensions.py`), the exports in `work/build/exports/phase-4/` and their manifest, `work/research/20261121_Platform-Specifications.json` and `.md` for the one write in item 9, and `guide_build.py`, `guide_check.js` or `app_plates.py` only if the smallest fix needs them.
1. **AL14-2:** the transcript writer in `video-frame.mjs` joins the cues into sentences, one paragraph a frame (title, host, chart, step) with its start time, the speaker named at the first paragraph and at each change of voice (AL-72). Every spoken word stays, in order.
2. **AL14-7:** the transcript's step line carries the way to take the step in words (Regulations.gov, docket USBC-2026-0760), with the editor's words.
3. **AL14-4 and AL14-5:** in `document.mjs`, a real space between the source line's sentence spans; each value label drawn once in the PDF (or its copy marked as an artifact); each capitalized head reaching the text in its own case (`ActualText`, or capitals drawn only where the PDF keeps the case), the apostrophe as U+2019. Then `tools/pdf_tags.py` on A43, and `pdftotext` to prove the text reads in order with no doubled values.
4. **BB14-1:** A43 page 1's alt keeps the ampersand (or "and", the editor's call) where the renderer builds it.
5. **BB14-2:** A40 `photo-2`'s record line drawn on the export's whole-pixel grid as the frame draws it; prove the export and the plate's frame alone agree, or explain the residue.
6. **AL14-9 and AL13b-9:** the exports manifest gives the three page PNGs (`20261201_YouTube-Channel-Page-1440x763.png`, `20261201_LinkedIn-Company-Page-1440x485.png`, `20261201_LinkedIn-Personal-Profile-1440x555.png`) their plate view's alt pair, A22's two new avatar files their `carried_by`, and A34's `square` entry the portrait's `alt` and `alt_short`.
7. **AL13b-5:** the working email's dark treatment (`renderers/email.mjs`): class `e-np` on the outer table and the body's background under the dark query, so a reading pane wider than 600 px shows no Newsprint gutters; rebuild A29's views and prove the light views unchanged.
8. **AL13b-7, chapters 22 and 23 only (D4 call with the plan):** where a plate holds more than one "Show the safe areas" switch, each switch names its picture (for example "Show the safe areas: the title frame, 1,080 by 1,920"). Make it in `kit-frame.mjs` or the chapters' own placement so the approved chapters' switches do not change; if it can be made only in `app_plates.py`, stop and say so.
9. **The one write of the specifications file, last before the final kit rebuild.** In one write of `20261121_Platform-Specifications.json` (and its `.md` in step): (a) FU2's four limits (a LinkedIn post 3,000 characters, a company page tagline 120, a YouTube channel description 1,000, a TikTok bio 80) and the rows the research lead held, from `work/handoffs/phase-4/20261201_Chat-14-Research-Lead-Notes.md` ("JSON rows held" and "Requests"); (b) chat 15a's print and slide rows from `work/research/20261201_Print-And-Slide-Specifications.json`, replacing the "studio choice, not found" rows for `print.letter`, `print.letterhead`, `print.poster`, `print.table_sign` and `slides.layout` where a source now governs and adding the rest, keeping the file's columns and status words (chat 15a's closing note, section 4, item 5). Write it by a script that refuses to write if any existing row it does not name would change; note the time of the write. Then the four limits join `LIMITS` in `phase4_ch23_build.py` through the editor's or the design director's turn (a Request). Every plate that hashes the file goes stale: run chapters 16, 20 and 21's run orders (each chapter in its own kit process, generator before and after) and prove their exports byte for byte; then chapters 22 and 23's.
10. **The review's addendum** (section 6) as it reaches you.
11. **Shared kit files** (`lib.mjs`, `oa-app.mjs`, `tools/app_plates.py`): an edit stales every placed plate, A04 to A43. Avoid it; if one is needed, say so first, then rerun every chapter's run order and prove the approved chapters' exports byte for byte.
After each batch: `python3 -I work/build/app-kit/check-dimensions.py` and `python3 -I work/build/app-kit/tools/export_checks.py` at 0 faults, then the strict build.

### 3.2 Design director (new run)
Files: `phase4_ch22_build.py` and `phase4_ch23_build.py` outside their word fields, in your turns, and the specs file.
1. **AL13b-4:** chapter 22's plates take DR-332's phone treatment as chapter 23's do (AL-71, D4-817, DD-4f): under 48em each wide frame that is a page gives way to a line that opens its export at true size, and a wide frame that is not a page carries a line to its PNG; a line under A29's frames opens `20261128_Email-Working-Issue.html` and its `.txt` at every width. The editor writes the lines' words; ask under "Words for".
2. **AL14-6:** a line under A38's plate at every width opens the video's transcript.
3. **BB13b-1, BB13b-2, BB13b-4:** the label over the welcome email's last words (A28's 375 and 600 px frames: place it clear, or end the frame above it, with the engineer if the label is drawn in `substack.mjs`); "Public Law 119-12" kept on one line in A35's `slide-5` and `x-4` (`white-space: nowrap` on the number; never U+2011, which the page's Inter lacks, D2-975), with the engineer; A22 `threads-sizes`' last label line off the frame's bottom edge.
4. **BB13b-3:** the hinge divider's B (`20261128_Email-Hinge-Divider-B-96x48.png` and its Charcoal twin) against the display master's overshoot (its viewBox starts at −1.34): rule whether the top loop and bowl are clipped, and ask the engineer for the fix if they are.
5. **The new hinge headlines' widths:** measure A33's `linkedin` card ("House campaigns & their money.") and A43's page 1 ("The top fifth & the bottom fifth.") against their boxes at export size, with DR-330's keyline; rule and record.
6. **AL13b-6:** confirm A30 `header`'s footprint label no longer covers the tagline (DQ-4), or rule the fix.
7. **The review's addendum** (section 6) for layout and craft.
Write "Turn N done, HH:MM UTC" with "Words for" listing every field the editor must write.

### 3.3 Editor (new run)
Files: the word fields of both generators in your turns; the kit's word keys and caption cues through "Words for" (file, key, words), which the engineer places.
1. **AL13b-2:** an `x_post` key in `PAGES['A35']`, 256 characters or fewer with the link on its own line, and a `check_limits()` row at X's 280.
2. **AL13b-8:** "the lockmark" in every card, slide and square alt: recast as "Signed Oath & Action at the lower right", or leave the sign-off out where the alt already names Oath & Action. A01's approved alt stays (chapter 16 is approved); list it for board 2.
3. **AL13b-10 and AL14-8:** align the words and the WCAG criteria in Rules 22.6, 22.8 and 22.9's rows and Rules 23.13 and 23.19's rows (each criterion a row names is stated in the rule's words, or leaves the row).
4. **AL14-3:** Rule 23.12 gains a spec row on flashes, such as "Flashes: none; no two cuts between a light and a dark full frame inside one second, the loop's seam included" (AL-62's limit).
5. **AL14-7 and BB14-1:** the transcript's step line with the docket and the address in words; A43 page 1's alt with its ampersand or "and".
6. **A35's `x-1` to `x-4` stand-in alt:** chapter 11's words ("steps 1, 4, 5 and 6 done; steps 2 and 3 never happened").
7. **The words every new line needs** (AL13b-4, AL14-6) under the design director's "Words for", and the four limits into `LIMITS` if the main session gives you that turn.
8. **The review's addendum** (section 6) for words.
Run each generator after your edit and prove with `git diff --stat` that only chapters 22 and 23 moved. Then write "<file>: done, design director's now, HH:MM UTC".

### 3.4 After the owners: chapter 19's map
The accessibility reader of the review, resumed, adds chapter 22 and 23's rows to `work/build/scripts/phase-2/stage_c_ch19_build.py` for AL14-3 (2.3.1 can read Met once Rule 23.12 states the limit), AL13b-10 and AL14-8, as chat 14 did (C-223).

## 4. Order

The editor's turn in both generators first (items 1 to 6, about 30 minutes), then the design director's layout turn, then the editor's short second turn for the new lines' words. The engineer works in the kit throughout; the specifications file's write (3.1, item 9) comes after every other kit edit and before the final rebuild of A22 to A43. The data lead runs only if a fix changes a chart's values, marks or source line.

## 5. Shared rules

- **Scratch:** `/tmp/claude-0/-home-user-Dustin-s-Command-Center/720e708c-26eb-5d5b-9f1c-9889b1d2f4f0/scratchpad/c14b/<your-role>/`, by absolute path; set `TMPDIR` there for tools that write temporary files.
- **Lock:** wrap every generator run, kit build and page build in `flock /tmp/claude-0/-home-user-Dustin-s-Command-Center/720e708c-26eb-5d5b-9f1c-9889b1d2f4f0/scratchpad/c14b/build.lock <command>`.
- **Strict build:** `python3 -I work/build/scripts/phase-2/guide_build.py --strict --out <your scratch>/guide.html`: exit 0, 0 warnings, 0 stale plates. The page of record before this pass: 14,666,602 bytes, 444 rules, 842 specimens; chapter 22 354,442 of 386,000, chapter 23 765,805 of 875,000. It builds in about 20 seconds.
- **Browsers:** 4 cores, 15 GB, and six reviewers share them. Run `bash /tmp/claude-0/-home-user-Dustin-s-Command-Center/720e708c-26eb-5d5b-9f1c-9889b1d2f4f0/scratchpad/c14b/browsers.sh` on its own call, never chained into another command, and open one only on its words "OK to open one" (it always exits 0; it says WAIT at two browsers, under 4 GB free or at load 4). One tab at a time; close it after each batch. A kit build without `--no-png` opens a browser. Never run `guide_check.js` on the full page; the main session runs it.
- **Generators:** chapter files, specimens, keys files and plates are generator output. Change the generator or its data, run it, and prove with `git diff --stat` that only the intended files moved.
- **Times** only from `date -u` read in the same command, in messages too. **Git:** never commit, push, stash or run `git checkout --`; the main session commits. Check `git status` for stray files you made. Python that reads supplied or downloaded files runs with `-I`. Never install a package without telling the main session first.
- **Bytes:** report each chapter's bytes before and after. Nothing is cut to meet a figure (DR-271).
- **Notes:** `work/handoffs/phase-4/20261202_Chat-14b-<Role>-Notes.md` (Engineer, Design-Director, Editor), with "Routine calls" (`- D4-xxx | decision | reason`), "Contracts" or "Words for" where you have them, "Done" (each item with what changed), "Requests", "Not fixed" (rows `| Code | Source | Where | What is wrong | Suggested fix | Why not made | Status |`), "Tested" and "Not tested". Every item assigned to you ends in "Done" or "Not fixed". Never describe a check you did not run. Write the notes early and add as you go; the container can restart, and the notes are what survives.
- **Hand back** a summary of no more than 15 lines.

## 6. The review's addendum

The main session appends each reader's Must and Should items here by code, with the owner, as each report lands. Read this section again whenever the main session tells you it grew.

### Addendum 1, 00:15 UTC December 2: words and readers (CE, DF, RP) and evidence and balance (ST, NB)

Read each item in full in its report: `work/handoffs/phase-4/20261202_Chat-14b-Review-Words-Readers.md` and `20261202_Chat-14b-Review-Evidence-Balance.md`. The sign-off of any word that states or frames a chart's figure (card headlines, post words, cues under S04, A40's photos) comes from the evidence reader, resumed, in place of a new data lead run; write each such change under "For sign-off" in your notes.

| Code | What | Owner |
|---|---|---|
| CE1 (Must) | Six card hinge headlines and A33 `linkedin`'s kicker break approved Rules 02.27, 01.19 and 01.21. For each card, either a hinge headline in Rule 02.27's form (its first half a rule a reader could look up) or a plain headline from the chart's finding with no B, as Rule 14.141's social data card does; the report's drafts are a start. Every alt, short alt, post and table that quotes a headline follows (BB14-1's alt included). | Editor (words); design director (widths: named place 2 moves with the words); engineer (rebuilds) |
| CE2 (Must) | Rule 23.4's rule sentence, Rule 22.7's title and Crops row, and Rule 23.20's table and model description against their own plates; read A40's words from the renderer's word record if that can be done simply. | Editor; engineer for a word record |
| CE3 and ST-3 (Must) | The video's script carries "Illustrative" in the captions extra's caption, under the transcript's title, in a `NOTE` block in each WebVTT file and in the manifest's note for all five caption and transcript files; the extra's caption says "each line 34 characters or fewer". | Editor (words); engineer (`video-frame.mjs`, manifest) |
| RP1 (Must) | The cues and the description say the step's survey is a different one ("The Bureau runs another survey, / the American Community Survey, …"); the transcript's step line gives the email address and the docket (with AL14-7); TikTok's photo 5 gains "a different Census Bureau survey". | Editor; engineer (A38, A40 rebuilt) |
| ST-1 (Must) | "274 laws in 2023 and 2024": name the Congress and its years without tying the laws to the calendar, on the card, its alts and its post (A32, A33). S17's approved title is for Dustin on board 2. | Editor; engineer (A32, A33 rebuilt) |
| ST-2 | Four platform facts print our numbers under a platform's name (YouTube's safe area, the end-screen zone, X's link card crop, Meta's ad zones used for organic posts). | Editor; engineer (A38, A39) |
| ST-4 to ST-8 | The business applications post names its release; chapter 22's FDA source line whole; Rule 22.10's quoted definition marked where it is cut; A40's photo 4 and description carry S20's note on the 2015 start (design director checks the fit at the 36 px floor); chapter 23's opening sentence on what is real. | Editor; design director (ST-7's fit); engineer (A40) |
| NB-1 | Chapter 22 counted alone breaks Rule 01.9's one-in-four limit: S20's finding joins a welcome email, as D4-573 planned, counting steps as examples as chat 13b did. No example is swapped to even a side. | Editor (words); design director (if a plate moves) |
| CE4 onward, DF and RP's other rows | The report's Should fix items, each with its owner as the report names it. | As named |

### Addendum 2, 00:17 UTC December 2: the creative director (CD-M1 to CD-M9, CD-S1 to CD-S12)

Read each in full in `work/handoffs/phase-4/20261202_Chat-14b-CD-Review.md` ("Required changes"). 3 of 14 items pass today; every Must here lifts an item under 4. Where a CD item and an earlier item name one fault (CD-M1 and BB13b-1; CD-M5 and BB13b-2; CD-M6 and BB14-2; CD-M7 and CE2's Rule 23.20; CD-S2 and CE2's Rule 22.7), fix it once and name both codes. The evidence reader, resumed, signs off CD-M6 and CD-M8's chart drawings.

| Code | What | Owner |
|---|---|---|
| CD-M1, CD-M2, CD-M3 | Three correct plates show the fault their rule teaches: the standard-ground label over the email's words (`substack.mjs`, `est_tag`); `s-22-7-correct`'s landscape crop cut (`sb-sizes` at 640 px); `s-22-10-correct`'s crop through the hinge divider's B (`email.mjs`, `settle()`) | Engineer |
| CD-M4 | `s-22-files` one row a file; chapter 23's avatars move to `s-23-files` (with CD-S11) | Design director (engineer if the manifest's `carried_by` causes it) |
| CD-M5 | "119-12" kept together by a no-wrap span on A35 `x-4` and slide 5, lines rebalanced (D4-650) | Editor (words); engineer (A35) |
| CD-M6 | A40 photo 2's record line below the chart's whole box, 14 px or more from the sign-off | Engineer |
| CD-M7 | Photo 1's kicker settled once; `s-23-20`'s rows and the description built from the renderer's word list in order, record lines included | Editor, then design director; engineer for the word list |
| CD-M8 | `s-22-6-failure`, `s-23-9-failure`, `s-23-19-failure`, `s-23-13-failure` drawn from the chart kit's own drawings (S28 at the 728 px column, S95, S20 at 722 px, S04 without its source line), each with its one fault; the kit is called, never edited | Design director |
| CD-M9 | Under 48em the carousel's slides one a line, as D4-816 does for the upright frames | Design director |
| CD-S1 | Measure notes out of drawn pages into their legends (`s-22-opener`, `s-22-1`, `s-22-3`, `s-22-4`, `s-23-15`, `s-23-21`) | Engineer; editor for words |
| CD-S2 | Rule 22.7's title (with CE2) | Editor |
| CD-S3 | One opening sentence for chapter 22; the opener as the post at 390 px beside the email at 375 px | Editor; design director |
| CD-S4 | Docket numbers in no-wrap spans in the working email | Engineer |
| CD-S5 | Carousel slides 2 to 5 and TikTok photos 3 and 4 set each step in the title style; photos 3 and 4 gain a short head | Design director; editor |
| CD-S6 | "Step 4 · February 13, 2025" on the slide | Editor |
| CD-S7 | One upright band across the stills and A38's frames | Design director |
| CD-S8 | `s-23-2-failure` and `s-23-8-failure` redrawn from their correct cards with one fault; the circle drawn on `s-23-1-failure` | Design director |
| CD-S9 | Avatar labels off their frames' bottom rules in `s-23-1-correct` (with BB13b-4) | Engineer |
| CD-S10 | `s-23-10`'s caption says the scale it shows | Editor |
| CD-S11 | Version B's frame marked as waiting on Dustin; Inter's contextual alternates off on file names ("1080x1350" drew as "1080×1350") | Design director; engineer |
| CD-S12 | `twin_lines` draws both inks whatever the stage | Engineer |

### Addendum 3, 00:18 UTC December 2: craft and brand (CR, BR)

Read each in full in `work/handoffs/phase-4/20261202_Chat-14b-Review-Craft-Brand.md`. Shared faults, fixed once under both codes: CR-1 with CD-M2; CR-3 with BB13b-1 and CD-M1; CR-4 with BB13b-2 and CD-M5; CR-6 with BB14-2 and CD-M6; CR-7 with CD-S5; CR-8 with BB13b-4 and CD-S9; CR-9 with CD-S12.

| Code | What | Owner |
|---|---|---|
| BR-1 (Must) | The sign-off lockmark loses its links wherever a card draws below true size at 1x: `shape-rendering="crispEdges"` on the 48 px master (`social-post.mjs` line 27; `share-image.mjs` lines 38 and 86). Keep it only where the mark draws at 96 px on whole pixels (the exports, which must not move); drop it in scaled views, or draw a scaled view from the exported PNG. The fix reaches chapters 22 and 23's views only: approved chapters 16 and 20 use these renderers, so any change to their plates goes under "Not fixed" for board 2 by name (D4-734) | Engineer |
| CR-2 (Must) | A38's numbered keys sit under the player's-controls hatch or the watermark box on the four landscape plates and their safe-areas exports: place each key clear of every layer | Engineer (`video-frame.mjs`, A38 only; A21 unchanged) |
| CR-5 | The landscape title frame's lines touch ("age" over "reported"): open A38's title leading | Engineer (A38's style only) |
| CR-9 | Kit frames take their inks from the stage around them: on a Charcoal stage S95's card loses its dark ink and the host frames their keyline; each chapter 22 and 23 frame carries its own inks | Engineer (`kit-frame.mjs`) |
| CR-10 | TikTok photo 1 sets a 27-word sentence in the display face: a short headline with the figure, the rest in the 36 px reading style | Editor; design director |
| CR-11 | A43's PDF embeds Inter as Type 3 glyphs: embed it as a CID TrueType font as Inter Tight already is, if `document.mjs` can without a new install; otherwise "Not fixed" with chat 15's PDF work (15a-MS-2) | Engineer |
| CR-12 | One overlay line, two meanings: A27's dashed crop edge and solid safe square against A38's dash-dot safe area, dashed caption zone and solid watermark box. Rule one vocabulary for chapters 22 and 23's overlays and apply it | Design director (ruling); engineer |
| BB13b-3 | The reader recommends closing it: the flat top and foot are drawn into the 24 px master itself. Confirm and close | Design director |

### Addendum 4, 00:28 UTC December 2: accessibility (AX)

Read each in full in `work/handoffs/phase-4/20261202_Chat-14b-Review-Accessibility.md`. AX-2 (Rule 23.21's two identical link texts) was fixed in the design director's turn 1; the reader confirms it in the second pass.

| Code | What | Owner |
|---|---|---|
| AX-1 (Must) | 19 frames label a size "our estimate, not measured" on the picture while the alt states it as a measure: each alt carries the same label | Editor |
| AX-3, AX-4 | 54 of 96 frames' alts and chat 13b's 11 failure pictures leave out words they show (AL-63): every word a frame shows in its alt | Editor; engineer for A40's alt join (AX-6) |
| AX-5 | Chapter 23's X, Threads and Instagram plates and the LinkedIn link frames shrink on a phone with no line to their files (DR-332, with AL13b-4) | Design director; editor |
| AX-6 | A40's alts run the photo's words together (with ED14b-1's periods) | Engineer |
| AX-7 | The transcript's "On screen" lines sit after the words, not at their times | Engineer; editor |
| AX-8 | The PDF's last page breaks the locked tagline and the address across lines | Engineer |
| AX-9 | Rule 22.1's failure picture is `aria-hidden` but not `inert` | Design director |
| AX-10 | Exports with no alt field carry no `carried_by` (with AL14-9) | Engineer |
| AX-11 | A38's landscape end frame numbers its legend 1, 2, 3, 5 (with CR-2) | Engineer; editor |
| AX-12 | A29's content line runs through the first letter of every line | Engineer |
| PDF tool | `tools/pdf_tags.py` rewrites the PDF it reads; a report run must leave the file byte for byte | Engineer |

### Addendum 5, 00:32 UTC December 2: production (PR), and a second engineer

Read each in full in `work/handoffs/phase-4/20261202_Chat-14b-Review-Production.md`. A second engineer, **Engineer T**, joins for the kit's tools and its README, so the first engineer (Engineer R from here, for renderers) keeps the renderers. One writer per file:

- **Engineer T owns:** `work/build/app-kit/README.md` (new), `oa-app.mjs`, `lib.mjs`, `check-dimensions.py`, `tools/export_checks.py`, `tools/pdf_tags.py`, and `work/build/scripts/phase-2/guide_check.js` for PR-S2. Its edits to the two shared files (`oa-app.mjs`, `lib.mjs`) are made and tested in a scratch copy of the kit and land in the repository in one write, at the main session's word, before Engineer R's final rebuild; every chapter's run order then runs once, the approved chapters' exports proved byte for byte. The `pdf_tags.py` item of Addendum 4 moves to Engineer T.
- **Engineer R keeps:** every renderer (`kit-frame.mjs`, `social.mjs`, `social-post.mjs`, `share-image.mjs`, `substack.mjs`, `email.mjs`, `video-frame.mjs`, `document.mjs`), the specs, the plates, the exports and their manifest, and the specifications JSON's one write.

| Code | What | Owner |
|---|---|---|
| PR-M1 (Must) | The production test fails for the carousel, the Substack still and the video frames. (1) A README for the kit, written as the chart kit's is, one recipe a kind of application (the one-figure card, a chart still at a column's width and an export width, a photo carousel, video frames with their caption files and transcript, a tagged document), each naming its content file's keys, the free ids, the platform rows and both checks; (2) content-file types that carry their own words, chart, step and file names for the carousel, the still and the video, the guide's own applications keeping their generator words; (3) one builders line in each of Rules 22.6, 23.2, 23.13, 23.19 and 23.22 naming the command and the README. Part (2) lands where it is simple and safe; what does not land goes under "Not fixed" with its reason | (1) Engineer T; (2) Engineer R; (3) editor |
| PR-M2 (Must) | A faulted kit build still writes its exports and manifest, and frames drawn from another application's words pass: write exports to a temporary folder and move them with their manifest entries only at 0 faults; fail a view whose words were recorded for another id or chart | Engineer T (`oa-app.mjs`); Engineer R for the renderer's words check |
| PR-S1 | A plate's record of its inputs depends on which plates ran first in the process (`lib.mjs`, `track()`) | Engineer T |
| PR-S2 | Four of the guide check's six narrowed tests trust a mark without checking where it sits; add the check and a plant each | Engineer T |
| PR-S3, PR-S10 | `check-dimensions.py` passes an export the contract fails and hides which rows are our estimate; `export_checks.py` reads 93 of 117 entries | Engineer T |
| PR-S4, PR-S7 | `pdf_tags.py` rewrites the PDF it reports on and accepts any title; the PDF's dates change every build (fix the dates in the build, `document.mjs` or the tool, whichever writes them) | Engineer T; Engineer R if the dates belong in `document.mjs` |
| PR-S5 | About 60,000 bytes in chapters 22 and 23 reach no reader (`document.mjs` `place_kit_css`, `email.mjs`): remove what no reader meets, proved on the page | Engineer R |
| PR-S6 | The PDF's bookmarks lose the ampersand and two spaces | Engineer R |
| PR-S8 | Two board-only pictures sit in the exports folder outside its manifest: move them beside DR-351's proposal in `work/boards/phase-4/chat-14/dr-351-proposal/` | Engineer R |
| PR-S9 | The generic card does not check Rule 23.2's short source line | Engineer R (`social-post.mjs`); Engineer T (`export_checks.py`) |
