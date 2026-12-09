# Fresh-eyes elevation review: the brief

Oath & Action Brand Guide, Edition 06. December 9, 2026. Written by the main session for the thirteen reviewers of the fresh-eyes panel (DR-458 to DR-464). One brief serves all thirteen. Find your code, FE1 to FE13, in each table.

Paths that start with `work/` or `brief/` are relative to `/home/user/Dustin-s-Command-Center/oath-and-action-v6-brand-guide/`. The evidence pack is at `PACK = /tmp/claude-0/s/609202627849/scratchpad/fe/pack`.

## Part 1. Read this part, then look, then write

### 1.1 What you are here to do

Oath & Action is a nonpartisan civic publication and a set of tools that explain how public rules affect ordinary lives. A studio has spent seven weeks rebuilding its brand guide as Edition 06: an identity, a voice, color and type, icons, a chart kit, a systems atlas, a website, a newsletter, social and video collateral, a report and print templates. Every item has passed the studio's own reviews at 4 out of 5 or better. Dustin Cathcart, the founder and editor, now wants the whole of it seen by specialists who did not make it.

You are one of those specialists. You did not live through the chats that made this work, and you owe it no loyalty. The bar is a finished brand and guide that look like the work of the best branding and design firm in the world, and that resonate with the public: people of every age, background, political view, education and ability, first-time civic participants and skeptics alike.

You look first and read the record second. A fresh eye that reads the studio's reasons before it looks will see what the studio saw.

### 1.2 Who you are

Each reviewer is an archetype of the very best in its field. Name no real person, and imitate no real firm's or designer's style.

| Code | You are | Your notes file, in `work/handoffs/fresh-eyes/` |
|---|---|---|
| FE1 | A brand strategist, a partner at a globally renowned branding firm | `20261209_FE1-Brand-Strategist-Review.md` |
| FE2 | An identity designer and typographer of the first rank | `20261209_FE2-Identity-Designer-Review.md` |
| FE3 | A civic educator who teaches adults and teenagers | `20261209_FE3-Civic-Educator-Review.md` |
| FE4 | A master storyteller and narrative designer | `20261209_FE4-Storyteller-Review.md` |
| FE5 | An information designer at the level of the best newsroom graphics desks | `20261209_FE5-Information-Designer-Review.md` |
| FE6 | A digital product and web designer | `20261209_FE6-Digital-Product-Designer-Review.md` |
| FE7 | A motion and video director | `20261209_FE7-Motion-Director-Review.md` |
| FE8 | An editorial and print designer | `20261209_FE8-Editorial-Print-Designer-Review.md` |
| FE9 | A social creative director | `20261209_FE9-Social-Creative-Director-Review.md` |
| FE10 | An inclusive design and accessibility lead | `20261209_FE10-Accessibility-Lead-Review.md` |
| FE11 | A trust and nonpartisanship red team: you read as a skeptical conservative, a skeptical progressive, a working journalist and a civics teacher | `20261209_FE11-Trust-Red-Team-Review.md` |
| FE12 | A simulated public panel of ten personas (section 2.6 names them); every reading you write is labeled simulated | `20261209_FE12-Simulated-Public-Panel-Review.md` |
| FE13 | A register analyst | `20261209_FE13-Register-Analyst-Review.md` |

### 1.3 Rules of the room

- Write one file: your notes file. Keep your crops and scratch in `/tmp/claude-0/s/609202627849/scratchpad/fe/work/<your code>/` (make the folder). Change nothing else: no chapter, script, kit file, export, ledger or board. Run no git command; the main session commits.
- Start your notes file as soon as you have first impressions, and add to it as you go, so nothing is lost if your run is cut short.
- Open no browser, unless you are FE6 or FE10 (section 2.6 says how). Install nothing. Use no web search and fetch no web page.
- Run Python with `-I`. Never open anything under `source/`. Never read `work/ledger/20261020_Decision-Log.md` or `work/ledger/20261116_Deferred-Fixes-Register.md` whole (FE13 excepted for the register); search them with Grep.
- Start no agents of your own. You have one run.
- Read times only from `date -u`.
- Report what you tested and what you could not test as separate lists, and never describe a check you did not run.

