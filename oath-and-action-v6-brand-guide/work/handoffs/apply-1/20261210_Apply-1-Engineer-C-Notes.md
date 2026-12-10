# Apply 1: Engineer C's notes (the chapters' code)

Oath & Action Brand Guide, Edition 06. December 10, 2026. Written by EC, Engineer C, for the main session and the other owners of Apply 1. Started 02:00 UTC.

Scratch: `/tmp/claude-0/s/452455676017/scratchpad/a1/EC/`.

## Status

Hand-over lines, each with its time from the clock.

(none yet; chapter 26 without B37 waits for the editor's words for FE6-28, FE6-29 and FE4-17)

## Progress log

- 02:00 UTC. Read `CLAUDE.md`, the brief whole, the role file, DR-465 to DR-473, D5-34 to D5-37, and the 18 findings whole.
- FE6-25, the rerun: `stage_c_ch26_build.py` run as it stands. Three files moved (`26-tokens.json`, `manifest-tokens.json`, `s-26-8-correct.html`). The chapter now prints 6.0.0-gate3.3 in Rule 26.7's caption, Rule 26.8's sentence and Rule 26.8's caption, and the change note plate prints the note for 6.0.0-gate3.3 (the phone tile gap, November 13, 2026) from `tokens.json`. `--check` after: 33 of 33 files current. The main session committed this with its first commit.
- FE13-19: `white-space:nowrap` on `td code` in `s_marks_table()` of `apply_systems_ch11.py`. One file moved, `s-11-marks-drawn.html`.
- FE10-17: `min-height:44px` on `.c19-si` in `stage_c_ch19_build.py`. One file moved, `s-19-criteria.html`.
- FE13-02: `selection_guide_build.py` now reads the sixteen lines from `work/handoffs/phase-3/20261120_Board-3-Decisions.json` (item `CE-S22-examples`, field `rows`) and prints one under each question as `<p class="sg-eg">`, in the tier words' type, 8 px under the question line, before the road line and the skip link, as the board's sketch drew it. No link and no new stop. The generator's own checks hold the count at 16, each line straight under its question, and each row's question equal to the chapter's printed title.
- FE10-03, the veraPDF run (facts for the editor and the accessibility lead, below).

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

## Routine calls

- D5-xxx | FE13-02's lines are read from the board's decision file at build, with a stop if a row's question is not a title the chapter prints | The generator already takes its forms from a handoff file, and one source keeps the sixteen approved lines from being typed twice
- D5-xxx | FE13-02's line sits straight under the question, before the road line under questions 4 and 8 | The board's sketch (Phase 3 board 3, reply 5) drew it there, and the finding says "one line under each `h4.sg-qt`"
- D5-xxx | FE10-17: the 44 px sits on the input itself, so its box grows from 44 to 46 px with its 1 px edge | The finding measures the input and says to set the height on the field

## Measures

- FE6-25 rerun: -872 bytes in 2 changed file(s) of 3 named (EC)
- FE13-19: +19 bytes in 1 changed file(s) of 1 named (EC)
- FE10-17: +16 bytes in 1 changed file(s) of 1 named (EC)
- FE13-02: +1,431 bytes in 1 changed file(s) of 2 named (EC)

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

## Not tested

- Nothing in a browser yet. FE13-19's table, FE10-17's field and FE13-02's lines wait for a page build and a look at 1440, 1024, 390 and 360 px.
