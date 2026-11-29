# Chat 13b, board builder's notes

Board builder, chat 13b, November 28, 2026, started 23:32 UTC (read with `date -u`). Work: the progress board that asks nothing (DR-303's and DR-322's form), `work/build/scripts/phase-4/chat_13b_progress_build.py`, which writes `work/boards/phase-4/chat-13b/20261128_Chat-13b-Progress.html` and its `img/` folder, then its private publication. Scratch: `/tmp/claude-0/-home-user-Dustin-s-Command-Center/8ef25629-e16e-52f8-8c11-3387b872b013/scratchpad/c13b/board-builder/`.

## Where I am

00:23 UTC, November 29. Done. The board is published privately at https://claude.ai/artifact/4GJYSGSsV64ZpKyfJ92FDF (version 1, version id 1795911774-35bf, 00:22 UTC), from `work/boards/phase-4/chat-13b/20261128_Chat-13b-Progress.html` (130,750 bytes) with its 134 pictures in `img/` (6,123,990 bytes with the page). It is private: whoever should see it needs it shared from the page's Share menu.

### How to rebuild it

```
S=/tmp/claude-0/-home-user-Dustin-s-Command-Center/8ef25629-e16e-52f8-8c11-3387b872b013/scratchpad/c13b
flock $S/build.lock python3 -I work/build/scripts/phase-2/guide_build.py --strict --out $S/board-builder/guide.html
mkdir -p $S/board-builder/review/chapters && cp work/build/guide/chapters/{14-data-visualization,22-newsletter-and-email,23-social-and-video}.json $S/board-builder/review/chapters/
flock $S/build.lock python3 -I work/build/scripts/phase-2/guide_build.py --chapters $S/board-builder/review/chapters --out $S/board-builder/review/review.html
bash $S/browsers.sh    # its own command; go on only on "OK to open one"
python3 -I work/build/scripts/phase-4/chat_13b_progress_build.py --capture        # [--only kl,kl347,e11b,texts,same,r207,frames,cover]
flock $S/build.lock python3 -I work/build/scripts/phase-2/guide_build.py --strict --out $S/board-builder/build2/guide.html   # the report section 2 reads
python3 -I work/build/scripts/phase-4/chat_13b_progress_build.py                  # [--report JSON] [--after-report JSON]
```
The build exits 1, and names each fault, on an em or en dash, a filler or corporate word, a gendered pronoun, a straight apostrophe, an unfilled placeholder, an image without real alt text, a missing picture, or a code (DR, D4, AL, register codes, application and chart ids) whose words do not sit beside its first use.

## Routine calls

