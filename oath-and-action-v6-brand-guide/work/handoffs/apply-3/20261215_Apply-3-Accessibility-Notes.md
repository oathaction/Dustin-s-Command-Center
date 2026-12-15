# Apply 3: accessibility notes (AL)

Oath & Action Brand Guide, Edition 06. December 15, 2026. Written by AL, the accessibility lead, for EV, EI, EP, ED, IDN and the main session. Started 21:04 UTC by the clock. Scratch: `S/a3/AL/`.

How to read a ruling: each one names the element, its markup and style, what a screen reader or a PDF's tags give, the criterion or house rule that decides it, and the proof its owner runs. Apply 1's and Apply 2's rulings stand (`work/handoffs/apply-1/20261210_Apply-1-Accessibility-Notes.md`, `work/handoffs/apply-2/20261210_Apply-2-Accessibility-Notes.md`). Class names are the engineer's to choose unless a ruling names one that exists today.

The text I quote: W3C, WCAG 2.2 (https://www.w3.org/TR/WCAG22/) and its Understanding pages for 1.2.5 and 1.4.3, fetched today, December 15, 2026, at 21:10 UTC (copies in `S/a3/AL/`).

## Status

- Rulings turn started 21:04 UTC.
- R1 to R3, the three that block others (EV's footer heads, EV and ED's script, EI's reset), written and measured, 21:11 UTC.
- R4 to R14 written: the reader's strip (EP), print (EP and ED), identity (IDN, EI, EV), 21:11 UTC.
- Rulings done for this turn. I wait for the main session to resume me for the check of the built work. Two questions for the main session are under "Requests", 21:11 UTC.
- Second turn, the check of stage 1 as built, started 22:46 UTC, on `S/look1/guide.html` (the strict build of 22:45 UTC) and the exports in `work/build/exports/phase-4/`. "The check, stage 1" lands under its own heading after "Rulings".
- **The check, stage 1, is written, 23:25 UTC: three Musts, all EP's, on the reading PDFs (M1 the explainer's and poster's first labels in capitals with no `/ActualText`; M2 the cover title's `/ActualText` loses its question mark; M3 the letter's inside address joins its lines). Five Shoulds (EP four, EV one). R1 to R4, R10 and R12 pass; R5 to R9 pass apart from the Musts; axe finds no real violation on the 41 changed plates.**

## Rulings

### R1. The footer's five heads: typed as read, drawn in capitals, no pixel moved (DR-490, AL2-1). For EV.

What is wrong today. `.ws-foot h2` takes the label style, whose `text-transform` is `uppercase`. Chromium 158 puts the transformed text in the accessibility tree: I measured `heading "OUR WORK"`, its text `"OUR WORK"`, the list it names `"OATH & ACTION"`, and the theme switch's group `"THEME"` (its legend holds the fifth `h2`). An `aria-label` on the `h2` alone does not mend it: the heading's name becomes "Our work" and its text child stays "OUR WORK", which a screen reader reads in browse mode. Typing the capitals into the markup gives "OUR WORK" too.

The form. Each head holds its words twice: once drawn and hidden from the tree, once in the tree and hidden from sight. The `h2` keeps its `id`, its `translate="no"` where it has one, and its style.

```html
<h2 id="{pid}-fg0"><span aria-hidden="true">Our work</span><span class="vh">Our work</span></h2>
```

```css
.ws-foot h2 .vh{text-transform:none}
```

1. **Where.** `footer()` in `web-site.mjs`, for the four groups' heads; and the legend's head in `theme_switch()` in `site-parts.mjs`, only where a caller passes `head` (the footer's copy; the menu's copy has no head and does not change): `<legend class="oa-theme-legend"><h2><span aria-hidden="true">Theme</span><span class="vh">Theme</span></h2></legend>`. Both words come from the same string, escaped once.
2. **The hidden copy uses the existing `.ws .vh` class** (`web-site.mjs` line 126). Every website page and every atlas page draws the footer inside `.ws` (the atlas's wrapper is `class="ws wa"`). If any page draws the footer outside `.ws`, stop and ask me.
3. **The one new rule is required.** `text-transform` inherits, so without `.ws-foot h2 .vh{text-transform:none}` the hidden copy is set in capitals and the tree reads "OUR WORK" again. I measured both: with the rule, `heading "Our work"`; without it, `heading "OUR WORK"`.
4. **What a reader then gets** (measured on a scratch page, Chromium 158): heading "Our work" with one text child "Our work"; the list named by `aria-labelledby` "Oath & Action"; the theme group "Theme". The drawn capitals are pixel for pixel the same as today's at 1440 and 390 px and at 1x and 2x (four pairs, no differing pixel).
5. **Decided by** DR-490, by name. No WCAG criterion fails today: the words are the same words, so 1.3.1 holds either way. The mend is for screen readers that spell a short run of capitals letter by letter.

The proof EV writes in its notes:
- **The tree, at 1440 and 390 px, light and dark, on every web and atlas page** (Chromium's `Accessibility.getPartialAXTree` on each `.ws-foot h2`, each `ul[aria-labelledby]` in the footer and the footer's `fieldset`): each heading's name and each list's name equals the head as typed in sentence case ("Our work", "The atlas", "Oath & Action", "Help", and at 1440 px "Theme"), and no text node in the footer's heads is all capitals. At 390 px the theme group is `display: none` (it stands from 64em), so four heads.
- **No pixel moved:** `apply_export_compare.py` prints "same" for every picture export of chapters 20 and 21, and the markup of each page moved in the footer's heads alone (a diff of the HTML exports shows only the added spans). On the guide's page, the footer plates' frames read at 1440 and 390 px before and after are the same picture.
- **Print:** the footer's lists do not print today (Apply 2's R8), so nothing to prove there.

### R2. The spoken docket number against WCAG 1.2.5 (DR-487). For ED and EV, with RL's F1.

The criterion, 1.2.5, Level AA: "Audio description is provided for all prerecorded video content in synchronized media." W3C defines audio description as "narration added to the soundtrack to describe important visual details that cannot be understood from the main soundtrack alone", and its Note 1 lists "actions, characters, scene changes, on-screen text, and other visual content". The Understanding page adds: "if all of the important information in the video track is already conveyed in the audio track, no additional audio description is necessary." The house reaches 1.2.5 by speaking, with no separate description track.

What the end frame shows (`phase4_ch23_build.py`, A38's `step`, `place` and the end frames' alts) and what the voice must carry:

| On the end frame | Spoken today | After DR-487 |
|---|---|---|
| The step, "Comment on the American Community Survey by January 4, 2027." | Yes, 56.0 to 59.6 s | Unchanged |
| The place line, "Go to Regulations.gov, docket USBC-2026-0760." | "Go to Regulations.gov." only | **The whole line, docket number included. This is the one fact the voice must add.** |
| The tagline, "A country that answers to its people." | Yes, 61.5 to 65.0 s | Unchanged, later by the new seconds |
| The L8 monogram (landscape) or the wordmark (upright) | No | Not required by the end frame: W3C exempts no logotype from 1.2.5, but the publisher is named in the video's title, its description and the transcript. See "Requests", item 1, for the name plate at 0:03 |

What the built script must do, for it to meet 1.2.5 at the end frame:
1. **Every character a listener needs to type the number, in order.** The four letters said one by one, the year, and the four digits with the leading zero said as "zero" (never "oh", which a listener can take for the letter O). The hyphens need not be said if RL's F1 finds that Regulations.gov's search finds the docket from "USBC 2026 0760"; if F1 does not confirm that, the voice says "dash" twice. RL's F1 sets the exact spoken form; this is the floor it must meet.
2. **Said while the frame shows it.** The spoken cue that holds the number starts and ends inside the end frame's time.
3. **The captions show the printed form**, "Go to Regulations.gov, docket USBC-2026-0760.", in one cue in each of the four files, with the number unbroken on one line. Add "USBC-2026-0760" to A38's `keep_whole` list so the kit checks it. Wide: 22 and 22 characters on two lines; upright: the same two lines, each under 26.
4. **The pace and length** as DR-487 sets them: 69 seconds, 183 said words or fewer at Rule 16.11's 160 words a minute, no approved sentence removed. `check-dimensions.py` and the kit check both. A said word is a word the voice says: the number counts as the words spoken for it (about eleven), however the script spells it.
5. **The transcript's "On screen at 0:56" line** drops the place line, since the voice now says it, and keeps the upright frame's wordmark. The transcript's step paragraph keeps the docket in print.
6. **Rule 23.12** returns to "Say every word on the frame aloud while it shows" with no exception, and its "Spoken" row to "Every word on the frame" (my Apply 2 R31, item 7). Its 65 seconds and 173 words become 69 and 183 (ED's words).

Whether the lengthened script meets 1.2.5 I judge in the check, from the built cue files, the script and the frames. A script that meets items 1 to 5 meets it at the end frame.

### R3. The proof for the shell's reset (DR-490, A2-EA-7). For EI.

The change, in `guide-shell.css` line 814, from `.code-stage :where(*, *::before, *::after) { box-sizing: revert }` to:

```css
.code-stage :where(*), .code-stage :where(*)::before, .code-stage :where(*)::after { box-sizing: revert }
```

Measured on a scratch page: the old rule leaves a stage's `::before` and `::after` at the shell's `border-box`; the new one reverts them to `content-box`. The specificity is (0,1,1), the same as a code set's own `.x::after`, so the set's own `box-sizing` wins where the set's style comes later in the page, as each plate's `<style data-oa-code-css>` does.

What I found on today's page (`S/build0/guide.html`, 1440 px): 29 code sets, 58 live stages, 40 pseudo-elements with content inside them, all `border-box` today. Six declare `border-box` themselves (the tracker's take-part disc, the two readers' "Go to" chevrons, each in two themes). The other 34 (the tracker's 30 step lines and 2 slashes, and the ID chip's 2 targets) declare nothing; each has no side edge or padding on a set width, so none should draw differently. That is the prediction the proof tests.

The proof must show, in EI's notes, each line with its numbers:
1. **`codeMatch` on every code set, before and after,** from `guide_check.js` on the built page at 1440 and 390 px: 29 sets and 58 stages each time, 0 bad, and each stage's result (same, or edges only) unchanged.
2. **Every pseudo-element, read in both places.** A scratch script in `S/a3/EI/` lists each `::before` and `::after` whose `content` is not `none` in every live stage, and the same one in codeMatch's pasted copy, with `box-sizing`, `width`, `height`, padding and border widths. After the change each pair agrees on all of them: 34 read `content-box` and 6 read `border-box`, in both places. Before the change the 34 differ in `box-sizing` alone.
3. **A plant that shows the rule reaches a pseudo-element.** In scratch, a code set whose `::before` has `width: 20px; padding: 4px; border: 2px solid`: under the old rule the live stage draws it 20 px wide and the pasted copy 32 px, and codeMatch flags it; under the new rule both draw 32 px and codeMatch passes. Write both results.
4. **Nothing else moved:** `git diff` of `guide-shell.css` shows the one selector; the strict build prints 0 warnings; every code plate's frame on the guide's page at 1440 and 390 px is the same picture before and after.

If item 2 finds a pseudo-element whose size changes, stop and tell the main session: that stage drew differently from its copy until today, and the mend moves its pixels.

### R4. The reader's strip in `currentColor` (AL2-2). For EP.

In `report-page.mjs`: `.rp-pacing{color:var(--oa-color-text-primary)}`, `.rp-pacing .rp-pc-n{fill:currentColor}` and `.rp-pacing .rp-pc-cur{fill:currentColor}`, in place of the two fills of `--oa-color-text-primary-on-newsprint`. The page blocks and their marks keep their tone classes.

The ratios: on Newsprint, Charcoal on Newsprint 13.29 to 1 (the same ink as today); on Charcoal, Newsprint on Charcoal 13.29 to 1, where today it is 1 to 1. The 13 px numbers need 4.5 to 1 (1.4.3) and the 3 px bar, which marks the pages in view, 3 to 1 (1.4.11: "Visual information required to identify user interface components and states"). In forced colors both follow the text color.

The proof: the export compare prints "same" for A44's pacing view (the light ink is the same Charcoal); and on the guide's page, with `.oa-spreads` on its light and dark stages and the strip's numbers shown (scripts off, or print media, where the stylesheet shows them), the computed `fill` of `.rp-pc-n` and `.rp-pc-cur` equals the stage's text color, with the ratio against the stage's ground written down for each.

### R5. The first label with its meaning, in a reading PDF (B11). For EP and ED.

1. **One paragraph.** The label's word, its colon and its meaning are one `p` (one `/P`), never split into a label element and a sentence element. The word may sit in its own `span` for its style. The first label is in the caption style, in its own case, so it needs no `/ActualText`. If DD's spec sets the word in capitals by a style, `pdf_tags.py --actual` gives it "Illustrative:" in its own case.
2. **Reading order.** The first label comes straight after the piece's title in the markup: after the cover's `h1` ("Who sets the hours?") on A44; after the explainer front's title on A45 (the short form, "Illustrative: we invented this bill and its hearing."); after the poster's headline and deck on A48, before the date and place. A reader then knows the piece is invented before any fact in it.
3. **Never furniture.** The label is not `aria-hidden` and not inside a drawing, so the `--ua` step does not mark it as an artifact. A later one-word label stands in the same paragraph as the thing it labels, or directly before it.
4. **Proof:** `pdf_tags.py --report` shows on page 1 a `/P` whose text begins "Illustrative:" directly after the title's heading; `pdftotext` gives the label's sentence whole on one run; veraPDF `--flavour ua1` passes.

### R6. Page 13's axis with its numbered list (B24). For EP and DV.

1. **The drawing is one figure.** S110's drawing keeps the six numbers on its axis and gives them no text in the tags: one `/Figure` with `/Alt`. The alt names the chart and says "Six events, numbered on the axis and listed in order under it." It does not repeat the six events.
2. **The list follows the figure** in the markup and the tags: one `/L` of six `/LI`, in time order, number 1 first. Each item shows its number once, then the event's words. Use either `<ol>` with the browser's own numbers and no typed number, or `<ol role="list">` with `list-style: none` and the number typed in a `span`; never both (Apply 2's R28 found the two numbers together). After `--ua`, each `/LI` holds `/Lbl` and `/LBody`.
3. **The numbers agree:** the drawing's number for each event is the list's number for it.
4. **Proof:** the tags report shows `/Figure` (with `/Alt`) then `/L` with six `/LI` on page 13; the extracted text reads each event once, in time order, with its number; veraPDF passes.

### R7. Page 19's two new blocks, with the slot read as a slot (DR-489). For EP and ED.

1. **"How to correct it":** a heading at the level page 19's other block heads use, then the slot's label in live text, "Waiting for our editor’s words", as its own `p`, then the slot's sentence in ED's words as a `p`. This is the About page's form (Apply 2's R6; `phase4_ch20_build.py` line 692). The label tells a listener the part waits; it makes no commitment. If the label is set in capitals by a style (as the site's `.ws-slot-k` is), `--actual` gives it in its own case. The dashed edge is drawing and becomes a layout artifact.
2. **"What comes next":** a heading at the same level, then its paragraph, with the one-word label "Illustrative" in that paragraph or directly before it.
3. **Order:** the two blocks in the order DD's spec draws them, top to bottom, then left to right.
4. **Proof:** the tags report shows on page 19, for each block, `/H<n>` then its `/P`s in that order, and the slot's label as text, not an artifact; veraPDF passes.

### R8. The two new slides and the letter's second sheet (B28). For EP.

1. **Slides, in the PDF.** On each new slide the title comes first in the tags, at the heading level the deck's other slides use, then the body in its drawn order, the Illustrative label with what it labels, and the source line last. The slide's number is a pagination artifact, as on the deck's other slides.
2. **Slides, in the `.pptx`.** Each new slide's title stands in the slide's title placeholder, so a screen reader and the outline find it. The shapes' order in the slide (the selection pane's order, which is the reading order) is title, body, label, source. A picture carries alt text; a shape that only draws is marked decorative. The text on Newsprint is Charcoal, 13.29 to 1. Proof: a `python-pptx` read of each new slide, printing each shape's order, its placeholder type and its alt text or its decorative mark.
3. **The letter.** The inside address on sheet 1 is read after the date and before the greeting, as one `p` with a break per line, with its one-word Illustrative label directly after it. The second sheet, a new export: its head line (the addressee, the date and "Page 2") names the sheet for a reader, so it is a `p`, read first; the letter's words continue with no word split across the sheets; the close and the signature end it. The file carries its own title and language, as every reading PDF does.
4. **Proof:** the tags report for A47 and for each sheet of the letter, and veraPDF on each reading PDF.

### R9. The poster's access line as an accessibility statement (FE3-18 over FE12-12). For ED and EP.

1. **The words** stay FE3-18's two sentences, as the builder took them: "The room is step-free. To ask for an interpreter or captions, write to us by Thursday, October 29, at oathandaction.org/workshop." The first says the fact a wheelchair user needs; the second says what a person may ask for, how, and by when. "Interpreter" covers both a spoken language and a sign language, so it stays one word. The date must fall before the event (RL's F3), and the line carries the Illustrative label, one word, since the poster's first label stands above it.
2. **Its place in the reading order:** straight after the date, time and place it qualifies, as one `p`, the web address in live text.
3. **Its look** is DD's: the 40 pt reading style on two lines, Charcoal on Newsprint, 13.29 to 1.
4. **Proof:** the tags report shows the line as a `/P` after the time and place; its words extract whole.

### R10. The kerning spans: the apostrophe (FE8-14) and, in stage 3, r with the letter after it (B26). For EP, EI and DD.

1. **Markup:** the span sits inside the word with no space on either side: `can<span class="k-ap">’</span>t`, `hou<span class="k-r">rs</span>`. The apostrophe stays U+2019.
2. **Measured** on a scratch page (Chromium 158): headings holding `chart<span>’</span>s`, `can<span>’</span>t` and `hou<span>rs</span>` give the names "The chart’s question", "You can’t wait" and "Who sets the hours?"; the tagged PDF's text, by `pypdf` and by `pdftotext`, reads the same words whole.
3. **Proof**, for each page and slide that carries a span: the extracted text of the reading PDF and of the `.pptx` reads each such word whole, and on the guide's page each heading's name reads it whole. In the `.pptx`, keep the word in one run if the deck's tool allows it; if a run must split, check the slide's text reads the word whole.

### R11. Two wordmark drawings in one masthead, one name (B30). For IDN in stage 1, EI and EV in stage 2.

Today the shell and the kit carry the 24 px and 16 px masters, each `role="img" aria-label="Oath & Action"`, and the style shows one by width, the other `display: none`. B30 adds the display master behind `@media (min-resolution: 1.5dppx)`.

1. **Keep today's form:** every drawing in the home link is an `svg` with `role="img"`, `aria-label="Oath & Action"` and `focusable="false"`, and the style displays exactly one at any width and density. Each drawing not shown is `display: none`, never `opacity`, a clip or an off-screen place, which leave it in the tree.
2. **Proof**, on the guide's shell and the kit's site masthead, at 1440 and 390 px, each at 1x and 2x: the home link's name is "Oath & Action" once, and the count of displayed wordmark drawings in it is 1. The same under print media. IDN shows this on the board's built mastheads.

### R12. The lockmark is never a control (FE2-16, Rule 08.2). For ED and EI.

The row's words are ED's. What they must hold, to match how the build draws the lockmark: the lockmark is never the content of a link, a button or a menu control, never takes focus, and has no pointer cursor and no hover state. Where it names the brand it is `role="img"` with its alt; where words beside it already name the brand it is `aria-hidden="true"`. Proof, in the check: no lockmark inside an `a`, `button` or `[role=button]` on any web, atlas or guide page, and none with a `tabindex`.

### R13. C6's floor against 1.4.3 and 1.4.11. For IDN, ED and EV.

In a hinge headline, B stands for the word "and": I rule it is text, so 1.4.3 applies. The logotype exception ("Text that is part of a logo or brand name has no contrast requirement") covers the wordmark, not a headline's ampersand. Every hinge style is large-scale text (H4's smallest is 20 px at extrabold, over 18.66 px bold), so the floor is 3 to 1. The heading's name carries the ampersand once as text.

| Where | B is | Measured | 3 to 1 |
|---|---|---|---|
| Title and section styles on Newsprint | Pillar Red with a 1 px Charcoal keyline inside | Red alone 2.96; the keyline against Newsprint 13.29 | Passes, by the keyline. W3C's Note 5: "A narrow border around the letter would be used as the letter." The keyline is why DR-330 passes |
| H3 and smaller on Newsprint | The headline's ink, Charcoal | 13.29 | Passes |
| Any hinge style on White | Pillar Red | 4.17 | Passes |
| Any hinge style on Charcoal | Pillar Red | 4.49 | Passes |

One limit for ED's row: red B on White (4.17) or Charcoal (4.49) is below 4.5 to 1, so it holds only at large-scale sizes. A B under 24 px, or under 18.66 px at bold, takes the headline's ink on every ground. No hinge style today is that small. 1.4.11 adds nothing here, since B is ruled text. Proof, in IDN's C6 board card: the ratios above measured on the drawn pixels of each sample, with the keyline's width in device pixels at 26 and 32 px.

### R14. Forced colors and the light contrast theme on a candidate master. For IDN.

1. **Each candidate draws its ink in `currentColor`,** and its red through the variable the renderers set today (`--amp`, `--lever`), so a page can turn both to the system's text color. No candidate holds a hard-coded hex fill.
2. **Proof**, on a scratch web page that places each candidate as the kit does: under Chromium's forced colors (`forcedColors: 'active'`), light and dark, every ink pixel of the mark computes to the system text color and the mark stays whole against the ground. In the guide's light contrast theme the mark's ink against its ground measures 3 to 1 or more, the floor of 1.4.11 for a graphic. Write the ratios and attach the captures to the board's cards.

## The check, stage 1

Read on the guide's page `S/look1/guide.html` (the strict build of 22:45 UTC), the exports in `work/build/exports/phase-4/` and the start's copies in `S/start/`. The tag trees were read by my own walker, `S/a3/AL/chk/tree.py`, which uses `pdf_tags.py`'s own reader of marked content and prints each structure element with its page, its `/Alt`, its `/ActualText` and the words under it. Browser scripts and their outputs are in `S/a3/AL/chk/`. Chromium 158.

### Musts

| # | Owner | Where | What is wrong | The exact fix | Proof |
|---|---|---|---|---|---|
| M1 | EP | The explainer's first label (A45, reading PDF, page 1) and the poster's (A48, reading PDF) | Each reads "ILLUSTRATIVE: we invented …" in capitals: the label's word is set in capitals by a style and carries no `/ActualText`. R5, item 1, asked for its own case | Pass the label's word in its own case to the reading file's last step for A45 and A48, as A44 does: `o.actual` gains `"Illustrative:"` (with the colon, as the run is drawn), so `pdf_tags.py --actual` writes `/ActualText` "Illustrative:" on that run | The tag tree of page 1 of each file shows the label's run with `/ActualText` "Illustrative:", and the whole paragraph reads "Illustrative: we invented …" |
| M2 | EP (with `pdf_tags.py`) | The brief's cover (A44, reading PDF, page 1): the title's `/H1` | Its `/ActualText` is "Who sets the hours", with no question mark, so a screen reader and a copy lose that the title is a question. Cause: `heading_actual()` maps own-case words by their letters alone (`want = {_letters(x): x ...}`), and page 7's heading "Who sets the hours" shares the cover title's letters, so the later entry wins | In `heading_actual()`, where two own-case entries share their letters, take the one whose punctuation matches the element's own text (compare after turning no-break spaces into spaces); where the element's text already equals an entry after that change, write no `/ActualText` | The tree shows `/H1` "Who sets the hours?" on page 1 and page 7's `/H3` "Who sets the hours"; the outline keeps "Who sets the hours?" |
| M3 | EP | The letter's inside address (A49, reading PDF, page 1) | The tags join its lines with no space: "Chair WhitcombThe committee hearing H.99011State House, Boston, MassachusettsILLUSTRATIVE". `line_spaces()` mends a paragraph only when its kids are marked content alone. This paragraph has five structure kids (`/NonStruct`), one for each line's span and one for the label | Write the address as one `p` whose lines are bare text separated by `<br>`, with no element round a line, and move its Illustrative label into its own `p` directly after it (R8, item 3, put it "directly after"). `line_spaces()` then writes the address's `/ActualText` with a space at each line break. If a line must keep a span for its style, `line_spaces()` must instead read through `/NonStruct` kids whose own kids are marked content | The tree shows the address as "Chair Whitcomb The committee hearing H.99011 State House, Boston, Massachusetts" and the label as its own `/P` after it |

### Shoulds

| # | Owner | Where | What is wrong | The exact fix |
|---|---|---|---|---|
| S1 | EP | The first labels on the brief's cover and the poster, in their reading PDFs | The label shares one `/P` with the kicker above it, and the tags join the two with no space: "Report · The Public RecordIllustrative: …" (A44), "ACT · HOW TO TAKE PARTILLUSTRATIVE: …" (A48). The same join stands on every page head and on the one-word labels across A44 to A49, and it stood so at the start, so only the two first labels are this chat's | Give the first label its own `p` after the kicker on A44's cover and A48's front, so the label is one paragraph alone (R5, item 1). Write one register row for the older joins (the kicker and its one-word label on every page head) |
| S2 | EP | The reader's "Page 13 as text" (`c-24-report-reader.css`) | The six events' `ol` takes the browser's 40 px indent; the style indents `ul` alone, at 1.25em. Measured: the items start 40 px in at 1440 and 390 px, 310 px wide at 390 px, no sideways scroll on the page. It fails no criterion: 1.4.10 and 1.4.12 hold, and the browser's numbers are read once. It reads as a different list style from the page's others | `.oa-spreads-words ul, .oa-spreads-words ol { padding-left: 1.25em }` |
| S3 | EP and ED | Page 19, "What comes next" (A44's reading PDF and the reader's text) | R7, item 2, asked for the one-word Illustrative label in the block or directly before it. As built the block has none; the page's head label ("About this brief", Illustrative) covers the whole page, so no reader takes the plan for a fact. DR-489 is met | Either add the one-word label after the block's heading, as the poster's lines carry theirs, or keep the page's label and say in Rule 24.12's row that page 19's label covers its blocks. The editor and the design director choose |
| S4 | EP | Page 9's key and page 13's list in A44's reading PDF | Each number is read once, as ruled. The tags then join the number to the first word with no space ("1Evidence line", "1December 9, 2025"); the start had "1 Evidence line". Text to speech reads "1December" as "one December", so nothing is lost | Write a space after the number in the markup, inside the same span, where the page's style draws the gap by a margin; or let `line_spaces()` treat the number's run as a run of its own |
| S5 | EV | The footer's heads, copy and paste | Selecting a head and copying gives "OUR WORKOur work" on every page (R1's own "Not tested" item; measured now) | `.ws-foot h2 .vh{text-transform:none;user-select:none}`. Prove that no pixel moves and the tree is unchanged. Or leave it as it is and write a register row: copying a footer's head is rare |

