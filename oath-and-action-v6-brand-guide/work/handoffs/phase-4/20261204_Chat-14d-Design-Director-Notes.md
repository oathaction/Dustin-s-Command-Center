# Chat 14d design director notes

Brief: `work/handoffs/phase-4/20261204_Chat-14d-Brief.md`, section 3.4. Scratch: `/tmp/claude-0/s/047358340150/scratchpad/c14d/design-director/`.

## Where I am

- 19:05 UTC: read the brief (sections 1 to 5), my role file, `CLAUDE.md`, V40 sections 1 to 3, DR-371 to DR-395, the register's chat 14c section, the chat 14c editor's W1, W3 and W8, and the board builder's routine calls and "L8 measures". The legend lines' contract (item 1) is written below under "Contracts".
- 19:07 UTC: item 5 done in `phase4_ch20_build.py` (run under the lock; only `s-20-files.html` moved). Item 6: no plate in chapters 16, 20 or 21 holds more than one switch today (contract S below), so chapters 20 and 21 take no switch name; chapter 16 is counted again once A21 is rebuilt. Items 2 to 4 wait on the editor's turn in `phase4_ch16_build.py` and `phase4_ch23_build.py` and on the engineer's rebuild of A21 and A38. Next: reading chapter 16's and 23's plate code for items 2 to 4.

## Contracts

### L. The legend lines (DR-378, W3), for the editor and the engineer

**L1. Which frames.** A frame is shown below true size when its row's label prints "shown at N percent on a 1440 px screen": the generators' `row_scale()` under 0.995, or the opener's own scale in `s_opener()`. Read from the page of record's specimens and the kit's plates, the six plates DR-378 and the register name hold eight such views with 13 notes:

| Plate | View | Shown at | Notes the frame draws today |
|---|---|---|---|
| `s-22-opener` | A26 `390-opener` | 90 percent | 1: "The bar, the wordmark and the title’s size: measured on a live Classic publication, November 28, 2026" |
| `s-22-1-correct` | A23 `header-1440` | 50 percent | 1: "The wordmark 24 px tall, the size we set, in a bar 76 px tall: Substack’s bar runs the wordmark size plus 52 px, measured on two live Classic publications, November 28, 2026" |
| `s-22-3-correct` | A28 `1440` | 50 percent | 1: "The image 680 by 315 px in Substack’s box: measured on a live Classic publication, November 28, 2026" |
| `s-22-4-correct` | A26 `1440-screen` | 50 percent | 1: "The bar, the wordmark and the title’s size: measured on a live Classic publication, November 28, 2026" |
| `s-23-15-correct` | A39 `banner-devices` | 65 percent | 3: "At a 1,440 px window and wider, drawn 1,070 by 172.5 px: measured December 1, 2026"; "At a 1,024 px window, drawn 856 by 138 px: measured December 1, 2026"; "At a 390 px window, drawn 374 by 60.3 px: measured December 1, 2026" |
| `s-23-15-correct` | A39 `channel-1440` | 50 percent | 2: "Typed by YouTube"; "The thumbnail’s size in YouTube’s grid: our estimate" |
| `s-23-21-correct` | A41 `company-1440` | 50 percent | 2: "Typed by LinkedIn"; "The cover, the logo and their places: measured December 1, 2026; the column’s parts: our estimate" |
| `s-23-21-correct` | A41 `personal-1440` | 50 percent | 2: "Typed by LinkedIn"; "Every place and size here: our estimate" |

Every other frame with a note in these six plates shows at true size and keeps its note inside, as today (A23 `header-390`, A26 `390-screen`, A28 `390`, `free-600`, `imported-375`, A39 `channel-390`, A41 `company-390`, `personal-390`).

Three more views draw notes inside frames shown below true size, in plates the brief does not list: A32 `profile-1440` at 75 percent (`s-23-8-correct` and `s-23-opener`, 2 notes), A33 `linkedin-feed` at 70 percent (`s-23-22-correct`, 2 notes) and A37 `linkedin-card` at 70 percent (`s-23-24-correct`, 3 notes). DR-378's words reach them ("each measure note drawn inside a frame shown below true size"); the register's row and the brief name CD-S1's six. They wait for the main session's word (Requests, R1). If they join, the mechanism below takes them with words only: lines in `PAGES`, no other code.

