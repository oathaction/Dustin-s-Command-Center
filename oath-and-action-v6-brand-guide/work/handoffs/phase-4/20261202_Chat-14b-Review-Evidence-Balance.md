# Chat 14b review: evidence and balance (ST, NB)

Started December 1, 2026, 23:56 UTC, by the evidence and balance reader (statistics, then nonpartisanship); this version written December 2, 2026, 00:13 UTC. I read the words and values from the generators' outputs (the chapter JSONs `work/build/guide/chapters/22-newsletter-and-email.json` and `23-social-and-video.json`), the specimens `s-22-*` and `s-23-*`, the kit's plates `work/build/app-kit/plates/a22.json` to `a43.json`, the exports in `work/build/exports/phase-4/` and the generators `phase4_ch22_build.py` and `phase4_ch23_build.py`, never from the specs' drafts. I read those files between 23:57 and 00:12 UTC; at 00:13 another owner's run changed both generators and ten specimens in the tree, so line numbers below may move. At 00:15 the ST-1 words still stood at lines 365, 574 and 576. My downloads and scripts sit in `/tmp/claude-0/-home-user-Dustin-s-Command-Center/720e708c-26eb-5d5b-9f1c-9889b1d2f4f0/scratchpad/c14b/review/evidence/` (`dl/` for every file a source served, `scripts/` for the rebuilds).

## 1. Score

**4 of 5.** Every figure the two chapters print rebuilds from today's live source to the digit, and no example carries a party, a red and blue pair or a counterweight; one printed period is wrong (ST-1), four platform facts carry our numbers under a platform's name, and the invented video script and chapter 22's rotation count need fixing.

## 2. Must fix

**ST-1. The 118th Congress did not enact all 274 of its laws "in 2023 and 2024".**
- Where: chapter 23's laws card for X (A33 `x`), the same card in Instagram's grid (A32) and the chapter's opener grid, its alt, short alt and post words. Generator `phase4_ch23_build.py`: `_X_COUNTS` (line 365), `PAGES['A33']['x']['alt_short']` (line 574) and `['post']` (line 576); then the kit's rebuild of A32 and A33.
- What is wrong: the card prints "274: public laws the 118th Congress enacted in 2023 and 2024", and the post says "The 118th Congress enacted 274 public laws in 2023 and 2024". Congress.gov's law endpoint, read today, lists the 274 by the date each became law: 34 in 2023, 175 in 2024 and 65 in January 2025 (Public Laws 118-210 to 118-274, signed January 2 to 6, 2025, among them the Social Security Fairness Act and the Thomas R. Carper Water Resources Development Act). The count and the ranking hold, since every Congress in the chart ends the same way; the period printed beside the count does not.
- Fix: name the Congress and its years without tying the laws to the calendar, for example "274: public laws from the 118th Congress, 2023 to 2024" on the card, and "The 118th Congress, which sat in 2023 and 2024, produced 274 public laws, the fewest of the ten Congresses from 2005 to 2024." in the post and alts. Chart S17's own title carries the same words in the approved chart kit; that part is under For Dustin.
- Owner: the editor (words), the data lead (sign-off), the engineer (A32 and A33 rebuilt).

## 3. Should fix

**ST-2. Four platform facts print our numbers under a platform's name.**
- Where and what:
  - A39's banner legend: "YouTube’s safe area, 1,544 by 423 px at the file’s center, from YouTube’s help page." Rule 23.15 says "inside YouTube’s own safe area of 1,544 by 423 px". YouTube's page states 1,235 by 338 px at its 2,048 by 1,152 minimum; the specifications row `youtube.banner` says "Safe box scaled by the studio to 2560".
  - A38's wide end frame (`1920-end`, legend 5) and Rule 23.12's specification row: "YouTube’s end screen, x 1,152 to 1,824, y 54 to 824". The row `youtube.end_screen` says "Element positions are set in YouTube Studio; no zone is stated".
  - Rule 23.5's specification row "Link card: The page’s 1,200 by 630 px share image, cut to 1,200 by 600" carries no label, while A37's own plate labels the same cut "our estimate, not measured", and the row `x.link_card` states no ratio.
  - A38's vertical legend and Rule 23.11 call the vertical margins "the largest margin YouTube, TikTok or Instagram publishes for each side of a vertical video". Each comes from an ad guide or ad template; Rule 23.11's basis line and A40's legend say so ("which we use for organic posts"), and A38's legend does not.
