# Apply 3b: the clerk's notes

Oath & Action Brand Guide, Edition 06. December 30, 2026. The clerk (CK) writes the three ledgers at the close of Apply 3b from the owners' notes, the status note and git's own view, and judges no design. The one file changed under `work/build/` is the register script.

**Last numbers: D5-861, C-377.**

## Status

- 00:37 UTC: started. Copied the two ledgers, the register and `fe_register_rows.py` to scratch before any write.
- **When I read each owner's notes:** all ten at 00:37 UTC, the "Status" sections of the engineers, the editor, the accessibility lead and the design director again at 00:37 to 00:38. Engineer G's again at 00:41 (its M1 line had landed). Engineer G and the board's builder were still at work, so anything they wrote after 00:41 is not in the ledgers.
- 00:39: the decision log. 00:41: the register and its script. 00:41: the change ledger. 00:42: the last run of each, after Engineer G's line on M1.

## 1. The decision log

"### Owners" stands at the end of "## Apply 3b", after D5-759: 102 rows, D5-760 to D5-861, one table for each owner. An owner's call is in the owner's words, with the owner's name in front. The owners' notes keep their `D5-xxx`; this is the map. Each run of lines takes its numbers in order.

| Owner | Rows | Numbers | Lines in its notes file |
|---|---|---|---|
| Engineer M | 24 | D5-760 to D5-783 | 92 to 115 |
| Engineer S | 17 | D5-784 to D5-800 | 122 to 138 |
| Engineer K | 13 | D5-801 to D5-813 | 163 to 175 |
| Engineer G | 11 | D5-814 to D5-824 | "Routine calls", 179 to 189 at 00:42 UTC |
| Engineer P, step 1 | 8 | D5-825 to D5-832 | 173 to 180 |
| Engineer P, step 2 | 7 | D5-833 to D5-839 | 308 to 314 |
| The editor | 9 | D5-840 to D5-848 | 359 to 363, 365 to 368 |
| The accessibility lead | 3 | D5-849 to D5-851 | 216 to 218 |
| The design director | 5 | D5-852 to D5-856 | Rulings 5(a), 5(b), 8a, 8b, and 6 of stage 3 |
| The creative director | 5 | D5-857 to D5-861 | The verdict, M1, S2, and two lines of section 6 (C6 and B36) |

- The two directors wrote no "Routine calls". For the design director I took each ruling as the decision and its own sentences as the reason. The creative director's review has no section of rulings, so I chose the five calls it states as its own; that choice is mine.
- Engineer P's step 1 calls describe a prototype. The span's form (D5-825) and the date line (D5-831) were replaced in step 2, and a line above the table says step 2 governs.

## 2. The change ledger

Twenty-three rows, C-355 to C-377. The main session has eight: the opening and brief (C-355), the landing (C-356), the opener's mend with stage 2's proofs (C-364), L1 (C-366), the dense bar with Rules 03.6 and 10.1 (C-367), Spec 17b (C-368), stage 3's closing run (C-372) and the lockmark candidate (C-375), with the status note, the logs and the `apply3b_*` scripts named in the row that made them. The owners have the rest: the editor C-357 and C-369; the accessibility lead C-358, and C-373 with the design director; Engineer M C-359; Engineer S C-360; Engineer K C-361 to C-363, with DR-509 and DR-510 each in a row of its own; the design director C-365; Engineer P C-370; Engineer G C-371; the creative director C-374; the board C-376; the clerk C-377.

## 3. The register

- **"## Apply 3b" is the new last section, 47 rows:** Engineer M 7, Engineer S 5, Engineer K 4, Engineer G 2, Engineer P 4, the editor 2, the accessibility lead 3, the design director 5, the creative director 9 and the main session 6 (MS-A3b-1 to MS-A3b-6).
- The creative director's S1 to S9 stand as CD3b-S1 to CD3b-S9, since "S1" alone names nothing in a register this long. S1 to S5 are asks on the closing board, S6 to S9 open rows.
- EP3b-1 and EP3b-2 stand in both of Engineer P's tables; I took step 2's. The editor's table repeats A3-ED-3 and A3-ED-6, which I marked in the Apply 3 section and did not repeat.
- Eleven statuses in the new section are brought to the later record, each with its source; the section's opening names them.
- **Twenty-one status cells changed in earlier sections.** Ten through `APPLY3B`: FE-B26, FE-B29, FE-B30, FE-B35 and FE-C1 to FE-C6. Eleven by hand: A3-ED-3, A3-ED-6, A3-ED-10, A3-ED-12, A3-ED-13, A3-IDN-4, A3-IDN-5, A3-IDN-6, EI3-1 and AL3-1 in the Apply 3 section, and A1-ED-7 in the Apply 1 section. My task did not name FE-B29, AL3-1 or A1-ED-7: the first and last waited on masters that have landed, and AL3-1 is now an ask on the board.

