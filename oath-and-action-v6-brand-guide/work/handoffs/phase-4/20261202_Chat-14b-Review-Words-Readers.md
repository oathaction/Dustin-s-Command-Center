# Chat 14b review: words and readers (CE, DF, RP)

Written December 1 and 2, 2026 by the words and readers reader, working to oa-editor's rules as a critic who reports and does not edit. Started 23:56 UTC on December 1; this version written at 00:12 UTC on December 2 (clock read with `date -u` before each write). Chapter 02's writing rules (`work/handoffs/phase-2/20261106_Voice-Writing-Rules.md`) are the standard for every word quoted here. Codes: CE for the civic educator's read (terms, clarity, a rule against its own plate), DF for drift between chapters, RP for the simulated reader panel.

What I read: chapters 22 and 23 on the page of record (`c14b/main/guide.html`, 14,666,602 bytes), split by my own script into live words, picture words and alts; the capture set; the exports (the working email's HTML and plain-text part, the four caption files, the transcript, the LinkedIn PDF's text and tags from a scratch copy, the manifest's 70 alt pairs for A22 to A43); both generators' word fields; the register's rows for chats 13b and 14; the decision log from chat 13b on; and chapters 01, 02, 04, 08, 11, 13, 14, 16 and 20 for the drift read. I opened no browser.

## 1. Score

**3 of 5.** The prose is clean by script (no em or en dash, filler word, corporate verb, numeric date, hyphen for a minus or "the studio" anywhere a reader looks, and every handle, address and invented place labeled), and most rules teach plainly. But six of the seven hinge headlines on our cards break approved Rule 02.27, three rules or correct plates say the opposite of what their pictures show, the video's script carries no Illustrative label, and the video's step sends viewers to a survey the video never mentions.

## 2. Must fix

**CE1. The cards' hinge headlines break Rule 02.27, one breaks Rule 01.19 too, and the LinkedIn card's kicker breaks Rule 01.21.**
- Where: `phase4_ch22_build.py`, `PAGES['A27']['headline']` and `_POST_TITLE` (the post's title and its share image); `phase4_ch23_build.py`, A33's `headline` for `x`, `threads` and `linkedin`, `_A35_HEAD` (the carousel's slide 1), A36's `headline` (the story), A43's `headline` (the document's page 1), and A33 `linkedin`'s `kicker`; plates `s-22-opener`, `s-22-4-correct`, `s-22-7-correct`, `s-23-opener`, `s-23-2-correct`, `s-23-7-correct`, `s-23-8-correct`, `s-23-10-correct`, `s-23-22-correct`, `s-23-23-correct` and their exports.
- What is wrong: approved Rule 02.27 reads "A hinge headline joins two noun phrases with the ampersand. The first names a rule, and the second names what the rule produces in a reader’s life", and its builders' line says "Test a hinge headline by asking whether its first half is a rule a reader could look up." Rule 04.3's own title is "Join a rule to its result with a hinge headline." The approved card A01 passes ("The records law & your answer."). These do not: "Civic groups & their payrolls.", "Ten Congresses & their laws.", "House campaigns & their money.", "State prisons & their rates.", "A bill in January & a law by May." and "The top fifth & the bottom fifth." None names a rule first. The last joins two groups with nothing they share, which Rule 01.19 fails in its own words: "“Us” and “them” name two sides with nothing shared between them, so the ampersand marks a divide." The simulated right-leaning reader read it as rich against poor (section 6). "The federal floor & the state rates." is the nearest to the rule and can stay if the editor reads the federal minimum as the rule. Separately, the LinkedIn card prints the kicker "Finding · Campaign money"; Rule 01.21's specifications list under "Never a kicker" "a chart’s “Finding” line", and the card's siblings say "Explainer · Congress" and "Explainer · Wages". D4-769 chose the two chat 14 headlines "in the form of the chapter's other cards", so the form spread from chat 13b's first card and no note checks it against Rule 02.27.
- Fix: give each card a plain headline from its chart's finding and no B, as the approved social data card (Rule 14.141) and the working email already do; where a rule is named, a hinge headline in Rule 02.27's form. Drafts for the editor and the data lead: "Fewer civic groups with paid staff." (S28; the post's typed title can carry S28's whole title); "The fewest laws in ten Congresses." (S17); "Where House campaigns got their money." (S76); "Prison rates by state, 2023." (S95's story); "From bill to law in four months." (S62); "Household income by fifth, 2025." (S18, the PDF's own title). Set the LinkedIn kicker to "Explainer · Campaign money". Check every alt and post that quotes a headline (the share image's alt, the Rule 23.3 table, `alt_short` fields, BB14-1's page 1 alt).
- Owner: editor (words); data lead (sign-off of the card words on S17, S62, S76, S95 and S18); design director (widths, named place 2 moves with the words).

**CE2. Two rules say the opposite of their own plates, and one correct plate fails its own rule.**
- Rule 23.4 (`phase4_ch23_build.py`, `R['23.4']['rule']`): "Set the tagline at the header’s right, inside the 60 px X may cut from its top and its foot". The headline says "clear of the crop bands", the spec says the foot strip sits "inside the bottom crop band", and the export draws the tagline between the bands. Fix: "Set the tagline at the header’s right, between the 60 px bands X may cut from its top and its foot, and keep the lower left clear for the avatar."
- Rule 22.7 (`phase4_ch22_build.py`, `R['22.7']['title']`): "Keep the share image’s words inside the centered square that every crop keeps." The plate draws four crops, and crop 4, "Portrait crop, 9:16, for the Share Center only", is 354 px wide and cuts "Civic groups" and the wordmark. The body says it right ("a square, a 16:9 and a 3:2 for its own lists, and each keeps that square whole"). Fix the title: "Keep the share image’s words inside the centered square that Substack’s list crops keep." Add to the spec's Crops row: "the Share Center’s 9:16 cuts the words, so a post shared there shows its title in Substack’s own text".
- Rule 23.20's correct plate (`PAGES['A40']['photos']` and `['post_description']`): the rule asks a description that "carries every photo’s words in order". The table "Its words" and the description give photo 1 as "Finding · Housing … Documented: a Census Bureau survey", where the photo prints "Finding · Documented: a Census Bureau survey" and no "Housing", and both leave out the line photos 1, 3 and 4 print, "Record: Census Bureau, Housing Vacancy Survey, 2015 and 2025" (added to the photos by ED14-4 after the words were written). The `kicker` "Finding · Housing" is also a "Finding" kicker (CE1). Fix: write each photo's words as the export prints them, in its order, record lines included, and drop the unused kicker; better, read them from the renderer's word record of each photo so they cannot drift again.
- Owner: editor (words); engineer, if the table reads from the export's words.

**CE3. The video's script, words put in a real person's mouth, carries no Illustrative label in the caption files extra or the transcript (H03, Rule 13.8, named place 5).**
- Where: `s-23-captions` (`phase4_ch23_build.py`, the extra after Rule 23.14) and `20261201_Video-S04-Transcript.html` (`renderers/video-frame.mjs`, A38's `transcript` words).
- What is wrong: the extra prints 34 cues beginning "Dustin Cathcart: Which age groups" under the caption "The video’s cues as its WebVTT file sets them, one list for both shapes, each cue one line of 34 characters or fewer, and a line that opens each of the four files." My script found no "Illustrative" in the block. Every frame plate says "The video is not yet made, so its script is Illustrative." The transcript labels only the publication date ("published December 2026 (Illustrative)") and prints "Dustin Cathcart:" before every line. Dustin is real (DR-301) and has not said these words.
- Fix: end the extra's caption with "The video is not yet made, so its script is Illustrative.", and give the transcript the same sentence under its title. The same caption should say "each line 34 characters or fewer", since the last cue, the tagline, runs two lines (D4-840).
- Owner: editor (words); engineer (the transcript writer).

**RP1. The video's step asks viewers to comment on a different survey from the one the video charts, and nothing says so.**
- Where: `PAGES['A38']['cues']` (0:50 to 1:02), the end frames, the transcript's step line, TikTok's photo 5 and description (A40 `step`), Rule 23.12's plate; `STEP` in `phase4_ch23_build.py`.
- What is wrong: the video spends 45 seconds on "the Census Bureau’s survey", the voting supplement of the Current Population Survey, then says "The Census Bureau invites comments / on the questions / in its American Community Survey." The simulated newcomer and teacher both took it for the survey they had heard about a moment before, and the teacher could not tell her class what the comment would change. RL14-11 recorded the gap and closed when the frame named the survey; naming it does not tell a viewer it is a different one. The transcript's step line, "The step: Comment on the American Community Survey by January 4, 2027.", still gives no way to take it (AL14-7 stands).
- Fix: say it in the cues and the description, in 34-character lines, for example "The Bureau runs another survey," / "the American Community Survey," / "and asks what you think" / "of its questions." The end frame can stay. Add to the transcript's step line "by email to acso.pra@census.gov or at Regulations.gov, docket USBC-2026-0760", as photo 5 does. TikTok's photo 5 needs one clause too: "a different Census Bureau survey".
- Owner: editor (cues and words); engineer (A38's rebuild and the transcript writer); data lead (cues under S04's frames).

## 3. Should fix

### The civic educator's read

**CE4. Neither opener tells a newcomer how to read a plate, and chapter 22's instruction line names only the email.** Chapter 22's first line, "Build an email that reads well with images off and web fonts unavailable.", covers group 3 of 3. Neither intro says what "Show the safe areas" draws, what the numbers in a legend key, why a legend can start at 2, 4 or 7 (EQ14-1: "2 Content, 343 px" alone under 22.8's phone frame; 4 to 6 under 23.16; 7 and 8 under 23.17), or what "shown at 50 percent on a 1440 px screen" means on a phone. Fix: chapter 22's instruction, "Set up our Substack from our tokens and masters, and build an email that reads well with images off and web fonts unavailable."; one sentence in each intro: "Each plate’s switch, Show the safe areas, draws where an app cuts or covers the picture, and the legend under it names each numbered box; the numbers follow one application across its views, so a view can start past 1." Owner: editor (`W['instruction']`, `W['intro']` in both generators).

**CE5. Terms used before or without an explanation (H02).** Each with a fix in the generators' words:
- "Substack’s Classic theme" (22.1, first sentence): "Classic, the one of Substack’s page designs we use, which sets a post in one column under the header".
- "safe area": first met in chapter 22's opener as the switch "Show the safe areas" and defined only in Rule 23.11. Define it in chapter 22's intro (CE4's sentence does).
- "alt text" (22.4's why, 23.3): "alt text, the words a screen reader reads in a picture’s place (Rule 16.7)".
- "carousel" (23.7): "a carousel, one post of up to 20 pictures a reader swipes through".
- "thumbnail" (23.16): "the thumbnail, the picture YouTube shows for a video in its lists".
- "caption file", "WebVTT", "SubRip", "cue", "transcript": chapter 23 never says what they are or points to chapter 16. In the captions extra: "A caption file holds the video’s words as timed lines, called cues, in WebVTT or SubRip (Rule 16.11); the transcript holds every word in one page (Rule 16.12)."
- "Open Graph" and "the share image its tags name" (23.24): "the tags in the page’s code, called Open Graph tags, that name its title and share image (Rule 20.10)".
- "record line" (23.19, 23.23, the photos): "a record line, a short line naming the record the figures come from".
- "L3" (22.2's rule, 22.9's spec, the banner's alt) appears bare in the rule text (H11): "L3, the wordmark with the lockmark,".
- "docket", in public words: the email's "Docket FDA-2025-N-2699" and "include the docket number"; the post's "docket CNCS-2026-0364". Fix at the first: "docket FDA-2025-N-2699, the rule’s public file". Chat 12 raised the same for the Act page (CE3 there).
- "unanimous consent", in public words: the carousel's slide 3, slide 6 and post words ("passed it by unanimous consent, with no recorded vote"). Fix: "passed it by unanimous consent, which means no senator objected, so no vote was recorded".
- "constants" and "at 90 percent confidence", in public words: the cue "Our margins of error use constants / the Bureau publishes for them." and TikTok's photo 3. Fix the cue: "We worked out each margin of error / from figures the Bureau publishes." Photo 3 can drop "at 90 percent confidence", since its next sentence explains the margin.
Owner: editor.

**CE6. Bare codes in source lines (H11).** Chapter 22's first source: "Substack, help center articles 4408381685268, 360055169471, 360056142311, 360037832971, 360037833231, 360037832371, 24034796625428 and 55331495866772". Chapter 23's Rule 23.23 basis and source: "the W3C’s PDF techniques PDF1, PDF3, PDF9, PDF16 and PDF18". Fix: name each article by its title, with the number after it, and each technique by what it does ("PDF1, alt text on images; PDF3, reading order; …"). The public transcript also prints "Chart S04" twice; our chart number means nothing off the guide. Write "The chart of reported voting by age" there and in the video's description. Owner: editor (`SOURCES` in both generators; A38's transcript words).

**CE7. The welcome emails promise more than our own issue delivers.** A28 (`phase4_ch22_build.py`, the welcome words): the free email's heading, "Each issue explains one decision and gives you a way to take part", sits directly over the reader promise and echoes it, and both emails say "Each issue follows our four pillars in order: Explain, Track, Connect and Act." The guide's own issue (A29) carries a count of newspaper staff and the FDA step, and the post (A26) a count of civic groups and AmeriCorps' step; neither tracks or connects. The simulated staffer said she would be asked why the first issue breaks the welcome. Fix: a heading that says something new, such as "Welcome to Oath & Action", and a claim the guide can stand behind: "We explain how rules and decisions work, track where they stand and connect you with the offices that make them, and every issue ends on one step you can take before its date passes." Whether every issue carries all four pillars is Dustin's call (section 5). Owner: editor.

**CE8. Sentences to recast against chapter 02.**
- 22.1's why: "Set from our tokens, its pages keep our Newsprint, our dark panel and our one working red, and a reader who knows our site knows the page." A triplet on one frame (W12, W13) and a landing line (W07). Fix: "Set from our tokens, its pages keep our colors and our one working red, so a reader who has used our website meets the same page."
- 22.4's why: "Live text reaches a screen reader, a search and a phone’s text size, and words drawn into a picture reach none of them." A matched pair (W10). Fix: "A screen reader, a search engine and a phone’s text-size setting all read live text, so every word above the first picture stays typed."
- 23.5's title: "four steps inside their 2:1 bands" names the pictures by what they show. Fix: "four pictures, each with its words inside a 2:1 band".
- 23.7: "under the tracker as the record ends". Fix: "under the tracker, drawn as the record ends".
- 23.8's why: "The grid is where a new reader decides whether to follow." A claim with no source (W20). Fix: "A new visitor often meets the grid first, our design judgment, and words cut at a card’s sides read as a mistake."
- 23.12: "hold it for three seconds or more, and a second for every three words". Fix: "hold it for three seconds, or a second for every three words if that is longer".
- 23.15: "the 412 px across the file’s width" reads as a width. Fix: "the band 412 px tall across the file’s full width".
- 23.21's spec: "in 120 characters or fewer by LinkedIn’s own course". Fix: "120 characters or fewer, the limit a LinkedIn Learning course gives".
- The cues "Citizens 25 to 44 fell 2.4 points," (people did not fall) and "These are answers to / the Census Bureau’s survey, / which run higher / than counted ballots." Fix: "For citizens 25 to 44, it fell / 2.4 points, to 60.2 percent."; "People report voting in the survey / more often than ballots show."
Owner: editor; data lead for the cues.

**CE9. Composed alts run headings into text with no pause.** The guide alts of A40's photos and A43's pages read: "Finding · Documented: a Census Bureau survey The homeownership rate …", "… 2015 and 2025 1 of 5.", "Source Source: U.S. Census Bureau …", "Read the chart on our site A country that answers to its people.", and photo 2's "2015 2025 35.0 58.5 70.0 75.4 78.9 37.0 Under 35 60.8 35 to 44 …", its values in drawing order where Rule 23.3 asks "every word on the picture in reading order". Thirteen manifest alts and two guide alts print "Table A-1 , reported voting" with a space before the comma. This sharpens BB14-1: the lost ampersand on A43's page 1 is one case of the joiner, and the PDF's own tags read page 1 correctly ("and", then each page's lockmark as "Oath & Action"). Fix: join a frame's text runs with ". " where a run ends without a stop, write B as "and", order a chart's labels by row ("Under 35: 35.0 in 2015, 37.0 in 2025; …"), and close the stray space. Owner: engineer (the joiner in `kit-frame.mjs`'s word records and `document.mjs`); editor where `view_alts` are written by hand.

**CE10. Sizes and tokens that do not match what they name.** Rule 22.4's token row prints "--oa-type-label Inter 700, 13 px, line height 1.4, tracking +6%", our capitals label, for a kicker the rule sets as "the first line of the body, in bold" and the frame draws in Substack's body type; say "the label’s words, in Substack’s bold body type, since Substack sets no label style" or drop the row. Rules 23.12, 23.16 and 23.17 give "the title style at 112 px" and "the section style at 216.6 px" and "121.8 px", past the ranges their own token rows print (56 to 110 px, 44 to 80 px); Rule 23.15 says it right, "The section style’s face at 131.3 px". Use 23.15's words in the others. Rule 23.16's legend gives the kept-clear corner as "768 by 432 px" of the file and its spec as "384 by 216 px" with no unit; write "on the 1,920 by 1,080 layout" in the spec. Owner: editor; design director for the token rows.

**CE11. Rule 23.18 and Rule 23.11 give a TikTok video two sets of margins.** 23.18: "Keep every word of a TikTok video or photo 120 px from each side, 240 px from the top and 660 px from the foot". 23.11 sets the shared vertical cut at 288 px from the top and 672 px from the foot. A builder making one cut for four apps follows the weaker. Fix 23.18: "Keep every word of a TikTok photo, or a video made for TikTok alone, …; a cut shared with other apps keeps Rule 23.11’s wider margins." Owner: editor.

**CE12. Chapter 22's files table lists the 1,080 px avatar file six times and the email's HTML twice,** each row reading "Logo and avatar" with the same file and size (`s-22-files`, from the manifest's one row a platform). A reader takes it for a fault. Fix: one row a file, the platforms named in the first column ("Logo on Substack; avatar on X, Threads, Instagram, YouTube and TikTok; YouTube’s watermark"). Owner: design director (generator outside word fields).

**CE13. The working email's status panel carries no date it was checked (Rule 13.10).** "Docket FDA-2025-N-2699 / Comments close January 19, 2027, at 11:59 p.m. Eastern Time." A deadline can move, and chapter 20's Act page prints "As of November 21, 2026" for the same docket. Fix: add "As of November 21, 2026" to the panel and the `.txt` part, as A08 does. Owner: editor.

### Drift (one word for one thing)

**DF1. "caption zone" against chapter 16's "caption-safe area".** Chapter 16 (approved) promises "Chapter 23, at 1920 by 1080 and 1080 by 1920, each with its caption-safe area, the part no app button or crop covers (Rule 16.11)" and Rule 16.11 sends burned-in captions "inside chapter 23’s caption-safe area". Chapter 23 never uses the term; it says "Leave the caption zone, the box where a player’s or an app’s captions land, to the captions alone" (22 places). Chapter 16 governs; the editor ties them in Rule 23.11: "Leave the caption zone, the caption-safe area Rule 16.11 names, where a player’s or an app’s captions land, to the captions alone."

**DF2. "safe zone" beside "safe area".** Chapter 23 says "safe area" 65 times and defines it in Rule 23.11; it also says "Meta’s safe zones" (23.10's title), "Safe zone" (23.18's spec) and "TikTok’s safe zone" (23.19's legends), 13 places in all. Chapters 16 and 22 say "safe area" only. "Safe area" governs; the editor writes "Meta’s safe areas" and "TikTok’s safe area", or once at 23.10, "the safe zones, Meta’s name for its safe areas".

**DF3. "our estimate, not measured" against chapter 13's "estimate".** Chapter 13 (approved) says "An estimate rests on a model’s assumptions" and its spec adds "with its range or method". Chapters 22 and 23 print "our estimate, not measured" in 41 places with no method, and the turn "X, not Y" is the corrective shape W09 asks writers to leave out (D4-679 and D4-757 kept it as a label). Chapter 13 governs; the editor gives the method once in chapter 23's opener ("Where a page would not open to us, we worked out a size from the platform’s stated sizes and its page code, and label it our estimate.") and shortens each label to "our estimate" (`FRAME['estimate']` in both generators).

**DF4. "dek" against "deck".** Chapter 22 says "the dek in the subtitle" (22.4) and "The dek, one sentence" (its spec). Chapter 01 says "deck" five times and chapter 20 defines it, "no deck, the line under a headline". The approved chapters govern; the editor writes "the deck, the line under the headline," in 22.4.

**DF5. "the lockmark" in alts a producer pastes into a platform (AL13b-8).** Twenty-five public alts and short alts in the manifest for A22 to A43, and the Rule 23.3 table, end "The lockmark signs off at the lower right." Rule 23.3 tells a producer to "Paste the full alt into each platform’s alt field", so a reader on Instagram meets our studio word for a drawing that holds no words. The LinkedIn PDF's own tags already read the same mark as "Oath & Action". Fix: public alts read "Signed at the lower right with the Oath & Action mark."; the guide's own plate alts may keep "the lockmark", which chapter 08 defines, so A01's approved alt needs no change. Owner: editor (`_card_alt()` and the alt templates in `phase4_ch23_build.py`).

**DF6. The bios disagree.** X's bio is the tagline and the reader promise; TikTok's, YouTube's description and LinkedIn's tagline field open with the tagline (D4-771: "every channel's bio or description opens with the tagline"); Threads' and Instagram's are the reader promise alone (`PROFILE['bio']`). Instagram takes 150 characters and the pair runs 114. Fix: Threads and Instagram take X's bio. TikTok's 80 characters leave 43 after the tagline; the simulated newcomer could not tell from that profile what we do, so a second line such as "Explainers with one step to take." would help, if the editor finds words that pass chapter 02. Owner: editor.

**DF7. "step" means two things on one page.** Chapter 11 (approved) names a tracker's step and chapter 02's Rule 02.24 names the reader's step; chapter 23 puts both close together ("four steps inside their 2:1 bands", 23.5; "one whole step a slide", 23.7; "the source with a step", 23.19; "End on the step", 23.12). Both approved chapters govern their own sense; where they meet, the editor writes "the step to take" for the reader's. Low.

**DF8. "the carousel" names two things in chapter 23's sources.** "The carousel and X’s four squares" is S. 146's six slides; "The video’s step and the carousel’s" is TikTok's photos. Fix: "TikTok’s photos" in the Federal Register line. Owner: editor (`SOURCES`).

### The panel's other faults

**RP2. The captions break phrases across cues.** "at 47.7 percent, down 3.7 points / from 2020. Those 65 and over / stayed near 75 percent." and "For those 45 to 64, a fall of / 1.0 point is too close to call." The simulated deaf reader lost the subject between cues. Fix: break at phrase ends ("down 3.7 points from 2020." / "Those 65 and over" / "stayed near 75 percent."), each line 34 characters or fewer, the times kept; and say in the transcript what plays in the three silent stretches (0:27 to 0:30, 0:45.5 to 0:50, 0:57 to 0:59), even if it is "No speech; the chart stays on screen." Owner: editor (cues); accessibility lead's check.

## 4. The named places

- **1, AL13b-8 ("the lockmark" in alts):** stands on the page of record, sharpened as DF5: 25 public alts carry it; change the public alts and leave the guide's plate alts and A01 as they are, which answers the row's question. The fix pass's editor began this row while I read (commit 7f4f2be1); I read the page of record only, so the fix is for that editor to check against DF5.
- **4, balance read by RP's left and right readers:** reported in section 6; no party is coded and no balance is manufactured. The right reader's one objection, "The top fifth & the bottom fifth.", is part of CE1.
- **5, the Illustrative label:** by script, every one of 84 handles, web addresses, invented places and the email's postal slot across both chapters, their alts, the manifest, the email's HTML and `.txt` and the PDF has the label beside it; Dustin as host correctly carries none. The video's cue table and transcript do not label the invented script (CE3).
- **7, the video frames and their files (words):** the four caption files hold one cue list, 34 cues with the same words and times, no line over 34 characters; the extra's caption says "each cue one line" and the last cue has two (CE3). The transcript's 35 "Dustin Cathcart:" lines and broken sentences, AL14-2, stand. The step line, AL14-7, stands and is sharpened by RP1. ED14-1 (chapter 16's storyboard opens and ends otherwise) stands for board 2. The end frame's step is dated and spoken, and names a survey the video never explains (RP1).
- **14, weight:** not measured by me. Chapter 22's files table spends rows on six copies of one file (CE12).

## 5. For Dustin

- **What the welcome promises (CE7, with ED2-NF4).** Whether every issue follows all four pillars, and how often an issue comes, are editorial commitments only you can make. Recommendation: the welcome promises one step with its date in every issue, which the rules already guarantee, and names a cadence only once you set one.
- **The cards' headline form (CE1).** If you want the "Ten Congresses & their laws." form on cards, approved Rule 02.27 would need a new sentence. Recommendation: keep Rule 02.27 and give the cards plain headlines from their findings.
- **Board 2, from the panel.** DR-350's version B carries S04's whole source line only in the description and transcript; the simulated deaf reader, who reads captions alone, never met it. AL-73's options stand as written; the panel's view is one input for your choice.

## 6. The simulated reader panel

Simulated, untested with real people (DR-202). Each reader read the welcome emails, the post, the working email, the X and Instagram profiles, the six slides, the video frames with their captions and transcript, the YouTube channel, TikTok's photos and the LinkedIn document, from the exports, the captures and their words. Under each reader, "Said" is the simulated reader's reaction, kept apart from my conclusions, which are the codes above.

**A newcomer to civics who follows us on Instagram and TikTok on a phone.**
- Said: "I learned the TAKE IT DOWN Act went from a bill to a law in four months, and that people under 35 own homes less than anyone else. The slide said 'Step 4 of 6' and 'Slide 3 of 6' at once and I had to work out which was which. On TikTok the last photo asked me to comment on the American Community Survey, and I thought that was the survey in the photos. The TikTok page only says 'A country that answers to its people.', so I didn't know what the account was."
- Stopped at: "unanimous consent".
- My reading: CE5 (unanimous consent), RP1, DF6.

**A high school civics teacher who would share a video in class.**
- Said: "The video teaches one clear thing, the gap between the youngest and oldest voters grew from 23 points to 27, and 'answers run higher than counted ballots' is a good point to raise in class. Then it switches to commenting on a different survey and I couldn't explain to my students what their comment would change. The transcript repeats 'Dustin Cathcart:' on every line and breaks sentences in half, so I can't hand it out. I also wanted to know why one group is 'Too close to call' and another 'No clear change'."
- Stopped at: "constants".
- My reading: RP1, CE5, AL14-2 stands. The two row labels belong to S04's approved chart, so they stay; the voice could say what both mean.

**A local reporter who would repost a card on X or LinkedIn.**
- Said: "The X card gives me a number, a source and 'a count of laws, short or long', which I can stand behind. The headlines say nothing on their own: 'Ten Congresses & their laws.' and 'House campaigns & their money.' make me ask whose money and what about it. 'Current campaigns for House and Senate file' is a mouthful, but I could find it on the FEC's site."
- Stopped at: "House campaigns & their money."
- My reading: CE1.

**A staffer at a partner organization who runs its Substack and its social accounts.**
- Said: "The setup steps are concrete: colors, fonts, the 24 px wordmark size, which emails to edit before the first import. I didn't know what 'Classic theme' or 'dek' meant, or what 'L3' is. The welcome promises every issue follows four pillars, and the sample issue doesn't, so a subscriber would write in. I need to know how often we send before I write the welcome."
- Stopped at: "dek".
- My reading: CE5, DF4, CE7, and the cadence question for Dustin.

**A reader who leans left, reading for fairness.**
- Said: "The minimum wage card and the House money card read straight. The income document is fair, and the note that the survey counts income before taxes and leaves out food aid is honest. I'd have liked the minimum wage card to say how long the federal floor has stayed at $7.25, but it doesn't take a side."
- Stopped at: nothing.
- My reading: no change; adding context only to balance would break DR-93.

**A reader who leans right, reading for fairness.**
- Said: "'The top fifth & the bottom fifth.' reads like rich against poor before I get to the figures. Page 3's note that income is counted before taxes and leaves out noncash benefits answers my objection, but it comes two pages late. The prison story puts Mississippi at the top and Massachusetts at the bottom; that's the record, and it says so. The laws card on the 118th Congress could be read as a dig, but it's a count."
- Stopped at: "The top fifth & the bottom fifth."
- My reading: CE1 (the headline); the rest holds to the record (DR-93).

**A deaf reader who reads only captions and the transcript.**
- Said: "The captions carry every word and name the speaker once. Some lines split a sentence where I'd pause ('a fall of / 1.0 point'), and three times the captions stop for a few seconds with no word on what's playing. The transcript has everything, but in 35 broken lines. The step doesn't say where to send a comment."
- Stopped at: "constants".
- My reading: RP2, AL14-2 and AL14-7 stand, RP1.

**A screen reader user, simulated from the guide's role and alt text, the live words and the PDF's tags (not a live accessibility tree).**
- Said: "The cards' alts give every word, then 'The lockmark signs off at the lower right.', and I don't know what a lockmark is. The TikTok photos and LinkedIn pages run their headings into the next sentence, 'Source Source:' and '2025 1 of 6', and photo 2 reads me a string of numbers. The PDF reads well: a title, headings, the chart's alt and the table in order."
- Stopped at: "the lockmark".
- My reading: DF5, CE9.

## 7. Tested

- My extraction script (`c14b/review/words/scripts/extract.py`) split chapters 22 and 23 of the page of record into live words, picture words and alts (58 alts in chapter 22, 160 in chapter 23), and the same for chapters 01, 02, 04, 08, 11, 12, 13, 14, 16, 19 and 20 for the drift read.
- A pattern sweep over both chapters' live words, picture words and alts, the manifest's alt, alt_short, note and legend fields for A22 to A43 (178 entries), the email's HTML and `.txt`, the transcript, the caption files and the PDF's text: em dashes 0, en dashes 0, filler words 0, corporate verbs 0 (two "key details", LinkedIn's phrase), "the studio" 0 in reader text (one "Studio" in a manifest note naming YouTube Studio), numeric dates 0 outside URLs, hyphen minus 0 outside CSS, exclamation marks 0, straight quotes only in the shared "For builders" text ("the page's ground"), which every chapter prints.
- A read of every negation sentence, every "why it works" line and every caption in both chapters for antithesis, corrective negation, matched pairs, triplets, landing lines and hedges (results in CE8 and DF3).
- The locked lines by script: the tagline exact 79 times with no near miss, the reader promise exact 15 times, the pillars in order in both welcome emails.
- The Illustrative label beside every handle, address, invented place and slot, by script: 84 found, 0 unlabeled.
- The caption files: four files, 34 cues each, the same words and times, longest line 34 characters, three silent stretches.
- The LinkedIn PDF's text (`pdftotext`), its info (`pdfinfo`) and its tags read by my own pypdf walk on a scratch copy (title, language en-US, H1 with B tagged "and", one alt on the chart, each page's mark tagged "Oath & Action", a table with header cells). I did not run `tools/pdf_tags.py`, which rewrites the file it reads.
- Term counts across chapters 01, 02, 03, 13, 14, 16, 20, 22 and 23 (deck and dek, safe area and safe zone, caption zone and caption-safe, our estimate, checked and as of, step and stage, the lockmark).
- Approved rules read against the new chapters: 01.19, 01.21, 02.27, 04.2, 04.3, 13.1, 13.10, 16.11, 16.12.
- Pictures read: the X header, the carousel's slide 3, TikTok's photos 1 and 2, the vertical end frame, the LinkedIn card, and the captures `s-22-files`, `s-22-7-correct` at 1440 and `s-22-4-correct`, `s-23-opener` at 390.

## 8. Not tested

- Real readers: the panel is simulated (DR-202).
- A live accessibility tree, a screen reader, an email client and a browser: I opened none; the screen reader reader is built from the markup's alts and live words and the PDF's tags.
- The video as a played cut: none exists.
- The figures themselves and the source lines' facts (the evidence reader's lens); the docket address acso.pra@census.gov and the FDA source line's missing title I saw and did not check.
- Weight: not measured.
- Every plate at 360 and 1024 px, and the Charcoal captures: not read.
- Chapter 19's map and the WCAG rows (the accessibility reader's lens).

## Change log

- Created: `work/handoffs/phase-4/20261202_Chat-14b-Review-Words-Readers.md` (this file).
- Scratch only, outside the repository: `c14b/review/words/` (extraction and sweep scripts, extracted words, a copy of the LinkedIn PDF).
- Modified: none.
