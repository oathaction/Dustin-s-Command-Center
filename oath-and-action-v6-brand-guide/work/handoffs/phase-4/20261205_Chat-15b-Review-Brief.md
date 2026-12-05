# Chat 15b brief: the review of chapters 24 and 25

Written December 5, 2026 by the main session. Phase 4 is active (Gate 3, G3-01 to G3-09). Handoff V42 sets this chat, and Dustin approved its plan on December 5 (DR-409 to DR-413): the review of chapters 24 and 25 with the six readings and a simulated reader panel, one fix pass, the rescore and DR-191's short second pass, the closing checks. The chapters page as version 20 and Phase 4 board 3 follow in chat 15c (DR-411). Every path is relative to the project folder `oath-and-action-v6-brand-guide/`. Write your calls as `- D4-xxx | decision | reason`; the clerk numbers them.

The six readings run as five readers and the creative director, six agents:

| Reader | Role file to read first | Report in `work/handoffs/phase-4/` | Codes |
|---|---|---|---|
| Evidence and balance | `.claude/agents/oa-research-lead.md` for source standards, `oa-dataviz-systems-lead.md` for chart rules | `20261205_Chat-15b-Review-Evidence-Balance.md` | ST, NB |
| Accessibility | `oa-ux-accessibility-lead.md` | `20261205_Chat-15b-Review-Accessibility.md` | AX |
| Words and readers (civic education, the drift read for words, the simulated reader panel) | `oa-editor.md` | `20261205_Chat-15b-Review-Words-Readers.md` | CE, DF, RP |
| Craft at twice size and brand | `oa-design-director.md` as a critic who has not seen this work, with `oa-creative-director.md`'s brand knowledge | `20261205_Chat-15b-Review-Craft-Brand.md` | CR, BR |
| Production (the engineer as reviewer, then a simulated producer) | `oa-engineer.md` | `20261205_Chat-15b-Review-Production.md`, files in `work/handoffs/phase-4/chat-15b-production-test/` | PR |
| Creative director: the scores | `oa-creative-director.md` | `20261205_Chat-15b-CD-Review.md` and `20261205_Chat-15b-CD-Scores.json` | item codes in section 5 |

Dustin pays for every run. Read what your lens needs, write plainly, and stop when your named places and lens are covered.

## 1. What you review

