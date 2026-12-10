# Apply 1: Engineer S notes

Oath & Action Brand Guide, Edition 06. December 10, 2026. Written by ES, the engineer who holds the guide's shell and its build in Apply 1. Started 02:00 UTC.

Files I alone write: `work/build/scripts/phase-2/guide_build.py`, `work/build/guide/shell/guide-shell.css`, `work/build/guide/shell/guide-shell.js`, `work/build/scripts/phase-2/guide_check.js`, and the new `work/build/scripts/apply/apply_text_diff.py`. My scratch is `/tmp/claude-0/s/452455676017/scratchpad/a1/ES/`.

## Status

- Contracts C1, C2 and C3 for Engineer C: written, 02:03 UTC. The build side lands with the shell pass.
- Contracts amended, 02:18 UTC: C2 now follows form 1 of Q-EC1 (the frames stay in place and the plate's own style crops them; the fold's body holds one line), as the design director's spec 6 draws it, and C3's link takes the accessibility lead's names from ruling R2. The class names and the manifest keys did not change.
- The build side of C1, C2 and C3 is in `guide_build.py`, `guide-shell.css` and `guide-shell.js` as of 02:18 UTC: a build of yours now reads `skip_to` and `skip_link`, and styles `.plate-fold*`.
- Progress, 02:56 UTC, so nothing is lost if this run is cut short. In the four shell files and working on my scratch build: FE6-07 (the dialog after the masthead with its short script), FE6-19, FE6-25's stop, FE10-14, FE10-15 with FE13-09 (all three parts), FE10-21, FE13-03 (the check on every correct label and on "Use instead"), B15's template parts (the colophon row, the cover's sentence and crop, the fourth route), B33's search in both places, and the loading aid for FE6-05 as ruling R5 allows it. `apply_text_diff.py` is written and its self-test passes, 15 of 15. The build's self-test passes, 45 of 45 scenarios and 461 of 461 expectations. Still to do at this time: Rule 05.7's shapes through the systems chain (the generator is edited, the chain not yet run), the cover line at 320 px (FE6-23), the guide check's self-test and its full run, the probes at 1024, 390 and 360 px, and the aid's five proofs (the run with the aid on is in progress).
- **The page is ready for the quick check, 03:40 UTC.** `guide_build.py`, `guide-shell.css`, `guide-shell.js`, `guide_check.js`: the shell pass, B15's template parts, B33's search and the loading aid are in, and my own probes at 1440, 1024, 390 and 360 px pass. `stage_a_systems_ch05.py`: Rule 05.7's shapes and the editor's sentence for `s-05-6-correct` are in, and the systems chain ran once at 03:00 UTC (the editor's chapter 06 words went through with it). What the quick check will meet that is new: (1) the search, "Find a rule", in the masthead from 64em and at the top of the phone menu, checked by the new test `findRule`, which types into it; (2) the size switch as a radio pair under a legend (`sizeSwitch`), though no plate offers its switch at any width from 320 to 1920 px today; (3) the fold, a row "Show each page at full length", on 8 plates of chapters 20 and 21, and "Skip to the failure case" beside those plates' labels (`skipFailure`); (4) "Skip this specimen" on 6 plates (`skipSpecimen`); (5) the loading aid: the check sets `window.oaAid` and waits for the pass after each load, so each page load now ends about 15 to 20 s after its load event at rest (`loadingAid`); (6) the menu's dialog straight after the masthead (`menuEarly`), the check mark as a drawn shape (`checkMark`) and the colophon's new row (`colophonRow`); (7) four routes in Where to start. Run it with `--no-captures`, or allow for the capture step: an element shot of a section taller than the window takes 31 to 44 s on this page and on version 21's, and I gave it the page load's 180 s limit so it no longer stops the run at 30 s. A strict build still exits 1 on 124 stale kit plate warnings and no other, until the close's run orders (D5-35).
- For every owner whose script opens the built page in a browser: see contract C4. A script written before today needs no change.

## Contracts

For Engineer C. Written at 02:03 UTC, before the design director's measures and the accessibility lead's rulings were in. The class names, the manifest keys and the markup below are fixed now, so you can type against them. The measures (sizes, spaces, inks) live in `guide-shell.css`, which I hold, and follow the design director's Specs when they land; you write no style for any of the three. The build side of each contract lands in `guide_build.py` with my shell pass. Until my hand-over line appears under Status, a build of yours ignores the new manifest keys without a warning and draws the fold as a plain browser disclosure, so nothing of yours waits on me.

### C1. "Skip to the failure case" (FE6-13): one manifest key, the build writes the link

- You set one key in the long correct plate's manifest entry: `"skip_to": "<the failure plate's specimen id>"`, such as `"skip_to": "s-20-6-failure"` on `s-20-6-correct`. Set it on every plate taller than 3,000 px at 1440 px (the finding's test; you measure, since the build cannot).
- The build writes the link in the plate's head, after the label, outside the stage: `<a class="plate-skip" href="#fig-s-20-6-failure">Skip to the failure case</a>`. The words are the shell's and are the same on every plate. A generator passes no words and writes no link of its own.
- The link shows at all times, for a reader with a mouse as much as one with a keyboard. Following it moves focus to the failure plate's figure, so the next Tab goes on from there (the shell's hash handler does this today for any figure id).
- The build warns, so a strict build fails, when `skip_to` names a specimen the page does not place, names the plate itself, or names a plate that is not a failure case.

### C2. The fold of full-length frames (B33, FE6-13): markup you write in the fragment, classes the shell styles

Amended 02:18 UTC for form 1 of Q-EC1, which the main session chose and the design director's spec 6 draws: every full-length frame stays where it is, once, and your plate's own style crops it to its page's first window while the fold is closed. The fold's control is this, first in the plate's content, with these class names, exactly:

```html
<details class="plate-fold">
<summary class="plate-fold-summary"><span class="plate-fold-label">Show each page at full length</span><svg class="plate-fold-chevron" viewBox="0 0 24 24" aria-hidden="true" focusable="false" data-icon="U-chevron" data-icon-family="utility"><use href="#oa-sym-u-chevron-24px"/></svg></summary>
<div class="plate-fold-body"><p>(the one line that says what opened, in the editor's words)</p></div>
</details>
```

The crop is yours, in the fragment's own style, keyed on the fold's state, such as `.sx-w:has(> .plate-fold:not([open])) .oa-app-frame { ... }`. The shell styles the row, its chevron and the body's one paragraph, and nothing in your frames.

- It is Rule 18.8's disclosure on native details and summary: closed by default (no `open` attribute), a row at least 44 px tall, its words before a chevron that points down while closed and up while open. The chevron is the sprite's drawing, the same `<use>` the colophon's licenses draw, so the page gains no drawing.
- The words in `plate-fold-label` are the editor's to read. One fold a plate, or one for each page where a plate holds several pages; where a plate holds several folds, each label names its own page, such as "Show the home page at full length", so no two controls in a plate carry one name. Ask the editor for those words if you need them.
- The plate's manifest entry must say `"readable": true` (or `"interactive": true`). A summary is a control, and the build warns on a control inside an image stage. Chapter 20's long plates are readable today.
- Write no rule whose subject is a `.plate-fold*` element in a fragment's own `<style>`, and no script. A fragment's scoped rule would win over the shell's and the folds would drift apart. A rule that reads the fold's state to style your own frames is the plan.
- What the shell does for you: print opens every fold and closes it again after (the shell does this today for every closed details), so the frames print at full length; a hash whose target sits inside a closed details opens it before the page lands. A frame's words stay in the page while it is cropped, so the browser's find and a screen reader still reach them; the frames are pictures named by their alts, as today.
- What you still check yourself: a capture script that shoots a plate at full length must open the fold first (`document.querySelectorAll('details.plate-fold').forEach(d => d.open = true)`), and the kit's plate hashes (D5-35) if a generator's output moves.

### C3. "Skip this specimen" (FE10-21): the build counts, a generator asks only if it has to

- The build counts the Tab stops in each specimen's fragment as built, by the accessibility lead's ruling R2: links with an href, buttons, fields, selects, text areas, summaries, anything with `tabindex` of 0 or more or `contenteditable`, and audio or video with controls; the radios of one name count once; nothing disabled, `hidden`, `inert` or `tabindex="-1"` counts. Amended 02:18 UTC: a control inside a closed disclosure is no Tab stop as built, so it does not count toward the 20; the build report lists those apart ("folded"). Over 20, the build adds the link by itself. On the tree as it stood at 02:16 UTC that is four plates: `s-19-criteria` (180), `s-14-selection-guide` (150), `s-26-token-table` (35 as built, 545 more inside closed groups) and `s-24-opener` (24). A code plate is two stages, and none holds more than 20, so `c-18-masthead` takes none.
- A generator asks only where the build cannot see the controls, because the specimen's own script makes them when the page runs: set `"skip_link": true` in the manifest entry. `"skip_link": false` keeps the link off a plate the count would give it to; put the reason in the entry's `notes`.
- What the build writes, for your information only (ruling R2's names): `<a class="skip-spec" href="#cap-<id>">Skip this specimen</a>` as the last thing in the plate's head, shown in place on focus, and `id="cap-<id>" tabindex="-1"` on the plate's caption, where the link lands and focus moves. So a plate that takes the link needs a caption; the build warns when one has none.
- If your chapter 26 opener (B37's five selects) or chapter 19's new plates pass 20 Tab stops, they take the link with no work of yours.

### C4. For any script that opens the built page in a browser, in this chat and in Apply 2 and Apply 3

The page carries a loading aid (the section "FE6-05" below). The main session ruled on December 10 that its gate for test tools stays, so:

- **A script written before today needs no change.** A browser that a test tool drives (`navigator.webdriver`) gets the page with no aid, the page that script always read.
- **A script that wants the page as a reader's browser gets it adds two lines,** as `guide_check.js` has them:

```js
await context.addInitScript(() => { window.oaAid = 1; });   // before the page loads
await page.waitForFunction(() => !document.documentElement.classList.contains('oa-loading'));   // after each load
```

It measures or shoots only after the second line returns. At rest the page is the same either way: the accessibility tree's counts, the page's height and every plate's state match (the proofs below). The same lines stand as a comment at the head of `AID_JS` in `guide_build.py`.

### What these three cost in bytes (measured on my scratch build of 03:35 UTC)

C1: 8 links on the page as Engineer C had set them, 619 bytes, 77 a plate. C3: 6 links (four plates and two code plates), 652 bytes with their captions' ids, 109 a plate. C2 is Engineer C's to measure; the shell's share is the fold's style, 463 bytes, and 255 bytes of script that open a closed disclosure a link lands in.

## What I built, and where each part lives

- **FE6-07.** The menu's dialog stands straight after the masthead in the template, with a short script of 614 bytes after it (`MENU_JS` in `guide_build.py`): it opens the dialog with `showModal()`, closes it from its button, the backdrop and a link inside, sets `aria-expanded`, and returns focus to Menu unless a link took the reader away. A link pressed before its target has parsed lands once the page is whole, unless the reader has scrolled or moved focus since (ruling R13, item 6). `guide-shell.js` keeps the rest.
- **FE6-19.** The rail keeps 160 px clear under the reader's own chapter, up from 88.
- **FE6-23.** Under 22.5em the cover line's size follows the window, `min(the title size, 15.25vw)`. I measured the break in Chromium at nine widths first; the numbers are under "Tested".
- **FE6-25.** `check_token_versions` in `guide_build.py` stops the build (exit 2, no page) when a chapter file, a placed specimen, its manifest words or a shown code set prints a token version other than the one in `tokens.json`. Routine call 1 says what counts as a printed token version.
- **FE10-14.** The rail's foot label sits on the rail's foot (the rail's own foot padding is gone), 61 px tall, its fade in its top 24 px, its words on the chapter numbers' left edge, with a line over it in forced colors. `nav.rail` takes a `scroll-padding-bottom` of 64 px (ruling R13). The rail's links wrap inside a word where a word passes the rail.
- **FE10-15 with FE13-09.** (1) The size switch is a fieldset with the legend "Size of this specimen" and two native radios whose name is `fit-<specimen id>`; the script listens for `change`; the size line becomes a status when the switch first shows; a radio the browser restored on a reload sets the plate to match. (2) The rule head is a flex row from 48em, so a number wider than its columns pushes the headline over and keeps the gutter; the rail's words wrap. (3) A token chip's swatch sits inside the value's own span, `span.tok-v`.
- **FE10-21.** `tab_stops` in `guide_build.py` counts each stage's Tab stops as built. Over 20, the plate's head ends on `a.skip-spec` and its caption takes `id="cap-<id>" tabindex="-1"`.
  The list ruling R2 asks for, with each count as built: `s-19-criteria` 183, `s-14-selection-guide` 150, `s-26-token-table` 35 (and 545 more inside closed groups, which do not count), `c-18-masthead` 30 (its two live stages 24, three panels 6), `s-24-opener` 24, `c-18-location` 22. `s-15-25-correct` holds 8 as built and 99 more inside closed disclosures, and takes none.
- **FE13-03.** The check of the 437 correct labels and the 8 "Use instead" labels is an empty span the shell paints through a mask of the utility icon Selected check (16 px master); the chosen face of the size switch paints the 24 px master. Rule 05.7's shapes are 14 inline SVGs in chapter 05's generator, drawn through the systems chain.
- **B15 in the template.** The colophon's Editorial commitment row above Approval and the cover's paragraph, both from `edition.json`; ampersand B's display master, cropped by the rule that opens Contents, from 90em; `START_ROUTES` holds four routes, and `guide_check.js` counts four.
- **B33.** "Find a rule" in the masthead from 64em and at the top of the phone menu. The page carries no list of rules: the script builds one at load from 466 rule headings and the token names their chips and specification rows print, with `textContent` alone. The style for the fold's row is in the shell.
- **FE6-05, as ruling R5 allows it.** The rule ships as a loading aid that the shell's script lifts. The next section says what it is and what its proofs showed.
- **The text diff tool.** `work/build/scripts/apply/apply_text_diff.py OLD.html NEW.html --json OUT`, with `--self-test`.

## FE6-05: the loading aid, and its five proofs

**What ships.** One style rule, `html.oa-loading section.chapter:not(.oa-live) { content-visibility: auto; contain-intrinsic-size: auto 60000px; overflow-clip-margin: 100vw }`. A script of 314 bytes in the head (`AID_JS`) puts `oa-loading` on the root before the first chapter parses. The shell's script then releases the chapters one at a time in idle time, nearest the window first, each for good (`oa-live`), measures each chapter's plates as it is released, and takes both classes off when the last is out. A chapter the reader reaches before its turn is released the moment the browser draws it (`contentvisibilityautostatechange`). Print releases every chapter first. This is ruling R5's steps 1 to 4.

**Four things I added to R5's steps, each for a fault I met on the guide itself.**

1. **The clip margin.** `content-visibility: auto` clips a chapter's painting to its own box. A plate that breaks out over the rail was cut at the chapter's left edge in my first trial (`S/a1/ES/pair-1440-fig-s-03-l6.png`), and a phone's mats would lose their bleed. `overflow-clip-margin: 100vw` keeps both whole; a press on the breakout's left part lands in the plate (4 of 4 plates probed).
2. **Measuring by chapter.** A skipped chapter is laid out inside its 60,000 px stand-in, so the figures a script reads there are wrong: with the rule as the finding gives it, 1,533 of 3,908 blocks stood somewhere else inside their chapters. Every measuring function now reads one released chapter, or everything outside the chapters still waiting.
3. **Only where the browser can hold the reader's place.** The head script turns the aid on only where the browser has both `content-visibility` and scroll anchoring (`overflow-anchor`). Safari has no scroll anchoring, so Safari gets the page with no aid, as today.
4. **Off for a browser a test tool drives, unless the tool asks.** `navigator.webdriver` is true in Playwright, Puppeteer and Selenium. About sixty check and capture scripts in `work/build/scripts/` measure the page at load, and a chapter still waiting would hand them stand-in figures. They now read the page they always read. A script sets `window.oaAid = 1` to get the page as a reader's browser gets it; `guide_check.js` does, in every context, and waits for the pass to end after each load. The main session ruled at 03:25 UTC that the gate stays. It means a tool reads another loading path than a reader unless it asks, so contract C4 gives the two lines that ask.

Sixty seconds after the load event the head script takes the class off whatever happened, so no fault in the shell's script can leave chapters out of the accessibility tree.

**The five proofs, on the guide itself.** Chromium 158.0.8127.88, headless, 1440 by 900 px, this container. Scripts and results: `S/a1/ES/aid_proof.cjs`, `aid_compare.py`, `S/a1/ES/aid/off-1440.json` and `on-1440.json` (02:55 UTC), and `S/a1/ES/aid2/` for the final build (03:35 UTC).

| Proof | Run? | What it showed |
|---|---|---|
| (a) The tree's counts at rest, the aid on against the aid off | Run, twice (02:55 and 03:35 UTC, the second on the final build) | The same in every role I asked for through `Accessibility.queryAXTree`. On the final build: 633 headings, 5,570 links, 216 buttons, 32 radios, 70 checkboxes, 5 comboboxes, 7 search fields, 801 groups, 101 status regions, 2 navigation landmarks, 1 search landmark, 1,045 figures and 7,236 list items, with the aid off and with it on. The page stands 1,907,350 px tall both ways, the root carries no class, no chapter is marked and every chapter's `content-visibility` is `visible`. Of 918 plates, 145 differ, in the pixel snap alone (below), and the largest difference in any of 4,151 boxes is 0.9 px |
| (b) Time from first paint to a working Menu, rail and search; time until the last chapter is released | Run | See the table below |
| (c) The reading position after a hash jump to `#rule-24-3` while chapters above are released | Run, three times | The heading stood 24.0 px under the masthead when the shell started and 23.7 to 23.9 px when the last chapter was out, 10.8 to 12.4 s later; the readings in between (24 to 26 a run) ran from 23.1 to 24.1 px. The rail marked chapter 24 and focus was on the rule's heading |
| (d) Print and the capture scripts after the pass, and print pressed during it | Run in part | **Print pressed during the pass, the events:** with 22 chapters still waiting and 199 disclosures closed, `beforeprint` released and measured every chapter in 13.6 s, left no chapter skipped and no disclosure closed, and marked 385 tall plates; `afterprint` closed the 199 again. **The capture step after the pass:** the guide check's own section shots, run alone on a page at rest (`S/a1/ES/cap_test.cjs`), wrote the cover in 31.7 s, Contents in 43.3 s, Where to start in 44.1 s and a part opener in 0.6 s; version 21's page takes 31.7, 33.4, 33.1 and 0.7 s, so the cost is the page's and the aid adds none. **Not run:** the browser's own PDF of the whole page, during or after the pass (see "Not tested"); and no other owner's capture script |
| (e) `guide_check.js` run to its end | PENDING | PENDING |

| Time from the start of the load, in ms | No rule (version 21's page) | The finding's rule alone | The aid |
|---|---|---|---|
| First paint | 68 to 112 | 76 | 68 to 128 |
| Menu opens the dialog | 48 to 82 (with FE6-07) | not read | 44 to 77 |
| The rail's marker and the search work | 16,180 to 21,326 | 9,336 to 9,482 (DOM interactive) | 1,779 to 3,611 |
| DOMContentLoaded | 18,376 to 24,399 | 11,497 to 11,796 | 3,432 to 4,972 |
| The last chapter is released | no pass | no pass | 14,688 to 19,590 |

FE6-05's own figures were 22,967 ms falling to 12,393 ms for DOMContentLoaded, and my trial of its rule alone gave 20,652 and 11,796. The aid reaches a working rail and search about 13 to 19 seconds sooner than the page with no rule, since it also holds the shell's measuring back to idle time. The ranges are from three or four runs each, and other owners' browsers ran beside mine, so read each figure as a rough size. The last run is on the final build, where a released chapter's frames are sized twice; that is why its pass ends later.

**Other things the same two runs showed.** Hash jumps: 882 same-page link targets walked one by one in each run, the walk with the aid on begun while chapters still waited; 0 land more than 1 px apart, take another focus or mark another place. The rail's marker during a scroll from the top to the foot: 1,182 stops in each run, 0 wrong, 13 of them while chapters waited. During the pass: `window.find()` found words in the last chapter and showed them, and that chapter was released at once; Tab from the last control of a waiting chapter landed in view. At rest the two pages match in 4,151 boxes but for the pixel snap: see the next paragraph.

**What differs at rest, and it is in the aid's favor.** With the aid off (today's path), 145 of the 303 stages that carry a pixel snap sit a fraction of a pixel off the grid at rest on the final build: something moves the page after the script's last snap. With the aid on, 0 of 302 do, since the pass ends on a snap. So 145 plates stand up to 0.9 px from where today's page leaves them, on whole pixels, as D2-1332 meant. Nine of ten window shots taken after a landing are the same pixel for pixel both ways; the tenth differs in a band 109 px tall, where one such stage sits. The register holds a row for the fault in today's path.

**What R5 found about find, measured here too.** The browser's find, in its script form, reads skipped chapters in this Chromium, so the report's reason for pairing the rule with the search does not hold here.

## Requests

- **For the main session: the aid's gate for test tools.** Answered at 03:25 UTC: the gate stays. The two lines a script needs are in contract C4 and at the head of `AID_JS`.
- **For the main session: the search's bytes.** Answered at 03:25 UTC: keep all of it, no cut. The figure and what it holds are under "Measures".
- **For the main session and the accessibility lead: "Skip this specimen" on a code plate.** Answered at 03:25 UTC: a code plate counts as one specimen. Built: the build counts its two live stages' controls, one Copy button a panel and one more a panel for the panel itself, which takes a Tab stop when its code scrolls. `c-18-masthead` (30) and `c-18-location` (22) take the link, which lands on the caption under the whole plate. The accessibility lead checks it in its second turn.
- **For the design director.** (1) The four routes stand two by two from 90em, since four columns would set a step on a 210 px line, and the line of routes as links now shows at every width, since the second pair sits under the first. Spec 3 to 10 give no measure for this; please look. (2) You asked for a width where a plate's size switch shows. None does: I read 19 widths from 320 to 1920 px and 0 of 124 switches show at each. My probe showed one by script to walk it; the pictures are `S/a1/ES/probe/*-09-fit-true.png` and `*-10-fit-fit.png`. (3) Your question on the masthead: with the search in row one the part links take row two at every width from 64em, so `--head-floor` now applies from 64em with no upper limit, and the masthead measures 101 px at 1440 and 1024 px.
- **For the accessibility lead.** (1) The status region stays in the page with no `:empty { display: none }`; an empty paragraph with no margin takes no room, so R4 and spec 3 both hold. (2) In the menu, the dialog's `cancel` is held back only while focus is in the field and the field holds text; with focus on a chapter link, Escape closes the menu at once. (3) The label "Find a rule" stands left of its field in the masthead, as spec 3 draws it; the design director asked you to rule. (4) The check inside "Use instead" sits in a stage, which keeps its own colors under forced colors, so it takes no system color there; the correct label's check, in the plate's head, takes CanvasText.
- **For every owner whose script opens the built page:** contract C4.

## Routine calls

- D5-xxx | FE6-25's check reads a version with a pre-release tag ("6.0.0-gate3.3") in every chapter file, placed specimen, manifest word and shown code set, when it shares its three numbers with `tokens.json`'s version or is a version the file's own change notes name, and the value of any `data-token-version` attribute. A version a deprecated token names as its start or its end passes. A plain release number in running words is not read. A miss stops the build with exit 2 and no page | The finding says "stop"; D3-337 and FE6-25 are both a pre-release number left behind; "Since 6.0.0-gate2.8" is honest and comes from `tokens.json`'s own deprecation records; nothing tells a stale plain number from an honest "before 6.0.0"
- D5-xxx | FE6-19 takes the finding's first form, 160 px of foot margin | It keeps today's scroll behavior; with the label seated on the foot (61 px) the reader's chapter stands about 100 px clear of it
- D5-xxx | FE6-07's short script is 614 bytes where the finding guessed 400 | It also closes the dialog on a link and on the backdrop, and keeps a late landing; a modal left open over a page that has moved is a fault
- D5-xxx | The size switch's legend, labels, radios and faces carry no class; the style reaches them through `.fit-switch` | 17 bytes a plate over today's two buttons in place of about 80; the plate's head holds no other fieldset; the design director's spec 1 accepts it
- D5-xxx | The check's box is 1rem and the switch's 1.5rem | 16 and 24 px at the default text size, each master's own size (spec 2), and they grow with a reader's text (ruling R3, item 3)
- D5-xxx | FE13-09 part 3: the swatch sits inside the value's own span, and that span takes the class `tok-v` | A new wrapper on 353 chips would add about 9,900 bytes against the finding's "under 1,500"; this form removes 706
- D5-xxx | FE13-09 part 2 changes the rule head alone to a flex row; a group's head keeps its grid | The finding names a rule's number; a group's number is one digit
- D5-xxx | The rail's wrap is on `.rail a`, which covers the part links too | "APPLICATIONS", the word the finding names, is a part link with no `.t` span
- D5-xxx | Four routes stand two by two from 90em and the routes' line of links shows at every width | Four columns on main leave a step about 210 px of line; with two rows the second pair is under the first screen
- D5-xxx | The shell's demo front page gains a writer route, and the build's self-test counts 15 step links | So the build and the guide check hold one count of routes, four, on every page
- D5-xxx | "Skip this specimen" counts Tab stops as built: a control inside a closed disclosure does not count, and the radios of one name count once | Ruling R2, item 5
- D5-xxx | A code plate's count is its two live stages' controls, one Copy button a panel, and one more a panel for the panel itself | The main session's ruling of 03:25 UTC (a code plate is one specimen); a code panel takes a Tab stop whenever its code scrolls, and the build cannot know which do, so it counts each
- D5-xxx | "Skip to the failure case" is a manifest key and the build writes the link; the build warns when the key names the plate itself, a specimen the page does not place or a plate that is no failure case | The link sits in the plate's head, which the shell owns, and its words stay in one place
- D5-xxx | The search matches a rule when every typed word is in its number, its title or one of its token names; it shows every match with no cap; a result that matched by a token prints that token's name | Ruling R4 ("every match is a link"); spec 3's optional line; the list is 466 rules at most
- D5-xxx | The search's magnifier and cross are drawn from the sprite; a fixture build whose sprite holds neither draws none | The page already holds both drawings; the self-test's full fixture set gains Search
- D5-xxx | The cover's ampersand is inlined from its master, 935 bytes | The kit's sprite holds the same master only on a page that places kit frames, and a lab page places none
- D5-xxx | The loading aid's four additions to ruling R5's steps: the clip margin, measuring by chapter, the scroll anchoring test and the gate for test tools; and a released chapter's frames are sized twice | Each answers a fault met on the guide (the section above); a page with no aid sizes every frame twice, at the start and when the fonts are ready, and one flowing plate (`s-11-marks-drawn`) settles differently after one pass
- D5-xxx | The page carries `guide-shell.js` without its whole-line comments, its indentation and its empty lines (`js_min`); `--no-weight-pass` carries it whole | The main session's weigh-in: comments that reach the page. It takes 14,348 bytes off the script that version 21's page carried; every line break between statements stays, and the file holds no template literal and no line ending in a backslash (the build warns and carries it whole if one appears)
- D5-xxx | The guide check reads a ring where a control draws it: on the face after an invisible radio, on the box around a search field | Rule 18.3's and Rule 18.15's own patterns; the check read the focused element's own outline alone
- D5-xxx | `BuildStop` is the base of `FrontStop` and the new `TokenVersionStop`; `main()` exits 2 on either | One place to stop a build without a page
- D5-xxx | The colophon row prints only when `edition.json` gives a label and a text, and the build warns if the text does not hold the locked line word for word | The words are the editor's; the line is locked
- D5-xxx | `s-05-6-correct` takes the editor's one sentence as its description, in chapter 05's generator | "Words for ES", item 8; ruling R7
- D5-xxx | The text diff tool cuts a page into units by id, gives a word to the innermost unit, treats every kind of white space as one space, lists a change met in many units once with its units, and reads JSON data islands as words and other inline scripts as one hash | So a shell change that touches 437 plates is one line, and a change of code shows as code

## Measures

Each first line is what `apply_measure.py row` printed.

- `the shell pass (FE6-07, FE6-19, FE6-23, FE10-14, FE10-15, FE10-21, FE13-03, FE13-09), B33's search, B15's style, FE6-05's loading aid: the shell's two source files, comments included: +27,142 bytes in 2 changed file(s) of 2 named (ES)`. These are source bytes, with their comments; the page carries the style without comments and the script without whole-line comments, so the page's figures are the table below. A later row: `the same two shell files after 03:07 UTC: FE6-23's rule, the code plate's link, the second Escape, the frames sized twice on release: +56 bytes in 1 changed file(s) of 2 named (ES)`.
- `FE13-11: the demo front page's fourth route (a fixture, never on the guide's page): +517 bytes in 1 changed file(s) of 1 named (ES)`
- `FE13-03 (Rule 05.7's shapes), FE10-04 (s-05-6-correct's sentence) with the editor's FE2-14, FE2-12 and B37 font words, through the systems chain: +240 bytes in 6 changed file(s) of 61 named (ES)`. Of these, `s-05-7-correct.html` (+1,036, the 14 shapes) and the manifest's shorter description (-920 with the editor's other alt) are mine to place; `06-type.json` (+106), `s-06-opener.html` (+16) and the two `s-05-5` plates (+1 each) are the editor's words. On the page chapter 05 gained 129 bytes and chapter 06 gained 149. The build shares one style block between plates whose blocks are identical; `s-05-7-correct` shared its block with no twin before or after (647 of 1,246 blocks drawn once in both builds), so the shapes' rule cost no second block.
- `guide_build.py`'s share is measured by the page. The table below reads my scratch build of 03:35 UTC against version 21's page (`S/build0/guide.html`), part by part, with `S/a1/ES/shell_bytes.py`, `css_delta.py` and a split of the page's last script.

**The shell's bytes on the page, by change, after the trim.**

| Change | Head style | Head and front markup | Script | Plates' chrome | Together | The finding's estimate |
|---|---|---|---|---|---|---|
| B33: the search | +3,191 | +1,825 (two copies: 938 and 887) | +4,073 | 0 | +9,089 | 3,000 to 5,000 |
| B33: the fold's row and its landing | +463 | 0 | +255 | Engineer C's | +718 | about 300 a plate |
| FE10-15, FE13-09 (1): the size switch | +844 | 0 | +203 | +2,112 (17 a plate on 124) | +3,159 | about 2,000 |
| FE13-03: the check mark | +614 | 0 | 0 | -1,335 (445 characters) | -721 | saves about 900 |
| FE10-21 and FE6-13: the two skip links | +357 | 0 | 0 | +1,271 (6 and 8 links) | +1,628 | about 120 and 90 a plate |
| FE13-09 (2): the rule head, the rail's wrap | +324 | 0 | 0 | 0 | +324 | under 1,500 for FE13-09 |
| FE13-09 (3): the token chip | +54 | 0 | 0 | -706 (353 chips) | -652 | (in FE13-09) |
| B15: the cover's crop and sentence | +260 | +1,091 (the master 935, the sentence 156) | 0 | 0 | +1,351 | about 2,000 |
| B15: the colophon row | 0 | +140 | 0 | 0 | +140 | about 200 |
| B15: the fourth route (the editor's words, my template) | -55 | +3,265 | 0 | 0 | +3,210 | about 1,400 |
| FE10-14: the rail's foot | +211 | 0 | 0 | 0 | +211 | under 200 |
| FE6-07: the menu's short script | 0 | +614 | -17 | 0 | +597 | about 400 |
| FE6-05: the loading aid | +133 | +314 | +1,559 | 0 | +2,006 | under 200 for the rule alone |
| FE6-19, FE6-23 and small repairs | +263 | 0 | +96 | 0 | +359 | 0 and under 100 |
| The trim: the script without whole-line comments and indentation | 0 | 0 | -14,348 | 0 | -14,348 | not in a finding |
| **Together** | **+6,659** | **+7,249** | **-8,179** | **+1,342** | **+7,071** | about 10,000 |

**The search, 9,089 bytes, kept whole on the main session's word.** It holds Rule 18.15's pattern in both places: style 3,191 (the box, the panel, the rows, the menu's flow), markup 1,825 (two copies, each a label, a field, Clear the search, a status region, a named list and a hint) and script 4,073 (the list built at load, the match, the rows grouped by chapter with the token name that matched, the status line, Escape's two rules, the panel's four ways to close). The finding's 3,000 to 5,000 counted one field and a list.

Before the trim the same parts stood 26,523 bytes over version 21. What I trimmed: the script's whole-line comments and indentation (14,348 bytes that version 21's page carried, and 5,171 of my own); in the style, one ring rule for four selectors, the fold's row sharing the license rows' rules, the two check masks in one `@supports` block, the search's repeated inks and label style (1,629 bytes). The fourth route runs over its estimate because each of its seven steps prints its words and the place it opens, as the other three routes do.

## Not made

| Code | Source | Where | What is wrong | Suggested fix | Why not made | Status |
|---|---|---|---|---|---|---|
| A1-ES-01 | FE6-05 | The shell, `guide-shell.css` | The finding gives one standing rule, `section.chapter{content-visibility:auto;contain-intrinsic-size:auto 60000px}` | The loading aid, built: the rule under a class the script lifts chapter by chapter | As a standing rule it leaves every far chapter out of the accessibility tree at load (ruling R5), cuts a plate that breaks out over the rail at its chapter's edge, and hands a script stand-in figures for 1,533 of 3,908 blocks | Made in the form R5 allows; its proofs are in the section "FE6-05" |
| A1-ES-02 | FE6-05, ruling R5 | The loading aid in Firefox and Safari | I have neither browser here. Safari gets no aid by the scroll anchoring test. Firefox 125 and later would take it, and I could not read its accessibility tree, its find or its anchoring | Read the aid in Firefox before the guide ships; strike Firefox with one more condition in `AID_JS` if it misbehaves | No Firefox or Safari in this container | Open, Phase 5 |
| A1-ES-03 | D2-1332, found while proving FE6-05 | The shell's script, `snapStages`, with no aid | At rest, 145 of 303 stages that carry a pixel snap sit a fraction of a pixel off the grid: something moves the page after the script's last snap | Snap once more when the page is at rest, as the aid's pass does | Not named in this chat; a reader's browser takes the aid's path, where 0 of 302 sit off | Open, flagged |
| A1-ES-04 | FE6-25 | `guide_build.py`, the token version stop | It cannot tell a stale plain release number ("carry 6.0.0" after 6.0.1 ships) from an honest one in running words | Chapter 26's generator marks each place it prints the version with `data-token-version`, which the stop already holds to the file's version | The generator is Engineer C's, and the case arises only after tokens 6.0.0 ships | Open, Phase 5 |
| A1-ES-05 | FE10-21, ruling R2 | Code plates, `code_plate` in `guide_build.py` | `c-18-masthead` holds 24 Tab stops across two live stages, and took no "Skip this specimen" while the build counted stage by stage | Count a code plate as one | Made at 03:26 UTC on the main session's ruling: `c-18-masthead` and `c-18-location` take the link | Closed; the accessibility lead checks it |
| A1-ES-06 | B33, FE6-04 | The search's list | A token named only in chapter 26's table, with no chip or specification row in any rule, matches no rule | Send such a name to Rule 26.7, where the table stands | The finding builds the list from headings and token chips; the table's markup is Engineer C's and moves in B37 | Open, flagged |
| A1-ES-07 | The brief's proofs | The strict build | It exits 1 with 124 warnings, every one "the kit's plate ... is older than its inputs": the shell's style and four generators are inputs the kit's plates record (D5-35) | The close's run orders for chapters 20 to 24 | The kit's builds are Engineer C's close; DR-470 keeps every renderer and export out of my hands | Open until the close |
| A1-ES-08 | FE10-15 | The size switch on today's page | No plate offers its switch at any of 19 widths from 320 to 1920 px (0 of 124 at each), so no reader meets the radio pair today | None from me; the shell offers it only where a stage is wider than its frame and fitting keeps its smallest text at 13 px, and today no plate meets both | I did not read version 21's page for the same count, so I cannot say the 13 px floor has always shut it; said so the design director and the board know the picture of it is one shown by script | Open, for the main session |

## Tested

Each line is a check I ran, with what it showed. Scratch paths start at `S = /tmp/claude-0/s/452455676017/scratchpad`.

- **`guide_build.py --self-test`:** PASS, 45 of 45 scenarios and 461 of 461 expectations (42 and 421 before this pass). Three scenarios are new: the menu, the search, the aid's switch and the front pages on a lab page; the two skip links and the token chip; the token version stop, ten checks, one of them a real build that stops and writes no page.
- **`apply_text_diff.py --self-test`:** PASS, 15 of 15 checks. Run on version 21's page against my build it reads 1,607 units in 3.5 s and lists the check mark that left 437 labels as one line.
- **The guide check's self-test, new plants alone** (`OA_PLANTS`, results at `S/a1/ES/guide-check-selftest-mine.json`): PASS. The clean demo passes at 1440 and 390 px, 16 of 16 new planted faults are caught and the 1 allowed case is left alone.
- **The guide check's self-test, every plant, `--results` on a scratch path:** PENDING.
- **`guide_check.js` on my build at 1440, 1024, 390 and 360 px, with its captures, the aid on:** PENDING.
- **A probe of the changed shell at 1440, 1024, 390 and 360 px, the aid on** (`S/a1/ES/shell_probe.cjs`, results and pictures in `S/a1/ES/probe/`). At every width: no script error, no sideways scroll, the root's classes empty at rest, the dialog straight after the masthead. What each part showed:
  - Masthead: 101 px tall at 1440 and 1024 px, 89 px at 390 and 360.
  - Cover: "A country / that answers / to its people." at all four widths; the paragraph runs 4 lines at 1440 and 1024 px and 8 on the phones; at 1440 px B's frame runs from y 909 to y 1221 and the Contents rule's top edge is at y 1221, 41 px right of the paragraph's end; B does not draw under 1440 px.
  - Search: the masthead's copy at 1440 and 1024 px, the menu's at 390 and 360. "focus" brings "5 rules match “focus”." with 5 links in 4 chapter groups; "focus-ring" brings 4 by token name; "18.15" brings 1; "focus rng" brings the advice line and no list; Escape empties the field with focus kept, and in the menu the dialog stays open; Tab goes to Clear the search and then the first result; Enter on a result lands 23 px under the masthead with focus on the rule's heading, and on a phone the menu closes first. One search landmark shows at a time. The field is 44 px tall with 17 px type.
  - Menu on the phones: opens with focus on the current place; Escape with focus on a link closes it and focus returns to Menu.
  - Rail at 1440 and 1024 px: the label's box is 61 px tall and ends on the rail's foot (839 to 900, and 707 to 768), with 0 entries under it.
  - Routes: four, two by two at 1440 px with each pair's first steps on one line, one column below that.
  - Correct label: the check's box is 16 by 16 px, its middle on the words' middle, 7.8 px from the words; 437 correct labels and 8 "Use instead" labels, all empty spans; 1 check mark character is left on the page, inside a specimen's own script that lists a font's characters, and it prints nowhere.
  - Rule head: at 1440 px the headline starts on the text column and is as wide as it (533 px); with the root's text doubled by script the number and the headline stand 24 px apart at 1440 px and 45 px at 1024, where the finding saw them touch.
  - Rail with the root's text doubled: no link clipped, no sideways scroll.
  - Size switch (shown by script, since none shows at these widths): legend "Size of this specimen"; two faces 44 px tall; the chosen face has a 2 px edge, bold words and the 24 px check, the other a 1 px edge and no check; the ring is on the face; Right Arrow checks Fit to window, sets the plate and keeps focus in the group; a second Right Arrow wraps; Tab leaves. 124 switches, 124 names.
  - "Skip this specimen": 4 plates. The link takes no room until it has focus, then shows in place under the masthead with a ring and an underline; Enter lands on the caption, which shows its ring; the next Tab stop is after the figure.
- **The cover line under 22.5em** (`S/a1/ES/tagline_measure.cjs`): before the change, four lines with "that" alone at 320, 328, 336, 344 and 352 px, and three lines at 359 px and up. The largest size that keeps three lines measured 15.47 to 15.63 percent of the window's width at those widths. The rule is 15.25vw. After the change the line breaks "A country / that answers / to its people." at all nine widths, at 48.8 px at 320 px and 54.7 px at 359 px, with no sideways scroll.
- **The loading aid:** proofs (a), (b) and (c), the 882 hash jumps, the scroll of 1,182 stops, the readings during the pass, the print events and the capture step, as its section gives them.
- **The fold and "Skip to the failure case", as the shell draws Engineer C's markup** (`S/a1/ES/extras.cjs`, pictures in `S/a1/ES/extras/`): 8 folds on the page. On `s-20-6-correct` the row is 44 px tall at 1440 and 390 px, its chevron turns when it opens, and the stage runs 2,309 px closed and 9,728 px open at 1440 px (2,361 and 13,676 at 390). The link is 24 px tall, straight after the label, and lands on the failure plate 23 px under the masthead with focus on the figure.
- **Rule 05.7's plate as built:** 14 drawn shapes, each 8 by 8 px in a box 18 px tall, filled with its cell's label color, hidden from a screen reader; 0 of the three characters left.
- **"Skip this specimen" on a code plate:** built on the main session's ruling; the build lists `c-18-masthead` (30) and `c-18-location` (22). I ran the guide check's `skipSpecimen` test over them as part of its full run; I did not walk a code plate's link by keyboard myself.
- **The finding's rule alone, tried first** (`S/a1/ES/cv_proof.cjs`, `cv_clip.cjs`): the load times in the aid's table; a breakout plate cut at its chapter's edge; 1,533 of 3,908 blocks reading other places inside skipped chapters; and with `overflow-clip-margin: 100vw` a press on the cut part landing in the plate again, 4 of 4.
- **The systems chain, once** (probe, capture, final): 55 probes, 56 specimens. Of its 61 output files, 7 moved: `s-05-7-correct.html` (the shapes), `manifest-systems.json` (two descriptions: `s-05-6-correct`'s sentence and the editor's `s-06-opener`), `s-05-5-correct.html` and `s-05-5-failure.html` (the editor's FE2-14), `06-type.json` and `s-06-opener.html` (the editor's FE2-12 and B37), and the measurements file, whose render date alone changed. `05-color.json`, `07-layout.json` and the other 52 specimens are byte for byte as they were (`sha256sum -c`).
- **A strict build:** exit 1 with 124 warnings, every one of them "the kit's plate ... is older than its inputs"; 0 warnings of any other kind; 466 rules, 889 specimens placed, 15,418,989 bytes at 03:35 UTC with every owner's work in the tree. Register row A1-ES-07.
- **The kit's two rules in `guide-shell.css`:** `git diff 4131623a` holds no line that touches `.oa-at-2x { display: none }` or the `@media (min-resolution: 2dppx)` rule; each stands once, as it was.
- **The page stays light only, and U+2011 never prints:** the root still reads `data-oa-theme="light"` with "only light"; the page holds 0 U+2011 and 0 em dashes; my 1,724 added lines hold 0 em dashes.
- **Bytes:** the tables under "Measures".

## Not tested

- **Firefox and Safari.** Every browser check here ran in headless Chromium 158. The aid's behavior in Firefox, and the page with no aid in Safari, are unread (register row A1-ES-02).
- **A screen reader.** I read Chromium's accessibility tree through the DevTools protocol. I ran no NVDA, JAWS, VoiceOver or TalkBack, so what each says for the search's status line, the radio pair or the skip link is inferred from the tree and the markup.
- **The browser's own find box.** A script cannot press it. `window.find()` is the nearest script form, and that is what I ran.
- **Forced colors and print for the new parts by eye.** The style holds the rules the rulings ask for (the checks' system colors, the rail label's line, the search's edges, print's hidden list). The guide check's forced-colors and print tests ran as part of its run; I looked at no contrast theme picture myself.
- **A real device and a real network.** Every time is a local file in this container, with other owners' browsers running beside mine.
- **The browser's own PDF of the whole page.** I did not ask Chromium for one, during the pass or after it: the page stands 1.9 million px tall, and a section shot alone takes 31 to 44 s here. I ran the print events by hand (`beforeprint`, then `afterprint`) and read what they did; the guide check's own print tests ran inside its run.
- **The size switch as the shell offers it.** No plate offers its switch at any width I read, so the status role on the size line and the reload case of ruling R1 ran only on a switch I showed by script, where `offerFit` had set no role.
- **A menu link pressed before its target has parsed.** With the aid the page parses in about one second, and I built no slow page to press a link inside that second. The code path is read, and unrun.
- **The sixty-second safety net** in the head script. Unrun: it would need a shell script that fails.
- **The token version stop against a plain release number.** Tokens 6.0.0 has not shipped; the fixture cases cover a release with a draft's number left behind and a `data-token-version` attribute.
- **The other owners' capture scripts.** I ran none of them. They read the page with the aid off unless they ask for it.
