# Handoff for the next session: Oath & Action Edition 06 (thirty-eighth handoff, December 1)

Written December 1, 2026, at the close of chat 14. A new session reads `CLAUDE.md`, then its start-of-session list, then this note. It replaces `work/handoffs/phase-4/20261129_Next-Session-Handoff_V37.md`. V5's sections 3 to 5, section 3 of V8 to V37, and section 3 below hold together. This chat logged DR-348 to DR-352 and the calls D4-730 to D4-841 (the main session's D4-730 to D4-746 and D4-836 to D4-841, the owners' D4-747 to D4-835); the change ledger runs to C-226 (C-227 is next; D4-842 is next). The next chat is chat 14b (work tracker row `c13b`).

## 1. Where things stand

Phase 4 is active (Gate 3, G3-01 to G3-09). Chat 14 ran on December 1 on "Oath & Action" with no data key, at Dustin's word (DR-348); the work read none. Dustin split it (DR-349): chat 14 fixed the closing check's failures and built chapter 23's last three channels and the video frames; chat 14b reviews chapters 22 and 23 and shows Phase 4 board 2.

**The closing check's failures, fixed (QC13b-1 to QC13b-6).** V37's single cause held only in part (D4-733): the kit's frames were already C4 page frames. Engineer Q's diagnosis found four kinds of off-scale words (the platform's own type, our cards at export size, our exports shown inside a platform's page, overlay labels), two faults in the guide check itself, and four failures with causes other than the register's (QC13b-5 was a missing space between the tagline's two spans). The design director ruled DQ-1 to DQ-6; the guide check now reads platform type against the floor alone (`data-oa-type="platform"`), our cards at their feed width (a written card scale), our exports inside a page as images (`data-oa-image`), and overlay labels as numbered keys of 13 px or more with a live legend under the frame; 26 new self-test plants prove each narrowed test still catches our own words (176 of 176 faults caught, 72 of 72 allowed cases left alone). The editor recast all 46 "the studio" phrases. The quick check on commit f4bd55e6 passes: 430 rules, 868 specimens, 0 failures at 1440 and 390 px (D4-743).

**Chapter 23, complete.** Rules 23.11 to 23.24 in four new groups (the video frames 4, YouTube 3, TikTok 3, LinkedIn 4), with Rule 23.1's avatar rows for all seven platforms. From the research lead's rereads (December 1; the specifications JSON written once at 20:18:05 UTC, 80 rows), the accessibility lead's AL-53 to AL-74, the data lead's DL14-1 to DL14-12 and sign-offs SO-8 to SO-12 (all hold), the design director's DD-4a to DD-4f and the editor's words. Engineer V extended `video-frame.mjs` and `social.mjs` and wrote `document.mjs` and `tools/pdf_tags.py`: A38 (the video frames, with WebVTT and SRT captions from one cue list and a transcript), A39 (YouTube), A40 (TikTok's five photos), A41 (LinkedIn's profiles), A43 (a tagged PDF document post) and A22's YouTube, TikTok and LinkedIn avatar views. 191 exports pass `check-dimensions.py`, 34 views pass `export_checks.py`, and the accessibility lead's checks on every new export find 0 fails. Every export that existed before this chat is byte for byte the same, chapter 16's A21 included. The video's end frame names a real dated step: comment to the Census Bureau on the American Community Survey's questions by January 4, 2027 (FR Doc. 2026-22322). Chapter 23 stays in `IN_PROGRESS` with chapter 22 until board 2 (D4-741).

**DR-350 and DR-351, drawn for board 2.** S04 on a phone both ways (version A, the whole source line, in the chapter; version B, a shorter line on screen, on the board only), and S95's story crop as a proposal beside its approved spec, which is unchanged (`work/boards/phase-4/chat-14/dr-351-proposal/` and the two `20261201_Instagram-Story-S95-Card-Proposal` PNGs in `work/build/exports/phase-4/`, kept out of the exports manifest).

**The page of record:** the strict build of commit 195d7506, 14,666,602 bytes, 24 chapters, 444 rules, 842 specimens, exit 0, 0 warnings. Chapter 22 354,442 against 386,000; chapter 23 765,805 against 875,000. The projection is 15.76 MB, about 240,750 bytes under 16 MB. Chapters 16 and 20 weigh 3,255 and 102 bytes more than at chat 13b's close: build attributions of shared styles (the video frames' style counts in chapter 16, the first chapter to draw it), with no word, plate or pixel of either approved chapter moved (D4-836).

