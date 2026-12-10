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
- `work/build/scripts/phase-2/stage_a_systems_ch06.py`: words written at 02:09 UTC (FE2-12 and B37's font rows), not run. I hold it until DD's spec for the opener is in, in case it carries a measure, then hand it to ES.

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
14. **FE13-07 (3), the alts of Rules 11.8 and 11.9.** Each takes the form Rule 11.10's alt already has: the word Illustrative, the plate's own title as the plate draws it, then today's words, then the key through `alt_key()`. The closing words for 11.8: "The six steps: 1 Requested, 2 Acknowledged, 3 Searching, 4 Reviewing, 5 Answered, 6 Appeal. What the marks mean: " and the key. For 11.9: "The six steps: 1 Early notice, 2 Proposed, 3 Comments open, 4 Comments closed, 5 Final rule, 6 In effect. What the marks mean: " and the key. Drop today's "and a key of the six steps, ... and of the marks" from each opening sentence, so the steps are named once.
15. **FE13-07 (4), the cards of Rules 11.10 to 11.12.** In each card the marks come first, in the order a sighted reader meets them: the item's name, then "Steps: ...", then the status sentences. For Measure 99010: "Measure 99010, State park entry fees. Steps: 1 Filed done; 2 Title and summary done; 3 Signatures done; 4 Legislature never happened; 5 On the ballot done; 6 Vote now. Step 6 of 6: Vote. The polls closed on November 3, and the count is unofficial until the state certifies it, which it has set for November 25. Step 4 never happened: a direct initiative goes to the ballot with no vote in the Legislature." No word of a card changes; its two halves change places. The list of part (1) reads each item in the same order. Waits on AL's ruling for the list's form.
16. **FE13-07 (1), words for a list's name,** if AL's ruling asks for one: the plate's own title, such as "Where three ballot measures stand", and for a plate with no title, "The trackers, item by item".
17. **FE13-19.** No words.

### Chapter 19 (`stage_c_ch19_build.py` and its results file)

18. **FE10-03, the results plate.** As the finding gives it, with every figure printed as your December 9 files and your veraPDF run give it, never as the finding guessed it. The three sentences keep their form whatever the counts are:
    - Opening: "The guide’s own results, December 9, 2026. The preview for approval, 20261209_Guide-Preview-V21.html, 15,400,150 bytes: chapters 01 to 26 with the front pages, 466 rules and 946 specimens, checked in Chromium at 1440, 1024, 390 and 360 px."
    - Under Tested: "Reading PDFs: veraPDF 1.30.4 with the PDF/UA-1 profile found no failed rule in six reading PDFs. The LinkedIn document failed two rules and waits for its tagging step."
    - Under Not tested: "Forced colors on the nine website and atlas pages. A screen reader on any PDF. Captions against a final cut, since the video is not yet made."
    - The three lines that name chapters as missing leave.
    Tell me the counts you print and I will read the plate's words once more.
19. **FE10-17.** No words.
20. **B14, the map's four rows (FE10-01, FE13-08).** Waits on AL for the criteria and the rule numbers. The notes each row prints once its status reads met:
    - 1.4.13: "A drawing’s readout stays in its own line and covers nothing, and menus open on a press. Words that show on hover or focus can be closed with Escape, take the pointer and stay until the reader moves away."
    - 2.4.5: "Every atlas page has two ways in: the atlas’s views with the breadcrumb, and the indexes and chips that link each record. On the website, each part’s page lists every piece in it, and a Site map page lists every page."
    - 3.1.2: "A writer names the language of a passage in another language (Rule 02.26), and Rule 20.4 gives its markup."
    - 3.3.4: "A send a reader cannot take back shows one review step first, and a delete offers Undo."
    The opener's counts come from the generator. After the four rows it reads 50 met and 5 not used today, with no line for "met in part" or "gaps" if the generator can drop a line at zero; if it prints "0 met in part; 0 gaps", tell me and I will give the sentence.
21. **B14, the matrix's five checks (FE10-02).** The finding's words, with each second cell turned into the column's own grammar. Today every "what it shows" cell is a statement of the result, such as "Each page draws whole at the widths readers use", and the finding's five are lists of nouns. Criteria wait on AL. The fifth field, how to run it, stays empty unless you ran the command yourself.
    - Check: "Documents". Shows: "A PDF carries its tags, title, language, heading order, table headers and alt text". Method: "veraPDF with the PDF/UA-1 profile on every reading PDF, then a person reads the order of the tags". Criteria: "1.1.1, 1.3.1, 1.3.2, 2.4.2, 3.1.1".
    - Check: "Email". Shows: "An issue keeps its words with pictures off, in the dark scheme and at 200 percent". Method: "A script counts the words lost with pictures off, and a person reads the three captures". Criteria: "1.1.1, 1.4.3, 1.4.4, 1.4.5".
    - Check: "Captions and transcript". Shows: "The captions hold every spoken word and figure and the speaker’s name, at a pace a reader can follow". Method: "A person plays the final cut beside the caption file, and a script reports words a minute and the shortest cue". Criteria: "1.2.1, 1.2.2, 1.2.3, 1.2.5".
    - Check: "Slides". Shows: "Each slide has its title, its reading order and its alt text". Method: "A script reads the file’s titles and descriptions, and a person runs PowerPoint’s Check Accessibility". Criteria: "1.1.1, 1.3.2, 2.4.2".
    - Check: "Social posts". Shows: "Each picture’s alt sits in the platform’s field, and its words stand in the post". Method: "A person reads the post with the picture hidden". Criteria: "1.1.1, 1.4.5".
    Rule 19.7's count comes from `len(MATRIX)`, so "15" becomes "20" in the rule text with no word of mine. The plate's caption stands.
22. **B14, the three scripts (FE10-12).** As the finding gives them.
    - Windows, added to the end of step 5: "Then choose Desert, a light theme, press Apply and look again, since a mark drawn in a pale color can vanish on a light ground." Step 6's last words, "then set the theme back to None", stand.
    - A fifth script, name "Any computer, with larger text": "1. In Chrome, open Settings, then Appearance, and set Font size to Very large." "2. Reload the page and look: every word stays whole, each number stays inside its circle, and no label is cut at an edge." "3. Set Font size back to Medium."
    - iPhone, a seventh step: "Open Settings, then Accessibility, and turn on Voice Control. Say “Show names”, then say “Tap” and the words on a control. Each control answers to the words it shows." One sentence to add at its end, so the script closes as its sixth step does: "Turn Voice Control off when you finish."
    - The mark. The chapter marks every script in one place, the last source line: "We wrote the steps from these makers’ menus as we know them and did not check them on a device; makers rename menus between versions." It covers the three new parts as it stands. The same source line gains the two makers' pages RL confirms under F8 (Chrome's font size, iPhone Voice Control), in the list's own form. Waits on RL for the page titles and addresses.
    - What else must agree once there are five scripts. Rule 19.9's first sentence: "Five short scripts check what no automated test can: a real screen reader on each of four common platforms, a Windows contrast theme, larger text in a browser and voice control on a phone." Its caption: "The five scripts and the ten things to listen for." Its Devices row: "iPhone with VoiceOver and Voice Control; Android with TalkBack; Windows with NVDA and a contrast theme; Mac with VoiceOver; any computer with larger text". The plate's note for the record, "four devices", becomes "five scripts". The plate's one-sentence description is in my table of 34 and will say five.

