# Apply 3: design notes

Design director (DD). December 15, 2026. Print specifications for Engineer P (EP), Engineer I (EI) and the editor (ED). This file is DD's only file in the repository.

## Status

- Notes started 21:04 UTC.
- `Specs 1 to 9 (B24, B25, B29's cover, B13's printed form)`: done, EP's, ED's and DV's now, 21:22 UTC. Corrected at 21:24 UTC from DD's scratch builds: Spec 5's card padding and Spec 9's access line.
- `Specs 9b to 17 (the photograph form, B11, B28, B27, the package A fits, the guide's plates, B26)`: done, EP's, EI's and ED's now, 21:47 UTC. The browser gate was shut from 21:33 to 21:50 UTC. Three builds ran after it opened, at 21:51 and 21:52 UTC, and two specs changed on them at 21:55 UTC: Spec 11's record note (it does not fit) and Spec 9b (confirmed). Each spec says what was built, and "Not tested" lists the rest.
- Answers to EP's requests 2 and 3 are in Spec 11 (the tracker's names) and Spec 9b (the photograph form). Answers to ED's request 5 are in "Words and fits for ED".
- 21:57 UTC: one more scratch build of A44, with ED's words and Spec 15's two rules, waited on the gate ("WAIT: load 4.65") and did not run.
- `The look, stage 1`: done, EP's, EI's and ED's now, 22:56 UTC. Twelve fixes (nine Must, three Should) and the rulings on every open item are under "The look, stage 1". The closing board is a later turn.
- `The second look, stage 1`: done, EP's and ED's now, 00:48 UTC on December 16. Eleven fixes met; one new Must, L13, the photograph frame's head.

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
- Where this leaves the sketch: the sketch set the access line on 1872 and 1920, with its capitals 19 pt under the room's baseline, closer than the lines of the place above it stand to each other. Here it sits one unit lower, on the two rows "Bring a question" held, 67 pt under the room and 67 pt over the agenda's heads, so it reads as its own note. Built so in scratch at 21:51 UTC: no fault.
- Where this leaves the findings: the headline is 272 pt where FE4-02 said 288, which runs 65.5 pt past the margin. The access line takes two lines in the 40 pt style where FE3-18 said one line in the small style. The deck takes four lines where FE8-16 reckoned three.
- Refused and kept: the date's +0.03 em and no code placeholder.

### Spec 9b. The poster's photograph form (B13; EP's request 3)

Function: `p06_poster`, the branch `!printed` (the view `photograph`, Rule 25.7's plate; no export). It reads the same words as the printed form, so it takes the new headline, deck, first label and access line. Today's places cannot hold them: the first label's second line (288) meets the 192 pt headline's capitals (292), the four-line deck runs into the frame, and the date at 1488 stands inside the frame.

| Part | Today | Spec |
|---|---|---|
| Kicker and first label | 240 | 240 and 288, as the printed form (Spec 10) |
| Headline | `sdisplay`, 192/192, on 432 and 624 | `sdisplay`, on 480 and 672: one unit lower, so its capitals (from 340) clear the first label's second line by 45 pt |
| Deck | `sread`, `PS6(9)`, from 720, two lines | `sread`, `PS6(12)` (1,536 pt), from 768, three lines: 768, 840 and 912. `LINESETS` reads 3 for this form |
| Frame | `placeholder6(96, 864, 1536, 576, …)`: 864 to 1440 | `placeholder6(96, 960, 1536, 408, …)`: 960 to 1368, 48 pt under the deck's last baseline and 50 pt over the date's capitals |
| Date, time, place, room, access line, agenda, ask card | As the printed form's today | As the printed form's in Spec 9: 1488 and 1584, 1680, 1752, 1824, 1920 and 1968, 2064 on, 2352 |
| "Bring a question" | Label and line in columns 9 to 12 | Gone from this form too. No form reads `bring`, so ED may take the key out |

- Built in scratch at 21:51 UTC as a content file in the photograph form, with ED's words: no fault, three exports written. The deck set three lines. By Inter's advance widths they are 1,450.2, 1,471.7 and 845.3 pt on 1,536.
- The frame changes shape: 1,536 by 408 pt is 64:17, about 15:4, where today's 1,536 by 576 is 8:3. Three things Dustin approved take the height: the first label's second line, the deck's third line and the access line. A frame of 8:3 at full width would need 168 pt more than the sheet has. **Words for ED:** the art direction line that says "8:3, cropped from a 3:2 original" becomes "15:4, cropped from a 3:2 original", and any row of Rule 25.7 that states 8:3 or 576 pt follows. This is a change to an approved plate's frame that no answer names, so it goes to the main session (Requests).
- The art direction lines fit the 408 pt frame in that build: the label and seven lines, the last about 18 pt over the frame's foot. It is close. If ED's line grows, the last line leaves the frame for the caption.
- Style keys for ED's `scale_rows`: the printed headline `sdisplaym` (272/288); the photograph form's headline `sdisplay` (192/192); the access line `sbring` (40/48); the first label's meaning is Inter 400 at 30 pt, `stext`'s size, on the kicker's 48 pt line; the access line's label is the 30 pt chip (`pp-chip-s`), as the ask's.

### Spec 10. The three first labels (B11; FE12-02)

One form on all three: the first Illustrative label keeps its box, and its meaning follows the box after a colon, in the piece's small reading style, lowercase, with no tracking. A screen reader and a copy then read "Illustrative: we invented …" as one sentence (AL's R5 governs the markup). Every later label on the piece stays one word.

**The brief's cover.** Function: `TEMPLATES.cover`. From the builder's patch (`label`), which fitted.
- The kicker's block rises one unit: `T('label', x, U(6), LIVE_W, glue_chip(kicker, label) + '<span class="rp-caption" data-part="label-meaning" style="text-transform:none">: ' + meaning + '</span>', { cls: 'rp-kicker', attrs: 'data-part="kicker"' })`. Baselines 99 and 112.75.
- The meaning sets in the caption style (10/13.75). Two lines at most; a third is a build fault. The title's capitals start on 138.6, 25.8 pt under the second line.
- Room for ED's `cover.label_meaning`: about 50 characters on the first line, after the kicker and the box, and about 95 on the second. The 94 characters ED holds set in two lines (scratch, 21:13 UTC).

**The poster.** Function: `p06_poster`, the kicker's block. From the builder's patch (`first_label`), which fitted.
- `T('skicker', 96, 240, PS6(12), runs(kicker, 'pp-chip-s') + '<span data-part="label-meaning" style="font-weight:400;font-size:30pt;letter-spacing:0;text-transform:none">: ' + meaning + '</span>', …)`. Baselines 240 and 288 on the kicker's own 48 pt line.
- Two lines at most (a `LINESETS` entry of 2). With the 272 pt headline the second line stands 35 pt over the headline's capitals.
- Room for ED's `P06.label_meaning`: about 60 characters on the first line and about 100 on the second. ED's 86 characters fit.

**The explainer's front.** Function: `p01_front`, the blocks' loop. The short form, at block 03's own label.

| Part | Today (every block) | Spec, for a block whose words hold `label_meaning` |
|---|---|---|
| Label | `T('label', x, U(13), SPAN(4), label + chip, { tag: 'h2' })` | `T('label', x, U(13), SPAN(4), tx(b.label), { tag: 'h2', … })`: the label alone, 214.5 |
| Meaning | None | `T('caption', x, U(14), SPAN(4), '<span class="pp-chip" style="margin-left:0">Illustrative</span>: ' + meaning, { attrs: 'data-part="label-meaning"' })`: caption, 10/13.75, two lines, 231 and 244.75. No `k`: the kit's line check leaves the box out of its measure and reads the first line as short. A `LINESETS` entry of 2 lines checks it |
| Text | `T('body', x, U(14), …)`, limit U(23) | `T('body', x, U(16), …)`: from 264. The limit stays U(23), 379.5, so the block holds eight lines |

- Blocks 01 and 02 keep their places. Block 03's text starts two units under theirs, which the label above it explains.
- ED has cut block 03 to eight lines and typed the meaning. Room: body 11/16.5, 160 pt, eight lines, about 31 characters a line.
- The sentence on Question 3 goes to the back's notes (Spec 11).
- Built in scratch at 21:52 UTC with ED's words: the label, the two caption lines and eight lines of text, the last on 379.5, with no fault from block 03.

