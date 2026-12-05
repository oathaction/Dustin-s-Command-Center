# Handoff for the next session: Oath & Action Edition 06 (forty-first handoff, December 4)

Written December 4, 2026, at the close of chat 14d, and revised in place early on December 5 after Dustin's by-name answers (D4-1086). A new session reads `CLAUDE.md`, then its start-of-session list, then this note. It replaces `work/handoffs/phase-4/20261204_Next-Session-Handoff_V40.md`. V5's sections 3 to 5, section 3 of V8 to V40, and section 3 below hold together. This chat logged DR-391 to DR-399 and the calls D4-1004 to D4-1086 (the main session's D4-1004 to D4-1040 and D4-1079 to D4-1086, the design director's D4-1041 to D4-1050, the editor's D4-1051 to D4-1063, the engineer's D4-1064 to D4-1074, the evidence reader's D4-1075 to D4-1078); the change ledger runs to C-249 (C-250 is next). The next chat is chat 15 (work tracker row `c14`).

## 1. Where things stand

Phase 4 is active (Gate 3, G3-01 to G3-09). Chat 14d ran on December 4 on "Oath & Action Brand Polish - Round 2" from the first message; the three key tests passed at 18:30 UTC (D4-1005), and the opening strict build matched version 17's page of record but for the colophon's build time (D4-1006).

**Board 2's apply pass** (DR-371 to DR-390, the plan DR-391 to DR-395): one brief, `work/handoffs/phase-4/20261204_Chat-14d-Brief.md`, and four owners under one lock: the evidence reader (E1 to E5, all passed: S95's W5b words, S17's title, W1's facts, the cue for S04's two labels, A21's S04 at scale 2.4), the editor, one engineer for both kits, and the design director. Every answer landed; the register's chat 14d section lists each as closed, with the files each touched in C-241 to C-244. Two answers needed less than board 2 said: Rule 20.11's plate holds one switch, so no switch names were needed (D4-1026); Rule 12.3's own plate keeps its cell and plate size, drawn at half size (D4-1022).

**The creative director's look** (DR-394, `work/handoffs/phase-4/20261204_Chat-14d-CD-Look.md`): 8 of 9 changed items at 4 or more on the first look. K4 held at 3 on clarity, since the caption zone's hatch lay over the misheard caption on Rule 16.11's failure plate; the main session drew the zone as an edge (one word in `specs/a21-video-s04.json`) and checked it at twice size, with no second scoring (D4-1031).

**Checks on version 18's commit, 99ae80d0** (clean worktree): the strict build exits 0 with no warning, 14,697,933 bytes, 24 chapters, 444 rules, 842 specimens. The kit's size check passes 188 of 188 files and its export check 131 of 131 views; 32 export files changed, each named by an answer, version A's two left (DR-393), and the other 120 kept their bytes. The four-width guide check without screenshots ran twice. The first run (commit 48826c7b) failed 6, two of them this pass's faults, both fixed (D4-1033): A21's captions lacked the platform mark, and version B's keys drew at 12.88 px at 360 px. The second run passes every test but one, chapter 18's tracker code stage, dark, at 390 px: the check's own reading at 1.73 million px down the page, proved by a 0.625 px nudge and by version 17's identical markup (D4-1034, QC14d-1). DR-389's forced colors were tested after the fact (D4-1040): every kit frame holds; a chart inside a frame takes the chart kit's own forced-colors style (QC14d-2, low). Allocations: chapter 16 at 288,298 of 300,000, chapter 22 at 352,945 of 386,000, chapter 23 at about 794,000 of 875,000; chapters 20 and 21 stand over theirs as before (D4-1030).

**The page of record** is commit 9418b225's guide inputs, version 19, kept as `work/boards/phase-4/chat-14d/20261205_Guide-Preview-V19.html` with its build report and check run (D4-1084); version 18's page and both of its check runs stay beside it (D4-1037).

