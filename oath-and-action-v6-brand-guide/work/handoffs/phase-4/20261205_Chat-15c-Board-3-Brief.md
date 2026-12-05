# Chat 15c brief: Phase 4 board 3

Written December 5, 2026 by the main session. Phase 4 is active (Gate 3, G3-01 to G3-09). Handoff V43 sets this chat, and Dustin approved its plan on December 5 (DR-418 to DR-421). Chat 15b reviewed chapters 24 and 25, ran the fix pass and DR-191's second pass, and the creative director passed all 32 items at 4 or more (`work/handoffs/phase-4/20261205_Chat-15b-CD-Rescore.md`); this chat's short round applied DR-417 and the open rows that change board 3's pictures (`20261205_Chat-15c-Brief.md`), and the creative director's look scored what it changed (`20261205_Chat-15c-CD-Look.md`). This brief builds Phase 4 board 3, where Dustin decides chapters 24 and 25 and the items only he can answer. Every path is relative to the project folder `oath-and-action-v6-brand-guide/`. Write your calls as `- D4-xxx | decision | reason`; the main session numbers them.

Three agents, each continuing from the short round (DR-420), one writer per file:

| Agent | Writes | Notes file in `work/handoffs/phase-4/` |
|---|---|---|
| Editor | Its notes only: the words section 5.1 lists, then a read of the board's text | `20261205_Chat-15c-Editor-Notes.md`, a new section "## Board 3" |
| Board builder (the design director) | `work/build/scripts/phase-4/board3_build.py` (new), `work/boards/phase-4/board-3/` (new), its notes, its scratch | `20261205_Chat-15c-Design-Director-Notes.md`, a new section "## Board 3" |
| Creative director | Its review of the board | `20261205_Chat-15c-CD-Board-Review.md` |

## 1. Read first

1. Chat 14c's board brief, `work/handoffs/phase-4/20261204_Chat-14c-Brief.md`, the form this board follows, and board 2 itself: `work/build/scripts/phase-4/board2_build.py` and `work/boards/phase-4/board-2/20261204_Phase-4-Board-2.html`. Dustin answered board 2 in one line; board 3 keeps that form (DR-368).
2. The register's chat 15b section and its outcomes (`work/ledger/20261116_Deferred-Fixes-Register.md`, from "## Chat 15b"), and this chat's notes: each board item below names its rows.
3. The creative director's chat 15b review, rescore and scores (`20261205_Chat-15b-CD-Review.md`, `-CD-Rescore.md`, `-CD-Scores.json`, "What board 3 must show") and the five readers' "For Dustin" sections in `20261205_Chat-15b-Review-*.md`.
4. Section 2 of this brief, then your section.

## 2. Settled and not to be changed

Everything in the short round's brief, section 2, DR-418 to DR-421 included. A change to settled work is never the "As recommended" answer: it goes on the board by name, its original beside the proposal at true size (CLAUDE.md gate rule 4; D4-428). Chapters 24 and 25 are not yet approved: board 3 asks for that.

