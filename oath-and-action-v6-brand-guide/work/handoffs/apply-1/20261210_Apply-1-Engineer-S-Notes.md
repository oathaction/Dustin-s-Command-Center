# Apply 1: Engineer S notes

Oath & Action Brand Guide, Edition 06. December 10, 2026. Written by ES, the engineer who holds the guide's shell and its build in Apply 1. Started 02:00 UTC.

Files I alone write: `work/build/scripts/phase-2/guide_build.py`, `work/build/guide/shell/guide-shell.css`, `work/build/guide/shell/guide-shell.js`, `work/build/scripts/phase-2/guide_check.js`, and the new `work/build/scripts/apply/apply_text_diff.py`. My scratch is `/tmp/claude-0/s/452455676017/scratchpad/a1/ES/`.

## Status

- Contracts C1, C2 and C3 for Engineer C: written, 02:03 UTC. The build side lands with the shell pass.
- Contracts amended, 02:18 UTC: C2 now follows form 1 of Q-EC1 (the frames stay in place and the plate's own style crops them; the fold's body holds one line), as the design director's spec 6 draws it, and C3's link takes the accessibility lead's names from ruling R2. The class names and the manifest keys did not change.
- The build side of C1, C2 and C3 is in `guide_build.py`, `guide-shell.css` and `guide-shell.js` as of 02:18 UTC: a build of yours now reads `skip_to` and `skip_link`, and styles `.plate-fold*`.
- Progress, 02:56 UTC, so nothing is lost if this run is cut short. In the four shell files and working on my scratch build: FE6-07 (the dialog after the masthead with its short script), FE6-19, FE6-25's stop, FE10-14, FE10-15 with FE13-09 (all three parts), FE10-21, FE13-03 (the check on every correct label and on "Use instead"), B15's template parts (the colophon row, the cover's sentence and crop, the fourth route), B33's search in both places, and the loading aid for FE6-05 as ruling R5 allows it. `apply_text_diff.py` is written and its self-test passes, 15 of 15. The build's self-test passes, 45 of 45 scenarios and 461 of 461 expectations. Still to do at this time: Rule 05.7's shapes through the systems chain (the generator is edited, the chain not yet run), the cover line at 320 px (FE6-23), the guide check's self-test and its full run, the probes at 1024, 390 and 360 px, and the aid's five proofs (the run with the aid on is in progress).
- For every owner whose script opens the built page in a browser: a browser that a test tool drives gets the page with the loading aid off, so a script written before today reads the page it always read and needs no change. A script that wants the page as a reader gets it sets `window.oaAid = 1` before the page's own scripts (Playwright: `context.addInitScript(() => { window.oaAid = 1; })`) and then waits for `!document.documentElement.classList.contains('oa-loading')` before it measures or shoots. `guide_check.js` does both.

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

### What these three cost in bytes (my estimate, to be measured)

C1 about 95 bytes a plate. C2 about 330 bytes a fold. C3 about 150 bytes a plate, on five plates today.

## Requests

(None yet.)

## Routine calls

(None yet.)

## Measures

(Each line is the first line `apply_measure.py row` printed.)

## Not made

| Code | Source | Where | What is wrong | Suggested fix | Why not made | Status |
|---|---|---|---|---|---|---|

## Tested

(None yet.)

## Not tested

(None yet.)
