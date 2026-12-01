# Handoff for chat 15 from chat 15a: chapters 24 and 25's facts, words and specifications

Written December 1, 2026, at 22:36 UTC, at the close of chat 15a. Chat 15a ran beside chat 14 (DR-352) on "Oath & Action Brand Polish - Round 2", on the branch `claude/oa-chat-15a`, from chat 14's tip `bcd4370c`. It built nothing and wrote new files alone. Chat 14's close merges this branch and its records (section 4); chat 15 builds chapters 24 and 25 from what is here (section 5). Every path is relative to `oath-and-action-v6-brand-guide/`.

## 1. Where things stand

The facts, the words and the specifications for chapter 24 (the twelve-page report) and chapter 25 (print and presentation) are written, checked and reviewed once against Dustin's quality bar. The calls run 15a-1 to 15a-115, numbered in every owner's notes. Dustin answered all eight of this chat's questions.

- **Facts.** All three data keys passed one request each at 20:19:14 UTC. The V5 report holds no real figure: page 11 says its figures are illustrative, and the keys check nothing in it. The research lead's figure check covers 81 items, each timed, plus a fix-pass section. Chapter 25's V5 pieces made real-world claims, and several were wrong. The explainer's headline contradicted its own bars, and "Fifteen states do not" matched no count. H.4212 is a real, unrelated Massachusetts bill. The flyer's date is a Friday, when the library closes at 5 p.m. The data slide's twelve years are ten. Print and slide rows rest on official sources where one exists: GPO for bleed, image resolution, saddle stitch and paper weights; the Library of Congress for PDF/X-4 and PDF/UA; the ICC registry for the GRACoL 2013 uncoated profile; Microsoft for slides and font embedding; ada.gov for 703.5. Each row carries its address and the time read.
- **Words.** Every reader-facing line of the twelve pages, the reader's controls and alts, and chapter 25's pieces, with V5's words copied by script, our words, a character count and a reason by rule code. The report now agrees with itself. The explainer's chart carries the Election Assistance Commission's counts, as of October 1, 2026 (15a-30), with New Mexico's 2025 law and Louisiana's 2024 act in its source line.
- **Rulings.** The accessibility lead's AL15a rulings cover the reader, the two PDFs per piece, print floors, slides and the .pptx. The data lead's DV15a-1 to DV15a-15 cover every chart, with 12 charts proposed as kit specs from S99 on, S04 on the data slide, and print color for charts.
- **Specifications.** DD15a-1 to DD15a-8 hold the foundations (a 16.5 pt baseline, mirrored margins of 48 pt inside and 60 pt outside, a 12-column grid, the print point scale), twelve reusable report templates with named slots and fitted lengths, spreads and the series, production (a saddle-stitched booklet of three 11 by 17 in sheets, a press PDF/X-4 and an office PDF), the reader at four widths, chapter 25's pieces, CMYK through `GRACoL2013UNC_CRPC3.icc` (relative colorimetric with black point compensation, each "to be proofed"), the rule plans, the bytes, and the fix pass.
- **Comps.** 21 pictures in `work/handoffs/phase-4/chat-15a-comps/` at 96 px to the inch at 2x, including a contact sheet of the six spreads. They are proofs of the specs, never the guide.
- **Review.** The creative director's first pass passed 1 of 13 items; after the fix pass its second pass passes 11 of 21. Both cover forms, contents, the section opener, the evidence spread, the action page, the back cover, the letterhead, the slide cover and the tent pass. Ten fail on detail (15a-MS-1).

## 2. Dustin's answers and open questions

Answered December 1, "As recommended": **Q15a-1** (the report keeps V5's worked example, checked and dated); **Q15a-2** (the editor carries chapter 25's five approved pieces too, with DR-100 and DR-223); **Q15a-3** (the table sign is a tent folded from 11 by 17 in); **Q15a-4** (CMYK from a GRACoL 2013 profile, to be proofed; Newsprint as a light ink on white uncoated stock; no Pantone; the values to board 3 for his word by name).

