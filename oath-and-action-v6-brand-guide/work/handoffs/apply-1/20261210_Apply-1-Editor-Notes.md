# Apply 1: the editor's notes

Oath & Action Brand Guide, Edition 06. December 10, 2026. Written by ED, the editor, for the main session and the other owners of Apply 1. Started at 02:00 UTC by the clock.

How to read "Words for": each entry gives the finding, the place, and the exact words to type, in quotation marks or a code block. "As the finding gives it" means the finding's words pass chapter 02 and the guide's own terms, and you type them as `fe_find.py` prints them. Where I changed a word, the entry says what changed and why. Typographic quotes and apostrophes are part of the words.

## Status

Hand-over lines, each with its time from the clock.

- `work/build/guide/front/where-to-start.json`: done, ES's now, 02:07 UTC (written before the 02:05 clock read; the line was typed at 02:07). It holds four routes, so the build stops on it until `START_ROUTES` in `guide_build.py` gains `writer` (see "Words for ES", item 3).
- `work/build/guide/front/edition.json`: done, ES's now, 02:07 UTC. Two new fields, `cover_purpose` and `commitment_row`; the build ignores a field it does not read, so nothing changes until the template reads them.
- Words for ES: first set written, 02:07 UTC.
- Words for EC: first set written, 02:07 UTC. Entries marked "waits on AL" or "waits on RL" may change by a word once that ruling or fact is in.
- `work/build/scripts/phase-2/stage_a_systems_ch05.py`: done, ES's now, 02:09 UTC. One change, FE2-14: the drawn title of `s-05-5-correct` and `s-05-5-failure` joins "September" to "2026" with a no-break space (`shown`, in `bar_chart`), and the alt keeps the plain space. Written and parsed, not run: the systems chain is ES's to run once.
- `work/build/scripts/phase-3/phase3_ch13_build.py`: done, EC's now, 02:11 UTC. Four changes, run under the lock and measured: FE3-20 (the opener's caption), FE11-07 (both plates of Rule 13.8, fact F1 confirmed), B11 (Rule 13.8's row "First label in a piece") and B17 (the two headings of Rule 13.11's plate, its alt and the Direction row's example). The run rewrote `13-evidence.json`, `manifest-evidence.json`, `s-13-8-correct.html`, `s-13-8-failure.html` and `s-13-11-correct.html`, and a word diff shows only the named words. EC: FE2-15 is yours in this file now. If one of the 34 short descriptions falls on a chapter 13 plate, I will give you its sentence under "Words for EC".
- `work/build/scripts/phase-4/phase4_ch23_build.py`: done, EC's now, 02:13 UTC. Three changes, run under the lock and measured: FE7-17 (Rule 23.13's Landscape row), FE13-04 (Rule 23.12's second builders line, fact F9 confirmed) and FE13-17's legend line (`_LI_POSTS` is one line that names both widths). The run rewrote `23-social-and-video.json` alone. **For EC, on FE13-17:** the legend line is one of the words the kit reads through `--page-words` (`PAGES['A33']` and `PAGES['A37']`, `legend_lines`), and the kit writes it into the plates `a33.json` and `a37.json`. Until the kit draws those two again the page prints the old two lines, and this build says "rebuild A33" and "rebuild A37". I compared `--page-words all` before and after: those two lists are the only difference, and the kit's own note says a legend line reaches the guide's frame alone and no export. Please prove that at the close. FE4-15 changed nothing in this file: the label cues stay, and the caption file already holds the sentence the storyboard now takes.
- `guide_editor_ch01.py` and `guide_editor_ch02.py`: first run done at 02:21 UTC, under the lock, with `stage_b_identity_ch01.py` after it. I keep both files: chapter 02 still owes FE4-06 (waits on fact F10 and DD's spec), FE4-13 (waits on DD's spec) and the row for 3.1.2 (waits on AL's ruling for B14).
- `work/handoffs/phase-2/20261106_Voice-Writing-Rules.md`: H03's sentence, H12's three sentences and the eleventh question added at 02:21 UTC, with a dated section that says so.
- `stage_a_identity_chapters.py` and `stage_a_identity_s03.py`: done at 02:23 UTC. The identity chain (`stage_a_identity_build.py`) ran under the lock and I put back the five files D4-222 names from copies taken before the run; each equals its committed bytes again. **For EC:** the same chain builds your two alts (`stage_a_identity_s08.py` for `s-08-3-correct`, `stage_b_identity_ch12.py` for `s-12-signature-correct`). Neither file was changed when I ran it. When you run it, copy `s-04-1-correct.html`, `s-09-3-correct.html`, `s-09-3-failure.html`, `s-17-hinge-failure.html` and `work/boards/phase-2/stage-a/proofs/20261110_Letterhead-Proof.html` first and put them back after, as D4-222 did; the run re-encodes their pictures and grows them by 72 to 10,108 bytes.
- The main session's message on the ten facts, answered at 02:27 UTC: F2 and F7 were already printed in the research lead's words (chapters 01 and 02, first run); "Words for EC", entry 22, now holds F8's Windows step; F10 shapes the new plate's rows (each line with the place it stands, line 6 under Rule 01.22, line 5 on our carousel); F4's part (c) is left for Apply 2.
- `work/build/scripts/phase-2/stage_a_systems_ch06.py`: done, ES's now, 02:36 UTC. FE2-12 (the opener's three labels, its two gray lines and its display sample, with `white-space:nowrap` on the labels as DD's Spec 9 gives it) and B37's font words (Rule 06.10's first sentence and builders line, and Rule 06.1's Source row and builders line). Written and parsed, not run: the systems chain is ES's to run once, after the shapes are in chapter 05. The chain should rewrite `06-type.json` and `s-06-opener.html` for my part, and the measures file's render date.
- Chapters 10, 14, 15, 16, 17, 18, 22 and 24's words: each built under the lock and measured between 02:24 and 02:35 UTC (see "Measures"). `phase4_ch24_build.py` is EC's and was unchanged each time I ran it; my words module now holds the six labels of Rule 24.1's drawing as `R['24.1']['labels']`.
- `guide_editor_ch02.py`: all of chapter 02 is in at 02:36 UTC: the row for 3.1.2 (R8), the new plate `s-02-holds` (fact F10, Spec 7 a) and the opener's pair (Spec 7 b). `guide_editor_ch01.py`: the deck as the main session ruled it. Both files are finished unless a review sends them back.

## Words for ES

1. **The cover's sentence (FE1-11 with FE12-11).** As the finding gives it. It sits in `edition.json` as `cover_purpose`, and replaces the `p.cover-purpose` words in the template:
   "Oath & Action is a nonpartisan publication and a set of tools for people in every state who live under public rules they rarely get to read. This guide holds the rules for everything we publish, for the staff, partners, designers and developers who make it."
   The first sentence is chapter 01's own first sentence, word for word (checked against the base page).
2. **The colophon row (FE13-01, B15).** As FE13-01 gives it, above "Approval". It sits in `edition.json` as `commitment_row`:
   - Label (`dt`): "Editorial commitment"
   - Words (`dd`): "“Clarity is our duty. Action is our promise.” Our staff answer to this standard."
   The locked line is exact. The second sentence takes its words from the Role cell of the brand lines table in chapter 02, "Editorial commitment: the standard our staff answer to". FE1-16's wording of the same row is not used.
3. **Where to start (FE1-18, DR-472, FE13-11).** The file is written. What it holds:
   - The newcomer's seven steps in FE1-18's order, with no word changed in the first six: what we do, the label above a headline, the evidence grade, the word Illustrative, the tracker's six steps, "Our position", and last the one step.
   - The last step in DR-472's words, word for word: "Every article, newsletter, report, video and social series ends on one step you can take and says how to take it. A single card ends on its source line and a link."
   - A fourth route, id `writer`, label "Writing a piece", with FE13-11's lede and seven steps. One word differs from the finding: step 1 reads "Run the eleven questions in “Before you publish” on your draft.", since B12 gives the checklist an eleventh question in this same chat (FE3-10). Each of its seven anchors is on the base page today.
   - For the template: `START_ROUTES` gains `writer`. I would print it fourth, after `builder`, so the three approved routes keep their places; the file lists it last. If DD's drawing wants another order, the order lives in `START_ROUTES` and the file needs no change.
4. **The search (FE6-04, B33).** As the finding gives it, with two small additions, so the field follows Rule 18.15's own words.
   - Label: "Find a rule"
   - Hint under the label: "Type a word, a rule number or a token name."
   - Status line, some matches: "12 rules match “focus”." (the count and the typed words change; the quotation marks are typographic)
   - Status line, one match: "1 rule matches “focus ring”."
   - Status line, none: "No rule matches “focus rng”. Check the spelling or try one word."
   - With the field empty the status line is empty, as Rule 18.15's own code set leaves it on load.
   - The clear control's name, where there is one: "Clear the search" (Rule 18.15's own name for it).
   - A name for the list of results, for a screen reader, if AL's ruling asks for one: "Rules that match".
   - Each result prints the rule's number and title as the page prints them, such as "Rule 18.15 Search with a labeled field and one status line.", under its chapter's number and title, such as "18 Components and interaction".
5. **The size switch (FE10-15, FE13-09).** As the finding gives it: legend "Size of this specimen", choices "True size" and "Fit to window". No word changes.
6. **The skip link before a long specimen (FE10-21).** As the finding gives it: "Skip this specimen".
7. **Rule 05.7's three shapes.** No words change. When the shapes become drawn marks, each keeps the word beside it that the plate prints today, and the shape stays hidden from a screen reader as the check mark is.

## Words for EC

### Chapter 26 (`stage_c_ch26_build.py`, `token_table_build.py`)

1. **FE6-28, Rule 26.4's fifth row.** As the finding gives it. Label: "The ask on Newsprint". Value:
   "`--oa-component-button-ask-fill`, `-label` and `-keyline` with `--oa-type-ask`. White on Pillar Red measures 4.17 to 1 at 19 px bold, inside a 1 px keyline. Hover underlines the word at `--oa-border-width-underline-hover` and keeps the fill (Rule 18.1). Focus draws `--oa-color-focus-ring` at `--oa-border-width-focus-ring`, set `--oa-border-focus-offset` away."
   All eight token names are in `tokens.css` today, and 4.17 to 1 at 19 px bold is chapter 18's own measure. Rule 26.4's title and first sentence keep "four", since the row is a specification and the four worked examples stay four.
2. **FE6-28, Rule 26.3's State row.** Change "(chapter 17)" to "(Rules 17.9 and 18.1)". The rest of the row stands.
3. **FE6-29, the line under the token search.** As the finding gives it: "Try caption, ask, focus, hover or group 2." Please check that each of the five returns rows before it prints, and tell me any that returns none.
4. **FE4-17, the opener sentence.** As the finding gives it: "Choose a token, a named value for a color, size, space or speed, step by step from its surface, and call it by name."
5. **FE6-25.** No words of mine; the rerun prints the version and its note.
6. **B37, the sentence above the table (FE6-24).** One repair. The finding's "the name without its last part" becomes the chapter's own definition from Rule 26.3's Short name row, "the CSS name without its surface":
   "In your CSS write a color's short name, the CSS name without its surface. For `--oa-color-text-secondary-on-charcoal`, write `--oa-color-text-secondary` inside `.oa-surface-charcoal` (Rule 26.3)."
7. **B37, Rule 26.7's last sentence of rule text.** Today: "Copy puts the CSS name on your clipboard." It must agree with the new Copy row: "Copy puts on your clipboard the name to write in your CSS: the short name where a token names a surface, and the CSS name for every other token."
8. **B37, Rule 26.7's Copy row.** The finding's words, joined to the half of today's row that still holds: "The short name, where a token names a surface, and the CSS name for every other token, with a line that says what was copied, or what to do when the browser refuses"
9. **B37, the status line after Copy.** Two forms, since the theme sets only two of the four grounds (Rule 26.3: Newsprint in the light theme and Charcoal in the dark one).
   - A token on Newsprint or Charcoal: "Copied --oa-color-text-secondary. Set .oa-surface-charcoal on the block, or let the dark theme set the ground." For Newsprint: ".oa-surface-newsprint" and "the light theme".
   - A token on White or Prussian: "Copied --oa-color-text-secondary. Set .oa-surface-prussian on the block."
   - A token that names no surface keeps today's line: "Copied --oa-space-200."
   The finding's one form, "or let the theme set the ground", would tell a builder that a theme can set Prussian or White, and no theme does. The Copy button's hidden name should name what lands on the clipboard, as Rule 18.13 asks: "Copy --oa-color-text-secondary".
10. **B37, the opener's answer line and alt (FE6-26).**
    - Answer line on load, as the finding gives it: "The token: --oa-color-text-secondary inside .oa-surface-charcoal, Dim Newsprint, 7.26 to 1"
    - The same line as a pattern for any choice: "The token: {short name} inside {surface class}, {color's name}, {ratio} to 1", with the swatch beside the color's name.
    - Alt, or the plate's hidden description if it becomes a control: "The five steps that choose a token, for a caption on a Charcoal panel, in order: surface, Charcoal; role, text; emphasis, secondary; state, none; component, none. They lead to --oa-color-text-secondary inside .oa-surface-charcoal, which is Dim Newsprint at 7.26 to 1."
    - The five labels: "1 Surface", "2 Role", "3 Emphasis", "4 State", "5 Component", as the plate prints them today. The empty choice in steps 4 and 5 reads "None", as today.
    - The plate's head, if it needs one line for the live form: "Five steps to a token. Change a step to see the token it leads to."
    - Where no token exists, one repair. The finding's "ask the editor for a token (Rule 26.2)" cites a rule that never says to ask anyone; Rule 26.2 sets five conditions. "No token holds this choice. Change a step, or read the five conditions a new token must meet (Rule 26.2)."
    - The Copy button's hidden name: "Copy --oa-color-text-secondary", changing with the answer.
11. **B37, Rule 26.5's Fonts row (FE6-27).** One repair: "the package" becomes "the asset package", the guide's own name for it (chapter 26's introduction and chapter 27).
    "Inter 400, 600 and 700, Inter Tight 800 and Lora Italic 400 and 500, served from your own site as the asset package’s WOFF2 files, under the SIL Open Font License 1.1 (Rule 06.10). The package’s files carry the arrows our pillar line needs."
    Three other places in Rule 26.5 then need to agree, and I give words for each:
    - Rule text, first sentence. Today: "Link the brand's fonts and tokens.css before your own styles, then give the body one rule". New: "Declare the brand's fonts from the asset package's own files and link tokens.css before your own styles, then give the body one rule".
    - Why it works, second sentence. Today: "pasting its code into a page that holds the fonts, tokens.css and this body rule". It stands.
    - The correct plate's alt (line 419 of the generator) names "Google Fonts"; it should name what the new head holds: "the font rules that read the asset package's WOFF2 files".
    - The "Order in the head" row stands: "the fonts" is still true.
    Rule 06.10's row in chapter 06 is mine and will say the same (see "Routine calls").

### Chapter 11 (`apply_systems_ch11.py`, `apply_systems_ch11_ui.py`, `stage_a_identity_s08.py`, `stage_b_identity_ch12.py`)

12. **FE13-16 (b), Rule 11.11.** One repair. Today the sentence ends "with “without a trial” where the court decided on the record alone." The finding's words would say "trial" twice in six words. Type: "with “without a trial” where the court decided from the written filings alone."
13. **FE13-07 (2), `s-08-3-correct`'s alt.** The finding's sentence replaces the sentence of shapes: "A bill in a tracker list at true size on a 358 pixel phone column: Bill S.99002, School bus contracts, with six numbered steps on a line. Steps 1 to 3 done; step 4, First chamber, now; steps 5 and 6 not yet. Under them: Step 4 of 6: First chamber. The committee sent it on, and the Senate votes next. No lockmark sits in the row. Illustrative."
14. **FE13-07 under AL's ruling R6, which replaces my first words for parts (3) and (4).** The six tracker plates become readable, each tracker's steps go in a hidden list in Rule 18.20's form, and each plate's long alt becomes one sentence in R7's form. So no alt gains a title or a key, and no card's words change places: the list after the drawing gives the order. The six sentences are in my table of short descriptions, rows `s-11-1-correct` and `s-11-8-correct` to `s-11-12-correct`.
15. **FE13-07, the words inside each hidden list,** as R6 sets them: "Step 1, Early notice: never happened." The state words are chapter 11's own six, in lower case: done, now, you can take part now, not yet, never happened, stopped. The list's name: "Steps of Rule 99002", "Steps of Bill H.99003", "Steps of Request 99001", "Steps of Measure 99010", "Steps of Case 99014", each as its card names the record. In "What the marks mean", the hidden words after each state are the ones `alt_key()` uses today: ", a filled circle", ", a heavy ring", ", a fine ring", ", a filled square", and the rest as that function gives them.
16. **FE13-07 (2), `s-12-signature-correct`'s alt, whole,** with the step states in chapter 11's words where it said "with the fourth current". Please check the six states against the still as your file draws it before it prints: "Two Illustrative pieces. At true size, a report’s running head on White: the L8 monogram, O & A with a red ampersand, 48 pixels wide and opaque, then Report 3, How state committees record their votes, and the page number 7. Then the top right quarter of a still from an explainer video, a 1,920 by 1,080 pixel frame on Charcoal shown at half size: a bill’s six numbered steps, steps 1 to 3 done, step 4 now and steps 5 and 6 not yet, the words Step 4 of 6: First chamber, a dashed line where the graphics-safe area starts, 54 pixels from the top and 96 from the right edge, and above that line L8 in Newsprint with its red ampersand, 96 pixels wide, 24 pixels in from the right edge and 18 from the top."
17. **FE13-19.** No words.

### Chapter 19 (`stage_c_ch19_build.py` and its results file)

Rewritten at 02:34 UTC with AL's rulings R8 to R10 and the research lead's F8 in. These entries replace my first set.

18. **FE10-03, the results plate.** As the finding gives it, with every figure as your December 9 files and your veraPDF run give it. Your run confirms the finding's sentence. The three sentences:
    - Opening: "The guide’s own results, December 9, 2026. The preview for approval, 20261209_Guide-Preview-V21.html, 15,400,150 bytes: chapters 01 to 26 with the front pages, 466 rules and 946 specimens, checked in Chromium at 1440, 1024, 390 and 360 px." Print 946 only if the December 9 file gives it; this chat's build says 888 specimens placed, which counts another thing.
    - Under Tested: "Reading PDFs: veraPDF 1.30.4 with the PDF/UA-1 profile found no failed rule in six reading PDFs. The LinkedIn document failed two rules and waits for its tagging step."
    - Under Not tested: "Forced colors on the nine website and atlas pages. A screen reader on any PDF. Captions against a final cut, since the video is not yet made." Keep the line that says no device script has been run; with B14 it covers five scripts (R10, item 4).
    - The three lines that name chapters as missing leave.
19. **FE10-17.** No words.
20. **B14, the map's four rows (R8).** Each status reads met. The rule lists are AL's; the notes are mine.
    - `'1.4.13': ('met', ['18.23', '18.6', '11.13'], ...)`: "A drawing’s readout stays in its own line and covers nothing, and menus open on a press. Words or a panel that show on hover or focus can be closed with Escape, take the pointer, and stay until the reader moves away or closes them."
    - `'2.4.5': ('met', ['20.3', '21.1', '21.14', '21.8', '21.6', '18.15', '18.7', '20.1'], ...)`: "On the website, each part’s page lists every piece in it, and a Site map page lists every page. Every atlas page has two ways in: the atlas’s views with the breadcrumb, and the indexes and chips that link each record."
    - `'3.1.2': ('met', ['02.26', '20.4'], ...)`: "A writer names the language of each passage or phrase in another language, and Rule 20.4 gives its markup."
    - `'3.3.4': ('met', ['18.17'], ...)`: "A send a reader cannot take back shows one review step first, a delete offers Undo, and every field checks what was typed."
    - The three rows in my files are built: Rule 02.26's row "Another language" (see Status), Rule 18.17's row "A send a reader cannot take back" and Rule 18.23's row "Words or a panel that show on hover or focus".
21. **B14, the words that count, once "met in part" and "gaps" are both zero (R8, items 1 to 4).** Nothing prints "0 gaps".
    - Rule 19.1's second paragraph: "Today a rule states what {fifty} of the criteria ask, and {five} govern things no product does yet, such as live video or accounts. Whether a page passes is for the checks to find, and Rule 19.8 reports what they found." The old last sentence, on a gap as open work, leaves with the gaps.
    - Rule 19.1's caption: "All {n} criteria in W3C’s words, live. Search by number, name or word, or show only those met or those not used today; the line above the list says how many show."
    - The Met today row: "{50} by a rule". The Gaps row leaves.
    - The opener's alt: "Where this guide stands on WCAG 2.2’s {n} criteria at levels A and AA: {50} met, where a rule states what the criterion asks, and {5} not used today, since no product does what they cover yet."
    - The criteria list's description, its middle: "and how this guide meets it: {50} are met by a rule, and {5} govern things no product does today. A search field and a choice of All, Met or Not used today narrow the list, and a status line says how many show."
22. **B14, the matrix's five checks (R9).** Each "what it shows" cell is a statement, as the column's fifteen are. The fifth field stays empty unless you ran the command; the Documents row may carry the veraPDF command as you ran it.
    - Check: "Documents". Shows: "A PDF carries its tags, title, language, heading order, table headers and alt text". Method: "veraPDF with the PDF/UA-1 profile on every reading PDF, then a person reads the order of the tags and each picture’s alt". Criteria: "1.1.1, 1.3.1, 1.3.2, 2.4.2, 3.1.1".
    - Check: "Email". Shows: "An issue keeps its words with pictures off, in the dark scheme and at 200 percent". Method: "A script counts the words lost with pictures off and measures the text’s contrast in both schemes, and a person reads the three captures". Criteria: "1.1.1, 1.4.3, 1.4.4, 1.4.5". If the script does not measure the dark scheme, the method ends "and measures the text’s contrast in the light scheme" and the row prints without 1.4.3, as R9 rules.
    - Check: "Captions and transcript". Shows: "The captions hold every spoken word and figure and the speaker’s name, at a pace a reader can follow, and the transcript says what the screen shows". Method: "A person plays the final cut beside the caption file and the transcript, then listens once with the picture hidden, and a script reports words a minute and the shortest cue". Criteria: "1.2.1, 1.2.2, 1.2.3, 1.2.5".
    - Check: "Slides". Shows: "The deck has its title, and each slide has its title, its reading order and its alt text". Method: "A script reads the file’s titles and descriptions, and a person runs PowerPoint’s Check Accessibility". Criteria: "1.1.1, 1.3.1, 1.3.2, 2.4.2, 2.4.6".
    - Check: "Social posts". Shows: "Each picture’s alt sits in the platform’s field, and its words stand in the post". Method: "A person reads the post with the picture hidden". Criteria: "1.1.1, 1.4.5".
    Rule 19.7's count comes from `len(MATRIX)`, so the rule text reads 20 with no word of mine.
23. **B14, the three scripts (R10, with fact F8).** Nobody ran them, and the chapter's mark stays.
    - Windows. The new sentence goes in step 6, after the first look, as R10 rules, and names the three other themes, as F8 found no Microsoft page that says which is light. Step 6, whole: "Reload the page and look: every button keeps an edge, the focus ring shows on each Tab stop, a pressed chip keeps its check, an error keeps its bar, and the warning and success marks stay visible. Write down any that vanish. Then choose each of the other themes in turn, which Windows 11 names Aquatic, Desert and Dusk, press Apply and look again, since a mark drawn in a pale color can vanish on a light ground. Set the theme back to None when you finish." Step 5 stands as it is.
    - A fifth script, name "Any computer, with larger text": "In Chrome, open Settings, then Appearance, and set Font size to Very large." "Reload the page and look: every word stays whole, each number stays inside its circle, and no label is cut at an edge." "Set Font size back to Medium." Nothing calls it the 200 percent check.
    - iPhone, a seventh step, after VoiceOver is off: "Open Settings, then Accessibility, and turn on Voice Control. Say “Show names”, then say “Tap” and the words on a control. Each control answers to the words it shows. Turn Voice Control off when you finish."
    - The last source line gains the two makers' pages, before its closing sentence: "and, retrieved December 10, 2026: Google, “Change text, image & video sizes (zoom)”, support.google.com/chrome/answer/96810; Apple, “Use Voice Control on your iPhone, iPad, or iPod touch”, support.apple.com/en-us/111778." The closing sentence, "We wrote the steps from these makers’ menus as we know them and did not check them on a device; makers rename menus between versions.", stands and now covers five scripts.
    - Rule 19.9's first sentence, changed as R10 item 5 asks, since a script can measure larger text: "Five short scripts check a page on real devices: a screen reader on each of four common platforms, the Windows contrast themes, larger text in a browser and voice control on a phone." Its second sentence stands.
    - Rule 19.9's caption: "The five scripts and the ten things to listen for." Its Devices row: "iPhone with VoiceOver and Voice Control; Android with TalkBack; Windows with NVDA and its contrast themes; Mac with VoiceOver; any computer with larger text". The plate's note for the record says "five scripts".

### Chapter 20 (`phase4_ch20_build.py`)

24. **B14, the row for 2.4.5.** As the finding gives it, in Rule 20.3, as R8 accepts. Label: "Two ways to every page". Value: "Each part’s page lists every piece in it, and a Site map page, linked from the footer, lists every page". Rule 20.3's own WCAG row gains 2.4.5. The kit's footer gains its link in Apply 2 (B03); AL's request R-AL1 and my register row carry that.
25. **FE6-13, the link.** As the finding gives it: "Skip to the failure case".
26. **B33, the fold's words.** Final, and the same in chapter 21.
    - The summary: "Each page at full length". This is my first repair, and I stand by it: Rule 18.8 says a disclosure's "words name what opens", and you were ready to type it. AL's R12 and DD's Spec 6 quote the finding's "Show each page at full length"; neither rules on the words, and the state reads true both ways ("Each page at full length, collapsed" and "expanded"). For a short time today these notes said I had withdrawn the repair. I have not.
    - The line inside the fold, 16 words: "Each page below now runs to its foot. Close this row to see the first screens again."
    - The two words each row's label gains while the fold is closed, as DD gives them: "first screen, ", as in "1440 px, light, first screen, shown at 50 percent on a 1440 px screen".
    - The caption takes no new word.

### Chapter 21 (`phase4_ch21_build.py`)

27. **FE4-17, the opener sentence.** As the finding gives it: "Apply the system to the atlas, where every ID carries the kind of record it names and the evidence sits a step from every claim."
28. **FE13-18, Rule 21.2's caption.** The pressed question is pathway PW06 in A17's spec, and the atlas words it "Why can the same care produce different bills?". New caption: "The atlas home’s drawing with Show every variable pressed, each of the eight parts open to its variables, at 1440 px in the light theme. The question pressed is “Why can the same care produce different bills?”, which sits outside these frames."
29. **B33, the fold.** The same words as chapter 20, entry 26.

### Chapter 24 (`phase4_ch24_build.py`)

30. **FE8-18, the labels on Rule 24.1's drawing, on DD's Spec 8.** The six labels now live in my words module, in the key's order, and your build should draw the key from that list so the drawing and its alt cannot part: `R['24.1']['labels']` in `phase4_ch24_words.py`. Today it holds: "9 pt bleed", "60 pt outside", "live area, 36 pt in", "rail, three columns", "text, eight columns, and one left empty beside the rail", "48 pt at the spine". Two labels differ from the finding. "36 pt live area" read as an area 36 pt across; the rule's row says "Every word 0.5 in, 36 pt, inside the trim". And DD found the kit's drawing shades nine columns beside the rail, where Rule 24.1 gives eight to running text and leaves one empty, so the fifth label says what the nine are. The caption and the alt already name the six markers and the key, since the guide's check wants every drawn word in a picture's alt; they were built at 02:37 UTC, ahead of your markers. If the markers do not land, tell me and I take those two sentences out.

### `selection_guide_build.py`

31. **FE13-02.** The sixteen lines exist in `work/handoffs/phase-3/20261120_Board-3-Decisions.json`, item `CE-S22-examples`, field `rows`. Type them as that file holds them. I will read them on the built page.

## Words for DV

Rewritten at 02:38 UTC after your "Words for ED" and the main session's ruling on them. Chapter 14 is rebuilt with these words, and its `--check` reads 99 of 99 files current.

1. **Rule 14.2, the Title row, signed by you and unchanged:** "One finding in one sentence: aim for 16 words and stop at 20, three lines at 1440 px. A second finding takes the first note or its own chart"
2. **Rule 14.2, the Measure line row, in your words, as the main session ruled:** "The measure, its unit, the place and the period, and what another rule sets there, such as an interval’s level. The window’s reason goes to the notes (Rule 14.10)"
3. **Rule 14.2, the Large amounts row, with your repair:** "In a title, a note and a card, an amount in the largest unit that leaves 1 or more before the point. The table and the labels on the marks keep the publisher’s unit. Work out a difference from the publisher’s figures and round it last, never from two rounded amounts"
4. **Rule 14.10, on the notes' one order, a second finding first and then the window's reason.** First sentence: "Choose the window, the first and last period a chart shows, from the reader’s question, and print its reason in the notes, after any second finding: the first year a series exists, ..." Its Window row: "From the question, its reason printed in the notes, after any second finding". Its builders line: "Put the window’s reason in notes, after any second finding, and any event in annotations; the kit draws one line with no band." If these three need another word from you, tell the main session; they follow its ruling word for word.
5. **FE5-22's sentence, in your signed form:** "Eight of the worked charts count what our atlas itself holds, such as the claims behind an answer, to show a form."
6. **S03's reading guide: signed as you wrote it.** "People who support a change coded away from voters would describe it in other words. The table under Rule 14.49’s chart lists every entry, so you can count them another way."
7. **S30's two lines, S02's line and S02's new note: signed.** Each name says what the law did, and each chart's notes give the number, which is what H12's new sentence asks.
8. **S27: signed.** The title holds 18 words. Your row A1-DV-5 stands for the chart pass: Rule 14.31's entry has no writer in this chat.
9. **S09: agreed.** It prints no direction, so B17 gives it nothing to change. Your item 6, on the laws' short titles S09 prints, is on my list for DR-473.

## Words for DD

The four lines you drafted for my signature, and one label.

1. **The fold's line: changed by three words.** "Each page below now runs to its foot. Close this row to see the first screens again." The control calls them pages, so the line does too.
2. **"first screen, " in each row's label: signed.**
3. **The line above the opener's pair: mine, built at 02:36 UTC.** "A line before and after Rule 02.19, to show the voice at work."
4. **"1 rule matches “hinge”.": signed,** with the other two status lines as the finding gives them.
5. **The fold's summary:** "Each page at full length", by Rule 18.8's own sentence that a disclosure's words name what opens. Your Spec 6 quotes the finding's words; the look and the place do not change.
6. **Rule 24.1's fifth label,** after your note on the nine shaded columns: "text, eight columns, and one left empty beside the rail". If that is too long for the key's column at 390 px, tell me the room and I will cut it to fit.

## Words for RL

1. **The four "Our reading" cells in the rotation log should not print as they stand.** Each says who backs a reform, two name a party, one says "the right", and none rests on a record. Rule 01.12's log is there to be counted, and a reading in the coalition column would be counted as a fact. In each of the four cells (A12, A13, A14 and A45) print: "Not read from a record yet." If you want to keep the readings as leads for whoever reads the records, set them in one note under the table, headed "Leads to check, from the research lead's own reading", and write each party's name in words where a party is meant (H10).
2. **A35's row** prints a short title as the law's name: "S. 146, the TAKE IT DOWN Act, from bill to law". H12's new sentence asks for the number and what the measure does, with the short title once as its sponsors' own. For the log: "S. 146, a law on intimate images posted without consent, which its sponsors titled the TAKE IT DOWN Act, from bill to law", if the record you read supports those words for what it does; if not, your own plain words for it.
3. **The rest reads well.** The two coalition cells that rest on Congress.gov say what the record says, and the count's paragraph is plain. "The studio's balance review" and "the studio's notes" are fine in a file for the editors.

## Requests

The main session answered requests 1 to 3 before 02:29 UTC by the clock: all three granted, with the deck made as precise as the approved card (done at 02:29 UTC).

1. **For the main session: two files with no writer, which B18 needs under DR-473.** Chapter 01's tracker card holds its words under two checks that enforce DR-98's old form, and neither file is in section 2.2's table. `guide_editor_build.py` (`apply_pass`, the DR-98 check) stops the editor's build unless `s-01-pieces` holds "H.R. 7008, the Stop Insider Trading Act, as the House passed it, would bar members of Congress, their spouses and dependent children from buying individual stocks, and would require photo ID to vote in federal elections". `stage_b_identity_ch01.py` (`HR7008_WHOLE`) asserts the same three phrases on the Track piece before it writes the opener. DR-473 renames the tracker and gives its deck new words, so both checks must read the new words or neither script runs. Both scripts belong to the chain the table gives me (the editor's build writes chapters 01 and 02, and the identity pass runs after it every time), and no other owner uses either. I made the smallest edit in each, one check in the first and one tuple in the second, and I list them under "Routine calls". If you would rather hold them, revert those two edits and the tracker's two constants in `guide_editor_ch01.py` (`TRACKER_NAME`, `TRACKER_DECK`), and the chapter builds as before.
4. **For the main session, as you asked: the exact words Rule 14.20 would take to follow Rule 14.10.** The entry `work/build/guide/entries/14-020.json` has no writer in this chat and stays as it is. Its second paragraph reads today: "Choose the two years for a reason the measure line states, and when a longer record would change how a reader sees the move, give that record in a note (Rule 14.10)." To follow Rule 14.10 it would read: "Choose the two years for a reason the notes state, and when a longer record would change how a reader sees the move, give that record in a note (Rule 14.10)." One word changes its place: "the measure line states" becomes "the notes state".
3. **For the main session: a third file with no writer, for FE2-13.** The finding names `stage_a_identity_chapters.py`, and the page head of Rule 03.3's two plates is drawn in `stage_a_identity_s03.py` (`_page_head`). I added the one no-break space there. The file belongs to the identity chain the table gives me to run, and no other owner uses it.
2. **For the main session and DD: what "Rule 01.24's plate" covers.** The brief gives Apply 1 "Rule 01.24's plate" for B18. That plate prints the tracker's name and one line, and holds no deck. The deck DR-473 words sits on the tracker card, which chapter 01 prints in its opener and in "One piece from each pillar", and the name also prints on Rule 01.21's plate. One product cannot carry two names in one chapter, so I changed the name in all four plates and the deck on the card. Chapter 20's home page (A06) keeps the old name until Apply 2, as DR-470 sets. The board should show the card, since it is the place the deck prints.

## Routine calls

- D5-xxx | The writer's route says "eleven questions", where FE13-11 wrote "ten" | B12 gives the checklist an eleventh question in the same chat (FE3-10), and a count on the front page has to match the plate it links to
- D5-xxx | The writer's route is listed fourth, after the builder's | The finding calls it a fourth route and names no place, and the three approved routes keep their places; the page's order lives in `START_ROUTES`
- D5-xxx | The colophon row takes FE13-01's label and words, and FE1-16's wording is not used | The brief names FE13-01's row, and its second sentence quotes the brand lines table
- D5-xxx | Copy's status line has two forms, one for Newsprint and Charcoal and one for White and Prussian | The theme sets only the first two grounds (Rule 26.3), so "or let the theme set the ground" is false for the other two
- D5-xxx | The chooser's line for no token points to Rule 26.2's five conditions, where the finding wrote "ask the editor" | Rule 26.2 says nothing about asking anyone
- D5-xxx | "the package" becomes "the asset package" in the Fonts rows of Rules 06.10 and 26.5 | The guide's own name for it, in chapter 26's introduction
- D5-xxx | Rule 11.11's phrase reads "from the written filings alone" | The finding's "with no trial" would follow the label “without a trial” in the same clause
- D5-xxx | The matrix's five new "what it shows" cells are statements, where the finding gave lists of nouns | The column's fifteen cells are statements today
- D5-xxx | Rule 24.1's label reads "live area, 36 pt in", where the finding wrote "36 pt live area" | The live area is the page inside a 36 pt margin, and the label should not read as a width
- D5-xxx | The tracker's new name prints on all four chapter 01 plates that name it (the opener, "One piece from each pillar", Rule 01.21's plate and Rule 01.24's plate), and the card takes DR-473's deck | DR-473 renames the product, and one product cannot carry two names in one chapter; the brief's "Rule 01.24's plate" holds no deck
- D5-xxx | The tracker card's deck reads "The bill, which its sponsors titled the Stop Insider Trading Act, would bar members of Congress, their spouses and dependent children from buying individual stocks, and would require photo ID to vote in federal elections." | The main session's ruling of December 10: the deck stays as precise as the approved card about whom the limit covers, and fact F4 confirms the three from section 2 of the bill. DR-473's frame, the sponsors' title once, leads into DR-98's own clause
- D5-xxx | Two checks read DR-473's words in place of DR-98's: `apply_pass` in `guide_editor_build.py` and `HR7008_WHOLE` in `stage_b_identity_ch01.py` | Each stopped the build on the old name and deck; Rule 02.25's plate keeps DR-98's sentence and its check
- D5-xxx | FE1-10 is made with `"placement": "head"` on the two extras, so they stand after the opener and before the rule index | On the built page both plates already stood before Rule 01.1, after the rule index, the local contents and "Words this guide uses"; the reviewer read them as after Rule 01.24. The head is the one place above them, and it puts the idea before the list that opens on "Keep red off every party"
- D5-xxx | FE11-09 (b) prints the research lead's fuller form: "The count starts in January 2025, so the maps each state passed after the 2020 census, and any redrawn through 2024, sit outside it." | Fact F3 found a 2023 redraw in North Carolina outside the window, and a count's limits should be whole
- D5-xxx | FE11-17 prints the form the research lead read in full: "The first is a working paper by university economists, and the second is an analysis by a think tank that labor unions helped found." | Fact F2 could not open the institute's funders page, so "lists labor unions among its funders", "help fund" and "standing" stay out
- D5-xxx | FE13-15 holds the tagline's last two words with a span that does not wrap, in place of U+00A0 | Rule 02.23 tells builders to copy brand lines from the table, and a copied tagline must hold the locked characters; the line breaks the same way
- D5-xxx | FE13-15's style and the fifth part's closing style go on the four correct plates alone | Three failure plates share those style strings and would have gained a rule that draws nothing
- D5-xxx | H03 gains one sentence, "In a published piece or a kit specimen, the first label also says what the word means, as in “Illustrative: we invented this example.”" | B11 as the creative director limited it; "later labels stay one word" sits in Rule 13.8's row
- D5-xxx | H03, H12 and the checklist change through `content()` in `guide_editor_ch02.py`, which adds to the approved content file and stops if its words have moved | The content file sits in a board's folder, which this chat does not touch
- D5-xxx | The sheet's fifth part prints each civic term with a capital and a full stop, and closes on the habit with Rule 01.22's own words | The sheet's fourth part sets terms that way; the finding asked that the habit be named
- D5-xxx | Two glosses take the research lead's words: public comment ("members of the public") and primary ("narrows the field before the general election, in most states by choosing each party’s candidate") | Fact F7: the first proposal left out non-residents, and the second was untrue of a top-two primary
- D5-xxx | FE4-15 changes the one constant both plates print, so Rule 16.12's script row takes the caption file's sentence with Rule 16.10's storyboard | The finding's point is one script for one video, and the generator's own note says both plates quote the same words
- D5-xxx | FE3-20's caption opens "Read the record as one sentence", where the finding wrote "Read it" | The pronoun had no noun in a caption
- D5-xxx | B17's two headings on Rule 13.11's plate take the charts' form, "Coded toward voters by the atlas", and the Direction row's example follows | The finding asks one form for the key and the headings, here and on S03, S08 and S09
- D5-xxx | The new plate's opening line reads "Six things a reader can use. Each row gives the rule to read and a line of ours that holds the thing.", and its caption follows | The finding's "each asked for by a rule" claimed a rule the guide lacks: Rule 13.8 labels an invented person and asks for none, and H04 sources a number
- D5-xxx | The new plate says where each line stands: line 5 on slide 4 of our carousel on S. 146 under Rule 23.7, with its source line, and line 6 on Rule 01.22's process piece | Fact F10: Rule 02.24's own plate holds a longer line, and the House vote stands in the kit's carousel
- D5-xxx | The opener's pair takes one line above it, "A line before and after Rule 02.19, to show the voice at work.", and prints with no edit marks | DD's Spec 7 asks for the line and for plain words, since the opener has no key for the marks
- D5-xxx | The row for 3.1.2 prints AL's merged form whole, with FE13-08's first sentence kept | R8: the second and third sentences meet W3C's words, and the first is sound editing practice
- D5-xxx | The rows for 3.3.4 and 1.4.13 sit in Rules 18.17 and 18.23, and Rule 18.17's basis gains 3.3.4 | The form rule holds a send; Rule 18.23 already sets the readout that stands in for hover, and its basis cites 1.4.13
- D5-xxx | `stage_c_ch18_build.py` stops when the download code set's size differs from the size it works out from tokens.css | FE6-22 fixed a figure that had gone stale in a source file, and the next token release would stale it again
- D5-xxx | `phase4_ch16_build.py` reads the kit's caption file and stops when a sentence the storyboard says is not in it | FE4-15 asks that the build compare both; the export is read and never written
- D5-xxx | Rule 17.6's two intervals are worked out from the motion tokens, and the build stops if either stops equaling four staggers or one fast duration | The finding names each interval by a token, so the name must hold when a token moves
- D5-xxx | Rule 14.2's Measure line row and FE5-22's sentence print in the data visualization lead's signed words, Rule 14.10 sends the window's reason to the notes "after any second finding", and the Large amounts row says "1 or more before the point" | The main session's ruling of December 10 on the lead's "Words for ED"; "and no more" would have failed the kit's own interval check, and "a digit before the point" let $0.5 billion pass
- D5-xxx | Rule 24.1's fifth label reads "text, eight columns, and one left empty beside the rail" | DD found that the kit's drawing shades nine columns beside the rail; Rule 24.1's rows give eight to running text and leave one empty, so the label says what the nine are
- D5-xxx | Rule 14.2 gains three rows (Title, Measure line, Large amounts) and no row for the drawing's top edge at 390 px | DR-471 sends FE5-01's part 3, the row with its kit check, to chat 17
- D5-xxx | The Large amounts row gives the rule for a difference as "Work out a difference from the publisher’s figures and round it last, never from two rounded amounts" | The creative director's review asked for the rule after S64's rounded figures gave $770 billion against a title's $777 billion
- D5-xxx | FE5-22's sentence and the introduction live in `phase3_ch14_rules_build.py`, which writes `14-chapter.json` | The finding named the assembler, which only reads the introduction
- D5-xxx | Rule 24.1's six labels live in my words module as a list, in DD's order, and the caption and alt name the markers and the key | DD's Spec 8 draws numbered markers with a key; one list keeps the drawing and its description on the same words
- D5-xxx | FE6-27 in chapter 06 changes Rule 06.10's first sentence and builders line, and two places in Rule 06.1 that pointed at the link (its Source row and its builders line) | Rule 06.10 has no Fonts row; its link was the thing the finding replaces, and Rule 06.1 sent builders to "the one link in Rule 06.10"
- D5-xxx | The fold's summary reads "Each page at full length", where the finding wrote "Show each page at full length" | Rule 18.8 says a disclosure's words name what opens. AL's R12 and DD's Spec 6 quote the finding's words and rule on the control, and the state reads true with either

## Measures

- FE1-18, DR-472, FE13-11, FE1-11 with FE12-11, FE13-01: the two front files: +1,988 bytes in 2 changed file(s) of 2 named (ED). These are source files; their words reach the page through ES's build.
- FE3-20, FE11-07, B11 (Rule 13.8's row), B17 (Rule 13.11's plate): chapter 13: +424 bytes in 5 changed file(s) of 5 named (ED)
- FE7-17, FE13-04 (Rule 23.12's builders line), FE13-17 (the legend line, in the generator; the plates carry it after the kit's run): chapter 23: +249 bytes in 1 changed file(s) of 2 named (ED)
- Chapter 01: FE3-21, FE11-09, FE11-17, FE1-10 (B15), B18 under DR-473 (the tracker's name and deck). Chapter 02: FE4-18, FE13-15, B11 (H03), B18 (H12), B12 FE3-10 (the sheet's fifth part and the eleventh question): +2,770 bytes in 18 changed file(s) of 118 named (ED)
- FE2-09, FE2-13, FE4-17 (chapter 08's sentence): chapters 03 and 08, the identity chain: +90 bytes in 4 changed file(s) of 4 named (ED)
- FE2-26: chapter 10's opener caption: +180 bytes in 1 changed file(s) of 1 named (ED)
- B21 (Rule 14.2's three rows, Rule 14.10's sentence, row and builders line), FE5-22: chapter 14; the example log's S27 row is DV's title arriving through the assembler: +1,465 bytes in 5 changed file(s) of 5 named (ED)
- B18 under DR-473, the deck as the main session ruled it (whom the stock limit covers): chapter 01's tracker card: +162 bytes in 3 changed file(s) of 5 named (ED)
- B12, FE13-16 (a) Rule 15.22's title and (d) the stepper's start: chapter 15: +7 bytes in 2 changed file(s) of 3 named (ED)
- FE4-15: Rule 16.10's storyboard and Rule 16.12's script row take the caption file's sentence, with a check: chapter 16: -50 bytes in 2 changed file(s) of 4 named (ED)
- FE7-14: Rule 17.6's Hinge and Lever rows name two intervals: chapter 17: +90 bytes in 1 changed file(s) of 3 named (ED)
- FE6-22 (Rule 18.6's caption, the download set's 105 KB), B14 (the rows for 3.3.4 in Rule 18.17 and 1.4.13 in Rule 18.23): chapter 18: +685 bytes in 2 changed file(s) of 3 named (ED)
- FE13-04 (DR-379): Rule 22.5's second builders line: chapter 22: +151 bytes in 1 changed file(s) of 2 named (ED)
- FE8-10 (Rule 24.13's Proof row), FE8-18 (the builder's note; the caption and alt name the six labels), FE13-16 (e) (Rule 24.13's Ink row): chapter 24's words: +524 bytes in 2 changed file(s) of 2 named (ED)
- B14: the row for criterion 3.1.2 under Rule 02.26, in the form AL ruled (R8): chapter 02: +454 bytes in 1 changed file(s) of 2 named (ED)
- FE8-18: Rule 24.1's caption and alt name the six markers and their key, on DD's Spec 8: chapter 24's words: +111 bytes in 2 changed file(s) of 2 named (ED)
- B12: FE4-06 (the new plate, What a piece of ours holds) and FE4-13 (the pair in the opener): chapter 02: +11,970 bytes in 4 changed file(s) of 4 named (ED)
- B21 and FE5-22 as the main session ruled them (the Measure line row and FE5-22's sentence in DV's signed words, the notes' one order in Rule 14.10, 1 or more before the point): chapter 14: +316 bytes in 4 changed file(s) of 4 named (ED)
- FE8-18: the fifth label names the nine shaded columns by Rule 24.1's rows: chapter 24's words: +36 bytes in 1 changed file(s) of 2 named (ED)

The rows count every output file a run rewrote, the manifests and the entry files among them, so their sum runs over what reaches the page. Chapters 05 and 06 are not in these rows; ES's run of the systems chain measures them.

## Not made

| Code | Source | Where | What is wrong | Suggested fix | Why not made | Status |
|---|---|---|---|---|---|---|

## Tested

(none yet)

## Not tested

(none yet)
