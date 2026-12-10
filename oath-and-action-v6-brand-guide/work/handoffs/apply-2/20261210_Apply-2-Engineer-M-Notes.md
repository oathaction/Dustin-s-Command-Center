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

### B31, the editor's rows and the design director's Spec 8 (16:10 to 16:20 UTC)

- `stage_c_ch17_build.py` holds the editor's M1 (the lever's sentence), M3 (the hinge in a video), M4 (the Lever row, each figure from the tokens), M5 (Rule 17.6's row "In a video"), M6 (the introduction's sentence) and M7 (Rule 17.2's row "In a video"; the rate is the research lead's row 5.8, confirmed). The six frame counts come from the tokens at 30 frames a second (`frames()`), so the row follows a token that moves.
- Spec 8.2: the still view's middle frame is now "Links drawing, 360 ms", the instant before the nodes show, each link at 90 percent of its length from the lever's side. The 90 percent is worked out from the enter easing token at 120 of its 200 ms (`_eased()`), 0.902.

### FE7-15, FE7-16 and FE7-12 in the kit (proved in a scratch build at 16:14 UTC; the real build waits its turn at the browser gate)

- **FE7-15.** `specs/a38-video-frames.json`, view `1080-s04-short`, `band.from_ink` 16 to 38. On the export the last row's figures end at y 891 and the band's first row is y 932: 40 rows of Newsprint between them, where today has 19.5. The build measures from the label's box (y 894.7), which is why the content file says 38. The browser sets the band's edge on the layout page's whole pixel, so row 932 is a blend and row 933 the first full row of Charcoal; the two crisp places are y 930 (38 px) and y 960.
- **FE7-16.** Same file, view `1080-host`: `name_plate.x` 120 to 88 with `hang: 32`. The plate's words now start at x 120, the captions' edge. `video-frame.mjs` lets a name plate's box hang left of the words' safe area by the figure its view names (`np_hang`), as a caption's box hangs; its words are still held to the safe area word by word.
- **FE7-12.** `video-frame.mjs` writes two more kinds of file for a `dd4` content file: a view's `clean_name` (the same frame with no caption drawn) and the content file's `overlays` (one part of a view alone on a clear ground at the frame's size). A38 now names six clean frames and five overlays (below). Each is drawn on a page of its own after its view's page closes, so no export that stood before is drawn any other way than it was. Each is proved on its pixels inside the build: a clean frame equals its captioned frame outside the caption's box (0 pixels differ in all six) and is one flat color inside it; an overlay is the frame's size, clear outside its part's box and drawn inside it. `check-dimensions.py` reads both kinds too (an `alpha` entry has an alpha channel, some of it clear and some drawn; a `clean_of` entry is the size of the captioned frame it names), with four new cases in its self-test.
- **New exports, dated 20261210** (the content file's `new_export_date`; `--date` still overrides): `Video-Title-Frame-Clean-1920x1080`, `Video-Title-Frame-Clean-1080x1920`, `Video-Frame-S04-Title-Safe-Width-Clean-1920x1080`, `Video-Frame-S04-Vertical-Short-Source-Line-Clean-1080x1920`, `Video-End-Frame-Clean-1920x1080`, `Video-End-Frame-Clean-1080x1920`, `Video-Overlay-Name-Plate-1920x1080`, `Video-Overlay-Name-Plate-1080x1920`, `Video-Overlay-Caption-Band-1920x1080`, `Video-Overlay-Caption-Band-1080x1920`, `Video-Overlay-L8-1920x1080`.
- **The chart's build states (FE7-01), the code alone so far.** `chart_build(svg, spec, order, n)` in `video-frame.mjs` returns the chart kit's drawing with the first n rows built in the voice's order. A row not yet built leaves out its later dot, the line between its dots, the later figure, the row's words and the later year's name; every element kept is the kit's own string in its place, and with every row built the string is the kit's unchanged. Tested on S04 at 720, 408 and 286 px, five states each (`a2/EM/tools/build_states_test.mjs`). No frame uses it yet.

## Contracts

- **The manifest's new keys, for chapter 23's generator and any reader of the manifest.** A clean frame's entry carries `clean_of` (the captioned file's name) and no `view`; an overlay's carries `alpha: true`, `layer` (`name-plate`, `band` or `sign`), `layer_of` and no `view`. Neither carries `overlay`, which still means a safe-areas twin, so `s23_files()` lists the eleven new files and `export_of()` still returns the captioned frame for a view.
- **A content file's new keys** (`renderers/video-frame.mjs`, its header): a view's `clean_name` and `name_plate.hang`; the file's `overlays` and `new_export_date`.

## Requests

- **For the main session: the kit's safe-areas twin of a wide chart frame is not steady under load.** Twice in eight builds a twin drawn at scale 2.4 came out with 18 pixels changed by 3 levels or fewer, all inside x 1,808 to 1,852, y 26 to 45, on L8: A38's `…Title-Safe-Width-Safe-Areas-1920x1080.png` in a scratch build, and A21's `20261124_Video-Frame-S04-Storyboard-0-30-Safe-Areas-1920x1080.png` in my real build at 16:22 UTC. A21 is not touched by any code I added. I built A21 again at 16:24 UTC and all seven of its exports equal the start commit's byte for byte. Both times two other browsers were open and the load stood over 2. If the closing run shows a moved twin with that box, build its application again before reading it as a change. A register row is under Not made.
- **For the accessibility lead: the wide end frame's place line against AL-55.** DR-466 and the design director's Spec 7.2 set it at 40 px. AL-55's table asks 64 px or more for every word on a 1,920 by 1,080 title or end frame, "13 px in a 390 px player in the feed"; at 40 px the line plays at 8.1 px there. I build it at 40 px as approved, and the kit's check holds the place line to the floor for other words (40 px wide, 36 px upright), with every other end-frame word still at 64. At 64 px the line takes two lines of the 1,008 px column and the tagline ends about 96 px past the limit for words, so it does not fit beside today's step. Please rule in your check.
- **For the editor: three places where the upright cue list does not pass the kit, found by building it at 16:45 UTC** (a scratch build of A38 with your set 3 as its words; the wide list passes whole, and both lists read 172 spoken words, 158.8 a minute). I have not changed a word or a time.
  1. Cue 1, "Dustin Cathcart: / Which age groups", 0:00.0 to 0:01.6: 33 characters in 1.6 seconds is 20.6 characters a second, over the kit's standing 20. The kit counts the cue's words as one run, with a space where the line breaks and the speaker's name included, as `check-dimensions.py` has since chat 14. It needs 1.65 seconds.
  2. Cue 25, "on jobs, housing / and schooling.", 0:54.5 to 0:56.0: 31 characters in 1.5 seconds is 20.7 a second. It needs 1.55 seconds.
  3. Cue 26's second line, "American Community Survey": 25 characters, and it draws 665.8 px wide at 47 px, 5.8 px over the 660 px a caption line holds (the main session's ruling 2; Spec 9.2). Its capitals and its m's are wide.
