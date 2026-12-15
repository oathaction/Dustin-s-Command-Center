# Apply 3: design notes

Design director (DD). December 15, 2026. Print specifications for Engineer P (EP), Engineer I (EI) and the editor (ED). This file is DD's only file in the repository.

## Status

- Notes started 21:04 UTC.
- Specs 1 to 9 (the first group: B24, B25, B29's cover, B13): first save 21:22 UTC. EP, ED and DV can build from them. Figures marked "scratch" were built by the kit in DD's scratch copy; a figure marked "from the builder" is the print builder's and waits for DD's own build.

## How to read a spec

- Every measure is in points on the piece's own grid. For the brief (`report-page.mjs`): `U(n)` is baseline unit n, 16.5 pt a unit, counted from the top trim; `x` is column 1's left edge (48 on a recto, 60 on a verso); `SPAN(k)` is k columns (12 is 504 pt, 10 is 418, 8 is 332, 6 is 246); `LIVE_W` is 504; `MAIN_W` is 332. Style names are the keys of `STYLES`. For the poster (`print-piece.mjs`, `p06_poster`): the sheet is 1,728 by 2,592 pt, the margin 96, the baseline 48, the styles the keys of `SIGN`.
- "Scratch" means: built by the kit's own command in `S/a3/DD/proj/` with `--out`, `--exports` and `--plates` in scratch. The scratch copy holds the builder's patch and DD's own trial switches. Before any change it rebuilt pages 1, 5, 10, 13 and 19 of the brief byte for byte with the repository's exports.
- A room for words is given as style, measure, lines, and characters a line. The characters are counted from lines the kit set, so they are close and not exact. The kit's line check is the judge: a last line of one word, or of under 12 characters, stops the build.

## Specs

### Spec 1. Page 10: the route under its own title and guide (B24; FE8-01)

Function: `TEMPLATES['system-map']`, the full-page form (the second definition, after `sysmap_one`), in `report-page.mjs`. Chart S100, `labels.row_gap`, is DV's.

| Part | Today | Spec |
|---|---|---|
| Kicker | `head()`, U(3), 49.5 | No change |
| Evidence line | `evidence(n, U(5))`, 82.5 | No change |
| Chart title | Not printed | `T('h3', x, U(7), LIVE_W, tx(d.spec.title), { tag: 'h2', attrs: 'data-part="chart-title"' })`. H3, 20/22, baseline 115.5, one line. A second line is a build fault |
| Reading guide | Not printed | `T('caption', x, U(8), LIVE_W, tx(d.spec.reading_guide), { k: 'reading_guide', attrs: 'data-part="reading-guide"' })`. Caption, 10/13.75, baseline 132, one line of 504 pt. A second line is a build fault |
| Drawing | `place_chart(d, x, U(6))`, top 99, limit 577.5 pt | `place_chart(d, x, U(9))`, top 148.5. It ends by U(41), 676.5, so the limit in the fault's message becomes 528 pt |
| S100's row gap | 27 kit px (733 kit px, 575.9 pt) | 6 kit px, by DV. Three gaps of 21 kit px less: 670 kit px, 526.4 pt, ending on 674.9 (scratch, 21:23 UTC: the kit drew it 526.429 pt tall from 148.5, with no fault) |
| Source line | U(42), 693 | No change |

- The words are the spec's own, read at build: `d.spec.title` ("Every step belongs to someone.") and `d.spec.reading_guide`. No word is typed in the words module, so the page cannot drift from the chart.
- Order in the markup, which is the reading order: kicker, evidence line, title (`h2`), guide, drawing, source line.
- The title's baseline, 115.5, is the baseline of page 11's headline's first line, so the spread's two heads stand level.
- Where this leaves the sketch: the sketch set the title on 107.25 and the guide on 123.75 with the drawing from 132 and a row gap of 13. The builder's own note says the title's capitals stood 10 pt under the evidence line and the head read close. Here the title stands 18.5 pt under the evidence line and the lane names a full unit further under the guide, every baseline on a whole unit. The cost is a row gap of 6 where the finding said "about 13".
- If DV's test of the drawing at 6 kit px shows a link or an arrowhead crowded, the fallback is a row gap of 10 with the drawing from U(8.5), 140.25, ending on 676.1 (scratch, 21:13 UTC, no fault on the page). The title and the guide keep U(7) and U(8).
- Rule 24.9's row and the caption of `s-24-9-correct` are ED's, in FE8-01's words.

### Spec 2. Page 11: the guide (B24; FE8-01)

Function: `TEMPLATES.evidence`. Words alone: `budget.reading_guide` becomes ED's one sentence (FE8-01 gives "Public hours is the dark bar."). Room: body, 11/16.5, 332 pt, two lines at most, about 58 characters a line. Nothing on the page moves: the measure line, the evidence line on U(20) + d2 and the drawing keep their places, and the guide gives back one line of the band above the evidence line.

### Spec 3. Page 13: the six events as a numbered list under the axis (B24; FE5-15, FE8-04)

Functions: `TEMPLATES.timeline` in `report-page.mjs` (EP); chart S110 with a `listed` key in the timeline form (DV). Started from the builder's patch, which fitted (hunk at `TEMPLATES.timeline`, and `timeline.js`); its measures are kept but where a line below says otherwise.

The drawing (DV): with `labels.listed` true the lane holds its line, the six numbered discs and the year labels, with a tick at each January 1, and no label and no leader. The builder's drawing stood 179 pt with its list, where today's stands 259.

The list (EP), drawn by the page under the drawing:

| Measure | Value |
|---|---|
| Columns | Two, of three rows each, across the eight text columns: column A from `x`, column B from `x + 172`. Each column is 160 pt: the number in a 12 pt box, then the row's words from 14 pt in, 146 pt wide |
| Order | Down column A, then down column B: 1, 2, 3, then 4, 5, 6. The markup holds them in that order |
| First baseline | `l0 = snap(cl + SYS.b + d.h * K_PRINT + 22)`: the first unit 22 pt or more under the drawing's foot (330, U(20), in the builder's drawing) |
| Pitch | Three units, 49.5 pt, from one row's first baseline to the next |
| Number | The `railhead` style (Inter 600, 10/13.75), tabular, hidden from a screen reader if AL's ruling makes the list an ordered list |
| Date | Run in at the head of the row, Inter 600, written in full with its period: "September 15, 2026." |
| Words | The `caption` style, 10/13.75, after the date on the same line. One period closes a row; a row that ends "p.m." takes no second one |
| Lines | Three at most a row. A fourth is a build fault |
| Notes | `nb = snap(list_end + 33)`, where `list_end` is the lower of the two columns' last baselines; the source line stays `nb + U(3)`; the rail still starts on `nb` |