### Spec 11. The explainer (B28; FE8-11, FE8-15, FE3-12, FE12-18)

**The back's notes in two balanced columns.** Function: `p01_back`, the `pp-sources` block. From the builder's patch (`b28`), which fitted.
- The block becomes `<div class="pp-sources pp-cols" data-part="sources">` (the class holds `column-count:2;column-gap:12pt;column-fill:balance`), two columns of 246 pt at the caption's 10/13.75.
- Its paragraphs, in this order, each with `margin-top:0` so the columns balance by lines: the Louisiana note; the source line up to "Our count from"; the source line from "Our count from"; the Question 3 record (`front_source_line`); ED's `record_note`.
- The glossary above it keeps its two columns and the same 12 pt gutter.
- Room, as built in scratch at 21:52 UTC with ED's words and the three-line record note: the block is 29 lines, 15 and 14, and the kit stops it. The left column ends on 729 pt and the right on 714.2, and the foot zone starts on 709.75. So a column holds 13 lines, and the block 26. Without the record note the block is 26 lines: it is full. **The record note does not fit, in three lines or in two.** Two ways stay open, both ED's: fold the fact into the Question 3 line that the block already holds ("Question 3, on the front, is on the public record: …") where it adds no line, or cut two lines elsewhere in the block to seat the first sentence. The block already cites both records, M.G.L. c. 53 for the rule and the Secretary's statistics for the vote. EP reads the block's last baseline as built: 701.5 or above.
- FE8-11's own split (the count's limits heading the right column) ran 19 pt into the foot zone, so the columns balance and the right one may open in mid-sentence.

**The tracker's names (EP's request 2).** Ruling: the three two-word names break alike, after their first word: "Committee" over "vote", "First" over "chamber", "Second" over "chamber". As built at the 86 pt pitch "First chamber" sets on one line and ends about 7 pt from "Second", so the two read as one phrase. The pitch stays 86 pt and the stops stay on the blocks' edges. The break cannot be set from the piece: it wants either a forced break in a step's name in S107's labels, if the form's wrap honors one, or one key in `step-tracker.js` for the names' measure (77.7 pt, today's). Both files are outside this brief's list, so it goes to the main session for DV (Requests). The front is not done until the names break alike.

**The front's deck (ED's fit for FE3-12).** No change to the template, and the deck holds two lines. A third line needs 22 pt, and the front has none: the blocks' labels stand 5.5 pt under where a third line would sit, block 01 fills its ten lines to U(23), the pointer needs its empty line over the tracker, and the ask card ends on 708 with the foot zone from 709.75. What the template can give: the deck's measure widens from `SPAN(10)` to the twelve columns, `T('intro', 54, 165, 504, …)`, as the headline above it spans. That holds two lines of about 75 characters, about 150 in all, where ten columns hold about 124. ED's deck is 182 characters and sets three lines at either measure (by Inter's advance widths: 480.4, 490.9 and 234.7 pt on 504). Built in scratch at 21:52 UTC, the three-line deck met the three blocks' labels and the kit stopped the front. **For ED:** write the deck to about 150 characters on two lines of 504 pt. If no such form keeps the sentence on what a primary is, the deck keeps today's two lines and FE3-12's deck goes to the register.

**FE12-18 and FE8-15's period:** as EP has typed them (`whole` on the three blocks; the step's period is ED's). No measure of mine.

### Spec 12. The two new slides (B28; FE8-12)

File: `slide-deck.mjs`, two new layout functions beside `cover`, `content` and `data`, on the slide grid (1,920 by 1,080 px, margins 120, twelve columns of 118 with 24 gutters, `CX(c)`, `SPAN(k)`, a 24 px baseline). Not built: these are measures by arithmetic, from Inter Tight's advance widths, which reproduce the poster's built headline to 0.1 pt.

One new row of `STY`: `figure: { face: 'it', w: 800, size: 288, lh: 288, track: -0.03 }`, twelve baseline units, for the section's numeral and the ask's day. Rule 25.5's scale row is ED's.

**Section, on Newsprint** (`section(s, deck, where)`):

| Part | Measure |
|---|---|
| Header | `head(s, deck, where)`: the lockmark at 120, 96 and the section label on 132, as the content slide |
| Numeral | `T(deck, 'figure', 120 - 4.5, 480, SPAN(6), section_number, { role: 'number', attrs: 'aria-hidden="true"' })`: baseline 480, capitals from 270, its ink on the left margin (the figure's side bearing is 4.5 px at this size, the report's `SB` of 0.0156 em). Ink: `--oa-color-text-secondary-on-newsprint`, the numeral as structure, as the report's opener sets its own in the ground's secondary ink |
| Question | `T(deck, 'display', 120, 744, SPAN(12), title, { tag: 'h1', lines: true, role: 'title' })`: Display 120/120, two lines at most, on 744 and 864, set low as the report's opener sets its question. ED's two lines are 787 and 853 px wide on 1,680 |
| Footer | `T(deck, 'footer', 1800 - SPAN(4), 1032, SPAN(4), foot, { role: 'footer', align: 'right' })`. No source line |
| Ground | `newsprint`. No red but the lockmark's own signature. No Prussian: Prussian is the cover's |

**The ask, on Newsprint** (`ask(s, deck, where)`):

| Part | Measure |
|---|---|
| Header | `head(…)`, the section label ED's kicker, "What you can do" |
| Card | A box from x 120 to 1800, y 216 to 912 (1,680 by 696 px), with a 2 px keyline in `--oa-color-border-strong-on-newsprint`. Decorative |
| Band | Inside the keyline at the card's head, 24 px tall (216 to 240), `--oa-color-action-ask-fill-on-newsprint`, wordless, with a 2 px Charcoal foot rule; `data-red="working"`. The poster's card at the slide's scale |
| Day | `T(deck, 'figure', 168 - 4.5, 504, 400, day, { attrs: 'aria-hidden="true"' })`: baseline 504, capitals from 294.5, 54.5 px under the band. "14" is 293 px wide |
| Date lines | `T(deck, 'title', 576, 408, 1176, lines, { tag: 'p', lines: true })`: Title 80/96, "Monday" on 408 and "December 2026" on 504, the day's baseline. x 576 clears the widest two-figure day (347 px) by 61 px. The day and the date lines are one picture named by the full date, as the report's page 16 tags its own |
| Step | `T(deck, 'title', 168, 648, 1584, step, { tag: 'h1', role: 'title' })`: Title 80/96, three lines at most, on 648, 744 and 840. The Illustrative label is the 36 px chip (`sd-chip`) glued after the bill's number (`sd-glue`). With the chip, ED's step sets three lines of 940, 1,518 and 931 px on 1,584 |
| Card's foot | 912: 48 px of padding under the third line's descenders |
| Foot line | `T(deck, 'caption', 120, 984, SPAN(12), foot_line)`: Caption 36/48, one line, 46 px under the card |
| Footer | On 1032 at the right, as every slide. No source line |
| Ground | `newsprint` |

- Rule 05.1: each slide is on Newsprint with no dark panel. The ask's band is 40,320 px², 1.9 percent of the slide, under the 5 percent limit, and it is the slide's one working red. The kit's own count is the proof; EP reads it at build.
- The deck's order in the PDF and the `.pptx`: cover, section, content, data, ask, which is the order of the slides' own numbers (1, 3, 4, 5 and 12 of 12). The three approved PNGs keep their names (`-1-Cover`, `-2-Content`, `-3-Data`). The two new PNGs take today's date and the next numbers, `-4-Section` and `-5-Ask`, so a file's number is then its place in the kit's list and not in the deck. That mismatch is for the main session to rule (Requests).
- The `.pptx`: the step is the ask slide's title placeholder and the question the section slide's; the card, the band and its rule are decorative shapes.
- Piece ids: ED proposes `P08` (section) and `P09` (the ask). No objection from the drawing.

### Spec 13. The letter: the inside address and the second sheet (B28; FE8-17)

**The inside address.** Function: `p02_sheet`.

