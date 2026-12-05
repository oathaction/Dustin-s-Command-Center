# Chat 15: Engineer R notes (the report and its reader)

Engineer R (oa-engineer), chat 15, Phase 4. Owns the report renderer `work/build/app-kit/renderers/report-page.mjs`, `specs/a03-report-page.json`, `specs/a44-*`, the report reader (`c-18-report-reader.js` behind its opt-in) and the kit's shared files (`oa-app.mjs`, `lib.mjs`, `check-dimensions.py`, `tools/export_checks.py`, `tools/app_plates.py`, the exports manifest).

## Where I am

- 01:15 UTC: started. Read role file and brief, the specs whole, both kit READMEs, AL15a.
- 01:18 UTC: contract R15-C1 to R15-C4 written under "Contracts". Building the page system in `report-page.mjs` next.
- 01:26 UTC: page system in `report-page.mjs` drawn and measured: page 3 (the summary) draws from the editor's words (through a scratch shim until `phase4_ch24_build.py` exists) with every block's first baseline within 0.1 pt of its unit (20 blocks). The figure row sets as live text in Figure M (DD15a-1.5 allows it where the kit does not draw the row) until the data lead's indicator-row spec lands. Next: the reading PDF step, then the checkpoint write.
- 01:34 UTC: **first look ready** (brief 4.3.2): pages 1 (the cover, crop-of-B form), 3 (Key findings, the chat 15 R03), 10 and 11 (the center spread, S100 and S101 drawn by the chart kit at 641 kit px) built through the kit into `plates/a44.json` (views p01, p03, p10, p11) and `work/build/exports/phase-4/20261205_Research-Brief-01-Page-NN-Proof-1632x2112.png`, with the four-page reading PDF. They draw the 15a templates with chat 15's corrections; hand-over 2's raised templates replace them as they land. Frames as placed: p01 2,430 bytes, p03 5,593, p10 6,976, p11 5,956.

**Checkpoint page: done, 01:30 UTC.** Page 3 (Key findings in the twenty-page order; the summary, A03 moved onto the new system) is built through the kit from the generator's words (`phase4_ch24_build.py --page-words A44`, words hash recorded, not provisional): `work/build/app-kit/plates/a44.json` (view `p03`), `work/build/app-kit/plates/report-page.css`, and two exports in `work/build/exports/phase-4/`: `20261205_Research-Brief-01-Page-03-Proof-1632x2112.png` (365,644 bytes) and `20261205_Research-Brief-01-Reading-Letter.pdf` (57,912 bytes, one page, tagged; Engineer P's PDF/UA step and the press PDF still to come). **Bytes as placed:** the page's frame 5,593 bytes; the report's style once for the chapter, 4,843 bytes (`report-page.css`, before the hook scopes it); the lockmark's symbol 912 bytes, already carried for chapters 20 and 21, so 0 new. The figure row is live text (Figure M) until the data lead's indicator-row spec lands; the kit's drawing will add its SVG (I will report the difference). The reader's controls and each page's words block are not in these bytes yet (estimate: about 1,200 bytes a page for the words block, DD15a-6.3's figure, and the controls once).

- 01:38 UTC: read the main session's 01:38 relay and addendum 7.1 (page 10 a full-page drawing of four lanes, the rail mirrored to the outside edge, one working red on page 16, acts 4 to 7, 8 to 13, 14 to 17, page 3's three findings). The raised styles (hand-over 2.1), the rail's machinery (entries anchored to the line they serve, measured on the last pass) and the dark grounds (2.3, Prussian with White type and no foot hairline) are in the renderer; the rail's columns wait on the revised hand-over 2. Building the reader and the PDFs now; the raised templates as the design director lands them.

