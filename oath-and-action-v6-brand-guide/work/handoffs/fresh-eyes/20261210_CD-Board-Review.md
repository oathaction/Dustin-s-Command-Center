# The creative director's review of the fresh-eyes elevation board

Written December 10, 2026, 00:40 to 00:50 UTC, by the creative director (oa-creative-director), on my second turn. The basis is the board's build of 00:39 UTC (`work/boards/fresh-eyes/20261209_Fresh-Eyes-Elevation-Board.html`, 649,707 bytes, 294 picture placements), seen in four browser runs after `browsers.sh` said "OK to open one" (the last two ran back to back on one check); the three manifests; the report's subsection "What the first drawings showed"; and 46 pictures from 18 of the 53 sketches, which I set side by side myself in scratch. Scores are also in `20261210_CD-Board-Scores.json`. My first-turn forecast, `20261209_CD-Projected-Scores.json`, stands as written.

## Decision or verdict

- **The board is not ready, and one fix makes it ready.** Craft scores 3. Every other criterion scores 4.
- **The coordinator's read is right.** Today's picture and the proposed one stack one under the other at 1,440 px, on every card I opened. The cause is one style rule, and two earlier scripts already hold a cure.
- **The drawings settle most of the choices.** I rule on thirteen below. Three rulings differ from the report's picks: B02 goes to the footer, B31's hinge keeps today's order, and B39 waits.
- **One figure in my forecast rises.** The brief's brand fidelity goes from 4 to 5, on sight of the cover with the beak inside.

## Scores

| Item | Craft | Clarity | Brand fidelity | Usefulness | Evidence honesty | Accessibility |
|---|---|---|---|---|---|---|
| The fresh-eyes elevation board as a page | **3** | 4 | 4 | 4 | 4 | 4 |

## Reasons

- **Craft 3.** The board's job is today beside proposed, and at 1,440 px it sets them apart. B13's three posters stand one under the other, each 864 px tall, so no two share a 900 px screen. B29's three covers do the same, though three at 408 px need 1,288 px of the 1,408 px column. B01 stacks eight screens. The cause is `.cmp > .pic figcaption { max-width: min(46rem, 100%) }`: each figure takes its caption's width, up to 736 px, so two figures never fit one row. The page stands 347,690 px tall at 1,440 px and 308,781 px at 390 px, so the wide window scrolls farther than the phone. The type, the tables, the labels and the reply block are well set, and the stranger row shows four pictures in one row as the rest should.
- **Clarity 4.** The first screen says what the board is and what you decide. The reply line leaves B20 blank and B36 out, each code links to its card, and a table gives the seven choices with the studio's pick. Each card runs in one order: what it changes by name, today, proposed, the sketch, "Does it fit as specified?", how it was made, and the panel's words under a disclosure.
- **Brand fidelity 4.** The guide's faces on Newsprint, with a dark theme. Red stays in the wordmark and inside the pictures. The kit draws most sketches.
- **Usefulness 4.** You can answer most decisions from their cards. Eleven cards carry no sketch and say so. Three of those would help you by sight: B38's reader, B37's chooser and B19's series for chart S25. Every sketch also stands twice, once under its move and once on its card, so 104 of the 294 placements come before the first card.
- **Evidence honesty 4.** Every proposal carries "Studio sketch" and every present picture "Today". Each card says where a proposal failed as specified and shows the failure beside the nearest fit: the as-specified cover headline on three lines, the end frame's tagline in the band, the last slide stopped at 59.4 percent. B20's card gives the record with both missing facts, four options and no pick from me. Four slips: B02's caption counts thirteen lines of source where its own Today cell counts twelve, and I count twelve; the "short source line" it draws runs four lines under a rule that says three or fewer; the stranger row prints "true size" under pictures drawn 300 px wide; B20's Proposed cell says "See section 8", and the board has no section 8.
- **Accessibility 4.** The 390 px view reads in one column with no sideways scroll, and each picture opens alone from a named link. The builder reports axe at 0 at 1,440, 390 and 360 px in both themes. I did not run axe, and I did not open the dark theme.

