# Apply 3b: Engineer G's notes (EG)

Oath & Action Brand Guide, Edition 06. December 29, 2026. Engineer G holds B26 on the guide's own page and in its plates: the pair after r in the title, section and figure styles (DR-466, DR-505, D5-757). Stage 3, step 1 is a scratch prototype and this report. Nothing in the project tree changes in step 1 but this file.

Scratch: `/tmp/claude-0/s/430769914178/scratchpad/a3b/EG/`.

## Status

- 21:32 UTC: run started. Read so far: the brief whole, rules 1 to 20 of the first sitting, the role file, DR-466, DR-483, DR-505, D5-757, R15 whole, Spec 17, findings FE2-05 and FE8-02. Next: the editor's K1 to K3, Engineer S's notes, then `guide_build.py` and the generators. No scratch copy made yet. No browser opened.
- 21:37 UTC: scratch copy of 42d25494 made at `a3b/EG/proj/oath-and-action-v6-brand-guide/` (atlas extract copied, `node_modules` linked, the two board folders in). Its unchanged strict build: 0 warnings, 15,659,813 bytes (`a3b/EG/out0/guide.html`), the brief's figure. Read: the editor's K1 to K3, the build's `process_fragment`, `plate`, `keep_ids_whole` and `build`, the kit hook `app_plates.py`. Survey tools in `a3b/EG/tools/`. Leaning to a pass in `guide_build.py` over the assembled page, since `picture_words()` reads a specimen's words before the page is joined and a span inside a word would split it there. Next: the helper's code in the scratch copy. No browser opened.
- 21:57 UTC: **the prototype builds.** The helper is one pass, `pair_after_r()`, in the scratch copy's `guide_build.py`, called after `keep_ids_whole()`; the span's style is five lines in the scratch copy's `guide-shell.css`. First figures, before any browser: 81 spans on the guide's own lines, the page at 15,662,304 bytes, 2,491 over 15,659,813. With only the lines that name a style's letter-spacing token: 60 spans, 1,945 bytes. The text diff between the base page and the prototype page shows the build time and no other word. The self-test: 44 of 45 scenarios, one expectation reads a chapter title's markup. The strict build: 67 warnings, every one the kit's plates being older than `guide-shell.css`. Unit tests of R15's item 2: `a3b/EG/tools/unit.py`, 38 of 38. Half done: the browser probe (`a3b/EG/tools/probe.cjs`, not yet written), which waits for the gate. No browser opened.

## Contracts

(to come)

## Reach and bytes

(to come)

## What breaks

(to come)

## Requests

## Routine calls

## Tested

## Not tested