| Part | Today | Spec |
|---|---|---|
| Date | `T('body', 54, U(9), SPAN(9), …)`, 148.5 | No change |
| Inside address | None | `T('body', 54, U(11), SPAN(9), lines.map(tx).join(' <br>') + chip, { attrs: 'data-part="inside-address"' })`: body 11/16.5, at the left margin, one empty line under the date. Lines on 181.5, 198 and 214.5, and 231 for a fourth. Four lines at most; a fifth is a build fault. The one Illustrative chip is glued after the last line's last word |
| Salutation | 181.5 | One empty line under the address: `181.5 + lines * 16.5 + 16.5`. Three lines give 247.5; four give 264 |
| Letter | The flow from 214.5 | Two units under the salutation: 280.5 with three lines, 297 with four. The limit stays 660 |

- With ED's three lines every part under the date moves down 66 pt. The sample letter is short and still ends well above 660.
- No measure for a window prints (the main session's ruling, from RL's row 4.8). As drawn, the address stands from x 54 (0.75 in from the left) and from 173.5 to 214.5 pt down the sheet (2.41 to 2.98 in). A producer who uses a window envelope checks that against the maker's window.

**The second sheet, a new export.** A second face of P02 (`p02_second`), on the same white stock, with no flood and no bleed.

| Part | Measure |
|---|---|
| Head | No wordmark and no masthead block |
| Text | One flow, `pp-flow`, body 11/16.5, `SPAN(9)` from x 54, first baseline on U(5), 82.5, so the capitals start 74.5 pt down, a top margin of one inch and 2.5 pt. Paragraphs, the close and the signature keep the first sheet's spaces (one empty line between paragraphs, 33 pt to the close, 49.5 pt for a hand signature). The limit is 660 |
| Foot | The first sheet's hairline on U(44) and the lockmark at 54, 18 pt. The page number in the caption style, right-aligned to 558 on U(45): `T('caption', 558 - 260, U(45), 260, page, { cls: 'pp-right', attrs: 'data-part="foot" data-artifact="pagination"' })`. No tagline and no commitment line |
| Margins | As the first sheet: 54 at the sides |

- Export names, on the pattern of the first sheet's, with the date it is first made: `…_Letterhead-Second-Sheet-Proof-1632x2112.png`. EP rules whether the reading and press PDFs gain a page or the sheet takes files of its own.
- **Words for ED:** the second sheet is the last sheet of a longer letter. It needs one short paragraph that continues a letter, then the close and the signature, and the page number's words ("2", or "Page 2"). The first sheet keeps its own close and signature as a one-sheet letter, and the plate's caption says the second sheet belongs to a longer one. If AL's R8 wants the close and signature on the second sheet alone, say so and the first sheet's flow ends on its paragraph.

### Spec 14. The press files (B27; FE8-05, FE8-06)