## Required changes

Three Musts. Each builder has one fix turn, so I kept these to what stops you from deciding by sight.

- **BM-1 (the screens builder, who owns the script).** Set today's picture and its proposed pictures side by side at 1,440 px wherever their widths allow. Give each figure its picture's width, with the caption held inside it. Two earlier scripts show how: `chat_13b_progress_build.py` sets `--w` on the figure and `.pic { width: max(var(--w), min(240px, 100%)) }`, and `board2_build.py` sets `.pairs > .pic { width: min-content }`. Then put every picture of one view in one row: today's first, then each proposed picture of the same pixel size. Check it on four cards: B13's three posters and B29's three covers each in one row, B01's four pairs side by side, and B02's mastheads in one column so the eye runs down the bar. The page at 1,440 px should then stand shorter than its 308,781 px at 390 px.
- **BM-2 (the screens builder).** B02's choice turns on 1,024 px, and its card shows 1,440 px alone. Add the masthead at 1,024 px for both options: Option A's row is in the B01 capture at 1,024 by 768 px, where "Who Do They Answer To?" breaks onto two lines, and Option B's needs one capture.
- **BM-3 (the main session).** Carry this review's rulings into the report, so the board's "What you decide" table, its cards and its reply line say what the studio now recommends. Today the board says B31's hinge order waits on my read, gives Option A for B02, and takes B39 "as recommended" in the reply line.

## Shoulds

- **BS-1 (the screens builder).** Show each sketch once. Under the ten moves, draw the first pair and link to the card; the script's `pictures(x, first_only=True)` already does this.
- **BS-2 (the screens builder).** In the stranger row, drop "true size" and the pixel sizes from the captions, or say "reduced here". The row draws each picture 300 px wide.
- **BS-3 (the screens builder, with the editor).** On B02's card, count the Track card's source lines once: twelve. Cut the short source line to three lines, as Rule 23.2 has it, or give the home card its own limit in characters, since its column is 310 px.
- **BS-4 (the main session).** B20's Proposed cell: "Four options, set out below."
- **BS-5 (the print builder).** Two small drawings. The explainer's front with option 2's one line under its byline, beside today's, which my first review asked for. And B11's short form at block 03's own label, "Illustrative: we invented this bill and its hearing.", proved in its 160 pt column.
- **BS-6 (the screens builder).** Three drawings my rulings now ask for: the lever in five stills of each order; the Act page's phone first screen with "In short" in the intro's place and the link to the steps; and the carousel's last slide with the wordmark and "Slide 6 of 6" on one row, passing Rule 05.1.
- **BS-7 (the identity builder).** The pillar row at the 2 px line with Act at today's size, beside the row at 1.19 times. On C1's card, lead with the floor the builder already proposes: today's 16 px master from 16 to 23 px.
- **BS-8 (the main session).** B38 and B37 change a control and a tool, and neither has a picture. Say on each card that the apply pass shows the drawing before it lands.

## Rulings

One line each, with the picture I judged from. Picture names are files in `work/boards/fresh-eyes/img/`, without the date.