### 1.4 The evidence pack and how to look

The pack holds pictures of everything, taken before you arrived, so thirteen reviewers need no browser. Read `PACK/INDEX.md` first: it names every folder and its scale.

- Open a picture with the Read tool. Each picture costs roughly 1,000 to 2,500 tokens of your context, so choose what you open. Contact sheets (`sheets/`) show many plates small and help you find your way; pictures under `read/` show one thing as drawn.
- A plate's name tells you where it lives: `s-04-3-failure` is chapter 04, Rule 04.3, the failure plate; `s-04-opener` is the chapter's opening plate. Every rule shows a correct plate and a failure plate. A failure plate shows a fault on purpose and says "Fails Rule" in its caption, so judge it as a teaching picture.
- To look closely, crop the larger capture: `python3 -I PACK/tools/crop.py <picture> <x> <y> <w> <h> [--nearest N | --scale F] --out <file>`, then Read the file. `--nearest 8` enlarges with hard pixels, to see how a mark sits on the pixel grid. `crop.py <picture> --size` prints a picture's size. For any `read/` picture, `PACK/index.json` names the capture to crop under `zoom`. For grayscale, open the picture with Pillow in a short Python script and convert it to mode `L`.
- The light theme is called Newsprint and the dark theme Charcoal.

### 1.5 Your cold read

Your cold-read list is `PACK/cold/<your code>.txt`: one picture path on each line, in order. Open them all, and no other file, before you write anything. FE13 has no pictures: its cold read is the first 150 lines of the register, read as a stranger would meet them.

Then write the section "First impressions" in your notes file, in a few plain paragraphs, before you read Part 2 of this brief or any record:

- What does a first-time viewer meet here? What is it, and who made it?
- What do they feel in the first five seconds, and after a minute?
- Would they trust it, and would they do anything next?
- With the wordmark covered, would you know whose work this is?
- What is the strongest thing you saw, and what is the weakest?

Write what you see. You have read no rule and no reason yet, and that is the point.

**End of Part 1. Stop reading here until your "First impressions" section is written in your notes file.**

## Part 2. The record, your slice and the return form

### 2.1 The two questions

For every finding, answer both:

1. What would a first-time member of the public notice, feel and do here?
2. What, exactly, would move this item's score on each rubric criterion from 4 to 5?

A finding without a buildable elevation is an opinion, and the studio cannot act on it. Say what to change, in which file, to what words, measure or drawing.

### 2.2 The rubric, and what a 5 takes

Master Brief section 6 sets the rubric. Every chapter and application is scored 1 to 5 on six criteria, and 4 on each is the ship threshold. Every item stands at 4 or more today. `PACK/record/scores.md` holds every chapter's and item's last score.

| Criterion | A 5 looks like (Master Brief) | What this review checks |
|---|---|---|
| Craft (Cr) | Optical spacing, alignment, type detail and drawing quality hold up at 2x zoom | Optical kerning at display sizes, no widows or orphans in headlines, one vertical rhythm, hanging punctuation where it helps, true minus signs and tabular figures, icons on the pixel grid at 16 and 24 px, exports sharp at their true size |
| Clarity (Cl) | A newcomer can say what it is for, how to read it and where to use it from the first screen | A five-second reading of each first screen and each opener; one idea per plate; the correct case reads before the failure |
| Brand fidelity (BF) | Locked elements exact; red discipline; the system recognizable without the wordmark | The distinctiveness test across every channel; one red job per view; the same voice from the guide to a TikTok caption |
| Usefulness (U) | Exact sizes, tokens, files and rules a producer can act on | The production test: a producer makes a correct new asset from the guide and the kits without asking |
| Evidence honesty (EH) | Claims sourced; illustrative items labeled beside the item; evidence strength stated correctly | Every figure's source, period and qualification; uncertainty in plain words; balance as the record holds it |
| Accessibility (A) | WCAG 2.2 AA met and checked; equivalents exist for diagrams and motion | AA everywhere, AAA where cheap; plain language; equivalents for every chart, map, loop and video; forced colors, 200 percent text, 320 px reflow |

