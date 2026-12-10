# Handoff for the next session: Oath & Action Edition 06 (forty-ninth handoff, December 10)

**DRAFT, written before Dustin’s answers on the Apply 1 board.** Nine markers in capitals (ANSWERS-AND-NUMBERS, BOARD-ADDRESS, RULE-18-15-LINE, SHORT-TITLES-LINE, RULE-14-20-LINE, TIME-QUICK, TIME-CHAT, APPLY-2-PROMPT, CHANGE-LOG) are filled at the close. Until this paragraph is gone, V48 is the handoff in force.

Written December 10, 2026 (UTC), in Apply 1, the first of three apply chats that make Dustin's fresh-eyes answers. A new session reads `CLAUDE.md`, then its start-of-session list, then this note. It replaces `work/handoffs/phase-5/20261210_Next-Session-Handoff_V48.md`. V5's sections 3 to 5, section 3 of V8 to V48, and section 3 below hold together. This chat logged DR-470 to DR-473 and D5-34 onward (the last numbers are in ANSWERS-AND-NUMBERS below); the change ledger's last row is named there too. The next chat is Apply 2 (work tracker row `c14r2`).

ANSWERS-AND-NUMBERS

## 1. Where things stand

**Apply 1 is built.** It made the part of Dustin's fresh-eyes answers (DR-465 to DR-469) that lives in the guide's own chapters and shell: 44 of package A's 47 findings there, the two answers already given, B11, B12, B14, B15, B17 to B19 and B21 in the parts his plan answers gave this chat (DR-470, DR-471), B33 and B37. The closing commit for the build is 3d8c5558: a strict build with 0 warnings, 466 rules, 889 specimens, 15,419,889 bytes, a net 19,736 over the 15,400,153 bytes Apply 1 started from and 580,111 under 16 MB. The apply pass stops at a net 150,000, so Apply 2 and Apply 3 have about 130,000 between them.

**Version 21 is still the page of record** (`work/boards/phase-4/chat-16/20261209_Guide-Preview-V21.html`, https://claude.ai/artifact/9pWY47rkVa8N2SFwAPExTF). Version 22 is published by patch at the close of Apply 3, as V48 set it. Until then the guide holds a few things that are true only when Apply 2 lands them, each with a register row: Where to start's last step for a newcomer (DR-472, true with B08), chapter 20's row for a Site map (true with B03), and Rule 13.8's row for a first label (the kit's specimens follow in Apply 3).

**No kit renderer, spec or export changed.** Every export is byte for byte as at commit 4131623a: 193 files by SHA-256 before and after each of the kit's eight builds at the close, and none changed by `git diff --name-only 4131623a -- work/build/exports/`. Twenty-eight kit plates moved in their write time and record of inputs alone.

**The board.** `work/boards/apply-1/20261210_Apply-1-Board.html` with 149 pictures in `img/`, built by `work/build/scripts/apply/apply1_board_build.py` from `board-manifest.json` (the cards) and `board-data.json` (the asks, the report panels; written by `apply1_board_data.py`). BOARD-ADDRESS

**What the team was:** the research lead (ten facts from the record, then two more), the accessibility lead (thirteen rulings, then a check of the built page), the design director (ten specs, the look, the board), the editor (the words, the 34 short descriptions, the board's read), Engineer S (the shell and the build), Engineer C (the chapters' code, B37, the kit's run orders), the data visualization lead (six charts), the creative director (one look and a confirmation) and a clerk (the ledgers and the text diff's map). Nine runs with their resumed turns.

## 2. Next, in order

### A. Opening, for any next chat
On "Oath & Action Brand Polish - Round 2": `get_environment`, the branch fetched, the setup script's tools proved (Ghostscript, veraPDF at `/opt/verapdf/verapdf`, the Python packages, `work/build/node_modules`, the atlas extract), a strict build matching this chat's closing page (15,419,889 bytes at 3d8c5558 plus whatever section 1's numbers line names as made after it; only the build date and time may differ), the browser gate copied from `work/build/scripts/phase-4/browsers_gate.sh` into scratch and proved. Read DR-465 to the last DR row before the plan. Then post the plan, with any questions, and wait for Dustin's go.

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
- Rule 18.4's row for the theme switch moves with B02; RULE-18-15-LINE
- SHORT-TITLES-LINE
- Engineer S's contract C4: any script that opens the built guide page and wants it as a reader gets it sets `window.oaAid = 1` before the page's own scripts and waits for the root to lose `oa-loading`. A browser a test tool drives gets the page with the loading aid off. `closing_checks.cjs` has no such line yet.

### C. Apply 3: print and identity
As V48 set it, with from this chat: B11's first labels on the brief's cover, the explainer and the poster (Rule 13.8's row and H03's sentence now ask for them); chart S106's reading guide with A45's back (B19); chapter 19's results plate printed again from version 22's own checks (FE10-03 asked for it twice); the four-width guide check with `--no-captures` on the final page, since this chat's closing run read 1440 and 390 px; a print of the whole page to PDF from the browser, which nobody has run and the guide check does not hold (A1-ES-12).

### D. Chat 17, after the apply chats
V48's section 2C holds. From this chat it gains, each with a register row:
- Chart S08's key (B17): the long words need the unit chart's label column widened in `forms/unit-chart.js`; its table's Direction column says the same two phrases (A1-DV-1, A1-DV-4).
- FE5-21, FE5-18, the kit's new check for a drawing's top edge, and the title guard's list (DR-471). Rule 14.2's row for the top edge is not in the rule yet (A1-ED-3).
- The charts do not yet meet Rule 14.2's three new rows or Rule 14.10's sentence, and Rule 14.10's own plate still prints its reason in the measure line (A1-ED-1, A1-ED-2). RULE-14-20-LINE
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
- **Times:** the four-width guide check took 62 minutes without captures, the quick check TIME-QUICK, the kit's run orders for five chapters about 20 minutes, the strict build 18 seconds. The chat ran about TIME-CHAT.
- **Context:** the main session's context was summarized once mid-chat. Scratch notes of its own calls (`main_calls.md`) and a clerk at the close kept the record whole.

## 4. Starting prompts

### The next chat: Apply 2

```
APPLY-2-PROMPT
```

### Apply 3 and chat 17
V48's section 4 holds the chat 17 prompt; add to its reading list this handoff's section 2D. Apply 3's prompt is written by Apply 2's handoff, from V48's table and this handoff's section 2C.

## 5. Change log of this chat

CHANGE-LOG
