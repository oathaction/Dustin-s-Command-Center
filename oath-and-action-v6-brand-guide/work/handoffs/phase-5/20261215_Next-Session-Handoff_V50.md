# Handoff for the next session: Oath & Action Edition 06 (fiftieth handoff, December 15)


Written December 15, 2026 (UTC), at the close of Apply 2, the second of three apply chats that make Dustin's fresh-eyes answers. Apply 2 was built on December 10, and Dustin answered its board on December 15. A new session reads `CLAUDE.md`, then its start-of-session list, then this note. It replaces `work/handoffs/phase-5/20261210_Next-Session-Handoff_V49.md`. V5's sections 3 to 5, section 3 of V8 to V49, and section 3 below hold together. This chat logged DR-478 to DR-488 and D5-264 to D5-569; the change ledger runs to C-334 (C-335 is next). The D5 series continues in the next chat. The next chat is Apply 3 (work tracker row `c14r3`).

**Dustin's answers in this chat.** On the plan (DR-478 to DR-482): QA2-1 to QA2-5 as recommended. During the build (DR-483, DR-484): nothing approved is cut, slimmed or held for file size, and a board or the guide may be split into two or more files where size would otherwise cut content. On the board (DR-485 to DR-488), in his words "Apply 2 board: by name, B38 as built: yes; Rule 12.7's Place row takes the new words: yes; the docket number: spoken, at 69 seconds; the read-aloud line names the variable first: yes.": the report reader stays as built; Rule 12.7's Place row takes the new words, in Apply 3; the voice says the end frame's docket number and the cut runs 69 seconds, in Apply 3; the loop page's read-aloud line names the variable first, in chat 17.

## 1. Where things stand

**Apply 2 is built.** It made decisions B01 to B10, B16, B23, B31, B32 and B38, package A inside the web, atlas, email, social and video exports, B20's bio as a slot of B03's About page, and what Apply 1 passed on. The closing commit for the build is 579c5690: a strict build with 0 warnings, 466 rules, 890 specimens, 15,595,414 bytes. Apply 2 added 175,627 bytes; with Apply 1's 19,634 the apply pass stands at a net 195,261 over the base page of 15,400,153, and the page is 404,586 under 16 MB. A clean checkout of that commit builds the same page as the working folder but for the minute in the build time. The quick check passed on that clean copy at 1440 and 390 px (0 failures; `work/handoffs/apply-2/20261210_Apply-2-Quick-Check-Log.txt`), after a first run on commit 732ce643 failed 11 times under seven kinds (`20261210_Apply-2-Quick-Check-First-Log.txt`, D5-538). A text diff against this chat's starting build maps every one of 129 changed units to the finding, decision or answer that made it (`work/handoffs/apply-2/20261210_Apply-2-Text-Diff.md`).

**The 150,000-byte stop no longer holds work back (DR-483, DR-484).** The pass went past it in this chat, and Dustin answered that nothing approved is cut for size. The page's own limit of 16 MB (DR-271) is the next wall. Apply 3 measures each change as before and reports the total. If the page would pass 16 MB, the guide splits into two or more files and Dustin sees the way to split before it happens; chapters 27 and 28 (about 400,000 bytes, chat 18) are the first place that is likely.

**Why the estimates missed.** The findings priced each change as words. The guide shows each kit page as several frames, and each frame repeats the new markup; a live code set prints twice. Measured costs ran three to six times the estimates. Apply 3's estimate of 50,000 to 60,000 will likely run over the same way.

