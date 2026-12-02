# Chat 14b production test: the simulated producer's log

Simulated. The producer is a staffer at a partner organization who builds our posts. They work only from chapters 22 and 23, chapter 18, and the application kit's README and file headers. The review brief allows nothing else. Every place they looked and every guess goes in this log. The reviewer's judgments are kept apart, in the production report (`../20261202_Chat-14b-Review-Production.md`).

Every draw ran in the reviewer's scratch copy of the project folder (commit 66ec3cf4), under the build lock and after the browser gate. Nothing was drawn into the repository.

## 00:16 UTC: the rule for choosing charts, written before looking at any list

Written before opening the chart kit's specifications folder or any chapter's chart list (DR-55 as DR-124 amends it: charts are chosen by the question and the evidence; every title is read from the left and the right; a set never adds or drops a finding to even the score; DR-93: one standard of evidence).

1. Take the charts in the chart kit's specifications folder (`work/build/chart-kit/specs/`), in their own number order.
2. Leave out every chart a chapter 22 or 23 application already carries (the chapters' source lists name them), so the test makes something new.
3. Keep a chart only if it holds one finding a card can state as one figure from a public federal record, with its source line whole in its spec. Leave out maps, systems drawings and charts whose data is labeled Illustrative.
4. The first chart kept goes to task 1 (LinkedIn's single image and TikTok's carousel), the second to task 2 (the Substack post), the third to task 3 (the 45-second video).
5. Read each chosen chart's title and the card's headline from the left and from the right before drawing. If either reading finds the words unfair, fix the words, never the choice of chart.

No topic, party or side enters the rule.

## 00:16 to 00:17 UTC: the charts the rule chose

Then opened `work/build/chart-kit/specs/` and read the specs in number order. S01 is a survey by a university program, not a federal record. S02 holds one figure from a Census Bureau report: kept, task 1. S03 is our atlas's own coding: left out. S04 is in chapter 23's video: left out. S05 is a Census Bureau survey with one figure, a 29.6 point gap: kept, task 2. S06 is scenarios; S07 is a map; S08, S09 and S10 are the atlas's; S11 and S12 hold no one figure; left out. S13 is a Bureau of Labor Statistics count with one figure, 3.8 million jobs: kept, task 3.

Read from the left and the right (rule step 5). S02's title, "Child poverty fell to 5.1 percent in 2021, … and more than doubled the next year", states the record and claims no cause; the card's headline, "Child poverty & one low year.", does the same, and its context line gives the rise. S05's title states a gap and its change, with the 2003 change of race categories in its source line. S13's title names gains and losses by industry, the federal government among them, from one survey. No word changed.

## Task 1, LinkedIn's single image and TikTok's carousel, on S02 (00:17 to 00:28 UTC)

Places looked: chapter 23, Rules 23.2, 23.3, 23.18 to 23.20 and 23.22, and its sources; S02's spec (`work/build/chart-kit/specs/s02.json`) for every figure; then, to find how to draw, `work/build/app-kit/` (no README there), the header of `oa-app.mjs`, the folder `renderers/` and the headers of `social-post.mjs`, `social.mjs` and `kit-frame.mjs`; the content files `specs/a01-instagram-portrait.json`, `specs/a33-one-figure-cards.json` and `specs/a40-tiktok.json`; and the specifications JSON for the row id.

1a. LinkedIn's single image. Chapter 23 never names the application kit or a content file. `oa-app.mjs`'s header says a content file names a type and the renderer of that type draws it. `a33-one-figure-cards.json`, the LinkedIn card's own file, holds no words, figure or chart, so it cannot be copied. `social-post.mjs`'s header ("a one-figure Explainer card on Newsprint") and A01's file show a type whose content file carries every word. Wrote `a90-linkedin-single-image-s02.json` on it.
- Guess: the id A90. Nothing says which ids are free; the chart kit's README says new chart specs start at S99, and the app kit says nothing.
- Guess: the platform row `linkedin.image_portrait`, found by reading the specifications JSON, which chapter 23 never names.
- Guess: the kicker "Finding · Child poverty", from chapter 23's LinkedIn card; chapter 23 does not list the content labels or say which a card takes (chapter 01 does, and the producer was not given it).
- Guess: "5.1%" with a percent sign as the figure; chapter 23 shows "$1,384.1 million" on its card and gives no style for a percent.
- Guess: the short source line's words. Rule 23.2 asks "the publisher, the record, the period and the one qualification that matters, in three lines or fewer"; mine set in four lines at 36 px, and neither check said so.
- Drawn: `node app-kit/oa-app.mjs build A90 --spec-dir … --out … --exports … --plates …` (00:28:03 to 00:28:04 UTC), 1 view. `check-dimensions.py --exports …`: 1 of 1 pass. `export_checks.py`: 1 of 1 pass (lowest contrast 5.49, Newsprint 69.4 percent, one working red, the feed test 8 of 8 nodes). The file: `20261202_Production-Test-LinkedIn-Child-Poverty-S02-1080x1350.png`.

1b. TikTok's carousel. Wrote the five photos' words, the title and the description from Rules 23.19 and 23.20 (`20261202_Producer-TikTok-Carousel-S02.md`). To draw them, copied the type and keys of `a40-tiktok.json` into `a91-tiktok-carousel-s02.json` with `"chart": "s02"`. The kit stopped at once (00:28:24 UTC): "Error: A91: no social application". `social.mjs` draws only A30 to A41 by id, and A40 reads S20 by name (`chart_still('s20', 236)`) with its words from chapter 23's generator. Not drawn; no check ran.
- Not found in chapter 23: a dated step for photo 5 (Rule 02.24 asks one; the chapter's only step is the American Community Survey comment, which belongs to another survey); how to draw "the chart kit at 236 px on a 387 px layout" (the chart kit's command takes page widths and writes 1x and 2x pictures); which tool lays out the five photos.

## Task 2, the Substack post, on S05 (00:17 to 00:29 UTC)

Places looked: chapter 22, Rules 22.4 to 22.7; S05's spec; the chart kit's README and `oa-chart.mjs`'s header; `renderers/substack.mjs`'s header.

Wrote the opener, the section head and the chart block (`20261202_Producer-Substack-Post-S05.md`). The words are typed into Substack, so they need no drawing; the still does. Rule 22.6: "Draw the chart at 327 px, its phone form, and export it 1,456 px wide." The chart kit's command takes page widths, so `--widths 359` gives a 327 px drawing (README: 16 px gutters under 600); it wrote `20261202_S05-Small-Multiple-Lines-Newsprint-359.png` at 654 by 1,272 px (00:29:08 to 00:29:09 UTC, 0 faults), kept here as `20261202_Production-Test-Substack-Still-Attempt-S05-654x1272.png`. It is less than half the width Rule 22.6 asks, and nearly twice as tall as it is wide, so Substack would crop it to a square and cut its source line away. `substack.mjs` draws its post's still (`chart_still('s28', …)`) for S28 alone, chosen by the content file's `app` key; there is no command for a still of another chart.
- Not found in chapter 22: how to export 1,456 px wide; what to do when a chart's phone form is taller than wide (S05's four panels stack on a phone); which of a chart's notes is "the note on what the count leaves out" when it has four and none says so.

