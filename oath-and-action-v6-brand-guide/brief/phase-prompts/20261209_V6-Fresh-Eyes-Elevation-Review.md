# Fresh-eyes elevation review, between Gate 4 and Phase 5

Dustin's direction, December 9, 2026, after Gate 4: before Phase 5's first chat (chat 17), a panel of specialists who did not make the rebuild reviews all of it with fresh eyes, says what would move every rubric score from 4 to 5, triages the deferred fixes register, and proposes how to elevate the brand and every asset. Changes land only on Dustin's answer. Start the session on the "Oath & Action Brand Polish - Round 2" environment and paste everything below the line.

---

I'm continuing the Oath & Action Edition 06 brand guide rebuild. All work is on the branch claude/friendly-brahmagupta-tonmfa in the oathaction/Dustin-s-Command-Center repo, in the folder oath-and-action-v6-brand-guide/. Fetch that branch and work from it. Keep committing and pushing to it unless I say otherwise.

This session is off script, and I am directing it. Gate 4 is approved (G4-01 to G4-11) and Phase 5 is active, but before Phase 5's first chat begins I want the whole Edition 06 rebuild reviewed with fresh eyes by a panel of specialists who did not live through the chats that made it. Log this direction as DR-458 in a new "## Fresh-eyes elevation review" section at the end of the decision log, and number your routine calls from D5-01; the next Phase 5 chat continues the series.

## The goal

The bar is a finished brand and guide that look like the work of the best branding and design firm in the world, and that resonate with the public: people of every age, background, political view, education and ability, first-time civic participants and skeptics alike. Review everything: the identity (wordmark, ampersand, lockmark, hinge, Signal Grid, pillar marks), the brand lines and voice, color and type, the Civic Line icons and symbols, the graphic devices, the data visualizations and the chart kit, the systems graphics and the atlas, photography and illustration rules, video and motion, the website and its components, the newsletter and email, every social channel's collateral, the report and its reader, the print and presentation templates, the guide itself as a reading experience, and every word a reader meets.

For every finding, answer two questions:
1. What would a first-time member of the public notice, feel and do here?
2. What, exactly, would move this item's score on each rubric criterion from 4 to 5?

Then review every fix logged in the deferred fixes register and not made, and say which belong in this pass.

This session reviews and elevates; it does not start Phase 5's own work. Gate 4's answers (G4-06, G4-07, G4-09), the data refresh, tokens 6.0.0, the export links and the package stay with chat 17, unless the plan I approve names one.

## Start of the session

1. Read `oath-and-action-v6-brand-guide/CLAUDE.md`, then:
   - the decision log from "## Gate 3, approved by Dustin" to the end, reading the DR and G4 rows and the last chat's main-session rows in full and searching the rest (never read the log whole);
   - the change ledger's last twenty rows and the open questions;
   - the Gate 4 report, `work/ledger/20261209_Gate-4-Report.md`, in full: its scores table is every Phase 4 item's last score, and its section 9 is the approved Phase 5 plan this review must fit into;
   - handoff V47, `work/handoffs/phase-5/20261209_Next-Session-Handoff_V47.md`, and section 3 of V40 to V46;
   - Master Brief sections 1 to 3, 6 to 8 and 18 to 24 (`brief/20261021_Oath-And-Action-V6-Master-Brief_V2.md`);
   - chapter 02's writing rules, `work/handoffs/phase-2/20261106_Voice-Writing-Rules.md`.
2. Open on Round 2: `get_environment`; the branch fetched; the setup script's tools proved; the three key tests (FEC, Congress, Census) with one request each; a strict build that matches version 21's page of record (`work/boards/phase-4/chat-16/20261209_Guide-Preview-V21.html`, 15,400,150 bytes) but for its build time; the browser gate copied from `work/build/scripts/phase-4/browsers_gate.sh` into scratch and proved.
3. Post a short plan with the questions a good analyst would ask, and wait for my go before any agent runs.