**Version 21 is still the page of record** (`work/boards/phase-4/chat-16/20261209_Guide-Preview-V21.html`, https://claude.ai/artifact/9pWY47rkVa8N2SFwAPExTF). Version 22 is published at the close of Apply 3.

**The exports.** Against the commit this chat started on (f2c641cf): of 220 files, 86 are the same byte for byte, 107 moved and 27 are new (`work/handoffs/apply-2/20261210_Apply-2-Export-Compare.json`). Every file of the research brief and the print pieces (A44 to A49, 42 files) and of the two studio samples (A01, A02) is the same. The new files are the About page with its six pictures, the calendar file for the comment deadline and 19 video files. Each moved export is listed in its engineer's notes with the decision that moved it.

**B38 and B03 sit in commits of their own**, so either can be taken out whole: `git log --grep=B38` and `git log --grep=B03` list them. The About page's plate also has a switch, `ABOUT_PLATE` in `phase4_ch20_build.py`.

**The board.** `work/boards/apply-2/20261210_Apply-2-Board.html` with its pictures in `img/`, built by `work/build/scripts/apply/apply2_board_build.py` from `board-manifest.json` (the cards) and `board-data.json` (the asks and the report panels, written by `apply2_board_data.py`). Published privately at https://claude.ai/artifact/5noeZNWt8mxKaGKA9qxE34 (slug 26c9c599-0930-4842-b363-d78e133a8823, version 1796942196-b14b, published in six parts of about 40 files, since one call with all 221 was refused). To republish: `apply2_board_data.py`, then `apply2_board_build.py --check`, then `publish_files` with the slug and that version.

**The work tracker** (https://claude.ai/artifact/57na3V5WrhNayPNYxXLaHA, slug 215719c0-1fdc-4c4c-9cb6-6d9affec03c5) now holds a phase row "4r" for the fresh-eyes review and the three apply chats, a model and effort line for each remaining chat, and Dustin's finishing pass as a row of his own. Its page is `work/boards/tracker/20261112_Remaining-Work-Tracker.html`; its rows live in the artifact's database (`items`, `phases`, `meta/page`), written with `db_write` after a `db_get` for the version.

**What the team was:** the research lead, the accessibility lead, the design director, the editor, Engineer W (website), Engineer A (atlas and the report reader), Engineer S (social and email), Engineer M (video), the data visualization lead (four charts), the creative director (one review and a confirmation) and a clerk on Opus (ledgers, register, text diff map). Eleven runs with their resumed turns. Each owner's notes are in `work/handoffs/apply-2/`.

## 2. Next, in order

### A. Opening, for any next chat
On "Oath & Action Brand Polish - Round 2": `get_environment`, the branch fetched, the setup script's tools proved (Ghostscript, veraPDF at `/opt/verapdf/verapdf`, the Python packages, `work/build/node_modules`, the atlas extract), a strict build matching this chat's closing page (15,595,414 bytes at 579c5690; only the build date and time may differ), the browser gate copied from `work/build/scripts/phase-4/browsers_gate.sh` into scratch and proved. Read DR-465 to the last DR row before the plan. Then post the plan, with any questions, and wait for Dustin's go.

### B. Apply 3: print and identity
V48's table holds: B13, B24 to B30, B35, package C, and package A inside the report and print exports; chapters 24 and 25's run orders; veraPDF on every reading PDF; the four-width check (`--no-captures`); `closing_checks.cjs --guide`; the creative director's rescore; version 22. V49's section 2C adds B11's first labels on the brief's cover, the explainer and the poster, chart S106's reading guide with A45's back (B19), chapter 19's results plate printed again from version 22's own checks, and a print of the whole page to PDF from the browser (A1-ES-12).

From this chat it gains, each with a register row in the "## Apply 2" section:
- **Rule 12.7's "Place" row (DR-486).** It takes these words, in chapter 12's builder (`stage_b_ch12_systems_build.py`): "Top right of the view’s header; in the atlas, at the breadcrumb row’s right end, and under it on a phone (Rule 21.1)" (A2-DV-6).
- **The docket number, spoken (DR-487).** The voice says the end frame's docket number, USBC-2026-0760, and the cut runs 69 seconds where DR-466 set 65: 183 words at the rule's pace, with no approved sentence leaving the script. It moves A38's script, cue files and transcript and Rule 23.12's rows, so chapter 23's run order reruns and those video exports move by name. The editor writes the sentence, the research lead reads the number against the record, and the accessibility lead confirms WCAG 1.2.5. The creative director then scores B07's accessibility again; it stands at 3 until this is built (A2-ED-8).
- The hatch reference `url(#rp-sys-hatch)` in `report-page.mjs`, broken since before this chat; `closing_checks.cjs` names it as its one failure (A2-EW-4).
- The space missing in "01The question" in `report-page.mjs` (A2-EA-6, the creative director's S7).
- The report reader's thumbnail strip on a dark stage (AL2-2).
- The shell's reset `.code-stage :where(*, *::before, *::after) { box-sizing: revert }` cannot reach a pseudo-element, so a code stage can draw a pseudo-element's box one way on the guide and another in a builder's copy. Both reader code sets now state `border-box` themselves. The shell's fix touches every code stage (A2-EA-7).
- Rule 18.21's "Thumbnails" row is true and does not mention the button's visible number or its bar.
- The footer's group heads reach a screen reader in capitals (AL2-1).
- A one-plate atlas build overwrites `plates/atlas-test.json` with a part result and exits 1, so chapter 21's whole order runs after any single atlas plate build.

### C. Chat 17, after the apply chats
V48's section 2C and V49's section 2D hold. From this chat it gains: S39's title at 24 words against Rule 14.2's 20; the key words on S19 and S95; a wordmark on the chart card, if Dustin wants one; S62's notes on the House companion bill; the FDA rule's effective date on chart S66; S17's count of public laws; "individual stocks" in chapters 01 and 02 at the data refresh (A2-ED-5); the research lead's RL2-8 (S04's note and description); and the loop page's read-aloud line, which names the variable first and sets its chip after it in parentheses, with the exception written into Rules 13.9 and 21.6 (DR-488; `atlas-page.mjs`, `read_start` in `phase4_ch21_build.py`; A2-EA-1). It moves the loop page's exports, so chapter 21's run order reruns.

## 3. Working notes added this chat

- **Run the quick check early, and on the guide's page.** This chat's reviews (accessibility, design, editor, creative director) read the exports and the kit's own frame pages. None read the guide's built page, and the first quick check then failed 11 times in six kinds, hours after the builds. `node scripts/phase-2/guide_check.js PAGE --quick --no-captures` from `work/build` takes about 45 minutes; run it as soon as the first chapter's order has run, and again at the close.
- **Last plate wins.** The kit writes each plate type's shared style (`plates/<type>.css`) from the last plate of that type it draws. B03 put the About page last in chapter 20's order with no tracker on it, and every chapter 20 tracker on the guide's page lost its fills and halo while every export stayed right. The website's style now carries chapter 11's mark rules on every plate. A new plate added to the end of an order wants this test: draw another plate of the type last and compare the style file. At this chat's close no style file moved for the web-site, atlas-page, substack, social and video-frame types; report-page and print-piece were not tested and are Apply 3's.
- **`guide_check.js` holds two named allowances in its type scale test,** each with plants in the self-test: a one-figure card's fitted figure (a whole px size from 106 to 240, on one line, in a 1,080 px card frame), and the step on the upright end frame of a video at 72 px exported (DR-466).
- **The closing run by script.** The main session ran the last closing run itself: one step script under the build lock, a hash of every export and plate before and after, then the checks. The commands are in `work/build/app-kit/README.md`'s run orders; the order that worked is chapters 20, 21, 22, 23, then chapters 22's, 23's and 20's generators again, then the strict build.
- **Keep engineers small late in a chat.** Resuming an engineer that holds 800,000 tokens costs a great deal for each small fix. For a late fix, start a fresh agent with the two files it needs.
- **A clean checkout needs two ignored inputs:** copy `work/extract/atlas-v7-data.json` in and link `work/build/node_modules`.
- **Proof tools made or changed this chat:** `work/build/scripts/apply/apply_export_compare.py START_DIR [--only words] [--json OUT]` (same, moved with pixel boxes or words, new, gone); `apply2_band_compare.py` (lines two pictures of one page up by rows where its height changed); `apply_measure.py` reads `APPLY_LEDGER` and `APPLY_ROW_BASE` from the environment; `closing_checks.cjs` gained `--only`, checks 8 to 10 and contract C4.
- **Times in notes come from `date -u`.** The main session's typed times ran about 15 minutes fast early in this chat.

## 4. Starting prompts

### The next chat: Apply 3

```
I'm continuing the Oath & Action Edition 06 brand guide rebuild. All work is on the branch claude/friendly-brahmagupta-tonmfa in the oathaction/Dustin-s-Command-Center repo, in the folder oath-and-action-v6-brand-guide/. Fetch that branch and work from it. Keep committing and pushing to it unless I say otherwise.

I approved Gate 4 in chat 16b (G4-01 to G4-11). A fresh-eyes elevation review then ran in its own session (DR-458 to DR-464), and I accepted its plan on December 10 (DR-465 to DR-469). Apply 1 made the part of my answers that lives in the guide's own chapters and shell (DR-470 to DR-477). Apply 2 made the kit's screens: the website with its About page, the atlas, email, social, video and the report reader (DR-478 to DR-484, with my answers on its board, DR-485 to DR-488). This chat is Apply 3, the last of three apply chats before chat 17, as handoff V50 sets it: decisions B13, B24 to B30 and B35; package C, the locked identity; package A inside the report and print exports; two things my Apply 2 board answers gave this chat, Rule 12.7's Place row (DR-486) and the docket number spoken in the video's script at 69 seconds (DR-487); and what Apply 1 and Apply 2 passed to this chat, which V50's section 2B lists.

Make only what I approved. B34 and B39 stay held, B36 is not made, and their findings stay in the register. Words that commit the publication wait for my own: the correction sentence on the brief's page 19 (B24). For the locked identity (C1 to C6), the original master stays in force until my answer by name is logged; show me the original and the proposal side by side at actual sizes before asking.

This work sits between Gate 4 and Phase 5's first chat. Follow CLAUDE.md. Read the ledgers and work/ledger/20261209_Fresh-Eyes-Elevation-Report.md, sections 5, 7 and 8, then section 9 of work/ledger/20261209_Gate-4-Report.md. Phase 5's own work (my Gate 4 answers G4-06, G4-07 and G4-09, the data refresh, tokens 6.0.0, the export links and the package) stays with chat 17, with the chart pass.

Outcome. The report, the print pieces and the identity masters carrying Apply 3's changes, with chapters 24 and 25 and every chapter a master or a rule row moves; chapters 24 and 25's run orders rerun, each press PDF built alone; veraPDF on every reading PDF; every export my answers do not name proved byte for byte against the commit this chat starts on, and every export that draws a changed master proved by pixels; a strict build with 0 warnings; each change measured in bytes before it lands; the closing checks with the guide; the quick check early and the four-width guide check (--no-captures) on the final page; the creative director's rescore; version 22 of the guide published to https://claude.ai/artifact/9pWY47rkVa8N2SFwAPExTF; the ledgers, the register and the work tracker current; and handoff V51 with chat 17's starting prompt. Inputs: everything in work/build/; the report; the synthesis map (work/handoffs/fresh-eyes/20261209_Synthesis-Map.json, queried with work/build/scripts/apply/fe_find.py and never read whole); the creative director's reviews, the editor's notes, the board builders' notes, the sketch patches and the proposed masters in work/handoffs/fresh-eyes/ and work/boards/fresh-eyes/proposed-masters/; Apply 1's and Apply 2's notes in work/handoffs/apply-1/ and work/handoffs/apply-2/. Skip: the web, atlas, email, social and video exports but where a changed master draws in them and but the video's script, cue files and transcript for DR-487; the loop page's read-aloud line (DR-488, chat 17); every chart title and redraw (chat 17); and anything my answers did not name. Verify: the strict build, the kit's own checks, veraPDF, the closing checks, the quick check and the four-width check, a text diff of the built page that shows only the named words moved (work/build/scripts/apply/apply_text_diff.py), the export compare (work/build/scripts/apply/apply_export_compare.py), and Tested and Not tested as separate lists.

Before you do anything else, read these in order:
1. oath-and-action-v6-brand-guide/CLAUDE.md (the studio rules), then its start-of-session reading list: the decision log (from "## Fresh-eyes elevation review, answered by Dustin" to the end; read the DR rows and the main-session rows in full and search the rest), the change ledger (to the last C row), the open questions, and the fresh-eyes report's sections 5, 7 and 8.
2. oath-and-action-v6-brand-guide/work/handoffs/phase-5/20261215_Next-Session-Handoff_V50.md, then section 3 of V5 to V49's handoffs, Apply 2's brief (work/handoffs/apply-2/20261210_Apply-2-Brief.md, the form for this chat's briefs) and its main-session notes, the creative director's review (work/handoffs/fresh-eyes/20261209_CD-Synthesis-Review.md, section 3) and its rulings from the drawings (20261210_CD-Board-Review.md), the editor's notes (20261209_Editor-Notes.md, section 2 and "Words drawn inside the sketches"), the print and identity builders' notes in work/handoffs/fresh-eyes/, and three sections of the deferred fixes register (work/ledger/20261116_Deferred-Fixes-Register.md): the fresh-eyes section, the Apply 1 section and the Apply 2 section.

This session should run on the "Oath & Action Brand Polish - Round 2" environment (DR-300). Its setup script installs Ghostscript, veraPDF, the build packages and brotli, and retries apt-get update when a mirror is mid-sync (DR-410, D4-1343, D4-1370); prove each tool at the opening. Data keys are saved there: the api.data.gov key for api.congress.gov and api.open.fec.gov, which the research lead may need for the records behind a figure in the brief. Never ask me to paste a key into the chat.

Nonpartisan means one standard of evidence for everyone, with findings reported as the record shows them, even when they fall more on one side (DR-93). Never manufacture balance. No reader tests with real people before launch (DR-202): every audience reading is simulated and labeled simulated.

Settled and not to be changed: the locked identity of Master Brief section 3, but where my fresh-eyes answers on package C name a change and my answer by name in this chat confirms it; the Civic Line icons (DR-144) with the redraws and new drawings I approved (DR-156 to DR-182, DR-207 to DR-211, DR-216, DR-217); Reforms R-01 and R-02 like every other reform (DR-223); the atlas visual system (DR-36); the chart system (Explainer on Newsprint with diverging pair B, DR-52 to DR-61); the chapter 14 coverage plan and build order (DR-62, DR-63); the chart rules of DR-64, with DR-255's one exception; chapter 02's writing rules (DR-73 to DR-83); chapters 01 to 15, 17 to 19 and 26 as approved at Gates 2 and 3; chapters 16 and 20 to 25, the application kit and its exports as approved at Gate 4 (G4-01); and every answer I have given from DR-95 on, including my Gate 3 and Gate 4 decisions, my board answers and my fresh-eyes, Apply 1 and Apply 2 answers. Each of these changes only where my fresh-eyes answers name the change.

On size (DR-483, DR-484): nothing I approved is cut, slimmed or held for file size. Measure each change and report the total; the apply pass stands at a net 195,261 bytes over the base page of 15,400,153, and the page is 404,586 under its 16 MB (DR-271). If the page would pass 16 MB, split the guide or a board into two or more files and show me how before you do.

The handles and the web address stay labeled Illustrative while the newsletter and website are on hold (G4-03). Generated images stay narrow (G3-08).

Every fix flagged and not made goes into the deferred fixes register before you hand off (DR-282). My finishing pass from it sits inside Phase 5, after the reviews and before the one full verification run (DR-454).

The bar for everything: a finished brand and guide that look like the work of the best branding and design firm in the world, and that resonate with the public. Use specialized agents, red team reviews and the creative director's scoring, as the handoffs describe.

How to work with me:
- Ask me the questions a good analyst would ask, post a short plan, and wait for my go before building anything new.
- Make routine calls yourself and log them; the D5 series continues.
- Show me boards to review at each stage. Each locked-identity change is shown to me, original beside proposal at actual sizes, before it lands.
- Run the quick check on the guide's built page early, as soon as the first chapter's run order has run, and again at the close. Apply 2's reviews read the exports alone and the check then failed late.
- End every reply with a change log: files created, files modified, and where they live.
- Follow the writing rules in CLAUDE.md and chapter 02. No em dashes.
- Never touch source/ or anything I didn't name.
- Move as fast as quality allows, keep agent runs lean since I am on paid credits (fresh small agents for late fixes, the ledgers' clerk on a cheaper model), and tell me when this chat should hand off to a new one.
- Run this chat on Fable 5.2 at High effort.
- When you hand off, put the next chat's starting prompt in your last reply in a code block, ready to copy and paste, as well as in the handoff file.
```

### Chat 17
V48's section 4 holds the chat 17 prompt; add to its reading list V49's section 2D and this handoff's section 2C.

## 5. Change log of this chat

The change ledger's rows C-315 to C-334 list every file by owner. In short:

**Created**
- `work/handoffs/apply-2/`: the brief, the main session's notes, each owner's notes, the creative director's review with its confirmation, the clerk's notes, the text diff (`.json` and its map `.md`), the export compare, the measures ledger, and both quick checks' logs and results.
- `work/boards/apply-2/`: `20261210_Apply-2-Board.html`, `board-manifest.json`, `board-data.json`, `board-shots.json` and 220 pictures in `img/`.
- `work/build/scripts/apply/`: `apply_export_compare.py`, `apply2_band_compare.py`, `apply2_board_build.py`, `apply2_board_data.py` and the data visualization lead's `apply2_dv_*` scripts.
- `work/build/app-kit/specs/a50-web-about.json`, and in `work/build/exports/phase-4/` 27 new exports: the About page and its six pictures, the calendar file and 19 video files.
- `work/handoffs/phase-5/20261215_Next-Session-Handoff_V50.md` (this file).

**Modified**
- The kit: `work/build/app-kit/oa-app.mjs`, `renderers/` (`web-site.mjs`, `site-parts.mjs`, `atlas-page.mjs`, `social.mjs`, `social-post.mjs`, `document.mjs`, `substack.mjs`, `email.mjs`, `kit-frame.mjs`, `video-frame.mjs`, `lib.mjs`), `check-dimensions.py`, `README.md`, the content files a04 to a08, a11 to a21 and the social and video specs, and the plates.
- The generators: `work/build/scripts/phase-4/phase4_ch16_build.py`, `phase4_ch20_build.py` to `phase4_ch24_build.py`, `phase4_ch24_words.py`, `closing_checks.cjs`; `work/build/scripts/phase-2/` chapter builders for chapters 01, 02, 08, 12, 17, 18 and 26, and `guide_check.js`.
- The guide's code sets for the masthead, the theme switch, the loop stepper, the id chip and the report reader, and `guide-shell.css`.
- Four chart specs: `work/build/chart-kit/specs/s10.json`, `s39.json`, `s76.json`, `s95.json`.
- 107 exports in `work/build/exports/phase-4/`.
- `work/build/scripts/apply/apply_measure.py`; `work/build/scripts/fresh-eyes/fe_register_rows.py`.
- The ledgers: `work/ledger/20261020_Decision-Log.md`, `20261020_Change-Ledger.md`, `20261116_Deferred-Fixes-Register.md`.
- `work/boards/tracker/20261112_Remaining-Work-Tracker.html` and the tracker's database rows.
