# Chat 14b brief: the review of chapters 22 and 23

Written December 1, 2026 by the main session. Phase 4 is active (Gate 3, G3-01 to G3-09). Handoff V38 sets this chat (DR-349), and Dustin approved its plan on December 1 ("As recommended"): the review of chapters 22 and 23 with the six readings and a simulated reader panel, one fix pass, DR-191's short second pass and the creative director's scores, the quick check and the four-width guide check, then Phase 4 board 2. Every path is relative to the project folder `oath-and-action-v6-brand-guide/`. The studio's calls continue after chat 14's last D4 row; write yours as `- D4-xxx | decision | reason` and the clerk numbers them.

The six readings run as five readers and the creative director, six agents:

| Reader | Role file to read first | Report in `work/handoffs/phase-4/` | Codes |
|---|---|---|---|
| Evidence and balance (statistics, then nonpartisanship) | `.claude/agents/oa-research-lead.md` for source standards, `oa-dataviz-systems-lead.md` for chart rules | `20261202_Chat-14b-Review-Evidence-Balance.md` | ST, NB |
| Accessibility | `oa-ux-accessibility-lead.md` | `20261202_Chat-14b-Review-Accessibility.md` | AX |
| Words and readers (civic education, the drift read for words, the simulated reader panel) | `oa-editor.md` | `20261202_Chat-14b-Review-Words-Readers.md` | CE, DF, RP |
| Craft at twice size and brand (with the drift read for marks) | `oa-design-director.md` as a critic who has not seen this work, with `oa-creative-director.md`'s brand knowledge | `20261202_Chat-14b-Review-Craft-Brand.md` | CR, BR |
| Production (the engineer as reviewer, then a simulated producer) | `oa-engineer.md` | `20261202_Chat-14b-Review-Production.md`, files in `work/handoffs/phase-4/chat-14b-production-test/` | PR |
| Creative director: the scores | `oa-creative-director.md` | `20261202_Chat-14b-CD-Review.md` and `20261202_Chat-14b-CD-Scores.json` | item codes in section 5 |

## 1. What you review

| Work | Where | Built by |
|---|---|---|
| Chapter 22, Newsletter and email: 11 rules in three groups (the publication on Substack, 22.1 to 22.3; a post, 22.4 to 22.7; the working email, 22.8 to 22.11), an opener, a cover plate and the files extra, 25 specimens | `work/build/guide/chapters/22-newsletter-and-email.json`, specimens `s-22-*`, `manifest-newsletter.json`, generator `work/build/scripts/phase-4/phase4_ch22_build.py` | Chat 13b's design director, editor and Engineer S (C-205 to C-211), chat 14's fixes (C-216, C-217) |
| Chapter 23, Social and video: 24 rules in eight groups (what the platforms share, 23.1 to 23.3; X, 23.4 and 23.5; Threads, 23.6; Instagram, 23.7 to 23.10; the video frames, 23.11 to 23.14 with the captions extra; YouTube, 23.15 to 23.17; TikTok, 23.18 to 23.20; LinkedIn, 23.21 to 23.24), an opener and the files extra, 51 specimens | `23-social-and-video.json`, `s-23-*`, `manifest-social.json`, `phase4_ch23_build.py` | Chat 13b (X, Threads, Instagram; C-211), chat 14 (YouTube, TikTok, LinkedIn, the video frames; C-219 to C-221) |
| The specifications | `work/handoffs/phase-4/20261125_Chapter-22-23-Specs.md` (DD-1 to DD-3, DD-4a to DD-4f) | The design directors of chats 13b and 14 |
| The application kit and its exports, A22 to A43 | `work/build/app-kit/` (`oa-app.mjs`, `renderers/kit-frame.mjs`, `substack.mjs`, `email.mjs`, `social.mjs`, `video-frame.mjs`, `document.mjs`, `tools/pdf_tags.py`, `tools/export_checks.py`, `check-dimensions.py`, `specs/a22` to `a43`, `plates/`), `work/build/exports/phase-4/` (191 files with `20261121_Phase-4-Exports-Manifest.json`) | Engineers S, Q and V |
| The guide check as chat 14 narrowed it (DQ-1 to DQ-6, 26 new plants) | `work/build/scripts/phase-2/guide_check.js` | Engineer Q (C-216) |
| Platform facts the chapters print | `work/research/20261121_Platform-Specifications.md` and `.json` (the status column says measured, stated or our estimate) | The research leads of chats 13b and 14 (C-208, C-218) |

