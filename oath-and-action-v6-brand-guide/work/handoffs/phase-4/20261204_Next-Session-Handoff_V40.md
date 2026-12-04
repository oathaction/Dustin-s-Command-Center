# Handoff for the next session: Oath & Action Edition 06 (fortieth handoff, December 4)

Written December 4, 2026, at the close of chat 14c. A new session reads `CLAUDE.md`, then its start-of-session list, then this note. It replaces `work/handoffs/phase-4/20261202_Next-Session-Handoff_V39.md`. V5's sections 3 to 5, section 3 of V8 to V39, and section 3 below hold together. This chat logged DR-365 to DR-390 and the calls D4-944 to D4-1003 (the board builder's D4-944 to D4-970, the editor's D4-971 to D4-977, the main session's D4-978 to D4-1003); the change ledger runs to C-240 (C-241 is next). The next chat is chat 14d (work tracker row `c13d`).

## 1. Where things stand

Phase 4 is active (Gate 3, G3-01 to G3-09). Chat 14c ran on December 4 on "Oath & Action Brand Polish - Round 2" from the first message; the three key tests passed at 15:55:33 UTC (D4-979). The strict build matched V39's page of record exactly (D4-980).

**The chapters page as version 17** (DR-364): published privately at https://claude.ai/artifact/9pWY47rkVa8N2SFwAPExTF (version 1796400416-b95e, sequence 17), titled "preview of chapters 01 to 23 and 26", with the 50 files its export lines open under `exports/`. Its text and files were read by script first, the pictures on a contact sheet; every export's SHA-256 matches its file. The page of record is kept as `work/boards/phase-4/chat-14c/20261204_Guide-Preview-V17.html` with its build report (C-238).

**Phase 4 board 2**: `work/boards/phase-4/board-2/20261204_Phase-4-Board-2.html`, built by `work/build/scripts/phase-4/board2_build.py`, published privately at https://claude.ai/artifact/1MKuzzmfofDuT9LA2pZ1k8 (167 files). Three agents built it under `work/handoffs/phase-4/20261204_Chat-14c-Brief.md`: the editor (the proposal words W1 to W8 and W5b, a read of the board's text with 46 fixes, and five words for the creative director's fixes), the board builder (the board, every sketch in scratch, a fix turn and a short second pass) and the creative director (first score Craft 3, Clarity 4, Brand 4, Usefulness 3, Evidence 3, Accessibility 3; rescore Craft 3, the rest 4; second pass, all six at 4). Two recommendations changed during the build, each on a measure: B3 (L8 inside the shared safe area sat on S04's "80%", so L8 leaves upright frames) and B8 (approved chapters 16 and 20 hold fewer than four examples, so "hold every chapter to the limits" would have failed them).

**Dustin's answers** (all as recommended; the eleven that change settled work by name, D4-1001):

| DR | Item | What it sets |
|---|---|---|
| DR-371 | A1 | Chapters 22 and 23 approved as built, with A22 to A43; they join the settled list with only the changes below |
| DR-372 | A2, by name | Plain headlines on every card; B only in the avatar; a hinge card per series is a Phase 5 option |
| DR-373 | A3 | S04 on a phone takes version B; Rule 23.13's sentence and "Source line" row change; W8 under the frame |
| DR-374 to DR-376 | A4 to A6 | A36 stays; the welcome emails stay; posts stay 4:5 |
| DR-377 | A7 | Helvetica and Arial now; Inter weighed at Phase 5 |
| DR-378 | A8 | Measure notes become legend lines under their frames (W3) |
| DR-379 | A9 | PR-M1 part 2 in chat 16 |
| DR-380 | B1, by name | Chapter 16's storyboard takes A38's opening and dated ending; A38's cues take W1 |
| DR-381 | B2, by name | A21: numbered keys and legend, S04 at scale 2.4, the upright frame inside the shared zone |
| DR-382 | B3, by name | L8 off upright video frames; on landscape frames from y 18, wholly above y 54; Rule 12.3's new sentence |
| DR-383 | B4, by name | A01's alt and three-line source line; switch names in chapters 16, 20 and 21; `geometricPrecision` in scaled views |
| DR-384 | B5, by name | Chapter 20's file names with contextual alternates off |
| DR-385 | B6, by name | Chapter 19: 2.3.1's move stands; 1.4.2 takes W2, its rules 16.13 and 17.3 |
| DR-386 | B7, by name | S17's new title; S95's card line and post words (W5b) after an evidence reading; the chart kit's default folder `$TMPDIR` |
| DR-387 | B8, by name | Rule 01.9: a step counts; under four examples each from a different domain; one in four from four on |
| DR-388 | B9, by name | Rule 05.1: an approved chart placed whole, or a platform's layout, measured and reported |
| DR-389 | B10, by name | `forced-color-adjust: none` on `.oa-app-art` |
| DR-390 | C1 | The low items' defaults |

