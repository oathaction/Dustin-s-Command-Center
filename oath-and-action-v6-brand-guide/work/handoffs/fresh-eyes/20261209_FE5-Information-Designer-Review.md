# FE5, information designer: fresh-eyes review

Oath & Action Brand Guide, Edition 06. Reviewer FE5, an information designer at the level of the best newsroom graphics desks. Started December 9, 2026, 22:54 UTC (from `date -u`).

Status: in progress. Sections fill in as the review runs.

## First impressions

Written after the cold read of 37 pictures and before Part 2 of the brief or any record.

**What a first-time viewer meets.** A warm gray page, heavy black headlines set tight, and one red. A chart kit sorted by the sixteen questions a reader brings ("Which is bigger, and how do they rank?", "How sure is it?"). Every chart carries a small black tag (Finding, Association, Estimate, Illustration), a line that names the record, a title written as a full sentence with its numbers in it, a measure line, notes and a source. A second system draws cause and effect: pills for variables, a small tag for the sign, a dashed line where the evidence is weaker. It reads as the work of a careful research desk. I would guess a nonpartisan civic publisher or a statistics office with a good designer.

**The first five seconds, and after a minute.** In five seconds: sober, exact, monochrome, dense. I trust it before I have read a number. After a minute the feeling changes. The words outweigh the marks. On most cards the title runs three to five lines and the drawing under it is the smallest thing on the card. The Instagram card on imprisonment rates gives five lines to its title and one thin band of dots to its data. Two "data" cards for X and LinkedIn hold one large number and no drawing at all, above a third of a card left empty. The titles often say everything the chart says, so the chart confirms the sentence and the eye has no reason to stay. Across the 96 or so worked charts on the contact sheets, nearly every one wears the same gray bars and the same black line, and few feel like the chart a desk would lead a story with.

**Trust, and the next step.** I would trust it. The labels admit limits in plain words: "Too close to call (−1.0)", "No clear change (+0.2)", "States count prisoners in different ways", "a preliminary figure". The failure plates teach real faults: a cut axis, party red and blue, presidential bands laid over a 25-year decline, a tooltip that hides the values. A skeptic can check every source line. What I would do next is less clear. The charts end on a source, and few of them hand me a question to carry on with. The atlas home does: "Start from a question", with "Why did my rent go up?" under it, is the most inviting thing I saw.

**With the wordmark covered.** Yes for the system, less so for a single chart. The Newsprint ground, the tight black grotesque, the black evidence tag with its gray record line, and one dark bar among gray bars add up to a recognizable hand. The evidence tag and its line are the most ownable device, because no other publisher I can think of prints the kind of claim above the title. A lone line chart cropped from its card could belong to several careful newsrooms. The loop drawings are more distinct: the pill, the pentagon sign tag and the tick marks for delay look like nobody else's.

**The strongest thing.** The honesty is drawn, and I can see it. The dumbbell on reported voting by age prints "Down 3.7 points" beside two rows and "Too close to call" beside the third, in the same weight and place. That is a statistical judgment a general reader can use, and it costs no jargon. Close behind it: sixteen reader questions as the way into chart choice, and the plain names on the atlas home (Wealth, Voice, Elections, Checks, Policy, Your household) with the model's own names set small beneath.

**The weakest things.**

1. Words crowd out marks. Long finding titles, a record line, a measure line, a reading line, notes and a source leave the drawing a small share of its own card. On the email area chart and the Substack sentence with two small lines in it, where the words were cut back, the work is at its best.
2. The social data cards carry no data drawing. "Fewest laws in ten Congresses. 274" asks me to take the comparison on faith, when ten columns would show it in a glance.
3. "$1,384.1 million" is a number nobody says. A desk would print $1.38 billion.
4. The open-dot key on the imprisonment card reads "Prisons and jails form one system, so the rate includes jail populations". A stranger takes that as a statement about every state. It applies to the six open dots only, and the card never says which states they are.
5. The atlas home map tangles at its lower right. Eight or nine gray arrows cross between Checks, Policy, Technology and Your household, with small counts floating beside them, and I could not trace two of them to their ends.
6. On the register, Documented and Well supported share one solid arrow, told apart by a small square. That is a slim difference for the two grades a reader most needs to tell apart.
7. The brief's timeline stacks its labels 1, 2, 6, 5, 4, 3 from top to bottom, so the eye reads the events out of order.
8. The vertical video frame leaves its lower third empty and sets an eight-line source block in the middle of a moving picture.
9. The loop page gives its headline about a third of the screen and the drawing it exists for about 300 px.

Questions I am carrying into the review: do the long titles survive a phone and a social card; does one chart need three numbers in its title; where does color do work and where is it only gray; how many of the sixteen families hold a chart I would lead with.

## Working notes (kept as the review runs; the return form follows below once written)

