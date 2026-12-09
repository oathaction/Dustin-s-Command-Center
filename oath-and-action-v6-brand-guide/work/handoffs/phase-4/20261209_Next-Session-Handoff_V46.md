# Handoff for the next session: Oath & Action Edition 06 (forty-sixth handoff, December 9)

Written December 9, 2026, at the close of chat 16. A new session reads `CLAUDE.md`, then its start-of-session list, then this note. It replaces `work/handoffs/phase-4/20261209_Next-Session-Handoff_V45.md`. V5's sections 3 to 5, section 3 of V8 to V45, and section 3 below hold together. This chat logged DR-437 to DR-453 and D4-1343 to D4-1368 (the main session's D4-1343 to D4-1347 and D4-1350 to D4-1368; the editor's D4-1348 and D4-1349); the change ledger runs to C-294 (C-295 is next). The next chat is chat 16b (work tracker row `c14b`): the Gate 4 report, its board and the Phase 5 proposal.

## 1. Where things stand

Phase 4 is active (Gate 3, G3-01 to G3-09). Chat 16 ran on December 9 on "Oath & Action Brand Polish - Round 2" (DR-300). Every Phase 4 chapter is approved: 16, 20 and 21 (DR-329), 22 and 23 (DR-371), 24 and 25 (DR-422 to DR-436), each with the changes Dustin's answers name, the read's included (DR-442 to DR-453).

**The opening.** The container's setup script stopped at its first line, `apt-get update`, on an Ubuntu mirror mid-sync (exit 100). The main session ran the script with `apt-get update` retried up to four times, exit 0, and saved that script to Round 2 (D4-1343, C-287); a fresh container proves it. Tools: Ghostscript 10.02.1, veraPDF 1.30.4, brotli 1.2.1 with fontTools 4.69.1, the atlas extract (ef1028ac…), axe-core 4.10.2. Keys: FEC, Congress and Census 200. The strict build matched 9f2ef36a's page byte for byte but the build time.

**B2** (DR-435): the whole-run alt rule is on for every application. A35's `x-grid` alt took its period, the only approved alt that moved; every export byte for byte; the README says the rule (D4-1346, D4-1347).

**Before the read** (DR-436, DR-441): chapter 25 prints each switched frame's numbered legend under it, shown while the switch is ticked (CD15d-N1); Rule 25.7's two posters are two named pieces with switches named for their pictures (CD15d-S1); the page carries the host's search tag in the editor's words (MS15d-1).

**The read** (DR-437): the editor found twelve things the seven chapters said two ways (R16-01 to R16-12). Dustin answered "Read list: R16-01 to R16-12 by name as recommended" (DR-442 to DR-453, R16-08 option A), and they are applied (D4-1357 to D4-1361): the colophon's Type row tells B1's font change; Where to start links chapters 20 to 25; "caption zone" in chapters 16 and 23; Rule 06.9 says email narrows to 375 px (through the systems chain, every measured figure the same); chapter 25's intro says what each printed piece shares; "live area" throughout chapters 24 and 25; "Lockmark and tagline" in Rule 22.10; Rule 25.1's legend reads 1 and 2; the bio limits by platform; the name plate above the caption zone; "sign-off" in Rule 20.10; 13.333 in for the slide.

**Two items wait for the Gate 4 board, by name:** R16-13 (the producer's PT16-1: a chart label slot so a producer's explainer and data slide can print "Illustrative data", DR-360) and CL16-1 (A43's LinkedIn document fails PDF/UA-1: no PDF/UA identification and 13 contents untagged; built in chat 14 as a tagged PDF before PDF/UA-1 entered with chat 15's tools). Both change approved work. The register's chat 16 section holds them.

**The creative director** (DR-439) scored only what changed: C25-7 (Rule 25.7's plate) and C25-L (chapter 25's legends). The first look passed C25-7 and failed C25-L on clarity (CD16-M1, which was R16-08); the second look passed C25-L and failed C25-7 on craft (CD16-M2, the photograph form's key chip covering its frame's line), made at the look's own figures (D4-1362). Both items now 4 or more on all six criteria (`work/handoffs/phase-4/20261209_Chat-16-CD-Look.md`, `-CD-Scores.json`).

