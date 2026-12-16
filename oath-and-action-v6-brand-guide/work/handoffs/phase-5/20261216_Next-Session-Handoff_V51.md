# Handoff for the next session: Oath & Action Edition 06 (fifty-first handoff, December 16)


Written December 16, 2026 (UTC), at the close of Apply 3's first sitting. Apply 3 is the last of three apply chats that make Dustin's fresh-eyes answers; it ran out of room after its first stage and its identity board, and Dustin asked for a new chat (DR-504). A new session reads `CLAUDE.md`, then its start-of-session list, then this note. It replaces `work/handoffs/phase-5/20261215_Next-Session-Handoff_V50.md`. V5's sections 3 to 5, section 3 of V8 to V50, and section 3 below hold together. This chat logged DR-489 to DR-504 and D5-570 on; the clerk's notes (`work/handoffs/apply-3/20261215_Apply-3-Clerk-Notes.md`) give the last D5 number and the last C row. The D5 series continues in the next chat. The next chat is Apply 3b (work tracker row `c14r3b`).

**Dustin's answers in this chat.** On the plan (DR-489 to DR-491): page 19's correction sentence ships as a labeled slot that makes no commitment; three leftovers by name (the footer's heads for a screen reader, Rule 18.21's clause, the shell's reset for code stages); go. On the identity board (DR-492 to DR-503), in his words "Yes I accept all, as recommended.", logged as the board's reply line (D5-597): yes to C1, C2, C3, C4, C5 and C6; yes to C6's second question; yes to B35's four pixel fits; option a for B30 at 16 px; yes to T1, T5 and T9. The landing, B26 and the close go to a new chat (DR-504).

## 1. Where things stand

**Stage 1 is built, checked and committed.** The built content is commit 2f223153 (stage 1's closing run is 9440cac8, with the design director's L13 after it): a strict build with 0 warnings, 466 rules, 890 specimens, 15,640,448 bytes. Stage 1 added 45,034 bytes; the apply pass stands at a net 240,295 over the base page of 15,400,153, and the page is 359,552 under 16 MB. A clean copy of that commit builds the same page as the working folder but for the build time. The quick check passed on that clean copy at 1440 and 390 px (0 failures; `work/handoffs/apply-3/20261216_Apply-3-Quick-Check-2-Log.txt`), after an early quick check on the working page passed too (`20261215_Apply-3-Quick-Check-Early-Log.txt`).

**What stage 1 made.** Print: B11's three first labels, B13 (the poster, "You get 90 seconds." at 272 pt, with its access line), B24 and B25 (the brief's pages 1, 3 to 7, 9 to 17 and 19, titled "Who sets the hours?"), B27 (the press rows, in the press build alone), B28 (the explainer's back in two columns, two new slides, the letter's inside address and second sheet), B29's cover with today's B master, chart S106's guide, and eleven package A findings. The guide: Rule 12.7's Place row (DR-486); Rule 04.8 with its plates, B30's rule rows, chapter 03's opener, Rule 04.7's raised B, Rule 08.2's "Never a control", Rule 10.9's two additions; Rule 18.21's clause and the shell's reset (DR-490). The kit: the docket number spoken at 69 seconds and 183 words, with two new pace checks (DR-487); the footer's heads (DR-490); B's rise on every tile; the atlas record kept whole on a one-plate build; the report renderer's three repairs.

**The exports.** Against the commit this chat started on (ed4f1708): of 225 files, 158 are the same, 60 moved, 5 are new and 2 are gone, the two slide pictures renamed so the files follow the deck's order (`20261216_Apply-3-Stage-1-Closing-Run-Log.txt`; each moved export with its decision and region is in Engineer P's and Engineer V's notes). The new files are two slide pictures, the letter's second sheet proof and its entries. veraPDF passes six of seven reading PDFs; the seventh is the LinkedIn document, A43, which is G4-07 and chat 17's.

**The identity board is answered.** `work/boards/apply-3/20261215_Apply-3-Identity-Board.html`, published privately at https://claude.ai/artifact/Qe8cB1S6ntMD5JVXdtdNvf (slug bf716573-8f7b-4007-84be-bf7b67fdecec, version 1797382363-c801). It is built by `apply3_identity_manifest.py` (which applies `work/boards/apply-3/identity-editor-rows.json`) and `apply3_identity_board_build.py --check`. The creative director would sign every drawing and scores the board 4, 4, 5, 5, 5, 4. It is not republished after his answers; the decision log holds them.

