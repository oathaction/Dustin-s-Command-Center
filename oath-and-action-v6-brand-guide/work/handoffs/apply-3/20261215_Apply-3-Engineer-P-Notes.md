# Apply 3: Engineer P's notes

Oath & Action Brand Guide, Edition 06. December 15, 2026. Engineer P holds the report and print renderers, their tools and specs, and the generators of chapters 24 and 25. Stage 1 only in this run.

## Status

- 21:04 UTC: started. Reading the brief, the role file, the findings and the last run orders before any edit.
- 21:06 UTC: **the base is still.** On the untouched tree (commit 9dfc3e2e, whose build files are ed4f1708's), chapter 24's order ran whole: `phase4_ch24_build.py`, `oa-app.mjs build A44` alone, `oa-app.mjs build A03`, the generator again, each under the lock, the gate read first. 0 faults; the press PDF's preflight 0 faults. A hash of all 1,513 files under `work/build/exports`, `app-kit/plates`, `guide` and `app-kit/color` before and after: none moved. `apply_export_compare.py` against `S/start`: 220 same, 0 moved, 0 new, 0 gone.
- 21:13 UTC: the six items that wait on nothing are typed in `report-page.mjs`, `slide-deck.mjs` and `print-piece.mjs` (each parses). A first run of A44 with them moved pages 6, 9 and 11 alone. Waiting on the browser gate (two browsers open) for the run of record.

## Contracts

## Requests

## Routine calls

## Measures

## Moved exports

## Not made

## Tested

## Not tested
