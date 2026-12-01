# Chat 14, board builder's notes

Board builder, chat 14, December 1, 2026, from about 22:00 UTC (read with `date -u`). Work: the progress board that asks nothing, on chat 13b's pattern: `work/build/scripts/phase-4/chat_14_progress_build.py`, which writes `work/boards/phase-4/chat-14/20261201_Chat-14-Progress.html` and its `img/` folder (lossless WebP). Scratch: `/tmp/claude-0/-home-user-Dustin-s-Command-Center/3e13566b-d36f-51c2-b4d8-79d03d8d1293/scratchpad/c14/board-builder/`.

## Where I am

22:41 UTC. Phase 2 done on the main session's word (22:27 UTC: the tree is final, commit df810e48 and later carry no page change). The board is written: `work/boards/phase-4/chat-14/20261201_Chat-14-Progress.html` (213,550 bytes) and `img/` (86 lossless WebP, 2,651,386 bytes; 2,864,936 bytes with the page). Publication is the main session's.

Phase 1, 22:31 UTC: the script is written and ran once against the current tree into scratch (`board-builder/board/`), as a draft, since the tree is mid-edit (the strict build warns 54 times, all stale plates, PR-S5). Nothing is written into `work/boards/phase-4/chat-14/` yet. Phase 2 waits for the main session's word: rebuild the strict page and the review page from the final tree, recapture, and run the script once into the repository path without `--draft`.

### How to rebuild it (Phase 2)

```
S=/tmp/claude-0/-home-user-Dustin-s-Command-Center/3e13566b-d36f-51c2-b4d8-79d03d8d1293/scratchpad/c14; B=$S/board-builder
TMPDIR=$B/tmp flock $S/build.lock python3 -I work/build/scripts/phase-2/guide_build.py --strict --out $B/now/guide.html
cp work/build/guide/chapters/{14-data-visualization,22-newsletter-and-email,23-social-and-video}.json $B/review/chapters/
TMPDIR=$B/tmp flock $S/build.lock python3 -I work/build/scripts/phase-2/guide_build.py --chapters $B/review/chapters --out $B/review/review.html
bash $S/browsers.sh        # its own command; go on only on "OK to open one"
python3 -I work/build/scripts/phase-4/chat_14_progress_build.py --capture
python3 -I work/build/scripts/phase-4/chat_14_progress_build.py            # into work/boards/phase-4/chat-14/
bash $S/browsers.sh        # again, its own command
python3 -I work/build/scripts/phase-4/chat_14_progress_build.py --verify
```
The before page (`$B/before/guide.html`, a strict build of commit 3512bba2 exported with `git archive` into `$B/before-tree/`, `work/extract` linked in) stays as built. The default form writes only the page and `img/` in the chat-14 folder and removes only its own `img/`.

## Routine calls