- **For the editor: Rule 16.11's Lines row (M21) says "about 27"**, and the main session's ruling of 16:36 UTC sets 26 for the row and the check. I hold M21 until you amend it. The kit's check for the upright cut is set at 26 characters and 660 px.
- **For the editor: words I need, each a place the build will fault or go stale without them.**
  1. Rule 16.10's `correct_alt`. The storyboard's 0:50 cell becomes the host with a caption (Spec 9.4), where the alt says "the step at 0:50".
  2. Rule 16.13's `correct_alt` ("a Charcoal poster") and its Poster row ("on a dark surface, a 1 px Stone edge"), since the poster takes the Newsprint scheme with a 1 px edge on every surface.
  3. The storyboard's two chart frames' alts (`R['16.10']['frame_alts']`): each now holds the video's question above the chart, and the 0:08 frame shows one row built. The kit faults a frame whose alt lacks a word the frame draws.
  4. A38's frame alts in chapter 23 for the wide chart frame (the question), both end frames (the place line; the wordmark on the upright one) and both host frames (the plate's new words).
  5. The caption under the storyboard's 0:50 cell after the trim. I set the design director's "The Bureau that ran this survey" until your cue list lands.
  6. From the design director's Spec 7.2: the hinge plays on the upright end frame alone, since the wide frame takes no wordmark. Your M3 and M5, which I typed as given, say "on the end frame".
