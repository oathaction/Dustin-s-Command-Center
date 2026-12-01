# Chat 15a: the main session's notes

Chat 15a runs beside chat 14 (DR-352) on "Oath & Action Brand Polish - Round 2", on `claude/oa-chat-15a` from chat 14's tip `bcd4370c`. The brief is `work/handoffs/phase-4/20261201_Chat-15a-Brief.md`. Calls are numbered 15a-1 onward here first, then the owners' in the order the close lists them.

## Dustin's answers

| # | Answer | Source |
|---|---|---|
| Q15a-1 | The report keeps V5's worked example; every invented figure, place, person, source and date is labeled Illustrative beside it; the research lead checks arithmetic, agreement between pages and the calendar, dated | Dustin, December 1, "As recommended" |
| Q15a-2 | The editor carries V5's words for chapter 25's five approved pieces too, with DR-100 and DR-223; V5's other print pieces are listed only | Dustin, December 1, "As recommended" |
| Q15a-3 | The table sign is a tent folded from 11 by 17 in to two 11 by 8.5 in faces | Dustin, December 1, "As recommended" |
| Q15a-4 | CMYK values from a GRACoL 2013 profile, marked "to be proofed"; Newsprint as a light ink on white uncoated stock; no Pantone until a printer proofs; the values to board 3 by name | Dustin, December 1, "As recommended" |

| Q15a-5 | The explainer keeps Massachusetts and V5's open-primaries subject; the invented bill H.99011, labeled, would let a voter enrolled in one party choose any party's ballot | Dustin, December 1, "as recommended" |
| Q15a-6 | Page 10's meeting moves to the second Tuesday, Tuesday, November 10, 2026, since November 3 is general election day | Dustin, December 1, "as recommended" |
| Q15a-7 | The workshop moves to an invented place we keep for examples (Rule 13.8): the Wrenfield Public Library, Wrenfield, Massachusetts, with no street address | Dustin, December 1, "as recommended" |
| Q15a-8 | The report follows DR-97 and Rule 13.8: one Illustrative label per page at the kicker line and "Illustrative data" on each chart; items in mixed pieces keep their own labels | Dustin, December 1, "as recommended" |

Chat 14's close logs these eight as DR rows.

## Routine calls

