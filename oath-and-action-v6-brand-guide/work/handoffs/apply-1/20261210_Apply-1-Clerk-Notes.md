# Apply 1: the clerk's notes

Oath & Action Brand Guide, Edition 06. December 10, 2026. The clerk writes the three ledgers at the close of Apply 1 from the owners' notes and the main session's calls, and adds no judgment of its own.

## Status

- Started at 05:43 UTC. Read `CLAUDE.md`, the brief, the decision log from "## Apply 1, December 10, 2026" to its end (the last number is D5-37), the change ledger's last five rows (the last is C-303) and the head of the register's fresh-eyes section.
- **Job 1 (the decision log): first write done, 05:47 UTC.** The log's last number before the write was D5-37. Appended at the end of the file, 264 lines and no line removed: "### Main session (continued)" with D5-38 to D5-66 (the 29 lines `main_calls.md` held at 05:46 UTC; three have no " | " and take "The record" as their reason), then "### Owners" with one table for each owner:
  - the editor, D5-67 to D5-116 (50 rows);
  - Engineer S, D5-117 to D5-147 (31 rows);
  - Engineer C, D5-148 to D5-177 (30 rows);
  - the design director, D5-178 to D5-210 (33 rows);
  - the accessibility lead, D5-211 to D5-232 (22 rows);
  - the research lead, D5-233 to D5-241 (9 rows);
  - the data visualization lead, D5-242 to D5-251 (10 rows);
  - the creative director, D5-252 to D5-254 (3 rows).
- Job 1, forms. Seven owners wrote every line as "- D5-xxx | decision | reason" under "Routine calls", and no other section of their notes holds such a line (Engineer S's "The fix turn" is two tables of measures, and its fix-turn calls stand under "Routine calls"). **The creative director wrote in another form:** its review has no "Routine calls" section and no line of that form. Its calls are the three rulings of its section 1, each a bold heading with one to three paragraphs under it. I logged them as they are: the heading's words as the decision and the paragraphs, word for word and joined by a space, as the reason. The line above that table says so. The main session's row D5-57 also names the three rulings in its own words. The blank lines that part an owner's turns inside "Routine calls" are not kept, since a table's rows stand together.
- **Job 2 (the register), the new section: written, 05:50 UTC.** "## Apply 1: the first apply chat and its board (December 10, 2026)" stands at the very end of the register: two lines, then one table of 62 rows in the register's seven columns, each owner's rows under a bold line with its role. The rows by owner, counted from the notes: the editor 20 (A1-ED-1 to A1-ED-19 and A1-ED-21), Engineer S 12 (A1-ES-01 to A1-ES-12), Engineer C 6, the design director 2, the accessibility lead 8, the research lead 7, the data visualization lead 6, and one for the creative director. That is 61 from the notes against 57 in `board-data.json`; the four more are Engineer S's A1-ES-09 to A1-ES-12, written in its fix turn after the board's data was parsed. The register as it stood is the head of the register now, byte for byte (79 lines added, none removed).
- Job 2, forms and choices. The data visualization lead wrote its rows as numbered lines with " | " between cells and no table; I set the same cells in the table and dropped the ordinals. The editor's line under its table, "Struck at 04:33 UTC: row A1-ED-20", is no row and is not in the register. The creative director's review has no "Not made" list. I added its Should S11 as row CD-A1-S11, a code I formed in the register's own pattern for that director's rows (CD16-S2, CD15d-S1), with the review's words in the cells. I added no other row from the review: every other Must and Should names an owner and a measure for this chat, S4 (Rule 18.15's clause) is already rows A1-ED-21 and AL1-5, and the lines in its section 3 that say what a 5 needs are score notes, which I did not turn into rows.
- Job 2, rows whose status another owner's notes have overtaken. I kept each owner's words. By Engineer C's status lines, A1-ED-13 (built 02:57 UTC), A1-ED-14 (built 03:14 UTC) and AL1-6 (built 04:53 UTC) are made, and by Engineer S's contract C5 part of AL1-7 is made, with the rest in A1-ES-10. The editor's and the accessibility lead's rows still say open.
- **Job 2, the fresh-eyes section's statuses: stopped at 05:52 UTC, the section left as it is.** What I found in `fe_register_rows.py`:
  1. It holds no statuses map by row. A finding's status comes from `STATUS`, keyed by outcome class (all 47 package A rows share `STATUS['A']`, and FE13-02 and FE13-04 share `STATUS['G']`), or from `HOLD`, keyed by bundle. A decision's status comes from `answered()`, which builds "Approved December 10; open, <chat>" from `APPLY`. No row can take its own status through these maps without moving every row of its class, so the brief's stop applies.
  2. The script as it stands writes the section as it stands, byte for byte (run in a scratch mirror of the three files it reads and writes).
  3. **A rerun cuts everything after the fresh-eyes heading.** The script finds its heading, drops the register from there to the end of the file, and writes its section. Run in the mirror on today's register, it deleted the new Apply 1 section and left the register as it stood before I wrote. Any later run of this script must be followed by writing the Apply 1 section again (`a1/clerk/job2_section.py` in scratch does that from the notes).
  4. The section's first paragraph says "Nothing below has been made yet". It is text in the script and no status cell.
  5. Ready in scratch and not applied: `a1/clerk/proposal/apply1_statuses.py`, a map of 59 rows (47 package A rows, FE13-02, FE13-04 and ten decisions), and `a1/clerk/proposal/fe_register_rows_proposed.py`, the script with that map and two lookup lines. In the mirror, on the register as it stood, it changes 59 lines, the status cell alone in each, and none above the fresh-eyes heading. I sent the main session a message at 05:52 UTC and wait for its word.
- Job 3 (the change ledger): not started.
- Job 4 (the text diff): waits on the main session's message with the final build's path.

## Tested

- Nothing yet.

## Not tested

- Nothing yet.
