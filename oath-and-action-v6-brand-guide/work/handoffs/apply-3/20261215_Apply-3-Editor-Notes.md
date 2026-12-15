# Apply 3: the editor's notes

Oath & Action Brand Guide, Edition 06. December 15, 2026. Written by the editor (ED) for the three engineers, the data visualization lead and the main session.

How to read the tables. Each row says where the words go (the rule and row, or the page and part, with the file and the key or line), what stands there today, and the new words, exact and final. Type the new words as they stand between the bars, with curly quotes and apostrophes as shown. A row marked **WAITS ON** names the fact, the spec or the answer it waits for. A row marked **FINAL** will not move unless a ruling or a spec changes its form, and I say so under Status if one does.

Locked lines, quoted exactly wherever a row uses them (chapter 02, Rule 02.23's table):

- Tagline: “A country that answers to its people.”
- Mission: “Help people understand and improve the rules that shape their lives.”
- Reader promise: “We explain how a decision is made and give you a practical way to take part.”
- Editorial commitment: “Clarity is our duty. Action is our promise.”
- Pillars, in order: Explain, Track, Connect, Act.

## Status

- 21:04 UTC: notes file started.
- 21:11 UTC: “Words for EI”, set 1 (I1 to I30, stage 1) and “Words for EV”, set 1 (the script, the two cue lists and V1 to V12) are in. EI and EV may type every row marked FINAL. Three EI rows wait on the design director’s plate spec (I10, I11) or on EI’s own run of the likeness test (I29). The two blocking tables come first: “Words for EI” (stage 1) and “Words for EV”.

## Words for EI

Stage 1 rows first (set 1). Each is FINAL unless its State cell says what it waits on. Your generators hold straight apostrophes in some files and curly ones in others; type each row in the file's own form, and the build curls them as it does today. No spec row ends in a full stop, as today.

### EI, set 1: stage 1, the rule rows (written 21:10 UTC)

| # | Where the words go | Today | New words | State |
|---|---|---|---|---|
| I1 | Rule 12.7, specification row “Place” (DR-486). `stage_b_ch12_systems_build.py`, lines 569 to 570 | Top right of the view’s header; hidden on phones in the atlas, where the breadcrumb carries it | Top right of the view’s header; in the atlas, at the breadcrumb row’s right end, and under it on a phone (Rule 21.1) | FINAL, word for word from DR-486. Its one twin is the built `12-graphic-devices.json`, which your run rewrites. Nothing else in Rule 12.7 moves |
| I2 | Rule 18.21, row “Thumbnails” (DR-490, register row A2-EA-8). `stage_c_ch18_build.py`, lines 1318 to 1321 | ... and Enter or Space turns to that page, with focus kept on the button | ... and Enter or Space turns to that page, with focus kept on the button; each button shows its page’s number under its thumbnail, and the button of a page in view carries a 3 px bar along its lower edge | FINAL. One clause after a semicolon; every word before it stays. The facts are Engineer A’s (Apply 2 notes, the quick check’s mends `controlNames` and `stateCues`) |
| I3 | Rule 04.8, title (B29; the creative director’s verdict: the title changes too). `stage_a_identity_chapters.py`, line 452 | Crop a large B off the bottom-right corner only. | Crop a large B through the bottom edge at the right, and keep its beak inside. | FINAL |
| I4 | Rule 04.8, the rule’s first sentence (FE2-03). Line 453. The paragraph’s other three sentences stay | On a cover or a section opener, a large B may run off the bottom-right corner with 25 to 40 percent of its ink outside the frame. | On a cover or a section opener, a large B may sink through the bottom edge at the right of the page, with 25 to 40 percent of its ink outside the frame and its beak inside. | FINAL, FE2-03’s words |
| I5 | Rule 04.8, a new specification row after “Inside the frame” | (none) | Label: The beak. Value: Inside the trim, whole. The trim may take the tail and the foot of the bowl | FINAL, FE2-03’s words |
| I6 | Rule 04.8, the correct plate’s description (line 456) | A half-letter report cover at true size, 5.5 by 8.5 in, with B cropped off the bottom-right corner. | A half-letter report cover at true size, 5.5 by 8.5 in, with B sunk through the bottom edge at the right and its beak inside the trim. | FINAL if the plate draws it so; read it against the design director’s plate spec |
| I7 | `s-04-8-correct`, alt (`stage_a_identity_s04.py`, lines 587 to 588) | ... and a very large Charcoal ampersand B running off the bottom-right corner. Illustrative. | ... and a very large Charcoal ampersand B at the bottom right, sunk through the cover’s bottom edge with its beak whole inside the trim. Illustrative. | FINAL if the plate draws it so. The plate’s `notes` are your record: give the new measures as built (the right trim’s place in B’s units, the bottom trim’s, the share of ink outside), and drop the clause that says the beak “sits wholly outside” |
| I8 | Rule 04.8: the rows “Corner” (Bottom right), “Outside the frame”, “Inside the frame”, “Color” and “Text”, the why, the failure description, the builders line, and `s-04-8-failure`’s alt | (as they stand) | No change. B still stands at the bottom right, and each row stays true with the beak inside | FINAL. If the failure plate’s cover is redrawn, its words still hold: the crop moved up behind the title |
| I9 | Rule 12.2, specification row “Crop” (FE2-03). `stage_b_identity_ch12.py`, lines 427 to 428 | Where an edge cuts B, it cuts through strokes the eye can follow, with no piece of B left alone at the edge and no curve grazing it (Rule 04.8) | Where an edge cuts B, it cuts through strokes the eye can follow, with no piece of B left alone at the edge and no curve grazing it, and B’s beak stays inside the page (Rule 04.8) | FINAL |
| I10 | Rule 12.2, the correct plate’s description (lines 419 to 420) | A report page on Newsprint and a section opener on Charcoal at true size, each with B in its open right margin, running off the right edge, which cuts through B's loop and crossing stroke. | A report page on Newsprint and a section opener on Charcoal at true size, each with B in its open right margin, sunk through the page’s foot with its beak inside. | **WAITS ON** the design director’s plate spec: these words hold if the watermark leaves by the foot. If the spec keeps it leaving by the right edge with the beak inside, type: “... each with B in its open right margin, where the right edge takes B’s tail and leaves its beak inside.” |
| I11 | `s-12-watermark-correct`, alt, its first sentence on B (lines 174 to 176) | ... and a very large ampersand B in Charcoal at 8 percent in the open right margin, running off the page's right edge, which cuts through its loop and its crossing stroke. | ... and a very large ampersand B in Charcoal at 8 percent in the open right margin, sunk through the page’s foot with its beak whole inside the page. | **WAITS ON** the same spec. The other form: “... in the open right margin, where the page’s right edge takes its tail and leaves its beak whole.” The alt’s other sentences stay |
| I12 | Rule 12.2: the rule’s paragraph, the why, the rows “Size” and “Never”, the builders line, the failure plate’s words | (as they stand) | No change. “It may run off the page’s edge” and “it may run off any edge” stay true under the Crop row | FINAL |
| I13 | Rule 12.4, the correct plate’s description (lines 481 to 482) | The Report 3 cover at true size, signed with the large crop of B off its bottom-right corner, clear of the words. | The Report 3 cover at true size, signed with the large crop of B, sunk through its bottom edge at the right with the beak inside, clear of the words. | FINAL if the plate draws it so |
| I14 | `s-12-pattern-correct`, alt, its second sentence (lines 336 to 337) | A large Charcoal ampersand B runs off the bottom right corner, cut by the cover's right edge and its foot. | A large Charcoal ampersand B stands at the bottom right, sunk through the cover’s foot, with its beak whole inside the right edge. | FINAL if the plate draws it so. The alt’s first and last sentences stay |
| I15 | Rule 12.4: the rule’s paragraph, the why, the rows (“Crop of B: A cover or a section opener, bottom right, at Rule 04.8’s measures”), the builders line and the failure plate’s words | (as they stand) | No change | FINAL |
| I16 | Rules 03.4 and 04.1, the sentence on dense screens and print (B30, FE2-01). Rule 03.4: after the rule paragraph’s last sentence (“... names nothing on its own (Rule 04.6).”), `stage_a_identity_chapters.py`, line 251 | (none) | The wordmark’s 16 px and 24 px masters are drawn for screens that give each CSS pixel one device pixel. On a denser screen, 1.5 device pixels to the CSS pixel or more, as most phones are, and in print, place the display master at every size from 16 px tall. | FINAL in words. **Read the note under this table before you type it in stage 1** |
| I17 | Rule 04.1, after “Place the one whose range holds your height.” (line 354) | (none) | The 16 px and 24 px masters are drawn for screens that give each CSS pixel one device pixel. On a denser screen, 1.5 device pixels to the CSS pixel or more, as most phones are, and in print, place the display master at every size from 16 px tall. The end mark keeps the drawings Rule 04.6 sets. | FINAL in words, with the same note |
| I18 | Rule 03.6, where it repeats the masters: the rule’s paragraph, after “... and under 24.375em, 390 px, from the 16 px master.” (line 285) | (none) | On a dense screen each of those two widths draws the display master at the same height (Rule 03.4). | FINAL in words, with the same note. The rows’ widths for a dense screen (the display master is narrower than a pixel master at one height) are stage 2 rows, since they follow the drawing as built |
| I19 | Rule 04.7, a new specification row after “B's height” (FE2-10) | (none) | Label: B’s position. Value: Centered left to right by its box and raised 2 percent of the tile, because B’s ink sits low in its box | FINAL. The rule’s plate draws the tiles, so its tiles rise with the row, or the row and its plate disagree: say under Status which you did |
| I20 | Rule 08.2, a new specification row after “Once in a view” (FE2-16) | (none) | Label: Never a control. Value: The lockmark is never a link, a button or a menu icon. Many apps use nine dots for a menu, so give the lockmark no pointer and no hover state, and draw no control near it with dots | FINAL, FE2-16’s words. I read the masthead’s code set: its home link holds the wordmark alone, so the row is true of the guide and the kit as built. The accessibility lead rules on the row; if the ruling changes a word I say so under Status |
| I21 | Chapter 03’s introduction, two sentences at the end of its first paragraph, after “... the three by three grid of nodes that chapter 08 explains.” (line 186) | (none) | The wordmark and ampersand B carry the brand. Start with four lockups: the wordmark, the masthead, the stacked lockup and the monogram. | FINAL. The first sentence is my repair of FE2-08’s (its colon held the point back, W06); the second is the finding’s |
| I22 | Chapter 03’s opener, the plate’s labels (FE2-08). `stage_a_identity_s03.py`, `s_03_opener()`: each tag is the name, then the code in parentheses | L1 Wordmark; L8 Monogram; S1 Stacked; L4 Monogram and tagline; L3 Horizontal with the lockmark; L7 Section masthead; L5 Wordmark and tagline | The first four, in this order: Wordmark (L1); Masthead (L3); Stacked (S1); Monogram (L8). Then, under a hairline, the label: For taglines and sections. Under it: Monogram and tagline (L4); Wordmark and tagline (L5); Section masthead (L7) | FINAL in words; the order and sizes are the design director’s spec. The fresh-eyes builder found that “smaller” holds for L7 alone (L4 and L5 stand at their minimums), so no word here says smaller |
| I23 | Chapter 03’s opener, caption (line 184), its first sentence | The lockups at true size, drawn from the masters in Rule 03.2's plate. | Four lockups to start with, then the three for taglines and sections, each at true size from the masters in Rule 03.2’s plate. | FINAL. The caption’s second sentence, on the phone and L6, stays |
| I24 | `s-03-opener`, alt (lines 374 to 377) | The lockups at true size on Newsprint, each with its name, two to a row: L1, the wordmark, beside L8, the monogram; S1, ...; L3, ... beside L7, .... Where the column is wide enough, L5 follows: the wordmark over the tagline. | The lockups at true size on Newsprint, each with its name. First, the four to start with: the wordmark, L1; the masthead, L3, the wordmark with the lockmark at its right; the stacked lockup, S1, OATH & over ACTION on two flush-left lines; and the monogram, L8. Under a hairline and the label For taglines and sections: L4, the monogram, a hairline and the tagline; L7, the wordmark, a hairline and the word TRACK; and, where the column is wide enough, L5, the wordmark over the tagline. | FINAL if the plate draws them in that order; “two to a row” leaves unless the spec keeps it |
| I25 | Rule 10.9, a seventh group (FE2-22). The rule’s list: a new paragraph after the paragraph on the three reform drawings and before “Bill and State house have no drawing.” (`stage_b_ch10_build.py`, line 1445) | (none) | Explain and Education both draw an open book under rays. Explain has the rays alone, and Education sets a light bulb among them. In a view that holds the pillar row, set Education’s word alone. | FINAL. Read against the icon set’s own inventory (`20261110_Civic-Line-V6-Inventory.json`, the `construction` lines of CL-019 and CL-068): Explain, “Three short rays rise above the central valley”; Education, “A small lightbulb rises out of the book’s central valley ... multiple short rays around its upper half”. The research lead’s F6 reads the same sheet |
| I26 | Rule 10.9, the sentence on lists (FE2-23), a new paragraph after I25’s | (none) | In a list or a menu at 24 px, count the rows that would carry a page or a card. Where three or more would, set every row’s word alone. | FINAL, FE2-23’s words |
| I27 | `s-10-9-correct`, the one new row: a seventh entry in `LOOKALIKES` (line 111), the pair CL-019 and CL-068 | (none) | Both draw an open book under rays. Explain has the rays alone, and Education sets a light bulb among them. | FINAL. The entry’s form is the six before it: the two words, then what tells them apart |
| I28 | Rule 10.9, the correct plate’s caption (line 1470) | Six groups to check, each with what tells its drawings apart and their outline likeness at 24 px, then ... | Seven groups to check, each with what tells its drawings apart and their outline likeness at 24 px, then ... | FINAL. The alt counts its own groups |
| I29 | Rule 10.9, the why’s third sentence (line 1452): “The six groups of neighbors all score under that, and their risk lies in the subjects, since ...” | The six groups of neighbors all score under that, and their risk lies in the subjects, ... | If your run of the likeness test puts Explain and Education under the flag: “The seven groups of neighbors all score under that, and their risk lies in the subjects, ...”. If the pair scores at the flag or over it: “Six of the seven groups of neighbors score under that, and their risk lies in the subjects, since ... Explain and Education score {figure}, so their risk lies in the drawings too.” | **WAITS ON** your run of the test on the pair. FE2-22 measured 0.95 by its own measure and did not run the studio’s test, so no figure prints until yours does |
| I30 | Rule 10.9, two new specification rows after “One shape at 48 px and under” | (none) | Label: Explain and Education. Value: In a view that holds the pillar row, set Education’s word alone. Label: A list at 24 px. Value: Where three or more rows would carry a page or a card, set every row’s word alone | FINAL |

**A note on I16 to I18, for you and for the main session.** D5-573 puts these three sentences in stage 1 and the second wordmark drawing in stage 2. Between the two, the guide’s own masthead and the kit’s still draw a pixel master on a phone, so the rule and its nearest example disagree until the masters land. The sentence is true of nothing wrong; it asks for what stage 2 builds. I have written it so it needs no change in stage 2. Two things I changed from FE2-01’s words, both for a builder: Rule 03.4’s sentence says “the wordmark’s” masters, since that rule’s lockmark masters follow Rule 08.1 and C1 keeps the lockmark’s 16 px master on every screen; and both sentences give the threshold in figures, 1.5 device pixels to the CSS pixel, which is the media query FE2-01 names. Rule 04.1 adds one sentence for the end mark, whose drawings Rule 04.6 sets by screen already. All three are listed under “For the board”.

## Words for EV

### EV, set 1: the script with the docket number spoken, and every twin (DR-487; written 21:11 UTC)

**What changes.** One sentence of the script grows, and nothing leaves it. Sentence 13, “Go to Regulations.gov.”, becomes the end frame’s own place line, “Go to Regulations.gov, docket USBC-2026-0760.”, so the voice now says every word the end frame shows. The script runs 183 spoken words in 69 seconds, 159.1 words a minute, under Rule 16.11’s 160. Apply 2’s script ran 172 in 65 seconds; the number adds eleven, “docket” and the ten words of the number.

**How the voice says the number** (the research lead’s F1, row 1.3, which I take whole): “docket U, S, B, C, twenty twenty-six, zero, seven, six, zero”, each letter by its name, the year as a year and the last group figure by figure, since “seven sixty” would drop the zero a listener must type. The voice pauses where each hyphen stands and does not say “dash”: two more words would pass 183. The script, the captions and the transcript print the number as the record does, USBC-2026-0760, so a reader sees the hyphens. The kit’s count already reads the number this way (`video-frame.mjs`, `spoken_words`: ten words).

**How I counted.** Apply 2’s count, unchanged (its editor’s notes, EM set 3): a plain word is one; a numeral is the words a voice says; “Regulations.gov” is three; the speaker’s name in a caption is not counted. By sentence: 8, 15, 19, 8, 15, 14, 13, 17, 14, 8, 18, 11, 16, 7, which sum to 183. I ran the kit’s own `spoken_words` on the script; the figure is under Tested.

**The script.** Sentences 1 to 12 and 14 are Apply 2’s, word for word.

| # | Frame | Words | Spoken |
|---|---|---|---|
| 1 | Title | Which age groups reported voting in 2024? | 8 |
| 2 | Host | The Census Bureau asks a sample of citizens whether they voted after each federal election. | 15 |
| 3 | Chart | Citizens 18 to 24 reported voting at 47.7 percent, down 3.7 points from 2020. | 19 |
| 4 | Chart | Those 65 and over stayed near 75 percent. | 8 |
| 5 | Chart | So the gap between the youngest and the oldest grew from 23 points to 27. | 15 |
| 6 | Chart | Citizens 25 to 44 fell 2.4 points, to 60.2 percent. | 14 |
| 7 | Chart | Those 45 to 64 fell 1.0 point, too close to call. | 13 |
| 8 | Chart | Too close to call means at our margin of error, and no clear change means inside it. | 17 |
| 9 | Chart | The figures are the Bureau’s Table A-1, November 2020 and 2024. | 14 |
| 10 | Chart | Surveys often show more voting than ballots do. | 8 |
| 11 | Host | The Bureau is taking comments on another survey, one that reports every year on jobs, housing and schooling. | 18 |
| 12 | End | Comment on the American Community Survey by January 4, 2027. | 11 |
| 13 | End | **Go to Regulations.gov, docket USBC-2026-0760.** (today: Go to Regulations.gov.) | 16 (today 5) |
| 14 | End | A country that answers to its people. | 7 |

**The cue lists.** Every cue before 0:59.5 keeps its times and words in both lists. The last two cues of each list change:

| List | Today | New |
|---|---|---|
| Wide (`cues_landscape`, lines 869 to 870) | `(59.5, 61.5, 'Go to Regulations.gov.', None, 'end')` and `(61.5, 65.0, 'A country that answers', 'to its people.', 'end')` | `(59.5, 65.5, 'Go to Regulations.gov,', f'docket {STEP["docket"]}.', 'end')` and `(65.5, 69.0, 'A country that answers', 'to its people.', 'end')` |
| Upright (`cues`, lines 847 to 849) | `(59.6, 61.5, 'Go to Regulations.gov.', None, 'end')` and `(61.5, 65.0, 'A country that answers', 'to its people.', 'end')` | `(59.6, 65.5, 'Go to Regulations.gov,', f'docket {STEP["docket"]}.', 'end')` and `(65.5, 69.0, 'A country that answers', 'to its people.', 'end')` |

- The place line is one cue of two lines in both cuts, broken after the comma as the upright end frame breaks it, so the number stays up for the whole time the voice spells it. Each line is 22 characters, under the upright cut’s 26 and the wide cut’s 42. The wide cue runs 6.0 seconds and the upright one 5.9: 45 characters with the joining space, 7.6 a second at the fastest, and 16 spoken words, which need 4.8 seconds at 0.3 seconds a word. Both are inside the 1 to 7 seconds a cue may run.
- The tagline keeps its 3.5 seconds, whole in one cue (H01).
- The frames by time: the title 0:00 to 0:03, the host 0:03 to 0:08, the chart 0:08 to 0:50, the host 0:50 to 0:56, the end frame 0:56 to 1:09. The end frame holds 13 seconds for its 22 words, over Rule 23.12’s second for every three words. The storyboard’s six times (0:00, 0:03, 0:08, 0:30, 0:50, 1:00) each still fall inside their frames, so no still changes its time.
- Please read the width of “docket USBC-2026-0760.” at the upright caption’s 47 px in the kit, against the 660 px a line holds. If it passes, tell me under Requests and I break the cue another way.
- The pause at 0:48 stays as the transcript gives it.

**Every twin, with its new words.**

| # | Where the words go | Today | New words | State |
|---|---|---|---|---|
| V1 | `phase4_ch23_build.py`, the two cue lists | as the table above | as the table above | FINAL, unless the width check fails |
| V2 | The two end frames’ captions at 1:00 (`frames`, `1920-end` and `1080-end`, lines 902 and 909) | `'caption': ['Go to Regulations.gov.']` | `'caption': ['Go to Regulations.gov,', f'docket {STEP["docket"]}.']` | FINAL. At 1:00 both cuts show the new cue |
| V3 | The wide end frame’s alt, its captions clause (line 907) | closed captions: “Go to Regulations.gov.”. | closed captions: “Go to Regulations.gov, docket USBC-2026-0760.”. (the number from `STEP["docket"]`) | FINAL. The rest of the alt stays |
| V4 | The upright end frame’s alt, its last clause (line 914) | the app’s closed captions: “Go to Regulations.gov.”. | the app’s closed captions: “Go to Regulations.gov, docket USBC-2026-0760.”. | FINAL |
| V5 | The transcript’s “On screen” line at 0:56 (line 943). An “On screen” line gives words a frame shows that nobody says, and the place line is now said | The end frame, under the step: Go to Regulations.gov, docket USBC-2026-0760. On the upright frame, the Oath & Action wordmark. | On the upright end frame, the Oath & Action wordmark. | FINAL. The transcript’s script paragraph now carries the place line whole, as the voice says it, and its last paragraph (`_STEP_WAY`) stays |
| V6 | Rule 23.12, the rule’s first paragraph, its second sentence (lines 1591 to 1593) | Say every word on the frame aloud while it shows, but for a docket number, which the description and the transcript give, and hold the frame for three seconds, or a second for every three words if that is longer. | Say every word on the frame aloud while it shows, a docket number included, and hold the frame for three seconds, or a second for every three words if that is longer. | FINAL. The paragraph’s other sentences stay, and so does the why, whose last sentence (“A viewer who cannot see the frame hears every word on it.”) is now true without an exception |
| V7 | Rule 23.12, specification row “Spoken” (line 1614) | Every word on the frame but a docket number | Every word on the frame. Say a docket number so a listener can type it: each letter by its name, the year as a year and every other figure one at a time, with a pause at each hyphen | FINAL |
| V8 | Rule 23.12: the rows “Step”, “Place line”, “Tagline”, “End screen”, “On screen”, “Address and handle”, “Sign-off” and “Flashes”, the builders lines, both captions and both alts | (as they stand) | No change. None says 65 seconds, 173 words or that the number is unspoken; I read each | FINAL |
| V9 | The comment over the cue lists (lines 815 to 818), which is yours | ... the script trimmed to 172 spoken words in 65 seconds ... | Say 183 spoken words in 69 seconds, with DR-487 beside DR-466 | Yours to word; no reader meets it |
| V10 | Chapter 16, Rule 16.13’s video card: `'length'` (`phase4_ch16_build.py`, line 989) and the correct plate’s alt (line 985) | `'length': '1:05'`; “... under it the title, the length 1:05, a one-sentence finding ...” | `'length': '1:09'`; “... under it the title, the length 1:09, a one-sentence finding ...” | FINAL. Chapter 16’s generator is in your stage 2 list and has no stage 1 writer in the brief’s table, so I also list it under Requests |
| V11 | The kit’s README, its list of the check’s messages (`work/build/app-kit/README.md`, line 431) | **`script runs 198 spoken words in 65 s, 182.8 words a minute, over 160`** | **`script runs 198 spoken words in 69 s, 172.2 words a minute, over 160`** | FINAL if the check prints the cut’s own length; type the message as your check words it today. 198 words in 69 seconds is 172.2 a minute |
| V12 | `check-dimensions.py`, the list the two counts are tested on (line 839) | `("Go to Regulations.gov.", 5)` | Keep it, and add `("Go to Regulations.gov, docket USBC-2026-0760.", 16)` | Yours; the case pins the number’s ten words in both counts |

**Read and left as they stand.** Rule 16.10’s caption calls the piece “a one-minute video”, as it did at 65 seconds; at 69 it is still a minute to the nearest minute, and no answer names the caption. Rule 16.10’s times (0:50, 0:56, 1:00) hold. Rule 16.11’s “Pace” row holds: the script is under 160 words a minute. Rule 23.12’s correct plate caption and alt name the step and the tagline and leave out the place line, as Apply 2 left them; the frame’s own alt (V3) gives it.

## Contracts

## Requests

## Routine calls

## Measures

## Moved exports

## Not made

## Tested

## Not tested
