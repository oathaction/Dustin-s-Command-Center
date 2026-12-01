# Print and slide specifications for chapters 24 and 25

Research lead, chat 15a, December 1, 2026. These are the sizes, bleeds, paper, binding, PDF standards, print color, slide and font facts that chapters 24 and 25 build to, read from official pages first on December 1, 2026 between 20:40 and 20:59 UTC (times from `date -u`). The same rows sit in `work/research/20261201_Print-And-Slide-Specifications.json` for scripts; both files come from one script, `$RL/scripts/build_specs.py`, so their rows match. `$RL` is the research lead's scratch folder, `/tmp/claude-0/-home-user-Dustin-s-Command-Center/c84eb5c8-0382-5543-85b1-cf4212ae6b19/scratchpad/c15a/research-lead`, where every page read is saved under `pages/` and every download under `downloads/`, each in its own folder.

This file adds to the shared platform file, `work/research/20261121_Platform-Specifications.md`, whose sections 9 and 10 it extends and which it leaves untouched. Its columns and status words are the platform file's:

- **read**: the official page's own text was downloaded on December 1, 2026 and read.
- **search-result**: the official page refused an automated reader, so the figure comes from what a search showed for that official address.
- **not-found**: no official page states the figure. Where the studio sets it, the row says "(studio choice)".
- **measured**: no page states the figure; the studio read it from the file by script on December 1, 2026.

Two marks sit beside the status. "(practice)" means a printer's published guide states the figure and no official page governs it. "(studio choice)" means the studio sets it. Each row's Checked cell gives the date and the time or times its sources were read.

Official here means the standard's owner, a U.S. government publication (the Government Publishing Office, the Army's Engineer Research and Development Center, the National Park Service, the Library of Congress, the Department of Justice, the U.S. Access Board), or a software maker on its own product (Microsoft, Apple, Google, Ecma for the .pptx format).

## What changes against the platform file

- **Bleed:** the platform file's 0.125 in was the studio's choice. GPO now states it: "As a general rule, allow 1/8 inch minimum for any bleed." The figure stays; its basis moves from studio choice to an official page.
- **Paper sizes:** the platform file's Letter, 11 x 17 in and 24 x 36 in sizes rested on the Gate 3 report. Each now has an official page (ERDC for ANSI A and B, the National Park Service for ARCH D).
- **The table sign** is now a tent: one 11 x 17 in sheet folded to stand at 11 x 8.5 in (Q15a-3).
- **New:** the saddle-stitched report booklet, paper grades, the PDF standards, the print color profile, slide export and fonts, and the ADA benchmark for type by viewing distance.
- PowerPoint's widescreen page, 13.333 x 7.5 in, read again today: unchanged.

## For the design director, in one place

- **Profile:** `$RL/downloads/gracol2013unc-crpc3/GRACoL2013UNC_CRPC3.icc`, the GRACoL 2013 uncoated profile (CGATS21-2-CRPC3), from the ICC registry. Its terms allow use and embedding and forbid altering it. Load it with `python3 -I` from a script outside its folder.
- **Bleed:** 0.125 in on every side of every piece (GPO).
- **Press PDF:** PDF/X-4 (ISO 15930-7:2010) with the profile as its output intent, TrimBox at trim and BleedBox at trim plus 0.125 in. A tagged PDF/UA file for screen beside it; no source I read lets one PDF/X-4 file also claim PDF/UA.
- **Booklet:** twelve pages are three 11 x 17 in sheets, two wire stitches in the fold, trimmed three sides. Send single pages in reading order; the printer imposes and shingles. Creep for three sheets of 70 lb text is about 0.011 in, inside a 0.25 in live area.
- **Paper (official grades):** uncoated text JCP A60, 40 to 80 lb; uncoated cover JCP L23, 50 to 100 lb (JCP L21 smooth cover to 130 lb).
- **Images:** 300 pixels per inch at printed size (GPO).
- **Fonts:** every guide font and every static Inter file reads fsType 0x0000, installable, under the SIL Open Font License. The guide's Inter Tight file holds weight 800 only.

## The rows

### 1. Paper sizes

