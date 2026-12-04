# Chat 14c editor notes

Editor: oa-editor, chat 14c, December 4, 2026. Brief: `work/handoffs/phase-4/20261204_Chat-14c-Brief.md`, section 5.1. Everything below is a proposal for Phase 4 board 2. I changed no generator, chapter, renderer, spec, plate or export; my kit runs used scratch copies of two chart specs and wrote nothing (section "Tested").

## Where I am

- 16:05 UTC: started; read the brief, my role file and chapter 02's writing rules, then V39 sections 1 and 2C, V38 section 2C, the decision log from chat 14b on, the creative director's review and rescore, the five readers' "For Dustin" sections and the register from line 1032.
- By 16:21 UTC (clock read 16:20:58): W1 to W8 drafted, with the kit's checks run on W4 and W5 in scratch and W1's cues checked by a script that applies the renderer's cue rules.
- 16:24 UTC (clock read 16:24:24): W1 to W8 written below, with the script sweep. Waiting for the main session to resume me for the read of the board's text.
- 16:28 UTC (clock read 16:28:33): W5b written at the coordinator's request, with its kit checks and the sweep; W5 kept as the record of what was tried.
- 16:53 UTC (clock read 16:53:36): the board's first draft read ("## Board text read"): 46 fixes for the board builder, two notes for the apply pass. Waiting.
- 17:03 UTC (clock read 17:03:32): CB-M2, CB-S3 and CB-S6's words written under "## Words for the CD's fixes"; CB-S5 and CB-M1 wait for the board builder's "## Rule 01.9 counts" and "## L8 measures".
- 17:08 UTC (clock read 17:08:07): CB-S5 (B8, under the coordinator's new recommendation) and CB-M1 (B3's card) written from the builder's sections and swept by script: 10 quote blocks, 677 words, no dash, straight quote, filler, corporate verb, hedge or exclamation mark; each negative read by eye ("counts toward none", "no run of examples", "no mark of ours", "not measured", "No place … without", "upright: none"), none a "not this, but that" turn.

## Words for the board

Each item gives the words (in quote blocks, the exact text to place), where they go if Dustin approves, what I read them against, and the facts behind them. Curly quotes and apostrophes in the quote blocks are the ones to place.

### W1. A38's voice line at 0:50 to 0:58 (item B1, with ED14-1; register row "A voice line for the step")

The words, spoken as one run:

> The Bureau that ran this survey asks what you think of the questions on another, the American Community Survey. Send yours by email or at Regulations.gov.

As cues, in place of today's six cues from 50.0 to 58.2 s (`frame: 'host'` on each):

| Start | End | Cue | Characters | Seconds | Characters a second |
|---|---|---|---|---|---|
| 50.0 | 51.6 | The Bureau that ran this survey | 31 | 1.6 | 19.4 |
| 51.6 | 52.7 | asks what you think | 19 | 1.1 | 17.3 |
| 52.7 | 54.2 | of the questions on another, | 28 | 1.5 | 18.7 |
| 54.2 | 55.8 | the American Community Survey. | 30 | 1.6 | 18.8 |
| 55.8 | 57.0 | Send yours by email | 19 | 1.2 | 15.8 |
| 57.0 | 58.2 | or at Regulations.gov. | 22 | 1.2 | 18.3 |

Today's six cues: "The Bureau runs another survey, / the American Community Survey, / and asks what you think / of its questions. / Send yours by email / or at Regulations.gov."

**Counts against the caption limits** (the cue rules in `renderers/video-frame.mjs`, `dd4_files()`: each cue 1 to 7 s, 20 characters a second or fewer, two lines at most of 42 characters for the landscape cut and 34 for the vertical, no overlap; `check_limits()` in the generator holds no cue rule). The whole list of 35 cues with W1 in place: 0 faults. Every cue in the block is one line of 34 characters or fewer, chat 14's own form (AL-57), so it sets in one line in all four caption files and splits no name. The fastest cue is 19.4 characters a second, the same as today's first cue. The block runs 149 characters and 26 words in 8.2 s, 18.2 characters a second on average and about 190 words a minute (today: 142 characters, 24 words, 17.3 and about 176). The chart's cues at 0:08 to 0:12 run at about 190 words a minute too. The video stays 1:05 long, the one-second pause at 0:58 (58.2 to 59.0 s) and the end frame's cues stay as they are, and each cue ends where a phrase ends, as today's do.

**Why these words.** FU1 (`20261201_Chat-14-Research-Lead-Notes.md`) found that the Census Bureau's notice names no voting question, and that the honest tie is the agency and the act: a viewer can tell the Bureau what they think of the questions it asks households. So the line ties the step to the video through the Bureau that ran the voting survey the video just named at 0:40, and claims no voting use for the American Community Survey. "another" keeps RP1's point that the step concerns a different survey, and the second sentence keeps Rule 23.12's "the step's place and the way to take it in the voice". "of the questions on another survey," would run 35 characters, one past the vertical cut's 34, so "survey" stays understood.

**Read by eye:** the actor comes first and acts ("The Bureau ... asks"); no reveal, contrast, slogan or hedge; the run ends on the way to take the step. "this survey" points back to "the survey's voting supplement" at 0:40 to 0:43.5.

**Where it goes if Dustin approves B1:** `PAGES['A38']['cues']` in `work/build/scripts/phase-4/phase4_ch23_build.py`, the six cues from 50.0 to 58.2. The transcript's 0:50 paragraph follows from the cues; the description and the transcript's last paragraph (`_STEP_WAY`) keep their words, which already say the survey is a different one. The four caption files and A38's exports are rebuilt by the kit.

**On the board's sketch:** W1 plays over the host frame from 0:50 to 0:58. The end frame (0:59 to 1:05) keeps its own cues, the dated step and the tagline. So on B1's sketch W1's first cue is the caption on A38's 0:50 frame; brief section 4, item 2, says "as the caption on A38's end frame".

**What B1 would also change in chapter 16** (for the apply pass only, if Dustin approves B1; `R['16.10']` in `work/build/scripts/phase-4/phase4_ch16_build.py`):

- `frames`, the 0:02 row becomes `('0:03', 'host', 'Placeholder: Dustin Cathcart on camera', 'The Census Bureau asks a sample of citizens whether they voted after each federal election.')`, A38's host line.
- `frames`, the 0:50 row becomes `('0:50', 'step', 'Comment on the American Community Survey by January 4, 2027.', <W1's words above>)`; the design director checks the label's width in its cell.
- `correct_caption`: "The question comes in the first two seconds and the step at 0:50." becomes:

> Dustin asks the question over the title frame from 0:00 to 0:03, and the step comes at 0:50.

- `correct_alt`: "Dustin on camera with his name plate at 0:02" becomes "Dustin on camera with his name plate at 0:03".

### W2. Chapter 19's 1.4.2 words (item B6; register row "Chapter 19's 1.4.2 words")

Today: "No product plays sound; chapter 23 if a page ever does."

> No page of ours plays sound by itself. The video’s voice and music wait until a reader presses Play (Rule 16.13).

**Where it goes:** `MAP['1.4.2']`, its third item, in `work/build/scripts/phase-2/stage_c_ch19_build.py`. The status stays `none` ("Not used today"), and `NONE_WHAT`'s "sound that plays itself" stays true, so the opener's counts and Rule 19.1's lists do not move.

**Facts:** Rule 16.13 says "The platform’s player loads only when a reader presses Play, and the video never plays by itself, with sound or without it." Rule 16.10's specifications give the video music ("Under the voice, and silent while a figure is read"), so the sentence names the voice and the music. "No page of ours" holds the sentence to what WCAG 2.2's 1.4.2 covers, audio on a web page. TikTok, Reels and Shorts start a video in their own feeds by themselves (my knowledge of the apps, not measured); that is the platform's player, and the sentence claims nothing about it.

