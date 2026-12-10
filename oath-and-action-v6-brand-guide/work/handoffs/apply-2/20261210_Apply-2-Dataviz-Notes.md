# Apply 2: data visualization lead's notes (DV)

Oath & Action Brand Guide, Edition 06. December 10, 2026. Started 15:50 UTC.

Scope (DR-481): four chart changes and three sign-offs, and nothing else in any chart.

1. S10's and S39's titles in one form, "as documented" (the editor's repair P-3), with every twin of those words.
2. S76's note with the LinkedIn card (B19, FE11-15, given to Apply 2 by DR-470).
3. S95's plot 320 px tall or more on the chart card (A34) alone, with chapter 14's S95 plate byte for byte unchanged (B23, FE5-03 part 2). FE5-03 part 1 (key words on S19 and S95) is not made here.
4. Sign-offs: the figure's unit on the LinkedIn card, B10's reached boxes, selected band and locator, and B32's chart build rows in Rule 23.13.

My scratch is `/tmp/claude-0/s/869966954917/scratchpad/a2/DV/` (`S/a2/DV/` below). Its `before/` holds the four specs as they stood at 15:56 UTC, `try/` the copies I checked before I changed a real spec, `placed/` the card's spec as the application kit places it, `card-before/` and `card-after/` the chart kit's own builds of the card, `page1/` my page build, `full2/` the whole plates with their measures, and `orig/` the pictures as captured. Scratch is not promised, so the five scripts I keep are in `work/build/scripts/apply/` (new files, mine):

- `apply2_dv_edit.py`: the record of every replacement. It stops without writing if a spec no longer holds the old words.
- `apply2_dv_s95_placed.py`: writes the card's spec as placed, for the chart kit to build (Contract C2).
- `apply2_dv_s95_measure.mjs`: draws a card's crops with the kit and prints the title's lines and the plot's height.
- `apply2_dv_figdiff.py`: compares the four plates, their drawing data and every rule of chapter 14 between two built pages.
- `apply2_dv_capture.cjs`: the before and after pictures, with each plate's top edge on a whole pixel.

## Status

- 15:50 UTC: notes started.
- 15:56 UTC: the four plates captured before any change, from `S/build0/guide.html`, at 1440 and 390 px.
- 16:06 UTC: `work/build/chart-kit/specs/s10.json`, `s39.json`, `s76.json` and `s95.json` changed, in the editor's final words (the editor's notes, "Words for DV", D1 to D3). The kit's `check` passes all four with 0 faults. No sidecar changed.
- 16:07 UTC: `phase3_ch14_build.py` run. It wrote two files: `work/build/guide/entries/14-example-log.json` (S10's and S39's titles) and `work/build/guide/specimens/manifest-data-visualization.json` (S39's alt).
- 16:18 UTC: `work/boards/apply-2/img/`: 18 pictures, done, DD's now. Sixteen are the four plates before and after at 1440 and 390 px. Two are the chart card itself at its true 1080 by 1350 px, `20261210_S95-Card-Before-1080.png` and `20261210_S95-Card-After-1080.png`.
- 16:25 UTC: `s95.json`: done, ES's to read, with the exact setting and the two commands in Contract C2. `s76.json`: done, ES's to read, Contract C1. `s10.json`: done, EW's to read, Contract C3.
- 16:29 UTC: sign-offs 1 and 2 are written, and the part of sign-off 3 that the design director's Spec 9.1 covers. The rest of sign-off 3 (B32's chart build rows in Rule 23.13) waits on the editor's rows for Rule 23.13, which had not landed. I end my turn here; the main session resumes me for it.

## What each spec now holds

Every change is an exact replacement in the spec's own text, so no other line of a spec moved. Each changed spec also gains one line in `notes_internal`, which prints nowhere.

### S10 (Rule 14.46), B19, FE11-13

| Key | Before | After |
|---|---|---|
| `title` | About three in four claims behind the atlas’s 16 everyday answers are documented on the public record. (17 words) | The atlas grades about three in four of the claims behind its 16 everyday answers as documented. (17 words) |

The words are the editor's D1, which is repair P-3 word for word. Checked against the chart's data and the atlas extract: `v7-claims-by-grade.json` holds 16 answers and 433 claims, 321 of them documented, which is 74.1 percent. `work/extract/atlas-v7-data.json` holds the same 433 claims with the same 321 graded documented, and 16 pathways. "About three in four" holds, and the verb names who graded. The title takes two lines at 1440 px and four at 390 px, as before, so no drawing moved on the page.

The twins. The title prints in one place in chapter 14 and ten times in the kit's home page plate (A06, `s-20-6-correct`): six views' title lines and four drawings' `<title>`. A06 reads the title from the spec when it builds, so EW types nothing (Contract C3). The example log copies it and now holds the new words. The alt, the key, the dashed line's label ("All 433 claims: 74% documented"), the notes and the table keep their words. The editor ruled that the alt may keep them (D1). One sentence of the alt still gives the count in the old form; see "Words for ED", item 1.

