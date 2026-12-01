# Chat 15a research lead notes

Started December 1, 2026 at 20:38 UTC (`date -u`). Brief: `work/handoffs/phase-4/20261201_Chat-15a-Brief.md` section 5.1. Scratch: `/tmp/claude-0/-home-user-Dustin-s-Command-Center/c84eb5c8-0382-5543-85b1-cf4212ae6b19/scratchpad/c15a/research-lead/`.

## Facts

Posted December 1, 2026 at 20:46 UTC for the design director and the accessibility lead. Each fact names its source and the time I read it (UTC, from `date -u`). The full rows, with addresses, are in `work/research/20261201_Print-And-Slide-Specifications.md` and `.json` once written. "Practice" means a printer's published guide, which no official page governs. "Studio choice" means no page sets the figure.

Scratch folder, called `$RL` below: `/tmp/claude-0/-home-user-Dustin-s-Command-Center/c84eb5c8-0382-5543-85b1-cf4212ae6b19/scratchpad/c15a/research-lead`

### F1. The print color profile (Q15a-4)

- **Use `GRACoL2013UNC_CRPC3.icc` for white uncoated stock.** It sits in the ICC Profile Registry beside the coated `GRACoL2013_CRPC6.icc`, so an uncoated GRACoL 2013 profile is published and no flag is needed. Read 20:40:35 to 20:41:07 at https://registry.color.org/profile-registry/ and https://registry.color.org/profile-registry/GRACoL2013UNC_CRPC3.
- **Path for the design director:** `$RL/downloads/gracol2013unc-crpc3/GRACoL2013UNC_CRPC3.icc`, downloaded 20:40:56 from https://registry.color.org/profile-registry/profiles/GRACoL2013UNC_CRPC3.icc (3,706,408 bytes, SHA-256 `0c0d5b0893c6637244a1d47108e50046c7e570c296dcf639aaa04ce2f884265c`). The folder holds that one file. Load it from a script kept outside the folder, with `python3 -I`.
- **What the condition is:** the registry's characterization page names CGATS21-2-CRPC3 "Universal PremUncoated, Utility printing on a matte uncoated type paper" (ANSI CGATS, created 2013, measured on a white backing). The profile's separation: total ink 280%, GCR Medium+, maximum black 100%, tone value increase C 19, M 19.1, Y 19, K 22.1 at 50%. ISO printing condition: ISO DIS 15339-2:2013, CGATS.21-2. Read 20:41:07 at https://registry.color.org/cmyk-registry/cgats21-2-crpc3.
- **Neighbouring conditions, for reference:** CRPC1 is coldset newsprint, CRPC2 heatset improved newsprint, CRPC4 supercalendered, CRPC5 publication coated (SWOP 2013), CRPC6 premium coated (GRACoL 2013 coated). Read 20:41:07.
- **Terms:** the registry page says the profile "may be used, embedded, exchanged, and shared without restriction. It may not be altered, or sold without written permission of IDEAlliance." The copyright text inside the file reads slightly differently: "may be used, embedded, exchanged, included in commercial software and shared without restriction. It may not be altered without written permission of IDEAlliance except for single site use." Both allow the download, embedding it in a PDF output intent, and using it for conversion. Neither allows editing the file.
- **Checked by script** (`$RL/scripts/icc_info.py`, `$RL/scripts/icc_white_and_transform.py`, run 20:41:07 and 20:45:34): Pillow 13.0.0's ImageCms opens it as an ICC version 4.2 output (printer) profile, CMYK to Lab, with perceptual, relative colorimetric, saturation and absolute colorimetric intents. Its paper white is L* 95.04, a* 0.99, b* −4.03 (D50), a slightly blue white. An sRGB to profile transform builds with both the relative colorimetric and perceptual intents. I converted no brand color; that is the design director's step.

### F2. Bleed, margins and image resolution

