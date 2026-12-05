# Chat 15c evidence reader notes

Written December 5, 2026 by the evidence reader (oa-research-lead, with the chart rules of oa-dataviz-systems-lead). Brief: `20261205_Chat-15c-Brief.md`, sections 2, 5 and 6.1. Form: chat 14b's, as the chat 15b reader used it (the kit's check, the words that state or frame a figure, the labels, the reading guide, the source line, the Illustrative label).

## Where I am

- 06:56 UTC: started on the engineer's run orders of 06:48 to 06:51 UTC (A45's exports written 06:49:55 to 06:50:00, A47's 06:50:07 to 06:50:11), commit 89eb2585.
- 06:58 UTC: read M.G.L. c. 53, §§ 37 and 38, c. 50, § 1 and the Question 3 page again.
- 07:02 UTC: all three items read. Items 1, 2 and 3 signed. Nothing for an owner to fix in this round's words.

## Done

### 1. DR-417's block 01 on the explainer's front (A45): signed

- **As built, word for word.** The front proof (`20261205_Explainer-Open-Primaries-Front-Proof-1632x2112.png`), read at true size (816 by 1056) and at the proof's 2x, and at 4x on block 01: ten lines, "In Massachusetts, a party’s / members vote only in its / primary, and a voter in no / party chooses one party’s / ballot. On November 3, 2026, / voters rejected Question 3, / which would have put every / candidate for Congress and / state office on one primary / ballot, 61 to 39 percent." "November 3, 2026" and "Question 3" sit whole on their lines. The reading PDF's block 01, read by `pdftotext` on its own box and joined, equals DR-417's text character for character once one invisible soft hyphen is taken out (see the notes below); the tagged PDF's ActualText for the block equals DR-417 exactly. Against the before proof, only block 01's lines 3 to 10 changed (pixels x 144 to 548, y 682 to 973); the back proof is byte for byte the same, and the back's text is the same.
- **Figures, date and source: DR-414's signed record, unchanged.** I read the Secretary of the Commonwealth's page for Question 3 again (electionstats.state.ma.us, ballot question 11791, 06:58 UTC): Yes 1,036,345, No 1,613,458, blanks 99,806, total 2,749,609, election date 2026-11-03. The yes and no votes give 39.1 and 60.9 percent, so "61 to 39 percent" and "voters rejected" hold. The back's own line still reads "Question 3, on the front: Secretary of the Commonwealth of Massachusetts, election statistics, ballot questions, state election of November 3, 2026, Massachusetts. Retrieved December 5, 2026. Yes 1,036,345, no 1,613,458; the shares leave out blank ballots." (`front_source_line`, unchanged since 9a788ed2), in H04's order.
- **The scope.** The page's summary says Question 3 "would eliminate political party primaries for state elections" with "a single, all-party primary in which all candidates, regardless of their party affiliation, would be listed on one ballot". M.G.L. c. 50, § 1 (read 06:58 UTC): a "state election" is any election at which "a national, state, or county officer" is chosen, and a "state officer" is "any person to be nominated at a state primary" and "shall include United States senator and representative in Congress". So "every candidate for Congress and state office" is true; naming Congress keeps a reader from leaving it out, and county offices fall inside "state office" as the law uses it.
- **The trimmed first sentence against the law.** M.G.L. c. 53, § 37 (read 06:58 UTC): when a voter's enrollment "is not shown on the voting list the ballot clerk shall ask such voter in which political party's primary he desires to vote" and gives that party's ballot, and "If the voter was unenrolled before selecting a party ballot, he shall continue to be unenrolled". § 38: an enrolled voter receives only their party's ballot; "a voter registered in a political designation that is not a political party as defined in section 1 of chapter 50 shall be considered unenrolled for the purpose of the primary and shall be eligible to receive a ballot of a political party of the voter's choosing"; and "in no one primary shall he receive more than one party ballot". So "a voter in no party chooses one party’s ballot" is true of an unenrolled voter, and it is also true of a voter in a political designation, whom the law treats the same way at a primary. The phrase fits the law's class at least as well as "an unenrolled voter" did. "A party’s members vote only in its primary" stands as signed in chat 15b (§ 38's first clause; block 02 gives the 20-day step).
- **The alt says the same.** `plates/a45.json`, the front view's alt and its SVG `aria-label` (identical), quotes block 01 as DR-417 words it and holds no "unenrolled", no "every candidate on one" and no soft hyphen (the chat 15b note on soft hyphens in this alt is closed). The exports manifest's entries for the front proof and the reading PDF carry no alt. The reading PDF's tags carry the block as ActualText, equal to DR-417.
- **Labels and pointer.** Block 01 is real and carries no label; block 03, the tracker, the as-of line and the ask keep their Illustrative chips. "The back counts states by primary type and names each source." still tells the truth.

### 2. Slide 3's one-line measure line (A47, CR-S14): signed

- **Against S04's approved spec.** `chart-kit/specs/s04.json` has no change since 9a788ed2. Its measure line: "Citizens who reported voting in November, percent, by age group, 2020 and 2024 presidential elections, United States; the scale runs from 40 to 80 percent". The slide's: "Citizens who reported voting, percent, by age, November 2020 and 2024, U.S.; scale from 40". Part by part: the measure (citizens who reported voting) and unit (percent) are the same; the breakdown "by age" is the source line's own name for Table A-1 ("reported voting by age"), and the four age groups print on the chart; the period is the same two November elections, dated as S04's source line dates them ("November 2020 and 2024"); the place is the same (U.S., as the slide's short source line already writes it); the scale starts at 40, and the axis prints 40 to 80%. The sidecar `census-cps-reported-voting.meta.json` agrees: citizen base, November general elections, United States, percent who reported voting. Only "presidential" leaves the slide; the years name the same two elections, and the notes carry S04's whole line. Form changes; nothing the line states does.
- **The drawing.** Against the before proof, slide 3 changed only in rows 99 to 367 (the header); rows 400 to 1080, S04, the short source line and the footer, are pixel for pixel the same. The evidence chip "Finding" and grade line "Documented: a Census Bureau survey" now sit on the left under the section label, words unchanged. The title "The age gap in reported voting grew." is unchanged and agrees with the bars.
- **S04's whole measure line in the notes.** python-pptx on `20261205_Slides-Open-Primaries-Briefing.pptx`, slide 3: seven note paragraphs in order, the scope line, S04's title, S04's whole measure line (its own paragraph, equal to the spec), S04's three notes, S04's whole source line, each equal to the spec. The chart picture's description equals S04's alt. The slide PDF (7 pages): page 6, "Notes for slide 3", carries the whole measure line (equal to the spec once the page's line wrap is joined) between the title and the notes; the before file's page 6 did not. Page 5 holds the short line and the short source line; the PDF's chart Figure carries S04's alt.
- **The short source line holds DR-373's form.** "Source: U.S. Census Bureau, Current Population Survey." prints on the slide, the .pptx and the slide PDF, unchanged since 9a788ed2: the publisher and the survey on the slide, S04's whole source line in the notes. Rule 25.6's new rows ("The measure line in one line, 90 characters or fewer"; "its whole measure line" in the notes) describe what prints.

### 3. Rule 24.9's caption and alts (CD-S16): signed

- `VIEW_ALTS['p11-head']` states figures: the headline "The council sets the hours that 40 of 100 units buy.", "public hours 40 units, the dark bar, facilities 35 and access 25". Each equals page 11's proof (`20261205_Research-Brief-01-Page-11-Proof-1632x2112.png`), the words the `p11-head` view draws in `plates/a44.json`, and the data file `illustrative-research-brief-01.csv` (allocation rows 40, 35, 25, total 100). It names the evidence label Illustration, which the page prints.
- `correct_alt` states no figure ("three bars with their values", "a label reading Illustration"); it is true to the crop, and the specimens manifest carries it as written.
- `correct_caption` states no figure. It frames the headline as "the headline that states the chart’s finding", which is page 9's own name for the title part ("Title: the finding, in one sentence") and Rule 24.9's rule text. The crop shows the Illustration chip and "Illustrative data" beside the evidence line, so a reader meets the invented 40 under its label. I sign it as worded.
- The parts' order in the caption and both alts (kicker, headline, measure line, reading guide, then evidence line, bars, notes, source line) follows the page.

## Requests

None.

## Not fixed

| Code | Source | Where | What is wrong | Suggested fix | Why not made | Status |
|---|---|---|---|---|---|---|
| EV15c-1 | My read, item 1 | A45 reading PDF, block 01's text layer; `HYPHENATION` in `phase4_ch25_words.py` | The text layer carries a soft hyphen (U+00AD) inside "Question" ("Ques­tion 3"), as the before file did. It does not print, and the tags' ActualText reads the block exactly, so no reader meets it. But "question" stays in the hyphenation list, and "Question 3" is a name, which the rule never breaks | None now. If a refit ever breaks "Ques-tion 3" across lines, glue it with a no-break space as the editor offered | Not a fault in this build: the proof sets it whole and the tags read it whole | Note for the editor and the engineer |
| EV15c-2 | My read, item 2 | A47 slide PDF, the tag on S04's whole source line on the notes page | The ActualText reads "Self- reported" (a line-end hyphen kept with a space); the before file reads the same, so this round did not cause it. The .pptx notes read "Self-reported" | Take the ActualText from the words, not the wrapped lines, when the file is next touched | Outside this round's change; the printed words are right | Note for the engineer, not a condition |

## Tested

- Pictures: A45's front proof at true size, 2x and 4x on block 01; A47's slide 3 at true size and 2x on its header and foot; page 11's proof; the before files from `c15c/before/` for both.
- Pixel comparisons by script (numpy) of A45's front and A47's slide 3 against the before proofs; `cmp` of A45's back proof and slide 2's proof (the same).
- `pdftotext` (layout, raw and by box) on A45's reading PDF, both pages, and on A47's slide PDF, all seven pages, after and before; pypdf on both PDFs' structure trees (Alt and ActualText).
- python-pptx on the .pptx, slide 3's shapes, picture description and notes, each compared by script with `s04.json`.
- `plates/a45.json` and `plates/a44.json` views' alts and drawn words; the exports manifest; `specimens/manifest-reports.json`; `chapters/24-reports.json`.
- `git diff 9a788ed2` on `phase4_ch25_words.py` and `s04.json`; `git show` of `front_source_line` at 50291154, 9a788ed2 and HEAD.
- Live sources, plain HTTPS through the proxy, no key: malegislature.gov, M.G.L. c. 53, §§ 37 and 38 and c. 50, § 1 (06:58 UTC); electionstats.state.ma.us, Question 3, ballot question 11791 (06:58 UTC). Saved in `/tmp/claude-0/s/212966630483/scratchpad/c15c/evidence/dl/`.

## Not tested

- No kit check (`oa-chart.mjs check s04`), since it opens a browser; `s04.json` has no change and S04's drawing on slide 3 is pixel for pixel the same, so I lean on those.
- The .pptx in PowerPoint or LibreOffice; I read it with python-pptx only.
- The `s-24-9-correct` specimen as the guide page draws it; I read the plate view's words and page 11's proof, not a render of the crop.
- veraPDF; the engineer's run reports both reading PDFs compliant, and I did not run it again.
- No other state's law, and no Census source again: S04's figures did not change.
