# Apply 3b: accessibility notes (AL)

Oath & Action Brand Guide, Edition 06. December 29, 2026. Written by AL, the accessibility lead, for ES, EK, EM, ED and the main session. Scratch: `/tmp/claude-0/s/430769914178/scratchpad/a3b/AL/`.

R1 to R14 are in `20261215_Apply-3-Accessibility-Notes.md` and stand. These rulings go on from them as R15 and R16.

## Status

- 18:34 UTC: run started. Brief, role file, rules 1 to 20, R10 to R14, Spec 17 and the seven lockup names read.
- R15, R16 and "For the engineers" are written and final, 18:37 UTC. No file but this one is changed. I wait for the main session to resume me for the check of the built stage 2.
- Second turn, the check of stage 2 as built, started 21:30 UTC, on the clean build of commit 42d25494 and the exports in `work/build/exports/phase-4/`.
- **The check, stage 2, is written, 21:59 UTC: no Musts, one Should (EK).** It stands under its own heading after "For the engineers".
- Third turn, the check of stage 3 as built, started 00:17 UTC on December 30, on `S/close4/guide.html` and the exports in the tree.
- **The check, stage 3, is written, 00:19 UTC: no Musts and no Shoulds.** R15 holds with Spec 17b's change.

## Rulings

### R15. The pair after r in one span (B26, Spec 17). For stage 3: EK in the kit, and whoever writes the guide page's helper.

**Changed by Spec 17b (the brief, section 3.5), and it holds:** the span holds one letter, the r alone or a letter the font kerns against it right before it, and its style holds `letter-spacing` alone. Where the text below says `r+` and one letter, or `margin-right`, or `dx`, read it by that form. Everything else stands.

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

## The check, stage 2

Read on `S/clean2/out/guide.html` (the clean build of commit 42d25494) and the exports, in Chromium 159. Scripts and outputs are in `S/a3b/AL/`.

### Musts

None, for EM, ES or EK.

### Shoulds

| # | Owner | Where | What is wrong | The exact fix | Proof |
|---|---|---|---|---|---|
| S1 | EK | The site's masthead from 48em, both L3 drawings (`.ws-l3`, `.ws-l3--d`; `web-site.mjs`), under forced colors | L3 keeps the page theme's own ink, where item 5 of "For the engineers" asks for the system's text color. In most cases it still reads: Charcoal on white, Newsprint on black. It fails for a reader whose system palette is dark and who has chosen **Light** in the footer's theme switch. The words draw #121212 on #000000 and disappear, leaving a red ampersand and the lever (`fc-chosenlight.png`). The link's name and focus are whole, and a logotype has no contrast floor in 1.4.3, so no criterion fails. The exports of 839c165a do the same, so stage 2 did not cause it. The footer's lockmark has a milder form: its nodes follow the system and its grid lines and lever do not | In `web-site.mjs`'s forced-colors rule, add `.ws .ws-l3{color:CanvasText;--amp:currentColor;--lever:currentColor;--link:currentColor;--line:currentColor}`, and give `.ws .ws-foot .sig svg` the same four variables. The guide's own shell already does this for `.sign-mark`. No pixel moves outside forced colors | With a dark system palette and Light chosen, at 1440 px, every fill in the shown L3 computes to `CanvasText` |

If the main session holds S1 as outside stage 2's named changes, it is register row AL3b-3 below.

### Item by item

**1. R11, the marks with more than one drawing: passes.** One drawing is displayed, and it is the right one, in every case read at 1440, 390 and 360 px and at 1x, 1.5x and 2x.

| Mark | Link's name in the accessibility tree | Print media | Forced colors |
|---|---|---|---|
| The guide's masthead | "Oath & Action", from one named image | Hidden, no link in the tree | One color, `CanvasText`, all three drawings |
| The guide's colophon lockmark | None: both drawings are hidden from the tree, the tagline beside them is text | The smooth drawing, one | One color, `CanvasText`, both drawings |
| `c-18-masthead`, live stage, light and dark | "Oath & Action", from one named image | The display drawing, one | One color, the system's link color |
| `c-18-masthead`, pasted from the page's own three code blocks with `tokens.css` | "Oath & Action", from one named image | The display drawing, one | One color, the system's link color |
| The home page, the atlas's loop R18, the article page | "Oath & Action, home", from one named image | One, the display drawing or L3's print master | One drawing; its color is S1 |
| The three kit pages' footer lockmarks | None: hidden from the tree | One, smooth | One drawing; its color is S1 |

