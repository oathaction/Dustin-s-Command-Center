# Chat 15b: design director's notes (fix pass)

Started 04:10 UTC, December 5, 2026. Owner: oa-design-director (new run). Brief: `20261205_Chat-15b-Fix-Brief.md`, section 4.4. Scratch: `/tmp/claude-0/s/674283239149/scratchpad/c15b/fix/design-director/`.

## Where I am

- 04:10 UTC: read the role file, the fix brief, the review brief's sections 1, 3 and 8, the log from chat 15 on (searched) and chat 15's design director's notes. Starting DD15-8, then DD15-7.
- 04:12 UTC: DD15-8 and DD15-7 done (Done). Nothing written into the chapter, specimens or manifests: the readers are still reading. Waiting for the readers' addenda in the fix brief's section 6.
- `phase4_ch24_build.py --page-words A44`'s `hyphenation`: done, Engineer R's now, 04:12 UTC.

## Routine calls

- D4-xxx | Page 13's offset (Should 10) is declined: S110 keeps its top on 280.5 and the build applies no offset | S110 runs across the page on one date axis (DV15-17), so no row of it can sit on page 12's 462; landing the March 3, 2026 label there pushes the drawing's foot to 650.6, and landing its dot there lifts its top to 224.7, above the chart label
- D4-xxx | `--page-words A44` prints the editor's `HYPHENATION` unchanged under `hyphenation`, and only for A44 | `report-page.mjs` reads `words_all().hyphenation` from A44's entry, and A03 draws through the same call; `print-piece.mjs` and `slide-deck.mjs` set `hyphens: manual` and read no break list, so chapter 25's generator needs no key

## Contracts

### DD15b-C1. `--page-words A44` (amends chat 15's DD15-C1, 04:12 UTC)

- `python3 -I work/build/scripts/phase-4/phase4_ch24_build.py --page-words A44` now prints `{"A44": {"series", "locked", "pages", "reader", "order", "report", "pacing_alt", "view_alts", "hyphenation"}}`.
- `hyphenation` is the editor's `HYPHENATION` from `phase4_ch24_words.py`, copied unchanged: `{word: the word with each allowed break as a plain hyphen}`. On the run of 04:11 UTC it holds 15 words, from "candidates": "candi-dates" to "unenrolled": "unen-rolled". If the module drops the dict, the key prints `{}`.
- `--page-words A03` and `all` are as before (A03 is the editor's `A03`; the renderer reads the break list from A44's entry for both).

## Done

### DD15-8: the break list reaches the renderer, 04:11 UTC

- `work/build/scripts/phase-4/phase4_ch24_build.py`, `a44()`: adds `d['hyphenation'] = dict(getattr(WD, 'HYPHENATION', {}) or {})`, and the docstring names the key. Nothing else in the file moved.
- Run under the lock: `--page-words A44` exits 0 and prints the key with the editor's 15 words; `--check` prints "running order of 20 pages checked; 13 rules, 27 specimens built (37,557 bytes before the kit's frames), 0 waiting, 0 words not written yet".
- **For Engineer R** (fix brief 4.2.2): the key is `A44.hyphenation`, the name `report-page.mjs` already reads in `soft_hyphens()` and in the second pass's `hyph` set. Two things I saw in the renderer while confirming the key, yours to judge:
  1. `soft_hyphens()` tests `broken.replace('-', '') !== word`, which removes the first hyphen only, so a word with more than one listed break is skipped whole. The list has one: "unaffiliated": "unaf-fil-i-ated". Under the 8 4 4 rule its breaks after "unaf" (4 and 8) and after "unaffil" (7 and 5) are allowed and the one after "unaffili" (3 after) is not. Either test with every hyphen removed and place the allowed breaks, or leave the word unbroken and say so.
  2. The rule's other limits (never two hyphenated lines in a row, never in a heading, label, figure or source line, never the same word at the same height in a neighbouring column) are the line check's; the first two are in `report-page.mjs` at lines 1452 to 1466. I did not find the neighbouring-column test there.
- I did not build A44 with the key, since the line check and the pages are Engineer R's to prove (4.2.2).

### DD15-7: page 13's offset declined, recorded 04:12 UTC

- `work/handoffs/phase-4/20261205_Chapter-24-Twenty-Page-Specs.md`, hand-over 4, page 13's "Drawing (full band)" row, corrected in place and marked "(chat 15b)":
  - The drawing's words now describe S110 as built: one date axis from November 2025 to January 2027 with six numbered events, each labeled with its whole date and short words on a leader to its dot (DV15-17), in place of chat 15's lanes and shaded stretch. Its height on the build of record, 259.3 pt, foot on 539.8.
  - Should 10 is declined, with the measures: on the build of record (`plates/a44.json`, view `p13`, S110's viewBox 641 by 330 drawn 503.643 pt wide) the March 3, 2026 label prints on 351.2 and its dot on 517.8. Landing the label on 462 would put the foot on 650.6, past 544.5; landing the dot there would lift the top to 224.7, above the chart label's 264. The top stays on 280.5 and the build applies no offset. `report-page.mjs` holds no offset code (searched for "462" and "Should 10"), so no build change follows.
- The words reader's CE-6 and its page 13 alt note (S110 draws neither this brief's date nor a scheduled mark) are not mine to rule; if the drawing changes, I correct this row again.

## Requests

None yet.

## Not fixed

| Code | Source | Where | What is wrong | Suggested fix | Why not made | Status |
|---|---|---|---|---|---|---|

## Tested

- `flock ... python3 -I work/build/scripts/phase-4/phase4_ch24_build.py --page-words A44` (04:11 UTC): exit 0; the JSON's keys are hyphenation, locked, order, pacing_alt, pages, reader, report, series, view_alts; `hyphenation` equals the editor's 15-word dict.
- `flock ... phase4_ch24_build.py --check` (04:11 UTC): exit 0, 13 rules, 27 specimens, 0 waiting, 0 stand-ins; it writes nothing.
- Page 13's measures read from `work/build/app-kit/plates/a44.json` (view `p13`): S110's box at top 280.5 pt, 503.643 by 259.286 pt; its viewBox 0 0 641 330; the March 3, 2026 label at y 90 and its dot at cy 302; the arithmetic checked by script.
- `git status`: my changes are `phase4_ch24_build.py`, the twenty-page specs and these notes; no chapter JSON, specimen or manifest moved.

## Not tested

- A44 built with the break list (Engineer R's item 4.2.2): which narrow blocks take a soft hyphen, and whether pages 1 to 20 still pass the line check.
- The strict guide build: no chapter output changed, so I did not run it.
