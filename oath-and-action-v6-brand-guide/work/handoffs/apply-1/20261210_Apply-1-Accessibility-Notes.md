# Apply 1: accessibility notes

Oath & Action Brand Guide, Edition 06. December 10, 2026. Written by AL, the accessibility lead, for ED, ES and EC. Started 02:00 UTC by the clock.

How to read a ruling: each one gives the element, its role and name, its keyboard behavior, what a screen reader hears, and what happens in forced colors. "As the finding gives it" means the finding's own markup is sound and you build it as written. Rulings land here in the order the brief asks for them. A ruling marked "draft" may still change; one without that mark is ready to build on.

## Status

- Notes file started, rulings in progress, 02:00 UTC.
- R1 to R7 written and ready to build on (ES: R1 to R5; EC: R6; ED: R7), 02:09 UTC.
- R12, the fold as crop in place, Engineer C's Q-EC1: ruled, ready to build on, 02:15 UTC.
- R8 to R11 written (ED and EC: B14's rows, the matrix, the scripts; EC: chapter 26). All twelve rulings are in, 02:21 UTC.
- **R5 corrected, ES please reread it: `content-visibility: auto` takes skipped chapters out of Chromium's accessibility tree at load (measured). The rule ships only as a loading aid, or not at all, 02:24 UTC.**
- R3's forced-colors guards measured in Chromium and confirmed; the table is under R3. ES and DD: nothing in R3 changed, 02:27 UTC.
- R13 added for ES: the menu's dialog, the rail's foot label and larger text (FE6-07, FE10-14, FE13-09 parts 2 and 3). Thirteen rulings in all, 02:28 UTC.
- **R10 settled after RL's F8, ED and EC please take its words: the Windows script names no Windows 10 theme and gains a step 7; the Chrome and iPhone steps have their final words, 02:29 UTC.**

## Rulings

Rulings follow in the order the brief asks for them, R1 to R11, with R12 written early at the main session's word and R13, the shell's three smaller repairs, after R5. Each says who builds on it.

### R12. B33's fold as "crop in place" (Engineer C's question Q-EC1). For EC, with ES's contract C2 and DD's spec.

**The decision: build form 1 on Rule 18.8's native `details` and `summary`, as contract C2 gives it. No button with `aria-expanded`, and no script.** Three reasons. The native control works from the first moment the page shows, before the shell's long script has run, and a button would sit dead until then. Its state stays true in meaning: "Show each page at full length" is collapsed while the pages are cut short and expanded while they run long. And a screen reader hears the same thing from either form, so the button would buy nothing for its script. Rule 18.8 keeps the button for a part that must sit apart from its control; here the control keeps a part of its own, the line in item 2, so the native form fits the rule.

What makes it sound, as things EC can type:

1. **Place.** The `details.plate-fold` comes before the rows of frames in the markup, so a reader meets the control first and everything it changes lies after it. Nothing above the control moves when it opens, and focus stays on the `summary`.
2. **The body is never empty.** Inside `plate-fold-body`, one line of 20 words at most says what changed and where, for example "Each page below now runs to its foot. The pictures keep their names." (ED's words to settle.) Without it a screen reader would say "expanded" and find nothing new. The line also tells a reader at high zoom, who cannot see the frames from the control, that the press worked.
3. **Key the crop on the closed state, so an older browser shows the whole page.** DD's Spec 6 has it right: `.sx-w:has(> .plate-fold:not([open])) .oa-app-frame { ... }`. A browser with no `:has()` (Firefox before 121) drops that whole rule and draws every page at full length, which is today's plate. Never the reverse (cropped by default, lifted by `:has(...[open])`): the same browser would then crop the pages for good and the full page could not be reached. Keep the crop in a rule of its own, since one selector the browser cannot read takes its whole rule with it.
4. **`overflow: clip` after `overflow: hidden`.** Write both, in that order. A box with `overflow: hidden` can still be scrolled by script or by a jump to something inside it, and a cropped frame scrolled to its middle would have no way back. `clip` allows no scroll at all.
5. **The frames stay as they are.** Each keeps `role="img"`, its alt and its inert page. Do not add, remove or change any attribute on a frame when the fold opens.

**What a screen reader hears.** In order: the group's name and description as today; then the control's words and "collapsed" with the control's role, which NVDA and JAWS say as a button and VoiceOver as a disclosure triangle; then each row's size line with "first screen," in it, its picture by its alt, and its "Open the page at true size" link. After Enter or Space on the control: "expanded", and the next thing read is the body's line. The pictures' names are the same in both states.

**The alt takes no word about the crop.** An alt names its page at one size in one theme, which is true cropped or whole. A word about a state the page cannot rewrite without script would be false half the time. The group's long description of the page also stays: it gives a listener the whole page, which is the plate's subject in both states.

**The caption takes no word either.** The cropped state must show in ways that need no color, and DD's Spec 6 gives two that I accept: the frame stands open at its foot, and each row's label gains the words "first screen," in a span that the crop's own rule hides once the fold opens. That span is the right place for the word. A screen reader reads it while the fold is closed and skips it once it is open, so the label is true in both states with no script. Hide it with `display: none`, never with a clip, so it leaves the accessibility tree when it leaves the screen.

**The control's words are ED's.** ED's repair, "Each page at full length", is the better name for a control that says its own state: "Each page at full length, collapsed" and "Each page at full length, expanded" are both true, where "Show each page at full length, expanded" asks for what has already happened. I back the repair; either form passes.

**Keyboard.** One Tab stop, the `summary`; Enter or Space opens and closes; focus stays on it. The frames hold no Tab stop in either state. The summary's row is at least 44 px tall and its chevron turns, as Rule 18.8 sets.

**Forced colors.** Where a stage follows the system, the summary's words and chevron take the text color and the system's focus ring. A picture stage keeps its own colors there, as it does today. The crop's two signs, the open foot and the row's words, need no color in either case.

**Print and reduced motion.** Print opens every fold (contract C2), so the crop lifts on paper. Open and close with no transition on the frames' height; a 16,000 px page that slides open is motion nobody asked for.

**One name on several plates.** "Show each page at full length" will repeat on each long plate of chapters 20 and 21. That is sound: each sits inside its own named group. Where one plate ever holds two folds, each names its own page, as C2 says.

**"Skip to the failure case" (FE6-13).** A plain visible link at the plate's head, as the finding gives it, on every plate that passes 3,000 px with its fold open. It lands on the failure plate's `figure` by id, and focus must move there, so the next Tab goes on from the failure plate. ES's contract C1 says the shell's hash handler already moves focus to any figure; that meets it.

**What I check when resumed.** The control by keyboard at 1440 and 390 px; Chromium's accessibility tree for the control's name, role and state closed and open; the frames' names unchanged; the cut's edge in forced colors, light and dark; a page of 200 percent text.

### R1. The size switch as Rule 18.3's radio group (FE10-15, FE13-09 part 1). For ES.

Build it as the finding gives it, on the code of Rule 18.3's own set (`work/build/guide/code/c-18-choice.html` and `.css`), with these decisions.

**Element.** In `guide_build.py`, where the `fit-switch` div stands today:

```html
<fieldset class="fit-switch" hidden><legend>Size of this specimen</legend><label class="fit-opt"><input type="radio" name="fit-FIGID" value="true" checked><span>True size</span></label><label class="fit-opt"><input type="radio" name="fit-FIGID" value="fit"><span>Fit to window</span></label></fieldset>
```

1. `FIGID` is the plate's own id (the part after `fig-`), so each plate's two radios make one group and no two plates share a `name`. Two plates with one name would merge into one group and the arrow keys would jump between plates.
2. No `role` and no `aria-label` on the fieldset. The legend names the group. Drop `aria-pressed` everywhere.
3. The legend is real text in a `<legend>`, first child of the fieldset. My ruling is that it prints, as Rule 18.3's anatomy shows it, since the rule's failure plate faults a choice that "nothing names". If DD's spec finds no room for it in the plate's head at 360 px, hide it with the shell's `.vh` class and never with `display: none` or `hidden`; the group keeps its name either way and I accept both.
4. The native radio stays in the page, drawn as the code set draws it: `position: absolute; inset: 0; width: 100%; height: 100%; margin: 0; opacity: 0` over its segment. Do not clip it to 1 px. A reader who explores by touch with VoiceOver or TalkBack then finds the radio where the segment is drawn.
5. Each segment (the `span`) is 44 px tall and all of it is the label. Keep DR-153's height.

**The checked look, with no color doing the work.** `input:checked + span` takes a check before the word, the word in bold and a 2 px edge; unchecked takes a 1 px edge. Draw the check in CSS as `::before` on the checked span, with the one shape of R3, so 124 plates gain no SVG. Remove the filled ground and the underline of today's pressed button.

**Keyboard.** Tab enters the group at the checked radio. Left, Right, Up and Down move to the other radio and check it, wrapping. The choice applies at once and focus stays on the radio. Tab leaves. One Tab stop for each switch, where today there are two. Listen for `change` on the radios in place of `click` on `.fit-btn`; `setFit` sets `checked` on the radio whose value is the mode, where it sets `aria-pressed` today.

**The focus ring.** `input:focus-visible + span` draws the shell's 2 px ring with its 2 px gap around the whole segment.

**What a screen reader hears.** On entry: "Size of this specimen, group. True size, radio button, checked, 1 of 2." After an arrow key: "Fit to window, radio button, checked, 2 of 2." Then the size line, as a polite status: "Fit to window, 62 percent of true size."

**The size line as a status (WCAG 4.1.3).** The `p.plate-size` words change when the reader chooses, and they report the result of the choice. In `offerFit`, when the shell first shows a plate's switch, set `role="status"` on that plate's `p.plate-size` from the script. Set it then, before any change, so the region exists before its words change; a role added in the same tick as the new words is often missed. No markup bytes. A plate whose switch never shows gets no role.

**State after a reload.** Firefox restores a checked radio on reload while the figure's `data-fit` starts again at `true`. At start, for each switch, read the checked radio and call `setFit(fig, value)` once, so the radio and the stage never disagree. When `offerFit` withdraws a switch and resets the plate, it checks the True size radio through `setFit` before it sets `hidden`.

**Forced colors.** Delete the rule `.fit-btn[aria-pressed="true"] { forced-color-adjust: none; background: Highlight; color: HighlightText }`. In `@media (forced-colors: active)` the segment takes `border-color: ButtonText`. The checked choice shows by its check, its bold word and its 2 px edge, and none of the three needs a color. The check follows R3's forced-colors rule. The ring takes the system's focus color.

**Print.** `.fit-switch` stays in the print rule's hidden list.

**The checks.** `guide_build.py`'s self-test reads `aria-label="Size of this specimen" hidden>` at line 4216; it must read the fieldset. If `guide_check.js` counts `aria-pressed` or `.fit-btn`, move it to the radios. A keys path for the check, in the form of `c-18-choice.keys.json`: Tab lands on `input[value="true"]` checked; ArrowRight lands on `input[value="fit"]` checked and the figure's `data-fit` is `fit`; ArrowRight again wraps to `true`; Tab leaves.

### R2. "Skip this specimen" (FE10-21). For ES.

As the finding gives it, with these decisions.

1. **Element.** `<a class="skip-spec" href="#cap-FIGID">Skip this specimen</a>`, written by the build, so it works before the long script runs. Its name is its words. No `aria-label`, no `title`.
2. **Place.** Inside the figure, last in the plate's head: after the plate's label, its size line and the size switch, and before the frame that scrolls. A listener hears which specimen it is before the offer to skip it. Tab order: the size switch, then this link, then the frame and its controls.
3. **Where it lands.** The plate's `figcaption` takes `id="cap-FIGID"` and `tabindex="-1"`. The id alone moves the reading point in Chromium and Firefox; `tabindex="-1"` makes every browser and screen reader pair move focus there, as `main` does for the first skip link. The next Tab reaches the first control after the specimen. Leave the focus ring on the caption when it lands; it shows the reader where they are (2.4.7).
4. **Showing on focus.** Hidden as `.skip:not(:focus)` hides the page's two skip links (1 px, clipped), and shown in place in the plate's head on focus, underlined, with the shell's focus ring. In place, with no `position: fixed`, so the sticky masthead never covers it (2.4.11). At 200 percent text and at 320 px it wraps inside the head.
5. **Which plates.** Any stage with more than 20 Tab stops as built. Count links with `href`, buttons, selects, text fields, `summary`, and anything with `tabindex="0"`; count the radios of one `name` as one stop; leave out anything `disabled`, `hidden`, `inert` or inside such a part. Print the list of plates and their counts in your notes, and I will count them again in the browser.
6. **A plate with no caption.** If one of the long specimens has no `figcaption`, tell me its id under "Requests" and I will rule on its landing place. Do not point the link at an empty element.
7. **What a screen reader hears.** "Skip this specimen, link." On Enter, the caption's words. In a list of links the name repeats on about 15 plates; the words alone say what the link does, as "Skip to main content" does, so 2.4.4 is met.
8. **Forced colors.** A plain link: LinkText, underlined, with the system's focus ring. Nothing in it depends on a fill.
9. **Print.** Add `.skip-spec` to the print rule's hidden list.

### R3. The check mark and Rule 05.7's shapes, as shapes the guide owns (FE13-03). For ES, with DD's spec.

The three places: `span.plate-glyph` on 437 correct plates, the bare `span[aria-hidden]` in eight `p.plate-use` labels, and `span.sx-ar` in Rule 05.7's plate (the up triangle, the down triangle and the square, single and doubled). The same check also marks the chosen radio of R1.

1. **Hidden from a screen reader, as today.** Each span keeps `aria-hidden="true"` and holds no character. The words beside it carry the meaning ("Correct application", "Use instead", "Rises a little"), and they do not change. A listener hears what they hear today.
2. **Drawn in the words' own color.** The shape takes `currentColor`, so it keeps its label's contrast on all four surfaces and in both themes, with no token of its own.
3. **Sized in em**, to the label's cap height, so it grows with the reader's text size.
4. **Either route in the finding is sound.** The inline SVG route needs nothing more for forced colors: an SVG drawn with `currentColor` follows the system's text color. The CSS route (a `mask` or a `clip-path` over a filled box) needs three guards, and without them the mark vanishes. The forced-colors lines here and in item 5 are measured: Chromium 158 with forced colors emulated, light and dark, seven ways of drawing one mark, read pixel by pixel (table under item 7):
   - **Forced colors.** The browser forces `background-color` to the page's ground, so a masked box filled with `currentColor` draws ground on ground and disappears in every contrast theme, light and dark. In `@media (forced-colors: active)` write `forced-color-adjust: none; background: CanvasText` on the shape. On the chosen radio's check in R1, write `ButtonText`. Name the system color; under `forced-color-adjust: none`, `currentColor` goes back to the author's color.
   - **Print.** Chromium drops background fills in print unless the reader turns on "Background graphics". Write `print-color-adjust: exact` (and `-webkit-print-color-adjust: exact`) on the shape, or the 437 marks leave the printed guide.
   - **No mask, no box.** Wrap the rule in `@supports (mask-image: url("")) or (-webkit-mask-image: url(""))`, so a browser with no mask draws nothing where it would draw a filled square.
5. **Never a border triangle.** Forced colors paints a transparent border in a system color, so a triangle made from borders turns into a filled square. Never a `background-image` with a fixed fill: it keeps one color and vanishes in one of the two contrast themes.
6. **Rule 05.7's plate is the proof case.** The plate teaches that direction rides on a shape and a word when color is gone. In forced colors its rows lose their fills, and the shapes must still draw in CanvasText beside their words. I will look at this plate in Desert and in Night sky when I check the built page.
7. **The failure plates' cross and the two arrows stay characters.** U+00D7 and U+2192 are in the embedded Latin files; only the check, the two triangles and the square leave.

What each way of drawing a 40 px mark did in my test (`S/a1/AL/fc/`, `scripts/fc_test.cjs`; ink pixels of 1,600, counted against the page's ground):

| Drawn as | No forced colors | Forced, light ground | Forced, dark ground |
|---|---|---|---|
| A mask over `background: currentColor`, no guard | 344 | 0, gone | 0, gone |
| The same mask with the guard (`forced-color-adjust: none; background: CanvasText`) | 344 | 346, in black | 346, in white |
| Inline SVG, `stroke="currentColor"` | 344 | 346, in black | 345, in white |
| A triangle from borders, two of them transparent | 840, a triangle | 1,600, a filled square | 1,600, a filled square |
| A gradient fill | 1,600 | 0, gone | 0, gone |
| A `background-image` SVG with a fixed dark stroke | 344 | 344, kept its own color | 0 that can be seen, dark on black |

### R4. The guide's own search, "Find a rule", by Rule 18.15's pattern (B33, FE6-04). For ES, with DD's spec and ED's words.

Build it on Rule 18.15's own set (`c-18-search.html`, `.css`, `.js`). The decisions:

**The landmark.** The real `<search>` element, with no `role` and no `aria-label`. The guide's live specimens draw their searches as named groups so the shell's landmarks stay the only ones; this is the shell's own, so it is the page's one search landmark. Two copies stand in the page, one in the masthead from 64em and one at the top of the phone menu. Only one is displayed at a time, so a screen reader meets one search landmark.

**No id twice.** The two copies need their own ids: for example `find-d`, `find-d-hint`, `find-d-status`, `find-d-list` in the masthead and `find-m`, and so on, in the menu.

**The field.** `<label for="find-d">Find a rule</label>`, visible and persistent, never a placeholder. `<input type="search" id="find-d" autocomplete="off" spellcheck="false" aria-describedby="find-d-hint">`. The hint, "Type a word, a rule number or a token name.", is a `<p id="find-d-hint">`. The field is 44 px tall. No `autofocus`. No `placeholder`.

**Not a combobox.** The results are links to rules, and they do not fill the field. So no `role="combobox"`, no `aria-expanded`, no `aria-activedescendant`, and the arrow keys keep their native meaning in the field. Rule 18.15's own Pattern row says the same.

**The status line.** `<p id="find-d-status" role="status"></p>`, in the page and empty from the start, so the region exists before its first words. One write for each update, the count and the advice together: "12 rules match “focus”." or "No rule matches “focus rng”. Check the spelling or try one word." (words as FE6-04 gives them; ED signs them). Write the results and the status together 200 ms after the last keystroke, with one timer, so a listener hears one line for a typed word, and a sighted reader never sees a count that disagrees with the list. When the field is empty the status line is empty and the list is closed.

**The results.** A list of links that follows the status line in the page's order, named with ED's words: `<ul aria-label="Rules that match">`. Each link's own words are the rule's number and title as the page prints them, "Rule 18.15 Search with a labeled field and one status line.", which stands alone in a screen reader's list of links, since the number holds the chapter. To set the rules under their chapters, as ED's words have it, nest the lists: each chapter is an item that holds its number and title as plain words and then a `<ul>` of its rules. Use no heading elements in the results: headings in the banner would enter the page's outline each time a reader types. Every match is a link in the list; if the list is capped, the status line says how many show. Each result's row is at least 44 px tall.

**Keyboard.** Tab reaches the field; type. Tab moves to Clear the search, then through the result links in order, then on. Enter on a result goes to the rule. Escape in the field, while it holds text, empties it, closes the list and keeps focus in the field. The shell binds no shortcut key: it never takes "/" and never takes Ctrl+F or Cmd+F, which stay the browser's.

**Clear the search.** A `<button type="button" aria-label="Clear the search" hidden>` at the field's end, 44 by 44 px, shown once the field holds text. It empties the field, closes the list, and returns focus to the field. Its focus ring sits inside its edge, as the code set draws it.

**Escape inside the phone menu.** The menu is a modal `<dialog>`, and Escape closes it. Rule: while the field holds text, the first Escape empties the field and the dialog stays open; the next Escape closes the menu. Call `preventDefault()` on the field's `keydown` for Escape when it holds text; also listen for the dialog's `cancel` event and prevent it in the same case, since browsers differ.

**Choosing a result.** In the masthead, the list closes and the page goes to the rule, as a link in the rail does; the field keeps its words, so the reader can come back and choose another. In the menu, the dialog closes first and then the page goes to the rule, as a chapter link in the menu does today. Focus must land in the rule: after the jump, the next Tab reaches the first control of that rule, never the top of the page.

**The masthead's panel.** If the results draw over the page under the field: the panel is no dialog and traps nothing. It shows while the field holds text and focus is inside the `<search>`, and it closes on Escape, on Clear, when focus leaves the `<search>`, and on a press outside it. It never covers the control that has focus (2.4.11). Its height is capped to the window below the masthead and it scrolls inside. This meets 1.4.13: Escape dismisses it, the pointer can move onto it, and it stays until the reader leaves or dismisses it.

**Until the script has built its list.** The `<search>` carries `hidden` in the markup and the script removes it once the list is built. A field that takes typing and answers nothing is worse than no field. If DD wants the masthead's room kept so nothing shifts when it arrives, the shell may style `search[hidden]` as `display: block; visibility: hidden`; either way no reader can reach a dead field.

**Build the list from `textContent`.** Read headings and token chips with `textContent`. Never read `innerText`, `offsetWidth`, `getBoundingClientRect` or computed style across the chapters to build it: while R5's loading aid is on, each of those forces the browser to lay out a chapter it had skipped, and the load time comes back.

**What a screen reader hears.** "Search, landmark. Find a rule, search field. Type a word, a rule number or a token name." After a pause in typing: "12 rules match focus." Then by Tab: "Clear the search, button", and each result as a link with its rule number and title.

**Forced colors.** The field's edge in CanvasText. Clear's cross in ButtonText with a 1 px ButtonText edge. The panel takes a 1 px CanvasText border, since a shadow or a tint will not draw. A result under the pointer or focus shows by its underline and the system's ring, never by a fill.

**Zoom and larger text.** The shell's breakpoints are in em, so at 200 percent text and at 400 percent zoom the masthead's copy gives way to the menu's. The menu's copy must hold at 320 px: the label, the field, the hint, the status line and the list each wrap and nothing scrolls sideways.

**Print.** Hidden with the masthead and the menu.

### R5. What `content-visibility: auto` does (FE6-05). For ES. Corrected after my own test; read this version.

**The ruling in one line: the rule as FE6-05 gives it does not ship. It ships only in the form "a loading aid", below, or not at all.**

**What I measured.** Chromium 158.0.8127.88, headless, on a test page of six long chapters built two ways, with and without `section.chapter{content-visibility:auto;contain-intrinsic-size:auto 60000px}`. I read Chromium's own accessibility tree through the DevTools protocol (`Accessibility.getFullAXTree` and `queryAXTree`), the tree the Accessibility pane shows and the guide's own matrix check reads. Files: `S/a1/AL/cv/` and `S/a1/AL/scripts/cv_test.cjs`, `cv_test2.cjs`.

| What | Without the rule | With the rule, at load |
|---|---|---|
| Nodes in the accessibility tree, ignored ones left out | 3,005 | 510 |
| Headings in the tree | 13 of 13 | 3 of 13: the page's title and the first chapter's two |
| A far chapter's heading, asked for by itself | role heading, with its name | "ignored", reason "notRendered" |
| Buttons and links of a far chapter | in the tree | absent |
| Tab from the top to the last link | 18 stops in order | the same 18 stops in the same order |
| A jump to a far heading by hash | lands at 0 px | lands at 0 px |
| `window.find()` for a word in a far chapter | found, page scrolls to it | found, page scrolls to it |
| Words in an inert part, a `display: none` link, a `hidden` button | not found, not in the tree | not found, not in the tree |
| Page height at load | 40,615 px | 306,848 px, the stand-in heights |

After every chapter had been drawn once (I tabbed through the page), the tree held 3,003 nodes and all 13 headings again.

**What it means.** In this Chromium, a chapter the browser skips is left out of the accessibility tree until it has been drawn. The first version of this ruling said the opposite, from my memory of older versions; the test says otherwise, and the test governs. The specification allows what Chromium does. CSS Containment Module Level 2 (W3C Working Draft, September 17, 2022, read today at w3.org/TR/css-contain-2/), section 4.5: a browser that skips layout for off-screen content "must similarly avoid doing that work on off-screen content for representing in the accessibility tree. If this is not possible ... then the user agent must omit the skipped contents from the accessibility tree entirely."

For a reader with a screen reader in Chromium, that means: at load, the list of headings, the list of links and the list of form controls hold the chapters near the window and nothing of the other twenty or more. Moving by heading is how a listener crosses a page of 26 chapters. The rail's links and the contents still work, since a jump draws its chapter. The guide's own check "Reading order and headings" (Rule 19.7) reads this tree, and `guide_check.js` may too, so both would read a short page.

**What holds, from the same test.** Tab order is unchanged and Tab walks into a skipped chapter. A hash jump lands right. `window.find()`, the script form of the browser's find, reads the words of skipped chapters and scrolls to them, which is what the specification requires of find ("the skipped contents must still be available as normal to user-agent features such as find-in-page, tab order navigation, etc., and must be focusable and selectable as normal"). So FE6-05's note that the rule "hides far chapters from the browser's own find" is not what this Chromium does. Hidden controls did not leak into the tree in any state I read.

**The form that may ship: a loading aid.** The rule's gain is at load. Keep the gain and give the tree back:

1. The rule applies under a class the template sets on the root, for example `html.is-loading section.chapter{content-visibility:auto;contain-intrinsic-size:auto 60000px}`.
2. Once the shell's script has finished its start, it takes the chapters out of the rule one at a time in idle time (`requestIdleCallback`, with a `setTimeout` fallback), nearest the window first, by adding a class that sets `content-visibility: visible` on that chapter. When the last is done it removes `is-loading`. The page then stands exactly as it stands today, and the whole tree is back.
3. A reader who asks for a far chapter before its turn (a hash jump, a search result, Tab, find) gets it at once, since each of those draws the chapter. Nothing waits on the idle pass.
4. The shell's measuring (`offerFit`, `smallestText`, `sizeFrames`, `snapStages`) runs for a chapter when that chapter is released, so it never forces a skipped chapter to lay out.
5. Proofs I ask for, each said as run or not run: (a) with the page at rest after the idle pass, `Accessibility.getFullAXTree` holds the same count of headings, links, buttons and radios as a build with no rule; (b) the time from first paint to a working Menu, rail and search, beside FE6-05's figures; (c) the reading position does not jump while chapters above the window are released (land on `#rule-24-3` by hash, wait for the pass to end, and read the heading's top again); (d) print and the capture scripts after the pass, and print pressed during it; (e) `guide_check.js` run to its end against the built page.

**The loading aid, tried on the same test page** (`cv_test3.cjs`, the rule on at load, then each chapter set to `content-visibility: visible` in idle time):

| What | Result |
|---|---|
| The tree after the last chapter was released | 3,005 nodes, 13 headings, 6 buttons, 6 links: the same counts as the page built with no rule |
| Time for the pass on six chapters | 641 ms |
| A far heading reached by hash before the pass, its top before and after the chapters above it were released | 0 px and 0 px: the reading position held |
| Page height after the pass | 40,615 px, the true height |

One more reading from that run settles a choice. I drew a far chapter once by scrolling to it and came back to the top, so the browser skipped it again. Its nodes stayed in the tree. Then I changed its heading's words while it was skipped, and the heading left the tree. So "draw each chapter once and leave the rule on" is not safe: the shell's own scripts change things inside chapters. Release each chapter for good, as step 2 says.

If the idle pass cannot be proved on the built page in this chat, leave the rule out and write the register row. A faster load that takes the headings list from a screen reader is a bad trade, and the page loads today.

**What I could not settle here.** I read Chromium's tree through the DevTools protocol in a headless browser. I did not run NVDA, JAWS, VoiceOver or TalkBack, so what each hears at load is inferred from the tree it is given. Firefox (125 and later) and Safari (18 and later) also carry the property, and I have neither here. I could not press the browser's own find box from a script; `window.find()` is the nearest script form. The scroll bar's length and its find marks are estimates until every chapter has been drawn.

### R13. The menu's dialog, the rail's foot label, and the rail and rule head at larger text (FE6-07, FE10-14, FE13-09 parts 2 and 3). For ES.

All three as the findings give them. I read ES's lines for them in `guide_build.py` and `guide-shell.css` as they stood at 02:28 UTC, and they read sound. The conditions I hold them to, and check in the browser when resumed:

**The menu's dialog (FE6-07).**

1. Menu keeps `aria-haspopup="dialog"`, `aria-expanded` and `aria-controls="menu"`, and the dialog keeps its name from its title. A screen reader hears "Menu, button, collapsed", and after the press the dialog's name.
2. `aria-expanded` turns true on the press and false on the dialog's own `close` event, which also covers Escape. ES's short script does this.
3. Closing returns focus to Menu unless a link took the reader away. ES's short script does this.
4. Before the long script runs, `showModal()` puts focus on the first control in the dialog. That must be Close the menu, never the search field of R4: focus in a field opens a phone's keyboard over the menu. R4 keeps the search `hidden` until its list is built; once it shows, the shell still sends focus to the current place or to Close the menu.
5. Each script guards with `if (!m.open)` before `showModal()`, since calling it on an open dialog throws.
6. A link pressed before its target has parsed lands late. Follow the browser's own rule for a late fragment: drop the late landing if the reader has scrolled, typed or moved focus since the press. A page that jumps under a reader ten seconds after they moved on is a fault.
7. Forced colors: the dialog's 1 px CanvasText edge, as Rule 18.6's row has it.

**The rail's foot label (FE10-14).**

1. The label stays `aria-hidden="true"` with `pointer-events: none`; it is a sighted reader's cue that the rail scrolls, and a listener has the list itself.
2. No focused link may sit under it (2.4.11). The rail is the scroller and the label sticks to its foot, so give `nav.rail` a `scroll-padding-bottom` of the label's height, or show me by Tab that every link's row is clear of the label when it takes focus.
3. In forced colors the fade cannot draw, so the label takes `background: Canvas` and `border-top: 1px solid CanvasText`. ES's line 863 has both.

**Larger text (FE13-09 parts 2 and 3).**

1. The rail's words wrap inside the rail (`overflow-wrap: anywhere` on `.rail a`), and no word is cut at 200 percent text.
2. A rule's number and its headline are two words to a screen reader and in a copied line as well as to the eye. The markup already holds a real space between `span.rid` and `span.rt`; keep it, and let the layout's gap be in addition to it.
3. The token chip's swatch stays `aria-hidden="true"` inside `span.tok-v`, and the value beside it is text.

### R6. Chapter 11's trackers read item by item (FE13-07, all four parts). For EC, with ED's alts.

The plates' inner markup is already a list of cards, each with its name, its drawn marks and its sentences. Two things keep a listener out: the stage is one `role="img"` box, which hides everything inside it, and the six steps of each tracker exist only as a drawing. The ruling uses the build's own readable form (`readable=True` in `spec(...)`, as `s-11-2-correct` and the four tables of DR-294 use it) and adds each tracker's steps as words.

**Part 1. Six plates become readable, with the steps as a list.** `s-11-1-correct`, `s-11-8-correct`, `s-11-9-correct`, `s-11-10-correct`, `s-11-11-correct` and `s-11-12-correct`.

1. Pass `readable=True`. The stage becomes `role="group"`, named by its plate ("Correct application, Rule 11.9, specimen") and described once by its alt, and the words inside are read as live text in the page's order. No box moves and no drawing changes.
2. In each card, straight after the tracker's `svg.sx-mk` and inside its `div.sx-mkw`, write the steps as a list hidden from sight:

```html
<ol class="vh" role="list" aria-label="Steps of Rule 99002"><li>Step 1, Early notice: never happened.</li><li>Step 2, Proposed: done.</li><li>Step 3, Comments open: you can take part now.</li><li>Step 4, Comments closed: not yet.</li><li>Step 5, Final rule: not yet.</li><li>Step 6, In effect: not yet.</li></ol>
```

   - The form of each item is Rule 18.20's: "Step N, the step's name: the state." The state is one of chapter 11's own six state words in lower case: done, now, you can take part now, not yet, never happened, stopped (Rules 11.2 and 11.4). Never a shape word.
   - `aria-label` names the record as its card does: "Steps of Bill H.99003", "Steps of Request 99001", "Steps of Measure 99010", "Steps of Case 99014".
   - `role="list"` keeps the list a list in Safari with VoiceOver whatever the plate's styles do.
   - If the stage's scoped styles do not carry the shell's `.vh`, write the same five declarations in the plate's own style under one class.
3. The drawn marks keep `aria-hidden="true"` and `focusable="false"` and draw the same bytes. `steps_svg` and everything the kit's `tools/ch11_marks.py` calls stay untouched; the list is written by the plate's own card code, outside those functions.
4. The key. "The six steps" is live text already and stays as it is. In "What the marks mean", each mark's drawing is hidden, so a listener would hear bare state words. Add the shape after each word, hidden from sight, in the words `alt_key()` already uses: `<span>Done</span><span class="vh">, a filled circle</span>`. A listener then learns the mark each state takes, which a blind builder needs when they talk with a designer.

**Part 2. The two reuses stay pictures, with states in their alts.** `s-08-3-correct` and `s-12-signature-correct` keep `role="img"`; each shows one tracker inside a larger piece. Their alts give each step's state in chapter 11's state words and never its shape. For `s-08-3-correct`, as the finding gives it: "Steps 1 to 3 done; step 4, First chamber, now; steps 5 and 6 not yet." ED writes both alts whole.

**Part 3. The title and the key on 11.8 and 11.9.** Once those two plates are readable, the title ("Where three records requests stand") and "What the marks mean" are heard as live text, so the finding's part 3 is met without a longer alt. Do not also put them in the alt; that would read them twice. If a plate cannot be made readable, tell me, and the fallback is the finding's own: the title and the key in the alt through `alt_key()`.

**Part 4. The marks first.** With the list written straight after the drawing, each card reads in the order it is drawn: the record's name, its six steps, then its sentences, then the take-part, waiting or warning line. That is 1.3.2 by construction, on all six plates, 11.10 to 11.12 among them.

**The description of each readable tracker plate.** One sentence in R7's form, from ED, for example: "Three agency rules, each as a card with its six steps in a list, and the key under them." The plate's own Illustrative label is live text, so the sentence does not repeat it.

**What a screen reader hears, plate 11.9.** "Correct application, Rule 11.9, specimen, group. Three agency rules, each as a card with its six steps in a list, and the key under them. Illustrative. Where three agency rules stand. List, 3 items. Rule 99002, Rail crossing signals. Steps of Rule 99002, list, 6 items. Step 1, Early notice: never happened. ..." A listener can stop at any step and go back one.

**Forced colors.** Nothing new draws. The hidden lists are words; the marks keep Rule 18.20's row: shapes in CanvasText, with the words carrying each state.

**Bytes.** By my arithmetic the lists and key words add about 8,000 bytes on the six plates and the six long alts give back about as much once they are one sentence each. Measure it; say at once if the net runs over FE13-07's 6,000.

### R7. The form of the one-sentence description (FE10-04, FE13-06). For ED; each file's writer places the sentences.

What the sentence is for: a readable plate is a group. A screen reader says the group's name ("Correct application, Rule 19.9, specimen"), then this sentence once as the group's description, and then the reader moves through the plate's own words as live text. So the sentence is a signpost. It tells a listener what kind of thing they have entered and how it is laid out, and it leaves every word of the plate to be read in place.

The form, as rules ED can check each sentence against:

1. **One sentence. Aim for 20 words; the limit is 30.** A second sentence is allowed in one case alone, rule 5.
2. **Say what the plate holds and the form it takes**, with the count where there is one: a table and what its rows are, a numbered list, two lists and their names, a form with its fields, a page at phone width. The form tells a listener which keys will move them through it. "The device script as five numbered lists, and the ten things to listen for."
3. **Name the form that is in the markup.** A table only where the plate holds a `<table>`; a list only where it holds a list. Two proposals for `s-19-results` disagree: the plate holds two lists and no table, so FE10-04's stands, "The guide’s own results, in two lists, Tested and Not tested.", and FE13-06's "as a table you can read row by row" does not.
4. **Repeat nothing the listener hears anyway.** Leave out the plate's label and rule number (the group's name says them just before), the caption (it follows the plate), the Illustrative label (it is live text in the plate), and every figure, row, quote or item of the plate itself.
5. **Say what only the eye gets.** If the plate holds a drawing that is hidden from the screen reader and tells something its live words do not, name that in a clause, or in a second sentence of 20 words at most. If the live words carry everything, say nothing of the drawing.
6. **Start with the thing.** No "This plate shows", no "Image of", no "A specimen of". End with a full stop.
7. **Leave out the surface and the width** ("at 360 px on Newsprint") unless the plate is about them. The size line in the plate's head gives the width.
8. **Count again after this chat's changes.** `s-19-devices` holds four device scripts today and gains a fifth under B14, and `s-19-matrix` goes from 15 checks to 20. Write those two sentences from the plate as it will be built.
9. **The six tracker plates of R6 join the set**, so the table of sentences runs to 40 plates if all six land.

How the sentence is carried, unchanged: `<p class="vh" id="ID--alt" aria-hidden="true">` named by the stage's `aria-describedby`. Nothing for an engineer to change but the words.

I read ED's sentences against these nine rules and against each plate's markup when the main session resumes me.

### R8. B14's four rows against W3C's own words, and Rule 19.1's counts. For ED (the words) and EC (the map).

The text I read: W3C, Web Content Accessibility Guidelines (WCAG) 2.2, the Recommendation dated December 12, 2024, at https://www.w3.org/TR/WCAG22/, fetched today. Each quote below is the criterion's own sentence, whole. A row closes its criterion when a writer or builder who follows the row meets that sentence.

**3.1.2 Language of Parts (AA).** W3C: "The human language of each passage or phrase in the content can be programmatically determined except for proper names, technical terms, words of indeterminate language, and words or phrases that have become part of the vernacular of the immediately surrounding text."

The one form for chapter 02, ruled with ED's draft in view. FE10-01's row carries what the criterion needs from a writer and FE13-08's adds an editing practice. The one row keeps both, with three repairs:

1. Say "passage or phrase", as W3C does. A row that speaks of quotes alone would miss a Spanish program name or a slogan inside an English sentence.
2. The writer's act is to name the language for the builder. The builder's markup is Rule 20.4's, which the row cites.
3. Print three of W3C's exemptions, since each protects a listener from a wrong voice: a proper name, a legal or technical term, and a word English has taken in. W3C's own list of technical terms, in its Understanding page for this criterion, includes "habeas corpus", so legal Latin needs no mark. The fourth exemption, words of no fixed language, can stay out.

The row, for ED to settle. Label: "Another language". Value: "Quote a passage in the language it was said in, and give our English beside it. Name the language of each passage or phrase for the builder, so the page marks it (Rule 20.4) and a screen reader reads it in that language’s voice. A proper name, a legal or technical term such as “habeas corpus”, and a word English has taken in, such as “per diem”, need no mark." The first sentence is FE13-08's editing practice; W3C does not ask for it, and it is ED's to keep or cut. The second and third sentences are what the criterion needs. With them the row meets W3C's sentence.

The map: `'3.1.2': ('met', ['02.26', '20.4'], ...)` with ED's note. Rule 20.4's own row already reads "3.1.2 (the markup)".

**3.3.4 Error Prevention (Legal, Financial, Data) (AA).** W3C: "For web pages that cause legal commitments or financial transactions for the user to occur, that modify or delete user-controllable data in data storage systems, or that submit user test responses, at least one of the following is true:" then three conditions. "Reversible: Submissions are reversible." "Checked: Data entered by the user is checked for input errors and the user is provided an opportunity to correct them." "Confirmed: A mechanism is available for reviewing, confirming, and correcting information before finalizing the submission."

The finding's row is sound, with one clause added. Its review step is W3C's "Confirmed". Its Undo after a delete is W3C's "Reversible". A form that changes what a reader has saved already meets "Checked" through Rule 18.17's own error messages, so all three of W3C's cases are covered once the map cites Rule 18.17. The clause to add: Go back to edit keeps every entry. A review step makes the form a form of two steps, and WCAG 3.3.7 (A) then forbids asking for the same thing twice. The row, for ED to settle. Label: "A send a reader cannot take back". Value: "Show what will go on one review step with two buttons, Send and Go back to edit, which keeps every entry. After a delete, offer Undo until the reader leaves the page."

The map: `'3.3.4': ('met', ['18.17'], ...)`. 3.3.7 stays "Not used today" in this chat, since no product has built the review step; see my request R-AL2.

**1.4.13 Content on Hover or Focus (AA).** W3C: "Where receiving and then removing pointer hover or keyboard focus triggers additional content to become visible and then hidden, the following are true:" then three conditions. "Dismissible: A mechanism is available to dismiss the additional content without moving pointer hover or keyboard focus, unless the additional content communicates an input error or does not obscure or replace other content;" "Hoverable: If pointer hover can trigger the additional content, then the pointer can be moved over the additional content without the additional content disappearing;" "Persistent: The additional content remains visible until the hover or focus trigger is removed, the user dismisses it, or its information is no longer valid."

The finding's row meets Dismissible and Hoverable as written. Two repairs. W3C says "additional content", which is wider than words: a preview card with a picture counts, so the row names a panel as well as words. And Persistent has a second half the row leaves out: the content also goes when the reader closes it, and it never goes by itself on a timer. The row, for ED to settle. Label: "Words or a panel that show on hover or focus". Value: "The reader can close them with Escape and can move the pointer onto them, and they stay until the reader moves away or closes them. Never close them on a timer." ED's line for the map then follows the row.

The map: `'1.4.13': ('met', [the rule that holds the row, '18.23', '18.6', '11.13'], ...)`. The guide's own shell is covered: R4's results panel meets the three conditions, and W3C's third note exempts a skip link that shows on focus, which covers R2.

**2.4.5 Multiple Ways (AA).** W3C: "More than one way is available to locate a web page within a set of web pages except where the web page is the result of, or a step in, a process."

The finding's row is sound as written, in Rule 20.3 where ED places it. Its two ways are two of the six W3C lists as sufficient together: links through the site's parts (G125) and a site map (G63). "Lists every page" promises more than W3C asks, which is that every page can be reached from the site map; the promise is the newsroom's to make and I accept it. W3C's exception for a step in a process (a form's thank-you page) needs no word in the row. Rule 20.3's own WCAG row gains 2.4.5.

The map: `'2.4.5': ('met', ['20.3', '21.1', '21.14', '21.8', '21.6', '18.15', '18.7', '20.1'], ...)`.

Two things the row sets up for a later chat, both in "Not made": the drawn footer has no Site map link until B03 lands, and Rule 20.3 already names the footer's navigation "Site map", so a listener will hear "Site map, navigation" and inside it "Site map, link".

**Rule 19.1's counts after the four rows.** 46 met becomes 50. Met in part and gaps both become 0. Not used today stays 5. The 55 stand: 31 at A and 24 at AA.

1. A status with a count of zero leaves the page everywhere the generator prints one: the opener's tiles, the opener's sentence, Rule 19.1's second paragraph, and its "Met today" and "Gaps" rows. Nothing prints "0 gaps".
2. The same in the criteria list's filter. Its radio group drops "Met in part" and "Gaps" and keeps All, Met and Not used today. A choice that can only answer "0 of 55" costs a keyboard reader a stop and tells them nothing. The group stays a Rule 18.3 radio group with its legend; the arrow keys then wrap over three choices.
3. `GAP_OWNERS` becomes empty, and the generator's guard at line 813 still holds with two empty sets.
4. "Met" keeps its printed meaning, "a rule states what it asks". The opener must not start to claim that every product passes; Rule 19.8's results plate is where that is reported.

### R9. The matrix's five checks (FE10-02). For ED and EC.

The test for each row: the method must be able to prove every criterion the row lists. A machine can see that an alt exists and cannot judge it, and nobody proves a contrast ratio by looking. ED's five rows, in the column's own grammar, each with my ruling.

| Check | Ruling | Criteria to print |
|---|---|---|
| Documents | One addition. A machine finds a missing alt and cannot read one. Method: "veraPDF with the PDF/UA-1 profile on every reading PDF, then a person reads the order of the tags and each picture’s alt". | 1.1.1, 1.3.1, 1.3.2, 2.4.2, 3.1.1 |
| Email | One addition. 1.4.3 needs a measured ratio, and the closing check measures contrast with axe at two widths in the light scheme alone. Method: "A script counts the words lost with pictures off and measures the text’s contrast in both schemes, and a person reads the three captures". If the script does not measure the dark scheme, print the row without 1.4.3. | 1.1.1, 1.4.3, 1.4.4, 1.4.5 |
| Captions and transcript | Two additions, or two criteria leave. Captions prove 1.2.2 alone. 1.2.1 and 1.2.3 rest on the transcript, and 1.2.5 on the voice saying what the screen shows (Rules 16.12, 23.12 and 23.13). Shows: add "and the transcript says what the screen shows". Method: "A person plays the final cut beside the caption file and the transcript, then listens once with the picture hidden, and a script reports words a minute and the shortest cue". | 1.2.1, 1.2.2, 1.2.3, 1.2.5 |
| Slides | The criteria change. A slide's title is a heading, which is 1.3.1 and 2.4.6. 2.4.2 is the file's own title, so the row names it. Shows: "The deck has its title, and each slide has its title, its reading order and its alt text". | 1.1.1, 1.3.1, 1.3.2, 2.4.2, 2.4.6 |
| Social posts | Sound as ED gives it. | 1.1.1, 1.4.5 |

"To run it" stays empty on a new row unless the command was run in this chat. EC runs veraPDF 1.30.4 for FE10-03, so the Documents row may carry that command as EC ran it. Rule 19.7 then reads 20 checks.

### R10. The three device scripts (FE10-12). For ED and EC, with RL's F8. Settled after F8; one form for both of you.

None of the three has been run on a device, by me or by anyone in this chat. RL's F8 is in, and every menu name below is one RL read on the maker's own page or in Chromium's source on December 10, 2026. The words below are the one form; ED may repair their grammar and may not add a fact.

**1. Windows. The script names no Windows 10 theme, and the new words sit in a step of their own.**

The ruling on Windows 10: step 5 keeps its Windows 10 path exactly as it stands, since it was approved and Microsoft's page still gives that path. The new words name no theme for Windows 10. Microsoft's support page names none; Microsoft Learn names "High Contrast White" and no Microsoft sentence says which theme is light, on either system. A bare name would tell a staff member what to press and not why, and "Desert, a light theme" rests on no record. So the script asks for every other theme in the list. That needs no claim about any one theme, it works on both systems, and whichever theme has the light ground gets looked at.

The finding put its sentence in step 5, and step 6 is the first look, so "look again" would have come before any look. The form:

- Step 5, unchanged: "Now turn on a contrast theme: on Windows 11, open Settings, then Accessibility, then Contrast themes, choose Night sky and press Apply. On Windows 10, open Settings, then Ease of Access, then High contrast."
- Step 6, its last clause leaves: "Reload the page and look: every button keeps an edge, the focus ring shows on each Tab stop, a pressed chip keeps its check, an error keeps its bar, and the warning and success marks stay visible. Write down any that vanish."
- Step 7, new: "Then choose each of the other themes in the list in turn, as you chose the first, and look again, since a mark drawn in a pale color can vanish on a light ground. On Windows 11 the others are Aquatic, Desert and Dusk. Set the theme back to None when you finish."

Step 7 is RL's sentence with two changes: "in the list" and "as you chose the first" make it true on Windows 10 with no theme named there, and the three names stand in a sentence of their own that says they are Windows 11's. "Press Apply" is left to step 5, where Microsoft's Windows 11 page confirms it.

**2. Any computer, with larger text.** As the finding gives it, with the menu's own words in step 3, which RL read in Chromium's source:

- "1. In Chrome, open Settings, then Appearance, and set Font size to Very large."
- "2. Reload the page and look: every word stays whole, each number stays inside its circle, and no label is cut at an edge."
- "3. Set Font size back to Medium (Recommended)."

RL confirmed the sizes: Very large is 24 px and Medium is 16 px, and the setting is the default size a page's text starts from. So this script checks larger text at one and a half times. It is no 200 percent check, which WCAG 1.4.4 asks for and the matrix runs by script, and nothing in the script or in Rule 19.9 may call it one.

**3. iPhone, Voice Control.** Step 7, after VoiceOver is off: "Open Settings, then Accessibility, and turn on Voice Control. The first time, the phone sets it up and downloads a file, so be on Wi-Fi. Say “Show names”, then say “Tap” and the words on a control. Each control answers to the words it shows. Turn Voice Control off when you finish." The second sentence is from Apple's page, by RL's row; a staff member who meets a download with no warning will think the script is wrong. The last sentence is ED's and I require it: a phone left listening is a fault of ours. The step checks WCAG 2.5.3, Label in Name. "Each control answers to the words it shows" is our pass condition and no words of Apple's.

**4. The mark.** The chapter's one line in its sources, "We wrote the steps from these makers’ menus as we know them and did not check them on a device", covers all five scripts once its list of makers' pages gains the ones RL read for F8: Google's Chrome help page, Apple's two Voice Control pages, and Microsoft Learn's "Contrast themes" for the four theme names. That is the chapter's own form and I accept it. The results plate's Not tested list must still say that no device script has been run, and that sentence now covers five.

**5. One sentence of ED's to change.** ED's new opening for Rule 19.9 keeps "Five short scripts check what no automated test can". That is true of a screen reader and of voice control. It is false of larger text, which a script can set and measure, and FE10's own review did so. Rule 19.9 needs an opening that claims no more than "five short scripts for real devices". Its Devices row then reads as ED drafted it, with "a contrast theme" made "the contrast themes".

**6. What stays open.** Which Windows theme has the light ground is RL's register row RL-A1-5, for a person at a Windows machine. The script no longer depends on the answer.

### R11. Chapter 26: the opener's five selects, Copy and its status line (B37), and FE10-17. For EC, with DD's spec and ED's words.

**The opener, `s-26-opener`, becomes an interactive stage.** Set `interactive` in its manifest entry, so the stage is a group named "..., interactive specimen" and nothing inside is hidden.

1. **Five native selects, each with a visible label above it.** `<label for="ID">1 Surface</label><select id="ID">`, then 2 Role, 3 Emphasis, 4 State and 5 Component, in that order in the markup. The number is text in the label, so it is read aloud and survives forced colors. No placeholder option and no custom listbox: the native select brings its own keyboard, its own screen reader words and its own phone picker.
2. **Each select is 44 px tall** with the field's 1 px strong edge, `max-width: 100%` and `min-width: 0`, so five of them stack in one column at 360 and 320 px with nothing cut.
3. **"Offers only what the earlier steps allow."** The script rebuilds the options of the later selects. It never removes a select and never disables one, so the Tab order holds still. A step with nothing to choose keeps one option that says so, in ED's word. When a later select's value is no longer offered, the script sets it to the first option that remains.
4. **A choice changes nothing but the plate's own words (3.2.2).** No focus move, no scroll, no jump.
5. **The answer line is a status.** `<p role="status">`, in the markup from the start with today's example in it, placed after the fifth select. Write its words 500 ms after the last change, with one timer. On Windows a closed select changes on every arrow key, and without the pause a screen reader would queue one answer for each option the reader passes. The swatch in the line is `aria-hidden="true"` and keeps `forced-color-adjust: none`, as the table's `.tt-sw` does; the color's name and the ratio are words.
6. **No token.** The same status line says "No token holds this choice. Change a step, or ask the editor for a token (Rule 26.2)." and Copy takes `hidden`. A Copy with nothing to copy must not stay in reach.
7. **Copy, by Rule 18.13.** The visible word is "Copy" and the name goes on with the value from hidden words that the script keeps in step with the answer: "Copy --oa-color-text-secondary". At least 44 by 44 px. Its result goes in a second status line of its own, straight under it, so the answer stays in view: "Copied --oa-color-text-secondary. Set .oa-surface-charcoal on the block, or let the theme set the ground." A refusal follows Rule 18.13: the error line, the value selected, focus on it.
8. **Before the script runs** the markup holds the five selects with today's choice as each one's only option, and today's answer. Everything shown is true and nothing is dead.
9. **Read the table's rows with `textContent` or `dataset`**, never `innerText` or a measure, for R5's reason.
10. **What a screen reader hears.** "1 Surface, combo box, Charcoal." After a change and a pause: "The token: --oa-color-text-secondary inside .oa-surface-charcoal, Dim Newsprint, 7.26 to 1." Six Tab stops in all: five selects and Copy.
11. **Forced colors.** The selects take the system's own colors; set none. The labels and both status lines are text. The error line keeps its mark and "Error:".

**The token table's Copy (FE6-24).**

1. **The name says what Copy hands over.** Rule 18.13 has every Copy name its own value. Today a surface token's button is named "Copy --oa-color-text-secondary-on-charcoal", and after B37 it copies another string. Name it "Copy --oa-color-text-secondary, on Charcoal": the visible word first, then the string copied, then the surface, which keeps the four or five rows of one role apart. Write it in the generator, or have the table's script set it when it starts; either is sound, since the button does nothing before that script runs. A token that names no surface keeps today's name.
2. **One write to the one status line.** `p.tt-status` already has `role="status"`. After a press: "Copied --oa-color-text-secondary. Set .oa-surface-charcoal on the block, or let the theme set the ground." with the success mark, in one write.
3. **The words must be seen where the reader pressed.** The status line sits at the head of a table of 545 rows and does not follow the reader, so a sighted builder who copies from a row far down sees nothing change. B37's whole point is the second sentence, which tells them to set the class. After a press, write the same sentence into the pressed row as plain text under its button, and take it away at the next press elsewhere. Do not make that copy a live region and do not hide it from a screen reader: text that arrives outside a live region is not spoken, so a listener hears the sentence once, from the status line, and can find it again in the row. DD looks at its place.
4. **When the browser refuses.** Today the script selects the row's printed name and the line says that name is selected. After B37 the row prints the surface's own name and Copy means the short one. The words and the selection must agree: print the short name inside the error line as `<code>` and select that, so "is selected: press Control and C" is true of the string the builder wants.

**FE10-17, the search field in `s-19-criteria`.** The finding measured outer boxes: the field 42 px, each choice 44 px. EC's change sets 44 px on the input's content, so the field now stands 46 px with its edge. Either passes the 44 px floor. The finding's aim is one height along the row, so give the field `box-sizing: border-box` and its outer box is 44 px, level with the choices.

## Requests

- **R-AL0, for the main session and ES: FE6-05 cannot land as approved.** B33 carries the one style rule `section.chapter{content-visibility:auto;...}`. In this container's Chromium that rule takes every chapter away from the window out of the accessibility tree at load: 3 headings of 13 on my test page (R5). I ruled that it ships only as a loading aid that releases each chapter after the start, which gave the whole tree back in my test, or it stays out with a register row. That changes how an approved change is made, so please confirm the ruling or take it to Dustin. The search itself (FE6-04) is not touched by this.
- **R-AL1, for the main session, ED and EC: the Site map and Rule 20.3.** B14's row for 2.4.5 promises a Site map page linked from the footer. Rule 20.3's Navigation name row already calls the footer's navigation "Site map", and the kit's pages carry that name. When B03 adds the link, a listener will hear "Site map, navigation" and then "Site map, link" inside it. Please carry to Apply 2, with B03: rename the footer's navigation, for example "Footer", in Rule 20.3 and in the kit's pages. Nothing changes in this chat; the row is in "Not made".
- **R-AL2, for the main session: criterion 3.3.7 after the review step.** Rule 19.1 prints 3.3.7 as not used today, with the words "No form has more than one step today". The new row for 3.3.4 sets a review step, which is a second step, and I asked ED to add "which keeps every entry" so the row also says what 3.3.7 asks. No product has built the step, so the count stays at 5 in this chat. A later pass can move 3.3.7 to met by Rule 18.17. Row in "Not made".
- **R-AL3, for ED: two places where my rulings change your drafts.** (a) Your item 22 puts the Desert sentence at the end of the Windows script's step 5; R10 gives the Windows steps 5, 6 and 7 word for word, with RL's change, and gives the Chrome and iPhone steps their final words too. (b) Your new opening for Rule 19.9, "Five short scripts check what no automated test can", is false of the larger-text script; R10 item 5. Also: R6 makes the six tracker plates readable, so your item 15's reordered alts are not needed for them and each takes one sentence in R7's form; the list's name in your item 16 is not needed, since each tracker's own list is named "Steps of" and its record. Your "Rules that match" names the search's results list in R4.
- **R-AL4, for RL: two names F8 should bring back. Answered at 02:28 UTC.** Chrome's "Very large" is 24 px, confirmed from Chromium's source. No Microsoft sentence names a light theme on Windows 10. R10 is settled on both.
- **R-AL5, for EC and DD: the token table's Copy result shown in the pressed row** (R11, the table's Copy, item 3). It is a few lines of script and no markup, and it is the part of B37 a sighted builder depends on. If it cannot land in this chat, say so and I will write the register row.

## Routine calls

- D5-xxx | The size switch's size line takes `role="status"` from the script when a switch is first shown | The line's words change to report the reader's choice, which is a status message under WCAG 4.1.3; set early, the region exists before its words change
- D5-xxx | The size switch's legend prints, and may be hidden with `.vh` if the plate's head has no room at 360 px | Rule 18.3's failure plate faults a choice that nothing names; DD's Spec 1 prints it
- D5-xxx | "Skip this specimen" sits last in the plate's head, after the label and the size switch | A listener hears which specimen it is before the offer to skip it
- D5-xxx | The guide's search is a search landmark with a list of links and no combobox | Rule 18.15's own Pattern row keeps the combobox for suggestions that fill the field; these results are links
- D5-xxx | The search and its status are written together 200 ms after the last keystroke | One spoken line for a typed word, and no count that disagrees with the list on screen
- D5-xxx | The search stays `hidden` until the script has built its list | A field that takes typing and answers nothing is worse than no field
- D5-xxx | Chapter 11's six tracker plates become readable stages, each tracker's steps a hidden ordered list in Rule 18.20's form | The build's own readable form (D2-255, DR-294) lets a listener step through with no drawing changed
- D5-xxx | The key's marks gain their shape in hidden words | Bare state words under "What the marks mean" tell a listener nothing
- D5-xxx | One description sentence of 20 words, 30 at most, in nine rules (R7) | Rule 19.2's own row asks for one or two sentences, and the plate's words are live
- D5-xxx | `s-19-results` is described as two lists (FE10-04's sentence), since the plate holds no table | A description names the form that is in the markup
- D5-xxx | Chapter 02's one row for 3.1.2 says "passage or phrase", has the writer name the language, and prints three of W3C's exemptions | W3C's sentence, read today; "habeas corpus" is W3C's own example of a technical term
- D5-xxx | The row for 3.3.4 gains "which keeps every entry" | A review step makes a form of two steps, where WCAG 3.3.7 applies
- D5-xxx | The row for 1.4.13 covers a panel as well as words and adds "or closes them" and "never on a timer" | W3C's "additional content" and the whole of its Persistent condition
- D5-xxx | A status with a count of zero leaves the opener, Rule 19.1's words and the criteria filter | A filter choice that can only answer nothing costs a keyboard reader a stop
- D5-xxx | The matrix's Slides row lists 1.3.1 and 2.4.6 for a slide's title and keeps 2.4.2 for the file's title | A slide's title is a heading; 2.4.2 is the document's title
- D5-xxx | The Windows script gains a step 7 that asks for each of the other themes in the list, names Windows 11's three, and names no Windows 10 theme | "Look again" has to follow the first look; no Microsoft sentence says which theme is light, and every theme in turn needs no such claim
- D5-xxx | The iPhone step says the first use sets Voice Control up and downloads a file | Apple's page, by RL's F8; a download with no warning reads as a broken script
- D5-xxx | The fold is Rule 18.8's native details with one line in its body, and the frames' alts and the caption take no word about the crop | It works before the script runs, its state is true in both positions, and an alt cannot change with a state
- D5-xxx | The opener's answer line is a status written 500 ms after the last change | A closed select on Windows changes on every arrow key
- D5-xxx | A surface token's Copy is named "Copy", the short name, then the surface | Rule 18.13 has every Copy name the value it hands over
- D5-xxx | `content-visibility: auto` ships only as a loading aid that releases every chapter after the start, or it stays out | Measured: the rule takes skipped chapters out of Chromium's accessibility tree, and the release gave the whole tree back
- D5-xxx | A menu link pressed before its target has parsed lands late only if the reader has not scrolled, typed or moved focus since | The browser's own rule for a late fragment

## Measures

- None. AL wrote this notes file alone and changed no generator, chapter, shell or output file, so no page bytes moved.

## Not made

| Code | Source | Where | What is wrong | Suggested fix | Why not made | Status |
|---|---|---|---|---|---|---|
| AL1-1 | AL, R8, with CD's RS11 | Rule 20.3 and the kit's web pages: the footer | B14's row for 2.4.5 names a Site map page linked from the footer. The drawn footer has no such link, and its navigation is itself named "Site map" | With B03: add the Site map link to the footer's list in the kit and in Rule 20.3, and rename the footer's navigation, for example "Footer" | A kit export and an approved row outside this chat's list (DR-470) | Open, for Apply 2 |
| AL1-2 | AL, R8 | Rule 19.1's map, criterion 3.3.7 | The map says no form has more than one step, and the new row for 3.3.4 sets a review step | Once a product builds the step, move 3.3.7 to met by Rule 18.17, whose row keeps every entry on Go back to edit | The brief fixes the counts at 50 and 5, and no product has built the step | Open |
| AL1-3 | AL, R5 | The guide's shell in Firefox and Safari | Nobody has checked what `content-visibility: auto` does to find, to Tab and to a screen reader's lists in Firefox 125 or later and Safari 18 or later | Run R5's proofs 1 to 5 in each on a real machine before launch | Neither browser is in this container | Open |
| AL1-4 | AL, R10 | Rule 19.9's five scripts | None of the five has been run on a device; RL read the makers' pages for the three new parts and ran none | Run each once on its device and record it as Rule 19.8 sets | No device here | Open |

## Tested

Each line is something I ran or read in this turn, in this container.

- W3C's words for WCAG 2.2 criteria 3.1.2, 3.3.4, 1.4.13, 2.4.5 and 4.1.3: fetched from https://www.w3.org/TR/WCAG22/ (the Recommendation dated December 12, 2024) and quoted from the fetched file. Its definitions of "set of web pages", "process" and "legal commitments" read from the same file.
- W3C's Understanding pages for 3.1.2 and 2.4.5, fetched from w3.org/WAI/WCAG22/Understanding/: the list of technical terms that holds "habeas corpus", and the six techniques for 2.4.5 of which two are enough.
- CSS Containment Module Level 2 (W3C Working Draft, September 17, 2022), fetched from w3.org/TR/css-contain-2/: the definition of `content-visibility: auto` and section 4.5, both quoted from the fetched file.
- `content-visibility: auto` in Chromium 158.0.8127.88, headless, at 1440 by 900 px, on my own test page of six chapters built with and without the rule: the accessibility tree at load and after every chapter was drawn, the Tab order, a hash jump, `window.find()` for words in a far chapter, in a closed details, in an inert part, in a `display: none` link and in a `hidden` button, and the page's height. Then the loading aid: the tree, the time, the reading position and the height after each chapter was released, and the tree after a change inside a chapter the browser had skipped again. Figures in R5. Files in `S/a1/AL/cv/` and `S/a1/AL/scripts/`.
- The page of record (`S/build0/guide.html`, version 21) read by script for: the size switch's markup and its count (124 plates); the counts of check marks (437 plate labels, 8 `plate-use` labels), triangles and squares and the spans that hold them; the six tracker plates and the two reuses, their roles, alts and inner markup; the 289 hidden descriptions and their lengths; the structure of `s-19-results` (two lists, no table), `s-19-devices` (six lists) and `s-19-matrix`; the Windows and iPhone scripts step by step; chapter 20's page plates and their frames; the token table's Copy buttons, their names and its status line.
- Rules 18.3, 18.8, 18.13, 18.15, 18.17, 18.20, 19.1, 19.7, 19.9, 20.1 to 20.4 and 02.26 read where the guide prints them (the chapter files), and the code sets `c-18-choice`, `c-18-search`, `c-18-tracker` and `c-18-copy`.
- Chapter 19's map in `stage_c_ch19_build.py` read for the four criteria and its counts: 46 met, 2 in part, 2 gaps, 5 not used, 55 in all.
- The closing checks' results file read for what the email check measures: links, empty alts, words lost with pictures off, overflow and axe, at 375 and 600 px, with no dark scheme entry.
- Forced colors in Chromium 158.0.8127.88, emulated, on a light and on a dark ground: seven ways of drawing a mark, each screenshot read pixel by pixel against the page's ground. Figures in R3. Files in `S/a1/AL/fc/`.
- WCAG 3.3.7's sentence, read in the same fetched Recommendation, for the clause R8 adds to the row for 3.3.4.
- The notes of ED, DD, ES and EC read for what touches these rulings, and R12, R8, R10 and the requests reconciled with them.

## Not tested

- The built work. Nothing of Apply 1 was built when I wrote these rulings. Every "what a screen reader hears" line above is what the markup should give, written from the patterns' own rows and from how NVDA, JAWS and VoiceOver name these roles; none was heard.
- Any screen reader. No NVDA, JAWS, VoiceOver or TalkBack runs here. What a listener gets at load under `content-visibility: auto` is inferred from Chromium's tree as the DevTools protocol returns it in a headless browser.
- Firefox and Safari, for anything: `content-visibility`, `<search>`, the radio group's restore after a reload, `:has()`, masks in forced colors.
- The browser's own find box. A script cannot press it; I ran `window.find()`.
- `content-visibility` on the guide itself. My test page has six chapters and about 3,000 nodes; the guide has 26 chapters and about 175,000 elements, with the shell's scripts running. The loading aid's time and its effect on the guide's load are ES's to measure.
- A real contrast theme on Windows. R3's forced-colors lines were measured with Chromium's emulation of forced colors, which uses black and white. Desert, Night sky and the other themes use other colors; the rule they follow is the same. I will look at the built marks, light and dark, when resumed.
- Print with "Background graphics" off, which R3's print guard is for.
- The three device scripts. RL read the makers' pages and Chromium's source for F8, and I read RL's rows; I read none of those pages myself, and no device was touched.
- The Escape order inside the menu's dialog (R4): that `preventDefault()` on the field's `keydown` keeps a modal dialog open is the HTML specification's close-request rule as I know it; not run.
- Whether Firefox restores a checked radio on reload in the way R1 guards against: known behavior, not run.
- The byte counts in R6: arithmetic, not a measure.
- ED's 34 sentences, which I read when resumed.
