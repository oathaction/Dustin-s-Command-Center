# Chat 15b review: production (PR)

The production reader (oa-engineer as reviewer, then a simulated producer), chat 15b, Phase 4. Started 03:59 UTC, December 5, 2026. Scratch: `/tmp/claude-0/s/674283239149/scratchpad/c15b/review/production/` (`$PR` below). The producer test's files: `work/handoffs/phase-4/chat-15b-production-test/`.

Status, 04:13 UTC: the engineer's review is written; the producer test is next. Sections marked (pending) fill as it runs.

## 1. Score

(Pending the producer test.)

## 2. Must fix

### PR-1. Chapter 25's print-piece style redraws 52 marks in chapter 21's atlas plates

- **Where:** the page of record, chapter 21 (`#atlas`), the atlas page plates (A11 to A20); the cause is `work/build/app-kit/renderers/print-piece.mjs`'s root class `pp` and its style `plates/print-piece.css`, as `tools/app_plates.py` scopes it.
- **What is wrong:** the print piece's root rule is `.pp:where(.oa-app-art *,:not(:root *)){position:relative;box-sizing:border-box;width:816px;height:1056px;overflow:hidden;background:var(--oa-color-surface-newsprint);...}`. The hook scopes every type's style to `.oa-app-art *`, which every plate on the page shares, and the atlas renderer already draws its effect-size glyph as `<svg class="pp" viewBox="0 0 88 22" width="88" height="22">`. Measured in Chromium on the page of record at 1,440 px (`$PR/collide.cjs`): all 52 `svg.pp` glyphs inside chapter 21's plates compute to 816 by 1,056 px, position relative, overflow hidden, a Newsprint ground (rgb 220, 217, 210), and draw 408 by 529 px (and 735 by 951 px in larger frames) where they drew 44 by 11 px (79 by 20). With the print-piece, report-page and slide-deck style blocks taken out of the page, every one returns to 88 by 22 px. No other plate is reached: `rp` and `sd` meet nothing outside chapters 24 and 25, and chapter 24's reader set (`c-24-report-reader.css`) has every selector under `.oa-spreads`. Chapter 21 is approved (DR-329), so this is a regression in approved work, and the strict build's checks did not catch it.
- **Fix:** give the print piece a root class no other renderer uses (for example `pp-sheet`, or `oa-pp` with its children renamed), rebuild A45, A46, A48 and A49 under the lock, then the chapter 25 generator and the strict build; confirm the 52 glyphs at 88 by 22 px. Add a check to the hook or the guide build that fails when a type's style names a class another type's plate carries.
- **Owner:** Engineer P (`print-piece.mjs`, `plates/print-piece.css`); Engineer R for the check in `tools/app_plates.py`.

### PR-2. The `.pptx` names a stranger as its last editor and says it was made in 2013

