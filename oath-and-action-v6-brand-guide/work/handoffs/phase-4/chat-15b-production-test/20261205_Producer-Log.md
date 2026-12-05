# Chat 15b production test: the producer's log

A simulated producer at a partner organization, played by the production reader (oa-engineer), chat 15b, December 5, 2026. Simulated and untested with a real producer. The producer works only from chapters 24, 25 and 18 (the page of record, `c15b/main/guide.html`), the kit's README (`work/build/app-kit/README.md`, with the chart kit's) and the files' own headers. The task: Research brief 02 at four pages, on an invented subject in the same series, labeled as DR-360 sets, with one chart from the chart kit, drawn with the kit into scratch, with both checks and both PDFs. Every kit run below ran in the reviewer's scratch copy of `work/build` (`/tmp/claude-0/s/674283239149/scratchpad/c15b/review/production/proj`), under the studio's build lock and behind the browser gate.

## Step 1, 04:18 UTC: the rule for the subject, written before looking

What I had already seen: Research brief 01 follows the hours of one town service, its budget and a council meeting (page 3's findings, from the review). I had not looked for any other subject.

**The rule.** Research brief 02 takes the first service, in alphabetical order, from this fixed list of five services every town runs and residents of every leaning use: library hours, road repair, school bus routes, snow plowing, trash collection. It skips any service brief 01 follows. The brief reports what its invented record shows about who decides and when, with one standard of evidence and no side taken (DR-55, DR-93). Every person, place, figure, bill and date in it is invented and carries the Illustrative label at each page's kicker line, with "Illustrative data" on the chart (DR-360).

**Applied, 04:19 UTC.** Brief 01 never names its service, so the rule's first entry stands: **library hours**. The library is the Wrenfield Public Library, the invented library DR-359 already uses, so the series keeps one invented town. Subject: who sets the library's evening hours, what its budget buys, and when the trustees meet.

## Step 2, 04:14 to 04:19 UTC: what the chapters and the README told me

- **How many pages, and which?** Rule 24.12's specification row says "4, 8, 12, 16, 20 or 24 pages, in fours for saddle stitching". Nothing in chapter 24 says which pages a four-page brief holds. Rule 24.4 says parts start at 16 pages; Rule 24.6 speaks of 12 and 16. The seventeen templates are never listed by name in the chapter; I found their names only in A44's content file (`specs/a44-research-brief-01.json`, the `pages` list). **Guess 1:** cover (crop of B, Rule 24.5), key findings (Rule 24.6), one evidence page with the chart (Rule 24.9), back cover (Rule 24.12). With no dated step page, Rule 24.11's line "A brief with no dated step drops the card and the red with it" applies. **Guess 2:** with no sources page in four pages, the chart's source line and the summary's source line carry the record. (The design director's hand-over 5.1, which a producer never sees, gives a four-page brief as cover, key findings, evidence, and sources with the L6 strip as the back. My guess 2 and my back cover are wrong against it, and nothing in the guide could have told me.)
- **How to draw it?** The kit's README lists the renderer types `social-post`, `video-frame` and the guide's own types; that list names `report-page` (from chat 10's one-page sample, with no word on what it now draws) and leaves out `print-piece` and `slide-deck`. It still says "A01 to A43 today". It has recipes for a one-figure card, a chart still, a carousel, video frames and a tagged document, and none for a report, a print piece or a slide. Its run-order table stops at chapter 23. **Guess 3:** do as the card and the video do: copy the guide's content file (A44's), take an id from A90 to A99, set `guide: false`, and put every word in the content file under `words`, as the README's "Content files" section says a new application must.
- **Which keys?** The README says "Each file's header lists the keys it reads". `renderers/report-page.mjs`'s header lists none, and says "Every word comes from the chapter 24 generator (phase4_ch24_build.py --page-words A44)". **Guess 4:** print A44's words with the generator's `--page-words A44`, as the README tells a video producer to do for A38, and copy their shape for my four pages.
- **The chart.** The chart kit's README says to copy a spec, name a dataset with its sidecar, and keep my own data in a folder named with `--data`. I copied S108 (a ranked bar) as `s190.json` on my own data file, `illustrative-research-brief-02.csv` with its sidecar.

Files written (this folder): `a90-research-brief-02.json` (the content file, with its words under `words`), `illustrative-research-brief-02.csv` and `.meta.json`, `s190.json`, and `brief02_words.py` (step 4).

## Step 3, 04:20 UTC: run 1, the README's way

`oa-app.mjs build A90 --spec-dir MY-SPECS --exports MY-EXPORTS --no-plates --out MY-OUT`. Exit 1, nothing drawn: "its words were written for A44 in work/build/scripts/phase-4/phase4_ch24_build.py, which writes none for A90: an application that is not one of the guide's carries its own words in its content file (README.md, "Content files")". My content file does carry its words; the report renderer never reads them. The message sends me back to the step I had already taken. **A producer stops here.**

## Step 4, 04:20 UTC: run 2, through a door only the code shows

Reading `report-page.mjs` past its header (a producer who reads code), `words_all()` takes an environment variable, `OA_REPORT_WORDS`, naming a script that prints the same JSON, "for a test before the generator exists". I wrote `brief02_words.py` to print my content file's `words` as `{"A44": ...}`. The renderer reads charts only from `work/build/chart-kit/specs/` and data only from `work/build/data/`, so I had to copy `s190.json` and my data file into the guide's own folders (in the scratch copy), which the README tells a producer never to do.

Result: four pages drawn, every block on its baseline, the reading PDF veraPDF ua1 compliant, the press PDF 0 preflight faults; 7 faults. Two were mine: my sidecar kept brief 01's printed source line (the chart kit's check caught it), and two lines ended on widows. One was Rule 05.1's Newsprint share on the two text pages (93 percent), which A44 escapes only by a `"shares": "report"` key no document names; DR-409 settles that a text page at 92 percent is not a fault, and the fix pass writes it into the check. Two belong to the renderer: "page 2: the findings' figures print 62, 14, which the data file's * rows (100, 40, 4, 20, ...) do not hold" and "page 3: the table's figures print 62, 23, 15, which the data file's allocation rows (40, 35, 25, 100) do not hold". The renderer checks every report against Research brief 01's data file (`DATA`, line 32, a constant) and by brief 01's part names (`allocation`).

## Step 5, 04:21 UTC: run 3, my own faults fixed

Sidecar line, widows and `"shares": "report"` fixed. Exit 1 on the two data-file faults alone, so nothing moved out of staging: no manifest, no plate. The staged files: four proofs at 1,632 by 2,112 px, `20261205_Research-Brief-02-Reading-Letter.pdf` (62,808 bytes, 4 pages) and `20261205_Research-Brief-02-Press-PDFX4.pdf` (3,749,033 bytes). The contact sheet is `20261205_Research-Brief-02-Contact-Sheet.png` in this folder.

**The checks.** `export_checks.py` fails A90 because the kit faulted it (0 of 1). `check-dimensions.py` fails: no manifest in the staging folder. Read by hand instead: veraPDF ua1 PASS on the reading file; `pdffonts` four CID TrueType faces, no Type 3; `pdf_tags.py` faults the reading file's title.

**What the pages show (the contact sheet).** The pages look like the series: the masthead, the crop of B, three findings at 99 pt, the ranked bar with its table, the back cover's locked lines. Faults a reader would meet:
- The cover says "October 2026" where my words say "December 2026"; the reading PDF's title is "Research brief 01: The decision behind the service"; page 2's running foot reads "Oath & Action / Research brief 01". All three come from a `series` block (`series.date`, `series.pdf_title`, the foot) that I copied whole from A44's words because no document says what it holds. The renderer never reads the cover page's own `date` key.
- Page 3's foot names "Part two: The record", a part a four-page brief does not have.
- Page 3's table: "Books and media" wraps to two lines and the total's rule runs through "Building".
- The figure "14" with the unit "January 2027" reads as a count, not a date: my words, and Rule 24.6 gives no form for a date as a finding.

## Step 6: a content slide for A47

Not attempted. `slide-deck.mjs` and `print-piece.mjs` read words only from chapter 25's generator (`page_words(GEN25)`), with no hook like the report's, so a producer's slide stops where run 1 stopped.

## What the chapters did not tell the producer

1. Which pages a brief of 4, 8, 12, 16 or 24 pages holds, and in what order (the lengths table is in the design director's hand-over 5.1 and not in the guide).
2. The seventeen templates by name, with their slots and fitted lengths.
3. How to run the report, print and slide renderers: the README has no section and no run order for chapters 24 and 25, and does not name the print and slide types.
4. Where a new brief's words go: the content file's `words` key is ignored; the only working door is an environment variable for tests.
5. That the data file, the part names and the chart folder are fixed to Research brief 01's, so a second brief cannot pass the data check.
6. What `series` holds (the date, the PDF title, the running foot) and that the cover's date comes from it.
7. That a light text page needs `"shares": "report"` until the fix pass writes DR-409 into the check.
8. That the press tool needs Ghostscript, veraPDF and the GRACoL profile, and the chart kit the atlas extract (`work/extract/atlas-v7-data.json`, outside `work/build`): my first rerun of chapter 24 in scratch stopped on its absence.

## Verdict

The production test fails for a report, a print piece and a slide. A producer who reads only the guide and the README cannot start: the README never mentions the report. A producer who reads the renderer's code can draw four credible pages and both PDFs, but cannot pass the kit's own data check, and ships brief 02 titled and footed as brief 01.

## Fix pass rerun, 04:46 to 04:49 UTC

Asked by the main session after Engineer R's PR-3 work. Read only chapter 24's file as it stands (Rule 24.12 with its lengths table and template table, written 04:31 UTC) and the README's new "A research brief" section. The working tree was copied to scratch at 04:46 UTC (`c15b/review/production/proj2`), with the fix pass's uncommitted renderer changes in it; every run there, under the lock and behind the browser gate, with `--out`, `--exports` and `--plates` in scratch. Files: `rerun/` in this folder.

**Step R1, 04:46 UTC: what the guide now says.** Rule 24.12's plate gives the four-page form: "Cover; Key findings; Evidence; Sources and methods with our editorial signature across its foot, which serves as the back", and a table of the seventeen templates with what each holds. The README's recipe says: copy A44's content file, id A90, `"guide": false`, take out `parts`; `pages` with `data_part`; words under `words` in A44's shape (`series` with `date`, `pdf_title`, `foot_line`; `order` required; `pages`, `report`, `reader`, `view_alts`, `hyphenation`); `"data"` naming my CSV in my folder; my chart spec in my folder. No guess was needed for any of these. Guesses left: (1) the README lists no key that puts "our editorial signature" on the sources page; I set `"lockmark": "L6"` on its `order` entry, as A44's `about` page has; (2) I kept A44's `words_generator` and `spec_source`, since the recipe does not say to drop them.

**Step R2, 04:47 UTC: the lengths table's four-page form.** `oa-app.mjs build A90 --spec-dir ... --out ... --exports ... --plates ...`: my words, data and chart were read from my folder; the data check passed (summary figures 4, 62 and 14 and the budget table held by my rows); the cover reads December 2026; every foot reads "Oath & Action / Research brief 02"; the reading PDF's title is brief 02's; veraPDF ua1 compliant; press PDF 0 preflight faults. Exit 1 on two faults: a widow in my sources table (mine), and "Rule 05.1 (DR-409): the booklet's 4 pages together hold Newsprint at 90.2 percent, outside 60 to 85". The four-page form in Rule 24.12's table has no dark page, so it can never pass the build's whole-booklet check. The sources page drew no editorial signature: guess (1) did nothing, and the brief prints none of the locked lines. Contact sheet: `rerun/20261205_Research-Brief-02-Lengths-Table-Form-Contact-Sheet.png`.

**Step R3, 04:48 UTC: the back-cover form, against the table.** Page 4 as `back-cover` (Charcoal, the locked lines), the sources dropped. Exit 0: the booklet at 67.9 percent Newsprint; the four proofs, both PDFs and a manifest reached my exports folder; no plate (a content file with `"guide": false` places none, as the README says). `check-dimensions.py --exports`: 6 of 6 pass. `export_checks.py`: 4 of 4 views pass. veraPDF ua1 PASS; the bookmarks now read whole ("Who keeps the library open late?"); TrimBox 9 pt in from a 630 by 810 pt BleedBox. Contact sheet: `rerun/20261205_Research-Brief-02-Contact-Sheet.png`.

**Found on the way.** The back cover's pillar line now sets "Explain → Track → Connect → Act" (the fix pass's BR-S1 in `report-page.mjs`, line 1196). The guide's Inter subsets hold U+2191 and U+2193 but not U+2192, nor do the static print faces, so each arrow draws in a fallback face: both PDFs embed `LiberationSans-Bold` for the three arrows (page 4), and the proof shows thin arrows beside Inter 600 capitals. Research brief 01's back cover will do the same at its next build.

**Print pieces and slides.** Not attempted: `print-piece.mjs` and `slide-deck.mjs` still read words only from chapter 25's generator, and the README lists `print-piece` and `slide-deck` as the guide's own types with no recipe.

**Verdict, rerun.** A producer can now make a four-page Research brief 02 from chapter 24 and the README with two small guesses, and the kit's own checks pass, but only by leaving the lengths table's four-page form: that form fails the build's Rule 05.1 check and has no key for its editorial signature. A print piece or a slide still cannot be made.
