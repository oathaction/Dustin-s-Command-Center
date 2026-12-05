# Chat 15: Engineer P notes

Engineer P (oa-engineer): chapter 25's pieces, print color, the press PDF tool, the reading-PDF step and CR-11. Started 01:15 UTC, December 5, 2026. Scratch `$EP` = `/tmp/claude-0/s/581598346887/scratchpad/c15/engineer-p/`.

## Where I am

01:31 UTC: item 1 (the press tool) works and its use is under "Contracts" for Engineer R. CR-11's route is proved on a probe (static TrueType faces from the guide's own WOFF2; Chromium embeds them as CID TrueType). The inks table is written (item 6's first run). Next: P01's front through the kit for the weight checkpoint.

## Routine calls

- D4-xxx | The press file is made in three steps: the inks written by script on Chromium's RGB PDF, Ghostscript 10.02.1's pdfwrite for the rest of the color and the file, then the PDF/X-4 parts by pypdf | Ghostscript 10.02.1 cannot write PDF/X-4: `-dPDFX=4` stops with "rangecheck in .putdeviceprops", and `-dPDFX` writes PDF/X-3 (PDF 1.3) with the whole page flattened into one 6,300 by 8,100 px CMYK picture at 720 ppi (tested on a probe, `$EP/gs-test/x3.pdf`), so its text would no longer be text
- D4-xxx | Ghostscript converts to GRACoL2013UNC_CRPC3.icc through `-sICCProfilesDir`, a folder of Ghostscript's own profiles with the GRACoL profile copied in, unaltered (SHA-256 checked), as `default_cmyk.icc` | 10.02.1's pdfwrite refuses `-sOutputICCProfile` ("undefined in .putdeviceprops", with Ghostscript's own default_cmyk.icc too) and converts to its default CMYK profile; `-sDefaultCMYKProfile` changes nothing. Checked: with the folder, Ghostscript's relative colorimetric with black point compensation matches Pillow's LittleCMS within 0.4 points on Newsprint, Charcoal and Pillar Red, and `-dRenderIntent` and `-dBlackPtComp` both take effect (four runs, `$EP/gs-test/`)
- D4-xxx | Every token color is written into the press file as the CMYK on the inks table (DD15a-5's values where the table lists the token), before Ghostscript runs; Ghostscript passes DeviceCMYK through, quantizing by 0.1 point at most (0.96 prints as 0.9609) | So the press file prints the values Dustin approves on board 3 by name (DR-356), not a second conversion of them
- D4-xxx | All Charcoal type prints from the black plate alone (K100, overprinting) unless the design director sets a size from which type takes the four-color build (`--rich-type-from`) | DD15a-1.8 and DV15a-13 item 10 say Charcoal type prints from the black plate; DD15a-5.4's row "Four-color Charcoal on Newsprint, headlines" reads as if headlines take the build. The tool does either; the design director decides (Requests)
- D4-xxx | CR-11's route: static TrueType faces made from the guide's own WOFF2 files by fontTools' instancer at each weight (Inter 400 to 700, Lora Italic 400 and 500, Inter Tight 800), for PDFs only | Chromium embeds the variable WOFF2 faces as Type 3 and the static faces as CID TrueType (probe, `$EP/probe/`); the system's static Inter files are CFF and embed as Type 3 too (CR-11's row); fontTools 4.69.1 is installed, Python's brotli is not (DR-344), so the tool hands the Brotli stream to Node's built-in zlib and installs nothing. The faces are the variable font's own outlines and advances at the weight

## Contracts

### The press file, for Engineer R (written 01:31 UTC)

**Draw the page for press.** One HTML page per report page at the media size, 630 by 810 pt: `@page{size:8.75in 11.25in;margin:0}`, each page 840 by 1,080 px with the trim's top-left corner at (12, 12) px, the ground and anything that bleeds drawn to the page's edge. Print it with `page.pdf({ width: '8.75in', height: '11.25in', printBackground: true, preferCSSPageSize: true })` (Playwright takes no `pt`). In that HTML use `print_font_css()` in place of lib.mjs's `font_css()`, so every face embeds as CID TrueType; a Type 3 face is a fault. No CSS gradient, filter or shadow: Chromium draws each as a picture at about 180 ppi, which the preflight faults. A photograph is an `<img>` with 300 ppi or more at its printed size.

**Make the press file.** From a renderer:

```js
import { print_font_css, press_pdf } from './print-parts.mjs';
const r = press_pdf(chromium_pdf, dest_pdf, { title: 'Research brief 01: ...', date: spec.export_date, bleed: 9, work: dir });
if (!r.ok) faults.push(...r.faults.map((x) => 'press PDF: ' + x));
```

or from a terminal:

```sh
python3 -I work/build/app-kit/tools/press_pdf.py IN.pdf OUT.pdf --title "Title" --date YYYYMMDD [--bleed 9] [--rich-type-from PT] [--report REPORT.json] [--work DIR] [--no-proof]
python3 -I work/build/app-kit/tools/press_pdf.py --check OUT.pdf [--json REPORT.json]     # the preflight alone, on any file
```

It writes OUT.pdf (PDF 1.6, CMYK, PDF/X-4 parts) and prints the preflight as JSON; the exit is 1 when `faults` holds anything. The same title, date and drawing give the same bytes. Keys a manifest entry or a preflight list can read: `pages` (each page's MediaBox, BleedBox and TrimBox as pdfinfo reads them, and the boxes present in the file), `fonts` (pdffonts' rows), `output_intents`, `xmp`, `info`, `color_spaces`, `vector_inks` (every CMYK value set, the token it prints, its total ink), `overprint_paints` (black-plate type, fills and strokes counted overprinting with OPM 1, from a walk of the graphics state), `vector_tac_max`, `images` (pixels, drawn size in points, ppi, color space), `proof` (Ghostscript's tiffsep at 150 dpi: the largest total ink on each page), `black_plate` (runs of K100 type and lines, and the plate reading under each run: black at 100, cyan as the ground left it), `untokened_colors`, `faults`, `notes`.

**What it writes.** Token colors as DeviceCMYK from `work/build/app-kit/color/20261205_Print-Inks.json`; Charcoal type, and Charcoal rules, keylines and lines of 1 pt or less, as C0 M0 Y0 K100 overprinting; Charcoal floods and marks wider than 1 pt in the four-color build; every other ink knocking out; images, shadings and anything left in RGB through the profile, relative colorimetric with black point compensation; TrimBox 9 pt inside the page and BleedBox at the page; the output intent with the profile embedded; `/GTS_PDFXVersion (PDF/X-4)`, `/Trapped /False`, the XMP `pdfxid:GTS_PDFXVersion`, dates, `xmpMM:DocumentID`, `VersionID` and `RenditionClass`; links and tags dropped (the press file carries neither). No validator here checks PDF/X-4 itself: veraPDF reads PDF/A and PDF/UA only (Not tested).

**The reading file** (item 2): the same `print_font_css()`, a trim-size page (816 by 1,056 px), then `reading_pdf()` from the same module, written up here when it lands.

## Words for

## Done

- **Item 1, the press tool** (01:31 UTC): `work/build/app-kit/tools/press_pdf.py` (new), `work/build/app-kit/renderers/print-parts.mjs` (new, the renderers' entry to it), `work/build/app-kit/color/print_inks.py` and `20261205_Print-Inks.json` (new, the inks it writes). Proved on a probe page (`$EP/probe/ttf.pdf`, Chromium 630 by 810 pt with body, headline, quote, rules, a red bar with its keyline, a 50 percent Charcoal box, an SVG with a tint and 13 px text, a 1,500 by 500 px picture at 360 by 120 pt, a CSS gradient and a Charcoal flood with Newsprint words): PDF 1.6; TrimBox 9 9 621 801 and BleedBox 0 0 630 810 by pdfinfo; five fonts, all CID TrueType, embedded, subset, with Unicode maps by pdffonts; color spaces DeviceCMYK only, no RGB anywhere; the picture at 300 ppi, DeviceCMYK; the gradient faulted at 180 ppi, as it should; 8 black-plate type paints, 1 black-plate rule and 2 black-plate strokes overprinting with OPM 1 and no other paint overprinting; on Ghostscript's separations every one of 125 runs of black-plate type reads K 100 with cyan at the ground's 13.7 (the Newsprint ground) or 43.1 (the Prussian tint), never 0 or 84; largest total ink 276.1 percent (K100 keyline over the red), under 280; two builds byte for byte the same.

## Requests

- **Design director:** does Charcoal type of every size print from the black plate alone, or does type from some size up (the headline at 32 pt?) take the four-color build, as DD15a-5.4's row "Four-color Charcoal on Newsprint, headlines" suggests? The press tool takes either (`--rich-type-from PT`); until you rule, every Charcoal word prints K100 overprinting.

## Not fixed

| Code | Source | Where | What is wrong | Suggested fix | Why not made | Status |
|---|---|---|---|---|---|---|

## Tested

- 01:18 to 01:30 UTC: Ghostscript 10.02.1's PDF/X options, profile options, intents and black point compensation on test files (`$EP/gs-test/`); Chromium 630 by 810 pt probe PDFs with the WOFF2 and the static TrueType faces (`$EP/probe/`, pdffonts read both); the press tool's build, check and determinism on the probe.

## Not tested

- PDF/X-4 conformance by a validator: none is installed (veraPDF validates PDF/A and PDF/UA). The preflight reads each part the standard names, from the file.
- `OutputConditionIdentifier` `CGATS21_CRPC3` is the ICC registry's characterization name as printers' presets write it; I did not read the registry today. The profile itself is embedded as the `DestOutputProfile`, which is what a RIP reads.