**The closing check passes.** The first closing run (on commit df810e48) failed 4 times, all in chapter 23's new plates: 27 overlay numerals at 12.0 to 12.2 px at 390 px with the switch on, and the tagline split across two caption cues (D4-839). Engineer V sized the numerals for the plate's 262 px row and the editor put the tagline in one cue of two lines; the quick check without screenshots on commit 195d7506 then passed, 23:05:45 to 23:53:11 UTC: 444 rules, 898 specimens, 5,373 same-page links, 0 failures at 1440 and 390 px, every other test passing (D4-841). Its file is `work/boards/phase-4/chat-14/20261201_Quick-Check-Results-Close.json`; the failed run is kept beside it as `20261201_Quick-Check-Results-Close-Failed.json`.

**Published:** this chat’s progress board at https://claude.ai/artifact/1noKUhXZ9RP17P6nWkgbGu (version 2; asks nothing; 86 pictures). Unchanged: board 1 at https://claude.ai/artifact/51DCjuwjxqj4RNisSFuFfd, the chapters page as version 16 at https://claude.ai/artifact/9pWY47rkVa8N2SFwAPExTF, chat 13b's progress board at https://claude.ai/artifact/4GJYSGSsV64ZpKyfJ92FDF. The work tracker is at https://claude.ai/artifact/57na3V5WrhNayPNYxXLaHA (row `c13` done; `c13b` is chat 14b).

**Chat 15a, running beside this chat (DR-352).** A second session on "Oath & Action Brand Polish - Round 2" writes chapters 24 and 25's facts, content and specifications on its own branch, `claude/oa-chat-15a`, new files only, its calls numbered 15a-1 on. At 22:08 UTC its tip was 8cf13c27 (the report's figure check, the print and slide specifications, the editor's words, DD15a-1 to DD15a-7 with ten comps, a creative director's review, its fix pass started). It had not closed when chat 14 did, so its notes are not in the ledgers (D4-746).

## 2. Next, in order: chat 14b

### A. Opening
On "Oath & Action Brand Polish - Round 2", chosen in the environment menu before the first message (DR-300): `get_environment` first, then fetch the branch, V11's three setup steps, the three key tests, and a strict build matching section 1's figures. Write the chat's brief from `work/handoffs/phase-4/20261201_Chat-14-Brief.md`'s form with this chat's scratch path, lock and browser gate; recreate `browsers.sh` from that brief's words (it says WAIT at two browsers, under 4 GB free or at load 4). Then fetch `claude/oa-chat-15a`: if chat 15a has written its closing handoff note, merge the branch (it adds new files only) and number its 15a- calls into the decision log after the last D4 row, with change ledger rows from C-226; if it has not closed, leave it for chat 15 and say so.

