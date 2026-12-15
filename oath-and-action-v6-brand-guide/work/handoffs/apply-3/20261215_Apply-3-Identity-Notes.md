# Apply 3: the identity designer's notes

Oath & Action Brand Guide, Edition 06. December 15, 2026. Written by IDN, the identity designer of Apply 3, working under the design director's role file. Scratch: `/tmp/claude-0/s/631483370166/scratchpad/a3/IDN/`.

The locked identity stays in force. I write nothing under `work/build/assets/`. Every drawing below is a candidate in `work/boards/apply-3/candidate-masters/`, titled as a proposal.

## Status

- Started 21:04 UTC. Read the brief whole, the role file, the findings for C1 to C6, B35 and B30, the creative director's rulings, DR-466, DR-467 and DR-330, and the identity builder's notes.
- 21:05 UTC: "Specs" first written, from the findings and the files on disk. Rows marked "to confirm" are confirmed or corrected as each candidate is drawn.
- 21:13 UTC: the main session's message read. The accessibility lead's rulings R11 to R14 read. The C6 card carries a second, separate ask by name (a B under large-scale size takes the headline's ink on every ground).
- 21:27 UTC: every candidate drawn by script and measured: C4 (13 files), C1 (6), C2 (12), C5 (2), C3 (14), B35 (11: four fits in two editions, two small fits, Search). 58 files in `work/boards/apply-3/candidate-masters/`, measures in its `measures/` folder. Next: the proofs at actual sizes, then the real places, the landing list and the board.
- **22:27 UTC, for the main session at once, the wordmark between 1x and 2x (your ruling of 22:25 UTC).** I drew the display master at 16 and 24 px tall beside the pixel masters on captures at 1.25 and 1.5 device pixels to a CSS pixel (`S/a3/IDN/cap/b30-np-d-125x.png`, `-15x.png`; the board's B30 card will hold them). **At 24 px tall the display master holds at both.** **At 16 px tall it is marginal at both, and I would not call it a pass:** the word reads, but the gap from C to T is 0.59 CSS px, which is 0.73 device pixels at 1.25 and 0.89 at 1.5, so it draws as a gray seam and never as clear ground, and T, I, O and N stand 1.2 to 1.7 device pixels apart. At 2x that gap is 1.18 device pixels and holds. The pixel masters at 1.25 and 1.5 keep 3 px gaps and blur their stems, since no stem lands on whole device pixels there. My recommendation: at 24 px tall, the display master on every screen over 1x, as you ruled; at 16 px tall, the display master from 2x and the 16 px master under 2x, or accept the seam. It is your ruling to change or keep; the board shows both so Dustin can see it.
- 21:45 UTC, a slip in the room's rule 8: I ran the guide's identity generator in a scratch copy without reading the browser gate first. I did not know it opens a browser to draw chapter 09's enlarged pictures. It ran about a minute while the main session's guide check was running. Every later run waited for the gate.
- 22:10 UTC: the lockmark's two smooth masters redrawn with each node and the lever as one outline, since chapter 17's reader of the lockmark (`stage_c_identity_ch17.lever_layer`) failed on circles. Same geometry.
- 22:25 UTC: the main session's second and third messages read: two more asks by name (T1, T5), then the poster's photograph form (its slot is in the manifest), Engineer I's contract C3 for the line weight, the one switch for the marks, and today's pictures from the starting commit.
- 22:43 UTC: **the identity board is built and its own check passes:** `work/boards/apply-3/20261215_Apply-3-Identity-Board.html`, 145 pictures, axe 0 at 1440, 390 and 360 px in both themes, no sideways scroll, 13 links, none broken. Two labeled gaps stand in it, both the poster's pictures, which Engineer P's build supplies. The reply line's slot is marked. `identity-manifest.json: done, the main session's now for "reply_line", 22:43 UTC`. The editor and the creative director can read it.
- **Where I stopped.** Everything on my list is drawn, proved and on the board but these, each under "Not tested" or "Requests": the guide's own plates for chapter 09 with the fits in the sprite; the opener's phone form for C6; the light contrast theme on a candidate.
- 23:11 UTC: resumed for the board's one fix turn, on the creative director's review (M2 to M10, S1, S3 to S6, S9, S10) and the main session's rulings from 22:50 to 23:11 UTC.
- 23:30 UTC: **the fix turn is done and the board's check ran last:** axe 0 at 1440, 390 and 360 px in both themes, no sideways scroll, 14 links and none broken, 174 pictures, none scaled. `identity-manifest.json: the editor's now to read, 23:30 UTC`; the main session's reply line is kept. What changed, by the review's numbers:
  - M9: the Search candidate's comment is a proposal's; all 58 candidates carry the sentence. The landing tool now leaves a full stop where it takes the sentence out of a description or a comment.
  - M2: a ninth ask, id `B30`, with options a and b and "The studio's pick is (a)", and its own card among the cards, id `c-B30`. The sight card `B30b` is gone. No other ask's id changed.
  - M3, M4, S10: no picture is scaled. Every picture stands in a box that scrolls sideways when it is wider than its column, with the one caption sentence. B30's pictures are cut by size (16, 20 and 24 px tall) at three times; B35's small fits at seven times; the Red-Black enlargement and the avatar tile at their own pixels; L6's pair and B30's trios are captured to one box.
  - M5, M6, M7, M8, S1, S3, S4, S5, S6, S9 as the review gives them. S2, S7 and S8 are the editor's.
  - M10: I looked at every card on the built page at 1440 and 390 px on reduced whole-page pictures, and wrote Tested and Not tested from that.

## Specs

The list of candidates. Each is drawn by a script kept in `work/build/scripts/apply/apply3_identity_*.py`, and written to `work/boards/apply-3/candidate-masters/20261215_<Name>-Candidate.svg`. "Replaces in use" means the file the build reads today; that file stays on disk as the record, as the October and November masters did (DR-181's form). "New" means the build has no such file today.

### C1, the lockmark's two smooth masters

| Candidate | What it is | Replaces in use, or adds |
|---|---|---|
| `Lockmark-Smooth-Display-Candidate.svg` | Field 48 units; node centers at 4.5, 23.5 and 42.5; nodes of radius 3.5; a lever of radius 4.5; links 1 unit wide, drawn as filled bars; each node and the lever one outline, a true circle | New. Takes the place of `lockmark/20261107_Lockmark-Display-Master.svg` (the fifth edition's drawing, which retires from use) at 49 px and up on a 1x screen, and of `lockmark/20261109_Lockmark-48px-Master-Outline.svg` at 48 px on denser screens, at the 96 px sign-off and in print from 0.50 in |
| `Lockmark-Smooth-Small-Candidate.svg` | Field 24 units; centers at 3.5, 11.5 and 19.5; nodes of radius 2.5; a lever of radius 3.5; links 1 unit wide | New. Takes the place of `lockmark/20261109_Lockmark-24px-Master-Outline.svg` from 24 to 47 px on denser screens and in print from 0.25 in |
| `Lockmark-Smooth-Display-Prussian-White-Candidate.svg`, `Lockmark-Smooth-Small-Prussian-White-Candidate.svg` | The two above, all White, as the Prussian files are made | New, in `prussian/` |
| `L3-Horizontal-Print-Candidate.svg` and its Prussian White twin | Today's L3 print lockup with the smooth display lockmark in the lockmark's place, same box, same proportion (48/22 cap heights) | Replaces in use `lockups/20261110_L3-Horizontal-Print-Master.svg` and `prussian/20261110_L3-Horizontal-Print-Master-Prussian-White.svg` |
| No file | The brief's closing strip (page 19 of the built brief) and L6's lockmark are placements of the smooth display master; L6's file is in C3 | The renderer's placement changes; see "Contracts" |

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

One change to one path: the two curves on the arm's inner edge become one straight segment. The edge moves 0.127 units of B's 100 at most. Candidates, confirmed by script (`apply3_identity_c4.py --survey`): `Amp-B-Display`, `Wordmark-Display`, `S1-Stacked-Display` with its Charcoal edition, `L8-Monogram`, `Hinge-Badge-Display` and `Hinge-Diagram-V2-Compact`, each `-Candidate.svg`, with six Prussian White twins; and, written with their other change, `L3-Horizontal-Print` (C1) and `Hinge-Diagram-V2-Display` (C5). L3's October master is a record and stays.

### C5, the hinge diagram's second word

| Candidate | What it is | Replaces in use |
|---|---|---|
| `Hinge-Diagram-V2-Display-Candidate.svg` | The display master with IMPROVE outlined in IMPACT's place, set as the generator sets its labels; with C4's edge | `hinge/20261028_Hinge-Diagram-V2-Display-Master.svg` |
| `Hinge-Diagram-V2-Display-Prussian-White-Candidate.svg` | All White | `prussian/20261028_Hinge-Diagram-V2-Display-Master-Prussian-White.svg` |

The compact master carries no labels and takes C4's edge alone. The condensed copies carry labels; they are a Gate 2 proposal that is not in use, so they are not redrawn.

### C6, the keyline's floor

No master changes. A proof only: a hinge headline at 26 px, today and proposed, at true size, twice and eight times, with the title and section styles beside it, and the same headline on White and on Charcoal.

### B35, the icons at their sizes

| Candidate | What it is | Replaces in use, or adds |
|---|---|---|
| `Pillar-Icon-CL-019-Explain-48px-Fit-Candidate.svg`, `-CL-020-Track-`, `-CL-021-Connect-`, `-CL-022-Act-` | Four pixel fits on the 48 px grid with a 2 px line, for 1x screens. Act at today's size. No shape changes | New, in `pillar-icons/svg/`, each in the two editions the 16 and 24 px fits have (Black, Red-Black): eight files named `Pillar-Icon-<ID>-<Word>-48px-Fit-<Edition>-Candidate.svg` |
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

The ranges after a yes. On a 1x screen: the 16 px master from 16 to 23 px, the 24 px master from 24 to 47 px, the 48 px master at 48 px, the smooth display master from 49 px. On every screen that gives a CSS pixel more than one device pixel (the marks' one switch, the end mark's `(resolution: 1dppx)`, as the main session ruled at 22:25 UTC): the 16 px master from 16 to 23 px, the smooth small master from 24 to 47 px, the smooth display master from 48 px. In print: the smooth small master from 0.25 in, the smooth display master from 0.50 in. A raster export made at twice size, such as an email image or a slide's picture, counts as a denser screen. A social card's 96 px sign-off takes the smooth display master.

| Reads it | Line | What changes |
|---|---|---|
| `scripts/phase-2/stage_a_identity_lib.py` | 287 to 293, 395 to 402 | `LOCK["display"]` names the smooth display master; a new key for the smooth small master; `lockmark()` takes the screen (1x, denser, print) and `sign_off("social")` draws the smooth display master at 96 px. `figures()` warns until the feed test is run again on the new sign-off (`promotion_c_identity.py feed`), so run it, and Rule 08.2's figures follow |
| `scripts/phase-2/stage_a_identity_lib.py` | 312 to 314 | `L3["print"]` names the new print lockup |
| `scripts/phase-2/stage_a_identity_s03.py` | 122 to 143 | `l6()` draws its lockmark with `lockmark(148 * k, ...)`: after the table changes it draws the smooth display master in the same 148 unit box. Or it places L6's file (C3) |
| `scripts/phase-2/stage_a_identity_s08.py` | 53 to 73, 88, 127 to 166, 195 | The opener and Rule 08.1's and 08.2's plates: the construction and the 120 px drawing from the smooth display master; the masters row gains the two smooth masters; the sign-off on the card |
| `scripts/phase-2/guide_build.py` | 2871 to 2875 | `LOCKMARK_24`, the shell's sign mark at 24 px: a second drawing from the smooth small master, shown where the screen is not 1x (the marks' one switch), each `aria-hidden` as today |
| `app-kit/renderers/social-post.mjs` 10 and 47, `share-image.mjs` 20, 38 and 86, `social.mjs` 28 and 38 | | `LOCK48` at 96 px becomes the smooth display master. Take `shape-rendering="crispEdges"` off the sign-off, or the circles draw with steps. `data-oa-sign-off="lockmark-48-at-96"` names the old form; `lib.mjs` line 103 is the one reader of that attribute |
| `app-kit/renderers/slide-deck.mjs` | 47, 152, 157 | `LOCK48` at 48 px in a picture made at twice size: the smooth display master |
| `app-kit/renderers/print-piece.mjs` | 38, 269, 432; 544, 557 | `LOCK24` at 18 pt: the smooth small master. `LOCK48P` at 36 pt: the smooth display master |
| `app-kit/renderers/report-page.mjs` | 38, 231; 1165, 1197; 39 | `LOCK24` at 18 pt in the page head: the smooth small master. `LOCKD` on the closing strip (page 19 of the built brief), in its 93.45 unit box: the smooth display master, the box unchanged. `L3P` on the cover: the new print lockup |
| `app-kit/renderers/email.mjs` | 22, 223, 224, 228, 229, 278, 279 | `LOCK24` drawn as a 48 by 48 px picture: the smooth small master, without `crispEdges` |
| `app-kit/renderers/web-page.mjs` 15 and 186, `web-site.mjs` 29 and 662 | | `LOCK24` at 24 px in the footer: the 24 px master on a 1x screen and the smooth small master on every other screen, one shown at a time (the accessibility lead's R11 form) |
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
| `app-kit/renderers/web-site.mjs` 28 | | `L3`, the masthead master. (`email.mjs` 21 reads `L3M` today and moves to L3's print lockup with C1, by the ruling of 23:11 UTC) |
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

- Who places them: `stage_a_identity_s03.py` builds L4, L5, L6 and L7 in `l4()`, `l5()`, `l6()` and `l7()` (lines 86 to 168). Each can place its file in place of the assembly. `report-page.mjs` builds the brief's closing strip from parts (line 1165 to 1197) and can stay as it is.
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
- The line's weight from 2x, by Engineer I's contract C3 in its notes, which governs: a rule on the `<use>` cannot change a master's line, since each shape carries its own `stroke-width`. `Sprites.symbol` writes each stroke of the 41 masters as `var(--oa-icon-line, <the file's own width>)`, and the shell's one 2x rule sets `--oa-icon-line: 4.3` on a 24 px switch's master, `5.33` on a 48 px switch's, and leaves CL-051 Market Power on its own line. The rule lives in the shared line the kit's pages copy, so no other use of a master changes its line. My sheets set the two widths on the masters directly, which draws the same line.
- Rule rows, in ED's words: Rule 09.3's 48 px row and Files line, Rule 09.1 where it names the 48 px row's drawing, Rule 10.4's "24 px, by screen" row and its line row ("the master's 0.50 to 0.63 px at 24 px" becomes 0.8 px from 2x; "1 px in each fit" stands), Rule 10.2's line row where the pillar row at 48 px is meant. Figures: the fits' line is 2 px; the master's line at 5.33 units is 2.00 px at 48 px; at 4.3 units it is 0.81 px at 24 px, 1.6 device pixels on a 2x screen. CL-032's fit goes from 162 ink pixels to 143, CL-039's from 169 to 157. Search's ring: radius 7.5 about 10.5, 10.5, so its 2 px line covers x 2 to 4 and 17 to 19; the handle starts at 16, 16.

### Readers found by building, beyond the tables above

- `scripts/phase-2/stage_c_identity_ch17.py`, 127 to 206: chapter 17's hinge and lever plates read `WM[24]`, `WM["display"]`, `LOCK[48]` and `LOCK["display"]` and name each part of the drawing. `lever_layer` reads a lockmark's nodes as paths in the `currentColor` group and its lever as a path that reads `--lever`, or as circles of radius 3.8 and 4.75. The smooth masters are written in the first form, so it reads them as they stand; `_split_wordmark` reads the redrawn 24 px wordmark as it stands (six subpaths left of B, eight right). Chapter 17's plates redraw with C1, C2 and C4. No owner holds this file in this chat; see Requests.
- `work/build/chart-kit/forms/social-data-card.js`, line 14: its own copy of the 48 px lockmark as `LOCK48`, for a chart card's 96 px sign-off (Engineer I found it). A chart's card keeps the stepped sign-off until that copy follows. See Requests.
- `work/build/guide/code/c-18-masthead.html` and `.css`, the copyable masthead: the site's phone masthead takes its two wordmark drawings from this code set, so my scratch build of the home page at 390 px drew today's 24 px master. C2 and B30 reach the phone masthead only when this code set follows. No owner holds it in this chat (Engineer I's request too).
- In a masthead that carries the dense drawing (B30), hide it from 48em, where L3 stands. My first mock left it shown and the home link held two displayed drawings at 1440 px on a 2x screen. With the rule in, the count is 1 at every width and density, and in print. At 360 px the dense drawing stands 16 px tall.
- At 48em and wider on a denser screen, L3's dense form is its print lockup at 48 px tall, 276.4 px wide, where the masthead master is 282 px.

### What the rulings of 22:25 to 23:11 UTC changed in this list

- **Writers.** By the main session's rulings Engineer I writes, in stage 2 alone: `stage_c_identity_ch17.py` with chapter 17's plates (C1, C2, C4); `p2_marks.py`, for the one word IMPACT (C5); `chart-kit/forms/social-data-card.js`, the chart card's sign-off (C1); `guide/code/c-18-masthead.html` and `.css` with their keys in `stage_c_ch18_build.py` (C2, B30); `stage_b_identity_ch01.py` and `stage_a_identity_s1.py` (chapter 01's pillars figure for B35; the minimum sizes record); and `stage_a_identity_proofs.py` for the avatar plate `s-proofs-avatar`, which draws B as Rule 04.7 sets it and reads ampersand B's display master (C4). Engineer V holds the kit's renderers and waits for Engineer I's line that the code set is stable.
- **The lockmark takes the marks' one switch.** A pixel master draws only where a CSS pixel is one device pixel; every other screen draws the smooth master for the size. I captured the lockmark at 24 and 48 px at 1.25 and 1.5, pixel master beside smooth, and both hold (C1's card).
- **A picture made at twice size counts as a denser screen (the creative director's S6, ruled 23:11 UTC).** The email's masthead picture, 282 by 48 px made as 564 by 96, takes L3's print lockup: `email.mjs` 21, 222 and 277 read the new `20261215_L3-Horizontal-Print-Master.svg` at 48 px tall, 276.4 px wide, left in the same 282 px box, where they read `L3M` today. So the email no longer draws the 24 px wordmark master, and C2 does not reach it. The same holds for the email footer's lockmark (the smooth small master) and for a slide's pictures.
- **The wordmark at 16 px tall between 1x and 2x is Dustin's choice (B30 on the board).** Option a: at 16 to 19 px tall the 16 px master also serves screens under 2x and the display master takes over from 2x; from 20 px tall the display master serves every screen over 1x. Option b: one switch at 1x at every size. In markup, option a needs the masthead's narrow form to switch its dense drawing at `(min-resolution: 2dppx)` and its wide form at "not 1x"; option b needs the one switch. The editor's J34 and J35 give the clause for Rules 03.4, 04.1 and 03.6. J34's form (a) says "from 16 to 23 px tall"; the main session ruled the board says 16 to 19, the wordmark's own range, so that row wants the editor's eye.
- **The line weight from 2x** follows Engineer I's contract C3, as written above under B35: `Sprites.symbol` writes the stroke through `--oa-icon-line`, and the shell's one 2x rule sets it.
- **Rule 04.3's failure plate (C6).** On a yes, `s-04-3-failure` sets its headline in the section style, where B keeps its red, so the plate still teaches its one fault (`_act_card` in `stage_a_identity_s04.py`, line 286).
- **No kit card changes under C6.** Each card that sets a hinge headline sets it at 110 px (`social-post.mjs`, `social.mjs`, `document.mjs`) or 80 px (`share-image.mjs`), in the title style.

### Which approved exports each master reaches, from the kit plates' own inputs

Read from `work/build/app-kit/plates/a*.json`, key `inputs`, at 23:11 UTC.

| Master | Applications whose plates read it |
|---|---|
| `Lockmark-48px-Master-Outline` (the 96 px sign-off, and 48 px in a picture made at twice size) | A09, A22, A23, A25 to A28, A30 to A37, A39 to A41, A43, A47, A49 |
| `Lockmark-24px-Master-Outline` | A04 to A08, A11 to A20, A29, A44, A45, A46, A50 |
| `Lockmark-Display-Master` | A44, A50 |
| `L3-Horizontal-Print-Master` | A25, A28, A44, A48, and A29 after the ruling on the email's masthead |
| `L3-Horizontal-Master`, the masthead | A04 to A08, A11 to A20, A29 (until that ruling lands), A50 |
| `Wordmark-24px-Master` | A23, A26, A28 |
| `Wordmark-Display-Master` | A09, A22, A23, A25 to A28, A30 to A41, A43 to A47, A49 |
| `Amp-B-Display-Master` | A09, A10, A22, A23, A25 to A28, A30 to A37, A39 to A41, A44, A48 |
| `L8-Monogram-Master` | A21, A38 |

No kit plate reads the 16 px wordmark master, a small S1 master, the badge or the hinge diagram. C4 reaches 28 applications in all.

### Names for a screen reader, for the seven lockup files (the creative director's S5, for the accessibility lead to read)

Each file holds its words as outlines, so a page that places one gives it a name, as today's plates do.

| File | Name |
|---|---|
| L4 | "Oath & Action. A country that answers to its people." |
| L5 | "Oath & Action. A country that answers to its people." |
| L6 | "Oath & Action. A country that answers to its people." |
| L7, Explain | "Oath & Action, Explain" |
| L7, Track | "Oath & Action, Track" |
| L7, Connect | "Oath & Action, Connect" |
| L7, Act | "Oath & Action, Act" |

Today's plates name them at greater length for a reader of the guide ("Oath & Action, L4: monogram and tagline, A country that answers to its people."); the names above are for a page that uses the lockup as its own mark.

### For the masthead and footer rows (the editor's J10)

| Place | On a 1x screen | On every other screen | In print |
|---|---|---|---|
| Masthead, from 48em | L3's masthead master, 282 by 48 px: the 24 px wordmark and the 48 px lockmark inside it | L3's print lockup at 48 px tall: the display wordmark and the smooth display lockmark | L3's print lockup |
| The email's masthead picture, made at twice size | | L3's print lockup at 48 px tall, 276.4 px wide | |
| Page header, 24 px | The 24 px master | The smooth small master | The smooth small master, from 0.25 in |
| Footer, 24 px | The 24 px master | The smooth small master | The smooth small master |
| Chart footer, 16 px | The 16 px master | The 16 px master | FE2-02 starts print at 0.25 in with the smooth small master; no print drawing under that size is proposed |
| Sign-off on a social card, 96 px | The smooth display master | The smooth display master | |
| Sign-off on a cover or poster, 48 px | The 48 px master | The smooth display master | The smooth display master, 0.50 in |

## Words for ED

Figures and a draft for the rows that wait on me. The words are yours.

| Where it goes | The words, or the figures for them |
|---|---|
| J17, Rule 03.2's Files line | The seven files, by the names in "Contracts", C3: `20261215_L4-Monogram-And-Tagline-Master.svg`, `20261215_L5-Wordmark-And-Tagline-Master.svg`, `20261215_L6-Editorial-Signature-Master.svg` and `20261215_L7-Section-Masthead-Explain-Master.svg`, `-Track-`, `-Connect-`, `-Act-`, each in `work/build/assets/identity/lockups/` |
| J17, L7's limit on a 1x screen, a draft | "Each L7 file holds the display master. On a 1x screen, place it where the wordmark stands 40 px tall or more, which is 575 px wide for the longest, Connect. Narrower than that on a 1x screen, build L7 from the 24 px or 16 px wordmark master (Rule 03.4)." The widths by word: Explain 552 px, Track 522, Connect 575, Act 475 |
| J10, Rule 08.2's rows | The table "For the masthead and footer rows" under "Contracts" |
| J13, Rule 03.1's Width row | No figure moves: 9.78, 10.05 and 10.86 stand |
| J14 and J15, the wordmark by screen | See my Status line of 22:27 UTC. At 16 px tall the display master is marginal on screens of 1.25 and 1.5; the main session rules |
| Rule 08.1, the why | "At 48 px the display master covers 15 percent of its field with ink" describes the retiring drawing. The smooth display master's nodes are 7 of 48 units and its links 1 |
| The board's words | Every word on the board is in `work/build/scripts/apply/apply3_identity_manifest.py`; change a word there and run it, then the board's builder |

## Requests

1. **Main session: the wordmark at 16 px tall between 1x and 2x.** My Status line of 22:27 UTC. I recommend the display master from 2x at 16 px tall, or your word that the seam between C and T is accepted. The board's B30 card shows it either way.
2. **Main session: does the lockmark take the same switch?** I took your ruling of 22:25 UTC to cover every mark, so the board and the landing list give the smooth lockmarks to every screen that is not 1x. At 1.25 the smooth small master's links are 1.25 device pixels at 24 px. I did not capture the lockmark at 1.25 or 1.5.
3. **Main session: T1's proposed heading.** Your message gave "Who sets the hours?" and the editor's J31, written later, gives "Who wrote the contract?", because the mock page is about a trash contract. The board asks with the editor's words. Change the manifest's T1 row if you rule the other way.
4. **Main session and Engineer P: the poster's two pictures.** The board holds their slot. Save them as `work/boards/apply-3/img/20261215_T9-Rule-25-7-Poster-Photograph-Form-Today.webp` and `...-Built.webp`, lossless. A capture at two device pixels to the CSS pixel also needs `"device_scale": 2` under its file name in `work/boards/apply-3/identity-shots.json`. Then run the board's builder.
5. **Main session: the accessibility lead's R14 and the explicit-color editions.** R14 says no candidate holds a hard-coded hex fill. Every master candidate draws its ink in `currentColor` and its red through `--amp` or `--lever`, with today's hex as the hook's fallback, as today's masters do. Three kinds of file keep explicit colors because the files they replace do, and the build places them by rule: the Prussian White twins (`#FFFFFF`, found by `_prussian_file`), S1's Charcoal editions (`#121212` and `#E63946`), and the icon fits (`#121212`, which `Sprites.symbol` turns to `currentColor`). Say if any should change form.
6. **Main session: files with no writer in this chat that a yes reaches.** `scripts/phase-2/stage_c_identity_ch17.py` and chapter 17's plates (C1, C2, C4); `chart-kit/forms/social-data-card.js`, its own copy of the 48 px lockmark (C1); `guide/code/c-18-masthead.*`, the copyable masthead (C2, B30); `scripts/phase-2/stage_a_identity_s1.py`, which writes `Identity-Minimum-Sizes.json`; `scripts/phase-2/p2_marks.py`, the hinge diagram's first generator, which still says IMPACT.
7. **Main session, for Dustin if you agree: Rule 04.3's failure plate under C6.** `s-04-3-failure` draws an Act card whose H3 hinge headline has a red B, to teach one red mark to a view. Under C6's floor an H3 B on Newsprint is never red. The plate needs a headline in the section style, or a new fault. No answer names it.
8. **Main session: C in the two small wordmarks.** C's stroke is 3.67 px wide at 16 px and 5.33 px at 24 px, so its inner edge falls between pixels. FE2-04 does not name C and I did not redraw it. Its register row is under "Not made".
9. **The editor:** the board's words wait for your read. Each is in the manifest script named above.
10. **The creative director:** the board is ready for your look. The proposed files are in `work/boards/apply-3/candidate-masters/`, and each card's "Where this leaves the finding's measure" lists what I changed.

After the fix turn, 23:30 UTC. Requests 1 to 8 above are answered in the main session's notes (22:50 and 23:11 UTC). New:

11. **The editor: J34's form (a) says "from 16 to 23 px tall".** The main session ruled the board names 16 to 19 px tall, the wordmark's own range, and the board's option a says so. J34 and J35 want that figure before they are typed.
12. **The editor: the board's words changed in this turn.** The lede, nine yes lines, the new B30 ask and card, T9's title and sentences, C1's and C3's new views, C6's and C2's "what follows", and Tested and Not tested. All are in `apply3_identity_manifest.py`. The review's S2 (a line for the lede), S7 and S8 are yours and are not typed.
13. **Main session: the creative director's sentence for C2's yes line names the email.** I wrote "The guide's masthead and the site's and the atlas's redraw on a 1x screen ... The email's masthead picture moves with C1", since your ruling of 23:11 UTC gives the email's picture L3's print lockup, which holds no pixel wordmark.
14. **Main session: option a's second half at 1.25.** My captures support "from 20 px tall the display master serves every screen over 1x" at 1.5 and 2, and at 24 px tall on 1.25. At 20 px tall on a screen of 1.25 the gap from C to T is 0.92 device pixels, a faint seam. The ask says so in the studio's pick.

## Routine calls

- D5-xxx | Each candidate that replaces a master lands under a new dated name, and today's file stays as the record | DR-181's form; the brief gives stage 2 "the masters' new file names"
- D5-xxx | A candidate that carries two decisions is drawn with both, and each script takes `--without-c4` or `--without-c1` | L3's print lockup, the hinge diagram and the lockup files each hold more than one change
- D5-xxx | C4 lands in the nine masters in use and their eight twins; records and the condensed proposals keep the old edge | A record is the drawing as it was approved; the finding names the masters that carry "the same path"
- D5-xxx | C4's change is made in each file's own text at the two curves alone | So no other character of a path moves, and a diff shows one run
- D5-xxx | The smooth lockmarks draw each node and the lever as one outline of two arcs, in the 24 px and 48 px masters' form | Chapter 17's reader of the lockmark reads that form, and the brief asks for "the outline forms the kit reads"
- D5-xxx | In L6 and in L3's print lockup the smooth lockmark keeps today's box | The box is the lockup's own proportion; the ink grows inside it, as it does in the masthead's pixel lockup
- D5-xxx | Both A's of each small wordmark are one symmetric drawing with feet and apex on whole pixels | The finding asks for one drawing to a repeated letter and whole-pixel edges; today's two A's lean in different directions by a quarter pixel
- D5-xxx | The 16 px A's counter is 3 px wide at its foot with its top at y 4.5, and the 24 px A's keeps today's size, both centered | A counter on the letter's axis needs two clear columns to read at 1x
- D5-xxx | In the 24 px wordmark the bars stand at 40 to 59 and 150 to 169, I at 171 to 176 and N at 203 to 221, as the first sketch had them, and the first A at 21 | Tried one pixel either way by eye; these keep T to H and T to I at 2 px and the channel from A to T as today
- D5-xxx | N's diagonal keeps today's weight across, 3.09 px and 5.17 px, and is symmetric about the letter's center | The stems moved; the diagonal's color should not
- D5-xxx | C keeps today's curves and place in both small masters | The finding names O, T and H; moving C off x 88 or 128 would blur its left edge
- D5-xxx | S1's small masters and L3's masthead master are cut again from the new wordmarks by today's own offsets | Line two moves left by 73 px and 106 px and down by 17 px and 26 px, as today's files do
- D5-xxx | The lockup files hold the tagline as outlines in the file's own units, and the lockmark as a nested drawing | The tagline is the finding's "as outlines"; L3's print master already nests the lockmark
- D5-xxx | The hairline in L4 and L7 reads a new hook, `--hair`, Stone by default | The hairline's token is Stone on Charcoal, where `--line` is Newsprint
- D5-xxx | L6's file is one ink, `currentColor`, and draws no ground | L6 stands on Prussian in White alone, and a file with no ground follows forced colors
- D5-xxx | L7's word is kerned by the font's own pair values, read from its GPOS table | The plate sets live type; the outlined words match the live words within 0.02 units
- D5-xxx | IMPROVE is outlined from the guide's variable Inter at weight 600, joined with skia-pathops | The static file the first generator read is not here; the method redraws the master's two labels within 0.01 units
- D5-xxx | The four 48 px fits are drawn from primitives set on whole pixels, sampled at 64 points to the pixel and cut at half coverage, with single pixels set by eye and listed in the script | A script a later chat can rerun, and each patch has its reason beside it
- D5-xxx | Act's knuckles stand 3 px apart and its finger's edges 4 px | Whole-pixel gaps; the hand is 1 px narrower at the right and Act's ink is 23 by 31 px, where today's is 24 by 32
- D5-xxx | Each fit is written in the 16 and 24 px fits' own file form, ink `#121212`, with the master's accent parts in `data-part="accent"` | `Sprites.symbol` reads that form and turns the ink to `currentColor`
- D5-xxx | Each block of a proof sheet is cut from one unscrolled picture of its page | A scrolled element capture drew one file differently at two places
- D5-xxx | C4's count of changed pixels comes from pages that hold one drawing at one place | The same file drawn at two places on one page differed in about 1,000 pixels; drawn twice at one place it differed in 0
- D5-xxx | A 2x capture stands on the board at half its pixels, and a hard-pixel picture at its own | True size on a dense screen; the check counts a picture drawn larger than its size
- D5-xxx | Today's plates on the board are drawn by the identity generator as it stood at the starting commit, in a scratch copy with today's masters | Ten of the thirteen specimens are byte for byte the tree's; `s-03-opener` and `s-12-watermark-correct` differ because stage 1 has since moved them, and `s-04-1-correct` by a re-encoded picture (D4-222)
- D5-xxx | The phone masthead's proposed pictures swap the drawings in the built page | The phone masthead's markup is chapter 18's code set, which no build of mine regenerates
- D5-xxx | The board asks T1 in the editor's words, "Who wrote the contract?" | The editor owns the words; the difference from the main session's line is under Requests
- D5-xxx | The brief's "page 20 strip" is shown from page 19 | The built brief draws L6 on page 19; page 20 is the back cover
- D5-xxx | The Search candidate's comment is written again as a proposal, and the landing tool keeps a full stop after a description's last sentence | The creative director's M9: the one candidate of 58 that still said "final" and "unchanged"
- D5-xxx | Every picture on the board stands in a box that scrolls sideways, and none is scaled; the caption's sentence shows where a box scrolls | M3 and M4: a hard-pixel or 1x picture scaled to its column draws equal stems unequal
- D5-xxx | B30's pictures are cut one to a size, each drawing in the same box, at 16, 20 and 24 px tall | M3 and S10; 20 px is where the 24 px master's range starts, so option a's second half is shown at its own edge
- D5-xxx | The avatar tile stands at its own 1,080 px, one over the other | It is a 1x picture; the first turn reduced it to half
- D5-xxx | The email's proposed masthead picture is drawn on a proof sheet in the picture's own 282 by 48 px box, at twice size | The kit's renderer changes in stage 2; the sheet draws what it will draw
- D5-xxx | The board's masthead places today's 24 px wordmark master inline | S1: the board showed the locked wordmark under a typed name with a sans ampersand
- D5-xxx | C2's card drops the email's masthead view, and C1's gains it | By the ruling of 23:11 UTC the email's picture holds no pixel wordmark
- D5-xxx | C6's yes line says no kit card changes | Each card that sets a hinge headline sets it at 80 px or 110 px in the title style, read in the four renderers

## Measures

No file under `work/build/guide/` or `work/build/` outside `scripts/apply/` is written by me in stage 1, so `measure.sh` has nothing of mine to weigh. The board is 152,851 bytes and its `img/` folder holds 232 lossless WebP pictures of mine, 3.7 MB with the data lead's six.

For stage 2's estimate, each file as it would land (the proposal sentence out of its title), in bytes, beside the file it replaces: the smooth display lockmark 1331 and the smooth small 1322 (today's Outline masters are 1,303 and 1,136, and the fifth edition's display drawing 1,336); the 16 px wordmark 3266 (today 3112) and the 24 px wordmark 3366 (today 3195); ampersand B's display master 1038 (today 935); the hinge diagram's display master 11908 (today 11110), since IMPROVE has seven letters; the four 48 px fits from 1823 to 2363 bytes each in the Black edition. The lockup files of C3 run from about 5,300 to 22,000 bytes. Each figure counts the file's title, which a page leaves out when it sets a master inline. The lockup files are assets beside the guide and enter no page unless a plate places them.

## Moved exports

None. I built no export in the repository. In scratch, with the candidates placed, the kit built A06, A29, A33, A38 and A44 with 0 faults. Against the starting commit's exports the changed regions were: the X card's foot (265, 1077 to 1014, 1284: the wordmark's B and the sign-off); the email's masthead picture (the wordmark) and footer lockmark; the home page at 1440 px (the masthead's lockup, and the footer's lockmark, which that scratch state drew smooth on a 1x capture and which stage 2 keeps as today); the two end frames (a strip of 40 by 4 px at B's inner edge); and in the brief the cover's lockup, the eight right-hand running heads, page 19's closing strip and page 20's B. Nine of the brief's twenty proofs were the same pixels.

## Not made

| Code | Source | Where | What is wrong | Suggested fix | Why not made | Status |
|---|---|---|---|---|---|---|
| A3-IDN-1 | IDN, drawing C2 | The 16 px and 24 px wordmark masters, the letter C | C's stroke is 3.67 px at 16 px and 5.33 px at 24 px, so its inner edge falls between pixels and draws a gray column at 1x | Redraw C's counter so its stroke is 3 px or 4 px at 16 and 5 px at 24, and show it beside today's | FE2-04 names O, T and H, and no answer names C | Open |
| A3-IDN-2 | IDN, drawing C2 | The 16 px wordmark master, C to T | The gap is 2.33 px, where today's is 1.60, the loosest joint in ACTION | A 12 px N and T one pixel left would close it (T at 103 to 114, I at 117, O at 123, N at 139 to 151); it moves four letters by up to 1.9 px | The finding's own figures put T at 104 to 115, and Dustin saw that sketch | Open |
| A3-IDN-3 | IDN, C4's survey | The condensed wordmark set and the narrow ampersand B (`wordmark-condensed/`, `Amp-B-Narrow-*`, the condensed lockups and hinge diagrams) | They carry the same two curves, and the condensed hinge diagrams say IMPACT | Leave them, or retire the files | A Gate 2 proposal that is not in use; no answer names it | Open |
| A3-IDN-4 | IDN, building C6 | `s-04-3-failure` | Its H3 headline has a red B, which C6's floor forbids on Newsprint | A section-style headline, or a new fault for the plate | No answer names the plate; under Requests | Open |
| A3-IDN-5 | IDN, B35 | Chapter 09's plates with the fits in the sprite | Not built: the sprite's pillar family takes 16 and 24 px alone today | Engineer I's contracts C2 and C3 give the steps | Stage 2's work, after the answer | Open |
| A3-IDN-6 | IDN, B30 | The wordmark's display master at 16 px tall on screens of 1.25 and 1.5 | C to T is under one device pixel | The display master from 2x at 16 px tall | The main session rules; under Requests | Open |

## Tested

- Each candidate's figures by script, from its own outline. `candidate-masters/measures/`: `20261215_C1-Measures.json` to `C5`, `B35`, `Proof-Measures` and `Places-Measures`.
- C4: each of the 13 files the script writes differs from its master in the one run of path text and in its title, by a character comparison.
- C2: 20 of 20 stem and bar edges on whole pixels in each master (0 of 20 today); the twins by their outlines.
- C5: the outlining method against the master's two labels, 0.01 units and 0.05 percent of area.
- C3: L7's outlined words against the live words in Chromium.
- B35: CL-032 goes from 162 to 143 ink pixels and CL-039 from 169 to 157, the finding's figures; each 48 px fit's ink box, count and ground regions.
- The proof sheets in Chromium at 1x and 2x on Newsprint and Charcoal, 157 pictures, and the wordmark sheet at 1.25, 1.5 and 2.
- Pixel measures on those captures, listed on each of the board's cards.
- The browser's own noise for C4's count: the original drawn twice at one place, 0 pixels.
- Forced colors on 26 candidates, light and dark: no pixel off the line from the ground to the text color, none red, 21 to 1.
- The landing tool in scratch mode on a scratch copy: 90 files written; and its check that the map and the folder agree, 58 and 58.
- The identity generator in two scratch copies, one with today's masters and one with the candidates: 73 specimens each.
- The kit's build of A06, A29, A33, A38 and A44 in scratch with the candidates: 0 faults each.
- The home link's displayed drawings with a dense drawing added, at 390 and 360 px on 1x and 2x, at 1440 px on 2x, and in print: 1 each.
- The board, after the fix turn: its text check with no fault, and its browser check, run last at 23:30 UTC, at 1440, 390 and 360 px in both themes: axe 0, no sideways scroll, 14 links and none broken, 174 pictures all loaded and none drawn larger than its size. By my own script on the final page: no picture at any size but its own at 1440 or 390 px; 3 in a scrolling box at 1440 px and 151 at 390 px.
- The wordmark at 16, 20 and 24 px tall and the lockmark at 24 and 48 px, at 1.25 and 1.5 device pixels to the CSS pixel, by capture and by eye.
- A look at every card of the built board at 1440 and 390 px, on whole-page pictures reduced to a third and to a half, with every picture decoded: each card's order, that each picture drew, that pairs stand side by side at 1440 px and wide pictures scroll at 390 px. The Red-Black enlargement and the avatar tile changed after that look; I looked at the first as a file and measured both on the page.
- `git status` on `work/build/assets/`: no change.
- By eye: every sheet's captures as I made them, the four fits enlarged, and the 41 symbols at 2x enlarged twice.

## Not tested

- Nothing was printed and no press file was opened.
- Safari, Firefox, a real phone.
- The wordmark between 1x and 2x at any size but 16, 20 and 24 px tall, or any density but 1.25, 1.5 and 2.
- The email's masthead picture in the kit's own build with L3's print lockup; it is drawn on a proof sheet.
- The guide's whole page with a candidate in it, and the guide's own check on any candidate.
- Chapter 09's plates and the sprite with the 48 px fits; the line through `--oa-icon-line`, which Engineer I tried in scratch and I did not.
- The opener's phone form for C6 at 390 px; the kit's cards with the floor.
- The light contrast theme on a candidate in a web page (R14's second proof).
- A screen reader on the masthead; my count is of displayed named images.
- Rule 08.2's feed test in the guide's own form (`promotion_c_identity.py feed`).
- The studio's likeness test on the four fits, and the fits beside their 24 px versions.
- Single pixels on the built board's page. My look at the page was on reduced pictures; the pixels were read on each capture as it was made.
- The landing tool's `--mode land`. It was read and never run.
- Slips in the room's rule 8: the generator run named in Status, and several times the gate was read in one call with a command that opened no browser. In the fix turn each browser run followed a gate read alone.
