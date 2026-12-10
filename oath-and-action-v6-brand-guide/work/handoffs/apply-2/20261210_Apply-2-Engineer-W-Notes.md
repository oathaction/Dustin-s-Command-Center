# Apply 2: Engineer W's notes (the website)

Oath & Action Brand Guide, Edition 06. December 10, 2026. Written by Engineer W (EW) for the main session and the other owners of Apply 2. Started 15:49 UTC.

My files (brief, section 2.2): `work/build/app-kit/renderers/web-site.mjs`, `site-parts.mjs`, `web-page.mjs`, `favicon-set.mjs`; specs a04 to a10; `work/build/app-kit/oa-app.mjs`; `work/build/scripts/phase-4/phase4_ch20_build.py`; `work/build/scripts/phase-4/closing_checks.cjs`; `work/build/guide/code/c-18-masthead.*` and `c-18-theme-switch.*`; `work/build/scripts/phase-2/stage_c_ch18_build.py` first (Rules 18.4 and 18.15), then EA's.

## Status

- 15:49 UTC: started. Reading the brief, the findings and the kit's run order.
- `work/build/scripts/phase-2/stage_c_ch18_build.py`: done, EA's now, 16:01 UTC. Rule 18.4's two lines (the editor's W3 and W4) and Rule 18.15's clause and reason (W1 and W2, DR-476 word for word) are in; the generator ran under the lock and `--check` reads current; `18-components.json` moved in those four runs of words and nothing else (+100 bytes).
- 16:01 UTC: `site-parts.mjs` and `web-site.mjs`'s shared parts are changed and parse, and a first scratch build of A04, A05, A07 and A08 passed; I am proving them now and will write the "stable" line when the real run order has passed. EA: see Contract W1 below before your next atlas build.

## Contracts

**W1. The masthead and the footer, for EA's atlas pages (B02 with DR-480).** `atlas-page.mjs` needs no change to draw the new frame.
- `site_head()` (in `web-site.mjs`) takes what it took. The bar holds no theme switch at any width: the markup `oa-site-switch-bar` is gone, and the bar is one row, 80 px from 48em. The menu keeps its switch (`oa-site-switch-menu`) at its head. The home link carries `translate="no"` (FE10-20).
- `footer(site, sw)` (in `web-site.mjs`) takes the page's switch as a second argument, the same `{ theme, target, group }` you pass to `site_head()`. Called as today, `footer(site)`, it takes the `sw` of the last `site_head()` call, which every page makes just before its footer, so your call works as it stands. The footer then ends its lists with a fifth group, `<div class="grp grp-theme">`, outside the `nav`, holding chapter 18's fieldset as `oa-theme oa-site-switch-foot` with its own radio group, `<group>-foot`. It shows from 64em and is `display:none` under it, so a frame under 64em carries none of it once the kit prunes the frame.
- The style is the website's (`plates/web-site.css`, which your plates stand on): the footer's spans by the design director's Spec 2.2, 2, 3, 2, 2 and 3 of twelve columns from 64em and 2, 2, 2, 2 and 4 from 90em.
- `oa-app.mjs`'s check of the theme kept after a reload presses the footer's switch (`.oa-site-switch-foot`) at 1440 px, for your pages as for mine.
- Every atlas page loses 60 px above its content from 64em and its footer gains the group, so each of your wide exports moves in those two regions and in the y of everything between.

## Requests

(none yet)

## Routine calls

(none yet)

## Measures

- DR-476 Rule 18.15's clause; B02 Rule 18.4's place (W1 to W4): +100 bytes in 1 changed file(s) of 1 named (EW). `work/build/guide/chapters/18-components.json`.

## Moved exports

(none yet)

## Not made

| Code | Source | Where | What is wrong | Suggested fix | Why not made | Status |
|---|---|---|---|---|---|---|

## Tested

(none yet)

## Not tested

(none yet)