### Item by item

**1. R1, the footer's heads (DR-490, AL2-1): passes.** I read the tree on three pages, the About page, the Act page and the atlas's loop R18, at 1440 and 390 px, light and dark (12 readings, `foot.cjs`). At 1440 px: five headings "Our work", "The atlas", "Oath & Action", "Help", "Theme"; four lists named by the first four; one group "Theme", from the legend's head. At 390 px: the first four headings and lists; the theme group is `display: none`, so it is out of the tree. No heading's name is in capitals. This agrees with Engineer V's 40 of 40, which also showed the start's pages fail 0 of 40 by the same script. Engineer V's export compare shows every picture of chapters 20 and 21 the same, apart from the three app icons FE2-10 moved; I did not repeat it. Copying gives both copies of the words (S5).

**2. R2, the spoken docket number (DR-487): passes against 1.2.5 at the end frame, and against 1.2.3.** As built: both cue lists end on "Go to Regulations.gov, docket USBC-2026-0760." as one cue of two lines (59.5 or 59.6 to 65.5 s), the number unbroken on its line, then the tagline to 69.0 s. That is the same in the two `.srt` and the two `.vtt` files. The step, the place line with the number, and the tagline are each spoken while the end frame shows (from 0:56 to the end), so every fact the end frame prints reaches the soundtrack. That meets 1.2.5 at the end frame by W3C's own note: "if all of the important information in the video track is already conveyed in the audio track, no additional audio description is necessary." Rule 23.12 as built: "Say every word on the frame aloud while it shows, a docket number included", and its Spoken row says how: "each letter by its name, the year as a year and every other figure one at a time, with a pause at each hyphen". That is the main session's form of 21:14 UTC. The kit counts the said number as 10 words (`check-dimensions.py` line 299). The build measured 183 spoken words in 69 s, 159.1 a minute, under Rule 16.11's 160. The transcript (1.2.3) prints the 0:56 words with the number, drops the place line from "On screen at 0:56" (now only the upright frame's wordmark), and keeps the step paragraph with the docket. The video is not made, so no voice has read it; the 0:03 name plate stays register row AL3-1.