**Published this chat**, both private: the chapters page as version 18 (version 1796424862-570e, sequence 18; a patch of `index.html` and the 12 changed exports, every served hash checked, D4-1038) and then as version 19 (https://claude.ai/artifact/9pWY47rkVa8N2SFwAPExTF, version 1796430332-8dd7, sequence 19; `index.html` alone, D4-1084), and the what-changed page beside it (https://claude.ai/artifact/Focqm5WRYP2cuUzkdhtAtM, D4-1039), built by `work/build/scripts/phase-4/chat14d_what_changed.py`. The work tracker (https://claude.ai/artifact/57na3V5WrhNayPNYxXLaHA): row `c13d` done, row `c14` noting the open questions, and its footer dated December 4.

**Corrections reported to Dustin:** DR-392's words went into Rule 23.11, where the L8 sentence, the Signature row and the shared safe area live, since the recommendation named Rule 23.12 by mistake (D4-1012); A38 was built once without the lock by a wrong command the main session gave, with bytes equal to the engineer's build (D4-1020); the by-name batch reused the plan's question numbers (D4-1036).

**Dustin's by-name answers** (DR-396 to DR-399, his reply "Chat 14d batch: Q14d-2 to Q14d-4 as recommended, and Q14d-6 as recommended") landed in this chat as version 19 (C-247, C-248). Rule 16.10's failure plate grows its cells with their words, so its name plates show whole at 1,024 px (DR-396); Rule 23.13's title drops "whole" (DR-397); Rule 16.13's poster stays, and L8's minimum on small frames goes to Phase 5 (DR-398); the captions table may break a time before its milliseconds and "Regulations.gov." before ".gov", so it fits its box at 390 and 360 px and no longer scrolls sideways (DR-399). Every export kept its bytes; the strict build has no warning; the four-width check on version 19 shows only QC14d-1, with version 18's numbers (D4-1083). The two changed plates, before and after: `work/boards/phase-4/chat-14d/20261204_Batch-Answers-Before-After.png`.

**Waiting on Dustin, by name: Q14d-7** (QC14d-3). Tracing DD14d-4 found its cause in the shell: `hugFlowing()` in `work/build/guide/shell/guide-shell.js` widens a wide plate's frame by the stage's own overflow and misses the 16 px inset inside it, so content wider than its box sits 16 px into the right margin at 390 and 360 px in nine plates: `s-21-8-failure`, `s-21-9-failure`, `s-21-14-failure`, `s-22-2-failure`, `s-22-3-failure`, `s-22-files`, `s-23-3-correct`, `s-23-files`, and `s-22-9-failure` at 360 px (D4-1080, D4-1085). Recommended: measure the widest content's edge in `hugFlowing()` so every frame keeps both margins; those nine frames grow 16 px on phones, nothing moves at 1,024 or 1,440 px, and the four-width check runs after. The reply line: "Chat 14d: Q14d-7 as recommended."

The creative director's three risks (CD14d-R1 to R3: S95's shorter square plot, the label cues' "its" and "it", S17's title break) and QC14d-2 are for Dustin to weigh; each stays as approved unless he names a change.

## 2. Next, in order: chat 15

### A. Opening
On "Oath & Action Brand Polish - Round 2", chosen in the environment menu before the first message: `get_environment` first, then fetch the branch, V11's three setup steps, the three key tests and a strict build matching section 1's figures (14,698,336 bytes; only the colophon's build time may differ). Copy `work/build/scripts/phase-4/browsers_gate.sh` into scratch and prove it.

### B. Q14d-7, if Dustin answers it
If the starting message carries a line beginning "Chat 14d: Q14d-7", apply it first and nothing else: `hugFlowing()` in `work/build/guide/shell/guide-shell.js` grows a stage by the widest content's right edge against the stage's content box, so the specimen's inset keeps its padding. The shell is shared by every plate, so the strict build and a four-width check follow, and the scan of D4-1085 run again should list none of the nine plates. Chapter 16's crop marks, which sit outside the photograph by design, must not move.

### C. Chapters 24 and 25
From chat 15a's specifications (`work/handoffs/phase-4/20261201_Chat-15a-Handoff-For-Chat-15.md`, section 5, and `20261201_Chapter-24-25-Specs.md`): chapter 24 (the twelve-page report) and chapter 25 (print and presentation), their review, the fix pass and Phase 4 board 3. CR-11 (A43's Type 3 Inter) joins chat 15's PDF work (DR-390).