### S39 (Rule 14.131), B19

| Key | Before | After |
|---|---|---|
| `title` | The atlas grades 10 of its 11 claims about drug middlemen and prices documented, and the eleventh, on generic competition, well supported. (22 words) | The atlas grades 10 of its 11 claims about drug middlemen and prices as documented, and the eleventh, on generic competition, as well supported. (24 words) |
| `alt`, its second sentence | The atlas grades 10 documented, among them that ... | The atlas grades 10 as documented, among them that ... |

The title is the editor's D2. Checked against the data: `v7-claims-drug-prices.json` holds 11 claims, ten graded documented and one, CL1367 on generic competition, well supported; each grade matches the atlas extract. The title takes three lines at 1440 px and five at 390 px, as before.

The alt is my call (see "Routine calls" and "Words for ED", item 2): it held the title's own construction, "grades 10 documented", so it takes the same word. S39 is an input of no kit plate. The example log and chapter 14's manifest copy the title and the alt and now hold the new words.

The title was over Rule 14.2's limit of 20 words before this change and is two words further over it now. Shortening it is a title change DR-481 leaves to chat 17 ("Not made", row 1).

### S76 (Rule 14.110), B19, FE11-15

| Key | Before | After |
|---|---|---|
| `notes[0]` (new first note) | none | The chart counts money given to candidates’ own committees. Spending by outside groups is a separate record, and it is left out here. |

The words are the editor's D3. The research lead confirmed the fact as written (row 7.9: the Federal Election Commission's file holds one record for each campaign committee, and a campaign that benefits from an independent expenditure has no duty to report it). The kit agrees with itself: chart S36 draws outside spending from another file, `fec-independent-expenditures-2024`.

The note stands first because it says what the title's finding covers. The three notes after it keep their words and their order. The title, the measure line, the drawing, the table and the source line did not change. The plate is 54 px taller at 1440 px and 100 px taller at 390 px, all of it under the drawing.

### S95 (Rule 14.141), B23, FE5-03 part 2

| Key | Before | After |
|---|---|---|
| `card.placed` (new) | none | `{"labels": {"card_title": [48, 40]}}` |

What the block is. The chart kit draws both of chapter 14's crops and the chart card from one spec, and the form reads the title's size from `labels.card_title` (56 px on a tall crop and 40 px on a square one when the key is absent). A change to `labels.card_title` would redraw chapter 14's portrait crop, which DR-481 rules out. So the value stands in a block the chart kit never reads, `card.placed.labels`, and the application kit merges it over `labels` when it places the card. The chart kit's page drawing takes `card.crops` and nothing else from `card` (`draw_spec` in `oa-chart.mjs`, line 317), and the form reads no other key of `card`.

What the setting does on the portrait card, measured with the kit's own form:

| | Title | Title block | Plot, the 600 line to the zero line |
|---|---|---|---|
| As approved (chapter 14, and today's A34 export) | 56 px on five lines | 320 px | 191.5 px |
| As placed, `card_title` [48, 40] | 48 px on four lines | 220 px | 332.7 px |
| Tried: [52, 40] | 52 px on four lines | 237 px | 261.9 px, under 320 |
| Tried: [44, 40] | 44 px on four lines | 200 px | 349.1 px |

48 px is the largest title that gives a plot of 320 px or more, it takes the four lines the finding asks for, and the plot is taller than the title above it. It is the design director's Spec 3.9 to the figure. The square crop keeps 40 px and draws the same pixels as today.

One thing changes on the placed card that no one asked for by name. With the taller plot, "Massachusetts 96" has a clear place beside its own dot, so the form sets it there, on the zero line, and clears the zero gridline behind the words from x 665 to the plot's right edge. On today's card the label stands in a band under the zero line on a hairline leader. Both are the form's own rule (the data lead's five conditions, IM-E5 and IM-E6: beside the dot where a clear place exists, the band where none does). No dot, tick or line moved against the scale. It is in the card pictures for the design director's look.

FE5-03 part 1, the key's words, is not made here (DR-481). The placed card still prints "Prisons and jails form one system, so the rate includes jail populations".

## Marks: what moved

`apply1_dv_marks.mjs`, each spec before against after, at every whole width from 256 to 720 px (465 drawings a chart):

| Chart | Marks that changed size or place | The drawing's height | Words on the drawing |
|---|---|---|---|
| S10 | None at any of 465 widths | Same at every width | None left or arrived |
| S39 | None at any of 465 widths | Same at every width | None left or arrived |
| S76 | None at any of 465 widths | Same at every width | None left or arrived |
| S95, chapter 14's two crops | The plate and its drawing data are the same bytes (below) | Same | Same |
| S95, the placed portrait card | The title is four lines in place of five, and the key, the plot and its labels sit 100 px higher or stretch into the freed height. Every dot keeps its column and its value on the scale. Nothing moves above y 169 or below y 1,011 of the 1,350 px card | 1,350 px, as before | "Massachusetts 96" moves beside its dot |