**3. R3, the shell's reset (DR-490, A2-EA-7): passes on Engineer I's proof; my repeat is below.** Engineer I's notes give all four items R3 asked for, with figures: codeMatch 29 sets and 58 stages, 0 bad, at four widths before and after, with no stage's result changed; the 40 pseudo-elements read 34 `content-box` and 6 `border-box` in both places after, with 4 stages that differed before in `box-sizing` and the height that follows from it; the plant flagged under the old rule and passing under the new; 58 of 58 code frames byte for byte the same. The rule is on the built page in R3's form. My repeat of item 2, live side only, on the built page at 1440 px: 29 code sets; 40 pseudo-elements with content in the live stages, 34 `content-box` and 6 `border-box`. That is Engineer I's count.

**4. R4, the reader's strip (AL2-2): passes.** As built: `.rp-pacing{color:var(--oa-color-text-primary)}`, and `.rp-pc-n` and `.rp-pc-cur` take `fill:currentColor`. On the guide's page (A44's pacing plate, the only strip the page draws; the reader's code stages draw none): on its Newsprint stage the numbers and the bar compute to rgb(18, 18, 18), Charcoal, 13.29 to 1. With the strip's art set dark by script, as AL2-2 was found, the ground computes to rgb(18, 18, 18) and the numbers and the bar to rgb(220, 217, 210), Newsprint, 13.29 to 1, where the start gave 1 to 1. The 13 px numbers clear 4.5 to 1 (1.4.3), and the 3 px bar clears 3 to 1 (1.4.11). Engineer P measured the same figures at 1440 and 390 px (its Tested list). No pacing picture is among the exports, so no picture compare applies; the plate's light ink is the same Charcoal as before.

