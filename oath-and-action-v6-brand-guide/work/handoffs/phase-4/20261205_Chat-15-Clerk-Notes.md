# Chat 15: the clerk's notes

Written December 5, 2026 by the clerk for chat 15, from 03:03 to 03:22 UTC. The clerk writes ledgers only. No generator, renderer, spec, plate, export or guide file changed, and nothing was committed, pushed or checked out. Scratch: `/tmp/claude-0/s/581598346887/scratchpad/c15/clerk/`.

## Where I am

Done, 03:22 UTC. All four jobs are written; the main session's snapshot 389368d9 already carries the decision log's part.

## What I wrote

1. **The decision log** (`work/ledger/20261020_Decision-Log.md`), under "## Chat 15, December 5, 2026 (Phase 4)", after D4-1091. Each owner's routine calls were numbered by `python3 -I work/build/scripts/phase-4/log_routine_calls.py <notes> "<heading>" "Routine calls"`, one subsection an owner, each opened by a line that names its notes file and, where a later turn changed a call, says which:

   | Subsection | Notes file | Section | Calls |
   |---|---|---|---|
   | Design director, chat 15 | `20261205_Chat-15-Design-Director-Notes.md` | Routine calls | D4-1092 to D4-1104 (13) |
   | Editor, chat 15 | `20261205_Chat-15-Editor-Notes.md` | Routine calls | D4-1105 to D4-1119 (15) |
   | Engineer R, chat 15 | `20261205_Chat-15-Engineer-R-Notes.md` | Routine calls | D4-1120 to D4-1125 (6) |
   | Engineer P, chat 15 | `20261205_Chat-15-Engineer-P-Notes.md` | Routine calls | D4-1126 to D4-1130 (5) |
   | Data lead, chat 15 | `20261205_Chat-15-Dataviz-Lead-Notes.md` | Routine calls | D4-1131 to D4-1136 (6) |

   The creative director's notes hold no `- D4-xxx` line, so the log has no creative director subsection. No notes file holds a call outside its "## Routine calls" section (counted by script, section by section). Engineer R's "Final kit run: done" line appeared at 03:19 UTC, found by a 30-second wait loop that started at 03:10; I then logged all five owners in the heading order, so the numbers run in that order and Engineer R's calls were logged only after its line. **The last D4 number used is D4-1136.**
2. **The change ledger** (`work/ledger/20261020_Change-Ledger.md`): C-250 to C-260, one row an area, each in the form `| C-xxx | 2026-12-05 | Area | Change | Reason |`. The files are named from `git log --stat 9ac217f4^..HEAD -- .` and `git diff --name-status 9ac217f4^ HEAD -- .`, read at HEAD 221a9bed: 217 paths, 170 added, 45 modified, 2 deleted. The commit after it, 389368d9, adds only this clerk's decision log subsections. The rows: C-250 the shell's Q14d-7 fix; C-251 the GRACoL profile; C-252 V5's report pages; C-253 the allocations; C-254 the specs; C-255 the words modules; C-256 chapter 24; C-257 chapter 25 with CR-11; C-258 the chart kit; C-259 the final kit run; C-260 the ledgers, brief and notes. The brief's list of areas has no final kit run; I gave it its own row, since its 24 plates for chapters 16 and 20 to 23, `atlas-test.json`, four specimen manifests and eleven print exports belong to no chapter row.
3. **The register** (`work/ledger/20261116_Deferred-Fixes-Register.md`): the section "## Chat 15: chapters 24 and 25 built (December 5, 2026)" after chat 14d's, with 39 rows, then "### Outcomes of earlier rows" with 26 rows.
4. These notes.

## Ranges