- 23:10 UTC. Read the rest of the brief. Read all eleven chapter 14 light sheets at 1440 px and all four chapter 15 light sheets, plus the phone sheets 14-01, 14-03 and 15-01.
- A measure from the chart kit's specs (`work/build/chart-kit/specs/s*.json`, 108 specs, S01 to S110): the median chart title runs 22.5 words. 69 titles pass 20 words, 36 pass 25 and the longest (S16) has 32. Many titles carry three figures. This is the number behind the first impression that words outweigh marks.
- S18 at true size (`PACK/guide/read/1440-light/s-14-s18.png`): the drawing takes about 230 px of the card's 870 px of height, a little over a quarter. The benchmark tick is a fine idea and reads at once. The label "14.4%" runs into the tick line at x 395 to 398.
- 23:40 UTC. Thirty charts read at true size so far (crops in `/tmp/claude-0/s/609202627849/scratchpad/fe/work/FE5/t01.png` to `t15.png`, cut from `PACK/guide/newsprint-2x-1440/` and halved): S18, S19, S04, S20, S22, S11, S25, S26, S02, S14, S27, S30, S33, S34, S44, S45, S46, S47, S48, S49, S50, S51, S53, S54, S55, S56, S57, S58, S59, S06.
  - Strong: S02 (the breaks in the series are drawn, and the 2021 note says the timing alone does not show the cause), S18 (benchmark tick), S57 (filled and open dots for "past the margin of error"), S20 (the one red on the line the title names), S27 and S33 (one line lit against a gray field), S19, S49, S53.
  - S25: eleven lines of words stand before the first bar (title four lines, measure line five, reading guide two). The measure line holds method ("the latest month the Office of Personnel Management did not flag as incomplete") that belongs in the notes.
  - S59: fourteen lines of words and a five-item key stand before the drawing.
  - S14: the title's figure, the three-month average of 51,000, is not labeled on the drawing. The only labeled figure is September's own +29,000. The key also repeats "Three-month average", which the drawing labels directly.
  - S44, S47, S64, S76: figures such as "$7,395.8 billion", "$1,667.1 billion", "$40,327.1 billion" and "$1,384.1 million" are written in a unit one step too small. Rule 14.12's own chart says "$5.40 trillion".
  - S45: the title names buildings of five or more units, and that part is drawn in Prussian on top of Charcoal. The two inks are close in lightness (ratio to compute), and the black "One unit" part takes the eye.
  - S56: the connected scatter has no direction marks along its path, so a reader cannot follow time through the loop without reading five date labels.
  - S34: circles sized by area and set above and below a line make the rise in votes to end debate harder to judge than columns would.
  - S30: the labels on the steps are "Public Law 115-97", "Public Law 117-2" and "Public Law 119-21", which tell a first-time reader nothing until the notes.
  - S58: the scale starts at $50,000 and the measure line does not say so, where S20 and S02 state their scales.
  - S27: "more than seven times their level" is in dollars not adjusted for inflation. The measure line says so, and the title does not.
  - S18: "14.4%" touches the benchmark tick. S47: the "Veterans' benefits and services" tile wraps to five lines.
- 00:05 UTC. Twenty-two more at true size (crops `t16.png` to `t27.png`): S85, S87, S01, S61, S64, S65, S68, S72, S73, S75, S76, S07, S12, S16, S78, S80, S81, S83, S84, S37, S15, S90, S94, S89. Fifty-two charts in all, in every one of the sixteen families.
  - The maps are the kit's best craft: S80 (Michigan split into two panels by the party that won, shaded by margin, with no red or blue), S83 (dot density), S84 (four small maps on one key), S78, S81, S16.
  - S65: the third row is labeled "Not ended for a procedural reason" and its black tail is "Ended for a procedural reason", so a reader meets a negative label on the gray part and its opposite on the dark part. The title compares 16.0 million with 6.9 million, and those two parts sit in different rows, with different fills and no shared baseline.
  - S94: the date squares are about 7 px, and none carries a name, so April 15 looks like any other square.
  - S75: ten bill numbers with no subject words. S68: the open diamond on two lines has no key on the card.
  - S15: 51 rows at 78 px each, 9,399 px tall at 1440 px.
  - S01: the title speaks for a May 2023 survey on a stock-trading ban alone, and the lower half shows 2026 votes on a bill that pairs the ban with photo ID. The reading guide says so. FE11 owns the question of how that pairing reads.
- 00:30 UTC. Twenty charts read at 390 px, four to a picture at true size, the first 1,520 px of each (`p1.png` to `p5.png`, with a red tick at 660 px for the first screen of a 390 by 780 px phone under its browser bar): S17, S11, S06, S15, S33, S34, S44, S57, S76, S78, S81, S12, S37, S73, S83, S16, S02, S14, S47, S22.
  - No mark of the drawing shows in the first 660 px on eight of the twenty: S15, S33, S34, S44, S57, S37, S73, S16. Under a quarter of the drawing shows on four more: S78, S81, S06, S14. Eight show most of it: S17, S11, S76, S12, S83, S02, S47, S22.
  - S57's title runs seven lines at 390 px, S16's eight, S73's seven. S33's reading guide runs seven lines and S15's six.
  - S16 at 390 px (`z_s16_phone.png`, a crop of `PACK/guide/newsprint-2x-390/s-14-s16.png` at 0, 1360, 700 by 480): about thirty state labels with leader lines cross circles and each other; "MS", "TN", "KY" and "LA" pile up under Alabama.
  - Good phone redraws: S11 (ranked by size of shift, one row a state), S78 (tile grid), S37 (chips with the route's name in each), S12 (shade steps in place of arrows), S02 (notes moved under the drawing).
- 00:40 UTC. Twenty-one charts converted to grayscale (`g1.png` to `g7.png`): S22, S25, S44, S45, S46, S06, S37, S78, S81, S84, S16, S80, S20, S14, S59, S07, S55, S73, S05, S08, S82. All keep their meaning. Every Verdigris sequence keeps its order. Two lean on a second cue: S06's "Up" and "Down" tints come out the same gray and the arrow and word in each cell carry the reading; S45's Prussian part sits on Charcoal at 1.41 to 1 (computed from #1F2D5A and #121212 with the WCAG luminance formula), so the part the title names is the faintest edge in the drawing.
  - Computed contrast between brand colors used side by side in data: Charcoal and Prussian 1.41 to 1; Stone and Verdigris 1.28 to 1; Charcoal and Verdigris 3.95 to 1; Verdigris and Prussian 2.80 to 1.
