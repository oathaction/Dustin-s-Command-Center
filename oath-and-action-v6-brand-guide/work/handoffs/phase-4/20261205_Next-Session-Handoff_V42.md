# Handoff for the next session: Oath & Action Edition 06 (forty-second handoff, December 5)

Written December 5, 2026, at the close of chat 15. A new session reads `CLAUDE.md`, then its start-of-session list, then this note. It replaces `work/handoffs/phase-4/20261204_Next-Session-Handoff_V41.md`. V5's sections 3 to 5, section 3 of V8 to V41, and section 3 below hold together. This chat logged DR-400 to DR-407 and the calls D4-1087 to D4-1172 (the main session's D4-1087 to D4-1091 and D4-1137 to D4-1170; the clerk numbered the owners' D4-1092 to D4-1136: the design director to D4-1104, the editor to D4-1119, Engineer R to D4-1125, Engineer P to D4-1130, the data lead to D4-1136); the change ledger runs to C-261 (C-262 is next). The next chat is chat 15b (work tracker row `c14`, continued).

## 1. Where things stand

Phase 4 is active (Gate 3, G3-01 to G3-09). Chat 15 ran on December 5 on "Oath & Action", which holds no data key; Round 2 has unrestricted network access, so the running session could not move onto it, and Dustin chose to go on here (DR-401). Nothing it built reads a key.

**Dustin's answers** (DR-400 to DR-407, his reply "Please proceed as recommended" with the V5 Polished file attached, and his direction): Q14d-7 by name (DR-400); proceed here (DR-401); Ghostscript and veraPDF installed (DR-402); print keeps the 16.5 pt baseline, with Rule 24.2 saying why, chapter 07 unchanged (DR-403, by name); V5's pages for board 3 and reference (DR-404); this chat builds and chat 15b reviews (DR-405); the plan (DR-406); and his direction for the report: exceptional, the work of a globally renowned branding and design firm, far beyond V5's, and about 20 pages (DR-407). The report runs to 20 pages, five sheets of 11 by 17 in (D4-1091).

**Q14d-7 applied** (D4-1090): `hugFlowing()` in `work/build/guide/shell/guide-shell.js` grows a stage by the in-flow content's reach past its specimen box. Probed at four widths on all 898 stages: the nine plates grow 16 px on phones, `s-22-9-failure` 12 px at 390 px and `s-16-11-correct` 6 px at 360 px (QC14d-4 closes with it); nothing moves at 1,024 or 1,440 px; no crop mark moves.

**Built:**
- **Chapter 24, Reports** (13 rules, 27 specimens, 399,240 bytes of its 520,000): Research brief 01 in twenty pages and three parts (A44, `specs/a44-research-brief-01.json`; A03 is its page 3), from chat 15a's specs corrected in place and the design director's `work/handoffs/phase-4/20261205_Chapter-24-Twenty-Page-Specs.md` (hand-overs 1 to 5: the running order, the rail on the outside edge, six new print styles, 17 templates, 20 pages in the lengths table, production for five sheets). Exports: twenty proof PNGs at 1,632 by 2,112 px, the reading PDF (veraPDF PDF/UA-1 compliant) and the press PDF (PDF/X-4 parts, CMYK through GRACoL 2013 uncoated, no Type 3 face). The report reader is chapter 24's own code set, `work/build/guide/code/c-24-report-reader.*`, named in Rule 24.3; chapter 18 is untouched.
- **Chapter 25, Print and presentation** (9 rules, 19 specimens, 218,658 bytes of its 240,000): the explainer's two faces (A45), the letterhead (A46), three slides with a PDF and a `.pptx` (A47), the 24 by 36 in poster (A48) and the table tent (A49), each with a reading PDF and a press PDF; Rule 25.9's preflight table from `color/preflight_summary.py`.
- **Charts:** S99 to S110 from one data file for the worked example, written from the editor's words by `work/build/scripts/phase-4/ch24_25_chart_specs.py` (kept in the repository); three form options in the chart kit (Requests 1 and 1b, `labels.compact`), every one of the 96 approved charts byte for byte.
- **CR-11 closed:** A43's PDF embeds the guide's faces as CID TrueType (`tools/print_fonts.py`), its pages the same but at glyph edges, its words the same.
- **Words** live in the editor's modules, `phase4_ch24_words.py` and `phase4_ch25_words.py`, which the design director's generators import.

