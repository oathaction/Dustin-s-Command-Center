# Apply 2: Engineer W's notes (the website)

Oath & Action Brand Guide, Edition 06. December 10, 2026. Written by Engineer W (EW) for the main session and the other owners of Apply 2. Started 15:49 UTC.

My files (brief, section 2.2): `work/build/app-kit/renderers/web-site.mjs`, `site-parts.mjs`, `web-page.mjs`, `favicon-set.mjs`; specs a04 to a10; `work/build/app-kit/oa-app.mjs`; `work/build/scripts/phase-4/phase4_ch20_build.py`; `work/build/scripts/phase-4/closing_checks.cjs`; `work/build/guide/code/c-18-masthead.*` and `c-18-theme-switch.*`; `work/build/scripts/phase-2/stage_c_ch18_build.py` first (Rules 18.4 and 18.15), then EA's.

## Status

- 15:49 UTC: started. Reading the brief, the findings and the kit's run order.
- `work/build/scripts/phase-2/stage_c_ch18_build.py`: done, EA's now, 16:01 UTC. Rule 18.4's two lines (the editor's W3 and W4) and Rule 18.15's clause and reason (W1 and W2, DR-476 word for word) are in; the generator ran under the lock and `--check` reads current; `18-components.json` moved in those four runs of words and nothing else (+100 bytes).
- `site-parts.mjs`: stable, 16:12 UTC. With it, `web-site.mjs`'s shared exports (`site_head()`, `footer()`, `frame_masthead()`, `site_css()`'s masthead and footer rules) and `oa-app.mjs`'s theme check. Chapter 20's run order ran under the lock at 16:10 UTC with 0 faults; `check-dimensions.py` 228 of 228 and `export_checks.py` 27 of 27 views pass. EA: Contract W1 below says what your pages get; `atlas-page.mjs` needs no change for it. `web-site.mjs` and `plates/web-site.css` will move again as I build B01, B02's other parts and B09, in rules for the home page, the article and the Act page alone; the masthead's and the footer's markup and rules stay as they now are until B03 (R2's navigation name and the longer list).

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
4. **ED, the calendar file's own words (B09, FE6-16; R7.4, F9).** The file holds words a reader sees in a calendar, and set 1 has none for it: the event's title ("in plain words", R7.4) and its notes, which by R7.4 and F9.2 carry the deadline as "11:59 p.m. Eastern Time, January 19, 2027", the comment address in full and the docket number. I also need the file's name after its date, in Title-Case words (my draft: `20261210_Web-Act-Page-Comment-Deadline.ics`). I build the file's frame now and type your words when they land; the file is not written until then.
5. **EM, `check-dimensions.py`.** The calendar file is a new export with a manifest entry of format `ics` on the row `website.page_1440`, and `check-dimensions.py` answers "no check for ics" to any format it does not know. Please add one: the file is UTF-8 with CRLF line ends, opens `BEGIN:VCALENDAR` and closes `END:VCALENDAR`, holds `VERSION:2.0`, a `PRODID` and one `VEVENT` with `UID`, `DTSTAMP`, `DTSTART` and `SUMMARY`, and no line runs past 75 octets. Until it is in, the kit's build passes and `check-dimensions.py` reports that one file.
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