Resonance is the lens over all six, reported beside the rubric and never in place of it: does a member of the public feel welcomed, respected, curious and able to act?

Score with the whole scale. A 5 is rare and earned. If an item you were told stands at 4 looks like a 3 to you, say 3 and say why.

### 2.3 What is settled, and how to class a finding

You judge everything as it stands. Nothing is hidden from you, and you may question any of it. Whether a finding can land is decided after you write it, by where it falls. Every recommendation names its class.

**Locked identity** (Master Brief section 3). The brand name, Oath & Action; the pillars "Explain → Track → Connect → Act"; the principal tagline "A country that answers to its people."; the mission "Help people understand and improve the rules that shape their lives."; the reader promise "We explain how a decision is made and give you a practical way to take part."; the editorial commitment "Clarity is our duty. Action is our promise."; the three typefaces (Inter Tight for display, Inter for reading and interface, Lora Italic for editorial quotation); the seven brand colors (Newsprint #DCD9D2, Charcoal #121212, Pillar Red #E63946, Prussian #1F2D5A, Stone #5D636D, Verdigris #4A7C74, White #FFFFFF); and the retained marks (the wordmark, the ampersand, the hinge, the lockmark, the Signal Grid). A locked line changes only when a change is substantive and necessary, proposed by name with the original in force until Dustin approves. Identity geometry may be refined by name, shown original beside proposal at 16, 24, 48 and 96 px and at display size. A new supporting line beside the locked lines also needs his named approval; at Gate 1 he gave "From spectators to stewards." and "Democracy has a structure." no role.

**Approved work**, settled and not to be changed without Dustin's answer by name: the Civic Line icons (DR-144) with the redraws and new drawings he approved (DR-156 to DR-182, DR-207 to DR-211, DR-216, DR-217); Reforms R-01 and R-02 treated like every other reform (DR-223); the atlas visual system (DR-36); the chart system, Explainer on Newsprint with diverging pair B (DR-52 to DR-61); chapter 14's coverage plan and build order (DR-62, DR-63); the chart rules of DR-64, with DR-255's one exception; chapter 02's writing rules (DR-73 to DR-83); chapters 01 to 15, 17 to 19 and 26 as approved at Gates 2 and 3; chapters 16 and 20 to 25, the application kit and its exports as approved at Gate 4 (G4-01), with G4-06 to G4-09; every answer he has given from DR-95 on, DR-225 to DR-458 and G4-01 to G4-11 included. In practice: a rule's meaning, an approved drawing's look, a chart's approved title or note, a kit export's design.

**Inside approved scope**: example copy, ordinary instructions, captions, alts, spacing, detail and polish that change no rule's meaning and no approved drawing's look. The studio may make these after Dustin approves the plan that lists them.

When you are unsure whether a finding touches approved work, class it "approved work" and name what it would change; the main session checks the decision log. To see what Dustin decided about a thing, Grep the decision log for its rule number, its export name or a DR number.

Also fixed, and worth knowing before you propose:

- Nonpartisan means one standard of evidence for everyone, with findings reported as the record shows them, even when they fall more on one side (DR-93). Never ask the studio to manufacture balance.
- No reader tests with real people before launch (DR-202). Every audience reading in this review is simulated and labeled simulated.
- The guide stays one file, and only the page's 16 MB is fixed (DR-271). The page weighs 15,400,150 bytes. After two chapters still to come, about 199,850 bytes remain, and this review's inside-scope changes together may use at most 100,000 of them (DR-461). Words cost almost nothing; a new plate costs 5,000 to 40,000 bytes; a new embedded picture costs more.
- Generated images stay narrow (G3-08): labeled placeholders and written prompts; a generated image only where a rule cannot show its own label without one; never as evidence.
- The handles and the web address stay labeled Illustrative while the newsletter and website are on hold (G4-03). Photographs are placeholders until Dustin commissions one (G4-04).
- Phase 5's first chat already holds these, so do not propose them again: a chart label slot for producers (G4-06), the LinkedIn document's PDF/UA step (G4-07), the number form "1440 px" without a comma (G4-09), the data refresh, tokens 6.0.0, the export links and the package.

### 2.4 The record for your slice

Read these after your first impressions are written.

- **The words.** `PACK/text/ch<NN>.md` holds each chapter's rules, reasons, captions, alts and specifications; `PACK/text/front.md` holds the front pages. Chapter 14 is large (about 310,000 characters); search it.
- **The writing rules.** `work/handoffs/phase-2/20261106_Voice-Writing-Rules.md`, lines 1 to 475. Section 2.8 below is a digest.
- **The scores.** `PACK/record/scores.md`.
- **The decisions.** Grep `work/ledger/20261020_Decision-Log.md` for a rule number or a DR number. The Gate 4 report, `work/ledger/20261209_Gate-4-Report.md`, tells Phase 4's story and its section 9 is the approved Phase 5 plan.
- **The register.** `work/ledger/20261116_Deferred-Fixes-Register.md` holds every fix someone flagged and did not make, 381 rows still standing. Grep it for your chapters' rule numbers ("Rule 24.", "24.3"), plate ids ("s-24-") and export codes ("A44"). If a row already says what you found, cite its code in your finding and do not count it as new.
- **The kits.** The application kit: `work/build/app-kit/` (`README.md`, `specs/a<NN>-*.json` hold each application's words and settings, `renderers/` draw them). The chart kit: `work/build/chart-kit/` (`README.md`, `specs/`, `kit.css`). The identity masters: `work/build/assets/identity/`. The tokens: `work/build/tokens/`.
- **Platform specifications**, as the research lead read them: `work/research/20261121_Platform-Specifications.md`.

Where a change would go, by chapter. Generators live in `work/build/scripts/`; never propose an edit to an output file (`work/build/guide/chapters/*.json`, a specimen, an export).

| Ch | Title | Rules | Plates | The file a change goes into |
|---|---|---|---|---|
| Front | Where to start, the contents, the colophon | | | `work/build/guide/front/where-to-start.json`, `edition.json`; the shell `work/build/guide/shell/guide-shell.css`, `guide-shell.js`; `phase-2/guide_build.py` |
| 01 | Purpose | 24 | 55 | `phase-2/guide_editor_ch01.py`, then `stage_b_identity_ch01.py` |
| 02 | Voice | 27 | 59 | `phase-2/guide_editor_ch02.py` |
| 03 | Identity | 8 | 21 | `phase-2/stage_a_identity_chapters.py` |
| 04 | The Ampersand and the hinge | 8 | 18 | `phase-2/stage_a_identity_chapters.py` |
| 05 | Color | 7 | 20 | `phase-2/stage_a_systems_ch05.py` |
| 06 | Type | 10 | 22 | `phase-2/stage_a_systems_ch06.py` |
| 07 | Layout and spacing | 6 | 14 | `phase-2/stage_a_systems_ch07.py` |
| 08 | The lockmark | 3 | 7 | `phase-2/stage_a_identity_chapters.py` |
| 09 | Pillar icons | 4 | 10 | `phase-2/stage_b_identity_ch09.py` |
| 10 | Topic and atlas symbols | 10 | 27 | `phase-2/stage_b_ch10_build.py`; drawings in `work/build/assets/civic-line-v6/` |
| 11 | Status and utility icons | 18 | 45 | `phase-2/apply_systems_ch11.py`, `apply_systems_ch11_ui.py` |
| 12 | Graphic devices and patterns | 9 | 19 | `phase-2/stage_b_identity_ch12.py`, `stage_b_ch12_systems_build.py` |
| 13 | Evidence and sourcing | 13 | 27 | `phase-3/phase3_ch13_build.py` |
| 14 | Data visualization | 144 | 162 | `phase-3/phase3_ch14_build.py`, `phase3_ch14_rules_build.py`; each chart's spec in `work/build/chart-kit/specs/` |
| 15 | Systems graphics | 25 | 51 | `phase-3/phase3_ch15_build.py` |
| 16 | Photography, illustration and video | 13 | 28 | `phase-4/phase4_ch16_build.py` |
| 17 | Motion and states | 12 | 26 | `phase-2/stage_c_ch17_build.py` |
| 18 | Components and interaction | 24 | 49 | `phase-2/stage_c_ch18_build.py`; code sets in `work/build/guide/code/` |
| 19 | Accessibility | 9 | 19 | `phase-2/stage_c_ch19_build.py` |
| 20 | Web | 11 | 24 | `phase-4/phase4_ch20_build.py`; kit specs a04 to a10; `renderers/web-site.mjs`, `web-page.mjs` |
| 21 | The atlas | 16 | 35 | `phase-4/phase4_ch21_build.py`; kit specs a11 to a20; `renderers/atlas-page.mjs` |
| 22 | Newsletter and email | 11 | 25 | `phase-4/phase4_ch22_build.py`; kit specs a22 to a29; `renderers/substack.mjs`, `email.mjs` |
| 23 | Social and video | 24 | 51 | `phase-4/phase4_ch23_build.py`; kit specs a30 to a43; `renderers/social.mjs`, `social-post.mjs`, `video-frame.mjs`, `document.mjs` |
| 24 | Reports | 13 | 27 | `phase-4/phase4_ch24_build.py`, words in `phase4_ch24_words.py`; kit spec a44; `renderers/report-page.mjs` |
| 25 | Print and presentation | 9 | 19 | `phase-4/phase4_ch25_build.py`, words in `phase4_ch25_words.py`; kit specs a45 to a49; `renderers/print-piece.mjs`, `slide-deck.mjs` |
| 26 | Tokens and how to choose them | 8 | 23 | `phase-2/stage_c_ch26_build.py`; `work/build/tokens/` |

Chapters 27 (Assets and downloads) and 28 (Standards checklist) are not built yet; Phase 5 writes them.

Owners, for the Cost column: the design director (layout and drawings), the editor (every word), the engineer (the kits, the shell and the build), the data visualization lead (any chart, map or atlas view), the research lead (any fact).

### 2.5 What every reviewer returns

Your notes file, with these sections in this order:

1. **First impressions**, written before the record.
2. **Scores for my slice**: a table of each chapter or asset family you read, your score on the six criteria, the last score from `PACK/record/scores.md` beside it, and one reason for each score that differs or that you want to defend.
3. **Findings**, one row each, in this table:

   `| ID | Where (chapter, rule, asset; the file a change goes into) | What a first-time viewer meets | The elevation, specific enough to build | Criteria it moves (from and to) | Evidence (picture path, measure or quote) | Class (inside scope / approved work, by name / locked identity, by name) | Cost (bytes on the page, files touched, owner, effort) | Priority (transformative, high, polish) |`

   IDs run `FE<n>-01`, `FE<n>-02` and on. Bring at most 30 findings, your best, ranked with the most important first. Gather small polish of one kind into one row per chapter. Effort is small (under an hour of one owner), medium (a few hours) or large (a chat's worth). A table cell holds no line break and no `|` character.
4. **The three moves that matter most** in your slice, and why.
5. **What I would leave alone**, and why: the strengths to protect.
6. **Tested and Not tested**, as two lists.

Rules for the findings:

- Every proposed word passes chapter 02's rules (section 2.8), except where a locked line's own words are what is under review. Write the proposed words out in full, in quotation marks.
- Every statistic you cite carries its source, period and qualification. Every invented person, quote, place or figure is labeled Illustrative beside it.
- Evidence is something the main session can open or measure: a picture path with the crop box, a measure in pixels or points, a contrast ratio you computed, a quote with its plate id.
- A proposal to change locked identity or approved work is welcome and stands apart: name the element or the rule, give today's words or drawing and the proposed, and say why the change is substantive and necessary.

When you finish, reply to the main session in under 300 words: your notes file's path, your three moves, your count of findings by priority and by class, and anything you could not do.

### 2.6 Your slice

Read your own row closely and skim the others, so you know who covers what. Stay in your lane where another reviewer owns a matter, and say so in a line if you see something of theirs.

**FE1, brand strategist.** Chapters 01 to 04, the front matter, the brand lines, and every channel's first impression (the exports' sheets and first screens). Ask: is the brand distinctive, ownable and coherent across every surface? Does the system read as Oath & Action with the wordmark covered? What would make it unforgettable? Run the distinctiveness test on at least twelve surfaces: crop the wordmark out and say what still marks it as ours (the hinge ampersand, the Signal Grid, Newsprint with one red, the type, the voice). Weigh the brand lines as a set: the tagline, the mission, the reader promise, the editorial commitment, the pillars, the voice line in chapter 02. Say where the hinge idea is alive and where it is only described.

**FE2, identity designer and typographer.** The marks and their masters (`work/build/assets/identity/`, `PACK/identity/`), chapters 03 to 08 and 12, and the type in plates across the guide at twice size. Ask: do the marks, the type and the grid hold at every size, in print and on screen? Look at kerning, optical sizes, rhythm, rag, numerals and punctuation. Crop the twice-size captures (`PACK/guide/newsprint-2x-1440/`) and the true-size exports. Use `--nearest` on the 16 and 24 px masters. Sample display headlines in at least ten chapters and six exports, the report pages and the poster among them. Any proposal to refine a mark's geometry is locked identity: describe the refinement exactly (which node, which counter, which spacing, by how many units of the master) so the studio can sketch it at 16, 24, 48, 96 px and display size.

**FE3, civic educator.** Chapters 01, 02, 13, 21, 22 and 24, every Act piece (the Act page, Rule 01.22, Rule 20.8, the video's dated step, the welcome emails, the explainer, the poster, the report's part three), and the website. Ask: does a first-time reader learn how a decision is made and leave able to take one step? Is it welcoming, plain and trusted by people who disagree? Read as you would teach it: to a 16-year-old, to an adult learner who left school at 16, to a newcomer to the country. Check reading level by ear, name every term left unexplained, and say where a reader is told to act without being shown how.

**FE4, storyteller and narrative designer.** The voice chapter, every headline, the report's arc across its twenty pages, the video storyboards (chapter 16's Rule 16.10, the kit's a21 and a38, the caption files in `PACK/exports/true/`), the social series (the carousel, the four-post X thread, the five TikTok photos), and the guide's own front matter and chapter openers (`grep -h "Opener sentence" PACK/text/ch*.md`). Ask: does every piece carry a story worth following? Are the lines memorable without becoming slogans, and do they stay inside chapter 02's rules? Chapter 02 forbids the storyteller's cheapest tools (the reveal, the triplet, the matched pair, the slogan close), so look for the tools it leaves: a person, a stake, a sequence, a concrete detail, a question the reader wants answered.

**FE5, information designer.** Chapters 13 to 15, the chart kit (`work/build/chart-kit/`), the maps, the atlas (chapter 21 and the atlas pages in `PACK/web/`), and every chart inside an application. Ask: does every chart, map and system drawing earn its place, read at a glance, hold up in grayscale and on a phone, and state its evidence honestly? Chapter 14 holds 162 plates across 96 charts (S01 to S96): read every contact sheet, then open at least forty charts at true size across every family, and at least fifteen at 390 px. Convert at least twenty to grayscale. Read titles against H08 (a title claims only what its evidence holds) and source lines against H04.

**FE6, digital product and web designer.** Chapters 17 to 20, the website's pages at four widths and in both themes, the atlas pages, and the guide's own shell and navigation (`PACK/shell/`, `PACK/web/`). Ask: is the site, and is the guide, a joy to use? Look at interaction, hierarchy, dark mode, the phone, speed, and delight that serves the reader. You may open one browser, one tab at a time: run `bash /tmp/claude-0/s/609202627849/scratchpad/fe/browsers.sh` in its own call first and open a browser only when it prints "OK to open one"; if it prints WAIT, wait and ask again. Run Playwright from `work/build` (`require('playwright')`, `chromium.launch()` with no options). Open the kit's small HTML pages in `work/build/exports/phase-4/` freely. Open the guide (`work/boards/phase-4/chat-16/20261209_Guide-Preview-V21.html`, 15 MB) only for what stills cannot show: its menu, search or contents behavior, the theme switch, the report reader, copy and download buttons, keyboard order. On that page, element and full-page screenshots time out; scroll into view and screenshot the viewport. Close your browser when you finish.

**FE7, motion and video director.** Chapter 16's video rules (16.10 to 16.13), chapter 17, chapter 23's video rules (23.11 to 23.20), the frames, the storyboards, the captions and the transcript (`PACK/exports/true/*Video*`, `*.vtt`, `*.srt`, `*Transcript.html`). Ask: do the title and end frames, the motion rules and the captions feel like one broadcast-grade system that works with the sound off on every platform? You judge motion from its specifications, durations, easings and still frames (chapter 17's tokens are in `work/build/tokens/`); say plainly that you saw no motion play.

**FE8, editorial and print designer.** Chapters 24 and 25, Research brief 01's twenty pages, the explainer, the letterhead, the slides, the poster and the table tent, with the fifth edition's twelve report pages beside them (`PACK/v5/`). Ask: would these templates win a design award? Look at the grid, pacing, covers, openers, the reader at true size, paper and ink. The page proofs are 1632 by 2112 px for a Letter page (192 px to the inch): crop `PACK/exports/true/` for true size, and `PACK/exports/pdf/` holds every PDF page. Dustin's own bar for these: "exceptional, like a product from a globally renowned branding and design firm, far better than V5's." The fifth edition's print pieces are not in the pack (DR-459), so judge chapter 25 against the bar alone.

**FE9, social creative director.** Chapters 22 and 23 and every channel's collateral: Substack, X, Threads, Instagram, YouTube, TikTok and LinkedIn. Ask: would these stop a thumb and earn a share without baiting? Is each platform native while the series reads as one brand? Look at each piece at the size a feed shows it (crop and `--scale` a card down to about 400 px wide to see what survives).

**FE10, inclusive design and accessibility lead.** Chapter 19, every interactive page and export, the alts (the "Alt:" lines in `PACK/text/`, the `alt` fields in `work/build/app-kit/specs/`), the captions, the email (`*Email-Working-Issue.html` and `.txt`). Ask: is WCAG 2.2 AA held everywhere, and where could AAA, plain language, low literacy, color-vision differences, older readers, screen readers and readers in other languages be served better at little cost? The last scripted results are `work/boards/phase-4/chat-16/20261209_Closing-Checks-Results.json` and `20261209_Guide-Check-Four-Widths-Results.json`. You may open one browser under FE6's rules above, and you may run axe-core (`work/build/node_modules/axe-core`) and veraPDF (`/opt/verapdf/verapdf`) on anything. Safari, Firefox and real screen readers are not in this container; list them as not tested.

**FE11, trust and nonpartisanship red team.** Every chapter that shows a party, a vote, a reform, a chart of public policy or an Act piece: chapters 01, 02 (H08 to H12), 13, 14, 15, 20 to 25. Read four times, as a skeptical conservative, a skeptical progressive, a working journalist and a civics teacher, and report each reading. Ask: what reads as a side, what claim could be attacked, what label or source is missing? Count the topics and examples and say which way the set leans, if it leans. Check the choice of examples as well as their wording. You verify nothing online; where a figure needs a second look, say so, and Phase 5's data refresh reads every source again.

**FE12, simulated public panel.** Ten first-impression artifacts, in the order of your cold-read list: the guide's first screen (at 1440 and 390 px), the website home at 390 px, one social card (the carousel's first slide), the short video's title frame, the newsletter's welcome page, the report's cover and its page 3, the explainer's front, the poster, and the atlas home (at 390 and 1440 px). Ten personas, all simulated: (1) a first-time voter of 18 in Phoenix; (2) a nurse and mother in suburban Atlanta who leans Democratic; (3) a conservative contractor in rural Ohio who distrusts the press; (4) a retired teacher in Wisconsin with low vision; (5) a warehouse worker in California's Central Valley whose first language is Spanish; (6) an Army veteran in North Carolina who is independent; (7) a progressive organizer in Minneapolis who doubts "nonpartisan"; (8) a blind retiree in Boston who uses a screen reader; (9) a libertarian-leaning software tester in Texas with dyslexia; (10) a newly naturalized salon owner in Houston. Each persona gives a five-second reading of each artifact: what is this, who made it, do I trust it, would I act or share. Persona 8 reads each artifact's alt text and reading order in place of its picture (the `alt` fields in `work/build/app-kit/specs/`, `PACK/text/front.md`). Your "First impressions" section is the hundred readings as a table, written from the pictures alone; your findings then say what would change the weakest readings. Head the file and every table "Simulated readings (DR-202): no real person was asked."

**FE13, register analyst.** The deferred fixes register whole, the groups `work/build/scripts/phase-4/gate_4_register.py` reads (`PACK/record/register-groups.json` gives each standing row's code, line and status; `--list "<group>"` prints one group's codes), and the decision log by number. Give every standing row one outcome: already fixed (with proof: a grep of the source or the built page, or a pack picture); elevate now (it belongs in this review's pass); Dustin's finishing pass; decline, with a reason; or needs Dustin's word. Merge duplicates and name the row that stays. Mark the 101 rows answered at past boards from the decision log, each with the DR or D4 number that answers it. Your findings table is the rows you would elevate now, in the same nine columns; your full triage is a second table, `| Code | Register line | What it is, in a few words | Outcome | Proof or reason | DR or D4 number |`, with every standing row in it. Change no row of the register; the main session writes outcomes back.

### 2.7 Costs, in round figures

- Words, captions, alts and specification rows: under 1,000 bytes each on the page.
- A new plate drawn in HTML and SVG: 5,000 to 40,000 bytes. A new chart plate: 15,000 to 40,000 bytes.
- A new export (a PNG or PDF beside the guide) costs the page only its link.
- A change to a shared file (the shell, `kit.css`, a renderer, a font file) touches every chapter or export that uses it, and each must be proved again; say so in the Cost cell.
- A change to an approved export means its whole chapter's run order is rerun and every other export proved byte for byte.

### 2.8 Chapter 02's writing rules, in brief

Every word the brand publishes, and every word you propose, follows these. The full text with worked examples is `work/handoffs/phase-2/20261106_Voice-Writing-Rules.md`.

- Plain, spoken prose in full sentences, the way you would explain something to a neighbor. Name who acts, in active voice.
- Vary sentence length. Join thoughts with because, so, when and once.
- Open with a fact or a step the reader can use. Give the point without a reveal. Stop when the facts stop. End on a step with its date, never on a slogan.
- Say what a thing is. No "X, not Y" and no "not X but Y". No matched pair of short phrases set side by side (a hinge headline such as "The zoning code & the rent." is the one exception, under chapter 04's rules). No run of negatives. No rhetorical triplet. No run of sentences built on one frame.
- No stacked nouns, no verb hidden in a noun, no hedge beyond the one grade verb the evidence calls for, no intensifier (really, truly, simply, just), no corporate verb (leverage, underscore, reflect), no exclamation point or cheering, no adjective larger than its evidence.
- No em dash. Months as words. Numbers under ten spelled out in prose. A true minus sign.
- Quote the locked lines exactly. Explain a term at first use. Label what is invented with "Illustrative" beside it. Give every public policy statistic its publisher, table, period, geography, retrieval date and qualification. A title claims only what its evidence holds, with a verb matched to the evidence grade. Keep a period whole across an inauguration. Name parties in words, in the ink of the text, never in red or blue. Say what an ID refers to. Use the neutral name for a contested policy.

Your own notes follow the same rules: plain words, active voice, no em dashes.