The words for each are in `work/handoffs/phase-4/20261204_Chat-14c-Editor-Notes.md` ("Words for the board", "### W5b" and "Words for the CD's fixes"), and the files each fix goes into are in the register's chat 14c section.

**The page of record is unchanged:** commit c1f320f7's guide inputs, 14,646,880 bytes, 444 rules, 842 specimens, its four-width check passed in chat 14b (D4-942). No chapter, specimen, generator, renderer, spec, plate or export changed in chat 14c.

**Published this chat:** the chapters page as version 17 and board 2, both private. The work tracker (https://claude.ai/artifact/57na3V5WrhNayPNYxXLaHA): row `c13c` done, row `c13d` added.

## 2. Next, in order: chat 14d

### A. Opening
On "Oath & Action Brand Polish - Round 2", chosen in the environment menu before the first message: `get_environment` first, then fetch the branch, V11's three setup steps, the three key tests and a strict build matching section 1's figures. Copy `work/build/scripts/phase-4/browsers_gate.sh` into scratch and prove it. Write the chat's brief on the form of `work/handoffs/phase-4/20261201_Chat-14b-Fix-Brief.md` (one writer per file, the lock, the owners table), with this chat's scratch path.

### B. Board 2's apply pass (DR-371 to DR-390)
Each answer changes only what it names; a diff that moves anything else in an approved chapter is a fault to stop on (V36). A lean team, as the work divides by file:
- **The editor**, every word: Rules 01.9 (W6 and the sentence for units under four examples), 05.1 (W7), 12.3 (B3's sentence), 16.10 (W1's rows, caption and alt), 23.13 (version B's sentence and "Source line" row, W8), chapter 19's 1.4.2 (W2), Rule 22.2's Wordmark row (PR-S3), `s22_files()` (CD2-S1), A38's cues (W1; a cue saying what S04's two labels mean), A01's alt and source line, S17's title, S95's card line and post words, the switch names for chapters 16, 20 and 21.
- **An engineer**, the kits: A21 (DQ-4's keys, S04 at scale 2.4, the shared zone), L8 off upright frames and from y 18 on landscape frames in A21 and A38, version B into Rule 23.13's plate with its caption files, legend lines for the measure notes (`est_tag`), A38's key 2 (CD2-S2), `geometricPrecision` in scaled views, `forced-color-adjust: none` on `.oa-app-art`, A36's cut extended to "Chart:", the chart kit's S17 and S95 and `oa-chart.mjs`'s default folder, A01's rebuild, version B's files named in the manifest. Every approved chapter's export not named by an answer stays byte for byte; prove it.
- **A design director**, the generators' layout: the legend lines, Rule 23.13's plate with version B, Rule 16.10's plate (its 0:50 cell holds the step's five lines at 19 px, as board 2's sketch drew it), chapter 20's file names.
- **The evidence reading**: S95's W5b words against S95's spec, its table and S19's note, and S17's new title against the record, before either lands (DR-386); the same reader signs A21's S04 at scale 2.4 (a chart a fix touches), as chat 14b's evidence reader signed chart words (V39).
- Then the strict build, the quick check and the four-width guide check without screenshots on a clean worktree of the final commit, the chapters page as version 18 with its exports (any new or renamed export joins `exports/`), the register, the ledgers and handoff V41.

### C. Then chat 15
Chapter 24 (the report) and chapter 25 (print and presentation), from chat 15a's specifications (`work/handoffs/phase-4/20261201_Chat-15a-Handoff-For-Chat-15.md`, section 5), their review, the fix pass and Phase 4 board 3. CR-11 (A43's Type 3 Inter) joins chat 15's PDF work.

## 3. Working notes added this chat

- **The right environment again.** Round 2 from the first message; the keys answered, though this chat needed none.
- **A one-line "as recommended" on a board with named items.** Take it for the items that change nothing settled, and ask for the named reply for the rest, with the exact line to paste (D4-1001). Dustin gave it in one message.
- **Publish from files inside the working folder.** `publish_files` sent the guide (14.6 MB) and its 50 exports in one call; the client may refuse a path outside the working folder, so the page of record is copied into the repository first. The host adds a 364-byte wrapper to `index.html`; `list_files` gives every file's SHA-256 to check against the local files.
- **The working branch is the repository's default branch,** so no pull request opens against it (D4-984).
- **Read the board yourself before any review.** The main session's read of the first draft's panel against the settled list took minutes and found two slips the builder missed.
- **Run the words reader and the creative director side by side** on a first draft, then give the builder both reports in one fix turn.
- **When the words depend on a measure, let the builder measure first.** "L8 measures" and "Rule 01.9 counts" went into the builder's notes before the editor wrote B3 and B8, so the two worked in parallel.
- **A recommendation can fail approved work by arithmetic.** B8's first form would have failed chapters 16 and 20; count every chapter a rule reading touches before recommending it.
- **A short qualification can be untrue of the one example a card names.** W5's "Sentences of more than one year." failed Massachusetts' own footnote; read every footnote of the figures a card names.
- **Snapshots chase agents.** The stop hook asked for a commit at every reply while the builder wrote; commit and push each time, as before.
- **Context.** This chat ran three agents (the editor with five turns, the board builder with four, the creative director with three) and published two pages; it hands off after logging the answers.

## 4. Starting prompt for the new chat

```
I'm continuing the Oath & Action Edition 06 brand guide rebuild. All work is on the branch claude/friendly-brahmagupta-tonmfa in the oathaction/Dustin-s-Command-Center repo, in the folder oath-and-action-v6-brand-guide/. Fetch that branch and work from it. Keep committing and pushing to it unless I say otherwise.

Phase 4 is active. Chat 14c published the chapters page as version 17 and Phase 4 board 2, and I answered board 2 (DR-371 to DR-390). This is chat 14d, as handoff V40 sets it: board 2's apply pass, the evidence reading of S95's new words, the quick check and the four-width guide check, then the chapters page as version 18.

Before you do anything else, read these in order:
1. oath-and-action-v6-brand-guide/CLAUDE.md (the studio rules), then its start-of-session reading list: the decision log (from "## Gate 3, approved by Dustin" to the end; read the DR rows and the last chat's main-session rows in full and search the rest), the change ledger (to the last C row), the open questions, and the Gate 3 report (work/ledger/20261120_Gate-3-Report.md), sections 9 and 10.
2. oath-and-action-v6-brand-guide/work/handoffs/phase-4/20261204_Next-Session-Handoff_V40.md, then section 3 of V5 to V39's handoffs, the chat 14b fix brief (work/handoffs/phase-4/20261201_Chat-14b-Fix-Brief.md, the form for this chat's brief), the chat 14c editor's notes (work/handoffs/phase-4/20261204_Chat-14c-Editor-Notes.md: the words for every answer), board 2 (work/boards/phase-4/board-2/20261204_Phase-4-Board-2.html: read its decision cards by script, not whole), the chapter 22 and 23 specs (work/handoffs/phase-4/20261125_Chapter-22-23-Specs.md), the application kit's README (work/build/app-kit/README.md), Master Brief sections 6, 16, 18 and 22, and the deferred fixes register (work/ledger/20261116_Deferred-Fixes-Register.md): the sections for chats 14b and 14c.

This session should run on the "Oath & Action Brand Polish - Round 2" environment (DR-300). Data keys are saved there: the api.data.gov key for api.open.fec.gov and api.congress.gov, and the Census key as CENSUS_API_KEY. Test each with one request before use. Never ask me to paste a key into the chat.

Nonpartisan means one standard of evidence for everyone, with findings reported as the record shows them, even when they fall more on one side (DR-93). Never manufacture balance.

Settled and not to be changed: the Civic Line icons (DR-144) with the redraws and new drawings I approved (DR-156 to DR-182, DR-207 to DR-211, DR-216, DR-217); Reforms R-01 and R-02 like every other reform (DR-223); the atlas visual system (DR-36); the chart system (Explainer on Newsprint with diverging pair B, DR-52 to DR-61); the chapter 14 coverage plan and build order (DR-62, DR-63); the chart rules of DR-64, with DR-255's one exception; chapter 02's writing rules (DR-73 to DR-83); chapters 13, 14 and 15 as approved at Gate 3, chapters 16, 20 and 21 as approved on board 1 (DR-329), and chapters 22 and 23 as approved on board 2 (DR-371), each with only the changes my answers make by name; and every answer I have given from DR-95 on, including DR-225 to DR-390, my Gate 3 decisions and my board 1 and board 2 answers. Size allocations move as content needs; only the page's 16 MB is fixed (DR-271).

Phase 4 covers these channels by name, each with its own applications and specifications (DR-292): Substack, X (Twitter), Threads, Instagram, YouTube, TikTok, LinkedIn and my own website.

Every fix flagged and not made goes into the deferred fixes register before you hand off (DR-282). I will run a final finishing pass from it when the guide is complete.

The guide stays one file.

The bar for everything: a finished product that looks like it was made by the best branding and design firm in the world. Use specialized agents, red team reviews and the creative director's scoring, as the handoffs describe.

How to work with me:
- Ask me the questions a good analyst would ask, post a short plan, and wait for my go before building anything new.
- Make routine calls yourself and log them.
- Show me boards to review at each stage.
- End every reply with a change log: files created, files modified, and where they live.
- Follow the writing rules in CLAUDE.md and chapter 02. No em dashes.
- Never touch source/ or anything I didn't name.
- Move as fast as quality allows, keep agent runs lean since I am on paid credits, and tell me when this chat should hand off to a new one.
```

## 5. Change log of this chat

**Created**
- `work/handoffs/phase-4/20261204_Chat-14c-Brief.md`; the notes `20261204_Chat-14c-Editor-Notes.md` and `-Board-Builder-Notes.md`; the creative director's `20261204_Chat-14c-CD-Board-Review.md`; this handoff
- `work/build/scripts/phase-4/board2_build.py`; `work/boards/phase-4/board-2/20261204_Phase-4-Board-2.html` and its `img/` folder (166 WebP)
- `work/boards/phase-4/chat-14c/20261204_Guide-Preview-V17.html` and `20261204_Build-Report-V17.json`

**Modified**
- `work/ledger/20261020_Decision-Log.md` (DR-365 to DR-390, D4-944 to D4-1003), `20261020_Change-Ledger.md` (C-238 to C-240), `20261116_Deferred-Fixes-Register.md` (the chat 14c section)
- Outside the repository: the chapters page as version 17, board 2 (new), the work tracker's rows `c13c` and `c13d`

All commits are on `claude/friendly-brahmagupta-tonmfa`, pushed. `source/` and `deliverables/` are unchanged.
