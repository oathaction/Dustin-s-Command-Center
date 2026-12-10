# Apply 2: Engineer A's notes (the atlas and the report reader)

Oath & Action Brand Guide, Edition 06. December 10, 2026. Written by EA, Engineer A, for the main session. Paths that start with `work/` are relative to the project folder. `S` is this chat's scratch, `/tmp/claude-0/s/869966954917/scratchpad`; mine is `S/a2/EA/`.

## Status

- 15:50 UTC: started. Read the brief, `CLAUDE.md`, the role file and my findings (B10, B16, B12, FE6-21, FE10-16, FE10-05, FE10-20, FE10-13, FE5-11, FE5-20, FE6-20, FE12-04, FE10-19, FE12-17, A1-EC-6).
- **The locator under 48em today (DR-478), confirmed at 15:55 UTC.** It shows at every width, 88 by 41 px at the right end of the breadcrumb row. Two readings agree. The renderer (`atlas-page.mjs`, the style's lines 788 to 792 at f2c641cf) writes `.ws.wa .wa-loc{display:none}` and shows it from 48em with `display:block`, and the breadcrumb's link rule four lines above, `.ws.wa .wa-crumbs a:not(.oa-chip){display:inline-flex}`, outranks both (four classes and a tag against three classes), so neither ever applies. The export `20261122_Atlas-Reform-R-23-Page.html` holds the same three rules, and its capture at 390 px, `20261122_Atlas-Reform-R-23-Page-390-Light.png`, draws the locator beside the breadcrumb with Wealth and Your household filled (my crop: `S/a2/EA/loc-390-today.png`). So DR-478 changes no drawing under 48em: the two dead rules leave the renderer, and Rule 21.1's Locator row and caption take the editor's words.
- 16:00 UTC: first edits saved, each file parsing: FE6-21, FE10-16, FE10-20 (the chip), FE10-13 (the chip and the two grade links), and the loop stepper's step 1 (B12, FE13-16 c). Not yet built.
- 16:05 UTC: first real run of chapter 21's order. A12 stopped at the kit's pruning step (see Requests, EW); the atlas test failed T15 on the footer's fifth group, which the test now reads as B02 draws it (the lists inside the footer's navigation). The main session committed that state.
- 16:10 UTC: read the accessibility lead's R9 and R12 to R18 and the main session's confirmations, and changed what I had built to them: R16 (Escape on Views or in the list, a press outside, only where the button shows), R17 (the tables' names), R18 (the 44 px target only on a chip that stands alone; the guard I had added is gone).
- 16:22 UTC: B10 is built in the renderer to R13, R14 and R15 and the design director's Spec 4, with the editor's set 1 and answers 1 and 6 typed (A1 to A3, A5 to A9, A12 to A14, A18, A22, A23; A10 and A11 are withdrawn by R13). B16's three questions are typed. A scratch build (`S/a2/EA/x`, `S/a2/EA/p`; nothing in the project's exports or plates) drew nine of the ten applications with no fault; A12 still stops at the pruning step. Measured on the scratch page with a question pressed (`S/a2/EA/tools/press.cjs`): at 1440 px the answer's rule stands at y 847 under a question at y 601, as Spec 4.4 gives; at 1024 px the five groups keep one row; at 390 px the answer opens 154 px under the question's top, where today's opens 1,415 px under; the head stands 44 px at 1440 px and 92 px at 390 px; focus stays on the question and the page does not scroll; the link moves focus to the drawing's group. The dense grid holds, so R14's item 11 fallback is not taken.

