# FE4, storyteller and narrative designer: fresh-eyes review

Oath & Action Brand Guide, Edition 06. Review started December 9, 2026, 22:54 UTC. Reviewer: FE4, one run, no agents.

## First impressions

Written after the cold read of 31 pictures and before Part 2 of the brief or any record.

**What a first-time viewer meets.** A brand guide for a civic publication called Oath & Action. The first screen sets the tagline, "A country that answers to its people.", in very large black type, with four verbs under it joined by arrows: Explain, Track, Connect, Act. The masthead says who made it, and an article byline names Dustin Cathcart, Founder and Editor. Within a minute I could say what the publication does: it takes a rule or a decision, shows who makes it, and ends on a dated step a reader can take.

**The first five seconds.** Weight and calm. Heavy black type sits on warm grey paper with one red ampersand, and the pages feel like a public notice from an office that keeps good records. I felt respect before I felt interest. Nothing asked me to be angry, and I noticed that.

**After a minute.** The pattern shows itself and it is the best thing here. A piece opens on a question a person would ask ("Why is my electric bill going up?"), crosses a small ampersand set between two rules, and lands on "What you can do" with one red button and a date. I saw that shape in the chapter 01 plate, the newsletter, the report and the video end frame. It is a story shape with a beginning and an end, and a reader can learn it in one viewing.

The second thing I noticed after a minute is who is missing. Almost nobody lives in these pages. The people are "Maria T.", labeled illustrative, a founder named on a placeholder, and the figures in two archive photographs. Offices, councils, clerks and bureaus do most of the acting. The reader arrives as "you" in the last line. The work tells me how a decision moves and seldom shows me who it touches, so I understood more than I cared.

**Trust.** Yes, and quickly. Sources run long and sit in plain sight, dates are exact, and the "Illustrative" label admits what is invented. The failure plates in the voice chapter show the publication correcting its own earlier lines, which is a rare thing for a brand to print. A skeptic would find little to push against. Whether that skeptic would feel invited is a separate question, and my answer after the cold read is "partly".

**Would they do anything next.** Where a piece ends on a date and a button, yes. The report's meeting page, with a huge "10", the hour, the room and the sign-in time, reads like a call sheet and I would go. Where a piece ends on a finding alone, I would nod and scroll on. The social cards I saw are mostly findings: "Homeownership under 35: 37.0 percent.", "Prison rates by state, 2023.", "Fewest laws in ten Congresses." Each is accurate and none tells me why today or what it changes for me.

**With the wordmark covered.** In the long forms, yes. The ampersand divider followed by "What you can do" is a signature, and so is the habit of ending on a deadline. In the short forms I am less sure. A grey card with a black band, a number and a source line could come from several sober data desks. The voice is easy to recognize by what it refuses, and harder to recognize by what it offers.

**Strongest.** Three things. The question, hinge and dated step as one repeatable story shape. The report's three part titles, "Who do they answer to?", "What does the record show?" and "How do you take part?", which carry a whole arc in eleven words. The voice chapter's before and after pairs, where the rewrite usually adds a date, a place or an office and the reader can hear the difference.

**Weakest.** The stakes. The report follows "one town's budget for a public service" in "units of 100", and after seven pages I still could not picture the service or the town. Maria T.'s quotation speaks from after a win the report has not yet shown, so it reads like a testimonial. The tagline closes many pieces as a sign-off, and few pieces show the country answering. Many headlines are labels ("What a special district does") where the system's own best material is questions. The video title frame's caption line reads "Dustin Cathcart: Which age groups" and stops mid-sentence, which is small and looks unfinished. I also could not tell Explain from Connect: the electric bill appears under Explain in one place and under a "Guide" in the Connect column in another.

**One sentence to carry forward.** The system knows exactly how a story should end and has not yet decided how a story should begin.


## Working notes (in progress; the sections the brief asks for follow once the reading is done)

Saved at 22:59 UTC (from `date -u`) so nothing is lost if the run is cut short. These are raw and will be folded into the findings table.

1. **The poster's headline is the voice chapter's own failure case.** `work/build/scripts/phase-4/phase4_ch25_words.py` line 387 sets the poster's headline as "The hearing & the vote." Plate `s-02-27-failure` prints the same five words under "Failure case: do not publish" with the caption "Fails Rule 02.27. “The hearing & the vote.” puts an event first". Pictures: `PACK/exports/read/20261205_Poster-Hearing-Workshop-Poster-Proof-2304x3456.png` and `PACK/guide/read/1440-light/s-02-27-failure.png`. The decision log holds no row that keeps the headline (grep "hearing.{0,12}the vote" finds none); row 15a-48 moved the poster's script line to chapter 02's W12 rewrite and left the headline.
2. **The report never prints the resident's question.** Page 5 is titled "A resident's question" and holds a quotation about how she felt. Her question is described ("asks who sets the hours and on what evidence") and never quoted.
3. **The report's person leaves at page 7.** Maria T. is named on pages 3, 5, 6 and 7. Page 13's timeline calls her "The resident". Pages 14 to 17 speak to "you" and she does not return.
4. **The report's best fact sits in a margin note.** Page 13's rail: "The March 2026 procedure gives the clerk's reason: the committee heard none of its questions." Page 12's headline counts steps ("One step shorter").
5. **The service has no name.** "A public service", "the service" and "units" through twenty pages. A reader cannot picture the counter.
6. **The video holds its point for 30 seconds.** The gap between youngest and oldest (23 points to 27) is the finding, and it arrives at 0:30 behind four other cues. The step is tied to a different survey; DR-380 approved that ending and voice line by name.
7. **Three wordings of one spoken line.** Storyboard (`phase4_ch16_build.py` line 647), cues (`phase4_ch23_build.py` lines 773 and 774) and description (line 891) each word the survey caveat differently. Register row E12b-1 closed this once; the cues changed after it.
8. **The carousel never says what the TAKE IT DOWN Act does.** Six slides tell the route, and no slide tells the stake.
9. **A borrowed step.** The video and the TikTok set both end on the comment period for the American Community Survey, which neither piece is about.