- The words: six rows from ED's module (the brief gives ED "page 13's six list lines and event 3"). A proposed slot: `timeline.list`, six entries of `{ date, text }`. The build checks each date against the data file's timeline rows, as `follow_up()` reads them, so the list and the discs cannot disagree. Room for a row: 146 pt, three lines, about 27 characters a line with the date counted, so about 75 characters in all. FE4-01's event 3 with its date is 78 characters; DD's scratch build with those words reports under "Confirmed in scratch".
- Tags: AL rules on the list's markup (the brief gives AL "page 13's axis with its numbered list"). The drawing asks only that the six rows read in number order and that each number is read once. Page 17's checklist (`ul.rp-checks`) is the form the template already holds.
- The builder's fault line stays: if `nb` falls under U(35) the page stops.
- Where this leaves the finding: FE8-04 reckoned the drawing with its list at about 150 pt; it stands 179, because each row takes two or three lines in its column. The page's foot gains about 80 pt of open paper, which stays open.

### Spec 4. Page 19: two new blocks, the first a labeled slot (B24; FE8-08; DR-489)

Function: `TEMPLATES['notes-colophon']`. Started from the builder's patch, which hung both blocks from the citation on the upper mass's 33 pt spaces and fitted. The first block changes form under DR-489: it is a slot, drawn as the About page draws one (`web-site.mjs`, `.ws-slot`: a dashed edge, a label, one sentence).

With `sb = snap(ch + SYS.b + (cl - 1) * SYS.b + 33)`, the first unit 33 pt or more under the citation's last line (346.5 today, with a two-line citation):

