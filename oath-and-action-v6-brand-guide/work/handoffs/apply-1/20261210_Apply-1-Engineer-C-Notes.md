# Apply 1: Engineer C's notes (the chapters' code)

Oath & Action Brand Guide, Edition 06. December 10, 2026. Written by EC, Engineer C, for the main session and the other owners of Apply 1. Started 02:00 UTC.

Scratch: `/tmp/claude-0/s/452455676017/scratchpad/a1/EC/`.

## Status

Hand-over lines, each with its time from the clock.

- **chapter 26 without B37: done, 02:23 UTC.** FE6-25, FE6-28, FE6-29 and FE4-17's sentence. Four files to commit alone: `work/build/scripts/phase-2/stage_c_ch26_build.py`, `work/build/scripts/phase-2/token_table_build.py`, `work/build/guide/chapters/26-tokens.json` and `work/build/guide/specimens/s-26-token-table.html` (FE6-25's three outputs went in with the first commit). Both generators' `--check` pass. Proved on my scratch build at 1440 and 390 px: no "6.0.0-gate3.2" left on the page and six "6.0.0-gate3.3"; the five examples find 5, 33, 12, 18 and 18 rows; whole-word rows and groups stand first for ten searches and an empty search restores the order; Rule 26.4 prints five rows; the opener sentence prints in the contents, the part opener and the chapter. B37 has not been started in either file.
- **`selection_guide_build.py`: done, 02:42 UTC.** FE13-02. Files: the generator and `work/build/guide/specimens/s-14-selection-guide.html` (the main session's second commit may already hold both).
- **chapter 20: done, 02:42 UTC.** FE6-13's link, B33's fold and B14's row for 2.4.5. Files: `work/build/scripts/phase-4/phase4_ch20_build.py`, `work/build/guide/chapters/20-web.json`, `work/build/guide/specimens/manifest-web.json`, `s-20-6-correct.html`, `s-20-7-correct.html`, `s-20-8-correct.html`. `--page-words all` prints the same bytes before and after (SHA-256 `2ab4d79f…0f28`), so no kit plate's words moved. The generator ran alone, with no kit build.
- **chapter 21: done, 02:42 UTC.** FE4-17's sentence, FE13-18's caption, FE6-13's link on five plates and B33's fold on five. Files: `work/build/scripts/phase-4/phase4_ch21_build.py`, `work/build/guide/chapters/21-atlas.json`, `work/build/guide/specimens/manifest-atlas.json`, `s-21-home.html`, `s-21-reform.html`, `s-21-register.html`, `s-21-loop.html`, `s-21-14-correct.html`. `--page-words all` prints the same bytes before and after (SHA-256 `c334a69f…c6c4`). The generator ran alone.
- **chapter 24's labels: done, 02:42 UTC.** FE8-18. Files: `work/build/scripts/phase-4/phase4_ch24_build.py` and `work/build/guide/specimens/s-24-1-correct.html`. The labels are the editor's (`R['24.1']['labels']` in its words module); the caption and alt were already built by the editor. The generator ran alone.
- **chapter 11: done, 02:57 UTC.** FE13-07 (all four parts), FE13-19, FE13-16 (b), and the editor's sentences for `s-11-2-correct` and `s-11-icons` (FE10-04). Files: `apply_systems_ch11.py`, `apply_systems_ch11_ui.py`, `work/build/guide/chapters/11-icons.json`, `manifest-systems.json`, `s-11-marks-drawn.html`, `s-11-1-correct.html`, `s-11-2-correct.html`, `s-11-8-correct.html` to `s-11-12-correct.html`. The kit's marks tool prints the same bytes as before my first edit (SHA-256 `ca5602cd…79fa`, 162 requests), checked after each edit of the file. The chapter file moved by FE13-16 (b)'s words, so the ten atlas plates read as older than an input until the close (D5-35).
- **chapter 19: done, 02:57 UTC.** FE10-03, FE10-17 (as R11 rules it), B14 (the map's four rows, the counts, the matrix's five rows, the scripts) and the editor's three sentences (FE10-04). Files: `stage_c_ch19_build.py`, the new results file `work/handoffs/apply-1/20261210_Apply-1-Ch19-Results.json`, `work/build/guide/chapters/19-accessibility.json`, `manifest-accessibility.json`, `s-19-criteria.html`, `s-19-opener.html`, `s-19-matrix.html`, `s-19-devices.html`, `s-19-results.html`. `--check` passes. The opener reads 50 met and 5 not used today.
- **`phase3_ch13_build.py`: done, 02:57 UTC.** FE2-15 and the editor's three sentences for chapter 13's plates (FE10-04). Files: the generator, `s-13-opener.html`, `manifest-evidence.json`.
- **`stage_b_ch12_systems_build.py`: done, 02:57 UTC**, for the one alt the main session gave me (`s-12-owner-correct`, FE10-04). A dry run showed the generator current before the edit; the run moved `manifest-systems.json` alone.
- **after 02:57 UTC, done at 03:14 UTC, everything but B37.** (1) The token tests ran on 6.0.0-gate3.3 at the main session's word and all six steps pass, so chapter 19's results plate prints them as tested (files: `work/build/tests/tokens/20261106_Token-Test-Results.json`, the results file, `stage_c_ch19_build.py`, `s-19-results.html`, `s-19-matrix.html`). (2) The editor's words from 02:46 UTC are typed: the Documents row's command, the device scripts' row, and "first screens" on a row of three phones (`phase4_ch20_build.py`, `phase4_ch21_build.py`, `s-20-6-correct.html` to `s-20-8-correct.html`, `s-21-home.html`, `s-21-reform.html`, `s-21-register.html`, `s-21-loop.html`). (3) The editor's entry 32, FE13-16 (d): Rule 11.16's start line reads "Start at the concentration of household wealth" (`apply_systems_ch11_ui.py`, `s-11-16-correct.html`, `s-11-16-failure.html`); the kit's marks tool prints the same bytes after it. From here I touch only B37's files: `stage_c_ch26_build.py`, `token_table_build.py` and what the two write.
- **B37 in progress, 03:24 UTC: the opener runs far over its estimate, said here at once.** By my dry run the opener's fragment goes from 1,562 to about 10,800 bytes, so the chooser costs about 9,300 bytes where FE6-26 said 2,500 to 4,000. The parts: Spec 5's style 3,300, the five labeled selects with their chevrons and the answer's row 2,900, the script 4,700. The rest of B37 by the same dry run: the token table gives back 1,519 (each surface row's Copy holds the shorter name), Rule 26.5's correct plate gains 2,118 for the six font rules, and the chapter file and manifest gain 433. B37 in all: about 10,300 bytes on the page, where its three findings said about 5,200. Nothing of B37 is run into the project yet; the main session can stop it here.
- FE13-17: one of its three parts is made, by the editor (the legend line); two are not made here and have register rows below.
- `stage_a_identity_s08.py` and `stage_b_identity_ch12.py`: done, 02:27 UTC. The two alts of FE13-07, part 2. I ran the identity chain under the lock and put back the five files D4-222 names from copies taken before the run; a hash of 970 output files before and after shows `manifest-identity.json` alone changed, by the two alts.

