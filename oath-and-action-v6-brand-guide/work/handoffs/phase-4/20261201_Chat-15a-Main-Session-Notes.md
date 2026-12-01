# Chat 15a: the main session's notes

Chat 15a runs beside chat 14 (DR-352) on "Oath & Action Brand Polish - Round 2", on `claude/oa-chat-15a` from chat 14's tip `bcd4370c`. The brief is `work/handoffs/phase-4/20261201_Chat-15a-Brief.md`. Calls are numbered 15a-1 onward here first, then the owners' in the order the close lists them.

## Dustin's answers

| # | Answer | Source |
|---|---|---|
| Q15a-1 | The report keeps V5's worked example; every invented figure, place, person, source and date is labeled Illustrative beside it; the research lead checks arithmetic, agreement between pages and the calendar, dated | Dustin, December 1, "As recommended" |
| Q15a-2 | The editor carries V5's words for chapter 25's five approved pieces too, with DR-100 and DR-223; V5's other print pieces are listed only | Dustin, December 1, "As recommended" |
| Q15a-3 | The table sign is a tent folded from 11 by 17 in to two 11 by 8.5 in faces | Dustin, December 1, "As recommended" |
| Q15a-4 | CMYK values from a GRACoL 2013 profile, marked "to be proofed"; Newsprint as a light ink on white uncoated stock; no Pantone until a printer proofs; the values to board 3 by name | Dustin, December 1, "As recommended" |

Chat 14's close logs these four as DR rows.

## Routine calls

- 15a-1 | The session runs on "Oath & Action Brand Polish - Round 2"; `get_environment` at the start reports it current, with the two network secrets (api.congress.gov, api.open.fec.gov) and `CENSUS_API_KEY` | Dustin's opening message; DR-300
- 15a-2 | `claude/oa-chat-15a` is made from `claude/friendly-brahmagupta-tonmfa`'s tip `bcd4370c` (fetched December 1, about 20:05 UTC); this chat commits and pushes to it alone | DR-352
- 15a-3 | The three key tests pass at 20:19:14 UTC: api.open.fec.gov 200 (518 bytes), api.congress.gov 200 (1,162 bytes), Census with `CENSUS_API_KEY` set 200 (42 bytes) | Dustin's "test each data key with one request before use"
- 15a-4 | The upload matches the source manifest's V5 Polished file to the hash (`f4fff9cc...`), so the report is read from the same file Phase 0 counted | Source manifest, row 10
- 15a-5 | V5 is extracted once by the main session into the scratch folder (`v5-extract/`, four text files) and rendered once (`v5-png/`, the twelve report pages at 816 by 1057 px in print media and eleven print pieces), so every owner reads one copy | CLAUDE.md "Large files"; one extraction serves five owners
- 15a-6 | The V5 report holds no real figure: every figure, the town, its sources, the quoted reader and the meeting date are invented, as page 11 says. The keys check nothing in the report | Read in the extract; put to Dustin as Q15a-1
- 15a-7 | V5's explainer chart headline ("Closed primaries are the largest group.") disagrees with its own bars (Open 18, Closed 15); the research lead and the editor settle it under Q15a-2 | Seen in `v5-print-01-One-page-explainer.png`
- 15a-8 | The flyer's "Thursday, November 6" and the report's "Tuesday, November 4" fall on a Friday and a Wednesday in 2026 | Python's calendar, run at 20:20 UTC
- 15a-9 | Provisional IDs `R01` to `R12` (report pages) and `P01` on (chapter 25's pieces), since chat 14 numbers its new kit specs from `a38` | One numbering per file; chat 15 assigns A-numbers after chat 14 closes
- 15a-10 | The data visualization lead starts in wave 1 beside the research lead, the editor and the accessibility lead, ahead of the design director, in place of the plan's start beside the design director | V37's lesson: the data lead's rulings changed the specs before drawing; the design director reads them first
- 15a-11 | The research lead's own new files carry the print and slide rows; the shared platform specifications file stays chat 14's to write, and chat 15 merges the rows | DR-352: new files alone; one writer per file

- 15a-12 | Dustin's quality bar (20:39 UTC: "best in class and beautifully designed, like a product from a globally renowned branding and design firm") becomes the brief's section 7, eight craft standards a builder can follow: a template system with slots and fitted lengths, spreads with mirrored margins, saddle-stitched production, book-level typography on a baseline grid, pacing, integrated charts, art direction for placeholders, and no borrowed look | His words name the bar; the specs must show it in numbers
- 15a-13 | The design director renders comps of six report templates, the evidence spread and the explainer in scratch from the specs, and the main session copies the PNGs to `work/handoffs/phase-4/chat-15a-comps/` | A design firm's bar is judged on pictures as well as tables; a comp finds a wrong spec before chat 15 builds it. Comps are proofs of the specs, never the guide (DR-352's "no build" holds)
- 15a-14 | A creative director run (wave 3) reviews the specs and comps against section 7 and Master Brief section 6's six criteria, and the design director makes one fix pass from its list | V37's standing method (red team reviews and the creative director's scores) applied to the specs before chat 15 builds; one added run
- 15a-15 | The research lead, the editor and the data lead get the bar by message at 20:40 UTC while running; the research lead adds saddle-stitch, imposition and paper-weight facts | Their outputs feed the design director's specs

- 15a-16 | AL15a-1's reading of Rule 19.4 ("An image that must hold words: the same words in the text beside it, and as alt text") is recorded: for a whole report page, the page's words sit beside the picture as structured live text, and the alt names the page. Whether Rule 19.4 or chapter 24 says so in words is a chapter edit for chat 15 | A page of 150 to 300 words read as one alt is harder to use than the same words as headings, paragraphs and tables; this keeps 19.4's two copies of the words, one as structure and one as a name (accessibility lead's Requests item 1)
- 15a-17 | No PDF tool is installed in this chat. Chat 15 decides, with Dustin's word where an install is needed, on veraPDF for the reading files, a step after Chromium that writes XMP, link descriptions and artifacts, and a tool that writes PDF/X-4 with its output intent | The accessibility lead's Requests item 3; CLAUDE.md and the brief keep installs to the main session, and this chat builds nothing
- 15a-18 | The accessibility lead's request for two facts (Microsoft's pages on off-slide titles and reading order; ADA 703.5's official text) goes to the research lead, and its request for the final print pairs and the 703.5.7 and 703.5.8 measures goes to the design director, by message at about 21:00 UTC | One writer per file; both are still running

- 15a-19 | H.4212 appears in no guide chapter or kit spec (only in `work/build/scripts/phase-2/board6_tracker_build.py`, an old board's script), so the collision with the real Massachusetts bill touches chapter 25's V5 material alone | Searched at about 21:05 UTC after the research lead's finding 16
- 15a-20 | Q15a-5 (the explainer's premise and its bill) goes to Dustin. The editor and the design director work to the recommended option meanwhile, each affected line and comp marked "provisional, Q15a-5" | The research lead's findings 14 to 16: a real, unrelated bill number, and a "move" that restates current Massachusetts law; the work goes on while he answers

## Done

- The brief, 20:36 UTC; section 7 (the quality bar), item 5.5.7 (comps) and section 5.7 (the creative director) added at 20:40 UTC.

## Not tested

- Nothing is built in this chat, so no guide check, quick check or export check runs here (DR-352).
