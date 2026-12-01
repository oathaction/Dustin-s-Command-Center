# Chat 15a editor notes

Written December 1, 2026 by the editor (oa-editor) for chat 15a, section 5.2 of the brief. Started 20:38 UTC. Output: `work/handoffs/phase-4/20261201_Chapter-24-25-Words.md`. Scratch: `/tmp/claude-0/-home-user-Dustin-s-Command-Center/c84eb5c8-0382-5543-85b1-cf4212ae6b19/scratchpad/c15a/editor/`.

## Routine calls

- 15a-42 | The V5 column is copied by script from my own extract of `v5.html`, which keeps tail text and line breaks | The structured extract drops text after a bold lead-in (four captions and one tracker line); copying by script keeps V5's words exact
- 15a-43 | Pages 03, 06 and 08 count steps, four on the route the town uses now and five on the route it replaced; page 08's "3" becomes 4 and "handoffs" becomes "steps" | Page 06 draws four owners and page 03 already counts four, so page 08's 3 is the one figure that disagrees; the earlier route's five, one of them a hearing never held, keeps "fewer steps" true
- 15a-44 | Each page's kicker and its line on the contents page are the same words | A reader looking for "The route to a hearing" found a page headed "Process" about a council meeting; one name per page fixes that and page 02's error together
- 15a-45 | The explainer's bill is H.99011 | Rule 13.8 and Rule 11.1's single count; 99011 is the first number no file in `work/build` or `work/handoffs` uses

- 15a-46 | The brief calls itself a brief on every page, never a report | The series is "Research brief"; V5 used both words for one thing
- 15a-47 | The running foot reads "Oath & Action / Research brief 01" in sentence case with the folio as a bare number; the cover and back cover carry neither | The foot names the issue (brief 7.1); caps come from the label style, so a screen reader reads words; A03 prints the folio without a leading zero; a cover carries no folio
- 15a-48 | Four of V5's lines take chapter 02's approved rewrites: page 04 (W01, told to the reader), page 07 (W15, word for word), page 10's headline (W08) and the poster's script line (W12, word for word) | Each is the before chapter 02 printed and fixed
- 15a-49 | V5's photograph labels become Rule 16.8's placeholders, in black and white, with chapter 16's shot list rows 3, 5 and 11 | Rules 16.2 and 16.8; the design director's notes did not exist when I wrote them
- 15a-50 | The Illustrative label sits beside each invented figure, quote, person, date and source, and at the end of each sentence of running text that holds invented figures; a label at each page's head covers the rest of the running text | Q15a-1 asks for the label beside each item, and Rule 13.8 allows one at the head of an invented piece; labeling every noun would bury the text
- 15a-51 | Page 05's quote says "the council meeting" and drops "not after"; its speaker is "Maria T., a resident and home health aide" with no town | W09; the route has no hearing; the brief's town has no name, and Lowell is real
- 15a-52 | Page 10 reads "Tuesday, November 3, 2026, 7 p.m." | V5's own first-Tuesday rule and the research lead's calendar check (item 1); the election-day point goes to Dustin as 15a-ED-1
- 15a-53 | The earlier route on page 08 lists five invented steps (question filed, sent to a committee, a committee hearing never held, council meeting, decision published), and the revision is dated March 2026 | The comparison cards list each route's steps (DV15a-8); the steps keep V5's facts, and page 11's procedure is "revised March 2026"
- 15a-54 | Page 09 ends on one added sentence that ties the household's budget to the service's hours | Brief section 7 asks for one line from cover to back cover; V5's page 09 had no link to the question
- 15a-55 | The summary's rail gains a fourth figure, 20 units left after the bills, page 9, and each caption names its page | DV15a-4 and Rule 14.86
- 15a-56 | The explainer is a process piece: it explains the rule and the bill and asks readers to testify for or against | DC-01; V5 argued for the bill without a position label
- 15a-57 | The explainer's chart, block 1 and source line use the Election Assistance Commission's April 2024 counts, and "Fifteen states do not" is gone | Research lead items 12 and 13; DV15a-11; the coordinator's instruction
- 15a-58 | Under the provisional default Q15a-5, H.99011 stays in Massachusetts and would let a voter enrolled in one party choose any party's primary ballot; every line that rests on it says so in its reason | The coordinator's instruction of about 21:00 UTC, while Dustin is asked; research lead items 14 to 16
- 15a-59 | The data slide prints S04's words, with V5's chart corrected beside them in case the design director keeps it | DV15a-12; the coordinator's instruction
- 15a-60 | The slide cover's title names the deck's subject, and the tagline stays on the cover with the wordmark | AL15a-10 asks for a title that says what the slide holds; H01 keeps the tagline exact
- 15a-61 | The content slide prints our atlas's guided story sentence with its source line | Real copy, found word for word, in place of V5's "The gap."
- 15a-62 | The poster keeps the real Melrose Public Library at 69 West Emerson Street, in its "Meeting Room", on Thursday, November 5, 2026, with the workshop labeled, and no longer sends readers to the front desk | Q-01's accepted default; research lead items 19 and 20; the coordinator's instruction. The other choice goes to Dustin as 15a-ED-2
- 15a-63 | The reader's words follow AL15a-1 to AL15a-11, and each page has one name used by its kicker, the contents, the status line and the PDF bookmark | AL15a-4 leaves the names to the editor