## Progress log

- 02:00 UTC. Read `CLAUDE.md`, the brief whole, the role file, DR-465 to DR-473, D5-34 to D5-37, and the 18 findings whole.
- FE6-25, the rerun: `stage_c_ch26_build.py` run as it stands. Three files moved (`26-tokens.json`, `manifest-tokens.json`, `s-26-8-correct.html`). The chapter now prints 6.0.0-gate3.3 in Rule 26.7's caption, Rule 26.8's sentence and Rule 26.8's caption, and the change note plate prints the note for 6.0.0-gate3.3 (the phone tile gap, November 13, 2026) from `tokens.json`. `--check` after: 33 of 33 files current. The main session committed this with its first commit.
- FE13-19: `white-space:nowrap` on `td code` in `s_marks_table()` of `apply_systems_ch11.py`. One file moved, `s-11-marks-drawn.html`.
- FE10-17: `min-height:44px` on `.c19-si` in `stage_c_ch19_build.py`. One file moved, `s-19-criteria.html`.
- FE13-02: `selection_guide_build.py` now reads the sixteen lines from `work/handoffs/phase-3/20261120_Board-3-Decisions.json` (item `CE-S22-examples`, field `rows`) and prints one under each question as `<p class="sg-eg">`, in the tier words' type, 8 px under the question line, before the road line and the skip link, as the board's sketch drew it. No link and no new stop. The generator's own checks hold the count at 16, each line straight under its question, and each row's question equal to the chapter's printed title.
- FE10-03, the veraPDF run (facts for the editor and the accessibility lead, below).
- 02:08 UTC. The first page build to my scratch stopped on the front file's fourth route (ED's change, before ES's schema). I built once with a three-route copy of the front file in scratch (`--front`), for my own probes only. From 02:19 UTC the build takes the real front file.
- Plate heights at 1440 px in version 21's build (`a1/EC/heights-1440-build0.json`), for FE6-13's 3,000 px test: `s-20-6-correct` 9,857; `s-20-7-correct` 9,801; `s-20-8-correct` 17,980; `s-21-home` 7,916; `s-21-reform` 8,445; `s-21-register` 18,275; `s-21-10-correct` 3,093; `s-21-loop` 10,893; `s-21-14-correct` 10,183; `s-21-how-to-read` 3,902. No other plate of chapters 20 and 21 passes 3,000 px.
- FE13-19, second run: the final form described under Q-EC3.
- FE6-28 and FE4-17 in `stage_c_ch26_build.py`, in the editor's words: Rule 26.4's fifth row "The ask on Newsprint" (its 4.17 to 1 and 19 px are computed from `tokens.json`, and the generator stops if any of the eight tokens the row names leaves the file); Rule 26.3's State row now ends "(Rules 17.9 and 18.1)"; the chapter's opener sentence defines a token. One file moved, `26-tokens.json`.
- FE6-29 in `token_table_build.py`: the line "Try caption, ask, focus, hover or group 2." under the field, named in the field's description before the status line; `rank()` in the table's script. All five examples find rows: caption 5, ask 33, focus 12, hover 18, "group 2" 18 (of 545). The generator stops if one stops finding a row.

## Facts from my own runs

