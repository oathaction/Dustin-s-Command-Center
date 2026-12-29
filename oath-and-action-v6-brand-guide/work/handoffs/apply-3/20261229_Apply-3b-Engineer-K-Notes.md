# Apply 3b: Engineer K's notes (the kit)

Oath & Action Brand Guide, Edition 06. December 29, 2026. Written by EK, Engineer K, for the main session and for any later run of EK. Stage 2 only. Scratch: `/tmp/claude-0/s/430769914178/scratchpad/a3b/EK/`.

## Status

- 18:35 UTC. Run 1 started. Brief read whole. Reading the role file, rules, decision rows and first-sitting notes. Nothing written under `work/build/` yet.
- 18:40 UTC. Reading done: the role file, rules 1 to 20, DR-492 to DR-507, D5-752 to D5-757, the identity notes' Contracts, Engineer P's and V's Status, Contracts and Tested. Plan, in this order: (1) the new file names and R-C's drawings in the renderers that wait on nobody (`social-post`, `share-image`, `social`, `substack`, `favicon-set`, `video-frame`, `slide-deck`, `print-piece`, `report-page`, `email`) and the phase 4 generators; (2) C6's floor in `hinge-keyline.mjs`; (3) scratch builds of those pieces with `--exports` and `--plates` pointed into my scratch, so the tree's exports stay still while EM and ES work; (4) `web-page.mjs` and `web-site.mjs` after ES's `c-18-masthead: stable`; (5) one run of each chapter's order in the tree. Nothing written under `work/build/` yet.

- 19:03 UTC. **Done and parsing, in the tree (the main session's commit cf29de48 holds them):** the new master names and R-C's drawings in `social-post.mjs`, `share-image.mjs`, `social.mjs`, `substack.mjs`, `favicon-set.mjs`, `video-frame.mjs`, `slide-deck.mjs`, `print-piece.mjs`, `report-page.mjs`, `email.mjs`; C6's floor in `hinge-keyline.mjs` with its four callers; the sign-off's attribute and its two readers in `lib.mjs` and `kit-frame.mjs`; the names in `phase4_ch16_build.py`, `phase4_ch20_build.py` to `phase4_ch23_build.py` and `phase4_ch25_build.py`. **Not yet touched:** `web-page.mjs` and `web-site.mjs` (they wait for ES's `c-18-masthead: stable`), `lib.mjs`'s `symbolize()` for the code set's third drawing, the README.
- 19:03 UTC. **Scratch builds, nothing written under `work/build/exports` or `app-kit/plates`:** every piece that does not read the shell or the code set, built with `--out S/closeout --exports S/a3b/EK/x/exports/phase-4 --plates S/a3b/EK/x/plates` (`S/a3b/EK/kb.sh`, the gate read before each, each under the lock, each press PDF alone): A01, A09, A10, A21, A22, A23, A25 to A41, A43, A44, A03, A45 to A49, with chapter 23's two S95 steps into my own `TMPDIR`. 0 faults in every piece. A32, A34 and A36 were built after EM's `social-data-card.js: done, 18:49 UTC`. My proof tool (`S/a3b/EK/proof.py`, results `S/a3b/EK/x/proof3.txt` and `.json`) reads 106 of 223 exports moved and every changed pixel box inside the box of a mark that moved. The lists under "Moved exports" are from these scratch builds until the tree's orders run.
- 19:03 UTC. Waiting on nothing for: reading `web-page.mjs` and `web-site.mjs` against ES's form (its Status line of 18:49 UTC gives the queries). Waiting on ES's `c-18-masthead: stable` before the site and atlas pieces are built (A02, A04 to A08, A11 to A20, A50).

- 19:31 UTC. ES's `c-18-masthead: stable, 19:22 UTC` read. **`web-page.mjs` and `web-site.mjs` are typed and parse** (the two drawings of the masthead's mark and of the footer's lockmark, one shown; the About page's 96 px lockmark from the smooth display master). Scratch builds of A02, A04 to A08, A11 to A20 and A50: 0 faults, the atlas test 1,408 PASS and its self-test PASS. My one-drawing test (`S/a3b/EK/r11_test.cjs`) passes on the home page, an atlas page and the sample page at 360, 390, 400, 767, 768 and 1440 px, at 1x, 1.25x, 1.5x, 2x and 3x and in print, and on every frame of A06's and A11's plates at 1x, 1.5x and 2x. `README.md`: one paragraph added.
- 19:32 UTC. **One run of every chapter's order in the tree started** (`S/a3b/EK/orders.sh run1`, the main session's `close_run.sh` cut to its orders, then A01 and A02; log `S/a3b/EK/run1/log/run.log`). If a restart ends this run before the log reads `done`, run `orders.sh run2` again from the top: every step is safe to repeat.

- 19:43 UTC. **The run of every order in the tree is done** (19:32:12 to 19:42:50 UTC, `S/a3b/EK/run1/log/run.log`): 21 generator runs, 13 kit builds and the two S95 steps at exit 0, 0 faults in every application, each press PDF built alone with 0 preflight faults, the atlas test 1,408 PASS and its self-test PASS, then A01 and A02. Every export in the tree is byte for byte the export my scratch build made an hour before, press and reading PDFs among them; the manifest alone differs, in its `written` time.
- 19:51 UTC. On the tree: `proof.py` reads 168 of 223 exports moved, every changed pixel box inside the box of a mark that moved, and 55 the same; `export_checks.py` 169 of 169 views; `check-dimensions.py` 314 exports pass, exit 0; the tracker guard passes; veraPDF, PDF/UA-1: six reading PDFs compliant, the LinkedIn document not, as at the start (G4-07). A strict build into `S/a3b/EK/run1/guide.html`: exit 0, 0 warnings, 466 rules, 890 specimens, 15,653,741 bytes with EM's and ES's work as it stood at 19:50 UTC. No plate is older than an input at 19:51 UTC; an edit by EM or ES to the shell, the code set, `guide_build.py` or a chart kit file after that time stales the plates again, and the closing run redraws them.
- **`work/build/app-kit/` and the phase 4 generators: done for stage 2, 19:51 UTC.** I hold nothing open. Stage 3 (B26) is not started.

## Contracts

- **For EM.** The sign-off's attribute reads `data-oa-sign-off="lockmark-smooth-display-at-96"` in the kit, the value your chart card writes. Nothing in the kit reads the value: `lib.mjs`'s rule and `kit-frame.mjs`'s swap chose a sign-off by its crisp edges, and both are gone with them. The kit's floor for C6 is `hinge-keyline.mjs`'s `hinge_red(style, size, ground)`, the same test as your `hinge_red()` (title and section styles on Newsprint; 18.66 px on every ground).
- **For ES.** I asked nothing of your files. The site sets its own lines over the code set's, at `.ws`'s weight, for all three wordmark drawings in every state, and gives `--d` its height (24 px, and 16 px under 24.375em from 2x and in print), since the code set's 25rem rule would otherwise set it 16 px tall between 390 and 400 px, where the site still stands 24 px tall. `site-parts.mjs` is unchanged: the three drawings arrive through it. `lib.mjs`'s `symbolize()` is unchanged too: a frame never holds the display drawing.
- **For AL, the check of R11 on the kit's pages.** The working pages are the exports `work/build/exports/phase-4/*-Page.html` (ten pages). In each, the home link holds five named drawings and shows one; the footer's strip holds two lockmarks, each hidden from a screen reader as before, and shows one. Which one, as built and tested: from 48em, L3's masthead master (`ws-l3`) at 1x and L3's print lockup 48 px tall (`ws-l3 ws-l3--d`) on every other screen and in print; from 24.375em to 48em, the 24 px master at 1x and the display master 24 px tall elsewhere; under 24.375em, the 16 px master under 2x and the display master 16 px tall from 2x and in print (option a). The test is `S/a3b/EK/r11_test.cjs <page.html> [<plate.html>]`; its three result files are `S/a3b/EK/x/r11-*.txt` (scratch builds) and `S/a3b/EK/run1/r11-*.txt` (the tree's). Forced colors: the site's one forced-colors rule for the footer's mark (`.ws .ws-foot .sig svg`) reaches both drawings; I ran no forced-colors capture.
- **For DD, what to look at beside the board.** (1) A23, the Substack wordmark file, is drawn from the display master for the first time; no sketch of it was on the board (see Routine calls and `S/a3b/EK/look/a23.png`, today over built). (2) The email's masthead picture now draws L3's print lockup, so its lockmark stands 46 px tall at the right of a 276.43 px lockup where the 48 px master ended the 282 px box (`look/email-mast.png`). (3) Page 19's closing strip: the smooth display master fills the same 93.45 unit box, so its ink ends 2.2 pt further right and lower than the fifth edition's did (x 554.2 pt, y 695.2 pt), as the board's picture showed (`look/p19.png`).
- **For ED.** Words of mine a reader of the kit meets: the README's new paragraph "Which drawing of a mark a piece takes" (under "What is here"). Rule rows of yours that the landing makes untrue or incomplete are under Requests 1.
- **For the main session, the closing run.** (a) A01 and A02, the two studio samples, are in no chapter's order, so `close_run.sh` does not build them; my `orders.sh` builds them last, and moves `closeout/a01` and `closeout/a02` to `S/a3b/EK/run1/closeout-samples/` afterwards, because `export_checks.py` reads the closing folder whole and the sample page fails its Newsprint share on the first screen, with the start's exports too (174 of 178 with the samples in, 169 of 169 without). (b) The exports manifest moves in its `written` time and in the byte counts it holds for moved files. (c) My proof tool is `python3 -I S/a3b/EK/proof.py <exports folder> [--only words] [--json OUT]`: it reads the start's exports, the control copy for a reading PDF, and the marks the kit measured for each view (`closeout/<id>/facts.json`, and the control run's copies I saved in `S/a3b/EK/oldfacts/` before my first build).