All of it in the press build alone (`press_pdf.py`, and the renderers' press mode), but the foot line's weight. Each figure is the studio's own starting figure, which the printer's specification replaces (the main session's ruling on RL's F5).

**Where each dark ground stops (FE8-05).** Research brief 01, pages 4, 8, 14 and 20, the four dark pages that share a sheet side with a light page (17, 13, 7 and 1). Each is a verso or the back cover, so its spine is its right edge, x 612. In the press file the dark ground's box ends on x 607.5, 4.5 pt short of the spine trim, on all of the page's height and bleed. The strip from 607.5 to the spine edge, and any spine bleed the press page carries, takes the Newsprint ground, as the facing page prints it. Nothing else on the four pages moves: every word and mark stands 48 pt or more inside that edge. The proofs and the reading file keep the full ground.

**Which rules print from black alone (FE8-06).**

| Rule in the drawing | In the press file |
|---|---|
| A Charcoal rule, keyline or line of 2 pt or less (today's limit is 1 pt, D4-1102) | K 100 alone, overprinting, as the 1 pt rules do today. The move takes in page 3's 1.5 pt head rules, page 12's new head rules and the poster's 2 pt keyline and band rule |
| A Stone hairline on a light ground (0.75 pt in `--oa-color-border-hairline-on-newsprint`: every foot rule, the table and row hairlines, page 9's leaders, the explainer's head rule) | K 100 alone at 0.5 pt, centred on the same line |
| A chart's Stone gridlines and lane lines | The same: K 100 at 0.5 pt |
| A light rule on a dark ground under 1 pt (the foot rule on pages 4 and 14) | 1 pt, centred on the same line, in the ground's rule ink. Prussian pages draw no foot rule, as today |
| A rule over 2 pt, a flood, a bar, a mark | No change: the four-color build |

**The foot lines' weight.** In the page's own style, so the proofs and the reading file move by this alone: `.rp-dark .rp-foot{font-weight:600}`, where today only `.rp-prussian .rp-foot` carries it. It moves the foot line of pages 4 and 14 (page 8 has it; page 20 has no foot). Every other word under 12 pt on a dark page is already Inter 600 or heavier (the kicker, the label chip, the pillar's word). The back cover's small lines are EP's to read against the same rule: reversed type under 12 pt sets in Inter 600 or heavier.

The print pieces (A45, A46, A48, A49) take the two rule rows in their press files. None holds a dark ground beside a fold but the table tent, whose two faces are both Newsprint.

### Spec 15. The package A fits (FE12-06, FE4-07, FE8-13, FE8-14, FE12-18)

**FE12-06, page 3's headline in three lines.** Function: `TEMPLATES.summary`. Today a third headline line would sit on the intro's first baseline. Add the timeline template's own rule: `const hl = wd(n, 'headline', 'lines'), dd = Math.max(0, hl.length - 2) * U(2)`; the intro on `U(11) + dd`; and `ev_bl` reckoned from `U(11) + dd`. Nothing else changes: the findings already hang from `ev_bl`.
- With ED's three lines (375.1, 287.6 and 241.0 pt on 418) and three-line intro: headline on 115.5, 148.5 and 181.5; intro on 214.5, 236.5 and 258.5; evidence line on 297; the findings' head rules on 330; the figures on 429; the unit lines on 445.5 (two lines for the first); heads on 495; texts from 528; the act-and-pages lines on 643.5 if the longest text keeps seven lines; the source line on 676.5. It fits by arithmetic with one unit to spare before the template's own fault (660). Not built with the three-line headline; a three-line intro under a two-line headline built with no fault at 21:23 UTC.
- The page is full at that. If the build shows the act-and-pages lines past 660, the intro goes to two lines first.

**FE4-07, page 12's third line.** Function: `TEMPLATES.comparison`. Today the evidence line is fixed on U(15), 22 pt under a third intro line. Spec: `const il = LN('intro', 2), cl = Math.max(U(15), snap(U(11) + (il - 1) * 22 + 33))`, and `evidence(n, cl, …)`. Two lines keep 247.5. Three lines give 264, with the wrapped chip on 277.75, 38.5 pt under the intro and 40 pt over the capitals of the two counts, which stay on U(28). ED's intro sets three lines (408.4, 377.3 and 104.5 pt). Not built.

**FE8-13, page 9's key.** Function: `TEMPLATES['reading-key']`, the rail's entries. The run-in head drops its numeral: `<b class="rp-runin">${tx(pt.name)}</b>`, where today's opens with `${i + 1} `. The circled numeral in column 9 is then the only one drawn. So that a reader of the PDF's tags still hears each number once, the circled numeral joins its entry in the markup (the entry's first child, drawn where it stands today), and the callouts group keeps the circle and the leader alone as decoration. AL confirms the form. No place moves; a first line gains about 8 pt and may take one more word.

**FE8-14, the apostrophe, tuned at twice size.** Files: `report-page.mjs` (`APOS`, `.rp-apos`, `apos()`), `slide-deck.mjs` (the same three).
- The span's style: `letter-spacing:-0.10em;margin-left:-0.02em`, where EP typed the finding's −0.08 em with no margin. Tuned on a sheet of 132 settings at 128 px (Inter Tight 800; the Headline's −0.025 em, H4's −0.005 em and Display's −0.03 em), by measure and then by eye.
- At that setting the space either side of the mark matches the word's own letter gaps (0.03 to 0.06 em): "chart’s" 0.039 before and 0.062 after; "can’t" 0.062 and 0.047; "party’s" 0.047 and 0.062. Today "can’t" holds 0.141 em after the mark. At −0.12 em the mark stands 0.023 em from the t's stem and reads as touching.
- **One fault to fix in the span's rule:** the mark takes the span only between two letters, `(?<=\p{L})’(?=\p{L})`. EP's rule takes any apostrophe a letter follows, which catches "T.’s" on page 6. There the span cuts the font's own kerning of the period and the mark: the gap after the period opens from 0.023 em to 0.133 em and the word grows 0.11 em. With a letter required before the mark, page 6's chart title goes back to today's pixels and leaves the list of moved exports.
- Pages that then move for FE8-14: 9 and 11 of the brief, and slide 2.

**FE12-18, the ragged edge.** As EP typed it: the three blocks set whole words, with no soft hyphen. No measure of mine; I read the built front in the look.

### Spec 16. The guide's plates for Rules 04.8, 12.2 and 12.4, with the beak inside (B29; FE2-03; for EI)

B's display master holds its beak (the arm's flag) between x 64.71 and 84.14 of its 93.29 units, from y 44.57 down. Above y 76 no ink passes x 84.14, so a crop that takes B through the foot at 75 units, with the right edge at 84.14 or beyond, cuts no ink at the right and leaves the beak whole. Counted on a raster of the master's path (20 px a unit): 34.5 percent of the ink falls under 75 units (38.1 at 72, 31.2 at 78), inside Rule 04.8's 25 to 40. The beak joins the rest of the letter above that line, so what stays inside is one piece. Every plate keeps its size.

| Plate | Function | Today | Spec |
|---|---|---|---|
| `s-04-8-correct` | `_cover(True)` in `stage_a_identity_s04.py` | `right:-142px;bottom:-30px`, B 440 px tall | `right:-15px;bottom:-119px`, B 440 px tall. B's top stands at 495 of the cover's 816 px; the foot cuts it 74.9 units down; the beak's right end stands on 503.8 px, 24 px (18 pt) inside the trim, as on the brief's cover; 34.6 percent of the ink is outside. The words end about 125 px over B |
| `s-04-8-failure` | `_cover(False)` | `left:-40px;top:70px`, B 480 px tall | No change. Its B already stands with its beak inside, so its one fault is the one its caption names, behind the title. See "Not made" |
| `s-12-pattern-correct` | `crop_b()` in `stage_b_identity_ch12.py`, with `CROP_RIGHT`, `CROP_FOOT` | `142 / 400, 30 / 440` | `CROP_RIGHT, CROP_FOOT = 15 / 400, 119 / 440`: s-04-8-correct's new proportions, as the constants' comment says. At 232 px tall B's top stands at 296.7 of the cover's 466 px, the beak's right end 12.8 px inside the right edge, 34.6 percent outside |
| `s-12-watermark-correct` | `_page()`, `watermark_b()`, with `WM_CUT, WM_TOP, WM_H` | `50.0, 20, 320`; the text column 330 px | `WM_CUT, WM_TOP, WM_H = 91.0, 185, 240`, the three calls `watermark_b(320, …)` reading `WM_H`, and the correct pages' text column 310 px wide (`width:330px` becomes `310px`; the failure's 440 px stays). B's top stands at 185 of the page's 360 px; the foot cuts it 74.9 units down; the beak's right end stands 16 px inside the right edge; beside the words B's ink starts on x 374.5, 24.5 px clear of the text column, which ends on 350. Lower, from y 302, the bowl swells left to x 345; the words end near y 240 on both pages, and EI reads that on the built plate |
| `s-12-watermark-failure` | `_page(…, behind=True)` | `left:-24px;top:{WM_TOP}px` at 320 px | The same B as the correct plate, 240 px tall, at `left:-24px;top:20px`: a top of its own, since `WM_TOP` now sinks B through the foot. It stands behind the heading and the paragraph, whole but for 24 px at the left, with its beak inside |

- **For ED, rows I10 and I11:** the watermark leaves by the page's foot. Your first form holds: "sunk through the page’s foot with its beak inside". I6, I7, I13 and I14 hold as written.
- B at 240 px is two thirds of the page's height, inside Rule 12.2's "at least half". It is smaller than today's 320 because a B that keeps its beak needs 84 of its 93 units of width inside the page, and the open margin is 182 px. At 320 px the text column would fall to 256 px.
- `s-12-pattern-correct`'s notes print figures that a measure script wrote (`work/handoffs/phase-2/20261111_Stage-C-Round-1-Identity-Figures.json`, key `rule_12_4`, and an assert on `largest_that_passes`). The new crop needs that measure run again at the new proportions, or the notes written from EI's own render. The file has no writer in this chat, so EI asks the main session (Requests).
- Each plate's `notes` take the new figures as built: the right trim's and the foot's place in B's units, and the share of ink outside. Drop "the beak … sits wholly outside" and "cutting B at 50 of its 93.29 units".
- Not drawn by DD. The figures are geometry from the master's path, checked against the builder's count for the cover (34.6 percent) and the kit's scratch build of the cover.

### Spec 17. B26, for stage 3 (FE8-02, FE2-05; DR-466)

One value for every display line in print: a word space of +0.025 em, and the letter after r at the font's own space. From the builder's patch (`ws`, `rr`), the largest step that built all twenty pages.

**The word space.** A `word-spacing:0.025em` rule on each Inter Tight style of 32 pt and above.

| File | Styles | The space a gap gains |
|---|---|---|
| `report-page.mjs`, `STYLES` | `display` 69, `cover` 59, `headxl` 44, `headline` 32; the figure styles `numeral` 264, `figxxl` 198, `figxl` 99, `figl` 66, `figm` 48 | 1.73, 1.48, 1.10 and 0.80 pt in the four headline styles |
| `print-piece.mjs`, the report's styles it sets and `SIGN` | The explainer's `headline` 32; the poster's `sdisplaym` 272 and `sdisplay` 192, and `sheads` 40; the tent's `tdisplay` 90 | 6.8 pt at 272; 4.8 at 192; 1.0 at 40; 2.25 at 90 |
| `slide-deck.mjs`, `STY` | `display` 120, `title` 80, `figure` 288 | 3 px and 2 px |

- Out of it: H3 and H4 (20 and 14 pt), every Inter and Lora style, and every date set as a figure. The poster's date keeps its own spacing (DR-425). Page 16's date block and page 17's month (`rp-tab`) take `word-spacing:0`, so Spec 5's 12.4 pt holds; on the same ground the ask slide's date lines stay out. This reads "every display line" as every headline and figure line, with dates held as DR-425 holds the poster's. It is for the board to tell Dustin.

**The pair after r.** In the title, section and figure styles, each r that a letter follows is wrapped with that letter in one span: `<span style="letter-spacing:0;margin-right:{track}em">r?</span>`, where `{track}` is the style's own tracking (−0.03, −0.025). The pair then keeps the font's kerning and opens by the tracking the rule removes, and the letter after it keeps the style's space to the next. A span round the r alone starts a new run in Chromium and drops the pair's kerning ("ry" and "rv" open 0.014 em, "re" and "rd" 0.058 em at 110 px), so the pair is spanned. A doubled r goes in whole (`r+\p{L}`). The span holds no space and names no role; AL rules on it for a screen reader and a copy, as for the apostrophe's. Where an apostrophe follows the pair ("chart’s"), the two spans stand side by side and their margins add.

**Pages to watch**, each line measured against its box at build, since B26 adds width and never takes it:

| Line | Room |
|---|---|
| Brief, page 12's headline, second line, "with the results still to check." | 412.3 pt on 418 today. Five spaces add 4.0 pt and "re" adds 0.8: 417.1, with 0.9 to spare. The tightest line in the kit |
| Brief, page 3's headline (ED's three lines) | 375.1 pt on 418 before B26; four spaces add 3.2 |
| Brief, page 6's headline, the creative director's named page | Reads "after the bills"; two lines on 504, wide room |
| Brief, the cover's title and pages 4, 8 and 14's questions | 50 pt or more to spare |
| Brief, page 9's second line, "a chart’s record can show." | Takes the word space, the pair "rt" and the apostrophe's span together |
| Poster, second line, "90 seconds." | 1,512.5 pt on 1,536; one space adds 6.8: 1,519.3, with 16.7 to spare |
| Explainer's headline and the tent's message, each one line with no wrap | Read each against its 504 and 720 pt box |
| Slide 2's title, second line | 1,162 px on 1,396 |

The pixel proof for stage 3: on each export only display lines move, each inside its own block's box, and every other block stays where it is.

## The look, stage 1

Read on December 15 from 22:46 UTC. Exports: `work/build/exports/phase-4/` (E below). The guide's page: `S/look1/guide.html`, the strict build of 22:45 UTC. Plate pictures: Engineer P's captures of that page's twin in `S/a3/EP/plates/` (P below), and my own captures of `S/look1/guide.html` at 1440 px (1x) and 390 px (2x) in `S/a3/DD/look/cap/` (C below). Paired views I made of the exports are in `S/a3/DD/look/`.

### Fixes, in one list

| # | Where, and its picture | Must or Should | What is wrong | The fix, as measures | Owner |
|---|---|---|---|---|---|
| L1 | The poster, printed form. E `20261205_Poster-Hearing-Workshop-Poster-Proof-2304x3456.png`; P `fig-s-25-7-correct-1440.png`, left | Must | The access line stands on 1872 and 1920, its capitals 19 pt under "Meeting Room", and reads as the room's next line. The photograph form has it right | Both forms: baselines 1920 and 1968 (Spec 9's row and Spec 9b agree; this is EP's A3-EP-6). Nothing else on the poster moves | EP's files (`print-piece.mjs`, `p06_poster`) |
| L2 | The poster's photograph form. P `fig-s-25-7-correct-1440.png`, right | Must | In the 408 pt frame the last art direction line sits on the keyline (A3-EP-5) | In `placeholder6`, for this frame, the art direction lines set solid: no 12 pt between paragraphs (`.pp-phflow p+p{margin-top:0}` for the poster's frame). The label stays on `top + 78` and the first line on `top + 126`; seven lines at 36 pt put the last baseline on `top + 342`, 66 pt over the frame's foot. No word leaves the frame | EP's files |
| L3 | Brief, page 12. E `…Page-12-Proof…`; `S/a3/DD/look/p11_12.png` | Must | Row 3 of the left list breaks "never" from "held", which stands alone on a line. The style typed is the first form of Spec 5, `padding:14px 0 0` | `padding:14px 34px 0 0` on `.rp .rp-cards .oac-h-cards>.oac-h-item`, as Spec 5 has stood since 21:24 UTC. Each list keeps today's measure, so "never held" sets together | EP's files (`report-page.mjs`) |
| L4 | Brief, page 15. E `…Page-15-Proof…`; `S/a3/DD/look/p15_16.png` | Must | The new "Fiscal year" entry stands third beside move 2 and pushes "See page 16" down beside move 4 and "See page 17" under it; both cross-references have left the moves they serve (A3-EP-4) | The "Fiscal year" entry goes last in the rail, after "See page 17" (`action.rail`: last in the list, anchored at `moves[3]`, so it falls to the first unit under "See page 17"), with ED's short text: "The 12 months a budget covers. Here, January to December 2026." "See page 16" and "See page 17" return to moves 3 and 4. By my reckoning the entry then ends near 680 pt, above 693; EP reads it as built. A gloss at the rail's foot is a fair price for two cross-references that point true | ED's words (the order and anchor), then EP's build |
| L5 | The ask slide. E `20261215_Slides-Open-Primaries-Briefing-5-Ask-1920x1080.png`; `S/a3/DD/look/slides_new.png` | Must | The step sets two lines where Spec 12 reckoned three, so 168 px stand empty under it inside the card and the card reads bottom-heavy | Where the step takes two lines, every block inside the card sits 48 px lower: the day on 552, the date lines on 456 and 552, the step on 696 and 792. The card stays 216 to 912, with 102 px over the day's capitals and 101 px under the step. With three lines Spec 12's places stand | EP's files (`slide-deck.mjs`, `ask`) |
| L6 | The ask slide's foot line (ED's question) | Must | It sets in Caption, 36 px, and Rule 25.5 gives body text a floor of 48 px. It is a sentence the room reads, so it is body text | `T(deck, 'body', 120, 984, SPAN(12), foot_line)`: Body 48/72, one line (about 1,445 px on 1,680), its capitals 37 px under the card. Rule 25.5's row keeps its words | EP's files |
| L7 | Rule 25.4's plate. P `fig-s-25-4-correct-1440.png`, `-390.png` | Must | Two sheets to a row draw the letter 353 px wide at 1440 px and 139 px at 390 px; its words cannot be read, where the approved plate drew it at about nine-tenths of true size (A3-EP-7) | One sheet to a row at every width, each at the stage's full width: the letter first, the second sheet under it, 24 px between. The letter returns to the size it had | EP's files (`phase4_ch25_build.py`); ED's words if a second switch needs its name |
| L8 | Rule 25.5's plate. P `fig-s-25-5-correct-1440.png`, `-390.png` | Must | Four slides to a row are 169 px wide at 1440 px and 62 px at 390 px (A3-EP-7) | Two slides to a row at every width, in the deck's order: cover and section, then content and the ask, 16 px between. Each is then about 355 px at 1440 px and 145 px at 390 px, the size the approved plate drew its two | EP's files; ED's words if a second switch needs its name |
| L9 | The reader, "Page 1 as text", at 390 px. P `fig-s-24-opener-390.png`; `S/a3/DD/look/reader_text_390.png` | Must | The first label's colon opens a line: "Illustrative" ends one line and ": we invented everything…" starts the next | In `words_block`, the label and its colon are one unbreakable run: the colon goes inside a `white-space:nowrap` span with the label, and the meaning follows after a space. The same glue in the three drawings (the cover's kicker, the poster's kicker, the explainer's block 03), so the colon can open no line at any width | EP's files (`report-page.mjs`, `print-piece.mjs`) |
| L10 | Chapter 03's opener at 1440 px. C `now-fig-s-03-opener-1440.png` | Should | Two rows hold two lockups whose baselines miss: L3's wordmark sits about 10 px over L1's, and L7's about 3 px under L4's monogram | In each row the two marks share one baseline: L3's wordmark on L1's baseline; L7's wordmark on L4's monogram's baseline. The labels under them stay level as they are | EI's files |
| L11 | Chapter 03's opener at 1440 px, the same picture | Should | L5, a lockup for taglines, draws its wordmark about 400 px wide, larger than L1, the first lockup, at 296 px. The second group outweighs the first | L5 at the scale where its wordmark is L1's width, 296 px, its tagline scaled with it. If that takes the tagline under its own minimum, L5 keeps its size and L1 and S1 rise to L5's cap height; say which in the plate's notes | EI's files |
| L12 | Rule 04.8's and Rule 12.2's correct plates at 390 px. C `now-fig-s-04-8-correct-390.png`, `now-fig-s-12-watermark-correct-390.png`; `S/a3/DD/look/id_390.png` | Should | On a phone the true-size frame's first view ends left of the beak on Rule 04.8's cover and left of the whole watermark on Rule 12.2's pages, so the plate's point is off screen until the reader scrolls sideways (EI's request 5) | These two frames open scrolled to their right end on a narrow screen (the frame's `scrollLeft` set to its full width once, at load), with the same "Scroll the frame sideways" line. No answer names the shell for this, so it is a register row unless the main session rules it in | EI's files (`guide-shell.js`), on the main session's word |

