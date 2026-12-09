# Handoff for the next session: Oath & Action Edition 06 (forty-fifth handoff, December 9)

Written December 9, 2026, at the close of chat 15d. A new session reads `CLAUDE.md`, then its start-of-session list, then this note. It replaces `work/handoffs/phase-4/20261205_Next-Session-Handoff_V44.md`. V5's sections 3 to 5, section 3 of V8 to V44, and section 3 below hold together. This chat logged DR-422 to DR-436 and D4-1288 to D4-1342 (the main session's D4-1288 to D4-1291 and D4-1324 to D4-1342; the editor's D4-1292 to D4-1302; the engineer's D4-1303 to D4-1323); the change ledger runs to C-286 (C-287 is next). The next chat is chat 16 (work tracker row `c14`, continued).

## 1. Where things stand

Phase 4 is active (Gate 3, G3-01 to G3-09). Chat 15d ran on December 8 and 9 on "Oath & Action Brand Polish - Round 2" (DR-300). The setup script's tools were in place at the opening (D4-1288); the Python `brotli` package was installed by hand for B1 (D4-1290), and Round 2's setup script now installs it too (D4-1342, approved by Dustin in the environment prompt). The whole script ran in this container first, exit 0; a fresh container proves it.

**Dustin's board 3 answers** (December 9, "Please proceed with all recommendations"; DR-422 to DR-434): A1, A3, A4 and C1 as recommended, and A2, B1 and B2 by name; Q15d-2 to Q15d-4 as recommended; the plan as posted. After the close, Dustin approved B2's list (DR-435, "B2 list approved") and every other recommendation (DR-436).

**Applied** (brief `work/handoffs/phase-4/20261209_Chat-15d-Brief.md`):
- **A3.** The poster prints with no photograph (288 pt headline, the A3 sketch's lines); A48's PNG and both PDFs are that form. Rule 25.7's plate draws the printed form and the photograph form side by side, and stacks them one to a row under 35.5em (0.152 of true size at 1,440 px, 0.127 at 390, 0.114 at 360).
- **A2.** The CMYK values marked approved and "to be proofed" in Rule 25.2 and the specs.
- **B1.** Inter's left and right arrows mapped (U+2190 and U+2192) in the guide's two Latin WOFF2 files, whose ligature glyphs already held them; no glyph moved (`work/build/scripts/phase-4/fonts_arrows.py`). The 40 arrow runs in the guide now draw Inter's own arrows. Ten approved exports moved by B1 alone (nine web and atlas pages' embedded fonts, A43's LinkedIn PDF's font stream, its pages the same pixels); the other 140 are byte for byte.
- **B2.** Built, held to the close, and approved after it (DR-435); chat 16 makes it first (section 2A). The engineer's whole-run rule sits in `renderers/video-frame.mjs` behind `OA_ALT_WHOLE_RUN`, off by default. Turned on for every application, it changes one approved alt: A35's x-grid alt gains a period (the engineer's notes, "B2 list"; posted in chat 15d). The switch is still off in the repository and the README's "The checks" line (EN15d-2) is still unwritten; both wait on chat 16's opening.
- **15c-GC-1 to 15c-GC-6** fixed: the print-scale declaration on 24 plates, the keys sized from each frame's least draw (and no overlay on Rules 25.3 and 25.8), the folios on their own Newsprint ground, one red job, the "locked" failure plate with the editor's caption, the reader's controls in system button colors under forced colors (EN15d-1 too).
- **ED15c-2.** The whole-run alt rule for A44 to A49, and every A44 to A49 alt read whole against its proof by the editor; 17 alts changed.

**The creative director's look** (`work/handoffs/phase-4/20261209_Chat-15d-CD-Look.md`, `-CD-Scores.json`): 9 of 10 changed items passed; CD15d-M1 (the explainer plate's key inside the bar chart) went back and was made, with CD15d-S2; the second pass puts all ten at 4 or more. CD15d-S1 and CD15d-N1 wait for chat 16 (section 2). The printed poster leaves about 470 pt of Newsprint between the line under the headline and the date; the creative director would keep it as the A3 sketch sets it, and Dustin kept it (DR-436).

