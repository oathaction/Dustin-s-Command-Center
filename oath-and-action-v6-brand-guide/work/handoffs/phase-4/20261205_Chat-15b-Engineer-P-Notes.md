# Chat 15b: Engineer P notes

Engineer P (oa-engineer): chapter 25's print pieces (A45 to A49), print color, the PDF tools and the chart kit for S99 to S110. Started 04:10 UTC, December 5, 2026. Scratch `$EP` = `/tmp/claude-0/s/674283239149/scratchpad/c15b/fix/engineer-p/`. Builds go only into `$EP` until section 6 of the fix brief says "Readers done".

## Where I am

04:10 UTC: read the role file, the fix brief and my chat 15 predecessor's notes. Starting brief item 4.3.1 (D4-1170, pin the print tools' build stamps). Item 4.3.2 (15-MS-2) held for the craft reader's ruling.

04:15 UTC: the three stamps found and pinned in the tools (print_fonts.py, slides_pptx.py); press_pdf.py and pdf_tags.py already pinned theirs (below). Next: two scratch builds of A43 and A45 to A49, each in a fresh temporary folder, compared byte for byte.

**Caution for every builder (04:15 UTC):** `oa-app.mjs build` writes each plate into `work/build/app-kit/plates/` unless it is given `--plates DIR` or `--no-plates` (oa-app.mjs line 1099, `write_plate(o.plates, ...)`; `--out` and `--exports` do not move it). My scratch builds pass `--plates $EP/bN/plates`.

## Routine calls

- D4-xxx | The print faces keep their source font's own head.created and head.modified (fontTools' recalcTimestamp off), not the export's date | The faces are cached and shared by every piece and by A43 and A44; a stamp from one content file's date would make the same face differ by piece. The source's stamp is fixed, so a face is a function of its source file and weight alone (Inter 2024-05-24, Inter Tight 2022-12-08, Lora Italic 2023-12-13)
- D4-xxx | The .pptx's core properties take the deck's date (the content file's export_date) for created and modified, and an empty last-modified-by and description | python-pptx's template wrote 2013 dates, its author's name (a real person who did not make this deck) and "generated using python-pptx" into the client's file; empty fields need no new words
- D4-xxx | Every .pptx zip entry is dated the deck's date at midnight, in python-pptx's order, compression and attributes | python-pptx dates each entry by the clock (zipfile.writestr with a name)

## Contracts

## Done

## Requests

## Not fixed

| Code | Source | Where | What is wrong | Suggested fix | Why not made | Status |
|---|---|---|---|---|---|---|
| 15-MS-2 | Brief 4.3 item 2 | A48, the poster's "Bring a question" block | Held: the craft reader rules whether the block moves; my predecessor measured its label on "Meeting Room"'s baseline (1920 pt) | The craft reader's ruling | Held by the brief | Held |

## Tested

## Not tested
