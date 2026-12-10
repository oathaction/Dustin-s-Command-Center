# Apply 2: design notes

Oath & Action Brand Guide, Edition 06. December 10, 2026. Written by DD, the design director, for EW, EA, ES, EM, ED, AL and DV. Started 15:48 UTC. Every time in this file is a reading of `date -u`.

This file holds the specs for Apply 2's drawings, in the order the engineers need them. Each spec gives the element, its place, its sizes in px at each width that matters, the kit's own type styles and tokens by name, line counts, and the existing style or drawing it reuses. A class named in a spec exists today in the renderer the spec names unless the spec says "new".

## Status

- 15:48 UTC: started. This turn writes specs only. I edit no file but this one and my scratch folder.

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

**1.2 The step line.** One paragraph in a `.ws-g` wrapper, new class `ws-step`, shown under 90em and absent from 90em (`display:none` on its wrapper), since the Act card is in view there.
- Parts in order: the mark; "You can take part now." in bold (700); the sentence; the link "How to send a comment" (the Act card's own link and address).
- The mark: a 16 px disc filled `--oa-color-text-primary`, 8 px before the words, `vertical-align:-2px`, `aria-hidden`. It is the take-part disc drawn in ink. It is never red: on a 1024 by 1366 px screen the Act card's red disc stands at y 1225, so a red mark here would put two reds on one screen.
- Type: `body-small` (15 px on 24 px), color `--oa-color-text-primary`. The link: style `ui`, underlined 1 px with `text-underline-offset:.2em`, 2 px on hover, `min-height:var(--oa-size-target-touch)`, `display:inline-flex;align-items:center`.
- Layout: `display:flex;flex-wrap:wrap;align-items:center;column-gap:16px`. The words are one flex item and the link the other, so the link stands on the sentence's row where both fit and under it where they do not.
- Under it: a 1 px rule in `--oa-color-border-hairline`, with 3 px between the link's box and the rule. Then 24 px to the band.
- 1024 px: one row, 48 px tall, y 183 to 231. The band starts at y 255.
- 390 and 360 px: the sentence on three lines and the link on a fourth row, 120 px tall, y 182.5 to 302.5. The first cell starts at y 326.5.

**1.3 The pillar cells.** Each `.ws-cell` becomes: the 48 px icon, then a block (new class `tx`) that holds the `h2` and one line under it (new class `ln`). The `h2` keeps its id and holds the word as a link (Spec 2.3) and, where the spec below says so, the arrow.
- The cell: `align-items:flex-start` in place of today's `center`, so the four words share one baseline and the four lines start on one baseline whatever their line counts.
- The icon: today's 48 px drawing, `flex:none`, 12 px to its right.
- The word: today's style and sizes (19 px under 48em, 22 px from 48em, bold). Its line box is set in px so the rows fall on whole pixels: `line-height:28px;margin-top:10px` under 48em and `line-height:32px;margin-top:8px` from 48em. The margin centers the word on the icon's middle.
- The line: `body-small` with `line-height:24px`, color `--oa-color-text-primary` (Newsprint on the Charcoal cell), no margin, `text-wrap:balance`. Words, one per pillar: ED's table.
- 1440 px (four across; the text column is 214 px in cells 1 and 4 and 226 px in cells 2 and 3): Explain's and Connect's lines take two lines, Track's and Act's one. All four cells stand 152 px tall (`min-height:152px` from 90em), y 162 to 314. The word's box is at y 202 to 234 and each line starts at y 234. Today's cell is 112 px. The builder's sketch stood 148 px with each block centered; this form is 4 px taller and puts the four words on one line of sight.
- 1024 px (two across, 472 px cells): every line takes one line. Cells 128 px tall (padding 32, the block 64).
- 390 px: cells 102 px tall with one line; Connect's line takes two lines and its cell stands 126 px. The same at 360 px.
- The arrow: from 90em, on the seam between cells, as today. From 64em to 90em, cell 1's and cell 3's arrows stay on the seam and cell 2's arrow, at the row's end, stands straight after its word, 12 px from it, turned to point down. Under 64em every arrow stands straight after its word, 12 px from it, pointing down, and the cell's right end is empty. Cell 4 has no arrow at any width. The static arrow sits inside the `h2`, after the link, so the `h2`'s own `gap:12px` places it.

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

**2.2 The footer's fifth group.** A fifth `.grp` after Help, new class `grp-theme`, shown from 64em and absent under it. It holds chapter 18's fieldset unchanged (its own radio group, `oa-theme-site-foot`).
- The legend "Theme" is drawn as the other groups' headings: style `label`, color `--oa-color-text-secondary`, `margin:0 0 8px`, `padding:0`, `float:none`. The fieldset: `border:0;padding:0;margin:0;min-width:0`.
- The three choices keep chapter 18's drawing: 44 px tall, 8 px apart, the selected one with its check, bold words and 2 px edge.
- From 90em the five groups span 2, 2, 2, 2 and 4 of the 12 columns (today four groups span 3 each). At 1440 px the groups start at x 64, 287, 509, 732 and 955; the Theme group is 421 px wide and its three choices stand on one row (`flex-wrap:nowrap`), 347 px wide, on the row of each list's first link.
- From 64em to 90em the groups span 2, 3, 2, 2 and 3, so "Who Do They Answer To?" holds one line (it needs 184 px, and two columns give 137 px at 1024 px). The Theme group is 218 px wide: Light and Dark stand on its first row and Match my device on its second, 96 px in all.
- The footer keeps today's height at both widths (436 px), since "Our work" is still the tallest group. Spec 5's list changes that height; the spans above hold with it.

**2.3 The pillar's word as a link.** The word in each cell's `h2` is a link to its part (`/explain`, `/track`, `/connect`, `/act`), and the whole cell is its target: the link's `::after` covers the cell (`position:absolute;inset:0`; the cell is already `position:relative`).
- At rest: the word in the cell's ink, no underline, as today.
- Hover, anywhere in the cell: the word underlines, 2 px, `text-underline-offset:.2em` (Rule 17.9's "Hover, words and links", the form the cards' headlines use). The cursor is a pointer. The line under the word and the icon do not change.
- Focus: Rule 17.9's ring round the word, 2 px in `--oa-color-focus-ring-on-charcoal` with a 2 px gap (`outline-offset:var(--oa-border-focus-offset)`). I tried the ring on the whole cell at −4 px: it crosses the two arrows on the seams. If the accessibility lead rules that the ring must show the whole target, draw it on the cell at `outline-offset:-16px`, which clears the 24 px arrows.

**2.4 The tracker's steps in words.** Under the status sentence of each card that draws a tracker (Track and Act), Rule 18.8's disclosure built on `details` and `summary`, with its own classes (`oa-disclosure`, `oa-disclosure-summary`, `oa-disclosure-label`, `oa-disclosure-chevron`, `oa-disclosure-body`) and two changes for a card: the row is as wide as its words (`display:inline-flex;width:auto`) and takes no rule above or below.
- The row: 44 px tall; the label "The six steps in words" in Rule 18.8's `ui` style; 8 px; the 24 px chevron, down when closed and up when open. Hover underlines the label, 1 px. Focus is Rule 18.8's ring. The chevron says the row opens in place; an underlined label alone, as the sketch drew it, reads as a link to another page.
- Space: no margin above the row, since its 44 px box holds 10 px of air over its words. Closed, `margin-bottom:-10px`, so the "As of" line sits 12 px under the label's line box; open, `margin-bottom:0`.
- Open: the six steps as an `ol` in `body-small`, `padding-left:1.4em`, each on one line at 1440 px (310 px column), 144 px in all, then Rule 18.8's 16 px under the body.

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

## Requests

## Routine calls

## Not made

## Tested

## Not tested