- D4 numbers: D4-1092 to D4-1136 (45 calls).
- C numbers: C-250 to C-260.
- Register rows, chat 15's section: DD15-1 to DD15-8, ED15-1 to ED15-4, ER15-1 to ER15-6, EP15-1 to EP15-6, 15-DV-1 to 15-DV-7 (31 from the notes' "Not fixed"); 15-CD-1 to 15-CD-3 (the second look); 15-MS-1, 15-MS-2, "SO-20, SO-21", Q15-6 and QC14d-1 (carried), the main session's. Outcomes: QC14d-3, QC14d-4, CR-11, and the 23 chat 15a rows (15a-MS-1 to 15a-MS-4, 15a-RL-12, 15a-RL-13, 15a-ED-6, 15a-AL-1 to 15a-AL-7, 15a-DV-1 to 15a-DV-3, 15a-DD-1 to 15a-DD-4, 15a-DD-6, 15a-DD-7).
- Codes I made: 15-CD-n for the second look's open items and 15-MS-n for the main session's two uncoded rows (slide 2's foot, the poster's baseline), after chat 15a's 15a-MS-n and the data lead's 15-DV-n. No earlier register row uses either form.

## What I checked

- `grep -o "^| D4-[0-9]*" work/ledger/20261020_Decision-Log.md | sort | uniq -d` printed nothing, after the logging and again after the other two ledgers were written.
- The logging script's output was tried first on a scratch copy of the log (13 calls, D4-1092 to D4-1104), then run for real.
- Register rows against the notes: the five notes files with a "Not fixed" section hold 31 rows (the design director 8, the editor 4, Engineer R 6, Engineer P 6, the data lead 7; the creative director's notes have no such section). All 31 codes are in the register's chat 15 table; the other 8 rows are the second look's 3 and the main session's 5. Checked by script.
- Each row of the main table has 7 cells and each outcome row 3 (script). The three ledgers hold no em or en dash (script).
- Every one of the 217 changed paths is named in C-250 to C-260, literally or inside a named range (`s99.json` to `s110.json`, `s-24-1-correct` to `s-24-13-failure`, the twenty page proofs, `a45.json` to `a49.json`, and so on), but one (below). Checked by script on basenames, the ranges read by eye.
- Every notes file was read after its last change (the files' times: the latest, Engineer R's, 03:19:05 UTC).
- Three statuses rest on my own reading, and each row says so. Page 3's proof of 02:58 UTC still breaks the first finding's head before "free" (15-CD-1; viewed as a crop). No pixel of RGB 78, 83, 91 is on page 12's proof (15a-AL-6; counted by script over all twenty proofs, page 1 has 2). `phase4_ch24_build.py`'s `a44()` prints no `hyphenation` key (DD15-8), and `c-24-report-reader.js` holds no key handler (15a-AL-2). I also viewed page 9's proof: callout 6 is level with the Access bar, and callout 5's entry still ends "Page 18 lists what in this brief is invented." (15-CD-3).

## What I did not check

- No build, check, browser or generator was run, so no figure an owner reports was measured again; every status quotes its owner's notes, apart from the four readings above.
- Whether the owners' superseded calls (named in each subsection's opening line) are all of them: I named those the notes themselves show replaced.

## What I could not place, and what to know

- **Not placed in the change ledger:** `work/build/scripts/phase-4/chat_15_progress_build.py` (new, commit c051b4ea), the main session's progress page builder, still in progress. It belongs with the close's progress page, which the main session records.
- **Not in the register, for the main session to weigh:** Engineer R's request of 03:19 UTC to Engineer P. The print tools stamp build times (`print_fonts.py` writes each face's `head.modified`; Ghostscript's subset tags and the `.pptx`'s zip times also change), so every rebuild gives approved chapter 23's A43 PDF and A45 to A49's print files new bytes with the same text, fonts and pixels. It sits under "Requests", not "Not fixed", so it is outside the register's rows as briefed. C-259 records the eleven files it moved.
- **Calls that stand as written though later turns changed them**, named in the log's opening lines: D4-1100 and D4-1120 (callout 6 on 544.5, now level with the Access bar), D4-1113 (page 19's foot, now "Back pages"), D4-1119 (the data slide's two-line title, now one line), D4-1122 (`"craft": "warn"`, since removed), D4-1129 (settled by D4-1102) and D4-1136 (S100 in one column, now four lanes).
- **DD15-7** (page 13's March row on 462) has no closing note. S110 runs across the page, the case in which the design director said it would decline the call; the row stays open until someone records it.
- **15-MS-2** (the poster's baseline): Engineer P measured "Bring a question" on "Meeting Room"'s baseline, so the second look's reading and the measure disagree; chat 15b confirms.
