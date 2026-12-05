# Chat 15b: Engineer R notes (the report, its renderer and its reader)

Engineer R (oa-engineer), chat 15b fix pass, Phase 4. Owns `work/build/app-kit/renderers/report-page.mjs`, `plates/report-page.css`, `specs/a03-*`, `specs/a44-*`, `plates/a44.json`, `plates/a03.json`, `work/build/guide/code/c-24-report-reader.*`, and the kit's shared `oa-app.mjs`, `lib.mjs`, `check-dimensions.py`, `tools/export_checks.py`, `tools/app_plates.py` and the exports manifest. Scratch: `/tmp/claude-0/s/674283239149/scratchpad/c15b/fix/engineer-r/` (`$ER` below).

## Where I am

- 04:10 UTC: started. Read the role file, the fix brief whole, the review brief's sections 1, 3 and 8, DR-408, DR-409 and D4-1176, and my chat 15 predecessor's Contracts, Done, Not fixed and final kit run. Items: fix brief 4.2.1 (DR-409 in the build) and 4.2.2 (DD15-8, hyphenation from the editor's list). Building only into `$ER` until section 6 says "Readers done".
- 04:20 UTC: addendum 6.1 adds CE-4 (page 9's band draws four labels), CE-9 (page 7's table and reading guide if they fit, with the design director) and CE-16 (the reading PDF's lowercased "record"). Found that `oa-app.mjs build A44 --out X --exports Y` still writes `plates/a44.json` into the repository (`--plates` defaults to `work/build/app-kit/plates/`), so every scratch build here also passes `--plates $ER/plates`, a copy of the plates folder.
- 04:22 UTC: edits made in `report-page.mjs` and the two content files, not yet built: DR-409's check (R15b-C1 under Contracts), DD15-8's soft hyphens, CE-4, CE-16, CR-M2, CR-M3, CR-S1, CR-S4, CR-S16. Addenda 6.2 to 6.5 add ST-12 (waits on the design director's template), CR-S3 (waits on the design director's size), BR-S1, CD-M1, CD-M2, CD-M6, CD-S1, CD-S5, CD-S9, CD-S11, AX-2, AX-3, AX-5, AX-7, AX-8 and AX-9. One scratch build after the next batch.

## Shared-file edits (announced before each)

- 04:52 UTC: **`tools/app_plates.py`** (PR-1): a check that fails the guide's placement when one application type's style names a class that another type's plate markup carries (the kit's shared frame classes, `oa-app-*`, excepted). No placement changes; proof: the strict build's page before and after, byte for byte, and the check's report on today's plates. Engineer P and the main session told here.

## Routine calls

## Contracts

### R15b-C1. What the DR-409 check prints (`report-page.mjs`, written 04:40 UTC)

The build of A44 (and of A03, page 3 alone) measures every page's proof PNG with the kit's own `export_checks.share()` (Newsprint and Charcoal within 3 of the token in each channel, Prussian the same, red within 24) and prints, after the pages and before the reading PDF, one line a fact, each starting `  A44 Rule 05.1 (DR-409):`. Every figure is a percentage of the trim (the proof's 1,632 by 2,112 px, no bleed), rounded to one decimal (red to two).

- **Each page**, in order: `page N (G ground): Newsprint a, Charcoal b, Prussian c, red d percent; k dark panel(s)`, where G is `newsprint`, `charcoal` or `prussian` (the page's drawn ground) and a dark panel is the kit's chat 11 definition: an element painted Charcoal or Prussian, the page's own ground included, the outermost of nested ones, joined where they meet (`screen_shares.join_panels`) and kept at 1 percent of the page or more. A dark page counts one panel; a chip or a hairline is no panel.
- **Each spread** as the reader pairs them (page 1 alone, then 2 and 3, 4 and 5, ... 18 and 19, page 20 alone): `spread A and B: Newsprint a, Charcoal b, Prussian c, red d percent`, counted from the two pages' pixels together (never an average of rounded figures).
- **Each part** (an act of the running order that holds an opener): `part P, pages F to L: k dark page(s) (n, ...)`.
- **The cover**: `the cover, page 1: Newsprint a percent (60 to 85), k dark panel(s) (one at most), red d percent (5 at most): inside all three limits` (or `leaves` and what it leaves).
- **The booklet**: `the booklet, 20 pages together: Newsprint a, Charcoal b, Prussian c, red d percent; Newsprint inside 60 to 85` (or `outside`).

**Faults (the build stops):** the cover outside any of its three limits; a part holding more than one dark page; any page past 5 percent red; the booklet's Newsprint outside 60 to 85. Nothing else about the shares is a fault: a light page of running text at 92 percent Newsprint, or an opening spread at 49, prints as a fact. A03 builds page 3 alone, so it prints page 3's line and `1 of 20 pages drawn: the booklet, the parts and the cover are judged only where every page they hold is drawn`; its red limit still holds.

**Facts file:** the same figures go to the build's `OUT/a44/facts.json` under `rule_05_1`: `{"pages": [{n, ground, newsprint, charcoal, prussian, red, panels}], "spreads": [{pages, newsprint, charcoal, prussian, red}], "parts": [{part, pages: [first, last], dark: [n]}], "cover": {newsprint, panels, red, holds}, "booklet": {pages, newsprint, charcoal, prussian, red, holds}}`. The plate does not carry them (no plate carries its build's facts).

**For the editor:** quote a figure only from a build of record's output. The scratch build's figures are under "Tested"; the build of record after "Readers done" prints the figures to quote.

## Done

## Requests

## Not fixed

| Code | Source | Where | What is wrong | Suggested fix | Why not made | Status |
|---|---|---|---|---|---|---|

## Tested

## Not tested