**The simulated producer** (DR-418, DR-438) made an explainer and a data slide from the README and chapters 24 and 25 alone: 0 faults, every check passed, "made without asking" (simulated, DR-202), with eight guesses logged and rows PT16-1 to PT16-6 (`work/handoffs/phase-4/20261209_Chat-16-Producer-Notes.md`).

**The closing checks** (DR-438), on the page of record and the exports:
- The four-width guide check passed (17:00 to 18:21 UTC, `--no-captures`): 4 widths, 466 rules, 946 specimen stages, 5,678 same-page links, 0 failures (`work/boards/phase-4/chat-16/20261209_Guide-Check-Four-Widths-Results.json`). Its first run stopped at 17:00 on a 30 s page load and was not counted; every page load in `guide_check.js` now waits up to 180 s (D4-1364).
- `work/build/scripts/phase-4/closing_checks.cjs --guide` (new, C-290): 0 failures over the nine web and atlas pages (axe at 1,440, 1,024, 390 and 360 px and in the dark theme at 1,440 and 390; keyboard walks with every stop named and marked; the site's menu and the theme switch by keyboard, remembered after a reload), the working email at 600 and 375 px with images off, the transcript, and the report reader (`20261209_Closing-Checks-Results.json`).
- `check-dimensions.py` 228 of 228; `export_checks.py` 160 of 160 views; the press preflight 0 faults on the five press PDFs; veraPDF PDF/UA-1 passes on A44 to A49's six reading PDFs and fails on A43 (CL16-1).
- Not run: the quick check with photographs (its tests are the four-width check's subset; its photographs time out on the 15 MB page and test nothing, D4-1367). Not tested, as before: Safari, Firefox, real screen readers, mail apps other than the one drawn (DR-279).

**The page of record:** the strict build of commit 5188ac0a's clean worktree, exit 0, 0 warnings, 15,400,150 bytes, 466 rules, 888 specimens, SHA-256 c575265af510163f…, kept as `work/boards/phase-4/chat-16/20261209_Guide-Preview-V21.html` with its build report. Later commits change ledgers, handoffs, results files and `guide_check.js` alone. Chapters over their allocations, reported (DR-271): 16 (104 percent), 20 (104), 21 (192), 25 (102); the chart kit 573,032 against 560,000.

**Version 21:** published privately at 18:24 UTC to https://claude.ai/artifact/9pWY47rkVa8N2SFwAPExTF (version 1796840643-2332, sequence 21) as a patch of version 20 with `index.html` alone; the 70 exports serve version 20's SHA-256s and `index.html` is the page of record plus the host's 364-byte wrapper (D4-1368). Boards 1 to 3 stay as published.

## 2. Next, in order: chat 16b, Gate 4

### A. Opening
On "Oath & Action Brand Polish - Round 2": `get_environment`, the branch fetched, the setup script's tools proved (its first fresh run since C-287's retries), the three key tests, a strict build matching the page of record (15,400,150 bytes; only the colophon's build time may differ), the browser gate copied from `work/build/scripts/phase-4/browsers_gate.sh` into scratch and proved. Then post the plan for the Gate 4 report and board, with any questions, and wait for Dustin's go, as he asks of every chat.

### B. The Gate 4 report
`work/ledger/YYYYMMDD_Gate-4-Report.md`, in the Gate 3 report's form (`work/ledger/20261120_Gate-3-Report.md`) and CLAUDE.md's gate rule 2. Write it against the settled list and Master Brief section 18 before the board is built (V29's note), with sentences that open on words, not codes:
1. **What Phase 4 did:** the seven chapters and the application kit (A01 to A49, 193 exports), by chapter, with the chats that made them. Phase 4 ran in far more chats than section 9's seven (10 to 16 with 11b, 11c, 12b, 13, 13b, 14b, 14c, 14d, 15a, 15b, 15c, 15d); say so plainly, with why.
2. **The pages to open:** the chapters page (version 21), boards 1 to 3, the Gate 4 board.
3. **Rubric scores:** every Phase 4 item's final scores, from each board's rescore and each later look (`20261124_Chat-12b-CD-Rescore.md` and its JSON, `20261202_Chat-14b-CD-Rescore.md`, the chat 15b and 15c files, `20261209_Chat-15d-CD-Scores.json`, `20261209_Chat-16-CD-Scores.json`); every item at 4 or more, or named with its reason.
4. **The evidence:** what the boards asked and how it was met; the weight against 16 MB (15,400,150 bytes; each chapter against its allocation, the five over named, DR-271).
5. **Decisions made:** DR-300 to DR-453 by theme, and the routine calls' count.
6. **Open questions and carried items:** the register's open rows by where they go (Gate 4, Phase 5's finishing pass, relaunch), the relaunch checklist (DR-366), Q-04.
7. **Tested and Not tested:** the closing checks' lists as run (section 1), with Safari, Firefox, real screen readers and email clients other than the one tested listed as not tested (DR-279), and the checks section 9 lists that were not run, if any.
8. **Risks.**
9. **The Phase 5 proposal:** under the Phase 5 prompt (`brief/phase-prompts/20261020_V6-Phase-5-Assembly-Assets-And-Verification.md`) and Master Brief sections 20 to 24: chapters 27 (Assets and downloads) and 28 (Standards checklist) with their allocations; the asset package's tree (section 20) with the chart kit (G3-02) and the application kit's exports (DR-297) in it; tokens 6.0.0 with G3-04's chart roles; the AI builder brief; the change and validation report; the full verification matrix (section 22); Dustin's finishing pass from the register (DR-282) and where it sits; the items already set for Phase 5 (DR-339's Rule 13.4 sentence, DR-372's hinge card, DR-377's Inter weighing, DR-398's L8 minimum, EQ14-1, EQ14-3, DF3, EP15-4, the chat 16 rows); chats and boards, sized from Phase 4's real count; page weight with chapters 27 and 28 inside 16 MB.
10. **At Gate 4 you decide:** Phase 4 as built; R16-13 and CL16-1 by name, each with today's and the proposed change; the Phase 5 proposal; Phase 5's questions with defaults: whether the handles and web address ship labeled Illustrative while the newsletter and website are on hold (DR-365), when the trademark clearance runs (Q-12, "before Phase 5's release"), the photograph commission (Q-04), the number form (ED16-S1), chapter 25's allocation (EN15d-3).
11. **Change log.**

### C. The Gate 4 board
In board 3's form (`work/build/scripts/phase-4/board3_build.py`, DR-368's three groups): the decisions first, settled items marked "Settled work: needs your answer by name", one reply line. The design director as board builder from scratch copies, the editor reading the report and the board's words, the creative director's board review and scores, each with at most one resumed turn (DR-370's form). Publish privately; stop at Gate 4.

## 3. Working notes added this chat

- **A mirror mid-sync stops the setup script.** `set -e` ended the whole script on `apt-get update`'s exit 100. The script now retries; if a fresh container still fails, read `/root/.claude/environment-manager/setup-script-failed` and run the script by hand from the checkouts folder before anything else.
- **A generator that places another chapter's plate runs after that chapter's kit build.** Rule 23.1 places A22, so chapter 23's generator runs a third time after chapter 22's kit build, or the strict build warns (PR-S5).
- **Chapters 05 to 07 rebuild through the systems chain:** `stage_a_systems_build.py probe --out-dir`, `node work/build/scripts/phase-2/stage_a_systems_capture.js` from `work/build`, then `final --out-dir`. Prove afterwards that only the intended chapter file moved and that the measurements file changed its render date alone.
- **A named key place is a request, not an order.** A layer's `lx` and `ly` are tested against every word and mark; where they meet one, the kit takes the nearest free place without a fault. Read where each key landed in the plate after a build. A layer may now also name `chip_h`, a shorter chip.
- **The closing checks live in the repository** (`work/build/scripts/phase-4/closing_checks.cjs`). Two false faults were the script's own, each proved before the fix: a link named by its SVG's `aria-label`, and Chromium passing focus to its own controls between a modal dialog's cycles (seen by the page as the body).
- **veraPDF on every reading PDF, not only the new chapter's.** A43 was never held to PDF/UA-1; the closing checks found it.
- **Anchor ledger inserts on unique text.** "### Main session (continued)" appears in more than one chat's section; append at the end of the log instead.
- **A patch publish can be the page alone.** When every export is byte for byte the last version's, `index.html` is the one file to send; prove the page opens the same export list first.
- **A long check passes the limit of a watcher, not of the check.** The second four-width run took 81 minutes; a waiting loop started for the first run hit its own time limit and was stopped, while the check ran on. Read the check's own log for its exit line.
- **Agents this chat:** the editor (three turns: S1's names and the search tag, the read, the apply words), the creative director (two turns: the look and the second look; the main session checked CD16-M2's crop itself), the producer (one run, beside Dustin's answer). Six runs and resumed turns in all.

## 4. Starting prompt for the new chat

```
I'm continuing the Oath & Action Edition 06 brand guide rebuild. All work is on the branch claude/friendly-brahmagupta-tonmfa in the oathaction/Dustin-s-Command-Center repo, in the folder oath-and-action-v6-brand-guide/. Fetch that branch and work from it. Keep committing and pushing to it unless I say otherwise.

Phase 4 is active. Chat 16 made B2, printed chapter 25's legends, named Rule 25.7's two posters, added the page's search tag, ran the read across the seven Phase 4 chapters and applied my twelve answers (DR-442 to DR-453), passed the closing checks and published the chapters page privately as version 21 (https://claude.ai/artifact/9pWY47rkVa8N2SFwAPExTF). This is chat 16b, as handoff V46 sets it: the Gate 4 report, its board and the Phase 5 proposal. Two items wait for my answer by name on the Gate 4 board: R16-13 (a chart label slot for a producer's explainer and data slide) and CL16-1 (the LinkedIn PDF, A43, and PDF/UA-1).

Before you do anything else, read these in order:
1. oath-and-action-v6-brand-guide/CLAUDE.md (the studio rules), then its start-of-session reading list: the decision log (from "## Gate 3, approved by Dustin" to the end; read the DR rows and the last chat's main-session rows in full and search the rest), the change ledger (to the last C row), the open questions, and the Gate 3 report (work/ledger/20261120_Gate-3-Report.md) in full, since the Gate 4 report takes its form.
2. oath-and-action-v6-brand-guide/work/handoffs/phase-4/20261209_Next-Session-Handoff_V46.md, then section 3 of V5 to V45's handoffs, chat 16's brief (work/handoffs/phase-4/20261209_Chat-16-Brief.md, the form for this chat's briefs), the creative director's chat 16 look and scores, the closing checks' results (work/boards/phase-4/chat-16/), board 3's build script (work/build/scripts/phase-4/board3_build.py, the form for the Gate 4 board), the Phase 5 prompt (brief/phase-prompts/20261020_V6-Phase-5-Assembly-Assets-And-Verification.md), Master Brief sections 5, 6 and 18 to 24, and the deferred fixes register (work/ledger/20261116_Deferred-Fixes-Register.md): the sections for chats 15d and 16, and its open rows.

This session should run on the "Oath & Action Brand Polish - Round 2" environment (DR-300). Its setup script installs Ghostscript, veraPDF, the build packages and brotli, and now retries apt-get update when a mirror is mid-sync (DR-410, D4-1342, D4-1343); prove each tool at the opening. Data keys are saved there: the api.data.gov key for api.open.fec.gov and api.congress.gov, and the Census key as CENSUS_API_KEY. Test each with one request before use. Never ask me to paste a key into the chat.

Nonpartisan means one standard of evidence for everyone, with findings reported as the record shows them, even when they fall more on one side (DR-93). Never manufacture balance.

Settled and not to be changed: the Civic Line icons (DR-144) with the redraws and new drawings I approved (DR-156 to DR-182, DR-207 to DR-211, DR-216, DR-217); Reforms R-01 and R-02 like every other reform (DR-223); the atlas visual system (DR-36); the chart system (Explainer on Newsprint with diverging pair B, DR-52 to DR-61); the chapter 14 coverage plan and build order (DR-62, DR-63); the chart rules of DR-64, with DR-255's one exception; chapter 02's writing rules (DR-73 to DR-83); chapters 13, 14 and 15 as approved at Gate 3, chapters 16, 20 and 21 as approved on board 1 (DR-329), chapters 22 and 23 as approved on board 2 (DR-371), and chapters 24 and 25 as approved on board 3 and after it (DR-422 to DR-436), each with only the changes my answers make by name, the read's included (DR-442 to DR-453); and every answer I have given from DR-95 on, including DR-225 to DR-453, my Gate 3 decisions and my board 1, 2 and 3 answers. Size allocations move as content needs; only the page's 16 MB is fixed (DR-271).

Phase 4 covers these channels by name, each with its own applications and specifications (DR-292): Substack, X (Twitter), Threads, Instagram, YouTube, TikTok, LinkedIn and my own website.

Every fix flagged and not made goes into the deferred fixes register before you hand off (DR-282). I will run a final finishing pass from it when the guide is complete.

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
- `work/handoffs/phase-4/20261209_Chat-16-Brief.md`; the notes `20261209_Chat-16-Editor-Notes.md` and `-Producer-Notes.md`; the creative director's `20261209_Chat-16-CD-Look.md` and `-CD-Scores.json`; this handoff (all in `work/handoffs/phase-4/`).
- `work/boards/phase-4/chat-16/` (new folder): `20261209_Guide-Preview-V21.html`, `20261209_Build-Report-V21.json`, `20261209_Guide-Check-Four-Widths-Results.json`, `20261209_Closing-Checks-Results.json`.
- `work/build/scripts/phase-4/closing_checks.cjs`.

Files modified:
- The kit: `work/build/app-kit/renderers/video-frame.mjs` (B2), `print-piece.mjs` (R16-08, CD16-M2), `kit-frame.mjs` and `lib.mjs` (`chip_h`), `README.md` (EN15d-2, R16-06); plates A04 to A49 and `atlas-test.json`.
- Generators and words: `work/build/scripts/phase-4/phase4_ch16_build.py`, `phase4_ch20_build.py`, `phase4_ch22_build.py`, `phase4_ch23_build.py`, `phase4_ch24_words.py`, `phase4_ch25_build.py`, `phase4_ch25_words.py`; `work/build/scripts/phase-2/stage_a_systems_ch06.py`, `guide_build.py` (the search tag), `guide_check.js` (the 180 s page loads).
- The guide: `work/build/guide/front/edition.json`, `where-to-start.json`; chapters `06-type.json`, `16-photography.json`, `20-web.json`, `22-newsletter-and-email.json`, `23-social-and-video.json`, `24-reports.json`, `25-print.json`; specimens `s-25-1-correct`, `s-25-4-correct` to `s-25-7-correct`, `s-25-opener`; the specimen manifests; `work/handoffs/phase-2/20261106_Stage-A-Systems-Measurements.json` (its render date).
- Ledgers: `work/ledger/20261020_Decision-Log.md` (DR-437 to DR-453, D4-1343 to D4-1368), `20261020_Change-Ledger.md` (C-287 to C-294), `20261116_Deferred-Fixes-Register.md` (the chat 16 section).

Outside the repository: Round 2's setup script (`apt-get update` retried); the chapters page as version 21 (https://claude.ai/artifact/9pWY47rkVa8N2SFwAPExTF).
