# Apply 3b: the design director's notes

Oath & Action Brand Guide, Edition 06. December 29, 2026. Written by the design director (DD) for the main session. This file holds the look at stage 2 as built: commit 42d25494, its clean build `S/clean2/out/guide.html`, and the exports in `work/build/exports/phase-4/`, each beside today's (commit 839c165a) and beside its candidate on the identity board. `S` is `/tmp/claude-0/s/430769914178/scratchpad`. My scratch is `S/a3b/DD/`; the pairs a later board can use are in `S/a3b/DD/pairs/`, listed in `S/a3b/DD/pairs/INDEX.md`.

## Status

- 21:30 UTC: started. Read `CLAUDE.md`, the brief, the role file, the first sitting's 20 rules, DR-492 to DR-510, and the Status, Requests, Moved exports, Not made, Tested and Not tested sections of the three engineers' notes. No file in the repository is changed but this one.
- 21:40 UTC: the exports read first, since the browser gate said WAIT for about 15 minutes (the quick check and another owner's checks held two browsers). Engineer M's and Engineer S's own captures of their builds served for a first read of the plates.
- 21:46 to 22:06 UTC: three capture runs on `S/clean2/out/guide.html` and one on the home page's export, each after the gate's OK, one browser, one tab, 12 pictures or fewer. The first run's pictures came out blank through a fault in my own script (the clip was set against the window where the browser wanted the page), so I stopped it, mended the script and ran again; no picture of that run is used.
- 22:07 UTC: **done.** One Must (L1, the email's masthead picture on a 1x mail client), no other fault in a landed drawing's placement, five rows under Not made. Stage 2 reads as its candidates drew it everywhere else I looked. Nothing is half done.
- 00:17 to 00:22 UTC, December 30: **the look at stage 3 (B26), done.** No Must. One Should (S1, a figure in Rule 06.4's row to measure again). The section is "The look, stage 3" at the end of this file; the pairs for the closing board's B26 card are in `S/a3b/DD/pairs3/` with `INDEX.md`. The gate read WAIT (the guide check's self-test), so I opened no browser: the guide's plates are read on Engineer G's photographs.

## The look, stage 2

One list. A code, Must or Should, the owner, the file, what is wrong, the exact fix.

| Code | Weight | Owner | File | What is wrong | The exact fix |
|---|---|---|---|---|---|
| L1 | Must | EK | `work/build/app-kit/renderers/email.mjs`, the masthead picture (`masthead: { ... draw: () => mark(L3P, { cls: 'em-mk', width: L3P_W, height: 48, ... }) }`), which writes `20261128_Email-Masthead-L3-564x96.png` | On a mail client at 1x the masthead's lockmark draws its three vertical links as two half-strength columns each, beside horizontal links that are one whole row. Measured in the export: the 564 px file holds each vertical link on three columns (levels 48, 217 and 186 at x 464 to 466, 502 to 504 and 540 to 542) and each horizontal link on two whole rows (217 and 217 at y 8 to 9, 46 to 47 and 84 to 85). In the 600 px and 375 px captures, which a client draws at half size, each vertical link is two columns at 132 and 102 of 217 and each horizontal link one row at 217. Today's picture, the 48 px pixel master, draws every link whole. The cause is the place of the lockmark inside L3's print master: with the lockup 48 px tall its field starts 228.43 px from the left, so 456.86 px in the file. The pairs: `c1-email-600-1x-masthead-lockmark-x10.png` and `c1-email-375-1x-masthead-lockmark-x10.png` | Place the lockup 0.57 px to the right inside the 282 by 48 px picture (1.14 px of the 564 px file), so the lockmark's field starts at x 229 of 282. Each vertical link then fills two whole columns of the file (466 to 467, 504 to 505, 542 to 543) and one whole column at half size, as the horizontal links do now. The lockup ends at x 277.0, inside the picture's 282 px. No master changes and the picture keeps its size. The figures are arithmetic from the measured columns; EK proves them on the rebuilt file with the same two rows of pixels. It moves the masthead picture and the four captures that show it, inside the masthead's box. Since no board showed Dustin the email on a 1x screen, show him this pair, today, built and mended, on the closing board. If he later approves row DD3b-1 below, this offset comes out again |

That is the whole list. I found no other place where a landed master is drawn in the wrong file, at the wrong size or in the wrong place.

## Right as built

Each line says what I looked at and where the picture is. "Equal" means equal pixel for pixel by a script.

**1. C1, the smooth lockmarks.**
- The card's 96 px sign-off (Instagram post S95, 1080 by 1350): the smooth display master with round nodes and whole links, in the box the 48 px master held at twice size. `c1-card-signoff-96px-x4.png`.
- The brief's cover: L3's print lockup. The built crop equals the identity board's picture `C1-Brief-Cover-Lockup-Proposed` (0 of 102,000 pixels differ). `c1-brief-cover-l3-192dpi-x2.png`.
- The brief's running head, page 3: the smooth small master, links whole. `c1-brief-running-head-lockmark-192dpi-x8.png`.
- The poster: L3's print lockup, and its lockmark now carries the weight to stand beside the wordmark at that size. `c1-poster-l3-x1_5.png`, `c1-poster-lockmark-x4.png`.
- The email footer's lockmark picture: equal to the board's `C1-Email-Footer-Lockmark-Proposed` (0 of 2,304 pixels differ). In the 600 px capture it draws whole. `c1-email-footer-lockmark-48-x8.png`, `c1-email-600-footer-lockmark-x10.png`.
- The email's masthead picture: the drawing is the board's (same lockup, same proportions; the board drew it on Newsprint and the kit draws it on Charcoal, its real ground). Its 1x reading is fix L1.
- The site's bar at 1440 px on a 1x screen: equal to the board's `C2-Home-Masthead-1440-Lockup-Proposed` (0 of 21,600 pixels differ). On 1.5x, 2x and 3x the bar draws L3's print lockup, one drawing shown (`built-site-bar-1440-densities.png`); see row DD3b-1 for the softness of its vertical links.
- Chapter 08: `s-08-1-correct` as Engineer M built it, read on its capture of its own build (the construction at 240 px, then the grid of masters by screen, marks standing on one base line in each row); `s-08-2-correct` and `s-08-opener` change in the sign-off alone, by the same master the card export shows.
- The site's foot at 390 px, 2x: the smooth small master (`built-site-foot-390-2x.png`).

**2. C2, the wordmarks.**
- The guide's masthead at 1x: the 24 px master at 1440 and 390 px, the 16 px master at 360 px, every stem whole (`mast-guide-390-360-1x-x3.png`, `mast-guide-1440-densities.png`).
- The display wordmark as the masthead's third drawing at 1.5x, 2x and 3x: smooth, 217.4 px wide at 24 px tall (`mast-guide-1440-densities.png`; the 1.5x picture there was made by changing density without a reload, and the accessibility lead's own run on a fresh 1.5x screen reports the same drawing shown).
- Option a at 360 px: the guide's masthead draws the 16 px master at 1x and the display master, 144.9 px wide, at 2x (`mast-guide-360-1x-2x.png`). The site's bar draws the 16 px master at 1x and at 1.5x and the display master at 2x (`built-site-bar-360-option-a.png`). At 1.5x the 16 px master holds its stems, as the board's picture said it would.
- The site's bar at 390 px, 1x: equal to the board's `C2-Home-Masthead-390-1x-Proposed` (0 of 24,960 pixels differ). At 360 px the redrawn 16 px master: `c2-site-bar-360-1x-wordmark16-x7.png`.

**3. C3, the lockup files.**
- `s-03-lockups` (Engineer M's capture of its build): L4 and L5 from their files, L7 built from the 24 px master at 294 px as its note says, L3 the masthead master. It reads as the board's plate.
- `s-03-l6` on the clean build: L6's file with the White smooth display lockmark, which now holds its place beside the wordmark where the fifth edition's thin drawing fell away. At 1440 px the 932 px plate hangs into the page's margin and shows whole (`built-c3-s-03-l6-1440-1x-full-width.png`; beside today's, `c3-s-03-l6-1440-1x-today-built.png`, where both captures are clipped to the column).
- `s-03-opener` on the clean build, after the main session's mend: its wide L1 is the display master, 400 px wide, smooth, the same width as L5's wordmark below it, and the sheet reads as one family (`built-c3-s-03-opener-1440-1x.png`).

**4. C4 and C5.**
- B's straight edge on the brief's cover crop, where B is largest: the bow is gone and the edge is one line (`c4-brief-cover-b-inner-edge-192dpi-x2.png`). The same on the avatar tile at 1080 px (`c4-avatar-1080-b-edge-x5.png`) and the back cover (`c4-brief-back-cover-b-edge-x5.png`). On the poster B stands only inside the wordmark, where the move is 6 pixels by the export proof.
- `s-04-5-correct`: IMPROVE under ACTION in the display master, the compact masters unchanged (Engineer M's capture of its build).

**5. C6.** See the rulings below. `s-04-3-correct`: the third headline's B in Charcoal, the first two red with their keyline. `s-04-opener` on a phone: the H3 form with B in the headline's ink and the label that says so.

**6. B35.**
- The 48 px row at 1x: the four fits, hard pixels, at the weight of the bold word beside them (`b35-s-01-pillars-row-1440-1x-x4.png`, chapter 01's figure in Engineer S's build). The fit boxes stand on fractions of a pixel across the row (x 218.63, 376.44, 555.94) and still draw whole.
- The 48 px row at 2x on the clean build: each master at the heavier line, and the 24 px row under it at its lighter one, on Newsprint and Charcoal (`built-b35-s-09-1-correct-1440-2x.png`, and Engineer S's capture of its own build, which shows the same). The row reads as the board's `B35-Pillar-Row-48px-...-2x-Proposed` by eye.
- On the built page every pillar icon drawn at 48 px but one holds the switch: 75 drawings in 11 plates, counted by a script over `S/clean2/out/guide.html` (ruling 8b).

**7. The three things no board showed.**
- **DR-509, the Substack welcome image:** the display master, centered. Its ink stands 336 px from the left and 336 from the right, 278 from the top and 278 from the foot, measured on the 1,360 by 630 px file. It reads lighter and cleaner than the 24 px master did at 3.2 times its size, where the pixel master's whole-pixel stems had turned to steps. I pass it. `dr509-substack-welcome-image-half.png`, `dr509-substack-welcome-image-wordmark-actual.png`, `dr509-substack-welcome-page-wordmark-x2.png`.
- **DR-510, the home page's pillar icons:** at 1x the four fits, at 2x the masters at the heavier line; both stand at the weight of the 28 px bold word beside them, where the thin master looked like a caption's icon beside a headline. I pass it. `dr510-home-1440-light-pillar-row-actual.png`, `dr510-home-1440-dark-pillar-row-actual.png`, `built-dr510-home-pillars-1440-2x.png`, and Engineer K's `S/a3b/EK/stepC/look-icons.png`.
- **Rule 03.6's email view on L3's print master** (`s-03-6-correct`, `built-s-03-6-correct-1440-1x.png` and Engineer M's second capture): the view draws the print lockup with the smooth lockmark, its tag says so, and in the plate the lockmark's links are equally soft both ways (two pixels each, about three quarters and one quarter), so it shows no uneven grid. I pass it. If L1 is made, the plate needs no change: it shows the master, and the offset belongs to the picture.

## Rulings

### Ruling on 5: C6 on the guide's page

**(a) Rule 04.3's failure card and its corrective twin at 390 px wide: right as built.** At a 390 px window the card runs from one edge of the window to the other and nothing is cut: the flag with its cross, the Illustrative label, the headline on two lines, the button (`built-c6-s-04-3-390-window-full-width.png`; my first capture clipped to the figure's 350 px column and made the card look cut, which it is not). At a 360 px window the frame scrolls sideways from the card's left edge, and the page says so in its own words, "Wider than this column. Scroll the frame sideways to see all of it." (`built-c6-s-04-3-failure-360-window-x2.png`). The label "True size, 390 px wide" is true. At 1440 px the card teaches better than today's: a 44 px headline with its red B over a red button is two working reds no reader can miss. What it costs: on a 390 px phone this one card and its twin touch both edges where every other card in the chapter keeps 16 px, and the chapter's own note says cards are drawn at a phone's 358 px column. That is a fair price for a failure plate, and DR-497 names the style. If the main session wants the two cards back at 358 px, the only honest way is a shorter second phrase, which is the editor's and is row DD3b-4.

**(b) The opener of chapter 04 on a phone, Rule 04.2's two cards, and the eight hinge plates of chapters 01 and 02: each still reads as a hinge headline, and each failure plate still teaches one fault.** B is its own drawing, lighter than the ExtraBold words and with its own shape, and it stands where the two noun phrases meet, so the join reads without the red. It is quieter on a phone than on a desk, which is what C6 chose.

| Plate | On a phone, as built | Verdict |
|---|---|---|
| `s-04-opener` | The H3 headline with B in Charcoal, under the red display B in its own frame | Reads as a hinge; the frame's red B keeps the chapter's subject |
| `s-04-2-correct` | The link card: B in Charcoal in the headline, the wordmark's red ampersand at the foot | Still one ampersand moment and one red |
| `s-04-2-failure` | The same card with the cropped B and the second B beside the wordmark | One fault, too many ampersands. The caption's count of three still holds |
| `s-01-18-correct` | "The overtime rule & the paycheck." in one ink | Reads as a hinge |
| `s-01-18-failure` | The second phrase in red, B in Charcoal | One fault, and clearer than today, where the red B and the red phrase stood side by side. The caption's "the ampersand no longer stands out as the join" is true of what is drawn |
| `s-01-19-correct`, `s-01-19-failure` | The two route headlines; "Us & them." | Each reads as a hinge; the fault is in the words alone |
| `s-01-20-correct`, `s-01-20-failure` | The stock trading headline with its deck and source; "The left & the right." | The same |
| `s-02-27-correct`, `s-02-27-failure` | Four headlines; two headlines with the old edition's credit | The same. In the correct plate B opens the second line in three of four headlines and still reads as the join |

At 1440 px these plates keep the section size, where B is red with its keyline (Engineer S's measured colors, `boxes-1440-1x.json`).

### Ruling on 8a: Engineer K's row EK3b-1, the lockmark's links on the press PDFs

**The press build is right as built. It is a row for a printer and no Must for this chat.** Spec 14 of the first sitting (B27) sends a Stone hairline to the black plate, and its last row says a mark keeps the four-color build. The lockmark's links are part of a mark. Before the landing the cover's lockmark was the one place where the tool read a mark's parts as hairlines, because the fifth edition's master drew its links as strokes; the ten running heads' lockmarks have printed their links as Stone bars in four inks, 0.75 pt wide, since B27 was built. So the landing made the cover, the poster and the running heads print alike, by the spec's own row. `press_pdf.py` needs no change now, and the six fewer black-plate lines in each file are the count of the cover's and the poster's links.

What a printer must answer before a job runs, and the register row should say: whether a Stone line under 1 pt in four inks (C59 M43 Y29 K36; 0.7 pt on the brief's cover, 0.75 pt wherever the lockmark prints at its 0.25 in minimum) holds at the job's screen and register. If it does not hold, there are two courses, and each changes how an approved master prints, so each is Dustin's: the lockmark's links from the black plate alone at the width the master draws (the press build would then read a filled Stone bar under 1 pt inside a mark as it reads a stroke, and keep its width, where B27 narrows a rule to 0.5 pt), or a larger print minimum for the lockmark. The poster's links, 2.1 pt, are over the limit either way and keep their build.

### Ruling on 8b: a pillar master alone at 48 px

Rule 09.3's new row reads: at 48 px, the 48 px drawing, its fit under 2x and the master with its line at 5.33 units from 2x; over 48 px, and inside a tile, the master as it is.

| Place | What it draws now | Ruling |
|---|---|---|
| `web-site.mjs`, `cl48()`: the home page's four cells (A06), and through its plate the guide's `s-20-opener` (6 drawings), `s-20-5-correct` (4) and `s-20-6-correct` (24) | The 48 px switch, since step C | Right as built (DR-510). Engineer S's request named these plates before step C; on the clean build each holds the switch in every 48 px drawing |
| `phase4_ch20_build.py`, `s20_5_failure()`: Rule 20.5's failure plate, Explain at 48 px | The 48 px switch | Right as built: the plate keeps its one fault, the missing edge |
| `report-page.mjs`, `.rp-pillar`: the brief's section opener | A master file at 96 pt in print | Covered: over 48 px, and print |
| `web-site.mjs`, `cl24()`: the 24 px rows and the atlas pages | The 24 px switch | Another size; nothing to rule |
| Every other page export in `exports/phase-4/` | No pillar icon at 48 px (a script over the 12 HTML exports finds four 48 px pillar drawings, all on the home page, all with the switch) | Nothing to rule |
| The guide's `s-10-1-correct` (Rule 10.1's table of the six families, chapter 10, Engineer S's), which is no kit plate but turned up in the same search | Track's master alone at 48 px, with the master's own 1.26 px line, beside a topic symbol and an atlas symbol drawn the same way | **A fault by the row's words:** it is a 48 px pillar icon outside a tile. No answer names the plate, so it is row DD3b-2 and no fix |
| On the guide: `s-09-3-correct` (four masters at 96 px), `s-09-4-correct` (128 px), `s-10-9-correct` (64 px), `s-09-3-failure` (a master scaled to 16 px, the fault it teaches) | The master | Covered: over 48 px, or the plate's own fault |

No tile draws a pillar icon at 48 px anywhere I searched.

## Not made

| Code | Source | Where | What is wrong | Suggested fix | Why not made | Status |
|---|---|---|---|---|---|---|
| DD3b-1 | DD, from the look at C1 | `work/build/assets/identity/lockups/20261229_L3-Horizontal-Print-Master.svg` and its White twin: the place of the lockmark in the lockup | With the lockup 48 px tall, the size the site's bar and the email use, the lockmark's field starts 228.43 px from the left, so its vertical links fall across pixel edges while its horizontal links fall on whole pixels. On the site's bar at 2x each vertical link is three device pixels wide at about 14, 100 and 86 percent beside horizontal links two whole pixels wide; at 3x the same. It is faint at those densities (`built-site-bar-lockmark-2x-3x-1_5x.png`); on a 1x mail client it is plain, which is fix L1 | Move the nested lockmark from x 1038.31 to x 1040.91 in both files, and widen the viewBox from 1256.49 to 1259.09, so the field starts at 229 px when the lockup is 48 px tall and the lockup is 277.0 px wide. The gap between wordmark and lockmark grows by 0.57 px at that size, about one part in 500 of the lockup's width. In print nothing reads differently | It changes a landed master's drawing. Dustin sees the original beside the proposal at actual sizes first (rule 9 of the brief, DR-506) | Open, for Dustin by name |
| DD3b-2 | DD, ruling 8b; B35, Rule 09.3's new row | `s-10-1-correct`, Rule 10.1's table of families (`stage_b_ch10_build.py`, ES) | The Pillar icon row draws Track's master alone at 48 px with its 1.26 px line, where Rule 09.3 now gives a 48 px pillar icon the 48 px drawing | Draw the sample through `glyph()` at exactly 48 px, so it takes the switch. It will then stand heavier than the topic and atlas symbols beside it, which keep their masters at 48 px by their own rules, and that difference is true to the system | FE2-19 names chapter 09's plates and chapter 01's figure, and DR-510 the home page. No answer names this plate | Open, for Dustin by name |
| DD3b-3 | DD, from the look at B35 at 2x | `s-10-4-correct`, the 24 px cell of the size ladder (chapter 10, ES) | Its label reads "pixel fit, line 1 px". On a 2x screen the cell draws the master, with its line at 4.3 units since stage 2, about 0.8 px. The label has been true of a 1x screen alone since the 24 px switch was built (DR-179) | The editor's words, such as "pixel fit on a 1x screen, line 1 px" | It is older than this chat and no answer names it | Open |
| DD3b-4 | DD, ruling 5a; EM3b-3 | `s-04-3-failure`, `s-04-3-corrective` | The two cards stand 390 px wide, where the chapter draws every card at a phone's 358 px column | Only if the main session wants them back at 358 px: a second phrase that sets inside 318 px at 44 px (today's "& your commute." runs 337 px), in the editor's words, in both cards and their alts | The cards pass as built (ruling 5a), and the words are the editor's | Open, no change asked |
| DD3b-5 | DD, ruling 8a; EK3b-1 | The press PDFs of every piece that prints the lockmark under about 0.33 in: the brief's cover and running heads, and the print pieces' feet | The lockmark's Stone links print in four inks under 1 pt wide (0.7 to 0.75 pt) | Ask the printer whether the line holds at the job's screen. If not: the links from the black plate alone at their drawn width, or a larger print minimum, each for Dustin by name | It would change how an approved master prints, and the printer's specification governs | Open, for a printer. It carries EK3b-1 |

## Tested

- Read the three engineers' Status, Requests, Moved exports, Not made, Tested and Not tested sections, the export proof's rows for the exports below, the identity board's manifest rows for C1, and Rule 09.3 and the captions of Rules 01.18, 01.19, 01.20, 02.27 and 04.3 in the built chapter files.
- **Exports, today beside built, cut from the files with a script and opened:** the card's sign-off; the brief's pages 1, 3 and 20; the poster's proof; the email's two footer lockmarks, its masthead picture and its 600 and 375 px captures; the home page at 1440, 390 and 360 px; the avatar tile at 1080 px; the Substack welcome image and page. 29 pairs, listed in `S/a3b/DD/pairs/INDEX.md`.
- **Built against the identity board, pixel for pixel by script:** the brief's cover lockup, the site's bar at 1440 px and at 390 px, the email footer's lockmark. Each equal.
- **The email's masthead links, measured in the files:** one row and one column of pixels through the links, in the 564 px picture and in the 600 and 375 px captures. The figures are in L1.
- **The site's bar at 2x, measured:** one row and one column through the lockmark's links in my capture of the home page's export (three columns at 198, 98 and 116 on the Newsprint bar; two rows at 98).
- **The welcome image's margins,** measured on the file: 336 and 336, 278 and 278.
- **Every pillar icon on the clean build and in the 12 HTML page exports, counted by script,** by size, viewBox and the symbols each draws (ruling 8b).
- **Captures of `S/clean2/out/guide.html` that I made and opened** (my own script, `S/a3b/DD/shoot.cjs`, one load a run, width and density changed through the browser's device settings): the masthead at 1440 px at 1x, 1.5x, 2x and 3x, at 390 px at 1x and at 360 px at 1x and 2x; `s-03-opener`, `s-03-l6` at 1440 px, 1x; `s-04-3-failure`, `s-04-3-corrective` and `s-04-2-correct` at a 390 px window at 1x, full width; `s-04-3-failure` at a 360 px window with its frame's scroll width read (360 of 422, starting at 0); `s-03-l6` at 1440 px, full width; `s-09-1-correct` at 1440 px, 2x. A second run also wrote `s-09-1-correct` and `s-01-pillars` at 1440 px, 1x and `s-10-4-correct` at 2x, saved and not opened (`built-b35-s-09-1-correct-1440-1x.png`, `built-b35-s-01-pillars-1440-1x.png`, `S/a3b/DD/shots/full/`).
- **Captures of the home page's export that I made** (`S/a3b/DD/shoot_site.cjs`, a new screen for each density): the bar at 1440 px at 1.5x, 2x and 3x, at 390 px at 2x, at 360 px at 1x, 1.5x and 2x, with the drawing shown at each read from the page; the pillar row at 1440 px, 2x; the foot at 1440 and 390 px, 2x (the 390 px foot opened).
- **Engineers' captures of their own builds that I opened** (they are not the clean build, and each is named as theirs where I cite it): Engineer M's `s-08-1-correct`, `s-03-lockups`, `s-03-l6`, `s-04-5-correct`, `s-04-3-correct`, `s-03-6-correct` (second run) at 1440 px, and `s-04-opener`, `s-04-2-correct`, `s-04-2-failure`, `s-04-3-failure` at 390 px, each beside its capture of today's page; Engineer S's eight hinge plates at 390 px at 1x beside today's and at 2x, `s-09-1-correct` and `s-10-4-correct` at 1440 px, 2x, `s-01-pillars` at 1440 px, 1x beside today's, `s-10-1-correct`; Engineer K's `look-icons.png`.

## Not tested

- **Most guide plates on the clean build itself.** The gate held the browser for the first 15 minutes, so of the plates only `s-03-opener`, `s-03-l6`, `s-03-6-correct` (captured, not opened; I read Engineer M's capture of the same specimen), the three chapter 04 cards, `s-09-1-correct` at 2x and the masthead were photographed on `S/clean2/out/guide.html` and opened. Chapter 08's three plates, `s-03-lockups`, `s-04-5-correct`, `s-04-3-correct`, `s-04-opener`, Rule 04.2's failure card, the eight hinge plates, chapter 01's pillars figure and chapter 09's plates at 1x were read on the engineers' captures of their own builds, which hold the same specimens unless a later commit moved one.
- **`s-08-2-correct` and `s-08-opener`:** not opened as pictures in any build. I rely on the card export for the one drawing that changed in them, the sign-off.
- **The guide's colophon lockmark by eye** at any density. The accessibility lead's run reports which drawing is shown; I did not photograph it.
- **The 24 px symbols at 2x across all 41, Market Power on its own, the two redrawn 24 px fits and the Search ring:** I opened one 2x plate (`s-10-4-correct`) and no sheet of all 41, and did not compare the two fits and the ring with the board's pictures. Engineer S's sprite check proves the line each draws; the eye has not confirmed it.
- **The board's pictures of the 48 px row against the built row pixel for pixel:** a script for it ran too long and I stopped it. The comparison is by eye.
- **The masthead at 1.5x on a fresh screen.** My 1.5x picture came from a density change without a reload, and so did my 2x and 3x pictures of the guide's page; the home page's export was photographed on a fresh screen at each density.
- **The card's sign-off and the running head against the board's own pictures by script:** the board's crops come from other cards and pages, so the script found no match; both were judged by eye beside today's.
- **Stage 2's lockups L7 as files:** no plate draws one (EM3b-5), so I saw none in place.
- **The press PDFs themselves.** Ruling 8a rests on Engineer K's row, the press tool's own rule text and its code, and Spec 14; I rasterized no press file and read no preflight summary.
- **Today's page, `S/open/guide.html`:** never loaded. Every "today" picture of a plate is an engineer's capture of it or the board's.
- Nothing in forced colors, the dark theme, print, Safari or Firefox, and no real phone or mail client. Densities are Chromium's device scale factor.

## The look, stage 3

B26 as built, against stage 2 (commit a5d18f07): Spec 17's word space, and Spec 17b's form of the pair after r, "the r alone". Stage 2's exports are in `S/stage2/.../exports/phase-4/`; built is the tree's `work/build/exports/phase-4/`. Pairs: `S/a3b/DD/pairs3/INDEX.md`.

### Fixes

| Code | Weight | Owner | File | What is wrong | The exact fix |
|---|---|---|---|---|---|
| S1 | Should | EG, with the editor's words | `work/build/scripts/phase-2/stage_a_systems_ch06.py`, Rule 06.4's row "Letter pairs that touch, tagline at 110 px" | The row reads "2 of 24 at −3 percent; 7 at −4.5 percent; 0 at the font’s own spacing". The tagline holds two pairs after r, "ry" in "country" and "rs" in "answers", and in the title style those two now take no tracking. On the X header, where the tagline sets in the title style, stage 2's r touches its y and the built r clears it (`pair-tagline-x-header`, enlarged). So the count the row prints for −3 percent is probably no longer what the guide and the kit draw. I did not measure it | Measure the tagline at 110 px again as built, with the row's own tool. If the count moved, the editor writes the row so it says which figure is tracking alone and which is the line as drawn, and EG types it. If it did not move, nothing changes |

That is the whole list. No Must.

### Ruling on 6: the ask slide's Illustrative label

**Right as built, no fix.** The label is set in the line it labels, after "H.99011", so it moves with that line: 10 px right because the three word spaces before it grew. It keeps its gap to the docket number, its base line and its size, and it ends about 50 px inside the slide's right rule (`ask-slide-step-and-dates`). Pinning it to its stage 2 place would close its gap to the number by 10 px, which is worse.

### Right as built

**1. Spec 17's pages to watch.** Each line by eye beside stage 2, and the brief's lines by their ink measured in the proofs (ink is a little narrower than the advance Engineer P reports).

| Line | Stage 2, ink | Built, ink | Box | By eye |
|---|---|---|---|---|
| Brief, page 12, "with the results still to check." | 411.0 pt | 415.9 pt | 418 | Fits. It ends a little right of the paragraph under it, as a 418 pt headline over a narrower measure does, and does not read crowded |
| Brief, page 3, three lines | 375.0, 287.6, 236.6 | 379.1, 291.0, 238.5 | 418 | Wide room; the words stand apart cleanly |
| Brief, page 6, two lines | 274.1, 271.9 | 276.4, 274.1 | 504 | Wide room |
| Brief, page 9, "a chart’s record can show." | 370.1 | 375.8 | 418 | Fits; "rt" before the apostrophe sits naturally |
| Brief, the cover, "Who sets / the hours?" | 249.4, 280.1 | 250.9, 283.1 | wide | "rs" in "hours" clears |
| Brief, pages 4, 8 and 14, the questions | | | wide | Page 8 opened; "record" reads evenly. Pages 4 and 14 cut as pairs and not opened |
| Brief, page 7, the widest line | 459.4 | 466.5 | 504 | Measured, not opened |
| Poster, "You get / 90 seconds." | | | 1,536 | Fits, with the full stop clear of the edge |
| Explainer, "Open primaries, explained." | | | 504 | One line, clear |
| Tent, "Write your name", "Sign in here" | | | 720 | One line each; W keeps its tuck against r |
| The content slide's title, two lines | | | 1,396 px | Fits; the section slide's title cut as a pair and not opened |

**2. The pair after r, as a reader sees it.** The gap after r now sits as the font drew it, and I found no new unevenness beside it and no word that looks worse than at stage 2.
- The tagline at title size (X header, enlarged): at stage 2 the r's arm ran into the y; built, it clears by a hairline. The YouTube banner is cut as a pair and not opened.
- The video's title frame and the YouTube thumbnail, "groups" and "reported": at stage 2 "ro", "re" and "rt" each merged into one shape, plain at the thumbnail's size; built, each r clears its neighbor by about the same small space. This is the change B26 was for, and the thumbnail shows it best (`pair-youtube-thumbnail`).
- **The pairs the font opens (f, t, v, w, x, y after r): none reads as a gap.** I looked at "rt" in "reported", "party’s", "chart’s" and "further", "ry" in "country" and "primary", and "rv" in "Survey". In each the space after r matches the space after r before a round letter in the same word ("re" and "rt" in "reported" are alike), so the word reads evenly.
- **A capital before r.** No word with "Tr" sets in the title, section or figure style in any export or on the guide's own lines today (a search of the plates and page exports for a wrapped capital finds F in "From bill to law" and W in "Write your name", and no T). Both keep their tuck: "From" and "Write" read as at stage 2, with the r's far side opened (`pair-fr-carousel-slide-1`, `pair-wr-tent-write`). The tracker's name sets in no such line.
- One social card (the carousel's first slide, opened; the Threads post, cut and not opened), the site's article heading ("district") and the atlas's loop R18 heading ("lowers", "further"): the same, each word a little more even.

**3. Balanced blocks.** The video's end frame, carousel slide 6, TikTok photo 1 and loop R18 at 390 px: by a script over both files, every line stands on the same rows and ends within 4 px of where stage 2 ended it, so each block breaks at the same words. I opened the end frame, slide 6 and loop R18 at 390 px.

**4. Dates set as figures took nothing.** By the rows and columns that changed in each file: the ask slide moved only in its step's two lines (rows 634 to 808) and its "14 / Monday / December 2026" not at all; page 16 moved only in its headline (rows 222 to 465), so its date block is untouched; page 17 only in its headline (rows 217 to 441); the poster in its two display lines and its three time heads at the foot (rows 2,722 to 2,827), and nowhere in its date. The time heads ("6:30 p.m.", `sheads`, 40 pt) took the word space, which Spec 17's table gives them: they are heads, and a 1 pt wider space in "7 p.m." reads right.

**5. On the guide's page** (Engineer G's photographs of the tree built without the spans and with them, at one depth; and the built chapter files for the rows).
- Rule 06.4's two plates: the same to the pixel, as they should be, since they show an H3 and H3 stays out. Its builders text (K2c) names the r alone and a capital such as T, and is true of what is built. Its rows "After r" (K1) and "Word space in print" (K3) read plainly and point to Rule 24.2. Rule 24.2's Headlines and Display rows carry "+0.025 em".
- Rule 04.8's two plates: the headline breaks "How a county / budget / gets written", as at stage 2 (`guide-s-04-8-correct-1440-...-EG.png`).
- Two chapter 01 hinge headlines at 1440 px, `s-01-19-correct` and `s-01-20-correct`: the same breaks, and "rider", "driver", "route", "hearing", "voters" a shade more even.
- Three kit frames in plates, `s-23-2-failure` ("Congresses"), `s-20-6-failure` ("card!") and `s-23-18-failure` ("groups reported", in a scaled frame): each keeps its lines, and the r clears.
- A chapter heading from the shell, "Purpose": the r clears its p.

### Tested

- Read section 3.5 of the brief with its correction, Engineer P's "Step 2: the tree, and the proof", Engineer G's step 2 Status lines and "What step 2 found", and my own Spec 17's "pages to watch".
- **30 pairs cut from the exports by script, stage 2 and built from one box, each saved as two lossless files** (`S/a3b/DD/pairs3/`), with 7 enlargements. Opened as stage 2 over built: the brief's pages 12, 3, 9, 8 and the cover; the poster's two lines and its foot; the explainer; the tent; the content slide; the X header's tagline with its enlargement; the video's title frame; the YouTube thumbnail; the carousel's slide 1 and slide 6; the site's article heading enlarged; the atlas's loop R18 at 1440 and at 390 px; the video's end frame; the ask slide.
- **The brief's headline lines measured as ink** in both proofs on pages 1, 3, 6, 7, 9 and 12 (the table above).
- **The four balanced blocks' lines, by script:** rows and ends in both files.
- **Where each dated piece changed, by script:** the changed rows and columns of the poster, pages 16 and 17 and the ask slide.
- **Wrapped capitals, by script** over the kit's plate files and the page exports: F and W, no T.
- **Engineer G's photographs opened:** `s-06-4-correct`, `s-04-8-correct` and `-failure`, `s-01-19-correct`, `s-01-20-correct`, `s-23-2-failure`, `s-20-6-failure`, `s-23-18-failure`, the Purpose heading, each without the spans beside with them, at 1440 px.
- Rule 06.4's rule, builders text, captions and rows and Rule 24.2's rows, read from the built chapter files.

### Not tested

- **`S/close3/guide.html` and `S/close4/guide.html` themselves.** The gate read WAIT, so I photographed nothing. Engineer G's "without spans" build is the tree with the pass off, which is not stage 2's page; its notes say the plates' markup is the same in the later build.
- **Anything at 390 px on the guide's page,** the hinge headlines under 48em among them (Engineer G's Request 1: four plates differ there by fractions of a pixel). I did not look and give no ruling on it.
- **Cut as pairs and not opened:** the brief's pages 6, 4 and 14, the section slide, the YouTube banner, the Threads post, the reform page's heading, TikTok photo 1, page 16.
- **Not looked at at all:** the brief's other moved pages (2, 7 by eye, 11, 13, 15, 17 to 20), the other carousel slides, the story, the share images, the LinkedIn pictures, the Shorts cover, the storyboard frames, the sample article, the Act page, the loop index, and every PDF. The 120 moved exports were judged on the 20 or so named above.
- **S1's count:** not measured.
- **The pair after r against the font's own figures:** by eye alone. The engineers' probes are the measure of record.
- No browser but the exports' own Chromium captures, no print, no real screen.