The owners' notes: `work/handoffs/phase-4/20261125_Chat-13b-*-Notes.md`, `20261128_Chat-13b-Board-Builder-Notes.md`, `20261129_Chat-13b-Clerk-Notes.md` and `20261201_Chat-14-*-Notes.md`. Read the accessibility lead's "Rulings" (AL-1 to AL-74 across the two chats), the data lead's rulings and sign-offs (DL13b, DL14-1 to DL14-12, SO-1 to SO-12) and the design director's rulings DQ-1 to DQ-6 before you judge a plate.

## 2. Read first, every reader

1. `CLAUDE.md`; your role file; chapter 02's writing rules, `work/handoffs/phase-2/20261106_Voice-Writing-Rules.md`.
2. The decision log from "## Chat 13b, November 25 to 29, 2026 (Phase 4)" to the end of `work/ledger/20261020_Decision-Log.md` (line 8098 on). Never read the whole log; search it for older numbers. Dustin's Phase 4 answers are DR-300 to DR-352 (search `^| DR-3`).
3. The Gate 3 report's section 9, `work/ledger/20261120_Gate-3-Report.md` (lines 204 to 303): its check table is what Phase 4 promised.
4. Master Brief sections 6, 16, 18 and 22, `brief/20261021_Oath-And-Action-V6-Master-Brief_V2.md`.
5. The deferred fixes register's sections for chats 13b and 14, `work/ledger/20261116_Deferred-Fixes-Register.md` (line 946 on), so you do not report a known row as new; say where you confirm, sharpen or close one. Rows marked "For chat 14b's fix pass" are already assigned; read them, and report only what you add.
6. Your section below and section 6.

## 3. Settled and not to be changed