- 16:36 UTC: the real run order ran with nine applications drawn. The main session committed during it.
- 16:45 UTC: read the editor's set 2 and typed it: A24 to A36 and A38 (A30 replaces A15's meanings; A21 is A38), and A4 at 16:57 UTC. A37 is not made: see Requests and Not made.
- **16:52 UTC: chapter 21's run order passed with all ten applications.** EW's line in the kit's pruning step landed, so A12 builds. The kit printed 0 faults; the atlas test 1,408 PASS, 0 FAIL; its self-test PASS on 40 plants, three of them new. `stage_c_ch18_anatomy_build.py` ran for the two code sets, and `stage_c_ch26_build.py` for A1-EC-6 (33 files, 1 written).
- `stage_c_ch18_build.py`: taken from EW at 16:01 UTC and not edited yet. Its `--check` reads current. Rule 18.24's rows wait on the editor (Requests), and Rule 18.21's are B38's.
- **Built and proved in this turn:** FE6-21, FE10-16, FE10-05's atlas part, FE10-20 (the chip), FE10-13 (in R18's form), B12's step 1 with the shared start line checked, B10 (FE3-03, FE3-11, FE6-03, FE6-09, FE6-17, FE10-18, FE12-03, by R13 to R15 and Spec 4), DR-478, B16, FE5-11, FE5-20 part 1, FE6-20 with FE12-04, FE10-19, “The atlas’s words” on A16, FE12-17's alt for A11, A1-EC-6.
- **ready for B38.** Files B38 will touch: `work/build/guide/code/c-24-report-reader.html`, `.css`, `.js` and `.keys.json`; `work/build/guide/code/c-18-report-reader.html`, `.css`, `.js` and `.keys.json`; `work/build/scripts/phase-4/phase4_ch24_build.py` (the reader alone); `work/build/scripts/phase-4/phase4_ch24_words.py` (the reader's words A39, A40 and A42 alone, by the main session's word); `work/build/scripts/phase-2/stage_c_ch18_build.py` (Rule 18.21's rows and its keys paths, once the editor writes A41). Generators it will run and not edit: `stage_c_ch18_anatomy_build.py`. Outputs: `work/build/guide/chapters/24-reports.json` and chapter 24's opener plate, `chapters/18-components.json`, `s-18-21-anatomy.html`, `manifest-anatomy.json`, and the A44 plate if its record of `24-reports.json` moves.

- **B38: done, 17:10 UTC.** Built in the reader's own code and words, by R19 to R23 and Spec 10 except Spec 10.1 (see Requests). Files that moved: `work/build/guide/code/c-24-report-reader.html`, `.css` and `.js`; `work/build/guide/code/c-18-report-reader.html`, `.css`, `.js` and `.keys.json`; `work/build/scripts/phase-4/phase4_ch24_build.py` (`reader_words()` and one line of `s_opener()`); `work/build/scripts/phase-4/phase4_ch24_words.py` (seven new keys in `READER`, two lines in `reader_lists()`, the code plate's caption, A42); `work/build/scripts/phase-2/stage_c_ch18_build.py` (two steps in the reader's keyboard path; no rule row); and the outputs `work/build/guide/chapters/24-reports.json`, `work/build/guide/specimens/s-24-opener.html` and `work/build/app-kit/plates/a44.json` (seven lines: its write time and its record of the words and of `24-reports.json`). `c-24-report-reader` has no keys file. Run and unchanged: `18-components.json`, every anatomy plate, `manifest-anatomy.json`, `manifest-reports.json`, A03's plate. Git lists the three `c-24` files and the two chapter 24 scripts as unchanged against the last commit while they hold my edits; I take that to be how the main session holds them.
- **What B38 is, as built.** The kit writes the opener's reader markup (`report-page.mjs`, which this chat does not change), so the reader's script builds each new part at the start, from words the chapter's generator sets on the element around the reader: “Go to page” (a native select after Next page, one option a page), the step's button (“Go to the step you can take, page 16”), the thumbnails' toolbar “All pages” from 48em (one Tab stop; Left, Right, Home, End; Enter turns), the sentence on full size that the Full size choice points to, and the phone's line. Full size shows one whole page at 816 px where the view is that wide, with the controls at the window's foot and each turn bringing the page's top into view; where the view is narrower the size choice is absent. Under 48em the page's words are open at the start and the two buttons show “Previous” and “Next” with their full names kept. Chapter 18's four-page reader gains the select alone.

- **B38: complete, 17:26 UTC.** Two things closed it. (1) Spec 10.1, in `work/build/guide/shell/guide-shell.css` alone (11 lines after the opener rules, keyed on `#fig-s-24-opener`; `guide_build.py` not touched): the frame's and the stage's side padding go for chapter 24's opener, the stage's keyline keeps its top and bottom edges, and the frame does not clip there, so the reader's controls can hold to the window's foot. The two rules the kit copies stand byte for byte. (2) Rule 18.21's rows in `stage_c_ch18_build.py`: the editor's A51, A52, A54, A55, A56 and A58 are typed. A53 and A57 are left, since chapter 18's four-page reader keeps its own Full size and its buttons' two words (register row A2-EA-5); today's sentence on Full size stands. Files that moved in this turn: `work/build/guide/shell/guide-shell.css`, `work/build/scripts/phase-2/stage_c_ch18_build.py`, `work/build/guide/chapters/18-components.json`. With the earlier B38 turn the whole of B38 is those three and: `c-24-report-reader.html`, `.css`, `.js`; `c-18-report-reader.html`, `.css`, `.js`, `.keys.json`; `phase4_ch24_build.py`; `phase4_ch24_words.py`; `chapters/24-reports.json`; `specimens/s-24-opener.html`; `plates/a44.json`.
- On a strict page build to scratch (`S/a2/EA/guide.html`, 15,558,285 bytes, 17:22 UTC): at 1440 px the reader's view is 867 px wide from x 287, the size choice is offered, and Full size shows one page at 816 px with no sideways scroll; after Next page the page's top stands at y 124, under the guide's masthead, and the button with focus is in the window. At 1024 px the view is 702 px and the size choice is absent. At 390 px the view is 350 px from x 20, the words are open and no toolbar is built. Of the page's 26 chapter openers, only chapter 24's moved, at all three widths.

- 17:33 UTC, the last short turn: the editor's set 3 is typed. A2 as revised (Rule 21.1's Locator row), A4 and A17 as corrected, A43 (the How to read extra's two captions and its alt), A44 to A46 (six frame alts), A47 (Rule 21.3's caption), A48 (Rule 18.24's sentence on the target, its anatomy line, its Target row, and `oa.size.target.touch` in its tokens) and A49 (the comment in `c-18-id-chip.css`). A50 asks for no change, and A37 is withdrawn, so the read-aloud line stays as it was. Chapter 18's two generators ran, then chapter 21's run order: 0 kit faults, the atlas test 1,408 PASS and 0 FAIL, its self-test PASS. Against the last commit only the six atlas HTML exports moved, in their style text (my comment and the website's own style, which is EW's); no capture moved. Against f2c641cf the compare still reads 1 same, 25 moved. Files that moved in this turn: `phase4_ch21_build.py`, `stage_c_ch18_build.py`, `c-18-id-chip.css`, `chapters/21-atlas.json`, `specimens/manifest-atlas.json`, `chapters/18-components.json`, the ten atlas plates with `atlas-test.json`, the exports manifest and the six atlas HTML exports.
- **EA: all done, 17:35 UTC.**

- **B38, the design director's three fixes from the look: done, 18:14 UTC.** Files that moved: `work/build/guide/shell/guide-shell.css`, `work/build/guide/code/c-24-report-reader.css`, `work/build/guide/code/c-18-report-reader.css`. Chapter 24's run order ran (A44 alone exit 0, A03, the generator before and after) and A44's 22 exports print “same”; no chapter 24 output moved.
  - F2: the rule down each side was the stage's own keyline. Its two shadows were the stage's size, and the column starts on a fraction of a pixel, so each shadow showed as a faint line at the stage's sides (181, 180, 178 at x 287 and 172, 172, 172 at x 1153). The shadows are now one hairline narrower at each side and moved two hairlines up and down. On the rebuilt page the column at x 1153 is Newsprint and the column at x 287 reads 215, 213, 206, five levels from Newsprint, which I could not see in the picture.
  - F3: the label takes `white-space:nowrap;flex:none` and, under 48em, the select's holder `flex:1 1 0;min-width:0`. At 360 px the label is 79 by 21 px on one line and the select 241 px; at 390 px the select is 263 px.
  - F4: chapter 18's select takes `width:auto;min-width:240px;max-width:100%`. At 1440 and 390 px it is 309 px wide and holds its longest name, “1 Where the money comes from”, whole. **At 360 px it does not:** the reader there is 296 px wide, the select fills it, and the longest name still wants 13 px more than the 242 px the select has for words.

- **The accessibility lead's five Shoulds for EA: done, 19:24 UTC.**
  - S1 (ordinary work; `c-18-id-chip.css` alone): the chip's target is set from its outer edge, `inset` −11 px and −1 px by the tokens, so it stands 44 px tall. Outputs that moved with it: `s-18-24-anatomy.html` (same size), the atlas plates' shared style `plates/atlas-page.css`, the ten atlas plates' records and `atlas-test.json`, and the six atlas HTML exports in their style text. No capture moved. Chapter 21's run order: 0 faults, the atlas test 1,408 PASS and 0 FAIL, self-test PASS.
  - S2, S3, S4 and S8 (B38's; `c-24-report-reader.js`, `c-24-report-reader.css`, `c-18-report-reader.css`, and `plates/a44.json` in its record alone): after a size choice the radio that has focus is scrolled back into the window; from 48em chapter 24's select takes its words' width; in both readers a name too long for its select ends on an ellipsis; a size group that hides while it holds focus hands focus to Go to page. Chapter 24's run order ran and A44's 22 exports print “same”.
  - Measured on a strict page build to scratch at 1440, 390 and 360 px (`S/a2/EA/tools/b38_should.cjs`): the chip's target reaches 2 px further than before by the same probe (45 rows where it read 43), with its overlay at −11 px and −1 px; chapter 24's select is 252 px at 1440 px with 198 px for words, which is what “18 Sources and methods” needs, 263 px at 390 px (209 px for words), and 241 px at 360 px (187 px, so that one name ends on an ellipsis there); chapter 18's select holds its longest name at 1440 and 390 px and ends it on an ellipsis at 360 px, seen in a picture as “1 Where the money comes f…”; at Full size, Fit width chosen by keyboard left the checked radio 124 px from the window's top with focus on it; with Full size on and focus on a radio, a window narrowed to 760 px moved focus to Go to page, hid the group and returned the view to Fit width. No sideways scroll at any of the three widths.

## Contracts

**W-EA1, for EW: the kit's pruning step, to take about 23,000 characters out of two crop frames. A patch for `work/build/app-kit/oa-app.mjs`; I did not edit the file.**

What is wrong. A crop the kit cannot draw alone keeps the page clipped to the crop, and `PRUNE` takes out only what starts below it. The frames `1440-light-pair` of A11 and A17 crop the drawing to Wealth and Voice, and since B10 the questions, the pressed answer, the masthead and the title band all stand above the crop, where the frame never shows them.

The change, in two parts.

1. A second in-page function, after `PRUNE`:

```js
// Apply 2 (Engineer A's contract W-EA1): a crop the kit cannot draw alone keeps the page clipped to it, so what ends
// above the crop's top is never seen. Each such block gives way to an empty box of its own height. Runs in the page;
// returns the root's markup. The caller captures the crop again and keeps the result only if no pixel moved.
function PRUNE_ABOVE(top) {
  const root = document.querySelector('.ws');
  const out = [];
  const walk = (el) => {
    for (const c of [...el.children]) {
      if (c instanceof SVGElement || /^(STYLE|SCRIPT)$/.test(c.tagName)) continue;
      const r = c.getBoundingClientRect();
      if (!r.height) continue;
      if (r.bottom + scrollY <= top && getComputedStyle(c).position === 'static' && !c.querySelector('[data-oa-part]')) out.push(c);
      else if (r.top + scrollY < top) walk(c);
    }
  };
  walk(root);
  let emptied = 0;
  for (const c of out) {
    if (!c.firstChild) continue;
    const h = c.getBoundingClientRect().height;
    c.textContent = '';
    c.style.boxSizing = 'border-box';
    c.style.height = `${h}px`;
    emptied += 1;
  }
  return { emptied, html: root.outerHTML };
}
```

2. In the crop's fallback, the block that opens `if (!done) {` (line 950 as the file stood at 17:30 UTC), after its last line, `await p.evaluate(PRUNE, { limit: y0 + h, careful: true });`:

```js
              const above = await p.evaluate(PRUNE_ABOVE, y0);
              const shot = above.emptied ? await p.screenshot({ clip: { x: 0, y: y0, width: wv.w, height: h } }) : null;
              if (shot && Buffer.compare(shot, after) === 0) {
                facts.subtree[key].above = { emptied: above.emptied, bytes_before: Buffer.byteLength(pruned.html), bytes_after: Buffer.byteLength(above.html) };
                pruned.html = above.html;
              } else if (above.emptied) {
                await p.goto('file://' + mp, { waitUntil: 'load' });
                await p.evaluate(() => document.fonts.ready);
                await p.evaluate(PRUNE, { limit: y0 + h, careful: true });
              }
```

`after` is the capture of the crop's rows that the step already holds, and `pruned` the first prune's result. If any pixel of the crop moves, the page goes back to what it was and the frame keeps today's markup. The step that follows (`symbolize`, then “captured again, it must match”) checks the frame a second time.

The test that proves it, as I ran it at 17:33 UTC (`S/a2/EA/tools/prune_above_probe.cjs`, which holds the function word for word). It draws the page each plate's frame holds, with the head of the kit's own frame page, captures the crop, runs the function and captures the crop again:

| Frame | Crop | Blocks emptied | Markup before | After | Same pixels |
|---|---|---|---|---|---|
| A11 `1440-light-pair` | 499 by 251 px at x 88, y 1686 | 14 | 16,460 characters | 5,204 | Yes |
| A17 `1440-light-pair` | 499 by 900 px at x 88, y 1796 | 15 | 21,608 characters | 9,482 | Yes |

Not tested: the patch inside `oa-app.mjs`, since I did not edit it. After you apply it, chapter 21's run order should print 0 faults with the atlas test passing, `facts.subtree['1440-light-pair'].above` should read 14 and 15 blocks, `plates/a11.json` and `plates/a17.json` should each shrink by about 11,000 to 12,000 bytes, and every atlas export should be byte for byte what it was, since the step changes frames alone. A crop of any other application that falls back to the clipped page takes the same step and the same pixel proof.

## Requests

- **EW, `oa-app.mjs`, the frame pruning step: answered.** Asked at 16:10 UTC, when A12's frame `1440-light-screen` stopped the kit once the masthead's bar stood on one row. EW added the line by 16:47 UTC, and A12 builds.
- **EW or the main session, `oa-app.mjs`: bytes to win back, about 17,000.** The frames `1440-light-pair` of A11 and A17 crop the drawing to Wealth and Voice. The kit cannot draw that part alone, since the arrows are one drawing for the whole system, so it keeps the page clipped to the crop and takes out only what starts below it. The questions now stand above the drawing, so each of the two frames carries the questions' markup, which no reader sees: A11's frame went from 9,453 to about 18,000 bytes and A17's from 14,802 to about 23,700. A step that also takes out what ends above a crop, and holds its height, would win it back. I changed nothing in the kit's command. Until then the plates carry it, and the Measures rows include it.
- **ED, words that no longer fit what is built. I typed each as written and rewrote none.**
  1. A2, Rule 21.1's Locator row: “at the breadcrumb row’s right end at every width”. Under 48em the design director's Spec 4.9 sets the locator on a row of its own under the breadcrumb's list, at the left, with its sentence at its right. “Beside it” holds; “the breadcrumb row’s right end at every width” does not.
  2. A17, the frame alt of A16's marks: “The atlas’s eight words”. With A36's row the group holds nine. The extra's alt in `EXTRA_HOW` (line 1219 at f2c641cf) still says “in five groups”; the page has six.
  3. A4, Rule 21.1's `correct_alt`, last sentence: typed at 16:57 UTC, since the 390 px crop shows the locator on its own row with its sentence. Say if you want “and the same small map” to name the sentence too.
  4. Frame alts B10 changed and you have not rewritten (`PAGES['A11']['frame_alts']`): `A11 1440-light-screen` and `A11 390-dark-screen` still describe the drawing on the first screen; the three `questions` frames and `A20 1440-light-answer` now show the answer's head and “Who can change this”. Rule 21.2's “At 390 px” row and Rule 21.3's `correct_caption` stand as they were; say if either should change.
  5. Rule 18.24 (`stage_c_ch18_build.py`, mine now): its rule, its anatomy line and its Target row say a linked chip's target is “at least 24 px tall”. The code set now gives 44 px where the chip stands alone and keeps 24 px inside a sentence (R18). Write the rows if they should say so.
  6. A code comment that prints in the guide's code block, for your read: `c-18-id-chip.css`, “The link's target is 44 px tall: 10 px above and below the 24 px chip take a press, and nothing on the page moves. Keep the target off a chip inside a sentence, where lines stand closer than 44 px and it would cover the chip on the next line: there, set content to none”.
  7. A36: the generator's own word check (chapter 02's list) stops on the atlas's term for the ninth row and on the essay's title, since both hold a word the list bans. I typed neither. The kit reads the term, its entry and the essay's title from the model and prints your sentence word for word. The page reads as you wrote it.
- **ED and the main session, A37 (FE5-20, part 2, each name before its chip in the read-aloud line): not made.** The creative director's verdict on FE5-20 reads “Accept the glosses; move it by name if Rule 13.9's chip order changes”. Rule 13.9 says “The first time a page names a record, its name follows the chip”, its row “First use” says “The record’s name after the chip”, and Rule 21.6's row “First mention” says the same. Part 2 reverses that order in one line, and no answer of Dustin's names it. Register row A2-EA-1.
- **AL, to check in your later turn.** R17: the Register's index stands in a section headed by the page's `h1` and takes `aria-labelledby="site-h1"`; the connections table takes its sheet's `h2` and its own `h3`, `aria-labelledby="site-s2 site-conns"`. No section holds two tables. R16, item 4: the Views button shows under 64em, where the ruling says 48em; the handler tests that the button is drawn. R18: the target is off by default on an atlas page and on for a chip that is the direct child of a breadcrumb item, a table's row head, an evidence row, a route's name, a heading or the loop's weakest step; I kept it on a connection's row head under 48em, since the chip under it draws over the target (0 presses taken on any page). R9: one rule sets three tokens to the system's colors, on the page and inside each Charcoal panel. R27: `s-26-5-correct` is readable; its code wraps, so it takes no `tabindex`.
- **DV, to sign.** The key's three sentences (A14) under the home drawing, with each line sample held at 40 px.
- **The main session.** (1) The anatomy generator rewrote `s-18-06-anatomy.html` from EW's masthead code set as it stood at 16:25 UTC, and `s-18-14-anatomy.html`, which was stale at f2c641cf: it printed the download as 95 KB where its code set has said 105 KB since Apply 1 (D5-95). Neither is my change. (2) My rows stand 23,210 bytes over the start, against about 12,000 in the findings' estimates; 17,000 of it is the two pair frames above. (3) A41: see “For the editor, Rule 18.21” below.

- **Answered at 17:26 UTC: Spec 10.1 is made (see Status), so item (1) below and register row A2-EA-4 are closed.** The page build's own notes say the page weighs 15.56 MB, past its 15.5 MB line, and projects 16.02 MB with the chapters still to come; that is the main session's to weigh (DR-483).
- **The main session, B38, to decide.** (1) **Spec 10.1 is not made, and it matters.** The 72 px inset at each side of the opener's reader is the shell's stage and card (`guide-shell.css`, `guide_build.py`), outside this turn's files. With it the view is 723 px wide at 1440 px, under the 816 px that Full size needs, so on the guide page the size choice is absent at every width until the inset goes. I measured both columns on a scratch page: at 867 px Full size is offered and shows one page with 26 px at each side; at 723 px the group is hidden. Register row A2-EA-4. (2) **Bytes: +16,161 in the files, against about 4,800 in the finding.** The page holds the code set live and as code to copy, so its own growth will be larger; I ran no page build. The script grew 8,538 bytes because it builds the parts the kit's markup lacks. The pointer-only form of the thumbnails would save about 700 bytes, so I kept the toolbar. Writing the select, the step and the two lines into the kit's reader markup in a later chat would take about 3,000 bytes back out of the script. (3) **`closing_checks.cjs`, EW's, item 7** presses the size radios on the guide page; they are now absent under 816 px of view and under 48em, so that step needs to follow B38. I did not run it. (4) The guide check walks `c-18-report-reader.keys.json`; its path now passes through the select (Tab from Next page, then ArrowUp), proved on a scratch page and not on the guide page.
- **ED, A41: the facts for Rule 18.21's rows, as built.** Chapter 18's reader gains one part, the select. Its label is “Go to page”. It holds one option a page, the page's number and title, as in “3 Repairs that wait”. In the Tab order it follows Next page and comes before the size choice. A choice turns the page at once, the status line says the page, and focus stays on the select. After any turn the select names the page in view. It is 44 px tall, a native select drawn as the text field is, with a chevron at its right end. Rows this touches: the rule's first paragraph (the parts of the control), the code caption, and the rows for the pattern, the keyboard, the name, what a screen reader hears and the target. Nothing else in chapter 18's reader changed: Full size still scrolls as Rule 18.11 sets, the two buttons keep their words at every width, and it has no strip and so no toolbar. Chapter 24's reader differs in those three, and its words are A39 and A40.

- **ED and the main session, from the last turn.** (1) A48's Target row asks for two tokens; the content contract holds one token a row (`specs()` and the build's `spec-tok`), so the row carries `oa.size.target.touch` and the rule's `tokens` list both sizes. (2) Rule 18.24's anatomy plate still prints its key line “As a link, at least 24 px tall”, which lives in `stage_c_ch18_anatomy_build.py`, a file with no writer in this chat; it stays true of a chip in a sentence. (3) A37 is withdrawn by the editor, and register row A2-EA-1 stands for Dustin by name.