### D. QC14d-1 before the next four-width check
`guide_check.js` reads chapter 18's tracker stage against a copy drawn near the top of a test page. Before the next full check, an engineer gives the code test a fix that compares the copy at the stage's own depth without failing `c-18-button`, or allows a one-pixel shift at edges only; the check's self-test (`OA_PLANTS`) proves it. If no fix lands, report the same failure with its proof, as D4-1034 did.

## 3. Working notes added this chat

- **Number questions across the whole chat.** The plan asked Q14d-1 to Q14d-4 and the batch restarted at Q14d-2; the ledgers now qualify every one (D4-1036). Carry the count on.
- **Read a rule number in the generator before you recommend it.** `R['23.11']` held the words DR-392 sent to Rule 23.12; one `grep` would have caught it (D4-1012).
- **Check a command's flags before handing it to an agent.** `--page-words` is the chapter generators' flag; `oa-app.mjs` took it as a build and ran without the lock (D4-1020).
- **A view's `min_draw` above 262 px fails the 13 px floor at 360 px.** Upright frames draw at `ROW_MIN`, 262 px, at a 360 px window, and keys size from `min_draw` (D4-1033).
- **A platform's words in a kit frame carry `data-oa-type="platform"`.** The check then reads their size against the floor as it reads A38's (DQ-1, D4-1033).
- **Deep stages and the code test.** At 1.73 million px down the page, a live code stage can differ from its copy by a pixel at edges. Prove it with a fractional nudge in scratch and with the earlier version's markup; never move guide content to pass a run (D4-1034).
- **Publish a new version by patch.** `git diff --name-only` between the two versions' commits, crossed with the page's export lines, gives the files to send; `list_files` after proves each served hash (D4-1038).
- **Captures for a what-changed page.** Copy `review_capture.cjs` and pass the figure list in an environment variable; crop each pair at the band where the rows differ, read from top and foot (`chat14d_what_changed.py`, `changed_band`).
- **Test what the notes list as not tested, when it is cheap.** Forced colors took one script and four plates (D4-1040).
- **Answers can land in the same chat.** With the room raised, Dustin's by-name answers went in here after V41 was written; revise the handoff in place when no chat has started from it (D4-1086).
- **A token with no break point overflows a phone.** A time such as 00:00:01.700 or a web address sets a table's least width; a `<wbr>` between its parts, as `break_code()` does, lets it wrap and changes no character (DR-399).
- **A stage can hide a child's overflow.** Content running past its specimen box inside the stage's padding never trips the shell's widening; compare each `.sx-w` box's `scrollWidth` with its `clientWidth` to find it (D4-1085).
- **Context.** This chat ran four owners and the creative director, two four-width checks and published two pages and three versions of record; it hands off here.

## 4. Starting prompt for the new chat

