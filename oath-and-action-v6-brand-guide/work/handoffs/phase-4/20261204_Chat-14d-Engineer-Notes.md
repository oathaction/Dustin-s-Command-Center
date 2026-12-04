# Chat 14d: the engineer's notes (board 2's apply pass, brief section 3.3)

Written December 4, 2026 by the engineer (oa-engineer), from 18:59 UTC, under `work/handoffs/phase-4/20261204_Chat-14d-Brief.md`.
Scratch: `/tmp/claude-0/s/047358340150/scratchpad/c14d/engineer/`.

## Where I am

- 18:59 UTC: reading the brief, the role file, the kit's README and the contracts. No file changed yet.
- 19:10 UTC (clock read 19:10:32): item 1's chart kit part done (default folder, W4, W5b, check, exports, chapter 14's log). Next: A36's cut, `geometricPrecision`, forced colors, then A21's and A38's drawing in `renderers/video-frame.mjs`. A34 and A36 build once the editor's `_S95_SIGN` lands in `phase4_ch23_build.py` (item 12).
- 19:28 UTC (clock read 19:28:41): A36's cut, `geometricPrecision` and forced colors are in; A21's and A38's drawings are in `video-frame.mjs`, `kit-frame.mjs` and the two specs, built in scratch only (0 faults each, not yet into the repository). A21's "Contracts" below are written for the editor. Next: the legend lines (item 4, contract L3, R1's three views joined at the main session's word), which need one line in `oa-app.mjs` (routine call below); then A21's repository build for E5.
- 19:39 UTC (clock read 19:39:21): items 1, 4, 5, 6 and 7 are done. A21 is built into the repository with stand-in words (item 2). A38 is drawn and its manifest notes are in (items 3 and 8). A38's and A40's repository build waits on R2, and A21's words wait on the editor's item 5. The final rebuild (item 9) waits on the main session's word. I ran no generator.
- 20:16 UTC (clock read 20:16:29): the main session's last turn (20:04 UTC) is done:
  - A21 and chapter 16's generator;
  - A38 and A40, with version A's two files removed;
  - item 9's run orders;
  - the checks and the strict build;
  - the answer on chapter 05.
  Every item is in "Done". Nothing was committed.

## Routine calls

