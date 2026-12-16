# Apply 3: the clerk's notes

Oath & Action Brand Guide, Edition 06. December 15 and 16, 2026. The clerk writes the three ledgers and the text diff's map at the close of Apply 3's first sitting, from the owners' notes and the main session's notes, and adds no judgment of its own. I change no built file.

**Last D5 number: D5-750.**

## Status

- Started at 02:10 UTC on December 16 by `date -u`. Copied the decision log, the change ledger, the register and `fe_register_rows.py` to scratch (`a3ck/` in the session's scratchpad) before any write. Read the brief (Part 1, section 2.2), Apply 2's clerk notes, the log from "## Apply 3, December 15, 2026", the main session's notes and the stop 1 status.
- **Job 1 (the decision log): written at 02:11 UTC.** "### Owners" appended at the end of the file, after DR-504, 206 lines added and none removed (`git diff --numstat`), by a script (`a3ck/job1.py`) that rebuilds from my copy of the log taken before the write. One table per owner, each row naming its owner in the Decision cell: the research lead D5-599 to D5-603 (5), the accessibility lead D5-604 to D5-606 (3), the design director D5-607 to D5-624 (18), the identity designer D5-625 to D5-659 (35), the editor D5-660 to D5-677 (18), Engineer P D5-678 to D5-705 (28), Engineer I D5-706 to D5-722 (17), Engineer V D5-723 to D5-730 (8), the data visualization lead D5-731 to D5-745 (15). Every line under each "Routine calls" is "- D5-xxx | decision | reason" with exactly two `|`, and no `- D5-` line stands outside a "Routine calls" section, so no cell needed a word changed. No owner wrote a second section of routine calls; Engineer P's blank lines between turns are not kept.
  - The creative director's review holds no "Routine calls". As Apply 2's clerk did, its calls are the five rulings of its section 2, D5-746 to D5-750: the ask and the ruling as the decision, the reason as written, bold marks left out. A line above the table says the main session set ruling (a)'s range at 16 to 19 px and the review's second turn holds the pick.
  - The check: `grep -o "^| D5-[0-9]*" ... | sort | uniq -d` prints nothing; 750 rows, D5-1 to D5-750, in rising order, none skipped. **The last number is D5-750.**
