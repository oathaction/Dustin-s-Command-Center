# Apply 3: Engineer P's notes

Oath & Action Brand Guide, Edition 06. December 15, 2026. Engineer P holds the report and print renderers, their tools and specs, and the generators of chapters 24 and 25. Stage 1 only in this run.

## Status

- 21:04 UTC: started. Reading the brief, the role file, the findings and the last run orders before any edit.
- 21:06 UTC: **the base is still.** On the untouched tree (commit 9dfc3e2e, whose build files are ed4f1708's), chapter 24's order ran whole: `phase4_ch24_build.py`, `oa-app.mjs build A44` alone, `oa-app.mjs build A03`, the generator again, each under the lock, the gate read first. 0 faults; the press PDF's preflight 0 faults. A hash of all 1,513 files under `work/build/exports`, `app-kit/plates`, `guide` and `app-kit/color` before and after: none moved. `apply_export_compare.py` against `S/start`: 220 same, 0 moved, 0 new, 0 gone.
- 21:13 UTC: the six items that wait on nothing are typed in `report-page.mjs`, `slide-deck.mjs` and `print-piece.mjs` (each parses). A first run of A44 with them moved pages 6, 9 and 11 alone. Waiting on the browser gate (two browsers open) for the run of record.
- **chapter 24 first run done, 21:15 UTC.** Read the next line before a check starts from it.
- 21:22 UTC, the interim note: chapter 24's order ran whole with the six items in (generator, `A44` alone, `A03`, generator; 0 faults, the press PDF's preflight 0 faults, the reading PDF veraPDF ua1 compliant). **The strict build does not pass yet, and the cause is outside my files:** built to `S/a3/EP/guide-r3.html` at 21:18 UTC, it wrote the page (15,596,877 bytes) and ended with 184 warnings, every one "the kit's plate is older than its inputs". The inputs it names are `oa-app.mjs` (Engineer V's, 39 plates), `chart-kit/forms/timeline.js` and the brief's data file with its sidecar (the data visualization lead's, saved after my A44 build), and for A45 my own `print-piece.mjs`. A45 cannot be redrawn until S106's source line passes the chart kit again (see Requests 1). No warning is of another kind. On that page: `closing_checks.cjs` with the guide and no web page reads **PASS, 0 failures**, so the hatch reference is closed; the hatch finds its pattern and draws at 1440 and 390 px; the strip's numbers and bar compute to rgb(18, 18, 18), the ink token's own value, on the light stage.
- 21:17 UTC: chapter 25's order ran for the pieces my renderers stale: generator, `A45` alone (1 fault, S106's source line, not mine; nothing placed), `A46`, `A47`, `A48`, `A49` each alone (0 faults each), generator.

## Contracts

## Requests

1. **For DV, 21:17 UTC:** `oa-app.mjs build A45` stops on one fault while S106 is mid-edit: "S106 at 641 kit px: source: the source line differs from eac-primary-types-2026-counts.csv's printed_source_line and its variants". A45's staged files drew whole (`S/a3/EP/out/a45/staged-exports/`). Tell me under Status when S106 passes the chart kit, and I build A45.
2. **For DD and DV, 21:17 UTC, a thing to see on the explainer's front (FE8-15):** with the tracker's pitch at 86 pt each step's words have 79.7 pt in place of 77.7, and "First chamber" now sets on one line where "Committee vote" and "Second chamber" still take two. The picture is `S/a3/EP/a45-front-before-after.png` (today above, built below). If the three names should break alike, the step's name wants a break in S107's labels (DV's spec) or the kit's measure held at the old width; I have changed neither.

## Routine calls

