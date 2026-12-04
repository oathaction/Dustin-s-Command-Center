# Chat 14d design director notes

Brief: `work/handoffs/phase-4/20261204_Chat-14d-Brief.md`, section 3.4. Scratch: `/tmp/claude-0/s/047358340150/scratchpad/c14d/design-director/`.

## Where I am

- 19:05 UTC: read the brief (sections 1 to 5), my role file, `CLAUDE.md`, V40 sections 1 to 3, DR-371 to DR-395, the register's chat 14c section, the chat 14c editor's W1, W3 and W8, and the board builder's routine calls and "L8 measures". The legend lines' contract (item 1) is written below under "Contracts".
- 19:07 UTC: item 5 done in `phase4_ch20_build.py` (run under the lock; only `s-20-files.html` moved). Item 6: no plate in chapters 16, 20 or 21 holds more than one switch today (contract S below), so chapters 20 and 21 take no switch name; chapter 16 is counted again once A21 is rebuilt. Items 2 to 4 wait on the editor's turn in `phase4_ch16_build.py` and `phase4_ch23_build.py` and on the engineer's rebuild of A21 and A38. Next: reading chapter 16's and 23's plate code for items 2 to 4.
- 19:26 UTC: my layout changes for the three shared generators are written and tested in memory, ready for my turns (all in my scratch, each a script whose every replacement must match once): `patch_legend_lines.py` (22 and 23: `legend()` prints the plate's `lines` as `<ul class="lgm">`, `LM_STYLE`, the L4e report), `patch_ch16.py` (the storyboard's type-drawn cells grow past 16:9 on the correct plate; A21's live legend in each of Rule 16.11's 270 px wrappers, in chapter 23's style block word for word) and `patch_ch23_item2.py` (version B with W8's line under it, after the legend). Against the generators as they stood, chapters 22 and 23 build byte for byte and chapter 16 moves only `s-16-10-correct`. Waiting on: the editor's "done, design director's now" in `phase4_ch16_build.py`, `phase4_ch22_build.py` and `phase4_ch23_build.py`, with W8's key and version B's label and switch name (R2); the engineer's A21 rebuild (keys and legend) and the kit's `lines` (L3); the main session's word on R1. Then the strict build and the four-width probe (item 7). Handing back to the main session now.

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
- d. The lines print from the plate, so a line shows exactly when its frame has dropped the note. A view with `legend_lines` in `PAGES` whose plate carries no `lines` yet prints no line (its frame still draws the note) and the generator reports "the kit has not drawn {aid} {view} with its legend lines yet"; a plate whose `lines` differ from `PAGES` is reported too, and the guide build's stale-plate check names it. Neither raises `Waiting`, which would stage whole rules out of chapter 23 while the kit catches up. (Changed 19:09 UTC from a `Waiting`.)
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
- D4-xxx | On Rule 16.10's correct plate every cell drawn in type takes the `.vfs` growth, not the step's alone | At a 1024 px window the title and host cells' words run 6 and 10 px past their 91 px boxes and are cut today (probe); the plate is the one DR-380 redraws, and item 7 asks nothing past its box; at 1440, 390 and 360 px they fit, so nothing moves there
- D4-xxx | The views' alts stay as written, though four name the note's words (A26 `1440-screen`, A39 `channel-1440`, A41 `company-1440` and `personal-1440`) | The kit's view alt is also the exported file's alt in the manifest, and that file still draws the note; the line sits right under the frame, so a screen reader meets the words twice at most and nothing false

## Done

- Item 1, the legend lines' contract: written above, 19:05 UTC.
- Item 5, chapter 20's file names (DR-384): `work/build/scripts/phase-4/phase4_ch20_build.py`, `FILES` gains `.tb td.fn{font-variant-ligatures:no-contextual}` and the file cell in `s20_files()` gains `class="fn"`. Run under the lock: `chapter 20: 11 rules, 24 specimens`; `git diff --stat` on `work/build/guide/` moved `specimens/s-20-files.html` alone (6,835 to 7,308 bytes: the rule and 30 `class="sx-fn"` attributes); `chapters/20-web.json` and `manifest-web.json` kept their bytes. Chapter 20's page bytes are read at the strict build.

