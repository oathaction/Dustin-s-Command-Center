# Apply 1: design notes

Oath & Action Brand Guide, Edition 06. December 10, 2026. Written by DD, the design director, for ES, EC and ED. Started 01:59 UTC. Every time in this file is a reading of `date -u`.

This file holds the specs for ten drawings, in the order the engineers need them. Each spec gives the element, its place, sizes on the type scale, tokens by name, spacing in the spacing tokens, the 390 px form, and the plate style or component it reuses. Where a spec names a class that exists today, the class is in `work/build/guide/shell/guide-shell.css` unless the spec says otherwise.

## Status

- All ten specs are in the file by the 02:29 UTC reading. Order of writing: 1 and 2 (by 02:08), 6 (after 02:16, out of order at the main session's word, for Engineer C), 3 and 4 (after 02:21), then 5, 7, 8, 9 and 10 (by 02:29).
- Specs 1 and 2 were amended after the 02:16 reading, once the accessibility lead's R1 and R3 were in and I had tried both in the browser. The notes under each say what changed.
- A second trial of all ten, by injection over version 21's build, ran before the 02:33 UTC reading. It changed lines in five specs, and each says "second trial" where it stands: the shapes' size in Spec 2, the number's rule in Spec 3, B's measured figures in Spec 4, the swatch and the height in Spec 5, and the opener's height in Spec 7.
- I write no chapter, generator or shell file in this turn. This notes file is my only output.
- **Turn 2, part A. The board's script stands, 03:45 UTC.** `work/build/scripts/apply/apply1_board_build.py` wrote its first page, `work/boards/apply-1/20261210_Apply-1-Board.html` (115,450 bytes): six panels, 14 cards, the six charts' 24 pictures placed, and every other picture a labeled gap. Its own text check passes. No browser check has run, as the main session asked. The pictures of today's page wait on the browser gate, which said WAIT (2 browsers open) at the 03:45 reading. The files and how the main session feeds the board are under "The board" below.
- **Turn 2, part B. "The look" is in, 04:06 UTC.** I looked at every drawing of the ten specs on the build of record (`S/a1/build1/guide.html`, the strict build of 03:59 UTC) at 1440 and 390 px, at Engineer C's Q-EC3 and Q-EC7, and at Engineer S's four routes and masthead. All ten stand as specified. The list holds five fixes, none a Must for the board, and three design points for the creative director.
- **Turn 2, part B. The board's pictures are placed, 04:13 UTC.** `work/boards/apply-1/20261210_Apply-1-Board.html` stands at 211,530 bytes with 144 pictures and no labeled gap: 55 of today's page from version 21's build, 65 of the build of record, and 24 of the data visualization lead's 28 chart pictures (chart S09 did not change, so its four stay in the folder and off the page). Its own text check passes. Its browser check (`--check`) has not run, as the main session asked. I looked at the page by eye at 1440, 390 and 360 px: no sideways scroll at any of the three, and every picture loaded.
- **Turn 3, part one. The cover's amendment is in for ES, 04:40 UTC.** "Spec 4, amended in turn 3" holds the creative director's M2, S1 and S2, each tried by injection over the build of record. M2 and S1 stand as the creative director gives them, set on the spacing scale: 79 px of B show on a 1440 by 900 px first screen. One point differs from the review's arithmetic: the space under the links comes from the gap between the cover and Contents, since the cover's bottom padding would leave the links 6 px above the foot of a tall window. **S2 stands on its first trial, and its spec is in the same block**, so ES can build the three in one turn. At 1728 by 1117 px 247 px of B show, where the review expected 294.
- **Turn 3, part one. The board holds S9 and the main session's four points, 04:53 UTC.** `work/boards/apply-1/20261210_Apply-1-Board.html` stands at 234,079 bytes with 146 pictures and no labeled gap. Panel 1 holds four cards, and the four asks stand as four linked lines under the opening paragraph. Seventeen of the editor's rows for the board's words are placed by script; four wait for their retakes. Every picture has a description and every caption a phrase of what to look for. The board's own check (`--check`) has still not run; it is part two's.
- **Turn 3, part two, step 1. The cover and the masthead stand as built, 05:36 UTC.** Seen and measured on the build of record, `S/a1/build2/guide.html` (the strict build of 05:33 UTC, 15,419,889 bytes), with the loading aid on. The cover: 79 px of B on a 1440 by 900 px first screen (B's top at y 821, the rule at y 1133), 247 px at 1728 by 1117 px, the smaller B on the rule at 1366 by 768 and 1024 by 768 px with its top 78 and 77 px under the paragraph, and none on a 1440 by 800 px first screen. A count of pixels puts the ink's right end on the rule's right end at all six sizes I ran, and the page has no sideways scroll at any. Engineer S's one change of form, the frame on the column's edge with the offset as the drawing's margin, puts the ink on the same pixels as my spec's form, and I accept it. The masthead: the search field's box starts 8 px under the window's top at 1440 and 1024 px, the bar stays 101 px, and with focus in the field the 2 px ring shows on all four sides (ring rows at y 4 to 5 and y 54 to 55, counted on the pictures). No fix from me.
- **Turn 3, part two, steps 2 to 4. The board is retaken, carries the rulings and passes its own check, 05:48 UTC.** `work/boards/apply-1/20261210_Apply-1-Board.html` stands at 237,848 bytes with 149 pictures and no labeled gap. All 69 built pictures are from the build of 05:33 UTC. The editor's rows 20 and 25 to 27 are placed, so all 21 of mine are in. The front card and the search card state the creative director's rulings as made, and my two "Not made" rows read Made. The board's own check ran once on this build and found nothing: axe 0 at 1440, 390 and 360 px in the light and the dark theme, no sideways scroll, 29 in-page links with none unresolved, 149 pictures with none unloaded and none off its stated size. Panel 6's two lists are not in the data file yet, so its line stands. The check is tied to the page as built; after the data file next changes, run `--check` again.

## Specs

Shell names used below: `--ink`, `--ink-2`, `--rule-strong`, `--rule-hair`, `--mat`, `--m` (page margin) and `--g` (gutter) are the shell's own short names, set at the top of `guide-shell.css`. Every other name is a token in `tokens.css`. Sizes in px are the tokens' values at the default text size.

### Spec 1. The size switch as a radio pair (FE10-15, FE13-09). Ready by the 02:08 UTC reading

For ES. It replaces the two `.fit-btn` buttons in `plate()` of `guide_build.py` and their styles.

**What it is.** Rule 18.3's choice, drawn with the measures of `work/build/guide/code/c-18-choice.css`, in the shell's own classes. The shell carries the declarations itself, since a build without chapter 18 (the self-test's lab pages) holds no `.oa-choice` style.

**Markup, in the plate head, in today's place (after `.plate-size`, before `.plate-hint`):**

```html
<fieldset class="fit-switch" hidden>
<legend class="fit-legend">Size of this specimen</legend>
<label class="fit-opt"><input class="fit-in" type="radio" name="fit-N" value="true" checked><span class="fit-face">True size</span></label>
<label class="fit-opt"><input class="fit-in" type="radio" name="fit-N" value="fit"><span class="fit-face">Fit to window</span></label>
</fieldset>
```

`fit-N` is any name unique to the plate. No SVG in the markup: the check is the shell's mask of Spec 2, so each of the 127 plates gains about 30 bytes over today's two buttons. Write no white space between the two labels.

**Place.** The group takes a row of its own in the plate head, under the label and the size line and above the scroll hint, at every width: `.fit-switch { flex-basis: 100%; min-width: 0; margin: 0; padding: 0; border: 0 }`. Row one of the head (label at the left, size line at the right) then looks the same on a plate with a switch and a plate without one. The head's own gap (`--oa-space-050` between rows) is the only space above and below it.

**The legend.** Visible, as Rule 18.3's anatomy shows it, and set in the chrome's quiet style so it never competes with the plate's label: `font: var(--oa-type-caption); color: var(--ink-2); padding: 0`.
- Under 48em it stands above the pair, the browser's own place for a legend: `margin: 0 0 var(--oa-space-050)`.
- From 48em it stands on the pair's line, left of it: `float: left; margin: 0 var(--oa-space-150) 0 0; line-height: var(--oa-size-target-touch)`. By the HTML standard a floated legend is an ordinary box, with no special place on the fieldset's edge; I saw it so in Chromium. Where the pair cannot sit beside it (large text), the pair drops under it and nothing clips.

**Each choice.**
- `.fit-opt { position: relative; display: inline-flex; vertical-align: top; cursor: pointer }`, and `.fit-opt + .fit-opt { margin-left: var(--oa-space-100) }`.
- `.fit-in`: the native radio, kept for the keyboard, laid over the face and invisible: `position: absolute; inset: 0; width: 100%; height: 100%; margin: 0; opacity: 0; cursor: inherit`.
- `.fit-face`, not chosen: `display: inline-flex; align-items: center; gap: var(--oa-space-100); min-height: var(--oa-size-target-touch); padding: var(--oa-space-100) calc(var(--oa-space-200) + 1px); border: var(--oa-border-width-hairline) solid var(--rule-strong); font: var(--oa-type-ui); color: var(--ink); background: transparent`. That is 44 px tall with a 1 px edge, 17 px of side padding and 15 px words.
- Chosen, `.fit-in:checked + .fit-face`: `border-width: var(--oa-border-width-rule); padding: calc(var(--oa-space-100) - 1px) var(--oa-space-200); font-weight: var(--oa-font-weight-bold)`. No fill and no underline: today's Charcoal fill and its underline both go, since the check, the bold word and the 2 px edge are the one look for a current choice (Rule 17.10).
- The check: `.fit-in:checked + .fit-face::before`, a box 1.5rem square (24 px, the 24 px master's size; rem so it grows with the reader's text, as R3 asks), `flex: none; content: ""`, painted `background: currentColor` through the mask `--check-24` of Spec 2. The face not chosen draws no box for it, as the row form of Rule 18.3 draws it. Amended after the 02:16 UTC reading: my first draft held the check's place in both faces, and the trial showed an empty 32 px at the left of the face not chosen, so its words sat off center. The pair stands left in a row of its own, so a face that widens pushes nothing.
- Hover, `.fit-opt:hover .fit-face`: `text-decoration: underline; text-decoration-thickness: var(--oa-border-width-underline); text-underline-offset: .2em`.
- Focus, `.fit-in:focus-visible + .fit-face`: `outline: var(--oa-border-width-focus-ring) solid var(--oa-color-focus-ring); outline-offset: var(--oa-border-focus-offset)`, around the whole face.

**Class names.** AL's R1 writes the legend, the radio and the face as bare elements inside `.fit-switch` and `.fit-opt`. That is fine and saves bytes on 127 plates: read `.fit-legend` as `.fit-switch legend`, `.fit-in` as `.fit-opt input` and `.fit-face` as `.fit-opt span`. The measures are the same either way. R1 governs the name of the group, the keyboard, the status role on the size line and the reload case.

**Widths, measured in the trial at 1440 px.** The legend is 141 px wide. With True size chosen the pair is about 276 px (135 + 8 + 133). It fits the 350 px column of a 390 px phone and the 328 px column of a 360 px phone. At 320 px the second face wraps under the first; give `.fit-opt` a bottom margin of `var(--oa-space-050)` only if AL asks for it there. From 48em the legend and the pair share one line 429 px wide.

**390 px.** Head, top to bottom: the plate's label; the size line; "Size of this specimen"; the pair, 44 px tall; the scroll hint when the frame scrolls. Seen in the second trial: the head stands 133 px tall there, and the pair fits the 350 px column with room to spare.

**1440 px.** Row one as today. Row two: "Size of this specimen", 12 px, then the pair. Row three: the hint. The head stands 86 px tall with the switch showing (38 px without), measured in the trial.

**Forced colors.** As R1 and R3 rule: delete the `.fit-btn[aria-pressed="true"]` line; `.fit-face { border-color: ButtonText }`; the check `forced-color-adjust: none; background: ButtonText`.

**Print.** `.fit-switch` is already in the print block's hidden list. Keep it there.

**Script.** `setFit` reads the checked radio's `value` on `change` in place of the click on `.fit-btn`; `offerFit` still shows and hides the whole fieldset with `hidden`.

**Removed.** `.fit-btn` and its three rules (lines 542 to 548), and the `.fit-switch` border.

### Spec 2. The check mark and Rule 05.7's three shapes (FE13-03). Ready by the 02:08 UTC reading

For ES (the shell, then chapter 05's generator after ED hands it over).

**The check is a drawing the guide already owns:** the utility icon Selected check, `U-selected-check`. Use its two masters as they stand in the sprite (`oa-sym-u-selected-check-16px` and `-24px`), each as a CSS mask, so no label gains markup.

Two shell properties, in the `:root` block of `guide-shell.css`:

```css
--check-16: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 16 16'%3E%3Cpath d='M3.5 8.5 6.5 11.5 13.5 4.5' fill='none' stroke='%23000' stroke-width='1.5' stroke-linecap='round' stroke-linejoin='round'/%3E%3C/svg%3E");
--check-24: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24'%3E%3Cpath d='M4 12.5 9 17.5 20 6.5' fill='none' stroke='%23000' stroke-width='2' stroke-linecap='round' stroke-linejoin='round'/%3E%3C/svg%3E");
```

The paths, line widths, caps and joins are the masters' own (16 px: 1.5 px line; 24 px: 2 px line; round caps and joins).

**Where the 16 px check draws.**
- Every "Correct application" label. The builder writes the span empty: `<span class="plate-glyph" aria-hidden="true"></span>`. The cross of a failure label and the arrow of a corrective label stay as text; both are in our Inter files.
- The eight "Use instead" labels: `<p class="plate-use"><span aria-hidden="true"></span>…`.

One rule for both:

```css
.plate-glyph:empty, .plate-use > span:empty { flex: none; align-self: center; width: 1rem; height: 1rem; background: currentColor; -webkit-mask: var(--check-16) center / 100% no-repeat; mask: var(--check-16) center / 100% no-repeat }
```

Size and seat: the box is 1rem, which is 16 px at the default text size, the master's own size, so nothing is scaled there, and it grows with the reader's text (R3, item 3). Today's glyph is set at 1rem too. Its ink is 11.5 px wide and 8.5 px tall, inside the 13 px label's 9.5 px cap height. `align-self: center` seats the ink's middle on the middle of the capitals (the label's line is 18.2 px tall and Inter's capitals center in it). It takes the label's own ink through `currentColor`. The label's `.6em` gap stays, so the words move about 3 px to the right of today's place.

**Where the 24 px check draws.** The size switch's faces (Spec 1): `.fit-face::before { -webkit-mask: var(--check-24) center / 100% no-repeat; mask: var(--check-24) center / 100% no-repeat }`.

**The three guards of R3, item 4, apply to both masks:** the forced-colors line (`forced-color-adjust: none; background: CanvasText`, and `ButtonText` on the radio's check), `print-color-adjust: exact`, and the `@supports` wrapper so a browser with no mask draws nothing.

**Seen in the trial** (the rule injected into version 21's build, 1440 px, two device pixels per CSS pixel): the check sits level with the capitals of "CORRECT APPLICATION" and reads at the label's weight.

**Rule 05.7's three shapes (14 marks on `s-05-7-correct`: the up triangle, the down triangle and the square, in the boxed `.ar` span).** Amended after the 02:16 UTC reading: draw them as inline SVG in the fragment, the route R3 says needs no guard. An SVG shape filled with `currentColor` prints without background graphics and follows a contrast theme with no extra rule.

- Keep the `.ar` box as it is (1 px edge in `currentColor`, 4 px side padding). Add to its rule: `display: inline-flex; align-items: center; gap: 2px; min-height: 18px`, so the box keeps today's height (13 px type at a line height of 1.4 is 18.2 px).
- In place of each character write one shape, `aria-hidden` inherited from the span:
  - up: `<svg class="sh" viewBox="0 0 8 8"><path d="M4 .5 8 7.5H0z"/></svg>`
  - down: `<svg class="sh" viewBox="0 0 8 8"><path d="M0 .5H8L4 7.5z"/></svg>`
  - square: `<svg class="sh" viewBox="0 0 8 8"><path d="M.5 .5h7v7h-7z"/></svg>`
- `.sh { display: block; flex: none; width: 10px; height: 10px; fill: currentColor }`. After the second trial: at 8 px the marks drew true and looked small in their boxes beside today's characters, so the same paths draw at 10 px.
- "Falls a lot" holds two down shapes, "Falls a little" one, "Little change" the square, "Rises a little" one up and "Rises a lot" two up.
- The triangle's path is the equal-sided one, 10 by 8.75 px as drawn. The square is 8.75 px, a little under the triangle's base, so the two carry equal weight side by side (a square as wide as the triangle reads heavier).
- The marks take each cell's label color through `currentColor`, as the characters do today, so every label ratio on the plate stands.
- The second trial drew these three paths as SVG at 8 px over version 21's build: both rows of marks drew sharp in their label colors, in color and in the grayscale row, and the plate kept its height. The 10 px size is not yet seen.

The alt text of the plate does not change: it already names the arrows in words.

### Spec 3. "Find a rule": the field, its results and its status lines (B33, FE6-04). Ready, written after the 02:21 UTC reading

For ES. AL's R4 governs the element, the ids, the keyboard, the status region and the two copies. This spec gives the look. Everything below is Rule 18.15's search, with the measures of `c-18-search.css`, in the shell's own classes (a build without chapter 18 holds no `.oa-search` style). I drew it over version 21's build at 1440, 1024 and 390 px before writing this.

**Shared parts, both copies.**
- The label: "Find a rule", `font: var(--oa-type-ui); font-weight: var(--oa-font-weight-bold)`, visible at all times.
- The box around the field: `display: flex; align-items: center; min-height: var(--oa-size-target-touch); border: var(--oa-border-width-hairline) solid var(--rule-strong); background: var(--oa-color-field-ground-on-newsprint); color: var(--ink)`. White on the Newsprint page, 44 px tall, square corners.
- The magnifier: the sprite's `oa-sym-u-search-24px` at `--oa-size-icon-medium`, `margin: 0 var(--oa-space-100) 0 var(--oa-space-150)`, `aria-hidden`.
- The field: `flex: 1 1 auto; align-self: stretch; min-width: 0; padding: 0 var(--oa-space-050); border: 0; background: transparent; font: var(--oa-type-body); appearance: none`, and no browser cancel button. The 17 px body size keeps an iPhone from zooming the page on focus.
- Focus: the ring goes around the whole box, `.find-box:has(input:focus-visible) { outline: var(--oa-border-width-focus-ring) solid var(--oa-color-focus-ring); outline-offset: var(--oa-border-focus-offset) }`, and the field's own outline is off.
- Clear the search: the sprite's `oa-sym-u-close-24px` in a button 44 by 44 px at the box's end, `margin: -1px -1px -1px 0`, no edge, its ring inside its edge (offset `calc(-1 * (var(--oa-border-width-focus-ring) + var(--oa-border-focus-offset)))`).
- The status line: `margin: 0; font: var(--oa-type-ui); font-weight: var(--oa-font-weight-bold)`, and `:empty { display: none }` so an empty region takes no room.
- The hint, "Type a word, a rule number or a token name.": `font: var(--oa-type-caption); color: var(--oa-color-text-secondary)`.
- The results: a list of chapters, each a label over its rules.
  - The chapter's label, plain text, never a heading and never a link: its number and name, such as "18 Components and interaction", in the label style (`font: var(--oa-type-label); letter-spacing: var(--oa-type-label-letter-spacing); text-transform: uppercase; color: var(--oa-color-text-secondary)`), `margin: var(--oa-space-200) 0 var(--oa-space-050)`.
  - Each rule, one link a row: the number in a span `.n` (`flex: none; min-width: 3rem; color: var(--oa-color-text-secondary); font-variant-numeric: tabular-nums`), then the title in a span `.t`. After the second trial: write the selector as `.find-list a .n`, after `.menu a .n`, so it outranks that rule's 1.6em. In the trial the menu's rule won and the titles of 17.9 and 17.10 started on two different edges. No underline at rest and an underline on the title on hover, as the rail's links draw. Where R4 wants the chapter's name inside each link's own words, put it in a `.vh` span after the title, so the eye reads it once on the label.
  - Optional, if the bytes allow: where a rule matched by a token's name, print that name under the title in the code style (`font-family: var(--mono); font-size: .8125rem; color: var(--oa-color-text-secondary)`), so the reader sees why the rule is there.

**The masthead's copy, from 64em.**
- Place: in `.mh-bar`, after `.edition` and before `.partnav`, pushed to the right end of the first row with `margin-left: auto`. The part links keep their own `margin-left: auto` and take the second row, as they do at 1440 px today.
- Layout: `display: flex; align-items: center; gap: var(--oa-space-150); position: relative`. The label stands left of the box on one line (`white-space: nowrap`). The box is `width: 17rem` (272 px). Label, gap and box take 360 px. At 1024 px the first row holds the wordmark, the edition and the search with room to spare (seen in the trial).
- Under 64em it does not draw (`display: none`); the menu's copy serves.
- The masthead's height: 101 px at 1440 px, as today (measured in the second trial with the search in place; the part links kept their place at the right of row two), since the part links already take a second row there. From about 1530 px up the part links share the first row today (64 px); with the search they move to the second row at every width from 64em, so the masthead stands 101 px there too. The floor for a page without its script (`--head-floor: 6.25rem`, line 39) then needs to cover every width from 64em, with no upper limit.
- Before the script has built its list: keep the search's room, so the part links never jump rows when it arrives. `.find--bar[hidden] { display: flex !important; visibility: hidden }` (R4 allows this form).
- The hint: in the masthead it is the last line of the results panel (below). While the panel is closed it is hidden from the eye and still read to a screen reader through `aria-describedby`.
- **The results panel.** It hangs under the field, its right edge on the field's right edge: `position: absolute; top: calc(100% + var(--oa-space-100)); right: 0; width: min(30rem, calc(100vw - 2 * var(--m)))`. 480 px wide, 8 px under the box. It lies over the part links' row while it is open.
  - Surface: White with a 1 px edge. Give the panel the class `oa-surface-white` and `background: var(--oa-color-surface-white); border: var(--oa-border-width-hairline) solid var(--oa-color-border-strong); padding: var(--oa-space-200)`. No shadow and no rounded corner. The White panel under the White field reads as one object on the Newsprint page.
  - Height: `max-height: calc(100vh - var(--head-h) - var(--oa-space-300)); overflow-y: auto; overscroll-behavior: contain`.
  - Order inside: the status line; the results; the hint.
  - Rows: `display: flex; gap: var(--oa-space-100); align-items: baseline; min-height: var(--oa-size-target-touch); padding: calc(var(--oa-space-100) + 2px) 0; border-top: var(--oa-border-width-hairline) solid var(--oa-color-border-hairline); font: var(--oa-type-body-small); line-height: 1.4; text-decoration: none`. A title that passes the row wraps under itself, clear of the number.
  - The hint closes the panel: `margin: var(--oa-space-200) 0 0; padding-top: var(--oa-space-150); border-top: var(--oa-border-width-hairline) solid var(--oa-color-border-hairline)`.
  - No match: the panel holds the status line and the hint alone.
  - Forced colors: R4's line (a 1 px CanvasText edge on the box and the panel).

**The menu's copy, under 64em.**
- Place: first thing inside `.menu-scroll`, above the list of chapters, so the results scroll with the menu and never pass the dialog's foot. "You are in Cover." stays above it, where it is.
- Layout: `display: block; padding: var(--oa-space-200) 0 var(--oa-space-300)`. The label stands above the box (`display: block; margin: 0 0 var(--oa-space-100)`), the box takes the menu's full width, and the hint shows under the box at all times (`margin: var(--oa-space-100) 0 0`).
- The status line: under the hint, `margin: var(--oa-space-200) 0 0`.
- The results draw in the flow, under the status line, and push the chapter list down. Their rows are the menu's own rows: the existing `.menu a` rule already gives a link in the menu its 44 px height, its hairline and the body type, so a result takes that look with no new rule. Add only `align-items: baseline; padding-block: var(--oa-space-100)` for a title of two lines, and the `.n` width above.
- 390 px, seen in the trial: the head, "You are in Cover.", then "Find a rule", the box 350 px wide, the hint on one line, 24 px, and the chapter list from "Cover". With six results typed in, the status line and three chapter groups drew above "Cover", each title wrapping under itself.
- 320 px: the label, the hint and each title wrap; nothing has a fixed width.

**Status lines, as the finding gives them (ED signs the words):** "12 rules match “focus”." and "No rule matches “focus rng”. Check the spelling or try one word." One match reads "1 rule matches “hinge”."

**Print.** The search hides with the masthead and the menu.

**Bytes.** By my count the style above is about 1,500 bytes before the script.

### Spec 4. The cover's cropped ampersand B, beak inside (B15, FE1-11). Ready, written after the 02:21 UTC reading

For ES (the cover template and `guide-shell.css`). Rule 04.8 as it stands today governs. I drew this over version 21's build at 1440 and 1728 px, with the cover's new sentence in place.

**Amended in turn 3.** The creative director's review changes the cover (M2, S1, S2). The style block, "Clear of the text" and "What shows where" below are replaced by "Spec 4, amended in turn 3" at the end of this spec. Everything else here stands.

**The drawing.** Ampersand B's display master, `work/build/assets/identity/ampersand/20261028_Amp-B-Display-Master.svg`, unchanged, in the cover's ink. Rule 04.1 gives the display master from 48 px up. Inline it as the hinge divider's master is inlined (`svg_inline`, 935 bytes), or draw the sprite's `oa-app-id-20261028-amp-b-display-master` with one `<use>` if the sprite holds it in every build; ES chooses by bytes and by the self-test's lab pages.

**Markup.** Last child of `section.cover`: `<div class="cover-amp" aria-hidden="true">(the master)</div>`. No `data-red`: it is not red.

**Size.** B stands 26rem tall (416 px), which is the cover wordmark's width. Its width follows the master, 23.6rem (378 px).

**The crop.** Three quarters of B's height stay inside the frame and one quarter, 6.5rem, runs under it. That quarter is `--oa-space-1300`.
- Share of ink outside the frame: 32 percent, counted on a raster of the master's own path (`a1/DD/ampfrac.py` in scratch). Rule 04.8 allows 25 to 40.
- What stays inside is one piece. The beak's stem joins the diagonal stroke at y 67.29 of the master's 100-unit cap height, and the cut sits at y 75.7, so 8.4 units (34 px) of the join stay inside. A cut above y 67.29 would leave the beak alone at the edge, which Rule 04.8 forbids; a cut above y 69.1 would also pass 40 percent. The board's sketch cut at about y 71.5 (37.1 percent); I take the lower line for a thicker join.
- The cut is at the foot only. Nothing is cut at the right, so the beak is whole.

**The frame's edge.** The crop needs a drawn edge. The cover's own foot is an unmarked line with 104 px of Newsprint under it, and a letter cut flat there would read as a fault. The next drawn line is the 2 px rule that opens Contents, exactly `--oa-space-1300` under the cover's foot. B stands on that rule: the rule is the frame, and the quarter of B that the crop hides is the quarter that would fall below it. This is the one place where I leave the board's sketch, which cut B at the cover's own foot inside a picture that ended there.

**Style.**

```css
.cover { position: relative }
.cover-amp { display: none }
@media (min-width: 90em) {
  .cover-amp { display: block; position: absolute; right: 0; bottom: calc(-1 * var(--oa-space-1300)); height: 19.5rem; overflow: hidden; color: var(--ink); pointer-events: none }
  .cover-amp svg { display: block; width: auto; height: 26rem }
}
```

The wrapper is the frame: its foot lies on the top edge of the Contents rule, and `overflow: hidden` on the wrapper alone makes the cut, so the cover itself clips nothing (a focus ring on "Open the contents" stays whole). `19.5rem` is three quarters of 26rem. The cover gains no height.

**Clear of the text.** Measured in the second trial at 1440 px: the paragraph's last character ends at x 952 and B's box starts at x 998, so the paragraph ends 46 px left of B's box (Rule 04.8 asks for one line of the text, 33 px for the cover's paragraph), and B's first ink is another 60 px in, since its top is the round of the upper bowl. B's top stands level with the paragraph's last line, and its body runs down beside the two links. The visible ink ends 37 px inside the column's right edge, since the master's box runs out to the tail, which is under the cut.

**What shows where.**
- From 90em (1440 px): as above. Measured at 1440 by 900 px: the cover runs from y 101 to y 1117, B's frame from y 909 to y 1221, and the Contents rule's top edge is at y 1221, so the frame's foot lies on the rule to the pixel. B starts 9 px under the fold, so the cover still opens as type on Newsprint, and B arrives with the first scroll, standing on the Contents rule. On a window 1,000 px tall or more its top shows on the first screen. The report's table gave 78 px showing at 1440 by 900 for the sketch's cut at the cover's foot; with the rule as the frame that figure is 0.
- Under 90em, tablets and phones included: B does not draw, and the cover is today's with the new sentence. The paragraph is 670 px wide and B 378 px, so the two need 1,081 px of column with one line between them, and the column first reaches that at 90em. "On a phone the crop gives way to the text" then holds for every width under 1440 px.
- 390 px: no B. The cover's paragraph runs eight lines where it ran four, as the board's sketch showed.

**Forced colors.** The master draws in `currentColor`, so it takes CanvasText with no rule.

**Print.** Add `.cover-amp` to the print block's hidden list: on paper Contents starts a new page and the rule is no longer under the cover.

**Red.** B is Charcoal. The cover's one red stays the ampersand in the wordmark.

#### Spec 4, amended in turn 3: the creative director's M2, S1 and S2. Ready, written after the 04:39 UTC reading

For ES, to read before it types. I tried all three by injection over the build of record (`S/a1/build1/guide.html`, the loading aid on, headless Chromium) at the sizes the main session named, and at three more. The block under "Style" replaces the style block above. The drawing, the markup, the cut's line, forced colors, print and red stand as written.

**Verdict. M2 and S1 stand as the creative director gives them, set on the spacing scale. S2 stands on its first trial.**

**M2, at 1440 by 900 px.** The ink to ink figures are my box measures plus the 18 px and 12 px that separate the boxes from the ink in the review's two built figures.

| Measure | Built | The review gives | Specified, on the scale |
|---|---|---|---|
| The paragraph's last line to the links' words | 86 px | 40 px | 38 px |
| The links' words to the Contents rule | 164 px | 123 px | 124 px |
| The Contents rule's top edge | y 1221 | y 1134 | y 1133 |
| B's top | y 909 | y 822 or higher | y 821 |
| B on the first screen | 0 px | 78 px | 79 px |

**Where the space comes from.** This is the one point the review's arithmetic could not show. The space above the links comes out of `.cover-start`'s top padding: `--oa-space-200` (16 px) where `--oa-space-800` (64 px) stands. The space under the links can come from the cover's own bottom padding or from the gap between the cover and Contents. I tried the padding first, with the review's exact figures (bottom padding 7 px, top padding 18 px). It shows 78 px of B at 1440 by 900 px, as the review says. On a window taller than the cover's content the cover is one screen tall (`min-height`) and holds the links at its foot, so a bottom padding of 7 px leaves the links' boxes 6 px above the window's foot. I measured that at 1728 by 1117 px (links at y 1067 to 1111) and at 1920 by 1080 px (y 1030 to 1074). The space therefore comes from the gap: from 90em, Contents stands `--oa-space-800` (64 px) under the cover where `--oa-space-1300` (104 px) stands, the cover keeps its 48 px of bottom padding, and the links stay 47 px above the foot of a tall window. Both values are tokens. 18 px and 7 px are not on the scale.

**What shows where, measured with the block below.**

| Window | B's top | B on the first screen | The links' boxes |
|---|---|---|---|
| 1440 by 900 px | y 821 | 79 px | y 977 to 1021, under the fold, as today |
| 1440 by 800 px | y 821 | 0 px | y 977 to 1021 |
| 1536 by 864 px | y 821 | 43 px | y 977 to 1021 |
| 1440 by 1000 px | y 821 | 179 px | y 977 to 1021 |
| 1728 by 1117 px | y 870 | 247 px | y 1026 to 1070, 47 px above the window's foot |
| 1920 by 1080 px | y 833 | 247 px | y 989 to 1033, 47 px above the window's foot |

- The review expects 294 px of B at 1728 by 1117 px. That figure takes the rule to rise 87 px at every height. On a window taller than the cover's content, `min-height` sets the rule at the window's height plus the gap, so the gain there is the 40 px taken from the gap: 247 px show where 207 show today. At that size the bowl, the crossing and the top of the beak show, and the drawing reads as an ampersand.
- At 1440 by 800 px none of B shows, since its top is at y 821. A window that short would need the rule 22 px higher still, and the links would then touch the paragraph. I leave it.
- The first screen at 1440 by 900 px shows the top of the bowl as an arc at the screen's foot, right of the paragraph's first two lines. Seen in the trial's picture.

**S1.** `right: -2.317rem` (37 px). The master's box runs 37 px past the right end of the ink that stays above the cut: that ink ends at x 84.14 of the master's 93.29 units, and the tail that reaches the box's edge lies under the cut. The review gives 38 px, read from the picture; 2.317rem sets the ink's end on the rule's right end, x 1376 at 1440 px. B's box then starts 84 px right of the paragraph's last character where 47 stood, which is two and a half lines of the paragraph (Rule 04.8 asks for one). The box ends at x 1413, inside the 64 px page margin. The page gained no sideways scroll at any size I tried.

**S2. The smaller B, from 64em to 89.99em.** B stands 15.5rem tall (248 px) in a frame 11.625rem tall (186 px, three quarters), on the same rule, with `right: -1.381rem` (22 px, S1's shift at this size, inside the 40 px page margin). The cut is the same line of the master, so 32 percent of the ink lies outside and what stays is one piece. The gap and the cover's spacing stay as built at these widths, since M2 rules from 90em.

| Window | B's frame | B's top under the paragraph's last line | B's left edge to the links' last word | B on the first screen |
|---|---|---|---|---|
| 1024 by 768 px | x 781 to 1006, y 964 to 1150 | 77 px | 230 px | 0 px |
| 1280 by 800 px | x 1037 to 1262, y 1008 to 1194 | 77 px | 422 px | 0 px |
| 1366 by 768 px | x 1123 to 1348, y 1022 to 1208 | 78 px | 487 px | 0 px |

The review asks for 33 px or more under the paragraph, and 77 px stand. At 1024 px B stands under the paragraph's right end (the paragraph reaches x 930 and B starts at x 781), more than two lines below it. The frame's foot lies on the rule's top edge at all three sizes. None of B shows on a first screen at these sizes. It arrives with the first scroll, on the rule, with the beak's edge on the rule's right end. Seen in the trial's pictures at all three.

**Style.** This is the form I ran, in the shell's own range form.

```css
.cover { position: relative }
.cover-amp { display: none }
@media (min-width: 64em) and (max-width: 89.99em) {
  .cover-amp { display: block; position: absolute; right: -1.381rem; bottom: calc(-1 * var(--oa-space-1300)); height: 11.625rem; overflow: hidden; color: var(--ink); pointer-events: none }
  .cover-amp svg { display: block; width: auto; height: 15.5rem }
}
@media (min-width: 90em) {
  .cover-start { padding-top: var(--oa-space-200) }
  .contents { margin-top: var(--oa-space-800) }
  .cover-amp { display: block; position: absolute; right: -2.317rem; bottom: calc(-1 * var(--oa-space-800)); height: 19.5rem; overflow: hidden; color: var(--ink); pointer-events: none }
  .cover-amp svg { display: block; width: auto; height: 26rem }
}
```

- The `.contents` line has to stand after the shared rule for section openers (`.contents, .start, .part, .chapter, .appendix { margin-top: var(--oa-space-1300) }`), or that rule wins. In my trial it stood last on the page.
- `.cover-amp`'s `bottom` is always the gap that stands at that width, so the frame's foot stays on the rule: 104 px under 90em and 64 px from it.
- Print keeps `.cover-amp` hidden, as built.
- The comment above the cover's rules in `guide-shell.css` names 90em and `right: 0`. Please bring it to this form.

**Second run, this exact block.** I ran the block above as one style at eight sizes (the six named, 1439 by 900 px and 1100 by 800 px). Every figure in the tables came back the same. At 1439 px and at 1100 px B's top stands 78 px under the paragraph. A count of pixels on each picture puts the ink's right end on the rule's right end to the pixel at all eight: x 1376 at 1440 px, x 1600 at 1728 px, x 984 at 1024 px, x 1240 at 1280 px, x 1326 at 1366 px.

### Spec 5. Chapter 26's opener as five labeled choices, with its answer line (B37, FE6-26). Ready by the 02:29 UTC reading

For EC (`stage_c_ch26_build.py`, the `s-26-opener` fragment). AL's R11 governs the elements, the status regions, the timing and the state before the script runs. This spec gives the look. The guide holds no native select today, so this is the first; its measures are the field of Rules 18.15 and 26.7 (`.tt-q` in the token table) and the quiet button `.tt-copy`, written again under the opener's own `c26o-` names, since the table's style is scoped to the table's plate.

**The frame stays.** The line above the steps (`.c26o-t`, caption style, secondary ink, 8 px under it), the five steps in one row, the answer under them with its 4 px bar. The five bordered boxes become five labeled fields: a field inside a box would draw two edges around one value.

**The row of steps.** `ol.c26o-s { list-style: none; margin: 0; padding: 0; display: grid; grid-template-columns: repeat(auto-fit, minmax(8.5rem, 1fr)); gap: var(--oa-space-200) var(--oa-space-100) }`. Five across at 1440 px (about 138 px each), two across at 390 and 360 px with the fifth alone on the left, one across at 320 px. The minimum goes from 7.5rem to 8.5rem so "Secondary" and "Newsprint" fit beside the chevron at the body size.

**Each step.** `li { display: grid; gap: var(--oa-space-100); align-content: start; min-width: 0 }`, with no edge and no padding of its own.
- The label, one line: the number, then the word. `<label class="c26o-k" for="c26o-1"><span class="c26o-n">1</span> Surface</label>`. `.c26o-k { font: var(--oa-type-ui); font-weight: var(--oa-font-weight-bold) }`; `.c26o-n { font: var(--oa-type-data-label); color: var(--oa-color-text-secondary); margin-right: var(--oa-space-050); font-variant-numeric: tabular-nums }`. Both styles are today's.
- The field: a wrapper that holds the select and the guide's own chevron, so the arrow is our drawing in the text's ink on every system and in a contrast theme.
  `<span class="c26o-f"><select class="c26o-sel" id="c26o-1">…</select><svg class="c26o-ch" viewBox="0 0 16 16" aria-hidden="true" focusable="false" data-icon="U-chevron" data-icon-family="utility"><use href="#oa-sym-u-chevron-16px"/></svg></span>`
  - `.c26o-f { position: relative; display: block }`
  - `.c26o-sel { appearance: none; display: block; width: 100%; min-width: 0; max-width: 100%; min-height: var(--oa-size-target-touch); margin: 0; padding: 0 calc(var(--oa-space-100) + var(--oa-size-icon-small) + var(--oa-space-100)) 0 var(--oa-space-150); border: var(--oa-border-width-hairline) solid var(--oa-color-border-strong); border-radius: var(--oa-radius-none); background: var(--oa-color-field-ground); color: var(--oa-color-text-primary); font: var(--oa-type-body); cursor: pointer }`. 44 px tall, White on the Newsprint stage, the 17 px body size (an iPhone zooms the page on a field set under 16 px).
  - `.c26o-ch { position: absolute; right: var(--oa-space-100); top: 50%; width: var(--oa-size-icon-small); height: var(--oa-size-icon-small); margin-top: calc(var(--oa-size-icon-small) / -2); pointer-events: none }`. The 16 px chevron, 8 px in from the field's edge. The 16 px master carries its own 1.5 px line.
  - Focus: `.c26o-sel:focus-visible { outline: var(--oa-border-width-focus-ring) solid var(--oa-color-focus-ring); outline-offset: var(--oa-border-focus-offset) }`.
  - Forced colors: `.c26o-sel { border-color: ButtonText }`; the chevron follows the text color by itself.
- The value's old caption style (`.c26o-v`) goes with the boxes.

**The answer.** The block keeps today's look: `margin: var(--oa-space-150) 0 0; padding: var(--oa-space-100) var(--oa-space-150); border-left: var(--oa-border-width-bar) solid var(--oa-color-graphic-essential); font: var(--oa-type-ui)`.
- Inside it, a row: the answer's words first, the Copy button after them. `.c26o-r { display: flex; flex-wrap: wrap; align-items: center; gap: var(--oa-space-100) var(--oa-space-300) }`; the words `flex: 1 1 16rem; min-width: 0`; the button `flex: none`. At 1440 px the button stands at the row's right end; where the words need the room it drops under them, left.
- The words, as ED's line gives them: "The token: `--oa-color-text-secondary` inside `.oa-surface-charcoal`, (swatch) Dim Newsprint, 7.26 to 1". Each `code` keeps `white-space: nowrap`, so a name never breaks; the line breaks between its parts.
- After the second trial: hold the swatch and the color's name in one span with `white-space: nowrap`, since the trial broke the line between the swatch and "Dim" and left "Newsprint" alone on the next.
- The swatch, before the color's name: the table's `.tt-sw` measures. `display: inline-block; width: 1.25rem; height: 1.25rem; margin-right: var(--oa-space-100); vertical-align: -.3em; box-shadow: inset 0 0 0 var(--oa-border-width-hairline) var(--oa-color-border-strong); forced-color-adjust: none`, `aria-hidden`.
- Copy: the table's `.tt-copy` measures. `box-sizing: border-box; min-height: var(--oa-size-target-touch); padding: 0 calc(var(--oa-space-200) - 1px); border: var(--oa-border-width-hairline) solid var(--oa-color-border-strong); background: transparent; color: var(--oa-color-text-primary); font: var(--oa-type-ui); cursor: pointer`; on hover the edge thickens to `--oa-border-width-rule` with a pixel less padding and the word underlines. The visible word is "Copy".
- Copy's own status line, straight under the block: `margin: var(--oa-space-100) 0 0; font: var(--oa-type-caption); color: var(--oa-color-text-secondary)`, and `:empty { display: none }`. On success it takes the table's look for a result: the 16 px success mark in `--oa-color-state-success-mark` before the words. A refusal takes the table's error look (the Error Band, the 4 px bar, "Error:" first).
- No token: the block and its bar stay, the words read "No token holds this choice. Change a step, or ask the editor for a token (Rule 26.2).", the swatch does not draw and Copy takes `hidden`.

**As it opens.** Today's example in every field and today's answer, so the plate reads as it does now, with fields where the boxes were. Measured in the second trial: the plate stands 270 px at 1440 px where it stands 255 today, and 525 px at 390 px.

**390 px.** Steps two across in the 318 px of the stage, the fifth alone at the left; the answer's words wrap over three lines; Copy stands under them at the left; its status line under that. Seen so in the second trial.

### Spec 6. "Skip to the failure case", and the fold as a crop in place (FE6-13, B33). Ready, written after the 02:16 UTC reading

For EC (the fragments of chapters 20 and 21) and ES (the shell's `.plate-skip` and `.plate-fold*` rules). Written for form 1 of Q-EC1, which the main session chose: every full-length frame stays where it is, once, and is cropped to its page's first window until the reader opens the fold. Class names are ES's contracts C1 and C2.

**"Skip to the failure case" (C1, the shell).**
- Place: row one of the plate's head, straight after the label, before the size line. The head's own column gap (`--oa-space-300`) separates it from the label, and `.plate-size` keeps `margin-left: auto`, so the size line still ends the row.
- Look: a link as Rule 18.5 draws one. `.plate-skip { display: inline-flex; align-items: center; min-height: var(--oa-size-target-minimum); font: var(--oa-type-ui); color: var(--ink) }`, with the shell's own underline (1 px, 2 px on hover) and focus ring. No box, no arrow, no icon.
- 390 px: it wraps to a line of its own under the label. Nothing else changes.
- It stays on every plate that passes 3,000 px with its fold open, since a reader may open the fold.
- Print: add `.plate-skip` to the print block's hidden list.

**Where the fold's control sits.** One `details.plate-fold` a plate, first thing inside the plate's content (in chapter 20, first child of `.sx-w`, above the first row's label). It stands above every frame it lengthens, so opening it moves nothing the reader has already passed.

**The control's look: Rule 18.8's row, with the measures of `c-18-disclosure.css`, in the stage's own inks.**
- `.plate-fold { margin: 0 0 var(--oa-space-300); border-bottom: var(--oa-border-width-hairline) solid var(--oa-color-border-hairline) }`. That is 24 px between the control and the first row's label.
- `.plate-fold-summary { display: flex; align-items: center; justify-content: space-between; gap: var(--oa-space-100); min-height: var(--oa-size-target-touch); padding: var(--oa-space-100) 0; border-top: var(--oa-border-width-hairline) solid var(--oa-color-border-hairline); font: var(--oa-type-ui); color: var(--oa-color-text-primary); cursor: pointer; list-style: none; overflow-wrap: anywhere }`, with `::-webkit-details-marker { display: none }`. The row spans the plate's content, its words at the left and its chevron at the right end.
- `.plate-fold-label { min-width: 0 }`; on hover of the row the label underlines (1 px, offset .2em).
- `.plate-fold-chevron { display: block; flex: none; width: var(--oa-size-icon-medium); height: var(--oa-size-icon-medium); transition: transform var(--oa-motion-duration-standard) var(--oa-motion-easing-standard) }`; `.plate-fold[open] .plate-fold-chevron { transform: rotate(180deg) }`. Down while closed, up while open.
- Focus: the shell's ring on the summary, `outline-offset: var(--oa-border-focus-offset)`.
- These short color names follow the stage's surface class, so the row draws right on a Newsprint stage and on a Charcoal one.
- Forced colors: `.plate-fold, .plate-fold-summary { border-color: CanvasText }` only if the stage is one that follows the system; a picture stage keeps its colors (`forced-color-adjust: none` on `.plate-stage`).
- Print: the shell opens every details at print, so the frames print at full length.

**The line that says what opened.** `.plate-fold-body { padding: 0 0 var(--oa-space-200) }` holds one paragraph: `font: var(--oa-type-body-small); margin: 0; max-width: var(--oa-layout-measure-body-max); color: var(--oa-color-text-primary)`. My words for it, for ED to sign or change: "Each frame below now runs to the foot of its page. Close this row to see the first screens again." It is the first thing a screen reader meets after the summary, and it sits above the frames it describes.

**The crop, while the fold is closed (EC, in the fragment's own style).** The rule keys on the fold's state, such as `.sx-w:has(> .plate-fold:not([open])) .oa-app-frame`.
- Each frame is cut to its page's first window at the row's own scale: `aspect-ratio: 1440 / 900` for a 1440 px page, `1024 / 768` for a 1024 px page and `390 / 844` for a 390 px page, with `overflow: hidden` then `overflow: clip` (R12, item 4). Give the 360 px page `360 / 844`, so the three phone frames of one row end on one line (236 and 218 px wide, both 511 px tall at 1440 px).
- The frame keeps its width, its place in the row and its scale. Nothing is scaled, moved or placed twice. At 1440 px Rule 20.6's rows then stand 452, 542, 511 and 452 px tall where they stand 1,607, 2,654, 3,487 and 1,607 px today, and the plate falls from 9,857 px to about 2,500 px.
- **The cut edge.** The kit draws each frame with a 1 px edge in `--oa-color-border-strong` on all four sides. While cropped, the frame draws no line along the cut: `border-bottom: 0`. The edge then runs down both sides and stops, and the page's own content runs to the cut, so the frame reads as open at its foot. A closed box would read as a short page. No fade, no torn edge and no dashed line (D1-21): the open foot and the control's words carry it.
- **Words on each row, so the cut is never the only sign.** Each row's label gains two words while the fold is closed, in a span the same rule hides once the fold opens: "1440 px, light, <span class="sx-fs">first screen, </span>shown at 50 percent on a 1440 px screen". ED signs the words. If the span costs more than it is worth in chapter 21, leave it out there and say so.
- No motion: the frames lengthen at once. The chevron's turn is the only movement.
- Under 48em chapter 20 already swaps the two wide rows for links to the true-size files and stacks the phone frames. The same rule crops the stacked phone frames (350 px wide at 390 px, so 757 px tall each). The control and its line are the same at every width.

**Chapter 21.** The same control, the same place (first in the plate's content) and the same crop on any frame that runs past its first window. A plate whose frames already show "the top of the page" takes no fold.

**Seen in the second trial at 1440 px, on `s-20-6-correct`:** the control's row between its two hairlines, 24 px over the first label; the label reading "1440 px, light, first screen, shown at 50 percent on a 1440 px screen"; the first frame cut at 452 px with its two side edges ending at the cut and the page's own text running into it. The plate stood 2,553 px tall closed, where it stands 9,857 px today. "Skip to the failure case" sat on row one of the head, 24 px after the label.

**What I check when the main session resumes me:** the cut edge on a dark page at 1440 px and on the stacked phone frames at 390 px, and the open state.

### Spec 7. The table plate "What a piece of ours holds", and the pair in chapter 02's opener (B12: FE4-06, FE4-13). Ready by the 02:29 UTC reading

For ED (`guide_editor_ch02.py`). Both reuse what chapter 02 already draws, from `guide_editor_common.py`: `BASE`'s table (`.ed table`, `table.stack`), `.lk`, `.chip`, `.hsrc` and `PAIR`'s two boxes.

**(a) The new plate, after `s-02-sound`.** A flowing, readable table plate in the form of the brand lines table (`s-02-lines`): `css=(BASE, HOLDS_CSS)`, `readable=True`, no `width`, `label="What a piece of ours holds"`.
- Above the table, the opening line: one paragraph in the opener's `.opt` style (`caption`, secondary ink, `margin: 0 0 12px; max-width: 40rem`).
- The table: `<table class="holds stack">`, three columns with these heads: "What it holds", "The rule", "A line of ours". The heads take `BASE`'s look (label style, secondary ink, a 2 px rule under them); rows take its 10 by 12 px cells and hairlines.
- Widths: `.ed .holds>thead th:nth-child(1){width:28%}.ed .holds>thead th:nth-child(2){width:22%}`; the third takes the rest.
- Column 1, each row's head (`th scope="row"`): the thing, in the body-small style at weight 700, as the house rules table sets a rule's name. No numbers; the first line says "six".
- Column 2 (`td data-k="The rule"`): the rule or rules as links, such as "Rules 16.10 and 20.7", each number a link to its rule, underlined as links in a table are. A house rule links to its row (`#h04`).
- Column 3 (`td data-k="A line of ours"`): the line in quotation marks, in the quotation face at the body size, as the brand lines table sets exact wording: `<span class="lk">“Why is my electric bill going up?”</span>` with `.ed .holds td:nth-child(3){min-width:14rem;` body style `}` and `min-width:0` under 48em. After an invented line, the shell's Illustrative label (`ill()`), on the same line where it fits. Under a line from the record, its source in `.hsrc` (caption, secondary ink), `margin: 4px 0 0`.
- Under 48em the `stack` class already turns each row into a block: the thing in bold, then "The rule:" and "A line of ours:" before their cells. Nothing new to write.
- 1440 px: the table runs the plate's width (723 px inside the stage), so the three columns are about 202, 159 and 362 px. The longest line of ours (the House vote) wraps to three lines there.
- No red anywhere in the plate.

**(b) The pair in the opener `s-02-opener`.** It stands first in the opener, above the line "Our four locked lines and the order of the pillars, word for word."
- One line above it in the `.opt` style, for ED's words (what the pair is and its rule).
- The pair: `<div class="opp">` holding `PAIR`'s two figures side by side, with no hinge divider between them (the divider is for a pair that stacks).
  - `.ed.op2 .opp{display:grid;gap:8px;margin:0 0 24px}` and from 48em `grid-template-columns:minmax(0,2fr) minmax(0,3fr);gap:12px`. The After box is the wider one, since its line is the longer.
  - Each box is `PAIR`'s `.ex`, tightened for an opener: `margin:0;padding:12px 16px;border:1px solid var(--oa-color-border-hairline);background:var(--oa-color-surface-newsprint)`; the After box `background:var(--oa-color-surface-white);border-color:var(--oa-color-border-strong)`.
  - The chip row: `.exh{display:flex;flex-wrap:wrap;align-items:center;gap:8px;margin:0 0 8px}` with `BASE`'s `.chip` ("Before") and `.chip.solid` ("After"), and the Illustrative label beside the chip if Rule 02.19's pair carries it.
  - The words: `PAIR`'s `.q`, the intro style, `margin:0`. Plain words: no dotted or solid underline here, since the opener carries no legend for them.
- The opener keeps its light style block (`OPBASE`, `OPCSS`); add only the six rules above to it, with `.chip` and `.chip.solid` copied from `BASE`.
- Height, measured in the second trial: the pair and its line add 185 px at 1440 px, so the plate stands 911 px where it stands 726. Both boxes hold two lines there ("Make your" over "voice heard!"), so they end on one edge. The first locked line starts 185 px lower on the chapter's first screen. If that is too much, drop the line above the pair: the chips already say Before and After, and it gives back 33 px.
- 390 px: the two boxes stack, Before over After, 8 px apart, each the stage's width. The plate stands 1,125 px there in the trial.

### Spec 8. The labels on Rule 24.1's drawing (FE8-18). Ready by the 02:29 UTC reading

For EC (`phase4_ch24_build.py`). The drawing is the kit's own view (`data-oa-app="A44"`, view `system`), which this chat does not change, so the labels stand over it and under it from the chapter's fragment. They use the guide's own device for naming the parts of a drawing: the numbered markers and the key of chapter 18's anatomy plates (`.ax-n` and `.ax-k` in `stage_c_ch18_anatomy_build.py`).

**Markup, in the fragment.** Wrap the kit's placeholder and add the markers and the key:

```html
<div class="sx-pw"><div data-oa-app="A44" data-oa-app-views="system"></div>
<ol class="sx-pn" aria-hidden="true"><li style="left:.4%;top:50%">1</li><li style="left:3.1%;top:25%">2</li><li style="left:25.8%;top:3.3%">3</li><li style="left:10.3%;top:50%">4</li><li style="left:31%;top:50%">5</li><li style="left:50%;top:50%">6</li></ol></div>
<ol class="sx-pk"><li>9 pt bleed</li><li>60 pt outside</li><li>36 pt live area</li><li>rail, three columns</li><li>text, eight columns</li><li>48 pt at the spine</li></ol>
```

The words are ED's (the finding's six); the order is mine, from the sheet's outer edge in to the fold, so the numbers run left to right across the verso.

**Where each marker sits,** as a share of the kit's 1656 by 1080 px drawing, so it holds at every width:
1. The bleed: on the left edge, halfway down (x 6 of 1656). The 9 pt band is 5 px wide at 1440 px, so the marker stands on it.
2. The outside margin: between the trim and the first column (x 52), a quarter of the way down, clear of marker 1.
3. The head margin: between the trim and the top of the columns (y 36), above the verso's middle. If ED's "36 pt live area" names another measure, tell me and I move it.
4. The rail: the middle of its three columns (x 170), halfway down.
5. The text: the middle of the other columns (x 514), halfway down.
6. The spine: on the fold (x 828), halfway down.
The recto mirrors the verso and takes no markers.

**The markers' look, the anatomy's:** `.sx-pw { position: relative }`; `.sx-pn { list-style: none; margin: 0; padding: 0 }`; `.sx-pn li { position: absolute; z-index: 1; display: flex; align-items: center; justify-content: center; width: 20px; height: 20px; margin: -10px 0 0 -10px; border-radius: 50%; background: var(--oa-color-text-primary); color: var(--oa-color-surface); box-shadow: 0 0 0 2px var(--oa-color-surface); font: 700 .8125rem/1 var(--oa-font-family-reading) }`. A Charcoal disc with a Newsprint numeral and a 2 px Newsprint ring, so it reads over the gray columns and the lines.

**The key, in the caption style, under the drawing:** `.sx-pk { list-style: none; counter-reset: pk; margin: 16px 0 0; padding: 0; display: grid; gap: 8px 24px; grid-template-columns: repeat(auto-fit, minmax(13rem, 1fr)) }`; `.sx-pk li { counter-increment: pk; position: relative; min-height: 22px; padding-left: 30px; font: var(--oa-type-caption) }`; each row's number as a marker of the same look at its left (`top: 1px; left: 0`, no ring), written as text in a span as the anatomy plates write it, so a screen reader hears "1, 9 pt bleed". Three columns of two at 1440 px, one column at 390 px.

**Seen in the second trial at 1440 px:** the six markers stand clear of one another on the bleed edge, the outside margin, the head margin, the rail, the text and the fold, and the key sets as three columns of two.

**390 px.** The drawing is 318 px wide and 207 px tall there. The markers keep their 20 px and stand 32 px apart or more along the middle; marker 3 rises 3 px above the frame's top edge. Seen so in the second trial.

**The plate's alt and caption** stay as they are unless ED changes them; the key is live text.

### Spec 9. Chapter 06's opener (FE2-12). Ready by the 02:29 UTC reading

For ED (`stage_a_systems_ch06.py`; the words are already in the generator as I write).
- The three labels hold one line each: add `white-space: nowrap` to `.k`. Measured in version 21's build at 1440 px: each column is 220 px and "INTER TIGHT 800 · DISPLAY" is 197 px wide.
- The display sample, "Who sets your rate?", keeps the `h3` style and `text-wrap: balance`. In a 220 px column it sets as two lines of near equal length, "Who sets" over "your rate?". Leave its measure alone: no `max-width` and no forced break.
- The gray lines keep the caption style and the secondary ink. With the weights in them the middle one runs three lines at 1440 px; the subgrid already holds the three gray lines on one top edge.
- Nothing else moves: the 2 px rule over each column, the 12 px under each label, the 32 px between columns, one column under 40rem of plate.
- What I look at when resumed: that no label reaches the next column between 40rem and 44rem of plate width, and the three samples' first baselines.

### Spec 10. The rail's foot label (FE10-14). Ready by the 02:29 UTC reading

For ES (`guide-shell.css`, lines 130 to 146 and the forced-colors block).
- **Seat.** The label's own box is the rail's foot, flush on the rail's bottom edge, and nothing draws under it. Today the rail keeps 48 px of bottom padding (`nav.rail` at line 131 outranks `.rail { padding-bottom: 0 }` at line 138), and a sticky box stops at that padding, which is why two entries show under the label. Make the zero win: write line 138 as `nav.rail { padding-bottom: 0 }`. The label's box then ends at the rail's foot, at y 901 on a 1440 by 900 px window.
- **The box.** `.rail-more { padding: var(--oa-space-300) var(--oa-space-150) var(--oa-space-200) calc(var(--oa-space-150) + var(--oa-border-width-bar)) }`: the top padding falls from 40 to 24 px as the finding gives it, and the words move 4 px right, onto the left edge of the chapter numbers above them (x 80 at 1440 px). The box is 61 px tall where it is 77.
- **The fade.** `background: linear-gradient(to bottom, transparent, var(--oa-color-surface-newsprint) var(--oa-space-300))`: the fade takes the top 24 px and the words stand on solid Newsprint. Today the fade ends at 60 percent of the box, so the tops of the words sit on a ground that is not yet solid.
- Type, ink, the sticky seat, the opacity change and `pointer-events: none` stay as they are.
- **Forced colors.** `.rail-more { background: Canvas; color: CanvasText; border-top: 1px solid CanvasText; padding-top: var(--oa-space-100) }`: a bar with a line over it, 8 px above the words, in place of a tall empty box.
- **Text enlarged alone.** `.rail a .t { overflow-wrap: anywhere }`, as the finding gives it.
- Measured in the second trial at 1440 by 900 px: the label's box ran from y 840 to y 901, the rail's own foot, with no entry under it, and its words stood on the chapter numbers' left edge.

## The board

Written in turn 2, part A. Four files are mine: the script `work/build/scripts/apply/apply1_board_build.py`, its picture taker `work/build/scripts/apply/apply1_board_shots.cjs`, the manifest `work/boards/apply-1/board-manifest.json` (the cards, their words, each picture's target on the guide's page) and `work/boards/apply-1/board-shots.json` (what the picture taker wrote). The script is in the form of the fresh-eyes board's and takes its frame, picture rows and browser check by import.

**How it runs,** from the project folder:
- `python3 -I work/build/scripts/apply/apply1_board_build.py` builds the page.
- `... --shoot before` takes today's pictures from version 21's build (`S/build0/guide.html`).
- `... --shoot after --page <the build of record> --label "<how the board names it>"` takes the built pictures, with the loading aid on and a wait until it has finished (Engineer S's contract C4). `--only <view or card>` takes some again. Each shot starts with the window and the rail at their tops and the pointer off every control, so a picture shows the page as it loads.
- `... --check` runs the board's own check (axe at 1440, 390 and 360 px in both themes, sideways scroll, links, pictures). Not run in part A.
- Each run with a browser asks the gate first and stops on WAIT.

**What the main session supplies:** `work/boards/apply-1/board-data.json`, written by its own script and read at each build. The board takes panel 1's titles, asking lines and reply line from `decisions` (my manifest adds the pictures and the words that changed), panel 3's table from `nearest_form`, panel 4 from `moved` and `not_made`, panel 5 from `bytes`, and panel 6 from `tested` and `not_tested`, which show one line each until the close. Panel 4 groups the 53 rows by where each goes, read from each row's status and then its fix and its reason: Apply 2 (8), Apply 3 (2), chat 17 (8), chat 18 (1), Phase 5 (5), for Dustin's eye on this board (8), open with no chat named yet (14), and made or closed since it was flagged (7).

**What the script reads by itself:** the editor's notes for the list of short titles, word for word, and the measures file for B37's own rows and for what the shorter descriptions returned.

**Pictures.** Each is taken at two device pixels a CSS pixel and shown at half its pixels, as the data visualization lead's are; long plates are taken at one. Mine are WebP at quality 92, named `20261210_<View>-<Before|After>-<width>.webp`. Each pair stands side by side, each figure at its picture's width; two that pass the column stand reduced and say by how much.
**Turn 3, part one: what changed on the board.**

- **The top (S9).** Under the opening paragraph each thing Dustin decides stands as one linked line: the question that opens its asking line in the data file, linked to its card. Four lines today. Each link's row is 44 px tall where the question holds one line.
- **Panel 1, four cards.** The script reads the count from the data file, so the opening paragraph, the panel's first line and the reply's label all say four. The new card, `r1815`, prints the rule's two pairs of words in one table (the item's `today` and `proposed`, then each pair in `more`) and two new pictures side by side at true size: the search alone in the masthead at 1440 px (`Find-Bar`, 383 px wide) and in the phone menu at 390 px (`Find-Menu`, 349 px wide). Both are from the build of record and are retaken in part two.
- **The list of short titles (S9).** The house rule's words from the data file (`h12`) stand in a quotation over the list. The list's fifteen numbered rows print as two tables under two headings, "Rows 1 to 5, 7 and 8: the seven the studio recommends changing" and "Rows 6 and 9 to 15: the eight that would stay as they are". Each row keeps its number and the editor's words. The manifest names the seven rows (`split` on the card `titles`); if the editor's table loses a number, the list prints whole.
- **Captions (S9).** Each of the 79 views carries one phrase of what to look for (`look` in the manifest), printed after the picture's label on both pictures of a pair.
- **Descriptions.** All 146 pictures now have one. The editor's eleven pairs went in word for word from its notes. I wrote the other seven pairs from the two pictures and from the builds' text diff: `Ch14-Choose-A-Chart`, `Ch19-Matrix`, `Ch19-Devices`, `Ch19-Results`, `Ch11-Tracker`, `Ch26-Version` and `Ch26-Search-Examples`.
- **The editor's rows for the board's words.** Seventeen placed, each by a script that first counted today's words once in its file: rows 1, 2, 3, 6, 11, 29, 30 and 31 in the board's script, and rows 5 and 12 to 19 in the manifest. Rows 20, 25, 26 and 27 describe pictures that wait for a retake, and go in with part two. Two rows differ from the editor's words, each for a fact:
  - Row 2. The editor's sentence tells a reader to scroll a wide pair sideways. This board's pairs wrap: I looked at 390 px, and today's picture stands first with the built one under it. The paragraph says that in its place: "On a narrow screen today's picture comes first and the built one stands under it."
  - Rows 2 and 3 say "four" where the editor wrote "three", since panel 1 now holds four items.
- **The fold's label.** "Each page at full length" stands in the manifest's four places where the old words stood. The pictures of the fold still show the old label until part two's retake.
- **Panel 4.** The data file gives 57 rows, and the board groups them as before: Apply 2 (8), Apply 3 (2), chat 17 (8), chat 18 (1), Phase 5 (5), for Dustin's eye on this board (9), open with no chat named yet (17), made or closed since it was flagged (7). My own two rows changed status in this file in turn 3 and will read so at the data script's next run.
- **New fields the script reads.** In the manifest: `look` on a view, `together` on a card (its built pictures stand in one row) and `split` on the card `titles`. In the data file: `more` and `h12` on an item.
**Turn 3, part two: what changed on the board.**

- **The retake.** One run took all 69 built pictures from `S/a1/build2/guide.html` (the strict build of 05:33 UTC, 15,419,889 bytes), with none missed. The phone menu's search took in the full run. Against the pictures of the 03:59 UTC build, 31 changed and 38 are the same to the byte, by `git diff --stat` on the pictures' folder.
- **Three new pictures.** The cover's foot at 1280 px, today and as built, shows the smaller B (the front card). The search field with focus in it at 1440 px shows the ring on four sides (the search card).
- **The editor's rows 20, 25, 26 and 27.** Each went in after its new words were seen in the retaken picture: Rule 26.4's fifth row, Rule 24.1's key, the no-match line and the opener's two lead lines.
- **Descriptions.** Nine changed with their pictures: the cover's first screen at 1440 and 1728 px and its foot at 1440 px, the opener as it opens, the device scripts, "What a piece of ours holds", the table of marks at 390 px, "Skip this specimen" and the opener's two answer lines. I read every other changed picture against its description, and each still holds.
- **M4, the rulings as made.** The front card's second paragraph says the cover changed, with the measures as built: 79 px of B on a 1440 by 900 px first screen, 247 px at 1728 by 1117 px, and a smaller B from 1024 to 1439 px wide. The search card's second paragraph says the creative director accepts the label left of its field and the masthead at 101 px, points to item 3 of panel 1 for the clause in Rule 18.15, and gives the field's 8 px. No card says "rules on this point" any more.
- **Counts on the page.** 149 pictures: 56 of today's page, 69 of the build of record and 24 of the data visualization lead's.

## The look

Written in turn 2, part B, from the build of record: `S/a1/build1/guide.html`, the strict build of 03:59 UTC, 15,419,049 bytes. I looked at each drawing at 1440 and 390 px in the pictures the board's own picture taker made (the loading aid on, and a wait until it had finished), and at 1024, 1280 and 1728 px where a line below says so. Sizes come from the page, read by script with each picture.

### What stands as specified

| Spec | As built | Measured |
|---|---|---|
| 1. The size switch | The legend and the radio pair on a row of their own, the chosen face with its check, bold word and 2 px edge | Head 86 px at 1440 px and 133 px at 390 px with the switch showing, as the trial measured. No plate shows its switch at 1440, 1024, 390 or 360 px on this page (Engineer S's count, 0 of 124), so I showed one by script |
| 2. The check mark and the three shapes | The Selected check on every correct label, with round ends where the machine's font drew square ones. Rule 05.7's boxed triangles and squares draw as SVG | The check's box is 16 px. The shapes draw sharp in color and in the grayscale row |
| 3. Find a rule | Label left of a 272 px field in the masthead; the White panel with the status line, results by chapter, a token's name under a rule it matched, and the hint as its last line. In the phone menu the label stands above the field and the results run in the flow | Panel 480 px wide. "focus" finds 5 rules. The no-match line reads as the finding gives it |
| 4. The cover's ampersand B | B stands on the rule that opens Contents, a quarter of its height under it, beak whole | At 1440 by 900 px none of it shows on the first screen. At 1728 by 1117 px its top 207 px shows. At 390 px it does not draw |
| 5. Chapter 26's opener | Five labeled fields with the 16 px chevron, the answer under them with its bar, swatch and Copy | 270 px tall at 1440 px as it opens, 527 px at 390 px |
| 6. The fold and "Skip to the failure case" | The control first in the plate, each frame cut to its first screen with an open foot, "first screen," in each label, the editor's line when open, the link after the plate's label | Rule 20.6's plate: 9,857 px today, 2,553 px closed, 9,972 px open. Chapter 21's home plate: 7,916 px today, 2,178 px closed |
| 7. "What a piece of ours holds" and the opener's pair | The table in three columns with each line of ours in the quotation face; stacked with its two labels at 390 px. The pair side by side over the locked lines, stacked at 390 px | The opener stands 911 px at 1440 px and 1,125 px at 390 px, as the trial measured |
| 8. Rule 24.1's labels | Six markers over the kit's drawing and the key under it, three columns of two at 1440 px and one column at 390 px | The markers stand clear of one another at both widths |
| 9. Chapter 06's opener | Three labels of one line each, "Who sets" over "your rate?", the weights in the gray lines | 340 px tall at 1440 px, 3 px over today |
| 10. The rail's foot label | "More below" on the rail's foot with nothing under it | Its box ends on the window's foot at 1440 by 900 px |

### Fixes

Five, in order of what a reader would notice first. None is a Must for the board: each can land before or after Dustin reads it, and the board's pictures need retaking only for the plate it touches.

| # | Owner | Where | What I see | The fix, as a measure | Must for the board? |
|---|---|---|---|---|---|
| L1 | EC, with ED's words | Rule 26.4's rows, the fifth worked row, "The ask on Newsprint" (FE6-28) | Its value is three sentences in a column 203 px wide at 1440 px, so the row runs fifteen lines where each of the other four runs four | Keep the row to the other rows' form: the three names with `--oa-type-ask`, the ratio and the size, about 30 words and five lines. Move the hover sentence and the focus sentence to the rule's lines for builders. The shell's row grid stays as it is | No |
| L2 | EC | Chapter 11, "Drawing the marks", where the table stacks (a plate 40rem wide or less: 1024, 390 and 360 px) | The mark's name keeps the width of its old column, so "You can take part now" breaks after "part" with half the line free | When stacked, the name's cell takes the plate's whole width (`display: block; width: 100%`), so every name sets on one line at 390 px | No |
| L3 | ES | "Skip this specimen", when it takes focus | The link's box runs the plate's whole width, 867 px at 1440 px, so the focus ring draws a long empty bar around three words | The link keeps its own row and hugs its words: `width: fit-content` (or `justify-self: start`) on `.skip-spec`, ring and offset unchanged | No |
| L4 | ED, in `guide_editor_ch02.py` (EC and ES hold no file here) | "What a piece of ours holds", column 2 and one source line | A rule's name breaks between the word and its number: "Rule" ends a line and "23.7" starts the next, twice in the fifth row at 1440 px | `white-space: nowrap` on each rule link in the plate (`.ed .holds a`) | No |
| L5 | EC, with one word from ED | Chapter 26's opener, the Emphasis field | The option "Emphasis red" is 108 px wide and the field holds 92 px at 1440 px and 98 px at 360 px, so the closed field reads "Emphasis…" | A shorter option word under the label "Emphasis", such as "Red", if ED signs it. Leave Spec 5's padding and chevron as they are. If no word serves, the ellipsis stays, since the open list and the answer both print the name whole | No |

### Answers to what was waiting for my eye

- **Q-EC3, chapter 11's table of marks: I accept the nearest form.** The names stay whole, and from 80em the plate takes the room to its left as Rule 26.7's table does. Seen at 1440 and 1280 px on Engineer C's scratch build of 03:55 UTC and again on the build of record: four columns with no sideways scroll, the plate's label on the page margin, the rail hidden while the plate covers it. The plate stands 1,799 px tall at 1440 px, where it stands 1,871 px today. Keep `breakout`. L2 is the one fix.
- **Q-EC7, what the opener does beyond Spec 5: I accept all of it.** (1) A choice that holds two to four tokens gives one line a token, each with its own Copy, under the one bar: seen for Prussian, State, Warning (two lines) and in Engineer C's own picture for an error on Newsprint (four). The lines sit 52 px apart with 8 px between the buttons, which reads as one list. (2) The no-token line stands alone in the answer with no swatch and no Copy, as specified. (3) "Emphasis red" is L5. (4) Holding the swatch, the color's name and the ratio on one line is right, and better than my spec, which held the first two.
- **The four routes, two by two from 90em: accepted.** Each pair shares one head height (236 px for the first pair, 177 px for the second, on Engineer C's scratch build), the two step lists of a pair end on one line, and 80 px parts the pairs. Four columns would set a step on a line of about 210 px. The line of routes as links stays at every width, which now serves, since the second pair starts under the first screen.
- **Chapter 01's two plates** stand after the opener and before the rule index, so the index starts two plates lower than today. From 90em the side list "In this chapter" still serves. I accept it; the creative director may want the index first under 90em.

### Three design points for the creative director, shown on the board

1. **The cover at 1440 by 900 px shows none of ampersand B.** The first screen is type on Newsprint, as today. B's frame starts 9 px under the fold and B arrives with the first scroll, standing on the Contents rule. A window 1,000 px tall or more shows its top. The board sets the 1440 by 900 px and 1728 by 1117 px first screens and the cover's foot side by side (card "The front pages").
2. **The search's label stands left of its field in the masthead,** where Rule 18.15's words say above. It is visible at all times, and the phone menu's copy sets it above. A label above would add a line to a sticky bar on every screen.
3. **The masthead stands 101 px tall at every width from 64em.** Measured on both builds: 101 px at 1024 and 1440 px before and after; at 1728 px, 65 px today and 101 px as built, since the search holds the first row and the part links take the second.

## Requests

- **For the main session, B15 (the cover).** Spec 4 leaves the board's sketch in three measures, and the board's B15 card should say so beside the built picture. (1) B is cut by the rule that opens Contents, 104 px under the cover's foot, since the cover's own foot is an unmarked line. (2) 32 percent of its ink is outside the frame, where the sketch had 37.1; both are inside Rule 04.8's 25 to 40. (3) On a 1440 by 900 px first screen none of B shows, where the report's table gave 78 px; B arrives with the first scroll. Show Dustin the cover's foot with the Contents rule in the picture, as well as the first screen.
- **For the main session, B15.** B draws from 90em (1440 px) up and at no narrower width, since the paragraph and B need 1,081 px of column. A reader at 1280 or 1366 px sees today's cover with the new sentence. See the row under "Not made".
- **For the main session and ES, B33.** With the search in the first row, the part links take the second row at every width from 64em, so the masthead stands 101 px on windows wider than about 1530 px, where it stands 64 px today. At 1440 px nothing changes. ES, please confirm the width where today's bar turns to one row, and widen `--head-floor`.
- **For AL.** (1) In the masthead the label "Find a rule" stands left of its field; Rule 18.15's words say above. It stays visible at all times, which is the rule's stated reason, and the menu's copy sets it above. Please rule. (2) R3, item 6, expects Rule 05.7's shapes in CanvasText under forced colors. The plate's stage sets `forced-color-adjust: none` today (AX-S6), so the plate keeps its own colors there and the shapes keep their label colors.
- **For ED, words I drafted in passing, yours to sign or replace.** The fold's line: "Each frame below now runs to the foot of its page. Close this row to see the first screens again." (R12 offers another). The two words in each row's label while the fold is closed: "first screen,". One line above the opener's pair in chapter 02. The search's status line for one match: "1 rule matches “hinge”."
- **For EC, Spec 8.** Tell me if "36 pt live area" names a measure other than the head margin, and I move marker 3.
- **For ED and EC, Rule 24.1's labels.** The kit's drawing shades three columns for the rail and nine beside them, and the finding's label reads "text, eight columns". Please read the label against Rule 24.1's own table before it prints; I drew the marker on the nine shaded columns.
- **For my next turn.** I need the built page to look at each of the ten at 1440 and 390 px. For Spec 1, a plate whose switch shows: none showed at 1440 or 390 px in version 21's build when I looked, so tell me a width where one does, or I will unhide one by script and say so.

## Routine calls

- D5-xxx | The size switch takes a row of its own in the plate's head, with its legend printed | Rule 18.3's failure plate faults a choice that nothing names, and a row of its own leaves row one the same on a plate with a switch and a plate without
- D5-xxx | The switch's legend and the search's hint take the caption style in the secondary ink | They sit with the size line and the scroll hint, so the plate's label stays the strongest line of the head
- D5-xxx | The face not chosen draws no check box, as Rule 18.3's row form draws it | Holding the check's place left 32 px empty at the left of the face and its words off center, seen in the trial
- D5-xxx | The check mark is the utility icon Selected check, drawn as CSS masks from its 16 px and 24 px masters | It is a drawing the guide already owns, and 437 labels and 127 switches gain no markup
- D5-xxx | Rule 05.7's shapes are inline SVG, an 8 by 7 px triangle and a 7 px square | R3 says the SVG route needs no guard for print or a contrast theme; the square is a pixel smaller so it weighs the same as the triangle
- D5-xxx | In the masthead the search's label stands left of its field and its hint moves into the results panel | The first row is 44 px tall; a label above and a hint under would add two lines to a sticky bar on every screen
- D5-xxx | The results panel is White with a 1 px edge and no shadow | The field's ground is White on Newsprint, so the panel and the field read as one object, and the guide draws no shadows
- D5-xxx | Results group under a chapter's label in plain text, each rule a row 44 px tall | The finding asks for rules under their chapter; R4 allows no headings in the banner
- D5-xxx | The cover's B stands on the rule that opens Contents, with a quarter of its height under it | A crop needs a drawn edge, and that rule is the first one under the cover; a quarter of 26rem is `--oa-space-1300`, the space between the two sections
- D5-xxx | B's cut sits at y 75.7 of the master, 32 percent of its ink outside | It leaves 34 px of the beak's join inside where the sketch's cut left about 17 px, and stays inside Rule 04.8's range
- D5-xxx | B draws from 90em only, and not in print | Under 90em the column cannot hold the paragraph, one line of clear space and B; on paper Contents starts a new page and the rule is gone
- D5-xxx | A cropped frame draws no line along its cut, and each row's label says "first screen," while the fold is closed | An open foot reads as a page that goes on; the words keep the cut from being the only sign; a fade or a torn edge would be a new device
- D5-xxx | Chapter 26's five boxes become five labeled fields with the guide's own 16 px chevron | R11 asks for a visible label over a 44 px select; a field inside a box would draw two edges around one value
- D5-xxx | Rule 24.1's labels are six numbered markers over the kit's drawing and a key under it | The drawing is a kit view this chat does not change, and the numbered marker with a key is the guide's own device for naming parts (chapter 18's anatomy plates); words set on the drawing would collide at 390 px
- D5-xxx | The pair in chapter 02's opener sets its two boxes side by side with no hinge divider and no underlines | The opener has to stay near one screen, and it carries no legend for the dotted and solid underlines
- D5-xxx | The rail drops its 48 px of bottom padding so the label's box is its foot, and the label's words move 4 px right | A sticky box stops at its parent's padding, which is what let two entries show under the label; the words then stand on the chapter numbers' edge
- D5-xxx | The board's pictures are WebP at quality 92, taken at two device pixels a CSS pixel and shown at half their pixels; long plates are taken at one | The data visualization lead's pictures set the two-pixel form, and 120 PNG files at that size would weigh about four times as much
- D5-xxx | Each shot starts with the window and the rail at their tops and the pointer off every control | The first run showed the rail scrolled to chapter 06 and a link underlined by the pointer on both builds, which no reader meets at load
- D5-xxx | The size switch on the board is one shown by script, and its caption says so | No plate shows its switch at 1440, 1024, 390 or 360 px on this page
- D5-xxx | Chart S09's four pictures are not placed | B17 named it in error and its spec did not change, so before and after are one picture
- D5-xxx | Panel 4 groups the rows by each row's own status, then its fix and its reason, with a group for rows that name no chat | The brief's five places do not cover the rows marked for Dustin's eye, for chat 18 or with no chat named
- D5-xxx | B37's bytes on the board count the six measured rows that open with its code, 10,398 bytes | A seventh row names B37 beside three other changes, so its 240 bytes are not B37's alone
- D5-xxx | The table of marks' picture at 1440 px takes the page from its left margin | The built plate reaches over the rail's place, and a picture of the column alone cut it in half
- D5-xxx | M2's space under the links comes from the gap between the cover and Contents, 104 to 64 px from 90em, and the cover keeps its bottom padding | Taken from the padding, the links stand 6 px above the foot of a window taller than the cover, measured at 1728 by 1117 and 1920 by 1080 px
- D5-xxx | M2's two measures sit on the spacing scale, 38 and 124 px where the review gives 40 and 123 | The scale holds no step of 18 px or 63 px, and its values show 79 px of B where the review asks for 78
- D5-xxx | S1's shift is 2.317rem, 37 px, where the review gives 38 | The master's box ends 37 px past the ink that stays above the cut; a count of pixels at eight sizes puts the ink's end on the rule's end
- D5-xxx | The smaller B keeps the built gap and spacing from 64em to 89.99em | M2 rules from 90em, and with nothing moved B's top stands 77 px under the paragraph
- D5-xxx | The board's top lists each ask as the question that opens its asking line, linked to its card | The creative director's S9; the question is the main session's own sentence, so the top and the card say the same thing
- D5-xxx | The list of short titles prints as two tables, each under a heading that gives its rows' numbers | S9; each row keeps its number and the editor's words, and the manifest names the seven rows that would change
- D5-xxx | Every picture's caption carries one phrase of what to look for, the same phrase on both pictures of a pair | S9 counts 46 captions that only name a plate; a phrase on every view keeps one caption form across the board
- D5-xxx | The editor's row 2 goes in without its sentence on scrolling a pair sideways; the board says a narrow screen sets today's picture first and the built one under it | This board's pairs wrap, today's first; the row style the editor read is in the frame's style sheet, and this board does not use it
- D5-xxx | The editor's rows 2 and 3 print the count of asks from the data file, four today | Panel 1 holds four items since the main session's message, and the rows were written for three
- D5-xxx | Rule 18.15's card shows two new pictures, the search alone in the masthead and in the phone menu, side by side at true size | The masthead's strip is 1,440 px wide and cannot stand beside the menu's picture, and the question is where the label stands

## Not made

| Code | Source | Where | What is wrong | Suggested fix | Why not made | Status |
|---|---|---|---|---|---|---|
| DD-A1-1 | FE1-11, B15 | The cover, 1024 to 1439 px wide | No cropped B draws there. The column cannot hold the paragraph, one line of clear space and a 26rem B | A smaller B, 15.5rem tall, under the paragraph and standing on the Contents rule, as the creative director's S2 sketches it | Nobody had drawn it when the cover was built. I drew it in turn 3 at 1024, 1100, 1280, 1366 and 1439 px, and its spec stands under Spec 4 | Made in this chat: Engineer S built it, and I saw it on the build of 05:33 UTC at 1024, 1280 and 1366 px |
| DD-A1-2 | FE1-11, B15 | The cover's first screen, 1440 by 900 px | None of B shows before the first scroll (the sketch showed 78 px) | From 90em the Contents rule comes up 88 px, as the creative director's M2 rules, and 79 px of B show | In turn 2 I held the built spacing and left B where the rule stood. The creative director ruled that the cover changes, and the spec stands under Spec 4 | Made in this chat: Engineer S built it, and I measured 79 px of B on a 1440 by 900 px first screen of the build of 05:33 UTC |

## Tested

All in headless Chromium in this container, by adding style and markup to version 21's build in the browser (`a1/DD/proto1.js`, `proto2.js`, `proto3.js` and `probe20.js` in scratch). No project file was changed, and nothing below is a test of built work. Each trial drew my own markup, so it proves the measures and the look, and proves nothing about an engineer's build.

- Spec 1, the amended form: a fieldset with a floated legend in the head of `s-01-1-correct`, taken out of the shell's own show and hide, at 1440 px (head 86 px) and at 390 px (head 133 px).
- Spec 2: the 16 px mask in "Correct application" at 1440 px, at two device pixels per CSS pixel. The three SVG shapes at 8 px on `s-05-7-correct`.
- Spec 3: the masthead's copy, empty, at 1440 px, with the part links in today's place; with an open panel of invented results at 1440, 1024 and 1728 px (in that first run a rule of mine, which the spec does not carry, set the part links at the left); the menu's copy at 390 px, empty and with six results.
- Spec 4: the cover at 1440 by 900 px, measured (the figures in the spec), and its foot seen at 1440 and 1728 px. The ink share and the one-piece test by `a1/DD/ampfrac.py`, on a raster of the master's own path at 20 px a unit: 33.1 percent outside at y 75 and 32.0 at y 76; two pieces inside for any cut above y 67.29.
- Spec 5: the five fields and the answer's row on `s-26-opener` at 1440 and 390 px, with one option in each select.
- Spec 6: the control, the crop, the open foot, the two words in each label and the skip link on `s-20-6-correct`, closed, at 1440 px and at 390 px (the first stacked phone frame, with the link on a line of its own under the label). Today's plate measured first.
- Spec 7, part (b): the pair in `s-02-opener` at 1440 px, and the plate's height at 390 px.
- Spec 8: the six markers and the key on `s-24-1-correct` at 1440 px and at 390 px, where the markers stay clear of one another and the key sets in one column.
- Spec 9: the width of today's three labels and columns at 1440 px.
- Spec 10: the label's box on the rail's foot at 1440 by 900 px.

**Turn 2.**

- The board's script: built 14 times as it grew; the last build's own text check reports 0 dashes, 0 filler words in the board's own lines, 0 straight apostrophes, every picture with an alt and its size, no heading skip, no duplicate id and no unresolved link.
- The picture taker on both builds: 55 pictures of version 21's build and 65 of the build of record, each read back from its file for its size. Three targets failed on the first run of each side and were fixed and retaken (the token table's row, Rule 26.5's Fonts row, the opener's select ids, Rule 26.4's fifth row).
- My own look at the board's page at 1440, 390 and 360 px in one browser: 144 pictures loaded, and the page is no wider than the window at any of the three.
- "The look": every drawing of the ten specs seen on the build of record at 1440 and 390 px, with the measures the table gives. The table of marks also at 1024 and 1280 px, and Where to start at 1024 px, on Engineer C's scratch build of 03:55 UTC.
- The word lists on the board: each "today" and "now" pulled by script from the two builds' own markup, then read against the text diff tool's result (`apply_text_diff.py`, 599 changed units).

**Turn 3, part one.**

- The cover, by injection over the build of record with the loading aid on (`a1/DD/m2/proto4.cjs`, `proto5.cjs` and `proto6.cjs` in scratch; no project file changed): the built form at five sizes; the creative director's figures with the space taken from the cover's bottom padding at six sizes, and that form on the two nearest tokens at three; the space taken from the gap at six sizes; and the block in Spec 4's amendment, as one style, at eight sizes (1440 by 900, 1440 by 800, 1728 by 1117, 1024 by 768, 1280 by 800, 1366 by 768, 1439 by 900 and 1100 by 800 px). Measured each time: the paragraph, the links, the rule, B's frame, what shows on the first screen and sideways scroll. Every figure in the amendment's tables is one of these measures.
- The ink's right end against the rule's right end: counted on the pictures of the last run at all eight sizes. They meet to the pixel at each.
- Seen by eye in the trial's pictures: the first screen and the cover's foot at 1440 by 900 px in both forms; the first screen at 1728 by 1117 px in both forms; the smaller B on the rule at 1024, 1280, 1366 and 1439 px.
- The manifest's changes: one script (`a1/DD/t3/t3_manifest.py` in scratch) placed nine of the editor's rows after counting each row's old words once, changed the fold's label in four places, set 36 descriptions and 79 phrases, and added the card `r1815`. It reported no view without a phrase and no picture without a description.
- The board's script: each of eight rows placed by an exact replacement that first counted its old words once.
- The board, built three times in this part; the last build's own text check reports 0 dashes, 0 filler words in the board's own lines, 0 straight apostrophes, every picture with a description of 12 characters or more and its size, no heading skip, no duplicate id, no unresolved link and no labeled gap.
- The two tables of short titles, read back from the built page: rows 1, 2, 3, 4, 5, 7 and 8 in the first and rows 6 and 9 to 15 in the second.
- My own look at the board's page at 1440, 390 and 360 px in one browser, before the last change to the linked lines' height: 146 pictures loaded, none broken, and the page no wider than the window at any of the three. At 390 px a pair's two pictures stand one over the other, today's first. Seen by eye: the top with its four linked lines at 390 px, Rule 18.15's card at 1440 px, the first table of short titles at 390 px and a stacked pair at 390 px.
- The two new pictures of the search, taken from the build of record and seen side by side.

**Turn 3, part two.**

- The cover and the masthead as built, on the build of 05:33 UTC with the loading aid on (`a1/DD/p2/look1.cjs` in scratch): the cover measured at 1440 by 900, 1728 by 1117, 1366 by 768, 1024 by 768, 1440 by 800 and 1280 by 800 px, with a count of pixels for the ink's right end at each; the search field with keyboard focus at 1440 and 1024 px, with a count of the ring's pixels on its four sides. Seen by eye: the cover's first screen and foot at 1440 by 900 px, its first screen at 1728 by 1117 px, its foot at 1024 px and at 1280 px, and the focused field at 1440 and 1024 px. At 1366 px I measured the cover and did not view its picture.
- The retake: 69 built pictures and 3 of today's cover foot, each written and none missed.
- Seen by eye among the retaken pictures: the no-match panel, the focused field, "Skip this specimen", the folds closed at 1440 and 390 px and open at 1440 px, chapter 21's fold, Rule 26.4's rows, the table of marks at 390 px, Rule 24.1's drawing at 1440 and 390 px, "What a piece of ours holds" at 1440 and 390 px, the device scripts' first four lists, the opener at 1440 px as it opens and after a choice, the opener at 390 px in three states, the token table's row and status line after Copy, the token table's search field, Rule 26.8's plate, the colophon and the search's results.
- The new words in the built page, by a count of each string in the build's file: the no-match line, "Change a step to see another.", "Each page at full length" (eight places, and the old label in none), the key's three labels and "Six things a reader can use."
- The manifest's changes (`a1/DD/p2/p2_manifest.py` in scratch): four editor's rows and two rulings placed, each after counting its old words once; nine descriptions set; no line left that says the creative director rules on a point.
- The board's own check, once, on the build that stands: axe 0 violations at 1440, 390 and 360 px in the light and the dark theme; sideways scroll 0; 29 in-page links, 0 unresolved; 149 pictures, 0 not loaded and 0 drawn off their stated size. The text check passes on the same build.
- My own look at the board after the check, at 1440 and 390 px: the front card with its new paragraph and the cover's pairs, the search card with its new paragraph, and Rule 18.15's card at 390 px with its two pictures one over the other. Each linked line at the top is 44 px tall at 1440 px and 44 or 68 px at 390 px.

## Not tested

- Any spec as built. The main session resumes me for that.
- Spec 7, part (a), the new table plate: written from `BASE`'s table style and the brand lines table, and not tried.
- Spec 2's shapes at 10 px, and the two masks' three guards.
- Spec 3: no match; a rule matched by a token's name; the panel's own scroll; the search hidden until the script is ready.
- Spec 5: a select with more than one option, the no-token line, and Copy's status line.
- Spec 6: the open state, a dark page's cut, the second and third phone frames at 390 px, and chapter 21.
- Spec 9's `nowrap` between 40rem and 44rem of plate width.
- Spec 10 in forced colors.
- Spec 1 at 360 and 320 px, and the legend's float in Firefox and Safari. A floated legend is an ordinary box by the HTML standard's rule for a rendered legend, and I saw it in Chromium alone.
- A CSS mask in Firefox and Safari; forced colors; print; text at 200 percent. The guide draws on Newsprint alone, so no dark theme applies.
- Whether a size switch shows on any plate at 1440 or 390 px: none did in version 21's build when I asked the page.

**Turn 2.**

- The board's own browser check (axe, links, pictures at their stated sizes): not run, as the main session asked.
- The board in the dark theme, and at 1024 px.
- The fixes in "The look": none is built, so none is seen.
- Forced colors, print, Firefox, Safari and 200 percent text for any of the ten drawings: the accessibility lead's second turn covers the first and the last, and no owner has the other browsers.
- The size switch as a reader would meet it: no plate shows one at these widths, so every picture of it is of one shown by script.
- The four routes and the table of marks at 1024 and 1280 px on the build of record; I saw those two widths on Engineer C's scratch build alone.
- Chapter 21's folds beyond the home page's plate, and any fold open at 390 px.
- A written description for every picture: 98 of the 144 carry one (74 of mine and the 24 chart pictures), and the other 46 name their plate and their side.

**Turn 3, part one.**

- M2, S1 and S2 as Engineer S builds them. Every measure above is of my own style added to the build of record.
- The cover's amendment in Firefox and Safari, in forced colors, in print, and with the browser's text size changed. By arithmetic the smaller B's top stays more than 33 px under the paragraph at a 20 px text size, since every measure but the links' 44 px height is in rem. I did not try it.
- The cover between the eight sizes I ran, and on a window wider than 1920 px.
- The board's own browser check (axe, links, pictures at their stated sizes). It is part two's.
- The board after the last change, which made each linked line's row 44 px tall: built and text-checked, and not seen in a browser.
- The board in the dark theme and at 1024 px.
- The seven descriptions I wrote, by a second reader. Each is from the two pictures and the text diff; the editor has not read them.
- The picture of the phone menu's search inside a full run of pictures. Taken after a wider shot in the same tab, the menu button did not answer the click within 8 seconds; taken alone it worked twice. Part two's full retake will show whether the order matters.

**Turn 3, part two.**

- The board at 1024 px, in Firefox or Safari, with a screen reader, and inside the host's real wrapper. The check runs in Chromium on a copy that carries the host's base style.
- The board's check after any later change to the data file. Its result is tied to the page as built, so the next data refresh needs one more run of `--check`.
- The 38 built pictures that came back the same to the byte: not viewed again, since nothing in them changed.
- The cover and the masthead in Firefox, Safari, forced colors and print, and with the text size changed. Engineer S's notes report its own run with the text doubled.
- The seven descriptions I wrote in part one, by a second reader.

