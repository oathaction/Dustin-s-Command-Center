# Board builder notes: screens, and the board's script and page

Written December 9 and 10, 2026 (UTC) by the design director, acting as the screens builder (brief `20261209_Board-Brief.md`, sections 4 and 6; D5-18). The work ran past midnight UTC. Every file keeps the brief's 20261209 name.

Status: finished for this turn, 00:37 UTC on December 10. One fix turn follows the editor's and the creative director's reads.

- Scratch copy of the project: `/tmp/claude-0/s/609202627849/scratchpad/fe/sketch/screens/oath-and-action-v6-brand-guide/`
- Working folder (patches, capture configs, captures, manifest entries, the board's check files and its text for the editor): `/tmp/claude-0/s/609202627849/scratchpad/fe/sketch/screens/w/`

## 1. What I delivered

| File | What it is |
|---|---|
| `work/boards/fresh-eyes/sketches-screens.json` | The manifest: 23 sketches, 87 pictures, for B01 to B10, B15, B16, B21, B23 and B31 to B33 |
| `work/boards/fresh-eyes/img/20261209_B*.webp` (my 87) | Lossless WebP, captured at device scale 2 unless the entry says otherwise |
| `work/build/scripts/fresh-eyes/elevation_board_build.py` | The board's script |
| `work/boards/fresh-eyes/20261209_Fresh-Eyes-Elevation-Board.html` | The board: 636,137 bytes at 00:36 UTC, 294 pictures placed from the three manifests, 53 sketches, no labeled gap |
| This file | Notes |

## 2. Where I am

- 23:38 UTC, December 9: started. Read the role file, the brief, the report's sections 3, 5 and 8, every finding my sketches name, the kit's README and chat 16b's builder notes.
- 23:43 to 00:01 UTC: S1, S2, S5, S6, S7, S4 and S9 drawn, each written to `img/` and to the manifest as it was finished.
- 00:07 UTC, December 10: the board's script written and the page built. `--check` at 00:08 UTC passed.
- 00:09 UTC: read the report again after the creative director's read. B01 and B02 redrawn for it.
- About 00:13 UTC: the container restarted. Nothing on disk was lost.
- 00:18 UTC: the script updated for the report as it stands. `--check` passed.
- 00:20 to 00:33 UTC: the coordinator's list, items 2 to 9: the card with B05, B23 and C1; B01's four screens; B06 and B07; B31 and B32; B03; B10 at 1,440 px; B15, B33 and B21; B04.
- 00:33 UTC: `--check` on the board with all three manifests passed.
- 00:36 UTC: the last build, with six scores kept on one line and space under the reply card. `--check` on it: axe 0 violations at 1,440, 390 and 360 px in the light and the dark theme; sideways scroll 0; 376 of 376 in-page links resolving; 294 of 294 pictures loaded; none drawn larger than its stated size. The page is 636,137 bytes.

## 3. What I drew, and how

Every proposal is a studio sketch. Nothing in the repository's guide, kit, specs or exports changed. Each sketch's own `how_made` and `fits` lines in the manifest carry the detail; this table is the summary.

| Sketch | Decision | How it was made | Did the kit check it? |
|---|---|---|---|
| S1 | B01, B02 | The kit's `web-site.mjs` changed in scratch behind a switch (`OA_FE_S1`, `OA_FE_B02=compact` or `footer`); A06 built by the kit's command | Yes, no fault, in both options. The kit's theme check presses the switch where each option draws it |
| S2 | B05 | `social-post.mjs` and `social.mjs` changed in scratch behind `OA_FE_B05`; A33 and A35 built | Yes, 0 faults |
| S2 with S3 | B05, B23, C1 | The same renderer with `OA_FE_B23` and `OA_FE_C1`, the identity builder's proposed smooth lockmark copied into scratch | X and Threads cards 0 faults. The LinkedIn card faults (section 4) |
| S3 | B23 | The figure by `OA_FE_B23`. The chart card by a change to chart S95's spec in scratch, drawn by the chart kit, placed by A34 | Yes, 0 faults |
| S4 | B06, B07 | The kit's own pages for A39 and A38, with the wordmark and the line added by script in the browser before the capture | No. The renderer was not changed |
| S5 | B08 | `social.mjs` behind `OA_FE_B08`; A35 built | Yes alone. With B05 on the same slide the kit stops it (section 4) |
| S6 | B10 | `atlas-page.mjs` and chapter 21's words changed in scratch behind `OA_FE_B10`, `OA_FE_B10_SPLIT` and `OA_FE_B10_ALL`; A11 built | Yes, no fault |
| S7 | B16 | Chapter 21's words behind `OA_FE_B16` (1, 2 or 3 for Policy's three lines); A11 built for each | Yes, no fault |
| S8 | B03 | `web-site.mjs` given one new page kind, "about", and a content file of its own (A90) with a words file | Yes, no fault |
| S9 | B09 | `web-site.mjs` behind `OA_FE_B09`; A07 and A08 built | Yes, no fault |
| S10 | B21 | Chart S25's spec changed in scratch; drawn by the chart kit at 390 px | Yes, 0 faults before and after |
| S11 | B32 | The kit's own wide chart frame page (A38), the question added by script | No |
| S11 | B31 | Hand-drawn HTML from Rule 17.6's code set (`s-17-hinge-correct`): each track paused at 0, 200, 360, 520 and 680 ms by the browser's animation clock | No kit applies |
| S12 | B15, B33 | Hand-drawn HTML: the guide's own cover, masthead and colophon markup and style, lifted from the strict build into a light page, then changed by script | No. The guide's generator was not changed |
| Extra | B04 | The kit's own X profile page (A30), the bio's sentences swapped by script | No |

