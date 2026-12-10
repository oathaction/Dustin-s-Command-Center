# Handoff for the next session: Oath & Action Edition 06 (forty-ninth handoff, December 10)


Written December 10, 2026 (UTC), in Apply 1, the first of three apply chats that make Dustin's fresh-eyes answers. A new session reads `CLAUDE.md`, then its start-of-session list, then this note. It replaces `work/handoffs/phase-5/20261210_Next-Session-Handoff_V48.md`. V5's sections 3 to 5, section 3 of V8 to V48, and section 3 below hold together. This chat logged DR-470 to DR-477 and D5-34 to D5-263; the change ledger runs to C-314 (C-315 is next). The D5 series continues in the next chat. The next chat is Apply 2 (work tracker row `c14r2`).

**Dustin's answers in this chat.** On the plan (DR-470 to DR-473): a change inside a kit export waits for the chat that redraws it; three chart items join chat 17; the newcomer's last step in Where to start; and, by name, B18 changes DR-98's tracker name. On the board (DR-474 to DR-477), in his words "by name, B37 as built: yes; Rules 14.20 and 18.15 take the new words: yes; and the short titles as recommended.": B37 stays as built; Rule 14.20 takes Rule 14.10's words, in chat 17; Rule 18.15 takes one clause, in Apply 2; seven groups of short titles follow H12 in the chat that next opens each, and eight stand.

## 1. Where things stand

**Apply 1 is built.** It made the part of Dustin's fresh-eyes answers (DR-465 to DR-469) that lives in the guide's own chapters and shell: 43 of package A's 47 findings there (three moved by DR-470 and DR-471, and FE13-17 went to Apply 2 when the kit refused its one line), the two answers already given, B11, B12, B14, B15, B17 to B19 and B21 in the parts his plan answers gave this chat (DR-470, DR-471), B33 and B37. The closing commit for the build is 87b4a655: a strict build with 0 warnings, 466 rules, 889 specimens, 15,419,787 bytes, a net 19,634 over the 15,400,153 bytes Apply 1 started from and 580,213 under 16 MB. The quick check passed on a clean copy of that commit at 1440 and 390 px (0 failures; `work/handoffs/apply-1/20261210_Apply-1-Quick-Check-Log.txt`), and a text diff against version 21's build maps every changed word to the finding that made it (`20261210_Apply-1-Text-Diff.md`). Nothing built changed after that commit. The apply pass stops at a net 150,000, so Apply 2 and Apply 3 have about 130,000 between them.

**Version 21 is still the page of record** (`work/boards/phase-4/chat-16/20261209_Guide-Preview-V21.html`, https://claude.ai/artifact/9pWY47rkVa8N2SFwAPExTF). Version 22 is published by patch at the close of Apply 3, as V48 set it. Until then the guide holds a few things that are true only when Apply 2 lands them, each with a register row: Where to start's last step for a newcomer (DR-472, true with B08), chapter 20's row for a Site map (true with B03), and Rule 13.8's row for a first label (the kit's specimens follow in Apply 3).

**No kit renderer, spec or export changed.** Every export is byte for byte as at commit 4131623a: 193 files by SHA-256 before and after each of the kit's eight builds at the close, and none changed by `git diff --name-only 4131623a -- work/build/exports/`. Twenty-eight kit plates moved in their write time and record of inputs alone.

**The board.** `work/boards/apply-1/20261210_Apply-1-Board.html` with 149 pictures in `img/`, built by `work/build/scripts/apply/apply1_board_build.py` from `board-manifest.json` (the cards) and `board-data.json` (the asks, the report panels; written by `apply1_board_data.py`). It is published privately at https://claude.ai/artifact/3gmyiuoVhs4x5HR1ZdJw44 (slug 15c000c5-6b5b-4833-b1b2-570ea51c3531, version 1796886224-05e7), and Dustin answered it on December 10 (DR-474 to DR-477). Its own check passed on the build that went up: axe 0 at 1440, 390 and 360 px in both themes, 29 links, 149 pictures. It was not republished after his answers. To republish, run `apply1_board_data.py`, then `apply1_board_build.py --check`, then `publish_files` with the slug and that version.

**What the team was:** the research lead (ten facts from the record, then two more), the accessibility lead (thirteen rulings, then a check of the built page), the design director (ten specs, the look, the board), the editor (the words, the 34 short descriptions, the board's read), Engineer S (the shell and the build), Engineer C (the chapters' code, B37, the kit's run orders), the data visualization lead (six charts), the creative director (one look and a confirmation) and a clerk (the ledgers and the text diff's map). Nine runs with their resumed turns.

## 2. Next, in order

### A. Opening, for any next chat
On "Oath & Action Brand Polish - Round 2": `get_environment`, the branch fetched, the setup script's tools proved (Ghostscript, veraPDF at `/opt/verapdf/verapdf`, the Python packages, `work/build/node_modules`, the atlas extract), a strict build matching this chat's closing page (15,419,787 bytes at 87b4a655; only the build date and time may differ), the browser gate copied from `work/build/scripts/phase-4/browsers_gate.sh` into scratch and proved. Read DR-465 to the last DR row before the plan. Then post the plan, with any questions, and wait for Dustin's go.

### B. Apply 2: the kit's screens
As V48's table set it: B01 to B10, B16, B23, B31, B32, B38, and package A inside the web, atlas, social and video exports (the map's outcome A2 for chapters 20 to 23); B20's bio inside B03's About page (option 4, DR-468), its words waiting for Dustin's own. It ends with chapters 20 to 23's run orders and the closing checks.