- 01:47 UTC: the reading PDF now runs Engineer P's step (`print-parts.mjs` `reading_pdf`, `pdf_tags.py --write --ua --foot-zone 80`, the running foot and folio hidden from the tags so they become pagination artifacts): **veraPDF `--flavour ua1` passes** on the twelve pages built so far (scratch, 01:48 UTC). The press PDF runs Engineer P's tool with 0 preflight faults (largest total ink 261 percent). The reader is drawn (every page's frame once, its words block, the controls, the true-size lines) and walked at four widths in a scratch harness (under "Tested"). Templates drawn: cover (with the acts and date), contents (acts, front and end row, booklet map), key findings, opener (numeral, pillar icon and word), narrative, case study, feature chart, system map, evidence, back cover. Waiting on the revised hand-over 3 (the design director withdrew it at 01:44 to rewrite it for the mirrored rail) before setting their final positions.

## Shared-file edits (announced before each)

- 01:29 UTC: **the exports manifest** (`work/build/exports/phase-4/20261121_Phase-4-Exports-Manifest.json`): the kit adds A44's page 3 entries (the proof PNG and the one-page reading PDF) and I take out A03's two chat 10 studio-sample entries and their two files (brief 4.3.7; git keeps them). No other application's entry or file moves; proved by diff below under "Tested".

- 01:34 UTC: **the exports manifest** again: A44's entries become pages 1, 3, 10 and 11's proofs and the four-page reading PDF (the creative director's first look). No other application's entry moves.

## Routine calls

- D4-xxx | The report is one application, A44 (`specs/a44-research-brief-01.json`), whose 20 pages are its views; A03 becomes A44's page 3 (`"of": "A44", "page": 3`), building page 3 alone for the checkpoint and writing no export of its own once A44 builds | Brief 4.3.1 asks one content file unless a reason splits it; drawing page 3 in two applications would place it twice in the guide (V33, weight item 6), and spec 2.9 rebuilds A03 as R03
- D4-xxx | The report renderer captures its own exports and writes its own plate views (`build()`, as `video-frame.mjs` and `document.mjs` do), so `oa-app.mjs` takes no edit for the report | Keeps chapters 16 and 20 to 23's run orders byte for byte; one shared edit fewer
- D4-xxx | Each text block is placed by its first baseline in points, and the build measures every block's first baseline in Chromium and faults one more than 0.1 pt from its template's position | DD15a-1.4 and DD15a-2.10 ask every block on the grid; a measured check catches a font metric the arithmetic misses

## Contracts

Written 01:18 UTC. Contract R15-C1 (the application), R15-C2 (the words each template reads), R15-C3 (the plate and the reader's placement), R15-C4 (the exports). The design director's running order may add templates; each new template's slots follow R15-C2's naming rule, so no new contract is needed for them.

### R15-C1. The application's shape

- **One content file for the whole report**: `work/build/app-kit/specs/a44-research-brief-01.json`, `"type": "report-page"`, `"guide": true`, `"platform": "print.letter"`, `"words_generator": "work/build/scripts/phase-4/phase4_ch24_build.py"`. It holds the running order: `"pages": [{"n": 1, "template": "cover", "form": "crop-of-b"}, {"n": 2, "template": "contents"}, ...]`, one entry a page, in the design director's order (hand-over 1). Side (verso or recto) follows the number (even is a verso). Each page's charts by chart kit id (`"chart": "s99"`), drawn by the chart kit at the print scale (k = 16.5 / 21 pt a kit px, DV15a-2), never redrawn. The content file holds no word a reader meets.
- **A03 moves into A44** (routine call, first under "Routine calls"): page 3 of A44 is A03 on the new system. `specs/a03-report-page.json` stays and is rewritten to `{"id": "A03", "of": "A44", "page": 3, "guide": false, ...}`: it builds page 3 alone through the same renderer, for the weight checkpoint and for a reader who wants one page, and writes no export of its own once A44 builds (A44 writes page 3's proof). The two chat 10 studio-sample exports leave the exports folder and the manifest when A44's page 3 lands (brief 4.3.7; git keeps them).
- **Renderer**: `work/build/app-kit/renderers/report-page.mjs`, rebuilt: it exports `render(spec)` and `build(args)` (the video frame's and the document's pattern), so it captures its own exports, runs its own checks and writes its own plate views; `oa-app.mjs` needs no edit for it. The page system (DD15a-1, DD15a-2.1) is one table of constants at its head: trim 612 by 792 pt, bleed 9 pt, margins 60 outside and 48 inside, twelve columns of 31 pt with 12 pt gutters, b = 16.5 pt, fine step 2.75 pt, the print point scale, the head and foot, the chip, the ask card, the placeholder. Every text block is placed by its first baseline in points (`bl(units)`), and the build measures each block's first baseline in Chromium and faults one that sits more than 0.1 pt off where the template puts it.
- **Templates**: one function a template in the renderer, named as the specs name them (`cover`, `contents`, `summary`, `opener`, `narrative`, `system-map`, `evidence`, `comparison`, `case-study`, `action`, `sources`, `back-cover`, and each new one under the design director's name for it, lower case, hyphens). A page whose template the renderer does not have yet draws a placeholder page marked "⟦template: name⟧" and faults, so nothing half-built reaches a plate.

### R15-C2. The words each template reads (`--page-words A44`)

**Amended 01:26 UTC: the renderer reads the editor's shape as `phase4_ch24_words.py` writes it** (its docstring's "Shape"), so neither the editor nor the design director changes a key for me. I ask the generator to print, for `--page-words A44`: `{"A44": {"series": SERIES, "locked": LOCKED, "pages": page_words('all'), "reader": READER with reader_lists() merged in}}`. Pages are a list in reading order, each with its `number`; the renderer finds a page by `number`. Each page's slots are the editor's keys (`kicker`, `label` as the label's words or None, `headline`, `intro`, `parts` [{head, text}], `evidence_label`, `grade_line`, `chart_label`, `figures` [{figure, words}], `source_line`, `foot` {line, folio}, `issue_numeral`, `title`, `dek`, `photograph` {label, lines}, and the rest as the editor names them). The table below was my first draft; where it and the editor's keys differ, the editor's keys govern.

The design director's generator prints, for `--page-words A44`, one JSON object; the editor's module holds every word. Shape:

```
"A44": {
  "report":  { "title": "...",                       # the PDF's dc:title and <title> (AL15a-8)
               "foot": "Oath & Action / Research brief 01",
               "illustrative": "Illustrative", "illustrative_data": "Illustrative data",
               "placeholder": "Placeholder" },
  "pages":   { "1": { "name": "Cover", "alt": "...", ...template slots... },
               "2": { ... }, ... "20": { ... } },
  "reader":  { see below },
  "pacing_alt": "..."                                # the pacing strip's one alt (DD15a-3.4)
}
```

Every page entry carries `name` (one name a page: the kicker, the contents, the status line, the PDF bookmark; AL15a-4) and `alt` (two sentences at most, AL15a-1). Slot keys are the specs' slot names, lower case with underscores. Values: a string; a headline or title as a list of lines, broken where the editor breaks it (DD15a-1.7.1); a part with a head as `[head, text]`; a list as a JSON list. The renderer adds the no-break space between a figure and the word before it (DD15a-1.7.5), the hanging quote mark and the Illustrative chip after the kicker; the editor writes curly quotes, the true minus and no dash. Where the page takes the Illustrative label after its kicker, `"label": true` (pages 1 to 19 of Research brief 01 by DR-97 unless the editor says otherwise).

| Template | Slot keys it reads (besides `name`, `alt`, `label`) |
|---|---|
| cover | `kicker`, `numeral` ("01"), `title` [lines], `dek`; photograph form `placeholder` [lines]; figure form `figure`, `figure_words`, `source` |
| contents | `kicker`, `headline` [lines], `intro`, `list_head` [entries head, page head], `entries` [[name, page] or [name, page, section label]] |
| summary | `kicker`, `headline`, `intro`, `parts` [[head, text] x 3], `evidence` [label, grade line], `chart_label`, `figures` [[figure, words] x 4] (the chart's own words where the data lead's spec prints them), `source` |
| opener | `kicker`, `title` [lines], `dek`, `pillar` (explain, track, connect or act) |
| narrative | `kicker`, `headline`, `quote`, `attribution`, `placeholder` [lines] (photograph form), `columns` [text, [head, text], [head, text]] |
| system-map | `kicker`, `evidence` [label, grade], `headline`, `reading_guide`, `chart_label`, `source` (the drawing's words are the chart's spec's) |
| evidence | `kicker`, `evidence`, `headline`, `measure`, `reading_guide`, `chart_label`, `notes`, `source`, `table` {`head`: [...], `rows`: [[...]], `total`: [...]} |
| comparison | `kicker`, `headline`, `intro`, `chart_label`, `cards` [[name, count, note] x 2], `source`, `subhead`, `paragraph` |
| case-study | `kicker`, `headline`, `intro`, `evidence`, `chart_title`, `measure`, `chart_label`, `table`, `notes` |
| action | `kicker`, `headline`, `moves` [[head, text] x 4], `card` {`date`: [lines], `place`} |
| sources | `kicker`, `headline`, `table_head` [record head, source head], `records` [[record, source]], `method` [head, text], `invented` [head, text], `colophon` [lines] |
| back-cover | `tagline` [lines] (locked, H01), `promise` (locked), `pillars` [4] |
| the margin rail, on any page that has one | `rail` [[kind, head, text]], kind `definition`, `see` (a cross-reference to a page) or `note` |
| any new template | its slot names from the twenty-page specs, lower case with underscores, in the same value forms |

`reader` keys (AL15a's contract and the editor's section 6.1): `previous`, `next`, `first`, `last` (the two reason lines), `size_legend`, `fit`, `full`, `status_one` ("Page {n} of {total}: {name}"), `status_two` ("Pages {a} and {b} of {total}: {name_a}, and {name_b}"), `frame_one`, `frame_two` (the full-size frame's name), `hint` (Rule 18.11's line), `words_one`, `words_two` (the disclosure's summary), `true_size` ("Open page {n} at true size"), `file` (the file type and size line, "{type}, {size}"). Braces are filled by the reader's script; every other word is the editor's.

Until a word lands, the renderer prints a stand-in `⟦A44.pages.3.headline⟧` (its key) and lists it under "Composed" in the plate's facts; a plate with a stand-in is provisional and the guide build warns (contract C4's `provisional_words`).

### R15-C3. The plate and its placement

- `plates/a44.json`, written by the kit: one view a page, keys `p01` to `p20` (each a C4 page frame at 816 by 1056 px, the trim, named by the page's alt, its markup `inert` and `aria-hidden`), and part views for rule plates, keys `p03-<part>` (a page's part drawn from its part alone, V33), named by the design director in the twenty-page specs. The report's style goes once in `plates/report-page.css`; the identity masters and repeated drawings by `<use>` of one symbol (lib.symbolize).
- The reader: the plate also carries `reader`, the reader's own markup (controls, status line, words disclosures, true-size lines), with the page frames placed inside it by the hook. The generator places it with one placeholder, `<div data-oa-app="A44" data-oa-app-mode="reader"></div>` (a new attribute I add to `tools/app_plates.py`; Engineer P and the main session told before the edit). Chapter 18's specimen is untouched: the reader's new behaviour (spreads, the size group, the disclosure) runs only inside `[data-oa-reader][data-oa-reader-spreads]`.
- Each page's words block (the text equivalent, AL15a-1) is written by the kit from the same words in reading order, with headings one level under the reader's heading, tables as tables and the label beside its item.

### R15-C4. The exports (to `work/build/exports/phase-4/`, each with its manifest entry)

- Proof PNGs, one a page: `20261205_Research-Brief-01-Page-NN-Proof-1632x2112.png`, the trim at 96 px to the inch drawn at device scale 2.
- Reading PDF: `20261205_Research-Brief-01-Reading.pdf`, 20 single Letter pages at trim (612 by 792 pt), tagged, through Engineer P's `pdf_tags.py` step, checked by veraPDF `--flavour ua1`.
- Press PDF: `20261205_Research-Brief-01-Press-PDFX4.pdf`, 20 pages of 630 by 810 pt with TrimBox 9 9 621 801 and BleedBox the media, through Engineer P's press tool. The bleed is drawn: every ground and every mark meant to bleed runs 9 pt past the trim on the page the press tool reads.
- `check-dimensions.py` and `tools/export_checks.py` read all of them.

## Done

## Requests

Asked 01:51 UTC, from the scratch build of pages 1 to 9, 10, 11, 14 and 20 on hand-over 3 as rewritten at 01:55 UTC (each measured by the build; the line check reads the rendered lines):

- **Design director, page 1's acts.** Hand-over 3 sets each act's numeral "in the label style, 9 pt"; Rule 06.2's floor is 10 pt and the build faults any word under it, so the numeral sets at 10 pt. Please confirm or change the row.
- **Design director and editor, page 3.** The editor's `figures` carry words for each figure ("hours in a weekday when the service is open and the household is free, page 7"); hand-over 3's finding columns have no slot for them (figure, head, text, act and pages). Either a slot, or the words leave the module. The figures 0 and 3 are in the data file (day_week and meeting); the build now checks a findings figure against every part.
- **Editor and design director, pages 6 and 7.** Every rail entry on both pages anchors to `notes`, and hand-over 3 draws no notes on either page (R09.13's notes were to be recast as rail entries). Page 6's notes (271 characters) and page 7's (165) print nowhere. Please give the notes a slot, or anchor the entries to a slot the page draws (`measure_line`, `chart_title`). Page 6's rail (the table, then three entries from 610.5) ends at 706.75, past 693: hand-over 3 says two definitions; the module holds three entries.
- **Editor and design director, page 9.** The module's page 9 now holds `labels_intro`, `labels`, `red_note` and `rail`, and no `parts`; hand-over 3's T14 reads eight specimen `parts` (each `name` and `explain`), `labels_head`, `labels` and `invented_pointer`. The renderer draws the specimen from page 11's own words and stands in for the rest until the keys agree.
- **Editor, widows the line check finds** (DD15a-1.7.2; the build lists them while the content file carries `"craft": "warn"`): page 3's intro ends on "can use it."; page 5's third part ends on "we check."; page 7's measure line ends on "T. is free."; page 2's entry "How to read the evidence" takes two lines in its 120 pt name column, as does "The decision, date by date" (hand-over 3 fits 26 characters at about 150 pt; the name column is 120 pt beside its page number).
- **Engineer P, the press preflight (01:51 UTC).** On thirteen pages: "7 runs of black-plate type never reach K100 on the plates", the first on page 3 at x 57, y 553.5 (the evidence line on 247.5 pt from the trim's top), size 13.99, black_max 92.2. The evidence chip is a Charcoal fill with Newsprint words knocked out, then the Illustrative data chip in Charcoal type on Newsprint. Source PDF in my scratch, `out/a44/press-src.pdf`.

- **Main session, the reader's code (brief 4.3.5; asked 01:38 UTC).** Chapter 18's Rule 18.21 is a code plate: `guide_build.py` prints `c-18-report-reader.js` and `.css` whole in its Script and CSS panels (`code_plate()`, CODE_LANGS) and runs the script over every `[data-oa-reader]` on the page. Extending those two files behind the opt-in (`data-oa-reader-spreads`) leaves chapter 18's live demos drawing and behaving exactly as before, but its Script and CSS panels would print the added branch, which moves text in an approved chapter. Two routes: (a) extend the two files as the brief says and accept the longer panels in chapter 18; (b) a code set of chapter 24's own, `c-24-report-reader.js` and `.css` (new files beside chapter 18's, chapter 18's untouched), shown or loaded by chapter 24 (`guide_build.py` places a set's script only where a rule shows it, line 1520). I recommend (b): chapter 18 stays byte for byte, and the twenty-page reader's code sits with the chapter that uses it. I build the code in my scratch and test it on a page of A44's frames meanwhile; tell me which files to write.

- **Engineer P, `tools/press_pdf.py` (01:37 UTC).** On A44's first four pages the preflight faults "4 runs of black-plate type do not read as K100 over the ground on the plates", the first at page 1, x 391.44, y 619.5, 59 pt (the end of the cover title's first line, "decision"), black_max 0.0, cyan 13.7; the report counts 2,698 type runs, 0 four-color type runs. The four runs may be sampled just past a line's last glyph. Source and work files: `/tmp/claude-0/s/581598346887/scratchpad/c15/engineer-r/out/a44/press-src.pdf` and `press-work/`. Until it is settled the content file carries `"press": "warn"` (the preflight's faults are reported, not fatal); the final build drops it.

- **Engineer P, `tools/pdf_tags.py` (the reading PDF's last step, brief 4.4.2).** The report's reading PDF comes from Chromium (`page.pdf({tagged: true, outline: true})`) and then `pdf_tags.py FILE TITLE 816 1056 --write [--actual ...]`. veraPDF `--flavour ua1` on page 3 alone (01:27 UTC) fails four rules: 5-1 (no PDF/UA identification in the XMP), 7.1-3 (25 content runs neither tagged nor artifact: the running foot, the folio, the hairlines, the lockmark, the rules over the figures), 7.2-20 (an LI holding NonStruct, Chromium's list form) and 7.4.2-1 (the first heading is H2 on a one-page file; the whole report opens on the cover's H1). I propose: the HTML marks every decoration and the running foot and folio `aria-hidden="true"` (as now), and your `--write` step wraps each run of content outside any marked content in `/Artifact` (pagination for the foot and folio text, layout for paths), adds `pdfuaid:part 1` to the XMP, gives each `/Link` its `/Contents`, and turns an LI's NonStruct into LBody. Please say under your "Contracts" the flags to pass; I pass them from `report-page.mjs` as soon as they land.
- **Engineer P, the press tool.** What I hand it: a Chromium PDF in RGB, one 630 by 810 pt page a report page, the trim drawn 9 pt in from each edge and every ground run to the media edge (the bleed drawn). Please say under "Contracts" the command, its input and what it writes, so `report-page.mjs` calls it in the build.
- **Design director, Rule 05.1 on light report pages (measured 01:34 UTC on the proofs).** Newsprint covers 93.1 percent of page 3, 94.3 of page 10 and 92.5 of page 11, over Rule 05.1's 85 for a light view; the cover measures 79.4 (Charcoal 19.6, from the crop of B). A page of running text on Newsprint stands above 85 unless a flood or a large figure takes ground. DR-310 lets screens of running text hold more Newsprint on a long web page; please rule whether a report page is judged as one view (then the raised templates need more ink, or a ruling) or as DR-310's running text. The build reports each page's shares and, at `"craft": "warn"`, lists the pages outside 60 to 85 without failing them.
- **Editor, R03.4 (page 3's intro).** It sets in four lines at 14 pt across ten columns and ends on "can use it." alone, 11 characters (DD15a-1.7.3: two words and 12 characters). Please recast so the last line holds 12 characters or more, or the intro takes three lines.
- **Design director, `phase4_ch24_build.py` (`--page-words A44`).** Done by 01:29 UTC as asked (series, locked, pages, reader, order, report, pacing_alt); the renderer reads the running order from `order` and each page's words by its slug. 

## Not fixed

| Code | Source | Where | What is wrong | Suggested fix | Why not made | Status |
|---|---|---|---|---|---|---|

## Tested

- **Baselines** (each build, every page): every text block's first baseline measured in Chromium against the template's position; on the twelve pages built at 01:48 UTC all within 0.1 pt but page 7, which drew the wrong template while the running order changed.
- **Exports, 01:30 UTC** (page 3, the checkpoint): `check-dimensions.py` 188 of 188 exports pass; `tools/export_checks.py` on page 3's proof: 24 word runs, lowest contrast 13.29 to 1, 0 working reds, Newsprint 93.1 percent.
- **Approved exports untouched, 01:30 and 01:34 UTC**: the manifest's entries for every application but A03 and A44 identical before and after each A44 build (186 entries, compared by script).
- **Reading PDF, 01:48 UTC** (scratch, twelve pages): veraPDF 1.x `--flavour ua1` compliant after Engineer P's `--ua` step; before it (01:27 UTC, page 3 alone) four rules failed (5-1, 7.1-3, 7.2-20, 7.4.2-1), each now fixed (P's step, the figure row's list roles dropped, the cover's H1 first).
- **Press PDF, 01:48 UTC** (scratch): Engineer P's preflight, 0 faults; fonts CID TrueType (Inter Regular, Bold, SemiBold; Inter Tight ExtraBold), no Type 3.
- **The reader, 01:47 UTC** (scratch harness `reader/harness.html`, Playwright Chromium, reduced motion on): at 1440 and 1024 px the view pairs pages by number with the recto alone at the right; at 390 and 360 px one page at Fit width (348 and 318 px wide); Enter on Next walks to the end and stays focused there with `aria-disabled="true"` and "This is the last page."; Space on Previous turns back; Full size sets each page at 816 px, the view takes `tabindex="0"`, `role="group"` and the name "Page 3 at full size"; the words disclosure stays open across a turn and its summary renames; the true-size line shows under 48em only, with "(PNG, 344 KB)"; crossing from 1024 to 700 px and back keeps page 11 in view with focus on Next; the document never scrolls sideways at any width. Buttons 44 px tall at 1440, 1024 and 390 px; 60 px at 360 px, where "Previous page" wraps.

## Not tested