| Decision | My ruling | The picture, and what it shows |
|---|---|---|
| B29 | **Option A.** B at today's scale, moved left, with the contents list above it | `B29-Cover-Today`, `-Option-A` and `-Option-B`, set side by side. In A the beak reads at once and the cover keeps its weight. At two-thirds scale B loses its size and the cover fails Rule 05.1. In A the contents list stands close under the paragraph; the apply pass gives it more air |
| B13 | **"You get 90 seconds." at 272 pt** | `B13-Poster-Today`, `-Option-A` and `-Option-B`, side by side. A fills its second line and reads from across a room. B at 176 pt sits on its own deck and reads as a subhead |
| B02 | **Option B, the footer group.** The short source line on the card: yes | `B02-Home-Masthead-1440-Option-A`, `-Option-A-Open`, `-Option-B` and `B02-Home-Footer-1440-Option-B`, with `B01-Home-First-Screen-1024x768-Proposed`. Closed, Option A's control hides which theme is on. Its arrow is the arrow of our pillar line. At 1,024 px it breaks the row. I asked for this control in my first review, and its drawing argues against it. The footer costs a keyboard reader 36 Tab presses once, and the choice is remembered |
| B16 | **"Who owns what?", "Who gets heard?", "Who do the rules serve?"** | `B16-Atlas-Drawing-1440-Today` over `-Option-A`. Each line holds one line in its box, and the seven read as one set |
| B31 | **The hinge keeps today's order. The lever takes the proposed order** | `B31-Hinge-Stills-Newsprint`. In the proposed order OATH and ACTION are absent at 0 and 200 ms and stand whole at 360 ms. Rule 17.5 holds three behaviors, slide, draw and land, and none of them draws that entrance. Today's order ends with the red mark landing in its gap, where the eye should finish. The lever has no stills; its links draw outward from the lever, which Rule 17.5 holds |
| B07 | **The nearest fit:** the step at 72 px, the place line at 36 px on two lines | `B07-End-Frame-36-As-Given` beside `-36-Fit`. As given, the tagline runs into the Charcoal band. In the fit the step still leads and the tagline clears the band |
| B09 | **Keep "In short", in the intro's place on a phone,** with the link to the steps under it | `B09-Act-First-Screen-390-Today` beside `-Proposed`. The block says in four short sentences what the paragraph under it says again in long ones. Together they push the first ask 247 px down. One of them should go, and the short one is the plain-language repair the accessibility lead asked for |
| B05 with B08 | **Both on the last slide.** Set "Slide 6 of 6" on the wordmark's row | `B08-Carousel-Slide-6-Proposed` beside `-Option-With-Wordmark`. The miss is 0.6 of a point, about 9 px of a 1,350 px card. One row of the band returns it. The last slide is the one a reader saves, so it carries the name and the step |
| B11, the explainer's front | **Refuse the two full lines as drawn.** A short form at block 03's own label, and the sentence on Question 3 in the back's notes | `B11-Explainer-Label-Today` over `-Proposed`. Three lines of one size stand stacked with no air, and the front gains a sixth label box. The cover and the poster take the rule well |
| B26 | **+0.025 em, with the letter after r at the font's own space,** as one value for every display line in print | `B26-Cover-Headline-Today`, `-Option-C-Both`, `-Option-A-Word-Space`, `-Option-B-After-R` and `-As-Specified`, stacked. As specified, the headline breaks onto the paragraph. Option C opens "behind the service." a little and holds on all twenty pages. The gain is small and it is true to the measure |
| B39 | **Hold it** | `B39-Cover-Issue-01`, `-02` and `-03`, side by side. Issue 02 is a title, one numeral and 92.4 percent Newsprint, and issue 03 is an empty frame. A plate that shows two covers failing Rule 05.1 teaches the wrong series. It returns when the one-figure form has a specification that passes and a photograph exists |
| C1 at 16 px on a dense screen | **Keep today's 16 px master from 16 to 23 px on every screen.** The smooth small master starts at 24 px | `C1-Lockmark-Pixels-Original-And-Proposed`. At 16 px on a 2x screen the smooth master's links blur, and today's master already draws round nodes there. At 24 and 48 px the smooth masters are plainly better |
| B35 | **Act keeps today's size and takes the 2 px line.** Market Power (CL-051) keeps today's line as the one named exception | `B35-Pillar-Row-48px-Today` over `-Proposed`. Act already stands 32 px tall, level with Track. At 1.19 times it rises 6 px over the row and stays the narrowest. Its width belongs to its shape, and so to B36. The icon designer reads the 2x sheet of 41 before the rule lands |

Four smaller things the drawings showed, for the record.

- **B10.** My first review asked for the questions beside the drawing from 64em. The drawing is authored 1,312 px wide, so that does not fit, and I withdraw it. The questions stand above the drawing at every width. Two sentences before them on a phone is right: `B10-Atlas-Home-390-Proposed` puts three questions on the first screen.
- **B06.** My figures for the thumbnail were by cap height: 14.6 px at 390 px, and 760 px wide at 80 px. The builder measured the drawn mark: 15.8 px, and 783 px wide. The builder's figures govern, and the ruling holds: 80 px.
- **B13.** The builder found that 276 pt also fits, with 1.3 pt to spare. I hold 272 pt, which leaves room for B26's word space.
- **B04.** `B04-X-Profile-390-Proposed` shows the promise first under a header that already carries the tagline. It reads as I expected, and my pick stands.