- 15a-1 | The session runs on "Oath & Action Brand Polish - Round 2"; `get_environment` at the start reports it current, with the two network secrets (api.congress.gov, api.open.fec.gov) and `CENSUS_API_KEY` | Dustin's opening message; DR-300
- 15a-2 | `claude/oa-chat-15a` is made from `claude/friendly-brahmagupta-tonmfa`'s tip `bcd4370c` (fetched December 1, about 20:05 UTC); this chat commits and pushes to it alone | DR-352
- 15a-3 | The three key tests pass at 20:19:14 UTC: api.open.fec.gov 200 (518 bytes), api.congress.gov 200 (1,162 bytes), Census with `CENSUS_API_KEY` set 200 (42 bytes) | Dustin's "test each data key with one request before use"
- 15a-4 | The upload matches the source manifest's V5 Polished file to the hash (`f4fff9cc...`), so the report is read from the same file Phase 0 counted | Source manifest, row 10
- 15a-5 | V5 is extracted once by the main session into the scratch folder (`v5-extract/`, four text files) and rendered once (`v5-png/`, the twelve report pages at 816 by 1057 px in print media and eleven print pieces), so every owner reads one copy | CLAUDE.md "Large files"; one extraction serves five owners
- 15a-6 | The V5 report holds no real figure: every figure, the town, its sources, the quoted reader and the meeting date are invented, as page 11 says. The keys check nothing in the report | Read in the extract; put to Dustin as Q15a-1
- 15a-7 | V5's explainer chart headline ("Closed primaries are the largest group.") disagrees with its own bars (Open 18, Closed 15); the research lead and the editor settle it under Q15a-2 | Seen in `v5-print-01-One-page-explainer.png`
- 15a-8 | The flyer's "Thursday, November 6" and the report's "Tuesday, November 4" fall on a Friday and a Wednesday in 2026 | Python's calendar, run at 20:20 UTC
- 15a-9 | Provisional IDs `R01` to `R12` (report pages) and `P01` on (chapter 25's pieces), since chat 14 numbers its new kit specs from `a38` | One numbering per file; chat 15 assigns A-numbers after chat 14 closes
- 15a-10 | The data visualization lead starts in wave 1 beside the research lead, the editor and the accessibility lead, ahead of the design director, in place of the plan's start beside the design director | V37's lesson: the data lead's rulings changed the specs before drawing; the design director reads them first
- 15a-11 | The research lead's own new files carry the print and slide rows; the shared platform specifications file stays chat 14's to write, and chat 15 merges the rows | DR-352: new files alone; one writer per file

- 15a-12 | Dustin's quality bar (20:39 UTC: "best in class and beautifully designed, like a product from a globally renowned branding and design firm") becomes the brief's section 7, eight craft standards a builder can follow: a template system with slots and fitted lengths, spreads with mirrored margins, saddle-stitched production, book-level typography on a baseline grid, pacing, integrated charts, art direction for placeholders, and no borrowed look | His words name the bar; the specs must show it in numbers
- 15a-13 | The design director renders comps of six report templates, the evidence spread and the explainer in scratch from the specs, and the main session copies the PNGs to `work/handoffs/phase-4/chat-15a-comps/` | A design firm's bar is judged on pictures as well as tables; a comp finds a wrong spec before chat 15 builds it. Comps are proofs of the specs, never the guide (DR-352's "no build" holds)
- 15a-14 | A creative director run (wave 3) reviews the specs and comps against section 7 and Master Brief section 6's six criteria, and the design director makes one fix pass from its list | V37's standing method (red team reviews and the creative director's scores) applied to the specs before chat 15 builds; one added run
- 15a-15 | The research lead, the editor and the data lead get the bar by message at 20:40 UTC while running; the research lead adds saddle-stitch, imposition and paper-weight facts | Their outputs feed the design director's specs

- 15a-16 | AL15a-1's reading of Rule 19.4 ("An image that must hold words: the same words in the text beside it, and as alt text") is recorded: for a whole report page, the page's words sit beside the picture as structured live text, and the alt names the page. Whether Rule 19.4 or chapter 24 says so in words is a chapter edit for chat 15 | A page of 150 to 300 words read as one alt is harder to use than the same words as headings, paragraphs and tables; this keeps 19.4's two copies of the words, one as structure and one as a name (accessibility lead's Requests item 1)
- 15a-17 | No PDF tool is installed in this chat. Chat 15 decides, with Dustin's word where an install is needed, on veraPDF for the reading files, a step after Chromium that writes XMP, link descriptions and artifacts, and a tool that writes PDF/X-4 with its output intent | The accessibility lead's Requests item 3; CLAUDE.md and the brief keep installs to the main session, and this chat builds nothing
- 15a-18 | The accessibility lead's request for two facts (Microsoft's pages on off-slide titles and reading order; ADA 703.5's official text) goes to the research lead, and its request for the final print pairs and the 703.5.7 and 703.5.8 measures goes to the design director, by message at about 21:00 UTC | One writer per file; both are still running

- 15a-19 | H.4212 appears in no guide chapter or kit spec (only in `work/build/scripts/phase-2/board6_tracker_build.py`, an old board's script), so the collision with the real Massachusetts bill touches chapter 25's V5 material alone | Searched at about 21:05 UTC after the research lead's finding 16
- 15a-20 | Q15a-5 (the explainer's premise and its bill) goes to Dustin. The editor and the design director work to the recommended option meanwhile, each affected line and comp marked "provisional, Q15a-5" | The research lead's findings 14 to 16: a real, unrelated bill number, and a "move" that restates current Massachusetts law; the work goes on while he answers

- 15a-21 | The design director's ten comps are copied unchanged from its scratch to `work/handoffs/phase-4/chat-15a-comps/` (21:42 UTC), each at 96 px to the inch at 2x | 15a-13; the creative director and Dustin read them from the repository
- 15a-22 | The creative director reviews independently: its task names the files and the bar, and carries none of the main session's own reading of the comps | A review handed the reviewer's conclusion tends to return it confirmed; the main session compares the two after
- 15a-23 | The red bar on Newsprint (2.47 to 1 in the press simulation) and page 7's light fill bars (`oa.color.tint.stoneN55`, 1.68 to 1) stay as the specs set them: the red bar carries the Charcoal keyline Rules 05.3 and 05.5 require (5.58 to 1), and every bar carries its value beside it and in the table; both forms are the approved chart kit's (G3-02). Chat 15's press proof measures them on paper | The chart system is settled (DR-52 to DR-61); the simulation is a profile's, never a measured proof
- 15a-24 | The design director's byte proposal (chapter 24 to 500,000 and 25 to 300,000, 248,000 bytes from chapter 23's 527,163 unspent) goes to chat 15 as a proposal, unlogged: chat 14 is spending chapter 23's allocation on YouTube, TikTok, LinkedIn and the video frames now, so chat 14's built bytes decide what is free. Only the page's 16 MB is fixed (DR-271) | One writer for allocations (`guide_charts.py`, chat 14's to edit); the figure moves when chapter 23 is measured

