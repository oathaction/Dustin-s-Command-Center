# Apply 3b: where things stand

A working note by the main session, kept current at each stop so a new chat can go on from here. Handoff V52 replaces it at the close. Times are UTC, read from the clock.

## Stop 0, December 29, 2026, 18:19: the opening is done and the plan waits for Dustin's go

**Nothing is built.** The branch is at 839c165a plus this note and the control run's log. Nothing under `work/build/` differs from 839c165a.

**The opening.**
- Environment: "Oath & Action Brand Polish - Round 2" (`get_environment`), with the two key hosts saved. The session's model reads `claude-fable-5-2` at High effort (`get_session`).
- Tools: Ghostscript 10.02.1; veraPDF at `/opt/verapdf/verapdf`; brotli 1.2.1, fontTools 4.69.1, Pillow 13.0.0, numpy 2.5.3, scipy 1.18.1, scikit-image 0.26.0; node 22.24.0; `work/build/node_modules` and the atlas extract (2,538,030 bytes) in place, so the setup script's repository steps ran.
- The strict build, 17:59:51 to 18:00:24: 0 warnings, 466 rules, 890 specimens, 15,640,448 bytes, the weight Apply 3's first sitting closed on.
- The browser gate copied to scratch and proved ("OK to open one").
- The export compare on the unchanged tree: 223 of 223 the same.

**The control closing run on the unchanged tree,** 18:00:31 to 18:17:39 (`20261229_Apply-3b-Control-Run-Log.txt`), by a copy of `apply3_close_run.sh` with its `S=` line set to this chat's scratch (its `P=` line was right): every order at 0 faults; the atlas test 1,408 PASS, 0 FAIL; the strict build 0 warnings at 15,640,448 bytes; `export_checks.py` 169 of 169 views; `check-dimensions.py` exit 0; the tracker guard passes; veraPDF six of seven reading PDFs, the seventh A43 (G4-07, chat 17's); `closing_checks.cjs` with the guide, 0 failures.

**What the control run showed.** Against 839c165a, 216 of 223 exports are the same byte for byte: every picture, every SVG, every press PDF, every text file. The other seven are the seven reading PDFs, and each differs by one byte: this container's Chromium is version 159 (`Google Chrome for Testing 159.0.8154.112`), where December 16's was 158, and it writes its version into each PDF's Producer line (`Skia/PDF m158` became `m159`). The ten atlas plates and their manifest also moved in their `written` time alone, which is register row EV3-1. The tree was put back to 839c165a after the run, and the run's exports and plates are saved in scratch as `control-base/`.

So in this chat a reading PDF's byte proof is read against the control run's copy, and its one-byte difference from 839c165a is named wherever it is reported. All seven reading PDFs draw a master that changes in stage 2, so each moves there anyway.

**Scratch** is `/tmp/claude-0/s/430769914178/scratchpad`: `start/` (the exports and plates of 839c165a), `control-base/`, `open/guide.html` (the opening build), `browsers.sh`, `build.lock`, `close_run.sh`, `closeout/` (the one fixed `--out` folder for every closing run).

**The work tracker** shows Apply 3b in progress since December 29.

**Next, on Dustin's go:** stage 2, as handoff V51's section 2B sets it.

## Stage 2 started, December 29, 2026, 18:36