| Application | Size | Ratio | Type | Limit | Safe area or crop | Smallest shown | Source page | Checked | Status |
|---|---|---|---|---|---|---|---|---|---|
| Report page, one-page explainer, letterhead: US Letter, ANSI A | 8.5 x 11.0 in trim; 8.75 x 11.25 in with bleed | 17:22 | pdf | Not stated | Bleed 0.125 in each side (GPO, section 2) | Not stated | https://www.wbdg.org/FFC/AECCAD/ERDC_ITL_SR_23_1_2023.pdf | 2026-12-01 20:43:57 UTC | read |
| Booklet press sheet and tent sheet: 11 x 17 in, ANSI B | 11.0 x 17.0 in | 11:17 | pdf | Not stated | Bleed 0.125 in each side of each trimmed page (GPO, section 2) | Not stated | https://www.wbdg.org/FFC/AECCAD/ERDC_ITL_SR_23_1_2023.pdf | 2026-12-01 20:43:57 UTC | read |
| Event poster: 24 x 36 in, ARCH D | 24 x 36 in trim; 24.25 x 36.25 in with bleed | 2:3 | pdf | Not stated | Bleed 0.125 in each side (GPO, section 2) | Not stated | https://www.nps.gov/subjects/heritagedocumentation/upload/HABS-Guidelines-Measured-Drawings_508.pdf | 2026-12-01 20:44:15 UTC | read |

Notes:

- `print.letter`: U.S. Army Engineer Research and Development Center, A/E/C Graphics Standard Release 2.2 (ERDC/ITL SR-23-1, August 2023), Table 2-1: "A 8.5 x 11.0". ASME Y14.1 owns the size; its free preview holds only the contents (read 20:43:39).
- `print.tabloid`: ERDC/ITL SR-23-1, Table 2-1: "B 11.0 x 17.0". The booklet sheet folds to two Letter pages; the tent sheet folds to two 11 x 8.5 in faces.
- `print.poster`: National Park Service, Historic American Buildings Survey Drawing Guidelines, 5.1.1: "24" x 36" (Arch D)", usable drawing area 21 3/4" x 32" for HABS sheets (their own border, not ours).

### 2. Bleed, margins and image resolution

| Application | Size | Ratio | Type | Limit | Safe area or crop | Smallest shown | Source page | Checked | Status |
|---|---|---|---|---|---|---|---|---|---|
| Bleed on every print piece | 0.125 in each side, minimum |  | pdf | Not stated | Art that runs off the page extends 0.125 in past the trim | Not stated | https://www.gpo.gov/docs/default-source/forms-standards-pdf-files/gpo_publishing_guidelines.pdf | 2026-12-01 20:41:27 UTC | read |
| Text margins on a bound page (benchmark) | 0.5 in minimum at head, bind and outside edge |  | pdf | Not stated | Head, bind and outside edge 0.5 in | Not stated | https://www.gpo.gov/docs/default-source/contract-pricing/contract-pricing/washington-dc/ab0242s.pdf | 2026-12-01 20:44:26 UTC | read |
| Live area and folio position in a stitched booklet (practice) | 0.25 in inside trim; folios 0.375 in from trim (practice) |  | pdf | Not stated | Live content 0.25 in inside the trim; fore edge 0.375 in above about 32 pages | Not stated | https://www.4over4.com/guide/booklet-page-counts-multiples-of-four-and-creep-explained (read as https://www.4over4.com/.well-known/okf/guide/booklet-page-counts-multiples-of-four-and-creep-explained.md) | 2026-12-01 20:44:49 UTC | read (practice) |
| Photograph resolution at printed size | 300 pixels per inch at a 1 to 1 input to output ratio |  | pdf | Not stated | Not stated | Not stated | https://www.gpo.gov/docs/default-source/forms-standards-pdf-files/gpo_publishing_guidelines.pdf | 2026-12-01 20:41:27 UTC | read |

Notes:

- `print.bleed`: GPO Publishing Guidelines, GPO Pub 300.6, April 2015, page 11: "Bleeds should be provided by the originator ... As a general rule, allow 1/8 inch minimum for any bleed." A PDF/X file carries the trim as its TrimBox and the bleed as its BleedBox outside it (Library of Congress, fdd000124).
- `print.margin_benchmark`: One GPO term contract (Program 242-S, Smithsonian series): "Text pages will require a minimum 1/2" margin on the head, bind and outside edge, unless otherwise indicated." A contract term, used here as a benchmark; it does not bind our pieces.
- `print.live_area_practice`: 4over4, a U.S. trade printer: "Run backgrounds 0.125 inch past the trim, keep live content 0.25 inch inside it, and above 32 pages give the fore edge 0.375 inch, the same distance to use for page numbers on any booklet." A printer's guide, not an official page.
- `print.image_resolution`: GPO Pub 300.6, page 7: "Scan all images at a resolution of 300 pixels per inch." Doubling the printed size doubles the input (600 ppi). A full-bleed Letter image needs 2,625 x 3,375 px; a full-bleed 24 x 36 in poster image 7,275 x 10,875 px at the same rate.

### 3. The twelve-page report as a saddle-stitched booklet

