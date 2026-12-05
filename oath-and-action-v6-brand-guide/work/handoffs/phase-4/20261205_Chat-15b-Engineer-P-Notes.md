# Chat 15b: Engineer P notes

Engineer P (oa-engineer): chapter 25's print pieces (A45 to A49), print color, the PDF tools and the chart kit for S99 to S110. Started 04:10 UTC, December 5, 2026. Scratch `$EP` = `/tmp/claude-0/s/674283239149/scratchpad/c15b/fix/engineer-p/`. Builds go only into `$EP` until section 6 of the fix brief says "Readers done".

## Where I am

**D4-1170, the print tools' stamps: done, 04:20 UTC** (Done, item 4.3.1). Two scratch builds of A43 and A45 to A49, each in a fresh temporary folder: 21 of 21 exports byte for byte the same. A43's PDF changes bytes once (179,131 to 179,122) and draws the same.

**Addenda 6.2 and 6.3, my items (from 04:20 UTC):** ST-13 done; CR-S7 (15-MS-2) done in the renderer, proved in scratch; working on CR-S5, ST-2 with CR-S6, ST-5's label, CR-S14; ST-1 waits on the editor's words; CR-S15 waits on the accessibility reader; BR-S1 and CR-S12 need others (Requests).

04:15 UTC: the three stamps found and pinned in the tools (print_fonts.py, slides_pptx.py); press_pdf.py and pdf_tags.py already pinned theirs.

**Caution for every builder (04:15 UTC):** `oa-app.mjs build` writes each plate into `work/build/app-kit/plates/` unless it is given `--plates DIR` or `--no-plates` (oa-app.mjs line 1099, `write_plate(o.plates, ...)`; `--out` and `--exports` do not move it). My scratch builds pass `--plates $EP/bN/plates`. Told the main session at 04:16; section 5 now names `--plates`.

## Routine calls