### Rulings on the open items

| Item | Ruling |
|---|---|
| EP, the access line's two places (A3-EP-6) | One place, 1920 and 1968, on both forms: L1 |
| EP, the photograph frame's last line (A3-EP-5) | The lines set solid inside the frame: L2. No line leaves it |
| EP, Rule 25.4's and Rule 25.5's plates (A3-EP-7) | Stack the letter's sheets; two slides to a row: L7 and L8 |
| EP, page 15's rail (A3-EP-4) | The new entry goes to the rail's foot: L4 |
| EP, the ask slide's step on two lines | The card's blocks sit 48 px lower: L5 |
| EP, the ask slide's band inside the keyline (A3-EP-9) | Right as built, 218 to 242: it is the poster's card at the slide's scale, and the keyline should run round the band. Spec 12's 216 to 240 named the card's outer edge |
| EP, page 10's lane names 8.25 pt under the guide | Accepted. It is Spec 1's own fallback, and the lane names' weight and the rule under them keep the head from reading as one clump |
| EP, the explainer's press file at 269 percent of ink | Accepted: under the 280 limit, and the cause is Spec 14's own black-plate rule |
| ED, the ask slide's foot line | Body text, 48 px: L6 |
| EV, the caption zone's key "3" (EV3-3) | Right as built. The caption now fills its zone, and the kit set the numeral clear of every word, under the zone's left corner, where the eye meets it next. No `key_at` |
| EI, chapter 03's opener (request 2) | The order is right and stays: Wordmark, Masthead, Stacked, Monogram; the hairline; the label; L4, L7, L5. Two Shoulds on baselines and on L5's size: L10 and L11 |
| EI, Spec 16's 310 px block (request 3) | Keep 330, as built. My 310 reckoned a content box; the block is border-box, so its words already end on x 291. The clearance holds: B's ink starts on x 373 beside the words |
| EI, Rule 12.4's B at 232 or 268 px (request 4) | Keep 232. At 268 B's top stands one text line under the paragraph (28 px against a 27.2 px line) and the cover loses the open band that lets B read as a sign and not as part of the text. At 232 it has 57 px |
| EI, true-size plates on a phone (request 5) | L12, a Should that needs the main session's word |

