# Chat 14b review: evidence and balance (ST, NB)

Started December 1, 2026, 23:56 UTC, by the evidence and balance reader (statistics, then nonpartisanship). Work in progress at 00:06 UTC on December 2; this file grows as the review runs. Downloads and scripts sit in `/tmp/claude-0/-home-user-Dustin-s-Command-Center/720e708c-26eb-5d5b-9f1c-9889b1d2f4f0/scratchpad/c14b/review/evidence/` (`dl/` and `scripts/`).

## 1. Score

(pending)

## 2. Must fix

(pending; drafting)

## 3. Should fix

(pending; drafting)

## 4. The named places

### Place 3, every figure checked with the keys (in progress)

Rebuilt so far, by my own scripts from today's live sources:

| Figure | Where it prints | Live source read today | Result |
|---|---|---|---|
| S04: reported voting by age, 2020 and 2024 (51.4, 62.6, 71.0, 74.5; 47.7, 60.2, 70.0, 74.7), the gap 23.1 to 27.0, every change and margin (1.7, 1.0, 0.96, 1.1; gap 1.4, 1.5, change 2.0) | A38's frames, captions (WebVTT and SubRip), transcript; Rules 23.11 to 23.14 | Census API, `cps/voting/nov` microdata for 2020 and 2024 with the supplement weight, citizens 18 and over; the Source and Accuracy statements `cpsnov20.pdf` (Table 8, b 5,411) and `cpsnov24.pdf` (Table 7, b 6,643) from www2.census.gov | Every rate matches Table A-1 to the tenth (microdata 51.43, 62.57, 70.97, 74.48; 47.73, 60.22, 69.96, 74.69); every citizen base matches the data file to the thousand; every margin reproduces from the published b parameters |
| S76: $1,384.1 million from individuals, 61 percent of all 2024 House campaigns took in, 1,926 candidates | A33's `linkedin` card and its post words; Rule 23.22 | FEC bulk file `webl24.zip` as posted December 1, 2026 (06:31 UTC file time), and the keyed API's `/v1/candidates/totals/` for a spot check | Exact to the cent on all 16 lines; 1,926 House candidates; 60.94 percent on the chart's net-transfer basis (60.83 on gross receipts), so 61 either way; the API's receipts for the top House campaign equal the file's |
| S18: income shares by fifth, 2025 (2.96, 8.53, 14.36, 22.57, 51.58; top 5 percent 23.11; margins 0.01 to 0.08) | A43's six pages and the PDF; Rule 23.23 | Census API, `2025/acs/acs1`, B19082_001E to _006E with margins, United States | Exact |
| S20: homeownership under 35, 35.0 to 37.0; 35 to 44, 58.5 to 60.8; the three older groups; margins 0.6, 0.5, 1.0, 0.4 and the changes' 0.78 and 1.08 | A40's five photos and description; Rule 23.19 | census.gov, HVS `ann25t_17.xlsx`, `ann25t_b5.xlsx`, `ann15t_b5.xlsx` | Exact; Table 17's note confirms October 2025 was not collected |
| S28: civic and social organizations, 32,054 to 24,698 locations (23 percent fewer), 314,723 to 201,423 employees, low of 166,962 in 2021 | A26's post, its chart block and words; Rule 22.6 | Census API, County Business Patterns 1998 to 2023, NAICS 813410 under each year's code list | All 26 years match, locations and employees |
| S29: newspaper publishers, 401,373 to 91,350 employees, peak 413,951 in 2001, a fall in every year after | A29's email, its plain-text part and chart PNGs | Census API, County Business Patterns 1998 to 2023, NAICS 511110 | All 26 years match; 2023 is served under the 2017 code list, as the data note says |
| S17: 274 public laws, 118th Congress, fewest of the ten from the 109th | A33's `x` card, A32's grid, the X post words | Congress.gov API, `/v3/law/{congress}/pub`, 109th to 119th | Counts match exactly; but see ST-1: 65 of the 274 became law in January 2025 |
| S62 and "Public Law 119-12": S. 146 introduced January 16, 2025; discharged and passed the Senate by unanimous consent February 13; passed the House 409 to 2 under suspension April 28; signed May 19 | A35's six slides and X's four squares; A32 | Congress.gov API, `/v3/bill/119/s/146` and its 23 actions | Every date, the vote, the two-thirds rule and the law number match; no recorded Senate vote, as printed |
| S95 and S19: imprisonment rates, Massachusetts 96, Mississippi 652, all states 318 per 100,000, end of 2023 | A32, A34, A36; Rules 23.8 to 23.10 | BJS `p23st.zip`, `p23stt07.csv` (version of September 30, 2025) | Exact; the six integrated systems (footnote b) as printed; no Prisoners in 2024 tables at BJS's addresses today (404) |
| S24: business applications up in every state and DC, 62 percent nationwide, Wyoming quadrupled | A37's link cards and post words | census.gov `bfs_monthly.csv`, today's file | Exact for the release the source line names (September 2026, October 14); today's file, after the Bureau's annual revision, gives 62.8 percent (prints 63), Wyoming 315 percent, DC still the least at 22; see ST-4 |
| S84: 30 states and DC above $7.25 on January 1, 2024; 14 and DC on January 1, 2010 | A31's Threads card and post | The Department of Labor's page refused this session (HTTP 403); recounted by my own parser from the research lead's saved copy of November 12 | 31 jurisdictions (30 states and DC) and 15 (14 and DC), matching |
| FU1: Federal Register document 2026-22322, Census Bureau, 91 FR 68928, November 2, 2026, docket USBC-2026-0760, comments by January 4, 2027, acso.pra@census.gov | A38's end frames, captions, transcript; A40's photo 5 and description; Rule 23.12 | federalregister.gov API and the Government Publishing Office's HTML edition | Every part matches, the email address decoded from the GPO page |
| AmeriCorps' request: 2026-22216, 91 FR 68497, October 30, 2026, docket CNCS-2026-0364, closes December 29, 2026 | A26's step; chapter 22's intro and sources | The same two | Every part matches; the step is open for 27 more days |
| The FDA's NAC rule: 2026-23351, docket FDA-2025-N-2699, November 17, 2026, comments to January 19, 2027 at 11:59 p.m. Eastern Time; NAC approved as a drug in 1963; two citizen petitions in 2021; the three quotations and their pages (73720, 73722, 73723) | A29's last story and its plain-text part; A28's welcome step | The same two | Every fact, quotation and page matches |

## 5. For Dustin

(pending)

## 6. Tested

(pending; see the table above)

## 7. Not tested

(pending)
