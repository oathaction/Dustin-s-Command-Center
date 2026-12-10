# Apply 2: design notes

Oath & Action Brand Guide, Edition 06. December 10, 2026. Written by DD, the design director, for EW, EA, ES, EM, ED, AL and DV. Started 15:48 UTC. Every time in this file is a reading of `date -u`.

This file holds the specs for Apply 2's drawings, in the order the engineers need them. Each spec gives the element, its place, its sizes in px at each width that matters, the kit's own type styles and tokens by name, line counts, and the existing style or drawing it reuses. A class named in a spec exists today in the renderer the spec names unless the spec says "new".

## Status

- 15:48 UTC: started. This turn writes specs only. I edit no file but this one and my scratch folder.
- 16:13 UTC: the first group is in. Spec 1 (B01) and Spec 2 (B02) for EW, Spec 3 (B05 with B08 and B23) for ES and DV, Spec 4 (B10 with B16) for EA. Each was tried by injection in a browser before it was written. Specs 1, 2 and 4 carry the accessibility lead's R1, R3, R4, R5 and R13 to R15.
- From 16:11 UTC the exports in `work/build/exports/phase-4/` began to change as the engineers built, so every trial after that reads the starting commit's exports in `S/start/`.

## Specs

The first group (Specs 1 to 4) is being written now. Each spec is saved as it is finished.

How to read a spec. "Tried" means I injected the drawing into today's export in a browser and read the figures back; the trial script and its pictures are in `S/a2/DD/`. "y" is a distance from the top of the page at device scale 1. Widths are the window's. A style named in code type is a type style of the tokens (`intro`, `body-small`, `label`, `caption`, `ui`, `h3`, `h4`, `section`, `title`, `figure`), set with the renderer's own `type_css()`. Where the accessibility lead's ruling and a spec differ on markup, a name or a focus order, the ruling governs and the measures here stay.

### Spec 1. B01: the home page's first screen (EW; `web-site.mjs`, A06)

Tried on `20261121_Web-Home-Page.html` at 1440 by 900, 1024 by 768, 1024 by 1366, 390 by 844 and 360 by 800 px (`S/a2/DD/t1_home.cjs`).

**Order in `main` on the home page:** the promise line, then the step line, then today's `.ws-home` grid. `main` takes no top padding on the home page (a new class, `ws-main--home`, sets `padding-top:0`); the promise's own margins make the space.

**1.1 The promise line.** One paragraph in a `.ws-g` wrapper, new class `ws-promise`. The accessibility lead rules on its element; the drawing is the same for a `p` or a heading.
- Words: the reader promise, word for word. Style `intro`, weight regular, color `--oa-color-text-primary`, `text-wrap:pretty`. No panel, no rule, no red.
- Column: `grid-column:1/-1` under 64em; `grid-column:1/9` from 64em.
- Space: 24 px above. Below: 24 px from 90em, 16 px under 90em, where the step line follows.
- 1440 px: 22 px type on a 33 px line, one line, y 105 to 138, starting at x 64. The band starts at y 162.
- 1024 px: 20.8 px type, two lines, y 105 to 167.
- 390 and 360 px: 19 px type, three lines, y 81 to 166.5.