**Added to Apply 2 by this chat** (DR-470 and the register's Apply 1 section):
- B12: "The atlas's words" on How to read (A16), and the loop stepper's step 1 in `work/build/guide/code/c-18-loop-stepper.html` with the one start line both steppers share (chapter 15's and Rule 11.16's already read "Start at the concentration of household wealth, and suppose it rises.").
- B18: the tracker's name on the home page (A06), "H.R. 7008 Tracker", and chapter 20's introduction, which still says "our tracker for H.R. 7008, the Stop Insider Trading Act". FE1-13 and FE12-15 touch the same card.
- B19: chart S10's title with S39's (one form, "as documented"), and S76's note with the LinkedIn card.
- FE12-17 (the frame alts in A06's and A11's specs), FE10-13 (the ID chip's 44 px hit area; the chart's summary is chat 17's), DR-379's two producer file types in `social.mjs` and `substack.mjs` with the README's recipes.
- FE13-17, all three parts: the one legend line needs the kit's check L3d changed (`renderers/kit-frame.mjs`, line 418 asks one legend line for each note a frame draws), the overlay's stroke and the band are kit files.
- FE11-08 part (c): how H.R. 7008 came to hold both parts. The committee report the finding named never mentions photo ID; the research lead's fact F4 gives the record that does (H. Res. 1438's substitute text, July 22, 2026, and H. Rept. 119-755).
- The footer's navigation is already named "Site map" (Rule 20.3 and the kit's pages). When B03 adds the Site map link, rename the navigation, or a listener hears the name twice (the accessibility lead's AL1-1).
- Rule 18.4's row for the theme switch moves with B02, and Rule 18.15 takes its clause in the same generator (DR-476): in `stage_c_ch18_build.py`, the rule's second sentence and the first sentence of its reason, word for word as DR-476 gives them. The guide's masthead is already built that way.
- The short titles Dustin approved for Apply 2 (DR-477), from the editor's list under "DR-473" in `work/handoffs/apply-1/20261210_Apply-1-Editor-Notes.md`: rows 1, 2 and 5 for H.R. 7008 (Rule 01.10's two plates, Rule 02.25's plate, chapter 20's home card and introduction) and row 7 for S. 146 in the carousel and the X post, with B08. Rows 3, 4 and 8 are charts and go to chat 17. Rows 6 and 9 to 15 stand.
- Engineer S's contract C4: any script that opens the built guide page and wants it as a reader gets it sets `window.oaAid = 1` before the page's own scripts and waits for the root to lose `oa-loading`. A browser a test tool drives gets the page with the loading aid off. `closing_checks.cjs` has no such line yet.

### C. Apply 3: print and identity
As V48 set it, with from this chat: B11's first labels on the brief's cover, the explainer and the poster (Rule 13.8's row and H03's sentence now ask for them); chart S106's reading guide with A45's back (B19); chapter 19's results plate printed again from version 22's own checks (FE10-03 asked for it twice); the four-width guide check with `--no-captures` on the final page, since this chat's closing run read 1440 and 390 px; a print of the whole page to PDF from the browser, which nobody has run and the guide check does not hold (A1-ES-12).

