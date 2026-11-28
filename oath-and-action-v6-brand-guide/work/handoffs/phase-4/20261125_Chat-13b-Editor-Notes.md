# Chat 13b editor notes

Words done, 23:24 UTC

Editor (oa-editor), chat 13b, Part A turn, opened 00:16 UTC, November 25, 2026. Items: 8 (DR-336), 2's words (DR-330), 4's line words (DR-332), 7 (DR-335, once Engineer A passes `phase3_ch15_build.py`).

## Routine calls

- D4-x | Rule 01.16's Length row prints Dustin's sentence without "(DR-37, DR-93)" | No row, caption or rule text in the guide prints a decision code (checked by script over every chapter JSON and specimen: the only DR codes are in code comments in `s-26-token-table.html`'s script and the shell's JS and CSS), and `guide_editor_build.py`'s H11 check refuses one in reader text, as `phase3_ch13_build.py`'s does; the brief prints the codes only if rows print them elsewhere
- D4-x | Rule 13.2's Contested row, final words: "Both readings at the same length, except a reading quoted from a record, which prints at the length the record holds (Rule 01.16)" | It keeps the row's first words and its citation, takes Rule 01.16's own term ("the length the record holds", H02), and states the exception once in a plain clause, where the board's draft ("or at the length the record holds for readings quoted from it") put the condition after the length it governs
- D4-x | Item 2 (DR-330): Rule 04.3 names the hinge headline's keyline, in a spec row "B’s keyline", a clause in its correct caption and a clause in that plate's alt; Rule 05.3's keyline row stays as it is, so `stage_a_systems_ch05.py` is not run | Rule 05.3 already puts B inside its keyline (its "A hinge headline" row makes B a working red mark, and its keyline row and why cover every working red mark on Newsprint but Rule 05.5's two); Rule 04.3 is where a builder sets a hinge headline, its specifications named no color or edge, and its plate now draws the keyline
- D4-x | Item 4 (DR-332): one line form, "Open the {w} px page in the {theme} theme at true size", filled from the view's width and theme | Each export is a whole page at one width and theme, so "page" stays true for a frame that shows part of one; the whole line is the link text, so a list of links still names width and theme; "true size" is chapter 20's own phrase
- D4-x | Item 7 (DR-335): the sentence goes in as approved, with no other word of Rule 15.16 moved | DR-335 names the sentence and its place; the plate already prints the stored confidence, so the rule now says what its plate shows

## Words for Engineer A

### Item 2 (DR-330): Rule 04.3 names the keyline; Rule 05.3 does not change (00:23 UTC)

**The call.** Rule 04.3 must name the hinge headline's keyline, and Rule 05.3's keyline row need not. Rule 05.3 already covers B: its spec row "A hinge headline" says "A hinge headline’s ampersand uses the view’s working red", its why says "a working red mark there takes a keyline, a 1 px Charcoal edge drawn inside the mark", and its keyline row ("Keyline on a red mark on Newsprint: Charcoal, 1 px, 13.29 to 1, except the marks Rule 05.5 names") leaves out only the error bar and the atlas target. So B in a hinge headline was always inside Rule 05.3's words, and DD10-NF1 was a drawing that missed them. Rule 04.3 is the rule a builder follows to set a hinge headline, and its specifications (face, B's height, B's position, line break, master) say nothing of color or edge, while its plate will now draw the keyline. Its words must say what its plate shows. So `stage_a_systems_ch05.py` stays as it is, and no chapter 05 run is needed.

**Words, in `work/build/scripts/phase-2/stage_a_identity_chapters.py`, Rule 04.3** (straight apostrophes as the file writes them; the build curls them):
1. A sixth spec row, after "Master":
   `S("B's keyline", "On Newsprint, a 1 px Charcoal edge drawn inside the mark, 13.29 to 1, as Rule 05.3 sets; none on White or Charcoal", "oa.color.border.strong.onNewsprint")`
   The token is the one tokens.json describes as "the keyline on a red mark" (`oa.color.border.strong.onNewsprint`, Charcoal). Leave the rule's own `tokens=[...]` list as it is unless your check needs the token there too.
