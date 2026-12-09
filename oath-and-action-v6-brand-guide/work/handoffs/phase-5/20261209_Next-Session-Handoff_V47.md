# Handoff for the next session: Oath & Action Edition 06 (forty-seventh handoff, December 9)

Written December 9, 2026, at the close of chat 16b, after Dustin approved Gate 4. A new session reads `CLAUDE.md`, then its start-of-session list, then this note. It replaces `work/handoffs/phase-4/20261209_Next-Session-Handoff_V46.md`. V5's sections 3 to 5, section 3 of V8 to V46, and section 3 below hold together. This chat logged DR-454 to DR-457, D4-1370 to D4-1397 and Gate 4's G4-01 to G4-11; the change ledger runs to C-299 (C-300 is next). Phase 5's routine calls start at D5-01. The next chat is chat 17 (work tracker row `c15`), Phase 5's first.

## 1. Where things stand

**Gate 4 is approved** (G4-01 to G4-11). Dustin's words: "Gate 4: items A1 to A5 and C1 as recommended; and by name, items B1, B2, B3 and B4 as recommended." Phase 4 is closed and Phase 5 is active. The report is `work/ledger/20261209_Gate-4-Report.md`; its section 9 is the approved Phase 5 proposal and its section 10 the decisions. The board is https://claude.ai/artifact/1TgBrykzDaJeQCViP6CVn3 (version 1796845818-0762).

**What Gate 4 settled:**
- Phase 4 as built (G4-01): chapters 16 and 20 to 25, the kit's 47 content files (A01 to A49) and its 192 exports, the closing checks, as version 21 shows them (https://claude.ai/artifact/9pWY47rkVa8N2SFwAPExTF). All 81 scored items stand at 4 or more on all six criteria; K4 and C25-7 were confirmed by the creative director this chat.
- The Phase 5 proposal (G4-02), with the application kit in the package and the one data refresh in the order of work.
- The handles and web address ship labeled Illustrative; the relaunch checklist goes into the change and validation report (G4-03). No photograph commission before Gate 5 (G4-04). Chapter 19's device scripts on Dustin's own devices in chat 20 (G4-05).
- By name: R16-13's chart label slot (G4-06), CL16-1's PDF/UA step for A43 (G4-07), the trademark clearance before the public relaunch (G4-08), the number form (G4-09). Phase 5's first chat makes G4-06, G4-07 and G4-09.
- The low items' defaults (G4-10).

**This chat's work:** the opening proved the fresh container (the setup script with its retries ran whole, no failure marker; tools, keys and a strict build matching version 21 byte for byte but its build time; D4-1370). The main session wrote the report from a scratch template with two scripts (`gate_4_scores.py`, `gate_4_register.py`), proved CL16-1 in a scratch worktree, and named Phase 5's data refresh after finding it in the work tracker's rows (D4-1396). The editor read the report and the board's words (55 rows); the design director built the board by script (`gate4_build.py`) with R16-13's sketch; the creative director confirmed K4 and C25-7, red-teamed the report and scored the board (4 on all six after one fix turn; BM5 made by the main session). No chapter, kit file, export or the chapters page changed.

**Page weight:** 15,400,150 bytes, 599,850 under 16 MB; chapters 27 and 28 at Gate 3's 200,000 bytes each put the page at 15,800,150.

**Before chat 17, by Dustin's direction:** a fresh-eyes elevation review of the whole rebuild runs in its own session from `brief/phase-prompts/20261209_V6-Fresh-Eyes-Elevation-Review.md` (DR-458 once logged). If that session has run, its handoff V48 replaces this one and carries a revised starting prompt for chat 17; read V48 instead.

## 2. Next, in order: chat 17, Phase 5's first chat

Section 9 of the Gate 4 report sets Phase 5's order of work and its four chats (six to nine likely). Chat 17 does order steps 1 to 3.

