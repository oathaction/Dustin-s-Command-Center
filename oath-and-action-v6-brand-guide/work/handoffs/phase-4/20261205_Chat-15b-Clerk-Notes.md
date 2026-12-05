# Chat 15b: the clerk's notes

Written December 5, 2026 by the clerk for chat 15b, from 05:53 to 06:08 UTC. The clerk writes ledgers only: the decision log, the change ledger, the deferred fixes register and these notes. No generator, renderer, spec, plate, export or guide file changed, and nothing was committed, pushed, stashed or checked out. Scratch: `/tmp/claude-0/s/674283239149/scratchpad/c15b/clerk/`.

## Where I am

Done, 06:08 UTC. All four jobs are written, read at HEAD 6084f114 (the creative director's second look).

- 05:57 UTC: the decision log written, D4-1201 to D4-1237.
- 06:03 UTC: the change ledger written, C-262 to C-273, with the main session's message on the second look (all 32 items pass, four Shoulds open, its loose-text scan stopped on a script error) in C-262.
- 06:07 UTC: the register's chat 15b section written.

## What I wrote

1. **The decision log** (`work/ledger/20261020_Decision-Log.md`), under "## Chat 15b, December 5, 2026 (Phase 4)", after the main session's D4-1200. A script in my scratch (`calls.py`, `append_log.py`) sliced each file's section by its heading, as `log_routine_calls.py` does, left out the repeats below, and wrote one subsection a writer, each opened by a line that names its notes file, its repeats and the calls later turns changed:

   | Subsection | File | Section | Calls |
   |---|---|---|---|
   | Creative director, chat 15b | `20261205_Chat-15b-CD-Review.md` (the same two lines in `-CD-Scores.json`, `decisions`) | Decisions | D4-1201, D4-1202 (2) |
   | Design director, chat 15b | `20261205_Chat-15b-Design-Director-Notes.md` | Routine calls | D4-1203, D4-1204 (2) |
   | Editor, chat 15b | `20261205_Chat-15b-Editor-Notes.md` | Routine calls | D4-1205 to D4-1217 (13) |
   | Engineer R, chat 15b | `20261205_Chat-15b-Engineer-R-Notes.md` | Routine calls | D4-1218 to D4-1223 (6 of 7) |
   | Engineer P, chat 15b | `20261205_Chat-15b-Engineer-P-Notes.md` | Routine calls | D4-1224 to D4-1237 (14 of 16) |

   The five readers' reports hold no `- D4-xxx` line and no "Routine calls" or "Decisions" section. The review and fix briefs hold the line only as the instruction's example. **Repeats left out**, each named in its subsection's opening line: Engineer R's first call (the PR-1 check passes the seventeen approved type pairs) is D4-1192's; Engineer P's root class `pp-piece` is D4-1190's; Engineer P's U+2192 in the print faces with the WOFF2 files left alone is D4-1194's. **Calls that stand as written though later turns changed them**, named in the opening lines: D4-1204 (chapter 25's generator does print `hyphenation` since 04:21 UTC), D4-1225 (the `.pptx`'s last editor is "Oath & Action" since PR-2), D4-1228 ("Bring a question" became one line under RS-3), D4-1235 (the numeral key's two rules left `kit.css` for the report's own style), D4-1236 (a space glyph joined the /ActualText route at 05:10 UTC). D4-1202 confirms chat 15's D4-1165. Two calls I kept though the main session's rows touch them: D4-1227 (A43's PDF moves once, with its byte counts; D4-1195 and D4-1196 record the move as expected, and the fix brief's 4.3.1 asked for it) and D4-1228 (applies D4-1186 and adds two build faults of its own).
2. **The change ledger** (`work/ledger/20261020_Change-Ledger.md`): C-262 to C-273, one row an area in the form `| C-xxx | 2026-12-05 | Area | Change | Reason |`. Files named from `git diff --name-status 2a2ee033 HEAD` (182 paths: 28 added, 154 modified) and commits from `git log --format=%h 2a2ee033..HEAD -- <path>`, read at HEAD 6084f114. The rows: C-262 the review, its reports, the rescore and the second look (DR-191, the scan's script error); C-263 the fix brief; C-264 the guide check and the strict build (QC14d-1, the stand-in check, the heading plates, the end-tag check); C-265 chapter 24; C-266 chapter 25; C-267 the chart kit (`kit.css` back to its approved bytes); C-268 the print tools; C-269 the producer route and the README; C-270 the close's kit runs and the exports; C-271 Rule 01.9 (DR-415); C-272 the setup script on Round 2 (outside the repository, no file); C-273 the ledgers and notes, which the brief's list did not name and chat 15's C-260 had.
3. **The register** (`work/ledger/20261116_Deferred-Fixes-Register.md`): "## Chat 15b: the review of chapters 24 and 25 and its fix pass (December 5, 2026)" after chat 15's section, with 29 rows, then "### Outcomes of earlier rows" with 27 rows.
4. These notes.

## Ranges

- D4 numbers: D4-1201 to D4-1237 (37 calls).
- C numbers: C-262 to C-273 (12 rows).
- Register, the main table (29): open or held: Q15b-8, ST-6, 15b-EV-1, BR-S1 (the page), PR-3 (print and slide half), PR-7 (the table), AX-12 (the poster's labels), CR-S14 (slide 3's evidence line), CD-S11 (the strip) with ER15b-2, CD-S14, CD-S15, CD-S16, 15b-MS-1 (`alt_misses()`), 15b-MS-2 (the shell under 200 percent text), 15b-MS-3 (DD15a-4.1's record of A45's moves), ER15b-4 (the atlas `.ln` overlap), 15b-CR-1 (the poster's photograph), DD15b-1, ED15b-1, ED15b-2; closed: DD15b-2 to DD15b-6, ER15b-1, ER15b-3, ER15b-5, "CR-S12, PR-8".
- Register, the outcomes (27): 15-CD-1 to 15-CD-3, 15-MS-1, 15-MS-2, "SO-20, SO-21", DD15-2, DD15-6, DD15-7, DD15-8, ED15-3, "ER15-4, ER15-5", EP15-4, EP15-6, 15-DV-4, 15-DV-6, Q15-6, QC14d-1, D4-1170 (the build stamps), 15a-AL-6, 15a-AL-7, 15a-DD-1, "15a-DD-2, 15a-DD-3", 15a-DD-4, 15a-DV-2, 15a-ED-6, 15a-RL-13. The five press-proof rows of DR-412 are DD15-6, EP15-6, 15-DV-4, 15a-DD-2 and 15a-DD-3.
- Codes I made: 15b-MS-n for the main session's uncoded routings (D4-1187, D4-1198), 15b-EV-1 and 15b-CR-1 for the evidence and craft readers' uncoded items. No earlier register row uses the "15b-" form (searched). The four second-look Shoulds carry their owners: CD-S11's strip Engineer R with the design director and the main session; CD-S14 Engineer R or the editor; CD-S15 Engineer P; CD-S16 the editor.

## What I checked

- `grep -o "^| D4-[0-9]*" work/ledger/20261020_Decision-Log.md | sort | uniq -d` and the same for `C-` in the change ledger printed nothing, after every write.
- Every main register row has 7 cells and every outcome row 3; every change ledger row 5 (script). The lines I added to the three ledgers hold no em or en dash (script over `git diff -U0`). `git diff --numstat` shows only added lines in the three ledgers.
- Each extracted call splits into a decision and a reason with no stray pipe (script).
- Five statuses rest on my own reading, and each row says so:
  - `eac-primary-types-by-state.meta.json` still opens "Two states changed type by law after the file" (15b-EV-1).
  - `phase4_ch25_build.py`'s `_pf_fields` still prints the largest single ink, and `20261205_Preflight-Summary.json` last changed at ff47a5f4 (04:36 UTC), its A44 row at 280.8 on page 2 (PR-7, the table).
  - `report-page.mjs`'s `TEMPLATES['system-map']` still sets page 10's evidence line on U 4 (DD15b-1).
  - `print-piece.mjs`'s `SIGN` still sets `slabel` at 30 pt (AX-12).
  - `20261201_Chapter-24-25-Specs.md` last changed at c7caec93 (04:31 UTC), before Engineer P's A45 moves (15b-MS-3); and no check for a face outside the font manifest is in `press_pdf.py`, `pdf_tags.py`, `print-parts.mjs` or `report-page.mjs` (searched; BR-S1, the page).
- The README's "A research brief" section read whole: it names no `words_generator` (PR-3's remaining guess).
- Every notes file and report read after its last change; the rescore's "Second look" read after the main session's message.

## What I did not check

- No build, check, browser or generator was run, so no figure an owner or reader reports was measured again; every status quotes its source, apart from the readings above.
- Whether the close's A44 build (05:12 UTC) printed the booklet's 73.9 again: ED15b-1 quotes only Engineer R's build of record of 04:54 UTC.
- The four-width guide check: the main session's scratch notes say the run on d1c9c7c7's page was stopped uncounted at 05:50 UTC and runs again on the final page from 05:53; no result was in the log at my close, so DD15-2 stays open until the main session records it.

## What to know

- **The Question 3 wording.** D4-1197 logs "every state candidate"; the editor's second pass (05:44 UTC) put block 01 back to DR-414's "every candidate", and A45 rebuilt with it. That change is in the editor's "Where I am", not in a `- D4-xxx` line, so the log holds no row for it; the decision log's editor subsection says so in its opening line, and the register carries it as Q15b-8. The main session may want its own row.
- **CD-S15 runs against D4-1229.** The creative director asks the explainer's back sources in two columns again, where Engineer P set them at full measure for ST-2, CR-S6 and CD-M4. The register row says so.
- **Not placed in the change ledger:** nothing. Every one of the 182 changed paths sits in one of C-262 to C-273, by name or in a named range (`s-24-1-failure` to `s-24-13-failure`, `a11.json` to `a21.json`, the page proofs). Checked by script on basenames, with the ranges and the short forms (`-Back-Proof-1632x2112.png`, `-Editor-Notes.md`) read by pattern.
- **For the main session's own rows after D4-1237:** the second pass, the final page of record (commit 50291154's clean worktree, 15,388,251 bytes), the stopped four-width check and the second look are in its scratch (`c15b/main-calls.md`), not in the log. C-262 and C-264 quote the second look's basis and Engineer P's 05:49 UTC strict build for the figures.