## The forecast

One figure changes. The new row is in `20261210_CD-Board-Scores.json`.

| Item | First forecast | Now | Why |
|---|---|---|---|
| 24 Reports: Research brief 01 | 4 5 4 4 5 4 | 4 5 **5** 4 5 4 | I held brand fidelity at 4 because the board had not shown how the beak comes inside. Option A now builds with no fault at 79.0 percent Newsprint, and by sight the cover is ours with the wordmark covered |

No other figure moves. The drawings confirm five items that I held at 4. The guide's cover shows 78 px of B on a first screen, so the front pages' brand fidelity stays. The atlas's answer still opens 1,415 px under the question pressed, so its clarity stays. No pixel fit exists for the pillar row on a 1x screen, so chapter 09's craft stays. The identity designer has not yet read the 24 px wordmark master, so chapter 03's craft stays. With the hinge in today's order, chapter 17 changes for the lever alone.

## Checks against the brief

- **Settled work.** Every card that changes approved work opens "Settled work: needs your answer by name", and the six identity cards sit under "Locked identity, by name". B20 adds "Yours alone".
- **Sketches.** Each proposed picture carries "Studio sketch", and the page says twice that no file in the guide, the kit or the exports has changed.
- **From the board alone.** You can answer B04, B13, B16, B29, B07, B26, C1 and C6 from their cards once BM-1 lands. B02 needs BM-2. B31, B39, B09, B11 and B35 need BM-3's words, and BS-5 to BS-7 would let you see them.

## Tested

- Browser run 1 (00:41 UTC, after "OK to open one"): the board at 1,440 px, one tab, seven screens of 1,500 px: the top, "What you decide", move 1, B13, B29, C1 and the scores. I read six of them, all but C1.
- Browser run 2 (after "OK to open one"): B20, B31, B05, C6 and the tested section at 1,440 px. I read B20 and B31.
- Browser runs 3 and 4 (back to back, after one "OK to open one"): the top and B29 at 390 px, then the stranger section and B29's second screen at 1,440 px. I read the phone pair and the stranger section. The tool reported the page's height at both widths.
- The three manifests, each entry's `fits` read for all 53 sketches, and the captions of eleven.
- Forty-six pictures from 18 sketches, set side by side or stacked by my own script, and read: B29's three covers; B13's three posters; B02's four mastheads and Option B's footer; B01's first screens at 390 and 1,024 px, today and proposed; B16's two drawings; B31's Newsprint stills; B07's three end frames; B09's phone first screens; B08's three last slides; B11's explainer pair and the cover's label; B26's five cover headlines; B39's three covers; C1's pixel sheet; B35's pillar rows; B26's tagline pair; the Track card pair; B04's proposed profile; B10's proposed phone view.
- The board's HTML by script: 294 pictures, 45 decision cards, eleven "Listed, not drawn", no missing picture, 104 placements before the first card; six cards' words; the board's own tested lists.
- The board script's picture function and its layout rules, and boards 1 to 3's rules for the same classes, to find why figures stack.
- The report's subsection "What the first drawings showed", whole.
- The Track card's source lines, counted on today's picture: twelve.

## Not tested

