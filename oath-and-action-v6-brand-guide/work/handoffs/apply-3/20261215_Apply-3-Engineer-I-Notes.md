# Apply 3: Engineer I's notes

Oath & Action Brand Guide, Edition 06. December 15, 2026. Engineer I (EI): the identity chapters' generators (chapters 03, 04, 08, 09, 10 and 12), the guide's shell and build, and one row each in chapters 18 and 19. Stage 1 only in this run. Started at 21:04 UTC by `date -u`. My scratch is `S/a3/EI/`.

## Status

- 21:04 UTC: read the brief, the role file, DR-465 to DR-491, D5-570 to D5-574 and findings FE2-01, FE2-03, FE2-08, FE2-10, FE2-16, FE2-22 and FE2-23 with their later layers.
- 21:09 UTC: the four chains I use, each run once on the untouched tree under the lock, with a hash of every file under `work/build/guide`, `work/build/assets`, `work/build/tokens`, `work/handoffs/phase-2` and the stage A proofs taken before and after (11,472 files). `stage_a_identity_build.py` rewrote the five files D4-222 names and nothing else (the letterhead proof +10,108 bytes, `s-04-1-correct` +72, `s-09-3-correct` +184, `s-09-3-failure` +160, `s-17-hinge-failure` +1,240), and 0 files differ once the five go back. `stage_b_ch12_systems_build.py`, `stage_b_ch10_build.py --no-draw` and `stage_c_ch18_build.py` each rewrote 0 files. My wrapper `S/a3/EI/chain_identity.sh` copies the five, runs the chain and puts them back every time; it ran three times after that, and the five hold their first bytes at the end.
- `stage_b_ch12_systems_build.py`: done, nobody's next, 21:09 UTC. Rule 12.7's Place row (DR-486).
- `stage_c_ch18_build.py`: done, nobody's next, 21:14 UTC. Rule 18.21's clause (DR-490, A2-EA-8); `--check` says current.
- `guide-shell.css`: done for stage 1, nobody's next, 21:18 UTC, proved at 21:44 UTC. The reset for code stages in the accessibility lead's form (R3); the proof has its own section below. **For EV:** `web-page.mjs` reads `guide-shell.css` (the 1x and 2x switch rules alone, `res_switch_css()`), so the build names the shell among the inputs of plates A04 to A08, A11 to A20 and A50. My change touches neither rule it reads; your chapter 20 and 21 run orders clear the warning.
- `stage_b_ch10_build.py`: done, nobody's next, 21:27 UTC. Rule 10.9's seventh group, its sentence on lists, the two rows, the caption and the new row in `s-10-9-correct`. **For ED:** the studio's likeness test scores Explain and Education 0.9233, at the 99.5th percentile, over the flag of 0.9091, so the why takes your second form (I29) with the figure 0.92; the sentence as built is under Requests, item 9.
- `stage_a_identity_chapters.py`, `stage_a_identity_s03.py`, `stage_a_identity_s04.py`, `stage_b_identity_ch12.py`: done for stage 1, nobody's next, 22:07 UTC. Every stage 1 row of the editor's set 1 (I3 to I24) is typed and built, with the main session's three rulings of 21:34 and 21:58 UTC: Rule 03.4's builders line takes "on a 1x screen"; Rule 12.2's mock page keeps its heading and alt; the crop's measure was run once into `20261111_Stage-C-Round-1-Identity-Figures.json`. Rule 04.3's "Master" row and Rule 04.6's rows are unchanged.
- **Rule 04.7's plates and its row agree** (the editor's I19): the tiles in `s-04-7-correct` and `s-04-7-failure` raise B 2 percent of the tile, unrounded. The identity proofs' avatar plate does not, since its file has no writer: Requests, item 1.
- **The design director's Spec 16 is built, with one measure left as it was:** Rule 12.2's correct pages keep their 330 px text block where the spec gives 310. Requests, item 3, has the reason and the figures.
- **The fix turn, 22:57 to 23:14 UTC** (the main session's four items of 22:57 UTC). `stage_a_identity_chapters.py` and `stage_a_identity_s03.py`: done for stage 1, nobody's next, 23:14 UTC. (1) The editor's I16b, I17b and I18b are typed and built: Rules 03.4, 04.1 and 03.6 print "On every denser screen" and no "1.5". (2) The design director's L10 and L11 on chapter 03's opener, order unchanged. **L11 takes its second course:** L5 keeps its 400 px, since at L1's 296 px its tagline would set near 9.9 px, under the 13 px floor that gives L5 its 388 px minimum; L1 and S1 rise to L5's cap height, 40.9 px, so L1 draws the display master 400 px wide. Under 400 px, where L5 leaves the plate, L1 keeps its 32 px from the 24 px master, and a phone's view changes by S1 alone. The two columns are now 400 px and the rest, 24 px apart, from 718 px. **L10:** L3's wordmark stands on L1's baseline and L7's on L4's monogram's, by a whole pixel of margin on the higher box in each row; the names stay level. (3) L12 is register row EI3-8 under "Not made". (4) Nothing done for requests 1 and 6, as ruled; I am their stage 2 writer.
- 22:22 UTC: stage 1 was complete on my side before the fix turn. I wait for the main session: the design director's look at the eight changed plates, the editor's read of two sentences, and "identity answer logged" for stage 2. Stage 2's preparation is under Contracts.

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
- **Ruled since (the main session, 22:25 and 22:50 UTC):** the wordmark takes the end mark's switch, the pixel master at exactly one device pixel to the CSS pixel and the display master on every denser screen, so the query in this section becomes the end mark's own form, `(resolution: 1dppx), (-webkit-device-pixel-ratio: 1)` for the pixel masters, with the display master as the default; the 16 px size between 1x and 2x goes to Dustin as a choice and may add one clause. The lockmark takes the same switch. The prototype below was run at 1.5 and holds for any threshold, since only the query changes.
- **Three thresholds would then stand in one system,** and the identity designer or the editor should say whether that is meant. The end mark shows its pixel master at exactly one device pixel to the CSS pixel and its smooth drawing everywhere else (`(resolution: 1dppx)`, DR-180), the icons' fits yield from 2 (`min-resolution: 2dppx`, DR-179), and B30's wordmark would yield from 1.5. FE2-01 gives 1.5 "as Rule 04.6 already does for the end mark", and Rule 04.6 does not: on a screen at 1.25, or a page zoomed to 125 percent, the end mark draws smooth and the wordmark's pixel master would still draw, scaled between pixels. The editor's rows I16 and I17, typed in stage 1, print 1.5.
- **The copyable masthead** (`work/build/guide/code/c-18-masthead.html` and `.css`, Rule 18's code set) carries its own two wordmarks, `oa-masthead-wm--24` and `--16`. If a builder's masthead is to follow Rule 03.6's new sentence it gains the third drawing too, and `work/build/guide/code/` has no writer in this chat; it is under Requests.

Tried in scratch on a copy of my built page; the figures are below.

### The two mechanisms, tried in scratch (`S/a3/EI/mech/mech_test.cjs`, results in `mech-results.json`)

**A. The line through `--oa-icon-line`.** One symbol whose stroke reads `var(--oa-icon-line,3.3508)`, used in the switch at 24 px and at 48 px, with the rule `@media (min-resolution: 2dppx) { .oa-at-1x { display: none } .oa-at-2x { display: inline; --oa-icon-line: 4.3 } .oa-at-1x[href$="-48px"] + .oa-at-2x { --oa-icon-line: 5.33 } [data-icon="CL-051"] > .oa-at-2x { --oa-icon-line: initial } }`. Ink measured across the line on a capture; Chromium's edges fall on quarter pixels, so each figure is good to half a device pixel.

| Drawing | 1x | 1.5x | 2x | 3x |
|---|---|---|---|---|
| The 48 px switch | the fit, 2 px | the fit, 2 px | the master, 4.0 device pixels, 2.00 px | 6.0 device pixels, 2.00 px |
| The 24 px switch | the fit, 1 px | the fit | the master, 1.5 device pixels (4.3 units is 1.61) | 2.5 device pixels, 0.83 px (4.3 units is 0.81) |
| The 24 px switch marked CL-051 | the fit | the fit | the master, 1.5 device pixels (its own line is 1.26) | 2.0 device pixels, 0.67 px (its own line is 0.63) |
| The master at 48 px with no switch | 1.5 px | | 2.5 device pixels, 1.25 px | 4.0 device pixels, 1.33 px |
| The master as the sprite writes it today, `stroke-width` an attribute, with `stroke-width: 5.33` set on its `<use>` by a rule | 1.5 px | | 2.5 device pixels | 4.0 device pixels |

The last row is the proof that a rule on the `<use>` alone changes nothing: it draws exactly as the master with no rule. The identity designer's landing list gives the line as a rule "beside line 140" that selects the size; it needs `Sprites.symbol`'s change as well (C3, step 1). At 2x the 24 px line at 4.3 units and the line at 3.35 both capture as 1.5 device pixels inside this measure's half-pixel grain; the 3x row parts them.

**B. The masthead's third drawing.** A copy of my built page with the cover's display master added to the home link as `svg.wm.wm-d` and C4's three rules, with `print` added to the first query.

| Window | Density | Drawings in the link | Shown | Its box | The link's name | The masthead |
|---|---|---|---|---|---|---|
| 1440 px | 1x | 3 | 1, `wm-24` | 221 by 24 | "Oath & Action", one image | 101 px |
| 1440 px | 2x | 3 | 1, `wm-d` | 217.39 by 24 | the same | 101 px |
| 1024 px | 1.5x | 3 | 1, `wm-d` | 217.39 by 24 | the same | 101 px |
| 390 px | 1x | 3 | 1, `wm-24` | 221 by 24 | the same | 89 px |
| 390 px | 2x and 3x | 3 | 1, `wm-d` | 217.39 by 24 | the same | 89 px |
| 360 px | 1x | 3 | 1, `wm-16` | 152 by 16 | the same | 89 px |
| 360 px | 3x | 3 | 1, `wm-d` | 144.92 by 16 | the same | 89 px |
| 1440 px, print media | 1x | 3 | none drawn: the masthead is `display: none` | | none | 0 |

No window scrolled sideways on screen, and the masthead keeps its height. Under print media the page reads 1,802 px wide in a 1,440 px window, on the starting build too, so it is no part of this prototype.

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

1. **Main session: the identity proofs' avatar, a twin with no writer (rule 19).** `stage_a_identity_proofs.py`, `_b_tile()` (line 107), draws `s-proofs-avatar`: "Ampersand B alone on the Charcoal tile, as Rule 04.7 sets it for social avatars and the app icon." Its B stands centered in the tile. Rule 04.7's new row reads "Centered left to right by its box and raised 2 percent of the tile, because B’s ink sits low in its box". The mend is one clause, the foot padding I gave `_tile()` in `stage_a_identity_s04.py`. The file is in the identity chain I run and in no owner's list.
2. **The design director: chapter 03's opener has no spec.** The editor's I22 leaves "the order and sizes" to the design director, and Specs 1 to 17 hold none. I built the fresh-eyes sketch's order, which the editor's alt (I24) describes: Wordmark (L1), Masthead (L3), Stacked (S1), Monogram (L8); a hairline; the label "For taglines and sections" in the plate's tag style; then L4, L7, and L5 where the column holds it. Every lockup keeps its size. The hairline is the surface's hairline token, 28 px under the four and 20 px over the label. Captures: `S/a3/EI/shots/b4/newsprint-1x-1440/s-03-opener.png` and `newsprint-2x-390/`.
3. **The design director: Spec 16's 310 px text block, which I did not take.** The spec narrows the correct pages' block from 330 to 310 px so that the column "ends on 350" and B's ink at x 374.5 clears it by 24.5 px. Every box in a specimen is border-box (`.oai * { box-sizing: border-box }`), so the block's 330 px hold its 40 px paddings: the words run from x 41 and end on 291 today, and at 310 they would end on 271 and wrap again. As built with 330: the words' ink ends at x 286 and y 265 on the Newsprint page (y 238 on the Charcoal page); B's ink begins at x 373 beside them and at x 340 at the foot; the nearest watermark pixel stands 91.8 px from the words. So the clearance the spec asks for holds with the block as it was, and no word moves. Say if you want 310 all the same. One more figure as built: the page's 1 px keyline sits inside its 360 px, so the foot cuts B 74.0 units down, where the spec says 74.9, and 35.7 percent of the ink is outside.
4. **The design director: Rule 12.4's plate could now carry a larger B.** Its generator chose 232 px in November as "the largest that keeps Rule 04.8's measures". At the new place the measure passes every height to 268 px (at 232: 34.2 percent outside, one piece, 57.3 px from the words against a 27.2 px line). Spec 16 keeps 232, and so did I; the notes say both.
5. **The design director and the creative director, for their look:** on a 390 px phone the true-size plates of 528 and 600 px scroll sideways in their frames, as they always have, so the first view of `s-04-8-correct` and of the two watermark plates ends left of the beak. The 360 px plate of Rule 12.4 shows its whole crop.
6. **Main session, for stage 2: two files with no writer.** `work/build/chart-kit/forms/social-data-card.js` holds its own copy of the lockmark's 48 px master and draws the 96 px sign-off on a chart's card; C1 moves that sign-off to the smooth display master. `work/build/guide/code/c-18-masthead.html` and `.css`, the masthead a builder copies, carry two wordmarks and would need the third to follow Rule 03.6's new sentence. `stage_b_identity_ch01.py` and `stage_a_identity_s1.py` are in the same case for chapter 01's pillars figure and the minimum sizes record.
7. **The identity designer and the editor: three thresholds.** The end mark switches at exactly 1 device pixel to the CSS pixel (DR-180), the icons at 2 (DR-179), and B30's wordmark at 1.5. FE2-01 says the end mark already switches at 1.5, and it does not. Rules 03.4 and 04.1 print 1.5 since 21:26 UTC. C4 has the detail.
8. **The identity designer: the line weight needs more than a rule in the shell.** Your landing list sets the master's line "beside line 140". A rule on the `<use>` changes nothing, measured (the mechanisms, table A, last row). `Sprites.symbol` has to write the stroke through a custom property first; C3 gives the steps and the bytes.
9. **The editor, to read as built.** Rule 10.9's why: "... one pair in a hundred scores 0.91 or more. Six of the seven groups of neighbors score under that, and their risk lies in the subjects, since a builder looking for a hearing can reach for Public meeting although the two drawings score −0.09. Of those, Doctrine favoring the appointing coalition and Local government come closest, at 0.84, closer than 88 pairs in a hundred. Explain and Education score 0.92, so their risk lies in the drawings too." Rule 03.4's builders line: "For the wordmark on a 1x screen, the 16 px master runs from 16 to 19 px tall, ... For ampersand B on a 1x screen, the 16 px master runs from 16 to 23 px, ...".

## Routine calls

- D5-xxx | The reset takes the accessibility lead's form, `.code-stage :where(*)::before`, at weight (0,1,1) | R3 rules it; a set's own `box-sizing` still wins, since each plate's style comes later in the page
- D5-xxx | The reset's "after" page is the starting build with the one rule exchanged, and my own strict build is checked by text to hold the same rule | Other owners' changes to a code set since the start would otherwise enter a proof of one selector
- D5-xxx | Rule 10.9's why takes the editor's second form, with the pair's sentence last in the paragraph | The studio's test scores the pair over the flag; set after "Of those ...", so "those" still points at the six
- D5-xxx | Chapter 10's generator picks that sentence from the figure and stops if an earlier group ever reaches the flag | The words cannot outlive the figures
- D5-xxx | The likeness record of a pair measured after the first run says when it joined, from a table in the generator | The script wrote "measured in the round 3 fix pass" for any later pair, which was false for this one
- D5-xxx | Rule 04.7's two plates raise B 2 percent of the tile, unrounded, by a foot padding of 4 percent on each tile | The editor's I19: a correct plate obeys its own row; the main session ruled the same form for the kit's tiles at 21:34 UTC
- D5-xxx | Chapter 03's opener follows the fresh-eyes sketch's order at today's sizes | No spec names another; the editor's alt gives that order, and the builder found L4 and L5 at their minimums
- D5-xxx | Rule 12.2's correct pages keep their 330 px text block, where Spec 16 gives 310 | The block is border-box, so the clearance the spec wants holds already and no word moves (Requests, item 3)
- D5-xxx | Rule 12.4's plate keeps B at 232 px, and its generator now asks that the height in use passes the measure at the proportions in use | Spec 16 keeps every plate's size; at the new place the old test, "the largest that passes", gives 268 px
- D5-xxx | The crop's measure ran through `rule_12_4()` alone, once, under the lock | The script's command line also writes November's comparison page again, a closed board's record
- D5-xxx | Rule 03.4's builders line takes "on a 1x screen" twice, after "For the wordmark" and after "For ampersand B" | The ruling gives the three words and no place; both sentences give ranges the new sentences qualify, and the lockmark's ranges wait for C1
- D5-xxx | `s-04-8-failure` stays as it is | Spec 16: its B already stands with its beak inside, so its one fault is the one its caption names
- D5-xxx | L11 takes its second course: L5 keeps 400 px and L1 and S1 rise to its cap height | At 296 px L5's tagline would set near 9.9 px, under Rule 03.4's 13 px floor
- D5-xxx | Under 400 px the opener's L1 keeps its 32 px, from a second drawing shown by the container's width | A 400 px wordmark does not fit a phone's column, which is why L5 already leaves the plate there
- D5-xxx | The opener's two columns become 400 px and the rest, 24 px apart, from 718 px, where they were 340 and 340, 32 apart, from 712 | L1 at 400 px and L7 at 294 px must both fit the 723 px the plate has at 1440 px
- D5-xxx | Each baseline margin is set in 64ths of a pixel with a head margin that completes a whole pixel | The browser lays out in 64ths; at three decimals the pair summed to 11.984 px and L3's masthead master stood a 64th off the pixel grid
- D5-xxx | Stage 2's line weight goes through a custom property in the sprite's symbols, and the display master enters the masthead as a third inline drawing | Each tried in scratch first; a rule on the `<use>` alone was measured to do nothing

## Measures

- DR-486: +24 bytes in 1 changed file(s) of 1 named (EI)
- DR-490 (A2-EA-8), Rule 18.21: +133 bytes in 1 changed file(s) of 1 named (EI)
- B29 words (FE2-03: Rule 04.8's title, sentence and The beak row), B30 words (FE2-01, FE2-08's introduction, FE2-10's row, FE2-16): +1,411 bytes in 3 changed file(s) of 3 named (EI)
- B35 words (FE2-22, FE2-23: Rule 10.9, s-10-9-correct): +1,674 bytes in 3 changed file(s) of 3 named (EI)
- DR-490 (A2-EA-7), the shell's reset: +40 bytes in 1 changed file(s) of 1 named (EI)
- B30: chapter 03's opener plate and caption (FE2-08), Rule 04.7's plates with B raised (FE2-10): +901 bytes in 5 changed file(s) of 5 named (EI)
- B29: Rule 12.2's Crop row (FE2-03): +38 bytes in 1 changed file(s) of 1 named (EI)
- B29: the plates of Rules 04.8, 12.2 and 12.4 re-placed with the beak inside, with their captions and alts (FE2-03; the design director's Spec 16); Rule 03.4's builders line (the main session's ruling, 21:34 UTC): +988 bytes in 6 changed file(s) of 8 named (EI)
- B30 fix turn: Rules 03.4, 03.6 and 04.1's sentences without 1.5 (the editor's I16b to I18b); chapter 03's opener, the design director's L10 and L11: +1,126 bytes in 4 changed file(s) of 4 named (EI)
- B30 fix turn: the opener's margins set in 64ths of a pixel: +12 bytes in 1 changed file(s) of 1 named (EI)

The fix turn: the three sentences weigh 81 bytes less, the opener 763 more (a second drawing of L1 by `<use>`, three classes and two rules; it stands at 8,870 bytes against 7,893 at the opening) and its notes 456. The strict build at 23:10 UTC weighs 15,635,998 bytes with every owner's work as it stood.

By my own hashes against my first snapshot (taken before the fix turn): 17 files under `work/build/guide` moved by my changes, +5,209 bytes in all, and two figures files under `work/handoffs/phase-2`, +543. The five plates FE2-03 names weigh 3 bytes less than before (`s-04-8-correct` 0, `s-04-8-failure` unchanged, `s-12-pattern-correct` -1, `s-12-watermark-correct` -2, `s-12-watermark-failure` 0). FE2-22 estimated about 2,000 bytes for the new row and it took 921; nothing ran over its estimate. My last strict build weighs 15,615,724 bytes with every owner's work as it stood at 22:08 UTC, against 15,595,414 at the opening.

Two files outside `work/build/guide` are generator outputs and moved with their generators: `work/handoffs/phase-2/20261110_Stage-B-Ch10-Figures.json` (the new pair's likeness and its record, +541 bytes) and `work/handoffs/phase-2/20261111_Stage-C-Round-1-Identity-Figures.json` (key `rule_12_4` alone: its 36 heights, `largest_that_passes` 232 to 268, and the two proportions; `ch17` and `date` are byte for byte the same).

## Moved exports

None. My stage 1 changes touch no kit export, and no file under `work/build/assets` or `work/build/tokens` differs from my first snapshot (11,472 files hashed at 21:05 and at 22:22 UTC).

## Not made

| Code | Source | Where | What is wrong | Suggested fix | Why not made | Status |
|---|---|---|---|---|---|---|
| EI3-1 | FE2-10; the editor's I19 | The identity proofs' avatar plate, `s-proofs-avatar` (`stage_a_identity_proofs.py`, `_b_tile()`) | B stands centered in the tile, and Rule 04.7's row now raises it 2 percent | The foot padding `_tile()` takes in `stage_a_identity_s04.py`, one clause | The file has no writer in this chat | Open, for the main session |
| EI3-2 | FE2-03 | `s-04-8-failure` | The finding lists it among five plates to re-place | None: its B already keeps its beak inside | The design director's Spec 16 leaves it as it is | Closed by Spec 16 |
| EI3-3 | The design director's Spec 16 | `s-12-watermark-correct`, the text block | The spec gives 310 px and the plate keeps 330 | 310, if the design director still wants it once the border-box measure is known | The clearance the spec asks for holds at 330, and 310 would wrap the words again | Open, for the design director |
| EI3-4 | The measure of December 15 | `s-12-pattern-correct` | B stands at 232 px where the measure now passes to 268 | `CROP_B_H = 268`, if the design director wants the largest B again | Spec 16 keeps every plate's size | Open, for the design director |
| EI3-5 | FE2-01; my reading of `END_CSS` | Rules 03.4, 04.1 and 04.6 | Three thresholds for one kind of switch: 1, 1.5 and 2 device pixels to the CSS pixel | One sentence that says why they differ, or one threshold | No answer named it at the time | Closed for the wordmark by the main session's rulings of 22:25 and 22:50 UTC and rows I16b to I18b, typed at 23:01 UTC; the 16 px size between 1x and 2x goes to Dustin |
| EI3-6 | My reading at 390 px | `s-04-8-correct` and the two watermark plates on a phone | The frame's first view ends left of the beak, since a true-size plate wider than the column scrolls | See EI3-8, which carries the design director's fix | Every wide true-size plate behaves so, and no finding names it | Replaced by EI3-8 |
| EI3-8 | The design director's L12 (the look, stage 1); the main session's ruling of 22:57 UTC | Rule 04.8's and Rule 12.2's correct plates at 390 px (`guide-shell.js`) | On a phone the true-size frame's first view ends left of the beak on Rule 04.8's cover and left of the whole watermark on Rule 12.2's pages, so the plate's point is off screen until the reader scrolls sideways | The design director's fix, as written: "These two frames open scrolled to their right end on a narrow screen (the frame's `scrollLeft` set to its full width once, at load), with the same "Scroll the frame sideways" line." | A new behavior of the shell that no answer names, and the plates have always opened so | Open, for Dustin's finishing pass |
| EI3-7 | The reset's proof | `S/a3/EI/plates_shot.cjs`, my capture of plates from two builds | A plate that did not change still differs by antialiasing when the page above it grew, since the figure's top falls on another fraction of a pixel (218,656.828 against 219,244.203 for `s-04-7-correct`) | Compare by measure on the page, as I did for the tiles, or draw each plate alone | Found at the end of the run | Open, a note for whoever compares plates across builds |

## Tested

- **The chains, before any edit:** the four generators on the untouched tree, each with hashes of 11,472 files before and after (Status, 21:09 UTC).
- **Every run after that** (the identity chain three times, chapter 10's builder twice, chapter 12's systems builder once, chapter 18's once, the crop's measure once), each under the lock with hashes before and after: only the files each change names moved. At the end, 19 output files of mine differ from the first snapshot, the five files of D4-222 hold their first bytes, and nothing under `work/build/assets` or `work/build/tokens` differs. The other eleven changed files under `work/build/guide` are chapters 16, 23 and 24's and the kit's manifests, other owners' work.
- **Words against the editor's rows,** by a word-level `git diff` of each chapter file after its run: I1 to I5, I9, I16 to I21 and I25 to I30 read as written, with curly apostrophes and no-break spaces as the files set them. I6, I7, I10, I11, I13, I14 and I22 to I24 are typed from the rows; I read each caption on its capture and each alt in `manifest-identity.json` against its row.
- **The reset:** the four items of R3, in their own section.
- **Strict builds into `S/a3/EI/b1` to `b4`,** each under the lock, after each group. Every warning in every one names another owner's region: the kit's plates older than `oa-app.mjs`, `timeline.js`, the report and print renderers and the brief's data file, and chapter 23's plates mid-change. The last, at 22:08 UTC: 466 rules, 27 warnings, all of chapters 24 and 25's kit plates. None names chapters 03, 04, 08, 09, 10, 12 or 18, the shell or the sprite. I repaired none of them.
- **`stage_c_ch18_build.py --check`:** current, at 21:14 and again at 22:22 UTC.
- **The likeness test** on Explain and Education, by chapter 10's builder with `icon_likeness_check.js`'s own functions: 0.9233, percentile 99.5; the run's distribution equals the stored one (7,750 pairs, flag 0.9091).
- **The crop's measure** (`stage_c_identity_round1.rule_12_4`), first as a dry run that wrote to scratch, then once into the figures file: at 232 px, 34.2 percent outside, one piece, 57.3 px from the words; largest that passes 268; one piece at 268 at every offset within 4 px. On my own raster of the master's path (`S/a3/EI/crop_measure.py`, 20 px to the unit, which gives the findings' own figures back: 34.5 percent for today's cover, 38.1 and 31.2 at 72 and 78 units): the three new crops are one piece with the beak whole, 34.7, 34.7 and 35.7 percent outside, and Rule 12.4's crop holds both at every offset within 4 px.
- **The changed plates read on a built page** (`S/a3/EI/b4/guide.html`; `b2` for chapter 10's), each figure captured at 1440 px at 1x and at 390 px at 2x and read by eye: `s-03-opener`, `s-04-7-correct`, `s-04-8-correct`, `s-10-9-correct`, `s-12-pattern-correct`, `s-12-watermark-correct`, `s-12-watermark-failure`. In each crop the beak stands whole inside the edge and B sinks through the foot; the opener shows four, the hairline, the label and three at 1440 px, and six lockups in one column at 390 px; the new row of Rule 10.9's plate sets Explain and Education with their words, IDs and 0.92.
- **The watermark's clearance, measured on the built plate:** Requests, item 3.
- **The tiles, measured on the page** (`S/a3/EI/tiles_measure.cjs`): all nine tiles of the two plates on the starting build and on mine. B's height is 0.58 of the tile and its center stands on the tile's center left to right in both; its rise is 0 before and 2.0 percent of the tile after (3.60 px at 180 px, 1.27 at 64, 0.96 at 48, 0.63 at 32).
- **Stage 2's two mechanisms,** in scratch (Contracts).
- **Every edited `.py` file compiles** (`py_compile` after each save). I edited no `.js` or `.mjs` file in the repository.
- **The fix turn** (23:01 to 23:14 UTC). The identity chain twice under the lock with hashes before and after: the first run moved four files (chapters 03 and 04, `manifest-identity.json`, `s-03-opener.html`), the second the opener alone, and the five files of D4-222 went back each time. A word diff of chapters 03 and 04 shows rows I16b, I17b and I18b and nothing else, and neither file holds "1.5 device". One strict build into `S/a3/EI/b5`: 466 rules, 19 warnings, every one a kit plate of chapters 24 and 25 (EP's), none mine.
- **The opener's baselines, read from the built page's layout** (`S/a3/EI/baseline_boxes.cjs`, 1440 px at 1x and 2x): L1's baseline and L3's wordmark's stand 0.005 px apart, S1's and L8's 0.03, L4's monogram's and L7's wordmark's 0.000, and the two names in each row share one top. L3's masthead master stands on a whole pixel (top 166,792). As painted (`baseline_probe.cjs`, the letters' feet by ink coverage): L1's feet stand level with L3's at 1x, half a device pixel over at 2x and a third at 3x, since the browser sets an inline drawing's box on device pixels; a margin of 11 px or 12 px in place of 11.36 measured worse or no better. Before the turn L3's wordmark stood 11.5 px over L1's.
- **The opener read on the built page** at 1440 px (1x) and 1024 px (1x) and at 390 px (2x) by eye: two columns at 1440 px with L1 and L5 at one width, one column at 1024 px, six lockups in one column at 390 px. **Compared with the build before the turn at the same depth** (both captured with everything before the figure hidden, each figure's top at 150 px): at 390 px the two pictures are the same down to S1; S1 alone differs, its capitals 40.9 px where they were 40; under S1 they are the same picture 2 px lower, 0 rows differing.

## Not tested

- `guide_check.js` on the page, at any width: I ran its `codeMatch` alone. Its self-test, axe, the keyboard paths, forced colors, the text and red tests and `fitSwitch` did not run on my build. The main session's check or the accessibility lead's turn covers them.
- `guide_build.py --self-test` and `sprite_check.js`: not run; I changed neither the build nor the sprite.
- The changed plates at 1024 and 360 px, in print, and under forced colors. The captures at 1440 px at 2x were taken and not read by eye, but for the tile row.
- `s-04-7-failure` and `s-04-8-failure` by eye on the built page; the first by measure only, the second by its unchanged bytes.
- A pixel compare of each changed plate against the starting build inside the region its decision names: my captures cannot give it (register row EI3-7). The tiles are proved by measure and the crops by geometry and by eye.
- The words of other owners' plates and every kit export: not mine to read.
- The identity chain's letterhead PDF (`--pdf`): never run.
- Stage 2's steps beyond the two mechanisms: no candidate master was placed in a build, since the identity designer builds each in its own scratch copy.
- The creative director's look has not happened yet. The design director's look and the editor's read are done (the look, stage 1; the editor's row I32), and the design director has not yet seen the opener as the fix turn built it.
- The fix turn's opener at 360 px, under forced colors and in print; the painted feet of L4 and L7 by coverage (my probe's reading of the monogram was not reliable, so that pair rests on layout and on the capture's last rows of ink, which stand within one device pixel at 2x).