## Chapter 14's S95 plate: the proof

I built the page from the changed specs at 16:07 UTC (`S/a2/DV/page1/guide.html`) and compared it with the page this chat started on (`S/build0/guide.html`), with `apply2_dv_figdiff.py`:

- S95's plate, the whole `figure` with the id `fig-s-14-s95`: 12,800 bytes in both pages, SHA-256 `769fe407e78e2c96…` in both. Identical, byte for byte.
- The drawing data the plate carries, unpacked: 2,406 bytes in both, the same bytes. It holds `"card":{"crops":[[1080,1350],[1080,1080]]}` and no `card_title`.
- Of chapter 14's 144 rule blocks, 141 are the same bytes. The three that differ are Rule 14.46 (S10), Rule 14.110 (S76) and Rule 14.131 (S39).
- The chart kit's `build` of the real spec, with the block in it, writes both card PNGs with the SHA-256 of today's committed A34 exports: `ee0dc42b…` for the portrait and `c8fc902b…` for the square. So the chart kit's own drawing of S95 is the approved one.
- The kit's weight for S95 "as the guide places it" is 12,027 bytes before and after.

The main session can run the same proof on the closing build: `python3 -I work/build/scripts/apply/apply2_dv_figdiff.py S/build0/guide.html <the closing page>`. It should print "S95: plate IDENTICAL, byte for byte".

## Contracts

### C1. For ES: S76's note and LinkedIn's card (A33)

