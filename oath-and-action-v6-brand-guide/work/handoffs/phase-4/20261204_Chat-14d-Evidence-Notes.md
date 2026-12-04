# Chat 14d evidence reader notes

Written December 4, 2026 by the evidence reader (brief section 3.1). I write only this file. Downloads are saved in `/tmp/claude-0/s/047358340150/scratchpad/c14d/evidence/` and reused; scripts sit apart from them in its `scripts/` folder.

## Where I am

19:06 UTC (clock read 19:06:55): E1 and E2 signed, both **PASS**. The engineer may now type W5b's words into `s95.json` and W4 into `s17.json`, and the editor may take item 12. E3 is written below. E4 waits for the editor's cue for S04's two labels; E5 waits for the engineer's A21 rebuild.

19:07 UTC (clock read 19:07:51): handed back to the main session. Neither the editor's notes nor the engineer's held E4's cue or A21's contracts at this time; I resume E4 and E5 on the main session's message.

19:40 UTC (clock read 19:40:27): resumed on the main session's message for E4 and E5.

**19:41 UTC (clock read 19:41:43), a fault of mine, for the main session first.** To read A38's cues I ran `node work/build/app-kit/oa-app.mjs --page-words A38` (TMPDIR set to my scratch), as the message offered. It did not print words: it built A38. Between 19:40:55 and 19:41:00 UTC it rendered A38's eight views in a browser and wrote 23 files in the repository, without the build lock and without the browser gate. Every one differs from commit 6ae95c3c (19:40:30), which holds the state before my run:

- 16 PNGs in `work/build/exports/phase-4/`: `20261201_Video-Title-Frame-*` (4), `20261201_Video-Frame-S04-Title-Safe-Width-*` (2), `20261201_Video-Frame-S04-Vertical-Short-Source-Line-*` (2), `20261201_Video-Host-Frame-Name-Plate-*` (4), `20261201_Video-End-Frame-*` (4);
- the four caption files (`20261201_Video-S04-Captions-Landscape.srt` and `.vtt`, `-Vertical.srt` and `.vtt`) and `20261201_Video-S04-Transcript.html`;
- `work/build/app-kit/plates/a38.json`;
- `work/build/exports/phase-4/20261121_Phase-4-Exports-Manifest.json`: 154 entries to 152 (version A's two `20261201_Video-Frame-S04-Vertical-Whole-Source-Line-*` entries gone; the two PNG files themselves are still on disk), new alts on five A38 PNGs, new notes on version B's two, new cues in the four caption entries, and a new `written` stamp.
- `work/build/app-kit/plates/video-frame.css` was rewritten with the same bytes.

The build reported 0 faults on all eight views. I have not touched any of these files since, and I will not restore them, since the brief forbids me `git checkout --`. Whether to keep this A38 build or put back 6ae95c3c's files is the main session's and the engineer's call.

## Sign-offs

In chat 14b's form (SB-1): each item, the words, the source read, and PASS or a fault with the smallest fix.

| Item | Words | Verdict | Source read, and the reason |
|---|---|---|---|
| E1a, S95's card line (`labels.card_source`, DR-386) | "Every state’s rate: Bureau of Justice Statistics, Prisoners in 2023, Table 7. States count prisoners in different ways. Chart: Oath & Action" | **PASS** | Today's line with one sentence put before "Chart:" (checked by script, character for character). BJS's Table 7 (`p23stt07.csv` in `p23st.zip`, "Date of version: 9/30/25", downloaded 19:00:50 UTC) footnotes 16 of the 50 states with six kinds of counting difference: b (Alaska, Connecticut, Delaware, Hawaii, Rhode Island, Vermont), c (Idaho, Missouri), d (Illinois, Massachusetts, New Jersey, South Dakota, Utah), e (Maryland, Oklahoma), f (Massachusetts), g (Nevada). The sentence holds for each state the card names: Massachusetts carries d and f; Mississippi carries none, and the sentence claims nothing about it. It agrees with the card's title ("sentenced prisoners"), its grade line ("counts the states report") and its key (the open dots) |
| E1b, S95's post words (`card.post`, W5b item 2), sentence 1 | "The rates count prisoners serving sentences of more than one year under each state’s authority." | **PASS** | S95's measure line, "prisoners serving sentences of more than one year under each state’s authority", recast as a sentence (script: the phrase is in the measure line). Table 7's note: "Jurisdiction refers to the legal authority of state or federal correctional officials over a prisoner, regardless of where the prisoner is held. … Rates … are based on prisoners with a sentence of more than 1 year." |
| E1b, sentence 2 | "Massachusetts’ rate includes a few sentences of one year or less, and people serving 1 to 2.5 years in local jails." | **PASS** | "Massachusetts’ rate " plus S95's table words for footnote "d,f", word for word (script). Table 7, d: "Includes a small number of prisoners sentenced to 1 year or less." f: "Imprisonment rates include persons serving a sentence of more than 1 year but less than 2.5 years, the legal delineation between prisons and jails in Massachusetts. … these persons (1,133 in 2022 and 1,529 in 2023) were included in the imprisonment rate calculations." BJS's jurisdiction notes (`p23st-jurisdiction-notes.pdf`, September 2025) say the same of "approximately 1,529 prisoners … in the county system (local jails and houses of correction) who were serving a sentence of more than 1 year". "1 to 2.5 years" is the approved table's shorthand for BJS's "more than 1 year but less than 2.5 years"; with the sentence's first half naming the short sentences, it misstates nothing |
| E1b, sentence 3 | "In six states, Alaska, Connecticut, Delaware, Hawaii, Rhode Island and Vermont, prisons and jails form one system, so their rates include jail populations." | **PASS** | S19's note 2 (`s19.json`, `notes[1]`), identical by script. Table 7, b: "Prisons and jails form one integrated system. Data include total jail and prison populations." Footnote b marks exactly these six states, and none of them carries another footnote |
| E1b, the post's figures as a whole | Today's 267 characters plus the three sentences, 635 characters | **PASS** | 96 (Massachusetts) is the lowest of the 50 states' 2023 rates in Table 7 and 652 (Mississippi) the highest; the "State" row gives 318. Every one of S95's 50 state rows and footnote letters matches Table 7 (script: 0 differences). Every state the post names holds: Massachusetts with its exception stated, Mississippi with none to state, and the six with theirs |
| E1c, A34's alt (CB-M2, the chat 14c editor's "Words for the CD's fixes", item 1) | "Finding · Documented: … Every state’s rate: Bureau of Justice Statistics, Prisoners in 2023, Table 7. States count prisoners in different ways. Chart: Oath & Action." (734 characters) | **PASS** | Today's alt in the exports manifest (`files[109]` and `files[110]`, the 1,080 by 1,350 and the square, identical) with W5b's sentence put after "Table 7." and nothing else moved (script). Its figures, 96, 652, 318 and 50 states, match Table 7 as above |
| E2, S17's title (W4, DR-386) | "The 118th Congress, which sat in 2023 and 2024, produced 274 public laws, the fewest of the ten Congresses charted." | **PASS** | api.congress.gov, `/v3/law/{congress}/pub` pagination counts for the 109th to 118th (19:02:34 to 19:04:08 UTC): 482, 460, 383, 283, 296, 329, 442, 344, 362, 274, each equal to `congress-gov-laws-by-congress.csv`. 274 is the fewest of the ten; the next lowest is the 112th's 283. `/v3/congress/118` (19:04:08): "startYear" 2023, "endYear" 2024, the House and Senate sessions running from January 3, 2023 to January 3, 2025. "Which sat in 2023 and 2024" matches Congress.gov's own years for the 118th and the measure line's "the 118th (2023 to 2024)". "Produced" is record language for a Documented count (H08). See the note under the table |

