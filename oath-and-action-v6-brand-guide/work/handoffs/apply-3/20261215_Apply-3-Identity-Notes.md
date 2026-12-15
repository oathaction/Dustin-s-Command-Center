# Apply 3: the identity designer's notes

Oath & Action Brand Guide, Edition 06. December 15, 2026. Written by IDN, the identity designer of Apply 3, working under the design director's role file. Scratch: `/tmp/claude-0/s/631483370166/scratchpad/a3/IDN/`.

The locked identity stays in force. I write nothing under `work/build/assets/`. Every drawing below is a candidate in `work/boards/apply-3/candidate-masters/`, titled as a proposal.

## Status

- Started 21:04 UTC. Read the brief whole, the role file, the findings for C1 to C6, B35 and B30, the creative director's rulings, DR-466, DR-467 and DR-330, and the identity builder's notes.
- 21:05 UTC: "Specs" first written, from the findings and the files on disk. Rows marked "to confirm" are confirmed or corrected as each candidate is drawn.
- 21:13 UTC: the main session's message read. The accessibility lead's rulings R11 to R14 read. The C6 card carries a second, separate ask by name (a B under large-scale size takes the headline's ink on every ground).
- 21:27 UTC: every candidate drawn by script and measured: C4 (13 files), C1 (6), C2 (12), C5 (2), C3 (14), B35 (8 fits in two editions, 2 small fits, Search). 66 files in `work/boards/apply-3/candidate-masters/`, measures in its `measures/` folder. Next: the proofs at actual sizes, then the real places, the landing list and the board.
- **22:27 UTC, for the main session at once, the wordmark between 1x and 2x (your ruling of 22:25 UTC).** I drew the display master at 16 and 24 px tall beside the pixel masters on captures at 1.25 and 1.5 device pixels to a CSS pixel (`S/a3/IDN/cap/b30-np-d-125x.png`, `-15x.png`; the board's B30 card will hold them). **At 24 px tall the display master holds at both.** **At 16 px tall it is marginal at both, and I would not call it a pass:** the word reads, but the gap from C to T is 0.59 CSS px, which is 0.73 device pixels at 1.25 and 0.89 at 1.5, so it draws as a gray seam and never as clear ground, and T, I, O and N stand 1.2 to 1.7 device pixels apart. At 2x that gap is 1.18 device pixels and holds. The pixel masters at 1.25 and 1.5 keep 3 px gaps and blur their stems, since no stem lands on whole device pixels there. My recommendation: at 24 px tall, the display master on every screen over 1x, as you ruled; at 16 px tall, the display master from 2x and the 16 px master under 2x, or accept the seam. It is your ruling to change or keep; the board shows both so Dustin can see it.

## Specs

The list of candidates. Each is drawn by a script kept in `work/build/scripts/apply/apply3_identity_*.py`, and written to `work/boards/apply-3/candidate-masters/20261215_<Name>-Candidate.svg`. "Replaces in use" means the file the build reads today; that file stays on disk as the record, as the October and November masters did (DR-181's form). "New" means the build has no such file today.

### C1, the lockmark's two smooth masters

| Candidate | What it is | Replaces in use, or adds |
|---|---|---|
| `Lockmark-Smooth-Display-Candidate.svg` | Field 48 units; node centers at 4.5, 23.5 and 42.5; nodes of radius 3.5; a lever of radius 4.5; links 1 unit wide, drawn as filled bars | New. Takes the place of `lockmark/20261107_Lockmark-Display-Master.svg` (the fifth edition's drawing, which retires from use) at 49 px and up on a 1x screen, and of `lockmark/20261109_Lockmark-48px-Master-Outline.svg` at 48 px on denser screens, at the 96 px sign-off and in print from 0.50 in |
| `Lockmark-Smooth-Small-Candidate.svg` | Field 24 units; centers at 3.5, 11.5 and 19.5; nodes of radius 2.5; a lever of radius 3.5; links 1 unit wide | New. Takes the place of `lockmark/20261109_Lockmark-24px-Master-Outline.svg` from 24 to 47 px on denser screens and in print from 0.25 in |
| `Lockmark-Smooth-Display-Prussian-White-Candidate.svg`, `Lockmark-Smooth-Small-Prussian-White-Candidate.svg` | The two above, all White, as the Prussian files are made | New, in `prussian/` |
| `L3-Horizontal-Print-Candidate.svg` and its Prussian White twin | Today's L3 print lockup with the smooth display lockmark in the lockmark's place, same box, same proportion (48/22 cap heights) | Replaces in use `lockups/20261110_L3-Horizontal-Print-Master.svg` and `prussian/20261110_L3-Horizontal-Print-Master-Prussian-White.svg` |
| No file | Page 20's closing strip and L6's lockmark are placements of the smooth display master; L6's file is in C3 | The renderer's placement changes; see "Contracts" |

Kept as they are: `20261028_Lockmark-16px-Master.svg` from 16 to 23 px on every screen (the creative director's ruling, DR-467); the 24 px and 48 px pixel masters on 1x screens at 24 to 47 px and at 48 px.

### C2, the wordmark's 16 px and 24 px masters

| Candidate | What it is | Replaces in use |
|---|---|---|
| `Wordmark-16px-Candidate.svg` | 152 by 16 px. Each repeated letter one drawing; every stem and bar on whole pixels | `wordmark/20261028_Wordmark-16px-Master.svg` |
| `Wordmark-24px-Candidate.svg` | 221 by 24 px. The same, with my own placing of A, the bars, I and N, looked at before measuring | `wordmark/20261028_Wordmark-24px-Master.svg` |
| `Wordmark-16px-Prussian-White-Candidate.svg`, `Wordmark-24px-Prussian-White-Candidate.svg` | All White | `prussian/20261028_Wordmark-16px-Master-Prussian-White.svg`, `prussian/20261028_Wordmark-24px-Master-Prussian-White.svg` |
| `S1-Stacked-16px-Candidate.svg`, `S1-Stacked-24px-Candidate.svg`, each with a Charcoal and a Prussian White twin | S1's two small masters, cut again from the two new wordmarks | `lockups/20261107_S1-Stacked-Master-16px.svg`, `-16px-Charcoal.svg`, `-24px.svg`, `-24px-Charcoal.svg`, and `prussian/20261107_S1-Stacked-Master-16px-Prussian-White.svg`, `-24px-Prussian-White.svg` |
| `L3-Horizontal-Masthead-Candidate.svg` and its Prussian White twin | The 282 by 48 px masthead: the new 24 px wordmark, 13 px, the lockmark's 48 px pixel master, unchanged | `lockups/20261110_L3-Horizontal-Master.svg`, `prussian/20261110_L3-Horizontal-Master-Prussian-White.svg` |

Not in C2: the condensed wordmark's 16 px and 24 px masters. FE2-04 does not name them. See "Not made".

### C3, master files for L4 to L7

| Candidate | What it is | Adds |
|---|---|---|
| `L4-Monogram-And-Tagline-Candidate.svg` | Ampersand B and the tagline as outlines, on Rule 03.2's layout | New, in `lockups/` |
| `L5-Wordmark-And-Tagline-Candidate.svg` | The wordmark's display master and the tagline as outlines | New |
| `L6-Editorial-Signature-Candidate.svg` | The wordmark, the tagline and the smooth display lockmark | New |
| `L7-Section-Masthead-Explain-Candidate.svg`, `-Track-`, `-Connect-`, `-Act-` | The wordmark, a hairline and the pillar's word as outlines | New, four files |
| A Prussian White twin of each of the seven | All White | New, in `prussian/` |

### C4, ampersand B's inner edge

One change to one path: the two curves on the arm's inner edge become one straight segment. The edge moves 0.127 units of B's 100 at most. Candidates: `Amp-B-Display-Candidate.svg`, and one candidate for every master that carries the same outline. The list of files is found by script and stands under "Contracts"; from the files' names I expect the wordmark's display master, S1's display master with its Charcoal twin, L8, L3's October and print masters, the badge's display master, the hinge diagram's display and compact masters, and their Prussian copies (to confirm by script).

### C5, the hinge diagram's second word

| Candidate | What it is | Replaces in use |
|---|---|---|
| `Hinge-Diagram-V2-Display-Candidate.svg` | The display master with IMPROVE outlined in IMPACT's place, set as the generator sets its labels; with C4's edge | `hinge/20261028_Hinge-Diagram-V2-Display-Master.svg` |
| `Hinge-Diagram-V2-Display-Prussian-White-Candidate.svg` | All White | `prussian/20261028_Hinge-Diagram-V2-Display-Master-Prussian-White.svg` |
| `Hinge-Diagram-V2-Display-Condensed-Candidate.svg` and its Prussian twin, if the condensed copy carries labels (to confirm) | The same word in the condensed copy | `hinge/20261028_Hinge-Diagram-V2-Display-Condensed-Master.svg` and its Prussian twin |

The compact masters carry no labels and take C4's edge alone.

### C6, the keyline's floor

No master changes. A proof only: a hinge headline at 26 px, today and proposed, at true size, twice and eight times, with the title and section styles beside it, and the same headline on White and on Charcoal.

### B35, the icons at their sizes

| Candidate | What it is | Replaces in use, or adds |
|---|---|---|
| `Pillar-Icon-CL-019-Explain-48px-Fit-Candidate.svg`, `-CL-020-Track-`, `-CL-021-Connect-`, `-CL-022-Act-` | Four pixel fits on the 48 px grid with a 2 px line, for 1x screens. Act at today's size. No shape changes | New, in `pillar-icons/svg/`, each in the two editions the 16 and 24 px fits have (Black, Red-Black) |
| `Civic-Line-CL-032-Local-Reporting-24px-Fit-Candidate.svg` | The picture block opened to an outline; the second sheet's edge dropped | `civic-line-v6/fit-24/20261111_Civic-Line-CL-032-Local-Reporting-24px-Fit-Black.svg` |
| `Civic-Line-CL-039-Feed-Ranking-24px-Fit-Candidate.svg` | Each card's short line dropped | `civic-line-v6/fit-24/20261111_Civic-Line-CL-039-Feed-Ranking-24px-Fit-Black.svg` |
| `Utility-Search-24px-Candidate.svg` | The ring at radius 7.5 about 10.5, 10.5; the handle from 16, 16 | `utility/svg-24/20261110_Utility-Search-24px.svg` |
| No file | The master's line at 5.33 units from 2x at 48 px; the 24 px symbols' line at 4.3 units from 2x, Market Power (CL-051) on today's line | Stroke rules in the shell; see "Contracts" |

## Contracts

The landing list, for EI and EV in stage 2 and EP for the print renderers. Nothing here lands before the main session writes "identity answer logged", and only the decisions Dustin confirms by name land.

**The tool.** `work/build/scripts/apply/apply3_identity_land.py` holds the map of all 58 candidates, and writes it as `work/boards/apply-3/candidate-masters/20261215_Landing-Map.json` (candidate, decision, the asset path it becomes, the file in use it replaces). To land: `python3 -I work/build/scripts/apply/apply3_identity_land.py --root <the project folder> --mode land --date <YYYYMMDD of the landing day> --only <C1,C2,...>`. It writes each candidate to a new dated name with the proposal sentence out of its title, and refuses to write over a file. Every file in use today stays on disk as the record, as the October and November masters did (DR-181's form). The paths below carry 20261215; on a later day the date in each new name follows `--date`.

**Candidates that carry two decisions.** L3's print lockup carries C1 and C4. The hinge diagram's display master carries C5 and C4. The seven lockup files of C3 carry C4's edge, and L6 carries C1's lockmark. If Dustin refuses C4 or C1, rerun `apply3_identity_c1.py`, `apply3_identity_c3.py` and `apply3_identity_c5.py` with `--without-c4` or `--without-c1` before landing; each script's first lines say how.

**Live readers and records.** "Reads it" below lists the files the build runs today: the identity library, the chapter generators, `guide_build.py`, the kit's renderers and the phase 4 chapter builders. The board scripts of earlier chats (`p2_*.py`, `board6_*.py`, `stage_a_identity_s1.py`, `stage_a_identity_proofs.py`, `stage_c_identity_round*.py`, `promotion_*.py`, `maker_i_round4_derive.py`, `board_3_build.py`) also name these files; they drew boards that are closed, and they keep the old names so a rerun keeps its record.

### C1, the lockmark

| Candidate | Becomes | Takes the place, in use, of |
|---|---|---|
| `Lockmark-Smooth-Display-Candidate.svg` | `work/build/assets/identity/lockmark/20261215_Lockmark-Smooth-Display-Master.svg` | `lockmark/20261107_Lockmark-Display-Master.svg` everywhere; `lockmark/20261109_Lockmark-48px-Master-Outline.svg` at 48 px on a denser screen, at the 96 px sign-off and in print from 0.50 in |
| `Lockmark-Smooth-Small-Candidate.svg` | `.../lockmark/20261215_Lockmark-Smooth-Small-Master.svg` | `lockmark/20261109_Lockmark-24px-Master-Outline.svg` from 24 to 47 px on a denser screen and in print from 0.25 in |
| The two Prussian White twins | `.../prussian/20261215_Lockmark-Smooth-Display-Master-Prussian-White.svg`, `.../prussian/20261215_Lockmark-Smooth-Small-Master-Prussian-White.svg` | `prussian/20261107_Lockmark-Display-Master-Prussian-White.svg`, and the two Outline twins on the same terms |
| `L3-Horizontal-Print-Candidate.svg` and its twin | `.../lockups/20261215_L3-Horizontal-Print-Master.svg`, `.../prussian/20261215_L3-Horizontal-Print-Master-Prussian-White.svg` | `lockups/20261110_L3-Horizontal-Print-Master.svg` and its twin, everywhere |

The ranges after a yes. On a 1x screen: the 16 px master from 16 to 23 px, the 24 px master from 24 to 47 px, the 48 px master at 48 px, the smooth display master from 49 px. On a screen of 1.5 device pixels to the CSS pixel or more: the 16 px master from 16 to 23 px, the smooth small master from 24 to 47 px, the smooth display master from 48 px. In print: the smooth small master from 0.25 in, the smooth display master from 0.50 in. A raster export made at twice size, such as an email image or a slide's picture, counts as a denser screen. A social card's 96 px sign-off takes the smooth display master.

| Reads it | Line | What changes |
|---|---|---|
| `scripts/phase-2/stage_a_identity_lib.py` | 287 to 293, 395 to 402 | `LOCK["display"]` names the smooth display master; a new key for the smooth small master; `lockmark()` takes the screen (1x, denser, print) and `sign_off("social")` draws the smooth display master at 96 px. `figures()` warns until the feed test is run again on the new sign-off (`promotion_c_identity.py feed`), so run it, and Rule 08.2's figures follow |
| `scripts/phase-2/stage_a_identity_lib.py` | 312 to 314 | `L3["print"]` names the new print lockup |
| `scripts/phase-2/stage_a_identity_s03.py` | 122 to 143 | `l6()` draws its lockmark with `lockmark(148 * k, ...)`: after the table changes it draws the smooth display master in the same 148 unit box. Or it places L6's file (C3) |
| `scripts/phase-2/stage_a_identity_s08.py` | 53 to 73, 88, 127 to 166, 195 | The opener and Rule 08.1's and 08.2's plates: the construction and the 120 px drawing from the smooth display master; the masters row gains the two smooth masters; the sign-off on the card |
| `scripts/phase-2/guide_build.py` | 2871 to 2875 | `LOCKMARK_24`, the shell's sign mark at 24 px: a second drawing from the smooth small master behind `@media (min-resolution: 1.5dppx)`, each `aria-hidden` as today |
| `app-kit/renderers/social-post.mjs` 10 and 47, `share-image.mjs` 20, 38 and 86, `social.mjs` 28 and 38 | | `LOCK48` at 96 px becomes the smooth display master. Take `shape-rendering="crispEdges"` off the sign-off, or the circles draw with steps. `data-oa-sign-off="lockmark-48-at-96"` names the old form; `lib.mjs` line 103 is the one reader of that attribute |
| `app-kit/renderers/slide-deck.mjs` | 47, 152, 157 | `LOCK48` at 48 px in a picture made at twice size: the smooth display master |
| `app-kit/renderers/print-piece.mjs` | 38, 269, 432; 544, 557 | `LOCK24` at 18 pt: the smooth small master. `LOCK48P` at 36 pt: the smooth display master |
| `app-kit/renderers/report-page.mjs` | 38, 231; 1165, 1197; 39 | `LOCK24` at 18 pt in the page head: the smooth small master. `LOCKD` on page 20's strip, in its 93.45 unit box: the smooth display master, the box unchanged. `L3P` on the cover: the new print lockup |
| `app-kit/renderers/email.mjs` | 22, 223, 224, 228, 229, 278, 279 | `LOCK24` drawn as a 48 by 48 px picture: the smooth small master, without `crispEdges` |
| `app-kit/renderers/web-page.mjs` 15 and 186, `web-site.mjs` 29 and 662 | | `LOCK24` at 24 px in the footer: the 24 px master on a 1x screen and the smooth small master behind `@media (min-resolution: 1.5dppx)`, one shown at a time (the accessibility lead's R11 form) |
| `app-kit/renderers/web-site.mjs` | 30, 827 | `LOCKD` at 96 px: the smooth display master |
| `app-kit/renderers/substack.mjs` 25 and 49; `print-piece.mjs` 447; `scripts/phase-4/phase4_ch22_build.py` 1197 | | `L3P`: the new print lockup |
| `scripts/phase-4/phase4_ch20_build.py` 1361 to 1363, `phase4_ch23_build.py` 2436 | | The plates that draw the kit's footers and sign-offs follow the kit |
| `assets/identity/20261028_Identity-Minimum-Sizes.json` | | Its lockmark and L3 rows list the files; `stage_a_identity_s1.py` wrote it, so change the rows by hand or through that script's table |

Rule rows whose words or figures change (ED's words; the figures are mine):

- Rule 08.1's rule text, its why, its correct caption, its Files line and its builders line. FE2-02's sentence replaces "It has four masters". Figures: node diameter over the distance between node centers is 0.368 in the smooth display master (7 over 19) and 0.625 in the smooth small master (5 over 8), the 48 px and 24 px masters' own. Nodes 7 units and lever 9 units on a field of 48; nodes 5 and lever 7 on a field of 24; links 1 unit. The why's sentence "At 48 px the display master covers 15 percent of its field with ink" describes the retiring drawing.
- Rule 08.2's "Sign-off" row: "the 48 px master drawn at exactly twice its size, so every node, every link and the lever land on whole pixels" becomes the smooth display master at 96 px. Its Files line. Its feed figures, after the feed test is run again.
- Rule 08.3's "Geometry" row: "from each of the four masters" and "The 16, 24 and 48 px masters draw the nodes and the lever heavier than the display master, so only the weight changes" no longer hold. After C1 the weights are two, small and display.
- Rule 03.4's builders line where it gives the lockmark's ranges; Rule 03.6's rule text and Files line where they name the 48 px master and the print lockup; Rule 03.2's Files line (the print lockup).

### C2, the wordmark's small masters

| Candidate | Becomes | Replaces in use |
|---|---|---|
| `Wordmark-16px-Candidate.svg`, `Wordmark-24px-Candidate.svg` | `.../wordmark/20261215_Wordmark-16px-Master.svg`, `.../wordmark/20261215_Wordmark-24px-Master.svg` | `wordmark/20261028_Wordmark-16px-Master.svg`, `wordmark/20261028_Wordmark-24px-Master.svg` |
| Their Prussian White twins | `.../prussian/20261215_Wordmark-16px-Master-Prussian-White.svg`, `...-24px-...` | `prussian/20261028_Wordmark-16px-Master-Prussian-White.svg`, `...-24px-...` |
| `S1-Stacked-16px-Candidate.svg`, `S1-Stacked-24px-Candidate.svg`, each with `-Charcoal` and `-Prussian-White` | `.../lockups/20261215_S1-Stacked-Master-16px.svg`, `...-16px-Charcoal.svg`, `...-24px.svg`, `...-24px-Charcoal.svg`; `.../prussian/20261215_S1-Stacked-Master-16px-Prussian-White.svg`, `...-24px-...` | The six files of the same names dated 20261107 |
| `L3-Horizontal-Masthead-Candidate.svg` and its twin | `.../lockups/20261215_L3-Horizontal-Master.svg`, `.../prussian/20261215_L3-Horizontal-Master-Prussian-White.svg` | `lockups/20261110_L3-Horizontal-Master.svg` and its twin |

Boxes, capitals and ranges do not change: 152 by 16 px with 14 px capitals, 221 by 24 px with 22 px capitals, S1 at 79 by 33 px and 115 by 50 px, the masthead at 282 by 48 px. So `WM_W`, `S1_BOX` and every placed size stand.

| Reads it | Line | What changes |
|---|---|---|
| `scripts/phase-2/stage_a_identity_lib.py` | 278 to 279 (`WM`), 322 to 323 (`S1`), 313 (`L3["masthead"]`) | The new file names |
| `scripts/phase-2/guide_build.py` | 81, 82 | `WORDMARK_24`, `WORDMARK_16`, the shell's masthead |
| `scripts/phase-2/guide_editor_common.py`, `stage_a_systems_ch05.py`, `stage_a_systems_ch06.py`, `stage_a_identity_s03.py` 69, 319, 551, 557, `stage_a_identity_s08.py` 195 | | Each names a small wordmark master or the masthead master by file. Chapters 05 and 06 rebuild through the systems chain, which nobody runs before stage 3: until then their plates hold today's inlined drawing |
| `app-kit/renderers/web-page.mjs`, `substack.mjs` 24 | | `WM24` |
| `app-kit/renderers/email.mjs` 21, 222, 277; `web-site.mjs` 28 | | `L3M` and `L3`, the masthead master |
| `scripts/phase-4/phase4_ch20_build.py`, `phase4_ch21_build.py`, `phase4_ch22_build.py` | | Plates that name the 24 px master |
| `assets/identity/20261028_Identity-Minimum-Sizes.json` | | Its S1 and L3 rows |

Rule rows: Rule 03.1's Files line, Rule 03.2's Files line, Rule 03.6's Files line. Rule 03.1's Width row (A1-ED-7): the two figures hold. The 16 px master is still 152 px wide on 14 px capitals, 10.86 to 1, and the 24 px master 221 px on 22 px, 10.05 to 1. The ink now ends at x 151 in the 16 px master (151.17 today) and at x 221 in the 24 px master (220.763 today).

### C3, the lockup files

| Candidate | Becomes (all new) |
|---|---|
| `L4-Monogram-And-Tagline-Candidate.svg` | `.../lockups/20261215_L4-Monogram-And-Tagline-Master.svg` |
| `L5-Wordmark-And-Tagline-Candidate.svg` | `.../lockups/20261215_L5-Wordmark-And-Tagline-Master.svg` |
| `L6-Editorial-Signature-Candidate.svg` | `.../lockups/20261215_L6-Editorial-Signature-Master.svg` |
| `L7-Section-Masthead-Explain-Candidate.svg`, `-Track-`, `-Connect-`, `-Act-` | `.../lockups/20261215_L7-Section-Masthead-Explain-Master.svg`, `-Track-`, `-Connect-`, `-Act-` |
| A Prussian White twin of each | `.../prussian/<the same stem>-Prussian-White.svg` |

- Who places them: `stage_a_identity_s03.py` builds L4, L5, L6 and L7 in `l4()`, `l5()`, `l6()` and `l7()` (lines 86 to 168). Each can place its file in place of the assembly. `report-page.mjs` builds page 20's strip from parts (line 1165 to 1197) and can stay as it is.
- Hooks: the files read `currentColor`, `--amp` and, for the hairline, a new hook `--hair` whose default is Stone, the hairline's token on Newsprint, White and Charcoal. `mark_style()` needs no change for those three grounds. L6 is one ink throughout (`currentColor`), since it stands on Prussian in White, and draws no ground: place it on a Prussian strip of its own 1400 by 300 box, or place its White twin.
- Rule 03.2: the Files line gains the seven files; the builders line "L4, L5 and L7: none has a master file yet" goes, in ED's words. L7's figures: the word's own width is 4.779 em for EXPLAIN, 3.760 for TRACK, 5.506 for CONNECT and 2.245 for ACT, where `L7_EST` estimated 5.55, 4.02, 5.86 and 2.41. The files are 1487.98, 1407.55, 1550.90 and 1280.85 units wide on 108. With the word at 13 px the longest, Connect, is 243.5 px wide, so the 250 px minimum holds.
- L7 on a 1x screen: each file holds the display master, which Rule 03.4 gives to a wordmark 40 px tall or more. That is 552 px wide for Explain, 522 for Track, 575 for Connect and 475 for Act. Narrower than that on a 1x screen, build L7 from the 24 px or 16 px wordmark master as today. The files serve print, denser screens and those widths up.

### C4, ampersand B's inner edge

One straight segment in place of two curves; the edge moves 0.127 units of B's 100 at most (0.1266 measured along the curves in the display master, 0.1272 in the badge).

| Candidate | Becomes | Replaces in use |
|---|---|---|
| `Amp-B-Display-Candidate.svg` | `.../ampersand/20261215_Amp-B-Display-Master.svg` | `ampersand/20261028_Amp-B-Display-Master.svg` |
| `Wordmark-Display-Candidate.svg` | `.../wordmark/20261215_Wordmark-Display-Master.svg` | `wordmark/20261028_Wordmark-Display-Master.svg` |
| `S1-Stacked-Display-Candidate.svg`, `S1-Stacked-Display-Charcoal-Candidate.svg` | `.../lockups/20261215_S1-Stacked-Master.svg`, `.../lockups/20261215_S1-Stacked-Master-Charcoal.svg` | `lockups/20261107_S1-Stacked-Master.svg`, `-Charcoal.svg` |
| `L8-Monogram-Candidate.svg` | `.../lockups/20261215_L8-Monogram-Master.svg` | `lockups/20261028_L8-Monogram-Master.svg` |
| `Hinge-Badge-Display-Candidate.svg` | `.../badge/20261215_Hinge-Badge-Display-Master.svg` | `badge/20261028_Hinge-Badge-Display-Master.svg` |
| `Hinge-Diagram-V2-Compact-Candidate.svg` | `.../hinge/20261215_Hinge-Diagram-V2-Compact-Master.svg` | `hinge/20261028_Hinge-Diagram-V2-Compact-Master.svg` |
| The six Prussian White twins (every one above but the Charcoal file) | `.../prussian/<the same stem>-Prussian-White.svg` | The twins of the same stems dated 20261028 and 20261107 |
| With C1: `L3-Horizontal-Print-Candidate.svg`. With C5: `Hinge-Diagram-V2-Display-Candidate.svg` | See C1 and C5 | |

That is nine masters in use and eight twins, seventeen files. The same outline also stands in files that are records or refused proposals, which stay as they are: `lockups/20261028_L2-Stacked-Master.svg`, `lockups/20261028_L3-Horizontal-Master.svg`, the four condensed files and the narrow B, with their twins. `apply3_identity_c4.py --survey` lists all 34.

Reads them: `stage_a_identity_lib.py` (`AMP`, `WM`, `S1`, `L8`, `BADGE`, `HINGE`, lines 278 to 323); `guide_build.py` 83 and 85 (the cover's wordmark and its crop of B); `guide_editor_common.py`; `stage_b_identity_ch12.py`; `stage_a_identity_chapters.py` (Files lines); `phase4_ch16_build.py`, `phase4_ch20_build.py`, `phase4_ch22_build.py` 1196, `phase4_ch23_build.py`, `phase4_ch25_build.py`; and the kit's `favicon-set.mjs`, `print-piece.mjs`, `report-page.mjs`, `share-image.mjs`, `social-post.mjs`, `social.mjs`, `substack.mjs` (B's display master), `slide-deck.mjs`, `video-frame.mjs` (the wordmark's display master and L8). Rule rows: only Files lines, in Rules 03.1, 03.2, 03.5, 03.7, 04.1, 04.5, 04.6, 04.7 and 04.8. No figure changes.

### C5, the hinge diagram

| Candidate | Becomes | Replaces in use |
|---|---|---|
| `Hinge-Diagram-V2-Display-Candidate.svg` | `.../hinge/20261215_Hinge-Diagram-V2-Display-Master.svg` | `hinge/20261028_Hinge-Diagram-V2-Display-Master.svg` |
| Its Prussian White twin | `.../prussian/20261215_Hinge-Diagram-V2-Display-Master-Prussian-White.svg` | `prussian/20261028_Hinge-Diagram-V2-Display-Master-Prussian-White.svg` |

The label IMPROVE is 176.80 units wide (IMPACT is 152.05), centered under ACTION at x 1174.385, on the same line, inside the master's box, which does not change. At the 533 px minimum its capitals stand 9.46 px, as today. Reads it: `stage_a_identity_lib.py` 317 (`HINGE["display"]`); `stage_a_identity_s04.py` 344 and 356 (the plate's label and alt say IMPACT); `stage_a_identity_chapters.py` 406 (Rule 04.5's text says IMPACT) and Rule 04.5's Files line. The condensed copies carry labels too; they are a Gate 2 proposal that is not in use, and they keep IMPACT as part of that record. `p2_marks.py` line 94, the diagram's first generator, still says IMPACT; it is a record, and a note there would stop a rerun from undoing the word.

### C6, the keyline's floor

No asset. The floor is by type style: in the title and section styles on Newsprint, B keeps Pillar Red and its 1 px keyline; in H3 and smaller styles on Newsprint, B takes the headline's ink and no keyline; on White and Charcoal B stays red in every style.

- `scripts/phase-2/stage_a_identity_s04.py`: `headline()` (line 104) and `hinge_amp()` (line 82) take the floor from the style. Rule 04.3's correct plate (line 266 to 280): its third headline, H3 at 26 px, draws B in the headline's ink. The opener's phone form, H3 at 26 px under 48em. DR-347's plates that draw an H3 hinge headline on Newsprint with the keyline (`KL_DR347`): read each for its style.
- The kit: `renderers/hinge-keyline.mjs` (the keyline), and its callers `social-post.mjs`, `share-image.mjs` and `social.mjs`. A card headline in a style under the section style on a Newsprint card takes the headline's ink. EV reads each card style against the floor.
- Rule 04.3's "B's keyline" row and plate caption, in ED's words (J20).
- The second ask on the card, only on Dustin's yes: ED's J24, the accessibility lead's R13 limit.

### B35, the icons

| Candidate | Becomes | Replaces in use |
|---|---|---|
| `Pillar-Icon-CL-019-Explain-48px-Fit-Black-Candidate.svg` and `-Red-Black-`, and the same for CL-020 Track, CL-021 Connect and CL-022 Act | `work/build/assets/pillar-icons/svg/20261215_Pillar-Icon-CL-019-Explain-48px-Black.svg`, `...-48px-Red-Black.svg`, and so on: eight new files | None. Today the row draws each master at 48 px |
| `Civic-Line-CL-032-Local-Reporting-24px-Fit-Candidate.svg` | `work/build/assets/civic-line-v6/fit-24/20261215_Civic-Line-CL-032-Local-Reporting-24px-Fit-Black.svg` | `fit-24/20261111_Civic-Line-CL-032-Local-Reporting-24px-Fit-Black.svg` |
| `Civic-Line-CL-039-Feed-Ranking-24px-Fit-Candidate.svg` | `.../fit-24/20261215_Civic-Line-CL-039-Feed-Ranking-24px-Fit-Black.svg` | `fit-24/20261111_Civic-Line-CL-039-Feed-Ranking-24px-Fit-Black.svg` |
| `Utility-Search-24px-Candidate.svg` | `work/build/assets/utility/svg-24/20261215_Utility-Search-24px.svg` | `utility/svg-24/20261110_Utility-Search-24px.svg` |

- The sprite reads one file for each drawing and size in a family's folder (`guide_build.py`, the `FAMILIES` table at line 3194 and its checks to line 3390). So each replaced fit and the old Search file move out of their folder when the new one lands, to an `_archive/` beside it (`utility/_archive/` exists), and the two manifests follow: `civic-line-v6/fit-24/20261111_Civic-Line-24px-Fits-In-Use-Manifest.json` and `utility/20261110_Utility-Icons-Manifest.json`.
- The pillar family holds sizes 16 and 24 today. `guide_build.py` lines 3299 to 3320 list the sizes it wants and fail a file it does not expect, so the family gains 48 there and in its self-test fixtures (line 4471 on), with a symbol id in the family's form, `oa-sym-cl-019-48px`. `pillar-icons/20261110_Pillar-Icons-Manifest.json` gains the eight files.
- `scripts/phase-2/stage_b_identity_ch09.py`, `glyph()` (line 82 to 110): at exactly 48 px in the pillar row, one svg holding two uses, the fit with `oa-at-1x` and the master with `oa-at-2x`, as a 24 px symbol is written. Larger sizes and a drawing inside a tile keep the master alone.
- `guide/shell/guide-shell.css`, beside line 140: from 2x the 48 px row's master draws with `stroke-width: 5.33` (2 px at 48 px), and a 24 px symbol's master with `stroke-width: 4.3` (0.8 px at 24 px), CL-051 Market Power excepted. Both rules select the size, so no other use of a master changes its line.
- Rule rows, in ED's words: Rule 09.3's 48 px row and Files line, Rule 09.1 where it names the 48 px row's drawing, Rule 10.4's "24 px, by screen" row and its line row ("the master's 0.50 to 0.63 px at 24 px" becomes 0.8 px from 2x; "1 px in each fit" stands), Rule 10.2's line row where the pillar row at 48 px is meant. Figures: the fits' line is 2 px; the master's line at 5.33 units is 2.00 px at 48 px; at 4.3 units it is 0.81 px at 24 px, 1.6 device pixels on a 2x screen. CL-032's fit goes from 162 ink pixels to 143, CL-039's from 169 to 157. Search's ring: radius 7.5 about 10.5, 10.5, so its 2 px line covers x 2 to 4 and 17 to 19; the handle starts at 16, 16.

## Requests

None yet.

## Routine calls

## Measures

No file under `work/build/guide/` is written by me in stage 1.

## Not made

| Code | Source | Where | What is wrong | Suggested fix | Why not made | Status |
|---|---|---|---|---|---|---|

## Tested

## Not tested