**5. R5 to R9, the reading PDFs (`pdf_tags.py --report` on each file, exit 0, and my tree walker):**
- *The brief's cover label (R5):* one `/P` after the `/H1`, reading "Illustrative: we invented everything in this brief, from the town to its figures, to show how a brief works." in its own case. It passes R5's order and case, with S1's join to the kicker. The `/H1`'s `/ActualText` drops the question mark (M2).
- *Page 9's key:* each of the eight entries reads its number once, then its name and its meaning ("1Evidence line its kind and its record"). No hidden twin. Passes, with S4.
- *Page 13 (R6):* one `/Figure` whose `/Alt` is "A timeline from December 2025 to January 2027. Six events, numbered on the axis and listed in order under it.", then one `/L` of six `/LI` in time order, 1 to 6, each with its number once. Each `/LI` holds an `/LBody` and no `/Lbl`, which PDF/UA allows, and veraPDF passed it in Engineer P's run. Passes.
- *Page 19 (R7):* `/H3` "How to correct it", `/P` "Waiting for our editor’s words" as live text in its own case, `/P` with the slot's sentence; then `/H3` "What comes next" and its `/P`. The slot reads as a slot. Passes, with S3.
- *The explainer's first label:* "ILLUSTRATIVE: we invented this bill and its hearing." directly under the heading "03 The bill", in capitals (M1).
- *The poster:* the label with its meaning follows the headline and the deck, in capitals and joined to the kicker (M1, S1). The access line (R9) is one `/P` after "Meeting Room", in FE3-18's words, with its one-word label after it: passes.
- *The two new slides, PDF (R8):* the section slide reads its label "WHICH PRIMARY", then its `/H2` title, then its foot; the ask slide reads "WHAT YOU CAN DO", its `/H2` title with the date, the hearing's line and its foot. The kicker before the title and the foot as text are the deck's form on every slide, at the start too. Passes as the deck's form.
- *The two new slides, `.pptx` (R8):* read with `python-pptx`. Each new slide's title is in the title placeholder and is the first shape. The section slide then holds the decorative lockmark, the header, the number "02" and the foot. The ask slide holds the header, three decorative shapes (card, band, rule), the day "14", "Monday / December 2026", the hearing's line and the foot. Pictures carry alt text or a decorative mark. Passes.
- *The letter (R8):* sheet 1's tags: the sender's line, the date, the inside address, the greeting, the body, the close. The address is in the right place and its lines are joined (M3). The second sheet is a picture export (`20261215_Letterhead-Second-Sheet-Proof-1632x2112.png`), not a reading PDF: Engineer P's routine call keeps the reading file to one sheet. R8, item 3's tags for sheet 2 do not apply, and the plate's alt carries it.
- *The reader's "Page N as text", pages 10, 13 and 19, at 1440 and 390 px (`reader2.cjs`):* each page's words read in order. Page 13 gives the figure's sentence as a paragraph, then a list of six items with the browser's numbers and no typed number, so each number is read once; the `ol` question is S2. Page 19 gives the four headings with "How to correct it" followed by the slot's label and sentence. No sideways scroll at either width.