## Task 3, the 45-second video, on S13 (00:18 to 00:29 UTC)

Places looked: chapter 23, Rules 23.11 to 23.14 and the caption files extra; S13's spec; `renderers/video-frame.mjs`'s header; `specs/a38-video-frames.json`.

Wrote the title frame, the end frame, ten caption cues and the transcript outline (`20261202_Producer-Video-S13.md`). `video-frame.mjs` reads the chart from the content file, so copied `a38-video-frames.json` to `a93-video-frames-s13.json` with `"chart": "s13"` and new file names. Drawn 00:28:31 to 00:28:39 UTC: the kit wrote 24 files and a manifest of 51 entries, then exited 1 with 298 faults, all in the three chart frames (S13's labels outside the safe area, and S04's short source line, from the words, checked against S13's, with a message that names s04.json whatever the chart). The title, host and end frames passed with 0 faults, and they and the four caption files carry S04's words: "Which age groups reported voting in 2024?" on a file named for S13 (kept as `20261202_Production-Test-Video-Attempt-S13-Title-Frame-Shows-S04-1920x1080.png`). The words come from chapter 23's generator, not the content file, and nothing in the content file can carry the producer's question, cues or step.
- Not found in chapter 23: where a video's words go; how to make the caption files from a cue list; a dated step for this chart; whether S13, a table of fourteen small charts, may go in a video at all (Rule 23.13 shows S04 only).

## What the chapters did not tell the producer

1. That the application kit exists, where it is, and which content file makes which application. Neither chapter names it; the kit has no README.
2. Which ids, platform row names and content labels to use.
3. How to make Rule 22.6's 1,456 px still, Rule 23.19's photos at 236 on 387 px, or Rule 23.13's chart frames for a new chart. The kit draws each for one chart, by code.
4. Where a new video's or carousel's words go. The kit reads them from the chapters' own generators.
5. A dated step for a new piece, and where to find one.
6. What to do when a chart's phone form is taller than wide.

Made from the chapters alone: the LinkedIn card (drawn, both checks pass) and the words for the other three. Not made: the TikTok photos, the Substack still at its size, and the video frames with their own words.
