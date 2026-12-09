# Chat 16b board builder notes

Written December 9, 2026 by the design director, acting as board builder (brief `20261209_Chat-16b-Brief.md` section 4.2). Scratch: `/tmp/claude-0/s/325848479074/scratchpad/c16b/builder/`.

## Where I am

- Started 18:56 UTC. Read the role file, the brief (sections 1 to 5), the report draft, handoff V46 sections 1 and 2, the decision log's chat 16 and 16b sections, and board 3's and board 2's scripts.
- 18:57 UTC: the main session's message: the report's section 8 (second risk row) and section 9 (first deliverable row, chat 17's row, "Page weight") changed. Panel 8 is drawn from the report file at each build, so it takes the current words.
- 19:00 UTC: R16-13's sketch. Content files A90 (explainer, chat 15c's worked example with an id of its own) and A91 (one data slide on the same invented budget, S190) in `builder/r1613/specs/` (`builder/write_specs.py`), each naming `chart_label: "Illustrative data"`. Today's build on the unpatched scratch kit: exit 0, 0 faults. The patch (`builder/patch_r1613.py`, diff in `builder/r1613/r1613.diff`) in the scratch worktree; the proposed build: exit 0, 0 faults, both evidence lines on one line, veraPDF compliant.
- 19:01 to 19:03 UTC: A45 to A49 built on the patched scratch kit into `builder/r1613/a45-49/` (exit 0, 0 faults): 19 of their 20 exports byte for byte with `work/build/exports/phase-4/`; the poster's press PDF matched in every byte but its three identifiers (XMP DocumentID and InstanceID, the trailer /ID), which `press_pdf.py` seeds from Chromium's intermediate PDF, and that intermediate differed between runs. Two controls, each A48 alone: on the unpatched kit (`a48-control/`) and on the patched kit again (`a48-patched/`), all three of A48's files byte for byte. So every export of A45 to A49 builds byte for byte on the patched kit; the one difference was a run's identifiers, not the patch.
- 19:05 to 19:10 UTC: A43's six pages rendered from today's export (`pdftoppm -r 96`, `builder/a43/`); board 3's exports from `git archive 2a2b5d81` (`builder/b3exp/`); the captures (`builder/caps/gate4_capture.cjs`, one browser after "OK to open one", closed): five plates before and after at 1,440 px, the shell's pillar row and one arrow at eight times its font size, and version 21's seven Phase 4 chapters' first screens. The first run clipped about 84 px off the tall plates (each plate's scroll margin) and its 8x arrow came out at 1x; both fixed and run again.

- 19:11 UTC: the main session's second message: the report carries the editor's 46 fixes (four answers by name in the intro, A1's quick check, A4's "not decided", B1's and B4's exact words, CE5 in group C, section 3's arrow row). The board reads the report at each build, so every panel takes them; gate_4_scores.py runs again on each build. The bare codes in the report's words (ED16b-N3) take a few words in a "Codes in this section" line under the panels that show them (`GLOSS`).
- 19:11 to 19:21 UTC: `work/build/scripts/phase-4/gate4_build.py` written and built; the contact sheet moved from each chapter's first screen to its opener plate (a second capture of version 21, 19:20 UTC); the whole plates in panel 4 stacked with their captions beside them, since two 867 px plates cannot stand side by side in a 1,440 px window.
- **First build, 19:21 UTC.** `work/boards/phase-4/gate-4/20261209_Gate-4-Board.html`, 155,449 bytes, 34 pictures; the folder 35 files, 1,418,309 bytes. Text check clean; the browser check (`--check`, 19:21 UTC) passes: axe 0 at 1,440, 390 and 360 px in light and dark on the wrapped copy, no sideways scroll, 19 in-page links all resolving, 34 of 34 pictures loaded.
- **Words ready for the editor, 19:22 UTC.** The board's text dump: `/tmp/claude-0/s/325848479074/scratchpad/c16b/builder/20261209_Gate-4-Board-Text.md` (847 lines: every heading, card, caption, alt and table cell, by script from the built page, each with its panel and its key). A line with a key takes the editor's words through `EDITOR` in `gate4_build.py` (W-n rows, "Where" = the panel and the key). A line with no key is the report's own words (a fix goes to the report, which the board reads at each build) or a figure read from the records.
- 19:23 UTC: each alt now carries its own key in the page and the dump (`alt_...`, beside its caption's `cap_...`); rebuilt with `--check`: 155,603 bytes, 34 pictures, folder 35 files, 1,418,463 bytes; axe 0 at 1,440, 390 and 360 px in light and dark, no sideways scroll, 19 of 19 links, 34 of 34 pictures. The dump at the same path is current.
- Waiting for the editor's "Words for: the board" and the creative director's review; one fix turn after them.

## How the board is built

- `python3 -I work/build/scripts/phase-4/gate4_build.py [--check]`, from the project folder. It imports `board2_build` (CSS, theme script, tokens, banned words), reads the report at each build (`report_sections()`), draws section 10 into `DECISIONS` (`load_decisions()`: group A's two columns, group B's Today and Proposed with the trailing "Recommended:" moved to the card's recommendation line, group C's lines, the reply line and "What you approve") and renders sections 4 (its check table), 7 and 9 word for word with the report's straight quotes curled. Every board-written word goes through `say(key, draft)`; `EDITOR` holds the editor's words by key.
- The five markers: CONFIRM_PARAGRAPH, GATE4_URL and CHANGE_LOG are in sections 3, 2 and 11, which the board does not print (it draws the scores from `gate_4_scores.py --out` at each build); BOARD_TESTED and BOARD_NOT_TESTED in section 7 are filled from the board's own checks. The text check fails the build if any marker reaches the page.
- `--check` builds, opens one browser after the gate's "OK to open one" on a copy wrapped as the host wraps it (chat 14's base-style wrapper: viewport, safe-area padding, `img{max-width:100%}`, `[hidden]`, put at the head's start, with a `<base>`), runs axe at 1,440, 390 and 360 px in light and dark, the sideways scroll, every in-page link and every picture's load, writes `builder/check/check-results.json`, and builds again so Tested names the check. The check counts only for a build whose bytes, Tested aside, it read (`body_sha`).
- Inputs in scratch: `builder/caps/` (captures, `gate4_capture.cjs` and its three configs), `builder/r1613/` (the sketch's specs, its two builds, the A45 to A49 proof and the A48 controls), `builder/a43/` (A43's six pages), `builder/b3exp/` (board 3's exports), `builder/textdiff.json` (the text diff's cache, keyed to the two pages' sizes).

## Routine calls

- D4-xxx | R16-13's chip sits at the end of the evidence line on the explainer's back (`p01_back`) and the data slide (`data`), not in `place_chart` | The brief places it where the research brief does: `report-page.mjs` puts `chart_label` at the evidence line's end (`.rp-evsp` then `rp-chip rp-chip-data`), so the evidence line and the chart keep their places
- D4-xxx | The sketch's patch styles the space and the chip inline, and adds no CSS rule | An unused rule in `css()` would move A45 and A47's plates; inline styles touch only a piece that names `chart_label`
- D4-xxx | On the slide, the label is the slide's own label chip (`sd-chip`, 36 px) 18 px after the grade line; on the explainer, `pp-chip` (10 pt) 6 pt after it | Each piece's label chip, at the gap its evidence chip keeps from the grade line, as the research brief's `rp-chip` stands 6 pt after its grade line
- D4-xxx | A45 to A49's proof counts the poster's press PDF on a second run | The five-piece run differed only in the PDF's three identifiers, seeded by `press_pdf.py` from Chromium's intermediate PDF, which differed between runs (`chromium-press.pdf` compared); A48 alone, on the patched kit and on the kit without the patch, writes all three files byte for byte
- D4-xxx | Panel 4's whole plates stand one under the other at true size, each caption beside it; crops of the changed part (A48's photograph form, A45's Headline sample, the arrow at eight times) stand side by side | Two 867 px plates cannot stand side by side at true size in a 1,440 px window; a sideways scroll would hide the version 21 half
- D4-xxx | The contact sheet shows each chapter's opener plate at two-fifths, linked to its chapter's anchor read from version 21's `<section>` ids | The opener is each chapter's own picture of itself; the first screen showed mostly the rail and the intro
- D4-xxx | The text-change table joins a run of new or removed blocks within one rule into one row | Rule 25.7's new printed poster brought 30 one-line blocks; one row a rule keeps the table readable and drops no word
- D4-xxx | The arrow is shown at eight times by setting the pillar row at eight times its font size in the capture, not by a device-scale override | Playwright's screenshot resets a CDP device-scale override; the glyphs draw from their outlines at the larger size

## Done

- `work/build/scripts/phase-4/gate4_build.py` (new) and `work/boards/phase-4/gate-4/` (new): `20261209_Gate-4-Board.html` and `img/` (34 lossless WebP).
- The nine panels in the brief's order: what you decide (11 cards from the report's section 10); B1, R16-13 (the explainer's back and the data slide, today and with the slot, crops at true size, slides at half size with true-size crops, every picture labeled a studio sketch, the A45 to A49 proof); B2, CL16-1 (the proof file's figures, A43's six pages at a quarter); what changed (six plates and three crops before and after, the arrow at eight times, every text change by script with the twelve answers named, the 22 exports that changed by a byte); the seven chapters (opener plates linked to version 21); the closing checks (two tables from the JSON files and the report's section 4 table); the scores (gate_4_scores.py, by group) and the weight (version 21's build report); the Phase 5 proposal; Tested and Not tested.

## Requests

- To the main session: the board reads `work/ledger/20261209_Gate-4-Report.md` at each build; after any change to the report, run `python3 -I work/build/scripts/phase-4/gate4_build.py --check` (one browser, on the gate's words) or ask me in the fix turn. The board leaves out sections 2, 3 (its scores come from `gate_4_scores.py`) and 11, so CONFIRM_PARAGRAPH, GATE4_URL and CHANGE_LOG never reach it.
- To the editor: words for the board as W-n rows with the dump's panel and key in "Where"; a fix to a line without a key belongs in the report.

## Not fixed

| Code | Source | Where | What is wrong | Suggested fix | Why not made | Status |
|---|---|---|---|---|---|---|

## Tested

- R16-13 in the scratch worktree (2f0e345f): A90 and A91 on the kit as it stands, exit 0, 0 faults; with the patch, exit 0, 0 faults, both reading PDFs veraPDF PDF/UA-1 compliant, the slide's evidence line on one line ending at 1,633.2 px (1,191.3 without the chip), the .pptx rendered by LibreOffice.
- A45 to A49 on the patched kit: 19 of 20 exports byte for byte in one run, the poster's press PDF differing only in its identifiers; A48 alone on the patched and on the unpatched kit: 3 of 3 byte for byte each.
- `gate_4_scores.py --out` at each build: 81 items, 79 at 4 or more on all six, K4 and C25-7 under 4 and closed on the main session's look (19:21 UTC build).
- The board's text check at each build: 0 em or en dashes, 0 banned words, 0 straight quotes, every alt at 12 characters or more with its named words, no heading skips, no duplicate ids, every in-page link resolving, no marker on the page.
- `--check`, 19:21 UTC, on the first build's wrapped copy: axe 0 violations at 1,440, 390 and 360 px in light and dark; sideways scroll 0; 19 in-page links, 0 unresolved; 34 of 34 pictures loaded.
- A look by eye at 1,440 and 390 px of the decisions, B1, B2, what changed, the text table and the contact sheet (one browser, closed).

## Not tested

- The board at 1,024 px, in Safari, Firefox or a screen reader; the host's real wrapper (the check uses chat 14's emulation of its base style).
- The text table's twelve answers are matched by script to rules and words; I read each matched row by eye, and an unmatched answer would print under the table as "Not found".
- The README lines B1 proposes, and R16-13 in the guide's own plates: the sketch changes two renderers in scratch only.
- CL16-1: no new build; the panel reads the main session's proof file and renders A43's pages from today's export.