**Read:** 8 and 13 words. The negative opening follows the map's other "Not used today" rows ("No product streams live today", "No form has more than one step today"), and the second sentence gives the fact with no "not this, but that" turn.

**A matching change, for the same answer:** the row's rule list is `['17.3']`. Rule 16.13 names 1.4.2 in its basis, and chapter 16's own WCAG rows map Rule 16.13 to 1.4.2. If Dustin takes W2, the list becomes `['16.13', '17.3']`, the rule that states it most fully first, as the map's comment asks, so the row links the rule its words name.

### W3. CD-S1's legend line (item A8; register row "CD-S1 (CD2-S3)")

**The form.** A measure note drawn inside a frame shown below true size leaves the frame and becomes a line of its own under it, after the frame's numbered legend lines, in the legend's type. It takes no numeral, since no box in the frame keys it. Its words are the note's own, ending in a period: the part and its figures, then, after a colon, where the figures come from, the way the numbered lines already end ("measured December 1, 2026" or "our estimate"). A note that names no part, such as "Typed by YouTube" beside our name, gains the part's name before the colon. The line describes the frame itself, so it shows whether or not the safe areas are switched on; how the generators print a legend for a frame whose overlay is off is the design director's contract (the register's row).

**Worked example: `s-22-1`, the frame "1440 px, the header, shown at 50 percent on a 1440 px screen".** Today the note sits inside the frame at 13 px in its markup, shown at half size:

"The wordmark 24 px tall, the size we set, in a bar 76 px tall: Substack’s bar runs the wordmark size plus 52 px, measured on two live Classic publications, November 28, 2026"

As the line under that frame:

> The wordmark 24 px tall, the size we set, in a bar 76 px tall: Substack’s bar runs the wordmark size plus 52 px, measured on two live Classic publications, November 28, 2026.

The 390 px frame beside it shows at true size, so its note stays where it is.

**If the board builder uses `s-23-15` instead:** the frame "1440 px, the channel, shown at 50 percent on a 1440 px screen" holds two notes, "Typed by YouTube" (beside "Oath & Action") and "The thumbnail’s size in YouTube’s grid: our estimate". As lines under it:

> The channel’s name, Oath & Action: typed by YouTube.
>
> The thumbnail’s size in YouTube’s grid: our estimate.

**Where it goes if Dustin approves A8:** the apply pass after board 2, in every frame CD-S1 names (`s-22-opener`, `s-22-1`, `s-22-3`, `s-22-4`, `s-23-15`, `s-23-21`), through `est_tag` in `renderers/substack.mjs` and `social.mjs` and the generators' `legend()`; each line keeps its note's words, with the period, and a part's name where the note gave none.

### W4. S17's title (item B7; the evidence reader's "For Dustin" 1)

> The 118th Congress, which sat in 2023 and 2024, produced 274 public laws, the fewest of the ten Congresses charted.

Today: "The 118th Congress enacted 274 public laws in 2023 and 2024, the fewest of the ten Congresses charted."

