# Chat 14d editor notes

Editor: oa-editor, chat 14d, December 4, 2026. Brief: `work/handoffs/phase-4/20261204_Chat-14d-Brief.md`, section 3.2. Scratch: `/tmp/claude-0/s/047358340150/scratchpad/c14d/editor/`.

## Where I am

- 19:00 UTC (clock read 19:00:16): started; read the brief's sections 1 to 5, my role file, `CLAUDE.md`, chapter 02's writing rules, V40 sections 1 to 3, DR-371 to DR-395, the register's chat 14c section, the chat 14c editor's notes and board 2's cards. Next: the generators, in item order.
- 19:03 UTC (clock read 19:03:38): items 1, 2, 3 and 11 done (chapters 01, 05, 12 and 19, each through its chain under the lock). Next: chapters 16, 22 and 23's generators (items 4 to 9, 15), then "Words for" (13, 16). Item 12 waits on E1; item 5's alts on the engineer's "Contracts"; item 14 on the design director's legend contract.
- 19:26 UTC (clock read 19:26:24): items 4, 6 to 10, 12, 14 and 15 done, item 5's caption sentence done; the three generators run under the lock. "Words for" holds items 9, 13 and 16. Item 5's A21 alts and legend still wait on the engineer's "Contracts" (empty at 19:26 UTC), so I hand chapter 16 over now and take a second turn when it comes back.
- `phase4_ch16_build.py`: done, design director's now, 19:26 UTC (my second turn there, for item 5's alts and legend, comes after the engineer's "Contracts" and once you hand it back)
- `phase4_ch22_build.py`: done, design director's now, 19:26 UTC
- `phase4_ch23_build.py`: hand-over of 19:26 UTC withdrawn at 19:27 UTC (file untouched since my 19:24 edit) for the main session's ruling on R1, the seven further legend lines; they are in, and the generator ran under the lock (0 files differ).
- 19:28 UTC (clock read 19:28:36): the main session's ruling on R1 placed (seven more legend lines in chapter 23); chapter 23 handed over again. What remains mine: item 5's A21 alts and legend, after the engineer's "Contracts".
- `phase4_ch23_build.py`: done, design director's now, 19:28 UTC

## Routine calls

- D4-xxx | Rule 01.9's two new specification rows sit after "Unit" and before "Count from", "A step" first | The rows follow the rule paragraph's order: the limits, the unit, the step sentence, then the sentence for units under four examples
- D4-xxx | Chapter 05's chain ran whole (probe, capture in Chromium, final); `20261106_Stage-A-Systems-Measurements.json` keeps its new capture record (browser 158.0.8127.88, date December 4) | An output `stage_a_systems_build.py` writes; every one of its 173 figures held, so chapters 06 and 07 and all 56 systems specimens kept their bytes, as in chat 11b's DR-312 run
- D4-xxx | After `promotion_identity.py specimens` rebuilt chapter 12's Rules 12.1 to 12.4, four specimens it rewrote beyond chapter 12 (`s-04-1-correct`, `s-09-3-correct`, `s-09-3-failure`, `s-17-hinge-failure`) went back to their bytes from my copy of `work/build/guide/` taken inside the lock just before the run | Each differs only in its base64 PNGs, re-encoded pixel-identical (9 images, 0 pixels differ, checked with PIL); DR-382 names Rule 12.3 alone. The same four chat 11b restored for DR-313
- D4-xxx | DR-392's words for "Rule 23.12's" L8 sentence and Signature row went into Rule 23.11, and Rule 16.11's caption reads "Rule 23.11’s shared safe area" | Rule 23.11 holds the L8 sentence, the Signature row and the shared safe area; Rule 23.12 is the end frame and holds none of them. DR-392 lets the editor tighten the form, never a fact; the main session confirms (Requests, R-1)
- D4-xxx | Rule 23.13's "Vertical" row takes version B's figures: laid out at 468 by 832 px, drawn 2.31 times, the chart 286 px on the layout and 660 px exported, its smallest word 30 px, 10.8 px on a 390 px phone | DR-373 makes version B the upright frame, and the row describes that frame; read from `specs/a38-video-frames.json` (`1080-s04-short`), the kit's smallest word 13 px times 2.3077
- D4-xxx | S04's label run sits at 26.8 to 30.0 s, and the cue before it, "from figures the Bureau publishes.", ends at 26.8 in place of 27.0 (18.9 characters a second, its words unchanged) | Sixty characters in the three-second pause cannot both name a label and say what it means; 0.2 s from a slow cue keeps the gap sentence at 0:30, where chapter 16's 0:30 frame shows it, and the video at 1:05
- D4-xxx | A banner-devices note that names no part gains "The web band" before its words ("The web band at a 1,440 px window and wider, drawn 1,070 by 172.5 px: measured December 1, 2026."); LinkedIn's "Typed by LinkedIn" becomes "The page’s name, Oath & Action: typed by LinkedIn." and "The profile’s name, Dustin Cathcart: typed by LinkedIn." | W3's rule for a note with no part, with its approved YouTube example; "the web band" is the frame's own label (`VIEW_WORDS['banner-devices']`) and Rule 23.15's row name
- D4-xxx | The version B "waiting" note leaves chapter 23's files table (`EXTRA_FILES['waiting']` empty) | DR-373 answered the choice it waited on; the code reads an empty dict as no note