**1.2 The step line.** One paragraph in a `.ws-g` wrapper, class `ws-now` (the accessibility lead's R5), shown under 90em and absent from 90em (`display:none` on its wrapper), since the Act card is in view there.
- Parts in order: the mark; "You can take part now." in bold (700); the sentence; the link "How to send a comment" (the Act card's own link and address). R5's markup holds; for the layout below, the mark and the words before the link sit in one `span`, which changes nothing a screen reader hears.
- The mark: a 16 px disc filled `--oa-color-text-primary` (an `svg` circle of radius 8), 8 px before the words, `vertical-align:-2px`, `aria-hidden`. It is the take-part disc drawn in ink. It is never red: on a 1024 by 1366 px screen the Act card's red disc stands at y 1225, so a red mark here would put two reds on one screen.
- Type: `body-small` (15 px on 24 px), color `--oa-color-text-primary`. The link: style `ui`, underlined 1 px with `text-underline-offset:.2em`, 2 px on hover, `min-height:var(--oa-size-target-touch)`, `display:inline-flex;align-items:center`.
- Layout: `display:flex;flex-wrap:wrap;align-items:center;column-gap:16px`. The words are one flex item and the link the other, so the link stands on the sentence's row where both fit and under it where they do not.
- Under it: a 1 px rule in `--oa-color-border-hairline`, with 3 px between the link's box and the rule. Then 24 px to the band.
- 1024 px: one row, 48 px tall, y 183 to 231. The band starts at y 255.
- 390 and 360 px: the sentence on three lines and the link on a fourth row, 120 px tall, y 182.5 to 302.5. The first cell starts at y 326.5.

**1.3 The pillar cells.** The drawing: the 48 px icon at the left; at its right the pillar's word, centered on the icon's middle; under the word, starting on the word's left edge, one line. The markup is R3's: the `h2` holds the link, the link holds the icon and the word, the line is a `p` after the `h2` (`ws-cell-l`), and the arrow is the cell's own child. The trial drew the same picture from a block beside the icon; on R3's markup it comes to this:
- The cell: content starts at the cell's top padding in place of today's vertical centering, so the four words share one baseline and the four lines start on one baseline whatever their line counts.
- The link: `display:flex;align-items:center;gap:12px`, 48 px tall with the icon. The icon keeps today's 48 px drawing, `flex:none`.
- The word: today's style and sizes (19 px under 48em, 22 px from 48em, bold). Its line box is set in px so the rows fall on whole pixels: `line-height:28px` under 48em and `line-height:32px` from 48em.
- The line: `body-small` with `line-height:24px`, color `--oa-color-text-primary` (Newsprint on the Charcoal cell), `text-wrap:balance`, `margin-left:60px` (the icon and its gap). It starts where the word's line box ends: `margin-top:-10px` under 48em and `margin-top:-8px` from 48em. Words, one per pillar: ED's table.
- 1440 px (four across; the text column is 214 px in cells 1 and 4 and 226 px in cells 2 and 3): Explain's and Connect's lines take two lines, Track's and Act's one. All four cells stand 152 px tall (`min-height:152px` from 90em), y 162 to 314. The word's box is at y 202 to 234 and each line starts at y 234. Today's cell is 112 px. The builder's sketch stood 148 px with each block centered; this form is 4 px taller and puts the four words on one line of sight.
- 1024 px (two across, 472 px cells): every line takes one line. Cells 128 px tall (padding 32, the block 64).
- 390 px: cells 102 px tall with one line; Connect's line takes two lines and its cell stands 126 px. The same at 360 px.
- The arrow: from 90em, on the seam between cells, as today. From 64em to 90em, cell 1's and cell 3's arrows stay on the seam and cell 2's arrow, at the row's end, stands straight after its word, 12 px from it, turned to point down. Under 64em every arrow stands straight after its word, 12 px from it, pointing down, and the cell's right end is empty. Cell 4 has no arrow at any width. An arrow after its word is centered on the word's line box, 12 px from the word's last letter; with R3's markup the cell's grid places it (the `h2` in an `auto` column, the arrow in the next, the line under both).

**1.4 What the first screen holds, as tried.**

| Screen | Promise | Step line | Band | Act card's link |
|---|---|---|---|---|
| 1440 by 900 | y 105, one line | absent | y 162 to 314 | y 845.5 to 889.5 with Spec 2's shared rows; today 750 to 794 |
| 1024 by 768 | y 105, two lines | y 183 to 231 | y 255 to 383 | below the screen, as today; the step line carries the link |
| 1024 by 1366 | the same | the same | the same | y 1392; the card's red disc at y 1225 |
| 390 by 844 | y 81, three lines | y 182.5 to 302.5 | first cell y 326.5 to 428.5 | below the screen, as today; the step line carries the link |
| 360 by 800 | the same | the same | the same | the same |

No sideways scroll at any of the five.

### Spec 2. B02: the home page's frame (EW; `site-parts.mjs`, `web-site.mjs`; A04 to A08, A11 to A20 and the About page by DR-480)

Tried in the same run as Spec 1.

**2.1 The masthead's bar on one row.** From 64em the bar holds the wordmark with the lockmark at the left and the seven parts at the right, on one row, 80 px tall (140 px today): the theme switch leaves the bar, and the bar's bottom padding, which made its second row, goes to 0. Nothing else in the bar moves. Tried at 1440 and 1024 px: 80 px at both, and "Who Do They Answer To?" holds one line at 1024 px. Under 64em the bar is today's 56 px and the menu keeps its switch at its head (Rule 20.2). The bar holds no switch at any width, so its markup can leave the bar; a hidden copy is not part of the drawing.

**2.2 The footer's fifth group.** Chapter 18's fieldset (its own radio group, `oa-theme-site-foot`), drawn as a fifth group in the lists' row after Help, shown from 64em and absent under it. By R1 it stands after the footer's `nav`, outside it, and its legend holds an `h2`.
- The row: from 64em `.ws-foot-lists` is the 12-column grid (`repeat(12,minmax(0,1fr))`, the page's gutter). The `nav` takes the first columns and lays its four groups on the same column lines (a grid of as many equal columns as it spans, with the same gutter); the fieldset takes the rest. The eye sees five groups on one grid.
- The legend "Theme" is drawn as the other groups' headings: style `label`, color `--oa-color-text-secondary`, `margin:0 0 8px`, `padding:0`, `float:none`; its `h2` takes the legend's style and no margin. The fieldset: `border:0;padding:0;margin:0;min-width:0`.
- The three choices keep chapter 18's drawing: 44 px tall, 8 px apart, the selected one with its check, bold words and 2 px edge.
- From 90em the five groups span 2, 2, 2, 2 and 4 of the 12 columns (today four groups span 3 each): the `nav` spans 8 and the fieldset 4. At 1440 px the groups start at x 64, 287, 509, 732 and 955; the Theme group is 421 px wide and its three choices stand on one row (`flex-wrap:nowrap`), 347 px wide, on the row of each list's first link.
- From 64em to 90em the groups span 2, 3, 2, 2 and 3 (the `nav` 9, the fieldset 3), so "Who Do They Answer To?" holds one line (it needs 184 px, and two columns give 137 px at 1024 px). The Theme group is 218 px wide: Light and Dark stand on its first row and Match my device on its second, 96 px in all.
- The footer keeps today's height at both widths (436 px), since "Our work" is still the tallest group. Spec 5's list changes that height; the spans above hold with it.

**2.3 The pillar's word as a link.** The word in each cell's `h2` is a link to its part (`/explain`, `/track`, `/connect`, `/act`), and the whole cell is its target: the link's `::after` covers the cell (`position:absolute;inset:0`; the cell is already `position:relative`).
- At rest: the word in the cell's ink, no underline, as today.
- Hover, anywhere in the cell: the word underlines, 2 px, `text-underline-offset:.2em` (Rule 17.9's "Hover, words and links", the form the cards' headlines use). The cursor is a pointer. The line under the word and the icon do not change.
- Focus, by R3: Rule 17.9's ring on the cell's edge, inside it, drawn on the link's `::after`: 2 px in `--oa-color-focus-ring-on-charcoal`, `outline-offset:-4px`. At −4 px the ring runs through the two arrows that stand on the cell's seams. So each seam arrow takes the cell's own ground, `background:var(--oa-color-surface-charcoal)`, on its 24 px box; it already draws over the cells (`z-index:1`). The ring then stops clean at each side of an arrow, and at rest nothing shows. Tried at 1440 px with focus on Track (`t1_band_states2_1440.png`).

**2.4 The tracker's steps in words.** Under the status sentence of each card that draws a tracker (Track and Act), Rule 18.8's disclosure built on `details` and `summary`, with its own classes (`oa-disclosure`, `oa-disclosure-summary`, `oa-disclosure-label`, `oa-disclosure-chevron`, `oa-disclosure-body`) and two changes for a card: the row is as wide as its words (`display:inline-flex;width:auto`) and takes no rule above or below.
- The row: 44 px tall; the label "The six steps in words" in Rule 18.8's `ui` style; 8 px; the 24 px chevron, down when closed and up when open. Hover underlines the label, 1 px. Focus is Rule 18.8's ring. The chevron says the row opens in place; an underlined label alone, as the sketch drew it, reads as a link to another page.
- Space: no margin above the row, since its 44 px box holds 10 px of air over its words. Closed, `margin-bottom:-10px`, so the "As of" line sits 12 px under the label's line box; open, `margin-bottom:0`.
- Open: the six steps as an `ol` in `body-small`, `padding-left:1.4em`, each on one line at 1440 px (310 px column), 144 px in all, then Rule 18.8's 16 px under the body. By R4 this is the page's one list of the steps: the hidden list under the drawing moves here.

**2.5 The short source line.** A card's source prints as one short line in today's place and style (`caption`, `--oa-color-text-secondary`): three lines or fewer in the 310 px card at 1440 px, which a line of 110 characters or fewer holds. The trial line of 95 characters took three lines at 1440 px and two at 1024 and 390 px. The words are ED's, each phrase a run of the whole line, which the piece's own page prints. Today the Track card's source runs twelve lines and the Connect card's six.

**2.6 The cards on shared rows.** From 64em the four cards take one set of rows, so each part of a card starts level with the same part of its neighbors. Under 64em the cards stack and flow as today.
- Rows, in order: 1 the pillar cell; 2 the kicker; 3 the headline; 4 the dek; 5 the tracker's drawing; 6 the status sentence; 7 the disclosure; 8 the date line ("As of", or the Explain card's date); 9 the source line or the link. A row no card fills takes no height. Each part sits at the top of its row.
- Build: `.ws-home>.ws-sec{display:grid;grid-template-rows:subgrid;grid-row:span 9}` and `.ws-sec>.ws-card{display:grid;grid-template-rows:subgrid;grid-row:span 8;align-items:start}`, with each part given its row by class (`.ws-kick` 1, `h3` 2, `.dek` 3, `.ws-trk` 4, `.st` 5, the disclosure 6, `.dt` 7, `.src` and `.go` 8 of the card's eight; `.go` takes `justify-self:start`). A subgrid's rows take the parent's row gap, so `.ws-home` takes `row-gap:0` from 64em and each `.ws-sec` takes `margin-bottom:48px`, which keeps today's 48 px under the cards and 80 px over the atlas block. From 64em to 90em, two across, each pair of cards shares its own nine rows. Where a browser has no subgrid the cards draw as today.
- The space between parts stays today's (12 px, 16 px under the kicker, 8 px between a date line and a source), with the disclosure's two margins from 2.4. Give every date line the same top margin (12 px), or the row takes the largest.
- 1440 px, as tried with the trial words: kickers at y 346, headlines at 380, deks at 496, trackers at 604, status sentences at 646.5, the disclosure rows at 766.5, the date lines at 812.5, the Act card's link at 845.5 and the atlas block at 1051.5.
- A cost to see on the board: the Explain card has no tracker, so 244 px of Newsprint stand between its dek and its date, and 253 px between the Connect card's dek and its source. The four dates then read as one line across the page, which is what the finding asks.

### Spec 3. B05 with B08 and B23: the name, the step and the figure on the cards (ES; `social-post.mjs`, `social.mjs`, `document.mjs`; DV for the chart card)

Tried on the kit's own built views (`plates/a33.json`, `a35.json`, `a36.json`, `a40.json`, `a43.json`) set on one scratch page with the tokens, the plate styles and the fonts (`S/a2/DD/harness.py`, `inj_cards.js`, `inj_story.js`; pictures `sheet1body.png` and `sheet2body.png`). x and y are px on the card's own layout.

**3.1 The wordmark, one drawing for every card.**
- Master: `work/build/assets/identity/wordmark/20261028_Wordmark-Display-Master.svg`, drawn 456 px wide and 50.34 px tall (its capitals 46.6 px, its baseline 48.5 px under its top). 456 px is the floor: a 360 px feed draws it 152 px wide, lockup L1's minimum. Never narrower on a 1080 px layout.
- On Charcoal: letters `--oa-color-text-primary-on-charcoal`, the ampersand `--oa-color-identity-signature-on-charcoal` (the master's `--amp`). On Newsprint: `--oa-color-text-primary-on-newsprint` and `--oa-color-identity-signature-on-newsprint`. It is the wordmark's own ampersand, the signature red, and no ampersand moment (Rule 04.2).
- Clear space, Rule 03.3: 1.0x of the capitals on every side, so no word, mark or band edge within 47 px of it. Every measure below keeps 48 px. This is the one place the spec leaves the sketch: the sketch set the source line 24 px under the wordmark, inside its clear space.
- The lockmark keeps its 96 px drawing and its pixels on every card. It is not redrawn (the smooth master is Apply 3's).

**3.2 A single card's foot band (A33: the X, Threads and LinkedIn cards).**
- The band grows upward by 98 px (50.34 + 48, to the whole pixel): 269 px today, 367 px now, its top at y 983. `padding-top` of the band becomes 162 px (64 + 98).
- The wordmark: x 64, y 1047 (64 px under the band's top).
- The source line and the lockmark do not move: the source at y 1145 to 1286, 824 px wide, and the lockmark at x 920, y 1190.
- Words above the band end at y 790 on the X card, 837 on the Threads card and 816 on the LinkedIn card with 3.8's figure, so 146 px or more stay clear over the band.

**3.3 A series' band: slides 1 to 5 of the carousel and the four X squares (A35).** One rule for a series: the place words stand on the wordmark's row, at the band's right edge, on every slide. The creative director set this for the last slide; I carry it to every slide so the count does not change rows as a reader swipes, and so a middle slide carries the name. The brief's "a middle slide" is this drawing.
- The band: 322 px (224 px today plus 98). Its top at y 1028 on a slide and y 758 on a square.
- The wordmark: x 64, 64 px under the band's top (y 1092 on a slide, y 822 on a square).
- The place words ("Slide 3 of 6", "4 of 4"): today's style (`.so-t`, 36 px on 47 px, `--oa-color-text-secondary-on-charcoal`), right-aligned to x 1016, the lockmark's right edge. Their baseline is the wordmark's baseline: the 47 px line box starts 76 px under the band's top (y 1104 on a slide, y 834 on a square). They stand 39 px over the lockmark.
- The record line: alone at the band's lower left, where today's two-line block ends (`bottom:64px`): y 1239 to 1286 on a slide, y 969 to 1016 on a square, 824 px wide.
- The lockmark: unchanged (x 920, y 1190 on a slide; x 920, y 920 on a square).
- Slides 2 to 5: the tracker row keeps its rule, its foot 80 px over the band, so it rises 98 px to y 859 to 948. The step's words end at y 624 on slide 3, so 235 px stay clear.
- A square's words start at y 270 as today and end at y 638 with two lines of text; the band starts at y 758. A step of four lines ends at y 732 and still clears the band by 26 px. A step that needs a fifth line does not fit a square.

**3.4 A series' last slide (A35 slide 6), with B08's step.**
- Above the band, in order, in the 952 px column from y 64: the evidence line (as today, y 64 to 158); the finding (as today, 48 px semibold on 60 px, y 190 to 430); 56 px; the hinge divider; 40 px; "What you can do"; 20 px; the step.
- The hinge divider: ampersand B from the display master, 56 px tall and 50.87 px wide, in `--oa-color-text-primary-on-newsprint` (ink, never red), centered between two 2 px rules of the same ink with 24 px between each rule and the mark. y 486 to 542. It is `aria-hidden`.
- "What you can do": style `label` at the card's floor, 36 px on a 1.4 line, upper case with the label's own letter spacing, `--oa-color-text-primary-on-newsprint`. This is the form A43's page headings take (`.dc-h2`). y 582 to 632.
- The step: style `section` at 56 px on a 1.1 line, `text-wrap:balance`, the law's number kept whole on a line (`law_whole()`). With the trial sentence it takes three lines, y 652 to 837. Four lines end at y 899; that is the limit, about 110 characters. The band starts at y 983.
- The band: 367 px (64 + 98 + the source's three lines, 141, + 64), its top at y 983. The wordmark at x 64, y 1047. "Slide 6 of 6" on the wordmark's row as in 3.3 (its line box at y 1059). The source line 824 px wide at y 1145 to 1286, beside the lockmark, which does not move.
- Rule 05.1: the builder's kit build of this slide with a 343 px band read 67.7 percent Newsprint. Each px of band is 0.074 of a point, so 367 px reads about 65.9 percent, over the floor of 60. ES reads the figure from the kit's own check.

**3.5 The LinkedIn document's pages (A43).** The band stays 224 px, so no page's words move. It holds one row, as the Substack share image draws its band and as lockup L3 sets its parts: the wordmark, the place words and the lockmark, each centered on the lockmark's middle.
- The wordmark: x 64, y 1213 (87 px under the band's top at y 1126).
- The place words ("3 of 6"): today's style, right-aligned to x 872, which leaves 48 px before the lockmark; baseline on the wordmark's baseline (line box at y 1225 to 1272).
- The lockmark: unchanged (x 920, y 1190).
- Page 6: its heading in the label style reads "What you can do"; the step takes the tagline's place and style (`.dc-tag`, 73 px on a 1.08 line), four lines or fewer; the body follows as today; the tagline closes the page as its sign-off, in the body's size (47.8 px) and weight 600 on its two lines, its last line 64 px over the band (ending at y 1062). No hinge divider on this page: the page turn is the break, and one ampersand in ink a series is enough.

**3.6 The story (A36), with FE9-09's line over the two figures.** A story has no band that holds words, so the wordmark stands on the lockmark's row, on Newsprint. All of it stays inside the safe box (x 65 to 1015, y 269 to 1248).
- The kicker, y 269 to 308, as today. The headline at 110 px on two lines, y 348 to 557; the trial words "State prison rates" and "ran from 96 to 652." each hold one line of the 950 px box.
- 64 px, then one line that says what both figures count: `.so-t` (36 px on 47 px, regular, primary ink), 950 px wide. The trial words take two lines, y 621 to 715.
- 24 px, then the two figures side by side in two columns of 459 px with 32 px between (x 65 and x 556): each figure in today's style (`.so-fig`, 104 px), then 8 px, then its state's name at 56 px bold on a 67 px line (body family, primary ink). y 739 to 918. Stacked, as today, the two figures with their names run 414 px and do not fit over the source line; side by side they also read as the comparison they are.
- The source line: 950 px wide (it no longer shares its rows with the lockmark), three lines, y 986 to 1127, 68 px under the names and 48 px over the wordmark.
- The wordmark: x 65, y 1175, in its Newsprint-ground colors, centered on the lockmark's middle. The lockmark: unchanged (x 919, y 1152).

**3.7 TikTok's photos (A40).** The wordmark stands on the lockmark's row here too, inside TikTok's safe box.
- The wordmark: x 120, y 1187, in its Newsprint-ground colors, centered on the lockmark's middle. It ends at x 576, 108 px before the lockmark (x 684, y 1164, unchanged).
- The place words ("3 of 5") cannot share that row: 660 px hold the wordmark, its clear space and the lockmark and no more. They move up, to y 1095 to 1139 at x 120, 48 px over the wordmark.
- So a photo's own words end at y 1071 or above (24 px over the place words), where today they may run to y 1192. Photos 1, 2 and 4 hold this today. Tried with the finding's words:
  - Photo 3: the headline on three lines (y 256 to 570); the body at 44 px on 56 px takes seven lines and pushes the record line 16 px into the place words. Set the body at the photo's middle size, 41.86 px on a 56 px line (`k40(15)`), 660 px wide, six lines or fewer; if it needs a seventh, set it at 36.28 px on 47 px. The record line follows 24 px under it and ends by y 1071.
  - Photo 5 (B08): the step as the headline, 110 px, two lines, y 240 to 449; 32 px; the how at 36.28 px on 47 px, 840 px wide, five lines, ending at y 716, over TikTok's buttons at y 840; 32 px; the source line at 36.28 px on 47 px in `--oa-color-text-secondary-on-newsprint`, 660 px wide, six lines or fewer (about 200 characters). Today's source takes seven lines and ends at y 1077; one qualifier moves to the description, which Rule 23.20 makes the full record.

**3.8 The figure on a one-figure card (B23, FE9-08).** The figure is the card's largest type.
- `.sp-fig`: the largest whole px size from 106 to 240 at which the figure holds one line of the 952 px live box, `white-space:nowrap`, 64 px under the headline (80 px today). The counts line follows 16 px under it, as today.
- Measured in the figure style: "274" is 457 px wide at 240 px and "30" is 305 px, so both draw at 240 px. "$1.38 billion" is 1,328 px wide at 240 px, so it draws at 172 px (952 px wide). "$1,384.1 million" does not fit at 106 px, which is why the card takes B21's unit.
- The size comes from the figure's measured width, never from a count of characters: the sketch's estimate of 0.6 em a character would set "$1.38 billion" at 122 px. The kit's check then holds the figure to one line inside the live box and stops a card whose figure would fall under 106 px.
- With the figure at 240 px the X card's words end at y 790 and the Threads card's at 837.

**3.9 The chart card (A34; DV).** The portrait card's title sets one step smaller, 48 px in place of 56 px, by chart S95's own label `card_title: [48, 40]`; the square crop keeps 40 px. The builder's kit build drew the plot 332 px tall with that one setting (192 px today), with no fault. The title then takes four lines and the plot is taller than the title. The setting belongs to the card form, so chapter 14's plate of S95 does not change.
- The chart card takes no wordmark. Its foot is the chart kit's own drawing, which this chat does not open, and its last line already prints our name: "Chart: Oath & Action". It keeps that line and its lockmark. See "Not made".

**3.10 The caret under a slide's own step (FE9-14).** Under the disc of the step a slide tells (slides 2 to 5 and the four squares): a solid triangle in `--oa-color-text-primary-on-newsprint`, 24 px wide and 14 px tall, its point up, centered on the disc's middle, 10 px under the disc's foot. On the tracker row as the cards draw it (2.7755 times its 343 px layout), disc n's middle is at x 64 + 2.7755 × (12 + 63 × (n − 1)): 97 for step 1, 622 for step 4, 797 for step 5 and 972 for step 6. The disc's foot is 83 px under the row's top, so the caret stands from 93 to 107 px under it. It claims no status: no ring, no red, no word. The first slide and the last carry none.

### Spec 4. B10 with B16: the atlas home faces the reader (EA; `atlas-page.mjs`, A11, A17, A20, and the locator on every record page)

Tried on `20261122_Atlas-Home-Page.html` at 1440 by 900, 1024 by 768, 390 by 844 and 360 by 800 px, with a question pressed and at rest (`S/a2/DD/t4_atlas.cjs`; pictures `t4_atlas_*.png`). The markup is the accessibility lead's R13 and R14; the measures are below. The y figures are from today's page, whose masthead is 140 px at 1440 px; with Spec 2's 80 px bar each falls 60 px.

**4.1 One order at every width.** Inside `main`: the title band; the section "Start from a question"; the drawing's section; then the rest as today. No `order` in the style.

**4.2 The title band.** The `h1` and two sentences (ED's), at every width. The switch leaves the band. The band keeps today's styles: from 64em the `h1` on columns 1 to 4 and the sentences on columns 5 to 10 in `body-small`; under 64em the sentences under the band in `body`.
- 1440 px: the band stands 104 px with the two trial sentences on three lines.
- 390 px: the `h1`'s band y 117 to 193, then the two sentences on six lines, y 217 to 380.
- No "Start from a question" link and no link in the intro to the questions (R13). The intro's words "the drawing of the whole system" may link to the drawing's section; if ED keeps those words, make them that link, underlined 1 px in the text's ink.

**4.3 The section "Start from a question".** Today's band (`.wa-sband`: the `h2` and its lede) and today's five groups, moved up. The band's top margin is 32 px here in place of 80 px, and 24 px under 48em, since it follows the page's head.
- 1440 px: the band y 277 to 413; the group labels at y 445; the first question at y 475; the five groups end at y 815, so all sixteen questions stand on the first screen.
- 390 px: the band y 404 to 536; the first question at y 598.5; four questions and the next group's label stand on an 844 px screen. At 360 by 800 px the first question is at y 638.

**4.4 A pressed question's answer, under its own group.** Each group's answers follow that group in the markup, as children of `.wa-hubs` (R14).
- The grid: `.wa-hubs` takes `grid-auto-flow:row dense`. Each `.wa-answer` in it takes `grid-column:1/-1`, `margin-top:8px` and `margin-bottom:8px`, which with the grid's 24 px gap sets it 32 px under the groups and 32 px over what follows. It keeps today's 2 px rule in `--oa-color-border-strong` across the full row and its 16 px of padding under the rule.
- Everything inside the answer is held to the eight-column measure: `max-width:866.7px` on each child from 64em; the full column under it.
- 1440 px and 1024 px: the five groups keep one row and the answer opens across the row under them. At 1440 px, with the third question of the first group pressed: the question at y 601, the answer's rule at y 847, its head at y 865 and its heading at y 925. On a 900 px screen with the 80 px bar the head and the heading are in sight when the question is pressed.
- 390 px: the answer opens under its own group. With the same question pressed: the question at y 702.5, the group's foot at y 824.5, the answer's rule at y 856.5, 154 px under the question. Today the answer opens 1,415 px under it.

**4.5 The answer's head.** New first child of each `.wa-answer` (`div.wa-reach`): the locator, then one paragraph with the sentence and the link.
- The locator: Rule 12.7's drawing at its own size, 88 by 41 px, from the renderer's own `LOC` table, with the reached parts filled. Unreached parts: fill `--oa-color-surface`, stroke 1 px `--oa-color-graphic-subtle`. Reached parts: fill and stroke `--oa-color-graphic-essential`. These are the paints `.wa-loc` uses today. `flex:none`, `aria-hidden`.
- The paragraph: `.wa-small` (`body-small`), no margin: the sentence a pressed question already sets ("This question reaches Wealth, Your household and Technology."), then the link "See these parts on the drawing": the text's ink, underlined 1 px with `text-underline-offset:.2em`, 2 px on hover, `display:inline-flex;align-items:center;min-height:var(--oa-size-target-touch)`, `white-space:nowrap`.
- Layout: `display:flex;align-items:center;gap:12px`, 16 px under it before the heading.
- 1440 px: one row, 44 px tall: the locator, the sentence and the link on one line.
- 390 px: the locator at the left and the words beside it in a 250 px column, the sentence on two lines and the link on a row of its own, 92 px in all. At 360 px the sentence takes three lines, 116 px.
- The visible status line under the groups goes from sight (the `vh` class, R14) since the head now shows its sentence.

**4.6 "Who can change this".** One paragraph after the short answer's paragraph, 12 px under it, in the answer's own style (`.ws-p`): the label "Who can change this:" in bold, then the bodies, set off by semicolons, with a full stop. Where a guide exists, "What you can do:" follows in the same form, 12 px under, with its link in the text's ink, underlined 1 px. The claim's disclosure follows as today.

**4.7 The drawing's section.** A section of its own with a band in the form of every other section's (`.wa-sband`): the `h2` (ED's words; the trial used "The whole system") and, as its lede, the sentence that holds the counts with their `data-count` spans. The switch "Show every variable" stands in the band.
- From 64em the band is a grid of two columns, `minmax(0,1fr) auto` with 32 px between: the `h2` and the lede at the left, the switch at the right, centered on the band's height. Under 64em one column: the `h2`, the lede, then the switch 16 px under it at the left.
- The lede keeps `.wa-lede`'s style, 8 px under the `h2`.
- The switch keeps its drawing, as it stands on Charcoal in the title band today.
- 1440 px: the band stands 154.5 px (the lede on two lines), 80 px under the questions' section, and the drawing starts 48 px under it. 390 px: 216 px; 360 px: 240 px.

**4.8 A reached part on the drawing.** While a question is pressed, each box and each card it reaches (`[data-lit="true"]`) takes Rule 17.10's selected band: ground `--oa-color-state-selected-band` (White on Newsprint, Prussian on the dark page) and a 4 px bar in `--oa-color-border-strong` on its left edge, drawn inside the box (`box-shadow:inset 4px 0 0 var(--oa-color-border-strong)`), so no word moves. Its line "The question you pressed reaches here" stays, in its place and style. The other parts keep today's muted edge. The arrows do not change. Tried at 1440 px with three parts reached: Wealth, Your household and Technology read as one set at a glance. DV signs this against the atlas visual system.

**4.9 The locator on a record page, at every width (DR-478, R15).** The link `a.wa-loc` holds the 88 by 41 px drawing and its sentence in sight.
- The sentence: style `data-label` at regular weight (13 px on a 1.3 line), the text's ink, underlined 1 px with `text-underline-offset:.2em` as the breadcrumb's links are, 2 px on hover. `max-width:14em`, so it sets on two lines beside the 41 px drawing.
- From 48em: the link stands at the right end of the breadcrumb's row, as the drawing does today. The sentence stands at the drawing's left, 12 px from it, its lines set flush right, so the drawing still holds the page's right margin (`display:flex;flex-direction:row-reverse;align-items:center;gap:12px;text-align:right`).
- Under 48em, where R15 leaves the wrap to me: the link takes a row of its own under the breadcrumb's list (`.wa-crumbs{flex-wrap:wrap}`, `.wa-loc{flex:0 0 100%}`), 8 px under it, with the drawing at the left and the sentence at its right, 12 px from it, set flush left (`flex-direction:row;text-align:left`). At 390 px the sentence has 250 px and takes two lines.
- The link's box is 44 px tall or more at every width (`min-height:var(--oa-size-target-touch)`).
- The rule that hides `.wa-loc` under 48em goes.

**4.10 The three part questions (B16).** "Who owns what?" in Wealth's box, "Who gets heard?" in Voice's and "Who do the rules serve?" in Policy's, in today's place and style (`.q`). At 1440 px each holds one line of its 196 px box: the first two measure 113 and 112 px, and the longest question that holds one line today, "Who checks their work?", measures 159 px. On the phone's cards each holds one line. The seven questions then read as one set, each one line.

### Spec 6. B09: an Act piece shows how (EW; `web-site.mjs`, A08 and A07)

Tried on the starting commit's Act page at 1440, 390 and 360 px and its article at 1440 and 390 px (`S/a2/DD/t6_act.cjs`; pictures `t6_act_*.png`, `t6_sheet.png`). The y figures are from the starting page, with its 140 px masthead at 1440 px.

**6.1 "In short".** One paragraph straight after the `h1`, class `ws-short`, with its label run in: "In short:" in bold, then ED's sentences. This answers R7's question: the label is run in, so the block is a paragraph and takes no heading. Three sentences do not need a heading of their own, and a run-in label keeps the block close under the headline on a phone.
- Style: `body` (17 px on a 1.6 line), `--oa-color-text-primary`, `text-wrap:pretty`, `max-width:var(--oa-layout-measure-body-ideal)`. A 2 px rule in `--oa-color-border-strong` stands on its left edge, with 20 px between the rule and the words (`padding-left:20px`), and no padding above or below. No ground, no box.
- Space: 32 px under the `h1` (the opening column's own rule for what follows the headline) and 24 px over what follows.
- From 64em it stands over the intro, which keeps its place and style. Under 64em it stands in the intro's place: the intro takes `display:none` (R7).
- 1440 px: five lines in a 542 px box, y 652 to 788; the intro follows at y 812.
- 390 px: eight lines, 217.5 px, y 439 to 656, where the intro took 313.5 px. At 360 px, nine lines, 245 px.

**6.2 The phone's link to the steps.** Under 64em, one link under "In short", 12 px under it and before the status panel: "How to send a comment", style `ui`, the text's ink, underlined 1 px with `text-underline-offset:.2em`, 2 px on hover, `display:inline-flex;align-items:center;min-height:var(--oa-size-target-touch)`. Absent from 64em.
- Its place is the creative director's ruling ("with the link to the steps under it") and the builder's drawing, so the link stands on a phone's first screen, at y 668 to 712 at 390 px. The finding and R7 set it under the "As of" line, which is below the panel and the ask, at y 1689. R7's markup holds; only its place in the opening column moves. See "Requests".
- With 6.1 and 6.2 the page's first ask stands at y 1477 at 390 px; today it stands at y 1516.

**6.3 The calendar download.** Under each ask's address line, in the status panel and in the comment panel: Rule 18.14's link with its 24 px icon and its words. On the panel it is drawn quiet, so the red ask stays the panel's one filled control: no fill and no edge (`background:transparent;border-color:transparent;padding-inline:0`), the words in the panel's primary ink, underlined 1 px, 2 px on hover; the icon in the same ink; 8 px between icon and words; `min-height:var(--oa-size-target-touch)`. 8 px under the address line.
- 1440 px: one line in the comment panel (449 px wide); two lines in the status panel's 373 px column, 60 px tall, so the status panel grows 68 px.
- 390 px: two lines, 60 px, in both panels.

**6.4 The mailing address.** In "How to send a comment", the sentence that leads to the address ends on its colon; then the address on its own four lines; then the button; then the sentence on confidential information as a paragraph of its own.
- The address block: `body`, 16 px under the sentence, with the same 2 px rule and 20 px as "In short". The two blocks are one device: words set apart from the running text.
- The button "Copy the address": Rule 18.13's button unchanged (44 px tall, its icon, a 1 px edge), 12 px under the block, at the block's left edge. Its status line stands under it as chapter 18 sets it.
- The next paragraph stands 16 px under the button.
- 390 px: the block 109 px, the button 191 by 44 px. At 360 px the first line of the address wraps and the block stands 136 px.

**6.5 The article's hinge divider (A07).** Before the last section's heading: the kit's own `.ws-hinge` as the Act page draws it (ampersand B 21 by 24 px between two 1 px rules, in `--oa-color-identity-hinge-divider`, the width of the text column), 80 px over it and 48 px under it. Then "What you can do" in the `label` style, `--oa-color-text-secondary`, 8 px over the section's heading, whose top margin goes to 0.
- 1440 px: the divider at y 2647.5, the label at y 2719.5, the heading at y 2745.7, each 533 px wide. 390 px: the same spaces at the column's 350 px.
- The Act page's own divider takes the same label over "How to send a comment" only if ED's rule row says so; the drawing is the same.

### Spec 8. B31: the lever lands first (EM; `stage_c_identity_ch17.py`, `stage_c_ch17_build.py`)

Read against EM's build as it stood in `stage_c_identity_ch17.py` at 16:16 UTC, which had these timings in before this spec. The timings below are that build's and they are right; one thing in its still view changes. The hinge keeps today's order and takes no change.

**8.1 The order and its times, each a sum of chapter 17's tokens.**

| Part | Starts | Lasts | Behavior (Rule 17.5) | Easing |
|---|---|---|---|---|
| The lever, at bottom right | 0 ms | `standard`, 200 ms | Land: from 112 percent of its size to its true size, in sight from the first frame | `enter` |
| The six links | `standard` + `stagger`, 240 ms | `standard`, 200 ms | Draw: each from its end at the lever's side, so a level link grows from its right end (`transform-origin:100% 50%`, `scaleX` 0 to 1) and an upright link from its foot (`transform-origin:50% 100%`, `scaleY` 0 to 1). All six start together | `enter` |
| The eight nodes | `lever` − `standard`, 360 ms | `standard`, 200 ms | Land together, as the lever did, hidden until they start | `enter` |
| At rest | `lever`, 560 ms | | The master, pixel for pixel | |

The nodes start one `fast` duration, 120 ms, after the links start, so the links are 90 percent drawn when the nodes appear (the `enter` curve at 0.6 of its time). The lever and the links never leave signature red and their own inks. Both grounds and both sizes (the 48 px master at 48 px and the display master at 120 px) play the same times.

**8.2 The still view: three frames, each true to its instant.**
- "First frame", 0 ms: the lever alone at bottom right at 112 percent, in the dashed square that marks the field. As built.
- The middle frame changes. As built it is labeled with 440 ms and draws the lever and six whole links with no other node. No instant of the motion looks like that: the nodes are in sight from 360 ms. Draw it at 360 ms, the instant before the nodes show: the lever at its true size and each link at 90 percent of its length from the lever's side (`scaleX(0.9)` and `scaleY(0.9)` on the same origins). Label it "Links drawing" with 360 ms, and say in its line that the nodes land next. At the 48 px size each link stops 4 px short of its far end.
- "Last frame", 560 ms: the master. As built.

**8.3 Reduced motion.** With the reader's setting on, the six durations are 0 ms and Play shows the master at once (R26). The still view carries the order in words, so nothing is lost.

**8.4 The words.** Rule 17.6's row and the timeline's four lines give each time as its sum of tokens, as built. The hinge's row, plate and stills stand as they are.

## Requests

## Routine calls

## Not made

## Tested

## Not tested
