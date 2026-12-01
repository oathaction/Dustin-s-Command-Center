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

## Routine calls

## Done

## Requests

## Not fixed

| Code | Source | Where | What is wrong | Suggested fix | Why not made | Status |
|---|---|---|---|---|---|---|

## Tested

## Not tested
