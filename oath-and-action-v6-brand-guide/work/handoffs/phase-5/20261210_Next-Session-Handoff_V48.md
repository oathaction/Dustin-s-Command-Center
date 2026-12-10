# Handoff for the next session: Oath & Action Edition 06 (forty-eighth handoff, December 10)

Written December 10, 2026 (UTC), in the fresh-eyes elevation review session, at its close, after Dustin's answers. A new session reads `CLAUDE.md`, then its start-of-session list, then this note. It replaces `work/handoffs/phase-5/20261209_Next-Session-Handoff_V47.md`. V5's sections 3 to 5, section 3 of V8 to V47, and section 3 below hold together. This session logged DR-458 to DR-469 and D5-01 to D5-33; the change ledger runs to C-303 (C-304 is next). The D5 series continues in the next chat. The next chat is Apply 1 (work tracker row `c14r1`).

## 1. Where things stand

**The fresh-eyes elevation review is done, and Dustin has answered it** (DR-465 to DR-469). He asked for it after Gate 4 (DR-458): thirteen outside specialists, each a separate agent on the session's model, read the whole rebuild cold and then with the record. Its report is `work/ledger/20261209_Fresh-Eyes-Elevation-Report.md`. Its board is https://claude.ai/artifact/TSVbwQvuvTQhxcKYPWmvp8 (version 1796865102-0c89, slug d61cd385-5ef9-4fdf-bbd1-cb617fa14851; its files are `work/boards/fresh-eyes/20261209_Fresh-Eyes-Elevation-Board.html` and `img/`), private.