Answered December 1, "as recommended", after the review; the words and specs were already written to these answers, and the main session marked every affected line answered (15a-115):
- **Q15a-5**, the explainer's premise: keep Massachusetts and the open-primaries subject; the invented bill H.99011 (Rule 11.1's range), labeled, would let a voter enrolled in one party choose any party's ballot, as the 15 open-primary states do. Context for his answer: Massachusetts's 2026 Question 3, a single all-party primary for state offices, failed on November 3 with 39.1 percent yes (15a-28).
- **Q15a-6**, page 10's date: the second Tuesday, November 10, 2026, since November 3 is general election day.
- **Q15a-7**, the poster's venue: an invented place we keep for examples (Rule 13.8), the Wrenfield Public Library in Wrenfield, Massachusetts (D2-300), with no street address.
- **Q15a-8**, the labels. The main session's wording of Q15a-1 asked for a label beside every invented item, which missed DR-97 and Rule 13.8 (15a-26). Answered: one label per report page at the kicker line and "Illustrative data" on each chart, 16 labels in the brief in place of 34; items in mixed pieces keep their own labels.

The second fix pass on the ten items under 4 stays chat 15's first task (15a-MS-1, 15a-32).

## 3. The files

| File | What it holds |
|---|---|
| `work/handoffs/phase-4/20261201_Chat-15a-Brief.md` | The brief, with section 7, Dustin's quality bar in eight standards |
| `work/research/20261201_Report-Figure-Check.md` | Every figure and claim checked and timed, 22 findings, the fix-pass checks |
| `work/research/20261201_Print-And-Slide-Specifications.md` and `.json` | 36 print and slide rows in the platform file's columns and status words |
| `work/handoffs/phase-4/20261201_Chapter-24-25-Words.md` | The words, element by element, with V5's beside ours |
| `work/handoffs/phase-4/20261201_Chapter-24-25-Specs.md` | DD15a-1 to DD15a-8 |
| `work/handoffs/phase-4/chat-15a-comps/` | 21 comps |
| `work/handoffs/phase-4/20261201_Chat-15a-*-Notes.md` | Seven owners' notes: Main-Session, Research-Lead, Editor, Accessibility-Lead, Dataviz-Lead, Design-Director, Creative-Director |

Scratch files the notes cite live in `/tmp/claude-0/-home-user-Dustin-s-Command-Center/c84eb5c8-0382-5543-85b1-cf4212ae6b19/scratchpad/c15a/` and will not survive this container: the GRACoL profile (download it again from the ICC registry address in the specifications file), the scripts (`numbers_check.py`, `convert_cmyk.py`, `contrast_pairs.py`, `chart_cmyk_check.py`, `figure_check.py`) and the comps' HTML. Every script's output that a check rests on is pasted in its owner's notes or the specs.

## 4. For chat 14's close (DR-352)

1. Log Q15a-1 to Q15a-8 as DR rows (Dustin, December 1, "As recommended" for the first four and "as recommended" for the last four).
2. Copy the calls 15a-1 to 15a-114 into the decision log under a "Chat 15a" heading, from the seven notes files in the order 15a-33 sets, then 15a-115 from the main session's notes.
3. Add the "Not fixed" rows to the deferred fixes register under a chat 15a section: 15a-MS-1 to 15a-MS-4, 15a-RL-12 and -13, 15a-ED-6, 15a-AL-1 to -7, 15a-DV-1 to -3, 15a-DD-1 to -4, -6 and -7. Rows marked "Reported to the editor", "Settled" or "Answered" are closed in the words file, 15a-ED-1, -2 and -5 among them. 15a-ED-4's status line still says "December 1, 2026", which 15a-30 replaced with October 1.
4. Add the change ledger's rows for the files in section 3.
5. Merge the print and slide rows into `work/research/20261121_Platform-Specifications.md` and `.json`, replacing the "studio choice, not found" rows for `print.letter`, `print.letterhead`, `print.poster`, `print.table_sign` and `slides.layout` where a source now governs, after chat 14's own last write to that file.

## 5. For chat 15, in order

