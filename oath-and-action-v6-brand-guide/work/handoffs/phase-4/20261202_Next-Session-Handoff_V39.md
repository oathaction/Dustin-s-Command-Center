# Handoff for the next session: Oath & Action Edition 06 (thirty-ninth handoff, December 2)

Written December 2, 2026, at the close of chat 14b. A new session reads `CLAUDE.md`, then its start-of-session list, then this note. It replaces `work/handoffs/phase-4/20261201_Next-Session-Handoff_V38.md`. V5's sections 3 to 5, section 3 of V8 to V38, and section 3 below hold together. This chat logged DR-353 to DR-364 and the calls 15a-1 to 15a-120 and D4-842 to D4-943 (the main session's opening D4-842 to D4-851, the owners' D4-852 to D4-923, the main session's D4-924 to D4-940 and the close's D4-941 to D4-943); the change ledger runs to C-237 (C-238 is next). The next chat is chat 14c (work tracker row `c13c`).

## 1. Where things stand

Phase 4 is active (Gate 3, G3-01 to G3-09). Chat 14b ran on December 1 and 2 on "Oath & Action Brand Polish - Round 2", the right environment for the first time since chat 12b; the three key tests passed at 23:17:55 UTC (D4-843). Chat 14's closing quick check passed (D4-841), so no fix came first.

**Chat 15a, merged and logged.** Its closing note was on its branch, so the branch merged at the opening (commit b18b8171, 35 new files, none changed; D4-845). Its eight answers are DR-353 to DR-360, its calls 15a-1 to 15a-120 sit under "## Chat 15a" in the decision log, its 23 unfixed rows are in the register's chat 15a section, and C-227 records the merge. Chat 15a's print and slide rows joined the platform specifications in this chat's one write (below).

**Dustin's answers this chat** (DR-361 to DR-364, "As recommended"): the plan with a six-agent review; board 2's timing decided at the fix pass's end; the screenshots and the handles wait for board 2; the chapters page goes up privately as version 17 just before board 2, with the exports its lines open beside it.

**The review of chapters 22 and 23** (`work/handoffs/phase-4/20261201_Chat-14b-Review-Brief.md`), six agents on the page of record and a shared capture set:

| Reading | Score | Must | Should |
|---|---|---|---|
| Evidence and balance (every figure rebuilt with the keys; all matched) | 4 | 1 | 8 |
| Accessibility (446 contrast runs on the exports, 0 fails) | 3 | 2 | 10 |
| Words and readers, with a simulated panel (DR-202) | 3 | 4 | 19 |
| Craft and brand at twice size | 3 | 5 | 8 |
| Production (a simulated producer made only the LinkedIn card) | 2 | 2 | 10 |
| Creative director | 3 of 14 items pass | 9 | 12 |

