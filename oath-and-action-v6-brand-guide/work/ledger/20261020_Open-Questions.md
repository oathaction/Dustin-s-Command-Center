# Open questions for Dustin

Factual, rights and model questions only Dustin can answer, ranked by how much later work depends on them. Each carries the default the studio follows until he answers. Design choices with recommendations go to the gate where boards show them, listed at the end.

Opened at Gate 0, October 20, 2026. Q-11 to Q-14 added at Gate 1, October 21, 2026. Q-15 and Q-16 added October 29, 2026.

## Open

| # | Question | Why it matters | Default until answered | Raised by |
|---|---|---|---|---|

## Answered

| # | Question | Answer | Date |
|---|---|---|---|
| Q-12 | Will a trademark attorney run clearance on OATH & ACTION, the monogram and a standalone ampersand before launch? | Yes, before Phase 5's release; chapter 04 says so in one sentence until the attorney reports (DR-291, board 3 reply 23). At Gate 4, "release" reads as the public relaunch: Gate 5 does not wait on the attorney, and the clearance runs before the marks go public (G4-08) | November 20, 2026; read at Gate 4, December 9, 2026 |
| Q-18 | Atlas V7's issue I062 cites KFF for “more than 25 million disenrolled, 69 percent for procedural reasons”. CMS's own renewal outcomes for renewals due April 2023 to March 2024 sum to 22,914,537 ended, 15,966,431 of them (69.7 percent) for procedural reasons. Should the atlas's V7.1 date I062's count to KFF's period, or keep it as written? | Answered at board 2 under DR-264 ("as each item recommends"): V7.1 prints KFF's period beside the 25 million wherever the atlas gives the figure without one, and keeps the figure; the guide keeps CMS's figures with CMS's period on S65 and corrects nothing in the atlas (V7.1 issue list). Moved here on November 16 from Open, where it had stayed by mistake (D3-2264) | November 13, 2026 |
| Q-11 | Can the environment's network access be widened before Phase 3? | Answered in practice (DR-222): census.gov, fec.gov, api.congress.gov and data.gov answer from the container; bls.gov and Missouri's secretary of state return 403 through their own checks for automated visitors. Phase 3 plans on public data downloads | November 11, 2026 |
| Q-14 | Who made page 14 of `pics_i_like.pdf`, the rendered data visualization study? | Dustin made it with ChatGPT, describing what he wanted; no outside sources were used (DR-212). It is Oath & Action's own design study, and a reference that does not ship | November 10, 2026 |
| Q-17 | Can you add the Atlas V7 HTML file to `source/` before Phase 3? | Dustin uploaded it on November 10. It matches the Phase 0 manifest byte for byte (3,109,589 bytes, SHA-256 05e26c6b…c97649). Under `.gitignore` it stays out of the repository, so it lives in each container only while a session holds it (D2-711) | November 10, 2026 |
| Q-16 | Which tool made the Civic Line sheets, and under what terms? | ChatGPT, in Dustin's own conversation over several rounds of describing what he wanted and the look; no one else's work was a source. The plan was not stated for these sheets (DR-144) | November 9, 2026 |
| Q-13 | Can you show the marks to five or more real readers before Gate 2? | Yes at first (DR-68). Withdrawn November 10: no reader tests before launch (DR-202) | November 6 and 10, 2026 |
| Q-15 | How should each Civic Line icon sit in its 128 square? | Option 3, the capped fit, as the studio recommended (DR-08) | October 29, 2026 |
| Q-01 | Are any of these real: bills H.4212, S.0876 and H.1180; "Chair Whitcomb"; the "Merrimack Valley Civic Lab"; the testimonial readers Maria T., Derek O., Priya N., Hank W. and Rosa M.; the citation "M.G.L. c. 53, § 37"; the Melrose Public Library event? | Default accepted: all are invented. Label each "Illustrative" beside the item, or replace it with a checked real example | October 21, 2026 |
| Q-02 | Which tool made icon studies 04, 05 and 08, under which ChatGPT plan, and did any outside image go into a prompt? Studies 01, 02, 03, 06, 07 and the atlas mockup carry signed records naming ChatGPT's image tool | Made with ChatGPT on the plan Dustin describes as "pro plan 6.1 Sol High effort ($20/m)". No outside images went into the prompts; the prompts described design aesthetics only | October 21, 2026 |
| Q-03 | Is Oath & Action the owner of Concepts V1 and V2, the Atlas Visual System and Atlas V7, including their diagrams? | Yes. Oath & Action owns all atlas work, including Concepts V1 and V2, the Atlas Visual System and Atlas V7 | October 21, 2026 |
| Q-04 | Will there be a photography commission or licensed documentary images before launch? | Not decided. Use placeholders and full photography rules for now. At Gate 4: no commission before Gate 5; the labeled placeholders ship and the question stays "not decided" until relaunch (G4-04) | October 21, 2026; Gate 4, December 9, 2026 |
| Q-05 | Do you hold any stock licenses (Adobe Stock, iStock, Getty, Alamy, Shutterstock)? | Dustin believes none are held. Assume none | October 21, 2026 |
| Q-06 | Where do data-viz references 25 to 28 come from? They show private people's names in video-call tiles | Screenshots of a search Dustin ran, not fully cropped by accident. Study only | October 21, 2026 |
| Q-07 | Should the V7 model inconsistencies go to a V7.1 of the atlas: grade labels that differ by record type, D6 typed as a flow but described as a stock, 113 of 126 route entries without a check date, 38 effect values carrying qualifiers beyond the seven codes, and the colliding IDs (variables B2 to B5 against loops B2 to B5)? | Yes. Prepare an issue list for an atlas V7.1. Done: `work/handoffs/phase-1/20261021_Atlas-V7-1-Issue-List.md` (27 items) | October 21, 2026 |
| Q-08 | Which platforms matter at launch? | The default list is correct. Add TikTok (October 21). Updated November 20 (DR-292): Substack, X (Twitter), Threads, Instagram, YouTube, TikTok, LinkedIn and the Oath & Action website, each by name | October 21 and November 20, 2026 |
| Q-09 | Can the studio open web pages for research? This cloud environment blocks page fetches, so award and license wording rests on search results from official domains | Yes. Dustin will grant more access when asked. Requested October 21 | October 21, 2026 |
| Q-10 | Where should examples come from? | National audience. Massachusetts examples may appear, without a heavy focus | October 21, 2026 |
| DC-01 | How far can an Act piece go? | Labeled positions allowed | October 20, 2026 |
| DC-02 | May the pillar marks be redrawn? | Yes, from one shared skeleton | October 20, 2026 |
| DC-03 | Should the atlas use the guide's fonts? | Converge on Inter Tight, Inter and Pillar Red | October 20, 2026 |
| DC-04 | Is the voice line locked? | Editable, with any revision shown at Gate 1 | October 20, 2026 |

## Design decisions scheduled for later gates

Gate 1, with boards: brand strategy and the labeled-position pattern; the voice line revision; the two pillar-mark directions; the topic grammar; each identity refinement (wordmark spacing and small-size masters, the ampersand drawing, clipped outlines, lockmark small sizes, conflicting minimum sizes); the red ampersand on Prussian; the evidence line code (the studio recommends V7's: dotted hypothesis, dashed plausible, dash-dot contested, solid documented and well-supported); grade display words; the typed ID chip format and a Standards rule prefix; the ordinal effect mark; the color jobs, including Verdigris; the guide architecture and navigation; the token architecture; the atlas bases (Concepts 03, 09, 10 and 11, with 07 Loop Card proposed as a fifth).

Gate 2 for Phase 3: the diverging palette hue pair; whether to replace illustrative chart specimens with Atlas V7 data; tracker examples as real bills with sources or as invented examples labeled beside the item.