**6. R10, the apostrophe spans: pass.** On the guide's page the four `.rp-apos` spans stand only inside drawn pages, which are `inert` and `aria-hidden`; the reader's words as text drop the span (`report-page.mjs` line 1719); the reading PDFs read each word whole ("chart’s" on page 9's `/H2`, "can’t" on the deck's third slide and in the `.pptx` title). Copy from the guide's text keeps the word whole, since the span holds the apostrophe alone, with no space.

**7. R12 and FE2-16, Rule 08.2's row: passes.** As built: "Never a control: The lockmark is never a link, a button or a menu icon. Many apps use nine dots for a menu, so give the lockmark no pointer and no hover state, and draw no control near it with dots". No lockmark stands inside a link or a button, or carries a `tabindex`, on any of the twelve HTML exports (a parser over each file).

**8. axe on the changed plates: passes, with one false finding set aside.** 41 plates in chapters 03, 04, 10, 12, 23, 24 and 25 differ from the start's page (a compare of each plate's markup between `S/build0/guide.html` and `S/look1/guide.html`). Chapters 08 and 18 changed in rule text alone, with no plate. A whole-page axe run on all 41 at once did not finish in 25 minutes on the 15.6 MB page. So I kept only the 41 plates in the page (`axe2.cjs`) and ran axe 4 on each plate's figure, at 1440 and 390 px. The `region` rule was off, since the page's landmarks were gone (`axe2.out`). Result: 0 violations on 40 plates at both widths. On `s-12-watermark-correct`, axe reported one `color-contrast` failure, 1.83 to 1 for the word "Track" (#a3a19c) against Newsprint. That reading is my method's fault: on the whole page the word stands on the plate's Charcoal block, 7.26 to 1, and axe run on that figure in the whole page found no violation. Moving the plates out of their sections made axe read the wrong ground. axe left some `color-contrast` nodes as "incomplete" (text over a picture or a gradient it cannot read): on `s-12-pattern-correct`, both watermark plates, `s-23-11-correct`, `s-23-15-correct`, `s-24-2-correct`, `-6-`, `-9-`, `-11-`, `-12-` and `s-24-opener`. I did not measure those by pixels. Not reached: the plates in both themes (the guide's page forces light, DR-204, so a dark reading would need each code stage alone), and the guide's rule text and tables around the plates.

**My own conduct.** One browser run (`reader.cjs`, about 22:50 UTC) started in the same call as a gate read that said "WAIT: 2 browsers open". It ran three short page loads and closed. Every later run waited for "OK to open one" in its own call.

## Requests

1. **Main session, for Dustin by name if you agree: the name plate at 0:03 under 1.2.5.** W3C's Note 1 lists "characters" among what audio description carries. The name plate, "Dustin Cathcart, Founder and Editor, Oath & Action", shows at 0:03 and nobody says it; the caption's "Dustin Cathcart:" is a speaker tag for the captions, which a listener who cannot see never meets. DR-487 settles the end frame only. Saying the host's name and role costs about seven words, which 69 seconds at 160 words a minute does not hold beside the approved script (183 of 184). Level A (1.2.3) holds, since the transcript prints the plate. My recommendation: leave the 69-second cut as Dustin set it, and write a register row so the next video speaks the host's name in its first line. I wrote the row under "Not made" (AL3-1).
2. **Main session: R13's limit.** C6 says H3 and smaller "stay red on White and Charcoal". That holds for every hinge style today. If a hinge B is ever set under large-scale size, it needs 4.5 to 1, which red on White (4.17) and Charcoal (4.49) do not reach. I asked ED to put the limit in Rule 04.3's row; if you read that as more than C6 names, tell ED to leave it out.

## Routine calls

- D5-xxx | R2: the docket's leading zero is said as "zero", and the hyphens are said only if the record's search needs them | A listener can hear "oh" as the letter O; RL's F1 decides whether the search needs the hyphens
- D5-xxx | R13: ampersand B in a hinge headline is text under 1.4.3, not a logotype | It stands for a word of the headline
- D5-xxx | R11: the wordmark's drawings keep one name each, with one displayed at a time | Today's proved form; a single name on a drawing that may be hidden would lose the name

## Not made

| Code | Source | Where | What is wrong | Suggested fix | Why not made | Status |
|---|---|---|---|---|---|---|
| AL3-1 | AL, rulings, 21:11 UTC | The video's script, A38 and A21 (`phase4_ch23_build.py`), the name plate at 0:03 | The plate shows the host's name and role and nobody says them; WCAG 1.2.5's audio description covers "characters" | Speak the host's name and role in the script's first line, in a later cut with room for it | DR-487 settles the end frame at 69 seconds and 183 words, and the plate's words do not fit beside the approved script | Open, for the main session (Requests, item 1) |

## Tested

- Chromium 158's accessibility tree, on scratch pages in `S/a3/AL/` (`heads.html`, `heads2.html`): a head in capitals by a style, with an `aria-label`, typed in capitals, and in R1's form, as a heading, a legend's group and a list's name. Pixels of R1's form against today's at 1440 and 390 px, 1x and 2x: no differing pixel.
- The shell's reset, old and new, on a scratch page (`reset.html`, `reset2.html`): the pseudo-elements' `box-sizing` under each, and a set's own declaration against the new rule.
- Every pseudo-element with content in every live code stage of `S/build0/guide.html` at 1440 px: 29 sets, 58 stages, 40 pseudo-elements, their `box-sizing` and sizes; each set's CSS read for its own `box-sizing`.
- The kerning spans (`kern.html`): the headings' names, and the text of a tagged PDF from Chromium by `pypdf` and `pdftotext`.
- Contrast ratios computed from `tokens.css`'s palette: Charcoal and Newsprint, Charcoal and White, White and Prussian, Pillar Red on Newsprint, White and Charcoal.
- W3C's wording for 1.2.5, the audio description definition and its notes, 1.3.1, 1.3.2, 1.4.3 with its Note 5 and the logotype exception, and 1.4.11, fetched today.

- The check (22:46 to 23:25 UTC): the footer's tree on three pages, 1440 and 390 px, light and dark, and a copy of a head (`S/a3/AL/chk/foot.cjs`); the four caption files, the transcript and Rule 23.12 as built; the shell's rule on the built page and its live pseudo-elements; the strip's computed fills on both grounds; `pdf_tags.py --report` on the five reading PDFs, and the tag tree of A44's pages 1, 9, 13 and 19, A45's, A48's and A49's page 1 and the whole deck, against the start's files for the labels; the `.pptx` by `python-pptx`; the reader's text of pages 10, 13 and 19 at 1440 and 390 px, with the `ol`'s indent; the apostrophe spans' places on the guide's page; Rule 08.2's row; a parser for lockmarks inside controls on the twelve HTML exports; axe on the 41 changed plates at 1440 and 390 px.

## Not tested

- Any screen reader. Every reading here is Chromium's accessibility tree.
- Firefox and Safari: I did not measure what their trees give for R1's form or for today's capitals.
- In the rulings turn: what copy and paste gives from the footer's heads (measured in the check: both copies, S5), and any change in the real renderers or the built guide.
- Regulations.gov's search with the docket number typed without hyphens (RL's F1).
- `codeMatch` itself: I read its code and Engineer I's results, and repeated only the live side of R3's item 2.
- The `.pptx` reading order in PowerPoint or any screen reader.
- Forced colors and the light contrast theme on any candidate master: none existed when I wrote R14.
- The check: any screen reader on the reading PDFs. The tag trees are read by my walker and `pdf_tags.py`; I did not open them in Acrobat or any reader, so how a reader speaks a joined run ("RecordIllustrative") is inferred from the tags.
- The check: veraPDF. I relied on Engineer P's runs and ran none.
- The check: `apply_export_compare.py`. I relied on Engineers V's and P's compares.
- The check: axe's "incomplete" contrast nodes, the plates in the dark theme, and the guide's rule text around the plates (item 8).
- The check: the reader's pages at 360 px and 200 percent text, and the footer on the pages I did not open (seven of ten; Engineer V read all ten).
- The check: the video. It is not made, and no voice has read the number.
- The check: forced colors on the built footer and the strip.