- D4-xxx | The print faces keep their source font's own head.created and head.modified (fontTools' recalcTimestamp off), not the export's date | The faces are cached and shared by every piece and by A43 and A44; a stamp from one content file's date would make the same face differ by piece. The source's stamp is fixed, so a face is a function of its source file and weight alone (Inter 2024-05-24, Inter Tight 2022-12-08, Lora Italic 2023-12-13)
- D4-xxx | The .pptx's core properties take the deck's date (the content file's export_date) for created and modified, and an empty last-modified-by and description | python-pptx's template wrote 2013 dates, its author's name (a real person who did not make this deck) and "generated using python-pptx" into the client's file; empty fields need no new words
- D4-xxx | Every .pptx zip entry is dated the deck's date at midnight, in python-pptx's order, compression and attributes | python-pptx dates each entry by the clock (zipfile.writestr with a name)
- D4-xxx | A43's PDF takes new bytes once (179,131 to 179,122), its fonts' head.modified moving from the build's clock (02:22 UTC today) to the source fonts' own dates; its six pages draw the same at 96 and 288 dpi and pdftotext reads the same words | DR-390 approved CR-11's file; this changes no glyph, word or pixel, and from here a rebuild keeps its bytes
- D4-xxx | CR-S7 (15-MS-2): the poster's room line keeps columns 1 to 4 and "Bring a question" moves to column 5 (616 pt), its label still on the room's 1920 baseline; a build fault if the room's words and the block stand under 24 pt apart (46.7 pt as built) | The craft reader's fix, ruled by the main session (addendum 6.3)

## Contracts

### Build stamps (D4-1170), for Engineer R and every builder

Every PDF and .pptx the kit writes is a function of its text, fonts and drawing; no clock reaches the file. Where each stamp is set:

| File | Stamp | Set from | Where |
|---|---|---|---|
| Print faces (TrueType, cached in `$TMPDIR/oa-print-fonts`) | `head.created`, `head.modified` | the source WOFF2's own | `tools/print_fonts.py` (VERSION `print-fonts 2` remakes older caches) |
| Press PDF | Info dates, XMP dates, DocumentID, InstanceID, `/ID` | `--date` (the content file's `export_date`); the IDs from a hash of title, date and the drawing | `tools/press_pdf.py` step 3 (already so in chat 15) |
| Press PDF | Ghostscript's dates | `SOURCE_DATE_EPOCH` from `--date` | `tools/press_pdf.py` step 2 (already so); Ghostscript's own `/ID` is replaced in step 3 |
| Press PDF | Ghostscript's subset tags (`BPHWHB+`) | a hash of the font data, so fixed once the faces are | nothing to set |
| Reading PDFs and A43's PDF | `/CreationDate`, `/ModDate`, XMP dates | `--date`, else the date the file's name starts with | `tools/pdf_tags.py` (chat 14b's PR-S7); Chromium writes no `/ID` |
| .pptx | core `created`, `modified`; every zip entry's date | DECK.json's `date` (the content file's `export_date`), else `SOURCE_DATE_EPOCH` | `tools/slides_pptx.py` |

A44's press and reading PDFs (Engineer R's) use the same tools, so their bytes also change once, at their next build, and then hold. Not stamps: the exports manifest's `written` and each plate's `written` are the kit's own records of when it ran.

## Done

- **Item 4.3.1, D4-1170, the print tools' stamps** (04:20 UTC). Found: (1) fontTools stamps `head.modified` with the clock when `print_fonts.py` saves a face, and Chromium's subset carries the head table into every PDF, so each new temporary folder gave other font bytes, hence other bytes in A43's, the reading and the press PDFs (and other Ghostscript subset tags, which hash the font data); (2) python-pptx dates every zip entry by the clock, and its template's core properties carry 2013 dates, "Steve Canny" as last modified by and "generated using python-pptx". Already pinned in chat 14b and 15: the reading PDFs' and A43's dates (`pdf_tags.py`; Chromium writes no `/ID`), and the press file's dates, XMP and IDs (`press_pdf.py`; Ghostscript's dates by `SOURCE_DATE_EPOCH`, its `/ID` replaced). Tested before the builds: Ghostscript's output from one input twice differs only in its trailer `/ID`, which step 3 replaces; two inputs differing only in Chromium's Info dates give the same press file. Changed: `work/build/app-kit/tools/print_fonts.py` (`recalcTimestamp=False`, VERSION 2), `work/build/app-kit/tools/slides_pptx.py` (`deck_date`, `pin_zip`, core properties). **Proof:** `oa-app.mjs build A43 A45 A46 A47 A48 A49` twice under the lock, at 04:17 and 04:18 UTC, into `$EP/b1` and `$EP/b2`, each with its own new `TMPDIR` (so the faces were made afresh each time): all 21 exports (6 PDFs press and reading, the slide PDF, the .pptx, A43's PDF, 11 PNGs) byte for byte the same by SHA-256; the manifests differ only in `written`. **A43:** the approved file (git 221a9bed) and the new one differ in bytes (179,131 against 179,122) and in nothing a reader meets: pdftoppm at 96 and 288 dpi, 6 of 6 pages pixel for pixel the same at each; pdftotext (raw and `-layout`) the same; pdffonts the same; pdfinfo the same but the size; the embedded faces' `head.modified` was "Sat Dec 5 02:22:33 to 02:22:37 2026" and is now each source's own date.
- **ST-13** (04:12 UTC): `work/build/scripts/phase-4/ch24_25_chart_data_check.py` expects S109's table total as hours, `['Hours', str(2 * len(svc)), str(2 * len(hhd))]`. Run under the lock: 41 passed, 0 faults.
- **CR-S7 (15-MS-2)** (04:16 UTC, in scratch): `renderers/print-piece.mjs`, the poster: the room line takes columns 1 to 4 (496 pt); "Bring a question" and its line start on column 5 (616 pt, the edge of "7 p.m. Your 90 seconds") over columns 5 to 12, the label still on 1920; a new check (`GUTTERS`, `gutters_of`) faults the build when the room's last ink and the block's first stand under 24 pt apart: 46.7 pt in the 04:17 and 04:18 builds, 0 faults. Placed with the next real build after "Readers done".

## Requests

- **Editor and design director, CR-S12 ("1 pages"):** the words are the editor's template `R['25.9']['cells']['size']` and `['reading']` ("{pages} pages"), filled by `phase4_ch25_build.py`'s `_pf_fields`; my summary gives the count as a number. Suggested: the editor writes the count's two forms (for example `'page_count': {'one': '1 page', 'other': '{n} pages'}`) and the templates read `{pages}`; the design director's `_pf_fields` fills it by the count. Nothing in `preflight_summary.py` can fix it without the template.

## Not fixed

| Code | Source | Where | What is wrong | Suggested fix | Why not made | Status |
|---|---|---|---|---|---|---|

## Tested

- 04:11 to 04:13 UTC: `print_fonts.py` into two new folders 2 s apart: 14 faces, SHA-256 the same; each face's head stamps read back as the source's. `press_pdf.py` on one input twice (`--no-proof`): the same file; Ghostscript's stage differs only in its trailer `/ID`; two inputs differing only in Info dates: the same file. `slides_pptx.py` twice on the production reader's `deck.json` copy, 2 s apart: the same bytes; entries dated 2026-12-05 00:00; core properties as above; 0 faults.
- 04:12 UTC: `ch24_25_chart_data_check.py` under the lock: 41 passed, 0 faults.
- 04:17 and 04:18 UTC: two scratch builds of A43, A45 to A49 under the lock (browser gate "OK to open one" before each): 0 faults each; veraPDF ua1 compliant on A45, A46, A48, A49 and the slide PDF; press files 0 faults, CID TrueType only; 21 of 21 exports byte for byte between the builds. A43 against git: pdftoppm 96 and 288 dpi, pdftotext, pdffonts, pdfinfo (above).

## Not tested

- The .pptx with its new core properties in PowerPoint (none here); LibreOffice 24.2 opened and rendered it in both builds.