- 15a-25 | The creative director's review (22:04 UTC) passes 1 of 13 items, the crop-of-B cover, and ranks 18 faults with fixes. The fix pass runs at once: the editor on the faults tagged "Editor", the design director on the rest, with comps re-rendered and the missing ones added (pages 2, 5, 8, 9 and 11, the letterhead, three slides, a contact sheet of the six spreads); the creative director rescores after (DR-191's short second pass) | Dustin's quality bar (15a-12); V37's method
- 15a-26 | The main session's wording of Q15a-1 ("an Illustrative label beside every invented figure, place, person, source and date") missed DR-97 and Rule 13.8, which give a wholly invented piece one label at its head and a chart from invented numbers "Illustrative data". It led to 34 labels across the report's pages. The error is the main session's, and it goes to Dustin as Q15a-8 with the rule's form as the recommendation | The creative director's question; DR-97 (Dustin, November 6) and Rule 13.8 read at 22:06 UTC
- 15a-27 | The fix pass works to the recommended answers of Q15a-6, Q15a-7 and Q15a-8, each marked "provisional", as it did for Q15a-5 | The work goes on while Dustin answers; a different answer is a small follow-up edit

- 15a-28 | The research lead's fix-pass check (22:18 UTC) goes into the explainer: two definitions reworded; New Mexico (2025) and Louisiana (2026) changed type since April 2024; no primary ballot measure passed, Massachusetts's 2026 Question 3 (a single all-party primary for state offices) among them, with 1,036,345 yes votes, 39.1 percent, on the Commonwealth's own results page. The data lead rules on current counts and Louisiana's category (DV15a-15), then the editor writes the words | P4-4's "superseded figures flagged" applies to chapter 25's real figures too; one writer per file
- 15a-29 | Question 3's result goes to Dustin beside Q15a-5, since the explainer argues a Massachusetts primary bill one month after the Commonwealth voted on its primaries | A reader in Massachusetts would expect it; the choice of what the explainer argues is his

- 15a-30 | The explainer's counts are dated October 1, 2026, the piece's own month, in place of DV15a-15's "December 1, 2026"; the research lead's check on December 1 shows no state changed type between the two dates | A piece dated October 2026 cannot cite a December fact; the counts are the same on both days
- 15a-31 | Louisiana's chart note is cut to one printed line (its offices alone) | The editor's 225 characters ran past the slot; the creative director's fault list asks for one-line notes

- 15a-32 | The creative director's second pass (22:35 UTC) passes 11 of 21 items: both cover forms, contents, the section opener, the evidence spread, the action page, the back cover, the letterhead, the slide cover and the tent. The ten that fail (pages 3, 5 in both forms, 8, 9 and 11, the explainer, the content and data slides, the poster) go to chat 15 as its first task, fixed in the specs before any build, each fix written in the specs' terms in the creative director's "Second pass" | The brief's method (5.7): one fix pass and a short second pass, the rest to "Not fixed" with its reason; several of the ten are faults in the comps' drawing (the content slide at 12 columns against its spec's 8; page 5's short form against its own row), which a build from the specs does not carry. A second fix pass in this chat is offered to Dustin
- 15a-33 | The owners' calls are numbered at the close in one pass, in this order: the main session (15a-1 to 15a-34), then the research lead, the editor, the accessibility lead, the data lead, the design director and the creative director | The brief's section 1; one sequence for chat 14's close to merge
- 15a-34 | The handoff for chat 15 is `work/handoffs/phase-4/20261201_Chat-15a-Handoff-For-Chat-15.md`; chat 14's close merges this chat's answers, calls, research rows and "Not fixed" rows into the ledgers, the shared platform specifications and the register | DR-352

- 15a-115 | Dustin's "as recommended" (after 22:40 UTC) settles Q15a-5 to Q15a-8. The main session marks them answered in the words file, the specs and three owners' notes by script (`$C15A/main/settle_answers.py`: 74 marks, each "Provisional, Q15a-n" becoming "Q15a-n, answered as recommended December 1"), then five current-state lines by hand; "Provisional IDs", draft rule numbers and past-tense narration stay as written. The second fix pass stays chat 15's first task (15a-MS-1), as 15a-32 set | His answer to the four questions; 15a-32's default for the fix pass, which his reply did not change

