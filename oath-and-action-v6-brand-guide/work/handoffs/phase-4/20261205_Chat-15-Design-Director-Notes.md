# Chat 15: design director's notes

Started 01:15 UTC, December 5, 2026. Owner: oa-design-director (new run). Brief: `20261205_Chat-15-Brief.md`, section 4.1.

## Where I am

- 01:15 UTC: notes written; read the specs, the words, chat 15a's handoff, the creative director's second pass, V5's pages and the comps.
- 01:21 UTC: item 1 done (ten corrections in place).
- Running order: done, 01:27 UTC. `20261205_Chapter-24-Twenty-Page-Specs.md`, hand-over 1: done, the creative director's, the editor's and Engineer R's now, 01:27 UTC.
- 01:28 UTC: `--page-words` skeletons of both generators written and run (Contracts, DD15-C1).
- Running order revised: done, 01:44 UTC. Hand-over 1 revised in place for the creative director's Musts 1 to 6 and hand-over 2 rewritten with the rail first (mirrored to the outside edge, addendum 7.1): `20261205_Chapter-24-Twenty-Page-Specs.md`, hand-overs 1 and 2: done, Engineer R's and the editor's now, 01:44 UTC.
- 01:48 UTC: hand-overs 3 (pages 1 to 9, rewritten for the revised order), 4 (pages 10 to 20) and 5 (lengths and production) written. `20261205_Chapter-24-Twenty-Page-Specs.md`, hand-overs 3 to 5: done, Engineer R's and the editor's now, 01:48 UTC.
- 01:49 UTC: numbers check of the twenty pages run, 0 failed (Tested).
- 02:00 UTC: item 4, both generators in full, waiting on kit views and a few words (Contracts DD15-C3 and DD15-C4, Requests).
- 02:01 UTC: item 5, the four-width probe of every plate built so far: 0 of 32 fail; the kit's frames' small words logged as DD15-2. All items done or in "Not fixed".
- Reader set placed: done, 02:56 UTC.
  - `24-reports.json`'s Rule 24.3 carries `"code": {"set": "c-24-report-reader", "name": "Report reader, spreads", "caption": ...}` from the editor's `W['reader_code']`. Written by the generator run under the lock at 02:55; `--check` rerun under the lock at 02:56: 13 rules, 27 specimens, 0 waiting.
  - Addendum 7.4 is recorded as Engineer R landed it, replacing my 02:50 entries:
    - page 9's callout 6 is level with the lowest bar whose value label ends inside the main field (the Access bar, 511.5), with leaders 6 pt clear of the main field;
    - page 12 has no heads over the counts, and the cards keep their own names;
    - page 3's source line sits 33 pt under the act-and-pages lines (643.5).
- 02:55 UTC: reader code placed. Engineer R's set `c-24-report-reader` ("Reader code: done, 02:55 UTC", R15-C5) is named in Rule 24.3's block, `"code": {"set": "c-24-report-reader", "name", "caption"}`, with the editor's `W['reader_code']` words. `phase4_ch24_build.py` ran under the lock: 13 rules, 27 specimens, 0 waiting. `git diff --stat work/build/guide/` shows `24-reports.json` alone moved (+6 −1, the code entry); no specimen and no other chapter moved. Engineer R's next A44 build drops the set's style and script from the `reader` view (R15-C5).
- 02:50 UTC, the second look's records (addendum 7.4), marked "(chat 15, second look)" in the twenty-page specs. **For Engineer R:**
  - Page 3's source line moves from 693 to one block space under the findings' block: the first unit 33 pt or more under the act-and-pages lines (643.5 when they sit on 610.5). The open space falls at the foot.
  - Page 9's callout 6 and its rail explanation sit on the baseline of the Facilities bar's label. The circle is at x 407.5 where that bar and its value end 12 pt or more left of the circle, else 12 pt after the value's measured end, never on a bar or a label. This replaces 544.5. Callout 5's second sentence goes to the intro (the editor's).
  - Page 12's cards print no title of their own (S103's `show` leaves out the name). Their field label is in the primary ink.
  - The count words beside each figure: confirmed again.