### D. Chat 17, after the apply chats
V48's section 2C holds. From this chat it gains, each with a register row:
- Chart S08's key (B17): the long words need the unit chart's label column widened in `forms/unit-chart.js`; its table's Direction column says the same two phrases (A1-DV-1, A1-DV-4).
- FE5-21, FE5-18, the kit's new check for a drawing's top edge, and the title guard's list (DR-471). Rule 14.2's row for the top edge is not in the rule yet (A1-ED-3).
- The charts do not yet meet Rule 14.2's three new rows or Rule 14.10's sentence, and Rule 14.10's own plate still prints its reason in the measure line (A1-ED-1, A1-ED-2). Rule 14.20 takes Rule 14.10's words there (DR-475), in `work/build/guide/entries/14-020.json`, and charts S01, S61 and S62 follow H12 for their bills' short titles (DR-477, rows 3, 4 and 8).
- Chart S27's new title names no state and its drawing still sets Montana and Utah in ink, which reads against Rule 14.31 (A1-DV-5). FHFA's newer release revises Utah to 724 where S27 prints 725.
- Chart S30's data file and table cite Rev. Proc. 2025-32 "sec. 3.05" where the document reads 4.05; its labels say "2017 tax law" and its measure line "Public Law 115-97" (the creative director's S11).
- `work/build/scripts/phase-3/maker_b_figure_checks.py` check 6 now reads S27's new words.

## 3. Working notes added this chat

- **Kit plates record their inputs, and Apply 1's files are among them.** The shell's style (`guide-shell.css`, plates A04 to A20), `apply_systems_ch11.py` (13 plates), `phase3_ch13_build.py` and `phase3_ch15_build.py` and chapter 11's chapter file (the ten atlas plates), chapter 24's chapter file (A44), every code set under `work/build/guide/code/` that the site or the atlas embeds, and the chart specs an export draws (S04, S10, S18, S20, S28, S29, S62, S66, S76, S86, S95, S100 to S110). A change to any of them stales its plates, so the chat ends with those chapters' run orders. Read each plate's `inputs` (`work/build/app-kit/plates/a*.json`) before the plan.
- **Compare exports with the commit the chat started on,** never with the last commit: snapshot commits would hide an export that moved mid-run. `git diff --name-only <start> -- work/build/exports/` and a SHA-256 list before and after each kit build.
- **The build shares one style block between plates whose blocks are identical.** A rule added to one plate of a pair alone costs its twin a whole block on the page: three chapter 02 failure plates gained about 6,500 bytes each that way, and four more plates in chapters 11, 20, 21 and 24. Weigh the page early and read it by figure, not by chapter: compare each `<figure>`'s bytes against the last page of record.
- **Measure by output file and by page.** `apply_measure.py row` gives each change the bytes of the files its generator wrote (one writer per file, so each byte lands once); `apply_measure.py page` weighs the page by strict build. The rows cannot see a twin that lost a shared block; the page can. A row on a generator's own source file is not page bytes; say so in the label.
- **`content-visibility: auto` takes skipped chapters out of the accessibility tree** in Chromium 158 (3 headings of 13 on a test page). The guide ships it as a loading aid the shell lifts chapter by chapter in idle time; Safari gets no aid, since it has no scroll anchoring. The rail and the search work 2 to 4 seconds after the load starts, where the page took 16 to 21.
- **A check that flags correct work is the check's fault, and a changed check is proved by plants.** The larger-text test read a focus-only link in its hidden 1 px form. The guide check's self-test now runs whole: 205 planted faults, 80 allowed cases.
- **The kit refuses words that break its own checks.** One legend line for two notes stopped A33 and A37 (check L3d). Run the kit on a generator's new words before a word turn ends (V39 again).
- **Name every decision and every rule a change touches before the plan.** This chat found three after the answers: DR-98 behind B18's tracker name, Rule 14.20 beside Rule 14.10, and Rule 18.15's word "above" beside the built masthead. Each went to Dustin by name. Search the guide for the changed sentence's twins as well as the decision log for the rule number.
- **`fe_register_rows.py` now replaces its own section alone** and takes a status for one row through its `APPLY1` map; Apply 2 and Apply 3 add theirs the same way. Before this chat a rerun cut the register from the fresh-eyes heading to the end of the file.
- **`fe_find.py <ID or decision>`** prints a finding whole from the synthesis map; `apply_text_diff.py OLD NEW --json OUT` gives the words that left and arrived, unit by unit, in under four seconds, with shell patterns grouped.
- **Facts, rulings and specs first worked again,** inside thirty minutes each. The data visualization lead's sign-off was a review: it held three of the editor's rule rows and was right on each.
- **A drawing approved from a sketch can fail its own aim when built.** The cover's ampersand showed nothing on a 1440 by 900 px first screen until the creative director ruled on sight. Try a ruling by injection at several window sizes before an engineer types it: the arithmetic left the links 6 px from a tall window's foot.
- **A decision that must be removable goes in commits of its own.** B37's eight files were committed apart from every snapshot (`S/snap.sh` in this chat's scratch did it by file name). To take it out, restore those eight files to commit 194643f7's state and run both generators' `--check`.
- **The stop hook asks for a commit on every reply while agents write.** A snapshot helper that commits and pushes in one call kept each to a line.
- **Times:** the four-width guide check took 62 minutes without captures, the quick check 43 minutes, the kit's run orders for five chapters about 20 minutes, the strict build 18 seconds. The chat ran about five hours and twenty minutes from its opening to the board, and closed in a short second sitting after Dustin's answers.
- **Context:** the main session's context was summarized once mid-chat. Scratch notes of its own calls (`main_calls.md`) and a clerk at the close kept the record whole.