- **Bleed 0.125 in on every side.** The U.S. Government Publishing Office: "Bleeds should be provided by the originator ... As a general rule, allow 1/8 inch minimum for any bleed." GPO Publishing Guidelines, GPO Pub 300.6, April 2015, page 11, read 20:41:27. The 4over4 booklet guide (practice) says the same, 0.125 in. So the platform file's "studio choice" 0.125 in now rests on GPO.
- **Margins:** GPO's term contract for the Smithsonian series (Program 242-S) asks text pages for "a minimum 1/2" margin on the head, bind and outside edge, unless otherwise indicated." Read 20:44:26. That is one contract's term, which I give as a benchmark. 4over4 (practice) keeps live content 0.25 in inside the trim and folios 0.375 in from it. Read 20:44:49.
- **Image resolution:** GPO: "Scan all images at a resolution of 300 pixels per inch," at a 1 to 1 input to output ratio, and 600 ppi for an image printed at twice its original size. Line art scans at a higher bitmap resolution. GPO Pub 300.6, page 7, read 20:41:27. So each placed photograph needs 300 px per inch at its printed size: a full-bleed Letter image is 2,625 x 3,375 px (8.75 x 11.25 in with bleed).

### F3. PDF standards

- **Press file: PDF/X-4**, ISO 15930-7:2010, based on PDF 1.6, permits transparency, uses an output intent (the ICC profile above), and needs an XMP metadata stream. PDF/X-1a (ISO 15930-1 and 15930-4) allows CMYK and spot color only and no transparency. Source: Library of Congress, Sustainability of Digital Formats, PDF/X family, fdd000124, read 20:43:10. A PDF/X file sets its TrimBox (the trim) and a BleedBox outside it.
- **Accessible file: PDF/UA-1**, ISO 14289-1:2014, on PDF 1.7; **PDF/UA-2**, ISO 14289-2:2024, on PDF 2.0. Library of Congress fdd000350, read 20:43:10. It says the PDF Association offers the PDF/UA standards as a free download.
- **PDF/A**, ISO 19005 (V5's anatomy names it): PDF/A-4 rests on PDF 2.0; PDF/A-2 and -3 on PDF 1.7. The Library of Congress says "files that conform to PDF/UA in addition to PDF/A are considered a preferred format," and "a PDF file can generally conform to both PDF/A and PDF/X."
- **One file for press and screen?** The Library of Congress says "PDF/X does not have specific accessibility features." No source I could read says one PDF/X-4 file can also claim PDF/UA. The PDF Association's own pages refused my reader (403 at 20:42:50); a search of pdfa.org showed its statement that "it will soon be easier than ever to ensure that a single PDF 2.0 document simultaneously conforms to PDF/A-4, PDF/X-6, and PDF/UA-2". That points to PDF 2.0 standards (PDF/X-6 with PDF/UA-2), which PDF/X-4 on PDF 1.6 is not. My reading for the design director and the accessibility lead: plan two files, a PDF/X-4 press file and a tagged PDF/UA screen file, unless a tool can write and validate PDF/X-6 with PDF/UA-2. Status: search-result for the PDF Association; read for the Library of Congress.
- iso.org refused my reader for the ISO catalogue pages ("Just a moment..." challenge, 403 at 20:42:49 to 20:42:50). The ISO numbers and years above come from the Library of Congress pages, with an iso.org search result agreeing.

### F4. Paper sizes

- **US Letter, ANSI A, 8.5 x 11.0 in; ANSI B, 11.0 x 17.0 in.** U.S. Army Engineer Research and Development Center, A/E/C Graphics Standard, Release 2.2, ERDC/ITL SR-23-1 (August 2023), Table 2-1, read 20:43:57. ASME Y14.1 owns these sizes, but ASME's free preview carries only the contents, not the table (read 20:43:39).
- **ARCH D, 24 x 36 in.** National Park Service, Historic American Buildings Survey Drawing Guidelines, section 5.1.1: "24" x 36" (Arch D)". Read 20:44:15.
- **PowerPoint widescreen, 13.333 x 7.5 in, 16:9, the default for new presentations.** Microsoft Support, read 20:45:06. 1920 x 1080 px is that page at 144 px an inch.

### F5. Saddle-stitched booklet: twelve pages, three 11 x 17 in sheets folded to Letter

- **Page count in fours:** GPO's SF-1 instructions: "Page counts for saddle-stitched products must be divisible by four," and "Generally, publications through 96 pages are saddle stitched." Read 20:41:56. Twelve pages is three sheets, each printed both sides, folded once and nested. The cover is pages 1, 2, 11 and 12 on the outer sheet.
- **Staples:** GPO's term contracts for 8.5 x 11 in saddle-stitched work: "Saddle-wire stitch in two places and trim three sides. Each product must contain complete 4-page signature after trimming." Programs 242-S and 520-S, read 20:44:26. Placement along the spine is the binder's; no official page I read gives the distances.
- **Creep:** GPO's Program 242-S: "For large page counts, especially with saddle-stitch binding, contractor is required to maintain margins and prevent page creep." 4over4 (practice) estimates creep as (sheets minus one) times the paper's caliper: about 0.012 in for 16 pages on 0.004 in stock, so about 0.008 in for our three sheets on 70 lb text (0.0055 in caliper by GPO's table, so about 0.011 in). It says: "Do not build creep compensation into your file. Imposition software shingles the pages during prepress." Read 20:44:49.
- **Imposition and file delivery (practice):** 4over4 asks for "single pages in reading order, not reader spreads ... One page per PDF page, page 1 first," and pairs pages by sheet (for 12 pages: 12 and 1, 2 and 11; 10 and 3, 4 and 9; 8 and 5, 6 and 7, with 6 and 7 the center spread, the only spread printed on one side of one sheet). The pairing for 12 pages is my arithmetic from 4over4's 16-page table, not a figure they print.
- **Paper weights (official):** GPO's Government Paper Specification Standards No. 13 (September 2019), read 20:42:06. JCP A60 Uncoated Text: 40, 50, 60, 70 and 80 lb (25 x 38 in basis), caliper 3.0, 3.9, 4.7, 5.5 and 6.3 mils, brightness target 88%, opacity at least 91% at 60 lb, 92% at 70 lb and 94% at 80 lb. JCP L23 Uncoated Cover: 50, 65, 80 and 100 lb (20 x 26 in basis), caliper 5.4, 7.5, 8.2 and 10.1 mils, brightness at least 88%. JCP L21 Smooth Cover goes to 130 lb (13.8 mils). 4over4 (practice) offers "70# uncoated text" for booklet insides.

### F6. Fonts

- **Every font file the guide uses and every static Inter file reads `fsType` 0x0000, installable embedding, no restriction**, by my script over the OS/2 table (`$RL/scripts/font_fstype.py`, run 20:40:28; output in `$RL/font_fstype_output.txt`). Files: the six WOFF2 files under `work/build/assets/fonts/` (Inter 4.001 variable, Inter Tight 3.004 at weight 800 only and not variable, Lora Italic 3.008 variable), and the 36 files in `/usr/share/fonts/opentype/inter/` (Inter and Inter Display 4.000, OpenType CFF, weights 100 to 900 with italics). License: SIL Open Font License, named in each file's license URL and in the `OFL.txt` beside each guide font.
- **PowerPoint:** Microsoft says fonts with Installable or Editable embeddability "can be embedded", and a font can't be embedded when "It's an unsupported type of font, such as Adobe PostScript Type 1 or Apple Advanced Typography" or its maker refuses permission. Read 20:45:07 and 20:45:19. So the OFL fonts are permitted. Whether PowerPoint embeds the CFF-based static Inter files in practice I have not tested; no PowerPoint is here.
- The guide's Inter Tight file holds weight 800 alone. A .pptx or print piece that needs another Inter Tight weight needs another file.

Still to come in the specifications file: Google Slides and Keynote on .pptx fonts, ECMA-376, a tent card's fold and score, and ADA 703.5.

### F8. Answers to the accessibility lead's Requests item 4 (posted 20:59 UTC)

Both sit in `work/research/20261201_Print-And-Slide-Specifications.md`, section 7 (rows "A slide title placed off the slide" and "Reading order of shapes on a slide", JSON ids `slides.title_off_slide` and `slides.reading_order`) and section 9 (JSON ids `print.ada_703_5` and `print.ada_216_1`).

- **Slide title off the slide:** Microsoft, "Make your PowerPoint presentations accessible to people with disabilities", read 20:57:58 at https://support.microsoft.com/en-us/office/make-your-powerpoint-presentations-accessible-to-people-with-disabilities-6f7772b2-2f33-4bd2-8ca7-dae3b2b3ef25: "having a unique, descriptive title on each slide, even if it isn't visible", and "You can position a title off the slide. That way, the slide has a title for accessibility". AL15a-10's first line holds.
- **Reading order of shapes:** the same page: "a screen reader reads the elements on a slide in the order they were added to the slide" and "Screen readers read the objects in the reverse of the order they are listed in the Selection Pane." Microsoft's Reading Order pane page (read 20:58:09, https://support.microsoft.com/en-us/office/863b5c1c-4f19-45ec-96e6-93a6457f5e1c): "Objects are listed in the order that the screen reader will read them in," and decorative objects are skipped in Slide Show. The order shapes were added is the shape tree's order, so AL15a-10's second line holds.
- **ADA 703.5, official text:** the Department of Justice's 2010 ADA Standards on ada.gov, read 20:57:59 at https://www.ada.gov/law-and-regs/design-standards/2010-stds/. My script `$RL/scripts/compare_703_5.py` (run 20:58:29) compared 703.5 there with the Access Board's copy word by word: the rules are the same. The only differences are one capital letter in a table heading and ada.gov repeating each height band's label on its second row. So the accessibility lead's reading of the Access Board page stands. 216.1's exception for temporary signs ("Temporary, 7 days or less, signs shall not be required to comply with 216.") reads the same on ada.gov.

### F7. What the figure check found (for the editor and the design director)

Posted 20:54 UTC. The full table, made by `$RL/scripts/figure_check.py` (run 20:53:12), goes in `work/research/20261201_Report-Figure-Check.md`.

- **Page 10's meeting:** November 4, 2026 is a Wednesday. The same page says the council meets on the first Tuesday, which is November 3, 2026. November 4, 2025 was a Tuesday, but that falls before the report's own date (October 2026). Read "Tuesday, November 3, 7:00 pm".
- **Handoff counts:** page 03 says 4 handoffs; page 06 draws 4 owners (3 handoffs between them) and 4 step captions; page 08's revised route has 3 recorded steps. Page 03 and page 08 disagree whichever way the editor counts.
- **Page 02's "The route to a hearing":** page 06 draws no hearing ("Question filed", "On the agenda", "Council meeting", "Decision published").
- **Page 11 says figures are "labeled as such in the colophon":** the word "illustrative" appears twice in the twelve pages, both on page 11, and the colophon lines carry none. No figure carries the label beside it.
- **Page 11 lists a counter log** (visits per open hour, residents served) for a figure no page shows.
- **Arithmetic:** 40 + 35 + 25 = 100 and 100 − 35 − 45 = 20 both hold; page 07's bars sit at 40, 35 and 25 percent of one scale.
- **Explainer headline:** "Closed primaries are the largest group." is wrong on V5's own bars (Open 18, Closed 15, Partly open 11, Top two or top four 6; sum 50).
- **Explainer against the official compilation:** the U.S. Election Assistance Commission's spreadsheet of state primary types (dated April 2024 by its path, linked from https://www.eac.gov/voters/primary-election-types, read 20:46:46 and 20:46:57) gives Closed 10 (plus D.C.), Partially Closed 9, Partially Open 4, Open to Unaffiliated 7, Open 15, Multi-Party 5. "Fifteen states do not" matches no official count: 10 states bar unaffiliated voters by law, and 9 more leave it to the parties.
- **Massachusetts:** true. M.G.L. c. 53, § 37 ("Party enrollment of voters") is real: the clerk asks an unenrolled voter "in which political party's primary he desires to vote", and the voter stays unenrolled. EAC lists Massachusetts as "Open to Unaffiliated" under §§ 37 and 38.
- **The explainer contradicts itself:** "H.4212 opens the primary to unenrolled voters" cannot be a Massachusetts change, since point 01 of the same page (and § 37) says unenrolled voters already choose a party ballot.
- **H.4212 is a real bill number** in the 194th General Court: "An Act authorizing the town of Lancaster to dissolve its animal control commission" (malegislature.gov, read 20:47:45). The invented open-primaries H.4212 reuses it.
- **Data slide:** its own line runs 52 to 28 from 2014 to 2024, a fall of 24 points in ten years, where the headline says twelve.
- **Flyer (poster):** November 6, 2026 is a Friday. The library's published hours are "M-Th 10 a.m. to 9 p.m., Fri – Sat 10 a.m. to 5 p.m., Sun 2-5pm", and meetings must leave 15 minutes before closing, so a 6:30 to 8:00 pm event fits Thursday, November 5, 2026 and cannot happen on the Friday. The address "69 West Emerson Street ~ Melrose MA ~ 02176" is the library's own; it has a "Meeting Room" (events say "Lower Level Meeting Room") and a "Trustees Room", and no "community room".
- **Letterhead:** "Chair Whitcomb" collides with no current legislator; the Election Laws chairs are John F. Keenan and Daniel J. Hunt. Room A-1 is a real State House hearing room.
- **Locked lines** on page 12, the slide cover and the letterhead match Master Brief section 3 exactly.
- **Data keys:** no report figure has a real source, so no key checks any of them. I used the Census key once, for place names (Lowell and Melrose are 2020 Census places in Massachusetts); it covers no figure. Congress.gov covers federal bills, not H.4212. The FEC API covers federal campaign finance, not primary turnout.

## Routine calls

- 15a-35 | The print profile for white uncoated stock is `GRACoL2013UNC_CRPC3.icc` (CGATS21-2-CRPC3), and no "coated only" flag is needed | The ICC registry publishes an uncoated GRACoL 2013 profile beside the coated CRPC6, for "matte uncoated type paper"
- 15a-36 | The 0.125 in bleed now rests on GPO Pub 300.6 instead of studio choice | GPO: "As a general rule, allow 1/8 inch minimum for any bleed."
- 15a-37 | Plan two PDFs for each printed piece: PDF/X-4 for press and a tagged PDF/UA file for screen | No source I read lets a PDF/X-4 file also claim PDF/UA; the PDF 2.0 route (PDF/X-6 with PDF/UA-2) came only through a search
- 15a-38 | State primary types checked against the EAC's official compilation and Massachusetts's own statute | NCSL refused my reader; the EAC spreadsheet cites each state's statute
- 15a-39 | The Census key used once, for Massachusetts place names | Place names fall in its scope; it covers no figure, and no report figure has a real source
- 15a-40 | Paper grades from GPO's Government Paper Specification Standards No. 13; printers' offerings marked practice | The U.S. government's own paper standard; no other official page gives grades
- 15a-41 | ADA 703.5 stated as a benchmark only, from ada.gov's official text | 216.1 exempts temporary signs, and the poster and tent are not permanent room or facility signs

## Done

- **5.1 item 1, the figure check:** `work/research/20261201_Report-Figure-Check.md`, 81 rows from `$RL/scripts/figure_check.py` (run 20:53:12 UTC), pasted in full, with 22 findings, the sources read, the data keys and a "Could not check" list. Summary in F7.
- **5.1 item 1, chapter 25's real-world claims:** the EAC compilation and M.G.L. c. 53, § 37 (true, real section); "Fifteen states" not supported; the explainer's headline wrong; H.4212 a real bill number this session; the library's address true, its hours rule out the Friday, no "community room"; the data slide's "twelve years" is ten. Kept apart: the "Could not check" list.
- **5.1 item 1, data keys:** recorded in the report, and per row in its "Data key" column.
- **5.1 item 2, print and slide specifications:** `work/research/20261201_Print-And-Slide-Specifications.md` and `.json`, 36 rows from one script (`$RL/scripts/build_specs.py`), with addresses, times read, status words and practice or studio choice marks. Paper sizes, bleed, margins, resolution, the booklet (added at the coordinator's request: page count, stitching, creep, imposition, paper weights), the tent, PDF standards, the profile, slides, fonts and the ADA benchmark. Summary in F1 to F6.
- **5.1 item 2, GRACoL profile:** downloaded into its own new folder, `$RL/downloads/gracol2013unc-crpc3/`, under terms that allow it. Path in F1.
- **5.1 item 2, fonts:** fsType read by script for 6 guide files and 36 static Inter files, all 0x0000. F6.
- **5.1 item 3, refusals:** iso.org, pdfa.org, helpx.adobe.com and ncsl.org refused my reader; each is recorded with its time, and I tried no other route.
- **Coordinator's request, section 7:** saddle stitching, creep, imposition and paper weights in F5 and section 3 of the specifications.
- **Accessibility lead's Requests item 4:** answered in F8, rows in sections 7 and 9 of the specifications.
- **Fix pass, editor's rows 15a-ED-3 and 15a-ED-4 (22:11 to 22:18 UTC):** in `work/research/20261201_Report-Figure-Check.md`, "Added at the fix pass". Definitions: Closed, Partially closed, Open to unaffiliated and Open agree with the EAC page (or, for Open to unaffiliated, which the EAC does not define, with Massachusetts, New Mexico and Louisiana law); Partially open and Multi-party get corrected wording. Changes since April 2024: New Mexico moved from Closed to Open to Unaffiliated (SB 16, Laws 2025 ch. 54, effective July 1, 2025); Louisiana's congressional primaries became closed party primaries open to "No Party" voters in 2026 (Act 1, 2024 First Extraordinary Session). No measure in Alaska (2024, 2026), Massachusetts (2026), Montana, Colorado or Idaho (2024) passed, read on official results; Nevada, South Dakota, Arizona and Pennsylvania rest on search results. Today's counts by `primary_counts_today.py` (22:17:27): Closed 9, Partially Closed 9, Partially Open 4, Open to Unaffiliated 8 (9 counting Louisiana), Open 15, Multi-Party 5 (4 counting Louisiana). New refusals: Ballotpedia (22:12:22), OSCN (22:13:16); palegis.us failed when the proxy's tunnel closed (22:16:42, 22:16:53).

## Requests

1. **Editor (Q15a-1 and Q15a-2):** the findings in F7 need words. Page 10's date reads "Tuesday, November 3" in 2026. The handoff count needs one number on pages 03, 06 and 08. Page 02's "The route to a hearing" names a step page 06 does not draw. Page 11's claim about the colophon is not true of V5. The counter-log source has no figure. The explainer's headline, its "Fifteen states" and its H.4212 move disagree with its own bars or with Massachusetts law. The data slide's "twelve years" is ten. The poster's date is a Friday the library closes at 5 p.m. (Thursday, November 5, 2026 fits), and the library has no "community room".
2. **Main session, for Dustin:** Q-01's invented bill H.4212 shares its number with a real Massachusetts bill this session (the Lancaster animal control commission). An Illustrative label beside it may not be enough for a reader who looks the number up. A number that is not live, or a bill placed in no named state, would avoid it. This is Dustin's call, since Q-01 named the bill.
3. **Main session:** if chat 15 wants the explainer to carry real counts in place of illustrative ones, the EAC spreadsheet dates from April 2024 and each state's law since then needs a check. That is a research task for chat 15.
4. **Main session, tools:** I installed nothing. fontTools and Python's brotli are absent; I read the WOFF2 files with Node's built-in Brotli. veraPDF is absent, so no PDF/X or PDF/UA claim can be validated here.

## Not fixed

| Code | Source | Where | What is wrong | Suggested fix | Why not made | Status |
|---|---|---|---|---|---|---|
| 15a-RL-1 | V5 report page 10 | "Tuesday, November 4, 7:00 pm" | A Wednesday in 2026; the page's own first Tuesday is November 3 | "Tuesday, November 3, 7:00 pm" | Words are the editor's | Reported to the editor |
| 15a-RL-2 | V5 report pages 03, 06, 08 | Handoff and step counts | 4 handoffs (03), 3 handoffs between 4 owners (06), 3 steps (08) | One count on all three pages | Words are the editor's | Reported to the editor |
| 15a-RL-3 | V5 report page 02 | "The route to a hearing" | Page 06 draws no hearing | Name page 06's route as drawn | Words are the editor's | Reported to the editor |
| 15a-RL-4 | V5 report page 11 | "labeled as such in the colophon" | No figure or colophon line carries the label | Labels beside each item (Q15a-1) and words that say so | Words are the editor's | Reported to the editor |
| 15a-RL-5 | V5 report page 11 | Counter-log source row | Listed for a figure no page shows | Drop the row or add the figure | Words are the editor's | Reported to the editor |
| 15a-RL-6 | V5 explainer | "Closed primaries are the largest group." | Open (18) is largest on its own bars, and on the EAC's counts | A headline from the bars it sits over | Words are the editor's; chart is the data lead's | Reported |
| 15a-RL-7 | V5 explainer | "Fifteen states do not." | No official count gives fifteen (EAC: 10, or 19 with party-decided states) | The EAC count with its source line, or a labeled illustrative figure | Words are the editor's | Reported to the editor |
| 15a-RL-8 | V5 explainer and letterhead | H.4212 | Contradicts point 01 (Massachusetts already lets unenrolled voters choose), and the number is a real 194th General Court bill | Dustin's call (Request 2) | Q-01 is Dustin's | Reported to the main session |
| 15a-RL-9 | V5 data slide | "fell 24 points in twelve years" | The line spans 2014 to 2024, ten years | "in ten years", or a series that spans twelve | Words are the editor's | Reported to the editor |
| 15a-RL-10 | V5 flyer (poster) | "Thursday, November 6" | A Friday in 2026; the library closes at 5 p.m. on Fridays | "Thursday, November 5" | Words are the editor's | Reported to the editor |
| 15a-RL-11 | V5 flyer (poster) | "community room" | The library has a "Meeting Room" (events: "Lower Level Meeting Room") and a "Trustees Room" | The library's own room name, labeled with the invented event | Words are the editor's | Reported to the editor |
| 15a-RL-12 | Specifications | One PDF for press and screen | Unverified: pdfa.org refused, and no validator is installed | Two files, or validate PDF/X-6 with PDF/UA-2 once a tool is approved | Installing needs the main session | Open |
| 15a-RL-13 | Specifications | Inter Tight in Google Slides | Unverified: needs a signed-in Google account | Check in Slides, or embed the fonts and test | No account here | Open |

## Tested

- `$RL/scripts/font_fstype.py` over 42 font files, 20:40:28 UTC: all fsType 0x0000.
- `$RL/scripts/icc_info.py` and `icc_white_and_transform.py` on the downloaded profile, 20:41:07 and 20:45:34 UTC: ICC v4.2 CMYK output profile, four intents, paper white L* 95.04, a* 0.99, b* −4.03; sRGB to profile transforms build.
- `$RL/scripts/figure_check.py`, 20:53:12 UTC: 81 rows, every verdict computed; the Census API call inside it returned HTTP 200 at 20:52:09.
- `$RL/scripts/ada_benchmark.py`, 20:55:36 UTC: Table 703.5.5 against Inter's cap height.
- `$RL/scripts/compare_703_5.py`, 20:58:29 UTC: ada.gov and Access Board texts of 703.5 match in their rules.
- `$RL/scripts/build_specs.py`, 20:58:47 UTC (rebuilt after the id fix): 36 rows to the JSON and the Markdown tables; the JSON parses.
- A scan of my three files for em dashes and the listed intensifiers and corporate verbs, 21:00 UTC: no hits.

## Not tested

- The FEC and Congress.gov keys (the main session's 20:19:14 test stands); no source in scope for them.
- Any state primary statute other than Massachusetts's.
- PDF/X-4 or PDF/UA conformance of any file (no validator; none built in this chat).
- PowerPoint, Keynote or Google Slides with our fonts (none available here).
- Whether oathandaction.org is registered (the proxy returned 502 at 20:52:31).
- Any color conversion of brand values (the design director's step).
