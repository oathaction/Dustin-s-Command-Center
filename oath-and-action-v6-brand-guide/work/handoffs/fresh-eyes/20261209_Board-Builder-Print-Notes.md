# Board builder notes: print

Written December 10, 2026, 00:35 UTC, by the design director as the print builder of the fresh-eyes elevation board (brief `20261209_Board-Brief.md`, section 4, sketches P1 to P8). Started 23:38 UTC on December 9. The container restarted at about 00:13 UTC; nothing on disk was lost, and the work went on from the eighth manifest entry.

- Manifest: `work/boards/fresh-eyes/sketches-print.json`, 17 entries, 62 pictures, after the fix turn of 00:52 to 00:56 UTC.
- Pictures: `work/boards/fresh-eyes/img/20261209_B11-*`, `B13-*`, `B20-*`, `B24-*`, `B25-*`, `B26-*`, `B28-*`, `B29-*` and `B39-*`, lossless WebP, 4,506,108 bytes together.
- Scratch copy: `/tmp/claude-0/s/609202627849/scratchpad/fe/sketch/print/oath-and-action-v6-brand-guide/`. My working folder: `/tmp/claude-0/s/609202627849/scratchpad/fe/sketch/print/w/`.

Every proposal is a studio sketch. Nothing in the guide, the kit, the specs or the exports of the repository changed.

## What I drew, and how

Each sketch is the kit's own drawing wherever the kit could make it. I changed three renderers' worth of code in the scratch copy only, each change behind a switch, so the kit with no switch still draws today's files:

- `w/patches/patch_p1.py` rewrites the poster's function in `print-piece.mjs` to read a `sketch` object from a content file's words, and adds two switches for the explainer (the first label, the back's two columns).
- `w/patches/patch_report.py` changes `report-page.mjs` behind the environment variable `OA_SKETCH` (pages 10, 13, 19 and 5, the cover's crop, title and label, the word space, the letter after r, two more cover forms), adds a `listed` key to the chart kit's timeline form, and edits chart specs S100 and S110.
- The original files stand beside the patches as `*.orig.*`.

Before any change the scratch kit rebuilt A48's poster proof and all twenty of A44's page proofs byte for byte with the repository's exports. Today's pictures are the repository's exports.

| Entry | Sketch | What it shows | Made by |
|---|---|---|---|
| B13-poster, B13-poster-headline | P1 | Today's poster, "You get 90 seconds." at 272 pt (option A, recommended) and "The hearing rules & your 90 seconds." at 176 pt (option B), each with the margin drawn; true-size crops at the right margin | Kit, content files A90 and A91 |
| B24-page-10, -13, -19 | P2 | The route under its own title and guide; the six events as a list under the axis; two new slots on page 19 | Kit, A44 with `p10,p13,p19` |
| B25-page-5, B25-cover-title | P3 | The resident's question in the quotation's place; the cover with "Who sets the hours?" | Kit, A44 with `title2,p5,p5w` |
| B26-display-spacing-cover, -opener, B26-tagline | P4 | The cover's headline and page 8's question at twice size in four spacings; the tagline at 110 px with the r repaired | Kit for the two headlines; the tagline by hand in HTML with the guide's fonts and tokens |
| B29-cover-crop | P5 | The cover three ways: today's, B at today's scale with the list moved, B at two-thirds | Kit, A44 with `bcrop` and `acts` |
| B28-explainer-back | P6 | The explainer's back with its notes in two columns | Kit, A45 with `b28` |
| B11-first-label-cover, -explainer, -poster | P7 | The first Illustrative label with its meaning on three pieces | Kit: A44 with `label`, A45 with `label`, content file A92 |
| B20-explainer-disclosure-line | Fix turn | The explainer's front with option 2's one line | Kit, A45 with `b20` |
| B39-three-covers | P8 | Issues 01, 02 and 03 at one scale | Kit: the photograph form as built, and a one-figure form I added for the sketch |

## Where a finding's measure did not fit, and what I drew

1. **B13, "You get 90 seconds." at 288 pt (FE4-02).** The second line is 1,601.5 pt wide on the 1,536 pt column and ends 65.5 pt past the right margin. It fits at 276 pt (1,534.7 pt). Drawn at 272 pt, the creative director's size (1,512.5 pt, 23.5 pt to spare).
2. **B13, "The hearing rules & your 90 seconds." at 192 pt on two lines (FE3-05).** The second line ends at 1,742.7 pt on a sheet 1,728 pt wide. Drawn at 176 pt (1,509.4 pt). It also sets on three lines at 192 pt, which I built and measured and left off the board.
3. **B13, the deck.** FE12-08's standfirst with the question line takes four lines on its nine columns; FE8-16 reckoned one more line than today's two.
4. **B13, the access line (FE3-18, "one line").** 129 characters fit no style of the sign scale on one line. Drawn in the 40 pt reading style on two lines, with the date, time, place and room 96 pt higher.
5. **B24, page 10.** It fits, with the head set close: the title's capitals stand 10 pt under the evidence line.
6. **B24, page 13.** It fits. The axis and list stand 179 pt; the finding estimated about 150.
7. **B26, the word space of +0.05 em (FE8-02).** The cover's second line has 5.1 pt to spare, and two spaces add 5.9 pt, so the kit breaks the line and stops. Page 12's headline breaks too. Drawn at +0.04 em alone and at +0.025 em with the r repaired; +0.025 em with the r is the largest step I tested that builds all twenty pages with no fault.
8. **B26, the letter after r (FE2-05's builders note).** A span round the r alone drops the pair's kerning in Chromium: "ry" and "rv" open 0.014 em and "re" and "rd" 0.058 em at 110 px. Drawn with a span round the r and the next letter and a right margin equal to the style's tracking, which opens every pair by 0.03 em.
9. **B29, B at two-thirds scale (FE8-07's first test).** The kit stops: the cover is 87.4 percent Newsprint, outside Rule 05.1's 60 to 85. Shown as built.
10. **B25, the question on page 5 (FE4-03).** On the ten columns it takes a sixth line and the third margin note ends on 723.25 pt, past 693. Drawn across the twelve columns in four lines.
11. **B25, the cover's paragraph (FE4-09).** It ends on a widow, "about them.", where the kit's line check stops. Shown as built.
12. **B11, the explainer's front.** The 143-character sentence cannot stand at the first label, which sits in a 160 pt column. Drawn as two lines across the twelve columns with a label box of its own, and the pointer line one unit lower. The kit passes; the page reads tight there, and the creative director refused it. The short form at block 03's own label, "Illustrative: we invented this bill and its hearing.", is now the first picture. The kit stops it by one line: the label takes two more rows, the block had one to spare, and its text ends on 396 pt, past 379.5.
13. **B11, the poster.** It fits by the kit's checks, with the second line 23 pt over the headline.
14. **B39, issues 02 and 03.** Neither passes Rule 05.1's limits for a cover as drawn (92.4 and 94.6 percent Newsprint).
15. **B28, the back's notes (FE8-11's split).** With the count's limits heading the right column the block ends on 729 pt, 19 pt into the foot zone. Drawn as two balanced columns, one line taller than today's.

## What I did not draw

- **B28:** the ask slide and the section slide, the front's tracker on the grid (it needs the chart kit's step-tracker form changed), and the letterhead's rows and second sheet. My room ran out.
- **B24:** page 11's shorter guide, and pages 12 and 16's alignments (FE8-19).
- **B25:** the data row for her paid hours (FE4-10), the service counter named on pages 3 and 4, and chart S110's label (FE4-01).
- **B26:** page 6's headline, which the creative director's table names, and a pixel proof that headlines alone moved.
- **B29:** the watermark and the plates of Rules 04.8 and 12.2.
- **B13:** Rule 02.27's failure plate; the date's tracking, the colon and the code's place, which the creative director refused (DR-425, DR-424).
- **B11:** any plate of the guide itself, and the sentence on Question 3 moved to the back's notes, which the creative director's ruling adds.
- The PDFs' titles, running feet and alts that a new cover title would change.

## Routine calls

- D5-xxx | Whole Letter pages are stored at two-thirds of true size, with a true-size crop of the changed part | Two 816 px pages cannot stand side by side at true size in a 1,440 px window
- D5-xxx | Whole posters are stored at a quarter of true size, covers in a row of three at half | Three stand side by side at one scale
- D5-xxx | The poster's access line takes FE3-18's words over FE12-12's | Its row asks for a fact every event can keep, a step-free room and a date to ask for an interpreter; FE12-12 promises Spanish and children
- D5-xxx | The margin on the posters is a dashed Prussian line drawn on the picture | It is the board's mark, kept off Pillar Red
- D5-xxx | Option A is drawn at 272 pt, where 276 pt also fits | The creative director's size; it leaves 23.5 pt for a wider word space
- D5-xxx | Page 10's evidence line keeps its row, the title sits on 107.25 pt and the guide on 123.75 | With the evidence line one unit higher the two label rows stood 16.5 pt apart and read as one clump
- D5-xxx | Page 13's list rows stand three units apart | Three rows take three lines in a 146 pt column
- D5-xxx | Page 5's question sets across twelve columns | It holds the page's other blocks in place, where a sixth line pushes a margin note into the foot
- D5-xxx | In B29's option A the beak ends 18 pt inside the trim and the list moves above B | 18 pt is the page system's safe measure; at today's place the list would clear B's ink by 19 pt
- D5-xxx | The first label keeps its box and its meaning follows in the caption style | A reader then meets the same boxed word on every later label
- D5-xxx | Issue 03's frame takes row 10 of the shot list, "A library bulletin board with meeting notices" | A town-level subject with a notice of a meeting, word for word
- D5-xxx | Issues 02 and 03 carry no paragraph, contents or date | FE8-03 gives none, and I invented no words
- D5-xxx | The one-figure cover sets its figure in the act numeral's style at 264 pt on the left margin | No approved specification places it; the style is the report's largest figure
- D5-xxx | B26's opener is page 8, "What does the record show?" | It holds both an r before a letter and word spaces; page 4 has no r before a letter
- D5-xxx | B11's short form sets the label alone on its row and the box with its meaning on the two caption lines under it | "03 The bill" and the box fill the 160 pt row, and a colon cannot open a line
- D5-xxx | B20's line stands on the kicker's row, set right, in the caption style | The explainer's front has no byline and no free row under its standfirst
- D5-xxx | Three B13 pictures from my first pass were removed from `img/` | The creative director's review replaced them, and no manifest entry named them

## Tested

- The scratch kit before any change: A48's poster proof and A44's twenty page proofs byte for byte with the repository's exports.
- Each sketch built by the kit's own command. No fault: A90, A91 and A92 (posters; the line check notes the access line's label as a widow); A44 with pages 10, 13 and 19; the cover with its label (that build also carried the ten-column question, which the kit stopped on page 5); A44 with B at today's scale moved; A44 with the r repaired; A44 with +0.025 em and the r; A45 with the first label; A45 with the back in balanced columns.
- Each build that the kit stopped, read and reported above: the word space at +0.05 and +0.04 em, B at two-thirds, the question on ten columns, the cover's paragraph, the back's split, the covers of issues 02 and 03.
- Headline widths measured in the kit's pages by script (the cover, pages 4, 8 and 12), and the pair widths of r with v, y, s, e and d at 110 px.
- B's ink outside the trim, counted on a raster of the display master: 34.6 percent in all three covers.
- Fix turn: A45 with the short label (the kit stopped it by one line, as reported) and A45 with B20's line (no fault), each looked at by eye.
- The manifest by script: 17 entries, each key present, 62 pictures on disk at the size the entry states, each a WebP, no straight quote and no dash in any caption, label or alt.
- By eye: the posters, pages 5, 10, 13 and 19, the covers, the spacing strips, the tagline pair, the explainer's label rows and its back.

## Not tested

- Any sketch in print, or in a browser other than headless Chromium.
- The reading and press PDFs of any sketch. The kit made them for the builds that passed; I opened none.
- The board's page with these pictures in place; the screens builder draws it.
- The true-size crops of B29, B25's cover and B11's cover and explainer by eye. I looked at the whole pages they are cut from.
- Whether the three-line 192 pt headline or FE12-12's access line would read better; neither is on the board.
- No fact was verified. The access line, the correction sentence, issues 02 and 03 and every figure in the brief are invented and labeled.

## Change log

Created in the repository:

- `work/boards/fresh-eyes/sketches-print.json`
- `work/boards/fresh-eyes/img/`: 62 files named `20261209_B11-…`, `B13-…`, `B20-…`, `B24-…`, `B25-…`, `B26-…`, `B28-…`, `B29-…`, `B39-….webp`
- `work/handoffs/fresh-eyes/20261209_Board-Builder-Print-Notes.md`

Removed from the repository: three pictures of my own first pass, `20261209_B13-Poster-Option-C.webp`, `…-Option-A-As-Specified.webp` and `…-Option-B-As-Specified.webp`, which no entry names.

Fix turn, 00:52 to 00:56 UTC on December 10: six pictures added (two for B11's explainer, four for B20), one entry added (B20-explainer-disclosure-line), and words changed in three entries as the main session asked: B11-first-label-explainer (the short form first, the crowded drawing labeled "As specified: not recommended"), B26-display-spacing-cover (the first picture's label names the studio's pick) and B39-three-covers (the caption says the creative director holds it).

Modified in the repository: nothing else. No git command was run.

Changed in the scratch copy only: `work/build/app-kit/renderers/print-piece.mjs` and `report-page.mjs`, `work/build/chart-kit/forms/timeline.js`, `work/build/chart-kit/specs/s100.json` and `s110.json`, and a capture script, `work/build/fe_cap.cjs`.