- D5-xxx | A2-EW-4: the bleed rectangle takes its hatch by its own `style`, and the rule `.rp-system .rp-sys-bleed{fill:url(#rp-sys-hatch)}` leaves the shared style | The guide's build renames every id in a specimen and the references in that specimen's markup; a rule in `plates/report-page.css` kept the bare id. The kit's other hatches already carry the reference on the element (`kit-frame.mjs`, `video-frame.mjs`)
- D5-xxx | A2-EA-6: the space is written in the words builder alone (`words_block`), after an act's numeral | The page draws the numeral off its name by a margin, and the reading PDF already reads "01 The question" by position; a space in the page's markup would move the cover's pixels for no reader
- D5-xxx | AL2-2: `fill:currentColor` on `.rp-pc-n` and `.rp-pc-cur`, the register's own fix | AL's ruling had not landed at 21:08 UTC; I read it when it does. On the light stage the computed fill is the ink token's value, so no pixel moves
- D5-xxx | FE8-14: the kerning span goes on every style set in Inter Tight (title, cover, headline, the feature headline, H3, H4, the figures), at the finding's −0.08 em, until the design director's value lands | The finding names "display styles" and pages 9 and 11; page 11's apostrophe stands in an H4 at 14 pt, so a rule by size would miss a page the finding names. It also moves page 6's chart title ("Maria T.’s household", H3), which the finding does not list: see Moved exports
- D5-xxx | FE8-14: in the report's page facts the mark and the letters after it join the run before them | The span cut each word's text in three, so a line's box became three boxes and the strip's thumbnails drew three bars for one line (140 bytes and a hairline gap). Joined, every run and every count in the build's log equals the start's
- D5-xxx | FE12-18: the explainer's three blocks take a new option, `whole`, and no soft hyphen; the editor's hyphenation list is untouched | The finding asks for the ragged edge in those three blocks alone; the standfirst, the back and the other pieces keep the editor's breaks
- D5-xxx | FE8-15: the piece asks the chart kit for the tracker at six pitches' width, 516 pt (656.727 kit px), where it asked for 641 kit px; `step-tracker.js` is untouched | The form draws a sixth of its width a step, so the pitch is set from the piece, as the brief hoped. The drawing's box ends at 570 pt; its last step's words end inside the live width
- D5-xxx | A slip to record: at 21:15 UTC my loop built A46 while the gate read "WAIT: 2 browsers open" | The loop printed the gate's words and did not stop on them. It ran with 0 faults. Every later build waits on the gate's "OK" by script (`S/a3/EP/gate.sh`)

## Measures

- A2-EW-4 hatch, A2-EA-6 space, AL2-2 strip, FE8-14 apostrophe (A44's plate and the report style): +210 bytes in 2 changed file(s) of 2 named (EP): +285 `plates/a44.json`, −75 `plates/report-page.css`
- FE8-14 apostrophe on slide 2 (A47's plate and the slide style): +95 bytes in 2 changed file(s) of 2 named (EP): +62 `plates/a47.json`, +33 `plates/slide-deck.css`
- print-piece.mjs moved (FE12-18, FE8-15): A46, A48, A49 redrawn, their records alone: +0 bytes in 0 changed file(s) of 4 named (EP)

## Moved exports

As of 21:17 UTC, against `S/start` (ed4f1708): 213 same, 7 moved, 0 new, 0 gone, of 220. Boxes are x, y, width, height in the picture's own pixels.

| Export | Decision | Region |
|---|---|---|
| `20261205_Research-Brief-01-Page-09-Proof-1632x2112.png` | FE8-14 | The headline's second line, "a chart’s record can show.": 398, 334, 722, 63 (0.161 percent of pixels) |
| `20261205_Research-Brief-01-Page-11-Proof-1632x2112.png` | FE8-14 | The note's head, "What the units can’t show", from "can’t" on: 463, 1468, 120, 29 (0.050 percent) |
| `20261205_Research-Brief-01-Page-06-Proof-1632x2112.png` | FE8-14, by the routine call above; the finding does not list this page | The chart title's first line, "Maria T.’s household": 1064, 987, 316, 40 (0.189 percent) |
| `20261205_Research-Brief-01-Reading-Letter.pdf`, `20261205_Research-Brief-01-Press-PDFX4.pdf` | FE8-14 | Pages 6, 9 and 11 as above; each PDF's text still reads "chart’s", "can’t" and "Maria T.’s" as one word (`pdftotext`) |
| `20261205_Slides-Open-Primaries-Briefing-2-Content-1920x1080.png` | FE8-14 | The title's second line, "can’t vote in another party’s primary.": 274, 514, 1162, 79 (1.297 percent) |
| `20261205_Slides-Open-Primaries-Briefing.pdf` | FE8-14 | Slide 2 as above. The `.pptx` is the same |

## Not made

## Tested

## Not tested
