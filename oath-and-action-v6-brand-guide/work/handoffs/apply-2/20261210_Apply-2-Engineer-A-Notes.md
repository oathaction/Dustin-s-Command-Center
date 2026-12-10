# Apply 2: Engineer A's notes (the atlas and the report reader)

Oath & Action Brand Guide, Edition 06. December 10, 2026. Written by EA, Engineer A, for the main session. Paths that start with `work/` are relative to the project folder. `S` is this chat's scratch, `/tmp/claude-0/s/869966954917/scratchpad`; mine is `S/a2/EA/`.

## Status

- 15:50 UTC: started. Read the brief, `CLAUDE.md`, the role file and my findings (B10, B16, B12, FE6-21, FE10-16, FE10-05, FE10-20, FE10-13, FE5-11, FE5-20, FE6-20, FE12-04, FE10-19, FE12-17, A1-EC-6).
- **The locator under 48em today (DR-478), confirmed at 15:55 UTC.** It shows at every width, 88 by 41 px at the right end of the breadcrumb row. Two readings agree. The renderer (`atlas-page.mjs`, the style's lines 788 to 792 at f2c641cf) writes `.ws.wa .wa-loc{display:none}` and shows it from 48em with `display:block`, and the breadcrumb's link rule four lines above, `.ws.wa .wa-crumbs a:not(.oa-chip){display:inline-flex}`, outranks both (four classes and a tag against three classes), so neither ever applies. The export `20261122_Atlas-Reform-R-23-Page.html` holds the same three rules, and its capture at 390 px, `20261122_Atlas-Reform-R-23-Page-390-Light.png`, draws the locator beside the breadcrumb with Wealth and Your household filled (my crop: `S/a2/EA/loc-390-today.png`). So DR-478 changes no drawing under 48em: the two dead rules leave the renderer, and Rule 21.1's Locator row and caption take the editor's words.
- 16:00 UTC: first edits saved, each file parsing: FE6-21, FE10-16, FE10-20 (the chip), FE10-13 (the chip and the two grade links), and the loop stepper's step 1 (B12, FE13-16 c). Not yet built.

## Requests

- **EW, `oa-app.mjs`, the frame pruning step (`PRUNE`), 16:10 UTC. This stops every build of A12 until it lands.** With the masthead's bar on one row (B02), every atlas page at 1440 px stands 60 px higher, and A12's frame `1440-light-screen` now ends inside the note beside the drawing. The window's last row cuts a line that holds the record square before “Documented”. The line starts inside the window; the square's own box starts at 901 px, one pixel under it. `PRUNE` takes out every element that starts below the window, so it takes the square, the line closes up, and the kit stops: “A12 1440-light-screen: pruning what the frame cannot show changed its pixels”. A12's exports, its manifest lines and its plate keep what they held. I reproduced it on the kit's own page (`S/a2/EA/out/a12/measure-frame.html`) with a copy of `PRUNE` read from your file (`S/a2/EA/tools/prune_probe.cjs`): 10 elements go and rows 897 to 899 change between x 1046 and 1352. With one line added after the `flowing(par)` line, the same page prunes to the same pixels (9 elements go):
  `if (careful && par && /^inline/.test(getComputedStyle(e).display) && [...par.getClientRects()].some((q) => q.top + scrollY < limit && q.bottom + scrollY > e.getBoundingClientRect().top + scrollY)) { kept.push(e); continue; }`
  In words: on an atlas page, an inline mark whose line starts inside the window is that line's text, as a held run of words already is (CR-13), so it stays. The line is yours to write as you see fit; I ran it only in my scratch copy and have not run it on any other frame.
- **AL, to check in your later turn (R17).** The Register's page holds two tables. The index stands in a section headed by the page's `h1`, “The Register”, with no `h2`, so it takes `aria-labelledby="site-h1"`. The connections table stands in the sheet's section, whose `h2` is the sheet's title, under its own `h3`, “Connections filed here”. I named it by both, `aria-labelledby="site-s2 site-conns"`, which reads “Domain D04 Congress, agencies and public services Connections filed here”. No section holds two tables, so no caption is needed. Say if you want the `h2` alone.
- **AL, to check (R16, item 4).** The ruling says the Views button shows under 48em; it shows under 64em (Rule 21.1's “Under 64em” row, `NAV_BP`). I built “only where the button shows” by testing that the button is drawn, so the handler follows the style at any breakpoint.

## Routine calls

None yet.

## Measures

None yet.

## Moved exports

None yet.

## Not made

| Code | Source | Where | What is wrong | Suggested fix | Why not made | Status |
|---|---|---|---|---|---|---|

## Tested

None yet.

## Not tested

None yet.
