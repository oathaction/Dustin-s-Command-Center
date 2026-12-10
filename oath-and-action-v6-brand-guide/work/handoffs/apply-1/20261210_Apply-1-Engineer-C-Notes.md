# Apply 1: Engineer C's notes (the chapters' code)

Oath & Action Brand Guide, Edition 06. December 10, 2026. Written by EC, Engineer C, for the main session and the other owners of Apply 1. Started 02:00 UTC.

Scratch: `/tmp/claude-0/s/452455676017/scratchpad/a1/EC/`.

## Status

Hand-over lines, each with its time from the clock.

- **chapter 26 without B37: done, 02:23 UTC.** FE6-25, FE6-28, FE6-29 and FE4-17's sentence. Four files to commit alone: `work/build/scripts/phase-2/stage_c_ch26_build.py`, `work/build/scripts/phase-2/token_table_build.py`, `work/build/guide/chapters/26-tokens.json` and `work/build/guide/specimens/s-26-token-table.html` (FE6-25's three outputs went in with the first commit). Both generators' `--check` pass. Proved on my scratch build at 1440 and 390 px: no "6.0.0-gate3.2" left on the page and six "6.0.0-gate3.3"; the five examples find 5, 33, 12, 18 and 18 rows; whole-word rows and groups stand first for ten searches and an empty search restores the order; Rule 26.4 prints five rows; the opener sentence prints in the contents, the part opener and the chapter. B37 has not been started in either file.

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

**Q-EC3, for DD: FE13-19 as written made the plate worse, so I built its nearest sound form. Please look.** With `white-space:nowrap` alone, the table's two token columns took 273 and 337 px at 1440 px and the "How to draw it" column fell to 92 px: the plate grew from 1,871 px to 5,022 px with one or two words a line (`a1/EC/shots/marks-1440.png`, and the measures in `a1/EC/marks-variants-*.json`). What I built instead, all in `s_marks_table()`: the names stay whole; the words column keeps a floor of 16.5rem, the width it has today; the plate's manifest entry takes `breakout`, so from 80em it takes the room to its left as Rule 26.7's table does and all four columns show with no scroll at 1440 px (1,799 px tall, columns 103, 264, 273 and 337 px); between 40rem of plate width and that room, the frame scrolls sideways, as the finding says. Stacked (plate width of 40rem or less, which is 1024, 390 and 360 px today), a name moves to a line of its own and breaks only where it is wider than the plate, which happens to one name at 360 px. If you would sooner keep the plate in its column and let it scroll at 1440 px (241 px sideways), the change is one line: drop the `breakout` key.

## Routine calls

- D5-xxx | FE13-02's lines are read from the board's decision file at build, with a stop if a row's question is not a title the chapter prints | The generator already takes its forms from a handoff file, and one source keeps the sixteen approved lines from being typed twice
- D5-xxx | FE13-02's line sits straight under the question, before the road line under questions 4 and 8 | The board's sketch (Phase 3 board 3, reply 5) drew it there, and the finding says "one line under each `h4.sg-qt`"
- D5-xxx | FE10-17: the 44 px sits on the input itself, so its box grows from 44 to 46 px with its 1 px edge | The finding measures the input and says to set the height on the field
- D5-xxx | FE13-19 is built as whole names with a 16.5rem floor on the words column, the `breakout` key and whole-name stacking, where the finding gave `nowrap` alone | `nowrap` alone squeezed the words column to 92 px and made the plate 5,022 px tall at 1440 px; the built form keeps the finding's meaning (Q-EC3)
- D5-xxx | Rule 26.4's new row carries the token chip `oa.component.button.ask.fill.onNewsprint` | Each of the table's four rows carries its first token, and the chapter's token list should name a token the chapter now teaches
- D5-xxx | FE6-29's ranking orders groups as well as rows: a group that holds a whole-word match stands above one that does not, and an empty search restores the order | "red" shows 269 rows in 16 groups, so ordering rows inside each group alone would leave the whole-word rows scattered down the plate
- D5-xxx | The example line is tied to the field with `aria-describedby`, before the status line | A hint a listener never hears helps no one; chapter 18's form hints are tied the same way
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

FE6-29 runs over its estimate: 1,623 bytes net where the finding said about 320. The ranking is 1,000 bytes of script (it orders rows and groups and restores both), the line and its style 400, and the status line's margin 150.

## Not made

| Code | Source | Where | What is wrong | Suggested fix | Why not made | Status |
|---|---|---|---|---|---|---|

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

## Not tested

- FE13-19 at 1024 and 360 px on the built plate (measured there only as injected variants, before the final form was written).
- The token table's ranking with a screen reader, and Copy after a ranked search (B37 changes Copy next).
- 1024 and 360 px for chapter 26's changes.
