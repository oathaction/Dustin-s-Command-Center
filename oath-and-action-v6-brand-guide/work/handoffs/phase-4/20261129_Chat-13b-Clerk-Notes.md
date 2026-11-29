# Chat 13b, the clerk's notes

**Numbers used.** Decision log: DR-346 and DR-347 (Dustin's answers); the owners' routine calls D4-538 to D4-700 (163 calls); the main session's calls D4-701 to D4-721 (21 calls). Change ledger: C-198 to C-214. The next free numbers are D4-722 and C-215.

Clerk, chat 13b, started November 29, 2026 at 00:09 UTC (the main session's agent list), first `date -u` reading 00:08:30 UTC; these notes written 00:21 UTC. Scratch: `/tmp/claude-0/-home-user-Dustin-s-Command-Center/8ef25629-e16e-52f8-8c11-3387b872b013/scratchpad/c13b/clerk/` (the two scripts below, the rows as written, and copies of the three ledgers taken before any edit).

## Done

- **Decision log** (`work/ledger/20261020_Decision-Log.md`, appended 00:13:47 UTC): a section "## Chat 13b, November 25 to 29, 2026 (Phase 4)".
  - "### Dustin's answers": DR-346 and DR-347, word for word from the main session's list, in the log's table form.
  - Fourteen owner subsections in the order the owners started (the main session's agent list): Engineer M D4-538 to D4-547; Engineer A D4-548 to D4-560; the first editor D4-561 to D4-565; the first research lead D4-566 to D4-573; the first accessibility lead D4-574 to D4-579; the first design director D4-580 to D4-603; Engineer S D4-604 to D4-616; research lead 2 D4-617 to D4-627; the data lead D4-628 to D4-634; Engineer A2 D4-635 to D4-639; design director 2 D4-640 to D4-662 (its turn 2 and its two later fixes, ED2-NF3 and AL13b-1); editor 2 D4-663 to D4-683; accessibility lead 2 D4-684 to D4-691; the board builder D4-692 to D4-700.
  - "### Main session": D4-701 to D4-721, in the file's order (main-calls.md as it stood at 00:05:54 UTC).
  - Engineer M's tagged calls print as "M1: ...", the form chat 12b's clerk used.
  - The logging script did not fit: it reads only a "## Routine calls" section and only the spelling "D4-xxx", and these notes also use "D4-x", tags such as "(M1)", and second owners' "### Routine calls" inside a "## November 28" part. So a short script of my own (`clerk/log_13b.py` in scratch) sliced each notes file at its "## November 28, ..." heading and numbered on from the log's highest D4 number.
  - No line was already logged, and no line repeats another (the script compares every call's text with the log and with the calls before it).
  - Afterwards: no repeated D4 or DR number in the log (`grep -o "^| D4-[0-9]*" ... | sort | uniq -d`, empty), the 184 new rows run D4-538 to D4-721 with no gap, and every row has three fields.
- **Change ledger** (`work/ledger/20261020_Change-Ledger.md`): C-198 to C-214, one row per area:
  - board 1's answers by item: C-198 item 1, C-199 item 2, C-200 item 4, C-201 item 5, C-202 item 6, C-203 item 7, C-204 item 8, C-205 item 12;
  - C-206 DR-347; C-207 the weight build steps (item 3); C-208 the platform specifications; C-209 the application kit's new renderers and applications; C-210 chapter 22; C-211 chapter 23's X, Threads and Instagram; C-212 chapter 19's map; C-213 ledgers and handoffs; C-214 the progress board.
  - Approvals: Dustin's DR number for each board 1 item and for DR-347; "Inside the approved phase (G3-07); DR-345" for the rest.
  - No repeated C number.
- **Register** (`work/ledger/20261116_Deferred-Fixes-Register.md`): "## Chat 13b: board 1's answers applied, chapter 22 and chapter 23's first three channels (November 25 to 29, 2026)", with 43 rows in its first table and 21 in its outcomes table.
  - Every "Not fixed" row any owner wrote, with its status at the close. Rows a later note closed say where; where research lead 2 wrote RL13b-1 to RL13b-4 again, the later words stand.
  - The main session's two register items: the working email's test send with the Substack capture (D4-706), and the named mark keyline token for 6.0.0 (D4-714).
  - One open request: item 4's 18 exports beside the published chapters page (Engineer A's Requests).
  - "### Outcomes of earlier rows": board 1's items 1 to 12 from the chat 13 section; the chat 12b rows CL12b-1, CD12b-S2, CD12b-S4, CD12b-R6, the opener's "Show every variable", W12b-1 and C11-1's label at 390 px; and "S04's words on a phone", since chapter 23 began.
- **Statuses I placed where no call named one:**
  - RL13b-1 and RL13b-2 (X's and Instagram's profiles, which need a screenshot from Dustin): for Phase 4 board 2.
  - RL13b-3 and RL13b-4 (Substack's drawn images and its own emails): for Phase 5, beside the Substack capture and the test send that D4-706 sends to Rule 19.9's device script.
  - The main session may move any of these.
- **Every code against the register, by script** (`clerk/codes_check.py`, run 00:20 UTC over the ten notes files and main-calls.md): 172 distinct hyphenated codes.
  - 112 are placed: named in the register, or inside a range the chat 13b section names (AL-25 to AL-52, DL13b-1 to DL13b-11, SO-1 to SO-7, DD-1 to DD-3, R-1 to R-8, ES-C1 to ES-C5).
  - 56 are no register codes: decision, gate and ledger numbers, two atlas reform IDs, SHA-256 and UTF-8.
  - Four could not be placed, and none is a fault code: AL-01, AL-13 and AL-18 are chat 11's accessibility rulings, which the accessibility lead cites (chat 11's AL-01 to AL-24 are rulings, not register rows), and B-5 is a Census Bureau table number in the research lead's source line for S20.
  - A second check: the first cell of every "Not fixed" row in the notes is a row in the new section. Engineer A's 'Opener's "Show every variable"' sits in the outcomes table as 'The opener's "Show every variable"'.
- No em or en dash in anything I wrote (checked by script before each append).

## Not done

- **The board builder** was still running when I read its notes (00:10 UTC; its notes last written 00:06 UTC). Its nine calls to then are D4-692 to D4-700. Its "Done", "Tested" and "Not tested" were still empty, and it had written no "Not fixed" row. Any call or row it adds later needs numbering from D4-722 and a register row by the main session. C-214 needs its final figures and its link. At 00:19 UTC its board HTML and most of its `img/` files were missing from the working tree mid-rebuild (`git diff --stat`); I touched none of them.
- **Main-session calls** added to main-calls.md after 00:05:54 UTC are not numbered. They start at D4-722.
- **Handoff V37** is the main session's; C-213 names it as to follow.
- **The guide check** and the closing strict build are the main session's. I ran no build, no generator and no browser.
- **Not reconciled, logged as written:** design director 2's D4-660 keeps chapters 22 and 23's wide frames at every width, and the main session's later D4-720 sends DR-332's treatment for those chapters to chat 14 (AL13b-4). The register follows D4-720.
- **Not checked:** the commit cited beside each closed row is the snapshot that holds the change, as `git log` shows it. I did not reread each commit's diff. The byte and pixel figures in the ledger rows are the owners' notes, as they report them. I measured one figure myself, the working email's file sizes (18,923 and 3,625 bytes, `wc -c`).

## Files

- Modified: `work/ledger/20261020_Decision-Log.md`, `work/ledger/20261020_Change-Ledger.md`, `work/ledger/20261116_Deferred-Fixes-Register.md`.
- Created: this file, `work/handoffs/phase-4/20261129_Chat-13b-Clerk-Notes.md`.
- Scratch only: `clerk/log_13b.py`, `clerk/codes_check.py`, `clerk/ledger_rows.md`, `clerk/register_section.md`, and the three ledgers' copies from before my edits.