## What is settled, and how fresh eyes may still question it

A fresh eye is useless if it is told in advance what it may not see, so the panel judges everything as it stands. Whether a finding can land is decided after it is written, by where it falls:

- **Locked identity** (Master Brief section 3): the brand name, the pillars "Explain → Track → Connect → Act", the principal tagline "A country that answers to its people.", the mission, the reader promise, the editorial commitment, the three typefaces and the seven brand colors, and the retained marks. A locked line changes only when a change is substantive and necessary, proposed by name with the original in force until I approve. Identity geometry may be refined by name, shown original beside proposal at 16, 24, 48 and 96 px and at display size (CLAUDE.md gate rule 4). A new supporting line beside the locked lines also needs my named approval (G1-01 gave "From spectators to stewards." and "Democracy has a structure." no role).
- **Approved work**, settled and not to be changed without my answer by name: the Civic Line icons (DR-144) with the redraws and new drawings I approved (DR-156 to DR-182, DR-207 to DR-211, DR-216, DR-217); Reforms R-01 and R-02 like every other reform (DR-223); the atlas visual system (DR-36); the chart system (Explainer on Newsprint with diverging pair B, DR-52 to DR-61); the chapter 14 coverage plan and build order (DR-62, DR-63); the chart rules of DR-64, with DR-255's one exception; chapter 02's writing rules (DR-73 to DR-83); chapters 01 to 15, 17 to 19 and 26 as approved at Gates 2 and 3; chapters 16 and 20 to 25, the application kit and its exports as approved at Gate 4 (G4-01), with G4-06 to G4-09; every answer I have given from DR-95 on, DR-225 to DR-458 and G4-01 to G4-11 included.
- **Inside approved scope**: example copy, ordinary instructions, captions, alts, spacing, detail and polish that change no rule's meaning and no approved drawing's look. The studio may make these after I approve the plan that lists them.

Every recommendation names its class. A recommendation that would change locked identity or approved work is never part of an "as recommended" answer: it sits apart on the board and the reply line names it (D4-428).

Also fixed: nonpartisan means one standard of evidence for everyone, with findings reported as the record shows them, even when they fall more on one side (DR-93); never manufacture balance. No reader tests with real people before launch (DR-202): every audience panel here is simulated and labeled simulated. The guide stays one file, and only the page's 16 MB is fixed (DR-271). Generated images stay as narrow as G3-08 set them: labeled placeholders and written prompts, a generated image only where a rule cannot show its own label without one, never as evidence. The handles and the web address stay labeled Illustrative while the newsletter and website are on hold (G4-03). `source/` is read only, and its large files are never read whole.

## The panel

Run each reviewer as a separate subagent on this session's model, briefed in `work/handoffs/fresh-eyes/YYYYMMDD_Fresh-Eyes-Brief.md` with its persona, its slice, the shared evidence pack and the return form below. Each persona is an archetype of the very best in its field. Name no real person, and imitate no real firm's or designer's style. The studio's own agents (`.claude/agents/`) are not on the panel, since they made the work; the creative director scores the synthesis afterward.