### Chapter 20 (`phase4_ch20_build.py`)

23. **B14, the row for 2.4.5.** As the finding gives it, in Rule 20.3, the footer's rule, since the footer holds the link. Label: "Two ways to every page". Value: "Each part’s page lists every piece in it, and a Site map page, linked from the footer, lists every page". Waits on AL. The kit's footer gains its Site map link in Apply 2 (B03), so until then the rule asks for a link the drawn footer lacks; I have a register row for it under "Not made".
24. **FE6-13, the link.** As the finding gives it: "Skip to the failure case".
25. **B33, the fold's summary.** One repair. Rule 18.8 says a disclosure's "words name what opens, such as “The lines in words”", and the finding's "Show each page at full length" is a command. Type: "Each page at full length". If DD's spec or AL's ruling keeps the finding's words, tell me and I will write a register row; I would not print a disclosure in the guide that breaks the guide's rule for one.

### Chapter 21 (`phase4_ch21_build.py`)

26. **FE4-17, the opener sentence.** As the finding gives it: "Apply the system to the atlas, where every ID carries the kind of record it names and the evidence sits a step from every claim."
27. **FE13-18, Rule 21.2's caption.** The pressed question is pathway PW06 in A17's spec, and the atlas words it "Why can the same care produce different bills?". New caption: "The atlas home’s drawing with Show every variable pressed, each of the eight parts open to its variables, at 1440 px in the light theme. The question pressed is “Why can the same care produce different bills?”, which sits outside these frames."
28. **B33, the fold.** The same summary as chapter 20: "Each page at full length".