### Right as built

- **The brief's cover** (E page 1): the title on two lines, the paragraph on three, the first label on two lines over it, B at 190 and 432 with its beak whole and 18 pt inside the trim, the contents list on units 25, 27 and 29 with 63 pt of air above it. It is the cover Dustin picked, with the air he asked for.
- **Page 3**: the three-line headline and the three-line intro fit, the findings hang level, and the source line closes the band on 676.5.
- **Pages 4 and 14**: three-line paragraphs, no widow, and the foot line in Inter 600.
- **Page 5**: the question in four lines across twelve columns; everything under it rose three units.
- **Pages 6 and 7**: two-line intros; "Maria T.’s" as the font kerns it.
- **Page 9**: one numeral an entry, in its circle; "chart’s" closed up.
- **Page 10**: the title level with page 11's headline, the guide on one line, the route whole.
- **Page 11**: the one-line guide. The band over the evidence line is a line more open than before and holds.
- **Page 12**, but for L3: the evidence line on 264 under the three-line intro, and the two lists under their head rules on the columns' edges.
- **Page 13**: six discs on the axis and six rows in order under it, two or three lines a row, the notes and the rail under them.
- **Page 16**: "November 2026" ends 12.4 pt inside the keyline; the comment runs eight lines to 693.
- **Page 17**: the four-line text, the checks hanging 33 pt apart.
- **Page 19**: the slot reads as a slot; the citation carries the new title.
- **The explainer's front**: the deck on two lines of 504 pt; block 03's short first label; the tracker's stops on the blocks' left edges and its three names broken alike.
- **The explainer's back**: two balanced columns of 13 lines, the last baseline on 698.4 by EP's measure, the Question 3 line carrying "is on record".
- **The section slide**: the numeral in the secondary ink, the question low, two lines.
- **The deck's numbers**: 1-Cover, 2-Section, 3-Content, 4-Data, 5-Ask.
- **The letter**: the inside address under the date, the salutation one line under it; the second sheet with no wordmark, the lockmark and "Page 2" in its foot.
- **Chapter 24's plates on the page**, at 1440 and 390 px: the opener's reader, Rule 24.5's cover, Rule 24.8's photograph form with the new question, Rule 24.9's page 11, Rule 24.12's strip. Each draws the built page. One fault, L9.
- **Rule 25.7's plate**: two named pieces side by side at 1440 px, stacked at 390 px, with the distance table under them.
- **Rule 04.8's correct plate** at 1440 px: B sunk through the foot at the right, its beak 24 px inside the trim.
- **Rule 12.2's plates**: B at 240 px sunk through each page's foot, beak inside, clear of the words; the failure behind the heading.
- **Rule 12.4's plate**: the Report 3 cover with B at 232 px, beak inside, whole at 390 px.
- **Rule 04.7's plate**: B raised 2 percent reads centred on the circle and the square at 180, 64 and 32 px.
- **Rule 10.9's new row**: Explain and Education, in the form of the rows above it.

### One thing for ED to weigh

The letter's first sheet carries three Illustrative labels in its first eight lines: after the address, after the salutation and after the bill's number. The address and the salutation label the same invented name two lines apart. It is ED's rule to read (H03); I ask for no change.

## The second look, stage 1

Read on December 16 from 00:45 UTC, after stage 1 closed at commit 9440cac8. Exports: `work/build/exports/phase-4/`. The page: `S/close1/guide.html`. My captures of that page at 1440 px (1x) and 390 px (2x) are in `S/a3/DD/look2/cap/`, and my crops of the exports in `S/a3/DD/look2/`.

| Item | Met or not | The picture I read | What it shows |
|---|---|---|---|
| L1, the poster's access line | Met | `look2/poster_low.png`, cut from `20261205_Poster-Hearing-Workshop-Poster-Proof-2304x3456.png` | Two lines on their own under "Meeting Room", with a line of air above and over the agenda |
| L2, the photograph frame's art lines | Met | `look2/photo_form.png`, cut from `cap/c1-fig-s-25-7-correct-1440.png` | Seven lines set solid, the last well inside the frame's foot |
| L3, page 12's lists | Met | `look2/p12_lists.png`, cut from page 12's proof | Step 3 reads "Committee hearing, committee," then "never held" |
| L4, page 15's rail | Met | `look2/p15_rail.png`, cut from page 15's proof | "See page 16" beside move 3, "See page 17" beside move 4, "Fiscal year" last with three lines of text |
| L5, the ask slide's card | Met | `look2/ask.png`, from `20261215_Slides-Open-Primaries-Briefing-5-Ask-1920x1080.png` | The day, the date lines and the two-line step sit centred in the card, with equal air over the day and under the step |
| L6, the ask slide's foot line | Met | The same picture | One line in Body under the card |
| L7, Rule 25.4's plate | Met | `look2/pl_25_4_5.png`, from `cap/c1-fig-s-25-4-correct-1440.png` and `-390.png` | The letter over its second sheet, each at the stage's width. The caption's "a little under nine-tenths of true size" is true: about 722 px of 816 |
| L8, Rule 25.5's plate | Met | The same picture, from `cap/c1-fig-s-25-5-correct-1440.png` and `-390.png` | Two rows of two in the deck's order. The caption's "a little under a fifth" is true: about 353 px of 1,920 |
| L9, the first label's colon | Met in the reader | `look2/reader_text.png`, cut from `cap/c1-fig-s-24-opener-390.png` | The kicker stands on its own line, and "Illustrative: we invented everything in" starts the next with the label and its colon together. The glue in the three drawings I take from EP's notes; I did not measure it |
| L10, the opener's baselines | Met | `look2/opener.png`, from `cap/c1-fig-s-03-opener-1440.png` and `-390.png` | L3's wordmark sits on L1's baseline and L7's on L4's monogram's |
| L11, L5 against L1 | Met, by the second course | The same picture | L1 is 400 px wide, level with L5, and leads the plate. On a phone L1 keeps the column's width |
| Page 19, "What comes next" with its own label | Right | `look2/p19_slots.png`, cut from page 19's proof | The Illustrative label follows the head on its baseline, as a page's head carries its own. The slot above it reads as a slot beside it |
| The photograph form's ticks (the creative director's note) | The foot stands. The head does not: one new Must, below | `look2/photo_form.png` | See the next table |

### One new Must

| # | Where | What is wrong | The fix, as measures | Owner |
|---|---|---|---|---|
| L13 | The poster's photograph form, the frame's head (Spec 9b) | The frame's corner ticks run 36 pt out from each corner. At the head the left tick starts on 924, and the deck's last line stands on 912 with its first letter, a q, at the same left edge: the tick starts 2 pt under the letter's descender. The approved form kept 36 pt between that baseline and the tick (792 and 828) | `placeholder6(96, 984, 1536, 384, …)`: the frame's head on 984 and its height 384, so its foot stays on 1368. The head's ticks then run from 948 to 972, 36 pt under the deck's baseline, the approved form's own space. The frame is 1,536 by 384 pt, 4:1. The art lines' last baseline falls on 1326, 42 pt over the foot | EP's files (`print-piece.mjs`, `p06_poster`); ED's words: "15:4" becomes "4:1" in the art direction line and in any row of Rule 25.7 that states it |

- The foot stands as built: the ticks end on 1404 and the date's capitals start on 1418, 14 pt under them. It is closer than the approved form's 38 pt, nothing touches, and the date cannot move without parting the two forms from the date down.
- This was my spec's fault: Spec 9b set the frame 48 pt under the deck and did not count the ticks.
- The frame's shape goes to Dustin by name, so the picture he is shown should be the 4:1 frame.