- **Where:** `work/build/exports/phase-4/20261205_Slides-Open-Primaries-Briefing.pptx` (A47); `work/build/app-kit/tools/slides_pptx.py`, `build()` before `prs.save(out)` (line 150).
- **What is wrong:** the deck keeps python-pptx's default template's properties. `docProps/core.xml`: `<cp:lastModifiedBy>Steve Canny</cp:lastModifiedBy>` (python-pptx's author, a real person), `<dc:description>generated using python-pptx</dc:description>`, `<dcterms:created>2013-01-27T09:14:16Z</dcterms:created>` and `<dcterms:modified>2013-01-27T09:15:58Z</dcterms:modified>`, with `dc:creator` empty. `docProps/app.xml` says `Microsoft Macintosh PowerPoint`, `On-screen Show (4:3)` and `Slides 0`, and `ppt/presentation.xml` sets `sldSz cx="12192000" cy="6858000" type="screen4x3"`: a 16:9 deck labeled 4:3. A partner who opens File, Info in PowerPoint reads that a stranger last edited the Oath & Action deck in 2013.
- **Fix:** set `core_properties.author` and `last_modified_by` to "Oath & Action", `created` and `modified` to midnight UTC of the export date, `description` to the deck's one-line purpose or empty, `revision` 1; write `app.xml` from the deck (16:9, three slides, three notes) or drop its counts; set `sldSz`'s `type` to `custom` (or remove it). Read them back in `report()` and fault on any python-pptx default.
- **Owner:** Engineer P.

(More Must fix items follow once the producer test has run.)

## 3. Should fix

### PR-3. Rebuilds move every PDF and the `.pptx` (D4-1170, sharpened)

- **Where:** `work/build/app-kit/tools/print_fonts.py`, `faces()`, `t.save(dest)` (line 108); `work/build/app-kit/tools/slides_pptx.py`, `prs.save(out)` (line 150).
- **What is wrong:** chapters 24 and 25's run orders, rerun in a scratch copy with a fresh `TMPDIR`, kept every proof PNG, every plate, both chapter files, every specimen, the exports manifest and the preflight summary byte for byte, and moved all twelve PDF and `.pptx` files: A44's reading and press PDFs too, which Engineer R's final run recorded as unchanged only because its font cache was warm. Each moved file has the same text (pdftotext), the same fonts but for subset tags, and the same pixels at 40 dpi on every page. Three stamps, one root: (1) `print_fonts.py` saves each static face with fontTools' default `recalcTimestamp`, so `head.modified` takes the clock (two runs a second apart differ in 3 or 4 bytes a face: `head.modified` and the checksum); the faces are reused only while `$TMPDIR/oa-print-fonts` survives, so any new container, CI run or producer moves every PDF that embeds them (A43's approved PDF included); (2) Ghostscript's subset tags follow the font bytes: `press_pdf.py` run twice on one Chromium source wrote identical files with identical tags (`$PR/det/`), so pinning (1) pins them; (3) python-pptx writes each zip entry with the clock (03:13:12 in the repository's file, 04:07:44 in mine); all 55 entries' contents are identical.
- **Fix:** in `faces()`, open with `TTFont(src, recalcTimestamp=False)` and set `t['head'].modified` to the source's own value before `t.save(dest)`; in `slides_pptx.py`, rewrite the saved zip with each `ZipInfo.date_time` at the export date and the entries in the same order. Prove it by rerunning both run orders twice with two fresh `TMPDIR`s: every export byte for byte.
- **Owner:** Engineer P (DR-413 gives the stamps to Engineer P's fix pass).

### PR-4. The reading files' bookmarks join line-broken words and keep styled capitals

- **Where:** the reading PDFs of A44, A45, A47 and A48; `renderers/report-page.mjs`, `print-piece.mjs` and `slide-deck.mjs`, which call `reading_pdf()` without `o.outline`; `tools/pdf_tags.py` already fixes this when given the words (PR-S6, chat 14b).
- **What is wrong:** read from each file's outline: A44 "What youcan do", "Open while Maria T. isfree", "At public comment onNovember 10"; A45 "01 THE RULE NOW", "02 WHO IT LEAVES OUT", "03 THE BILLILLUSTRATIVE", "H.99011ILLUSTRATIVE Step 2 of 6: Hearing", "YOUR MOVE", "PRIMARY TYPES BY STATE", "...eight states whoseprimaries were open..."; A47 "Who votes in the primarythat decides the seat?", "A voter enrolled in one partyhas no say in another party’s primary."; A48 "The hearingand the vote.", "BRING A QUESTION", "6:30 p.m.How a hearing works", "7 p.m.Your 90 seconds", "7:40 p.m.In the room". veraPDF does not test bookmark text, so every file passes ua1 with them. The structure tree's heading text has the same joins (`pdfinfo -struct-text`: "H3: What youcan do"), which a screen reader that reads the tags without geometry may voice as one word.
- **Fix:** pass each heading's own-case words as `outline` (and `actual` where the style sets capitals), as A43's `document.mjs` does; for the headings' tag text, put a space before each `<br>` in the HTML Chromium prints, or an ActualText with the whole line.
- **Owner:** Engineer R (A44), Engineer P (A45 to A49).

### PR-5. Rule 25.9's table understates the total ink, and A44's page 2 prints 280.8 percent

- **Where:** `work/build/app-kit/color/preflight_summary.py` (the Ink cell's `tac_max`), `tools/press_pdf.py` (line 995, the proof's 1.0 point tolerance), A44 page 2's booklet map (`renderers/report-page.mjs`).
- **What is wrong:** the table prints "highest total ink: 261 percent" for every piece, which is the largest single vector ink. The separations the same tool renders (tiffsep at 150 dpi, overprint simulated) read 276.1 on A45's front and A44's page 16 (K100 type over Pillar Red) and 280.8 on A44's page 2. Located on my own tiffsep render of page 2: 84 pixels in a 0.5 pt line at x 218.5 pt, y 659.6 to 679.3 pt from the trim's top left, C100 M78.8 Y2 K100, a black-plate line overprinting the Prussian of page 8's thumbnail in the booklet map. That is over DD15a-2.8's 280 limit, and `press_pdf.py` passes it inside its 1.0 point tolerance.
- **Fix:** the table reads the proof's largest value (overprint included) and names the page; the booklet map's line over Prussian knocks out, or stops at the thumbnail's edge; the tolerance covers 8-bit rounding only when the vector values, overprint combined, stay at 280 or under.
- **Owner:** Engineer P (`press_pdf.py`, `preflight_summary.py`), Engineer R (page 2).

### PR-6. "1 pages" in Rule 25.9's table

- **Where:** `s-25-9-correct`; `phase4_ch25_words.py` lines 691 and 695 (`'{trim} in; {pages} pages; ...'`, `'Tagged; {pages} pages; ...'`).
- **What is wrong:** the table reads "1 pages" for the letterhead (twice), the poster (twice) and the tent's press file.
- **Fix:** the template takes "1 page" for one.
- **Owner:** the editor (words), the design director (the generator's formatting).

### PR-7. About 11,000 bytes of the kit's measuring attributes ride into the guide

- **Where:** the frames of chapters 24 and 25 (`plates/a44.json`, `a45.json` to `a49.json`), written by `report-page.mjs` and `print-piece.mjs`.
- **What is wrong:** `data-bl` (each block's baseline, 5,388 bytes in chapter 24 and 2,059 in chapter 25), `data-artifact` (513 and 2,210) and `data-template` (812 and 0) are read by the renderers' own checks in Chromium before capture and by nothing on the guide's page: no script and no style selects them (searched across every script and style block of the page of record). About 10,982 bytes a reader never meets. DR-271 asks nothing be cut to meet a figure; these are not content.
- **Fix:** drop the three attributes from each view's markup when the plate is written (after the checks have read the page).
- **Owner:** Engineer R and Engineer P.

## 4. The named places

- **1, EP15-4:** confirmed and sharpened. The `.pptx` names "Inter" and "Inter Tight ExtraBold" and embeds no font; the Illustrative label (slide 1, "  Illustrative") and the evidence chip (slide 3, "  Documented: a Census Bureau survey") are runs with `cap="all"` after two spaces, with no keyline or fill. A partner without Inter gets PowerPoint's substitute at other widths, so the one-line title and both chips can rewrap. Sharper fix: set each chip in its own text box whose outline is the keyline and whose size fits its text (the keyline then cannot sit off its words in any renderer), and print a line in slide 1's notes that the deck needs Inter and Inter Tight (OFL, shipped with the package's fonts). Embedding stays for Phase 5 with PowerPoint. Open.
- **7, the reading files:** veraPDF 1.30.4 `--flavour ua1` passes all six (A44 to A49 and the slide PDF); `pdf_tags.py`'s report: 0 faults on each, tagged, en-US, titles shown, every figure with an alt (9 of 9, 3, 1, 2, 2, 2). Reading order sampled on A44's pages 5 (recto) and 6 (verso): main text, then the rail, as AL15a-8 asks. Every text run in the foot zone of all twenty pages is `/Artifact /Pagination /Footer`; the only tagged text below 718 pt is the cover's date line, which is content. Page 16's date is a Figure with `/Alt` "Tuesday, November 10, 2026, 7 p.m." over three P children ("Tuesday", "November 2026", "7 p.m."), with the large "10" a layout artifact: read once by a reader that honors Alt, and missing its day for one that reads the children. Bookmarks fault (PR-4). The `.pptx`: each slide's title placeholder is first in the shape tree, the wordmark and S04 carry alts, the lockmarks are decorative, notes on all three slides (223, 463 and 1,350 characters); slide 2's "02" numeral box is not marked decorative, so it reads "02" beside the header's "02 Who it leaves out".
- **8, the press files:** `pdffonts`: no Type 3 in any of the five (A44 five faces, A45 four, A46, A48 and A49 three, all CID TrueType, embedded, subset). `pdfinfo -box` on every page: MediaBox and BleedBox equal, TrimBox 9 pt (0.125 in) inside on all four sides (8.5 by 11, 24 by 36 and 11 by 17 in trims). Output intent `/GTS_PDFX`, `CGATS21_CRPC3`, the embedded profile's SHA-256 0c0d5b08..., the registry file's. `press_pdf.py --check`: DeviceCMYK only, no RGB, 0 faults; black-plate type overprinting with OPM 1 (649 runs in A44, 135 in A45, 41 in A48), none knocking out; no images in any press file, so the 300 ppi line passes with nothing to test (the photographs are placeholders). Rule 25.9's table matches the files on sizes, bleed, PDF/X-4, font counts, ink counts and bookmark counts; it understates total ink (PR-5) and reads "1 pages" (PR-6). The CMYK values for board 3, converted again from the profile (sRGB to GRACoL2013UNC_CRPC3, relative colorimetric with black point compensation, LittleCMS through Pillow): all 39 inks within 0.5 point of `20261205_Print-Inks.json`; Charcoal 83.5, 57.6, 27.5, 92.2 against 84, 58, 27, 92; Newsprint 13.7, 11.0, 14.1, 0 against 14, 11, 14, 0; Pillar Red 0, 96.5, 79.6, 0.4 against 0, 96, 80, 0; Prussian 100, 78.8, 1.6, 46.3 against 100, 79, 2, 46. EP15-6 (no PDF/X-4 validator) stands.
- **12, the template system:** (pending, the producer test).
- **14, weight:** the page of record is 15,343,218 bytes; the build report gives chapter 24 399,240 of 520,000 and chapter 25 218,658 of 240,000, which I read from it, not rebuilt. Bytes a reader never meets: about 11,000 (PR-7). The reader's twenty frames are `inert` and `aria-hidden` with each page's words block beside them, so both are met. The 57 and 38 `hidden` elements in the two chapters are the shell's hints and return links (about 3,400 and 2,250 bytes), met on use.
- **15, byte-stable rebuilds:** confirmed and sharpened (PR-3): twelve files move (A44's two PDFs included), every other output holds; the stamps are set in `print_fonts.py` line 108 and `slides_pptx.py` line 150, and Ghostscript's tags follow the fonts.

## 5. For Dustin

(Pending.)

## 6. Tested

- 04:00 to 04:03 UTC, on copies of the repository's exports in `$PR/proj`: veraPDF `--flavour ua1` on the six reading files; `pdf_tags.py` report mode on each; `pdfinfo -struct-text` and a content-stream walk (`$PR/mc_walk.py`, using `pdf_tags.py`'s own decoder) on A44's reading file, every page; the struct elements of page 16 (`$PR/struct_attrs.py`); pdftotext code-point counts of the apostrophe in every PDF.
- 04:03 to 04:05 UTC: `pdffonts` and `pdfinfo -box` (every page) on the five press files; `press_pdf.py --check` on each; Ghostscript 10.02.1 tiffsep of A44 page 2 at 150 dpi and the pixels over 280 percent located.
- 04:05 to 04:08 UTC, under the lock, in a scratch copy of `work/build` with `work/research`'s platform rows and `work/extract/atlas-v7-data.json`, `TMPDIR` in scratch: chapter 24's run order (generator, `oa-app.mjs build A44 A03`, generator) and chapter 25's (generator, `oa-app.mjs build A45 A46 A47 A48 A49`, generator, `color/preflight_summary.py --write`, generator). Every step exit 0; every view 0 faults. Before and after hashes of the exports folder, the plates, the chapter files, the specimens and `color/` (1,219 files): 12 changed, every one a PDF or the `.pptx`; text, fonts (but for subset tags) and pixels at 40 dpi on every page the same; the `.pptx`'s 55 entries the same but for their zip times. The first attempt (04:05 UTC) stopped on the missing atlas extract and moved nothing.
- `check-dimensions.py` on the rebuilt exports: 228 of 228 pass. `tools/export_checks.py` on the rebuilt views: 30 of 30 pass.
- `print_fonts.py` run twice into two folders: every face differs in 3 or 4 bytes (`head.modified`). `press_pdf.py` run twice on the rebuilt A44's Chromium source: both files byte for byte the same, and the same as the rebuilt export.
- 04:10 UTC, Chromium on the page of record at 1,440 px (`$PR/collide.cjs`): computed styles of every `.pp`, `.rp` and `.sd` element inside another chapter's plate, before and after taking chapters 24 and 25's type styles out.
- A paren-aware scan of every selector in the report-page, print-piece, slide-deck and `c-24-report-reader` style blocks, and of the reader script's listeners and selectors (no key handler; one `DOMContentLoaded` listener; its selectors all under `oa-spreads`).
- The inks reconverted from the profile with Pillow's LittleCMS; the profile's SHA-256 checked.
- Byte counts of chapters 24 and 25's sections of the page of record by kind; every script and style block searched for the kit's attributes.

## 7. Not tested

- PDF/X-4 conformance by a validator (none here; EP15-6). Acrobat, PitStop and a RIP were not run.
- Screen readers on the reading files (NVDA, JAWS, VoiceOver); the tags were read by veraPDF, pdfinfo and scripts only.
- The `.pptx` in PowerPoint, Keynote or Google Slides; it was read by python-pptx and its XML only, and not rendered in LibreOffice by me.
- The reading order of A44's other eighteen pages against the rail, beyond pages 5 and 6 (the accessibility reader's lens).
- Whether chapter 21's 52 enlarged glyphs show in the shared capture set: that set holds chapters 24 and 25 only.
- The guide's strict build and the guide check (the main session's).
