# Apply 1: design notes

Oath & Action Brand Guide, Edition 06. December 10, 2026. Written by DD, the design director, for ES, EC and ED. Started 01:59 UTC. Every time in this file is a reading of `date -u`.

This file holds the specs for ten drawings, in the order the engineers need them. Each spec gives the element, its place, sizes on the type scale, tokens by name, spacing in the spacing tokens, the 390 px form, and the plate style or component it reuses. Where a spec names a class that exists today, the class is in `work/build/guide/shell/guide-shell.css` unless the spec says otherwise.

## Status

- Specs: being written, in the order 1 to 10 below. Each spec is usable as soon as its heading shows "ready".

## Specs

Shell names used below: `--ink`, `--ink-2`, `--rule-strong`, `--rule-hair`, `--mat`, `--m` (page margin) and `--g` (gutter) are the shell's own short names, set at the top of `guide-shell.css`. Every other name is a token in `tokens.css`. Sizes in px are the tokens' values at the default text size.

### Spec 1. The size switch as a radio pair (FE10-15, FE13-09). Ready, 02:08 UTC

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
- From 48em it stands on the pair's line, left of it: `float: left; margin: 0 var(--oa-space-150) 0 0; line-height: var(--oa-size-target-touch)`. A floated legend is an ordinary box in every engine. Where the pair cannot sit beside it (large text), the pair drops under it and nothing clips.

**Each choice.**
- `.fit-opt { position: relative; display: inline-flex; vertical-align: top; cursor: pointer }`, and `.fit-opt + .fit-opt { margin-left: var(--oa-space-100) }`.
- `.fit-in`: the native radio, kept for the keyboard, laid over the face and invisible: `position: absolute; inset: 0; width: 100%; height: 100%; margin: 0; opacity: 0; cursor: inherit`.
- `.fit-face`, not chosen: `display: inline-flex; align-items: center; gap: var(--oa-space-100); min-height: var(--oa-size-target-touch); padding: var(--oa-space-100) calc(var(--oa-space-200) + 1px); border: var(--oa-border-width-hairline) solid var(--rule-strong); font: var(--oa-type-ui); color: var(--ink); background: transparent`. That is 44 px tall with a 1 px edge, 17 px of side padding and 15 px words.
- The check: `.fit-face::before`, a 24 px box (`width` and `height: var(--oa-size-icon-medium)`, `flex: none`, `content: ""`) painted `background: currentColor` through the mask `--check-24` of Spec 2. Both faces hold the check's box. The face not chosen hides it with `visibility: hidden`, so choosing moves nothing but the few pixels the bold word adds (the list form of Rule 18.3 holds the check's place the same way).
- Chosen, `.fit-in:checked + .fit-face`: `border-width: var(--oa-border-width-rule); padding: calc(var(--oa-space-100) - 1px) var(--oa-space-200); font-weight: var(--oa-font-weight-bold)`, and its `::before` visible. No fill and no underline: today's Charcoal fill and its underline both go, since the check, the bold word and the 2 px edge are the one look for a current choice (Rule 17.10).
- Hover, `.fit-opt:hover .fit-face`: `text-decoration: underline; text-decoration-thickness: var(--oa-border-width-underline); text-underline-offset: .2em`.
- Focus, `.fit-in:focus-visible + .fit-face`: `outline: var(--oa-border-width-focus-ring) solid var(--oa-color-focus-ring); outline-offset: var(--oa-border-focus-offset)`, around the whole face.

**Widths.** The pair measures about 306 px (136 + 8 + 162). It fits a 390 px phone (358 px column) and a 360 px phone (328 px). At 320 px the second face wraps under the first; give `.fit-opt` a bottom margin of `var(--oa-space-050)` only if AL asks for it there.

**390 px.** Head, top to bottom: the plate's label; the size line; "Size of this specimen"; the pair, 44 px tall; the scroll hint when the frame scrolls.

**1440 px.** Row one as today. Row two: "Size of this specimen", 12 px, then the pair. Row three: the hint.

**Forced colors.** Replace the two `.fit-btn` lines in the forced-colors block with: `.fit-face { border-color: ButtonText }` and `.fit-face::before { forced-color-adjust: none; background: ButtonText }`. AL's ruling governs if it differs.

**Print.** `.fit-switch` is already in the print block's hidden list. Keep it there.

**Script.** `setFit` reads the checked radio's `value` on `change` in place of the click on `.fit-btn`; `offerFit` still shows and hides the whole fieldset with `hidden`.

**Removed.** `.fit-btn` and its three rules (lines 542 to 548), and the `.fit-switch` border.

### Spec 2. The check mark and Rule 05.7's three shapes (FE13-03). Ready, 02:08 UTC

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
.plate-glyph:empty, .plate-use > span:empty { flex: none; align-self: center; width: var(--oa-size-icon-small); height: var(--oa-size-icon-small); background: currentColor; -webkit-mask: var(--check-16) center / 100% no-repeat; mask: var(--check-16) center / 100% no-repeat }
```

Size and seat: the box is 16 px, the master's own size, so nothing is scaled. Its ink is 11.5 px wide and 8.5 px tall, inside the 13 px label's 9.5 px cap height. `align-self: center` seats the ink's middle on the middle of the capitals (the label's line is 18.2 px tall and Inter's capitals center in it). It takes the label's own ink through `currentColor`. The label's `.6em` gap stays, so the words move about 3 px to the right of today's place.

**Where the 24 px check draws.** The size switch's faces (Spec 1): `.fit-face::before { -webkit-mask: var(--check-24) center / 100% no-repeat; mask: var(--check-24) center / 100% no-repeat }`.

**Forced colors.** A masked box is a background, and forced colors repaints backgrounds in the page's own ground, so the check would vanish. In the forced-colors block: `.plate-glyph:empty, .plate-use > span:empty { forced-color-adjust: none; background: CanvasText }`. AL's ruling governs if it differs.

**Rule 05.7's three shapes (14 marks on `s-05-7-correct`: the up triangle, the down triangle and the square, in the boxed `.ar` span).** Draw them as CSS boxes inside the fragment's own style, so no font and no file is involved:

- Keep the `.ar` box as it is (1 px edge in `currentColor`, 4 px side padding, the data label's type). Inside it write one empty `<i>` for each shape in place of each character: `<span class="ar" aria-hidden="true"><i class="dn"></i><i class="dn"></i></span>` for "Falls a lot", one `.dn` for "Falls a little", one `.sq` for "Little change", one `.up` and two `.up` for the rises.
- `.ar { display: inline-flex; align-items: center; gap: 2px; min-height: 18px }`. The box keeps today's height (13 px type at a line height of 1.4 is 18.2 px).
- `.ar i { display: block; width: 8px; height: 8px; background: currentColor }`.
- `.ar .up { clip-path: polygon(50% 0, 100% 100%, 0 100%); height: 7px }` and `.ar .dn { clip-path: polygon(0 0, 100% 0, 50% 100%); height: 7px }`. An 8 by 7 px triangle is the equal-sided one, so its weight matches the 8 px square beside it. The square is 8 by 8 px, drawn 1 px smaller a side than the triangles' base would suggest only if it looks heavy when I see it built; start at 8.
- The marks take each cell's label color through `currentColor`, as the characters do today, so every label ratio on the plate stands.
- The stage keeps its colors in forced colors (`.plate-stage` sets `forced-color-adjust: none`), so these need no forced-colors rule.

The alt text of the plate does not change: it already names the arrows in words.

## Requests

## Routine calls

## Not made

## Tested

## Not tested