**The page of record:** the strict build of commit 9f2ef36a's clean worktree, exit 0, 0 warnings, 15,395,211 bytes, 466 rules, 888 specimens, SHA-256 fa65f86dce794f04…; chapter 25 over its allocation by 1,950 bytes, reported (EN15d-3). Kept as `work/boards/phase-4/chat-15d/20261209_Guide-Preview-V20.html`.

**The four-width guide check:** passed on the page of record (02:33 to 03:40 UTC, with `--no-captures`; a first start stopped at 02:33 on a capture's timeout): 4 widths, 466 rules, 946 specimen stages, 5,677 same-page links, 0 failures. Results: `work/boards/phase-4/chat-15d/20261209_Guide-Check-Four-Widths-Results.json` (D4-1339). 15c-GC-1 to 15c-GC-6 and DD15-2 close on it.

**Version 20:** published privately at 03:42:03 UTC to https://claude.ai/artifact/9pWY47rkVa8N2SFwAPExTF (version 1796787723-0b22, sequence 20) as a patch of version 19: `index.html`, the 20 Research Brief page proofs the page now opens and the changed LinkedIn PDF, retitled "Oath & Action Brand Guide, Edition 06: preview of chapters 01 to 26". `list_files` proves each of the 70 exports the page opens serves its file's SHA-256; `index.html` is 364 bytes larger, the host's base-style wrapper (D4-1340). The page carries no host search tag yet (MS15d-1). Board 3 (https://claude.ai/artifact/Swyxo6jZyLVRgiCKGWygs1) stays as published.

## 2. Next, in order: chat 16

### A. Opening
On "Oath & Action Brand Polish - Round 2": `get_environment`, the branch fetched, the setup script's tools proved, the three key tests, a strict build matching 9f2ef36a's page (15,395,211 bytes; only the colophon's build time may differ), the browser gate copied from `work/build/scripts/phase-4/browsers_gate.sh` into scratch and proved. Then B2, approved (DR-435), before anything else: the switch on by default in `renderers/video-frame.mjs`, chapter 23's run order as the chat 15d engineer's notes give it (every other chapter's kit build run with the switch on, to prove nothing else moves), a proof that A35's x-grid alt is the only approved alt that changes, and the README line (EN15d-2). A strict build after it; the four-width check waits for section 2B's page.

### B. Before the read
1. **CD15d-N1**: chapter 25 prints no legend for its overlay keys (Rules 25.1, 25.4, 25.5, 25.6 and 25.7). Follow chapter 23's legend path (`PAGES[aid]['legend']` and `legend_lines`) or take the overlays off; check chapters 16 to 23 for the same gap.
2. **CD15d-S1**: name each poster under its frame on Rule 25.7's plate (the editor's words, markup in the generator or the kit's row).
3. **MS15d-1**: the host's search tag, `<meta name="claude:search">` after `<title>` in `guide_build.py`'s head: two to four plain sentences on what the page is and what a reader does in it, in chapter 02's voice, naming no person or purpose the page does not show.
4. The creative director's short look at items 1 and 2, then a strict build and the four-width check (with `--no-captures`) of the page that results.

### C. Chat 16 as the Gate 3 report's section 9 sets it
The read across the seven Phase 4 chapters, the closing checks (DR-418's fresh producer rerun among them, with EN15c-1's chart label), the chapters page, the Gate 4 report and board, and the Phase 5 proposal.

## 3. Working notes added this chat

- **A clean worktree needs the atlas extract and the packages.** Copy `work/extract/atlas-v7-data.json` in and link `work/build/node_modules`, as chat 14d did (D4-1027); without them the strict build fails on the chart kit.
- **Never name `data-oa-page-frame` in a generator's CSS.** The build's C4 check reads that text anywhere in a specimen's file as the kit's frame markup copied in. Select a row's frames with `>*`.
- **The kit scopes its type styles inside `.oa-app-art`.** A plate's row and frames sit outside it, so a layout change to a plate's row goes in its generator, not in `plates/*.css`.
- **Sizing keys up can move them into the drawing.** 15c-GC-2's larger key on the explainer's back found room only inside the bar chart (CD15d-M1); read each overlay after a key change, or place the frame with no overlay.
- **fontTools and WOFF2.** fontTools needs `brotli`; load with `recalcTimestamp=False`, and prove glyphs on a separate `TTFont` copy, since decompiling the saved font rewrites tables you meant to keep raw. Look at a font's glyph order before copying outlines: the Latin files already held the arrows for their ligatures.
- **Screenshots of the 15 MB page.** Element and full-page shots time out; scroll the specimen into view and clip in the viewport.
- **A removal with a shell variable is refused by a safety check.** Write each run to a fresh scratch folder instead.
- **Run the four-width check with `--no-captures`.** Its section captures time out on the 15 MB page and stop the run (D4-1338). Without them it takes about 67 minutes.
- **A patch publish keeps what it does not name.** Work out the export lines the page opens, cross them with `list_files`, send `index.html` and only the new and changed files, then prove every served hash.
- **Times, again.** The main session wrote two build times without reading the clock and corrected them from each page's own "Built" line. Read `date -u` in its own call.
- **One engineer, one editor and one look held** (DR-433): about fifteen items, no collision; the engineer's one edit to a main-session file was accepted and routed through Requests after.

## 4. Starting prompt for the new chat

```
I'm continuing the Oath & Action Edition 06 brand guide rebuild. All work is on the branch claude/friendly-brahmagupta-tonmfa in the oathaction/Dustin-s-Command-Center repo, in the folder oath-and-action-v6-brand-guide/. Fetch that branch and work from it. Keep committing and pushing to it unless I say otherwise.

Phase 4 is active. Chat 15d applied my board 3 answers (DR-422 to DR-434), fixed the six check faults and the alt word lists, passed the four-width guide check, and published the chapters page privately as version 20 (https://claude.ai/artifact/9pWY47rkVa8N2SFwAPExTF). After the close I approved B2's list and every other recommendation (DR-435, DR-436). This is chat 16, as handoff V45 sets it: B2 in the opening, then CD15d-N1, CD15d-S1 and the page's search tag, then the read across the seven Phase 4 chapters, the closing checks, the chapters page, the Gate 4 report and board, and the Phase 5 proposal.

Before you do anything else, read these in order:
1. oath-and-action-v6-brand-guide/CLAUDE.md (the studio rules), then its start-of-session reading list: the decision log (from "## Gate 3, approved by Dustin" to the end; read the DR rows and the last chat's main-session rows in full and search the rest), the change ledger (to the last C row), the open questions, and the Gate 3 report (work/ledger/20261120_Gate-3-Report.md), sections 9 and 10.
2. oath-and-action-v6-brand-guide/work/handoffs/phase-4/20261209_Next-Session-Handoff_V45.md, then section 3 of V5 to V44's handoffs, chat 15d's brief (work/handoffs/phase-4/20261209_Chat-15d-Brief.md, the form for this chat's briefs), the creative director's look (work/handoffs/phase-4/20261209_Chat-15d-CD-Look.md), the passing check's results (work/boards/phase-4/chat-15d/20261209_Guide-Check-Four-Widths-Results.json), chat 15a's specs (work/handoffs/phase-4/20261201_Chapter-24-25-Specs.md), the application kit's README (work/build/app-kit/README.md), Master Brief sections 6, 18, 19 and 22, and the deferred fixes register (work/ledger/20261116_Deferred-Fixes-Register.md): the sections for chats 15c and 15d.

This session should run on the "Oath & Action Brand Polish - Round 2" environment (DR-300). Its setup script installs Ghostscript, veraPDF, the build packages and now brotli (DR-410, D4-1342); prove each at the opening. Data keys are saved there: the api.data.gov key for api.open.fec.gov and api.congress.gov, and the Census key as CENSUS_API_KEY. Test each with one request before use. Never ask me to paste a key into the chat.

Nonpartisan means one standard of evidence for everyone, with findings reported as the record shows them, even when they fall more on one side (DR-93). Never manufacture balance.

Settled and not to be changed: the Civic Line icons (DR-144) with the redraws and new drawings I approved (DR-156 to DR-182, DR-207 to DR-211, DR-216, DR-217); Reforms R-01 and R-02 like every other reform (DR-223); the atlas visual system (DR-36); the chart system (Explainer on Newsprint with diverging pair B, DR-52 to DR-61); the chapter 14 coverage plan and build order (DR-62, DR-63); the chart rules of DR-64, with DR-255's one exception; chapter 02's writing rules (DR-73 to DR-83); chapters 13, 14 and 15 as approved at Gate 3, chapters 16, 20 and 21 as approved on board 1 (DR-329), chapters 22 and 23 as approved on board 2 (DR-371), and chapters 24 and 25 as approved on board 3 and after it (DR-422 to DR-436), each with only the changes my answers make by name; and every answer I have given from DR-95 on, including DR-225 to DR-436, my Gate 3 decisions and my board 1, 2 and 3 answers. Size allocations move as content needs; only the page's 16 MB is fixed (DR-271).

Phase 4 covers these channels by name, each with its own applications and specifications (DR-292): Substack, X (Twitter), Threads, Instagram, YouTube, TikTok, LinkedIn and my own website.

Every fix flagged and not made goes into the deferred fixes register before you hand off (DR-282). I will run a final finishing pass from it when the guide is complete.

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
- `work/handoffs/phase-4/20261209_Chat-15d-Brief.md`; the notes `20261209_Chat-15d-Editor-Notes.md`, `-Engineer-Notes.md`, `-Main-Session-Notes.md`; the creative director's `20261209_Chat-15d-CD-Look.md` and `-CD-Scores.json`; this handoff, `20261209_Next-Session-Handoff_V45.md` (all in `work/handoffs/phase-4/`).
- `work/boards/phase-4/chat-15d/` (new folder): `20261209_Guide-Preview-V20.html`, `20261209_Build-Report-V20.json`, `20261209_Guide-Check-Four-Widths-Results.json`.
- `work/build/scripts/phase-4/fonts_arrows.py`.

Files modified:
- Fonts: `work/build/assets/fonts/inter/20261111_Inter-Latin.woff2`, `inter-tight/20261111_Inter-Tight-Latin.woff2`, `20261111_Font-Manifest.json`.
- Generators and words: `work/build/scripts/phase-4/phase4_ch24_build.py`, `phase4_ch24_words.py`, `phase4_ch25_build.py`, `phase4_ch25_words.py`; specs `work/handoffs/phase-4/20261201_Chapter-24-25-Specs.md`.
- The kit: `work/build/app-kit/renderers/kit-frame.mjs`, `print-piece.mjs`, `report-page.mjs`, `slide-deck.mjs`, `video-frame.mjs`; `plates/print-piece.css`; `specs/a48-poster.json`; `README.md`; plates A04 to A49 and `atlas-test.json`; `color/20261205_Preflight-Summary.json`.
- The guide: `work/build/guide/code/c-24-report-reader.css`; `guide/chapters/24-reports.json`, `25-print.json`; specimens `s-24-3-correct.html`, `s-25-3-correct.html`, `s-25-7-correct.html`, `s-25-8-correct.html`; six specimen manifests.
- Exports in `work/build/exports/phase-4/`: nine web and atlas HTML pages and the LinkedIn PDF (B1's fonts alone); the explainer's grid proof, press PDF and reading PDF; the poster's proof, press PDF and reading PDF; the research brief's page 20 proof, press PDF and reading PDF; the slides PDF; the table tent's two PDFs.
- Ledgers: `work/ledger/20261020_Decision-Log.md` (DR-422 to DR-436, D4-1288 to D4-1342), `20261020_Change-Ledger.md` (C-280 to C-286), `20261116_Deferred-Fixes-Register.md` (the chat 15d section, with B2's approval).

Outside the repository: the chapters page as version 20 (https://claude.ai/artifact/9pWY47rkVa8N2SFwAPExTF); Round 2's setup script (brotli added).
