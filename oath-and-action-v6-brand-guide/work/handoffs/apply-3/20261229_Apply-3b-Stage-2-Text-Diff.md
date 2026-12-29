# Apply 3b: the text diff of stage 2, the opening page against the page at commit 42d25494

Oath & Action Brand Guide, Edition 06. December 29, 2026. Written by the editor (ED) for the main session and for Dustin. It answers one question: did any word a reader sees or hears move in stage 2 that no row, decision or engineer's named line accounts for?

## Not mapped

**None.** Each of the 66 changed units is mapped below to the row or decision that made it, and so is the one changed script. No unit is guessed: where a unit holds more than one change, every run in it is named.

## The two builds and the tool

- Old: `/tmp/claude-0/s/430769914178/scratchpad/open/guide.html`, the strict build of commit 839c165a at this chat's opening, 15,640,448 bytes, built at 18:00 UTC (D5-752).
- New: `/tmp/claude-0/s/430769914178/scratchpad/clean2/out/guide.html`, the page at commit 42d25494, stage 2's close, 15,659,813 bytes, built at 21:28 UTC.
- The diff: `work/handoffs/apply-3/20261229_Apply-3b-Stage-2-Text-Diff.json`, made by the main session with `work/build/scripts/apply/apply_text_diff.py`. The tool cuts the page into units by id and reads text, alts, labels and titles, the strings of JSON data, and one hash for a unit's other scripts. It does not read a word a style sheet prints, a word a script makes when the page runs, or a change of white space alone.

## The counts

| What | Count |
|---|---|
| Units compared | 1,610 in each page |
| Units with words that moved | 66 |
| Runs of words that moved, by the tool's count | 376 |
| Ids added, ids removed, units in another order | 0, 0, 0 |
| Units with a changed inline script | 1, `page` |
| Units with a change of white space alone | 0 |
| **Units mapped** | **66 of 66** |
| **Units not mapped** | **0** |

## How to read the table

“Runs” is the tool's count for the unit. “What left” and “What arrived” give the words in short; the row named in the last column holds them whole. J, K, N and I rows are in the editor's notes, `20261229_Apply-3b-Editor-Notes.md` (I19b and the first forms of J rows in `20261215_Apply-3-Editor-Notes.md`). C1 to C6 and B35 are Dustin's answers DR-492 to DR-499; option a is DR-500; T1 and T5 are DR-501 and DR-502; N1 to N16 are DR-508; A28 is DR-509; the home page's icons are DR-510. “Files line” means the list of file names a rule prints: each new name is a landed master of commit 823f7d44 (D5-755), and the decision named is the one that changed that master.

## The changed script

**`page`: the chart kit's script, one of the page's 155 inline scripts.** I compared all 155 one by one: 154 are the same and one differs, in one stretch of 3,435 characters. That stretch is the chart card's own copy of the lockmark, `LOCK48` in `work/build/chart-kit/forms/social-data-card.js`, which now holds the smooth display master's outlines, and the attribute the sign-off carries, `data-oa-sign-off="lockmark-smooth-display-at-96"` where it read `lockmark-48-at-96`. C1 (DR-492); Engineer M's Status line of 18:49 UTC. The tool reads no word in it.

## The 66 units

### The shell and the front

