"""Write the Apply 2 board's asks and lists: work/boards/apply-2/board-data.json.

Usage, from anywhere:  python3 -I work/build/scripts/apply/apply2_board_data.py

The main session's words for the board's first panel and its report panels live here, so the board's build script
(apply2_board_build.py) carries no words of its own for them. Each list is rows of {title, body}; an ask also has
{reply, recommend}. Figures are typed from the closing run's records (the measure ledger, the export compare, the
owners' notes); rerun this script after any of them moves, then rebuild the board.
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
OUT = ROOT / "work/boards/apply-2/board-data.json"

D = {
 "reply_line": "Apply 2 board: by name, B38 as built: yes; Rule 12.7’s Place row takes the new words: yes; the docket number: spoken, at 69 seconds; the read-aloud line names the variable first: yes.",
 "intro": "Apply 2 made your fresh-eyes answers in the kit’s screens: the website, the atlas, email, social and video, with the report reader in chapter 24. Every decision is built but the three parts listed under what a rule stopped. Four things need your word by name, and one reply line takes the studio’s pick on all four.",
 "asks": [
  {"title": "1. The report reader as built (B38)",
   "body": "Your answer asked to see the reader before it stays in. It now has a “Go to page” select, the thumbnails as one toolbar with a single Tab stop, a button to the page with the dated step, and a Full size that shows one whole page where the view is 816 px or wider. On a phone it opens on the page’s words, and the buttons read “Previous” and “Next”. It weighs 18,839 bytes in its files and about 28,000 on the page, where the estimate was 4,800, because the guide prints the reader’s code twice: live, and as code to copy. It sits in commits of its own and comes out whole on a no.",
   "recommend": "Yes. The reader could not be read at either size before, and nothing in it is there for show.",
   "reply": "B38 as built: yes"},
  {"title": "2. Rule 12.7’s Place row (chapter 12)",
   "body": "You ruled that the atlas locator shows at every width and named Rule 21.1 (DR-478). Rule 12.7 has a twin row that still says “hidden on phones in the atlas, where the breadcrumb carries it”, so the two rules now disagree. The row would read: “Top right of the view’s header; in the atlas, at the breadcrumb row’s right end, and under it on a phone (Rule 21.1)”. Nothing is built. Apply 3 makes it on your yes.",
   "recommend": "Yes. A rule that says the opposite of what the pages do is a fault.",
   "reply": "Rule 12.7’s Place row takes the new words: yes"},
  {"title": "3. The end frame’s docket number is shown and never spoken (B07)",
   "body": "The end frame prints “Go to Regulations.gov, docket USBC-2026-0760.” The trimmed script does not say the number, and it dropped the finding’s line that pointed to it. The transcript prints the number, which meets WCAG 1.2.3 at Level A. A viewer who cannot see the frame still misses it, which the accessibility lead rates a Must: WCAG 1.2.5 at Level AA, the guide’s own target, asks that the soundtrack carry on-screen text a viewer needs. Three courses. (a) The voice says the number: 183 words and 69 seconds at the rule’s pace. This meets Level AA. It can hold 65 seconds only if a shorter form of the sentence that gives the step its reason takes the place of today’s. (b) The voice points to it, “The docket number is on screen and in the description.”: 182 words. This meets Level A alone, and it too needs 69 seconds or nine words cut elsewhere. (c) It stays as built. Either mend is one short turn in Apply 3.",
   "recommend": "Course (a) at 69 seconds. It is the one course that meets the guide’s own standard, and no approved sentence leaves the script. It changes the 65 seconds you chose for the cut (DR-466) by four seconds, which is why it is asked by name. The accessibility lead and the creative director both pick (a).",
   "reply": "the docket number: spoken, at 69 seconds"},
  {"title": "4. The loop page’s read-aloud line names the variable first (FE5-20, part 2)",
   "body": "The line reads today: “Start with Variable D2, “Presidential action without new legislation”, rising.” The finding would set the name first and the chip in parentheses. That is an exception to Rules 13.9 and 21.6, which both set the name after the chip, so the creative director moved it to you by name. Nothing is built. The chat that next opens the atlas pages makes it on your yes.",
   "recommend": "Yes. The line is written to be read aloud, and a name heard first is plainer than a code heard first.",
   "reply": "the read-aloud line names the variable first: yes"},
 ],
 "left_the_sketch": [
  {"title": "Every slide of a series carries the wordmark (B05)", "body": "The sketch left the middle slides with the lockmark alone, and the creative director’s ruling named the last slide. Built: every slide carries the wordmark, with “3 of 6” on the wordmark’s row, so one band runs through a series."},
  {"title": "The foot bands grow 98 px (B05)", "body": "Rule 03.3’s clear space puts 48 px under the wordmark, where the sketch drew 24."},
  {"title": "The chart card takes no wordmark (B05)", "body": "Its foot is the chart kit’s drawing, and the chart kit’s forms are chat 17’s. It keeps “Chart: Oath & Action” and the lockmark. Your answer named that card, so it is listed here."},
  {"title": "Smaller measures for the same clear space (B06)", "body": "The upright end frame’s wordmark is 56 px tall where the finding gave 64. The thumbnail’s band grows from 432 to 496 px."},
  {"title": "The upright caption breaks at 26 characters, one fewer than the spec’s 27 (B32)", "body": "A line of 27 can overflow its 660 px. One break stands inside a name, “American Community Survey”, as the one recorded exception."},
  {"title": "The upright chart frame’s source line takes three lines (B32)", "body": "The frame was 60 px short for the gap, a five-line source and two caption lines. The two caption lines stay, and the short source line gives its publisher, its record and its period. The whole source stays in the transcript and the description."},
  {"title": "The About page’s order (B03)", "body": "“Our editorial commitment” moves up to open the four slots, ahead of “Who makes it”. Drawn in the sketch’s order with no dark panel, the page broke Rule 20.9 at 93.6 percent Newsprint. Three Charcoal bands, one in each screen, bring every screen inside 60 to 85."},
  {"title": "The Act page’s comment panel stands under the heading, before the six steps (B09)", "body": "With six steps the panel fell off its opening screen and broke Rule 20.9 at all four widths. Rule 20.8’s sentence, caption and alt follow the built order."},
  {"title": "A pressed atlas question answers under its own group (B10)", "body": "The sketch opened the answer under all sixteen questions, 1,415 px below the one pressed on a phone. Built, it opens 154 px under it. The drawing takes its own heading, “Show every variable” stands beside it, and no “Start from a question” link is built, since the questions now come first."},
  {"title": "The ID chip’s 44 px target is left off a chip inside a sentence (FE10-13)", "body": "On two chips 29 px apart, the finding’s rule let the lower chip take presses meant for the upper one."},
  {"title": "The storyboard shows the chart building (B32)", "body": "The 0:08 cell draws one row built and the 0:30 cell all four, as the finding gave it. The kit also exports five build states for each cut, and a frame draws the chart as it stands at its own time."},
  {"title": "One pace, 160 words a minute or fewer (B32)", "body": "It is the low end of the BBC’s published 160 to 180. The figures 150 and 1.5 seconds have no published source and do not print. The sound level row prints with no figure, since no platform publishes a target."},
 ],
 "the_record_changed": [
  {"title": "The sentence “Step 2, the hearing, never happened.” is not added to H.R. 7008’s status line", "body": "The tracker’s own state label still prints in the open list of steps, as “Step 2, Hearing: never happened.”, since that label is the drawn state approved at Gate 4. No hearing was held on the bill, which was marked up two days after it was filed. The committee’s own report says a hearing on the subject, held November 19, 2025, was used to develop it. The status line reads “Step 2: no hearing was held on the bill.”, and the tracker’s notes carry the November hearing with its source. The tracker’s drawn state for step 2, approved at Gate 4, stands; name it if you want it reopened (register row RL2-2)."},
  {"title": "The carousel’s “never happened” for S. 146 gains “on this bill”", "body": "The House companion bill, H.R. 633, had a subcommittee hearing and a committee vote of 49 to 1."},
  {"title": "The law’s two sentences on the carousel take the record’s words", "body": "The slides now say the crime is to knowingly publish an intimate image online, and that a platform has 48 hours to remove one after a valid request."},
  {"title": "“Surveys often show more voting than ballots do.”", "body": "The script’s earlier sentence held only as a tendency: for 2020 and 2024 the survey’s count stands below the Clerk of the House’s count of votes for president."},
  {"title": "How H.R. 7008 came to hold both parts", "body": "The photo ID section came from a second bill by the same sponsor, H.R. 9368. The House joined the two through its rule for debate, agreed to on July 21, 2026, and passed the joined bill the next day."},
 ],
 "unmade_for_a_rule": [
  {"title": "The LinkedIn card’s new sentence", "body": "It takes five lines and leaves the card at 53.4 percent Newsprint, under Rule 05.1’s 60. The sentence moved to the LinkedIn post’s own words."},
  {"title": "The Substack share image’s new headline", "body": "Five lines, where Rule 22.7 allows three. Today’s headline stays, and Rule 22.7 now lets a share image take a shorter form of the post’s title."},
  {"title": "The wordmark on TikTok’s photo 2", "body": "The photo has no free row for it. It keeps the lockmark alone, and Rule 23.19 says so."},
 ],
 "found_not_made": [
  {"title": "The Act page quotes two of the FDA summary’s three sentences as “the summary”", "body": "No answer names the quotation (RL2-1)."},
  {"title": "“Individual stocks” in chapters 01 and 02", "body": "The bill covers securities of publicly traded companies and lets funds through. Today’s phrase is not false, and the words are yours as approved. The research lead reads the bill again at chat 17’s data refresh (A2-ED-5)."},
  {"title": "S39’s new title runs 24 words", "body": "Rule 14.2’s limit is 20. It goes to chat 17’s title pass."},
  {"title": "A hatch reference in the report renderer is broken", "body": "It was broken at this chat’s starting commit, and the closing checks name it. It is Apply 3’s (A2-EW-4)."},
  {"title": "Two of chapter 23’s rule sentences contradict their own plates, and the LinkedIn document’s composed alts hold three faults", "body": "Each stood at this chat’s start, and no finding names them (A2-ED-13 to A2-ED-15)."},
  {"title": "The footer’s group heads reach a screen reader in capitals; the reader’s thumbnail strip would vanish on a dark stage", "body": "Two new rows from the accessibility check (AL2-1, AL2-2)."},
 ],
 "bytes": [
  {"title": "The page", "body": "15,595,414 bytes at the closing commit, 404,586 under 16 MB. Apply 2 added 175,627; with Apply 1’s 19,634 the pass stands at a net 195,261, past the 150,000 line. Under DR-483 and DR-484 nothing was cut or held for size."},
  {"title": "Where Apply 2’s bytes went", "body": "Chapter 20, the website with the About page: +79,674. Chapter 23, social and video: +35,366. Chapter 24, the report reader: +31,734. Chapter 21, the atlas: +20,821. Chapter 18: +8,451. Chapter 16 lost 2,893. Every other chapter and the shell together: about +2,500."},
  {"title": "Why the estimates missed", "body": "The findings priced each change as words. The guide shows each kit page as several frames, and every frame repeats the new markup. The reader’s code prints twice. One saving was taken, 25,032 bytes of markup that a crop hid in two atlas frames; no reader sees a difference."},
  {"title": "What it means for later", "body": "Apply 3’s estimate of 50,000 to 60,000 will likely run over the same way. Chapters 27 and 28 are allocated about 400,000. The first place the guide may need a second file is chat 18, and that chat brings you the way to split before it does."},
 ],
 "exports": [
  {"title": "Against the commit this chat started on", "body": "Of 220 files: 86 the same byte for byte, 107 moved, 27 new, none gone."},
  {"title": "Proved the same", "body": "Every file of the research brief and the print pieces (A44 to A49, 42 files) and the two studio samples. Those are Apply 3’s."},
  {"title": "New", "body": "The About page and its six pictures, the calendar file for the comment deadline, and 19 video files: clean frames, overlays and the chart’s build states."},
  {"title": "Moved", "body": "Each moved export is listed in its engineer’s notes with the decision that moved it and the region. On every web and atlas page that is not the About page, the footer and the masthead’s bar are the only regions that B02 and B03 moved."},
 ],
 "moved_on": [
  {"title": "To Apply 3", "body": "Rule 12.7’s row and the docket number’s mend, on your answers; the hatch reference in the report renderer; the reader’s strip on a dark stage; the first labels on the brief, the explainer and the poster (B11); chart S106’s reading guide; the four-width check; version 22."},
  {"title": "To chat 17", "body": "S39’s title length; the key words on S19 and S95; a wordmark on the chart card, if you want one; S62’s notes on the House companion bill; the FDA rule’s effective date on chart S66; S17’s count of public laws; “individual stocks” at the data refresh; the read-aloud line, on your answer."},
 ],
 "tested": [
  {"title": "The strict build", "body": "Exit 0 with 0 warnings at the closing commit, 579c5690: 466 rules, 890 specimens, 15,595,414 bytes."},
  {"title": "A clean copy of the closing commit", "body": "A fresh checkout of the closing commit builds the same page as the working folder, byte for byte but for the minute in the build time."},
  {"title": "The quick check", "body": "Passed on a clean copy of the closing commit at 1440 and 390 px: 466 rules, 948 specimens, 5,727 same-page links, 0 failures. The first run, on an earlier commit, failed 11 times under seven kinds. Two faults were real. The home page’s trackers lost their colors on the guide’s own page when the About page was added, while every export stayed right. The new report reader failed four tests: button names, state cues, text at 200 percent on a phone, and its code against the copy a builder takes. Both were mended before this run. The other failures were two type sizes the rules allow, a card’s fitted figure and the step on the upright end frame; the check now names both. One more size was found on the way and changed: the story’s figures, from 160 to 155 px. Every review before the first run had read the exports, and none had read the guide’s own page. Apply 3 runs this check early."},
  {"title": "The kit’s own checks", "body": "Every kit build of chapters 20 to 25 ran with 0 faults in the closing run. The screen check reads every view inside Rule 20.9. The dimension checks pass 311 of 311. The atlas test passes 1,408 of 1,408, and its self-test catches its planted faults."},
  {"title": "The closing checks", "body": "Ten web and atlas pages, the working email, the transcript and the report reader pass: axe, a keyboard walk, the menu, and the theme switch in its new place. One known failure stands: a hatch reference in the report renderer, broken since before this chat and Apply 3’s to mend."},
  {"title": "The exports against the commit this chat started on", "body": "Of 220 files, 86 the same byte for byte, 107 moved and 27 new. Every file of chapters 24 and 25 and the studio samples is the same."},
  {"title": "The text diff of the built page", "body": "129 changed units, each mapped by the clerk to the finding, decision or answer that made it."},
  {"title": "The accessibility lead’s check", "body": "axe and a keyboard walk on the ten web and atlas pages and the About page at 1440 and 390 px in both themes, the transcript, and the reader at three widths. axe finds nothing on any of them."},
  {"title": "The facts", "body": "The research lead read 39 primary records and then read the built pages against them: the About page’s eighteen quoted lines, the Act page, the carousel, the trimmed script and the chart’s build frames."},
  {"title": "The creative director’s scores", "body": "After the fixes every score stands at 4 or more of 5 but one. B07’s accessibility stands at 3 until you answer ask 3, since the mend changes the 65 seconds you chose."},
  {"title": "This board", "body": "Its own browser check ran on the build that goes up, at 1440, 390 and 360 px: axe finds nothing, no sideways scroll, 29 of 29 links land, and 220 of 220 pictures load. Its built pictures were all taken again from the closing commit."},
 ],
 "not_tested": [
  {"title": "Any real reader", "body": "No one outside the studio has seen this work (DR-202). Every audience reading is simulated."},
  {"title": "Motion and sound", "body": "No video exists. The video’s rules, frames, cue files and transcript were read; nothing was seen in motion or heard."},
  {"title": "Other browsers and assistive tools", "body": "Chromium alone. No Safari, no Firefox, no screen reader, no real phone, no mail app."},
  {"title": "The four-width guide check", "body": "The quick check reads 1440 and 390 px. The full check at four widths is Apply 3’s, on version 22."},
  {"title": "The guide page in the dark theme", "body": "The guide’s own page is light only. The 20-page reader in dark was probed by script; the code set’s dark stage is the one built dark state seen."},
  {"title": "Pictures by eye", "body": "The creative director opened 125 of the board’s 220 pictures, then 16 of the re-shot ones after the fixes, and no browser. The engineers proved most pictures by the kit’s checks and by pixel compares, and opened some by eye."},
  {"title": "The recipes in the kit’s README", "body": "No producer has followed the two new recipes cold."},
  {"title": "A build with the About page’s plate switched off", "body": "The switch was run in memory only."},
 ],
}

if __name__ == "__main__":
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(D, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    bad = [k for k, v in D.items() if "—" in json.dumps(v, ensure_ascii=False)]
    print(f"wrote {OUT.relative_to(ROOT)}: {len(D['asks'])} asks; em dashes in: {bad or 'none'}")