- **For the editor (words I wrote that a reader can meet).** The manifest's two notes: "The frame for the edit, with no caption drawn. The captioned frame shows where the player’s captions land." and "<The name plate | The Charcoal caption band | L8, the monogram, on its Newsprint tab> alone on a clear ground at the frame’s size, to lay over footage." The lever's still view: "Links drawing, 360 ms: The lever at its true size and each of the six links drawn 90 percent of its length from the lever’s side. The eight nodes land next."

## Routine calls

- D5-xxx | The Charcoal band's overlay is the full band a title frame draws (y 848 to the foot on the wide frame, y 960 to 1,248 on the upright one), cut from the title frame | The host frame's band is fitted to one caption's words, so it cannot serve another line; the full band is the ground Rule 16.11 sets for a burned-in caption
- D5-xxx | L8's overlay is the host frame's L8, on its Newsprint tab, and the upright cut has no L8 overlay | Over footage L8 needs the tab the host frame gives it; an upright frame carries no L8 (DR-382)
- D5-xxx | A new export of A38 takes 20261210 through a `new_export_date` key in its content file; the 28 files that stood keep 20261201 and 20261124 | Brief rule 10; the kit's `stem()` gives every file of a content file one date
- D5-xxx | A clean frame's and an overlay's manifest entries carry no `view` key | `export_of()` in chapter 23's generator takes the first entry of a view, and it must stay the captioned frame its plates place
- D5-xxx | The lever's stills leave out the parts their frames do not show, where today's "Links drawn" still carried the whole master with two parts hidden | The first frame now draws the lever, so the still view would have grown by 2,588 bytes; it is 24 bytes lighter instead
- D5-xxx | The lever's links' new origin sits in a style of the lever's own, after the shared player style | The hinge's plate shares that style, and the hinge takes no change

## Measures

- B31 (FE7-03): the lever's new order, its player, stills and step list: +18 bytes in 3 changed file(s) of 3 named (EM)

## Moved exports

(none yet)

## Not made

| Code | Source | Where | What is wrong | Suggested fix | Why not made | Status |
|---|---|---|---|---|---|---|
| EM2-1 | Engineer M, Apply 2, two builds on December 10, 2026 | `work/build/app-kit/renderers/video-frame.mjs`, the safe-areas twin's capture in `build()`; any view at scale 2.4 that carries L8 | Under load the twin's second capture of the page can draw L8 with 18 pixels 3 levels or fewer apart from its usual drawing, so a build can report a moved export where nothing changed | Capture each twin on a page of its own, loaded fresh with the overlay in its markup, as the new clean frames are, and prove all twins byte for byte before and after | No decision names the twins' capture, and the change would touch every twin's drawing path | Open |

## Tested

- **The lever player in a built guide** (`a2/EM/guide-b31.html`, built under the lock from this tree; `a2/EM/tools/lever_test.cjs`, Chromium at 1440 px, 1x): 25 of 25 checks pass. Read from the page: lever 0 ms, links 240 ms, nodes 360 ms, each 200 ms with `cubic-bezier(0, 0, 0.2, 1)`, at both sizes on both grounds. At 0 ms the lever alone at scale 1.12; at 140 ms still landing, alone; at 280 ms the lever at rest, each horizontal link ending at its right end and each vertical link at its foot, no node; at 420 ms the nodes landing. At the end the player shows the end layer, and all four cells equal their captures at rest byte for byte. Play again, Pause, then Reset returns to the master and Reset goes unavailable. Under `prefers-reduced-motion: reduce`, Play shows the last frame at once with no animation running, and the cell equals the master's capture byte for byte.
- **The identity chain's side effects:** the five files D4-222 names were put back from copies taken before each run; the hash comparison shows each equal to its bytes before.

## Not tested

(none yet)