The Civic Line icons (DR-144) with the approved redraws; Reforms R-01 and R-02 like every other reform (DR-223); the atlas visual system (DR-36); the chart system (DR-52 to DR-61) and the chart kit (G3-02); the chart rules of DR-64 with DR-255's one exception; chapter 02's writing rules (DR-73 to DR-83); chapters 13, 14 and 15 as approved at Gate 3, and chapters 16, 20 and 21 as approved on board 1 (DR-329); every answer from DR-95 on, DR-300 to DR-352 included. Nonpartisan means one standard of evidence for everyone, findings as the record shows them, even when they fall more on one side (DR-93); never manufacture balance. Locked identity (Master Brief section 3) does not change. Handles stay labeled Illustrative (DR-302) and the web address carries its label (DR-308). DR-350 (S04 on a phone, versions A and B) and DR-351 (S95's story crop) are Dustin's choices on board 2: comment on what the board must show, and leave both as drawn. A finding that would change an approved chapter or the chart kit is reported with its fix and marked "for Dustin"; the fix pass does not make it.

## 4. The named places

Each reader checks the places in its lens and says in one line what it found, even when it found nothing.

1. **The register's rows for this fix pass.** AL13b-2 (X's four squares carry no words of their own), AL13b-4 (chapter 22's wide frames on a phone, DR-332), AL13b-5 (the dark treatment's Newsprint gutters), AL13b-6 (A30's footprint label, to confirm closed by DQ-4), AL13b-7 (repeated "Show the safe areas" switches), AL13b-8 ("the lockmark" in alts), AL13b-9 (S95's square alt pair), AL13b-10 (chapter 22's WCAG rows), BB13b-1 to BB13b-4, AL14-2 to AL14-9, BB14-1 and BB14-2. Confirm each still stands, sharpen its fix, or close it. (AX for the AL rows; CR for the BB rows; CE for AL13b-8.)
2. **The new hinge headlines' widths.** A33's `linkedin` card ("House campaigns & their money.") and A43's page 1 ("The top fifth & the bottom fifth."): measure each line against its box at its export size, and the ampersand's keyline (DR-330). (CR.)
3. **Every figure the two chapters print, checked with the keys.** This is the first chat on the keyed environment since chapters 22 and 23 were written. Rebuild by your own script each figure on a plate, export, card, frame, caption or transcript: S04 (the Current Population Survey's voting supplement), S76 (FEC, House and Senate campaigns), S24, S95, S20, S18 and any other chart an application carries, against its spec in `work/build/chart-kit/specs/` and its source; FU1's step (FR Doc. 2026-22322, comments by January 4, 2027); the AmeriCorps comment request (RL13b2-3); "Public Law 119-12"; every date "Checked …" or "as of …". (ST.)
4. **Balance by the record.** Read every example, card, post, frame and selection rule in both chapters from the left and from the right (DR-93, DR-124), and Rule 01.9's spread across issues, states and sides over both chapters together. (ST, NB; RP's left and right readers.)
5. **The Illustrative label** beside every invented person, quote, place, handle (DR-302), web address (DR-308) and the email's slots (DR-343); Dustin named as host (DR-301) is real and takes none. (ST, CE.)
6. **Platform facts.** Every size, zone, limit and crop the chapters print against the specifications JSON and its status column; "our estimate" printed wherever the row is an estimate; nothing printed as measured that was not. (ST; PR reads the JSON against `check-dimensions.py`.)
7. **The video frames (A38) and their files.** Captions in WebVTT and SubRip from one cue list, the transcript (AL14-2), the title frame's held question (ED14-1), the end frame's step, contrast on every frame, the caption band, the safe areas. (AX, CE, CR.)
8. **LinkedIn's document post (A43).** The tagged PDF: its structure tree, reading order, title, alts, the source line (AL14-4) and the doubled value labels (AL14-5). (AX; PR runs `tools/pdf_tags.py`.)
9. **The phone.** Every chapter 22 and 23 plate at 390 and 360 px: words a reader can read, DR-332's lines to the exports where a wide frame shrinks, no sideways scroll. (AX, CR.)
10. **The guide check's narrowed tests (DQ-1 to DQ-6).** Confirm each exemption reaches only what it names (a platform's own type, our card at its feed width, our export inside a platform's page, numeral keys with a legend, the stage test's frame), with its plants, and that our own words off the scale or under the floor still fail. (PR.)
11. **Locked identity and the brand's marks.** The avatar (ampersand B alone on the Charcoal tile, DR-116), the 96 px sign-off on social cards (DR-211), DR-330's keyline on B in a hinge headline on Newsprint, the wordmark files (Rule 03.4; A23 at 3,180 by 288 px), the tagline quoted exactly. (CR, BR.)
12. **Rule 05.1's shares.** Newsprint between 60 and 85 percent on the cards, banners, frames and email's first screen, by pixels from the exports. (CR.)
13. **Chapter 19's map.** The rows chats 13b and 14 added for chapters 22 and 23 (C-212, C-223), and 2.3.1's "part" (AL14-3). (AX.)
14. **Weight.** The page is 14,666,602 bytes; chapter 22 354,442 of 386,000; chapter 23 765,805 of 875,000; the projection 15.76 MB. Nothing is cut to meet a figure (DR-271). Say whether any plate carries bytes a reader never meets. (All; PR measures.)
15. **What board 2 must show** (V38 section 2C): DR-350's pair, DR-351's proposal, ED14-1, chapter 16's items by name, the Substack questions (RL13b2-4, ED2-NF4, DD2-NF1, DD2-NF4) and the screenshots only Dustin's accounts can take. (CD; CR comments.)

## 5. What each reader does

