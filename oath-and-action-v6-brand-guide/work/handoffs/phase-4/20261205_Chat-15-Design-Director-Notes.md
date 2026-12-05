# Chat 15: design director's notes

Started 01:15 UTC, December 5, 2026. Owner: oa-design-director (new run). Brief: `20261205_Chat-15-Brief.md`, section 4.1.

## Where I am

- 01:15 UTC: notes written; read the specs, the words, chat 15a's handoff, the creative director's second pass, V5's pages and the comps.
- 01:21 UTC: item 1 done (ten corrections in place).
- Running order: done, 01:27 UTC. `20261205_Chapter-24-Twenty-Page-Specs.md`, hand-over 1: done, the creative director's, the editor's and Engineer R's now, 01:27 UTC.
- Next: the `--page-words` skeleton of both generators (Contracts below), then hand-overs 2 and on (the templates).

## Routine calls

## Contracts

### DD15-C1. `--page-words`, both generators (skeletons written 01:28 UTC; run and printed)

Agreed with Engineer R's R15-C2 as amended at 01:26 UTC and the editor's module shape (their "Contracts"): the generator imports the editor's module and prints its words unchanged, so neither the editor nor Engineer R changes a key for me.

- `python3 -I work/build/scripts/phase-4/phase4_ch24_build.py --page-words A44` prints `{"A44": {"series", "locked", "pages", "reader", "order", "report", "pacing_alt"}}`:
  - `pages`: the editor's `page_words('all')`, a list in reading order, each page with `number`, `slug`, `side`, `name`, `template`, `tone`, `kicker`, `label`, `alt`, `foot` and its template's slots as the editor names them.
  - `reader`: `READER` with `reader_lists()` merged in.
  - `report` and `pacing_alt`: from the editor's `a44_words()`.
  - `order`: the twenty-page running order, one entry a page, `{"n", "slug", "template", "side", "tone", "act", "red", "lockmark"}`, checked on every run (pages 1 to 20, no dark pages facing, one working red and one lockmark a spread, openers on versos, no red on Prussian). Engineer R's `a44-research-brief-01.json` "pages" list follows it.
- `--page-words A03` prints `{"A03": the editor's A03}`; `--page-words all` prints both.
- `python3 -I work/build/scripts/phase-4/phase4_ch25_build.py --page-words A45` (to `A49`, or `all`) prints `{"A45": {"piece": "P01", ...the editor's piece words...}}`; runs stay runs. The ids, my proposal for Engineer P (who names the spec files): **A45** the explainer (P01, two faces), **A46** the letterhead (P02), **A47** the three slides as one deck (P03 to P05, printed as `{"pieces", "slides": [...]}`), **A48** the poster (P06), **A49** the tent (P07).
- Neither generator writes anything yet; both refuse to write a chapter until it is built (item 4).

### DD15-C2. The twenty pages' slugs and templates (for the editor's `ORDER` and Engineer R's templates)

| n | slug | template (renderer name) | tone |
|---|---|---|---|
| 1 | `cover` | `cover` | light |
| 2 | `contents` | `contents` | light |
| 3 | `summary` | `summary` (named Key findings in this issue) | light |
| 4 | `opener_1` | `opener` | dark |
| 5 | `question` | `narrative` | light |
| 6 | `household` | `case-study` | light |
| 7 | `day` | `feature-chart` (new, T13) | light |
| 8 | `opener_2` | `opener` | prussian |
| 9 | `reading_key` | `reading-key` (new, T14) | light |
| 10 | `route` | `system-map` | light |
| 11 | `budget` | `evidence` | light |
| 12 | `revised_route` | `comparison` | light |
| 13 | `timeline` | `timeline` (new, T15) | light |
| 14 | `opener_3` | `opener` | dark |
| 15 | `action` | `action` (its no-card form) | light |
| 16 | `meeting` | `ask` (new, T16) | light |
| 17 | `after` | `follow-through` (new, T17) | light |
| 18 | `sources` | `sources` | light |
| 19 | `notes` | `notes-colophon` (new, T18) | light |
| 20 | `back` | `back-cover` | dark |

The new templates' slot names arrive in hand-overs 2 to 4 of the twenty-page specs, lower case with underscores (R15-C2's rule). `tone` takes a third value, `prussian`, for page 8.

## Words for

Rows for the editor's modules (`phase4_ch24_words.py`, `phase4_ch25_words.py`). Keys are proposals; the editor's "Contracts" names the real ones.