| Part | Measure |
|---|---|
| Head 1, "How to correct it" | `T('h4', x, sb, MAIN_W, …, { tag: 'h3' })` |
| Slot box | An `<i>` hidden from a screen reader: left `x`, top `sb + 13.75`, width `MAIN_W` (332), `box-sizing:border-box`, border 0.75 pt dashed `--oa-color-border-strong-on-newsprint`. Its foot is 13.75 pt under the sentence's last baseline, so with a two-line sentence it stands 66 pt tall, four units |
| Slot label | `T('label', x + 12, sb + U(2), MAIN_W - 24, …)`: the label style, 10/13.75, capitals, one line. ED's words (the About page's label is "Waiting for our editor’s words", 29 characters; the room is 308 pt, about 40 characters in capitals) |
| Slot sentence | `T('body', x + 12, sb + U(3), MAIN_W - 24, …, { k: 'correct_slot' })`: body, 11/16.5, 308 pt, two lines at most, about 54 characters a line. A third line is a build fault |
| Head 2, "What comes next" | `sb2 = snap(box foot + 33)`: 462 today. `T('h4', x, sb2, MAIN_W, …, { tag: 'h3' })` |
| Text 2 | `T('body', x, sb2 + SYS.b, MAIN_W, …, { k: 'next_text' })`: body, 332 pt, three lines at most, about 58 characters a line |
| Colophon | Its own rule stays, and its fault now reads from the last new line: the colophon's first line stands 33 pt or more under text 2's last line |

- As built in scratch (21:13 UTC): head 1 on 346.5; the box from 360.25 to 426.25; the label on 379.5; the sentence on 396 and 412.5; head 2 on 462; text 2 on 478.5 and 495; the colophon's first line on 544.5, 49.5 pt under. A three-line citation moves all of it down one unit and still leaves the 33 pt.
- The slot makes no commitment, so its sentence says what the part will hold and nothing the publication will do (DR-489). "What comes next" prints and is Illustrative under the page's label.
- Proposed slot names for ED and EP: `notes.correct_head`, `notes.correct_slot` (`label`, `text`), `notes.next_head`, `notes.next_text`.
- Where this leaves the sketch: the sketch printed FE8-08's two correction sentences as body text. DR-489 holds those sentences back, so the block is drawn as a slot. The box is the print twin of the web slot's dashed edge, at the brief's own keyline weight.

### Spec 5. Pages 12 and 16: the alignments (B24; FE8-19)

**Page 12, the wrapped label.** No change. On today's proof the evidence chip and the wrapped "Illustrative data" chip both start on x 60.0 pt, box to box (measured on the export, 21:19 UTC). Chat 15c's fix (CD-S14, the 6 pt space in `evidence()`) made it. The reviewer's "a little to its right" is the outlined chip's own 0.75 pt stroke before its letters. Two boxes align by their edges, and moving the outlined box 0.75 pt left would break that. See "Not made".

**Page 12, the two lists.** Function: the report's own style block in `report-page.mjs` (the rule after `.rp-cards{transform-origin:0 0}`), scoped to the report's cards. No chart spec or form changes.

- Add: `.rp .rp-cards .oac-h-cards>.oac-h-item{border:0;border-top:1.432pt solid var(--oa-color-border-strong-on-newsprint);padding:14px 34px 0 0}`. Inside the cards' zoom of 1.0476 that draws a 1.5 pt Charcoal head rule, page 3's weight (`RULE(cx, U(17) + dy, w, 1.5, …)`), with no side and no foot edge.
- The right padding of 34 kit px is today's two side paddings and two edges together, so each list keeps today's measure and every line breaks where it breaks today. With no right padding the wider measure set "never" on the first line and left "held" alone on the second (scratch, 21:23 UTC).
- Each list then starts on its column's left edge, x 60 and x 318, under its figure and its note, and the two lists no longer need one height.
- The cards keep `place_chart(d, x, U(30))`: the rule's top edge on 495.
- DV sees page 12 as built, since S103's drawing changes there by the page's style alone (Requests).

**Page 16, the date lines.** Function: `TEMPLATES.ask`, the `T('headline', rx, U(19), …, { cls: 'rp-tab', attrs: 'data-part="date"' })` block.