### A. Opening
On "Oath & Action Brand Polish - Round 2": `get_environment`, the branch fetched, the setup script's tools proved, the three key tests (the data refresh needs them), a strict build matching version 21's page of record (`work/boards/phase-4/chat-16/20261209_Guide-Preview-V21.html`, 15,400,150 bytes; only the colophon's build time may differ), the browser gate copied from `work/build/scripts/phase-4/browsers_gate.sh` into scratch and proved. Then post the plan for chat 17, with any questions, and wait for Dustin's go.

### B. Gate 4's answers (step 1)
1. **G4-06, R16-13.** Apply `work/handoffs/phase-4/20261209_R16-13-Sketch.patch` (three lines in `renderers/print-piece.mjs` `p01_back` and `renderers/slide-deck.mjs` `data`; the chip at the evidence line's end, `pp-chip` 6 pt after the grade line on the explainer, `sd-chip` 18 px after it on the slide, inline styles, no CSS rule). Check that `tools/slides_pptx.py` draws the run's new `label` field in the .pptx; the sketch drew the slide's HTML and PNG only. Add the README's line to "A print piece" and "A slide" (G4-06's words). Prove with chapter 25's run order that A45 to A49 stay byte for byte (build A48 alone for its press PDF; its document IDs vary when built with others, MS16b-2), and build one producer file of each type with the label, as the board's sketch did (`work/build/scripts/phase-4/gate4_build.py` reads its scratch; the content files A90 and A91 are described in `20261209_Chat-16b-Board-Builder-Notes.md`).
2. **G4-07, CL16-1.** Add `'--ua'` to `document.mjs`'s `pdf_tags.py` call (the arguments list ending `'--halo-paths'`). Run chapter 23's order; A43 alone moves, to the proof's 179,871 bytes and SHA-256 in `work/handoffs/phase-4/20261209_Chat-16b-CL16-1-Proof.json`; veraPDF PDF/UA-1 passes; every other export byte for byte.
3. **G4-09, the number form.** `work/build/scripts/phase-4/number_form_count.py` (read only) lists the 147 places. Write the change through each chapter's generator, chapter 06 through the systems chain (V46 section 3), with chapter 02's H06 sentence (G4-09's words); list first any size drawn inside a kit frame or export, which waits for Dustin's word; prove by a text diff of the built page that only the numbers moved.

### C. The items set for Phase 5 and the data refresh (step 2)
Rule 13.4's sentence (DR-339); a hinge headline card where the record holds a true pair (DR-372); Inter weighed for the working email (DR-377); L8's minimum on a scaled video frame (DR-398); EQ14-1, EQ14-3 and DF3 (DR-390); EP15-4 and ER15b-4 (DR-430); tokens 6.0.0 with G3-04's chart roles; CD-S8's placeholder words, with chapter 27. Measure each change to a chapter before it lands (RS2). The data refresh (G4-02): every chart's source read again with the data keys, each moved figure signed by the evidence reader and the data lead, Missouri's certified November 3, 2026 result on Rule 01.11's plate (D2-832, D2-838), S24 and A37's Business Formation Statistics revision (D3-476, ST-4); every moved figure in an approved chart goes to Phase 5 board 1, before and after.

### D. Step 3
The export links (77 on the page, `href="exports/..."`) pointed into the package's `applications/` folder; the package's first build from the same sources (Master Brief section 20, the report's tree); every download clicked with no host. Chat 17 ends with a progress page that asks nothing, the register's rows and handoff V48. It may split once (report section 9); say so plainly when it should.

## 3. Working notes added this chat

- **The setup script's retries work.** A fresh container on Round 2 ran it whole with no failure marker (D4-1370).
- **Read the tracker's rows and the earlier gate reports before writing a phase proposal.** The tracker still held Phase 3's "data refresh" for chat 17, which the first Phase 5 proposal left out; a `grep -n "Phase 5"` over the decision log and the gate reports finds every item set for a phase. The tracker's store is the collection `items` (ids `c15` to `c18` for chats 17 to 20), `phases` (`p5`) and the document `meta/page`; write with `db_write` and each document's version.
- **Read the code before claiming a gap.** The opening reply said the downloads needed a way to work without the host; the shell's own comment says they already fall back to plain links.
- **Codes repeat across chats.** C25-L (the letterhead in chat 15b, the legends in chat 16) and B1 (board 3's arrows, Gate 4's R16-13) broke a script that keyed on codes. Never reuse a code within a phase; a script that reads scores renames the second.
- **The register's outcomes name boards, not codes.** 101 rows sent to an answered board or a run pass were never marked (MS16b-1). Each outcomes table names every code it closes; Phase 5's chat 19 sorts the rest.
- **A press PDF's document IDs vary when built with other pieces** (MS16b-2). For a byte-for-byte proof, build the piece alone, or pin the IDs.
- **A report from a template.** The report was filled from a scratch template by a script that reads the scores and the register, so tables refreshed after each later score. The editor's rows quoted today's words exactly, checked to appear once, so placement by script was exact. Report words are owned by the main session alone.
- **Save scratch patches before the close.** R16-13's approved sketch lived in a scratch worktree; it is now `work/handoffs/phase-4/20261209_R16-13-Sketch.patch`.
- **A small fix after a reviewer's last look** costs less from the main session than another resumed turn (BM5, D4-1394), as chat 14d found (D4-1031); the report says who made it.
- **Agents this chat:** the editor (two turns), the design director as board builder (two), the creative director (two). The board went up after the main session read a contact sheet of every picture.

## 4. Starting prompt for the new chat

```
I'm continuing the Oath & Action Edition 06 brand guide rebuild. All work is on the branch claude/friendly-brahmagupta-tonmfa in the oathaction/Dustin-s-Command-Center repo, in the folder oath-and-action-v6-brand-guide/. Fetch that branch and work from it. Keep committing and pushing to it unless I say otherwise.

I approved Gate 4 in chat 16b (G4-01 to G4-11), and Phase 5 is active. This is chat 17, Phase 5's first chat, as handoff V47 sets it: my Gate 4 answers made (R16-13's chart label slot, CL16-1's PDF/UA step for the LinkedIn document, and the number form), the items already set for Phase 5, the one data refresh, tokens 6.0.0, the export links pointed into the package, and the package's first build.

This is Phase 5 of the Oath & Action Edition 06 commission. Follow CLAUDE.md. Read the ledgers and work/ledger/20261209_Gate-4-Report.md, then Master Brief sections 20 to 24. Work only within the approved Phase 5 proposal.

Gate 4 decisions: "Gate 4: items A1 to A5 and C1 as recommended; and by name, items B1, B2, B3 and B4 as recommended." (G4-01 to G4-11 in the decision log; the report's section 9 is the approved proposal, with my finishing pass inside Phase 5 before the one full verification run.)

Outcome. The three final deliverables in deliverables/, named with the execution date:
1. YYYYMMDD_Oath-And-Action-Brand-Guide_V6.html, one self-contained file under 16 MB
2. oath-and-action-v6-asset-package/, structured as in Master Brief section 20, with the asset index and the AI builder implementation brief
3. YYYYMMDD_Oath-And-Action-V6-Change-And-Validation-Report.md
Inputs: everything in work/build/, the ledgers and the gate reports. Skip: no new design work beyond fixes found in verification; a PDF of the guide only if I ask for one. Verify: run the full matrix in Master Brief section 22 on the final file and package, and show completed checks and checks the environment could not run as separate lists.

Before you do anything else, read these in order:
1. oath-and-action-v6-brand-guide/CLAUDE.md (the studio rules), then its start-of-session reading list: the decision log (from "## Gate 3, approved by Dustin" to the end, which closes with "## Chat 16b" and "## Gate 4, approved by Dustin"; read the DR and G4 rows and the last chat's main-session rows in full and search the rest), the change ledger (to the last C row), the open questions, and the Gate 4 report (work/ledger/20261209_Gate-4-Report.md) in full.
2. oath-and-action-v6-brand-guide/work/handoffs/phase-5/20261209_Next-Session-Handoff_V47.md, then section 3 of V5 to V46's handoffs, chat 16b's brief (work/handoffs/phase-4/20261209_Chat-16b-Brief.md, the form for this chat's briefs), the Phase 5 prompt (brief/phase-prompts/20261020_V6-Phase-5-Assembly-Assets-And-Verification.md), Master Brief sections 5, 6 and 18 to 24, the Gate 2 report's section 9 on the data refresh, and the deferred fixes register (work/ledger/20261116_Deferred-Fixes-Register.md): the sections for chats 16 and 16b with Gate 4's answers, and its rows named for Phase 5.

This session should run on the "Oath & Action Brand Polish - Round 2" environment (DR-300). Its setup script installs Ghostscript, veraPDF, the build packages and brotli, and retries apt-get update when a mirror is mid-sync (DR-410, D4-1343, D4-1370); prove each tool at the opening. Data keys are saved there: the api.data.gov key for api.open.fec.gov and api.congress.gov, and the Census key as CENSUS_API_KEY. Test each with one request before use; the data refresh needs them. Never ask me to paste a key into the chat.

Nonpartisan means one standard of evidence for everyone, with findings reported as the record shows them, even when they fall more on one side (DR-93). Never manufacture balance.

Settled and not to be changed: the Civic Line icons (DR-144) with the redraws and new drawings I approved (DR-156 to DR-182, DR-207 to DR-211, DR-216, DR-217); Reforms R-01 and R-02 like every other reform (DR-223); the atlas visual system (DR-36); the chart system (Explainer on Newsprint with diverging pair B, DR-52 to DR-61); the chapter 14 coverage plan and build order (DR-62, DR-63); the chart rules of DR-64, with DR-255's one exception; chapter 02's writing rules (DR-73 to DR-83); chapters 13, 14 and 15 as approved at Gate 3; chapters 16 and 20 to 25, the application kit and its exports as approved at Gate 4 (G4-01), each with only the changes my answers make by name (G4-06 to G4-09); and every answer I have given from DR-95 on, including DR-225 to DR-457, my Gate 3 and Gate 4 decisions and my board 1, 2 and 3 answers. A refreshed figure in an approved chart comes to me before and after on Phase 5 board 1. Size allocations move as content needs; only the page's 16 MB is fixed (DR-271).

Phase 4 covered these channels by name, each with its own applications and specifications (DR-292): Substack, X (Twitter), Threads, Instagram, YouTube, TikTok, LinkedIn and my own website. The handles and the web address stay labeled Illustrative while the newsletter and website are on hold (G4-03).

Every fix flagged and not made goes into the deferred fixes register before you hand off (DR-282). My finishing pass from it sits inside Phase 5, after the reviews and before the one full verification run (DR-454).

The guide stays one file.

The bar for everything: a finished product that looks like it was made by the best branding and design firm in the world. For the report and print templates in particular: exceptional, like a product from a globally renowned branding and design firm, far better than V5's. Use specialized agents, red team reviews and the creative director's scoring, as the handoffs describe.

How to work with me:
- Ask me the questions a good analyst would ask, post a short plan, and wait for my go before building anything new.
- Make routine calls yourself and log them.
- Show me boards to review at each stage.
- End every reply with a change log: files created, files modified, and where they live.
- Follow the writing rules in CLAUDE.md and chapter 02. No em dashes.
- Never touch source/ or anything I didn't name.
- Move as fast as quality allows, keep agent runs lean since I am on paid credits, and tell me when this chat should hand off to a new one.
- When you hand off, put the next chat's starting prompt in your last reply in a code block, ready to copy and paste, as well as in the handoff file.
```

## 5. Change log of this chat

Files created:
- `work/ledger/20261209_Gate-4-Report.md`.
- `work/build/scripts/phase-4/gate_4_scores.py`, `gate_4_register.py`, `gate4_build.py`, `number_form_count.py`.
- `work/boards/phase-4/gate-4/`: `20261209_Gate-4-Board.html` and 36 pictures in `img/`.
- `work/handoffs/phase-4/`: `20261209_Chat-16b-Brief.md`, `20261209_Chat-16b-CL16-1-Proof.json`, `20261209_R16-13-Sketch.patch`, `20261209_Chat-16b-Editor-Notes.md`, `20261209_Chat-16b-Board-Builder-Notes.md`, `20261209_Chat-16b-CD-Board-Review.md`, `20261209_Chat-16b-CD-Scores.json`.
- `work/handoffs/phase-5/` (new folder): this handoff.

Files modified:
- `work/ledger/20261020_Decision-Log.md` (the chat 16b section, DR-454 to DR-457, D4-1370 to D4-1397; Gate 4, G4-01 to G4-11), `20261020_Change-Ledger.md` (C-295 to C-299), `20261116_Deferred-Fixes-Register.md` (the chat 16b section and Gate 4's answers), `20261020_Open-Questions.md` (Q-04 and Q-12 read at Gate 4).

Outside the repository: the Gate 4 board, new and private, published twice; the work tracker's rows (`c14b2` done, `c15` to `c18` as section 9 plans them, Phase 5's estimate, the footer).
