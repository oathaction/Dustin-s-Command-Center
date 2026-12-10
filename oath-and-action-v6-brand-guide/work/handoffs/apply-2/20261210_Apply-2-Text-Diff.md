# Apply 2: the text diff, the starting page against the closing page

Oath & Action Brand Guide, Edition 06. December 10, 2026. Written by the clerk at the close of Apply 2 for the main session and for Dustin. It answers one question: did any word a reader sees or hears move that no finding, decision or routine call names?

**The two builds.** Old: `/tmp/claude-0/s/869966954917/scratchpad/build0/guide.html`, the strict build of commit f2c641cf at this chat’s opening, 15,419,787 bytes. New: `/tmp/claude-0/s/869966954917/scratchpad/wt-build/guide.html`, the strict build of a clean copy of commit 579c5690, the closing commit of the build, 15,595,414 bytes (21:44 UTC). Apply 2 added 175,627 bytes over its start, and the pass stands 195,261 over its base of 15,400,153 (D5-546). The main session’s message says a clean checkout builds the same page as the working folder but for the minute in the build time.

**Run twice.** The clerk first mapped the diff against commit 732ce643 (20:28 UTC). The creative director’s fixes and the quick check’s mends followed, and the main session ran the tool again against the clean build of commit 579c5690. The same 129 units changed; eight of them changed again (`code-c-18-report-reader`, `code-c-24-report-reader`, `colophon`, `fig-s-20-8-correct`, `fig-s-20-9-correct`, `fig-s-20-files`, `fig-s-21-opener`, `rule-23-7`), and I read their runs again, old against new, and wrote their rows anew. No other unit’s words moved between the two runs.

**The command.** The main session ran `python3 -I work/build/scripts/apply/apply_text_diff.py <old> <new> --json work/handoffs/apply-2/20261210_Apply-2-Text-Diff.json`. I ran it again on the same two files into my scratch (`a2/CK/td2_wt-build.json`), and a script found its `changed` list, its counts, its patterns, its added ids and its changed scripts equal to the saved file’s. The tool is Engineer S’s from Apply 1 (D5-139). It cuts the page into units by id and reads text, alts, labels and titles, the strings of JSON data and one hash for a unit’s other scripts.

**How to read the tables.** "Runs" is the tool’s count of runs of words that moved in a unit; a frame that repeats at four widths and two themes repeats each run. "What moved" is my short account of the runs, with words quoted where they carry the change. "The named change" gives the decision (B01 and the like, approved in DR-466 unless another number is named), the finding (FE codes; package A was approved in DR-465), Dustin’s answers (DR numbers), the routine call in the decision log (D5 numbers) and the owners’ rows (W, A, S, M and D are the editor’s rows for Engineer W, Engineer A, Engineer S, Engineer M and the data visualization lead; R is a ruling of the accessibility lead; F and T are the research lead’s facts and corrections; L is a ruling of the design director). A code such as A2-EW-1 is a row of the register’s Apply 2 section.

## The counts

| What | Count |
|---|---|
| Units compared | 1,609 (1,609 in the old page, 1,610 in the new) |
| Units with words that moved | 129: 128 of the chapters’ units and the colophon |
| Runs of words that moved, by the tool’s count | 1,721 |
| Patterns, each a change met more than once | 214, covering 1,017 runs; 120 of them reach two units or more |
| Ids added | 1, `fig-s-20-about` |
| Ids removed | 0 |
| Units in another order | 0 |
| Units with a changed inline script | 2, `code-c-18-report-reader` and `code-c-24-report-reader` |
| Units with a change of white space alone | 0 |
| **Units mapped to a named change** | **129 of 129** |
| **Units not mapped** | **0** |

The brief counted 128 units. The JSON’s `changed` list holds 129: the 128 units of the chapters and the colophon, whose build time and count of specimens every build prints. All 129 are in the table below.

## Ids added, and scripts

- **Added: `fig-s-20-about`.** The About page’s plate in chapter 20: its label, caption, alt and two frames. B03 (DR-466) with DR-479, built behind its switch and kept by DR-483; Engineer W’s B03 commits (D5-443 to D5-451), the editor’s set 4 and set 6 (B1 to B22, W79 to W83), the design director’s Spec 5 and L9. The page names no funder and no person but the editor’s slot, which the research lead checked word for word on the built export (its third turn).
- **Changed script: `code-c-18-report-reader` and `code-c-24-report-reader`.** The two copies of the report reader’s code, live and as code to copy. B38 (DR-466, DR-482), FE6-30, FE6-31, FE6-32, FE8-21, in commits of its own. The tool gives one hash for a unit’s scripts, so the words of the scripts are named here and their lines are in the table below, where the code to copy prints them as text.

## The patterns met in three units or more

Each pattern below is one change the tool met in three or more units. Every run of every pattern is also inside a unit of the table that follows, where its unit’s row names it.