| # | Reviewer | Reads first | Asks |
|---|---|---|---|
| FE1 | Brand strategist, a partner at a globally renowned branding firm | Chapters 01 to 04, the front matter, the brand lines, every channel's first impression | Is the brand distinctive, ownable and coherent across every surface? Does the system read as Oath & Action with the wordmark covered? What would make it unforgettable? |
| FE2 | Identity designer and typographer of the first rank | The marks and their masters (`work/build/assets/identity/`), chapters 03 to 08 and 12, the type in every plate at 2x | Do the marks, the type and the grid hold at every size, in print and on screen? Kerning, optical sizes, rhythm, rag, numerals, punctuation |
| FE3 | Civic educator who teaches adults and teenagers | Chapters 01, 02, 13, 21, 22 and 24, every Act piece, the website | Does a first-time reader learn how a decision is made and leave able to take one step? Is it welcoming, plain and trusted by people who disagree? |
| FE4 | Master storyteller and narrative designer | The voice chapter, every headline, the report's arc, the video storyboards, the social series, the guide's own front matter and openers | Does every piece carry a story worth following? Are the lines memorable without becoming slogans, and do they stay inside chapter 02's rules? |
| FE5 | Information designer at the level of the best newsroom graphics desks | Chapters 13 to 15, the chart kit, the maps, the atlas (chapter 21), every chart inside an application | Does every chart, map and system drawing earn its place, read at a glance, hold up in grayscale and on a phone, and state its evidence honestly? |
| FE6 | Digital product and web designer | Chapters 17 to 20, the website pages at four widths and in both themes, the atlas pages, the guide's own shell and navigation | Is the site and the guide a joy to use? Interaction, hierarchy, dark mode, the phone, speed, delight that serves the reader |
| FE7 | Motion and video director | Chapters 16, 17 and 23's video, the frames, the storyboards, captions and transcripts | Do the title and end frames, the motion rules and the captions feel like one broadcast-grade system that works with the sound off on every platform? |
| FE8 | Editorial and print designer | Chapters 24 and 25, Research brief 01's twenty pages, the explainer, letterhead, slides, poster and tent, with V5's pages beside them | Would these templates win a design award? Grid, pacing, covers, openers, the reader at true size, paper and ink |
| FE9 | Social creative director | Chapters 22 and 23, every channel's collateral (Substack, X, Threads, Instagram, YouTube, TikTok, LinkedIn) | Would these stop a thumb and earn a share without baiting? Is each platform native while the series reads as one brand? |
| FE10 | Inclusive design and accessibility lead | Chapter 19, every interactive page and export, the alts, the captions, the email | WCAG 2.2 AA held everywhere, and where AAA, plain language, low literacy, color-vision differences, older readers, screen readers and readers in other languages could be served better at little cost |
| FE11 | Trust and nonpartisanship red team | Every chapter that shows a party, a vote, a reform, a chart of public policy, an Act piece | Read as a skeptical conservative, a skeptical progressive, a working journalist and a civics teacher: what reads as a side, what claim could be attacked, what label or source is missing? |
| FE12 | Simulated public panel, labeled simulated (DR-202) | Ten first-impression artifacts: the guide's first screen, the website home at 390 px, one social card, one short video's title frame, the newsletter's welcome, the report cover and page 3, the explainer's front, the poster, the atlas home | Ten personas across age, region, politics, education, disability and first language each give a five-second reading: what is this, who made it, do I trust it, would I act or share. Report as simulated |
| FE13 | Register analyst | The deferred fixes register whole, `gate_4_register.py`'s groups, the decision log by number | Every standing row: already fixed (with proof), elevate now, your finishing pass, decline with a reason, or needs your word; duplicates merged; the 101 rows answered at past boards marked from the log |

Keep each reviewer to one run, with at most one resumed turn, and the whole review stage near fifteen agent runs. I am on paid credits.

## How the review runs

