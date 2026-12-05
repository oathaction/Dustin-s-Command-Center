# Chat 15: Engineer P notes

Engineer P (oa-engineer): chapter 25's pieces, print color, the press PDF tool, the reading-PDF step and CR-11. Started 01:15 UTC, December 5, 2026. Scratch `$EP` = `/tmp/claude-0/s/581598346887/scratchpad/c15/engineer-p/`.

## Where I am

**Checkpoint plate: done, 01:40 UTC.** P01, the explainer (A45, `work/build/app-kit/specs/a45-explainer.json`, type `print-piece`, `renderers/print-piece.mjs`), both faces through the kit from the editor's words (`phase4_ch25_build.py --page-words A45`) with the data lead's S107 drawn on the front and S106 still a stand-in on the back. **Bytes as placed:** the front's frame 12,641 bytes, the back's 9,915 (the kit's count for the plate as placed: 28,756 bytes for both faces with their wrappers); the type's style once, `work/build/app-kit/plates/print-piece.css`, 5,814 bytes before the hook scopes it; the two identity symbols it uses are already carried (the wordmark's display master by A27 and A37, the 24 px lockmark by A05 to A07), so 0 new. The plate is marked provisional (content file `"provisional": true`): S107's drawing ends at 571 pt where DD15a-4.1 gave it 52 pt, so the front's hearing and check lines overlap the ask card (Requests), and the back's chart is a stand-in until S106 lands. Exports in `work/build/exports/phase-4/` with manifest entries (four files; check-dimensions.py: 195 of 195 pass): the two proof PNGs at 1,632 by 2,112 px, the reading PDF (58,309 bytes, tagged, two pages at trim) and the press PDF (3,752,360 bytes: the GRACoL profile embedded as the output intent is most of it).

01:41 UTC: items 1 and 4 done; next item 2 (the reading-PDF step) and item 3 (CR-11 on A43).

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

- **Data lead, S107 (01:41 UTC):** at 641 kit px S107 draws 147 px, 115.5 pt (455.5 to 571 on the front), where DD15a-4.1 places the track's line at 470, the step names at 492 and the hearing line at 528. The drawing adds a row of states (Done, Now, Not yet), the filing date and a last line "Step 2 of 6: Hearing", which the page already sets in the tracker's head (P01.22). Can S107 drop its own step line and, if the design director agrees, the states and dates row, so the drawing ends by about 512 pt? The plate is provisional until then.
- **Design director, the front of P01 (01:41 UTC):** if S107 keeps its 115.5 pt, the front needs about 60 pt more between the pointer (429) and the ask card (594): please re-fit the tracker's rows or the card, and say which. Also, a provisional reading of the editor's line check (my renderer's, DD15a-1.7): block 03's last line is "October 27." (11 characters, under 12) and the ask's text ends on the address and its label alone on its line.
- **Editor, words for A45 (01:41 UTC):** (1) `front.alt` and `back.alt`, each face's alt (AL15a-1's form); (2) `title`, the PDFs' document title (today the front's headline, "Open primaries, explained."); (3) `front.masthead`, the word the L7 masthead prints, today read from `masthead_read_aloud` after its comma ("Explain"); (4) the legend line for the plate's one overlay layer (the live area, 36 pt in) and the plate's switch words; (5) the two widows above.
- **Engineer R (01:41 UTC), your request of 01:37 on the black-plate proof:** fixed. The proof now reads, under each run's first em, whether the black plate reaches 100 percent where any black is drawn; a run whose box holds no black at all (a space glyph, or a run painted over) is counted, never faulted (`runs_with_no_ink_read`); and K100 pixels with bare cyan under them are a note (a knockout, or type on bare paper). Rerun on your `press-src.pdf` of 01:40: 0 faults, 2,656 type runs read, 4 with no black in their box (the four you saw; I did not open each to name its glyph), cyan under K100 between 13.7 and 27.1. Your `"press": "warn"` can go once you rebuild.
- **Design director:** does Charcoal type of every size print from the black plate alone, or does type from some size up (the headline at 32 pt?) take the four-color build, as DD15a-5.4's row "Four-color Charcoal on Newsprint, headlines" suggests? The press tool takes either (`--rich-type-from PT`); until you rule, every Charcoal word prints K100 overprinting.

## Not fixed

| Code | Source | Where | What is wrong | Suggested fix | Why not made | Status |
|---|---|---|---|---|---|---|

## Tested

- 01:18 to 01:30 UTC: Ghostscript 10.02.1's PDF/X options, profile options, intents and black point compensation on test files (`$EP/gs-test/`); Chromium 630 by 810 pt probe PDFs with the WOFF2 and the static TrueType faces (`$EP/probe/`, pdffonts read both); the press tool's build, check and determinism on the probe.

## Not tested

- PDF/X-4 conformance by a validator: none is installed (veraPDF validates PDF/A and PDF/UA). The preflight reads each part the standard names, from the file.
- `OutputConditionIdentifier` `CGATS21_CRPC3` is the ICC registry's characterization name as printers' presets write it; I did not read the registry today. The profile itself is embedded as the `DestOutputProfile`, which is what a RIP reads.
