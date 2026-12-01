# Chat 15a editor notes

Written December 1, 2026 by the editor (oa-editor) for chat 15a, section 5.2 of the brief. Started 20:38 UTC. Output: `work/handoffs/phase-4/20261201_Chapter-24-25-Words.md`. Scratch: `/tmp/claude-0/-home-user-Dustin-s-Command-Center/c84eb5c8-0382-5543-85b1-cf4212ae6b19/scratchpad/c15a/editor/`.

## Routine calls

- 15a-__ | The V5 column is copied by script from my own extract of `v5.html`, which keeps tail text and line breaks | The structured extract drops text after a bold lead-in (four captions and one tracker line); copying by script keeps V5's words exact
- 15a-__ | Pages 03, 06 and 08 count steps, four on the route the town uses now and five on the route it replaced; page 08's "3" becomes 4 and "handoffs" becomes "steps" | Page 06 draws four owners and page 03 already counts four, so page 08's 3 is the one figure that disagrees; the earlier route's five, one of them a hearing never held, keeps "fewer steps" true
- 15a-__ | Each page's kicker and its line on the contents page are the same words | A reader looking for "The route to a hearing" found a page headed "Process" about a council meeting; one name per page fixes that and page 02's error together
- 15a-__ | The explainer's bill is H.99011 | Rule 13.8 and Rule 11.1's single count; 99011 is the first number no file in `work/build` or `work/handoffs` uses

## Facts

Read by script from V5 (`v5-src/v5.html`, with `python3 -I`) by my own extractor, `editor/extract_words.py`, which keeps the text after a bold lead-in and each line break that the main session's structured extract dropped. Its output is `editor/v5-words.txt` and `v5-words.json`. Written 20:49 UTC.

- The extract the brief names drops tail text. Three sets of words a reader meets were missing from it: the two photograph captions on pages 01 and 05 ("A planning board meeting in a school cafeteria", "A kitchen table with bills and a laptop at night"), the flyer's ("Veterans and families at a town hall"), and the explainer's tracker line ("Hearing October 28, 10:00, Room A-1. Written testimony until the 27th."). My extract has them.
- The explainer's bars, read from their SVG widths on a 0 to 18 axis: Closed 15, Partly open 11, Open 18, Top two or top four 6 (sum 50). The headline "Closed primaries are the largest group." disagrees with them; Open is the largest bar.
- The data slide's lines, read from their SVG points (y = 252 minus 2.85 per point): closed primary 52, 48, 44, 39, 33, 28 for 2014 to 2024; general 71, 68, 70, 69, 72, 70. The fall is 24 points over ten years, where the headline says twelve.
- The explainer contradicts itself: its first block says Massachusetts already lets unenrolled voters choose a party ballot, and its third says the invented bill would open the primary to them.
- Four lines in the report and flyer are befores that chapter 02 already rewrote: page 04's "Make the point of responsibility visible." (W01), page 07's "An allocation alone establishes no claim about service quality." (W15), page 10's "Put the promise to work." (W08, struck as a slogan) and the flyer's "Ninety seconds: the rule, the gap, the ask." (W12). Our words take chapter 02's approved rewrites.
- Chapter 16 sets the placeholder's words (Rule 16.8, specimen `s-16-8-correct.html`): "Placeholder", "Photograph to commission", the shot, "ratio · treatment · shot list row", and "Caption to write from the record: who, what, where and when, then the credit." Rule 16.2 makes black and white the default, so V5's "Charcoal duotone" and "Natural color" become black and white. Chapter 16's shot list holds V5's three shots: row 3 (the planning board), row 5 (the kitchen table) and row 11 (veterans and families).
- Rule 13.8 gives invented bills numbers from one count that starts at H.99001; the guide and kit already use 99001 to 99010 and 99012, so the explainer's bill takes H.99011. Rule 11.1 gives every tracker six steps ("Step 2 of 6: Hearing"), replacing V5's "Stage 3 of 9".
- The guide writes clock times as "5 p.m." and "8:10 a.m." Reform 101 (Explain) and The Public Record (Track) are V6 series names.
- My own calendar check (Python `calendar`, run 20:49 UTC; the research lead's check governs): November 4, 2026 is a Wednesday; the first Tuesday of November 2026 is November 3, which is also the federal general election day (the Tuesday after the first Monday); November 6, 2026 is a Friday; October 20 and October 28, 2026 are a Tuesday and a Wednesday.

## Words for

## Done

## Requests

## Not fixed

| Code | Source | Where | What is wrong | Suggested fix | Why not made | Status |
|---|---|---|---|---|---|---|

## Tested

## Not tested