The kit's name is "Oath & Action, home", which these pages carried before stage 2 and R16 keeps. The code set's three blocks are the same as its source files.

**2. C6, B in the headline's ink on a phone: passes.** At 390 px, all 13 B's in the eight plates of chapters 01 and 02 compute rgb(18, 18, 18) on rgb(220, 217, 210), 13.29 to 1, the same as their headlines at 26 px. So do chapter 04's four at 26 px: the opener, both cards of Rule 04.2 and the third headline of Rule 04.3.
- *Name:* each B is an image named "and". Each plate stage is one image with its own alt, which spells the headline with "and" (chapters 01 and 02) or "&" (chapter 04).
- *What a sighted reader sees:* the four alts that describe B's color give both cases, for example "red from 48em wide and Charcoal on a phone" (`s-01-18-correct`, `s-02-27-correct`, `s-04-opener`), or name Charcoal at 26 px (`s-04-3-correct`). `s-04-2-correct` says "in the headline’s Charcoal". The other alts name no color for B, so none is false.
- *Forced colors:* a plate keeps its own colors, so a reader sees the same Charcoal B on Newsprint. B carries its meaning by its shape and its place, so losing the red loses no information (1.4.1).
- *From 48em:* B is red with its Charcoal keyline, as before.

**3. The lockups on chapter 03's plates: passes.** On `s-03-opener`, `s-03-lockups`, `s-03-l6` and `s-03-4-correct`, L4 to L7 each give one image with the specimen name R16 lets stand. No file's `<title>` is in chapter 03's plates, and no name or alt on the page holds "master file" or a finding code. The plates show L7 with Track and Connect alone. Explain and Act are placed nowhere on chapter 03's plates, so their names are R16's and unread as built.

**4. The 48 px pillar icons: passes.** 75 switches stand on the guide's page, in chapters 01, 09 and 20. Each shows one of its two drawings, and all 75 are hidden from the tree, at 1440 px at 1x and 2x and at 390 px at 1x. The word beside each icon is the name, read once: "Explain, Track, Connect, Act". On the home page (A06) the four are hidden too, and a cell reads heading, link "Explain", then its line.

**5. The reading PDFs: passes.** I compared the brief, the letter and the slides with 839c165a.
- In all three, every `/Figure` and its `/Alt` is the same as at the start. The lockup on the brief's cover, the one on its last page, the letter's mark and the first slide's mark each read "Oath & Action", one figure each.
- The tags of the brief's cover, page 3 (a page head) and page 20, the letter and slides 1 and 3 of the PDF are the same as at the start, word for word.
- On every page of the three files, no painted path or text stands outside a tag or an artifact, and none has a tag the tree does not own. Each page paints as many tagged and artifact marks as it did at the start.

**6. B07's accessibility, for the creative director's rescore.**
1. The end frame now meets WCAG 1.2.5. The step, the place with docket USBC-2026-0760, and the tagline are each spoken while the frame shows them, from 0:56 to 1:09.
2. All four caption files keep the docket number whole on one line, for 5.9 or 6 seconds, and the transcript prints it. Rule 23.12 says how to speak it so a listener can type it.
3. What held it at 3 is gone. My reading is **4**.
4. It stays under 5 for one reason in the video: the name plate at 0:03, "Dustin Cathcart, Founder and Editor, Oath & Action", is never said (AL3-1). The upright frame's wordmark is not said either, so a listener never hears who made the video. One spoken line with the host's name, role and "Oath & Action" would mend both.
5. The video is not made. No voice has read the number at this pace, so the reading rests on the script, the cue files and the frames.

## The check, stage 3

Read on the tree's exports and `S/close4/guide.html`, in Chromium 159, against stage 2's exports in `S/stage2/` and stage 2's page. Scripts and outputs are in `S/a3b/AL/` (`s3static.py`, `s3pdf.py`, `s3b.cjs`).

**R15 holds with the one-letter span.** It breaks nothing in the ruling: a word is still cut only for drawing, the words stay the one source of its name, and with no margin the span carries less than before.

