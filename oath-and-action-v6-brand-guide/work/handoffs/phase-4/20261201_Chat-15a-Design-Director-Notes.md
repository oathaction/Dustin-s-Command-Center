# Chat 15a: design director notes

Role: oa-design-director. Outputs: work/handoffs/phase-4/20261201_Chapter-24-25-Specs.md (hand-overs DD15a-1 to DD15a-7), these notes, and the comps in the scratch folder.

Started 20:54 UTC.

## Log

- 21:04 UTC. Read the brief, the role file, CLAUDE.md, chapter 02's rules, the research lead's Facts, the accessibility lead's Rulings and the data lead's Rulings and Contracts. The editor's words file is not written yet; I start on the page system.
- 21:04 UTC. The coordinator relayed the accessibility lead's Requests item 5: (a) my final print values and every text and mark pair as a JSON list in my scratch folder, for the main session's contrast run; (b) ADA 703.5.7 and 703.5.8 measured on poster and tent comps. Both are on my list (DD15a-5 and the comps).

## Facts I measured (Chromium 158 through Playwright, the guide's own WOFF2 files)

Script: `$DD/measure/measure.js` and `$DD/measure/onum.js`, where `$DD` is `/tmp/claude-0/-home-user-Dustin-s-Command-Center/c84eb5c8-0382-5543-85b1-cf4212ae6b19/scratchpad/c15a/design-director`. Run 21:02 to 21:03 UTC.

- Cap height 0.73 em and x-height 0.55 em for Inter and Inter Tight; Lora Italic 0.70 and 0.52.
- The served files carry tabular figures (`tnum` widens the ten digits from 591.5 to 648.4 px at 100 px in Inter 400) and no oldstyle figures: `onum`, `lnum`, `ss01` and `zero` render pixel for pixel as the default in all three faces. So running text sets proportional lining figures (the default) and tables and charts set tabular lining figures.
- Characters a line, measured on V5's report prose: Inter 400 at 11 pt, 59.5 on 332 pt, 51.8 on 289, 43.4 on 246, 28.2 on 160; Inter 400 at 10 pt, 22 on 117, 31.5 on 160, 64.2 on 332; Inter 400 at 14 pt, 48.7 on 332; Inter Tight 800 at 32 pt (−0.025 em), 20.3 on 332, 32.8 on 504; at 69 pt (−0.03 em), 14.5 on 504; Lora Italic at 21 pt (−0.02 em), 32.8 on 332.
- The label "ILLUSTRATIVE" in Inter 700 capitals at 10 pt with +0.06 em measures 77.9 pt; "100" in Inter Tight 800 at 66 pt measures 111.3 pt.
- Stroke of the capital I against the cap height (ADA 703.5.7 asks 10 to 30 percent): Inter Tight 800 24.7 percent, Inter 700 21.9 percent, Inter 400 15.1 percent (I's ink width 0.18, 0.16 and 0.11 em over a 0.73 em cap height).
- Turn 1 done, 21:08 UTC. DD15a-1 (foundations) written to the specs file.