- D4-xxx | The "after" page is the board builder's strict build of the tree at commit e747df7b plus the working tree as it stood at 23:35:15 UTC (exit 0, 0 warnings, 14,237,313 bytes); the board reads every byte figure from its report | The brief: "after" from your own strict build of today's tree; section 2 never typed by hand
- D4-xxx | A01 is no plate on the page, so its before is the export as committed with version 16 (`git show 954ffe0a:./work/build/exports/phase-4/20261121_Studio-Sample-Instagram-Portrait-1080x1350.png`, read only), and its after today's file | The brief's "before from the committed version 16 page" cannot hold an export the page never placed
- D4-xxx | Before and after plates are captured with the plate lifted out of the flow to the viewport's top left (`position: fixed`, its own width, the page scrolled to the top), keeping its place in the document; where a plate sits in a size container (`.plate-scroll`, `container-type: inline-size`), the container is lifted instead | The two pages place a plate at different fractions of a pixel, and a page a million pixels tall paints far-down plates with small offsets; in place, chapter 15's unchanged plates showed tens of thousands of edge pixels differing. Lifted, all fifteen unchanged plates match pixel for pixel and the keyline counts match Engineer A's and Engineer A2's own (2,206 on Rule 01.19 exactly)
- D4-xxx | The review page for chapters 22 and 23 is built with `--chapters` over chapters 14, 22 and 23, and its Google Fonts link is replaced in a scratch copy with the strict page's embedded faces before capture | A `--chapters` build links Google Fonts (`Fonts(enabled=not args.chapters)`); the guide's own faces keep the frames' type as the page draws it, checked in the browser (`document.fonts.check` true for Inter and Inter Tight)
- D4-xxx | Each frame of chapters 22 and 23 is drawn alone from the kit's plate JSON (`a22.json` to `a37.json`), at its true size in a holder over the review page, after the page's placed frames are removed so no id repeats | Six views the generators do not place (A28 `free-375`, `imported-600`; A29 `600-dark`, `375-images-off`; A35 `x-1` to `x-4`; A37 `threads-card`) need a safe-area view or a true-size frame; the plate JSON is what the guide hook places
- D4-xxx | An export's safe-area view is captured at device scale 1, on the export's own pixel grid, and laid over the export behind the kit's switch, "Show the safe areas"; a frame with no export is captured at device scale 2 and shown at its CSS size | The switch shows each export once with its overlay in place, as the guide's plates do, at half the board's length; the two line up pixel for pixel (Tested)
- D4-xxx | Exports show at their own pixels (1 px of file to 1 CSS px), but the chart stills and the email's identity images, made at twice their drawn size, show at half, their size in the column | "True size" as chapter 20 uses it; the stills are drawn at 728 and 552 px in a post and an email
- D4-xxx | Slides 2 to 6 and X's squares 2 to 4 sit in closed `details` under slide 1 and square 1 | Every picture stays on the board at true size, and the board stays scannable; the pictures load only when opened
- D4-xxx | Codes print only beside their words, and the board's check fails a code whose words are not within its first use's sentence | The brief: no decision code a reader cannot look up without its words (H11)

- D4-xxx | Section 2 reads a second strict build (00:10:49 to 00:11:10 UTC, November 29; 14,237,935 bytes), made after accessibility lead 2's chapter 19 map and the main session's Rule 22.1 fix landed; the "after" pictures stay from the 23:35 build | Split chapter by chapter (each `section.chapter` hashed, build dates set aside), the two builds differ only in chapters 19 and 22 and the build date, and no picture on the board comes from either chapter; section 2 then reads the latest tree
- D4-xxx | Accessibility lead 2's checks, landed at 00:04 UTC, print in section 5 in plain words (`A11Y` in the script) in place of the slot the brief allowed | The brief: include them if they have landed by the time the board is written
- D4-xxx | The page carries no doctype, `html`, `head` or `body` of its own, opens with its `<title>`, and keeps its side gutter in `max(16px, env(safe-area-inset-*))` with `claude:viewport-fit-sides` | The Artifact quickstart's page contract: the publish wraps the file in its own skeleton (D4-501's whole document was for chat 12b's board under the earlier contract)
- D4-xxx | On a phone the weight tables stack, each cell labeled, and each figure is at least 240 px wide so a 24 px picture's caption has room | At 390 px two tables and two caption chips pushed the page to 447 and 403 px wide; after the change, 390 of 390

## Done