| # | Runs in units | Kind | Left | Arrived | The named change |
|---|---|---|---|---|---|
| 1 | 39 in 13 | label | (nothing) | “Oath & Action” | B05 (DR-466): the wordmark’s alt on every card, slide, photo and page that now carries it (the accessibility lead’s R24, D5-324); on the channel page, B06’s thumbnail (FE9-05) |
| 2 | 40 in 10 | text | (nothing) | “How we work Who funds us Corrections Our positions” | B03 (DR-479): the footer’s four new links |
| 3 | 19 in 10 | text | “Theme Light Dark Match my device” | (nothing) | B02 with DR-480: the switch leaves the masthead |
| 4 | 20 in 9 | text | (nothing) | “Site map Theme Light Dark Match my device” | B03 and AL1-1: the Site map link; B02 with DR-480: the footer’s Theme group |
| 5 | 19 in 9 | text | (nothing) | “Site map” | B03 and AL1-1: the Site map link under Help |
| 6 | 37 in 8 | label | “Site map” | “Footer” | AL1-1: the footer’s navigation named “Footer” (R2, D5-314) |
| 7 | 8 in 6 | text | (nothing) | “310,023” | FE3-19 (package A): the working email’s headline (S50) |
| 8 | 8 in 6 | text | “as” | “than” | FE3-19, as above |
| 9 | 8 in 6 | text | “than a quarter as many” | (nothing) | FE3-19, as above |
| 10 | 9 in 5 | text | (nothing) | “A country that answers to its people.” | B04 (DR-466): the bio gives the promise, then the tagline |
| 11 | 8 in 4 | text | “A country that answers to its people.” | (nothing) | B04, as above |
| 12 | 9 in 4 | text | (nothing) | “our wordmark,” | B05 (DR-466): the alts and rows name the wordmark |
| 13 | 5 in 4 | text | “74.7” | (nothing) | B32 (DR-466): a frame draws the chart as it stands at its own time (D5-302) |
| 14 | 5 in 4 | text | “Down 2.4 points 60.2” | (nothing) | B32, as above |
| 15 | 5 in 4 | text | “No clear change (+0.2)” | (nothing) | B32, as above |
| 16 | 5 in 4 | text | “Too close to call (−1.0) 70.0” | (nothing) | B32, as above |
| 17 | 5 in 4 | text | “Editor” | “Editor, Oath & Action” | B06 (DR-466), FE12-10: the host’s plate |
| 18 | 10 in 3 | text | (nothing) | “How a rule or a decision works” | B01 (DR-466): the pillar lines (D5-359) |
| 19 | 10 in 3 | text | (nothing) | “Where a decision stands” | B01, as above |
| 20 | 5 in 3 | text | “96sentenced prisoners per 100,000residents” | “96 sentenced prisonersper 100,000 residents” | B23 (DR-466), FE9-09: the story’s line over its two figures, its words broken anew |
| 21 | 5 in 3 | text | “Massachusetts to 652in” | “Massachusettsto 652 in” | B23, FE9-09, as above |
| 22 | 5 in 3 | text | “theend of 2023” | “the end of2023” | B23, FE9-09, as above |
| 23 | 4 in 3 | text | (nothing) | “1 of 6” | FE9-12 (package A): “1 of 6” as the other series say it |
| 24 | 4 in 3 | text | “Slide 1 of 6” | (nothing) | FE9-12, as above |
| 25 | 6 in 3 | text | (nothing) | “We explain how a decision is made and give you a practical way to take part. You can take ” | B01 (DR-466): the reader promise and the step line under it |
| 26 | 4 in 3 | text | “Steps” | “S. 146, titled the TAKE IT DOWN Act, became law on May 19, 2025. The Senate took it from c” | FE12-05 (package A) with DR-477 row 7: slide 1 names its bill (D5-381; “on this bill”, D5-279) |

## Every changed unit

All 129 units, in page order, one row each.