**The fix pass** (`work/handoffs/phase-4/20261201_Chat-14b-Fix-Brief.md`, its section 6 holding five addenda by code and owner) ran with the editor (five turns), a design director (three turns), Engineer R (the renderers, specs, plates and exports) and, from Addendum 5, Engineer T (the kit's tools, README and shared files). The larger changes:
- Every social card now takes a plain headline with no B (CE1: none of the seven charts is a rule, so Rule 02.27's hinge had nothing to name; approved Rule 14.141's card already works that way). The red ampersand now appears on no card, only in the avatar. Board 2 shows the cards before and after, by name.
- The video's script and transcript carry Illustrative (CE3, ST-3), the step says the American Community Survey is a different survey (RP1), the transcript reads in sentences with the speaker named once (AL14-2), the "274 laws in 2023 and 2024" wording is gone from chapter 23 (ST-1), and every alt that stated our estimate as a measure now says so (AX-1).
- Chapter 22's plates take DR-332's phone treatment, as do chapter 23's posted files, carousel and link frames (AL13b-4, AX-5, CD-M9); four failure plates are drawn from the chart kit's own drawings (CD-M8); three correct plates no longer show their rule's fault (CD-M1 to CD-M3); one overlay vocabulary of five forms across both chapters (CR-12).
- The kit: a README with one recipe a kind of application (PR-M1 part 1); a faulted build writes nothing (PR-M2); each application's input record is whole (PR-S1); `pdf_tags.py` reports without writing; `check-dimensions.py` and `export_checks.py` read every export; the guide check's narrowed tests check where each mark sits (PR-S2; self-test 186 of 186 planted faults caught, 78 of 78 allowed cases quiet). Content files carry their own words for the video only; the carousel and the Substack still have no command for a new chart yet (PR-M1 part 2, in the register).
- The specifications file's one write (01:12:24 UTC, its .md in step at 01:14:51): 80 rows to 110, FU2's four word limits and chat 15a's print and slide rows; no size, safe area or limit moved on the 65 rows it did not name.
- Chapter 19's map takes Rule 22.9 under 1.4.1 and Rule 23.12 under 2.3.1, which moves from part to Met; chapter 19's opener counts moved with it. Shown on board 2 by name.

The evidence reader signed off every word that states or frames a chart (SB-1, 17 of 18 with one sent back and fixed; SB-2, 9 of 9). The accessibility reader's second pass: AX-1 to AX-12 and the AL rows hold, with two small remainders in the register. DR-191's short second pass fixed the rescore's last two slips. **The creative director's scores: 14 of 14 items at 4 or more on all six criteria** (`work/handoffs/phase-4/20261202_Chat-14b-CD-Rescore.md` and `.json`; 3 at the first pass, 11 after the fix pass, 14 after the second pass). It signs both chapters and the exports.

**Approved chapters stayed as approved.** Engineer T's landing of `oa-app.mjs` and `lib.mjs` (01:28:17 UTC) and every chapter's run order proved chapters 16, 20 and 21's 155 exports byte for byte; their plates moved only in write time and input record. Fixes that belong in approved chapters are listed for board 2 (section 2C), unmade.

**The page of record:** the strict build of commit c1f320f7, 14,646,880 bytes, 24 chapters, 444 rules, 842 specimens, exit 0, 0 warnings. Chapter 22 340,329 against 386,000; chapter 23 759,343 against 875,000; chapters 16, 20 and 21 at 285,534, 786,585 and 1,258,000. The projection is 15.76 MB, about 240,000 bytes under 16 MB. 194 of 194 exports pass `check-dimensions.py`.

**The closing check:** the four-width guide check without screenshots on a clean worktree of c1f320f7 passed, 03:46:47 to 04:47:48 UTC: 1440, 1024, 390 and 360 px, 444 rules, 898 specimens, 5,381 same-page links, 0 failures, and every other test passed (D4-942). The first run, on 6f01e99c, failed at 360 px on 29 overlay keys drawn at 12.86 px in three chapter 23 plates (D4-941); it is kept but not counted. Both runs' results and build reports are in `work/boards/phase-4/chat-14b/`.

**A container restart** at about 01:12 UTC stopped both engineers mid-run; what was on disk was committed first, the Python packages reinstalled, and both resumed by ID with nothing lost.

**Published:** nothing new this chat. Board 1, the chapters page as version 16, chat 13b's and chat 14's progress boards and the work tracker are unchanged in address (V38 section 1); the tracker's row `c13b` is set done and row `c13c` added.

## 2. Next, in order: chat 14c

### A. Opening
On "Oath & Action Brand Polish - Round 2", chosen in the environment menu before the first message (DR-300): `get_environment` first, then fetch the branch, V11's three setup steps (skia-pathops imports as `pathops`), the three key tests, and a strict build matching section 1's figures. Write the chat's brief from `work/handoffs/phase-4/20261201_Chat-14b-Review-Brief.md`'s form with this chat's scratch path; copy `work/build/scripts/phase-4/browsers_gate.sh` into scratch and prove it (WAIT at two browsers, under 4 GB free or at load 4).

### B. The chapters page as version 17 (DR-364)
The strict build of the tree, published privately to the chapters page's address (https://claude.ai/artifact/9pWY47rkVa8N2SFwAPExTF) as version 17 after the main session reads its text by script, with the exports that item 4's 21 lines and chapters 22 and 23's lines open beside it as supporting files (`exports/<file>`), or those lines open nothing. List every line's target and check each file exists before the publish.

### C. Phase 4 board 2
Every channel's applications at true size with their safe-area overlays and export sizes (Substack, the working email at 600 and 375 px with images off, X, Threads, Instagram, YouTube, TikTok, LinkedIn and the video frames), the rescore table with every item's scores, before and after for each Must fix that touched a correct plate or an export, and the kit README's table of contents beside the applications. `work/build/scripts/phase-4/review_capture.cjs` makes a capture set from a strict build (edit its two selectors for other chapters). For Dustin's answer:

From V38 section 2C, still open:
- the handles once he names them (DR-302);
- the Substack wordmark upload test (RL13b2-4: A23 at 3,180 by 288 px, which Substack's uploader may limit to 21:4), with a 21:4 fallback drawn so either answer works;
- the publishing cadence for the welcome emails (ED2-NF4, with CE7: the welcome promises one dated step in every issue and names a cadence only once he sets one);
- the Substack post's 1440 px Newsprint share under Substack's own layout (DD2-NF1), with the 4:5 chart cards at 88.6 to 89.1 percent Newsprint (S95, S28; the approved kit): read Rule 05.1 as binding layouts we compose, an approved chart placed whole measured as information;
- Instagram's 3:4 posts beside our 4:5 (DD2-NF4);
- screenshots only his accounts can take, as a checklist naming where each answer lands: RL13b-1 (X), RL13b-2 (Instagram), RL14-1 (LinkedIn's personal cover), RL14-3 (YouTube's player controls) and the live sizes still unread;
- DR-350: S04 on a phone, version A or B, each with its smallest word measured at a 390 px phone's scale, with version B's captions (AL-73's three options; the simulated deaf reader never met the whole line in version B) and the line under the second tall frame. The creative director recommends B;
- DR-351: S95's story crop beside today's story (A36), in a phone with Instagram's reply bar; Instagram takes no alt on a story, so every word on it also sits in S95's post words and alt. The creative director recommends keeping A36;
- ED14-1 by name: the video's title frame speaks its question and holds it 3 s, so A38 differs from chapter 16's approved storyboard at 0:00 to 0:03; show both endings;
- chapter 16 by name: DD14-NF1 with EQ14-2, DL14-NF1, AL14-1 with RL14-2, each original beside its proposal;
- DD14-NF2 with RL14-5; EQ14-1 and EQ14-3, low.

New from this chat (details in the register's chat 14b section and the reports' "For Dustin" sections):
- CE1 by name: every card's plain headline, the red ampersand on no card, the cards before and after;
- S17's title in the approved chart kit ("enacted 274 public laws in 2023 and 2024"; 65 became law in January 2025): recommended "The 118th Congress, which sat in 2023 and 2024, produced 274 public laws, the fewest of the ten Congresses charted.";
- S95's card line and post words without their qualification (approved kit): recommended adding "Sentences of more than one year; in six states the rate includes jail populations", A34 and A36 following;
- how Rule 01.9 counts a chapter with fewer than four examples, and whether a step counts with the post it ends (NB-1; read that way until he answers);
- L8 in a vertical video's top right (approved Rule 12.3; A21 and A38): it sits in Meta's top 14 percent and under the apps' icons; recommended signing inside the shared safe area, and L8 wholly above y 54 on landscape frames;
- forced colors repaint every kit frame, approved chapters 16, 20 and 21 included (the Charcoal band vanishes; words stay readable);
- the email's type: Helvetica and Arial only; weigh Inter for the mail apps that draw web fonts (now or Phase 5);
- approved chapters' leftovers by name: A01's alt says "the lockmark" (AL13b-8), A01's five-line source line fails PR-S9's new check, the approved chapters' unnamed "Show the safe areas" switches (AL13b-7), BR-1's crisp-edged lockmark in chapters 16 and 20's scaled plates, the "×" in chapter 20's file names (CD-S11);
- chapter 19 by name: 2.3.1 moved to Met and the opener's counts with it; 1.4.2's words still say no product plays sound, while A38's video has a voice (no autoplay);
- the chart kit's default output folder (`oa-chart.mjs` line 28) names an old scratch path: a one-line change to `$TMPDIR`, in the approved kit;
- PR-M1's remaining part: content files that carry their own words for the carousel and the Substack still.

The creative director scores the board (DR-293's pattern); a progress note and handoff V40 follow Dustin's answers.

### D. Then chat 15
Chapter 24 (the report) and chapter 25 (print and presentation), built from chat 15a's specifications (its closing note, `work/handoffs/phase-4/20261201_Chat-15a-Handoff-For-Chat-15.md`, section 5), their review, the fix pass and Phase 4 board 3. The platform specifications already hold chat 15a's print and slide rows. The bytes are tight there (15a-MS-3): chapter 23 now leaves 115,657 of its allocation unspent.

## 3. Working notes added this chat

- **The right environment, at last again.** Round 2 from the first message; all three keys answered, and the evidence reader rebuilt every figure the two chapters print from live sources.
- **Wait for a running check before writing a shared ledger.** Chat 14's closing check was still running in its own session; this chat merged chat 15a's files at once but held every ledger write until D4-841 was on the branch, so the two sessions never appended to the decision log together. A watch that waits for the remote tip to move past the session's own last push works; reset it after each of your own pushes.
- **Capture from the page of record.** A capture mode of chapters 22 and 23 takes about 2.5 minutes on the full 14.6 MB page, so no review page is needed. The guide's page has no dark theme: Charcoal captures set each plate stage's class to `oa-surface-charcoal` (now in `review_capture.cjs`).
- **Start the fix owners beside the review.** The register's assigned rows went to three owners while six readers worked; each report became an addendum to the fix brief by code and owner, with shared faults fixed once under every code. It saved about an hour with no extra run.
- **Split the engineer when the queue passes about twenty items.** Engineer T took the kit's tools and shared files, landing `oa-app.mjs` and `lib.mjs` in one write at the main session's word, so the final rebuild ran once.
- **A reader can sign off chart words in place of a new data lead run.** The evidence reader, resumed, signed every changed word that states or frames a chart (two batches).
- **Rescore before the second pass** (V34 again): the rescore left three items at 3, each one spacing slip, and the second pass took two small fixes.
- **Times, again.** The main session wrote times by hand in messages for about 45 minutes, up to six minutes ahead of the clock, and once sent a time in the same batch as the clock read that should have set it. Read `date -u` in its own call, then write.
- **Run the four-width check, not only the quick check, after a phone layout changes.** The fix pass's new stacking under 48em drew twelve keyed frames at 262 px at 360 px, under the 270 px their keys were sized for; the quick check (1440 and 390) could not see it, and the four-width check failed on it once (D4-941) before Engineer R sized every key for the 262 px row.
- **A kit check is stricter than a word count.** Three of the editor's words passed its own measures and failed the kit's checks (a headline past its live box, cues over 20 characters a second); run the kit before a word turn ends when it can.
- **`pdf_tags.py` used to rewrite the PDF it read;** it now reports only, and writes with `--write`.
- **Context.** This chat ran 11 agent runs (six readers, four fix owners, a clerk) with about 45 resumed turns, a container restart, and the main session's relays; it hands off before board 2 so the board gets a fresh context.

## 4. Starting prompt for the new chat

```
I'm continuing the Oath & Action Edition 06 brand guide rebuild. All work is on the branch claude/friendly-brahmagupta-tonmfa in the oathaction/Dustin-s-Command-Center repo, in the folder oath-and-action-v6-brand-guide/. Fetch that branch and work from it. Keep committing and pushing to it unless I say otherwise.

Phase 4 is active. Chat 14b reviewed chapters 22 and 23, ran the fix pass and the second pass, and the creative director scores all 14 items at 4 or more. This is chat 14c, as handoff V39 sets it: the chapters page as version 17 with its exports beside it, then Phase 4 board 2.

Before you do anything else, read these in order:
1. oath-and-action-v6-brand-guide/CLAUDE.md (the studio rules), then its start-of-session reading list: the decision log (from "## Gate 3, approved by Dustin" to the end; read the DR rows and the last chat's main-session rows in full and search the rest), the change ledger (to the last C row), the open questions, and the Gate 3 report (work/ledger/20261120_Gate-3-Report.md), sections 9 and 10.
2. oath-and-action-v6-brand-guide/work/handoffs/phase-4/20261202_Next-Session-Handoff_V39.md, then section 3 of V5 to V38's handoffs, the chat 14b review brief (work/handoffs/phase-4/20261201_Chat-14b-Review-Brief.md, the form for this chat's brief), the creative director's rescore (work/handoffs/phase-4/20261202_Chat-14b-CD-Rescore.md), the chapter 22 and 23 specs (work/handoffs/phase-4/20261125_Chapter-22-23-Specs.md), the platform specifications (work/research/*_Platform-Specifications.md), the Phase 4 prompt (brief/phase-prompts/20261020_V6-Phase-4-Applications-And-Reports.md), Master Brief sections 6, 16, 18 and 22, and the deferred fixes register (work/ledger/20261116_Deferred-Fixes-Register.md): the sections for chats 14 and 14b.

This session should run on the "Oath & Action Brand Polish - Round 2" environment (DR-300). Data keys are saved there: the api.data.gov key for api.open.fec.gov and api.congress.gov, and the Census key as CENSUS_API_KEY. Test each with one request before use. Never ask me to paste a key into the chat.

Nonpartisan means one standard of evidence for everyone, with findings reported as the record shows them, even when they fall more on one side (DR-93). Never manufacture balance.

Settled and not to be changed: the Civic Line icons (DR-144) with the redraws and new drawings I approved (DR-156 to DR-182, DR-207 to DR-211, DR-216, DR-217); Reforms R-01 and R-02 like every other reform (DR-223); the atlas visual system (DR-36); the chart system (Explainer on Newsprint with diverging pair B, DR-52 to DR-61); the chapter 14 coverage plan and build order (DR-62, DR-63); the chart rules of DR-64, with DR-255's one exception; chapter 02's writing rules (DR-73 to DR-83); chapters 13, 14 and 15 as approved at Gate 3, and chapters 16, 20 and 21 as approved on board 1 (DR-329), each with only the changes my answers make by name; and every answer I have given from DR-95 on, including DR-225 to DR-364, my Gate 3 decisions and my board 1 answers. Size allocations move as content needs; only the page's 16 MB is fixed (DR-271).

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
- `work/handoffs/phase-4/20261201_Chat-14b-Review-Brief.md`, `20261201_Chat-14b-Fix-Brief.md`; the reports `20261202_Chat-14b-Review-Evidence-Balance.md`, `-Review-Accessibility.md`, `-Review-Words-Readers.md`, `-Review-Craft-Brand.md`, `-Review-Production.md`, `20261202_Chat-14b-CD-Review.md`, `-CD-Scores.json`, `-CD-Rescore.md`, `-CD-Rescore.json`; the owners' notes `20261202_Chat-14b-Editor-Notes.md`, `-Design-Director-Notes.md`, `-Engineer-Notes.md`, `-Engineer-T-Notes.md`, `-Clerk-Notes.md`; the producer's files in `work/handoffs/phase-4/chat-14b-production-test/`; this handoff
- `work/build/app-kit/README.md`; `work/build/scripts/phase-4/review_capture.cjs` and `browsers_gate.sh`
- `work/boards/phase-4/chat-14b/`: `20261202_Guide-Check-Four-Widths-Results.json` and `20261202_Build-Report-Close.json` (the closing check), `20261202_Guide-Check-Four-Widths-Results-Failed.json` and `20261202_Build-Report-Close-Failed.json` (the failed first run)
- From chat 15a's merge: 35 files (C-227)

**Modified**
- `work/build/scripts/phase-4/phase4_ch22_build.py` and `phase4_ch23_build.py`, with chapters 22 and 23's chapter files, manifests and specimens
- The application kit: `renderers/kit-frame.mjs`, `social.mjs`, `social-post.mjs`, `share-image.mjs`, `substack.mjs`, `email.mjs`, `video-frame.mjs`, `document.mjs`; `oa-app.mjs`, `lib.mjs`; `tools/app_plates.py`, `tools/export_checks.py`, `tools/pdf_tags.py`, `check-dimensions.py`; the specs and plates A04 to A43 (approved chapters' plates in write time and input record only); the exports of chapters 22 and 23 and their manifest
- `work/build/scripts/phase-2/guide_check.js` (PR-S2) and `stage_c_ch19_build.py` with chapter 19's map, opener, chapter file and manifest
- `work/research/20261121_Platform-Specifications.json` and `.md`
- `work/ledger/20261020_Decision-Log.md`, `20261020_Change-Ledger.md`, `20261116_Deferred-Fixes-Register.md`
- Outside the repository: the work tracker's rows `c13b` and `c13c`

All commits are on `claude/friendly-brahmagupta-tonmfa`, pushed. `source/` and `deliverables/` are unchanged.
