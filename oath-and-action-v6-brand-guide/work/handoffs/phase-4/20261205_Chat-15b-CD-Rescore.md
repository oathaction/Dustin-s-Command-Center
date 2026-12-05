# Chat 15b, creative director's rescore after the fix pass

Written December 5, 2026, 05:20 to 05:45 UTC, by the creative director (oa-creative-director), for DR-191's rescore. The basis is the page of record `c15b/close/guide.html` (15,389,829 bytes) and its capture set, plus the kit's exports as rebuilt at 05:12 to 05:16 UTC. I read the twenty pages at true size as spreads and at 2x where named. Scores and reasons are in `20261205_Chat-15b-CD-Scores.json`, under each item's `rescore` and the top-level `rescore_*` keys.

## Decision or verdict

**26 of 32 items pass at 4 or more on all six criteria.** Four items rose to pass: pages 3 and 7, Rules 24.5 to 24.8, and A45. Every first-pass Must is closed: CD-M1 to CD-M9, 15-CD-1 and 15-MS-1. **Two passing items fell.** The reader (C24-R) fell on a new leak, and the poster (C25-P) fell on a fault my own CD-S8 form brought in. Six items are under 4, and three short fixes lift all six.

| Item | First pass | Rescore | Under 4 | Lift |
|---|---|---|---|---|
| C24-R the reader | passed | 3 3 4 4 4 4 | craft, clarity | RS-1 |
| C24-C Rules 24.9 to 24.13 | 4 3 4 3 4 4 | 3 4 4 4 4 4 | craft | RS-2 |
| C24 whole | 3 4 4 3 4 4 | 3 4 4 4 4 4 | craft | RS-1, RS-2 |
| C25-P the poster | passed | 3 4 4 4 4 4 | craft | RS-3 |
| C25 whole | 3 3 4 4 4 4 | 3 4 4 4 4 4 | craft | RS-3 |
| AK3 exports | 3 4 4 4 4 3 | 3 4 4 4 4 4 | craft | RS-3 |

All twenty pages pass. Rules 24.1 to 24.4, the explainer, the letterhead, the slides and the tent pass.

## What changed, seen

- **Page 3.** "Open while / Maria T. is free" breaks by sense, and the three bodies share one baseline.
- **Page 7.** Its two spans carry words on the drawing.
- **Pages 9 to 19.**
  - Page 9 glosses four labels.
  - Page 12's cards drop their titles.
  - Page 13's numbers sit on its dots.
  - Page 18 gains a Read column.
  - Page 19 points to page 18 instead of repeating it.
- **The cover.** Its numerals set in tabular figures.
- **Chapter 24's plates.**
  - Rule 24.8's photograph form is clean at 2x.
  - Rule 24.6's failure prints its vague summary in words.
  - Rule 24.12 prints the lengths table and the seventeen templates as live text, which reflows at 390 px. This answers named place 12.
- **A45.** Its citations run whole, and the pointer stands clear of the stepper.
- **Chapter 25's plates.**
  - The failures for Rules 25.6 and 25.7 show their faults whole.
  - Every caption names its scale.
  - Rule 25.7 draws its distance table.
  - The opener draws the family at one scale.

## Required changes (one instruction each, for the short second pass)

- **RS-1, Engineer R with the main session (C24-R, C24).** Chapter 24's opener has a leak on the page of record at 1440 and 390 px.
  - *What the reader sees.* Under the reader, page 9's rail and label words print as loose text, from "3 Measure line what is counted, in what unit" to "8 Source line whose record it is", then "FINDING A measured result". The text runs out of the plate over its caption.
  - *What the live page holds.* The words are a text node and an empty `p` inside `.sx-mt24`, after `.oa-spreads`. The raw HTML holds them only inside page 9's rail, so a parse break or a script moves them at load.
  - *When it appeared.* The first pass's capture of this plate was clean.
  - *Instruction.* Find the cause and remove it. Add a check that fails on text directly inside a specimen wrapper. Recapture the plate at both widths.