### The second look: tested and not tested

- Tested: the pictures named above, each read by eye. One browser, one tab, after the gate's OK, for ten captures of `S/close1/guide.html`. The tick's place is reckoned from `placeholder6`'s own numbers and Spec 9b's baselines.
- Not tested: no pixel compare; no PDF or `.pptx`; the glue of L9 in the cover, the poster and the explainer; the dark theme; every plate and page not named above.

## Confirmed in scratch

Built by the kit's own command in `S/a3/DD/proj/`, with the builder's patch and DD's trial switches, the outputs in scratch. The words were the findings' own, before ED's.

| Time (UTC) | Build | What it showed |
|---|---|---|
| 21:07 | A44, no change | Pages 1, 5, 10, 13 and 19 byte for byte with the repository's exports |
| 21:09 | A44: pages 10, 13, 19 and 5, the cover's title, label and crop, the list on units 25 to 29 | One fault, the cover's four-line paragraph ending on "about them."; the cover 80.1 percent Newsprint |
| 21:13 | A44 with trial words on pages 1, 3, 4, 7, 11, 14, 16 and 17; page 10 at a row gap of 10 from 140.25; page 19's slot box | Four faults: page 14's widow, page 17's four-line text, its collision with the check head, the slot's widow. Page 16's ninth line stood on 709.5 with no fault |
| 21:23 | A44 with page 10 at a row gap of 6 from 148.5, event 3's new words in the list, page 12's head rules, page 16's tracking, page 17's rule | Two faults, both words (page 14's widow, the slot's widow). Page 10's drawing 526.429 pt tall from 148.5. Page 13's list on 330, 379.5 and 429 with a three-line third row, the notes on 495. Page 16's date ink from 319.5 to 551.625. Page 17's check head on 561, its items on 594, 627 and 660. Page 12's "held" alone on a line with no right padding |
| 21:23 | The poster's printed form as a content file, with the builder's measures | One fault, the access line's label read as a widow. The access line's two lines 1,388.8 and 1,038.2 pt wide. Built with the access line on 1872 and 1920; Spec 9's 1920 and 1968 is not built |
| 21:26 | The apostrophe sheet, 132 settings at 128 px | Spec 15's figures |
| 21:51 | The poster's photograph form to Spec 9b, with ED's words | No fault. Headline on 480 and 672, deck in three lines, the frame's lines inside 408 pt |
| 21:51 | The poster's printed form with the access line on 1920 and 1968 | No fault. Newsprint 87.6 percent, red 0.77 |
| 21:52 | The explainer with ED's words, the short first label and the back in two columns with the record note | Seven faults: the three-line deck meets the three labels; the back's block ends on 729 and 714.2 pt, in the foot zone. Block 03 ends on its limit with no fault |

## Words and fits for ED

Answers to ED's request 5 and "Contracts". A room is style, measure, lines, and characters a line.

| Place | ED's words as they stand | Fit |
|---|---|---|
| Page 3, `summary.headline` in three lines and `summary.intro` in three | 375.1, 287.6 and 241.0 pt on 418; the intro 408.2, 400.6 and 339.8 | Fits with Spec 15's rule for a third headline line. The page is then full: the act-and-pages lines fall on 643.5 and the source line on 676.5 |
| Page 12, `revised_route.intro` in three lines | 408.4, 377.3 and 104.5 pt on 418 | Fits with Spec 15's rule: the evidence line moves to 264 |
| Page 13's list | ED's six rows are DV's to carry | Three lines a row at most, 146 pt (Spec 3). Event 3 with its date set three lines in scratch |
| Page 15's rail, the new "Fiscal year" entry | Head and five lines of 117 pt | Not read: it needs the built page. I read it in the look |
| The explainer's deck, `P01.front.standfirst` | 182 characters, three lines at 418 and at 504 pt | Does not fit: the front holds two lines (Spec 11). Write to about 150 characters for two lines of 504 pt, or keep today's deck |
| The back's `record_note` | 131 characters, three lines of 246 pt | Does not fit, whole or as its first sentence: the block is full at 26 lines (Spec 11). Fold "is on the public record" into the Question 3 line if it adds no line, or cut two lines elsewhere |
| The letter's inside address, `P02.inside_address` | Three lines, one label | Fits: lines on 181.5, 198 and 214.5; four lines at most (Spec 13) |
| The letter's second sheet | Not written | One short paragraph that continues a longer letter, the close, the signature, and the page number's words (Spec 13) |
| The section slide | "Which primary" over "can you vote in?" | Fits: 787 and 853 px on 1,680, two lines of Display (Spec 12) |
| The ask slide | The step with its label after the bill's number | Fits in three lines of Title on 1,584 px (Spec 12). The foot line is one line of Caption on 1,680 px |
| The poster's photograph form | The same words as the printed form | Fits with Spec 9b. The art direction line's "8:3" becomes "15:4" if the main session agrees (Requests) |
| `bring` | Still in the module | No form reads it once Specs 9 and 9b are typed. Take it out then |
| Rows I10 and I11 | Two forms offered | The first: the watermark is sunk through the page's foot with its beak inside (Spec 16) |

## Requests

- **DV, S100:** `labels.row_gap` 6 in place of 27, so the drawing stands 526.4 pt at 641 kit px and ends by 676.5 from a top of 148.5 (Spec 1). Test the links and arrowheads at that gap. If it crowds, say so, and EP takes the fallback (row gap 10, top 140.25).
- **DV, S110:** the `listed` key as the builder's patch drew it: the lane's line, the six numbered discs, the year labels and a tick at each January 1; no label, no leader (Spec 3). The page draws the list.
- **DV, page 12:** look at S103's cards as built, under a 1.5 pt head rule with no box (Spec 5). No spec or form changes; the page's own style draws it.
- **AL:** the markup of page 13's list, of page 19's slot (the box is decoration; the label and the sentence are read) and of page 9's key once the run-in numeral leaves (Spec 15: each number must still be read once).
- **Main session, for DV: the tracker's names (Spec 11).** "Committee vote", "First chamber" and "Second chamber" must break alike after their first word. It needs a forced break in S107's step names or a key for the names' measure in `step-tracker.js`. Neither file is on this brief's list.
- **Main session: the photograph form's frame (Spec 9b).** With the approved words the poster's photograph form has room for a frame of 1,536 by 408 pt, about 15:4, where the approved plate draws 8:3. It is a guide plate with no export. Say whether Dustin is asked by name, since it changes the shape of an approved drawing that no answer names. The other way to keep 8:3 is a frame on nine columns (1,146 by 430 pt), which leaves three columns empty beside it and stands 28 pt over the date; I do not recommend it.
- **Main session: the new slides' file numbers (Spec 12).** The deck's order is cover, section, content, data, ask. The three approved PNGs keep `-1-`, `-2-` and `-3-` in their names under rule 11, so the new ones would be `-4-Section` and `-5-Ask`, out of step with the deck's order. Rule it, or tell EP to name the new files without a number.
- **Main session, for EI: Rule 12.4's plate (Spec 16).** `s-12-pattern-correct` prints figures from `work/handoffs/phase-2/20261111_Stage-C-Round-1-Identity-Figures.json`, which a measure script wrote and no owner in this chat holds. The new crop needs that measure run again.

## Routine calls