### Evidence and balance (ST, NB)
- Named places 3 to 6 first. Read the words and values from the generators' outputs, the chapter JSONs, the specimens and the kit's exports, never from the specs' drafts.
- The keys: this session runs on "Oath & Action Brand Polish - Round 2". api.open.fec.gov and api.congress.gov take the api.data.gov key from the proxy (a script that needs a key variable sets it to `proxy-injected`; send it as `api_key=proxy-injected` or the `X-Api-Key` header). The Census key is `CENSUS_API_KEY` in the environment; never print it, log it or save it in a URL you write down. The FEC API refuses after a burst: save each download in your scratch and reuse it. federalregister.gov, govinfo.gov and census.gov answer from here.
- Each source line in H04's order (source, title, period, retrieved or checked date, qualification); every public policy statistic with its source, period and qualification (CLAUDE.md).
- Nonpartisanship: party marks neutral (DR-48, DR-58); one standard; a selection rule read from both sides (V23's note). Never manufacture balance.

### Accessibility (AX)
- Named places 1 (the AL rows), 7, 8, 9 and 13 first.
- The exports: contrast by the WCAG formula on the pixels of every new export's words and marks (at least forty pairs, Charcoal bands, overlays on, the safe-area twins of A22, A23, A25 and A29 that chat 14 did not measure); each alt pair against what its picture shows; each caption file's timing and lines; the transcript; the PDF's tags (`python3 -I work/build/app-kit/tools/pdf_tags.py <pdf>` reports its structure; `pdftotext` and `pdfinfo` are installed).
- In the guide (the page of record below): chapters 22 and 23's plates at 1440 and 390 px, each picture frame's alt complete (every word it shows), no landmark inside a plate, every live switch named and reached by keyboard, the theme switch, forced colors and 200 percent text on a sample.
- The working email (`work/build/exports/phase-4/20261128_Email-Working-Issue.html`, with its `.txt` part) at 600 and 375 px with images off, in a light and a dark color scheme.
- Screen readers, Safari, Firefox and email clients stay Not tested (DR-279); say what the accessibility tree shows in their place.

### Words and readers (CE, DF, RP)
- Read chapters 22 and 23 whole as a civic educator who teaches adults: could a newcomer say from the first screen what each chapter is for, how to read it and where to use it? Terms explained at first use (Substack's Classic theme, a safe zone, a crop, alt text, a carousel, a caption file, WebVTT, SubRip, a transcript, a tagged PDF, a plain-text part, a merge field, an Open Graph card, a Short, a thumbnail).
- Chapter 02's rules on every word a reader sees, plates, legends, alts, captions, the transcript, the PDF's words and the email included: a script sweep (em and en dashes, filler words, corporate verbs, straight quotes, "the studio") and a read for antithesis, corrective negation, contrasting pairs, triplets, parallel runs, setup and payoff, slogan endings, throat-clearing, hedges and nominalizations. Quote each fault with its fix.
- Drift, words: one word for one thing across chapters 01, 02, 11, 13, 16, 20, 22 and 23 ("Illustrative", "our estimate", "checked" and "as of", step and stage, "the lockmark" (AL13b-8), "safe area" and "safe zone", "the caption zone", the platforms' names). Quote both places, say which governs and who fixes the other.
- The simulated reader panel (DR-202), reported as simulated and untested with real people: a newcomer to civics who follows us on Instagram and TikTok on a phone; a high school civics teacher who would share a video in class; a local reporter who would repost a card on X or LinkedIn; a staffer at a partner organization who runs its Substack and its social accounts; a reader who leans left and one who leans right, each reading for fairness; a deaf reader who reads only captions and the transcript; a screen reader user simulated from the accessibility tree's text and the PDF's tags. Each reads the welcome emails, a post, the working email, the X and Instagram profiles, the six slides, the video frames with their captions and transcript, the YouTube channel, TikTok's photos and the LinkedIn document, from the captures, exports and text, and says what each taught, what confused them and the word that stopped them. Keep what a reader said apart from what you conclude.

### Craft and brand (CR, BR)
- From the capture set at 1x and 2x, Newsprint and Charcoal, and the kit's export PNGs at true size: each plate's hierarchy, type, alignment, spacing, line weights, pixel landing and crop; each application against the best social and newsletter work you know (describe it, do not fetch it). Compare with chapters 12, 14, 16 and 20's finest plates: one family on the page?
- Named places 1 (the BB rows), 2, 9, 11, 12 and 15, with a recommendation each.
- Brand: locked elements exact; one working red a view by job (Rule 05.3); the locked lines quoted exactly; the Civic Line icons from the sprite; no platform mark drawn (D4-21).
- Drift, marks: one mark for one meaning across chapters 05, 12, 13, 16, 20, 22 and 23 (the safe-area hatch and dashed box, numeral keys, the Charcoal caption band, the sign-off, chips, the take-part mark).

### Production (PR)
- As the engineer reviewing: named place 10 in full; the kit's run orders for chapters 22 and 23 (from the owners' notes) rerun in a scratch copy of the project folder (`cp -r` of the project folder into your scratch; never in the repository) with an empty `git diff` on the copy's own git status; `python3 -I work/build/app-kit/check-dimensions.py` and `tools/export_checks.py` from a scratch kit build; `pdf_tags.py` on A43; a scan of every chapter 22 and 23 plate's style and script for selectors that reach outside their plate; the stale-plate warning's reach; the specifications JSON's rows against what `check-dimensions.py` reads (R-V3, `linkedin.video`'s two shapes).
- Then a simulated producer at a partner organization, working only from chapters 22 and 23, chapter 18 and the kit's README and file headers: (1) from chapter 23 alone, write the content files for a new LinkedIn single-image post and a TikTok photo carousel on another approved chart, chosen by a rule you state before you look (DR-55, DR-93), and draw them with the kit into your scratch with both checks; (2) from chapter 22 alone, write a new Substack post's opener, section head and chart block for another approved chart, and draw it; (3) from chapter 23's video rules alone, write the title frame, end frame, caption cues and transcript outline for a 45-second video on a third approved chart, and draw the frames. Log each step, each place you looked and each guess, and say what the chapters did not tell you.

### Creative director (CD)
- Score these items on the six criteria (Craft, Clarity, Brand fidelity, Usefulness, Evidence honesty, Accessibility), one sentence of reason a score: C22-S (Rules 22.1 to 22.3), C22-P (22.4 to 22.7), C22-E (22.8 to 22.11), C22 (the chapter whole, with its opener, cover and files extra); C23-A (23.1 to 23.3), C23-X (23.4 and 23.5), C23-T (23.6), C23-I (23.7 to 23.10), C23-V (23.11 to 23.14 and the captions extra), C23-Y (23.15 to 23.17), C23-K (23.18 to 23.20), C23-L (23.21 to 23.24), C23 (the chapter whole, with its opener and files extra); AK2 (the application kit's exports A22 to A43). 4 on every criterion ships; for anything under 4, write the instruction that would lift it and its owner.
- Say what board 2 must show Dustin (named place 15), and whether chapters 22 and 23 read as finished chapters a design firm would sign.
- The scores JSON follows `work/handoffs/phase-4/20261123_Chat-12-CD-Scores.json`'s form, with `"first_pass_of_review": "chat 14b"`.

## 6. How to look

- **The page of record.** The strict build of commit 195d7506's tree (the merge of chat 15a's files changed no guide input): `/tmp/claude-0/-home-user-Dustin-s-Command-Center/720e708c-26eb-5d5b-9f1c-9889b1d2f4f0/scratchpad/c14b/main/guide.html` (14,666,602 bytes, 0 warnings, 444 rules, 842 specimens), its build report beside it. Read it; never write into that folder. Chapter anchors `#newsletter-and-email` and `#social-and-video`; a rule's `#rule-23-11`; a plate's `#fig-s-23-11-correct`.
- **The shared capture set.** `.../scratchpad/c14b/captures/`, made from the page of record by `../cap.cjs` with the shell's sticky parts set in the flow: every chapter 22 and 23 plate as a PNG named by its specimen in `newsprint-1x/<width>/` (1440, 1024, 390, 360), `newsprint-2x/<width>/` (1440, 390) and `charcoal-1x/<width>/` (1440, 390; every plate stage set from Newsprint to Charcoal, `oa-surface-charcoal`, as chat 12 did; the guide's page around the plates stays Newsprint), and every whole rule in `newsprint-1x/rules-1440/`, `rules-390/` and the same under `charcoal-1x/`. `index.json` lists every file with its size and any capture that failed. The safe-area switches are as the page loads them (on).
- **The kit's exports** at true size: `work/build/exports/phase-4/`, with the manifest's alts and `carried_by` rows.
- **Load.** 4 cores, 15 GB. At most two browsers at once across all readers and the main session. Before you open one, run `bash /tmp/claude-0/-home-user-Dustin-s-Command-Center/720e708c-26eb-5d5b-9f1c-9889b1d2f4f0/scratchpad/c14b/browsers.sh` on its own call, never chained into another command, and open yours only on its words "OK to open one" (it always exits 0; read the words; it says WAIT at two browsers, under 4 GB free or at load 4). One tab at a time; close the browser when a batch is done. A kit build without `--no-png` opens a browser. The accessibility and production readers drive live browsers; the others read pictures, exports and words and open a browser only for a short check a picture cannot answer. Never run the guide check.
- Playwright is preinstalled: `require('playwright')`, `chromium.launch()` with no options, no install. Run node from `work/build` so `axe-core` resolves. Device scale factor 1 for pictures you read yourself, 2 where pixel detail matters.
- **Scratch:** `/tmp/claude-0/-home-user-Dustin-s-Command-Center/720e708c-26eb-5d5b-9f1c-9889b1d2f4f0/scratchpad/c14b/review/<your-lens>/` by absolute path; set `TMPDIR` there for tools that write temporary files. Check `git status` for stray files you made.
- **Lock.** Any kit build or generator run, even in a scratch copy, runs under `flock /tmp/claude-0/-home-user-Dustin-s-Command-Center/720e708c-26eb-5d5b-9f1c-9889b1d2f4f0/scratchpad/c14b/build.lock <command>`.
- Python that reads supplied or downloaded files runs with `-I`. Read the clock with `date -u` in the same command before you write any time, in a message too.

## 7. Report format

1. A score of 1 to 5 for your lens, with one sentence on why (the creative director gives its table instead).
2. **Must fix**: faults a reader or builder would meet that break a rule, mislead or block a task. For each: a code (your prefix and a number), where (specimen, rule, export, and the generator, renderer or data file a fix goes into), what is wrong, quoted, the fix and its owner (section 8).
3. **Should fix**: the same form, for faults that weaken the work.
4. **The named places**: one line each for those in your lens.
5. **For Dustin**: findings that would change approved work or that only he can answer, each with a recommendation.
6. **Tested** and **Not tested**, kept apart: only checks you ran.

Keep Must fix to what blocks shipping. Plain sentences, no em dashes. Write your report early and add to it as you go; the container can restart, and the report is what survives. Edit no file except your own report (and the production test's folder, for the production reader). Never touch `source/`, `work/ledger/`, `deliverables/`, any generator, chapter file, specimen, asset, export, board or another owner's file. Do not commit, push, stash or run `git checkout --`. Reply to the main session in 150 words or fewer: your score, the counts of Must fix and Should fix, and the three most serious faults.

## 8. Who fixes what (for your Owner field)

| Owner | Owns |
|---|---|
| Design director | `phase4_ch22_build.py` and `phase4_ch23_build.py` outside their word fields, with their outputs; the specs file |
| Editor | Every word a reader sees, through the generators' word fields, the kit's content and word keys, and the caption cues |
| Engineer | `work/build/app-kit/` (renderers, specs, tools, plates) and the exports; `guide_build.py`, `guide_check.js`, `app_plates.py`, `check-dimensions.py`; the one write of the specifications JSON this chat makes |
| Data visualization lead | The sign-off of every chart a fix touches |
| Accessibility lead | Chapter 19's map (`stage_c_ch19_build.py`) and rulings on WCAG |
| Dustin | Anything in an approved chapter (01 to 21 and 26) or the chart kit, and DR-350 and DR-351's choices |
