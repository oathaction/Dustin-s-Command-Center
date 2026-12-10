# Apply 1: data visualization lead's notes (DV)

Oath & Action Brand Guide, Edition 06. December 10, 2026. Started 02:00 UTC.

Scope: the six chart specs the brief gives me (S02, S03, S08, S09, S27, S30) and their sidecars. B17 for S03, S08 and S09. B18 for S30 and S02, after the research lead's fact F5. B19 for S27, after F6. I sign the editor's words for Rules 14.2 and 14.10 and for FE5-22's sentence.

My scratch is `/tmp/claude-0/s/452455676017/scratchpad/a1/DV/`. Its `tools/` folder holds the three scripts named below, `before/` holds the six specs as they stood at 02:06 UTC, and `try/` holds the copies I checked before I changed a real spec.

## Status

- `work/build/chart-kit/specs/s03.json` and `s08.json`: B17 made, 02:14 UTC. S08's key is not made (see "Not made", row 1).
- `work/build/chart-kit/specs/s30.json` and `s02.json`: B18 made, 02:14 UTC.
- `work/build/chart-kit/specs/s27.json`: B19 made, 02:14 UTC.
- `work/build/chart-kit/specs/s09.json`: unchanged. B17 names nothing this chart prints (see "Not made", row 2).
- No sidecar changed and no source line changed.
- For ED: a run of `phase3_ch14_build.py` after 02:14 UTC rewrites S27's row in `work/build/guide/entries/14-example-log.json`, which copies each chart's title. That row is my change arriving through your generator, and it is expected.

## What each spec now holds

Every change is an exact replacement in the spec's own text, made by `tools/dv_edit.py`, so no other line of a spec moved. Each changed spec also gains one line in `notes_internal`, which prints nowhere.

### S03 (Rule 14.15), B17

| Key | Before | After |
|---|---|---|
| `labels.parts[0].label` (the key) | Away from voters | Coded away from voters by the atlas |
| `labels.parts[1].label` (the key) | Toward voters | Coded toward voters by the atlas |
| `table.columns[2].label` (a heading) | Away from voters | Coded away from voters by the atlas |
| `table.columns[3].label` (a heading) | Toward voters | Coded toward voters by the atlas |
| `chart_notes[0]` (the key in words, under "Notes in the chart") | Key: away from voters, solid; toward voters, open; ... | Key: coded away from voters by the atlas, solid; coded toward voters by the atlas, open; ... |
| `reading_guide` (new) | none | People who support a change coded away from voters would describe it in other words. The table under Rule 14.49’s chart lists every entry, so you can count them another way. |

The second sentence of the reading guide differs from the approved one by four words, "under Rule 14.49’s chart". S03's table holds seven rows of counts by instrument. It lists no entry, so "The table lists every entry" would be false here. Rule 14.49's chart is S08, whose table lists all 64 entries with each one's instrument and direction, so a reader can count S03's bars again from it. The form follows S87's note, "Rule 14.82’s chart draws each region at its true size." ED reads this sentence before the board.

The labels at the bars keep their words (", none away from voters" and ", nine away from voters"). They are labels on marks, and the form sizes the bars by their width, so longer words would shorten the bars.

### S08 (Rule 14.49), B17

| Key | Before | After |
|---|---|---|
| `reading_guide` (new) | none | People who support a change coded away from voters would describe it in other words. The table lists every entry, so you can count them another way. |

The sentence is as approved, and it is true here: the table's caption is "Every entry in the repair log" and it holds 64 rows. The key and the two row headings keep "Toward voters" and "Away from voters". See "Not made", row 1.

### S09 (Rule 14.38), B17

No change. See "Not made", row 2.

### S30 (Rule 14.36), B18. Fact F5: the four labels confirmed as written

