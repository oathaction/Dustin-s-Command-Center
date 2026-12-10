# Apply 1: Engineer S notes

Oath & Action Brand Guide, Edition 06. December 10, 2026. Written by ES, the engineer who holds the guide's shell and its build in Apply 1. Started 02:00 UTC.

Files I alone write: `work/build/scripts/phase-2/guide_build.py`, `work/build/guide/shell/guide-shell.css`, `work/build/guide/shell/guide-shell.js`, `work/build/scripts/phase-2/guide_check.js`, and the new `work/build/scripts/apply/apply_text_diff.py`. My scratch is `/tmp/claude-0/s/452455676017/scratchpad/a1/ES/`.

## Status

- Contracts C1, C2 and C3 for Engineer C: written, 02:03 UTC. The build side lands with the shell pass.

## Contracts

For Engineer C. Written at 02:03 UTC, before the design director's measures and the accessibility lead's rulings were in. The class names, the manifest keys and the markup below are fixed now, so you can type against them. The measures (sizes, spaces, inks) live in `guide-shell.css`, which I hold, and follow the design director's Specs when they land; you write no style for any of the three. The build side of each contract lands in `guide_build.py` with my shell pass. Until my hand-over line appears under Status, a build of yours ignores the new manifest keys without a warning and draws the fold as a plain browser disclosure, so nothing of yours waits on me.

### C1. "Skip to the failure case" (FE6-13): one manifest key, the build writes the link

- You set one key in the long correct plate's manifest entry: `"skip_to": "<the failure plate's specimen id>"`, such as `"skip_to": "s-20-6-failure"` on `s-20-6-correct`. Set it on every plate taller than 3,000 px at 1440 px (the finding's test; you measure, since the build cannot).
- The build writes the link in the plate's head, after the label, outside the stage: `<a class="plate-skip" href="#fig-s-20-6-failure">Skip to the failure case</a>`. The words are the shell's and are the same on every plate. A generator passes no words and writes no link of its own.
- The link shows at all times, for a reader with a mouse as much as one with a keyboard. Following it moves focus to the failure plate's figure, so the next Tab goes on from there (the shell's hash handler does this today for any figure id).
- The build warns, so a strict build fails, when `skip_to` names a specimen the page does not place, names the plate itself, or names a plate that is not a failure case.

### C2. The fold of full-length frames (B33, FE6-13): markup you write in the fragment, classes the shell styles

Write the frames a reader always sees (each page's first screen at the six sizes) as you place frames today. Wrap the full-length frames in this, with these class names, exactly:

```html
<details class="plate-fold">
<summary class="plate-fold-summary"><span class="plate-fold-label">Show each page at full length</span><svg class="plate-fold-chevron" viewBox="0 0 24 24" aria-hidden="true" focusable="false" data-icon="U-chevron" data-icon-family="utility"><use href="#oa-sym-u-chevron-24px"/></svg></summary>
<div class="plate-fold-body">
  (the full-length frames, as the plate holds them today)
</div>
</details>
```

- It is Rule 18.8's disclosure on native details and summary: closed by default (no `open` attribute), a row at least 44 px tall, its words before a chevron that points down while closed and up while open. The chevron is the sprite's drawing, the same `<use>` the colophon's licenses draw, so the page gains no drawing.
- The words in `plate-fold-label` are the editor's to read. One fold a plate, or one for each page where a plate holds several pages; where a plate holds several folds, each label names its own page, such as "Show the home page at full length", so no two controls in a plate carry one name. Ask the editor for those words if you need them.
- The plate's manifest entry must say `"readable": true` (or `"interactive": true`). A summary is a control, and the build warns on a control inside an image stage. Chapter 20's long plates are readable today.
- Write no style for `.plate-fold*` in a fragment's own `<style>`, and no script. A fragment's scoped rule would win over the shell's and the folds would drift apart.
- Ids inside a fold work as before. What the shell does for you: a link, a search result or a hash whose target sits inside a closed fold opens the fold before the page lands on it; print opens every fold and closes it again after (the shell does this today for every closed details); Chromium's own find opens a closed details when it matches words inside.
- What you still check yourself: a capture script that shoots a plate at full length must open the fold first (`document.querySelectorAll('details.plate-fold').forEach(d => d.open = true)`), and the kit's plate hashes (D5-35) if a generator's output moves.

### C3. "Skip this specimen" (FE10-21): the build counts, a generator asks only if it has to

- The build counts the Tab stops in each specimen's fragment as the page places it: links with an href, buttons, fields, selects, text areas, summaries, anything with `tabindex` of 0 or more or `contenteditable`, and audio or video with controls; less anything disabled, `hidden`, `inert` or `tabindex="-1"`. It counts a control inside a closed disclosure too, since a reader who opens it meets them all. Over 20, the build adds the link by itself. Today that is `s-19-criteria` (184), `s-14-selection-guide` (150), `s-26-token-table` (580, of which 545 sit in closed groups), `s-15-25-correct` (107, of which 99 sit in closed groups) and the code plate `c-18-masthead` (24).
- A generator asks only where the build cannot see the controls, because the specimen's own script makes them when the page runs: set `"skip_link": true` in the manifest entry. `"skip_link": false` keeps the link off a plate the count would give it to; put the reason in the entry's `notes`.
- What the build writes, for your information only: `<a class="plate-skip plate-skip--past" href="#fig-<id>--cap">Skip this specimen</a>` as the first thing in the plate's head, shown on focus as the page's two skip links are, and `id="fig-<id>--cap"` on the plate's caption, where the link lands and focus moves. So a plate that takes the link needs a caption; the build warns when one has none.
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
