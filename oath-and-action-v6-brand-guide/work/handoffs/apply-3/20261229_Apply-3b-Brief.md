# Apply 3b: the brief

Oath & Action Brand Guide, Edition 06. December 29, 2026. Written by the main session for the eight owners of Apply 3b, the chat that lands the identity masters, makes B26 and closes Apply 3. One brief serves all. Find your code in each table.

Paths that start with `work/` or `brief/` are relative to `/home/user/Dustin-s-Command-Center/oath-and-action-v6-brand-guide/`. This chat's scratch is `S = /tmp/claude-0/s/430769914178/scratchpad`. Keep your own scratch in `S/a3b/<your code>/` (make the folder). Scratch paths in the first sitting's notes (`/tmp/claude-0/s/631483370166/...`, `S/a3/...`) are gone: a script a note names there must be written again.

## Part 1. What this chat does, and the rules of the room

### 1.1 What you are here to do

Dustin answered the identity board on December 16: yes to C1 to C6, to C6's second question, to B35's four pixel fits and to T1, T5 and T9, and option a for B30 at 16 px (DR-492 to DR-503). On December 29 he approved this chat's plan (DR-505 to DR-507). Apply 3's first sitting drew every proposal as a candidate and wrote, owner by owner, exactly how each lands. You are a fresh run of one of those owners. Your owner's notes from the first sitting are your memory: read them before anything else.

**"Identity answer logged."** The main session has written it, and has landed all 58 candidates itself (commit 823f7d44): each is a new file dated 20261229 under `work/build/assets/`, equal to its candidate outside its title text. The first sitting's notes name those files with 20261215; read every such name as 20261229. `python3 -I work/build/scripts/apply/apply3_identity_land.py --map` is not to be run; the list of landed files is `git show --stat 823f7d44`.

The bar is a finished brand and guide that look like the work of the best branding and design firm in the world. Every change here was specified, drawn, reviewed and approved by name. Make each one exactly, prove it, and move nothing else.

### 1.2 The stages

1. **Stage 2, now: the masters land.** Every reader of a changed master points at the new file; the rules, plates, sprite, shell and renderers follow; then the main session runs one closing run of every kit order, the pixel proofs and the quick check.
2. **Stage 3, only on the main session's word: B26,** the word space in print and the pair after r, last and alone.
3. **The close.**

### 1.3 Who you are

| Code | Role | Role file to read first | Your first-sitting memory, in `work/handoffs/apply-3/` | Your notes file (new), in `work/handoffs/apply-3/` |
|---|---|---|---|---|
| EM | Engineer M: the marks in the guide | `.claude/agents/oa-engineer.md` | `20261215_Apply-3-Identity-Notes.md` ("Contracts", whole) and `20261215_Apply-3-Engineer-I-Notes.md` (Contracts C1, C4, C5, C6) | `20261229_Apply-3b-Engineer-M-Notes.md` |
| ES | Engineer S: the sprite, the shell, the build and its checks | `.claude/agents/oa-engineer.md` | `20261215_Apply-3-Engineer-I-Notes.md` (Contracts C2 to C6, whole) and the identity notes' "B35, the icons" and "Readers found by building" | `20261229_Apply-3b-Engineer-S-Notes.md` |
| EK | Engineer K: the kit | `.claude/agents/oa-engineer.md` | The identity notes' "Contracts" (every row that names `app-kit/` or `phase4_`, and "Which approved exports each master reaches"); `20261215_Apply-3-Engineer-P-Notes.md` and `-Engineer-V-Notes.md` (Status, Contracts, Tested) | `20261229_Apply-3b-Engineer-K-Notes.md` |
| ED | Editor | `.claude/agents/oa-editor.md` | `20261215_Apply-3-Editor-Notes.md` ("Words for EI", sets 2 and 3; "Words for IDN") | `20261229_Apply-3b-Editor-Notes.md` |
| AL | Accessibility lead | `.claude/agents/oa-ux-accessibility-lead.md` | `20261215_Apply-3-Accessibility-Notes.md` (Rulings R11 to R14, the check of stage 1) | `20261229_Apply-3b-Accessibility-Notes.md` |
| DD | Design director: the looks, then the closing board | `.claude/agents/oa-design-director.md` | `20261215_Apply-3-Design-Notes.md` (Spec 17, the looks) and the identity notes | `20261229_Apply-3b-Design-Notes.md` |
| CD | Creative director | `.claude/agents/oa-creative-director.md` | `20261215_Apply-3-CD-Review.md`, `20261215_Apply-3-CD-Scores.json` | `20261229_Apply-3b-CD-Review.md` |
| CK | Clerk, at the close | none | `20261215_Apply-3-Clerk-Notes.md` | `20261229_Apply-3b-Clerk-Notes.md` |