**Nothing under `work/build/assets/` has changed.** The 58 candidates are in `work/boards/apply-3/candidate-masters/`, each titled as a proposal, with their measures. Every one of them is now approved by name and waits for stage 2.

**Version 21 is still the page of record** (https://claude.ai/artifact/9pWY47rkVa8N2SFwAPExTF). Version 22 is published at the close of Apply 3b.

**The work tracker** (https://claude.ai/artifact/57na3V5WrhNayPNYxXLaHA, slug 215719c0-1fdc-4c4c-9cb6-6d9affec03c5) holds Apply 3's first sitting as done and Apply 3b as next.

**What the team was:** the research lead and the accessibility lead (each on a cheaper model), the design director, the identity designer (the design director's role file with an identity brief), the editor, Engineers P, I and V, the data visualization lead, the creative director, a clerk on a cheaper model, and two small fresh agents (a pixel probe and a copy editor for the board's words). Each owner's notes are in `work/handoffs/apply-3/`. The agents of this chat cannot be resumed from a new chat; a new run reads its owner's notes.

## 2. Next, in order

### A. Opening, for any next chat
On "Oath & Action Brand Polish - Round 2": `get_environment`, the branch fetched, the setup script's tools proved (Ghostscript, veraPDF at `/opt/verapdf/verapdf`, the Python packages, `work/build/node_modules`, the atlas extract), a strict build matching this chat's closing page (15,640,448 bytes at 2f223153; only the build date and time may differ), the browser gate copied from `work/build/scripts/phase-4/browsers_gate.sh` into scratch and proved, and the export compare on the unchanged tree. Save a copy of the starting exports and plates in scratch (`git archive`), since every stage 2 proof compares with them. Read DR-465 to the last DR row before the plan. Then post a short plan, with any questions, and wait for Dustin's go.

### B. Apply 3b, stage 2: the masters land
Everything here is approved by name (DR-467, DR-492 to DR-503). The landing list is the identity designer's "Contracts" section in `work/handoffs/apply-3/20261215_Apply-3-Identity-Notes.md`, with `work/build/scripts/apply/apply3_identity_land.py` and its map; Engineer I's contracts C1 to C6 in its notes say where each master's file name is read, how the sprite is built and what the build and the guide check will ask.

- **Assets.** C1's two smooth lockmarks with their White twins and L3's print lockup; C2's two small wordmarks and the ten files cut from them; C3's seven lockup files and twins; C4's straight edge in every master that carries B's display outline (17 files in use); C5's hinge diagram; B35's four 48 px fits in two editions, the line from 2x (5.33 units on the pillar row, 4.3 units on the 24 px symbols, Market Power on today's line), the two 24 px fits of CL-032 and CL-039 and the Search ring.
- **The guide.** The editor's stage 2 rows J1 to J35 in `20261215_Apply-3-Editor-Notes.md`: Rules 08.1 and 08.2 (C1), Rule 03.1's sentence and Width row (A1-ED-7, C2), Rule 03.2's Files line (C3), Rule 04.5 and every line that says IMPACT (C5), Rule 04.3's keyline row by type style with DR-498's sentence and its failure plate in the section style (C6), Rules 09.1, 09.3 and 10.4 (B35), option a's clause in Rules 03.4, 04.1 and 03.6 (DR-500, form J34 with "16 to 19 px"), T1's heading (J31), T5's two rows (J32, J33), and row I19b, "weight" for "ink" in Rule 04.7 (D5-589). Then the plates of chapters 01, 03, 04, 08, 09, 10, 12 and 17, the proofs appendix's avatar plate, the sprite, the shell's fit switch and its masthead with a second wordmark drawing (B30), the masthead's code set with its keys, and the chart card's sign-off in `chart-kit/forms/social-data-card.js`. `Sprites.symbol` writes the line through a custom property, since a rule on the `<use>` cannot set it (Engineer I's contract C3).
- **The kit.** The masters' file names in the report and print renderers; the site's, the atlas's and the email's mastheads, with the email's masthead picture on L3's print lockup; the cards' sign-off; the end frames; C6's floor in `hinge-keyline.mjs` and `social.mjs` (no kit card changes, since every hinge headline in the kit sets at 80 or 110 px; prove it).
- **The proof.** One closing run of every chapter's order (`work/build/scripts/apply/apply3_close_run.sh <label>`; set its scratch path first), then a pixel compare of every moved export against the starting exports, each changed box read against the mark that moved, and every export that draws no changed master the same byte for byte. Rule 08.2's feed test runs again on the new sign-off. The studio's likeness test runs on the four fits.

### C. Apply 3b, stage 3: B26, last and alone
The design director's Spec 17 in its notes and the editor's set 3: in print, a word space of +0.025 em in every display line at 32 pt and above, leaving out dates set as figures (DR-425's precedent); in the title, section and figure styles, the pair after r spanned so it takes the font's own space; Rule 06.4's "After r" row and builders note through the systems chain (chapters 05 to 07), Rule 24.2's rows. It moves a headline in most exports, so its proof is a pixel compare against stage 2's close that shows only display lines moved.

### D. Apply 3b, the close
The strict build with 0 warnings; the kit's checks; veraPDF on every reading PDF; the closing checks with the guide; the quick check and the four-width check (`--no-captures`) on a clean copy of the closing commit; the creative director's rescore of every item Apply 3 changed, B07's accessibility among it; chapter 19's results plate from this pass's own checks; one print of the whole page to PDF from the browser (A1-ES-12); the text diff and the export compare; the closing board, today beside built for each decision (`work/boards/apply-3/20261215_Apply-3-Board.html`, by a script in the form of `apply2_board_build.py`), with the departures section 3 lists; version 22 by patch; the ledgers, the register and the tracker; handoff V52 with chat 17's starting prompt.

**For the closing board, found and not made or made in a nearest form** (each has a register row in the "## Apply 3" section): the name plate at 0:03 is never spoken (AL3-1); the atlas title slide 2 quotes is not in the V7 model file; the three press figures are the studio's own and wait on a printer; the true-size plates of Rules 04.8 and 12.2 open left of the beak on a phone (EI3-8); the tracker's names break alike by width, with a guard (A3-DV-3); the explainer's deck and the back's record note were trimmed to fit; Rule 04.7 says "weight" where the finding said "ink"; chapter 16's video card and chapter 25's introduction changed with the facts beside them; the two slide pictures were renamed.

### E. Chat 17, after Apply 3b
V48's section 2C, V49's section 2D and V50's section 2C hold. From this chat it gains the register's rows marked for chat 17 in the "## Apply 3" section, among them the tracker's true key in `step-tracker.js`, the data visualization lead's four chart rows, and the atlas title on slide 2 at the data refresh.

## 3. Working notes added this chat

- **Compare a plate between two builds only at the same depth.** The guide's page is 2.4 million px tall, and Chromium blends an edge differently at another depth: a plate with unchanged markup differed by 90 pixels after chapters ahead of it grew. Hide the chapters before the plate in both builds (`work/build/scripts/apply/apply3_px_probe.cjs`, `apply3_px_compare.py`). A pixel proof of a report reader page is read from the exports.
- **A clean copy of a commit needs four things,** two more than V50 named: the atlas extract, `work/build/node_modules` (a link), `work/boards/phase-2/` and `work/boards/phase-3/round-0/palettes/`. `git archive <commit> <those paths and work/build, work/handoffs, work/research, work/ledger, brief, CLAUDE.md> | tar -x` into scratch, then the strict build.
- **A press PDF's identifiers follow the folder it is built in** (A2-EW-8). Use one fixed `--out` folder for every closing run, and tell engineers to build press pieces into it too, or expect a move of about 120 bytes that is no change.
- **The closing run is one script** (`apply3_close_run.sh`): every order, each press PDF alone, the preflight summary, the generators a second time, the strict build, the export and dimension checks, the tracker guard, veraPDF, the compare and the closing checks. About ten minutes.
- **The container restarted three times in four hours.** Disk, scratch and tools survived each; a running check did not. Commit after every owner's report, keep a status note in the repository at each stop (`20261216_Apply-3-Stop-1-Status.md`), and never count a check a restart cut off.
- **The stop hook asks for a commit at every reply while owners write.** A one-line snapshot helper keeps each to a call. Keep replies short while nothing has changed.
- **A reviewer's spec can be the fault.** The poster's frame was specified without its corner ticks, built, shown to Dustin and then found by the same reviewer's second look. Ask each second look to read what the first look specified, and retake any picture a by-name ask shows.
- **Publish a board of many pictures from short paths.** Copy the page and its pictures to scratch as `i.html` and `0.webp`, `1.webp` and so on, and publish with each file's served name: three calls of about 90 files went through, and scratch paths are accepted. The page links each picture to its own file, so pictures cannot be inlined.
- **A fresh copy editor on a cheaper model, with rows a script places,** read a board's 64 KB of words for a fraction of resuming the editor. Its rows go in a rows file the manifest script applies, so a rebuild keeps them.
- **Finding FE2-01 misread a rule it cited** (Rule 04.6's switch). Read the rule a finding leans on before building from it.
- **Times:** the quick check took 42 to 55 minutes, the closing run 10, the strict build 20 seconds, the board's own check about a minute. Stage 1 ran from 21:03 to 00:24 UTC, with its looks and fix turns inside that.
- **Cost of resumed owners.** The editor, the identity designer and Engineer P each passed 700,000 tokens. Late small fixes (two captions, one README line, the poster's frame, the board's words) were made by the main session and named as such.

## 4. Starting prompts

### The next chat: Apply 3b

```
I'm continuing the Oath & Action Edition 06 brand guide rebuild. All work is on the branch claude/friendly-brahmagupta-tonmfa in the oathaction/Dustin-s-Command-Center repo, in the folder oath-and-action-v6-brand-guide/. Fetch that branch and work from it. Keep committing and pushing to it unless I say otherwise.

I approved Gate 4 in chat 16b (G4-01 to G4-11). A fresh-eyes elevation review then ran in its own session (DR-458 to DR-464), and I accepted its plan on December 10 (DR-465 to DR-469). Apply 1 made the part of my answers that lives in the guide's own chapters and shell (DR-470 to DR-477). Apply 2 made the kit's screens (DR-478 to DR-488). Apply 3 began the last part: its first sitting made the report and the print pieces, Rule 12.7's Place row, the docket number spoken at 69 seconds and three leftovers I approved by name (DR-489 to DR-491), then built every identity proposal as a candidate and showed me the identity board. I answered it on December 16: yes to C1 to C6, to C6's second question, to B35's four pixel fits and to T1, T5 and T9, and option a for B30 at 16 px (DR-492 to DR-503). This chat is Apply 3b, as handoff V51 sets it (DR-504): stage 2, the masters land; stage 3, B26 last and alone; then the close and version 22.

Make only what I approved. B34 and B39 stay held, B36 is not made, and their findings stay in the register. The identity changes are the ones my answers of December 16 name, as the candidates in work/boards/apply-3/candidate-masters/ draw them and the identity designer's landing list places them; if a candidate must change to land, show me the change, original beside proposal at actual sizes, before it lands. Page 19's correction sentence stays a labeled slot (DR-489).

This work sits between Gate 4 and Phase 5's first chat. Follow CLAUDE.md. Read the ledgers and work/ledger/20261209_Fresh-Eyes-Elevation-Report.md, sections 5, 7 and 8, then section 9 of work/ledger/20261209_Gate-4-Report.md. Phase 5's own work (my Gate 4 answers G4-06, G4-07 and G4-09, the data refresh, tokens 6.0.0, the export links and the package) stays with chat 17, with the chart pass.

Outcome. The identity masters landed from the approved candidates, with chapters 01, 03, 04, 08, 09, 10, 12 and 17, the sprite, the shell and every renderer that draws a changed master; B26 in print and in the guide's display lines, with chapters 05 to 07 through the systems chain; every kit run order rerun, each press PDF built alone; every export that draws a changed master proved by pixels, each changed box read against the mark that moved, and every other export proved byte for byte against the commit this chat starts on; B26 proved by a pixel compare that shows only display lines moved; veraPDF on every reading PDF; a strict build with 0 warnings; each change measured in bytes before it lands; the closing checks with the guide; the quick check after stage 2 and the four-width guide check (--no-captures) on the final page, each on a clean copy; the creative director's rescore of everything Apply 3 changed, B07's accessibility among it; chapter 19's results plate; one print of the whole page to PDF; the closing board, today beside built; version 22 of the guide published to https://claude.ai/artifact/9pWY47rkVa8N2SFwAPExTF; the ledgers, the register and the work tracker current; and handoff V52 with chat 17's starting prompt. Inputs: everything in work/build/; the candidates and the identity board in work/boards/apply-3/; every owner's notes in work/handoffs/apply-3/ (the identity designer's landing list and Engineer I's contracts first, then the editor's stage 2 and stage 3 rows and the design director's Spec 17); the synthesis map (work/handoffs/fresh-eyes/20261209_Synthesis-Map.json, queried with work/build/scripts/apply/fe_find.py and never read whole); Apply 1's and Apply 2's notes. Skip: the loop page's read-aloud line (DR-488, chat 17); every chart title and redraw (chat 17); the LinkedIn document's PDF/UA step (G4-07, chat 17); and anything my answers did not name. Verify: the strict build, the kit's own checks, veraPDF, the closing checks, the quick check and the four-width check, the closing run by script (work/build/scripts/apply/apply3_close_run.sh), a text diff of the built page that shows only the named words moved (apply_text_diff.py), the export compare (apply_export_compare.py), and Tested and Not tested as separate lists.

Before you do anything else, read these in order:
1. oath-and-action-v6-brand-guide/CLAUDE.md (the studio rules), then its start-of-session reading list: the decision log (from "## Fresh-eyes elevation review, answered by Dustin" to the end; read the DR rows and the main-session rows in full and search the rest), the change ledger (to the last C row), the open questions, and the fresh-eyes report's sections 5, 7 and 8.
2. oath-and-action-v6-brand-guide/work/handoffs/phase-5/20261216_Next-Session-Handoff_V51.md, then section 3 of V5 to V50's handoffs, Apply 3's brief (work/handoffs/apply-3/20261215_Apply-3-Brief.md, the form for this chat's briefs), its main session's notes and its stop 1 status note, the identity designer's notes (Contracts, the landing list), Engineer I's notes (Contracts C1 to C6), the editor's notes (Words for EI, sets 2 and 3), the design director's notes (Spec 17), the creative director's review of the identity board, and the "## Apply 3" section of the deferred fixes register (work/ledger/20261116_Deferred-Fixes-Register.md).

This session should run on the "Oath & Action Brand Polish - Round 2" environment (DR-300). Its setup script installs Ghostscript, veraPDF, the build packages and brotli; prove each tool at the opening. The container restarted three times in Apply 3's first sitting: commit after every owner's report, keep a status note in the repository at each stop, and never count a check a restart cut off. Never ask me to paste a key into the chat.

Nonpartisan means one standard of evidence for everyone, with findings reported as the record shows them, even when they fall more on one side (DR-93). Never manufacture balance. No reader tests with real people before launch (DR-202): every audience reading is simulated and labeled simulated.

Settled and not to be changed: the locked identity of Master Brief section 3, but where my answers of December 16 name a change (DR-492 to DR-500); the Civic Line icons (DR-144) with the redraws and new drawings I approved, and B35's fits and lines as DR-466 and DR-499 give them; Reforms R-01 and R-02 like every other reform (DR-223); the atlas visual system (DR-36); the chart system (DR-52 to DR-61); the chapter 14 coverage plan and build order (DR-62, DR-63); the chart rules of DR-64, with DR-255's one exception; chapter 02's writing rules (DR-73 to DR-83); chapters 01 to 26, the application kit and its exports as approved at Gates 2, 3 and 4 and as Apply 1, Apply 2 and Apply 3's first sitting left them; and every answer I have given from DR-95 on. Each of these changes only where my answers name the change.

On size (DR-483, DR-484): nothing I approved is cut, slimmed or held for file size. Measure each change and report the total; the apply pass stands at a net 240,295 bytes over the base page of 15,400,153, and the page is 359,552 under its 16 MB (DR-271). If the page would pass 16 MB, split the guide or a board into two or more files and show me how before you do.

The handles and the web address stay labeled Illustrative while the newsletter and website are on hold (G4-03). Generated images stay narrow (G3-08).

Every fix flagged and not made goes into the deferred fixes register before you hand off (DR-282). My finishing pass from it sits inside Phase 5, after the reviews and before the one full verification run (DR-454).

The bar for everything: a finished brand and guide that look like the work of the best branding and design firm in the world, and that resonate with the public. Use specialized agents, red team reviews and the creative director's scoring, as the handoffs describe.

How to work with me:
- Ask me the questions a good analyst would ask, post a short plan, and wait for my go before building anything new.
- Make routine calls yourself and log them; the D5 series continues.
- Show me a board at the close, today beside built for each decision, with every place the build left a finding or a candidate.
- Run the quick check on the guide's built page as soon as stage 2's closing run has passed, and the four-width check at the close.
- End every reply with a change log: files created, files modified, and where they live.
- Follow the writing rules in CLAUDE.md and chapter 02. No em dashes.
- Never touch source/ or anything I didn't name.
- Move as fast as quality allows, keep agent runs lean since I am on paid credits (fresh agents that read the owners' notes, small ones for late fixes, the ledgers' clerk on a cheaper model), and tell me when this chat should hand off to a new one.
- Run this chat on Fable 5.2 at High effort.
- When you hand off, put the next chat's starting prompt in your last reply in a code block, ready to copy and paste, as well as in the handoff file.
```

### Chat 17
V48's section 4 holds the chat 17 prompt; add to its reading list V49's section 2D, V50's section 2C and this handoff's section 2E. Apply 3b writes it out whole in V52.

## 5. Change log of this chat

The change ledger's rows from C-335 list every file by owner. In short:

**Created**
- `work/handoffs/apply-3/`: the brief, the main session's notes, each owner's notes, the creative director's review and scores, the clerk's notes, the measures ledger, the two quick checks' logs, stage 1's closing run log, the pixel probe, the text diff and its map, and the stop 1 status note.
- `work/boards/apply-3/`: the identity board, `identity-manifest.json`, `identity-shots.json`, `identity-editor-rows.json`, `candidate-masters/` (58 candidates and their measures) and its pictures in `img/`.
- `work/build/scripts/apply/`: `apply3_identity_*`, `apply3_dv_*`, `apply3_px_probe.cjs`, `apply3_px_compare.py`, `apply3_close_run.sh`.
- In `work/build/exports/phase-4/`: two slide pictures (2-Section, 5-Ask) and the letter's second sheet proof.
- `work/handoffs/phase-5/20261216_Next-Session-Handoff_V51.md` (this file).

**Modified**
- The kit: `renderers/` (`report-page.mjs`, `print-piece.mjs`, `slide-deck.mjs`, `web-site.mjs`, `site-parts.mjs`, `substack.mjs`, `social.mjs`, `favicon-set.mjs`, `video-frame.mjs`), `oa-app.mjs`, `check-dimensions.py`, `tools/` (`press_pdf.py`, `pdf_tags.py`, `atlas_test.py`), `README.md`, specs a38 and a44 to a48, and the plates.
- The generators and words: `work/build/scripts/phase-4/phase4_ch16_build.py`, `phase4_ch23_build.py`, `phase4_ch24_build.py`, `phase4_ch24_words.py`, `phase4_ch25_build.py`, `phase4_ch25_words.py`; `work/build/scripts/phase-2/` builders for chapters 03, 04, 08, 10, 12 and 18.
- The shell's style, the report reader's style, `chart-kit/forms/timeline.js`, chart specs S100, S106 and S110 with their sidecars, and the brief's data file.
- 60 exports in `work/build/exports/phase-4/`, with two slide pictures renamed.
- The ledgers: `work/ledger/20261020_Decision-Log.md`, `20261020_Change-Ledger.md`, `20261116_Deferred-Fixes-Register.md`; `work/build/scripts/fresh-eyes/fe_register_rows.py`.
- The work tracker's database rows.
