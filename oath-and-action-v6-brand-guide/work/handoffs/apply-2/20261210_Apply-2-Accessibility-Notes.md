# Apply 2: accessibility notes

Oath & Action Brand Guide, Edition 06. December 10, 2026. Written by AL, the accessibility lead, for EW, EA, ES, EM, ED and DD. Started 15:48 UTC by the clock.

How to read a ruling: each one gives the element, its role and name, the heading level, where focus goes, what a screen reader hears, the target size, and the WCAG 2.2 criterion that decides it. "As the finding gives it" means the finding's own markup is sound and you build it as written. Apply 1's rulings stand (`work/handoffs/apply-1/20261210_Apply-1-Accessibility-Notes.md`).

## Status

- Notes file started, rulings in progress, 15:48 UTC.
- R1 to R12, the website, written and ready to build on (EW, with DD and ED), 16:01 UTC.
- R13 to R27 written: the atlas (R13 to R18, EA), the reader (R19 to R23, EA), social and video (R24 ES and ED, R25 and R26 EM, R27 EA). All twenty-seven rulings are in, 16:03 UTC.
- R25's caption figures wait on RL's F5, and R7's calendar file on F9. Three rulings ask the main session to confirm (see "Requests"), 16:03 UTC.
- Measured and written in: the Tab stops to the footer's switch on nine pages (R1, item 6, a fourth thing for the main session to confirm), and five pieces of ruled markup on a scratch page (R1, R3, R14, R15, R18, R23). EA: R18's condition is now a measured fault, please read it, 16:06 UTC.
- Rulings done for this turn. I wait for the main session to resume me for the check of the built work, 16:06 UTC.
- Second turn, the check of the built work, started 18:15 UTC. "The check" lands under its own heading before "Requests", with six more rulings (R28 to R33), 18:39 UTC.
- **Second turn done: "The check" is written. One Must, a question for Dustin on the video's docket number (R31); eight Shoulds (EA five, EW one, EM two, with ED); the About page checked last, on its final export. R28 to R33 answer the six points the owners left to me, 19:13 UTC.**

## Rulings

The text I quote: W3C, Web Content Accessibility Guidelines (WCAG) 2.2, at https://www.w3.org/TR/WCAG22/, fetched today, December 10, 2026. Each quote is the criterion's own sentence. Where no criterion decides, the ruling says which house rule does. Rulings run in the order section 2.3 lists them: the website (R1 to R12), the atlas (R13 to R18), the reader (R19 to R23), social and video (R24 to R27). Markup in a ruling shows the parts that matter; class names are the engineer's to choose unless the ruling names one that exists today.

### The website. For EW, with DD's specs and ED's words.

### R1. The theme switch as a footer group, and what a keyboard reader crosses to reach it (B02, FE6-08, DR-480)

As the finding gives it, with these decisions.