With every switch off, the scratch kit writes today's exports byte for byte: checked for A06, A07, A08, A11, A33, A35 and chart card S95 against `work/build/exports/phase-4/`.

To run the scratch kit I copied three things into the scratch copy that the main session's copy lacked: `work/handoffs/phase-4/`, `work/boards/phase-2/atlas-editorial/` with `maps/20261028_Maps-Model-Data.json`, and `work/handoffs/phase-3/20261111_Palette-Proposal.json`. Chapters 21 and 23's generators read them.

## 4. Each place a proposal did not fit as specified

| Decision | What did not fit | What I drew |
|---|---|---|
| B01 | Two of the four pillar lines take two lines in a 322 px cell at 1,440 px | The band 148 px tall where today's is 112. The Act card's link falls from 750 px to 815 px of the 900 px screen |
| B02 | At 1,024 px the compact Theme control joins a full row, and "Who Do They Answer To?" breaks onto two lines | Drawn as it falls; said in `fits` |
| B05 | FE9-01's 36 px cap height draws the wordmark 352 px wide, 117 px in a 360 px feed, under L1's minimum | FE1-02's 456 px, which draws 152 px in that feed |
| B05 with B08 | Both on the carousel's last slide: the kit stops it, Rule 05.1, Newsprint 59.4 percent, under the 60 percent floor | B08 alone, and the pair as a second picture labeled as stopped |
| B06 | FE9-05's 72 px cap height draws 15.8 px tall on a 390 px phone, under L1's 16 px. The creative director's "80 px cap height, 760 px wide" holds two measures: at an 80 px cap height the display master is 783 px wide | The 80 px cap height, 783 px wide. No workable size holds the minimum in the 168 px suggested column, and the card says so |
| B07 | At 36 px the line takes two lines. Under today's step the words need 696 px and the frame's zone for words is 624 px (y 288 to 912): the tagline ends 33 px inside the band. At the finding's 30 px the tagline still ends 28 px past the zone | The nearest thing that fits: the step at 72 px in place of 82.5 px. The as-given frame stands beside it |
| B09 | On a phone the "In short" block moves the page's first ask from 1,516 px to 1,763 px, against B09's own aim | Drawn as specified; said in `fits` |
| B10 | FE12-04's four sentences put the first question at 767 px of a 780 px screen. The answer opens under all sixteen questions, 1,415 px below the question pressed on a phone. "Beside the drawing from 64em" cannot hold at 1,440 px: the drawing is authored 1,312 px wide | Two sentences before the questions and the counts at the head of the drawing, which puts the first question at 631 px. At 1,440 px, the questions above the drawing |
| B15 | With the beak inside, the crop can take only B's foot, so B sits at the cover's foot and 78 px of it shows on a 1,440 by 900 px first screen | Drawn so: 37.1 percent of its ink outside the frame, the beak whole |
| B21 | FE5-02's cut title for S25 runs 21 words, one over the report's limit of 20 | Drawn as given; said in `fits` |
| B23 | On the LinkedIn card "$1,384.1 million" at the 106 px floor is 1,024 px wide, 72 px past the live box. The report now writes it "$1.38 billion" | Not drawn. The X and Threads cards hold 240 px |

## 5. What the creative director's column asks for that I did not draw

One line each, for the report's Not tested.