### B. The review of chapters 22 and 23, the fix pass, the rescore
The six readings with the simulated panel (evidence and balance; accessibility; words and readers; craft and brand at twice size; production, where a simulated producer makes one new application from the chapters alone; the creative director's scores), one fix pass, DR-191's short second pass, and the creative director's scores: an item ships at 4 or more on all six criteria. The fix pass takes the register's rows marked "For chat 14b's fix pass": AL13b-2, AL13b-4 (chapter 22's plates take DR-332's phone treatment, D4-720), AL13b-5 to AL13b-10, BB13b-1 to BB13b-4, AL14-2 to AL14-9 (AL14-2, the transcript's 35 broken cue lines, and AL14-3, Rule 23.12 naming 2.3.1 with no rule stating the flash limit, are medium), the new hinge headlines' widths, and FU2's four word limits into the platform specifications (one JSON write before the kit's final rebuild; a write stales every plate that hashes it). Then the quick check and the four-width guide check on the final page.

### C. Phase 4 board 2
Every channel's applications at true size with their safe-area overlays and export sizes (Substack, the working email at 600 and 375 px with images off, X, Threads, Instagram, YouTube, TikTok, LinkedIn and the video frames), and, for Dustin's answer:
- the handles once he names them (DR-302);
- the Substack wordmark upload test (RL13b2-4: A23 at 3,180 by 288 px, which Substack's uploader may limit to 21:4);
- the publishing cadence for the welcome emails (ED2-NF4);
- the Substack post's 1440 px Newsprint share under Substack's own layout (DD2-NF1);
- Instagram's 3:4 posts beside our 4:5 (DD2-NF4);
- screenshots only his accounts can take: RL13b-1 (X), RL13b-2 (Instagram), RL14-1 (LinkedIn's personal cover footprint), RL14-3 (YouTube's player controls, captions and watermark) and the live platform sizes still unread;
- DR-350: S04 on a phone, version A or B, with version B's captions (AL-73: the voice reads the whole line, about 25 s more, or a WebVTT NOTE; ED14-3, DD14-NF3, D4-742) and the line under the second tall frame;
- DR-351: S95's third crop for the story (DL13b-NF1, DL14-NF2), approved into S95's spec or not;
- ED14-1, by name: the video's title frame now speaks its question and holds it 3 s, so A38 differs from chapter 16's approved storyboard at 0:00 to 0:03;
- chapter 16, by name (approved on board 1, DR-329; D4-734): DD14-NF1 with EQ14-2 (Rule 16.11's overlay labels, the fix CL12b-1 and CD12b-S2 made in chapter 23) and DL14-NF1 (A21's storyboard across the landscape title-safe width, CD12b-S4); AL14-1 with RL14-2 (chapter 16's upright frame reaches into the zone Google publishes for Shorts ads; not a fault while it posts only to TikTok and Reels);
- DD14-NF2 with RL14-5 (the YouTube banner on a TV, not measured); EQ14-1 and EQ14-3, low.
When the chapters page is next published, item 4's 18 exports go up beside it as supporting files (`exports/<file>`), or its 21 lines open nothing.

### D. Then chat 15
Chapter 24 (the report) and chapter 25 (print and presentation), built from chat 15a's specifications, their review, the fix pass and Phase 4 board 3.

## 3. Working notes added this chat

- **The wrong environment, a seventh time.** Choose Round 2 in the menu before the first message.
- **Diagnose before fixing.** The handoff's reading of the failure was wrong in part; the engineer's diagnosis against the check's code, written before any file changed, found the real causes in 17 minutes and turned six design calls into one ruling round.
- **Two engineers, one writer per file.** Engineer Q held the fixes (`kit-frame.mjs`, `social.mjs`, the generators) while Engineer V drew the new channels in `video-frame.mjs` and new files, taking `social.mjs` only after Q wrote it done. Hand-over lines in the notes ("<file>: done, <owner>'s now, HH:MM UTC") kept every turn clean.
- **The rulings came before the specs again,** and the editor drafted the new words in its notes while others held the generator, so its turn took 12 minutes.
- **`kit-frame.mjs` imports `video-frame.mjs`,** so an edit to `video-frame.mjs` stales every chapter 22 and 23 plate as well as A21; so does any edit to `oa-app.mjs` (every plate, A01 to A43). Each rebuild here proved every existing export byte for byte.
- **Compare pixels in all four channels.** Engineer V's first comparisons read the alpha channel alone; byte comparison or an RGBA comparison is the proof.
- **Check a clean worktree of a commit.** The quick check ran twice on `git worktree` copies in scratch, so the owners kept working through its 50 minutes.
- **Run the gate on its own call.** Three owners slipped by chaining the gate into a build command (D4-745).
- **A parallel session on its own branch** (chat 15a) ran beside this chat writing new files only; merge it after it closes, never mid-run.
- **Context.** This chat ran ten agent runs with about twenty resumed turns; the main session relayed short summaries and its context held.

## 4. Starting prompt for the new chat

```
I'm continuing the Oath & Action Edition 06 brand guide rebuild. All work is on the branch claude/friendly-brahmagupta-tonmfa in the oathaction/Dustin-s-Command-Center repo, in the folder oath-and-action-v6-brand-guide/. Fetch that branch and work from it. Keep committing and pushing to it unless I say otherwise.

Phase 4 is active. Chat 14 fixed chat 13b's closing check failures (the quick check passes) and finished chapter 23 with YouTube, TikTok, LinkedIn and the video frames. This is chat 14b, as handoff V38 sets it: merge chat 15a's branch if it has closed, then the review of chapters 22 and 23 with its fix pass and the creative director's rescore, then Phase 4 board 2.

Chat 14's closing quick check may still be running when this chat starts. Fetch the branch again before your first commit, and before the review read the check's result in the decision log (D4-841) and in work/boards/phase-4/chat-14/. If it failed, fixing it comes first.

Before you do anything else, read these in order:
1. oath-and-action-v6-brand-guide/CLAUDE.md (the studio rules), then its start-of-session reading list: the decision log (from "## Gate 3, approved by Dustin" to the end; read the DR rows and the last chat's main-session rows in full and search the rest), the change ledger (to C-226), the open questions, and the Gate 3 report (work/ledger/20261120_Gate-3-Report.md), sections 9 and 10.
2. oath-and-action-v6-brand-guide/work/handoffs/phase-4/20261201_Next-Session-Handoff_V38.md, then section 3 of V5 to V37's handoffs, the chat 14 brief (work/handoffs/phase-4/20261201_Chat-14-Brief.md, the form for this chat's brief), the chapter 22 and 23 specs (work/handoffs/phase-4/20261125_Chapter-22-23-Specs.md), the platform specifications (work/research/*_Platform-Specifications.md), the Phase 4 prompt (brief/phase-prompts/20261020_V6-Phase-4-Applications-And-Reports.md), Master Brief sections 6, 16, 18 and 22, and the deferred fixes register (work/ledger/20261116_Deferred-Fixes-Register.md): the sections for chats 13b and 14.

This session should run on the "Oath & Action Brand Polish - Round 2" environment (DR-300). Data keys are saved there: the api.data.gov key for api.open.fec.gov and api.congress.gov, and the Census key as CENSUS_API_KEY. Test each with one request before use. Never ask me to paste a key into the chat.

Nonpartisan means one standard of evidence for everyone, with findings reported as the record shows them, even when they fall more on one side (DR-93). Never manufacture balance.

Settled and not to be changed: the Civic Line icons (DR-144) with the redraws and new drawings I approved (DR-156 to DR-182, DR-207 to DR-211, DR-216, DR-217); Reforms R-01 and R-02 like every other reform (DR-223); the atlas visual system (DR-36); the chart system (Explainer on Newsprint with diverging pair B, DR-52 to DR-61); the chapter 14 coverage plan and build order (DR-62, DR-63); the chart rules of DR-64, with DR-255's one exception; chapter 02's writing rules (DR-73 to DR-83); chapters 13, 14 and 15 as approved at Gate 3, and chapters 16, 20 and 21 as approved on board 1 (DR-329), each with only the changes my answers make by name; and every answer I have given from DR-95 on, including DR-225 to DR-352, my Gate 3 decisions and my board 1 answers. Size allocations move as content needs; only the page's 16 MB is fixed (DR-271).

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
- `work/handoffs/phase-4/20261201_Chat-14-Brief.md`; the owners' notes `20261201_Chat-14-Engineer-Q-Notes.md`, `-Engineer-V-Notes.md`, `-Editor-Notes.md`, `-Research-Lead-Notes.md`, `-Accessibility-Lead-Notes.md`, `-Design-Director-Notes.md`, `-Dataviz-Lead-Notes.md`, `-Clerk-Notes.md`, `-Board-Builder-Notes.md`; this handoff
- `work/build/app-kit/renderers/document.mjs`, `work/build/app-kit/tools/pdf_tags.py`; specs `a38` to `a41` and `a43`; their plates; the exports dated 20261201 in `work/build/exports/phase-4/`
- Chapter 23's specimens for Rules 23.11 to 23.24 in `work/build/guide/specimens/`
- `work/build/scripts/phase-4/chat_14_progress_build.py`; `work/boards/phase-4/chat-14/` (the progress board and its pictures, the DR-351 proposal, the two quick checks' results and build reports)

**Modified**
- `work/build/scripts/phase-2/guide_check.js` (DQ-1 to DQ-6, stateWords, 26 plants); `work/build/app-kit/oa-app.mjs`, `renderers/kit-frame.mjs`, `substack.mjs`, `social.mjs`, `video-frame.mjs` as C-216 and C-221 name them; `check-dimensions.py`, `tools/export_checks.py`
- `work/build/scripts/phase-4/phase4_ch22_build.py`, `phase4_ch23_build.py`; chapters 22 and 23's chapter files, manifests and specimens; the plates A01 to A43 and the manifests of chapters 16, 20, 21 and 22 (recorded hashes only for the approved chapters)
- `work/build/scripts/phase-2/stage_c_ch19_build.py` and `s-19-criteria.html` (chapter 19's map)
- `work/research/20261121_Platform-Specifications.md` and `.json`
- `work/handoffs/phase-4/20261125_Chapter-22-23-Specs.md` (DD-4a to DD-4f)
- `work/ledger/20261020_Decision-Log.md` (DR-348 to DR-352, D4-730 to D4-835 and the close's rows), `20261020_Change-Ledger.md` (C-216 to C-225), `20261116_Deferred-Fixes-Register.md` (the chat 14 section)
- Outside the repository: the work tracker's row `c13`

All commits are on `claude/friendly-brahmagupta-tonmfa`, pushed. `source/` and `deliverables/` are unchanged.