### Musts

None, for EG or EP.

### Shoulds

None, for EG or EP.

### Row by row

**1. Screen reader: passes.** I read the full accessibility tree at 1440 and 390 px.
- *The kit:* the article, the Act page and the atlas's loop R18, loop index and reform R-23. Each has one heading with a span, its `h1`. Each name is its stage 2 words, and its static text joined with nothing between is the same words. The home page and the atlas home page hold no span, since their lines are H3 or have no pair.
- *The guide:* its 15 own lines with a span, 14 headings and the tagline. Every heading's name reads whole, for example "16 Photography, illustration and video". No name has a space or a break inside a word.
- *One thing to know about the output:* my script printed FAIL on 15 guide readings. Each is a chapter number or part label set on its own line above the title, which the script joined with no space, or a label that its style sets in capitals. The names, which are what is spoken, are right in all 15, and the words with spans are whole.

**2. Copy and find: passes.** A selection across each of these lines gives the source words, with a line break only where the number stands above its title. Every word that holds a span was found whole by find-in-page in its own line, at both widths: "district", "proposed", "rule", "lowers", "further", "unilateral", "Every" and "rises" in the kit, and 20 words in the guide, among them "country", "answers", "lockmark" and "Photography". "reported" and "Tracker" stand in no live line that holds a span.

**3. Text spacing (1.4.12): passes.** With `* { letter-spacing: .12em !important }`, every span computes 0.12 em: 8 of 8 in the kit's five pages and 20 of 20 on the guide's own lines, at both widths.

**4. Reading PDFs: passes.**

| File | Headings and paragraphs with a kerning piece | Whole words as `/ActualText` | Words by `pdftotext` and `pypdf` against stage 2 |
|---|---|---|---|
| The brief | 17 | 17 | The same, in the same order |
| The slides | 5 | 5 | The same |
| The table tent | 2 | 2 | The same |
| The explainer | 1 | 1 | The same |
| The poster | 0, its title has no pair | None needed | The same |
| The letter | 0 | None needed | The same |

The brief's two headings that carried none in stage 2, "A label says how much a chart’s record can show." and "What the units can’t show", now carry theirs, and so does the tagline, a `/P`. veraPDF's PDF/UA-1 check passes six of seven; the LinkedIn document fails, as before (G4-07).

**5. Cut words: none left.** `s-23-19-correct` and `s-23-20-correct` read word for word as in stage 2, labels included. I compared every attribute a reader can meet, and every `<title>`, on the guide's page and in the 12 HTML exports with stage 2's. In the exports none changed. On the guide's page four values are new, and none is words: a drawing's box, two positions and the exemption mark on `s-06-4-failure`. No word is split in any of them. No line of the exports manifest that holds words changed.

## Requests

1. **Settled: the main session tested in Chromium 159 that the 1x query matches neither print media nor a PDF, so the smooth drawing prints.** The request as I wrote it: **Main session, on R-A in print (ES and EK build it).** R-A says the smooth drawing serves print, but its query names no medium. If Chromium answers `resolution: 1dppx` when it prints, the pixel master would print. I have not run it. ES or EK tests one `page.pdf()` first. If the pixel master shows, the fix is `screen and` before each half of the query, which leaves every screen as ruled. The end mark (`END_CSS`) has the same query and is outside this chat's named changes, so it would be a register row.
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
| AL3b-3 | The check, stage 2, S1 | The site's masthead from 48em and the footer's lockmark, under forced colors (`web-site.mjs`) | With a dark system palette and the site's Light theme chosen, L3's words draw #121212 on black and disappear | S1's rule | Found in the check; the start's exports do the same, and no answer names it | Open, for the main session: EK now, or the register |

## Tested

The third turn, the check of stage 3:

- **`s3b.cjs`**, one browser with one tab, after the gate's "OK to open one": names, static text, copy, find, display, attributes and text spacing on six kit pages and the guide's 15 lines, at 1440 and 390 px. The guide's lines stood on a small page cut from the build with its styles.
- **`s3pdf.py`**: the tags and word lists of six reading PDFs against stage 2's; veraPDF on all seven, run by me.
- **`s3static.py`**: attributes, titles, words and the manifest against stage 2's, and the two chapter 23 plates.