**A note on E2, recorded for the main session, with no change asked.** The Congressional Record shows the 118th Congress sat on two more days: volume 170, issue 197, January 2, 2025 (a Senate section on page S7355 only), and issue 198, January 3, 2025 (House pages H7435 to H7440, Senate page S7357), both filed under the 118th Congress, second session (`/v3/daily-congressional-record/170`, 19:04:38 UTC). The title's clause stays true, since the Congress did sit in 2023 and 2024, and it dates the 118th the way Congress.gov dates every Congress, so the chart's ten labels and its measure line hold by the same standard. If Dustin ever wants the term to the day, "which sat from January 2023 to January 2025" would say it; I do not recommend the change.

**A note on E1, also with no change asked.** Nine states the card and post never name carry reporting differences the post leaves out: Idaho and Missouri (c), Illinois, New Jersey, South Dakota and Utah (d), Maryland and Oklahoma (e), and Nevada (g). The post states BJS's own definition and then the exceptions that bear on the states it names, the form Table 7 itself uses. The card the post captions prints "States count prisoners in different ways.", and the post sends the reader to Table 7, which footnotes every one of them. S19's approved note 3, "The table gives each state’s other reporting differences.", is not in the post; it was not proposed, and I find no untrue word without it.

## E3, W1's facts (DR-380)