| Key | Before | After |
|---|---|---|
| `annotations[0].text` | Public Law 115-97 | 2017 tax law |
| `annotations[1].text` | Public Law 117-2 | 2021 relief law |
| `annotations[2].text` | The 2021 rules lapsed | unchanged |
| `annotations[3].text` | Public Law 119-21 | 2025 tax law |
| `chart_notes[2]` (the labels in words) | Labels on the line: Public Law 115-97 at 2018, Public Law 117-2 at 2021, the 2021 rules lapsing at 2022 and Public Law 119-21 at 2025. | Labels on the line: the 2017 tax law at 2018, the 2021 relief law at 2021, the 2021 rules lapsing at 2022 and the 2025 tax law at 2025. |
| `phone_notes[0]` (the labels on a phone) | The line steps at 2018 (Public Law 115-97), 2021 (Public Law 117-2), 2022 (the 2021 rules lapsed) and 2025 (Public Law 119-21). | The line steps at 2018 (the 2017 tax law), 2021 (the 2021 relief law), 2022 (the 2021 rules lapsed) and 2025 (the 2025 tax law). |

Notes 1 to 3 keep each law's number with its signing date, as before. The measure line still names Public Law 115-97 in its sentence on the window. FE5-01 moves that sentence to the first note in chat 17's pass, and I left it.

### S02 (Rule 14.29), B18. Fact F5: the drawing's sentence confirmed as written, the note's sentence confirmed with a change of words

| Key | Before | After |
|---|---|---|
| `annotations[3].text` (the note on the drawing) | Both measures: 13.4% in 2025. In July 2025, Public Law 119-21 set the child tax credit at up to $2,200 per child, at most $1,700 of it refundable and only above $2,500 in earnings. | Both measures: 13.4% in 2025. A July 2025 law set the child tax credit at up to $2,200 per child. |
| `chart_notes[2]` (the same note in words) | 2025: both measures stood at 13.4 percent. In July 2025, Public Law 119-21 set ... in earnings. | 2025: both measures stood at 13.4 percent. A July 2025 law set the child tax credit at up to $2,200 per child. |
| `notes[2]` (new, before the note that names entry RL35) | none | Under Public Law 119-21, at most $1,700 of the credit per child is refundable for 2025 and 2026, and only above $2,500 in earnings. |

The new note uses the research lead's words, which differ from the finding's ("Public Law 119-21 makes at most $1,700 of the credit refundable, and only above $2,500 in earnings."). F5 found that the law's own text sets $1,400 and raises it each year for inflation, and that the IRS set $1,700 for 2025 and for 2026, so the note names the years.

### S27 (Rule 14.31), B19. Fact F6: the title and the note confirmed as written

| Key | Before | After |
|---|---|---|
| `title` | Home prices rose in every state and DC from 1991 to 2026, most in Montana and Utah, each more than seven times their level in early 1991. (27 words) | In dollars not adjusted for inflation, home prices rose in every state and DC from 1991 to 2026. (18 words, inside B21's limit of 20) |
| `notes[0]` (new first note) | none | Montana’s index reached 742 and Utah’s 725, each more than seven times its level in early 1991, in dollars not adjusted for inflation. |

F6's flag stands for the main session: the housing agency has published a newer file that revises Utah to 724. The chart's source line names the release of August 25, 2026, so 742 and 725 are true to the release the chart cites.

## Marks: what moved

I drew each spec before and after with the kit's own renderer at every whole width the kit checks (256 to 720 px, and to 869 px for S08's wide drawing) and compared every mark's kind, place and size (`tools/dv_marks.mjs`, 465 drawings a chart and 614 for S08).

| Chart | Marks that changed size, or moved sideways or against another mark | The whole drawing |
|---|---|---|
| S02 | None at any of 465 widths | From 620 to 720 px the note on the drawing is two lines shorter, so the drawing is 20 px shorter and every mark sits 20 px higher in it, together. Below 620 px the note prints under the axis, the drawing is up to 38 px shorter and no mark moves |
| S03 | None at any of 465 widths | The key takes one more line at 298 widths (256 to 264, 280 to 564 and 717 to 720 px), so every bar sits 18 to 23 px lower there, together. At 167 widths nothing moves. At 720 px, the 1440 px page's column, the drawing grows from 334 to 357 px |
| S08 | None at any of 614 widths | The drawing is the same string at every width. The reading guide sits above it, outside the drawing |
| S09 | Not changed | Not changed |
| S27 | None at any of 465 widths | Same height at every width |
| S30 | None at any of 465 widths | Same height at every width; three labels are shorter |