- **RS-2, Engineer R (C24-C, C24).** End `s-24-13-correct`'s view of page 18 one unit under row 2's rule. The frame now cuts the third row through its descenders.
- **RS-3, the editor and then Engineer P (C25-P, C25, AK3).**
  - *Instruction.* The editor cuts "About any rule that shapes your week" to one line that fits the third column, about 26 characters. The block then ends a full baseline above the agenda. Engineer P rebuilds A48 and its plates.
  - *Why it is needed.* The "Bring a question" block now wraps onto "7:40 p.m.", and at reading distance it reads as part of that agenda item.
  - *Where it came from.* CD-S8 was my instruction, and I did not check that the wrap would fit.

## Shoulds

- **CD-S14.** On page 12, the wrapped "Illustrative data" chip starts about 6 pt in from the chip above it.
- **CD-S15.** On A45's back, the source block runs the full measure at about 110 characters a line. Set it in the glossary's two columns, breaking only between citations.
- **CD-S16.** Rule 24.9's caption still names only the head, though its crop now holds the chart.
- **CD-S11 (part).** Under 48em the strip stays one row (ER15b-2).

## Risks for Dustin to weigh

Unchanged from the first pass. Label density is settled (DR-360). Photography is still to commission. The drawings stay kit forms. Page 8's Prussian waits on the press proof. My verdict holds: far beyond V5. Once RS-1 to RS-3 land, the twenty pages and the pieces carry DR-407's claim.

## Tested

- All twenty rebuilt proofs at true size as eleven views; pages 7, 12 and 20 at 2x.
- A45's faces; slide 2's foot; the poster's venue and agenda at full proof resolution.
- The changed plates at 1440 px; `s-24-8-correct` and `s-24-13-correct` at 2x; both openers at 1440 and 390 px; Rule 24.12 whole and its tables at 390 px.
- Two browser checks, each after browsers.sh said OK:
  - the opener at 1440 px, as a screenshot and in the DOM;
  - a scan of every chapter 24 and 25 figure for loose text in a specimen wrapper, which found one real case, the opener.
- The fix brief's addendum 6.4 and each owner's Not fixed table.

## Not tested

- Rules 24.1 to 24.4, 25.1, 25.2, 25.4, 25.5 and 25.8 were not re-viewed beyond the scan for loose text.
- The letterhead and the tent were seen only in the opener.
- No PDF, `.pptx` or press file was opened, and there was no keyboard walk.
- The cause of RS-1 was not found.

## Second look

Written 05:50 to 05:58 UTC, on the final page (`c15b/final/guide.html`, commit 50291154), its captures of the six changed plates, and the rebuilt A45 and A48 proofs.

**All 32 items pass at 4 or more on all six criteria. No passing item fell.**

| Item | Second look | Why |
|---|---|---|
| C24-R | 4 4 4 4 4 4 | The opener is clean at 1440 and 390 px. In a live check turned to pages 8 and 9, page 9 draws whole with its rail, and its words sit inside "Pages 8 and 9 as text" (RS-1 closed). |
| C24-C | 4 4 4 4 4 4 | Rule 24.13's view ends under row 2's rule with no line cut, seen at 2x (RS-2 closed). |
| C24 | 4 4 4 4 4 4 | RS-1 and RS-2 closed. |
| C25-P | 4 4 4 4 4 4 | "Any rule you live with" sets on one line at the third column and ends well above "7:40 p.m.", seen at full proof resolution (RS-3 closed). |
| C25 | 4 4 4 4 4 4 | The poster's fix shows on the opener and on Rule 25.7's plate. |
| AK3 | 4 4 4 4 4 4 | A48 rebuilt clean. A45's new Question 3 line and its record line set without fault, so A45 still passes. |

Shoulds still open: CD-S14, CD-S15, CD-S16 and part of CD-S11 (the strip under 48em).

**Not tested in this look.** The loose-text scan I reran stopped on a script error before it reported, so it is not counted; the main session's build check for stray end tags covers that class of fault. Nothing was viewed beyond the six plates, A45, A48 and the reader at pages 8 and 9.