## Words for ED

None typed by me. The rows I ask you to read are under Requests 1.

## Landing edits

None. I changed no file under `work/build/assets/`.

## Requests

1. **For the main session and ED: rule rows in chapters 20 and 22 that the landing makes untrue or incomplete. No answer names them, so I left every one unchanged (rule 19).** Each is in a generator I hold, in a word field, so I type what ED writes.

| Where | The words today | What the kit draws now |
|---|---|---|
| `phase4_ch20_build.py`, Rule 20.10, the `Foot` row | "Charcoal, full width, 186 px tall: the wordmark’s display master, 44 px tall, at the left; the lockmark’s 48 px master at twice its size, bottom right inside the margin" | The lockmark's smooth display master at 96 px (C1, DR-492). The words are untrue of the built card |
| `phase4_ch20_build.py`, Rule 20.2, the `Bar, from 64em` row | "80 px tall: L3 from its masthead master, 282 by 48 px on whole pixels, at the left margin; ..." | True of a 1x screen. On every other screen and in print the bar draws L3's print lockup 48 px tall, 276.43 px wide |
| `phase4_ch20_build.py`, Rule 20.2, the `Under 48em` row | "A 56 px bar: L1 from the 24 px master, 221 by 24 px, and Menu; under 24.375em, L1 from the 16 px master, 152 by 16 px" | True of a 1x screen. Elsewhere L1 is the display master, 217.4 px wide at 24 px tall; under 24.375em the 16 px master serves every screen under 2x, and the display master, 144.9 px wide at 16 px tall, serves from 2x and in print (DR-500) |
| `phase4_ch20_build.py`, Rule 20.3, the `Lockmark row` row | "In the strip: the lockmark’s 24 px master, a 12 px gap, then the tagline, on one line at the left" | True of a 1x screen. On every other screen and in print, the smooth small master at 24 px |
| `phase4_ch22_build.py`, Rule 22.2, the `Wordmark` row | "3,180 by 288 px on Charcoal: the 24 px master filling the file’s height, with Charcoal at each side as wide as the capitals are tall; ..." | The display master (FE2-01), its capitals 264 px tall where they stood (y 12 to 276), the mark 2,582.74 by 285.12 px, centered, with 298.63 px of Charcoal at each side, 1.13 times the capitals' height |
| `phase4_ch22_build.py`, Rule 22.2, the `Wordmark size` row | "... Substack draws it 24 px tall on a desktop, capitals 22 px, and caps it at 20 px on a phone, capitals 18.3 px, inside the 24 px master’s range" | The capitals' sizes stand (22 px and 18.3 px). The file no longer holds the 24 px master, so "inside the 24 px master’s range" has no subject |
| `phase4_ch22_build.py`, the overlay word for A23, `sides` | "Clear space, 1.0x, at each side" | The overlay's two side boxes are 298.63 px wide, 1.13x |

2. **For the main session: A28's welcome image.** `substack.mjs` draws L1 there from the 24 px master at 3.2 times its size (707.2 by 76.8 px in a 1,360 by 630 px picture that Substack shows at half size). By R-C a picture made at twice size counts as a denser screen and would take the display master, as A23 now does. FE2-01 names the email header and A23 and not this picture, so I left it on the 24 px master, which is now C2's redrawn one. Rule 22.3's rows say "L1 from the 24 px master, 707 px wide, capitals 70 px" and stay true.
3. **For the main session: A01 and A02 are built in the tree by my run and belong to no order** (Contracts, the closing run, a). If the samples should stay as chat 10's record, copy their nine files back from `S/start/.../exports/phase-4/20261121_Studio-Sample-*`; nothing else reads them.

## Routine calls

- D5-xxx | The sign-off's attribute reads `lockmark-smooth-display-at-96`, and its two readers are taken out: the rule `.oa-app-scale [data-oa-sign-off][shape-rendering=crispEdges]` in `lib.mjs`'s plate style and the swap to `geometricPrecision` in `kit-frame.mjs` | Both chose the sign-off by its crisp edges, to draw it by its geometry in a scaled frame (DR-383). The smooth master carries no crisp edges, so both selected nothing
- D5-xxx | `keyline(svg, id, { style, size, ground })` refuses a caller that names no style, and for a style under the floor returns B in the headline's ink (`hinge_ink()`: no working red declared, `color:inherit`) | C6's floor is by type style (DR-497), so the kit has to be told the style; a future card in H3 on Newsprint should draw rightly and not stop a build
- D5-xxx | A23 draws the display master with its capitals where the 24 px master's stood, 264 px tall on y 12 to 276, centered in the 3,180 px file | FE2-01 gives the master and no measure. Substack draws the file 24 px tall, so keeping the capitals keeps Rule 22.2's "capitals 22 px" and "18.3 px"; the display master is 2.6 percent narrower at one cap height, and centering keeps the file's two sides equal (298.63 px, where they were 264)
- D5-xxx | The email's masthead picture draws L3's print lockup 48 px tall, 276.43 px wide, at the left of the unchanged 282 by 48 px box; the frame in the guide draws the same | The identity designer's contract ("left in the same 282 px box"); the picture's file name, size and the email's markup do not change
- D5-xxx | Page 19's closing strip keeps its composition: the smooth display master stands in the fifth edition lockmark's 93.45 unit box, and the strip's two placing figures stay as that box's own | The identity designer's contract ("the box unchanged") and L6's file, which gives the lockmark the same box. The wordmark and the tagline do not move
- D5-xxx | In `phase4_ch20_build.py` Rule 20.10's failure card draws the smooth display master at 48 px, and Rule 20.3's failure plate keeps the footer's 24 px master | The failure card's one fault is the sign-off's size, so it takes the drawing the correct card takes; a plate keeps one drawing, chosen as for a 1x screen (R-B)
- D5-xxx | A guide frame of a kit page holds the pixel drawing alone: `frame_masthead()` drops the two dense drawings, the build's prune takes the footer's hidden one, and one rule a group (`.oa-app-frame .ws ...`) shows the pixel master on every reader's screen | R-B: a plate keeps one drawing. Without the rule a frame would draw no mark on a 2x screen, since the page's default is the dense drawing
- D5-xxx | L3's two drawings share the class `ws-l3`; the dense one adds `ws-l3--d`. The footer's two lockmarks take `px` and `dn` | The page's color and dark rules for L3 then reach both with no new rule, and a frame's markup for L3 keeps its class
- D5-xxx | `web-page.mjs` (the studio sample A02) carries the same two pairs, the wordmark's display master beside the 24 px master and the smooth small lockmark beside the 24 px one | R-B names the kit's page mastheads and footers; the sample page is the kit's one other page
- D5-xxx | Every piece was built first with `--exports` and `--plates` pointed into my scratch, and into the tree only once ES's and EM's shared files were stable | The kit reads the shell, the code set and the chart card, which two other owners were changing; a build of record on a half-changed input would have had to be proved twice
- D5-xxx | A01 and A02 are built in the tree at the end of my run, and their working folders moved out of the closing folder | Their renderers are on my list and their nine exports draw changed masters; left unbuilt they would read "same" and show the old drawings. The sample page's old Newsprint fault would fail the closing run's `export_checks.py` if its facts stayed in `closeout`
- D5-xxx | One paragraph in `README.md`, "Which drawing of a mark a piece takes" | The kit now chooses among more drawings than a builder can guess from a content file
- D5-xxx | `lib.mjs`'s `symbolize()` is not taught the code set's third drawing | It works on frames, and no frame holds that drawing