- 02:44 UTC: Engineer R's two layout calls confirmed and recorded in the twenty-page specs, marked "(chat 15)": page 9's S101 at 480 kit px (377.1 pt, columns 1 to 9, the desk arrangement) with part 6's callout and explanation on 544.5 under the drawing; page 12's count words beside each figure, 24 pt after its ink, last line on 462, with the main session's fit (notes on 478.5, cards from 495). The reader's code set hooked in `phase4_ch24_build.py`: when `work/build/guide/code/c-24-report-reader.html`, `.css` and `.js` exist, Rule 24.3 carries `"code": {"set": "c-24-report-reader", "name", "caption"}` (the editor's `W['reader_code']`, Requests), so `guide_build.py` shows the set and loads its script; until then `--check` lists it as waiting and the generator writes nothing.
- view_alts: done, 02:32 UTC. `phase4_ch24_build.py --page-words A44` prints `view_alts` {key: alt} from the editor's words: the module's `VIEW_ALTS` where it holds one, else a one-view rule's `correct_alt`, else `R[rid]['view_alts'][key]`, and `pacing` from `pacing_alt`. 12 of the 14 views have an alt now; Rule 24.5's two (`p01-masthead`, `p01-crop`) wait on the editor (Requests). `--check`: nothing waiting.
- A47 fit: done, 02:32 UTC. The data slide re-laid: header row on 132, the title in one line on 240, the measure line on 312 and 360, S04 at 600 kit px from 408 to 970.8, the footer row on 1032 (the 498 kit px fit withdrawn: S04's height does not change with its width). Engineer P's now; the editor cuts the title to one line (Requests).
- Chapter 25 fits: done, 02:18 UTC (EP15-2, the explainer's back re-fit; EP15-3, the data slide's S04 at 498 kit px in columns 1 to 10; `DECK` in A47's page words). Engineer P's now.
- 02:10 UTC: the first look's fix round done in the specs (changes 1, 2, 3, 4, 8, 11, 12, ranked 5 and 7) and Rule 25.9's literal color fixed in the generator; `--check`: chapter 24 nothing waiting, chapter 25 waits on three words.

## Routine calls

- D4-xxx | Hyphenation in print is placed by the build, never by the engine: soft hyphens only in measures under 40 characters whose block fails the rag test, only in words of eight letters or more with four each side, from the editor's break list, checked on the rendered lines | The comps' `hyphenate-limit-chars: 7 3 3` did not take effect (it broke the six-letter "answer"), and an engine's dictionary can differ between the PNG, the PDF and a reader's browser
- D4-xxx | The data slide follows DR-373's form with a one-row head and a footer row for the short source line; the whole source line goes to the speaker notes and, through notes pages, to the deck's reading PDF | The slide cannot hold S04's 401-character source line at AL15a-10's 36 px floor; the footer row frees the chart's area
- D4-xxx | The explainer's back face draws S106 in its desk arrangement across 12 columns with each count at its bar's end; the total prints in the measure line and the table goes to the reading PDF and the alt | DV15a-1, item 4 and DV15-3; the States column put values up to 60 pt from the short bars
- D4-xxx | The twenty-page report argues in three acts (4 to 7, 8 to 13, 14 to 17) with end matter on 18 and 19, its evidence at the center spread 10 and 11 | DR-407 and brief section 2; the creative director's Must 4
- D4-xxx | Act two's opener takes Prussian on four conditions (when it applies, all-White marks, an Inter 600 foot with no hairline, a side-by-side press proof); Pillar Red stays under Rule 05.1's 1 to 5 percent body share, reported as measured | Rule 05.1 allows one dark panel a section in Prussian; Rule 05.3 gives the one working red to the step (page 16); addendum 7.1
- D4-xxx | The rail sits on the outside edge (verso columns 1 to 3, recto 10 to 12); every band under a head is either twelve columns with no rail or eight with the rail; no band takes nine | Addendum 7.1; nine columns are 477 kit px, still the kit's phone arrangement
- D4-xxx | Six print styles join the scale: Act numeral 264, Figure XXL 198, Figure XL 99, Headline XL 44/49.5, Quote XXL 44/49.5 (Lora Italic) and the rail head | Brief section 2 asks for scale contrast; each sits on the 16.5 pt grid and keeps Rule 06.4's tracking
- D4-xxx | Page 7 uses R09 as the case study's second page; the feature-chart template (T13) is withdrawn, so the system has seventeen templates | The case study spread reads as one template across two pages (the creative director's Should 9)
- D4-xxx | Page 9's S101 draws at 480 kit px across columns 1 to 9, and part 6's callout sits on the first unit under it (544.5); page 12's count words stand beside each figure at its foot, with the notes on 478.5 and the cards from 495 | Engineer R's calls (02:42 UTC), confirmed: the desk arrangement needs 480 kit px, and the main session's fit for page 12 leaves no row under the counts
- D4-xxx | Chapter 24's reader runs on its own code set, `c-24-report-reader`, shown with Rule 24.3; chapter 18's set stays byte for byte | The main session's call (02:43 UTC) on Engineer R's route (b): no approved chapter moves
- D4-xxx | Every Charcoal word prints from the black plate alone, overprinting, at every size, headlines and big figures included; only floods and marks wider than 1 pt take the four-color build | Engineer P's question (02:12 UTC): K100 type cannot misregister on uncoated stock, and the 4-color build prints only 2.3 L* deeper there (DD15a-5.2); DD15a-5.4's "headlines" row compared the two and set no rule
- D4-xxx | DD15a-5's CMYK table stands as written (LittleCMS at 8 bits); the press files print it exactly | Engineer P found every value within 0.5 point of LittleCMS and 1.2 of Ghostscript's floating point; Dustin approves the values by name on board 3
- D4-xxx | The slides' header repeats the foot's section part ("02 Who it leaves out") beside the lockmark, so no new word is needed; the explainer front's kicker stays on 99 under the masthead's rule | Engineer P's questions (01:58 and 02:11 UTC); one name for one section across a slide

### The creative director's Shoulds (7 to 13), taken or declined

| Note | Call | Reason |
|---|---|---|
| 7, the openers | **Taken.** The question is the focal element at Display 69 pt across ten columns; the 264 pt numeral prints in Dim Newsprint as structure (5.14 to 1 on Prussian, 7.26 on Charcoal on screen; 3.58 in print, above the 3 to 1 a figure this large needs) | The numeral carried the least information at the largest size; in Dim Newsprint it marks the turn without outranking the 198 pt evidence |
| 8, page 5 | **Taken.** No headline; the quote heads the page in Quote XXL, Lora Italic 44/49.5, across ten columns; the kicker names the page; the headline's claim goes to the first part's head if the editor wants it | At 33 pt the quote tied its 32 pt headline; heading a page with a resident's own words is the page's point |
| 9, the case study spread | **Taken.** One person: page 6's household is page 5's Maria T., named once and covered by the page's label. Shared lines: the two pages share the figure band (both figures on 429) and the chart band (both drawings from the same top, both measure lines on one baseline). One record: page 7's open hours are the hours page 11's 40 units buy (the data lead and the editor set them in the data file) | The spread reads as one case; the figures 20 and 0 sit on one baseline |
| 10, the figure spread | **Taken where the drawing allows**: the build offsets the timeline's top so its March 3, 2026 row sits on 462, the baseline of page 12's "4". If S110 runs across the page (dates along the axis) and no row can sit there, declined, and I say so under Done | The eye crosses from the count to its date only if a row of the drawing lands there |
| 11, page 9 | **Taken.** Page 9's headline answers page 8's question in one line (the editor's words) | The act's first page then reads as the record opening |
| 12, wayfinding | **Taken.** On rectos the running foot names the part ("Part two: The record"; "End matter" on 18 and 19), on versos it carries the publication line; the editor writes the part names | Twenty pages in three acts need a reader's place on every spread |
| 13, the office's voice | **Taken, as addendum 7.1 bounds it**: the town clerk's stated reason for the March 2026 change, as the invented record holds it, in page 13's rail as a `source` or `note` entry, covered by the page's label | The record of a decision includes the office's account (Rule 01.22, DR-93); written from the record, never to look balanced |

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
| 7 | `day` | `case-study` (its second page; T13 withdrawn, 01:44 UTC) | light |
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
| 19 | `about` | `about` (new, T18 About this brief; renamed 01:44 UTC) | light |
| 20 | `back` | `back-cover` | dark |

The new templates' slot names arrive in hand-overs 2 to 4 of the twenty-page specs, lower case with underscores (R15-C2's rule). `tone` takes a third value, `prussian`, for page 8.

### DD15-C3. What the chapter generators read from the editor's modules (written 02:00 UTC)

Both generators read `W` and `R` from `phase4_ch24_words.py` and `phase4_ch25_words.py` in chapter 22's shape, and print a stand-in `⟦W.key⟧` or `⟦R.24.n.key⟧` for a word not written; they write nothing while a stand-in or a kit view is missing (`--check` lists both).
- `W`: `title`, `instruction`, `intro` (at most two paragraphs), `opener_caption`, **`opener_alt`** (the opener specimen's alt: for chapter 24 the pacing strip above the reader; for chapter 25 the explainer's front beside the poster), `groups` [(before_rule, title, line)], `related_chapters` [(chapter, reason)], `sources`.
- `R['24.n']` and `R['25.n']`: `title`, `rule`, `why`, `basis`, `specs` [(label, value)], `builders`, `correct_caption`, `correct_alt`, `failure_caption`, `failure_alt`; and the words a failure drawing prints, where it prints any: `R['24.10']['fail_figures']` (the two counts, ["4", "3"]), `R['24.11']['fail_band_words']` ("Save the date"), `R['24.12']['fail_tagline']` (the wrong tagline's lines), `R['25.2']['names']` ({'newsprint': 'Newsprint', ...} for the seven colors) and `R['25.2']['table_head']` (four heads: swatch, color, screen value as R, G, B, print value in CMYK), `R['25.3']['fail_title']`, `R['25.4']['fail_lines']` (the unsettled street and email lines), `R['25.6']['fail_labels']` (two party names), `R['25.7']['fail_date']`, `R['25.9']['table_head']` and its failure caption and alt.
- Figures in Rule 25.2's table come from Engineer P's `work/build/app-kit/color/20261205_Print-Inks.json` (CMYK) and `tokens.json` (screen R, G, B), never typed. Rule 24.3's drawing comes from the generator's running order (tones, folios, lockmarks, the red).

### DD15-C4. The kit views the chapters place (written 02:00 UTC)

- Chapter 24 (A44, Engineer R): `pacing`, `system`, `p05-rail` (switch on: the baseline grid), `p02-map`, `p01-masthead`, `p01-crop`, `p03-finding`, `p04-numeral`, `p05-photo`, `p11-head`, `s06-figures`, `p16-card`, `p19-strip`, `p18-table`, and the reader (`data-oa-app-mode="reader"`). Hand-over 2, 2.5 says what each draws. Drawn at 01:58 UTC: `p01-masthead`, `p02-map`, `p03-finding`, `p04-numeral`, `p05-rail`, `p11-head`, `reader`, and the twenty pages.
- Chapter 25 (Engineer P): A45 `front`, `back` (drawn) and `grid` (the single-sheet grid on Letter with the scale's styles at true size beside it, Rule 25.1); A46 `letter`; A47 `cover`, `content`, `data`; A48 `poster`; A49 `flat`, `standing`; and Rule 25.9's preflight summary as `work/build/app-kit/color/20261205_Preflight-Summary.json`, `{"rows": [[piece, check results ...]]}`, one row a piece in the editor's column order. Engineer P may rename any of these under "Requests"; the generator follows.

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

### Chapter 25 fits (EP15-2, EP15-3, ED15-R5), 02:15 to 02:18 UTC, in `20261201_Chapter-24-25-Specs.md`, marked "(chat 15)"

- **EP15-2, the explainer's back.** The head moves one unit higher: chart title 99 and 115.5, measure line 148.5, reading guide 181.5 to 214.5, S106 from 247.5 (foot near 445.5). The glossary starts on the first unit 33 pt under S106's foot (478.5), with no extra space between entries. The Louisiana note and sources follow one caption line under the glossary's longer column, and the whole flow ends by 709.5. That gives back about 41 of the 47 pt; the editor cuts about one caption line in each column, about 90 characters, from P01.21 or P01.19 (Requests). Every word cannot stay: the grid has no more room without type under 10 pt.
- **EP15-3, the data slide (withdrawn at 02:32 UTC; see "A47 fit" under Where I am).** S04 is drawn by the kit at 498 kit px, columns 1 to 10 (1,396 px), from 504; at Engineer P's measured 0.335 height to width, it stands about 467 px and ends near 971, by 984. The title, measure line and footer row keep their places, and the desk arrangement holds (480 kit px or more). If it passes 984, S04 draws at the next narrower width that ends by 984, never under 480 kit px. Engineer P's other two fits are declined: S04's approved measure line takes two lines, and splitting it into the notes would break the anatomy.
- **ED15-R5.** `phase4_ch25_build.py --page-words A47` now prints the editor's `DECK` whole as `deck`, and its `title` and `switch` at A47's top level, beside `pieces` and `slides`. `--check` at 02:18 UTC: chapter 25, 19 specimens, nothing waiting, every word written; chapter 24, 27 specimens, nothing waiting.

### The first look's fix round (addendum 7.3), 02:06 to 02:10 UTC, each change marked "(first look)" in `20261205_Chapter-24-Twenty-Page-Specs.md`

1. **Change 1, the openers (R04's title row).** The question may take columns 1 to 12 (504 pt) and sets by sense in two lines ("What does the / record show?", 448 and 425 pt on the stand-in font); no line ends on or holds alone "a", "the", "of", "to" or "and"; the three-line behaviour stays, applied by the renderer whenever a title still sets in three lines.
2. **Change 2, page 3.** A `unit` slot: one caption line under each figure at its left edge, on 396 (one unit under the 379.5 figure). The heads move to the first unit 33 pt under the unit line (429 under one line, level with page 2's first entries). The text runs one unit under the head, at most 8 lines. The act-and-pages lines sit on the first unit 16.5 pt or more under the longest finding's text, the same for all three. A figure without a unit line is a build fault. The intro row says the renderer moves the evidence line two units under the intro's last line wherever it falls.
3. **Change 3, page 9 (T14 redrawn).** Page 11's evidence block drawn whole in the main field at its printed sizes, every word at 10 pt or more, its title in H3, S101 at its print scale at 422 kit px (about 60 percent of page 11's block by area, never a reduction). Callouts 1 to 8 in 14 pt circles in column 9, joined by 12 pt Stone hairlines; each rail entry sits on its callout's baseline (247.5, 280.5, 330, 363, 412.5, 445.5, 577.5, 610.5), at most 2 lines, never meeting the next. Finding, Association and Estimate in one band of three: chips on 660, glosses on 676.5 and 690.25. The separate pointer line joins part 5's rail entry.
4. **Change 4, pages 6 and 7 (R09).** Each figure takes a unit line on 445.5. The chart title is the figure's caption, joined at its foot: it starts 24 pt after the figure's ink, its last line on the figure's baseline (429), three lines at most (385, 407, 429). The chart band moves down: measure line 478.5 and 492.25, chart label 511.5, drawing from 528 to 676.5 (148.5 pt). S108's 20 and S109's single hour axis are the data lead's changes, noted in the row.
5. **Change 8, page 2 (R02).** Key findings alone on 247.5 (columns 1 to 4). The act entries move up to 429, 462, 495, 528 and 561, level with page 3's heads. Entry names may run to the column less its folio (about 24 characters) and never wrap. The end matter is its own group: label on 594, entries on 610.5 (columns 1 to 4 and 5 to 8). The booklet map moves to labels on 643.5, outlines 660 to 679.4 at 15 by 19.4 pt a page, numbers on 690.25, 390 pt wide.
6. **Change 11, page 17 (T17 re-set).** Order and spaces: what the record cannot show yet (head 264, text to 313.5, 3 lines at most); when we report back (head 346.5, "12" at Figure XL with its baseline on 445.5, level with page 16's "10"); "January 2027" in Headline 32 24 pt after the day's ink on the same baseline; text from 478.5, 2 lines. Then what to check (head 528, items on 561, 610.5 and 660, 2 lines each). The date reads once in the reading PDF through ActualText.
7. **Change 12, page 19 (T18 re-set).** Two masses. Upper: how it was made (head 181.5, text 198 to 280.5), then how to cite it (head 33 pt under, the citation one unit under its head). A breath of about 150 pt. Lower: the colophon ending two units above the L6 strip's ink top (7 lines from 511.5 to 594), then the strip with its ink foot on 693.
8. **Ranked item 5, spaces.** Each new template states its spaces on section 1.6's units (T14, T15, T16, T17, T18 and the raised R02, R03 and R09). The numbers check rerun at 02:10 UTC with the new positions: 0 failed.
9. **Ranked item 7, Rule 05.1 in print.** Written into hand-over 1's color paragraph. It goes to Dustin by name. Until he rules, the report reads as DR-310 reads a long page: the limits hold for the cover and each part's opening spread, and the spreads between may hold more Newsprint. No ink is added to meet a share.
10. **Rule 25.9's table (the main session's 02:10 relay).** The literal color was mine: my table printed the summary's raw cells, whose ink labels carry hex values. The generator now prints only figures read from the summary (trim, bleed, PDF/X, font counts and Type 3, image counts, the inks' count and highest total, the reading file's pages and bookmarks), set in the editor's cell templates, never a hex value or an ink's label. Rule 25.9 also gains its failure drawing (a preflight report with one row failed, the editor's row words). `--check` at 02:10 UTC: chapter 24 builds all 27 specimens with nothing waiting and every word written; chapter 25 waits only on the editor's `R['25.9']['cells']`, `['pieces']` and `['fail_row']` (Requests).

**For Engineer R: what moved (first look).**
- Page 2:
  - Key findings alone on 247.5.
  - Act entries from 429 at two units, to 561.
  - The end-matter group: label 594, entries 610.5, hairlines 618.75.
  - The booklet map: labels 643.5, hairlines 651.75, outlines 660 to 679.4 at 15 by 19.4 pt, numbers 690.25.
- Page 3:
  - New `unit` line on 396 under each figure.
  - Heads on 429 (445.5 under a 2-line unit).
  - Text one unit under the head.
  - The act lines on the first unit 16.5 pt under the longest text.
- Openers: the title in columns 1 to 12.
- Pages 6 and 7:
  - Unit line 445.5.
  - The chart title at the figure's foot: x = figure ink right + 24 pt, at least column 4's edge; bottom-aligned on 429.
  - Measure line 478.5 in the main field.
  - Chart label 511.5.
  - Drawing from 528.
- Page 9 (T14 rewritten):
  - Specimen parts on 247.5, 280.5, 330, 363, 412.5, drawing 429 to 544.5, 577.5 and 610.5.
  - Callout circles at x 407.5.
  - Rail entries on the same baselines.
  - The labels band: chips 660, glosses 676.5.
- Page 17 (T17 rewritten): open 264 and 280.5; report head 346.5; day 445.5 with the month beside it; report text 478.5; checks 528 to 660.
- Page 19 (T18 rewritten): made 181.5 and 198; cite 33 pt under; the colophon bottom-anchored to end two units above the strip.

### Item 5: the probe of every plate built so far, 02:00 to 02:01 UTC

`probe/compose.py` builds both chapters in memory, expands the kit's placeholders with `app_plates.expand` as the guide build does, inlines the identity masters, and `probe/probe.mjs` (Chromium through Playwright, the guide's fonts from lib.mjs's `font_css()` and tokens.css) sets each specimen in a stage of the main column's width at 1440, 1024, 390 and 360 px (1089, 702, 350 and 328 px) and measures every word at its drawn size (font size times the scale of its frame or SVG) against the 13 px floor and every element against its stage's right edge. Result: **0 of 32 specimens fail at each width** for the plates this generator draws (the thirteen chapter 24 failures, Rule 24.3's views drawing, chapter 25's eight failures and the openers), after three fixes the first runs found: Rule 24.3's drawing redrawn as live HTML (its SVG folios would have shrunk on phones), and three failure drawings that print words (a wrong title, a crowded date, a wrong tagline) set as HTML so they wrap. Words inside the kit's frames are reported apart (Not fixed, DD15-2). Output: `/tmp/claude-0/s/581598346887/scratchpad/c15/design-director/probe/probe-output.txt` and `kit-frames.txt`; pictures `probe-1440.png`, `probe-390.png`, `contact-1440.png`.

### Item 4: the generators, 01:28 to 02:00 UTC

- `work/build/scripts/phase-4/phase4_ch24_build.py`: the running order (20 pages, checked on every run), `--page-words A44|A03|all` (DD15-C1), and the chapter in full on the editor's thirteen rules: each rule's correct plate from the kit's A44 views (DD15-C4) or, for Rule 24.3, a live HTML drawing of the eleven views from the running order (tones, folios, the lockmark's place, the one red); thirteen failure drawings made from tokens to match the editor's failure captions and alts (equal margins, a caption off the grid, two reds on a spread, dark pages facing, a photograph with B, a summary with no figures, red on an opener, a gray box, a chart across the fold, two counts that disagree, a worded red band with no keyline, a wrong tagline, a reading file as an imposed spread); the opener as the pacing strip above the reader; the imposition checked (each printer's spread sums to 21, the center sheet's inside face is 10 and 11); CSS pruned to the classes each plate uses, text bars drawn as one path. It writes nothing while a kit view or an editor's word is missing. At 01:58 UTC: 18 specimens built, 32,471 bytes before the kit's frames; 9 waiting on kit views, 3 words not written.
- `work/build/scripts/phase-4/phase4_ch25_build.py`: `--page-words A45..A49|all` and the chapter on the editor's nine rules: correct plates from Engineer P's views, Rule 25.2's swatch table from the print inks file and tokens.json, Rule 25.9's preflight table from Engineer P's summary; eight failure drawings (small type at the foot, a tint as a screen, a title the bars contradict, an unsettled address, red on Prussian, a red line and a blue line, a crowded date, a tent face upside down). At 01:57 UTC: 9 specimens built, 18,313 bytes; 10 waiting, 8 words not written.
- Neither generator has written a chapter, a specimen or a manifest yet (Not fixed, until the kit's views and the editor's words land).

### Item 3: the new and raised templates, 01:35 to 01:48 UTC

`20261205_Chapter-24-Twenty-Page-Specs.md`:
- **Hand-over 2** (rewritten 01:44 UTC, rail first): the rail mirrored to the outside edge (verso columns 1 to 3, recto 10 to 12), its four kinds (definition, cross-reference, note, source), its datum and placement, run-in heads, reading order (main text, then the rail, addendum 7.1), and for every page which bands are full and which take the rail; six styles added to the print scale (Act numeral 264, Figure XXL 198, Figure XL 99, Headline XL 44/49.5, Quote XXL 44/49.5, rail head); the dark grounds with Prussian's four conditions; the booklet map; names for the rule plates' part views (`p01-masthead` to `p19-strip`).
- **Hand-over 3**: R01 (acts as cover lines, the date), R02 (three act columns, the booklet map, a row for the pages outside the acts), R03 (three findings, one an act, on page 2's baselines), R04 (the question as focal, the numeral in Dim Newsprint, one pillar an act, Prussian's rule), R05 (the quote heads the page at 44/49.5; the photograph form keeps chat 15a's corrected R05), R09 (a case study as one page or a spread: pages 6 and 7 share the figure band and the chart band), T14 Reading key.
- **Hand-over 4**: R06's full-page form (page 10), R07 raised (page 11: the spread's headline and reading guide, the bars in the subject ink, the rail table, the aside), R08 raised (198 pt counts, cards with one field), T15 Timeline, R10's no-card form (numerals at Figure M, a cross-reference beside each move), T16 The ask, T17 Follow-through, R11 raised (end matter), T18 About this brief, R12 unchanged.
- **Hand-over 5**: section 2.7's lengths table with 20 pages (and 16 and 24 redrawn from the seventeen templates); section 2.8's production for five sheets (imposition by sheet, creep about 1.9 pt, show-through, the reading file's order, preflight additions, the side-by-side proof); the reader's eleven views and the pacing strip at 20 pages (44 by 57 px a page, 960 px).

## Requests

| To | File, key | What to do | Written |
|---|---|---|---|
| Editor | `phase4_ch24_words.py`, `W['reader_code']` (02:44 UTC) | The reader's code plate's `name` (as chapter 18's "Report reader", naming the twenty-page form) and `caption` (one sentence on what the live demo does: turn the spreads with the two buttons; the button at either end keeps its place and says why it waits) | 02:44 UTC |
| Editor | `phase4_ch24_words.py` (view_alts, 02:32 UTC) | One alt each for Rule 24.5's two views, as `R['24.5']['view_alts'] = {'p01-masthead': ..., 'p01-crop': ...}` (or a top-level `VIEW_ALTS`, which the generator prefers for any view): the cover's masthead, numeral, kicker and title; and the cover's lower part in its crop-of-B form | 02:32 UTC |
| Editor | `phase4_ch25_words.py`, P05.3 (A47 fit, 02:32 UTC) | The data slide's title in one line of at most 38 characters at 80 px across 12 columns, stating S04's finding (two lines and the two-line measure line cannot both fit above S04, which must start by 408); S04's whole title to the speaker notes beside its whole source line | 02:32 UTC |
| Editor | `phase4_ch25_words.py`, P01.21 or P01.19 (EP15-2, 02:18 UTC) | Cut about one caption line in each column of the explainer's back flow, about 90 characters in all, from the source line or the glossary, never a publisher's name, a table number or a date, so the flow ends by 709.5 | 02:18 UTC |
| Editor | `phase4_ch24_words.py`, `phase4_ch25_words.py` (first look, 02:10 UTC) | Page 3's and pages 6 and 7's `unit` lines (what each figure counts); page 9's `parts` explanations, 44 characters at most with the head, and part 5's carrying the invented pointer; page 17's `report_day` and `report_month` (from the data file's follow-up date) and `open_text` at 3 lines; page 2's names at about 24 characters; the openers' titles broken in two lines; and Rule 25.9's `cells` (templates with `{trim}`, `{bleed}`, `{pdfx}`, `{pages}`, `{count}`, `{type3}`, `{min_ppi}`, `{tac}`, `{bookmarks}`, `{lang}`, keyed `size`, `fonts`, `images`, `ink`, `reading`, plus `pass`, `fail` and `none` for a piece with no press file, the slides), `pieces` (A44 to A49 by name) and `fail_row` (the failed row's words) | 02:10 UTC |
| Editor | `phase4_ch24_words.py`, `phase4_ch25_words.py` | The words DD15-C3 lists that the generators print as stand-ins: `W['opener_alt']` in both; `R['24.10']['fail_figures']`, `R['24.11']['fail_band_words']`, `R['24.12']['fail_tagline']`; `R['25.2']['names']` and `['table_head']`, `R['25.3']['fail_title']`, `R['25.4']['fail_lines']`, `R['25.6']['fail_labels']`, `R['25.7']['fail_date']`, `R['25.9']['table_head']`, `['failure_caption']`, `['failure_alt']`; and 25.9's failure: a reading file with no tags, or a press file with an RGB image (my suggestion), so I draw it | 02:00 UTC |
| Engineer R | `report-page.mjs`, plate A44 | The views DD15-C4 lists that are not drawn yet: `pacing`, `system`, `p01-crop`, `p05-photo`, `s06-figures`, `p16-card`, `p19-strip`, `p18-table` (I took your `p04-numeral` for Rule 24.7) | 02:00 UTC |
| Engineer P | renderers for A45 to A49, `color/` | The views DD15-C4 lists (A45 `grid`; A46 `letter`; A47 `cover`, `content`, `data`; A48 `poster`; A49 `flat`, `standing`) and the preflight summary file for Rule 25.9 | 02:00 UTC |
| Editor | `phase4_ch24_words.py`, `ORDER` | Set the twenty slugs of DD15-C2 (my "Contracts") in that order, and the added pages' words from the twenty-page specs as each hand-over lands. Page 4's opener keeps "Who do they answer to?"; pages 8 and 14 need opener titles in the atlas's voice (working: "What does the record show?" and a title for the turn to action), each two lines of at most 15 characters at 69 pt | 01:29 UTC |
| Editor | `phase4_ch24_words.py`, every page | `tone`: `prussian` for page 8 | 01:29 UTC |
| Editor | `phase4_ch24_words.py` | After the revised order (01:44 UTC): page 19's slug is `about` ("About this brief"); page 7's template is `case-study`; the cover's `acts` and `date`; page 3's `findings` (three, one an act, each `figure`, `head`, `text`, `pages`); page 5 has no headline (its quote heads the page; the claim may become the first part's head); page 7's figure 0 and its words; page 9's headline answers page 8's question; page 11's headline names both halves of the spread; the recto feet's part names ("Part one: The question" and so on, "End matter" on 18 and 19); every note as a rail entry (`rail`: kind, head, text); page 13's rail entry with the clerk's stated reason for the March 2026 change, from the invented record | 01:45 UTC |
| Data lead | S100 | Page 10's full-page form: the four lanes at 641 px, drawn within 756 kit px tall (594 pt, from 82.5 to 676.5), so the source line keeps 693; you measured 760 px, so 4 px must come out (a lane head's padding or a row's gap), or tell me the smallest it draws | 01:45 UTC |
| Data lead | S108, S109, data file | Page 6 and 7's drawings share a top and their measure lines a baseline (hand-over 3); page 7's figure is the hours a week when the service is open and the household is free, 0 on your proposed day, set large from the data file; page 7's open hours must be the hours page 11's 40 units buy (Should 9) | 01:45 UTC |
| Data lead | DV15 rulings | P01's back face: each count at its bar's end (DV15a-1, item 4; my correction 7). I take your DV15-3 form: the six counts at the bars' ends, the total (50 states) in the measure line, the table equivalent in the reading PDF's text and the alt; no printed States column. And S106 at the desk arrangement: I give it columns 1 to 12 of the back face (504 pt, 641 px) for the bars, with the type notes under the bars in one 12-column block and the sources from 594 (the 15a specs' P01 back rows, corrected in place, chat 15) | 01:29 UTC |
| Data lead | DV15 rulings | S04 on the data slide: the desk arrangement across 12 slide columns, 1680 px at s = 2.8 = 600 kit px (my correction 9), from 504 to at most 984 px; please confirm it draws within 480 px tall there | 01:29 UTC |
| Data lead | New specs from S108 | The twenty-page edition's charts: page 6's flow (the household's 100 units to 20, a `waterfall` or S01's context bars, your call), page 7's day in hours (`range-bar` or `timeline`: the hours the service is open against the hours one household is free, over one day), page 13's timeline (`timeline`: the decision's dated steps), page 3's three figures if the kit draws them (`by-the-numbers` or `indicator-row`), page 16's date if a `calendar` serves. Hand-over 2 gives each one's box and width | 01:29 UTC |

## Not fixed

| Code | Source | Where | What is wrong | Suggested fix | Why not made | Status |
|---|---|---|---|---|---|---|
| DD15-1 | Brief 4.1, item 4 | `phase4_ch24_build.py`, `phase4_ch25_build.py` | Neither chapter is written. At 02:10 UTC chapter 24's `--check` shows nothing waiting (it can write once the main session runs it under the lock); chapter 25 waits on three of the editor's words for Rule 25.9 | Engineers R and P draw the views DD15-C4 names; the editor writes the words DD15-C3 names; then run each generator under the lock, then the strict build | Other owners' files | Open: the main session runs them under the lock once `--check` shows nothing waiting |
| DD15-2 | Item 5's probe | The kit's frames in rule plates (s-24-2, 4, 6, 7, 9; s-25-3, 5, 6) | Words in the kit's frames draw under 13 px at narrower widths: chapter 24's part views at 13.3 px at 1440 but 11.4 at 1024 and 4.8 at 360; chapter 25's explainer (s-25-3) at 8.7 px even at 1440 and the slides (s-25-5) at 7.8 | Part views at true size inside Rule 18.11's sideways-scrolling frame below the width where they would scale under 13 px, or the explainer and slides shown a face or a slide to a row; or the main session and the accessibility lead rule them pictures with their words beside them (AL15a-1, DQ-3) | The frames are Engineers R's and P's plates; the probe ran outside the guide's shell, which may set frames differently | Open: to Engineers R and P and the main session |
| DD15-3 | Hand-over 2, 2.2 | The raised scale's widths | Measured on Inter Display ExtraBold as a stand-in for Inter Tight (about 1 percent wide); fontTools here cannot read the served WOFF2 files (no brotli) | Engineer R's renderer measures each line in Chromium with the served files | No brotli module; installing one needs the main session's word | Open: covered by the renderer's line check |
| DD15-4 | Must 1 | Page 10 | S100's four lanes measure 760 kit px at 641 px wide; the full-page form holds 756 (82.5 to 676.5 pt) | The data lead trims 4 px, or the source line moves to 709.5 for this form alone | The data lead's spec | Open: Requests |
| DD15-5 | Must 2, addendum 7.1 | The report's color shares | Pillar Red sits well under Rule 05.1's 1 to 5 percent body share (one working red inside the brief); Stone under its 5 to 15 percent | Report the measured shares to Dustin; add no red | By design | Answered by addendum 7.1: report as measured |
| DD15-6 | Must 6, condition (d) | Page 8 | Whether Prussian and Charcoal floods part clearly on uncoated stock is a press-proof question | Pages 8 and 14 side by side on the press proof; if not, act two goes Charcoal | No press here | Open: board 3 |
| DD15-7 | Should 10 | Page 13 | The March 3, 2026 row can sit on page 12's "4" baseline (462) only if S110 runs down the page | The build offsets the drawing's top to land the row; declined if S110 runs across | Depends on the data lead's S110 arrangement | Open |
| DD15-8 | Item 1, hyphenation | The editor's module | The build's hyphenation needs the editor's break list (`HYPHENATION`) and Engineer R's line check | As section 1.7.2 of the corrected 15a specs says | Other owners' files | Open: Words for and the renderer |

## Tested

- 01:16 to 01:21 UTC: each in-place correction to `20261201_Chapter-24-25-Specs.md` applied by a script that asserted the old row existed once before replacing it; nothing else in the file moved.
- 01:28 UTC: `python3 -I work/build/scripts/phase-4/phase4_ch24_build.py` (running order checked: 20 pages, no dark pages facing, one working red and one lockmark a spread, openers on versos, no red on Prussian), `--page-words A44` (keys series, locked, pages, reader, order, report, pacing_alt), `--page-words all` (A44 and A03); `phase4_ch25_build.py --page-words all` (A45 to A49). Rerun after the revised order at 01:44 UTC: passes.
- 01:30 UTC: big figures and headlines measured with fontTools on Inter Display ExtraBold as a stand-in for Inter Tight (the served WOFF2 files need brotli, which is not installed): "40" at 126 pt 161.6 pt of ink, "20" at 198 pt about 240 pt, "02" at 264 pt 313 pt; headlines at 44 pt about 20 pt a character. Script: `/tmp/claude-0/s/581598346887/scratchpad/c15/design-director/tools/measure.py`.
- 01:49 UTC: `check/numbers20.py` (scratch): every block's first baseline on its grid, its last line at or above 693, its columns inside the live width, and no two blocks overlapping in the same columns, on pages 2 to 19 as hand-overs 3 and 4 set them; plus 14 derived checks (cap clearances under rules, the page 10 drawing at 756 kit px, the quote's hang inside the safe line, the rail's widths, the band's red share of 1.72 percent, the map and strip widths). 0 failed (one expected value I had typed wrong, 28.2 for 28.7, corrected and rerun). Output: `/tmp/claude-0/s/581598346887/scratchpad/c15/design-director/check/numbers20-output.txt`.

- 02:44 to 02:45 UTC: the four-width probe rerun on 46 specimens with A44 built clean (Engineer R, 02:40) and A45 to A49's plates: the first run found Rule 25.9's six-column table 148 px past the column at 390 px and 170 at 360, so the table now stacks on phones (the shell's table.stack form, each cell named by its head through `data-k`); and the probe's rounding loosened to 0.15 px, since words measured "12.99 px" through a frame's width ratio are the 13 px label token. Rerun: **0 of 46 fail at 1440, 1024, 390 and 360**. Words inside the kit's frames stay apart, as pictures (DD15-2, addendum 7.2's DD15-2 ruling). Output: `probe/probe-output-2.txt`.

## Not tested

- The chapters inside the guide's shell: no strict build run with chapters 24 and 25, since neither is written (DD15-1); the probe ran on a page of my own with the kit's frames expanded, not on the guide.
- The failure drawings' final words: four of them print stand-ins until the editor's words land (DD15-3 of Contracts), so their fit was probed with the stand-ins.

- No page drawn: the twenty-page specs are checked by script only; Engineer R's renderer and the creative director's first look are the drawn checks.
- Line widths at the served Inter Tight: measured on a stand-in font, about 1 percent wide.
- Whether S100's lanes draw within 756 kit px, S108 and S109 within the chart band, and S110's March 2026 row can land on 462 (the data lead's, Requests).
- Color shares across the twenty pages: estimated, not measured.
