# Apply 3b: the closing board's builder (BB), notes

Kept current so a new run can go on from here. Times are UTC, read from the clock.

## Status

- 23:10, December 29, 2026: started. Reading the brief, the status note, the Apply 2 board's builder and data.
- 23:13: the exports of ed4f1708 are in `S/a3b/BB/ed4/` (220 files) and a clean copy of that commit in `S/a3b/BB/ed4clean/` (the atlas extract copied in, `node_modules` linked, `work/boards/phase-2/` and the round 0 palettes beside it). Its strict build, under the lock, 23:12:51 to 23:13:22: exit 0, 15,595,414 bytes, the weight Apply 2 closed on. The page is `S/a3b/BB/out-ed4/guide.html`.
- 23:17: reading done (the brief, the status note, V51, DR-460 to DR-512, the owners' Not made rows, the design director's pairs and boxes, the editor's rows N1 to N16). Next: the builder and the data file, pictures first.
- Scratch is `/tmp/claude-0/s/430769914178/scratchpad/a3b/BB/` (S is the chat's scratch folder).

## Plan, so a new run can go on

- The builder imports `apply3_identity_board_build.py` (and through it the Apply 2 board's frame, themes and check) and reads every word and every picture's recipe from `apply3_board_data.py`. No JSON file beside the board.
- Pictures are made three ways, each written to `work/boards/apply-3/img/20261229_<Name>-<Side>.webp` with no loss: `--cut` (a box of an export, at its own pixels, enlarged with hard pixels or reduced), `--shoot plates` (a guide plate by `apply3b_plate_shot.cjs`), `--shoot pages` (an export page at a stated density).
- Today for the identity landing is `S/start` (exports of 839c165a) and `S/open/guide.html`; today for the first sitting is `S/a3b/BB/ed4` and `S/a3b/BB/out-ed4/guide.html`; built is `S/stage2` (the exports of a5d18f07, stage 2's base) and `S/close3/guide.html` until the main session points the builder at the closing tree.

## Files this run may change

- `work/build/scripts/apply/apply3_board_build.py` (the builder)
- `work/build/scripts/apply/apply3_board_data.py` (every sentence and every list)
- `work/boards/apply-3/20261215_Apply-3-Board.html` (the board)
- `work/boards/apply-3/img/` (pictures whose names start `20261229_`)
- this notes file

## Status, continued

- 23:22 to 23:39: the pictures. `--cut` wrote the export cuts; eight browser runs, each after the gate's "OK to open one", one browser a run: the export pages at their densities (twice, the second for one narrower clip), and seven plate runs by `apply3b_plate_shot.cjs` (today's page at 1440 px 1x, 390 px 1x and 1440 px 2x; stage 2's base page at the same three; the clean build of ed4f1708 at 1440 px 1x).
- 23:39: the words are in the data file. First build: 167 pictures placed, 0 gaps.
- 23:41: `--check` passed (figures under Tested). The stage 3 slot and the main session's slots are marked on the page.
- Two slips of mine, both harmless: the first two readings of the browser gate shared a call with another command (every later one stood alone), and a syntax check with `py_compile` left two `.pyc` files in the scripts' `__pycache__`, which I took out.

- 23:43: I photographed the board itself at ten places, 1440 and 390 px, in one browser after the gate's OK (a script in scratch), and opened four of the pictures: panel 1, the C1 card at both widths, DR-508's table. Each reads as meant; a wide picture scrolls in its box on the phone and the page does not.
- 23:44: stage 3's part is ready behind one switch. `STAGE3_OPEN` in the data file is False. Set it True and ten views of Spec 17's pages to watch stand in the B26 card, from the recipes in `PICS_STAGE3` (today is `S/stage2`, built is the tree). I tried the switch with stage 2's exports on both sides: 187 pictures, 0 gaps; then set it back and took the trial pictures out.
- 23:45: the final `--check` passed on the build that stands (figures under Tested). After it I changed one sentence in Not tested and one number's form in the board's own Tested line; both sit in the Tested panel, which the check's record of the page body leaves out, so the page still carries that check's result. **Done: the board builds, its check passes, and the slots are marked.**

- 23:49 to 23:53, the second run, for the words. The copy editor's file `work/boards/apply-3/board-editor-rows.json` held 59 rows and 25 flags. All 59 rows are placed in the data file; none is refused. Row 31 is placed with its opening changed ("Your answer of December 10 named 65 seconds, and this adds four (DR-466)."), since the editor's form opened the sentence on a code. Rows 3, 5, 6 and 7 are made at the source: the group's `out` line is gone, and its opening line says once that each can come out. All 25 flags are resolved in the data file but flag 13's second half, the placeholder text in the main session's slots and stage 3's slot, which I was told to leave.
- What the flags changed beyond words: the builder now reads chart S106's measure line and source line from its spec at each build (`{s106_measure}`, `{s106_source}`), and the line on scrolling sideways is written only for a picture 390 px wide or wider. A 350 px phone capture therefore has no such line, though at a 360 px window its box scrolls by 22 px.
- Flag 11's row is AL3b-2 (the back strip's read-aloud name): it is a register row and no ask, and the board now says it needs no answer.
- 23:52: `--check` passed on the new build, 205,047 bytes (figures under Tested). The new text file is `S/a3b/BB/board/20261229_Apply-3-Board-Text.md`, 879 lines.

- December 30, 00:23, the third run: stage 3 is built, and the main session asks for its card, every built picture made again from the closing tree and `S/close4/guide.html`, and the record's stage 3 rows.
- 00:35: done without a browser so far. `STAGE3_OPEN` is True. The B26 card holds five paragraphs of findings, the five rule rows (Rule 06.4's two new rows and its builders note, Rule 24.2's two), and 29 views from the design director's pairs in `S/a3b/DD/pairs3/` (58 pictures; an enlargement there is one sheet, stage 2 over built, which the recipe's `halves` cuts in two). Four of its pairs I checked against the tree and `S/stage2` by script: equal, both sides. `--cut` on the tree wrote all 153 export pictures again (the tree's exports are stage 3's close; `git status` shows none changed). Spec 17b's card, DR-505's card, panel 1's fourth ruling, the bytes (15,674,355, stage 3 +14,214), the exports' two stage 3 rows and four new rows of what the build left are in. The build stands at 225 pictures, 0 gaps.
- **(Done at 00:47; see the next lines.)** At 00:36 the built plates and the export pages still showed stage 2's base. The gate reads "WAIT: 2 browsers open" (the four-width check and one other). Still to run, each after the gate's OK: `OA_BOARD_GUIDE=S/close4/guide.html python3 -I work/build/scripts/apply/apply3_board_build.py --shoot N` for N = 1 (export pages), 2, 3 and 4 (the built plates at 1440 px 1x, 1440 px 2x and 390 px 1x), then `--check`.

- 00:37: the main session added panel 1's asks, five, from the creative director's Shoulds S1 to S5. Each is a card under the panel (`PANEL1['asks']`, ids `q1` to `q5`) with what is, what is proposed and the studio's pick; ask 1 also says what a yes lands and a no leaves. `PANEL1['reply_line']` takes all five picks, with its note. The L1 card, Spec 17b's card, panel 1's fourth ruling and three rows of the record now point to the asks.
- Ask 1's pictures: L3's print master (`work/build/assets/identity/lockups/20261229_L3-Horizontal-Print-Master.svg`) beside the candidate (`work/boards/apply-3/candidate-masters/asks-20261230/20261230_L3-Horizontal-Print-Lockmark-Place-Candidate.svg`), each drawn alone 48 px tall with its left edge at x 16 on Newsprint, at 1x, 2x and 3x, whole and with the lockmark enlarged (8, 4 and 3 times), and both 96 px tall at 1x for 0.50 in at 192 pixels to the inch. Fourteen pictures, sides Original and Proposed. The White twin on Prussian is not drawn. Ask 2's picture is Rule 06.2's title on `S/close4/guide.html` at 1440 px, 1x, and a box of it enlarged four times.
- 00:41 to 00:47: the gate said OK once Engineer G's self-test ended (the four-width check kept one browser). Four runs, each after the gate's own call, with `OA_BOARD_GUIDE=S/close4/guide.html`: run 1 (27 pictures: the export pages, ask 1's fourteen, ask 2's title), run 2 (16 built plates at 1440 px), run 3 (3 at 2x), run 4 (11 phone plates). So every "as built" picture is now the closing tree's or the closing page's; today's pictures were not taken again.
- 00:48: `--check` passed (figures under Tested), then one clause went into ask 1 (what 1x, 2x and 3x are) and the check ran once more. **Done.**

## What is built

- `work/build/scripts/apply/apply3_board_build.py`: the builder. It holds no sentence. Modes: the page; `--check`; `--gaps`; `--cut [--only]`; `--shoot list` and `--shoot N`; `--spare`.
- `work/build/scripts/apply/apply3_board_data.py`: every word, the one dict of figures (`FIGURES`), and each picture's recipe (`PICS`).
- `work/boards/apply-3/20261215_Apply-3-Board.html`: 270,800 bytes, one page, its pictures linked as files.
- `work/boards/apply-3/img/20261229_*.webp`: 241 pictures, 4,393,042 bytes, each WebP with no loss.
- The cards, 39 with the five asks (34 before them): the identity landing (C1, C2, C3, C4, C5, C6 with DR-498, B35, B30, T1, T5, T9, and the studio's rulings R-B and L1); the first sitting (DR-486, DR-487, DR-489, DR-490, DR-491, B11, B13, B24, B25, B27, B28, B29, chart S106's guide, the eleven package A findings); December 29 (DR-505, DR-506, DR-508 with its sixteen rows, DR-509, DR-510, DR-512); stage 3 (B26 as a marked slot, Spec 17b).
- The record: the bytes, the exports, 25 rows of places the build left a finding, a candidate or a nearest form, what moves on to chat 17.

## How the pictures were made, and how to make them again

- Built pictures were cut from `S/stage2` (the exports of a5d18f07) and photographed on `S/close3/guide.html`. For the export cuts and the page run I set `OA_BOARD_BUILT_EXPORTS=S/stage2/oath-and-action-v6-brand-guide/work/build/exports/phase-4`, since the two engineers were changing the tree. Without that variable the builder reads the tree's exports. `OA_BOARD_GUIDE` names the built page (default `S/close3/guide.html`).
- After stage 3: `--cut` makes every export cut again from the closing tree (no browser); `--shoot list` then names the browser runs. Runs 2, 3 and 4 are the built plates, run 1 the export pages. The pictures of today need no new run.
- A plate's raw capture stays in `S/a3b/BB/board/shoot/`, and `--cut` shapes each plate again from it, so a new box needs no browser.
- Where each picture came from, with its box, its scale and the hash of its source, is in `S/a3b/BB/board/pictures.json` (scratch, since the room allows no file beside the board).
- The DR-508 table reads the Today and Proposed cells of rows N1 to N16 from the editor's notes at each build, word for word; the sixteen "where" labels are in the data file.
- I used the design director's boxes (`S/a3b/DD/tools/b1.json`, `b2.json`) and cut each side as its own file, where its pairs are sheets with both sides and a label drawn into the picture. So no file of `S/a3b/DD/pairs/` is copied; each of its export pairs I use is made again by the builder.

## What waits for the main session

- **Panel 1:** `PANEL1['asks']` (a list, empty today), `PANEL1['reply_line']` and `PANEL1['reply_note']`.
- **Stage 3:** set `STAGE3_OPEN = True` in the data file, run `--cut` (the tree's exports are then the built side) and build. Ten views of Spec 17's pages to watch are written (`_STAGE3_READY`, recipes in `PICS_STAGE3`, today `'stage2'`). Still to add by hand there: a word that opens on "Tr", one balanced block, and Rule 06.4's and Rule 24.2's rows as a words table or a plate (a card in `STAGE3_CARDS`). For a guide plate of stage 3, today is `S/close3/guide.html` (source `'stage2'`) and built is the page `OA_BOARD_GUIDE` names. The B26 card's text and the section's opening line say "still being built": change both when it is built.
- **The bytes:** `_F` at the head of the data file's figures (`page_now`, and `final`), then the three sentences of the record's "The bytes" if stage 3 needs its own line.
- **Tested and Not tested:** `TESTED['tested']`, `TESTED['not_tested']` and the two slot lines.
- **The built pictures after stage 3,** as above.
- **The copy editor's read** of the data file's words (done once; the text as the page now prints it is `S/a3b/BB/board/20261229_Apply-3-Board-Text.md`, 879 lines).
- **One thing I could not find:** the task names "the poster's fifth ink" among the departures. No notes file of December 29 and no row of the decision log I read says it, so the record's table has the Stone links row (EK3b-1, DD3b-5) and no row on a fifth ink. The main session adds it if it is a finding.

## Tested

- **The board's own check on the final build, December 30, 00:48 UTC (270,800 bytes):** axe 0 faults at 1440, 390 and 360 px in the light and the dark theme; the page scrolls sideways by 0 px; 67 in-page links, 0 unresolved; 241 pictures, 0 not loaded, 0 drawn at any width but the file's own. The text check on the same build is clean, with 0 gaps.
- Four of the design director's stage 3 pairs against the tree's exports and `S/stage2`, by script: equal on both sides (the brief's page 12 and cover title, the poster, the video's end frame).
- Pictures opened in this run: five stage 3 pairs as placed, ask 1's original and proposal at 1x and 2x and at print size, ask 2's title, and seven of the pictures taken again from the closing page.

- The board's own check, 23:52 UTC, on the build with the copy editor's rows (the runs of 23:41 and 23:45 on the earlier words read the same): axe 0 faults at 1440, 390 and 360 px in the light and the dark theme (six runs); the page scrolls sideways by 0 px; 60 in-page links, 0 unresolved; 167 pictures, 0 not loaded, 0 drawn at any width but the file's own.
- The board's text check on the same build: 0 em or en dashes, 0 filler words, 0 straight apostrophes, every alt 12 characters or more, every picture sized at its file's own pixels, no heading skip, no duplicate id, every in-page link resolving, no figure left unfilled.
- The clean copy of ed4f1708 builds 15,595,414 bytes with exit 0, the weight Apply 2 closed on.
- Each plate id I photograph stands once on each of the three pages (a count by script).
- Pictures I opened as sheets: the cover and the poster, today beside built; 17 of the cut pairs; the two DR-512 crops and Rule 10.9's crop; six of the phone plates; T9, B29, B35's Rule 10.9, T1, Rule 04.3's failure plate and L6 at 1440 px; the home page's icons at 1x and 2x, the dense bar's lockmark and the 360 px bar at three densities.

## Not tested

- The board in Safari, Firefox or a screen reader, at 1024 px, or inside the host's real wrapper.
- The board by eye beyond four pictures of it at 1440 and 390 px; nothing of it in the dark theme by eye (axe read both themes).
- Every picture by eye: I opened sheets of about 50 of the 167.
- The pictures against stage 3: every built picture is stage 2's base.
- The words after the copy editor's rows went in, and every word of the third run (the B26 card, the five asks, the new record rows): no read by an editor.
- The stage 3 pairs I did not check against the tree (26 of 30), and the built plates and pages taken again that I did not open.
- Ask 1's White twin on Prussian: not drawn.

## The fourth run, December 30, 02:15 to 02:22 UTC: the last build but one

### Status

- 02:15: resumed by the main session for what landed since the 00:48 build. The built page for new photographs is `S/close5/guide.html` (commit 178b175d), now the builder's default for `OA_BOARD_GUIDE`.
- 02:17 to 02:20: three browser runs, each after the gate's own call read "OK to open one": the White twin of ask 1 (14 pictures), and Rule 16.11's failure plate at a 360 px window on `S/close4/guide.html` (today) and on `S/close5/guide.html` (built).
- 02:21: `--check` passed on the build that stands. **Done. Nothing is half done.**

### What changed on the board

- **M1** is in stage 3's card (`c-b26`): one paragraph that says who asked and that the creative director's Must overruled the main session's first call, and two more rows in the card's table (K4 the sentence, K5 the row), today's words from `S/close4/guide.html` and built from `S/close5/guide.html`, read by script. The record's row "the row stays" is gone.
- **A new block in the record, `fourwidth`,** "What the four-width check found": five short rows from the status note's last section, and the plate today beside built at 360 px with the switch ticked (it is ticked as the page loads), whole and with keys 2 and 3 enlarged four times.
- **A new block in the record, `scores`,** "The creative director's scores": seven rows, the nine Shoulds with where each went, and the 33 items' scores as a table whose figures the builder reads from `20261230_Apply-3b-CD-Scores.json` at each build (the items' names are in the data file). The display type's evidence honesty prints as 3 with its condition, M1 as made, and the confirmation as pending.
- **Ask 1's White twin on Prussian** (`c-q1`): seven more views, original (`work/build/assets/identity/prussian/20261229_L3-Horizontal-Print-Master-Prussian-White.svg`) beside the candidate twin.
- **The poster's ink line** is in the record's table beside the Stone links row, in the editor's words from stage 2's text diff map, with today's line and the built line read from `S/open/guide.html` and `S/close5/guide.html`. This is the "fifth ink" I could not find in the first run.
- **The storyboard frame's row** carries MS-A3b-3.
- **The feed test** on the C1 card now reads "on four grounds, at 500 and 360 px", as Engineer M's status line of 19:09 gives it.
- **The bytes** read 15,674,533 at commit 178b175d. `_F['page_now_at']` holds the words that say where the page stands. `_F['final'] = True` now takes the three slot lines (the bytes, Tested, Not tested) off the page; tried in memory, three slots become none.
- The text file for a copy editor has a new name: `S/a3b/BB/board/20261230_Apply-3-Board-Text.md`, 1,270 lines.

### Blocks that hold words written since the copy editor's 59 rows

- New whole: `c-q1`, `c-q2`, `c-q3`, `c-q4`, `c-q5` and `reply` (panel 1's asks and reply line); `c-b26` (stage 3's card, with its table); `fourwidth`; `scores`.
- Changed in part: `first` (the opening paragraph, the line over the asks, the fourth ruling); `landing` (its opening paragraph's last sentences); `c-c1` (the feed test's sentence); `c-l1` (its last sentence); `c-dr505` (its second paragraph); `stage3` (its opening paragraph); `c-spec17b` (its second, third and fourth paragraphs); `bytes` (three rows); `exports` (two new rows on stage 3); `left` (its opening line, and the rows for AL3-1, DD3b-1, EG3b-1, EP3b-1, MS-A3b-3 and the poster's ink line); `tested` (five stage 3 rows under Tested and two under Not tested).

### For the main session at the close

1. Edit `work/build/scripts/apply/apply3_board_data.py`: `_F['page_now']`, `_F['page_now_at']`, the two lists `TESTED['tested']` and `TESTED['not_tested']`, then `_F['final'] = True`.
2. `cd /home/user/Dustin-s-Command-Center/oath-and-action-v6-brand-guide && python3 -I work/build/scripts/apply/apply3_board_build.py` builds the page and writes the text file.
3. `bash /tmp/claude-0/s/430769914178/scratchpad/browsers.sh` on its own call; go on at "OK to open one".
4. `python3 -I work/build/scripts/apply/apply3_board_build.py --check` builds, checks in one browser and builds again with the result in the Tested panel. Exit 0 is a pass.
5. A build after any change to the page's body drops the check's line until `--check` runs again. A change inside the Tested panel alone keeps it.

### Tested, in this run

- The board's own check, 02:21 UTC, on the build of 301,331 bytes: axe 0 faults at 1440, 390 and 360 px in the light and the dark theme; the page scrolls sideways by 0 px; 73 in-page links, 0 unresolved; 259 pictures, 0 not loaded, 0 drawn at any width but the file's own.
- The board's text check on the same build: clean, 0 gaps, no figure left unfilled.
- The White twin's pictures hold two colors by count, Prussian #1F2D5A and White (two pictures read).
- Pictures opened: Rule 16.11's plate today beside built, and its keys enlarged.
- K4's and K5's words, and the poster's ink line, read from the built pages by script, never typed from memory.
- The scores file holds 33 items, and the table draws 33 rows with no gap.
- `_F['final'] = True` in memory: the record and the Tested panel draw no slot.

### Not tested, in this run

- The new words by an editor.
- The White twin's fourteen pictures by eye.
- The scores table by eye at a phone's width (axe and the sideways-scroll reading passed at 390 and 360 px).
- The built plates against `S/close5/guide.html`: they were photographed on `S/close4/guide.html`, which the main session says differs only in Rule 06.4's words and Rule 16.11's failure plate. Neither is among those plates.
- The creative director's confirmation of M1: pending, and the board says so.