Each of you is an archetype of the best in your field. Name no real person and imitate no real firm's style.

### 1.4 Rules of the room

**Rules 1 to 20 of the first sitting's brief hold** (`work/handoffs/apply-3/20261215_Apply-3-Brief.md`, section 1.4: read it whole, it is 20 short rules). These lines change or sharpen them:

- **Rule 1, reading.** `CLAUDE.md`; this brief; your role file; section 1.4 of the first sitting's brief; the rows DR-465 to DR-507 and D5-752 to D5-757 in `work/ledger/20261020_Decision-Log.md` (`grep -n "^| DR-4[6-9]\|^| DR-50\|^| D5-75" ...`; never read the log whole); your memory files in the table above. A finding prints whole with `python3 -I work/build/scripts/apply/fe_find.py <ID or decision>`. The handoffs' working notes, 47 chats of lessons, are in `S/s3_all.txt`: search it for the tool you are about to use.
- **Rule 3, make only what is named.** B34 and B39 stay held and B36 is not made. Every chart title and redraw, the loop page's read-aloud line (DR-488) and the LinkedIn document's PDF/UA step wait for chat 17.
- **Rule 5, git.** You may run `git status`, `git diff` and `git show <commit>:<path>` to read. No other git command. The main session commits.
- **Rule 7, the lock** is `S/build.lock`. Wrap every generator run, chart kit run, kit build and page build in `flock /tmp/claude-0/s/430769914178/scratchpad/build.lock <command>`.
- **Rule 8, browsers.** `bash /tmp/claude-0/s/430769914178/scratchpad/browsers.sh` on its own call, and read its words: open a browser only on "OK to open one". It always exits 0. One browser, one tab, closed when done. A kit build and the identity chain each open a browser.
- **Rule 9 is replaced: the landed masters are locked.** No file under `work/build/assets/` dated 20261229 changes in its drawing. You may change an attribute a reader needs (DR-506) only if you prove the file draws the same pixels before and after, and you list it under "Landing edits" in your notes. **If a master cannot work as landed, or a drawing would have to move by a pixel, stop that item, write it under "Requests" with both forms, and go on with the rest.** Dustin sees any such change, original beside proposal at actual sizes, before it lands. Every file in use today stays on disk as the record (DR-181's form), but for the three icon files the sprite's folders cannot hold twice, which move to an `_archive/` folder beside them (ES).
- **Rule 11, exports.** The commit this chat compares with is 839c165a. Its exports and kit plates are in `S/start/oath-and-action-v6-brand-guide/work/build/`. `python3 -I work/build/scripts/apply/apply_export_compare.py S/start/oath-and-action-v6-brand-guide/work/build/exports [--only <words>] [--json OUT]` (with the real path) prints same, or a picture's changed pixel boxes, or the words that left and arrived. **This container's Chromium is version 159, where the first sitting's was 158, and it writes its version into each reading PDF's Producer line.** So an unchanged reading PDF differs from 839c165a by one byte; `S/control-base/work/build/exports` holds this container's own build of the unchanged tree, and a reading PDF is compared with that copy. Every picture, SVG and press PDF of the unchanged tree came out byte for byte (D5-753). **Build every kit piece with `--out /tmp/claude-0/s/430769914178/scratchpad/closeout`,** the one fixed folder of every closing run, since a press PDF's identifiers follow the folder it is built in (A2-EW-8). Build each press PDF alone, one piece to a command.
- **Rule 12, measures.** `bash /tmp/claude-0/s/430769914178/scratchpad/measure.sh row --owner <code> --label "<decision or finding ids>" --paths <the output files your generator rewrote under work/build/guide/>`, and copy its first line under "Measures". The page stands at 15,640,448 bytes, 359,552 under 16 MB. Nothing approved is cut, slimmed or held for size (DR-483); say at once if a change runs far over its estimate.
- **Rule 16, times** come from `date -u`, read in its own call. Routine calls go under "Routine calls" as `- D5-xxx | decision | reason`; the clerk numbers them.
- **Rule 18, who waits for what.** Nobody waits to start. ED writes the rows that waited on the identity designer's figures inside its first 20 minutes; the engineers type the rows marked "Final" first. AL writes its two rulings inside its first 15 minutes.
- **A restart can end your run.** The container restarted three times in the first sitting. Start your notes file in your first ten minutes and keep it current: Status lines with clock times, what is done, what is half done and in which file. A new run will go on from your notes alone.

### 1.5 Rulings already made, which you build to

- **R-A. One switch for the marks** (D5-582, DR-500). A pixel master draws only where one CSS pixel is one device pixel: `@media (resolution: 1dppx), (-webkit-device-pixel-ratio: 1)`, the end mark's own form (`END_CSS` in `stage_a_identity_s04.py`). The smooth or display drawing is the default everywhere else, print included. **The one exception is DR-500's option a:** a wordmark 16 to 19 px tall keeps the 16 px master on every screen under 2x, and its display drawing takes over at `(min-resolution: 2dppx)`. The icons keep their own switch at 2x (DR-179).
- **R-B. A plate is a picture of a master; a live mark follows the rule** (the main session, December 29; findings FE2-01 and FE2-02 name these places and no others). Two drawings with one shown go into the live marks: the guide's masthead (wordmark) and its colophon sign mark (lockmark, `LOCKMARK_24`), the copyable masthead code set, and the kit's page mastheads and footers. A guide plate that shows a named master, or a lockup or place at a stated size, keeps one drawing, chosen as for a 1x screen, as plates do today; chapter 08's plates are redrawn from the smooth masters where the landing list says so. If you think another plate must carry both drawings, write it under "Requests" with its bytes; do not build it.
- **R-C. A picture made at twice size counts as a denser screen** (D5-585): the email's masthead picture takes L3's print lockup, the email footer's lockmark the smooth small master, a slide's pictures the smooth display master, a social card's 96 px sign-off the smooth display master.
- **R-D. Rule 04.7 says "weight"** where finding FE2-10 said "ink" (D5-589, the editor's row I19b).
- **R-E. Option a's clause prints "16 to 19 px"** (DR-500): the editor's row J34 is typed with that figure in Rule 03.4, and Rule 04.1 keeps the figure that is true of ampersand B. ED writes both sentences out in full before EM types them.
- **R-F. The systems chain runs in stage 2 as well** (D5-756), by ES, so chapters 05 and 06 draw the new 16 px wordmark with the rest.

## Part 2. The files and the jobs

### 2.1 Files and their one writer

| File | Writer |
|---|---|
| `work/build/scripts/phase-2/stage_a_identity_lib.py`, `stage_a_identity_chapters.py`, `stage_a_identity_s03.py`, `stage_a_identity_s04.py`, `stage_a_identity_s08.py`, `stage_b_identity_ch12.py`, `stage_c_identity_ch17.py`, `stage_a_identity_proofs.py`, `stage_a_identity_s1.py`, `p2_marks.py` (a note beside IMPACT alone), `promotion_identity.py`, `promotion_c_identity.py`; `work/build/assets/identity/20261028_Identity-Minimum-Sizes.json`; `work/build/chart-kit/forms/social-data-card.js` (its `LOCK48` copy alone) | EM |
| `work/build/scripts/phase-2/guide_build.py`, `guide_check.js`, `sprite_check.js`; `work/build/guide/shell/guide-shell.css`, `guide-shell.js`; `stage_b_identity_ch09.py`, `stage_b_ch10_build.py`, `stage_b_identity_ch01.py`, `guide_editor_common.py`, `stage_a_systems_ch05.py`, `stage_a_systems_ch06.py` (in stage 2 the wordmark's file name alone); `work/build/guide/code/c-18-masthead.html` and `.css` with their keys in `stage_c_ch18_build.py`; `stage_c_icons_promote.py`; the three icon files that move to `_archive/` and the three icon manifests (`civic-line-v6/fit-24/20261111_Civic-Line-24px-Fits-In-Use-Manifest.json`, `utility/20261110_Utility-Icons-Manifest.json`, `pillar-icons/20261110_Pillar-Icons-Manifest.json`); `stage_c_ch19_build.py` (the results plate, at the close) | ES |
| Every file under `work/build/app-kit/` (renderers, `oa-app.mjs`, `lib.mjs`, tools, specs, `check-dimensions.py`, `README.md`); `work/build/scripts/phase-4/phase4_ch16_build.py`, `phase4_ch20_build.py` to `phase4_ch25_build.py` outside their word fields | EK |
| `work/build/scripts/phase-4/phase4_ch24_words.py`, `phase4_ch25_words.py` | ED |
| `work/build/scripts/apply/apply3_board_*` (new), `work/boards/apply-3/20261215_Apply-3-Board.html` and its pictures | DD |
| `work/ledger/*`, `work/build/scripts/fresh-eyes/fe_register_rows.py` | CK, at the close; the main session until then |

A file not listed has no writer: ask under "Requests". Words for a file you do not hold go in your notes under "Words for <owner>" as a table, and that owner types them. A generator that mixes code and words is typed by its engineer from the editor's rows.

**Cautions that cost the first sitting time:**
- **The identity chain writes beyond its chapters** (D4-222): `s-04-1-correct`, `s-09-3-correct`, `s-09-3-failure`, `s-17-hinge-failure` and `work/boards/phase-2/stage-a/proofs/20261110_Letterhead-Proof.html`. Inside one lock, copy the five, run the chain, and put back each one your change does not name. In stage 2 some of the five are meant to move (chapter 09's by B35, chapter 17's by C1, C2 and C4): the writer of that plate says in its notes which moved on purpose.
- **EM and ES share chains.** EM runs the identity chain (`stage_a_identity_build.py`), `stage_b_ch12_systems_build.py` and `stage_c_ch17_build.py`. ES runs `stage_b_ch10_build.py --no-draw`, the editor's build (`guide_editor_build.py`) with `stage_b_identity_ch01.py` after it every time (V16), `stage_c_ch18_build.py`, and the systems chain (V46: `stage_a_systems_build.py probe --out-dir`, `node work/build/scripts/phase-2/stage_a_systems_capture.js` from `work/build`, then `final --out-dir`). Chapter 09's generator imports the identity library: ES tells EM in a Status line when `stage_b_identity_ch09.py` is ready, and whoever runs the identity chain next carries it. Read each other's Status lines before each chain run.
- **Line numbers in the first sitting's notes are from December 15.** Search for the name, not the line.
- **A missed reader draws the old master without a word** (Engineer I's contract C1). Each engineer ends stage 2 with a search of its own sources, and of a built page or its exports' inputs, for each replaced file's name: none left but in records and closed boards' scripts.

### 2.2 The jobs

**EM, the marks in the guide.** The landing list is the identity notes' "Contracts" and Engineer I's contract C6, steps 3 to 7.
- The library's tables (`WM`, `S1`, `L3`, `L8`, `AMP`, `BADGE`, `HINGE`, `LOCK`) at the new names; `lockmark()` by R-A and R-B (the smooth display master from 49 px, at the card's 96 px sign-off, and wherever the landing list gives it); `sign_off("social")`.
- C1: chapter 08's opener and the plates of Rules 08.1 and 08.2, with the editor's J1 to J10. Run the feed test again on the new sign-off (`promotion_c_identity.py feed`) so Rule 08.2's figures follow; `promotion_identity.py checks` reports C2's wordmark inside L3 as a difference by design, so read it and say what it reports.
- C2: the names; J11 to J15. C3: `l4()` to `l7()` place the seven files, with L7's limit on a 1x screen as the landing list gives it; J16 and J17. C4: the names and the Files lines; no figure moves. C5: IMPROVE in Rule 04.5, the plate's label and alt (J18, J19), a note in `p2_marks.py`.
- C6: the floor by type style in `headline()` and `hinge_amp()`; Rule 04.3's row, paragraph, plate and caption (J20 to J24, DR-498's sentence among them); the opener's phone form; `s-04-3-failure` in the section style; each `KL_DR347` plate read for its style.
- T1 (J31), T5 (J32, J33), option a's clause (J34, J35 by R-E), I19b (R-D), and the proofs' avatar plate raised as Rule 04.7's row says (register row EI3-1).
- Chapter 17's plates through `stage_c_identity_ch17.py` and `stage_c_ch17_build.py`; the minimum sizes record; the chart card's `LOCK48` copy in `social-data-card.js` (a chart kit form stales every kit plate: write its Status line with the time, for EK).
- Proof: after each chain run, `git status` shows only files your rows name; a strict build into `S/a3b/EM/`; each changed plate read on that page at 1440 and 390 px (first sitting's rule 20); a search of the built page for each replaced master's `data-master` path.

**ES, the sprite, the shell and the build.** Engineer I's contracts C2 to C5 are your specification, with their measured mechanisms.
- B35's assets into use: the two replaced 24 px fits and the old Search file move to `_archive/`, the three manifests follow, the pillar family takes size 48 (`SPRITE_FAMILIES`, `FIT`, `check_fits`, the self-test's fixtures); `Sprites.symbol` writes each stroke of the 41 masters through `--oa-icon-line`; the shell's one 2x rule sets 4.3 at the 24 px switch and 5.33 at the 48 px switch and leaves Market Power (CL-051) on its own line. The three readers of the switch's two lines take them by pattern: keep the first line as written and the media rule on one line.
- `stage_b_identity_ch09.py`'s `glyph()` at exactly 48 px; chapter 01's pillars figure through the same function; Rules 09.1, 09.3 and 10.4 with the editor's J25 to J30; `check_res`; `guide_check.js`'s `fitSwitch` with its 48 px pair, the computed line on each shown master and plants for each; `sprite_check.js`.
- The shell's masthead: the display wordmark as a third drawing and the lockmark's second drawing in the colophon, by R-A with option a's exception at 16 px tall, in the accessibility lead's R11 form (each a named image, exactly one displayed at any width and density). A new guide check for R11 with plants. `WORDMARK_24`, `WORDMARK_16`, `WORDMARK_DISPLAY`, `AMP_B_DISPLAY`, `LOCKMARK_24` at the new names.
- The copyable masthead (`c-18-masthead`) with its keys, the same form; write `c-18-masthead: stable, HH:MM UTC` under Status, since EK's site and atlas pages copy it.
- `guide_editor_common.py` and the two systems files at the new names; the editor's build with chapter 01 after it; the systems chain (R-F), proved by V46's test: only the intended chapter files moved, and the measurements file changed its render date alone.
- `stage_c_icons_promote.py --check-only` fails for CL-032 and CL-039 by design once their files change: give it the new approved source for the two, or leave it as November's record and say which.
- Proof: `guide_build.py --self-test`; a strict build into `S/a3b/ES/`; `sprite_check.js`; `icon_pixel_fit_check.py --size 48 --weight 2` on the four fits and `--size 24` on the two fits and the Search ring; the studio's likeness test on the four fits; `guide_check.js --self-test --results <a scratch path>` after the new plants. Do not run the guide check on the whole page: the main session runs the quick check.

**EK, the kit.** The identity notes' reader tables give each renderer's lines.
- The masters' new names in every renderer and generator the tables list (`print-piece.mjs`, `report-page.mjs`, `slide-deck.mjs`, `web-page.mjs`, `web-site.mjs`, `email.mjs`, `substack.mjs`, `social.mjs`, `social-post.mjs`, `share-image.mjs`, `favicon-set.mjs`, `video-frame.mjs`, `phase4_ch16_build.py`, `phase4_ch20_build.py` to `phase4_ch25_build.py`), by R-A and R-C: the 96 px sign-off from the smooth display master with `crispEdges` off; the brief's page head and the print pieces from the smooth small master; the cover and the poster from the new print lockup; the site's and the atlas's mastheads and footers with two drawings and one shown (R11's form), following ES's code set; the email's masthead picture from L3's print lockup; A23's wordmark from the display master (FE2-01). `data-oa-sign-off="lockmark-48-at-96"` names the old form: rename it with its one reader in `lib.mjs`.
- C6: the floor in `hinge-keyline.mjs` and its callers. Prove that no kit card changes: every hinge headline in the kit sets at 80 or 110 px in the title style.
- Run each chapter's order once to judge your own regions (the orders are in `work/build/app-kit/README.md` and in `work/build/scripts/apply/apply3_close_run.sh`). The main session runs the closing run of every order.
- Proof: for each moved export, the decision that moved it and the region, with each changed pixel box read against the box of the mark that moved (`apply_export_compare.py --json`); every export that draws no changed master the same byte for byte; `export_checks.py`, `check-dimensions.py`, veraPDF on every reading PDF.
- Stage 3, on the main session's word: Spec 17 in `report-page.mjs`, `print-piece.mjs` and `slide-deck.mjs`, and the pair after r in the kit's text functions for the title, section and figure styles.

**ED, the editor.** First 20 minutes: under "Words for EM" and "Words for ES", every row of set 2 that waited (J1, J4, J5, J10, J13, J15, J17, J27), finished from the identity notes' "Words for ED" and "For the masthead and footer rows", with 20261229 in every file name and R-A's switch where a row waited on the density; J34 and J35 written out in full by R-E. Then, as plates are built: J6 and J30, the captions and alts written from the built plates (A3-ED-6), and the names for the seven lockup files with AL. For stage 3: K1, K2 and K3 final (DR-505), and Rule 24.2's two rows in `phase4_ch24_words.py`, typed only on the main session's word. At each stage's end: read the text diff the main session gives you (`apply_text_diff.py`) and map every changed unit to the row that made it.

**AL, the accessibility lead.** First 15 minutes, two rulings in your notes: (1) the pair after r wrapped in one span (Spec 17): what a screen reader, a copy and a search must still get, and the test that proves it; (2) the names of the seven lockup files (the identity notes' table). Then, when the main session resumes you after stage 2's build: R11 on the guide's masthead, the code set and the site's and atlas's pages (one displayed drawing, the name once, at 1440 and 390 px, at 1x, 1.5x and 2x, and in print), forced colors on the third drawing, and the reading PDFs' tags after the masters moved. At the close: your reading of B07's accessibility now that the voice says the docket number, for the creative director's rescore.

**DD, the design director.** After stage 2's closing run: a look at every changed plate on the built page and every moved export, each beside its candidate on the identity board, with fixes in one list by owner. Before stage 3: nothing. After stage 3: Spec 17's "pages to watch", each line against its box. Then the closing board.

**CD, the creative director.** At the close: rescore every item Apply 3 changed in both sittings, B07's accessibility among them, and say plainly where an item stays at 4. Then score the closing board.

### 2.3 What every owner returns

Your notes file, with these sections where they apply: Status (hand-over lines with clock times), Rulings or Specs, Contracts, Words for <owner>, Landing edits, Requests, Routine calls, Measures, Moved exports (file, decision, region), Not made (in the register's columns: Code | Source | Where | What is wrong | Suggested fix | Why not made | Status), Tested, Not tested. End your run with a summary of ten lines or fewer.

## Part 3. Stage 3: B26, last and alone (added 21:31 UTC on December 29)

Stage 2 closed at commit 42d25494 (the status note, `20261229_Apply-3b-Status.md`, has the figures). Stage 3 makes one decision, B26 (DR-466, DR-505; D5-757 for its reach), and nothing else. Two fresh engineers make it, in two steps each: **step 1, a scratch prototype and a report; step 2, the tree, only when the main session resumes you with the words "stage 3 open".**

### 3.1 What B26 is

1. **In print, a word space of +0.025 em in every display line at 32 pt and above.** The design director's Spec 17 (`20261215_Apply-3-Design-Notes.md`, "Spec 17") lists the styles in `report-page.mjs`, `print-piece.mjs` and `slide-deck.mjs`, what stays out (H3 and H4, every Inter and Lora style, every date set as a figure, by DR-425's precedent), and the "pages to watch", each line against its box.
2. **In the title, section and figure styles, in the guide and the kit, the pair after r takes the font's own space:** each r that a letter follows is wrapped with that letter in one span with `letter-spacing:0` and a right margin equal to the style's tracking (Spec 17, "The pair after r"). Findings FE2-05 and FE8-02 print whole with `fe_find.py`. The fresh-eyes builder's measures are in `work/handoffs/fresh-eyes/20261210_Sketch-Print.patch` (its `ws` and `rr`) and `20261209_Board-Builder-Print-Notes.md`; a sketch is read for its measures and written afresh.
3. **The accessibility lead's ruling R15 governs the span** (`20261229_Apply-3b-Accessibility-Notes.md`, "R15", whole): what the span may carry, where the helper must not reach (character references, tag boundaries, soft hyphens, any value that becomes an alt, a label, a title, an id, a manifest line or a page's words as text), the order with the apostrophe's helper, live SVG text, the reading PDFs' `/ActualText`, and the tests, which are yours to run.
4. **The words:** the editor's K1, K2 and K3 for Rule 06.4 and Rule 24.2's two rows (`20261229_Apply-3b-Editor-Notes.md`, "Words for stage 3"). K2's clause follows the helper as built: tell the editor if yours carries the tracking another way.

### 3.2 Who

| Code | Role | Files | Notes file |
|---|---|---|---|
| EG | Engineer G: B26 in the guide | `work/build/scripts/phase-2/guide_build.py`, `guide_check.js`, `work/build/guide/shell/guide-shell.css`, `stage_a_systems_ch06.py` (K1 to K3, through the systems chain, V46), and any phase 2 or phase 3 generator whose own text function sets a title, section or figure line, for the helper's call alone | `20261229_Apply-3b-Engineer-G-Notes.md` |
| EP | Engineer P: B26 in the kit | Everything under `work/build/app-kit/` (the three print renderers for Spec 17, the kit's text functions for the pair, `tools/pdf_tags.py` for R15's item 5, the report reader's "Page N as text"), and the phase 4 generators outside their word fields | `20261229_Apply-3b-Engineer-P-Notes.md` |
| ED | The editor types Rule 24.2's two rows in `phase4_ch24_words.py` on the main session's word | | |

Both read first: this brief whole (its section 1.4 and the 20 rules it points to); the role file `.claude/agents/oa-engineer.md`; DR-466, DR-483, DR-505 and D5-757 in the decision log; and the notes of the engineer who held your files in stage 2 (EG: `20261229_Apply-3b-Engineer-S-Notes.md`; EP: `20261229_Apply-3b-Engineer-K-Notes.md`), for the chains, the run orders, the proofs and the traps.

### 3.3 Step 1: the prototype, in scratch, and the report

Work in a scratch copy (`git archive 42d25494 ... | tar -x` into `S/a3b/<code>/proj`, with the atlas extract copied in, `work/build/node_modules` linked, and `work/boards/phase-2/` and `work/boards/phase-3/round-0/palettes/` beside it, D5-592; every kit build there with `--out`, `--exports` and `--plates` pointed into your scratch, V43). Change nothing in the tree. Report, in your notes:
- **Contracts:** the helper as you will write it; exactly which styles and which lines it reaches (by class or style name) and which it leaves out; how it meets each line of R15.
- **Reach and bytes, measured:** the count of spans, and the bytes they add. EG: on the guide's page, by chapter, against 15,659,813 (the page is 340,187 under 16 MB; nothing approved is cut for size, DR-483, but the main session must know the figure before it lands). EP: the exports that move, by count and kind.
- **What breaks:** every line that no longer fits its box (Spec 17's "pages to watch" and any other), every check that fails, with the measure.
Then end your run; the main session resumes you with "stage 3 open" and any ruling your report needs.

### 3.4 Step 2: the tree, and the proof

- EG: the helper and its calls; K1 to K3 through the systems chain; `guide_build.py --self-test`; a strict build; a new guide check for R15's markup, references and display rows, with plants; a text diff of the built page against stage 2's page that shows Rule 06.4's and Rule 24.2's words and no other (`apply_text_diff.py`; the spans must not change a word). **Proof:** plates photographed at the same depth before and after (V51: hide the chapters before the plate in both builds) show only display lines moved.
- EP: Spec 17 and the pair; R15's tests on the HTML exports and the reading PDFs; every chapter's order once (the main session then runs the closing run). **Proof:** against stage 2's exports (the tree at 42d25494 or the commit the main session names), each moved export moves only inside its display lines' boxes, every other block stays where it is, and every export with no title, section or figure line that holds a pair, and no print display line, is byte for byte the same.
- Both: one writer per file; the build lock; the browser gate; `--out /tmp/claude-0/s/430769914178/scratchpad/closeout` for kit builds in the tree, each press PDF alone; measures by `measure.sh`; Tested and Not tested.

### 3.5 Spec 17b: the form of the pair after r (the main session's ruling after step 1, December 29; it replaces Spec 17's span, and Spec 17's word space stands)

**Correction, 23:15 UTC: the kerning figures printed in this section are wrong, and the form stands.** The main session's probe measured before the face had loaded, so its figures are a fallback font's. Engineer G read the font's own GPOS table (fontTools and HarfBuzz) and confirmed it in Chromium 159 after `document.fonts.load()`. The font's values, in em: before r, T −0.0566, Y −0.0396, W −0.0337, F −0.0103 (V has no pair with r); after r, c, d, e, g, o and q −0.0283, a −0.0205, v, x and y +0.0166, w +0.0083, f and t +0.0249, every other lowercase letter 0; capitals after r, J and T −0.0566, A −0.0396, Z −0.0337. Build from the font file, never from a figure printed here. The capitals to wrap before a wrapped r are the letters the font's table pairs with r.

**Why.** Step 1 found two faults in Spec 17's span (`<span style="letter-spacing:0;margin-right:{track}em">r?</span>`), and the main session measured a third in Chromium 159 with the kit's own font file (`work/build/scripts/apply/apply3b_kern_table_probe.cjs`, Inter Tight 800):
1. Engineer P: in ten exports the span's margin stops a balanced block from balancing, so a line breaks at a new word. Engineer G's two Rule 04.8 plates rewrap the same way.
2. A span is its own shaping run, so the font's kerning is lost at both of its edges. Spec 17 knew this for the gap inside the pair and so spanned the pair. But the font also kerns **T, V and W before r** (T and V by −0.0743 em, W by −0.0181 em), and a span that starts at r drops that: "Tracker" at 110 px would open 8 px between T and r, in the tracker's own name.
3. Spec 17's span ends after the second letter, so that letter loses its kerning to what follows; where a full stop or a comma follows, that is as much as −0.09 em.

**The form, "the r alone".** No margin, and nothing but `letter-spacing` on a span that holds one letter:
- Each r that a letter follows is wrapped **alone**: `<span style="letter-spacing:{k}em">r</span>`, where `{k}` is the font's own kerning for that pair. In Inter Tight 800 it is −0.0181 em before c, e, o and q and 0 before every other letter of the alphabet (measured; read the exact values from the font's GPOS table with fontTools and say where they differ from these). The gap after r is then the font's own advance and kerning with no tracking, which is what B26 asks, and the next letter keeps the style's tracking and its own kerning.
- Where a T, V or W stands right before a wrapped r, it is wrapped too: `<span style="letter-spacing:{track + kern}em">T</span>`, the style's tracking plus the font's kerning for that pair, so the capital keeps the tuck it has today. If another letter with a kerning pair to that capital stands before it, leave the whole word unwrapped and list it under "Not made".
- A doubled r is two spans. An r before anything but a letter is not wrapped.
- One table of kerning values serves the kit and the guide: EP writes it once from the font file as `work/build/app-kit/kern-after-r.json` (by style weight; a test that fails if the font file's values change), and EG's pass in `guide_build.py` reads the same file. Where a line switches style with the window (the guide's hinge headlines from 48em, the atlas register's heading), the span takes a class and the rule sits inside the style's own media query, as EG's `kr-w` does; outside that range the span must be neutral (`letter-spacing: inherit`) and proved to draw the same pixels as no span.
- R15 holds with one change: the span's text is one letter (`r`, or the T, V or W before it), and its style holds `letter-spacing` alone. Every other line of R15 and every test in its table stands; the count of r spans equals the count of pairs.
- **Dates set as figures take neither the word space nor the spans** (DR-425's precedent; Spec 17's own exclusion). H3 and smaller stay out.

**What each engineer proves first, in the scratch copy, before the tree** (ten minutes, then go on without waiting if all three hold; stop and report if one fails):
1. On a line with no wrap, the gap after each r equals the same two letters set at `letter-spacing:0` (within 0.02 px), every other gap equals today's, and "Tr", "Vr" and "Wr" stand as today.
2. Every balanced block breaks its lines where stage 2 broke them: EP on the ten exports its report lists, EG on Rule 04.8's two plates. If a block still rewraps with no margin in it, the cause is another one: find it before going on.
3. EP: Spec 17's "pages to watch", each line against its box again, since the widths differ a little from the span it was measured with.

**The base for stage 3's proof** is the commit the main session names in its "stage 3 open" message: stage 2 with the design director's fixes in (the email's masthead, the site's dense bar, Rule 03.6's email view and Rule 10.1's pillar sample).

**The editor's K2** follows this form; ED rewrites its clause when the helper is built.