## Measures

- C1, C2, C4, FE2-01, R-A and R11 in the kit: the generators' own plates of chapters 16 and 20 to 25: +8 bytes in 4 changed file(s) of 20 named (EK)
- C1, C2, C4, FE2-01, R-A and R11 in the kit: the kit's plates: -2,983 bytes in 46 changed file(s) of 58 named (EK)

The second row counts `work/build/app-kit/plates/*`, which the page places through `app_plates.py`; it holds ES's change to the sprite's strokes too, since the web plates carry the sprite's symbols. The working pages, which the page does not place, each grew by 10,370 to 11,244 bytes for their second drawings.

## Moved exports

168 of the 223 exports moved against commit 839c165a (a reading PDF against the control copy); 55 are the same byte for byte. By decision: C1 reaches 84 exports, C4 72, C2 64, the second drawings of R-A and R11 the ten working pages, FE2-01 seven (A23's file, the Substack post's first screen, the email's masthead picture and its four captures), and the manifest follows them all. C6 moves none (see Tested). B35 moves no pixel of any kit export: the pages hold ES's new stroke markup, and no page draws CL-032, CL-039 or Search. Every picture's changed pixels were boxed (boxes closer than 6 px joined) and each box read against the box of the mark the kit measured in that view, with 1 px of grace for an anti-aliased edge: none stands outside. The table is `S/a3b/EK/run1/proof.txt` made short; boxes are x, y, width by height in the export's own pixels, and for a PDF in pixels of each page drawn at 96 dpi.

| Export | Piece | Decision | Region |
|---|---|---|---|
| `20261121_Phase-4-Exports-Manifest.json` |  | Every decision here | Its `written` time and the byte counts it holds for the five TikTok photos, which moved. No entry is added or taken out |
| `20261121_Studio-Sample-Article-1024-Dark.png` | A02 | C2 | the masthead's 24 px wordmark: x 40, y 67, 221 by 22 px (648 pixels) |
| `20261121_Studio-Sample-Article-1024-Light.png` | A02 | C2 | the masthead's 24 px wordmark: x 40, y 67, 221 by 22 px (651 pixels) |
| `20261121_Studio-Sample-Article-1440-Dark.png` | A02 | C2 | the masthead's 24 px wordmark: x 85, y 67, 200 by 22 px (634 pixels) |
| `20261121_Studio-Sample-Article-1440-Light.png` | A02 | C2 | the masthead's 24 px wordmark: x 85, y 67, 200 by 22 px (634 pixels) |
| `20261121_Studio-Sample-Article-360-Dark.png` | A02 | C2 | the masthead's 24 px wordmark: x 16, y 97, 221 by 22 px (647 pixels) |
| `20261121_Studio-Sample-Article-360-Light.png` | A02 | C2 | the masthead's 24 px wordmark: x 16, y 97, 221 by 22 px (651 pixels) |
| `20261121_Studio-Sample-Article-390-Dark.png` | A02 | C2 | the masthead's 24 px wordmark: x 20, y 97, 221 by 22 px (647 pixels) |
| `20261121_Studio-Sample-Article-390-Light.png` | A02 | C2 | the masthead's 24 px wordmark: x 20, y 97, 221 by 22 px (651 pixels) |
| `20261121_Studio-Sample-Instagram-Portrait-1080x1350.png` | A01 | C4, C1 | ampersand B: x 68, y 299, 64 by 16 px; the 96 px sign-off: x 922, y 1192, 92 by 92 px (492 pixels) |
| `20261121_Web-Act-Page-Comment-On-A-Proposed-Rule-1024-Light.png` | A08 | C2 | the wordmark inside L3's masthead master: x 40, y 29, 221 by 22 px (651 pixels) |
| `20261121_Web-Act-Page-Comment-On-A-Proposed-Rule-1440-Dark.png` | A08 | C2 | the wordmark inside L3's masthead master: x 85, y 29, 200 by 22 px (634 pixels) |
| `20261121_Web-Act-Page-Comment-On-A-Proposed-Rule-1440-Light.png` | A08 | C2 | the wordmark inside L3's masthead master: x 85, y 29, 200 by 22 px (634 pixels) |
| `20261121_Web-Act-Page-Comment-On-A-Proposed-Rule-360-Light.png` | A08 | C2 | the masthead's 16 px wordmark: x 30, y 21, 138 by 14 px (399 pixels) |
| `20261121_Web-Act-Page-Comment-On-A-Proposed-Rule-390-Dark.png` | A08 | C2 | the masthead's 24 px wordmark: x 20, y 17, 221 by 22 px (647 pixels) |
| `20261121_Web-Act-Page-Comment-On-A-Proposed-Rule-390-Light.png` | A08 | C2 | the masthead's 24 px wordmark: x 20, y 17, 221 by 22 px (651 pixels) |
| `20261121_Web-Act-Page-Comment-On-A-Proposed-Rule.html` |  | R-A and R11, with C1 and C2 | Markup alone, 10,932 bytes more: the home link holds L3's print lockup and the display wordmark beside its three pixel drawings, and the footer the smooth small lockmark beside the 24 px one, each with its rules; the redrawn 16 px and 24 px wordmarks and masthead master; the new master names. The compare tool reads two more names, "Oath & Action, home", and no other word |
| `20261121_Web-Apple-Touch-Icon-180.png` | A10 | C4 | ampersand B on the tile: x 70, y 96, 58 by 8 px (13 pixels) |
| `20261121_Web-Article-Page-Special-Districts-1024-Light.png` | A07 | C2 | the wordmark inside L3's masthead master: x 40, y 29, 221 by 22 px (651 pixels) |
| `20261121_Web-Article-Page-Special-Districts-1440-Dark.png` | A07 | C2 | the wordmark inside L3's masthead master: x 85, y 29, 200 by 22 px (634 pixels) |
| `20261121_Web-Article-Page-Special-Districts-1440-Light.png` | A07 | C2 | the wordmark inside L3's masthead master: x 85, y 29, 200 by 22 px (634 pixels) |
| `20261121_Web-Article-Page-Special-Districts-360-Light.png` | A07 | C2 | the masthead's 16 px wordmark: x 30, y 21, 138 by 14 px (399 pixels) |
| `20261121_Web-Article-Page-Special-Districts-390-Dark.png` | A07 | C2 | the masthead's 24 px wordmark: x 20, y 17, 221 by 22 px (647 pixels) |
| `20261121_Web-Article-Page-Special-Districts-390-Light.png` | A07 | C2 | the masthead's 24 px wordmark: x 20, y 17, 221 by 22 px (651 pixels) |
| `20261121_Web-Article-Page-Special-Districts.html` |  | R-A and R11, with C1 and C2 | Markup alone, 11,244 bytes more: the home link holds L3's print lockup and the display wordmark beside its three pixel drawings, and the footer the smooth small lockmark beside the 24 px one, each with its rules; the redrawn 16 px and 24 px wordmarks and masthead master; the new master names. The compare tool reads two more names, "Oath & Action, home", and no other word |
| `20261121_Web-Home-Page-1024-Light.png` | A06 | C2 | the wordmark inside L3's masthead master: x 40, y 29, 221 by 22 px (651 pixels) |
| `20261121_Web-Home-Page-1440-Dark.png` | A06 | C2 | the wordmark inside L3's masthead master: x 85, y 29, 200 by 22 px (634 pixels) |
| `20261121_Web-Home-Page-1440-Light.png` | A06 | C2 | the wordmark inside L3's masthead master: x 85, y 29, 200 by 22 px (634 pixels) |
| `20261121_Web-Home-Page-360-Light.png` | A06 | C2 | the masthead's 16 px wordmark: x 30, y 21, 138 by 14 px (399 pixels) |
| `20261121_Web-Home-Page-390-Dark.png` | A06 | C2 | the masthead's 24 px wordmark: x 20, y 17, 221 by 22 px (647 pixels) |
| `20261121_Web-Home-Page-390-Light.png` | A06 | C2 | the masthead's 24 px wordmark: x 20, y 17, 221 by 22 px (651 pixels) |
| `20261121_Web-Home-Page.html` |  | R-A and R11, with C1 and C2 | Markup alone, 11,244 bytes more: the home link holds L3's print lockup and the display wordmark beside its three pixel drawings, and the footer the smooth small lockmark beside the 24 px one, each with its rules; the redrawn 16 px and 24 px wordmarks and masthead master; the new master names. The compare tool reads two more names, "Oath & Action, home", and no other word |
| `20261121_Web-Manifest-Icon-192.png` | A10 | C4 | ampersand B on the tile: x 53, y 101, 83 by 10 px (27 pixels) |
| `20261121_Web-Manifest-Icon-512-Maskable.png` | A10 | C4 | ampersand B on the tile: x 300, y 270, 64 by 51 px (36 pixels) |
| `20261121_Web-Share-Preview-Special-Districts-1200x630.png` | A09 | C1, C4 | the 96 px sign-off: x 1034, y 464, 92 by 92 px; ampersand B inside the wordmark: x 233, y 514, 19 by 3 px (444 pixels) |
| `20261122_Atlas-Home-Page-1440-Dark.png` | A11 | C2 | the wordmark inside L3's masthead master: x 85, y 29, 200 by 22 px (634 pixels) |
| `20261122_Atlas-Home-Page-1440-Light.png` | A11 | C2 | the wordmark inside L3's masthead master: x 85, y 29, 200 by 22 px (634 pixels) |
| `20261122_Atlas-Home-Page-390-Dark.png` | A11 | C2 | the masthead's 24 px wordmark: x 20, y 17, 221 by 22 px (647 pixels) |
| `20261122_Atlas-Home-Page-390-Light.png` | A11 | C2 | the masthead's 24 px wordmark: x 20, y 17, 221 by 22 px (651 pixels) |
| `20261122_Atlas-Home-Page.html` |  | R-A and R11, with C1 and C2 | Markup alone, 10,370 bytes more: the home link holds L3's print lockup and the display wordmark beside its three pixel drawings, and the footer the smooth small lockmark beside the 24 px one, each with its rules; the redrawn 16 px and 24 px wordmarks and masthead master; the new master names. The compare tool reads two more names, "Oath & Action, home", and no other word |
| `20261122_Atlas-How-To-Read-Page-1440-Light.png` | A16 | C2 | the wordmark inside L3's masthead master: x 85, y 29, 200 by 22 px (634 pixels) |
| `20261122_Atlas-How-To-Read-Page-390-Light.png` | A16 | C2 | the masthead's 24 px wordmark: x 20, y 17, 221 by 22 px (651 pixels) |
| `20261122_Atlas-How-To-Read-Page.html` |  | R-A and R11, with C1 and C2 | Markup alone, 10,370 bytes more: the home link holds L3's print lockup and the display wordmark beside its three pixel drawings, and the footer the smooth small lockmark beside the 24 px one, each with its rules; the redrawn 16 px and 24 px wordmarks and masthead master; the new master names. The compare tool reads two more names, "Oath & Action, home", and no other word |
| `20261122_Atlas-Loop-Index-Page-1440-Light.png` | A15 | C2 | the wordmark inside L3's masthead master: x 85, y 29, 200 by 22 px (634 pixels) |
| `20261122_Atlas-Loop-Index-Page-390-Light.png` | A15 | C2 | the masthead's 24 px wordmark: x 20, y 17, 221 by 22 px (651 pixels) |
| `20261122_Atlas-Loop-Index-Page.html` |  | R-A and R11, with C1 and C2 | Markup alone, 10,370 bytes more: the home link holds L3's print lockup and the display wordmark beside its three pixel drawings, and the footer the smooth small lockmark beside the 24 px one, each with its rules; the redrawn 16 px and 24 px wordmarks and masthead master; the new master names. The compare tool reads two more names, "Oath & Action, home", and no other word |
| `20261122_Atlas-Loop-R18-Page-1440-Dark.png` | A14 | C2 | the wordmark inside L3's masthead master: x 85, y 29, 200 by 22 px (634 pixels) |
| `20261122_Atlas-Loop-R18-Page-1440-Light.png` | A14 | C2 | the wordmark inside L3's masthead master: x 85, y 29, 200 by 22 px (634 pixels) |
| `20261122_Atlas-Loop-R18-Page-390-Dark.png` | A14 | C2 | the masthead's 24 px wordmark: x 20, y 17, 221 by 22 px (647 pixels) |
| `20261122_Atlas-Loop-R18-Page-390-Light.png` | A14 | C2 | the masthead's 24 px wordmark: x 20, y 17, 221 by 22 px (651 pixels) |
| `20261122_Atlas-Loop-R18-Page.html` |  | R-A and R11, with C1 and C2 | Markup alone, 10,370 bytes more: the home link holds L3's print lockup and the display wordmark beside its three pixel drawings, and the footer the smooth small lockmark beside the 24 px one, each with its rules; the redrawn 16 px and 24 px wordmarks and masthead master; the new master names. The compare tool reads two more names, "Oath & Action, home", and no other word |
| `20261122_Atlas-Reform-R-23-Page-1440-Dark.png` | A12 | C2 | the wordmark inside L3's masthead master: x 85, y 29, 200 by 22 px (634 pixels) |
| `20261122_Atlas-Reform-R-23-Page-1440-Light.png` | A12 | C2 | the wordmark inside L3's masthead master: x 85, y 29, 200 by 22 px (634 pixels) |
| `20261122_Atlas-Reform-R-23-Page-390-Dark.png` | A12 | C2 | the masthead's 24 px wordmark: x 20, y 17, 221 by 22 px (647 pixels) |
| `20261122_Atlas-Reform-R-23-Page-390-Light.png` | A12 | C2 | the masthead's 24 px wordmark: x 20, y 17, 221 by 22 px (651 pixels) |
| `20261122_Atlas-Reform-R-23-Page.html` |  | R-A and R11, with C1 and C2 | Markup alone, 10,370 bytes more: the home link holds L3's print lockup and the display wordmark beside its three pixel drawings, and the footer the smooth small lockmark beside the 24 px one, each with its rules; the redrawn 16 px and 24 px wordmarks and masthead master; the new master names. The compare tool reads two more names, "Oath & Action, home", and no other word |
| `20261122_Atlas-Register-D04-Page-1440-Dark.png` | A13 | C2 | the wordmark inside L3's masthead master: x 85, y 29, 200 by 22 px (634 pixels) |
| `20261122_Atlas-Register-D04-Page-1440-Light.png` | A13 | C2 | the wordmark inside L3's masthead master: x 85, y 29, 200 by 22 px (634 pixels) |
| `20261122_Atlas-Register-D04-Page-390-Dark.png` | A13 | C2 | the masthead's 24 px wordmark: x 20, y 17, 221 by 22 px (647 pixels) |
| `20261122_Atlas-Register-D04-Page-390-Light.png` | A13 | C2 | the masthead's 24 px wordmark: x 20, y 17, 221 by 22 px (651 pixels) |
| `20261122_Atlas-Register-D04-Page.html` |  | R-A and R11, with C1 and C2 | Markup alone, 10,370 bytes more: the home link holds L3's print lockup and the display wordmark beside its three pixel drawings, and the footer the smooth small lockmark beside the 24 px one, each with its rules; the redrawn 16 px and 24 px wordmarks and masthead master; the new master names. The compare tool reads two more names, "Oath & Action, home", and no other word |
| `20261124_Video-Frame-S04-Storyboard-0-08-1920x1080.png` | A21 | C4 | L8, top right: x 1835, y 39, 24 by 3 px (6 pixels) |
| `20261124_Video-Frame-S04-Storyboard-0-08-Safe-Areas-1920x1080.png` |  | C4 | L8, top right: x 1835, y 39, 24 by 3 px (6 pixels) |
| `20261124_Video-Frame-S04-Storyboard-0-30-1920x1080.png` | A21 | C4 | L8, top right: x 1835, y 39, 24 by 3 px (6 pixels) |
| `20261124_Video-Frame-S04-Storyboard-0-30-Safe-Areas-1920x1080.png` |  | C4 | L8, top right: x 1835, y 39, 24 by 3 px (6 pixels) |
| `20261128_Avatar-Ampersand-B-Charcoal-Tile-1080x1080.png` | A22 | C4 | ampersand B: x 627, y 571, 136 by 81 px (73 pixels) |
| `20261128_Carousel-Take-It-Down-Act-Slide-1-1080x1350.png` | A35 | C4, C1 | ampersand B inside the wordmark: x 265, y 1077, 11 by 3 px; the 96 px sign-off: x 922, y 1192, 92 by 92 px (443 pixels) |
| `20261128_Carousel-Take-It-Down-Act-Slide-2-1080x1350.png` | A35 | C4, C1 | ampersand B inside the wordmark: x 265, y 1077, 11 by 3 px; the 96 px sign-off: x 922, y 1192, 92 by 92 px (443 pixels) |
| `20261128_Carousel-Take-It-Down-Act-Slide-3-1080x1350.png` | A35 | C4, C1 | ampersand B inside the wordmark: x 265, y 1077, 11 by 3 px; the 96 px sign-off: x 922, y 1192, 92 by 92 px (443 pixels) |
| `20261128_Carousel-Take-It-Down-Act-Slide-4-1080x1350.png` | A35 | C4, C1 | ampersand B inside the wordmark: x 265, y 1077, 11 by 3 px; the 96 px sign-off: x 922, y 1192, 92 by 92 px (443 pixels) |
| `20261128_Carousel-Take-It-Down-Act-Slide-5-1080x1350.png` | A35 | C4, C1 | ampersand B inside the wordmark: x 265, y 1077, 11 by 3 px; the 96 px sign-off: x 922, y 1192, 92 by 92 px (443 pixels) |
| `20261128_Carousel-Take-It-Down-Act-Slide-6-1080x1350.png` | A35 | C4, C1 | ampersand B, the hinge mark: x 518, y 509, 43 by 15 px; ampersand B inside the wordmark: x 265, y 1077, 11 by 3 px; the 96 px sign-off: x 922, y 1192, 92 by 92 px (460 pixels) |
| `20261128_Email-Footer-Lockmark-48x48.png` | A29 | C1 (R-C) | the footer's lockmark: x 2, y 2, 44 by 44 px (301 pixels) |
| `20261128_Email-Footer-Lockmark-Charcoal-48x48.png` | A29 | C1 (R-C) | the footer's lockmark: x 2, y 2, 44 by 44 px (290 pixels) |
| `20261128_Email-Masthead-L3-564x96.png` | A29 | C1, FE2-01 (R-C) | the lockmark inside L3's print lockup: x 458, y 2, 64 by 90 px; the masthead picture's box: x 532, y 2, 30 by 92 px; L3's print lockup in the masthead picture: x 0, y 24, 442 by 48 px (11975 pixels) |
| `20261128_Email-Working-Issue-375-Dark.png` | A29 | C1, FE2-01 (R-C), C1 (R-C) | the lockmark inside L3's print lockup: x 245, y 110, 13 by 45 px; the masthead picture's box: x 264, y 110, 33 by 46 px; L3's print lockup in the masthead picture: x 16, y 121, 221 by 24 px; the footer's lockmark: x 17, y 3140, 22 by 22 px (3697 pixels) |
| `20261128_Email-Working-Issue-375-Light.png` | A29 | C1, FE2-01 (R-C), C1 (R-C) | the lockmark inside L3's print lockup: x 245, y 110, 13 by 45 px; the masthead picture's box: x 264, y 110, 33 by 46 px; L3's print lockup in the masthead picture: x 16, y 121, 221 by 24 px; the footer's lockmark: x 17, y 3137, 22 by 22 px (3708 pixels) |
| `20261128_Email-Working-Issue-600-Dark.png` | A29 | C1, FE2-01 (R-C), C1 (R-C) | the lockmark inside L3's print lockup: x 253, y 89, 13 by 45 px; the masthead picture's box: x 272, y 89, 33 by 46 px; L3's print lockup in the masthead picture: x 24, y 100, 221 by 24 px; the footer's lockmark: x 25, y 2759, 22 by 22 px (3697 pixels) |
| `20261128_Email-Working-Issue-600-Light.png` | A29 | C1, FE2-01 (R-C), C1 (R-C) | the lockmark inside L3's print lockup: x 253, y 89, 13 by 45 px; the masthead picture's box: x 272, y 89, 33 by 46 px; L3's print lockup in the masthead picture: x 24, y 100, 221 by 24 px; the footer's lockmark: x 25, y 2756, 22 by 22 px (3708 pixels) |
| `20261128_Instagram-Post-Imprisonment-Rates-S95-1080x1350.png` | A34 | C1 | the chart card's 96 px sign-off: x 922, y 1192, 92 by 92 px (460 pixels) |
| `20261128_Instagram-Post-Imprisonment-Rates-S95-Square-1080x1080.png` | A34 | C1 | the chart card's 96 px sign-off: x 922, y 922, 92 by 92 px (460 pixels) |
| `20261128_Instagram-Story-Imprisonment-Rates-1080x1920.png` | A36 | C1, C4 | the 96 px sign-off: x 921, y 1154, 92 by 92 px; ampersand B inside the wordmark: x 266, y 1205, 11 by 3 px (468 pixels) |
| `20261128_Substack-Email-Banner-1100x220.png` | A25 | C1, C4 | the lockmark inside L3's print lockup: x 603, y 55, 111 by 111 px; L3's print lockup: x 287, y 115, 1 by 4 px (3463 pixels) |
| `20261128_Substack-Share-Image-1200x630.png` | A27 | C1, C4 | the 96 px sign-off: x 797, y 464, 92 by 92 px; ampersand B inside the wordmark: x 470, y 514, 24 by 3 px (445 pixels) |
| `20261128_Substack-Welcome-Image-1360x630.png` | A28 | C2 | L1 from the 24 px master: x 393, y 280, 641 by 71 px (3414 pixels) |
| `20261128_Substack-Wordmark-3180x288.png` | A23 | FE2-01 | the wordmark's old and new boxes: x 264, y 0, 2650 by 288 px; the wordmark, now the display master: x 322, y 8, 2278 by 271 px (208209 pixels) |
| `20261128_Threads-Post-Minimum-Wage-1080x1350.png` | A33 | C4, C1 | ampersand B inside the wordmark: x 265, y 1077, 11 by 3 px; the 96 px sign-off: x 922, y 1192, 92 by 92 px (443 pixels) |
| `20261128_X-Post-Laws-By-Congress-1080x1350.png` | A33 | C4, C1 | ampersand B inside the wordmark: x 265, y 1077, 11 by 3 px; the 96 px sign-off: x 922, y 1192, 92 by 92 px (443 pixels) |
| `20261128_X-Post-Take-It-Down-Act-1-Of-4-1080x1080.png` | A35 | C4, C1 | ampersand B inside the wordmark: x 265, y 852, 11 by 3 px; the 96 px sign-off: x 922, y 922, 92 by 92 px (446 pixels) |
| `20261128_X-Post-Take-It-Down-Act-2-Of-4-1080x1080.png` | A35 | C4, C1 | ampersand B inside the wordmark: x 265, y 852, 11 by 3 px; the 96 px sign-off: x 922, y 922, 92 by 92 px (446 pixels) |
| `20261128_X-Post-Take-It-Down-Act-3-Of-4-1080x1080.png` | A35 | C4, C1 | ampersand B inside the wordmark: x 265, y 852, 11 by 3 px; the 96 px sign-off: x 922, y 922, 92 by 92 px (446 pixels) |
| `20261128_X-Post-Take-It-Down-Act-4-Of-4-1080x1080.png` | A35 | C4, C1 | ampersand B inside the wordmark: x 265, y 852, 11 by 3 px; the 96 px sign-off: x 922, y 922, 92 by 92 px (446 pixels) |
| `20261201_Avatar-Ampersand-B-Charcoal-Tile-400x400.png` | A22 | C4 | ampersand B: x 118, y 212, 167 by 21 px (33 pixels) |
| `20261201_Avatar-Ampersand-B-Charcoal-Tile-800x800.png` | A22 | C4 | ampersand B: x 296, y 422, 272 by 62 px (104 pixels) |
| `20261201_LinkedIn-Company-Page-1440x485.png` | A41 | C4 | ampersand B: x 256, y 222, 14 by 8 px (15 pixels) |
| `20261201_LinkedIn-Document-Household-Income-By-Fifth-2025.pdf` |  | C1 (the sign-off on each page) | against the control copy, pages drawn at 96 dpi, boxes in px; the words the same: yes. p1: 9 boxes within x 921, y 1191, 93 by 93; p2: 9 boxes within x 921, y 1191, 93 by 93; p3: 9 boxes within x 921, y 1191, 93 by 93; p4: 9 boxes within x 921, y 1191, 93 by 93; p5: 9 boxes within x 921, y 1191, 93 by 93; p6: 9 boxes within x 921, y 1191, 93 by 93 |
| `20261201_LinkedIn-Post-House-Campaign-Money-1080x1350.png` | A33 | C4, C1 | ampersand B inside the wordmark: x 265, y 1077, 11 by 3 px; the 96 px sign-off: x 922, y 1192, 92 by 92 px (443 pixels) |
| `20261201_TikTok-Photo-1-Of-5-Homeownership-Under-35-1080x1920.webp` | A40 | C1, C4 | the 96 px sign-off: x 686, y 1166, 92 by 92 px; ampersand B inside the wordmark: x 294, y 1217, 37 by 3 px (472 pixels) |
| `20261201_TikTok-Photo-2-Of-5-Homeownership-Under-35-1080x1920.webp` | A40 | C1 | the 96 px sign-off: x 686, y 1166, 92 by 92 px (460 pixels) |
| `20261201_TikTok-Photo-3-Of-5-Homeownership-Under-35-1080x1920.webp` | A40 | C1, C4 | the 96 px sign-off: x 686, y 1166, 92 by 92 px; ampersand B inside the wordmark: x 294, y 1217, 37 by 3 px (472 pixels) |
| `20261201_TikTok-Photo-4-Of-5-Homeownership-Under-35-1080x1920.webp` | A40 | C1, C4 | the 96 px sign-off: x 686, y 1166, 92 by 92 px; ampersand B inside the wordmark: x 294, y 1217, 37 by 3 px (472 pixels) |
| `20261201_TikTok-Photo-5-Of-5-Homeownership-Under-35-1080x1920.webp` | A40 | C1, C4 | the 96 px sign-off: x 686, y 1166, 92 by 92 px; ampersand B inside the wordmark: x 294, y 1217, 37 by 3 px (472 pixels) |
| `20261201_Video-End-Frame-1080x1920.png` | A38 | C4 | ampersand B in the wordmark on the band: x 315, y 1049, 40 by 4 px (10 pixels) |
| `20261201_Video-End-Frame-1920x1080.png` | A38 | C4 | L8, top right: x 1840, y 39, 15 by 2 px (4 pixels) |
| `20261201_Video-End-Frame-Safe-Areas-1080x1920.png` |  | C4 | ampersand B in the wordmark on the band: x 315, y 1049, 40 by 4 px (10 pixels) |
| `20261201_Video-End-Frame-Safe-Areas-1920x1080.png` |  | C4 | L8, top right: x 1840, y 39, 15 by 2 px (4 pixels) |
| `20261201_Video-Frame-S04-Title-Safe-Width-1920x1080.png` | A38 | C4 | L8, top right: x 1835, y 39, 24 by 3 px (6 pixels) |
| `20261201_Video-Frame-S04-Title-Safe-Width-Safe-Areas-1920x1080.png` |  | C4 | L8, top right: x 1835, y 39, 24 by 3 px (6 pixels) |
| `20261201_Video-Host-Frame-Name-Plate-1920x1080.png` | A38 | C4 | L8, top right: x 1840, y 39, 15 by 2 px (4 pixels) |
| `20261201_Video-Host-Frame-Name-Plate-Safe-Areas-1920x1080.png` |  | C4 | L8, top right: x 1840, y 39, 15 by 2 px (4 pixels) |
| `20261201_Video-Title-Frame-1920x1080.png` | A38 | C4 | L8, top right: x 1840, y 39, 15 by 2 px (4 pixels) |
| `20261201_Video-Title-Frame-Safe-Areas-1920x1080.png` |  | C4 | L8, top right: x 1840, y 39, 15 by 2 px (4 pixels) |
| `20261201_YouTube-Channel-Page-1440x763.png` | A39 | C4 | ampersand B: x 352, y 347, 67 by 8 px (15 pixels) |
| `20261201_YouTube-Thumbnail-Which-Age-Groups-3840x2160.png` | A39 | C4 | ampersand B inside the wordmark: x 782, y 1925, 135 by 28 px (54 pixels) |
| `20261202_Share-Image-Business-Applications-S24-1200x630.png` | A37 | C1, C4 | the 96 px sign-off: x 1034, y 464, 92 by 92 px; ampersand B inside the wordmark: x 233, y 514, 19 by 3 px (444 pixels) |
| `20261202_Substack-Post-First-Screen-1440x900.png` | A26 | FE2-01 | the wordmark picture in Substack's bar: x 47, y 26, 221 by 24 px (2273 pixels) |
| `20261202_Substack-Welcome-Page-1440x900.png` | A28 | C2 | L1 from the 24 px master: x 576, y 235, 321 by 36 px (1297 pixels) |
| `20261205_Explainer-Open-Primaries-Back-Proof-1632x2112.png` | A45 | C1 | the lockmark, 48 px box: x 146, y 1948, 44 by 44 px (298 pixels) |
| `20261205_Explainer-Open-Primaries-Front-Proof-1632x2112.png` | A45 | C4, C1 | ampersand B inside the wordmark: x 311, y 158, 33 by 4 px; the lockmark, 48 px box: x 146, y 1948, 44 by 44 px (307 pixels) |
| `20261205_Explainer-Open-Primaries-Press-PDFX4.pdf` |  | C1 (C4 moves under a pixel at 96 dpi) | against the start, pages drawn at 96 dpi, boxes in px; the words the same: yes. p1: x 85, y 985, 23 by 24; p2: x 85, y 985, 23 by 24 |
| `20261205_Explainer-Open-Primaries-Reading-Letter.pdf` |  | C1 (C4 moves under a pixel at 96 dpi) | against the control copy, pages drawn at 96 dpi, boxes in px; the words the same: yes. p1: x 72, y 973, 23 by 23; p2: x 72, y 973, 23 by 23 |
| `20261205_Letterhead-Letter-Proof-1632x2112.png` | A46 | C4, C1 | ampersand B inside the wordmark: x 282, y 161, 24 by 3 px; the lockmark, 48 px box: x 146, y 1948, 44 by 44 px (308 pixels) |
| `20261205_Letterhead-Press-PDFX4.pdf` |  | C1 | against the start, pages drawn at 96 dpi, boxes in px; the words the same: yes. p1: x 85, y 985, 23 by 24 |
| `20261205_Letterhead-Reading-Letter.pdf` |  | C1 | against the control copy, pages drawn at 96 dpi, boxes in px; the words the same: yes. p1: x 72, y 973, 23 by 23 |
| `20261205_Poster-Hearing-Workshop-Poster-Proof-2304x3456.png` | A48 | C1, C4 | the lockmark inside L3's print lockup: x 795, y 93, 135 by 134 px; L3's print lockup: x 409, y 165, 1 by 6 px (4906 pixels) |
| `20261205_Poster-Hearing-Workshop-Press-PDFX4.pdf` |  | C1, C4 | against the start, pages drawn at 96 dpi, boxes in px; the words the same: yes. p1: x 807, y 104, 135 by 135 |
| `20261205_Poster-Hearing-Workshop-Reading.pdf` |  | C1, C4 | against the control copy, pages drawn at 96 dpi, boxes in px; the words the same: yes. p1: x 795, y 92, 135 by 135 |
| `20261205_Research-Brief-01-Page-01-Proof-1632x2112.png` | A44 | C1, C4 | L3's print lockup: x 295, y 108, 384 by 92 px; the cover's crop of ampersand B: x 1287, y 1911, 130 by 120 px (2665 pixels) |
| `20261205_Research-Brief-01-Page-03-Proof-1632x2112.png` | A44 | C1 | the lockmark, 48 px box: x 130, y 100, 44 by 44 px (301 pixels) |
| `20261205_Research-Brief-01-Page-05-Proof-1632x2112.png` | A44 | C1 | the lockmark, 48 px box: x 130, y 100, 44 by 44 px (301 pixels) |
| `20261205_Research-Brief-01-Page-07-Proof-1632x2112.png` | A44 | C1 | the lockmark, 48 px box: x 130, y 100, 44 by 44 px (301 pixels) |
| `20261205_Research-Brief-01-Page-09-Proof-1632x2112.png` | A44 | C1 | the lockmark, 48 px box: x 130, y 100, 44 by 44 px (301 pixels) |
| `20261205_Research-Brief-01-Page-11-Proof-1632x2112.png` | A44 | C1 | the lockmark, 48 px box: x 130, y 100, 44 by 44 px (301 pixels) |
| `20261205_Research-Brief-01-Page-13-Proof-1632x2112.png` | A44 | C1 | the lockmark, 48 px box: x 130, y 100, 44 by 44 px (301 pixels) |
| `20261205_Research-Brief-01-Page-15-Proof-1632x2112.png` | A44 | C1 | the lockmark, 48 px box: x 130, y 100, 44 by 44 px (301 pixels) |
| `20261205_Research-Brief-01-Page-17-Proof-1632x2112.png` | A44 | C1 | the lockmark, 48 px box: x 130, y 100, 44 by 44 px (301 pixels) |
| `20261205_Research-Brief-01-Page-19-Proof-1632x2112.png` | A44 | C1, C4 | the closing strip's lockmark: x 1323, y 1699, 156 by 156 px; ampersand B inside the wordmark: x 322, y 1753, 39 by 4 px (6412 pixels) |
| `20261205_Research-Brief-01-Page-20-Proof-1632x2112.png` | A44 | C4 | ampersand B inside the wordmark: x 327, y 158, 33 by 3 px; ampersand B: x 1330, y 704, 126 by 46 px (109 pixels) |
| `20261205_Research-Brief-01-Press-PDFX4.pdf` |  | C1, C4 | against the start, pages drawn at 96 dpi, boxes in px; the words the same: yes. p1: 2 boxes within x 305, y 66, 415 by 959; p3: x 77, y 61, 23 by 24; p5: x 77, y 61, 23 by 24; p7: x 77, y 61, 23 by 24; p9: x 77, y 61, 23 by 24; p11: x 77, y 61, 23 by 24; p13: x 77, y 61, 23 by 24; p15: x 77, y 61, 23 by 24; p17: x 77, y 61, 23 by 24; p19: x 673, y 861, 79 by 79; p20: x 705, y 368, 1 by 18 |
| `20261205_Research-Brief-01-Reading-Letter.pdf` |  | C1, C4 | against the control copy, pages drawn at 96 dpi, boxes in px; the words the same: yes. p1: 2 boxes within x 293, y 54, 415 by 959; p3: x 64, y 49, 23 by 23; p5: x 64, y 49, 23 by 23; p7: x 64, y 49, 23 by 23; p9: x 64, y 49, 23 by 23; p11: x 64, y 49, 23 by 23; p13: x 64, y 49, 23 by 23; p15: x 64, y 49, 23 by 23; p17: x 64, y 49, 23 by 23; p19: 2 boxes within x 661, y 849, 79 by 79; p20: x 693, y 356, 1 by 18 |
| `20261205_Slides-Open-Primaries-Briefing-1-Cover-1920x1080.png` | A47 | C4, C1 | ampersand B inside the wordmark: x 255, y 130, 28 by 3 px; the lockmark, 48 px box: x 1753, y 937, 46 by 46 px (197 pixels) |
| `20261205_Slides-Open-Primaries-Briefing-3-Content-1920x1080.png` | A47 | C1 | the lockmark, 48 px box: x 121, y 97, 46 by 46 px (224 pixels) |
| `20261205_Slides-Open-Primaries-Briefing-4-Data-1920x1080.png` | A47 | C1 | the lockmark, 48 px box: x 121, y 97, 46 by 46 px (224 pixels) |
| `20261205_Slides-Open-Primaries-Briefing.pdf` |  | C1, C4 | against the control copy, pages drawn at 96 dpi, boxes in px; the words the same: yes. p1: x 1752, y 936, 47 by 47; p3: x 120, y 96, 47 by 47; p5: x 120, y 96, 47 by 47; p7: x 120, y 96, 47 by 47; p10: x 120, y 96, 47 by 47 |
| `20261205_Slides-Open-Primaries-Briefing.pptx` |  | C1, C4 | The five slides' lockmark and the cover's wordmark, as in the slides' pictures; 258,135 to 259,426 bytes |
| `20261205_Table-Tent-Sign-In-Flat-Proof-2112x3264.png` | A49 | C1, C4 | the lockmark, 96 px box: x 98, y 194, 1916 by 2876 px; ampersand B inside the wordmark: x 319, y 212, 1459 by 2844 px (941 pixels) |
| `20261205_Table-Tent-Sign-In-Press-PDFX4.pdf` |  | C1, C4 | against the start, pages drawn at 96 dpi, boxes in px; the words the same: yes. p1: 2 boxes within x 61, y 109, 959 by 1439 |
| `20261205_Table-Tent-Sign-In-Reading.pdf` |  | C1, C4 | against the control copy, pages drawn at 96 dpi, boxes in px; the words the same: yes. p1: x 960, y 672, 47 by 47; p2: x 960, y 672, 47 by 47 |
| `20261205_Table-Tent-Sign-In-Standing-Proof-2144x816.png` | A49 | C1, C4 | the lockmark, 48 px box: x 961, y 673, 1134 by 46 px; ampersand B inside the wordmark: x 158, y 708, 1111 by 2 px (458 pixels) |
| `20261210_Video-End-Frame-Clean-1080x1920.png` |  | C4 | ampersand B in the wordmark on the band: x 315, y 1049, 40 by 4 px (10 pixels) |
| `20261210_Video-End-Frame-Clean-1920x1080.png` |  | C4 | L8, top right: x 1840, y 39, 15 by 2 px (4 pixels) |
| `20261210_Video-Frame-S04-Title-Safe-Width-Build-0-Clean-1920x1080.png` |  | C4 | L8, top right: x 1835, y 39, 24 by 3 px (6 pixels) |
| `20261210_Video-Frame-S04-Title-Safe-Width-Build-1-At-0-08-Clean-1920x1080.png` |  | C4 | L8, top right: x 1835, y 39, 24 by 3 px (6 pixels) |
| `20261210_Video-Frame-S04-Title-Safe-Width-Build-2-At-0-13-Clean-1920x1080.png` |  | C4 | L8, top right: x 1835, y 39, 24 by 3 px (6 pixels) |
| `20261210_Video-Frame-S04-Title-Safe-Width-Build-3-At-0-21-Clean-1920x1080.png` |  | C4 | L8, top right: x 1835, y 39, 24 by 3 px (6 pixels) |
| `20261210_Video-Frame-S04-Title-Safe-Width-Clean-1920x1080.png` |  | C4 | L8, top right: x 1835, y 39, 24 by 3 px (6 pixels) |
| `20261210_Video-Overlay-L8-1920x1080.png` |  | C4 | L8, top right: x 1840, y 39, 15 by 2 px (4 pixels) |
| `20261210_Video-Title-Frame-Clean-1920x1080.png` |  | C4 | L8, top right: x 1840, y 39, 15 by 2 px (4 pixels) |
| `20261210_Web-About-Page-1024-Light.png` | A50 | C2, C1 | the wordmark inside L3's masthead master: x 40, y 29, 221 by 22 px; the 96 px lockmark on the band: x 123, y 3098, 92 by 92 px (2984 pixels) |
| `20261210_Web-About-Page-1440-Dark.png` | A50 | C2, C1 | the wordmark inside L3's masthead master: x 85, y 29, 200 by 22 px; the 96 px lockmark on the band: x 289, y 3172, 92 by 92 px (2967 pixels) |
| `20261210_Web-About-Page-1440-Light.png` | A50 | C2, C1 | the wordmark inside L3's masthead master: x 85, y 29, 200 by 22 px; the 96 px lockmark on the band: x 289, y 3172, 92 by 92 px (2967 pixels) |
| `20261210_Web-About-Page-360-Light.png` | A50 | C2, C1 | the masthead's 16 px wordmark: x 30, y 21, 138 by 14 px; the 96 px lockmark on the band: x 42, y 3168, 92 by 92 px (2732 pixels) |
| `20261210_Web-About-Page-390-Dark.png` | A50 | C2, C1 | the masthead's 24 px wordmark: x 20, y 17, 221 by 22 px; the 96 px lockmark on the band: x 46, y 3086, 92 by 92 px (2980 pixels) |
| `20261210_Web-About-Page-390-Light.png` | A50 | C2, C1 | the masthead's 24 px wordmark: x 20, y 17, 221 by 22 px; the 96 px lockmark on the band: x 46, y 3086, 92 by 92 px (2984 pixels) |
| `20261210_Web-About-Page.html` |  | R-A and R11, with C1 and C2 | Markup alone, 10,691 bytes more: the home link holds L3's print lockup and the display wordmark beside its three pixel drawings, and the footer the smooth small lockmark beside the 24 px one, each with its rules; the redrawn 16 px and 24 px wordmarks and masthead master; the new master names. The compare tool reads two more names, "Oath & Action, home", and no other word. The 96 px lockmark on the band is the smooth display master |
| `20261215_Letterhead-Second-Sheet-Proof-1632x2112.png` | A46 | C1 | the lockmark, 48 px box: x 146, y 1948, 44 by 44 px (298 pixels) |
| `20261215_Slides-Open-Primaries-Briefing-2-Section-1920x1080.png` | A47 | C1 | the lockmark, 48 px box: x 121, y 97, 46 by 46 px (224 pixels) |
| `20261215_Slides-Open-Primaries-Briefing-5-Ask-1920x1080.png` | A47 | C1 | the lockmark, 48 px box: x 121, y 97, 46 by 46 px (224 pixels) |

The 55 that did not move: the favicon's SVG and ICO (B's 16 px master), the three menu-open captures (the open menu covers the bar), the email's file, text part, chart stills, hinge dividers and images-off captures, the Substack post's chart still, the X header, the two LinkedIn covers and the personal profile, the YouTube banner and Shorts cover, every upright video frame but the end frame, the caption files and transcript, the caption band and name plate overlays, the explainer's grid proof, the brief's nine verso proofs, and the calendar file.

