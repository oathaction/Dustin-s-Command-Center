# Handoff for the next session: Oath & Action Edition 06 (forty-third handoff, December 5)

Written December 5, 2026, at the close of chat 15b. A new session reads `CLAUDE.md`, then its start-of-session list, then this note. It replaces `work/handoffs/phase-4/20261205_Next-Session-Handoff_V42.md`. V5's sections 3 to 5, section 3 of V8 to V42, and section 3 below hold together. This chat logged DR-408 to DR-417 and the calls D4-1173 to D4-1244 (the main session's D4-1173 to D4-1200 and D4-1238 to D4-1244; the clerk numbered the owners' D4-1201 to D4-1237); the change ledger runs to C-273 (C-274 is next). The next chat is chat 15c (work tracker row `c14`, continued).

## 1. Where things stand

Phase 4 is active (Gate 3, G3-01 to G3-09). Chat 15b ran on December 5 on "Oath & Action Brand Polish - Round 2", the environment DR-300 names; the three keys answered.

**Dustin's answers** (DR-408 to DR-417):
- Q15-6 by name (DR-408), applied as Q15b-1 sets it (DR-409): the cover meets Rule 05.1's three limits on its own; each part's dark opener is its one dark panel; spreads are measured and reported; the twenty pages together hold Newsprint at 60 to 85 percent (73.9 measured). Rule 24.4 says so; chapter 05 keeps its words.
- The installs (DR-410), the split (DR-411: this chat reviews and fixes, chat 15c publishes version 20 and builds board 3), the press proof's five rows wait for a printed proof (DR-412), the plan (DR-413).
- By name: a Question 3 line in the explainer (DR-414); Rule 01.9 counts pieces made for one event as one example (DR-415, chapter 01 changed by that one sentence); Rule 25.1 reads single sheets as DR-409 reads text pages (DR-416).

**Q15b-8, answered by name (DR-417), not yet applied.** DR-414 approved "which would have put every candidate on one primary ballot"; the evidence reader would not sign the editor's "every state candidate", since a Massachusetts state election includes Congress (M.G.L. c. 50, § 1). Dustin's "As recommended" takes "which would have put every candidate for Congress and state office on one primary ballot", with block 01's first sentence trimmed to keep ten lines ("…and a voter in no party chooses one party's ballot"); both are written in `phase4_ch25_words.py`. The page of record still prints DR-414's wording; chat 15c applies DR-417 first.

**The review** (brief `work/handoffs/phase-4/20261205_Chat-15b-Review-Brief.md`): six readers. Lens scores: evidence and balance 3, accessibility 3, words and readers 3, craft and brand 3, production 2. The creative director scored 24 of 32 items passing at first. The worst findings: chapter 25's print-piece style reached approved chapter 21 and blew up its 52 effect marks (PR-1); a producer could not make a second brief (PR-3); the explainer framed Massachusetts's rule as its critics would (NB-1) and set a turnout chart under "Who it leaves out" (NB-2); Louisiana's note was out of date (ST-1); about twenty print terms went undefined (CE-1); a word key stand-in printed in Rule 24.12's failure plate (CR-M1).

**The fix pass** (brief `20261205_Chat-15b-Fix-Brief.md`, addenda 6.1 to 6.7): four owners (the design director, the editor, Engineers R and P) started beside the review and built into the repository only after "Readers done". Then the rescore (26 of 32), a short second pass (RS-1 to RS-3) and the creative director's second look: **all 32 items pass at 4 or more on all six criteria** (`20261205_Chat-15b-CD-Rescore.md`, `-CD-Scores.json`). The creative director's verdict: far beyond V5, carrying DR-407's claim.

**The main session's own changes:** QC14d-1 fixed in `guide_check.js` (a stage that differs only by shifted edges takes a second look drawn at its own page depth; D4-1180); the strict build fails on a word key stand-in (D4-1182) and on any end tag with no element open to close in a specimen (D4-1200); `s-24-opener` joins the heading plates at h3 to h5 (D4-1184).

**Approved work kept:** `kit.css` returned to its approved bytes when two new rules for S103 moved into the report's own style (D4-1196); all 150 approved exports (A01 to A43) are byte for byte, A43's PDF moving once to its pinned stamps; chapter 21's section is byte for byte version 19's and the page carries no new `.pp` rule (D4-1198). The print tools now write the same bytes on every rebuild (D4-1170 closed).

**The production test:** a producer now makes Research brief 02 from chapters 24 and 18 and the README (PR-3, the report half); every length closes on the Charcoal back cover, so a short brief meets DR-409 (D4-1194). The print and slide half of PR-3 is open for chat 15c.

