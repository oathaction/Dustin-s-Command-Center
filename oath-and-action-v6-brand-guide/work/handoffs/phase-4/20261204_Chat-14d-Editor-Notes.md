# Chat 14d editor notes

Editor: oa-editor, chat 14d, December 4, 2026. Brief: `work/handoffs/phase-4/20261204_Chat-14d-Brief.md`, section 3.2. Scratch: `/tmp/claude-0/s/047358340150/scratchpad/c14d/editor/`.

## Where I am

- 19:00 UTC (clock read 19:00:16): started; read the brief's sections 1 to 5, my role file, `CLAUDE.md`, chapter 02's writing rules, V40 sections 1 to 3, DR-371 to DR-395, the register's chat 14c section, the chat 14c editor's notes and board 2's cards. Next: the generators, in item order.
- 19:03 UTC (clock read 19:03:38): items 1, 2, 3 and 11 done (chapters 01, 05, 12 and 19, each through its chain under the lock). Next: chapters 16, 22 and 23's generators (items 4 to 9, 15), then "Words for" (13, 16). Item 12 waits on E1; item 5's alts on the engineer's "Contracts"; item 14 on the design director's legend contract.

## Routine calls

- D4-xxx | Rule 01.9's two new specification rows sit after "Unit" and before "Count from", "A step" first | The rows follow the rule paragraph's order: the limits, the unit, the step sentence, then the sentence for units under four examples
- D4-xxx | Chapter 05's chain ran whole (probe, capture in Chromium, final); `20261106_Stage-A-Systems-Measurements.json` keeps its new capture record (browser 158.0.8127.88, date December 4) | An output `stage_a_systems_build.py` writes; every one of its 173 figures held, so chapters 06 and 07 and all 56 systems specimens kept their bytes, as in chat 11b's DR-312 run
- D4-xxx | After `promotion_identity.py specimens` rebuilt chapter 12's Rules 12.1 to 12.4, four specimens it rewrote beyond chapter 12 (`s-04-1-correct`, `s-09-3-correct`, `s-09-3-failure`, `s-17-hinge-failure`) went back to their bytes from my copy of `work/build/guide/` taken inside the lock just before the run | Each differs only in its base64 PNGs, re-encoded pixel-identical (9 images, 0 pixels differ, checked with PIL); DR-382 names Rule 12.3 alone. The same four chat 11b restored for DR-313

## Words for

## Done

1. **Rule 01.9 (DR-387).** `work/build/scripts/phase-2/guide_editor_ch01.py`, comment `# DR-387`. Run: `guide_editor_build.py`, then `stage_b_identity_ch01.py`, under the lock. Output moved: `chapters/01-purpose.json` only (its rule paragraph and two specification rows).
   - Rule paragraph, after "… or a month of newsletter issues.": "A step counts as an example, and when it falls in the same domain as the post or email it ends, the two count as one. In a unit with fewer than four examples, take each from a different domain; from four examples on, the one-in-four limit holds." (W6, then CB-S5 (b)'s first sentence)
   - New rows: "A step | An example; one example with the post or email it ends when the two share a domain" and "Fewer than four examples | Each from a different domain"
2. **Rule 05.1 (DR-388).** `work/build/scripts/phase-2/stage_a_systems_ch05.py`, comment `# DR-388`. Run: `stage_a_systems_build.py probe`, `stage_a_systems_capture.js` (55 results) and `final`, into my scratch `sys/`, each under the lock. Output moved: `chapters/05-color.json` (two strings) and the measurements file's capture record (routine call).
   - Second rule paragraph, after "A single view may fall outside them.": W7's two sentences, "The three limits bind the layouts we compose. Where a view places one of the chart kit’s approved drawings whole, such as a chart card, or sits inside a platform’s own layout, such as Substack’s plain ground beside a post, we measure its Newsprint share and report it as it stands."
   - "Newsprint in each view": "60 to 85 percent; on a long page, screens of running text between the opening screens may hold more" became "…may hold more; an approved chart placed whole, or a platform’s own layout, measured and reported as it stands"
3. **Rule 12.3 (DR-382).** `work/build/scripts/phase-2/stage_b_identity_ch12.py`, comment `# DR-382`. Run: `promotion_identity.py specimens` under the lock (the file's own run line). Output moved: `chapters/12-graphic-devices.json` only (two strings), after the four side-effect specimens went back (routine call).
   - "In a video, set it 24 px in from the frame’s edges." became board 2's sentence: "In a landscape video, set it 24 px in from the frame’s side and wholly above the graphics-safe area, from y 18 on a 1,920 by 1,080 px frame, and leave it off an upright video, which the app signs with our avatar and handle."
   - "In a video": "24 px in from the frame’s top and side edges" became CB-M1's "Landscape: 24 px in from the side, from y 18 at 1,920 by 1,080 px, wholly above the graphics-safe area; upright: none, the app’s avatar and handle sign it"
11. **Chapter 19's 1.4.2 (DR-385).** `work/build/scripts/phase-2/stage_c_ch19_build.py`, `MAP['1.4.2']`, comment `# DR-385`. Run under the lock. Output moved: `specimens/s-19-criteria.html` only (1.4.2's row now reads "Rules 16.13 and 17.3. No page of ours plays sound by itself. The video’s voice and music wait until a reader presses Play (Rule 16.13)."). `chapters/19-accessibility.json` kept its bytes (compared with my copy taken before the run), so the opener's counts and Rule 19.1 did not move; `manifest-accessibility.json` kept its bytes too.

## Requests

## Not fixed

| Code | Source | Where | What is wrong | Suggested fix | Why not made | Status |
|---|---|---|---|---|---|---|

## Tested

## Not tested