| Application | Size | Ratio | Type | Limit | Safe area or crop | Smallest shown | Source page | Checked | Status |
|---|---|---|---|---|---|---|---|---|---|
| Saddle-stitched report: twelve pages, three 11 x 17 in sheets folded to Letter | 12 pages = 3 sheets x 4 pages | 17:22 | pdf | Page count divisible by four; saddle stitch generally to 96 pages | Not stated | Not stated | https://www.gpo.gov/docs/default-source/forms-standards-pdf-files/sf-1_instructions.pdf | 2026-12-01 20:41:56 UTC | read |
| Stitching and trim | Two wire stitches in the spine fold; trim three sides |  | pdf | Complete 4-page signatures; no single leaves on a stub | Not stated | Not stated | https://www.gpo.gov/docs/default-source/contract-pricing/contract-pricing/washington-dc/ab0520s.pdf ; https://www.gpo.gov/docs/default-source/contract-pricing/contract-pricing/washington-dc/ab0242s.pdf | 2026-12-01 20:44:26 UTC | read |
| Creep (shingling) for three nested sheets | About 0.011 in at the center spread on 70 lb uncoated text (practice estimate) |  | pdf | Not stated | Keep live content and folios clear of the fore edge by the live-area figures above | Not stated | https://www.gpo.gov/docs/default-source/contract-pricing/contract-pricing/washington-dc/ab0242s.pdf ; https://www.4over4.com/guide/booklet-page-counts-multiples-of-four-and-creep-explained (read as https://www.4over4.com/.well-known/okf/guide/booklet-page-counts-multiples-of-four-and-creep-explained.md) | 2026-12-01 20:44:26, 20:44:49 UTC | read (practice) |
| Imposition and file delivery | Single Letter pages in reading order, page 1 first (practice) |  | pdf | Not stated | Not stated | Not stated | https://www.4over4.com/guide/booklet-page-counts-multiples-of-four-and-creep-explained (read as https://www.4over4.com/.well-known/okf/guide/booklet-page-counts-multiples-of-four-and-creep-explained.md) | 2026-12-01 20:44:49 UTC | read (practice) |
| Single-sheet PDF for office printers, beside the press file | 8.5 x 11 in pages, no bleed, no crop marks (studio choice) | 17:22 | pdf | Not stated | Studio choice: keep all content inside the press file's live area, since office printers do not print to the edge | Not stated | Brief section 7, item 3 | 2026-12-01  | not-found (studio choice) |
| Text stock: uncoated text, official grades | 40, 50, 60, 70, 80 lb (25 x 38 in basis); caliper 3.0, 3.9, 4.7, 5.5, 6.3 mils |  | paper | Brightness target 88%; opacity at least 91% (60 lb), 92% (70 lb), 94% (80 lb) | Not stated | Not stated | https://www.gpo.gov/docs/default-source/forms-and-standards-files-for-vendors/vol_13.pdf | 2026-12-01 20:42:06 UTC | read |
| Cover stock: uncoated cover, official grades | JCP L23: 50, 65, 80, 100 lb (20 x 26 in basis); JCP L21 smooth to 130 lb |  | paper | L23 brightness at least 88%; caliper 5.4, 7.5, 8.2, 10.1 mils; L21 130 lb 13.8 mils | Not stated | Not stated | https://www.gpo.gov/docs/default-source/forms-and-standards-files-for-vendors/vol_13.pdf | 2026-12-01 20:42:06 UTC | read |

Notes:

- `print.booklet_page_count`: GPO SF-1 instructions: "Page counts for saddle-stitched products must be divisible by four." and "Generally, publications through 96 pages are saddle stitched." The cover is pages 1, 2, 11 and 12, on the outer sheet (self cover) or on a heavier cover sheet.
- `print.booklet_stitch`: GPO Programs 520-S and 242-S: "Saddle-wire stitch in two places and trim three sides. Each product must contain complete 4-page signature after trimming. Single leaves connected with a lip (i.e., binding stub) to left or right side of stitches will not be allowed." No page I read gives the stitch positions along the spine; the binder sets them.
- `print.booklet_creep`: GPO 242-S: "For large page counts, especially with saddle-stitch binding, contractor is required to maintain margins and prevent page creep." 4over4 (practice): creep is about (sheets minus one) x caliper, and "Do not build creep compensation into your file. Imposition software shingles the pages during prepress." Our arithmetic: (3 - 1) x 0.0055 in (GPO JCP A60, 70 lb) = 0.011 in.
- `print.booklet_imposition`: 4over4: "Supply single pages in reading order, not reader spreads ... One page per PDF page, page 1 first, blanks included." Pages on one sheet side add to the total plus one; for twelve pages the printer pairs 12 with 1, 2 with 11 (sheet 1), 10 with 3, 4 with 9 (sheet 2), 8 with 5, 6 with 7 (sheet 3). Pages 6 and 7 are the only spread printed on one side of one sheet, so art can cross the gutter there without a step. Spreads for screen are a separate file.
- `print.office_pdf`: No official page governs an office-printer file. I read no printer's figure for the unprintable edge of office printers, so none is given.
- `print.paper_text`: GPO, Government Paper Specification Standards No. 13, September 2019, JCP A60 Uncoated Text: "For face and back multicolor offset printing of books, pamphlets ..." 4over4 (practice) offers "70# uncoated text" for booklet insides (read 20:44:49).
- `print.paper_cover`: GPO Standards No. 13: JCP L23 Uncoated Cover, "For high quality multicolor face and back offset printing of brochures, programs, covers for books". JCP L21 Smooth and Embossed Cover runs 65, 80, 100 and 130 lb. Text and cover use different basis sizes, so 80 lb text and 80 lb cover differ in thickness (6.3 and 8.2 mils).