**L2. Where the words live.** In the chapter's generator, beside the note's own words: `PAGES[aid]['legend_lines'][view]`, a list of strings, one line for each note the frame draws, in the order the frame draws them (top to bottom, then left to right; the table's order above). Each line is in W3's form: the note's own words ending in a period; where the note names no part ("Typed by YouTube"), the part's name before the colon ("The channel’s name, Oath & Action: typed by YouTube."). The editor writes them in her turn: A23, A26 and A28 in `phase4_ch22_build.py`; A39 and A41 in `phase4_ch23_build.py`. They reach the kit through `--page-words all`, the way the numbered legend's words (`PAGES[aid]['legend']`) do. The note's own words (`PAGES[aid]['tags']` and the kit's fields) stay as they are, since the exported files still draw them.

**L3. The kit (the engineer: `est_tag` and the renderers that call it in `renderers/substack.mjs` and `social.mjs`, and `kit-frame.mjs` for the plate's record).** For a view that has `legend_lines`:
- a. The frame the plate places draws no note. Each note's box keeps its place and size, so every other part of the frame sits where the exported file draws it; the box has no ink, and none of the note's words stay in the frame's markup or its word list.
- b. Every exported file stays byte for byte as today, its notes drawn, and its manifest entry with it. None of these views' exports is named in the brief's section 2; each is a file a reader opens at true size, where the note draws at 13 px.
- c. The plate's view record gains `lines`: the generator's lines for that view, as given, in order.
- d. The kit faults when a view's count of lines differs from the count of notes it draws, naming the view and both counts.
- e. A view with no `legend_lines` draws as today, byte for byte, and its record gains no key.
- f. The view's alt stays as written (D4-xxx below).

**L4. The generators (the design director, in the layout turn: `legend()` and the plate builders in `phase4_ch22_build.py` and `phase4_ch23_build.py`).**
- a. `legend(aid, keys)` returns today's numbered list unchanged, then, where any view in `keys` has `lines` in the kit's plate, `<ul class="lgm">` with one `<li>` a line: the row's views in order, each view's lines in order, words escaped as the numbered lines are. No numeral and no `lgn` span: no box in the frame keys the line.
- b. Its style is a block of its own, `LM_STYLE`, set after `LG_STYLE` in each plate builder that calls `legend()`: `.lgm{margin:8px 0 0;padding:0;list-style:none;` the caption type `;color:var(--oa-color-text-secondary)}.lgm li{margin:4px 0 0}`. That is the numbered legend's type, ink, left edge and spacing, in roman (the in-frame tag's italic stays in the frame), and no display rule: the line describes the frame, so it shows with the safe areas on or off. The generators' pruning empties the block in every plate without a line, so those plates stay byte for byte.
- c. Its place is inside the frame's row (`.rw2`), right after the numbered list and before the phone line (`.wl`) and the file line (`.fl`). Under 48em, a page's row that gives way to its export's line (`.wln`) hides the legend lines with its frame, since the export it opens draws the notes at true size; a frame that stays on a phone keeps its lines.
- d. A view with `legend_lines` in `PAGES` whose plate carries no `lines` yet raises `Waiting` ("the kit has not drawn {aid} {view} with its legend lines yet"), as an undrawn plate does today.
- e. The generator reports, on its run, every frame it places below true size whose plate still draws a note, with the plate, the view and the scale. With L1's three further views open it reports and does not fail.

**L5. Proof.** After the editor's words, the engineer's rebuild and my turn: 13 legend lines on the page (20 if R1's three join), each at the caption type's 14 px at every width; every plate without a line, and every export, byte for byte as before; a probe of the six plates at 1440, 1024, 390 and 360 px (item 7).

### S. The switch names (DR-383, item 6), for the editor

Counted in the page of record (`work/boards/phase-4/chat-14c/20261204_Guide-Preview-V17.html`, every `oa-app-switch` label by figure) and again from today's specimens and the kit's plates (a placement takes a switch when a frame it places draws an overlay and its switch is not "none"): chapters 16, 20 and 21 place four switches, one a plate: `s-16-11-correct` (A21 `1080-light`), `s-16-11-failure` (A21 `1080-light-misheard`), `s-20-10-correct` (A09 `1200-light`) and `s-20-11-correct` (A10, six views, one with an overlay). Chapter 16's other A21 placements (`s-16-10-correct`) take `data-oa-app-switch="none"`; chapter 21's frames draw no overlay. So no plate in these chapters holds more than one switch, and B4's "as chapters 22 and 23 do" names none: chapters 22 and 23 name a switch only where its plate holds more than one (AL-63: "A plate holds one switch, or each switch names its row in words"). Chapters 20 and 21 stay byte for byte on this item. Chapter 16 is counted again after A21's rebuild and Rule 16.11's plates (item 4); if a plate there then holds two or more, the editor's words go under "Words for" with the plate's id and view, and I place them as `data-oa-app-name`.

## Routine calls

- D4-xxx | The legend lines' words live in the generators' `PAGES[aid]['legend_lines']` and reach the frames' plates through the kit, as the numbered legend's words do | The kit's note words and the line's words then sit in one file a chapter; a note whose words or count change trips the kit's count check rather than drifting from its line
- D4-xxx | In a frame shown below true size, the note's box stays in place with no ink, and the exported files keep their notes | The exports of chapters 22 and 23 are approved and no answer names these files (brief section 2); keeping the box keeps every other part of the frame where the file it opens draws it
- D4-xxx | The legend lines set in the numbered legend's caption type in roman, flush with its left edge, 8 px under the frame or the numbered list and 4 px apart, in a list of their own that always shows | W3 asks the legend's type with no numeral; a block of its own leaves the shared `.lg` block, which chapters 20 to 23 draw once, byte for byte
- D4-xxx | Chapters 20 and 21 take no `data-oa-app-name`: each of their plates holds one switch at most | B4 asks the approved chapters to name their switches as chapters 22 and 23 do, which name a switch only where a plate holds more than one; counted in the page of record and from the specimens (contract S)
- D4-xxx | Chapter 20's file names set with `font-variant-ligatures: no-contextual` through a `fn` class on the file cell and one rule in the table's style, chapter 22's own form | DR-384; the specimen's rule and class carry the setting, so only `s-20-files.html` moves
- D4-xxx | The views' alts stay as written, though four name the note's words (A26 `1440-screen`, A39 `channel-1440`, A41 `company-1440` and `personal-1440`) | The kit's view alt is also the exported file's alt in the manifest, and that file still draws the note; the line sits right under the frame, so a screen reader meets the words twice at most and nothing false

## Done

- Item 1, the legend lines' contract: written above, 19:05 UTC.
- Item 5, chapter 20's file names (DR-384): `work/build/scripts/phase-4/phase4_ch20_build.py`, `FILES` gains `.tb td.fn{font-variant-ligatures:no-contextual}` and the file cell in `s20_files()` gains `class="fn"`. Run under the lock: `chapter 20: 11 rules, 24 specimens`; `git diff --stat` on `work/build/guide/` moved `specimens/s-20-files.html` alone (6,835 to 7,308 bytes: the rule and 30 `class="sx-fn"` attributes); `chapters/20-web.json` and `manifest-web.json` kept their bytes. Chapter 20's page bytes are read at the strict build.

## Requests

- R1 | Main session | DR-378's scope: A32 `profile-1440` (75 percent, `s-23-8-correct` and `s-23-opener`), A33 `linkedin-feed` (70 percent, `s-23-22-correct`) and A37 `linkedin-card` (70 percent, `s-23-24-correct`) draw 7 notes inside frames shown below true size, at about 9 to 10 px, in plates the brief's list leaves out. Include them (the editor writes 7 lines; nothing else changes) or leave them as they are and register them?

## Not fixed

| Code | Source | Where | What is wrong | Suggested fix | Why not made | Status |
|---|---|---|---|---|---|---|

## Tested

- The views with notes and their scales: read by script from the kit's plates (`work/build/app-kit/plates/*.json`, `data-kit-label="estimate"`) and the specimens' row labels (`work/build/guide/specimens/s-2[23]-*.html`).
- The exports of the eight views: A26 `1440-screen`, A28 `1440`, A39 `channel-1440`, A41 `company-1440` and `personal-1440` have PNG exports in the manifest, whose alts name the notes; A23 `header-1440`, A26 `390-opener` and A39 `banner-devices` have none.

## Not tested

- Nothing built or drawn yet.
