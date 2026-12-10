# Apply 2: Engineer A's notes (the atlas and the report reader)

Oath & Action Brand Guide, Edition 06. December 10, 2026. Written by EA, Engineer A, for the main session. Paths that start with `work/` are relative to the project folder. `S` is this chat's scratch, `/tmp/claude-0/s/869966954917/scratchpad`; mine is `S/a2/EA/`.

## Status

- 15:50 UTC: started. Read the brief, `CLAUDE.md`, the role file and my findings (B10, B16, B12, FE6-21, FE10-16, FE10-05, FE10-20, FE10-13, FE5-11, FE5-20, FE6-20, FE12-04, FE10-19, FE12-17, A1-EC-6).
- **The locator under 48em today (DR-478), confirmed at 15:55 UTC.** It shows at every width, 88 by 41 px at the right end of the breadcrumb row. Two readings agree. The renderer (`atlas-page.mjs`, the style's lines 788 to 792 at f2c641cf) writes `.ws.wa .wa-loc{display:none}` and shows it from 48em with `display:block`, and the breadcrumb's link rule four lines above, `.ws.wa .wa-crumbs a:not(.oa-chip){display:inline-flex}`, outranks both (four classes and a tag against three classes), so neither ever applies. The export `20261122_Atlas-Reform-R-23-Page.html` holds the same three rules, and its capture at 390 px, `20261122_Atlas-Reform-R-23-Page-390-Light.png`, draws the locator beside the breadcrumb with Wealth and Your household filled (my crop: `S/a2/EA/loc-390-today.png`). So DR-478 changes no drawing under 48em: the two dead rules leave the renderer, and Rule 21.1's Locator row and caption take the editor's words.
- 16:00 UTC: first edits saved, each file parsing: FE6-21, FE10-16, FE10-20 (the chip), FE10-13 (the chip and the two grade links), and the loop stepper's step 1 (B12, FE13-16 c). Not yet built.

## Requests

None yet.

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