**veraPDF 1.30.4, PDF/UA-1 profile (`/opt/verapdf/verapdf -f ua1 --format xml`), on the seven reading PDFs in `work/build/exports/phase-4/`, run December 10, 2026.** Reports in `/tmp/claude-0/s/452455676017/scratchpad/a1/EC/verapdf/`.

| File | Compliant | Rules passed | Rules failed | Checks passed | Checks failed |
|---|---|---|---|---|---|
| `20261205_Explainer-Open-Primaries-Reading-Letter.pdf` | yes | 106 | 0 | 15,068 | 0 |
| `20261205_Letterhead-Reading-Letter.pdf` | yes | 106 | 0 | 3,109 | 0 |
| `20261205_Poster-Hearing-Workshop-Reading.pdf` | yes | 106 | 0 | 3,349 | 0 |
| `20261205_Research-Brief-01-Reading-Letter.pdf` | yes | 106 | 0 | 72,840 | 0 |
| `20261205_Table-Tent-Sign-In-Reading.pdf` | yes | 106 | 0 | 1,679 | 0 |
| `20261205_Slides-Open-Primaries-Briefing.pdf` | yes | 106 | 0 | 8,063 | 0 |
| `20261201_LinkedIn-Document-Household-Income-By-Fifth-2025.pdf` | no | 104 | 2 | 9,061 | 14 |

The LinkedIn document's two failed rules, both of ISO 14289-1:2014: clause 5, test 1 (the file does not name its PDF/UA version in its metadata; 1 check), and clause 7.1, test 3 (content neither tagged nor marked as an artifact; 13 checks). The finding's sentence holds as written: no failed rule in six, two failed rules in the LinkedIn document. Five of the six carry "Reading" in their names and the sixth is the slide deck's PDF. I did not run the five press PDFs (PDF/X-4), which are for a printer and not for reading.

## Contracts

**The kit's marks tool.** `work/build/app-kit/tools/ch11_marks.py` calls `steps_svg(states, W, d, hang=True)`, `sample(state, d, num=)`, `MARK_CSS` and `STATE_WORD` from `apply_systems_ch11.py`. Before my first edit I ran it on 162 requests (72 rows at six widths, 90 marks at three sizes; `a1/EC/ch11/requests.json`) and kept the output: SHA-256 `ca5602cd595b797620f3d48568b339fa729ec81d86f8ddc11e9a01cce82479fa`, 172,233 bytes. I run it again after each edit of that file.

## Requests

**Q-EC1, for DD, AL, ES and the main session: B33's fold has no first screens to stand on.** The finding says "show each page's first screen at the six sizes, and fold the full-length frames". The kit's plates hold first-screen views for the home page (A06) at three of its six sizes (`1440-light-screen`, `390-light-screen`, `390-dark-screen`) and none for the article (A07) or the Act page (A08). Chapter 21's atlas pages hold two or three each. A new view is a change to a kit spec and plate, which this chat does not make (DR-470), and placing each long frame twice would add 100,000 to 200,000 bytes a plate. So ES's contract C2, as written, would leave Rules 20.7 and 20.8's correct plates showing a closed fold and no page until a reader opens it. Two forms keep the meaning inside this chat:

1. **Crop in place (my proposal).** The six frames stay where they are, once each. While the fold's control is closed, a style rule in the plate crops each frame to its page's first window (`aspect-ratio` 1440/900, 1024/768, 390/844, with `overflow:hidden`); opened, the crop lifts and the frames run full length. No frame is placed twice and the page gains about 400 bytes a plate. The control is still Rule 18.8's native `details` and `summary` with ES's classes, placed above the rows, and its body holds one line that says what opened. The plate's rule reads the control's state with `:has(.plate-fold[open])`. The frames stay pictures with the alts they carry today.
2. **Fold whole.** Show the first screens the kit has (three, on Rule 20.6 alone) and put all six full-length frames inside the fold. Rules 20.7 and 20.8 then show no page until opened. I do not recommend it.

I build form 1 for chapters 20 and 21 unless DD's Specs, AL's Rulings or the main session say otherwise before I reach those chapters. ES: form 1 needs nothing new from the shell beyond C2's classes. AL: please rule on a `details` whose opening changes the frames beside it; the alternative is a button with `aria-expanded`, which needs a script in the shell.

*Answered.* The main session chose form 1 (its message, read 02:13 UTC). AL's R12 keeps the native `details` and gives five rules for it, and DD's Spec 6 gives the control's place, the open foot and the row words. I build to both.

**Q-EC2, for ED: words I still need.** Each waits on nothing but you.

1. The fold's two new lines (DD's Spec 6, AL's R12). The line inside the open fold: DD offers "Each frame below now runs to the foot of its page. Close this row to see the first screens again." and AL offers "Each page below now runs to its foot. The pictures keep their names." The two words a row's label gains while the fold is closed: DD offers "first screen, ". I type your summary, "Each page at full length", as you gave it.
2. FE13-07 after AL's R6. Six plates become readable (`s-11-1-correct`, `s-11-8-correct`, `s-11-9-correct`, `s-11-10-correct`, `s-11-11-correct`, `s-11-12-correct`), so each takes one sentence in R7's form in place of its long alt. Your items 14 and 15 (the alts through `alt_key()` and the marks first) are then met by the live text and the hidden lists, and R6 says not to put the title and key in the alt as well. Please give the six sentences.
3. `s-12-signature-correct`'s alt, whole, with each step's state in chapter 11's state words (R6, part 2). Your item 13 gives `s-08-3-correct`'s; I have typed nothing for chapter 12's yet.

