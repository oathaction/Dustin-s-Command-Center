# Chat 16, the editor's notes

Written December 9, 2026 by the editor (oa-editor), working from `20261209_Chat-16-Brief.md` section 4.1.

## Where I am

Item 1 done. Items 2 and 3 next, then item 4, the read.

S1 done, 15:11 UTC

## Routine calls

- D4-xxx | Rule 25.7's two pieces are named "Printed poster, 24 by 36 in" and "Photograph form, 24 by 36 in", with the switches "the printed poster" and "the photograph form" | The rule's own two terms, as its specification rows and its distance table already use them ("Headline, printed poster", "Headline, photograph form"), in the opener's "Poster, 24 by 36 in" form.
- D4-xxx | Rule 25.7's correct caption and alt stand unchanged | Both name the printed poster first and the photograph form second, in the names' own words; the side-by-side and one-to-a-row placements keep "First … then", "Under them" and "Two tall posters at one scale" true.

## Words for: the posters' names (item 1)

Written into `work/build/scripts/phase-4/phase4_ch25_words.py`, `W['poster_forms']`:

| View | Name under the frame | Switch, read after "Show the live area: " |
|---|---|---|
| `poster` | Printed poster, 24 by 36 in | the printed poster |
| `photograph` | Photograph form, 24 by 36 in | the photograph form |

## Done

- Item 1: `W['poster_forms']` written; `python3 -I work/build/scripts/phase-4/phase4_ch25_build.py --check` reports "chapter 25: 9 rules, 19 specimens built (42,424 bytes before the kit’s frames), 0 waiting, 0 words not written yet".

## Requests

None yet.

## Not fixed

| Code | Source | Where | What is wrong | Suggested fix | Why not made | Status |
|---|---|---|---|---|---|---|

## Tested

- Item 1: the in-memory check above.

## Not tested

- Item 1: the caption's scale ("about a seventh of true size on a 1,440 px screen and about an eighth on a 390 px phone") against the new side-by-side pieces. The editor runs no browser; the main session's build and the creative director's look measure it.