- Measured on today's proof: the card's keyline runs from 60 to 564; the step's text starts on 72.4; "November 2026" runs from 319.5 to 554.25, which is 2.25 pt past its own 234 pt box and 9.75 pt from the keyline's outer edge.
- Spec: add `style: 'letter-spacing:-0.032em'` to that block alone, where the Headline style sets -0.025 em. Twelve letter gaps at 32 pt take 2.69 pt, so the line ends on 551.56, 12.4 pt inside the keyline's outer edge, the mirror of the left.
- All three date lines take the value, so the block stays one setting.
- This block is a date set as a figure (`rp-tab`), so it stays out of B26's word space in stage 3 (Spec for B26).
- The finding offered tracking or one size step down. The scale holds no step between 32 and 20 pt, so tracking is the only way that keeps the scale.

### Spec 6. Page 5: the resident's question across twelve columns (B25; FE4-03)

Function: `TEMPLATES.narrative`, the short form. From the builder's patch (`p5w`), which fitted.

- The quote: `T('quotexxl', x, U(7), LIVE_W, …)` where today's measure is `SPAN(10)`. Quote XXL, 44/49.5, four lines on 115.5, 165, 214.5 and 264. The hung mark stays (`rp-hang`).
- The attribution keeps its rule: the first unit 33 pt or more under the quote's last line, so 297, U(18), where today's is 346.5. Its measure stays `SPAN(10)`.
- The main column and the rail keep theirs: three units under the attribution, so from 346.5 where today's start on 396. Every block under the quote rises 49.5 pt.
- The words are FE4-03's question in ED's form, 103 characters. A no-break space joins "5" to "p.m.". The page holds five lines at most; a sixth is a build fault, as today.
- The photograph form (`narrative_photo`) keeps its ten columns at 21/27.5.
- Rule 24.10's new row is ED's.

### Spec 7. The cover: title, paragraph, ampersand B and the contents list (B25, B29; FE12-07, FE4-09, FE2-03, FE8-07)

Function: `TEMPLATES.cover`. The cover keeps today's master file for B (`AMPB`) through stage 1.

| Part | Today | Spec |
|---|---|---|
| Masthead, numeral | 66; 75.75 | No change |
| Kicker and first label | U(7), 115.5 | Spec for B11 (second group): U(6), 99, on two lines |
| Title | `T('cover', x, U(11), LIVE_W, …)`, two lines, 181.5 and 236.5 | The same block with ED's two lines, "Who sets" and "the hours?". Cover style, 59/55. No measure changes |
| Paragraph | `T('intro', x, U(17), SPAN(8), …)`, three lines from 280.5 | The same block. Three lines, on 280.5, 302.5 and 324.5 |
| Ampersand B | `mk(AMPB, 320, 840 - 101.34 * 4.8, 93.29 * 4.8, 102.69 * 4.8, …)`: left 320, top 353.57 | `mk(AMPB, 190, 432, 93.29 * 4.8, 102.69 * 4.8, …)`: left 190, top 432, the same 4.8 pt to the unit (box 447.79 by 492.91 pt) |
| Contents list | `start = 44 - 2 * acts.length`: units 38, 40 and 42 | `start = 31 - 2 * acts.length`: units 25, 27 and 29 (412.5, 445.5, 478.5), each hairline 24.75 pt over its line, `SPAN(5)` wide. Two acts take 27 and 29 |
| Date | U(44), 726 | No change |

- B's place is the builder's option A, which Dustin picked: the beak's right end falls on x 594, 18 pt inside the trim, and the bottom trim alone cuts ink, 75 units under B's top. The builder counted 34.6 percent of B's ink outside the trim, inside Rule 04.8's 25 to 40.
- The list stands two units lower than the sketch's 23, 25 and 27. That is the "more air" Dustin's answer asks for: from the paragraph's last baseline to the first hairline is 63.25 pt, where the sketch gave 30.25. The list's right end is x 251, and it clears B's bowl beside it.
- Rule 05.1 as built in scratch (21:13 UTC, with the first label in): Newsprint 80.1 percent, inside 60 to 85; no dark panel; red 0.03 percent.
- The paragraph's room for ED: intro, 14/22, 332 pt, three lines, about 46 characters a line, so about 135 characters. FE4-09's 146 characters take four lines and end on a widow, where the kit stops. A trial of 136 characters set in three lines.
- The title is also the PDF's title, the citation, the running feet and the alts, which are ED's list.
- Rule 24.5's "Crop of B" row is ED's. Its measure to print: the beak whole and 18 pt or more inside the trim; the bottom edge takes the cut.
- The watermark: no page of the brief carries one. Rule 12.2's watermark plates and Rules 04.8 and 12.4's plates are in the second group, for EI.

