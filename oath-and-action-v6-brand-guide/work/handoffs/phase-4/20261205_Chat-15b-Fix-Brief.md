# Chat 15b fix brief: chapters 24 and 25

Written December 5, 2026 by the main session. Phase 4 is active. Dustin approved this chat's plan (DR-409 to DR-413): six readers review chapters 24 and 25 under `work/handoffs/phase-4/20261205_Chat-15b-Review-Brief.md`, and four owners fix what they find, starting now on the items already known. Each reader's report reaches you as an addendum in section 6, by code and owner. Every path is relative to the project folder `oath-and-action-v6-brand-guide/`. Write your calls as `- D4-xxx | decision | reason`; the clerk numbers them.

## 1. Read first, every owner

1. Your role file in `.claude/agents/` (Engineers R and P read `oa-engineer.md`), `CLAUDE.md`, and chapter 02's writing rules, `work/handoffs/phase-2/20261106_Voice-Writing-Rules.md`.
2. The review brief's sections 1, 3 and 8 (`20261205_Chat-15b-Review-Brief.md`): what is under review, what is settled, who owns which file.
3. The decision log from "## Chat 15, December 5, 2026 (Phase 4)" to the end of `work/ledger/20261020_Decision-Log.md` (line 9177 on); never read the whole log.
4. Your own chat 15 predecessor's notes: `work/handoffs/phase-4/20261205_Chat-15-<Role>-Notes.md` (Design-Director, Editor, Engineer-R, Engineer-P), its "Contracts", "Done" and "Not fixed". They tell you how the files work. The register's chat 15 section (`work/ledger/20261116_Deferred-Fixes-Register.md`, "## Chat 15") lists what stayed open.
5. Your section below, section 5 and section 6.

## 2. Settled

Everything in the review brief's section 3. Chapters 01 to 23 and 26, the approved charts S01 to S98 and locked identity do not move: a diff that touches any of them is a fault to stop on and report. Every change goes through its generator, words module, renderer, spec or tool, never into an output file.

## 3. Owners

| File | Owner |
|---|---|
| `work/build/scripts/phase-4/phase4_ch24_build.py`, `phase4_ch25_build.py` (outside their words), their outputs (`chapters/24-reports.json`, `25-print.json`, `specimens/s-24-*`, `s-25-*`, the two manifests); `20261205_Chapter-24-Twenty-Page-Specs.md`, `20261201_Chapter-24-25-Specs.md` (corrections in place, each marked "(chat 15b)") | Design director |
| `work/build/scripts/phase-4/phase4_ch24_words.py`, `phase4_ch25_words.py` (every word a reader meets) | Editor |
| `work/build/app-kit/renderers/report-page.mjs`, `plates/report-page.css`, `specs/a03-*`, `specs/a44-*`, `plates/a44.json`, `plates/a03.json`, `work/build/guide/code/c-24-report-reader.*`; the kit's shared `oa-app.mjs`, `lib.mjs`, `check-dimensions.py`, `tools/export_checks.py`, `tools/app_plates.py`, the exports manifest | Engineer R (tell Engineer P and the main session before a shared-file edit) |
| `work/build/app-kit/renderers/print-piece.mjs`, `slide-deck.mjs`, `print-parts.mjs`, `plates/print-piece.css`, `slide-deck.css`, `specs/a45-*` to `a49-*`, `plates/a45.json` to `a49.json`, `tools/press_pdf.py`, `print_fonts.py`, `pdf_tags.py`, `work/build/app-kit/color/`; the chart kit's code and specs S99 to S110 through `work/build/scripts/phase-4/ch24_25_chart_specs.py` | Engineer P |
| `guide_build.py`, `guide_check.js`, the shell, `guide_charts.py`, the ledgers | Main session |

One writer per file. A need in another owner's file goes in your notes under "Requests" (file, key, what to do); the main session relays. Hand-over lines read "<file>: done, <owner>'s now, HH:MM UTC".

## 4. The items known now

