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
- **For EK, the masthead's form (R-A, R11), as the guide's shell builds it and as the code set will. Corrected at 18:49 UTC on the main session's ruling 3: the query is R-A's own, with no `screen and`.** The display drawing is the default; `@media (resolution: 1dppx), (-webkit-device-pixel-ratio: 1)` shows a pixel master in its place; at 16 px tall the 16 px master shows on every screen and `(min-resolution: 2dppx)` hands it to the display drawing. The main session tested in Chromium 159 that the 1x query does not match under print media or in a PDF, so the default prints. The code set's line follows when it is stable.
- **18:49 UTC, the main session's three rulings, received mid-run.** (1) An added job, C6 (DR-497) in `guide_editor_common.py`: the eight plates s-01-18, s-01-19, s-01-20 and s-02-27, correct and failure, draw their hinge headline through `amp_h()` and `.ed .hh`, H3 under 48em and the section style from 48em. Under 48em on Newsprint the `.s` drawing takes the headline's ink and no keyline; on White and Charcoal it stays red; from 48em nothing changes. Built as `HAMP_KEYLINE` reads the surface, agreeing with EM's `hinge_red()` in `stage_a_identity_s04.py`, with the red count's `data-red` looked at. Proof owed: at 1440 px the eight plates' pixels do not move; at 390 px only B's color and edge move. An alt or caption of the eight that says "red" goes under "Words for ED", unchanged by me. If anything else in chapters 01 or 02 would move, stop and write it under Requests. **State: not started.** (2) No rule row says which 48 px pillar drawing an export or a printed page takes; add nothing. (3) Print: no `screen and`; the R11 check still counts the drawings under print media.
- **`stage_b_identity_ch09.py`: ready, 18:53 UTC** (EM: the next identity chain run carries it). `glyph()` writes the 48 px switch at exactly 48 px, with whole-pixel margins read from each fit's pixel map in the pillar icons manifest (CL-019 4 and 4 px, CL-020 4 and 3, CL-021 4 and 4, CL-022 12 and 13); over 48 px the master draws alone. The editor's J25, J26, J27 and J29 are typed. The file parses, and `s_09_opener`, `s_09_1_correct`, `s_09_phone`, `s_09_2_correct` and `s_09_2_failure` draw in memory with 4, 8, 4, 8 and 4 switches. **J30 is not typed:** Rule 09.3's builders line and the alts and captions wait for the editor, who waits for the plates this chain run builds, so one more identity chain run follows J30. The chain will move these plates on purpose (B35): `s-09-opener`, `s-09-1-correct`, `s-09-phone`, `s-09-2-correct`, `s-09-2-failure`, `s-09-3-correct` (its 48 px column), with `09-pillar-icons.json`. **Of D4-222's five, `s-09-3-correct` moves on purpose; `s-09-3-failure` does not, so put it back.**
- 18:53 UTC, sources typed and parsing, no chain of mine run yet: `stage_b_ch10_build.py` (J27, J28), `stage_b_identity_ch01.py` (its notes alone; it draws through `glyph()`), `guide_editor_common.py` (the three master names; C6's floor for the eight plates, the main session's added job), `stage_a_systems_ch05.py` and `stage_a_systems_ch06.py` (the 16 px wordmark's name), `guide/code/c-18-masthead.html` and `.css` (three drawings, R-A's switch; `stage_c_ch18_build.py --check` says current, since the keys do not change).
- **For ED, three answers (your Requests 3 and 4).** (a) J26's clause stands: my 2x rule sets all 41 masters to 4.3 units at 24 px, the four pillar masters among them. (b) J27 stands: Market Power, CL-051, is the one symbol left on its own line. (c) J15's widths as built: the display master stands 217.4 px wide at 24 px tall and 144.9 px at 16 px. Your Request 3 is ruled by the main session: no row for exports or print at 48 px.
- **18:58 UTC, my three chains have each run once, under the lock, with a hash of 11,530 files before and after** (`S/a3b/ES/hashes.py`; the guide, the assets, the tokens, the phase 2 handoffs and the stage A proofs).
  - `stage_b_ch10_build.py --no-draw`: `10-symbols.json` alone moved, +186 bytes (J27, J28).
  - `guide_editor_build.py`, then `stage_b_identity_ch01.py`: 15 files moved. The eight plates of the added job (C6): `s-01-18-correct`, `s-01-18-failure`, `s-01-19-correct`, `s-01-19-failure`, `s-01-20-correct`, `s-01-20-failure`, `s-02-27-correct`, `s-02-27-failure`. **Redrawn for B35: `s-01-pillars`** (eight 48 px switches, whole-pixel margins). Redrawn for C2 by the 24 px wordmark's file name alone: `s-01-4-correct` (the White twin), `s-01-4-failure`, `s-02-23-correct`, `s-02-23-failure`, `s-02-24-correct`. `01-purpose.json` moved in one Files line. `02-voice.json` did not move.
  - The systems chain (R-F; probe, capture, final into `S/a3b/ES/systems/`): `05-color.json` in one Files line, and seven plates in the 16 px wordmark's file name: `s-05-1-correct`, `s-05-1-failure`, `s-05-3-correct`, `s-05-3-corrective`, `s-05-3-failure`, `s-06-9-correct`, `s-06-9-failure`. Chapter 07 did not move. **V46's test, with one thing to know:** the measurements file changed its render date, its browser line (Chromium 158 became 159) and five color shares of Rule 05.1's two phone pages (Newsprint 75.57 to 75.59, Charcoal 17.89 to 17.90, Stone 2.91 to 2.88 on the correct page; Charcoal 61.98 to 62.01, Stone 3.06 to 3.05 on the failure page), and the two plates' share bars follow by the same hundredths. I proved the cause: the same probe pages with the old wordmark's outline put back, captured in this container's Chromium (`S/a3b/ES/systems-old/`), give the old five figures exactly. So the redrawn wordmark moved them, since its edges on whole pixels leave fewer gray pixels for the measure to count as Stone, and the browser's version moved nothing. No word the chapter prints moved: it rounds each share to a whole number.
