# Chat 16b board builder notes

Written December 9, 2026 by the design director, acting as board builder (brief `20261209_Chat-16b-Brief.md` section 4.2). Scratch: `/tmp/claude-0/s/325848479074/scratchpad/c16b/builder/`.

## Where I am

- Started 18:56 UTC. Read the role file, the brief (sections 1 to 5), the report draft, handoff V46 sections 1 and 2, the decision log's chat 16 and 16b sections, and board 3's and board 2's scripts.
- 18:57 UTC: the main session's message: the report's section 8 (second risk row) and section 9 (first deliverable row, chat 17's row, "Page weight") changed. Panel 8 is drawn from the report file at each build, so it takes the current words.
- 19:00 UTC: R16-13's sketch. Content files A90 (explainer, chat 15c's worked example with an id of its own) and A91 (one data slide on the same invented budget, S190) in `builder/r1613/specs/` (`builder/write_specs.py`), each naming `chart_label: "Illustrative data"`. Today's build on the unpatched scratch kit: exit 0, 0 faults. The patch (`builder/patch_r1613.py`, diff in `builder/r1613/r1613.diff`) in the scratch worktree; the proposed build: exit 0, 0 faults, both evidence lines on one line, veraPDF compliant.

- 19:01 to 19:03 UTC: A45 to A49 built on the patched scratch kit into `builder/r1613/a45-49/` (exit 0, 0 faults): 19 of their 20 exports byte for byte with `work/build/exports/phase-4/`; the poster's press PDF matched in every byte but its three identifiers (XMP DocumentID and InstanceID, the trailer /ID), which `press_pdf.py` seeds from Chromium's intermediate PDF, and that intermediate differed between runs. Two controls, each A48 alone: on the unpatched kit (`a48-control/`) and on the patched kit again (`a48-patched/`), all three of A48's files byte for byte. So every export of A45 to A49 builds byte for byte on the patched kit; the one difference was a run's identifiers, not the patch.
- 19:05 to 19:10 UTC: A43's six pages rendered from today's export (`pdftoppm -r 96`, `builder/a43/`); board 3's exports from `git archive 2a2b5d81` (`builder/b3exp/`); the captures (`builder/caps/gate4_capture.cjs`, one browser after "OK to open one", closed): five plates before and after at 1,440 px, the shell's pillar row and one arrow at eight times its font size, and version 21's seven Phase 4 chapters' first screens. The first run clipped about 84 px off the tall plates (each plate's scroll margin) and its 8x arrow came out at 1x; both fixed and run again.

## Routine calls

## Done

## Requests

## Not fixed

| Code | Source | Where | What is wrong | Suggested fix | Why not made | Status |
|---|---|---|---|---|---|---|

## Tested

## Not tested