## For the editor, Rule 18.21 (A41)

Written at 16:56 UTC from Rule 18.21's rows as they stand (`stage_c_ch18_build.py`, lines 1280 to 1324), R19 to R23 and Spec 10. I have read the rulings and the spec and have not yet opened either reader's code, so the second and third items are what I expect and I confirm them in the first minutes of the B38 turn.

Rule 18.21's control is the four-page reader of chapter 18 (`c-18-report-reader`), which shows one page at a time and draws no strip of thumbnails. Chapter 24's reader is the twenty-page one with the strip.

1. **The select, certain.** The control gains “Go to page”, a native select after Next page and before the size choice (R19). Rows that change: the rule's first paragraph, which lists the control's parts; the anatomy line; the code caption; and the rows for the pattern (a native select joins the two buttons and the radio group), the keyboard (Tab: the page while it scrolls, Previous page, Next page, Go to page, then the size choice; a choice turns the page and focus stays on the select), the name (“Go to page”, each option the page's number and name), what a screen reader hears (after a choice, the status line), and the target (the select 44 px tall). The keys file gains a path for the select.
2. **Full size, expected.** By R22 the size choice is offered only where the view is 816 px wide or more, the group is absent elsewhere, and the Full size radio is described by the sentence “At full size the reader shows one page at a time.” If the four-page reader takes this as chapter 24's does, the rule's second paragraph changes (“At Full size the page scrolls as Rule 18.11 sets”), with the rows for the states and for what a screen reader hears. If chapter 18's column never reaches 816 px, the live plate would lose its size choice, and I will say so before changing it.
3. **The toolbar, none.** The thumbnails' toolbar, “All pages”, is chapter 24's alone, so Rule 18.21 takes no row for it unless you want the rule to name it as the form for a reader with a strip. The pattern row today says the two buttons sit “in a named group with no toolbar role”, which stays true of the buttons.
4. **“Previous” and “Next” in sight under 48em** (R23): if the four-page reader's buttons take the same form, the name row keeps “Previous page” and “Next page” and gains the words in sight.

## Routine calls

- D5-xxx | FE10-13 is built in the accessibility lead's R18 form, as an opt-in: the target is off for every linked chip on an atlas page and on where a chip stands alone | R18's own selector turns it off in paragraphs; the atlas also sets chips in tag lines, stepper lines, table cells and stored text, so naming the few places a chip stands alone is the form that cannot miss one
- D5-xxx | The connections table is named by its sheet's `h2` and its own `h3` together | R17 asks for the section's `h2`; the sheet's section holds more than the table, and the `h3` is the heading written for it
- D5-xxx | A frame's questions carry no `data-say` | A frame runs no script, and the attribute cost 20,908 bytes in A11's plate and 1,944 in A17's
- D5-xxx | The atlas test's T15 reads the footer's lists inside the footer's navigation | B02 adds a fifth group, Theme, outside the navigation; the check is about the site's lists (3.2.6)
- D5-xxx | The atlas test gained three checks with a plant each: an answer's head and its “Who can change this” line against the model (T12), and a quoted glossary entry against the model (T16) | Rule 21.16: a page prints nothing of the atlas's that the test does not read against the model
- D5-xxx | The Connect guide for an everyday answer is named in chapter 21's words (`guides`), and its title and address come from chapter 20's words; the kit stops if the guide's source line does not cite the answer | One place for the guide's words, and no link to a guide that is about another answer
- D5-xxx | FE5-11's key: each line sample keeps its 40 px beside a sentence that wraps (`flex:none`) | The sentences are longer than the phrases they replace, and the first sample was squeezed to 16 px at 390 px
- D5-xxx | The words “sixteen” and “five” in the opener's alt and caption are typed as the editor wrote them, and the generator stops if the model no longer holds 16 questions under 5 hubs | The editor asked that the counts be the model's; the generator's number words stop at ten
- D5-xxx | The ninth word row on How to read takes its term, its entry and its source's title from the model, named in spec a16 (`glossary_entry`) | DR-37, and the generator's word check stops on the term if it is typed
- D5-xxx | `stage_c_ch18_anatomy_build.py` and `stage_c_ch26_build.py` were run; the first is edited by no one in this chat | The anatomy plates of Rules 18.22 and 18.24 are drawn from the code sets I changed

- D5-xxx | B38's new parts in the opener are built by the reader's script from words on the element around the reader (`data-oa-spreads-words`) | The opener's reader markup is written by `report-page.mjs`, which this chat does not change, and the editor's words must still come from the words module
- D5-xxx | Chapter 18's reader takes the select and keeps its own Full size and button words | Its column is under 816 px, so R22's rule would take the size choice out of Rule 18.21's live plate, and its Full size is the rule's example of Rule 18.11's scroll
- D5-xxx | The select's chevron is drawn by the field's wrapper in `currentColor`, not as a background picture | A background picture cannot take the text's ink in both themes and in a contrast theme
- D5-xxx | The reader's keyboard path in `stage_c_ch18_build.py` gained two steps in this turn, before the editor's rows | Without them the guide check's walk fails, since Tab from Next page now reaches the select

## Measures

- B10, B16, DR-478, FE5-11, FE10-16, FE10-13, FE10-20, FE10-05 (atlas), FE12-17 (A11): chapter 21's words and plates' text, nine of ten applications built: +73 bytes in 3 changed file(s) of 37 named (EA)
- the same changes in the kit's atlas plates, which the page places (A11, A13 to A20): +44,456 bytes in 10 changed file(s) of 11 named (EA). 6,200 of it was the atlas test's record of a missing reform page, which went when A12 built
- B12 (FE13-16 c) the stepper's step 1; FE10-20 and FE10-13 the ID chip: the code sets and their anatomy plates: +495 bytes in 5 changed file(s) of 9 named (EA)
- bytes saved: a frame carries no spoken line on its questions: -22,852 bytes in 2 changed file(s) of 48 named (EA)
- A12 built; the editor's set 2 (Rules 21.2 and 21.3, the opener's words, The atlas's words, the reform page's gloss); A1-EC-6: +904 bytes (EA). A12's plate +2,673, A16's +2,140, chapter 21's file +939, the other eight plates -636 each
- the anatomy generator's two other plates (EW's masthead; a stale download line): +111 bytes in 2 changed file(s) of 3 named (EA)
- the editor's A4, Rule 21.1's alt names the locator on the phone: +23 bytes in 1 changed file(s) of 37 named (EA)
- EA's rows together: +23,210 bytes. The findings' estimates come to about 12,000. The two pair frames named under Requests account for about 17,000; `translate="no"` on each chip's code for about 9,000 across the plates; the first-screen frames fell by about 23,000, since they no longer hold the drawing.