1. **Where the sentence stands.** `notes[0]` of `work/build/chart-kit/specs/s76.json`: "The chart counts money given to candidates’ own committees. Spending by outside groups is a separate record, and it is left out here." The band's new sentence, "Spending by outside groups is a separate record.", is a run of that note, word for word, up to its comma.
2. **The check.** `s76_card()` in `social.mjs` tests each phrase of the band with `phrases_faults(source, s76.source_line, …)`. The new sentence is in the notes and not in the source line, so that call would fault it. Test the band's phrases against the source line and the first note together, for example `phrases_faults(source, s76.source_line + ' ' + s76.notes[0], …)`. The function already splits on a full stop and drops a last one, so "spending by outside groups is a separate record" is found as a run. Keep it a stop: if the note's words ever change, the card must fail until its band follows.
3. **The figure.** Work it out from the data file, as the renderer does today (`ind.v`, $1,384,115,131.69), and round it last: `$1.38 billion`. Do not read it from S76's title. The title keeps "$1,384.1 million" until chat 17's title pass, and it will change unit then. The renderer's stop `fig !== '$1,384.1 million'` and the generator's `_S76_FIG` (a search of S76's title for dollars in millions, lines 169 to 172 when I read it, with its stop) both need the new form. The generator's second stop, that S76's notes hold "all 1,926 House candidates" and its title "61 percent", still passes: I ran `phase4_ch23_build.py --check` on the changed spec and it did not stop.
4. **What must agree, card against chart.** The amount: $1,384,115,131.69 in the file, "$1,384.1 million" on the chart, "$1.38 billion" on the card. The share: 60.9 percent in the file, "61 percent" on both. The count: 1,926 campaigns on both. The scope: "House campaigns" in the headline and "candidates’ own committees" in the note; the card's line "given by individuals to the campaigns of all 1,926 House candidates, 2023 to 2024" already says it. The period: the research lead asks that the cycle stay somewhere on the card (row 7.4); that counts line carries it.
5. **The post's words.** The post under the card quotes S76's title, so one LinkedIn post gives the sum as "$1.38 billion" on the card and "$1,384.1 million" in its words. The editor names it in the register (A2-ED-2) and I agree with leaving it: the title is chat 17's.
6. **Nothing in S76's drawing changed.** No mark moved at any width, so if any plate draws S76 itself it holds its pixels. A33's plate records `s76.json` as an input and reads as stale until your run order reruns.

### C2. For ES: S95's card as placed (A32, A34 and A36)

**The exact setting:** `labels.card_title = [48, 40]`, read from `card.placed.labels` in `work/build/chart-kit/specs/s95.json`. Nothing else in the spec changes at placement. A34's own spec holds no copy of the value.

**1. In the frames.** `chart_card(id)` in `kit-frame.mjs` reads the spec and calls `run_spec`. Merge the block before that call:

```js
const placed = spec.card && spec.card.placed;
if (placed) { Object.assign(spec.labels, placed.labels); delete spec.card.placed; }
```

All three callers (`app_a32`, `app_a34`, `app_a36`) then hold the placed card. I ran that exact call in scratch with the merge: 0 faults, the portrait crop's title at 48 px on four lines, and the square crop the same 11,277 characters as without it.

**2. The PNG.** A34's portrait export is the chart kit's own PNG, copied byte for byte (DL13b-5). Build that PNG from the placed spec, so it stays the kit's own. In chapter 23's run order, in place of `oa-chart.mjs build s95 --grounds newsprint --no-sweep --out $TMPDIR/oa-chart-s95`:

```sh
python3 -I work/build/scripts/apply/apply2_dv_s95_placed.py work/build/chart-kit/specs/s95.json $TMPDIR/oa-chart-s95-placed/s95.json
flock S/build.lock node work/build/chart-kit/oa-chart.mjs build $TMPDIR/oa-chart-s95-placed/s95.json --grounds newsprint --no-sweep --out $TMPDIR/oa-chart-s95
```

The kit writes `$TMPDIR/oa-chart-s95/s95/<date>_S95-Social-Data-Card-1080x1350-Newsprint.png` and the square beside it, the names `app_a34` already looks for. Clear `$TMPDIR/oa-chart-s95/s95/` first if an older build is in it, since `app_a34` takes the last name in the folder. I ran both commands into my scratch: PASS, 0 faults, 0 warnings, with the kit's own parity check between its page and its Node drawing. The placed spec the script writes is the spec with the merge made and `card.placed` gone, so the kit checks it like any other. You may fold the merge into your own code in place of the script; the rule is the three lines above.

**3. What moves, and where.**

| Piece | What moves |
|---|---|
| A34, the portrait view and `20261128_Instagram-Post-Imprisonment-Rates-S95-1080x1350.png` | Inside the box x 64 to 1,020, y 169 to 1,011: the title, the key and the plot. Rows 0 to 168 (the evidence line) and 1,012 to 1,349 (the note, the hairline, the source line and the sign-off) hold their pixels. My build's SHA-256: `a7ed0832…`; today's is `ee0dc42b…` |
| A34, the square view and `…-Square-1080x1080.png` | Nothing. My build's PNG has today's SHA-256, `c8fc902b…` |
| A34, the feed view | The same card at the feed's size, so the same region moves |
| A32, the profile grid | The S95 cell alone, since the grid shows the card as posted. A32 has no export of its own; its frame is placed by Rule 23.8's plate and chapter 23's opener, and both redraw there |
| A36, the story | Nothing. It reads the card's source line, "Every state’s rate: …", which is the same words on the placed card. Its plate records `s95.json` as an input, so it reads as stale until rerun and should come back with its export "same" |

**4. Words that follow.** The fault message at `social.mjs` line 206 and the kit's README name the old command. Rule 23.9's new last sentence (the editor's S22) can print: the plot grows on the card. The plate head "S95’s card on Instagram, as the chart kit draws it" stays true, since the chart kit draws it.

**5. Your checks.** `min_draw: 122` and the frames' own checks read the placed drawing. The placed card's smallest word is 36 px, as before.

### C3. For EW: S10 on the home page (A06)

A06 draws S10 from the spec, so the new title arrives with your next `oa-app.mjs build A06`, in all six views and in `20261121_Web-Home-Page.html` and its five pictures. You type nothing. The new title is five characters shorter than the old one. In chapter 14 it keeps two lines in the 720 px column and four in the 326 px column; I did not draw it at A06's 541 px and 328 px columns, so read its lines there in your build. If the editor's new frame alt for A06 (FE12-17) quotes the lead finding, it quotes the new title.

### C4. For EM: the last frame of the chart's build (B32)

See sign-off 3. The one contract I can give before the rows land: the build's last state is the kit's drawing with nothing added, hidden or moved. The proof is an export compare: each chart frame that exists today and shows the finished chart must print "same" against the start commit, apart from any region another decision names.

## Sign-offs

### 1. The figure's unit on LinkedIn's card: signed

"$1.38 billion" is right, and "billion" is the right unit.

- The file's figure for contributions from individuals is $1,384,115,131.69. Divided by one billion and rounded last, it is 1.38. Rounded from the file, never from "$1,384.1 million", though here both give 1.38.
- Rule 14.2's Large amounts row asks for the largest unit that leaves 1 or more before the point. Billions leave 1; millions leave 1,384.
- The share stays "61 percent": 1,384,115,131.69 of 2,271,178,361.46 is 60.9 percent.
- The research lead confirmed the same from the file (row 7.4), and the design director's Spec 3.8 draws it at 172 px on one line.
- The card rounds away $4.1 million, 0.3 percent of the sum. The card's alt and the post carry the source, and the chart's table keeps every cent.

This answers the editor's D4 and S47.

### 2. B10's reached boxes, selected band and locator: signed, with one condition

Read against the design director's Specs 4.5, 4.8 and 4.9, the renderer as it stood at 16:25 UTC, DR-36, and Rules 12.5, 12.7, 17.8 and 17.10.

**The reached boxes (Spec 4.8).** Signed.

- The band is a state and encodes no data. Every part's box on the atlas home has one ground, the surface, and one 1 px edge; a count is a printed figure. So a White ground (Prussian on the dark page) cannot be read as a quantity or a grade. The grade marks of Rule 12.6 are ink, gray, light gray, a hatch and a dotted outline, and the band is none of them.
- No red. Rule 12.5 keeps red, and a heavier weight in ink, for where a reform acts: a connection at 4 px and a variable's outline at 3 px. The band's 4 px bar stands on one edge of a part's box, with its own words, and the home drawing shows no reform. Keep it there: never on a variable's pill and never on a connection.
- The arrows do not change, which is right for the evidence. A question's reach is the parts that hold the variables its own record names. Lighting an arrow would claim a connection the record does not name.
- Words carry it: "The question you pressed reaches here" stays, and the reached parts keep bold names where the others turn regular (Rule 17.8).
- The reach itself, checked against the atlas extract: for all 16 questions, the parts on the committed atlas home (`data-parts`) equal the parts of the variables in the pathway's `model_refs.nodes`. For "Why did my rent go up?" that is Wealth, Your household and Technology, as the spec's trial shows.

**The locator in the answer's head (Spec 4.5).** Signed. It is Rule 12.7's drawing at 88 by 41 px in the same two paints, ink for the reached parts and the surface with a subtle edge for the rest, and no red. In the renderer one list, `q.parts`, fills the locator, writes the sentence beside it and lights the boxes, so the three cannot disagree. The drawing is hidden from a screen reader and the sentence names the parts.

**The locator on a record page at every width (Spec 4.9, DR-478).** Signed for the drawing: the same 88 by 41 px in ink, never scaled, with its sentence in sight.

**The condition.** Rule 12.7's own "Place" row still says "hidden on phones in the atlas, where the breadcrumb carries it". After DR-478, Rule 21.1 says the locator shows at every width and cites Rule 12.7, so the two rules would disagree. The finding names both rules (FE6-17). Chapter 12's builder is the editor's file in this chat for Rule 12.3 alone. See "Requests", item 1.

### 3. B32's chart build rows in Rule 23.13: waits on the editor's rows

At 16:29 UTC the editor's rows for Rule 23.13 had not landed (the editor's notes hold "EM, set 1" alone, and Rules 23.12 to 23.16 are in sets 2 and 3), so I have not read the build rows as they will print. I read the design director's Spec 9 at 16:29 UTC. It draws the question over the wide chart, the captions and the storyboard's type cells, and it gives no build row.

Signed now, from Spec 9.1: the video's question over the wide chart. "Which age groups reported voting in 2024?" names what chart S04 measures and claims no finding, so the frame still carries no chart title, as Rule 23.13 has it. The question stands outside the kit's drawing, and the drawing keeps its 1,728 px, 80 px lower. Nothing in the chart is redrawn.

One difference for the main session to settle: the finding asks for the storyboard's 0:08 cell with one row built and its 0:30 cell with all four, and Spec 9.4 says the two chart cells "are the kit’s own drawings and do not change". Either is true to the evidence. A cell with one row built is the kit's drawing with three rows' later dots, lines and labels not yet on.

What I can say of the build rows from the finding (FE7-01) and chart S04's own spec:

- The split is true to the chart. S04's labels report a change for two rows, "Down 3.7 points" (18 to 24) and "Down 2.4 points" (25 to 44), each past its margin of error by the chart's third note. They say "Too close to call (−1.0)" for 45 to 64 and "No clear change (+0.2)" for 65 and over. So two rows slide and two land, as the finding has it.
- The distances agree with the scale: at 22.65 px a point on the wide frame, 3.7 points is 84 px and 2.4 points is 54 px.
- One thing the rows must say, or the build will not end on the kit's drawing: the kit draws a line between the two dots in every row, the two short ones too. In a row with no reported change that line arrives with its dot and is never drawn as a motion.
- "The last frame is the chart kit’s drawing, pixel for pixel" needs a proof and not only a sentence: Contract C4.

## Words for ED

1. **S10's alt, its second sentence.** You ruled the alt may keep its words, and I left it. One sentence in it still gives the count in the form the finding faults: "Across all 433 claims, 74 percent are documented, from 96 percent for clean drinking water to 59 percent for algorithms in daily life." A reader who hears the alt hears the house's grade as plain fact, on chapter 14's plate and on every view of the home page's plate. Words I would sign if you want it changed: "Across all 433 claims, the atlas grades 74 percent as documented, from 96 percent …". It is in "Not made", row 2.
2. **S39's alt, for your signature.** I added "as" in "The atlas grades 10 as documented", since the alt held the title's own construction. Its last clause, "one, that generic competition lowers drug prices, is well supported", keeps its words.
3. **One word to weigh in D2.** "…, and the eleventh, on generic competition, as well supported." can be read for a moment as "as well", meaning also. I typed it as you gave it. The title's length is chat 17's, and a split title would end the question.
4. **Two captions keep the short form.** Chapter 21's failure captions read "The head grades Loop R18 documented" (Rule 21.12) and "The page grades Connection L15 documented. Our atlas grades it …" (Rule 21.16), in `phase4_ch21_build.py`, lines 1038 and 1161. They are no chart's words and no twin of these titles, so I name them and leave them to you.

## Requests

1. **For ED and the main session: Rule 12.7's "Place" row.** It reads "Top right of the view’s header; hidden on phones in the atlas, where the breadcrumb carries it". DR-478 makes that false. Words that would hold: "Top right of the view’s header; in the atlas, at the breadcrumb row’s right end, and under it on a phone (Rule 21.1)". The row lives in chapter 12's builder. If it has no writer in this chat, it is a register row for Apply 3 or chat 17; I list it in "Not made", row 6.
2. **For DD: the design notes' Spec 3.9, one sentence.** "The setting belongs to the card form, so chapter 14’s plate of S95 does not change" does not hold for `labels.card_title` in the spec: chapter 14 draws its portrait crop from the same label. The value is right. It stands in `card.placed.labels`, and the application kit applies it (Contract C2).
3. **For DD: two things to look at on the placed card** (`20261210_S95-Card-After-1080.png`). "Massachusetts 96" now sits beside its dot, on the zero line, with the gridline cleared behind it. And the guide will show two drawings of one card until chat 17: chapter 14's with the title at 56 px and chapter 23's at 48 px.
4. **For AL: the selected band under forced colors.** Spec 4.8 draws the 4 px bar as an inset shadow, and a browser drops shadows and grounds in forced colors. The words and the bold names still carry the state, so 1.4.1 holds. I did not test it.
5. **For the main session: the pictures' build.** The after pictures come from my page build of 16:07 UTC, taken while other owners' work was in progress, so each shows the plate frame as it stood then. If the frame changes before the board, run `apply2_dv_capture.cjs` on the closing build and then `apply1_dv_png8.py`, about four minutes, or resume me. The chart card's plate in chapter 23 (`fig-s-23-9-correct`) can be captured only after ES's build; the two card pictures show the card itself.

## Routine calls

- D5-xxx | S95's taller plot is held in `card.placed.labels` in its own spec, and the application kit applies it at placement | The form reads the title's size from `labels.card_title`, and chapter 14 draws its portrait crop from the same label, so a change there would redraw the approved plate. The chart kit reads nothing of `card` but its crops and its post, so a block under `card` leaves the plate's bytes as they were. One block in the chart's spec serves A32, A34 and A36 alike
- D5-xxx | The placed title is 48 px, `card_title` [48, 40] | The largest size that gives a plot of 320 px or more: 52 px gives 262 px, 48 px gives 333 px on four lines. It is the design director's Spec 3.9
- D5-xxx | A34's portrait PNG stays the chart kit's own, built from the placed spec | DL13b-5 has the export copied byte for byte from the kit's build, and the kit's checks and parity then cover the placed card too
- D5-xxx | S76's new note stands first | It says what the title's finding covers; the three notes after it explain the drawing's parts
- D5-xxx | S39's alt takes "as" before "documented" | It held the title's own construction, "grades 10 documented", so it is a twin of the words. For the editor's signature
- D5-xxx | S10's alt keeps its words | The editor's D1 says it may. Its second sentence is named for the editor and in the register
- D5-xxx | S39's title is typed as the editor gave it, at 24 words | DR-481 gives this chat the one form and leaves every other title change to chat 17
- D5-xxx | Each changed spec gains one line in `notes_internal` | Every earlier pass left one, and it prints nowhere
- D5-xxx | The before and after pictures are taken with the plate's top edge on a whole pixel, at 2x, and stored as 8-bit PNGs | My first set differed in hundreds of thousands of pixels on a plate whose markup had not changed, because the page above the plate was 515 px longer and the plate fell on another fraction of a pixel. As 8-bit files the 18 pictures weigh 6.0 MB in place of 19.6 MB, and no pixel moved by more than 2 of 255 levels
- D5-xxx | Two more pictures show the chart card itself before and after, at 1080 by 1350 px | S95's chapter 14 plate does not change, and the card's plate in chapter 23 waits for ES's build

## Measures

Rule 11's rows, as `S/measure.sh` printed them. Each counts the spec file, with its `notes_internal` line, which the page never carries.

- B19 (FE11-13, P-3): S10 and S39 titles in one form, S39's alt; chapter 14's example log and manifest follow: +716 bytes in 4 changed file(s) of 4 named (DV)
- B19 (FE11-15): S76's first note: +632 bytes in 1 changed file(s) of 1 named (DV)
- B23 (FE5-03 part 2): S95's card.placed block, which chapter 14's plate does not read: +728 bytes in 1 changed file(s) of 1 named (DV)

What the page carries, from the kit's own weight line and from the built page:

| Chart | The kit's weight "as the guide places it", before | After | Change | The plate on the built page |
|---|---|---|---|---|
| S10 | 7,412 | 7,404 | -8 | 8,169 to 8,161 bytes |
| S39 | 10,281 | 10,290 | +9 | 11,151 to 11,160 bytes |
| S76 | 6,820 | 6,964 | +144 | 7,707 to 7,851 bytes |
| S95 | 12,027 | 12,027 | 0 | 12,800 bytes, the same bytes |
| All four | | | +145 | |

Chapter 14 gains 145 bytes from my changes. The home page plate (A06) will lose about 80 bytes for S10's shorter title when EW's build reruns; that is EW's row.

## Moved exports

None by my hand: I ran no kit build into the exports folder. Exports that will move when the engineers' run orders rerun, for their lists:

| Export | Decision | Region |
|---|---|---|
| `20261128_Instagram-Post-Imprisonment-Rates-S95-1080x1350.png` | B23 (FE5-03 part 2) | x 64 to 1,020, y 169 to 1,011 |
| `20261121_Web-Home-Page.html` and its five pictures | B19 (FE11-13) | The lead chart's title lines, among EW's own changes |
| `20261201_LinkedIn-Post-House-Campaign-Money-1080x1350.png` | B19 and B23 | ES's: the headline, the figure and the band |

`…-S95-Square-1080x1080.png` and `20261128_Instagram-Story-Imprisonment-Rates-1080x1920.png` should print "same" for my part.

## Not made

Code | Source | Where | What is wrong | Suggested fix | Why not made | Status

1. A2-DV-1 | B19, DR-481, Rule 14.2 | Chart S39, Rule 14.131: `title` in `work/build/chart-kit/specs/s39.json` | The title holds 24 words against Rule 14.2's limit of 20, and it holds two findings. It stood at 22 before this chat | Split it as Rule 14.2 says: "The atlas grades 10 of its 11 claims about drug middlemen and prices as documented." (14 words), with the eleventh claim's grade as the first note | DR-481 gives this chat the one form and leaves every other title change to chat 17 | Open, for chat 17's title pass
2. A2-DV-2 | B19 (FE11-13) | Chart S10, Rule 14.46: `alt` in `s10.json`, heard on chapter 14's plate and on every view of A06 | The alt's second sentence, "Across all 433 claims, 74 percent are documented", gives the atlas's grade as plain fact, the form the finding faults in the title | "Across all 433 claims, the atlas grades 74 percent as documented, from 96 percent …" | The editor's D1 rules that the alt may keep its words | Open, for the editor's word or chat 17
3. A2-DV-3 | B21, Rule 14.2's Large amounts row | Chart S76, Rule 14.110: `title` in `s76.json` | The title prints "$1,384.1 million", where the rule asks a title for the largest unit, and LinkedIn's card now prints "$1.38 billion". The card's post quotes the title, so one post gives the sum in two units (the editor's A2-ED-2) | "Individuals gave 2024 House campaigns $1.38 billion, more than any other source and 61 percent of all they took in." Then `_S76_FIG` in chapter 23's generator and the figure check in `maker_b_round3_derive.py` (line 431) follow | A title change, which DR-481 leaves to chat 17 | Open, for chat 17's title pass
4. A2-DV-4 | B23 (FE5-03 part 2), DR-481 | Chart S95: chapter 14's plate (Rule 14.141) against the chart card in chapter 23 (Rule 23.9, A34) | The guide shows one card drawn two ways: chapter 14's portrait crop with the title at 56 px and a 192 px plot, and the placed card at 48 px with a 333 px plot. The chart kit's own `build s95` writes the first. `card.placed` is read by the application kit alone, and the chart kit's README does not list it | Set `labels.card_title` to [48, 40] in `s95.json`, drop `card.placed`, take the merge out of `chart_card` and the placed step out of the run order, and redraw chapter 14's plate, shown before and after on Phase 5 board 1 | DR-481 keeps chapter 14's plate as approved in this chat | Open, for chat 17's chart pass
5. A2-DV-5 | B23 (FE5-03 part 1), DR-481 | Charts S19 and S95: `labels.key_open` | The key reads "Prisons and jails form one system, so the rate includes jail populations", which reads as a fact about every state | The finding's words: "In six states prisons and jails form one system, so the rate includes people in jail" | DR-481 sends it to chat 17 | Open, for chat 17's chart pass
6. A2-DV-6 | DR-478, FE6-17, sign-off 2 | Rule 12.7, specification row "Place" (chapter 12's builder, `stage_b_ch12_systems_build.py`) | "hidden on phones in the atlas, where the breadcrumb carries it" is false once the locator shows at every width, and Rule 21.1 cites this rule | "Top right of the view’s header; in the atlas, at the breadcrumb row’s right end, and under it on a phone (Rule 21.1)", in the editor's words | The row is no chart's and the file is the editor's for Rule 12.3 alone; asked under "Requests", item 1 | Open, for the editor in this chat or Apply 3
7. A2-DV-7 | B19, FE11's list | Chart S38, Rule 14.130: `title` in `s38.json` | "Of the atlas’s 17 issue records …, two are documented, eight well supported, six plausible and one a hypothesis" counts the atlas's grades in the form S10 has now left | Name who graded, in S10's and S39's form, in the title pass | Not one of the four changes DR-481 names | Open, for chat 17's title pass

## Tested

- The four specs' counts against their data files and against `work/extract/atlas-v7-data.json`: S10's 433 claims, 321 documented and 16 answers; S39's 11 claims, ten documented and one well supported, each grade claim by claim.
- Before any change: the kit's `check` on the four specs, four pass with 0 faults; `maker_b_round3_derive.py --figures`, 0 faults; `maker_i_round4_derive.py --figures S95`, all passed; `maker_b_figure_checks.py`, 9 checks and 0 faults; `phase3_ch14_build.py --check`, 99 of 99 files current.
- Every replacement on scratch copies first: each parses as JSON, keeps its last byte, holds no em dash, and passes the kit's `check`.
- `apply1_dv_marks.mjs` on S10, S39 and S76, before against after, at every whole width from 256 to 720 px: the table under "Marks: what moved".
- After the change, on the real specs: the kit's `check`, four pass with 0 faults; the kit's full `build` into scratch, in a browser, four pass with 0 faults and 0 warnings at 1440 and 390 px on Newsprint and Charcoal and across its sweep, and both crops of S95; the three figure checks again, with the same results; `phase3_ch14_build.py`, 0 faults, two files written, then `--check`, 99 of 99 current.
- `git status --short` before and after `phase3_ch14_build.py`: the two files it wrote and no other. Before and after my page build: no file of mine or of chapter 14's; the lines that changed were other owners' files in progress.
- `phase4_ch23_build.py --check` and `phase4_ch20_build.py --check` on the changed specs: neither stops.
- A page build to `S/a2/DV/page1/guide.html` at 16:07 UTC: the page written, 15,429,714 bytes, exit 1 with 255 warnings. I read them by kind and by chapter: kit plates older than their inputs, plates printed before the kit's last build, and the atlas test's faults on plates EA was rebuilding, in chapters 16 and 20 to 25. None is in chapter 14.
- `apply2_dv_figdiff.py` on that page against `S/build0/guide.html`: the lines under "Chapter 14's S95 plate: the proof". For S10, S39 and S76 the words that left and arrived are the ones in the tables above and no others, and each plate's drawing data is the same bytes.
- The chart kit's `build` of S95 as it stood, of the real spec with the block in it, and of the placed spec, each into scratch with `--grounds newsprint --no-sweep`: three PASS with 0 faults. The first two write both PNGs with the SHA-256 of the committed A34 exports. The placed build writes the same square PNG and a new portrait.
- The placed portrait PNG against today's, pixel by pixel: 189,168 pixels differ, all inside x 64 to 1,020 and y 169 to 1,011. The two square PNGs hold the same pixels.
- `apply2_dv_s95_measure.mjs` on the spec with four title sizes, and on the placed spec: the table under S95.
- The application kit's `chart_card` call, copied into a scratch script with the merge: 0 faults, the title at 48 px.
- `apply2_dv_s95_placed.py --self-test`: pass. On the spec as it stood, with no block, it writes the spec as it stands and says so.
- The four plates captured at 1440 and 390 px from both pages, each after its drawing was on the page and its height had held steady for two readings, with the document as wide as the window at every capture. Each pair compared pixel by pixel: S39's pictures differ in their title lines alone. S10's differ in their title lines, in 27 pixels at the plate's check mark at 1440 px, by 14 of 255 levels at most, and in 31 pixels inside the drawing across the two widths, by 1 level. S76's after pictures are 54 px and 100 px taller. S95's pair differs in 89 pixels at 1440 px and 35 at 390 px, on a few rows of words, by 51 levels at most: the browser's rendering, since the markup is the same bytes.
- By eye: S10's and S39's titles before and after at 1440 px, S76's notes after, and the placed card whole and at its "Massachusetts 96" label.
- For sign-off 2: all 16 questions' reached parts on the committed atlas home against the atlas extract; the renderer's styles for the reached box, the locator and the answer's head as they stood at 16:25 UTC.

## Not tested

- The chart card's plate in chapter 23, A32's grid cell and the feed view with the placed card. They need ES's renderer change and kit build. I tested the kit's drawing and its PNG, and the call the renderer makes.
- A06 with S10's new title: its line count at the 541 px and 328 px columns, and its pictures. They need EW's build.
- LinkedIn's card with its new figure, band and check. They are ES's, and I read the code that will change without running a changed copy.
- B10 as built in a browser, in either theme, with a question pressed or with every variable shown. I read the spec and the renderer's styles. The reached box under forced colors, in a contrast theme and in gray print.
- B32's build rows, which had not landed, and any frame of the chart's build.
- The four charts in a contrast theme or in forced colors, at 200 percent text, or with a screen reader. The kit's checks cover forced colors by rule, and I ran no browser in that mode.
- The kit's Charcoal captures by eye. The kit drew and checked them, and I read the Newsprint ones.
- Page widths between 390 and 1440 px in a browser. The kit's sweep draws every whole drawing width.
- A strict build with no warning, the guide's own check and the quick check on the built page. They are the main session's, and the page cannot pass until the kit's plates are drawn again.
- The kit's self-test, since no kit file changed.
- Print.
- The Federal Election Commission's pages behind S76's note. The research lead read them (row 7.9), and I read the research lead's row and the kit's own data files.
- The editor's final words for S39's alt and for S10's alt, if they change after 16:25 UTC.