| Unit | Runs | What moved | The named change |
|---|---|---|---|
| `fig-s-01-10-correct` | 1 | “The Stop Insider Trading Act” to “H.R. 7008” | DR-477 row 1: the bill by its number in Rule 01.10’s plate (the editor; its first measured row) |
| `fig-s-01-10-failure` | 1 | the same words in the failure plate | DR-477 row 1, as above |
| `rule-01-22` | 2 | a new sentence and a new “How” row: who may take part, what to bring or write, where to send it, what happens next | B09 (DR-466), FE3-04: Rule 01.22 in the editor’s repaired form (D5-360) |
| `fig-s-02-lines` | 5 | the table of places: “every page’s footer”, “a profile’s cover and bio”, “the About page, the letterhead’s foot”, “in a profile’s bio and on a report’s back cover” | B04 (DR-466), FE1-19: Rule 02.23’s table of places matched to where each line is drawn once B01, B03 and B04 land (D5-362) |
| `rule-02-24` | 1 | the exception “When a record is finished and holds no date ahead, the step names the place to read it.” | B08 (DR-466): Rule 02.24’s one exception for a step with no date (D5-363) |
| `fig-s-02-25-correct` | 1 | “the Stop Insider Trading Act,” leaves the plate | DR-477 row 2: Rule 02.25’s plate names the bill by number alone (D5-361; the main session’s answer of 16:44 UTC) |
| `rule-08-2` | 2 | the sign-off sentence: the wordmark to the lockmark’s left, and what a chart’s card prints in its place | B05 (DR-466, DR-372 named): Rule 08.2’s sign-off, with the main session’s ruling on the chart card (D5-295, D5-365) |
| `rule-12-3` | 6 | the upright end frame signs off with the wordmark inside the safe area; a landscape end frame keeps L8 alone | B06 (DR-466), FE7-04, DR-382 named: Rule 12.3’s upright clause (D5-294, D5-364) |
| `fig-s-14-s10` | 4 | the title: “The atlas grades about … of the … its … as documented.” | B19 (DR-466) under DR-481, FE11-13: S10’s title in one form, the editor’s repair P-3 (the data visualization lead) |
| `fig-s-14-s76` | 1 | a new first note: “The chart counts money given to candidates’ own committees. Spending by outside groups is a separate record …” | B19 (DR-466) under DR-481, FE11-15: S76’s note (the editor’s D3; D5-515) |
| `fig-s-14-s39` | 3 | “as” before “documented”, three times (title and alt) | B19 (DR-466) under DR-481: S39’s title in one form and its alt’s twin (D5-516, D5-518) |
| `photography` | 1 | a new source line for the BBC’s Subtitle Guidelines in the chapter’s sources | B32 (DR-466), FE7-02 with fact F5: the pace row’s published source (D5-281) |
| `rule-16-10` | 8 | rows Frame rate, Music, Opening and Level; the name plate reads “Editor, Oath & Action” and is “on with his first shot and off with it” | B32 (DR-466), FE7-09 and FE7-10 (D5-280, D5-283, D5-385, D5-386); B06 (DR-466), FE12-10: the host’s plate |
| `fig-s-16-10-correct` | 26 | the storyboard’s cells: the 0:08 cell with one row built and the question over the chart, the trimmed script’s words (“too close to call”, “is taking comments on another survey”), the step from 0:56, the name plate, and the alt that follows | B32 (DR-466): FE7-11’s storyboard in the kit’s scheme, FE7-01’s build (D5-289, D5-302, D5-394), FE7-06’s question over the chart, FE4-04’s order and the trimmed script (D5-387, the research lead’s T1), Rule 16.10’s caption with two times (D5-412); B06, FE12-10: the plate “Editor, Oath & Action” |
| `fig-s-16-10-failure` | 2 | “Editor” to “Editor, Oath & Action” | B06 (DR-466), FE12-10: the host’s plate in the failure storyboard too (D5-483) |
| `rule-16-11` | 12 | rows Lines, Pace and Type: 42 characters a line on the wide cut (Netflix), 26 on the upright one (the kit’s own measure), 0.3 seconds a word, captions at 47 px on a 54 px line, 17 px on a phone | B32 (DR-466), FE7-07, FE7-02, FE10-08, FE10-09 with fact F5 (D5-281, D5-282, D5-292) |
| `fig-s-16-11-correct` | 21 | the upright frame is a still at 0:11 with one row built, a short source line and the cue “down 3.7 points from 2020.”; the sample file’s cue times; the alt follows | B32 (DR-466): the upright chart frame in the design director’s form (D5-291), 26-character cues (D5-292), the frame at its own time (D5-302, D5-495, D5-496) |
| `fig-s-16-11-failure` | 11 | the same frame and words in the failure plate | B32 (DR-466), as above (D5-291, D5-302, D5-495) |
| `fig-s-16-12-correct` | 4 | the trimmed script’s words in Rule 16.12’s plate: “all four rows built. Those 45 to 64 fell 1.0 point, too close to call.”, “The figures are the Bureau’s Table A-1, November 2020 and 2024.” | B32 (DR-466), FE4-04: the script trimmed by about 25 words (D5-387; the research lead’s T1 and T3) |
| `rule-16-13` | 4 | the Poster row and its tokens: Newsprint with a Charcoal band at its foot and a 1 px edge on every surface | B32 (DR-466), FE7-11: Rule 16.13’s poster in the kit’s scheme (D5-484; the editor’s M45) |
| `fig-s-16-13-correct` | 2 | “Charcoal” to “Newsprint”, and “a Charcoal band at its foot,” | B32 (DR-466), FE7-11, as above (D5-484) |
| `photography-specs` | 4 | the chapter’s list of the rules that use each token: Rule 16.13 moves between tokens | The build writes this list from the rules’ token chips; Rule 16.13’s tokens changed with its poster (B32, FE7-11, D5-484) |
| `motion-and-states` | 1 | the introduction’s new sentence: “A video uses the same behaviors as a screen, slide, draw and land, counted in frames (Rule 16.10).” | B32 (DR-466), FE7-09: chapter 17’s sentence (Engineer M; the editor’s M1) |
| `rule-17-2` | 1 | a new row “In a video”: each duration in whole frames at 30 frames a second | B32 (DR-466), FE7-09: Rule 17.2’s row |
| `rule-17-6` | 13 | the lever lands first at bottom right, its links draw out from it from 240 ms, the nodes at 360 ms; the hinge in a video plays once on the upright end frame | B31 (DR-466), FE7-03: the lever in the new order and the hinge in today’s; B06, FE7-04: the hinge in video (D5-294) |
| `fig-s-17-lever-correct` | 62 | the player’s description, stills and data: the red lever alone first, then the links, then the nodes; the middle still at 360 ms | B31 (DR-466), FE7-03: the lever’s player, stills and step list (D5-349, D5-481, D5-482) |
| `rule-18-4` | 1 | “masthead” to “footer” | B02 (DR-466, DR-480): Rule 18.4’s place for the switch (the editor’s W1 to W4; D5-358) |
| `fig-s-18-04-anatomy` | 4 | the key’s “Its place”: “in the footer as a group of its own”, “at the top of the phone menu”, in the key and the plate’s description | B02 (DR-466, DR-480): Rule 18.4’s anatomy row (the editor’s W5; D5-297, D5-358) |
| `fig-s-18-14-anatomy` | 1 | one figure, “95” to “105” | No finding: the plate stood stale at this chat’s start, and Engineer A’s run of the anatomy generator wrote it current (D5-461; Engineer A’s measured row “a stale download line”). Listed again below |
| `rule-18-15` | 2 | the label may stand to the field’s left where the search stands in one row of a masthead | DR-476: Rule 18.15’s clause and reason (A1-ED-21; Engineer W’s first measured row) |
| `rule-18-21` | 10 | the select “Go to page”, what a choice does, and a new “Thumbnails” row | B38 (DR-466, DR-482), FE6-30: Rule 18.21’s rows A51, A52, A54 to A56 and A58 (D5-401, D5-463; the accessibility lead’s R19) |
| `fig-s-18-21-anatomy` | 1 | “Go to page select with its label, the” | B38 (DR-466, DR-482), FE6-30: the anatomy plate names the select |
| `code-c-18-report-reader` | 9 | the code to copy gains the select’s markup, style and script, and its comment; the chevron’s rule states `box-sizing: border-box` | B38 (DR-466, DR-482), FE6-30: Rule 18.21’s reader takes the select (D5-463, D5-464); the quick check’s codeMatch mend (D5-542, A2-EA-7) |
| `fig-s-18-22-anatomy` | 1 | the stepper’s step 1 ends “lobbyists.” | B12 (DR-466), FE13-16 part c: the stepper’s step 1 and its one start line, passed to Apply 2 by DR-470 (Engineer A) |
| `code-c-18-loop-stepper` | 4 | the same words, and the step’s hold from 10,000 to 6,750 ms | B12 (DR-466), FE13-16 part c, as above; the hold follows the shorter step (Engineer A’s Tested, “The stepper’s holds”) |
| `rule-18-24` | 7 | two targets: 44 px where the chip stands alone, the chip’s own 24 px inside a sentence; the token `--oa-size-target-touch` | FE10-13 (package A, DR-470): the ID chip’s target, in the accessibility lead’s R18 form (D5-321, D5-397, D5-452) |
| `fig-s-18-24-anatomy` | 5 | the key’s Target row and its alt in the same words | FE10-13, as above (the editor’s W74, D5-407; the bracket at 44 px, D5-357) |
| `code-c-18-id-chip` | 6 | `translate="no"` on each chip’s code; `position: relative;`; a comment on the 44 px target | FE10-20 (package A): the chip’s code is not translated; FE10-13: the target (D5-398, D5-452) |
| `components-specs` | 1 | the chapter’s list of the rules that use a token gains Rule 18.24 | The build writes this list from the rules’ token chips; Rule 18.24 now names `--oa-size-target-touch` (FE10-13) |
| `web` | 4 | the introduction: “the About page”, the tracker named “H.R. 7008” alone, and a source line for the tracker’s notes | DR-477 row 5 (the editor’s W39); B03 (DR-479); FE11-08 part c with fact F4 (D5-286) |
| `fig-s-20-opener` | 27 | the home page’s frames and alt: the reader promise, the pillar lines, the step line, the switch out of the bar, the Track card’s name, deck, status line and disclosure “The six steps in words”, the cards’ short source lines, “bill?” | B01 (DR-466; D5-333, D5-359); B02 with DR-480 (FE3-07, FE6-10, FE6-15; D5-315, D5-335, D5-336); B18 under DR-470 with FE1-13 and FE12-15 (D5-375); FE12-14 (D5-278); FE4-19 (package A); FE12-17’s alt for A06 |
| `rule-20-1` | 9 | the switch “in the footer, as a fifth group named Theme”, behind Menu at its top on a phone | B02 with DR-480, FE6-08: Rule 20.1’s sentence (the editor’s W6 to W12) |
| `fig-s-20-1-correct` | 5 | the masthead’s caption and frame lose the switch: “one row.” | B02 with DR-480: the bar on one row |
| `rule-20-2` | 1 | “phone, where the bar has no room for it.” to “phone.” | B02 with DR-480: Rule 20.2 follows the switch |
| `rule-20-3` | 8 | the footer’s rows: the first list’s About page, the Site map link, a fifth group Theme, the navigation named “Footer” | B03 (DR-479), AL1-1, B02 with DR-480: Rule 20.3’s footer list and About row (D5-419) |
| `fig-s-20-3-correct` | 21 | the footer frame: the four new links, Site map, the Theme group, “Footer”, and the alt | B03 (DR-466, DR-479, DR-482): the footer’s four new links (How we work, Who funds us, Corrections, Our positions) and the Site map link under Help, with the footer’s navigation renamed “Footer” (AL1-1; the accessibility lead’s R2, D5-314; the editor’s W40, D5-405); B02 with DR-480: the theme switch leaves the masthead for the footer’s fifth group, Theme (FE6-08; the accessibility lead’s R1, D5-312, D5-313; Engineer W, D5-421) |
| `fig-s-20-3-failure` | 5 | the failure plate’s words follow the new footer: “Help, which holds Contact us”, “Site map;”, the four links | B03 (DR-466, DR-479, DR-482): the footer’s four new links (How we work, Who funds us, Corrections, Our positions) and the Site map link under Help, with the footer’s navigation renamed “Footer” (AL1-1; the accessibility lead’s R2, D5-314; the editor’s W40, D5-405) |
| `rule-20-5` | 1 | “masthead” to “footer” | B02 with DR-480: Rule 20.5 names the switch’s new place |
| `fig-s-20-5-correct` | 11 | the home page’s first screens: the reader promise, the step line, the pillar lines, the Track card’s name; the alt | B01 (DR-466); B18 under DR-470 (the tracker named H.R. 7008 with its sponsors’ title in the deck); FE12-17’s alt for A06 |
| `rule-20-6` | 7 | rows Reader promise and Step line, the pillar word as a link with a line, the short source line, the disclosure “The six steps in words” | B01 and B02 (DR-466), FE3-07, FE6-10, FE6-15: Rule 20.6’s rows (D5-359) |
| `fig-s-20-6-correct` | 189 | the home page’s frames at every width: as in the opener, with S10’s new title in the chart, the footer’s new links and Theme group, and the caption’s step line | B01, B02 with DR-480, B18, FE1-13, FE12-14, FE12-15, FE4-19, FE12-17 as in `fig-s-20-opener`; B19 under DR-481 (S10’s title); B03 (DR-466, DR-479, DR-482): the footer’s four new links (How we work, Who funds us, Corrections, Our positions) and the Site map link under Help, with the footer’s navigation renamed “Footer” (AL1-1; the accessibility lead’s R2, D5-314; the editor’s W40, D5-405) |
| `rule-20-7` | 4 | the hinge divider opens the last section; a question headline is fine when the first sentence answers it | B09 (DR-466), FE1-05: Rule 20.7’s row; FE4-19’s builders line (the editor’s W28) |
| `fig-s-20-7-correct` | 52 | the article’s frames: the hinge divider and “What you can do”, the step in one sentence (“Find your state, or …”), the footer | B09 (DR-466), FE1-05; FE3-22 (package A) in the editor’s W71 (A2-EW-2, D5-404, D5-415, D5-442); B03 (DR-466, DR-479, DR-482): the footer’s four new links (How we work, Who funds us, Corrections, Our positions) and the Site map link under Help, with the footer’s navigation renamed “Footer” (AL1-1; the accessibility lead’s R2, D5-314; the editor’s W40, D5-405); B02 with DR-480 |
| `rule-20-8` | 8 | the rule’s sentence in the built order, the block “In short”, the “How” row and the Calendar file row | B09 (DR-466), FE3-04, FE3-15, FE6-16, FE10-10: Rule 20.8’s rows; the editor’s W76 to W78 (RB1, D5-416) |
| `fig-s-20-8-correct` | 253 | the Act page’s frames: “In short” with NAC’s full name, the drug’s uses, the six steps to comment, who may comment, the calendar download, the address with its copy button, the panel before the steps, the record’s opening sentences, the panel tied to the chart; the intro rewritten so it no longer opens on the sentence “In short” opens on; the caption and alt in the built order | B09 (DR-466), FE3-02, FE3-06, FE3-22, FE6-11, FE6-16, FE10-10 with facts F1 and F9 (D5-376 to D5-379, D5-426, D5-430, D5-431; A2-EW-1 closed by the design director’s L1); RB1 (D5-416); the creative director’s S4 in the editor’s W84 (D5-536; Engineer W, 20:30 UTC); B03 (DR-466, DR-479, DR-482): the footer’s four new links (How we work, Who funds us, Corrections, Our positions) and the Site map link under Help, with the footer’s navigation renamed “Footer” (AL1-1; the accessibility lead’s R2, D5-314; the editor’s W40, D5-405); B02 with DR-480 |
| `fig-s-20-9-correct` | 21 | 21 percentages in the plate’s table of screen shares | Rule 20.9’s plate prints the kit’s own measure of each web page’s screens, and B01, B02, B03 and B09 changed those pages, with the creative director’s S3 and S4 on the Act page (D5-536). No word was typed |
| `fig-s-20-files` | 23 | the files table: the web pictures’ heights, the calendar file’s row, the About page’s seven rows, “preview, icon” and “download” | B09 (the calendar file, the editor’s W73, D5-406, D5-441); B03 (the About page, DR-479); the heights are the kit’s measure of pages B01, B02, B03 and B09 lengthened, and of the Act page after the creative director’s S3 and S4 (D5-536) |
| `atlas` | 6 | the chapter’s introduction: the atlas draws the whole system under the questions | B10 (DR-466): the questions before the drawing |
| `fig-s-21-opener` | 59 | the opener: the two opening sentences, all sixteen questions under their five hubs where the drawing stood; the caption cites Rule 21.3; the alt follows; on the phone’s first screen the group “Health and care” and its four questions now stand in the frame | B10 and B16 (DR-466) with DR-478; FE12-04 and FE6-20 (package A): the intro that leads with the reader; FE12-17’s alt (D5-400, D5-459; RB3); the creative director’s M2 and S5 (D5-536, D5-547 to D5-549), after which the group starts above the phone frame’s foot and the kit’s prune keeps it (Engineer W’s trace, “The final closing run”, item 3) |
| `fig-s-21-home` | 53 | the atlas home’s frames: the intro, the questions, a pressed answer with “See these parts on the drawing” and “Who can change this”, the drawing under “See the whole system”, the key as sentences; the footer; the alts | B10 and B16 (DR-466) with DR-478; FE6-20, FE12-04, FE5-11 (package A; D5-366, D5-458); the editor’s “See the whole system” (D5-368); B03 (DR-466, DR-479, DR-482): the footer’s four new links (How we work, Who funds us, Corrections, Our positions) and the Site map link under Help, with the footer’s navigation renamed “Footer” (AL1-1; the accessibility lead’s R2, D5-314; the editor’s W40, D5-405); B02 with DR-480 |
| `rule-21-1` | 6 | the Locator row: Rule 12.7’s drawing at every width, with its sentence in sight; the Title bar row loses “on the atlas home, the head band below joins it” | DR-478 (B10): Rule 21.1’s Locator row and caption (the editor’s A2; D5-288, D5-351); the design director’s L14 left the Title bar clause stale, and Engineer A took it out at the main session’s word (its notes, 20:09 UTC; the editor’s A59) |
| `fig-s-21-1-correct` | 4 | the caption: the locator “shows at every width”; the switch leaves the bar | DR-478 (B10); B02 with DR-480 |
| `rule-21-2` | 7 | the drawing in a section of its own under the questions, headed “See the whole system”, with “Show every variable” at its head | B10 (DR-466): Rule 21.2’s rows (D5-274; the editor’s A26) |
| `fig-s-21-2-correct` | 19 | the three part questions, the key as sentences, the frame’s first words; the masthead’s words and labels above the crop leave the frame | B16 (DR-466): “Who owns what?”, “Who gets heard?”, “Who do the rules serve?”; FE5-11 (package A); B10; the markup above the crop is pruned by the kit (D5-271, contract W-EA1, A2-EA-2) |
| `rule-21-3` | 14 | the question’s short answer opens under its group, on the selected band, with a small map, “See these parts on the drawing”, “Who can change this” and “What you can do” | B10 (DR-466), FE3-11, FE6-03: Rule 21.3’s rows (D5-276, D5-319, D5-320, D5-457) |
| `fig-s-21-3-correct` | 28 | as in Rule 21.2’s plate, with the answer open under its group | B10 and B16 (DR-466); FE5-11; the pruned markup above the crop (D5-271, W-EA1) |
| `fig-s-21-reform` | 18 | the Parameter gloss on the reform page; the footer; the switch leaves the bar | FE5-20 part 1 and FE10-19 (package A) with fact F6 (D5-399); B03 (DR-466, DR-479, DR-482): the footer’s four new links (How we work, Who funds us, Corrections, Our positions) and the Site map link under Help, with the footer’s navigation renamed “Footer” (AL1-1; the accessibility lead’s R2, D5-314; the editor’s W40, D5-405); B02 with DR-480 |
| `rule-21-6` | 3 | the Chip row: its target 44 px where the chip stands alone | FE10-13 (package A), through Rule 18.24’s two targets (the editor’s RB2) |
| `fig-s-21-7-correct` | 4 | the answer’s plate: the small map shown at 55 percent, the parts in words with the link, “Who can change this” | B10 (DR-466), FE3-11 |
| `fig-s-21-register` | 14 | the footer and the switch | B03 (DR-466, DR-479, DR-482): the footer’s four new links (How we work, Who funds us, Corrections, Our positions) and the Site map link under Help, with the footer’s navigation renamed “Footer” (AL1-1; the accessibility lead’s R2, D5-314; the editor’s W40, D5-405); B02 with DR-480 |
| `fig-s-21-loop` | 14 | the footer and the switch | B03 (DR-466, DR-479, DR-482): the footer’s four new links (How we work, Who funds us, Corrections, Our positions) and the Site map link under Help, with the footer’s navigation renamed “Footer” (AL1-1; the accessibility lead’s R2, D5-314; the editor’s W40, D5-405); B02 with DR-480 |
| `fig-s-21-14-correct` | 7 | the footer and the switch | B03 (DR-466, DR-479, DR-482): the footer’s four new links (How we work, Who funds us, Corrections, Our positions) and the Site map link under Help, with the footer’s navigation renamed “Footer” (AL1-1; the accessibility lead’s R2, D5-314; the editor’s W40, D5-405); B02 with DR-480 |
| `fig-s-21-how-to-read` | 8 | “The atlas’s words”, nine of them, as a sixth group; the alt follows | B12 (DR-466), FE3-09: “The atlas’s words” on A16, passed to Apply 2 by DR-470 (D5-367, D5-460) |
| `fig-s-22-opener` | 7 | the Substack post’s title and subtitle, and the working email’s headline “310,023 fewer people” | B23 (DR-466), FE9-07: the post’s headline (the editor’s S52, D5-384); FE3-19 (package A): the working email’s headline (S50) |
| `fig-s-22-3-correct` | 4 | the welcome email: “A margin of error is the range around a survey figure that sampling allows.” and the note with its source as a paragraph of its own | FE3-16 (package A) with fact F7, row 7.6 (the editor’s S49) |
| `fig-s-22-4-correct` | 8 | the Substack post’s title and subtitle | B23 (DR-466), FE9-07 (S52) |
| `fig-s-22-4-failure` | 3 | the failure plate’s title follows | B23 (DR-466), FE9-07 (S52) |
| `rule-22-6` | 3 | the second builders line names the README’s recipe with its keys, command and checks | DR-379 with FE13-04: the producer’s still (the editor’s S58; D5-402) |
| `rule-22-7` | 2 | the headline may be the title “or a shorter form of it that names the same subject” | B23 (DR-466), FE9-07: the share image keeps its three lines (the editor’s S54; A2-ED-3) |
| `fig-s-22-8-correct` | 8 | “310,023 fewer people” in place of “fewer than a quarter as many” | FE3-19 (package A): the working email’s headline (S50) |
| `fig-s-22-8-failure` | 4 | the same | FE3-19 (S50) |
| `fig-s-22-9-correct` | 8 | the same | FE3-19 (S50) |
| `fig-s-22-10-correct` | 3 | the same | FE3-19 (S50) |
| `fig-s-22-11-correct` | 3 | the same | FE3-19 (S50) |
| `fig-s-22-files` | 3 | two picture heights, 3,482 to 3,451 and 3,479 to 3,448 | The kit’s measure of the working email’s pictures, which FE3-19’s headline made shorter |
| `fig-s-23-opener` | 17 | the profiles’ bio (the promise, then the tagline), slide 1’s line, “1 of 6”, the story’s line re-broken; the alts | B04 (DR-466), FE1-09, FE9-13; FE12-05 and DR-477 row 7 (D5-381); FE9-12 (package A); B23, FE9-09 (D5-340) |
| `rule-23-2` | 6 | the Name and Figure rows: the wordmark at the band’s top left, 456 px wide or more; the figure 106 to 240 px on one line | B05 and B23 (DR-466), FE1-02, FE9-01, FE9-08 (D5-337, D5-470) |
| `fig-s-23-2-correct` | 15 | the cards’ words, the figure “in the card’s largest type”, “our wordmark,”; the alts and the wordmark’s alt “Oath & Action” | B05 and B23 (DR-466); the accessibility lead’s R24 (D5-324) |
| `rule-23-3` | 1 | “A series’ post adds its one step before the link, with its date where the record gives one.” | B08 (DR-466), FE9-02 |
| `fig-s-23-3-correct` | 18 | the carousel’s alt and post words: “S. 146, titled the TAKE IT DOWN Act …”, “1 of 6.”, the step “See how your representative voted on April 28, 2025 …” | B08 and B05 (DR-466); FE12-05, DR-477 row 7 (D5-380, D5-381); FE9-12; the research lead’s F3 and T4 (“on this bill”, D5-279); R24 |
| `rule-23-4` | 2 | the bio “gives the reader promise, then the tagline, both word for word, in 114 characters” | B04 (DR-466), FE1-09, FE9-13 (the editor’s S2) |
| `fig-s-23-4-correct` | 6 | the bio in its new order, on the plate and in the alt | B04 (DR-466) |
| `rule-23-5` | 2 | the squares: the tracker with its caret, the step’s head and words inside the band; a new Foot band row | B05, B08 and B23 (DR-466), FE9-14 (D5-409, D5-472) |
| `fig-s-23-5-correct` | 28 | X’s four squares: the steps’ heads (“A senator introduces the bill.”, “The Senate passes it with no hearing.”), what the law does, “2 of 4”, the step “at Congress.gov”; the alts | B23 (DR-466), FE4-12; FE4-08 and FE9-03 (package A) with fact F3; DR-477 row 7; B08 with the editor’s RB4 (“at Congress.gov”); D5-382, D5-414, D5-471 |
| `fig-s-23-6-correct` | 10 | the Threads profile’s bio in its new order; the alts and the wordmark’s alt | B04 (DR-466); B05 |
| `rule-23-7` | 9 | the last slide: the hinge divider, “What you can do” and one step; “2 of 6”; the caret on slides 2 to 5; the foot band 367 px on every slide | B05, B08 and B23 (DR-466), FE9-12, FE9-14 (D5-338, D5-410); the creative director’s S1, one band height through the carousel (D5-536, D5-560) |
| `fig-s-23-7-correct` | 46 | the six slides’ words and alts: slide 1’s line, the step heads, what the law does, “n of 6”, the finding naming “S. 146”, the step under “What you can do” | B08, B05, B23 (DR-466); FE12-05, FE4-08, FE9-03, FE9-12 (package A); DR-477 row 7 (D5-380, D5-381); “on this bill” (D5-279) |
| `fig-s-23-8-correct` | 26 | the Instagram grid’s cells as in the opener: the bio, slide 1, “1 of 6”, the story’s line; the alts | B04, B08, B23 (DR-466); FE12-05, FE9-12; DR-477 row 7 |
| `rule-23-9` | 1 | on the portrait the title sets one step smaller, so the plot stands 320 px tall or more | B23 (DR-466) under DR-481, FE5-03 part 2: S95’s taller plot on the card alone (D5-290, D5-512, D5-513) |
| `fig-s-23-9-correct` | 6 | the story’s line re-broken in the grid’s cell | B23 (DR-466), FE9-09 (D5-340) |
| `rule-23-10` | 6 | the story’s Figures row: the line over the two figures; the Source row “three lines or fewer”; a Sign-off row | B23 (DR-466), FE9-09; B05 (D5-408) |
| `fig-s-23-10-correct` | 9 | the story: “State prison rates ran from 96 to 652.” over its two figures; the alts | B23 (DR-466), FE9-07 and FE9-09 (the editor’s S36; D5-340); B05 |
| `rule-23-11` | 6 | “no corner mark”, the end frame’s wordmark, the caption sizes 47 and 54 | B06 (DR-466), FE7-04; B32, FE10-08 |
| `fig-s-23-11-correct` | 9 | the end frame’s place line “Go to Regulations.gov, docket USBC-2026-0760.”, the caption re-broken; the alts and the wordmark’s alt | B07 (DR-466), FE7-05 with fact F2; B06; B32, FE10-08 (D5-292) |
| `rule-23-12` | 17 | the step, then the place to take it in words a viewer can type; the docket number in the description and the transcript; the Place line and Sign-off rows; the step at 72 px | B07 (DR-466), FE7-05; B06 (D5-342, D5-344); the docket number shown and not spoken (D5-298, D5-388; A2-ED-8) |
| `fig-s-23-12-correct` | 3 | the end frame’s place line and its alt | B07 (DR-466), FE7-05 |
| `rule-23-13` | 13 | the build as the voice reads it, the question above a wide chart at 48 px, the short source line on three lines | B32 (DR-466), FE7-01 and FE7-06 (D5-289, D5-291, D5-302, D5-497) |
| `fig-s-23-13-correct` | 18 | the frames at 0:08 with one row built, the question over the chart, the short source line; the alt | B32 (DR-466), FE7-01, FE7-06 (D5-302, D5-417; the editor’s M54) |
| `fig-s-23-13-failure` | 7 | the failure plate follows | B32 (DR-466), as above (D5-395, D5-498, D5-504) |
| `rule-23-14` | 6 | the name plate “Editor, Oath & Action”, on the captions’ own edge | B06 (DR-466), FE12-10, FE7-16 |
| `fig-s-23-14-correct` | 8 | the host’s plate on three lines, its words re-broken, “of citizens” in the caption; the alt | B06 (DR-466), FE12-10, FE7-16; B32, the trimmed cue words |
| `fig-s-23-14-failure` | 3 | the plate and the cue in the failure | B06 and B32, as above (D5-395) |
| `fig-s-23-captions` | 37 | the caption table: the wide cut’s own 18 cues with their times, the trimmed script, 42 and 26 characters | B32 (DR-466), FE7-07, FE10-08, FE4-04, FE3-13 (package A): the trimmed script and the wide cue list (D5-387, D5-396; the research lead’s T1) |
| `fig-s-23-15-correct` | 2 | two labels “Oath & Action”: the wordmark on the thumbnails the channel page shows | B06 (DR-466), FE9-05: the thumbnail carries the wordmark |
| `rule-23-16` | 5 | the thumbnail’s band with the wordmark at its left, 80 px capitals, 783 px wide | B06 (DR-466), FE9-05 (D5-343, D5-474) |
| `fig-s-23-16-correct` | 6 | “band that holds our wordmark,” and “432” to “496”; the alt | B06 (DR-466), FE9-05 (D5-343, D5-411) |
| `fig-s-23-18-correct` | 4 | the title frame’s caption re-broken in the TikTok grid, and the wordmark’s alt on the carousel’s first photo | B32 (DR-466), FE10-08: upright lines of 26 characters (D5-292); B05 (DR-466) on TikTok’s photo |
| `rule-23-19` | 9 | the step to take before the source; the place words over the wordmark; the chart’s photo keeps the lockmark alone; the builders line names the README’s recipe | B08 (DR-466), FE9-06; B05 (D5-341; the design director’s L4, A2-ES-2; the editor’s S67); DR-379 with FE13-04 (S59) |
| `fig-s-23-19-correct` | 27 | the five photos: photo 3’s head “The rise is larger than its margin of error.”, photo 4’s “2015 sits near the low.”, photo 5’s step “Comment by January 4, 2027.” and its how; the alts | B08 (DR-466), FE9-06, FE4-11, FE4-14 (package A; D5-383) with facts F2 and F7; B05 |
| `fig-s-23-20-correct` | 17 | the description carries the photos’ new words | B08, FE9-06, FE4-11, FE4-14, as above (Rule 23.20 carries every photo’s words) |
| `fig-s-23-22-correct` | 15 | the LinkedIn card: “$1.38 billion”, “gave House campaigns the most”, “Spending by outside groups is a separate record.”, “our wordmark,”; one legend line for two notes | B23 (DR-466) with B21’s unit and fact F7 (D5-476); B19, FE11-15 (D5-403; A2-ES-1); B05; FE13-17 (A1-EC-3, D5-468) |
| `fig-s-23-22-failure` | 2 | “$1,384.1 million” to “$1.38 billion” | B23 (DR-466) with B21’s unit |
| `rule-23-23` | 3 | the document’s last page: the one step a reader can take, the wordmark | B08 and B05 (DR-466), FE9-02 |
| `fig-s-23-23-correct` | 20 | page 6: “What you can do” and the step to comment on the American Community Survey, the tagline; the alts | B08 (DR-466), FE9-02 with fact F2; B05 (D5-339, D5-473) |
| `fig-s-23-24-correct` | 1 | one legend line for two notes: “px, Oath & Action: typed by LinkedIn. The page’s name at” to “and” | FE13-17 (package A, A1-EC-3): check L3d lets one line serve two notes (D5-468) |
| `fig-s-23-files` | 1 | the files table gains the nineteen files for the edit, dated 20261210 | B32 (DR-466), FE7-12: clean frames, overlays and build states (D5-479, D5-486, D5-502) |
| `code-c-24-report-reader` | 50 | the reader’s code to copy: Go to page, the thumbnails as one toolbar with their numbers and a bar for the pages in view, full size as one whole page, the phone’s line and its buttons a row each at larger text, words that wrap, focus after a move, the heading balanced | B38 (DR-466, DR-482), FE6-30, FE6-31, FE6-32, FE8-21 (D5-462, D5-464; the accessibility lead’s R19 to R23); the creative director’s S7 heading (D5-536); the quick check’s mends (D5-542, D5-551 to D5-555) |
| `fig-s-26-5-correct` | 2 | the plate becomes readable: its description moves into words on the page, and its name becomes “Correct application, Rule 26.5, specimen” | A1-EC-6 (register, Apply 1): `s-26-5-correct` readable, with the editor’s sentence A38 (the accessibility lead’s R27; Engineer A) |
| `colophon` | 2 | the build’s time “15:30” to “21:44”, and its count of specimens “889” to “890” | The build prints its own time and count; the one more specimen is B03’s About page plate (DR-479, DR-483) |

