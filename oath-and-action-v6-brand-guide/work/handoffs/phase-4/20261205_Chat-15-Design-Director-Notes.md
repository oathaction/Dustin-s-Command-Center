# Chat 15: design director's notes

Started 01:15 UTC, December 5, 2026. Owner: oa-design-director (new run). Brief: `20261205_Chat-15-Brief.md`, section 4.1.

## Where I am

- 01:15 UTC: notes written; read the specs, the words, chat 15a's handoff, the creative director's second pass, V5's pages and the comps.
- 01:21 UTC: item 1 done (ten corrections in place).
- Running order: done, 01:27 UTC. `20261205_Chapter-24-Twenty-Page-Specs.md`, hand-over 1: done, the creative director's, the editor's and Engineer R's now, 01:27 UTC.
- Next: the `--page-words` skeleton of both generators (Contracts below), then hand-overs 2 and on (the templates).

## Routine calls

## Contracts

(The `--page-words` shape for `phase4_ch24_build.py` and `phase4_ch25_build.py` lands here, agreed with the editor's and the engineers' "Contracts".)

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
7. **Explainer** (P01, back face). The grade line fits one line on 66 (editor cuts P01.12 to 60 characters); a forced wrap starts under its own first letter. Each count returns to its bar's end (DV15a-1, item 4); the total row sits under a Charcoal rule at the label column's edge; the data lead rules on the table's print form (Requests).
8. **Content slide** (P04). Body in columns 1 to 8, four lines (672 to 888), the editor cuts P04.3 to about 180 characters. A footer row on 1032 holds the short source line (one line, 60 characters at most) at the left and the footer at the right; the whole line goes to the speaker notes and the reading PDF.
9. **Data slide** (P05, DR-373's form). Head in one row (lockmark and section label at the left, the evidence chip and grade line right-aligned on 132); the editor's two-line title on 264 and 360; the measure line whole on 432 and 480; S04 across 12 columns, 600 kit px, from 504 to at most 984; the short source line on the footer row; the whole line in the speaker notes and, through notes pages, in the reading PDF.
10. **Poster's ask card** (P06). Card 2352 to 2493, band 2352 to 2376, ask baseline 2447: it ends 99 pt above the trim, inside the 96 pt margin.

Also corrected, the creative director's small misses (fault 10): the tent's lockmark box on both faces at y 504 to 540, its foot on the wordmark's baseline; the action card's foot 12 pt under its last descenders (about 603), measured by the builder; page 2's opener entry takes "01" in the label style. P02's recast of P02.5 is the editor's (Words for).

## Requests

## Not fixed

| Code | Source | Where | What is wrong | Suggested fix | Why not made | Status |
|---|---|---|---|---|---|---|

## Tested

## Not tested