## Requests

- **For ED, S03's reading guide.** Sign or repair "The table under Rule 14.49’s chart lists every entry, so you can count them another way." The approved sentence is false on S03, whose table holds counts. If you would sooner drop the second sentence on S03, tell me and I will set it.
- **For ED and the main session, S09.** B17 names S09, and S09 draws the atlas's history of 24 events, which carries no direction code. It prints "toward voters" and "away from voters" nowhere, and no change on it is "coded away from voters". I made no change. If the board should say so beside B17, the words are in "Not made", row 2.
- **For ED, S30 and S02.** Read three lines that are mine: S30's `chart_notes[2]` and `phone_notes[0]`, and S02's `chart_notes[2]`, as printed above. Each restates words on the drawing, so each follows them.
- **For the main session, `work/build/scripts/phase-3/maker_b_figure_checks.py`.** Its check 6 looks for "most in Montana and Utah, each more than seven times" in S27's words, which was the old title. The script has no writer in this chat and no build runs it. It guards the Phase 5 data refresh, so it needs its phrase changed before then. A phrase that holds now: "each more than seven times its level in early 1991".
- **For the main session, S27's weight.** The kit reports S27 at 14,284 bytes as the guide places it and about 15,034 with its plate's frame, 34 bytes past the plate figure of 15,000, "reported and not a limit (DR-271)". Before the change it stood at 14,178 and about 14,928.

## Routine calls

- D5-xxx | A mark has moved when its size changes or its place changes against the scale, the axis or another mark. A drawing that grows or shrinks by a line of words, with every mark moving together, counts as no move and is reported with its measure | The brief stops a word change that cannot fit "without moving a mark". S03's key and S02's note each change the drawing's height by a line or two and leave every mark's size and its place against the others as it was, at every width
- D5-xxx | S08's key and row headings keep their words, and its reading guide is made | The long words widen the unit chart's label column at every desk width, move the squares and fail the kit's layout guard from 480 to 548 px. The form has no key that sets the column apart from the words
- D5-xxx | S09 takes no change under B17 | It prints no direction code, so the key words and the sentence name nothing on it
- D5-xxx | S03's second reading guide sentence points to Rule 14.49's chart | S03's table holds counts by instrument, and S08's lists every entry
- D5-xxx | S03's key in words, S30's labels in words and its phone line, and S02's note in words follow the drawing's new words | Each is the drawing's words set as text for a reader who cannot see the drawing, or for a phone, so it would be false if it kept the old ones
- D5-xxx | S02's refundability terms are their own note, placed before the note that names entry RL35 | The RL35 note opens "The 2025 law’s", and the new note names that law just before it
- D5-xxx | S02's note keeps its `dy` of -118 | The shorter note keeps its last line and its leader where they were, and its first line now sits 2 px under the 25 gridline. The kit passes it at every width
- D5-xxx | Each changed spec gains one line in `notes_internal` | Every earlier pass left one, and it prints nowhere. The kit's weight for each chart is the same with and without the line
- D5-xxx | The before and after pictures run from the plate's top to the end of the source and credit lines, at 2x | A plate's table is closed on the page, and the whole plates are in my scratch

## Measures

Rule 9's rows, from the spec files. Each row counts the `notes_internal` line too, which the page never carries, so the kit's own weight for each chart follows.

- B17 (FE11-03): S03 key, table headings and reading guide; S08 reading guide: +1,451 bytes in 2 changed file(s) of 2 named (DV)
- B18 (FE5-13): S30 three law labels, S02 note on the drawing and its terms as a note: +712 bytes in 2 changed file(s) of 2 named (DV)
- B19 (FE5-14): S27 title and first note: +538 bytes in 1 changed file(s) of 1 named (DV)