- Dustin's go: "Go as recommended" (DR-505 to DR-507 in the decision log, with D5-752 to D5-757).
- **Identity answer logged.** The 58 candidates are landed as masters dated 20261229, commit 823f7d44, each equal to its candidate outside its title text. No reader pointed at them at that commit.
- The brief: `20261229_Apply-3b-Brief.md`. Helpers in scratch: `snap.sh "<message>"` (commit and push), `measure.sh` (ledger `20261229_Apply-3b-Measures.json`, rows from 839c165a), `s3_all.txt`.
- Owners started at 18:35, each a fresh background agent that writes its own notes file in this folder: EM (the marks in the guide), ES (the sprite, the shell, the build), EK (the kit), ED (the editor's waiting rows), AL (two rulings, on a cheaper model). Agent ids, for a resume in this chat only: EM ae33568096bee4519, ES a0049a3a517e29822, EK a56c8b0fb07c68f67, ED a1ff6a9c5c97320c1, AL a117c109bd1c7723c. After a restart no id resumes: start a fresh run from the owner's notes.
- **Next for the main session:** commit after every owner's report; read every Requests section at every snapshot; when EM, ES and EK are done, the closing run (`bash S/close_run.sh close2`), the pixel proofs against `S/start` (reading PDFs against `S/control-base`), DD's look and AL's check, then the quick check on a clean copy of the closing commit.

## The main session's calls, not yet in the decision log (next number after the clerk's block)

- R-B, 18:33: a plate is a picture of a master and keeps one drawing; the live marks carry two with one shown (the guide's masthead and colophon, the copyable masthead, the kit's page mastheads and footers). Reason: findings FE2-01 and FE2-02 name those places and no others; a second inline drawing in every plate that draws a small mark would cost hundreds of kilobytes no answer names. For the closing board.
- 18:38, AL's first run done (R15 the pair after r, R16 the lockup names, R11 restated; register rows AL3b-1, AL3b-2). Its Request 1, whether a printed page answers R-A's 1x query: tested by the main session at 18:39 in Chromium 159 (`S/ms/print_q.cjs`): under print media and in `page.pdf()`, at 1x and 2x, the 1x query does not match and the smooth drawing prints, with or without `screen and`. R-A stands as written. Not tested in Safari or Firefox (Phase 5's device tests).
- For stage 3, from AL's R15: the helper skips character references and runs after the apostrophe's helper; `pdf_tags.py` gives each heading or paragraph that holds a kerning span its whole words as `/ActualText` (EK).
- 18:49, on the editor's first run (rows J1 to J47 in `20261229_Apply-3b-Editor-Notes.md`): EM types J36 to J40 and J43 to J47. **J41 and J42 (Rule 03.2's three L3 builders lines and its L3 row) are not typed: no answer names them, so they go to Dustin by name at stage 2's report, with today's words beside the new (T5's precedent, D5-578).** The editor's reading of R-E is confirmed: Rule 04.1's clause sends a reader to the wordmark's rule and gives ampersand B alone no second switch. No rule row says which 48 px pillar drawing an export or a printed page takes (DR-499 names screens).
- 18:49, C6's reach: the identity board's C6 card says a yes is followed by "each plate that draws an H3 hinge headline on Newsprint". That covers `s-04-2-correct` and `-failure` (EM) and the eight plates of chapters 01 and 02 that DR-347 named (`s-01-18` to `s-01-20`, `s-02-27`, correct and failure), whose `.hh` style sets H3 under 48em: ES makes their phone form take the headline's ink on Newsprint, in `guide_editor_common.py`. DR-497's row names fewer plates than the card; the closing board shows each, today beside built.
- Asks by name for Dustin so far: J41 and J42.
- 19:41, EM's first run done (everything typed and built but J6; its notes list 36 changed plates). Rulings on its requests: `s-03-6-correct`'s email view draws L3's print master (R-C); the proofs' letterhead PDF of November 10 and the closed boards' scripts are records and get register rows; Rule 04.3's failure card at 390 px wide goes to DD's look.
- 19:41, EK's requests: seven rule rows in chapters 20 and 22 state a master the landing changed (Rule 20.10's Foot row, Rule 20.2's two rows, Rule 20.3's Lockmark row, Rule 22.2's two rows, A23's overlay word). No answer names them; ED gathers them with J41 and J42 and any others its search finds as "Rows for Dustin by name" (N1 on). A28's welcome image still draws L1 from the 24 px master at 3.2 times, as Rule 22.3 says; by R-C it would take the display master, so it joins the asks. A01 and A02, chat 10's studio samples, belong to no order: EK rebuilt them, and they are proved like every other export.
- ED resumed at 19:42 for J6, J30, the engineers' words to read and the by-name list. ES and EK still running (EK's run of every order started 19:32).
- 19:51, ED's second run done: J6a to J6d, J30a to J30c, J48 to J53 written, and "Rows for Dustin by name", N1 to N18, in its notes. Rulings: EM types J6a, J6b, J6c and J6d (with the email view on L3's print master) and J48 ("improve" in `s-12-index`, under DR-496); ES types J30a to J30c, J49 to J53 (it is the writer of `guide_editor_ch01.py` and `guide_editor_ch02.py` for those five rows) and N17 and N18 (FE2-19 names chapter 09 and Rule 09.1). **N1 to N16 are typed by nobody until Dustin answers by name.** EM resumed 19:51; ES messaged.
- Asks by name for Dustin, to go in stage 2's report: (1) N1 to N16, sixteen rule rows that state a master the landing changed; (2) A28's welcome image, the 24 px master at 3.2 times against the display master; (3) the website's home page (A04) draws its four pillar icons at 48 px from the master alone with its thin line (`cl48()` in `web-site.mjs`), which Rule 09.3's new 48 px row no longer allows outside a tile: does the site take the 48 px drawing? Each ask needs today beside proposed at actual size; EK builds the proposed forms of (2) and (3) in scratch when its run ends.
- 20:21, Dustin: "I accept all recommendations as you stated. Please proceed." Logged as DR-508 (N1 to N16 typed), DR-509 (A28's welcome image on the display master, its own commit) and DR-510 (the home page's 48 px pillar icons on the 48 px switch, its own commit), with D5-758 on how his words were read. The three asks are no longer open. ES types N1, N2 and N10 to N16 (EM's files are ES's for those rows) and runs the identity chain, the editor's build and the systems chain. EK does three steps with a commit between: A, rows N3 to N9 and the README's word; B, A28; C, the home page's icons. EK's Rule 22.3 row and any chapter 20 row that follows are signed by ED at the stage's read.