## Words for

**The engineer, item 9 (`renderers/video-frame.mjs`, `dd4_alt()`).** Your alt leads already drop L8 on upright frames and say "an upright frame". One fault remains, the stray period. The last step, `.replace(/”\./g, '.”')`, moves the sentence's period inside the caption's quotation, so every chart frame's alt ends “Citizens 18 to 24 reported voting.”, a period the caption never shows. Quote the caption as it shows and close the sentence after it, as the generator's own frame alts do (“Dustin Cathcart: Which age groups”.):

> … A Charcoal band holds the player’s closed captions, drawn to show where they land: “Citizens 18 to 24 reported voting”.

The source line's quotation, which ends with its own period, stays as it is (“… computed by Oath & Action.”). One way: apply the replace to the lead and body only, then append `capw` with `”.` as written.

**The engineer, item 16 (the exports manifest, version B's two files).** In place of `"board2": "DR-350 version B, for board 2 only"`, a note on each:

- `20261201_Video-Frame-S04-Vertical-Short-Source-Line-1080x1920.png`: "The upright cut’s chart frame (DR-373): a short source line on screen; the voice names the source, and S04’s whole source line runs in the video’s description, its transcript and the chart’s page."
- `20261201_Video-Frame-S04-Vertical-Short-Source-Line-Safe-Areas-1080x1920.png`: "The upright cut’s chart frame with its safe areas drawn (DR-373)."

**The engineer, item 10.** `work/build/app-kit/specs/a01-instagram-portrait.json` is yours again (19:13 UTC): `source` and `alt` hold DR-383's words, nothing else moved. A01's run order next.

**The engineer, item 12.** `_S95_SIGN` holds W5b's line (19:12 UTC); `--page-words A34` prints CB-M2's alt, 734 characters, identical by script, and `--page-words A36` prints the story alt with "States count prisoners in different ways." after "Table 7.". A34 and A36 can build.

**The engineer, item 8.** A38's cue list now holds W1's six cues and the label run (37 cues, 0 faults against `dd4_files()`'s rules, 1:05 long); the caption files and transcript follow at A38's rebuild. The transcript's 0:27 pause line is gone, since the run fills it.

**The engineer and the design director, item 14 (contract L).** The 20 legend lines are in `PAGES[aid]['legend_lines']`: A23 `header-1440` (1), A26 `390-opener` (1) and `1440-screen` (1), A28 `1440` (1) in `phase4_ch22_build.py`; A39 `banner-devices` (3) and `channel-1440` (2), A41 `company-1440` (2) and `personal-1440` (2), and, on the main session's ruling on R1, A32 `profile-1440` (2), A33 `linkedin-feed` (2) and A37 `linkedin-card` (3) in `phase4_ch23_build.py`. Each is the note's words with a period, built from the same `tags` the frame draws where the generator holds them, so they cannot drift; A28's fills the tag's `{w}` and `{h}` with 680 and 315, the box its 1440 px frame draws. Order: contract L1's table, and for the three added frames the order their plates draw the notes, top to bottom, then left to right. A33's and A37's frames each draw two posts, at 552 px and 390 px, each with LinkedIn's typed name, so each gets a line: "The page’s name at 552 px, Oath & Action: typed by LinkedIn." and "The page’s name at 390 px, Oath & Action: typed by LinkedIn."; A32's: "The profile’s name, Oath & Action: typed by Instagram." and "The grid’s 3:4 cut and every size here: our estimate."; A37's third: "The card whole at 1.91:1, at 552 px and 390 px: our estimate."

**The design director, item 13 (switch names, DR-383).** Your count stands against mine: in the page of record no plate in chapters 16, 20 or 21 holds more than one "Show the safe areas" switch (`s-16-11-correct`, `s-16-11-failure`, `s-20-10-correct` and `s-20-11-correct` hold one each), so no name is needed today. Board 2 said Rule 20.11's plate holds two; it holds one. If A21's rebuild gives a chapter 16 plate two or more, these are the names, in chapter 16's own terms:

- `s-16-11-correct`, A21 `1080-light`: "the vertical frame, 1,080 by 1,920"
- `s-16-11-failure`, A21 `1080-light-misheard`: "the frame with the automatic caption, 1,080 by 1,920"
- `s-16-10-correct`, A21 `1920-light-chart` and `1920-light-gap`, if they ever take switches: "the 0:08 frame, 1,920 by 1,080" and "the 0:30 frame, 1,920 by 1,080"

**The design director, your R2.** The three fields are where you asked: `R['23.13']['upright_line']` (W8's line), `VIEW_WORDS['1080-s04-short']` ("At 0:08 with a short source line, 1,080 by 1,920 px") and `SWITCH_NAMES['A38 1080-s04-short']` ("the chart frame, 1,080 by 1,920"). Rule 23.13's caption and alt now describe version B, so the plate's `vrows('A38', ['1080-s04-whole'])` needs `1080-s04-short` to match them.

**The evidence reader, E4.** The run on S04's two labels, A38's cues 18 and 19, after "We worked out each margin of error / from figures the Bureau publishes.":

| Start | End | Cue | Characters | Characters a second |
|---|---|---|---|---|
| 26.8 | 28.5 | Too close to call: at its margin. | 33 | 19.4 |
| 28.5 | 30.0 | No clear change: inside it. | 27 | 18.0 |

Read against `s04.json` notes[2] ("Each label tests a group’s change against its own 90 percent margin of error. … Citizens 45 to 64 fell 1.0 against a margin of about 1.0, too close to call because the published rates are rounded to a tenth. Those 65 and over rose 0.2 (1.1), within the margin.") and `census-cps-voting-age-gap-moe.meta.json` ("45 to 64 fell 1.0 against a margin of 0.96 … and 65 and over rose 0.2 (about 1.1, inside it)"). "its margin" is the group's own margin of error, named in the cue before.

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
4. **Rule 16.10 (DR-380, DR-392).** `work/build/scripts/phase-4/phase4_ch16_build.py`, `R['16.10']`. Output moved: `chapters/16-photography.json` (the caption, the L8 sentence, the Signature row), `s-16-10-correct.html` (the 0:03 and 0:50 cells) and `manifest-photography.json` (the alt's "0:03").
   - Frames: `('0:03', 'host', 'Placeholder: Dustin Cathcart on camera', 'The Census Bureau asks a sample of citizens whether they voted after each federal election.')`; `('0:50', 'step', 'Comment on the American Community Survey by January 4, 2027.', <W1's words>)`
   - Caption: "Dustin asks the question over the title frame from 0:00 to 0:03, and the step comes at 0:50."; alt: "…with his name plate at 0:03…"
   - "L8, the monogram, signs a landscape frame’s top corner (Rule 12.3)."; Signature: "L8, the monogram, on a landscape frame, 24 px in from the side and wholly above the graphics-safe area; an upright frame carries none (Rule 12.3)"
5. **Rule 16.11, in part (DR-392).** The correct caption's "Until chapter 23 sets…" sentence became "The frame keeps inside Rule 23.11’s shared safe area, the largest margin YouTube, TikTok or Instagram publishes on each side, and clear of TikTok’s buttons." (Requests, R-1, on 23.11 for 23.12). Output moved: `chapters/16-photography.json` (that caption). **Waiting:** `correct_alt`, `frame_alts` for `1920-light-chart`, `1920-light-gap`, `1080-light` and `1080-light-misheard`, the `safe_labels` and the legend in DQ-4's form, for the engineer's "Contracts"; `a21_alt()`'s fallback ("L8 in its top right corner") goes with them.
6. **Rules 23.11 and 23.14, and the related line (DR-392).** `phase4_ch23_build.py`. Rule 23.11's L8 sentence: "L8 signs a landscape frame’s top right corner, the one mark outside the safe area, and an upright frame carries none, since each app shows our avatar and handle beside it (Rule 12.3)."; Signature: "Landscape: L8, 96 px wide, 24 px in from the right edge, from y 18; upright: none (Rule 12.3)"; chapter 12's related line: "…every landscape video frame (Rule 12.3)." The alts follow the drawings: `s-23-11-correct` "…and L8 at the top right of the wide one."; `s-23-14-correct` "…L8 at the top right of the wide one…".
7. **Rule 23.13 (DR-373).** Rule sentence: "…Set a source line under the chart for as long as the chart shows, and keep both clear of the caption zone and YouTube’s watermark. On a 1,920 by 1,080 px frame the chart spans the safe area’s whole 1,728 px over its whole source line. On a 1,080 by 1,920 px frame it runs 660 px wide, over a short source line that keeps the publisher, the table, the period and the qualification, set in a column 660 px wide on the band; the voice names the source, and the whole line runs word for word in the video’s description, in its transcript and on the chart’s page." "Source line": "Landscape: the whole line, all six parts of Rule 13.6, under the chart. Upright: a short line on the band with four of them, the publisher, the table, the period and the qualification; the voice names the source, and the whole line runs in the video’s description, its transcript and the chart’s page". "Vertical" (routine call). Caption and alt follow version B. W8's line in `R['23.13']['upright_line']` for the design director.
8. **A38's cues (DR-380, DR-390).** W1's six cues at 50.0 to 58.2 s, the survey's name from `STEP['survey']`; the label run at 26.8 to 30.0 s (routine call; E4 above); the transcript's 0:27 pause line removed. 37 cues, 0 faults, 1:05.
9. **A38's alts in the generator (DR-382, DR-392).** `1080-title`, `1080-host` and `1080-end` drop L8; the landscape alts keep "the L8 monogram at its top right". The transcript's "On screen" line at 0:00: "The Oath & Action monogram at the top right of every landscape frame." The kit's own leads and the stray period: "Words for".
10. **A01 (DR-383).** `work/build/app-kit/specs/a01-instagram-portrait.json`: `source` "Source: Freedom of Information Act, 5 U.S.C. 552(a)(6), United States Code, 2024 edition. Times are the law’s limits."; `alt` CB-S3's, 483 characters, ending "Signed at the lower right with the Oath & Action mark." Handed back (Words for).
11. **Chapter 19's 1.4.2 (DR-385).** `work/build/scripts/phase-2/stage_c_ch19_build.py`, `MAP['1.4.2']`, comment `# DR-385`. Run under the lock. Output moved: `specimens/s-19-criteria.html` only (1.4.2's row now reads "Rules 16.13 and 17.3. No page of ours plays sound by itself. The video’s voice and music wait until a reader presses Play (Rule 16.13)."). `chapters/19-accessibility.json` kept its bytes (compared with my copy taken before the run), so the opener's counts and Rule 19.1 did not move; `manifest-accessibility.json` kept its bytes too.
12. **S95's typed copies (DR-386, after E1's PASS).** `_S95_SIGN`: "Every state’s rate: Bureau of Justice Statistics, Prisoners in 2023, Table 7. States count prisoners in different ways. Chart: Oath & Action"; `_A34_ALT` builds CB-M2's alt from it (734 characters, identical); A36's `view_alts.story` takes the sentence after "Table 7.". Output moved: `s-23-3-correct.html` (Rule 23.3's table quotes the card's line and the post, W5b's words from `s95.json`).
13. **Switch names (DR-383).** None needed today; the finding and the standby words are under "Words for".
14. **The legend lines (DR-378).** 20 lines in `PAGES[aid]['legend_lines']`, the six named plates' 13 and, on the main session's ruling on R1 (19:27 UTC), A32's, A33's and A37's 7 (Words for). Chapters 22 and 23's outputs keep their bytes until the kit and the design director's `legend()` print them (both generators rerun after each edit: 0 files differ).
15. **CD2-S1 and PR-S3 (DR-390).** `phase4_ch22_build.py`: `EXTRA_FILES['file_apps']` names `20261202_Substack-Post-First-Screen-1440x900.png` "A post’s first screen" and `20261202_Substack-Welcome-Page-1440x900.png` "Welcome page" in `s22_files()`; Rule 22.2's Wordmark row ends "…; Substack asks for 1,344 by 256 px or larger, a 21:4 shape, so a test upload to our publication decides whether this wider file stands". Output moved: `chapters/22-newsletter-and-email.json` (the row) and `s-22-files.html` (two labels).
16. **Version B's manifest notes (DR-390, DR-393).** Words under "Words for"; chapter 23's "waiting" note removed (routine call), which moved `s-23-files.html`.

**Bytes**, from my non-strict build into scratch at 19:22 UTC, against the page of record (`20261204_Build-Report-V17.json`). The kit's A21, A34, A36 and A38 plates are not rebuilt yet, so chapters 16 and 23 count my words alone: chapter 01 486,080 to 486,592; 05 248,141 to 248,527; 12 165,223 to 165,507; 16 285,534 to 285,936 (of 300,000); 19 162,301 to 162,398; 22 340,329 to 340,471 (of 386,000); 23 759,343 to 760,433 (of 875,000). Nothing was cut for a figure.

## Requests

- R-1 | Main session | DR-392 names "Rule 23.12’s sentence" and "its Signature row" for L8, and Rule 16.11's caption reads "Rule 23.12’s shared safe area". In chapter 23 the L8 sentence, the Signature row and the shared safe area are all Rule 23.11's; Rule 23.12 is the end frame. I placed DR-392's words in Rule 23.11 and wrote "Rule 23.11’s shared safe area" in chapter 16 (brief item 6 carries the same slip). Confirm, or tell me to write "23.12".
- R-2 | Design director | `s-23-13-failure` draws L8 at `top:1.25cqi`, y 24 on the 1,920 px frame; Rule 12.3 and Rule 23.11 now say from y 18 (0.9375cqi). Its `notes` and failure alt name L8 without a place, so only the drawing moves.
- R-3 | Design director | `s-16-10-correct`'s 0:50 cell now reads "Comment on the American Community Survey by January 4, 2027." (W1's notes asked you to check its width in the cell).
- R-4 | Engineer | Write A21's frames under "Contracts" when the drawings settle; item 5's alts and legend wait on them, and `phase4_ch16_build.py` comes back to me for that turn.

## Not fixed

| Code | Source | Where | What is wrong | Suggested fix | Why not made | Status |
|---|---|---|---|---|---|---|
| ED14d-1 | My read after DR-382 | `s-12-signature-correct` (`stage_b_identity_ch12.py`, Rule 12.3's plate) | The video cell, 480 by 270 px and tagged "A frame from an explainer video: L8 at 48 px wide in the top right corner", sets L8 at `top:24px`, so its ink runs y 24 to 41, inside the 13.5 px graphics-safe top that frame scales to; the rule now says wholly above it | Set L8 at `top:4.5px` (y 18 scaled by 0.25) and `right:24px`, or say the cell is not to scale | DR-382 names Rule 12.3's sentence and row only; the plate is approved chapter 12's | For the main session |
| ED14d-2 | My read after DR-382 | Rule 12.3's sentence, chapter 12 | "the graphics-safe area" is used without a definition in chapter 12; chapter 23's Rule 23.11 defines it (EBU R 95, 54 px from top and foot at 1,920 by 1,080) | Add "(Rule 23.11)" after "the graphics-safe area" | The sentence is board 2's, approved word for word | For the main session |
| ED14d-3 | My read after DR-373 | Rule 23.13's title, `R['23.13']['title']` | "Show a chart with its whole source line on screen, across the width the frame allows." no longer holds for the upright frame, which shows a short line | "Show a chart with its source line on screen, across the width the frame allows." | DR-373 names the rule sentence and the "Source line" row, not the title | For the main session |
| ED14d-4 | My read | Rule 16.10's storyboard (`R['16.10']`, the 1:00 end frame) and A38's end-frame alts (`PAGES['A38']['frames']['1920-end']` and `['1080-end']`, "at 1:00") | A38's end frame starts at 0:59 (its first cue, 59.0 s); the storyboard and both alts say 1:00 | "at 0:59" in A38's two alts; chapter 16 keeps "1:00" or says "0:59" | No answer names either; chapter 16 is approved | Open, low |
| ED14d-5 | My read after DR-382 | Rule 16.13's video card poster (`s-16-13-correct`, `.sx-l8{top:24px;right:24px}`) | The poster, a 16:9 stand-in for chapter 23's poster frame, signs L8 at 24 px from the top; if it counts as a landscape frame, Rule 12.3 now asks it wholly above the graphics-safe area | Decide whether a card's poster is a video frame; if so, set L8 by the rule | Approved chapter 16; no answer names it | Open, low |

## Tested

- Every generator I edited, run under the lock with `TMPDIR` in my scratch, and each run's moved files listed against a copy of `work/build/guide/` taken inside the lock just before it: chapter 16 (3 files: its JSON, `s-16-10-correct`, its manifest), chapter 22 (its JSON, `s-22-files`), chapter 23 (its JSON, its manifest, `s-23-3-correct`, `s-23-files`), and a second chapters 22 and 23 run after the legend lines (0 files differ). Each moved string read by script against the copy: only the strings named under "Done" changed.
- `git diff --stat` after the runs: the files above, my three generators and A01's spec; the other changes are the engineer's and the design director's. No stray files of mine in the repository.
- A38's cue list from `--page-words A38` against `dd4_files()`'s rules by script: 37 cues, 0 faults (1 to 7 s, 20 characters a second or fewer, one line of 34 or fewer, no overlap), last cue ending at 65.0 s.
- `--page-words A34`: the alt equals CB-M2's 734-character text by script. `--page-words A36`: the story alt holds the new sentence. `--page-words` for A23, A26, A28, A32, A33, A37, A39 and A41: the 20 legend lines as listed; the count of lines a view holds equals the count of notes its plate draws today (read from `plates/a32.json`, `a33.json` and `a37.json` for the three added views, and from contract L1's table for the rest).
- A01's alt: 483 characters, CB-S3's text exactly.
- A non-strict page build into my scratch, for the bytes above (exit 0; its warnings are the kit's stale plates from the engineer's and the chart kit's edits).
- A script sweep of every word I added in the generators and A01's spec: 0 em or en dashes, straight double quotes, filler words, corporate verbs, hedges, exclamation marks or "not".

## Not tested

- The kit's rebuilds of A21, A34, A36 and A38, and how the new words draw in them: the engineer's.
- The page in a browser: I opened none.
- The strict build: it fails today on the kit's stale plates, which only the engineer's rebuilds clear.
- How the label run and W1's line sound aloud, and their pace in a real voice.
- E4's verdict on the label run: the evidence reader's.