## Units mapped through the change that causes them

No finding names these words by themselves. Each is mapped through the change or the run that made it, so that the count of 0 below can be weighed.

1. `colophon`: the build’s time, “15:30” to “20:11”, and its count of specimens, “889” to “890”. Every build prints its own time; the one more specimen is the About page’s plate.
2. `fig-s-18-14-anatomy`: “95” to “105”. The plate stood stale at this chat’s start, as the main session’s weigh-in noted, and Engineer A’s run of the anatomy generator (D5-461) wrote it current. Its measured row names “a stale download line”. No decision of this chat asked for it.
3. `fig-s-20-9-correct`: 21 percentages. Rule 20.9’s plate prints the kit’s own measure of the web pages’ screens, and those pages changed under B01, B02, B03 and B09. No one typed a figure.
4. `fig-s-20-files` and `fig-s-22-files`: the heights of web and email pictures in the files tables, which the kit measures from the exports.
5. `photography-specs` and `components-specs`: the chapters’ lists of the rules that use a token, which the build writes from the token chips. Rule 16.13’s poster and Rule 18.24’s target changed their chips.
6. `fig-s-21-2-correct` and `fig-s-21-3-correct`: the masthead’s words and two labels (“Oath & Action, home”, “Parts of the site”) leave the frames, since the kit now prunes the markup that stands above a crop (D5-271, Engineer A’s contract W-EA1 as Engineer W applied it, register row A2-EA-2). The frame never showed them.
7. `rule-21-1`: the Title bar row loses “on the atlas home, the head band below joins it”. The design director’s L14 made it untrue, and Engineer A took it out at the main session’s word at 20:09 UTC (its notes); the editor signed the cut as its row A59 at 20:27 UTC, and the log now names it (D5-534).
8. `fig-s-21-opener`, its last runs: the phone’s first-screen frame now holds the group “Health and care” with its four questions. No one typed them: the creative director’s M2 and S5 moved the group above the frame’s foot, and the kit’s prune keeps a block that starts above the foot (Engineer W’s trace, “The final closing run”, item 3).

