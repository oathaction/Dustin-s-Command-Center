# Chat 15c: Engineer notes (both renderers, the kit's builds and exports)

The one engineer (oa-engineer) of chat 15c's short round (DR-420), owning every file Engineers R and P owned in chat 15b (brief section 3). Scratch: `/tmp/claude-0/s/212966630483/scratchpad/c15c/engineer/` (`$EN` below). Every kit build and generator run under `flock /tmp/claude-0/s/212966630483/scratchpad/c15c/build.lock`.

## Where I am

- 06:27 UTC: started. Read the role file, the brief's sections 1 to 6, both chat 15b engineers' notes, the decision log's chat 15c rows and the register's rows for my items. Order: items 4 to 7 and 2 now; item 3 waits on the design director's CR-S14 form; item 1 waits on the editor's "phase4_ch25_words.py: DR-417 done"; item 9 last.
- 06:27 to 06:34 UTC: the main session relayed DR-417 done (06:27) and CR-S14's form (06:30). Scratch builds `$EN/b0` (A45 as it stands, with DR-417's words), `b1` (A45, CD-S15 tried), `b2` (A47, CR-S14 drawn), `b3` (A48 as it stands, for AX-12's measures). CD-S15 measured and kept (Not fixed). CR-S14 drawn in `slide-deck.mjs` (scratch only, 0 faults; into the repository with chapter 25's run order). AX-12: measured; one question for the design director (Requests). Next: DD15b-1 and CD-S14 (A44), then PR-3.

## Routine calls

## Contracts

- **PR-7, the preflight summary's keys (for the design director):** to come after item 8's run.

## Done

## Requests

- **Design director, AX-12 (the poster's date label), 06:34 UTC.** Measured in the scratch build `$EN/b3` (A48 as it stands, Chromium, the guide's faces), in pt: the date's words run 96 to 1,229.6 (1,133.6); a 64 pt label, the 30 pt chip's numbers scaled by 64/30 (padding 12.8, 28.8, 6.4; keyline 4.27; 38.4 before it), is 563.9 wide and 73.1 tall, so after the date it would end on 1,831.9, past column 12's edge (1,632): it takes the next baseline. A 48 pt label would end on 1,681.8, also past; only today's 30 pt fits. The venue's words run 96 to 894 and its 48 pt label (423.4 wide, 28.8 before) ends on 1,346.2: it fits after the venue on 1848. The ask's label stays 30 pt (ends 1,511.9 inside 1,596). **The question:** the 64 pt label's box stands 63.6 pt over its baseline and 10.6 under it, so its baseline can be 1,776 at the soonest (on 1,728 its top, 1,664.4, meets the date's descenders, about 1,701); "the lines under move down by that line" then moves the time, the venue, the room, "Bring a question", the agenda and the ask down 96 pt (or 72 at sign information's leading), and the poster has no slack under them: agenda 2's text ends on 2,304 (its four lines), the ask's card runs 2,352 to 2,493, the bottom margin is 2,496. Where do the 96 pt come from? Options I can draw: (1) the photograph's frame 96 pt shorter, 1,536 by 576 pt (about 2.7:1, against the placeholder's words "About 2:1", the editor's), with the date on 1,584 and its label on 1,680, the time and everything under it where it is; (2) the label on 1,776 and the time line and venue line joined on one line (the time's words end on 761.2); (3) another form you set. Until then the venue's 48 pt label is drawn and the date keeps its 30 pt label.

## Not fixed

| Code | Source | Where | What is wrong | Suggested fix | Why not made | Status |
|---|---|---|---|---|---|---|
| CD-S15 | The creative director's rescore, Should | A45's back, `print-piece.mjs` `p01_back` | The notes and sources run the full measure, about 110 characters a line | Set them in the glossary's two columns, breaking only between citations | Measured, they do not fit (brief 4.3.4: keep today's form). Today: the note, the source line and the Question 3 record take 13 lines of caption 10/13.75 at 504 pt; the last ink sits on 699.8 pt, the foot zone starts on 709.75, so about 9 pt are left. Built in two columns of 246 pt (`$EN/b1`, 06:31 UTC), one paragraph a citation (the source line split only after each "Retrieved <date>."), `break-inside: avoid`, balanced, 5.5 pt between entries: the columns take 11 and 16 lines (the note 4, the commission 4, New Mexico 3; Louisiana's laws 5, "Our count" with Massachusetts's rule 5, Question 3 6), the last ink on 723.4, 8 faults (44 pt into the foot zone, over the foot). Run on inside each column (not built; from those line counts), the best split between whole citations takes about 15 lines in the taller column, two more than today. The form needs about two more units on the back: S106 or the reading guide one unit shorter each, or the definitions and sources in one two-column flow (the glossary's band given up); the design director's slots | Open, the design director (slots) and the creative director (whether the full measure stands) |

## Tested

## Not tested
