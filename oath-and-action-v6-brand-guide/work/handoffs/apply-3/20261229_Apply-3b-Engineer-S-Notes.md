# Apply 3b: Engineer S's notes

The sprite, the shell, the build and its checks. Stage 2 only. Scratch is `/tmp/claude-0/s/430769914178/scratchpad/a3b/ES/`. Times are UTC, read from the clock.

## Status

- 18:35 UTC: run started. Brief, role file, rules 1 to 20 and the decision rows DR-492 to DR-507 and D5-752 to D5-757 read. Nothing changed yet.
- 18:45 UTC: B35's assets are in use. The two replaced 24 px fits moved to `civic-line-v6/fit-24/_archive/` and the old Search file to `utility/_archive/svg-24/`, byte for byte, and the three manifests follow (`S/a3b/ES/b35_into_use.py`; run again it changes nothing). No landed master was touched.
- **`guide_build.py`'s `Sprites` and `guide-shell.css`'s switch lines: stable, 18:48 UTC** (EK, EM). The build's self-test passes, 45 of 45 scenarios, and a strict build into scratch holds the sprite as written here. The kit's plates that read `guide-shell.css` or `guide_build.py` are stale from this minute: the strict build names A04 to A08, A11 to A20 and A50 for the shell.
  - The two lines, as the three readers take them by pattern (the first unchanged, the media rule on one line):
    `.oa-at-2x { display: none }`
    `@media (min-resolution: 2dppx) { .oa-at-1x { display: none } .oa-at-2x { display: inline; --oa-icon-line: 4.3 } .oa-at-1x[href$="-48px"] + .oa-at-2x { --oa-icon-line: 5.33 } .oa-at-2x[href$="-cl-051"] { --oa-icon-line: initial } }`
  - `Sprites.symbol` writes each stroke of the 41 masters as `style="stroke-width:var(--oa-icon-line,<the file's own>)"` (343 strokes: 333 at 3.3508 units and R-06's ten at 2.9674). Every other symbol keeps its strokes as attributes. Its signature is unchanged, so `app-kit/tools/sprite_symbols.py` needs no change.
  - The pillar family holds twelve fits: `oa-sym-cl-019-48px` to `oa-sym-cl-022-48px` beside the 16 and 24 px ones. A 48 px switch is `<svg viewBox="0 0 48 48" width="48" height="48" ... data-icon="CL-019" data-icon-family="pillar"><use class="oa-at-1x" href="#oa-sym-cl-019-48px"/><use class="oa-at-2x" href="#oa-sym-cl-019"/></svg>`.
  - **For ED, J30:** the switch as built is the two lines above. A builder who copies them needs the sprite's symbols as the guide writes them, or the line property does nothing and the master keeps its own line.
- **For EK, the masthead's form (R-A, R11), as the guide's shell builds it and as the code set will:** the display drawing is the default; `@media screen and (resolution: 1dppx), screen and (-webkit-device-pixel-ratio: 1)` shows a pixel master in its place; at 16 px tall the 16 px master shows on every screen and `(min-resolution: 2dppx)` hands it to the display drawing. `screen and` keeps print on the default, as R-A says. The code set's line follows when it is stable.

## Hand-overs

(the two named lines follow under Status when each is true)

## Contracts

## Landing edits

(none yet)

## Requests

(none yet)

## Routine calls

## Measures

## Moved exports

## Not made

## Tested

## Not tested