| Chart | The kit's weight "as the guide places it", before | After | Change |
|---|---|---|---|
| S02 | 10,640 | 10,625 | -15 |
| S03 | 8,542 | 8,860 | +318 |
| S08 | 21,765 | 21,964 | +199 |
| S09 | 12,902 | 12,902 | 0 |
| S27 | 14,178 | 14,284 | +106 |
| S30 | 6,083 | 6,077 | -6 |
| All six | | | +602 |

## Not made

Code | Source | Where | What is wrong | Suggested fix | Why not made | Status

1. A1-DV-1 | B17 (FE11-03), DR-466 | Chart S08, Rule 14.49: `labels.categories[0].label` and `[1].label` in `work/build/chart-kit/specs/s08.json`, drawn by `work/build/chart-kit/forms/unit-chart.js` | The key and the two row headings still read "Toward voters" and "Away from voters". With "Coded toward voters by the atlas" and "Coded away from voters by the atlas" the form widens its label column from about 148 to about 276 px at every desk width, since the column takes the width of the longest heading. Every square moves at 390 of the 614 widths (480 to 869 px), the drawing at 720 px grows from 386 to 573 px, the year label 2013 drops out at 869 px, and the kit fails the spec: "sweep: layout guard: texts overlap: "0" and "12" (at 69 of the widths from 256 to 869 px: 480 to 548)" | In the form, wrap each heading inside the column the present words set (two lines hold the new words at about 148 px), or set the words "Coded by the atlas" once above the two headings. Then set the spec's two labels, its two lines under "Notes in the chart" and the table's Direction column to match | The brief stops a word change that moves a mark, and the fix is in a kit file | Open, for chat 17's chart pass
2. A1-DV-2 | B17 (FE11-03) | Chart S09, Rule 14.38: `work/build/chart-kit/specs/s09.json` | The finding names S09 with S03 and S08. S09 draws the atlas's history, 24 events on four threads, from `v7-history-events.json`, which has no direction column. The chart prints "toward voters" and "away from voters" nowhere, so it has no key or heading to change, and the reading guide's first sentence would describe a code the chart does not show | None needed. S09's title, measure line and notes already say the atlas chose and named the events. Say on the board that B17 reaches two charts and Rule 13.11's plate | The words name nothing on this chart | Open, for Dustin's eye on the board
3. A1-DV-3 | B17 (FE11-03) | Chart S03, Rule 14.15: `reading_guide` in `work/build/chart-kit/specs/s03.json` | The approved second sentence, "The table lists every entry, so you can count them another way.", is false on S03, whose table holds counts by instrument | Made in the nearest true form: "The table under Rule 14.49’s chart lists every entry, so you can count them another way." | Made with four more words; listed here because the words differ from the ones Dustin approved | Open, for ED's signature and Dustin's eye on the board
4. A1-DV-4 | B17 (FE11-03) | Chart S08: `table.columns[4]`, the Direction column of the table | The table's cells still read "Toward voters" and "Away from voters" under the heading "Direction", so a reader of the table alone is not told whose codes they are. The approved words name one direction each and cannot head a column of five values | With row 1, in chat 17: a heading such as "Direction, coded by the atlas", in ED's words | Not named by the finding's words, and it belongs with the key | Open, for chat 17's chart pass
5. A1-DV-5 | B19 (FE5-14), Rules 14.6 and 14.31 | Chart S27 and Rule 14.31's text | The new title names no state, and the drawing still sets Montana and Utah in ink. Rule 14.31 says "Where two series tie for the title’s point, draw both in ink", and Rule 14.6 gives the context gray to "each series the title does not name". The first note and the reading guide now name the two states | Chat 17 or the editor: let Rule 14.31's sentence say "the story’s point", or leave it and accept the note as the place that names them. No mark needs to change | A rule's text is the editor's, and the title is as Dustin approved it | Open, for chat 17's chart pass

## Tested

(being written as each check finishes)

## Not tested

(being written)
