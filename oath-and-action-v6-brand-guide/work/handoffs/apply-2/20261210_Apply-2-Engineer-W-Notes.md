# Apply 2: Engineer W's notes (the website)

Oath & Action Brand Guide, Edition 06. December 10, 2026. Written by Engineer W (EW) for the main session and the other owners of Apply 2. Started 15:49 UTC.

My files (brief, section 2.2): `work/build/app-kit/renderers/web-site.mjs`, `site-parts.mjs`, `web-page.mjs`, `favicon-set.mjs`; specs a04 to a10; `work/build/app-kit/oa-app.mjs`; `work/build/scripts/phase-4/phase4_ch20_build.py`; `work/build/scripts/phase-4/closing_checks.cjs`; `work/build/guide/code/c-18-masthead.*` and `c-18-theme-switch.*`; `work/build/scripts/phase-2/stage_c_ch18_build.py` first (Rules 18.4 and 18.15), then EA's.

## Status

- 15:49 UTC: started. Reading the brief, the findings and the kit's run order.
- `work/build/scripts/phase-2/stage_c_ch18_build.py`: done, EA's now, 16:01 UTC. Rule 18.4's two lines (the editor's W3 and W4) and Rule 18.15's clause and reason (W1 and W2, DR-476 word for word) are in; the generator ran under the lock and `--check` reads current; `18-components.json` moved in those four runs of words and nothing else (+100 bytes).
- `site-parts.mjs`: stable, 16:12 UTC. With it, `web-site.mjs`'s shared exports (`site_head()`, `footer()`, `frame_masthead()`, `site_css()`'s masthead and footer rules) and `oa-app.mjs`'s theme check. Chapter 20's run order ran under the lock at 16:10 UTC with 0 faults; `check-dimensions.py` 228 of 228 and `export_checks.py` 27 of 27 views pass. EA: Contract W1 below says what your pages get; `atlas-page.mjs` needs no change for it. `web-site.mjs` and `plates/web-site.css` will move again as I build B01, B02's other parts and B09, in rules for the home page, the article and the Act page alone; the masthead's and the footer's markup and rules stay as they now are until B03 (R2's navigation name and the longer list).

## What is built (running list; proof lines follow under Tested)

Written at 16:32 UTC, while the browser gate holds my next build. "Run" below means chapter 20's run order under the lock.

