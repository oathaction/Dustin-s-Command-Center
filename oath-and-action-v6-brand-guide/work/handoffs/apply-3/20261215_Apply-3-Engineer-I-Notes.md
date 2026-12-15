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

Stage 2's preparation, written in stage 1. Nothing here changed an asset, the sprite or the shell's masthead. Line numbers are as the files stood at 21:55 UTC. The machine list behind C1 is `S/a3/EI/where_read.json`, written by `S/a3/EI/where_read.py`, which searches every source under `work/build/scripts`, `guide/shell`, `app-kit`, `chart-kit` and `tests` for each asset's file name.

### C1. Where each master's file name is read

Every reader below names the file by its dated name, so a candidate that lands under a new name reaches a page only when each reader is pointed at it. A master that lands under today's name reaches every reader at once. The identity designer's Specs keep each old file on disk as the record, so no build warns about a reader that was missed: it goes on drawing the old master without a word. The landing therefore needs this table worked through to the end, and a search of the built page for each old file's `data-master` path afterwards.

| Master in use today | Mine: generators, the build, the shell | Other owners and chains |
|---|---|---|
| `wordmark/20261028_Wordmark-24px-Master.svg` (C2) | `guide_build.py` 81 (`WORDMARK_24`, the masthead's `wm-24`); `stage_a_identity_lib.py` 278 (`WM[24]`: `wordmark()` from 20 to 39 px, `l3_small`, every L1 plate); `stage_a_identity_chapters.py` 206 and 299 (Files lines) | ED's chain: `guide_editor_common.py` 27, and 28 for the Prussian file. EV: `web-page.mjs` 14, `substack.mjs` 24, `phase4_ch20_build.py` 1748 and 1779, `phase4_ch21_build.py` 2038, `phase4_ch22_build.py` 1195 |
| `wordmark/20261028_Wordmark-16px-Master.svg` (C2) | `guide_build.py` 82 (`WORDMARK_16`, `wm-16`); `stage_a_identity_lib.py` 279; `stage_a_identity_chapters.py` 206 and 299 | The systems chain, which nobody runs before stage 3: `stage_a_systems_ch05.py` 11 and `stage_a_systems_ch06.py` 429. Until it runs, chapters 05 and 06 draw the old 16 px wordmark |
| `wordmark/20261028_Wordmark-Display-Master.svg` (C4's path; B30's third masthead drawing) | `guide_build.py` 83 (`WORDMARK_DISPLAY`, the cover); `stage_a_identity_lib.py` 278; `stage_a_identity_chapters.py` 206 | EP: `print-piece.mjs` 37, `report-page.mjs` 41, `slide-deck.mjs` 46, `phase4_ch25_build.py` 258. EV: `share-image.mjs` 19, `social-post.mjs` 19, `video-frame.mjs` 64, `phase4_ch20_build.py` 1364, `phase4_ch22_build.py` 1194, `phase4_ch23_build.py` 2442 |
| `lockups/20261107_S1-Stacked-Master-24px.svg`, `-16px.svg` and their Charcoal twins (C2); `20261107_S1-Stacked-Master.svg` (C4) | `stage_a_identity_lib.py` 326 and 327 (`S1`, with `S1_BOX`'s widths, heights and capitals, which must follow the new files); `stage_a_identity_chapters.py` 223 | EV: `phase4_ch22_build.py` 1196 (the display file). `stage_a_identity_s1.py`, which wrote today's files, has no writer in this chat |
| `lockups/20261110_L3-Horizontal-Master.svg`, the masthead (C2) | `stage_a_identity_lib.py` 313 (`L3["masthead"]`); `stage_a_identity_s03.py` 319 and 551 and `stage_a_identity_s08.py` 195 (plate notes that name the file); `promotion_identity.py` 17 | EV: `web-site.mjs` 28, `email.mjs` 21. `stage_a_identity_proofs.py` 102 names it in a plate's notes and has no writer in this chat; it draws through the library, so its plate follows `L3["masthead"]` |
| `lockups/20261110_L3-Horizontal-Print-Master.svg` (C1) | `stage_a_identity_lib.py` 314 (`L3["print"]`) | EP: `print-piece.mjs` 454, `report-page.mjs` 39. EV: `substack.mjs` 25, `phase4_ch22_build.py` 1197 |
| `lockmark/20261107_Lockmark-Display-Master.svg` (C1: retires from use) | `stage_a_identity_lib.py` 287 (`LOCK["display"]`: `lockmark()` from 49 px, L6) | EP: `report-page.mjs` 1172 (page 20's strip). EV: `web-site.mjs` 30 |
| `lockmark/20261109_Lockmark-48px-Master-Outline.svg` (C1: stays on 1x at 48 px; the 96 px sign-off and denser screens move to the smooth display master) | `stage_a_identity_lib.py` 287 (`LOCK[48]`, `sign_off()`); `stage_a_identity_s08.py` 88 | EP: `print-piece.mjs` 551, `slide-deck.mjs` 47. EV: `share-image.mjs` 20, `social-post.mjs` 10, `social.mjs` 28, `phase4_ch20_build.py` 1362, `phase4_ch23_build.py` 2441. **The chart kit:** `forms/social-data-card.js` 14 holds its own copy of the drawing as `LOCK48` and draws the 96 px sign-off on a chart's card; no owner in this chat may change a chart form but DV's three, so it is under Requests |
| `lockmark/20261109_Lockmark-24px-Master-Outline.svg` (C1: stays on 1x from 24 to 47 px) | `guide_build.py` 2871 (`LOCKMARK_24`, the colophon's sign-off); `stage_a_identity_lib.py` 288 | EP: `print-piece.mjs` 38, `report-page.mjs` 38. EV: `email.mjs` 22, `web-page.mjs` 15, `web-site.mjs` 29, `phase4_ch20_build.py` 1363 |
| `ampersand/20261028_Amp-B-Display-Master.svg` (C4) | `guide_build.py` 85 (`AMP_B_DISPLAY`, the cover's crop); `stage_a_identity_lib.py` 283 (`AMP`: every B from 48 px, the watermark, the crops, the avatar tiles from 83 px); `stage_a_identity_chapters.py` 363, 451 and 466; `stage_b_identity_ch12.py` 180 | ED's chain: `guide_editor_common.py` 26. EP: `print-piece.mjs` 453, `report-page.mjs` 40. EV: `favicon-set.mjs` 22, `share-image.mjs` 18, `social-post.mjs` 9, `social.mjs` 27, `substack.mjs` 23, `phase4_ch20_build.py` 1360 |
| `hinge/20261028_Hinge-Diagram-V2-Display-Master.svg` (C5, C4) and the compact master (C4) | `stage_a_identity_lib.py` 324 (`HINGE`); `stage_a_identity_chapters.py` 415 | None in the kit |
| The Prussian White twins | No reader names one but `guide_editor_common.py` 28 and `stage_a_identity_chapters.py` 279 and 280 (Files lines). `stage_a_identity_lib._prussian_file` finds a twin by rule: `prussian/<the master's stem>-Prussian-White.svg` | A candidate's twin must take its master's own stem, or the Prussian plates draw the master in White by CSS instead |
| `assets/identity/20261028_Identity-Minimum-Sizes.json` | `stage_a_identity_s03.py` 472 reads it for the minimum sizes plate, and `stage_a_identity_s1.update_minimums` writes it | It is an asset. If a new master moves a width, a height or a minimum, this record lands with the masters |

What the library needs beside a path: `WM_W` (334) holds the masters' widths in px (221 and 152) and `S1_BOX` (328) S1's boxes, and plates compute from them; `wordmark()`, `amp()`, `lockmark()` and `s1()` (337 to 416) pick a master by height alone. C1 and B30 make the choice depend on the screen as well, so each needs a second drawing and a switch in the markup, which today only the end mark has (`stage_a_identity_s04.end_mark` and `END_CSS`, 406): see C4.

The icon drawings are read by folder and never by name (C2), so no reader table is needed for them. Three generators name the folders: `stage_b_ch10_build.py` 1271 and 1279 (`fit-24/`, for which IDs have a fit), `stage_b_identity_ch09.py` 33, 317, 404, 413 and 513 (`pillar-icons/`), and `stage_c_icons_promote.py`, which wrote the fits in use and checks each against its approved option file byte for byte. That last check will fail for CL-032 and CL-039 once their files change, by design; stage 2 gives the promotion a new approved source for the two or leaves the script as November's record.

### C2. How the sprite's four families are built

`guide_build.py`, `SPRITE_FAMILIES` (3189) and the class `Sprites` (3268).

| Family | Folder under `work/build/assets/` | Files taken | Named by | Symbol id |
|---|---|---|---|---|
| `civic-line` | `civic-line-v6/black/` | `*-Black.svg` | the root's `data-id` (`CL-019`, `R-06`) | `oa-sym-cl-019` |
| `pillar` | `pillar-icons/`, every folder under it | `*-Black.svg`, never `-Red-Black` | `data-id` and `data-size`, or `NNpx` in the name; sizes 16 and 24 only | `oa-sym-cl-019-24px` |
| `fit-24` | `civic-line-v6/fit-24/`, the top level only | `*-Black.svg` | `data-id` and size 24; the 37 of the list of 41 that are no pillar icon | `oa-sym-cl-048-24px` |
| `utility` | `utility/svg-24/`, `utility/svg-16/` | `*.svg` | `data-icon` (`U-search`) and size | `oa-sym-u-search-24px` |

- **A folder is read whole, in sorted order, and a second file for one symbol id is refused** with the warning "is a second drawing for ...; the sprite keeps" the first. A file dated 20261215 sorts after one dated 20261111, so a new fit beside the old one loses. Each replaced file must leave its folder, to an `_archive/` beside it (no family reads a folder that starts with `_`, D2-1264), or the new drawing must take the old file's name.
- **The size must be the grid.** A sized file whose viewBox is not its size draws the warning "drawn on a N-unit grid but sized". A pillar file sized 48 is left out today with "the pillar fits family takes 16 and 24 px only", so B35's four fits need `"sizes": (16, 24, 48)` in the family, `(16|24|48)` in `FIT` (3226), and the size in `check_fits` (3301), which lists the fits the pillar folder must hold.
- **The list of 41** comes from `work/handoffs/phase-2/20261110_Stage-B-Ch10-Construction.md`, "The list, by ID". A fit off the list is left out with a warning.
- **How a file becomes a symbol** (`Sprites.symbol`, 3404): comments, `title`, `desc` and `data-id` go; the root's paint and rendering attributes (`shape-rendering="crispEdges"`, a utility icon's line, caps and joins) move to a group around the drawing; the ink `#121212` becomes `currentColor`; each part marked `data-part="accent"` draws in `var(--oa-icon-accent,currentColor)`. So a 48 px pillar fit that keeps its red for the current pillar needs its red shape in a `data-part="accent"` part, as the 24 px fits have, and its ink as `#121212`.
- **Only the symbols a page references enter it,** once, in one hidden `<svg class="oa-sprite" data-sprite="<family>">` for each family.
- **The kit draws from the same code.** `work/build/app-kit/tools/sprite_symbols.py` calls `guide_build.Sprites`, so a change to `Sprites.symbol` or to a folder reaches every kit page that draws a symbol, and stales those plates.
- **A utility icon's line is checked against its token** (`Sprites.parity`, 3553; `UTILITY_LINE`, 3225): the Search ring's redraw must keep the 2 px line, round caps and joins and the 24-unit grid the token sets.
- **The build's own tests copy real files:** the fixtures at 4427 to 4500 copy `pillar-pixel-fit/svg/` and name CL-020 Track's two 24 px fits (4843), and the expected lists at 4927 to 4952 name the four families. `python3 -I work/build/scripts/phase-2/guide_build.py --self-test` must pass after the landing.

### C3. The fit switch in `guide-shell.css`, and what B35 asks of it

Today, lines 140 and 141:

```css
.oa-at-2x { display: none }
@media (min-resolution: 2dppx) { .oa-at-1x { display: none } .oa-at-2x { display: inline } }
```

A 24 px drawing of the 41 is one `<svg viewBox="0 0 24 24" width="24" height="24">` with `<use class="oa-at-1x" href="#oa-sym-<id>-24px"/>` and `<use class="oa-at-2x" href="#oa-sym-<id>"/>`. The fit shows under two device pixels to the CSS pixel and the master from two.

**Three readers take these two lines from the file by pattern,** so their form is a contract: `web-page.mjs` 83 (`res_switch_css()`, which copies them into every web and atlas page), `sprite_check.js` 35 (`\.oa-at-2x \{ display: none \}\n@media[^\n]+`) and the plants in `guide_check.js` (3528 to 3546). The first line stays as written, the media rule stays on the next line and on one line, and whatever B35 adds for 2x screens goes inside that one rule, so the kit's pages carry it with no change to the kit.

**The line weight cannot be set by a rule on the `<use>` alone.** Every Civic Line master carries `stroke-width` on each shape (1,496 stroked shapes in the 125 drawings: 1,007 at 3.3508 units, the rest from 1.58 to 6.81), and a shape's own attribute outranks anything inherited from the place that uses it. A rule that reaches into the sprite would change every use at once. The way that works is the one the accent already takes: `Sprites.symbol` writes the stroke as `style="stroke-width:var(--oa-icon-line,<the file's own>)"`, and the shell's 2x rule sets `--oa-icon-line` on the `<use>`, since a custom property passes through `<use>`. Tried in scratch; the figures are under "The two mechanisms, tried in scratch" below.

What B35 then needs, in order:
1. `Sprites.symbol`: the stroke through `--oa-icon-line` with the file's own width as the fallback, for the list of 41 alone, which holds the bytes down: the 41 masters hold 343 stroked shapes at about 26 bytes each, so 8,900 bytes if a page draws all 41, since only referenced symbols enter the page.
2. The shell's one media rule gains `.oa-at-2x { --oa-icon-line: 4.3 }` for the 24 px switch, `5.33` for the 48 px switch, and the named exception that keeps Market Power (CL-051) on its own line: `[data-icon="CL-051"] > .oa-at-2x { --oa-icon-line: initial }`, with any other drawing the identity designer names.
3. The 48 px switch itself: the pillar family takes size 48 (C2); `stage_b_identity_ch09.py`'s `glyph()` (83 to 106) writes the pair at exactly 48 px, the fit on a `0 0 48 48` box, and keeps the master alone over 48 px and inside a tile; `stage_b_identity_ch01.py` draws chapter 01's pillars figure through the same function, after the editor's build.
4. `check_res` (3466): today it calls any `oa-at-1x` that is no 24 px fit a fault, warns that "a 16 px pillar icon keeps its fit on every screen" for any other size with a master beside it, and asks a master of the 41 for its fit only at 24 px. Each of the three gains the 48 px case for the four pillar icons.
5. `guide_check.js`, `fitSwitch` (1234): its `kind()` reads `(16|24)px`, it fails "the switch drawn at N px; a fit serves 24 px only", and its counts are of 24 px pairs. It gains the 48 px pair for the pillar icons, a reading of the computed `--oa-icon-line` on each shown master (4.3, 5.33, or none for CL-051), and plants for each.
6. `sprite_check.js`: the pillar fits at 48 px beside their files at 1x and 2x, and the pattern at 48 px.
7. The kit's own 24 px switch (`web-page.mjs` 170, `web-site.mjs` 581) is EV's and needs no change if the rule lives in the shared line.

### C4. The masthead with a second wordmark drawing behind `@media (min-resolution: 1.5dppx)`

Today (`guide_build.py` 4076 and 4077; `guide-shell.css` 118, 119 and 144): the home link holds two inline drawings, `svg.wm.wm-24` (221 by 24) and `svg.wm.wm-16` (152 by 16), each `role="img" aria-label="Oath & Action" focusable="false"`. `.home .wm { display: block }`, `.home .wm-16 { display: none }`, and under 23.25em the two exchange. The cover already draws the display master as `svg.cover-wm`, hidden from assistive technology (3,505 bytes inline).

Stage 2, in the accessibility lead's form (R11: every drawing a named image, exactly one displayed at any width and density, the others `display: none`):
- Markup: a third drawing, `svg.wm.wm-d`, the display master with the same role and name, at 217.4 by 24 (its viewBox is 978.31 by 108). It costs about 3,500 bytes as a second inline copy. A `<use>` of the cover's copy would cost about 200, at the price of an id on the cover's drawing; I would take the inline copy, which the finding costed, unless the page's weight asks otherwise.
- Style, placed after line 144 so it wins at equal weight:

```css
.home .wm-d { display: none }
@media (min-resolution: 1.5dppx) { .home .wm-24, .home .wm-16 { display: none } .home .wm-d { display: block; width: auto; height: 24px } }
@media (min-resolution: 1.5dppx) and (max-width: 23.25em) { .home .wm-d { height: 16px } }
```

- The forced colors rule at 1005 (`.home .wm { --amp: currentColor }`) covers the third drawing by its class, and the print rule at 1010 hides the whole masthead, so in print the guide's page shows no masthead wordmark at all; the count R11 asks for under print media is 0 on the guide and belongs to the kit's pages.
- The display master is narrower than a pixel master at one height: 217.4 px against 221 at 24 px, and 144.9 against 152 at 16 px. The bar's other parts hang from the right edge (`margin-left: auto`), so nothing else moves. The editor's rows J14 and J15 take these widths.
- The same switch serves C1's smooth lockmarks and any plate that must show both drawings; `END_CSS` in `stage_a_identity_s04.py` (406) is the model in a specimen.
- **Three thresholds would then stand in one system,** and the identity designer or the editor should say whether that is meant. The end mark shows its pixel master at exactly one device pixel to the CSS pixel and its smooth drawing everywhere else (`(resolution: 1dppx)`, DR-180), the icons' fits yield from 2 (`min-resolution: 2dppx`, DR-179), and B30's wordmark would yield from 1.5. FE2-01 gives 1.5 "as Rule 04.6 already does for the end mark", and Rule 04.6 does not: on a screen at 1.25, or a page zoomed to 125 percent, the end mark draws smooth and the wordmark's pixel master would still draw, scaled between pixels. The editor's rows I16 and I17, typed in stage 1, print 1.5.
- **The copyable masthead** (`work/build/guide/code/c-18-masthead.html` and `.css`, Rule 18's code set) carries its own two wordmarks, `oa-masthead-wm--24` and `--16`. If a builder's masthead is to follow Rule 03.6's new sentence it gains the third drawing too, and `work/build/guide/code/` has no writer in this chat; it is under Requests.

Tried in scratch on a copy of my built page; the figures are below.

### C5. What `guide_check.js` and the strict build will ask of each new master

The strict build (`guide_build.py --strict`):
- `inline_assets` (865): every `<img data-inline src="work/...svg">` a specimen writes must exist, or "asset ... not found"; any path with "condensed" in it warns (DR-115). `svg_inline` (668) needs a `viewBox` on the root and takes the drawing's size from it, so a pixel master's viewBox is its pixel size.
- `stage_a_identity_lib.svg_file` (177): strips `title` and `desc`, prefixes every id, and marks the drawing `data-master="<path>"`. `mark()` (249) calls a master red-bearing when its text holds `--amp` or `--lever`, or when it lies in `ampersand/` or `badge/`, and wraps it in `data-red="signature"`; a candidate that drops those hooks loses its place in Rule 05.3's red count. The hooks a master may read are `currentColor`, `--amp`, `--lever`, `--link` and `--line` (`mark_style`, 112).
- The sprite's checks in C2, and `check_res` in C3.
- The weights: each chapter against its budget and the page against 16 MB, reported and not failed (DR-271, DR-483).

`guide_check.js` on the built page:
- `fitSwitch` (C3), at 1x and at the two dense runs (`hiDpi`: 1440 px at 2x, 390 px at 3x).
- Forced colors (1491): every displayed `.masthead svg.wm` draws in one ink. The third drawing passes by its class.
- `red` (Rule 05.3): one working-red job a specimen, and every Pillar Red mark under `data-red`. C6's floor changes which hinge B is red, so the hinge plates' counts move with it.
- `text`, `openerFit`, the 44 px targets and the sideways-scroll tests read the masthead and every opener again, so the display master's narrower box is measured there at 390 and 360 px.
- `codeMatch`: `c-18-masthead` is the one code set that draws a wordmark; if its code gains the third drawing, its live stage and its pasted copy must still match in both themes.
- A new test stage 2 owes for R11: on the shell's home link at 1440 and 390 px, at 1x and 2x, one displayed drawing and the name "Oath & Action" once.

Other checks a landing meets: `sprite_check.js` (every symbol beside its file, and the switch); `icon_pixel_fit_check.py --size 48 --weight 2` on the four fits and `--size 24` on the two redrawn fits and the Search ring; `stage_c_icons_promote.py --check-only` (see C1's last paragraph); `promotion_identity.py checks DIR`, which compares every 24 and 48 px lockmark and every L3 masthead master pixel for pixel against the earlier files and so will report C2's new wordmark inside L3 as a difference, by design; the feed test (`promotion_c_identity.py feed`), since `_feed()` in `stage_a_identity_chapters.py` prints "[run promotion_c_identity.py feed ...]" in Rule 08.2 unless the card's sign-off still passes at 96 px with the smooth master.

### C6. The landing, as a checked list for stage 2

1. Save a hash of every file under `work/build/assets`, `work/build/guide` and the stage A proofs (`S/a3/EI/hashes.py snap`), and copy D4-222's five files (`S/a3/EI/chain_identity.sh` does both).
2. Land each asset from the identity designer's list by a plain copy from `work/boards/apply-3/candidate-masters/`, retitled as a master, and move each replaced icon file to its `_archive/`. Update `20261028_Identity-Minimum-Sizes.json` if a size moved.
3. `stage_a_identity_lib.py`: the tables at 278 to 334 and the four size pickers; then the editor's set 2 in `stage_a_identity_chapters.py`, `stage_a_identity_s03.py`, `_s04.py`, `_s08.py`, `stage_b_identity_ch09.py`, `stage_b_ch10_build.py`, `stage_b_identity_ch12.py`.
4. `guide_build.py` (81 to 85, 2871, the pillar family, `check_res`, `Sprites.symbol`, the masthead at 4076) and `guide-shell.css` (the one media rule, the masthead's three rules).
5. Run, each under the lock with hashes before and after: the identity chain; `stage_b_ch10_build.py --no-draw`; `stage_b_ch12_systems_build.py`; then the editor's build with `stage_b_identity_ch01.py` after it (chapter 01's pillars figure and its masters). The systems chain waits for stage 3.
6. `guide_build.py --self-test`, then `--strict` into scratch; `sprite_check.js`; `icon_pixel_fit_check.py`; `guide_check.js --self-test` after its new plants, then the page at four widths.
7. Search the built page for each replaced file's path under `data-master`: none left but in chapters 05 and 06 (the systems chain) and in any plate that shows the old drawing on purpose.
8. Tell EV and EP which shared inputs moved (`guide_build.Sprites`, `guide-shell.css`'s switch line, each asset), so each runs its chapters' orders once.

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