## Not made

| Code | Source | Where | What is wrong | Suggested fix | Why not made | Status |
|---|---|---|---|---|---|---|
| EK3b-1 | EK, from the preflight summary, which moved in two rows | The press PDFs of the brief (page 1) and the poster: the lockmark inside L3's print lockup | Its six links now print as Stone in four inks (C59 M43 Y29 K36), about 0.7 pt wide on the brief's cover and 2.1 pt on the poster. The fifth edition's lockmark drew them as hairline strokes, which B27's press rule sets as K 100 at 0.5 pt; the new master draws them as filled bars, which that rule does not read. The count of black-plate lines fell by six in each file. The running heads' 18 pt lockmark has always printed its links as Stone bars 0.75 pt wide. Preflight reads 0 faults and the ink totals did not move | Ask a printer whether a lockmark's links under 1 pt should take the black plate alone, as hairlines do, and if so teach `press_pdf.py` to read a bar under 1 pt as it reads a stroke | No answer names it, and it would change how an approved master prints | Open |
| EK3b-2 | EK | `substack.mjs`, A28's welcome image; Rule 22.3 | The picture is made at twice the size Substack shows it and draws the 24 px master at 3.2 times. By R-C it would take the display master, as A23 now does | Rule on it with Dustin, then one line in `welcome_image()` and Rule 22.3's two rows | FE2-01 names the email header and A23 alone | Open |
| EK3b-3 | EK | Chapters 20 and 22: Rule 20.2's `Bar, from 64em` and `Under 48em` rows, Rule 20.3's `Lockmark row`, Rule 20.10's `Foot` row, Rule 22.2's `Wordmark` and `Wordmark size` rows, A23's overlay word `sides` | Each names one master where the kit now draws another, or a second one on denser screens (Requests 1, with both texts) | The editor's words, typed by me | No answer names the rows (rule 19) | Open |
| EK3b-4 | EK, by building the sample | A02, the studio sample page, in no chapter's order | `export_checks.py` fails its four light first screens on the Newsprint share (92.2 percent at 1440 px, outside 60 to 85), with the start's exports as with mine | Leave the sample out of the checks' folder, as the closing run does today, or retire the sample | Not mine to rule; it is older than this chat | Open |