**What the review holds:**
- 271 findings, each with one outcome by script (`fe_synthesis.py --check`): 47 inside approved scope in the guide's own chapters and shell, 44 inside scope inside an approved export, 2 answers Dustin has already given (DR-291, DR-379), 149 in 39 named decisions on approved work (B01 to B39), 7 in 6 named decisions on locked identity (C1 to C6), 3 for his finishing pass, 15 held for another step, 4 declined with a reason.
- Ten moves, a scorecard of 33 items with the creative director's forecast, and the register's triage of 381 rows by the register analyst (99 already fixed, 35 to elevate now, 142 for the finishing pass, 74 to decline, 31 that need Dustin's word).
- The creative director read the synthesis as red team: 20 decisions accepted, 21 changed, one refused (B36, the Act icon as a raised palm), B20 left to Dustin. Once the sketches existed it ruled on thirteen choices from the drawings (`20261210_CD-Board-Review.md`): the theme switch to the footer (B02), the hinge's motion in today's order with the lever in the new one (B31), the three covers held (B39), and measures for B07, B09, B05 with B08, B11, B26, B35, C1 and B10. It scored the board 4 on all six criteria after one fix turn. The editor read the report (108 rows) and the board's words (51 rows), all placed.
- The board holds 54 studio sketches, today beside proposed. The report's section 5 has a table, "What the first drawings showed", with 24 places where a proposal did not fit as a reviewer specified it; the apply pass takes the measured figure.

**What Dustin was asked.** The report's section 8, and the board's first panel. One reply takes every recommendation:

> Fresh-eyes review: the plan as recommended; and by name, B01 to B19, B21 to B33, B35, B37, B38 and C1 to C6 as recommended; B20, option __.

Seven decisions hold a choice with a studio pick (B02, B04, B13, B16, B25, B29, B32), each in the table under the report's "What you decide". B34 and B39 are held. B36 is not recommended and sits outside the reply line. B20, the editor's disclosure, is his alone, with four options; "as recommended" never reaches it (D4-428, D5-22).

**His answers.** Given on December 10, in the review session: "I accept all recommendations." The main session logged them as the reply line, which names each decision: the plan as recommended (DR-465); B01 to B19, B21 to B33, B35, B37 and B38 with the studio's seven picks and the creative director's measures (DR-466); C1 to C6 (DR-467); B20 as option 4, which he gave no number for and the main session read as the studio's recommendation and told him so (DR-468, D5-32); B34 and B39 held and B36 not made (DR-469). If he names another option for B20, log it as a new DR row; nothing of B20 is built before Apply 2.

**Nothing built has changed.** No chapter, generator, kit file, spec, export or the chapters page moved. Version 21 stands as the page of record (`work/boards/phase-4/chat-16/20261209_Guide-Preview-V21.html`, 15,400,150 bytes, 599,850 under 16 MB). Every proposal on the board is a studio sketch from a scratch copy.

**The apply pass is larger than one chat.** The report's section 7 proposes three apply chats before chat 17, and Dustin approves that plan, or changes it, with his answers.

## 2. Next, in order

### A. Opening, for any next chat
On "Oath & Action Brand Polish - Round 2": `get_environment`, the branch fetched, the setup script's tools proved, the three key tests, a strict build matching version 21's page of record (only the colophon's build time may differ), the browser gate copied from `work/build/scripts/phase-4/browsers_gate.sh` into scratch and proved. Dustin's answers are DR-465 to DR-469; read them before the plan. Then post the plan for the chat, with any questions, and wait for his go.

### B. The three apply chats, as the report's section 7 sets them
Only what Dustin approved is made (DR-465 to DR-469). B34 and B39 stay held, B36 is not made, and their findings stay in the register.

| Chat | What it makes | Ends with |
|---|---|---|
| Apply 1: words, rules and the shell | Package A in the guide's chapters; the two answers already given (DR-291, DR-379); B11, B12, B14, B15, B17 to B19 but S25, B21's rule rows, B33, B37; the shell pass | A strict build and the quick check |
| Apply 2: the kit's screens | B01 to B10, B16, B23, B31, B32, B38, and package A inside the web, atlas, social and video exports; B20's bio inside B03's About page (option 4, DR-468), its words waiting for Dustin's own | Chapters 20 to 23's run orders; the closing checks |
| Apply 3: print and identity | B13, B24 to B30, B35, package C, and package A inside the report and print exports | Chapters 24 and 25's run orders; veraPDF on every reading PDF; the four-width check (`--no-captures`); `closing_checks.cjs --guide`; the creative director's rescore; version 22 by patch to https://claude.ai/artifact/9pWY47rkVa8N2SFwAPExTF |

**The specification for each change** is the finding's own `elevation` cell in `work/handoffs/fresh-eyes/20261209_Synthesis-Map.json` (470 KB; query it by ID or by decision with a short script, never read it whole), as the report's section 5 tables list them, with three later layers that govern where they differ: the creative director's verdict and "what the board must show" for the decision (`20261209_CD-Synthesis-Review.md`, section 3), the editor's repairs to proposed words (`20261209_Editor-Notes.md`, section 2), and Dustin's answer. The board's sketches show one way each change can be drawn; the builders' notes say how each was made and where a reviewer's measure did not fit, and their scratch changes are saved as patches (section 3).

**Rules of the apply pass** (the prompt's step 7 and the report's sections 7 and 8):
- Every change goes through a generator, a words module, a kit spec or a renderer, never an output file. One writer per file.
- Measure each change to a chapter before it lands. If the measured net total passes 150,000 bytes, stop and report; two decisions wait in this order: B03's About page as a plate (its rule rows and export kept), then B28's two slide layouts. B34 and B39 are held already. B26 wraps r in display lines of 32 px and larger alone unless a measure shows the wider form fits.
- Every kit chapter's run order reruns after a renderer changes, and every export no answer names is proved byte for byte (build a press PDF alone, MS16b-2). B26 lands last in its chat, alone, with a pixel comparison that shows only headlines moved. C4 moves fourteen files, so every export that draws ampersand B is proved by pixels.
- Locked identity (C1 to C6): the original master stays in force until the answer is logged, and the proposed masters in `work/boards/fresh-eyes/proposed-masters/` are proposals, never the masters themselves.
- Facts a reviewer wrote from memory are marked "for the research lead" in the map; the research lead reads the record before a word prints. No fact in the report was verified online.
- Words that commit the publication wait for Dustin's own: the correction sentence on the brief's page 19 (B24) and every slot of the About page (B03), which holds no invented funder.
- Each chat ends with the register's rows for anything flagged and not made (DR-282), the ledgers, the tracker and a handoff.

### C. Chat 17, after the apply chats
V47's section 2 holds as written (Gate 4's answers G4-06, G4-07 and G4-09, the items set for Phase 5, the one data refresh, tokens 6.0.0, the export links, the package's first build), with these changes from the plan Dustin approved (DR-465):
- It gains the chart pass: B21's title pass, B22's redraws, and chart S25's title with H09's sentence (the first exception to DR-64 after DR-255's, so it goes to Phase 5 board 1 by name). Every moved chart is shown before and after on Phase 5 board 1.
- The number form (G4-09) runs after the apply chats, so it reads the new words; run `number_form_count.py` again first, since its 147 places will have moved.
- The card with a hinge headline (DR-372) takes the cropped ampersand B for first frames with it (FE1-12).
- Tokens 6.0.0 gains a higher-contrast block (FE10-11) and a plain header (FE13-14), each by name there.
- Its strict build matches version 22, the apply pass's page of record, in place of version 21.

### D. Model and effort
Dustin asked on December 10 whether Opus 5.5 at extra-high effort would hold the quality of Fable 5.2, which this session ran on at extra-high effort. The main session's advice, as given in its last reply, with no test of Opus 5.5 run on this project:
- Fable 5.2 is the more capable tier, and nobody can promise the same quality from the tier below it.
- The cheaper change with the least risk is to keep Fable 5.2 and lower its effort from extra-high to high for the apply chats. Anthropic's guidance for Fable 5.2 says to start at high and to use extra-high only where a gain is measured.
- If he tries Opus 5.5, Apply 1 is the place: its changes are specified word for word and proved by a strict build and a text diff. The creative director and any red-team reviewer should still run on Fable 5.2.
- Apply 2, Apply 3 and the Phase 5 reviews stay on Fable 5.2: renderers, layout fits, locked-identity masters and scoring need the most judgment.
The choice is his, made when he starts each chat.

## 3. Working notes added this chat

- **The evidence pack is scratch and is rebuilt by script.** `work/build/scripts/fresh-eyes/fe_capture.cjs` (every plate at 1440 px light at 2x, 390 px light at 2x and 1440 px dark at 1x; `CH=03,04` limits it), `fe_capture_web.cjs` (the nine web and atlas exports at four widths in both themes, their states, the guide's first screens, the identity masters) and `fe_pack.py` (reading tiles of 1,568 px or less, PDF pages, text extracts, the index). About 70 minutes on 4 cores, 1.7 GB.
- **Chart plates draw as they scroll into view and grow.** A capture that sizes the viewport before the plate has drawn cuts it short: 97 plates were cut on the first run (D5-09). `shot()` scrolls first, waits until the height is steady, sizes the viewport to the plate and shoots again if the plate grew.
- **The guide's own page is light only** (D2-1133). Plates flip to Charcoal under `data-oa-theme="dark"`; a "dark" capture of the shell is a copy of the light one (D5-12).
- **Reading pictures stay at 1,568 px a side or less.** `crop.py` cuts and enlarges a region; a contact sheet of thumbnails reads a whole board in a few pictures.
- **A cold read before the record works.** Part 1 of the reviewers' brief is its first 70 lines; each reviewer wrote "First impressions" from its cold-read list before it read the rubric, the settled list or the record. Thirteen ran in parallel inside an hour once the pack existed, 15 to 28 minutes each.
- **A synthesis by script keeps every count honest.** `fe_findings.py` checks each review's form; `fe_synthesis.py` gives every finding one outcome and fails on an unmapped ID; `fe_report_fill.py` fills the report's tables from it, so no count is typed. Python strings in `fe_synthesis.py` hold real curly apostrophes: a patch that writes `’` as six characters will not match.
- **Measure a proposed headline before recommending it.** The first draft recommended a poster headline at a size the sheet cannot hold; the creative director measured it with the kit's own font file (D5-20).
- **Name every decision a bundle touches.** Search the decision log for the rule number and the piece before a recommendation goes to Dustin: DR-372, DR-425 and DR-330 were each missing from a first draft, and DR-330 made the card keyline's floor locked identity (C6).
- **A settled answer reopened is set apart with its whole record.** B20 carries DR-100's second sentence, DR-357 as the studio's own recommendation, and four options; the reply line names it apart.
- **A container restart stops background agents.** Each resumed from its own transcript by a message to its agent id (names no longer resolve). The repository and scratch survived this time; commit and push agents' files as they write, since scratch is not promised.
- **Sketch patches are saved.** Each builder's scratch changes to the kit, the chart kit and the generators are in `work/handoffs/fresh-eyes/20261210_Sketch-Screens.patch` (9 files), `20261210_Sketch-Print.patch` (6) and `20261210_Sketch-Identity.patch` (2), as `diff -ruN` output against the last commit's `work/build` (paths `a/` and `b/`). They are sketches: the apply pass writes each change afresh in its renderer and reads the patch for the measures. Sketches drawn by script or by hand have no patch (on screens B04, B06, B07, B15, B31, B32 and B33; B26's tagline; most identity sheets), and the builders' notes say how each was made. The scratch copies themselves end with the container.
- **A table added to the report can break a script that reads it.** The register script matched any row that opens with a decision's code, so a new table and section 8's choices table overwrote its "Today and proposed" words. It now reads one named table. Check each reader of the report after its shape changes.
- **A board of pictures publishes from files.** `publish_files` took the page as `index.html` and 194 pictures under `img/` in one call (the limit is 256 files and 64 MiB). The board's script builds without the check unless `--check` is passed, and a build without it prints "not yet run on this build", so the last build before publishing runs with `--check`.
- **Today beside proposed needs each figure at its picture's width.** The board's first build stacked them, and the creative director scored craft 3 for that alone.
- **The UTC date turned to December 10 during the session.** Files named in a brief written on December 9 keep that date; files first written after midnight UTC take December 10.
- **Agents this chat:** thirteen reviewers (two resumed once for more findings), the creative director (three turns: the red team of the synthesis, the board's score with thirteen rulings, and a short confirmation after the fix turns), the editor (two turns: the report, then the board's words), the design director as three board builders (one run each, resumed once after the restart, and one fix turn each). The board went up after the main session read a contact sheet of every picture.

## 4. Starting prompts

### The next chat: Apply 1

```
I'm continuing the Oath & Action Edition 06 brand guide rebuild. All work is on the branch claude/friendly-brahmagupta-tonmfa in the oathaction/Dustin-s-Command-Center repo, in the folder oath-and-action-v6-brand-guide/. Fetch that branch and work from it. Keep committing and pushing to it unless I say otherwise.

I approved Gate 4 in chat 16b (G4-01 to G4-11). A fresh-eyes elevation review then ran in its own session (DR-458 to DR-464): thirteen outside reviewers, a synthesis, the creative director's red team and an elevation board at https://claude.ai/artifact/TSVbwQvuvTQhxcKYPWmvp8. This chat is Apply 1, the first of three apply chats that make my answers before chat 17, as handoff V48 sets it: package A in the guide's chapters, the two answers I had already given (DR-291, DR-379), decisions B11, B12, B14, B15, B17 to B19 but chart S25, B21's rule rows, B33 and B37, and the shell pass.

My answers on the fresh-eyes board, given on December 10 and logged as DR-465 to DR-469: I accepted all recommendations, which is the plan as recommended; by name, B01 to B19, B21 to B33, B35, B37, B38 and C1 to C6 as recommended; and B20, option 4. Read them in the decision log before the plan. Make only what I approved. B34 and B39 stay held, B36 is not made, and their findings stay in the register.

This work sits between Gate 4 and Phase 5's first chat. Follow CLAUDE.md. Read the ledgers and work/ledger/20261209_Fresh-Eyes-Elevation-Report.md in full, then section 9 of work/ledger/20261209_Gate-4-Report.md. Phase 5's own work (my Gate 4 answers G4-06, G4-07 and G4-09, the data refresh, tokens 6.0.0, the export links and the package) stays with chat 17.

Outcome. The guide's chapters and shell carrying Apply 1's changes: a strict build with 0 warnings, each change measured in bytes before it lands, the quick check passed, the ledgers, the register and the work tracker current, and handoff V49 with Apply 2's starting prompt. Inputs: everything in work/build/; the report; the synthesis map (work/handoffs/fresh-eyes/20261209_Synthesis-Map.json, queried by script and never read whole); the creative director's review, the editor's notes and the board builders' notes in work/handoffs/fresh-eyes/. Skip: every kit renderer, spec and export (Apply 2 and Apply 3), every chart title and redraw (chat 17), and anything my answers did not name. Verify: the strict build, the quick check, a text diff of the built page that shows only the named words moved, and Tested and Not tested as separate lists.

Before you do anything else, read these in order:
1. oath-and-action-v6-brand-guide/CLAUDE.md (the studio rules), then its start-of-session reading list: the decision log (from "## Gate 4, approved by Dustin" to the end, which closes with "## Fresh-eyes elevation review"; read the DR rows and that section's main-session rows in full and search the rest), the change ledger (to the last C row), the open questions, and the fresh-eyes report in full.
2. oath-and-action-v6-brand-guide/work/handoffs/phase-5/20261210_Next-Session-Handoff_V48.md, then section 3 of V5 to V47's handoffs, the creative director's review (work/handoffs/fresh-eyes/20261209_CD-Synthesis-Review.md, section 3), the editor's notes (work/handoffs/fresh-eyes/20261209_Editor-Notes.md, section 2), the reviewers' brief (work/handoffs/fresh-eyes/20261209_Fresh-Eyes-Brief.md, the form for this chat's briefs), and the fresh-eyes section of the deferred fixes register (work/ledger/20261116_Deferred-Fixes-Register.md).

This session should run on the "Oath & Action Brand Polish - Round 2" environment (DR-300). Its setup script installs Ghostscript, veraPDF, the build packages and brotli, and retries apt-get update when a mirror is mid-sync (DR-410, D4-1343, D4-1370); prove each tool at the opening. Data keys are saved there; this chat needs none. Never ask me to paste a key into the chat.

Nonpartisan means one standard of evidence for everyone, with findings reported as the record shows them, even when they fall more on one side (DR-93). Never manufacture balance. No reader tests with real people before launch (DR-202): every audience reading is simulated and labeled simulated.

Settled and not to be changed: the locked identity of Master Brief section 3; the Civic Line icons (DR-144) with the redraws and new drawings I approved (DR-156 to DR-182, DR-207 to DR-211, DR-216, DR-217); Reforms R-01 and R-02 like every other reform (DR-223); the atlas visual system (DR-36); the chart system (Explainer on Newsprint with diverging pair B, DR-52 to DR-61); the chapter 14 coverage plan and build order (DR-62, DR-63); the chart rules of DR-64, with DR-255's one exception; chapter 02's writing rules (DR-73 to DR-83); chapters 01 to 15, 17 to 19 and 26 as approved at Gates 2 and 3; chapters 16 and 20 to 25, the application kit and its exports as approved at Gate 4 (G4-01); and every answer I have given from DR-95 on, including DR-225 to DR-469, my Gate 3 and Gate 4 decisions and my board answers. Each of these changes only where my fresh-eyes answers name the change. Size allocations move as content needs; only the page's 16 MB is fixed (DR-271). If the apply pass's measured net total passes 150,000 bytes, stop and report before going on, as the report's section 7 sets it.

The handles and the web address stay labeled Illustrative while the newsletter and website are on hold (G4-03). Generated images stay narrow (G3-08). Words that commit the publication wait for my own: the correction sentence and every slot of the About page.

Every fix flagged and not made goes into the deferred fixes register before you hand off (DR-282). My finishing pass from it sits inside Phase 5, after the reviews and before the one full verification run (DR-454).

The guide stays one file.

The bar for everything: a finished brand and guide that look like the work of the best branding and design firm in the world, and that resonate with the public. Use specialized agents, red team reviews and the creative director's scoring, as the handoffs describe.

How to work with me:
- Ask me the questions a good analyst would ask, post a short plan, and wait for my go before building anything new.
- Make routine calls yourself and log them; the D5 series continues.
- Show me boards to review at each stage.
- End every reply with a change log: files created, files modified, and where they live.
- Follow the writing rules in CLAUDE.md and chapter 02. No em dashes.
- Never touch source/ or anything I didn't name.
- Move as fast as quality allows, keep agent runs lean since I am on paid credits, and tell me when this chat should hand off to a new one.
- When you hand off, put the next chat's starting prompt in your last reply in a code block, ready to copy and paste, as well as in the handoff file.
```

### Chat 17, after the apply chats (revised from V47)

```
I'm continuing the Oath & Action Edition 06 brand guide rebuild. All work is on the branch claude/friendly-brahmagupta-tonmfa in the oathaction/Dustin-s-Command-Center repo, in the folder oath-and-action-v6-brand-guide/. Fetch that branch and work from it. Keep committing and pushing to it unless I say otherwise.

I approved Gate 4 in chat 16b (G4-01 to G4-11), and Phase 5 is active. A fresh-eyes elevation review then ran (DR-458 to DR-464), and three apply chats made my answers on its board; version 22 is the page of record. This is chat 17, Phase 5's first chat, as the latest handoff sets it: my Gate 4 answers made (R16-13's chart label slot, CL16-1's PDF/UA step for the LinkedIn document, and the number form, which now reads the apply pass's words), the items already set for Phase 5, the chart pass my fresh-eyes answers approved (B21's titles, B22's redraws, and chart S25's title with H09's sentence), the one data refresh, tokens 6.0.0, the export links pointed into the package, and the package's first build.

This is Phase 5 of the Oath & Action Edition 06 commission. Follow CLAUDE.md. Read the ledgers, work/ledger/20261209_Gate-4-Report.md and section 7 of work/ledger/20261209_Fresh-Eyes-Elevation-Report.md, then Master Brief sections 20 to 24. Work only within the approved Phase 5 proposal and my fresh-eyes answers.

Gate 4 decisions: "Gate 4: items A1 to A5 and C1 as recommended; and by name, items B1, B2, B3 and B4 as recommended." (G4-01 to G4-11 in the decision log; the report's section 9 is the approved proposal, with my finishing pass inside Phase 5 before the one full verification run.) My fresh-eyes answers are DR-465 to DR-469 in the decision log.

Outcome. The three final deliverables in deliverables/, named with the execution date:
1. YYYYMMDD_Oath-And-Action-Brand-Guide_V6.html, one self-contained file under 16 MB
2. oath-and-action-v6-asset-package/, structured as in Master Brief section 20, with the asset index and the AI builder implementation brief
3. YYYYMMDD_Oath-And-Action-V6-Change-And-Validation-Report.md
Inputs: everything in work/build/, the ledgers and the gate reports. Skip: no new design work beyond fixes found in verification; a PDF of the guide only if I ask for one. Verify: run the full matrix in Master Brief section 22 on the final file and package, and show completed checks and checks the environment could not run as separate lists.

Before you do anything else, read these in order:
1. oath-and-action-v6-brand-guide/CLAUDE.md (the studio rules), then its start-of-session reading list: the decision log (from "## Gate 3, approved by Dustin" to the end; read the DR and G4 rows and the last chat's main-session rows in full and search the rest), the change ledger (to the last C row), the open questions, and the Gate 4 report (work/ledger/20261209_Gate-4-Report.md) in full.
2. The latest handoff in oath-and-action-v6-brand-guide/work/handoffs/phase-5/ (the highest V number), then section 2 of V47 and V48, section 3 of V5 to the latest, chat 16b's brief (work/handoffs/phase-4/20261209_Chat-16b-Brief.md, the form for this chat's briefs), the Phase 5 prompt (brief/phase-prompts/20261020_V6-Phase-5-Assembly-Assets-And-Verification.md), Master Brief sections 5, 6 and 18 to 24, the Gate 2 report's section 9 on the data refresh, and the deferred fixes register (work/ledger/20261116_Deferred-Fixes-Register.md): the sections for chats 16 and 16b with Gate 4's answers, the fresh-eyes section, and its rows named for Phase 5.

This session should run on the "Oath & Action Brand Polish - Round 2" environment (DR-300). Its setup script installs Ghostscript, veraPDF, the build packages and brotli, and retries apt-get update when a mirror is mid-sync (DR-410, D4-1343, D4-1370); prove each tool at the opening. Data keys are saved there: the api.data.gov key for api.open.fec.gov and api.congress.gov, and the Census key as CENSUS_API_KEY. Test each with one request before use; the data refresh needs them. Never ask me to paste a key into the chat.

Nonpartisan means one standard of evidence for everyone, with findings reported as the record shows them, even when they fall more on one side (DR-93). Never manufacture balance.

Settled and not to be changed: the Civic Line icons (DR-144) with the redraws and new drawings I approved (DR-156 to DR-182, DR-207 to DR-211, DR-216, DR-217); Reforms R-01 and R-02 like every other reform (DR-223); the atlas visual system (DR-36); the chart system (Explainer on Newsprint with diverging pair B, DR-52 to DR-61); the chapter 14 coverage plan and build order (DR-62, DR-63); the chart rules of DR-64, with DR-255's one exception and any my fresh-eyes answers name; chapter 02's writing rules (DR-73 to DR-83); chapters 13, 14 and 15 as approved at Gate 3; chapters 16 and 20 to 25, the application kit and its exports as approved at Gate 4 (G4-01), each with only the changes my answers make by name (G4-06 to G4-09 and my fresh-eyes answers); and every answer I have given from DR-95 on, including my Gate 3 and Gate 4 decisions, my board 1, 2 and 3 answers and my fresh-eyes answers. A refreshed figure or a moved chart comes to me before and after on Phase 5 board 1. Size allocations move as content needs; only the page's 16 MB is fixed (DR-271).

Phase 4 covered these channels by name, each with its own applications and specifications (DR-292): Substack, X (Twitter), Threads, Instagram, YouTube, TikTok, LinkedIn and my own website. The handles and the web address stay labeled Illustrative while the newsletter and website are on hold (G4-03).

Every fix flagged and not made goes into the deferred fixes register before you hand off (DR-282). My finishing pass from it sits inside Phase 5, after the reviews and before the one full verification run (DR-454).

The guide stays one file.

The bar for everything: a finished product that looks like it was made by the best branding and design firm in the world. For the report and print templates in particular: exceptional, like a product from a globally renowned branding and design firm, far better than V5's. Use specialized agents, red team reviews and the creative director's scoring, as the handoffs describe.

How to work with me:
- Ask me the questions a good analyst would ask, post a short plan, and wait for my go before building anything new.
- Make routine calls yourself and log them.
- Show me boards to review at each stage.
- End every reply with a change log: files created, files modified, and where they live.
- Follow the writing rules in CLAUDE.md and chapter 02. No em dashes.
- Never touch source/ or anything I didn't name.
- Move as fast as quality allows, keep agent runs lean since I am on paid credits, and tell me when this chat should hand off to a new one.
- When you hand off, put the next chat's starting prompt in your last reply in a code block, ready to copy and paste, as well as in the handoff file.
```

## 5. Change log of this chat

Files created:
- `work/ledger/20261209_Fresh-Eyes-Elevation-Report.md`.
- `work/handoffs/fresh-eyes/` (new folder): `20261209_Fresh-Eyes-Brief.md`; thirteen reviews, `20261209_FE1-Brand-Strategist-Review.md` to `20261209_FE13-Register-Analyst-Review.md`; `20261209_Synthesis-Map.json`; `20261209_CD-Synthesis-Review.md`, `20261209_CD-Projected-Scores.json`, `20261210_CD-Board-Review.md`, `20261210_CD-Board-Scores.json`; `20261209_Board-Brief.md`; `20261209_Board-Builder-Screens-Notes.md`, `20261209_Board-Builder-Print-Notes.md`, `20261209_Board-Builder-Identity-Notes.md`; `20261209_Editor-Notes.md`; `20261210_Sketch-Screens.patch`, `20261210_Sketch-Print.patch`, `20261210_Sketch-Identity.patch`.
- `work/build/scripts/fresh-eyes/` (new folder): `fe_capture.cjs`, `fe_capture_web.cjs`, `fe_pack.py`, `fe_slices.json`, `crop.py`, `fe_findings.py`, `fe_synthesis.py`, `fe_report_template.md`, `fe_report_fill.py`, `fe_report_values.json`, `fe_scorecard.json`, `fe_register_rows.py`, `elevation_board_build.py`.
- `work/boards/fresh-eyes/` (new folder): `20261209_Fresh-Eyes-Elevation-Board.html`, `sketches-screens.json`, `sketches-print.json`, `sketches-identity.json`, 194 pictures in `img/`, 16 proposed masters in `proposed-masters/`.
- `work/handoffs/phase-5/20261210_Next-Session-Handoff_V48.md` (this handoff).

Files modified:
- `work/ledger/20261020_Decision-Log.md` (the new section "Fresh-eyes elevation review": DR-458 to DR-464 and D5-01 to D5-31; then "answered by Dustin": DR-465 to DR-469, D5-32 and D5-33), `20261020_Change-Ledger.md` (C-301 to C-303), `20261116_Deferred-Fixes-Register.md` (one new section at its end, 160 rows; no earlier row changed).

Outside the repository: the elevation board, new and private (https://claude.ai/artifact/TSVbwQvuvTQhxcKYPWmvp8); the work tracker's rows (`c14r` done and answered; `c14r1` to `c14r3` approved; `c15`'s note; Phase 5's estimate; the footer).

Not changed: every chapter, generator, kit file, content file, export and the chapters page; `source/` and `deliverables/`.