The six cues, 50.0 to 58.2 s: "The Bureau that ran this survey / asks what you think / of the questions on another, / the American Community Survey. / Send yours by email / or at Regulations.gov." The end frame prints "Comment on the American Community Survey by January 4, 2027." (the generator's `STEP['closes']`).

| Fact | Verdict | Source read |
|---|---|---|
| The agency: "the Bureau that ran this survey" is the Census Bureau | **PASS** | The video names the Census Bureau at 0:03 ("The Census Bureau asks a sample of citizens whether they voted") and calls the source "the survey’s voting supplement" at 0:41. Census.gov, "About" for voting (`census.gov/topics/public-sector/voting/about.html`, "Page Last Revised - June 26, 2026", read 19:06:13 UTC): "The CPS is a monthly survey sponsored by the Bureau of Labor Statistics and conducted by the U.S. Census Bureau", and the same page says the Census Bureau asks the voting supplement's questions. "Ran" matches "conducted". The CPS page (19:06:06) says the survey is "sponsored jointly by the U.S. Census Bureau and the U.S. Bureau of Labor Statistics (BLS)"; the video never names BLS, so "the Bureau" can only mean the Census Bureau it named |
| The survey and the ask: "asks what you think of the questions on another, the American Community Survey" | **PASS** | FR Doc. 2026-22322, 91 FR 68928, November 2, 2026, Census Bureau, Commerce: "Comment Request; American Community Survey and Puerto Rico Community Survey" (the Federal Register's record, read 19:05:22 UTC; corrections: none). In its text (GPO PDF, read 19:05:42): "The Census Bureau invites public comments, particularly on the two ACS questions proposed for removal and the use of administrative data to replace questions asked of the public." The notice names no voting question (no word starting "vot" in the GPO edition, script), so "another" survey is right and W1 claims no voting use |
| The two ways: "Send yours by email or at Regulations.gov." | **PASS** | The notice's ADDRESSES: "Interested persons are invited to submit written comments by email to acso.pra@census.gov. … You may also submit comments, identified by Docket Number USBC-2026-0760 to the Federal e-Rulemaking Portal: https://www.regulations.gov." The address read in the PDF (the HTML edition masks it); it matches the generator's `STEP['email']` |
| The date the end frame prints: January 4, 2027 | **PASS** | The notice's DATES: "To ensure consideration, comments regarding this proposed information collection must be received on or before January 4, 2027." The Federal Register record's `comments_close_on`: 2027-01-04 |

E3 matches chat 14's FU1 on every point. One thing stays unread, as in FU1 (RL14-9): the docket page itself. Regulations.gov answered `www.regulations.gov/docket/USBC-2026-0760` with HTTP 403 (19:05:47 UTC), and its API answered the public demo key with HTTP 429, "OVER_RATE_LIMIT" (19:05:43). The Federal Register's record also lists no docket ID and no Regulations.gov document for this notice (`docket_ids` empty; its last Regulations.gov check, October 31, 2026). The notice's own text names the docket, so W1's "at Regulations.gov" says what the notice says. RL14-9's fix stands: open the comment page by hand before the video goes out.

## E4, the cue for S04's two labels (DR-390)

Waiting for the editor's cue (`20261204_Chat-14d-Editor-Notes.md`).

## E5, A21's S04 at scale 2.4 (DR-381)

Waiting for the engineer's A21 rebuild (`20261204_Chat-14d-Engineer-Notes.md`).

## Routine calls

- D4-xxx | E2 passes with the Congress's years as Congress.gov gives them (startYear 2023, endYear 2024), though the Record shows the 118th sat on January 2 and 3, 2025 | The clause stays true, and holding it to the day would fault every Congress label on the approved chart by the same standard
- D4-xxx | E1 passes with nine unnamed states' reporting differences left to the card's line and Table 7 | No word in the post is untrue of any state, and the post follows Table 7's own form, a definition and then footnotes

## Done

- E1: S95's card line, the post's three sentences and A34's alt, PASS (19:06 UTC).
- E2: S17's title, PASS (19:06 UTC).
- E3: W1's facts, PASS on the agency, the survey, the two ways and the date (19:06 UTC).

## Requests

None.

## Not fixed

| Code | Source | Where | What is wrong | Suggested fix | Why not made | Status |
|---|---|---|---|---|---|---|
| RL14-9 (carried) | FU1, W1 | Docket USBC-2026-0760 | The Regulations.gov docket page was not read; the Federal Register's record links no docket | Open the comment page by hand before the video goes out | HTTP 403 on the page and HTTP 429 on the API with the public demo key, December 4, 19:05 UTC | Open |

## Tested

- `scripts/e1_check.py` (my scratch) against `s95.json`, `s19.json`, S95's CSV and BJS's Table 7: the card line is today's plus one sentence; post sentence 1's phrase is in the measure line; sentence 2 equals "Massachusetts’ rate " and the table's "d,f" words; sentence 3 equals S19's note 2; all 50 state rates and footnote letters match Table 7; lowest Massachusetts 96, highest Mississippi 652, "State" 318; footnote b on exactly the six; Mississippi with no footnote; the post 267 to 635 characters.
- A34's alt from CB-M2 against the manifest's alt for both crops: equal once W5b's sentence goes after "Table 7."; 734 characters.
- Board 2's printed words (the board's HTML text) for B7: the card line, the alt and the three post sentences match the words signed above.
- api.congress.gov public law counts for the 109th to 118th Congresses, the 118th's sessions, and the Congressional Record's volume 170 issues 197 and 198.
- The Federal Register record, the GPO HTML and PDF of FR Doc. 2026-22322: title, agency, citation, dates, addresses, the questions passage, no correction, no word starting "vot".
- Census.gov's CPS page and its voting "About" page on who sponsors and who conducts the CPS.
- BJS's jurisdiction notes on Massachusetts' county prisoners.

## Not tested

- The Regulations.gov docket page and API (403 and 429).
- Whether the card line sets in three lines and passes the kit's check: the editor measured it in chat 14c (W5b's table); the engineer's kit check after the edit decides it, and I did not rerun it.
- A36's story line and `view_alts.story` as placed: they take the same sentence, which E1a covers; I have not read the typed copies, which the editor writes in item 12.
