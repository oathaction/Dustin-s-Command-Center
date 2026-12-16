# Apply 3: the text diff, the starting page against the page at commit 2f223153

Oath & Action Brand Guide, Edition 06. December 16, 2026. Written by the clerk at the close of Apply 3’s first sitting, for the main session and for Dustin. It answers one question: did any word a reader sees or hears move that no finding, decision or routine call names?

**Not mapped: none.** Every one of the 60 changed units is mapped below; no unit is guessed.

**The two builds.** Old: `/tmp/claude-0/s/631483370166/scratchpad/build0/guide.html`, the strict build of commit ed4f1708 at this chat’s opening, 15,595,414 bytes (D5-570). New: `/tmp/claude-0/s/631483370166/scratchpad/close1/guide-l13.html`, the page at commit 2f223153 (the design director’s L13 on stage 1’s close), 15,640,448 bytes, built at 00:51 UTC on December 16 (D5-594). Stage 1 added 45,034 bytes (D5-596).

**The command.** `python3 -I work/build/scripts/apply/apply_text_diff.py <old> <new> --json work/handoffs/apply-3/20261216_Apply-3-Text-Diff.json`, run by the clerk at about 02:20 UTC on December 16. The tool is Engineer S’s from Apply 1 (D5-139). It cuts the page into units by id and reads text, alts, labels and titles, the strings of JSON data and one hash for a unit’s other scripts.

**Where the map comes from.** The editor mapped 58 units on an earlier build (its notes, “The read, stage 1”, “The map: each changed unit to what made it”, 22:52 UTC on December 15). This run finds 60: the editor’s 58 and two more, `top` (the build’s date) and `code-c-24-report-reader` (Engineer P’s fix turn). The units the fix turns, the main session’s two captions and L13 moved after the editor’s map were read again run by run, and their rows say what moved them: `rule-03-4`, `rule-03-6` and `rule-04-1` (I16b to I18b), `fig-s-03-opener` (L10, L11), `fig-s-24-opener` (page 15’s rail, page 19’s label), `fig-s-24-5-correct`, `fig-s-25-4-correct`, `fig-s-25-5-correct`, `rule-25-7` and `fig-s-25-7-correct`.

**How to read the tables.** “Runs” is the tool’s count of runs of words that moved in a unit; a frame that repeats at two widths repeats each run. “The named change” gives the decision (B11 and the like, approved in DR-466 unless another number is named; C1 to C6 land in Apply 3b and move no word here), the finding (FE codes; package A was approved in DR-465), Dustin’s answers (DR numbers), the routine calls and the main session’s rows in the decision log (D5 numbers) and register rows (A3-EP-3 and the like). “Editor’s row” names the row of the editor’s tables that holds the words (I, V and the like are its rows for Engineer I and Engineer V).

## The counts

| What | Count |
|---|---|
| Units compared | 1,610 (1,610 in each page) |
| Units with words that moved | 60: 58 of the chapters’ units, `top` and `colophon` |
| Runs of words that moved, by the tool’s count | 556 |
| Patterns, each a change met more than once | 86, covering 380 runs |
| Ids added | 0 |
| Ids removed | 0 |
| Units in another order | 0 |
| Units with a changed inline script | 1, `page` |
| Units with a change of white space alone | 0 |
| **Units mapped to a named change** | **60 of 60** |
| **Units not mapped** | **0** |

## The changed script

- **`page`: the chart kit’s script.** Its timeline form takes the new key `listed` in its list of keys (`work/build/chart-kit/forms/timeline.js`): the data visualization lead’s Ruling 2 for page 13, where the drawing keeps the axis and the numbered discs and the page sets the list (B24, FE8-04, FE5-15). The clerk found it by comparing the page’s 155 inline scripts one by one: one differs, the chart kit’s, and its first difference is that key. The tool gives one hash for a unit’s scripts, and reads no word in it.

## The patterns met in three runs or more

Each pattern below is one change the tool met three times or more. Every run of every pattern is also inside a unit of the table that follows.