- D5-xxx | Page 10's title sits on unit 7 and its guide on unit 8, with the drawing from unit 9 and S100's row gap at 6 kit px, where the sketch set 107.25, 123.75, 132 and a gap of 13 | The sketch's head read close by its builder's own note; a whole unit of air above the title and under the guide, every baseline on the grid, and the title level with page 11's headline
- D5-xxx | Page 19's first block is a dashed box with a label and one sentence | DR-489 makes it a slot, and the About page draws a slot so (`.ws-slot`); the box is its print twin at the brief's keyline weight
- D5-xxx | Page 12's wrapped label is not moved | Both chips' boxes start on x 60.0 pt on today's proof; boxes align by their edges
- D5-xxx | Page 12's lists keep today's measure by a right padding of 34 kit px | With none, "held" stood alone on a line
- D5-xxx | Page 16's date lines take −0.032 em of tracking | The scale holds no size between 32 and 20 pt, so the finding's other way is closed
- D5-xxx | The cover's contents list stands on units 25, 27 and 29 | Dustin asked for more air than the sketch's 30 pt; this gives 63 pt under a three-line paragraph and keeps the list clear of B's bowl
- D5-xxx | Page 17's checks hang 33 pt under each other in place of a fixed pitch | A four-line text needs the room, and equal spaces between the checks read better at any length
- D5-xxx | The poster's access line stands on 1920 and 1968, one unit under the sketch's | At 1872 its capitals stood 19 pt under the room, closer than the place's own lines; now it has 67 pt above and below
- D5-xxx | The poster's access line carries no line-check key | The check reads its glued label as a one-word last line; a line-set entry checks it, as the date's and the place's
- D5-xxx | The poster's photograph form sets its headline one unit lower, its deck across twelve columns and its frame at 1,536 by 408 pt | The first label's second line, the longer deck and the access line need height the form does not have at 8:3
- D5-xxx | The explainer's deck stays two lines and may widen to twelve columns | The front has no free unit under the deck
- D5-xxx | The back's record note is not seated as a paragraph | Built with it, the balanced block ran 29 lines and the kit stopped it; a column holds 13
- D5-xxx | The slides gain one style, Figure at 288 px, for the section's numeral and the ask's day | The slide scale's largest is 120 px, and a day "set large" needs more; 288 is twelve baseline units
- D5-xxx | The ask slide's step sets in the Title style on three lines | It is the slide's title, and with its label chip it is 3,141 px long on a 1,584 px measure
- D5-xxx | The apostrophe's span takes −0.10 em and a left margin of −0.02 em, and only between two letters | Tuned at 128 px; the span cut the font's kerning after a period on page 6
- D5-xxx | The watermark plates draw B at 240 px, sunk through the page's foot | A B that keeps its beak inside needs 84 of its 93 units of width in a 182 px margin
- D5-xxx | `s-04-8-failure` is not re-placed | Its B already holds its beak inside; its one fault stays the one its caption names
- D5-xxx | B26's word space leaves out dates set as figures | DR-425 holds the poster's date at its own spacing; page 16's date block then keeps Spec 5's measure

## Not made

| Code | Source | Where | What is wrong | Suggested fix | Why not made | Status |
|---|---|---|---|---|---|---|
| A3-DD-1 | FE8-19, first part (B24) | A44 page 12, the evidence line | The reviewer read the wrapped label as starting a little to the right of the one above | None | Both chips' boxes start on x 60.0 pt on today's proof; chat 15c's CD-S14 fix made it. The 0.75 pt is the outlined chip's stroke before its letters, and boxes align by their edges | Closed as already made |
| A3-DD-2 | FE2-03's list of five plates (B29) | `s-04-8-failure` | The finding lists it among the plates to re-place | None | Its B stands at left −40 px, top 70 px, 480 px tall, with its beak inside the cover; re-placing it would change a failure whose one fault is the one its caption names | Closed: no change needed |
| A3-DD-3 | FE3-12 (B28's explainer) | A45's front, the deck | The finding's deck, and ED's cut of it, set three lines; the front holds two | Write the deck to about 150 characters on two lines of 504 pt | The front has no free unit: Spec 11 | Open, with ED |
| A3-DD-4 | FE12-02 with the creative director's ruling (B11, B28) | A45's back, the sentence on Question 3 | ED's record note is three lines of 246 pt; the balanced block is full at 26 lines, 13 a column, and a 14th line enters the foot zone | Fold "is on the public record" into the Question 3 line the block already holds, or cut two lines elsewhere | No room: built in scratch, the kit stopped the back at 729 pt | Open, with ED |
| A3-DD-5 | FE8-15 (B28) | A45's front, the tracker | At the 86 pt pitch "First chamber" sets on one line beside two-line names | A forced break in S107's names, or a key for the names' measure in the form | Neither file is on this brief's list | Open, with the main session |
| A3-DD-6 | B13 with Rule 25.7's plate | A48's photograph form | The approved 8:3 frame does not fit with the approved words | A frame of 1,536 by 408 pt | It changes the shape of an approved drawing; Spec 9b | Open, with the main session |

## Tested

- The scratch kit before any change: pages 1, 5, 10, 13 and 19 of A44 byte for byte with the repository's exports.
- The three A44 builds after the base, the three poster builds and the explainer build in "Confirmed in scratch", each by the kit's own command under the lock, after the gate read "OK to open one". I looked at the staged proofs of pages 1, 3, 4, 5, 7, 10, 12, 13, 16, 17 and 19, the poster in both forms and the explainer's two faces at reduced size, and at page 12's head at its own pixels.
- By pixels on today's proofs: page 12's two chips (both on x 60.0); page 16's keyline, step and date line; on the scratch proof, the date line after tracking.
- The apostrophe sheet: 132 settings at 128 px, measured by script and five rows read by eye.
- Ampersand B's ink shares: a raster of the display master's own path at 20 px a unit, even-odd fill. It gives 34.5 percent outside for today's cover, where the builder counted 34.6.
- Line breaks by advance widths (Inter 400, Inter Tight 800, no kerning): the method reproduces the poster's built four-line deck and its built second headline line, 1,512.5 pt. Used for the photograph form's deck, the explainer's deck, page 3's and page 12's lines and the two slides.
- No file in the repository changed but this one. `git status` showed no scratch output in the tree after the first scratch build.

### The look, stage 1: tested

- Read at reduced size, two to a picture: the brief's export pages 1, 3 to 7, 9 to 17 and 19; the poster's export; the explainer's two faces; the two new slides; the letter's two sheets; the upright end frame's safe areas beside the start's.
- Read from Engineer P's captures of the built page at 1440 and 390 px: Rules 25.4, 25.5 and 25.7's plates, chapter 24's opener and Rules 24.5, 24.9 and 24.12's plates, and a reduced sheet of ten more of chapter 24's.
- Captured myself from `S/look1/guide.html`, one browser and one tab after the gate's OK, at 1440 px (1x) and 390 px (2x): chapter 03's opener, Rules 04.7 and 04.8's correct plates, Rule 12.2's two plates, Rule 12.4's correct plate, Rule 10.9's correct plate, chapter 24's opener and Rule 24.5's plate.
- Read in the code: page 12's card style and the poster's access line in EP's renderers, and `placeholder6`.
- Measured by pixels on the built exports: the cover's beak ends on x 593.25 to 594 and B's ink starts on y 432; the list's hairlines stand on 387.75, 420.75 and 453.75; page 16's date ink ends on 551.62 against a keyline from 563.25 to 564; page 3's lowest ink over the foot is on 678.4, the source line on 676.5 with its descenders.

### The look, stage 1: not tested

- No pixel compare of my own against the start's exports or `S/build0/guide.html`. I read the built work against the specs and by eye.
- Pages 2, 8, 18 and 20 of the brief, the slides' cover, content and data pictures, the table tent, the explainer's grid view, every PDF and the `.pptx`.
- Chapter 25's plates for Rules 25.1 to 25.3, 25.6, 25.8 and 25.9 and every failure plate, beyond Rule 12.2's.
- Rule 04.8's failure plate and Rule 10.9's plate at 390 px, which I captured and did not open.
- The dark theme, a keyboard, a screen reader, and any width but 1440 and 390 px.
- A slip to record: I ran one `git show` during this look to read a file at the starting commit. It failed on its path and changed nothing; the brief allows `git status` and `git diff` alone.

## Not tested

- Not built: page 3 with a three-line headline and page 12 with a three-line intro (the rules are in the scratch renderer; the gate shut again at 21:53 UTC on load); the explainer's back without the record note, or with ED's next form of it; the explainer's front at EP's 86 pt pitch (my scratch copy holds the old pitch).
- Not built at all: the two new slides, the letter's inside address and second sheet, the press rows of Spec 14, page 9's key, the guide's five plates and B26 with ED's words. Their measures are arithmetic on the renderers' own numbers.
- ED's words in the kit. Every scratch build used the findings' words or my trials, before ED's landed.
- S100 at a row gap of 6 by the chart kit's own checks. The report's page build raised no fault; DV's check is the proof.
- Any reading or press PDF. The kit made them for each build; I opened none.
- Any page on the guide, any plate, and anything at 1440 or 390 px. That is the look, a later turn.
- No fact. RL's rows govern every date and figure.
