# Apply 3b: Engineer C's notes (chapter 19's results plate)

December 30, 2026. One job: the results file that Rule 19.8's plate (`s-19-results`) prints, written from this pass's own checks, and the generator pointed at it.

## Status

- **Step 1 (the rehearsal): done, 02:32 UTC.** The writer script is in the tree and has run on run 1's failed results, with its output in scratch.
- **Step 1b (the rulings and the copy editor's rows): done, 02:42 UTC.** The script carries the main session's rulings and the copy editor's 16 rows, the print's two results are files in the tree, each with its script, and the rehearsal ran again into scratch. I wait for the main session's word that run 2 passed.
- **Step 2: done, 03:51 UTC.** Run 2 passed (02:10:27 to 03:48:36 UTC, 0 failures). The results file is written from it, `RESULTS` names it, the generator ran under the build lock and its `--check` reads current, a strict build to scratch lists no warning, and the text diff shows the plate and the build time and nothing else. Not committed: the main session commits. The section "Step 2, as run" at the end has the figures.

## Files

| File | State |
|---|---|
| `work/build/scripts/apply/apply3b_ch19_results.py` | New. The writer script |
| `work/build/scripts/apply/apply3b_print_details.py` | New. Compares the print's own text with the page's disclosures |
| `work/build/scripts/apply/apply3b_print_word_boxes.py` | New. Counts where the print's words sit on the paper |
| `work/handoffs/apply-3/20261230_Apply-3b-Print-Disclosures.json` | New. The first script's result: 220 rows and the totals |
| `work/handoffs/apply-3/20261230_Apply-3b-Print-Word-Boxes.json` | New. The second script's result: the counts and the 46 pages, each with its number and side |
| `work/handoffs/apply-3/20261230_Apply-3b-Engineer-C-Notes.md` | New. These notes |
| `work/handoffs/apply-3/20261230_Apply-3b-Ch19-Results.json` | New, step 2. The results file, from run 2 |
| `work/build/scripts/phase-2/stage_c_ch19_build.py` | Changed, step 2: `RESULTS`, the comment above it, and the header's paragraph on the file it reads |
| `work/build/guide/specimens/s-19-results.html` | Written by the generator, step 2: 11,110 bytes, was 6,761 |
| `work/build/guide/specimens/manifest-accessibility.json` | Written by the generator, step 2: the plate's `notes` line names the new file |

Scratch, in `/tmp/claude-0/s/430769914178/scratchpad/a3b/EC/`: `rehearsal.json` (the rehearsal's output), `rehearse.sh` (its command), `print5-bbox.html` (pdftotext's word boxes for the print, 46 MB), `print5.txt`, four page pictures `pg-*.png`, `plate-dry.html` (the plate as the generator would write it, made in memory), and two files named `DOCTORED-*` (a copy of run 1 with its pass forced true, used to prove the script's strict path ends; counted for nothing).

## What the script does

`apply3b_ch19_results.py` reads every figure from a file and writes the results JSON in the shape of Apply 1's file: `about`, `date`, `build`, `runs`, `tested`, `not_tested`. It types no figure. A sentence is written only when its file bears it out. Without `--rehearse` the script stops and writes nothing when:

- the guide check's `pass` is not true, the closing checks' `pass` is not true, the token tests' `passed` is not true, or the build report lists a warning;
- the three files name different pages, the check's rule count differs from the build report's, or `--page` has other bytes than the build report says;
- any line's own condition fails (a problems list that holds an entry, a count that differs by width where the sentence says one number, a veraPDF report that differs from the log);
- a printed line names a studio role, writes the icon set's name in another form, or holds a dash. The first two are the generator's own stops.

With `--rehearse` it writes anyway, leaves out each line its file does not bear out, lists them under `rehearsal`, and refuses any `--out` inside the project.

The words that say what a test does are fixed in the script. I read each against `guide_check.js` and `closing_checks.cjs` today. Where the check keeps a fact in its source, the script reads it there: the axe tags, the two plates allowed headings (`HEADING_PLATES`), and the reach of the red test in px (`RP_REACH`).

### Where each figure comes from

G is the guide check's results, C the closing checks', B the build report, T the token tests' results.

| Line | Figures and their source |
|---|---|
| build | B `bytes`, `rules`, `chapters`; G `runs[0].specimens.stages`; widths from G `runs[].width`; the commit from `--commit` |
| date | G `checked` |
| Automated rules | axe-core's version from `work/build/node_modules/axe-core/package.json`; tags from the two checks' source; G `runs[].axe`; the count of contrast failure plates from G `runs[0].specimens.exemptions`; C `pages[*][width].axe` and `dark_axe` |
| Contrast | G `runs[].text.lowContrast` and `under13`; T step "rules" |
| Keyboard and focus | G `runs[].focusStops`; G `keys.paths`, `walks`, `steps`, `widths`, `missing`; code sets from G `runs[0].code.results[].set`; the live plates' chapters from `work/build/guide/specimens/*.keys.json`; G `start[]`; G `runs[].typed.shown`; G `runs[].stageB.menu`; C `pages[*][width].walk` |
| Reading order and headings | G `runs[].structure.headings`, `h1`, `skips`, `inSpecimen`; the count of heading plates from the check's source |
| Forms and messages | G `keys.problems`; the form's steps from `work/build/guide/code/c-18-form.keys.json`; G `runs[].find` |
| Text at 200 percent and 320 px | G `runs[].overflow`; C `pages[*][width].overflow`; C `pages[*].text_size` |
| Reduced motion | G `motion` |
| Forced colors | G `runs[].stageB.glyphParts` and `forcedWordmark`; C `pages[*].forced` |
| Dark surfaces | G `runs[].lightOnDark`; G `redPrussian` |
| Code to copy | G `runs[].code` |
| Drawings at each screen density | G `runs[].fitSwitch`, `hiDpi[]`, `runs[].oneDrawing`, `hiDpi[].oneDrawing`, `runs[].oneDrawingPrint` |
| The space after r | G `runs[].afterR` |
| Fonts | G `fonts`, `fontsLocal[]`, `runs[].fonts` |
| Email | C `email` |
| Report reader | C `reader` |
| Reading PDFs | the log's `verapdf` lines and its `veraPDF 1.30.4` line; the profile's name and each file's failed rules from veraPDF's XML reports |
| Fonts, the six rules | B `fonts.files`; the two sets of letters kept for each family from `work/build/assets/fonts/20261111_Font-Manifest.json`; the four faces from G `fontsLocal[].loads[].face` |
| Print | the print log's line of facts, its `pages` line and its `page printed:` line; paper and backgrounds from `apply3b_print_page.cjs`; the disclosures from `20261230_Apply-3b-Print-Disclosures.json`; the edges from `20261230_Apply-3b-Print-Word-Boxes.json` |

## The rehearsal

Command: `bash /tmp/claude-0/s/430769914178/scratchpad/a3b/EC/rehearse.sh`. Output: `/tmp/claude-0/s/430769914178/scratchpad/a3b/EC/rehearsal.json`. It read run 1's failed results with this pass's closing checks, token tests, other checks log, the build report of the clean copy of 178b175d, and the print of that page. Run 1 read another page (a clean copy of fccc62a2) and failed, so the rehearsal's lines are no result.

It wrote 16 Tested lines and 18 Not tested rows, none marked open. It left out one line, Contrast, because run 1 holds three texts under 13 px at 360 px. That is the stop working as meant.

Lines it writes: Automated rules; Contrast; Keyboard and focus; Reading order and headings; Forms and messages; Text at 200 percent and 320 px; Reduced motion; Forced colors; Dark surfaces; Code to copy; Drawings at each screen density; The space after r; Fonts; Email; Report reader; Reading PDFs; Print.

Not tested rows it writes: Every page rendered; Report pages; 320 px; Long labels; Print, read by a person; Downloads; Diagram and chart equivalents; Grayscale; The sprite comparison; Words and charts under forced colors on the working pages; A screen reader on any PDF; A screen reader on the space after r; Captions against a final cut; The five device scripts; Safari and Firefox; Keyboard order and reading order by a person; The check's own self-test; The page with these lines.

## The main session's rulings after step 1, as built

1. Print carries no open mark. `--print-open` is gone from the script, and no line can carry `"open": true`. The script's header gives the reason.
2. The Not tested row "The page with these lines" stays.
3. The print log is `work/handoffs/apply-3/20261230_Apply-3b-Print-Log.txt`. The script reads its `page printed:` line and stops unless that line holds this build's commit, page path and bytes.
4. The print's two results are files in the tree, each made by a script beside the writer script. The writer reads the two files and no longer reads the page or the word boxes itself. It stops unless both files are for this page (its bytes) and this PDF (its bytes and page count).

## The copy editor's 16 rows

Thirteen went in as written, each with the forms its `why` asks for one, zero or an equal count: rows 1, 2, 3, 6, 7, 8, 9, 10, 11, 12, 14, 15 and 16. Three went in changed, each because a flag or a ruling asked for more than the row's words:

- **Row 4 (Text).** The row's sentence is kept, and a sentence for 1440 px stands before it, as the flag asked: "At 1440 px no working page scrolled sideways at either size."
- **Row 5 (Forced colors).** In `closing_checks.cjs`, `drawings` counts the measured ones and `not_measured` stands beside it. So the two are not among the 792, and the sentence now says "each of the 792 contrast readings the check could take … Two more readings could not be taken." With none missed the row's own form prints.
- **Row 13 (Print).** The row said the print "opened them" of all 216, and that the print "lacks" the words of "Page 1 as text". The files bear out less on the first and more on the second (F1 below), so the sentence follows them.

What the flags asked, and what the files gave:

- **Drawings.** The check does test which drawing shows (`oneDrawing` compares the shown one with the one that screen takes), so the line says "the drawing its rule names for that screen".
- **The space after r.** The results file gives each exempt run's reason: `s-06-4-failure`, marked `data-check-exempt="after-r"`, and `s-25-7-failure`, "a date". The line says "one in a failure plate marked to keep its fault, and one that is a date". The script stops on a reason it does not know.
- **Fonts.** Six rules are two for each of three families, one for each set of letters the font manifest keeps (Latin and extended Latin). The four faces are the check's own list: two weights of Inter, one of Inter Tight and one of Lora. The line says both.
- **The self-test row.** Each of the 17 plants is `ok` in the plants file, so the row says "each came out as expected".
- **Contrast.** Run 1 cannot print it. Its sentence, proven on the doctored copy only, keeps Apply 1's form without the date: "No text measured under 4.5 to 1, or 3 to 1 for large text, outside the labeled failure plates, and no text under 13 px, at all four widths. The token tests found every role that carries a contrast threshold at or over it on each surface it serves." Step 2's report sends back the sentence run 2 prints.

## Findings for the main session

### F1. The print opens the closed disclosures, the report reader's text box among them

The main session took this into the record (D5-876; register rows MS-A3b-7 and MS-A3b-8 rewritten).

- The print log's `details_closed: 216` is read after `emulateMedia({ media: 'print' })` and before `page.pdf()`. No `beforeprint` event has fired at that point.
- The shell opens every closed disclosure on `beforeprint` (`work/build/guide/shell/guide-shell.js`, line 643; Rule 18.8, round 4; change ledger C-113). `page.pdf()` fires that event.
- `apply3b_print_details.py` compared the PDF's own text with the page's markup. Of the page's 220 disclosures, 153 hold a run of five words that stands nowhere else on the page. The PDF's text holds such words for 152 of them. For 67 the comparison cannot tell.
- **New in step 1b: "Page 1 as text" did open.** It is the report reader's text box. It holds the report's 20 pages as text in 20 panels and shows one at a time. The print's text holds the summary with page 1's first words straight after it, and all 21 runs of page 1's words. No other panel's words are there whole (0 to 47 of 7 to 65 runs each; the pieces that are there come from chapter 24's plates). The first comparison missed it because page 1's words also stand in the cover's picture, so its twelve tried runs all came from later panels. **Register row MS-A3b-7 now says the box "stays shut in print". It does not: it prints the one page it shows, and the text of the report's other 19 pages is not in the print.** The row is the main session's to word.
- I looked at three pages of the PDF at low size: page 1,698 shows the token table's "Chart: sizes (108)" group open with its rows, page 1,724 the license for Lora open, page 250 "Meanings and smallest sizes of the 26 drawings" open.

### F2. The left edge and two more print findings (MS-A3b-8)

From the PDF's word boxes:

- On 942 of the 1,680 pages that hold words, the first word starts within 1 pt of the paper's left edge.
- On 46 pages a word's box runs past an edge of the paper: 42 pages on the right (105 words, long `var(...)` code lines among them) and 4 on the left (list numbers 10 and up, 2.5 pt outside).
- The page holds no `@page` rule, and `apply3b_print_page.cjs` asks `page.pdf()` for no margin, so Playwright's default of none applied. A reader who prints from the browser's own print window gets that browser's default margins. The plate's sentence says both: "The page sets no paper margin and this print asked for none".

### F3. No line is marked open

By the main session's ruling the Print line states its figures and carries no mark. The `about` text, which the plate does not print, names the register's rows through `--about-note`: MS-A3b-7 and MS-A3b-8 for the print and MS-A3b-11 for the working pages' sideways scroll.

### F4. Three more things a reader of Rule 19.8 should see, now in the lines

- **Sideways scroll at large text on the working pages.** The closing checks record it and do not fail it (their header, item 10). At 390 px with the browser's text at 32 px all 10 working pages scroll sideways, by 92 to 125 px, and at 24 px one does, by 3 px. The Text line states it, with what 1440 px showed. The register's row for it is MS-A3b-11, added by the main session.
- **The red and Prussian test.** Apply 1's line said "in any of 946 stages". The check reads pixels only in stages that hold both colors or a picture (51 of 948 in run 1) and leaves out the 44 plates labeled as failures of the red rules. The line now says so.
- **Headings inside specimens.** The check allows two plates their own headings (`s-14-selection-guide` and `s-24-opener`). The line now says "outside the two plates that keep headings of their own" where Apply 1 said "none inside a specimen".

### F5. Forced colors on the working pages now ran

The closing checks gained a forced-colors pass in Apply 2. Apply 1's Not tested row "Forced colors on the nine website and atlas pages" is no longer true, so it is gone. The Forced colors line carries the result (792 readings of a drawing outside a chart, none under 3 to 1, two not measured, in run 1's rehearsal), and a new Not tested row says the pass measured drawings outside charts and nothing else.

### F6. No Chromium version on the plate

The guide check's results file names no browser version, so `build` says "Chromium" as Apply 1's did. The token tests' file names Chromium 159.0.8154.112 for its own render step, and the print's PDF names Skia/PDF m159. Neither is the guide check's own statement, so neither is printed.

## Routine calls

- The script takes more inputs than the brief listed: `--guide-log`, `--verapdf-reports`, `--plants`, `--print-disclosures`, `--print-word-boxes`, `--about-note`. Each is optional. Without `--verapdf-reports` the Reading PDFs line leaves out "with the PDF/UA-1 profile", since the log does not hold the profile. Without `--print-disclosures` the Print line says no file tells whether the print opened the disclosures.
- The veraPDF reports are scratch files (`S/clean5/verapdf-*.xml`). If they are gone at step 2, the line prints without the profile's name. Say if they should be kept in the tree.
- Lines carry no "run on" date when a run's date equals the plate's head date. All of this pass's runs are dated December 30, 2026.
- "four live plates of chapters 14 and 15" is read from the keys files' names. "chapter 26's download" is the one set of chapter 26 with a keys file.
- I left out what the files hold and a reader of Rule 19.8 would not look for: the stroke lines of the masters at 2x and 3x (DR-466), the 240 kit spans after r inside page frames, the count of skip links and "Correct" labels (`apply1`), the theme switch's keyboard walk on the working pages, the token table and the palette specification.
- The Not tested row "The check's own self-test" is written only when `--plants` is given. Its count, 17, and its pass come from the plants file. That the whole self-test was not run after the last changes is the main session's statement in my brief, and no file I read proves it.
- The Not tested row "The page with these lines" says every run read the page before these lines replaced the December 9 ones. It is true until a check reads the new page. If the main session runs one, the row goes.

## Tested

- The script on run 1's failed results with `--rehearse`, before and after the rulings: it wrote 16 lines to scratch and left out Contrast with its reason.
- The script without `--rehearse` on the same files: it stopped with "the guide check did not pass: 10 failure(s)" and wrote nothing.
- `--rehearse` with an `--out` inside the project: it stopped and wrote nothing.
- The strict path to its end on a doctored copy of run 1 (pass forced true, failures and the three small texts emptied), output to scratch: 17 lines, 18 rows, none open, exit 0.
- The same with another commit's id: it stopped at Print, because the print log names 178b175d.
- That output through the generator's own `s_results`, loaded in memory with `RESULTS` pointed at the scratch file: no stop for a role word, the icon set's name, a dash, a heading, a landmark or a literal color; 35 list lines; no "Open, to fix before launch."; 11,040 bytes where today's plate is 6,761. Nothing was written to the tree.
- The dry plate's words against the guide check's `CODE_PATTERNS` and `RETIRED_WORDS`, run in Python: no hit.
- The print's PDF: `pdfinfo` (1,726 pages, Letter), `pdftotext` and `pdftotext -bbox`; the disclosure comparison in two forms (plain text and word boxes) with the same counts; the report reader's 20 panels one by one; three pages rendered and looked at; page 1,551's text read, where the report reader's box prints.
- `apply3b_print_details.py` and `apply3b_print_word_boxes.py`, each run once on the print of the clean copy of 178b175d. The page's SHA-256 in the first result starts b5f0a67c, as the main session's does.
- Each fixed sentence about a test's method against the check's source: the widths of the 200 percent and text spacing passes, the reduced motion pass, the axe call and its contrast exemption, the red and Prussian test's captured and exempt counts, the reader rows of `afterR`, `oneDrawing`'s test of which drawing shows, the four faces `fontsLocal` asks for, the closing checks' items 8 and 10 and their count of measured drawings, and the form's keys file.

## Not tested

- The guide check, the closing checks and a print on the page that holds the new plate. Every run read the page before it. The plate's last Not tested row says so.
- The plate in a browser, at any width. I started no browser.
- The guide check on a page that holds the new plate.
- Whether `page.pdf()` fires `beforeprint` in other browsers, and what a print from a browser's own print window holds. My evidence is this one PDF from Chromium.
- Whether each of the 46 pages with a word past the paper's edge loses that word to the eye. I read boxes and looked at none of those pages.
- The 67 disclosures whose every run of words also stands elsewhere on the page. The comparison cannot tell whether they printed open. For 13 of them the summary's words stand in the print with the body's first words straight after, which is a sign and no proof.
- Whether the report's pages 2 to 20 reach the print some other way, as pictures. I read the PDF's text and looked at no page of chapter 24.
- Apply 1's carried Not tested rows against the world: I kept "Captions against a final cut", "Long labels", "Grayscale", "Downloads", "The sprite comparison", "Report pages" and "Diagram and chart equivalents" because none of this pass's files holds such a run. I did not search the whole pass for a run that would retire one.

## Not made

| Item | Why |
|---|---|
| The register's row MS-A3b-7, once more | It now says the report reader's text box stays shut in print. The box opens and prints the one page it shows, and the other 19 pages of text are not in the print (F1). The ledger is the main session's file |
| Keeping veraPDF's XML reports in the tree | The profile's name comes from them and they are scratch files. Not asked |

## Step 2, as run

Times are UTC, December 30, 2026.

1. **03:49:34, the results file.** `bash /tmp/claude-0/s/430769914178/scratchpad/a3b/EC/step2.sh` ran the writer script without `--rehearse` on `20261230_Apply-3b-Four-Width-Run-2-Results.json`, `-Run-2-Log.txt`, `20261230_Apply-3b-Run-2-Build-Report.json`, the closing checks, the token tests, the other checks log, `verapdf-20261230/verapdf-*.xml`, the plants file, the print log and the print's two result files, with `--commit 178b175d` and an `--about-note` that names register rows MS-A3b-7, MS-A3b-8 and MS-A3b-11. It wrote 17 Tested lines and 18 Not tested rows, none open. No stop fired.
2. **One mend to my script on the way.** `runs.verapdf` called the XML reports "scratch" whatever their folder. It now gives the path as given, and I wrote the file again. No printed line changed.
3. **The generator.** `RESULTS` points at `work/handoffs/apply-3/20261230_Apply-3b-Ch19-Results.json`, and the header says which file it reads and that Apply 1's stays as the record. `--check` before the run read stale for `s-19-results.html` and `manifest-accessibility.json`. `flock S/build.lock python3 -I work/build/scripts/phase-2/stage_c_ch19_build.py` printed "chapter 19: 9 rules, 19 specimens, 109,594 bytes of specimens". `--check` after it printed "chapter 19: current", exit 0. The chapter's JSON did not change.
4. **03:50:06 to 03:50:40, the strict build to scratch.** `flock S/build.lock python3 -I work/build/scripts/phase-2/guide_build.py --strict --quiet --out S/a3b/EC/guide.html`, exit 0. Its report (`S/a3b/EC/guide-Build-Report.json`) lists no warning: 466 rules, 890 specimens placed, **15,678,882 bytes**, which is 4,349 more than the clean copy's 15,674,533. Chapter 19 weighs 160,309 bytes, was 155,960. The report's notes carry the same two early warnings on page weight as the clean copy's build did (past the 15.5 MB line, under the 16 MB limit; reported, not failed).
5. **The text diff.** `python3 -I work/build/scripts/apply/apply_text_diff.py S/clean5/out/guide.html S/a3b/EC/guide.html --json S/a3b/EC/text-diff.json`: 1,610 units compared, 2 changed, 52 runs of words, nothing added, removed or moved, no script changed. The two units are `fig-s-19-results` (51 runs, all text) and `colophon` (one run: the build time, 02:10 to 03:50).
6. **The plate against the file.** The 35 list lines of `s-19-results.html`, read back from its HTML, equal the file's 17 and 18 lines word for word. Its head reads "Tested on December 30, 2026", and "Open, to fix before launch." stands nowhere in it.

Run 2's figures differ from run 1's rehearsal in one line: Code to copy reads "34 to 42 of the 58 stages pixel for pixel" (run 1: 32 to 45). Contrast printed, in Apply 1's form without its date: "No text measured under 4.5 to 1, or 3 to 1 for large text, outside the labeled failure plates, and no text under 13 px, at all four widths. The token tests found every role that carries a contrast threshold at or over it on each surface it serves."

### Tested in step 2

- The writer script's strict path on run 2's real files, twice.
- The generator's `--check` before and after, the generator, the strict build, the text diff, and the plate's lines against the results file.

### Not tested in step 2

- The new page in a browser. I started none.
- The guide check on the new page. The plate grew by 4,349 bytes and holds 35 lines where it held 30, so the check's reading of chapter 19 (its type sizes, its frame, its long stage) has not seen this plate.
- Whether the new page's weight notes change anything for version 22. They are notes of the build and I only read them.

### Flagged in step 2, not made

| Item | Why |
|---|---|
| A guide check on the page with the new plate | The plate's own row says every run read the page before these lines. If a check reads the new page, that row and `about`'s last sentence need a new run of the script with a note, or a hand edit by its writer |
| The plate says "guide.html, built from a fresh copy of the project's files as saved in commit 178b175d" | The published page will have another name and its bytes differ by this plate. That is true of the page the runs read and is how Apply 1's plate named version 21's page. A reader may still take it for the page in front of them |