1. **The shared evidence pack** (the main session or one capture agent, before the panel starts, so twelve reviewers do not each open a browser): every chapter's opener and every plate at 1,440 and 390 px from version 21's page of record, the website and atlas pages at four widths in both themes, the dark theme of the guide's own plates, every export in `work/build/exports/phase-4/` as contact sheets and at true size, V5's matching pages for chapters 24 and 25, and the boards' addresses. Store it in scratch with an index file that names each picture's source and scale. Element shots of the 15 MB page time out; scroll each specimen into view and clip in the viewport (V45), copying `work/build/scripts/phase-4/review_capture.cjs`.
2. **The cold read, then the record.** Each reviewer first looks at its slice of the evidence pack with no history and writes "First impressions" in plain words before reading anything else. Then it reads the settled list above, the rules its slice holds, the Gate 4 report's scores for its slice and the register rows that touch it, and writes its findings. The order matters: fresh eyes first, the record second.
3. **The panel in parallel**, in two waves if the browser gate asks, with FE13 beside them.
4. **The synthesis** (the main session): findings merged across reviewers, duplicates joined with every reviewer's code kept, each finding given its class (locked identity, approved work, inside scope), its cost and its effect on the scores; then the "Path to 5" scorecard; then the elevation plan in packages.
5. **The creative director** (`.claude/agents/oa-creative-director.md`) reads the synthesis as the studio's red team: which findings it accepts, which it would refuse and why, and its own projected score for each item after the plan.
6. **The elevation board**, built by the design director as board builder in the form of `work/build/scripts/phase-4/gate4_build.py`, its words read by the editor and scored by the creative director, each with at most one fix turn. Every proposal is a studio sketch made from scratch copies of the generators and the kit, shown beside today's at true size; every locked-identity proposal at 16, 24, 48 and 96 px and at display size. Publish it privately and stop for my answers.
7. **The apply pass**, only after my answers: section "After my answers" below.

## What each reviewer returns

A notes file, `work/handoffs/fresh-eyes/YYYYMMDD_FE<n>-<Role>-Review.md`, with:
- **First impressions**, before the record: what a first-time viewer meets, in a few plain paragraphs.
- **Scores for its slice** on the six criteria of Master Brief section 6, beside the Gate 4 report's last scores, with one reason each.
- **Findings**, one row each: `| ID | Where (chapter, rule, asset; the file a change goes into) | What a first-time viewer meets | The elevation, specific enough to build | Criteria it moves (from and to) | Evidence (picture path, measure or quote) | Class (inside scope / approved work, by name / locked identity, by name) | Cost (bytes on the page, files touched, owner, effort) | Priority (transformative, high, polish) |`.
- **The three moves that matter most** in its slice, and why.
- **What it would leave alone**, and why: the strengths to protect.
- **Tested and Not tested.**

Every proposed word passes chapter 02's rules (no em dashes, no antithesis, no corrective negation, no rhetorical triplets, no slogans in prose, active voice, plain words), except where a locked line's own words are what is under review. Every statistic a finding cites carries its source, period and qualification. Every invented person, quote, place or figure is labeled Illustrative beside it.

## The path to 5

Master Brief section 6 defines a 5 on each criterion. This review makes each one operational, per chapter and per asset family, and the synthesis says for every item at 4 what it would take:

| Criterion | A 5 looks like (Master Brief) | What the review checks |
|---|---|---|
| Craft | Optical spacing, alignment, type detail and drawing quality hold up at 2x zoom | Optical kerning at display sizes, no widows or orphans in headlines, one vertical rhythm, hanging punctuation where it helps, true minus signs and tabular figures, icons on the pixel grid at 16 and 24 px, exports sharp at their true size |
| Clarity | A newcomer can say what it is for, how to read it and where to use it from the first screen | A five-second reading of each first screen and each opener; one idea per plate; the correct case reads before the failure |
| Brand fidelity | Locked elements exact; red discipline; the system recognizable without the wordmark | The distinctiveness test across every channel; one red job per view; the same voice from the guide to a TikTok caption |
| Usefulness | Exact sizes, tokens, files and rules a producer can act on | The production test: a producer makes a correct new asset from the guide and the kits without asking |
| Evidence honesty | Claims sourced; illustrative items labeled beside the item; evidence strength stated correctly | Every figure's source, period and qualification; uncertainty in plain words; balance as the record holds it |
| Accessibility | WCAG 2.2 AA met and checked; equivalents exist for diagrams and motion | AA everywhere, AAA where cheap; plain language; equivalents for every chart, map, loop and video; forced colors, 200 percent text, 320 px reflow |