| # | Runs | Kind | Left | Arrived | The named change |
|---|---|---|---|---|---|
| 1 | 43 | text | (nothing) | “& ActionOath” | DR-490, the footer’s heads read and drawn (AL2-1) |
| 2 | 43 | text | (nothing) | “atlasThe” | DR-490, the footer’s heads read and drawn (AL2-1) |
| 3 | 43 | text | (nothing) | “workOur” | DR-490, the footer’s heads read and drawn (AL2-1) |
| 4 | 43 | text | “Help” | “HelpHelp” | DR-490, the footer’s heads read and drawn (AL2-1) |
| 5 | 22 | text | “Theme” | “ThemeTheme” | DR-490, the footer’s heads read and drawn (AL2-1) |
| 6 | 4 | text | (nothing) | “Who sets the hours?” | B25 (FE12-07) and B11, the brief’s title, first label and question |
| 7 | 4 | text | “What” | “A primary is” | FE3-12, the explainer’s deck |
| 8 | 4 | text | “service.” | “town to its figures, to show how a brief works.” | B25 (FE12-07) and B11, the brief’s title, first label and question |
| 9 | 3 | label | “and” | (nothing) | B13 (DR-466), with B11, FE3-18 and FE8-16 |
| 10 | 3 | text | (nothing) | “Bring a question about any rule you live with. Act · How to take part Illustrative: we invented this workshop to show how a poster works, so no event is on this date.” | B13 (DR-466), with B11, FE3-18 and FE8-16 |
| 11 | 3 | text | (nothing) | “counter” | FE12-06, FE4-09, FE3-14, page 3’s intro |
| 12 | 3 | text | (nothing) | “free” | B13 (DR-466), with B11, FE3-18 and FE8-16 |
| 13 | 3 | text | “0 hours a week” | (nothing) | FE12-06, page 3’s first finding |
| 14 | 3 | text | “15,” | “16,” | The build (`top`, `colophon`) |
| 15 | 3 | text | “288” | “272” | B13 (DR-466), with B11, FE3-18 and FE8-16 |
| 16 | 3 | text | “8:3,” | “4:1,” | The design director’s L13 (D5-594, DR-503) |
| 17 | 3 | text | “Act · How to take partIllustrative The hearing the vote.” | “You get 90 seconds.” | B13 (DR-466), with B11, FE3-18 and FE8-16 |
| 18 | 3 | text | “Bring a question Any rule you live with” | “The room is step-free. To ask for an interpreter or captions, write to us by Thursday, October 29, at oathandaction.org/workshop.Illustrative” | B13 (DR-466), with B11, FE3-18 and FE8-16 |
| 19 | 3 | text | “Open” | “The service closes at 5 p.m. on weekdays 0 hours open each week” | FE12-06, page 3’s first finding |
| 20 | 3 | text | “RecordIllustrative The decision behind” | “Record Illustrative: we invented everything in this brief, from” | B25 (FE12-07) and B11, the brief’s title, first label and question |
| 21 | 3 | text | “The lanes name who acts at each step, and you can take part at steps 2 and 3.” | (nothing) | B24, FE8-01 |
| 22 | 3 | text | “You get 90 seconds.” | (nothing) | B13 (DR-466), with B11, FE3-18 and FE8-16 |
| 23 | 3 | text | “a public” | “its” | FE12-06, FE4-09, FE3-14, page 3’s intro |
| 24 | 3 | text | “its” | “the” | FE12-06, FE4-09, FE3-14, page 3’s intro |
| 25 | 3 | text | “testifying” | “speaking at a public hearing” | B13 (DR-466), with B11, FE3-18 and FE8-16 |
| 26 | 3 | text | ““I finally understood why the council meeting mattered while there was still time to speak.”” | ““The doors close at 5 p.m., and I am not free until 7. Who set those hours, and what did they look at?”” | B25 (FE12-07) and B11, the brief’s title, first label and question |

## Every changed unit

In the JSON’s order, one row a unit.