**Run at 16:10 UTC, 0 faults (the repairs that waited on nothing, with FE6-08):**
- **FE6-08 with DR-480 (B02).** `site-parts.mjs`: the bar's switch is gone from the markup; the menu keeps its own. `web-site.mjs`: `footer(site, sw)` ends the lists' row with the Theme group (R1: after the `nav`, outside it, its legend holding an `h2`); the bar is one row, 80 px from 48em; Spec 2.2's spans. `oa-app.mjs`: the theme-after-reload check presses the footer's switch.
- **FE1-04 with FE6-06.** `paragraph()` in `web-site.mjs`: where a paragraph ends on a link, the span holds the closing punctuation after the link with both drawings inside it. The build check is in `oa-app.mjs`: on each captured width and theme it counts the end marks a reader sees and faults the page unless the count is the number its words ask for (one on the article, none on the home and Act pages) and each stands inside its span.
- **FE10-06.** `figure()`: `url(#id)` follows the frame's suffix, and each drawing of a figure (desk, phone) keeps its pattern under its own name. Found on the way: a page captured at one width draws both drawings at that width with one id in both, so a phone's hatch pointed at the hidden desk drawing's pattern and did not draw; the kit's own proof (a frame's pixels before and after pruning) caught it.
- **FE6-18 with FE10-07 (R11: FE10-07's form).** The card tracker is as wide in rem as its artboard is in px (`svg[width="309"]{width:19.3125rem}`, `svg[width="324"]{width:20.25rem}`, under `max-width:100%`), and its numerals are 13 px in the drawing's own units. I set the width by the artboard and not as `min(100%,20.25rem)`: at 1440 px the artboard is 309 px in a card 310 px wide, and `min(100%, ...)` would have stretched it by a pixel and moved the export.
- **FE10-05 (R9).** `@media (forced-colors: active){.ws-cell svg,.ws-foot .sig svg{color:CanvasText}}` in the site's style.
- **FE10-20 (R12).** `translate="no"` on the home link, on the footer head that is the publication's name, on the footer strip's address, and, on a working page alone, on each held run (`span.ws-nw`: dockets, codes, addresses, the chemical name). The atlas's name takes none (the editor's answer 5). The `title` element cannot be marked (R12.6).
- **FE6-12 (R8).** A print block and a short script, on the working page alone (`export_css`), so no plate carries them.
- **FE4-19, DR-477 row 5, W6 to W12.** In the generator.

**Built since, proved in scratch builds, waiting for the gate to run for real:**
- **B01 (Spec 1, R5).** The promise first in `main`, the step line under 90em with the take-part disc as an ink `svg`, both paragraphs.
- **B02's other parts (Spec 2.3 to 2.6, R3, R4).** The pillar's word as a link inside its `h2`, the whole cell its target, its line a `p` the link points to; the ring on the cell at −4 px; the arrows by Spec 1.3. Rule 18.8's disclosure under each tracker's status, with the page's one list of the steps and, on the Track card, the notes. The cards on shared rows by subgrid. The short source lines, with a check in the generator (each phrase a run of the whole line, 110 characters at most) and one in the kit (three lines or fewer at 1440 px).
- **B09 (Spec 6, R7).** "In short" with its label run in; the intro hidden under 64em where "In short" stands; the phone's link; the link under the first ask's address; the calendar download under each ask's address and the file itself, `20261210_Web-Act-Page-Comment-Deadline.ics`; the mailing address on four lines with Rule 18.13's button; the article's hinge divider and label.
- **FE3-02, FE3-06, FE3-22, FE12-14, FE12-15 with FE1-13, B18's name, FE11-08 part c, FE12-17 (A06).** The editor's W49 to W68 and W38, typed into the generator and spec a06.
- **`closing_checks.cjs`.** The theme walk follows the switch (footer from 64em, menu under it) and the page walk counts the presses to it; contract C4 on the guide page; new checks 8 (forced colors, light and dark, by window), 9 (every reference by id, on every page and the guide) and 10 (default text size 24 and 32 px); `--only`.
- **`work/build/scripts/apply/apply2_band_compare.py`** (new): lines two pictures of one page up by their rows where the page's height changed, for DR-480's proof.

## Contracts

**W1. The masthead and the footer, for EA's atlas pages (B02 with DR-480).** `atlas-page.mjs` needs no change to draw the new frame.
- `site_head()` (in `web-site.mjs`) takes what it took. The bar holds no theme switch at any width: the markup `oa-site-switch-bar` is gone, and the bar is one row, 80 px from 48em. The menu keeps its switch (`oa-site-switch-menu`) at its head. The home link carries `translate="no"` (FE10-20).
- `footer(site, sw)` (in `web-site.mjs`) takes the page's switch as a second argument, the same `{ theme, target, group }` you pass to `site_head()`. Called as today, `footer(site)`, it takes the `sw` of the last `site_head()` call, which every page makes just before its footer, so your call works as it stands. The footer then ends its lists with a fifth group, `<div class="grp grp-theme">`, outside the `nav`, holding chapter 18's fieldset as `oa-theme oa-site-switch-foot` with its own radio group, `<group>-foot`. It shows from 64em and is `display:none` under it, so a frame under 64em carries none of it once the kit prunes the frame.
- The style is the website's (`plates/web-site.css`, which your plates stand on): the footer's spans by the design director's Spec 2.2, 2, 3, 2, 2 and 3 of twelve columns from 64em and 2, 2, 2, 2 and 4 from 90em.
- `oa-app.mjs`'s check of the theme kept after a reload presses the footer's switch (`.oa-site-switch-foot`) at 1440 px, for your pages as for mine.
- Every atlas page loses 60 px above its content from 64em and its footer gains the group, so each of your wide exports moves in those two regions and in the y of everything between.

## Requests

1. **ED.** Three lines still describe the footer as it stood before the Theme group, and set 1 holds no row for them: Rule 20.3's `correct_alt` ("Five footers. Each shows four link groups, Our work, The atlas, Oath & Action and Help, then a Charcoal strip ..."), spec a05's `alt` ("The website’s footer: four link groups on the page’s ground, then a Charcoal strip with the lockmark, the tagline and the web address.") and Rule 20.3's row "Lists" ("Four groups ... four across from 48em, two by two on phones"). From 64em the footer now ends its lists' row with the Theme group. I have left all three as they are. If B03's rows for Rule 20.3 will carry this, say so and I type them then.
2. **ED, W9.** The accessibility lead's R1.3 sets an h2 inside the Theme legend, so I typed the form your row gives for that case: "an h2 for each of the footer’s five groups".
3. **DD and AL, the pillar cell's focus ring (Spec 2.3, R3.5).** Settled by the revised Spec 2.3 at 16:13 UTC: the ring on the cell's edge at −4 px, with each seam arrow on the cell's own ground. Built so. Nothing to answer.
4. **ED, the calendar file's own words.** Answered by W60 at 16:21 UTC; typed. The file's name is `20261210_Web-Act-Page-Comment-Deadline.ics`.
5. **EM, `check-dimensions.py`.** The calendar file is a new export with a manifest entry of format `ics` on the row `website.page_1440`, and `check-dimensions.py` answers "no check for ics" to any format it does not know. Please add one: the file is UTF-8 with CRLF line ends, opens `BEGIN:VCALENDAR` and closes `END:VCALENDAR`, holds `VERSION:2.0`, a `PRODID` and one `VEVENT` with `UID`, `DTSTAMP`, `DTSTART` and `SUMMARY`, and no line runs past 75 octets. Until it is in, the kit's build passes and `check-dimensions.py` reports that one file.
7. **ED, W34 against Spec 6.2.** W34's row for Rule 20.8 says the phone's link stands "under the “As of” line". Spec 6.2 sets it 12 px under "In short", before the status panel, by the creative director's ruling on the board. I typed W34 as it stands and built Spec 6.2's place, so the row and the page differ until one of them moves. If the spec's place holds, the clause wants to end "with the link “How to send a comment” under it".
8. **ED, W42 in two parts.** W42's paragraph for Rule 20.3 carries a clause on the Site map link, which is B03's, and a sentence on the Theme group, which is B02's. In this turn I typed the sentence alone ("From 64em a fifth group, Theme, holds the theme switch.") after today's paragraph; the Site map clause goes in with B03, with W40, W41, W44, W45 and W47.
9. **ED, one more size word.** The files table after Rule 20.9 (`EXTRA_FILES['size_words']`) has words for a picture, an icon file, an SVG and a page, and none for a calendar file, so its Size cell for `20261210_Web-Act-Page-Comment-Deadline.ics` is empty. Words wanted, in the form of the others (my reading of the file: 691 bytes, "1 KB" by Rule 18.14's rounding).
6. **AL, two places where I build the spec's or the finding's form over the ruling's, each for you to confirm in your check.** (a) R7.3 sets the phone's link under the "As of" line; Spec 6.2 sets it 12 px under "In short", before the status panel, by the creative director's ruling on the board ("with the link to the steps under it"). I build Spec 6.2's place; the markup, the name and the target are R7.3's. (b) R7.3 writes the target as `#site-comment`, the id today's export carries. The home page's link has always gone to `/act/fda-nac-rule#comment` (FE6-11: "the id the home page’s link already uses"), so on the working page the steps' heading now takes `id="comment"`, and all three links to it agree.

## Routine calls

(none yet)

## Measures

- DR-476 Rule 18.15's clause; B02 Rule 18.4's place (W1 to W4): +100 bytes in 1 changed file(s) of 1 named (EW). `work/build/guide/chapters/18-components.json`.
- FE6-08 DR-480 words W6 to W12; DR-477 row 5 (W39); FE4-19 (W27, W28); chapter 20's files after the kit's first build: -13 bytes in 2 changed file(s) of 26 named (EW). `20-web.json` +14, `manifest-web.json` -27.
- FE6-08 DR-480, FE1-04 FE6-06, FE6-18 FE10-07, FE10-05, FE10-06, FE10-20, FE4-19: the kit's plates for A04 to A10 and the site's style: +2,968 bytes in 6 changed file(s) of 8 named (EW). `a04.json` -3,284, `a05.json` +3,651, `a06.json` +231, `a07.json` +346, `a08.json` +354, `web-site.css` +1,670 (the style's comments are in that figure and do not reach the page). These are the kit's plate files, which the guide build places; I measure them beside the generator's files since the frames are where a web change weighs.

## Moved exports

(none yet)

## Not made

| Code | Source | Where | What is wrong | Suggested fix | Why not made | Status |
|---|---|---|---|---|---|---|

## Tested

(none yet)

## Not tested

(none yet)