## 4. Starting prompts

### The next chat: Apply 2

```
I'm continuing the Oath & Action Edition 06 brand guide rebuild. All work is on the branch claude/friendly-brahmagupta-tonmfa in the oathaction/Dustin-s-Command-Center repo, in the folder oath-and-action-v6-brand-guide/. Fetch that branch and work from it. Keep committing and pushing to it unless I say otherwise.

I approved Gate 4 in chat 16b (G4-01 to G4-11). A fresh-eyes elevation review then ran in its own session (DR-458 to DR-464), and I accepted its plan on December 10 (DR-465 to DR-469). Apply 1 made the part of my answers that lives in the guide's own chapters and shell (DR-470 to DR-473, with my answers on its board, DR-474 to DR-477). This chat is Apply 2, the second of three apply chats before chat 17, as handoff V49 sets it: decisions B01 to B10, B16, B23, B31, B32 and B38; package A inside the web, atlas, social and video exports; B20's bio inside B03's About page (option 4, DR-468); and what Apply 1 passed to this chat, which V49's section 2B lists.

Make only what I approved. B34 and B39 stay held, B36 is not made, and their findings stay in the register. Words that commit the publication wait for my own: every slot of the About page, which holds no invented funder.

This work sits between Gate 4 and Phase 5's first chat. Follow CLAUDE.md. Read the ledgers and work/ledger/20261209_Fresh-Eyes-Elevation-Report.md, sections 5, 7 and 8, then section 9 of work/ledger/20261209_Gate-4-Report.md. Phase 5's own work (my Gate 4 answers G4-06, G4-07 and G4-09, the data refresh, tokens 6.0.0, the export links and the package) stays with chat 17, with the chart pass.

Outcome. The kit's screens carrying Apply 2's changes: the website, the atlas, the social and video exports and their chapters (20 to 23), with chapters 16 to 18 where a rule row moves with them; chapters 20 to 23's run orders rerun; every export my answers do not name proved byte for byte against the commit this chat starts on; a strict build with 0 warnings; each change measured in bytes before it lands; the closing checks; the ledgers, the register and the work tracker current; and handoff V50 with Apply 3's starting prompt. Inputs: everything in work/build/; the report; the synthesis map (work/handoffs/fresh-eyes/20261209_Synthesis-Map.json, queried with work/build/scripts/apply/fe_find.py and never read whole); the creative director's reviews, the editor's notes, the board builders' notes and the three sketch patches in work/handoffs/fresh-eyes/; Apply 1's notes in work/handoffs/apply-1/. Skip: the report and print exports and the identity masters (Apply 3), every chart title and redraw (chat 17), and anything my answers did not name. Verify: the strict build, the kit's own checks, the closing checks, the quick check, a text diff of the built page that shows only the named words moved (work/build/scripts/apply/apply_text_diff.py), a byte-for-byte proof of every export not named, and Tested and Not tested as separate lists.

Before you do anything else, read these in order:
1. oath-and-action-v6-brand-guide/CLAUDE.md (the studio rules), then its start-of-session reading list: the decision log (from "## Fresh-eyes elevation review, answered by Dustin" to the end; read the DR rows and the main-session rows in full and search the rest), the change ledger (to the last C row), the open questions, and the fresh-eyes report's sections 5, 7 and 8.
2. oath-and-action-v6-brand-guide/work/handoffs/phase-5/20261210_Next-Session-Handoff_V49.md, then section 3 of V5 to V48's handoffs, Apply 1's brief (work/handoffs/apply-1/20261210_Apply-1-Brief.md, the form for this chat's briefs), the creative director's review (work/handoffs/fresh-eyes/20261209_CD-Synthesis-Review.md, section 3) and its rulings from the drawings (20261210_CD-Board-Review.md), the editor's notes (20261209_Editor-Notes.md, section 2 and "Words drawn inside the sketches"), the screens builder's notes (20261209_Board-Builder-Screens-Notes.md), and two sections of the deferred fixes register (work/ledger/20261116_Deferred-Fixes-Register.md): the fresh-eyes section and the Apply 1 section.

This session should run on the "Oath & Action Brand Polish - Round 2" environment (DR-300). Its setup script installs Ghostscript, veraPDF, the build packages and brotli, and retries apt-get update when a mirror is mid-sync (DR-410, D4-1343, D4-1370); prove each tool at the opening. Data keys are saved there: the api.data.gov key for api.congress.gov and api.open.fec.gov, which the research lead may need for the records behind a step or a bill. Never ask me to paste a key into the chat.

Nonpartisan means one standard of evidence for everyone, with findings reported as the record shows them, even when they fall more on one side (DR-93). Never manufacture balance. No reader tests with real people before launch (DR-202): every audience reading is simulated and labeled simulated.

Settled and not to be changed: the locked identity of Master Brief section 3; the Civic Line icons (DR-144) with the redraws and new drawings I approved (DR-156 to DR-182, DR-207 to DR-211, DR-216, DR-217); Reforms R-01 and R-02 like every other reform (DR-223); the atlas visual system (DR-36); the chart system (Explainer on Newsprint with diverging pair B, DR-52 to DR-61); the chapter 14 coverage plan and build order (DR-62, DR-63); the chart rules of DR-64, with DR-255's one exception; chapter 02's writing rules (DR-73 to DR-83); chapters 01 to 15, 17 to 19 and 26 as approved at Gates 2 and 3; chapters 16 and 20 to 25, the application kit and its exports as approved at Gate 4 (G4-01); and every answer I have given from DR-95 on, including my Gate 3 and Gate 4 decisions, my board answers and my fresh-eyes and Apply 1 answers. Each of these changes only where my fresh-eyes answers name the change. Size allocations move as content needs; only the page's 16 MB is fixed (DR-271). Apply 1 ended a net 19,634 bytes over the base page of 15,400,153; if the apply pass's measured net total passes 150,000 bytes, stop and report before going on, and two decisions wait in this order: B03's About page as a plate (its rule rows and export kept), then B28's two slide layouts.

The handles and the web address stay labeled Illustrative while the newsletter and website are on hold (G4-03). Generated images stay narrow (G3-08).

Every fix flagged and not made goes into the deferred fixes register before you hand off (DR-282). My finishing pass from it sits inside Phase 5, after the reviews and before the one full verification run (DR-454).

The guide stays one file.

The bar for everything: a finished brand and guide that look like the work of the best branding and design firm in the world, and that resonate with the public. Use specialized agents, red team reviews and the creative director's scoring, as the handoffs describe.

How to work with me:
- Ask me the questions a good analyst would ask, post a short plan, and wait for my go before building anything new.
- Make routine calls yourself and log them; the D5 series continues.
- Show me boards to review at each stage. B38's answer said its apply chat shows me the drawing before it lands.
- End every reply with a change log: files created, files modified, and where they live.
- Follow the writing rules in CLAUDE.md and chapter 02. No em dashes.
- Never touch source/ or anything I didn't name.
- Move as fast as quality allows, keep agent runs lean since I am on paid credits, and tell me when this chat should hand off to a new one.
- When you hand off, put the next chat's starting prompt in your last reply in a code block, ready to copy and paste, as well as in the handoff file.
```