**Read against chapter 02 and chapter 14:** it passes, and I suggest no change.
- Rule 14.2: one full sentence. H08: the grade is Documented, and "produced" states the record's count with no causal verb; the chart kit's word check passes it (below).
- The fix holds: the years now say when the Congress sat and no longer date the laws, 65 of which became law in January 2025 (ST-1). "which sat in 2023 and 2024" matches the measure line's "the 118th (2023 to 2024)".
- Rule 14.6: the title still names the 118th, the column `labels.named` lights, so no ink moves.
- W20: "the fewest of the ten Congresses charted" holds (274 is the minimum of the ten rows, per the spec's own check note).
- "ten" stays a word, as in the approved title and in Rule 01.9's "ten domains"; H06 asks words only for one to nine.
- One finding in both chapters: chapter 23's alt and post say "the fewest of the ten Congresses from 2005 to 2024", where no chart sits beside the words; "charted" fits a title printed on its chart.

**Where it goes:** `title` in `work/build/chart-kit/specs/s17.json` (the approved chart kit, G3-02). Chapter 14's generator (`phase3_ch14_build.py`) then rewrites the example log, `work/build/guide/entries/14-example-log.json`, whose line 191 holds today's title. On the page of record the title prints once, S17's own figure in chapter 14.

### W5. S95's qualification (item B7; the evidence reader's "For Dustin" 2)

The evidence reader's words: "Sentences of more than one year; in six states the rate includes jail populations". Against chapter 02 they read well as the last part of a source line: H04's own example ends the same way, a phrase, a semicolon and a clause.

**Joined to the card's line, they do not fit the card.** I measured the card's source line with the chart kit's own metrics and wrap, at 36 px in the 824 px the sign-off leaves (`forms/social-data-card.js`), and ran the kit's check on scratch copies of `s95.json`:

| Card line (`labels.card_source`) | Lines at 36 px | Kit check |
|---|---|---|
| Today: "Every state’s rate: Bureau of Justice Statistics, Prisoners in 2023, Table 7. Chart: Oath & Action" | 2 | PASS, 0 faults |
| The evidence reader's: "… Table 7. Sentences of more than one year; in six states the rate includes jail populations. Chart: Oath & Action" | 4 | FAIL, 6 faults: on the square crop, Newsprint and Charcoal, the dot plot's axis numbers 0, 200, 400 and 600 overlap |
| Proposed: "… Table 7. Sentences of more than one year. Chart: Oath & Action" | 3 | PASS, 0 faults, both crops and both grounds |

Rule 23.2 asks the card's short source line to set "in three lines or fewer", so four lines fail there too. Shorter wordings of both halves ("six states include jail populations", "six states include jails") still set in four lines.

The card already prints the second half. Its key, over the dots on both crops, reads "Prisons and jails form one system, so the rate includes jail populations" (`labels.key_open`; seen on the 1,080 by 1,350 export and in its alt). So I recommend the card's line take only the first half:

> Every state’s rate: Bureau of Justice Statistics, Prisoners in 2023, Table 7. Sentences of more than one year. Chart: Oath & Action

This changes the evidence reader's words in form, and the reader signs off any word that states or frames a figure, so it needs that sign-off or the main session's call (Requests).

**The post words** (`card.post`) are prose, so the qualification goes in as a full sentence, after "… Table 7, gives every state’s rate.":

> The rates count prisoners serving sentences of more than one year, and in six states they include jail populations.

It joins the measure line's "prisoners serving sentences of more than one year" to the key's "the rate includes jail populations". The post runs 267 characters today and 383 with it, inside Instagram's 2,200 (`LIMITS`).

**Where it goes:** `labels.card_source` and `card.post` in `work/build/chart-kit/specs/s95.json` (the approved chart kit). A34 follows by itself for its post, which is `card.post`, but its alt quotes a typed copy of the card's line, `_S95_SIGN` in `phase4_ch23_build.py`, which has to change with it. A36 does not follow by itself: `app_a36()` in `renderers/social.mjs` cuts the story's line from the card with `/Every state’s rate:.*?Table 7\./`, which stops before any qualification, and A36's view alt in the generator types the same line. The story's line box, 822 px wide, needs the kit's fit check once it grows. Chapter 23's plates that quote the card's line in their alts (`s-23-opener`, `s-23-3`, `s-23-8`, `s-23-9`) follow from those two sources.

**For the evidence reader:** the story names Massachusetts and Mississippi, and neither is among the six combined systems (Alaska, Connecticut, Delaware, Hawaii, Rhode Island and Vermont), so the jail half does not bear on its two figures. Massachusetts, the card's low end, carries its own reporting difference in S95's table, footnote "d,f": "Includes a few sentences of one year or less, and people serving 1 to 2.5 years in local jails". Neither wording of the qualification names it.

### W5b. S95's qualification in a form that holds for every state the card names (item B7; the coordinator's request, 16:27 UTC)

W5 above stays as the record of what was tried. The main session's reading holds: the card prints its title ("sentenced prisoners") and its key (the six combined systems) but not its measure line, and Massachusetts, named at 96, carries footnote "d,f" in S95's own table, "Includes a few sentences of one year or less, and people serving 1 to 2.5 years in local jails". So W5's "Sentences of more than one year." would be untrue of the one named state it bears on. These words frame a figure, so they go to an evidence reading in the apply pass before anything changes.

**1. The card's line** (`labels.card_source`):

> Every state’s rate: Bureau of Justice Statistics, Prisoners in 2023, Table 7. States count prisoners in different ways. Chart: Oath & Action

It holds for every state, Massachusetts included: S95's table gives each state's "Reporting difference" (jail populations in the six combined systems; a few sentences of one year or less; people waiting in county jail; people serving 1 to 2.5 years in local jails; a state's own prisoners held elsewhere, or people in residential confinement, left out), and the card's grade line already says the counts are the ones "the states report". It names no exception, so it claims none for Mississippi, whose row has no footnote.

| Card line | Lines at 36 px in 824 px | Chart kit check, both crops, both grounds (with its width sweep) |
|---|---|---|
| Today | 2 | PASS, 0 faults |
| "… Table 7. States count prisoners in different ways. Chart: Oath & Action" | 3 | PASS, 0 faults |
| The second choice, "… Table 7. States differ in who they count. Chart: Oath & Action" | 3 | PASS, 0 faults |

Other wordings measured: "Each state reports in its own way." and "Reporting differs by state." set in three lines; "Some states also count people in jail." sets in three but leaves out Massachusetts' shorter sentences; "States differ in which prisoners they count." sets in four. A true wording does fit in three lines, so the card can keep a qualification.

**2. The post words** (`card.post`), after today's "… Table 7, gives every state’s rate.":

> The rates count prisoners serving sentences of more than one year under each state’s authority. Massachusetts’ rate includes a few sentences of one year or less, and people serving 1 to 2.5 years in local jails. In six states, Alaska, Connecticut, Delaware, Hawaii, Rhode Island and Vermont, prisons and jails form one system, so their rates include jail populations.

Where each fact comes from, in its source's words: the first sentence is S95's measure line ("prisoners serving sentences of more than one year under each state’s authority"), recast as a sentence; the second is the table's words for footnote "d,f", after "Massachusetts’ rate"; the third is S19's approved note 2 word for word (S95 is S19's chart redrawn as a card, and the card's open dots mark the same six). The post runs 267 characters today and 635 with these, inside Instagram's 2,200 (`LIMITS['instagram_post']`).

**3. Where each goes:** both in `work/build/chart-kit/specs/s95.json` (the approved chart kit, G3-02). A34's post is `card.post` and follows by itself; A34's alt quotes the card's line through `_S95_SIGN` in `phase4_ch23_build.py`, a typed copy that has to take the same words. A36's story cuts its line from the card with `/Every state’s rate:.*?Table 7\./` in `app_a36()`, `renderers/social.mjs`, which stops before the new sentence: extend it to stop before "Chart:", and change the typed copy in A36's `view_alts.story` in the generator. Measured with the chart kit's metrics at the story's 36 px in its 822 px box, the story's line grows from two lines to three, 47 px taller, rising toward the figures; the application kit's fit check decides it. Chapter 23's plates that quote the card's line in their alts (`s-23-opener`, `s-23-3`, `s-23-8`, `s-23-9`) follow from those sources; chapter 14's S95 figure draws the card from the spec.

**Read:** the card's sentence is 6 words, active, with the actor first. The post's three sentences run 16, 21 and 24 words, each on its own frame. Sweep results under "Tested".

### W6. Rule 01.9's sentence on a step (item B8)

> A step counts as an example, and when it falls in the same domain as the post or email it ends, the two count as one.

**Where it goes:** Rule 01.9's rule paragraph in `work/build/scripts/phase-2/guide_editor_ch01.py`, after "Count them within one unit: a chapter of this guide, a report, or a month of newsletter issues." The rule's specifications (`SPECS01["01.9"]`) gain a row:

> A step | An example; one example with the post or email it ends when the two share a domain

**Facts:** this is chat 13b's count as the evidence reader corrected it under SB-1, and D4-926 reads the rule this way until Dustin answers. Chapter 22's post, S28 with AmeriCorps' step, both in D10, counts once; the email's chart S29 (D01) and its FDA step (D04) count twice; the welcome's S20 (D09) once: four examples in four domains.

**B8's other half** ("hold every chapter to the limits") needs no new words, since the rule's words already hold every unit to them. Two consequences the board should state plainly: under one in four, a unit with fewer than four examples cannot pass, and under one in five, a unit with fewer than five examples cannot name any state. Chapter 22 names none.

**Chapter 23's count:** chat 14's research lead counted charts only for chapter 23 (FU1: "a step is not a chart example"). Under W6 its step joins the tally: the American Community Survey comment, which ends the video and TikTok's photos (chapter 23's sources list: "The step in the video and in TikTok’s photos"). Its domain is not recorded in the files I read. By my count chapter 23 passes whichever domain it takes: it holds nine charts in nine domains, so with the step counted once or twice no domain holds more than two of ten or eleven examples, under one in four.

**Read:** one sentence, 25 words, active, no hedge. It counts by domain only, as the record states the method; how a step that names a state is counted is not in the record.

### W7. Rule 05.1's sentence on an approved chart placed whole (item B9, with DD2-NF1)

> The three limits bind the layouts we compose. Where a view places one of the chart kit’s approved drawings whole, such as a chart card, or sits inside a platform’s own layout, such as Substack’s plain ground beside a post, we measure its Newsprint share and report it as it stands.

**Where it goes:** Rule 05.1's second rule paragraph in `work/build/scripts/phase-2/stage_a_systems_ch05.py`, after "A single view may fall outside them.", where DR-310 and DR-312 placed the rule's last additions. The specification "Newsprint in each view" gains, after its value:

> ; an approved chart placed whole, or a platform’s own layout, measured and reported as it stands

**Facts:** S95's card at 88.6 percent Newsprint, its square at 89.0 and Substack's S28 still at 89.1, each a chart kit drawing approved at G3-02 (register row "The 4:5 chart cards over 85 percent Newsprint"); A26's frames at 85.9, 88.1 and 88.3 percent under Substack's own layout, which sets a post in a 728 px column with plain ground each side (DD2-NF1). The first clause answers B9, the second DD2-NF1, which the board's item names.

**Read:** 8 and 44 words. "as it stands" says the drawing is not redrawn to meet the limits, without a "not" turn. The rule's first sentence, "Every view keeps three limits.", stays; the new sentence narrows "view" to the layouts we compose, so the two read together.

### W8. The line under DR-350's second upright frame (item A3; register row "A line under DR-350's second tall frame")

The register's draft needs a change: "A second tall frame, with a shorter line on screen and the whole line in the caption file and the description, is drawn for our founder and editor to choose between the two."
- It states one of AL-73's options as settled. Under the recommendation and D4-794, version B's caption file carries the source as the voice says it, and S04's whole line goes in the description, the transcript and the chart's page.
- "is drawn" hides who acts (W02).
- The chapter's term is "upright frame" (nine uses in chapter 23's generator, none of "tall frame").
- "for our founder and editor to choose between the two" goes stale once he chooses, and the board says it already.

