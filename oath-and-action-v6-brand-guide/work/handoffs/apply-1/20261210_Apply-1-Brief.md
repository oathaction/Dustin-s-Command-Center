# Apply 1: the brief

Oath & Action Brand Guide, Edition 06. December 10, 2026. Written by the main session for the eight owners of Apply 1, the first of three apply chats that make Dustin's answers on the fresh-eyes board (DR-465 to DR-473). One brief serves all. Find your code in each table.

Paths that start with `work/` or `brief/` are relative to `/home/user/Dustin-s-Command-Center/oath-and-action-v6-brand-guide/`. This chat's scratch is `S = /tmp/claude-0/s/452455676017/scratchpad`. Keep your own scratch in `S/a1/<your code>/` (make the folder).

## Part 1. What this chat does, and the rules of the room

### 1.1 What you are here to do

Thirteen outside reviewers read the whole rebuild cold (the fresh-eyes review, DR-458). Dustin approved their elevation plan on December 10. Apply 1 makes the part of it that lives in the guide's own chapters and shell: words, rule rows, captions, alts, small repairs, the shell pass, the guide's own search and chapter 26's token tools. It changes no kit renderer, spec or export and no chart title or drawing beyond the six chart-word changes this brief names. Apply 2 and Apply 3 follow with the kit, and chat 17 with the charts.

The bar is a finished brand and guide that look like the work of the best branding and design firm in the world, and that resonate with the public. Every change here was specified by a reviewer, tested by the creative director and approved by Dustin. Your job is to make each one exactly, prove it, and move nothing else.

### 1.2 Who you are

| Code | Role | Role file to read first | Your notes file, in `work/handoffs/apply-1/` |
|---|---|---|---|
| RL | Research lead | `.claude/agents/oa-research-lead.md` | `20261210_Apply-1-Research-Notes.md` |
| AL | Accessibility lead | `.claude/agents/oa-ux-accessibility-lead.md` | `20261210_Apply-1-Accessibility-Notes.md` |
| DD | Design director, then board builder | `.claude/agents/oa-design-director.md` | `20261210_Apply-1-Design-Notes.md` |
| ED | Editor | `.claude/agents/oa-editor.md` | `20261210_Apply-1-Editor-Notes.md` |
| ES | Engineer S: the shell and the build | `.claude/agents/oa-engineer.md` | `20261210_Apply-1-Engineer-S-Notes.md` |
| EC | Engineer C: the chapters' code | `.claude/agents/oa-engineer.md` | `20261210_Apply-1-Engineer-C-Notes.md` |
| DV | Data visualization lead | `.claude/agents/oa-dataviz-systems-lead.md` | `20261210_Apply-1-Dataviz-Notes.md` |
| CD | Creative director | `.claude/agents/oa-creative-director.md` | `20261210_Apply-1-CD-Review.md` |

Each of you is an archetype of the best in your field. Name no real person and imitate no real firm's style.

### 1.3 Rules of the room