- B38: +16,161 bytes in 9 changed file(s) of 41 named (EA). `c-24-report-reader.js` +8,538, `.css` +4,468, `.html` +136; `c-18-report-reader.css` +1,513, `.html` +446, `.js` +332, `.keys.json` +220; `s-24-opener.html` +473; `24-reports.json` +35. The finding estimated about 4,800.

- B38: Spec 10.1 in the shell's style, and Rule 18.21's rows: +2,064 bytes in 2 changed file(s) of 11 named (EA). `guide-shell.css` +1,120, `18-components.json` +944. B38 in all: +18,225 bytes in the files.

- the editor's set 3 (A2, A4, A17, A43 to A47, A48, A49): +1,367 bytes in 7 changed file(s) (EA). `21-atlas.json` +161, `manifest-atlas.json` +97, `18-components.json` +300, `c-18-id-chip.css` -15, A11's plate +558, A20's +268, A16's -2.
- EA in all, by the ledger's rows: the atlas and its words +24,577; B38 +18,225.

- B38, the design director's fixes F2, F3 and F4: +449 bytes in 3 changed file(s) of 12 named (EA). `guide-shell.css` +340, `c-24-report-reader.css` +52, `c-18-report-reader.css` +57.

- the accessibility lead's S1, the chip's target at 44 px: +158 bytes in 2 changed file(s) of 18 named (EA).
- B38, the accessibility lead's S2, S3, S4 and S8: +614 bytes in 3 changed file(s) of 10 named (EA).

