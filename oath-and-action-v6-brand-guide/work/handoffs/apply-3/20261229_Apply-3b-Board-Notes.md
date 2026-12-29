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

## What is built

(nothing yet)

## What waits for the main session

(to come)

## Tested

(nothing yet)

## Not tested

(nothing yet)