| Work | Where | Built by |
|---|---|---|
| Chapter 24, Reports: 13 rules (24.1 to 24.4, the page system and pacing; 24.5 to 24.8, the front and the openers; 24.9 to 24.13, the evidence, the ask, the close and production), an opener with the report reader and its pacing strip, 27 specimens | `work/build/guide/chapters/24-reports.json` (anchor `#reports`), specimens `s-24-*`, `manifest-reports.json`; generator `work/build/scripts/phase-4/phase4_ch24_build.py`, words `phase4_ch24_words.py` | Chat 15's design director and editor (C-254 to C-256) |
| Research brief 01, twenty pages (A44; A03 is its page 3) | `work/build/app-kit/specs/a44-research-brief-01.json`, `a03-report-page.json`, `renderers/report-page.mjs`, `plates/report-page.css`, `plates/a44.json`; exports `work/build/exports/phase-4/20261205_Research-Brief-01-*` (twenty proofs at 1,632 by 2,112 px, the reading PDF, the press PDF) | Chat 15's Engineer R |
| The report reader | `work/build/guide/code/c-24-report-reader.html`, `.css`, `.js` (chapter 24's own code set, Rule 24.3); chapter 18's `c-18-report-reader.*` is approved and untouched | Engineer R |
| Chapter 25, Print and presentation: 9 rules, an opener, 19 specimens | `25-print.json` (anchor `#print`), `s-25-*`, `manifest-print.json`; `phase4_ch25_build.py`, `phase4_ch25_words.py` | The design director and the editor (C-257) |
| The print pieces, A45 to A49 | `specs/a45-explainer.json` to `a49-table-tent.json`, `renderers/print-piece.mjs`, `slide-deck.mjs`, `print-parts.mjs`, `plates/print-piece.css`, `slide-deck.css`; exports `20261205_Explainer-*`, `Letterhead-*`, `Slides-*` (three PNGs, a PDF, a `.pptx`), `Poster-*`, `Table-Tent-*` | Chat 15's Engineer P |
| Print color and the PDF tools | `work/build/app-kit/color/` (the GRACoL 2013 uncoated profile, `print_inks.py`, the inks JSON, `preflight_summary.py`), `tools/press_pdf.py`, `print_fonts.py`, `pdf_tags.py` | Engineer P |
| Charts S99 to S110 | `work/build/chart-kit/specs/s99.json` to `s110.json`; data in `work/build/data/` (`illustrative-research-brief-01.csv`, `eac-primary-types-by-state.csv`, `eac-primary-types-2026-counts.csv`, `illustrative-explainer-h99011-actions.csv`, each with its `.meta.json`); written by `work/build/scripts/phase-4/ch24_25_chart_specs.py` | Chat 15's data lead |
| The specifications | `work/handoffs/phase-4/20261205_Chapter-24-Twenty-Page-Specs.md` (hand-overs 1 to 5) on `20261201_Chapter-24-25-Specs.md` (DD15a-1 to DD15a-5) | The design directors of chats 15a and 15 |

The owners' notes: `work/handoffs/phase-4/20261205_Chat-15-*-Notes.md` (design director, editor, Engineers R and P, data lead, creative director, clerk) and chat 15a's `20261201_Chat-15a-*-Notes.md`. Read the accessibility lead's AL15a rulings, the data lead's DV15a and DV15 rulings with its sign-offs SO-13 to SO-29, and the creative director's two looks before you judge a page. The brief's addenda (`20261205_Chat-15-Brief.md`, section 7) hold the main session's rulings: DD15-2 (frames are C4 pictures), ED15-1 and ED15-2, Musts 1 to 6.

## 2. Read first, every reader

1. `CLAUDE.md`; your role file; chapter 02's writing rules, `work/handoffs/phase-2/20261106_Voice-Writing-Rules.md`.
2. The decision log from "## Chat 15, December 5, 2026 (Phase 4)" to the end of `work/ledger/20261020_Decision-Log.md` (line 9177 on), chat 15b's section included. Never read the whole log; search it for older numbers (`^| DR-3[56]` for chat 15a's answers).
3. Master Brief sections 6, 18, 19 and 22, `brief/20261021_Oath-And-Action-V6-Master-Brief_V2.md`, and the Gate 3 report's section 9, `work/ledger/20261120_Gate-3-Report.md` (lines 204 to 303): its check table is what Phase 4 promised.
4. The deferred fixes register's sections for chats 15a and 15, `work/ledger/20261116_Deferred-Fixes-Register.md` (from "## Chat 15a"), so you do not report a known row as new; say where you confirm, sharpen or close one.
5. Your section below and section 6.

## 3. Settled and not to be changed

The Civic Line icons (DR-144) with the approved redraws; Reforms R-01 and R-02 like every other reform (DR-223); the atlas visual system (DR-36); the chart system (DR-52 to DR-61) and the chart kit (G3-02), new specs from S99 adding to it; the chart rules of DR-64 with DR-255's one exception; chapter 02's writing rules (DR-73 to DR-83); chapters 13, 14 and 15 as approved at Gate 3, chapters 16, 20 and 21 (DR-329) and chapters 22 and 23 (DR-371) as approved; every answer from DR-95 on, DR-353 to DR-360 and DR-400 to DR-413 included. Locked identity (Master Brief section 3) does not change. Nonpartisan means one standard of evidence for everyone, findings as the record shows them, even when they fall more on one side (DR-93); never manufacture balance. Research brief 01's worked example is invented and labeled as DR-360 sets (one Illustrative label a page at its kicker line, "Illustrative data" on each chart); the explainer keeps Massachusetts, open primaries and the invented bill H.99011 (DR-357); the meeting is Tuesday, November 10, 2026 (DR-358); the workshop sits at the invented Wrenfield Public Library (DR-359); print keeps the 16.5 pt baseline (DR-403).

**Rule 05.1 in print is settled (DR-409):** the cover meets the three limits on its own; each part's dark opener is that part's one dark panel; spreads are measured and reported; the twenty pages together hold Newsprint at 60 to 85 percent (73.9 measured). A text page at 92 percent Newsprint is not a fault. The fix pass writes this into Rule 24.4 and the build's check.

A finding that would change an approved chapter (01 to 23, 26) or an approved chart is reported with its fix and marked "for Dustin"; the fix pass does not make it.

## 4. The named places

Each reader checks the places in its lens and says in one line what it found, even when it found nothing.

