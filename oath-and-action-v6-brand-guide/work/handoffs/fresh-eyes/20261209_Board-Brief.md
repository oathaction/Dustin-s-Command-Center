# The elevation board: the brief for its three builders

Oath & Action Brand Guide, Edition 06. December 9, 2026. Written by the main session for the design director, who builds the board in three parts (D5-18): screens, print and identity. Read your role file first, `.claude/agents/oa-design-director.md`. Paths that start with `work/` or `brief/` are relative to `/home/user/Dustin-s-Command-Center/oath-and-action-v6-brand-guide/` (the repository), unless the line says "in your scratch copy".

## 1. What the board is for

Dustin approved Gate 4, then asked a panel of thirteen outside specialists to read the whole rebuild with fresh eyes (DR-458). The panel brought 275 or so findings. The main session's synthesis, `work/ledger/20261209_Fresh-Eyes-Elevation-Report.md`, turns them into ten moves and an elevation plan: package A (inside approved scope), package B (34 named decisions that change approved work, B01 to B34), package C (five named decisions that refine locked identity, C1 to C5). Read the report's sections 3, 5 and 8 before you draw anything.

Dustin decides by sight. DR-460 asks the board to show a studio sketch beside today's for each of the ten moves and for every approved-work and locked-identity proposal that changes a drawing. Nothing in the guide, the kit or the exports changes until he answers, so every proposal is a studio sketch made from a scratch copy and labeled as one.

`work/handoffs/fresh-eyes/20261209_Synthesis-Map.json` holds each decision (`bundles`, by code, with its member findings) and each finding's full words (`findings`, by ID: `where`, `meets`, `elevation`, `evidence`, `cost`). The finding is your specification: its `elevation` cell gives the exact words, sizes and positions the reviewer proposed. Read every member finding of a decision before you sketch it. Search the JSON by ID with a short Python script; it is 440 KB.

## 2. Rules of the room

- **Your scratch copy.** Each builder has a whole copy of the project, made by the main session from the last commit, with the atlas extract and the packages in place: `/tmp/claude-0/s/609202627849/scratchpad/fe/sketch/<screens|print|identity>/oath-and-action-v6-brand-guide/`. Make every change there. Run the kit, the chart kit and any generator from inside it, so nothing writes into the repository. The application kit's commands are in its `work/build/app-kit/README.md`; the chart kit's in `work/build/chart-kit/README.md`. How chat 16b's builder made one sketch from a scratch kit is in the repository at `work/handoffs/phase-4/20261209_Chat-16b-Board-Builder-Notes.md`; read it.
- **What you write in the repository.** Only: your pictures in `work/boards/fresh-eyes/img/` (lossless WebP, named `20261209_<Decision>-<What>-<Today|Proposed|Option-A...>.webp`, for example `20261209_B05-X-Card-Proposed.webp`); your manifest, `work/boards/fresh-eyes/sketches-<screens|print|identity>.json`; your notes, `work/handoffs/fresh-eyes/20261209_Board-Builder-<Screens|Print|Identity>-Notes.md`; and, for the screens builder alone, the board's script and page (section 6). Change no chapter, generator, kit file, spec, export, ledger or other file in the repository. Run no git command there or anywhere; the main session commits.
- **The browser.** 4 cores and 15 GB serve three builders and one reviewer. Run `bash /tmp/claude-0/s/609202627849/scratchpad/fe/browsers.sh` in its own call before any command that opens Chromium (a kit build, a capture), and go on only when it prints "OK to open one". If it prints WAIT, wait a little and ask again. One browser at a time from you; close it when the command ends. Run Playwright from your scratch copy's `work/build` (`require('playwright')`, `chromium.launch()` with no options).
- Install nothing. Use no web search. Start no agents. Run Python with `-I`. Read times only from `date -u`. Never open anything under `source/`.
- **True size.** Show today's and the proposed at the same scale, true size wherever the piece fits a 1,440 px board (a 1,080 px card fits; a 2,304 px poster proof is shown reduced, with one crop at true size). Say each picture's scale in its manifest entry. Capture at device scale 2 and store the picture at that size; the board shows it at half.
- **Honest sketches.** A sketch shows what the finding specifies, drawn by the kit's own renderer wherever you can change a spec or a renderer in your scratch copy, and drawn by hand in HTML or SVG only where the kit cannot. Say which in `how_made`. Where a finding's measure does not fit (a line runs over, a wordmark falls under its minimum, a headline breaks badly), draw the nearest thing that fits, say what you changed, and say so in `fits`: a sketch that shows a proposal failing is as useful to Dustin as one that shows it working.
- **Words.** Use the proposed words exactly as the finding gives them. Where the finding marks a fact "for the research lead", keep the words and add "Fact to be confirmed by the research lead" to the entry's `caption`. Every invented person, place, date or figure keeps its Illustrative label. Quote the locked lines exactly. Your own captions and notes follow chapter 02's writing rules: plain words, active voice, no em dashes, no "X, not Y", no rhetorical triplets.
- **Locked identity** (the identity builder). Each of C1 to C5 is shown original beside proposal at 16, 24, 48 and 96 px and at display size, on Newsprint and on Charcoal, with a hard-pixel enlargement (8 times, nearest neighbor) of the 16 and 24 px drawings (CLAUDE.md gate rule 4). The originals are the master files in `work/build/assets/identity/`. Write each proposed master as an SVG file in `work/boards/fresh-eyes/proposed-masters/` (a new folder; these are proposals, never the masters themselves), named `20261209_<Mark>-Proposed.svg`.

