# Chat 16 producer notes (simulated producer, DR-418, DR-438)

Simulated producer run, reported as simulated (DR-202). Brief: `20261209_Chat-16-Brief.md` section 6.2. Scratch: `/tmp/claude-0/s/882756474319/scratchpad/c16/producer/`.

## Where I am

- 15:35 UTC: done. Both pieces built at 0 faults and pass `check-dimensions.py`, `export_checks.py` and veraPDF UA-1. Handed back.
- Read only: `CLAUDE.md`, the brief's sections 5 and 6.2, the kit README, chapters 24 and 25 (`24-reports.json`, `25-print.json`), and the files the README names: `specs/a45-explainer.json`, `specs/a47-slides.json`, their `--page-words` prints, the chart kit README, S106 and S107 with their data files and sidecars, the form headers of `ranked-bar.js` and `step-tracker.js`, and the renderers `print-piece.mjs`, `slide-deck.mjs` and `own-chart.mjs` (headers, then the explainer's and the data slide's drawing code). I did not open chat 15c's worked examples (the README's line 330 points to them), the engineers' notes, the decision log or the register.
- Plan as built: A90 = the explainer (`print-piece`, P01), A91 = one data slide (`slide-deck`, `"slides": ["data"]`). S190 = the ranked bar the explainer's back and the slide share; S191 = the explainer front's step tracker. Content files, specs and data in `c16/producer/specs/`; exports, plates, out and TMPDIR in `c16/producer/{exports,plates,out,tmp}`; the scripts that wrote the content files in `c16/producer/scripts/`.
- Subject, every part invented: curbside recycling pickup in Port Ellery, an invented town; H.99031, an invented bill for weekly pickup; the chart counts invented recycling complaints to the town clerk by cause (312, 148, 96, 41; 597 in all). Checked by script as unused in `c16/m2/guide.html` ("recycling" 0, "Port Ellery" 0, "H.99031" 0). A first pick, public meeting notice, was dropped before any file was written: chapter 11's bill H.99001 is "Public meeting notice".

## Log

| Time (UTC) | Step | Result |
|---|---|---|
| 15:26 | Read CLAUDE.md, brief 5 and 6.2 | Job: one-page explainer front and back with one chart, and one data slide with the same chart, ids A90 to A99, all in my scratch folder |
| 15:27 | Read the kit README, chapters 24 and 25 (JSON), the chart kit README | The README's routes: "A print piece" and "A slide" |
| 15:29 | Printed A45 and A47 words (`phase4_ch25_build.py --page-words`), read S106, S107, their data and sidecars, renderer headers | Shapes known |
| 15:30 | Wrote the two invented data files with sidecars, S190 (ranked bar, from S106) and S191 (step tracker, from S107); `oa-chart.mjs check s190 s191 --data specs/` | PASS S190 and S191, 0 faults; nothing written in the repository |
| 15:31 | Wrote A90 and A91 by script (`scripts/write_a90.py`, `write_a91.py`) | |
| 15:31 | `browsers.sh`: OK to open one. A90 build under the lock, all four folders named | 0 faults on the first run: two proofs, reading PDF (veraPDF compliant in the build), press PDF (TAC 276.1, fonts CID TrueType) |
| 15:32 | `check-dimensions.py --exports`; `export_checks.py OUT EXPORTS`; `/opt/verapdf/verapdf --flavour ua1` on the reading PDF | 4 of 4 pass; 2 of 2 views pass; isCompliant true, 106 rules passed, 0 failed |
| 15:32 | Looked at both proofs whole and in true-size crops | They read as the template means; the back's chart prints no "Illustrative data" (below) |
| 15:32 | `browsers.sh`: OK. A91 build | 0 faults on the first run: PNG, .pptx (LibreOffice renders 1 slide), slide PDF (2 pages, veraPDF compliant in the build); measure line and evidence line each on one line |
| 15:33 | The three checks on all exports; looked at the slide PNG at 1,920 by 1,080; read the slide PDF's text | 7 of 7, 3 of 3, compliant. The notes page holds the scope, the title, the whole measure line, the definitions, the whole source line and the table. My own slip: the slide's grade line said "made up to show how an explainer works" |
| 15:33 | Grade line changed to "Invented counts, made up for this example"; `browsers.sh` OK; A91 rebuilt | 0 faults |
| 15:33 | The three checks again on all seven exports; looked at the new slide PNG | 7 of 7 pass; 3 of 3 views pass; both PDFs isCompliant true, 0 failed rules. `git status`: only this notes file |

## Guesses

- G1. "One chart" for the explainer: its template draws two kit drawings, the front's step tracker (`chart_front`, as S107) and the back's ranked bar (`chart_back`, as S106), and the front draws a stand-in without one. I read "one chart" as the back's evidence chart, the one the slide repeats (S190), and gave the tracker its own two-row invented actions file (S191).
- G2. The bill's number: Rule 25.3 gives an invented bill "a number from Rule 11.1's range". The README does not send me to chapter 11; S107's sidecar says "Rule 11.1's count from H.99001", so I took H.99031.
- G3. Labels: the README's print-piece section says a page of invented items takes one Illustrative label on each face's kicker line, and the slide section puts the slide's one label on `section_label`. Every item on my pieces is invented, so each face's kicker and the slide's section label carry one label, and nothing beside the bill, the dates or the web address does (A45 labels each, since it mixes record and invention).
- G4. Chart spec ids: the chart kit README says a new spec starts at S99; the app kit README says S190 and up. I followed the app kit.
- G5. `domain`: the chart kit README lists it as required and does not say what D01 to D10 mean; I used `"all"`, which `checks.js` accepts.
- G6. The evidence label for invented counts: I took "Illustration" from S107 (the README and chapters 24 and 25 name no label for a chart of invented counts), with my own grade line.
- G7. The slide's foot: A47's reads "03 Who votes · 5 of 12"; for a deck of one slide I wrote "Recycling complaints · 1 of 1".
- G8. Keys the README does not list: A45's `--page-words` prints `back.table` (head and total) and `back.front_source_line`, and each bar's `massachusetts`; the README's key list for the back names none of them. I kept `table`, left out `front_source_line` (the renderer prints it only when present) and `massachusetts`.

## Kit faults and fixes

The kit printed no fault on any run: A90 built at 0 faults on its first run, and A91 on both of its runs. The chart kit's `check` passed both specs at 0 faults. The second A91 run fixed a wrong word of mine the checks cannot see, not a kit fault. So the README's "When a check fails" list was never needed; I cannot say from this run whether it would have let me fix a fault.

One trap I met by reading the renderer, not by a fault: the back sets its glossary by finding each bar's label followed by ": " in `notes` (`p01_back`, `rest.indexOf`). A label that ends another label (my first draft had "2 days" and "Under 2 days") would find the shorter label inside the longer one's entry and print an empty definition. I renamed the bars before writing any file, so this was read in the code and never built (PT16-4).

## Illustrative data label

Neither chart carries "Illustrative data" on the finished pieces. S190 and S191 both set `"illustrative": "Illustrative data"`, but the chart kit prints that line in its HTML figure (`kit-build.js`, `oac-illus`), and the explainer and the data slide place only the kit's SVG drawing (`print-piece.mjs` `place_chart`, `slide-deck.mjs` `data`), so the line prints nowhere. The README gives a research brief a `chart_label` slot for it; the print piece and the slide have none. What marks the invention on my pieces: the Illustrative chip on each face's kicker and on the slide's section label, the evidence chip "Illustration" with a grade line that says the counts are invented, and a source line that ends "Invented for this example." Seen on the proofs and the slide PNG, and in the slide PDF's text. Row PT16-1.

## Exports

In `/tmp/claude-0/s/882756474319/scratchpad/c16/producer/exports/`, with `20261209_Phase-4-Exports-Manifest.json` (2,377 bytes, 7 entries):

| File | Bytes |
|---|---|
| `20261209_Explainer-Recycling-Pickup-Front-Proof-1632x2112.png` | 423,151 |
| `20261209_Explainer-Recycling-Pickup-Back-Proof-1632x2112.png` | 319,256 |
| `20261209_Explainer-Recycling-Pickup-Reading-Letter.pdf` (2 pages, tagged, at trim) | 59,074 |
| `20261209_Explainer-Recycling-Pickup-Press-PDFX4.pdf` (2 pages, 9 pt bleed, 8.75 by 11.25 in media) | 3,750,156 |
| `20261209_Slide-Recycling-Complaints-1-Data-1920x1080.png` | 168,611 |
| `20261209_Slide-Recycling-Complaints.pptx` | 124,810 |
| `20261209_Slide-Recycling-Complaints.pdf` (slide and notes page) | 39,878 |

## Verdict

Made without asking. The README's "A print piece" and "A slide" sections, the two `--page-words` prints and chapters 24 and 25 were enough to write both content files, both chart specs and both data files, and each piece built at 0 faults on its first run. The eight guesses above are small ones a reader could settle from one line in the README; none stopped a build. The one gap that matters is the missing "Illustrative data" on both charts (PT16-1): the pieces carry the label at the face and the section, as the README says, and the chart itself does not, as Rule 24.9 asks of a brief's chart.

## Not fixed

| Code | Source | Where | What is wrong | Suggested fix | Why not made | Status |
|---|---|---|---|---|---|---|
| PT16-1 | Chat 16 producer test | `renderers/print-piece.mjs` `p01_back` and `place_chart`; `renderers/slide-deck.mjs` `data`; README "A print piece" and "A slide" | A chart of invented data prints no "Illustrative data" on the explainer's back or on a data slide: both place the kit's SVG only, and the spec's `illustrative` line lives in the kit's HTML figure. A research brief has `chart_label`; these two have no slot | A `chart_label` slot beside the evidence line on the explainer's back and the data slide, or a README line saying the kicker's and section label's chip stands for it | A producer writes only in their own folder | Open |
| PT16-2 | Chat 16 producer test | `oa-app.mjs`, the build's last line | With `"guide": false` and `--plates FOLDER`, the build prints "plates: A90 31,741 bytes" while the plates folder stays empty, so the line reads as if a plate were written | Print "no plate (guide: false)" for such a content file | As PT16-1 | Open |
| PT16-3 | Chat 16 producer test | Chart kit README ("a new spec of yours starts at S99") and app kit README ("S190 and up") | Two first numbers for a producer's chart spec | One rule in both, or the app kit README saying why its range differs | As PT16-1 | Open |
| PT16-4 | Chat 16 producer test, read in the code, not built | `renderers/print-piece.mjs` `p01_back`, the glossary split; README "A print piece", `notes` | A bar label that ends another bar's label ("2 days" and "Under 2 days") is found inside the longer entry, and the glossary prints an empty definition; the README does not warn | Match each label at the start of its entry, or a README line: no bar label may end another | As PT16-1 | Open |
| PT16-5 | Chat 16 producer test | README "A print piece", step 2's key list | A45's words print `back.table`, `back.front_source_line` and each bar's `massachusetts`, which the README's list leaves out, so a producer cannot tell whether they are read | Name each, read or not | As PT16-1 | Open |
| PT16-6 | Chat 16 producer test | The explainer's back with a short chart (four bars, four definitions) | The back's flow ends about 60 percent down the page, and the rest stays empty; the README and Rule 25.3 say nothing about a short chart | For the creative director to judge: whether a short back is right, or the template should place the chart lower or larger | A look, outside a producer's test | Open |

## Tested

- `node work/build/chart-kit/oa-chart.mjs check` on S190 and S191 with `--data` my folder: PASS, 0 faults each.
- `oa-app.mjs build A90` and `build A91` with `--spec-dir`, `--exports`, `--plates` and `--out` all in my folder, each under the build lock after `browsers.sh` said "OK to open one": 0 faults (A90 once, A91 twice).
- `check-dimensions.py --exports` my folder: 7 of 7 pass.
- `tools/export_checks.py` my out and exports: 3 of 3 views pass.
- veraPDF `--flavour ua1` on the explainer's reading PDF and on the slide PDF: both isCompliant true, 106 rules passed, 0 failed.
- Looked at the front and back proofs whole and in true-size crops, and at the slide PNG at 1,920 by 1,080.
- Read the slide PDF's text with `pdftotext`: the notes page carries what Rule 25.6 lists.
- `git status` after each build: only this notes file changed in the repository.

## Not tested

- The .pptx in PowerPoint, or fonts embedded on a save from PowerPoint (Rule 25.5's builders' line); only the build's LibreOffice render ran.
- A look at the slide PDF's notes page as a picture, or at the reading or press PDFs as pictures; I read the slide PDF's text and the checks' reports only.
- The press PDF on press or against a printer's own preflight; the build's preflight and `check-dimensions.py` only.
- The chart kit's full `build` with its sweep on S190 and S191; the app kit drew them at its own widths (641 and 600 kit px).
- PT16-4 by a build: read in the code only.
- Whether the README's "When a check fails" list would have fixed a fault: no fault came.
