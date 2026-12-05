# Chat 15b review: evidence and balance (ST, NB)

Written December 5, 2026 by the evidence and balance reader, from 03:58 UTC. In progress; this file grows as the checks run.

## 1. Score

Pending.

## 2. Must fix

**ST-1. Louisiana's note on the explainer's back is out of date and contradicts the sheet's own definitions.** Where: A45 back, S106's second note, "Louisiana, multi-party: closed primaries for Congress, its top court, utility regulator and school board."; its words in `phase4_ch25_words.py` (P01 notes), `chart-kit/specs/s106.json` through `ch24_25_chart_specs.py`, and the qualification in `work/build/data/eac-primary-types-2026-counts.meta.json`. What is wrong: (1) Act 7 of the 2026 Regular Session, signed May 14, 2026, cancelled Louisiana's closed party primaries for the U.S. House and moved the House races to the fall open primary of November 3, 2026. Louisiana's Secretary of State's Types of Elections page, read at 04:02 UTC today, lists the 2026 closed party primaries as "U.S. Senator, La. Supreme Court Justice, Public Service Commissioner (PSC), and Board of Elementary and Secondary Education Member (BESE)", and links the Act 7 release (May 14, 2026: "The U.S. House races previously scheduled under the closed party primary system are officially cancelled"). So "Congress" was not true on December 1, 2026. (2) The same page says "No Party" voters "can choose to participate in the Democratic or Republican party primaries", so by the sheet's own definition ("Closed: only a party's members vote in its primary") these are not closed primaries; chat 15a's research lead recorded the same (Report Figure Check, row 208: "congressional primaries now work like Open to Unaffiliated"). The six counts do not change: Louisiana stays multi-party either way. Fix: "Louisiana, multi-party: from 2026, primaries for the U.S. Senate, its top court, utility regulator and school board are party primaries, where voters in no party choose one." Add Act 7 of the 2026 Regular Session to the source line after Act 1 ("Louisiana Legislature, Act 1 of the 2024 First Extraordinary Session and Act 7 of the 2026 Regular Session, as its Secretary of State describes them in Types of Elections ... Retrieved December 5, 2026"), and correct the sidecar's qualification ("its primaries for Congress ... are closed party primaries"; "counted by its congressional primaries, open to unaffiliated voters would be 9") to name the Senate. Owner: the editor (words), then Engineer P (S106's spec, the sidecar through the data writer, A45's rebuild); I sign the changed words.

## 3. Should fix

Pending.

## 4. The named places

Pending.

## 5. For Dustin

Pending.

## 6. Tested and Not tested

### Tested

Pending.

### Not tested

Pending.