| Key (proposed) | Where | What I need | Fit |
|---|---|---|---|
| `HYPHENATION` | Both modules, one dict | Each word that may break in a narrow measure, written with its allowed break: eight letters or more, four or more letters each side ("resi-dent" is allowed; "ser-vice" and "an-swer" are not, being seven and six letters) | Only words in columns of 4 or fewer columns |
| R05.6 head | Page 5, column 1 | A one-line H4 head for the first column, so the three columns share their datums | At most 19 characters |
| R05.7 | Page 5, column 2 head | "Where a resident can take part" cut to one line | At most 19 characters |
| R08.4 | Page 8 intro | Cut to two lines of 418 pt | About 115 characters |
| R09.6 | Page 9 chart title | The hard break "One household keeps 20 of its 100 units / after the bills." | Two lines |
| R11.19 | Colophon | Add the contact as "the editor" (DR-102) and oathandaction.org with its Illustrative label (DR-308) | Two lines of 94 characters |
| R11.18 | L6, read aloud | "the editorial signature (L6)" in place of V5's "L4 box and tagline" | |
| P01.12 | Explainer back, grade line | One line after the chip | At most 60 characters |
| P04.3 | Content slide body | Cut to four lines in columns 1 to 8 | About 180 characters |
| P04.4 short | Content slide footer row | A short source line; the whole P04.4 goes to the speaker notes | At most 60 characters |
| P05.3 | Data slide title | Two lines, broken by sense, stating S04's finding | Two lines of about 38 characters |
| P05.7 short | Data slide footer row | A short source line in DR-373's form; the whole P05.7 to the speaker notes | At most 60 characters |
| P02.5 | Letterhead | Recast so "H.99011." does not leave the first line at 58 percent of the measure (creative director, fault 10) | |

## Done

### Item 2: the 20-page running order, 01:22 to 01:27 UTC

Hand-over 1 of `20261205_Chapter-24-Twenty-Page-Specs.md`: three acts (pages 4 to 7, 8 to 13, 14 to 19), openers on versos 4, 8 and 14 (act two's on Prussian), the case study spread 6 and 7, the center spread 10 and 11 (route and budget, printed whole on the center sheet), the figure spread 12 and 13, two working reds (pages 11 and 16), eighteen templates (twelve raised from chat 15a's, six new: T13 Feature chart, T14 Reading key, T15 Timeline, T16 The ask, T17 Follow-through, T18 Notes and colophon), color shares stated, and the paragraph on what makes it better than V5's and the comps.

### Item 1: the ten items under 4 (15a-MS-1), corrected in place in `20261201_Chapter-24-25-Specs.md`, each marked "(chat 15)", 01:16 to 01:21 UTC

Engineers R and P build from these numbers.