### 4.1 Editor
1. **DR-409 in Rule 24.4.** Rule 24.4 (`R['24.4']`) gains the print reading of Rule 05.1 that Dustin approved by name: the cover meets the three limits on its own; each part's dark opener is that part's one dark panel; spreads are measured and reported; the twenty pages together hold Newsprint at 60 to 85 percent. One sentence in the rule and one specification row (for example "Color in print"), in chapter 02's register; chapter 05 keeps its words. Quote the measured figures only if Engineer R's build prints them (73.9 percent across the twenty pages on the build of record).
2. **15-CD-1, page 3.** The first finding's head "Open while Maria T. is free" breaks before "free", alone on its line. Recast it to one line or break it by sense, inside the slot's fitted length.
3. **15-MS-1, slide 2's foot.** It reads "Oath & Action · 02 Who it leaves out" with no position, where slide 3's reads "02 Who it leaves out · 5 of 12". Give slide 2 the same form (`phase4_ch25_words.py`), then tell Engineer P.
4. **ED15-3, the alts.** Read each page's and piece's alt against its proof in `work/build/exports/phase-4/` and fix any sentence the build made untrue. The words reader may send more.

### 4.2 Engineer R
1. **DR-409 in the build.** In `report-page.mjs` and A44's and A03's content files: drop `"shares": "report"`; fail the build if page 1 (the cover) leaves any of the three limits (Newsprint 60 to 85, one dark panel, red within 5), if a part holds more than one dark page, if any page passes 5 percent red, or if the twenty pages together leave Newsprint 60 to 85; print every page's and every spread's shares and the booklet's, as facts, never as faults. A03 (page 3 drawn alone) is a page of running text: measured and reported. Write the contract under "Contracts" so the editor can name what the build prints.
2. **DD15-8 with the design director:** the renderer places a soft hyphen only where the editor's `HYPHENATION` list allows, read from `--page-words A44`; confirm the key it reads once the design director's generator prints it, and that pages 1 to 20 then break as the list allows (and never two hyphenated lines in a row).