- **The script**, `work/build/scripts/phase-4/chat_13b_progress_build.py` (created): `--capture` writes and runs one Playwright script after the gate (before and after plates from version 16 and today's strict build; the 8x zoom; the masthead's two tests; the text rows; Rule 20.7 at 390 px; the fifteen no-move plates; every view of A22 to A37 drawn alone from its plate, off and with its safe areas); the default form writes the board from the captures, the exports, the plates and the two build reports, and runs the text checks.
- **The board**, `work/boards/phase-4/chat-13b/20261128_Chat-13b-Progress.html` and `img/` (134 lossless WebP), title "Chat 13b Progress", six sections in the brief's order:
  1. Board 1's answers: a row for each of DR-329 to DR-340 and DR-347 with what it set, what changed and where; true-size before and after for Rule 04.3's B (and the 26 px B at eight times), the link card, A01's headline band, Rule 01.19's correct plate and chapter 04's opener (two of DR-347's twelve), chapter 18's masthead (E11b-1's bar with "false" written, E11b-2's open menu, gap 0 px before and 4 px after, measured), S66's source line, Rule 15.16's text, Rules 01.16 and 13.2's rows, and Rule 20.7's plate at 390 px (the 1440 px frame first before, the phone frames first after); then "Where no pixel moved", a table of the fifteen plates compared (chapter 15's seven drawings, eight C1 plates), all 0, beside Engineer M's 2,368 of 2,368.
  2. The page's weight, every figure from the build reports: version 16's 14,444,549 bytes, today's 14,237,935 (−206,614), C1's 971,704 by step (3a 828,750; 3b 40,600; 3c 63,606; 3d 38,748), chapters 16, 20, 21, 22 and 23 against their allocations with version 16's bytes beside, the projection (15,754,381) and the forecast (low 15,341,384, middle 15,727,025, high 17,275,085).
  3. Chapter 22: A22 to A29 from the exports dated 20261128, each export with its safe-area view behind the kit's switch, the platform frames at true size, A24's guide plate, S28's still at 728 px, and the email at 600 and 375 px, light, dark and images off, with its first screen, end, plain-text part and seven images.
  4. Chapter 23: A30 to A37 the same way; slides 2 to 6 and squares 2 to 4 in closed `details`.
  5. Checked and not checked, from every owner's "Tested" and "Not tested", accessibility lead 2's checks, the board builder's own, and four things found while looking (below).
  6. Coming to Phase 4 board 2: RL13b2-4, ED2-NF4, DD2-NF1, DD2-NF4 and DL13b-NF1, each with its words, asking nothing.
- **Published** privately (above), with `root` the board's folder and every `img/` picture as a file, icon "chart", after the Artifact quickstart (`intent: "other"`, `design_systems: false`).

## Found while building, for the main session (not fixed: other owners' files)

| Code | Source | Where | What is wrong | Suggested fix | Why not made | Status |
|---|---|---|---|---|---|---|
| BB13b-1 | Board builder | A28 `free-375`, `imported-375` (placed in the guide), `imported-600` (`renderers/substack.mjs`) | The label "Substack's standard ground" prints over the welcome email's last words at the frame's foot | Place the label clear of the email's words, or end the frame above it | Engineer S's renderer | Open |
| BB13b-2 | Board builder | A35 `slide-5` and `x-4` (exports and frames) | "Public Law 119-12" breaks after its hyphen ("119-" over "12.") | A no-break hyphen (U+2011) or `white-space: nowrap` on the law number | The editor's words and Engineer S's renderer | Open |
| BB13b-3 | Board builder | `20261128_Email-Hinge-Divider-B-96x48.png` and its Charcoal twin | Seen at eight times, the ampersand fills the file's full height, and its top loop and lower bowl look cut flat at the top and bottom edges | Check the drawing's viewBox against the display master's overshoot (its viewBox starts at −1.34) | Engineer S's renderer; not proved, so a check | Open, to check |
| BB13b-4 | Board builder | A22 `threads-sizes` | The last line of each label ("2026") sits on the frame's bottom edge, with no margin under it | A taller view, or shorter label words | Engineer S's renderer and the editor's words | Open, low |

## Tested