1. **Dustin's answers to Q15a-5 to Q15a-8** are applied and marked answered (15a-115); nothing to do but read them.
2. **The ten items under 4 (15a-MS-1)**, fixed in the specs from the creative director's "Second pass" before any build: hyphenation settings (no consecutive hyphenated lines, no word under seven letters split), page 3's empty band, page 5's attribution and column starts in both forms, page 8's label spacing and hanging indents, page 9's widowed title word, page 11's closing strip and the colophon's contact ("the editor", DR-102, through the editor), the explainer's grade line and bar values, the content slide's 8 columns and margin, the data slide (with item 5), and the poster's ask card at the 96 pt margin. Then a third look by the creative director.
3. **The editor's open rows:** the explainer's pointer line to its back face and the back face's kicker; the alts checked against the final layouts (15a-ED-6); A03's four completed paragraphs replaced with V5's words (D4-46, the "Words for" row).
4. **The PDF tools (15a-MS-2):** a decision, with Dustin's word on any install, on veraPDF for the reading files, a step after Chromium that writes XMP, the PDF/UA marker, link descriptions and artifacts (pypdf 6.17.0 is installed and can write the first three), and a tool that writes PDF/X-4 with the GRACoL output intent. Chapter 25's preflight reads the system's static Inter files (DR-344); every guide font and every static Inter file has `fsType` 0x0000.
5. **The data slide's source line (15a-MS-4)** follows Dustin's DR-350 choice for S04 at board 2.
6. **The build:** the 12 chart specs from S99 on (the data lead's "Contracts"); the report renderer and the reader, extending `work/build/guide/code/c-18-report-reader.js` as AL15a-2 to AL15a-5 rule (spreads from 48em, single pages under it, one status line, buttons only, 44 px targets); each report page placed as a C4 picture with its words as structured text beside it (AL15a-1, 15a-16); chapter 24's and 25's generators from the specs; provisional IDs R01 to R12 and P01 on renumbered as A-specs after chat 14's last; exports (the press PDF, the reading PDF, the office PDF, proof PNGs, the .pptx at 13.333 by 7.5 in).
7. **Bytes (15a-MS-3):** chapter 24 estimates at 501,966 against 338,000 and chapter 25 at 276,679 against 214,000; raise both once chat 14's chapter 23 is measured.
8. **Then the chat's own review, fix pass and Phase 4 board 3**, which also shows Dustin: the CMYK values for his word by name (Q15a-4), the poster headline against ADA 703.5's spacing benchmark (15a-DD-1), the 16.5 pt baseline against Rule 07.1's steps (15a-DD-7), the press proof's reading of the red bar, the light fill and the signature red on Charcoal (15a-23, 15a-DD-2, -3), and the comps beside V5's pages.

## 6. Working notes from this chat

- **A parallel session can run clean.** Chat 15a wrote only new files on its own branch, and nothing it wrote touches a file chat 14 writes. Its one shared need, the platform specifications, became a file of its own for the merge.
- **Read the standing rule before writing a question.** Q15a-1's wording overrode DR-97 without saying so, and it cost a fix pass. A question that touches labels, colors or words should name the rule it changes.
- **Comps earn their cost.** The first comps showed the label overload, a 7 percent red B on the back cover, upside-down tent faces and overflowing covers, none visible in tables. The independent review then found 18 faults the design director had not.
- **Research before words.** The research lead's checks of V5's real-world claims (a real bill number, a Friday closing, a failed ballot question) changed chapter 25's story; starting it in the first wave saved a pass.
- **Context.** This chat ran six agents with seven resumed turns. The design director's run was the longest, at about 49 minutes for the specs and 21 for the fix pass.

## 7. Change log of chat 15a

**Created**
- `work/handoffs/phase-4/20261201_Chat-15a-Brief.md`; this handoff
- `work/handoffs/phase-4/20261201_Chat-15a-Main-Session-Notes.md`, `-Research-Lead-Notes.md`, `-Editor-Notes.md`, `-Accessibility-Lead-Notes.md`, `-Dataviz-Lead-Notes.md`, `-Design-Director-Notes.md`, `-Creative-Director-Notes.md`
- `work/handoffs/phase-4/20261201_Chapter-24-25-Words.md`; `work/handoffs/phase-4/20261201_Chapter-24-25-Specs.md`
- `work/research/20261201_Report-Figure-Check.md`; `work/research/20261201_Print-And-Slide-Specifications.md` and `.json`
- `work/handoffs/phase-4/chat-15a-comps/`, 21 PNGs

**Modified**
- None outside this chat's own new files. No ledger, generator, renderer, spec JSON, chapter file, shared research file or `source/` file changed.

All commits are on `claude/oa-chat-15a`, pushed.
