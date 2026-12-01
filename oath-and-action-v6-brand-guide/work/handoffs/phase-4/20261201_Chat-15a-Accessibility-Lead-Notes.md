# Chat 15a: accessibility lead notes

Written December 1, 2026 by the accessibility lead (oa-ux-accessibility-lead) for chat 15a, brief section 5.3. Started 20:38:28 UTC (date -u). The target is WCAG 2.2 AA (https://www.w3.org/WAI/WCAG22/quickref/). Scratch: `/tmp/claude-0/-home-user-Dustin-s-Command-Center/c84eb5c8-0382-5543-85b1-cf4212ae6b19/scratchpad/c15a/accessibility-lead/`.

Status: finished 20:57:01 UTC (`date -u`). Rulings AL15a-1 to AL15a-12 written by 20:45 UTC; AL15a-8 refined and AL15a-13 added after the research lead's facts; the contrast table, the PDF test and the V5 walk are under "Facts" and "Contrast table".

## Rulings

Written 20:43 to 20:45 UTC (`date -u`). Each ruling names the WCAG 2.2 criterion it serves and the approved rule or decision it builds on. The editor writes every word a reader meets; the words I give in quotation marks are the forms the rulings need, for the editor to keep or change. The design director owns layout and size; my numbers are floors.

Read for these rulings: V5's reader script and styles (`$C15A/v5-extract/`), V5's dialog markup (read from `v5-src/v5.html` by `python3 -I`), Rule 18.21's reader and its script `work/build/guide/code/c-18-report-reader.js`, Rules 18.3, 18.8, 18.10 and 18.11, chapter 19's nine rules, `lib.frame()` in `work/build/app-kit/lib.mjs`, `kit-frame.mjs`, and the decision log rows D4-129, D4-136, D4-209, D4-211, D4-299, D4-733, DR-332, D4-557, D4-560, D4-564, D4-705 and D2-1459.

### AL15a-1. In the guide, each report page is a picture, and its words sit beside it as live text

- Each of the twelve pages places as a C4 page frame, the way `lib.frame()` writes every kit page today: an SVG with `role="img"` named by its alt, the page's markup inside it `inert`, `aria-hidden="true"` and `data-oa-picture` (D4-129, D4-136, D4-733). The guide's heading outline and Tab order never meet the page's own headings, so chapter 24 keeps one outline (1.3.1, 2.4.6) and a keyboard reader crosses a page in one stop (2.4.1, 2.4.3).
- The page's **alt** is short: the report, the page's number and name, the page's kind (a dark section opener, an evidence page), what the layout shows that the words cannot (where the figure sits, which bar is red), that its figures are Illustrative, and that its words follow. Two sentences at most. Example form: "Page 7 of Research brief 01, an evidence page on Newsprint: a headline, three bars on one scale with Public hours the red bar, and a table of the same four values. Every figure on it is Illustrative; the page's words follow below."
- The page's **words** sit under it as live HTML: the text equivalent (1.1.1, by a long description in text beside the picture, WCAG technique G74), in the page's reading order, with headings, the table as table markup (Rule 18.10), the quote as a quotation with its speaker, the figures' words, the photograph placeholders' labels, and each Illustrative label in the same sentence or cell as its item. The running foot and folio stay out of the words, since the status line names the page.
- AL-45's `alt_words` (every word in the alt) stays for frames with few words, such as a share card (D4-211, D4-299). V5's pages hold 23 to 133 words each (counted by script from the structured extract), most with headings and several with a table; one alt that long flattens the structure 1.3.1 asks us to keep, and a screen reader would read every word twice. So report pages set `alt_words` off and carry the words block instead. This is a reading of Rule 19.4's line "the same words in the text beside it, and as alt text" for a whole page; see Requests, item 1.
- Why pictures, when V5 placed live pages: V5 scaled its live pages with `transform: scale()`, so at Fit width on a 390 px phone a body line of 18 px would draw at about 8 px and, as live text, would fail the guide's 13 px floor, the fault D4-209 fixed for chapter 20's frames. A picture is tested at true size on its export, and the words block gives every reader, at every width and zoom, text that reflows.
- The working document is the tagged reading PDF (AL15a-8). The guide's reader is its specimen.

### AL15a-2. The reader is Rule 18.21's inline reader, with spreads from 48em and single pages under it

- **Pattern:** Rule 18.21's reader, inline in chapter 24's column, built on `c-18-report-reader.js` (one script for chapter 18's specimen and chapter 24's report). No modal dialog: Rule 18.21 opens one only for a reader that fills the screen, and an inline reader keeps the guide's reading order with no focus to manage.
- **Spreads** (brief section 7, item 2): from 48em (768 px) the view shows facing pages as a booklet opens, the cover alone on the right and the back cover alone on the left: seven views, [1], [2 and 3], [4 and 5], [6 and 7], [8 and 9], [10 and 11], [12]. Under 48em it shows one page at a time: twelve views. 48em is the guide's existing break (DR-332, D4-560). A reader at 200 percent zoom on a 1440 px screen has 720 CSS px, so they get single pages, as they should (1.4.4, 1.4.10).
- **Crossing the break** (a resize, a turn of the phone, a zoom): the reader keeps the lowest page number in view. Spread [4 and 5] becomes page 4; page 5 becomes spread [4 and 5]. Focus stays where it is and the status line rewrites once.
- **A modal, only if the design director adds a full-screen view:** a native `<dialog>` opened with `showModal()`, named by its heading through `aria-labelledby`. On open, focus moves to that heading (`tabindex="-1"`), at the top, since the page view below is large (APG Dialog (Modal)'s note for large content). Escape closes it (native). A Close button with the word "Close", 44 px tall, sits first in the top bar. On close, focus returns to the control that opened it, as V5's script does. The page behind is inert while it is open (native to `showModal()`).
- **A contents row of the twelve pages,** if the design director draws one to show the pacing (brief section 7, item 5): one picture with one alt that lists the pages in order and names the dark beats ("Pages 1 to 12: 1 Cover, light; 2 Contents, light; ... 4 Section opener, dark; ... 12 Back cover, dark"). If each small page must also open its page, each is a button in a list, named "Show page 3: Executive summary", that turns the reader and moves focus to the reader's view (a group with `tabindex="-1"`, named by the status words), so a keyboard reader lands where the page changed (2.4.3).

### AL15a-3. Keys: buttons turn pages, and focus never leaves the pressed button

- Previous page and Next page are native buttons; Enter or Space turns the page (Rule 18.21). The names stay "Previous page" and "Next page" at every width, spreads included, so the controls never change names with the screen (3.2.4) and their names match their words (2.5.3). Each arrow sits beside its word.
- **No other keys turn pages.** V5's dialog-wide ArrowLeft and ArrowRight handler is dropped: the arrow keys already scroll the page view (Rule 18.11) and change the page size (Rule 18.3), and a screen reader uses them to read, so a page that turns under a reader's arrow press loses their place. No one-letter shortcut (2.1.4, Rule 19.5).
- **At either end** the button keeps its place and its focus, takes `aria-disabled="true"`, draws its dashed edge and points by `aria-describedby` to the line "This is the first page." or "This is the last page." (Rule 18.21, as `c-18-report-reader.js` does). V5 used the native `disabled` attribute, and my walk under "Facts" saw focus fall to the page's body when Next reached page 12 (2.4.3, 2.4.7).
- **Tab order,** which is also the visual order (1.3.2, 2.4.3): the page view (a stop only while it overflows, Rule 18.11), Previous page, Next page, the Page size group (one stop, arrows inside), the words disclosure, then the line that opens the page at true size (AL15a-6).

### AL15a-4. One status line says the page, the count and the page's name

- One visible status line, `role="status"` (polite), in the controls row: "Page 3 of 12: Executive summary" for a single page, and "Pages 4 and 5 of 12: The public decision, and The question" for a spread, written by the script after each turn (4.1.3). The page names are the editor's, from the contents list and the running foot, one name per page used everywhere (3.2.4).
- The status line holds its first words in the HTML, so nothing is announced at load.
- One live region only. V5 put `aria-live` on a bare counter, "3 / 12", which named no page and left the slash for each screen reader to voice in its own way. The words block is not live: it would read a whole page aloud at every press.
- At an end, nothing new is announced beyond the reason line the button points to.

### AL15a-5. Page size is a radio group; Full size scrolls sideways in a named frame

- "Fit width" and "Full size" are native radio buttons in a fieldset with the legend "Page size", drawn as Rule 18.3's segments (D2-1459, D2-1583). V5's `<select>` goes.
- **Fit width** scales the page or spread to the column at every width down to 320 CSS px, so the guide never scrolls sideways (1.4.10).
- **Full size** draws each page at 816 by 1056 px (8.5 by 11 in at 96 px to the inch). Where it overflows, the view becomes Rule 18.11's frame: `tabindex="0"`, `role="group"`, named for what it holds ("Page 3 at full size"), with the hint shown above it and the ring inside its edge. The view grows to the page's full height and scrolls sideways only; V5 capped its height at 78 percent of the window, which put a second, unnamed vertical scroller inside the page; a keyboard reader reaches it only where the browser makes a scroller focusable on its own. A print page's layout needs two dimensions to mean what it shows, so 1.4.10's exception covers the frame; the words block reflows at 320 px and carries everything the page says.
- The size choice persists across page turns.

### AL15a-6. Phones: the page stays as a picture, with its words and a line to its true size (DR-332)

- Under 48em the view shows one page at Fit width (about 0.44 of true size at 390 px and 0.40 at 360 px), the words disclosure under the controls, and a line that opens the page's proof PNG at true size, in D4-564's form: "Open page 3 at true size", with its file type and size after it (Rule 18.14), a link at least 24 px tall in the small body style (D4-560).
- The report has no phone frame to show first; the words block is what a phone reader reads, and the line is what a reader who wants the page's look opens.

### AL15a-7. Words disclosure, targets, focus, reduced motion and print

- **Words disclosure** (Rule 18.8, native `<details>` and `<summary>`): closed at first at every width, and it stays open across page turns once a reader opens it, its contents swapped in place. Its summary names what opens, such as "Page 3 as text", or "Pages 4 and 5 as text" on a spread (editor's words). Its headings sit one level under the heading that holds the reader, with no level skipped.
- **Targets:** each button and each radio segment 44 px tall (Rules 18.21 and 18.3, `oa.size.target.touch`); WCAG's floor is 24 by 24 px (2.5.8), and the guide's own rule is the higher one. The true-size line at least 24 px tall.
- **Focus not obscured** (2.4.11): the guide's sticky bars never cover a focused reader control. `scroll-padding-top` on the page's root equals the sticky bar's height plus 8 px, so a control reached by Tab scrolls clear of it. Walk it at 1440, 1024, 390 and 360 px and at 200 percent zoom.
- **Reduced motion:** a page turns at once at every setting: no slide, fade or curl, and the view jumps to its top-left with no smooth scroll (as V5's `scrollTop = 0` does). The disclosure's chevron follows Rule 18.8 (200 ms, 0 ms under reduced motion). With no motion of its own, the reader meets 2.2.2 and 2.3.3 without a control.
- **Forced colors:** Rule 18.21's lines hold: the dashed edge on an unavailable button, arrows in `currentColor`, the frame's edge in CanvasText. The page pictures keep their colors, as pictures do.
- **Print of the guide** (Master Brief section 22, "Print"): the reader prints every page in order, never only the one in view, and its disclosures open as Rule 18.8 says.

### AL15a-8. Print PDFs: a press file and a reading file for each piece; the reading file aims at PDF/UA-1

Written before the research lead's "Facts" landed; refined under "Print rulings refined after the research lead's Facts" below.

- **Two files for each piece** (the report, the explainer, the letterhead, the poster, the tent and the slides): a **press file** with bleed, marks and the press profile's output intent (Q15a-4), made for the printer; and a **reading file** at trim size with no bleed or marks, pages in reading order (single pages, never imposed spreads), tagged, which is the file the guide offers to download and the one an office printer prints (brief section 7, item 3's single-sheet PDF). The tagged file is what a screen reader user, a reader who zooms or reflows, and a search engine use; marks, bleed and imposition would only get in their way.
- **What the reading file needs** (PDF/UA-1, ISO 14289-1, and the Matterhorn Protocol's checks as the PDF Association publishes them):
  1. Tagged: `/MarkInfo /Marked true` and a structure tree; every piece of content either tagged or marked as an artifact.
  2. Reading order per page set by the structure tree's order: on page 3, the kicker, headline, intro, the three sections, then the figure rail; on a spread, page by page.
  3. The title shown in the window: XMP `dc:title` "Research brief 01: The decision behind the service" (editor's words) with `/ViewerPreferences /DisplayDocTitle true`.
  4. Language: `/Lang (en-US)` on the document.
  5. Bookmarks for each section and page that opens one, matching the contents page.
  6. Headings: H1 the report's title once, on the cover; each page's headline one level under it; subheads under that; no level skipped.
  7. Alt text on every picture and chart (`/Figure` with `/Alt`): a chart's finding in its alt, with its values in a table beside it (page 7 already has one); the wordmark "Oath & Action"; a photograph placeholder's label read as text.
  8. Artifacts: the running foot and folio (pagination artifacts), rules, the hairlines, the lockmark at the page head when it repeats on every page, background tints and the press marks.
  9. Tables: `/Table` with `/TH` cells carrying their scope (column or row) and `/TD` cells.
  10. Lists as `/L` with `/LI`; the quote as `/BlockQuote` with its speaker inside it.
  11. The Illustrative label inside the same structure element as its item, read right after it, never floated to a corner that the reading order reaches later.
  12. Links (the contents page's entries; the web address, labeled Illustrative, DR-308) as `/Link` with their object references and a text alternative.
  13. Every font embedded, with every glyph mapped to Unicode, so text extracts and reads correctly (ligatures and the ampersand included).
  14. No security setting that blocks assistive technology.
- **Which file the guide makes in this chat:** none. Chat 15 makes them. What Chromium's tagged output meets and misses is tested below ("Chromium's tagged PDF, tested").

### AL15a-9. Print legibility floors (studio choices; WCAG has no print rule)

All sizes in points at printed size. 1 CSS px at 96 px to the inch is 0.75 pt, so V5's sizes convert as shown.

| Role | V5 (px, then pt) | Floor | Why |
|---|---|---|---|
| Body text, report and explainer | 18 px, 13.5 pt | 10 pt; 11 pt preferred | A public report read by older readers; studio choice |
| Table text | 18 px, 13.5 pt | 9 pt | Read in short runs; studio choice |
| Captions, notes, source lines | 13 px, 9.75 pt | 8 pt | A source line is evidence (Rule 13.6), read close |
| The Illustrative label | not drawn in V5 | The size of the text it labels or 8 pt, whichever is larger | It changes what the figure means, so it reads as easily as the figure |
| Table head, kicker (uppercase, tracked) | 12 px, 9 pt | 8 pt | Uppercase sets larger than its size; studio choice |
| Running foot and folio | 11 px, 8.25 pt | 7 pt | Wayfinding only, and an artifact in the PDF |
| Chart labels | the data lead's rulings | 7 pt as an outer floor | The data lead rules chart labels |

- **Contrast on paper:** every text pair keeps WCAG's ratios as computed from the sRGB tokens (4.5 to 1 under 18 pt, or under 14 pt bold; 3 to 1 above), and again after the CMYK conversion's press simulation (AL15a-12 and the table below), since uncoated stock prints darks lighter than a screen shows them. Charcoal on Newsprint printed as a light ink is checked there.
- **The poster and the tent:** measured against ADA section 703.5 as a benchmark under "Print legibility, refined" below.

### AL15a-10. Slides and the .pptx

- **A unique title on every slide,** in the slide's title placeholder, since that is what a screen reader, the slide list and the outline read (2.4.2, 2.4.6 by analogy). A slide whose design shows no title (the cover, a section divider, the closing slide) still carries its title in the placeholder, placed off the visible slide by the design director's spec. Two slides never share a title: "Data: Turnout in the closed primary" and the like.
- **Reading order:** the title first, then the body in visual order, then the chart and its source line and Illustrative label, then the footer. In a .pptx a screen reader follows the order of the shapes in the slide's shape tree, so the spec gives each slide's shape order.
- **Alt text:** every picture and chart carries its alt (the `descr` of its shape); the chart's alt says its finding and the speaker notes or a table slide hold its values. Lockmarks, rules and ornaments are marked decorative (Office's decorative flag), so a screen reader passes them.
- **Smallest type on a 1920 by 1080 slide** (13.333 by 7.5 in, so 1 pt is 2 px at 144 px to the inch), studio choices for a projected room: titles 36 pt (72 px) or more; body 24 pt (48 px) or more; chart labels, source lines and the Illustrative label 18 pt (36 px) or more; the footer and slide number 14 pt (28 px) or more.
- **Contrast on each slide ground:** text at 4.5 to 1 or more on every ground, and body text at 7 to 1 or more, since a projector lifts the darks; the table below gives every pair. Secondary text on Prussian is the pair to watch.
- **The slide PDF:** tagged, as AL15a-8, with each slide's title as its heading and one bookmark for each slide.

### AL15a-11. The Illustrative label is read beside its item everywhere

In the guide's words block, the reading PDF and the slides, the label sits in the same sentence, cell or caption as the invented figure, person, place or date it marks (Rule 13.8, Q15a-1), and in the reading order right after it. A label that sits in a corner of the page in print is still tagged inside its item's structure element.

### AL15a-12. The contrast script

`/tmp/claude-0/-home-user-Dustin-s-Command-Center/c84eb5c8-0382-5543-85b1-cf4212ae6b19/scratchpad/c15a/accessibility-lead/contrast_pairs.py`. With no argument it measures, by WCAG 2.2's relative luminance formula, every text token and every graphic token against the ground its name gives, and every brand ink on each of the four grounds print and slides use (Newsprint, White, Charcoal, Prussian), with each ratio's pass or fail at 4.5 and 3 to 1. With a JSON list of pairs it measures those pairs instead. Usage, output and table: "Contrast table" below.

### Print rulings refined after the research lead's "Facts" (read 20:51 UTC; written to 20:52 UTC)

**AL15a-8, refined: two files for each printed piece.**

- **Press file: PDF/X-4** (ISO 15930-7:2010, research lead F3), CMYK through `GRACoL2013UNC_CRPC3.icc` as its output intent (F1), with a TrimBox and a BleedBox 0.125 in outside it (F2). For the report, single pages in reading order with bleed, page 1 first, one page per PDF page, as the printer's guide asks (F5, practice); the printer imposes the three sheets and shingles for creep.
- **Reading file: tagged, aiming at PDF/UA-1** (ISO 14289-1:2014, F3), at trim size, no bleed or marks, single pages in reading order. It is the file the guide links for download and the single-sheet file for office printers (brief section 7, item 3).
- **Why two:** the Library of Congress says "PDF/X does not have specific accessibility features", and no source the research lead could read says one PDF/X-4 file can also claim PDF/UA (F3). The one route to a single file runs through PDF 2.0 (PDF/X-6 with PDF/UA-2), and nothing in this project writes or validates either. Two files also let each one carry only what its own reader uses.
- **What Chromium can make,** from my test below: the reading file's structure (tags, reading order, headings, tables with scope, figures with alt, lists, links, language, title, bookmarks, embedded fonts with Unicode maps). It does not make a PDF/UA file alone: it writes no XMP metadata and no PDF/UA identifier, no `/Artifact` marks at all, and no `/Contents` on a link. It writes RGB pages with a MediaBox only, so it cannot make the press file either. Chat 15 needs, for the reading file, a step after Chromium (or another engine) that adds the XMP title and `pdfuaid:part` 1, gives each link its `/Contents`, and marks the running foot, folio and decoration as artifacts; and a validator to prove it (Requests, item 3). For the press file it needs a tool that writes PDF/X-4 with the output intent; Chromium does not.
- **Rules for the reading file's HTML while Chromium makes it:** never hide anything that prints with `aria-hidden` or by a Chromium header or footer template: Chromium leaves both outside any marked content, neither tagged nor an artifact, which a PDF/UA validator fails by machine. Start the headings at H1 (Chromium keeps the HTML levels as they are). Write every chart and picture's alt in the HTML (`alt` or `role="img"` with `aria-label`): Chromium carries it to the `/Figure`'s `/Alt`.

**AL15a-13. In print, secondary text sets in the primary ink on Newsprint, Charcoal and Prussian (new).**

The press simulation (`GRACoL2013UNC_CRPC3.icc`, sRGB to CMYK by relative colorimetric with black point compensation, then back to sRGB with the paper's own white, a slightly blue L* 95) prints every brand ink lighter than the screen shows it, since uncoated stock holds less density. The pairs that carry text today and fall under 4.5 to 1 when printed:

| Pair (token) | Screen | Printed, paper white kept | Printed, paper shown as white |
|---|---|---|---|
| Deep Stone on Newsprint (`text.secondary.onNewsprint`) | 5.49 | 3.83 | 3.95 |
| Dim Newsprint on Charcoal (`text.secondary.onCharcoal`) | 7.26 | 3.58 | 3.72 |
| Dim Newsprint on Prussian (`text.secondary.onPrussian`) | 5.14 | 2.90 | 2.96 |

So on printed Newsprint, Charcoal and Prussian, captions, source lines, notes, the Illustrative label and the folio set in the primary ink (Charcoal on Newsprint prints at 6.09; Newsprint on Charcoal at 6.09; White, that is bare paper, on Prussian at 6.74), and the design director shows hierarchy by size, weight and space instead. On bare White paper, Deep Stone prints at 5.24 and may stay. If the design director's own print values (Q15a-4) give Deep Stone or Dim Newsprint a darker or lighter build, the main session reruns the script on those values (usage below), and a pair that reaches 4.5 to 1 may carry secondary text again. Primary text keeps its pairs: Charcoal on Newsprint falls from 13.29 to 6.09 and still passes. A simulation is a profile's prediction; the printer's proof, measured, settles it.

**Print legibility, refined: the poster and the tent against ADA 703.5 as a benchmark (written 20:54 UTC).**

I read section 703.5 myself at 20:53:23 UTC on the U.S. Access Board's page of the ADA Accessibility Standards (https://www.access-board.gov/ada/, HTTP 200, saved to `$AL/downloads-ada/access-board-ada.html`), while the research lead's official row was still to come; their row in `work/research/20261201_Print-And-Slide-Specifications.md` governs where the two differ. 703.5 governs signs, and an event poster or a table tent is neither a permanent room sign nor mounted where 703.5.6 puts visual characters (40 in above the floor at least; a tent's words sit about 30 to 38 in up on a table). So the table below is a benchmark, as the brief asks.

Table 703.5.5 for characters 40 to 70 in above the floor: 5/8 in at a viewing distance under 72 in, plus 1/8 in for each foot beyond 72 in. Character height is the uppercase I. Inter's cap height is 1,490 of 2,048 units, 0.7275 em (read from the OS/2 table of `/usr/share/fonts/opentype/inter/Inter-Regular.otf` and `Inter-ExtraBold.otf` by `$AL/cap_height.py`, 20:54 UTC), so a cap height of h inches needs about h times 99 pt in Inter.

| Viewing distance | Cap height (703.5.5) | Inter size |
|---|---|---|
| 6 ft or less | 5/8 in (15.9 mm) | 62 pt |
| 10 ft | 1 1/8 in (28.6 mm) | 111 pt |
| 15 ft | 1 3/4 in (44.4 mm) | 173 pt |
| 20 ft | 2 3/8 in (60.3 mm) | 235 pt |

Rulings for the design director (studio choices that use the benchmark):

- **Poster, 24 by 36 in:** the headline reads at 15 ft (cap height 1 3/4 in or more, about 173 pt); the when and where at 10 ft (1 1/8 in, about 111 pt); every line a reader needs to act (the address, how to join) at 6 ft (5/8 in, about 62 pt). Smaller lines (a source line, a partner's credit) read close, at 24 pt or more, outside the benchmark.
- **Tent, each 11 by 8.5 in face:** the table's purpose reads at 10 ft (1 1/8 in cap height, about 111 pt); what to do at the table reads at 6 ft (5/8 in, about 62 pt). Each face stands upright to the reader on its side (Q15a-3).
- **The Illustrative label on both** sits on its item's line, at the item's size or one step under it, so anyone who reads an invented date or place from across the room reads its label too (Rule 13.8).
- **Line spacing** for those lines: 703.5.9 asks 135 to 170 percent of the cap height between baselines, which for Inter is 0.98 to 1.24 times the font size. A sign line set solid at 0.95, as V5's display lines are, falls under it; set 1.0 to 1.2.
- **Style:** 703.5.3 rules out italic, so Lora Italic stays off the poster's and the tent's working lines; roman Inter and Inter Tight carry them.
- **Spacing and stroke:** 703.5.8 asks 10 to 35 percent of the character height between adjacent characters, and 703.5.7 an I stroke of 10 to 30 percent of its height. V5 tracks its display lines at −0.05 em, which narrows the gaps. I did not measure either: it needs the glyph outlines (fontTools is not installed) or a rendered comp. The design director measures both on the comps at the sizes above.
- **Finish and contrast:** 703.5.1 asks a non-glare finish and light on dark or dark on light, with no ratio. White uncoated stock (Q15a-4) is matte, and AL15a-13's printed ratios apply.


## Routine calls

- 15a-66 | Chapter 24's twelve pages place in the guide as C4 page frames (pictures named by a short alt), with each page's words as live HTML beside it in a disclosure; report pages set `alt_words` (AL-45) off | AL15a-1: one outline and one Tab stop a page (D4-129, D4-136); a 23 to 133 word page with headings and tables needs structure an alt cannot hold (1.3.1); a long description beside the picture meets 1.1.1 (WCAG technique G74)
- 15a-67 | The reader is Rule 18.21's inline reader on `c-18-report-reader.js`, showing spreads from 48em (seven views) and single pages under it (twelve views), keeping the lowest page number across the break | AL15a-2: Rule 18.21 opens a dialog only for a reader that fills the screen; brief section 7, item 2; 48em is DR-332's break
- 15a-68 | Only the Previous page and Next page buttons turn pages; V5's arrow-key handler goes; at either end a button keeps focus with `aria-disabled` and its reason | AL15a-3: the V5 walk lost focus to the body at page 12 and turned a page on ArrowLeft from Close (2.4.3, 2.4.7); the arrows belong to Rules 18.3 and 18.11
- 15a-69 | One `role="status"` line: "Page 3 of 12: Executive summary", "Pages 4 and 5 of 12: The public decision, and The question" | AL15a-4: 4.1.3; V5's "3 / 12" named no page
- 15a-70 | Full size grows the view to the page's height and scrolls sideways in Rule 18.11's frame | AL15a-5: V5's 702 px cap made a second, unnamed vertical scroller
- 15a-71 | Each printed piece has a PDF/X-4 press file and a tagged reading file aiming at PDF/UA-1 | AL15a-8 refined: research lead F3; Chromium's test output can make neither file whole
- 15a-72 | In print on Newsprint, Charcoal and Prussian, secondary text takes the primary ink unless the design director's print values measure 4.5 to 1 in the simulation | AL15a-13: Deep Stone on Newsprint prints at 3.83, Dim Newsprint on Charcoal at 3.58 and on Prussian at 2.90 through `GRACoL2013UNC_CRPC3.icc`
- 15a-73 | Print floors: body 10 pt, tables 9 pt, captions and source lines 8 pt, the Illustrative label at its item's caption size and 8 pt at least, running foot and folio 7 pt | AL15a-9: studio choices; WCAG sets no print size
- 15a-74 | Slide floors at 1920 by 1080: titles 36 pt, body 24 pt, chart labels, source lines and the Illustrative label 18 pt, footer 14 pt; body text 7 to 1 | AL15a-10: studio choices for a projected room

## Contracts

**Words the editor writes for the reader and the files** (the editor's item 4 and the design director's specs use these slots; the forms in quotation marks are mine to keep or change):

| Slot | Where | Form | Ruling |
|---|---|---|---|
| Page names, 12 | Status line, contents page, running foot, bookmarks, alts | One name a page, the same everywhere | AL15a-4 |
| Status, one page | `role="status"` line | "Page 3 of 12: Executive summary" | AL15a-4 |
| Status, a spread | Same line | "Pages 4 and 5 of 12: The public decision, and The question" | AL15a-4 |
| Buttons | Controls row | "Previous page", "Next page" at every width | AL15a-3 |
| Reason lines | Under the controls | "This is the first page.", "This is the last page." | AL15a-3, Rule 18.21 |
| Size choice | Fieldset | Legend "Page size"; "Fit width", "Full size" | AL15a-5, D2-1459 |
| Scroll frame name | The view at Full size | "Page 3 at full size", "Pages 4 and 5 at full size"; Rule 18.11's hint as written | AL15a-5 |
| Words disclosure | Summary | "Page 3 as text", "Pages 4 and 5 as text" | AL15a-7 |
| True-size line | Under 48em | "Open page 3 at true size", with file type and size (Rule 18.14) | AL15a-6, D4-564 |
| Page alts, 12 | Each C4 frame | Two sentences at most, naming the page, what the layout shows, the Illustrative status and that the words follow | AL15a-1 |
| Contents row alt | If the design director draws one | The pages in order with the dark beats named | AL15a-2 |
| Modal heading and Close | If a full-screen view is added | Heading names the report; "Close" | AL15a-2 |
| PDF title | Reading PDF's XMP `dc:title` and `<title>` | "Research brief 01: The decision behind the service" or the editor's title | AL15a-8 |
| PDF bookmarks | Reading PDF | One for each section and each page that opens one, matching the contents page | AL15a-8 |
| Link text | Reading PDF `/Contents` | The link's words and its Illustrative label (DR-308) | AL15a-8 |
| Slide titles | Each slide's title placeholder | Unique on every slide, including slides that show none | AL15a-10 |
| Chart and picture alts | Report, explainer, slides | The finding in one sentence, the values in a table beside it | AL15a-8, Rule 19.2 |

**Replies to the data lead** (their notes read at 20:56 UTC; written 20:56 UTC):

- **DV15a-13 item 7, chart words in print take Charcoal:** agreed, and it is AL15a-13 for every printed word. My simulation gives Deep Stone on the Newsprint ink 3.83 to 1 with the paper's white kept and 3.95 with it shown as white, the second matching your preview. It holds unless the design director's final values measure 4.5 to 1 in the main session's rerun.
- **Ticks at 8.1 pt:** they clear AL15a-9's 7 pt outer floor for chart labels and its 8 pt floor for captions and source lines.
- **Item 8, Verdigris marks:** my simulation agrees, 2.76 to 1 (`$AL/contrast-run-print-chart-marks.txt`, 20:56 UTC). A Verdigris fill that carries meaning in print takes the Charcoal keyline, as you rule; the darker Verdigris steps print at 3.62 (`verdigrisC25`) and 4.01 (`verdigrisC35`) if a chart needs a Verdigris mark with no keyline. Pillar Red on the Newsprint ink prints at 2.49 here (your preview, 2.51), and its keyline holds the edge, since Charcoal on the Newsprint ink prints at 6.09.
- **Item 10, Charcoal type from the black plate alone:** black alone (K 100) on the Newsprint tint simulates at 5.60 to 1, and at 5.71 on a K 15 tint, so type from the black plate keeps 4.5 to 1 in the simulation; the proof confirms it.

## Facts

Each fact is from a check I ran, with its time (UTC, `date -u`) and the file that holds its output. `$AL` is my scratch folder, `/tmp/claude-0/-home-user-Dustin-s-Command-Center/c84eb5c8-0382-5543-85b1-cf4212ae6b19/scratchpad/c15a/accessibility-lead`.

### V5's reader, walked by keyboard (20:50:56 UTC)

`$AL/v5_reader_walk.js` opened `$C15A/v5-src/v5.html` in Chromium 158.0.8127.36 (Playwright 1.63.0) at 1440 by 900, one tab, closed after; output `$AL/v5-reader-walk-output.txt`.

- "Open the report reader" opens the dialog with focus on Close. The counter reads "1 / 12" with `aria-live="polite"`.
- Enter pressed 11 times on Next reaches "12 / 12"; Next takes the native `disabled` attribute and **focus falls to the page's body**. The next Tab lands on Close. (AL15a-3 fixes this.)
- At Full size the page view fits the width (848 px wide, 848 px of content) but caps its height at 702 px over 1,056 px of page, so it scrolls up and down, with no `tabindex`, role or name. (AL15a-5.)
- With focus on Close, ArrowLeft turned the page back to "11 / 12": the arrow keys turn pages from anywhere in the dialog. (AL15a-3 drops them.)
- Escape closes the dialog and focus returns to "Open the report reader". (Kept for any modal, AL15a-2.)
- The first page button is named "Open report page 1: Cover" and holds a live page with one heading inside the button. (AL15a-1 places pictures instead.)

### Chromium's tagged PDF, tested (20:49:20 to 20:51:20 UTC)

`$AL/pdf-test/v5-p03-p07-test.html` sets V5's words for pages 03 and 07 on two Letter pages with the parts a report holds: a decorative mark and a running foot hidden by `aria-hidden` on the first page, a visible running foot on the second, H2 and H3 headings, a quotation, a list, a link, a chart as `<svg role="img" aria-label>`, a photograph placeholder as `<img alt>`, a decorative `<img alt="">`, and a table with a caption and `th scope`. `$AL/render_pdf_test.js` printed it with Playwright's `page.pdf()` and `tagged: true, outline: true` (Chromium 158.0.8127.36). `$AL/pdf_tag_check.py`, my partial check with pypdf 6.17.0, read the result; poppler's `pdfinfo` and `pdffonts` read it too. Output: `$AL/pdf-test/pdf-tag-check-output.txt`.

| Item | What Chromium wrote |
|---|---|
| Tagged, structure tree | Yes, `/MarkInfo /Marked true` and a `/StructTreeRoot` |
| Language | `/Lang (en-US)`, from `<html lang>` |
| Title shown in the window | Info `/Title` from `<title>`, and `/DisplayDocTitle true` |
| XMP metadata, PDF/UA identifier | **None**: no metadata stream, so no `dc:title` and no `pdfuaid:part` |
| Bookmarks | 3, one for each H2 and H3 |
| Headings | H2, H3, H2 as written: the HTML's levels pass through unchanged |
| Figures | 2 `/Figure`, each with its `/Alt` from `aria-label` or `alt` |
| Table | `/Table` with `/Caption`, 5 `/TH` each with its `/Scope` (Column or Row), 3 `/TD` |
| List, quote, link | `/L` with `/LI` and `/Lbl`, the item's words as `/NonStruct` (no `/LBody`); `/BlockQuote`; `/Link` with a `/StructParent` and **no `/Contents`** |
| Artifacts | **None on any page.** Content hidden by `aria-hidden` (the mark, the foot) and the decorative `<img alt="">` sit outside any marked content: on page 1, 2 text blocks, 6 paint operations and 1 image, neither tagged nor marked. The visible foot on page 2 is tagged as content, so a screen reader reads it |
| Fonts | Embedded, subset, with Unicode maps (`pdffonts`: emb yes, sub yes, uni yes) |
| Page boxes, color, version | MediaBox only (no TrimBox or BleedBox), RGB, `%PDF-1.4` header |

A second print, `$AL/render_pdf_test_footer.js`, moved the running foot into Chromium's own footer template (`displayHeaderFooter`): on every page its words sit outside any marked content again (2 text blocks a page), with no `/Artifact` mark. Output: `$AL/pdf-test/pdf-tag-check-footer-output.txt`.

### The press simulation (20:51:29 UTC)

`$AL/contrast_pairs.py --profile GRACoL2013UNC_CRPC3.icc --intent relative --bpc` (the profile the research lead downloaded, SHA-256 beginning `0c0d5b0893c66372`, which matches F1). Paper white simulates as `#F0F0F9`. The profile's own conversion of the brand inks (relative colorimetric with black point compensation; the design director chooses the intent and may build the values differently): Charcoal 83.5/57.6/27.5/92.2, Newsprint 13.7/11/14.1/0, Pillar Red 0/96.5/79.6/0.4, Prussian 100/78.8/1.6/46.3, Stone 59.2/43.1/28.6/35.7, Verdigris 69.8/20.8/42.7/26.3, Deep Stone 62.7/46.7/31.4/47.8, Dim Newsprint 31.8/25.1/27.5/10.6 (C/M/Y/K percent). These are my test conversions for the contrast check, never print values; the design director's are the ones that go to board 3.

Test pairs in CMYK (`$AL/print-ink-pairs.json`, output `$AL/contrast-run-print-ink-tests.txt`): black alone (K 100) prints at 7.66 to 1 on bare paper and 5.60 on the Newsprint tint above; on a K 15 test tint it prints at 5.71. Text in black alone stays above 4.5 to 1 on a light Newsprint ink in this simulation.

## Contrast table

**Script:** `/tmp/claude-0/-home-user-Dustin-s-Command-Center/c84eb5c8-0382-5543-85b1-cf4212ae6b19/scratchpad/c15a/accessibility-lead/contrast_pairs.py` (Python 3, Pillow for the press simulation only). Run with `python3 -I`.

- `python3 -I contrast_pairs.py` measures every pair print and slides can use from `work/build/tokens/tokens.json`: (A) every brand ink, the seven palette colors and the two derived text inks, on each of the four grounds Newsprint, White, Charcoal and Prussian; (B) every label token on the fill it sits on; (C) every graphic token on the ground its name gives. Each row gives the ratio, pass or fail at 4.5 and at 3 to 1, what the row needs and the tokens that name the pair.
- `python3 -I contrast_pairs.py pairs.json` measures only the pairs in a JSON list: each item `[fg, bg]` or `{"name", "fg", "bg", "kind": "text" | "large" | "graphic", "size_pt", "bold"}`, where a color is a hex (`"#121212"`), a token path (`"oa.color.text.secondary.onNewsprint"`) or `{"cmyk": [c, m, y, k]}` in percent. With `size_pt` the script applies WCAG's large-text line (18 pt, or 14 pt bold) itself. **This is the form for the design director's final pairs.**
- `--profile PATH.icc` adds table D, each pair as the press would print it through that profile (sRGB to CMYK by `--intent`, default relative colorimetric, `--bpc` for black point compensation; back to sRGB with the paper's white kept, or `--proof relative` to show the paper as white). With CMYK values in the JSON, the design director's own print values are measured directly.
- `--md` and `--json` write the tables and rows to files. It prints only what it computed: the tokens' colors and a profile's prediction, never a rendered page or a measured proof.

For the main session, on the design director's final pairs: `python3 -I /tmp/claude-0/-home-user-Dustin-s-Command-Center/c84eb5c8-0382-5543-85b1-cf4212ae6b19/scratchpad/c15a/accessibility-lead/contrast_pairs.py FINAL-PAIRS.json --profile /tmp/claude-0/-home-user-Dustin-s-Command-Center/c84eb5c8-0382-5543-85b1-cf4212ae6b19/scratchpad/c15a/research-lead/downloads/gracol2013unc-crpc3/GRACoL2013UNC_CRPC3.icc --intent relative --bpc --md OUT.md`

**How to read the verdicts.** In table A, a pair no text token names is a brand ink on a ground, and its verdict says what it may carry: "text at any size" (4.5 or more), "large text and marks only" (3 to 4.5) or "neither text nor marks" (under 3). Those rows are guidance for print and slides, never faults. A pair a token names passes or fails at the level it needs. In table C, a scale step of a chart under 3 to 1 against the page holds only with its edge or a printed value, which the data lead rules chart by chart; dividers, gridlines, tracks, bands, land and ghosts need no minimum (1.4.11 covers only what a reader needs to understand the content).

**Run at 20:51:29 UTC, screen colors** (`/tmp/claude-0/-home-user-Dustin-s-Command-Center/c84eb5c8-0382-5543-85b1-cf4212ae6b19/scratchpad/c15a/accessibility-lead/contrast-run-tokens.txt`, 126 rows, 1 fail: Pillar Red on Newsprint at 2.96 to 1 as a mark, which the approved 1 px Charcoal keyline carries, as `chart.pointKeyline` and `component.button.ask.keyline` say; the wordmark's ampersand is part of a logo):

**A. Every brand ink on every print and slide ground**

| Pair | Ink | Ground | Ratio | 4.5 to 1 | 3 to 1 | Needs | Verdict | Tokens that name this pair |
|---|---|---|---|---|---|---|---|---|
| Charcoal on Newsprint | palette.charcoal #121212 | surface.newsprint #DCD9D2 | 13.29 | pass | pass | 4.5 | pass | text.primary.onNewsprint; state.warning.text.onNewsprint; state.error.text.onNewsprint; state.success.text.onNewsprint; chart.label.onNewsprint; chart.categorical.labelBeside.group4.onNewsprint |
| Charcoal on White | palette.charcoal #121212 | surface.white #FFFFFF | 18.73 | pass | pass | 4.5 | pass | text.primary.onWhite; state.warning.text.onWhite; state.error.text.onWhite; state.success.text.onWhite |
| Charcoal on Prussian | palette.charcoal #121212 | surface.prussian #1F2D5A | 1.41 | fail | fail | 4.5 | neither text nor marks | none |
| Newsprint on White | palette.newsprint #DCD9D2 | surface.white #FFFFFF | 1.41 | fail | fail | 4.5 | neither text nor marks | none |
| Newsprint on Charcoal | palette.newsprint #DCD9D2 | surface.charcoal #121212 | 13.29 | pass | pass | 4.5 | pass | text.primary.onCharcoal; state.warning.text.onCharcoal; state.error.text.onCharcoal; state.success.text.onCharcoal; chart.label.onCharcoal; chart.categorical.labelBeside.group4.onCharcoal |
| Newsprint on Prussian | palette.newsprint #DCD9D2 | surface.prussian #1F2D5A | 9.42 | pass | pass | 4.5 | text at any size | none |
| White on Newsprint | palette.white #FFFFFF | surface.newsprint #DCD9D2 | 1.41 | fail | fail | 4.5 | neither text nor marks | none |
| White on Charcoal | palette.white #FFFFFF | surface.charcoal #121212 | 18.73 | pass | pass | 4.5 | text at any size | none |
| White on Prussian | palette.white #FFFFFF | surface.prussian #1F2D5A | 13.28 | pass | pass | 4.5 | pass | text.primary.onPrussian; state.warning.text.onPrussian; state.error.text.onPrussian; state.success.text.onPrussian |
| DeepStone on Newsprint | derived.deepStone #4E535B | surface.newsprint #DCD9D2 | 5.49 | pass | pass | 4.5 | pass | text.secondary.onNewsprint; state.muted.text.onNewsprint; state.disabled.text.onNewsprint; state.loading.text.onNewsprint; state.empty.text.onNewsprint; chart.secondary.onNewsprint; and 1 more |
| DeepStone on White | derived.deepStone #4E535B | surface.white #FFFFFF | 7.74 | pass | pass | 4.5 | pass | text.secondary.onWhite; state.muted.text.onWhite; state.disabled.text.onWhite; state.loading.text.onWhite; state.empty.text.onWhite; component.button.disabled.label.onWhite |
| DeepStone on Charcoal | derived.deepStone #4E535B | surface.charcoal #121212 | 2.42 | fail | fail | 4.5 | neither text nor marks | none |
| DeepStone on Prussian | derived.deepStone #4E535B | surface.prussian #1F2D5A | 1.72 | fail | fail | 4.5 | neither text nor marks | none |
| DimNewsprint on Newsprint | derived.dimNewsprint #A3A19C | surface.newsprint #DCD9D2 | 1.83 | fail | fail | 4.5 | neither text nor marks | none |
| DimNewsprint on White | derived.dimNewsprint #A3A19C | surface.white #FFFFFF | 2.58 | fail | fail | 4.5 | neither text nor marks | none |
| DimNewsprint on Charcoal | derived.dimNewsprint #A3A19C | surface.charcoal #121212 | 7.26 | pass | pass | 4.5 | pass | text.secondary.onCharcoal; state.muted.text.onCharcoal; state.disabled.text.onCharcoal; state.loading.text.onCharcoal; state.empty.text.onCharcoal; chart.secondary.onCharcoal; and 1 more |
| DimNewsprint on Prussian | derived.dimNewsprint #A3A19C | surface.prussian #1F2D5A | 5.14 | pass | pass | 4.5 | pass | text.secondary.onPrussian; state.muted.text.onPrussian; state.disabled.text.onPrussian; state.loading.text.onPrussian; state.empty.text.onPrussian; component.button.disabled.label.onPrussian |
| PillarRed on Newsprint | palette.pillarRed #E63946 | surface.newsprint #DCD9D2 | 2.96 | fail | fail | 4.5 | neither text nor marks | none |
| PillarRed on White | palette.pillarRed #E63946 | surface.white #FFFFFF | 4.17 | fail | pass | 4.5 | large text and marks only | none |
| PillarRed on Charcoal | palette.pillarRed #E63946 | surface.charcoal #121212 | 4.49 | fail | pass | 4.5 | large text and marks only | none |
| PillarRed on Prussian | palette.pillarRed #E63946 | surface.prussian #1F2D5A | 3.19 | fail | pass | 4.5 | large text and marks only | none |
| Prussian on Newsprint | palette.prussian #1F2D5A | surface.newsprint #DCD9D2 | 9.42 | pass | pass | 4.5 | text at any size | none |
| Prussian on White | palette.prussian #1F2D5A | surface.white #FFFFFF | 13.28 | pass | pass | 4.5 | text at any size | none |
| Prussian on Charcoal | palette.prussian #1F2D5A | surface.charcoal #121212 | 1.41 | fail | fail | 4.5 | neither text nor marks | none |
| Stone on Newsprint | palette.stone #5D636D | surface.newsprint #DCD9D2 | 4.29 | fail | pass | 4.5 | large text and marks only | none |
| Stone on White | palette.stone #5D636D | surface.white #FFFFFF | 6.05 | pass | pass | 4.5 | text at any size | none |
| Stone on Charcoal | palette.stone #5D636D | surface.charcoal #121212 | 3.10 | fail | pass | 4.5 | large text and marks only | none |
| Stone on Prussian | palette.stone #5D636D | surface.prussian #1F2D5A | 2.20 | fail | fail | 4.5 | neither text nor marks | none |
| Verdigris on Newsprint | palette.verdigris #4A7C74 | surface.newsprint #DCD9D2 | 3.37 | fail | pass | 4.5 | large text and marks only | none |
| Verdigris on White | palette.verdigris #4A7C74 | surface.white #FFFFFF | 4.74 | pass | pass | 4.5 | text at any size | none |
| Verdigris on Charcoal | palette.verdigris #4A7C74 | surface.charcoal #121212 | 3.95 | fail | pass | 4.5 | large text and marks only | none |
| Verdigris on Prussian | palette.verdigris #4A7C74 | surface.prussian #1F2D5A | 2.80 | fail | fail | 4.5 | neither text nor marks | none |

**B. Every label token on the fill it sits on (chips, buttons, chart fills)**

| Pair | Ink | Ground | Ratio | 4.5 to 1 | 3 to 1 | Needs | Verdict | Tokens that name this pair |
|---|---|---|---|---|---|---|---|---|
| action.ask.label.onNewsprint on action.ask.fill.onNewsprint | action.ask.label.onNewsprint #FFFFFF | action.ask.fill.onNewsprint #E63946 | 4.17 | fail | pass | 3 | pass | action.ask.label.onNewsprint on action.ask.fill.onNewsprint; action.ask.label.onWhite on action.ask.fill.onWhite; action.ask.label.onCharcoal on action.ask.fill.onCharcoal; component.button.ask.label.onNewsprint on component.button.ask.fill.onNewsprint; component.button.ask.label.onWhite on component.button.ask.fill.onWhite; component.button.ask.label.onCharcoal on component.button.ask.fill.onCharcoal |
| action.ask.label.onPrussian on action.ask.fill.onPrussian | action.ask.label.onPrussian #121212 | action.ask.fill.onPrussian #DCD9D2 | 13.29 | pass | pass | 3 | pass | action.ask.label.onPrussian on action.ask.fill.onPrussian; component.button.ask.label.onPrussian on component.button.ask.fill.onPrussian |
| action.primary.label.onCharcoal on action.primary.fill.onCharcoal | action.primary.label.onCharcoal #121212 | action.primary.fill.onCharcoal #DCD9D2 | 13.29 | pass | pass | 4.5 | pass | action.primary.label.onCharcoal on action.primary.fill.onCharcoal; action.primary.label.onPrussian on action.primary.fill.onPrussian; chart.labelOnSubject.onCharcoal on chart.subject.onCharcoal; chart.chip.label.onCharcoal on chart.chip.fill.onCharcoal; chart.categorical.label.group1.onCharcoal on chart.categorical.fill.group1.onCharcoal; component.button.primary.label.onCharcoal on component.button.primary.fill.onCharcoal; and 1 more |
| action.primary.label.onCharcoal on action.primary.fillHover.onCharcoal | action.primary.label.onCharcoal #121212 | action.primary.fillHover.onCharcoal #FFFFFF | 18.73 | pass | pass | 4.5 | pass | action.primary.label.onCharcoal on action.primary.fillHover.onCharcoal; action.primary.label.onPrussian on action.primary.fillHover.onPrussian; component.button.primary.label.onCharcoal on component.button.primary.fillHover.onCharcoal; component.button.primary.label.onPrussian on component.button.primary.fillHover.onPrussian |
| action.primary.label.onNewsprint on action.primary.fill.onNewsprint | action.primary.label.onNewsprint #FFFFFF | action.primary.fill.onNewsprint #121212 | 18.73 | pass | pass | 4.5 | pass | action.primary.label.onNewsprint on action.primary.fill.onNewsprint; action.primary.label.onWhite on action.primary.fill.onWhite; chart.labelOnSubject.onNewsprint on chart.subject.onNewsprint; chart.categorical.label.group1.onNewsprint on chart.categorical.fill.group1.onNewsprint; component.button.primary.label.onNewsprint on component.button.primary.fill.onNewsprint; component.button.primary.label.onWhite on component.button.primary.fill.onWhite |
| action.primary.label.onNewsprint on action.primary.fillHover.onNewsprint | action.primary.label.onNewsprint #FFFFFF | action.primary.fillHover.onNewsprint #1F2D5A | 13.28 | pass | pass | 4.5 | pass | action.primary.label.onNewsprint on action.primary.fillHover.onNewsprint; action.primary.label.onWhite on action.primary.fillHover.onWhite; chart.diverging.label.step1.onNewsprint on chart.diverging.fill.step1.onNewsprint; chart.categorical.label.group3.onNewsprint on chart.categorical.fill.group3.onNewsprint; component.button.primary.label.onNewsprint on component.button.primary.fillHover.onNewsprint; component.button.primary.label.onWhite on component.button.primary.fillHover.onWhite |
| chart.categorical.label.group2.onNewsprint on chart.categorical.fill.group2.onNewsprint | chart.categorical.label.group2.onNewsprint #FFFFFF | chart.categorical.fill.group2.onNewsprint #4A7C74 | 4.74 | pass | pass | 4.5 | pass | chart.categorical.label.group2.onNewsprint on chart.categorical.fill.group2.onNewsprint; chart.categorical.label.group2.onCharcoal on chart.categorical.fill.group2.onCharcoal |
| chart.chip.label.onNewsprint on chart.chip.fill.onNewsprint | chart.chip.label.onNewsprint #DCD9D2 | chart.chip.fill.onNewsprint #121212 | 13.29 | pass | pass | 4.5 | pass | chart.chip.label.onNewsprint on chart.chip.fill.onNewsprint |
| chart.diverging.label.step1.onCharcoal on chart.diverging.fill.step1.onCharcoal | chart.diverging.label.step1.onCharcoal #121212 | chart.diverging.fill.step1.onCharcoal #828A9D | 5.42 | pass | pass | 4.5 | pass | chart.diverging.label.step1.onCharcoal on chart.diverging.fill.step1.onCharcoal |
| chart.diverging.label.step2.onCharcoal on chart.diverging.fill.step2.onCharcoal | chart.diverging.label.step2.onCharcoal #DCD9D2 | chart.diverging.fill.step2.onCharcoal #505C7D | 4.70 | pass | pass | 4.5 | pass | chart.diverging.label.step2.onCharcoal on chart.diverging.fill.step2.onCharcoal |
| chart.diverging.label.step2.onNewsprint on chart.diverging.fill.step2.onNewsprint | chart.diverging.label.step2.onNewsprint #121212 | chart.diverging.fill.step2.onNewsprint #8E94A4 | 6.18 | pass | pass | 4.5 | pass | chart.diverging.label.step2.onNewsprint on chart.diverging.fill.step2.onNewsprint; chart.categorical.label.group3.onCharcoal on chart.categorical.fill.group3.onCharcoal |
| chart.diverging.label.step3.onCharcoal on chart.diverging.fill.step3.onCharcoal | chart.diverging.label.step3.onCharcoal #DCD9D2 | chart.diverging.fill.step3.onCharcoal #252729 | 10.64 | pass | pass | 4.5 | pass | chart.diverging.label.step3.onCharcoal on chart.diverging.fill.step3.onCharcoal |
| chart.diverging.label.step3.onNewsprint on chart.diverging.fill.step3.onNewsprint | chart.diverging.label.step3.onNewsprint #121212 | chart.diverging.fill.step3.onNewsprint #CECDC7 | 11.76 | pass | pass | 4.5 | pass | chart.diverging.label.step3.onNewsprint on chart.diverging.fill.step3.onNewsprint |
| chart.diverging.label.step4.onCharcoal on chart.diverging.fill.step4.onCharcoal | chart.diverging.label.step4.onCharcoal #DCD9D2 | chart.diverging.fill.step4.onCharcoal #3F655E | 4.61 | pass | pass | 4.5 | pass | chart.diverging.label.step4.onCharcoal on chart.diverging.fill.step4.onCharcoal; chart.sequential.label.step3.onCharcoal on chart.sequential.fill.step3.onCharcoal |
| chart.diverging.label.step4.onNewsprint on chart.diverging.fill.step4.onNewsprint | chart.diverging.label.step4.onNewsprint #121212 | chart.diverging.fill.step4.onNewsprint #9AAEA6 | 8.01 | pass | pass | 4.5 | pass | chart.diverging.label.step4.onNewsprint on chart.diverging.fill.step4.onNewsprint; chart.sequential.label.step5.onCharcoal on chart.sequential.fill.step5.onCharcoal |
| chart.diverging.label.step5.onCharcoal on chart.diverging.fill.step5.onCharcoal | chart.diverging.label.step5.onCharcoal #121212 | chart.diverging.fill.step5.onCharcoal #6F938B | 5.55 | pass | pass | 4.5 | pass | chart.diverging.label.step5.onCharcoal on chart.diverging.fill.step5.onCharcoal; chart.sequential.label.step4.onCharcoal on chart.sequential.fill.step4.onCharcoal |
| chart.diverging.label.step5.onNewsprint on chart.diverging.fill.step5.onNewsprint | chart.diverging.label.step5.onNewsprint #FFFFFF | chart.diverging.fill.step5.onNewsprint #3C5F59 | 7.06 | pass | pass | 4.5 | pass | chart.diverging.label.step5.onNewsprint on chart.diverging.fill.step5.onNewsprint |
| chart.magnitude.label.step1.onCharcoal on chart.magnitude.fill.step1.onCharcoal | chart.magnitude.label.step1.onCharcoal #DCD9D2 | chart.magnitude.fill.step1.onCharcoal #232426 | 11.02 | pass | pass | 4.5 | pass | chart.magnitude.label.step1.onCharcoal on chart.magnitude.fill.step1.onCharcoal |
| chart.magnitude.label.step1.onNewsprint on chart.magnitude.fill.step1.onNewsprint | chart.magnitude.label.step1.onNewsprint #121212 | chart.magnitude.fill.step1.onNewsprint #CCCAC5 | 11.44 | pass | pass | 4.5 | pass | chart.magnitude.label.step1.onNewsprint on chart.magnitude.fill.step1.onNewsprint |
| chart.magnitude.label.step2.onCharcoal on chart.magnitude.fill.step2.onCharcoal | chart.magnitude.label.step2.onCharcoal #DCD9D2 | chart.magnitude.fill.step2.onCharcoal #3D4046 | 7.37 | pass | pass | 4.5 | pass | chart.magnitude.label.step2.onCharcoal on chart.magnitude.fill.step2.onCharcoal |
| chart.magnitude.label.step2.onNewsprint on chart.magnitude.fill.step2.onNewsprint | chart.magnitude.label.step2.onNewsprint #121212 | chart.magnitude.fill.step2.onNewsprint #A1A2A3 | 7.33 | pass | pass | 4.5 | pass | chart.magnitude.label.step2.onNewsprint on chart.magnitude.fill.step2.onNewsprint; chart.magnitude.label.step3.onCharcoal on chart.magnitude.fill.step3.onCharcoal |
| chart.magnitude.label.step3.onNewsprint on chart.magnitude.fill.step3.onNewsprint | chart.magnitude.label.step3.onNewsprint #DCD9D2 | chart.magnitude.fill.step3.onNewsprint #555A63 | 4.92 | pass | pass | 4.5 | pass | chart.magnitude.label.step3.onNewsprint on chart.magnitude.fill.step3.onNewsprint |
| chart.magnitude.label.step4.onCharcoal on chart.magnitude.fill.step4.onCharcoal | chart.magnitude.label.step4.onCharcoal #121212 | chart.magnitude.fill.step4.onCharcoal #C8C6C2 | 10.98 | pass | pass | 4.5 | pass | chart.magnitude.label.step4.onCharcoal on chart.magnitude.fill.step4.onCharcoal |
| chart.magnitude.label.step4.onNewsprint on chart.magnitude.fill.step4.onNewsprint | chart.magnitude.label.step4.onNewsprint #DCD9D2 | chart.magnitude.fill.step4.onNewsprint #2E3034 | 9.38 | pass | pass | 4.5 | pass | chart.magnitude.label.step4.onNewsprint on chart.magnitude.fill.step4.onNewsprint |
| chart.sequential.label.step1.onCharcoal on chart.sequential.fill.step1.onCharcoal | chart.sequential.label.step1.onCharcoal #DCD9D2 | chart.sequential.fill.step1.onCharcoal #202A28 | 10.47 | pass | pass | 4.5 | pass | chart.sequential.label.step1.onCharcoal on chart.sequential.fill.step1.onCharcoal |
| chart.sequential.label.step1.onNewsprint on chart.sequential.fill.step1.onNewsprint | chart.sequential.label.step1.onNewsprint #121212 | chart.sequential.fill.step1.onNewsprint #C1C8C0 | 10.96 | pass | pass | 4.5 | pass | chart.sequential.label.step1.onNewsprint on chart.sequential.fill.step1.onNewsprint |
| chart.sequential.label.step2.onCharcoal on chart.sequential.fill.step2.onCharcoal | chart.sequential.label.step2.onCharcoal #DCD9D2 | chart.sequential.fill.step2.onCharcoal #2E4340 | 7.48 | pass | pass | 4.5 | pass | chart.sequential.label.step2.onCharcoal on chart.sequential.fill.step2.onCharcoal |
| chart.sequential.label.step2.onNewsprint on chart.sequential.fill.step2.onNewsprint | chart.sequential.label.step2.onNewsprint #121212 | chart.sequential.fill.step2.onNewsprint #97ACA4 | 7.81 | pass | pass | 4.5 | pass | chart.sequential.label.step2.onNewsprint on chart.sequential.fill.step2.onNewsprint |
| chart.sequential.label.step3.onNewsprint on chart.sequential.fill.step3.onNewsprint | chart.sequential.label.step3.onNewsprint #121212 | chart.sequential.fill.step3.onNewsprint #6D9189 | 5.41 | pass | pass | 4.5 | pass | chart.sequential.label.step3.onNewsprint on chart.sequential.fill.step3.onNewsprint |
| chart.sequential.label.step4.onNewsprint on chart.sequential.fill.step4.onNewsprint | chart.sequential.label.step4.onNewsprint #FFFFFF | chart.sequential.fill.step4.onNewsprint #47756E | 5.20 | pass | pass | 4.5 | pass | chart.sequential.label.step4.onNewsprint on chart.sequential.fill.step4.onNewsprint |
| chart.sequential.label.step5.onNewsprint on chart.sequential.fill.step5.onNewsprint | chart.sequential.label.step5.onNewsprint #FFFFFF | chart.sequential.fill.step5.onNewsprint #36544F | 8.27 | pass | pass | 4.5 | pass | chart.sequential.label.step5.onNewsprint on chart.sequential.fill.step5.onNewsprint |

**C. Every graphic token on the ground its name gives (SC 1.4.11; dividers, gridlines, tracks, bands, land and ghosts need no minimum)**

| Pair | Ink | Ground | Ratio | 4.5 to 1 | 3 to 1 | Needs | Verdict | Tokens that name this pair |
|---|---|---|---|---|---|---|---|---|
| border.hairline.onCharcoal | border.hairline.onCharcoal #5D636D | surface.charcoal #121212 | 3.10 | fail | pass | none | no minimum (decorative or repeated) | border.hairline.onCharcoal |
| border.hairline.onNewsprint | border.hairline.onNewsprint #5D636D | surface.newsprint #DCD9D2 | 4.29 | fail | pass | none | no minimum (decorative or repeated) | border.hairline.onNewsprint |
| border.hairline.onPrussian | border.hairline.onPrussian #FFFFFF | surface.prussian #1F2D5A | 13.28 | pass | pass | none | no minimum (decorative or repeated) | border.hairline.onPrussian |
| border.hairline.onWhite | border.hairline.onWhite #5D636D | surface.white #FFFFFF | 6.05 | pass | pass | none | no minimum (decorative or repeated) | border.hairline.onWhite |
| chart.categorical.fill.group3.onCharcoal | chart.categorical.fill.group3.onCharcoal #8E94A4 | surface.charcoal #121212 | 6.18 | pass | pass | 3 | pass | chart.categorical.fill.group3.onCharcoal |
| chart.categorical.fill.group3.onNewsprint | chart.categorical.fill.group3.onNewsprint #1F2D5A | surface.newsprint #DCD9D2 | 9.42 | pass | pass | 3 | pass | chart.categorical.fill.group3.onNewsprint |
| chart.categorical.fill.group4.onCharcoal | chart.categorical.fill.group4.onCharcoal #5D636D | surface.charcoal #121212 | 3.10 | fail | pass | 3 | pass | chart.categorical.fill.group4.onCharcoal |
| chart.diverging.fill.step1.onCharcoal | chart.diverging.fill.step1.onCharcoal #828A9D | surface.charcoal #121212 | 5.42 | pass | pass | 3 | pass | chart.diverging.fill.step1.onCharcoal |
| chart.diverging.fill.step1.onNewsprint | chart.diverging.fill.step1.onNewsprint #1F2D5A | surface.newsprint #DCD9D2 | 9.42 | pass | pass | 3 | pass | chart.diverging.fill.step1.onNewsprint |
| chart.diverging.fill.step2.onCharcoal | chart.diverging.fill.step2.onCharcoal #505C7D | surface.charcoal #121212 | 2.83 | fail | fail | 3 | under 3 against the page: holds only with its edge or a printed value (the data lead rules each chart) | chart.diverging.fill.step2.onCharcoal |
| chart.diverging.fill.step2.onNewsprint | chart.diverging.fill.step2.onNewsprint #8E94A4 | surface.newsprint #DCD9D2 | 2.15 | fail | fail | 3 | under 3 against the page: holds only with its edge or a printed value (the data lead rules each chart) | chart.diverging.fill.step2.onNewsprint |
| chart.diverging.fill.step3.onCharcoal | chart.diverging.fill.step3.onCharcoal #252729 | surface.charcoal #121212 | 1.25 | fail | fail | 3 | under 3 against the page: holds only with its edge or a printed value (the data lead rules each chart) | chart.diverging.fill.step3.onCharcoal |
| chart.diverging.fill.step3.onNewsprint | chart.diverging.fill.step3.onNewsprint #CECDC7 | surface.newsprint #DCD9D2 | 1.13 | fail | fail | 3 | under 3 against the page: holds only with its edge or a printed value (the data lead rules each chart) | chart.diverging.fill.step3.onNewsprint |
| chart.diverging.fill.step4.onCharcoal | chart.diverging.fill.step4.onCharcoal #3F655E | surface.charcoal #121212 | 2.89 | fail | fail | 3 | under 3 against the page: holds only with its edge or a printed value (the data lead rules each chart) | chart.diverging.fill.step4.onCharcoal; chart.sequential.fill.step3.onCharcoal |
| chart.diverging.fill.step4.onNewsprint | chart.diverging.fill.step4.onNewsprint #9AAEA6 | surface.newsprint #DCD9D2 | 1.66 | fail | fail | 3 | under 3 against the page: holds only with its edge or a printed value (the data lead rules each chart) | chart.diverging.fill.step4.onNewsprint |
| chart.diverging.fill.step5.onCharcoal | chart.diverging.fill.step5.onCharcoal #6F938B | surface.charcoal #121212 | 5.55 | pass | pass | 3 | pass | chart.diverging.fill.step5.onCharcoal; chart.sequential.fill.step4.onCharcoal |
| chart.diverging.fill.step5.onNewsprint | chart.diverging.fill.step5.onNewsprint #3C5F59 | surface.newsprint #DCD9D2 | 5.01 | pass | pass | 3 | pass | chart.diverging.fill.step5.onNewsprint |
| chart.ghost.onCharcoal | chart.ghost.onCharcoal #3D4046 | surface.charcoal #121212 | 1.80 | fail | fail | none | no minimum (decorative or repeated) | chart.ghost.onCharcoal |
| chart.ghost.onNewsprint | chart.ghost.onNewsprint #A1A2A3 | surface.newsprint #DCD9D2 | 1.81 | fail | fail | none | no minimum (decorative or repeated) | chart.ghost.onNewsprint |
| chart.gridline.onCharcoal | chart.gridline.onCharcoal #393C41 | surface.charcoal #121212 | 1.69 | fail | fail | none | no minimum (decorative or repeated) | chart.gridline.onCharcoal |
| chart.gridline.onNewsprint | chart.gridline.onNewsprint #B4B4B3 | surface.newsprint #DCD9D2 | 1.47 | fail | fail | none | no minimum (decorative or repeated) | chart.gridline.onNewsprint |
| chart.land.onCharcoal | chart.land.onCharcoal #202122 | surface.charcoal #121212 | 1.16 | fail | fail | none | no minimum (decorative or repeated) | chart.land.onCharcoal |
| chart.land.onNewsprint | chart.land.onNewsprint #ECEAE6 | surface.newsprint #DCD9D2 | 1.17 | fail | fail | none | no minimum (decorative or repeated) | chart.land.onNewsprint |
| chart.lightFill.onCharcoal | chart.lightFill.onCharcoal #5D636D | surface.charcoal #121212 | 3.10 | fail | pass | none | no minimum (its value is printed) | chart.lightFill.onCharcoal |
| chart.lightFill.onNewsprint | chart.lightFill.onNewsprint #A1A2A3 | surface.newsprint #DCD9D2 | 1.81 | fail | fail | none | no minimum (its value is printed) | chart.lightFill.onNewsprint |
| chart.magnitude.fill.step1.onCharcoal | chart.magnitude.fill.step1.onCharcoal #232426 | surface.charcoal #121212 | 1.21 | fail | fail | 3 | under 3 against the page: holds only with its edge or a printed value (the data lead rules each chart) | chart.magnitude.fill.step1.onCharcoal |
| chart.magnitude.fill.step1.onNewsprint | chart.magnitude.fill.step1.onNewsprint #CCCAC5 | surface.newsprint #DCD9D2 | 1.16 | fail | fail | 3 | under 3 against the page: holds only with its edge or a printed value (the data lead rules each chart) | chart.magnitude.fill.step1.onNewsprint |
| chart.magnitude.fill.step2.onCharcoal | chart.magnitude.fill.step2.onCharcoal #3D4046 | surface.charcoal #121212 | 1.80 | fail | fail | 3 | under 3 against the page: holds only with its edge or a printed value (the data lead rules each chart) | chart.magnitude.fill.step2.onCharcoal |
| chart.magnitude.fill.step2.onNewsprint | chart.magnitude.fill.step2.onNewsprint #A1A2A3 | surface.newsprint #DCD9D2 | 1.81 | fail | fail | 3 | under 3 against the page: holds only with its edge or a printed value (the data lead rules each chart) | chart.magnitude.fill.step2.onNewsprint |
| chart.magnitude.fill.step3.onCharcoal | chart.magnitude.fill.step3.onCharcoal #A1A2A3 | surface.charcoal #121212 | 7.33 | pass | pass | 3 | pass | chart.magnitude.fill.step3.onCharcoal |
| chart.magnitude.fill.step3.onNewsprint | chart.magnitude.fill.step3.onNewsprint #555A63 | surface.newsprint #DCD9D2 | 4.92 | pass | pass | 3 | pass | chart.magnitude.fill.step3.onNewsprint |
| chart.magnitude.fill.step4.onCharcoal | chart.magnitude.fill.step4.onCharcoal #C8C6C2 | surface.charcoal #121212 | 10.98 | pass | pass | 3 | pass | chart.magnitude.fill.step4.onCharcoal |
| chart.magnitude.fill.step4.onNewsprint | chart.magnitude.fill.step4.onNewsprint #2E3034 | surface.newsprint #DCD9D2 | 9.38 | pass | pass | 3 | pass | chart.magnitude.fill.step4.onNewsprint |
| chart.sequential.fill.step1.onCharcoal | chart.sequential.fill.step1.onCharcoal #202A28 | surface.charcoal #121212 | 1.27 | fail | fail | 3 | under 3 against the page: holds only with its edge or a printed value (the data lead rules each chart) | chart.sequential.fill.step1.onCharcoal |
| chart.sequential.fill.step1.onNewsprint | chart.sequential.fill.step1.onNewsprint #C1C8C0 | surface.newsprint #DCD9D2 | 1.21 | fail | fail | 3 | under 3 against the page: holds only with its edge or a printed value (the data lead rules each chart) | chart.sequential.fill.step1.onNewsprint |
| chart.sequential.fill.step2.onCharcoal | chart.sequential.fill.step2.onCharcoal #2E4340 | surface.charcoal #121212 | 1.78 | fail | fail | 3 | under 3 against the page: holds only with its edge or a printed value (the data lead rules each chart) | chart.sequential.fill.step2.onCharcoal |
| chart.sequential.fill.step2.onNewsprint | chart.sequential.fill.step2.onNewsprint #97ACA4 | surface.newsprint #DCD9D2 | 1.70 | fail | fail | 3 | under 3 against the page: holds only with its edge or a printed value (the data lead rules each chart) | chart.sequential.fill.step2.onNewsprint |
| chart.sequential.fill.step3.onNewsprint | chart.sequential.fill.step3.onNewsprint #6D9189 | surface.newsprint #DCD9D2 | 2.46 | fail | fail | 3 | under 3 against the page: holds only with its edge or a printed value (the data lead rules each chart) | chart.sequential.fill.step3.onNewsprint |
| chart.sequential.fill.step4.onNewsprint | chart.sequential.fill.step4.onNewsprint #47756E | surface.newsprint #DCD9D2 | 3.69 | fail | pass | 3 | pass | chart.sequential.fill.step4.onNewsprint |
| chart.sequential.fill.step5.onCharcoal | chart.sequential.fill.step5.onCharcoal #9AAEA6 | surface.charcoal #121212 | 8.01 | pass | pass | 3 | pass | chart.sequential.fill.step5.onCharcoal |
| chart.sequential.fill.step5.onNewsprint | chart.sequential.fill.step5.onNewsprint #36544F | surface.newsprint #DCD9D2 | 5.87 | pass | pass | 3 | pass | chart.sequential.fill.step5.onNewsprint |
| chart.sequential.outline.onCharcoal | chart.sequential.outline.onCharcoal #9AAEA6 | surface.charcoal #121212 | 8.01 | pass | pass | 3 | pass | chart.sequential.outline.onCharcoal |
| chart.sequential.outline.onNewsprint | chart.sequential.outline.onNewsprint #36544F | surface.newsprint #DCD9D2 | 5.87 | pass | pass | 3 | pass | chart.sequential.outline.onNewsprint |
| chart.track.onCharcoal | chart.track.onCharcoal #323438 | surface.charcoal #121212 | 1.50 | fail | fail | none | no minimum (decorative or repeated) | chart.track.onCharcoal |
| chart.track.onNewsprint | chart.track.onNewsprint #CCCAC5 | surface.newsprint #DCD9D2 | 1.16 | fail | fail | none | no minimum (decorative or repeated) | chart.track.onNewsprint |
| data.context.onCharcoal | data.context.onCharcoal #878A8F | surface.charcoal #121212 | 5.41 | pass | pass | 3 | pass | data.context.onCharcoal; chart.context.onCharcoal; chart.leader.onCharcoal |
| focus.ring.onNewsprint | focus.ring.onNewsprint #4A7C74 | surface.newsprint #DCD9D2 | 3.37 | fail | pass | 3 | pass | focus.ring.onNewsprint; state.success.mark.onNewsprint; chart.categorical.fill.group2.onNewsprint |
| focus.ring.onWhite | focus.ring.onWhite #4A7C74 | surface.white #FFFFFF | 4.74 | pass | pass | 3 | pass | focus.ring.onWhite; state.success.mark.onWhite |
| graphic.essential.onCharcoal | graphic.essential.onCharcoal #DCD9D2 | surface.charcoal #121212 | 13.29 | pass | pass | 3 | pass | graphic.essential.onCharcoal; border.strong.onCharcoal; focus.ring.onCharcoal; identity.hingeDivider.onCharcoal; state.selected.bar.onCharcoal; state.warning.mark.onCharcoal; and 7 more |
| graphic.essential.onNewsprint | graphic.essential.onNewsprint #121212 | surface.newsprint #DCD9D2 | 13.29 | pass | pass | 3 | pass | graphic.essential.onNewsprint; border.strong.onNewsprint; identity.hingeDivider.onNewsprint; state.selected.bar.onNewsprint; state.warning.mark.onNewsprint; data.emphasis.onNewsprint; and 8 more |
| graphic.essential.onPrussian | graphic.essential.onPrussian #DCD9D2 | surface.prussian #1F2D5A | 9.42 | pass | pass | 3 | pass | graphic.essential.onPrussian; border.strong.onPrussian; focus.ring.onPrussian; state.warning.mark.onPrussian; state.error.bar.onPrussian; state.success.mark.onPrussian; and 2 more |
| graphic.essential.onWhite | graphic.essential.onWhite #121212 | surface.white #FFFFFF | 18.73 | pass | pass | 3 | pass | graphic.essential.onWhite; border.strong.onWhite; identity.hingeDivider.onWhite; state.selected.bar.onWhite; state.warning.mark.onWhite; data.emphasis.onWhite; and 1 more |
| graphic.subtle.onCharcoal | graphic.subtle.onCharcoal #A3A19C | surface.charcoal #121212 | 7.26 | pass | pass | 3 | pass | graphic.subtle.onCharcoal; state.muted.mark.onCharcoal; state.disabled.edge.onCharcoal; state.loading.mark.onCharcoal; state.empty.edge.onCharcoal; component.button.disabled.edge.onCharcoal |
| graphic.subtle.onNewsprint | graphic.subtle.onNewsprint #5D636D | surface.newsprint #DCD9D2 | 4.29 | fail | pass | 3 | pass | graphic.subtle.onNewsprint; state.muted.mark.onNewsprint; state.loading.mark.onNewsprint; state.empty.edge.onNewsprint; data.context.onNewsprint; chart.context.onNewsprint; and 2 more |
| graphic.subtle.onPrussian | graphic.subtle.onPrussian #A3A19C | surface.prussian #1F2D5A | 5.14 | pass | pass | 3 | pass | graphic.subtle.onPrussian; state.muted.mark.onPrussian; state.disabled.edge.onPrussian; state.loading.mark.onPrussian; state.empty.edge.onPrussian; data.context.onPrussian; and 1 more |
| graphic.subtle.onWhite | graphic.subtle.onWhite #5D636D | surface.white #FFFFFF | 6.05 | pass | pass | 3 | pass | graphic.subtle.onWhite; state.muted.mark.onWhite; state.loading.mark.onWhite; state.empty.edge.onWhite; data.context.onWhite |
| identity.signature.onCharcoal | identity.signature.onCharcoal #E63946 | surface.charcoal #121212 | 4.49 | fail | pass | 3 | pass | identity.signature.onCharcoal; state.error.bar.onCharcoal; data.emphasisRed.onCharcoal; chart.point.onCharcoal; component.icon.accent.onCharcoal |
| identity.signature.onNewsprint | identity.signature.onNewsprint #E63946 | surface.newsprint #DCD9D2 | 2.96 | fail | fail | 3 | FAIL, holds with its 1 px Charcoal keyline (chart.pointKeyline, component.button.ask.keyline); the wordmark ampersand is part of a logo | identity.signature.onNewsprint; state.error.bar.onNewsprint; data.emphasisRed.onNewsprint; chart.point.onNewsprint; component.icon.accent.onNewsprint |
| identity.signature.onPrussian | identity.signature.onPrussian #FFFFFF | surface.prussian #1F2D5A | 13.28 | pass | pass | 3 | pass | identity.signature.onPrussian; identity.hingeDivider.onPrussian; state.selected.bar.onPrussian; component.icon.accent.onPrussian |
| identity.signature.onWhite | identity.signature.onWhite #E63946 | surface.white #FFFFFF | 4.17 | fail | pass | 3 | pass | identity.signature.onWhite; state.error.bar.onWhite; data.emphasisRed.onWhite; component.icon.accent.onWhite |
| state.disabled.edge.onNewsprint | state.disabled.edge.onNewsprint #4E535B | surface.newsprint #DCD9D2 | 5.49 | pass | pass | 3 | pass | state.disabled.edge.onNewsprint; component.button.disabled.edge.onNewsprint |
| state.disabled.edge.onWhite | state.disabled.edge.onWhite #4E535B | surface.white #FFFFFF | 7.74 | pass | pass | 3 | pass | state.disabled.edge.onWhite; component.button.disabled.edge.onWhite |
| state.success.mark.onCharcoal | state.success.mark.onCharcoal #4A7C74 | surface.charcoal #121212 | 3.95 | fail | pass | 3 | pass | state.success.mark.onCharcoal; chart.categorical.fill.group2.onCharcoal |

Rows: 126. Fails at the level each row needs: 1.


**Run at 20:51:29 UTC, the press simulation** (`/tmp/claude-0/-home-user-Dustin-s-Command-Center/c84eb5c8-0382-5543-85b1-cf4212ae6b19/scratchpad/c15a/accessibility-lead/contrast-run-press.txt`; tables A to C repeat as above, so only D is pasted; 3 printed fails, the three secondary-text pairs of AL15a-13):

Press simulation: GRACoL2013UNC_CRPC3.icc, sRGB to CMYK by relative colorimetric, black point compensation on; CMYK to sRGB by absolute colorimetric (paper white kept). Paper white simulates as #F0F0F9. A simulation from the profile, never a measured proof.

**D. The same pairs as the press would print them (simulated)**

| Pair | Ink | Ground | Screen ratio | Printed ink | Printed ground | Printed ratio | 4.5 to 1 | 3 to 1 | Needs | Verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| Charcoal on Newsprint | palette.charcoal #121212 | surface.newsprint #DCD9D2 | 13.29 | #454649 (CMYK 83.5/57.6/27.5/92.2) | #D1CFD0 (CMYK 13.7/11/14.1/0) | 6.09 | pass | pass | 4.5 | pass |
| Charcoal on White | palette.charcoal #121212 | surface.white #FFFFFF | 18.73 | #454649 (CMYK 83.5/57.6/27.5/92.2) | #F0F0F9 (CMYK 0/0/0/0) | 8.33 | pass | pass | 4.5 | pass |
| Charcoal on Prussian | palette.charcoal #121212 | surface.prussian #1F2D5A | 1.41 | #454649 (CMYK 83.5/57.6/27.5/92.2) | #4E526D (CMYK 100/78.8/1.6/46.3) | 1.24 | fail | fail | 4.5 | neither text nor marks |
| Newsprint on White | palette.newsprint #DCD9D2 | surface.white #FFFFFF | 1.41 | #D1CFD0 (CMYK 13.7/11/14.1/0) | #F0F0F9 (CMYK 0/0/0/0) | 1.37 | fail | fail | 4.5 | neither text nor marks |
| Newsprint on Charcoal | palette.newsprint #DCD9D2 | surface.charcoal #121212 | 13.29 | #D1CFD0 (CMYK 13.7/11/14.1/0) | #454649 (CMYK 83.5/57.6/27.5/92.2) | 6.09 | pass | pass | 4.5 | pass |
| Newsprint on Prussian | palette.newsprint #DCD9D2 | surface.prussian #1F2D5A | 9.42 | #D1CFD0 (CMYK 13.7/11/14.1/0) | #4E526D (CMYK 100/78.8/1.6/46.3) | 4.92 | pass | pass | 4.5 | text at any size |
| White on Newsprint | palette.white #FFFFFF | surface.newsprint #DCD9D2 | 1.41 | #F0F0F9 (CMYK 0/0/0/0) | #D1CFD0 (CMYK 13.7/11/14.1/0) | 1.37 | fail | fail | 4.5 | neither text nor marks |
| White on Charcoal | palette.white #FFFFFF | surface.charcoal #121212 | 18.73 | #F0F0F9 (CMYK 0/0/0/0) | #454649 (CMYK 83.5/57.6/27.5/92.2) | 8.33 | pass | pass | 4.5 | text at any size |
| White on Prussian | palette.white #FFFFFF | surface.prussian #1F2D5A | 13.28 | #F0F0F9 (CMYK 0/0/0/0) | #4E526D (CMYK 100/78.8/1.6/46.3) | 6.74 | pass | pass | 4.5 | pass |
| DeepStone on Newsprint | derived.deepStone #4E535B | surface.newsprint #DCD9D2 | 5.49 | #60646C (CMYK 62.7/46.7/31.4/47.8) | #D1CFD0 (CMYK 13.7/11/14.1/0) | 3.83 | fail | pass | 4.5 | FAIL |
| DeepStone on White | derived.deepStone #4E535B | surface.white #FFFFFF | 7.74 | #60646C (CMYK 62.7/46.7/31.4/47.8) | #F0F0F9 (CMYK 0/0/0/0) | 5.24 | pass | pass | 4.5 | pass |
| DeepStone on Charcoal | derived.deepStone #4E535B | surface.charcoal #121212 | 2.42 | #60646C (CMYK 62.7/46.7/31.4/47.8) | #454649 (CMYK 83.5/57.6/27.5/92.2) | 1.59 | fail | fail | 4.5 | neither text nor marks |
| DeepStone on Prussian | derived.deepStone #4E535B | surface.prussian #1F2D5A | 1.72 | #60646C (CMYK 62.7/46.7/31.4/47.8) | #4E526D (CMYK 100/78.8/1.6/46.3) | 1.29 | fail | fail | 4.5 | neither text nor marks |
| DimNewsprint on Newsprint | derived.dimNewsprint #A3A19C | surface.newsprint #DCD9D2 | 1.83 | #A09FA1 (CMYK 31.8/25.1/27.5/10.6) | #D1CFD0 (CMYK 13.7/11/14.1/0) | 1.70 | fail | fail | 4.5 | neither text nor marks |
| DimNewsprint on White | derived.dimNewsprint #A3A19C | surface.white #FFFFFF | 2.58 | #A09FA1 (CMYK 31.8/25.1/27.5/10.6) | #F0F0F9 (CMYK 0/0/0/0) | 2.33 | fail | fail | 4.5 | neither text nor marks |
| DimNewsprint on Charcoal | derived.dimNewsprint #A3A19C | surface.charcoal #121212 | 7.26 | #A09FA1 (CMYK 31.8/25.1/27.5/10.6) | #454649 (CMYK 83.5/57.6/27.5/92.2) | 3.58 | fail | pass | 4.5 | FAIL |
| DimNewsprint on Prussian | derived.dimNewsprint #A3A19C | surface.prussian #1F2D5A | 5.14 | #A09FA1 (CMYK 31.8/25.1/27.5/10.6) | #4E526D (CMYK 100/78.8/1.6/46.3) | 2.90 | fail | fail | 4.5 | FAIL |
| PillarRed on Newsprint | palette.pillarRed #E63946 | surface.newsprint #DCD9D2 | 2.96 | #DB5460 (CMYK 0/96.5/79.6/0.4) | #D1CFD0 (CMYK 13.7/11/14.1/0) | 2.49 | fail | fail | 4.5 | neither text nor marks |
| PillarRed on White | palette.pillarRed #E63946 | surface.white #FFFFFF | 4.17 | #DB5460 (CMYK 0/96.5/79.6/0.4) | #F0F0F9 (CMYK 0/0/0/0) | 3.40 | fail | pass | 4.5 | large text and marks only |
| PillarRed on Charcoal | palette.pillarRed #E63946 | surface.charcoal #121212 | 4.49 | #DB5460 (CMYK 0/96.5/79.6/0.4) | #454649 (CMYK 83.5/57.6/27.5/92.2) | 2.45 | fail | fail | 4.5 | neither text nor marks |
| PillarRed on Prussian | palette.pillarRed #E63946 | surface.prussian #1F2D5A | 3.19 | #DB5460 (CMYK 0/96.5/79.6/0.4) | #4E526D (CMYK 100/78.8/1.6/46.3) | 1.98 | fail | fail | 4.5 | neither text nor marks |
| Prussian on Newsprint | palette.prussian #1F2D5A | surface.newsprint #DCD9D2 | 9.42 | #4E526D (CMYK 100/78.8/1.6/46.3) | #D1CFD0 (CMYK 13.7/11/14.1/0) | 4.92 | pass | pass | 4.5 | text at any size |
| Prussian on White | palette.prussian #1F2D5A | surface.white #FFFFFF | 13.28 | #4E526D (CMYK 100/78.8/1.6/46.3) | #F0F0F9 (CMYK 0/0/0/0) | 6.74 | pass | pass | 4.5 | text at any size |
| Prussian on Charcoal | palette.prussian #1F2D5A | surface.charcoal #121212 | 1.41 | #4E526D (CMYK 100/78.8/1.6/46.3) | #454649 (CMYK 83.5/57.6/27.5/92.2) | 1.24 | fail | fail | 4.5 | neither text nor marks |
| Stone on Newsprint | palette.stone #5D636D | surface.newsprint #DCD9D2 | 4.29 | #6A6E7A (CMYK 59.2/43.1/28.6/35.7) | #D1CFD0 (CMYK 13.7/11/14.1/0) | 3.28 | fail | pass | 4.5 | large text and marks only |
| Stone on White | palette.stone #5D636D | surface.white #FFFFFF | 6.05 | #6A6E7A (CMYK 59.2/43.1/28.6/35.7) | #F0F0F9 (CMYK 0/0/0/0) | 4.49 | fail | pass | 4.5 | large text and marks only |
| Stone on Charcoal | palette.stone #5D636D | surface.charcoal #121212 | 3.10 | #6A6E7A (CMYK 59.2/43.1/28.6/35.7) | #454649 (CMYK 83.5/57.6/27.5/92.2) | 1.85 | fail | fail | 4.5 | neither text nor marks |
| Stone on Prussian | palette.stone #5D636D | surface.prussian #1F2D5A | 2.20 | #6A6E7A (CMYK 59.2/43.1/28.6/35.7) | #4E526D (CMYK 100/78.8/1.6/46.3) | 1.50 | fail | fail | 4.5 | neither text nor marks |
| Verdigris on Newsprint | palette.verdigris #4A7C74 | surface.newsprint #DCD9D2 | 3.37 | #5D817F (CMYK 69.8/20.8/42.7/26.3) | #D1CFD0 (CMYK 13.7/11/14.1/0) | 2.76 | fail | fail | 4.5 | neither text nor marks |
| Verdigris on White | palette.verdigris #4A7C74 | surface.white #FFFFFF | 4.74 | #5D817F (CMYK 69.8/20.8/42.7/26.3) | #F0F0F9 (CMYK 0/0/0/0) | 3.77 | fail | pass | 4.5 | large text and marks only |
| Verdigris on Charcoal | palette.verdigris #4A7C74 | surface.charcoal #121212 | 3.95 | #5D817F (CMYK 69.8/20.8/42.7/26.3) | #454649 (CMYK 83.5/57.6/27.5/92.2) | 2.21 | fail | fail | 4.5 | neither text nor marks |
| Verdigris on Prussian | palette.verdigris #4A7C74 | surface.prussian #1F2D5A | 2.80 | #5D817F (CMYK 69.8/20.8/42.7/26.3) | #4E526D (CMYK 100/78.8/1.6/46.3) | 1.79 | fail | fail | 4.5 | neither text nor marks |

Rows: 158. Fails at the level each row needs: 4.


The same run with `--proof relative` (paper shown as white, `/tmp/claude-0/-home-user-Dustin-s-Command-Center/c84eb5c8-0382-5543-85b1-cf4212ae6b19/scratchpad/c15a/accessibility-lead/contrast-run-press-relative.txt`) gives the same three fails: Deep Stone on Newsprint 3.95, Dim Newsprint on Charcoal 3.72, Dim Newsprint on Prussian 2.96.

## Done

- **5.3 item 1, the report reader:** AL15a-1 to AL15a-7 (pictures with words beside them; inline reader with spreads from 48em; keys; the status line; the size choice and the Full size frame; phones; disclosure, targets, focus, reduced motion, forced colors and print). V5's script read and walked: kept and changed under AL15a-3 to AL15a-5 and "Facts".
- **5.3 item 2, the print PDFs:** AL15a-8 and its refinement (two files, what the reading file needs, what Chromium makes and misses), with Chromium's tagged output tested on V5's words and my partial check script `$AL/pdf_tag_check.py` written for chat 15 to run on the real files.
- **5.3 item 3, print legibility:** AL15a-9 (floors in points), AL15a-13 (secondary text in print, from the press simulation), and the poster and tent against ADA 703.5 as a benchmark.
- **5.3 item 4, slides and the .pptx:** AL15a-10.
- **5.3 item 5, the contrast script:** `$AL/contrast_pairs.py`, run on the tokens and through the uncoated press profile; tables pasted under "Contrast table", with usage for the main session's rerun on the design director's final pairs.
- The words the reader and files need are listed for the editor under "Contracts".

## Requests

1. **Main session (a 15a call):** record AL15a-1's reading of Rule 19.4's line "An image that must hold words: the same words in the text beside it, and as alt text": for a whole report page, the words sit beside the picture as structured text and the alt names the page. If Dustin or chat 15 wants Rule 19.4 or chapter 24 to say so, that is a chapter edit for chat 15; this chat edits no chapter file.
2. **Chat 15's engineer:** extend `work/build/guide/code/c-18-report-reader.js` for chapter 24: spreads from 48em (seven views) and single pages under it, the spread status form, the lowest page kept across the break, the words disclosure swapped with each view, the true-size line under 48em, and the Full size view grown to the page's height. The report-page renderer sets `alt_words` off and writes each page's words block (AL15a-1); the guide check reads that block as live guide text.
3. **Main session, tools for the PDFs:** veraPDF (PDF/UA-1's machine checks) is not installed, and PAC runs only on Windows. I installed nothing. Chat 15 needs a decision on (a) installing veraPDF to validate the reading files, and (b) a step after Chromium that adds the XMP `dc:title` and `pdfuaid:part`, gives each link its `/Contents` (pypdf 6.17.0, installed, can write both), and marks the running foot, folio and decoration as artifacts (which needs a content-stream rewrite or an engine that writes artifacts); and (c) a tool that writes PDF/X-4 with the output intent for the press files. Each install waits for the main session.
4. **Research lead:** Microsoft's own pages on a slide title placed off the slide and on the reading order of shapes, to confirm two lines of AL15a-10; and the official ADA 703.5 row, which governs where my reading of the Access Board page differs.
5. **Design director:** your final print values for Deep Stone and Dim Newsprint and every pair your specs use, as a JSON list for the main session's rerun (AL15a-12, AL15a-13); and 703.5.7 and 703.5.8 measured on the poster and tent comps.

## Not fixed

| Code | Source | Where | What is wrong | Suggested fix | Why not made | Status |
|---|---|---|---|---|---|---|
| 15a-AL-1 | V5 reader script | `#report-prev`, `#report-next` | The native `disabled` attribute drops focus to the body at either end (walked 20:50 UTC) | `aria-disabled` with the reason line (Rule 18.21, AL15a-3) | No build in this chat | Ruled; chat 15 builds |
| 15a-AL-2 | V5 reader script | The dialog's keydown handler | ArrowLeft and ArrowRight turn pages from any focus, Close included | Drop the handler (AL15a-3) | No build in this chat | Ruled; chat 15 builds |
| 15a-AL-3 | V5 reader styles and script | `#report-body` at Full size | A height capped at 78 percent of the window makes an unnamed vertical scroller with no Tab stop | Rule 18.11's frame at the page's full height (AL15a-5) | No build in this chat | Ruled; chat 15 builds |
| 15a-AL-4 | V5 reader | `#report-counter` | "3 / 12" in a live region names no page | The status line of AL15a-4 | No build in this chat | Ruled; chat 15 builds |
| 15a-AL-5 | Chromium 158 tagged PDF | Every reading PDF | No XMP or PDF/UA identifier, no artifacts, links without `/Contents`, and `aria-hidden` content left neither tagged nor marked | A step after Chromium and a validator (Requests, item 3) | Needs a tool decision and an install | Open, for the main session |
| 15a-AL-6 | Press simulation, `GRACoL2013UNC_CRPC3.icc` | Secondary text on printed Newsprint, Charcoal and Prussian | Prints at 3.83, 3.58 and 2.90 to 1 | Primary ink in print (AL15a-13), or print values that measure 4.5 to 1 | The design director's print values are not set yet | Ruled; rerun on the final values |
| 15a-AL-7 | ADA 703.5.4, 703.5.7, 703.5.8 | Poster and tent lines | Letter proportion, stroke and spacing not measured | Measure on the comps | fontTools is not installed and no comp exists yet | Open, for the design director |

## Tested

- `contrast_pairs.py` on the tokens (20:51:29 UTC, 126 rows, 1 fail, the approved keyline case), through `GRACoL2013UNC_CRPC3.icc` with the paper's white kept and with it shown as white (20:51:29 UTC, 3 printed fails each), on six CMYK test pairs (20:48 UTC, 0 fails) and on seven chart-mark pairs for the data lead (20:56 UTC).
- V5's reader walked by keyboard in Chromium 158 at 1440 by 900 (20:50:56 UTC): open, Next to the end, Tab, Full size, ArrowLeft, Escape, the first page button's name and contents.
- Chromium 158's tagged PDF (Playwright 1.63.0, `tagged` and `outline` on) of a two-page test set from V5's words, read by `pdf_tag_check.py` (pypdf 6.17.0), `pdfinfo`, `pdffonts` and `pdftotext` (20:49 to 20:51 UTC), and a second print with Chromium's footer template.
- Words on each of V5's twelve pages, counted from the structured extract (23 to 133).
- Inter's cap height read from two static Inter files' OS/2 tables (0.7275 em).
- Pages read: WCAG technique G74's title on w3.org; WCAG 2.2's relative luminance note on w3.org/TR/WCAG22; section 703.5 on access-board.gov/ada.

## Not tested

- **PDF/UA-1 validation:** veraPDF is not installed and PAC runs on Windows only; nothing was installed. `pdf_tag_check.py` covers the items it lists and no more; it is no validator and makes no conformance claim.
- **PDF/X-4 conformance:** no preflight tool is here (veraPDF does not cover PDF/X either).
- **Any real report, explainer, letterhead, poster, tent or slide PDF:** none exists; chat 15 makes them. My PDF test set its words in the browser's fallback sans (Liberation Sans), so Chromium's embedding of Inter, Inter Tight and Lora was not tested.
- **Screen readers** (NVDA, JAWS, VoiceOver, TalkBack) on the reader or on any PDF, and opening a PDF in Acrobat or Preview: none is here.
- **The V6 reader:** not built in this chat, so its keyboard walk at 1440, 1024, 390 and 360 px, focus not obscured (2.4.11), target sizes, 320 px reflow, 200 percent zoom, reduced motion and forced colors all wait for chat 15's build.
- **The .pptx:** no PowerPoint, Keynote or Google Slides is here; titles, reading order, alt text and the decorative flag in a real file are untested.
- **Print:** the press simulation is a profile's prediction; no printer's proof was measured.
- **ADA 703.5.4, 703.5.7 and 703.5.8:** not measured (fontTools not installed, no comps). Inter Tight's cap height was not read (its WOFF2 needs brotli, not installed); the size table uses Inter's.
- **The design director's final pairs:** not yet run; the main session reruns the script on them.
