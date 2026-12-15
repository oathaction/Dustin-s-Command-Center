# Apply 3: Engineer I's notes

Oath & Action Brand Guide, Edition 06. December 15, 2026. Engineer I (EI): the identity chapters' generators (chapters 03, 04, 08, 09, 10 and 12), the guide's shell and build, and one row each in chapters 18 and 19. Stage 1 only in this run. Started at 21:04 UTC by `date -u`. My scratch is `S/a3/EI/`.

## Status

- 21:04 UTC: read the brief, the role file, DR-465 to DR-491, D5-570 to D5-574 and findings FE2-01, FE2-03, FE2-08, FE2-10, FE2-16, FE2-22 and FE2-23 with their later layers. Proving the chains on the untouched tree next.
- 21:09 UTC: the four chains I use, each run once on the untouched tree under the lock, with a hash of every file under `work/build/guide`, `work/build/assets`, `work/build/tokens`, `work/handoffs/phase-2` and the stage A proofs taken before and after (11,472 files): `stage_a_identity_build.py` rewrote the five files D4-222 names and nothing else (the letterhead proof +10,108 bytes, `s-04-1-correct` +72, `s-09-3-correct` +184, `s-09-3-failure` +160, `s-17-hinge-failure` +1,240), and 0 files differ once the five go back; `stage_b_ch12_systems_build.py`, `stage_b_ch10_build.py --no-draw` and `stage_c_ch18_build.py` each rewrote 0 files. My wrapper `S/a3/EI/chain_identity.sh` copies the five, runs the chain and puts them back every time.
- 21:09 UTC: `stage_b_ch12_systems_build.py`: Rule 12.7's Place row (DR-486) typed and built. Done, nobody's next.
- 21:14 UTC: `stage_c_ch18_build.py`: Rule 18.21's clause (DR-490, A2-EA-8) typed and built; `--check` says current. Done, nobody's next.
- 21:18 UTC: `guide-shell.css`: the reset for code stages in the accessibility lead's form (R3). Proved at 21:44 UTC; the proof has its own section below. **For EV:** `web-page.mjs` reads `guide-shell.css` (the 1x and 2x switch rules alone, `res_switch_css()`), so the build now names the shell among the inputs of plates A04 to A08, A11 to A20 and A50. My change touches neither rule it reads; your chapter 20 and 21 run orders clear the warning.

## The reset's proof (DR-490, register row A2-EA-7), as the accessibility lead's R3 asks

The change is one selector in `work/build/guide/shell/guide-shell.css`, line 814, in R3's own form: `.code-stage :where(*, *::before, *::after) { box-sizing: revert }` became `.code-stage :where(*), .code-stage :where(*)::before, .code-stage :where(*)::after { box-sizing: revert }`. The built page gains 40 bytes.

How it was run. The test is `guide_check.js`'s own `codeMatch`, cut from the file as it stands and run unchanged by `S/a3/EI/codematch_only.js`, which also reads every `::before` and `::after` with content in every live stage and in the pasted copy. "Before" is `S/build0/guide.html`, the build of ed4f1708. "After" is that same page with the one rule exchanged (`S/a3/EI/iso/after.html`), so nothing another owner changed since can enter the proof; my own strict build carries the same rule (checked by text).

1. **`codeMatch` on every code set, before and after.** At 1440, 1024, 390 and 360 px, each time: 29 sets, 58 stages, 2,298 elements' styles read, 0 bad. By stage, same or edges only: 1440 px 32 and 26; 1024 px 46 and 12; 390 px 40 and 18; 360 px 37 and 21, before and after alike, and no stage's result changed at any width.
2. **Every pseudo-element, read in both places** (1440 and 390 px; the same at 1024 and 360): 40 pseudo-elements with content in 8 stages. Before: all 40 read `border-box` in the live stage, and the pasted copy reads 34 `content-box` and 6 `border-box`; 4 stages differ (the tracker's two and the ID chip's two), in `box-sizing` and in the computed `height` that follows from it (2 px or 1 px against 0), and in nothing else. After: 34 `content-box` and 6 `border-box` in both places, and no pair differs in any of the 17 properties read. Each pseudo-element's outer box, its width and height with padding and edge, is the same before and after (40 of 40), so no stage drew differently from its copy until today and the mend moves no pixel.
3. **The plant.** `c-18-button` given `.oa-button-set::before { content: ""; display: block; width: 20px; padding: 4px; border: 2px solid; }` in its live style and its CSS panel alike. Under the old rule the live stage draws it 20 px wide and the pasted copy 32 px, and `codeMatch` flags both themes (2 bad: 88 pixels differ, 12 rows a pixel apart). Under the new rule both draw 32 px and `codeMatch` passes with 0 bad.
4. **Nothing else moved.** The diff of `guide-shell.css` is the one line. The strict build's warnings name no region of mine (see Tested). Every code plate's frame, 29 plates at 1440 px and 29 at 390 px, captured from the before page and the after page at 1x: 58 of 58 are the same picture, byte for byte.

The files: `S/a3/EI/codematch-before.json`, `-before-rest.json`, `-after.json`, `-after-rest.json`, `-plant-old.json`, `-plant-new.json`, and `S/a3/EI/shots/code-before/`, `code-after/`.

## Contracts

(To come: stage 2's preparation.)

## Requests

(None yet.)

## Routine calls

## Measures

- DR-486: +24 bytes in 1 changed file(s) of 1 named (EI)
- DR-490 (A2-EA-8), Rule 18.21: +133 bytes in 1 changed file(s) of 1 named (EI)

## Moved exports

None. My stage 1 changes touch no kit export.

## Not made

| Code | Source | Where | What is wrong | Suggested fix | Why not made | Status |
|---|---|---|---|---|---|---|

## Tested

## Not tested