- B01: nothing left out. All four screens are drawn with their bottom edge.
- B02: the pillar link's hover and focus states.
- B04: the bio's two orders on Instagram and on Threads. X alone is drawn.
- B05: a middle slide of a series (it keeps today's drawing, the lockmark alone); the story frame; the band's two reds beside lockup L3.
- B06: the upright end frame with its safe areas drawn; the host's plate on three lines.
- B07: the wide end frame's line at 40 px.
- B08: the X thread's last post with its character count; LinkedIn's page 6; TikTok's photo 5. Slide 6 alone is drawn.
- B09: the phone link from the first ask to the steps; the calendar file's name and size.
- B10: the questions beside the drawing from 64em; both forms of Rule 21.1's locator under 48em.
- B15: the writer's route; chapter 01's new opening order.
- B16: the seven questions as a set at 390 px.
- B21: the rule row's words, the rule for a difference between rounded amounts, the title guard's list.
- B31: the lever's two orders; the two players.
- B32: the chart's build with the voice; one pace and one caption length; the storyboard in the kit's scheme; clean frames and overlays.
- B33: the field in the phone menu; the results list; the folded frames.

## 6. The board

`python3 -I work/build/scripts/fresh-eyes/elevation_board_build.py [--check]`, from the project folder.

- It imports `gate4_build.py` for its Markdown reader, its table stacking, its host wrapper and its browser check, and through it board 2's CSS, theme script and token reader. It sets `sys.dont_write_bytecode`, so the import leaves no file behind.
- On every build it reads the report, the synthesis map, the three manifests and, when it exists, the creative director's scores file. None of the report's words is in the script. Decisions come from the report's package B and package C tables, so B35 to B39 and C6 appeared with no change to the script.
- From the reply line it works out how each decision stands: taken as recommended, named apart (B20), or left out. A left-out decision whose recommendation cell opens with "No" is tagged "Not recommended" (B36); any other is tagged "Left out of the reply line" (B34). Both stand in a box of their own in panel 1 and carry a dashed rule on their cards.
- B20's card prints its courses from section 8 and no recommendation line.
- The scorecard compares the creative director's file with the report's own forecast column. Where every matched row holds the same six figures it prints the table once and says so; where they differ it adds a column.
- A decision with no sketch whose slice a builder owes draws a labeled gap. A decision no builder was asked to draw says "Listed, not drawn".
- A missing manifest, a manifest that is not valid JSON at that instant, or a missing picture draws a labeled gap and never stops the build.
- It writes one file, the page. It never writes, moves or removes a picture: the three builders own `img/`.
- `--check` asks the browser gate first, wraps a copy as the host wraps it, runs axe at 1,440, 390 and 360 px in both themes, and checks sideways scroll, in-page links and pictures. Its results go into the page's last panel on a second build.
- The board's text for the editor: `/tmp/claude-0/s/609202627849/scratchpad/fe/sketch/screens/w/board/20261209_Elevation-Board-Text.md`. Board-written lines take the editor's words through the script's `EDITOR` dict by key. A line from the report is fixed in the report, and a sketch's words in its builder's manifest.

## 7. Routine calls

- D5-xxx | Each proposal sits behind an environment switch in the scratch kit | One scratch kit then draws today's export byte for byte and each proposal alone, so a sketch shows one decision at a time
- D5-xxx | S1's take-part mark in the step line is in ink | The report's B01 row after the creative director's read: the Act card's red stays the screen's one red
- D5-xxx | B02 is drawn as two options, the compact control first | The report now recommends the control in the masthead and asks for the footer group as the second drawing
- D5-xxx | The Track card's short source line is the studio's cut from runs of today's line, marked for the research lead | Rule 23.2 asks that each phrase be a run of the whole line; which runs stay is the research lead's call
- D5-xxx | B05's wordmark is 456 px wide, FE1-02's measure | FE9-01's 36 px cap height falls under L1's minimum in a 360 px feed
- D5-xxx | The carousel's step is FE1-03's sentence | It is built from facts the cards already print; FE9-02's sentence is marked for the research lead
- D5-xxx | B10's phone sketch leads with the nearest thing that fits, and shows the as-written intro as a second picture | The brief asks for the nearest fit where a measure fails, and for the failure to be shown
- D5-xxx | B16's three options differ only in Policy's line, so the options are crops of the Policy box | Wealth and Voice carry the same words in all three reviews
- D5-xxx | The About page keeps today's masthead, with its theme row | The sketch then stands apart from B02
- D5-xxx | S10 draws chart S25 | The findings give S25 both its cut title and its measure line; for S16 they give the title alone
- D5-xxx | B31 is drawn as five stills at 0, 200, 360, 520 and 680 ms | The report and the creative director ask for five; the brief's six came first
- D5-xxx | In the proposed hinge order the words are hidden until 360 ms | The finding says the ampersand "holds alone"
- D5-xxx | S12 is a light page of the guide's own markup and style | The brief asks for HTML over today's first screen; the pack's capture was at device scale 1, and the lifted markup draws at 2
- D5-xxx | B01's first screens are captured 48 px taller than the screen, with a dashed line at its bottom edge | The creative director asked for the bottom of each screen drawn
- D5-xxx | The board pairs today's and the proposed pictures by their order in the manifest, and lets a pair wrap | Two 1,080 px cards cannot stand side by side in a 1,440 px window at true size
- D5-xxx | The board's move blocks show the first pair of each sketch and link to its card for the rest | Every picture twice would double the page's length
- D5-xxx | The board's text check holds the board's own lines to the banned-word list and only reports such words in the report's and the builders' lines | The script cannot change words it reads

## 8. Tested

- The scratch kit with every switch off against the repository's exports: A06, A07, A08, A11, A33, A35 and S95's card, byte for byte.
- Each kit-built sketch by the kit's own command, with its checks: results in section 3.
- Tab stops to the theme switch at 1,440 px, counted by script on the exported pages: 10 today, 10 for the compact control, 36 of 36 for the footer group.
- The share of ampersand B's ink outside the cover's frame: 37.1 percent, counted in pixels on a canvas.
- The hinge stills' transforms at each time, read back from the browser: both orders end on the identity at 680 ms.
- The manifest: every picture exists and matches its stated pixels; no em or en dash in any line (`addsketch.py`).
- The board's text check at each build: 0 dashes, 0 banned words in the board's own lines, 0 straight quotes, every picture with an alt of 12 characters or more and its size set, no heading skips, no duplicate ids, every in-page link resolving.
- The board's `--check` at 00:36 UTC, on the last build: axe 0 at 1,440, 390 and 360 px in light and dark on the wrapped copy; sideways scroll 0; 376 of 376 in-page links; 294 of 294 pictures loaded; 0 drawn larger than their stated size. At 1,440 px, 48 pictures as wide as the window draw at the column's width.
- A look by eye at the board at 1,440 px (what you decide, the set-apart boxes, B05, B10, B36, the scorecard) and at 390 px (what you decide, B02, B05).

## 9. Not tested

- The board in Safari, Firefox or a screen reader, at 1,024 px, or inside the host's real wrapper.
- The sketches drawn by script over a kit page (B04, B06, B07, B32) and by hand (B15, B31, B33): no kit check read them.
- The B23 fitting rule: the figure's size is set by an estimate of 0.6 em a character.
- Any fact in a proposed line. Each line the findings mark for the research lead carries "Fact to be confirmed by the research lead" in its caption.
- Motion: the hinge is shown as stills, and nobody has seen either order play.
- Dark-theme and 360 px captures of any sketch.
- Everything in section 5.

## 10. Requests

- To the main session: after any change to the report or a manifest, run the script again; `--check` needs the browser gate. The scratch kit's patches are in `w/patches/` (`s1_home.py`, `s1_drive.py`, `s1_switch.py`, `s1_rev.py`, `s2_cards.py`, `s6_atlas.py`, `s8_about.py`, `s9_act.py`), in the order they were run. They are sketches, and the apply pass should write each change afresh in its renderer.
- To the editor: words for a sketch go to its manifest entry (`title`, `caption`, `alt`, `fits`, `how_made`); words for the board's own lines go to the keys listed at the end of the text dump.
- To the identity builder: B05's combined card reads your `20261209_Lockmark-Smooth-Display-Proposed.svg` as it stood at 00:20 UTC. If that master changes, the card needs one rebuild.

## 11. Change log

**Created in the repository**
- `work/boards/fresh-eyes/sketches-screens.json`
- `work/boards/fresh-eyes/img/`: 87 pictures named `20261209_B01-…` to `20261209_B33-…` (the screens builder's; the print and identity builders wrote the folder's other files)
- `work/boards/fresh-eyes/20261209_Fresh-Eyes-Elevation-Board.html`
- `work/build/scripts/fresh-eyes/elevation_board_build.py`
- `work/handoffs/fresh-eyes/20261209_Board-Builder-Screens-Notes.md` (this file)

**Modified in the repository**
- Nothing else. Two bytecode files my first probe wrote in `work/build/scripts/phase-4/__pycache__/` (ignored by git) were removed at once, and the script now writes none.

**In scratch only**
- The scratch copy's `web-site.mjs`, `oa-app.mjs`, `social-post.mjs`, `social.mjs`, `atlas-page.mjs`, `phase4_ch21_build.py`, and the specs of charts S95 and S25; the copied handoffs and boards named in section 3; `w/` with its patches, pages, captures and entries.

No git command was run.
