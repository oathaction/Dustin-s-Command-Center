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
- Second turn, the check of the built work, started 18:15 UTC. So far, on the exports and on `S/measure/guide.html`: axe finds nothing on the nine web and atlas pages at 1440 and 390 px in both themes; the keyboard walks hold. "The check" lands under its own heading before "Requests", with six more rulings (R28 to R33), 18:39 UTC.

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

## Requests

- **Main session, to decide or confirm:** R14, item 3 changes where an answer opens (under its own group) and asks EA for a dense grid from the desktop breakpoint. It serves the decision's own words, "a pressed question answers beside the reader", and it is more than the sketch drew. If you would keep the sketch's place, tell EA and me, and item 11's register row applies.
- **Main session, to decide or confirm:** R13, items 2 and 3 give the drawing an `h2` (ED's words) and move "Show every variable" beside it. Neither is in a finding; both follow from the new order.
- **Main session, to decide or confirm:** R1, item 6: no second skip link for the footer's switch. The creative director ruled for the footer on a count of 36 presses; my count puts the switch at stop 41 on the home page and stop 92 on the loop index. I hold the ruling for the reasons in the item. If you would rather shorten the walk, the one sound way is a second skip link after "Skip to the content", shown on focus, named "Skip to the theme choice", from 64em alone.
- **Main session, to decide or confirm:** R20's form for the thumbnails: the toolbar, or the smaller pointer-only form. Both pass. The toolbar is my ruling.
- **ED:** words for the drawing's `h2` (R13); the slot's label and each slot's sentence (R6); the lockmark's name on the About page (R6, item 4); the toolbar's name (R20); whether the atlas's name stays in English (R12, item 3); five words for the status line that say where the answer is, if you want them (R14, item 6).
- **RL:** R25 waits on F5 for every caption figure, and R7 on F9 for the calendar file's hour and zone.
- **DD:** R7, item 1 turns on whether "In short" is run in or on a line of its own; R15, item 4 on where the locator's sentence wraps under 48em.
- **EA and EW:** the questions in each ruling that end "tell me under Requests" come to me through your notes; the main session resumes me.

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

## Tested

- Read whole, with `fe_find.py`: B01, B02, B03, B09, B10, B31, B38, FE6-10, FE6-12, FE6-18, FE6-21, FE10-05, FE10-06, FE10-07, FE10-08, FE10-09, FE10-13, FE10-16, FE10-18 and FE10-20; register rows AL1-1 and A1-EC-6 in the Deferred Fixes Register; the creative director's rulings on B02, B05 with B08, B09, B10 and B31 in `20261210_CD-Board-Review.md`.
- Read today's markup, with the styles, scripts and drawings stripped by my own script (`S/a2/AL/skel.py`), in nine exports: the home page, the article, the Act page, and the atlas home, reform R-23, loop index, loop R18, register D04 and How to read pages. From them: the footer's `nav` named "Site map" and its four groups; the bar's and the menu's theme switch; the pillar cell with no link; the tracker's hidden list; the Act card's link address; the Act page's two asks, its address in a paragraph and its heading `site-comment`; the atlas's question buttons, status line and answers; the Views button and list; the locator's hidden sentence; the loop index's two tables with no name.
- Read in the renderers: `site-parts.mjs` whole; `atlas-page.mjs` at the Views bar, the locator, the question script and the rules for `.wa-loc`, `.wa-hubs` and `.wa-answer`; `report-page.mjs` at the reader's markup and the pacing strip (to learn what the reader's script is given; I edit no renderer).
- Read chapter 18's code sets for the download, the copy button and the ID chip, and `c-24-report-reader.js` whole.
- Read the builder's sketch patch at the atlas answer's head.
- Fetched WCAG 2.2 from https://www.w3.org/TR/WCAG22/ today and took each quoted sentence from that file with my own script (`S/a2/AL/sc.py`): 1.1.1, 1.2.2, 1.3.1, 1.3.2, 1.4.1, 1.4.3, 1.4.4, 1.4.5, 1.4.10, 1.4.11, 2.1.1, 2.2.2, 2.3.3, 2.4.1, 2.4.3, 2.4.4, 2.4.5, 2.4.6, 2.4.11, 2.5.3, 2.5.5, 2.5.8, 3.2.2, 3.2.4 and 4.1.3.

- One headless Chromium, one tab, opened twice after the gate said "OK to open one" and closed each time (`S/a2/AL/t/run.cjs`, `chips.cjs`, results in `out.json` and `chips.json`):
  - Today's nine exports at 1,440 by 900 px: the Tab stops in the masthead, the atlas bar, `main` and the footer, counted from the markup as the browser lays it out (radios of one name as one stop; nothing hidden, inert or inside a closed part). I pressed no key.
  - A scratch page of my own with five pieces of ruled markup. The accessibility tree, read through the browser's own protocol: R1's legend with a heading inside gives a group named "Theme" and a level 2 heading "Theme"; R3's link is named "Explain" with the pillar line as its description; R15's link is named "Atlas home. This page sits in Wealth and Your household."; R23's button with the clipped inner span is named "Previous page". Boxes: R14's dense grid held five groups in one row with an answer open after the first, third and fifth group, and set the answer under its own group in one column. Hit points: R18's overlay on two chips 29 px apart let the lower chip take presses on the upper chip's drawn box.

## Not tested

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