### 4. The table tent

| Application | Size | Ratio | Type | Limit | Safe area or crop | Smallest shown | Source page | Checked | Status |
|---|---|---|---|---|---|---|---|---|---|
| Table tent: one 11 x 17 in sheet scored and folded to stand at 11 x 8.5 in, a face on each side | 11 x 17 in flat; two faces of 11 x 8.5 in | 11:17 flat | pdf | Not stated | Fold on the 8.5 in line; the far face is set rotated 180 degrees on the flat sheet so both faces stand upright (geometry) | Not stated | https://www.4over4.com/faqs/table-tents/how-do-i-set-up-my-table-tent-file-for-printing | 2026-12-01 20:55:01 UTC | read (practice) |

Notes:

- `print.tent`: 4over4 (practice): "build the file in CMYK", "use 300 DPI", bleed "by the amount your template specifies", a safe zone, and "Scored fold: account for the fold line so your design reads correctly on each panel." It gives no score width or fold allowance. Q15a-3 sets the format.

### 5. PDF standards

| Application | Size | Ratio | Type | Limit | Safe area or crop | Smallest shown | Source page | Checked | Status |
|---|---|---|---|---|---|---|---|---|---|
| Press file: PDF/X-4 | ISO 15930-7:2010, PDF 1.6 |  | pdf | Output intent required (the ICC profile, section 6); transparency allowed; XMP metadata stream required | TrimBox and BleedBox set | Not stated | https://www.loc.gov/preservation/digital/formats/fdd/fdd000124.shtml | 2026-12-01 20:43:10 UTC | read |
| Press file, older printers: PDF/X-1a | ISO 15930-1 and ISO 15930-4 |  | pdf | CMYK and spot color only; no transparency | TrimBox and BleedBox set | Not stated | https://www.loc.gov/preservation/digital/formats/fdd/fdd000124.shtml | 2026-12-01 20:43:10 UTC | read |
| Accessible file: PDF/UA | PDF/UA-1, ISO 14289-1:2014 (PDF 1.7); PDF/UA-2, ISO 14289-2:2024 (PDF 2.0) |  | pdf | Tagged structure; see the accessibility lead's rulings | Not stated | Not stated | https://www.loc.gov/preservation/digital/formats/fdd/fdd000350.shtml | 2026-12-01 20:43:10 UTC | read |
| Archive file: PDF/A (named in V5's anatomy) | ISO 19005; PDF/A-2 and -3 on PDF 1.7, PDF/A-4 on PDF 2.0 |  | pdf | Not stated | Not stated | Not stated | https://www.loc.gov/preservation/digital/formats/fdd/fdd000318.shtml ; https://www.loc.gov/preservation/digital/formats/fdd/fdd000350.shtml | 2026-12-01 20:43:11, 20:43:10 UTC | read |
| One file for press and screen? | Two files: PDF/X-4 for press, tagged PDF/UA for screen (studio reading) |  | pdf | Not stated | Not stated | Not stated | https://www.loc.gov/preservation/digital/formats/fdd/fdd000124.shtml ; https://pdfa.org/realigning-pdf-a-and-pdf-x/ | 2026-12-01 20:43:10, 20:42:50 UTC | search-result (studio choice) |

Notes:

- `print.pdf_x4`: Library of Congress, Sustainability of Digital Formats, PDF/X family (fdd000124): "PDF/X-4: Specified in ISO 15930-7:2010", "Permits transparency", "PDF/X-4 files require an XMP-based document metadata stream instead." iso.org refused my reader (403, "Just a moment...", 20:42:49).
- `print.pdf_x1a`: Library of Congress fdd000124: PDF/X-1a "only supports CMYK workflows"; PDF/X-1a:2001 "remains widely used, despite the fact that PDF/X-4 is judged as superior by many experts, because it supports transparency."
- `print.pdf_ua`: Library of Congress fdd000350. It says the PDF Association offers ISO 14289-1, ISO 14289-2 and ISO TS 32005 as a free download. The PDF Association's pages refused my reader (403, 20:42:50).
- `print.pdf_a`: Library of Congress fdd000350: "files that conform to PDF/UA in addition to PDF/A are considered a preferred format for page-oriented content by the Library of Congress"; fdd000124: "a PDF file can generally conform to both PDF/A and PDF/X".
- `print.pdf_one_file`: Library of Congress fdd000124 (read): "PDF/X does not have specific accessibility features." PDF Association (refused my reader; a search of pdfa.org showed): "it will soon be easier than ever to ensure that a single PDF 2.0 document simultaneously conforms to PDF/A-4, PDF/X-6, and PDF/UA-2." That route rests on PDF 2.0 (PDF/X-6 with PDF/UA-2), not PDF/X-4. No source I read says one PDF/X-4 file can also claim PDF/UA.

### 6. Print color

| Application | Size | Ratio | Type | Limit | Safe area or crop | Smallest shown | Source page | Checked | Status |
|---|---|---|---|---|---|---|---|---|---|
| CMYK profile for white uncoated stock (Q15a-4) | GRACoL2013UNC_CRPC3.icc |  | icc | Total ink 280%; GCR Medium+; maximum black 100%; TVI C 19, M 19.1, Y 19, K 22.1 at 50% | Paper white L* 95.04, a* 0.99, b* -4.03 (D50), read from the file by script | Not stated | https://registry.color.org/profile-registry/GRACoL2013UNC_CRPC3 ; https://registry.color.org/profile-registry/profiles/GRACoL2013UNC_CRPC3.icc ; https://registry.color.org/cmyk-registry/cgats21-2-crpc3 | 2026-12-01 20:40:46, 20:40:56, 20:40:56 UTC | read |
| CMYK profile for coated stock, for comparison | GRACoL2013_CRPC6.icc |  | icc | Total ink 320%; GCR Medium+; maximum black 100%; TVI CMY 16%, K 19.1% | Not stated | Not stated | https://registry.color.org/profile-registry/ ; https://registry.color.org/cmyk-registry/cgats21-2-crpc6 | 2026-12-01 20:40:35, 20:41:07 UTC | read |

Notes:

- `print.color_profile`: ICC Profile Registry. Provider Idealliance; copyright X-Rite. Condition CGATS21-2-CRPC3, "Universal PremUncoated, Utility printing on a matte uncoated type paper", ISO DIS 15339-2:2013 and CGATS.21-2. Terms (registry): "may be used, embedded, exchanged, and shared without restriction. It may not be altered, or sold without written permission of IDEAlliance." Downloaded to the research lead's scratch (SHA-256 0c0d5b0893c6637244a1d47108e50046c7e570c296dcf639aaa04ce2f884265c). ICC v4.2, all four rendering intents.
- `print.color_profile_coated`: CRPC6 is "Universal PremCoated, Large gamut (typically commercial) printing". Not downloaded; Q15a-4 names white uncoated stock.

### 7. Slides

| Application | Size | Ratio | Type | Limit | Safe area or crop | Smallest shown | Source page | Checked | Status |
|---|---|---|---|---|---|---|---|---|---|
| Slide (cover, content, data) | 1,920 x 1,080 px (studio choice) | 16:9 | pdf, png, pptx | Not stated | Not stated | Not stated | Gate 3 report, section 10, P4-2 (G3-08) | 2026-12-01  | not-found (studio choice) |
| PowerPoint widescreen page | 13.333 x 7.5 in | 16:9 | pptx | Not stated | Not stated | Not stated | https://support.microsoft.com/en-us/office/change-the-size-of-your-slides-040a811c-be43-40b9-8d04-0de5ed79987e | 2026-12-01 20:45:06 UTC | read |
| Export a slide as PNG at 1920 x 1080 | Width and height entered at export | 16:9 | png | Not stated | Not stated | Not stated | https://support.microsoft.com/en-us/powerpoint/save-a-slide-as-an-image-or-as-a-separate-presentation-file | 2026-12-01 20:54:13 UTC | read |
| Embedding fonts in a .pptx | File > Options > Save > Embed fonts in the file |  | pptx | Installable or Editable fonts embed; Preview/Print embed for viewing only; Restricted fonts do not | Not stated | Not stated | https://support.microsoft.com/en-us/office/benefits-of-embedding-custom-fonts-cb3982aa-ea76-4323-b008-86670f222dbc ; https://support.microsoft.com/en-us/office/2ba26947-5d18-4eb3-b5a9-67a58629e1b8 | 2026-12-01 20:45:07, 20:45:19 UTC | read |
| Opening the .pptx in Keynote on Mac | Keynote opens .pptx and .ppt |  | pptx | Missing fonts: notification, then Format > Font > Replace Fonts | Not stated | Not stated | https://support.apple.com/guide/keynote/open-or-close-a-presentation-tan72232b56/mac ; https://support.apple.com/guide/keynote/change-the-font-or-font-size-tane1c9a464f/mac | 2026-12-01 20:54:35, 20:54:15 UTC | read |
| Opening the .pptx in Google Slides | Open with Google Slides from Drive |  | pptx | Not stated | Not stated | Not stated | https://support.google.com/docs/answer/9310378?hl=en | 2026-12-01 20:54:36 UTC | read |
| Inter, Inter Tight and Lora in Google Fonts | All three served by the Google Fonts API |  | css | Not stated | Not stated | Not stated | https://fonts.googleapis.com/css2?family=Inter+Tight:wght@800&family=Inter&family=Lora:ital@1&display=swap | 2026-12-01 20:54:36 UTC | read |
| The .pptx file format | ECMA-376 Office Open XML, 5th edition, December 2021 |  | pptx | Not stated | Not stated | Not stated | https://ecma-international.org/publications-and-standards/standards/ecma-376/ | 2026-12-01 20:54:17 UTC | read |
| A slide title placed off the slide (for AL15a-10) | Title kept in the title placeholder, positioned outside the slide | 16:9 | pptx | Not stated | Off the visible slide | Not stated | https://support.microsoft.com/en-us/office/make-your-powerpoint-presentations-accessible-to-people-with-disabilities-6f7772b2-2f33-4bd2-8ca7-dae3b2b3ef25 | 2026-12-01 20:57:58 UTC | read |
| Reading order of shapes on a slide (for AL15a-10) | Screen readers follow the order shapes were added; set it in the Reading Order pane or the Selection Pane | 16:9 | pptx | Not stated | Not stated | Not stated | https://support.microsoft.com/en-us/office/make-your-powerpoint-presentations-accessible-to-people-with-disabilities-6f7772b2-2f33-4bd2-8ca7-dae3b2b3ef25 ; https://support.microsoft.com/en-us/office/863b5c1c-4f19-45ec-96e6-93a6457f5e1c | 2026-12-01 20:57:58, 20:58:09 UTC | read |

Notes:

- `slides.layout`: Unchanged from the platform file. 1920 x 1080 px is PowerPoint's widescreen page at 144 px an inch.
- `slides.powerpoint`: Microsoft: "Widescreen sets it to 13.333 in x 7.5 in." and "The 16:9 widescreen setting is the default value for new presentations you create." Checked again December 1, 2026; unchanged from November 21.
- `slides.png_export`: Microsoft: "You may also enter a size for your slide image in the Width and Height boxes." The page does not name a largest size. The older address for this page returned 404 (20:45:08).
- `slides.font_embedding`: Microsoft: a font cannot be embedded when "It's an unsupported type of font, such as Adobe PostScript Type 1 or Apple Advanced Typography (AAT)" or its maker refuses permission. Options: "Embed only the characters used in the presentation" or "Embed all characters (best for editing by other people)". Our fonts read fsType 0x0000 (section 8). Whether PowerPoint embeds the CFF-based static Inter files in practice is not tested here.
- `slides.keynote`: Apple: "You can open and edit Microsoft PowerPoint presentations (files with a .pptx or .ppt filename extension) in Keynote". "When you open a presentation that uses fonts not installed on your computer, a missing font notification appears briefly". A replacement stays after the missing font is installed, "until you replace it with the font you installed." Apple's pages do not say whether Keynote reads fonts embedded in a .pptx.
- `slides.google_slides`: Google: "In Drive, double-click a PowerPoint file." The page states nothing about embedded fonts. Google's fonts help (read 20:54:47) says "In some languages, you can add new fonts to your font list" through "More fonts", and names no list.
- `slides.google_fonts`: fonts.googleapis.com returned @font-face rules for "Inter Tight", "Inter" and "Lora". Whether Google Slides' "More fonts" list offers each family I could not check: it needs a signed-in Google account, and no Google page I read lists the families.
- `slides.pptx_standard`: Ecma: "ECMA-376 Office Open XML file formats 5th edition, December 2021. This Standard defines Office Open XML's vocabularies and document representation and packaging." and "ECMA-376 contains 4 parts but only part 2 has been adopted in the last edition of the Standard."
- `slides.title_off_slide`: Microsoft, "Make your PowerPoint presentations accessible to people with disabilities": "Give every slide a unique title." "One simple step towards inclusivity is having a unique, descriptive title on each slide, even if it isn't visible." Under "Hide a slide title": "You can position a title off the slide. That way, the slide has a title for accessibility, but you save space on the slide for other content." It points to "Title a slide", section "Put a title on a slide, but make the title invisible", and to the slide master for hiding many titles. Confirms AL15a-10's first line.
- `slides.reading_order`: Microsoft: "a screen reader reads the elements on a slide in the order they were added to the slide" and "Screen readers read the objects in the reverse of the order they are listed in the Selection Pane." The Reading Order pane page: "Objects are listed in the order that the screen reader will read them in." and "Screen readers skip over the decorative objects when reading in Slide Show mode." The order objects were added is the order of shapes in the slide's shape tree, so AL15a-10's second line holds. The saved page text does not show which platform tab carries the Selection Pane line.

### 8. Fonts

| Application | Size | Ratio | Type | Limit | Safe area or crop | Smallest shown | Source page | Checked | Status |
|---|---|---|---|---|---|---|---|---|---|
| The guide's six WOFF2 files (Inter 4.001 variable, Inter Tight 3.004 at 800 only, Lora Italic 3.008 variable) | fsType 0x0000 |  | woff2 | Installable embedding: no restriction | Not stated | Not stated | work/build/assets/fonts/*/*.woff2, OS/2 table read by script | 2026-12-01 20:40:28 UTC | measured |
| Static Inter and Inter Display, /usr/share/fonts/opentype/inter/ (36 files, DR-344) | fsType 0x0000 |  | otf | Installable embedding: no restriction | Not stated | Not stated | /usr/share/fonts/opentype/inter/*.otf, OS/2 table read by script | 2026-12-01 20:40:28 UTC | measured |

Notes:

- `fonts.guide_woff2`: Read by $RL/scripts/font_fstype.py (struct over the sfnt directory; Brotli by Node's built-in zlib; nothing installed). License: SIL Open Font License, in each file's name table and in OFL.txt beside each font. Inter Tight's file holds weight 800 alone and is not variable.
- `fonts.inter_static`: Version 4.000, OpenType with CFF outlines, weights 100 to 900 with italics. License URL in the name table: http://scripts.sil.org/OFL. Cap height 1490 of 2048 units (0.7275 em) in Inter and Inter Tight alike (ada_benchmark.py, 20:55:36).

### 9. Type size by viewing distance (benchmark)

| Application | Size | Ratio | Type | Limit | Safe area or crop | Smallest shown | Source page | Checked | Status |
|---|---|---|---|---|---|---|---|---|---|
| Minimum letter height by viewing distance (benchmark for the poster and the tent) | Uppercase I: 5/8 in under 72 in away, plus 1/8 in a foot beyond (baseline 40 to 70 in); 2 in under 180 in, plus 1/8 in a foot (70 to 120 in); 3 in under 21 ft, plus 1/8 in a foot (above 120 in) |  | print | Benchmark only | Characters 40 in minimum above the floor (703.5.6) | Not stated | https://www.ada.gov/law-and-regs/design-standards/2010-stds/ ; https://www.access-board.gov/ada/chapter/ch07/ | 2026-12-01 20:57:59, 20:53:48 UTC | read |
| Why the benchmark does not bind the poster or the tent | Temporary signs of seven days or less are exempt |  | print | Not stated | Not stated | Not stated | https://www.ada.gov/law-and-regs/design-standards/2010-stds/ ; https://www.access-board.gov/ada/chapter/ch02/ | 2026-12-01 20:57:59, 20:53:56 UTC | read |

Notes:

- `print.ada_703_5`: 2010 ADA Standards for Accessible Design, 703.5.5 and Table 703.5.5, from the Department of Justice's official text on ada.gov (governs), with the U.S. Access Board's copy. compare_703_5.py (20:58:29) found the two texts of 703.5 the same word for word except one capital letter in a table heading ("From"/"from") and ada.gov repeating each band's height label on its second row. Also 703.5.7 stroke 10 to 30 percent of the I height, 703.5.8 letter spacing 10 to 35 percent, 703.5.9 baselines 135 to 170 percent, 703.5.3 no italic or decorative forms.
- `print.ada_216_1`: 2010 ADA Standards, 216.1, exception, the same on ada.gov and the Access Board page: "Temporary, 7 days or less, signs shall not be required to comply with 216." Section 216 covers signs for permanent rooms and spaces, directions and information about a site's facilities. An event poster and a sign-in tent are neither, so 703.5 serves only as a benchmark.

### The ADA benchmark worked out for our type

`$RL/scripts/ada_benchmark.py`, run 20:55:36 UTC, applies Table 703.5.5 and turns each minimum letter height into a font size with Inter's and Inter Tight's own cap height (1,490 of 2,048 units, 0.7275 em, read from each file's OS/2 table). The poster and tent settings are examples, not measured rooms. Its output:

| Piece and setting | Baseline height | Viewing distance | Minimum cap height (in) | Cap height (pt) | Inter Tight 800 size (pt) | Inter 400 size (pt) |
|---|---|---|---|---|---|---|
| Poster on an easel or wall | 48 in | 6 ft | 0.625 | 45.0 | 61.9 | 61.9 |
| Poster on an easel or wall | 48 in | 10 ft | 1.125 | 81.0 | 111.3 | 111.3 |
| Poster on an easel or wall | 60 in | 15 ft | 1.750 | 126.0 | 173.2 | 173.2 |
| Poster on an easel or wall | 60 in | 20 ft | 2.375 | 171.0 | 235.0 | 235.0 |
| Poster headline above 70 in | 72 in | 20 ft | 2.625 | 189.0 | 259.8 | 259.8 |
| Tent on a table (baseline below 40 in, outside 703.5.6; read as if at 40 in) | 40 in | 3 ft | 0.625 | 45.0 | 61.9 | 61.9 |
| Tent on a table (read as if at 40 in) | 40 in | 6 ft | 0.625 | 45.0 | 61.9 | 61.9 |
| Tent on a table (read as if at 40 in) | 40 in | 10 ft | 1.125 | 81.0 | 111.3 | 111.3 |

A tent stands on a table, so its letters sit below the 40 in floor of 703.5.6, and 216.1 exempts temporary signs. The rows above are a benchmark for a sign read across a room, never a requirement.

## Could not verify

- **Whether one PDF can meet PDF/X-4 and PDF/UA together.** The Library of Congress says PDF/X has no accessibility features; the PDF Association's statement on PDF/X-6 with PDF/UA-2 came only through a search, since its site refused my reader. No tool here validates either standard (veraPDF and PAC are not installed; I installed nothing).
- **ISO's own catalogue pages** for ISO 15930-7, 14289-1, 14289-2 and 19005: iso.org refused my reader. The numbers and years come from the Library of Congress.
- **The ASME Y14.1 size table.** ASME's free preview holds the contents only. ANSI A and B come from ERDC's Army standard, which prints the same table.
- **Staple positions along the spine, score width on a tent, and a creep figure from an official page.** GPO's contracts say "two places" and "prevent page creep" with no measures; the creep figure is 4over4's estimate and my arithmetic.
- **The unprintable edge of office printers** for the single-sheet PDF. I read no source for it.
- **Whether Google Slides' "More fonts" list offers Inter, Inter Tight and Lora.** Google Fonts serves all three; Google's help names no list, and checking needs a signed-in account.
- **Whether PowerPoint embeds the CFF-based static Inter files, and whether Keynote or Google Slides read fonts embedded in a .pptx.** Microsoft names Type 1 and AAT as unsupported and says nothing of CFF; no PowerPoint, Keynote or Google account is here to test.
- **Whether a profile newer than GRACoL 2013 uncoated is in use.** Idealliance (now part of PRINTING United Alliance) has posted a beta print condition for UV inks on uncoated paper (read 20:55:48); it is a beta and does not replace CRPC3.
- **Pantone values.** Out of scope by Q15a-4; not researched.

## Could not read on December 1, 2026

| Page | Address | Time (UTC) | What came back |
|---|---|---|---|
| ISO 15930-7 (PDF/X-4) | https://www.iso.org/standard/55843.html | 20:42:49 | 403, "Just a moment..." challenge |
| ISO 14289-1 (PDF/UA-1) | https://www.iso.org/standard/64599.html | 20:42:50 | 403, same challenge |
| ISO 19005-4 (PDF/A-4) | https://www.iso.org/standard/71832.html | 20:42:50 | 403, same challenge |
| PDF Association, "(Re)aligning PDF/A and PDF/X" | https://pdfa.org/realigning-pdf-a-and-pdf-x/ | 20:42:50 | 403 from Cloudflare |
| PDF Association, two more pages | https://pdfa.org/pdf-standards-schliessen-sich-nicht-gegenseitig-aus/ ; https://pdfa.org/resource/iso-14289-pdfua/ | 20:42:50 to 20:42:51 | 403 from Cloudflare |
| Adobe InDesign, printing booklets | https://helpx.adobe.com/indesign/using/printing-booklets.html | 20:44:49 | 403, "Access Denied" |
| Microsoft, save slides as pictures (old address) | https://support.microsoft.com/en-us/office/save-powerpoint-slides-as-pictures-ce5e2b0a-ba48-4c6c-a4d6-2a20c1a6cbb4 | 20:45:08 | 404; the current page was read at 20:54:13 |

I did not try another route to any refused page.

## Change log

- Created `work/research/20261201_Print-And-Slide-Specifications.md` (this file) and `work/research/20261201_Print-And-Slide-Specifications.json` (36 rows).
- Modified nothing else. `work/research/20261121_Platform-Specifications.md` and its JSON were read, never edited.