- 15a-64 | Fix pass: the workshop's invented place is Wrenfield Public Library, used on the poster and both faces of the tent | Q15a-7 offers Alder County or Wrenfield; Wrenfield, Massachusetts is our invented town (D2-300) and suits a Massachusetts hearing, and Alder County is a county
- 15a-65 | Fix pass: the poster's date keeps its own label under Q15a-8, since the poster is one of the mixed pieces the coordinator names | The coordinator lists the poster among the pieces whose invented items keep their labels; fault 2's fix keeps the date's label and drops the year

## Facts

Read by script from V5 (`v5-src/v5.html`, with `python3 -I`) by my own extractor, `editor/extract_words.py`, which keeps the text after a bold lead-in and each line break that the main session's structured extract dropped. Its output is `editor/v5-words.txt` and `v5-words.json`. Written 20:49 UTC.

- The extract the brief names drops tail text. Three sets of words a reader meets were missing from it: the two photograph captions on pages 01 and 05 ("A planning board meeting in a school cafeteria", "A kitchen table with bills and a laptop at night"), the flyer's ("Veterans and families at a town hall"), and the explainer's tracker line ("Hearing October 28, 10:00, Room A-1. Written testimony until the 27th."). My extract has them.
- The explainer's bars, read from their SVG widths on a 0 to 18 axis: Closed 15, Partly open 11, Open 18, Top two or top four 6 (sum 50). The headline "Closed primaries are the largest group." disagrees with them; Open is the largest bar.
- The data slide's lines, read from their SVG points (y = 252 minus 2.85 per point): closed primary 52, 48, 44, 39, 33, 28 for 2014 to 2024; general 71, 68, 70, 69, 72, 70. The fall is 24 points over ten years, where the headline says twelve.
- The explainer contradicts itself: its first block says Massachusetts already lets unenrolled voters choose a party ballot, and its third says the invented bill would open the primary to them.
- Four lines in the report and flyer are befores that chapter 02 already rewrote: page 04's "Make the point of responsibility visible." (W01), page 07's "An allocation alone establishes no claim about service quality." (W15), page 10's "Put the promise to work." (W08, struck as a slogan) and the flyer's "Ninety seconds: the rule, the gap, the ask." (W12). Our words take chapter 02's approved rewrites.
- Chapter 16 sets the placeholder's words (Rule 16.8, specimen `s-16-8-correct.html`): "Placeholder", "Photograph to commission", the shot, "ratio · treatment · shot list row", and "Caption to write from the record: who, what, where and when, then the credit." Rule 16.2 makes black and white the default, so V5's "Charcoal duotone" and "Natural color" become black and white. Chapter 16's shot list holds V5's three shots: row 3 (the planning board), row 5 (the kitchen table) and row 11 (veterans and families).
- Rule 13.8 gives invented bills numbers from one count that starts at H.99001; the guide and kit already use 99001 to 99010 and 99012, so the explainer's bill takes H.99011. Rule 11.1 gives every tracker six steps ("Step 2 of 6: Hearing"), replacing V5's "Stage 3 of 9".
- The guide writes clock times as "5 p.m." and "8:10 a.m." Reform 101 (Explain) and The Public Record (Track) are V6 series names.
- My own calendar check (Python `calendar`, run 20:49 UTC; the research lead's check governs): November 4, 2026 is a Wednesday; the first Tuesday of November 2026 is November 3, which is also the federal general election day (the Tuesday after the first Monday); November 6, 2026 is a Friday; October 20 and October 28, 2026 are a Tuesday and a Wednesday.

Added 21:07 UTC, from the other owners' files.

- The research lead's figure check (`work/research/20261201_Report-Figure-Check.md`, items 1 to 22, run 20:53 UTC) agrees with every disagreement I found and adds: H.4212 is a real Massachusetts bill this session, about Lancaster's animal control commission (item 16); the commission's spreadsheet gives Closed 10, Partially Closed 9, Partially Open 4, Open to Unaffiliated 7, Open 15 and Multi-Party 5 (item 12); "Fifteen states do not" matches no count (item 13); M.G.L. c. 53, § 37 bears out the Massachusetts sentence (item 14); the library closes at 5 p.m. on Fridays and calls its room the "Meeting Room" (item 19); "Chair Whitcomb" matches no current legislator (item 20); Room A-1 is a real State House room (item 17).
- The accessibility lead's rulings AL15a-1 to AL15a-11 (written 20:43 to 20:45 UTC) set the reader as Rule 18.21's inline reader with spreads from 48em, and leave every name and announcement to the editor.
- The data lead's rulings DV15a-1 to DV15a-14 (posted 20:52 UTC, DV15a-11 at 20:55) make page 06 a process explainer, page 07 a ranked bar, page 08 comparison cards, page 09 a big number with its context, the explainer's chart the commission's counts and the data slide S04.
- The coordinator's provisional default (about 21:00 UTC, Q15a-5): keep Massachusetts and V5's open-primaries subject; the invented bill, one number on every piece, lets a voter enrolled in one party choose any party's ballot; each affected line says "Q15a-5, answered as recommended December 1".

## Words for

- **The words file:** `work/handoffs/phase-4/20261201_Chapter-24-25-Words.md`, built by `editor/build_words.py` from `editor/words_data.py` and V5's extract, so the V5 column is copied by script. Sections: 1 how to read it, 2 the brief's argument page by page, 3 what disagreed and how each piece now says one thing, 4 labels, locked lines, DR-100 and DR-223, 5 the twelve pages (R01 to R12), 6 the reader's own words, 7 the A03 row, 8 chapter 25's pieces (P01 to P07), 9 outside scope, 10 what waits on other owners.
- **A03, for chat 15's engineer** (section 7 of the words file): `work/build/app-kit/specs/a03-report-page.json`, keys `section_label`, `headline`, `intro`, `sections[0]` to `sections[2]`, `figures[0]` to `figures[2]`, `title`, `sources`, `alt`, `plate_line` and `census.note`. Each row gives the spec's words now, V5's full words (which replace the four completions D4-46 made) and the words page 3 prints after the edit. `illustrative`, `series` and `folio` stay as they are. The rail's fourth figure (20, page 9) has no key in A03; chat 15 adds one or leaves the sample at three.
- **For the design director:** every element's character count, with each headline line counted, in the words file's "Characters" column; the report's page names in section 6.2; each page's alt in section 6.3.

## Done

1. **The twelve report pages (5.2, item 1).** One table a page, 202 rows in reading order (208 after the fix pass), each with V5's words, ours, a character count and the reason by rule code. The photograph labels become Rule 16.8's placeholders, in black and white (Rule 16.2), with chapter 16's shot list rows 3 and 5. The design director's notes did not exist when I wrote them, so I took the form from chapter 16's own specimen and flag it there.
2. **Q15a-1 in words (item 2).** Pages 3, 6 and 8 now count four steps on the route in use and five on the one it replaced; page 2's "The route to a hearing" is "The route to an answer", and every contents entry is its page's kicker; page 10 reads "Tuesday, November 3, 2026, 7 p.m."; page 5's quote speaks of the council meeting, and its speaker loses "Lowell, MA"; page 11 says each item carries its label. Section 4 of the words file maps where each Illustrative label sits. The twelve pages carry no disclosure, and our words add none (checked by script). The report names no reform, so no example moved (DR-223). Page 12's locked lines print word for word.
3. **The A03 row (item 3).** Section 7 of the words file, and "Words for" above.
4. **The reader's words (item 4).** Section 6 of the words file, written to AL15a-1 to AL15a-11: "Previous page" and "Next page", the status line ("Page 3 of 12: Summary"; "Pages 2 and 3 of 12: Contents, and Summary"), the end lines, the "Page size" group, the full-size frame's name and Rule 18.11's hint, the words disclosure, the phone line, the PDF title, one name a page, and twelve alts.
5. **Chapter 25's five pieces (item 5).** P01 to P07: the explainer, the letterhead, the slide cover, content and data layouts, the poster from V5's flyer and the tent's two faces. The explainer's headline now agrees with its bars, because the bars are the Election Assistance Commission's counts (research lead F7 and item 12, data lead DV15a-11) and the title names the bar the page is about. The letterhead follows DR-102 and DR-308. The stage banner, name badge, merchandise, email signature and the two other slides are listed under "Outside scope". The lines that rest on what the explainer's bill does are written to the coordinator's provisional default and say "Q15a-5, answered as recommended December 1" in their reason.
6. **The scan (item 6).** Run four times; the last run, made after the rest of these notes were written, is pasted under "Scan output". No run found a listed word or mark in our words. Its hand-read lists led to five fixes: the grade line's "compilation" (W15), two sentences of one length on page 10 (W03), three short sentences in a row on page 3 (W03), the poster's third agenda line repeating the standfirst (W12), and digits under ten in page 8's alt (H06). My own sentence that quoted the banned phrase was reworded so no check trips on it.
7. **The quality bar (brief section 7).** Every headline is broken by sense, with each line counted; the report's page names, kickers and contents agree; section 2 of the words file gives the argument as one line from cover to back cover.

## Explainer pass (2)

Explainer words done (2), 22:25 UTC.

1. **Dates.** P01.6, P01.13, P01.14 and P01.15 date the counts October 1, 2026, the piece's own month ("Reform 101 · October 2026", unchanged), where they said December 1. Each reason says the research lead verified on December 1, 2026 that no state changed type between October 1 and December 1, so the counts held on October 1. The source line keeps "Retrieved December 1, 2026", the day the sources were read, and its qualification now says "as of October 1, 2026".
2. **Louisiana's note,** cut from 254 characters to 105: "Louisiana, multi-party: closed primaries for Congress, its top court, utility regulator and school board." The offices are named in plain words, and the reason gives each one's official name. The specs' notes slot (P01: columns 1 to 7, 56 characters a line) cannot hold four office names, so the note takes one line at the source line's full measure (107 characters), directly above it. That placement is a request to the design director.
3. **The type definitions,** cut from 631 characters to 548 to fit the notes slot's 560. Each keeps the meaning the research lead checked.
4. **Still over its slot:** the source line, at 754 characters against the specs' "Up to 3 lines of 107" (321), since DV15a-15 adds two sources in all their parts after the specs were written. Request to the design director: give the source line the lines it needs at the caption size, or move the explainer's sources to the back face's foot. Cutting a source's parts would break Rule 13.6.

## Explainer pass

Explainer words done, 22:22 UTC.

From the data lead's DV15a-15 and its contract (22:21 UTC) and the research lead's "Added at the fix pass" (22:11 to 22:18 UTC). P01 only; each changed row says "Explainer pass" in its reason.

1. **Counts as of December 1, 2026.** The bars read Closed 9, Partially closed 9, Partially open 4, Open to unaffiliated voters 8, Open 15, Multi-party 5 (P01.17), and the alt says the same (P01.14). The measure line dates them "as of December 1, 2026" (P01.15). The chart's table under P01 changes with them.
2. **Lines that count states.** Block 1 now says eight states ran their primaries this way on December 1, 2026 (P01.6). The title reads "On December 1, 2026, Massachusetts was one of eight states whose primaries were open to unaffiliated voters." (P01.13). Block 3 keeps "the 15 states with open primaries", since Open stays 15, and drops "in April 2024" (P01.10).
3. **Louisiana's note.** A new row above the source line: "Louisiana counts as multi-party: since 2026 it holds closed party primaries only for Congress, its Supreme Court, its Public Service Commission and its Board of Elementary and Secondary Education. Counted by those, open to unaffiliated voters would be 9." It runs past one printed line at the note size, so the design director fits it or I shorten it to the offices alone.
4. **Sources.** The source line names the commission's spreadsheet, New Mexico's Senate Bill 16 (Laws 2025, chapter 54) and Louisiana's Act 1 of the 2024 First Extraordinary Session, each in Rule 13.6's order, then one qualification and Massachusetts's statute (P01.21). The grade line names both kinds: "Documented: state laws, from the Election Assistance Commission's table and two newer laws".
5. **The type definitions.** "Partially open" and "Multi-party" take the research lead's corrected wording; the other four stand as checked. 15a-ED-3 and 15a-ED-4 are settled.

## Fix pass

Words done, 22:10 UTC.

From the creative director's "Faults, ranked" (`work/handoffs/phase-4/20261201_Chat-15a-Creative-Director-Notes.md`), every item tagged "Editor", and the coordinator's three provisional answers. Each changed row says "Fix pass, fault n" or "Provisional, Q15a-n" first in its reason, in the words file.

1. **Fault 1, the label load.** R03's four figure labels go, and one "Illustrative data" ends the rail's evidence line (R03, "Figure rail, label"). R03.21's source line, which points to the brief's own pages, carries none. R06's grade line is one line of 51 characters, and its source line no longer repeats the date.
2. **Fault 2, the poster.** The date drops ", 2026" so its label fits ("Thursday, November 5"). The red band carries no words, and the line beside it carries the ask, so "Save a seat" prints once. The placeholder takes shot list row 4, a resident testifying at a microphone in a hearing room, the act the workshop teaches, framed "About 2:1, cropped from a 3:2 original", with its focal point and light.
3. **Fault 4, the spread.** R07 gains a one-line grade line of R06's form ("From the town's budget for fiscal 2026", 38 characters), so both heads run one row deep, and its source line prints the year once. "The public can take part:" becomes "You can take part:" (18 characters) in both of R06's step notes and its reading guide.
4. **Fault 5, the back cover.** R12.3 takes V5's three-line break, "A country / that answers / to its people.", confirmed; the words are the locked tagline's.
5. **Fault 7, R03.6.** Cut from 261 characters to 186: "Of the 100 units, 40 pay for public hours, the time the service is open. Facilities take 35 and access 25. The amounts show what the town meant to buy, and page 8 asks whether it worked."
6. **Fault 9, placeholders.** R01 and R05 gain "Focal point:" and "Light:" lines from the specs' section 2.3; P06's two lines are mine, for the column the design director adds.
7. **Fault 12, the explainer.** P01.3 reads "Open primaries, explained.", since the piece prints on both sides; block 3's label is "03 The bill" (11 characters); the tracker breaks after "Room A-1.", so the deadline keeps its own line.
8. **Fault 13, the cover.** R01.3 returns to V5's "The Public Record / Research brief", and the cover's numeral prints the issue.
9. **Fault 14, the letterhead.** A foot row adds the tagline beside the lockmark, as V5's L4 lockup carried it, and the editorial commitment stays right-aligned on the same baseline, confirmed.
10. **Fault 15, page 8.** Two big figures, 5 and 4, with their words ("steps on the earlier route", "steps on the route now"), above the cards.
11. **Fault 6, the tent (design, with words).** Both faces carry the poster's place (Q15a-7), and face B speaks to the workshop: "Testifying for the first time?" over "Sign in here / before the workshop starts."
12. **Q15a-8, provisional, the labels.** Pages 1 to 11 carry one label at the kicker line and nothing else; each chart carries "Illustrative data" (pages 3, 6, 7, 8 and 9); page 12 carries none. R11's "What is invented" paragraph now says the label at the head of each page marks the brief as invented. Chapter 25's mixed pieces keep a label beside each invented item. Section 4 of the words file restates the rule, and the A03 row follows it.
13. **Q15a-6, provisional, page 10.** "The council meets on the second Tuesday of each month", and the meeting is "Tuesday, November 10, 2026, 7 p.m.", a Tuesday by my calendar check. 15a-ED-1 closes under this answer.
14. **Q15a-7, provisional, the workshop's place.** Wrenfield Public Library, in our invented town of Wrenfield, Massachusetts (D2-300), with no street address, on the poster and both faces of the tent. 15a-ED-2 closes under this answer.
15. **Rule 13.8 and H.99011.** The number sits in Rule 11.1's range, as the coordinator confirms; no change.

Design-only faults (3, 6's sizes, 8, 10, 11, 16, 17, 18) and the design parts of 1, 2, 4, 5, 9, 12, 13 and 15 are the design director's.

## Requests

- **DD-1, to the design director and the data lead:** draw the public's two chances to take part as notes inside steps 2 and 3 of page 6's process explainer, so the route keeps the four numbered steps pages 3 and 8 count (DV15a-5 places the public "as steps of their own", which would make six). The icon named "Committee hearing" leaves with the other icons.
- **DD-2, to the design director:** settled by the creative director's fault 2 (1,536 by 720 pt, cropped from a 3:2 original).
- **DD-4, to the design director:** a column for P06's photograph in the specs' section 2.3 (fault 2, item 5); the placeholder's focal point and light lines are mine until it exists.
- **DD-5, to the design director:** P01's Louisiana note runs one line at the source line's full measure (105 of 107 characters), and P01's source line needs about 8 lines of 107 where the specs give 3 (explainer pass (2), item 4).
- **To chat 15:** this file writes apostrophes and quotation marks straight; the pages set them typographic (D3-1595).
- **DD-3, to the design director:** confirm each page's alt (words file, 6.3) against the final layouts, and whether the cover and back cover drop the running foot and folio, as our words do.
- **RL-1, to the research lead:** check my six one-line glosses of the primary types (P01, notes) against the Election Assistance Commission's own definitions page; the spreadsheet holds none.
- **RL-2, to the research lead:** whether any state changed its primary type after April 2024 (DV15a-11 names Louisiana), before the explainer prints in October 2026.
- **DV-1, to the data lead:** the summary's rail carries a label beside each figure (Q15a-1, and your DV15a-1, item 8), where DV15a-4 allows one at the rail's head.
- **To the main session:** when Dustin answers Q15a-5, the eleven rows marked "Q15a-5, answered as recommended December 1" change together (words file, section 10, row 11). Items 15a-ED-1 and 15a-ED-2 below are for Dustin.

## Not fixed

| Code | Source | Where | What is wrong | Suggested fix | Why not made | Status |
|---|---|---|---|---|---|---|
| 15a-ED-1 | My calendar check, confirmed by the research lead's | R10, the meeting date | November 3, 2026, the first Tuesday, is also the general election day, the Tuesday after the first Monday. A civic brief that sends readers to a council meeting on election night may read as careless | Keep V5's rule and the date (our words), or change the rule to the second Tuesday, November 10, 2026 | V5's "first Tuesday" is the report's own fact, and Q15a-1 keeps the worked example; it is Dustin's call | Answered as recommended, December 1 (Q15a-6): second Tuesday, November 10, 2026 |
| 15a-ED-2 | Q-01's accepted default, Rule 13.8 | P06, the venue | The real Melrose Public Library hosts an invented workshop | Keep the library with its checked address and label the workshop (our words, Q-01's default), or move it to Alder County Library, a place name we keep for examples | Q-01's answer settles it as written; I raise the other choice because a poster's picture travels | Answered as recommended, December 1 (Q15a-7): Wrenfield Public Library |
| 15a-ED-3 | DV15a-11 | P01, notes | The six type glosses are mine, unchecked against the commission's definitions | RL-1 | The spreadsheet holds no definitions | Settled at the explainer pass: checked by the research lead, two lines reworded |
| 15a-ED-4 | DV15a-11 | P01, block 1, chart and source line | The counts are dated April 2024 for an explainer dated October 2026 | RL-2 | Needs a check of each state's law since April 2024 | Settled at the explainer pass: counts as of December 1, 2026 (DV15a-15) |
| 15a-ED-5 | Coordinator, about 21:00 UTC | P01 to P04, eleven rows | What the explainer's bill does rested on a provisional default | Dustin's answer to Q15a-5 | Dustin answered as recommended, December 1 | Closed: the words stand |
| 15a-ED-6 | AL15a-1 | Words file, 6.3 | The alts describe V5's layouts, and the specs may move parts | DD-3 | The specs were not written when I wrote the alts | Waits on the design director |

## Tested

All scripts are in `/tmp/claude-0/-home-user-Dustin-s-Command-Center/c84eb5c8-0382-5543-85b1-cf4212ae6b19/scratchpad/c15a/editor/` and ran with `python3 -I`.

- `extract_words.py` over V5's copy: 12 pages, 16 print and merchandise figures, the dialog and the twelve page buttons. It found the four captions and the tracker line the shared extract missed.
- `build_words.py`: the V5 column of every table is copied from that extract; after the fix pass, 208 report rows, 94 rows for chapter 25, 244 edited elements.
- `fill_counts.py`: every character count in the reader's words, the page names and the alts recomputed from the words in the same row (the counts in the page and piece tables are computed by `build_words.py`).
- `verify_quotes.py`, output in `verify_quotes_out.txt`: 26 of 26 quoted phrases found word for word in their sources (chapter 02's W01, W08, W12 and W15; S04's title, grade line, measure line, source line and alt; chapter 16's shot list rows 3, 5 and 11 and the placeholder words; the atlas's guided story sentence and part name; the glossary's flow and stock; Rule 18.11's hint; Rule 18.21's end line; the three locked lines in Master Brief section 3), and each phrase we print appears in our words.
- `check_dr100_locked.py`, output in `check_dr100_locked_out.txt`: no disclosure, affiliation, campaign or founder wording on V5's twelve pages or ours; no reform named on either; page 12's tagline, reader promise and pillars, the letterhead's commitment and the slide cover's tagline exact.
- `read_eac.py` over the research lead's download of the commission's spreadsheet: 50 states; Closed 10, Partially Closed 9, Partially Open 4, Open to Unaffiliated 7 (Massachusetts among them), Open 15, Multi-Party 5, as the research lead and the data lead counted.
- `read_eac.py` again at the explainer pass, with New Mexico moved to Open to Unaffiliated (Louisiana kept as Multi-Party): Closed 9, Partially Closed 9, Partially Open 4, Open to Unaffiliated 8, Open 15, Multi-Party 5, matching the data lead's contract; output in `eac_count_dec1.txt`.
- Python's `calendar`: the weekdays in "Facts", and November 10, 2026, a Tuesday.
- `fix_pieces.py` and the Q15a-8 transform at the end of `words_data.py`, applied once and read back: one label on each of pages 1 to 11, none on page 12, "Illustrative data" on the five charts; counted by script.
- After the fix pass: `verify_quotes.py` again, 26 of 26 sources and every phrase present in our words (row 4's shot replacing row 11's); `check_dr100_locked.py` again, all clear; R03.6 at 186 characters, R06's grade line at 51, R07's at 38, P01's block 3 label at 11, each counted by script.
- `scan_words.py`, four times before the fix pass and once after it; the last output is pasted below.
- A full read of every table in the words file against V5's pictures for pages 08 and 10, and of every row I wrote.

## Not tested

- How the words sound read aloud, and whether each fits its slot at the design director's sizes; the character counts are for that check.
- The commission's definitions of the six primary types, and any change to a state's type after April 2024 (RL-1, RL-2).
- The reader's words in a working reader at 1440, 1024, 390 and 360 px, or with a screen reader; nothing is built in this chat.
- Whether A03's renderer can set a label inside a paragraph.
- No script can rule out a rhetorical triplet, a landing line or a setup and payoff; I read for them, helped by the scan's list of three-item lists.

## Scan output

`scan_words.py` after the explainer's second pass, over the 301 elements of our words (Part A) and over this file and the words file whole (Part B). Part A's listed checks must read 0; its "read by hand" lists are what I read for W15, W12, W03 and H06. This run found nothing to fix: "utility" is a match on its ending, and the note's list of offices has the four items the facts hold.

```
Run 22:25:10 UTC
=== Part A: our words, 301 elements
-- em dash: 0
-- en dash: 0
-- hyphen as minus: 0
-- filler (W17, CLAUDE.md): 0
-- corporate verb (W18, CLAUDE.md): 0
-- hedge (W16): 0
-- inflated adjective (W20): 0
-- rhetorical crutch (W05): 0
-- performed enthusiasm (W19): 0
-- corrective negation (W09): 0
-- setup colon (W06): 0
-- run of negatives (W11): 0
-- numeric date (H05): 0
-- studio wording (H11): 0
-- party color words (H10): 0
-- nominalization, read by hand (W15): 41
   R02 Headline: "question"
   R02 Entry, page 5: "question"
   R02 Note under the table: "question"
   R03 Headline: "question"
   R03 Paragraph: "question"
   R03 Paragraph: "question"
   R03 Figure 3 words: "question"
   R05 Page name, read aloud: "question"
   R05 Kicker: "question"
   R05 Paragraph: "question"
   R05 Paragraph: "evidence"
   R05 Paragraph: "question"
   R06 Step 1: "question"
   R06 Step 2: "question"
   R06 Step 3: "question"
   R06 Step 3: "evidence"
   R08 Intro: "question"
   R10 Headline: "question"
   R10 Subhead: "question"
   R11 Paragraph: "quantity"
   P01 Block 2: "election"
   P01 Note on Louisiana: "utility"
   P01 Source line: "elections"
   P01 Your move: "oathandaction"
   P01 Foot address: "oathandaction"
   P02 Masthead block: "oathandaction"
   P04 Body: "election"
   P05 Measure line: "elections"
   P05 Source line: "statements"
   P06 Line: "oathandaction"
   6.1 reader: "question"
   6.2 names: "question"
   6.3 alts: "evidence"
   7 A03: "question"
   7 A03: "question"
   7 A03: "question"
   7 A03: "question"
   7 A03: "question"
   7 A03: "question"
   7 A03: "completions"
   P05 fallback: "election"
-- three-item list, read by hand (W12): 36
   R01 Photograph placeholder: "meeting in a school cafeteria, with folding tables and paper"
   R01 Photograph placeholder: "agendas, and the board and the"
   R01 Photograph placeholder: "what, where and when"
   R03 Figure rail, source line: "pages 6, 7 and 9"
   R05 Photograph placeholder: "available light from the lamp, with the hands in frame and the"
   R05 Photograph placeholder: "what, where and when"
   R08 Source line: "section 3, before and after"
   R10 Paragraph: "After the meeting, read the published decision and see"
   R11 Source 4: "Counter log, visits per open hour and residents"
   R11 Source 4: "served, fiscal 2025 and 2026"
   R11 Paragraph: "person, date and source"
   P01 Standfirst: "What the rule says, who it leaves out and how"
   P01 Chart, read aloud: "Massachusetts among them, open 15 and multi"
   P01 Note on Louisiana: "its top court, utility regulator and school"
   P01 Source line: "secondary source compiling state laws, Primary Types and Laws"
   P01 Source line: "count from the commission's table, with New Mexico and Louisiana"
   P05 Chart, read aloud: "by age group, in 2020 and 2024"
   P05 Measure line: "by age group, 2020 and 2024"
   P05 Source line: "Census Bureau, Current Population Survey Voting and Registration"
   P05 Source line: "1, reported voting by age, and Table"
   P05 Source line: "the Source and Accuracy statements, November 2020 and 2024"
   P06 Standfirst: "what to say, how long you get and where"
   P06 Photograph placeholder: "what, where and when"
   6.1 reader: "Wide screens show facing pages, as the printed booklet opens, and narrow"
   6.3 alts: "Every figure, place and person"
   6.3 alts: "of pages 3 to 11, each with its topic icon and number"
   6.3 alts: "40, 4 and 20"
   6.3 alts: "quote from an Illustrative resident, two short sections and a"
   6.3 alts: "numbered steps in a column, each with its owner and an"
   6.3 alts: "the route now of four, each listing its steps and who"
   6.3 alts: "council meeting with its date, time and room"
   6.3 alts: "11 of Research brief 01, sources and methods"
   6.3 alts: "four records and their sources, two short sections and the"
   6.3 alts: "our tagline set large, our reader promise and the"
   7 A03: "headed Where the money goes, Who decides and Why"
   7 A03: "100 units for the service, 40 units for public hours and 4"
-- digit under ten in a sentence, read by hand (H06): 113
   R01 Page name, read aloud: "1"
   R01 Photograph placeholder: "3"
   R02 Page name, read aloud: "2"
   R02 Page number: "3"
   R02 Page number: "4"
   R02 Page number: "5"
   R02 Page number: "6"
   R02 Page number: "7"
   R02 Page number: "8"
   R02 Page number: "9"
   R02 Running foot and folio: "2"
   R03 Page name, read aloud: "3"
   R03 Paragraph: "8"
   R03 Figure 1 words: "7"
   R03 Figure 2 words: "7"
   R03 Figure 3: "4"
   R03 Figure 3 words: "6"
   R03 Figure 4 words: "9"
   R03 Figure rail, source line: "7"
   R03 Figure rail, source line: "9"
   R03 Running foot and folio: "3"
   R04 Page name, read aloud: "4"
   R04 Running foot and folio: "4"
   R05 Page name, read aloud: "5"
   R05 Photograph placeholder: "5"
   R05 Running foot and folio: "5"
   R06 Page name, read aloud: "6"
   R06 Reading guide: "2"
   R06 Step 1, name: "1"
   R06 Step 2, name: "2"
   R06 Step 3, name: "3"
   R06 Step 4, name: "4"
   R06 Running foot and folio: "6"
   R07 Page name, read aloud: "7"
   R07 Running foot and folio: "7"
   R08 Page name, read aloud: "8"
   R08 Big figure 1: "5"
   R08 Big figure 2: "4"
   R08 Card 1, value: "5"
   R08 Card 1, value: "1"
   R08 Card 1, value: "2"
   R08 Card 1, value: "3"
   R08 Card 1, value: "4"
   R08 Card 1, value: "5"
   R08 Card 2, value: "4"
   R08 Card 2, note under the value: "6"
   R08 Card 2, value: "1"
   R08 Card 2, value: "2"
   R08 Card 2, value: "3"
   R08 Card 2, value: "4"
   R08 Running foot and folio: "8"
   R09 Page name, read aloud: "9"
   R09 Running foot and folio: "9"
   R10 Meeting date: "7"
   P01 Bar labels and values: "9"
   P01 Bar labels and values: "9"
   P01 Bar labels and values: "4"
   P01 Bar labels and values: "8"
   P01 Bar labels and values: "5"
   P01 Source line: "1"
   P01 Tracker: "2"
   P05 Source line: "1"
   P05 Source line: "6"
   P05 Foot: "5"
   P06 Photograph placeholder: "4"
   P06 Date: "5"
   P06 Time: "8"
   P06 Agenda time 2: "7"
   6.1 reader: "3"
   6.1 reader: "2"
   6.1 reader: "3"
   6.1 reader: "1"
   6.1 reader: "3"
   6.1 reader: "3"
   6.1 reader: "3"
   6.1 reader: "2"
   6.1 reader: "3"
   6.1 reader: "3"
   6.1 reader: "2"
   6.1 reader: "3"
   6.1 reader: "3"
   6.1 reader: "1"
   6.1 reader: "1"
   6.1 reader: "1"
   6.1 reader: "2"
   6.1 reader: "3"
   6.1 reader: "4"
   6.1 reader: "5"
   6.1 reader: "6"
   6.1 reader: "7"
   6.1 reader: "8"
   6.1 reader: "9"
   6.3 alts: "1"
   6.3 alts: "2"
   6.3 alts: "3"
   6.3 alts: "3"
   6.3 alts: "4"
   6.3 alts: "4"
   6.3 alts: "5"
   6.3 alts: "6"
   6.3 alts: "7"
   6.3 alts: "8"
   6.3 alts: "9"
   7 A03: "8"
   7 A03: "7"
   7 A03: "7"
   7 A03: "4"
   7 A03: "6"
   7 A03: "4"
   7 A03: "3"
   7 A03: "4"
   7 A03: "7"
   7 A03: "1"
-- parallel run of three sentence openings (W13): 0 []
-- sentence lengths in words, elements of two or more sentences (W03):
   R01 Photograph placeholder: [27, 32, 6, 14]
   R03 Intro: [22, 17]
   R03 Paragraph: [15, 6, 16]
   R03 Paragraph: [16, 18]
   R03 Paragraph: [20, 12]
   R05 Paragraph: [17, 12]
   R05 Paragraph: [29, 10]
   R05 Photograph placeholder: [31, 32, 6, 14]
   R06 Reading guide: [11, 9]
   R07 Reading guide: [11, 12]
   R08 Paragraph: [22, 18]
   R09 Intro: [11, 8]
   R09 Notes: [13, 15, 22]
   R10 Paragraph: [9, 21]
   R10 Paragraph: [17, 10]
   R10 Paragraph: [15, 16]
   R10 Meeting place and step: [4, 5, 5]
   R11 Source 4: [13, 10]
   R11 Paragraph: [13, 18]
   R11 Paragraph: [29, 16]
   P01 Block 1: [27, 11]
   P01 Block 2: [13, 12]
   P01 Block 3: [22, 15]
   P01 Reading guide: [22, 6, 12]
   P01 Notes, what each type means: [9, 12, 19, 20, 7, 21]
   P01 Source line: [2, 19, 4, 18, 4, 26, 4, 34, 4, 1, 5]
   P01 Tracker: [16, 3, 7]
   P01 Your move: [14, 5]
   P02 Paragraph: [10, 13, 22]
   P04 Body: [21, 22]
   P05 Chart, read aloud: [17, 37]
   P05 Source line: [2, 30, 6, 24]
   P06 Photograph placeholder: [29, 33, 8, 14]
   P06 Agenda time 1: [2, 4]
   P06 Agenda time 2: [2, 3]
   P06 Agenda 2: [4, 17, 4]
   P06 Agenda time 3: [2, 3]
   6.1 reader: [9, 19]
   6.1 reader: [7, 6]
   6.1 reader: [4, 9]
=== Part B: the whole words file and the notes, our prose and quotations together
20261201_Chapter-24-25-Words.md: em dash 0, en dash 0, studio wording 0
   filler (W17, CLAUDE.md): 0
   corporate verb (W18, CLAUDE.md): 0
20261201_Chat-15a-Editor-Notes.md: em dash 0, en dash 0, studio wording 0
   filler (W17, CLAUDE.md): 0
   corporate verb (W18, CLAUDE.md): 0
LISTED HITS IN OUR WORDS: 0
```