### Chapter 24 (`phase4_ch24_build.py`)

29. **FE8-18, the labels on Rule 24.1's drawing.** As the finding gives them, with one repair. "36 pt live area" reads as an area 36 pt across; the rule's own row says "Every word 0.5 in, 36 pt, inside the trim". The six labels: "9 pt bleed", "live area, 36 pt in", "48 pt at the spine", "60 pt outside", "text, eight columns", "rail, three columns". The builder's note, the caption and the alt are in my words module and will name the labels.

### `selection_guide_build.py`

30. **FE13-02.** The sixteen lines exist in `work/handoffs/phase-3/20261120_Board-3-Decisions.json`, item `CE-S22-examples`, field `rows`. Type them as that file holds them. I will read them on the built page.

## Words for DV

(to come with Rules 14.2 and 14.10)

## Requests

(none yet)

## Routine calls

- D5-xxx | The writer's route says "eleven questions", where FE13-11 wrote "ten" | B12 gives the checklist an eleventh question in the same chat (FE3-10), and a count on the front page has to match the plate it links to
- D5-xxx | The writer's route is listed fourth, after the builder's | The finding calls it a fourth route and names no place, and the three approved routes keep their places; the page's order lives in `START_ROUTES`
- D5-xxx | The colophon row takes FE13-01's label and words, and FE1-16's wording is not used | The brief names FE13-01's row, and its second sentence quotes the brand lines table
- D5-xxx | The fold's summary reads "Each page at full length", where the finding wrote "Show each page at full length" | Rule 18.8 says a disclosure's words name what opens
- D5-xxx | Copy's status line has two forms, one for Newsprint and Charcoal and one for White and Prussian | The theme sets only the first two grounds (Rule 26.3), so "or let the theme set the ground" is false for the other two
- D5-xxx | The chooser's line for no token points to Rule 26.2's five conditions, where the finding wrote "ask the editor" | Rule 26.2 says nothing about asking anyone
- D5-xxx | "the package" becomes "the asset package" in the Fonts rows of Rules 06.10 and 26.5 | The guide's own name for it, in chapter 26's introduction
- D5-xxx | Rule 11.11's phrase reads "from the written filings alone" | The finding's "with no trial" would follow the label “without a trial” in the same clause
- D5-xxx | The matrix's five new "what it shows" cells are statements, where the finding gave lists of nouns | The column's fifteen cells are statements today
- D5-xxx | Rule 24.1's label reads "live area, 36 pt in", where the finding wrote "36 pt live area" | The live area is the page inside a 36 pt margin, and the label should not read as a width

## Measures

- FE1-18, DR-472, FE13-11, FE1-11 with FE12-11, FE13-01: the two front files: +1,988 bytes in 2 changed file(s) of 2 named (ED). These are source files; their words reach the page through ES's build.
- FE3-20, FE11-07, B11 (Rule 13.8's row), B17 (Rule 13.11's plate): chapter 13: +424 bytes in 5 changed file(s) of 5 named (ED)
- FE7-17, FE13-04 (Rule 23.12's builders line), FE13-17 (the legend line, in the generator; the plates carry it after the kit's run): chapter 23: +249 bytes in 1 changed file(s) of 2 named (ED)

## Not made

| Code | Source | Where | What is wrong | Suggested fix | Why not made | Status |
|---|---|---|---|---|---|---|

## Tested

(none yet)

## Not tested

(none yet)
