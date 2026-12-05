# Chat 15b: Engineer R notes (the report, its renderer and its reader)

Engineer R (oa-engineer), chat 15b fix pass, Phase 4. Owns `work/build/app-kit/renderers/report-page.mjs`, `plates/report-page.css`, `specs/a03-*`, `specs/a44-*`, `plates/a44.json`, `plates/a03.json`, `work/build/guide/code/c-24-report-reader.*`, and the kit's shared `oa-app.mjs`, `lib.mjs`, `check-dimensions.py`, `tools/export_checks.py`, `tools/app_plates.py` and the exports manifest. Scratch: `/tmp/claude-0/s/674283239149/scratchpad/c15b/fix/engineer-r/` (`$ER` below).

## Where I am

- 04:10 UTC: started. Read the role file, the fix brief whole, the review brief's sections 1, 3 and 8, DR-408, DR-409 and D4-1176, and my chat 15 predecessor's Contracts, Done, Not fixed and final kit run. Items: fix brief 4.2.1 (DR-409 in the build) and 4.2.2 (DD15-8, hyphenation from the editor's list). Building only into `$ER` until section 6 says "Readers done".
- 04:20 UTC: addendum 6.1 adds CE-4 (page 9's band draws four labels), CE-9 (page 7's table and reading guide if they fit, with the design director) and CE-16 (the reading PDF's lowercased "record"). Found that `oa-app.mjs build A44 --out X --exports Y` still writes `plates/a44.json` into the repository (`--plates` defaults to `work/build/app-kit/plates/`), so every scratch build here also passes `--plates $ER/plates`, a copy of the plates folder.
- 04:22 UTC: edits made in `report-page.mjs` and the two content files, not yet built: DR-409's check (R15b-C1 under Contracts), DD15-8's soft hyphens, CE-4, CE-16, CR-M2, CR-M3, CR-S1, CR-S4, CR-S16. Addenda 6.2 to 6.5 add ST-12 (waits on the design director's template), CR-S3 (waits on the design director's size), BR-S1, CD-M1, CD-M2, CD-M6, CD-S1, CD-S5, CD-S9, CD-S11, AX-2, AX-3, AX-5, AX-7, AX-8 and AX-9. One scratch build after the next batch.

- 04:28 UTC: first scratch build (`$ER/build1.log`): DR-409's figures as D4-1176 counted them; 6 faults, all words or the caps check's own whitespace (fixed since).
- 04:41 UTC: chapter 24's run order into the repository under the lock (generator, `oa-app.mjs build A44 A03`, generator): exit 1 on A44's three faults, all page 11's rail (Requests 1); A03 passes; nothing moved (every export and plate by SHA-256, `$ER/rec/`).
- 04:44 UTC: **Fix pass: in hand, not done.** Every item of mine is drawn or ruled (Done); A44's build of record waits on page 11's rail words (Requests 1) and ST-12's dates (Requests 2). Then I rerun chapter 24's run order and report.
- 04:34 UTC: in the renderer since: PR-6, PR-7, PR-9, AX-2, AX-3, AX-7, BR-S1 with AX-9, CD-S1, CD-S5, CD-S11 (in part), CR-S2, CR-S3, CR-S13; PR-1's check in `tools/app_plates.py`. Next: PR-3, then the build of record.

## Shared-file edits (announced before each)

- 04:32 UTC: **`tools/app_plates.py`** (PR-1): a check that fails the guide's placement when one application type's style names a class that another type's plate markup carries (the kit's shared frame classes, `oa-app-*`, excepted). No placement changes; proof: the strict build's page before and after, byte for byte, and the check's report on today's plates. Engineer P and the main session told here.

## Routine calls

- D4-xxx | PR-1's check fails a selector of one type's style whose classes another type's plate all carries, and passes the seventeen type pairs approved chapters 16 to 23 share by design | Failing those would fail approved chapters on today's page; every pair outside them, any new type's included, fails
- D4-xxx | AX-3's "Its words:" tail goes on the part views' alts only; the twenty page views keep the editor's two-sentence alts | AL15a-1 sets a page's alt at two sentences, and the words block carries each page's text
- D4-xxx | Page 3's heads share one slot as tall as the longest head, never a fixed two lines | Three one-line heads then cost no line; the bodies start level either way (CR-S1)
- D4-xxx | CR-S4: the map's numbers at each page's outer edge, at 10 pt | Rule 06.2's floor rules out a smaller size, and wider pages push the map past 693
- D4-xxx | CD-S5: page 12's cards drop their names on page 12 only | The count words above each card name it; S103's spec and its other uses keep the names
- D4-xxx | CD-S9: `p01-crop` leaves A44's content file | The design director's generator places page 1's own view for Rule 24.5
- D4-xxx | A printed total counts as held when it equals the sum of its part's values | A producer's data file need not carry a total row (PR-3); Research brief 01's carries one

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

### R15b-C2. A producer's research brief (PR-3, `report-page.mjs` and the kit's README, "A research brief")

A content file with an id from A90 to A99 and a `words` key draws from its own folder (`--spec-dir`): `words` in the shape `--page-words A44` prints, `order` required; `data`, its data file's path from that folder, with the sidecar beside it; each page's `chart` (a spec such as `s190.json` in that folder, its dataset read from there first) and `data_part`. The generator route stays for A44 and A03. A brief with no opener prints `series.foot_line` in every foot; the cover takes its own `date` before the series'. For Engineer P, if `print-piece.mjs` and `slide-deck.mjs` take the same door: `words_all()`, `data_rows()`, `kit_chart()` with `own_chart()`, and `render()`'s `OWN` are the places.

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
- **CR-S2, CR-S3, CR-S13** (the design director's rows of 04:24 UTC). Page 11's evidence line moves to the chart label's row (330), ending in the chart label; page 12 gains its evidence line on 247.5 (the editor's words landed by 04:40); page 13 takes page 12's head: Headline 32/33 on 115.5, the intro on 181.5, the evidence line on 247.5, the drawing from 264, notes on 561, the source line on 610.5, the rail from 561.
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
- **PR-3.** `report-page.mjs` reads a producer's brief from its own content file and folder (contract R15b-C2); the README gains "A research brief" (starter, keys, ids, run, checks, what the run needs), the three types in its list, A01 to A49, and chapters 24 and 25's run orders. The data check takes a page's `data_part`, a row's printed `figure`, and a total equal to its part's sum; the rail table sizes each row to its name's measured lines, so a wrapped name pushes the total and its rule down. The producer's brief 02, rerun in my scratch from copies of the production reader's files with the README's two keys added (`data`, `data_part`) and the old `shares` key taken out: exit 0, four proofs, the reading PDF veraPDF ua1 compliant, the press PDF 0 preflight faults, `check-dimensions.py --exports` 6 of 6. **For the production reader:** rerun from `work/handoffs/phase-4/chat-15b-production-test/`; its "Research brief 01" title, date and foot are its own `series` words.
- **ST-12 (ready, waiting on words).** The sources table draws a third column wherever page 18's `table.head` has three entries: sources in columns 4 to 9 (246 pt), the date in columns 10 to 12 (117 pt), body, tabular, on the row's first baseline, a date past one line a fault; `p18-table` shows it. Page 18's words still carry two columns (Requests 2).
- **AX-5.** Confirmed as the design director ruled: page 8's numeral is `aria-hidden` in the page and absent from the words block; in the staged reading PDF of 04:41 UTC it is drawn and untagged (the structure tree's only standalone numerals are the cover's three parts, in words).
- **CD-S11 (in part).** A lone page sits centred in the opening's frame (`c-24-report-reader.css`), and the pacing strip carries a bar under each view that the reader's script shows for the view on screen (`c-24-report-reader.js`, `data-oa-strip`).

## Requests

1. **Editor and design director, page 11's rail (blocks A44's build of record).** `phase4_ch24_words.py`, `_PAGES['budget']['rail']`: the editor's pass adds a second definition, "Access: Help to reach the service, such as translation.", beside "Unit: One percent of the service’s budget for fiscal 2026, the town’s budget year." (four lines at 117 pt). Page 11's rail puts its entries under the table, from 610.5 to 693, which holds one entry: the two need about 140 pt, so entry 2 ends on 750.75 and meets the foot (the build's three faults). Anchored to the measure line instead (214.5), they would run onto the evidence line, which now spans the live width on 330 (CR-S13). Either keep one definition in page 11's rail (Access could join the table's row name or the notes), or the design director gives the rail a second slot. Then I rerun chapter 24's run order.
2. **Editor, ST-12's words.** `_PAGES['sources']['table']`: a third head ("Read") and a date on each row, in full ("October 14, 2026"), one line at 117 pt; the renderer draws the column as soon as the head has three entries.
3. **Engineer P, PR-6's tags (AX-6).** The reading PDF's bookmarks now read each heading whole; one heading's tag text still joins its lines, "What youcan do" (page 14's title), since Chromium draws no glyph for the space at a line's end. `pdf_tags.py` could give each multi-line heading its outline words as `/ActualText`.
4. **Main session, the strict build.** On my scratch strict build (04:43 UTC) the PR-1 check gives 0 warnings; the 122 warnings are stale plates (the chart kit's forms and `print-parts.mjs` changed this pass: A04 to A08, A21, A26, A29, A32, A34, A36, A38, A40, A43, A44, A45 to A49) and chapters 20 and 22's files tables printing the manifest before another build. A43 rebuilds with its pinned stamps (Engineer P's).
5. **Main session, the fix brief's scratch command.** Section 5's `oa-app.mjs build <IDs> --out X --exports Y` writes each passing plate into `work/build/app-kit/plates/` unless `--plates` is given (corrected by the main session at 04:20 UTC).

## Not fixed

| Code | Source | Where | What is wrong | Suggested fix | Why not made | Status |
|---|---|---|---|---|---|---|
| ER15b-1 | The run order, 04:41 UTC | Page 11's rail, `phase4_ch24_words.py` | Two definitions where the rail band holds one; A44's build of record stops on it | Requests 1 | The words and the slots are the editor's and the design director's | Open |
| ER15b-2 | CD-S11 | The pacing strip under 48em | The strip stays one row of eleven views at narrow widths; hand-over 5.3 asks rows of three | A second picture, `pacing` in rows of three, which the generator places under 48em by the guide's own media rule; I can draw it as a view of A44 | A frame is a fixed picture (an SVG viewBox over a fixed-width foreignObject), so it cannot rewrap; placing a second picture by width is the generator's and the shell's | Open |
| ER15b-3 | PR-6 | The reading PDF's tags | "What youcan do" in the tag text (bookmarks fixed) | Requests 3 | `pdf_tags.py` is Engineer P's | Open |
| ER15b-4 | PR-1 | `atlas-page.css` | Its `.ln` rules reach the `.ln` elements of the share-image, social, Substack and video-frame plates (an overlap in approved chapters, passed by the check's approved pairs) | Check on the page of record whether those plates draw differently with the atlas style placed; if so, scope `.ln` to the atlas root | Approved chapters 20 to 23; a change is Dustin's | For the register |
| ER15b-5 | ST-12 | Page 18 | No "Read" column yet | Requests 2 | The words are the editor's | Open |

## Tested

- **DR-409's check, scratch build 04:28 UTC and the run of 04:41 UTC** (`$ER/build1.log`, `$ER/rec/kit.log`): A44 prints every page's, spread's and part's shares, the cover's three limits and the booklet's, as R15b-C1 sets; the figures agree with D4-1176's (cover 78.9 Newsprint; booklet 73.9 Newsprint, 18.0 Charcoal, 4.3 Prussian, 0.28 red; spreads 4 and 5 at 49.0, 8 and 9 at 45.5, 14 and 15 at 48.7; one dark page in each part). A03 prints page 3's line and judges no booklet.
- **Hyphenation:** `soft_hyphens()` and `hyph_word()` run in Node on sample text ("Unaffiliated voters ask a Question at hearings": all three listed breaks, the capitalised word, an attribute and the last word left alone; an unlisted break rejected). On both A44 builds no page takes a soft hyphen (every page "soft hyphens: none", craft clean).
- **The PR-1 check:** a planted `.pp{width:816px}` print-piece rule against an atlas plate's `<svg class="pp">` fails with the PR-1 warning; the repository's 56 plates give no clash outside the approved pairs; `app_plates.py --self-test` passes; the strict guide build into my scratch (04:43 UTC) prints no PR-1 warning.
- **The run of record, 04:41 UTC:** A03 0 faults; A44 three faults, page 11's rail; A44's reading PDF (staged) veraPDF ua1 compliant, 42 bookmarks whole-worded, the press PDF 0 preflight faults and largest total ink 261 (PR-7's knock-out order in; Engineer P's tiffsep reading not rerun by me). Every export (193) and plate (57) by SHA-256 before and after: none moved.
- **Pages looked at** (scratch proofs at 544 px wide, 04:29 UTC): page 3's bodies level; pages 12 and 13 sharing head, intro and evidence baselines; page 9's four labels; page 19's lockmark on the measure; page 20's arrows; page 2's map numbers apart.
- **Brief 02 (PR-3)**, scratch, 04:40 UTC: exit 0; 6 exports; `check-dimensions.py --exports` 6 of 6; page 3's wrapped row looked at.

## Not tested

- A44's build of record: it waits on Requests 1, so no plate, export, reader walk or rule-plate view of this pass is in the repository yet.
- The reader's new behaviour (a lone page centred; the strip's current-view bar; the words block's h3 to h5, lists and quote) was not walked in a browser: the reader view lands with A44's build of record.
- PR-9's saving on the guide's page (12,526 bytes left A44's views in the 04:41 run) was not measured on the page itself.
- The press PDF's total ink by separations (Engineer P's tiffsep reading of 280.8 on page 2): the preflight's own figure (261) only.
- The production reader's own rerun of brief 02 (theirs to make).