1. **Element.** Chapter 18's `fieldset.oa-theme`, read by `theme_switch()` as today, with its three radios unchanged and `name="oa-theme-site-foot"`. The bar's copy leaves the markup of every page; it is removed, never hidden, so no page holds a third radio group. The menu's copy stays as it is.
2. **Place in the markup.** Inside `footer.ws-foot`, after the closing `</nav>` of the footer's lists and before the Charcoal strip. It stands outside the `nav`, since a navigation landmark holds links to pages and this is a setting. DD draws it as the fifth group in the lists' row; the grid may span both, but the `nav` keeps its own box (no `display: contents` on the `nav`).
3. **Its head.** The fieldset's own legend is the group's visible head, drawn as the other four heads are. For this copy alone, `site-parts.mjs` wraps the legend's word in a heading: `<legend class="oa-theme-legend"><h2>Theme</h2></legend>`. HTML allows a heading inside a legend, and Chromium's accessibility tree gives both: a group named "Theme" and a heading "Theme" at level 2 (measured on a scratch page). A reader who moves by headings then finds five groups in the footer, and the radio group still takes its name, "Theme", from its legend. No `aria-label` and no second head. This is the one thing I add to the finding.
4. **Which copy shows.** From 64em the footer's copy shows. Under 64em it takes `display: none` and the menu's copy serves, as Rule 20.2 has it. Hide with `display: none`, never by clipping, so one radio group is in the accessibility tree at a time. Chapter 18's script keeps both copies on one choice, as it does today.
5. **Keyboard.** One Tab stop, the checked radio. Left, Right, Up and Down move and choose, and the theme changes at once with focus staying on the radio. That is the native group and needs no script of ours. Each face stays 44 px tall.
6. **What a keyboard reader crosses.** From the top of a page: the skip link, the home link, the seven parts, every link and control of the page's content, the footer's links (13 once B03's list lands), then the switch. I counted the Tab stops on today's nine exports at 1,440 px and added by hand the stops this chat brings (four pillar links, two tracker disclosures, thirteen footer links in place of eight, and the Act page's two downloads and one copy button). The switch is then stop 25 on the article, 31 on the Act page and on How to read, 41 on the home page, 45 on the atlas home, 53 on reform R-23, 60 on loop R18, 83 on register D04 and 92 on the loop index. The creative director's review had 36 for the home page. I rule that the footer takes no second skip link and the page no shortcut. Three reasons. The switch opens on "Match my device", so a reader who set their device never needs it. The choice is remembered, so the cost falls once. And a reader who enlarges the page until the window is under 64em wide, which a 1,440 px window reaches at 150 percent, gets the menu's copy a few Tab stops from the top. A second skip link would cost every keyboard reader one more stop on every page for a control most never use. WCAG 2.4.1 asks only that "A mechanism is available to bypass blocks of content that are repeated on multiple web pages", and "Skip to the content" and the landmarks meet it. I count the presses again on the built pages in my check. The loop index's 92 is the figure the main session should see before it confirms this item (see "Requests").
7. **What a screen reader hears.** By headings: "Theme, heading level 2." On Tab: "Theme, group. Match my device, radio button, checked, 3 of 3." By landmarks: the switch is inside the page's content information landmark, after the navigation named "Footer" (R2).
8. **Forced colors and print.** Chapter 18's own rules for the switch hold. Print hides it (R8).
9. **The checks.** `closing_checks.cjs` finds the switch at `.oa-site-switch-foot` from 64em and at `.oa-site-switch-menu` under it.

The criterion that decides the order: WCAG 2.4.3, "If a web page can be navigated sequentially and the navigation sequences affect meaning or operation, focusable components receive focus in an order that preserves meaning and operability." The switch comes last in the footer's row and last in its Tab order.

### R2. The footer's navigation is named "Footer", and the Site map link joins it (AL1-1, with B03)

1. `<nav aria-label="Footer">` where `<nav aria-label="Site map">` stands today, on every page that draws the footer. A screen reader says "Footer, navigation". The word "navigation" stays out of the label, since the role says it.
2. The new link is `<a href="/site-map">Site map</a>`, the last item of the Help group, after "Contact us". Its name is its words. With the navigation renamed, "Site map" names one thing on the page.
3. Each group keeps its form: an `h2` with an id and a `ul` that takes `aria-labelledby` from it. B03's longer Oath & Action list changes the items and nothing else.
4. The three navigations then read "Parts of the site", "Parts of the site, in the menu" and "Footer". ED's row in Rule 20.3 gives the name as "Footer".

WCAG 2.4.5: "More than one way is available to locate a web page within a set of web pages except where the web page is the result of, or a step in, a process." The parts' navigation is one way and the Site map link is the second, which is what B14's row for 2.4.5 already says.

### R3. Each pillar's word is a link, and the whole cell is its target (FE6-10, with B01's pillar lines)

As the finding gives it. What it leaves open:

```html
<div class="ws-cell oa-surface-charcoal ws-panel">
  <h2 id="site-p0"><a class="ws-cell-a" href="/explain" aria-describedby="site-p0-l"><svg … aria-hidden="true" focusable="false">…</svg><span>Explain</span></a></h2>
  <p class="ws-cell-l" id="site-p0-l">How a rule or a decision works</p>
  <svg class="ar" … aria-hidden="true" focusable="false">…</svg>
</div>
```

1. **The link sits inside the heading**, never the heading inside the link. The heading stays an `h2`, and the section keeps `aria-labelledby="site-p0"`, so its name is still "Explain".
2. **Name.** The link's name is the pillar's word alone: "Explain". The icon and the arrow stay `aria-hidden`. No `aria-label` and no `title`.
3. **The pillar line** (B01) is a `p` after the heading, outside the link, and the link points to it with `aria-describedby`. On Tab a screen reader says "Explain, link. How a rule or a decision works." Chromium's tree gives the link the name "Explain" and that description (measured on a scratch page). Read in order it says "Heading level 2, link, Explain", then the line.
4. **The whole cell as the target.** `.ws-cell{position:relative}` and `.ws-cell-a::after{content:"";position:absolute;inset:0}`. The cell is 88 px tall on a phone, far over the 44 px the house asks. No other control may sit in the cell.
5. **Focus.** Draw the ring on the cell's edge, inside it: `.ws-cell-a:focus-visible{outline:none}` and `.ws-cell-a:focus-visible::after{outline:2px solid <the focus color on Charcoal>;outline-offset:-4px}`. DD's spec gives the color by Rule 17.9. Hover changes the underline or the weight as Rule 17.9 has it, never the color alone.
6. **The arrow** under 48em sits after the word as the finding gives it. It is decoration: the order of the four cells in the markup carries "then".
7. **Forced colors.** The link takes LinkText and the icon follows R9.
8. **Same words, same place.** The masthead's "Explain" and the cell's "Explain" both go to `/explain`.

WCAG 2.4.4 decides the name: "The purpose of each link can be determined from the link text alone or from the link text together with its programmatically determined link context". WCAG 2.5.8 decides the size and is met many times over: "The size of the target for pointer inputs is at least 24 by 24 CSS pixels".

### R4. "The six steps in words" as Rule 18.8's disclosure (FE3-07)

As the finding gives it, on Rule 18.8's native `details` and `summary`, with these decisions.

1. **One list.** The `ol` that is hidden from sight today (`<ol class="vh">` inside `div.ws-trk`) moves into the disclosure and loses `vh`. The page holds each tracker's steps once. Two lists would read twice to a screen reader that opens the disclosure.
2. **Place.** After the status sentence (`p.st`), before the "As of" line:

```html
<details class="oa-disclosure ws-trk-w"><summary class="oa-disclosure-summary"><span class="oa-disclosure-label">The six steps in words</span><svg class="oa-disclosure-chevron" … aria-hidden="true" focusable="false">…</svg></summary>
<div class="oa-disclosure-body"><ol><li>Step 1, Filed: done.</li> … <li>Step 6, President: not yet.</li></ol></div></details>
```

3. **The items keep Rule 18.20's form**, "Step N, the step's name: the state.", in chapter 11's state words. The drawn mark stays `aria-hidden`.
4. **Closed on load, at every width.** The status sentence already names the step the record stands on, so a listener loses nothing they need before they open it. Every reader now gets the same words by the same press.
5. **Keyboard.** One Tab stop, the `summary`, 44 px tall, with the chevron that turns. Enter or Space opens and closes, and focus stays.
6. **What a screen reader hears.** "The six steps in words", then the control's role and "collapsed". After the press, "expanded", and the next thing read is "list with 6 items, Step 1, Filed: done."
7. **One name on two cards.** The home page will hold the label twice. Each sits under its own card's `h3`, so I accept the repeat, as R12 of Apply 1 did.
8. **Print** opens it (R8).
9. **"Step 2, the hearing, never happened."** is a plain sentence in the status line and needs no markup.

WCAG 1.3.1 decides the list: "Information, structure, and relationships conveyed through presentation can be programmatically determined or are available in text."

### R5. The promise and the step line on the home page (B01)

**Neither is a heading.** The home page's `h1` stays on the wordmark's link, and its `h2`s stay the four pillars. A sentence in the outline would put fifteen words where a listener expects a name.

1. **The promise.** `<p class="ws-promise">We explain how a decision is made and give you a practical way to take part.</p>`, live text, the first child of `main`, before the pillar row. Inside `main`, so "Skip to the content" lands just before it and a listener hears it first. No role, no `aria-label`, and no mark beside it.
2. **The step line.** A `p`, the second child of `main`, shown wherever the pillar row runs to more than one line and `display: none` elsewhere, so sight and screen reader agree at each width:

```html
<p class="ws-now"><svg … aria-hidden="true" focusable="false">…</svg><b>You can take part now.</b> Comments on the FDA’s proposed rule on NAC close January 19, 2027. <a class="go" href="/act/fda-nac-rule#comment">How to send a comment</a></p>
```

3. **The mark** is the 16 px take-part mark in ink, `aria-hidden="true"`. The words "You can take part now", chapter 11's own state words, carry its meaning, so the mark needs no name. Bold them with `b`, as the Act page does.
4. **The link.** Its name is its words. It goes to the address the Act card's link already uses, `/act/fda-nac-rule#comment`, since two links with one name on one page must go to one place (WCAG 3.2.4, "Components that have the same functionality within a set of web pages are identified consistently."). Its box is 44 px tall: `display:inline-flex;align-items:center;min-height:44px`.
5. **Tab order** at a phone width: skip link, home, Menu, then this link, then the first pillar's link.
6. **What a screen reader hears** after the skip link: the promise; then "You can take part now. Comments on the FDA’s proposed rule on NAC close January 19, 2027. How to send a comment, link."
7. **Contrast.** Both lines are body ink on Newsprint. The hairline under the step line is decoration.

### R6. The About page: its headings and its slots (B03, DR-479)

1. **Headings.** One `h1`, the page's title, "About Oath & Action", as the article and the Act page carry theirs. Each part under it is a `section` with `aria-labelledby` and an `h2`: the two the page quotes from the guide, then the four slots in DR-479's order (who makes it, who pays for it, who decides, how to send a correction), then the close. Nothing under an `h2` takes an `h3` unless ED's words need one. The mission and the voice line are paragraphs under the `h1`, with no heading of their own.
2. **A slot reads as a slot.** A slot is a `section` like the others, and its box opens with a label in live text:

```html
<section aria-labelledby="about-pays"><h2 id="about-pays">Who pays for it</h2>
<div class="ws-slot"><p class="ws-slot-k">[ED's label]</p><p>[ED's sentence on what will stand here]</p></div></section>
```

   - The label is real text, the first thing in the box, in the reading order before the slot's sentence. Never CSS `content`, never `title`, never `aria-label` on the `div` (a `div` with no role does not carry one), and never `aria-hidden`.
   - A screen reader says: "Who pays for it, heading level 2." Then the label, then the sentence. The label's words are ED's; they must say in plain words that the publisher's own facts go here and have not been written.
   - The slot's dashed edge is a second sign for the eye. The label carries the meaning, so the edge is never the only sign (WCAG 1.4.1, "Color is not used as the only visual means of conveying information, indicating an action, prompting a response, or distinguishing a visual element."). Draw the edge at 3 to 1 or more against the page.
   - No form field, no `role`, no `aria-placeholder`. A slot takes no Tab stop unless it holds a link.
3. **A slot's link.** Where a slot holds a link, its name says where it goes, and an address that is not real carries the visible word "Illustrative" beside it, as the footer's address does.
4. **The lockmark at 96 px** stands beside the sentence about the lever, which describes it, so here it takes a name: `role="img"` and an `aria-label` of ED's, 125 characters at most, that names the lever's place. In the footer the same mark stays `aria-hidden`.
5. **The seven lines on how to read us**, if ED keeps them, are a `ul` under their own `h2`, each item's link named by its own words.
6. **The masthead.** The About part takes `aria-current="page"` in the bar and in the menu.
7. **The title element** reads "About Oath & Action" and then the site's name in the form the other pages use.

WCAG 2.4.6 decides the headings: "Headings and labels describe topic or purpose." WCAG 1.3.1 decides the slot's label.

### R7. "In short", the phone's link, the calendar download and the address block (B09)

1. **"In short".** A `p` straight after the `h1`, with its label run in: `<p class="ws-short"><b>In short:</b> …</p>`. It is not a heading. If DD's spec sets "In short" on a line of its own above the block, it becomes `<h2 class="…">In short</h2>` with the paragraph after it, since a label on its own line that names a block is a heading. One or the other, by the drawing.
2. **In the intro's place on a phone.** Under 64em the intro takes `display: none` and "In short" shows; from 64em DD's spec says which shows. Hide by `display`, so a screen reader hears what the eye sees. The condition that makes this sound: every fact in the intro also stands in "In short" or in the page below it. A reader who enlarges a wide window gets the phone's form, and WCAG 1.4.10 asks that "Content can be presented without loss of information or functionality". ED and RL confirm the facts match; I read both in my check.
3. **The phone's link.** Under the "As of" line, shown under 64em: `<a class="go" href="#site-comment">How to send a comment</a>`, in the text's ink and underlined, 44 px tall. Its words are the heading's words. The heading takes `tabindex="-1"` (`<h2 … id="site-comment" tabindex="-1">`), so focus moves with the view in every browser and the next Tab goes on from the steps. The masthead's scroll padding already keeps the heading clear of the sticky bar (WCAG 2.4.11, "When a user interface component receives keyboard focus, the component is not entirely hidden due to author-created content."). A screen reader says "How to send a comment, link", and after the press "How to send a comment, heading level 2."
4. **The calendar download, by Rule 18.14.** Under each ask's address:

```html
<p class="oa-download-row"><a class="oa-download" href="[the .ics file]" download="[its file name]"><svg class="oa-download-icon" … aria-hidden="true" focusable="false">…</svg><span class="oa-download-label">Download the comment deadline, calendar file (ICS), 1&nbsp;KB</span></a></p>
```

   - The name is the visible words, with the type and the size in it, as Rule 18.14 has it. No `aria-label`.
   - The page holds the link twice, once under each ask, with one name and one file. That is sound.
   - 44 px tall. In ink, underlined; it never takes the red, so the ask stays the one red thing on its screen.
   - The size in the name is the built file's size, rounded as Rule 18.14 rounds.
   - The file itself: the event's title in plain words, the deadline as RL's F9 gives it with its time zone, and the comment address in the notes as a full address.
5. **The address block.** The mailing address leaves the paragraph and stands on its own lines:

```html
<div class="oa-copy" data-oa-copy><p class="ws-post" translate="no">Dockets Management Staff (HFA-305)<br>Food and Drug Administration<br>5630 Fishers Lane, Rm. 1061<br>Rockville, MD 20852</p>
<button type="button" class="oa-copy-button">…<span class="oa-copy-label">Copy the address</span></button>
<p class="oa-copy-status" role="status">…</p></div>
```

   - A `p` with `br` between the lines, never the `address` element, which HTML keeps for the contact details of the page's own author.
   - The button's name is its words, "Copy the address". It copies the four lines with line breaks. Chapter 18's copy set gives the status line, which is in the page before the press and says the result (WCAG 4.1.3, "status messages can be programmatically determined through role or properties such that they can be presented to the user by assistive technologies without receiving focus"). Focus stays on the button.
   - One address block and one button on the page, in "How to send a comment".

### R8. Print styles for the site's pages (FE6-12)

As the finding gives it. What it leaves open:

1. **Hidden in print:** the skip link, the parts' navigation, Menu and its dialog, the footer's lists with the switch, every copy button and its status line, the calendar download, and the phone's link to the steps.
2. **Kept:** the wordmark, the headline, "In short" or the intro as the width shows, the status panel's steps in words, both asks with their addresses, the mailing address on its own lines, the source lines, and the footer's strip.
3. **Every disclosure prints open:** the trackers' "The six steps in words" and each chart's table and notes. Use the means contract C2 used for the guide's folds in Apply 1, so a closed `details` never hides words on paper.
4. **Addresses after links:** `a[href^="http"]::after{content:" (" attr(href) ")"}` on outside links alone, and never on the asks, whose addresses already print under them. Let a long address break: `overflow-wrap: anywhere`.
5. **Marks that carry meaning** (the tracker's discs, the take-part mark) take `print-color-adjust: exact`, or they leave the paper when a browser drops fills. Their words print beside them either way.
6. **Ink on white.** The Charcoal panels print as ink on white with a hairline edge unless DD's spec keeps the fill; either passes.

No WCAG criterion covers paper. Rule 20.8's own promise decides: the address prints in full "so a reader can copy it or read it on paper".

### R9. The light contrast theme and forced colors (FE10-05)

As the finding gives it, in its first form, the added rule: `@media (forced-colors: active){.ws-cell h2 svg,.ws-cell .ar,.ws-foot .sig svg{color:CanvasText}}`. I choose the added rule over removing the three `color` declarations because it changes nothing outside forced colors, so every export proves "same".

1. **The general rule, for EW and EA.** Any `svg` that sets its own `color`, or a fixed `fill` or `stroke`, and tells the reader something takes a system color inside `@media (forced-colors: active)`: `CanvasText` on the page's ground, `ButtonText` inside a button, `LinkText` inside a link if the drawing should match the link's word. The pillar icon now sits inside a link (R3); `CanvasText` is still right for it, since it is decoration beside the link's word.
2. **The atlas's part.** EA reads `atlas-page.mjs` for the same pattern: the locator's `rect`s (R15), the flows' strokes, the part boxes' edges and the key's swatches (`.wa-ks`). A swatch drawn as a `background` loses its fill in forced colors; give it `forced-color-adjust: none` with a system color, or a border, as R3 of Apply 1 set for the guide's shapes.
3. **The check.** `closing_checks.cjs` gains forced colors with the light scheme and with the dark scheme on every web and atlas page, captured by viewport, never as a full-page picture, since the full-page capture drew Newsprint where the browser gives white. It fails any drawing that tells something and measures under 3 to 1 against the system's ground.

WCAG 1.4.11 decides the 3 to 1: "Graphical Objects: Parts of graphics required to understand the content, except when a particular presentation of graphics is essential to the information being conveyed" have "a contrast ratio of at least 3:1 against adjacent color(s)". The icons repeat their words, so the finding files this under Rule 19.7's forced-colors check, and I agree.

### R10. The hatch reference in the home chart (FE10-06)

As the finding gives it: `figure()` adds the frame's suffix inside `url(#…)` as it does for ids. Two additions.

1. The same suffix must reach every place an id is used: `id`, `href="#…"`, `xlink:href`, `aria-labelledby`, `aria-describedby`, `aria-controls`, `for`, and `url(#…)` in an attribute or in a `style`.
2. The closing check fails on any `url(#id)`, `href="#id"` or ARIA reference that finds no element, in every export and in the guide. A broken ARIA reference is silent in a browser and drops a name or a description.

WCAG 1.4.1 is the criterion at risk in the bars, where "Plausible" and "Contested" differ by the hatch alone: "Color is not used as the only visual means of conveying information, indicating an action, prompting a response, or distinguishing a visual element."

### R11. The tracker's digits: the two findings disagree, and FE10-07 stands (FE6-18, FE10-07)

FE6-18 holds the digits at 13 px in discs that stay 24 px. FE10-07 lets the discs and the digits grow together. **Build FE10-07's form.**

1. `.ws .mk{width:min(100%,20.25rem);height:auto}` and the digits in the drawing's own units, `font-size:13px` in place of `0.8125rem`, so a digit is always the same share of its disc.
2. Why this one. A reader who raises the browser's text size gets a larger mark where the column has room and a mark that fits its column where it has none, and at no size does a digit cross its ring. FE6-18's form also ends the overlap, but it leaves the mark small beside words twice its size.
3. The mark stays `aria-hidden`; the steps in words (R4) and the status sentence carry its meaning at every size.
4. If `min(100%, 20.25rem)` draws the mark under 324 px wide in any column at the default size, that export moves. EW lists it under "Moved exports" with this ruling.
5. The Act page's status panel keeps the choice register row AL11-4 records. This ruling is for `svg.mk` on the home page's cards.
6. The closing checks gain the browser's default text size at 24 and 32 px, as FE10-07 asks, and fail when a digit's box leaves its disc.

WCAG 1.4.4 is met either way through page zoom: "Except for captions and images of text, text can be resized without assistive technology up to 200 percent without loss of content or functionality." Rule 19.6's own row, nothing cut off or overlapping at 200 percent, is the one today's page misses and this form meets.

### R12. Names a browser must not translate (FE10-20)

As the finding gives it. Where each attribute goes:

1. `translate="no"` on `a.oa-masthead-home`, in the bar. Its name, "Oath & Action, home", then stays whole; "home" stays in English with it, which I accept for a name of four words.
2. On the footer's group head, `<h2 id="site-fg2" translate="no">Oath &amp; Action</h2>`, and on the footer strip's address, `<span translate="no">oathandaction.org</span>`.
3. On the atlas's name where it prints as a title: "Who Do They Answer To?" in the masthead's part, the footer's link and the atlas bar's `span.n`. ED says whether the atlas's name is a name to keep in English; if ED says it translates, leave these three off.
4. On each chip's code alone: `<span class="oa-chip-id" translate="no">R18</span>`, in chapter 18's code set and so in every chip the atlas draws. The kind word, "Loop", translates.
5. On docket and bill numbers that already sit in `span.ws-nw` (FDA-2025-N-2699, H.R. 7008), if EW can add it in the one helper that writes that span. If it costs more than that, leave it and write a register row.
6. The `title` element cannot be marked in part, since it holds no elements. Leave it.
7. The attribute changes nothing a screen reader says. It is not a `lang` and must not be written as one.

No WCAG criterion asks for this. It keeps a name a name for a reader who translates the page.

### The atlas. For EA, with DD's specs and ED's words.

### R13. The questions come before the drawing in the markup (B10, FE6-09, FE12-03)

As the decision gives it: one order in the markup, at every width, with no CSS `order` and no moving of nodes by script.

1. **The order inside `main`:** the title band (the `h1` and the intro); the section "Start from a question" (`h2`, its lede, the five groups of questions, each group's answers, the status line); then the drawing's section; then the rest as today. Tab and a screen reader then meet the questions where the eye does.
2. **The drawing's section takes its own `h2`.** Today the drawing sits under the `h1`. After the move it would fall under "Start from a question" in the outline, which is false. Give it `<section aria-labelledby="site-s1"><h2 id="site-s1">[ED's words]</h2>…`, in sight if DD's spec has room and with the `vh` class if it has none. The `div.wa-sysw` keeps `role="group"` and its `aria-label`, and gains `id="site-drawing"` and `tabindex="-1"` as the landing place of R14's link.
3. **"Show every variable" moves with the drawing.** The switch changes the drawing and nothing else, so it stands straight before the drawing in the markup, inside the drawing's section. Left in the title band it would sit sixteen questions away from the thing it changes. It keeps `aria-pressed` and its words.
4. **The counts move with the drawing** if DD's spec sets them at its head, as the builder's nearest fit did. They keep their `data-count` spans.
5. **The link in the title band** (FE6-09, FE12-03's "Start from a question") is not needed once the questions follow the intro on the first screen, and I rule it out: a link that jumps one paragraph is a Tab stop with no use. If DD's spec keeps the questions off a phone's first screen, the link returns, 44 px tall, with the heading's own words, to the `h2` with `tabindex="-1"`.
6. **The intro's link** "a question you bring" (FE3-03) goes for the same reason. If the intro still names the drawing, those words may link to `#site-drawing`, which saves a keyboard reader the sixteen questions; that is DD's and ED's call, and I would take it.

WCAG 1.3.2 decides: "When the sequence in which content is presented affects its meaning, a correct reading sequence can be programmatically determined." WCAG 2.4.3 decides the Tab order in the same words as R1.

### R14. What a pressed question does: focus, the view, the words a screen reader hears, and the link to the drawing (B10, FE6-03, FE3-11)

1. **The control stays as built:** `button.oa-toggle.wa-q` with `aria-pressed`, one pressed at a time, and `aria-controls` on its answer. Enter or Space presses and releases it.
2. **Focus stays on the question.** The script moves neither the focus nor the view on a press. WCAG 3.2.2 is the frame: "Changing the setting of any user interface component does not automatically cause a change of context unless the user has been advised of the behavior before using the component."
3. **The answer opens under the pressed question's own group.** In the markup, each group's answers follow that group: `div.wa-hub`, then that group's `div.wa-answer` blocks, all `hidden` but the pressed one. The builder measured today's place, after all sixteen questions, at 1,415 px under the pressed question on a phone, which is the fault the finding names. With the answers after their group, a phone shows the answer under the group at once, and Tab from the pressed question crosses only the rest of its group before the answer's first link. From the desktop breakpoint, where the five groups stand in one row, make each answer a child of the same grid with `grid-column: 1 / -1` and set `grid-auto-flow: row dense` on `.wa-hubs`, so the groups keep one row and the answer opens across the full row under them. I drew this on a scratch page in Chromium: five groups in five columns held one row with an answer open after the first, the third and the fifth group, and in one column the answer stood straight under its own group. No script moves a node.
4. **The answer's head**, inside each `div.wa-answer`, before its `h3`, as the builder's sketch wrote it:

```html
<div class="wa-reach"><svg class="wa-reach-loc" viewBox="0 0 88 41" width="88" height="41" aria-hidden="true" focusable="false">…</svg>
<p class="wa-small">This question reaches Wealth, Your household and Technology. <a href="#site-drawing">See these parts on the drawing</a></p></div>
<h3 class="wa-ah">The short answer: Why did my rent go up?</h3>
```

   - The locator here is a drawing and no link. It is `aria-hidden`, since the sentence beside it names the same parts.
   - The sentence in the head is plain text. The live region is a separate element (item 5).
5. **The live region stays where it is and stays in the page.** One `p.wa-status` with `role="status"`, after the groups, never `hidden` and never moved, as today. Once the answer's head shows the sentence, give `p.wa-status` the `vh` class, so the sentence shows once and is still spoken on the press. A status line that sits inside a block the same press reveals is often not spoken, which is why the two are separate.
6. **What a screen reader hears on a press:** "Why did my rent go up?, toggle button, pressed." Then, from the status line: "This question reaches Wealth, Your household and Technology." ED may add five words to the status line alone that say where the answer is, for example "The short answer follows this group." On release: "not pressed", and the status line empties.
7. **Moving on from the question:** by Tab, the rest of the group's questions, then "See these parts on the drawing", then the claim's chip and its disclosure. By headings, the next heading is "The short answer: Why did my rent go up?", level 3.
8. **"See these parts on the drawing".** A link, named by its words, `href="#site-drawing"`. Focus moves to the drawing's group (R13, item 2), and a screen reader says the group's name, "The parts of the system and the connections between them, group". The next Tab is the first control in the drawing. The masthead's scroll padding keeps the drawing's top clear of the sticky bar. The link's box is 44 px tall. Under reduced motion and with it off, the jump is instant; the site sets no smooth scroll.
9. **On the drawing, a reached part** takes the selected band, and keeps its line "The question you pressed reaches here" in sight and in the list a screen reader reads. The band's 4 px bar measures 3 to 1 or more against the box. The words carry the meaning, so the band is never the only sign (WCAG 1.4.1, quoted in R6).
10. **"Who can change this:"** (FE3-11) is a `p` with its label in `b`, after the answer's paragraph, as the sketch wrote it. Where a guide exists, "What you can do:" follows with a link named by the guide's title.
11. **If the dense grid cannot hold at the desktop width,** the fallback is today's place for the answers, after all five groups, at every width, since one markup serves every width. It passes WCAG and misses the finding's aim on a phone, so it takes a register row that says the phone's answer opens far under its question. Tell me under "Requests" before taking it.

### R15. The locator at every width, with its sentence in sight (DR-478, FE10-18, FE6-17)

As the finding gives it: the sentence prints beside the drawing, inside the link, and "Atlas home." stays the name's first words.

```html
<a class="wa-loc" href="/atlas"><svg viewBox="0 0 88 41" width="88" height="41" aria-hidden="true" focusable="false">…</svg><span class="wa-loc-w"><span class="vh">Atlas home. </span>This page sits in Wealth and Your household.</span></a>
```

1. **Name.** "Atlas home. This page sits in Wealth and Your household." It comes from the link's own text, and Chromium's tree gives exactly that name for the markup above (measured on a scratch page). No `aria-label`.
2. **Label in name.** The words in sight are part of the name, which is what WCAG 2.5.3 asks: "For user interface components with labels that include text or images of text, the name contains the text that is presented visually." A reader who uses voice control can say the words they see.
3. **It looks like a link.** The sentence is underlined as the breadcrumb's links are, in the text's ink.
4. **Size.** The link's box is 44 px tall or more at every width. Under 48em the sentence may wrap under the drawing or beside it, as DD's spec sets; it is never cut and never hidden. At 200 percent text the sentence grows and the drawing stays 88 px, which is sound now that the words say what the drawing shows.
5. **Every width.** Remove the dead rule that hides `.wa-loc` under 48em, so the code says what the pages do (EA's finding on today's pages goes in EA's notes).
6. **Place.** It stays inside `nav[aria-label="Breadcrumb"]`, after the list.
7. **The filled boxes** measure 3 to 1 or more against the page, and in forced colors they take `CanvasText` (R9).
8. **What a screen reader hears:** "Atlas home. This page sits in Wealth and Your household, link."

### R16. Escape closes the Views list (FE6-21)

As the finding gives it. The details:

1. **Escape**, pressed while focus is on the Views button or inside the list and the list is open: the list takes `hidden`, the button takes `aria-expanded="false"`, and focus goes to the button. When the list is closed, Escape does nothing and is not stopped.
2. **Focus leaving.** On `focusout` from the bar, when the element that takes focus (`relatedTarget`) is on the page and outside the button and the list, close the list and leave focus where the reader put it. When `relatedTarget` is null, as when the window loses focus, leave the list open.
3. **A press outside** the bar (`pointerdown`) closes it too, with no move of focus.
4. **Only where the button shows.** From 48em the list is always open and the handler does nothing.
5. **The site's Menu** is a `dialog` and handles its own Escape; the two never open together, since the dialog makes the page behind it inert.
6. **What a screen reader hears** after Escape: "Views, button, collapsed."

WCAG 2.1.1 is the frame: "All functionality of the content is operable through a keyboard interface". The site's Menu already closes on Escape, and WCAG 3.2.4 asks that the same function be given the same way.

### R17. The atlas's tables are named (FE10-16)

As the finding gives it: each `table` takes `aria-labelledby` with the id of its section's `h2`, as in `<table class="oa-table-grid wa-lix" role="table" aria-labelledby="site-g0">`. A screen reader then says "Reinforcing (18), table" and "Balancing (5), table". The same form goes on every table of the loop index and the register pages. Where one section holds two tables, the second takes a `caption` of its own in the `vh` class; tell me its page under "Requests" and ED writes it. No `caption` is added where a heading already names the table, so nothing is read twice.

WCAG 1.3.1 is met today, as the finding says; the name helps a reader who lists a page's tables.

### R18. The ID chip's 44 px target (FE10-13)

As the finding gives it, `.oa-chip--link{position:relative}` and `.oa-chip--link::after{content:"";position:absolute;inset:-10px 0}`, with one condition the finding leaves open.

1. **A chip's hit area never covers another target's drawn box.** Two chips on lines closer than 44 px reach over each other. I measured it on a scratch page: with two chips 29 px apart and the finding's overlay on both, a press on the lower 9 px of the upper chip's drawn box opened the lower chip. So the overlay goes on chips that stand alone in a table cell, a list row or the breadcrumb, where rows stand 44 px apart or more. A chip inside a sentence keeps its drawn box: write `.ws-p .oa-chip--link::after,.wa-small .oa-chip--link::after{content:none}`, or the selector that fits the atlas's own paragraphs.
2. **The test EA can run:** for every chip link on a page, `document.elementFromPoint` at the chip's centre and 1 px inside each corner returns the chip or a child of it. I run the same test in my check.
3. **The focus ring** stays on the chip's drawn box; the overlay takes no outline.
4. **The two grade links** on a reform page take the same overlay with `inset:-13px 0` under the same condition. The chart's `summary` is chat 17's.
5. **Nothing moves.** The overlay is out of the flow, so every export's pixels hold.

The criteria: WCAG 2.5.8 is met today by size or by spacing, "The size of the target for pointer inputs is at least 24 by 24 CSS pixels", and its Inline exception covers a chip in a sentence: "The target is in a sentence or its size is otherwise constrained by the line-height of non-target text". The 44 px comes from WCAG 2.5.5, level AAA, and the house's own touch size.

### The reader (B38). For EA, with DD's spec and ED's words.

The reader's markup comes from `report-page.mjs`, which this chat does not edit. Each ruling below is met in `c-24-report-reader.js`, `.css` and `.html` and in `phase4_ch24_build.py`, with the script adding what the markup lacks.

### R19. "Go to page" is a native select (FE6-30)

As the finding gives it.

1. **Element.** `<label class="oa-spreads-goto-l" for="ID-goto">Go to page</label><select class="oa-spreads-goto" id="ID-goto">`, with one `option` for each page, its text the page's number and name, "16 The meeting", and its `value` the number. The label is in sight and stays in sight. No placeholder option.
2. **Place in the Tab order:** Previous page, Next page, then the select, then Page size.
3. **It acts on `change`.** The view turns to the opening that holds the chosen page, at once, and focus stays on the select. The label says what a choice does, and a turn replaces the pages inside the reader and moves nothing else, so this is no change of context under WCAG 3.2.2 (quoted in R14).
4. **It follows the view.** After any turn by any control, the select's value is the lowest page in view, unless the page the reader chose is in view, which it keeps.
5. **Size.** 44 px tall, with its text at 16 px or more, so Safari on a phone does not zoom the page when the select takes focus.
6. **What a screen reader hears:** "Go to page", the control's role (NVDA and JAWS say combo box, VoiceOver says pop-up button), "1 Cover". After a choice: "16 The meeting", then the status line, "Pages 16 and 17 of 20: The meeting, and …".

### R20. The thumbnails are buttons, in one Tab stop (FE6-30)

The finding asks for twenty buttons. Twenty Tab stops in front of the pages is too many for a keyboard reader who is passing through, and the select already gives the same jump in one. **Build the strip as a toolbar with one Tab stop.**

1. **Element.** From 48em, the script lays a row of twenty `button`s over the strip's drawing, one over each thumbnail and its number, inside `<div role="toolbar" aria-label="Pages" aria-orientation="horizontal">`. The toolbar's name is ED's; it must differ from the select's label, so the reader holds one thing named "Go to page". The drawing itself stays `aria-hidden`. Under 48em the toolbar is not built.
2. **Name.** Each button's name is its option's text, "16 The meeting", from `aria-label`, since the button has no text of its own. The number drawn under the thumbnail is in that name (WCAG 2.5.3, quoted in R15).
3. **Keyboard.** One Tab stop: the button of the lowest page in view has `tabindex="0"` and the rest `tabindex="-1"`. Left and Right move focus along the row and stop at its ends; Home and End go to the first and the last. Enter or Space turns to that page. Focus stays on the button.
4. **The current pages.** Each button whose page is in view takes `aria-current="true"`, and the 3 px bar under the strip stays the sign for the eye. The bar measures 3 to 1 or more against the strip.
5. **Size.** Each button covers its thumbnail and its number and is 24 by 24 CSS px or more (WCAG 2.5.8, quoted in R18). The buttons do not overlap.
6. **Focus ring.** The house's 2 px ring, drawn inside the button's box so the strip's edge never cuts it.
7. **What a screen reader hears:** "Pages, toolbar. 1 Cover, button, current." After Right: "2 Contents, button." After Enter: the status line.
8. **The smaller form, if the hour or the bytes run short:** the thumbnails take a press from a pointer alone, each `button` with `tabindex="-1"` inside a container with `aria-hidden="true"`, and the select is the keyboard's and the screen reader's way. WCAG 2.1.1 holds, since the function is reachable by keyboard through the select. Say which form was built in your notes.

### R21. Where focus rests after a move, and the link to the step (FE6-30, FE6-31)

1. **Focus stays on the control that made the move:** Previous page, Next page, the select, a thumbnail's button, or the step's control. Nothing moves focus into the pages.
2. **One status line says the result.** `p.oa-spreads-status` with `role="status"` is in the page before any move, and the script sets its words once for each move. Every control then gives the same sentence, "Pages 16 and 17 of 20: …" (WCAG 4.1.3, quoted in R7).
3. **Everything else follows the view:** the select's value (R19), `aria-current` on the thumbnails (R20), and `aria-disabled` with the reason line on Previous page and Next page, as today.
4. **"Go to the step you can take, page 16"** is a `button`, drawn as a text link if DD's spec says so: `<button type="button" class="oa-spreads-step">Go to the step you can take, page 16</button>`. It turns pages inside the reader and has no address to go to, so it is a button. It sits under the status line, 44 px tall. Focus stays on it. Where a brief has no dated step, it is absent.
5. **At full size the view moves and the focus does not.** After a turn, the script brings the top of the new page to the top of the window, at once and with no smooth scroll. The controls row stays at the window's foot (`position: sticky; bottom: 0`), so the button that has focus is still in sight.
6. **The sticky row must cover no focused thing.** While it is sticky, the page's scroll container takes `scroll-padding-bottom` of the row's height (WCAG 2.4.11, quoted in R7). Make it sticky only where the window is 600 px tall or more, `@media (min-height: 37.5em)`; in a short window, or at high zoom, it returns to its place in the flow, so it never fills the screen.

### R22. Full size shows one whole page (FE6-31)

As the finding gives it.

1. **Where the view is 816 px wide or more,** Full size shows one page at true size and the two buttons turn one page. The status line changes to the one-page form, "Page 16 of 20: The meeting", and is spoken once. Focus stays on the radio.
2. **Where the view is narrower, the whole "Page size" group goes:** the script sets `hidden` on the `fieldset`. A group with one choice is no choice. If the window narrows while Full size is on, the script checks Fit width, returns the view to it, then hides the group.
3. **The sentence above the view,** "At full size the reader shows one page at a time.", stands in an element with an id, and the Full size radio points to it with `aria-describedby`. A screen reader then says, on reaching the radio: "Full size, radio button, not checked, 2 of 2. At full size the reader shows one page at a time." The reader is told before they choose, as WCAG 3.2.2 asks.
4. **No sideways scroll at full size.** The script's present guard stays: if the view ever overflows, it takes `tabindex="0"`, `role="group"` and its name, so a keyboard can scroll it.
5. **The page at full size keeps its name.** Each page's picture keeps the alt it has; its words stay in "Page N as text".

### R23. On a phone the reader opens on the page's words, and the buttons show "Previous" and "Next" (FE6-32)

1. **Under 48em, "Page N as text" is open when the reader loads.** The script sets `open` on `details.oa-spreads-words-box` once, at start, if the window is under 48em. After that the reader's own choice holds across turns and across the 48em line, as today. Focus is not moved. A screen reader says "Page 1 as text", the control's role and "expanded".
2. **Full size is left out under 48em** by R22, item 2.
3. **The line above the view** takes ED's words for a phone. It is one element whose words the build writes for both widths; show one by `display`.
4. **"Previous" and "Next" in sight, the full names kept.** Where the two buttons cannot hold their words on one line, the word "page" leaves the eye and stays in the name:

```html
<button type="button" class="oa-spreads-prev">…<span>Previous<span class="oa-spreads-pg"> page</span></span></button>
```

   - `.oa-spreads-pg` is clipped as the `vh` class clips, under 48em, and shows from 48em. Never `display: none`, which would take the word out of the name.
   - The name comes from the button's own text, so it is "Previous page" and "Next page" at every width. Chromium's tree gives "Previous page" for the markup above with the inner span clipped (measured on a scratch page). The script may split the label it is given at the last space to make the inner span. If that proves fragile, `aria-label="Previous page"` over the visible word "Previous" also passes, as long as both strings come from the one source.
   - WCAG 2.5.3: "the name contains the text that is presented visually", with its note, "A best practice is to have the text of the label at the start of the name." "Previous page" starts with "Previous".
5. **Size.** Each button is 44 px tall and on one line at 360 px.
6. **What a screen reader hears:** "Turn the pages, group. Previous page, button, unavailable. This is the first page."

### Social and video. For ES, EM and EA, with ED's words.

### R24. The alt of a card that carries the wordmark and a step (B05, B08). For ES and ED.

Two alts, with two jobs.

**The alt a producer posts with the card** (the kit's alt for A33 to A36, A40 and A43):

1. **It reads the card's words in the order the eye takes them:** the slide's place in a series first, where there is one ("Slide 6 of 6."); the headline or the figure with its unit as drawn; the source line; then, on a card that carries a step, "What you can do:" and the step whole, with its date in full.
2. **It ends on the name, once:** "Oath & Action." The wordmark is the card's sign-off, and a card that is saved or shared away from our account still says who made it.
3. **It never describes the marks.** No "wordmark", "logo", "lockmark" or "ampersand", and no word about the hinge divider, the band or a color. A listener needs the words the card says, and the name.
4. **A chart card's alt** keeps chapter 14's form: what the chart shows and its main figure, then the source, then the name.
5. **Length.** If a platform's alt field is shorter than the alt, the post's caption carries the step and the source in words. ES reads each field's limit from chapter 23's platform specifications; I state none from memory.

**The plate's alt in chapters 22 and 23** is for a producer, who needs to know what stands where. It names the band, the wordmark's place and the lockmark's, the step and the slide count, in R7 of Apply 1's form: one sentence, 30 words at most, starting with the thing.

WCAG 1.1.1 decides: "All non-text content that is presented to the user has a text alternative that serves the equivalent purpose".

### R25. The caption's size, lines and pace (FE10-08, FE10-09, B32). For EM, with RL's F5.

1. **Size, upright.** As FE10-08 gives it: 47 px on a 54 px line in a 1080 by 1920 frame, which a 390 px phone plays at 17 px. The landscape size stays.
2. **Lines.** Two at most in a cue. A line breaks at a sense break, never inside a name, a figure with its unit, or a date.
3. **Every number waits on F5.** The characters a line (27 upright, 42 wide), the words a minute and the shortest time a cue stays up each print in Rule 16.11 with the guideline RL names, its publisher and its date. A figure F5 does not confirm does not print, and the row then says the thing in words alone. RL's F5 had not landed when I wrote this; I read it against these rows when it does.
4. **The checks in `check-dimensions.py`** read each caption file: no cue of more than two lines, no line over the row's count, no cue shorter than the row's time, and the script's words a minute across the video against the row's figure.
5. **Burned-in captions** stay the exception Rule 16.11 already makes them, because a viewer cannot resize them. They sit inside the caption zone, on the Charcoal band, at 4.5 to 1 or more.
6. **The four caption files and the transcript** hold the same words after the script is trimmed. The transcript keeps its headings and its speaker's name.

The criteria: WCAG 1.2.2 asks that captions exist, "Captions are provided for all prerecorded audio content in synchronized media", and sets no size and no pace. WCAG 1.4.4 leaves captions out of its 200 percent, "Except for captions and images of text", which is why a burned-in caption must be large enough as drawn. WCAG 1.4.3 sets the contrast: "The visual presentation of text and images of text has a contrast ratio of at least 4.5:1".

### R26. Reduced motion on Rule 17.6's players (B31). For EM.

The lever takes the new order and the hinge keeps today's. The players' form for reduced motion stays as chapter 17 builds it today, which I read in `stage_c_ch17_build.py`: every duration is 0 ms under `prefers-reduced-motion`, and Play draws the last frame at once.

1. **At rest, before Play, each player shows the master,** whole. A reader who never presses Play sees the finished mark.
2. **Nothing starts by itself.** Motion begins on Play alone, and Pause and Reset stay. WCAG 2.2.2 then has nothing to stop: it covers motion that "starts automatically".
3. **Under reduced motion, Play draws the last frame at once,** which is the master, pixel for pixel. No part of the new order plays: no lever landing first, no links drawing out. WCAG 2.3.3, level AAA, is the criterion the house meets here: "Motion animation triggered by interaction can be disabled, unless the animation is essential to the functionality or the information being conveyed."
4. **The order must then reach that reader in words.** The player's step list is live text and gives the lever's three steps in the new order with their times, and the still view draws frames in the same order. A reader with reduced motion learns from the list that the lever lands first.
5. **The still view's alts and the step list change with the order.** ED's words; each still's alt says what has landed at that time.
6. **The buttons keep their names and their states.** If the player has a status line, it says the same words as today.
7. **The check:** emulate `prefers-reduced-motion: reduce`, press Play on both players, and compare the frame with the master. I run it in my check.

### R27. A1-EC-6: the plate `s-26-5-correct` becomes readable. For EA, with ED's one sentence.

Build it as R6 and R7 of Apply 1 built chapter 11's trackers.

1. **Use the build's own readable form** for `s-26-5-correct` in `stage_c_ch26_build.py` (`readable=True` in `spec(...)`, as chapter 11's plates take it). If chapter 26's `spec` does not take it, say so under "Requests" and I rule on the nearest form. The stage becomes `role="group"`, named by its plate ("Correct application, Rule 26.5, specimen") and described once by ED's sentence, carried as today in `<p class="vh" id="ID--alt" aria-hidden="true">` through `aria-describedby`.
2. **The rules to copy are then live text.** A screen reader reads the head's lines and the CSS rules as code, line by line, and a reader can select and copy them. No box moves and no pixel changes.
3. **ED's sentence** follows R7's nine rules: one sentence, 30 words at most, saying what the plate holds and its form, and repeating none of its lines.
4. **If a code block scrolls sideways** at any width, it takes `tabindex="0"`, `role="group"` and a name, so a keyboard can scroll it (WCAG 2.1.1, quoted in R16). If it wraps, it takes none.
5. **`s-26-5-failure` stays a picture.** It is a labeled failure and its alt says what is wrong.

WCAG 1.1.1 is the frame: a picture of code has an alt, but an alt cannot be copied, and the rule exists to be copied. WCAG 1.4.5 states the principle: "If the technologies being used can achieve the visual presentation, text is used to convey information rather than images of text".

## Where a ruling changes what a finding proposed

| Ruling | The finding proposed | The ruling |
|---|---|---|
| R1 | The switch moves to the footer "unchanged" | Its legend wraps an `h2` in the footer's copy, it stands outside the footer's `nav`, and the page takes no second skip link |
| R4 | A disclosure "that shows the list a screen reader already hears" | One list: the hidden list moves into the disclosure, so a screen reader opens it as a sighted reader does |
| R11 | FE6-18: digits held at 13 px. FE10-07: discs and digits grow together | FE10-07 stands |
| R13 | FE6-09, FE12-03 and FE3-03 each add a link that jumps to the questions | No such link once the questions follow the intro; the drawing gains its own `h2`, and "Show every variable" moves with the drawing |
| R14 | The answer in today's place, with the status line in its head | Each group's answers follow that group in the markup, so a phone's answer opens under its question; the live status line stays apart from the answer and is hidden from sight |
| R18 | A 44 px overlay on every chip link | The overlay goes only where it covers no other target; a chip in a sentence keeps its drawn box |
| R20 | Twenty thumbnail buttons | One toolbar with one Tab stop and arrow keys, or the smaller pointer-only form beside the select |
| R21 | "Go to the step you can take, page 16" as a link | A `button`, since it turns pages inside the reader |
| R22 | "Leave Full size out" where the view is narrow | The whole "Page size" group is hidden there, since one radio is no choice |

## The check (second turn)

What I checked: the built exports in `work/build/exports/phase-4/` and the guide's page as built, `S/measure/guide.html`, opened as a reader gets it. Kit pages are judged from the exports; the reader, chapters 16 to 18 and 20 to 24, and the code sets from the guide's page. Every figure below is one I measured in Chromium with my own scripts (`S/a2/AL/c/`), unless the line names its owner. The exports are the files built between 18:26 and 18:29 UTC, after the About page landed; the guide's page carries the time 18:14 UTC.

**The short of it.** No fault that stops the close in anything built. One Must, and it is a question for Dustin: the video's docket number (R31). Eight Shoulds, each with its owner and its measure. axe finds nothing on any web or atlas page, on the About page, on the transcript, in the reader's figure, or in chapters 20, 22, 23 and 24 of the guide's page. In chapters 16, 17, 18 and 21 its only findings are low contrast inside seven labeled failure plates, which draw the fault they name.

### Tab presses to the footer's theme switch, for the board beside B02

Counted by pressing Tab from the top of each built page at 1440 by 900 px until focus stood on the footer's switch. The count is the same in the light and the dark theme.

| Page | Presses at 1440 px |
|---|---|
| Article, special districts | 25 |
| About | 28 |
| Atlas, How to read | 31 |
| Act page | 32 |
| Home | 41 |
| Atlas home | 46 |
| Atlas, reform R-23 | 54 |
| Atlas, loop R18 | 60 |
| Atlas, register D04 | 83 |
| Atlas, loop index | 92 |

My first turn's figures, worked out before anything was built, were within one press of these on every page.

Under 64em the footer's copy is not drawn and the menu's copy serves. At 390 px on the home page it is five presses from the top: Tab to the skip link, the home link and Menu, Enter, then Tab from "Close the menu" to the switch. On a page inside a part, the menu opens with focus on that part's link, and the switch is one to five presses of Shift+Tab before it.

### What holds on the website and the atlas, ruling by ruling

Measured at 1440 by 900 and 390 by 844 px, in the light and the dark theme, on the final exports.

| Ruling | As built | The measure |
|---|---|---|
| R1, the footer's switch | Holds | The fieldset stands after the footer's `nav` and outside it; its legend holds an `h2`. Chromium's tree gives a group and a level 2 heading, both named from "Theme". The bar's copy is gone from the markup. At 390 px the footer's copy is `display: none` and the menu's copy serves. With focus on the footer's checked radio, Left chose Dark at once, the page's ground went to Charcoal, focus stayed, and the menu's copy showed Dark too. Each face is 44 px tall |
| R2, "Footer" and the Site map link | Holds | The footer's `nav` is named "Footer" on every page. The Help group ends on "Site map". The Oath & Action group holds six links, and its four new ones go to parts of the About page that exist (`#work`, `#funds`, `#corrections`, `#positions`) |
| R3, the pillar links | Holds | Each link sits inside its `h2`, named by its word, with its line as its description ("Explain", "How a rule or a decision works"). A press at each corner and at the centre of every cell reached the link, at both widths (cells 322 to 334 by 152 px wide, 350 by 102 to 126 px on a phone). The ring is 2 px on the cell's edge at 4 px inside, 13.29 to 1 against Charcoal |
| R4, the six steps in words | Holds, with R28 | One list in each tracker's disclosure and no hidden list left. The `summary` is 44 px tall; Enter opened it, Space closed it, and focus stayed on it. Six items. The browser's own numbers stand before the items' numbers (R28) |
| R5, the promise and the step line | Holds | The promise is the first thing in `main`. The step line shows at 390 px with its link 44 px tall, and is `display: none` at 1440 px. Its link and the Act card's link both go to `/act/fda-nac-rule#comment`. On a phone the Tab order is skip link, home, Menu, the step line's link, then the first pillar |
| R6, the About page | Holds | One `h1`, "About Oath & Action", and ten `h2`s, each naming its region, with no level skipped. Each of the four slots opens on its label in live text, "Waiting for our editor’s words", 13 px at 5.49 to 1 (7.26 in dark), then its sentence. The dashed edge measures 13.29 to 1 and still draws in forced colors. The lockmark is 96 px and named "The Oath & Action mark: nine nodes joined by links, with the lever, a larger red node, at bottom right." About is the current part in the bar and in the menu. Every link is 44 px tall or more. axe finds nothing at either width in either theme |
| R7, the Act page | Holds | "In short" is a `p` with its label run in. At 390 px the intro is `display: none` and "In short" shows; at 1440 px both show. Every fact of the intro stands elsewhere on the page, read fact by fact from the export's words, so a narrow window loses nothing. The phone's link stands under "In short" (R29); on the press, focus landed on "How to send a comment" and the next Tab reached the ask. Both downloads are named "Download the comment deadline, calendar file (ICS), 1 KB", 44 to 60 px tall, underlined. "Copy the address" copied the four lines with their breaks, the status line said "Copied the address.", and focus stayed |
| R8, print | Holds | Under print media on the home page, the Act page and the About page: the skip link, the parts, Menu, the footer's lists with the switch, the copy button, the downloads and the phone's link do not draw. The wordmark, the headline, both asks with their addresses, the mailing address, the sources and the footer's strip do. Every disclosure stands open. An outside link prints its address after its words, and an ask prints none |
| R9, forced colors | Holds | With forced colors on, light and dark, the pillar icons, the arrows, the footer's mark, the locator's boxes, the atlas's key swatches and the flows all compute to the system's text color against its ground. I looked at the home page, the atlas home and reform R-23 in both |
| R10, references | Holds | No `id` twice, and no ARIA reference, `href="#…"` or `url(#…)` without its element, on any of the pages |
| R11, the tracker's digits | Holds | With the root's text at 150 and 200 percent the mark draws 486 and 648 px wide, its discs 36 and 48 px, and each digit stays inside its disc (24 and 31 px tall). No sideways scroll at 1440 px |
| R12, names not translated | Holds | `translate="no"` on the home link, the footer's "Oath & Action" head, the address, the held runs on the working page, and every chip's code (62 of 62 on the loop index, 73 of 73 on the register sheet) |
| R13, the order on the atlas home | Holds | Headings in order: the `h1`, "Start from a question", "See the whole system". "Show every variable" stands in the drawing's section, 103 px above the drawing. The intro's words "the drawing of the whole system" link to the drawing |
| R14, a pressed question | Holds | At both widths, for a question in the first group and one in the third: `aria-pressed` went to true, focus stayed on the question, the page did not scroll, one answer showed, and the status line, which is in the page and hidden from sight, took the sentence. At 1440 px the five groups kept one row (every top at 445 px) and the answer opened across the row under them. At 390 px the answer opened 32 px under its own group. Tab reached "See these parts on the drawing" in 2 to 4 presses; the link is 44 px tall. On the press, focus landed on the drawing's group. On release the status line emptied and the answer closed |
| R15, the locator | Holds | On reform R-23, loop R18 and register D04 at both widths: the link is named "Atlas home. This page sits in Wealth and Your household." (or its page's parts), the sentence is in sight at 13 px and underlined, and the box is 44 px tall. It shows at 390 px |
| R16, Escape on Views | Holds | At 390 px: Enter opened the list; Escape on the button closed it with focus on the button; Escape from inside the list closed it and returned focus to the button; Escape on a closed list did nothing; Tab out of the list closed it and left focus on the next control; a press outside closed it. At 1440 px the button is not drawn and the list stands open |
| R17, the tables' names | Holds | "Reinforcing (18)" and "Balancing (5)" on the loop index; "The Register" and the sheet's own name on register D04 |
| R18, the chip's target | Holds, 2 px short | The target is on for 23 of 62 chips on the loop index, 25 of 47 on the register sheet, 5 of 17 on the reform and 7 of 22 on the loop, and off inside sentences. A press at the centre and the corners of every link and button on each atlas page reached that control: no target covers another. The target measures 42 px tall, since the overlay is set from the chip's inner edge (S1). The reform page's two grade links carry the target too, 45 px tall and 52 px apart, so the two do not meet; "Its source" stands inside a sentence and takes none |
| R24, the cards' alts | Holds | Read in the kit's plates for A33, A35, A36, A40 and A43: each posted alt gives the place first ("1 of 6."), the card's words in order, and ends on "Oath & Action." once. None names the wordmark, the mark, the band or a color. The plates' own alts for the in-feed views name the parts, as R24 allows |
| R25, the captions | Holds, with R32 | Rule 16.11's rows print each figure with its source: 47 px on a 54 px line upright, 42 characters wide by Netflix's guide, 26 upright as the kit's own measure, 160 words a minute by the BBC's guidelines. My own read of both WebVTT files: 18 and 29 cues, none over two lines, no line over 42 or 26 characters once the speaker's tag is set aside, the shortest cue 2.0 and 1.2 seconds, the last cue ending at 65.0 seconds. One upright line breaks inside a name (R32) |
| R26, the lever's player | Holds | With reduced motion on, pictures of the stage at rest and at about 60 ms, 300 ms and 1.5 seconds after Play are the same picture, for the lever and for the hinge; the status line says "Last frame: the lockmark as its master draws it". With it off, the picture at 60 ms differs ("Playing.") and the last equals the rest. The step list is live text in the new order: the lever at 0 ms, the links at 240 ms, the nodes at 360 ms, at rest at 560 ms. The hinge keeps its order. Play becomes "Play again"; axe finds nothing in either figure |
| R27, the chapter 26 plate | Holds | The stage is a group described by the editor's sentence. The code is live text a reader can select, it wraps with no sideways scroll at 1440 and 390 px, and axe finds nothing in the figure |

Also measured on every web and atlas page and on the About page: no sideways scroll at 1440, 390 or 320 px; every Tab stop carried a focus ring in its computed style, on itself or on its face, and none was covered when it took focus; Escape closed the menu and returned focus to Menu. The storyboard (Rule 16.10's plate) is a readable group with its six frames' times and words as live text, no word under 13 px or under 4.5 to 1, and nothing from axe. The email shows two findings from axe's best practices (no `main`, words outside a landmark). The start's file has the same structure, twelve layout tables and no `main`; neither finding is a WCAG criterion, and a mail client strips landmarks.

### Rulings on the six points the owners left to me (R28 to R33)

### R28. The tracker's open list: drop the marker, and say `role="list"` (the design director's F1). For EW.

The open list reads "1. Step 1, Filed: done." because the browser's number stands before the item's own. Measured on the built home page: `list-style-type: decimal` on the `ol` inside `details.ws-trk-w`.

1. Drop the marker and its indent: `.ws-trk-w ol{list-style:none;margin:0;padding:0}`. The items keep Rule 18.20's words, "Step 1, Filed: done.", which already say the number.
2. Yes, the list then needs the role: `<ol role="list">`. Safari with VoiceOver stops calling a list a list once `list-style: none` removes its marker, and `role="list"` restores "list, 6 items". R6 of Apply 1 wrote the trackers' hidden lists the same way.
3. It stays an `ol`. The order is the meaning.
4. Nothing else changes: the notes paragraph under the list stays a `p`, and the `summary` keeps its 44 px and its chevron.

WCAG 1.3.1 decides, in the words quoted in R4.

### R29. The disclosure's `ws-disclosure` class names, the steps heading's `id="comment"`, and the phone link's place. All three stand. For EW.

1. **The class names.** A class carries no meaning to a browser or a screen reader. R4 asked for Rule 18.8's element, keys and drawing, and the built control has them: a native `details` and `summary`, one Tab stop, Enter and Space open and close it with focus staying on the `summary`, 44 px tall at 1440 and 390 px, the house ring in both themes, six items inside. The website's own names stand.
2. **`id="comment"`.** It stands, and it is the better choice than my `site-comment`: the home page's two links, the phone's link and "How to send a comment, step by step" all go to one address. The id is the page's only `comment`, the heading carries `tabindex="-1"`, and on the press focus lands on "How to send a comment, heading level 2" with the next Tab on the ask.
3. **The phone's link under "In short"** (Spec 6.2, DR-466) stands over my R7, item 3, which set it under the "As of" line. Measured at 390 px: "In short" at 439 px, the link at 668 px, the status panel at 736 px. The link comes before the first ask in sight and in the Tab order.

### R30. The wide end frame's place line at 40 px stands, as a named exception to AL-55. For EM.

AL-55 asks 64 px or more for every word on a 1,920 by 1,080 title or end frame, since a feed plays that frame at about 390 px wide, where 64 px draws at 13 px. At 40 px the place line draws at 8.1 px there. It stands for three reasons.

1. Dustin approved the measure by name (DR-466, with finding FE7-05's 40 px), and at 64 px the line takes two lines and pushes the tagline past the limit for words, by EM's measure.
2. 40 px is the frame's caption size. AL-55 already holds every other word in a chart or host frame to that floor, "so no word outside the chart is smaller than the captions". The place line joins that tier.
3. The line is a thing to type, and a viewer types it from the description, where it is text that can be copied and enlarged. The frame is never its only carrier.

What EM types: in the kit's tier table, one row, "The end frame's place line: 36 px upright, 40 px wide (DR-466)", in place of the general floor for that part, and the same sentence in `check-dimensions.py`'s record of the tiers. What the exception rests on: the description and the transcript print the place line word for word, which the built transcript does twice, and R31 holds.

No WCAG criterion sets a size for words in a video. WCAG 1.4.4 leaves "captions and images of text" out of its 200 percent, so the floor is the house's own.

### R31. The docket number, shown and not spoken: it does not pass as a standing rule, and the choice of mend is Dustin's. For ED and EM, through the main session.

As built, the end frame shows "Go to Regulations.gov, docket USBC-2026-0760." and the voice says "Go to Regulations.gov." Rule 23.12 now reads "Say every word on the frame aloud while it shows, but for a docket number, which the description and the transcript give".

1. **What it meets.** WCAG 1.2.3, Level A: "An alternative for time-based media or audio description of the prerecorded video content is provided for synchronized media". The transcript prints the number, so Level A holds.
2. **What it misses.** WCAG 1.2.5, Level AA, which is the house's target: "Audio description is provided for all prerecorded video content in synchronized media." W3C defines audio description as "narration added to the soundtrack to describe important visual details that cannot be understood from the main soundtrack alone", and its first note names "on-screen text". The docket number is on-screen text a viewer needs in order to act, and the soundtrack does not carry it.
3. **What is weaker than the finding.** Dustin approved FE7-05's voice line, "The docket number is on screen and in the description." The built cut dropped that sentence for room. A listener who cannot see the frame now hears a website's name and learns neither that a docket number exists nor where to find it.
4. **The two forms that pass my floor.** (a) The voice says the number: "Go to Regulations.gov, docket U S B C, 2026, 0760." This meets 1.2.5. (b) The voice says where it is, in the finding's own words. This meets Level A alone, and tells every listener where to look. Each adds about ten said words by the editor's count.
5. **Why I cannot settle it.** 65 seconds at the row's 160 words a minute hold 173 said words, and the cut stands at 172. Either form costs something Dustin approved: the reason clause in sentence 11 (FE3-13), the 65 seconds (B32), or the spoken place (B07). That is a choice among his own answers.
6. **My recommendation for the board:** form (a), with the end frame held about four seconds longer, so the pace stays at 160 words a minute and no approved sentence leaves. If the cut must hold 65 seconds, form (a) with the editor's shorter sentence 11.
7. **Until his word,** the frames, the cue files and Rule 23.12's words stand as built, register row A2-ED-8 stays open, and the board asks by name. What ED types then: Rule 23.12's sentence returns to "Say every word on the frame aloud while it shows", with no exception, and the "Spoken" row to "Every word on the frame". What EM types then: the new cue in all four caption files, and the transcript's "On screen at 0:56" line loses the place line, since the voice then says it.

### R32. The upright caption that breaks inside a name stands, as the one named exception to R25, item 2. For ED and EM.

"American Community Survey" draws 665.8 px at 47 px, by EM's measure, and an upright line holds 660 px. The name cannot stand on one line, so no break keeps it whole.

1. The built break stands: "Comment on the American" over "Community Survey". The whole name is inside one cue, the break falls between whole words, and the second line keeps "Community Survey" together.
2. R25, item 2 now reads: a line never breaks inside a name that fits on one line. A name longer than a line breaks once, between whole words, with the whole name inside one cue.
3. The cue stays up 2.1 seconds for its six words, which is over the row's 0.3 seconds a word, so a reader has time for the turn of the line.
4. What EM types: one record in the kit's caption check, the name and the cue's time, so the check passes this break and fails any other break inside a name. What ED types: register row A2-ED-11 closes as "ruled, stands".
5. A smaller caption for one cue is ruled out. FE10-08's 47 px is the repair this chat was asked for, and one small line would undo it for the one reader who has no other way in.

No WCAG criterion covers a caption's line breaks; WCAG 1.2.2 asks that the captions exist.

### R33. The report reader as built against R19 to R23, and Rule 18.21's own reader. For EA, with ED.

**The reader in chapter 24, as built, holds R19 to R23.** Measured on the guide page at 1440, 390 and 360 px.

| Ruling | As built | The measure |
|---|---|---|
| R19, "Go to page" | Holds | A native select with its label in sight, twenty options in the form "16 The meeting", 44 px tall with 17 px text. It comes after Previous page and Next page in the Tab order. A choice turned the view at once and focus stayed. After Next page its value followed the view, and when I chose page 19 with pages 18 and 19 open it kept 19 |
| R20, the thumbnails | Holds | One toolbar named "All pages" over the strip, twenty buttons named as the options are, one Tab stop. Right and Left moved along the row and stopped at its ends; Home and End went to the first and last. Enter and Space turned to the page with focus staying. `aria-current` sat on the buttons of the pages in view, two for an opening. Each button is 40 by 68 px or more, none overlaps, and the ring is 2 px inside the button at 3.37 to 1. A pointer press worked the same way. Under 48em the toolbar is not built |
| R21, focus and the status line | Holds | Every control kept focus after its move, and the one status line gave the result each time ("Pages 16 and 17 of 20: The meeting, and After the meeting"). "Go to the step you can take, page 16" is a button, 44 px tall, drawn as an underlined link. At full size the controls row is sticky at the window's foot with `scroll-padding-bottom` of its own 122 px; after Next page the new page's top stood at 124 px, under the guide's bar, and the focused button stayed in sight. Each later Tab stop was in sight and uncovered. In a window 520 px tall the row is not sticky |
| R22, Full size | Holds | At 1440 px the view is 867 px wide and Full size shows one page 816 px wide with no sideways scroll; the status line changed to "Page 14 of 20: What you can do". The Full size radio points to the sentence "At full size the reader shows one page at a time." At 390 and 360 px the whole "Page size" group is hidden. With Full size on, narrowing the window to 760 px returned the view to Fit width, checked that radio and hid the group; widening brought the group and the toolbar back |
| R23, the phone | Holds | At 390 and 360 px "Page 1 as text" stood open on load; after I closed it and turned the page it stayed closed. The two buttons show "Previous" and "Next", 45 px tall on one line, with "page" clipped and still in the name: Chromium's tree gives "Previous page" and "Next page" |

axe finds nothing in the reader's figure at any of the three widths. In the reader as drawn, words on the controls measure 13.29 to 1, the unavailable button's words 5.49 to 1, and no control covers another.

**The dark theme.** The guide's own page is light only (`data-oa-theme="light"`, `color-scheme: only light`), and chapter 24's reader stands on a Newsprint stage, so no built page draws that reader dark. I checked dark two ways. First, the code set's own dark stage, as built: words measure 13.29 to 1 on Charcoal, the unavailable button and its reason line 7.26 to 1, edges 13.29 to 1, the ring is 2 px in Newsprint, and Next page turned the page with focus staying. Second, a probe: I set chapter 24's stage to the dark theme by script at 1440 and 390 px. Every control then measures 13.29 to 1 and the unavailable button 7.26 to 1, the rings draw in Newsprint, the sticky row takes the Charcoal ground at full size, and axe finds nothing. One part does not survive the probe: the strip's page numbers and its bar under the current pages are drawn in ink by the report renderer and measure 1 to 1 on Charcoal. The code set a product copies has no strip, so no built state shows this; it is listed under "Seen".

**Forced colors,** light and dark, at 1440 px and dark at 390 px: the controls take the system's colors, the unavailable button its dashed edge, the chosen size its check, and the toolbar's ring shows. Chapter 24's stage keeps its own ground, as a stage that names its surface does. axe's contrast rule reads the page's own colors, so under forced colors it reports pairs the browser never draws (18 to 37 nodes around Rule 18.21's stages, and the opener's caption). I set those aside after reading the computed colors and the pictures: black on white in the light scheme, white on black in the dark.

**Four things to mend** are S2, S3, S4 and S8 under "Shoulds".

**Rule 18.21's own reader** (register row A2-EA-5). My ruling:

1. **Its buttons keep both words.** At 360 px each button stands on its own row, 296 px wide, and holds "Previous page" on one line. R23, item 4 applies only "where the two buttons cannot hold their words on one line", and here they can.
2. **Its Full size stays as it is in this chat.** The rule's reader shows one short page of live text, and where Full size overflows, its own script gives the frame a Tab stop, a role, a name and the hint line. At 1440 px its page fits the stage and nothing scrolls; I did not make it overflow in this turn. R22 is a rule for pictures of whole pages at true size, which is chapter 24's case. Taking the size choice out under 816 px would remove a state from the rule's own live plate, as EA says.
3. **The difference is recorded, and closed for this chat.** Row A2-EA-5 stays in the register for the next pass on chapter 18, with this as its fix: draw Rule 18.21's plate on a stage 816 px wide or more, then give its reader R22's form. No word of Rule 18.21 changes now.
4. **Its select at 360 px** cuts "1 Where the money comes from" by 13 px (the name needs 255 px and the select holds 242). The page's whole name stands in the status line above it and in the open list, so nothing is lost, and a cut letter still reads as a fault. The mend is S4.

### Musts

| No. | Owner | What | The measure that mends it |
|---|---|---|---|
| M1 | The main session, then ED and EM | The video's docket number is on the end frame and in no word the voice says, and Rule 23.12 now makes that a standing exception. It meets WCAG 1.2.3 through the transcript and misses 1.2.5 (R31) | Ask Dustin on the board by name, with R31's two forms and what each costs. On his word, ED and EM type what R31, item 7 lists |

### Shoulds

| No. | Owner | What | The measure that mends it |
|---|---|---|---|
| S1 | EA | The chip's target is 42 px tall, 2 px short of the 44 px FE10-13 asked. The overlay's `inset: -10px 0` is set from the chip's inner edge, inside its 1 px border | `inset: -11px -1px` on `.oa-chip--link::after` where the target is on. I measured 42 px on every chip that has it, on four atlas pages |
| S2 | EA | In chapter 24's reader at Full size, choosing Fit width by keyboard leaves the focused radio off the screen: the page above it shrinks, and the radio moved from 177 px below the window's top to 315 px above it | In the size radios' `change` handler, after the view is redrawn, call `input.scrollIntoView({ block: 'nearest' })` on the checked radio, with no smooth scroll. From another scroll position the radio stayed in sight (844 px to 71 px), so the fault depends on where the row stands |
| S3 | EA | Chapter 24's select is 240 px wide, which leaves 186 px for words, and its longest names need 198 px. "18 Sources and methods" shows as "18 Sources and method" at 1440, 390 and 360 px | From 48em let the select take its words' own width: `width:auto;min-width:240px;max-width:100%`, the form F4 gave Rule 18.21's. Under 48em, S4's ellipsis |
| S4 | EA | Rule 18.21's reader at 360 px: the select cuts its longest name by 13 px (255 px of words in 242 px) | In both code sets, on the select: `text-overflow: ellipsis; white-space: nowrap; overflow: hidden`, so a name too long for its box ends on an ellipsis. The status line and the open list still give the name whole |
| S5 | EW | The tracker's open list numbers each step twice (the design director's F1) | R28: `list-style: none` with no indent, and `role="list"` on the `ol` |
| S6 | EM | The kit's tier table and `check-dimensions.py` hold the end frame's place line to a floor no row names | R30: one row, "The end frame's place line: 36 px upright, 40 px wide (DR-466)" |
| S7 | EM, ED | The kit's caption check has no record of the one break inside a name it must let through | R32, item 4: one record, the name and its cue; row A2-ED-11 closes |
| S8 | EA | With Full size on and focus on a "Page size" radio, a window that narrows under 816 px hides the group and focus falls to the page | Before the script hides the group, if the group holds focus, move focus to the "Go to page" select |

### Seen, and not this chat's to mend

| What | Where | Whose |
|---|---|---|
| The chart's "The table and notes" row is 30 px tall on the home page, the article and the Act page, under the 44 px the house asks. It passes WCAG 2.5.8 at 24 px | The chart kit's `summary` | Chat 17, as FE10-13's last part already says |
| Chromium gives the footer's five heads to a screen reader in capitals ("OUR WORK", "THEME"), since the style sets them in capitals. Some screen readers may then spell a short head letter by letter; I ran none. It was so before this chat for four of the five | The footer's heads' `text-transform` | The register, for the next pass on chapter 20: set the capitals in the words or drop the transform |
| On a dark ground the reader's strip would lose its page numbers and its current bar, which the report renderer draws in ink (1 to 1 in my probe). No built page draws the strip on dark | `report-page.mjs`, the pacing strip | The register, for the chat that next edits the report renderer: draw both in `currentColor` |
| Under forced colors axe reports contrast pairs the browser does not draw | axe-core's contrast rule | Nobody's to mend. A check that runs axe with forced colors on must read computed colors or pictures for contrast |

## Requests

- **Main session, to decide or confirm:** R14, item 3 changes where an answer opens (under its own group) and asks EA for a dense grid from the desktop breakpoint. It serves the decision's own words, "a pressed question answers beside the reader", and it is more than the sketch drew. If you would keep the sketch's place, tell EA and me, and item 11's register row applies.
- **Main session, to decide or confirm:** R13, items 2 and 3 give the drawing an `h2` (ED's words) and move "Show every variable" beside it. Neither is in a finding; both follow from the new order.
- **Main session, to decide or confirm:** R1, item 6: no second skip link for the footer's switch. The creative director ruled for the footer on a count of 36 presses; my count puts the switch at stop 41 on the home page and stop 92 on the loop index. I hold the ruling for the reasons in the item. If you would rather shorten the walk, the one sound way is a second skip link after "Skip to the content", shown on focus, named "Skip to the theme choice", from 64em alone.
- **Main session, to decide or confirm:** R20's form for the thumbnails: the toolbar, or the smaller pointer-only form. Both pass. The toolbar is my ruling.
- **ED:** words for the drawing's `h2` (R13); the slot's label and each slot's sentence (R6); the lockmark's name on the About page (R6, item 4); the toolbar's name (R20); whether the atlas's name stays in English (R12, item 3); five words for the status line that say where the answer is, if you want them (R14, item 6).
- **RL:** R25 waits on F5 for every caption figure, and R7 on F9 for the calendar file's hour and zone.
- **DD:** R7, item 1 turns on whether "In short" is run in or on a line of its own; R15, item 4 on where the locator's sentence wraps under 48em.
- **EA and EW:** the questions in each ruling that end "tell me under Requests" come to me through your notes; the main session resumes me.

**Second turn, from the check.**

- **Main session:** M1. The board asks Dustin by name about the video's docket number, with R31's two forms and what each costs. Until his word the frames, the cue files and Rule 23.12 stand as built, and row A2-ED-8 stays open.
- **Main session:** the Tab presses for the board beside B02 are in the table under "The check". Two new register rows are under "Not made" (AL2-1, AL2-2). Row A2-EA-5 stays open by R33, with its fix written there.
- **EW:** S5, by R28. Your three choices under Requests, item 6 stand (R29).
- **EA:** S1 to S4 and S8, in the reader's code sets and `atlas-page.mjs`. R33 answers row A2-EA-5.
- **EM:** S6 (R30) and S7 (R32). R31 waits on Dustin.
- **ED:** row A2-ED-11 closes as ruled (R32). Row A2-ED-8 stays open for the board (R31); if Dustin chooses a spoken number, Rule 23.12's sentence and its "Spoken" row return to their words before this chat.

## Routine calls

- D5-xxx | The footer's Theme group takes an `h2` inside its legend, and stands outside the footer's `nav` | Five heads that look alike then read alike to a reader who moves by headings, and a navigation landmark holds links alone
- D5-xxx | No second skip link for the footer's switch | The switch opens on the device's setting and remembers a choice; a second skip link would cost every keyboard reader a stop on every page
- D5-xxx | The footer's navigation is named "Footer"; the Site map link is the last item under Help | AL1-1 asked for a name that is not "Site map"; Help is where a reader looks for a way to find a page
- D5-xxx | A tracker's steps stand once, inside the disclosure | Two lists would read twice to a screen reader once the disclosure is open
- D5-xxx | FE10-07 over FE6-18 for the tracker's digits | The mark then grows with the reader's text where the column has room, and no digit crosses its ring at any size
- D5-xxx | The pillar's line is the link's description, and the link's name stays the pillar's word | The name matches the word in sight, and a reader who Tabs still hears what the pillar holds
- D5-xxx | A slot's label is live text at the head of its box | A dashed edge alone tells a screen reader nothing
- D5-xxx | Each atlas answer follows its own group of questions in the markup | A phone's answer otherwise opens as far as 1,415 px under the question pressed
- D5-xxx | The atlas's live status line stays outside the answer it announces | A status line inside a block that the same press reveals is often not spoken
- D5-xxx | The chip's 44 px overlay is left off chips inside a sentence | Overlays on neighboring lines would reach over each other's chips
- D5-xxx | The reader's thumbnails are one toolbar with one Tab stop | Twenty stops in front of the pages is too many, and the select gives the same jump
- D5-xxx | "Go to the step you can take" is a button | It turns pages in place and has no address
- D5-xxx | A card's posted alt ends on the name and never describes the marks | A listener needs the card's words and who made it
- D5-xxx | The tracker's open list drops its marker and takes `role="list"` (R28) | The items already say their numbers, and Safari with VoiceOver stops calling a list a list once its marker is gone
- D5-xxx | The website's own class names on the tracker's disclosure, the steps heading's `id="comment"` and the phone's link under "In short" all stand (R29) | The built control has Rule 18.8's element, keys and size by measure; one id serves all four links; DR-466 sets the link's place
- D5-xxx | The wide end frame's place line stands at 40 px, as a named row in the video tiers (R30) | Dustin approved the measure; 40 px is the frame's caption size; the description carries the line as text
- D5-xxx | The docket number, shown and not spoken, goes to the board as a question for Dustin (R31) | It meets WCAG 1.2.3 and misses 1.2.5, and each mend costs something he approved
- D5-xxx | One upright caption line breaks inside "American Community Survey", as a named exception (R32) | The name is 5.8 px wider than a line at 47 px, and a smaller caption would undo FE10-08
- D5-xxx | Rule 18.21's reader keeps its Full size and its two-word buttons in this chat (R33) | Its buttons hold their words on one line at 360 px, and its plate is narrower than the 816 px R22 needs
- D5-xxx | Chapters 16, 17, 18 and 20 to 24 took axe at 1440 and 390 px in the light theme alone | The guide's page has no dark theme; the code sets' dark stages are inside those chapters
- D5-xxx | axe's contrast findings under forced colors are set aside | The rule reads the page's own colors; the computed colors and the pictures show the system's pairs

## Not made

| Code | Source | Where | What is wrong | Suggested fix | Why not made | Status |
|---|---|---|---|---|---|---|
| AL2-1 | AL, the check, 19:13 UTC | The footer's five heads on every web and atlas page (`web-site.mjs`, the site's style) | The style sets the heads in capitals, and Chromium gives a screen reader the capitals ("OUR WORK", "THEME"). Some screen readers may spell a short head letter by letter | Type the heads as they should be read and draw the capitals another way, or drop the transform | An approved look on every page, named by no answer; four of the five heads stood so before this chat | Open, for the next pass on chapter 20 |
| AL2-2 | AL, the check, 19:13 UTC | The reader's pacing strip (`report-page.mjs`) | The strip's page numbers and the bar under the current pages are drawn in ink and measure 1 to 1 on a Charcoal stage. No built page draws the strip on dark; I saw it by setting the stage dark by script | Draw both in `currentColor`, so the strip follows its stage | `report-page.mjs` is on the list nobody touches in this chat | Open, for the chat that next edits the report renderer |

## Tested

**First turn (rulings).**

- Read whole, with `fe_find.py`: B01, B02, B03, B09, B10, B31, B38, FE6-10, FE6-12, FE6-18, FE6-21, FE10-05, FE10-06, FE10-07, FE10-08, FE10-09, FE10-13, FE10-16, FE10-18 and FE10-20; register rows AL1-1 and A1-EC-6 in the Deferred Fixes Register; the creative director's rulings on B02, B05 with B08, B09, B10 and B31 in `20261210_CD-Board-Review.md`.
- Read today's markup, with the styles, scripts and drawings stripped by my own script (`S/a2/AL/skel.py`), in nine exports: the home page, the article, the Act page, and the atlas home, reform R-23, loop index, loop R18, register D04 and How to read pages. From them: the footer's `nav` named "Site map" and its four groups; the bar's and the menu's theme switch; the pillar cell with no link; the tracker's hidden list; the Act card's link address; the Act page's two asks, its address in a paragraph and its heading `site-comment`; the atlas's question buttons, status line and answers; the Views button and list; the locator's hidden sentence; the loop index's two tables with no name.
- Read in the renderers: `site-parts.mjs` whole; `atlas-page.mjs` at the Views bar, the locator, the question script and the rules for `.wa-loc`, `.wa-hubs` and `.wa-answer`; `report-page.mjs` at the reader's markup and the pacing strip (to learn what the reader's script is given; I edit no renderer).
- Read chapter 18's code sets for the download, the copy button and the ID chip, and `c-24-report-reader.js` whole.
- Read the builder's sketch patch at the atlas answer's head.
- Fetched WCAG 2.2 from https://www.w3.org/TR/WCAG22/ today and took each quoted sentence from that file with my own script (`S/a2/AL/sc.py`): 1.1.1, 1.2.2, 1.3.1, 1.3.2, 1.4.1, 1.4.3, 1.4.4, 1.4.5, 1.4.10, 1.4.11, 2.1.1, 2.2.2, 2.3.3, 2.4.1, 2.4.3, 2.4.4, 2.4.5, 2.4.6, 2.4.11, 2.5.3, 2.5.5, 2.5.8, 3.2.2, 3.2.4 and 4.1.3.

- One headless Chromium, one tab, opened twice after the gate said "OK to open one" and closed each time (`S/a2/AL/t/run.cjs`, `chips.cjs`, results in `out.json` and `chips.json`):
  - Today's nine exports at 1,440 by 900 px: the Tab stops in the masthead, the atlas bar, `main` and the footer, counted from the markup as the browser lays it out (radios of one name as one stop; nothing hidden, inert or inside a closed part). I pressed no key.
  - A scratch page of my own with five pieces of ruled markup. The accessibility tree, read through the browser's own protocol: R1's legend with a heading inside gives a group named "Theme" and a level 2 heading "Theme"; R3's link is named "Explain" with the pillar line as its description; R15's link is named "Atlas home. This page sits in Wealth and Your household."; R23's button with the clipped inner span is named "Previous page". Boxes: R14's dense grid held five groups in one row with an answer open after the first, third and fifth group, and set the answer under its own group in one column. Hit points: R18's overlay on two chips 29 px apart let the lower chip take presses on the upper chip's drawn box.

**Second turn (the check).** All in headless Chromium through Playwright, one browser and one tab at a time, each opened after the gate said "OK to open one". Scripts and their results are in `S/a2/AL/c/`.

- **axe** (axe-core, the rules for WCAG 2.0, 2.1 and 2.2 at A and AA, and its best practices) on the home page, the article, the Act page, the About page, the six atlas pages, the working email and the video's transcript, each at 1440 by 900 and 390 by 844 px with the device set to light and to dark: 48 runs.
- **A keyboard walk** on the same pages and settings: Tab pressed from the top until focus left the page, with each stop's name, size, place, focus ring and whether anything covered it recorded (`chk_site.cjs`). At 390 px, the menu opened by keyboard, walked, and closed with Escape.
- **The Tab presses to the footer's switch** on each page at 1440 px, counted from that walk.
- **The rulings' own behaviors** on the home page, the Act page, the atlas home and the five atlas record pages (`chk_act.cjs`), and on the About page (`chk_about.cjs`): each line of the two tables under "What holds". Names, roles and descriptions were read from Chromium's accessibility tree.
- **A hit test of every link, button and `summary`** on those pages: a press at the centre and the corners of each must reach it.
- **Forced colors,** light and dark, at 1440 px on the home page, the atlas home, reform R-23 and the About page: computed colors read, and each picture looked at by eye.
- **Text size:** the home page with the root's text at 150 and 200 percent, for the tracker's mark.
- **320 px:** each built page for sideways scroll.
- **Print media** on the home page, the Act page and the About page: which parts show, which disclosures open, what follows an outside link.
- **The guide's page** (`chk_guide.cjs` and `chk_guide2.cjs` to `chk_guide4.cjs`): chapter 24's reader at 1440, 390 and 360 px, by keyboard, with axe on its figure; the same in forced colors, light and dark at 1440 px and dark at 390 px; Rule 18.21's reader at the three widths; the code set's dark stage, and chapter 24's reader with its stage set dark by script; the lever's and the hinge's players with reduced motion on and off, by comparing pictures of the stage at rest and at about 60 ms, 300 ms and 1.5 seconds after Play; the storyboard plate; the chapter 26 plate; and axe on chapters 16, 17, 18 and 20 to 24 whole, at 1440 px and at 390 px.
- **Read as files:** both WebVTT caption files (cues, lines, lengths, times); the transcript's words; the calendar file; the posted alts in the kit's plates for A33, A35, A36, A40 and A43; the Act page's words, for each fact of its intro; the two end frames, by eye.

## Not tested

**First turn.**

- Nothing built. This turn holds rulings alone; the check of the built pages, with axe and a keyboard walk, is my later turn.
- No picture of any page: I looked at no export by eye. What I say of today's pages comes from their markup, my count of Tab stops and the reviewers' own measures, which I did not repeat.
- The words a screen reader says in each ruling are what the markup should give by the HTML and ARIA mappings. I ran no screen reader.
- R1's heading inside a legend in Firefox, Safari or any screen reader. Chromium's tree is the one I read.
- R14's dense grid in the atlas's own page, with its real groups, widths and answers. The scratch page held boxes of one height.
- R18's test on the atlas's own pages. The scratch page proved the fault in the finding's rule; no atlas page has the overlay yet.
- R20's toolbar over a drawing this chat cannot edit: I have not tried the overlay.
- R25's figures: RL's F5 had not landed, so no caption figure is confirmed by me.
- The Tab stops by pressing Tab. The counts in R1 come from the layout of today's pages plus the new stops added by hand, so the built pages may differ by a few.
- Platform limits on alt text: I read none and state none.
- A browser's translation of the pages (R12): not run.

**Second turn.**

- **No screen reader, no voice control, no switch device and no real phone.** What a screen reader says is read from Chromium's accessibility tree. R28's reason, that Safari with VoiceOver drops a list's role with its marker, is known behavior that I did not run here.
- **No browser but Chromium.** Firefox and Safari were not opened.
- **The dark theme on the guide's own page.** It has none. Chapter 24's reader in dark is a probe with its stage's theme set by my script; the code set's dark stage is the built state I checked.
- **Chapters' axe in one theme.** The guide's page is light only. I ran chapters 16, 17, 18 and 20 to 24 at 1440 and 390 px. Chapters outside that list were not run in this turn, but for the chapter 26 plate.
- **The kit's plates inside the guide's page** were stale by the main session's word, so I judged every kit page from its export and did not compare a plate with its export.
- **Pictures of the exports** (the PNG files): I looked at the two video end frames and at my own captures. I did not look at the cards, the slides, the story, TikTok's photos, the LinkedIn document's pages or the thumbnail, and measured no contrast on them. Their alts I read as text.
- **The email and the transcript** beyond axe and a keyboard walk: no mail client, and no check of the transcript against the caption files word for word.
- **Print on paper.** I read which parts show under print media; I printed nothing and made no PDF. EW's notes say it read a PDF back.
- **The calendar file in a calendar.** I read it as text and opened it in no program.
- **A browser's translator** (R12), and **zoom to 400 percent**. The 320 px window stands in for the second.
- **The video.** None exists. R30 to R32 rest on the frames, the cue files and the script.
- **The chapters' findings against the start's page.** I placed each of axe's findings in chapters 16, 17, 18 and 21 on a labeled failure plate by its figure. I did not count them on the start's page; that part of my run stopped on a fault in my own script.
- **Rule 18.21's reader with its frame overflowing.** At 1440 px its page fits; I read the guard in its script and did not press it.
- **Focus rings by picture.** The walk reads each stop's ring from its computed style. I looked at a picture of a focused control only for the reader's toolbar and for the link in an open atlas answer.