| Unit | Runs | What moved | The named change | Editor’s row |
|---|---|---|---|---|
| `top` | 1 | The page’s front line: “built December 15,” to “16,” | The build: the page was built after midnight (commit 2f223153’s build, 00:51 UTC on December 16) | The build |
| `identity` | 1 | Two sentences at the end of the introduction’s first paragraph | B30, FE2-08 (DR-466) | ED I21 |
| `fig-s-03-opener` | 13 | The labels (name first, code in parentheses), the label “For taglines and sections”, the caption’s first sentence, the alt | B30, FE2-08; Engineer I’s fix turn rebuilt the plate for the design director’s L10 and L11 (D5-587) | ED I22 to I24 |
| `rule-03-4` | 3 | One sentence on denser screens and print, in its I16b form with no “1.5”; “on a 1x screen” twice in the builders line | B30, FE2-01; the main session’s rulings of 21:34 and 22:25 UTC (D5-578, D5-582) | ED I16b, I31 |
| `rule-03-6` | 1 | One sentence, in its I18b form | B30, FE2-01 (D5-582) | ED I18b |
| `ampersand` | 2 | Chapter 04’s list of rules: Rule 04.8’s line, “through the bottom edge at the right, and keep its beak inside” | B29, FE2-03 (DR-466) | ED I3 |
| `rule-04-1` | 1 | Three sentences, in their I17b form with no “1.5” | B30, FE2-01 (D5-582) | ED I17b |
| `rule-04-7` | 1 | The row “B’s position”: raised 2 percent of the tile, “because B’s ink sits low in its box” | B30, FE2-10. The word “ink” becomes “weight” in Apply 3b (D5-589, the editor’s I19b) | ED I19 |
| `rule-04-8` | 6 | The title, the first sentence and the row “The beak” | B29, FE2-03; the creative director’s verdict for the title | ED I3 to I5 |
| `fig-s-04-8-correct` | 3 | The description and the alt | B29, FE2-03 | ED I6, I7 |
| `rule-08-2` | 1 | The row “Never a control” | B30, FE2-16 | ED I20 |
| `rule-10-9` | 5 | Two paragraphs, two rows and the why’s two sentences | B35, FE2-22 and FE2-23 (DR-466) | ED I25 to I30, I32 |
| `fig-s-10-9-correct` | 3 | The plate’s seventh row with its measured likeness, “Seven” in the caption and “Nine” in the alt’s count | B35, FE2-22 and FE2-23; the likeness figure is Engineer I’s run | ED I25 to I30 |
| `rule-12-2` | 1 | The “Crop” row | B29, FE2-03 | ED I9 |
| `fig-s-12-watermark-correct` | 3 | The description and the alt | B29, FE2-03 | ED I10 to I14 |
| `fig-s-12-pattern-correct` | 3 | The description and the alt | B29, FE2-03 | ED I10 to I14 |
| `rule-12-7` | 4 | The “Place” row, in Dustin’s words | DR-486 (register row A2-DV-6) | ED I1 |
| `fig-s-16-13-correct` | 2 | The video card’s length, 1:05 to 1:09, in the card and its alt | DR-487; the main session’s ruling of 21:34 UTC (D5-578) | ED V10 |
| `rule-18-21` | 2 | One clause in the “Thumbnails” row | DR-490 (register row A2-EA-8) | ED I2 |
| `fig-s-20-3-correct` | 23 | Each footer head’s words stand twice in the markup (“Our work”, “The atlas”, “Oath & Action”, “Help”, and “Theme” where the switch stands): one copy drawn and hidden from a screen reader, one read in sentence case and hidden from sight. No word a reader sees or hears changed | DR-490 (register row AL2-1); the accessibility lead’s R1, with its S5 (`user-select:none`, D5-588); Engineer V | None of the editor’s |
| `fig-s-20-about` | 9 | Each footer head’s words stand twice in the markup (“Our work”, “The atlas”, “Oath & Action”, “Help”, and “Theme” where the switch stands): one copy drawn and hidden from a screen reader, one read in sentence case and hidden from sight. No word a reader sees or hears changed | DR-490 (register row AL2-1); the accessibility lead’s R1, with its S5 (`user-select:none`, D5-588); Engineer V | None of the editor’s |
| `fig-s-20-6-correct` | 27 | Each footer head’s words stand twice in the markup (“Our work”, “The atlas”, “Oath & Action”, “Help”, and “Theme” where the switch stands): one copy drawn and hidden from a screen reader, one read in sentence case and hidden from sight. No word a reader sees or hears changed | DR-490 (register row AL2-1); the accessibility lead’s R1, with its S5 (`user-select:none`, D5-588); Engineer V | None of the editor’s |
| `fig-s-20-7-correct` | 27 | Each footer head’s words stand twice in the markup (“Our work”, “The atlas”, “Oath & Action”, “Help”, and “Theme” where the switch stands): one copy drawn and hidden from a screen reader, one read in sentence case and hidden from sight. No word a reader sees or hears changed | DR-490 (register row AL2-1); the accessibility lead’s R1, with its S5 (`user-select:none`, D5-588); Engineer V | None of the editor’s |
| `fig-s-20-8-correct` | 27 | Each footer head’s words stand twice in the markup (“Our work”, “The atlas”, “Oath & Action”, “Help”, and “Theme” where the switch stands): one copy drawn and hidden from a screen reader, one read in sentence case and hidden from sight. No word a reader sees or hears changed | DR-490 (register row AL2-1); the accessibility lead’s R1, with its S5 (`user-select:none`, D5-588); Engineer V | None of the editor’s |
| `fig-s-21-home` | 18 | Each footer head’s words stand twice in the markup (“Our work”, “The atlas”, “Oath & Action”, “Help”, and “Theme” where the switch stands): one copy drawn and hidden from a screen reader, one read in sentence case and hidden from sight. No word a reader sees or hears changed | DR-490 (register row AL2-1); the accessibility lead’s R1, with its S5 (`user-select:none`, D5-588); Engineer V | None of the editor’s |
| `fig-s-21-reform` | 18 | Each footer head’s words stand twice in the markup (“Our work”, “The atlas”, “Oath & Action”, “Help”, and “Theme” where the switch stands): one copy drawn and hidden from a screen reader, one read in sentence case and hidden from sight. No word a reader sees or hears changed | DR-490 (register row AL2-1); the accessibility lead’s R1, with its S5 (`user-select:none`, D5-588); Engineer V | None of the editor’s |
| `fig-s-21-register` | 18 | Each footer head’s words stand twice in the markup (“Our work”, “The atlas”, “Oath & Action”, “Help”, and “Theme” where the switch stands): one copy drawn and hidden from a screen reader, one read in sentence case and hidden from sight. No word a reader sees or hears changed | DR-490 (register row AL2-1); the accessibility lead’s R1, with its S5 (`user-select:none`, D5-588); Engineer V | None of the editor’s |
| `fig-s-21-loop` | 18 | Each footer head’s words stand twice in the markup (“Our work”, “The atlas”, “Oath & Action”, “Help”, and “Theme” where the switch stands): one copy drawn and hidden from a screen reader, one read in sentence case and hidden from sight. No word a reader sees or hears changed | DR-490 (register row AL2-1); the accessibility lead’s R1, with its S5 (`user-select:none`, D5-588); Engineer V | None of the editor’s |
| `fig-s-21-14-correct` | 9 | Each footer head’s words stand twice in the markup (“Our work”, “The atlas”, “Oath & Action”, “Help”, and “Theme” where the switch stands): one copy drawn and hidden from a screen reader, one read in sentence case and hidden from sight. No word a reader sees or hears changed | DR-490 (register row AL2-1); the accessibility lead’s R1, with its S5 (`user-select:none`, D5-588); Engineer V | None of the editor’s |
| `fig-s-23-11-correct` | 2 | The end frames’ caption and alt with the docket number | DR-487 | ED V1 to V5 |
| `rule-23-12` | 4 | The rule’s sentence and the “Spoken” row: the docket number is said, “so a listener can type it” | DR-487; the research lead’s F1 and the accessibility lead’s R2 (D5-577) | ED V6, V7 |
| `fig-s-23-12-correct` | 4 | The plate’s caption and alt name the place line, “docket USBC-2026-0760” | DR-487; the main session’s ruling of 21:34 UTC on twin T3 (D5-578) | ED V13 |
| `fig-s-23-captions` | 2 | The cue table’s last two rows and their times | DR-487 | ED V1 to V5 |
| `fig-s-24-opener` | 118 | The reader, all twenty pages, drawn and as text: the title; the cover’s first label and paragraph; page 3’s headline, intro and first finding; page 4’s dek; page 5’s question; pages 6 and 7’s intros; page 9’s intro and its rail’s numerals; page 10’s title and guide; page 11’s guide; page 12’s intro; page 13’s list, event 3 and alt; page 14’s dek; page 15’s rail with “Fiscal year. The 12 months a budget covers. Here, January to December 2026.”; page 16’s two sentences; page 17’s sentence; page 19’s citation and two blocks, “What comes next” with its Illustrative label; the page alts; the pictures’ file sizes | B25 (FE12-07, FE4-09, FE4-03, FE4-10, FE4-01); B11 (FE12-02); B24 (FE8-01, FE8-04, FE5-15, FE8-08 under DR-489); package A (FE12-06, FE3-14, FE4-16, FE4-07, FE8-13, FE3-23); page 15’s entry in the design director’s L4 form (D5-587, A3-ED-14); page 19’s label, the accessibility lead’s S3 (D5-588); “01 The question” with its space is register row A2-EA-6 | ED “Contracts” and “For the board” |
| `code-c-24-report-reader` | 1 | The reader’s style as code to copy: `.oa-spreads-words ul` becomes `ul, .oa-spreads-words ol` | B24’s numbered list on page 13 in the reader’s words: register row A3-EP-3, the accessibility lead’s S2, the main session’s answer of 23:25 UTC; Engineer P’s fix turn | Not in the editor’s map, which came before the fix turn |
| `rule-24-5` | 4 | The rule’s clause on the crop and the “Crop of B” row | B29, FE8-07; B25, FE12-07; B11 | ED “Contracts” |
| `fig-s-24-5-correct` | 14 | The plate’s caption-alt and two view alts; the cover’s words in both views (the title “Who sets the hours?”, the first label with its meaning, the paragraph) | B29, FE8-07; B25, FE12-07; B11; the masthead view’s alt, the editor’s fix of 22:50 UTC | ED “Contracts”; M2 |
| `fig-s-24-6-correct` | 5 | Page 3’s first finding in the plate, its caption-alt and view alt | FE12-06 | ED “Contracts” |
| `rule-24-7` | 3 | The “Foot” row | B27, FE8-06 | Chapter 24’s module |
| `fig-s-24-8-correct` | 2 | Page 5’s question in the photograph form | B25, FE4-03 | ED “Contracts” |
| `rule-24-9` | 3 | The “Full-page form” row | B24, FE8-01 | Chapter 24’s module |
| `fig-s-24-9-correct` | 4 | The caption and two alts lose the sentence on the lanes; page 11’s guide in the plate | B24, FE8-01 | Chapter 24’s module |
| `rule-24-10` | 1 | The row “Quote” | B25, FE4-03; the main session’s ruling of 21:34 UTC keeps it in this rule (D5-578) | ED Requests 2 |
| `rule-24-12` | 2 | The rule’s first sentence names “how to correct it and what comes next” | B24, FE8-08 under DR-489 | Chapter 24’s module |
| `fig-s-24-12-correct` | 5 | Three rows of the templates table | B24, FE8-08 under DR-489; FE8-01 and FE8-04 for the System map and Timeline rows | Chapter 24’s module |
| `rule-24-13` | 1 | The row “Fold” | B27, FE8-05; the main session’s ruling of 21:14 UTC (D5-577) | Chapter 24’s module |
| `print` | 1 | Chapter 25’s introduction: “three slide layouts” to “five” | B28, FE8-12; the main session’s ruling of 21:34 UTC on twin T8 (D5-578) | ED A3-ED-1 |
| `fig-s-25-opener` | 26 | The explainer’s deck, block 03’s label and text, the ask card; the letter’s inside address; the poster’s headline, deck, first label and access line; the label “and” that named the poster’s ampersand leaves with it | B11; B13 (DR-466); B28 (FE8-17); FE3-12, FE1-15, FE8-15, FE12-18, FE3-18 | ED “Contracts” |
| `fig-s-25-1-correct` | 6 | Three samples in the grid view (the Quote’s, the Intro’s and the Label’s) | FE3-12, FE1-15: the samples are the explainer’s own words | ED “Contracts” |
| `rule-25-3` | 3 | The rows “Tracker” and “Notes on the back” and one sentence in “Labels” | B28 (FE8-15, FE8-11); B11 | ED “Contracts” |
| `fig-s-25-3-correct` | 19 | The explainer’s two faces, with the guide’s last sentence and the Question 3 line | B28; B11; B19 (FE11-18); FE3-12, FE1-15, FE12-18; the deck and the record note in their nearest forms (A3-ED-12, A3-ED-13) | ED “Contracts”; “For the board” |
| `rule-25-4` | 1 | The “Inside address” row, with the window’s 1/8 in clearance and no sheet measure | B28, FE8-17; the main session’s ruling of 21:14 UTC (D5-577) | ED “Contracts, second turn” |
| `fig-s-25-4-correct` | 10 | The plate’s two sheets, caption and alts; the caption’s scale, “a little under” nine-tenths of true size | B28, FE8-17; the scale typed by the main session at 00:14 UTC on December 16 after the design director’s L7 (A3-EP-14, D5-584) | ED “Contracts, second turn” |
| `rule-25-5` | 4 | The first sentence, the figure size and the rows for five layouts | B28, FE8-12 | ED “Contracts, second turn” |
| `fig-s-25-5-correct` | 14 | The plate’s four slides, caption and alts; slide 2’s source line with its period inside the quotation mark; the caption’s scale, “a little under” a fifth of the slide’s width | B28, FE8-12; FE8-20 (D5-577); the scale typed by the main session at 00:14 UTC after the design director’s L8 (A3-EP-14, D5-584) | ED “Contracts, second turn” |
| `rule-25-7` | 9 | 272 pt and 23 ft, twice; the “Access line” row; the photograph frame as 1,536 by 384 pt, 4:1, twice | B13 (DR-466; FE4-02, FE12-08, FE8-16, FE3-18); the frame by the design director’s L13, made by the main session (D5-594) and approved by name (DR-503) | ED “Contracts, second turn” |
| `fig-s-25-7-correct` | 26 | Both forms’ words and alts (the headline “You get 90 seconds.”, the first label, “free”, the access line); the art direction’s “4:1” and its focal line, “the dais across the other two”; three rows of the distance table | B13 (DR-466); B11; FE3-18; the focal line for a band, the creative director’s condition (the editor’s fifth turn); the frame by L13 (D5-594, DR-503) | ED “Contracts, second turn” |
| `rule-25-9` | 1 | The “Ink” row | B27, FE8-06; the main session’s ruling of 21:14 UTC (D5-577) | Chapter 25’s module |
| `fig-s-25-9-correct` | 8 | Eight figures the build reads from the files: inks, pages, bookmarks and the highest total ink | No word of anyone’s: the files moved under B24, B27 and B28 | ED S6 |
| `colophon` | 3 | The build’s date, “December 15,” to “16,” twice, and its time, 20:52 to 00:51 | The build | None |