**The creative director's scores** (`work/handoffs/phase-4/20261205_Chat-15-Creative-Director-Notes.md`): the running order review (six Musts, all taken); the first look, 7 of 20 pages and neither explainer face; the second look, 14 of 20 pages, the slides, poster and tent passing, the letterhead failing one Must. The last round (the brief's addendum 7.4) closed every Must the second look named, by the owners' notes; the creative director has not scored since, so chat 15b's review scores every page and piece.

**Checks on the final commit** (389368d9, clean worktree): the strict build exits 0 with no warning, 15,343,218 bytes, 466 rules, 888 specimens; the projection 15.89 MB, 114,680 bytes under 16 MB, past the 15.5 MB line (reported, not failed). `check-dimensions.py` 228 of 228; `export_checks.py` 160 of 160 views; the atlas test 1,408 pass. The four-width guide check without screenshots started at 03:21 UTC on that page and was still running when Dustin asked for the handoff at about 03:30 UTC; it was stopped and is not counted (D4-1171), so chat 15b runs it on its own final page.

**Published:** the progress page, privately (https://claude.ai/artifact/5RwLGBmYaHnCbuyHWzjvt9, version 1796441579-dcea), built by `work/build/scripts/phase-4/chat_15_progress_build.py`: the twenty pages as the booklet opens, V5's twelve beside them, chapter 25's pieces, the scores, the checks and what comes next. It asks nothing. The chapters page stays at version 19 until chat 15b.

**Waiting on Dustin, by name: Q15-6.** Rule 05.1 caps Newsprint at 85 percent of every view; a printed text page measures 92 to 94 percent. Recommended: read DR-310's long-page sentence for print, so the limits hold for the cover and each part's opening spread and spreads of running text may hold more Newsprint; Rule 24.4 says so and chapter 05 keeps its words. The other choice adds Stone or Charcoal panels to text pages only to meet the figure. Until he answers, the build lists the share on the fifteen light pages without failing (`"shares": "report"`). The reply line: "Chat 15: Q15-6 by name as recommended."

**The register's chat 15 section** (`work/ledger/20261116_Deferred-Fixes-Register.md`, "## Chat 15"): 39 rows and the outcomes of 26 earlier rows, every chat 15a row among them. Among the open rows: page 3's head leaves "free" alone (15-CD-1); the generator does not pass the editor's hyphenation list (DD15-8); slide 2's foot lacks its position (15-MS-1); the poster's "Bring a question" baseline (15-MS-2); SO-20 and SO-21 for chat 15b's evidence reader; QC14d-1; and the print tools' build-time stamps, which give A43's approved PDF and chapter 25's print files new bytes on every rebuild (Engineer R's request to Engineer P, D4-1170).

## 2. Next, in order: chat 15b