```
I'm continuing the Oath & Action Edition 06 brand guide rebuild. All work is on the branch claude/friendly-brahmagupta-tonmfa in the oathaction/Dustin-s-Command-Center repo, in the folder oath-and-action-v6-brand-guide/. Fetch that branch and work from it. Keep committing and pushing to it unless I say otherwise.

Phase 4 is active. Chat 14d applied my board 2 answers and my answers to its by-name questions, and published the chapters page as version 19. This is chat 15, as handoff V41 sets it: first my answer to chat 14d's Q14d-7, if the line below gives it, then chapters 24 and 25 from chat 15a's specifications, their review, the fix pass and Phase 4 board 3.

Before you do anything else, read these in order:
1. oath-and-action-v6-brand-guide/CLAUDE.md (the studio rules), then its start-of-session reading list: the decision log (from "## Gate 3, approved by Dustin" to the end; read the DR rows and the last chat's main-session rows in full and search the rest), the change ledger (to the last C row), the open questions, and the Gate 3 report (work/ledger/20261120_Gate-3-Report.md), sections 9 and 10.
2. oath-and-action-v6-brand-guide/work/handoffs/phase-4/20261204_Next-Session-Handoff_V41.md, then section 3 of V5 to V40's handoffs, chat 15a's handoff for chat 15 (work/handoffs/phase-4/20261201_Chat-15a-Handoff-For-Chat-15.md) and the specifications it names (work/handoffs/phase-4/20261201_Chapter-24-25-Specs.md), the chat 14d brief (work/handoffs/phase-4/20261204_Chat-14d-Brief.md, the form for this chat's briefs), the application kit's README (work/build/app-kit/README.md), Master Brief sections 6, 16, 18 and 22, and the deferred fixes register (work/ledger/20261116_Deferred-Fixes-Register.md): the sections for chats 14c and 14d.

This session should run on the "Oath & Action Brand Polish - Round 2" environment (DR-300). Data keys are saved there: the api.data.gov key for api.open.fec.gov and api.congress.gov, and the Census key as CENSUS_API_KEY. Test each with one request before use. Never ask me to paste a key into the chat.

Nonpartisan means one standard of evidence for everyone, with findings reported as the record shows them, even when they fall more on one side (DR-93). Never manufacture balance.

Settled and not to be changed: the Civic Line icons (DR-144) with the redraws and new drawings I approved (DR-156 to DR-182, DR-207 to DR-211, DR-216, DR-217); Reforms R-01 and R-02 like every other reform (DR-223); the atlas visual system (DR-36); the chart system (Explainer on Newsprint with diverging pair B, DR-52 to DR-61); the chapter 14 coverage plan and build order (DR-62, DR-63); the chart rules of DR-64, with DR-255's one exception; chapter 02's writing rules (DR-73 to DR-83); chapters 13, 14 and 15 as approved at Gate 3, chapters 16, 20 and 21 as approved on board 1 (DR-329), and chapters 22 and 23 as approved on board 2 (DR-371), each with only the changes my answers make by name, board 2's included as chat 14d applied them; and every answer I have given from DR-95 on, including DR-225 to DR-399, my Gate 3 decisions and my board 1 and board 2 answers. Size allocations move as content needs; only the page's 16 MB is fixed (DR-271).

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

My answer to chat 14d's Q14d-7 (V41 section 1), if I have given it here:
```

Dustin adds his reply line under the prompt's last line, for example "Chat 14d: Q14d-7 as recommended." With no line there, chat 15 asks again in its plan.

## 5. Change log of this chat

**Created**
- `work/handoffs/phase-4/20261204_Chat-14d-Brief.md`; the owners' notes `20261204_Chat-14d-Evidence-Notes.md`, `-Editor-Notes.md`, `-Engineer-Notes.md` and `-Design-Director-Notes.md`; the creative director's `20261204_Chat-14d-CD-Look.md`; this handoff
- `work/build/scripts/phase-4/chat14d_what_changed.py`
- `work/boards/phase-4/chat-14d/` (new folder): `20261205_Guide-Preview-V19.html`, `20261205_Build-Report-V19.json`, `20261205_Guide-Check-Four-Widths-Results-V19.json`, `20261204_Batch-Answers-Before-After.png`, `20261204_Guide-Preview-V18.html`, `20261204_Build-Report-V18.json`, `20261204_Guide-Check-Four-Widths-Results.json`, `20261204_Guide-Check-Four-Widths-Results-Failed.json`, `20261204_Build-Report-Close-Failed.json`, `20261204_Chat-14d-What-Changed.html` and its `img/` folder (26 WebP)

**Modified**
- The guide's generators, kits, specs, plates, specimens, chapters and exports as C-241 to C-244 list them; version A's two upright exports removed (DR-393)
- `work/handoffs/phase-2/20261106_Stage-A-Systems-Measurements.json` (capture record only, D4-1052)
- Dustin's by-name answers: `work/build/scripts/phase-4/phase4_ch16_build.py` and `phase4_ch23_build.py`, `chapters/23-social-and-video.json`, `s-16-10-failure`, `s-23-captions` (C-247)
- `work/ledger/20261020_Decision-Log.md` (DR-391 to DR-399, D4-1004 to D4-1086), `20261020_Change-Ledger.md` (C-241 to C-249), `20261116_Deferred-Fixes-Register.md` (the chat 14d section)
- Outside the repository: the chapters page as versions 18 and 19, the what-changed page (new), the work tracker's rows `c13d` and `c14` and its footer

All commits are on `claude/friendly-brahmagupta-tonmfa`, pushed. `source/` and `deliverables/` are unchanged.