- 15a-116 | Dustin asked whether the handoff accounts for chat 14 running in parallel. The main session fetched chat 14's branch at 23:03 UTC (tip `72f2c6fb`, in its close) and found D4-746: the merge happens at chat 14b's or chat 15's opening, not at chat 14's close, and V38 section 2A tells chat 14b to merge this branch if this chat's closing note exists. The handoff's section 4 is rewritten to match, with the order (chat 14's close, then chat 14b, then chat 15) and the numbers chat 14 has taken (kit specs to a43, sign-offs to SO-12, change ledger to C-225, no DR row after DR-352, no new chart spec) | The handoff named chat 14's close, which chat 14 had ruled out after this chat branched
- 15a-117 | A test merge (`git merge-tree --write-tree`, 23:03 UTC) of `claude/oa-chat-15a` into chat 14's tip `72f2c6fb` exits 0 with no conflicts; the branch adds 35 files and modifies none of chat 14's | Proof that the merge V38 plans is clean
- 15a-118 | The print and slide rows join the platform specifications in chat 14b's one planned JSON write (V38 2B, FU2's four word limits), so the plates stale once; chat 15 writes them only if that write has already happened | A write to the JSON stales every plate that hashes it (V37 section 3)
- 15a-119 | Chat 15's PDF work starts from chat 14's `document.mjs` and `tools/pdf_tags.py` (A43's tagged PDF, AL-67), extended for the PDF/UA marker, link descriptions and artifacts | Chat 14 built the step this chat's 15a-MS-2 asked for, in part; one tool, never a copy

- 15a-120 | Dustin asked for the handoff prompt in the reply, ready to paste, from now on. The reply carries chat 14b's prompt (V38 section 4 as of chat 14's tip `195d7506`, 23:06 UTC, with three additions: chat 15a's closing note and what its merge logs, the chat 15a answers in the settled list, and a "How to work with me" line asking for the next prompt in the last reply) and chat 15's prompt, saved as the handoff's section 8 with the same line | His request; a line in every prompt's "How to work with me" carries the practice from chat to chat, since a new chat does not remember this one

## Not fixed (main session)

| Code | Source | Where | What is wrong | Suggested fix | Why not made | Status |
|---|---|---|---|---|---|---|
| 15a-MS-1 | The creative director's second pass | Specs R03, R05 (both forms), R08, R09, R11; P01; the content and data slides; P06 | Ten items under 4 on a criterion: hyphenation (consecutive hyphens, six-letter words split), page 3's 121 pt empty band, page 5's attribution 55 pt under the quote and uneven column starts, page 8's label 10.8 pt under the intro and lists without a hanging indent, page 9's widowed "bills.", page 11's closing strip placed by its box and no contact in the colophon (DR-102), the explainer's wrapped grade line and bar values moved off the bar ends, the content slide's 12 columns and its source line past the margin, the data slide's crowding, the poster's ask card 51 pt from the bottom trim | Each fix as the creative director's "Second pass" writes it, in the specs before chat 15 builds; then a third look at those ten | The brief's one fix pass and short second pass are spent; offered to Dustin as a second fix pass in this chat | Open, chat 15's first task unless Dustin asks for it here |
| 15a-MS-2 | 15a-17 | The reading PDFs and the press PDFs | Chromium's tagged output lacks XMP, the PDF/UA marker, artifacts and link descriptions; no tool here writes PDF/X-4 with its output intent; veraPDF is not installed | Chat 15 extends chat 14's `tools/pdf_tags.py` (A43, AL-67) for the PDF/UA marker, link descriptions and artifacts, and decides on veraPDF and a PDF/X-4 writer, with Dustin's word on any install | No install in this chat (brief section 6) | Open, chat 15 |
| 15a-MS-3 | 15a-24 | `guide_charts.py`, `PHASE_4_ALLOCATION` | Chapter 24 estimates at 501,966 against 338,000 and chapter 25 at 276,679 against 214,000 | Chat 14 measured chapter 23 at 765,913 against 875,000 (V38), so 109,087 are unspent, not 527,163, and the design director's proposal no longer holds. The page projects to 15.76 MB, 240,645 bytes under 16 MB, with chapters 24 and 25 at their allocations; at the high estimates about 14,000 bytes remain, or about 123,000 once chapter 23's allocation comes down to its built bytes. Chat 15 measures one built report page and one print plate first and reports the projection to Dustin before building the rest | One writer for `guide_charts.py`; nothing is built in this chat | Open, chat 15; the tightest point of the two chats |
| 15a-MS-4 | 15a-DD-6, DR-350 | The data slide's source line | S04's whole source line (401 characters) fits only at 28 px against the slides' 36 px floor | Follow Dustin's DR-350 choice for S04 on a phone (board 2): the whole line, or a shorter line on the slide with the whole line in the speaker notes and the PDF's text | Dustin chooses on board 2 | Open, Dustin |

## Tested (main session)

- **The numbers check, rerun** (`$C15A/design-director/check/numbers_check.py`, `python3 -I`, 21:42:26 UTC): exit 0, "0 failed", 69 checks passed; its output matches the design director's pasted run line for line but for the time stamp (`diff`). Output kept at `$C15A/main/checks/numbers-check-rerun.txt`.
- **The contrast script on the design director's final print pairs** (`$C15A/accessibility-lead/contrast_pairs.py $C15A/design-director/cmyk/final-print-pairs.json --profile …/GRACoL2013UNC_CRPC3.icc --intent relative --bpc`, 21:42:35 UTC): 16 rows, 6 below the level each needs. Four are expected: two pairs kept for the record and used nowhere in print, a decorative hairline on Charcoal, and the signature red B, an identity mark (logotypes take no contrast minimum, SC 1.4.11). Two are marks in page 7's chart (15a-23). Every text pair passes. The table:

| Pair | Ink | Ground | Ratio | Needs | Verdict |
|---|---|---|---|---|---|
| Body, captions, labels, folio: Charcoal (black plate) on Newsprint ink | CMYK 0/0/0/100 | CMYK 14/11/14/0 | 5.58 | 4.5 | pass |
| Headlines, Charcoal four-color build on Newsprint | CMYK 84/58/27/92 | CMYK 14/11/14/0 | 6.07 | 3 | pass |
| Newsprint text on the Charcoal flood (pages 4 and 12), 10 pt | CMYK 14/11/14/0 | CMYK 84/58/27/92 | 6.07 | 4.5 | pass |
| White words (bare paper) on Pillar Red, 14 pt bold (page 10; explainer) | CMYK 0/0/0/0 | CMYK 0/96/80/0 | 3.38 | 3 | pass |
| The red bar on Newsprint (page 7), a mark | CMYK 0/96/80/0 | CMYK 14/11/14/0 | 2.47 | 3 | FAIL (keyline carries it, 15a-23) |
| The red bar's keyline, Charcoal (black plate) on Newsprint | CMYK 0/0/0/100 | CMYK 14/11/14/0 | 5.58 | 3 | pass |
| Light fill bars (`stoneN55`) on Newsprint, page 7 | CMYK 33/25/23/10 | CMYK 14/11/14/0 | 1.68 | 3 | FAIL (values labeled, 15a-23) |
| Stone hairline on Newsprint, decoration | CMYK 59/43/29/36 | CMYK 14/11/14/0 | 3.28 | 3 | pass |
| Stone hairline on the Charcoal flood, decoration | CMYK 59/43/29/36 | CMYK 84/58/27/92 | 1.85 | 3 | FAIL (decoration) |
| Signature red B on the Charcoal flood (page 12), identity mark | CMYK 0/96/80/0 | CMYK 84/58/27/92 | 2.46 | 3 | FAIL (identity mark) |
| Explain icon in Newsprint on the Charcoal flood (page 4) | CMYK 14/11/14/0 | CMYK 84/58/27/92 | 6.07 | 3 | pass |
| Evidence chip: Newsprint words on the Charcoal chip, 10 pt bold | CMYK 14/11/14/0 | CMYK 0/0/0/100 | 5.58 | 4.5 | pass |
| Charcoal (black plate) on bare white paper (letterhead) | CMYK 0/0/0/100 | CMYK 0/0/0/0 | 7.66 | 4.5 | pass |
| For the record, unused in print: Deep Stone on Newsprint | CMYK 63/47/31/48 | CMYK 14/11/14/0 | 3.86 | 4.5 | FAIL (unused) |
| For the record, unused in print: Dim Newsprint on Charcoal | CMYK 32/25/27/11 | CMYK 84/58/27/92 | 3.57 | 4.5 | FAIL (unused) |

The body-text row appears twice in the script's table (two pairs in the JSON with the same inks); it is listed once here. The simulation converts sRGB to CMYK by relative colorimetric with black point compensation, then CMYK to sRGB by absolute colorimetric so the paper white counts (#F0F0F9). It is a profile's simulation, never a measured proof.

## Done

- The brief, 20:36 UTC; section 7 (the quality bar), item 5.5.7 (comps) and section 5.7 (the creative director) added at 20:40 UTC.

## Not tested

- Nothing is built in this chat, so no guide check, quick check or export check runs here (DR-352).