## Moved exports

Compared with f2c641cf by `apply_export_compare.py --only Atlas-` at 16:53 UTC: 1 same, 25 moved, 0 new, 0 gone, of 26 files. The tool gives no pixel boxes where a picture's height changed, so the regions below are from my own row comparer (`S/a2/EA/tools/band_diff.py`, results in `S/a2/EA/bands.txt`), which matches the rows that are the same in both pictures, in order, and prints each band that is not.

| Export | Decision | Region |
|---|---|---|
| `Atlas-Loop-Index-Page-390-Light.png` | none | Same: 8,010 of 8,010 rows |
| The eleven captures at 1440 px (Home, Reform, Register, Loop: light and dark; Loop index, How to read: light) | B02 with DR-480 (EW's regions) | 60 rows gone under the masthead (old rows 64 to 124), and the footer's two bands redrawn with the fifth group |
| Reform, Register and Loop at 1440 px, light and dark | DR-478, FE10-18 | The breadcrumb's row, columns 1104 to 1276: the locator's sentence at the drawing's left |
| Reform, Register and Loop at 390 px, light and dark | DR-478, FE10-18 | Rows 129 to 220: the locator on a row of its own under the breadcrumb, with its sentence; everything below stands 50 px lower (8 px on the Register, whose breadcrumb held two rows) |
| Reform at 1440 and 390 px, light and dark | FE5-20 part 1, FE10-19 | The status panel: 121 rows added at 1440 px (new rows 627 to 748) and 113 at 390 px (new rows 1159 to 1272), the gloss under the atlas's sentence |
| Home at 1440 and 390 px, light and dark | B10, B16, FE5-11, FE6-20, FE12-04 | The whole of `main`: the title band's two sentences, the questions before the drawing, the drawing's band with the counts and the switch, the three questions in their boxes, the key |
| How to read at 1440 and 390 px | B12 (FE3-09), FE10-19, the editor's A16 | The intro's sentence, and one group added before “Signs and types” (1,281 rows at 390 px); below it each hairline may stand one row higher or lower, since the group's height is not a whole number of pixels |
| The six HTML exports | every decision above; FE10-16, FE10-20, FE6-21, FE10-13, FE10-05 | Words as the compare prints them: Home 446 lines left and 662 arrived; How to read 8 and 31; Reform 8 and 15; Loop 8 and 9; Register 8 and 9; Loop index 7 and 7. The Loop index page changes in markup and style alone (the tables' names, `translate="no"`, the script, the style), and its 390 px capture is the same |

Stray pixels, reported as found: in four captures a vector mark below a moved band differs from the start in a few edge pixels, with no change a reader can see. Loop at 390 px: 2 pixels in the loop drawing and 25 in a check mark, largest step 6 of 255 in a channel. Loop at 1440 px: six bands one or two rows tall in the drawing and one row in two other marks. Register at 390 px: 4 rows in a check mark. Reform: the red outline of one target and one chevron. Each mark's shape, place and color are as they were. I did not find the cause; the marks sit where the page moved up or down by a whole number of pixels.

B38, compared at 17:09 UTC with `--only Research-Brief`: 22 same, 0 moved, 0 new, 0 gone, of 22 files (A44's twenty page proofs and two PDFs). B38 moves no export.

## Not made

| Code | Source | Where | What is wrong | Suggested fix | Why not made | Status |
|---|---|---|---|---|---|---|
| A2-EA-1 | FE5-20, part 2; the editor's A37 | Chapter 21, the loop page's read-aloud line (`atlas-page.mjs`, `vchip`; `read_start` in `phase4_ch21_build.py`) | The line sets each chip before its name: “Start with Variable D2, “Presidential action without new legislation”, rising.” | Set the name first and the chip in parentheses, and give Rules 13.9 and 21.6 the exception | The creative director's verdict accepts the glosses and moves this part to Dustin by name if Rule 13.9's chip order changes. It does: Rule 13.9 and Rule 21.6 both set the name after the chip. No answer of Dustin's names it. The editor withdrew its row A37 at 17:11 UTC | Open, for Dustin by name on the board |
| A2-EA-2 | Seen while proving B10 | The frames `1440-light-pair` of A11 and A17 (`oa-app.mjs`, the crop's fallback) | Each carries about 8,500 bytes of the questions' markup that sits above the crop and is never seen | In the kit's command, take out what ends above a crop and hold its height | `oa-app.mjs` is EW's file | Open, for EW: the patch and its proof are contract W-EA1 |
| A2-EA-3 | FE10-13, the chart's `summary` | `work/build/chart-kit/kit.css` | The chart's disclosure row is 30 px tall | As the finding gives it | The brief gives it to chat 17 | Open, for chat 17 |

| A2-EA-4 | FE6-31, part one; FE8-21; the design director's Spec 10.1 | Chapter 24's opener: the stage and card around the reader (`guide-shell.css`, `guide_build.py`) | The reader stands 72 px in from each side of the column, so its view is 723 px at 1440 px and Full size, which needs 816 px, is never offered on the guide page | Take the stage's and the card's side padding and the card's side edges to 0 for this opener, as Spec 10.1 gives it | The shell is outside the files of this turn and of this chat | Made at 17:26 UTC in `guide-shell.css`, at the main session's word |
| A2-EA-5 | FE6-31 and FE6-32 in chapter 18's copy | `c-18-report-reader` | Rule 18.21's four-page reader keeps its Full size as a sideways scroll and its buttons' two words at every width | Decide whether the rule's own reader should follow chapter 24's | Its column is under 816 px, so R22's rule would remove the size choice from the rule's live plate | Open, for the editor and the accessibility lead |

## Tested

- The locator under 48em today: the renderer's rules and the export's, read; the 390 px capture of Reform R-23 at f2c641cf, looked at.
- Chapter 21's run order under the lock, four times in full (16:05, 16:36, 16:43 and 16:52 UTC) and once stopped by the generator's word check; the last with 0 faults, the atlas test at 1,408 PASS and 0 FAIL, and its self-test PASS. `node --check` on `atlas-page.mjs` after each save; each Python file parsed after each save.
- FE6-21, by keyboard at 390 px on the Loop page (scratch build) and the Reform page (real build) (`S/a2/EA/tools/ea_checks.cjs views`): Enter opens the list; Escape on Views closes it with focus on Views; Escape inside the list closes it and returns focus to Views; Tab past the last view closes it; Shift+Tab from Views closes it; focus set on a control in the page closes it; Escape with the list closed changes nothing and moves no focus.
- FE10-13 by R18's test and a wider one, on the six real pages at 1440 and 390 px (`ea_checks.cjs targets`): 25 points in every link, button, summary and field's drawn box, 15,425 points in all, each reached its own control, 0 taken by another. The chips that stand alone take a press over 43 or 44 px of height and the two grade links over 46 px; a chip in a sentence over its own 24 or 25 px.
- FE10-05, the atlas's part, by viewport captures of five pages at 1440 and 390 px, plain and under forced colors with the light and the dark scheme (`ea_checks.cjs forced`, `forced_read.py`; `S/a2/EA/fc1` before the rule, `fc2` after): before, the loop page's delay ticks on its Charcoal panel kept 0 of 40 ink pixels at 3 to 1 on the system's white, and the Register's grade samples in its phone key 0 of 550; after, 40 of 40 and 534 of 550. The locator's boxes now stand on the system's ground. By eye on a crop at 390 px: the key's and the cards' line samples vanished before and show after. The reader's one remaining “lost” line is the phone list at 1440 px, which is hidden from sight there by design.
- B10 with a question pressed on the working page at 1440, 1024 and 390 px (`press.cjs`): the figures under Status. The page does not scroll sideways at any of the three.
- By eye: the home page at 1440 and 390 px at rest and pressed; the loop page's top at both widths; the reform page's status panel at 1440 and 390 px; How to read's first group at 390 px; the home drawing with the three questions and the key at 1440 px.
- The stepper's holds, by script: 6,750, 14,000 and 12,000 ms for 27, 56 and 48 words read.
- `stage_c_ch26_build.py`: 33 files, 1 written (`manifest-tokens.json`: the alt and `"readable": true`). The code block wraps, by its style.

- B38, by keyboard on scratch pages that hold the reader as the guide would (`S/a2/EA/tools/b38_harness.py`, `b38_walk.cjs`; pages and pictures in `S/a2/EA/b38/`). The opener at 1440 px in an 867 px column: Tab goes thumbnails (one stop), Previous page, Next page, Go to page, Page size, the step's button, Page 1 as text. The toolbar is named “All pages”, holds 20 buttons of 40 by 68 px that do not overlap, and one is the Tab stop; Right, End, Home and Left move focus and stop at the ends; Enter on “16 The meeting” gives “Pages 16 and 17 of 20: The meeting, and After the meeting” with focus on the button and the select at 16; Next page then moves the select and the Tab stop to 18. The select and the step's button each turn the view and keep focus. Row 1 holds the buttons and the status line and row 2 starts 52 px lower with Go to page (327 px) and Page size 24 px after it. Full size: one page, 816 px wide, 26 px from the view's edge, no sideways scroll, the one-page status line, focus on the radio, the radio described by the sentence, the controls sticky with 121 px of scroll padding; Next page then shows page 17 with its top at the window's top and the button in the window. In a 723 px column the size choice and its sentence are hidden. At 390 and 360 px: the words open, no toolbar, no size choice, “Previous” and “Next” in sight with the names “Previous page” and “Next page”, each button 44 px tall on one line, the select 44 px tall at 17 px type, the phone's line shown, no sideways scroll. The code set's own five-page demo: the select with five options, no step and no toolbar. Chapter 18's demo: Tab goes Previous page, Next page, Go to page, Page size; ArrowUp on the select at page 4 gives “Page 3 of 4: Repairs that wait”; the select follows Previous page.
- B38's run order: `phase4_ch24_build.py`, `oa-app.mjs build A44` alone (exit 0), `oa-app.mjs build A03`, the generator again; `stage_c_ch18_build.py` (24 keys files) and `stage_c_ch18_anatomy_build.py`; `node --check` on both scripts.

- B38 on the built guide page (`S/a2/EA/tools/b38_page.cjs`, on a strict build to scratch; the build's only warnings are plates older than an input and three of chapter 20's, none mine): the figures under Status at 1440, 1024 and 390 px; Next page, Tab to Go to page, a choice of page 16, Right and Enter in the toolbar, Full size and Next page at full size, each with the status line it should give. By eye: one picture, Full size at 1440 px after Next page, with page 17 whole at true size and the two rows of controls at the window's foot. Every chapter opener's frame and stage box against `S/build0/guide.html` at the three widths: 26 openers, one moved.

- The last turn: `stage_c_ch18_build.py` and `stage_c_ch18_anatomy_build.py`, then chapter 21's run order at 17:32 UTC (0 faults; 1,408 PASS, 0 FAIL; self-test PASS); `git status` on the exports (six atlas HTML files, no capture); the compare against f2c641cf (1 same, 25 moved). W-EA1's function on the two pair frames, as its table gives.

- The three fixes, on a strict page build to scratch at 1440, 390 and 360 px (`S/a2/EA/tools/b38_fix.cjs`, `edge.cjs`): the figures under Status; no sideways scroll at any of the three; by eye, one sheet with the opener at 390 and 1440 px and chapter 18's reader at 1440 px. The build's warnings are stale plates and other owners' generators.

- The five Shoulds, as the Status line gives them. Not looked at: chapter 24's select at 360 px with page 18 chosen (its ellipsis is measured by the room it has, 187 px against 198 px, and seen only on chapter 18's reader).

## Not tested

- B38 beyond the walk above: the guide check, `closing_checks.cjs` and axe were not run, and no screen reader. No dark theme, no forced colors, no print, no 200 percent text and no 360 px for the reader on the guide page. Rule 24.3's live code plate and Rule 18.21's live plate were not opened on the built page; chapter 18's reader was walked on a scratch page only.
- The reader by eye, beyond one picture: I looked at the scratch opener at 1440 px in Fit width (the strip with its bar under pages 16 and 17, the heading, the line with the sentence on full size, the two facing pages). The full-size view, the phone and chapter 18's reader I measured and did not look at. The scratch pages lack the guide's fonts.

- The page build. I ran no strict build of the guide, so the page's bytes, its warnings and how the readable plate `s-26-5-correct` and the changed anatomy plates draw in the guide are not seen by me.
- A pointer press outside the title bar closing the Views list (R16, item 3): written, not run.
- axe on any page, a screen reader, voice control, and a browser's translator. The accessibility lead's check covers the first.
- Forced colors on the Reform page and with a page whose stored theme is dark under a light contrast scheme.
- The dark captures by eye, the home page at 1024 px by eye, and 360 px.
- The home page's `What you can do` line in a frame: the plates press the medical bills question, which has no guide; the line was seen on the working page for the electric bill question.
- `closing_checks.cjs`, which is EW's.
- The cause of the stray edge pixels under Moved exports.