- 19:15 UTC, checks typed and parsing, not yet run: `guide_check.js` (`fitSwitch` with the 48 px pair and the line on each shown master; the new test `oneDrawing` for R11, with print media counted at 1440 and 390 px; 10 plants for the first and 11 for the second), `sprite_check.js` (the 48 px pattern; from 2x the reference is the master with every stroke at the switch's line). A strict build into `S/a3b/ES/guide2.html` weighs 15,652,079 bytes; its only warnings are the kit's stale plates and Rule 23.13's printed renderer, all EK's. **Half done:** a probe of the three marks at 13 widths and densities is running (`S/a3b/ES/probe_marks.cjs`, log `probe-marks-1.log`); its first three cases are right (1440 px at 1x, 1.5x, 2x). `c-18-masthead` waits for it. Still to run: the guide check's self-test, the sprite check, the pixel fit check, the likeness test, the eight plates' pixel proof (`plate_shots.cjs`, `shots_compare.py`), the search for old names.
- `stage_c_icons_promote.py`: left as November's record, unchanged. Its checks compare with git HEAD and could never pass after their own commit: before my moves they printed 5 errors, three of them that. After the moves they print 6: the two fits "missing" under their November names, by design; ids that repeat between each new fit and its file in `_archive/`, by design; and the same three. Run through `S/a3b/ES/promo_check.py`, which sets the repository's top by hand so the script's one git call is `git show`.
- **`c-18-masthead`: stable, 19:22 UTC** (EK). `c-18-masthead.html` holds three drawings in the home link, in this order: `oa-masthead-wm--24` (C2's 24 px master, 221 by 24), `oa-masthead-wm--16` (C2's 16 px master, 152 by 16) and `oa-masthead-wm--d` (the display master, `width="217.4" height="24"`, viewBox 978.31 by 108), each `role="img" aria-label="Oath &amp; Action" focusable="false" data-red="signature"`. `c-18-masthead.css` shows one, by the table in Contracts 3. `c-18-masthead.js` and the keys file did not change (`stage_c_ch18_build.py --check`: current). Proved on a strict build (`S/a3b/ES/guide2.html`) by `probe_marks.cjs`, 13 cases, all right, in `probe-marks-1.log`:
  - 1440 px at 1x, 1.5x and 2x: `--24`, then `--d` 217.39 by 24, in both live stages (803 px of room).
  - 390 px at 1x, 1.5x, 2x and 3x (358 px of room, the narrow form): `--16`, `--16`, then `--d` 144.92 by 16 from 2x.
  - 360 px at 1x, 1.25x, 1.5x and 2x: `--16` three times, then `--d`.
  - Print media at 1440 px on a 1x screen and at 390 px on a 2x screen: `--d`, one displayed of three in each stage.
  - The guide's own masthead in the same cases: `wm-24` at 1x from 390 px up and `wm-16` at 360 px; `wm-d` at 1.5x and over from 390 px up; at 360 px `wm-16` at 1.25x and 1.5x and `wm-d` 144.92 by 16 from 2x. One displayed of three in every case, the masthead 101 px tall at 1440 px and 89 px under it, as before, and no sideways scroll on screen. The colophon: the 24 px master at 1x, the smooth small master in every other case and in print. Under print media the masthead is hidden and one of its three drawings keeps a display of its own.
  - The icon line on the same page: at 1x and 1.5x every switch shows its fit and reads no line (144 at 24 px, 8 at 48 px, CL-051 once); at 2x and 3x every switch shows its master with `--oa-icon-line` 4.3 at 24 px, 5.33 at 48 px, and none on CL-051.
- **Redrawn plates, built at 19:10 UTC by EM's identity chain from my `stage_b_identity_ch09.py`, for ED (J30):** `s-09-opener`, `s-09-1-correct`, `s-09-phone`, `s-09-2-correct`, `s-09-2-failure` (every 48 px row is now the 48 px switch) and `s-09-3-correct` (its 48 px column), with `09-pillar-icons.json` (J25, J26, J27, J29 and Rule 09.3's Files line, which gains the four 48 px fits). `s-01-pillars` was built at 18:55 UTC. `s-10-4-correct` did not change: its 24 px view is the same switch as before. **All of these moved on purpose.** `s-09-3-failure` did not: the chain re-encoded its two pictures (the same pixels, by a compare of the decoded pictures), so I put it back as it was at HEAD at 19:20 UTC. `s-09-3-correct` keeps its two re-encoded pictures, pixel for pixel the same, since its 48 px column is meant to move.
- **19:38 UTC, the added job's proof (C6 in chapters 01 and 02; state: built and proved).** Each of the eight plates' stages captured from the opening build of 839c165a (`S/open/guide.html`) and from my strict build of 19:21 UTC (`S/a3b/ES/guide3.html`), at 1x, by `plate_shots.cjs` and compared by `shots_compare.py` (`S/a3b/ES/shots/`):
  - **1440 px: the same, every pixel, in all eight** (770 px wide; B is the large drawing, Pillar Red with its Charcoal edge, before and after).
  - **390 px, on the page's Newsprint: only B moves.** Every changed pixel lies inside a B's box: 214 pixels in `s-01-18-correct`, 215 in `s-01-18-failure`, 422 in `s-01-19-correct` (two B's), 206 in `s-01-19-failure`, 204 in `s-01-20-correct`, 217 in `s-01-20-failure`, 829 in `s-02-27-correct` (four), 420 in `s-02-27-failure` (two). B's color computes rgb(18, 18, 18) where it was rgb(230, 57, 70) with a Charcoal edge, and its box is the same 16.53 by 18.91 px.
  - **390 px, each stage given the dark theme: the same, every pixel, in all eight.** B stays Pillar Red with no edge, as before.
  - White was not captured: none of the eight stands on White. The short name is `initial` on White in `tokens.css`, as it is on Charcoal, so the fallback gives red there.
  - Each failure plate keeps its fault: the red second half (`s-01-18-failure`), two sides with nothing shared (`s-01-19-failure`, `s-01-20-failure`), an event first and no rule (`s-02-27-failure`). One caption speaks of "the red ampersand" (`s-01-20-failure`); it is under Words for ED.
  - Nothing else in chapters 01 or 02 moved by this job: the editor's build rewrote these eight, the five plates of C2's wordmark and `s-01-pillars`, each named above.

## Hand-overs

(the two named lines follow under Status when each is true)

## Contracts

**1. The fit switch, as built** (`work/build/guide/shell/guide-shell.css`, two lines, taken by pattern by `web-page.mjs`, `sprite_check.js` and `guide_check.js`). The first line is unchanged. The media rule is still the only rule in the file that starts `@media (min-resolution: 2dppx) {`, which is how `web-page.mjs` finds it, so no other rule may start that way.

```css
.oa-at-2x { display: none }
@media (min-resolution: 2dppx) { .oa-at-1x { display: none } .oa-at-2x { display: inline; --oa-icon-line: 4.3 } .oa-at-1x[href$="-48px"] + .oa-at-2x { --oa-icon-line: 5.33 } .oa-at-2x[href$="-cl-051"] { --oa-icon-line: initial } }
```

- Market Power's selector reads the end of the `href`. Written whole, `href="#oa-sym-cl-051"` in the stylesheet reads to the build as a drawing the page uses (`Sprites.inject` takes every `href="#oa-sym-..."` in the page), and CL-051 then entered every page's sprite. The build's self-test caught it.
- A page that copies the two lines needs the sprite's symbols as `Sprites.symbol` writes them. A master whose strokes are attributes ignores the property and keeps its own line.
- `--oa-icon-line` is set only on a switch's master. A master drawn alone at any size sets nothing and draws the file's own line, which `sprite_check.js` proves for all 125 at 48 and 128 px.

**2. The 48 px switch.** Only the four pillar icons have a 48 px fit. `check_res` (the build) and `fitSwitch` (the guide check) fault a 48 px fit that stands alone, switches to another master, draws at any size but 48 px, or belongs to no pillar icon. **Neither faults a pillar master standing alone at 48 px,** since Rule 09.3 keeps the master inside a tile, and the markup cannot tell a row from a card. After stage 2 these plates still draw a pillar master alone at 48 px: `s-10-1-correct` (CL-020 in the Civic Line's own plate, mine, left as it is) and the kit's site pages in chapter 20 (`s-20-opener`, `s-20-5-correct`, `s-20-5-failure`, `s-20-6-correct`). The kit's pages are no part of B35's list (FE2-19 names chapter 09's plates and chapter 01's figure). The design director may want to look at them beside the new row.

**3. The marks with more than one drawing** (R-A, R-B, R11, DR-500).

| Mark | Drawings, in markup order | Shown where one CSS pixel is one device pixel | Shown on every other screen, and in print |
|---|---|---|---|
| The guide's home link, `.masthead a.home` | `svg.wm.wm-24`, `svg.wm.wm-16`, `svg.wm.wm-d`, each `role="img" aria-label="Oath & Action" focusable="false"` | `wm-24`; `wm-16` under 23.25em | `wm-d` at 24 px tall, 217.4 px wide; under 23.25em, `wm-16` on screens under 2x and `wm-d` at 16 px tall, 144.9 px wide, from 2x |
| The colophon's sign-off, `.colophon-sign` | `svg.sign-mark.sign-mark-px` (the 24 px master), `svg.sign-mark.sign-mark-s` (the smooth small master), both hidden from assistive technology, as the one drawing was | `sign-mark-px` | `sign-mark-s` |
| The copyable masthead, `.oa-masthead-home` | `svg.oa-masthead-wm--24`, `--16`, `--d`, each a named image | `--24`; `--16` under 25rem of room | `--d`; under 25rem of room, `--16` on screens under 2x and `--d` at 16 px tall from 2x and in print |

- The queries: `@media (resolution: 1dppx), (-webkit-device-pixel-ratio: 1)` for a pixel master, R-A's own form; `(min-resolution: 2dppx)` for option a's hand-over at 16 px tall. The code set's narrow rule is `@media print, (min-resolution: 2dppx)` around its container query, so a printed narrow masthead takes the display drawing in every browser.
- **For EK:** the site's own rules in `web-site.mjs` set `.ws .oa-masthead-wm--24 { display: block }` and its neighbors at a higher weight than the code set's, so the site needs its own lines for `--d`; the code set's three drawings arrive through `site-parts.mjs` with no change there.
- The cover's wordmark (`svg.cover-wm`) and its ampersand are one drawing each, from C4's display masters.

**4. The added job, C6 in chapters 01 and 02** (`guide_editor_common.py`). `HL` gives the small drawing, class `s`, the color `var(--oa-component-button-ask-keyline,var(--oa-color-palette-pillar-red))`: the short name holds Charcoal on Newsprint alone, so B takes the headline's ink there and stays Pillar Red on White, on Charcoal and in the dark theme. `_hamp_keyline()` writes the small drawing as one filled outline with no edge, and still gives it its number, so every later id in a plate stands. The large drawing, class `l`, is untouched. The small drawing keeps `data-red="working"`, which the red count reads only on a mark that computes red, so it counts on White and Charcoal and is silent on Newsprint.

## Words for ED

Lines my work makes false or incomplete, in files whose words are yours. I changed none of them.

| Where | The words today | What changed under them |
|---|---|---|
| `s-01-18-correct`, alt (`guide_editor_ch01.py`) | "... Both halves in Charcoal Inter Tight ExtraBold; only ampersand B is red." | C6: under 48em on Newsprint, B takes the headline's ink. From 48em, and on White and Charcoal, it is red |
| `s-01-18-correct`, caption | "Both halves share Charcoal and ExtraBold, and ampersand B carries the red." | The same |
| `s-01-20-failure`, caption | "The red ampersand sits between two sides with no shared fact, so it marks the divide and reports nothing." | The same: on a phone on Newsprint this ampersand is Charcoal. The plate's fault, two sides with no shared fact, stands at every width |
| `s-02-27-correct`, alt (`guide_editor_ch02.py`) | "... Each ampersand is ampersand B in red." | The same |
| Rule 01.18, the rule | "The ampersand takes the view’s working red, unless an error or a step on the same view already holds it; then the ampersand takes the headline’s ink, as Rule 04.3 sets out." | Rule 04.3 now gives a second case, H3 and smaller on Newsprint. The sentence still points to Rule 04.3 |
| Rule 01.20, the why | "A red ampersand between two sides would mark the sides themselves, against Rule 01.1." | For your eye only; it holds wherever B is red |
| Chapter 09, the intro (`stage_b_identity_ch09.py`) | "At 16 and 24 px each icon also has a pixel fit, a copy redrawn on whole pixels with a 1 px line ..." | B35: each icon has a third fit, at 48 px, with a 2 px line |
| Rule 09.1, the builders line | "Pull each icon’s box in to its ink with negative margins, whole pixels at 16 and 24 px." | At 48 px the margins are whole pixels too, read from the fit, so the fit keeps its grid |
| Rule 09.1, row "48 px row" | "Where the column is narrower than the row’s 592 px ..." | The whole-pixel margins change the row's width by under 3 px; I give you the measured width under Status once the plate is built |
| `c-18-masthead.css`, three comments a reader sees in the CSS panel (mine to type, yours to read) | The head: "Masthead: the wordmark links home; the part links mark the current part with a 2 px underline and bold; under 40rem of room a Menu button opens a modal dialog with the same links." Before the wordmark's rules: "The wordmark has three drawings, and the masthead shows one. The display master is the default, in print too. On a screen that gives each CSS pixel one device pixel, the 24 px master draws in its place." Before the narrow rule: "Under 25rem of room the wordmark stands 16 px tall. There the 16 px master serves every screen under 2x, and the display master takes over from 2x and in print." | New words, written by me in the code's own voice. The head's old words were "the wordmark from its 24 px master links home" |

## Landing edits

(none yet)

## Requests

(none yet)

## Routine calls

- D5-xxx | Market Power's exception is `.oa-at-2x[href$="-cl-051"]`, by the end of the href | Written whole, the href in the stylesheet reads to the build as a drawing the page uses, and CL-051 entered every page's sprite; the build's self-test caught it
- D5-xxx | The 2x rule sets every stroke of a switch's master to one line, R-06's ten strokes of 2.9674 units among them | The identity board's sheet of the 41 drew every stroke at 4.3 units, CL-051 apart, and Dustin saw that sheet
- D5-xxx | Neither the build nor the guide check faults a pillar master standing alone at 48 px | Rule 09.3 keeps the master inside a tile, the kit's pages draw it in cards, and the markup cannot tell a row from a card; a 48 px fit that is alone, mismatched or off its size is still a fault
- D5-xxx | At 48 px the row's margins are whole pixels, read from each fit's pixel map | A fit must sit on the pixel grid; the old margins, from the master's ink, were fractions (4.82 px for Explain)
- D5-xxx | The colophon's two lockmark drawings stay hidden from assistive technology | The one drawing was decoration beside the tagline; R11's named image is for a drawing that names a link
- D5-xxx | The masthead's third drawing is its own inline copy, 3,455 bytes | Engineer I's contract C4 and the finding's cost; a `<use>` of the cover's copy would hang the masthead's name on the cover
- D5-xxx | The pixel masters' query is R-A's own, `(resolution: 1dppx), (-webkit-device-pixel-ratio: 1)` | I first wrote `screen and` before each half; the main session tested that the query does not match in print and ruled the plain form
- D5-xxx | The code set's narrow hand-over reads `@media print, (min-resolution: 2dppx)` | A printed narrow masthead then takes the display drawing whatever a browser reports for resolution in print
- D5-xxx | The unchanged ampersand paths in `c-18-masthead.html` keep their line breaks as they were | Only a changed drawing should move in the code a reader copies
- D5-xxx | No preview PNG is made for the eleven icon files of B35; each manifest says so, and the old previews stay in `png/` as pictures of the drawings they show | Make only what is named: 58 files landed, and no preview is among them
- D5-xxx | The pillar icons manifest's title reads "Pillar icons: the pixel fits in use at 16, 24 and 48 px" | "Pillar icons in use under 48 px" stopped being true when the 48 px fits joined
- D5-xxx | `stage_c_icons_promote.py` stays as November's record | Its checks compare with git HEAD and have failed since their own commit; teaching it two new sources would not make it pass
- D5-xxx | The build's self-test copies the four 48 px fits from the folder in use | They were approved as candidates and have no option files under `pillar-pixel-fit/`
- D5-xxx | `s-09-3-failure` went back to its bytes at HEAD after the identity chain; `s-09-3-correct` keeps the chain's re-encoded pictures | D4-222: the chain re-encodes the plates' pictures with the same pixels; the first plate has no meant change, the second has
- D5-xxx | C6's small drawing still takes its number in the plate's id series, and keeps `data-red="working"` | The later ids in each plate stand, as EM did in `hinge_amp()`; the red count reads the tag only where the mark computes red, which it still does on White and Charcoal
- D5-xxx | The five color shares the systems chain moved stay as measured | Each follows C2's wordmark, proved by putting the old outline back in the same probe pages
- D5-xxx | `oneDrawing` counts a mark's drawings under print media by each drawing's own display | Print hides the guide's masthead, so a count of what is drawn would always read none there

## Measures

Rows in `work/handoffs/apply-3/20261229_Apply-3b-Measures.json`, by `measure.sh row`, at 19:17 UTC:

- B30, C1, B35: the shell's masthead, sign-off and switch rules (DR-500, DR-492, DR-466, DR-499): +1,998 bytes in 1 changed file(s) of 1 named (ES)
- B30, C2: the copyable masthead, three drawings (DR-500, DR-493): +4,251 bytes in 2 changed file(s) of 2 named (ES)
- B35: Rule 10.4, J27 and J28 (DR-466): +186 bytes in 1 changed file(s) of 1 named (ES)
- C6 in chapters 01 and 02, the added job (DR-497): -3,100 bytes in 8 changed file(s) of 8 named (ES)
- B35: chapter 01's pillars figure (DR-499): +472 bytes in 1 changed file(s) of 1 named (ES)
- C2: the wordmark's file name in chapters 01, 02, 05 and 06 (DR-493, D5-756): +0 bytes in 0 changed file(s) of 14 named (ES)

What the build itself adds, which no output file under `work/build/guide/` holds, read from my strict build of 19:21 UTC (`S/a3b/ES/guide3.html`) against the opening build:

| Part of the page | Before | After | Change | The finding's estimate |
|---|---|---|---|---|
| The home link's drawings | 6,351 | 9,393 | +3,042: the third drawing is 3,455, and C2's two masters are 3,018 and 2,920 | About 3,600 (FE2-01) |
| The colophon's sign-off | 1,356 | 2,682 | +1,326 | None given |
| The four 48 px fits in the sprite | 0 | 5,772 | +5,772 | About 12,000 (FE2-19) |
| The line property on the 41 masters, 343 strokes | | | +8,294 | 8,900 (Engineer I's C3) |
| The redrawn fits of CL-032 and CL-039, and Search | | | -126 | None given |

The page stood at 15,656,375 bytes in that build, with every owner's changes of the hour in it: 15,927 over the opening build's 15,640,448, and 343,625 under 16 MB. Nothing of mine runs over its estimate.

## Moved exports

None of mine. I build no kit export. The kit's plates that read `guide-shell.css`, `guide_build.py` or the code set are stale since 18:48 UTC and EK's orders redraw them.

## Not made

## Tested

## Not tested