## Tested

Every line is a check I ran in this run.

- `node --check` after each save of every `.mjs` file I changed, and `python3 -I -m py_compile` after each save of the six generators.
- **C6, the floor, by a unit test** (`S/a3b/EK/c6_test.mjs`, 17 cases, all pass): for the title and section styles on Newsprint `keyline()` returns the same markup as the start's function; for H3, H4, intro and body it returns B in the headline's ink with no keyline and no red declared; on White and Charcoal B stays as drawn; under 18.66 px B takes the headline's ink on every ground; a caller that names no style is refused.
- **C6 moves no kit card.** Every hinge headline the kit sets: `social-post.mjs` (the title style, 110 px), `social.mjs`'s `hinge()` for A35 and A36 (the title style, 110 px), `document.mjs` for A43 (the title style, 110 px), `share-image.mjs`'s A09 card (the title style, 110 px) and its Substack card for A27 (the section style, 80 px). All five are at or over the floor, so each keeps its red and its keyline. Of the views the kit built, one sets B in a hinge headline today, A01's (`sp-b`; I read every view's measured marks for the four classes), and its B moved by C4's edge alone, 5 boxes inside B's own box; the other headlines hold no `{B}` in their words, so the floor is proved on them by their style and by the unit test.
- **Scratch builds before the tree** of every piece, 0 faults (Status, 19:03 and 19:31 UTC).
- **One run of every chapter's order in the tree,** then A01 and A02 (Status, 19:43 UTC), and the tree's exports byte for byte my scratch builds'.
- **The proof of the moved exports** (`proof.py` on the tree, 19:51 UTC): 168 moved, 55 the same, no changed box outside a mark's box. Reading PDFs against the control copy and press PDFs against the start, each page drawn at 96 dpi; the words of all twelve PDFs the same by `pdftotext -layout`.
- **By eye,** each beside the start's (`S/a3b/EK/look/`): A23's file, the email's masthead picture, the share card's sign-off at five times, the brief's cover lockup, a running head at three times and page 19's strip.
- `export_checks.py` on the closing folder and the tree's exports: 169 of 169 views pass, the feed test on every card's new sign-off among them. `check-dimensions.py`: exit 0, 314 exports. The tracker guard: passes. veraPDF, PDF/UA-1, on the seven reading PDFs: six compliant, the LinkedIn document not, as at the start.
- **One drawing shown (R11's count)** on all ten working pages in the tree, 42 cases a page (six widths; 1x, 1.25x, 1.5x, 2x, 3x; print at 1x and 2x): one named drawing displayed in the home link and one lockmark in the footer's strip in every case, and the right one (Contracts, for AL). On every frame of A06's and A11's plates at 1x, 1.5x and 2x (66 frame cases): one drawing held and shown.
- **No replaced master is left:** a search of `work/build/app-kit/` (plates aside) and the seven generators for the names of the ten replaced identity masters and the three replaced icon files finds none; no plate's inputs or markup, no exported page and no built file of chapters 16 and 20 to 25 holds one. The 24 px lockmark master stays in three places by design (a 1x screen's footer in `web-page.mjs` and `web-site.mjs`, Rule 20.3's failure plate).
- **A strict build** into scratch at 19:50 UTC: exit 0, 0 warnings.
- The measures, two rows, by `S/measure.sh row`.

## Not tested

- **The guide's page at 1440 and 390 px (rule 20): see the last Status line.** PAGE_READ
- Forced colors and a screen reader on the two-drawing mastheads and footers. I counted displayed drawings and names in Chromium 159; AL's check is the read of record.
- Safari and Firefox. The 1x query and `:not()` are plain CSS; I ran Chromium alone. A browser that reads neither `resolution` nor `-webkit-device-pixel-ratio` shows the dense drawing, which is the safe side.
- The press files on a press, and EK3b-1's question to a printer.
- `closing_checks.cjs` and `guide_check.js`: the main session's.
- Substack's own handling of the new A23 file (the upload test stands open, as before).
- The `.pptx` in PowerPoint or Keynote; I did not open it at all in this run.