1. **Read first:** `CLAUDE.md`; this brief; your role file; the rows DR-465 to DR-473 and D5-34 to D5-37 at the end of `work/ledger/20261020_Decision-Log.md` (search the log, never read it whole); then the findings on your list, whole, with `python3 -I work/build/scripts/apply/fe_find.py <ID or decision> [...]`.
2. **The specification for a change** is its finding's `elevation` cell, with three later layers that govern where they differ: the creative director's verdict for the decision (`work/handoffs/fresh-eyes/20261209_CD-Synthesis-Review.md`, section 3 and section 4's table), the editor's repairs to proposed words (`work/handoffs/fresh-eyes/20261209_Editor-Notes.md`, section 2 and "Words drawn inside the sketches"), and Dustin's answers. The report's table "What the first drawings showed" (`work/ledger/20261209_Fresh-Eyes-Elevation-Report.md`, section 5) gives measured limits; take the measured figure. The board's sketches are in `work/boards/fresh-eyes/img/` with their manifests beside them, and the builders' notes are in `work/handoffs/fresh-eyes/20261209_Board-Builder-*-Notes.md`. A sketch shows one way to draw a change; write each change afresh in its generator.
3. **Make only what is named.** A diff that moves anything this brief does not name is a fault to stop on and report. If a change cannot be made as specified, make the nearest form that keeps its meaning, say so in your notes, and write a register row (rule 12).
4. **One writer per file.** Section 2.2 names each file's writer. You edit no file another owner holds. When you finish a file another owner needs, write one line under "Status" in your notes, with the time from the clock: `<file>: done, <owner>'s now, HH:MM UTC`. Words for a file you do not hold go in your notes under "Words for <owner>", and that owner types them.
5. **Every change goes through a generator, a words module or a source file, never an output file** (V11's generator trap). After a generator runs, `git status --short` should show only the outputs your change names; you may run `git status` and `git diff`, and no other git command. The main session commits. Never run `git checkout`, `git stash`, `git add` or `git commit`.
6. **The lock.** Wrap every generator run, chart kit run, kit build and page build in `flock S/build.lock <command>` (with the real path). Never hold it across a long idle wait.
7. **Browsers.** Before opening a browser, run `bash S/browsers.sh` on its own call and read its words: open one only on "OK to open one". It always exits 0. One browser, one tab at a time, closed when done.
8. **Never touch:** `source/`, `deliverables/`, `work/build/app-kit/renderers/`, `work/build/app-kit/specs/`, `work/build/app-kit/oa-app.mjs`, `lib.mjs`, `work/build/exports/`, the chart kit's code (`work/build/chart-kit/kit.js`, `kit.css`, `checks.js`, `forms/`, `words.json`), `work/build/tokens/`, the identity masters and the fonts under `work/build/assets/`, any ledger in `work/ledger/`, and any board. The chart specs change only where section 2.3 gives them to DV.
9. **Measure each change in bytes before it lands.** After each change, or each small group of one kind, run `python3 -I work/build/scripts/apply/apply_measure.py row --owner <code> --label "<finding or decision ids>" --paths <the output files your generator rewrote>` and copy its first line into your notes under "Measures". The main session weighs the page before each commit. If the apply pass's net total passes 150,000 bytes the chat stops; say at once if a change of yours runs far over its estimate.
10. **Times** come from `date -u`, read in its own call, never written by hand.
11. **Routine calls.** Record each call you make as a line under "Routine calls": `- D5-xxx | decision | reason`. The main session numbers them.
12. **The register (DR-282).** Anything flagged and not made goes under "Not made" in your notes, one row each, in the register's columns: Code | Source | Where | What is wrong | Suggested fix | Why not made | Status.
13. **Honesty.** End your notes with "Tested" and "Not tested" as separate lists. Never describe a check you did not run. A fact a reviewer wrote from memory prints only after RL confirms it from the record.
14. **Writing rules** for every word in the guide and in your notes: `CLAUDE.md`'s rules and chapter 02 (`work/handoffs/phase-2/20261106_Voice-Writing-Rules.md`). Plain, spoken prose in active voice. No em dashes, antithesis, corrective negation, rhetorical triplets or filler intensifiers. Quote the locked brand lines exactly.
15. **Start your notes file in your first ten minutes** and add to it as you go, so nothing is lost if a run is cut short. Run Python with `-I`. Start no agents of your own.
16. **Facts, rulings and specs come first.** RL, AL and DD each write their first section inside their first 30 minutes, since ED, ES and EC build on it. Read each other's notes for what you need ("Facts", "Rulings", "Specs", "Contracts", "Words for"); send anything else to the main session as a line under "Requests".

## Part 2. The settled list, the files and the jobs

### 2.1 Settled and not to be changed

The locked identity of Master Brief section 3; the Civic Line icons; the atlas visual system; the chart system and the chart rules of DR-64; chapter 02's writing rules; chapters 01 to 26, the application kit and its exports as approved at Gates 2, 3 and 4; and every answer Dustin has given. Each changes only where his fresh-eyes answers name the change, and only by the part this brief gives to Apply 1. B34 and B39 are held and B36 is not made. Nonpartisan means one standard of evidence for everyone, with findings reported as the record shows them (DR-93); never manufacture balance. No reader tests with real people (DR-202). The handles and the web address stay labeled Illustrative. The guide stays one file.

What Dustin moved out of this chat (DR-470, DR-471): any change inside a kit export or inside a file the exports embed (Apply 2 or 3), and FE5-21, FE5-18, the new kit check and the title guard's list (chat 17). If one of your changes turns out to alter an export's bytes, stop and tell the main session.

### 2.2 Files and their one writer

| File | Writer | Then |
|---|---|---|
| `work/build/scripts/phase-2/guide_build.py`, `work/build/guide/shell/guide-shell.css`, `guide-shell.js`, `work/build/scripts/phase-2/guide_check.js` | ES | |
| `work/build/guide/front/where-to-start.json`, `edition.json` | ED | ES reads them |
| `guide_editor_ch01.py` (then `stage_b_identity_ch01.py` runs after it every time), `guide_editor_ch02.py`, `work/handoffs/phase-2/20261106_Voice-Writing-Rules.md` | ED | |
| `stage_a_identity_chapters.py` (chapters 03 and 08; copy the five files D4-222 names before its chain runs, and restore them after) | ED | |
| `stage_a_systems_ch05.py`, `stage_a_systems_ch06.py` (the systems chain, V46's note) | ED | ES, for Rule 05.7's three shapes; ES runs the systems chain once, after both |
| `stage_b_ch10_build.py`, `phase3_ch15_build.py`, `phase4_ch16_build.py`, `stage_c_ch17_build.py`, `stage_c_ch18_build.py` and the code set that holds Rule 18.14's file size, `phase4_ch22_build.py`, `phase4_ch24_words.py` | ED | |
| `phase3_ch13_build.py`, `phase4_ch23_build.py` | ED first | EC, for FE2-15 and FE13-17 |
| `phase3_ch14_build.py`, `phase3_ch14_rules_build.py` | ED | DV signs the words |
| `work/build/chart-kit/specs/s02.json`, `s03.json`, `s08.json`, `s09.json`, `s27.json`, `s30.json` and their sidecars | DV | |
| `selection_guide_build.py` | EC | |
| `apply_systems_ch11.py`, `apply_systems_ch11_ui.py`, `stage_a_identity_s08.py`, `stage_b_identity_ch12.py` | EC | |
| `stage_c_ch19_build.py` and its results file | EC | |
| `phase4_ch20_build.py`, `phase4_ch21_build.py`, `phase4_ch24_build.py` | EC | |
| `stage_c_ch26_build.py`, `token_table_build.py` | EC | |
| `work/build/app-kit/README.md` (the rotation log alone) | RL | ED reads its words |
| `work/build/scripts/apply/` (new scripts), `work/boards/apply-1/` | their makers | |

A generator not listed here has no writer in this chat. If your change needs one, ask under "Requests". The generator chain and its order are in section 3 of handoffs V12, V15 and V46 (`work/handoffs/phase-2/` to `phase-4/`); the kit's run orders are in V31, V33 and V46.

### 2.3 The jobs

Each ID is a finding or a decision in the map. "Words" means ED writes them; where the file is another owner's, ED writes them under "Words for <owner>".

**RL, facts first.** Write "Facts" in your first 30 minutes: one row for each, with the record you read, its address, the date you read it and your verdict (confirmed as written, confirmed with a change of words, not confirmed). Read primary records; the network is open, and `api.congress.gov` answers with the environment's key (send any value in `X-Api-Key`; never print a key). A fact you cannot confirm does not print.
- F1, FE11-07: Public Law 117-169 as "the August 2022 budget law", and the cap's start in January 2023, as Rule 13.8's plates use them.
- F2, FE11-17: each source's kind on Rule 01.16's plate, and the institute's funders from its own page.
- F3, FE11-09: the Texas sentence and the count's window (check D2-433 and D2-766 in the log first).
- F4, B18 (FE11-08): H.R. 7008's two parts and its sponsors' short title, for the deck on Rule 01.24's plate. DR-473 governs the tracker's name.
- F5, B18 (FE5-13): the three laws' numbers and years on S30, and S02's sentence on the July 2025 law with its refundability terms, against each chart's own sidecar and the law.
- F6, B19 (FE5-14): S27's title and first note against its data.
- F7, FE3-10: the six civic glosses, each against a public body's own definition.
- F8, B14 (FE10-12): the three device steps against the makers' own support pages (Windows contrast themes, Chrome's font size, iPhone Voice Control).
- F9, FE13-04: that the Federal Register lists documents open for comment.
- F10, B12 (FE4-06): each line the new plate quotes stands in the guide or the kit today, word for word, with its source; say which lines Apply 2 or 3 will change (B08, B25).
- Then FE11-16: the kit's rotation log in `work/build/app-kit/README.md`, with the six fields Rule 01.12 names, one row for each public piece in the kit. It adds no page bytes. Say which fields rest on your own reading.

**AL, rulings first.** Write "Rulings" in your first 30 minutes, then check the built work in one later turn (the main session resumes you).
- B14: FE10-01's four rows and FE13-08's row, each against W3C's own words for the criterion (fetch them from w3.org); chapter 02 takes one row for 3.1.2, so rule on the one form with ED. Rule 19.1's counts after them: the opener reads 50 met and 5 not used today. FE10-02's five matrix checks and their criteria. FE10-12's three scripts, marked as written from the makers' menus and not run.
- The shell: the size switch as Rule 18.3's radio group (FE10-15, FE13-09), "Skip this specimen" (FE10-21), the menu's dialog (FE6-07), the rail's foot label in a contrast theme (FE10-14), the check mark as a hidden shape that survives forced colors (FE13-03), and B33's search by Rule 18.15's pattern, with what `content-visibility: auto` does to a screen reader and to find in Chromium (FE6-05).
- Chapter 11's trackers read item by item with the picture unchanged (FE13-07), and its four parts.
- The 34 hidden descriptions (FE10-04, FE13-06): the form of the one sentence; then read ED's sentences.
- Chapter 26: the opener's five native selects and the Copy status line (B37); FE10-17.

**DD, specs first, then the look, then the board.** Write "Specs" in your first 30 minutes for the drawings below, each as measures an engineer can type, in the guide's own tokens and existing plate styles: the cover's cropped ampersand B, beak inside (B15, FE1-11; the board's sketch and the screens builder's notes say how it fits); the table plate "What a piece of ours holds" and the pair in chapter 02's opener (B12); the search field in the masthead from 64em and at the top of the phone menu, with its results and status lines (B33); the size switch as a radio pair in a plate's chrome (FE10-15); the check mark and Rule 05.7's three shapes as shapes the guide owns (FE13-03); "Skip to the failure case" and the fold of chapters 20 and 21's full-length frames under Rule 18.8's disclosure, "Show each page at full length" (FE6-13, B33); chapter 26's opener as five labeled choices with its answer line (B37); the labels on Rule 24.1's drawing (FE8-18); chapter 06's opener (FE2-12); the rail's foot label (FE10-14). Then, when the main session resumes you: look at each drawing as built at 1440 and 390 px, send one list of fixes, and build the board (section 2.5).

**ED, the words.** Every word change below, written into its generator where the file is yours, or under "Words for <owner>".
- Package A: FE1-11 with FE12-11 (the cover's sentence), FE2-09, FE2-12, FE2-13, FE2-14, FE2-26, FE3-20, FE3-21, FE4-15 (the storyboard's sentence alone; the label cues stay), FE4-17, FE4-18, FE5-22, FE6-22, FE6-28 and FE6-29 (words for EC), FE7-14, FE7-17, FE8-10, FE8-18 (the builder's note; the labels for EC), FE10-03 (words for EC), FE10-04 with FE13-06 (34 sentences, as a table of plate id and sentence; each file's writer places them), FE11-07, FE11-09, FE11-17, FE13-07 (alts, for EC), FE13-15, FE13-17 (the legend line), FE13-18 (the caption, for EC).
- Answers already given: FE13-02 (the sixteen lines exist; EC places them) and FE13-04's builders line in Rules 22.5 and 23.12.
- B11: Rule 13.8's row and one matching sentence for house rule H03, for published pieces and kit specimens; the guide's own plates keep the one word.
- B12: FE3-10 (the sheet's fifth part and the checklist's eleventh question), FE4-06 (the new plate; its opening line cites only rules the guide has, and claims no rule "asks for" a thing no rule asks for), FE4-13 (the opener's pair), FE13-16 parts (a), (b), (e), and (d) in chapter 15 alone.
- B14: the four rows, the five matrix checks and the three scripts, with AL's rulings.
- B15: FE13-01's colophon row ("Editorial commitment"), FE13-11's writer's route, FE1-18's order with DR-472's last sentence, FE1-10 (chapter 01's two plates move up, ids, captions and alts unchanged).
- B17: Rule 13.11's plate; the chart words go to DV. B18: H12's three sentences, Rule 01.24's plate under DR-473. B21: Rule 14.2's rows (one finding, an aim of 16 words and a limit of 20; a measure line that stops at the measure; large amounts in the largest unit, with a rule for a difference between rounded amounts) and Rule 14.10's sentence. The charts meet the new rows after chat 17's pass; say so in a register row. B37: the sentence above the table, Rule 26.7's Copy row, the status line, the opener's answer line and alt, and the Fonts rows of Rules 06.10 and 26.5.
- DR-473's list: every place in chapters 01 to 26 where a bill's or a law's short title prints, read against H12's new sentence. Change only B18's named places and FE11-07's two plates; list the others for Dustin with where each lives.
- Read every other owner's new words before the board is built (the search's labels and status lines, the chooser's lines, DV's chart words, RL's log).

**ES, the shell and the build.**
- The shell pass: FE6-07, FE6-19, FE6-23, FE10-14, FE10-15 with FE13-09 (all three parts), FE10-21, FE13-03 (the check mark on every correct plate and the `plate-use` labels; Rule 05.7's three shapes go into ED's chapter 05 generator after ED hands it over, then you run the systems chain once).
- B33: the guide's own search, "Find a rule", built at load from the headings and token names on the page, so the file gains no data (FE6-04); the `content-visibility` rule with its proofs (FE6-05): the browser's find, every hash jump, the rail's marker during a scroll, print, and the capture scripts. Give EC the contract for the fold's class names.
- B15 in the template: the colophon row, the cover's sentence and crop, the fourth route (`guide_check.js` counts routes).
- FE6-25's check: the build stops when a chapter prints a token version other than the one in `tokens.json`.
- The kit copies two rules from `guide-shell.css` by pattern (`.oa-at-2x { display: none }` and the `@media (min-resolution: 2dppx)` rule); leave both byte for byte as they are (D5-35).
- A text diff tool, `work/build/scripts/apply/apply_text_diff.py OLD.html NEW.html --json OUT`: for each chapter, rule and figure id, the words a reader sees or hears (text, alt, aria-label, title), with the ids whose words changed and the words that left and arrived. The main session uses it to prove only the named words moved.
- Prove your work: `guide_build.py --self-test`; the guide check's self-test with `--results` on a scratch path; a probe of the changed shell at 1440, 1024, 390 and 360 px; then tell the main session the page is ready for the quick check.

**EC, the chapters' code.**
- Chapter 26: FE6-25 (rerun, so three places print today's version), FE6-28, FE6-29, FE4-17's sentence. Hand these over first. Then B37 as its own hand-over, so the main session commits it alone: Copy hands over the short name with its surface class in the status line (FE6-24), the opener's five choices and answer line (FE6-26), the Fonts row and the `@font-face` rules to copy (FE6-27; chapter 06's row is ED's).
- Chapter 11: FE13-07 (all four parts), FE13-19, FE13-16 (b). `apply_systems_ch11.py` is an input of 13 kit plates (D5-35): leave `steps_svg` and everything the kit's `tools/ch11_marks.py` calls drawing the same bytes.
- Chapter 19: FE10-03 (the plate from the December 9 files; run veraPDF 1.30.4 at `/opt/verapdf/verapdf` on the reading PDFs and print what you find), FE10-17, and B14 (the map, the opener's counts, the matrix's five rows, the scripts).
- Chapters 20 and 21: FE6-13's link, B33's fold, B14's row for 2.4.5 in chapter 20, FE4-17's sentence, FE13-18's caption. Run each generator alone; if a plate goes stale or an export's bytes move, stop and report.
- FE13-02 in `selection_guide_build.py`; FE8-18's labels in `phase4_ch24_build.py`; then FE2-15 and FE13-17 after ED hands those two files over. If FE13-17's stroke or band lives in a kit file, leave it and write a register row for Apply 2.
- The close, when the main session says so: the kit's run orders for chapters 20 to 24, each export proved byte for byte against the last commit (D5-35), then the strict build.

**DV, the six charts.** B17: S03, S08 and S09's keys and headings ("Coded toward voters by the atlas", "Coded away from voters by the atlas") and one sentence in each reading guide. B18: S30's four labels and S02's note on the drawing with its terms moved to the notes, once RL's F5 is in. B19: S27's title and first note, once F6 is in; the title is "In dollars not adjusted for inflation, home prices rose in every state and DC from 1991 to 2026." unless the record says otherwise, and it holds B21's limit of 20 words. Sign ED's words for Rules 14.2 and 14.10 and FE5-22's sentence. Run the chart kit's own checks on the six. Capture each chart before and after at 1440 and 390 px into `work/boards/apply-1/img/` (the before from `S/build0/guide.html`, version 21's build), named `20261210_<Chart>-<Before|After>-<width>.png`; Phase 5 board 1 shows them again. No other spec changes, and no title but S27's.

**CD, one look.** When the main session starts you: read the board and its pictures against the rubric (Master Brief section 6), score the new drawings, and list Musts and Shoulds, each with its owner. You rescore every changed item from the built work at the close of Apply 3.

### 2.4 What every owner returns

Your notes file, with these sections where they apply: Status (hand-over lines), Facts or Rulings or Specs, Contracts, Words for <owner>, Requests, Routine calls, Measures, Not made, Tested, Not tested. End your run with a summary of ten lines or fewer.

### 2.5 The board

`work/boards/apply-1/20261210_Apply-1-Board.html`, built by a script DD writes in `work/build/scripts/apply/apply1_board_build.py`, in the form of `work/build/scripts/fresh-eyes/elevation_board_build.py`: one self-contained page with its pictures in `img/`, today beside the change, each figure at its picture's width (V48's note). Panel 1 is the one question for Dustin: B37's five choices and Copy, built and shown before it stays in. Then every change a reader can see, by decision; DV's six charts before and after; DR-473's list of short titles; the bytes; what moved to Apply 2, Apply 3 and chat 17; Tested and Not tested. The main session supplies the bytes, the lists and the reply line, ED reads its words, and the board's own check runs before it is published (axe at 1440, 390 and 360 px, no sideways scroll, every link and picture).
