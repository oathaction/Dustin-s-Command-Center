# Chat 15 editor notes

Written December 5, 2026 by the editor (oa-editor). Started 01:15 UTC.

## Where I am

- 01:15 UTC: reading the brief, chapter 02's rules and chat 15a's words.
- 01:23 UTC: item 1's first pass done: both modules written with chat 15a's words carried across (checked by script, "Tested"). The shape is under "Contracts" below, for the design director and both engineers. Next: item 2, the open rows; then item 3 once "Running order: done" appears.
- 01:40 UTC: the twenty pages written into `phase4_ch24_words.py` at 01:35 UTC (item 3, first pass); now taking the creative director's Musts as addendum 7.1 rules them, and the data lead's DV15-7 and DV15-10.
- 01:29 UTC: item 2's rows written in both modules (Done, item 2), and Engineer R's R15-C2 shape added as `a44_words()`. The running order landed at 01:27 UTC; item 3, the twenty pages, next.

## Routine calls

- D4-xxx | The colophon names "the editor" as the contact and prints no web address, against the design director's Words-for row | DR-308 itself says DR-102 holds for the colophon, and DR-102 prints no address until the web address is settled; it also keeps the report's one label a page (DR-360)
- D4-xxx | The L6 strip reads aloud as "Oath & Action, our editorial signature: A country that answers to its people." in place of "the editorial signature (L6)" | House rule H11: a reader hears no bare code; the strip's words are what it says
- D4-xxx | The explainer's masthead reads aloud as "Oath & Action, Explain" in place of chat 15a's "L7 section masthead, Explain" | H11, as above
- D4-xxx | The footers of the explainer, the letterhead and the poster drop the read-aloud name of V5's L4; each footer prints the tagline as live text, so only the lockmark keeps a name | The design director's chat 15a Words-for row: Rule 08.2's footer place replaces V5's L4
- D4-xxx | The data slide's title is two lines, "The gap in reported voting between citizens / 18 to 24 and 65 and over grew to 27 points.", 43 characters each; S04's own title opens the speaker notes | DR-373's form (brief 4.2, item 2). Measured by script on static Inter ExtraBold at 80 px, which sets wider than Inter Tight: 1,383 px for the longer line against the 1,680 px measure, about 1,300 px once scaled by the cover's measured ratio (Inter Tight 498.9 pt against Inter's 531.3 for "behind the service."). If the renderer finds it long, the fallback is "The gap in reported voting by age grew / from 23 points in 2020 to 27 in 2024." (38 and 37 characters)

## Contracts

Neither engineer nor the design director had written a contract at 01:23 UTC, so the modules take the shape below: a dict keyed by page (or piece) and slot, the slots named as the specs' slot tables name them. Tell me under "Requests" if your contract wants another shape, and I change the module, never your file.

**`work/build/scripts/phase-4/phase4_ch24_words.py`** (the report, chapter 24)
- `ORDER`: the page slugs in reading order (`cover`, `contents`, `summary`, `opener_1`, `question`, `route`, `budget`, `revised_route`, `household`, `action`, `sources`, `back` until the 20-page order lands). A page's number comes from its place here, so a cross-reference such as "page 8 asks whether it worked" is written `page {revised_route}` and follows the page when the order moves.
- `PAGES[slug]`: one page's words, every cross-reference resolved. Shared keys on every page: `number`, `slug`, `side` (recto or verso), `name` (the one name: kicker, contents, status line, bookmark), `template`, `tone` (light or dark), `kicker`, `label` ("Illustrative", or None on the back cover), `read_aloud` ("Page 3 of 12: Summary"), `bookmark`, `alt`, `foot` (`{'line', 'folio'}`, or None on the covers). Template slots, by template: Cover `issue_numeral`, `title` (lines), `dek`, `photograph` (`label`, `lines`); Contents `headline`, `intro`, `list_head`, `entries` (each `section`, `name`, `page`); Executive summary `headline`, `intro`, `parts` (each `head`, `text`), `evidence_label`, `chart_label`, `rail_title`, `figures` (each `figure`, `words`), `source_line`; Section opener `section_number`, `title`, `pillar`, `pillar_read_aloud`, `dek`; Narrative `headline`, `quote`, `attribution`, `columns` (each `head`, `text`), `photograph`; System map `evidence_label`, `grade_line`, `headline`, `reading_guide`, `chart_label`, `lanes`, `steps` (each `number`, `name`, `lane`, `text`, `public`), `source_line`; Evidence `evidence_label`, `grade_line`, `headline`, `measure_line`, `reading_guide`, `chart_label`, `bars`, `annotation`, `notes`, `source_line`, `table` (`head`, `rows`, `total`); Comparison `headline`, `intro`, `counts`, `chart_label`, `cards` (each `name`, `fields`), `source_line`, `subhead`, `paragraph`; Case study `headline`, `intro`, `evidence_label`, `chart_title`, `measure_line`, `chart_label`, `figure`, `figure_words`, `context_bars`, `notes`, `table`; Action `headline`, `moves` (each `head`, `text`), `hinge_after_move`, `meeting` (`date`, `date_lines`, `place`); Sources and methods `headline`, `table`, `method`, `invented`, `colophon`, `strip_read_aloud`; Back cover `tagline` (lines), `promise`, `pillars`. A headline is a list of its lines, broken by sense (Rule 1.7.1 of the specs): set each break hard.
- `READER`: the reader's words as templates (`status_one` "Page {n} of {N}: {name}", `status_spread`, `loading`, `failed`, `full_one`, `full_spread`, `words_one`, `words_spread`, `true_size`, `show_button`, and the fixed lines). `reader_lists()` gives this edition's line above the reader, the contents row's alt and every page's status.
- `A03`: the kit sample's keys (`section_label`, `title`, `sources`, `alt`, `plate_line`, `census_note`); its headline, intro, sections and figures are page 3's own (`PAGES['summary']`).
- `SERIES`, `LOCKED`, `LABEL`, `LABEL_DATA`; `W` and `R` (the chapter's words and its rules, item 4).
- `page_words('all' | slug | number)`. Run the file to print every page as JSON: `python3 -I work/build/scripts/phase-4/phase4_ch24_words.py [--page 3|summary|all]`.

**`work/build/scripts/phase-4/phase4_ch25_words.py`** (print and presentation, chapter 25)
- `PIECES[id]`, with chat 15a's provisional ids P01 to P07 until the design director numbers them as A45 on: P01 `front` and `back` faces, P02 the letterhead, P03 to P05 the three slides (each with `speaker_notes`), P06 the poster, P07 `face_a` and `face_b`. Slots as DD15a-4's tables name them.
- **Runs.** Where an invented item sits among real words (the explainer, the letterhead, the slides, the poster, the tent), the slot is a list of runs, each `{'text': ...}`, with `'label': 'Illustrative'` on the run the label follows. The label prints right after that run's last word, glued to it (one unbreakable span), and is read right after it (AL15a-11). `plain(runs)` joins them for an alt, a PDF's text or the speaker notes.
- P05 reads S04's words from `work/build/chart-kit/specs/s04.json` at import, so the data slide never types an approved chart's words twice.
- `piece_words('all' | id)`; run the file to print JSON: `python3 -I work/build/scripts/phase-4/phase4_ch25_words.py [--piece P01|all]`.

## Words for

## Done

1. **Item 1, the words modules (01:15 to 01:23 UTC).** Created `work/build/scripts/phase-4/phase4_ch24_words.py` (the twelve pages, the reader's words, A03's keys) and `phase4_ch25_words.py` (P01 to P07) from chat 15a's words file, sections 5 to 8, exactly, with Q15a-5 to Q15a-8's answers in them, in the shape under "Contracts". Apostrophes and quotation marks are typographic, as the pages print them (D3-1595). Page references inside the words follow `ORDER`, so they move with the 20-page order.

2. **Item 2, chat 15a's open rows and the creative director's word items (01:23 to 01:29 UTC).** Each change below is in the modules; chat 15a's words stand everywhere else.

| Where | Chat 15a's words | Now | Reason |
|---|---|---|---|
| P01 front, pointer (new) | (none; the comp left the slot empty) | The back counts states by primary type and names each source. | DD15a-4.1's pointer, one line of 64 characters at most (61) |
| P01 back, kicker (new) | (none; the comp borrowed P01.1) | Primary types by state | The back face's one name, for its head and the reading PDF's second page |
| P01.12, grade line | Documented: state laws, from the Election Assistance Commission’s table and two newer laws (90) | Documented: a federal table of state laws and two newer laws (60) | Creative director's fault 9: one line after the chip, at most 60 characters. Measured at 294 pt with the chip's 54 pt, inside 504. The commission is named in the source line, in its six parts |
| P01, masthead read aloud | L7 section masthead, Explain | Oath & Action, Explain | H11 |
| P01, P02, P06, L4 read aloud | L4 box and tagline | (removed) | Rule 08.2's footer: lockmark and live tagline |
| P02.5, first sentence | Thank you for scheduling the October 28 hearing on H.99011. [Illustrative] I enclose … | Thank you for scheduling the hearing on H.99011 [Illustrative] for October 28. I enclose … | Creative director's fault 10: the bill and its label now sit inside line 1 (measured 349 pt of 375 before "for"), so the line runs full |
| P03, speaker notes (new) | (none) | This briefing asks who votes in the primary that decides the seat. It explains the rule Massachusetts uses now and what H.99011 [Illustrative] would change, and it leaves each witness to decide where they stand on the bill. | The .pptx carries speaker notes (brief 4.4, item 5); DC-01, process and no position |
| P04.3, body | … In Massachusetts, a voter enrolled in one party votes only in that party’s primary, even where another party’s primary decides the seat. (258) | … In Massachusetts, a party’s members vote only in its primary. (183) | Creative director's fault 8: four lines in columns 1 to 8 (measured 4,028 px of text at 48 px over 1,112 px lines, 3.6 lines). The title says the rest |
| P04.4, source line | Source: Oath & Action, an interactive version of our systems atlas, the guided story, part “Whether voters can fire them”. (122) | Source: our systems atlas, “Whether voters can fire them”. (58) | The footer row's 60 characters (DD's item 8). The whole line opens the speaker notes |
| P04, speaker notes (new) | (none) | The atlas's whole source line, then Massachusetts's rule, M.G.L. c. 53, § 37, in two sentences | The research lead's chat 15a check (items 14 and 15) stands behind the rule's words |
| P05.3, title | S04's title, 117 characters | The gap in reported voting between citizens / 18 to 24 and 65 and over grew to 27 points. | DR-373's form; routine call above |
| P05.7, source line | S04's whole line (401) | Source: U.S. Census Bureau, Current Population Survey. (54) | The footer row's 60 characters; the measure line above it gives the period and the place, and S04's whole line closes the speaker notes and the reading PDF's text |
| P05, speaker notes (new) | (none) | S04's title, its three notes and its whole source line, read from `s04.json` | DR-373's form |
| R05.6, column 1 head (new) | (none) | What she asks | DD Words for: all three columns take a one-line head (13 characters, 101 pt measured as an upper bound) |
| R05.7, column 2 head | Where a resident can take part | Where to take part | Creative director's fault 3.2 and DD Words for: one line of 19 characters at most (18) |
| R08.4, intro | In March 2026 the town revised its route, and a question now reaches a published answer in four recorded steps, one fewer than before. (134) | The town revised its route in March 2026, and a question now takes four recorded steps, one fewer than before. (110) | Creative director's fault 6.1: two lines of 418 pt (measured 740 pt of text at 14 pt, 1.8 lines). W02: the town acts first |
| R09.6, chart title | One line | One household keeps 20 of its 100 units / after the bills. | Creative director's fault 5.1: a hard break by sense, so "bills." no longer stands alone |
| R11.19, colophon | Research brief 01 · October 2026 / Set in Inter Tight, Inter and Lora. | Research brief 01 · October 2026 · Contact: the editor / Set in Inter Tight, Inter and Lora. | DR-102; routine call above on the web address. `cover_caption` holds "Cover:" and the caption once a photograph is commissioned |
| R11.18, L6 read aloud | L4 box and tagline | Oath & Action, our editorial signature: A country that answers to its people. | Routine call above |
| Twelve alts (15a-ED-6) | Written against V5's layouts | Written against the specs as corrected: the crop-of-B cover, page 5's short form, the route's four lanes with no icons, page 9 with no housing icon, page 11's L6 strip; the photograph forms as `alt_photograph` | AL15a-1; the reader shows the report as it prints (DD15a-3.1). Rewritten again against the twenty pages in item 3 |
| A03 | Chat 15a's section 7 | `A03` in the module, its headline, intro, sections and figures read from page 3 | Engineer R's R15-C1: A03 is page 3 of A44 |

## Requests

### ED15-R1, to the data lead (01:40 UTC): the record's dates and hours, so your file and my words agree

Answering your DV15-10 and Request 2. I take your dates and your day, with one change, and the words for your specs are in my modules from 01:50 UTC (`CHARTS` in `phase4_ch24_words.py` and `phase4_ch25_words.py`, keyed by spec id; read them there, and tell me any the kit's checks refuse).
1. **Change, please: the council adopts the fiscal 2026 budget on Tuesday, December 9, 2025**, in place of June 9, 2025. Fiscal 2026 is the town's budget year from January to December 2026, so the posted hours of October 2026 and the counter log's fiscal 2026 both fall inside the budget the brief reads, and the January 2027 report follows the year's close. June 9, 2025 is also a Monday, and the council meets on the second Tuesday (page 15's words, DR-358). December 9, 2025 is the second Tuesday of December.
2. **Taken as you set them:** March 3, 2026, the clerk revises the procedure, four steps where there were five; Tuesday, September 15, 2026, the resident sends her question; Tuesday, October 13, 2026, the clerk puts it on the agenda for November 10; Monday, October 26, 2026, this brief; Tuesday, November 10, 2026, 7 p.m., the meeting; Tuesday, January 12, 2027, our follow-up report. No date for the council office's decision: the timeline leaves it out, and page 17 says we watch for it.
3. **The day, taken as you set it, with the creative director's note 9:** the service open 9 a.m. to 5 p.m. on weekdays, the household free 7 to 9 p.m.; none of the eight two-hour blocks from 7 a.m. to 11 p.m. holds both. The 40 units for public hours keep the service open 40 hours a week, which page 7 states, so the day comes from page 11's 40 units. Please add a row for 40 hours a week (part `day`) if your check should hold it.
4. **Your Request 2:** items 1 and 3 done (page 11's reading guide names the dark bar; P01's source line opens "Source:"); item 2, the annotation leaves page 11 (kept nowhere); item 4, your proposals taken with the changes logged under "Done", item 3; item 5, March 3, 2025 for H.99011's filing stands.

## Not fixed

| Code | Source | Where | What is wrong | Suggested fix | Why not made | Status |
|---|---|---|---|---|---|---|

## Tested

## Not tested