### Apply 3 and chat 17
V48's section 4 holds the chat 17 prompt; add to its reading list this handoff's section 2D. Apply 3's prompt is written by Apply 2's handoff, from V48's table and this handoff's section 2C.

## 5. Change log of this chat

Files created:
- `work/handoffs/apply-1/` (new folder): `20261210_Apply-1-Brief.md`, `20261210_Apply-1-Board-Brief.md`; the notes of nine owners, `20261210_Apply-1-Research-Notes.md`, `-Accessibility-Notes.md`, `-Design-Notes.md`, `-Editor-Notes.md`, `-Engineer-S-Notes.md`, `-Engineer-C-Notes.md`, `-Dataviz-Notes.md`, `-Clerk-Notes.md` and `20261210_Apply-1-CD-Review.md`; `20261210_Apply-1-Measures.json`, `20261210_Apply-1-Ch19-Results.json`, `20261210_Apply-1-Text-Diff.md`, `20261210_Apply-1-Quick-Check-Log.txt`.
- `work/build/scripts/apply/` (new folder): `apply_measure.py`, `fe_find.py`, `apply_text_diff.py`, `apply1_board_build.py`, `apply1_board_shots.cjs`, `apply1_board_data.py`, and eight `apply1_dv_*` scripts.
- `work/boards/apply-1/` (new folder): `20261210_Apply-1-Board.html`, `board-manifest.json`, `board-shots.json`, `board-data.json`, 153 pictures in `img/`.
- `work/build/guide/specimens/s-02-holds.html`, the new plate "What a piece of ours holds".
- `work/handoffs/phase-5/20261210_Next-Session-Handoff_V49.md` (this handoff).