## Not mapped

**None.** Each of the 129 units has a row above that names the finding, decision or answer that made its words.

## What this diff cannot see

The tool says so itself, and three kinds of words named in this chat fall outside it. This file proves nothing about them.

- **Words a script makes when the page runs.** The report reader’s status lines, its “Go to page” options and the phone’s line, which the reader’s script builds from words on its element (B38, D5-462); the atlas’s status line after a pressed question (B10).
- **Words a style sheet prints.** None named in this chat.
- **A change of white space alone.** The tool found none. The story’s line and the upright captions were broken anew, and where the break moved the words between text nodes the tool reports a run (`theend of 2023` to `the end of2023`); the words themselves are the same.

The kit’s exports outside the guide’s page (the working pages, the caption files, the transcript, the calendar file) are not read by this tool. The export compare (`20261210_Apply-2-Export-Compare.json`) and the owners’ notes, under "Moved exports", hold those.

## Tested

- The tool ran again on the two builds, at each of the two runs, and a script found its result equal to the saved JSON in its changed units, counts, patterns, added ids and changed scripts. At the second run a script listed, unit by unit, the runs that differ between the first JSON and the second: eight units, as named above, and I read each of those runs.
- A script checked that every id in the `changed` list has one row in this file and that no row names an id the list does not hold: 129 and 129.
- I read every run of every unit, the text and the labels, in a dump of the JSON with each unit’s runs made distinct (`a2/CK/td_dump.txt` and `td_labels.txt` in scratch), and compared the long labels that were replaced whole word by word with a script, before I wrote each row.
- Each named change was looked up in the owners’ notes (their words tables, routine calls, measures and status lines) and in the decision log’s D5 rows.
- The 26 patterns in the table above were found in the JSON by their words, and the counts come from it.

## Not tested

- I opened no browser. Nothing here says how a change looks or sounds.
- Words made by a script at run time, as said above.
- Whether each arrived sentence equals its owner’s words letter for letter. The map says which named change a run belongs to; the owners’ own diffs and the editor’s read of the built words (its notes, "The read of the built work") stand behind the rest.
- The scripts inside the two reader units: the tool gives a hash, and I read the code to copy as printed text only.
- The guide’s page after commit 579c5690, and the second quick check on it, which the main session logs.
