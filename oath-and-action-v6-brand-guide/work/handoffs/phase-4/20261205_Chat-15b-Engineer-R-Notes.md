# Chat 15b: Engineer R notes (the report, its renderer and its reader)

Engineer R (oa-engineer), chat 15b fix pass, Phase 4. Owns `work/build/app-kit/renderers/report-page.mjs`, `plates/report-page.css`, `specs/a03-*`, `specs/a44-*`, `plates/a44.json`, `plates/a03.json`, `work/build/guide/code/c-24-report-reader.*`, and the kit's shared `oa-app.mjs`, `lib.mjs`, `check-dimensions.py`, `tools/export_checks.py`, `tools/app_plates.py` and the exports manifest. Scratch: `/tmp/claude-0/s/674283239149/scratchpad/c15b/fix/engineer-r/` (`$ER` below).

## Where I am

- 04:10 UTC: started. Read the role file, the fix brief whole, the review brief's sections 1, 3 and 8, DR-408, DR-409 and D4-1176, and my chat 15 predecessor's Contracts, Done, Not fixed and final kit run. Items: fix brief 4.2.1 (DR-409 in the build) and 4.2.2 (DD15-8, hyphenation from the editor's list). Building only into `$ER` until section 6 says "Readers done".
- 04:20 UTC: addendum 6.1 adds CE-4 (page 9's band draws four labels), CE-9 (page 7's table and reading guide if they fit, with the design director) and CE-16 (the reading PDF's lowercased "record"). Found that `oa-app.mjs build A44 --out X --exports Y` still writes `plates/a44.json` into the repository (`--plates` defaults to `work/build/app-kit/plates/`), so every scratch build here also passes `--plates $ER/plates`, a copy of the plates folder.
- 04:22 UTC: edits made in `report-page.mjs` and the two content files, not yet built: DR-409's check (R15b-C1 under Contracts), DD15-8's soft hyphens, CE-4, CE-16, CR-M2, CR-M3, CR-S1, CR-S4, CR-S16. Addenda 6.2 to 6.5 add ST-12 (waits on the design director's template), CR-S3 (waits on the design director's size), BR-S1, CD-M1, CD-M2, CD-M6, CD-S1, CD-S5, CD-S9, CD-S11, AX-2, AX-3, AX-5, AX-7, AX-8 and AX-9. One scratch build after the next batch.

- 04:28 UTC: first scratch build (`$ER/build1.log`): DR-409's figures as D4-1176 counted them; 6 faults, all words or the caps check's own whitespace (fixed since).
- 04:34 UTC: in the renderer since: PR-6, PR-7, PR-9, AX-2, AX-3, AX-7, BR-S1 with AX-9, CD-S1, CD-S5, CD-S11 (in part), CR-S2, CR-S3, CR-S13; PR-1's check in `tools/app_plates.py`. Next: PR-3, then the build of record.

## Shared-file edits (announced before each)

- 04:32 UTC: **`tools/app_plates.py`** (PR-1): a check that fails the guide's placement when one application type's style names a class that another type's plate markup carries (the kit's shared frame classes, `oa-app-*`, excepted). No placement changes; proof: the strict build's page before and after, byte for byte, and the check's report on today's plates. Engineer P and the main session told here.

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

Each item with what changed (files: `work/build/app-kit/renderers/report-page.mjs` unless named).

- **4.2.1 DR-409 in the build.** `"shares": "report"` left `specs/a44-research-brief-01.json` and `specs/a03-report-page.json`. The renderer measures every page's ground, shares and dark panels (the kit's chat 11 definition, joined by `screen_shares.join_panels`), then prints each page, each spread, each part and the booklet as facts and fails only on DR-409's four limits (contract R15b-C1). A03 prints page 3's facts and its red limit. Scratch build 04:28 UTC: the cover 78.9 percent Newsprint, 0 dark panels, red 0.03; one dark page in each part (4, 8, 14); the opening spreads 49.0, 45.5 and 48.7 (facts); the booklet 73.9 Newsprint, 18.0 Charcoal, 4.3 Prussian, 0.28 red; no page past 5 percent red (page 20 at 3.93).
- **4.2.2 DD15-8.** Key confirmed: `A44.hyphenation`, printed by the generator since 04:11 UTC. `soft_hyphens()` rewritten: every listed break with four letters each side (so "unaffiliated" takes all three of its breaks, after 4, 7 and 8 letters; the design director's note counts "ated" as three, it is four), any case, text between tags only, never the block's last word. The line check now also fails a line that breaks a word where the list does not, and the same word broken on the same line in a neighbouring column (DD15a-1.7.2). Each page's output line names its soft hyphens. On the scratch build no block under 40 characters fails the rag test, so no page takes a soft hyphen: pages 1 to 20 break as the list allows, with no hyphenated line at all.
- **CE-4.** Page 9's band draws all four labels in columns 1, 4, 7 and 10, three columns each, glosses at most two lines (a fault past two); the design director's specs row agrees.
- **CE-9.** Not drawn: neither page 7's table nor its reading guide fits a slot (the design director's measures, 04:16 UTC, and the proof). The editor changes the claim.
- **CE-16.** The Illustrative chip's glue now holds the whole kicker, so each kicker is one run and takes its own case ("Report · The Public Record", "The record"); the build fails on two capitalised runs whose capitals match and whose case differs.
- **CR-M2 and CD-M1.** A page drawn in another form for a rule plate (page 5's photograph form) is set, measured and set again as the twenty pages are, and takes their collision test and template faults; its three texts start one unit under the longest head's last line.
- **CR-M3 and CD-M6.** `top_children()` lacked `<col>` among the void elements, so page 18's table never reached the `p18-table` view; fixed, a view now fails when a named part or its crop's end is missing, and the crop ends one unit under the second record's rule (`"until_pad": 16.5` in A44's content file).
- **CR-S1 and CD-M2.** Page 3's heads share one slot as tall as the longest head, so the three bodies start on one baseline.
- **CR-S2, CR-S3, CR-S13** (the design director's rows of 04:24 UTC). Page 11's evidence line moves to the chart label's row (330), ending in the chart label; page 12 gains its evidence line on 247.5 (the editor's `evidence_label` and `grade_line` still to come); page 13 takes page 12's head: Headline 32/33 on 115.5, the intro on 181.5, the evidence line on 247.5, the drawing from 264, notes on 561, the source line on 610.5, the rail from 561.
- **CR-S4.** The booklet map's numbers sit at each page's outer edge, as folios do.
- **CR-S16.** Page 19's L6 strip is placed by the lockmark's ink (7.95 to 116.5 of its 123.5 box), so its ink ends on 552 and its foot on 693; the colophon hangs 33 pt over that ink.
- **BR-S1 and AX-9.** The pillar line sets "→" between the words, each arrow hidden from the tags and the words block, with a plain space outside it.
- **CD-S1.** The cover's part numerals set in tabular figures.
- **CD-S5.** Page 12's cards drop their own names; the count words over each name it.
- **CD-S9.** Page 11's crop (`p11-head`) now takes the reading guide, the drawing, the notes and the source line; `p01-crop` left the content file, since the design director's generator places page 1's own view for Rule 24.5.
- **AX-2.** The reader's head is an h3 (`renderers/report-page.mjs` and `work/build/guide/code/c-24-report-reader.css`), each page's head an h4, subheads h5, lists as lists, page 5's quote a blockquote with its speaker in the figure's caption, rail notes a div.
- **AX-3.** Each part view's alt gains every run its crop draws that the alt does not carry ("Its words: ..."), as `kit-frame.mjs` does; a run still missing fails the build.
- **AX-7.** On pages 3, 6 and 7 the heading comes before its figure in the markup; every block keeps its drawn place.
- **PR-1 (the check).** `tools/app_plates.py`: a selector of one type's style whose classes another type's plate carries fails the guide build through the hook's warning, outside the seventeen type pairs approved chapters 16 to 23 share by design. A planted `.pp` rule against an atlas plate's `<svg class="pp">` fails it; the repository's plates pass; the hook's self-test passes.
- **PR-6.** The reading PDF's outline takes each heading's own words (Engineer P's `heading_words()`).
- **PR-7.** The booklet map paints the light pages' outlines first and the dark pages over them, so no black-plate line overprints Prussian.
- **PR-9.** `data-bl`, `data-artifact` and `data-template` leave every view once the checks have run; the build prints the bytes saved.
- **CD-S11 (in part).** A lone page sits centred in the opening's frame (`c-24-report-reader.css`), and the pacing strip carries a bar under each view that the reader's script shows for the view on screen (`c-24-report-reader.js`, `data-oa-strip`).

## Requests

## Not fixed

| Code | Source | Where | What is wrong | Suggested fix | Why not made | Status |
|---|---|---|---|---|---|---|

## Tested

## Not tested
