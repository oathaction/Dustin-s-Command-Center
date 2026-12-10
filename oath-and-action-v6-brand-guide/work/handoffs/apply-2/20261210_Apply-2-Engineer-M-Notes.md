# Apply 2: Engineer M notes (video and motion)

Oath & Action Brand Guide, Edition 06. December 10, 2026. Written by Engineer M (EM). Started 15:49 UTC.

Files I alone write: `work/build/app-kit/renderers/video-frame.mjs`, `work/build/app-kit/check-dimensions.py`, specs a21 and a38, `work/build/scripts/phase-4/phase4_ch16_build.py`, `work/build/scripts/phase-2/stage_c_ch17_build.py`, `work/build/scripts/phase-2/stage_c_identity_ch17.py`. After Engineer S hands them over: the video's parts of `phase4_ch23_build.py` and of `work/build/app-kit/README.md`.

No video exists and none is made. B32 lands as rules, frames, cue files and a transcript.

## Status

- 15:49 UTC: started. Reading the brief, the findings and the kit.
- 16:02 UTC: B31's lever is built and proved in `stage_c_identity_ch17.py` (the player, its stills, its step list, its alt and caption). Rule 17.6's sentences and its Lever row in `stage_c_ch17_build.py` wait for the editor's words.

## What is built

### B31, the lever (FE7-03, with the creative director's ruling: the lever takes the new order, the hinge keeps today's)

- **File:** `work/build/scripts/phase-2/stage_c_identity_ch17.py`. The hinge's code, tracks, style and words are untouched, and `s-17-hinge-correct.html` kept its bytes.
- **The order, every token as it was:** the lever lands from 0 ms over the standard 200 ms with the enter easing, from 112 percent; the six links draw from 240 ms (standard plus stagger) over 200 ms, each from its right end or its foot, the lever's side; the eight nodes land together from 360 ms (lever minus standard) and rest at 560 ms. The build stops if a token moves and the order no longer holds (the assert under `LEVER_LINKS_AT`).
- **The links' origin** sits in a style of the lever's own (`LEVER_CSS`), after the player's shared style, so the hinge's plate keeps its style byte for byte.
- **The still view:** "First frame, 0 ms" (the lever alone at 112 percent, in a dashed square that marks the field), "Links drawn, 440 ms" (the lever and its six links), "Last frame, 560 ms" (the master). A still now leaves out the parts its frame does not show, so the plate is 24 bytes lighter than it was.
- **Reduced motion:** every duration token is 0 ms, so each start is 0 and Play shows the master at once, as before.
- **Run:** the identity chain (`stage_a_identity_build.py`) then `stage_c_ch17_build.py`, under the lock, with the five files D4-222 names copied first and put back after the chain (`a2/EM/tools/idchain.sh`).
- **Moved, by a hash of 1,766 output files before and after:** `chapters/17-motion-and-states.json` (the extra's caption), `specimens/manifest-identity.json` (the plate's alt, caption and notes) and `specimens/s-17-lever-correct.html`. Nothing else.
- **Words I wrote, for the editor to read** (the finding says the still views, alts and step lists follow): the plate's caption, "Live, at rest on the lockmark’s masters, the 48 px master at 48 px and the display master at 120 px. Press Play, and the lever lands first, at bottom right. Its links then draw out from it and the eight nodes land together, coming to rest on the master again at 560 ms."; the three stills' lines and the four steps (in `s_17_lever_correct()`); the status word "First frame: the red lever alone, at bottom right."; the alt.
- **For the design director's look:** at 280 ms the top link's right half and the left link's lower half stand apart from the square that grows at the lever's corner, since all six links draw at once from their right ends and feet. That is the form the fresh-eyes sketch drew (`B31-Lever-Stills-*`). A contact sheet of my frames at 0, 140, 280, 420, 559.9 and 560 ms on both grounds: `a2/EM/lever/lever-sheet.png`.

## Contracts

(none yet)

## Requests

(none yet)

## Routine calls

(none yet)

## Measures

- B31 (FE7-03): the lever's new order, its player, stills and step list: +18 bytes in 3 changed file(s) of 3 named (EM)

## Moved exports

(none yet)

## Not made

| Code | Source | Where | What is wrong | Suggested fix | Why not made | Status |
|---|---|---|---|---|---|---|

## Tested

- **The lever player in a built guide** (`a2/EM/guide-b31.html`, built under the lock from this tree; `a2/EM/tools/lever_test.cjs`, Chromium at 1440 px, 1x): 25 of 25 checks pass. Read from the page: lever 0 ms, links 240 ms, nodes 360 ms, each 200 ms with `cubic-bezier(0, 0, 0.2, 1)`, at both sizes on both grounds. At 0 ms the lever alone at scale 1.12; at 140 ms still landing, alone; at 280 ms the lever at rest, each horizontal link ending at its right end and each vertical link at its foot, no node; at 420 ms the nodes landing. At the end the player shows the end layer, and all four cells equal their captures at rest byte for byte. Play again, Pause, then Reset returns to the master and Reset goes unavailable. Under `prefers-reduced-motion: reduce`, Play shows the last frame at once with no animation running, and the cell equals the master's capture byte for byte.
- **The identity chain's side effects:** the five files D4-222 names were put back from copies taken before each run; the hash comparison shows each equal to its bytes before.

## Not tested

(none yet)