The second turn, the check of stage 2:

- **The kit's three pages and the pasted masthead** (`chk2.cjs`, `fc.cjs`): the accessibility tree and names at 1440, 390 and 360 px, at 1x, 1.5x and 2x, in print media and in forced colors. The first script changed the density of an open page and read two article cases before the page had caught up, so its picks there were wrong. `fc.cjs` opened a fresh page for each case at 1440 and 390 px, and every pick was right.
- **Forced colors on the kit,** light and dark palettes, today's exports beside 839c165a's; then the dark palette with Light chosen (`forcedlight.cjs`), on both.
- **The guide's marks** (`g3.cjs`): on a small page cut by script from the built page, with its head and styles, masthead, colophon, code set and chapters 01, 02 and 04's plates, unchanged. On the whole page (`guide.out`) I also read the names and counts at the three widths and in print media, before that run was stopped by its time limit. Its density picks had the same lag, so I do not count them.
- **The hinge headlines, chapter 03's lockups and the 48 px switches,** on the whole built page (`plates.out`); chapter 04's B's on the small page.
- **The three reading PDFs** (`tags2.py`, `pdf_tags.py` in its report mode, which said each file was unchanged).
- **The video:** the four caption files, the transcript, Rule 23.12 as built and the upright end frame, by eye.

The first turn, the rulings:

- In the slides' reading PDF, the `/H2` "A voter enrolled in one party can’t vote …" has no space between its pieces "party" and "can", where its line breaks. Its `/ActualText` puts the space back. This is the loss R15, item 5, guards against, and a `/P` has no such mend.
- The structure trees of three approved reading PDFs (the brief, the slides and the poster, in `work/build/exports/phase-4/`), by my walker `span_tree.py` in my scratch: in the brief, each kerning span is its own `/NonStruct`, and the two headings I read that hold one carry no `/ActualText`. My walker found no apostrophe span on the poster.
- `pdftotext` on the brief and the slides: "chart’s" and "can’t" extract whole with the apostrophe's span in place.
- Read in the source, not run: the apostrophe's helpers and the unwrapping step (`report-page.mjs`, `slide-deck.mjs`), `line_spaces()` and `heading_actual()` (`pdf_tags.py`), the lockup functions (`stage_a_identity_s03.py`), the shell's masthead, colophon, print and forced-colors rules, and the opening titles of the seven L4 to L7 files.

## Not tested

The third turn:

- Any real screen reader. A line with a span is now three to ten pieces of static text. A heading is named as one, but VoiceOver on an iPhone may stop at each piece of the tagline, which is a paragraph.
- Any browser but Chromium 159.
- A span on a capital before r ("Tracker") in a live line: no HTML export and no line of the guide's own holds one today. Where one stands in a picture, the picture's alt carries the word.
- The How to read page, the register, the About page, the email and the transcript in the browser: they hold no span, by script.
- The guide's lines at 1.5x, 2x, in print and in forced colors. The span changes spacing alone.

The second turn:

- Any real screen reader, a real Windows contrast theme, or a phone. Forced colors is Chromium's emulation.
- The guide's print media on a real PDF of the guide. The main session's test covers the query.
- The other seven working pages of the kit: EK counted their drawings; I read three.
- The explainer, the poster, the table tent and the LinkedIn document's tags.
- The whole guide page at 1.5x and in forced colors; the small page stood in for it.
- veraPDF: I took EK's result.
- **One lapse:** the first try at `g3.cjs` started in the same call as a gate read that said "WAIT: load 4.13", and ran until its 500-second limit. A short run on the start's home page followed it in that call. Every other run waited for "OK to open one". The main session may want to know this if the guide check ran slowly between about 21:45 and 21:54 UTC.

The first turn:

- The pair's span itself, on any page or export: stage 3 is not built. R10's scratch measure of `hou<span>rs</span>` in December, on Chromium 158, gave the whole word in the name and in the PDF's text.
- The lost space in a `/P` after a pair: I infer it from the slides' heading and the code of `line_spaces()`, and have no built `/P` that shows it.
- Any real screen reader. VoiceOver on an iPhone may stop at each text piece of a line that is no heading; this container cannot show it.
- A browser's own translation of a page with these spans.
- No browser ran in the first turn.
