# Apply 3b: the text diff of stage 3, stage 2's page against the page of the closing run

Oath & Action Brand Guide, Edition 06. December 30, 2026. Written by the editor (ED) for the main session and for Dustin. It answers one question: did any word a reader sees or hears move in stage 3, B26, that no row or decision accounts for?

## Not mapped

**None.** Five units changed, and each is mapped below. No unit is guessed.

## B26's spans changed no word

**The diff shows it, and my own count agrees.** The tool compared 1,610 units and found words moved in five, none of which is a headline that B26 spans. The new page holds 320 spans of one letter that the old page does not (240 with `letter-spacing` in their style and 80 with a class, every one of the 80 an r). With each span read together with the letters beside it, the two pages' words differ only by the words of the five units below: nothing else left and nothing else arrived.

## The two builds and the tool

- Old: `/tmp/claude-0/s/430769914178/scratchpad/close3/guide.html`, stage 2's page at commit a5d18f07 with the design director's fixes in, 15,660,141 bytes, built at 22:59 UTC on December 29.
- New: `/tmp/claude-0/s/430769914178/scratchpad/close4/guide.html`, the page of stage 3's closing run, 15,674,355 bytes, built at 00:08 UTC on December 30 (commit db23452e).
- The diff: `work/handoffs/apply-3/20261230_Apply-3b-Stage-3-Text-Diff.json`, made by the main session with `work/build/scripts/apply/apply_text_diff.py`. The tool reads text, alts, labels and titles, the strings of JSON data, and one hash for a unit's other scripts. It does not read a word a style sheet prints, a word a script makes when the page runs, or a change of white space alone.

## The counts

| What | Count |
|---|---|
| Units compared | 1,610 in each page |
| Units with words that moved | 5 |
| Runs of words that moved, by the tool's count | 21 |
| Ids added, ids removed, units in another order | 0, 0, 0 |
| Units with a changed inline script | 0 |
| Units with a change of white space alone | 0 |
| **Units mapped** | **5 of 5** |
| **Units not mapped** | **0** |

## The five units

K1, K2c and K3 and rows 24.2a and 24.2b are in the editor's notes, `20261229_Apply-3b-Editor-Notes.md`, “Words for stage 3”. B26 is approved in DR-466, with its reach in D5-757 and its form in the brief's section 3.5 (Spec 17b); DR-505 approves K3 by name.

| Unit | Runs | What left | What arrived | The row or decision |
|---|---|---|---|---|
| `top` | 1 | “built December 29,” | “built December 30,” | The build's own date |
| `colophon` | 3 | “December 29,” twice, and “22:59” | “December 30,” twice, and “00:08” | The build's own date and time |
| `rule-06-4` | 2 | (none) | Two new rows after “Label”: “After r: 0 in the title, section and figure styles, so the arm of the r clears the next letter” and “Word space in print: +0.025 em in every display line at 32 pt and above (Rule 24.2)”. Two new sentences at the end of the builders note, from “In the title, section and figure styles, the build wraps each r that a letter follows in a span of its own” to “and it stays as close to the r as it stands today.” | K1, K3 (DR-505) and K2c (B26). **Word for word:** I compared each run with my row by script, and each is equal to the last character. K2 and K2b, both withdrawn, are nowhere on the page |
| `rule-24-2` | 2 | “on feature pages” and “69/66 pt:” | “on feature pages, with a word space of +0.025 em” and “69/66 pt, with a word space of +0.025 em:” | Rows 24.2a and 24.2b, which I typed at 23:08 UTC on December 29 (B26; DR-505 says these two rows carry the value). **Word for word** in the words module and in the built chapter |
| `fig-s-24-opener` | 13 | Thirteen pictures' weights in KB: 234, 264, 377, 292, 322, 284, 316, 193, 331, 341, 386, 310, 185 | 236, 262, 373, 293, 326, 281, 314, 196, 330, 340, 384, 309, 186 | B26: the brief's page pictures were built again with the word space and the spans in their display lines, and the plate prints each file's weight. The export compare of stage 3 lists 18 of the brief's 20 page pictures as moved, each inside its display lines' boxes (`20261230_Apply-3b-Stage-3-Export-Compare.txt`); thirteen of those weights change when rounded to a whole KB |

## What this read cannot see

- A word a style sheet prints, a word a script makes when the page runs, and a change of white space alone.
- Where a line now breaks, and how wide a gap is. Those are the engineers' pixel proofs and the design director's look.
- The page as a reader sees or hears it. I opened no browser and ran no screen reader; the accessibility lead's R15 tests prove a heading's name.