- Fix: "YouTube’s safe area, 1,235 by 338 px on its 2,048 px minimum, scaled by us to 1,544 by 423"; "The part we keep for YouTube’s end screen, x 1,152 to 1,824: our choice, since YouTube lets a creator place its elements anywhere"; "cut to 2:1, our estimate" in Rule 23.5's row; "publishes for ads, which we use for organic posts" in A38's vertical legend and Rule 23.11's first sentence.
- Owner: the editor (words in `PAGES['A38']`, `PAGES['A39']` and the rules' word fields), the engineer (A38 and A39 rebuilt).

**ST-3. The video's invented script leaves the guide without its label.**
- Where: `20261201_Video-S04-Captions-Landscape.vtt` and `-Vertical.vtt`, their SubRip pairs, `20261201_Video-S04-Transcript.html` (writer in `renderers/video-frame.mjs`), and the exports manifest's rows for those five files.
- What is wrong: the guide's captions say "The video is not yet made, so its script is Illustrative", but the files carry 34 cues spoken as "Dustin Cathcart", a real person, with no label. The transcript's one label sits on the date ("published December 2026 (Illustrative)"), so it reads as a label on the date only. Once these files leave the guide in Phase 5's package, they read as a real transcript (H03, DR-97: one label at the head of a piece that is wholly invented).
- Fix: the transcript opens "Illustrative: the video is not yet made, and this script is a sample; every figure in it is real."; each WebVTT file carries a `NOTE` block with the same words after its header; the manifest's `note` on all five files says the same. SubRip takes no comment, so its manifest note carries it.
- Owner: the editor (words), the engineer (`video-frame.mjs`, manifest).

**ST-4. The business applications post names no release, and the Bureau has since revised the figure.**
- Where: A37's post words on X and Threads ("Source: U.S. Census Bureau, Business Formation Statistics.") and on LinkedIn ("…, 2019 and 2025."), `_A37_POST` in `phase4_ch23_build.py`.
- What is wrong: the 62 percent and Wyoming's quadrupling are exact for the release chapter 23's source list names (September 2026 monthly release, October 14, 2026). Today's `bfs_monthly.csv`, after the Bureau's annual revision, sums to 5,696,742 applications in 2025, up 62.8 percent from 2019, which prints as 63; Wyoming rose 315 percent; Delaware (138.4) now passes New Mexico (138.1) for second; every state still rose and DC still rose least (22 percent). D3-476 keeps the frozen vintage until Phase 5's refresh, which I confirm. A post copied from A37 today would carry a superseded figure with no release named in its own words.
- Fix: the post words name the release ("Business Formation Statistics, September 2026 release"), and Rule 23.3's builders line adds "Check that the release the source line names is still the latest before you post." Phase 5's refresh then moves S24 and A37 together.
- Owner: the editor; the data lead signs the refresh in Phase 5.

**ST-5. Chapter 22's source for the FDA rule leaves out its title and agency.**
- Where: chapter 22's `sources[8]` (`phase4_ch22_build.py`).
- What is wrong: "Source: Federal Register, document 2026-23351, docket FDA-2025-N-2699, November 17, 2026, retrieved November 21, 2026." gives neither the Food and Drug Administration nor the rule's title, which H04 puts second; the AmeriCorps line beside it gives both and its citation.
- Fix: "Source: Federal Register, document 2026-23351, Food and Drug Administration, “Rulemaking To Provide That N-acetyl-L-cysteine Is Not Excluded From the Dietary Supplement Definition”, proposed rule, 91 FR 73717, November 17, 2026, docket FDA-2025-N-2699. Retrieved November 21, 2026. The email’s last story; comments close January 19, 2027." Every part of it is checked against the Federal Register's record today.
- Owner: the editor.

**ST-6. Rule 22.10 quotes the federal rule's definition cut short with no mark.**
- Where: Rule 22.10's specification row "Postal address" (`phase4_ch22_build.py`).
- What is wrong: the quotation closes after "a commercial mail receiving agency”, and 16 CFR 316.2(p), read today in the Government Publishing Office's CFR, goes on "that is established pursuant to United States Postal Service regulations." A quotation of a legal definition that drops a condition reads as the whole definition.
- Fix: quote it whole, or end the quotation where it ends today and add "… (the definition continues)". The statute's words in the why line, "a valid physical postal address of the sender", match 15 U.S.C. 7704(a)(5)(A)(iii) exactly.
- Owner: the editor.

**ST-7. TikTok's carousel drops the context its own chart gives for the 2015 start (statistics, read from both sides).**
- Where: A40's photos 3 and 4 and the description (`PAGES['A40']`).
- What is wrong: the carousel says the rate for householders under 35 is "up 2.0 points from 2015". Chart S20's second note, which the carousel leaves out, says "The rate for householders under 35 was highest in 2004, at 43.1 percent, and lowest in 2016, at 34.5 percent, so 2015 sits near its low." I confirmed both figures in Table 17 today. A reader who meets only the carousel takes the rise as a recovery; a reader of the chart learns the rate is still six points under 2004. Photo 4, "what it leaves out", holds only the October gap.
- Fix: photo 4 and the description carry S20's note word for word beside the October sentence; the design director checks that the photo still holds its words at the 36 px floor (I did not measure the fit).
- Owner: the editor, the data lead (sign-off), the engineer (A40 rebuilt).

**ST-8. Chapter 23's opening says "Every figure in this chapter is real".**
- Where: chapter 23's `intro[1]` (`phase4_ch23_build.py`).
- What is wrong: the chapter prints dozens of sizes labeled "our estimate, not measured" (X's and Instagram's avatars, the feed widths, the thumbnail in YouTube's grid) and a video script labeled Illustrative. The labels are right; the sentence overclaims.
- Fix: "Every statistic in our posts and frames is real and carries its source; a size we could not measure is labeled our estimate."
- Owner: the editor.

**NB-1. Chapter 22, counted alone, breaks Rule 01.9's one-in-four limit, and the record says it does not.**
- Where: chapter 22 as a unit (Rule 01.9: "Count them within one unit: a chapter of this guide"); the calls D4-589, D4-623 and D4-653.
- What is wrong: D4-589 counted chapter 22 as "S28 (D10), S29 (D01), the FDA comment step (D04), S20 if used (D09)", and D4-623 and D4-653 repeat "four examples in four domains". S20 is not used anywhere in chapter 22. Counting steps as examples, as chat 13b did, chapter 22 holds four, two of them in D10 Taking part (S28 and AmeriCorps' step): two in four. Counting charts only, as chat 14's research lead does ("a step is not a chart example"), it holds two: one in two each. Either way the limit is passed, and the two chats count steps two ways. Chapter 23 passes (nine examples in nine domains; Mississippi, Massachusetts and Wyoming once each), and the two chapters together pass (three D10 examples in thirteen, under one in four).
- Fix: either S20's finding joins a welcome email as D4-573 first planned (its slot: "a figure in the welcome page's or welcome email's words"), which brings chapter 22 to D10, D01, D04 and D09 counted with steps; or the main session records the count's method once for both chapters and asks Dustin how a chapter with fewer than four examples is read (For Dustin, item 3). No example is added or swapped to even a side.
- Owner: the research lead and the editor (the welcome email's words); the main session (the record).

## 4. The named places

- **Place 3, every figure checked with the keys:** every figure rebuilds from today's live source by my own scripts (table below); one printed period is wrong (ST-1) and one figure belongs to a superseded release (ST-4).
- **Place 4, balance by the record:** no example in either chapter names a party, uses a party color or adds a counterweight; read from the left and the right, each title says what its record holds, and S18's pretax and noncash qualification travels with every figure in A43's pages and post; the one fault is a dropped context note on TikTok (ST-7). Rule 01.9: chapter 23 passes, chapter 22 does not as its own unit (NB-1).
- **Place 5, the Illustrative label:** every handle (A30 to A34, A37, A39, A40), every oathandaction.org address and the email's visible slots (`signup_place`, `postal_address`, "100 Example Street, Alder County, ST 00000") carry the label, in the plates, the email's HTML and its plain-text part; Dustin as host carries none, rightly; the video's script loses its label once it leaves the guide (ST-3).
- **Place 6, platform facts:** every size, zone, limit and crop I traced matches the specifications JSON and its status column, every measured place says "measured" with its date, and every estimate the plates draw says "our estimate"; four places print our figure under a platform's name (ST-2). The four limits read in chat 14 (LinkedIn post 3,000, company tagline 120, YouTube channel description 1,000, TikTok bio 80) are still in neither the JSON nor the generator's `LIMITS`, so the register row "FU2's four limits in the specifications file" stands.
- **Place 14, weight:** not measured in my lens; in the words and values I read, no plate carries a figure or line a reader never meets (A26's source line prints twice by Rule 22.6's design, once in the still and once in the caption).

### Place 3 in full: the figures and where they came from today

| Figure | Where it prints | Live source read today | Result |
|---|---|---|---|
| S04: reported voting by age, 2020 and 2024 (51.4, 62.6, 71.0, 74.5; 47.7, 60.2, 70.0, 74.7), the gap 23.1 to 27.0, every change and margin (1.7, 1.0, 0.96, 1.1; gap 1.4 and 1.5, its change 2.0) | A38's frames, both caption files in WebVTT and SubRip, the transcript, the description; Rules 23.11 to 23.14 | The published Table A-1 (`hst_vote01.xlsx`); the Census API's `cps/voting/nov` microdata for 2020 and 2024 with the supplement weight, citizens 18 and over; the Source and Accuracy statements `cpsnov20.pdf` (Table 8, b 5,411) and `cpsnov24.pdf` (Table 7, b 6,643) | Table A-1 matches every rate; the microdata gives 51.43, 62.57, 70.97, 74.48 and 47.73, 60.22, 69.96, 74.69, and every citizen base to the thousand; every margin reproduces from the published b parameters |
| S76: $1,384.1 million from individuals, 61 percent of all 2024 House campaigns took in, 1,926 candidates | A33's `linkedin` card, its alts and post words; Rule 23.22 | The FEC's `webl24.zip`, the file as posted December 1, 2026; the keyed API's `/v1/candidates/totals/` for a spot check | All 16 lines exact to the cent; 1,926 House candidates; 60.94 percent on the chart's net-transfer basis and 60.83 on gross receipts, 61 either way; the API's receipts for the largest House campaign equal the file's |
| S18: income shares by fifth, 2025 (2.96, 8.53, 14.36, 22.57, 51.58; top 5 percent 23.11; margins 0.01 to 0.08) | A43's six pages, the tagged PDF and its post; Rule 23.23 | Census API, `2025/acs/acs1`, B19082_001 to _006 with margins, United States | Exact |
| S20: homeownership under 35, 35.0 to 37.0; 35 to 44, 58.5 to 60.8; the three older groups; margins 0.6 and 0.5, 1.0 and 0.4, the changes' 0.78 and 1.08 | A40's five photos and description; Rule 23.19 | census.gov, HVS `ann25t_17.xlsx`, `ann25t_b5.xlsx`, `ann15t_b5.xlsx` | Exact; Table 17's footnote confirms October 2025 was not collected; the 2004 high (43.1) and 2016 low (34.5) of ST-7 confirmed |
| S28: civic and social organizations, 32,054 to 24,698 locations (23 percent fewer), 314,723 to 201,423 employees, a low of 166,962 in 2021 | A26's post, chart block and words; Rule 22.6 | Census API, County Business Patterns 1998 to 2023, NAICS 813410 under each year's code list | All 26 years match, locations and employees |
| S29: newspaper publishers, 401,373 to 91,350 employees, a peak of 413,951 in 2001 and a fall in every year after | A29's email, its plain-text part and both chart PNGs | Census API, County Business Patterns 1998 to 2023, NAICS 511110 | All 26 years match; the API serves 2023 under the 2017 code list, as the data note says |
| S17: 274 public laws, the fewest of the ten Congresses from the 109th | A33's `x` card, A32, the X post | Congress.gov API, `/v3/law/{congress}/pub`, 109th to 119th, and the 274 laws' dates | Counts exact; 65 of the 274 became law in January 2025 (ST-1) |
| S62 and "Public Law 119-12": S. 146 introduced January 16, 2025; discharged and passed the Senate by unanimous consent February 13; passed the House 409 to 2 under suspension April 28; signed May 19 | A35's six slides, X's four squares, A32 | Congress.gov API, `/v3/bill/119/s/146` and its 23 actions | Every date, the vote, the two-thirds rule, the missing Senate roll call and the law number match |
| S95 and S19: imprisonment rates, Massachusetts 96, Mississippi 652, all states 318 per 100,000, end of 2023 | A32, A34, A36; Rules 23.8 to 23.10 | BJS `p23st.zip`, `p23stt07.csv` (version of September 30, 2025) | Exact; six integrated systems (footnote b) as printed; BJS still serves no Prisoners in 2024 tables (404) |
| S24: applications up in every state and DC, 62 percent nationwide, Wyoming quadrupled | A37's link cards and post words | census.gov `bfs_monthly.csv`, today's file | Exact for the release named; today's file gives 62.8 percent and 315 percent (ST-4) |
| S84: 30 states and DC above $7.25 on January 1, 2024; 14 and DC on January 1, 2010 | A31's Threads card and post | The Department of Labor's page refused this session (HTTP 403); recounted by my own parser from the research lead's saved copy of November 12 | 31 jurisdictions and 15, matching |
| FU1: Federal Register document 2026-22322, Census Bureau, 91 FR 68928, November 2, 2026, docket USBC-2026-0760, comments by January 4, 2027, acso.pra@census.gov | A38's end frames, captions, transcript and description; A40's photo 5 and description; Rule 23.12 | federalregister.gov's API and the Government Publishing Office's HTML edition | Every part matches, the email address decoded from the GPO page; the subject-line request in `_STEP_WAY` matches the notice |
| AmeriCorps' request: 2026-22216, 91 FR 68497, October 30, 2026, docket CNCS-2026-0364, closes December 29, 2026 | A26's step; chapter 22's intro and sources | The same two | Every part matches; open 27 more days (RL13b2-3 stands, low) |
| The FDA's NAC rule: 2026-23351, 91 FR 73717 to 73726, docket FDA-2025-N-2699, November 17, 2026, comments to January 19, 2027 at 11:59 p.m. Eastern Time; NAC approved as a drug September 14, 1963; two citizen petitions in 2021; the quotations on pages 73720, 73722 and 73723 | A29's last story and plain-text part; A28's welcome step | The same two | Every fact, quotation and page matches |
| CAN-SPAM: 15 U.S.C. 7704(a)(5)(A)(iii) and 16 CFR 316.2(p) | Rule 22.10 | govinfo.gov, the U.S. Code (2023) and the CFR (2025) | Both match; the rule's definition is quoted cut short (ST-6) |
| Retrieval dates printed with each source (November 6, 11, 12 and 13, 2026) | Both chapters' source lists and the card lines | Each dataset's `date_retrieved` in `work/build/data/*.meta.json` | All match |

Register rows I confirm or sharpen: RL13b2-3 stands (AmeriCorps' step open until December 29, 2026); RL14-9 sharpened (the docket USBC-2026-0760 is confirmed in the GPO edition, and Regulations.gov's API refused this session's key, HTTP 403); "FU2's four limits in the specifications file" stands; D3-476 sharpened by today's figure (ST-4); BB14-1 still stands in the plate (A43 page 1's alt reads "The top fifth the bottom fifth."); AL14-7 still stands in the transcript ("The step: Comment on the American Community Survey by January 4, 2027." with no way to take it).

## 5. For Dustin

1. **S17's title in the approved chart kit (chapter 14) says the 118th Congress "enacted 274 public laws in 2023 and 2024".** 65 of them became law in January 2025. Recommendation: approve "The 118th Congress, which sat in 2023 and 2024, produced 274 public laws, the fewest of the ten Congresses charted." for S17, so chapter 14 and chapter 23 (ST-1) say the same thing.
2. **S95's card in the approved chart kit carries no qualification, though chapter 23's Rule 23.2 asks every card's short source line for "the one qualification that matters".** The card's line reads "Every state’s rate: Bureau of Justice Statistics, Prisoners in 2023, Table 7." and its post words (`card.post`) the same; the qualification in the chapter's source list, "Sentences of more than one year; six states with combined prison and jail systems include jail populations", reaches neither. Rule 23.9 posts the card as the kit draws it, so Instagram's post and story (A34, A36) inherit the gap. Recommendation: S95's card line and post words gain "Sentences of more than one year; in six states the rate includes jail populations", and A34 and A36 follow.
3. **How Rule 01.9 counts a chapter with fewer than four examples, and whether a step counts.** Chapter 22 holds two charts and two steps (NB-1). Recommendation: count steps as examples, as chat 13b did, hold every chapter to the limits, and bring chapter 22 to four domains with S20's finding in the welcome email, which D4-573 planned.

## 6. Tested

- Rebuilt by my own scripts from today's live sources: S04 (Table A-1, CPS microdata through the Census API with the key, both Source and Accuracy statements), S76 (the FEC's bulk file and one keyed API call), S18 (Census API), S20 (three HVS workbooks), S28 and S29 (52 Census API calls, County Business Patterns 1998 to 2023), S17 (Congress.gov API, eleven counts and the 274 laws with their dates), S62 and Public Law 119-12 (Congress.gov API, the bill and its actions), S95 and S19 (BJS's zip), S24 (today's BFS file, all 52 jurisdictions); S84 recounted from the research lead's saved Department of Labor page.
- The three Federal Register documents through federalregister.gov's API and the GPO's HTML edition, every date, docket, page, address and quotation the chapters print; the CAN-SPAM statute and rule at govinfo.gov.
- Every numeric fragment and every label in the 103 plate views of A22 to A43, and every word in the 76 specimens, extracted by script and read; the caption file, the transcript, the plain-text part and the email's HTML read whole for figures, labels and slots.
- Every size, zone and limit the two chapters print traced to the specifications JSON's rows, their status and notes, and the research leads' notes for the character limits.
- Rule 01.9 counted by hand for each chapter and both together from the charts' `domain` and `states` fields and the atlas's ten domains in `work/extract/atlas-v7-data.json`.
- Every example's title, post words and failure plate read from the left and the right; a script search of both chapters, the plates and the specimens for party words found none.
- The arithmetic the rules print for scales and word sizes (Rules 22.2, 22.6, 23.1, 23.2, 23.5, 23.10, 23.13, 23.19, 23.23) recomputed.

## 7. Not tested

- The Department of Labor's minimum wage page, live: it refused this session (HTTP 403), and I did not work around it; S84 rests on the saved copy of November 12.
- Regulations.gov's dockets (USBC-2026-0760, CNCS-2026-0364, FDA-2025-N-2699) on Regulations.gov itself: its API refused the proxy's key (HTTP 403); each docket is confirmed only through the Federal Register's record and the GPO edition.
- federalregister.gov's full-text pages: they sent the reader to a bot check; I read the GPO edition instead.
- Any platform's help page or live profile: I read the specifications JSON and the research leads' notes, and did not reread the platforms.
- The plates and exports as pictures: I read their words and values from the plates' markup, the manifest and the files, and opened no browser and no capture.
- Contrast, alts against pictures, the PDF's tags and the page's weight, which other readers own.
