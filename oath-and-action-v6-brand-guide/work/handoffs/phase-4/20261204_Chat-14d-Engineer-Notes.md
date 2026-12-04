# Chat 14d: the engineer's notes (board 2's apply pass, brief section 3.3)

Written December 4, 2026 by the engineer (oa-engineer), from 18:59 UTC, under `work/handoffs/phase-4/20261204_Chat-14d-Brief.md`.
Scratch: `/tmp/claude-0/s/047358340150/scratchpad/c14d/engineer/`.

## Where I am

- 18:59 UTC: reading the brief, the role file, the kit's README and the contracts. No file changed yet.
- 19:10 UTC (clock read 19:10:32): item 1's chart kit part done (default folder, W4, W5b, check, exports, chapter 14's log). Next: A36's cut, `geometricPrecision`, forced colors, then A21's and A38's drawing in `renderers/video-frame.mjs`. A34 and A36 build once the editor's `_S95_SIGN` lands in `phase4_ch23_build.py` (item 12).

## Routine calls

- D4-xxx | The forced-colors rule goes in `lib.mjs`'s `PLATE_CSS`, the one style the guide's frames and no export carry | DR-389 asks it wherever the kit styles `.oa-app-art`; `export_page()` does not load `PLATE_CSS`, so no export can change, and every plate restales as the brief foresees (item 6)
- D4-xxx | `geometricPrecision` goes in the two renderers' own style, scoped to `.oa-app-scale` (the guide's scaled frame), and the lockmark's `shape-rendering="crispEdges"` attribute stays | A CSS property beats the presentation attribute, so the guide's scaled frames draw the lockmark smooth while every export, drawn at true pixels outside `.oa-app-scale`, keeps its bytes (DR-383, "its exports unchanged"); no edit to `oa-app.mjs` or `lib.mjs` for it
- D4-xxx | The baseline for "the same bytes" is commit `000bb90f` (chat 14d's opening, before any owner's edit), read with `git show`, never by checking files out | The main session snapshots the owners' work in progress as commits during the pass, so `HEAD` is not the approved state

## Contracts

(A21's frames, for the editor's alts: written here once the drawings are settled.)

## Done

1. **The chart kit (DR-386), its first part.**
   - `work/build/chart-kit/oa-chart.mjs`: the default `--out` is `path.join(process.env.TMPDIR || os.tmpdir(), 'oa-chart-out')` (comment `// DR-386`), `os` imported; the `figure` command's "no --out" test reads the same constant.
   - `specs/s17.json` `title`: W4, typed from the chat 14c editor's notes after the evidence reader's E2 PASS (19:06 UTC).
   - `specs/s95.json` `labels.card_source` and `card.post`: W5b, typed after E1 PASS; the post grows from 267 to 635 characters.
   - `oa-chart.mjs check s17 s95` (with its sweep), under the lock: PASS, 0 faults each. `oa-chart.mjs build s17 s95` into the new default, `$TMPDIR/oa-chart-out`: PASS, 0 faults, 4 drawings each; S95's card line sets in three lines on both crops.
   - `phase3_ch14_build.py` under the lock: 0 faults, 1 file written, `work/build/guide/entries/14-example-log.json`, whose S17 row now quotes W4 (the one line that moved). `s-14-s95.html` kept its bytes (the guide's hook draws the chart from the spec at build time).

## Requests

## Not fixed

| Code | Source | Where | What is wrong | Suggested fix | Why not made | Status |
|---|---|---|---|---|---|---|

## Tested

- Baseline strict build at 19:09 UTC, after the chart kit's edit and before any kit build: exit 1, every warning a stale plate whose input `oa-chart.mjs` changed (A04 to A08, A21, A26, A29, A32, A34, A36, A38, A40, A43; A32, A34 and A36 also `s95.json`). Each goes at its chapter's rebuild.

## Not tested