1. **The register's rows for this review.** 15-CD-1 (page 3's head leaves "free" alone), 15-CD-3 (pages 3, 7, 9, 12, 13 and 15 and A46 unscored since their fixes), 15-MS-1 (slide 2's foot), 15-MS-2 (the poster's "Bring a question" baseline), DD15-7 (page 13's offset, declined or not), DD15-8 (the editor's hyphenation list never reaches the renderer), ED15-3 (each page's alt against its proof), EP15-4 (the `.pptx` names its fonts and draws the label chip as capitals), 15a-AL-6 (print contrast on the final values), 15a-AL-7 (the poster's and tent's letter proportion, stroke and spacing, ADA 703.5), 15a-DD-1 (information for board 3). Confirm each, sharpen its fix, or close it. (CD for 15-CD rows; CR for 15-MS, DD15 rows; CE for ED15-3; AX for the AL rows; PR for EP15-4.)
2. **Every figure and date, by the record.** The EAC's primary-type counts "as of December 1, 2026" (S106, S107, the explainer's two faces) rebuilt by your own script from the Election Assistance Commission's source and checked against `eac-primary-types-by-state.csv`; S04 on the data slide against its approved spec, and the slide's title "The age gap in reported voting grew." (D4-1158); every count in Research brief 01 against its one data file (DV15a-10), every page agreeing with every other; the calendar (weekdays of every date, the meeting on Tuesday, November 10, 2026, the hearing and deadline after December 1, 2026). (ST.)
3. **SO-20 and SO-21.** Sign S106 (the explainer's back) and S107 (its front) in chat 14b's form at 2x: the kit's check, the words that state or frame a figure, the labels, the reading guide, the source line and the Illustrative data label. (ST.)
4. **The Illustrative label** beside every invented person, quote, place, figure, bill and date, in DR-360's form, on every page, piece, alt, PDF text and speaker note; block 03 of the explainer's front under one label (D4-1159); real places, agencies and laws never stated inside an invented record as fact (Room A-1 was removed). (ST, CE.)
5. **Balance by the record.** The brief's clerk's stated reason for the March 2026 change, set as the invented record holds it (addendum 7.1, Should 13); the explainer's open-primaries pages read from the left and from the right; Rule 01.9's spread across chapters 24 and 25's examples. (NB; RP's left and right readers.)
6. **The report reader.** A keyboard walk at 1440 and 390 px: every control reached and named, the status line, `aria-disabled` at the ends, Fit width and Full size (Rule 18.11's frame), the words disclosure, spreads from 48em and single pages under it, no key handler, 44 px targets. (AX.)
7. **The reading files.** veraPDF `--flavour ua1` on all six reading PDFs (A44 to A49; `/opt/verapdf/verapdf`), the structure tree's reading order against the mirrored rail (AL15a-8: main text, then the rail, page by page), page 16's date read once (ActualText), the running foot and folio as artifacts, alts on every figure; the `.pptx`'s reading order and notes (python-pptx, or LibreOffice headless). (AX; PR runs `pdf_tags.py`.)
8. **The press files.** `pdffonts` (no Type 3), `pdfinfo -box` (TrimBox and BleedBox at 0.125 in), the output intent, CMYK only, Charcoal type on the black plate with overprint, images at 300 ppi at printed size; the preflight table in Rule 25.9 against what the files hold; the CMYK values Dustin sees on board 3 (DR-356) converted again from the profile. (PR.)
9. **The phone.** Every chapter 24 and 25 plate at 390 and 360 px: words a reader can read, C4 frames with complete alts and legend lines where a frame shrinks (DD15-2, DR-378), no sideways scroll. (AX, CR.)
10. **Locked identity and red.** The masthead L3 on the cover, the L6 strip on page 19, the L7 masthead on the explainer, the print lockup (DR-210), the crop of B, the back cover's locked lines quoted exactly, ampersand B's keyline in any hinge headline on Newsprint (DR-330), one lockmark a spread, one working red a view (page 16's band alone inside the brief), red never on Prussian, the Civic Line pillar icons from the sprite. (CR, BR.)
11. **Rule 05.1's shares** on chapter 25's pieces (each a composed view): Newsprint 60 to 85 where the piece is light, one dark panel, red within 5 percent; measured from the proofs with `work/build/app-kit/tools/export_checks.py`'s `share()`. (CR.)
12. **The template system.** Could a producer make Research brief 02 at 4, 8, 16 or 24 pages from Rule 24.13, the lengths table and the seventeen templates? (PR's producer; CD.)
13. **V5 against Edition 06.** V5's twelve pages (`work/handoffs/phase-4/chat-15-v5-report/`, contact sheet first) beside the twenty. Dustin asked for a report "way better than the template in v5", the work of a globally renowned firm (DR-407). Say plainly whether it is, page by page where it matters. (CD, CR.)
14. **Weight.** The page is 15,343,218 bytes; chapter 24 399,240 of 520,000; chapter 25 218,658 of 240,000; the projection 15.89 MB, 114,680 under 16 MB. Nothing is cut to meet a figure (DR-271). Say whether any plate carries bytes a reader never meets. (All; PR measures.)
15. **Byte-stable rebuilds.** fontTools' `head.modified`, Ghostscript's subset tags and the `.pptx` zip times give A43's approved PDF and chapter 25's files new bytes on each rebuild (D4-1170). Confirm which files move and where each stamp is set. (PR.)
16. **What board 3 must show** (V42 section 2D; DR-412): the twenty pages beside V5's twelve, the print pieces at true size, the CMYK values for Dustin's word by name (DR-356), the poster headline against ADA 703.5's spacing (15a-DD-1), the simulated press readings with the five rows that wait on a printed proof. (CD; CR comments.)

## 5. What each reader does

### Evidence and balance (ST, NB)
- Named places 2 to 5 first. Read words and values from the generators' outputs, the chapter JSONs, the specimens, the kit's content files and exports (`pdftotext` on the reading PDFs, python-pptx on the `.pptx`), never from the specs' drafts.
- The keys: this session runs on "Oath & Action Brand Polish - Round 2". api.open.fec.gov and api.congress.gov take the api.data.gov key from the proxy (send `api_key=proxy-injected`). The Census key is `CENSUS_API_KEY` in the environment; never print it, log it or save it in a URL you write down; census.gov can take a minute to answer. Save each download in your scratch and reuse it.
- Each source line in H04's order (source, title, period, retrieved or checked date, qualification); every public policy statistic with its source, period and qualification.
- Nonpartisanship: one standard; a selection rule read from both sides (V23's note); never manufacture balance.
- You sign chart words in place of a data lead run (V39): SO-20, SO-21, and in the fix pass every changed word that states or frames a chart.

### Accessibility (AX)
- Named places 1 (the AL rows), 6, 7 and 9 first.
- Contrast by the WCAG formula on the pixels of every new export's words and marks (at least forty pairs across A44 to A49: the dark openers, Prussian on page 8, the ask band on page 16, the back cover, the slides, the poster). For print, read 15a-AL-6 against the final inks (`work/build/app-kit/color/`), through the profile as chat 15a's accessibility lead did.
- In the guide (the page of record below): chapters 24 and 25's plates at 1440 and 390 px, each picture frame's alt complete (every word it shows), no landmark inside a plate, the reader's controls, forced colors and 200 percent text on a sample.
- Screen readers, Safari, Firefox and Acrobat stay Not tested (DR-279); say what the accessibility tree and the PDF's tags show in their place.

### Words and readers (CE, DF, RP)
- Read chapters 24 and 25 whole as a civic educator who teaches adults: could a newcomer say from the first screen what each chapter is for, how to read it and where to use it? Terms explained at first use (trim, bleed, verso and recto, a spread, a folio, a running foot, the margin rail, the baseline grid, saddle stitching, creep, imposition, CMYK, a profile, GRACoL, PDF/X-4, a press file, a reading file, a tagged PDF, PDF/UA, preflight, overprint, speaker notes).
- Chapter 02's rules on every word a reader sees: pages, rails, alts, captions, rules, the PDFs' text, the slides and their speaker notes, the poster and the tent. A script sweep (em and en dashes, filler words, corporate verbs, straight quotes, "the studio") and a read for antithesis, corrective negation, contrasting pairs, triplets, parallel runs, setup and payoff, slogan endings, throat-clearing, hedges and nominalizations. Quote each fault with its fix. Name page 3's head (15-CD-1) with a fix.
- Drift, words: one word for one thing across chapters 01, 02, 13, 18, 22, 23, 24 and 25 ("Illustrative", "as of", brief and report, part and act, "reading file" and "reading PDF", "press file", "the lockmark", "ask card", "the step"). Quote both places, say which governs and who fixes the other.
- The simulated reader panel (DR-202), reported as simulated and untested with real people: a resident who has never been to a town meeting, reading the printed brief; a high school civics teacher who would hand the explainer to a class; a local reporter skimming the brief for a story; a staffer at a partner organization who must make Research brief 02; a reader who leans left and one who leans right, each reading for fairness; a town clerk reading how the brief treats the office; a screen reader user simulated from the reading PDF's tags and text. Each reads the brief's twenty pages, the explainer, a slide and the poster, from the proofs and the PDFs, and says what it taught, what confused them and the word that stopped them. Keep what a reader said apart from what you conclude.

### Craft and brand (CR, BR)
- From the capture set at 1x and 2x, Newsprint and Charcoal, and the kit's export PNGs at true size: each page and spread's hierarchy, type, rag, hyphenation, widows, figures, alignment, spacing, line weights, baseline landing, gutters and crop; each print piece at its true size (the poster at reading distance and at 2x). Compare with the best printed reports, explainers and event posters you know (describe them, do not fetch them), with V5's twelve pages and with chat 15a's comps.
- Named places 1 (15-MS-1, 15-MS-2, DD15-7, DD15-8), 9, 10, 11, 13 and 16, with a recommendation each.
- Drift, marks: one mark for one meaning across chapters 05, 12, 13, 14, 18, 22, 23, 24 and 25 (the Illustrative chip, the evidence label, the ask card, the rail's marks, numeral keys, the source line, the sign-off and lockups).

### Production (PR)
- As the engineer reviewing: named places 7 (with `pdf_tags.py`), 8, 14 and 15 in full; chapters 24 and 25's run orders (from Engineer R's notes, "Final kit run") rerun in a scratch copy of the project folder (`cp -r` of the project folder without `.git` into your scratch is about 1.6 GB; copy `work/build`, `work/handoffs/phase-4` and what the generators read instead, never in the repository), each export byte for byte or its difference named; `check-dimensions.py` and `tools/export_checks.py` on the result; a scan of every chapter 24 and 25 plate's style and script for selectors that reach outside their plate; whether `work/build/app-kit/README.md` tells a builder how to draw chapters 24 and 25.
- Then a simulated producer at a partner organization, working only from chapters 24, 25 and 18 and the kit's README and file headers: write the content file for **Research brief 02 at four pages** on an invented subject of your choosing in the same series, chosen by a rule you state before you look (DR-55, DR-93), labeled as DR-360 sets, with one chart from the chart kit; draw it with the kit into your scratch, with both checks and both PDFs. If time allows, one new content slide for A47's deck. Log each step, each place you looked and each guess, and say what the chapters did not tell you.

### Creative director (CD)
- Score these items on the six criteria (Craft, Clarity, Brand fidelity, Usefulness, Evidence honesty, Accessibility), one sentence of reason a score: **C24-P01 to C24-P20** (each page of Research brief 01 at true size and 2x, as spreads), **C24-R** (the reader at 1440 and 390 px), **C24-A** (Rules 24.1 to 24.4), **C24-B** (24.5 to 24.8), **C24-C** (24.9 to 24.13), **C24** (the chapter whole, with its opener); **C25-X** (A45, both faces; 15-CD-2), **C25-L** (A46), **C25-S** (A47, three slides with the `.pptx`), **C25-P** (A48), **C25-T** (A49), **C25** (the chapter whole, Rules 25.1, 25.2 and 25.9 included); **AK3** (the kit's exports A44 to A49). 4 on every criterion ships; for anything under 4, write the instruction that would lift it and its owner.
- Say whether the report is far beyond V5's and reads as the work of a globally renowned firm (named place 13), and what board 3 must show Dustin (named place 16).
- The scores JSON follows `work/handoffs/phase-4/20261202_Chat-14b-CD-Scores.json`'s form, with `"first_pass_of_review": "chat 15b"`.

## 6. How to look

- **The page of record.** The strict build of tip 2a2ee033's tree: `/tmp/claude-0/s/674283239149/scratchpad/c15b/main/guide.html` (15,343,218 bytes, 0 warnings, 466 rules, 888 specimens), its build report beside it. Read it; never write into that folder. Chapter anchors `#reports` and `#print`; a rule's `#rule-24-3`; a plate's `#fig-s-24-3-correct`.
- **The shared capture set.** `/tmp/claude-0/s/674283239149/scratchpad/c15b/captures/`, made from the page of record by `../cap.cjs` with the shell's sticky parts set in the flow: every chapter 24 and 25 plate as a PNG named by its specimen in `newsprint-1x/<width>/` (1440, 1024, 390, 360), `newsprint-2x/<width>/` (1440, 390) and `charcoal-1x/<width>/` (1440, 390; plate stages set to Charcoal), and every whole rule in `newsprint-1x/rules-1440/`, `rules-390/` and the same under `charcoal-1x/`. `index.json` lists every file with its size and any capture that failed. If the set is still being made when you start, begin with the exports and come back.
- **The kit's exports** at true size: `work/build/exports/phase-4/`, with the manifest `20261121_Phase-4-Exports-Manifest.json` (alts and `carried_by` rows). V5's pages: `work/handoffs/phase-4/chat-15-v5-report/`; chat 15a's comps: `work/handoffs/phase-4/chat-15a-comps/`.
- **Tools.** Ghostscript 10.02.1 (`gs`) and veraPDF 1.30.4 (`/opt/verapdf/verapdf`) are installed (DR-410); `pdffonts`, `pdfinfo`, `pdftotext`, python-pptx, pypdf and LibreOffice (`soffice --headless`) are here.
- **Load.** 4 cores, 15 GB. At most two browsers at once across all readers and the main session. Before you open one, run `bash /tmp/claude-0/s/674283239149/scratchpad/c15b/browsers.sh` on its own call, never chained into another command, and open yours only on its words "OK to open one" (it always exits 0; read the words; it says WAIT at two browsers, under 4 GB free or at load 4). One tab at a time; close the browser when a batch is done. A kit build without `--no-png` opens a browser. The accessibility and production readers drive live browsers; the others read pictures, exports and words and open a browser only for a short check a picture cannot answer. Never run the guide check.
- Playwright is preinstalled: `require('playwright')`, `chromium.launch()` with no options, no install. Run node from `work/build` so `axe-core` resolves. Device scale factor 1 for pictures you read yourself, 2 where pixel detail matters.
- **Scratch:** `/tmp/claude-0/s/674283239149/scratchpad/c15b/review/<your-lens>/` by absolute path; set `TMPDIR` there for tools that write temporary files. Check `git status` for stray files you made.
- **Lock.** Any kit build or generator run, even in a scratch copy, runs under `flock /tmp/claude-0/s/674283239149/scratchpad/c15b/build.lock <command>`.
- Python that reads supplied or downloaded files runs with `-I`. Read the clock with `date -u` in its own call before you write any time, in a message too.

## 7. Report format

1. A score of 1 to 5 for your lens, with one sentence on why (the creative director gives its table instead).
2. **Must fix**: faults a reader or builder would meet that break a rule, mislead or block a task. For each: a code (your prefix and a number), where (page or specimen, rule, export, and the generator, words module, renderer, spec or data file a fix goes into), what is wrong, quoted, the fix and its owner (section 8).
3. **Should fix**: the same form, for faults that weaken the work.
4. **The named places**: one line each for those in your lens.
5. **For Dustin**: findings that would change approved work or that only he can answer, each with a recommendation.
6. **Tested** and **Not tested**, kept apart: only checks you ran.

Keep Must fix to what blocks shipping. Plain sentences, no em dashes. Write your report early and add to it as you go; the container can restart, and the report is what survives. Edit no file except your own report (and the production test's folder, for the production reader). Never touch `source/`, `work/ledger/`, `deliverables/`, any generator, words module, chapter file, specimen, asset, export, board or another owner's file. Do not commit, push, stash or run `git checkout --`. Reply to the main session in 150 words or fewer: your score, the counts of Must fix and Should fix, and the three most serious faults.

## 8. Who fixes what (for your Owner field)

| Owner | Owns |
|---|---|
| Design director | `phase4_ch24_build.py` and `phase4_ch25_build.py` outside their words, with their outputs; the two specs files |
| Editor | Every word a reader sees: `phase4_ch24_words.py` and `phase4_ch25_words.py` (pages, pieces, rules, captions, alts, speaker notes, chart words through `CHARTS`) |
| Engineer R | `renderers/report-page.mjs`, `plates/report-page.css`, `specs/a03-*`, `specs/a44-*`, the reader's code `c-24-report-reader.*`; `oa-app.mjs`, `lib.mjs`, `check-dimensions.py`, `tools/export_checks.py`, `tools/app_plates.py`, the exports manifest |
| Engineer P | `renderers/print-piece.mjs`, `slide-deck.mjs`, `print-parts.mjs`, `plates/print-piece.css`, `slide-deck.css`, `specs/a45-*` to `a49-*`, `tools/press_pdf.py`, `print_fonts.py`, `pdf_tags.py`, `color/`; chart kit code and the chart specs S99 to S110 through `ch24_25_chart_specs.py` |
| Main session | `guide_build.py`, `guide_check.js`, the shell, `guide_charts.py` |
| Dustin | Anything in an approved chapter (01 to 23, 26), an approved chart (S01 to S98), locked identity |
