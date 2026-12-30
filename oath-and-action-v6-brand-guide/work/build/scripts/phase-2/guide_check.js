// Rendered checks for an Oath & Action guide page built by guide_build.py (November 6, 2026, guide engineer).
// The chart checks stay in dataviz_check.js; this script holds the tests guide pages need, and ports the text, red,
// overflow, axe and focus checks so one run covers a guide page.
//
// Usage:
//   node work/build/scripts/phase-2/guide_check.js <page.html> [--quick] [--no-captures]
//   node work/build/scripts/phase-2/guide_check.js --self-test [--results out.json]   plants each fault in a demo build and proves
//                                                                the test catches it (results default to the Gate 2 board folder)
//
// Widths: 1440, 1024, 390 and 360 px (--quick: 1440 and 390). At every width it checks:
//   structure  exactly one h1; no skipped heading level; no heading inside a specimen but the one plate in HEADING_PLATES
//              (chapter 14's "Choose a chart", board 3's reply 8, whose headings join the order test); every h3 in a chapter
//              is a rule h3, one of the closers (Specifications, Related chapters, For builders), a group head in its group
//              block (.rule-group > h3.rg-head) or that plate's label (h3.plate-label); every rule h3 starts with
//              "Rule NN.n", NN is its chapter's number, and its rule block carries id="rule-NN-n" (map sections 4 and 5)
//   anchors    unique ids; every same-page link lands on an id; every Related chapters link lands on a chapter, and
//              every Related rules link (.rel-rules, board 3's reply 22) on a rule's block; V5 aliases
//              (#grid and the rest) sit inside their new chapter when that chapter is in the page
//   specimens  every plate stage named by its alt (15 characters or more) or described when interactive; no pending
//              specimen; every <img> has alt; every inline <svg> is named or hidden
//   text       nothing under 13 px; text contrast 4.5 to 1, or 3 to 1 for large text, from rendered colors
//   red        Rule 05.3: every Pillar Red mark under data-red; one working-red job at most outside specimens and inside
//              each specimen; no red on Prussian
//   writing    locked lines character for character wherever a fragment of one appears; pillars in order; no em dash
//              outside [data-allow-emdash] (DR-79)
//   page       no sideways scroll outside a scrolling frame; axe-core 4.10.2 (WCAG 2.2 AA tags); outside requests other
//              than Google Fonts; script errors; at 1440, a visible focus ring on the first 60 Tab stops
// Added in the stage A fix pass (November 6, 2026):
//   specimenLandmarks  no <nav>, <article>, <header>, <footer>, <main>, <aside>, named <section> or <form>, or
//                      landmark role inside a stage (AX-S8)
//   nameEntities       no accessible name (aria-label, alt, title, SVG title and desc, the text an aria-labelledby or
//                      aria-describedby points at) holds an entity such as "&amp;", and no visible text outside code
//                      shows "&amp;" (AX-M2, RP-M4)
//   typeScale          every font size inside a stage is one D2-254 allows: the phone floor up to 600 px wide, the desktop
//                      ceiling from 1,200 px, either between, plus each style's fluid size at the checked width for a
//                      stage with no width and the chart system's own sizes; a stage with data-scale also passes at
//                      size divided by its scale; check_exempt "scale" skips the stage (D2-254, C-M7)
//   codes              no decision code (DR-, D1-, D2-, G1-, T-, R9, R13, I6, I8, S5, S9) and none of "Master Brief",
//                      "Phase", "Gate", "gate" where it names the studio's gate, "Board 5" or any "Board N" or "board A" to "F", "stage A" to
//                      "stage C", "stage board", "the studio", "V5", "V4.2", "Atlas V7" in reader text, alt text and
//                      accessible names (D2-253; the case-free "gate" and the board and stage names from the apply pass)
// Added in the apply pass (November 7, 2026):
//   retiredWords       none of "Signal Grid" (D2-326), "Stage n of 9" or "nine stages" (the six-step tracker, DR-108)
//                      and "condensed width, proposed" (DR-115, D2-328) in reader text, alt text, accessible names or
//                      the document title, failure plates included
//   retiredClasses     no element carries a class the makers' grid specimens used for a retired grid job (the coded
//                      grid, its key and nine-stage sheet, grid states, the composer: DR-110), except inside a labeled
//                      failure plate, where chapter 08 shows one retired use on purpose
//   partOrder          every chapter sits under its own part's opener, and that opener links to it (D2-324)
//   ruleRefs           every rule a citation names ("Rule 05.2", "Rules 05.3 and 05.5", "Rules 08.4 to 08.8") exists
//                      when its chapter's rules are in the page, so an old chapter 08 number cannot hide (D2-325)
// Added in Apply 1 (December 10, 2026), read at every width (apply1Audit, findAudit):
//   checkMark          no check mark character in the page's text, since the embedded fonts hold none (FE13-03); the check
//                      of every correct label and every "Use instead" label is an empty span the shell draws as a mask
//   sizeSwitch         every True size / Fit to window switch is Rule 18.3's radio group: a fieldset whose legend names it
//                      and two radios whose name no other plate shares; a plate's head holds no pressed button (FE10-15)
//   skipSpecimen       a stage that holds more than 20 Tab stops as built carries "Skip this specimen", last in its plate's
//                      head, and the link lands on that plate's caption, which can take focus (FE10-21); a code plate
//                      counts as one specimen, its two live stages and its panels together
//   skipFailure        every "Skip to the failure case" link lands on a failure plate the page holds (FE6-13)
//   menuEarly          the menu's dialog stands straight after the masthead, with its short script after it, so Menu
//                      answers before the long script runs (FE6-07)
//   findRule           the guide's own search (B33): two copies with their own ids, one showing at a time, none still
//                      hidden once the script has run; a visible label, a field of type search described by its hint, a
//                      status region that is in the page and empty, a named list with no heading in it. Typed into: a
//                      rule's number brings a link to that rule and a count that matches the links; a word no rule holds
//                      brings the advice and no list; Escape empties the field and, in the menu, leaves the dialog open
//   loadingAid         at rest the root carries no oa-loading, no chapter carries oa-live and no chapter is skipped
//                      (content-visibility), so the page stands as a page with no aid (FE6-05 under ruling R5). Every
//                      context this script opens sets window.oaAid, so each check reads the page a reader gets, and each
//                      load waits for the aid's pass to end before it measures
//   colophonRow        the colophon holds the Editorial commitment row with the line word for word (FE13-01)
// Added in the apply pass's fix pass (November 7, 2026):
//   fitFloor           every plate whose True size / Fit to window switch shows is set to Fit to window, and its
//                      smallest rendered text (HTML text times the fit scale, SVG text at its drawn size) must stay at
//                      13 px or more; the switch is then set back (CA-M1). Plates with no switch showing are skipped.
//   illusOnce          a plate carries the Illustrative label once: never in both the piece and its caption (DR-97,
//                      CD-N1, CA-N11)
// Added in the Q1 to Q4 pass (November 8, 2026), both read at true size before fitFloor runs:
//   scrollHint         a plate frame says it scrolls only when it does: a frame that holds its stage whole shows no
//                      "Wider than this column" hint, no tab stop and no "Scroll sideways" name, and a frame that
//                      scrolls shows all three (CD-S9, AX-S3, AX-S12)
//   frameFit           no frame scrolls with sides over 32 px when 32 px sides would hold its stage whole, and a stage
//                      in a frame that does not scroll sits centered, within 1 px, at true size (CD-S9)
// A plate whose stage carries data-check-exempt="contrast size red locked" skips that test inside it; every exemption
// is listed in the results. Writes <page stem>-Guide-Check-Results.json beside the page, and one capture per section at
// 1440 and 390 px to captures/. Exit code 1 when any check fails.
// Added in the round 3 fix pass (November 10, 2026):
//   frameFit           also: from 80em, a chapter plate whose fixed stage scrolls though breaking out over the rail to the
//                      page's margin would hold it whole (CA-S13); and a frame that breaks out hides the rail while it
//                      covers it, so no rail link sits out of sight
//   textSpacing        also: at 1024 px, with text at 200 percent, the page does not scroll sideways (CA-S17, SC 1.4.4)
//   forcedWordmark     with forced colors on, dark and light, the masthead wordmark draws in one color (CA-S16)
//   nbHyphen           no U+2011 (the non-breaking hyphen) in the page's text, SVG text included, or in an alt, title,
//                      aria-label or other name: the page's fonts do not draw it and a search for "CL-001" misses it
//                      (D2-975); the build writes IDs with an ASCII hyphen inside <span class="nw">
//   iconTargets        also: a control that shows only after a reader types, such as a search field's Clear, is typed
//                      into view and held to 44 by 44 px (CA-M2). Runs last, so no other check sees the typed state
// Added in stage C, round 0 (November 10, 2026):
//   textSpacing        also: at 390 and 360 px, with text at 200 percent, the page does not scroll sideways and no
//                      masthead control leaves the screen (D2-1103, SC 1.4.4 and 1.4.10)
//   codeMatch          every code plate's panels, pasted as a builder would into a page that holds tokens.css, the brand's
//                      fonts and body { margin: 0; font: var(--oa-type-body) } and nothing else, draw pixel for pixel
//                      what the guide's live stage draws, in the light and the dark theme, at the stage's own width (DR-203)
//   openerFit          a chapter's opener figure sits in the chapter head, before the first rule, whole in its frame at
//                      true size (D2-965, D2-1134)
//   lightOnDark        with the device set to dark, the guide stays light: the root keeps data-oa-theme="light" and
//                      color-scheme "only light", and every element's colors, fills, strokes, borders, outlines, shadows
//                      and color scheme compute exactly as they do with the device set to light (DR-204, D2-1133)
// Added in promotion C (November 11, 2026):
//   fitSwitch          DR-179 and DR-209 as drawn: every <svg> that draws one of the 41 at 24 px (its box measured, so a
//                      size CSS sets counts too) pairs <use class="oa-at-1x"> of the 24 px fit with <use class="oa-at-2x">
//                      of its own master, and only the 41 switch; at 1x the fit shows alone at every width, and on a
//                      high-density screen the master shows alone (1440 px at 2x and 390 px at 3x, in their own runs);
//                      data-oa-res="fixed" marks a plate that shows one drawing on every screen. The list of 41 is read
//                      from the construction file, as guide_build.py and chapter 10's generator read it (B-3 too)
// Added in Apply 3b (December 29, 2026; B35, B30, C1):
//   fitSwitch          DR-499: a pillar icon's 48 px fit pairs with its own master as a 24 px fit does, at exactly 48 px.
//                      DR-466: on a high-density screen each shown master carries the line the shell's 2x rule sets,
//                      --oa-icon-line 4.3 at 24 px and 5.33 at 48 px, Market Power (CL-051) none, and its symbol in
//                      the sprite reads that property on every stroke, or the rule would set nothing
//   afterR             B26 (Spec 17b, ruling R15): the space after r. In a line of the title, section or figure style
//                      (Inter Tight at the style's tracking, read from computed styles) each r that a letter follows
//                      stands alone in a span whose one style is letter-spacing, the font's own kerning for the pair
//                      from work/build/app-kit/kern-after-r.json; a letter that kerns with r stands in its span before
//                      it, at the line's tracking plus that kerning. Each span: one letter, one attribute, display
//                      inline, no margin, no !important (a reader's own text spacing wins), neutral in a line of
//                      another style. No character reference is cut. The kit's spans inside its page frames are read
//                      for their markup and display. On the guide's own lines a heading's name, the copied text and
//                      a search give the words whole. A plate with data-check-exempt="after-r" and a run that is a
//                      date take no span
//   oneDrawing         R11 with R-A and DR-500's option a: a mark that carries more than one drawing shows exactly one.
//                      The masthead's home link holds three named drawings of the wordmark, the colophon's sign-off two
//                      of the lockmark, and each live stage of the copyable masthead three; at this run's width and
//                      scale the right one shows alone (a pixel master only at 1x; the display or smooth drawing on
//                      every other screen, but that a wordmark 16 px tall keeps its 16 px master under 2x), and the
//                      home link's name reads "Oath & Action" once. Under print media, at 1440 and 390 px, each mark's
//                      drawings are counted by their own display, since print hides the masthead: one, never a pixel master
// Added in stage C, round 1 (November 11, 2026), each described where it is defined below:
//   keyPath            every code set's keyboard path from its keys file, walked in both live stages at 1440 and 390 px
//   motionPlay         every moving specimen: still on load, Play, Pause and Reset, comes to rest, and under reduced motion
//                      the final frame at once
//   tokenTable         chapter 26's token table against tokens.json
// Added in Phase 3, round 5 (November 14, 2026), each once, at the first width:
//   selectionGuide     chapter 14's "Choose a chart" (s-14-selection-guide) against the plan file: every one of the plan's
//                      forms linked once, each link landing on its own rule's block, named by the form's name and its
//                      tier; every <use> on a symbol the page holds; every picture hidden; each question's list named by
//                      its question line, which is no link; every skip link landing on the next question's line or on
//                      group 1, the first of them the guide's first stop (R5-2, the accessibility lead's 1.5 and 1.13)
//   paletteSpec        chapter 14's palette specification (s-14-palette-spec): each swatch drawn in the value its table
//                      prints for that ground, and the release it names equal to tokens.json's (R5-3)
// Added in stage C, round 2 (November 11, 2026):
//   redTouchesPrussian no Pillar Red pixel within 2 px of a Prussian one in any stage at 1440 px, the live code stages in
//                      both themes included, as drawn and again after Send is pressed in every form (D2-1544)
//   builderBlock       each chapter's For builders closer offers the tokens.css download, says its block holds no themes
//                      and that the body takes no surface class, never offers the block as a route of its own, and its
//                      block holds no surface class or theme (call 6, PP-M1, PP-M2)
// Added for the Gate 2 preview (November 11, 2026), each described where it is defined below:
//   fontsLocal         a page that carries its fonts (<style id="oa-fonts">) asks no server for anything, fonts above all:
//                      with every outside request blocked, each family loads from its data URL and no @font-face names
//                      a server (D2-1697); the requests check then allows no outside host at all
//   startPage          the "Where to start" page sits between the contents and the first part, is linked from the cover,
//                      the contents, the rail and the menu, holds three routes of four to seven steps, every step link
//                      lands on an id in a rule, chapter or the appendix, a later step is never a link, every target is
//                      44 px tall; and each step, opened by Enter, moves focus to what it opens, whose way back returns
//                      focus to that step (D2-1698)
//   startFocus         from the page's heading, Tab visits every control of the page once, in reading order (the routes'
//                      line where it shows, then each route's steps in order), each with a 2 px ring, in view
// Added in Gate 2's fix pass (November 11, 2026):
//   failureLead        every failure plate's caption leads with "Fails Rule NN.N." (or "Fails Rules ...") in bold (CD-S2)
//   filesShip          no Files list names a studio path or a script: only file names that ship (DT-M1)
// Added in Phase 3's round 1 fix pass (November 12, 2026):
//   chartEdges         every chart kit drawing (figure.oac-fig svg.oac-svg, every one drawn first) and every chapter 14
//                      sketch (svg.oac-sketch) holds each shape it paints inside its own box, within 1.5 px: a drawing's
//                      overflow is visible, so a shape outside it paints over the figure's words (CD RM1, K-S2)
// Added in chat 11 (November 21, 2026, contract C4):
//   pageFrame          every application kit page frame ([data-oa-page-frame]) is a picture of a working page: an SVG named
//                      by an alt of 15 characters or more (role="img"), its page markup in one .oa-app-art that is inert,
//                      aria-hidden="true" and data-oa-picture, inside a stage that is a group, never an image stage. Inside
//                      such a frame alone, a page's own headings and landmarks are allowed (specimenHeadings,
//                      specimenLandmarks), and typeScale reads its words against the type tokens at the frame's own width
//                      (22:07 call) Inside a well-formed frame the page is a picture, as an image stage's is: the tests
//                      of live content (brokenLinks, overflow, fitSwitch, the glyph, control and title tests, stateWords,
//                      forcedGlyphs) leave it alone. The frame keeps its own tests: pageFrame, and its words read at the
//                      frame's own width (its scale divided out) for under13, contrast and typeScale, whose sizes there
//                      are D2-254's for the frame's width, its tokens and the chart sizes as they compute inside it. A
//                      frame whose page is not inert and hidden, or whose alt is short, fails pageFrame and is read live
// Added in chat 14 (December 1, 2026, QC13b-1 to QC13b-6 and the design director's DQ-1 to DQ-4):
//   overlayKeys        every plate's switch turned on once: each word of a keyed overlay (data-oa-keyed, numerals keyed to a
//                      live legend) draws at 13 px or more; an overlay drawn before the keys is counted, not failed
//                      Inside a well-formed page alone: a box marked data-oa-image draws a file the kit checks, so its words
//                      skip typeScale, under13 and contrast; words under data-oa-type="platform" (but not the kit's own
//                      data-kit-label) skip D2-254 and keep the floor and contrast; a frame with data-feed-w also passes a word
//                      whose size at the feed's width is a phone floor size; a fluid token counts only where the page
//                      restates it in cqi. stateWords counts no mark inside a frame's page; typeScale leaves a keyed numeral
//                      to overlayKeys
// Changed in chat 14b (December 2, 2026, the production review's PR-S2), so each narrowed test checks where its mark sits:
//   DQ-1  our own label "Illustrative" inside a platform box is ours, marked or not: it keeps D2-254 (typeScale)
//   DQ-3  imageMarks: a data-oa-image mark that names a file must name one in the exports manifest, and only such a mark
//         leaves its words to the kit's checks of that file; a bare mark's words keep the 13 px floor at their own size
//         (the size the file sets them, before the box's scale), and its HTML words the contrast test
//   DQ-4  typeScale leaves only a keyed numeral (digits alone) to overlayKeys; overlayKeys fails a keyed word that is not a
//         numeral, and an unkeyed overlay word outside chapters 16, 20 and 21 (EQ14-2 kept that allowance for them alone)
//   DQ-6  a tracker drawn in a frame's page is read against the frame's alt, and a shortfall is listed with statePictures;
//         "steps 2 and 3, the hearing and the committee vote, never happened" counts both steps (an aside between commas)
// Added in chat 10 (November 21, 2026, P4-5):
//   photoDrawn         every photograph request (<img data-oa-photo>, no src) draws the one copy of its photograph the
//                      page carries in <style id="oa-photos"> (its computed content is the image)
// Added in the fix pass after rounds 4 and 5 (November 16, 2026, call 11, DR-278 (b)):
//   specimenPicture    every image stage (role="img") holds its picture in one wrapper, [data-oa-picture] with
//                      aria-hidden="true", and nothing beside it, so a screen reader hears the stage once, by its alt;
//                      the wrapper holds no link, button, field or other tab stop. The text check (under13, contrast)
//                      still reads every word inside the wrapper: it skips aria-hidden text only where it is not a
//                      stage's own picture
const fs = require('fs');
const os = require('os');
const path = require('path');
const { execFileSync } = require('child_process');
const { chromium } = require('playwright');
// Chat 16 (D4-1364): every page load waits up to 180 s. The 15.4 MB page once took past Playwright's 30 s default to load
// in the key paths' fresh pages (17:00 UTC), and the check stopped; the wait changes no test
const NAV_TIMEOUT = 180000;
// Apply 1 (FE6-05 under ruling R5): the page turns its loading aid off for a browser a test tool drives, unless the tool
// sets window.oaAid first. This script sets it in every context, so it checks the page as a reader's browser gets it,
// and atRest waits, after each load, until the aid's pass has released every chapter. A page built before the aid, or a
// browser where the aid stays off, is at rest at once.
function withAid(browser) {
  const make = browser.newContext.bind(browser);
  browser.newContext = async (o) => { const ctx = await make(o); await ctx.addInitScript(() => { window.oaAid = 1; }); return ctx; };
  return browser;
}
async function atRest(page) {
  await page.waitForFunction(() => !document.documentElement.classList.contains('oa-loading'), null, { timeout: NAV_TIMEOUT });
}

const ROOT = path.resolve(__dirname, '../../../..');
const AXE_CANDIDATES = [process.env.AXE_PATH, path.join(ROOT, 'work/build/node_modules/axe-core/axe.min.js'),
  path.join(process.env.TMPDIR || os.tmpdir(), 'oa-axe/node_modules/axe-core/axe.min.js')].filter(Boolean);
const AXE = AXE_CANDIDATES.find((p) => fs.existsSync(p)) || null;
// chat 14b (PR-S2, DQ-3): every file the application kit exported, from its newest manifest, for a data-oa-image mark that
// names the file its box draws
const EXPORT_FILES = (() => {
  try {
    const d = path.join(ROOT, 'work/build/exports/phase-4');
    const m = fs.readdirSync(d).filter((f) => /^\d{8}_Phase-4-Exports-Manifest\.json$/.test(f)).sort().pop();
    return m ? [...new Set(JSON.parse(fs.readFileSync(path.join(d, m), 'utf8')).files.map((x) => x.file))] : [];
  } catch (e) { return []; }
})();
const ALLOWED_HOSTS = ['fonts.googleapis.com', 'fonts.gstatic.com'];
const RED = [230, 57, 70];
const PRUSSIAN = [31, 45, 90];
const LOCKED = [
  { name: 'tagline', full: 'A country that answers to its people.', frags: ['answers to its people', 'A country that answers'] },
  { name: 'mission', full: 'Help people understand and improve the rules that shape their lives.', frags: ['rules that shape their lives', 'understand and improve the rules'] },
  { name: 'reader promise', full: 'We explain how a decision is made and give you a practical way to take part.', frags: ['practical way to take part', 'how a decision is made and give'] },
  { name: 'editorial commitment', full: 'Clarity is our duty. Action is our promise.', frags: ['Clarity is our duty', 'Action is our promise'] },
];
const ALIASES = [['grid', 'lockmark'], ['topic-icons', 'symbols'], ['data', 'data-visualization'], ['motion', 'motion-and-states'],
  ['atlas-system', 'systems-graphics'], ['in-use', 'part-applications']];
const CLOSERS = ['Specifications', 'Related chapters', 'For builders'];
// Board 3, reply 8 (RP-14, A3): the one plate allowed headings: its label is an h3 and its question lines h4s. A heading
// in any other specimen still fails (specimenHeadings). guide_build.py holds the same plate (HEADING_PLATES).
// Chat 15b (AX-2, D4-1184): the report reader's words in s-24-opener carry the twenty pages' own outline, h3 to h5.
const HEADING_PLATES = ['s-14-selection-guide', 's-24-opener'];
// D2-254: fixed artboards up to 600 px take each style's phone floor; from 1,200 px its desktop ceiling.
const SCALE_FLOOR = [56, 44, 48, 26, 20, 24, 19, 17, 15, 14, 13];
const SCALE_CEIL = [110, 80, 104, 32, 24, 22, 19, 17, 15, 14, 13];
const TYPE_STYLES = ['title', 'section', 'h3', 'h4', 'quote', 'intro', 'body', 'body-small', 'ui', 'caption', 'label', 'data-label', 'figure', 'ask'];
const CHART_SIZES = ['--oa-chart-type-label', '--oa-chart-type-tick', '--oa-chart-type-note', '--oa-chart-type-phone-min', '--oa-chart-type-tile-code-phone',
  '--oa-chart-type-big', '--oa-chart-type-big-phone', '--oa-chart-type-eyebrow', '--oa-chart-type-title-size', '--oa-chart-type-title-phone-size', '--oa-chart-type-measure-size'];
// D2-253: words and codes that never reach a reader. Each entry: [pattern source, flags, what it is].
const CODE_PATTERNS = [
  ['\\b(?:DR|D1|D2|G1)-\\d+', 'g', 'decision code'],
  ['\\bT-\\d+\\b', 'g', 'decision code'],
  ['(?<![Ll]oop )\\b(?:R9|R13|I6|I8|S5|S9)\\b', 'g', 'decision code'],
  ['\\bMaster Brief\\b', 'g', 'internal document'],
  ['\\bPhase\\b', 'g', 'studio word'],
  // "Gate" with a capital always; "gate" where it names the studio's gate (the next gate, this gate, a gate report), not
  // a gate drawn in a symbol, such as R-42's parcel at a gate (round 2, November 10, 2026)
  ['\\bGates?\\b', 'g', 'studio word'],
  ['\\b(?:next|last|this|that|each|every|later|final|first|second|third|phase|stage|the)\\s+gates?\\b(?!\\s+(?:with|of|in|on|across|that|which)\\b)', 'gi', 'studio word'],
  ['\\bgates?\\s+(?:reports?|reviews?|approvals?|rules?|questions?|meetings?)\\b', 'gi', 'studio word'],
  ['\\b[Bb]oards?[\\s\\u00a0]+(?:\\d+|[A-F])\\b', 'g', 'studio word'],   // Board 6, board A; not "the board I serve on"
  ['\\b[Ss]tages?[\\s\\u00a0]+[A-C]\\b', 'g', 'studio word'],
  ['\\bstage board\\b', 'gi', 'studio word'],
  ['\\bthe studio\\b', 'gi', 'studio word'],
  ['\\bV5\\b', 'g', 'internal edition name'],
  ['\\bV4\\.2\\b', 'g', 'internal edition name'],
  ['\\bAtlas V7', 'g', 'internal document'],
];

// Apply pass (November 7, 2026). Words that left reader pages: [pattern source, flags, what it is].
const RETIRED_WORDS = [
  ['\\bSignal[\\s\\u00a0-]*Grid', 'gi', 'the name "Signal Grid" (D2-326: the drawing is the lockmark)'],
  ['\\bstages?[\\s\\u00a0]+(?:\\d+|one|two|three|four|five|six|seven|eight|nine)[\\s\\u00a0]+of[\\s\\u00a0]+(?:9|nine)\\b', 'gi', 'a nine-stage tracker (DR-108: six steps)'],
  ['\\b(?:nine|9)[\\s\\u00a0-]+stages?\\b', 'gi', 'a nine-stage tracker (DR-108: six steps)'],
  ['\\bcondensed[\\s\\u00a0]+width,?[\\s\\u00a0]+proposed\\b', 'gi', 'a condensed width proof (DR-115, D2-328)'],
];
// Class names the stage A grid specimens used for jobs DR-110 retires: the coded grid (oai-grid), its key (oai-lg), the
// nine-stage sheet and glossary (oai-st, oai-gl, oai-gl-d), the grid states (oai-pulse) and the composer (oai-comp,
// oai-compwrap). Read from stage_a_identity_lib.py and stage_a_identity_s08.py at commit 3130c5b.
const RETIRED_CLASSES = ['oai-grid', 'oai-lg', 'oai-st', 'oai-gl', 'oai-gl-d', 'oai-pulse', 'oai-comp', 'oai-compwrap'];

// ------------------------------------------------------------------------------------------------ in-page audit
function audit(page) {
  return page.evaluate(({ RED, PRUSSIAN, LOCKED, ALIASES, CLOSERS, HEADING_PLATES, SCALE_FLOOR, SCALE_CEIL, TYPE_STYLES, CHART_SIZES, CODE_PATTERNS, RETIRED_WORDS, RETIRED_CLASSES, EXPORT_FILES }) => {
    const parse = (c) => { const m = c && c.match(/rgba?\(([^)]+)\)/); if (!m) return null; const p = m[1].split(',').map(parseFloat); return { r: p[0], g: p[1], b: p[2], a: p.length > 3 ? p[3] : 1 }; };
    const lin = (v) => { v /= 255; return v <= 0.04045 ? v / 12.92 : Math.pow((v + 0.055) / 1.055, 2.4); };
    const lum = (c) => 0.2126 * lin(c.r) + 0.7152 * lin(c.g) + 0.0722 * lin(c.b);
    const ratio = (a, b) => { const x = lum(a), y = lum(b); return (Math.max(x, y) + 0.05) / (Math.min(x, y) + 0.05); };
    const near = (c, t, tol = 3) => c && c.a > 0.3 && Math.abs(c.r - t[0]) <= tol && Math.abs(c.g - t[1]) <= tol && Math.abs(c.b - t[2]) <= tol;
    const norm = (s) => (s || '').replace(/\s+/g, ' ').trim();
    const visible = (el) => {
      const r = el.getBoundingClientRect(); if (r.width === 0 && r.height === 0) return false;
      if (el.closest('dialog:not([open])')) return false;
      for (let e = el; e && e.nodeType === 1; e = e.parentElement) { const cs = getComputedStyle(e); if (cs.display === 'none' || cs.visibility === 'hidden' || parseFloat(cs.opacity) === 0) return false; }
      return !(el.closest('details:not([open])') && !el.closest('summary'));
    };
    const exempt = (el, kind) => !!el.closest(`[data-check-exempt~="${kind}"]`);
    const where = (el) => { const s = el.closest('[data-specimen]'); if (s) return 'specimen ' + s.getAttribute('data-specimen'); const r = el.closest('.rule[id], .closer[id], [data-track]'); return r ? '#' + r.id : (el.id ? '#' + el.id : el.tagName.toLowerCase()); };
    const out = {};

    // ---------------- structure
    // board 3, reply 8: a heading inside the one heading plate is a page heading, so it joins the order test
    const headingPlate = (h) => { const sp = h.closest('[data-specimen]'); return !!sp && HEADING_PLATES.includes(sp.getAttribute('data-specimen')); };
    // chat 11 (contract C4): inside an application kit page frame whose page is inert and hidden, as the kit writes it, a
    // page's own headings and landmarks never reach the guide's outline or landmark list, so they are allowed there alone
    // 22:07 call: the page an element sits in when that page is a well-formed frame's picture (inert, hidden, inside the
    // frame's named SVG), else null; a frame's own scale is its SVG's drawn width over its viewBox width
    const pageArt = (el) => { const art = el.closest('.oa-app-art'); const f = art && art.closest('[data-oa-page-frame]');
      return f && art.hasAttribute('inert') && art.getAttribute('aria-hidden') === 'true' && !!art.closest('svg[role="img"]') && f.contains(art) ? art : null; };
    const inPageFrame = (el) => !!pageArt(el);
    // chat 14 (DQ-3): inside a frame's page, a box marked data-oa-image draws a file the kit exports and checks at true size
    // (a card in a feed, a grid's cells, a chart still), so its words are the file's, not the guide's; (DQ-1) words under
    // data-oa-type="platform" are set in the platform's own sizes, read against the floor and contrast but not D2-254,
    // except the kit's own labels there (data-kit-label), which are ours. Neither mark counts outside a well-formed page
    const inImage = (el, art) => { const b = el.closest('[data-oa-image]'); return !!b && !!art && art.contains(b); };
    // chat 14b (PR-S2, DQ-3): a mark that names a file the kit exported (the manifest's) leaves its words to the kit's checks
    // of that file; a bare mark leaves them only D2-254 (the file's own sizes), not the floor or contrast
    const FILES = new Set(EXPORT_FILES || []);
    const namedImage = (el, art) => { const b = el.closest('[data-oa-image]'); return !!b && !!art && art.contains(b) && FILES.has(b.getAttribute('data-oa-image')); };
    // a word's own size in the file its box draws: an HTML word's computed size; an SVG word's by its own drawing's scale
    // (its svg's width attribute over its viewBox), before any transform the page sets around the file
    const ownSize = (el) => {
      let size = parseFloat(getComputedStyle(el).fontSize);
      if (el instanceof SVGElement) { const s = el.closest('svg'); const vb = s && s.viewBox && s.viewBox.baseVal; const w = s && s.width && s.width.baseVal ? s.width.baseVal.value : 0; if (vb && vb.width && w) size = size * w / vb.width; }
      return +size.toFixed(2);
    };
    // chat 14b (PR-S2, DQ-1): "Illustrative" is our own label wherever it sits, marked with data-kit-label or not
    const OUR_LABEL = /^[(\[]?\s*illustrative\s*[)\].]?$/i;
    const ownText = (el) => [...el.childNodes].filter((n) => n.nodeType === 3).map((n) => n.textContent).join(' ').trim();
    const platformType = (el, art) => { const b = el.closest('[data-oa-type="platform"]'); return !!b && !!art && art.contains(b) && !el.closest('[data-kit-label]') && !OUR_LABEL.test(ownText(el)); };
    const frameScale = new Map();
    const scaleOf = (art) => {
      if (!frameScale.has(art)) { const s = art.closest('svg'); const vb = s && s.viewBox && s.viewBox.baseVal; frameScale.set(art, vb && vb.width ? s.getBoundingClientRect().width / vb.width || 1 : 1); }
      return frameScale.get(art);
    };
    // a word's size where it is drawn: an SVG text by its own drawing's scale; inside a frame, at the frame's own width
    // (the frame's scale divided out), so a page's words keep the 13 px floor and D2-254 at the size its page sets them
    const drawnSize = (el, art) => {
      let size = parseFloat(getComputedStyle(el).fontSize);
      if (el instanceof SVGElement) {
        const s = el.closest('svg'); const vb = s && s.viewBox && s.viewBox.baseVal;
        if (vb && vb.width) size = size * s.getBoundingClientRect().width / vb.width / (art ? scaleOf(art) : 1);
      }
      return +size.toFixed(2);
    };
    const hs = [...document.querySelectorAll('h1,h2,h3,h4,h5,h6,[role="heading"]')]
      .filter((h) => !h.closest('dialog:not([open])') && !h.closest('[aria-hidden="true"]') && (!h.closest('[data-specimen]') || headingPlate(h)) && visible(h));
    const lvl = (h) => h.getAttribute('role') === 'heading' ? parseInt(h.getAttribute('aria-level') || '2', 10) : parseInt(h.tagName[1], 10);
    const st = { headings: hs.length, h1: hs.filter((h) => lvl(h) === 1).map((h) => norm(h.textContent)), skips: [], inSpecimen: [], badH3: [], ruleIds: [], ruleAnchors: [], rulesWithoutH3: [], rules: 0 };
    let prev = 0;
    hs.forEach((h, i) => {
      const l = lvl(h);
      if (i === 0 && l !== 1) st.skips.push({ text: norm(h.textContent).slice(0, 50), from: 0, to: l });
      else if (i > 0 && l > prev + 1) st.skips.push({ text: norm(h.textContent).slice(0, 50), from: prev, to: l });
      prev = l;
    });
    document.querySelectorAll('[data-specimen] :is(h1,h2,h3,h4,h5,h6,[role="heading"])').forEach((h) => { if (!headingPlate(h) && !inPageFrame(h)) st.inSpecimen.push({ specimen: h.closest('[data-specimen]').getAttribute('data-specimen'), text: norm(h.textContent).slice(0, 40) }); });
    document.querySelectorAll('section.chapter').forEach((sec) => {
      const num = sec.getAttribute('data-chapter');
      sec.querySelectorAll('h3').forEach((h) => {
        if (h.closest('[data-specimen]')) return;
        const t = norm(h.textContent);
        const m = t.match(/^Rule (\d{2})\.(\d{1,3})(?=\s|$)/);
        if (m) {
          st.rules++;
          if (m[1] !== num) st.ruleIds.push({ chapter: num, text: t.slice(0, 50), problem: `Rule ${m[1]}.${m[2]} sits in chapter ${num}` });
          const block = h.closest('[id^="rule-"]');
          const want = `rule-${m[1]}-${m[2]}`;
          if (!(h.id === want || (block && block.id === want))) st.ruleAnchors.push({ text: t.slice(0, 50), want, got: block ? block.id : (h.id || null) });
          return;
        }
        if (CLOSERS.includes(t)) {
          const c = h.closest('.closer[id]');
          if (!c) st.badH3.push({ chapter: num, text: t, problem: 'a closer h3 outside its closer block' });
          return;
        }
        // board 3, reply 8: a group head printed as a heading, in its own group block, and the heading plate's label
        if (h.matches('.rg-head') && h.parentElement && h.parentElement.matches('.rule-group[id]')) return;
        if (h.matches('.plate-label') && HEADING_PLATES.some((id) => h.closest('figure.plate') && h.closest('figure.plate').id === 'fig-' + id)) return;
        if (/^Rule\b/.test(t)) st.ruleIds.push({ chapter: num, text: t.slice(0, 50), problem: 'starts with "Rule" but not with an ID of the form NN.n' });
        else st.badH3.push({ chapter: num, text: t.slice(0, 50), problem: 'an h3 that is neither a rule (Rule NN.n) nor a closer' });
      });
      sec.querySelectorAll('.rule').forEach((r) => { const h = r.querySelector('h3'); if (!h || !/^Rule \d{2}\.\d{1,3}(?=\s|$)/.test(norm(h.textContent))) st.rulesWithoutH3.push(r.id || '(no id)'); });
    });
    out.structure = st;

    // ---------------- anchors
    const counts = new Map();
    document.querySelectorAll('[id]').forEach((el) => counts.set(el.id, (counts.get(el.id) || 0) + 1));
    const an = { ids: counts.size, duplicates: [...counts].filter(([, n]) => n > 1).map(([id, n]) => ({ id, n })).slice(0, 20), links: 0, broken: [], relatedLinks: 0, relatedBad: [], relatedRuleLinks: 0, relatedRuleBad: [], aliases: [] };
    an.inFrames = 0;
    document.querySelectorAll('a[href^="#"]').forEach((a) => {
      const href = a.getAttribute('href'); if (href === '#') return;
      // 22:07 call: a link inside a frame's inert, hidden page is part of a picture no reader can follow
      if (inPageFrame(a)) { an.inFrames++; return; }
      an.links++;
      if (!document.getElementById(decodeURIComponent(href.slice(1)))) an.broken.push({ href, text: norm(a.textContent).slice(0, 40), where: where(a) });
    });
    document.querySelectorAll('.rel-inline a, ul.related a').forEach((a) => {
      an.relatedLinks++;
      const t = document.getElementById(decodeURIComponent((a.getAttribute('href') || '').slice(1)));
      if (!t || !t.matches('section.chapter')) an.relatedBad.push({ href: a.getAttribute('href'), text: norm(a.textContent).slice(0, 40), where: where(a) });
    });
    // board 3, reply 22 (A15): a rule's Related rules link lands on the block of the rule its words name
    document.querySelectorAll('.rel-rules a').forEach((a) => {
      an.relatedRuleLinks++;
      const href = a.getAttribute('href') || '', t = document.getElementById(decodeURIComponent(href.slice(1)));
      const m = norm(a.textContent).match(/^Rule (\d{2})\.(\d{1,3})$/);
      if (!t || !t.matches('.rule') || !m || t.id !== `rule-${m[1]}-${m[2]}`) an.relatedRuleBad.push({ href, text: norm(a.textContent).slice(0, 40), where: where(a) });
    });
    for (const [alias, target] of ALIASES) {
      const t = document.getElementById(target); if (!t) continue;
      const al = document.getElementById(alias);
      if (!al || !t.contains(al)) an.aliases.push({ alias, target, problem: al ? 'outside its chapter' : 'missing' });
    }
    out.anchors = an;

    // ---------------- specimens and alt text
    const sp = { stages: 0, pending: [], noAlt: [], imgNoAlt: [], photoUndrawn: [], svgUnnamed: [], exemptions: [], pictures: 0, picturesHidden: 0, picturesOpen: 0, pictureOpen: [], pictureControl: [], pictureAltShort: [] };
    // call 11: the words a picture holds and an alt carries, by the build's test (guide_build.py, picture_words and alt_words)
    const picWordSet = (txt) => new Set((String(txt || '').toLowerCase().replace(/\u2011/g, '-').replace(/\u00a0/g, ' ').match(/[a-z0-9]+(?:[.,'\u2019][a-z0-9]+)*/g)) || []);
    const picShut = (el, root) => { for (let e = el; e && e !== root; e = e.parentElement) { const n = e.tagName.toLowerCase(); if (n === 'style' || n === 'script' || n === 'defs' || e.getAttribute('aria-hidden') === 'true' || e.hasAttribute('hidden')) return true; } return false; };
    // Apply 3b (B26, Spec 17b; the main session, December 30, 2026, after the four-width run of 00:19 UTC): the span after
    // r cuts a word's text into pieces for the drawing, never for a reader, so the words are read from a copy with each
    // kerning span put back as its letter: the guide's (one class, kr, kw or kc-) and the kit's (one style attribute with
    // letter-spacing alone), each holding one letter. Any other span still cuts a word, as before
    const picKern = (el) => el.attributes.length === 1 && !el.childElementCount && [...el.textContent].length === 1
      && (/^(?:k[rw]\d+|kw?c-[tsf]\d+)$/.test(el.getAttribute('class') || '') || /^letter-spacing:(?:0|-?[\d.]+em)$/.test(el.getAttribute('style') || ''));
    const picWords = (root0) => {
      const root = root0.cloneNode(true);
      root.querySelectorAll('span').forEach((x) => { if (picKern(x)) x.replaceWith(document.createTextNode(x.textContent)); });
      root.normalize();
      const out = new Set(); const w = document.createTreeWalker(root, NodeFilter.SHOW_TEXT);
      for (let n = w.nextNode(); n; n = w.nextNode()) if (n.parentElement && !picShut(n.parentElement, root)) picWordSet(n.textContent).forEach((x) => out.add(x));
      root.querySelectorAll('[aria-label]').forEach((el) => { if (!picShut(el, root)) picWordSet(el.getAttribute('aria-label')).forEach((x) => out.add(x)); });
      return out;
    };
    // call 11 (DR-278 (b)): what a hidden picture may not hold, since a keyboard would still reach it
    const PIC_CONTROL = 'a[href], button, input:not([type="hidden"]), select, textarea, summary, iframe, audio[controls], video[controls], [tabindex]:not([tabindex^="-"]), [contenteditable]:not([contenteditable="false"])';
    document.querySelectorAll('[data-specimen]').forEach((s) => {
      const id = s.getAttribute('data-specimen'); sp.stages++;
      if (s.hasAttribute('data-pending')) { sp.pending.push(id); return; }
      const ex = s.getAttribute('data-check-exempt'); if (ex) sp.exemptions.push({ specimen: id, skips: ex });
      const role = s.getAttribute('role');
      if (role === 'img') {
        const l = norm(s.getAttribute('aria-label')); if (l.length < 15) sp.noAlt.push({ specimen: id, label: l });
        // call 11 (DR-278 (b)): the stage's whole content is one hidden picture, so its words are heard once, as its alt
        sp.pictures++;
        // the main session's 18:27 ruling: a stage whose alt lacks a word keeps its words open (counted, not failed); a stage
        // the build hid holds its picture whole, hidden, with no control, and an alt that carries every word in it
        const kids = [...s.childNodes].filter((n) => n.nodeType === 1 || (n.nodeType === 3 && n.textContent.trim()));
        const wrap = s.querySelector(':scope > [data-oa-picture]');
        if (!wrap) { sp.picturesOpen++; return; }
        const pic = kids.length === 1 && kids[0] === wrap && wrap.getAttribute('aria-hidden') === 'true' ? wrap : null;
        if (!pic) sp.pictureOpen.push({ specimen: id, children: kids.length, hidden: wrap.getAttribute('aria-hidden') === 'true' });
        else {
          sp.picturesHidden++;
          const c = pic.querySelector(PIC_CONTROL); if (c) sp.pictureControl.push({ specimen: id, tag: c.tagName.toLowerCase(), text: (c.textContent || '').trim().slice(0, 40) });
          const lacks = [...picWords(pic)].filter((w) => !picWordSet(s.getAttribute('aria-label')).has(w));
          if (lacks.length) sp.pictureAltShort.push({ specimen: id, lacks: lacks.slice(0, 8) });
        }
      }
      else {
        // access S3 (Phase 3 round 1 fix pass): a stage that holds a kit figure is described by the figure's own alt, which
        // names its drawing, so the stage carries no description of its own
        const kitAlt = norm(((s.querySelector('figure.oac-fig .oac-alt') || {}).textContent) || '');
        // R4-3 (round 4): a card figure (HTML text, no drawing) is named once by its short alt, the cards' group label
        const card = s.querySelector('figure.oac-fig[data-oa-html] > .oac-art.oac-html[role="group"]');
        const cardAlt = norm((card && card.getAttribute('aria-label')) || '');
        const d = (s.getAttribute('aria-describedby') || '').split(/\s+/).map((x) => document.getElementById(x)).filter(Boolean).map((x) => norm(x.textContent)).join(' ');
        // AX S6 (round 2 fix pass): a sketch stage is a group whose drawings are images, each named by its own title, under
        // the figure's caption, the alt's first sentence; it needs no description of its own
        const sk = Array.from(s.querySelectorAll('svg.oac-sketch'));
        const fig = s.closest('figure');
        const cap = norm(((fig && fig.querySelector('figcaption')) || {}).textContent || '');
        const skNamed = sk.length > 0 && cap.length >= 15 && sk.every((v) => v.getAttribute('role') === 'img' && (norm(v.getAttribute('aria-label')) || v.getAttribute('aria-labelledby') || v.querySelector(':scope > title')));
        if (d.length < 15 && kitAlt.length < 15 && cardAlt.length < 15 && !skNamed) sp.noAlt.push({ specimen: id, label: d || cardAlt, role });
      }
    });
    document.querySelectorAll('img').forEach((im) => { if (!im.hasAttribute('alt')) sp.imgNoAlt.push({ src: (im.getAttribute('src') || '').slice(0, 60), where: where(im) }); });
    // chat 10 (P4-5, contract C1): a photograph request, <img data-oa-photo> with no src, draws the page's one copy of that
    // photograph through <style id="oa-photos">, so its computed content is the image; a name the page carries no copy of
    // draws nothing
    document.querySelectorAll('img[data-oa-photo]').forEach((im) => { if (!/^url\(/.test(getComputedStyle(im).content || '')) sp.photoUndrawn.push({ photo: im.getAttribute('data-oa-photo'), where: where(im) }); });
    document.querySelectorAll('svg').forEach((s) => {
      if (s.parentElement && s.parentElement.closest('svg')) return;
      const anc = s.parentElement && s.parentElement.closest('[role="img"], [aria-hidden="true"]');
      if (anc) return;
      if (s.getAttribute('aria-hidden') === 'true') return;
      const r = s.getBoundingClientRect(); if (r.width === 0 && r.height === 0 && !s.querySelector('use, path, rect, circle, text')) return;   // a sprite of symbols
      const named = (s.getAttribute('role') === 'img' || s.getAttribute('role') === 'graphics-document') && (norm(s.getAttribute('aria-label')) || s.getAttribute('aria-labelledby') || s.querySelector(':scope > title'));
      if (!named) sp.svgUnnamed.push({ where: where(s), cls: String(s.className && s.className.baseVal || '').slice(0, 30) });
    });
    // AX-S8: a stage holds no landmark or article, so the page's landmark list stays the page's own
    sp.landmarks = [];
    const LANDMARK = 'nav, article, header, footer, main, aside, section[aria-label], section[aria-labelledby], form[aria-label], form[aria-labelledby], '
      + ['banner', 'complementary', 'contentinfo', 'form', 'main', 'navigation', 'region', 'search', 'article', 'feed'].map((r) => `[role~="${r}"]`).join(', ');
    document.querySelectorAll('[data-specimen]').forEach((s) => {
      s.querySelectorAll(LANDMARK).forEach((el) => !inPageFrame(el) && sp.landmarks.push({ specimen: s.getAttribute('data-specimen'), element: el.tagName.toLowerCase() + (el.getAttribute('role') ? `[role=${el.getAttribute('role')}]` : '') }));
    });
    out.specimens = sp;
    // chat 11 (contract C4): each page frame as the kit writes it
    sp.pageFrames = 0; sp.pageFrameBad = [];
    document.querySelectorAll('[data-oa-page-frame]').forEach((f) => {
      sp.pageFrames++;
      const svg = f.querySelector(':scope > svg.oa-app-scale'), art = svg && svg.querySelector('foreignObject > .oa-app-art');
      const stage = f.closest('[data-specimen]');
      const why = [];
      if (!stage) why.push('outside a specimen');
      else if (stage.getAttribute('role') === 'img') why.push('inside an image stage (set "readable": true)');
      if (!svg || svg.getAttribute('role') !== 'img' || norm(svg.getAttribute('aria-label')).length < 15) why.push('its picture is not named by an alt of 15 characters or more');
      // PR-S6 (d), chat 12: one page to a frame; a second .oa-app-art would be skipped by the live tests and the text check
      if (svg && svg.querySelectorAll('.oa-app-art').length > 1) why.push(`${svg.querySelectorAll('.oa-app-art').length} pages (.oa-app-art) in one frame`);
      if (!art) why.push('no .oa-app-art inside its foreignObject');
      else {
        if (!art.hasAttribute('inert')) why.push('its page is not inert');
        if (art.getAttribute('aria-hidden') !== 'true') why.push('its page is not hidden from the accessibility tree');
        if (!art.hasAttribute('data-oa-picture')) why.push('its page lacks data-oa-picture, so the text check would skip it');
      }
      if (why.length) sp.pageFrameBad.push({ frame: f.getAttribute('data-oa-page-frame'), specimen: stage && stage.getAttribute('data-specimen'), why });
    });
    // PR-M1 (chat 12): a kit style in the head serves the frames' pages only. Each of its rules is matched against the page;
    // a rule that reaches an element outside every frame's page (.oa-app-art) is a fault, as the share card's .sh rule once
    // drew chapters 14 and 15's shaded pills (rect.pl.sh) 1200 by 630 px. The frames' own wrapper style ("plate") is exempt.
    sp.kitReach = [];
    const kitSelectors = (list, acc) => { for (const r of list) { if (r.selectorText !== undefined) acc.push(r.selectorText); else if (r.cssRules) kitSelectors(r.cssRules, acc); } return acc; };
    document.querySelectorAll('head style[data-oa-app-kit]').forEach((st) => {
      const kind = st.getAttribute('data-oa-app-kit');
      if (kind === 'plate' || !st.sheet) return;
      for (const sel of kitSelectors(st.sheet.cssRules, [])) {
        let hits = [];
        try { hits = document.querySelectorAll(sel.replace(/::[a-z-]+(\([^)]*\))?|:(before|after|first-line|first-letter)\b/gi, '')); } catch (e) { continue; }
        // a frame's page, and the kit's own hidden sprites (their symbols draw only inside frames), are where kit rules belong
        const el = [...hits].find((x) => !x.closest('.oa-app-art') && !x.closest('svg[data-oa-app-kit]'));
        if (el) {
          const home = el.closest('[data-specimen]');
          sp.kitReach.push({ style: kind, selector: sel.slice(0, 140), element: el.tagName.toLowerCase() + (el.getAttribute('class') ? '.' + el.getAttribute('class').trim().split(/\s+/).join('.') : ''),
            specimen: home ? home.getAttribute('data-specimen') : null });
        }
      }
    });

    // ---------------- accessible names: no entity text (AX-M2, RP-M4)
    const ENT = /&(?:[a-z][a-z0-9]{1,31}|#\d+|#x[0-9a-f]+);/i;
    const nm = [];
    const NAME_ATTRS = ['aria-label', 'alt', 'title', 'aria-description', 'aria-roledescription', 'placeholder'];
    document.querySelectorAll(NAME_ATTRS.map((a) => `[${a}]`).join(',')).forEach((el) => {
      for (const a of NAME_ATTRS) { const v = el.getAttribute(a); if (v && ENT.test(v)) nm.push({ attribute: a, value: norm(v).slice(0, 60), where: where(el) }); }
    });
    document.querySelectorAll('svg title, svg desc').forEach((t) => { if (ENT.test(t.textContent)) nm.push({ attribute: t.tagName, value: norm(t.textContent).slice(0, 60), where: where(t) }); });
    document.querySelectorAll('[aria-labelledby], [aria-describedby]').forEach((el) => {
      for (const a of ['aria-labelledby', 'aria-describedby']) {
        const v = (el.getAttribute(a) || '').split(/\s+/).map((x) => document.getElementById(x)).filter(Boolean).map((x) => x.textContent).join(' ');
        if (ENT.test(v)) nm.push({ attribute: a, value: norm(v).slice(0, 60), where: where(el) });
      }
    });
    {
      const tw = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
      for (let n = tw.nextNode(); n; n = tw.nextNode()) {
        const p = n.parentElement; if (!p || p.closest('script,style,code,pre')) continue;
        if (n.textContent.includes('&amp;')) nm.push({ attribute: 'text', value: norm(n.textContent).slice(0, 60), where: where(p) });
      }
    }
    out.names = { entities: nm.slice(0, 30), count: nm.length };

    // ---------------- type scale inside specimens (D2-254)
    const probe = document.createElement('span'); probe.textContent = 'x'; probe.style.position = 'absolute'; probe.style.visibility = 'hidden';
    document.body.append(probe);
    const fluid = TYPE_STYLES.map((st) => { probe.style.font = `var(--oa-type-${st})`; return parseFloat(getComputedStyle(probe).fontSize); }).filter((x) => x > 0);
    const chart = CHART_SIZES.map((v) => { probe.style.font = ''; probe.style.fontSize = `var(${v})`; return parseFloat(getComputedStyle(probe).fontSize); }).filter((x) => x > 0);
    probe.remove();
    const ts = { stages: 0, exempt: 0, off: [], fluid: [...new Set(fluid.map((x) => +x.toFixed(2)))] };
    document.querySelectorAll('[data-specimen]:not([data-pending])').forEach((stage) => {
      const id = stage.getAttribute('data-specimen');
      if (stage.matches('[data-check-exempt~="scale"]')) { ts.exempt++; return; }
      ts.stages++;
      const w = parseFloat(stage.getAttribute('data-width')) || null;
      const sc = parseFloat(stage.getAttribute('data-scale')) || 1;
      let allowed = w === null ? [...SCALE_FLOOR, ...SCALE_CEIL, ...fluid] : w <= 600 ? SCALE_FLOOR : w >= 1200 ? SCALE_CEIL : [...SCALE_FLOOR, ...SCALE_CEIL];
      allowed = allowed.concat(chart);
      const ok = (size) => allowed.some((a) => Math.abs(size - a) <= 0.3 || (sc !== 1 && Math.abs(size / sc - a) <= 0.3 / sc));
      // chat 11 (contract C4): a page frame's words take the type tokens as they compute at the frame's own width, read by
      // a probe inside the frame's page (its fluid sizes are restated there in cqi)
      const frameSizes = new Map();
      const sizesIn = (art) => {
        if (!frameSizes.has(art)) {
          const host = art.firstElementChild || art;
          const pr = document.createElement('span'); pr.textContent = 'x'; pr.style.position = 'absolute'; pr.style.visibility = 'hidden';
          (host.firstElementChild || host).append(pr);
          // chat 14: a fluid token (one that follows the window, in vw) counts inside a page only where the page restates it in
          // cqi (lib.fluid_cqi(), the web renderers); elsewhere it computes at the guide's window, not the frame's width
          const rootTok = getComputedStyle(document.documentElement), prTok = getComputedStyle(pr);
          frameSizes.set(art, TYPE_STYLES.map((st) => { const v = `--oa-type-${st}-font-size`;
            if (/vw/.test(rootTok.getPropertyValue(v)) && !/cqi/.test(prTok.getPropertyValue(v))) return 0;
            pr.style.fontSize = `var(${v})`; return parseFloat(getComputedStyle(pr).fontSize); })
            .concat(CHART_SIZES.map((v) => { pr.style.fontSize = `var(${v})`; return parseFloat(getComputedStyle(pr).fontSize); })).filter((x) => x > 0));
          pr.remove();
        }
        return frameSizes.get(art);
      };
      // 22:07 call: a frame's words read at the frame's own width against D2-254 for that width (the phone floor up to
      // 600 px, the desktop ceiling from 1,200, either between), its tokens and the chart sizes as they compute inside it
      // chat 14 (DQ-2): a card made for a phone's feed (data-feed-w) also passes where its word, drawn at the feed's width,
      // is one of D2-254's phone floor sizes (36 px on a 1,080 px card is 13 px at a 390 px feed)
      const frameOk = (art, size) => {
        const fr = art.closest('[data-oa-page-frame]');
        const fw = parseFloat(fr.getAttribute('data-w')) || null, feed = parseFloat(fr.getAttribute('data-feed-w')) || null;
        const base = fw === null || (fw > 600 && fw < 1200) ? [...SCALE_FLOOR, ...SCALE_CEIL] : fw <= 600 ? SCALE_FLOOR : SCALE_CEIL;
        return base.concat(chart, sizesIn(art)).some((a) => Math.abs(size - a) <= 0.3)
          || (!!feed && !!fw && SCALE_FLOOR.some((a) => Math.abs(size * feed / fw - a) <= 0.3));
      };
      // Apply 2 (B23, DR-466; Rule 23.2's row "Figure: the card's largest type, 106 to 240 px, on one line"): a one-figure
      // card's figure is sized by its measured width, so it sits on no D2-254 size. Allowed, and nothing wider: the card's own
      // figure paragraph as the kit writes it (p.sp-fig.sp-fig--fit inside .sp, with its 1 before a point in span.sp-fig-1),
      // in the page of a 1,080 px card frame, at a whole px size from 106 to 240, on one line. Any other word of a card, a
      // figure outside the range or on two lines, and the same paragraph in any other frame are read as before
      const cardFigure = (el, art, size) => {
        const fig = el.closest('p.sp-fig.sp-fig--fit');
        if (!fig || !art || !(el === fig || (el.matches('span.sp-fig-1') && el.parentElement === fig)) || !fig.closest('.sp') || !art.contains(fig)) return false;
        const fr = art.closest('[data-oa-page-frame]');
        if (!fr || parseFloat(fr.getAttribute('data-w')) !== 1080) return false;
        const own = parseFloat(getComputedStyle(fig).fontSize);
        return size === own && Number.isInteger(own) && own >= 106 && own <= 240 && fig.getBoundingClientRect().height / scaleOf(art) <= own * 1.5;
      };
      // Apply 2 (B07, DR-466; the design director's Spec 7.1; the main session's ruling of December 10, 2026): the step on
      // the upright end frame sets at 72 px of the 1,080 by 1,920 px frame, which is 38.4 px on the frame's 576 by 1,024 px
      // layout and sits on no D2-254 size. Allowed, and nothing wider: that one paragraph as the kit writes it
      // (p.vf38-q[data-vf21-part="step"]) in the page of a video frame 576 by 1,024 px, at 38.4 px, on four lines or fewer.
      // The same step at another size or on a fifth line, another part of the frame at that size, and the step in a frame
      // of another shape are read as before
      // Apply 3b (B26, Spec 17b): the kit's span after r inside that paragraph (one style attribute with letter-spacing
      // alone, one letter) is the step's own type, read with its paragraph
      const stepKern = (x) => x.tagName === 'SPAN' && x.attributes.length === 1 && !x.childElementCount && [...x.textContent].length === 1 && /^letter-spacing:(?:0|-?[\d.]+em)$/.test(x.getAttribute('style') || '');
      const endStep = (el0, art, size) => {
        const el = stepKern(el0) && el0.parentElement ? el0.parentElement : el0;
        if (!art || !el.matches('p.vf38-q[data-vf21-part="step"]')) return false;
        const fr = art.closest('[data-oa-page-frame]');
        if (!fr || fr.getAttribute('data-oa-app-type') !== 'video-frame' || parseFloat(fr.getAttribute('data-w')) !== 576 || parseFloat(fr.getAttribute('data-h')) !== 1024) return false;
        const lh = parseFloat(getComputedStyle(el).lineHeight) || size * 1.2;
        return Math.abs(size - 38.4) <= 0.05 && el.getBoundingClientRect().height / scaleOf(art) <= lh * 4.3;
      };
      const offHere = new Map();
      stage.querySelectorAll('*').forEach((el) => {
        if (['SCRIPT', 'STYLE', 'TITLE', 'DESC', 'DEFS', 'OPTION'].includes(el.tagName.toUpperCase()) || el.closest('title,desc,defs,.vh')) return;
        const own = [...el.childNodes].filter((n) => n.nodeType === 3 && n.textContent.trim()).map((n) => n.textContent.trim()).join(' ');
        if (!own || !visible(el)) return;
        const r = el.getBoundingClientRect(); if (r.width <= 1 && r.height <= 1) return;
        // chat 14 (DQ-4): a keyed overlay's numeral is drawn at the frame's scale, so its size follows the window; the overlay
        // keys test holds it to the 13 px floor instead
        // chat 14b (PR-S2): a numeral alone; a keyed word is read as any word is
        if (el.closest('.oa-app-safe [data-oa-keyed]') && /^\d+$/.test(own.trim())) return;
        const fart = pageArt(el);
        if (fart && (inImage(el, fart) || platformType(el, fart))) return;   // chat 14, DQ-1 and DQ-3
        const size = drawnSize(el, fart);
        if (cardFigure(el, fart, size) || endStep(el, fart, size)) return;
        if (fart ? !frameOk(fart, size) : !ok(size)) { const k = +size.toFixed(2); if (!offHere.has(k)) offHere.set(k, own.slice(0, 40)); }
      });
      if (offHere.size) ts.off.push({ specimen: id, width: w, scale: sc === 1 ? undefined : sc, sizes: [...offHere.keys()], sample: [...offHere.values()][0] });
    });
    out.typeScale = ts;

    // ---------------- D2-253: no codes or studio words in reader text, alt text or accessible names
    const codeRes = CODE_PATTERNS.map(([src, flags, kind]) => [new RegExp(src, flags), kind]);
    const hits = [];
    // lead: text read just before this node in the same block, so a typed chip reads whole ("Loop " + "R13"; the
    // systems designer's request, round 1); a match counts only where it ends inside the node itself
    const scan = (txt, w, how, lead) => {
      lead = lead || '';
      const all = lead + txt;
      for (const [re, kind] of codeRes) { re.lastIndex = 0; let m; while ((m = re.exec(all))) { if (m.index + m[0].length <= lead.length) continue; hits.push({ found: m[0], kind, how, where: w, text: norm(all.slice(Math.max(0, m.index - 30), m.index + m[0].length + 30)) }); } }
    };
    {
      const tw = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
      const BLOCK = 'p,li,td,th,dt,dd,figcaption,caption,h1,h2,h3,h4,h5,h6,summary,label,button,div,section,figure,blockquote';
      let lastBlock = null, tail = '';
      for (let n = tw.nextNode(); n; n = tw.nextNode()) {
        const p = n.parentElement; if (!p || p.closest('script,style')) continue;
        const blk = p.closest(BLOCK);
        if (blk !== lastBlock) { lastBlock = blk; tail = ''; }
        scan(n.textContent, where(p), 'text', tail);
        tail = (tail + n.textContent).slice(-24);
      }
    }
    scan(document.title, 'document title', 'title');
    document.querySelectorAll(NAME_ATTRS.map((a) => `[${a}]`).join(',')).forEach((el) => { for (const a of NAME_ATTRS) { const v = el.getAttribute(a); if (v) scan(v, where(el), a); } });
    out.codes = { hits: hits.slice(0, 40), count: hits.length, where: [...new Set(hits.map((h) => h.where))] };

    // ---------------- apply pass: retired words, retired grid classes, parts, cross-references
    {
      const res = RETIRED_WORDS.map(([src, flags, kind]) => [new RegExp(src, flags), kind]);
      const rh = [];
      const rscan = (txt, w, how) => {
        for (const [re, kind] of res) { re.lastIndex = 0; let m; while ((m = re.exec(txt))) rh.push({ found: m[0], kind, how, where: w, text: norm(txt.slice(Math.max(0, m.index - 30), m.index + m[0].length + 30)) }); }
      };
      const tw = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
      for (let n = tw.nextNode(); n; n = tw.nextNode()) { const p = n.parentElement; if (!p || p.closest('script,style')) continue; rscan(n.textContent, where(p), 'text'); }
      rscan(document.title, 'document title', 'title');
      document.querySelectorAll(NAME_ATTRS.map((a) => `[${a}]`).join(',')).forEach((el) => { for (const a of NAME_ATTRS) { const v = el.getAttribute(a); if (v) rscan(v, where(el), a); } });
      out.retiredWords = { hits: rh.slice(0, 40), count: rh.length, where: [...new Set(rh.map((h) => h.where))] };

      const rc = { hits: [], exempt: [] };
      document.querySelectorAll(RETIRED_CLASSES.map((c) => '.' + c).join(',')).forEach((el) => {
        const cls = RETIRED_CLASSES.filter((c) => el.classList.contains(c));
        const item = { classes: cls, element: el.tagName.toLowerCase(), where: where(el) };
        if (el.closest('.plate--failure')) rc.exempt.push(item); else rc.hits.push(item);
      });
      out.retiredClasses = { hits: rc.hits.slice(0, 30), count: rc.hits.length, where: [...new Set(rc.hits.map((h) => h.where))], exemptInFailurePlates: [...new Set(rc.exempt.map((h) => h.where))] };

      const po = [];
      let opener = null;
      document.querySelectorAll('main > section').forEach((sec) => {
        if (sec.matches('section.part')) { opener = sec; return; }
        if (!sec.matches('section.chapter')) return;
        const part = sec.getAttribute('data-part'), num = sec.getAttribute('data-chapter');
        if (!opener || opener.getAttribute('data-part') !== part) po.push({ chapter: num, part, under: opener ? opener.getAttribute('data-part') : null, problem: 'sits under another part\'s opener' });
        else if (!opener.querySelector(`.part-list a[href="#${sec.id}"]`)) po.push({ chapter: num, part, problem: 'its part opener does not link to it' });
      });
      out.partOrder = po;

      // rules held, by chapter, where a chapter's rules are in the page (a placeholder holds none and is skipped)
      const held = new Map();
      document.querySelectorAll('section.chapter[data-chapter]').forEach((sec) => {
        const ids = [...sec.querySelectorAll('.rule[id^="rule-"]')].map((r) => r.id);
        // round 1: a chapter built over several rounds names the numbers its plan file fixes for later rounds
        // (data-oa-planned, from the plan file through phase3_ch14_build.py); a citation of one is planned, printed
        // unlinked until its round builds it, and a number outside the plan still fails
        const planned = (sec.getAttribute('data-oa-planned') || '').split(/\s+/).filter(Boolean).map((x) => 'rule-' + x.replace('.', '-'));
        if (ids.length) held.set(sec.getAttribute('data-chapter'), new Set(ids.concat(planned)));
      });
      const XREF = /\bRules?(?:\s|\u00a0)+\d{2}\.\d{1,3}\b(?:\s*(?:,|and|or|to|through)\s*\d{2}\.\d{1,3}\b)*/g;
      const refs = []; const seen = new Set();
      const cite = (txt, w, how) => {
        XREF.lastIndex = 0; let m;
        while ((m = XREF.exec(txt))) {
          const toks = [...m[0].matchAll(/(\d{2})\.(\d{1,3})|\b(to|through)\b/g)];
          let prev = null, rng = false; const got = [];
          for (const t of toks) {
            if (t[3]) { rng = true; continue; }
            const cur = [t[1], parseInt(t[2], 10)];
            if (rng && prev && prev[0] === cur[0] && cur[1] > prev[1]) for (let k = prev[1] + 1; k < cur[1]; k++) got.push([cur[0], k]);
            got.push(cur); prev = cur; rng = false;
          }
          for (const [ch, k] of got) {
            if (!held.has(ch) || held.get(ch).has(`rule-${ch}-${k}`)) continue;
            const key = `${ch}.${k}|${w}`; if (seen.has(key)) continue; seen.add(key);
            refs.push({ rule: `${ch}.${k}`, how, where: w, text: norm(m[0]) });
          }
        }
      };
      document.querySelectorAll('p, li, dd, dt, td, th, figcaption, caption, h2, h3, h4, label, legend, blockquote, span').forEach((el) => {
        if (el.closest('script,style')) return;
        const t = norm(el.textContent); if (t.includes('Rule')) cite(t, where(el), 'text');
      });
      document.querySelectorAll(NAME_ATTRS.map((a) => `[${a}]`).join(',')).forEach((el) => { for (const a of NAME_ATTRS) { const v = el.getAttribute(a); if (v && v.includes('Rule')) cite(norm(v), where(el), a); } });
      out.ruleRefs = refs.slice(0, 30);
      out.ruleRefCount = refs.length;

      // DR-97, CD-N1: one Illustrative label per plate, at the head of the piece or, for a piece that shows none, in
      // the caption; never both
      out.illusTwice = [...document.querySelectorAll('figure.plate')].filter((f) => {
        const st = f.querySelector('.plate-stage'), cap = f.querySelector('.plate-cap');
        return st && cap && st.querySelector('.illus') && cap.querySelector('.illus');
      }).map((f) => (f.querySelector('[data-specimen]') || f).getAttribute('data-specimen') || f.id);
    }

    // ---------------- text size and contrast
    // k: a frame's own scale (22:07 call), so the 8 px floor for a shape behind a word is read at the frame's own width
    const svgUnder = (el, k = 1) => {
      if (!(el instanceof SVGElement)) return null;
      const bb = el.getBoundingClientRect(); const cx = bb.x + bb.width / 2, cy = bb.y + bb.height / 2;
      for (let node = el; node && !(node instanceof SVGSVGElement); node = node.parentElement) {
        for (let sib = node.previousElementSibling; sib; sib = sib.previousElementSibling) {
          const shapes = [sib, ...sib.querySelectorAll('circle,rect,polygon,path,ellipse')].filter((s) => ['circle', 'rect', 'polygon', 'path', 'ellipse'].includes(s.tagName)).reverse();
          for (const sh of shapes) { const f = parse(getComputedStyle(sh).fill); if (!f || f.a < 0.5 || getComputedStyle(sh).fill === 'none') continue; const b = sh.getBoundingClientRect(); if (b.width < 8 * k || b.height < 8 * k) continue; if (cx >= b.x && cx <= b.right && cy >= b.y && cy <= b.bottom) return f; }
        }
      }
      return null;
    };
    const bgOf = (el, k = 1) => { const u = svgUnder(el, k); if (u) return u; for (let e = el; e && e.nodeType === 1; e = e.parentElement) { if (!(e instanceof SVGElement)) { const c = parse(getComputedStyle(e).backgroundColor); if (c && c.a > 0.5) return c; } } return parse(getComputedStyle(document.body).backgroundColor) || { r: 255, g: 255, b: 255, a: 1 }; };
    const all = [...document.querySelectorAll('body *')].filter((el) => !['SCRIPT', 'STYLE', 'TITLE', 'DESC', 'DEFS', 'NOSCRIPT'].includes(el.tagName.toUpperCase()) && !el.closest('title,desc,defs'));
    const tx = { texts: 0, inPictures: 0, inFrames: 0, minSize: 99, under13: [], lowContrast: [], skipped: 0 };
    for (const el of all) {
      const own = [...el.childNodes].filter((n) => n.nodeType === 3 && n.textContent.trim()).map((n) => n.textContent.trim()).join(' ');
      // call 11 (AX-S6): an image stage's own hidden picture is still read here, so its words keep the 13 px floor and the
      // contrast bar; any other aria-hidden text is skipped, as before
      if (!own || !visible(el) || (el.closest('[aria-hidden="true"]:not([data-oa-picture])') && !(el instanceof SVGElement))) continue;
      // 22:07 call: a word inside a frame's page is read at the frame's own width, as its page sets it
      const cs = getComputedStyle(el); const art = pageArt(el); const size = drawnSize(el, art);
      if (art && namedImage(el, art)) { tx.skipped++; continue; }   // chat 14 (DQ-3): an image's words are the file's
      const isSvg = el instanceof SVGElement;
      const fg = parse(isSvg ? cs.fill : cs.color); if (!fg) continue;
      tx.texts++; if (el.closest('[data-oa-picture]')) tx.inPictures++; if (art) tx.inFrames++;
      // chat 14b (PR-S2, DQ-3): inside a bare image mark, a word keeps the floor at the size the file sets it
      const fsize = art && inImage(el, art) ? ownSize(el) : size;
      if (!exempt(el, 'size')) { tx.minSize = Math.min(tx.minSize, fsize); if (fsize < 12.95) tx.under13.push({ text: own.slice(0, 40), size: fsize, where: where(el), ...(fsize !== size ? { drawn: size, image: true } : {}) }); } else tx.skipped++;
      // a bare mark's SVG words (a chart drawn at a fraction of its size) keep their skip: the ground under them is a shape
      // too small on screen to read here, and the chart kit checks each label on its own ground
      if (!exempt(el, 'contrast') && !(isSvg && art && inImage(el, art))) {
        const cr = ratio(fg, bgOf(el, art ? scaleOf(art) : 1)); const large = fsize >= 24 || (fsize >= 18.66 && parseInt(cs.fontWeight, 10) >= 700);
        if (cr < (large ? 3 : 4.5) - 0.005) tx.lowContrast.push({ text: own.slice(0, 50), size, ratio: +cr.toFixed(2), where: where(el) });
      }
    }
    tx.under13 = tx.under13.slice(0, 20); tx.lowContrast = tx.lowContrast.slice(0, 20);
    out.text = tx;
    // chat 14b (PR-S2, DQ-3): a mark that names a file names one the kit exported
    out.imageMarks = [...document.querySelectorAll('[data-oa-image]')].filter((b) => { const v = b.getAttribute('data-oa-image'); return v && !FILES.has(v); })
      .map((b) => ({ file: b.getAttribute('data-oa-image').slice(0, 80), where: where(b) })).slice(0, 20);

    // ---------------- overlay keys with every switch on (chat 14, DQ-4)
    // A plate's overlay shows only when a reader turns its switch on, so the text check above meets it only where the switch
    // starts on. Here every switch is turned on, each overlay word is read where it is drawn, and the switches go back. A
    // keyed overlay (data-oa-keyed: numerals on the drawing, the words in a live legend) must draw each numeral at 13 px or
    // more; the words of an overlay drawn before the keys are listed, not failed (CL12b-1 stays open for chapter 16)
    {
      const ov = { switches: 0, labels: 0, under13: [], unkeyed: 0, unkeyedUnder13: 0, keyedWords: [], unkeyedOutside: [] };
      // chat 14b (PR-S2, DQ-4): the chapter a specimen belongs to, from its id (s-16-...); EQ14-2's allowance for unkeyed
      // overlays holds in chapters 16, 20 and 21 alone
      const chapterOf = (el) => { const s = el.closest('[data-specimen]'); const m = s && /^s-(\d+)-/.exec(s.getAttribute('data-specimen') || ''); return m ? +m[1] : null; };
      const sws = [...document.querySelectorAll('.oa-app-switch input[type="checkbox"]')];
      const was = sws.map((i) => i.checked); sws.forEach((i) => { i.checked = true; }); ov.switches = sws.length;
      for (const t of document.querySelectorAll('.oa-app-safe text')) {
        if (!norm(t.textContent) || !visible(t) || exempt(t, 'size')) continue;
        const sv = t.closest('svg'); const vb = sv && sv.viewBox && sv.viewBox.baseVal; if (!vb || !vb.width) continue;
        const size = +(parseFloat(getComputedStyle(t).fontSize) * sv.getBoundingClientRect().width / vb.width).toFixed(2);
        if (t.closest('[data-oa-keyed]')) { ov.labels++; if (size < 12.95) ov.under13.push({ text: norm(t.textContent).slice(0, 40), size, where: where(t) });
          if (!/^\d+$/.test(norm(t.textContent))) ov.keyedWords.push({ text: norm(t.textContent).slice(0, 40), size, where: where(t) }); }
        else { ov.unkeyed++; if (size < 12.95) ov.unkeyedUnder13++; if (![16, 20, 21].includes(chapterOf(t))) ov.unkeyedOutside.push({ text: norm(t.textContent).slice(0, 40), size, where: where(t) }); }
      }
      sws.forEach((i, n) => { i.checked = was[n]; });
      ov.count = ov.under13.length; ov.under13 = ov.under13.slice(0, 20); ov.keyedWords = ov.keyedWords.slice(0, 20); ov.unkeyedOutside = ov.unkeyedOutside.slice(0, 20);
      out.overlayKeys = ov;
    }

    // ---------------- overflow
    const vw = document.documentElement.clientWidth;
    const ov = { scrollWidth: document.documentElement.scrollWidth, clientWidth: vw, overflowing: [] };
    for (const el of all) {
      if (!visible(el)) continue;
      const box = el.closest('[data-plate-scroll], [role="region"][tabindex]'); if (box && box !== el) continue;
      if (inPageFrame(el)) continue;   // 22:07 call: a frame's page lies inside its picture; the frame itself is measured
      if (el.closest('.skip')) continue;
      const r = el.getBoundingClientRect(); if (r.right > vw + 0.5) ov.overflowing.push({ tag: el.tagName, cls: String(el.className && el.className.baseVal !== undefined ? el.className.baseVal : el.className).slice(0, 40), right: Math.round(r.right), where: where(el) });
    }
    ov.overflowing = ov.overflowing.slice(0, 15);
    out.overflow = ov;

    // ---------------- Rule 05.3
    const red = { marks: 0, unmarked: [], pageJobs: [], specimenJobs: [], onPrussian: [] };
    const pageJobs = new Set(); const specJobs = new Map();
    for (const el of all) {
      if (!visible(el)) continue;
      const cs = getComputedStyle(el); const isSvg = el instanceof SVGElement;
      const hasOwnText = [...el.childNodes].some((n) => n.nodeType === 3 && n.textContent.trim());
      const cands = [];
      if (isSvg) { if (cs.fill !== 'none') cands.push(parse(cs.fill)); if (cs.stroke !== 'none' && parseFloat(cs.strokeWidth) > 0) cands.push(parse(cs.stroke)); }
      else {
        if (hasOwnText) cands.push(parse(cs.color));
        cands.push(parse(cs.backgroundColor));
        ['Top', 'Right', 'Bottom', 'Left'].forEach((s) => { if (parseFloat(cs['border' + s + 'Width']) > 0) cands.push(parse(cs['border' + s + 'Color'])); });
      }
      if (!cands.some((c) => near(c, RED))) continue;
      if (isSvg && ['svg', 'g'].includes(el.tagName)) continue;
      red.marks++;
      if (exempt(el, 'red')) continue;
      const tag = el.closest('[data-red]');
      if (!tag) { red.unmarked.push({ tag: el.tagName, cls: String(el.className && el.className.baseVal !== undefined ? el.className.baseVal : el.className).slice(0, 30), text: (el.textContent || '').trim().slice(0, 30), where: where(el) }); continue; }
      const stage = el.closest('[data-specimen]');
      if (tag.getAttribute('data-red') === 'working') {
        const job = tag.getAttribute('data-red-job') || '(no job named)';
        if (stage) { const k = stage.getAttribute('data-specimen'); if (!specJobs.has(k)) specJobs.set(k, new Set()); specJobs.get(k).add(job); }
        else pageJobs.add(job);
      }
      // the ground behind a red fill or border is the parent's; behind red text it is the element's own
      const behind = (!isSvg && (near(parse(cs.backgroundColor), RED) || !hasOwnText) && el.parentElement) ? bgOf(el.parentElement) : bgOf(el);
      if (near(behind, PRUSSIAN, 4)) red.onPrussian.push({ tag: el.tagName, where: where(el) });
    }
    red.pageJobs = [...pageJobs];
    red.specimenJobs = [...specJobs].filter(([, s]) => s.size > 1).map(([k, s]) => ({ specimen: k, jobs: [...s] }));
    red.unmarked = red.unmarked.slice(0, 20);
    out.red = red;

    // ---------------- writing: locked lines and em dashes
    const walker = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT, { acceptNode: (n) => {
      const p = n.parentElement; if (!p || p.closest('script,style,title,desc')) return NodeFilter.FILTER_REJECT;
      return NodeFilter.FILTER_ACCEPT; } });
    let text = ''; const dashes = [];
    for (let n = walker.nextNode(); n; n = walker.nextNode()) {
      const p = n.parentElement;
      if (n.textContent.includes('—') && !p.closest('[data-allow-emdash]')) dashes.push({ text: norm(n.textContent).slice(0, 60), where: where(p) });
      if (!p.closest('[data-check-exempt~="locked"]')) text += n.textContent;
    }
    document.querySelectorAll('[aria-label], [alt]').forEach((el) => {
      const v = (el.getAttribute('aria-label') || '') + ' ' + (el.getAttribute('alt') || '');
      if (v.includes('—') && !el.closest('[data-allow-emdash]')) dashes.push({ text: norm(v).slice(0, 60), where: where(el), attribute: true });
    });
    text = norm(text);
    const wr = { emDashes: dashes.slice(0, 20), locked: [], nearMisses: [], pillarOrder: [] };
    for (const L of LOCKED) {
      let found = 0;
      for (const f of L.frags) {
        const off = L.full.indexOf(f);
        for (let i = text.indexOf(f); i !== -1; i = text.indexOf(f, i + 1)) {
          const span = text.slice(Math.max(0, i - off), Math.max(0, i - off) + L.full.length);
          if (span === L.full) found++;
          else wr.nearMisses.push({ line: L.name, found: text.slice(Math.max(0, i - off - 10), i - off + L.full.length + 10) });
        }
      }
      wr.locked.push({ line: L.name, exact: found });
    }
    const seq = /\b(Explain|Track|Connect|Act)\b(?:\s*(?:→|,|, then|then|and|->)\s*\b(Explain|Track|Connect|Act)\b){3}/g;
    for (let m; (m = seq.exec(text));) {
      const words = m[0].match(/Explain|Track|Connect|Act/g);
      if (words.join(' ') !== 'Explain Track Connect Act') wr.pillarOrder.push(m[0]);
    }
    wr.nearMisses = wr.nearMisses.slice(0, 20);
    out.writing = wr;
    out.height = document.documentElement.scrollHeight;
    out.fonts = [...new Set([...document.fonts].filter((f) => f.status === 'loaded').map((f) => f.family.replace(/"/g, '')))];
    return out;
  }, { RED, PRUSSIAN, LOCKED, ALIASES, CLOSERS, HEADING_PLATES, SCALE_FLOOR, SCALE_CEIL, TYPE_STYLES, CHART_SIZES, CODE_PATTERNS, RETIRED_WORDS, RETIRED_CLASSES, EXPORT_FILES });
}

function failuresFrom(a, width) {
  const f = [];
  const add = (key, msg) => f.push({ key, msg: `${width}: ${msg}` });
  const s = a.structure;
  if (s.h1.length !== 1) add('h1', `${s.h1.length} h1 headings (${s.h1.map((t) => JSON.stringify(t.slice(0, 40))).join(', ')}); the page has exactly one`);
  if (s.skips.length) add('headingOrder', `${s.skips.length} skipped heading level(s), first: ${JSON.stringify(s.skips[0])}`);
  if (s.inSpecimen.length) add('specimenHeadings', `${s.inSpecimen.length} heading(s) inside specimens, first: ${JSON.stringify(s.inSpecimen[0])}`);
  if (s.badH3.length) add('chapterH3', `${s.badH3.length} chapter h3(s) that are neither rules nor closers, first: ${JSON.stringify(s.badH3[0])}`);
  if (s.ruleIds.length) add('ruleIds', `${s.ruleIds.length} rule h3(s) with a bad Rule ID, first: ${JSON.stringify(s.ruleIds[0])}`);
  if (s.ruleAnchors.length) add('ruleAnchors', `${s.ruleAnchors.length} rule h3(s) without their #rule-NN-n anchor, first: ${JSON.stringify(s.ruleAnchors[0])}`);
  if (s.rulesWithoutH3.length) add('ruleIds', `${s.rulesWithoutH3.length} rule block(s) without a Rule NN.n h3: ${s.rulesWithoutH3.slice(0, 5).join(', ')}`);
  const an = a.anchors;
  if (an.duplicates.length) add('duplicateIds', `${an.duplicates.length} duplicate id(s), first: ${JSON.stringify(an.duplicates[0])}`);
  if (an.broken.length) add('brokenLinks', `${an.broken.length} same-page link(s) to no id, first: ${JSON.stringify(an.broken[0])}`);
  if (an.relatedBad.length) add('relatedLinks', `${an.relatedBad.length} Related chapters link(s) that do not land on a chapter, first: ${JSON.stringify(an.relatedBad[0])}`);
  if (an.relatedRuleBad.length) add('relatedRules', `${an.relatedRuleBad.length} Related rules link(s) that do not land on the rule they name, first: ${JSON.stringify(an.relatedRuleBad[0])}`);
  if (an.aliases.length) add('aliases', `V5 alias problem(s): ${JSON.stringify(an.aliases)}`);
  const sp = a.specimens;
  if (sp.pending.length) add('pendingSpecimens', `${sp.pending.length} specimen file(s) missing: ${sp.pending.slice(0, 6).join(', ')}`);
  if (sp.noAlt.length) add('specimenAlt', `${sp.noAlt.length} specimen(s) without alt text, first: ${JSON.stringify(sp.noAlt[0])}`);
  if (sp.imgNoAlt.length) add('imgAlt', `${sp.imgNoAlt.length} <img> without alt, first: ${JSON.stringify(sp.imgNoAlt[0])}`);
  if (sp.photoUndrawn.length) add('photoDrawn', `${sp.photoUndrawn.length} photograph request(s) draw no photograph (no copy in <style id="oa-photos">), first: ${JSON.stringify(sp.photoUndrawn[0])}`);
  if (sp.pictureOpen.length) add('specimenPicture', `${sp.pictureOpen.length} of ${sp.picturesHidden + sp.pictureOpen.length} hidden picture(s) that do not hold their stage whole, hidden (DR-278 (b)): ${sp.pictureOpen.slice(0, 8).map((x) => x.specimen).join(', ')}; first: ${JSON.stringify(sp.pictureOpen[0])}`);
  if (sp.pictureAltShort.length) add('specimenPicture', `${sp.pictureAltShort.length} image stage(s) hidden behind an alt that lacks a word their picture holds, so a screen reader never hears it: ${sp.pictureAltShort.slice(0, 8).map((x) => x.specimen).join(', ')}; first: ${JSON.stringify(sp.pictureAltShort[0])}`);
  if (sp.pictureControl.length) add('specimenPicture', `${sp.pictureControl.length} image stage(s) whose hidden picture holds a control a keyboard still reaches: ${sp.pictureControl.slice(0, 8).map((x) => x.specimen).join(', ')}; first: ${JSON.stringify(sp.pictureControl[0])}`);
  if (sp.svgUnnamed.length) add('svgNames', `${sp.svgUnnamed.length} inline SVG(s) neither named nor hidden, first: ${JSON.stringify(sp.svgUnnamed[0])}`);
  if (sp.kitReach && sp.kitReach.length) add('kitReach', `${sp.kitReach.length} rule(s) of the application kit's head styles reach an element outside every frame's page (PR-M1), first: ${JSON.stringify(sp.kitReach[0])}`);
  if (sp.pageFrameBad && sp.pageFrameBad.length) add('pageFrame', `${sp.pageFrameBad.length} of ${sp.pageFrames} application kit page frame(s) not as the kit writes them (contract C4), first: ${JSON.stringify(sp.pageFrameBad[0])}`);
  if (sp.landmarks.length) add('specimenLandmarks', `${sp.landmarks.length} landmark or article element(s) inside stages, in ${[...new Set(sp.landmarks.map((x) => x.specimen))].join(', ')}; first: ${JSON.stringify(sp.landmarks[0])}`);
  if (a.names.count) add('nameEntities', `${a.names.count} accessible name(s) or text(s) holding an entity, first: ${JSON.stringify(a.names.entities[0])}`);
  if (a.typeScale.off.length) add('typeScale', `${a.typeScale.off.length} specimen(s) with type off the D2-254 sizes: ${a.typeScale.off.map((x) => `${x.specimen} (${x.sizes.join(', ')} px)`).join('; ')}`);
  if (a.retiredWords.count) add('retiredWords', `${a.retiredWords.count} retired word(s) in reader text or names, in ${a.retiredWords.where.slice(0, 25).join(', ')}${a.retiredWords.where.length > 25 ? ' and more' : ''}; first: ${JSON.stringify(a.retiredWords.hits[0])}`);
  if (a.retiredClasses.count) add('retiredClasses', `${a.retiredClasses.count} element(s) with a retired grid class outside a failure plate, in ${a.retiredClasses.where.slice(0, 25).join(', ')}; first: ${JSON.stringify(a.retiredClasses.hits[0])}`);
  if (a.partOrder.length) add('partOrder', `${a.partOrder.length} chapter(s) out of their part, first: ${JSON.stringify(a.partOrder[0])}`);
  if (a.ruleRefCount) add('ruleRefs', `${a.ruleRefCount} citation(s) of a rule the page does not hold, first: ${JSON.stringify(a.ruleRefs[0])}`);
  if (a.frames) {
    const fr = a.frames, ids = (xs) => xs.slice(0, 12).map((x) => x.specimen).join(', ');
    if (fr.hintNoScroll.length) add('scrollHint', `${fr.hintNoScroll.length} frame(s) that hold their stage whole but show a scroll hint, tab stop or "Scroll sideways" name: ${ids(fr.hintNoScroll)}; first: ${JSON.stringify(fr.hintNoScroll[0])}`);
    if (fr.scrollNoHint.length) add('scrollHint', `${fr.scrollNoHint.length} frame(s) that scroll without their hint, tab stop and name: ${ids(fr.scrollNoHint)}; first: ${JSON.stringify(fr.scrollNoHint[0])}`);
    if (fr.couldFit.length) add('frameFit', `${fr.couldFit.length} frame(s) that scroll though ${fr.snugPx} px sides would hold the stage whole: ${ids(fr.couldFit)}; first: ${JSON.stringify(fr.couldFit[0])}`);
    if (fr.offCenter.length) add('frameFit', `${fr.offCenter.length} stage(s) in a frame that does not scroll, off center or not at true size: ${ids(fr.offCenter)}; first: ${JSON.stringify(fr.offCenter[0])}`);
    if (fr.couldBreakOut && fr.couldBreakOut.length) add('frameFit', `${fr.couldBreakOut.length} chapter frame(s) that scroll though breaking out over the rail would hold the stage whole (CA-S13): ${ids(fr.couldBreakOut)}; first: ${JSON.stringify(fr.couldBreakOut[0])}`);
    const hid = (fr.breakout || []).filter((x) => x.overlaps && x.railShown);
    if (hid.length) add('frameFit', `${hid.length} frame(s) that break out over the rail while the rail still shows, so its links sit under the frame (CA-S13): ${ids(hid)}`);
  }
  if (a.illusTwice.length) add('illusOnce', `${a.illusTwice.length} plate(s) with the Illustrative label in both the piece and its caption: ${a.illusTwice.slice(0, 12).join(', ')}`);
  if (a.codes.count) add('codes', `${a.codes.count} decision code(s) or studio word(s) in reader text, in ${a.codes.where.slice(0, 25).join(', ')}${a.codes.where.length > 25 ? ' and more' : ''}; first: ${JSON.stringify(a.codes.hits[0])}`);
  if (a.text.under13.length) add('under13', `${a.text.under13.length} text item(s) under 13 px, first: ${JSON.stringify(a.text.under13[0])}`);
  if (a.overlayKeys && a.overlayKeys.count) add('overlayKeys', `${a.overlayKeys.count} overlay key(s) drawn under 13 px with the plate's switch on (DQ-4), first: ${JSON.stringify(a.overlayKeys.under13[0])}`);
  if (a.overlayKeys && a.overlayKeys.keyedWords && a.overlayKeys.keyedWords.length) add('overlayKeys', `${a.overlayKeys.keyedWords.length} keyed overlay word(s) that are not a numeral (DQ-4 keys numerals alone), first: ${JSON.stringify(a.overlayKeys.keyedWords[0])}`);
  if (a.overlayKeys && a.overlayKeys.unkeyedOutside && a.overlayKeys.unkeyedOutside.length) add('overlayKeys', `${a.overlayKeys.unkeyedOutside.length} unkeyed overlay word(s) outside chapters 16, 20 and 21 (EQ14-2), first: ${JSON.stringify(a.overlayKeys.unkeyedOutside[0])}`);
  if (a.imageMarks && a.imageMarks.length) add('imageMarks', `${a.imageMarks.length} data-oa-image mark(s) naming a file the exports manifest does not hold (DQ-3), first: ${JSON.stringify(a.imageMarks[0])}`);
  if (a.text.lowContrast.length) add('contrast', `${a.text.lowContrast.length} text item(s) under contrast, first: ${JSON.stringify(a.text.lowContrast[0])}`);
  if (a.overflow.scrollWidth > a.overflow.clientWidth + 1) add('overflow', `sideways scroll (${a.overflow.scrollWidth} > ${a.overflow.clientWidth}), first: ${JSON.stringify(a.overflow.overflowing[0] || null)}`);
  const r = a.red;
  if (r.unmarked.length) add('redUnmarked', `${r.unmarked.length} Pillar Red mark(s) without data-red, first: ${JSON.stringify(r.unmarked[0])}`);
  if (r.pageJobs.length > 1) add('redJobs', `${r.pageJobs.length} working-red jobs outside specimens (${r.pageJobs.join(', ')})`);
  if (r.specimenJobs.length) add('redJobsSpecimen', `specimen(s) with more than one working-red job: ${JSON.stringify(r.specimenJobs)}`);
  if (r.onPrussian.length) add('redOnPrussian', `${r.onPrussian.length} red mark(s) on Prussian, first: ${JSON.stringify(r.onPrussian[0])}`);
  const w = a.writing;
  if (w.emDashes.length) add('emDash', `${w.emDashes.length} em dash(es) outside data-allow-emdash, first: ${JSON.stringify(w.emDashes[0])}`);
  if (w.nearMisses.length) add('lockedLines', `${w.nearMisses.length} near miss(es) of a locked line, first: ${JSON.stringify(w.nearMisses[0])}`);
  if (w.pillarOrder.length) add('pillarOrder', `pillars out of order: ${JSON.stringify(w.pillarOrder.slice(0, 3))}`);
  return f;
}

// CD-S9 (Q1 to Q4 pass): read every plate frame at true size. A frame scrolls when its content runs more than 1 px past
// it, the shell's own threshold. The narrow side is the --oa-space-400 token (32 px at the default text size). A plate
// set to Fit to window, or a pending one, is skipped; the page opens every plate at true size.
// K-S2 (Phase 3, round 1 fix pass): every kit drawing and sketch keeps its shapes inside its box. Kit figures draw as they
// near the screen, so the check draws them all first.
async function chartEdges(page) {
  await page.evaluate(() => window.OAChart && OAChart.draw_all && OAChart.draw_all()).catch(() => {});
  await page.waitForFunction(() => [...document.querySelectorAll('figure.oac-fig')].every((f) => f.getAttribute('data-oa-drawn') || f.getAttribute('data-oa-error') || f.querySelector('svg.oac-svg')), null, { timeout: 60000 }).catch(() => {});
  return page.evaluate(() => {
    const out = []; let drawings = 0;
    document.querySelectorAll('figure.oac-fig svg.oac-svg, svg.oac-sketch').forEach((svg) => {
      const sb = svg.getBoundingClientRect();
      if (!sb.width) return;
      drawings++;
      const st = svg.closest('[data-specimen]'), fg = svg.closest('figure');
      const where = (st && st.getAttribute('data-specimen')) || (fg && fg.id) || 'a drawing';
      for (const m of svg.querySelectorAll('rect, circle, ellipse, line, path, polygon, polyline')) {
        if (m.closest('defs, pattern, clipPath, mask, marker, symbol')) continue;
        const r = m.getBoundingClientRect();
        if (!r.width && !r.height) continue;
        const by = Math.max(sb.left - r.left, r.right - sb.right, sb.top - r.top, r.bottom - sb.bottom);
        if (by > 1.5) { out.push({ where, shape: m.tagName + (m.getAttribute('class') ? '.' + m.getAttribute('class').split(/\s+/).join('.') : ''), by: Math.round(by) }); break; }
      }
    });
    return { drawings, outside: out };
  });
}
async function frameAudit(page) {
  return page.evaluate(async () => {
    const rootCs = getComputedStyle(document.documentElement);
    const tok = rootCs.getPropertyValue('--oa-space-400').trim();
    const snugPx = /rem$/.test(tok) ? parseFloat(tok) * parseFloat(rootCs.fontSize) : (parseFloat(tok) || 32);
    const out = { snugPx, frames: 0, scrolling: 0, snug: [], hintNoScroll: [], scrollNoHint: [], couldFit: [], offCenter: [], couldBreakOut: [], breakout: [] };
    // CA-S13 (round 3): from 80em a chapter plate may take the room to its left, over the rail, out to the page's margin
    const wideBreak = window.matchMedia('(min-width: 80em)').matches;
    const pageBox = document.querySelector('.frame');
    const edge = pageBox ? pageBox.getBoundingClientRect().left + parseFloat(getComputedStyle(pageBox).paddingLeft) : 0;
    for (const fig of document.querySelectorAll('figure.plate')) {
      const box = fig.querySelector(':scope > .plate-scroll'); const st = box && box.querySelector('.plate-stage');
      if (!st || st.hasAttribute('data-pending') || fig.getAttribute('data-fit') === 'fit') continue;
      const r = box.getBoundingClientRect(); if (r.width === 0 && r.height === 0) continue;
      out.frames++;
      const id = st.getAttribute('data-specimen');
      const cs = getComputedStyle(box); const pl = parseFloat(cs.paddingLeft), pr = parseFloat(cs.paddingRight);
      const scrolls = box.scrollWidth > box.clientWidth + 1;
      const hint = fig.querySelector('.plate-hint');
      const hintOn = !!hint && !hint.hidden && getComputedStyle(hint).display !== 'none';
      const tabStop = box.getAttribute('tabindex') === '0';
      const named = /scroll sideways/i.test(box.getAttribute('aria-label') || '');
      const need = Math.max(st.offsetWidth, st.scrollWidth);
      if (box.classList.contains('is-snug')) out.snug.push({ specimen: id, sides: pl, hint: hintOn, scrolls });
      if (scrolls) {
        out.scrolling++;
        if (!hintOn || !tabStop || !named) out.scrollNoHint.push({ specimen: id, over: box.scrollWidth - box.clientWidth, hint: hintOn, tabStop, named });
        if (Math.max(pl, pr) > snugPx + 0.5 && need + 2 * snugPx <= box.clientWidth) out.couldFit.push({ specimen: id, need, frame: box.clientWidth, sides: [pl, pr] });
        const reach = Math.floor(fig.getBoundingClientRect().left - edge);
        if (wideBreak && pageBox && box.hasAttribute('data-width') && fig.closest('.chapter') && !fig.classList.contains('is-breakout') && reach >= 1
          && need + 2 * snugPx <= box.clientWidth + reach) out.couldBreakOut.push({ specimen: id, need, frame: box.clientWidth, reach });
      } else {
        if (hintOn || tabStop || named) out.hintNoScroll.push({ specimen: id, hint: hintOn, tabStop, named });
        const s = st.getBoundingClientRect();
        const gaps = [+(s.left - r.left).toFixed(2), +(r.right - s.right).toFixed(2)];
        const scaled = Math.abs(s.width - st.offsetWidth) > 1;
        if (Math.abs(gaps[0] - gaps[1]) > 1 || scaled) out.offCenter.push({ specimen: id, gaps, drawn: +s.width.toFixed(2), trueWidth: st.offsetWidth });
      }
    }
    // a frame that breaks out hides the rail while it covers it: each one is scrolled into view and the rail read
    const rail = document.querySelector('.rail');
    const keep = window.scrollY;
    for (const fig of document.querySelectorAll('figure.plate.is-breakout')) {
      const box = fig.querySelector(':scope > .plate-scroll');
      box.scrollIntoView({ block: 'center' });
      await new Promise((res) => requestAnimationFrame(() => requestAnimationFrame(res)));
      const b = box.getBoundingClientRect(), rr = rail ? rail.getBoundingClientRect() : null;
      const overlaps = !!rr && rr.width > 0 && b.left < rr.right && b.top < rr.bottom && b.bottom > rr.top;
      const railShown = !!rail && getComputedStyle(rail).visibility !== 'hidden' && getComputedStyle(rail).display !== 'none';
      out.breakout.push({ specimen: fig.querySelector('.plate-stage').getAttribute('data-specimen'), left: Math.round(b.left), width: Math.round(b.width), scrolls: box.scrollWidth > box.clientWidth + 1, overlaps, railShown });
    }
    window.scrollTo(0, keep);
    await new Promise((res) => requestAnimationFrame(() => requestAnimationFrame(res)));
    return out;
  });
}

// CA-M1 (fix pass): set each plate whose switch shows to Fit to window, measure its smallest rendered text, set it back.
async function fitAudit(page) {
  return page.evaluate(async () => {
    const settle = () => new Promise((r) => requestAnimationFrame(() => requestAnimationFrame(r)));
    const out = { offered: [], under: [] };
    for (const fig of document.querySelectorAll('figure.plate')) {
      const sw = fig.querySelector('.fit-switch');
      if (!sw || sw.hidden || getComputedStyle(sw).display === 'none') continue;
      const stage = fig.querySelector('.plate-stage'); if (!stage) continue;
      const id = stage.getAttribute('data-specimen');
      // Apply 1 (FE10-15): the switch is Rule 18.3's radio pair; a click on a radio checks it and fires its change
      const fitBtn = sw.querySelector('input[value="fit"]'), trueBtn = sw.querySelector('input[value="true"]');
      const was = fig.getAttribute('data-fit') === 'fit';
      fitBtn.click(); await settle();
      const scale = stage.getBoundingClientRect().width / (stage.offsetWidth || 1);
      let min = Infinity, sample = '';
      stage.querySelectorAll('*').forEach((el) => {
        if (/^(script|style|title|desc|defs)$/i.test(el.tagName) || el.closest('title, desc, defs, .vh')) return;
        const own = [...el.childNodes].filter((n) => n.nodeType === 3 && n.textContent.trim()).map((n) => n.textContent.trim()).join(' ');
        if (!own) return;
        const r = el.getBoundingClientRect(); if (r.width === 0 && r.height === 0) return;
        const cs = getComputedStyle(el); if (cs.visibility === 'hidden' || cs.display === 'none') return;
        let size = parseFloat(cs.fontSize);
        if (el instanceof SVGElement) { const svg = el.closest('svg'); const vb = svg && svg.viewBox && svg.viewBox.baseVal; size = vb && vb.width ? size * svg.getBoundingClientRect().width / vb.width : size * scale; }
        else size *= scale;
        if (size < min) { min = size; sample = own.slice(0, 40); }
      });
      out.offered.push({ specimen: id, scale: +scale.toFixed(3), smallest: Number.isFinite(min) ? +min.toFixed(2) : null });
      if (min < 12.95) out.under.push({ specimen: id, scale: +scale.toFixed(3), smallest: +min.toFixed(2), sample });
      (was ? fitBtn : trueBtn).click(); await settle();
    }
    return out;
  });
}

// ------------------------------------------------------------------------------------------------ stage B
// Stage B (November 9, 2026): the accessibility audit's requirements that run on today's page
// (20261109_Stage-B-Accessibility-Audit.md, section 2), found by data-icon and data-icon-family (D2-517), plus the
// mark tokens' parity (D2-402). A stage with role="img" is a picture and is skipped; a live specimen (D2-516) is not.
const GLYPH_ONLY_OK = ['clear the search'];                 // A-4: the one control that may show a glyph and no word
// D2-517: a glyph without data-icon-family fails. true: everywhere; a list of chapter anchors: only there, listed
// elsewhere. Round 2 (November 10, 2026): on everywhere, since every glyph on the page with chapters 01 to 11 carries it.
const REQUIRE_FAMILY = true;
// B-3: the 41 drawings that read at 24 px (DR-136), from 20261110_Stage-B-Ch10-Construction.md, section 10: 37 topic
// and atlas drawings and the four pillar icons. Promotion C: read from that file, the one source guide_build.py and
// chapter 10's generator read, so the three cannot drift apart. CL-075 Housing is not on it (DR-207).
const CONSTRUCTION = path.join(ROOT, 'work/handoffs/phase-2/20261110_Stage-B-Ch10-Construction.md');
const READS_AT_24 = (() => {
  const m = fs.readFileSync(CONSTRUCTION, 'utf8').match(/\*\*The list, by ID\*\*[\s\S]*?\n\n(.*?)\n/);
  const ids = (m && m[1].match(/(?:CL|R)-\d+/g)) || [];
  if (ids.length !== 41 || new Set(ids).size !== 41 || !['CL-019', 'CL-020', 'CL-021', 'CL-022'].every((x) => ids.includes(x))) {
    console.error(`guide_check: ${path.relative(ROOT, CONSTRUCTION)} gives ${ids.length} IDs under "The list, by ID"; the list of 41 with the four pillar icons is needed`);
    process.exit(2);
  }
  return ids;
})();
const ICON_SIZES = { utility: [16, 24], pillar: [16, 24], status: [24, 26, 28, 30] };   // B-3; topic and atlas: 48 up, or 24 for the 41
// The mark tokens' readers: each mark by its classes and its width attribute, which the plates keep while their own
// CSS sets the width from the token (round 2; the shell's bridge rules went), and each mark kind for the parity
// outside failure plates.
const MARKS = [
  { token: 'ring-now', prop: 'stroke-width', expr: 'var(--oa-component-mark-ring-now)', reader: 'circle:is(.fb.si, .sx-fb.sx-si)[stroke-width="3"]', kind: 'circle:is(.fb.si, .sx-fb.sx-si)' },
  { token: 'ring-ahead', prop: 'stroke-width', expr: 'var(--oa-component-mark-ring-ahead)', reader: 'circle:is(.fb.ss, .sx-fb.sx-ss)[stroke-width="1.5"]', kind: 'circle:is(.fb.ss, .sx-fb.sx-ss)' },
  { token: 'slash', prop: 'stroke-width', expr: 'var(--oa-component-mark-slash)', reader: 'line:is(.si, .sx-si)[stroke-width="2"]', kind: 'line:is(.si, .sx-si)' },
  { token: 'halo', prop: 'stroke-width', expr: 'var(--oa-component-mark-halo)', reader: 'text:is(.halo, .sx-halo)', kind: 'text:is(.halo, .sx-halo)' },
  { token: 'line-reached', prop: 'height', expr: 'var(--oa-component-mark-line-reached)', reader: 'rect:is(.fi, .fr, .sx-fi, .sx-fr)[height="2"]' },
  { token: 'line-ahead', prop: 'height', expr: 'var(--oa-component-mark-line-ahead)', reader: 'rect:is(.fs, .sx-fs)[height="1"]', kind: 'rect:is(.fs, .sx-fs)' },
  { token: 'take-part-disc', prop: 'r', expr: 'calc(var(--oa-component-mark-take-part-disc) / 2)', reader: 'circle:is(.fr, .sx-fr)[r="5.5"]', kind: 'circle:is(.fr, .sx-fr)' },
  { token: 'take-part-keyline', prop: 'stroke-width', expr: 'var(--oa-component-mark-take-part-keyline)', reader: 'circle:is(.sk.nf, .sx-sk.sx-nf)[stroke-width="1"]', kind: 'circle:is(.sk.nf, .sx-sk.sx-nf)' },
  { token: 'take-part-cut', prop: 'r', expr: 'calc(var(--oa-component-mark-take-part-disc) / 2 + var(--oa-component-mark-take-part-cut))', reader: 'circle:is(.fb, .sx-fb):not(.si, .ss, .sx-si, .sx-ss)[r="7"]', kind: 'circle:is(.fb, .sx-fb):not(.si, .ss, .sx-si, .sx-ss)' },
];

// Helpers shared by the stage B page functions, installed once per page.
const SB_HELPERS = `
window.__sb = (() => {
  const parse = (c) => { const m = c && c.match(/rgba?\\(([^)]+)\\)/); if (!m) return null; const p = m[1].split(/[\\s,\\/]+/).filter(Boolean).map(parseFloat); return { r: p[0], g: p[1], b: p[2], a: p.length > 3 ? p[3] : 1 }; };
  const lin = (v) => { v /= 255; return v <= 0.04045 ? v / 12.92 : Math.pow((v + 0.055) / 1.055, 2.4); };
  const lum = (c) => 0.2126 * lin(c.r) + 0.7152 * lin(c.g) + 0.0722 * lin(c.b);
  const ratio = (a, b) => { const x = lum(a), y = lum(b); return (Math.max(x, y) + 0.05) / (Math.min(x, y) + 0.05); };
  const bgBehind = (el) => {
    for (let e = el; e && e.nodeType === 1; e = e.parentElement) { const c = parse(getComputedStyle(e).backgroundColor); if (c && c.a > 0.5) return c; }
    return parse(getComputedStyle(document.documentElement).backgroundColor) || { r: 255, g: 255, b: 255, a: 1 };
  };
  const rendered = (el) => {
    const r = el.getBoundingClientRect(); if (r.width === 0 && r.height === 0) return false;
    if (el.closest('dialog:not([open])')) return false;
    for (let e = el; e && e.nodeType === 1; e = e.parentElement) { const cs = getComputedStyle(e); if (cs.display === 'none' || cs.visibility === 'hidden') return false; }
    return true;
  };
  // 22:07 call: a C4 page frame's page, inert and hidden inside its named SVG, is a picture as an image stage is, so
  // the tests of live glyphs, controls and trackers leave it to the frame's own tests (pageFrame, typeScale, under13)
  const framePage = (el) => { const art = el.closest('.oa-app-art'); const f = art && art.closest('[data-oa-page-frame]');
    return !!f && art.hasAttribute('inert') && art.getAttribute('aria-hidden') === 'true' && !!art.closest('svg[role="img"]') && f.contains(art); };
  const picture = (el) => !!el.closest('[data-specimen][role="img"]') || framePage(el);
  const vhidden = (e) => { const r = e.getBoundingClientRect(); const cs = getComputedStyle(e); return (r.width <= 1 && r.height <= 1) || /inset\\(50%\\)/.test(cs.clipPath) || cs.display === 'none' || cs.visibility === 'hidden'; };
  // The words a sighted reader sees in an element: text not under aria-hidden, a data-icon or a visually hidden box.
  const seen = (root) => {
    let out = ''; const w = document.createTreeWalker(root, NodeFilter.SHOW_TEXT);
    for (let n = w.nextNode(); n; n = w.nextNode()) {
      const p = n.parentElement; if (!p || !n.textContent.trim()) continue;
      let skip = false;
      for (let e = p; e && e !== root.parentElement; e = e.parentElement) { if (e.getAttribute('aria-hidden') === 'true' || e.hasAttribute('data-icon') || vhidden(e)) { skip = true; break; } }
      if (!skip) out += ' ' + n.textContent;
    }
    return out.replace(/\\s+/g, ' ').trim();
  };
  const key = (s) => (s || '').toLowerCase().replace(/[\\u2018\\u2019]/g, "'").replace(/[^a-z0-9' ]+/g, ' ').replace(/\\s+/g, ' ').trim();
  const CONTROLS = 'a[href], button, summary, select, textarea, input:not([type="hidden"]), [role="button"], [role="link"], [role="tab"], [role="switch"], [role="menuitem"], [role="checkbox"], [role="radio"]';
  const where = (el) => { const st = el.closest('[data-specimen]'); const sec = el.closest('section[id]'); return st ? st.getAttribute('data-specimen') : (sec ? '#' + sec.id : el.tagName.toLowerCase()); };
  const desc = (el) => ({ where: where(el), tag: el.tagName.toLowerCase(), text: (el.textContent || '').replace(/\\s+/g, ' ').trim().slice(0, 50), label: el.getAttribute('aria-label') || null });
  // The paints a <use> draws (promotion, November 10, 2026). Its symbol's shapes sit in a closed shadow tree, so each
  // shape's fill and stroke is read from the symbol's own markup, nearest declaration first, and resolved as the use
  // would draw it: currentColor and var(--oa-icon-accent, currentColor) against the use's computed style, a literal
  // color through a probe beside the use (Chromium keeps a literal SVG paint in forced colors), and a paint the symbol
  // leaves unset from the use itself.
  const usePaints = (u) => {
    const ref = (u.getAttribute('href') || u.getAttribute('xlink:href') || '').replace(/^#/, '');
    const sym = ref && document.getElementById(ref);
    if (!sym) return [];
    const cs = getComputedStyle(u);
    const own = (el, prop) => {
      for (let e = el; e && e.nodeType === 1; e = e.parentNode) {
        const v = (e.style && e.style.getPropertyValue(prop)) || e.getAttribute(prop);
        if (v) return v.trim();
        if (e === sym) break;
      }
      return null;
    };
    const literal = (v) => {
      const probe = document.createElementNS('http://www.w3.org/2000/svg', 'path');
      probe.setAttribute('fill', v); u.parentNode.appendChild(probe);
      const c = getComputedStyle(probe).fill; probe.remove(); return parse(c);
    };
    const resolve = (v, depth = 0) => {
      if (!v || v === 'none' || depth > 4) return null;
      if (/^currentcolor$/i.test(v)) return parse(cs.color);
      const m = v.match(/^var\\(\\s*(--[\\w-]+)\\s*(?:,\\s*(.+))?\\)$/);
      if (m) { const set = cs.getPropertyValue(m[1]).trim(); return resolve(set || (m[2] || '').trim(), depth + 1); }
      return literal(v);
    };
    const out = [];
    for (const el of sym.querySelectorAll('path, line, circle, rect, polyline, polygon, ellipse, text')) {
      if (el.closest('mask, clipPath, defs, pattern, marker')) continue;
      for (const prop of ['fill', 'stroke']) {
        const v = own(el, prop);
        const c = v === null ? parse(cs.getPropertyValue(prop)) : resolve(v);
        if (c) out.push(c);
      }
    }
    return out;
  };
  // The best contrast a glyph part's paint (its fill, stroke or CSS background) has against the ground behind it.
  window.__sbContrast = (el) => {
    const svgPart = el.namespaceURI === 'http://www.w3.org/2000/svg';
    const behind = bgBehind(svgPart ? el.closest('svg').parentElement : el.parentElement);
    const cs = getComputedStyle(el); const paints = [];
    if (!svgPart) paints.push(parse(cs.backgroundColor));
    else if (el.tagName.toLowerCase() === 'use') paints.push(...usePaints(el));
    else { if (cs.stroke !== 'none' && parseFloat(cs.strokeWidth) > 0) paints.push(parse(cs.stroke)); if (cs.fill !== 'none') paints.push(parse(cs.fill)); }
    const ok = paints.filter((c) => c && c.a > 0.5);
    return ok.length ? Math.max(...ok.map((c) => ratio(c, behind))) : 1;
  };
  return { parse, ratio, bgBehind, rendered, picture, framePage, seen, key, CONTROLS, where, desc, vhidden };
})();`;

async function sbInstall(page) { await page.evaluate((src) => { if (!window.__sb) (0, eval)(src); }, SB_HELPERS); }

// Normal mode: names, targets, sizes, label in name, glyph-only controls, titles, disabled controls, state cues, motion
// with motion allowed, and the mark tokens.
// Promotion C (November 11, 2026): DR-179 and DR-209 as the browser draws them, at the page's own device scale. Each
// <svg> outside the sprites that draws one of the 41 at 24 px (its drawn box, whatever sets it) or carries the switch's
// classes: the switch pairs one 24 px fit of the 41 with its own master, the right one of the two shows alone at this
// scale, and a master of the 41 never stands alone at 24 px. A fit standing alone at 24 px draws on 2x screens too.
// data-oa-res="fixed" exempts a plate that shows one drawing on every screen on purpose.
// Apply 3b (B35): a pillar icon's 48 px fit switches too (DR-499), and each master a switch shows carries the line the
// shell's 2x rule sets (DR-466): 4.3 units at 24 px, 5.33 at 48 px, and none for Market Power, CL-051.
const PILLAR_IDS = ['CL-019', 'CL-020', 'CL-021', 'CL-022'];
const ICON_LINE = { 24: '4.3', 48: '5.33' };
const OWN_LINE = ['CL-051'];
async function fitSwitch(page, dpr) {
  return page.evaluate(({ READS_AT_24, PILLAR_IDS, ICON_LINE, OWN_LINE, dpr }) => {
    const out = { dpr, glyphs: 0, pairs: 0, pairs48: 0, fitShown: 0, masterShown: 0, fixed: 0, lines: {}, lineRead: 0, problems: [] };
    const framePage = (el) => { const art = el.closest('.oa-app-art'); const f = art && art.closest('[data-oa-page-frame]');
      return !!f && art.hasAttribute('inert') && art.getAttribute('aria-hidden') === 'true' && !!art.closest('svg[role="img"]') && f.contains(art); };
    const where = (el) => { const st = el.closest('[data-specimen]'); const sec = el.closest('section[id]'); return st ? st.getAttribute('data-specimen') : sec ? '#' + sec.id : 'masthead and shell'; };
    const ref = (u) => (u.getAttribute('href') || u.getAttribute('xlink:href') || '').replace(/^#/, '');
    const kind = (sid) => {
      let m = sid.match(/^oa-sym-((?:cl|r)-\d+)-(16|24|48)px$/);
      if (m) return { fit: true, id: m[1].toUpperCase(), size: Number(m[2]) };
      m = sid.match(/^oa-sym-((?:cl|r)-\d+)$/);
      return m ? { fit: false, id: m[1].toUpperCase() } : null;
    };
    const shown = (el) => getComputedStyle(el).display !== 'none';
    const drawn = (el) => { const r = el.getBoundingClientRect(); if (!r.width && !r.height) return false; for (let e = el; e && e.nodeType === 1; e = e.parentElement) { const cs = getComputedStyle(e); if (cs.display === 'none' || cs.visibility === 'hidden') return false; } return !el.closest('dialog:not([open])'); };
    const on41 = (k) => k && READS_AT_24.includes(k.id) && (!k.fit || k.size === 24 || (k.size === 48 && PILLAR_IDS.includes(k.id)));
    // whether a master's symbol in the sprite reads --oa-icon-line on every stroke it draws (guide_build.py, Sprites.line)
    const readsLine = (sid) => { const sym = document.getElementById(sid); if (!sym) return null;
      const strokes = [...sym.querySelectorAll('*')].filter((e) => e.hasAttribute('stroke-width') || /stroke-width/.test(e.getAttribute('style') || ''));
      return strokes.length > 0 && strokes.every((e) => /stroke-width:\s*var\(--oa-icon-line,/.test(e.getAttribute('style') || '') && !e.hasAttribute('stroke-width')); };
    for (const svg of document.querySelectorAll('svg')) {
      if (svg.closest('.oa-sprite') || framePage(svg)) continue;   // 22:07 call: a frame's page is a picture
      const uses = [...svg.querySelectorAll('use')].filter((u) => u.closest('svg') === svg)
        .map((u) => ({ u, sid: ref(u), k: kind(ref(u)), one: u.classList.contains('oa-at-1x'), two: u.classList.contains('oa-at-2x') }));
      const ones = uses.filter((x) => x.one), twos = uses.filter((x) => x.two);
      if (!uses.some((x) => on41(x.k)) && !ones.length && !twos.length) continue;
      if (!drawn(svg)) continue;
      const w = Math.round(svg.getBoundingClientRect().width * 2) / 2;
      const at24 = Math.abs(w - 24) < 0.5;
      // Apply 3b: a pillar icon's 48 px fit with no switch is read at any size it draws; 2x screens would draw it too
      const fit48 = uses.find((x) => x.k && x.k.fit && x.k.size === 48 && on41(x.k));
      if (!at24 && !ones.length && !twos.length && !fit48) continue;   // a master of the 41 at 48 px and up
      out.glyphs++;
      const loc = { where: where(svg), w, uses: uses.map((x) => x.sid + (x.one ? ' (1x)' : x.two ? ' (2x)' : '')).join(', ') };
      if (svg.getAttribute('data-oa-res') === 'fixed') { out.fixed++; continue; }
      if (ones.length || twos.length) {
        const fit = ones.length === 1 && ones[0].k && ones[0].k.fit && on41(ones[0].k) ? ones[0] : null;
        const master = fit && twos.length === 1 && twos[0].k && !twos[0].k.fit && twos[0].k.id === fit.k.id ? twos[0] : null;
        if (!fit || !master) { out.problems.push({ ...loc, why: 'the switch pairs one 24 px fit of the 41, or one 48 px fit of a pillar icon, with its own master, and nothing else switches (DR-179, DR-209, DR-499)' }); continue; }
        const size = fit.k.size;
        if (Math.abs(w - size) >= 0.5) { out.problems.push({ ...loc, why: `the switch drawn at ${w} px; a ${size} px fit serves ${size} px only` }); continue; }
        out.pairs++; if (size === 48) out.pairs48++;
        const wantFit = dpr < 2;
        if (shown(fit.u) !== wantFit || shown(master.u) === wantFit) { out.problems.push({ ...loc, why: `at ${dpr}x the ${wantFit ? 'fit' : 'master'} must show alone, and the fit is ${shown(fit.u) ? 'shown' : 'hidden'}, the master ${shown(master.u) ? 'shown' : 'hidden'}` }); continue; }
        if (wantFit) { out.fitShown++; continue; }
        out.masterShown++;
        // the line on the master this switch shows: the shell's 2x rule sets it on the <use>, and the symbol reads it
        const line = getComputedStyle(master.u).getPropertyValue('--oa-icon-line').trim();
        const want = OWN_LINE.includes(master.k.id) ? '' : ICON_LINE[size];
        const key = `${size} px${OWN_LINE.includes(master.k.id) ? ', ' + master.k.id : ''}: ${line || 'its own line'}`;
        out.lines[key] = (out.lines[key] || 0) + 1;
        if (line !== want) out.problems.push({ ...loc, why: `at ${dpr}x the master's line reads ${line ? '--oa-icon-line ' + line : 'no --oa-icon-line'}, and ${want ? `a ${size} px switch sets ${want}` : master.k.id + ' keeps its own line'} (DR-466${size === 48 ? ', DR-499' : ''})` });
        else if (want) { const rd = readsLine(master.sid);
          if (rd === false) out.problems.push({ ...loc, why: `the sprite's symbol ${master.sid} does not read --oa-icon-line on every stroke, so the 2x rule sets nothing on it (DR-466)` });
          else if (rd) out.lineRead++; }
      } else {
        const m = uses.find((x) => x.k && !x.k.fit && on41(x.k));
        const f = uses.find((x) => x.k && x.k.fit && on41(x.k));
        if (m) out.problems.push({ ...loc, why: `${m.k.id} at 24 px draws its master on 1x screens; 1x screens take its fit (${['CL-019', 'CL-020', 'CL-021', 'CL-022'].includes(m.k.id) ? 'DR-179' : 'DR-209'})` });
        else if (f) out.problems.push({ ...loc, why: `${f.k.id}'s ${f.k.size} px fit stands alone, so 2x screens draw it too; pair it with its master` });
      }
    }
    return out;
  }, { READS_AT_24, PILLAR_IDS, ICON_LINE, OWN_LINE, dpr });
}

// Apply 3b, stage 3 (B26: DR-466, D5-757; the main session's Spec 17b; the accessibility lead's ruling R15): the space
// after r. The build's pass (pair_after_r in guide_build.py) finds a line by the page's CSS; this test reads the page as
// drawn, by computed style, so the two are independent. readers true adds R15's name, copy and find rows on the guide's
// own lines (a plate is inert and hidden, so only its markup and display are read).
const KERN_TABLE = path.join(ROOT, 'work/build/app-kit/kern-after-r.json');
async function afterR(page, readers) {
  const tab = JSON.parse(fs.readFileSync(KERN_TABLE, 'utf8')).weights['800'];
  const out = await page.evaluate(({ tab }) => {
    const out = { spans: 0, capitals: 0, off: 0, kit: 0, lines: 0, exempt: [], left: [], problems: [], readers: [] };
    const root = getComputedStyle(document.documentElement);
    const TR = ['title', 'section', 'figure'].map((s) => parseFloat(root.getPropertyValue(`--oa-type-${s}-letter-spacing`))).filter((x) => !Number.isNaN(x));
    const KR = /^(?:k[rw]\d+|kw?c-[tsf]\d+)$/;
    const DATE = /^(?:(?:Mon|Tues|Wednes|Thurs|Fri|Satur|Sun)day,?\s+)?(?:January|February|March|April|May|June|July|August|September|October|November|December)\s+\d{1,2}(?:,\s+\d{4})?\.?$/;
    const TOL = 0.02;
    const letter = (c) => !!c && /^\p{L}$/u.test(c);
    const where = (el) => { const st = el.closest('[data-specimen]'); const sec = el.closest('section[id]'); return st ? st.getAttribute('data-specimen') : sec ? '#' + sec.id : el.tagName.toLowerCase(); };
    const info = new Map();
    const inf = (el) => { let v = info.get(el); if (!v) { const cs = getComputedStyle(el); const f = parseFloat(cs.fontSize); const ls = cs.letterSpacing === 'normal' ? 0 : parseFloat(cs.letterSpacing);
      v = { fs: f, ls, ratio: f ? ls / f : 0, fam: cs.fontFamily.split(',')[0].replace(/["']/g, '').trim(), disp: cs.display, ml: parseFloat(cs.marginLeft) || 0, mr: parseFloat(cs.marginRight) || 0,
        pad: (parseFloat(cs.paddingLeft) || 0) + (parseFloat(cs.paddingRight) || 0) }; info.set(el, v); } return v; };
    // the style's tracking, in em, where the element sets Inter Tight at one of the three styles' values; else null
    const inStyle = (el) => { const i = inf(el); if (!/^Inter Tight/i.test(i.fam)) return null; const t = TR.find((x) => Math.abs(i.ratio - x) < 0.0007); return t === undefined ? null : t; };
    const out_of_reach = (el) => !!el.closest('[data-oa-page-frame], .code-root, code, kbd, samp, pre, svg, script, style, template');
    const add = (el, why, more) => out.problems.push({ where: where(el), why, ...(more || {}) });
    // the characters on either side of a span, in its line
    const before = (sp) => { for (let n = sp.previousSibling; n; n = n.previousSibling) { const t = n.textContent; if (t) return { ch: [...t].pop(), node: n, text: t }; } return { ch: null, node: null, text: '' }; };
    const after = (sp) => { for (let n = sp.nextSibling; n; n = n.nextSibling) { const t = n.textContent; if (t) return { ch: [...t][0], node: n, text: t }; } return { ch: null, node: null, text: '' }; };
    // 1. the guide's spans
    const guide = [...document.querySelectorAll('span[class^="kr"], span[class^="kw"], span[class^="kc-"]')].filter((sp) => !sp.closest('[data-oa-page-frame]'));
    for (const sp of guide) {
      const cls = sp.getAttribute('class'); const cap = /c-/.test(cls); const wide = /^kw/.test(cls); const text = sp.textContent; const line = sp.parentElement; const si = inf(sp); const li = inf(line);
      if (cap) out.capitals++; else out.spans++;
      if (!KR.test(cls) || sp.attributes.length !== 1) { add(sp, `a span after r carries more than its one class (${[...sp.attributes].map((a) => a.name + '="' + a.value + '"').join(' ')}); it takes no role, aria-*, lang, title, tabindex, id or style (R15)`); continue; }
      if ([...text].length !== 1 || sp.childElementCount) { add(sp, `a span after r holds "${text}", not one letter (Spec 17b: the r alone, or the letter before it)`); continue; }
      if (out_of_reach(sp)) { add(sp, 'a span after r stands in code, in SVG text or in a live code stage, which the build leaves as written (DR-203, R15)'); continue; }
      if (si.disp !== 'inline') add(sp, `a span after r is display: ${si.disp}; inline-block can put a space inside the word's name (R15)`);
      if (Math.abs(si.ml) > 0.005 || Math.abs(si.mr) > 0.005 || si.pad > 0.005) add(sp, 'a span after r carries a margin or padding; its style holds letter-spacing alone, and a margin stops a balanced block from balancing (Spec 17b)');
      const b = before(sp), a = after(sp);
      if (b.node && b.node.nodeType === 3 && a.node && a.node.nodeType === 3 && /&#?[A-Za-z0-9]*$/.test(b.text) && /^[A-Za-z0-9]*;/.test(a.text)) add(sp, `a character reference is cut by a span ("${b.text.slice(-8)}" then "${a.text.slice(0, 8)}") (R15)`);
      const t = inStyle(line);
      if (t === null) {
        // a line of another style: only a 48em span may stand in it, and no rule may name it there
        if (!wide) { add(sp, `a span after r in a line that is not in the title, section or figure style (${li.fam} at ${li.fs} px, ${(li.ratio).toFixed(4)} em)`); continue; }
        if (Math.abs(si.ls - li.ls) > TOL) add(sp, `a 48em span is not neutral in a line of another style: its letter-spacing is ${si.ls} px where the line's is ${li.ls} px`);
        out.off++; continue;
      }
      if (cap) {
        const k = tab.before_r[text];
        const nx = sp.nextElementSibling;
        if (k === undefined || !letter(text)) { add(sp, `"${text}" stands in a capital's span and is no letter that kerns with r in the font's table`); continue; }
        if (!nx || sp.nextSibling !== nx || !/^k[rw]\d+$/.test(nx.getAttribute('class') || '')) add(sp, `"${text}" is wrapped with no wrapped r right after it`);
        if (Math.abs(si.ls - (t + k) * li.fs) > TOL) add(sp, `the letter before r, "${text}", takes ${si.ls} px where the line's tracking plus the font's kerning is ${((t + k) * li.fs).toFixed(3)} px (Spec 17b)`);
        if (b.ch && (tab.before_that[text] || {})[b.ch] !== undefined) add(sp, `"${b.ch}" kerns with the wrapped "${text}" after it, and the span cuts that kerning; the word stays as written (Spec 17b)`);
      } else {
        if (text !== 'r') { add(sp, `a span after r holds "${text}", not r`); continue; }
        if (!letter(a.ch)) { add(sp, 'an r is wrapped with no letter after it'); continue; }
        const k = tab.after_r[a.ch] || 0;
        if (Math.abs(si.ls - k * li.fs) > TOL) add(sp, `the r before "${a.ch}" takes ${si.ls} px where the font's own kerning for the pair is ${(k * li.fs).toFixed(3)} px (${k} em, kern-after-r.json)`);
        const prev = sp.previousSibling;
        if (b.ch && tab.before_r[b.ch] !== undefined && !(prev && prev.nodeType === 1 && /^kw?c-/.test(prev.getAttribute('class') || ''))) add(sp, `"${b.ch}" kerns with the r after it, and the r's span cuts that kerning: the letter is wrapped too, or the r stays as written (Spec 17b)`);
      }
    }
    // 2. the kit's spans inside its page frames: markup and display (the kit's own tests read the rest)
    for (const sp of document.querySelectorAll('[data-oa-page-frame] span[style^="letter-spacing:"]')) {
      if (!/^letter-spacing:[^;]+;?$/.test(sp.getAttribute('style') || '')) continue;   // another span that sets more than letter-spacing
      out.kit++;
      if (sp.attributes.length !== 1) add(sp, `a kit span after r carries more than its style (${[...sp.attributes].map((a) => a.name).join(', ')}) (R15)`);
      else if ([...sp.textContent].length !== 1 || sp.childElementCount || !letter(sp.textContent)) add(sp, `a kit span after r holds "${sp.textContent.slice(0, 12)}", not one letter (Spec 17b)`);
      else if (/!important/.test(sp.getAttribute('style'))) add(sp, 'a kit span after r sets its spacing !important, so a reader\'s own text spacing cannot win (R15)');
      else if (inf(sp).disp !== 'inline') add(sp, `a kit span after r is display: ${inf(sp).disp} (R15)`);
    }
    // 3. no r before a letter left bare in a line of one of the three styles
    const w = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT, { acceptNode: (n) => {
      const p = n.parentElement; return !p || !/r/.test(n.nodeValue) || out_of_reach(p) ? NodeFilter.FILTER_REJECT : NodeFilter.FILTER_ACCEPT; } });
    const lines = new Set();
    for (let n = w.nextNode(); n; n = w.nextNode()) {
      const p = n.parentElement;
      if (KR.test(p.getAttribute('class') || '') && p.tagName === 'SPAN') continue;
      if (inStyle(p) === null) continue;
      lines.add(p);
      const s = n.nodeValue; const cs = [...s];
      const st = p.closest('[data-check-exempt~="after-r"]');
      const hits = [];
      for (let i = 0; i < cs.length - 1; i++) {
        if (cs[i] !== 'r' || !letter(cs[i + 1]) || /[\u0300-\u036f]/.test(cs[i + 2] || '')) continue;
        const left = i ? cs[i - 1] : before({ previousSibling: n.previousSibling }).ch;
        // left as written by rule: a mark or a letter that kerns with r stands before it and could not take a span
        if (left && tab.before_r[left] !== undefined) {
          const far = i > 1 ? cs[i - 2] : null;
          if (!letter(left) || !i || (far && (tab.before_that[left] || {})[far] !== undefined)) { out.left.push({ where: where(p), word: (s.slice(0, i).match(/\S*$/) || [''])[0] + (s.slice(i).match(/^\S*/) || [''])[0] }); continue; }
        }
        hits.push(cs[i] + cs[i + 1]);
      }
      if (!hits.length) continue;
      if (st) { out.exempt.push({ where: where(p), why: 'data-check-exempt="after-r"', pairs: hits.length }); continue; }
      if (DATE.test(s.replace(/\u00a0/g, ' ').trim())) { out.exempt.push({ where: where(p), why: 'a date', pairs: hits.length }); continue; }
      add(p, `${hits.length} r before a letter with no span in a line of the title, section or figure style (${hits.slice(0, 4).join(', ')} in "${s.trim().slice(0, 40)}") (B26, D5-757)`);
    }
    out.lines = lines.size;
    // 4. no !important on a span's spacing: a reader's own text spacing wins (WCAG 1.4.12)
    const probe = document.createElement('style'); probe.textContent = '* { letter-spacing: 0.12em !important }'; document.head.appendChild(probe);
    let lost = 0, first = null;
    for (const sp of guide) { const cs = getComputedStyle(sp); if (Math.abs(parseFloat(cs.letterSpacing) - 0.12 * parseFloat(cs.fontSize)) > 0.01) { lost++; first = first || sp; } }
    probe.remove();
    if (lost) add(first, `${lost} span(s) after r keep their own spacing when a reader sets letter-spacing 0.12 em: a rule sets it !important (R15, WCAG 1.4.12)`);
    // the guide's own lines that hold a span and are open to a reader, for the reader rows
    const own = [...new Set(guide.filter((sp) => !sp.closest('[data-specimen]')).map((sp) => sp.closest('h1, h2, h3, h4, h5, h6, p, li, dt, dd, div')))].filter(Boolean);
    window.__afterR = own;
    for (const el of own) if (el.hasAttribute('aria-label') || el.hasAttribute('aria-labelledby')) add(el, 'a line that holds a span after r takes its name from an aria-label; the name comes from its own text (R15)');
    out.readers = own.map((el, i) => {
      const norm = (x) => x.replace(/[\s\u00a0]+/g, ' ').trim();
      const sel = getSelection(); sel.removeAllRanges(); const rg = document.createRange(); rg.selectNodeContents(el); sel.addRange(rg); const copy = norm(sel.toString()); sel.removeAllRanges();
      const text = el.textContent; const words = new Set();
      for (const sp of el.querySelectorAll('span[class^="kr"], span[class^="kw"]')) {
        const pre = document.createRange(); pre.setStart(el, 0); pre.setEnd(sp, 0); let a = pre.toString().length, z = a + 1;
        while (a > 0 && /[\p{L}\p{N}’'-]/u.test(text[a - 1])) a--; while (z < text.length && /[\p{L}\p{N}’'-]/u.test(text[z])) z++;
        words.add(text.slice(a, z));
      }
      return { i, tag: el.tagName.toLowerCase(), where: where(el), text: norm(text), copy, words: [...words] };
    });
    return out;
  }, { tab });
  if (readers && out.readers.length) {
    // R15's reader rows. The name: Chromium's accessibility tree (textContent cannot see a space a name gains). A label set
    // in capitals by its style reads in capitals in the name and the copy, so the comparison ignores case.
    const same = (a, b) => String(a || '').replace(/[\s\u00a0]+/g, ' ').trim().toLowerCase() === String(b || '').replace(/[\s\u00a0]+/g, ' ').trim().toLowerCase();
    const cdp = await page.context().newCDPSession(page);
    await cdp.send('Accessibility.enable');
    const y = await page.evaluate(() => window.scrollY);
    for (const r of out.readers) {
      // a chapter far from the window is not yet drawn (content-visibility: auto), and a line that is not drawn has no
      // name to read and nothing to find: bring the line into the window and let two frames pass first
      await page.evaluate((i) => { window.__afterR[i].scrollIntoView({ block: 'center' }); return new Promise((done) => requestAnimationFrame(() => requestAnimationFrame(() => done()))); }, r.i);
      const ro = await cdp.send('Runtime.evaluate', { expression: `window.__afterR[${r.i}]` });
      const ax = await cdp.send('Accessibility.getPartialAXTree', { objectId: ro.result.objectId, fetchRelatives: false }).catch(() => ({ nodes: [] }));
      const node = ax.nodes && ax.nodes[0];
      r.role = node && node.role ? node.role.value : null;
      if (r.role === 'heading') {
        r.name = node.name ? node.name.value : '';
        if (!same(r.name, r.text)) out.problems.push({ where: r.where, why: `a heading that holds a span after r is named "${String(r.name).slice(0, 60)}", not its words "${r.text.slice(0, 60)}" (R15)` });
      } else {
        const st = await cdp.send('Accessibility.queryAXTree', { objectId: ro.result.objectId, role: 'StaticText' }).catch(() => ({ nodes: [] }));
        r.name = (st.nodes || []).map((x) => (x.name ? x.name.value : '')).join('');
        if (!same(r.name, r.text)) out.problems.push({ where: r.where, why: `the text pieces of a line that holds a span after r join to "${String(r.name).slice(0, 60)}", not its words "${r.text.slice(0, 60)}" (R15)` });
      }
      if (!same(r.copy, r.text)) out.problems.push({ where: r.where, why: `the copied text of a line that holds a span after r is "${r.copy.slice(0, 60)}", not its words "${r.text.slice(0, 60)}" (R15)` });
      r.found = await page.evaluate(({ i, words }) => {
        const el = window.__afterR[i]; const res = {};
        // the search starts at the line's own start, so it steps through no other part of the page; a search may open a
        // closed disclosure it finds a match in, so each one's state is put back
        const open = [...document.querySelectorAll('details')].map((d) => d.open);
        for (const wd of words) {
          const s = getSelection(); s.removeAllRanges(); s.collapse(el, 0);
          const hit = window.find(wd, true, false, false, false, false, false);
          const a = getSelection().anchorNode;
          res[wd] = !!hit && !!a && el.contains(a) && getSelection().toString() === wd;
        }
        getSelection().removeAllRanges();
        [...document.querySelectorAll('details')].forEach((d, k) => { if (d.open !== open[k]) d.open = open[k]; });
        return res;
      }, { i: r.i, words: r.words });
      for (const [wd, ok] of Object.entries(r.found)) if (!ok) out.problems.push({ where: r.where, why: `a search for "${wd}" does not find the word whole in its line (R15)` });
    }
    await page.evaluate((y) => { getSelection().removeAllRanges(); window.scrollTo(0, y); }, y);
    await cdp.detach().catch(() => {});
    out.read = true;
  }
  await page.evaluate(() => { delete window.__afterR; });
  return out;
}

// Apply 3b (B30, C1; the accessibility lead's R11, rulings R-A and R-B, DR-500's option a). A live mark that carries more
// than one drawing shows exactly one at any width and density: the masthead's home link (three drawings of the
// wordmark, each a named image), the colophon's sign-off (two of the lockmark, decoration beside the tagline) and each
// live stage of the copyable masthead (three). Which one: a pixel master only where a CSS pixel is one device pixel; the
// display or smooth drawing on every other screen and in print; and a wordmark 16 px tall keeps its 16 px master on
// every screen under 2x. With print true the page is under print media, where the shell hides the masthead, so each
// drawing is read by its own display alone.
async function oneDrawing(page, dpr, print) {
  return page.evaluate(({ dpr, print }) => {
    const out = { dpr, print: !!print, marks: 0, shown: [], problems: [] };
    const own = (el) => getComputedStyle(el).display !== 'none';
    const drawn = (el) => { for (let e = el; e && e.nodeType === 1; e = e.parentElement) { const cs = getComputedStyle(e); if (cs.display === 'none' || cs.visibility === 'hidden') return false; } return true; };
    const cls = (el, pre) => (String(el.getAttribute('class') || '').split(/\s+/).find((c) => c.startsWith(pre) && c !== pre.replace(/-+$/, '')) || '').slice(pre.length);
    // the wordmark a masthead shows, by how tall it stands (16 px in its narrow form) and the screen
    const wordmark = (narrow) => (print ? 'd' : dpr === 1 ? (narrow ? '16' : '24') : narrow && dpr < 2 ? '16' : 'd');
    const read = (where, list, pre, want, named) => {
      const all = [...list]; if (!all.length) return;
      out.marks++;
      const on = all.filter(own);
      const which = on.map((e) => cls(e, pre));
      out.shown.push({ where, drawings: all.length, shown: which.join(', ') || 'none' });
      if (on.length !== 1) { out.problems.push({ where, why: `${on.length} of its ${all.length} drawings are displayed (${which.join(', ') || 'none'}); exactly one shows at any width and density, and the others take display: none (R11)` }); return; }
      if (which[0] !== want) out.problems.push({ where, why: `it shows the drawing ${which[0] || '(unnamed)'} where this ${print ? 'printed page' : 'screen, at ' + dpr + 'x,'} takes ${want} (R-A, DR-500)` });
      if (!print && !drawn(on[0]) && !on[0].closest('dialog:not([open])')) out.problems.push({ where, why: 'its one displayed drawing stands inside a hidden box' });
      if (named) {
        const bad = all.filter((e) => e.getAttribute('role') !== 'img' || e.getAttribute('aria-label') !== named || e.getAttribute('focusable') !== 'false');
        if (bad.length) out.problems.push({ where, why: `${bad.length} of its drawings lack role="img", aria-label="${named}" or focusable="false", so the link would lose its name when that drawing shows (R11)` });
        const link = all[0].closest('a');
        const words = link ? [...link.childNodes].filter((n) => n.nodeType === 3 && n.textContent.trim()).length + [...link.querySelectorAll('*')].filter((e) => !e.closest('svg') && own(e) && e.textContent.trim()).length : 0;
        if (link && (link.getAttribute('aria-label') || words)) out.problems.push({ where, why: 'the home link carries a name beside its drawing, so the name would read twice (R11)' });
      }
    };
    const home = document.querySelector('.masthead a.home');
    if (home) read('the masthead\'s home link', home.querySelectorAll('svg.wm'), 'wm-', wordmark(window.matchMedia('(max-width: 23.25em)').matches), 'Oath & Action');
    const sign = document.querySelector('.colophon-sign');
    if (sign) read('the colophon\'s sign-off', sign.querySelectorAll('svg.sign-mark'), 'sign-mark-', !print && dpr === 1 ? 'px' : 's', null);
    for (const st of document.querySelectorAll('.code-stage[data-code-set="c-18-masthead"]')) {
      const mh = st.querySelector('.oa-masthead'), link = st.querySelector('.oa-masthead-home'); if (!mh || !link) continue;
      const rem = parseFloat(getComputedStyle(document.documentElement).fontSize) || 16;
      // the stage's own room decides its form, as its container query does; a printed page has no stage to measure
      const room = mh.getBoundingClientRect().width;
      if (print && !room) continue;
      read(`the copyable masthead, ${st.getAttribute('data-code-theme')} stage`, link.querySelectorAll('svg.oa-masthead-wm'), 'oa-masthead-wm--', wordmark(room <= 25 * rem), 'Oath & Action');
    }
    return out;
  }, { dpr, print: !!print });
}

async function sbAudit(page) {
  await sbInstall(page);
  return page.evaluate(({ GLYPH_ONLY_OK, READS_AT_24, ICON_SIZES, MARKS }) => {
    const { parse, ratio, rendered, picture, seen, key, CONTROLS, desc } = window.__sb;
    const out = { icons: 0, missingFamily: [], switchHeights: [], iconNames: [], iconTwice: [], iconTargets: [], iconSizes: [], labelInName: [], controlNames: [], titleOnly: [], disabled: [], stateCues: [], motion: [], stateWords: [], stateStages: 0, marks: { readers: {}, off: [], unread: [], held: false } };
    const icons = [...document.querySelectorAll('[data-icon]')].filter((el) => !picture(el) && !el.parentElement.closest('[data-icon]'));
    out.icons = icons.length;
    const nameOf = (el) => (el.getAttribute('aria-label') || el.getAttribute('alt') || el.getAttribute('title') || (el.querySelector(':scope > title') || {}).textContent || '').trim();
    for (const el of icons) {
      const box = el.closest(CONTROLS + ', li, label, figcaption, dt, dd, td, th, p, h1, h2, h3, h4, h5, h6, legend') || el.parentElement;
      const words = seen(box);
      const hidden = el.closest('[aria-hidden="true"]') && (el.tagName.toLowerCase() !== 'svg' || el.getAttribute('focusable') === 'false')
        || (el.tagName.toLowerCase() === 'img' && el.getAttribute('alt') === '');
      if (words && !hidden) out.iconNames.push({ ...desc(el), icon: el.getAttribute('data-icon'), words: words.slice(0, 40) });   // A-1
      const nm = nameOf(el);
      if (nm && words && key(words).includes(key(nm))) out.iconTwice.push({ ...desc(el), icon: el.getAttribute('data-icon'), name: nm });   // A-2
      const ctl = el.closest(CONTROLS);
      // B-1's inline exception (WCAG 2.5.8, round 2): a link set inline in a paragraph's running text, with words of the
      // paragraph outside it, may stand at the line's height
      const inText = ctl && ctl.matches('a[href]') && getComputedStyle(ctl).display === 'inline' && !!ctl.closest('p')
        && key(seen(ctl.closest('p'))).length > key(seen(ctl)).length + 2;
      if (inText) out.inlineTargets = (out.inlineTargets || 0) + 1;
      if (ctl && rendered(ctl) && !inText) {                                                               // B-1
        const r = ctl.getBoundingClientRect();
        if (r.width < 43.5 || r.height < 43.5) out.iconTargets.push({ ...desc(ctl), icon: el.getAttribute('data-icon'), w: Math.round(r.width * 10) / 10, h: Math.round(r.height * 10) / 10 });
      }
      if (rendered(el)) {                                                                                  // B-3
        const id = el.getAttribute('data-icon');
        let fam = el.getAttribute('data-icon-family');
        if (!fam) {
          out.missingFamily.push({ ...desc(el), icon: id, chapter: (el.closest('section.chapter[id]') || {}).id || null });
          fam = /^U-/.test(id) ? 'utility' : /^CL-0(19|20|21|22)$/.test(id) ? 'pillar' : /^CL-/.test(id) ? 'topic' : /^R-/.test(id) ? 'atlas' : null;
        }
        const px = Math.round(el.getBoundingClientRect().width);
        let ok;
        if (!fam) ok = false;
        else if (ICON_SIZES[fam]) ok = ICON_SIZES[fam].includes(px) || (fam === 'pillar' && px >= 48);
        else if (fam === 'topic' || fam === 'atlas') ok = px >= 48 || (px === 24 && READS_AT_24.includes(id));
        else ok = true;   // encoding glyphs follow System 1's own constants
        if (!ok) out.iconSizes.push({ ...desc(el), icon: id, family: fam || '(none)', px });
      }
    }
    // DR-153: the Fit to window switch stands 44 px tall, measured where it shows and from its minimum height where hidden.
    out.switchHeights = [];
    for (const el of document.querySelectorAll('.fit-switch span')) {   // Apply 1 (FE10-15): each radio's face, all of it the label
      const h = rendered(el) ? el.getBoundingClientRect().height : parseFloat(getComputedStyle(el).minHeight) || 0;
      if (h < 43.5) out.switchHeights.push({ ...desc(el), h: Math.round(h * 10) / 10, shown: rendered(el) });
    }
    const controls = [...document.querySelectorAll(CONTROLS)].filter((el) => !picture(el) && rendered(el) && !window.__sb.vhidden(el));
    for (const el of controls) {
      const vis = seen(el);
      const lb = el.getAttribute('aria-labelledby');
      const name = lb ? lb.split(/\s+/).map((id) => (document.getElementById(id) || {}).textContent || '').join(' ') : el.getAttribute('aria-label');
      if (name !== null && vis && !key(name).startsWith(key(vis))) out.labelInName.push({ ...desc(el), visible: vis.slice(0, 50), name: name.slice(0, 80) });   // A-3
      const namedImage = el.querySelector('img:not([alt=""]), svg[aria-label], svg[aria-labelledby], [role="img"][aria-label]');
      if (!vis && !namedImage && !['input', 'select', 'textarea'].includes(el.tagName.toLowerCase())) {          // A-4
        const nm = key(name || el.getAttribute('title') || '');
        if (!GLYPH_ONLY_OK.includes(nm)) out.controlNames.push({ ...desc(el), name: nm || '(none)' });
      }
    }
    for (const el of document.querySelectorAll('[title]')) {                                                  // A-8
      if (picture(el) || el.namespaceURI === 'http://www.w3.org/2000/svg' && el.tagName.toLowerCase() === 'title') continue;
      const t = el.getAttribute('title').trim(); if (!t) continue;
      const other = el.getAttribute('aria-label') || el.getAttribute('aria-labelledby') || el.getAttribute('alt') || seen(el) || (el.querySelector(':scope > title') || {}).textContent;
      const isNamed = el.matches(CONTROLS + ', img, [role="img"], svg');
      if (isNamed && !other) out.titleOnly.push({ ...desc(el), title: t.slice(0, 60), why: 'its only name is its title' });
      else if (!key(document.body.innerText).includes(key(t)) && !key(other || '').includes(key(t))) out.titleOnly.push({ ...desc(el), title: t.slice(0, 60), why: 'its title holds words found nowhere else' });
    }
    for (const el of document.querySelectorAll('[role="toolbar"] [disabled]')) if (!picture(el)) out.disabled.push({ ...desc(el), why: 'disabled attribute in a toolbar' });   // G-4
    for (const el of document.querySelectorAll('[aria-disabled="true"]')) {
      if (picture(el)) continue;
      const ids = (el.getAttribute('aria-describedby') || '').split(/\s+/).filter(Boolean);
      const why = ids.map((id) => document.getElementById(id)).filter((d) => d && seen(d));
      if (!why.length) out.disabled.push({ ...desc(el), why: 'no visible reason through aria-describedby' });
    }
    // C-5: an on item differs from an off peer by more than color, background and shadow.
    const STATE = '[aria-pressed="true"], [aria-selected="true"], [aria-checked="true"], [aria-current]:not([aria-current="false"])';
    const PROPS = ['fontWeight', 'fontStyle', 'textDecorationLine', 'textDecorationStyle', 'textDecorationThickness', 'borderTopStyle', 'borderBottomStyle', 'borderLeftStyle', 'borderRightStyle', 'borderTopWidth', 'borderBottomWidth', 'borderLeftWidth', 'borderRightWidth', 'outlineStyle', 'textTransform', 'fontSize'];
    const offState = (e) => !e.matches(STATE);
    for (const el of document.querySelectorAll(STATE)) {
      if (picture(el) || !el.matches(CONTROLS)) continue;
      const group = el.parentElement && el.parentElement.matches('li') ? el.parentElement.parentElement : el.parentElement;
      if (!group) continue;
      const peer = [...group.querySelectorAll(el.tagName)].find((e) => e !== el && e.className === el.className && offState(e) && e.closest(el.parentElement.matches('li') ? 'li' : '*').parentElement === (el.parentElement.matches('li') ? group : el.parentElement));
      if (!peer) continue;
      const a = getComputedStyle(el), b = getComputedStyle(peer);
      const diff = PROPS.filter((k) => a[k] !== b[k]);
      const glyph = el.querySelector('[data-icon]') && !peer.querySelector('[data-icon]');
      const pa = getComputedStyle(el, '::before').content + getComputedStyle(el, '::after').content, pb = getComputedStyle(peer, '::before').content + getComputedStyle(peer, '::after').content;
      if (!diff.length && !glyph && pa === pb) out.stateCues.push({ ...desc(el), state: ['aria-pressed', 'aria-selected', 'aria-checked', 'aria-current'].find((x) => el.hasAttribute(x) && el.getAttribute(x) !== 'false'), peer: (peer.textContent || '').trim().slice(0, 30) });
    }
    // E-1 and E-3: nothing moves on its own; a glyph's transition lasts 200 ms or less.
    const secs = (v) => Math.max(0, ...v.split(',').map((x) => (x.trim().endsWith('ms') ? parseFloat(x) / 1000 : parseFloat(x)) || 0));
    for (const el of document.querySelectorAll('animate, animateTransform, animateMotion, set')) out.motion.push({ ...desc(el), why: 'SMIL animation' });
    for (const el of document.querySelectorAll('video[autoplay], audio[autoplay]')) out.motion.push({ ...desc(el), why: 'autoplay' });
    for (const el of document.querySelectorAll('body *')) {
      const cs = getComputedStyle(el);
      if (cs.animationName !== 'none' && /infinite/.test(cs.animationIterationCount)) out.motion.push({ ...desc(el), why: 'an animation that repeats forever' });
      if ((el.matches('[data-icon], [data-icon] *') || el.querySelector(':scope > [data-icon]')) && secs(cs.transitionDuration) > 0.2) out.motion.push({ ...desc(el), why: `a glyph transition of ${cs.transitionDuration}` });
    }
    // D2-402: every mark drawn from its token; every mark token read where chapter 11 is in the page.
    // A-5 (round 2): every step of a tracker says its state in words. A tracker is a drawing with three or more step
    // marks; trackers carry no data-step, so their words are read in the stage's alt text, its status lines and the
    // names inside it. Each state's word must appear as often as its marks (a range such as "steps 1 to 3 done" counts
    // for each step): done, now, not yet, never happened, stopped, and "you can take part now" beside a take-part
    // mark. A live tracker fails without them; a picture's alt describes the picture, so a shortfall there is listed
    // for its owner (as D2-586 phased in the family attribute). Failure plates are skipped.
    const WORDS = { 'S-done': /\bdone\b/gi, 'S-now': /(?<!take part )\bnow\b/gi, 'S-take-part': /\byou can take part now\b/gi, 'S-not-yet': /\bnot yet\b/gi, 'S-never-happened': /\bnever happened\b/gi, 'S-stopped': /\bstopped\b/gi };
    const said = (text, re) => {
      let n = 0;
      for (const m of text.matchAll(re)) {
        // chat 14b (PR-S2, DQ-6): an aside between commas may sit between the steps and their state ("steps 2 and 3, the
        // hearing and the committee vote, never happened"), so the window reaches 140 characters back
        const before = text.slice(Math.max(0, m.index - 140), m.index);
        const tail = '(?:\\D{0,24}|,\\s[^\\d.;:]{1,90},\\s*)$';
        const r = before.match(new RegExp('steps?\\s+(\\d+)\\s+(?:to|through)\\s+(\\d+)' + tail, 'i'));
        // round 1 (chapter 17's maker, item 3): "steps 1 and 2 done" and "steps 1, 3 and 5 done" count each step named
        const l = r ? null : before.match(new RegExp('steps\\s+((?:\\d+\\s*,\\s*)*\\d+)\\s+and\\s+\\d+' + tail, 'i'));
        n += r ? Math.max(1, +r[2] - +r[1] + 1) : l ? l[1].split(',').length + 1 : 1;
      }
      return n;
    };
    out.statePictures = [];
    for (const st of document.querySelectorAll('[data-specimen]')) {
      if (st.closest('.plate--failure')) continue;
      // a plate may draw one row twice, one copy for each screen width, and hide the other: only the copy on screen counts,
      // as only it reaches a reader (round 3, the editor's note on s-01-pieces)
      // chat 14 (QC13b-6): a mark inside a frame's page belongs to the picture, so it never counts, whichever svg holds
      // it; the frame's own svg.oa-app-scale holds the page in its foreignObject without sitting inside it, and once
      // counted every mark the page draws as one live tracker
      const onScreen = (s) => [...s.querySelectorAll('[data-icon-family="status"][data-icon]')].filter((m) => rendered(m) && !window.__sb.framePage(m));
      // 22:07 call: a tracker drawn in a frame's page belongs to the picture; the frame's alt describes it
      const trackers = [...st.querySelectorAll('svg')].filter((s) => !window.__sb.framePage(s) && onScreen(s).length >= 3);
      if (!trackers.length) continue;
      out.stateStages++;
      const marks = trackers.flatMap(onScreen).filter((m) => WORDS[m.getAttribute('data-icon')]);
      const named = [st.getAttribute('aria-label') || '', ...(st.getAttribute('aria-describedby') || '').split(/\s+/).filter(Boolean).map((id) => (document.getElementById(id) || {}).textContent || '')];
      const text = (named.join(' ') + ' ' + st.innerText + ' ' + [...st.querySelectorAll('[aria-label]')].map((e) => e.getAttribute('aria-label')).join(' ')).replace(/\s+/g, ' ');
      const count = {}; for (const m of marks) { const k = m.getAttribute('data-icon'); count[k] = (count[k] || 0) + 1; }
      const short = Object.entries(count).filter(([k, n]) => said(text, WORDS[k]) < n).map(([k, n]) => `${k} ${said(text, WORDS[k])} of ${n}`);
      if (!short.length) continue;
      (st.getAttribute('role') === 'img' ? out.statePictures : out.stateWords).push({ where: st.getAttribute('data-specimen'), short: short.join(', ') });
    }
    // chat 14b (PR-S2, DQ-6): a tracker drawn in a frame's page is the picture's; the frame's alt must say each mark's state,
    // and a shortfall is listed with the image stages', for the plate's owner
    for (const fr of document.querySelectorAll('[data-oa-page-frame]')) {
      if (fr.closest('.plate--failure')) continue;
      const marks = [...fr.querySelectorAll('svg')].filter((s) => window.__sb.framePage(s))
        .map((s) => [...s.querySelectorAll('[data-icon-family="status"][data-icon]')].filter((m) => rendered(m)))
        .filter((ms) => ms.length >= 3).flat().filter((m) => WORDS[m.getAttribute('data-icon')]);
      if (!marks.length) continue;
      out.stateStages++;
      const sv = fr.querySelector('svg[role="img"]');
      const text = ((sv && sv.getAttribute('aria-label')) || '').replace(/\s+/g, ' ');
      const count = {}; for (const m of marks) { const k = m.getAttribute('data-icon'); count[k] = (count[k] || 0) + 1; }
      const short = Object.entries(count).filter(([k, n]) => said(text, WORDS[k]) < n).map(([k, n]) => `${k} ${said(text, WORDS[k])} of ${n}`);
      const st = fr.closest('[data-specimen]');
      if (short.length) out.statePictures.push({ where: `${st ? st.getAttribute('data-specimen') : '?'} frame ${fr.getAttribute('data-oa-page-frame')}`, short: short.join(', ') });
    }
    const probe = document.createElement('div'); probe.style.position = 'absolute'; probe.style.visibility = 'hidden'; document.body.append(probe);
    const val = (expr) => { probe.style.width = expr; return parseFloat(getComputedStyle(probe).width); };
    const got = (el, prop) => parseFloat(getComputedStyle(el).getPropertyValue(prop));
    out.marks.held = !!document.getElementById('icons');
    for (const m of MARKS) {
      const want = val(m.expr);
      const readers = [...document.querySelectorAll(`:is(svg.mk, svg.sx-mk) ${m.reader}`)];
      out.marks.readers[m.token] = readers.length;
      if (out.marks.held && !readers.length) out.marks.unread.push(m.token);
      const kinds = m.kind ? [...document.querySelectorAll(`:is(svg.mk, svg.sx-mk) ${m.kind}`)].filter((el) => !el.closest('.plate--failure')) : [];
      for (const el of new Set([...readers, ...kinds])) {
        if (el.closest('.plate--failure') && !readers.includes(el)) continue;
        const v = got(el, m.prop);
        if (!(Math.abs(v - want) < 0.01)) out.marks.off.push({ token: m.token, where: window.__sb.where(el), prop: m.prop, drawn: v, token_px: want });
      }
    }
    probe.remove();
    return out;
  }, { GLYPH_ONLY_OK, READS_AT_24, ICON_SIZES, MARKS });
}

// D-1 (UX-1): with forced colors on, in dark and light, every glyph part still differs from what lies behind it. A glyph
// part is any [data-icon] or a wordless element inside a control; a <use> counts as one part, with its symbol's paints. One drawn by a CSS background, shadow or image that
// forced colors erases fails, and so does an SVG part whose fill and stroke both match the ground.
async function sbForced(page) {
  await sbInstall(page);
  const mark = await page.evaluate(() => {
    const { rendered, picture, CONTROLS } = window.__sb;
    let n = 0;
    const tag = (el, kind) => { el.setAttribute('data-sb-glyph', kind + ':' + (n++)); };
    for (const el of document.querySelectorAll(`[data-icon], [data-icon] *, :is(${CONTROLS}) *`)) {
      if (picture(el) || !rendered(el)) continue;
      const t = el.tagName.toLowerCase();
      if (el.namespaceURI === 'http://www.w3.org/2000/svg') { if (['path', 'line', 'circle', 'rect', 'polyline', 'polygon', 'ellipse', 'use'].includes(t)) tag(el, 'svg'); continue; }
      if ((el.textContent || '').trim() || el.querySelector('svg, img')) continue;
      const cs = getComputedStyle(el); const c = window.__sb.parse(cs.backgroundColor);
      if ((c && c.a > 0) || cs.backgroundImage !== 'none' || cs.boxShadow !== 'none') tag(el, 'css');
    }
    // how far each part stands out from its ground with the page's own colors
    for (const el of document.querySelectorAll('[data-sb-glyph]')) el.setAttribute('data-sb-normal', String(window.__sbContrast(el)));
    return { n, uses: document.querySelectorAll('use[data-sb-glyph]').length };
  });
  const out = { glyphParts: mark.n, useParts: mark.uses, erased: [], wordmark: [] };
  for (const scheme of ['dark', 'light']) {
    await page.emulateMedia({ forcedColors: 'active', colorScheme: scheme });
    await page.waitForTimeout(50);
    // CA-S16 (round 3): the masthead wordmark draws in one color under forced colors, ampersand included
    out.wordmark.push(...await page.evaluate((scheme) => {
      const bad = [];
      for (const svg of document.querySelectorAll('.masthead svg.wm')) {
        if (!window.__sb.rendered(svg)) continue;
        const inks = new Set();
        for (const el of svg.querySelectorAll('path, rect, circle, polygon, use')) {
          const cs = getComputedStyle(el);
          if (cs.fill !== 'none') inks.add(cs.fill);
          if (cs.stroke !== 'none' && parseFloat(cs.strokeWidth) > 0) inks.add(cs.stroke);
        }
        if (inks.size > 1) bad.push({ where: 'masthead', scheme, wordmark: svg.getAttribute('class'), inks: [...inks] });
      }
      return bad;
    }, scheme));
    const r = await page.evaluate((scheme) => {
      const { desc } = window.__sb;
      const bad = [];
      for (const el of document.querySelectorAll('[data-sb-glyph]')) {
        const before = parseFloat(el.getAttribute('data-sb-normal')), now = window.__sbContrast(el);
        if (before >= 1.5 && now < 1.5) bad.push({ ...desc(el.closest('[data-icon]') || el), scheme, drawnBy: el.getAttribute('data-sb-glyph').startsWith('css') ? 'CSS background' : 'SVG fill or stroke', contrast: Math.round(before * 100) / 100 + ' to ' + Math.round(now * 100) / 100 });
      }
      return bad;
    }, scheme);
    out.erased.push(...r);
  }
  await page.emulateMedia({ forcedColors: 'none', colorScheme: 'light' });
  await page.evaluate(() => document.querySelectorAll('[data-sb-glyph]').forEach((el) => { el.removeAttribute('data-sb-glyph'); el.removeAttribute('data-sb-normal'); }));
  return out;
}

// E-2: under prefers-reduced-motion every animation and transition resolves to none or 0 s.
async function sbReduced(page) {
  await page.emulateMedia({ reducedMotion: 'reduce' });
  await page.waitForTimeout(50);
  await sbInstall(page);
  const r = await page.evaluate(() => {
    const secs = (v) => Math.max(0, ...v.split(',').map((x) => (x.trim().endsWith('ms') ? parseFloat(x) / 1000 : parseFloat(x)) || 0));
    const bad = [];
    for (const el of document.querySelectorAll('body *')) {
      const cs = getComputedStyle(el);
      if (cs.animationName !== 'none' && secs(cs.animationDuration) > 0) bad.push({ ...window.__sb.desc(el), why: `animation ${cs.animationName} ${cs.animationDuration}` });
      else if (secs(cs.transitionDuration) > 0 && cs.transitionProperty !== 'none') bad.push({ ...window.__sb.desc(el), why: `transition ${cs.transitionProperty} ${cs.transitionDuration}` });
    }
    return bad;
  });
  await page.emulateMedia({ reducedMotion: 'no-preference' });
  return r;
}

// F-1 and F-3: with SC 1.4.12's text spacing, and then with text at 200 percent, no control clips its words, no glyph
// overlaps its word, and (with the spacing) the page does not scroll sideways.
async function sbSpacing(page, modes = ['spacing', 'zoom'], zoomScroll = false) {
  await sbInstall(page);
  const pass = async (mode) => {
    await page.evaluate((mode) => {
      const st = document.createElement('style'); st.id = 'sb-spacing';
      st.textContent = mode === 'spacing'
        ? '* { line-height: 1.5 !important; letter-spacing: 0.12em !important; word-spacing: 0.16em !important } p { margin-bottom: 2em !important }'
        : 'html { font-size: 200% !important }';
      document.head.append(st);
    }, mode);
    await page.waitForTimeout(150);
    // the shell sizes its frames on resize; a reader who sets a larger text size reloads or resizes, so it runs here too
    if (mode === 'zoom' && zoomScroll) { await page.evaluate(() => window.dispatchEvent(new Event('resize'))); await page.waitForTimeout(400); }
    const r = await page.evaluate(({ mode, zoomScroll }) => {
      const { rendered, picture, CONTROLS, desc, vhidden } = window.__sb;
      const bad = [];
      for (const el of document.querySelectorAll(CONTROLS)) {
        if (picture(el) || !rendered(el) || el.matches('.skip') || el.closest('[aria-hidden="true"]')) continue;
        // Apply 1, fix turn (the four-width run of December 10, 2026): a link drawn at 1 px until it takes focus, such as
        // "Skip this specimen" (FE10-21), is read as a reader meets it, with focus on it. At 1 px it clips by design, so
        // the test flagged all six correct links and never read the box a keyboard reader sees. A link that stays at
        // 1 px with focus on it is still read as it stands, and still fails.
        const onFocus = el.matches('a[href]') && vhidden(el);
        if (onFocus) el.focus({ preventScroll: true });
        const cs = getComputedStyle(el);
        const clipsX = /hidden|clip/.test(cs.overflowX) && el.scrollWidth > el.clientWidth + 1;
        const clipsY = /hidden|clip/.test(cs.overflowY) && el.scrollHeight > el.clientHeight + 1;
        if (onFocus) el.blur();
        if (clipsX || clipsY) bad.push({ ...desc(el), mode, why: onFocus ? 'clips its words when it takes focus' : 'clips its words' });
        const g = el.querySelector('[data-icon]');
        if (g && rendered(g)) {
          const gb = g.getBoundingClientRect(); const range = document.createRange();
          for (const n of el.childNodes) if (n.nodeType === 3 && n.textContent.trim()) {
            range.selectNodeContents(n);
            for (const t of range.getClientRects()) if (t.left < gb.right - 0.5 && t.right > gb.left + 0.5 && t.top < gb.bottom - 0.5 && t.bottom > gb.top + 0.5) { bad.push({ ...desc(el), mode, why: 'its glyph overlaps its word' }); break; }
          }
        }
      }
      if ((mode === 'spacing' || zoomScroll) && document.documentElement.scrollWidth > window.innerWidth + 1) {
        // round 1 (the accessibility lead's item 1): name what pushes the page wide, innermost first: an element whose
        // right edge passes the screen, with no box around it that scrolls or clips, and no child that passes it further
        const W = window.innerWidth + 1;
        const free = (el) => { for (let e = el.parentElement; e && e !== document.body; e = e.parentElement) { const ox = getComputedStyle(e).overflowX; if (/auto|scroll|hidden|clip/.test(ox)) return false; } return true; };
        const past = [...document.querySelectorAll('body *')].filter((el) => { const r = el.getBoundingClientRect(); return r.width && r.right > W && free(el); });
        const inner = past.filter((el) => !past.some((o) => o !== el && el.contains(o)));
        const name = (el) => { const st = el.closest('[data-specimen]'); const sec = el.closest('section[id]'); return { where: st ? st.getAttribute('data-specimen') : sec ? '#' + sec.id : 'page', el: el.tagName.toLowerCase() + (typeof el.className === 'string' && el.className ? '.' + el.className.trim().split(/\s+/).slice(0, 2).join('.') : ''), right: Math.round(el.getBoundingClientRect().right), text: (el.textContent || '').replace(/\s+/g, ' ').trim().slice(0, 40) }; };
        bad.push({ where: 'page', mode, why: `scrolls sideways (${document.documentElement.scrollWidth} px)`, culprits: inner.slice(0, 4).map(name) });
      }
      // a masthead control pushed past either edge cannot be reached: past the left edge no scroll brings it back
      if (zoomScroll) for (const el of document.querySelectorAll('.masthead a, .masthead button')) {
        if (!rendered(el)) continue; const r = el.getBoundingClientRect();
        if (r.left < -1 || r.right > window.innerWidth + 1) bad.push({ ...desc(el), mode, why: `a masthead control off the screen (${Math.round(r.left)} to ${Math.round(r.right)} px)` });
      }
      document.getElementById('sb-spacing').remove();
      return bad;
    }, { mode, zoomScroll });
    if (mode === 'zoom' && zoomScroll) { await page.evaluate(() => window.dispatchEvent(new Event('resize'))); await page.waitForTimeout(400); }
    await page.waitForTimeout(150);
    return r;
  };
  const out = [];
  for (const m of modes) out.push(...(await pass(m)));
  return out;
}

// CA-M2 (round 3): B-1 for a control that shows only after a reader types, such as a search field's Clear. Each text
// field in a live specimen takes one letter from the keyboard; every control holding a glyph that came into view is
// measured; the field then goes back to what it held. The check runs after every other one at its width.
async function sbTyped(page) {
  await sbInstall(page);
  const n = await page.evaluate(() => {
    const { picture, rendered } = window.__sb;
    const sel = ['input:not([type])', 'input[type="text"]', 'input[type="search"]', '[role="searchbox"]'].map((x) => '[data-specimen] ' + x).join(', ');
    const fields = [...document.querySelectorAll(sel)].filter((el) => !picture(el) && rendered(el) && !el.disabled && !el.readOnly);
    fields.forEach((el, i) => el.setAttribute('data-sb-type', String(i)));
    return fields.length;
  });
  const out = { fields: n, shown: [], small: [] };
  for (let i = 0; i < n; i++) {
    const was = await page.evaluate((i) => {
      const f = document.querySelector(`[data-sb-type="${i}"]`); const st = f.closest('[data-specimen]');
      st.querySelectorAll(window.__sb.CONTROLS).forEach((c) => c.setAttribute('data-sb-was', window.__sb.rendered(c) ? '1' : '0'));
      return f.value;
    }, i);
    const loc = page.locator(`[data-sb-type="${i}"]`);
    await loc.scrollIntoViewIfNeeded();
    await loc.focus();
    await page.keyboard.press('End');
    await page.keyboard.type('a');
    await page.waitForTimeout(150);
    const r = await page.evaluate((i) => {
      const { rendered, desc } = window.__sb;
      const st = document.querySelector(`[data-sb-type="${i}"]`).closest('[data-specimen]');
      const shown = [], small = [];
      for (const c of st.querySelectorAll('[data-sb-was="0"]')) {
        if (!rendered(c) || !c.querySelector('[data-icon]')) continue;
        const b = c.getBoundingClientRect(); const w = Math.round(b.width * 10) / 10, h = Math.round(b.height * 10) / 10;
        shown.push({ ...desc(c), w, h });
        if (b.width < 43.5 || b.height < 43.5) small.push({ ...desc(c), icon: c.querySelector('[data-icon]').getAttribute('data-icon'), w, h, after: 'typing one letter' });
      }
      st.querySelectorAll('[data-sb-was]').forEach((c) => c.removeAttribute('data-sb-was'));
      return { shown, small };
    }, i);
    out.shown.push(...r.shown); out.small.push(...r.small);
    await loc.fill(was);
    await page.waitForTimeout(100);
  }
  await page.evaluate(() => { document.querySelectorAll('[data-sb-type]').forEach((el) => el.removeAttribute('data-sb-type')); if (document.activeElement && document.activeElement.blur) document.activeElement.blur(); window.scrollTo(0, 0); });
  return out;
}

// DR-203 (stage C): the code a builder copies draws what the guide shows. Each code plate's panels are read as Copy
// gives them, pasted into a page that holds the brand's fonts, tokens.css (as the page's own download carries it) and
// body { margin: 0; font: var(--oa-type-body) }, at the same place on the screen as the live stage, and both are
// captured. The masthead and rail are hidden while the guide is captured, so nothing overlaps a stage.
// Round 1 (D2-1470): codeMatch runs on a fresh page, so no earlier check's hover, focus or scroll leaves a trace. A stage
// taller than the window is captured whole: the window grows to hold it, its top is scrolled to a whole pixel, and the
// pasted page sets the same fractional offset on both axes, so both captures fall on the same sub-pixel phase (of five
// phases tried on the tall stages, the measured one matched best every time). What may still differ, measured on the 56
// live stages of the newest build at 1440 and 390 px:
//   antialiasing on curved and diagonal edges, up to 49 of 255: a pixel may differ by EDGE_TOL or less where the guide's
//     own capture has an edge there (in its 3 by 3 neighbourhood some channel spans EDGE_SPAN or more: a red edge against
//     a dark keyline can span 160 in red and under 48 in luminance);
//   the capture's outer ring of pixels, which a stage ending between two pixels blends with whatever lies outside it;
//   a straight edge rounded one device pixel the other way deep in a 9 MB page, where Chromium's positions lose sub-pixel
//     precision: up to EDGE_ROWS whole rows or columns whose pixels match the other capture one pixel up, down or across.
// Anything else is drift: a larger difference on a flat area, more shifted rows, or a different size.
// Round 2 (call 14, CA-S1; amends D2-1519 and D2-1526): the edge tolerance is 49, the measured antialiasing maximum; at 64
// a table's secondary words drawn in the wrong token passed. A thin mark's color sits wholly in edge pixels, so no pixel
// tolerance can police it, and the check also compares the computed style of every element of the live stage with the
// same element of the pasted copy, in document order: STYLE_PROPS below, any difference failing, and the count of
// elements too (so a build that adds markup to a live stage, as CA-S6 found, fails).
const EDGE_TOL = 49;
const STYLE_PROPS = ['color', 'background-color', 'border-top-color', 'border-right-color', 'border-bottom-color', 'border-left-color',
  'border-top-width', 'border-right-width', 'border-bottom-width', 'border-left-width', 'outline-color', 'fill', 'stroke',
  'font-family', 'font-size', 'font-weight', 'letter-spacing', 'line-height'];
const styleList = ([sel, props]) => {
  const root = document.querySelector(sel);
  if (!root) return null;
  return [...root.querySelectorAll('*')].map((el) => { const cs = getComputedStyle(el); return [el.tagName.toLowerCase(), props.map((p) => cs.getPropertyValue(p))]; });
};
const EDGE_SPAN = 48;
const EDGE_ROWS = 4;
async function codeMatch(page) {
  const plates = await page.evaluate(() => [...document.querySelectorAll('.plate--code[data-code-set]')].map((f) => {
    const text = (lang) => { const pre = f.querySelector(`.code-panel[data-code-lang="${lang}"] pre`); return pre ? pre.textContent : null; };
    return { set: f.getAttribute('data-code-set'), html: text('html'), css: text('css'), js: text('js'),
      themes: [...f.querySelectorAll('.code-stage .code-root')].map((r) => r.closest('.code-stage').getAttribute('data-code-theme')) };
  }));
  const out = { plates: plates.length, stages: 0, styled: 0, results: [], bad: [], tolerance: { edge: EDGE_TOL, span: EDGE_SPAN, rows: EDGE_ROWS } };
  if (!plates.length) return out;
  const env = await page.evaluate(() => {
    const a = document.getElementById('tokens-download'); const href = a ? a.getAttribute('href') : '';
    const b64 = href.split(',')[1] || '';
    const tokens = b64 ? new TextDecoder().decode(Uint8Array.from(atob(b64), (c) => c.charCodeAt(0))) : '';
    const fonts = [...document.querySelectorAll('link[rel="stylesheet"]')].map((l) => l.href).filter((h) => /fonts\.googleapis/.test(h));
    // Gate 2: a page that carries its fonts hands the pasted copy the same files, so neither asks a server for type
    const own = document.getElementById('oa-fonts');
    return { tokens, fonts, fontCss: own ? own.textContent : '' };
  });
  if (!env.tokens) { out.bad.push({ set: '*', why: 'the page carries no tokens.css download to paste beside the code' }); return out; }
  const hide = await page.addStyleTag({ content: '.masthead, .rail { visibility: hidden !important } html { scroll-behavior: auto !important }' });
  await page.mouse.move(0, 0);
  await page.evaluate(() => { if (document.activeElement && document.activeElement.blur) document.activeElement.blur(); });
  const vp = page.viewportSize();
  const harness = await page.context().newPage();
  for (const pl of plates) {
    for (const theme of pl.themes) {
      const sel = `.plate--code[data-code-set="${pl.set}"] .code-stage[data-code-theme="${theme}"] .code-root`;
      const h = await page.evaluate((sel) => Math.ceil(document.querySelector(sel).getBoundingClientRect().height), sel);
      const tall = h + 96 > vp.height;
      if (tall) { await page.setViewportSize({ width: vp.width, height: h + 96 }); await page.waitForTimeout(400); }
      const box = await page.evaluate((sel) => {
        const r = document.querySelector(sel);
        // the stage's top 48 px under the window's top, on a whole scroll position
        const top = r.getBoundingClientRect().top + window.scrollY;
        window.scrollTo(0, Math.max(0, Math.floor(top) - 48));
        const b = r.getBoundingClientRect();
        return { x: b.left, y: b.top, w: b.width, h: b.height, top, scroll: window.scrollY };
      }, sel);
      await page.waitForTimeout(60);
      const a = await page.locator(sel).screenshot();
      const fx = ((box.x % 1) + 1) % 1, fy = ((box.y % 1) + 1) % 1;
      await harness.setViewportSize(tall ? { width: vp.width, height: h + 96 } : vp);
      const js = pl.js ? `<script>${pl.js}<\/script>` : '';
      // the pasted copy 48 px from the top at the stage's own sub-pixel place; with deep set, at the stage's own page depth
      // and scrolled as the stage was, for QC14d-1's second look below
      const draw = async (deep) => {
        const mt = deep ? box.top : 48 + fy;
        await harness.setContent(`<!doctype html><html lang="en" data-oa-theme="${theme}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">`
          + (env.fontCss ? `<style>${env.fontCss}</style>` : env.fonts.map((u) => `<link rel="stylesheet" href="${u}">`).join('')) + `<style>${env.tokens}</style><style>body { margin: 0; font: var(--oa-type-body) }</style>`
          + `<style>${pl.css || ''}</style></head><body><div id="oa-harness" style="display:flow-root;width:${box.w}px;margin:${mt}px 0 0 ${Math.floor(box.x) + fx}px">${pl.html || ''}</div>${js}</body></html>`, { waitUntil: 'networkidle' });
        await harness.evaluate(() => document.fonts.ready);
        if (deep) await harness.evaluate((y) => window.scrollTo(0, y), box.scroll);
        await harness.mouse.move(0, 0);
      };
      await draw(false);
      // round 2 (CA-S1): the computed styles, element by element; a landmark the live stage draws as a group keeps its styles
      const sa = await page.evaluate(styleList, [sel, STYLE_PROPS]);
      const sb = await harness.evaluate(styleList, ['#oa-harness', STYLE_PROPS]);
      let styleOff = null;
      if (!sa || !sb || sa.length !== sb.length) styleOff = `${sa ? sa.length : 0} element(s) in the live stage, ${sb ? sb.length : 0} in the pasted copy`;
      else for (let i = 0; i < sa.length && !styleOff; i++) for (let k = 0; k < STYLE_PROPS.length; k++) {
        if (sa[i][1][k] !== sb[i][1][k]) { styleOff = `element ${i + 1} (${sa[i][0]}): ${STYLE_PROPS[k]} is ${sa[i][1][k]} in the live stage, ${sb[i][1][k]} pasted`; break; }
      }
      out.styled = (out.styled || 0) + (sa ? sa.length : 0);
      if (styleOff) out.bad.push({ set: pl.set, theme, why: `computed styles differ: ${styleOff}` });
      const b = await harness.locator('#oa-harness').screenshot();
      if (tall) { await page.setViewportSize(vp); await page.waitForTimeout(150); }
      out.stages++;
      if (Buffer.compare(a, b) === 0) { out.results.push({ set: pl.set, theme, same: true, w: Math.round(box.w), h: Math.round(box.h), tall }); continue; }
      const diff = (bb) => harness.evaluate(async ([x64, y64, tol, span]) => {
        const load = (s) => new Promise((res, rej) => { const i = new Image(); i.onload = () => res(i); i.onerror = rej; i.src = 'data:image/png;base64,' + s; });
        const [x, y] = await Promise.all([load(x64), load(y64)]);
        if (x.width !== y.width || x.height !== y.height) return { size: `${x.width} by ${x.height} in the guide, ${y.width} by ${y.height} pasted` };
        const W = x.width, H = x.height;
        const c = document.createElement('canvas'); c.width = W; c.height = H; const g = c.getContext('2d', { willReadFrequently: true });
        g.drawImage(x, 0, 0); const dx = g.getImageData(0, 0, W, H).data;
        g.clearRect(0, 0, W, H); g.drawImage(y, 0, 0); const dy = g.getImageData(0, 0, W, H).data;
        const near = (i, j) => Math.max(Math.abs(dx[i] - dy[j]), Math.abs(dx[i + 1] - dy[j + 1]), Math.abs(dx[i + 2] - dy[j + 2])) <= tol;
        const nearBack = (j, i) => Math.max(Math.abs(dy[j] - dx[i]), Math.abs(dy[j + 1] - dx[i + 1]), Math.abs(dy[j + 2] - dx[i + 2])) <= tol;
        let n = 0, max = 0, flat = 0, big = 0, ring = 0, firstOff = null;
        const rows = new Set(), cols = new Set();
        for (let py = 0; py < H; py++) for (let px = 0; px < W; px++) {
          const i = (py * W + px) * 4;
          const m = Math.max(Math.abs(dx[i] - dy[i]), Math.abs(dx[i + 1] - dy[i + 1]), Math.abs(dx[i + 2] - dy[i + 2]));
          if (!m) continue;
          n++; if (m > max) max = m;
          if (px === 0 || py === 0 || px === W - 1 || py === H - 1) { ring++; continue; }
          if (m > tol) {
            // round 2: a straight edge a row apart is matched either way, the guide's pixel in the copy's rows above and below
            // or the copy's pixel in the guide's, each with its diagonal neighbours: an underline a row lower can uncover a
            // descender in one capture and cover it in the other (c-18-link at 1440 px, three pixels 82 to 150 apart)
            const up = i - W * 4, dn = i + W * 4;
            const vs = [up, dn].concat(px > 0 ? [up - 4, dn - 4] : [], px < W - 1 ? [up + 4, dn + 4] : []).filter((k) => k >= 0 && k < dx.length);
            if (vs.some((k) => near(i, k) || nearBack(i, k))) { rows.add(py); continue; }
            if (near(i, i - 4) || near(i, i + 4)) { cols.add(px); continue; }
          }
          // an edge is where any channel changes across the 3 by 3 neighbourhood: Pillar Red against its Charcoal keyline
          // spans 160 in red and only 43 in luminance (the tracker's take-part disc at 360 px, round 1 final check)
          const lo = [255, 255, 255], hi = [0, 0, 0];
          for (let oy = -1; oy <= 1; oy++) for (let ox = -1; ox <= 1; ox++) {
            const qx = px + ox, qy = py + oy; if (qx < 0 || qy < 0 || qx >= W || qy >= H) continue;
            const k = (qy * W + qx) * 4;
            for (let c = 0; c < 3; c++) { if (dx[k + c] < lo[c]) lo[c] = dx[k + c]; if (dx[k + c] > hi[c]) hi[c] = dx[k + c]; }
          }
          const edge = Math.max(hi[0] - lo[0], hi[1] - lo[1], hi[2] - lo[2]);
          if (m > tol) { big++; if (!firstOff) firstOff = { x: px, y: py, by: m }; }
          else if (edge < span) { flat++; if (!firstOff) firstOff = { x: px, y: py, by: m, flat: true }; }
        }
        return { pixels: n, max, total: W * H, flat, big, ring, shiftedRows: rows.size, shiftedCols: cols.size, firstOff };
      }, [a.toString('base64'), bb.toString('base64'), EDGE_TOL, EDGE_SPAN]);
      const within = (r) => !r.size && r.big === 0 && r.flat === 0 && r.shiftedRows <= EDGE_ROWS && r.shiftedCols <= EDGE_ROWS;
      let d = await diff(b);
      let edgesOnly = within(d), nudge = null;
      // QC14d-1 (chat 15b): deep in a 15 MB page Chromium rounds a live stage's straight edges from single-precision
      // positions that a copy drawn 48 px from its own top never meets (D4-1034: c-18-tracker's dark stage at 390 px,
      // 1.73 million px down, 1 row and 6 columns a pixel apart). When the only differences are such shifted rows and
      // columns, the copy is drawn again at the stage's own page depth and scrolled as the stage was, and that drawing
      // counts. The copy is drawn at the top first because at depth a flat area can differ too (c-18-button, D4-1034), so
      // only a stage that already differs by shifted edges alone takes the second look. A difference on a flat area, a
      // larger difference, a size and the computed styles stay as strict as before.
      if (!edgesOnly && !d.size && d.big === 0 && d.flat === 0) {
        await draw(true);
        const bn = await harness.locator('#oa-harness').screenshot();
        const dn = Buffer.compare(a, bn) === 0 ? { pixels: 0, max: 0, total: d.total, flat: 0, big: 0, ring: 0, shiftedRows: 0, shiftedCols: 0 } : await diff(bn);
        if (within(dn)) { d = { ...dn, atTop: { pixels: d.pixels, shiftedRows: d.shiftedRows, shiftedCols: d.shiftedCols } }; edgesOnly = true; nudge = 'drawn at the stage\'s own depth'; }
      }
      out.results.push({ set: pl.set, theme, same: false, edgesOnly, tall, nudge, ...d });
      if (!edgesOnly) out.bad.push({ set: pl.set, theme, why: d.size ? `draws ${d.size}` : `${d.pixels} of ${d.total} pixels differ, by up to ${d.max} of 255; ${d.big} by more than ${EDGE_TOL} off an edge shift, ${d.flat} on a flat area, ${d.shiftedRows} row(s) and ${d.shiftedCols} column(s) a pixel apart; first at ${JSON.stringify(d.firstOff)}` });
    }
  }
  await harness.close();
  await hide.evaluate((el) => el.remove());
  return out;
}

// codeMatch on a page of its own, loaded fresh (D2-1470)
async function codeMatchFresh(ctx, file) {
  const page = await ctx.newPage();
  await page.goto('file://' + file, { waitUntil: 'load', timeout: NAV_TIMEOUT }); await atRest(page);
  await page.waitForLoadState('networkidle', { timeout: 15000 }).catch(() => {});   // the fonts' requests may linger; the page itself has loaded
  await page.evaluate(() => document.fonts.ready);
  await page.waitForTimeout(300);
  const r = await codeMatch(page);
  await page.close();
  return r;
}

// D2-1133 (stage C): the guide forces light under tokens.css's dark theme (DR-204). The page is read once with the
// device set to light, then again with it set to dark; every element must compute the same. The light reading stays in
// the page, so only the differences cross back.
const DARK_PROPS = ['color', 'background-color', 'background-image', 'border-top-color', 'border-right-color', 'border-bottom-color',
  'border-left-color', 'outline-color', 'text-decoration-color', 'fill', 'stroke', 'stop-color', 'box-shadow', 'color-scheme', 'caret-color', 'accent-color'];
async function lightOnDark(page) {
  const read = () => page.evaluate((props) => {
    const els = [document.documentElement, ...document.querySelectorAll('body, body *')];
    return els.map((el) => { const cs = getComputedStyle(el); return props.map((k) => cs.getPropertyValue(k)).join('|'); });
  }, DARK_PROPS);
  await page.emulateMedia({ colorScheme: 'light' });
  await page.evaluate(() => new Promise((r) => requestAnimationFrame(() => r())));
  await page.evaluate((props) => {
    const els = [document.documentElement, ...document.querySelectorAll('body, body *')];
    window.__oaLight = els.map((el) => { const cs = getComputedStyle(el); return props.map((k) => cs.getPropertyValue(k)).join('|'); });
  }, DARK_PROPS);
  await page.emulateMedia({ colorScheme: 'dark' });
  await page.evaluate(() => new Promise((r) => requestAnimationFrame(() => r())));
  const r = await page.evaluate((props) => {
    const els = [document.documentElement, ...document.querySelectorAll('body, body *')];
    const light = window.__oaLight || [];
    const de = document.documentElement;
    const out = { elements: els.length, attribute: de.getAttribute('data-oa-theme'), scheme: getComputedStyle(de).colorScheme,
      dark: matchMedia('(prefers-color-scheme: dark)').matches, changed: [] };
    if (light.length !== els.length) { out.changed.push({ where: 'page', why: `element count ${light.length} with the device light, ${els.length} dark` }); return out; }
    const where = (el) => { const st = el.closest && el.closest('[data-specimen]'); const sec = el.closest && el.closest('section[id]'); return st ? st.getAttribute('data-specimen') : sec ? '#' + sec.id : el.tagName.toLowerCase(); };
    for (let i = 0; i < els.length; i++) {
      const cs = getComputedStyle(els[i]); const now = props.map((k) => cs.getPropertyValue(k));
      const was = light[i].split('|');
      const k = now.findIndex((v, j) => v !== was[j]);
      if (k >= 0) out.changed.push({ where: where(els[i]), el: els[i].tagName.toLowerCase() + (els[i].className && typeof els[i].className === 'string' ? '.' + els[i].className.split(' ')[0] : ''), prop: props[k], light: was[k].slice(0, 60), dark: now[k].slice(0, 60) });
    }
    delete window.__oaLight;
    return out;
  }, DARK_PROPS);
  await page.emulateMedia({ colorScheme: 'light' });
  return r;
}

// G-3 and G-2 for the phone menu: Menu opens the dialog with focus inside it; Tab stays inside and in view; Escape and
// Close each shut it and return focus to Menu.
async function sbMenu(page) {
  const has = await page.evaluate(() => { const b = document.getElementById('menubtn'); return !!(b && b.getBoundingClientRect().width && getComputedStyle(b).display !== 'none'); });
  if (!has) return null;
  const out = { problems: [] };
  const state = () => page.evaluate(() => {
    const m = document.getElementById('menu'), b = document.getElementById('menubtn'), a = document.activeElement;
    const inside = !!(a && a.closest && a.closest('#menu'));
    let inView = true;
    if (inside && a !== m) { const r = a.getBoundingClientRect(), d = m.getBoundingClientRect(); inView = r.top >= d.top - 1 && r.bottom <= d.bottom + 1 && r.height > 0; }
    return { open: !!m.open, expanded: b.getAttribute('aria-expanded'), inside, onMenu: a === b, outside: a && a !== document.body && !inside ? (a.textContent || a.tagName).trim().slice(0, 30) : null, inView, at: a ? (a.textContent || a.tagName).trim().slice(0, 30) : null };
  });
  for (const via of ['Escape', 'Close']) {
    await page.evaluate(() => { window.scrollTo(0, 0); document.getElementById('menubtn').focus(); });
    await page.keyboard.press('Enter'); await page.waitForTimeout(150);
    let s = await state();
    if (!s.open || s.expanded !== 'true' || !s.inside) out.problems.push(`Menu did not open with focus inside (${JSON.stringify(s)})`);
    for (let i = 0; i < 40 && s.open; i++) {
      await page.keyboard.press('Tab'); s = await state();
      if (s.outside) { out.problems.push(`Tab left the open menu for "${s.outside}"`); break; }
      if (!s.inView) { out.problems.push(`focus sat out of view in the menu on "${s.at}"`); break; }
    }
    if (via === 'Escape') await page.keyboard.press('Escape');
    else { await page.evaluate(() => document.querySelector('#menu .menu-close').focus()); await page.keyboard.press('Enter'); }
    await page.waitForTimeout(150);
    s = await state();
    if (s.open || s.expanded !== 'false') out.problems.push(`${via} did not close the menu (${JSON.stringify(s)})`);
    else if (!s.onMenu) out.problems.push(`${via} closed the menu but focus went to "${s.at}", not Menu`);
  }
  await page.evaluate(() => { const m = document.getElementById('menu'); if (m.open) m.close(); document.activeElement && document.activeElement.blur && document.activeElement.blur(); window.scrollTo(0, 0); });
  return out;
}

function sbFailures(b, width) {
  const f = []; const add = (key, msg) => f.push({ key, msg: `${width}: ${msg}` });
  const first = (xs) => JSON.stringify(xs[0]);
  const a = b.audit;
  if (a.iconNames.length) add('iconNames', `${a.iconNames.length} glyph(s) beside their word but not hidden (A-1), first: ${first(a.iconNames)}`);
  if (a.iconTwice.length) add('iconNames', `${a.iconTwice.length} glyph(s) whose name repeats the words beside them (A-2), first: ${first(a.iconTwice)}`);
  if (a.switchHeights.length) add('iconTargets', `${a.switchHeights.length} Fit to window button(s) under 44 px tall (DR-153), first: ${first(a.switchHeights)}`);
  if (a.iconTargets.length) add('iconTargets', `${a.iconTargets.length} control(s) holding a glyph under 44 by 44 px (B-1), first: ${first(a.iconTargets)}`);
  const noFamily = a.missingFamily.filter((m) => REQUIRE_FAMILY === true || (Array.isArray(REQUIRE_FAMILY) && REQUIRE_FAMILY.includes(m.chapter)));
  if (noFamily.length) add('iconSizes', `${noFamily.length} glyph(s) without data-icon-family (D2-517) in ${[...new Set(noFamily.map((m) => '#' + m.chapter))].join(', ')}, first: ${first(noFamily)}`);
  if (a.iconSizes.length) add('iconSizes', `${a.iconSizes.length} glyph(s) at a size their family does not use (B-3), first: ${first(a.iconSizes)}`);
  if (a.labelInName.length) add('labelInName', `${a.labelInName.length} control(s) whose name does not start with their visible words (A-3), first: ${first(a.labelInName)}`);
  if (a.controlNames.length) add('controlNames', `${a.controlNames.length} control(s) with a glyph and no visible word, off the allowed list (A-4), first: ${first(a.controlNames)}`);
  if (a.titleOnly.length) add('titleOnly', `${a.titleOnly.length} title attribute(s) carrying a meaning nothing else carries (A-8), first: ${first(a.titleOnly)}`);
  if (a.disabled.length) add('disabledControls', `${a.disabled.length} unavailable control(s) without a focusable state and a visible reason (G-4), first: ${first(a.disabled)}`);
  if (a.stateCues.length) add('stateCues', `${a.stateCues.length} on state(s) told from off by color alone (C-5), first: ${first(a.stateCues)}`);
  if (a.stateWords.length) add('stateWords', `${a.stateWords.length} stage(s) whose step marks lack their state in words (A-5), first: ${first(a.stateWords)}`);
  if (a.motion.length) add('motion', `${a.motion.length} moving or slow glyph element(s) (E-1, E-3), first: ${first(a.motion)}`);
  if (a.marks.off.length) add('markTokens', `${a.marks.off.length} mark(s) drawn off their token (D2-402), first: ${first(a.marks.off)}`);
  if (a.marks.unread.length) add('markTokens', `mark token(s) with no reader on the page: ${a.marks.unread.join(', ')}`);
  if (b.forced && b.forced.erased.length) add('forcedGlyphs', `${b.forced.erased.length} glyph part(s) that forced colors erases (D-1, UX-1), first: ${first(b.forced.erased)}`);
  if (b.forced && b.forced.wordmark && b.forced.wordmark.length) add('forcedWordmark', `the masthead wordmark draws in more than one color under forced colors (CA-S16), first: ${first(b.forced.wordmark)}`);
  if (b.reduced && b.reduced.length) add('reducedMotion', `${b.reduced.length} element(s) still moving under reduced motion (E-2), first: ${first(b.reduced)}`);
  if (b.spacing && b.spacing.length) add('textSpacing', `${b.spacing.length} clip, overlap or sideways scroll with text spacing or 200 percent text (F-1, F-3), first: ${first(b.spacing)}`);
  if (b.menu && b.menu.problems.length) add('menuDialog', `the phone menu (G-2, G-3): ${b.menu.problems.join('; ')}`);
  return f;
}

async function runAxe(page) {
  if (!AXE) return null;
  await page.addScriptTag({ path: AXE });
  return page.evaluate(async () => {
    const tags = ['wcag2a', 'wcag2aa', 'wcag21a', 'wcag21aa', 'wcag22aa'];
    const fmt = (r) => r.violations.map((v) => ({ id: v.id, impact: v.impact, nodes: v.nodes.length, sample: v.nodes[0] && v.nodes[0].target.join(' ') }));
    const a = await window.axe.run(document, { runOnly: { type: 'tag', values: tags }, rules: { 'color-contrast': { enabled: false } } });
    const b = await window.axe.run({ include: [['body']], exclude: [['[data-check-exempt~="contrast"]']] }, { runOnly: { type: 'rule', values: ['color-contrast'] } });
    return fmt(a).concat(fmt(b));
  });
}

// G-1 (stage B, UX-5): a ring is an outline of 2 px or more at 3 to 1 against what lies behind it. A box-shadow does not
// count, since forced colors removes it.
async function focusAudit(page, stops) {
  const results = [];
  await sbInstall(page);
  // Stage C: the walk starts from the top of the page whatever ran before it. A blur alone leaves Chromium's sequential
  // focus starting point where an earlier check left it (codeMatch's captures left it in a code stage), so a mark at the
  // start of the body takes focus first and goes once the first Tab has left it.
  await page.evaluate(() => {
    if (document.activeElement && document.activeElement.blur) document.activeElement.blur();
    const start = document.createElement('span'); start.id = 'oa-focus-start'; start.tabIndex = -1;
    document.body.prepend(start); start.focus({ preventScroll: true }); window.scrollTo(0, 0);
  });
  for (let i = 0; i < stops; i++) {
    await page.keyboard.press('Tab');
    if (i === 0) await page.evaluate(() => { const s = document.getElementById('oa-focus-start'); if (s) s.remove(); });
    const r = await page.evaluate(() => {
      const el = document.activeElement; if (!el || el === document.body) return null;
      // Apply 1: a native radio laid invisible over its face draws its ring on the face (Rule 18.3), and a search field
      // draws its ring around its whole box (Rule 18.15); the ring is read where the control draws it
      let ringEl = el;
      if (el.matches('input')) {
        const face = el.nextElementSibling, box = el.closest('.find-box');
        if (getComputedStyle(el).opacity === '0' && face && getComputedStyle(face).outlineStyle !== 'none') ringEl = face;
        else if (box && getComputedStyle(el).outlineStyle === 'none' && getComputedStyle(box).outlineStyle !== 'none') ringEl = box;
      }
      const cs = getComputedStyle(ringEl);
      const { parse, ratio, bgBehind } = window.__sb;
      const oc = parse(cs.outlineColor);
      // the ring reads against the ground beside it: outside the box, or the box's own fill where the box is opaque
      const own = parse(cs.backgroundColor);
      const grounds = [parseFloat(cs.outlineOffset) < 0 ? bgBehind(ringEl) : bgBehind(ringEl.parentElement || ringEl)].concat(own && own.a > 0.5 ? [own] : []);
      const contrast = oc ? Math.round(Math.max(...grounds.map((g) => ratio(oc, g))) * 100) / 100 : 0;
      const ring = cs.outlineStyle !== 'none' && parseFloat(cs.outlineWidth) >= 2 && contrast >= 3;
      const r = el.getBoundingClientRect(); const head = document.querySelector('.masthead');
      const hb = head ? head.getBoundingClientRect().bottom : 0;
      const obscured = !el.closest('.masthead') && !el.closest('dialog') && getComputedStyle(el).position !== 'fixed' && r.bottom <= hb + 1;
      return { tag: el.tagName, label: (el.getAttribute('aria-label') || el.textContent || '').trim().replace(/\s+/g, ' ').slice(0, 40), ring, outline: `${cs.outlineStyle} ${cs.outlineWidth}`, contrast, shadowOnly: cs.outlineStyle === 'none' && cs.boxShadow !== 'none', obscured };
    });
    if (!r) break;
    results.push(r);
  }
  return results;
}

// ------------------------------------------------------------------------------------------------ stage C, round 1
// Three checks the round 0 notes planned (November 11, 2026, guide engineer).
//
// keyPath    Each code set's keyboard path, from <set>.keys.json (format oa-keys/1, the accessibility lead's chapter 18
//            notes), walked in each live stage at 1440 and 390 px: a fresh page per path, focus on a stand-in control
//            just before the stage, then each step's key or typed words, and after it the focus, states and status
//            words the step names. The first step that does not hold fails the path.
// motionPlay Every moving specimen, marked data-oa-motion (round 0's contract; chapter 17 builds to it), outside a
//            failure plate: nothing moves on load; it has Play, Pause and Reset (data-oa-play, data-oa-pause,
//            data-oa-reset, one button may carry two); after Play it comes to rest, so nothing loops; and with reduced
//            motion on, in a run of its own, Play shows the final frame at once and nothing after it moves, with every
//            animation at 0 ms.
// tokenTable Chapter 26's table (s-26-token-table) against tokens.json: one row per token, the file's count and version,
//            every CSS name defined on the page's root, and every swatch drawn in the hex its row prints.
// R4-5 (round 4): a specimen's keyboard path sits beside it, work/build/guide/specimens/<id>.keys.json, named by its stage's
// data-oa-keys (the manifest's "keys")
const CODE_DIRS = [path.join(ROOT, 'work/build/guide/code'), path.join(ROOT, 'work/build/guide/shell/fixtures/code'), path.join(ROOT, 'work/build/guide/specimens')]
  .concat(process.env.OA_KEYS_DIR ? [path.resolve(process.env.OA_KEYS_DIR)] : []);   // a test's own keys files
const TOKENS_JSON = path.join(ROOT, 'work/build/tokens/tokens.json');
const KEY_WIDTHS = [1440, 390];

function keysFor(set) {
  for (const d of CODE_DIRS) {
    const f = path.join(d, `${set}.keys.json`);
    if (fs.existsSync(f)) {
      try { return { file: f, data: JSON.parse(fs.readFileSync(f, 'utf8')) }; } catch (e) { return { file: f, error: String(e.message || e) }; }
    }
  }
  return null;
}

function tokenFacts() {
  try {
    const t = JSON.parse(fs.readFileSync(TOKENS_JSON, 'utf8'));
    let n = 0;
    const walk = (o) => { if (o && typeof o === 'object') { if ('$value' in o) { n++; return; } for (const [k, v] of Object.entries(o)) if (!k.startsWith('$')) walk(v); } };
    walk(t);
    const x = (t.$extensions || {})['org.oathandaction'] || {};
    return { count: n, version: x.tokenSetVersion || x.version || null };
  } catch (e) { return null; }
}

// One step's checks, read inside the page: focus, states and the status line's words.
const KEY_STEP_READ = ({ stageSel, step }) => {
  const stage = document.querySelector(stageSel);
  const out = [];
  if (!stage) return ['the live stage is not on the page'];
  const words = (el) => (el ? el.textContent : '').replace(/\s+/g, ' ').trim();
  const pick = (sel) => (sel === '' || sel == null) ? stage : /^:root/.test(sel) ? document.querySelector(sel) : stage.querySelector(sel);
  const active = document.activeElement;
  const where = active ? (active.tagName.toLowerCase() + (active.className && typeof active.className === 'string' ? '.' + active.className.split(' ').join('.') : '') + (active.textContent ? ' "' + words(active).slice(0, 30) + '"' : '')) : 'nothing';
  if (step.focus === 'outside') { if (active && stage.contains(active)) out.push(`focus stayed inside the stage, on ${where}`); }
  else if (step.focus) {
    let hit = false;
    try { hit = [...stage.querySelectorAll(step.focus)].includes(active); } catch (e) { out.push(`the focus selector ${step.focus} does not parse`); }
    if (!hit) out.push(`focus is on ${where}, not ${step.focus}`);
  }
  for (const s of step.states || []) {
    if (s.storage) { let v = null; try { v = localStorage.getItem(s.storage); } catch (e) { v = null; } if (v !== s.is) out.push(`storage ${s.storage} holds ${JSON.stringify(v)}, not ${JSON.stringify(s.is)}`); continue; }
    let el = null;
    try { el = pick(s.el); } catch (e) { out.push(`the selector ${s.el} does not parse`); continue; }
    if (!el) { out.push(`no element ${s.el} in the stage`); continue; }
    // "present" asks only whether the attribute is there (a prefixed id differs by theme); "above" and "below" bound a
    // number (a scroll position has no fixed value). The accessibility lead's oa-keys/1 fields.
    if ('attr' in s) {
      const v = el.getAttribute(s.attr);
      if ('present' in s && (v !== null) !== !!s.present) out.push(`${s.el || 'the stage'} ${v !== null ? 'has' : 'lacks'} ${s.attr}${s.present ? '' : ', which it should lack'}`);
      if ('is' in s && v !== s.is) out.push(`${s.el || 'the stage'} has ${s.attr}=${JSON.stringify(v)}, not ${JSON.stringify(s.is)}`);
    }
    if ('prop' in s) {
      const v = el[s.prop];
      if ('is' in s && v !== s.is) out.push(`${s.el || 'the stage'}.${s.prop} is ${JSON.stringify(v)}, not ${JSON.stringify(s.is)}`);
      if ('above' in s && !(v > s.above)) out.push(`${s.el || 'the stage'}.${s.prop} is ${JSON.stringify(v)}, not above ${s.above}`);
      if ('below' in s && !(v < s.below)) out.push(`${s.el || 'the stage'}.${s.prop} is ${JSON.stringify(v)}, not below ${s.below}`);
    }
    if ('text' in s) { const v = words(el); if (v !== s.text) out.push(`${s.el || 'the stage'} says "${v.slice(0, 80)}", not "${s.text}"`); }
    if ('visible' in s) {
      const r = el.getBoundingClientRect(); let shown = r.width > 0 || r.height > 0;
      for (let e = el; e && e.nodeType === 1 && shown; e = e.parentElement) { const cs = getComputedStyle(e); if (cs.display === 'none' || cs.visibility === 'hidden') shown = false; }
      if (shown !== s.visible) out.push(`${s.el} is ${shown ? 'shown' : 'hidden'}, not ${s.visible ? 'shown' : 'hidden'}`);
    }
  }
  if ('status' in step || 'status_has' in step) {
    let line = null;
    try { line = step.status_el ? stage.querySelector(step.status_el) : stage.querySelector('[role="status"]'); } catch (e) { line = null; }
    if (!line) out.push(`no status line ${step.status_el || '[role="status"]'} in the stage`);
    else {
      const v = words(line);
      if ('status' in step && v !== (step.status == null ? '' : step.status)) out.push(`the status line says "${v.slice(0, 90)}", not "${step.status == null ? '' : step.status}"`);
      if ('status_has' in step && !v.includes(step.status_has)) out.push(`the status line says "${v.slice(0, 90)}", without "${step.status_has}"`);
    }
  }
  return out;
};

async function keyPaths(browser, file, widths, opts = {}) {
  const probe = await browser.newContext({ viewport: { width: 1440, height: 900 } });
  const pg = await probe.newPage();
  await pg.goto('file://' + file, { waitUntil: 'load', timeout: NAV_TIMEOUT }); await atRest(pg);
  const sets = await pg.evaluate(() => [...document.querySelectorAll('.plate--code[data-code-set]')].map((f) => ({ set: f.getAttribute('data-code-set'), themes: [...f.querySelectorAll('.code-stage[data-code-theme]')].map((s) => s.getAttribute('data-code-theme')) })));
  // R4-5: a specimen stage that names a keys file is walked once, as it draws (no theme)
  const specs = await pg.evaluate(() => [...document.querySelectorAll('.plate-stage[data-oa-keys]')].map((st) => ({ set: st.getAttribute('data-oa-keys'), themes: [null], spec: true })));
  await probe.close();
  const out = { sets: sets.length, specimens: specs.length, withKeys: 0, paths: 0, walks: 0, steps: 0, missing: [], problems: [] };
  for (const { set, themes, spec } of sets.concat(specs)) {
    const k = keysFor(set);
    if (!k) { if (spec) out.problems.push({ set, why: `the stage names keys "${set}", and work/build/guide/specimens/${set}.keys.json does not exist` }); else out.missing.push(set); continue; }
    if (k.error || !k.data || k.data.format !== 'oa-keys/1' || !Array.isArray(k.data.paths)) { out.problems.push({ set, why: `${path.relative(ROOT, k.file)} is not an oa-keys/1 file${k.error ? ': ' + k.error : ''}` }); continue; }
    out.withKeys++;
    for (const p of k.data.paths) {
      out.paths++;
      const setup = p.setup || {};
      for (const width of widths.filter((w) => !p.widths || p.widths.includes(w))) {
        const ctx = await browser.newContext({ viewport: { width, height: { 1440: 900, 390: 844 }[width] || 900 }, deviceScaleFactor: 1,
          reducedMotion: setup.reducedMotion ? 'reduce' : 'no-preference', colorScheme: setup.colorScheme === 'dark' ? 'dark' : 'light' });
        if (setup.clipboard === 'allow') await ctx.grantPermissions(['clipboard-read', 'clipboard-write']);
        const page = await ctx.newPage();
        if (setup.clipboard === 'deny') {
          await page.addInitScript(() => {
            const no = () => Promise.reject(Object.assign(new Error('Write permission denied.'), { name: 'NotAllowedError' }));
            try { Object.defineProperty(navigator, 'clipboard', { value: { writeText: no, write: no, readText: no }, configurable: true }); } catch (e) { /* the page keeps its own */ }
          });
        }
        await page.goto('file://' + file, { waitUntil: 'load', timeout: NAV_TIMEOUT }); await atRest(page);
        await page.evaluate(() => document.fonts.ready);
        if (opts.mutate) await page.evaluate(opts.mutate);
        for (const theme of themes.filter((t) => !p.themes || p.themes.includes(t))) {
          const stageSel = spec ? `.plate-stage[data-oa-keys="${set}"]` : `.plate--code[data-code-set="${set}"] .code-stage[data-code-theme="${theme}"]`;
          const ok = await page.evaluate((sel) => {
            const st = document.querySelector(sel); if (!st) return false;
            document.querySelectorAll('.oa-keys-start').forEach((b) => b.remove());
            const b = document.createElement('button'); b.type = 'button'; b.className = 'oa-keys-start'; b.textContent = 'Start of the keyboard path';
            st.parentNode.insertBefore(b, st); b.scrollIntoView({ block: 'center' }); b.focus();
            return document.activeElement === b;
          }, stageSel);
          out.walks++;
          if (!ok) { out.problems.push({ set, path: p.name, theme, width, step: 0, why: 'the stand-in control before the stage could not take focus' }); continue; }
          let i = 0;
          for (const step of p.steps || []) {
            i++; out.steps++;
            if (step.type != null) await page.keyboard.type(String(step.type), { delay: 20 });
            if (step.key) await page.keyboard.press(step.key === 'Space' ? ' ' : step.key);
            await page.waitForTimeout(typeof step.wait === 'number' ? step.wait : 150);
            const bad = await page.evaluate(KEY_STEP_READ, { stageSel, step });
            if (bad.length) { out.problems.push({ set, path: p.name, theme, width, step: i, key: step.key || `type "${step.type}"`, why: bad.join('; ') }); break; }
          }
        }
        await ctx.close();
      }
    }
  }
  return out;
}

// The drawn state of a moving specimen: each SVG shape outside its controls, as the browser draws it now.
const MOTION_STATE = (el) => [...el.querySelectorAll('svg *')].filter((x) => !x.closest('button, label, input, [data-oa-still]')).map((x) => {
  const cs = getComputedStyle(x);
  const at = ['transform', 'x', 'y', 'width', 'height', 'd', 'points', 'cx', 'cy', 'r', 'x1', 'y1', 'x2', 'y2', 'style'].map((a) => x.getAttribute(a) || '').join('|');
  return [cs.transform, cs.opacity, cs.strokeDashoffset, cs.visibility, cs.display, at].join('/');
}).join('\n');

async function motionAudit(browser, file, opts = {}) {
  const out = { players: 0, failurePlates: 0, problems: [], reduced: [] };
  const open = async (reduced) => {
    const ctx = await browser.newContext({ viewport: { width: 1440, height: 900 }, deviceScaleFactor: 1, reducedMotion: reduced ? 'reduce' : 'no-preference' });
    const page = await ctx.newPage();
    await page.goto('file://' + file, { waitUntil: 'load', timeout: NAV_TIMEOUT }); await atRest(page);
    await page.evaluate(() => document.fonts.ready);
    if (opts.mutate) await page.evaluate(opts.mutate);
    return { ctx, page };
  };
  for (const reduced of [false, true]) {
    const { ctx, page } = await open(reduced);
    const list = await page.$$('[data-oa-motion]');
    const players = [];
    for (const h of list) {
      const info = await h.evaluate((el) => { const st = el.closest('[data-specimen]'); return { where: st ? st.getAttribute('data-specimen') : ((el.closest('section[id]') || {}).id || 'page'), failure: !!el.closest('.plate--failure'), nested: !!(el.parentElement && el.parentElement.closest('[data-oa-motion]')), master: el.getAttribute('data-oa-rest') === 'master' }; });
      if (info.nested) continue;
      if (info.failure) { if (!reduced) out.failurePlates++; continue; }
      players.push({ h, where: info.where, master: info.master });
    }
    if (!reduced) { out.players = players.length; out.masterRest = players.filter((x) => x.master).length; }
    // Round 2 (call 5, D2-1548): a player of the wordmark or lockmark, marked data-oa-rest="master", rests on its master:
    // on load it reads data-frame="end" with nothing running and Reset unavailable (aria-disabled); Play runs it, outside
    // reduced motion, and it comes back to "end"; under reduced motion Play leaves it at "end" with no animation. Any
    // other player keeps the contract above: "start" on load, and Play draws its last frame at once under reduced motion.
    const resetOff = (h) => h.evaluate((el) => { const r = el.querySelector('[data-oa-reset]') || (el.closest('[data-specimen]') || el).querySelector('[data-oa-reset]'); return !!r && r.getAttribute('aria-disabled') === 'true'; });
    for (const { h, where, master } of players) {
      await h.evaluate((el) => el.scrollIntoView({ block: 'center' }));
      const ctl = await h.evaluate((el) => {
        const scope = el.closest('[data-specimen]') || el;
        const q = (a) => el.querySelector(`[${a}]`) || scope.querySelector(`[${a}]`);
        return { play: !!q('data-oa-play'), pause: !!q('data-oa-pause'), reset: !!q('data-oa-reset') };
      });
      const s0 = await h.evaluate(MOTION_STATE);
      if (!reduced) {
        const missing = Object.entries(ctl).filter(([, v]) => !v).map(([k]) => k);
        if (missing.length) out.problems.push({ where, why: `no ${missing.join(', ')} control; a moving specimen has Play, Pause and Reset` });
        await page.waitForTimeout(400);
        const running = await h.evaluate((el) => el.getAnimations({ subtree: true }).filter((a) => a.playState === 'running').length);
        if (running || (await h.evaluate(MOTION_STATE)) !== s0) out.problems.push({ where, why: `it moves on load${running ? ` (${running} animation(s) running)` : ''}; motion plays only on request` });
        // chapter 17's players say where they stand in data-frame: "start" on load, or "end" for a player at rest on its master
        const f0 = await h.evaluate((el) => el.getAttribute('data-frame'));
        if (master) {
          if (f0 !== 'end') out.problems.push({ where, why: `a player at rest on its master (data-oa-rest="master") reads data-frame "${f0}" on load, not "end"` });
          if (!(await resetOff(h))) out.problems.push({ where, why: 'a player at rest on its master offers Reset at rest; Reset is aria-disabled there, with its reason' });
        } else if (f0 !== null && f0 !== 'start') out.problems.push({ where, why: `data-frame is "${f0}" on load, not "start"` });
      } else if (master) {
        const f0 = await h.evaluate((el) => el.getAttribute('data-frame'));
        if (f0 !== 'end') out.problems.push({ where, why: `with reduced motion on, a player at rest on its master reads data-frame "${f0}" on load, not "end"` });
        if (!(await resetOff(h))) out.problems.push({ where, why: 'with reduced motion on, a player at rest on its master offers Reset at rest' });
      }
      if (!ctl.play) continue;
      const play = await h.evaluateHandle((el) => el.querySelector('[data-oa-play]') || (el.closest('[data-specimen]') || el).querySelector('[data-oa-play]'));
      await play.asElement().click();
      if (reduced) {
        await page.evaluate(() => new Promise((r) => requestAnimationFrame(() => requestAnimationFrame(r))));
        const s1 = await h.evaluate(MOTION_STATE);
        const long = await h.evaluate((el) => el.getAnimations({ subtree: true }).map((a) => a.effect && a.effect.getComputedTiming()).filter((t) => t && t.duration > 0 && t.duration !== Infinity).map((t) => Math.round(t.duration)));
        const after = await h.evaluate((el) => ({ frame: el.getAttribute('data-frame'), running: el.getAnimations({ subtree: true }).filter((a) => a.playState === 'running').length }));
        await page.waitForTimeout(1000);
        const s2 = await h.evaluate(MOTION_STATE);
        const why = [];
        if (s1 === s0 && !master) why.push('Play draws nothing new on the first frame');
        if (s2 !== s1) why.push('it keeps moving after the first frame');
        if (long.length) why.push(`animation(s) of ${[...new Set(long)].join(', ')} ms`);
        if (after.running) why.push(`${after.running} animation(s) still running`);
        if ((after.frame !== null || master) && after.frame !== 'end') why.push(`data-frame is "${after.frame}", not "end"`);
        out.reduced.push({ where, finalAtOnce: !why.length });
        if (why.length) out.problems.push({ where, why: `with reduced motion on: ${why.join('; ')}; Play shows the final frame at once` });
      } else {
        if (master) {
          // Play runs it: something moves, or the player says it is running, soon after the press
          await page.waitForTimeout(120);
          const ran = await h.evaluate((el, s0) => el.getAnimations({ subtree: true }).some((a) => a.playState === 'running') || el.getAttribute('data-frame') === 'run', s0);
          const moved = (await h.evaluate(MOTION_STATE)) !== s0;
          if (!ran && !moved) out.problems.push({ where, why: 'Play does not run a player at rest on its master; Play steps to the first frame and runs to the master' });
        }
        await page.waitForTimeout(2500);
        const a = await h.evaluate(MOTION_STATE);
        await page.waitForTimeout(600);
        const b = await h.evaluate(MOTION_STATE);
        const loops = await h.evaluate((el) => el.getAnimations({ subtree: true }).filter((x) => x.playState === 'running' && x.effect && x.effect.getComputedTiming().iterations === Infinity).length);
        if (a !== b || loops) out.problems.push({ where, why: `it still moves 2.5 s after Play${loops ? ` (${loops} endless animation(s))` : ''}; nothing loops` });
        if (master) {
          const fe = await h.evaluate((el) => el.getAttribute('data-frame'));
          if (fe !== 'end') out.problems.push({ where, why: `a player at rest on its master reads data-frame "${fe}" 2.5 s after Play, not back at "end"` });
          if (!(await resetOff(h))) out.problems.push({ where, why: 'a player back at rest on its master after a run still offers Reset' });
        }
      }
    }
    await ctx.close();
  }
  return out;
}

// redTouchesPrussian (round 2, D2-1544): Rule 05.3's "Red never sits on Prussian", read from the pixels. The red test
// above reads each red element's ground from the DOM, so a red border on a box whose own ground is Prussian (the dark
// form's error bar on its field, CD-M2 and BE-M1) passed, and so did any red that shows only after a reader acts. This
// step captures every stage at 1440 px, the live code stages in both themes included, then presses Send in every form a
// stage holds and captures that stage again. A pixel within RP_TOL of Pillar Red with a pixel within RP_TOL of Prussian
// RP_REACH px away or nearer fails: touching, with room for one pixel of antialiasing between them. A stage whose
// data-check-exempt names red (a labeled failure plate that shows the fault on purpose) is left out. Only stages that
// compute both colors somewhere, or hold a raster or a canvas, are captured, which keeps the step to seconds.
const RP_TOL = 8;
const RP_REACH = 2;
async function redPrussian(browser, file, opts = {}) {
  const out = { stages: 0, captured: 0, forms: 0, sends: 0, exempt: 0, hits: [] };
  const ctx = await browser.newContext({ viewport: { width: 1440, height: 900 }, deviceScaleFactor: 1 });
  const page = await ctx.newPage();
  await page.goto('file://' + file, { waitUntil: 'load', timeout: NAV_TIMEOUT }); await atRest(page);
  await page.waitForLoadState('networkidle', { timeout: 15000 }).catch(() => {});
  await page.evaluate(() => document.fonts.ready);
  if (opts.mutate) await page.evaluate(opts.mutate);
  await page.addStyleTag({ content: '.masthead, .rail { visibility: hidden !important } html { scroll-behavior: auto !important }' });
  // a form a guide stage holds never leaves the page, whatever its own script does
  await page.evaluate(() => document.addEventListener('submit', (ev) => ev.preventDefault()));
  const harness = await ctx.newPage();
  await harness.setContent('<!doctype html><title>scan</title>');
  // which stages to capture: both colors computed somewhere inside, or a picture the DOM cannot read
  const survey = (ids) => page.evaluate(({ ids, RED, PRUSSIAN, TOL }) => {
    const near = (s, c) => { const m = String(s).match(/rgba?\(([\d.]+),\s*([\d.]+),\s*([\d.]+)(?:,\s*([\d.]+))?/); return !!m && (m[4] === undefined || +m[4] > 0.5) && Math.abs(m[1] - c[0]) <= TOL && Math.abs(m[2] - c[1]) <= TOL && Math.abs(m[3] - c[2]) <= TOL; };
    const PROPS = ['color', 'backgroundColor', 'borderTopColor', 'borderRightColor', 'borderBottomColor', 'borderLeftColor', 'outlineColor', 'fill', 'stroke', 'boxShadow', 'textDecorationColor'];
    const stages = [...document.querySelectorAll('.plate-stage[data-specimen]')].filter((s) => !s.hasAttribute('data-pending') && (!ids || ids.includes(s.getAttribute('data-specimen'))));
    return stages.map((s) => {
      const id = s.getAttribute('data-specimen');
      const ex = s.closest('[data-check-exempt]');
      const exempt = !!ex && ex.getAttribute('data-check-exempt').split(/\s+/).includes('red');
      let red = false, pr = false;
      const els = [s, ...s.querySelectorAll('*')];
      for (const el of els) {
        const cs = getComputedStyle(el);
        if (cs.display === 'none' || cs.visibility === 'hidden') continue;
        for (const p of PROPS) { const v = cs[p]; if (!v || v === 'none') continue; if (!red && (near(v, RED) || (p === 'boxShadow' && v.includes(`${RED[0]}, ${RED[1]}, ${RED[2]}`)))) red = true; if (!pr && (near(v, PRUSSIAN) || (p === 'boxShadow' && v.includes(`${PRUSSIAN[0]}, ${PRUSSIAN[1]}, ${PRUSSIAN[2]}`)))) pr = true; }
        if (red && pr) break;
      }
      const raster = !!s.querySelector('img, canvas, video, image, iframe') || els.some((el) => /url\(/.test(getComputedStyle(el).backgroundImage));
      const box = s.getBoundingClientRect();
      return { id, exempt, red, pr, raster, forms: s.querySelectorAll('form').length, w: box.width, h: box.height };
    });
  }, { ids, RED, PRUSSIAN, TOL: RP_TOL });
  // a stage is captured in tiles no taller than the window, scrolled into place, so a stage of any height is read whole
  // (a single capture of the 175,000 px token table outgrew the canvas that reads it)
  const scanTile = (b64) => harness.evaluate(async ([b64, RED, PRUSSIAN, TOL, REACH]) => {
    const img = await new Promise((res, rej) => { const i = new Image(); i.onload = () => res(i); i.onerror = rej; i.src = 'data:image/png;base64,' + b64; });
    const W = img.width, H = img.height;
    const c = document.createElement('canvas'); c.width = W; c.height = H; const g = c.getContext('2d', { willReadFrequently: true });
    g.drawImage(img, 0, 0); const d = g.getImageData(0, 0, W, H).data;
    const is = (i, k) => Math.abs(d[i] - k[0]) <= TOL && Math.abs(d[i + 1] - k[1]) <= TOL && Math.abs(d[i + 2] - k[2]) <= TOL;
    const pr = new Uint8Array(W * H); let any = false;
    for (let p = 0; p < W * H; p++) if (is(p * 4, PRUSSIAN)) { pr[p] = 1; any = true; }
    if (!any) return { n: 0, first: null };
    let n = 0, first = null;
    for (let y = 0; y < H; y++) for (let x = 0; x < W; x++) {
      if (!is((y * W + x) * 4, RED)) continue;
      let touch = false;
      for (let oy = -REACH; oy <= REACH && !touch; oy++) for (let ox = -REACH; ox <= REACH; ox++) {
        const qx = x + ox, qy = y + oy; if (qx < 0 || qy < 0 || qx >= W || qy >= H) continue;
        if (pr[qy * W + qx]) { touch = true; break; }
      }
      if (touch) { n++; if (!first) first = { x, y }; }
    }
    return { n, first };
  }, [b64, RED, PRUSSIAN, RP_TOL, RP_REACH]);
  const VW = 1440, VH = 900, STEP = VH - 4 * RP_REACH;
  const scan = async (id, when) => {
    const sel = `.plate-stage[data-specimen="${id}"]`;
    const m = await page.evaluate((sel) => { const r = document.querySelector(sel).getBoundingClientRect(); return { w: r.width, h: r.height }; }, sel);
    let n = 0, first = null;
    try {
      for (let y = 0; y < m.h; y += STEP) {
        // the page lays out lazily, so a stage can move once it scrolls into view: settle, and read its place again
        const place = () => page.evaluate(async ([sel, t]) => {
          const el = document.querySelector(sel);
          let last = null;
          for (let k = 0; k < 6; k++) {
            window.scrollTo(0, Math.max(0, Math.floor(el.getBoundingClientRect().top + window.scrollY + t)));
            await new Promise((res) => requestAnimationFrame(() => requestAnimationFrame(res)));
            const b = el.getBoundingClientRect();
            if (last && Math.abs(b.top - last.y) < 0.5 && Math.abs(b.left - last.x) < 0.5) break;
            last = { x: b.left, y: b.top };
          }
          const b = el.getBoundingClientRect();
          return { x: b.left, y: b.top };
        }, [sel, y - 2 * RP_REACH]);
        const r = await place();
        const top = Math.max(0, r.y + y - 2 * RP_REACH), left = Math.max(0, r.x);
        const bottom = Math.min(VH, r.y + Math.min(m.h, y + STEP + 2 * RP_REACH)), right = Math.min(VW, r.x + m.w);
        if (bottom - top < 1 || right - left < 1) continue;
        const shot = await page.screenshot({ clip: { x: left, y: top, width: right - left, height: bottom - top }, animations: 'disabled' });
        const t = await scanTile(shot.toString('base64'));
        if (t.n) { n += t.n; if (!first) first = { x: Math.round(t.first.x + left - r.x), y: Math.round(t.first.y + top - r.y) }; }
      }
    } catch (err) { out.hits.push({ stage: id, when, why: `could not be captured: ${String(err.message || err).split('\n')[0]}` }); return; }
    out.captured++;
    if (n) out.hits.push({ stage: id, when, pixels: n, first });
  };
  const all = await survey(null);
  out.stages = all.length;
  for (const s of all) {
    if (s.exempt) { out.exempt++; continue; }
    if (s.w < 1 || s.h < 1) continue;
    if ((s.red && s.pr) || s.raster) await scan(s.id, 'as drawn');
    if (!s.forms) continue;
    // press Send in each form the stage holds, then look again
    const n = s.forms;
    for (let i = 0; i < n; i++) {
      out.forms++;
      const send = page.locator(`.plate-stage[data-specimen="${s.id}"] form`).nth(i).locator('button[type="submit"], input[type="submit"], button:not([type])').first();
      if (!(await send.count())) continue;
      try { await send.scrollIntoViewIfNeeded({ timeout: 5000 }); await send.click({ timeout: 5000 }); out.sends++; } catch (err) { out.hits.push({ stage: s.id, when: `form ${i + 1}`, why: `Send could not be pressed: ${String(err.message || err).split('\n')[0]}` }); continue; }
      await page.waitForTimeout(900);
      const [after] = await survey([s.id]);
      if (after && ((after.red && after.pr) || after.raster)) await scan(s.id, `after Send in form ${i + 1}`);
    }
  }
  await ctx.close();
  return out;
}

// Chapter 26's table against tokens.json, read once at the first width.
async function tokenTable(page) {
  const facts = tokenFacts();
  const r = await page.evaluate(() => {
    const st = document.querySelector('[data-specimen="s-26-token-table"]');
    if (!st) return null;
    const tt = st.querySelector('.tt');
    const rows = [...st.querySelectorAll('tbody tr')].filter((tr) => !tr.classList.contains('tt-g'));
    const root = getComputedStyle(document.documentElement);
    const undef = [], off = [];
    const probe = document.createElement('span'); document.body.append(probe);
    let swatches = 0;
    for (const tr of rows) {
      const name = (tr.querySelector('code.tt-c') || {}).textContent || '';
      if (!root.getPropertyValue(name).trim()) undef.push(name);
      const sw = tr.querySelector('.tt-sw'); const v = tr.querySelector('.tt-v');
      if (sw && v) {
        swatches++;
        const hex = (v.textContent.match(/#[0-9A-Fa-f]{6}/) || [''])[0];
        probe.style.color = hex; const want = getComputedStyle(probe).color; const got = getComputedStyle(sw).backgroundColor;
        if (!hex || want !== got) off.push({ name, printed: hex, drawn: got });
      }
    }
    probe.remove();
    return { rows: rows.length, count: tt ? Number(tt.getAttribute('data-token-count')) : null, version: tt ? tt.getAttribute('data-token-version') : null, swatches, undef: undef.slice(0, 10), undefCount: undef.length, off: off.slice(0, 10), offCount: off.length };
  });
  if (!r) return null;
  r.file = facts;
  r.problems = [];
  if (!facts) r.problems.push('tokens.json could not be read');
  else {
    if (r.rows !== facts.count || r.count !== facts.count) r.problems.push(`${r.rows} rows (data-token-count ${r.count}) where tokens.json holds ${facts.count} tokens`);
    if (r.version !== facts.version) r.problems.push(`the table says version ${r.version}, tokens.json ${facts.version}`);
  }
  if (r.undefCount) r.problems.push(`${r.undefCount} CSS name(s) the page's root does not define, first: ${r.undef.join(', ')}`);
  if (r.offCount) r.problems.push(`${r.offCount} swatch(es) drawn in another color than their printed hex, first: ${JSON.stringify(r.off[0])}`);
  return r;
}

// R5-2 (round 5): the plan's forms, read once; the guide check needs only each form's rule, name, tier and question
const PLAN_JSON = path.join(ROOT, 'work/handoffs/phase-3/20261112_Chapter-14-Plan.json');
function planFacts() {
  try {
    const plan = JSON.parse(fs.readFileSync(PLAN_JSON, 'utf8'));
    const group = {}; plan.groups.forEach((g) => { if (g.family_section) group[g.family_section] = g.group; });
    return plan.forms.map((f) => ({ rule: f.rule, form: f.form, tier: String(f.tier).toLowerCase().split(',')[0].trim(), group: group[f.family_section] }));
  } catch (e) { return null; }
}

async function selectionGuide(page, forms) {
  const r = await page.evaluate((forms) => {
    const st = document.querySelector('[data-specimen="s-14-selection-guide"]');
    if (!st) return null;
    const norm = (t) => String(t || '').replace(/[‘’]/g, "'").replace(/[“”]/g, '"').replace(/\s+/g, ' ').trim().toLowerCase();
    const byId = (h) => (h && h.startsWith('#') ? document.getElementById(decodeURIComponent(h.slice(1))) : null);
    const problems = [];
    const links = [...st.querySelectorAll('a[href]')];
    // call 17: the road to the three charts in full and to chapter 15's routes, links marked sg-go, each on its rule's block
    const road = links.filter((a) => a.classList.contains('sg-go'));
    const roadTo = ['#rule-14-142', '#rule-14-143', '#rule-14-144', '#rule-15-22'];
    road.forEach((a) => {
      const h = a.getAttribute('href'), t = byId(h);
      if (!roadTo.includes(h)) problems.push(`a road link to ${h}, which is none of Rules 14.142 to 14.144 or 15.22`);
      else if (!t || !t.matches('.rule')) problems.push(`the road link to ${h} lands on no rule block`);
    });
    const formLinks = links.filter((a) => !road.includes(a) && /^#rule-14-\d+$/.test(a.getAttribute('href')));
    // every plan form once, on its own rule, named by its words (the link's text: no aria-label, 2.5.3)
    for (const f of forms) {
      const href = '#rule-14-' + f.rule.split('.')[1];
      const got = formLinks.filter((a) => a.getAttribute('href') === href);
      if (got.length !== 1) { problems.push(`Rule ${f.rule} (${f.form}) is linked ${got.length} times; each form once`); continue; }
      const a = got[0], name = norm(a.getAttribute('aria-label') || a.textContent);
      if (!name.includes(norm(f.form))) problems.push(`Rule ${f.rule}'s link is named "${name.slice(0, 50)}", without the form's name`);
      if (!name.includes(f.tier)) problems.push(`Rule ${f.rule}'s link names no tier; it is ${f.tier}`);
      const tg = byId(href);
      if (!tg) problems.push(`Rule ${f.rule}'s link goes to ${href}, which the page does not hold`);
      else if (!tg.matches('.rule')) problems.push(`Rule ${f.rule}'s link lands on a ${tg.tagName.toLowerCase()}, not on the rule's block`);
    }
    const planned = new Set(forms.map((f) => '#rule-14-' + f.rule.split('.')[1]));
    formLinks.filter((a) => !planned.has(a.getAttribute('href'))).forEach((a) => problems.push(`a link to ${a.getAttribute('href')}, which is none of the plan's forms`));
    // the symbol set and the pictures
    st.querySelectorAll('use').forEach((u) => {
      const h = u.getAttribute('href') || u.getAttribute('xlink:href'), t = byId(h);
      if (!t || t.tagName.toLowerCase() !== 'symbol') problems.push(`a picture's <use> names ${h}, which is no symbol on the page`);
    });
    st.querySelectorAll('svg').forEach((g) => { if (!g.closest('[aria-hidden="true"]')) problems.push('a picture is not hidden from assistive technology; its link\'s words name it'); });
    // the questions: each list of forms named by its question line, which is no link; each skip link to the next question
    const groups = [...st.querySelectorAll('[data-group]')];
    const lines = groups.map((g) => {
      const list = [...g.querySelectorAll('ul, ol')].find((l) => l.querySelector('a[href^="#rule-14-"]'));
      const id = list && list.getAttribute('aria-labelledby'), q = id ? document.getElementById(id) : null;
      if (!q) problems.push(`question ${g.getAttribute('data-group')}'s list of forms is not named by its question line`);
      else if (q.querySelector('a') || q.closest('a')) problems.push(`question ${g.getAttribute('data-group')}'s line is a link`);
      return q;
    });
    const skips = links.filter((a) => !road.includes(a) && !/^#rule-14-\d+$/.test(a.getAttribute('href')));
    const g1 = document.getElementById('group-14-1');
    // AX-S4: the last question's skip link lands on the closing block's line, where its forms end
    const end = st.querySelector('.sg-full > [id]');
    for (const a of skips) {
      const t = byId(a.getAttribute('href')), gi = groups.findIndex((g) => g.contains(a));
      const last = gi === lines.length - 1;
      const want = gi < 0 ? [g1] : [last ? end : lines[gi + 1]];
      if (!t) problems.push(`the skip link "${norm(a.textContent).slice(0, 30)}" goes to ${a.getAttribute('href')}, which the page does not hold`);
      else if (!want.includes(t)) problems.push(`the skip link "${norm(a.textContent).slice(0, 30)}" lands on ${a.getAttribute('href')}, not on ${gi < 0 ? 'group 1' : last ? 'the closing block\'s line' : 'the next question\'s line'}`);
    }
    const focusable = [...st.querySelectorAll('a[href], button, input, select, textarea, [tabindex]')].filter((x) => x.getAttribute('tabindex') !== '-1');
    if (!focusable.length || !skips.includes(focusable[0]) || byId(focusable[0].getAttribute('href')) !== g1) problems.push('the guide\'s first stop is not its skip link to group 1');
    return { links: formLinks.length, road: road.length, skips: skips.length, questions: groups.length, symbols: st.querySelectorAll('symbol').length, pictures: st.querySelectorAll('use').length, problems };
  }, forms);
  return r;
}

async function paletteSpec(page, version) {
  const r = await page.evaluate(() => {
    const st = document.querySelector('[data-specimen="s-14-palette-spec"]');
    if (!st) return null;
    const probe = document.createElement('span'); document.body.append(probe);
    const want = (hex) => { probe.style.color = hex; return getComputedStyle(probe).color; };
    const off = []; let swatches = 0;
    const fillOf = (svg) => { const r = svg && [...svg.querySelectorAll('rect')].find((x) => /\boac-f-(seq|div|cat|mag)-\d\b/.test(x.getAttribute('class') || '')); return r ? getComputedStyle(r).fill : null; };
    st.querySelectorAll('.ps-pal').forEach((pal) => {
      const rows = [...pal.querySelectorAll('table.ps-t tbody tr')];
      const printed = rows.map((tr) => [3, 4].map((n) => ((tr.querySelector(`td:nth-child(${n}) .ps-v`) || {}).textContent || '').match(/#[0-9A-Fa-f]{6}/)));
      rows.forEach((tr, i) => {   // the Step cell's swatch sits on the plate's ground, Newsprint
        const got = fillOf(tr.querySelector('th .ps-sw')); if (!got) return;
        swatches++; const h = printed[i][0] && printed[i][0][0];
        if (!h || want(h) !== got) off.push({ where: (tr.querySelector('th') || {}).textContent.trim().slice(0, 20), ground: 'Newsprint', printed: h, drawn: got });
      });
      pal.querySelectorAll('.ps-g').forEach((g) => {   // each panel's numbered swatches on its own ground
        const k = g.classList.contains('oa-surface-charcoal') ? 1 : 0;
        [...g.querySelectorAll('.ps-sws > li')].forEach((li, i) => {
          const got = fillOf(li.querySelector('svg')); if (!got || !printed[i]) return;
          swatches++; const h = printed[i][k] && printed[i][k][0];
          if (!h || want(h) !== got) off.push({ where: `step ${i + 1}`, ground: k ? 'Charcoal' : 'Newsprint', printed: h, drawn: got });
        });
      });
    });
    probe.remove();
    const rel = ((st.querySelector('.ps-rel') || {}).textContent || '').match(/Tokens (\S+?)\.(?:\s|$)/);
    return { swatches, off: off.slice(0, 5), offCount: off.length, version: rel ? rel[1] : null };
  });
  if (!r) return null;
  r.problems = [];
  if (!r.swatches) r.problems.push('no swatch read');
  if (r.offCount) r.problems.push(`${r.offCount} swatch(es) drawn in another color than the value printed for their ground, first: ${JSON.stringify(r.off[0])}`);
  if (version && r.version !== version) r.problems.push(`the plate names tokens ${r.version}, tokens.json ${version}`);
  return r;
}

// ------------------------------------------------------------------------------------------------ Apply 1
// The shell pass, read from the page as it stands (the header lists each test).
async function apply1Audit(page) {
  return page.evaluate(() => {
    const problems = [], add = (key, why) => problems.push({ key, why });
    const out = { problems, correctLabels: 0, switches: 0, skipLinks: 0, longStages: [] };
    // checkMark
    const w = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
    let marks = 0, first = null;
    for (let n = w.nextNode(); n; n = w.nextNode()) {
      if (!n.textContent.includes('\u2713')) continue;
      const el = n.parentElement; if (el && el.closest('script, style')) continue;
      marks++; if (!first) first = (el.closest('figure, section') || el).id || el.tagName;
    }
    if (marks) add('checkMark', `${marks} check mark character(s) in the page's text, first in ${first}; the embedded fonts hold none, so each reader's device would draw its own (FE13-03)`);
    for (const g of document.querySelectorAll('.plate--correct > .plate-head .plate-glyph, .plate-use > span[aria-hidden]')) {
      out.correctLabels++;
      const cs = getComputedStyle(g), mask = cs.maskImage || cs.webkitMaskImage || 'none', r = g.getBoundingClientRect();
      const where = (g.closest('figure') || {}).id || 'a label';
      if (g.textContent !== '') { add('checkMark', `${where}: the check's span holds "${g.textContent.slice(0, 8)}"; it stays empty and the shell draws the check (FE13-03)`); continue; }
      if (g.getAttribute('aria-hidden') !== 'true') add('checkMark', `${where}: the check's span is not hidden from a screen reader`);
      if (!/^url\(/.test(mask)) add('checkMark', `${where}: the check's span carries no mask, so it draws nothing or a filled box`);
      else if (r.width && (r.width < 12 || r.height < 12 || Math.abs(r.width - r.height) > 0.5)) add('checkMark', `${where}: the check's box is ${Math.round(r.width)} by ${Math.round(r.height)} px; it is a square of 12 px or more`);
    }
    // sizeSwitch
    const names = {};
    for (const sw of document.querySelectorAll('.fit-switch')) {
      out.switches++;
      const where = (sw.closest('figure') || {}).id || 'a plate', why = [];
      const leg = sw.firstElementChild, radios = [...sw.querySelectorAll('input[type="radio"]')];
      if (sw.tagName !== 'FIELDSET') why.push('it is not a fieldset');
      if (!leg || leg.tagName !== 'LEGEND' || leg.textContent.trim() !== 'Size of this specimen') why.push('its first child is not the legend "Size of this specimen"');
      if (radios.length !== 2 || radios[0].value !== 'true' || radios[1].value !== 'fit') why.push('it does not hold the two radios, True size then Fit to window');
      else {
        if (radios[0].name !== radios[1].name || !radios[0].name) why.push('its two radios do not share a name');
        if (!radios.every((r) => r.closest('label') && r.closest('label').textContent.trim())) why.push('a radio has no label');
        if (radios.filter((r) => r.checked).length !== 1) why.push('it does not hold exactly one checked radio');
        names[radios[0].name] = (names[radios[0].name] || 0) + 1;
      }
      if (sw.hasAttribute('role') || sw.hasAttribute('aria-label')) why.push('it carries a role or an aria-label; the legend names it');
      if (why.length) add('sizeSwitch', `${where}: the size switch is not Rule 18.3's radio group: ${why.join('; ')} (FE10-15)`);
    }
    const shared = Object.keys(names).filter((k) => names[k] > 1);
    if (shared.length) add('sizeSwitch', `${shared.length} radio name(s) shared by more than one plate's switch, first ${shared[0]}; the arrow keys would jump between plates`);
    const pressed = document.querySelector('.plate-head [aria-pressed]');
    if (pressed) add('sizeSwitch', `${(pressed.closest('figure') || {}).id || 'a plate'}: a pressed button in the plate's head; the size switch is a radio group (FE10-15)`);
    // skipSpecimen: the Tab stops a stage holds as built
    const FOCUS = 'a[href], button, select, textarea, input:not([type="hidden"]), summary, [tabindex], [contenteditable]:not([contenteditable="false"]), audio[controls], video[controls]';
    const stops = (stage) => {
      const seen = new Set(); let n = 0;
      for (const el of stage.querySelectorAll(FOCUS)) {
        if (el.disabled || el.closest('[inert], [hidden]')) continue;
        const ti = el.getAttribute('tabindex'); if (ti !== null && parseInt(ti, 10) < 0) continue;
        if (ti === null && !el.matches('a[href], button, select, textarea, input, summary, [contenteditable], audio, video')) continue;
        const shut = el.closest('details:not([open])');
        if (shut && !(el.tagName === 'SUMMARY' && el.parentElement === shut && !shut.parentElement.closest('details:not([open])'))) continue;
        if (!el.getClientRects().length || getComputedStyle(el).visibility === 'hidden') continue;
        if (el.type === 'radio' && el.name) { if (seen.has(el.name)) continue; seen.add(el.name); }
        n++;
      }
      return n;
    };
    for (const fig of document.querySelectorAll('figure.plate')) {
      // a code plate is one specimen: its two live stages and its panels together (the main session's ruling, Apply 1)
      const code = fig.classList.contains('plate--code');
      const stage = fig.querySelector('.plate-stage'); if (!stage) continue;
      const n = code ? [...fig.querySelectorAll('.code-demo, .code-panels')].reduce((k, part) => k + stops(part), 0) : stops(stage);
      const link = fig.querySelector(':scope > .plate-head > a.skip-spec');
      if (n > 20) out.longStages.push([fig.id, n, !!link]);
      if (n > 20 && !link) add('skipSpecimen', `${fig.id}: its ${code ? 'live stages and panels hold' : 'stage holds'} ${n} Tab stops and its head carries no "Skip this specimen" (FE10-21)`);
      if (!link) continue;
      out.skipLinks++;
      const cap = document.getElementById((link.getAttribute('href') || '').slice(1)), why = [];
      if (link.textContent.trim() !== 'Skip this specimen') why.push(`its words are "${link.textContent.trim().slice(0, 30)}"`);
      if (link.parentElement.lastElementChild !== link) why.push('it is not last in the plate\'s head');
      if (!cap || cap.tagName !== 'FIGCAPTION' || cap.parentElement !== fig) why.push('it does not land on this plate\'s caption');
      else if (cap.getAttribute('tabindex') !== '-1') why.push('the caption it lands on cannot take focus (tabindex="-1")');
      if (why.length) add('skipSpecimen', `${fig.id}: "Skip this specimen": ${why.join('; ')} (FE10-21)`);
    }
    // skipFailure
    for (const a of document.querySelectorAll('.plate-head > a.plate-skip')) {
      const t = document.getElementById((a.getAttribute('href') || '').slice(1)), fig = a.closest('figure');
      if (!t || !t.matches('figure.plate--failure, figure.plate--avoid') || t === fig) add('skipFailure', `${fig ? fig.id : 'a plate'}: "Skip to the failure case" goes to ${a.getAttribute('href')}, which is no failure plate on the page (FE6-13)`);
    }
    // menuEarly
    const head = document.querySelector('header.masthead'), menu = document.getElementById('menu');
    if (head && menu) {
      const after = menu.nextElementSibling;
      if (head.nextElementSibling !== menu) add('menuEarly', 'the menu\'s dialog does not stand straight after the masthead, so Menu waits for the whole page to parse (FE6-07)');
      else if (!after || after.tagName !== 'SCRIPT' || !/showModal/.test(after.textContent)) add('menuEarly', 'no short script follows the menu\'s dialog to open it before the long script runs (FE6-07)');
    }
    // loadingAid
    const root = document.documentElement, chapters = [...document.querySelectorAll('section.chapter')];
    const skipped = chapters.filter((c) => getComputedStyle(c).contentVisibility !== 'visible');
    if (root.classList.contains('oa-loading') || document.querySelector('.oa-live') || skipped.length) add('loadingAid', `at rest the page still carries the loading aid: oa-loading ${root.classList.contains('oa-loading') ? 'on the root' : 'off'}, ${document.querySelectorAll('.oa-live').length} chapter(s) marked oa-live, ${skipped.length} of ${chapters.length} chapters the browser may skip (FE6-05, ruling R5)`);
    out.aid = { offered: typeof window.oaAid !== 'undefined', chapters: chapters.length };
    // colophonRow
    const rows = [...document.querySelectorAll('#colophon .colophon-list > div')].map((d) => [(d.querySelector('dt') || {}).textContent || '', (d.querySelector('dd') || {}).textContent || '']);
    if (rows.length) {
      const i = rows.findIndex((r) => r[0].trim() === 'Editorial commitment'), j = rows.findIndex((r) => r[0].trim() === 'Approval');
      if (i < 0) add('colophonRow', 'the colophon holds no Editorial commitment row (FE13-01)');
      else if (!rows[i][1].includes('Clarity is our duty. Action is our promise.')) add('colophonRow', 'the colophon\'s Editorial commitment row does not hold the line word for word (FE13-01)');
      else if (j >= 0 && i !== j - 1) add('colophonRow', 'the Editorial commitment row does not stand straight above Approval (FE13-01)');
    }
    return out;
  });
}

// The guide's own search, "Find a rule" (B33): its parts, then typed into, in the copy that shows at this width.
async function findAudit(page) {
  const problems = [], add = (why) => problems.push({ key: 'findRule', why });
  const info = await page.evaluate(() => {
    const all = [...document.querySelectorAll('search.find')], why = [], ids = new Set();
    for (const f of all) {
      const which = f.classList.contains('find--bar') ? 'the masthead\'s search' : 'the menu\'s search';
      const input = f.querySelector('input'), label = input && input.labels && input.labels[0], status = f.querySelector('.find-status'), list = f.querySelector('.find-list'), clear = f.querySelector('.find-clear');
      if (f.hidden) why.push(`${which} still carries hidden after the script has run`);
      if (!input || input.type !== 'search') { why.push(`${which} holds no field of type search`); continue; }
      if (!label || label.textContent.trim() !== 'Find a rule') why.push(`${which} has no visible label "Find a rule"`);
      if (input.hasAttribute('placeholder')) why.push(`${which} carries a placeholder; the label names the field`);
      const hint = document.getElementById(input.getAttribute('aria-describedby') || '');
      if (!hint || !f.contains(hint) || !hint.textContent.trim()) why.push(`${which}: the field is not described by a hint inside the search`);
      if (!status || status.getAttribute('role') !== 'status') why.push(`${which} has no status region`);
      else if (status.textContent !== '') why.push(`${which}: the status region holds words before anything is typed`);
      // fix turn (the accessibility lead's check 2.3): a region inside a hidden part enters the accessibility tree only
      // when that part shows, so the region stands in no hidden part and is drawn wherever its copy of the search is
      if (status) {
        const part = status.closest('[hidden]');
        if (part && part !== f) why.push(`${which}: the status region sits inside a part that carries hidden, so it is not in the page before the first key`);
        else if (f.getClientRects().length && getComputedStyle(f).visibility !== 'hidden' && (getComputedStyle(status).display === 'none' || getComputedStyle(status).visibility === 'hidden'))
          why.push(`${which}: the status region is not drawn before the first key, so a screen reader does not hold it yet`);
      }
      if (!list || !list.getAttribute('aria-label')) why.push(`${which}: the list of results has no name`);
      if (!clear || clear.getAttribute('aria-label') !== 'Clear the search') why.push(`${which} has no "Clear the search" control`);
      if (f.querySelector('h1, h2, h3, h4, h5, h6')) why.push(`${which} holds a heading`);
      if (f.hasAttribute('role') || f.hasAttribute('aria-label')) why.push(`${which} carries a role or a name; the search element is the landmark`);
      for (const el of f.querySelectorAll('[id]')) { if (ids.has(el.id)) why.push(`the id ${el.id} stands in both copies`); ids.add(el.id); }
    }
    const seen = (el) => !!el && el.getClientRects().length > 0 && getComputedStyle(el).visibility !== 'hidden';
    const shown = all.filter(seen);
    const bar = document.querySelector('.find--bar'), menuBtn = document.getElementById('menubtn');
    const n = document.querySelector('.rule .rid-n');
    return { copies: all.length, shown: shown.length, bar: !!bar && getComputedStyle(bar).display !== 'none', menuBtn: !!menuBtn && menuBtn.getClientRects().length > 0, why, rule: n ? n.textContent.trim() : null };
  });
  if (!info.copies) return { problems, copies: 0 };   // a page built before the search
  info.why.forEach(add);
  if (info.copies !== 2) add(`the page holds ${info.copies} copies of the search; it holds two, the masthead's and the menu's`);
  if (info.shown > 1) add(`${info.shown} search landmarks show at once; one shows at a time`);
  const inMenu = !info.bar;
  if (inMenu && !info.menuBtn) { add('no copy of the search can be reached at this width: the masthead\'s does not show and neither does Menu'); return { problems, copies: info.copies }; }
  if (inMenu) { await page.click('#menubtn'); await page.waitForTimeout(150); }
  const sel = inMenu ? '.find--menu input' : '.find--bar input';
  const read = () => page.evaluate((sel) => { const i = document.querySelector(sel), f = i.closest('search'), list = f.querySelector('.find-list');
    return { value: i.value, status: f.querySelector('.find-status').textContent, hrefs: [...list.querySelectorAll('a')].map((a) => a.getAttribute('href')), listHidden: list.hidden || !list.getClientRects().length,
      clearShown: !f.querySelector('.find-clear').hidden, focus: document.activeElement === i, menuOpen: !!(document.getElementById('menu') || {}).open }; }, sel);
  const shownNow = await page.evaluate((sel) => { const el = document.querySelector(sel); return el.getClientRects().length > 0 && getComputedStyle(el).visibility !== 'hidden'; }, sel);
  if (!shownNow) { add(`${inMenu ? 'the menu\'s' : 'the masthead\'s'} search does not show, so no reader can reach it`); return { problems, copies: info.copies }; }
  const out = { problems, copies: info.copies, copy: inMenu ? 'menu' : 'masthead' };
  const type = async (words) => { try { await page.fill(sel, words, { timeout: 5000 }); return true; } catch (e) { add(`the field could not be typed into: ${String(e.message || e).split('\n')[0].slice(0, 80)}`); return false; } };
  if (info.rule) {
    if (!(await type(info.rule))) return out;
    await page.waitForTimeout(380);
    const r = await read(); out.byNumber = { asked: info.rule, status: r.status, links: r.hrefs.length };
    const m = /^(\d+) rules? match(?:es)? \u201c(.*)\u201d\.$/.exec(r.status);
    if (!r.hrefs.includes('#rule-' + info.rule.replace('.', '-'))) add(`typing the rule number ${info.rule} brings no link to that rule`);
    if (!m || +m[1] !== r.hrefs.length || m[2] !== info.rule) add(`after typing ${info.rule} the status line reads "${r.status.slice(0, 60)}" beside ${r.hrefs.length} link(s); it gives the count and the typed words`);
    if (r.listHidden) add('the list of results does not show while rules match');
    if (!r.clearShown) add('Clear the search does not show while the field holds text');
    if (!r.focus) add('focus left the field while the results were written');
  }
  if (!(await type('zzqxj'))) return out;
  await page.waitForTimeout(380);
  const none = await read(); out.none = none.status;
  if (none.status !== 'No rule number, title or token name matches \u201czzqxj\u201d. Check the spelling or try one word.') add(`a word no rule holds brings the status line "${none.status.slice(0, 70)}"; it gives the advice in the same line`);
  if (none.hrefs.length || !none.listHidden) add('a word no rule holds still shows a list of results');
  await page.press(sel, 'Escape'); await page.waitForTimeout(120);
  const esc = await read();
  if (esc.value !== '' || esc.status !== '' || !esc.focus) add('Escape did not empty the field and its status line with focus kept in the field');
  if (inMenu && !esc.menuOpen) add('Escape in a field that holds text closed the menu; the first Escape empties the field and the dialog stays open');
  if (inMenu) { await page.keyboard.press('Escape'); await page.waitForTimeout(150); if ((await read()).menuOpen) add('a second Escape, with the field empty, did not close the menu'); }
  // the page goes back as the next check expects it: the menu closed, nothing focused, the top of the page
  await page.evaluate(() => { const m = document.getElementById('menu'); if (m && m.open) m.close(); if (document.activeElement && document.activeElement.blur) document.activeElement.blur(); window.scrollTo(0, 0); });
  return out;
}

async function checkPage(browser, file, widths, opts = {}) {
  const report = { file: path.relative(ROOT, file), checked: new Date().toISOString(), axe: AXE ? path.relative(ROOT, AXE) : null, runs: [], failures: [] };
  // Gate 2 (D2-1697): a page that carries its fonts may ask no outside host for anything
  const ownFonts = /<style id="oa-fonts">/.test(fs.readFileSync(file, 'utf8').slice(0, 2000000));
  const allowed = ownFonts ? [] : ALLOWED_HOSTS;
  report.fonts = ownFonts ? 'embedded' : 'Google Fonts';
  const dir = path.dirname(file); const stem = path.basename(file, '.html');
  const capDir = path.join(dir, 'captures');
  if (opts.captures) fs.mkdirSync(capDir, { recursive: true });
  for (const width of widths) {
    const height = { 1440: 900, 1024: 768, 390: 844, 360: 780 }[width] || 900;
    const ctx = await browser.newContext({ viewport: { width, height }, deviceScaleFactor: 1 });
    const page = await ctx.newPage();
    const outside = new Set(); const errors = [];
    const fontAsks = [];
    page.on('request', (req) => { const u = req.url(); if (/^(file|data|blob|about):/.test(u)) return; const h = new URL(u).hostname; if (!allowed.includes(h)) outside.add(h);
      if (ownFonts && (req.resourceType() === 'font' || /fonts\.(googleapis|gstatic)\.com/.test(h))) fontAsks.push(u.slice(0, 120)); });
    page.on('pageerror', (e) => errors.push(String(e.message || e).slice(0, 200)));
    // Round 1: the page's own load event first. At 9 MB the parser outlasts the network's 500 ms of quiet, so networkidle
    // alone hands the checks a page whose last chapters are not yet in the DOM; then the fonts and other requests settle.
    await page.goto('file://' + file, { waitUntil: 'load', timeout: NAV_TIMEOUT }); await atRest(page);
    await page.waitForLoadState('networkidle', { timeout: 15000 }).catch(() => {});   // the fonts' requests may linger; the page itself has loaded
    await page.evaluate(() => document.fonts.ready);
    await page.waitForTimeout(500);
    if (opts.mutate) await page.evaluate(opts.mutate);
    const a = await audit(page);
    // D2-975: no U+2011 in the page's text or names
    a.nbHyphen = await page.evaluate(() => {
      const hits = []; const where = (el) => { const st = el && el.closest && el.closest('[data-specimen]'); const sec = el && el.closest && el.closest('section[id]'); return st ? st.getAttribute('data-specimen') : sec ? '#' + sec.id : (el && el.tagName || '').toLowerCase(); };
      const w = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
      for (let n = w.nextNode(); n; n = w.nextNode()) {
        if (!n.textContent.includes('\u2011')) continue;
        const el = n.parentElement; if (el && el.closest('script, style')) continue;
        hits.push({ where: where(el), in: 'text', text: n.textContent.trim().slice(0, 50) });
      }
      for (const el of document.querySelectorAll('[alt], [title], [aria-label], [aria-description], [placeholder], [data-frame-name], [aria-roledescription]')) {
        for (const k of ['alt', 'title', 'aria-label', 'aria-description', 'placeholder', 'data-frame-name', 'aria-roledescription']) {
          const v = el.getAttribute(k); if (v && v.includes('\u2011')) hits.push({ where: where(el), in: k, text: v.slice(0, 50) });
        }
      }
      if (document.title.includes('\u2011')) hits.push({ where: 'title', in: 'title', text: document.title.slice(0, 50) });
      return hits;
    });
    a.idsHeld = await page.evaluate(() => [...document.querySelectorAll('span.nw')].filter((x) => /^(?:CL|R|U|S|E)-\w/.test(x.textContent)).length);
    // D2-965, D2-1134: an opener sits in the chapter head, before the first rule, whole in its frame
    a.openers = await page.evaluate(() => [...document.querySelectorAll('.plate--opener')].map((f) => {
      const box = f.querySelector('.plate-scroll'); const st = f.querySelector('.plate-stage');
      const ch = f.closest('.chapter'); const rule = ch && ch.querySelector('.rule');
      const inHead = !!f.closest('.ch-head') && (!rule || (f.compareDocumentPosition(rule) & Node.DOCUMENT_POSITION_FOLLOWING) > 0);
      return { specimen: st ? st.getAttribute('data-specimen') : null, chapter: ch ? ch.id : null, inHead, scrolls: box ? box.scrollWidth > box.clientWidth + 1 : null };
    }));
    // DR-203: the code a builder copies draws what the guide shows
    a.code = opts.mutate ? await codeMatch(page) : await codeMatchFresh(ctx, file);   // a plant changes this page, so it runs here
    // D2-1133: the guide stays light with the device set to dark
    const dk = await lightOnDark(page);
    a.lightOnDark = { elements: dk.elements, attribute: dk.attribute, scheme: dk.scheme, deviceDark: dk.dark, changed: dk.changed.length, first: dk.changed.slice(0, 5) };
    // DR-179, DR-209: the 41 switch at 24 px; at this run's scale, 1x, the fit shows
    const failsSwitch = [];
    a.fitSwitch = await fitSwitch(page, 1);
    if (a.fitSwitch.problems.length) failsSwitch.push({ key: 'fitSwitch', msg: `${width}: ${a.fitSwitch.problems.length} glyph(s) of the 41 off the 1x and 2x switch (DR-179, DR-209, DR-499), first: ${JSON.stringify(a.fitSwitch.problems[0])}` });
    // Apply 3b (R11): a mark with more than one drawing shows exactly one; at this run's scale, 1x, the pixel master
    a.oneDrawing = await oneDrawing(page, 1, false);
    if (a.oneDrawing.problems.length) failsSwitch.push({ key: 'oneDrawing', msg: `${width}: ${a.oneDrawing.problems.length} mark(s) that do not show exactly the one drawing this screen takes (R11, R-A), first: ${JSON.stringify(a.oneDrawing.problems[0])}` });
    // (the same marks under print media are read last in this width's run, just before its page closes)
    // Apply 3b, stage 3 (B26, Spec 17b, R15): the space after r; the reader rows on the first width
    a.afterR = await afterR(page, width === widths[0]);
    if (a.afterR.problems.length) failsSwitch.push({ key: 'afterR', msg: `${width}: ${a.afterR.problems.length} fault(s) in the space after r (B26, Spec 17b, R15), first: ${JSON.stringify(a.afterR.problems[0])}` });
    // round 2 (call 6, PP-M1, PP-M2): each chapter's For builders block offers tokens.css as the one route, says it holds no
    // themes, and holds no surface class or theme of its own, so no reader takes it for tokens.css
    if (width === widths[0]) {
      a.builderBlocks = await page.evaluate(() => [...document.querySelectorAll('.closer[id$="-builders"]')].map((c) => {
        const words = [...c.querySelectorAll(':scope > p')].map((p) => p.textContent).join(' ');
        const code = (c.querySelector('pre') || {}).textContent || '';
        const why = [];
        if (!c.querySelector('[data-oa-download="tokens-download"]')) why.push('no tokens.css download');
        if (!/holds no themes/.test(words)) why.push('its words do not say the block holds no themes');
        if (!/the body takes no surface class/.test(words)) why.push('its words do not say the body takes no surface class');
        if (/works on its own|or copy this chapter/i.test(words + ' ' + code)) why.push('it offers the block as a route of its own');
        if (/\.oa-surface-[a-z]+\s*\{|data-oa-theme|prefers-color-scheme/.test(code)) why.push('its block holds a surface class or a theme');
        if (/class="oa-surface-/.test(code)) why.push('its block puts a surface class on the body');
        return { closer: c.id, why };
      }).filter((x) => x.why.length));
      for (const b of a.builderBlocks) failsSwitch.push({ key: 'builderBlock', msg: `${width}: ${b.closer}: ${b.why.join('; ')} (call 6 of round 2, PP-M1, PP-M2)` });
    }
    // Gate 2 fix pass (CD-S2, DT-M1): every failure plate's caption leads "Fails Rule NN.N." in bold, and no Files list
    // names a studio path
    if (width === widths[0]) {
      a.fixPass = await page.evaluate(() => {
        const caps = [...document.querySelectorAll('figure.plate--failure')].map((f) => {
          const c = f.querySelector(':scope > .plate-cap'); const sid = (f.querySelector('[data-specimen]') || {}).getAttribute ? f.querySelector('[data-specimen]').getAttribute('data-specimen') : f.id;
          // the shell's Illustrative label may stand first (C-S8); the caption's own words lead with the bold "Fails Rule"
          const kids = c ? [...c.children].filter((k) => !k.classList.contains('illus')) : [];
          const lead = kids[0] && /^(STRONG|B)$/.test(kids[0].tagName) ? kids[0] : null;
          const words = c ? [...c.childNodes].filter((n) => !(n.nodeType === 1 && n.classList.contains('illus'))).map((n) => n.textContent).join('').trim() : '';
          const ok = !!(c && lead && /^Fails Rules? \d{2}\.\d{1,3}\b/.test(lead.textContent.trim()) && words.startsWith(lead.textContent.trim()));
          return { sid, ok, text: c ? c.textContent.trim().slice(0, 60) : '(no caption)' };
        });
        const files = [...document.querySelectorAll('.file-list li')].map((li) => li.textContent.replace(/\s+/g, ' ').trim()).filter((t) => /(?:^|[\s(])(?:work|brief|source|deliverables)\/|\.(?:py|mjs|js|md)\b/.test(t));
        return { failurePlates: caps.length, badCaps: caps.filter((x) => !x.ok), fileItems: document.querySelectorAll('.file-list li').length, studioFiles: files };
      });
      for (const c of a.fixPass.badCaps) failsSwitch.push({ key: 'failureLead', msg: `${width}: the failure plate ${c.sid}'s caption does not lead with "Fails Rule NN.N." in bold: "${c.text}" (CD-S2)` });
      for (const f of a.fixPass.studioFiles) failsSwitch.push({ key: 'filesShip', msg: `${width}: a Files list names a studio path: "${f.slice(0, 90)}" (DT-M1)` });
    }
    // round 1: chapter 26's table against tokens.json, once
    if (width === widths[0]) {
      a.tokenTable = await tokenTable(page);
      if (a.tokenTable) for (const pr of a.tokenTable.problems) failsSwitch.push({ key: 'tokenTable', msg: `${width}: the token table: ${pr}` });
      // round 5 (R5-2, R5-3): chapter 14's selection guide against the plan, and the palette plate against its own values
      const forms = planFacts();
      a.selectionGuide = await selectionGuide(page, forms || []);
      if (a.selectionGuide) {
        if (!forms) failsSwitch.push({ key: 'selectionGuide', msg: `${width}: the plan file could not be read` });
        for (const pr of a.selectionGuide.problems) failsSwitch.push({ key: 'selectionGuide', msg: `${width}: Choose a chart: ${pr}` });
      }
      const tf = tokenFacts();
      a.paletteSpec = await paletteSpec(page, tf && tf.version);
      if (a.paletteSpec) for (const pr of a.paletteSpec.problems) failsSwitch.push({ key: 'paletteSpec', msg: `${width}: the palette specification: ${pr}` });
    }
    a.frames = await frameAudit(page);
    a.fit = await fitAudit(page);
    // Apply 1: the shell pass and the guide's own search
    a.apply1 = await apply1Audit(page);
    for (const pr of a.apply1.problems) failsSwitch.push({ key: pr.key, msg: `${width}: ${pr.why}` });
    a.find = await findAudit(page);
    for (const pr of a.find.problems) failsSwitch.push({ key: pr.key, msg: `${width}: Find a rule: ${pr.why} (B33)` });
    const fails = failuresFrom(a, width);
    fails.push(...failsSwitch);
    const sb = { audit: await sbAudit(page) };
    if (!opts.skipStageB) {
      sb.forced = await sbForced(page);
      if (width === 1440 || opts.plant) sb.reduced = await sbReduced(page);
      // D2-1103 (stage C): phones take the sideways test with text at 200 percent, as 1024 px has since round 3
      if (width <= 390) sb.spacing = await sbSpacing(page, ['spacing', 'zoom'], true);
      else if (width === 1024 || opts.zoomScroll) sb.spacing = await sbSpacing(page, ['zoom'], true);
      sb.menu = await sbMenu(page);
    }
    fails.push(...sbFailures(sb, width));
    a.stageB = { icons: sb.audit.icons, stateStages: sb.audit.stateStages, statePictures: sb.audit.statePictures, inlineTargets: sb.audit.inlineTargets || 0, missingFamily: sb.audit.missingFamily, markReaders: sb.audit.marks.readers, glyphParts: sb.forced ? sb.forced.glyphParts : null, useParts: sb.forced ? sb.forced.useParts : null,
      menu: sb.menu ? (sb.menu.problems.length ? sb.menu.problems : 'opens, holds focus, closes by Escape and Close, returns focus') : 'not shown at this width',
      forcedWordmark: sb.forced ? (sb.forced.wordmark.length ? sb.forced.wordmark : 'one color in dark and light') : null };
    for (const o of a.openers) {
      if (!o.inHead) fails.push({ key: 'openerFit', msg: `${width}: the opener ${o.specimen} in #${o.chapter} sits outside the chapter head or after a rule (D2-1134)` });
      if (o.scrolls) fails.push({ key: 'openerFit', msg: `${width}: the opener ${o.specimen} in #${o.chapter} scrolls in its frame; an opener fits the column at true size (D2-965)` });
    }
    if (a.code.bad.length) fails.push({ key: 'codeMatch', msg: `${width}: ${a.code.bad.length} live code stage(s) draw differently from the code a builder copies (DR-203), first: ${JSON.stringify(a.code.bad[0])}` });
    if (!dk.dark) fails.push({ key: 'lightOnDark', msg: `${width}: the browser did not take the dark device setting, so the test could not run` });
    if (dk.attribute !== 'light' || !/only/.test(dk.scheme) || !/light/.test(dk.scheme)) fails.push({ key: 'lightOnDark', msg: `${width}: the root reads data-oa-theme=${JSON.stringify(dk.attribute)} and color-scheme "${dk.scheme}"; the guide forces "light" and "only light" (D2-1133)` });
    if (dk.changed.length) fails.push({ key: 'lightOnDark', msg: `${width}: ${dk.changed.length} element(s) change color with the device set to dark; the guide stays light (DR-204, D2-1133), first: ${JSON.stringify(dk.changed[0])}` });
    if (a.nbHyphen.length) fails.push({ key: 'nbHyphen', msg: `${width}: ${a.nbHyphen.length} U+2011 non-breaking hyphen(s) in text or names, which the page's fonts do not draw and a search for the ID misses (D2-975); first: ${JSON.stringify(a.nbHyphen[0])}` });
    if (a.fit.under.length) fails.push({ key: 'fitFloor', msg: `${width}: ${a.fit.under.length} plate(s) whose Fit to window sets text under 13 px: ${a.fit.under.slice(0, 8).map((x) => `${x.specimen} (${x.smallest} px at ${Math.round(x.scale * 100)}%, "${x.sample}")`).join('; ')}` });
    let axe = null;
    if (!opts.skipAxe) {
      axe = await runAxe(page);
      if (axe && axe.length) fails.push({ key: 'axe', msg: `${width}: axe ${axe.map((v) => v.id + ' x' + v.nodes).join(', ')}` });
      if (!axe) fails.push({ key: 'axe', msg: `${width}: axe-core not found (set AXE_PATH; see the shell notes, section 6)` });
    }
    let focus = null;
    if ((width === 1440 || width === 390) && !opts.skipFocus) {
      focus = await focusAudit(page, 60);
      const noRing = focus.filter((x) => !x.ring); const hidden = focus.filter((x) => x.obscured);
      if (noRing.length) fails.push({ key: 'focus', msg: `${width}: ${noRing.length} focus stop(s) without a 2 px outline at 3 to 1 (G-1), first: ${JSON.stringify(noRing[0])}` });
      if (hidden.length) fails.push({ key: 'focus', msg: `${width}: ${hidden.length} focus stop(s) hidden under the masthead, first: ${JSON.stringify(hidden[0])}` });
    }
    if (outside.size) fails.push({ key: 'requests', msg: `${width}: outside requests to ${[...outside].join(', ')}` });
    if (fontAsks.length) fails.push({ key: 'fontsLocal', msg: `${width}: the page carries its fonts and still asked a server for ${fontAsks.length} font file(s) or stylesheet(s), first: ${fontAsks[0]} (D2-1697)` });
    if (errors.length) fails.push({ key: 'errors', msg: `${width}: script errors: ${errors.slice(0, 3).join(' | ')}` });
    // K-S2 (round 1 fix pass): last before the captures, since it draws every kit chart
    a.chartEdges = await chartEdges(page);
    for (const o of a.chartEdges.outside) fails.push({ key: 'chartEdges', msg: `${width}: ${o.where}: a ${o.shape} paints ${o.by} px outside its drawing; every shape stays inside the drawing's box (CD RM1, K-S2)` });
    report.runs.push({ width, ...a, axe, focusStops: focus ? focus.length : null, focusProblems: focus ? focus.filter((x) => !x.ring || x.obscured).slice(0, 10) : null });
    report.failures.push(...fails);
    if (opts.captures && (width === 1440 || width === 390)) {
      const secs = await page.evaluate(() => [...document.querySelectorAll('main > section[id]')].map((s) => s.id));
      // a capture of a section the page no longer holds (such as signal-grid after the lockmark rename) is removed, so
      // the folder shows this page and nothing older
      const mine = new RegExp(`^${stem.replace(/[.*+?^${}()|[\]\\]/g, '\\$&')}-${width}-(.+)\\.jpg$`);
      for (const f of fs.readdirSync(capDir)) { const m = f.match(mine); if (m && !secs.includes(m[1])) fs.rmSync(path.join(capDir, f)); }
      await page.evaluate(() => window.scrollTo(0, 0));
      for (const id of secs) {
        const loc = page.locator(`main > section[id="${id}"]`);
        const box = await loc.boundingBox();
        if (!box || box.height > 30000) continue;
        // Apply 1: a section taller than the window makes the browser lay the whole page out again to shoot it, which takes
        // 31 to 44 s a section on a 15 MB page (measured on version 21's page and on this one), past the default 30 s; the
        // capture takes the page load's own limit, so it ends or fails as a load does and never stops the run half way
        await loc.screenshot({ path: path.join(capDir, `${stem}-${width}-${id}.jpg`), type: 'jpeg', quality: width === 1440 ? 82 : 78, timeout: NAV_TIMEOUT });
      }
    }
    // CA-M2: last, since it types into live specimens
    if (!opts.skipStageB) {
      const typed = await sbTyped(page);
      if (typed.small.length) report.failures.push({ key: 'iconTargets', msg: `${width}: ${typed.small.length} control(s) that show after typing, holding a glyph under 44 by 44 px (B-1, CA-M2), first: ${JSON.stringify(typed.small[0])}` });
      report.runs[report.runs.length - 1].typed = { fields: typed.fields, shown: typed.shown };
    }
    // Apply 3b (R11): last in this width's run, the same marks under print media, at 1440 and 390 px, where the pixel
    // masters' query must not match. It is last so that no other test reads a page that was ever set to print.
    if (width === 1440 || width === 390) {
      await page.emulateMedia({ media: 'print' });
      await page.waitForTimeout(50);
      const odp = await oneDrawing(page, 1, true);
      report.runs[report.runs.length - 1].oneDrawingPrint = odp;
      if (odp.problems.length) report.failures.push({ key: 'oneDrawing', msg: `${width}, print media: ${odp.problems.length} mark(s) that do not print exactly the one drawing print takes (R11, R-A), first: ${JSON.stringify(odp.problems[0])}` });
    }
    await ctx.close();
  }
  // DR-179, DR-209 on high-density screens: the master shows alone wherever the switch stands, in a run of its own
  report.hiDpi = [];
  for (const [width, dpr] of (opts.hiDpi || [])) {
    const ctx = await browser.newContext({ viewport: { width, height: { 1440: 900, 390: 844 }[width] || 900 }, deviceScaleFactor: dpr });
    const page = await ctx.newPage();
    await page.goto('file://' + file, { waitUntil: 'load', timeout: NAV_TIMEOUT }); await atRest(page);
    await page.waitForLoadState('networkidle', { timeout: 15000 }).catch(() => {});   // the fonts' requests may linger; the page itself has loaded
    await page.evaluate(() => document.fonts.ready);
    if (opts.mutate) await page.evaluate(opts.mutate);
    const r = await fitSwitch(page, dpr);
    const od = await oneDrawing(page, dpr, false);
    report.hiDpi.push({ width, dpr, glyphs: r.glyphs, pairs: r.pairs, pairs48: r.pairs48, masterShown: r.masterShown, fixed: r.fixed, lines: r.lines, lineRead: r.lineRead, problems: r.problems.slice(0, 10),
      oneDrawing: { marks: od.marks, shown: od.shown, problems: od.problems.slice(0, 10) } });
    if (r.problems.length) report.failures.push({ key: 'fitSwitch', msg: `${width} at ${dpr}x: ${r.problems.length} glyph(s) of the 41 off the 1x and 2x switch (DR-179, DR-209, DR-499), first: ${JSON.stringify(r.problems[0])}` });
    if (od.problems.length) report.failures.push({ key: 'oneDrawing', msg: `${width} at ${dpr}x: ${od.problems.length} mark(s) that do not show exactly the one drawing this screen takes (R11, R-A), first: ${JSON.stringify(od.problems[0])}` });
    await ctx.close();
  }
  // round 1: each code set's keyboard path, and every moving specimen
  if (opts.keys !== false) {
    const kw = KEY_WIDTHS.filter((w) => widths.includes(w));
    const k = await keyPaths(browser, file, kw.length ? kw : [widths[0]], opts);
    report.keys = { widths: kw, sets: k.sets, specimens: k.specimens, withKeys: k.withKeys, paths: k.paths, walks: k.walks, steps: k.steps, missing: k.missing, problems: k.problems.slice(0, 20) };
    const need = k.missing.filter((x) => /^c-18-/.test(x));
    if (need.length) report.failures.push({ key: 'keyPath', msg: `${need.length} chapter 18 code set(s) with no keys file: ${need.join(', ')}` });
    for (const pr of k.problems) report.failures.push({ key: 'keyPath', msg: `${pr.width || ''}${pr.width ? ' ' : ''}${pr.set}${pr.theme ? ' (' + pr.theme + ')' : ''}${pr.path ? ', "' + pr.path + '"' : ''}${pr.step ? ', step ' + pr.step + (pr.key ? ' (' + pr.key + ')' : '') : ''}: ${pr.why}` });
  }
  if (opts.motion !== false) {
    const m = await motionAudit(browser, file, opts);
    report.motion = { players: m.players, failurePlates: m.failurePlates, reduced: m.reduced, problems: m.problems };
    for (const pr of m.problems) report.failures.push({ key: 'motionPlay', msg: `${pr.where}: ${pr.why}` });
  }
  // round 2 (D2-1544): no red pixel touches Prussian, in any stage, before or after Send
  if (opts.redPrussian !== false) {
    const rp = await redPrussian(browser, file, opts);
    report.redPrussian = { width: 1440, stages: rp.stages, captured: rp.captured, exempt: rp.exempt, forms: rp.forms, sends: rp.sends, hits: rp.hits.slice(0, 20) };
    for (const h of rp.hits) report.failures.push({ key: 'redTouchesPrussian', msg: `1440: ${h.stage}, ${h.when}: ${h.why || `${h.pixels} Pillar Red pixel(s) within ${RP_REACH} px of Prussian, first at ${h.first.x}, ${h.first.y} in the stage; red never sits on Prussian (Rule 05.3)`}` });
  }
  // Gate 2 (D2-1697): with every outside request blocked, the page's own fonts load
  if (ownFonts && opts.fontsLocal !== false) {
    report.fontsLocal = [];
    for (const w of widths.filter((x) => x === 1440 || x === 390)) {
      const f = await fontsLocal(browser, file, w, opts);
      report.fontsLocal.push(f);
      for (const pr of f.problems) report.failures.push({ key: 'fontsLocal', msg: `${w}: ${pr}` });
    }
  }
  // Gate 2 (D2-1698): the "Where to start" page, its links and its focus order
  if (opts.start !== false) {
    report.start = [];
    for (const w of widths) {
      const st = await startAudit(browser, file, w, opts);
      if (!st) break;
      report.start.push(st);
      for (const pr of st.problems) report.failures.push({ key: pr.key, msg: `${w}: ${pr.why}` });
    }
  }
  report.pass = report.failures.length === 0;
  return report;
}

// ------------------------------------------------------------------------------------------------ Gate 2
// fontsLocal  A page that carries its fonts loads them with the network shut. A fresh page in a context that blocks
//             every http and https request (and records it): each @font-face rule in the page's stylesheets takes its
//             src from a data: URL, each of the guide's faces (Inter 400 and 700, Inter Tight 800, Lora italic 400)
//             loads through document.fonts with status "loaded", the browser lists no resource from a server, and
//             nothing was blocked. The families are read from the page, so a family the page names and cannot load fails.
const FACES = ['400 16px "Inter"', '700 16px "Inter"', '800 16px "Inter Tight"', 'italic 400 16px "Lora"'];
async function fontsLocal(browser, file, width, opts = {}) {
  const ctx = await browser.newContext({ viewport: { width, height: { 1440: 900, 390: 844 }[width] || 900 }, deviceScaleFactor: 1 });
  const blocked = [];
  await ctx.route(/^https?:/, (route) => { blocked.push(route.request().url().slice(0, 120)); route.abort(); });
  const page = await ctx.newPage();
  await page.goto('file://' + file, { waitUntil: 'load', timeout: NAV_TIMEOUT }); await atRest(page);
  await page.evaluate(() => document.fonts.ready);
  if (opts.mutate) { await page.evaluate(opts.mutate); await page.waitForTimeout(600); await page.evaluate(() => document.fonts.ready); }
  const r = await page.evaluate(async (faces) => {
    const rules = [];
    for (const sh of document.styleSheets) {
      let list; try { list = sh.cssRules; } catch (e) { rules.push({ family: '?', src: 'a stylesheet the page cannot read' }); continue; }
      for (const ru of list) if (ru instanceof CSSFontFaceRule) rules.push({ family: ru.style.getPropertyValue('font-family').replace(/["']/g, ''), src: ru.style.getPropertyValue('src').slice(0, 60) });
    }
    const loads = [];
    for (const f of faces) {
      let got = []; try { got = await document.fonts.load(f, 'Ag'); } catch (e) { got = []; }
      loads.push({ face: f, faces: got.length, loaded: got.filter((x) => x.status === 'loaded').length });
    }
    const resources = performance.getEntriesByType('resource').map((x) => x.name).filter((n) => /^https?:/.test(n)).map((n) => n.slice(0, 120));
    const loaded = [...document.fonts].filter((f) => f.status === 'loaded').map((f) => `${f.family} ${f.style} ${f.weight} ${f.unicodeRange.split(',')[0]}`);
    return { rules, loads, resources, loaded };
  }, FACES);
  await ctx.close();
  const problems = [];
  const fromServer = r.rules.filter((x) => !/^url\("?data:/.test(x.src));
  if (!r.rules.length) problems.push('the page holds no @font-face rule, so its fonts cannot come from inside it');
  for (const x of fromServer) problems.push(`an @font-face for ${x.family} takes its src from ${x.src}, not a data URL inside the page`);
  for (const l of r.loads) if (!l.faces || l.loaded < l.faces) problems.push(`${l.face} did not load from the page with the network shut (${l.loaded} of ${l.faces} face(s) loaded)`);
  if (blocked.length) problems.push(`with the network shut the page still asked for ${blocked.length} outside file(s), first: ${blocked[0]}`);
  if (r.resources.length) problems.push(`the browser lists ${r.resources.length} resource(s) from a server, first: ${r.resources[0]}`);
  return { width, rules: r.rules.length, dataRules: r.rules.length - fromServer.length, loads: r.loads, loaded: r.loaded, blocked: blocked.length, problems };
}

// startPage and startFocus  The "Where to start" page (D2-1698), in a fresh page per width. Structure: its place between
//             the contents and the first part; a link to it from the cover, the contents, the rail and the phone menu;
//             four routes (newcomer, designer, builder, writer; the fourth from Apply 1, FE13-11) of four to seven steps;
//             each step link lands on an id inside
//             a rule, a chapter, a part, the appendix or the colophon, and is 44 px tall at least; a later step holds
//             no link. Focus: from
//             the page's own heading, as a reader arriving from the contents has it, Tab visits each visible control
//             in the page once and in document order, each with a 2 px outline, in view below the masthead. Links:
//             each step, focused and opened with Enter, moves focus to what it opens (its heading, or the target
//             itself), and the way back that appears there, opened with Enter, puts focus on that same step.
async function startAudit(browser, file, width, opts = {}) {
  const ctx = await browser.newContext({ viewport: { width, height: { 1440: 900, 1024: 768, 390: 844, 360: 780 }[width] || 900 }, deviceScaleFactor: 1 });
  const page = await ctx.newPage();
  await page.goto('file://' + file, { waitUntil: 'load', timeout: NAV_TIMEOUT }); await atRest(page);
  await page.evaluate(() => document.fonts.ready);
  await page.waitForTimeout(300);
  if (opts.mutate) await page.evaluate(opts.mutate);
  const has = await page.evaluate(() => !!document.getElementById('start'));
  if (!has) { await ctx.close(); return null; }
  const problems = [];
  const s = await page.evaluate(() => {
    const st = document.getElementById('start'), out = { why: [] };
    const after = (a, b) => !!(a && b && (a.compareDocumentPosition(b) & Node.DOCUMENT_POSITION_FOLLOWING));
    const firstPart = document.querySelector('section.part');
    if (!after(document.getElementById('contents'), st) || (firstPart && !after(st, firstPart))) out.why.push('the page does not sit between the contents and the first part');
    const linked = { cover: '.cover a[href="#start"]', contents: '#contents a[href="#start"]', rail: '.rail a[href="#start"]', menu: '#menu a[href="#start"]' };
    for (const [k, sel] of Object.entries(linked)) if (!document.querySelector(sel)) out.why.push(`no link to it from the ${k}`);
    const routes = [...st.querySelectorAll('.route')];
    out.routes = routes.map((r) => ({ id: r.getAttribute('data-route'), steps: r.querySelectorAll('.route-step').length, later: r.querySelectorAll('[data-later]').length }));
    // Apply 1 (FE13-11, B15): a fourth route, for a writer, after the three approved ones
    if (routes.map((r) => r.getAttribute('data-route')).join() !== 'newcomer,designer,builder,writer') out.why.push(`its routes are ${out.routes.map((r) => r.id).join(', ')}; the page holds newcomer, designer, builder and writer, in that order`);
    for (const r of out.routes) if (r.steps < 4 || r.steps > 7) out.why.push(`route ${r.id} has ${r.steps} steps; four to seven`);
    out.links = 0; out.targets = {};
    for (const a of st.querySelectorAll('a[href]')) {
      out.links++;
      const href = a.getAttribute('href'); const t = href.startsWith('#') ? document.getElementById(decodeURIComponent(href.slice(1))) : null;
      if (!t) { out.why.push(`the link "${a.textContent.trim().slice(0, 40)}" goes to ${href}, which matches no id`); continue; }
      if (a.classList.contains('step-go')) {
        const home = t.closest('.rule, section.chapter, section.appendix, section.part, section.contents, footer.colophon');
        if (!home) out.why.push(`the step "${a.textContent.trim().slice(0, 40)}" opens ${href}, which sits in no rule, chapter, part, appendix or the colophon`);
        out.targets[href] = home ? (home.id || home.className) : null;
      }
      if (a.closest('[data-later]')) out.why.push(`the later step "${a.closest('[data-later]').textContent.trim().slice(0, 40)}" holds a link`);
      const r = a.getBoundingClientRect(), cs = getComputedStyle(a);
      // a step is a row 44 px tall at least; a link in the routes' line of text holds Rule 18.5's 24 px (fix pass, CD-A2)
      const minH = a.classList.contains('step-go') ? 44 : 24;
      if (cs.display !== 'none' && r.width > 0 && (r.height < minH - 0.5 || r.width < 24)) out.why.push(`the link "${a.textContent.trim().slice(0, 40)}" is ${Math.round(r.width)} by ${Math.round(r.height)} px; it stands ${minH} px tall at least`);
    }
    for (const li of st.querySelectorAll('[data-later]')) if (li.querySelector('a, button, [tabindex]:not([tabindex="-1"])')) out.why.push('a later step holds a control');
    return out;
  });
  for (const w of s.why) problems.push({ key: 'startPage', why: w });
  // Focus order from the page's heading
  const expected = await page.evaluate(() => {
    const vis = (el) => { const r = el.getBoundingClientRect(); if (!r.width && !r.height) return false; for (let e = el; e; e = e.parentElement) { const cs = getComputedStyle(e); if (cs.display === 'none' || cs.visibility === 'hidden') return false; } return true; };
    const els = [...document.querySelectorAll('#start :is(a[href], button, summary, input, select, textarea, [tabindex])')].filter((el) => el.tabIndex >= 0 && !el.disabled && vis(el));
    els.forEach((el, i) => el.setAttribute('data-oa-fo', String(i)));
    return els.map((el) => (el.textContent || '').trim().replace(/\s+/g, ' ').slice(0, 40));
  });
  await page.evaluate(() => { location.hash = '#start'; });
  await page.waitForTimeout(250);
  const startFocus = await page.evaluate(() => document.activeElement && document.activeElement.id);
  if (startFocus !== 'start-h') problems.push({ key: 'startFocus', why: `opening #start put focus on ${startFocus || 'nothing'}, not the page's heading` });
  const walk = [];
  for (let i = 0; i < expected.length + 2; i++) {
    await page.keyboard.press('Tab');
    const r = await page.evaluate(() => {
      const el = document.activeElement; if (!el || el === document.body) return { out: true };
      const inside = !!el.closest('#start');
      const cs = getComputedStyle(el); const b = el.getBoundingClientRect(); const head = document.querySelector('.masthead');
      const hb = head ? head.getBoundingClientRect().bottom : 0;
      return { inside, n: el.getAttribute('data-oa-fo'), label: (el.textContent || '').trim().replace(/\s+/g, ' ').slice(0, 40),
        ring: cs.outlineStyle !== 'none' && parseFloat(cs.outlineWidth) >= 2, inView: b.top >= hb - 1 && b.bottom <= innerHeight + 1 };
    });
    if (!r.inside) break;
    walk.push(r);
  }
  const order = walk.map((x) => x.n);
  const want = expected.map((_, i) => String(i));
  if (order.join() !== want.join()) {
    const k = want.findIndex((x, i) => order[i] !== x);
    problems.push({ key: 'startFocus', why: `Tab visits the page's ${expected.length} controls out of order or not all of them: stop ${k + 1} is ${walk[k] ? `"${walk[k].label}"` : 'outside the page'}, where reading order has "${expected[k] || 'nothing'}"` });
  }
  for (const x of walk) {
    if (!x.ring) problems.push({ key: 'startFocus', why: `the stop "${x.label}" shows no 2 px focus ring` });
    if (!x.inView) problems.push({ key: 'startFocus', why: `the stop "${x.label}" takes focus out of view or under the masthead` });
  }
  // Each step opens what it names, and its way back returns to it
  const steps = await page.evaluate(() => [...document.querySelectorAll('#start .route-step:not([data-later])')].filter((li) => li.querySelector('a.step-go')).map((li, i) => {
    li.setAttribute('data-oa-step', String(i)); return { i, id: li.id, href: li.querySelector('a.step-go').getAttribute('href') }; }));
  let opened = 0, returned = 0;
  for (const stp of steps) {
    if (!stp.id) { problems.push({ key: 'startPage', why: `step link ${stp.i + 1} of the page (${stp.href}) sits in a step with no id, so no way back can return to it` }); continue; }
    await page.evaluate((i) => { document.querySelector(`[data-oa-step="${i}"] a.step-go`).focus(); }, stp.i);
    await page.keyboard.press('Enter');
    await page.waitForTimeout(120);
    const land = await page.evaluate((href) => {
      const t = document.getElementById(decodeURIComponent(href.slice(1))); const a = document.activeElement;
      const back = [...document.querySelectorAll('.return:not([hidden]) a')];
      return { onTarget: !!(t && a && (a === t || t.contains(a))), focus: a ? (a.id || a.tagName) : null, back: back.map((x) => x.getAttribute('href')) };
    }, stp.href);
    if (!land.onTarget) { problems.push({ key: 'startPage', why: `the step ${stp.id} (${stp.href}) put focus on ${land.focus}, outside what it opens` }); continue; }
    opened++;
    if (land.back.join() !== '#' + stp.id) { problems.push({ key: 'startPage', why: `after the step ${stp.id}, the way back reads ${land.back.join(', ') || 'nothing'}; it leads to #${stp.id}` }); continue; }
    await page.evaluate(() => { document.querySelector('.return:not([hidden]) a').focus(); });
    await page.keyboard.press('Enter');
    await page.waitForTimeout(120);
    const home = await page.evaluate(() => document.activeElement && document.activeElement.id);
    if (home !== stp.id) problems.push({ key: 'startPage', why: `the way back from ${stp.href} put focus on ${home || 'nothing'}, not on the step ${stp.id}` });
    else returned++;
  }
  await ctx.close();
  return { width, routes: s.routes, links: s.links, targets: s.targets, focusStops: walk.length, controls: expected.length, ringed: walk.filter((x) => x.ring).length,
    steps: steps.length, opened, returned, problems };
}

// A demo player at rest on its master (call 5), written as a string for page.evaluate, with one fault switched on at a time
function masterPlayer({ frame0 = 'end', resetAtRest = true, runs = true, endFrame = 'end', reducedPlays = false }) {
  return `(() => {
    document.querySelector('.rule .why').insertAdjacentHTML('beforeend', '<div class="sb-mr" data-oa-motion data-oa-rest="master" data-frame="${frame0}"><svg width="80" height="20" viewBox="0 0 80 20" aria-hidden="true" focusable="false"><rect width="10" height="10" fill="currentColor"/></svg><button type="button" data-oa-play data-oa-pause>Play</button><button type="button" data-oa-reset${resetAtRest ? ' aria-disabled="true"' : ''}>Reset</button></div>');
    const box = [...document.querySelectorAll('.sb-mr')].pop(), r = box.querySelector('rect'), reset = box.querySelector('[data-oa-reset]');
    const rest = () => { box.setAttribute('data-frame', '${endFrame}'); if (${resetAtRest}) reset.setAttribute('aria-disabled', 'true'); };
    box.querySelector('[data-oa-play]').addEventListener('click', () => {
      const rm = matchMedia('(prefers-reduced-motion: reduce)').matches;
      if (rm && !${reducedPlays}) { rest(); return; }
      if (!${runs}) return;
      box.setAttribute('data-frame', 'run'); reset.removeAttribute('aria-disabled');
      const a = r.animate([{ transform: 'translateX(-40px)' }, { transform: 'translateX(0px)' }], { duration: 400 });
      a.onfinish = () => { if (!(rm && ${reducedPlays})) rest(); };
    });
  })()`;
}

// ------------------------------------------------------------------------------------------------ self-test
// Each plant puts one fault into a fresh copy of the demo build and names the test that must catch it.
const PLANTS = [
  // Apply 1 (December 10, 2026): the shell pass, the search and the loading aid
  { key: 'checkMark', fault: 'a check mark character in a caption, which the embedded fonts do not hold (FE13-03)', js: () => { document.querySelector('.plate-cap').append(' \u2713'); } },
  { key: 'checkMark', fault: 'a correct label whose check is a character again (FE13-03)', js: () => { document.querySelector('.plate--correct .plate-glyph').textContent = '\u2713'; } },
  { key: 'checkMark', fault: 'a correct label whose check has lost its mask, so it draws a filled box (FE13-03)', js: () => { document.querySelector('.plate--correct .plate-glyph').style.cssText = '-webkit-mask:none;mask:none'; } },
  { key: 'sizeSwitch', fault: 'a size switch with no legend to name it (FE10-15)', js: () => { document.querySelector('.fit-switch legend').remove(); } },
  { key: 'sizeSwitch', fault: 'a size switch drawn as two pressed buttons again (FE10-15)', js: () => { const sw = document.querySelector('.fit-switch'); sw.outerHTML = '<div class="fit-switch" role="group" aria-label="Size of this specimen" hidden><button type="button" aria-pressed="true">True size</button><button type="button" aria-pressed="false">Fit to window</button></div>'; } },
  { key: 'sizeSwitch', fault: 'two plates whose radios share one name, so the arrow keys jump between plates (FE10-15)', js: () => { const sw = document.querySelector('.fit-switch'); sw.closest('figure').insertAdjacentHTML('afterend', '<figure class="plate plate--extra" id="fig-s-plant-twin"><div class="plate-head">' + sw.outerHTML + '</div></figure>'); } },
  { key: 'skipSpecimen', fault: 'a stage with 25 links and no "Skip this specimen" (FE10-21)', js: () => { document.querySelector('figure.plate:not(.plate--code) .plate-stage[role="group"], figure.plate:not(.plate--code) .plate-stage').insertAdjacentHTML('beforeend', '<p>' + '<a href="#top">A link</a> '.repeat(25) + '</p>'); } },
  { key: 'skipSpecimen', expect: false, fault: 'a stage whose 25 links sit inside a closed disclosure, no Tab stops as built (allowed: must not be flagged)', js: () => { document.querySelector('figure.plate:not(.plate--code) .plate-stage').insertAdjacentHTML('beforeend', '<details><summary>More links</summary><p>' + '<a href="#top">A link</a> '.repeat(25) + '</p></details>'); } },
  { key: 'skipSpecimen', fault: 'a "Skip this specimen" link whose caption cannot take focus (FE10-21)', js: () => { const fig = document.querySelector('figure.plate:not(.plate--code)'); const cap = fig.querySelector('.plate-cap'); cap.id = 'cap-plant'; fig.querySelector('.plate-head').insertAdjacentHTML('beforeend', '<a class="skip-spec" href="#cap-plant">Skip this specimen</a>'); } },
  { key: 'skipFailure', fault: 'a "Skip to the failure case" link that lands on a correct plate (FE6-13)', js: () => { const figs = document.querySelectorAll('figure.plate--correct'); figs[0].querySelector('.plate-head').insertAdjacentHTML('beforeend', `<a class="plate-skip" href="#${figs[1].id}">Skip to the failure case</a>`); } },
  { key: 'menuEarly', fault: 'the menu\'s dialog back at the end of the page, where it waits for 15 MB to parse (FE6-07)', js: () => { document.body.append(document.getElementById('menu')); } },
  { key: 'findRule', fault: 'the search with its status region gone (B33)', js: () => { document.querySelectorAll('.find-status').forEach((x) => x.removeAttribute('role')); } },
  { key: 'findRule', fault: 'the search with a placeholder standing in for its label (B33)', js: () => { document.querySelectorAll('search.find').forEach((f) => { f.querySelector('label').remove(); f.querySelector('input').placeholder = 'Find a rule'; }); } },
  { key: 'findRule', fault: 'the search still hidden after the script has run, a field no reader can reach (B33)', js: () => { document.querySelectorAll('search.find').forEach((f) => { f.hidden = true; }); } },
  { key: 'findRule', fault: 'the masthead search\'s panel hidden until the first key, with its status region inside it (the accessibility lead\'s check 2.3)', js: () => { document.querySelector('.find-panel').hidden = true; } },
  { key: 'findRule', widths: [390], fault: 'on a phone, Escape in a field that holds text closes the menu with it (B33)', js: () => { document.getElementById('find-m').addEventListener('keydown', (e) => { if (e.key === 'Escape') document.getElementById('menu').close(); }, true); } },
  { key: 'loadingAid', fault: 'the loading aid left on the root, so far chapters leave the accessibility tree (FE6-05, ruling R5)', js: () => { document.documentElement.classList.add('oa-loading'); } },
  { key: 'colophonRow', fault: 'the colophon with no Editorial commitment row (FE13-01)', js: () => { [...document.querySelectorAll('#colophon .colophon-list > div')].find((d) => d.querySelector('dt').textContent.trim() === 'Editorial commitment').remove(); } },
  { key: 'h1', fault: 'a second h1', js: () => { const h = document.createElement('h1'); h.textContent = 'A second title'; document.querySelector('.chapter .ch-head').append(h); } },
  { key: 'headingOrder', fault: 'an h4 straight after a chapter h2', js: () => { const h = document.createElement('h4'); h.textContent = 'Skipped level'; document.querySelector('.chapter .ch-title').after(h); } },
  { key: 'specimenHeadings', fault: 'an h3 inside a specimen', js: () => { const h = document.createElement('h3'); h.textContent = 'Mockup headline'; document.querySelector('[data-specimen]:not([data-pending])').prepend(h); } },
  { key: 'ruleIds', fault: 'a rule h3 without its Rule ID', js: () => { document.querySelector('.rule .rid').remove(); } },
  { key: 'ruleIds', fault: "a rule h3 whose ID names another chapter", js: () => { document.querySelector('.rule .rid-n').textContent = '09.1'; } },
  { key: 'ruleAnchors', fault: 'a rule block whose id does not match its Rule ID', js: () => { document.querySelector('.rule').id = 'rule-xx'; } },
  { key: 'chapterH3', fault: 'a stray h3 in a chapter', js: () => { const h = document.createElement('h3'); h.textContent = 'Why it works'; document.querySelector('.rule .why').prepend(h); } },
  // board 3, reply 8 (A3): "Choose a chart" as the one heading plate, its label an h3 over h4 question lines, and a group
  // head printed as an h3 in its group block, are allowed; a heading in any other plate, a skipped level inside the
  // heading plate and a group head h3 outside its group block still fail
  { key: 'specimenHeadings', expect: false, fault: 'h4 question lines inside "Choose a chart", the one heading plate (allowed: must not be flagged)', js: headingPlant('clean') },
  { key: 'chapterH3', expect: false, fault: 'the heading plate\'s h3 label and a group head h3 in its group block (allowed: must not be flagged)', js: headingPlant('clean') },
  { key: 'headingOrder', expect: false, fault: 'h2, then the heading plate\'s h3 and h4s, then a group head h3 (allowed: must not be flagged)', js: headingPlant('clean') },
  { key: 'specimenHeadings', fault: 'an h4 inside a plate other than "Choose a chart"', js: () => { const h = document.createElement('h4'); h.textContent = 'Mockup headline'; document.querySelector('[data-specimen]:not([data-pending])').prepend(h); } },
  { key: 'headingOrder', fault: 'an h5 straight after "Choose a chart"\'s h3 label, inside the heading plate', js: headingPlant('skip') },
  { key: 'chapterH3', fault: 'a group head h3 outside its group block', js: headingPlant('looseGroupHead') },
  // chat 11 (contract C4): the application kit's page frames: a page's own headings, landmarks and type at its own width are
  // allowed inside a frame whose page is inert and hidden; the same page left open, a frame in an image stage, and a size
  // off every token at the frame's width still fail
  { key: 'specimenHeadings', expect: false, fault: 'a page\'s h1 and h2 inside an application kit page frame, inert and hidden (allowed: must not be flagged)', js: pageFramePlant('clean') },
  { key: 'specimenLandmarks', expect: false, fault: 'a page\'s header, main and footer inside a page frame, inert and hidden (allowed: must not be flagged)', js: pageFramePlant('clean') },
  { key: 'typeScale', expect: false, fault: 'a 1,024 px page frame\'s title at the title token\'s size for 1,024 px, 88.6 px (allowed: must not be flagged)', js: pageFramePlant('clean') },
  { key: 'pageFrame', expect: false, fault: 'a page frame as the kit writes it, in a group stage (allowed: must not be flagged)', js: pageFramePlant('clean') },
  { key: 'h1', expect: false, fault: 'a page\'s h1 inside a page frame leaves the guide one h1 (allowed: must not be flagged)', js: pageFramePlant('clean') },
  { key: 'specimenHeadings', fault: 'a page\'s h1 inside a page frame whose page is not inert or hidden', js: pageFramePlant('open') },
  { key: 'pageFrame', fault: 'a page frame whose page is not inert or hidden', js: pageFramePlant('open') },
  { key: 'pageFrame', fault: 'a page frame inside an image stage', js: pageFramePlant('imageStage') },
  { key: 'typeScale', fault: 'a 21.3 px line inside a page frame, off every token at its width', js: pageFramePlant('offScale') },
  // 22:07 call: a frame's page is a picture. Its words read at the frame's own width; its links, glyphs and trackers are
  // left to the frame's own tests; a fault at the frame's own width, the same fault outside it, and a frame that is not a
  // closed picture still fail
  { key: 'under13', expect: false, fault: 'a 1,024 px page frame\'s 15 and 17 px words, HTML and SVG, drawn under 13 px on screen by the frame\'s scale (allowed: must not be flagged)', js: pageFramePlant('clean') },
  { key: 'brokenLinks', expect: false, fault: 'a link to no id inside a page frame\'s inert, hidden page, which no reader can follow (allowed: must not be flagged)', js: pageFramePlant('clean') },
  { key: 'under13', fault: '12 px words inside a 300 px page frame drawn larger than 13 px on screen, read at the frame\'s own width', js: pageFramePlant('small') },
  { key: 'under13', fault: 'the same 12 px words in a page frame\'s stage, outside the frame', js: pageFramePlant('smallOutside') },
  { key: 'pageFrame', fault: 'a page frame whose page is hidden but not inert', js: pageFramePlant('notInert') },
  { key: 'pageFrame', fault: 'a page frame whose alt is empty', js: pageFramePlant('noAlt') },
  // PR-S6 (chat 12): (a) a word at low contrast inside a frame fails at the frame's own width; (b) a glyph-only control is
  // left alone inside a frame's inert page and caught beside the frame; (c) an atlas page's frame is read as a web page's
  // frame is; (d) a second page inside one frame is caught
  { key: 'contrast', fault: 'Stone-on-Newsprint words, 1.2 to 1, inside a page frame', js: pageFramePlant('lowContrast') },
  { key: 'controlNames', expect: false, fault: 'a glyph-only button named "Settings" inside a page frame\'s inert, hidden page (allowed: must not be flagged)', js: pageFramePlant('glyphInside') },
  { key: 'controlNames', fault: 'the same glyph-only button in the frame\'s stage, beside the frame', js: pageFramePlant('glyphBeside') },
  { key: 'specimenHeadings', expect: false, fault: 'an atlas page\'s h1 and h2 inside its page frame (data-oa-app-type="atlas-page"), inert and hidden (allowed: must not be flagged)', js: pageFramePlant('atlas') },
  { key: 'pageFrame', expect: false, fault: 'an atlas page\'s frame as the kit writes it (allowed: must not be flagged)', js: pageFramePlant('atlas') },
  { key: 'pageFrame', fault: 'a second page (.oa-app-art), hidden and not marked a picture, inside one frame', js: pageFramePlant('twoArts') },
  // PR-M1 (chat 12): a kit style in the head reaches only the frames' pages
  { key: 'kitReach', fault: 'a kit style in the head whose .sh rule is not held to the frames, beside a chapter 15 pill drawn as rect.pl.sh and a share card frame', js: kitReachPlant('open') },
  { key: 'kitReach', expect: false, fault: 'the same pill and share card frame beside the .sh rule held to the frames, as the build writes it (allowed: must not be flagged)', js: kitReachPlant('scoped') },
  { key: 'duplicateIds', fault: 'two elements with one id', js: () => { const p = document.createElement('p'); p.id = 'contents'; p.textContent = 'Duplicate'; document.querySelector('.chapter .ch-head').append(p); } },
  { key: 'brokenLinks', fault: 'a same-page link to no id', js: () => { const a = document.createElement('a'); a.href = '#nowhere'; a.textContent = 'Nowhere'; document.querySelector('.rule .why').append(a); } },
  { key: 'relatedLinks', fault: 'a Related chapters link that lands on the contents', js: () => { document.querySelector('.rel-inline a').setAttribute('href', '#contents'); } },
  // board 3, reply 22 (A15): a Related rules link lands on the rule it names, and a right one is left alone
  { key: 'relatedRules', fault: 'a Related rules link that lands on a chapter, not on a rule', js: () => { const w = document.querySelector('.rule .why'), r = w.closest('.rule'), m = r.id.match(/^rule-(\d+)-(\d+)$/); w.insertAdjacentHTML('beforeend', `<ul class="rel-rules"><li><a class="xref" href="#${r.closest('section.chapter').id}">Rule ${m[1]}.${m[2]}</a></li></ul>`); } },
  { key: 'relatedRules', expect: false, fault: 'a Related rules link that lands on the rule it names (allowed: must not be flagged)', js: () => { const w = document.querySelector('.rule .why'), r = w.closest('.rule'), m = r.id.match(/^rule-(\d+)-(\d+)$/); w.insertAdjacentHTML('beforeend', `<ul class="rel-rules"><li><a class="xref" href="#${r.id}">Rule ${m[1]}.${m[2]}</a></li></ul>`); } },
  { key: 'aliases', fault: 'the #grid alias removed from 08 The lockmark', js: () => { document.getElementById('grid').remove(); } },
  { key: 'specimenAlt', fault: 'a specimen stage with no alt', js: () => { document.querySelector('[data-specimen][role="img"]').removeAttribute('aria-label'); } },
  // call 11 (DR-278 (b), AX-S6, the fix pass after rounds 4 and 5, with the main session's 18:27 ruling): a stage is hidden
  // behind its alt only where the alt carries every word; the text check still reads a hidden picture. Each plant builds its
  // own stage, since which demo stages the build hides depends on their alts
  { key: 'specimenPicture', fault: 'an image stage with words beside its hidden picture, heard again after its alt', js: () => { document.querySelector('.rule .why').insertAdjacentHTML('beforeend', '<div class="plate-stage oa-surface-newsprint" data-specimen="s-demo-pic" role="img" aria-label="A notice for a hearing, a fixture."><div data-oa-picture aria-hidden="true"><p>A notice for a hearing.</p></div><p>Heard a second time.</p></div>'); } },
  { key: 'specimenPicture', fault: 'an image stage whose picture is not hidden from the accessibility tree', js: () => { document.querySelector('.rule .why').insertAdjacentHTML('beforeend', '<div class="plate-stage oa-surface-newsprint" data-specimen="s-demo-pic" role="img" aria-label="A notice for a hearing, a fixture."><div data-oa-picture><p>A notice for a hearing.</p></div></div>'); } },
  { key: 'specimenPicture', fault: 'an image stage whose hidden picture holds a link a keyboard still reaches', js: () => { document.querySelector('.rule .why').insertAdjacentHTML('beforeend', '<div class="plate-stage oa-surface-newsprint" data-specimen="s-demo-pic" role="img" aria-label="A notice for a hearing, a link, a fixture."><div data-oa-picture aria-hidden="true"><p>A notice for a hearing. <a href="#main">A link</a></p></div></div>'); } },
  { key: 'specimenPicture', fault: 'an image stage hidden behind an alt that lacks a word its picture holds, so a screen reader never hears it', js: () => { document.querySelector('.rule .why').insertAdjacentHTML('beforeend', '<div class="plate-stage oa-surface-newsprint" data-specimen="s-demo-pic" role="img" aria-label="A notice, a fixture."><div data-oa-picture aria-hidden="true"><p>A notice for a hearing on Tuesday.</p></div></div>'); } },
  { key: 'specimenPicture', expect: false, fault: 'an image stage whose alt lacks a word, left open so its words are heard twice and none is lost (allowed: must not be flagged)', js: () => { document.querySelector('.rule .why').insertAdjacentHTML('beforeend', '<div class="plate-stage oa-surface-newsprint" data-specimen="s-demo-pic" role="img" aria-label="A notice, a fixture."><p>A notice for a hearing on Tuesday.</p></div>'); } },
  { key: 'specimenPicture', expect: false, fault: 'an image stage hidden behind an alt that carries every word, an inner hidden word and an inner name among them (allowed: must not be flagged)', js: () => { document.querySelector('.rule .why').insertAdjacentHTML('beforeend', '<div class="plate-stage oa-surface-newsprint" data-specimen="s-demo-pic" role="img" aria-label="A notice for a hearing on Tuesday, with its seal, a fixture."><div data-oa-picture aria-hidden="true"><p>A notice for a hearing on <span aria-hidden="true">x</span>Tuesday.</p><svg role="img" aria-label="Its seal" width="10" height="10"><title>seal</title></svg></div></div>'); } },
  { key: 'specimenPicture', expect: false, fault: 'an image stage whose picture cuts two words with the span after r, the guide\'s and the kit\'s, and whose alt carries both words whole (Apply 3b, B26; allowed: must not be flagged)', js: () => { document.querySelector('.rule .why').insertAdjacentHTML('beforeend', '<div class="plate-stage oa-surface-newsprint" data-specimen="s-demo-pic" role="img" aria-label="A notice for a hearing on the survey, a fixture."><div data-oa-picture aria-hidden="true"><p>A notice for a hea<span class="kr0">r</span>ing on the su<span style="letter-spacing:0.0166em">r</span>vey.</p></div></div>'); } },
  { key: 'specimenPicture', fault: 'the same picture with a word cut by a span that is no kerning span (it carries a second attribute), which the alt then lacks (Apply 3b)', js: () => { document.querySelector('.rule .why').insertAdjacentHTML('beforeend', '<div class="plate-stage oa-surface-newsprint" data-specimen="s-demo-pic" role="img" aria-label="A notice for a hearing, a fixture."><div data-oa-picture aria-hidden="true"><p>A notice for a hea<span class="kr0" title="r">r</span>ing.</p></div></div>'); } },
  { key: 'under13', fault: 'a 12 px text inside an image stage\'s hidden picture (the text check reads the picture)', js: () => { document.querySelector('.rule .why').insertAdjacentHTML('beforeend', '<div class="plate-stage oa-surface-newsprint" data-specimen="s-demo-pic" role="img" aria-label="Small words in the picture, a fixture."><div data-oa-picture aria-hidden="true"><p style="font-size:12px;margin:0">Small words in the picture</p></div></div>'); } },
  { key: 'under13', expect: false, fault: 'a 12 px text under its own aria-hidden inside a hidden picture, skipped as any other hidden text (allowed: must not be flagged)', js: () => { document.querySelector('.rule .why').insertAdjacentHTML('beforeend', '<div class="plate-stage oa-surface-newsprint" data-specimen="s-demo-pic" role="img" aria-label="Words in the picture, a fixture."><div data-oa-picture aria-hidden="true"><p style="margin:0">Words in the picture</p><p aria-hidden="true" style="font-size:12px;margin:0">Small hidden words</p></div></div>'); } },
  { key: 'specimenAlt', fault: 'a card figure (R4-3) whose group label is too short to name it', js: () => { document.querySelector('.rule .why').insertAdjacentHTML('beforeend', '<div class="plate-stage" data-specimen="s-14-t-card" role="group" aria-label="Cards, specimen"><figure class="oac-fig" data-oa-html><div class="oac-art oac-html" role="group" aria-label="Six facts"><ul class="oac-h-facts" role="list"><li class="oac-h-item">A fact</li></ul></div></figure></div>'); } },
  { key: 'specimenAlt', expect: false, fault: 'a card figure (R4-3) named by its group label of 15 characters or more (allowed: must not be flagged)', js: () => { document.querySelector('.rule .why').insertAdjacentHTML('beforeend', '<div class="plate-stage" data-specimen="s-14-t-card" role="group" aria-label="Cards, specimen"><figure class="oac-fig" data-oa-html><div class="oac-art oac-html" role="group" aria-label="Six facts on what public school systems spend"><ul class="oac-h-facts" role="list"><li class="oac-h-item">A fact</li></ul></div></figure></div>'); } },
  { key: 'imgAlt', fault: 'an <img> with no alt', js: () => { const i = document.createElement('img'); i.src = 'data:image/gif;base64,R0lGODlhAQABAAAAACw='; i.width = 20; i.height = 20; document.querySelector('.rule .why').append(i); } },
  { key: 'photoDrawn', fault: 'a photograph request whose name the page carries no copy of (P4-5)', js: () => { const i = document.createElement('img'); i.setAttribute('data-oa-photo', 'nowhere'); i.alt = 'A photograph request, a fixture.'; i.width = 20; i.height = 20; document.querySelector('.rule .why').append(i); } },
  { key: 'svgNames', fault: 'an inline SVG neither named nor hidden', js: () => { document.querySelector('.rule .why').insertAdjacentHTML('beforeend', '<svg width="24" height="24" viewBox="0 0 24 24"><rect width="24" height="24" fill="currentColor"/></svg>'); } },
  { key: 'pendingSpecimens', fault: 'a specimen file missing', js: () => { document.querySelector('[data-specimen]').setAttribute('data-pending', 'true'); } },
  { key: 'under13', fault: '12 px text outside an exempt plate', js: () => { document.querySelector('.rule-text').style.fontSize = '12px'; } },
  { key: 'contrast', fault: 'Stone text tint on Newsprint', js: () => { document.querySelector('.rule-text').style.color = 'var(--oa-color-tint-stone-n55)'; } },
  { key: 'redUnmarked', fault: 'a Pillar Red rule with no data-red', js: () => { document.querySelector('.rule .why').insertAdjacentHTML('beforeend', '<p style="border-top:4px solid var(--oa-color-palette-pillar-red)">Red bar</p>'); } },
  { key: 'redJobs', fault: 'two working-red jobs in the page', js: () => { document.querySelector('.rule .why').insertAdjacentHTML('beforeend', '<p data-red="working" data-red-job="ask" style="color:var(--oa-color-palette-charcoal);border-left:4px solid var(--oa-color-palette-pillar-red)">A</p><p data-red="working" data-red-job="error" style="border-left:4px solid var(--oa-color-palette-pillar-red)">B</p>'); } },
  // chat 11c (round 3): the kit's second hidden sprite at the top of the body, the atlas pages' repeated drawings beside the
  // identity masters' sprite (<svg data-oa-app-kit="atlas">). Its symbols draw only where a frame's <use> places them, so
  // a red target, another red job, a mark without data-red or small words inside it are read as the identity sprite's are:
  // not at all (allowed: must not be flagged).
  { key: 'redJobs', expect: false, fault: 'the atlas sprite\'s red target with its own job beside one working-red job in the page (allowed: must not be flagged)', js: atlasSpritePlant('jobs') },
  { key: 'redUnmarked', expect: false, fault: 'a red mark with no data-red inside the atlas sprite\'s symbol (allowed: must not be flagged)', js: atlasSpritePlant('unmarked') },
  { key: 'under13', expect: false, fault: '12 px words inside the atlas sprite\'s symbol (allowed: must not be flagged)', js: atlasSpritePlant('small') },
  { key: 'svgNames', expect: false, fault: 'the atlas sprite itself, hidden and named by nothing, as the identity sprite is (allowed: must not be flagged)', js: atlasSpritePlant('plain') },
  { key: 'redJobsSpecimen', fault: 'two working-red jobs inside one specimen', js: () => { document.querySelector('[data-specimen]:not([data-pending])').insertAdjacentHTML('beforeend', '<p data-red="working" data-red-job="ask" style="border-left:4px solid var(--oa-color-palette-pillar-red)">A</p><p data-red="working" data-red-job="point" style="border-left:4px solid var(--oa-color-palette-pillar-red)">B</p>'); } },
  { key: 'redOnPrussian', fault: 'red on a Prussian ground', js: () => { document.querySelector('.rule .why').insertAdjacentHTML('beforeend', '<div style="background:var(--oa-color-palette-prussian);padding:16px"><span data-red="signature" style="display:inline-block;width:20px;height:20px;background:var(--oa-color-palette-pillar-red)"></span></div>'); } },
  // round 2 (call 6): the For builders block
  { key: 'builderBlock', fault: 'a For builders block that offers itself as a route that works on its own', js: () => { const c = document.querySelector('.closer[id$="-builders"]'); if (c) c.querySelector(':scope > p').insertAdjacentText('beforeend', ' Or copy this chapter’s block, which works on its own.'); } },
  { key: 'builderBlock', fault: 'a For builders block that carries a surface class', js: () => { const pre = document.querySelector('.closer[id$="-builders"] pre code'); if (pre) pre.textContent += '\n\n.oa-surface-newsprint {\n  background-color: var(--oa-color-surface-newsprint);\n}'; } },
  // round 2 (D2-1544): red touching Prussian, read from the pixels, as drawn and after Send
  { key: 'redTouchesPrussian', fault: 'a 4 px red bar on the edge of a field whose own ground is Prussian (the dark form before the release)', js: () => { document.querySelector('.plate-stage[data-specimen]:not([data-pending])').insertAdjacentHTML('beforeend', '<div data-red="working" data-red-job="error" style="box-sizing:border-box;width:200px;height:44px;margin:8px 0;background:var(--oa-color-palette-prussian);border-left:4px solid var(--oa-color-palette-pillar-red)"></div>'); } },
  { key: 'redTouchesPrussian', fault: 'a form whose Send puts a red bar on a Prussian field, red only after the press', js: () => { const st = document.querySelector('.plate-stage[data-specimen]:not([data-pending])'); st.insertAdjacentHTML('beforeend', '<form class="sb-rp" novalidate><div class="sb-rp-f" style="box-sizing:border-box;width:200px;height:44px;margin:8px 0;background:var(--oa-color-palette-prussian);border-left:4px solid transparent"></div><button type="submit">Send</button></form>'); const f = st.querySelector('.sb-rp'); f.addEventListener('submit', (ev) => { ev.preventDefault(); const b = f.querySelector('.sb-rp-f'); b.setAttribute('data-red', 'working'); b.setAttribute('data-red-job', 'error'); b.style.borderLeftColor = 'var(--oa-color-palette-pillar-red)'; }); } },
  { key: 'redTouchesPrussian', fault: 'a red mark and a Prussian band 8 px apart in one stage (allowed: must not be flagged)', expect: false, js: () => { document.querySelector('.plate-stage[data-specimen]:not([data-pending])').insertAdjacentHTML('beforeend', '<div style="display:flex;gap:8px;margin:8px 0"><span data-red="working" data-red-job="error" style="width:24px;height:24px;background:var(--oa-color-palette-pillar-red)"></span><span style="width:24px;height:24px;background:var(--oa-color-palette-prussian)"></span></div>'); } },
  { key: 'redTouchesPrussian', fault: 'red on Prussian in a plate whose data-check-exempt names red, a labeled failure (allowed: must not be flagged)', expect: false, js: () => { const st = document.querySelector('.plate-stage[data-specimen]:not([data-pending])'); st.setAttribute('data-check-exempt', ((st.getAttribute('data-check-exempt') || '') + ' red').trim()); st.insertAdjacentHTML('beforeend', '<div style="width:200px;height:44px;margin:8px 0;background:var(--oa-color-palette-prussian);border-left:4px solid var(--oa-color-palette-pillar-red)"></div>'); } },
  { key: 'emDash', fault: 'an em dash in prose', js: () => { document.querySelector('.rule-text').append(' One clause — then another.'); } },
  { key: 'lockedLines', fault: 'a near miss of the tagline', js: () => { document.querySelector('.rule-text').append(' A nation that answers to its people.'); } },
  { key: 'pillarOrder', fault: 'the pillars out of order', js: () => { document.querySelector('.rule-text').append(' Explain → Connect → Track → Act.'); } },
  { key: 'overflow', fault: 'a wide element outside a scrolling frame', js: () => { document.querySelector('.rule .why').insertAdjacentHTML('beforeend', '<div style="width:3000px;height:4px;background:var(--oa-color-palette-charcoal)"></div>'); } },
  { key: 'specimenLandmarks', fault: 'a <nav> inside a specimen', js: () => { document.querySelector('[data-specimen]:not([data-pending])').insertAdjacentHTML('beforeend', '<nav aria-label="Site"><span>Home</span></nav>'); } },
  { key: 'specimenLandmarks', fault: 'an <article> inside a specimen', js: () => { document.querySelector('[data-specimen]:not([data-pending])').insertAdjacentHTML('beforeend', '<article><span>A story</span></article>'); } },
  { key: 'nameEntities', fault: 'an alt that reads "Oath &amp; Action" (escaped twice)', js: () => { document.querySelector('[data-specimen][role="img"]').setAttribute('aria-label', 'Oath &amp; Action, the wordmark at 24 px on Newsprint'); } },
  { key: 'nameEntities', fault: 'visible text that shows "&amp;"', js: () => { document.querySelector('.rule-text').append(' Load Inter &amp;family=Lora.'); } },
  { key: 'typeScale', fault: '21 px text in a specimen, off the scale', js: () => { document.querySelector('[data-specimen]:not([data-pending]):not([data-check-exempt~="scale"])').insertAdjacentHTML('beforeend', '<p style="font:700 21px/1.2 Inter;margin:0">Off-scale deck</p>'); } },
  { key: 'codes', fault: 'a decision code and "Gate" in rule text', js: () => { document.querySelector('.rule-text').append(' Approved at Gate 1 (DR-55).'); } },
  { key: 'codes', fault: 'a decision code in an alt text', js: () => { document.querySelector('[data-specimen][role="img"]').setAttribute('aria-label', 'A notice card at true size, as decided in D2-30.'); } },
  { key: 'codes', fault: 'a typed chip whose ID sits in its own span, "Loop R13" (allowed: must not be flagged)', expect: false, js: () => { document.querySelector('.rule-text').insertAdjacentHTML('beforeend', ' <span class="chip">Loop <span class="id">R13</span></span>'); } },
  { key: 'codes', fault: 'a bare R13 in rule text', js: () => { document.querySelector('.rule-text').append(' As R13 shows.'); } },
  { key: 'codes', fault: '"the studio" in a caption', js: () => { document.querySelector('.plate-cap').append(' The studio drew it.'); } },
  // apply pass, November 7, 2026
  { key: 'codes', fault: 'a lowercase "gate" in rule text', js: () => { document.querySelector('.rule-text').append(' Shown to the editor at the next gate.'); } },
  { key: 'codes', fault: 'a gate drawn in a symbol, in its meaning sentence (allowed: must not be flagged)', expect: false, js: () => { document.querySelector('.rule-text').append(' A parcel meets a gate with two bars across it.'); } },
  { key: 'codes', fault: '"Board 6" in a caption', js: () => { document.querySelector('.plate-cap').append(' As drawn on Board 6.'); } },
  { key: 'codes', fault: '"stage B" in a chapter intro', js: () => { document.querySelector('.chapter .ch-head .instr').append(' Status marks arrive in stage B.'); } },
  { key: 'retiredWords', fault: '"Signal Grid" in rule text', js: () => { document.querySelector('.rule-text').append(' The Signal Grid codes the tracker.'); } },
  { key: 'retiredWords', fault: '"Signal Grid" in a specimen alt', js: () => { document.querySelector('[data-specimen][role="img"]').setAttribute('aria-label', 'A notice card with a 24 px Signal Grid in its kicker, at true size.'); } },
  { key: 'retiredWords', fault: '"Stage 4 of 9" in a caption', js: () => { document.querySelector('.plate-cap').append(' Stage 4 of 9: Out of committee.'); } },
  { key: 'retiredWords', fault: '"nine stages" in a failure plate', js: () => { document.querySelector('.plate--failure .plate-cap').append(' A tracker reads its nine stages left to right.'); } },
  { key: 'retiredWords', fault: '"Condensed width, proposed" as a proof label', js: () => { document.querySelector('.plate-label').append(' Condensed width, proposed'); } },
  { key: 'retiredClasses', fault: 'a coded grid (class oai-grid) in a correct plate', js: () => { document.querySelector('.plate--correct [data-specimen]').insertAdjacentHTML('beforeend', '<svg class="oai-svg oai-grid" width="24" height="24" viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="3" fill="currentColor"/></svg>'); } },
  { key: 'retiredClasses', fault: 'the composer (class oai-comp) after a rule', js: () => { document.querySelector('.rule .why').insertAdjacentHTML('beforeend', '<div class="oai-comp"><span>Composer</span></div>'); } },
  { key: 'retiredClasses', fault: 'a coded grid inside a labeled failure plate (allowed: must not be flagged)', expect: false, js: () => { document.querySelector('.plate--failure [data-specimen]').insertAdjacentHTML('beforeend', '<svg class="oai-svg oai-grid" width="24" height="24" viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="3" fill="currentColor"/></svg>'); } },
  { key: 'partOrder', fault: 'a chapter that names another part than its opener', js: () => { document.querySelector('section.chapter').setAttribute('data-part', 'symbols'); } },
  { key: 'partOrder', fault: 'a part opener that does not link to its chapter', js: () => { document.querySelector('section.part .part-list a').remove(); } },
  { key: 'ruleRefs', fault: 'a citation of Rule 01.9, which chapter 01 does not hold', js: () => { document.querySelector('.rule .why').insertAdjacentHTML('beforeend', '<p>See Rule 01.9 for the sizes.</p>'); } },
  { key: 'ruleRefs', fault: 'a range, "Rules 01.1 to 01.4", past chapter 01\'s last rule', js: () => { document.querySelector('.plate-cap').append(' Rules 01.1 to 01.4 set the frame.'); } },
  { key: 'ruleRefs', fault: 'a citation of Rule 01.9 where chapter 01 lists 01.9 as planned for a later round (allowed: must not be flagged)', expect: false, js: () => { const sec = document.querySelector('.rule .why').closest('section.chapter'); sec.setAttribute('data-oa-planned', '01.9'); document.querySelector('.rule .why').insertAdjacentHTML('beforeend', '<p>See Rule 01.9 for the sizes.</p>'); } },
  { key: 'ruleRefs', fault: 'a citation of Rule 01.8 where chapter 01 lists only 01.9 as planned', js: () => { const sec = document.querySelector('.rule .why').closest('section.chapter'); sec.setAttribute('data-oa-planned', '01.9'); document.querySelector('.rule .why').insertAdjacentHTML('beforeend', '<p>See Rule 01.8 for the sizes.</p>'); } },
  { key: 'ruleRefs', fault: 'a citation in an alt text', js: () => { document.querySelector('[data-specimen][role="img"]').setAttribute('aria-label', 'A notice card drawn as Rule 01.7 sets it, at true size.'); } },
  // apply fix pass, November 7, 2026. The demo's 640 px sheet holds 13 to 17 px text.
  { key: 'fitFloor', fault: 'a 2,000 px plate whose switch is forced to show, so Fit to window sets its text near 6 px', js: () => {
    const st = document.querySelector('[data-specimen="s-demo-sheet"]'); const fig = st.closest('figure');
    st.style.setProperty('--w', '2000px'); fig.querySelector('.plate-scroll').style.setProperty('--w', '2000px');
    fig.querySelector('.fit-switch').hidden = false; } },
  { key: 'fitFloor', fault: 'the same 2,000 px plate after a resize: the shell hides the switch, since fitting would break the floor (allowed: must not be flagged)', expect: false, js: async () => {
    const st = document.querySelector('[data-specimen="s-demo-sheet"]'); const fig = st.closest('figure');
    st.style.setProperty('--w', '2000px'); fig.querySelector('.plate-scroll').style.setProperty('--w', '2000px');
    window.dispatchEvent(new Event('resize')); await new Promise((r) => setTimeout(r, 400)); },
    verify: (r) => r.runs[0].fit.offered.every((x) => x.specimen !== 's-demo-sheet') },
  { key: 'fitFloor', fault: 'a 1,200 px plate set only in 48 px type: the shell offers the switch, and fitting keeps it over 13 px (allowed: must not be flagged)', expect: false, js: async () => {
    const st = document.querySelector('[data-specimen="s-demo-sheet"]'); const fig = st.closest('figure');
    st.innerHTML = '<p style="font:700 48px/1.1 Inter;margin:0;padding:24px">Forty-eight pixel type only</p>';
    st.style.setProperty('--w', '1200px'); fig.querySelector('.plate-scroll').style.setProperty('--w', '1200px');
    window.dispatchEvent(new Event('resize')); await new Promise((r) => setTimeout(r, 400)); },
    verify: (r) => r.runs[0].fit.offered.some((x) => x.specimen === 's-demo-sheet' && x.smallest >= 13) },
  { key: 'illusOnce', fault: 'an Illustrative label in a piece whose caption carries one too', js: () => {
    const fig = document.querySelector('.plate-cap .illus').closest('figure');
    fig.querySelector('.plate-stage').insertAdjacentHTML('afterbegin', '<span class="illus">Illustrative</span>'); } },
  // Q1 to Q4 pass, November 8, 2026 (CD-S9). The demo's 640 px sheet fits its frame at 1440 px.
  { key: 'scrollHint', fault: 'a 640 px plate that fits its frame, with its "Wider than this column" hint shown', js: () => {
    document.querySelector('[data-specimen="s-demo-sheet"]').closest('figure').querySelector('.plate-hint').hidden = false; } },
  { key: 'scrollHint', fault: 'the same fitting plate with a tab stop and a "Scroll sideways" name on its frame', js: () => {
    const box = document.querySelector('[data-specimen="s-demo-sheet"]').closest('.plate-scroll');
    box.setAttribute('tabindex', '0'); box.setAttribute('role', 'group'); box.setAttribute('aria-label', 'Sheet, at true size. Scroll sideways to see all of it.'); } },
  { key: 'scrollHint', fault: 'a 2,000 px plate that scrolls with its hint, tab stop and name left off (no resize)', js: () => {
    const st = document.querySelector('[data-specimen="s-demo-sheet"]'); const box = st.closest('.plate-scroll');
    st.style.setProperty('--w', '2000px'); box.style.setProperty('--w', '2000px'); } },
  { key: 'frameFit', fault: 'a plate 16 px too wide for 48 px sides, held at 48 px sides, so it scrolls though 32 px sides would hold it (the CD-S9 fault)', js: async () => {
    const st = document.querySelector('[data-specimen="s-demo-sheet"]'); const box = st.closest('.plate-scroll');
    const w = (box.clientWidth - 96 + 16) + 'px';
    st.style.setProperty('--w', w); box.style.setProperty('--w', w); box.style.paddingInline = '48px';
    window.dispatchEvent(new Event('resize')); await new Promise((r) => setTimeout(r, 400)); } },
  { key: 'frameFit', fault: 'the same plate with the shell\'s own sides after a resize: it takes 32 px sides and sits whole and centered with no hint (allowed: must not be flagged)', expect: false, js: async () => {
    const st = document.querySelector('[data-specimen="s-demo-sheet"]'); const box = st.closest('.plate-scroll');
    const w = (box.clientWidth - 96 + 16) + 'px';
    st.style.setProperty('--w', w); box.style.setProperty('--w', w);
    window.dispatchEvent(new Event('resize')); await new Promise((r) => setTimeout(r, 400)); },
    verify: (r) => r.runs[0].frames.snug.some((x) => x.specimen === 's-demo-sheet' && x.sides === 32 && !x.hint && !x.scrolls)
      && !r.failures.some((f) => f.key === 'scrollHint') },
  { key: 'frameFit', fault: 'a fitting 640 px plate pushed off center by a 120 px left side', js: () => {
    document.querySelector('[data-specimen="s-demo-sheet"]').closest('.plate-scroll').style.paddingLeft = '120px'; } },
  // Stage B, November 9, 2026: the accessibility audit's checks that run today (section 2), DR-153 and the mark tokens (D2-402)
  { key: 'forcedGlyphs', fault: 'a menu glyph drawn as three CSS-background bars in a button, which forced colors erases (UX-1, D-1)', js: () => {
    const bar = '<i style="display:block;height:2px;background:currentColor"></i>';
    document.querySelector('.rule .why').insertAdjacentHTML('beforeend', `<button type="button" style="min-height:44px;display:inline-flex;align-items:center;gap:8px"><span aria-hidden="true" style="display:inline-grid;width:18px;height:12px;align-content:space-between">${bar}${bar}${bar}</span>Menu</button>`); } },
  { key: 'forcedGlyphs', fault: 'the same glyph drawn as an SVG stroke in currentColor (allowed: must not be flagged)', expect: false, js: () => {
    document.querySelector('.rule .why').insertAdjacentHTML('beforeend', '<button type="button" style="min-height:44px;display:inline-flex;align-items:center;gap:8px"><svg viewBox="0 0 24 24" width="24" height="24" aria-hidden="true" focusable="false" data-icon="U-menu" data-icon-family="utility" style="fill:none;stroke:currentColor;stroke-width:2"><path d="M3 7h18M3 12h18M3 17h18"/></svg>Menu</button>'); } },
  // promotion, November 10, 2026: a glyph drawn from a sprite symbol through <use>, as the masthead's menu glyph is now
  { key: 'forcedGlyphs', fault: 'a menu glyph drawn through <use> from a symbol that keeps the file\'s literal ink, which forced colors on a dark ground erases (UX-1, D-1)', js: () => {
    document.body.insertAdjacentHTML('afterbegin', '<svg class="oa-sprite" aria-hidden="true" focusable="false" width="0" height="0" style="position:absolute;width:0;height:0;overflow:hidden"><symbol id="sb-sym-ink" viewBox="0 0 24 24"><g fill="none" stroke="#121212" stroke-width="2" stroke-linecap="round"><path d="M4 6H20 M4 12H20 M4 18H20"/></g></symbol></svg>');
    document.querySelector('.rule .why').insertAdjacentHTML('beforeend', '<button type="button" style="min-height:44px;display:inline-flex;align-items:center;gap:8px"><svg viewBox="0 0 24 24" width="24" height="24" aria-hidden="true" focusable="false" data-icon="U-menu" data-icon-family="utility"><use href="#sb-sym-ink"/></svg>Menu</button>'); } },
  { key: 'forcedGlyphs', fault: 'the same glyph through <use> from a symbol in currentColor, as the sprite writes it (allowed: must not be flagged)', expect: false, js: () => {
    document.body.insertAdjacentHTML('afterbegin', '<svg class="oa-sprite" aria-hidden="true" focusable="false" width="0" height="0" style="position:absolute;width:0;height:0;overflow:hidden"><symbol id="sb-sym-cur" viewBox="0 0 24 24"><g fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><path d="M4 6H20 M4 12H20 M4 18H20"/></g></symbol></svg>');
    document.querySelector('.rule .why').insertAdjacentHTML('beforeend', '<button type="button" style="min-height:44px;display:inline-flex;align-items:center;gap:8px"><svg viewBox="0 0 24 24" width="24" height="24" aria-hidden="true" focusable="false" data-icon="U-menu" data-icon-family="utility"><use href="#sb-sym-cur"/></svg>Menu</button>'); },
    verify: (r) => r.runs[0].stageB.useParts >= 1 },
  { key: 'focus', fault: 'a button whose focus ring is a box-shadow, which forced colors removes (UX-5, G-1)', focus: true, js: () => {
    const st = document.createElement('style'); st.textContent = '.sb-ring:focus-visible{outline:none;box-shadow:0 0 0 2px #2E7D6B}'; document.head.append(st);
    document.querySelector('.mh-bar .home').insertAdjacentHTML('afterend', '<button type="button" class="sb-ring">Shadow ring</button>'); } },
  { key: 'focus', fault: 'the same button with the shell\'s 2 px outline (allowed: must not be flagged)', expect: false, focus: true, js: () => {
    document.querySelector('.mh-bar .home').insertAdjacentHTML('afterend', '<button type="button">Outline ring</button>'); } },
  { key: 'menuDialog', fault: 'the phone menu closes by Escape but sends focus to the home link, not back to Menu (G-3)', widths: [390], js: () => {
    document.getElementById('menu').addEventListener('close', () => setTimeout(() => document.querySelector('.mh-bar .home').focus(), 0)); } },
  { key: 'motion', fault: 'a glyph that spins forever (E-1)', js: () => {
    const st = document.createElement('style'); st.textContent = '@keyframes sb-spin{to{transform:rotate(360deg)}}'; document.head.append(st);
    document.querySelector('.rule .why').insertAdjacentHTML('beforeend', '<p>Loading <span data-icon="U-loading" data-icon-family="utility" aria-hidden="true" style="display:inline-block;width:24px;height:24px;border-top:2px solid;animation:sb-spin 1s linear infinite"></span></p>'); } },
  { key: 'motion', fault: 'an SMIL animation in an SVG (E-1)', js: () => {
    document.querySelector('.rule .why').insertAdjacentHTML('beforeend', '<svg width="24" height="24" viewBox="0 0 24 24" aria-hidden="true" focusable="false"><circle cx="12" cy="12" r="5" fill="currentColor"><animate attributeName="r" values="5;8;5" dur="1s" repeatCount="indefinite"/></circle></svg>'); } },
  { key: 'reducedMotion', fault: 'a 300 ms transition that stays on under reduced motion (E-2)', js: () => {
    document.querySelector('.rule .why').insertAdjacentHTML('beforeend', '<p style="transition:opacity 300ms !important">Fades in</p>'); } },
  { key: 'labelInName', fault: 'a button that shows "Done" and is named "Close the dialog" (A-3)', js: () => {
    document.querySelector('.rule .why').insertAdjacentHTML('beforeend', '<button type="button" aria-label="Close the dialog">Done</button>'); } },
  { key: 'controlNames', fault: 'a glyph-only button named "Settings" (A-4)', js: () => {
    document.querySelector('.rule .why').insertAdjacentHTML('beforeend', '<button type="button" aria-label="Settings" style="min-width:44px;min-height:44px"><svg aria-hidden="true" focusable="false" viewBox="0 0 24 24" width="24" height="24"><circle cx="12" cy="12" r="6" fill="currentColor"/></svg></button>'); } },
  { key: 'controlNames', fault: 'the glyph-only clear control in a search field, named "Clear the search" (allowed: must not be flagged)', expect: false, js: () => {
    document.querySelector('.rule .why').insertAdjacentHTML('beforeend', '<button type="button" aria-label="Clear the search" style="min-width:44px;min-height:44px"><svg aria-hidden="true" focusable="false" viewBox="0 0 24 24" width="24" height="24"><path d="M6 6l12 12M18 6L6 18" stroke="currentColor" stroke-width="2"/></svg></button>'); } },
  { key: 'titleOnly', fault: 'a button named only by its title, "Download" (A-8)', js: () => {
    document.querySelector('.rule .why').insertAdjacentHTML('beforeend', '<button type="button" title="Download" style="min-width:44px;min-height:44px"><svg aria-hidden="true" focusable="false" viewBox="0 0 24 24" width="24" height="24"><path d="M12 4v12" stroke="currentColor" stroke-width="2"/></svg></button>'); } },
  { key: 'iconNames', fault: 'a named glyph beside its own word, read twice (A-1, A-2)', js: () => {
    document.querySelector('.rule .why').insertAdjacentHTML('beforeend', '<ul><li>Download <svg data-icon="U-download" data-icon-family="utility" role="img" aria-label="Download" viewBox="0 0 24 24" width="24" height="24"><path d="M12 4v12" stroke="currentColor" stroke-width="2"/></svg></li></ul>'); } },
  { key: 'iconTargets', fault: 'a link with a utility glyph standing 30 px tall (B-1)', js: () => {
    document.querySelector('.rule .why').insertAdjacentHTML('beforeend', '<p><a href="#top" style="display:inline-flex;align-items:center;height:30px;gap:8px"><svg data-icon="U-arrow-up" data-icon-family="utility" aria-hidden="true" focusable="false" viewBox="0 0 24 24" width="24" height="24"><path d="M12 19V5" stroke="currentColor" stroke-width="2"/></svg>Top</a></p>'); } },
  { key: 'iconTargets', fault: 'a link with its 16 px mark inline in a paragraph\'s running text, WCAG 2.5.8\'s inline exception (allowed: must not be flagged)', expect: false, js: () => {
    document.querySelector('.rule .why').insertAdjacentHTML('beforeend', '<p>Read the <a href="#top">full record <svg data-icon="U-another-site" data-icon-family="utility" aria-hidden="true" focusable="false" viewBox="0 0 16 16" width="16" height="16"><path d="M4 12 12 4" stroke="currentColor" stroke-width="1.5"/></svg></a> before you write to the office.</p>'); },
    verify: (r) => r.runs[0].stageB.inlineTargets >= 1 },
  { key: 'iconTargets', fault: 'the Fit to window switch back at 36 px (DR-153)', js: () => {
    const st = document.createElement('style'); st.textContent = '.fit-switch span{min-height:36px !important}'; document.head.append(st); } },
  { key: 'iconSizes', fault: 'a topic symbol at 16 px (DR-136, B-3)', js: () => {
    document.querySelector('.rule .why').insertAdjacentHTML('beforeend', '<p><svg data-icon="CL-001" data-icon-family="topic" aria-hidden="true" focusable="false" viewBox="0 0 24 24" width="16" height="16"><circle cx="12" cy="12" r="8" fill="currentColor"/></svg> Voting</p>'); } },
  // round 2, November 10, 2026: the list of 41 and the family required in chapter 10
  { key: 'iconSizes', fault: 'a topic symbol on the list of 41 at 24 px (allowed: must not be flagged)', expect: false, js: () => {
    document.querySelector('.rule .why').insertAdjacentHTML('beforeend', '<p><svg data-icon="CL-032" data-icon-family="atlas" aria-hidden="true" focusable="false" viewBox="0 0 24 24" width="24" height="24"><circle cx="12" cy="12" r="8" fill="currentColor"/></svg> Local news supply</p>'); } },
  { key: 'iconSizes', fault: 'a topic symbol not on the list of 41 at 24 px (DR-136, B-3)', js: () => {
    document.querySelector('.rule .why').insertAdjacentHTML('beforeend', '<p><svg data-icon="CL-055" data-icon-family="topic" aria-hidden="true" focusable="false" viewBox="0 0 24 24" width="24" height="24"><circle cx="12" cy="12" r="8" fill="currentColor"/></svg> Productivity</p>'); } },
  { key: 'iconSizes', fault: 'a glyph without data-icon-family in chapter 10, where the family is required (D2-517)', js: () => {
    document.querySelector('main').insertAdjacentHTML('beforeend', '<section class="chapter" id="symbols"><p><svg data-icon="CL-001" aria-hidden="true" focusable="false" viewBox="0 0 48 48" width="48" height="48"><circle cx="24" cy="24" r="16" fill="currentColor"/></svg> Voting</p></section>'); } },
  { key: 'iconSizes', fault: 'a glyph without data-icon-family in any other chapter, now that the family is required everywhere (D2-517)', js: () => {
    document.querySelector('.rule .why').insertAdjacentHTML('beforeend', '<p><svg data-icon="CL-001" aria-hidden="true" focusable="false" viewBox="0 0 48 48" width="48" height="48"><circle cx="24" cy="24" r="16" fill="currentColor"/></svg> Voting</p>'); } },
  { key: 'stateWords', fault: 'a live tracker of three steps whose words name no state (A-5)', js: () => {
    document.querySelector('.rule .why').insertAdjacentHTML('beforeend', '<div data-specimen="s-demo-live" role="group" aria-label="A bill"><p>A bill at step 2.</p><svg class="sx-mk" width="96" height="30" viewBox="0 0 96 30" aria-hidden="true" focusable="false"><g data-icon="S-done" data-icon-family="status"><circle cx="13" cy="15" r="13" fill="currentColor"/></g><g data-icon="S-now" data-icon-family="status"><circle cx="48" cy="15" r="11.5" fill="none" stroke="currentColor" stroke-width="3"/></g><g data-icon="S-not-yet" data-icon-family="status"><circle cx="83" cy="15" r="12" fill="none" stroke="currentColor" stroke-width="1.5"/></g></svg></div>'); } },
  { key: 'stateWords', fault: 'a live tracker whose words give each step its state, two of them as a range (allowed: must not be flagged)', expect: false, js: () => {
    document.querySelector('.rule .why').insertAdjacentHTML('beforeend', '<div data-specimen="s-demo-live" role="group" aria-label="A bill"><p>Step 3 of 3: Committee vote. <span class="vh">Steps 1 to 2, Filed and Hearing, done. Step 3 Committee vote now.</span></p><svg class="sx-mk" width="96" height="30" viewBox="0 0 96 30" aria-hidden="true" focusable="false"><g data-icon="S-done" data-icon-family="status"><circle cx="13" cy="15" r="13" fill="currentColor"/></g><g data-icon="S-done" data-icon-family="status"><circle cx="48" cy="15" r="13" fill="currentColor"/></g><g data-icon="S-now" data-icon-family="status"><circle cx="83" cy="15" r="11.5" fill="none" stroke="currentColor" stroke-width="3"/></g></svg></div>'); },
    verify: (r) => r.runs[0].stageB.stateStages >= 1 },
  { key: 'stateWords', fault: 'a live tracker whose words give each step its state, two of them as "steps 1 and 2" (round 1; allowed: must not be flagged)', expect: false, js: () => {
    document.querySelector('.rule .why').insertAdjacentHTML('beforeend', '<div data-specimen="s-demo-live" role="group" aria-label="A bill"><p>Step 3 of 3: Committee vote. <span class="vh">Steps 1 and 2, Filed and Hearing, done. Step 3 Committee vote now.</span></p><svg class="sx-mk" width="96" height="30" viewBox="0 0 96 30" aria-hidden="true" focusable="false"><g data-icon="S-done" data-icon-family="status"><circle cx="13" cy="15" r="13" fill="currentColor"/></g><g data-icon="S-done" data-icon-family="status"><circle cx="48" cy="15" r="13" fill="currentColor"/></g><g data-icon="S-now" data-icon-family="status"><circle cx="83" cy="15" r="11.5" fill="none" stroke="currentColor" stroke-width="3"/></g></svg></div>'); },
    verify: (r) => r.runs[0].stageB.stateStages >= 1 },
  { key: 'stateWords', fault: 'a live tracker whose words give each step its state, three done marks said as "steps 1 and 2 done", one short (A-5)', js: () => {
    document.querySelector('.rule .why').insertAdjacentHTML('beforeend', '<div data-specimen="s-demo-live" role="group" aria-label="A bill"><p>Step 4 of 4: Floor vote. <span class="vh">Steps 1 and 2, Filed and Hearing, done. Step 4 Floor vote now.</span></p><svg class="sx-mk" width="96" height="30" viewBox="0 0 96 30" aria-hidden="true" focusable="false"><g data-icon="S-done" data-icon-family="status"><circle cx="13" cy="15" r="13" fill="currentColor"/></g><g data-icon="S-done" data-icon-family="status"><circle cx="48" cy="15" r="13" fill="currentColor"/></g><g data-icon="S-done" data-icon-family="status"><circle cx="70" cy="15" r="13" fill="currentColor"/></g><g data-icon="S-now" data-icon-family="status"><circle cx="83" cy="15" r="11.5" fill="none" stroke="currentColor" stroke-width="3"/></g></svg></div>'); }, },
  { key: 'stateWords', fault: 'a live tracker drawn twice, one copy for each screen width with the other hidden, its words giving each state once (allowed: must not be flagged)', expect: false, js: () => {
    document.querySelector('.rule .why').insertAdjacentHTML('beforeend', '<div data-specimen="s-demo-live" role="group" aria-label="A bill"><p>Step 3 of 3: Committee vote. <span class="vh">Steps 1 to 2, Filed and Hearing, done. Step 3 Committee vote now.</span></p><svg class="sx-mk" width="96" height="30" viewBox="0 0 96 30" aria-hidden="true" focusable="false"><g data-icon="S-done" data-icon-family="status"><circle cx="13" cy="15" r="13" fill="currentColor"/></g><g data-icon="S-done" data-icon-family="status"><circle cx="48" cy="15" r="13" fill="currentColor"/></g><g data-icon="S-now" data-icon-family="status"><circle cx="83" cy="15" r="11.5" fill="none" stroke="currentColor" stroke-width="3"/></g></svg><svg class="sx-mk" width="96" height="30" viewBox="0 0 96 30" aria-hidden="true" focusable="false" style="display:none"><g data-icon="S-done" data-icon-family="status"><circle cx="13" cy="15" r="13" fill="currentColor"/></g><g data-icon="S-done" data-icon-family="status"><circle cx="48" cy="15" r="13" fill="currentColor"/></g><g data-icon="S-now" data-icon-family="status"><circle cx="83" cy="15" r="11.5" fill="none" stroke="currentColor" stroke-width="3"/></g></svg></div>'); },
    verify: (r) => r.runs[0].stageB.stateStages >= 1 },
  { key: 'stateWords', expect: false, fault: 'a page frame whose page draws a three-step tracker with no state in words: the frame is a picture its alt describes (chat 14, QC13b-6; allowed: must not be flagged)', js: pageFramePlant('tracker') },
  { key: 'stateWords', fault: 'the same three-step tracker with no state in words, live in the stage beside a page frame (chat 14, QC13b-6)', js: pageFramePlant('trackerBeside') },
  { key: 'typeScale', expect: false, fault: 'a page frame whose page sets the platform\'s own words at 18 px under data-oa-type="platform" (chat 14, DQ-1; allowed: must not be flagged)', js: pageFramePlant('platform') },
  { key: 'typeScale', fault: 'our own 18 px label (data-kit-label) inside the platform\'s marked box in a page frame (chat 14, DQ-1)', js: pageFramePlant('platformOurs') },
  { key: 'typeScale', fault: 'the platform mark on 18 px words live in the stage, outside any page frame (chat 14, DQ-1)', js: pageFramePlant('platformLive') },
  { key: 'under13', expect: false, fault: 'a box marked data-oa-image in a page frame drawing a file at a quarter of its size, its words about 9 px (chat 14, DQ-3; allowed: must not be flagged)', js: pageFramePlant('image') },
  { key: 'typeScale', expect: false, fault: 'the same marked image box: its 36 px words are the file\'s, not the page\'s (chat 14, DQ-3; allowed: must not be flagged)', js: pageFramePlant('image') },
  { key: 'under13', fault: 'the same box drawing a file at a quarter, unmarked, in a page frame (chat 14, DQ-3)', js: pageFramePlant('imageUnmarked') },
  { key: 'under13', fault: 'the image mark on a box live in the stage, outside any page frame (chat 14, DQ-3)', js: pageFramePlant('imageLive') },
  { key: 'typeScale', expect: false, fault: 'a 1,080 px card frame with data-feed-w="390" and 36 px words, 13 px at the feed\'s width (chat 14, DQ-2; allowed: must not be flagged)', js: pageFramePlant('feed') },
  { key: 'typeScale', fault: 'the same 1,080 px card frame with 36 px words and no feed width (chat 14, DQ-2)', js: pageFramePlant('feedNone') },
  // Apply 2 (B23, Rule 23.2's Figure row): a card's fitted figure inside 106 to 240 px is allowed, and nothing wider
  { key: 'typeScale', expect: false, fault: 'a 1,080 px card frame whose figure, the kit\'s fitted paragraph, sets at 172 px on one line, with its 1 before the point in its own span (Apply 2, Rule 23.2; allowed: must not be flagged)', js: pageFramePlant('feedFig') },
  { key: 'typeScale', fault: 'the same card figure at 250 px, over Rule 23.2\'s 240 (Apply 2)', js: pageFramePlant('feedFigBig') },
  { key: 'typeScale', fault: 'the same card figure at 172 px on two lines (Apply 2)', js: pageFramePlant('feedFigTwo') },
  { key: 'typeScale', fault: 'another word of the same card, its counts line, at 172 px (Apply 2)', js: pageFramePlant('feedFigOther') },
  { key: 'typeScale', fault: 'the fitted figure paragraph at 172 px in a 1,024 px web page frame, which is no card (Apply 2)', js: pageFramePlant('figNoCard') },
  // Apply 2 (B07, DR-466): the upright end frame's step at 38.4 px of its 576 px layout is allowed, and nothing wider
  { key: 'typeScale', expect: false, fault: 'a 576 by 1,024 px video frame whose end step sets at 38.4 px on three lines, 72 px exported (Apply 2, DR-466; allowed: must not be flagged)', js: pageFramePlant('vstep') },
  { key: 'typeScale', expect: false, fault: 'the same end step with the kit\'s span after r in two of its words (Apply 3b, B26; allowed: must not be flagged)', js: pageFramePlant('vstepKern') },
  { key: 'typeScale', fault: 'the kit\'s span after r at 38.4 px in another part of the frame, its question (Apply 3b)', js: pageFramePlant('vstepKernOther') },
  { key: 'typeScale', fault: 'the same end step at 40 px (Apply 2)', js: pageFramePlant('vstepSize') },
  { key: 'typeScale', fault: 'the same end step at 38.4 px on six lines, past Spec 7.1\'s four (Apply 2)', js: pageFramePlant('vstepLines') },
  { key: 'typeScale', fault: 'another part of the same frame, its question, at 38.4 px (Apply 2)', js: pageFramePlant('vstepOther') },
  { key: 'typeScale', fault: 'the end step at 38.4 px in a 960 by 540 px video frame, the wide shape (Apply 2)', js: pageFramePlant('vstepWide') },
  { key: 'typeScale', fault: 'a 390 px page frame whose word takes the title token as the guide\'s window computes it, 110 px at 1440, off the phone floor (chat 14)', js: tokenPlant('noCqi') },
  { key: 'typeScale', expect: false, fault: 'the same word where the page restates the title token in cqi, 56 px at the frame\'s width (chat 14; allowed: must not be flagged)', js: tokenPlant('cqi') },
  { key: 'overlayKeys', fault: 'a keyed overlay numeral at 13 px of a 1,080 px frame drawn at the column\'s width, about 8 px, its switch off at load (chat 14, DQ-4)', js: overlayPlant('keyed') },
  { key: 'overlayKeys', expect: false, fault: 'the same small word in an overlay drawn before the keys, in a chapter 16 plate: listed, not failed (chat 14, DQ-4; EQ14-2; allowed: must not be flagged)', js: overlayPlant('unkeyed'),
    verify: (r) => r.runs[0].overlayKeys && r.runs[0].overlayKeys.unkeyedUnder13 >= 1 },
  { key: 'overlayKeys', expect: false, fault: 'a keyed numeral at 26 px of a 300 px frame drawn at the column\'s width, about 17 px (chat 14, DQ-4; allowed: must not be flagged)', js: overlayPlant('keyedBig'),
    verify: (r) => r.runs[0].overlayKeys && r.runs[0].overlayKeys.labels >= 1 },
  { key: 'typeScale', expect: false, fault: 'a keyed overlay numeral shown at load, 52 px on screen, off D2-254: left to the overlay keys test (chat 14, DQ-4; allowed: must not be flagged)', js: overlayPlant('keyedOn') },
  { key: 'typeScale', fault: 'an older overlay\'s word shown at load, 52 px on screen, off D2-254 (chat 14: unkeyed overlays still read)', js: overlayPlant('unkeyedOn') },
  // chat 14b (PR-S2, the production review's reach plants PR-1 to PR-7, and one for each new reading)
  { key: 'under13', fault: 'PR-1: words at 12 px under data-oa-type="platform" in a page frame (DQ-1 keeps the floor) (chat 14b)', js: prPlant('platSmall') },
  { key: 'contrast', fault: 'PR-2: faint words under data-oa-type="platform" in a page frame (DQ-1 keeps contrast) (chat 14b)', js: prPlant('platFaint') },
  { key: 'typeScale', fault: 'PR-3: our Illustrative label at 18 px inside a platform box, unmarked (span.so-illus): ours, so it keeps D2-254 (chat 14b, DQ-1)', js: prPlant('platIllus') },
  { key: 'under13', fault: 'PR-4: a bare data-oa-image box holding 9 px words that no file draws at a scale: they keep the floor at their own size (chat 14b, DQ-3)', js: prPlant('imageAny') },
  { key: 'contrast', fault: 'PR-5: a bare data-oa-image box holding faint words: they keep the contrast test (chat 14b, DQ-3)', js: prPlant('imageFaint') },
  { key: 'imageMarks', fault: 'a data-oa-image mark naming a file the exports manifest does not hold (chat 14b, DQ-3)', js: prPlant('imageNamedWrong') },
  { key: 'imageMarks', expect: false, fault: 'a data-oa-image mark naming a file the exports manifest holds (chat 14b, DQ-3; allowed: must not be flagged)', js: prPlant('imageNamed') },
  { key: 'under13', expect: false, fault: 'the same named mark\'s 9 px words: the kit checks the file it names on its pixels (chat 14b, DQ-3; allowed: must not be flagged)', js: prPlant('imageNamed') },
  { key: 'contrast', expect: false, fault: 'the same named mark\'s faint words, left to the kit\'s check of its file (chat 14b, DQ-3; allowed: must not be flagged)', js: prPlant('imageNamed') },
  { key: 'typeScale', fault: 'PR-6: a whole word, not a numeral, inside a keyed overlay group, 52 px on screen with its switch on (chat 14b, DQ-4)', js: prOverlay('keyedWord') },
  { key: 'overlayKeys', fault: 'the same keyed word: a keyed overlay holds numerals alone (chat 14b, DQ-4)', js: prOverlay('keyedWord') },
  { key: 'overlayKeys', fault: 'PR-7: an unkeyed overlay word about 8 px, its switch off, in a chapter 23 plate (chat 14b, DQ-4; EQ14-2 allows it in chapters 16, 20 and 21 alone)', js: prOverlay('unkeyed23') },
  { key: 'stateWords', expect: false, fault: 'a page frame whose page draws a three-step tracker and whose alt says no state: listed with statePictures, not failed (chat 14b, DQ-6; allowed: must not be flagged)', js: frameTrackerPlant('A fixture web page at 1,024 px, on Newsprint, with a tracker of three steps.'),
    verify: (r) => r.runs[0].stageB.statePictures.some((x) => / frame A93 /.test(x.where)) },
  { key: 'stateWords', expect: false, fault: 'the same frame whose alt says each step\'s state: not listed (chat 14b, DQ-6; allowed: must not be flagged)', js: frameTrackerPlant('A fixture web page at 1,024 px, on Newsprint, with a tracker: step 1 done, step 2 now, step 3 not yet.'),
    verify: (r) => !r.runs[0].stageB.statePictures.some((x) => / frame A93 /.test(x.where)) },
  { key: 'stateWords', expect: false, fault: 'a live tracker whose words say "steps 2 and 3, the hearing and the committee vote, never happened" for two marks (chat 14b, DQ-6; allowed: must not be flagged)', js: asidePlant(true),
    verify: (r) => r.runs[0].stageB.stateStages >= 1 },
  { key: 'stateWords', fault: 'the same tracker whose words give one of its two never-happened marks ("step 2, the hearing, never happened") (chat 14b, DQ-6)', js: asidePlant(false) },
  { key: 'stateWords', fault: 'a picture of a tracker whose alt describes shapes only: listed for its owner, not failed (allowed: must not be flagged)', expect: false, js: () => {
    const st = document.querySelector('.plate--correct [data-specimen][role="img"]'); st.setAttribute('aria-label', 'A bill at true size, on a line of three steps: a filled circle, a heavy ring and a fine ring.');
    st.insertAdjacentHTML('beforeend', '<svg class="sx-mk" width="96" height="30" viewBox="0 0 96 30" aria-hidden="true" focusable="false"><g data-icon="S-done" data-icon-family="status"><circle cx="13" cy="15" r="13" fill="currentColor"/></g><g data-icon="S-now" data-icon-family="status"><circle cx="48" cy="15" r="11.5" fill="none" stroke="currentColor" stroke-width="3"/></g><g data-icon="S-not-yet" data-icon-family="status"><circle cx="83" cy="15" r="12" fill="none" stroke="currentColor" stroke-width="1.5"/></g></svg>'); },
    verify: (r) => r.runs[0].stageB.statePictures.length >= 1 },
  { key: 'disabledControls', fault: 'a disabled attribute on a toolbar button (G-4)', js: () => {
    document.querySelector('.rule .why').insertAdjacentHTML('beforeend', '<div role="toolbar" aria-label="Report tools"><button type="button" disabled>Print</button></div>'); } },
  { key: 'stateCues', fault: 'a pressed button told from its peer by fill and color alone (C-5)', js: () => {
    document.querySelector('.rule .why').insertAdjacentHTML('beforeend', '<div><button type="button" class="sb-seg" aria-pressed="true" style="background:#121212;color:#DCD9D2">On</button><button type="button" class="sb-seg" aria-pressed="false">Off</button></div>'); } },
  { key: 'stateCues', fault: 'the same pressed button, underlined as well (allowed: must not be flagged)', expect: false, js: () => {
    document.querySelector('.rule .why').insertAdjacentHTML('beforeend', '<div><button type="button" class="sb-seg" aria-pressed="true" style="background:#121212;color:#DCD9D2;text-decoration:underline">On</button><button type="button" class="sb-seg" aria-pressed="false">Off</button></div>'); } },
  { key: 'textSpacing', fault: 'a link held to 20 px by 80 px with its overflow hidden, which clips with text spacing (F-1)', widths: [390], js: () => {
    document.querySelector('.rule .why').insertAdjacentHTML('beforeend', '<p><a href="#top" style="display:inline-block;height:20px;width:80px;overflow:hidden">Back to the top</a></p>'); } },
  { key: 'textSpacing', fault: 'a "Skip this specimen" link whose shown box, 60 px wide on one line, clips its words (FE10-21, fix turn)', widths: [390], js: () => {
    document.querySelector('figure.plate .plate-head').insertAdjacentHTML('beforeend', '<a class="skip-spec" href="#top" style="max-width:60px;overflow:hidden;white-space:nowrap">Skip this specimen</a>'); } },
  { key: 'textSpacing', fault: 'a "Skip this specimen" link that stays at 1 px with focus on it, which no keyboard reader can see (FE10-21, fix turn)', widths: [390], js: () => {
    document.querySelector('figure.plate .plate-head').insertAdjacentHTML('beforeend', '<a class="skip-spec" href="#top" style="position:absolute;width:1px;height:1px;overflow:hidden">Skip this specimen</a>'); } },
  { key: 'textSpacing', fault: 'a "Skip this specimen" link as the build writes it, 1 px until it takes focus, fix turn (allowed: must not be flagged)', expect: false, widths: [390], js: () => {
    document.querySelector('figure.plate .plate-head').insertAdjacentHTML('beforeend', '<a class="skip-spec" href="#top">Skip this specimen</a>'); } },
  { key: 'markTokens', fault: 'a tracker\'s now ring drawn at 2.5 px in a correct plate, off its 3 px token (D2-402)', js: () => {
    document.querySelector('.plate--correct [data-specimen]').insertAdjacentHTML('beforeend', '<svg class="sx-mk" width="30" height="30" viewBox="0 0 30 30" aria-hidden="true" focusable="false"><circle cx="15" cy="15" r="13.75" class="sx-fb sx-si" stroke-width="2.5" fill="none" stroke="#121212"/></svg>'); } },
  { key: 'markTokens', fault: 'the same ring drawn at 3 px, which the shell sets from its token (allowed: must not be flagged)', expect: false, js: () => {
    document.querySelector('.plate--correct [data-specimen]').insertAdjacentHTML('beforeend', '<svg class="sx-mk" width="30" height="30" viewBox="0 0 30 30" aria-hidden="true" focusable="false"><circle cx="15" cy="15" r="13.5" class="sx-fb sx-si" stroke-width="3" fill="none" stroke="#121212"/></svg>'); },
    verify: (r) => r.runs[0].stageB.markReaders['ring-now'] >= 1 },
  // round 3 fix pass, November 10, 2026
  { key: 'frameFit', fault: 'a chapter plate 60 px wider than its column at 1440 px, left scrolling though breaking out over the rail would hold it (no resize, CA-S13)', js: () => {
    const st = document.querySelector('[data-specimen="s-demo-sheet"]'); const box = st.closest('.plate-scroll');
    const w = (box.clientWidth + 60) + 'px'; st.style.setProperty('--w', w); box.style.setProperty('--w', w); } },
  { key: 'frameFit', fault: 'the same plate after a resize: the shell breaks it out over the rail, whole and centered, and hides the rail while it covers it (allowed: must not be flagged)', expect: false, js: async () => {
    const st = document.querySelector('[data-specimen="s-demo-sheet"]'); const box = st.closest('.plate-scroll');
    const w = (box.clientWidth + 60) + 'px'; st.style.setProperty('--w', w); box.style.setProperty('--w', w);
    window.dispatchEvent(new Event('resize')); await new Promise((r) => setTimeout(r, 400)); },
    verify: (r) => r.runs[0].frames.breakout.some((x) => x.specimen === 's-demo-sheet' && !x.scrolls && x.overlaps && !x.railShown) },
  { key: 'frameFit', fault: 'a frame that breaks out over the rail while the rail stays shown (CA-S13)', js: async () => {
    const st = document.querySelector('[data-specimen="s-demo-sheet"]'); const box = st.closest('.plate-scroll');
    const w = (box.clientWidth + 60) + 'px'; st.style.setProperty('--w', w); box.style.setProperty('--w', w);
    window.dispatchEvent(new Event('resize')); await new Promise((r) => setTimeout(r, 400));
    const css = document.createElement('style'); css.textContent = '.rail.is-covered { visibility: visible !important }'; document.head.append(css); } },
  { key: 'textSpacing', fault: 'part links held on one line at 1024 px, which push the page sideways with text at 200 percent (CA-S17)', widths: [1024], js: () => {
    const css = document.createElement('style'); css.textContent = '.mh-bar, .partnav ul { flex-wrap: nowrap !important } .partnav a { white-space: nowrap }'; document.head.append(css);
    document.querySelector('.partnav ul').insertAdjacentHTML('beforeend', '<li><a href="#top">Symbols and graphics</a></li><li><a href="#top">Applications</a></li><li><a href="#top">Appendix</a></li>'); } },
  { key: 'textSpacing', fault: 'the shell\'s own masthead at 1024 px with text at 200 percent, its part links free to wrap (allowed: must not be flagged)', expect: false, widths: [1024], js: () => {
    document.querySelector('.partnav ul').insertAdjacentHTML('beforeend', '<li><a href="#top">Symbols and graphics</a></li><li><a href="#top">Applications</a></li><li><a href="#top">Appendix</a></li>'); } },
  { key: 'forcedWordmark', fault: 'the masthead wordmark\'s ampersand kept red under forced colors while its letters take a system color (CA-S16)', js: () => {
    const css = document.createElement('style'); css.textContent = '@media (forced-colors: active) { .home .wm { --amp: #E63946 !important } }'; document.head.append(css); } },
  { key: 'iconTargets', fault: 'a search field whose Clear button shows only after typing, at 40 by 40 px (B-1, CA-M2)', js: () => {
    document.querySelector('.rule .why').insertAdjacentHTML('beforeend', '<div data-specimen="s-demo-live" role="group" aria-label="A search"><label for="sb-q">Search the symbols</label><span style="display:inline-flex;align-items:center"><input id="sb-q" type="text"><button type="button" id="sb-clr" aria-label="Clear the search" hidden style="display:inline-flex;width:40px;height:40px;align-items:center;justify-content:center"><svg data-icon="U-close" data-icon-family="utility" aria-hidden="true" focusable="false" viewBox="0 0 24 24" width="24" height="24"><path d="M6 6l12 12M18 6L6 18" stroke="currentColor" stroke-width="2"/></svg></button></span></div>');
    const q = document.getElementById('sb-q'), c = document.getElementById('sb-clr'); q.addEventListener('input', () => { c.hidden = !q.value; }); } },
  { key: 'iconTargets', fault: 'the same field with its Clear button at 44 by 44 px (allowed: must not be flagged)', expect: false, js: () => {
    document.querySelector('.rule .why').insertAdjacentHTML('beforeend', '<div data-specimen="s-demo-live" role="group" aria-label="A search"><label for="sb-q">Search the symbols</label><span style="display:inline-flex;align-items:center"><input id="sb-q" type="text"><button type="button" id="sb-clr" aria-label="Clear the search" hidden style="display:inline-flex;width:44px;height:44px;align-items:center;justify-content:center"><svg data-icon="U-close" data-icon-family="utility" aria-hidden="true" focusable="false" viewBox="0 0 24 24" width="24" height="24"><path d="M6 6l12 12M18 6L6 18" stroke="currentColor" stroke-width="2"/></svg></button></span></div>');
    const q = document.getElementById('sb-q'), c = document.getElementById('sb-clr'); q.addEventListener('input', () => { c.hidden = !q.value; }); },
    verify: (r) => r.runs[0].typed && r.runs[0].typed.shown.some((x) => x.label === 'Clear the search' && x.w >= 44) },
  { key: 'nbHyphen', fault: 'an ID written with U+2011 in the page title, which the shell does not rewrite (D2-975)', js: () => { document.title += ' CL\u2011001'; } },
  { key: 'nbHyphen', fault: 'an ID written with U+2011 in a frame\'s name (D2-975)', js: () => { document.querySelector('.plate-scroll').setAttribute('data-frame-name', 'Reforms R\u201101 to R\u201125'); } },
  { key: 'nbHyphen', fault: 'a script that writes an ID with U+2011 into rule text and an alt after load: the shell holds the ID whole in Inter\'s hyphen (allowed: must not be flagged)', expect: false, js: async () => {
    document.querySelector('.rule-text').append(' See CL\u2011001.'); document.querySelector('[data-specimen][role="img"]').setAttribute('aria-label', 'A list of reforms, R\u201101 to R\u201125, at true size.');
    await new Promise((r) => setTimeout(r, 50)); },
    verify: (r) => r.runs[0].idsHeld >= 1 },
  { key: 'nbHyphen', fault: 'an ID written by the build: an ASCII hyphen held whole in span.nw (allowed: must not be flagged)', expect: false, js: () => { document.querySelector('.rule-text').insertAdjacentHTML('beforeend', ' See <span class="nw">CL-001</span>.'); } },
  // stage C, round 0 (November 10, 2026)
  { key: 'codeMatch', fault: 'the shell reaching into a live code stage and narrowing its button, which a copy would not do (DR-203)', js: () => {
    const css = document.createElement('style'); css.textContent = '.code-stage .oa-save-btn { padding-inline: 4px !important }'; document.head.append(css); } },
  { key: 'codeMatch', fault: 'a CSS panel whose copy no longer matches the live stage: the button\'s side padding changed in the copy alone (DR-203)', js: () => {
    const pre = document.querySelector('.code-panel[data-code-lang="css"] pre code'); pre.textContent = pre.textContent.replace('padding: 0 var(--oa-space-300)', 'padding: 0 var(--oa-space-100)'); } },
  // round 2 (CA-S1): faults no pixel tolerance sees
  { key: 'codeMatch', fault: 'a live stage whose button label is a near-white off its token, rgb(252, 255, 255) for White, which pixels alone pass', js: () => {
    const css = document.createElement('style'); css.textContent = '.code-stage[data-code-theme="light"] .oa-save-btn { color: rgb(252, 255, 255) !important }'; document.head.append(css); } },
  { key: 'codeMatch', fault: 'a live stage holding an element its code does not (a span the build added), which draws the same', js: () => {
    const b = document.querySelector('.code-stage .code-root button, .code-stage .code-root a, .code-stage .code-root p'); if (b) b.insertAdjacentHTML('beforeend', '<span></span>'); } },
  { key: 'codeMatch', fault: 'the demo\'s code set as built: the copy draws what the live stages draw in both themes (allowed: must not be flagged)', expect: false, js: () => {},
    verify: (r) => r.runs[0].code && r.runs[0].code.stages === 2 && r.runs[0].code.results.every((x) => x.same) },
  { key: 'openerFit', fault: 'an opener figure 900 px wide, which scrolls in its frame at 1440 px (D2-965)', js: () => {
    const h = document.querySelector('.chapter .ch-head'); h.insertAdjacentHTML('beforeend', '<figure class="plate plate--opener"><div class="plate-head"></div><div class="plate-scroll" data-plate-scroll data-frame-name="Opener" data-width="1400" style="--w:1400px"><div class="plate-stage oa-surface-newsprint" data-specimen="s-demo-opener" data-red="specimen" role="img" aria-label="A wide opening figure, a fixture at true size." style="--w:1400px" data-width="1400"><p>Wide</p></div></div></figure>'); } },
  { key: 'openerFit', fault: 'an opener that flows with the column, in the chapter head (allowed: must not be flagged)', expect: false, js: () => {
    const h = document.querySelector('.chapter .ch-head'); h.insertAdjacentHTML('beforeend', '<figure class="plate plate--opener"><div class="plate-head"></div><div class="plate-scroll" data-plate-scroll data-frame-name="Opener"><div class="plate-stage oa-surface-newsprint" data-specimen="s-demo-opener" data-red="specimen" role="img" aria-label="An opening figure that flows, a fixture."><p>Flows with the column</p></div></div></figure>'); },
    verify: (r) => r.runs[0].openers.length === 1 && r.runs[0].openers[0].inHead },
  { key: 'textSpacing', fault: 'a cover folio held on one line at 390 px, which pushes the page sideways with text at 200 percent (D2-1103)', widths: [390], js: () => {
    const css = document.createElement('style'); css.textContent = '.cover-folio span { white-space: nowrap !important }'; document.head.append(css);
    document.querySelector('.cover-folio span:last-child').textContent = 'Draft of November 7, 2026, for review'; } },
  { key: 'textSpacing', fault: 'a source line holding a long web address at 360 px, with no way to wrap it (D2-1103)', widths: [360], js: () => {
    const css = document.createElement('style'); css.textContent = '.sb-src li { overflow-wrap: normal !important; word-break: normal !important }'; document.head.append(css);
    document.querySelector('.rule .why').insertAdjacentHTML('beforeend', '<ol class="src-list sb-src"><li>Source: https://www.example.org/a-very-long-path/with-no-breaks/at-all-in-it/lawmaking-in-the-state-legislature.html</li></ol>'); } },
  { key: 'textSpacing', fault: 'the same source line in the shell\'s own list, free to wrap (allowed: must not be flagged)', expect: false, widths: [360], js: () => {
    document.querySelector('.rule .why').insertAdjacentHTML('beforeend', '<ol class="src-list"><li>Source: https://www.example.org/a-very-long-path/with-no-breaks/at-all-in-it/lawmaking-in-the-state-legislature.html</li></ol>'); } },
  { key: 'lightOnDark', fault: 'the root without data-oa-theme="light", so tokens.css follows the device into Charcoal (D2-1133)', js: () => {
    document.documentElement.removeAttribute('data-oa-theme'); } },
  { key: 'lightOnDark', fault: 'a specimen whose own style turns its text pale when the device is dark (DR-204)', js: () => {
    const st = document.querySelector('[data-specimen]:not([data-pending])');
    st.insertAdjacentHTML('beforeend', '<style>@media (prefers-color-scheme: dark) { .sb-dark { color: var(--oa-color-palette-newsprint) } }</style><p class="sb-dark">Pale in the dark</p>'); } },
  { key: 'lightOnDark', fault: 'a block that shows the dark theme on purpose with data-oa-theme="dark", the same with the device light or dark (allowed: must not be flagged)', expect: false, js: () => {
    document.querySelector('.rule .why').insertAdjacentHTML('beforeend', '<div data-oa-theme="dark" style="padding:16px"><p style="color:var(--oa-color-text-secondary)">Secondary text on Charcoal, set by the theme.</p></div>'); } },
  // promotion C (November 11, 2026): the switch for all 41 (DR-179, DR-209) and CL-075 Housing at 48 px and up (DR-207)
  { key: 'fitSwitch', fault: 'a master of the 41 at 24 px, sized by CSS where the build cannot see it, drawn alone on 1x screens (DR-209)', js: () => {
    document.querySelector('.rule .why').insertAdjacentHTML('beforeend', '<p><svg viewBox="0 0 128 128" style="width:24px;height:24px" aria-hidden="true" focusable="false" data-icon="CL-048" data-icon-family="topic"><use href="#oa-sym-cl-048"/></svg> Public records</p>'); } },
  { key: 'fitSwitch', fault: 'the switch as specimens write it, the fit at 1x and the master at 2x (allowed: must not be flagged)', expect: false, hiDpi: [[1440, 2]], js: () => {
    document.querySelector('.rule .why').insertAdjacentHTML('beforeend', '<p><svg viewBox="0 0 24 24" width="24" height="24" aria-hidden="true" focusable="false" data-icon="CL-048" data-icon-family="topic"><use class="oa-at-1x" href="#oa-sym-cl-048-24px"/><use class="oa-at-2x" href="#oa-sym-cl-048"/></svg> Public records</p>'); },
    // Gate 2 fix pass: the demo's front page draws the 24 px pillar row too, four more switches, so every switch on the page,
    // the plant's included, must show its fit at 1x and its master at 2x
    verify: (r) => r.runs[0].fitSwitch.pairs >= 1 && r.runs[0].fitSwitch.fitShown === r.runs[0].fitSwitch.pairs && r.hiDpi[0].masterShown === r.hiDpi[0].pairs },
  { key: 'fitSwitch', fault: 'a specimen style that shows both drawings of the switch on 1x screens', js: () => {
    document.querySelector('.rule .why').insertAdjacentHTML('beforeend', '<style>.sb-both use { display: inline !important }</style><p class="sb-both"><svg viewBox="0 0 24 24" width="24" height="24" aria-hidden="true" focusable="false" data-icon="CL-048" data-icon-family="topic"><use class="oa-at-1x" href="#oa-sym-cl-048-24px"/><use class="oa-at-2x" href="#oa-sym-cl-048"/></svg> Public records</p>'); } },
  { key: 'fitSwitch', fault: 'a specimen style that keeps the fit on 2x screens, which only the high-density run sees', hiDpi: [[1440, 2]], js: () => {
    document.querySelector('.rule .why').insertAdjacentHTML('beforeend', '<style>@media (min-resolution: 2dppx) { .sb-keep .oa-at-1x { display: inline !important } .sb-keep .oa-at-2x { display: none !important } }</style><p class="sb-keep"><svg viewBox="0 0 24 24" width="24" height="24" aria-hidden="true" focusable="false" data-icon="CL-048" data-icon-family="topic"><use class="oa-at-1x" href="#oa-sym-cl-048-24px"/><use class="oa-at-2x" href="#oa-sym-cl-048"/></svg> Public records</p>'); },
    verify: (r) => r.runs[0].fitSwitch.problems.length === 0 && r.hiDpi[0].problems.length === 1 },
  { key: 'fitSwitch', fault: 'the switch on CL-075 Housing, which is off the list of 41 (DR-207)', js: () => {
    document.querySelector('.rule .why').insertAdjacentHTML('beforeend', '<p><svg viewBox="0 0 24 24" width="24" height="24" aria-hidden="true" focusable="false" data-icon="CL-075" data-icon-family="topic" style="display:none"></svg><svg viewBox="0 0 24 24" width="24" height="24" aria-hidden="true" focusable="false"><use class="oa-at-1x" href="#oa-sym-cl-075-24px"/><use class="oa-at-2x" href="#oa-sym-cl-075"/></svg> Housing</p>'); } },
  { key: 'fitSwitch', fault: 'a 24 px fit of the 41 standing alone, so 2x screens draw it too', js: () => {
    document.querySelector('.rule .why').insertAdjacentHTML('beforeend', '<p><svg viewBox="0 0 24 24" width="24" height="24" aria-hidden="true" focusable="false" data-icon="CL-048" data-icon-family="topic"><use href="#oa-sym-cl-048-24px"/></svg> Public records</p>'); } },
  { key: 'fitSwitch', fault: 'a master of the 41 at 24 px on a plate marked data-oa-res="fixed" (allowed: must not be flagged)', expect: false, js: () => {
    document.querySelector('.rule .why').insertAdjacentHTML('beforeend', '<p><svg viewBox="0 0 128 128" width="24" height="24" data-oa-res="fixed" aria-hidden="true" focusable="false" data-icon="CL-048" data-icon-family="topic"><use href="#oa-sym-cl-048"/></svg> Public records, the master at 24 px</p>'); },
    verify: (r) => r.runs[0].fitSwitch.fixed === 1 },
  // Apply 3b (B35, DR-499, DR-466): the pillar icons' 48 px switch, and the line each shown master carries from 2x
  { key: 'fitSwitch', fault: 'the 48 px switch of a pillar icon as chapter 09 writes it, the fit at 1x and the master at 2x with its line at 5.33 units (allowed: must not be flagged)', expect: false, hiDpi: [[1440, 2]], js: () => {
    document.querySelector('.rule .why').insertAdjacentHTML('beforeend', '<p><svg viewBox="0 0 48 48" width="48" height="48" aria-hidden="true" focusable="false" data-icon="CL-020" data-icon-family="pillar"><use class="oa-at-1x" href="#oa-sym-cl-020-48px"/><use class="oa-at-2x" href="#oa-sym-cl-020"/></svg> Track</p>'); },
    verify: (r) => r.runs[0].fitSwitch.pairs48 === 1 && r.runs[0].fitSwitch.fitShown === r.runs[0].fitSwitch.pairs && r.hiDpi[0].pairs48 === 1 && r.hiDpi[0].masterShown === r.hiDpi[0].pairs && r.hiDpi[0].lines['48 px: 5.33'] === 1 },
  { key: 'fitSwitch', fault: 'Market Power, CL-051, in the 24 px switch: at 2x its master keeps its own line (allowed: must not be flagged)', expect: false, hiDpi: [[1440, 2]], js: () => {
    document.querySelector('.rule .why').insertAdjacentHTML('beforeend', '<p><svg viewBox="0 0 24 24" width="24" height="24" aria-hidden="true" focusable="false" data-icon="CL-051" data-icon-family="topic"><use class="oa-at-1x" href="#oa-sym-cl-051-24px"/><use class="oa-at-2x" href="#oa-sym-cl-051"/></svg> Market power</p>'); },
    verify: (r) => r.hiDpi[0].lines['24 px, CL-051: its own line'] === 1 && r.hiDpi[0].lines['24 px: 4.3'] >= 1 && r.hiDpi[0].lineRead >= 1 },
  { key: 'fitSwitch', fault: 'a 48 px pillar fit standing alone, so 2x screens draw it too (DR-499)', js: () => {
    document.querySelector('.rule .why').insertAdjacentHTML('beforeend', '<p><svg viewBox="0 0 48 48" width="48" height="48" aria-hidden="true" focusable="false" data-icon="CL-020" data-icon-family="pillar"><use href="#oa-sym-cl-020-48px"/></svg> Track</p>'); } },
  { key: 'fitSwitch', fault: 'a 48 px pillar fit switched to another pillar\'s master', js: () => {
    document.querySelector('.rule .why').insertAdjacentHTML('beforeend', '<p><svg viewBox="0 0 48 48" width="48" height="48" aria-hidden="true" focusable="false" data-icon="CL-020" data-icon-family="pillar"><use class="oa-at-1x" href="#oa-sym-cl-020-48px"/><use class="oa-at-2x" href="#oa-sym-cl-021"/></svg> Track</p>'); } },
  { key: 'fitSwitch', fault: 'the 48 px switch drawn at 64 px by a style the build cannot see', js: () => {
    document.querySelector('.rule .why').insertAdjacentHTML('beforeend', '<p><svg viewBox="0 0 48 48" style="width:64px;height:64px" aria-hidden="true" focusable="false" data-icon="CL-020" data-icon-family="pillar"><use class="oa-at-1x" href="#oa-sym-cl-020-48px"/><use class="oa-at-2x" href="#oa-sym-cl-020"/></svg> Track</p>'); } },
  { key: 'fitSwitch', fault: 'a 48 px switch on a symbol that is no pillar icon, which has no 48 px fit', js: () => {
    document.querySelector('.rule .why').insertAdjacentHTML('beforeend', '<p><svg viewBox="0 0 48 48" width="48" height="48" aria-hidden="true" focusable="false" data-icon="CL-048" data-icon-family="pillar"><use class="oa-at-1x" href="#oa-sym-cl-048-48px"/><use class="oa-at-2x" href="#oa-sym-cl-048"/></svg> Public records</p>'); } },
  { key: 'fitSwitch', fault: 'a pillar master standing alone at 48 px, as a tile or a card draws it (allowed: must not be flagged)', expect: false, hiDpi: [[1440, 2]], js: () => {
    document.querySelector('.rule .why').insertAdjacentHTML('beforeend', '<p><svg viewBox="0 0 128 128" width="48" height="48" aria-hidden="true" focusable="false" data-icon="CL-020" data-icon-family="pillar"><use href="#oa-sym-cl-020"/></svg> Track</p>'); } },
  { key: 'fitSwitch', fault: 'a specimen style that takes the heavier line off a 24 px switch\'s master, which only the high-density run sees', hiDpi: [[1440, 2]], js: () => {
    document.querySelector('.rule .why').insertAdjacentHTML('beforeend', '<style>.sb-thin .oa-at-2x { --oa-icon-line: initial }</style><p class="sb-thin"><svg viewBox="0 0 24 24" width="24" height="24" aria-hidden="true" focusable="false" data-icon="CL-048" data-icon-family="topic"><use class="oa-at-1x" href="#oa-sym-cl-048-24px"/><use class="oa-at-2x" href="#oa-sym-cl-048"/></svg> Public records</p>'); },
    verify: (r) => r.runs[0].fitSwitch.problems.length === 0 && r.hiDpi[0].problems.length === 1 },
  { key: 'fitSwitch', fault: 'a 48 px switch whose master draws at the 24 px line, 4.3 units, where the row takes 5.33', hiDpi: [[1440, 2]], js: () => {
    document.querySelector('.rule .why').insertAdjacentHTML('beforeend', '<style>.sb-light .oa-at-2x { --oa-icon-line: 4.3 !important }</style><p class="sb-light"><svg viewBox="0 0 48 48" width="48" height="48" aria-hidden="true" focusable="false" data-icon="CL-020" data-icon-family="pillar"><use class="oa-at-1x" href="#oa-sym-cl-020-48px"/><use class="oa-at-2x" href="#oa-sym-cl-020"/></svg> Track</p>'); },
    verify: (r) => r.runs[0].fitSwitch.problems.length === 0 && r.hiDpi[0].problems.length === 1 },
  { key: 'fitSwitch', fault: 'a sprite whose master lost the line property on one stroke, so the 2x rule sets nothing there', hiDpi: [[1440, 2]], js: () => {
    const el = document.querySelector('#oa-sym-cl-019 [style*="--oa-icon-line"]'); el.setAttribute('stroke-width', '3.3508'); el.setAttribute('style', (el.getAttribute('style') || '').replace(/;?stroke-width:[^;]+/, '')); },
    verify: (r) => r.runs[0].fitSwitch.problems.length === 0 && r.hiDpi[0].problems.length >= 1 },
  // Apply 3b (B30, C1; R11, R-A, DR-500): a mark with more than one drawing shows exactly the one its screen takes
  { key: 'oneDrawing', fault: 'a masthead style that shows the 16 px wordmark beside the 24 px one', js: () => {
    const css = document.createElement('style'); css.textContent = '.home .wm-16 { display: block !important }'; document.head.append(css); } },
  { key: 'oneDrawing', fault: 'a second wordmark hidden by opacity, which leaves it in the tree and gives the link two names', js: () => {
    const css = document.createElement('style'); css.textContent = '.home .wm-d { display: block !important; opacity: 0; position: absolute }'; document.head.append(css); } },
  { key: 'oneDrawing', fault: 'a masthead whose every wordmark drawing is hidden, so the home link has no name', js: () => {
    const css = document.createElement('style'); css.textContent = '.home .wm { display: none !important }'; document.head.append(css); } },
  { key: 'oneDrawing', fault: 'the display wordmark shown on a 1x screen, where the 24 px pixel master belongs', js: () => {
    const css = document.createElement('style'); css.textContent = '.home .wm-24 { display: none !important } .home .wm-d { display: block !important }'; document.head.append(css); } },
  { key: 'oneDrawing', fault: 'the 24 px pixel wordmark kept on a 2x screen, which only the high-density run sees', hiDpi: [[1440, 2]], js: () => {
    const css = document.createElement('style'); css.textContent = '@media (min-resolution: 2dppx) { .home .wm-24 { display: block !important } .home .wm-d { display: none !important } }'; document.head.append(css); },
    verify: (r) => r.runs[0].oneDrawing.problems.length === 0 && r.hiDpi[0].oneDrawing.problems.length === 1 },
  { key: 'oneDrawing', fault: 'a narrow masthead whose 16 px master is kept on a 3x phone, where the display master takes over from 2x', widths: [360], hiDpi: [[360, 3]], js: () => {
    const css = document.createElement('style'); css.textContent = '@media (min-resolution: 2dppx) { .home .wm-16 { display: block !important } .home .wm-d { display: none !important } }'; document.head.append(css); },
    verify: (r) => r.runs[0].oneDrawing.problems.length === 0 && r.hiDpi[0].oneDrawing.problems.length === 1 },
  { key: 'oneDrawing', fault: 'a wordmark drawing with no name of its own, so the link loses its name when that drawing shows', js: () => {
    document.querySelector('.home .wm-d').removeAttribute('aria-label'); } },
  { key: 'oneDrawing', fault: 'the 24 px pixel wordmark displayed under print media', js: () => {
    const css = document.createElement('style'); css.textContent = '@media print { .home .wm-24 { display: block !important } .home .wm-d { display: none !important } }'; document.head.append(css); } },
  { key: 'oneDrawing', fault: 'a colophon that shows both drawings of the lockmark', js: () => {
    const css = document.createElement('style'); css.textContent = '.sign-mark-s, .sign-mark-px { display: block !important }'; document.head.append(css); } },
  { key: 'oneDrawing', fault: 'a colophon whose pixel lockmark is kept on a 2x screen, which only the high-density run sees', hiDpi: [[1440, 2]], js: () => {
    const css = document.createElement('style'); css.textContent = '@media (min-resolution: 2dppx) { .sign-mark-px { display: block !important } .sign-mark-s { display: none !important } }'; document.head.append(css); },
    verify: (r) => r.runs[0].oneDrawing.problems.length === 0 && r.hiDpi[0].oneDrawing.problems.length === 1 },
  { key: 'oneDrawing', fault: 'the masthead and the colophon as the shell draws them, at 360 px on a 1x screen and a 1.5x screen, where the 16 px master serves both (allowed: must not be flagged)', expect: false, widths: [360], hiDpi: [[360, 1.5], [1440, 1.5]], js: () => {},
    verify: (r) => r.runs[0].oneDrawing.shown[0].shown === '16' && r.hiDpi[0].oneDrawing.shown[0].shown === '16' && r.hiDpi[1].oneDrawing.shown[0].shown === 'd' && r.hiDpi[1].oneDrawing.shown[1].shown === 's' },
  // Apply 3b, stage 3 (B26, Spec 17b, R15): the space after r. The demo's tagline holds two r spans, and its headings more
  { key: 'afterR', fault: 'a span after r that holds two letters, Spec 17\'s pair', js: () => { const s = document.querySelector('.tagline span[class^="kr"]'); s.textContent = 'ry'; } },
  { key: 'afterR', fault: 'a span after r with a title attribute', js: () => { document.querySelector('.tagline span[class^="kr"]').setAttribute('title', 'r'); } },
  { key: 'afterR', fault: 'a span after r hidden from a screen reader with aria-hidden', js: () => { document.querySelector('.ch-title span[class^="kr"]').setAttribute('aria-hidden', 'true'); } },
  { key: 'afterR', fault: 'a span after r set inline-block by a rule', js: () => { const st = document.createElement('style'); st.textContent = 'span[class^="kr"]{display:inline-block}'; document.head.appendChild(st); } },
  { key: 'afterR', fault: 'a span after r with a right margin, Spec 17\'s form, which stops a balanced block from balancing', js: () => { const st = document.createElement('style'); st.textContent = 'span[class^="kr"]{margin-right:-.03em}'; document.head.appendChild(st); } },
  { key: 'afterR', fault: 'a rule that sets a span\'s spacing !important, so a reader\'s own text spacing loses', js: () => { const st = document.createElement('style'); const c = document.querySelector('.tagline span[class^="kr"]').className; const v = getComputedStyle(document.querySelector('.tagline span[class^="kr"]')).letterSpacing; st.textContent = `.${c}{letter-spacing:${v} !important}`; document.head.appendChild(st); } },
  { key: 'afterR', fault: 'the tagline with its spans taken out, so two r stand bare before a letter in a title line', js: () => { const t = document.querySelector('.tagline'); t.textContent = t.textContent; } },
  { key: 'afterR', fault: 'an r wrapped in an H3 line, which is outside the three styles', js: () => { document.querySelector('.rule .why').insertAdjacentHTML('beforeend', '<p style="margin:0;font:var(--oa-type-h3);letter-spacing:var(--oa-type-h3-letter-spacing)">The bus <span class="kr0">r</span>ider</p>'); } },
  { key: 'afterR', fault: 'a span whose class gives the r another pair\'s kerning', js: () => { const s = [...document.querySelectorAll('.tagline span[class^="kr"]')].find((x) => x.nextSibling && x.nextSibling.textContent[0] === 'y'); s.className = 'kr0'; } },
  { key: 'afterR', fault: 'a character reference cut by a span', js: () => { document.querySelector('.tagline').innerHTML = 'A cha&amp;<span class="kr0">r</span>squo;s people.'; } },
  { key: 'afterR', fault: 'a T left unwrapped before a wrapped r, so the span cuts its kerning', js: () => { const c = document.querySelector('.tagline span[class^="kr"]').className.replace(/\d+$/, ''); const st = document.createElement('style'); st.textContent = `.${c}99{letter-spacing:-0.0205em}`; document.head.appendChild(st); document.querySelector('.tagline').innerHTML = `T<span class="${c}99">r</span>acker`; } },
  { key: 'afterR', fault: 'a line that holds a span and takes its name from an aria-label', js: () => { const h = document.querySelector('.ch-title span[class^="kr"]').closest('h2'); h.setAttribute('aria-label', h.textContent); } },
  { key: 'afterR', fault: 'a title line with bare pairs in a plate that carries no exemption', js: () => {
    document.querySelector('.rule .why').insertAdjacentHTML('beforeend', '<div data-specimen="s-demo-kr"><p style="margin:0;font-family:var(--oa-type-title-font-family);font-weight:800;font-size:32px;letter-spacing:-0.03em">Tighten tracking</p></div>'); } },
  { key: 'afterR', expect: false, fault: 'the same line in a plate marked data-check-exempt="after-r", Rule 06.4\'s failure plate (allowed: must not be flagged)', js: () => {
    document.querySelector('.rule .why').insertAdjacentHTML('beforeend', '<div data-specimen="s-demo-kr" data-check-exempt="after-r"><p style="margin:0;font-family:var(--oa-type-title-font-family);font-weight:800;font-size:32px;letter-spacing:-0.03em">Tighten tracking</p></div>'); },
    verify: (r) => r.runs[0].afterR.exempt.some((x) => x.where === 's-demo-kr' && x.pairs === 1) },
  { key: 'afterR', expect: false, fault: 'a date set in the title style with no span (allowed: must not be flagged)', js: () => { document.querySelector('.tagline').textContent = 'Thursday, November 5'; },
    verify: (r) => r.runs[0].afterR.exempt.some((x) => x.why === 'a date') },
  { key: 'afterR', expect: false, fault: 'an r after an apostrophe left as written, since a mark takes no span (allowed: must not be flagged)', js: () => { const c = [...document.querySelectorAll('span[class^="kr"]')].find((x) => x.nextSibling && x.nextSibling.textContent[0] === 'e').outerHTML; document.querySelector('.tagline').innerHTML = 'we\u2019re he' + c + 'e'; },
    verify: (r) => r.runs[0].afterR.left.some((x) => x.word === 'we\u2019re') },
  { key: 'afterR', expect: false, fault: 'a 48em span with no rule naming it, in an H3 line: the hinge headline on a phone (allowed: must not be flagged)', js: () => { document.querySelector('.rule .why').insertAdjacentHTML('beforeend', '<p style="margin:0;font:var(--oa-type-h3);letter-spacing:var(--oa-type-h3-letter-spacing)">The bus <span class="kw0">r</span>ider</p>'); },
    verify: (r) => r.runs[0].afterR.off === 1 },
  { key: 'afterR', fault: 'a 48em span that a rule outside its query still names, in an H3 line', js: () => { const st = document.createElement('style'); st.textContent = '.kw0{letter-spacing:0}'; document.head.appendChild(st); document.querySelector('.rule .why').insertAdjacentHTML('beforeend', '<p style="margin:0;font:var(--oa-type-h3);letter-spacing:var(--oa-type-h3-letter-spacing)">The bus <span class="kw0">r</span>ider</p>'); } },
  { key: 'afterR', fault: 'a kit span after r, inside a page frame, that holds two letters', js: frameKernPlant('<span style="letter-spacing:0">rs</span>') },
  { key: 'afterR', fault: 'a kit span after r, inside a page frame, with a class beside its style', js: frameKernPlant('<span style="letter-spacing:0" class="k">r</span>s') },
  { key: 'afterR', expect: false, fault: 'a kit span after r as the kit writes it, inside a page frame (allowed: must not be flagged)', js: frameKernPlant('<span style="letter-spacing:0">r</span>s'),
    verify: (r) => r.runs[0].afterR.kit === 1 },
  { key: 'iconSizes', fault: 'CL-075 Housing at 24 px, off the list of 41 (DR-136, DR-207, B-3)', js: () => {
    document.querySelector('.rule .why').insertAdjacentHTML('beforeend', '<p><svg viewBox="0 0 128 128" width="24" height="24" aria-hidden="true" focusable="false" data-icon="CL-075" data-icon-family="topic"><use href="#oa-sym-cl-075"/></svg> Housing</p>'); } },
  { key: 'iconSizes', fault: 'CL-075 Housing at 48 px (allowed: must not be flagged)', expect: false, js: () => {
    document.querySelector('.rule .why').insertAdjacentHTML('beforeend', '<p><svg viewBox="0 0 128 128" width="48" height="48" aria-hidden="true" focusable="false" data-icon="CL-075" data-icon-family="topic"><use href="#oa-sym-cl-075"/></svg> Housing</p>'); } },
  // stage C, round 1 (November 11, 2026): keyboard paths, moving specimens and the token table
  { key: 'keyPath', fault: 'the demo set\'s keyboard path as built: Tab, Enter, Space and Tab hold in both live stages (allowed: must not be flagged)', expect: false, js: () => {},
    verify: (r) => r.keys && r.keys.withKeys === 1 && r.keys.walks === 2 && r.keys.steps === 8 },
  { key: 'keyPath', fault: 'the Save button taken out of the Tab order, so the path\'s first Tab never reaches it', js: () => {
    document.querySelectorAll('.code-stage .oa-save-btn').forEach((b) => b.setAttribute('tabindex', '-1')); } },
  { key: 'keyPath', fault: 'a status line whose words differ from what the keys file says Enter announces', js: () => {
    document.querySelectorAll('.code-stage .oa-save-btn').forEach((b) => b.addEventListener('click', () => setTimeout(() => { b.parentElement.querySelector('.oa-save-note').textContent = 'Done.'; }, 0))); } },
  { key: 'motionPlay', fault: 'a player that plays on request, comes to rest, and shows its last frame at once under reduced motion (allowed: must not be flagged)', expect: false, js: () => { document.querySelector('.rule .why').insertAdjacentHTML('beforeend', '<div class="sb-mv" data-oa-motion><svg width="80" height="20" viewBox="0 0 80 20" aria-hidden="true" focusable="false"><rect class="sb-mv-r" width="10" height="10" fill="currentColor"/></svg><button type="button" data-oa-play data-oa-pause>Play</button><button type="button" data-oa-reset>Reset</button></div>'); const box = document.querySelectorAll('.sb-mv')[document.querySelectorAll('.sb-mv').length - 1]; const r = box.querySelector('rect'); box.querySelector('[data-oa-play]').addEventListener('click', () => { r.animate([{ transform: 'translateX(0px)' }, { transform: 'translateX(50px)' }], { duration: (matchMedia('(prefers-reduced-motion: reduce)').matches ? 0 : 400), fill: 'forwards' }); }); const rs = box.querySelector('[data-oa-reset]'); if (rs) rs.addEventListener('click', () => r.getAnimations().forEach((a) => a.cancel())); },
    verify: (r) => r.motion && r.motion.players === 1 && r.motion.reduced.length === 1 && r.motion.reduced[0].finalAtOnce },
  { key: 'motionPlay', fault: 'a moving specimen that starts on load and loops', js: () => { document.querySelector('.rule .why').insertAdjacentHTML('beforeend', '<div class="sb-mv" data-oa-motion><svg width="80" height="20" viewBox="0 0 80 20" aria-hidden="true" focusable="false"><rect class="sb-mv-r" width="10" height="10" fill="currentColor"/></svg><button type="button" data-oa-play data-oa-pause>Play</button><button type="button" data-oa-reset>Reset</button></div>'); const box = document.querySelectorAll('.sb-mv')[document.querySelectorAll('.sb-mv').length - 1]; const r = box.querySelector('rect'); r.animate([{ transform: 'translateX(0px)' }, { transform: 'translateX(50px)' }], { duration: 800, iterations: Infinity }); box.querySelector('[data-oa-play]').addEventListener('click', () => { r.animate([{ transform: 'translateX(0px)' }, { transform: 'translateX(50px)' }], { duration: (matchMedia('(prefers-reduced-motion: reduce)').matches ? 0 : 400), fill: 'forwards' }); }); const rs = box.querySelector('[data-oa-reset]'); if (rs) rs.addEventListener('click', () => r.getAnimations().forEach((a) => a.cancel())); } },
  { key: 'motionPlay', fault: 'a moving specimen with Play and Pause and no Reset', js: () => { document.querySelector('.rule .why').insertAdjacentHTML('beforeend', '<div class="sb-mv" data-oa-motion><svg width="80" height="20" viewBox="0 0 80 20" aria-hidden="true" focusable="false"><rect class="sb-mv-r" width="10" height="10" fill="currentColor"/></svg><button type="button" data-oa-play data-oa-pause>Play</button></div>'); const box = document.querySelectorAll('.sb-mv')[document.querySelectorAll('.sb-mv').length - 1]; const r = box.querySelector('rect'); box.querySelector('[data-oa-play]').addEventListener('click', () => { r.animate([{ transform: 'translateX(0px)' }, { transform: 'translateX(50px)' }], { duration: (matchMedia('(prefers-reduced-motion: reduce)').matches ? 0 : 400), fill: 'forwards' }); }); const rs = box.querySelector('[data-oa-reset]'); if (rs) rs.addEventListener('click', () => r.getAnimations().forEach((a) => a.cancel())); } },
  { key: 'motionPlay', fault: 'a player that keeps its 400 ms under reduced motion', js: () => { document.querySelector('.rule .why').insertAdjacentHTML('beforeend', '<div class="sb-mv" data-oa-motion><svg width="80" height="20" viewBox="0 0 80 20" aria-hidden="true" focusable="false"><rect class="sb-mv-r" width="10" height="10" fill="currentColor"/></svg><button type="button" data-oa-play data-oa-pause>Play</button><button type="button" data-oa-reset>Reset</button></div>'); const box = document.querySelectorAll('.sb-mv')[document.querySelectorAll('.sb-mv').length - 1]; const r = box.querySelector('rect'); box.querySelector('[data-oa-play]').addEventListener('click', () => { r.animate([{ transform: 'translateX(0px)' }, { transform: 'translateX(50px)' }], { duration: 400, fill: 'forwards' }); }); const rs = box.querySelector('[data-oa-reset]'); if (rs) rs.addEventListener('click', () => r.getAnimations().forEach((a) => a.cancel())); } },
  { key: 'motionPlay', fault: 'a player whose motion loops after Play', js: () => { document.querySelector('.rule .why').insertAdjacentHTML('beforeend', '<div class="sb-mv" data-oa-motion><svg width="80" height="20" viewBox="0 0 80 20" aria-hidden="true" focusable="false"><rect class="sb-mv-r" width="10" height="10" fill="currentColor"/></svg><button type="button" data-oa-play data-oa-pause>Play</button><button type="button" data-oa-reset>Reset</button></div>'); const box = document.querySelectorAll('.sb-mv')[document.querySelectorAll('.sb-mv').length - 1]; const r = box.querySelector('rect'); box.querySelector('[data-oa-play]').addEventListener('click', () => { r.animate([{ transform: 'translateX(0px)' }, { transform: 'translateX(50px)' }], { duration: (matchMedia('(prefers-reduced-motion: reduce)').matches ? 0 : 400), fill: 'forwards', iterations: Infinity }); }); const rs = box.querySelector('[data-oa-reset]'); if (rs) rs.addEventListener('click', () => r.getAnimations().forEach((a) => a.cancel())); } },
  { key: 'motionPlay', fault: 'a player that draws its last frame under reduced motion and leaves data-frame at "start" (chapter 17\'s contract)', js: () => { document.querySelector('.rule .why').insertAdjacentHTML('beforeend', '<div class="sb-mv" data-oa-motion data-frame="start"><svg width="80" height="20" viewBox="0 0 80 20" aria-hidden="true" focusable="false"><rect class="sb-mv-r" width="10" height="10" fill="currentColor"/></svg><button type="button" data-oa-play data-oa-pause>Play</button><button type="button" data-oa-reset>Reset</button></div>'); const box = document.querySelectorAll('.sb-mv')[document.querySelectorAll('.sb-mv').length - 1]; const r = box.querySelector('rect'); box.querySelector('[data-oa-play]').addEventListener('click', () => { r.animate([{ transform: 'translateX(0px)' }, { transform: 'translateX(50px)' }], { duration: (matchMedia('(prefers-reduced-motion: reduce)').matches ? 0 : 400), fill: 'forwards' }); }); const rs = box.querySelector('[data-oa-reset]'); if (rs) rs.addEventListener('click', () => r.getAnimations().forEach((a) => a.cancel())); } },
  // round 2 (call 5, D2-1548): players at rest on their masters, marked data-oa-rest="master"
  { key: 'motionPlay', fault: 'a player at rest on its master that plays, comes back to "end", keeps Reset unavailable at rest and stays at "end" under reduced motion (allowed: must not be flagged)', expect: false, js: masterPlayer({}) },
  { key: 'motionPlay', fault: 'a player marked to rest on its master that loads at "start"', js: masterPlayer({ frame0: 'start' }) },
  { key: 'motionPlay', fault: 'a player at rest on its master whose Reset is available at rest', js: masterPlayer({ resetAtRest: false }) },
  { key: 'motionPlay', fault: 'a player at rest on its master that Play does not run', js: masterPlayer({ runs: false }) },
  { key: 'motionPlay', fault: 'a player at rest on its master that ends a run at "start", not back at "end"', js: masterPlayer({ endFrame: 'start' }) },
  { key: 'motionPlay', fault: 'a player at rest on its master that, under reduced motion, plays its 400 ms and leaves data-frame at "run"', js: masterPlayer({ reducedPlays: true }) },
  { key: 'motionPlay', fault: 'the same looping player on a failure plate, shown as a fault on purpose (allowed: must not be flagged)', expect: false, js: () => {
    document.querySelector('.rule .why').insertAdjacentHTML('beforeend', '<figure class="plate plate--failure"><div class="sb-fail"></div></figure>'); document.querySelector('.sb-fail').insertAdjacentHTML('beforeend', '<div class="sb-mv" data-oa-motion><svg width="80" height="20" viewBox="0 0 80 20" aria-hidden="true" focusable="false"><rect class="sb-mv-r" width="10" height="10" fill="currentColor"/></svg><button type="button" data-oa-play data-oa-pause>Play</button><button type="button" data-oa-reset>Reset</button></div>'); const box = document.querySelectorAll('.sb-mv')[document.querySelectorAll('.sb-mv').length - 1]; const r = box.querySelector('rect'); box.querySelector('[data-oa-play]').addEventListener('click', () => { r.animate([{ transform: 'translateX(0px)' }, { transform: 'translateX(50px)' }], { duration: (matchMedia('(prefers-reduced-motion: reduce)').matches ? 0 : 400), fill: 'forwards', iterations: Infinity }); }); const rs = box.querySelector('[data-oa-reset]'); if (rs) rs.addEventListener('click', () => r.getAnimations().forEach((a) => a.cancel())); },
    verify: (r) => r.motion && r.motion.failurePlates === 1 && r.motion.players === 0 },
  { key: 'tokenTable', fault: 'a token table of three rows where tokens.json holds hundreds', js: () => {
    document.querySelector('.rule .why').insertAdjacentHTML('beforeend', '<div data-specimen="s-26-token-table"><div class="tt" data-token-count="3" data-token-version="0"><table><tbody>' + '<tr><th><code class="tt-c">--oa-color-palette-charcoal</code></th><td><span class="tt-sw" style="background:var(--oa-color-palette-charcoal)"></span><span class="tt-v">&#35;121212</span></td></tr>' + '<tr><th><code class="tt-c">--oa-color-palette-newsprint</code></th><td><span class="tt-sw" style="background:var(--oa-color-palette-newsprint)"></span><span class="tt-v">&#35;DCD9D2</span></td></tr>' + '<tr><th><code class="tt-c">--oa-color-palette-white</code></th><td><span class="tt-sw" style="background:var(--oa-color-palette-white)"></span><span class="tt-v">&#35;FFFFFF</span></td></tr>' + '</tbody></table></div></div>'); } },
  { key: 'tokenTable', fault: 'a token table with a name the page does not define and a swatch whose printed hex is not what it draws', js: () => {
    document.querySelector('.rule .why').insertAdjacentHTML('beforeend', '<div data-specimen="s-26-token-table"><div class="tt" data-token-count="3" data-token-version="0"><table><tbody>' + '<tr><th><code class="tt-c">--oa-color-palette-charcoal</code></th><td><span class="tt-sw" style="background:var(--oa-color-palette-charcoal)"></span><span class="tt-v">&#35;121212</span></td></tr>' + '<tr><th><code class="tt-c">--oa-no-such-token</code></th><td><span class="tt-sw" style="background:var(--oa-no-such-token)"></span><span class="tt-v">&#35;121212</span></td></tr>' + '<tr><th><code class="tt-c">--oa-color-palette-white</code></th><td><span class="tt-sw" style="background:var(--oa-color-palette-white)"></span><span class="tt-v">&#35;121212</span></td></tr>' + '</tbody></table></div></div>'); },
    verify: (r) => r.runs[0].tokenTable && r.runs[0].tokenTable.undefCount === 1 && r.runs[0].tokenTable.offCount === 2 },   // the undefined name's swatch draws nothing, so it is off too
  // Gate 2 (November 11, 2026): the fonts inside the page and the "Where to start" page
  { key: 'fontsLocal', fault: 'a stylesheet link to Google Fonts added to a page that carries its fonts (D2-1697)', js: () => {
    const l = document.createElement('link'); l.rel = 'stylesheet'; l.href = 'https://fonts.googleapis.com/css2?family=Inter:wght@400&display=swap'; document.head.append(l); } },
  { key: 'fontsLocal', fault: 'an @font-face whose src is a font file on a server (D2-1697)', js: () => {
    const st = document.createElement('style'); st.textContent = "@font-face { font-family: 'Inter'; font-weight: 900; src: url(https://fonts.gstatic.com/s/inter/v20/plant.woff2) format('woff2') }"; document.head.append(st); } },
  { key: 'startPage', fault: 'a step whose link goes to an id the page does not hold (D2-1698)', js: () => { document.querySelector('#start a.step-go').setAttribute('href', '#no-such-place'); } },
  { key: 'startPage', fault: 'the later step drawn as a link (D2-1698)', js: () => { const t = document.querySelector('#start [data-later] .step-t'); t.innerHTML = '<a href="#color">' + t.textContent + '</a>'; } },
  { key: 'startPage', fault: 'a step whose way back cannot find it: its id taken off (D2-1698)', js: () => { document.querySelectorAll('#start .route-step')[1].removeAttribute('id'); } },
  { key: 'startFocus', fault: 'a step link pulled out of reading order with tabindex="1"', js: () => { document.querySelectorAll('#start a.step-go')[2].setAttribute('tabindex', '1'); } },
  { key: 'startFocus', fault: 'a step link with its focus ring taken away', js: () => { const st = document.createElement('style'); st.textContent = '#start a.step-go:focus-visible { outline: none !important }'; document.head.append(st); } },
  // Gate 2 fix pass (November 11, 2026)
  { key: 'chartEdges', fault: 'a kit drawing whose zero line runs 120 px under its box, over the figure\'s source line (CD RM1, K-S2)', js: () => {
    const f = document.createElement('figure'); f.className = 'oac-fig'; f.id = 'plant-edge';
    f.innerHTML = '<svg class="oac-svg" width="300" height="100" viewBox="0 0 300 100" style="display:block;overflow:visible" aria-hidden="true"><rect x="10" y="10" width="40" height="80"/><line x1="0" y1="220" x2="300" y2="220" stroke="#000"/></svg>';
    document.querySelector('main').prepend(f); } },
  { key: 'chartEdges', fault: 'the same drawing with its zero line on its plot (allowed: must not be flagged)', expect: false, js: () => {
    const f = document.createElement('figure'); f.className = 'oac-fig'; f.id = 'plant-edge-ok';
    f.innerHTML = '<svg class="oac-svg" width="300" height="100" viewBox="0 0 300 100" style="display:block;overflow:visible" aria-hidden="true"><rect x="10" y="10" width="40" height="80"/><line x1="0" y1="90" x2="300" y2="90" stroke="#000"/></svg>';
    document.querySelector('main').prepend(f); } },
  { key: 'failureLead', fault: 'a failure caption that leads with its description, not "Fails Rule NN.N." (CD-S2)', js: () => {
    const c = document.querySelector('figure.plate--failure > .plate-cap'); c.innerHTML = 'The same notice with its words in Stone. ' + c.textContent; } },
  { key: 'filesShip', fault: 'a Files list that names a studio handoff (DT-M1)', js: () => {
    document.querySelector('.rule .why').insertAdjacentHTML('beforeend', '<p class="label">Files</p><ul class="file-list"><li><code>work/handoffs/phase-2/20261106_Voice-Writing-Rules.md</code></li></ul>'); } },
  // Phase 3, round 5 (R5-2): chapter 14's selection guide, built here from the plan file as the accessibility lead's 1.2 sets
  // its markup, with a rule block for each form and group 1 to land on
  { key: 'selectionGuide', fault: 'the whole guide, every plan form once with its skip links (allowed: must not be flagged)', expect: false, js: sgPlant('clean'),
    verify: (r) => r.runs[0].selectionGuide && r.runs[0].selectionGuide.links === 127 && r.runs[0].selectionGuide.questions === 16 },
  { key: 'selectionGuide', fault: 'a form missing from the guide (Rule 14.15)', js: sgPlant('missing') },
  { key: 'selectionGuide', fault: 'a form listed twice (Rule 14.30)', js: sgPlant('twice') },
  { key: 'selectionGuide', fault: 'a form link to an anchor the page does not hold', js: sgPlant('badTarget') },
  { key: 'selectionGuide', fault: 'a picture whose <use> names a symbol the page does not hold', js: sgPlant('badUse') },
  { key: 'selectionGuide', fault: 'a picture left in the accessibility tree', js: sgPlant('unhidden') },
  { key: 'selectionGuide', fault: 'a form link named without its tier', js: sgPlant('noTier') },
  { key: 'selectionGuide', fault: 'a question\'s list of forms not named by its question line', js: sgPlant('listUnnamed') },
  { key: 'selectionGuide', fault: 'a skip link that lands two questions on', js: sgPlant('skipWrong') },
  { key: 'selectionGuide', fault: 'a guide whose first stop is not its skip link to group 1', js: sgPlant('firstStop') },
  { key: 'selectionGuide', fault: 'the last question\'s skip link past the closing block, to group 1 (AX-S4)', js: sgPlant('lastSkip') },
  { key: 'selectionGuide', fault: 'a road link to a rule that is none of 14.142 to 14.144 or 15.22 (call 17)', js: sgPlant('roadElsewhere') },
  { key: 'selectionGuide', fault: 'a question line that is a link', js: sgPlant('lineLink'),
    verify: (r) => r.runs[0].selectionGuide && r.runs[0].selectionGuide.problems.some((x) => /line is a link/.test(x)) },
  // R5-3: the palette plate, a small one built here from tokens.json
  { key: 'paletteSpec', fault: 'a palette plate whose swatches draw the values it prints (allowed: must not be flagged)', expect: false, js: psPlant('clean'),
    verify: (r) => r.runs[0].paletteSpec && r.runs[0].paletteSpec.swatches === 3 },
  { key: 'paletteSpec', fault: 'a palette plate that prints another value than its Charcoal swatch draws', js: psPlant('off'),
    verify: (r) => r.runs[0].paletteSpec && r.runs[0].paletteSpec.offCount === 1 && r.runs[0].paletteSpec.problems.length === 1 },
  { key: 'paletteSpec', fault: 'a palette plate that names another token release than tokens.json', js: psPlant('version'),
    verify: (r) => r.runs[0].paletteSpec && r.runs[0].paletteSpec.offCount === 0 && r.runs[0].paletteSpec.version === '0.0.0' },
];

// the selection guide's plants: the markup the accessibility lead's 1.2 and 1.5 set, from the plan file, with one fault each
function sgPlant(variant) {
  const forms = planFacts() || [];
  const groups = [...new Set(forms.map((f) => f.group))].sort((a, b) => a - b);
  const esc = (t) => String(t).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/"/g, '&quot;');
  const n = (f) => f.rule.split('.')[1];
  let syms = '', body = '';
  groups.forEach((g, i) => {
    const fs_ = forms.filter((f) => f.group === g);
    const next = i + 1 < groups.length ? `#sgq-${groups[i + 1]}` : variant === 'lastSkip' ? '#group-14-1' : '#sgfull';
    const skipTo = variant === 'skipWrong' && i === 0 ? `#sgq-${groups[2]}` : next;
    const line = variant === 'lineLink' && i === 3 ? `<a href="#group-14-1">Question ${g}</a>` : `Question ${g}`;
    const items = fs_.filter((f) => !(variant === 'missing' && f.rule === '14.15')).map((f) => {
      syms += `<symbol id="sgs-${n(f)}" viewBox="0 0 24 16"><rect width="24" height="16"/></symbol>`;
      const use = variant === 'badUse' && f.rule === '14.17' ? '#sgs-999' : `#sgs-${n(f)}`;
      const hid = variant === 'unhidden' && f.rule === '14.18' ? '' : ' aria-hidden="true"';
      const href = variant === 'badTarget' && f.rule === '14.16' ? '#rule-14-160' : `#rule-14-${n(f)}`;
      const tier = variant === 'noTier' && f.rule === '14.19' ? '' : `<span>, </span><span>${f.tier[0].toUpperCase() + f.tier.slice(1)}</span>`;
      const li = `<li id="sgf-${n(f)}"><a href="${href}" data-oa-xref><svg width="24" height="16"${hid} focusable="false"><use href="${use}"/></svg><span>${esc(f.form)}</span>${tier}</a></li>`;
      return variant === 'twice' && f.rule === '14.30' ? li + li.replace('id="sgf-', 'id="sgg-') : li;
    }).join('');
    const named = variant === 'listUnnamed' && i === 1 ? '' : ` aria-labelledby="sgq-${g}"`;
    body += `<li data-group="${g}"><p id="sgq-${g}">${line}</p><a href="${skipTo}">Skip these ${fs_.length} forms</a><ul role="list"${named}>${items}</ul></li>`;
  });
  const first = variant === 'firstStop' ? '' : '<a href="#group-14-1">Skip the chart guide</a>';
  const roadTo = ['14.142', '14.143', variant === 'roadElsewhere' ? '14.90' : '14.144', '15.22'];
  const full = `<div class="sg-full"><p id="sgfull">Three charts in full</p><ul role="list" aria-labelledby="sgfull">`
    + roadTo.map((r) => `<li><a class="sg-go" href="#rule-${r.replace('.', '-')}" data-oa-xref>Rule ${r}</a></li>`).join('') + '</ul></div>';
  const html = `<div data-specimen="s-14-selection-guide"><svg width="0" height="0" aria-hidden="true" focusable="false"><defs>${syms}</defs></svg>`
    + `<div class="sg">${first}<ol role="list">${body}</ol>${full}</div></div><div id="group-14-1"></div>`
    + forms.map((f) => `<div class="rule" id="rule-14-${n(f)}"></div>`).join('')
    + ['14.142', '14.143', '14.144', '15.22'].map((r) => `<div class="rule" id="rule-${r.replace('.', '-')}"></div>`).join('');
  return new Function(`document.querySelector('.rule .why').insertAdjacentHTML('beforeend', ${JSON.stringify(html)});`);
}

// chat 11 (contract C4): a stage holding one application kit page frame at 1,024 px as the kit writes it, its fluid title
// restated in cqi on the page's container (lib.fluid_cqi); variants leave the page open, put the frame in an image stage,
// or add a line at a size no token takes
// chat 11c (round 3): the atlas sprite as the kit writes it (app_plates.body_sprite), one symbol of one line sample;
// 'jobs' adds a working-red job of its own and one in the page, 'unmarked' a red mark with no data-red, 'small' 12 px
// words
function atlasSpritePlant(kind) {
  const mark = '<path d="M0 8H40" style="fill:none;stroke:var(--oa-color-palette-pillar-red);stroke-width:4px"/>';
  const red = kind === 'unmarked' ? mark : `<g data-red="working" data-red-job="where a reform acts">${mark}</g>`;
  const words = kind === 'small' ? '<text x="0" y="14" style="font-size:12px;fill:currentColor">2 lowers</text>' : '';
  const sprite = '<svg data-oa-app-kit="atlas" aria-hidden="true" focusable="false" width="0" height="0" style="position:absolute;width:0;height:0;overflow:hidden">'
    + `<symbol id="oa-app-wa-fixture" viewBox="0 0 40 16" style="overflow:visible"><g class="ln wa-sym">${red}${words}</g></symbol></svg>`;
  // the plant runs in the page, so its markup travels inside the function's own text, as pageFramePlant's does
  const job = kind === 'jobs' ? '<p data-red="working" data-red-job="ask" style="border-left:4px solid var(--oa-color-palette-pillar-red)">A</p>' : '';
  return new Function(`document.body.insertAdjacentHTML('afterbegin', ${JSON.stringify(sprite)});`
    + (job ? `document.querySelector('.rule .why').insertAdjacentHTML('beforeend', ${JSON.stringify(job)});` : ''));
}

function kitReachPlant(variant) {
  // PR-M1 (chat 12): 'open' writes the share card's rule as the kit once did, unscoped; 'scoped' as the build now writes it
  const rule = variant === 'open' ? '.sh{width:1200px;height:630px}' : '.sh:where(.oa-app-art *,:not(:root *)){width:1200px;height:630px}';
  const style = `<style data-oa-app-kit="share-image">${rule}</style>`;
  const pill = '<svg viewBox="0 0 120 40" width="120" height="40" aria-hidden="true" focusable="false"><rect class="pl sh" x="2" y="2" width="116" height="36" rx="18"/></svg>';
  const frame = '<div class="plate-stage" data-specimen="s-demo-share" role="group" aria-label="A share card fixture, specimen"><div class="oa-app-row" data-oa-app="A91">'
    + '<div class="oa-app-frame" style="flex:1200 1 0;max-width:1200px" data-oa-page-frame="A91 card" data-oa-app-type="share-image" data-w="1200" data-h="630">'
    + '<svg class="oa-app-scale" viewBox="0 0 1200 630" role="img" aria-label="A share card fixture at 1200 by 630 px." style="display:block;width:100%;height:auto">'
    + '<foreignObject x="0" y="0" width="1200" height="630"><div xmlns="http://www.w3.org/1999/xhtml" class="oa-app-art" inert aria-hidden="true" data-oa-picture style="width:1200px;height:630px">'
    + '<div class="sh"><p style="font-size:32px;margin:0">A card.</p></div></div></foreignObject></svg></div></div></div>';
  return new Function(`document.head.insertAdjacentHTML('beforeend', ${JSON.stringify(style)});`
    + `document.querySelector('.rule .why').insertAdjacentHTML('beforeend', ${JSON.stringify(pill + frame)});`);
}

function pageFramePlant(variant) {
  // 22:07 call: 'small' sets 12 px words in a 300 px frame drawn at the column's width, so the frame's scale draws them
  // larger than 13 px on screen and only a reading at the frame's own width catches them; 'smallOutside' sets the same
  // words in the stage beside a 1,024 px frame; 'notInert' keeps the page hidden but not inert; 'noAlt' empties the alt
  const W = variant === 'small' ? 300 : /^feed/.test(variant) ? 1080 : variant === 'vstepWide' ? 960 : /^vstep/.test(variant) ? 576 : 1024;
  // Apply 2: the video frame plants take a video frame's own shape, 576 by 1,024 px upright and 960 by 540 px wide
  const H = variant === 'vstepWide' ? 540 : /^vstep/.test(variant) ? 1024 : 600;
  const vstep = (part, px, words) => `<p class="vf38-q section" data-vf21-part="${part}" style="position:static;font-size:${px}px;line-height:1.03;margin:0;width:352px">${words}</p>`;
  const hidden = variant === 'open' ? '' : variant === 'notInert' ? ' aria-hidden="true" data-oa-picture' : ' inert aria-hidden="true" data-oa-picture';
  const role = variant === 'imageStage' ? 'role="img" aria-label="A web page fixture at 1,024 px, a picture."' : 'role="group" aria-label="A web page fixture, specimen"';
  const alt = variant === 'noAlt' ? '' : 'A fixture web page at 1,024 px, on Newsprint.';
  // PR-S6 (chat 12): 'lowContrast' faint words in the page; 'glyphInside' and 'glyphBeside' a glyph-only button in the page
  // and in the stage; 'atlas' the frame typed as an atlas page's; 'twoArts' a second page in the foreignObject
  const glyph = '<button type="button" aria-label="Settings" style="min-width:44px;min-height:44px"><svg aria-hidden="true" focusable="false" viewBox="0 0 24 24" width="24" height="24"><circle cx="12" cy="12" r="6" fill="currentColor"/></svg></button>';
  // chat 14 (QC13b-6): 'tracker' a three-step tracker with no state in words in the page, 'trackerBeside' the same in the stage
  const tracker = '<svg class="sx-mk" width="96" height="30" viewBox="0 0 96 30" aria-hidden="true" focusable="false"><g data-icon="S-done" data-icon-family="status"><circle cx="13" cy="15" r="13" fill="currentColor"/></g><g data-icon="S-now" data-icon-family="status"><circle cx="48" cy="15" r="11.5" fill="none" stroke="currentColor" stroke-width="3"/></g><g data-icon="S-not-yet" data-icon-family="status"><circle cx="83" cy="15" r="12" fill="none" stroke="currentColor" stroke-width="1.5"/></g></svg>';
  // chat 14: 'platform' 18 px words under data-oa-type="platform" in the page, 'platformOurs' the kit's own label there,
  // 'platformLive' the platform's words in the stage; 'image' a box marked data-oa-image that draws a file at a quarter of
  // its size (36 px words, HTML and SVG), 'imageUnmarked' the same box unmarked, 'imageLive' the marked box in the stage;
  // 'feed' a 1,080 px card's 36 px words with data-feed-w="390", 'feedNone' the same with no feed width
  const plat = '<div data-oa-type="platform"><p style="font-size:18px;margin:0">The platform sets these words at 18 px.</p></div>';
  const platOurs = '<div data-oa-type="platform"><p data-kit-label="estimate" style="font-size:18px;margin:0">Our own label at 18 px.</p></div>';
  const img = (mark) => `<div${mark ? ' data-oa-image' : ''} style="width:270px;height:40px;overflow:hidden"><div style="width:1080px;transform:scale(.25);transform-origin:0 0">`
    + '<p style="font-size:36px;margin:0;line-height:1">A file drawn at a quarter.</p><svg viewBox="0 0 1080 60" width="1080" height="60" style="display:block"><text x="0" y="40" style="font-size:36px;fill:currentColor">The file\'s chart label</text></svg></div></div>';
  const off = variant === 'offScale' ? '<p style="font-size:21.3px;margin:0">A line at a size no token takes.</p>'
    : variant === 'platform' ? plat : variant === 'platformOurs' ? platOurs
    : variant === 'image' ? img(true) : variant === 'imageUnmarked' ? img(false)
    : variant === 'vstep' || variant === 'vstepWide' ? vstep('step', 38.4, 'Comment on the survey by January 4, 2027.')
    : variant === 'vstepKern' ? vstep('step', 38.4, 'Comment on the su<span style="letter-spacing:0.0166em">r</span>vey by Janua<span style="letter-spacing:0.0166em">r</span>y 4, 2027.')
    : variant === 'vstepKernOther' ? vstep('question', 38.4, 'Which age g<span style="letter-spacing:-0.0283em">r</span>oups reported voting?')
    : variant === 'vstepSize' ? vstep('step', 40, 'Comment on the survey by January 4, 2027.')
    : variant === 'vstepLines' ? vstep('step', 38.4, 'Comment on the American Community Survey and the Puerto Rico Community Survey by January 4, 2027.')
    : variant === 'vstepOther' ? vstep('question', 38.4, 'Which age groups reported voting?')
    : variant === 'feedFig' || variant === 'figNoCard' ? '<div class="sp"><p class="sp-fig sp-fig--fit" style="font-size:172px;line-height:1;margin:0;white-space:nowrap">$<span class="sp-fig-1">1</span>.38</p></div>'
    : variant === 'feedFigBig' ? '<div class="sp"><p class="sp-fig sp-fig--fit" style="font-size:250px;line-height:1;margin:0;white-space:nowrap">274</p></div>'
    : variant === 'feedFigTwo' ? '<div class="sp"><p class="sp-fig sp-fig--fit" style="font-size:172px;line-height:1;margin:0;width:300px">27 4</p></div>'
    : variant === 'feedFigOther' ? '<div class="sp"><p class="sp-what" style="font-size:172px;line-height:1;margin:0;white-space:nowrap">274</p></div>'
    : /^feed/.test(variant) ? '<p style="font-size:36px;margin:0">A card\'s words at 36 px.</p>'
    : variant === 'small' ? '<p style="font-size:12px;margin:0">Small words in the page.</p>'
    : variant === 'lowContrast' ? '<p style="font-size:17px;margin:0;color:#C9C6BF">Faint words of the page.</p>'
    : variant === 'glyphInside' ? glyph : variant === 'tracker' ? tracker : '';
  const beside = variant === 'smallOutside' ? '<p style="font-size:12px;margin:0">Small words in the page.</p>' : variant === 'glyphBeside' ? glyph : variant === 'trackerBeside' ? tracker : variant === 'platformLive' ? plat : variant === 'imageLive' ? img(true) : '';
  const second = variant === 'twoArts' ? `<div xmlns="http://www.w3.org/1999/xhtml" class="oa-app-art" aria-hidden="true" hidden style="width:${W}px;height:600px"><p style="font-size:17px;margin:0">A second page.</p></div>` : '';
  const type = variant === 'atlas' ? 'atlas-page' : /^vstep/.test(variant) ? 'video-frame' : 'web-page';
  const html = `<div class="plate-stage oa-surface-newsprint" data-specimen="s-demo-app" ${role}>`
    + `<div class="oa-app-row" data-oa-app="A90"><div class="oa-app-frame" style="${W === 1024 ? 'flex:1024 1 0;max-width:1024px' : 'max-width:none'}" data-oa-page-frame="A90 ${W}-light" data-oa-app-type="${type}" data-w="${W}" data-h="${H}"${variant === 'feed' || /^feedFig/.test(variant) ? ' data-feed-w="390"' : ''}>`
    + `<svg class="oa-app-scale" viewBox="0 0 ${W} ${H}" role="img" aria-label="${alt}" style="display:block;width:100%;height:auto">`
    + `<foreignObject x="0" y="0" width="${W}" height="${H}"><div xmlns="http://www.w3.org/1999/xhtml" class="oa-app-art"${hidden} style="width:${W}px;height:${H}px">`
    + '<div class="wa" style="container:wa/inline-size;--oa-type-title-font-size:clamp(3.5rem, 2.2464rem + 5.1429cqi, 6.875rem);background:var(--oa-color-surface);color:var(--oa-color-text-primary)">'
    + '<header><a href="#s-demo-app--main" style="font-size:17px">Home</a> <a href="#a90-1024-light-nowhere" style="font-size:17px">A link to no id</a></header><main id="s-demo-app--main">'
    + '<h1 style="font-size:var(--oa-type-title-font-size);line-height:1;margin:0">A page title</h1><h2 style="font-size:' + (W === 576 ? 26 : 32) + 'px;margin:0">A section</h2>'
    + `<p style="font-size:17px;margin:0">Words of the page.</p>${off}`
    + '<svg viewBox="0 0 240 24" width="240" height="24" style="display:block"><text x="0" y="18" style="font-size:15px;fill:currentColor">A 15 px label</text></svg>'
    + '</main><footer><p style="font-size:15px;margin:0">A footer.</p></footer></div>'
    + `</div>${second}</foreignObject></svg></div></div>${beside}</div>`;
  return new Function(`document.querySelector('.rule .why').insertAdjacentHTML('beforeend', ${JSON.stringify(html)});`);
}

// board 3, reply 8 (A3): chapter 14's "Choose a chart" as the heading plate at the end of the first chapter's head, with
// its h3 label over h4 question lines, and a group head h3 in a group block before the first rule. 'skip' sets an h5 for
// the first question line; 'looseGroupHead' puts the group head h3 in a rule's text, outside any group block.
// chat 14: a 390 px page frame whose one word takes the title token; 'noCqi' leaves the token as the guide's window computes
// it (110 px at 1440, off the phone floor), 'cqi' restates it in cqi as the web renderers do (56 px at the frame's width)
function tokenPlant(variant) {
  const restate = variant === 'cqi' ? '--oa-type-title-font-size:clamp(3.5rem, 2.2464rem + 5.1429cqi, 6.875rem);' : '';
  const html = '<div class="plate-stage oa-surface-newsprint" data-specimen="s-demo-tok" role="group" aria-label="A page frame fixture, specimen">'
    + '<div class="oa-app-row" data-oa-app="A91"><div class="oa-app-frame" style="flex:390 1 0;max-width:390px" data-oa-page-frame="A91 390-light" data-oa-app-type="social" data-w="390" data-h="200">'
    + '<svg class="oa-app-scale" viewBox="0 0 390 200" role="img" aria-label="A fixture page at 390 px with one title." style="display:block;width:100%;height:auto">'
    + '<foreignObject x="0" y="0" width="390" height="200"><div xmlns="http://www.w3.org/1999/xhtml" class="oa-app-art" inert aria-hidden="true" data-oa-picture style="width:390px;height:200px">'
    + `<div class="so" style="container:so/inline-size;${restate}background:var(--oa-color-surface);color:var(--oa-color-text-primary)"><p style="font-size:var(--oa-type-title-font-size);line-height:1;margin:0">Title</p><p style="font-size:17px;margin:0">Words.</p></div>`
    + '</div></foreignObject></svg></div></div></div>';
  return new Function(`document.querySelector('.rule .why').insertAdjacentHTML('beforeend', ${JSON.stringify(html)});`);
}
// chat 14 (DQ-4): a plate whose switch starts off, over a 1,080 px frame drawn at the column's width with one overlay word at
// 13 px of 1,080 (about 8 px on screen); 'keyed' marks the overlay as keyed, 'unkeyed' leaves it as overlays were drawn
// before the keys, 'keyedBig' sets the keyed numeral at 26 px of 1,080 inside a 300 px frame (about 17 px on screen)
function overlayPlant(variant) {
  // 'keyedOn' and 'unkeyedOn': the switch on at load, a 300 px frame drawn 600 px wide, the word at 26 px, so 52 px on
  // screen, off D2-254: a keyed numeral is left to the overlay keys test, an older overlay's word stays under typeScale
  const on = /On$/.test(variant);
  const W = variant === 'keyedBig' || on ? 300 : 1080, ls = variant === 'keyedBig' || on ? 26 : 13;
  const keyed = /^unkeyed/.test(variant) ? '' : ' data-oa-keyed';
  // chat 14b (PR-S2): an unkeyed overlay is allowed in chapters 16, 20 and 21 alone, so the allowance sits in chapter 16
  const sid = variant === 'unkeyed' ? 's-16-90-correct' : 's-demo-ov';
  const html = '<style>.oa-app-safe{display:none}.oa-app-plate:has(.oa-app-switch input:checked) .oa-app-safe{display:inline}</style>'
    + `<div class="plate-stage oa-surface-newsprint" data-specimen="${sid}" role="group" aria-label="A plate with an overlay, a fixture, specimen">`
    + `<div class="oa-app-plate" data-oa-app-switch="A92"><label class="oa-app-switch"><input type="checkbox" name="s-demo-ov-safe"${on ? ' checked' : ''}>Show the safe areas</label>`
    + `<div class="oa-app-row" data-oa-app="A92"><div class="oa-app-frame" style="${on ? 'width:600px;flex:none;' : ''}max-width:none" data-oa-page-frame="A92 ${W}-light" data-oa-app-type="social" data-w="${W}" data-h="300">`
    + `<svg class="oa-app-scale" viewBox="0 0 ${W} 300" role="img" aria-label="A fixture card with an overlay key." style="display:block;width:100%;height:auto">`
    + `<foreignObject x="0" y="0" width="${W}" height="300"><div xmlns="http://www.w3.org/1999/xhtml" class="oa-app-art" inert aria-hidden="true" data-oa-picture style="width:${W}px;height:300px"><div style="background:var(--oa-color-surface);height:300px"></div></div></foreignObject>`
    + `<g class="oa-app-safe" aria-hidden="true"><g class="oa-surface-newsprint" data-oa-theme="light"${keyed}><rect class="chip" x="16" y="16" width="${Math.round(ls * 1.48)}" height="${Math.round(ls * 1.6)}"/><text x="${16 + ls * 0.4}" y="${16 + ls * 1.12}" font-size="${ls}">1</text></g></g>`
    + '</svg></div></div></div></div>';
  return new Function(`document.querySelector('.rule .why').insertAdjacentHTML('beforeend', ${JSON.stringify(html)});`);
}
// chat 14b (PR-S2): the production review's reach plants (PR-1 to PR-7), on pageFramePlant's and overlayPlant's fixtures
function prPlant(variant) {
  const named = variant === 'imageNamed' ? (EXPORT_FILES.find((f) => /\.png$/.test(f)) || 'none.png') : variant === 'imageNamedWrong' ? '20991231_No-Such-Export-1080x1350.png' : '';
  const inner = variant === 'platSmall' ? '<div data-oa-type="platform"><p style="font-size:12px;margin:0">The platform sets these words at 12 px.</p></div>'
    : variant === 'platFaint' ? '<div data-oa-type="platform"><p style="font-size:17px;margin:0;color:#C9C6BF">Faint words the platform sets.</p></div>'
    : variant === 'platIllus' ? '<p data-oa-type="platform" style="font-size:14px;margin:0">@oathandaction <span class="so-illus" style="font-size:18px">Illustrative</span></p>'
    : variant === 'imageAny' ? '<div data-oa-image><p style="font-size:9px;margin:0">Words no export carries, at 9 px.</p></div>'
    : variant === 'imageFaint' ? '<div data-oa-image><p style="font-size:17px;margin:0;color:#C9C6BF">Faint words in a marked box.</p></div>'
    : `<div data-oa-image="${named}"><p style="font-size:9px;margin:0;color:#C9C6BF">The named file\'s words, faint at 9 px.</p></div>`;
  const W = 1024;
  const html = '<div class="plate-stage oa-surface-newsprint" data-specimen="s-demo-app" role="group" aria-label="A web page fixture, specimen">'
    + `<div class="oa-app-row" data-oa-app="A90"><div class="oa-app-frame" style="flex:1024 1 0;max-width:1024px" data-oa-page-frame="A90 ${W}-light" data-oa-app-type="social" data-w="${W}" data-h="600">`
    + `<svg class="oa-app-scale" viewBox="0 0 ${W} 600" role="img" aria-label="A fixture page at 1,024 px, on Newsprint." style="display:block;width:100%;height:auto">`
    + `<foreignObject x="0" y="0" width="${W}" height="600"><div xmlns="http://www.w3.org/1999/xhtml" class="oa-app-art" inert aria-hidden="true" data-oa-picture style="width:${W}px;height:600px">`
    + '<div style="background:var(--oa-color-surface);color:var(--oa-color-text-primary)">'
    + `<p style="font-size:17px;margin:0">Words of the page.</p>${inner}</div></div></foreignObject></svg></div></div></div>`;
  return new Function(`document.querySelector('.rule .why').insertAdjacentHTML('beforeend', ${JSON.stringify(html)});`);
}
function prOverlay(variant) {
  const on = variant === 'keyedWord';
  const W = on ? 300 : 1080, ls = on ? 26 : 13;
  const keyed = on ? ' data-oa-keyed' : '';
  const word = on ? 'Profile crop' : 'Crop';
  const html = '<style>.oa-app-safe{display:none}.oa-app-plate:has(.oa-app-switch input:checked) .oa-app-safe{display:inline}</style>'
    + '<div class="plate-stage oa-surface-newsprint" data-specimen="s-23-99-correct" role="group" aria-label="A plate with an overlay, a fixture, specimen">'
    + `<div class="oa-app-plate" data-oa-app-switch="A92"><label class="oa-app-switch"><input type="checkbox" name="s-23-99-safe"${on ? ' checked' : ''}>Show the safe areas</label>`
    + `<div class="oa-app-row" data-oa-app="A92"><div class="oa-app-frame" style="${on ? 'width:600px;flex:none;' : ''}max-width:none" data-oa-page-frame="A92 ${W}-light" data-oa-app-type="social" data-w="${W}" data-h="300">`
    + `<svg class="oa-app-scale" viewBox="0 0 ${W} 300" role="img" aria-label="A fixture card with an overlay." style="display:block;width:100%;height:auto">`
    + `<foreignObject x="0" y="0" width="${W}" height="300"><div xmlns="http://www.w3.org/1999/xhtml" class="oa-app-art" inert aria-hidden="true" data-oa-picture style="width:${W}px;height:300px"><div style="background:var(--oa-color-surface);height:300px"></div></div></foreignObject>`
    + `<g class="oa-app-safe" aria-hidden="true"><g class="oa-surface-newsprint" data-oa-theme="light"${keyed}><text x="20" y="${20 + ls}" font-size="${ls}">${word}</text></g></g>`
    + '</svg></div></div></div></div>';
  return new Function(`document.querySelector('.rule .why').insertAdjacentHTML('beforeend', ${JSON.stringify(html)});`);
}
// chat 14b (PR-S2, DQ-6): a page frame (A93) whose page draws a three-step tracker, named by the alt given
function frameTrackerPlant(alt) {
  const tracker = '<svg class="sx-mk" width="96" height="30" viewBox="0 0 96 30" aria-hidden="true" focusable="false"><g data-icon="S-done" data-icon-family="status"><circle cx="13" cy="15" r="13" fill="currentColor"/></g><g data-icon="S-now" data-icon-family="status"><circle cx="48" cy="15" r="11.5" fill="none" stroke="currentColor" stroke-width="3"/></g><g data-icon="S-not-yet" data-icon-family="status"><circle cx="83" cy="15" r="12" fill="none" stroke="currentColor" stroke-width="1.5"/></g></svg>';
  const html = '<div class="plate-stage oa-surface-newsprint" data-specimen="s-demo-tr" role="group" aria-label="A page frame with a tracker, a fixture, specimen">'
    + '<div class="oa-app-row" data-oa-app="A93"><div class="oa-app-frame" style="flex:1024 1 0;max-width:1024px" data-oa-page-frame="A93 1024-light" data-oa-app-type="web-page" data-w="1024" data-h="300">'
    + `<svg class="oa-app-scale" viewBox="0 0 1024 300" role="img" aria-label="${alt}" style="display:block;width:100%;height:auto">`
    + '<foreignObject x="0" y="0" width="1024" height="300"><div xmlns="http://www.w3.org/1999/xhtml" class="oa-app-art" inert aria-hidden="true" data-oa-picture style="width:1024px;height:300px">'
    + `<div style="background:var(--oa-color-surface);color:var(--oa-color-text-primary)"><p style="font-size:17px;margin:0">A bill.</p>${tracker}</div></div></foreignObject></svg></div></div></div>`;
  return new Function(`document.querySelector('.rule .why').insertAdjacentHTML('beforeend', ${JSON.stringify(html)});`);
}
// Apply 3b, stage 3 (B26): a page frame (A94) whose page sets one line in the title style, with the kit's span after r as given
function frameKernPlant(span) {
  const html = '<div class="plate-stage oa-surface-newsprint" data-specimen="s-demo-kern" role="group" aria-label="A page frame with a headline, a fixture, specimen">'
    + '<div class="oa-app-row" data-oa-app="A94"><div class="oa-app-frame" style="flex:1024 1 0;max-width:1024px" data-oa-page-frame="A94 1024-light" data-oa-app-type="web-page" data-w="1024" data-h="300">'
    + '<svg class="oa-app-scale" viewBox="0 0 1024 300" role="img" aria-label="A fixture page whose headline reads Open hours." style="display:block;width:100%;height:auto">'
    + '<foreignObject x="0" y="0" width="1024" height="300"><div xmlns="http://www.w3.org/1999/xhtml" class="oa-app-art" inert aria-hidden="true" data-oa-picture style="width:1024px;height:300px">'
    + `<div style="background:var(--oa-color-surface);color:var(--oa-color-text-primary)"><p style="margin:0;font:800 56px/1 var(--oa-type-title-font-family);letter-spacing:-0.03em">Open hou${span}.</p></div></div></foreignObject></svg></div></div></div>`;
  return new Function(`document.querySelector('.rule .why').insertAdjacentHTML('beforeend', ${JSON.stringify(html)});`);
}
// chat 14b (PR-S2, DQ-6): a live tracker of one done and two never-happened marks; said() reads an aside between commas
function asidePlant(both) {
  const words = both ? 'Step 1, the bill filed, done. Steps 2 and 3, the hearing and the committee vote, never happened.' : 'Step 1, the bill filed, done. Step 2, the hearing, never happened.';
  const ring = (cx) => `<g data-icon="S-never-happened" data-icon-family="status"><circle cx="${cx}" cy="15" r="12" fill="none" stroke="currentColor" stroke-width="1.5" stroke-dasharray="3 3"/></g>`;
  const html = `<div data-specimen="s-demo-live" role="group" aria-label="A bill"><p>A bill. <span class="vh">${words}</span></p>`
    + '<svg class="sx-mk" width="96" height="30" viewBox="0 0 96 30" aria-hidden="true" focusable="false"><g data-icon="S-done" data-icon-family="status"><circle cx="13" cy="15" r="13" fill="currentColor"/></g>'
    + ring(48) + ring(83) + '</svg></div>';
  return new Function(`document.querySelector('.rule .why').insertAdjacentHTML('beforeend', ${JSON.stringify(html)});`);
}
function headingPlant(variant) {
  const q = variant === 'skip' ? 'h5' : 'h4';
  const plate = '<figure class="plate plate--extra" id="fig-s-14-selection-guide"><div class="plate-head"><h3 class="plate-label"><span class="plate-label-t">Choose a chart</span></h3></div>'
    + '<div class="plate-scroll"><div class="plate-stage" data-specimen="s-14-selection-guide" data-red="specimen" role="group" aria-label="Choose a chart, interactive specimen">'
    + `<ol role="list"><li><${q} class="sg-qt" id="s-14-sg-q-2">Comparison: which is bigger, and how do they rank?</${q}></li></ol>`
    + '<div class="sg-full"><h4 class="sg-qt" id="s-14-sg-full-t">Three charts in full</h4></div></div></div></figure>';
  const head = '<h3 class="rg-head"><span class="rg-n"><span class="rg-w">Group</span> 9</span> <span class="rg-t">A group head, a plant</span></h3>';
  const group = variant === 'looseGroupHead' ? '' : `<div class="rule-group" id="group-plant-9" data-group="9">${head}</div>`;
  return new Function(`document.querySelector('.chapter .ch-head').insertAdjacentHTML('beforeend', ${JSON.stringify(plate)});`
    + `document.querySelector('.chapter .rule').insertAdjacentHTML('beforebegin', ${JSON.stringify(group)});`
    + (variant === 'looseGroupHead' ? `document.querySelector('.rule .why').insertAdjacentHTML('afterbegin', ${JSON.stringify(head)});` : ''));
}

// the palette plate's plants: one step of sequential Verdigris in its table and on each ground, from tokens.json
function psPlant(variant) {
  const t = JSON.parse(fs.readFileSync(TOKENS_JSON, 'utf8'));
  const hex = (p) => { let n = t; for (const k of p.split('.')) n = n[k]; const v = n.$value; return typeof v === 'string' && v.startsWith('{') ? hex(v.slice(1, -1)) : v.hex.toUpperCase(); };
  const ver = variant === 'version' ? '0.0.0' : t.$extensions['org.oathandaction'].version;
  const nw = hex('oa.chart.color.sequential.fill.step1.onNewsprint'), ch = hex('oa.chart.color.sequential.fill.step1.onCharcoal');
  const printedCh = variant === 'off' ? nw : ch;
  const sw = (g) => `<svg class="ps-sw" width="40" height="28" aria-hidden="true"><rect class="oac-f-seq-1" width="40" height="28" style="fill:var(--oa-chart-color-sequential-fill-step1-on-${g})"/></svg>`;
  const html = `<div data-specimen="s-14-palette-spec"><p class="ps-rel">Tokens ${ver}. A plant.</p><div class="ps-pal"><table class="ps-t"><tbody><tr>`
    + `<th scope="row">${sw('newsprint')}Step 1</th><td>a token</td><td><span class="ps-v">&#35;${nw.slice(1)}</span></td><td><span class="ps-v">&#35;${printedCh.slice(1)}</span></td><td>paper</td></tr></tbody></table>`
    + `<div class="ps-g oa-surface-newsprint"><ol class="ps-sws"><li>${sw('newsprint')}</li></ol></div><div class="ps-g oa-surface-charcoal"><ol class="ps-sws"><li>${sw('charcoal')}</li></ol></div></div></div>`;
  return new Function(`document.querySelector('.rule .why').insertAdjacentHTML('beforeend', ${JSON.stringify(html)});`);
}

async function selfTest() {
  const outDir = fs.mkdtempSync(path.join(process.env.TMPDIR || os.tmpdir(), 'oa-guide-check-'));
  const page = path.join(outDir, 'Guide-Check-Demo.html');
  // chat 14b: OA_BUILD_LOCK names a lock file the demo build waits on (flock), as every page build in a shared session does
  const demo = ['-I', path.join(__dirname, 'guide_build.py'), '--demo', '--quiet', '--out', page,
    '--chapters', path.join(outDir, 'no-chapters'), '--specimens', path.join(outDir, 'no-specimens')];
  if (process.env.OA_BUILD_LOCK) execFileSync('flock', [process.env.OA_BUILD_LOCK, 'python3', ...demo]);
  else execFileSync('python3', demo);
  const browser = withAid(await chromium.launch());
  const result = { checked: new Date().toISOString(), page: 'demo build (guide_build.py --demo), in a temporary folder', axe: AXE ? 'found' : 'not found', clean: null, plants: [] };
  // the clean demo: no structural, text, red or writing failure, and the exempt failure plate's 12 px gray text is skipped
  const clean = await checkPage(browser, page, [1440, 390], { skipFocus: false, hiDpi: [[1440, 2], [390, 3]] });
  result.clean_keys = clean.keys; result.clean_motion = clean.motion;
  result.clean = { pass: clean.pass, failures: clean.failures.map((f) => f.msg), exemptions: clean.runs[0].specimens.exemptions, skippedTexts: clean.runs[0].text.skipped };
  // OA_PLANTS (a regular expression on the plants' words) runs some plants alone, while working; a self-test of record runs all
  const only = process.env.OA_PLANTS ? new RegExp(process.env.OA_PLANTS) : null;
  if (only) result.only = process.env.OA_PLANTS;
  for (const p of PLANTS.filter((q) => !only || only.test(q.fault))) {
    const r = await checkPage(browser, page, p.widths || [1440], { mutate: p.js, skipAxe: true, skipFocus: !p.focus, plant: true, hiDpi: p.hiDpi || [],
      keys: p.key === 'keyPath', motion: p.key === 'motionPlay', redPrussian: p.key === 'redTouchesPrussian', fontsLocal: p.key === 'fontsLocal', start: /^start/.test(p.key) });
    const caught = r.failures.filter((f) => f.key === p.key);
    const others = r.failures.filter((f) => f.key !== p.key).map((f) => f.key);
    // a plant with expect: false proves an allowance: the test must stay quiet. verify, where given, reads the run
    // itself, for example that the shell offered or withheld a switch.
    const expect = p.expect !== false;
    const verified = p.verify ? !!p.verify(r) : true;
    result.plants.push({ test: p.key, fault: p.fault, expect: expect ? 'caught' : 'not flagged', caught: caught.length > 0, verified, ok: (caught.length > 0) === expect && verified,
      message: caught[0] ? caught[0].msg : null, alsoFlagged: [...new Set(others)] });
  }
  await browser.close();
  result.pass = result.clean.pass && result.plants.every((p) => p.ok);
  const ri = process.argv.indexOf('--results');
  // Gate 2: the stage A folder keeps version 7's record; the self-test's results now sit beside the preview
  const outPath = ri > 0 && process.argv[ri + 1] ? path.resolve(process.argv[ri + 1]) : path.join(ROOT, 'work/boards/phase-2/gate-2/20261111_Guide-Check-Plant-Results.json');
  fs.mkdirSync(path.dirname(outPath), { recursive: true });
  fs.writeFileSync(outPath, JSON.stringify(result, null, 1));
  const faults = result.plants.filter((p) => p.expect === 'caught'), allow = result.plants.filter((p) => p.expect !== 'caught');
  console.log(`${result.pass ? 'PASS' : 'FAIL'} self-test: clean demo ${result.clean.pass ? 'passes' : 'FAILS'}; ${faults.filter((p) => p.ok).length} of ${faults.length} planted faults caught`
    + (allow.length ? `; ${allow.filter((p) => p.ok).length} of ${allow.length} allowed cases left alone` : ''));
  if (!result.clean.pass) result.clean.failures.forEach((f) => console.log('  clean: ' + f));
  for (const p of result.plants) console.log(`  ${p.ok ? (p.expect === 'caught' ? 'caught' : 'quiet ') : (p.expect === 'caught' ? 'MISSED' : 'FLAGGED')}  ${p.test.padEnd(17)} ${p.fault}${p.alsoFlagged.length ? '  (also: ' + p.alsoFlagged.join(', ') + ')' : ''}`);
  console.log('  results: ' + outPath);
  fs.rmSync(outDir, { recursive: true, force: true });
  process.exit(result.pass ? 0 : 1);
}

// ------------------------------------------------------------------------------------------------ main
(async () => {
  if (process.argv.includes('--self-test')) return selfTest();
  const arg = process.argv.slice(2).find((x, i, all) => !x.startsWith('--') && all[i - 1] !== '--results');
  const file = arg ? path.resolve(arg) : '';
  if (!file || !fs.existsSync(file)) { console.error('usage: node guide_check.js <page.html> [--quick] [--no-captures] | --self-test'); process.exit(2); }
  const widths = process.argv.includes('--quick') ? [1440, 390] : [1440, 1024, 390, 360];
  const browser = withAid(await chromium.launch());
  const report = await checkPage(browser, file, widths, { captures: !process.argv.includes('--no-captures'), hiDpi: [[1440, 2], [390, 3]] });
  await browser.close();
  const outPath = path.join(path.dirname(file), `${path.basename(file, '.html')}-Guide-Check-Results.json`);
  fs.writeFileSync(outPath, JSON.stringify(report, null, 1));
  const r0 = report.runs[0];
  console.log(`${report.pass ? 'PASS' : 'FAIL'} ${report.file}: ${widths.length} widths, ${r0.structure.rules} rules, ${r0.specimens.stages} specimens, ${r0.anchors.links} same-page links, ${report.failures.length} failures`);
  if (r0.specimens.exemptions.length) console.log(`  exemptions: ${r0.specimens.exemptions.map((x) => x.specimen + ' (' + x.skips + ')').join(', ')}`);
  console.log(`  fitSwitch: ${report.runs.map((r) => `${r.width} at 1x ${r.fitSwitch.pairs} switches, fit shown in ${r.fitSwitch.fitShown}`).join('; ')}; `
    + `${report.hiDpi.map((h) => `${h.width} at ${h.dpr}x ${h.pairs} switches (${h.pairs48} at 48 px), master shown in ${h.masterShown}, lines ${Object.entries(h.lines || {}).map(([k, n]) => `${k} in ${n}`).join(', ') || 'none read'}`).join('; ')}`);
  console.log(`  oneDrawing: ${report.runs.map((r) => `${r.width} at 1x ${r.oneDrawing.shown.map((x) => x.shown).join(' | ')}${r.oneDrawingPrint ? ' (print: ' + r.oneDrawingPrint.shown.map((x) => x.shown).join(' | ') + ')' : ''}`).join('; ')}; `
    + `${report.hiDpi.map((h) => `${h.width} at ${h.dpr}x ${h.oneDrawing.shown.map((x) => x.shown).join(' | ')}`).join('; ')}`);
  console.log(`  afterR: ${report.runs.map((r) => `${r.width} px ${r.afterR.spans} r spans and ${r.afterR.capitals} letters wrapped before r; ${r.afterR.lines} runs of the three styles still hold an r, none before a letter`
    + `${r.afterR.off ? ', ' + r.afterR.off + ' neutral at this width' : ''}, ${r.afterR.kit} kit spans in frames, ${r.afterR.exempt.length} exempt run(s), ${r.afterR.left.length} word(s) left for a kerning`
    + `${r.afterR.read ? ', ' + r.afterR.readers.length + ' own lines read for name, copy and find' : ''}`).join('; ')}`);
  if (report.keys) console.log(`  keyPath: ${report.keys.withKeys} of ${report.keys.sets} code sets and ${report.keys.specimens || 0} specimen stages with keys files, ${report.keys.paths} paths, ${report.keys.walks} walks and ${report.keys.steps} steps at ${report.keys.widths.join(' and ')} px`
    + (report.keys.missing.length ? `; no keys file: ${report.keys.missing.join(', ')}` : ''));
  if (report.motion) console.log(`  motion: ${report.motion.players} moving specimen(s), ${report.motion.reduced.filter((x) => x.finalAtOnce).length} showing the final frame at once under reduced motion; ${report.motion.failurePlates} on failure plates left alone`);
  if (report.redPrussian) console.log(`  redTouchesPrussian: ${report.redPrussian.stages} stages at 1440 px, ${report.redPrussian.captured} captured, ${report.redPrussian.exempt} exempt; Send pressed in ${report.redPrussian.sends} of ${report.redPrussian.forms} form(s)`);
  if (report.fontsLocal) console.log(`  fontsLocal: ${report.fontsLocal.map((f) => `${f.width} px ${f.dataRules} of ${f.rules} @font-face rules from data URLs, ${f.loads.filter((l) => l.faces && l.loaded === l.faces).length} of ${f.loads.length} faces loaded with the network shut, ${f.blocked} request(s) blocked`).join('; ')}`);
  if (report.start && report.start.length) console.log(`  start: ${report.start.map((x) => `${x.width} px ${x.links} links, ${x.focusStops} of ${x.controls} stops in order, ${x.opened} of ${x.steps} steps opened and ${x.returned} returned`).join('; ')}`);
  const tt = report.runs[0].tokenTable;
  if (tt) console.log(`  tokenTable: ${tt.rows} rows, ${tt.swatches} swatches, version ${tt.version}; tokens.json ${tt.file ? tt.file.count + ', ' + tt.file.version : 'unread'}`);
  const sg = report.runs[0].selectionGuide, ps = report.runs[0].paletteSpec;
  if (sg) console.log(`  selectionGuide: ${sg.links} form links, ${sg.road || 0} road links, ${sg.skips} skip links, ${sg.questions} questions, ${sg.symbols} symbols for ${sg.pictures} pictures`);
  if (ps) console.log(`  paletteSpec: ${ps.swatches} swatches read against their printed values, tokens ${ps.version}`);
  for (const f of report.failures) console.log('  - ' + f.msg);
  console.log('  results: ' + path.relative(ROOT, outPath));
  process.exit(report.pass ? 0 : 1);
})();
