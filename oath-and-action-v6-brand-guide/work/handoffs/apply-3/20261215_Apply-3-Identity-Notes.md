# Apply 3: the identity designer's notes

Oath & Action Brand Guide, Edition 06. December 15, 2026. Written by IDN, the identity designer of Apply 3, working under the design director's role file. Scratch: `/tmp/claude-0/s/631483370166/scratchpad/a3/IDN/`.

The locked identity stays in force. I write nothing under `work/build/assets/`. Every drawing below is a candidate in `work/boards/apply-3/candidate-masters/`, titled as a proposal.

## Status

- Started 21:04 UTC. Read the brief whole, the role file, the findings for C1 to C6, B35 and B30, the creative director's rulings, DR-466, DR-467 and DR-330, and the identity builder's notes.
- 21:05 UTC: "Specs" first written, from the findings and the files on disk. Rows marked "to confirm" are confirmed or corrected as each candidate is drawn.
- 21:13 UTC: the main session's message read. The accessibility lead's rulings R11 to R14 read. The C6 card carries a second, separate ask by name (a B under large-scale size takes the headline's ink on every ground).
- 21:27 UTC: every candidate drawn by script and measured: C4 (13 files), C1 (6), C2 (12), C5 (2), C3 (14), B35 (8 fits in two editions, 2 small fits, Search). 66 files in `work/boards/apply-3/candidate-masters/`, measures in its `measures/` folder. Next: the proofs at actual sizes, then the real places, the landing list and the board.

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

To come: the landing list.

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