With the recommendation (the source spoken; the whole line in the description, the transcript and on the chart's page):

> This upright frame shows a shorter source line, and the voice names the source. The chart’s whole source line runs word for word in the video’s description, in its transcript and on the chart’s page.

If Dustin takes another of AL-73's options, the second sentence becomes one of these:

> The voice reads the chart’s whole source line, which adds about 25 seconds, so the caption file carries it too.

> The chart’s whole source line runs word for word in the video’s description, in its transcript, on the chart’s page and in a note inside the caption file, which players leave off the screen.

**Facts:** the short line on screen is DL14-4's, "Source: U.S. Census Bureau, Current Population Survey, Table A-1, November 2020 and 2024. Self-reported voting; margins of error computed by Oath & Action." The voice names the source at 0:40 to 0:45.5, "The figures come from Table A-1 of the survey’s voting supplement, November 2020 and 2024." A39's description prints S04's whole line (`video_description` holds `S04["source"]`), and the transcript's "On screen" line at 0:08 prints it word for word. The chart's page is labeled Illustrative until relaunch (DR-365).

**Where it goes:** under version B's upright frame on board 2 (A3); if Dustin picks version B, under the upright frame in Rule 23.13's plate (`R['23.13']` in `phase4_ch23_build.py`), placed by the design director. If he picks B, Rule 23.13's rule sentence ("Set the chart’s whole source line under it for as long as the chart shows") and its "Source line" row need words for the upright frame too; I have not drafted them while the choice is open.

### The script sweep

`/tmp/claude-0/s/555877857922/scratchpad/c14c/editor/py/sweep.py` reads every quote block in this section (the words to place: 15 blocks, 379 words) and checks them. Results under "Tested".

## Board text read

The first draft, `work/boards/phase-4/board-2/20261204_Phase-4-Board-2.html` (268,799 bytes, written 16:43 UTC), read from 16:46 to 16:52 UTC (clock read 16:52:34 before writing this). Every word a reader meets went through `py/board_text.py` in my scratch: the visible text in order, every alt, aria-label and title, 1,277 entries and about 31,000 words. Script results: em dashes 0, en dashes 0, straight apostrophes or quotes 0, filler words 0, corporate verbs 0, exclamation marks 0, hedges 0 apart from "appears" used for a place. "studio" 141 hits: "The studio recommends" is board 1's form and stays; the hits where the subject is us are fixed below. By eye I read the panel, every item's facts, recommendation and reason, the reply line, the information section, every caption, the board's own alts and aria-labels, and Tested and Not tested. The export alts (from the manifest) I read for facts only; they are chapter 22 and 23's words, not the board's.

The fixes, in board order. "Today" quotes the board as built. Where one fault repeats, one row gives the rule for every instance.

| # | Where | Today | Fix |
|---|---|---|---|
| 1 | `<title>` | Phase 4 Board 2 | Phase 4 board 2 (as the h1 and the header write it) |
| 2 | A3, reason | "…and its whole line still reaches every viewer in the description, the transcript and the chart’s page; the creative director recommends B." | "…and its whole line sits in the description, the transcript and the chart’s page; the creative director recommends B." (The item's facts say a viewer who reads captions alone never meets it, so "reaches every viewer" says more than the record holds.) |
| 3 | A5, reason | "A promise the rules guarantee is safe to print; a schedule no one has set is not." | "The rules already guarantee one dated step in every issue, and no one has set how often an issue comes." (matched pair) |
| 4 | A7, facts | "Rule 22.8 sets the working email in Helvetica and Arial, the fonts every mail app has, so…" | "Rule 22.8 sets the working email in Helvetica, Arial or a sans-serif the reader’s system holds, so…" (the rule's own words; "every mail app has" claims more than the rule) |
| 5 | A7, reason | "The email reads the same in every app today, and Inter can be tried when the newsletter relaunches." | "Every mail app draws the email in a font the reader’s system holds today, and Inter can be tried when the newsletter relaunches." |
| 6 | A7's pictures, the paragraph; and the eight email captions | "…sets every word in Helvetica as Chromium draws it here…"; "…smallest word 13 px; set in Helvetica." | "…sets every word in Helvetica, which this machine’s font settings send to Liberation Sans, a font with Arial’s widths…"; captions: "…smallest word 13 px; Helvetica in the email’s code, drawn here in Liberation Sans." (`fc-match Helvetica` on this machine answers Liberation Sans, so the pictures show no Helvetica) |
| 7 | A8, reason | "A note a reader cannot read carries no information; a line under the frame prints at the text size." | "At 3 to 6 px a sighted reader cannot read the note; a line under the frame prints at the text size." (a screen reader still reads the note, so "no information" is untrue) |
| 8 | A9, facts | "A TikTok carousel or a Substack chart still for another chart still needs the engineer, since…" | "To make a TikTok carousel or a Substack still for another chart, a producer still needs the engineer, since…" (two "still"s, one a noun, read as one) |
| 9 | A9, reason | "…safer built with the kit’s other Phase 5 work than inside an approval board." | "…safer built with the kit’s other Phase 5 work than in this board’s apply pass." |
| 10 | Group B, intro | "chapter 16, 19 or 20, chapter 01 or 05’s rules, or the chart kit" | "chapters 16, 19, 20 or 21, chapter 01 or 05’s rules, or the chart kit" (B4 and B10 reach chapter 21) |
| 11 | B1, reason | "…and a dated step is one a viewer can still take; the voice line says why it follows a video about voting." | "…and Rule 02.24 asks a step with its date; the voice line says why the step follows a video about voting." (chapter 16's registration step can be taken too; the reason for the dated step is the rule) |
| 12 | B2, facts | "…sit inside the 192 px Google keeps clear at the right." | "…sit inside the right-hand 192 px that Google’s guide for Shorts ads keeps clear; the organic player was not measured." (register row AL14-1) |
| 13 | B4, facts | "A01’s alt ends “and the lockmark”, a studio word in an alt a platform posts." | "A01’s alt ends “and the lockmark”, a term from our guide in an alt a platform posts." |
| 14 | B4, reason | "One word, one source-line limit and one switch form then serve every chapter." | "The approved chapters then match chapters 22 and 23 on all four." (a three-part run of "one", and B4 has four fixes) |
| 15 | B6, recommendation | "Accept the move, and give 1.4.2 the editor’s sentence (W2)." | "Accept the move, and give 1.4.2 the editor’s sentence (W2), with Rule 16.13 added to the row’s rules." (B6's sketch caption says Rule 16.13 joins the row; the answer should name it) |
| 16 | B7, recommendation | "…and S19’s note (W5), for an evidence reading…" | "…and S19’s note (W5b), for an evidence reading…" (the known slip) |
| 17 | B8, facts | "…and counted as charts alone, the chapter holds three." | "…and counted as charts alone, the chapter holds three, one in three each." |
| 18 | B8, recommendation | "…and bring chapter 22 to four domains with S20’s finding in a welcome email (D4-573)…" | "…and keep S20’s finding in the welcome emails (D4-573), which brings chapter 22 to four domains…" (the finding is already in both welcome emails on the page of record; B8's pictures say so too) |
| 19 | B9, reason | "Each share follows from an approved chart’s drawing, which passed its own review at Gate 3 (G3-02)." | "The cards’ shares follow from approved charts’ drawings, reviewed at Gate 3 (G3-02), and the post page’s from Substack’s own layout." (the 85.9 to 88.3 percent are Substack's layout, not a chart) |
| 20 | B10, facts | "…black in the accessibility reader’s run and white in this board’s light one…" | "…black in the accessibility reader’s run and white in the run made for this board…" |
| 21 | Information, the handles | "…which Rule 20’s masthead and the cards’ links print…" | "…which chapter 20’s masthead and the cards’ links print…" (no rule is numbered 20) |
| 22 | Information, checklist, last row | "The 10 platform rows no page of the platform states, each now the studio’s choice" | "The 10 platform rows that no platform page states, each now our choice" |
| 23 | Every "Size check" (about 60 captions and the email paragraph) | "not found, so the studio chose, the studio’s choice"; "…, the studio’s choice"; "not found, so the studio chose, the platform’s figure" (email.gmail_clip); "(600 by None px, max…)"; "(None by None px…)"; "a studio proof with no platform row, passes" | Map the row's words once: status `not-found` reads "no platform page states it"; basis `studio-choice` reads "our choice"; so "(1080 by 1080 px; no platform page states it, our choice)" and "(1080 by 1350 px; from a search result, our choice)". Print no "None": email.body_width "(600 px wide at most; read on Mailchimp’s page, our choice)", email.gmail_clip "(102,000 bytes; no Google page states it, so the figure is Substack’s)". A file with no row: "Size check: a proof for the guide, with no platform row; passes." |
| 24 | The platform specifications | "…80 rows became 110 (C-233)… The file now holds 110 rows." | Cut "The file now holds 110 rows." (said already) |
| 25 | A1, intro | "…so a 1,080 px card shows 1,080 px wide on a desktop and fits the screen on a phone… run for this board (194 of 194 manifest entries pass, one of them under a named waiver (D4-916))." | "…so a 1,080 px card shows 1,080 px wide on a desktop, and a phone fits it to the screen… run for this board: 194 of 194 manifest entries pass, one of them under a named waiver (D4-916)." ("one pixel to one pixel" and "fits the screen" contradicted each other; nested brackets) |
| 26 | A1, the README's contents | "The recipe for each kind of application a producer makes, in work/build/app-kit/README.md:" | "The sections of work/build/app-kit/README.md, with a recipe for each kind of application a producer makes:" (the list holds sections that are not recipes) |
| 27 | A1, the caption files | "Four caption files, WebVTT and SRT for each cut. Size check: video.vertical_shared passes (1080 by 1920 px; …)." | "Four caption files, WebVTT and SRT for each cut; check-dimensions.py passes all four against their rows, video.landscape and video.vertical_shared." (a caption file has no pixel size) |
| 28 | A1, A43 intro, and A2's "Page 1, 1,080 by 1,350 px" | "…six pages of 1,080 by 1,350 px, each drawn here from the PDF at 72 dots an inch, one PDF point to one pixel." then "Page 1 of 6, 810 by 1,013 px." | "…six pages of 810 by 1,012.5 points, which LinkedIn’s row gives as 1,080 by 1,350 px; each is drawn here at 72 dots an inch, one point to one pixel, so 810 by 1,013 px, three quarters of that size." (`pdfinfo`: 810 x 1012.5 pts; the board states the page size two ways) |
| 29 | CD-S7 information, the host frame's caption | "…Newsprint 96.0 percent." | "…Newsprint 96.0 percent, most of it the placeholder that stands where the footage will go." (96.0 reads as a fault against Rule 05.1 with no word beside it) |
| 30 | The rescore's before and after, CD-M8 s-23-13 | "…where a grey box stood." | "…where a gray box stood." (the guide spells it gray) |
| 31 | The wordmark test, paragraph under the headers | "…unless the publication’s wordmark size is set larger." | "…unless you set the publication’s wordmark size larger." (W02) |
| 32 | B1's pictures, the cue paragraph | "Today’s six cues: “… / or at Regulations.gov.”. W1’s six cues, each one line of 34 characters or fewer, at 20 characters a second or fewer, as the kit’s caption rules ask; the editor checked all 35 cues with W1 in place, 0 faults:" | "Today’s six cues: “… / or at Regulations.gov.” W1’s six cues each set in one line of 34 characters or fewer and run at 20 characters a second or fewer; the editor’s script, which applies the renderer’s cue rules, found 0 faults in all 35 cues with W1 in place:" (double stop; the kit asks two lines at most, and the check was my script, not a kit run) |
| 33 | B1's pictures, the cue table's last heading | "A second" | "Characters a second" |
| 34 | B2's pictures, the DL14-NF1 sketch caption | "1,920 by 1,080 px. Drawn by the application kit in scratch, 1,920 by 1,080 px; 0 faults…" | "1,920 by 1,080 px. Drawn by the application kit in scratch; 0 faults…" |
| 35 | B2's pictures, the DD14-NF1 sketch's alt | "…a legend: 1The safe area: … 2TikTok’s buttons." | "…a legend: 1 The safe area: … 2 TikTok’s buttons." (a numeral run into its word) |
| 36 | B3, facts, against B3's corner alts | Facts: "it sits at y 24 to 57"; corner alts: "at y 24 to 59" (upright) and "L8 at y 24 to 59, its foot past… y 54" (landscape) | Use one measure. The exports' ink runs y 24 to 57 on both frames (measured by script on the PNGs, background difference over 60), the facts' figure; the 59 is the mark's box (96 px wide at the master's ratio, 34.6 px tall). Set the alts to "its ink at y 24 to 57", and give the sketch's "y 18 to 53" in the same measure. |
| 37 | B4's pictures, A01's source line | "A shorter line, with its alt, is written in the apply pass and read against the law’s own words." | "The editor writes a shorter line and its alt in the apply pass, read against the law’s own words." (W02) |
| 38 | B4, B6 and B10's picture captions | "TodayToday, crisp edges, true size."; "TodayToday."; "As drawnAs drawn, forced colors off."; "TodayForced colors on, today: the band is gone."; "TodayRule 23.13’s plate, forced colors on, today." | The label already says it: "Crisp edges, true size."; "Chapter 19’s 1.4.2 row."; "Forced colors off."; "Forced colors on: the band is gone."; "Rule 23.13’s plate, forced colors on." |
| 39 | B7's pictures, S17's note | "65 of the 274 laws became law in January 2025, so the years now say when the Congress sat." | "Of the 274 laws, 65 became law in January 2025, so the years now say when the Congress sat." (a sentence opening on a figure, and "laws became law") |
| 40 | B7's pictures, S95's heading | "S95’s card line and post words (W5)" | "S95’s card line and post words (W5 and W5b)" |
| 41 | B7's pictures, S95's last line | "A34 and A36 follow: A34’s alt quotes the card’s line, and A36’s story line grows from two lines to three, which the kit’s fit check decides." | "A34 and A36 take the new line once their copies change with it: A34’s alt quotes the card’s line through `_S95_SIGN`, and A36’s story cuts its line from the card in social.mjs, where it grows from two lines to three, which the kit’s fit check decides." ("follow" says it happens by itself, and A36's cut stops at "Table 7.") |
| 42 | Every "Studio sketch" note (11) | "Studio sketchStudio sketch: no file in the guide or the kit has changed." (the chip, then the sentence, read aloud twice) | Keep the brief's sentence and hide the chip from screen readers (`aria-hidden="true"` on that `.label`), so it is heard once. |
| 43 | Every figcaption label run into its words | "Ours, 4:51,080 by 1,350 px"; "Version AThe whole…"; "Before, chat 14’s file20261128_…"; "ProposedStudio sketch1,344 by 256 px" | A screen reader hears "4:51,080". Give each `.label` a visually hidden stop after it (`<span class="vh">. </span>`), so the words read "Ours, 4:5. 1,080 by 1,350 px". |
| 44 | Every scrolling box's aria-label and every "fitted to the column" alt (about 30) | "…title frame at 0, 1,920 by 1,080 px"; "…end frame at 1."; "…large type ov,"; "…its so,"; "The file …png., 1,456 by 1,309 px"; "The wordmark file, 3,180 by 288 px, 3,180 by 288 px (…)" | The label is cut from the alt at its first colon or at a length, which drops "0:00" to "0" and halves words. Build it from a short name instead: "The video’s title frame at 0:00, 1,920 by 1,080 px (file), at true size; scroll sideways to see all of it", and the fitted alt "The same file fitted to the column: the video’s title frame at 0:00." Print each size once, and no "png.,". |
| 45 | The before and after plates (14 alts) and A35's and A40's before files | "The plate s-22-3-correct as chat 14’s page drew it, before the fix pass."; "X-Post-Take-It-Down-Act-4-Of-4-1080x1080 as chat 14 exported it, before the fix pass." | These carry none of their words and print bare IDs (H11). Take each plate's alt from its page (`<id>--alt` on the page of record; the before page for befores), then the change in the h4's own sentence, as in "Rule 22.3’s correct plate before the fix pass: the label “Substack’s standard ground” prints over the imported email’s words." For the files: "A35’s fourth square before the fix pass: “Public Law 119-12.” breaks across two lines." and "A40’s photo 2 before the fix pass: its record line sits close under S20’s axis rules." |
| 46 | Three files whose manifest holds no alt | "The file 20261128_Substack-Post-Chart-S28-1456x1309.png."; "The file 20261124_Video-Frame-S04-Storyboard-0-08-1920x1080.png."; "The file 20261128_Substack-Welcome-Image-1360x630.png." | S28's still: S28's title and alt from `chart-kit/specs/s28.json` ("Civic and social organizations with paid staff ran 24,698 locations in 2023, 23 percent fewer than in 1998." then its alt). A21's storyboard frame: chapter 16's `frame_alts['1920-light-chart']` in `phase4_ch16_build.py`. The welcome image: "The welcome image, 1,360 by 630 px: our wordmark on a wide Charcoal band." (chapter 22's own description of it) |

**Not for the board builder; for the apply pass.** Two words in chapter 23's export alts, read on the board: A38's upright chart frame's alt says "a vertical frame" where every other alt and the chapter say "upright frame" (H02; the kit's composed alt in `renderers/video-frame.mjs`); and the same alt quotes the caption as "“Citizens 18 to 24 reported voting.”", with a period the caption on screen does not have.

**What passes and stays:** the panel's opening and counts, the reply line in DR-368's form, every recommendation's substance against brief section 2, the A3, A4, A6, B2, B3, B5 and B10 facts I checked against their register rows, the weight table against V39, W1 to W8 and W5b as placed, and the Tested and Not tested lists.

## Words for the CD's fixes

From `work/handoffs/phase-4/20261204_Chat-14c-CD-Board-Review.md`, at the coordinator's request (clock read 17:01:42 UTC). Items 1 to 3 written 17:01 to 17:03 UTC (clock read 17:03:32), swept by script: 4 quote blocks, 296 words, no dash, straight quote, filler, corporate verb, hedge or exclamation mark. Items 4 and 5 wait on the board builder's notes ("## Rule 01.9 counts" and "## L8 measures"), which were not there at 17:03 UTC.

### 1. CB-M2: A34's alt with W5b's card line

> Finding · Documented: counts the states report to the Bureau of Justice Statistics. State imprisonment rates at the end of 2023 ran from 96 sentenced prisoners per 100,000 residents in Massachusetts to 652 in Mississippi. A dot for each of the 50 states on a scale of sentenced prisoners per 100,000 marked 0, 200, 400 and 600, highest at the left: Mississippi 652 and Massachusetts 96 are labeled, and a dashed line marks All states together: 318. Open dots mark states where prisons and jails form one system, so the rate includes jail populations. Each dot is a state, highest at the left. Every state’s rate: Bureau of Justice Statistics, Prisoners in 2023, Table 7. States count prisoners in different ways. Chart: Oath & Action.

Today's alt (the manifest's, for both crops) with W5b's sentence after "Table 7."; nothing else moves. 734 characters, inside the 1,000 AL-45 allows (`check_limits()`).

**Where:** on the board, under the scratch card with W5b's line in B7's "S95’s card line and post words". In the apply pass, `_S95_SIGN` in `phase4_ch23_build.py` takes W5b's line, and `_A34_ALT` builds this alt from it; A34's `view_alts.feed` follows, since it ends with `_A34_ALT`.

### 2. CB-S3: A01's short source line, three lines or fewer

Today (`work/build/app-kit/specs/a01-instagram-portrait.json`, `source`), five lines: "Source: Freedom of Information Act, 5 U.S.C. 552(a)(6), United States Code, 2024 edition, federal agencies. Retrieved November 12, 2026. Times are the law’s limits; state records laws differ."

> Source: Freedom of Information Act, 5 U.S.C. 552(a)(6), United States Code, 2024 edition. Times are the law’s limits.

It keeps what Rule 23.2 asks of a short source line, in today's words: the publisher (United States Code), the record (the Freedom of Information Act, 5 U.S.C. 552(a)(6)), the period (2024 edition) and the qualification that bears on the card's figure, a federal limit ("Times are the law’s limits"). It leaves off "federal agencies", which the card already says ("for a federal agency"), the retrieval date and "state records laws differ", since the card names no state.

**Measured** with the chart kit's metrics at 36 px in the 824 px `social-post.mjs` gives `.sp-src` (1,080 less two 64 px margins, the 96 px sign-off and the 32 px gap), the method I used for S95: today's line sets in five lines, as the review found, which checks the method; the new line sets in three ("Source: Freedom of Information Act, 5 U.S.C." / "552(a)(6), United States Code, 2024 edition." / "Times are the law’s limits."). Keeping both qualifications runs to four lines; "state laws differ" in place of "state records laws differ" fits three but changes the law's words, so I left it. The builder's scratch draw of A01 decides the fit.

**A01's alt follows,** since today's says "retrieved November 12, 2026", which the card would no longer print. With B4's DF5 ending:

> A Newsprint card headed Explainer, Public records. Headline: The records law and your answer. The figure 20: working days for a federal agency to decide on your records request under the Freedom of Information Act. Unusual circumstances can add up to 10 more. A dark band at the foot gives the source, the Freedom of Information Act, 5 U.S.C. 552(a)(6), United States Code, 2024 edition, and says the times are the law’s limits. Signed at the lower right with the Oath & Action mark.

483 characters.

**So no part is lost,** A01's post words (`post_text`) could end with today's whole line, as chapter 23's posts carry their source (Rule 23.3); that keeps the retrieval date and "state records laws differ" in public. That is a suggestion for Dustin's answer on B4, not a fix the board needs.

**Where:** on B4's card, A01's line beside today's, with the builder's scratch draw; in the apply pass, `source` and `alt` in `a01-instagram-portrait.json`, then A01's run order.

### 3. CB-S6: one sentence for A3's card

> DR-350 described version B with the whole line in the captions file and the video’s description; the recommended B puts it in the description, the transcript and the chart’s page, with none in the captions file, and its short line on screen keeps four of H04’s six parts (the publisher, the table, the period and the qualification), the kind of short source line approved Rule 14.141 gives a card.

**Facts:** DR-350's words, "a shorter line on screen with the whole line in the captions file and the video's description"; version B's line, DL14-4's, "Source: U.S. Census Bureau, Current Population Survey, Table A-1, November 2020 and 2024. Self-reported voting; margins of error computed by Oath & Action.", holds H04's publisher, table, period and qualification and leaves out the geography and the retrieval date. Rule 14.141 gives a card "a short source line that says where every value is" and sets no count of parts, so I wrote "the kind of short source line" in place of the review's "as approved Rule 14.141’s short card line does", which would claim a count the rule does not state.

**Where:** A3's card, the last sentence of its facts, after "Choosing version B also changes Rule 23.13’s rule sentence and its “Source line” row."

### 4. CB-S5: B8, from the builder's "## Rule 01.9 counts" and the coordinator's new recommendation

Written from 17:07 UTC (clock read 17:07:35). The builder's table (17:05 UTC) and the atlas's domain titles (`work/extract/atlas-v7-data.json`); every chart in the three chapters names no state (the specs' `states` fields, read by script).

**(a) B8's facts, in place of today's "Counted as five separate examples, … the chapter holds three." sentence and the board's later line "Holding every unit to the limits has two plain consequences: …":**

> Counted by their charts, as the evidence reader counted, three chapters hold fewer than four examples. Approved chapter 16 holds one, S04, reported voting by age (D10, Taking part, trust and shared norms). Approved chapter 20 holds three: S66, how a federal agency makes a rule (D05, Checks on power and equal justice), S86, governments by type (D04, Congress, agencies and public services), and S10, the atlas’s claims by evidence grade, which spans all ten domains and so counts toward none. Chapter 22 holds two charts, S28 (D10) and S29 (D01), and four examples in four domains once a step counts with the post or email it ends, with S20 (D09) in its welcome emails. Under one in four, a unit of one, two or three examples fails however its subjects are chosen.

**(b) Rule 01.9's added sentence,** after W6's, so the rule's paragraph ends: "… or a month of newsletter issues. A step counts as an example, and when it falls in the same domain as the post or email it ends, the two count as one." and then:

> In a unit with fewer than four examples, take each from a different domain; from four examples on, the one-in-four limit holds.

The rule's specifications gain a row:

> Fewer than four examples | Each from a different domain

**One gap the same arithmetic leaves, for the board to name:** under one in five, a unit with fewer than five examples cannot name a state even once. No chapter is caught today, since chapters 16, 20 and 22 name no state, so the recommendation needs no state clause now. If Dustin wants the rule whole for later units, this sentence takes the place of the one above:

> In a unit with fewer than four examples, take each from a different domain, and in one with fewer than five, let no state supply more than one; past those counts, the two limits hold as written.

**(c) B8's recommendation:**

> Count a step as an example, and in a unit with fewer than four examples, take each from a different domain; from four examples on, the one-in-four limit holds. Rule 01.9 gains the editor’s two sentences (W6), and chapters 16, 20 and 22 pass as they stand, with no example added or swapped.

**B8's reason:**

> A unit of one to three examples cannot meet one in four by arithmetic, and taking each from a different domain keeps what the rule is for, no run of examples from one subject.

"bring chapter 22 to four domains with S20’s finding" is gone, since S20 is already in the welcome emails. The rule's own "why" reads "A run of examples from one subject or one state tells readers whose problems we care about."; the reason uses its first half.

### 5. CB-M1: B3's card, from the builder's "## L8 measures"

The builder's measures (17:05 UTC) and recommendation; approved Rule 12.3 read from `12-graphic-devices.json`; what identifies us on each upright frame read from the manifest's alts for A38's four upright frames and both chart versions (by script: "Oath & Action", "L8", the tagline, the name plate).

**B3's facts:**

> Rule 12.3 sets L8, our monogram, 24 px in from a video frame’s edges. On the upright frames of A21 and A38 its ink runs from y 24 to 57, inside the top 14 percent Meta’s ad guide asks to keep free of logos, where the apps draw their own top icons (the craft reader’s knowledge, not measured); on the landscape frames its foot crosses the safe area’s top edge by 3 px, at y 57 against 54. Drawn by the kit inside the shared safe area’s top right, from y 288, L8 sits on S04’s “80%” in version A and in A21’s chart frame, stands 47 px past S04’s top row in version B like one more label, and floats about 370 px above the question on the title frame. Moving S04 down to clear it pushes the source line into the caption zone on all three chart frames, unless the chart draws smaller. With L8 off the upright frames, a video file saved and posted elsewhere carries no mark of ours on its upright cut: our name shows only in the chart frames’ source line, “margins of error computed by Oath & Action”, the end frame carries the tagline, the host frame Dustin’s name plate, and the title frame nothing of ours but the question.

**B3's recommendation**, the craft reader's second option for upright frames:

> On upright frames, leave L8 off and let each app sign the video with our avatar, B on the Charcoal tile, and our handle (the apps’ own layout, not measured); on landscape frames, keep L8 24 px from the side and wholly above y 54. Rule 12.3’s video sentence would then read: “In a landscape video, set it 24 px in from the frame’s side and wholly above the graphics-safe area, from y 18 on a 1,920 by 1,080 px frame, and leave it off an upright video, which the app signs with our avatar and handle.”

**B3's reason:**

> No place inside the shared safe area holds L8 on every upright frame without sitting on S04 or shrinking it, and each app already shows our avatar and handle beside an upright video; on landscape frames L8 moves up 6 px and keeps its corner.

**Where, if Dustin approves:** Rule 12.3's second sentence ("In a video, set it 24 px in from the frame’s edges.") in `work/build/scripts/phase-2/stage_b_identity_ch12.py` takes the quoted sentence, and its "In a video" row reads:

> Landscape: 24 px in from the side, from y 18 at 1,920 by 1,080 px, wholly above the graphics-safe area; upright: none, the app’s avatar and handle sign it

Approved chapter 16 follows, and the board should say so on B3: Rule 16.10 says "L8, the monogram, signs a top corner (Rule 12.3)" and its "Signature" row "L8, the monogram, 24 px in from the frame’s top and side edges (Rule 12.3)"; both take "a landscape frame’s top corner". A21's upright frame and A38's upright frames drop L8, and every alt that names "the L8 monogram at its top right" on an upright frame changes with them (chapter 23's generator and `renderers/video-frame.mjs`).

**Numbers checked against the builder's notes:** L8's box at the shared zone, x 792 to 888 and y 288 to 322.6; "80%" ink x 807 to 856, y 303 to 320; version B's top row ends at x 745, 47 px short of 792; the question's foot at y 912, with L8 about 370 px above the question, as the builder measured it; the source lines end at y 1,148 (A) and 1,157 (B) against the caption zone's 1,128; landscape L8's ink from y 18 to 52.6, 6 px higher than today's y 24.

## Facts the board should know

1. W5: the evidence reader's whole qualification sets S95's card line in four lines, past Rule 23.2's three, and fails the chart kit's check on the square crop. The first half alone fits (three lines, kit PASS), and the card already prints the second half as its key.
2. W5: A36's story does not take a change to the card's line by itself (`social.mjs` stops at "Table 7."), and A34's alt quotes a typed copy (`_S95_SIGN`). Massachusetts, the card's low end, has its own reporting difference in S95's table.
3. W1: FU1 found the survey's notice names no voting question, so the line ties the step to the video through the Bureau and the act of being asked. W1 plays over the 0:50 host frame, not the end frame.
4. W6: chapter 23's count left its step out; under W6 it joins, and chapter 23 still passes. Holding every unit to the limits means a unit needs four examples, and five before it names a state.
5. W8: choosing version B also changes Rule 23.13's rule sentence and its "Source line" row.
6. W2: Rule 16.13 names 1.4.2, but chapter 19's 1.4.2 row lists only Rule 17.3.

## Routine calls

- D4-xxx | W1 ties the step to the video through the agency and the act of being asked, not through the survey's subject | FU1: the American Community Survey's notice names no voting question; a tie by subject would need a sourced fact first
- D4-xxx | W1 says "on another," and leaves "survey" understood | "of the questions on another survey," runs 35 characters, past the one line of 34 every A38 cue keeps (AL-57)
- D4-xxx | W5's card line takes "Sentences of more than one year." alone, recommended over the evidence reader's whole qualification, pending its sign-off | The whole qualification sets in four lines (Rule 23.2 asks three) and fails the kit's square crop; the card's key already prints the jail half
- D4-xxx | W5's post words take the qualification as a full sentence | Post words are prose, and chapter 02's scope line asks a full sentence of every line that is not a heading, label, caption or chart key
- D4-xxx | W8 says "upright frame" | Chapter 23's term (H02 keeps one term)
- D4-xxx | W2 keeps the 1.4.2 row's status and chapter 19's counts | "No page of ours plays sound by itself" keeps "Not used today" true
- D4-xxx | W6 counts by domain only | The record states the method for domains (SB-1, D4-926); a step that names a state is Dustin's to settle if it ever arises

## Done

- W1 to W8 written above, each with where it goes, its read and its facts; W1's counts, W4's and W5's kit checks and the script sweep run.

## Requests

- **Main session:** W5's card line changes the evidence reader's words in form. With no evidence reader in this chat, the call is yours: take the short form to the board as the recommendation with the reason above, or show both. The post sentence keeps both halves whole.
- **Main session, for the board builder:** B1's sketch shows W1's first cue on A38's 0:50 host frame (brief section 4, item 2, says the end frame).

## Not fixed

| Code | Where | What is wrong | Suggested fix | Why not made |
|---|---|---|---|---|
| ED14c-1 | `chart-kit/specs/s95.json`, `labels.card_source` | The evidence reader's whole qualification sets the card's source line in four lines and fails the kit's check on the square crop | The card's line takes "Sentences of more than one year." (W5); the key carries the jail half | The chart kit is approved; B7 waits for Dustin and the evidence reader's sign-off |
| ED14c-2 | `renderers/social.mjs` `app_a36()`; `phase4_ch23_build.py` `_S95_SIGN` and A36's `view_alts.story` | A36's story and A34's alt do not take a change to S95's card line by themselves | Change the regex and both typed copies with W5, then run A34, A36 and chapter 23's generator | No file changes in this chat (DR-367) |
| ED14c-3 | S95's table, Massachusetts, footnote "d,f" | The card names Massachusetts at 96; its own reporting difference reaches neither the card nor the qualification | The evidence reader rules whether it is the one qualification that matters for the card | Not mine to settle; a figure's framing is the evidence reader's |
| ED14c-4 | `phase4_ch23_build.py`, `R['23.13']` | If version B is chosen, the rule sentence and the "Source line" row still ask the whole line under the chart | Words for the upright frame in the apply pass | DR-350 is open |
| ED14c-5 | `stage_c_ch19_build.py`, `MAP['1.4.2']` | The row lists Rule 17.3 only, though Rule 16.13 names 1.4.2 | `['16.13', '17.3']` with W2 | Approved chapter; Dustin's word with B6 |

## Tested

- W1: the 35 cues with W1 in place, by `py/w1_cues.py` in my scratch, which applies the cue rules of `dd4_files()` in `renderers/video-frame.mjs` (1 to 7 s, 20 characters a second or fewer, two lines at most of 42 and 34 characters, no overlap) to the cue list `phase4_ch23_build.py --page-words A38` printed (run under the lock before 16:21 UTC; `git status` showed nothing of mine after it): 0 faults today, 0 with W1; every W1 cue one line of 34 or fewer; counts as in the table.
- W4: `oa-chart.mjs check` on a scratch copy of `s17.json` with the new title (its sweep included): PASS, 0 faults; the repository's S17: PASS, 0 faults.
- W5: `oa-chart.mjs check --no-sweep` on scratch copies of `s95.json`: today PASS 0 faults; the whole qualification FAIL, 6 faults (axis numbers overlap on the square crop, both grounds); the short form PASS, 0 faults. The card line's lines measured with the kit's `K.wrap` and `K.measure` (`js/card_wrap.cjs`, `js/card_try.cjs`): 2 today, 4 with the whole qualification and with two shorter wordings, 3 with the short form.
- W5: the card's key seen on `20261128_Instagram-Post-Imprisonment-Rates-S95-1080x1350.png` (viewed at half size) and read in its manifest alt; the footnotes of Massachusetts, Mississippi and the six combined systems read from `bjs-imprisonment-rate-by-state.csv`.
- W5b (16:27 to 16:28 UTC): the card's line measured with the kit's `K.wrap` for six wordings (three lines for five of them, four for one); `oa-chart.mjs check` with its width sweep on scratch copies of `s95.json` with "States count prisoners in different ways." and with "States differ in who they count.", each with the new post words: PASS, 0 faults, 4 drawings each (both crops on Newsprint and Charcoal). The post's facts asserted by script against `s95.json` (the measure line's phrase, footnote "d,f"'s words, the key) and `s19.json` (note 2, word for word) before the copies were written; post length 267 to 635. The story's line measured with the chart kit's metrics at 36 px in 822 px: two lines today, three with the sentence.
- The sweep again with W5b in place (16:28 UTC): 17 quote blocks, 460 words; em dashes, en dashes, straight apostrophes, straight double quotes, filler, corporate verbs, exclamation marks and hedges all 0; W5b's new hits by eye: "sentences", "authority" and "populations" are the source's own nouns, and the one list is the six states S19's note names.
- The board's text (16:46 to 16:52 UTC): `py/board_text.py` extracted every word a reader meets (1,277 entries, about 31,000 words) from the board file, read-only; scripts counted dashes, straight quotes, filler, corporate verbs, hedges and "studio" (results in that section); `fc-match Helvetica` and `fc-match Arial` both answer Liberation Sans; `pdfinfo` gives A43's pages as 810 x 1012.5 pts; L8's ink rows measured on the two exported frames (y 24 or 25 to 57); the manifest read for three files with no alt; chapter 20's files table on the page of record holds "1200x630" only; S20's finding found in chapter 22's welcome words. The quoted fix words checked by script: no straight apostrophe or dash.
- W8: the chapter's term counted in `phase4_ch23_build.py` (nine "upright frame", no "tall frame"); the description's whole line read in the generator; DL14-4's short line read in `PAGES['A38']['source_short']`.
- W3: both specimens' notes, labels and legends read from the page of record (`c14c/main/guide.html`) by script.
- The sweep (`py/sweep.py`), on the 15 quote blocks above (379 words), 16:24 UTC: em dashes 0, en dashes 0, straight apostrophes 0, straight double quotes 0, filler intensifiers 0 (genuinely, really, truly, actually, simply, just and eleven more), corporate verbs 0 (leverage, underscore, reflect and sixteen more), exclamation marks 0, hedges 0 (perhaps, might, could, may, can and eleven more).
- Read by eye from the sweep's lists: 1 negative, W2's "No page of ours", the map's own pattern for its "Not used today" rows; 12 nominalization hits, all concrete nouns or names (questions, Community, Regulations.gov, publications, sentences, populations, description, caption), none hiding a verb; 5 three-item hits, of which two are real lists of places (W8: three places, and four with the note), as many as the facts hold (W12), and three are false hits.
- By eye, every block, for antithesis, corrective negation, contrasting pairs, triplets, setup and payoff, slogan endings, hedges and nominalizations: none found. The whole notes file: 0 em dashes, 0 en dashes, and none of the listed filler or corporate words in my prose.

## Not tested

- I did not run the application kit's A38 build, which opens a browser; W1's cue checks are the renderer's rules applied by my own script.
- I did not draw S95's card with the short form or look at it; the kit's check passed it, and the story's fit is not measured.
- I did not run chapter 01, 05, 14, 16, 19 or 23's generators with any of these words in place, so no guide check has read them.
- How the words sound aloud, and W1's pace in a real voice.
- That TikTok, Reels and Shorts play a video with sound in their feeds by themselves (W2's note), from my knowledge of the apps.