- axe, the keyboard, the dark theme, and the board at 360 and 1,024 px.
- Most of the page. I saw eleven screens of a page 347,690 px tall, and the cards for B01, B03, B06, B10, B12, B14 to B19, B21 to B28, B30, B32 to B38 and C2 to C5 by their words or not at all.
- The contact sheets. I built all 37 and opened none, since my own side-by-side views served the rulings. I opened no picture of 35 sketches: B03, B05's three, B06's two, B09's article, B10 at 1,440 px, B11's poster, B13's headline crops, B15, B21, B23's two, B24's three, B25's two, B26's opener, B28, B30's two, B32, B33, B35's sheet of 41, B36, C1's two others, C2, C3, C4's two, C5 and C6. My first-turn ruling on C6 rests on the builder's counts.
- B16's three Policy boxes, the Charcoal stills of the hinge, and the lower halves of B35's sheets.
- The lever in motion or in stills, and any motion at all.
- No proposal is built in the guide or the kit. A sketch is a drawing in a scratch copy.
- The builders' three notes files, beyond what their manifests repeat.
- The 9 px figure for B05 with B08 is my arithmetic on the builder's 59.4 percent, and the row move is not drawn.
- B11's short form in its 160 pt column, and B09's phone screen with "In short" in the intro's place. I ruled on each from the drawing that fails.
- Any real reader (DR-202).

## Risks for you to weigh

- **B02.** The footer keeps the masthead clean at every width and puts the switch a page away. The device sets the theme first, so most readers never need it.
- **B13 and B29.** These are the two moments the simulated readers enjoyed most. B29's Option A keeps the cover's ampersand and shows its beak. B13 gives up the poster's ampersand for a headline that speaks to the reader.
- **B31.** The motion director's reason, that the red mark should move first, is sound for the lever and I take it there. For the hinge it would add an entrance our own motion rule does not hold.
- **B39.** Holding it leaves Rule 24.5 with one cover drawn of three forms. That is today's state, and it is honest.
- **The board's length.** After BM-1 and BS-1 the page should fall well under half its height. Until then, use the reply line's links to move between cards.

## After the fix turn

A third look, December 10, 2026, 01:12 to 01:13 UTC, at the board's build of 01:08 UTC (597,878 bytes). One browser run at 1,440 px after `browsers.sh` said "OK to open one": five screens of 1,500 px, all read.

**The board is ready.** Every criterion scores 4 and no Must stands open.

| Item | Craft | Clarity | Brand fidelity | Usefulness | Evidence honesty | Accessibility |
|---|---|---|---|---|---|---|
| The fresh-eyes elevation board as a page, after the fix turn | 4 | 4 | 4 | 4 | 4 | 4 |

| Must | Result | The screen I judged from |
|---|---|---|
| BM-1, today beside proposed | Met | `d-b13+250`: the three posters stand in one row, each with its margins drawn, and the caption says they are reduced to about 79 percent to share the row. `d-b29+250`: the three covers stand in one row and the three beak crops in a second. `d-b01+300`: the phone pair and the 1,024 px pair stand side by side. `d-b02+300`: the mastheads run down one column. The tool reports the page 180,093 px tall at 1,440 px, where it was 347,690 |
| BM-2, B02 at 1,024 px | Met | `d-b02+300`: today's two rows at 1,024 px, then Option B with every part on one line, then Option A, whose "Who Do They Answer To?" breaks |
| BM-3, the rulings in the words | Met | `decide`: the reply line reads B01 to B19, B21 to B33, B35, B37, B38 and C1 to C6, with B20's option blank. The choices table gives B02 as a fifth footer group. The note under it holds B34 and B39 and says the hinge keeps today's order and the lever takes the new one |

Craft rises from 3 to 4. The pairs now stand where the eye can compare them, and the page is about half its first height. I hold craft at 4 and no higher because I read five screens of about 120.

**Nothing new stops you from deciding by sight.** Two small things, neither a Must:

- B13's captions run five lines each, since each says the stated size and the reduced size. The words are honest and could be one sentence shorter.
- My run measured the page at 180,093 px, and the builder's check gives 179,994. The 99 px may be the host's wrapper. I did not find the cause.

**Tested.** The five screens named above, at 1,440 px, light theme.

**Not tested.** The 390 px view after the fix, the dark theme, axe, the keyboard, and every card but B01, B02, B13 and B29. I did not open the new sketches the Shoulds added: the lever's stills, the Act page's phone screen, the last slide at 67.7 percent, the explainer's two drawings and the pillar row with Act at today's size. The builder's check reports axe at 0, 452 of 452 links and 229 of 229 pictures; I did not run it.
