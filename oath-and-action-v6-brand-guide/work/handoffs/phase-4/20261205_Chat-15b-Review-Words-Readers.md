# Chat 15b review: words and readers (CE, DF, RP)

Written December 5, 2026 by the words and readers reader (role file `.claude/agents/oa-editor.md`), from 03:58 to 04:12 UTC. I read words from the built outputs: `24-reports.json` and `25-print.json`, the two words modules, `pdftotext` and `pypdf` on the reading PDFs, python-pptx on the `.pptx`, and the proofs at true size and at 55 percent for spreads. I edited no file but this one.

The reader panel in section 4 is simulated. No real person read these pages, and every panel finding is untested with real people (DR-202).

## 1. Score

**3 of 5.** The words are clean by script (no em or en dash, no filler, no corporate verb, no straight quote, every locked line exact, an Illustrative label on every invented page and piece), but neither chapter explains its print terms at first use, five alts describe things their proofs do not show, and Rule 25.6 states a title form its own demonstration does not use.

## 2. Must fix

**CE-1. Print terms used with no explanation at first use (house rule H02).**
- Where: chapters 24 and 25; `phase4_ch24_words.py` (`W['intro']`, `R['24.1']`, `R['24.2']`, `R['24.3']`, `R['24.4']`, `R['24.12']`, `R['24.13']`) and `phase4_ch25_words.py` (`W['intro']`, `R['25.2']`, `R['25.5']`, `R['25.9']`).
- What is wrong: most of these terms appear first in chapter 24 or 25 (trim, full bleed and tagged PDF appear earlier in passing), a search of all 26 chapter files finds no definition of any of them, and neither chapter says what they mean: bleed and trim ("with 9 pt of bleed on every side", Rule 24.1), the live line, spread ("the record sits at the center spread", the opener caption), verso and recto ("A verso and a recto with the grid drawn over them", Rule 24.1's caption), baseline grid (Rule 24.2), saddle stitching (Rule 24.12's Lengths), creep and shingles ("which the printer shingles", Rule 24.1's Creep), imposes (Rule 24.13), CMYK, four-color process, GRACoL 2013 uncoated profile, output intent, PDF/X-4, Type 3, tagged PDF, PDF/UA (Rules 24.13 and 25.9), relative colorimetric intent and black point compensation (Rule 25.2), overprint (Rule 24.13's Ink, Rule 25.9), preflight (Rule 24.13's builder, Rule 25.9), speaker notes (Rule 25.5), and "the head and foot" (Rule 24.12), which the pages print as a running foot with the folio and which neither chapter names or explains. Approved chapters define a term in a short phrase beside it, as chapter 22 writes "merge fields, the slots a sending service fills in for each reader".
- Fix: add a defining phrase at each first use, in the guide's own appositive form. Proposed words: "bleed, ink that runs past the edge so no white shows once the sheet is cut"; "the trim, the edge where the printer cuts"; "the live line, 36 pt inside the trim, past which no word sits"; "a spread, the two pages a reader sees at once"; "a verso, the left-hand page, and a recto, the right-hand page"; "the baseline, the line the letters sit on"; "saddle stitching, staples through the fold"; "creep, the way inner sheets push their edges outward once folded; the printer shingles, moving each page inward to make up for it"; "imposes, arranges the pages on each press sheet so they fall in order once folded"; "CMYK, the four process inks, cyan, magenta, yellow and black"; "a profile, a file that predicts how a color prints on one kind of paper and press"; "the output intent, the profile a press file names as its target"; "PDF/X-4, the ISO standard for files sent to press"; "a tagged PDF, one whose text carries the structure a screen reader follows"; "PDF/UA, the ISO standard for accessible PDF files"; "overprint, print on top of the inks below"; "preflight, a check of a file against the printer's list"; "Type 3, a font form that stores letters as drawings a printer cannot treat as type"; "the speaker notes, the text under a slide that the presenter reads and a screen reader reaches"; "the running foot, the line at each page's foot with the folio, its page number, and the brief's name". Rule 25.2's intent terms can go into a spec row: "Relative colorimetric, with black point compensation: the conversion that keeps in-range colors exact and keeps the darkest black".
- Owner: the editor.

**CE-2. Five alts describe what their proofs do not show (ED15-3, and one in chapter 25).**
- Where: `phase4_ch24_words.py` `_ALTS['household']`, `['reading_key']`, `['revised_route']`, `['timeline']`; `phase4_ch25_words.py` `PIECES['P05']['alt']`.
- What is wrong, each against its proof:
  - Page 6: "the steps from 100 units of income to 20 left over". The proof draws three bars, Housing 35, Other costs 45 and Left over 20, the last one dark.
  - Page 9: "the four evidence labels with what each means". The proof prints three labels with their glosses (Finding, Association, Estimate); Illustration appears only as the sample chart's chip, with no gloss.
  - Page 12: "each listing its steps and who acts, then a closing section". The proof has no closing section; it ends on the source line.
  - Page 13: "seven dated steps from December 2025 to January 2027 ... and the dates after this brief marked as scheduled". The proof draws six numbered dates and marks neither this brief's date nor any date as scheduled.
  - A47's data slide: "the title The gap in reported voting between citizens 18 to 24 and 65 and over grew to 27 points." The slide's title is "The age gap in reported voting grew." (D4-1157). That chart title opens the speaker notes, not the slide.
- Fix: page 6, "the figure 20 set large and three bars, housing 35 units, other costs 45 and left over 20, the last one dark, with a table of the month and two definitions in the margin". Page 9, "the three other evidence labels with what each means" (or keep "four" once CE-6 prints Illustration's gloss). Page 12, cut "then a closing section" and add "with a note under each count". Page 13, "six dated steps from December 2025 to January 2027, each with who acts, the council meeting of November 10, 2026 among them, and a note that dates after October 26, 2026 are scheduled". P05, "the title The age gap in reported voting grew.". Then reread pages 2, 5, 16 and 17's alts (each leaves out a part the proof shows, listed in section 4, place 1).
- Owner: the editor.

**CE-3. Page 3's first head leaves "free" alone and reads as the reverse of the finding (15-CD-1).**
- Where: page 3, `phase4_ch24_words.py` `_PAGES['summary']['findings'][0]['head']`; the proof and the reading PDF both break "Open while Maria T. is / free".
- What is wrong: "Open while Maria T. is free" stands alone in bold under the figure. Read without the "0" above it, the head says the service is open while she is free, which is the opposite of what page 7 finds. A simulated reporter in section 4 read it that way first.
- Fix: keep the words and break by sense: `'Open while Maria T. is free'`, so the head sets as "Open while / Maria T. is free" and the figure, "0 hours a week", carries the "none". Break the third head by sense the same way: `'At public comment on November 10'` sets as "At public comment / on November 10". The renderer's `tx()` takes no list, so no-break spaces are the editor's means; Engineer R confirms on the rebuilt proof that each head holds two lines.
- Owner: the editor; Engineer R reads the rebuilt page 3.

**DF-1. Rule 25.6 says a data slide's title takes two lines; its demonstration takes one.**
- Where: Rule 25.6, `phase4_ch25_words.py` `R['25.6']` (the rule, the spec "Title: Two lines, stating the finding" and `correct_alt` "a two-line title"); A47's data slide.
- What is wrong: "Its title takes two lines and states the finding." The slide shows one line of 36 characters, "The age gap in reported voting grew.", by D4-1157, with S04's whole title in the speaker notes. A producer following the rule writes a title the guide's own slide does not use.
- Fix: rule, "Its title states the finding in one line of 38 characters or fewer at 72 px, and the chart's own title opens the speaker notes."; spec, "One line, stating the finding; the chart's title in the notes"; `correct_alt`, "a one-line title". Rule 25.6's "the area's width divided by 2.8" also needs the area named (the design director's figure; I could not tell which area it means).
- Owner: the editor, with the design director for the area's name.

## 3. Should fix

**CE-4. Page 9 never explains Illustration, the label every chart in the brief carries.** Page 9, `report-page.mjs` (the band draws "the three other labels"); `phase4_ch24_words.py` `_PAGES['reading_key']['labels']` and `labels_head`. The words "Illustration: Invented values that show how something works" and "Every chart opens on one of four labels." are written and never printed, so a reader meets ILLUSTRATION on pages 3, 6, 7, 9, 10, 11 and 13 and the key that teaches labels skips it. Fix: print Illustration's gloss beside the sample chart's evidence line (part 1's rail entry can read "1 Evidence line its kind and its record; Illustration: invented values"), or draw all four in the band. Owner: the design director and Engineer R; the editor fits the words.

**CE-5. "Stock" on page 6 stops a resident, and its definition is a fragment.** Page 6, `_PAGES['household']`: "what it saves adds to a stock" and the rail's "Stock: Built up over time." A newcomer reads "stock" as shares. The atlas glossary reads "An amount built up over time, such as wealth, debt, local news outlets or safe seats." Fix: intro, "Each month 100 units flow into Maria T.'s household, and what it saves adds to her savings, a stock."; rail, "An amount built up over time, such as savings." (two rail lines; the design director confirms the rail ends by 693). Owner: the editor.

**CE-6. Page 13 names a date no page prints.** Page 13, `_PAGES['timeline']['notes']`: "Dates after October 26, 2026 are scheduled". The brief is dated "October 2026" everywhere a reader looks, and the timeline's "We publish this brief" event is in the words but not drawn. Fix: "Dates after this brief's date, October 26, 2026, are scheduled, and the council can move any of them." Draw the event if the chart can hold it. Owner: the editor; Engineer P for the chart spec if the event is drawn.

**CE-7. Page 11 says one thing twice.** Page 11, `_PAGES['budget']`: the notes read "How much a town sets aside for a service does not, by itself, show how good the service is." and the section under them opens "The units can't show whether residents can use the hours the money buys." Fix: give the notes a fact of their own, "Each unit is one percent of the dollars in table 4, so the bars compare shares of one budget." Owner: the editor.

**CE-8. Pages 18 and 19 repeat a sentence across one spread.** Page 18's "What is invented" and page 19's "How we made it" both say "Every figure, place, person, date and source in [this brief / it] is invented to show how a brief works, and the label at the head of each page says so." Fix: keep it on page 18; page 19 reads "Research brief 01 is an issue of The Public Record, our series that follows a decision through its record. Oath & Action wrote and designed it as a worked example, and page 18 says what is invented." Owner: the editor.

**CE-9. "A table beside each chart" is claimed and not shown.** Page 18's Method says "a table beside each chart gives its values as text"; Rule 24.9 lists "a table" in every chart's anatomy; Rule 25.3 says the explainer's back carries a "table". Page 7's hour grid has no table on the proof (its table and its reading guide are written in `_PAGES['day']` and not drawn), page 13's timeline has none, and the explainer's back draws values on the bars and no table. Fix: draw page 7's table and reading guide, which the words already hold, or say where the table lives ("the values print on the bars or in a table beside them"). Owner: the design director and Engineer R for page 7, Engineer P for A45; the editor for the claim's words.

**CE-10. The explainer's dated count reads as a primary held on December 1, and its tracker uses a word Rule 13.10 keeps for routes.** A45 front, `PIECES['P01']['front']`: block 01, "Eight states ran their primaries this way on December 1, 2026."; the tracker, "Checked December 1, 2026". Rule 13.10 sets "As of" and the date before a status, and "Checked" for a route. Fix: "As of December 1, 2026, eight states ran their primaries this way."; tracker, "As of December 1, 2026". Owner: the editor.

**CE-11. The explainer's step names no place.** A45 front, `your_move.action`: "Send testimony by December 14". Rule 24.11 and Rule 01.22 give a step its place. Fix: "Send written testimony to the committee by December 14". Owner: the editor.

**CE-12. "School board" in the Louisiana note reads as a local board.** A45 back, `louisiana_note`: "closed primaries for Congress, its top court, utility regulator and school board." As I know Act 1 of the 2024 First Extraordinary Session, it covers the state Board of Elementary and Secondary Education; I did not read the source. Fix, once the evidence reader confirms: "its top court, utility regulator and state school board". Owner: the editor.

**CE-13. An invented claim in Dustin's signed letter carries no label (house rule H03).** A46, `PIECES['P02']['paragraphs'][1]`: "Several of our readers plan to testify in person, some for the first time." The chair, the bill and the hearing are labeled; this sentence states an invented fact about our readers over Dustin's real name. Fix: cut the sentence. Owner: the editor.

**CE-14. Two names the brief never explains.** Page 11's bars "Facilities" and "Access" say nothing of what they buy, and "the council office" (pages 5, 10, 12 and 17) sits beside "the town clerk" with no word on how they differ. Fix: page 11's rail adds one line on what Access buys in the invented record (the editor writes it; the data lead's file holds the record), and page 10's first mention reads "the council office, the staff who publish its decisions". Owner: the editor.

**CE-15. The tent's arrivals face confuses.** A49 face A, `face_a.message`: "Find your hearing on the sign-in list." A newcomer at a workshop does not know a sign-in list is sorted by hearing. Fix: "Sign in beside the hearing you plan to speak at." if it fits the 90 pt message; otherwise "Sign in by your hearing's name." Owner: the editor.

**DF-2. Chapters 24 and 25 print internal codes and studio roles that no approved chapter prints (house rule H11).** Chapter 24 prints six codes and chapter 25 eleven (DR-403, DV15-2, DV15-7, DV15a-10, DR-102, DR-308, DR-356, DR-357, DR-373, DR-64, AL15a-8, AL15a-10, AL15a-13, DV15a-12), and both name "the data lead", "the accessibility lead", "the creative director" and "the studio". Chapters 01 to 23 and 26 print none of these codes; chapter 22 writes "the avatar our founder and editor approved on November 7, 2026". Also Rule 24.3's spec uses L3 and L6 bare before Rules 24.5 and 24.12 name them. Fix: each basis line names the decision in words with its date ("our founder and editor's answer of December 5, 2026, on print type"; "our data lead's ruling of December 5, 2026, on the budget page's bar"); "before either leaves the studio" becomes "before either goes to the printer or online"; Rule 24.3's spec reads "L3, the print masthead, on the cover and L6, our editorial signature, on page 19". Owner: the editor.

**DF-3. One thing goes by several names inside chapter 24.** "Report" and "brief" alternate for the same object (the instruction "Build a report", Rule 24.1's "A report is read open", Rule 24.4's "A brief of 16 pages or more"). Page 3 is "Key findings" on the page and in Rule 24.6's title, and "the summary" in Rules 24.6 and 24.10's failure captions and Rule 24.6's spec. Rule 24.4 sets "two figures at 198 pt on each of the case study spread, the figure spread and the meeting's page": no page is called by those names, page 12 is one page and no spread, and page 16 carries one 198 pt figure (page 17's "12" measures about 99 pt on the proof). The opener caption says "four dark pages turn its three parts", where the fourth is the back cover. Governing: Rule 01.21 makes Report the content label, and the contents page names the pages. Fix: the intro adds "A research brief is our numbered study, the longest form of a Report (Rule 01.21)", and the rules say "brief" after it; "key findings" throughout; Rule 24.4 reads "two figures at 198 pt on pages 6 and 7, two on page 12 and the date on page 16"; the caption reads "three dark pages open its three parts and a fourth closes it". Owner: the editor.

**DF-4. Rule 25.5 promises embedded fonts that the guide's own `.pptx` does not have.** Rule 25.5's File spec: "A .pptx with live text, titles in their placeholders, speaker notes and embedded fonts". The shipped deck names its fonts and embeds none (EP15-4, open for Phase 5). Fix: the builder line adds "Embed the fonts when you save in PowerPoint; python-pptx cannot." until EP15-4 closes. Owner: the editor; the production reader owns EP15-4.

**DF-5. Small words that weaken a rule.**
- Rule 25.9's failure caption claims more than the record: "its type prints without hinting". Hinting shapes type on screens. Fix: end at "so a printer's preflight rejects it."
- Rule 25.8 calls the faces "the face toward the room" and "the face toward arrivals" in its rule, and "face A" and "face B" in its caption with no link. Fix: "face A, toward arrivals, ... face B, toward the room".
- Rule 24.11's why sets the promise as "...to take part.”, ends on the step". Fix: "Our reader promise ends on taking part, so the brief gives the step a page of its own: “We explain how a decision is made and give you a practical way to take part.”"
- Rule 25.5: "13.333 by 7.5 in in the .pptx". Fix: "13.333 by 7.5 inches in the .pptx file".
- The P04 alt calls the slide's body "two sentences on why the primary decides the seat in Massachusetts"; the first sentence is about most districts. Fix: "a sentence on why the primary decides the seat in most districts and one on Massachusetts's rule".
- Page 9's head "The record shows what its label allows." stopped two simulated readers. Fix: "A chart's label says how much its record can show."
- Page 16's list item "The measure you want answered". Fix: "The figure you want the council to give, such as visits per open hour in fiscal 2025 and 2026."
- Owner: the editor.

**RP-1. Three framings a reader who favors the current primary rule would call one-sided (for the evidence and balance reader to rule).** The explainer's block 02 and the deck's section are headed "Who it leaves out", which states the rule's cost and gives no stated purpose; the poster's agenda tells a witness to "Name the rule and where it falls short", which assumes it does; and the data slide sets S04, reported voting in the November general elections by age, under "02 Who it leaves out" in a deck on primaries, which suggests the primary rule drives the age gap. My recommendation, with no balance manufactured: block 02 adds the record's own purpose in one clause ("The rule lets each party's enrolled members choose its nominee."); the poster reads "Name the rule and say how it affects you before you ask the committee for what you want."; the data slide's notes add "The chart counts voting in the November general elections of 2020 and 2024; primaries are outside it." Owner: the evidence and balance reader rules; the editor writes.

**CE-16. The reading PDF lowercases a word in two headers.** The cover's kicker reads "Report · The Public record" to a screen reader and in copied text (ActualText "(record)"), and page 18's table head reads "record". The sound is the same; a copy is wrong. Owner: Engineer P (`tools/pdf_tags.py`) with Engineer R.

## 4. The named places

1. **ED15-3 and 15-CD-1.** ED15-3 is confirmed and sharpened: of the twenty page alts, pages 6, 9, 12 and 13 are wrong (CE-2); pages 2, 5, 16 and 17 leave out a part the proof shows (page 2 the Key findings entry and the back pages; page 5 the three heads; page 16 the card's label "Town council meeting"; page 17 the large date, 12 January 2027); the other twelve match. Chapter 25's P05 alt names a stale title (CE-2), and P04's is loose (DF-5). 15-CD-1 is confirmed with a fix in words alone (CE-3); the head also misreads, which the register did not say.
4. **The Illustrative label.** Every page of the brief carries one label at its kicker line, and every chart "Illustrative data", by DR-360's form. Block 03 of the explainer's front sits under one label (D4-1159). The labels on the explainer, slides, poster, tent and letterhead stand beside each invented bill, date, place and web address, and slide 1's notes read "H.99011 (Illustrative)". One miss: the letterhead's sentence on our readers (CE-13). I found no real agency, place or law stated as fact inside an invented record; the explainer cites M.G.L. c. 53 beside the invented H.99011, each labeled for what it is.
5. **Balance (the simulated left and right readers).** The brief reads fair from both sides: the clerk's reason for the March 2026 change is given as the invented record holds it (page 13's note), and the council and the clerk act in plain verbs with no blame. The explainer and its slides lean toward the bill's case in three framings (RP-1), for the evidence and balance reader to rule.
14. **Weight.** From the words side: words the modules hold and the pages do not draw (page 7's reading guide and table, page 9's fourth gloss, page 13's "This brief" event, page 3's rail title) do not reach the guide page; I searched the page of record for each and found none. I found no plate carrying words a reader never meets.

### The simulated reader panel (DR-202: simulated, untested with real people)

Each simulated reader read the twenty proofs, the explainer's two faces, slide 3 and the poster. "Said" is the reader's voice as I simulated it; "I conclude" is mine.

- **A resident who has never been to a town meeting, with the printed brief.** Said: "I know where to go, when to sign in, how long I get and what to bring, and that I can send my question by Monday, November 9 if I can't come. I didn't follow why the money is in units, or what Access is. On page 9 I lost the thread." Stopped at: "stock" (page 6). I conclude: CE-5, CE-14 and DF-5's page 9 head.
- **A high school civics teacher, with the explainer.** Said: "The back's six definitions are the lesson, and Massachusetts as one of eight is a fact a class can check. My students would ask where to send testimony and whether primaries were held on December 1." Stopped at: "M.G.L. c. 53, §§ 37 and 38". I conclude: CE-10, CE-11, and a Should for the evidence reader: spell the citation once as "Massachusetts General Laws, chapter 53, sections 37 and 38".
- **A local reporter skimming the brief.** Said: "The cover says Illustrative, so I'd quote it only as a model. My first read of page 3 was that the service is open while she is free; the zero above it set me straight. The story is the March route change, and I'd want the clerk's own words." Stopped at: "Open while Maria T. is free". I conclude: CE-3.
- **A staffer at a partner organization making Research brief 02.** Said: "The grid, the baseline and the order of templates are clear. I hit 'shingles', 'imposes', 'output intent' and 'overprint' with nothing to tell me what they are, and codes like DV15a-10 point nowhere I can go." Stopped at: "shingles" (Rule 24.13). I conclude: CE-1 and DF-2; the production reader tests whether a four-page brief can be made.
- **A reader who leans left, reading for fairness.** Said: "The brief takes a working woman's hours seriously and still lets the council give its reasons. I'd want to know whether evening hours were ever costed." Stopped at: "Access". I conclude: no balance fault in the brief; CE-14.
- **A reader who leans right, reading for fairness.** Said: "The brief is straight. The explainer heads its second block 'Who it leaves out' and never says why a party might want its own members to choose its nominee, and the poster assumes the rule falls short." Stopped at: "leaves out". I conclude: RP-1, for the evidence and balance reader.
- **A town clerk, reading how the brief treats the office.** Said: "It names the clerk's job fairly and gives the clerk's reason for the change. In my town the council adopts the comment procedure and I publish it, and I don't know what 'the council office' is." Stopped at: "the council office". I conclude: CE-14. The invented record lets the clerk revise the procedure; a real brief would name who adopted it.
- **A screen reader user, simulated from the reading PDFs' text and tags.** Said: "The cover reads as 'The Public record'. The poster's headline reads 'The hearing and the vote', as it should. On page 11 the guide talks about lanes I left on page 10, and page 13's dates came to me as 3, 4, 5, 6, 2, 1." I conclude: CE-16; page 11's reading guide could say "On page 10, the lanes name who acts..."; the timeline's order is from `pypdf`'s content order, not the tag tree, so the accessibility reader confirms it.

### Drift, words (chapters 01, 02, 13, 18, 22, 23, 24 and 25)

- "Illustrative" and "Illustrative data": one form everywhere, as chapter 13 sets. Holds.
- "As of": Rule 13.10 governs; the explainer's block 01 and tracker drift (CE-10). The editor fixes.
- Brief and report: Rule 01.21 governs (Report is the content label); chapter 24 alternates (DF-3). The editor fixes.
- Part and act: the guide and every page say "part"; "act" lives only in the words module's names and the decision log. Holds.
- "Reading file" and "reading PDF": the guide says "reading file" in both chapters; "reading PDF" appears only in file names and code comments. Holds.
- "Press file": one form in both chapters. Holds.
- "The lockmark": one form, as chapter 08 sets. Holds.
- "Ask card": Rule 24.11 and Rule 25.7's spec say "ask card"; Rule 25.3 says "the step in the one ask form". The editor changes 25.3 to "the one ask card".
- "The step": one sense in every chapter, the dated thing a reader can do. Holds.
- "Key findings" and "summary", "report" and "brief": DF-3.

### Civic education, the first screen

Chapter 24's instruction and intro say what a brief is for, how its reader works and that its example is invented. Chapter 25's say what the pieces are and that real records sit beside invented ones. Neither says when to choose a brief or an explainer over the other; Rule 01.21's content labels do, in chapter 01, and one sentence pointing there would close it. The terms are the gap (CE-1).

### Script sweep

Over both words modules' strings, both chapter JSONs, the six reading PDFs' text and the `.pptx`'s text and notes: em dash 0, en dash 0, hyphen as dash 0, filler words 0, corporate verbs 0, straight quotes in reader-facing words 0, exclamation marks 0, numeric dates 0, "the studio" 2 (DF-2). Locked lines on page 20, the explainer, the letterhead, slide 1 and the poster match Master Brief section 3 exactly. True minus signs in Rule 25.7's caption and slide 3.

## 5. For Dustin

- None of these findings changes an approved chapter or chart. DF-2 asks chapters 24 and 25 to match how chapters 01 to 23 already cite decisions; it changes no approved words.
- RP-1 is a balance call on the explainer's framing. I recommend the three small edits in RP-1, and the evidence and balance reader rules first.

## 6. Tested and Not tested

**Tested**
- Read both chapter JSONs whole, flattened to text, and both words modules' page, piece, rule, alt and chart words.
- `pdftotext` (layout and plain) on all six reading PDFs; `pypdf` text in content order on pages 3, 10, 11 and 13; `pypdf` ActualText strings on page 1 of the brief; the poster's structure tree for the headline's ampersand (a Figure with Alt "and").
- python-pptx on the `.pptx`: every shape's text and every slide's notes.
- Viewed all twenty brief proofs as spreads at 55 percent, page 13's timeline at true size, the explainer's two faces, three slides, the poster, the flat tent and the letterhead.
- The script sweep in section 4, and a count of decision codes and studio roles in all 26 chapter files.
- Searched the page of record (`c15b/main/guide.html`) for six unprinted phrases from the words modules.

**Not tested**
- No browser opened; the report reader and the plates in the guide were not read live, and the shared capture set was not opened.
- The reading PDFs' tag order was not walked page by page; the content order I quote for page 13 may differ from what a screen reader follows.
- The table tent's standing proof and the explainer's grid proof were not viewed.
- No real person read any page; the panel is simulated (DR-202).
- Facts, dates and sources were not checked against the record (the evidence reader's lens), beyond Louisiana's law in CE-12, which I flag for that reader.
