# Apply 3b: accessibility notes (AL)

Oath & Action Brand Guide, Edition 06. December 29, 2026. Written by AL, the accessibility lead, for ES, EK, EM, ED and the main session. Scratch: `/tmp/claude-0/s/430769914178/scratchpad/a3b/AL/`.

R1 to R14 are in `20261215_Apply-3-Accessibility-Notes.md` and stand. These rulings go on from them as R15 and R16.

## Status

- 18:34 UTC: run started. Brief, role file, rules 1 to 20, R10 to R14, Spec 17 and the seven lockup names read.
- R15, R16 and "For the engineers" are written and final, 18:37 UTC. No file but this one is changed. I wait for the main session to resume me for the check of the built stage 2.

## Rulings

### R15. The pair after r in one span (B26, Spec 17). For stage 3: EK in the kit, and whoever writes the guide page's helper.

It is one rule with R10's apostrophe: the span belongs to the drawing, and a reader gets the word as if the span were not there. Item 5 asks more of a reading PDF than R10 did, and it covers the apostrophe's span too.

**1. The markup.** `hou<span class="k-r">rs</span>`. The class name is the engineer's. Spec 17's inline style is also fine.

| The span | |
|---|---|
| May carry | A class, or a style with `letter-spacing` and `margin-right` alone |
| Never carries | `role`, any `aria-*`, `lang`, `title`, `tabindex`, `translate`, an `id`, `::before` or `::after` content, or `!important` on its spacing (a reader's own text spacing must win, WCAG 1.4.12) |
| Its display | `inline`. `inline-block` can put a space inside the word's name |
| Its text | `r+` and one letter. No space, soft hyphen, line break or other mark, and no white space in the source on either side |
| The block round it | No `aria-label` to mend the word. The heading's name comes from its own text |

**2. Where the helper must not reach.**
- It reads text between tags and outside character references. A plain search for r and a letter would cut `&rsquo;`, `&larr;` and `&hearts;`. The helper must skip `&…;` as well as `<…>`.
- It never spans a tag boundary (`r</b>e`) or an r with a soft hyphen after it. Both stay unwrapped.
- The apostrophe's helper runs first and the pair's second. The other order puts a tag before the ’ in "chart’s", and the apostrophe's helper then misses it.
- It runs last, on the markup being drawn. It never runs on a value that becomes an `alt`, `aria-label`, `title`, `data-*`, `id`, a PDF title or outline entry, a manifest line, a `.pptx` run, or a page's words as text.

**3. What a reader must still get, on a page.**
- *Screen reader:* the heading's computed name is the source's words, whole.
- *Copy:* the selection's plain text is the source's words, whole.
- *Find in page:* a whole word that holds a pair is found as typed.
- *The report reader's "Page N as text":* no kerning span at all. `report-page.mjs` unwraps `.rp-apos` there today, so it must unwrap the pair's span the same way, before `normalize()`. The run reader above it, which joins the apostrophe's pieces, must join the pair's too, so the kit's checks go on reading whole words.

**4. SVG text.**
- Where the drawing is one `role="img"` with a name, the name comes from the spec's words. The `tspan`s are not read, so they need nothing more.
- Where the text stays live, use `<tspan letter-spacing="0">rs</tspan>`. A margin does nothing on a `tspan`, so carry `{track}` as `dx` on a `tspan` round the letters after the pair, in the drawing's units (`{track}` × font size). At a line's end leave `dx` out.
- Neither `tspan` carries `x`, `y` or `dy`: an `x` or a `y` starts a new text chunk inside the word. Write no line break or indent between the `tspan`s, since SVG turns it into a space.
- Words set as outlines take no span. The file's name carries them.

**5. A tagged reading PDF.** I read today's approved files. Chromium writes every span as its own `/NonStruct`: page 9's heading in the brief is "a chart", "’", "s record can show.", with no `/ActualText` on the `/H2`. The slides' heading "… in one party can’t vote …" loses its space at the line break between "party" and "can", and only its `/ActualText` puts it back. The words are whole in an extraction, but B26 would cut far more of them, and it opens a fault:
- `line_spaces()` mends a line wrap only inside one leaf element. When a line wraps right after a pair, the wrap falls between two `/NonStruct` kids and the space is lost ("hours" + "of" would read as "hoursof"). `heading_actual()` mends a heading. Nothing mends a `/P`, such as a figure or a poster line.

So **each `/H1` to `/H6` or `/P` that holds a kerning span, the pair's or the apostrophe's, takes its whole words as `/ActualText`**, in their own case, with one space at each line break and no soft hyphen. `pdf_tags.py` writes it, from the same source words the page was drawn from. The rest of the element's text (a label or a number beside the display words) must be in that `/ActualText` too, since it replaces everything under the element. The spans' own `/NonStruct` elements carry no `/ActualText`, no `/Alt` and no `/Lang`.

A press PDF has no tags, so it needs nothing here. The `.pptx` takes its words from the source runs and gets no span; its runs must not split.

**6. The tests.** Build a list first: every drawn block that holds a kerning span, with its source words, taken from the spec and not from the page. White space is collapsed and a no-break space reads as a space, on both sides. Every row must match exactly.

| What | The test | Passes when |
|---|---|---|
| Markup, a page or an HTML export | Parse the file. For each span: its attributes, its text against `^r+\p{L}$`, the characters on either side | No attribute but class or style, no `!important`, a letter-only text, no white space added inside a word. Count of spans equals the count of pairs in the source's title, section and figure lines, less those item 2 leaves out |
| Broken references | Search the file for `&` followed by a tag before its `;` | None |
| Display | `getComputedStyle(span).display` | `inline` on every one |
| Screen reader | Chromium's full accessibility tree (CDP `Accessibility.getFullAXTree`): each heading's name. `textContent` does not prove this, since it cannot see a space the name gains | Name equals the source words. For a block that is no heading, its static text nodes joined with nothing between them equal the source words |
| Copy | Select the block, read `getSelection().toString()` | Equals the source words, a line break read as a space |
| Find | `window.find(word)` from the top of the page, for each different word that holds a pair | `true`, and the selection it leaves is that word |
| Text spacing | Set `* { letter-spacing: .12em !important }`, read the span's computed value | 0.12 em, so the reader's setting wins |
| Live SVG text | `textContent` of each `<text>`, and the attributes of its `tspan`s inside a word | Words whole; no `x`, `y` or `dy` inside a word |
| Reading PDF, tags | Walk the structure tree: each element in the list | `/ActualText` present and equal to the source words |
| Reading PDF, copy and search | `pdftotext` and `pypdf`: search for each word | Each found whole, as often as before stage 3. No new joined words: the word lists before and after stage 3 must match |
| Reading PDF, standard | veraPDF `--flavour ua1` | Passes |
| `.pptx` | Each run's text | No run ends or begins inside a word |

On the guide's page the plates are `inert` and `aria-hidden`, so for a plate only the markup, references and display rows apply. The accessibility, copy and find rows apply to the guide's own headings and to the kit's HTML exports.

### R16. Names for the seven lockup files (C3). For EM, EK and ED.

**The seven names are confirmed as written.** A lockup drawn in White takes the same name.

| File | Name when it is a page's own mark |
|---|---|
| L4, L5 and L6 | "Oath & Action. A country that answers to its people." |
| L7, Explain | "Oath & Action, Explain" |
| L7, Track | "Oath & Action, Track" |
| L7, Connect | "Oath & Action, Connect" |
| L7, Act | "Oath & Action, Act" |

Each says the words the drawing shows, in reading order (WCAG 1.1.1, 1.4.5). The pillar's word is typed in its own case, so no screen reader spells it out from capitals (R1). The lockmark in L6 and the hairlines add nothing to say.

**As a page's own mark:**
1. One element carries the name: `role="img"` with `aria-label` on inline SVG, or `alt` on an `img`. Everything inside it is hidden or unnamed.
2. It never says "logo", "lockup", "L7", "master" or the ground's color.
3. If the tagline also stands beside it as live text, the name is "Oath & Action" alone, so the line is heard once.
4. Inside a home link, the link keeps the name the page gives it today ("Oath & Action, home" in the kit), and that name must contain "Oath & Action" (WCAG 2.5.3). If the mark is L7, the link's name also holds the pillar's word.
5. L7 is a mark, never the page's `h1`. The page keeps its own heading as text.

**As a specimen on a guide plate:** the name says which lockup is shown, then its words, because the reader is there to learn the lockup. The form is "Oath & Action, L<number>: <what it is>, <its words>." Today's names in `l4()`, `l5()`, `l6()` and `l7()` do this and **stand as they are**; placing the new files changes no name on a plate. When one file replaces the pieces, the name stays on the one outer element and the SVG inside is `aria-hidden="true"`. A mock page inside a plate that wears a lockup as its own mark takes the first table's name.

**Never let the file's own `<title>` through.** The landed files' titles are production notes with finding codes ("L7, section masthead for Track, master file (C3, findings FE2-07 …"). Inline, that title is what a screen reader would say and what a mouse would show as a tooltip. `svg_inline()`, `svg_file()` and the kit's `mark()` all strip it when they place a file inline, so place the seven through them.

**Proof:** in the built page or export, each placed lockup gives one named image with the exact name, no `<title>` in the markup, and no text "findings" or "master file" in the accessibility tree.

## For the engineers

R11, restated with R-A, for the guide's masthead, the colophon's lockmark, the copyable masthead and the kit's mastheads and footers:

1. **Form.** Every drawing stands in the markup, and the style shows exactly one; the others are `display: none` (never `opacity`, a clip or an off-screen place). In a masthead each drawing has `role="img"`, `aria-label="Oath & Action"` (or the name that masthead's mark has today) and `focusable="false"`. In the colophon and the kit's footers the lockmark stands beside the tagline, so every one of its drawings keeps today's `aria-hidden="true"` and adds no name.
2. **Switch.** The smooth drawing is the default; the pixel master shows under `@media (resolution: 1dppx), (-webkit-device-pixel-ratio: 1)`; at 16 to 19 px tall the 16 px master stays until `(min-resolution: 2dppx)`. The width rule and the density rule must agree at every step, so no pair shows two or none.
3. **Count on screen:** 1 displayed drawing for each mark, and the home link's name once, at 1440 and 390 px, at 1x, 1.5x and 2x.
4. **Count in print:** 1, the smooth drawing, for every mark that prints. The guide's own masthead is hidden in print, so its count is 0 and its colophon's is 1. Prove it on a PDF from `page.pdf()` as well as under print media, since a printed page may answer the 1x query (see Requests, 1).
5. **Forced colors:** the same counts. The shown drawing is `CanvasText` throughout, ampersand and lever included, so each new drawing must carry the class the forced-colors rule names (`.wm`, `.sign-mark`, `.oa-masthead-amp`, and the kit's own).

## Requests

1. **Main session, on R-A in print (ES and EK build it).** R-A says the smooth drawing serves print, but its query names no medium. If Chromium answers `resolution: 1dppx` when it prints, the pixel master would print. I have not run it. ES or EK tests one `page.pdf()` first. If the pixel master shows, the fix is `screen and` before each half of the query, which leaves every screen as ruled. The end mark (`END_CSS`) has the same query and is outside this chat's named changes, so it would be a register row.
2. **EK, for stage 3: `pdf_tags.py`** needs the change in R15, item 5. It moves no pixel.
3. **ED: row K2 is final as drafted.** Its sentence matches R15.

## Routine calls

- D5-xxx | R15: a heading or paragraph in a reading PDF that holds a kerning span takes its whole words as `/ActualText` | Chromium writes each span as its own element, and a line that wraps after one can lose its space
- D5-xxx | R15: the pair's span carries no role, `aria-*` or `lang`, and the block no `aria-label` | The words stay the one source of the name, as for the apostrophe (R10)
- D5-xxx | R16: the seven lockup names are confirmed, and the guide's specimen names stand | Each says the drawing's own words; a plate also says which lockup it shows

## Not made

| Code | Source | Where | What is wrong | Suggested fix | Why not made | Status |
|---|---|---|---|---|---|---|
| AL3b-1 | R16 | The `<title>` of the seven landed lockup files, `work/build/assets/identity/lockups/20261229_L4` to `L7` | A person who downloads a file and pastes it into a page gets a production note with finding codes as its name and tooltip | Set each title to the file's name in R16 and move the note to a comment; it moves no pixel (DR-506's form) | The masters are landed and locked, and no answer names their titles | Open |
| AL3b-2 | R16 | The brief's back strip (A44), `strip_read_aloud` in `phase4_ch24_words.py`: "Oath & Action, our editorial signature: A country that answers to its people." | It says "our editorial signature", words the strip does not show, where R16's name is shorter | "Oath & Action. A country that answers to its people." | It fails no criterion, and no answer names a change to it | Open |

## Tested

- In the slides' reading PDF, the `/H2` "A voter enrolled in one party can’t vote …" has no space between its pieces "party" and "can", where its line breaks. Its `/ActualText` puts the space back. This is the loss R15, item 5, guards against, and a `/P` has no such mend.
- The structure trees of three approved reading PDFs (the brief, the slides and the poster, in `work/build/exports/phase-4/`), by my walker `span_tree.py` in my scratch: in the brief, each kerning span is its own `/NonStruct`, and the two headings I read that hold one carry no `/ActualText`. My walker found no apostrophe span on the poster.
- `pdftotext` on the brief and the slides: "chart’s" and "can’t" extract whole with the apostrophe's span in place.
- Read in the source, not run: the apostrophe's helpers and the unwrapping step (`report-page.mjs`, `slide-deck.mjs`), `line_spaces()` and `heading_actual()` (`pdf_tags.py`), the lockup functions (`stage_a_identity_s03.py`), the shell's masthead, colophon, print and forced-colors rules, and the opening titles of the seven L4 to L7 files.

## Not tested

- The pair's span itself, on any page or export: stage 3 is not built. R10's scratch measure of `hou<span>rs</span>` in December, on Chromium 158, gave the whole word in the name and in the PDF's text.
- The lost space in a `/P` after a pair: I infer it from the slides' heading and the code of `line_spaces()`, and have no built `/P` that shows it.
- Whether Chromium answers `resolution: 1dppx` in print.
- Any real screen reader. VoiceOver on an iPhone may stop at each text piece of a line that is no heading; this container cannot show it.
- A browser's own translation of a page with these spans.
- No browser ran in this turn.