- D4-1064 | The forced-colors rule goes in `lib.mjs`'s `PLATE_CSS`, the one style the guide's frames and no export carry | DR-389 asks it wherever the kit styles `.oa-app-art`; `export_page()` does not load `PLATE_CSS`, so no export can change, and every plate restales as the brief foresees (item 6)
- D4-1065 | `geometricPrecision` goes in `lib.mjs`'s `PLATE_CSS` beside the forced-colors rule, as `.oa-app-scale [data-oa-sign-off][shape-rendering=crispEdges]{shape-rendering:geometricPrecision}`, and the lockmark's `shape-rendering="crispEdges"` attribute stays (corrected 19:28 UTC; I first planned it in the renderers' own style) | A CSS property beats the presentation attribute, so the guide's scaled frames draw the lockmark smooth while every export, drawn at true pixels with no `PLATE_CSS`, keeps its bytes (DR-383, "its exports unchanged"); A09's is the one plate whose sign-off still carries `crispEdges` (chapters 22 and 23 already rewrite it, BR-1); the forced-colors edit restales every plate already, so one shared file takes both
- D4-1066 | The baseline for "the same bytes" is commit `000bb90f` (chat 14d's opening, before any owner's edit), read with `git show`, never by checking files out | The main session snapshots the owners' work in progress as commits during the pass, so `HEAD` is not the approved state
- D4-1067 | A21's spec sets `keys: true` and gives each view its layers as `[key, box, kind]` and its `caption_zone`; `render()` builds DQ-4's layers from them and the build keys them with chapter 23's `key_layers()`, as A38's are | One numbering rule for both video applications (DR-381); A21's chips (`overlay_label`, `basis_key`, and the generator's `safe_labels`, which the kit no longer reads) leave, and the export names and A21's switches stay
- D4-1068 | A21's legend words come from the generator's `legend.<key>` (`--page-words A21`); until they land, the kit sets A38's stand-in words for the same rows and lists each under the plate's `composed` | The brief puts A21's words in chapter 16's generator (the editor's item 5); a stand-in never passes as written
- D4-1069 | Where a view gives `caption_zone`, the build judges the captions by that zone alone, and every other word and part must stay out of it, as A38's checks do | The captions' paragraph box spans the safe width and met the watermark box on A21's landscape frames, while the captions' ink sits inside the zone
- D4-1070 | `key_layers()` gains `edge_slide`: after the corners, a key may slide along its own layer's edges, centred on the line, clear of every other layer's line, before the grid search; only the video frames ask for it | CD2-S2 asks key 2 nearer the caption zone it keys. It also moves A38's keys 1 and 3 on some landscape frames from grid places to their own edges; A38's exports are named (DR-373, DR-380, DR-382), so the move is allowed
- D4-1071 | `dd4_marks()` counts a caption band narrower than 90 percent of the frame as a mark the keys avoid | Without it, key 2 on the host frames sat on the fitted caption band
- D4-1072 | On a landscape frame the controls' key (key 3) has no place clear of every other line, and takes DQ-4's fallback at the lower right, as A38's `1920-s04` key 3 does | The band is 108 px deep, the key 155 px at 13.2 px drawn, and the band's top is the caption zone's foot; a smaller key would fall under DQ-4's drawn floor
- D4-1073 | The legend lines (contract L3) take one edit in `oa-app.mjs`: `write_plate()` passes a view's `lines` into the plate as it passes `legend` (a shared file, said here before the edit) | `write_plate()` keeps only the view keys it names, so without it L3c's record cannot reach the generators; every plate restales on this pass already (`lib.mjs`), so the edit adds no rebuild
- D4-1074 | The legend lines need no edit to `est_tag()` or to the renderers that call it: `build_views()` in `kit-frame.mjs` blanks each note in the guide's frame only, keeping the note's box at its measured width and height, and proves every other element of the frame sits where the export draws it | The exports and their HTML pages keep their markup and bytes (L3b) with no branch in eleven call sites, and A32, A33 and A37 (R1's three) join by the editor's words alone

## Contracts

### A21's frames (DR-381, DR-382), for the editor's alts and legend (item 5) and the design director's plates (item 4)

Each frame is on Newsprint. Chart S04 is the chart kit's own drawing, with no title, measure line or notes on the frame (DD12b-R1): the scale's ends 40 and 80% with 50, 60 and 70 between; four rows, 18 to 24, 25 to 44, 45 to 64 and 65 and over, each with its 2024 dot (filled, its figure bold) and its 2020 dot (open), and the row's words at the right (Down 3.7 points; Down 2.4 points; Too close to call (−1.0); No clear change (+0.2)); "2024" and "2020" under the first row's dots. The figures: 47.7 and 51.4; 60.2 and 62.6; 70.0 and 71.0; 74.7 and 74.5. The source line is S04's `source_line`, whole. Nothing else is printed on any frame.

1. **`1080-light`**, 1,080 by 1,920, at 0:08 (exports `20261124_Video-Frame-S04-Vertical-1080x1920.png` and, with the safe areas, `…-Safe-Areas-1080x1920.png`).
   - S04 at 408 px, scale 1.875: 765 px wide from x 120, y 288 to 800, inside `video.vertical_shared`'s shared zone (288 px in at the top, 192 at the right, 672 at the foot, 120 at the left: the box x 120 to 888, y 288 to 1,248).
   - A Charcoal band the frame's full width, y 797 to 1,248. In it, the source line whole, left-aligned from x 120, 660 px wide, in eight lines (y 821 to 1,089); under it the caption's two lines, left-aligned in the caption zone (x 120 to 780, y 1,128 to 1,248): `R['16.11']['lines']`.
   - No L8 (DR-382).
   - With the safe areas: key 1, the shared zone (a dashed edge; its key above the box's top left); key 2, TikTok's buttons (a hatched box, x 780 to 960, y 840 to 1,260; its key inside the box's top); key 3, the caption zone (a hatched box; its key under the box's left end). The legend under the frame reads 1 to 3.
2. **`1080-light-misheard`**: the same frame with the automatic caption, `R['16.11']['bad_lines']` ("Citizens 18 to 24 reported voting / at 47.7 percent, down 37 points"). One export, `20261124_Video-Frame-S04-Vertical-Misheard-Caption-1080x1920.png`, with no safe-areas file; a plate that shows its switch draws the same three keys.
3. **`1920-light-chart`**, 1,920 by 1,080, at 0:08 (exports `20261124_Video-Frame-S04-Storyboard-0-08-1920x1080.png` and `…-Safe-Areas-1920x1080.png`).
   - S04 at 720 px, scale 2.4: 1,728 px wide across EBU R 95's graphics-safe box, x 96 to 1,824, y 54 to 536, as A38's `1920-s04` draws it.
   - The source line under it on Newsprint, 24 px below the chart, from x 96, in four lines (y 544 to 717).
   - A Charcoal band the frame's full width from y 848 to the foot; in it the caption's two lines centred, at 40 px: the 0:08 caption ("Citizens 18 to 24 reported voting / at 47.7 percent, down 3.7 points").
   - L8 at the top right, 96 px wide, 24 px in from the right side, from y 18 (its ink ends at y 52.6, above the graphics-safe box).
   - With the safe areas: key 1, the title-safe box (a dashed edge; its key on the box's right edge); key 2, the caption zone (x 96 to 1,824, y 848 to 972, hatched; its key at the zone's top left); key 3, the player's controls (the bottom 108 px, hatched; its key at the lower right); key 4, YouTube's watermark (192 by 192 px at the lower right of the title-safe box, hatched; its key left of the box). The legend reads 1 to 4.
4. **`1920-light-gap`**, at 0:30 (exports `20261124_Video-Frame-S04-Storyboard-0-30-1920x1080.png` and its safe-areas file): the same drawing, with the 0:30 caption ("So the gap between the youngest and the oldest / grew from 23 points to 27.").

The words the kit reads from `phase4_ch16_build.py --page-words A21`:
- `legend`, a new object: one line in DQ-4's form for each key, `shared_safe`, `tiktok_buttons`, `caption_zone_vertical` (the upright frames), and `title_safe`, `caption_zone_landscape`, `controls`, `watermark` (the landscape frames). A38's legend in `phase4_ch23_build.py` is the model. Until they land, the kit sets A38's words for the same rows (in `video-frame.mjs`, `SAID.legend`) and lists all seven as composed.
- `frames.<view>.alt` as today. The generator's composed alt still says "L8 in its top right corner" on all four frames; the two upright frames no longer draw it, and the landscape ones draw it from y 18.
- `switch` as today. `safe_labels` is no longer read.

### A38's alts (DR-382, DR-393), for the editor

The kit's composed alts for `1920-s04` and `1080-s04-short` are stand-ins until `frames.<view>.alt` lands. They now drop L8 on the upright frames and call them "upright frames". Version A, `1080-s04-whole`, has left the spec. Its view leaves the plate, and its two files leave the exports folder and the manifest, at A38's build into the repository (item 8).

## Done

1. **The chart kit (DR-386), its first part.**
   - `work/build/chart-kit/oa-chart.mjs`: the default `--out` is `path.join(process.env.TMPDIR || os.tmpdir(), 'oa-chart-out')` (comment `// DR-386`), `os` imported; the `figure` command's "no --out" test reads the same constant.
   - `specs/s17.json` `title`: W4, typed from the chat 14c editor's notes after the evidence reader's E2 PASS (19:06 UTC).
   - `specs/s95.json` `labels.card_source` and `card.post`: W5b, typed after E1 PASS; the post grows from 267 to 635 characters.
   - `oa-chart.mjs check s17 s95` (with its sweep), under the lock: PASS, 0 faults each. `oa-chart.mjs build s17 s95` into the new default, `$TMPDIR/oa-chart-out`: PASS, 0 faults, 4 drawings each; S95's card line sets in three lines on both crops.
   - `phase3_ch14_build.py` under the lock: 0 faults, 1 file written, `work/build/guide/entries/14-example-log.json`, whose S17 row now quotes W4 (the one line that moved). `s-14-s95.html` kept its bytes (the guide's hook draws the chart from the spec at build time).
   - 19:34 UTC, after the editor's `_S95_SIGN` (item 12): chapter 23's S95 build, `oa-chart.mjs build s95 --grounds newsprint --no-sweep --out $TMPDIR/oa-chart-s95` (PASS, 51 rows, 2 drawings, 0 faults), then `oa-app.mjs build A30 A31 A32 A33 A34 A35 A36 A37` under the lock: 0 faults. A34's two files change (DR-386, W5b's line on the card).
7. **A36 (DR-386).** `renderers/social.mjs` `app_a36()`: the cut is `/Every state’s rate:.*?\.(?= Chart:)/`, so it runs to the credit and keeps the sentence W5b adds after "Table 7.". The kit's fit check holds it: the story's source line sets in three lines, y 1,108 to 1,246, inside the 1,248 px foot, 0 faults. `20261128_Instagram-Story-Imprisonment-Rates-1080x1920.png` changes (DR-386).
6. **Forced colors (DR-389).** `lib.mjs` `PLATE_CSS`: `.oa-app-art{forced-color-adjust:none}`. No export loads `PLATE_CSS`, and every plate restales.
5. **A01 (DR-383).** `PLATE_CSS` also holds `.oa-app-scale [data-oa-sign-off][shape-rendering=crispEdges]{shape-rendering:geometricPrecision}`, which covers `social-post.mjs` and `share-image.mjs` in every scaled frame. The exports keep `crispEdges`. A01 was rebuilt at 19:37 UTC after the editor handed back its spec (`source` and `alt`, DR-383's words): 0 faults. `20261121_Studio-Sample-Instagram-Portrait-1080x1350.png` changes, as DR-383 names.
4. **The legend lines (DR-378, contract L3, with R1's three views).**
   - `renderers/kit-frame.mjs` `build_views()` reads `PAGES[aid]['legend_lines']` from the generator whose entry the application records. For each view with lines it:
     - measures each note (`est_tag`'s paragraph) on the capture page;
     - writes the guide's frame with each note's box kept at that width and height, with no words and no ink (`data-oa-legend-line="n"`);
     - lays that frame out again and compares every element's box with the export's, to 0.01 px;
     - adds `lines` to the plate's view record.
   - It faults on a count that differs (L3d), on a note box that moves, on a note that keeps words, and on lines for a view the application does not draw or frame. A test run with a preload that gave A23 two lines and a missing view raised both faults.
   - `oa-app.mjs` `write_plate()` passes `lines` (routine call). `renderers/social.mjs`: A32's words record gains `A32`, its own entry. Until now its plate recorded A30's, A33's and A35's entries but not its own, so its tags, alts and lines were outside its words hash.
   - `est_tag()` and its eleven call sites are unchanged.
   - Built into the repository under the lock: chapter 22's run order at 19:36 UTC (A22 to A29) and A39, A41 and A43 at 19:36 UTC, each 0 faults. The 20 lines sit in 11 views' records:

     | Application | Views (lines) |
     |---|---|
     | A23 | `header-1440` (1) |
     | A26 | `390-opener` (1), `1440-screen` (1) |
     | A28 | `1440` (1) |
     | A32 | `profile-1440` (2) |
     | A33 | `linkedin-feed` (2) |
     | A37 | `linkedin-card` (3) |
     | A39 | `banner-devices` (3), `channel-1440` (2) |
     | A41 | `company-1440` (2), `personal-1440` (2) |

   - Each of these frames holds its blank boxes and no note words.
   - Every other view's markup is identical to the baseline plate's. A32 is the exception: both of its views draw S95's card in the grid, so W5b's line reaches them (DR-386; A32 writes no export).
2. **A21 (DR-381, DR-382).**
   - `renderers/video-frame.mjs`, `renderers/kit-frame.mjs` (`edge_slide`) and `specs/a21-video-s04.json` hold the routine calls above. Built into the repository at 19:37 UTC under the lock, so E5 can read it: 0 faults, 4 views, 7 files changed (all A21's, DR-381 and DR-382).
   - The plate holds each view's legend, its keys and the newsprint art class, with L8 on the landscape views only.
   - 20:04 UTC, after the editor's item 5: A21 again under the lock, then `phase4_ch16_build.py`. The kit read the generator's `legend` (seven keys) and the four `frames.<view>.alt`, so nothing is composed.
     - The plate's four legends and alts are the editor's words.
     - The seven PNGs kept the 19:37 bytes, since the keys draw numerals only.
     - The manifest's two safe-areas entries took the new legend words.
     - `s-16-11-correct` and `s-16-11-failure` now print the legend. They are the only specimens the generator moved.
3. **A38 (DR-373, DR-380, DR-382, DR-390, DR-393).**
   - In `specs/a38-video-frames.json` and `renderers/video-frame.mjs`, at 0 faults:
     - L8 is off the upright frames and from y 18 on the landscape ones;
     - version A's view is gone;
     - key 2 is placed by the edge slide;
     - the caption files hold the source as spoken, with no whole-line note.
   - The editor's item 9 is in: `dd4_alt()` quotes the caption as it shows and closes the sentence after the quotation, adding no period of its own.
   - 20:05 UTC, once Rule 23.13's plate named version B: `oa-app.mjs build A38 A40` under the lock, 0 faults.
     - The 19:41 run (D4-1020) had already written A38's 21 files with these same bytes, so nothing in the exports moved.
     - A40's plate changed and its exports did not: its `profile-390` view places A38's upright title frame, which no longer draws L8 (DR-382).
8. **The manifest (DR-390, DR-393).** `1080-s04-short` carries the editor's two notes, `note` and `overlay_note`, in place of `board2`. `video-frame.mjs` writes `overlay_note` on the safe-areas file's entry.
   - Version A's two files were removed with `rm` at 20:05 UTC (DR-393):
     - `20261201_Video-Frame-S04-Vertical-Whole-Source-Line-1080x1920.png`
     - `20261201_Video-Frame-S04-Vertical-Whole-Source-Line-Safe-Areas-1080x1920.png`
   - The manifest names neither file. It lists 152 files in 188 entries (194 before: the five rows and the safe-areas entry of version A went), and every file it lists is on disk.
   - Two old board scripts still name version A's files, and nothing in the guide's build reads them: `scripts/phase-4/board2_build.py` and `chat_14_progress_build.py`.
9. **The final rebuild.**
   - 20:05 to 20:10 UTC, by `/tmp/claude-0/s/047358340150/scratchpad/c14d/engineer/final/run_final.sh`. Each command ran under the lock, and each kit process waited for "OK to open one". Every step exited 0, in this order:
     1. chapter 16: generator, `build A21`, generator;
     2. chapter 20: generator, `build A04 … A10`, generator;
     3. chapter 21: generator, `build A11 … A20`, generator (atlas test: 1,408 pass, 0 fail);
     4. chapter 22: generator, `build A22 A23 A25 … A29`, generator;
     5. chapter 23: generator, S95's chart kit build, `build A30 … A37`, `build A38 A39 A40 A41 A43`, generator;
     6. chapter 20's generator last of all (DD14d-2).
   - Every kit view had 0 faults, and nothing was staged. Chapters 22 and 23 had 0 waiting and 0 not placed.
   - What the rebuild moved, beyond the earlier builds:
     - the plates of A04 to A20 and `atlas-test.json` (their recorded inputs, and markup only by `PLATE_CSS`);
     - A40's plate (item 3);
     - the hash records in four specimen manifests: `manifest-web`, `-atlas`, `-newsletter` and `-social`.
   - No chapter file or specimen fragment of chapters 20 to 23 moved in this run.
   - Since `cd0e7d3b`, `s-16-11-correct` and `s-16-11-failure` are the only fragments that changed (item 2).
10. **The main session's question on chapter 05 (247,591 bytes against 248,527).**
   - Chapter 05's files did not move: neither `05-color.json` nor any `s-05-*` fragment changed. What moved is a merged style at the head of chapter 05's section, written by C1's step 3a (DR-331, `work/build/scripts/phase-4/weight/c1.py`), not by any generator. That block is `@scope (…){@media (max-width:47.99em){.sx-inset{padding-inline:…}}}`, the phone inset every plate carries, drawn once where it first appears.
   - Its scope list lost 27 specimens: `s-16-11-failure`, eight of chapter 22's and eighteen of chapter 23's. Each entry is about 35 bytes, so the list is 936 bytes shorter. Chapter 20's merged `.sx-w` block lost 868 bytes the same way.
   - The cause is the design director's legend under Rule 16.11's plates (item 4, DR-381). It brings the numbered legend's `.sx-lg` style, the same body chapters 22 and 23 carry, into chapter 16. Merged at its new first place, chapter 16, that block would come before the `.sx-w` block those plates merge into chapter 20. Their scoped rules would then run in another order. So C1's cascade check keeps all 29 of these specimens' blocks whole and in place: the 27 above, `s-07-2-failure` and `s-07-3-failure`, the two kept before.
   - The rendering is the same: the rule's body and its reach did not change, only where it is written.
   - It is covered as a by-product of DR-381, the answer that puts the legend in chapter 16. No answer names the cost, which is in "Not fixed".

## Requests

- R1 | Editor (your R-4) | A21's frames are under "Contracts" (19:28 UTC). The kit reads a new `legend` object from `--page-words A21`, with seven keys.
- R3 | Design director (L4) | The plates now carry `lines` for the 11 views (19:36 UTC): A23, A26 and A28 in chapter 22's run order; A32, A33 and A37 in chapter 23's first batch; A39 and A41 in its second. Each frame leaves its note boxes blank. The generators have not run since, so the strict build lists PR-S5 notices for chapters 22 and 23.
- R4 | Evidence reader (E5) | A21 is rebuilt in the repository (19:37 UTC). Its seven files are in `work/build/exports/phase-4/`, and the scratch facts are in `/tmp/claude-0/s/047358340150/scratchpad/c14d/engineer/oa-app-out/a21/facts.json`. A38's chart frames are not rebuilt in the repository yet (R2).
- 20:16 UTC: R1 to R4 are answered. The editor's legend and alts are in (R1). The design director's L4 placed the lines (R3). Snapshot `b524bd39` records the evidence reader's E5 as PASS (R4). Rule 23.13's plate places `1080-s04-short` (R2).
- R2 | Design director, `phase4_ch23_build.py` | Rule 23.13's plate still places `vrows('A38', ['1080-s04-whole'])` (line 2696). Version A leaves A38's plate at its build into the repository, so the plate needs `1080-s04-short`, as the editor's answer to your R2 says. Line 806's `1080-s04-whole` frame words and line 1843's and 1894's labels for it are no longer read by the kit. I build A38 into the repository once the plate names version B, so the generator does not lose Rule 23.13 to a `Waiting`.

## Not fixed

| Code | Source | Where | What is wrong | Suggested fix | Why not made | Status |
|---|---|---|---|---|---|---|
| NF-1 | Main session's question (item 10 above) | `work/build/scripts/phase-4/weight/c1.py` step 3a, with chapter 16's Rule 16.11 plates | C1's saving fell from 1,012,420 bytes (19:22 UTC page) to 973,332 (20:12 UTC strict build), 39,088 bytes more on the page, with nothing a reader sees. Chapter 16's two plates now hold the `.sx-lg` legend style first, so the cascade check keeps 27 later specimens' blocks whole (548 blocks dropped against 636) | Let 3a keep only the earlier holder's own block when merging would reorder a later specimen's rules, so the later specimens still merge. Or have chapter 16's two plates carry the legend style in a body of their own, so C1 groups them apart | C1 is the page build's weight step, outside the brief's items for the engineer; the page stays under the 15.5 MB line (14,697,968 bytes) | Open, for the main session |

## Tested

- Baseline strict build at 19:09 UTC, after the chart kit's edit and before any kit build: exit 1, every warning a stale plate whose input `oa-chart.mjs` changed (A04 to A08, A21, A26, A29, A32, A34, A36, A38, A40, A43; A32, A34 and A36 also `s95.json`). Each goes at its chapter's rebuild.
- Scratch builds of A21 and A38 (`--no-plates`, scratch exports) at 0 faults; the drawings checked by eye against the repository's files: A21's S04 at 2.4, the shared zone, the keys, L8 on and off; A38's host-frame key 2 on the caption zone's edge.
- Scratch build of the eight legend-line applications against a copy of the plates: 0 faults. Its 17 exports were the baseline's bytes (compared with `git show 000bb90f`).
- After the repository builds (19:34 to 19:37 UTC), exports against `000bb90f`, every file in `work/build/exports/`: 11 changed, all named in section 2, plus the manifest:
  - A01: 1 file (DR-383);
  - A21: 7 files (DR-381, DR-382);
  - A34: 2 files (DR-386);
  - A36: 1 file (DR-386).
  The manifest (compared entry by entry) changes in:
  - A21's entries: the upright files' row is now `video.vertical_shared` in place of `video.vertical`, each file's device scale changes, and the safe-areas files carry their legends;
  - A34's two alts (CB-M2);
  - its time stamp.
  A01's entry is unchanged. Every export of chapters 22 and 23 that I rebuilt and that no answer names (A22 to A33, A35, A37, A39, A41, A43) kept its bytes.
- 19:39 UTC, a scratch build of A38 after the last edits (`--no-plates`, scratch exports): 8 views, 0 faults.
  - Version B's two entries carry the editor's notes, and neither keeps `board2`.
  - No `Whole` file is written.
  - The caption files hold 37 cues, with the Illustrative NOTE and the source as spoken ("The figures come from Table A-1").
  - The two composed chart alts end “Citizens 18 to 24 reported voting”.
- `check-dimensions.py`: 194 of 194 exports pass. `tools/export_checks.py $TMPDIR/oa-app-out work/build/exports/phase-4`: 63 of 63 views pass.
- Strict build at 19:38 UTC (`--out` in scratch): exit 1. The warnings fall into two kinds, both expected until the final rebuild:
  - stale plates: chapters 20 and 21 (A04 to A20, from `lib.mjs` and `oa-app.mjs`), and A38 and A40 (their words, `lib.mjs`, `oa-app.mjs`), which wait on R2;
  - PR-S5 notices that chapters 22 and 23's specimens printed plates and the manifest from before this pass's builds, so the generators run again.
  No other fault.
- **The final rebuild (item 9)** ran from 20:05 to 20:11 UTC (`final/run_final.sh`, log `final/final.log`). Every step exited 0. The checks below ran from 20:11 to 20:16 UTC.
  - **Exports against `000bb90f`** (20:11 UTC). Every file in `work/build/exports/phase-4/` was compared with its `git show` copy.
    - The baseline holds 155 files and the folder now 153: version A's two are gone and no file is new.
    - 120 files keep their bytes. 33 changed: 32 exports, each named in section 2, and the manifest that lists them. The 32:
      - A01: 1 (DR-383);
      - A21: 7 (DR-381, DR-382);
      - A34: 2 and A36: 1 (DR-386);
      - A38: 21 (DR-373, DR-380, DR-382, DR-390). That is 16 PNGs, 4 caption files and the transcript.
    - Every other application's exports keep their bytes, every file of chapters 20 and 21 among them. A40's five keep theirs too, though its plate moved.
  - **The manifest** lists 152 files in 188 entries. It names no version A file, and every file it lists is on disk.
  - **The checks:**
    - `check-dimensions.py` (20:11 UTC): 188 of 188 exports pass, 1 of them with its waiver (D4-717).
    - `tools/export_checks.py $TMPDIR/oa-app-out work/build/exports/phase-4` (20:13 UTC): 131 of 131 views pass, 0 FAIL. Every application's facts come from this run, apart from A01's, which date from its 19:36 UTC build.
  - **Strict build**, `guide_build.py --strict --out` to scratch, ran 20:15 to 20:16 UTC: exit 0, 0 warnings and 0 stale plates.
    - Report: `strict2/guide-Build-Report.json`.
    - It prints 53 notes, all reported and none failed. They cover:
      - the four application chapters' openers over 16 KB;
      - the chart kit at 571,236 bytes against its 560,000 budget;
      - chapter 14 over its stop;
      - chapters 20 and 21 over their allocations;
      - the early warning that the projected page passes the 15.5 MB line;
      - two charts approved on board 1.
  - **Page weights** at the strict build, against the 19:09 UTC baseline build:

    | Part | Bytes now | Allocation | 19:09 UTC |
    |---|---|---|---|
    | The page | 14,697,968 | 15,500,000 line; 16,000,000 limit | 14,649,037 |
    | Chapter 16 | 288,298 | 300,000 | 285,534 |
    | Chapter 22 | 352,945 | 386,000 | 340,329 |
    | Chapter 23 | 794,022 | 875,000 | 759,343 |
    | Chapter 05 | 247,591 | 450,000 | 248,527 |
    | Chapter 20 | 786,190 | 757,000 | 787,058 |
    | Chapter 21 | 1,258,000 | 655,000 | 1,258,000 |

    Chapters 20 and 21 stood over their allocations before this pass, as they still do.
  - **Chapter 05's question:** compared the chapter 05 sections of the editor's two page builds, `editor/page/guide.html` (19:23) and `editor/page2/guide.html` (20:01), block by block, with the C1 records in their build reports (item 10).

## Not tested

- Forced colors (item 6): no page was opened in a forced-colors mode or its emulation; the rule's presence in `PLATE_CSS` is all I checked.
- `geometricPrecision` (item 5): not looked at in a scaled frame in a browser; the rule's selector matches A09's sign-off, the one plate that still carries `crispEdges`.
- The legend-line frames were not viewed by eye. The element-box comparison (0.01 px) and the word check prove the layout and the blank boxes. The design director's L5 probe of the page is not run.
- `guide_check.js` was not run, as the brief asks, and no browser probe of the built page was made.
- The final rebuild's exports were checked by bytes and by the two check tools, not by eye. I looked at A21's, A36's and A01's views before 19:40 UTC and at none since.
- C1's `--no-c1` proof page was not built to confirm the chapter 05 finding. It rests on the two pages' blocks and C1's own records.