## Could not reconcile, left as found

1. **DD3b-1 is closed in one place and open in another.** D5-759 calls it "closed as made at the placement". The status note of 00:38 UTC makes the change to the master ask Q1 on the closing board, with a candidate. The register's row says both.
2. **L7 on the guide's page.** The creative director's review says the plates place L7 for Track and Connect. Engineer M's EM3b-5 says no plate draws an L7 file, since both sheets build L7 from parts. Read together, the two forms are shown and the files are not. The FE-C3 status follows Engineer M.
3. **An r after an apostrophe.** The guide leaves that r as written (D5-819) and the kit wraps it (EP3b-3). Engineer G asked for one rule (its Request 2), and I found no answer. No line today holds the case. I also found no answer to its Request 1, on the hinge headlines under 48em.
4. **The samples in the closing run.** The main session's `close_run.sh` in scratch builds A01 and A02. The copy in the tree, `apply3_close_run.sh`, does not, so a later chat that runs it leaves both undrawn. MS-A3b-2 says so.
5. **The export counts of stage 3.** Engineer P counts 119 of 220 moved and the closing run 120 of 223. I give each in its own row and did not trace the difference.
6. **The design director's S1 and the main session's first answer.** The status note first kept Rule 06.4's row as it stood, then the creative director's M1 overruled that. Engineer G measured 0 touching pairs of 24 at 00:41 UTC and typed K4 and K5; chapter 06 was not yet built with them when I wrote.
7. **"The poster's fifth ink."** The board's builder was told of it as a departure and found no record of it. Nor did I, in the files I read.
8. **A time ahead of the clock.** The status note's last line reads 00:38, and the commit that holds it is stamped 00:36.

## For the main session

- FE-B26, C-371 and C-376 describe work in progress (M1's build, the board's last pictures). Your later rows should close them.
- **A1-ES-12** (a print pass in the guide check) still reads "Open, for Apply 3b's close". I left it: Engineer S's new test counts the marks under print media, which is a small part of what the row asks.
- At 00:42 UTC the board’s builder was adding pictures for the asks (names from `20261229_Q1-`), which C-376’s count of 225 does not hold.
- MS-A3b-5 closes when the four-width check on the final commit passes, and ES3b-5 when chapter 19's results plate is printed.
- The status note's section "The main session's calls, not yet in the decision log" is yours to number, from D5-862.
- Engineer G's or the builder's later calls also number from D5-862.

## Tested

- **The decision log:** no number repeats; 861 rows, D5-1 to D5-861, in order with none skipped; 151 lines in, 0 out. The script stopped unless each owner's count of `D5-xxx` lines equaled the count of its rows, each line held two `|`, and each reason I took from a director's notes stood there word for word.
- **The change ledger:** C-1 to C-377 once each and in order; 23 lines in, 0 out. Against 839c165a the working tree holds 748 changed files: 357 generated (186 exports, 50 kit plate files, 121 under `work/build/guide/`) and 391 others. Of the 391, 108 are named in a row, 58 are the landed masters and 225 the board's pictures, both given by folder and count. **None is missing.** The reverse check finds two names that did not move: the landing tool, which its row says did not change, and this file, not yet written then.
- **The register script:** in a scratch mirror the old script rewrote the register byte for byte, and the new one changed ten lines. The real run, under the lock, equaled the mirror. A second run after my hand edits left the register the same, so it replaces its own section alone.
- **The register:** the 1,633 lines above the fresh-eyes heading are the same; 21 rows changed below it, each in its Status cell alone; 47 new rows of seven cells, each code once in the whole register.
- A search of the register's new section and of my own words in the ledger rows for an em dash: none.

## Not tested

- I opened no browser and ran no build, generator or check. Every figure about the page, the exports and the board is the owners' or the main session's.
- The statuses I set are my reading of the notes and the log; no owner has read them.
- For the generated files I checked the counts, and did not check that each file sits in the right owner's row.
- **Two slips.** My first run of the register's hand edits and the rerun test of the register script ran outside the build lock. Both wrote the register alone, and nobody else was writing it.

## Change log

Created: `work/handoffs/apply-3/20261230_Apply-3b-Clerk-Notes.md`.

Modified: `work/ledger/20261020_Decision-Log.md` (D5-760 to D5-861), `work/ledger/20261020_Change-Ledger.md` (C-355 to C-377), `work/ledger/20261116_Deferred-Fixes-Register.md`, `work/build/scripts/fresh-eyes/fe_register_rows.py` (`APPLY3B`).

Scratch, in `/tmp/claude-0/s/430769914178/scratchpad/ck/`: the copies taken before my writes, `job1.py`, `job2.py`, `job3.py`, `fe.py`, `prove.py`, `cover.py`, `map.json` and the mirror.