## Requests

- R1 | Main session | DR-378's scope: A32 `profile-1440` (75 percent, `s-23-8-correct` and `s-23-opener`), A33 `linkedin-feed` (70 percent, `s-23-22-correct`) and A37 `linkedin-card` (70 percent, `s-23-24-correct`) draw 7 notes inside frames shown below true size, at about 9 to 10 px, in plates the brief's list leaves out. Include them (the editor writes 7 lines; nothing else changes) or leave them as they are and register them?
- R2 | Editor, `phase4_ch23_build.py` (her turn) | Rule 23.13's plate with version B (my item 2) needs three word fields: W8's line, which I will read from `R['23.13']['upright_line']` unless she names another key; `VIEW_WORDS['1080-s04-short']`, the label over the upright frame (today's version A label is "At 0:08 with the whole source line, 1,080 by 1,920 px"); and `SWITCH_NAMES['A38 1080-s04-short']`, since the plate holds two switches (the landscape chart frame and the upright one; today's is "the chart frame, 1,080 by 1,920"). The plate's `notes` string, "version B of the upright frame waits for board 2 (DR-350)", is mine to change in the layout turn. Also, for the editor's reading: `R['23.13']['correct_caption']` says both frames carry "its whole source line on screen", which version B's upright frame no longer does; DR-392's "the alts and captions of every frame these answers redraw follow their drawings" reaches it and `correct_alt`.

## Not fixed

| Code | Source | Where | What is wrong | Suggested fix | Why not made | Status |
|---|---|---|---|---|---|---|
| DD14d-1 | My baseline probe of the page of record (`/tmp/claude-0/s/047358340150/scratchpad/c14d/main/guide.html`), 19:14 UTC | `s-16-10-failure`, `phase4_ch16_build.py` (`VF`, `frame()`) | At a 1024 px window the storyboard's cells are 163 by 91 px and the two host cells' words run 101 px tall, so 10 px of each is cut (`.vf` hides its overflow). The correct plate had the same cut in its title, host and step cells, which my item 3 change fixes | Pass `grow=True` to the failure plate's `frame()` calls too, so its cells take the `.vfs` class (one line) | Rule 16.10's failure plate is no answer's (brief section 2); a change there moves an approved plate no answer names | For the main session: one line, if it rules the fix in |

## Tested

- The views with notes and their scales: read by script from the kit's plates (`work/build/app-kit/plates/*.json`, `data-kit-label="estimate"`) and the specimens' row labels (`work/build/guide/specimens/s-2[23]-*.html`).
- The layout patch for the legend lines (`/tmp/claude-0/s/047358340150/scratchpad/c14d/design-director/patch_legend_lines.py`), built in memory against the generators as they stood at 19:10 UTC, with and without it (`inmem_compare.py`, nothing written): chapter 22, 25 specimens, 0 differ, the chapter JSON identical; chapter 23, 51 specimens, 0 differ, the chapter JSON identical. Its report names exactly L1's eight views and R1's three. A simulated A23 plate carrying one line prints `<ul class="sx-lgm">` with the line right under `header-1440`'s placeholder, and its style block survives the pruning only there.
- A baseline four-width probe (`probe.cjs` in my scratch, one browser, closed after) of the page of record's eleven plates I will change: our own words (outside the kit's frames) at 13 px or more in all eleven at 1440, 1024, 390 and 360 px; no sideways scroll; the kit's frames hold words under 13 px by design, shown below true size, which the alts carry. A cell probe (`vfprobe.cjs`) of Rule 16.10's two plates: at 1024 px the cells' words run 6 to 10 px past their 91 px boxes and are cut (DD14d-1); at 1440, 390 and 360 px they fit.
- The exports of the eight views: A26 `1440-screen`, A28 `1440`, A39 `channel-1440`, A41 `company-1440` and `personal-1440` have PNG exports in the manifest, whose alts name the notes; A23 `header-1440`, A26 `390-opener` and A39 `banner-devices` have none.

## Not tested

- Nothing built or drawn yet.