**Checks on the final commit** (50291154, clean worktree): the strict build exits 0 with 0 warnings, 15,388,251 bytes, 466 rules, 888 specimens, SHA-256 eb78d21afbb354b7…; the projection 15.89 MB, 113,377 bytes under 16 MB; chapter 24 425,766 of 520,000, chapter 25 235,862 of 240,000. `check-dimensions.py` and `export_checks.py` pass (Engineer P's runs). The four-width guide check on that page started at 05:52:47 UTC and was stopped at about 06:13 UTC when Dustin asked for the next chat's prompt; it is not counted (D4-1244), so chat 15c runs it on its own final page. The creative director's second look scanned the changed plates for stray text and stopped on a script error, so it does not count either; the strict build's end-tag check passes every specimen.

**The environment's setup script** (DR-410, D4-1178): Round 2 now installs Ghostscript, veraPDF, the Python packages and the npm packages, and copies the atlas model, on every fresh container. It was proved here step by step and has not yet run on a fresh container.

**The register's chat 15b section** (`work/ledger/20261116_Deferred-Fixes-Register.md`, "## Chat 15b"): 29 rows (20 open or held) and the outcomes of 27 earlier rows. Among the open rows: Q15b-8; PR-3's print and slide half; PR-7's preflight table; AX-12 (the poster's labels); CR-S14 (slide 3's evidence line); CD-S11 (the reader's strip under 48em) and CD-S14 to CD-S16 (the second look's Shoulds); 15b-MS-3 (the design director records A45's moves in DD15a-4.1); BR-S1's arrow in the guide's own web fonts (for Dustin, recommended yes); 15b-MS-1 (the kit's `alt_misses()` rule, at the next shared kit change); 15b-MS-2 (the shell under 200 percent text zoom); ST-6 (the invented hearing against the real Massachusetts calendar, a known limit); the poster's photograph placeholder and 15a-DD-1 (board 3).

## 2. Next, in order: chat 15c

### A. Opening
On "Oath & Action Brand Polish - Round 2", chosen in the environment menu before the first message: `get_environment` first, then fetch the branch. The setup script should have installed everything: prove it (`gs --version` reads 10.02.1, `/opt/verapdf/verapdf --version` reads 1.30.4, `work/extract/atlas-v7-data.json` exists, `work/build/node_modules/axe-core` exists); if any step is missing, run V11's three steps and DR-410's installs by hand and record the script's fault. The three key tests (census.gov can take a minute). A strict build matching section 1's figures (15,388,251 bytes; only the colophon's build time may differ). Copy `work/build/scripts/phase-4/browsers_gate.sh` into scratch and prove it.

### B. DR-417, first
The editor sets the Congress form and trims block 01's first sentence (both written in `phase4_ch25_words.py`); Engineer P rebuilds A45 by chapter 25's order and its line check passes; the evidence reader signs the line; a strict build.

### C. The open rows that change what board 3 shows
One short round, one writer per file, before board 3's pictures: AX-12 (the poster's labels), CR-S14 (slide 3's evidence line), CD-S14 to CD-S16, PR-7's preflight table, 15b-MS-3 (the specs' record). PR-3's print and slide half only if the room allows; if not, board 3 says chapter 25's pieces are worked examples a producer copies by hand until Phase 5. Then chapter 25's and 24's run orders, the strict build on a clean worktree, and the four-width guide check without screenshots on that final page (D4-1244; about 65 minutes; DD15-2 closes with it).

### D. Version 20
The chapters page (https://claude.ai/artifact/9pWY47rkVa8N2SFwAPExTF, version 19 is 1796430332-8dd7) republished privately as version 20, with chapters 24 and 25, by patch (V41's note): `index.html` and every export that changed or is new since version 19 (A44's twenty proofs and two PDFs, A45 to A49's files, A43's PDF), and A03's two retired exports removed; `list_files` proves every served hash.

### E. Phase 4 board 3
For Dustin's decisions on chapters 24 and 25 (DR-405, DR-411): the twenty pages beside V5's twelve, page matched to page (DR-404); the print pieces at true size or a stated scale; the CMYK values by name (DR-356); the poster headline against ADA 703.5's spacing beside Inter 700 at +0.03 em (15a-DD-1); the press readings with the five rows that wait on a printed proof (DR-412); DR-409's shares as measured; Rule 24.12's lengths as page plans; the poster's photograph placeholder beside a form with no photograph; BR-S1's arrow in the guide's web fonts (recommended yes); Q15b-8 if still open; the creative director's scores; DR-417 as applied. One reply line takes every recommendation and names the settled items apart (DR-368's form). Then chat 16 runs as the Gate 3 report's section 9 sets it.

## 3. Working notes added this chat

- **The right environment.** Round 2 from the first message; all three keys answered.
- **An install needs Dustin's word in the chat.** The permission check refused `apt-get install` until Dustin answered Q15b-2 in this chat, though DR-402 had approved it for chat 15; and `apt-get update` must run first in a fresh container (D4-1174, D4-1177).
- **The setup script is saved; prove it at the next opening.** It runs only on a fresh container.
- **A scratch kit build needs `--plates` too.** `--out` and `--exports` alone still write each passing plate into `work/build/app-kit/plates/` (D4-1183).
- **A new renderer's style can reach an approved chapter.** Chapter 25's `.pp` rule sized chapter 21's marks; `app_plates.py` now fails a type's rule whose classes another type's plate carries (PR-1).
- **`kit.css` is approved.** A new chart option writes its styles in the renderer that uses it, never in `kit.css`, which approved pages embed whole (D4-1196).
- **Stray end tags move words out of their box.** The strict build fails on one now (D4-1200); a capture caught it, no check did, until then.
- **Start the fix owners beside the review, and gate their builds.** "Readers done" kept the exports still while six readers read them; owners worked in their words and code meanwhile.
- **A reader can sign chart words in place of a data lead run** (V39 again); the evidence reader signed three rounds.
- **A regex over the whole 15 MB page can run for minutes.** Use `str.find` loops for page-wide searches.
- **Give `pdftoppm` an absolute output prefix.** A "-" prefix wrote `--1.png` into the project folder and the pixel check compared nothing.
- **Rescore, then a second pass, then a second look** held again (V34): the rescore found three new faults the fix pass made; the second look closed them.
- **Context.** This chat ran twelve agent runs (six readers, four fix owners, a clerk, with the creative director's two later turns) and about forty resumed turns; the 1M auto-compact window Dustin set held the whole chat.

## 4. Starting prompt for the new chat

```
I'm continuing the Oath & Action Edition 06 brand guide rebuild. All work is on the branch claude/friendly-brahmagupta-tonmfa in the oathaction/Dustin-s-Command-Center repo, in the folder oath-and-action-v6-brand-guide/. Fetch that branch and work from it. Keep committing and pushing to it unless I say otherwise.

Phase 4 is active. Chat 15b reviewed chapters 24 and 25, ran the fix pass and the rescore (all 32 items pass), and logged my answers, Q15b-8 included (DR-417). This is chat 15c, as handoff V43 sets it: first DR-417 applied, then the open rows that change board 3's pictures, the four-width check, the chapters page as version 20 and Phase 4 board 3.

Before you do anything else, read these in order:
1. oath-and-action-v6-brand-guide/CLAUDE.md (the studio rules), then its start-of-session reading list: the decision log (from "## Gate 3, approved by Dustin" to the end; read the DR rows and the last chat's main-session rows in full and search the rest), the change ledger (to the last C row), the open questions, and the Gate 3 report (work/ledger/20261120_Gate-3-Report.md), sections 9 and 10.
2. oath-and-action-v6-brand-guide/work/handoffs/phase-4/20261205_Next-Session-Handoff_V43.md, then section 3 of V5 to V42's handoffs, the chat 15b briefs (work/handoffs/phase-4/20261205_Chat-15b-Review-Brief.md and 20261205_Chat-15b-Fix-Brief.md, the forms for this chat's briefs), the creative director's rescore (work/handoffs/phase-4/20261205_Chat-15b-CD-Rescore.md), chat 14c's board brief (work/handoffs/phase-4/20261204_Chat-14c-Brief.md, the form for board 3), the twenty-page specs (work/handoffs/phase-4/20261205_Chapter-24-Twenty-Page-Specs.md) and chat 15a's specs (work/handoffs/phase-4/20261201_Chapter-24-25-Specs.md), the application kit's README (work/build/app-kit/README.md), Master Brief sections 6, 18, 19 and 22, and the deferred fixes register (work/ledger/20261116_Deferred-Fixes-Register.md): the sections for chats 15 and 15b.

This session should run on the "Oath & Action Brand Polish - Round 2" environment (DR-300). Its setup script now installs Ghostscript, veraPDF and the build packages (DR-410); prove each at the opening. Data keys are saved there: the api.data.gov key for api.open.fec.gov and api.congress.gov, and the Census key as CENSUS_API_KEY. Test each with one request before use. Never ask me to paste a key into the chat.

Nonpartisan means one standard of evidence for everyone, with findings reported as the record shows them, even when they fall more on one side (DR-93). Never manufacture balance.

Settled and not to be changed: the Civic Line icons (DR-144) with the redraws and new drawings I approved (DR-156 to DR-182, DR-207 to DR-211, DR-216, DR-217); Reforms R-01 and R-02 like every other reform (DR-223); the atlas visual system (DR-36); the chart system (Explainer on Newsprint with diverging pair B, DR-52 to DR-61); the chapter 14 coverage plan and build order (DR-62, DR-63); the chart rules of DR-64, with DR-255's one exception; chapter 02's writing rules (DR-73 to DR-83); chapters 13, 14 and 15 as approved at Gate 3, chapters 16, 20 and 21 as approved on board 1 (DR-329), and chapters 22 and 23 as approved on board 2 (DR-371), each with only the changes my answers make by name; and every answer I have given from DR-95 on, including DR-225 to DR-417, my Gate 3 decisions and my board 1 and board 2 answers. Size allocations move as content needs; only the page's 16 MB is fixed (DR-271).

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

**Created**
- `work/handoffs/phase-4/20261205_Chat-15b-Review-Brief.md`, `20261205_Chat-15b-Fix-Brief.md` (addenda 6.1 to 6.7); the six reports `20261205_Chat-15b-Review-Evidence-Balance.md`, `-Accessibility.md`, `-Words-Readers.md`, `-Craft-Brand.md`, `-Production.md`, `20261205_Chat-15b-CD-Review.md`, `-CD-Rescore.md`, `-CD-Scores.json`; the owners' notes `20261205_Chat-15b-Design-Director-Notes.md`, `-Editor-Notes.md`, `-Engineer-R-Notes.md`, `-Engineer-P-Notes.md`; `20261205_Chat-15b-Clerk-Notes.md`; this handoff
- `work/handoffs/phase-4/chat-15b-production-test/` (the producer's log and Research brief 02's files, with its rerun)

**Modified**
- The guide's build and check: `work/build/scripts/phase-2/guide_build.py` (the stand-in and end-tag checks, the heading plates), `guide_check.js` (QC14d-1, the heading plates)
- Chapter 24: `work/build/scripts/phase-4/phase4_ch24_build.py`, `phase4_ch24_words.py`, `work/build/guide/chapters/24-reports.json` and its specimens, `work/build/app-kit/renderers/report-page.mjs`, `plates/report-page.css`, `specs/a03-report-page.json`, `specs/a44-research-brief-01.json`, `work/build/guide/code/c-24-report-reader.*`, A44's and A03's plates and exports
- Chapter 25: `phase4_ch25_build.py`, `phase4_ch25_words.py`, `25-print.json` and its specimens, `renderers/print-piece.mjs`, `slide-deck.mjs`, `print-parts.mjs`, `plates/print-piece.css`, A45 to A49's specs, plates and exports
- The print tools: `tools/print_fonts.py`, `slides_pptx.py`, `pdf_tags.py`, `press_pdf.py`, `color/preflight_summary.py` and its `20261205_Preflight-Summary.json`; `tools/app_plates.py` (the cross-type check); `work/build/app-kit/README.md` ("A research brief")
- The chart kit: specs S100 to S110 through `ch24_25_chart_specs.py`, four drawing options in `forms/comparison-cards.js`, `process-explainer.js`, `timeline.js`, `unit-chart.js` and `checks.js` (each off unless a spec sets it; the 96 approved charts byte for byte), `kit.css` returned to its approved bytes; `ch24_25_chart_data.py`, `ch24_25_chart_data_check.py`; three data sidecars
- Chapter 01: `work/build/scripts/phase-2/guide_editor_ch01.py` and `chapters/01-purpose.json` (Rule 01.9, DR-415)
- Every kit plate's recorded inputs, `plates/atlas-test.json`, the specimen manifests of chapters 20 to 23 (recorded input hashes only) and the exports manifest (the close's kit runs); A43's PDF (pinned stamps)
- The two specs files (corrections marked "(chat 15b)")
- `work/ledger/20261020_Decision-Log.md` (DR-408 to DR-416, D4-1173 to D4-1244), `20261020_Change-Ledger.md` (C-262 to C-273), `20261116_Deferred-Fixes-Register.md` (the chat 15b section)
- Outside the repository: Ghostscript and veraPDF installed in this container; the Round 2 environment's setup script saved

All commits are on `claude/friendly-brahmagupta-tonmfa`, pushed. `source/` and `deliverables/` are unchanged.