This board changes no chapter, specimen, generator, renderer, spec, plate or export in the repository. Every proposal is a labeled studio sketch made in scratch (DR-367's form): "Studio sketch: no file in the guide or the kit has changed."

## 3. What board 3 shows and asks

The board follows the Gate 3 report's section 9 ("Phase 4 board 3": the report pages at full size in the reader; the print pieces and slides at true size) and V43's section 2E, ranked in three groups (DR-368), each item with its register code, its original beside the proposal at true size where something would change, the studio's recommendation, and the reason in a sentence or two. One reply line takes every recommendation and names the settled items apart: "Board 3: items … as recommended; and by name, items … as recommended."

### Group A: chapters 24 and 25

| Item | What Dustin decides | Sources | Recommendation |
|---|---|---|---|
| A1 | Chapters 24 and 25 as built, with the application kit's files A44 to A49 and the creative director's scores | The rescore and second look (32 of 32), this chat's look | Approve them; they join the settled list. Shown: the twenty pages of Research brief 01 at true size (US Letter at 96 px to the inch, 816 by 1,056 px), as spreads in the order the booklet opens, each matched beside the V5 page it replaces (DR-404; V5's twelve in `work/handoffs/phase-4/chat-15-v5-report/`; the match from the twenty-page specs' hand-overs 1 and 1.5); the reader at 1,440 and 390 px with its pacing strip; the explainer's two faces, the letterhead and the tent at true size; the three slides at 1,920 by 1,080 shown at a stated scale with one true-size crop; the poster at a stated scale with its headline and labels at true size; the scores table with every item's six scores; the kit README's new sections ("A research brief", "A print piece", "A slide") beside the applications |
| A2, by name (DR-356) | The CMYK values for the seven brand colors, from the GRACoL 2013 uncoated profile, marked "to be proofed" | `20261201_Chapter-24-25-Specs.md`, DD15a-5.2 and 5.3; `work/build/app-kit/color/` | Approve them as the values a printer proofs; Newsprint as a light ink on white uncoated stock, no Pantone until a printer proofs. Each swatch labeled as a screen picture of a print value |
| A3 | The poster's photograph (15b-CR-1): today's labeled placeholder beside a form with no photograph, where the type rises into the space | The craft reader's "For Dustin" 2; the creative director's risks | The studio's recommendation, written by the builder and the creative director from both drawings at true size: which form the poster ships until a photograph is commissioned (Q-04 stays open) |
| A4 | The poster's headline (15a-DD-1): Inter Tight 800 at its tracking today, against ADA 703.5's letter spacing as a benchmark, beside Inter 700 at +0.03 em | 15a-AL-7's measures (proportion 88.7 to 95.4 percent, stroke 12.8 to 24.1, spacing 0 to 15.4 percent on the headlines against a 10 percent floor); the craft reader and the accessibility reader disagree | Settled work if it changes Rules 06.1 and 06.4 (chapter 06): mark it "Settled work: needs your answer by name" if the recommendation changes them. Show both at true size on a crop of the poster and at reading distance |
| A5 | The producer route (DR-418) | The engineer's `chat-15c-producer-route/` and the README | Information with one line: the route exists for all three types; a fresh producer reruns the test in chat 16 |

### Group B: settled work, each marked "Settled work: needs your answer by name"

| Item | What Dustin decides | Sources | Recommendation |
|---|---|---|---|
| B1 | BR-S1: the arrow (U+2190 to U+2193) in the guide's own Inter and Inter Tight Latin WOFF2 subsets, so the page and every proof draw "→" in the brand's face; today the shell's pillar row and page 20's and the poster's pillar lines draw it in a system face | The register's BR-S1 row; Engineer P's measure (+92 to 96 bytes a static face) | Yes. Show today's arrow and Inter's at true size and 8x, in the shell's pillar row and on page 20 |
| B2 | 15b-MS-1: the kit's `alt_misses()` counts a run as carried only when the alt holds it whole, at the next shared kit change; approved chapters' alts that miss a word gain it | The register's 15b-MS-1 row | Yes, at the next shared kit change, each changed alt listed before it lands |
| B3 | Anything else the short round or the board's own reading finds in approved work | This chat's notes | Each by name, its original beside its proposal |

### Group C: low and information-only items, one item with defaults

One item, one answer, each line with its default: CD-S11 (the reader's strip under 48em: Phase 5's finishing pass); 15b-EV-1 (the data file's note: at its next write); ED15b-2 (the plates gloss: if a later review asks); 15b-MS-2 (the shell under 200 percent text zoom: the next shell change); ER15b-4 (the atlas style's `.ln` rules: a check at Phase 5, any fix on Dustin's word); ST-6 (the invented hearing's calendar against the General Court's real one: a known limit, the sheet labeled as it is); EP15-4 (the `.pptx` embeds its fonts when saved from PowerPoint: Phase 5).

### Information, no answer asked

- DR-417 as applied, with block 01 before and after.
- DR-409's shares as measured on the build of record: the cover, each part's opener, every spread and the booklet (73.9 percent Newsprint), and chapter 25's pieces under DR-416.
- Rule 24.12's lengths (4, 8, 12, 16, 20 and 24 pages) as page plans, each closing on the back cover.
- The press readings, simulated through the profile, with the five rows that wait on a printed proof (DR-412): 15a-DD-2, 15a-DD-3, DD15-6 (pages 8 and 14 side by side), 15-DV-4, EP15-6.
- Rule 01.9's count across chapters 24 and 25 (DR-415).
- Page weight: the chapters' bytes against their allocations and the projection, from the strict build's report.
- Version 20 of the chapters page, with its link.

## 4. The sketches

Each labeled "Studio sketch: no file in the guide or the kit has changed." Make each in scratch, by the kit run in a scratch copy (`cp -r` of `work/build`, `work/handoffs/phase-4` and what the kit reads, never `source/`) under the lock, with `--out`, `--exports` and `--plates` all set to scratch.

1. A3's poster with no photograph, the type rising into the space, at the same scale as today's.
2. A4's headline in Inter 700 at +0.03 em, on a crop of the poster at true size.
3. B1's arrow in Inter and Inter Tight at true size and 8x beside today's system-face arrow.

## 5. What each agent does

### 5.1 Editor

Write these words in your notes under "## Board 3", "Words for the board", each with where it would go if Dustin approves, and read each against chapter 02 by script and by eye. Keep every fact as its source holds it.

- W1. Each item's recommendation and reason, from the builder's draft, in plain sentences that open on words, not codes.
- W2. A3's and A4's recommendations once the builder and the creative director agree the form.
- W3. The reply line.

Then wait. The main session resumes you for a read of the board's text (every word on it, by script and by eye) before the creative director scores it.

### 5.2 Board builder

Build `work/build/scripts/phase-4/board3_build.py` on `board2_build.py`'s form (a build that reads, a `--capture` form that opens a browser only on the gate's words), writing `work/boards/phase-4/board-3/20261205_Phase-4-Board-3.html` and its `img/` folder (lossless WebP). Start with what waits on nothing (the exports at true size, the V5 pages, the captures, the scores table, the README's contents, the weight figures), and place the editor's words when they land. Every item in section 3 in its group and order, with its code, its sources read and its recommendation checked against section 2.

- **Exports at true size** from `work/build/exports/phase-4/`, with the manifest's alts and `carried_by` (`20261121_Phase-4-Exports-Manifest.json`) and their sizes from `python3 -I work/build/app-kit/check-dimensions.py` (it reads, it writes nothing).
- **The guide's plates** from the page of record (section 6) by `work/build/scripts/phase-4/review_capture.cjs`, copied into your scratch first if you edit its selectors.
- **The board itself:** no sideways scroll at 1,440, 1,024, 390 and 360 px, axe at 0 violations, a light and a dark theme as board 2 has, every picture with an alt that carries its words, headings in order. At most 250 files and 60 MB with the page; say so before you pass 250. Words follow chapter 02; read the board's text by script after each build (0 em or en dashes, 0 filler or corporate words, 0 straight apostrophes between letters, 0 slots left) and say so in your notes.

### 5.3 Creative director

When the main session resumes you with the built board: score it on the six criteria, one sentence of reason a score; read every recommendation against section 2 (a change to settled work never sits inside "as recommended"); check that every original sits beside its proposal at true size, that the groups and the reply line follow DR-368, that every item V43 section 2E and your own "What board 3 must show" name is on it, and that Dustin can answer from the board alone. Must fix and Should fix with owners. Read pictures and the board's HTML; open a browser only for a short check a picture cannot answer, on the gate's words.

## 6. How to look

- **The page of record.** The strict build of the short round's final commit, on a clean worktree: `/tmp/claude-0/s/212966630483/scratchpad/c15c/final/guide.html`, its build report beside it (commit 7ff791a4, 15,393,097 bytes, SHA-256 a154ce38ae16b3df…, strict build exit 0, 0 warnings). Read it; never write into that folder. Anchors: `#reports`, `#print`, `#rule-24-3`, `#fig-s-24-opener`.
- **The before files:** `/tmp/claude-0/s/212966630483/scratchpad/c15c/open/guide.html` and `c15c/before/` (commit 9a788ed2), for B1's today.
- **Load.** 4 cores, 15 GB. The main session's four-width guide check runs in the background for about 65 minutes: one browser of yours at most beside it. Before you open one, run `bash /tmp/claude-0/s/212966630483/scratchpad/c15c/browsers.sh` on its own call and open yours only on its words "OK to open one". One tab at a time.
- **Scratch:** `/tmp/claude-0/s/212966630483/scratchpad/c15c/board/` by absolute path; set `TMPDIR` there. Check `git status` for stray files you made.
- **Lock.** Any kit build or generator run, even in a scratch copy, runs under `flock /tmp/claude-0/s/212966630483/scratchpad/c15c/build.lock <command>`.
- Python that reads supplied or downloaded files runs with `-I`. Read the clock with `date -u` in its own call before you write any time.

## 7. Notes and replies

Write your notes early and add to them as you go. Sections: "Where I am", "Routine calls", "Done", "Requests", "Not fixed" (in the register's form), "Tested" and "Not tested", kept apart, only checks you ran. Edit no file but your own (section's table). Never touch `source/`, `work/ledger/`, `deliverables/`, any generator, chapter file, specimen, renderer, spec, plate or export. Do not commit, push, stash or run `git checkout --`. Reply to the main session in 150 words or fewer.

## 8. Who fixes what (for an Owner field)

| Owner | Owns |
|---|---|
| Board builder | `board3_build.py`, the board folder, the sketches |
| Editor | Every word Dustin reads on the board and every proposed word |
| Creative director | The scores |
| Main session | The publish, the ledgers, anything outside the board |
| Dustin | Every item in section 3 |