## Units mapped through the change that causes them

- `top` and `colophon`: the build’s date and time, which every build prints.
- `fig-s-25-9-correct`: eight figures the build reads from the press and reading files, which moved under B24, B27 and B28.
- `code-c-24-report-reader`: the reader’s code to copy, which prints the style a register row and a ruling changed (A3-EP-3).
- The ten footer units: the words a reader sees and hears are the same; the markup holds each head twice (DR-490).

## Not mapped

None.

## What this diff cannot see

The tool reads no word a style sheet prints with `content`, no word a script makes when the page runs, and lists a change of white space alone apart (none here). It gives a hash for a changed script. It reads the guide’s page and no export: the print pieces’ own words are proved in Engineer P’s export compare, and their reading PDFs in the accessibility lead’s check.

## Tested

- The tool, run by the clerk on the two pages the brief named, wrote the JSON above; its counts are the table’s.
- A script checked that the {len(order)} ids of the JSON’s `changed` list and the {len(order)} rows of the map are the same set, and that each row’s run count is the JSON’s.
- The editor’s map read against the JSON by script: every id it names is in the `changed` list, and the two the JSON adds are `top` and `code-c-24-report-reader`.
- The runs of every unit that moved after the editor’s map were read in a dump (`a3ck/td_dump.txt` in scratch) before their rows were written; the patterns of three runs or more were matched to their units by their words.
- The page’s inline scripts compared one by one between the two pages: one differs, as named above.

## Not tested

- The clerk opened no browser and built no page. The two pages are the main session’s builds; the clerk did not rebuild either or confirm their commits.
- The rows for units the editor mapped and that did not move after its map rest on the editor’s reading of their runs and on the clerk’s check of their ids; the clerk did not reread every run of those units.
- No word was checked against the approved findings’ texts here; the owners and the reviewers did that.