| Unit | Runs | What left | What arrived | The row or decision |
|---|---|---|---|---|
| `masthead` | 1 | (none) | One more label, “Oath & Action” | The masthead's third drawing, the display wordmark, as a named image (R-A, the accessibility lead's R11; Engineer S's Contracts, 3) |
| `colophon` | 1 | “18:00” | “21:28” | The build's own time |
| `fig-s-proofs-social` | 4 | “96 px, the 48 px master drawn at exactly twice its size”; “52” and “22” red pixels | “96 px from the smooth display master”; “42” and “20” | C1. The row is Engineer M's line 2, in J9's words, signed; the figures are the feed test run again on the new sign-off (Engineer M's line 5) |

### Chapter 01, Purpose, and chapter 02, Voice

| Unit | Runs | What left | What arrived | The row or decision |
|---|---|---|---|---|
| `rule-01-4` | 1 | Files line: the 24 px wordmark's White twin dated 20261028 | The same file dated 20261229 | C2 |
| `purpose-specs` | 1 | The same name in the chapter's list of files | The same | C2 |
| `rule-01-18` | 2 | “it;” and “red” | “it, or the headline sets in H3 or smaller on Newsprint;” and “red; in H3 and smaller on Newsprint, in the headline’s ink (Rule 04.3)” | N11 and N12 (C6) |
| `fig-s-01-18-correct` | 3 | Caption “ExtraBold, and ampersand B carries the red.”; alt “only ampersand B is red.” | Caption “ExtraBold. Ampersand B carries the red at the section size, and on a phone, in H3 on Newsprint, it takes the headline’s ink (Rule 04.3).”; alt “Ampersand B is red from 48em wide and Charcoal on a phone.” | J50 and J51 (C6) |
| `fig-s-01-18-failure` | 1 | Alt “also set in red” | “set in red” | J52 (C6) |
| `fig-s-01-20-failure` | 1 | Caption “The red ampersand” | “The ampersand” | J49 (C6) |
| `fig-s-02-27-correct` | 1 | Alt “Each ampersand is ampersand B in red.” | “Each ampersand is ampersand B, red from 48em wide and Charcoal on a phone.” | J53 (C6) |

### Chapter 03, Identity

| Unit | Runs | What left | What arrived | The row or decision |
|---|---|---|---|---|
| `identity` | 1 | “The wordmark keeps the width” | “At display size the wordmark keeps the width” | J12 (C2) |
| `rule-03-1` | 7 | “The masters hold the wordmark’s one width”; the three master rows' “From”; the three file names dated 20261028 | J11's sentence on the two small masters; the three rows by screen; the three names dated 20261229 | J11, J14 as corrected for option a, and the Files line (C2, C4) |
| `rule-03-2` | 23 | The L3 row's “where it is 282 px wide”; L3's three builders lines; the two lines that told a builder to build L4 to L7; six file names | N2's row; N1's three lines; J16's line with J43's sentence for L6; J17's line for L7's files; thirteen file names | N1, N2, J16, J17, J43 (C3, C1, C2, C4) |
| `fig-s-03-lockups` | 4 | “L1, S1, L3 and L8 are masters; L4, L5 and L7 are built from the approved masters on our fifth edition’s layouts.” | “L1, S1, L3, L4, L5 and L8 are masters. L7 has a master file for each pillar, and at this width a 1x screen builds it from the wordmark’s 24 px master (Rule 03.2).” | J47 (C3) |
| `rule-03-4` | 9 | “tall.”; the builders line's two sentences on the lockmark | Option a's clause for the wordmark; the lockmark's ranges by screen | J34 (DR-500) and J37 (C1) |
| `fig-s-03-minimums` | 19 | Three cells that gave one screen's ranges; the lockmark's two cells | N14, N15 and N16; the lockmark's cells by screen and its print cell from the two smooth masters | N14 to N16; Engineer M's line 1, signed (C1) |
| `rule-03-5` | 1 | Files line: three White twins dated 20261028 and 20261107 | The three dated 20261229 | C4 |
| `rule-03-6` | 17 | “L3 from its masthead master: ... the lockmark’s 48 px master at 48 px.”; “each of those two widths”; four rows; file names | J38's sentence; J35's sentence; J15's four rows; the names dated 20261229 with the display master added | J38, J35, J15, J39 (C1, C2, DR-500) |
| `fig-s-03-6-correct` | 6 | Tag “Email, 600 px: L3,”; caption “the site at 1440 px, the site on a 390 px phone and a 600 px email header, each from the master drawn for its height.” | Tag “Email, 600 px: L3’s print master,”; J6c's three sentences | J6d and J6c (C1; R-C) |
| `rule-03-7` | 1 | Files line: L8 dated 20261028 | L8 dated 20261229 | C4 |
| `identity-specs` | 1 | The chapter's list of files, twelve names | Nineteen names: the landed ones and C3's seven | C2, C3, C4 |

### Chapter 04, The Ampersand and the hinge

| Unit | Runs | What left | What arrived | The row or decision |
|---|---|---|---|---|
| `fig-s-04-opener` | 2 | Caption “on its line.”; alt “its red B leading the second line, in the title style at 56 pixels, or in H3 at 26 pixels on a phone” | “on its line and B takes the headline’s ink.”; the alt with B red in the title style and Charcoal in H3 | J23 and J44 (C6) |
| `rule-04-1` | 2 | “tall.”; B's display master dated 20261028 | The clause “inside the wordmark, B follows the wordmark’s master, and a wordmark 16 to 19 px tall keeps its 16 px master on a screen under 2x (Rule 03.4).”; the name dated 20261229 | J34 for Rule 04.1 (DR-500, R-E); Files line, C4 |
| `fig-s-04-2-correct` | 1 | Alt “with one red ampersand” | “with one ampersand, in the headline’s Charcoal” | J46 (C6) |
| `rule-04-3` | 8 | The “Master” row's three ranges without a screen; the keyline row's “On Newsprint, ... none on White or Charcoal” | Two new sentences in the paragraph; the “Master” row on a 1x screen with every other screen sent to Rule 04.1; the keyline row by type style | J21 (C6), J24 (DR-498), J32 (T5, DR-502), J20 (C6) |
| `fig-s-04-3-correct` | 4 | “with a 1 px Charcoal keyline drawn inside it on Newsprint.”; the alt's one red B for all three | “In the title and section styles B is red with a 1 px Charcoal keyline drawn inside it, and in H3 it takes the headline’s ink.”; the alt by headline | J22 and J45 (C6) |
| `fig-s-04-3-failure` | 1 | Tag “True size, 358” | “True size, 390” | Engineer M's Request 3, register row EM3b-3: the card's headline sets in the section style under C6 (DR-497), and the card is 390 px wide to hold it |
| `fig-s-04-3-corrective` | 1 | The same tag | The same | The same |
| `rule-04-5` | 2 | “IMPACT”; two file names | “IMPROVE, the mission’s two verbs,”; the two names dated 20261229 | J18 (C5); Files line, C4 and C5 |
| `fig-s-04-5-correct` | 2 | “IMPACT” in the alt and in the master's label | “IMPROVE” in both | J19 (C5) |
| `rule-04-6` | 2 | “(Rule 03.4)”; the badge dated 20261028 | The clause on the end mark's drawings; the badge dated 20261229 | J33 (T5, DR-502); Files line, C4 |
| `rule-04-7` | 2 | “ink”; B's display master dated 20261028 | “weight”; the name dated 20261229 | I19b (R-D); Files line, C4 |
| `rule-04-8` | 1 | B's display master dated 20261028 | The name dated 20261229 | Files line, C4 |
| `ampersand-specs` | 3 | Four names in the chapter's list of files | The four dated 20261229 | C4, C5 |

### Chapter 05, Color

| Unit | Runs | What left | What arrived | The row or decision |
|---|---|---|---|---|
| `rule-05-3` | 2 | “red.”; the 16 px wordmark dated 20261028 | “red; in H3 and smaller on Newsprint it takes the headline’s ink (Rule 04.3).”; the name dated 20261229 | N13 (C6); Files line, C2, carried by the systems chain (R-F, D5-756) |
| `color-specs` | 1 | The same name in the chapter's list of files | The same | C2 |

### Chapter 08, The lockmark

| Unit | Runs | What left | What arrived | The row or decision |
|---|---|---|---|---|
| `rule-08-1` | 41 | The paragraph on four masters; the why's three figures and its lines on the 96 px block; the basis; six rows on the fifth edition's drawing; the builders line; the old display master's name | J1's paragraph; J2's why; J3's basis; J4's eight rows; J5's builders line and the two smooth masters' names | J1 to J5 (C1) |
| `fig-s-08-1-correct` | 30 | The construction's figures for a field of 123.5 units; five labels; the caption's “its four masters”; the alt | The figures for a field of 48 units; nine labels by screen; J6a's caption; J6b's alt; two more small alts for the smooth masters | J6a, J6b; the labels are Engineer M's line 4, signed (C1) |
| `rule-08-2` | 37 | “the master made for that size.”; the card's sentence on twice the size; the why's “on whole pixels ... or at exactly twice that”; four rows; figures 17, 190, 52, 22 and 48; file names; the builders line's first two sentences | J40; J7; J8; J10's three rows and J9's row; figures 15, 195, 42, 20 and 36; the landed names; J10's three sentences | J7 to J10, J40 (C1); the figures are the feed test run again (Engineer M's line 5) |
| `rule-08-3` | 4 | “each of the four masters”; “The 16, 24 and 48 px masters ... heavier than the display master” | “every master”; “The small masters ... heavier for their size than the display masters” | J36 (C1) |
| `lockmark-specs` | 2 | Three names in the chapter's list of files | The landed names, with the two smooth masters | C1, C2 |

### Chapter 09, Pillar icons, and chapter 10, Symbols

| Unit | Runs | What left | What arrived | The row or decision |
|---|---|---|---|---|
| `pillar-icons` | 4 | “At 16 and 24 px ... with a 1 px line,” | “At 16, 24 and 48 px ..., with a 1 px line at 16 and 24 px and a 2 px line at 48 px,” | N17, typed on the main session's word under B35 (DR-499) |
| `rule-09-1` | 3 | “whole pixels at 16 and 24 px” | The new row “48 px icons”; “whole pixels at 16, 24 and 48 px” | J29; N18, typed under DR-499 |
| `rule-09-3` | 15 | “From 48 px, draw the master.”; rows “24 px”, “48 px and up” and “Line”; the builders line's two stylesheet lines | J25's two sentences; J27's row; J26's two rows and its “Line” row; four file names for the 48 px fits; J30b's builders line | J25, J26, J27, J30b (B35, DR-499) |
| `fig-s-09-3-correct` | 1 | Alt “At 16 and 24 pixels each is a pixel fit, a 1 pixel line drawn on whole pixels.” | “At 16, 24 and 48 pixels each is a pixel fit drawn on whole pixels, with a 1 pixel line at 16 and 24 and a 2 pixel line at 48. At 96 pixels each is its master.” | J30a (B35) |
| `pillar-icons-specs` | 1 | (none) | The four 48 px fits in the chapter's list of files | B35 |
| `rule-10-4` | 12 | The why's last sentence; rows “24 px, by screen” and “Line”; the builders line's two stylesheet lines | J28's why and row; J27's row with Market Power; J30c's sentence and lines | J27, J28, J30c (B35; DR-466 for Market Power) |

### Chapter 12, Graphic devices

| Unit | Runs | What left | What arrived | The row or decision |
|---|---|---|---|---|
| `fig-s-12-index` | 1 | “understand, then impact” | “understand, then improve” | J48 (C5, DR-496) |
| `rule-12-2` | 1 | B's display master dated 20261028 | The name dated 20261229 | Files line, C4 |
| `fig-s-12-watermark-correct` | 3 | “The decision behind the service.” on the plate and in its alt | “Who wrote the contract?” in both | J31 (T1, DR-501) |
| `fig-s-12-watermark-failure` | 2 | The same heading on the plate | The same | J31 (T1) |
| `rule-12-3` | 1 | L8 and its White twin dated 20261028 | The two dated 20261229 | Files line, C4 |
| `rule-12-4` | 1 | B's display master dated 20261028 | The name dated 20261229 | Files line, C4 |
| `graphic-devices-specs` | 1 | Three names in the chapter's list of files | The three dated 20261229 | C4 |

### Chapters 14, 17 and 18

| Unit | Runs | What left | What arrived | The row or decision |
|---|---|---|---|---|
| `rule-14-141` | 2 | “the 48 px lockmark master drawn at 96 px” | “the lockmark’s smooth display master at 96 px” | N10 (C1) |
| `fig-s-17-lever-correct` | 4 | “display master” in a label, twice, in the alt and in the caption | “smooth display master” in each | Engineer M's line 3, signed (C1) |
| `code-c-18-masthead` | 39 | The outlines of the 24 px and 16 px wordmarks; the head comment's “from its 24 px master”; two rules that showed one of two drawings | The redrawn outlines (C2); a third drawing, the display master, as a named image; the rules that show one of three by R-A and option a; two new comments | Engineer S's `c-18-masthead: stable` line of 19:22 UTC and its Contracts, 3 (C2, R-A, DR-500). I signed the three comments in my second run |

### Chapters 20 to 25

| Unit | Runs | What left | What arrived | The row or decision |
|---|---|---|---|---|
| `rule-20-1` | 7 | Rows “Bar, from 64em” and “Under 48em” for one screen | N4 and N5 | N4, N5 (C1, DR-500) |
| `rule-20-3` | 2 | “the lockmark’s 24 px master,” | “the lockmark at 24 px, from its 24 px master on a 1x screen and its smooth small master on every denser screen,” | N6 (C1) |
| `fig-s-20-9-correct` | 2 | Newsprint shares “77.6” and “71.0” | “77.7” and “71.1” | DR-510: the kit's measured shares of the home page's first screen and of its pillar row, each a tenth higher with the icons' heavier drawing (Engineer K's “Step C, DR-510”) |
| `rule-20-10` | 2 | “the lockmark’s 48 px master at twice its size,” | “the lockmark’s smooth display master at 96 px,” | N3 (C1) |
| `rule-22-2` | 5 | “the 24 px master filling the file’s height”; “inside the 24 px master’s range” | “the display master, centered, its capitals 264 px tall”, with Charcoal “1.13 times” the capitals' height; the clause gone | N7 and N8 |
| `fig-s-22-2-correct` | 1 | “Clear space, 1.0x,” | “Clear space, 1.13x,” | N9 |
| `rule-22-3` | 3 | “L1 from the 24 px master, 707 px wide”; “inside the 24 px master’s range” | “L1 from the display master, 689 px wide”; the clause gone | DR-509 (Engineer K's “Step B, DR-509”); both rows signed in my notes |
| `fig-s-24-opener` | 9 | Nine pictures' weights in KB: 375, 409, 321, 390, 283, 344, 358, 340, 309 | 377, 410, 322, 391, 284, 345, 360, 341, 310 | C1: the brief's page pictures were built again with the smooth lockmark in each page head, and the plate prints each file's weight (Engineer K's “Moved exports”, A44) |
| `fig-s-25-9-correct` | 1 | The poster's “Inks: 4;” | “Inks: 5;” | C1: in L3's print master the lockmark's links are filled bars, which print as Stone in four inks where the fifth edition's hairlines took black alone (Engineer K's register row EK3b-1). The plate prints the preflight's own count |

## N1 to N16 as landed (DR-508)

I checked each against the built page's text and the built chapters, not against the diff's runs alone.

| Row | Landed word for word? |
|---|---|
| N1 | Yes: Rule 03.2's three L3 builders lines read as the table gives them |
| N2 | Yes |
| N3 | Yes |
| N4 | Yes |
| N5 | Yes |
| N6 | Yes |
| N7 | Yes |
| N8 | Yes: the clause is gone and the rest of the row stands |
| N9 | Yes: “Clear space, 1.13x, at each side” |
| N10 | Yes |
| N11 | Yes |
| N12 | Yes |
| N13 | Yes |
| N14 | Yes |
| N15 | Yes |
| N16 | Yes |

N17 and N18 were not part of DR-508. Engineer S typed them on the main session's word under DR-499, and both read as the table gives them.

## What this read cannot see

- A word a style sheet prints, a word a script makes when the page runs, and a change of white space alone: the tool reads none of them.
- A drawing that changed under words that did not. The export proof and the engineers' pixel proofs cover those.
- The page as a reader sees it. I opened no browser.