2. The correct caption's second sentence, from "Each B comes from the master whose range holds that cap height." to:
   "Each B comes from the master whose range holds that cap height, with a 1 px Charcoal keyline drawn inside it on Newsprint."
   (The plate's panel is fixed Newsprint, `oai-s-newsprint`, so the caption holds in both themes.)

**Words, in `work/build/scripts/phase-2/stage_a_identity_s04.py`, `s_04_3_correct`'s alt**, from "joined by a red ampersand B that leads the second line:" to:
   "joined by a red ampersand B that leads the second line and carries a thin Charcoal edge:"
   The full alt then reads: "Three hinge headlines at true size in heavy type, each naming a rule and then what it produces, joined by a red ampersand B that leads the second line and carries a thin Charcoal edge: The zoning code & the rent. at 56 pixels, The filing deadline & the ballot. at 44, and The records law & the answer. at 26."

Nothing else in Rule 04.3 changes: its title, rule, why, failure and corrective words stay. The failure plate's caption and alt stay true whether or not its B takes the keyline, since it fails on two working reds.

**For the identity proofs' link card and A01:** their words do not change. B stays "a red ampersand" in each alt; the keyline is a 1 px edge on the same mark.

### Item 4 (DR-332): the line that opens a wide frame's export (00:23 UTC)

One form of words, filled from the frame's width and theme, as a page-words field beside chapter 20's `VIEW_WORDS` and chapter 21's matching dictionary (suggested key `'wide_line'`):

`'wide_line': 'Open the {w} px page in the {theme} theme at true size'`

- `{w}` is the view's width as the labels print it, with no comma: 1440 or 1024. `{theme}` is the view key's theme word: light or dark.
- It reads: "Open the 1440 px page in the light theme at true size", "Open the 1024 px page in the light theme at true size", "Open the 1440 px page in the dark theme at true size".
- "Page", since each export in `work/build/exports/phase-4/` is a whole page at one width and theme (`20261121_Web-Article-Page-Special-Districts-1440-Light.png`, `20261122_Atlas-Loop-R18-Page-1440-Dark.png`), so the words stay true when the wide frame on the plate shows only part of that page, as chapter 21's `1440-light-drawing` does. The plate around the line names which page it is.
- The whole line is the link text, so a screen reader's list of links names the width and theme of each. "True size" is the chapters' own phrase (chapter 20's opening: "our exports keep every frame at true size").
- A wide view with no export at its width and theme (the masthead and footer rows, unless a page export holds them) would leave the line pointing nowhere; whether such a frame stays is Engineer A's layout call, not a words question.

## Done

**Part A done, 00:49 UTC.** Items 8 and 7 landed through their generators; item 2's words and item 4's line words are under "Words for Engineer A" (item 2's placed by Engineer A and read back from `04-ampersand.json` and `manifest-identity.json`, word for word). Resumed later for chapters 22 and 23.

- **Item 8 (DR-336), 00:19 UTC.** Rule 01.16's Length row now reads "The same number of words in each reading. Readings quoted from a record print at the length the record holds; readings we write run the same length" (`work/build/scripts/phase-2/guide_editor_ch01.py`, `SPECS01["01.16"]`; run `guide_editor_build.py` then `stage_b_identity_ch01.py`, 00:17:48 to 00:17:50 UTC, exit 0). Rule 13.2's Contested row reads "Both readings at the same length, except a reading quoted from a record, which prints at the length the record holds (Rule 01.16)" (`work/build/scripts/phase-3/phase3_ch13_build.py`, Rule 13.2's `specs`; run 00:18:07 UTC, exit 0). Files moved, by a SHA-256 list of `work/build/guide/` before and after each run and by `git diff --stat`: `01-purpose.json` (1 line) after the chapter 01 chain, `13-evidence.json` (1 line) after chapter 13's; no specimen, manifest or other chapter moved. `phase3_ch14_build.py --check`: 99 of 99 files current (00:18:12 UTC). Bytes: chapter 01, 675,695 before and 675,802 after (+107); chapter 13, 242,840 before and 242,924 after (+84); the page 14,444,549 before and 14,444,740 after (+191, the two phrases' bytes exactly). A line diff of the page against the opening build (`scratchpad/opening/guide.html`) shows the two rows and the colophon's build time and nothing else.
- **Item 7 (DR-335), 00:49 UTC.** Rule 15.16's first paragraph gains, after "and print no row that adds them." and before "Its routes follow", Dustin's sentence word for word: "Print the atlas’s confidence in these effects, quoted as stored, once under the four rows." (`work/build/scripts/phase-3/phase3_ch15_build.py`, Rule 15.16's `rule`; run 00:47:01 to 00:47:05 UTC under the lock, exit 0, its checks passed). Files moved, by a SHA-256 list of every file under `work/` (22,037 files) taken before the run and inside the same lock after it: `15-systems-graphics.json` alone, and in it one line, the rule (Engineer A's item 6 line, already there, untouched). No specimen or manifest moved. `phase3_ch14_build.py --check`: 99 of 99 files current (00:47:09 UTC). Bytes, from two strict builds to scratch under one lock (00:47:30 to 00:48:40 UTC), the first with the chapter file from before my run: chapter 15, 570,097 before and 570,190 after (+93, the sentence and its space exactly); every other chapter the same. (The page totals of that pair differ, since a build over a chapters folder outside the guide leaves out the fonts; the after build, over the guide's own folder, wrote 13,506,961 bytes.) The after build exits 1 on 58 warnings, none from chapter 15's words: chapter 21's plates A11 to A20 (now also older than chapter 18's masthead files), A09, A10 and A21 against the platform file, `s-20-9-correct` and `s-20-files`, each another owner's run order in flight.

phase3_ch15_build.py: done, Engineer A's now, 00:49 UTC (items 6, 7 and 8 have all landed, so chapter 21's run order can clear plates A11 to A20).

## Requests

- **Chapter 21's kit plates A11 to A20 (`work/build/app-kit/plates/a11.json` to `a20.json`), for Engineer A or the main session.** The kit hashes `phase3_ch13_build.py` and `phase3_ch15_build.py` as inputs of every atlas page plate, A11 to A20 (`atlas_figures.py` imports chapter 15's generator, which imports chapter 13's). Item 8's edit to `phase3_ch13_build.py` therefore makes the strict build warn 41 times, "the kit's plate A1x is older than 1 of its inputs (phase3_ch13_build.py)", and exit 1, with the page otherwise exactly as expected (00:18 UTC). Items 6 and 7 edit `phase3_ch15_build.py` and will do the same. Suggested: rerun chapter 21's run order (V33) once, after items 6, 7 and 8 have all landed, and prove the plates' drawings unchanged apart from item 6's case. I did not run the kit: its plates are not my files. Update 00:49 UTC: all three have landed; Engineer A's notes say chapter 21's run order waits for item 7, which is done

## Not fixed

| Code | Source | Where | What is wrong | Suggested fix | Why not made | Status |
|---|---|---|---|---|---|---|
| ED13b-1 | Editor, item 2's words | Hinge headlines drawn before DR-330 with a red B on Newsprint (the light theme) and no keyline, in the editor's approved chapters 01 and 02: `s-01-18-correct`, `s-01-18-failure`, `s-01-19-correct`, `s-01-19-failure`, `s-01-20-correct`, `s-01-20-failure`, `s-02-27-correct`, `s-02-27-failure` (`amp_h()` in `guide_editor_common.py`; `.ed` plates take the page's surface, so Newsprint in the light theme and Charcoal in the dark). Chapter 04's are Engineer A's EA13b-1. A09's headline holds no B (Engineer A's notes), so chapter 20 has none | With Rule 04.3's new row, each of these plates shows a hinge headline drawn the way its own guide now says is wrong on Newsprint: a rule and its demonstration disagree | Draw the keyline on B in the light theme through `amp_h()`, the same 1 px Charcoal edge as `s-04-3-correct`, none in the dark theme; failure plates keep the reason they fail; then the editor's chain (`guide_editor_build.py`, `stage_b_identity_ch01.py`) | Chapters 01 and 02 are approved, and DR-330 names Rule 04.3's plate, the proofs' link card, A01 and hinge headlines built from now on; these were built before, so they need Dustin's word by name, with EA13b-1 | Open, for the main session to put to Dustin |

## Tested

- Item 8: `guide_editor_build.py` and `stage_b_identity_ch01.py` exit 0 with the editor's checks (locked lines exact, H11's code check, fillers); `phase3_ch13_build.py` exit 0 with its checks; a SHA-256 list of every file under `work/build/guide/` before and after each run (one file moved each time); `git diff --stat` and `git diff` of both chapter files; `phase3_ch14_build.py --check` 99 of 99; a strict build to scratch (00:18:17 to 00:18:32 UTC): 14,444,740 bytes, 22 chapters, 409 rules, 766 specimens, exit 1 on 41 warnings, every one "plate A11 to A20 older than phase3_ch13_build.py" (see Requests); a line diff of that page against the opening build (the two rows and the colophon's time); chapter bytes from both builds' reports.
- Decision codes on the page: a script over every chapter JSON (no DR code in any field) and a grep of every specimen and the shell (DR codes only in code comments).
- Item 2 and 4's words: a script check for em and en dashes, the listed fillers and corporate verbs, hedges, decision codes and "not" (none), with word counts; the board's pictures for Rules 01.16, 13.2, 15.16, 04.3 (DD10-NF1) and Rule 20.7 at 390 px (C11-1) read at true size.
- Item 7: `phase3_ch15_build.py` exit 0 with its checks; a SHA-256 list of all 22,037 files under `work/` before the run and inside the same lock after it (one file moved); the chapter JSON diffed field by field against my copy from before the run (one line); `phase3_ch14_build.py --check` 99 of 99; two strict builds to scratch under one lock, before and after, compared chapter by chapter from their reports (chapter 15 +93 bytes, the rest equal); the sentence found once in the after page, in place.
- Item 2's words read back from the built `04-ampersand.json` and `manifest-identity.json` after Engineer A's run: the spec row, the caption clause and the alt, word for word.

## Not tested

- The strict build at exit 0: it waits on the rebuild of plates A11 to A20 (Requests).
- How Rule 04.3's new words sit on the built plate: Engineer A places them; I did not run chapter 03's chain.
- The line words for item 4 in place: Engineer A's layout lands after Engineer M's C1.
- No browser was opened for these items.

## November 28, editor 2

Editor 2 (oa-editor), chat 13b, November 28, 2026, started 23:00 UTC (read with `date -u`), after the first editor's run ended in the container restart. Work: every word a reader meets in chapters 22 and 23, in the word fields of `phase4_ch22_build.py` and `phase4_ch23_build.py` (both mine from the design director's 22:59 UTC hand-over), the data lead's word faults, the accessibility lead's AL-26, AL-31, AL-32, AL-45 and AL-46, and Engineer S's "Composed" list. Scratch: `/tmp/claude-0/-home-user-Dustin-s-Command-Center/8ef25629-e16e-52f8-8c11-3387b872b013/scratchpad/c13b/editor-2/`.

### Where I am

23:04 UTC. Read the role file, CLAUDE.md, chapter 02's writing rules, the brief (1, 2, 3.3, 4), the Master Brief's sections 3, 15, 18 and 23, my predecessor's notes, design director 2's "Words for", the specifications file (DD-3, sections 0 to 14), the data lead's rulings, sign-off and Requests, the accessibility lead's rulings AL-25 to AL-52, the research lead's F7, F8, R-3 and R-6, Engineer S's notes and "Composed" list, both generators whole, and the renderers' reads of each key (`substack.mjs`, `email.mjs`, `social.mjs`; Engineer S's new run is editing them now, so I touch none). Copies of both generators and their `--page-words all` from before my turn are in my scratch (`before/`).

23:24 UTC: words done in both generators; both written; the kit's plates now wait on Engineer S (Requests).

### Routine calls

- D4-xxx | The post's typed title is a hinge headline, "Civic groups and their payrolls", and the share image sets it as "Civic groups" over "& their payrolls." (557 px of the card's 582 at 80 px, by the chart kit's metrics) | AL-43 puts the post's own title on the share image, and Rule 22.4's plate then shows the "and" it teaches; "& the payroll count." ran 690 px
- D4-xxx | The post's lead defines the industry by its code's own words, "the civic and social interests of their members", with four of its ten listed examples (alumni associations, parent-teacher associations, fraternal lodges, veterans' membership organizations), and defines a location in note 1's words | SO-1: examples from NAICS 813410's definition; "neighborhood association" is not on its list. census.gov refused the read (HTTP 403, 23:05 UTC), so the words come from naics.com's reprint of the definition (Not fixed, ED2-NF2)
- D4-xxx | The post's section after the chart introduces the step (AmeriCorps, what it funds, what it asks) and does not repeat note 2 | `substack.mjs` prints S28's note 2 word for word after the chart from the spec itself (DL13b-1), so a body under "What the count leaves out" would say it twice
- D4-xxx | The post's step and button read from `STEP`: "Comment to AmeriCorps on its application questions by December 29, 2026, at Regulations.gov, docket CNCS-2026-0364." and "Comment to AmeriCorps at Regulations.gov" | R-3, the comment form the notice prefers; Rule 22.5's builders now say to check the date before a post goes out
- D4-xxx | Both welcome emails end on the FDA's NAC comment step (open until January 19, 2027), and Rule 22.3 says to change the step when its date passes; neither says how often an issue comes | DD-1 2.8 asks one dated step; the FDA's stays open longest of the chapter's two; no publishing cadence is set anywhere I can read, so I print none (ED2-NF4)
- D4-xxx | The imported email says "The Unsubscribe link at the foot of every email takes you off it" in place of the draft's "One click" | No page read today says Substack's unsubscribe takes one click
- D4-xxx | The working email: subject "Newspaper publishers’ staff since 1998, and an FDA rule open for comment" (the `<title>`, AL-26); headline "Newspaper publishers employed fewer than a quarter as many people in 2023 as in 1998"; kicker "Explainer · Newspapers"; dek with both counts read from `PAPERS_*`; body note 2's words, online-only news sites named; link words "Read the explainer on newspaper publishers’ staff", "Unsubscribe from these emails", "Choose which emails you get" | SO-2's four faults and AL-32 (each link's words say where it goes; no two links share words and differ in address); "jobs" never names the count (DL13b-2)
- D4-xxx | The email's last story prints chapter 20's approved "What the record shows" in three shorter paragraphs, its quotations and page numbers word for word, and drops the draft's line on comments received | The draft read the rule's comment line out of its 2022 context (the docket file's November 23 correction, NB-3); Rule 01.22 asks each side at the length the record holds
- D4-xxx | No decision or review code prints in either chapter: DR-116, DR-210, DR-211, DR-268, DR-330 and DR-342 in basis lines become the approval in words with its date ("the avatar our founder and editor approved on November 7, 2026"), and "AL-31" becomes "set by our accessibility lead" | H11 and my predecessor's finding that no approved chapter prints a code; chapters 20 and 21 name approvals this way
- D4-xxx | Basis and source lines say "read again November 28, 2026" only for pages research lead 2's rereads list | DR-292; a reread I cannot point to is not claimed
- D4-xxx | A35's headline is "A bill in January & a law by May." (typed `['A bill in January', 'a law by May.']`) | DL13b-7 bars "vote"; the ruled stand-in "Filed in January & law by May." with its articles restored, the same facts
- D4-xxx | A35 slide 2 reads "S. 146, the TAKE IT DOWN Act, was introduced in the Senate." in the passive | SO-5: the record file names no sponsor, so no actor can be named
- D4-xxx | A35 `place` is "Slide {n} of {total}", and a new `square_place`, "{n} of {total}", holds X's squares' words | DL13b-7: slides say "Slide 2 of 6", squares "2 of 4" of the pictures; one key cannot serve both (Requests)
- D4-xxx | A37's card: kicker "Explainer · Business applications", headline "Applications rose" over "in every state." (872 and 700 px of A09's 1,056 at 110 px), alt in A09's form; post 253 characters, a link at 23 makes 277 | DL13b-9; S24's figures come from its own title, read with a stop; "new businesses", "opened" and "startups" never appear
- D4-xxx | A34's full alt names every word the card prints (evidence line, title, axis marks, the two labels, the all-states line, the open dots' key, the note, the source line with its credit) and reads 318 from the data with a stop against S95's post words | SO-4's word fault and DL13b-11
- D4-xxx | View alts are keyed by view (`view_alts`), with A35's short alts in `view_alts_short`; size and measure tags sit in each application's `tags`; overlay labels in `FRAME['overlay'][id]`; a tag or label that holds `{w}`, `{h}` or `{col}` takes the number the renderer draws | Engineer S's "Composed" list asks these keys; one string a view keeps the plate's words hash per application
- D4-xxx | "the studio’s estimate, not measured" stays as the frames' status label | A label may be a phrase (chapter 02's scope); the two words say what a reader would otherwise ask
- D4-xxx | Rule 23.3's table head gains "Full alt" as the third of four columns | DD-3's Words for; every post now has a full alt
- D4-xxx | Chapter 23's `FRAME['measured']` reads "measured on a public Threads profile, November 25 and 28, 2026" | Research lead 2 measured the profile again at 22:09 UTC today
- D4-xxx | The post's kicker keeps "Explainer · Taking part" | DD-1 3.1 and Rule 22.4's specification row name it; it names the post's subject, which ends on a step, and the post's words never read the count as taking part (DL13b-1)
- D4-xxx | A23's view key `'2688'` becomes `'3180'` in Rule 22.2's placement and in `VIEW_WORDS`, with the file's size in words | The main session's message (23:09 UTC); the one layout line I touched

### Done

**Words done, 23:24 UTC** (the line also heads this file). Both generators' WORDS sections are rewritten whole (`work/build/scripts/phase-4/phase4_ch22_build.py`, `work/build/scripts/phase-4/phase4_ch23_build.py`); outside them only A23's view key moved (diffed against my copies from 23:04 UTC: the head of each file 0 lines, the tail 1 line in chapter 22, 0 in chapter 23).

- **Chapter 22:** the intro (it names AmeriCorps' step beside the FDA's), groups, opener, related chapters (03 names L1 on the welcome page), sources (Substack read again November 28, the studio's live measures, Substack's web code for the fonts, FR Doc. 2026-22216 from `STEP`); `FRAME` with `measured_live` and `overlay`; every application's words with `view_alts` and `tags` (A22 to A29); A26's post (title, subtitle, kicker, lead, section head, two paragraphs, step, ask); A27's kicker and hinge headline; A28's welcome page, the free and the imported emails, and `not_used`; A29's subject, preview, lead, last story, footer, images, `slots` and nine view alts; Rules 22.1 to 22.11 with DD-3's facts (R-2's fonts, the 3,180 by 288 wordmark at Wordmark size 24, L1 on the 1,360 by 630 welcome image, the still at 327 px with its sizes, the reading guide and note 2, the sign-off 24 px inside the square, the footer on Newsprint, the ask at 12 by 16 px, the footer's Stone line); `EXTRA_COVER` (1,920 by 640, the centered 320 px band, no cover on a phone); `VIEW_WORDS`.
- **Chapter 23:** the intro, groups, opener (four posts in the grid, no band line), sources; `FRAME` with `overlay`; `PROFILE` (bios 114, 76 and 76 characters; X's repeats the tagline); A30 to A37's words with `view_alts`, `view_alts_short` and `tags`; A33's ruled context and short source lines, full and short alts, and post words; A34's full and short alts; A35's headline, slides, `record`, `never`, `place`, `square_place`, post words, and a full and short alt for every slide and square; A36's figure lines in the title's order; A37's post, `link_words`, `card_kicker`, `card_headline`, `card_alt`; Rules 23.1 to 23.10 with DD-3's facts (Substack's 40 and 32 px, X's rows, four posts in the grid, the portrait on Instagram, the story's source line, the tracker at the record's end).
- **The data lead's word faults, each cleared:**
  - A26: the title names no towns ("Civic groups and their payrolls"); the lead's examples are four from NAICS 813410's own list (Routine calls).
  - A29: the headline is past tense with its years; the dek says "paid employees" and reads both counts; the kicker's topic is "Newspapers"; the body names "news sites that publish only online"; the preview reads 91,350 from the data.
  - A33: the context and both short source lines are the ruled words in the generator, so `ruled()` no longer fires; X's post names the set in years and carries "A count of laws, short or long." (219 characters, 243 with its link); Threads' carries "Some state rates cover only larger employers." (331); "charted" is gone.
  - A35: the headline holds no "vote"; "Slide {n} of {total}"; slide 2 "introduced in the Senate"; slide 3 names the Committee on Commerce, Science, and Transportation and says it held no hearing and no vote; slide 4 "two-thirds of those voting"; slide 5 "it became Public Law 119-12"; the post says "The Senate recorded no vote" (444 characters); slide 1's line under the tracker is `never`.
  - A36: the figure lines in the title's order, each with its measure, state and date, the figures read (`RATE_MA`, `RATE_MS`).
  - A37: the post carries "An application is a filing for a tax ID; many never hire." with the publisher; its card is S24's page card (DL13b-NF2's words side).
  - A34: the full alt names the card's own words, its figures as the card prints them.
- **AL-26:** the subject names both stories and is the file's `<title>` by the renderer. **AL-31:** the plain-text part, simulated from my words in the renderer's order (42 lines, 3,593 bytes), keeps every paragraph on one line and every link as words, a colon and its address; the one gap is ED2-NF1. **AL-32:** six link words, none generic, none shared across two addresses, Regulations.gov named. **AL-45:** a full and a short alt for every image post, card, slide and square (full alts 324 to 868 characters, all under 1,000), the story none, the identity pictures the guide's alt only. **AL-46:** X 243 and 277 characters with links, Threads 331 and 444, Instagram 267; no hashtag, emoji or styled letters; every bio 150 or fewer.
- **Engineer S's "Composed" list:** every view of A22 to A37 has an alt (`view_alts`, or the application's `alt` where the view is the export); every overlay label, size and measure tag, A29's address slots, the ruled forms, A35's `never`, A37's post words and card words are written into keys. The switch keeps the kit's "Show the safe areas".
- **Generators run** under the lock: `--check` and the write for both at 23:22:36 to 23:22:37 UTC, chapter 22 again at 23:23:08 to 23:23:09 UTC, each exit 0, 0 waiting (11 rules and 25 specimens; 10 rules and 21 specimens). Files moved (`git diff --stat`): the two generators, the two chapter files, the two manifests and 13 specimens (`s-22-2-correct`, `s-22-3-correct`, `s-22-cover`, `s-22-4-failure`, `s-22-5-failure`, `s-22-8-failure`, `s-22-10-failure`, `s-22-11-failure`, `s-23-2-failure`, `s-23-3-correct`, `s-23-7-failure`, `s-23-9-correct`, `s-23-10-failure`), all chapter 22 and 23 outputs.
- **Bytes**, from two strict builds to my scratch: chapter 22 329,380 in Engineer S's build of 23:08 UTC and 337,711 in mine of 23:23:18 UTC (+8,331; allocation 386,000, 48,289 to spare); chapter 23 340,391 and 345,525 (+5,134; allocation 875,000); the page 14,210,452 and 14,223,917. The frames in both builds still carry the old words, so these move again when the kit rebuilds.

### Requests

- **Engineer S (through the main session), `renderers/substack.mjs`, `email.mjs`, `social.mjs`:** read the new keys in place of each `composed()` stand-in, then rebuild A22 to A37, then both generators and the strict build. Every plate A22 to A37 is stale by its words hash (51 warnings in my strict build, every one "older than its words in phase4_ch2x_build.py", no other warning). Keys, by `--page-words`:
  - Chapter 22, every entry: `frame.measured_live`; `frame.overlay.A22` (`circle`, `b`), `.A23` (`capitals`, `sides`), `.A25` (`clear`, `minimum`), `.A26` (`column` with `{col}`, `square`), `.A27` (`landscape`, `square`, `thumbnail`, `portrait`), `.A29` (`body`, `content` with `{w}`, `screen`).
  - A22 to A29: `view_alts[view key]`; `tags`: A22 `substack-sizes`, `x-sizes`, `threads-sizes`, `instagram-sizes` (each a list, largest first); A23 `header-1440`, `header-390`; A25 `email`; A26 `screen`; A27 `square`, `landscape`; A28 `page` (with `{w}` and `{h}`, the image as drawn in Substack's box). A29 `slots` (the five addresses).
  - Chapter 23, every entry: `frame.overlay.A30` (`crop`, `footprint`, `box`), `.A34` (`grid`, `cell`), `.A35` (`grid`, `margin`, `band`), `.A36` (`top`, `bottom`, `sides`).
  - A30 to A37: `view_alts[view key]`; A35 `view_alts_short`; A34 `alt_short`; A35 `square_place` for X's squares (until it is read, the squares print "Slide 2 of 4", since `place` now reads "Slide {n} of {total}"); `tags`: A30 `profile`, A31 `card` (with `{h}`) and `measured`, A32 `profile`, A35 `x-grid`, A37 `x-card`, `threads-card`.
  - `email.mjs`, `plain()`: write "(Illustrative)" after each address on the stand-in domain in the plain-text part, as the HTML's worded slots carry the label (DR-308, AL-31; ED2-NF1).
- **Design director or the main session (layout, `phase4_ch22_build.py`'s `FOOT` and `s22_10_failure`):** the failure plate still draws the footer on Charcoal, where DD-3 moved the working email's footer to Newsprint, so the plate now differs from the correct one by its ground as well as its fault; draw it on Newsprint under the hairline (ED2-NF3).
- **Research lead:** read NAICS 813410's definition and its illustrative examples on census.gov, which refused me (HTTP 403, 23:05 UTC), and confirm the four examples and the quoted phrase in A26's lead (ED2-NF2).
- **Data lead:** your word faults read again on the rebuilt frames (SO-1 to SO-7), and a look at A37's card words and A34's full alt.
- **Accessibility lead:** AL-26, AL-31 and AL-32 on the rebuilt email and its `.txt` part; AL-45 and AL-46 on the rebuilt specs.

### Not fixed

| Code | Source | Where | What is wrong | Suggested fix | Why not made | Status |
|---|---|---|---|---|---|---|
| ED2-NF1 | Editor 2 | A29's plain-text part (`email.mjs`, `plain()`) | The five stand-in addresses on oathandaction.org print without the Illustrative label, where DR-308 asks the label beside the address | Engineer S writes "(Illustrative)" after each stand-in address in the `.txt` (Requests) | Renderer code | Open |
| ED2-NF2 | Editor 2 | A26's lead | The industry definition and examples come from naics.com's reprint of NAICS 813410; census.gov refused the read | The research lead confirms them on census.gov | No official page opened to me | Open, for the research lead |
| ED2-NF3 | Editor 2 | `s-22-10-failure` | Its footer is Charcoal while the correct email's is Newsprint (DD-3), so the plate shows two differences | Draw the failure's footer on Newsprint (Requests) | Layout code | Open |
| ED2-NF4 | Editor 2 | A28's welcome emails | DD-1 2.8 orders a line on how often an issue comes; no cadence is set | Our founder and editor names one, and the line goes after the pillars | No fact to print | Open, a question for Dustin at board 2 |
| ED2-NF5 | Editor 2 | Plates A22 to A37 | They print the stand-ins until Engineer S wires the new keys, and all 15 are stale by their words | Engineer S's Requests above, then the kit rebuild | Renderer code; the kit is not mine to run | Open |

### Tested

- `phase4_ch22_build.py --check` and `phase4_ch23_build.py --check` under the lock after each round of edits (23:14:47, 23:19:09, 23:20:21, 23:22:36 and 23:23:08 UTC): exit 0, 0 waiting; their own word checks (`check_copy`, `check_chapter`, `check_limits`) pass, and the generators' stops hold (S29's counts, `STEP`, the docket, S95's rates with the new all-states read, S24's title).
- Both generators written under the lock (23:22:36 to 23:23:09 UTC, exit 0); `git diff --stat` lists only the files under Done.
- A diff of each generator against my 23:04 UTC copy outside the WORDS section: one line moved (A23's key).
- `--page-words all` from both, read for every key above; a script checked every slide's and square's full alt holds the words the slide prints (name, "Step n of 6 · date", what happened, the record line, the place), both one-figure cards' alts every word of the card, and the story's alt both figure lines: none missing.
- Lengths by script: posts, bios, name, handle, every full and short alt, each inside its limit (figures under Done).
- A pattern scan by script over every string in both WORDS sections (15,837 words): em and en dashes 0, fillers 0, corporate verbs 0, hedges 0, decision or review codes 0, straight quotes 0, exclamation marks 0, inflated adjectives 0, throat-clearing openers 0; the 95 "not", "no" and "never" hits read one by one, and the four corrective negations among them rewritten.
- Locked lines by script over both chapters and both page-word sets: the tagline 29 times exact plus X's header in its two approved lines; the reader promise 36 times exact; the pillars in order.
- The plain-text part simulated from my words in `plain()`'s order (my scratch, `plain-sim.txt`).
- Text widths from the chart kit's metrics for the share card's and A37's headlines and kickers.
- Strict build to my scratch under the lock, 23:23:18 to 23:23:42 UTC: exit 1 on 51 warnings, each a plate older than its words; 14,223,917 bytes, 24 chapters, 430 rules, 812 specimens.
- A full read of every rule, caption, alt and page word I wrote, against chapter 02's rules.

### Not tested

- The words in the kit's frames and exports: the kit was not run (the brief), so no frame or export carries them yet, and no renderer reads the new keys yet.
- The plain-text part and the HTML as the renderer writes them; I simulated the `.txt` from its code.
- census.gov's own NAICS page (refused); the regulations.gov comment form for CNCS-2026-0364 (not opened).
- How the words read aloud to real readers; triplets, parallel runs and setup lines were checked by reading, which no script can rule out.
- No browser opened.