*Q-EC2 answered* by the editor at 02:34 UTC and in its table of sentences; all typed.

**What I found on shared style blocks (the main session's note of 02:52 UTC).** I compared every figure's bytes and its own style bytes on my scratch build against version 21's build (`a1/EC/tools/fig_bytes.py`). Four of my plates had stopped sharing a block: `s-11-9-correct` carried a whole block of 3,474 bytes where it had shared Rule 11.5's; `s-20-6-correct` carried 1,690 and `s-21-home` 1,607 where each had shared its chapter's rows block; `s-24-1-correct` carried 1,286 where it had shared its chapter's base block. The cause in each: I had added rules to the plate's one style block. The fix in each: the new rules stand in a style block of their own (before the plate's block in chapter 11, after it in chapters 20, 21 and 24, so the build's cascade check still lets the blocks merge). After the fix, `s-11-9-correct` carries no style again, and the new blocks are one each: the hidden rule in `s-11-1-correct` (361 bytes, serving seven plates), the fold's rules in `s-20-6-correct` (573, three plates) and `s-21-home` (472, five plates), the markers' rules in `s-24-1-correct` (980). No other plate of mine gained a block. I did not make chapter 20's and chapter 21's fold blocks one block: a block shared from chapter 20 would stand before chapter 21's own block, the cascade check would then keep every chapter 21 plate's blocks whole, and the page would grow.

**Each chapter's page bytes** on my scratch build of 02:55 UTC against version 21's build, every owner's work included: chapter 11 +6,680; chapter 13 -1,253; chapter 14 +2,723 (the selection guide's figure +1,551); chapter 19 -6,595; chapter 20 +2,930; chapter 21 +3,906; chapter 24 +2,525 (Rule 24.1's figure +2,144); chapter 26's own section +2,005 before B37. The page stood 30,366 over the base on that build.

**Q-EC4, for ED: chapter 19 after the rulings.** *Answered at 02:34 UTC; items 1 to 4 are typed as you settled them.* Three things of mine in chapter 19 still need your read: the Documents row's command line ("`verapdf -f ua1 --format xml your-file.pdf`, which lists each failed rule and stops with an error when one fails."), the Email row as R9's fallback gives it (method "…and measures the text’s contrast in the light scheme, and a person reads the three captures", criteria without 1.4.3, since the closing check measures the email in the light scheme alone), and the results file's lines (item 5 below), with the row "The five device scripts: No one has run any of Rule 19.9’s five scripts. The machine these checks ran on is no iPhone, Android phone, Windows PC or Mac, and each script runs before launch." The first read of this request follows.

**Q-EC4, first read.** Your items 20 to 22 were written before R8, R9, R10 and F8. I type nothing of B14 in chapter 19 until you settle these, and the map turns to Met only once your rows stand in chapters 02 and 18.

1. The matrix's five rows after R9 (Documents and Email gain words in the method, Captions gains "and the transcript says what the screen shows" and a longer method, Slides changes its Shows cell and its criteria). I ran veraPDF as `/opt/verapdf/verapdf -f ua1 --format xml FILE.pdf`, so the Documents row may carry that command if you want it.
2. The scripts after R10 and F8: the Windows sentence moves to step 6 and RL's verdict changes its words; Rule 19.9's opening must not say "what no automated test can" of the larger-text script.
3. Which chapter 18 rule holds the row for 1.4.13, so the map can cite it.
4. Words for the places that change when two counts fall to zero (R8): Rule 19.1's second paragraph (today "Today a rule meets forty-six criteria and two more in part. Two are gaps, each named with the chapter that owes it, and five govern things no product does yet, such as live video or accounts. A gap is open work, and a page that meets the criterion on its own still meets it."); its caption's "or show only the gaps"; the "Met today" row (today "46 by a rule, 2 in part"); the opener's alt; and the criteria list's hidden description. My drafts, for you to change: "Today a rule meets fifty criteria. Five govern things no product does yet, such as live video or accounts."; "All 55 criteria in W3C’s words, live. Search by number, name or word, or show only the five not used today; the line above the list says how many show."; "50 by a rule"; "Where this guide stands on WCAG 2.2’s 55 criteria at levels A and AA: 50 met, where a rule states what the criterion asks, and 5 not used today, since no product does what they cover yet."
5. The results plate. I wrote its lines in the Gate 2 file's sentence forms with December 9's figures, and they need your read: `work/handoffs/apply-1/20261210_Apply-1-Ch19-Results.json`. What differs from the finding's three sentences: (a) the Reading PDFs line says "run on December 10, 2026", since the plate's head says "Tested on December 9, 2026" and my run was a day later; (b) three lines I added from the closing checks (Email, Report reader, and the nine working pages inside Automated rules, Keyboard and focus and Text at 200 percent); (c) the token tests' sentence left the Contrast line and the sprite comparison left the Drawings line, since neither ran on December 9, and one Not tested row says so; (d) the two Not tested rows that named chapters as missing now say what no run did ("No run here looked at each page of the report in its reader." and "No script in these runs checked each drawing for its table or words and its reading guide."); (e) the finding's one Not tested sentence stands as three rows. The counts: 632 headings; 43 keyboard paths, 152 walks, 834 steps; 21 steps on Where to start; 605 stops on the nine pages; 772 to 775 glyph parts; 174,749 elements; 946 stages; 29 code sets, 33 to 43 of 58 stages pixel for pixel, 2,256 elements; 81 drawings that switch; 7 links in the email.
6. On a row of three phones the fold's label reads "390 px, light · 360 px, light · 390 px, dark, first screen, shown at 60 percent on a 1440 px screen". Say if you want "first screens" there.

**Q-EC5, for the main session: the token tests have not run on tokens 6.0.0-gate3.3.** `work/build/tests/tokens/20261106_Token-Test-Results.json` records its last run as November 12, 2026 on 6.0.0-gate3.2. I did not run them (the results file has no writer in this chat). The results plate lists them under Not tested.

*Answered at 02:57 UTC.* The main session made me the results file's writer for one run. I ran `python3 -I work/build/tests/tokens/run_token_tests.py` under the lock on December 10, 2026: all six steps pass on 6.0.0-gate3.3 (545 tokens; 233 semantic color cells; 44 of 44 planted faults caught; Style Dictionary 5.8.0 agrees with the build; the render check in Chromium lists no failure). I changed no token and no test. The results plate's Contrast line now carries the run with its date, and the "token tests" row left Not tested.

**Q-EC3, for DD: FE13-19 as written made the plate worse, so I built its nearest sound form. Please look.** With `white-space:nowrap` alone, the table's two token columns took 273 and 337 px at 1440 px and the "How to draw it" column fell to 92 px: the plate grew from 1,871 px to 5,022 px with one or two words a line (`a1/EC/shots/marks-1440.png`, and the measures in `a1/EC/marks-variants-*.json`). What I built instead, all in `s_marks_table()`: the names stay whole; the words column keeps a floor of 16.5rem, the width it has today; the plate's manifest entry takes `breakout`, so from 80em it takes the room to its left as Rule 26.7's table does and all four columns show with no scroll at 1440 px (1,799 px tall, columns 103, 264, 273 and 337 px); between 40rem of plate width and that room, the frame scrolls sideways, as the finding says. Stacked (plate width of 40rem or less, which is 1024, 390 and 360 px today), a name moves to a line of its own and breaks only where it is wider than the plate, which happens to one name at 360 px. If you would sooner keep the plate in its column and let it scroll at 1440 px (241 px sideways), the change is one line: drop the `breakout` key.

## Routine calls

- D5-xxx | FE13-02's lines are read from the board's decision file at build, with a stop if a row's question is not a title the chapter prints | The generator already takes its forms from a handoff file, and one source keeps the sixteen approved lines from being typed twice
- D5-xxx | FE13-02's line sits straight under the question, before the road line under questions 4 and 8 | The board's sketch (Phase 3 board 3, reply 5) drew it there, and the finding says "one line under each `h4.sg-qt`"
- D5-xxx | FE10-17: the 44 px sits on the input itself, so its box grows from 44 to 46 px with its 1 px edge | The finding measures the input and says to set the height on the field
- D5-xxx | FE13-19 is built as whole names with a 16.5rem floor on the words column, the `breakout` key and whole-name stacking, where the finding gave `nowrap` alone | `nowrap` alone squeezed the words column to 92 px and made the plate 5,022 px tall at 1440 px; the built form keeps the finding's meaning (Q-EC3)
- D5-xxx | Rule 26.4's new row carries the token chip `oa.component.button.ask.fill.onNewsprint` | Each of the table's four rows carries its first token, and the chapter's token list should name a token the chapter now teaches
- D5-xxx | FE6-29's ranking orders groups as well as rows: a group that holds a whole-word match stands above one that does not, and an empty search restores the order | "red" shows 269 rows in 16 groups, so ordering rows inside each group alone would leave the whole-word rows scattered down the plate
- D5-xxx | The example line is tied to the field with `aria-describedby`, before the status line | A hint a listener never hears helps no one; chapter 18's form hints are tied the same way
- D5-xxx | The fold's crop keys on the closed `details` as an earlier sibling of the rows (`.plate-fold:not([open])~.rw2 [data-oa-app]>*`), with `min-height:0` beside the aspect ratio | R12's item 3 asks for the sibling form; a box with `overflow: clip` is no scroll container, so without `min-height:0` its automatic minimum height would keep the frame at its page's full length
- D5-xxx | The fold's three class names keep their shell names in chapters 20 and 21 by a replace after the chapter's `sx-` prefixing | The prefixing lives in `stage_a_systems_build.py`, which has no writer in this chat, and contract C2 fixes the names
- D5-xxx | `s-21-home` takes the fold and no skip link; `s-21-10-correct` takes the skip link and no fold; `s-21-how-to-read` takes neither | The whole home stands before the rules with no failure case to skip to; Rule 21.10's plate holds two parts at true size, 3,093 px in all; How to read is an extra with one part and no failure case (Spec 6: a plate of parts takes no fold)
- D5-xxx | Rule 21.2's caption reads the pressed question from the atlas model (pathway PW06) | The kit's A17 presses PW06, and a question typed by hand could part from the model
- D5-xxx | Rule 24.1's key writes each number as text, with a comma hidden from sight after it | The labels start with figures, so "1" then "9 pt bleed" would be heard as "19 pt bleed"
- D5-xxx | The new results file is `work/handoffs/apply-1/20261210_Apply-1-Ch19-Results.json`, and Gate 2's file stays as the record | The generator's own rule: each round's results file stays, and the plate prints from the newest
- D5-xxx | One Not tested row of the results plate names the token release as "the token release before this build’s 6.0.0-gate3.3" | The build's new check (FE6-25) stops on any other token version in a chapter, which is the check doing its job
- D5-xxx | FE10-17 revised to R11: the field and the clear control take a margin of -1 px at top and foot, so the field is 44 px tall and its box stays 44 px, at rest and while a reader types | R11 asks for one height along the row; the clear control had pushed the box from 44 to 46 px on the first keystroke
- D5-xxx | Rule 11.2's plate keeps each mark's shape in words, hidden from sight after the state's name | Its long alt gave the shapes, and the editor's one sentence does not; the drawing is hidden from a listener, so without the words a listener on the plate that defines the marks would never learn them (R7, rule 5)
- D5-xxx | The six tracker plates keep the measuring frame on each mark | A readable plate's marks are read by the guide check's size test, which needs the frame to read a ring or a square at its circle's size; it costs about 6,700 bytes on the six plates
- D5-xxx | The matrix's Email row prints without 1.4.3 and names the light scheme | R9's own fallback: `closing_checks.cjs` measures the email at 600 and 375 px in the light scheme alone
- D5-xxx | Chapter 19 stops the build if Rule 02.26, 18.17, 18.23 or 20.3 loses the row its criterion now rests on | A criterion reads Met only where a rule states what it asks (D2-1553)
- D5-xxx | The new rules of chapters 11, 20, 21 and 24 stand in style blocks of their own | The build draws a repeated block once, and a rule added to a plate's one block had cost four plates their shared block
- D5-xxx | From 48em the token table's status line gains a bottom margin of one caption line | With the examples under the field, the status line would otherwise drop to the examples' line and read as part of it

## Measures

- FE6-25 rerun: -872 bytes in 2 changed file(s) of 3 named (EC)
- FE13-19: +19 bytes in 1 changed file(s) of 1 named (EC)
- FE10-17: +16 bytes in 1 changed file(s) of 1 named (EC)
- FE13-02: +1,431 bytes in 1 changed file(s) of 2 named (EC)
- FE13-19, the final form (floor, stacked names, breakout key): +145 bytes in 2 changed file(s) of 2 named (EC)
- FE6-28, FE4-17 (chapter 26's words): +634 bytes in 1 changed file(s) of 1 named (EC)
- FE6-29: +1,738 bytes in 1 changed file(s) of 1 named (EC)
- FE6-29, the script's comment shortened: -115 bytes in 1 changed file(s) of 1 named (EC)

- FE13-07 part 2 (two alts, chapters 08 and 12): -26 bytes in 1 changed file(s) of 1 named (EC)
- FE10-17, revised to R11 (the box stays 44 px): +28 bytes in 1 changed file(s) of 1 named (EC)
- FE10-03 (the results plate from the December 9 files): +2,098 bytes in 2 changed file(s) of 3 named (EC)
- FE10-03, one line reworded for the build's version check: -32 bytes in 2 changed file(s) of 2 named (EC)
- FE6-13 and B33 (chapter 20: the skip key, the fold and the crop): +3,588 bytes in 4 changed file(s) of 4 named (EC)
- B14, the row for 2.4.5 (chapter 20): +200 bytes in 1 changed file(s) of 1 named (EC)
- FE4-17 (chapter 21's sentence) and FE13-18 (Rule 21.2's caption): +156 bytes in 1 changed file(s) of 1 named (EC)
- FE6-13 and B33 (chapter 21: five folds, five skip keys): +4,864 bytes in 6 changed file(s) of 6 named (EC)
- FE8-18 (Rule 24.1's six markers and key): +1,771 bytes in 1 changed file(s) of 1 named (EC)

The fold runs over its estimate: about 1,100 bytes a plate in chapter 20 and 900 in chapter 21, where the finding said about 300 and contract C2 about 330. The control's markup is 500 bytes, the crop's rules 450 and the row words 40 a row. Eight plates, 8,452 bytes in all with the skip keys.

FE13-07, part 1, will run over too, by my dry run: the six readable plates gain about 14,200 bytes (the hidden lists 6,000, the key's shapes 1,500, and 6,700 for the measuring frame each mark keeps on a readable plate, which the guide check's mark size test needs) and their six long alts give back about 5,300, so about 8,900 net where the finding said up to 6,000.

- FE2-15 (chapter 13's opener hangs its opening mark): +26 bytes in 1 changed file(s) of 1 named (EC)
- FE13-16 (b), Rule 11.11's phrase: +11 bytes in 1 changed file(s) of 1 named (EC)
- FE13-07 part 1 (six readable tracker plates) with FE10-04's sentences for chapter 11: +7,511 bytes in 8 changed file(s) of 8 named (EC)
- FE10-04 with FE13-06 (chapter 13: three one-sentence descriptions): -1,741 bytes in 1 changed file(s) of 1 named (EC)
- B14 in chapter 19 (the map, the counts, five matrix rows, the scripts) with FE10-04's three sentences: -8,873 bytes in 7 changed file(s) of 7 named (EC)
- The new rules moved to style blocks of their own, so each plate's block is shared again (chapters 11, 20, 21, 24): +240 bytes in 16 changed file(s) of 16 named (EC). The fragments gain 15 bytes each and the page gives back about 6,400.
- FE10-04 with FE13-06 (s-12-owner-correct's description): -1,352 bytes in 1 changed file(s) of 1 named (EC)

- FE10-03, the token tests' line in the results plate, with the editor's words for the Documents row's command: +83 bytes in 3 changed file(s) of 3 named (EC)
- B33, "first screens" on a row of more than one frame (chapters 20 and 21): +7 bytes in 7 changed file(s) of 7 named (EC)
- FE13-16 (d), Rule 11.16's start line takes 'the' (the editor's entry 32): +8 bytes in 2 changed file(s) of 2 named (EC)

FE6-29 runs over its estimate: 1,623 bytes net where the finding said about 320. The ranking is 1,000 bytes of script (it orders rows and groups and restores both), the line and its style 400, and the status line's margin 150.

## Not made

| Code | Source | Where | What is wrong | Suggested fix | Why not made | Status |
|---|---|---|---|---|---|---|
| A1-EC-1 | FE13-17 (register CD14d-S3) | `s-23-11` at 75 percent; the overlay the kit draws (`work/build/app-kit/lib.mjs`, `overlay()`) | The graphics-safe line's stroke touches the foot of L8's O at the plate's scale | Draw the overlay's stroke inside its box | The stroke lives in a kit file, which Apply 1 does not change (DR-470) | Open, for Apply 2 |
| A1-EC-2 | FE13-17 (register CD14d-S4) | `s-23-10`; the story frame the kit draws (A36, view `story`) and the hook that places it (`work/build/app-kit/tools/app_plates.py`) | A 1 px Newsprint seam under the story's Charcoal band at twice size. The frame's height at the plate's scale is a fraction of a pixel (1,281.188 px at 1440 px), and the band ends on that edge | Snap the frame's foot to a whole pixel in the hook, or give the frame the band's color behind its last row | The band and the frame live in kit files. On the plate's side I found no sound fix: the frame's top edge is a fraction too, so a width that gives a whole height does not help. At 1x on my build the foot's rows are Charcoal down to the border, so I did not see the seam; I took no capture at 2x | Open, for Apply 2 |
| A1-EC-3 | FE13-17 (register CD14d-S2) | `s-23-22`, `s-23-24`; the legend lines the kit writes into plates A33 and A37 from chapter 23's page words | The page still prints two legend lines that differ only in a width | None here: the editor's one line is in `phase4_ch23_build.py` | The line reaches the page when the kit draws A33 and A37 again, in the close's run orders | Open until the close |
| A1-EC-4 | FE10-03 | Chapter 19's results plate | The token tests last ran on November 12, 2026 on tokens 6.0.0-gate3.2, and the sprite and font comparisons are not among the December 9 files | Run `work/build/tests/tokens/run_token_tests.py` on 6.0.0-gate3.3 before the plate prints from the final build | The token tests' results file has no writer in this chat | Made at 02:58 UTC: the main session gave me the file for one run, and all six steps pass on 6.0.0-gate3.3. The sprite and font comparisons still did not run and stay under Not tested on the plate |

## Tested

- FE6-25: `stage_c_ch26_build.py --check` after the rerun, 33 of 33 files current; `token_table_build.py --check`, the table matches `tokens.json` 6.0.0-gate3.3, 545 tokens.
- Chapter 11's generator before my first edit: a dry run into scratch (`a1/EC/tools/ch11_dry.py`) wrote 48 files byte for byte equal to the project's, so the chapter was current. After the FE13-19 edit the dry run differed in `s-11-marks-drawn.html` alone.
- The kit's marks tool after the FE13-19 edit: the same SHA-256 as before on the 162 requests.
- Chapter 19's generator: `--check` current before the FE10-17 edit; after the run, `git status` showed `s-19-criteria.html` alone among its outputs.
- The selection guide's generator: `--check` current before the edit; its own checks (127 form links, 17 skip links, 16 example lines, each under its question) passed on the new fragment.
- veraPDF 1.30.4 on seven PDFs, as tabled above.

- My scratch build of 02:19 UTC (`a1/EC/guide.html`, 15,415,460 bytes, with every owner's work to that minute): 110 warnings, each "the kit's plate is older than an input" (D5-35), and no other.
- In Chromium at 1440 and 390 px on that build (`a1/EC/c26a-1440.json`, `both-390.json`, pictures in `a1/EC/shots/`):
  - FE10-17: the field 44 px tall, its box 46 px, each choice 44 px.
  - FE13-02: 16 example lines, each 8 px under its question, 14 px in the tier words' ink, one line at 1440 px and two at 390 px; the plate's Tab stops stay at 150 and it does not scroll sideways.
  - FE13-19: at 1440 px all 22 names on one line, the plate broken out, no sideways scroll; at 390 px stacked, 21 names whole and one broken once (the 321 px name in a 294 px column), no sideways scroll. The variants I measured before choosing are in `a1/EC/marks-variants-1440.json` and its three siblings (1024, 390, 360 px).
  - FE6-29: the line under the field, the status line level with the field at 1440 px and under the line at 390 px; ten searches ranked; restore after an empty search.
  - FE6-28, FE4-17, FE6-25: as the hand-over line says.

- My scratch build of 02:38 UTC, 124 warnings, every one "the kit's plate is older than an input": the shell's style (15 plates), chapter 11's generator (13), chapters 13 and 15's generators (10 each), chapter 24's chapter file (A44), and the words of chapter 23's generator (A31, A32, A33, A37), which is the editor's legend line and waits for the close's run orders.
- The fold, in Chromium at 1440 and 390 px (`a1/EC/fold-1440.json`, `fold-390.json`): eight plates. Closed, each frame takes its window's ratio (1440/900, 1024/768, 390/844, 360/844), `overflow: clip` and no foot line; at 1440 px chapter 20's rows stand 452, 542, 511 and 452 px tall, as Spec 6 gives them, and the three plates stand 2,553 px where they stood 9,857, 9,801 and 17,980. A press on the summary opens it: the frames run full length with their foot lines, the row words "first screen" go, the control does not move and keeps focus, and the body's line shows. A second press closes it to the same height. Each frame keeps `role="img"` and its alt in both states. The summary is 44 px tall and its chevron 24 px.
- The skip links: eight, each landing on a failure plate the page holds (`s-20-6`, `-7`, `-8`, `s-21-4`, `-8`, `-10`, `-12`, `-14`).
- Rule 21.2's caption prints the question. Rule 24.1's six markers sit at 7, 51, 427 (top), 171, 513 and 828 px of the drawing's 1,656, at both widths, and the key sets in three columns at 1440 px and one at 390 px.
- Chapters 20, 21 and 24 before my edits: a dry run of each generator into scratch (`a1/EC/tools/gen_dry.py`) wrote files byte for byte equal to the project's. After each edit the dry run differed only in the files the hand-over lines name.

- An accident, reported: at 02:45 UTC I ran `phase3_ch13_build.py --help`, which the generator does not read as a flag, so it ran whole, outside the lock, before any edit of mine. It wrote the bytes that were already there (`git status` showed no chapter 13 file changed).
- Chapters 11 and 19 on my scratch build at 1440 px (`a1/EC/c11c19-1440.json`): the six tracker plates are `role="group"` stages, each named by its plate and described by the editor's sentence; 17 hidden lists in all, each named "Steps of" and its record, each standing after its record's name and before its status sentence; every mark the size test reads measures 24 or 26 px; the key's shapes are in words. Chapter 19: the filter holds All, Met and Not used today; 50 criteria read met and 5 not used; each of the four criteria's rule links lands on a rule the page holds; the opener draws two tiles; Rule 19.1's words, caption and rows read as the editor settled them; the matrix holds 20 checks and Rule 19.7 says 20; five scripts with 7, 6, 6, 6 and 3 steps; the results plate holds 15 and 15 lines and no "gate3.2"; the field is 44 px tall in a 44 px box, at rest and while typing.
- The per-figure bytes of my scratch build against version 21's, before and after the style block fix (above).
- `stage_b_ch12_systems_build.py`, dry-run into scratch before the edit: every file it writes equal to the project's.

- The token tests, run once under the lock on December 10, 2026: six steps, all pass, on tokens 6.0.0-gate3.3. After the run `git status` showed the results file alone changed under `work/build/tests/`.
- After the last reruns of chapters 19, 20 and 21: chapter 19's `--check` current; `--page-words all` of chapters 20 and 21 print the same bytes as before my first edit (SHA-256 `2ab4d79f…0f28` and `c334a69f…c6c4`).
- The editor's entry 32: a dry run of chapter 11 into scratch differed in `s-11-16-correct.html` and `s-11-16-failure.html` alone, by four bytes each; the kit's marks tool printed the same SHA-256 after the run.

## Not tested

- Chapters 11 and 19 at 390, 1024 and 360 px after B14 and FE13-07; the six tracker plates with a screen reader; axe on any of my changed plates (the guide check is the main session's to run).
- The fold by keyboard and in a screen reader's tree, in forced colors, at 200 percent text, at 1024 and 360 px, and in print. AL checks these when resumed (R12).
- FE13-19 at 1024 and 360 px on the built plate (measured there only as injected variants, before the final form was written).
- The token table's ranking with a screen reader, and Copy after a ranked search (B37 changes Copy next).
- 1024 and 360 px for chapter 26's changes.
- No page build and no browser has seen the reruns after 02:57 UTC (the token tests' line, the Documents command, "first screens", Rule 11.16's start line). Each is a change of words inside a plate that was probed before it.