### 4.3 Engineer P
1. **Pin the print tools' build stamps (D4-1170).** fontTools' `head.modified` and any `created` stamp in `print_fonts.py`; Ghostscript's subset tags and the PDF's dates and IDs in `press_pdf.py`; the `.pptx`'s zip entry times and core properties in `slide-deck.mjs` or its Python step; the reading PDFs' dates. Set each from one fixed value (the content file's date, or `SOURCE_DATE_EPOCH`), so a rebuild with the same text, fonts and pixels writes the same bytes. Prove it with two builds of A43 and A45 to A49 into your scratch (`--out` and `--exports`), byte for byte. A43's PDF is approved chapter 23's (CR-11 changed it, DR-390): its bytes change once more to the pinned stamps, then hold; say so and prove its pages draw the same (pdftoppm at 96 and 288 dpi, pdftotext's words).
2. **15-MS-2, the poster's "Bring a question" block.** Hold for the craft reader's ruling (your predecessor measured the label on "Meeting Room"'s baseline).
3. Then the readers' items for your files.

### 4.4 Design director
1. **DD15-8:** add `"hyphenation": HYPHENATION` to A44's entry in `phase4_ch24_build.py`'s `--page-words`, then tell Engineer R.
2. **DD15-7:** record in the twenty-page specs whether page 13's offset is declined, since S110 runs across the page on one axis.
3. Then the readers' items for your files, and the generators' runs after each kit change (section 5's run orders).

## 5. Shared rules

- **Hold builds into the repository until the readers finish.** Six readers are reading the exports and plates now. Build into your scratch (`oa-app.mjs build <IDs> --out <scratch>/out --exports <scratch>/exports --plates <scratch>/plates`: all three flags, since `--out` and `--exports` alone still write each passing plate into `work/build/app-kit/plates/`, as Engineer P found at 04:16 UTC; generators with their scratch options, or not at all) until the main session writes "Readers done" in section 6. After that, run each chapter's run order under the lock: the generator, `node work/build/app-kit/oa-app.mjs build <IDs>`, the generator again. Chapter 24: A44 and A03. Chapter 25: A45, A46, A47, A48, A49. Engineer R's chat 15 notes ("Final kit run") hold the exact order.
- **Scratch:** `/tmp/claude-0/s/674283239149/scratchpad/c15b/fix/<your-role>/`, by absolute path; set `TMPDIR` there.
- **Lock:** wrap every generator run, kit build, chart kit build and page build in `flock /tmp/claude-0/s/674283239149/scratchpad/c15b/build.lock <command>`.
- **Strict build:** `python3 -I work/build/scripts/phase-2/guide_build.py --strict --out <your scratch>/guide.html`: exit 0, 0 warnings, 0 stale plates. The page of record: 15,343,218 bytes, 466 rules, 888 specimens.
- **Browsers:** 4 cores, 15 GB. Run `bash /tmp/claude-0/s/674283239149/scratchpad/c15b/browsers.sh` on its own call, never chained into another command, and open one only on its words "OK to open one" (it always exits 0). One tab at a time. A kit build without `--no-png` opens a browser. Never run `guide_check.js`; the main session runs it.
- **Tools:** Ghostscript 10.02.1, veraPDF 1.30.4 (`/opt/verapdf/verapdf --flavour ua1`), `pdffonts`, `pdfinfo`, `pdftotext`, `pdftoppm`, python-pptx, pypdf, LibreOffice headless.
- **Words:** the editor's modules hold every word a reader meets. Anyone else who needs a word writes it under "Words for" and leaves a ⟦key⟧ stand-in, which the build fails on.
- **Times** only from `date -u` read in its own call. **Git:** never commit, push, stash or run `git checkout --`; the main session commits. Check `git status` for stray files you made. Python that reads downloaded files runs with `-I`. No installs without asking the main session.
- **Bytes:** report each changed plate's bytes as placed. Nothing is cut to meet a figure (DR-271).
- **Notes:** `work/handoffs/phase-4/20261205_Chat-15b-<Role>-Notes.md` (Design-Director, Editor, Engineer-R, Engineer-P), with "Where I am", "Routine calls", "Contracts" or "Words for" where you have them, "Done" (each item with what changed), "Requests", "Not fixed" (rows `| Code | Source | Where | What is wrong | Suggested fix | Why not made | Status |`), "Tested" and "Not tested". Every item assigned to you ends in "Done" or "Not fixed". Never describe a check you did not run. Write the notes early; the container can restart, and the notes are what survives.
- **Hand back** a summary of no more than 15 lines when your items are done, then wait: the readers' addenda resume you.

## 6. Addenda

The main session appends each reader's items here by code and owner, with its rulings. Read this section again whenever the main session tells you it grew.

### 6.1 The words reader (CE, DF, RP), 04:12 UTC

Report: `work/handoffs/phase-4/20261205_Chat-15b-Review-Words-Readers.md` (3 of 5; 4 Must fix, 18 Should fix). Read each item there; the report's proposed words are a start, and the editor owns the final words.

- **Editor:** CE-1 (a defining phrase at each print term's first use, in the guide's appositive form; one definition a term, at its first use across chapters 24 and 25), CE-2 with ED15-3 (the five alts, then pages 2, 5, 16 and 17's), CE-3 (page 3's heads broken by sense; this is 15-CD-1), DF-1 (Rule 25.6's one-line title; ask the design director for the area "divided by 2.8" names), CE-5, CE-6, CE-7, CE-8, CE-10, CE-11, CE-12 (check the Louisiana note's scope against the act's text; the evidence reader may confirm), CE-13, CE-14, CE-15, DF-2 (remove the decision and ruling codes chapters 24 and 25 print; approved chapters print none), DF-3 (one name for one thing: "brief" for Research brief 01 and its series, "report" only for the chapter's subject in general; say which and hold it), DF-4 (Rule 25.5's File row says what the deck does: fonts named, not embedded, until Phase 5 embeds them, EP15-4), DF-5. RP-1 waits for the evidence reader's ruling.
- **CE-4, page 9's Illustration label (main session's ruling):** the band glosses all four labels, Illustration with them; the editor writes its gloss to the band's fitted length, Engineer R draws four where the renderer draws "the three other labels", and the design director records the change in the twenty-page specs.
- **CE-9, "a table beside each chart" (main session's ruling):** page 7's table and reading guide are already written in `_PAGES['day']`. Engineer R with the design director draws them if they fit page 7's slots on the grid; if they do not, say so in your notes and the editor changes the claim. Wherever a chart prints its values on the marks (page 13's timeline, the explainer's back), the editor's words for page 18's Method, Rule 24.9's anatomy and Rule 25.3 say where the values print ("on the bars, or in a table beside the chart").
- **CE-16, the reading PDF's lowercased "record":** Engineer R finds where the ActualText or the text run lowercases it (the cover's kicker, page 18's table head) and fixes it in the report's reading step; Engineer P only if `pdf_tags.py` writes it.

### 6.2 The evidence and balance reader (ST, NB), 04:14 UTC

Report: `work/handoffs/phase-4/20261205_Chat-15b-Review-Evidence-Balance.md` (3 of 5; 4 Must fix, 13 Should fix). The brief's figures and weekdays agree with its data file, and the EAC counts rebuild exactly from the commission's file. SO-21 (S107) is signed; SO-20 (S106) waits on ST-1 and ST-2. The evidence reader signs every changed chart word when you are done; tell the main session.

- **Editor:** ST-1's words (`louisiana_note` and S106's source line in `phase4_ch25_words.py`: Act 7 of 2026 moved the House races to the open primary; the counts do not change), NB-1 (Massachusetts's rule as a supporter would accept it, with M.G.L. c. 53, § 38's 20-day step; block 02's head and words, slide 2's title, its notes, the deck line, Rule 25.3's sentence, the alts), NB-2 (slide 3's section name for what it shows, such as "03 Who votes", its foot, and the scope line opening its speaker notes; S04 does not change), ST-3, ST-4, ST-5 (with Engineer P: one label at the ask card's head), ST-6 (add nothing that ties the invented calendar to the real one; if the hearing's dates cannot avoid it inside DR-357 and DR-358, record the limit in your notes for board 3), ST-7 (the speaker notes name the atlas's source as the reader words it), ST-8, ST-9 (the same as DF-1), ST-10 (the same as CE-2's P05), ST-11 (source lines with their period, one name for one record), ST-12's words (with the design director's column), NB-3, NB-4 (the same as CE-13). **RP-1 closes into NB-1 and NB-2:** the evidence reader's words are the ruling.
- **Engineer P:** ST-1 in S106's spec through `ch24_25_chart_specs.py` and the qualification in `work/build/data/eac-primary-types-2026-counts.meta.json`, once the editor's words land; ST-2 (S106's definitions as one band across both columns, then the Louisiana note, then the source line as one block; with the design director for the fit); ST-5's label on the card; ST-13 (`ch24_25_chart_data_check.py` expects the table's real row); then A45 and A47 rebuilt.
- **Design director with Engineer R:** ST-12 (page 18's sources table takes a third column, "Read", with an invented date on each row under the page's label; the template in the twenty-page specs, then the renderer).
- **Held for Dustin, by name (the main session asks at the fix pass's checkpoint):** the reader's "For Dustin" items 1 (one line on the November 3, 2026 vote on Question 3 in the explainer's block 01) and 2 (Rule 01.9's count in chapter 25, read as DR-387 reads a step). The editor may draft the Question 3 line in its notes; nothing is placed until Dustin answers.

### 6.3 The craft and brand reader (CR, BR), 04:15 UTC

Report: `work/handoffs/phase-4/20261205_Chat-15b-Review-Craft-Brand.md` (3 of 5; 6 Must fix, 17 Should fix). Read each item there for its place and fix.

- **Design director:** CR-M1 (Rule 24.12's failure drawing prints "⟦R.24.12.fail_tagline⟧": take a string as well as a list, and make both generators fail on any "⟦" in their output), CR-M4 (draw the sign scale's distance table beside the poster in `s-25-7-correct`: each style's size in points, cap height in inches and reading distance under ADA 703.5.5's benchmark; board 3 needs it for 15a-DD-1), CR-M5 (the booklet drawings in `s-24-3-correct`, `s-24-4-failure` and `s-24-7-failure` keep their dark pages and numbers on the Charcoal stage: each on its own Newsprint card, as `s-24-4-correct` is), CR-M6 (`s-25-6-failure`'s "Party A" and "Party B" whole, its frame the plate's width), CR-S2, CR-S3 (with Engineer R), CR-S9 (the same as DD15-8; the editor's chapter 25 list reaches Engineer P's renderer too), CR-S10 (with the editor), CR-S11, CR-S13.
- **Editor:** CR-M2's words (page 5's first head in its photograph form on one line), CR-S1 (with Engineer R), CR-S8 (the same as 15-MS-1, with its doubled numeral), CR-S10 ("at true size" only where a frame is at true size), BR-S1's words (the pillar line keeps its arrows).
- **Engineer R:** CR-M2 (the renderer moves the columns down a unit when a head takes two lines, or faults any head over text), CR-M3 (`s-24-13-correct`'s crop down to page 18's second record with one unit of room), CR-S1, CR-S3, CR-S4, CR-S16, BR-S1 (`rp-sep`).
- **Engineer P:** CR-S5, CR-S6 (the same as ST-2), CR-S7 (15-MS-2: the craft reader rules the "Bring a question" block onto a shared column; take its fix), CR-S12 ("1 pages" in `preflight_summary.py`), CR-S14, CR-S15 (S109's free-hour marks; the accessibility reader rules on contrast, then the evidence reader signs), BR-S1 (the poster's pillar line).
- **Main session:** the strict build fails on any "⟦" left in the page (`guide_build.py`).
- **Held for Dustin, by name:** the reader's "For Dustin" item 1 (Rule 05.1 on chapter 25's single-sheet pieces, read as DR-409 reads text pages). Items 2 (the poster's photograph placeholder, and a second form with no photograph) and 3 (15a-DD-1's sign headlines) go to board 3 in chat 15c; draw nothing for them now.

### 6.4 The creative director's scores (CD), 04:20 UTC

Report: `work/handoffs/phase-4/20261205_Chat-15b-CD-Review.md` and `-CD-Scores.json` (24 of 32 items pass; 9 Musts, 12 Shoulds, each with its owner in the JSON). Verdict: far beyond V5, at top-studio level once the Musts land. Items that repeat an earlier code are fixed once, under every code.

- **Repeats:** CD-M1 = CR-M2 (and the overlap check runs on plate views too, Engineer R); CD-M2 = 15-CD-1 and CE-3 (and the three bodies on one baseline under the deepest head, Engineer R, with CR-S1); CD-M4 = ST-2 and CR-S6; CD-M6 = CR-M3; CD-M8 = CR-M6 (and Rule 25.7's date set on one line beside the correct setting, the design director); CD-M9 with CR-S10 (the editor); CD-S2 = CE-4; CD-S3 = CE-8; CD-S6 with ST-3; CD-S7 = 15-MS-1; CD-S12 = CR-S12.
- **CD-M3, page 7's free hours (main session's ruling, closing CR-S15 too):** the words carry it. Each span takes a label on the drawing ("9 a.m. to 5 p.m.", "7 to 9 p.m."), the editor's words through S109's spec by Engineer P; the fill stays as the chart system sets it. The evidence reader signs the changed words, the accessibility reader reads the contrast.
- **CD-S8 with CR-S7, the poster's "Bring a question" block (15-MS-2, main session's ruling):** the creative director's form: the block starts at the third agenda column's edge and wraps to two lines (Engineer P).
- **Design director:** CD-M5 (Rule 24.6's failure sets its vague summary in words, the editor's words), CD-M7 (Rule 24.12 prints hand-over 5.1's lengths table, 4, 8, 16, 20 and 24 pages, and the seventeen templates by name with what each holds, the editor's words; this is what lets a producer make Research brief 02 from the guide), CD-S9 (Rule 24.5's right frame draws the whole cover; Rule 24.9's crop of page 11 takes the bars and the source, with Engineer R), CD-S10 (chapter 25's opener as the family of pieces on one stage at one scale, each named with its size; with Engineer P; report its bytes before placing it, and keep it near 20,000), CD-S5 with Engineer R.
- **Engineer R:** CD-S1 (the cover's part numerals in tabular figures), CD-S5 (page 12's cards drop their own titles), CD-S11 (the reader centers a lone page in the spread frame at wide widths; under 48em the strip wraps to rows of three as hand-over 5.3 sets and marks the current view).
- **Engineer P:** CD-S4 (S110's numbers on its dots, through `ch24_25_chart_specs.py`; the evidence reader signs).
- **Editor:** the words CD-M5, CD-M7 and CD-M3 need, CD-S6's sentence.

### 6.5 The accessibility reader (AX), 04:21 UTC

Report: `work/handoffs/phase-4/20261205_Chat-15b-Review-Accessibility.md` (3 of 5; 3 Must fix, 10 Should fix). The reader passes its keyboard walk; all six reading PDFs pass veraPDF; 15a-AL-6 closes (printed text at 4.91 to 1 or above); 15a-AL-7 is measured for board 3.

- **AX-1** = CR-M1 (the design director).
- **AX-2, the reader's words block (main session's ruling, D4-1184):** the main session has opened `s-24-opener` to headings in `guide_build.py` and `guide_check.js` at levels 3 to 5, as board 3's reply 8 opened `s-14-selection-guide`. **Engineer R:** the block's head ("Research brief 01, page by page") becomes an h3, each page's head an h4, its subheads h5; lists as `ul`/`li` (page 16's "What to bring" among them); page 5's quote a `blockquote` with its speaker; rail notes as `div`, never `aside`.
- **AX-3:** Engineer R runs the kit's `alt_misses()` on each chapter 24 plate view and appends the missing runs as `kit-frame.mjs` does (with "Illustrative" where the crop shows the chip); the editor writes each failure drawing's words into its failure alt, with "Illustrative" beside the invented street, date and bill. **AX-10, AX-11** (the editor) go with it.
- **AX-4** closes with CD-M3's ruling (each free-hour span labeled in words, so the fill is not the only carrier). **AX-5** (page 8's "02" at 2.89 to 1): the design director rules it decorative, marked as an artifact in the reading PDF and hidden from the words block since the part's name prints in words, or raises it to 3 to 1; Engineer R applies. **AX-6** (Engineer P, `pdf_tags.py`'s bookmarks keep a space at line breaks). **AX-7, AX-8, AX-9** (Engineer R; the editor's words for AX-8's page 5 heading; AX-9 with BR-S1). **AX-12** (the design director with Engineer P; the editor for Rule 25.7's words). **AX-13** (the editor with the design director, with CD-M8's date on one line).
- **Register, not this pass:** the kit's `alt_misses()` counts a run carried when its words appear anywhere in the alt; changing it would rewrite approved chapters' alts, so chapters 24 and 25 fix their words now and the kit rule waits for the next kit change. The shell's left rail and rule heads under 200 percent text-only zoom go to the register for the main session's shell.

