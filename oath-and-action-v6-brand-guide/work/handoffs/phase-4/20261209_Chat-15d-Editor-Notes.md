# Chat 15d editor notes

Written December 9, 2026 by the editor. Brief: `20261209_Chat-15d-Brief.md`, section 4.1.

items 1, 2, 3 and 5 written, 00:28 UTC (item 1's plate caption waits on one measure and the distance table on one key; see Requests)

Rule 25.7's 288 pt row written with `sdisplayl`, 00:33 UTC (the caption's scale still waits on the engineer's measure)

## Where I am

- 00:33 UTC: the main session relayed the engineer's keys: `photograph` for the photograph form's view (my `alts` and `legends` keys already match), `poster` for the printed form, `sdisplayl` for the 288 pt headline in `SIGN`, and the form as a field in the engineer's `specs/a48-poster.json`, so `P06` needs none. The distance table's 288 pt row is written. Rule 25.7's caption keeps no scale until the engineer measures the plate (ED15d-1 stays open for that part). Item 4 still waits on "ED15c-2 done"; item 6 on the main session's word.
- 00:28 UTC: items 1 (A3), 2 (A2), 3 (15c-GC-5) and 5 (B1 and C1) are written in `phase4_ch25_words.py` and `phase4_ch24_words.py`; both modules load and the sweep is clean. Item 1 has two pieces left that wait on the engineer: the view key of the poster's photograph form (I wrote `photograph` until its Contracts name one) and the 288 pt headline's style key in `SIGN`, for the distance table. Rule 25.7's caption waits on the plate's scale at 1,440 and 390 px. Item 4 waits on "ED15c-2 done"; item 6 waits on the main session's word.
- 00:22 UTC: read the brief, the role file, chapter 02's rules, handoff V44, the decision log from chat 15c, the register's chat 15c section, my chat 15c notes and board 3's text.

## Routine calls

- D4-xxx | Rule 25.2 is the rule that prints the seven values, so A2's sentence goes there: the rule, its basis, its "Values" and "Spot colors" rows and its caption | The brief names Rule 25.8 "or the rule that prints the seven values"; Rule 25.8 is the table tent and prints no ink value. Chapter 24 prints no CMYK value
- D4-xxx | Rule 25.7's "why" now says the headline reads from farthest and the date and place come next | The old line said the date and place "have to read first and from farthest", which the rule's own distances contradicted (the headline at 16 ft, now 24 ft, against the date's 9 ft)
- D4-xxx | Chapter 25's related-chapter line for chapter 16 reads "Why the poster prints with no photograph until one is commissioned, and the shot its photograph form names." | It said "The poster’s placeholder and its shot", and the printed poster now carries no placeholder (DR-424); Rule 16.8 is why
- D4-xxx | The poster's alt for the printed form says "set large at the top and a line on what the workshop covers" and names no missing photograph | An alt describes what the picture holds; Rule 25.7's plate alt and caption name the two forms side by side, where the comparison is the point
- D4-xxx | Rule 25.7's distance table opens with "Headline, printed poster" (`sdisplayl`, 288 pt) and names the 192 pt row "Headline, photograph form" (`sdisplay`) | The plate draws the printed form first; both headline sizes print in the table so a producer reads each form's distance
- D4-xxx | Rule 24.12's failure caption reads "The back cover’s tagline changes one word of the locked line, printing “the people” for “its people”." and its alt names both endings in words | 15c-GC-5: neither sets the wrong line whole, so the guide check's tagline fragments ("A country that answers", "answers to its people") meet only the drawing, which the main session marks `locked`

## Words for

- **Engineer, A48 (DR-424):** `PIECES['P06']` now carries `alts`, keyed by view: `poster` is the printed form (also `alt`, for a one-view build) and `photograph` is the photograph form. `legends` has a line for both. If you name the photograph form's view anything but `photograph`, write the key under your Contracts and I rename both entries. Note that `W.photograph` is already the placeholder's words (a dict with `label` and `lines`), so the renderer's `(W[f] && W[f].alt)` reads nothing there and falls through to `W.alts[f]`, which holds the alt. If the clash bothers the renderer, name the view another way. The headline and the line under it keep today's words; no new word is invented for the printed form.
- **Engineer, the distance table (Rule 25.7), 00:33 UTC:** `R['25.7']['scale_rows']` now opens with `'sdisplayl': 'Headline, printed poster'` and names `'sdisplay'` `'Headline, photograph form'`; nothing else in the table changes. `phase4_ch25_build.py` stops ("the sign scale names styles the poster renderer does not set") until `SIGN` in `print-piece.mjs` holds `sdisplayl`, so the generator's run waits on that line of yours.
- **Main session, Rule 25.7's plate:** the caption and alt are written for two views, the printed form first, then the photograph form, then the distance table under them ("Under them", "comes last"). If the generator places the table elsewhere, tell me and I change the two words.

## Done

Every change is in `work/build/scripts/phase-4/phase4_ch25_words.py` or `phase4_ch24_words.py`.

1. **Item 1, A3, the poster with no photograph (DR-424).**
   - `_POSTER_ALT`, new, the printed form's alt: "A tall poster on Newsprint for a free, Illustrative workshop on testifying for the first time: the headline The hearing & the vote. set large at the top and a line on what the workshop covers, then the date Thursday, November 5, 6:30 to 8 p.m. at Wrenfield Public Library, a three-part agenda and a card under a red band to save a seat." Was: the same with "a placeholder for a photograph of a resident at a hearing microphone" in place of "set large at the top and a line on what the workshop covers". `P06['alt']` and `P06['alts']['poster']` both take it.
   - `P06['alts']['photograph']`, new: "The poster’s photograph form on Newsprint, for the same free, Illustrative workshop: the headline The hearing & the vote. and a line on what the workshop covers, a labeled placeholder for a photograph of a resident at a hearing microphone with notes for the photographer, then the date Thursday, November 5, 6:30 to 8 p.m. at Wrenfield Public Library, a three-part agenda and a card under a red band to save a seat."
   - `P06['legends']['photograph']`, new: the live-area line, as the printed form's.
   - `R['25.7']['rule']`, now two paragraphs. One: "A poster is 24 by 36 in, with 96 pt margins and a 48 pt baseline, and it prints with no photograph until one is commissioned. Each line takes a size from the sign scale by the distance it is read from: the headline, at 288 pt, from about 24 ft, the date from about 9 ft, the time and place from about 6 ft, and the agenda close up. The date, time and place set in Inter 700, …" (the last sentence unchanged). Two: "The guide keeps the poster’s photograph form for a producer with a commissioned picture. A labeled frame of 1,536 by 576 pt, 8:3, holds the picture’s place across the twelve columns, below the line under the headline, and the headline sets at 192 pt, read from about 16 ft. The masthead, the kicker and every line from the date down keep their places in both forms." Was: one paragraph with "the headline from about 16 ft" and no photograph.
   - `R['25.7']['why']`: "A poster is read from across a room by someone deciding whether to stop, so its headline reaches farthest and the date and place they act on read next. A placeholder’s words are notes for a photographer, and a passerby has no use for them. Until a picture is commissioned, the printed poster leaves the frame out, and the guide keeps it to show a producer where the picture goes." (Routine call above.)
   - `R['25.7']['basis']` adds "Rules 06.1, 06.4 and 16.8; our founder and editor’s answer of December 9, 2026, on the poster with no photograph".
   - `R['25.7']['specs']`: "Headline" now reads "Inter Tight 800: 288 pt on the printed poster, read from about 24 ft; 192 pt in the photograph form, from about 16 ft". A new "Photograph" row follows it: "None on the printed poster until one is commissioned; in the photograph form, a labeled frame of 1,536 by 576 pt, 8:3, across the twelve columns". The other rows hold in both forms and stay.
   - `R['25.7']['scale_rows']` (00:33 UTC): `'sdisplayl': 'Headline, printed poster'` first, then `'sdisplay': 'Headline, photograph form'` (was `'Headline'`). The table computes 288 pt's cap height and distance (2.91 in, about 24.3 ft) from `SIGN`, as for every row.
   - `R['25.7']['correct_caption']`: "First the printed poster, with no photograph and its headline at 288 pt, then its photograph form, whose labeled frame holds a commissioned picture’s place, both at one scale. Under them, the distance table gives each line’s size and the distance it reads from." The scale's words ("about … of true size on a 1,440 px screen", as CD15c-M1 set every chapter 25 caption) wait on the plate's measure (Requests).
   - `R['25.7']['correct_alt']`: "Two tall posters at one scale. The printed poster comes first, with a two-line headline set large at the top, then the date, time and place in large type, a three-part agenda and a card under a red band. Its photograph form follows, with a smaller headline over a labeled placeholder for a photograph and the same date, agenda and card. A table of each line’s size and the distance it reads from comes last."
   - `W['related_chapters']`, chapter 16 (routine call above).
   - Read and left as they are: the opener's caption and alt and `opener_pieces` (they name the poster and its size, never a photograph, and the opener draws the printed form); Rule 25.1's rule, specs, caption and alt and the grid view's words (the explainer's grid; nothing names the poster's photograph); Rule 25.7's "Date, time and place", "Smallest" and "Ask" rows, its failure caption and alt and the distance table's other rows (each holds in both forms); `P06['photograph']`'s placeholder lines (the photograph form still draws them); chapter 24's words (no poster).
   - The figures: 288 pt gives capitals of 2.91 in (288 × 0.7275 ÷ 72) and about 24.3 ft by 703.5.5's table, as board 3's A4 reason printed; 192 pt gives 1.94 in and about 16.5 ft, which the rule already rounds to "about 16 ft". The frame, 1,536 by 576 pt at 8:3, is AX-12's. These are layout sizes, not evidence figures, so no evidence reader is needed.
2. **Item 2, A2, the print values (DR-423).** Rule 25.2, the rule that prints the seven values (routine call above).
   - `R['25.2']['rule']`: "Each value is marked to be proofed until a press proof measures it. Newsprint prints as a light four-color ground." became "Our founder and editor approved the seven brand colors’ print values on December 9, 2026, as the values a printer proofs, and each stays marked to be proofed until a press proof measures it. Newsprint prints as a light ink on white uncoated stock, and we use no Pantone ink until a printed proof shows one is needed."
   - `R['25.2']['basis']` adds "and of December 9, 2026, approving the seven brand colors’ values as the values a printer proofs".
   - `specs`: "Values" adds "; the seven approved as the values a printer proofs" (the chart tokens were not approved by name, so the row keeps them apart); "Spot colors" was "None until a printer proofs" and reads "No Pantone ink until a printed proof shows one is needed".
   - `correct_caption`: "…and their approved CMYK values, each to be proofed."
   - No figure changed. The table's head ("Print, C M Y K, to be proofed") and the chapter intro ("Every color value here is the profile’s prediction, to be proofed on press before a run.") already say "to be proofed" and stay.
3. **Item 3, 15c-GC-5, Rule 24.12's failure caption and alt.** As my chat 15c notes proposed, in a shorter form.
   - `failure_caption`: was "The back cover’s tagline reads “A country that answers to the people,” one word off the locked line." Now "The back cover’s tagline changes one word of the locked line, printing “the people” for “its people”."
   - `failure_alt`: was "A dark back cover with the tagline A country that answers to the people., whose last words differ from the locked line." Now "A dark back cover whose tagline changes one word of the locked line: it ends on the people, where the locked line ends on its people."
   - `fail_tagline`, the drawing's misquote, stays; the main session marks the plate `locked`.
4. **Item 4, ED15c-2.** Waiting on the engineer's "ED15c-2 done".
5. **Item 5, B1 and C1.** No chapter 24 or 25 word says the arrow draws in another face. The arrow appears only as `pillar_separator` ("→") on page 20 and the poster, with comments that cite BR-S1; every rule, caption and alt names "the four pillars" and nothing about a face. Chapter 24's colophon line "Set in Inter Tight, Inter and Lora" stays true once B1 puts the arrows in Inter. C1 needs no words. No change.
6. **Item 6, B2.** Waiting on the main session's word.

## Requests

- ~~Engineer, `print-piece.mjs` (DR-424): the view keys, the 288 pt style key and any `P06` field.~~ Answered by the main session's relay, 00:33 UTC: `poster` and `photograph`, `sdisplayl`, and no `P06` field (the form lives in `specs/a48-poster.json`).
- **Engineer or main session, Rule 25.7's plate (open):** the scale each poster draws at on the plate at 1,440 px and at 390 px, once the generator's `25.7` entry draws both views, so the caption can say where its scale holds, as every chapter 25 caption does since CD15c-M1.

## Not fixed

| Code | Source | Where | What is wrong | Suggested fix | Why not made | Status |
|---|---|---|---|---|---|---|
| ED15d-1 | Item 1 | `R['25.7']['correct_caption']` | The caption gives no scale | The scale from the plate's measure at 1,440 and 390 px | Waits on the engineer's build of A48's photograph view and the plate | Open, this chat, on the engineer's measure; the distance table's 288 pt row, its other half, was written at 00:33 UTC |

## Tested

- 00:33 UTC: the module loads with the new row, `P06['alts']` and `P06['legends']` hold exactly `poster` and `photograph`, and the sweep reads 2,548 strings with no finding.
- Both modules load by import (`python3 -I -c`, `importlib`), and `python3 -I phase4_ch25_words.py --piece P06` prints the new alts and legends.
- A sweep in my scratch (`c15d/editor/sweep.py`) read all 2,547 strings the two modules hold (every module-level string, dict, list and tuple): no em or en dash, straight quote or apostrophe, exclamation mark or ⟦key⟧ stand-in, and none of the listed filler, hedge or corporate words (genuinely, really, truly, actually, simply, just, leverage, underscore, reflect, perhaps, somewhat, very and others). I tested the sweep on a planted string first; it caught each mark and word.
- A second script ran the guide check's locked-line test (its four lines and their fragments, from `guide_check.js`'s `LOCKED`) over the same strings: the one near miss left is `R['24.12']['fail_tagline']`, the drawing's misquote, which the main session marks `locked`. The new caption and alt hold no fragment of the tagline.
- I read every changed string by eye against chapter 02's rules.

## Not tested

- I ran no generator, kit build, `--page-words` or browser. No plate or export has been seen with these words, and the guide check has not run on them.
- The two-view plate for Rule 25.7 does not exist yet, so its caption and alt are written to the main session's call and DD15a-4.4's no-photograph column, not to a picture.