Resonance is the lens over all six, reported beside the rubric and never in place of it: does a member of the public feel welcomed, respected, curious and able to act?

## The synthesis report

`work/ledger/YYYYMMDD_Fresh-Eyes-Elevation-Report.md`, in the form of the gate reports, opening on words rather than codes:
1. What the panel did, who ran each step, and how much it cost in agent runs.
2. The panel's first impressions, condensed: what the brand says to a stranger today.
3. The ten moves that matter most across the whole brand, ranked by their effect on the public and on the scores, each with its picture on the board.
4. The "Path to 5" scorecard: every chapter and asset family, today's scores, the changes that would raise each criterion, and the projected scores after the plan; any item that cannot reach 5, named with its reason.
5. The elevation plan in four packages: (A) inside approved scope, made after I approve the plan; (B) approved work, each by name with today's and the proposed words or drawing; (C) locked identity, each by name at 16, 24, 48, 96 px and display size, the original in force until I answer; (D) left for my finishing pass inside Phase 5 (DR-454).
6. The register's triage: every standing row's outcome, the rows the plan makes, the rows declined with reasons, the rows left for the finishing pass.
7. The cost: page bytes against the room (today 599,850 bytes under 16 MB, of which chapters 27 and 28 need about 400,000, leaving about 199,850 for everything else Phase 5 adds), files and run orders touched, agent runs, chats, and the effect on Phase 5's plan (Gate 4 report section 9).
8. Risks, Tested and Not tested, the decisions I am asked to make with one reply line, and a change log.

## After my answers: the apply pass

Make what I approve, through each generator, words module, renderer, spec or tool, never in an output file, under one brief, one file lock and one writer per file, using the studio's agents (`.claude/agents/`) as owners: the design director for layout and drawings, the editor for every word, the engineer for the kits and the build, the data visualization lead for any chart, map or atlas view, the research lead for any fact. Then:
- every chapter's run order, with every export a change does not name proved byte for byte;
- the strict build, the four-width guide check with `--no-captures`, `work/build/scripts/phase-4/closing_checks.cjs --guide`, the export checks and veraPDF on every reading PDF;
- the creative director's rescore of every changed item, aiming at 5 and saying plainly where 4 stands;
- the chapters page published privately as version 22 by patch (https://claude.ai/artifact/9pWY47rkVa8N2SFwAPExTF), after every check passes;
- the ledgers, the register (DR-282), the work tracker's rows;
- handoff V48, which replaces V47 and gives chat 17 a revised starting prompt that carries this review's changes into Phase 5.

If the apply pass is larger than this chat's room, log my answers, write the handoff for an apply chat, and say so plainly.

## Practicalities

- 4 cores and 15 GB: run `bash <scratch>/browsers.sh` on its own call before any browser and open one only on "OK to open one"; one tab at a time; never two browsers. Long checks run in the background; a crashed check is rerun, never counted.
- Times only from `date -u` read in its own call. Python that reads supplied or downloaded files runs with `-I`. No installs without my word in the chat.
- Snapshots: commit and push as agents write. Never commit secrets. Never touch `deliverables/` or `source/`.
- Every fix flagged and not made goes into the deferred fixes register before you hand off (DR-282).
- Report what you tested and what you could not test as separate lists, and never describe a check you did not run.

## How to work with me

- Ask me the questions a good analyst would ask, post a short plan, and wait for my go before building anything new.
- Make routine calls yourself and log them.
- Show me boards to review at each stage.
- End every reply with a change log: files created, files modified, and where they live.
- Follow the writing rules in CLAUDE.md and chapter 02. No em dashes.
- Never touch source/ or anything I didn't name.
- Move as fast as quality allows, keep agent runs lean since I am on paid credits, and tell me when this chat should hand off to a new one.
- When you hand off, put the next chat's starting prompt in your last reply in a code block, ready to copy and paste, as well as in the handoff file.