### 6.6 The production reader (PR), 04:25 UTC

Report: `work/handoffs/phase-4/20261205_Chat-15b-Review-Production.md`, producer log `chat-15b-production-test/20261205_Producer-Log.md` (2 of 5; 4 Must fix, 5 Should fix). The files are sound: six reading PDFs pass veraPDF ua1, the press PDFs carry no Type 3, 0.125 in bleed, the GRACoL intent and Charcoal on the black plate, and both run orders rebuild every PNG and plate byte for byte.

- **PR-1 first, before any other chapter 25 build (Engineer P; the check, Engineer R):** chapter 25's print-piece style reaches approved chapter 21 and turns its 52 effect-size marks into 816 by 1,056 px Newsprint boxes on the page of record. Give the print piece a root class no other renderer uses, rebuild A45, A46, A48 and A49, and prove chapter 21's 52 marks at 88 by 22 px again. Engineer R adds the check to `tools/app_plates.py`: a type's style may not name a class another type's plate carries; it fails the build. Tell the main session when both land; it proves chapter 21 against version 19's kept page.
- **PR-2** (Engineer P): the `.pptx`'s core and app properties (author and last editor "Oath & Action", created and modified at the export date's midnight UTC, revision 1, 16:9, three slides, three notes, `sldSz` custom), read back by `report()`; with D4-1170's pinning. **PR-5** sharpens D4-1170 with the exact routes; prove both run orders twice under two fresh `TMPDIR`s, every export byte for byte.
- **PR-3, the production test (main session's ruling):** the kit must let a producer make Research brief 02 from the guide. **Engineer R first:** `report-page.mjs` reads a producer's own `words`, `data` (a dataset with its sidecar), chart ids and series from a content file with an id from A90 to A99, keeps the generator route for A44, checks figures against that file's own data, and names a part in the foot only where the brief has parts; the README gains a "A report" section and recipes. **Engineer P second, if the room allows:** the same for `print-piece.mjs` and `slide-deck.mjs`; anything not finished goes to your "Not fixed" for chat 15c. The production reader reruns the four-page brief once Engineer R reports.
- **PR-4** = CD-M7 (the design director, the editor). **PR-6** (Engineer R for A44, Engineer P for A45 to A49; with AX-6). **PR-7** (Engineer P's preflight reads the largest total ink with overprint and its page; Engineer R's page 2 map line knocks out over Prussian or stops at the thumbnail's edge). **PR-8** = CR-S12. **PR-9** (Engineers R and P: drop the three measuring attributes from each view's markup when the plate is written, after the checks; report the bytes saved).

### 6.7 Readers done, 04:25 UTC

All six reports are in. From now on, build into the repository under the lock, each chapter by its run order (the generator, the kit, the generator again), and only your own files. Engineer P's PR-1 lands before any other chapter 25 build. Dustin's answers to Q15b-5 (a Question 3 line in the explainer), Q15b-6 (Rule 01.9 in chapter 25) and Q15b-7 (Rule 05.1 on chapter 25's single sheets) are still open: build nothing for them. When your items are done, write "Fix pass: done, HH:MM UTC" in your notes with what you rebuilt, and hand back.