## 3. The manifest

`work/boards/fresh-eyes/sketches-<name>.json`, a list. One entry for each sketch:

```json
{"id": "B05-x-card", "decision": "B05", "move": 2,
 "title": "The X card with the wordmark in its foot band",
 "today": [{"file": "img/20261209_B05-X-Card-Today.webp", "label": "Today", "px": [2160, 2700], "shown_at": "half its pixels: true size, 1080 by 1350 px"}],
 "proposed": [{"file": "img/20261209_B05-X-Card-Proposed.webp", "label": "Proposed", "px": [2160, 2700], "shown_at": "true size"}],
 "caption": "One or two plain sentences: what changed, measured.",
 "alt_today": "...", "alt_proposed": "...",
 "how_made": "The kit's social-post renderer in the scratch copy, with ... changed",
 "fits": "Yes. The wordmark draws 456 px wide, above L1's 152 px minimum at a 360 px feed.",
 "findings": ["FE1-02", "FE9-01", "FE12-09"]}
```

A decision with a choice (B13's three headlines, B16's question lines, B30's keyline) carries each option as its own picture under `proposed`, labeled "Option A: ..." and so on, with the studio's recommended option first.

## 4. The three slices

### Screens (scratch copy `sketch/screens`)

| Sketch | Decision | What to draw | Read |
|---|---|---|---|
| S1 | B01, B02 | The home page's first screen at 1440 by 900 and at 390 by 780, today and proposed: the reader promise under the masthead, one line under each pillar's word, the open-step line where the pillar row wraps, the theme switch moved to the footer from 64em, each pillar word a link | FE1-01, FE3-01, FE6-01, FE6-02, FE12-01, FE6-08, FE6-10, FE3-07 |
| S2 | B05 | A one-figure card (the X card, A33) and the carousel's first slide (A35) with the wordmark in the Charcoal foot band, the lockmark kept; also shown reduced to 360 px wide, as a feed draws it | FE1-02, FE9-01, FE12-09 |
| S3 | B23 | The X card with its figure as the largest type; the Instagram chart card (A34) with the plot at least 320 px tall | FE9-08, FE5-03 |
| S4 | B06, B07 | The YouTube thumbnail with the wordmark on its band; the upright end frame (1080 by 1920) with the wordmark on the Charcoal band and the line that names where to act | FE9-05, FE7-04, FE7-05, FE12-10 |
| S5 | B08 | The carousel's last slide with the hinge divider, "What you can do" and one step | FE9-02, FE1-03 |
| S6 | B10 | The atlas home at 390 by 780, first screen: today, and proposed with the reader-first intro and the questions before the drawing; and one frame of a pressed question whose answer opens with the locator | FE3-03, FE6-03, FE6-09, FE12-03, FE12-04 |
| S7 | B16 | The atlas home's drawing at 1440 px with the three part questions, today and proposed ("Who owns what?", "Who gets heard?", "Who do the rules serve?") | FE1-08, FE11-04, FE3-17 |
| S8 | B03 | The About page's first screen at 1440 and 390 px, drawn with the site's own masthead, type and footer | FE1-06, FE3-08, FE11-12 |
| S9 | B09 | The Act page's "How to send a comment" in six steps, with the "In short" block; the article's last section with the hinge divider and one end mark | FE3-02, FE3-04, FE10-10, FE1-05, FE6-06 |
| S10 | B21 | One long-titled chart at 390 px, today and with its title cut to one finding and its measure line stopped at the measure, so the drawing rises (chart S16 or S25, by the chart kit in the scratch copy) | FE5-01, FE5-02 |
| S11 | B32, B31 | The wide chart frame with the video's question held above the chart; and the hinge's motion as two strips of six frames, today's order and the proposed, read from Rule 17.6's code set at fixed times | FE7-06, FE7-01, FE7-03 |
| S12 | B15, B33 | The guide's cover with chapter 01's sentence and a cropped ampersand B, beak inside; the colophon with its new row; the guide's masthead with a "Find a rule" field. Draw these as HTML over a capture of today's first screen | FE1-11, FE12-11, FE13-01, FE6-04 |

### Print (scratch copy `sketch/print`)

| Sketch | Decision | What to draw | Read |
|---|---|---|---|
| P1 | B13 | The poster, reduced, with three headlines: "The hearing rules & your 90 seconds." (recommended), "You get 90 seconds.", and today's; the access line and the question line in the deck; one true-size crop of each headline | FE3-05, FE4-02, FE1-07, FE3-18, FE12-12, FE8-16, FE2-17 |
| P2 | B24 | Research brief 01, page 10 with chart S100's own title and guide; page 13 with the six events as a numbered list under the axis; page 19 with its two new slots | FE8-01, FE8-04, FE5-15, FE8-08 |
| P3 | B25 | Page 5 with the resident's question in the quotation's place | FE4-03, FE4-09 |
| P4 | B26 | The cover's headline and one part opener, cropped at twice size: today's spacing; with a word space of +0.05 em; with the letter after r at the font's own space; with both. And the guide's tagline at display size, today and with the r repaired | FE8-02, FE2-05 |
| P5 | B29 | The cover with ampersand B placed so the trim takes its tail and the foot of its bowl and its beak stays inside: the two tests FE8-07 names, beside today's | FE8-07, FE2-03 |
| P6 | B28 | The explainer's back with its notes in two columns and the front's tracker on the grid; one new slide layout, the ask | FE8-11, FE8-15, FE8-12 |
| P7 | B11 | The first Illustrative label with its meaning, on the report's cover and on the poster: "Illustrative: we invented ..." as FE12-02 writes each | FE12-02 |
| P8 | Package A | Three covers side by side at one scale, issues 02 and 03 invented and labeled Illustrative, as FE8-03 specifies | FE8-03 |

### Identity (scratch copy `sketch/identity`)

| Sketch | Decision | What to draw | Read |
|---|---|---|---|
| I1 | C1 | The lockmark's two smooth masters on the approved proportions, beside today's masters, at the five sizes on both grounds; and Research brief 01's cover and page 5 sign-offs, today and with the smooth master | FE2-02 |
| I2 | C2, C4 | The wordmark's 16 px and 24 px masters redrawn so twin letters match and stems sit on whole pixels, beside today's, with hard-pixel enlargements; ampersand B's inner edge, today and straightened, at display size and enlarged | FE2-04, FE2-11 |
| I3 | C3 | Master files for L4, L5, L6 and L7, drawn from the approved masters on Rule 03.2's layouts, each at its minimum and at display size | FE2-07, FE13-10 |
| I4 | C5 | The hinge diagram with IMPROVE in place of IMPACT, at display size and at its 533 px minimum, beside today's | FE1-17 |
| I5 | B30 | The site's masthead on a phone at device scale 2: the 24 px master drawn at 48 device pixels (today) beside the display master at the same size; a hinge headline at 26 px on Newsprint with today's keyline, with B in the headline's ink, and with red B and no keyline; chapter 03's opener leading with four lockups | FE2-01, FE2-06, FE2-08 |

## 5. Your notes

`work/handoffs/fresh-eyes/20261209_Board-Builder-<Name>-Notes.md`: what you drew and how; each place a finding's measure did not fit and what you drew in its place; routine calls as lines of the form `- D5-xxx | decision | reason`; Tested and Not tested as two lists; a change log. When you finish, reply to the main session in under 250 words: your manifest's path, the count of sketches, each proposal that did not fit as specified, and what you could not draw.

## 6. The board itself (the screens builder)

After your sketches, write `work/build/scripts/fresh-eyes/elevation_board_build.py` in the form of `work/build/scripts/phase-4/gate4_build.py` (read it; reuse its page frame, its themes and its `--check`). It builds `work/boards/fresh-eyes/20261209_Fresh-Eyes-Elevation-Board.html` and reads, on every build: the report (`work/ledger/20261209_Fresh-Eyes-Elevation-Report.md`), the map (`20261209_Synthesis-Map.json`), the three manifests (a missing manifest or picture is drawn as a labeled gap, never as a failure, so the board builds while the other two builders work), and, when it exists, `work/handoffs/fresh-eyes/20261209_CD-Projected-Scores.json`. The report's words change while you work; read them from the file at build time and copy none into the script.

The panels, in order:

1. **What you decide.** The reply line from the report's section 8, the counts by package, the four choices, and B20 set apart with its three courses. This panel opens the page.
2. **What the brand says to a stranger today.** The report's section 2, with three or four pictures of today's work.
3. **The ten moves.** One block for each move: the report's paragraph, then its sketches, today beside proposed at one scale.
4. **Approved work, by name.** One card for each of B01 to B34 in order, marked "Settled work: needs your answer by name": the decision's title, what it changes by name, today's and the proposed words from the report's "Today and proposed, in brief" table, its sketches where it has them, the findings behind it and the studio's recommendation. B20 has no recommendation line inside "as recommended"; print its three courses.
5. **Locked identity, by name.** One card for each of C1 to C5, original beside proposal at 16, 24, 48 and 96 px and at display size, on both grounds, marked "Locked identity: the original stays in force until you answer".
6. **The path to 5.** The report's scorecard, with the creative director's projection beside the main session's when its file exists.
7. **Inside approved scope, the holds and the declines.** The report's tables under disclosures.
8. **The register's triage, the cost and the plan**, from the report's sections 6 and 7.
9. **Tested and Not tested**, from the report's section 8.

The page is private, light and dark, readable at 1,440, 390 and 360 px with no sideways scroll, every picture with its alt and its size set, every in-page link resolving, no straight quote in its text. `--check` runs axe at those three widths in both themes on a copy wrapped as the host wraps the page, as `gate4_build.py --check` does. Give the page its `<title>` and a `<meta name="claude:search">` of two to four plain sentences.

The main session reads the board, the editor reads its words and the creative director scores it; you then have one fix turn.