1. **Hyphenation** (section 1.7, item 2). The engine no longer hyphenates. Every block sets `hyphens: manual` and `lang="en-US"`. A word can break only at a soft hyphen the build places. It places one only in a measure under 40 characters whose block fails the rag test, only in a word of eight letters or more with four or more letters each side (the `8 4 4` the creative director asked for), and only at a break the editor's module lists (`HYPHENATION`, Words for). Never two hyphenated lines in a row, never in a figure, name, heading, label, quote or source line, never the same word at the same height in a neighbouring column. Engineer R's renderer reads the rendered lines and fails a page on any of these, on the rag test or on a widow.
2. **Page 3's empty band** (R03). The rail follows the parts: evidence line on 445.5 (three units under the parts' last baseline, 396), rules 478.5, figures 528, captions 544.5 to 572, source line 610.5. The open space falls at the foot. "Short and long" says the rail sits three units under the parts wherever they end, the source line never past 693.
3. **Page 5, both forms** (R05). Attribution on the first unit 33 pt or more under the quote's last baseline (264 under this issue's two-line quote). Every column takes a one-line head on 528 and its text from 544.5, column 1 included (a head for R05.6 and a cut R05.7 are Words for rows). A short-form row: one column in columns 1 to 8, R05.6 from 313.5, heads 33 pt under the block above. The 20-page edition raises this form.
4. **Page 8** (R08). Intro two lines (181.5, 203.5; editor cuts R08.4 to about 115 characters); chip on 247.5, about 31 pt clear of the intro; the 8.1 positions written into the rows (names 280.5, counts 346.5, words 363, notes 379.5, cards 396 to 577.5); row numbers matched to the words file (R08.1 to R08.29). Section 1.7, item 6 adds the 12 pt hang for numbered lists, tabular numbers, inside a card from its padding.
5. **Page 9's widow** (R09). R09.6 breaks by sense, "One household keeps 20 of its 100 units / after the bills."; title on 280.5 and 297, so the chip clears it by about 17 pt; measure line 313.5, chart label 363, drawing 379.5 to 577.5, table head 396 with rows 429 to 528, notes 610.5 to 693 (7 lines).
6. **Page 11** (R11). L6 placed by its ink: the wordmark's ink on x 48, the lockmark's ink ending on x 552, about 1.20 times its minimum (ink 88.5 percent of the box on the specimen's drawing), the lockmark's ink foot on 693. Engineer R measures the ink as placed. Colophon names "the editor" (DR-102) and the web address with its label (DR-308), and R11.18 reads aloud as "the editorial signature (L6)" (Words for).
7. **Explainer** (P01, back face). The grade line fits one line on 66 (editor cuts P01.12 to 60 characters); a forced wrap starts under its own first letter. Each count returns to its bar's end (DV15a-1, item 4). Amended 01:31 UTC on the data lead's DV15-3: S106 draws its desk arrangement across all twelve columns (641 kit px) from 264, the total (50 states) prints in the measure line, the table goes to the reading PDF and the alt, no printed States column; the type notes move under the bars (495 to about 563.75) and the Louisiana note and sources set in two columns from 594, ending by 693.
8. **Content slide** (P04). Body in columns 1 to 8, four lines (672 to 888), the editor cuts P04.3 to about 180 characters. A footer row on 1032 holds the short source line (one line, 60 characters at most) at the left and the footer at the right; the whole line goes to the speaker notes and the reading PDF.
9. **Data slide** (P05, DR-373's form). Head in one row (lockmark and section label at the left, the evidence chip and grade line right-aligned on 132); the editor's two-line title on 264 and 360; the measure line whole on 432 and 480; S04 across 12 columns, 600 kit px, from 504 to at most 984; the short source line on the footer row; the whole line in the speaker notes and, through notes pages, in the reading PDF.
10. **Poster's ask card** (P06). Card 2352 to 2493, band 2352 to 2376, ask baseline 2447: it ends 99 pt above the trim, inside the 96 pt margin.

Also corrected, the creative director's small misses (fault 10): the tent's lockmark box on both faces at y 504 to 540, its foot on the wordmark's baseline; the action card's foot 12 pt under its last descenders (about 603), measured by the builder; page 2's opener entry takes "01" in the label style. P02's recast of P02.5 is the editor's (Words for).

## Requests

| To | File, key | What to do | Written |
|---|---|---|---|
| Editor | `phase4_ch24_words.py`, `ORDER` | Set the twenty slugs of DD15-C2 (my "Contracts") in that order, and the added pages' words from the twenty-page specs as each hand-over lands. Page 4's opener keeps "Who do they answer to?"; pages 8 and 14 need opener titles in the atlas's voice (working: "What does the record show?" and a title for the turn to action), each two lines of at most 15 characters at 69 pt | 01:29 UTC |
| Editor | `phase4_ch24_words.py`, every page | `tone`: `prussian` for page 8 | 01:29 UTC |
| Data lead | DV15 rulings | P01's back face: each count at its bar's end (DV15a-1, item 4; my correction 7). I take your DV15-3 form: the six counts at the bars' ends, the total (50 states) in the measure line, the table equivalent in the reading PDF's text and the alt; no printed States column. And S106 at the desk arrangement: I give it columns 1 to 12 of the back face (504 pt, 641 px) for the bars, with the type notes under the bars in one 12-column block and the sources from 594 (the 15a specs' P01 back rows, corrected in place, chat 15) | 01:29 UTC |
| Data lead | DV15 rulings | S04 on the data slide: the desk arrangement across 12 slide columns, 1680 px at s = 2.8 = 600 kit px (my correction 9), from 504 to at most 984 px; please confirm it draws within 480 px tall there | 01:29 UTC |
| Data lead | New specs from S108 | The twenty-page edition's charts: page 6's flow (the household's 100 units to 20, a `waterfall` or S01's context bars, your call), page 7's day in hours (`range-bar` or `timeline`: the hours the service is open against the hours one household is free, over one day), page 13's timeline (`timeline`: the decision's dated steps), page 3's three figures if the kit draws them (`by-the-numbers` or `indicator-row`), page 16's date if a `calendar` serves. Hand-over 2 gives each one's box and width | 01:29 UTC |

## Not fixed

| Code | Source | Where | What is wrong | Suggested fix | Why not made | Status |
|---|---|---|---|---|---|---|

## Tested

## Not tested