### Spec 8. The fits for the brief's other changed words (B25; FE4-01, FE4-09, FE4-10)

No template changes on pages 3, 4, 7 and 14. Page 16 gains one check and page 17 one rule. Each room was built in scratch with the finding's words.

| Page, slot | Style, measure | Room | With the finding's words |
|---|---|---|---|
| 3, `summary.intro` | intro 14/22, 418 pt | Three lines, about 58 characters a line. Today's takes two. Each line over two moves the findings down one unit | A four-line trial of 198 characters built with no fault and reads heavy. Write to three |
| 4, `opener_1.dek` | intro 14/22, 332 pt, from U(39) | Three lines, about 46 a line; the third sits on 687.5 | FE4-09's 146 characters set in three lines |
| 7, `day.intro` | intro 14/22, 418 pt, from U(12) | Two lines, about 58 a line, about 115 characters. A third line builds with no fault and stands 22 pt over the evidence line, where the page's other spaces are 33 or more | FE4-10's 143 characters take three. Write to two |
| 14, `opener_3.dek` | intro 14/22, 332 pt, from U(39) | Three lines, about 46 a line | FE4-01's 107 characters end on a widow, "same route.", and the kit stops. Rebreak or add a word |
| 16, `meeting.comment.text` | body 11/16.5, 246 pt, from U(35) | Eight lines, about 43 a line, the last on 693. Today's takes six | With FE4-01's two sentences it takes nine and ends on 709.5, in the foot zone. About 30 characters must go. Join "7" to "p.m." with a no-break space |
| 17, `after.report_text` | body 11/16.5, 332 pt, from U(29) | Four lines, about 58 a line (today's limit is two) | With FE4-01's sentence it takes four |

**Page 16, the check (EP).** `TEMPLATES.ask`: a build fault where the `how` block sets in more than eight lines, and the same for the list beside it. The kit holds no such check today, and the ninth line stood in the foot zone with no fault.

**Page 17, the rule (EP).** `TEMPLATES['follow-through']`:
- `report_text` may take four lines (the fault moves from "over 2" to "over 4").
- The check head hangs from the text: `chk = Math.max(U(32), U(29) + (lines - 1) * SYS.b + U(2))`. Two lines keep today's 528. Four lines give 561.
- The checks hang from each other: the first item's baseline is `chk + U(2)`; each later item starts two units under the last line of the item above. Today's fixed pitch of three units goes.
- A fault where any item's last line falls under U(42), 693.
- The day figure and the month stay on U(27), level with page 16's "10".
- With today's three checks (one line, one line, two lines) and a four-line text: head 561; items on 594, 627 and 660, the last line on 676.5.
- With a two-line text the checks close up from today's 561, 610.5 and 660 to 561, 594 and 627, so page 17 moves under B25 whatever the words. The spaces between the checks become equal.

### Spec 9. The poster (B13; FE4-02, FE8-16, FE12-08, FE3-18, with B11's first label)

Function: `p06_poster` in `print-piece.mjs`, the printed form (`NO_PHOTO`), and one new row of `SIGN`. Started from the builder's patch, which fitted. The sketch read a `sketch` object from the words; the apply pass writes the measures into the function. DD built it in scratch at 21:23 UTC as a content file with the kit's own command; the one fault was the access line's label read as a widow, which the access row below removes.

| Part | Today | Spec |
|---|---|---|
| Sign scale | `sdisplayl: ['it', 800, 288, 288, -0.03]` | Add `sdisplaym: ['it', 800, 272, 288, -0.03]`: 272 pt on the 288 pt line. Rule 25.7's size row is ED's |
| Headline | `sdisplayl`, baselines 528 and 816 | `sdisplaym`, the same baselines, two lines: "You get" and "90 seconds.". The second line is 1,512.5 pt wide on the 1,536 pt measure. No ampersand B, so `hinge()` draws none |
| Deck | `sread` 48/72, `PS6(9)`, from 960, two lines | The same block and measure, four lines: 960, 1032, 1104 and 1176. The `LINESETS` entry reads 4. ED's words: FE12-08's standfirst with FE8-16's question line as its last sentence |
| "Bring a question" | Label on 1920 and line on 1968 in columns 9 to 12 | Gone from the drawing, with its `CHECKS` and `GUTTERS` entries. Its words now close the deck |
| Date | `sinfol`, 1584 and 1680 | 1488 and 1584. It keeps +0.03 em (DR-425) |
| Time | `sinfo`, 1776 | 1680 |
| Place | `sinfo`, 1848 | 1752, with its `CHECKS` limit |
| Room | `sinfo`, 1920, `PS6(8)` | 1824 |
| Access line | None | `T('sbring', 96, 1920, PS6(12), runs(W.access, 'pp-chip-s'), { attrs: 'data-part="access"' })`: the 40 pt reading style on 48, two lines, 1920 and 1968, across the twelve columns, with its Illustrative label glued to its last word. A `LINESETS` entry of 2 lines checks it, as the date's and the place's do. It carries no `k`: with one, the kit's line check reads the glued label as a last line of one word and stops the build (scratch, 21:23 UTC) |
| Agenda | Heads on 2064, text from 2160, limit 2304 | No change. The 7 p.m. text is ED's trimmed form (FE4-02) |
| Ask card | 2352 to 2493 | No change. No code placeholder (DR-424) |

- The first label (B11): the kicker's block on 240 keeps the boxed word, and its meaning follows in the sign scale's text size (Inter 400, 30 pt, no capitals, no tracking) on two lines, 240 and 288. With the 272 pt headline the second line stands 35 pt over the headline's capitals. ED's words; the room is 1,536 pt and two lines, about 95 characters a line after the kicker.
- The access line's room for ED: 40/48, 1,536 pt, two lines, about 70 characters a line. FE3-18's 129 characters set in two lines, 1,388.8 and 1,038.2 pt wide. Its date must fall before the event (RL's F3).
- Where this leaves the sketch: the sketch set the access line on 1872 and 1920, with its capitals 19 pt under the room's baseline, closer than the lines of the place above it stand to each other. Here it sits one unit lower, on the two rows "Bring a question" held, 67 pt under the room and 67 pt over the agenda's heads, so it reads as its own note.
- Where this leaves the findings: the headline is 272 pt where FE4-02 said 288, which runs 65.5 pt past the margin. The access line takes two lines in the 40 pt style where FE3-18 said one line in the small style. The deck takes four lines where FE8-16 reckoned three.
- Refused and kept: the date's +0.03 em and no code placeholder.

## Confirmed in scratch

(to follow: the poster, page 10 at a row gap of 6, page 13 with event 3's words, pages 12, 16 and 17)

## Requests

- **DV, S100:** `labels.row_gap` 6 in place of 27, so the drawing stands 526.4 pt at 641 kit px and ends by 676.5 from a top of 148.5 (Spec 1). Test the links and arrowheads at that gap. If it crowds, say so, and EP takes the fallback (row gap 10, top 140.25).
- **DV, S110:** the `listed` key as the builder's patch drew it: the lane's line, the six numbered discs, the year labels and a tick at each January 1; no label, no leader (Spec 3). The page draws the list.
- **DV, page 12:** look at S103's cards as built, under a 1.5 pt head rule with no box (Spec 5). No spec or form changes; the page's own style draws it.
- **AL:** the markup of page 13's list and of page 19's slot (the box is decoration; the label and the sentence are read).

## Routine calls

## Not made

| Code | Source | Where | What is wrong | Suggested fix | Why not made | Status |
|---|---|---|---|---|---|---|
| A3-DD-1 | FE8-19, first part (B24) | A44 page 12, the evidence line | The reviewer read the wrapped label as starting a little to the right of the one above | None | Both chips' boxes start on x 60.0 pt on today's proof; chat 15c's CD-S14 fix made it. The 0.75 pt is the outlined chip's stroke before its letters, and boxes align by their edges | Closed as already made |

## Tested

## Not tested
