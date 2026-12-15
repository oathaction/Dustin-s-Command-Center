# Apply 3: Engineer I's notes

Oath & Action Brand Guide, Edition 06. December 15, 2026. Engineer I (EI): the identity chapters' generators (chapters 03, 04, 08, 09, 10 and 12), the guide's shell and build, and one row each in chapters 18 and 19. Stage 1 only in this run. Started at 21:04 UTC by `date -u`. My scratch is `S/a3/EI/`.

## Status

- 21:04 UTC: read the brief, the role file, DR-465 to DR-491, D5-570 to D5-574 and findings FE2-01, FE2-03, FE2-08, FE2-10, FE2-16, FE2-22 and FE2-23 with their later layers. Proving the chains on the untouched tree next.
- 21:09 UTC: the four chains I use, each run once on the untouched tree under the lock, with a hash of every file under `work/build/guide`, `work/build/assets`, `work/build/tokens`, `work/handoffs/phase-2` and the stage A proofs taken before and after (11,472 files): `stage_a_identity_build.py` rewrote the five files D4-222 names and nothing else (the letterhead proof +10,108 bytes, `s-04-1-correct` +72, `s-09-3-correct` +184, `s-09-3-failure` +160, `s-17-hinge-failure` +1,240), and 0 files differ once the five go back; `stage_b_ch12_systems_build.py`, `stage_b_ch10_build.py --no-draw` and `stage_c_ch18_build.py` each rewrote 0 files. My wrapper `S/a3/EI/chain_identity.sh` copies the five, runs the chain and puts them back every time.
- 21:09 UTC: `stage_b_ch12_systems_build.py`: Rule 12.7's Place row (DR-486) typed and built. Done, nobody's next.
- 21:14 UTC: `stage_c_ch18_build.py`: Rule 18.21's clause (DR-490, A2-EA-8) typed and built; `--check` says current. Done, nobody's next.
- 21:18 UTC: `guide-shell.css`: the reset for code stages in the accessibility lead's form (R3). The proof runs as browsers come free. **For EV:** `web-page.mjs` reads `guide-shell.css` (the 1x and 2x switch rules alone, `res_switch_css()`), so the build now names the shell among the inputs of plates A04 to A08, A11 to A20 and A50. My change touches neither rule it reads; your chapter 20 and 21 run orders clear the warning.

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