### A. Opening
On "Oath & Action Brand Polish - Round 2", chosen in the environment menu before the first message: `get_environment` first, then fetch the branch, V11's three setup steps, the three key tests, a strict build matching section 1's figures (15,343,218 bytes; only the colophon's build time may differ), and `apt-get install -y ghostscript` with veraPDF's headless install to `/opt/verapdf` if this container lacks them (the steps are in D4-1089; both are DR-402's). Copy `work/build/scripts/phase-4/browsers_gate.sh` into scratch and prove it.

### B. Q15-6, if Dustin answers it
With "as recommended": the editor adds DR-310's print reading to Rule 24.4's words, Engineer R sets `"shares"` to the reading, and the build fails a light page only where the cover or a part's opening spread passes the limits. With the other choice: the design director plans the panels and shows Dustin before any page changes.

### C. The review of chapters 24 and 25
Six readers under one review brief, as chat 14b ran: evidence and balance (every invented label, the Election Assistance Commission counts as of December 1, 2026, S04's slide title, SO-20 and SO-21); accessibility (a keyboard walk of the reader, the reading PDFs and the `.pptx` reading order, the mirrored rail against AL15a-8, block 03's one label against AL15a-11); words and readers with a simulated panel; craft and brand at twice size, with V5's pages beside; production (a simulated producer makes a four- or eight-page brief or a new slide from the chapters alone); and the creative director's first scores. Then the fix pass, DR-191's second pass, the rescore, the quick check and the four-width check. Fix QC14d-1 in `guide_check.js` and pin the print tools' stamps before the last kit run.

### D. Version 20 and Phase 4 board 3
The chapters page as version 20 with its exports (a patch: `index.html` and the exports that changed), then Phase 4 board 3: the twenty pages beside V5's twelve (DR-404), the print pieces at true size, the CMYK values for Dustin's word by name (DR-356), the poster headline against ADA 703.5's spacing (15a-DD-1), the press-proof readings (15a-DD-2, 15a-DD-3, Prussian beside Charcoal on page 8), and Q15-6 if still open. If the room runs short, split as chats 14b and 14c did: the review and fix pass in 15b, board 3 in 15c.

## 3. Working notes added this chat

- **The wrong environment, an eighth time.** Choose "Oath & Action Brand Polish - Round 2" in the menu before the first message.
- **A words module per chapter.** The editor owned `phase4_ch24_words.py` and `phase4_ch25_words.py`, which the design director's generators import, so the two worked at once with no turn-taking in one file (D4-1138).
- **Run the running order past the creative director before the build.** Its six Musts (the center spread, one red, the rail's geometry, the acts, page 3, Prussian's conditions) cost one short turn and changed nothing built.
- **Fault on overflow from the first page.** The creative director's ranked item 1 made the builds fail on any text box past its slot or any ⟦key⟧; after that, each fitting round between words, charts and layout came back with exact measures. Four rounds fitted twenty pages and seven pieces.
- **The kit's checks and the guide's strict build differ.** The kit passed plates the strict build then failed: identity masters drawn in self-closed tags, heading elements inside a specimen, and every plate stale after a chart kit form changed. Run the strict build after any kit change before calling a build the one of record.
- **A chart kit form edit stales every kit plate,** since each records the chart kit's forms as inputs. Plan one final kit run of every chapter's run order at the close (chat 14d's form); it took about 15 minutes.
- **Pin build-time stamps in print tools.** fontTools, Ghostscript's subset tags and the `.pptx` zip times move a file's bytes on each rebuild, which breaks byte-for-byte proofs.
- **Copy an owner's scripts into the repository before it closes.** The data lead's spec writer lived in scratch; the main session copied it in to rerun it after the editor's last words (D4-1164).
- **Times, again.** The main session's hand-written times in messages ran up to four minutes ahead of the clock; read `date -u` in its own call before any time (D4-1156).
- **Context.** This chat ran seven agents (the design director, the editor, Engineers R and P, the data lead, the creative director and a clerk) with about forty resumed turns; the main session relayed every hand-over.

## 4. Starting prompt for the new chat

```
I'm continuing the Oath & Action Edition 06 brand guide rebuild. All work is on the branch claude/friendly-brahmagupta-tonmfa in the oathaction/Dustin-s-Command-Center repo, in the folder oath-and-action-v6-brand-guide/. Fetch that branch and work from it. Keep committing and pushing to it unless I say otherwise.

Phase 4 is active. Chat 15 built chapter 24 (Reports, the twenty-page Research brief 01) and chapter 25 (Print and presentation) and published a progress page. This is chat 15b, as handoff V42 sets it: first my answer to chat 15's Q15-6, if the line below gives it, then the review of chapters 24 and 25, the fix pass, the chapters page as version 20 and Phase 4 board 3.

Before you do anything else, read these in order:
1. oath-and-action-v6-brand-guide/CLAUDE.md (the studio rules), then its start-of-session reading list: the decision log (from "## Gate 3, approved by Dustin" to the end; read the DR rows and the last chat's main-session rows in full and search the rest), the change ledger (to the last C row), the open questions, and the Gate 3 report (work/ledger/20261120_Gate-3-Report.md), sections 9 and 10.
2. oath-and-action-v6-brand-guide/work/handoffs/phase-4/20261205_Next-Session-Handoff_V42.md, then section 3 of V5 to V41's handoffs, the chat 15 brief (work/handoffs/phase-4/20261205_Chat-15-Brief.md, the form for this chat's briefs, with its addenda), the twenty-page specs (work/handoffs/phase-4/20261205_Chapter-24-Twenty-Page-Specs.md) and chat 15a's specs they build on (work/handoffs/phase-4/20261201_Chapter-24-25-Specs.md), the creative director's chat 15 notes (work/handoffs/phase-4/20261205_Chat-15-Creative-Director-Notes.md), the chat 14b review brief (work/handoffs/phase-4/20261201_Chat-14b-Review-Brief.md, the form for the review), the application kit's README (work/build/app-kit/README.md), Master Brief sections 6, 16, 18, 19 and 22, and the deferred fixes register (work/ledger/20261116_Deferred-Fixes-Register.md): the sections for chats 15a and 15.

This session should run on the "Oath & Action Brand Polish - Round 2" environment (DR-300). Data keys are saved there: the api.data.gov key for api.open.fec.gov and api.congress.gov, and the Census key as CENSUS_API_KEY. Test each with one request before use. Never ask me to paste a key into the chat.

Nonpartisan means one standard of evidence for everyone, with findings reported as the record shows them, even when they fall more on one side (DR-93). Never manufacture balance.

Settled and not to be changed: the Civic Line icons (DR-144) with the redraws and new drawings I approved (DR-156 to DR-182, DR-207 to DR-211, DR-216, DR-217); Reforms R-01 and R-02 like every other reform (DR-223); the atlas visual system (DR-36); the chart system (Explainer on Newsprint with diverging pair B, DR-52 to DR-61); the chapter 14 coverage plan and build order (DR-62, DR-63); the chart rules of DR-64, with DR-255's one exception; chapter 02's writing rules (DR-73 to DR-83); chapters 13, 14 and 15 as approved at Gate 3, chapters 16, 20 and 21 as approved on board 1 (DR-329), and chapters 22 and 23 as approved on board 2 (DR-371), each with only the changes my answers make by name; and every answer I have given from DR-95 on, including DR-225 to DR-407, my Gate 3 decisions and my board 1 and board 2 answers. Size allocations move as content needs; only the page's 16 MB is fixed (DR-271).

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

My answer to chat 15's Q15-6 (V42 section 1), if I have given it here:
```

Dustin adds his reply line under the prompt's last line, for example "Chat 15: Q15-6 by name as recommended." With no line there, chat 15b asks again in its plan.

## 5. Change log of this chat

**Created**
- `work/handoffs/phase-4/20261205_Chat-15-Brief.md`; the twenty-page specs `20261205_Chapter-24-Twenty-Page-Specs.md`; the owners' notes `20261205_Chat-15-Design-Director-Notes.md`, `-Editor-Notes.md`, `-Engineer-R-Notes.md`, `-Engineer-P-Notes.md`, `-Dataviz-Lead-Notes.md`, `-Creative-Director-Notes.md`, `-Clerk-Notes.md`; this handoff
- `work/handoffs/phase-4/chat-15-v5-report/` (V5's twelve report pages and a contact sheet, WebP)
- `work/build/app-kit/color/` (the GRACoL profile, `print_inks.py`, the print inks JSON, `preflight_summary.py`); `work/build/app-kit/tools/press_pdf.py`, `print_fonts.py`; the new renderers and content files A44 to A49; their plates and exports
- `work/build/guide/code/c-24-report-reader.html`, `.css`, `.js`
- `work/build/scripts/phase-4/phase4_ch24_build.py`, `phase4_ch25_build.py`, `phase4_ch24_words.py`, `phase4_ch25_words.py`, `ch24_25_chart_specs.py`, `ch24_25_chart_data.py`, `ch24_25_chart_data_check.py`, `chat_15_progress_build.py`
- `work/build/guide/chapters/24-reports.json`, `25-print.json` and their specimens; `work/build/chart-kit/specs/s99.json` to `s110.json` with their data files and sidecars
- `work/boards/phase-4/chat-15/` (the progress page and its pictures, the build report and the four-width results)

**Modified**
- `work/build/guide/shell/guide-shell.js` (DR-400); `work/build/scripts/phase-3/guide_charts.py` (the allocations, C-253)
- `work/handoffs/phase-4/20261201_Chapter-24-25-Specs.md` (corrected in place, "(chat 15)")
- The application kit's shared files, renderers and `tools/pdf_tags.py`; A43's PDF (CR-11); the chart kit's forms; every kit plate and four specimen manifests in the final kit run; the exports manifest; A03's two old exports removed
- `work/ledger/20261020_Decision-Log.md` (DR-400 to DR-407, D4-1087 to D4-1172), `20261020_Change-Ledger.md` (C-250 to C-261), `20261116_Deferred-Fixes-Register.md` (the chat 15 section)
- Outside the repository: Ghostscript and veraPDF installed in this container; the progress page published privately

All commits are on `claude/friendly-brahmagupta-tonmfa`, pushed. `source/` and `deliverables/` are unchanged.
