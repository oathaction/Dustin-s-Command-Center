# Chat 15 editor notes

Written December 5, 2026 by the editor (oa-editor). Started 01:15 UTC.

## Where I am

- 01:15 UTC: reading the brief, chapter 02's rules and chat 15a's words.
- 01:23 UTC: item 1's first pass done: both modules written with chat 15a's words carried across (checked by script, "Tested"). The shape is under "Contracts" below, for the design director and both engineers. Next: item 2, the open rows; then item 3 once "Running order: done" appears.

## Routine calls

## Contracts

Neither engineer nor the design director had written a contract at 01:23 UTC, so the modules take the shape below: a dict keyed by page (or piece) and slot, the slots named as the specs' slot tables name them. Tell me under "Requests" if your contract wants another shape, and I change the module, never your file.

**`work/build/scripts/phase-4/phase4_ch24_words.py`** (the report, chapter 24)
- `ORDER`: the page slugs in reading order (`cover`, `contents`, `summary`, `opener_1`, `question`, `route`, `budget`, `revised_route`, `household`, `action`, `sources`, `back` until the 20-page order lands). A page's number comes from its place here, so a cross-reference such as "page 8 asks whether it worked" is written `page {revised_route}` and follows the page when the order moves.
- `PAGES[slug]`: one page's words, every cross-reference resolved. Shared keys on every page: `number`, `slug`, `side` (recto or verso), `name` (the one name: kicker, contents, status line, bookmark), `template`, `tone` (light or dark), `kicker`, `label` ("Illustrative", or None on the back cover), `read_aloud` ("Page 3 of 12: Summary"), `bookmark`, `alt`, `foot` (`{'line', 'folio'}`, or None on the covers). Template slots, by template: Cover `issue_numeral`, `title` (lines), `dek`, `photograph` (`label`, `lines`); Contents `headline`, `intro`, `list_head`, `entries` (each `section`, `name`, `page`); Executive summary `headline`, `intro`, `parts` (each `head`, `text`), `evidence_label`, `chart_label`, `rail_title`, `figures` (each `figure`, `words`), `source_line`; Section opener `section_number`, `title`, `pillar`, `pillar_read_aloud`, `dek`; Narrative `headline`, `quote`, `attribution`, `columns` (each `head`, `text`), `photograph`; System map `evidence_label`, `grade_line`, `headline`, `reading_guide`, `chart_label`, `lanes`, `steps` (each `number`, `name`, `lane`, `text`, `public`), `source_line`; Evidence `evidence_label`, `grade_line`, `headline`, `measure_line`, `reading_guide`, `chart_label`, `bars`, `annotation`, `notes`, `source_line`, `table` (`head`, `rows`, `total`); Comparison `headline`, `intro`, `counts`, `chart_label`, `cards` (each `name`, `fields`), `source_line`, `subhead`, `paragraph`; Case study `headline`, `intro`, `evidence_label`, `chart_title`, `measure_line`, `chart_label`, `figure`, `figure_words`, `context_bars`, `notes`, `table`; Action `headline`, `moves` (each `head`, `text`), `hinge_after_move`, `meeting` (`date`, `date_lines`, `place`); Sources and methods `headline`, `table`, `method`, `invented`, `colophon`, `strip_read_aloud`; Back cover `tagline` (lines), `promise`, `pillars`. A headline is a list of its lines, broken by sense (Rule 1.7.1 of the specs): set each break hard.
- `READER`: the reader's words as templates (`status_one` "Page {n} of {N}: {name}", `status_spread`, `loading`, `failed`, `full_one`, `full_spread`, `words_one`, `words_spread`, `true_size`, `show_button`, and the fixed lines). `reader_lists()` gives this edition's line above the reader, the contents row's alt and every page's status.
- `A03`: the kit sample's keys (`section_label`, `title`, `sources`, `alt`, `plate_line`, `census_note`); its headline, intro, sections and figures are page 3's own (`PAGES['summary']`).
- `SERIES`, `LOCKED`, `LABEL`, `LABEL_DATA`; `W` and `R` (the chapter's words and its rules, item 4).
- `page_words('all' | slug | number)`. Run the file to print every page as JSON: `python3 -I work/build/scripts/phase-4/phase4_ch24_words.py [--page 3|summary|all]`.

**`work/build/scripts/phase-4/phase4_ch25_words.py`** (print and presentation, chapter 25)
- `PIECES[id]`, with chat 15a's provisional ids P01 to P07 until the design director numbers them as A45 on: P01 `front` and `back` faces, P02 the letterhead, P03 to P05 the three slides (each with `speaker_notes`), P06 the poster, P07 `face_a` and `face_b`. Slots as DD15a-4's tables name them.
- **Runs.** Where an invented item sits among real words (the explainer, the letterhead, the slides, the poster, the tent), the slot is a list of runs, each `{'text': ...}`, with `'label': 'Illustrative'` on the run the label follows. The label prints right after that run's last word, glued to it (one unbreakable span), and is read right after it (AL15a-11). `plain(runs)` joins them for an alt, a PDF's text or the speaker notes.
- P05 reads S04's words from `work/build/chart-kit/specs/s04.json` at import, so the data slide never types an approved chart's words twice.
- `piece_words('all' | id)`; run the file to print JSON: `python3 -I work/build/scripts/phase-4/phase4_ch25_words.py [--piece P01|all]`.

## Words for

## Done

1. **Item 1, the words modules (01:15 to 01:23 UTC).** Created `work/build/scripts/phase-4/phase4_ch24_words.py` (the twelve pages, the reader's words, A03's keys) and `phase4_ch25_words.py` (P01 to P07) from chat 15a's words file, sections 5 to 8, exactly, with Q15a-5 to Q15a-8's answers in them, in the shape under "Contracts". Apostrophes and quotation marks are typographic, as the pages print them (D3-1595). Page references inside the words follow `ORDER`, so they move with the 20-page order.

## Requests

## Not fixed

| Code | Source | Where | What is wrong | Suggested fix | Why not made | Status |
|---|---|---|---|---|---|---|

## Tested

## Not tested