Files modified:
- The shell and the build: `work/build/guide/shell/guide-shell.css`, `guide-shell.js`; `work/build/scripts/phase-2/guide_build.py`, `guide_check.js`; `work/build/guide/front/where-to-start.json`, `edition.json`.
- Generators and words: in `work/build/scripts/phase-2/`, `guide_editor_ch01.py`, `guide_editor_ch02.py`, `guide_editor_build.py`, `stage_b_identity_ch01.py`, `stage_a_identity_chapters.py`, `stage_a_identity_s03.py`, `stage_a_identity_s08.py`, `stage_b_identity_ch12.py`, `stage_b_ch12_systems_build.py`, `stage_a_systems_ch05.py`, `stage_a_systems_ch06.py`, `stage_b_ch10_build.py`, `apply_systems_ch11.py`, `apply_systems_ch11_ui.py`, `stage_c_ch17_build.py`, `stage_c_ch18_build.py`, `stage_c_ch19_build.py`, `stage_c_ch26_build.py`, `token_table_build.py`; in `work/build/scripts/phase-3/`, `phase3_ch13_build.py`, `phase3_ch14_build.py`, `phase3_ch14_rules_build.py`, `phase3_ch15_build.py`, `selection_guide_build.py`, `maker_b_figure_checks.py`; in `work/build/scripts/phase-4/`, `phase4_ch16_build.py`, `phase4_ch20_build.py`, `phase4_ch21_build.py`, `phase4_ch22_build.py`, `phase4_ch23_build.py`, `phase4_ch24_build.py`, `phase4_ch24_words.py`; `work/handoffs/phase-2/20261106_Voice-Writing-Rules.md`.
- What those generators write: chapter files, entries, manifests, code sets' keys and plates under `work/build/guide/`, for chapters 01 to 03, 05, 06, 08, 10 to 24 and 26.
- Charts: `work/build/chart-kit/specs/s02.json`, `s03.json`, `s08.json`, `s27.json`, `s30.json`.
- The kit, records only: `work/build/app-kit/README.md` (the rotation log) and 28 plates in `work/build/app-kit/plates/` (write time and record of inputs).
- `work/build/tests/tokens/20261106_Token-Test-Results.json`; `work/build/scripts/fresh-eyes/fe_register_rows.py`.
- `work/ledger/20261020_Decision-Log.md` (the sections "Apply 1" and "Apply 1, answered by Dustin": DR-470 to DR-477, D5-34 to D5-263), `20261020_Change-Ledger.md` (C-304 to C-314), `20261116_Deferred-Fixes-Register.md` (a new Apply 1 section of 64 rows; 59 statuses and one sentence in the fresh-eyes section).

Outside the repository: the Apply 1 board, new and private (https://claude.ai/artifact/3gmyiuoVhs4x5HR1ZdJw44); the work tracker's rows `c14r1` (done) and `c14r2` (next).

Not changed: every kit renderer, spec and export; the chart kit's code; the tokens; the identity masters and fonts; the chapters page of record (version 21); `source/` and `deliverables/`.