- D4-xxx | The "before" page is my strict build of commit 3512bba2 (chat 13b's close), exported into scratch with `git archive`, never a worktree or checkout: exit 0, 0 warnings, 14,237,932 bytes, the same as D4-732's page of record | The brief offers a build of 3512bba2 in scratch; an archive touches no git state
- D4-xxx | QC13b-1's pictures are Rule 22.7's first row at 390 px (the 5.35 px labels the check named) and Rule 23.9's first row at 1440 px (6.51 px labels), each with its switch on, before and after; QC13b-2's are Rule 23.4's avatar row and chapter 23's opening paragraph; QC13b-3 to QC13b-5 are shown as markup-only fixes compared pixel for pixel (Rule 23.2's failure plate; A30's header in Rule 23.4's plate, switch off) | The pictures show what a reader sees change; the other fixes are proved by a zero-pixel comparison instead
- D4-xxx | An export's safe areas are captured alone on a transparent ground, at device scale 1 on the export's own grid, and laid over the export itself; A38 uses the kit's own `-Safe-Areas-` twins | The switch then draws the overlay over the real file, and A43's PDF render has no Chromium twin to swap with
- D4-xxx | Each switch shows the plate's legend (DQ-4's numerals named in live text) with the overlay, and the overlay picture's alt carries the legend's words | As the guide's plates now do
- D4-xxx | A43's pages are the PDF itself rendered by `pdftoppm` at 96 dpi (1,080 by 1,350 px), read only | "A43's PDF pages as pictures"; the frames are the kit's drawing, the PDF is the file a reader downloads
- D4-xxx | The 3,840 px thumbnail shows at half, the 2,160 by 3,840 px Shorts cover at a quarter, and runs of upright frames, photos and pages show as a strip at a quarter or a fifth with each at true size below or in a closed list | True size as chat 13b used it, with the board kept scannable; each picture links to its file
- D4-xxx | The board embeds the guide's own Inter and Inter Tight (latin faces) read from the strict page, and links no stylesheet | The page contract: fonts as data URIs
- D4-xxx | `--draft` lets a report with warnings through and prints a draft banner; Phase 2 runs without it | Phase 1 runs on a tree mid-edit; the final board reads only a strict build that passed
- D4-xxx | For section 4's claim that no pixel moved in chapters 16 and 20, every plate of both chapters (52) is captured from chat 13b's page and today's at 1440 and 390 px, device scale 1, each lifted to the same whole pixel, and compared by script; the board prints the result as computed | The main session's word: say it "if your comparison shows that"
- D4-xxx | Section 4 explains each other Phase 4 chapter's change only when the reports prove it: chapter 16's +3,255 bytes equal the video-frame style's growth (1,571 to 4,826 bytes); chapter 20's +102 bytes equal one shared plate style's scope list gaining `s-23-18-correct`, `s-23-22-correct` and `s-23-24-correct` | Never describe a cause not proved

## Done (Phase 1)

- The script, `work/build/scripts/phase-4/chat_14_progress_build.py` (created): `--capture` (before and after pairs, the no-move plates, every frame of A22, A33, A36, A37, A39, A40, A41 and A43 drawn alone, overlays alone), the default form (the board and its checks), `--verify` (the page wrapped as the publish does, at 1440 light, 390 light and 390 dark).
- One run into scratch: `board-builder/board/20261201_Chat-14-Progress.html` (213,203 bytes) and 86 pictures (2,864,589 bytes in all), title "Chat 14 Progress", four sections: the closing check's failures fixed; chapter 23's new channels at true size; shown again on board 2 (DR-350, DR-351), for information; the page's weight.

## Done (Phase 2)

- Strict build of the final tree to scratch, under the lock, 22:32:35 to 22:32:54 UTC: exit 0, 0 warnings, 14,666,710 bytes, 444 rules, 842 specimens (the main session's build of df810e48 gave the same bytes). Review page rebuilt under the lock, 22:32:54 to 22:33:01 UTC, exit 0.
- The script gained the chapters 16 and 20 comparison (`stages_1620`, `samePass`, `compare_1620`) and section 4's sentences on build attributions: chapter 16's +3,255 bytes are the video-frame style, which A38's rules joined and which weighs in chapter 16, the first chapter to draw it; chapter 20's +102 bytes are a shared plate style's scope list, which now names `s-23-18-correct`, `s-23-22-correct` and `s-23-24-correct`. Chapter 16's section on the page is byte for byte the same as at 3512bba2, and chapter 20's differs only in that list. The 104 captures (52 plates at two widths) match pixel for pixel, so the board says no pixel in either approved chapter moved.
- Captures after the gate's "OK to open one" in its own call (22:33:50): 22:33:54 to 22:39:55 UTC, 270 pictures, none missing.
- The board written into `work/boards/phase-4/chat-14/` without `--draft`, 22:40:02 to 22:40:13 UTC: no draft banner; every text check passes.
- The page checked after the gate (22:40:38), 22:40:43 to 22:40:49 UTC, on the repository copy wrapped as the publish does: at 1440 light, 390 light and 390 dark, no sideways scroll, 105 images, 0 broken, 0 failed requests, 31 safe-area views 0 px off, 31 legends shown, faces loaded. Looked at the first screen and section tops.
- **BB14-2 holds on the final tree:** A40 photo 2's export still differs from its frame drawn alone in 14,773 pixels in the same band (x 120 to 683, y 1,091 to 1,179), a mean of 0.66 levels over the whole picture. Seen side by side at true size, the record line has the same words in the same place; only the glyph edges differ, as a sub-pixel offset between the export and the frame. The board shows the export with the overlay over it, and the overlay's lines sit where the frame draws them. Low; for Engineer V in chat 14b.
- **BB14-1** goes to the register for chat 14b's fix pass (the main session's word), unfixed.

## Found while building, for the main session (not fixed: other owners' files)

| Code | Source | Where | What is wrong | Suggested fix | Why not made | Status |
|---|---|---|---|---|---|---|
| BB14-1 | Board builder | A43 `page-1` view alt (plate `a43.json`) | The alt reads "The top fifth the bottom fifth." where the page draws "The top fifth & the bottom fifth." (ampersand B as a symbol drops out of the alt) | The editor's `page_alts` for page 1, or the renderer writing B as "and" in the alt, as the PDF's own `/Alt` does | Engineer V's renderer and the editor's words | Open |
| BB14-2 | Board builder | A40 `photo-2` | The export differs from the plate's frame drawn alone in 14,773 pixels, x 120 to 683, y 1,091 to 1,179 (the record line), a mean of 0.66 levels; the words and their place are the same, the glyph edges differ (a sub-pixel offset); every other new export matches its frame pixel for pixel | Engineer V to see whether the export's record line and the frame's sit on different fractions of a pixel | Engineer V's renderer; it holds on the final tree (Phase 2) | Open, low, chat 14b |

## Tested

- Strict build of the current tree to scratch, under the lock, 22:04:21 to 22:04:41 UTC: exit 1, 54 warnings (all PR-S5, stale plates mid-edit), 14,666,696 bytes, 444 rules, 842 specimens.
- Strict build of commit 3512bba2 in scratch, under the lock, 22:05:05 to 22:05:24 UTC: exit 0, 0 warnings, 14,237,932 bytes, 430 rules, 812 specimens.
- Review page (`--chapters` 14, 22, 23), under the lock, 22:10:00 to 22:10:07 UTC: exit 0, 4,511,102 bytes; its Google Fonts link replaced with the strict page's faces; `document.fonts.check` true for Inter and Inter Tight at device scales 1 and 2.
- Captures, one browser, after the gate read "OK to open one" in its own call (22:19:22): 22:19:25 to 22:21:40 UTC, nothing missing. Overlay word sizes measured in the browser: Rule 22.7 at 390 px, labels 5.35 px before, numerals 14.84 px after; Rule 23.9 at 1440 px, labels 6.51 px before, numerals 38.06 px after.
- No-move plates, each lifted to the same whole pixel: Rule 23.2's failure plate 0 pixels differ; A30's header in Rule 23.4's plate, switch off, 0 pixels differ.
- Each export against its frame drawn alone, safe areas off: 12 of 13 match pixel for pixel (BB14-2 the one); A43's six PDF pages against the kit's frames differ only at word edges, a mean of 1.6 to 4.8 levels (poppler against Chromium), so the overlay lines sit where the frames draw them.
- The page's text by script on every build: no em or en dash, filler or corporate word, gendered pronoun, question or request in the board's words, straight apostrophe or unfilled placeholder; every image with real alt text; every picture present; every code beside its words at first use. The whole text read once more as a dump (3,553 words) against chapter 02's rules, and eleven sentences rewritten.
- The page in one Chromium after the gate (22:22:39 and 22:30:53), wrapped as the publish does, every details open, every switch on, every picture loaded: at 1440 light, 390 light and 390 dark, no sideways scroll (1440 of 1440, 390 of 390), 105 images, 0 broken, 0 failed requests, 31 safe-area views each 0 px off its picture, 31 legends shown, faces loaded, body background from its token. Looked at the first screen and each section's top at all three, and every picture in a contact sheet.

## Not tested

- The published page on claude.ai's wrapper; Safari, Firefox, a real phone, a screen reader, forced colors; 360, 320 and 1024 px.
- Every picture at full size one by one: most were looked at in contact sheets.