- Two strict builds of today's tree, each under the build lock: 23:35:15 to 23:35:38 UTC (exit 0, 0 warnings, 14,237,313 bytes, 24 chapters, 430 rules, 812 specimens), the "after" page; 00:10:49 to 00:11:10 UTC November 29 (exit 0, 0 warnings, 14,237,935 bytes), the report section 2 reads. Compared chapter by chapter by SHA-256 of each `section.chapter`: they differ in chapters 19 and 22 and in the build date (cover and colophon), nothing else.
- The review page, `--chapters` over 14, 22 and 23 (23:38:51 to 23:38:59 UTC; 4,080,261 bytes; warnings only for cross-references to absent chapters, as expected), with the strict page's embedded faces in its scratch copy; in the browser `document.fonts.check` true for Inter and Inter Tight at both device scales.
- Captures, one browser and one tab at a time, each run after the gate read "OK to open one" in the same command: 23:48:10 to 23:52:56 UTC (all), 23:54:58 to 23:57:43, 23:58:42 to 00:01:21 and 00:03:03 to 00:05:36 UTC (the plates again, as the method improved), 00:09:16 to 00:10:17, 00:15:19 to 00:16:19 and 00:16:44 to about 00:17:45 UTC (the text rows). No capture missing.
- The fifteen no-move plates, version 16 against today, each lifted to the same whole pixel: 15 of 15 identical (0 pixels differ). In place, before the method was right, the same plates differed at edges by sub-pixel offsets; the probe that found the cause (the plate's `.plate-scroll` is a size container, so a fixed box is placed against it) ran 00:02:22 UTC after the gate read "OK to open one".
- Before and after where pixels moved, by script: Rule 04.3's plate 3,594 device pixels differ (Engineer A: 3,614 at 2x), the link card 2,907 (Engineer A: 2,927), Rule 01.19's correct plate 2,206 (Engineer A2: 2,206), chapter 04's opener 1,531 (Engineer A2: 1,550), A01 959, all inside B's box (x 64 to 139, y 258 to 340; Engineer A: 959); the masthead's bar: Explainers 700 and the other three parts 600 after, all four 700 before; the open menu's gap 0 px before and 4 px after (Engineer A: the same).
- Each export beside its frame drawn alone with the safe areas off: 15 of 26 identical pixel for pixel; five more (the tile, the banner, the share image, S95's two crops) differ in 744 pixels or fewer; the email's six differ at the edges of words by a mean of 1.9 levels in 255 at most.
- Every one of the 134 pictures looked at before it was placed, in contact sheets of four at reduced size in page order, the keyline pairs and the zoom at full size, and the recaptured text rows and A01 crops again after recapture.
- The board's text checked by script on every build: no em or en dash, no filler intensifier or corporate verb, no gendered pronoun, no straight apostrophe, no unfilled placeholder, every image with real alt text, every picture present, every code beside its words at first use. The whole text read once more as a dump (5,655 words) against chapter 02's rules; dates in words.
- The page in one Chromium, one context at a time, on a scratch copy wrapped like the publish skeleton (doctype, charset, viewport with `viewport-fit=cover`): at 1440 px light, 390 px light and 390 px dark (00:21:47 to 00:21:59 UTC), every `details` open, every switch on and every picture loaded: no sideways scroll (1440 of 1440; 390 of 390), 132 images in the document, 0 broken, 0 failed requests, every safe-area view exactly over its export (35 switches, 0 px off), the faces loaded; at 1440 px five pictures wider than the 1,408 px column shrink to it (the wordmark, three 1440 px frames and X's header), as the section intro says. Looked at the first screen at 1440 light, 390 light and 390 dark.
- `git status`: my files are the script, the board's folder and these notes; `20261129_Next-Session-Handoff_V37.md` is the main session's.

## Not tested

- The published page itself after publication: the checks above ran on the local file in a stand-in skeleton, not on claude.ai's wrapper.
- Safari, Firefox and a real phone; a screen reader on the board; the board in Windows forced colors.
- The board at 360 or 320 px, and at 1024 px.
- Every picture at full size one by one: most were looked at in contact sheets at reduced size.
- The divider PNG's clipping (BB13b-3) against the master's geometry: seen at eight times only.
- The guide check: the main session runs it.

## Slip

- 00:18:13 UTC: the first page check started while the gate read "WAIT: 2 browser(s) open", because the gate and the check ran in one command and I read the gate's words only afterwards (it ran 8 seconds, one browser, one tab). From then on the gate ran in its own command first, and every later run waited for "OK to open one".
