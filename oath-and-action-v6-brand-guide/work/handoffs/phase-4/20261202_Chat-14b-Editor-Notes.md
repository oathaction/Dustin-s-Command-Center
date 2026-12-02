# Chat 14b: editor's notes

Editor (oa-editor), chat 14b's fix pass on chapters 22 and 23. Started December 1, 2026, 23:56 UTC (date -u). Brief: `work/handoffs/phase-4/20261201_Chat-14b-Fix-Brief.md`, section 3.3. Turn 1: items 1 to 6 in the word fields of `phase4_ch22_build.py` and `phase4_ch23_build.py`.

## Routine calls

- D4-xxx | "Lockmark" leaves every alt a platform posts with a picture: chapter 23's cards, slides, squares and story in the generator, and A40's photos and A43's pages through the engineer. Each ends "Signed Oath & Action at the lower right." (the story: "Signed Oath & Action under the words"), and the sign-off drops out where the alt already names Oath & Action (A33's LinkedIn card, A34's card, A40's photo 5) | These are AL13b-8's own two choices; a reader of a post has never met chapter 08, where the guide defines the lockmark
- D4-xxx | "Lockmark" stays in the guide's own prose, specs, captions and plate alts, and in chapter 22's A25 and A27 view alts | Chapter 08 defines the term for the guide's reader (H02); those two alts describe an identity file by its parts, already name Oath & Action, and no platform posts them with a picture
- D4-xxx | A43 page 1's alt writes ampersand B as "and": "The top fifth and the bottom fifth." | Every other alt in chapters 22 and 23 writes B as "and" (Rule 23.3's B row; AL-69)
- D4-xxx | X's four-picture post (`PAGES['A35']['x_post']`): S62's title, read, and the source's publisher, title and period, then the link alone on the last line. 230 characters of words, 254 by X's count (the link counts 23) | Rule 23.3 asks the finding and its source in the post's words; the House vote is on the third square
- D4-xxx | The X post's stand-in link is oathandaction.org/charts/take-it-down-act, labeled Illustrative | The pattern of the other chart pages' links; DR-308
- D4-xxx | Rule 22.9 keeps 1.4.1 and states it in a new Links row; Rule 22.6 drops 1.4.3 and 1.4.11 and names 1.1.1 in its basis | The working email underlines every text link in both treatments (checked in the export), so the rule can say so; 22.6's rows set sizes and say nothing on contrast
- D4-xxx | Rule 22.8 says its tables run "in the order a reader reads it" and names 2.4.2 | Its row named 1.3.2 with no word for it, and its title row had no criterion (AL13b-10)
- D4-xxx | Rule 23.13's row names 1.2.5 in place of 1.1.1 and 1.4.3, and Rule 23.19's names none | 23.13's Voice row states 1.2.5; 23.19's words state sizes only (AL14-8, and the accessibility lead's chat 14 call on the map)
- D4-xxx | The transcript's step paragraph and the YouTube description's are one string, `_STEP_WAY` | The two can never differ; the description's words stay byte for byte (checked)

## Words for

For the engineer, who places them in the kit. Every word below is read from the generator where a key is named.

1. **`renderers/video-frame.mjs`, the transcript writer's last paragraph** (now `<p>The step: ${esc(r.step)}</p>`), AL14-7 and your item 2: print `PAGES['A38']['transcript']['step']` whole as that paragraph, `<p>${esc(T.step)}</p>`, keeping the present line as the fallback. The key holds "The step: " itself and reads: "The step: comment to the Census Bureau on the American Community Survey’s questions by January 4, 2027, by email to acso.pra@census.gov, naming the American Community Survey and the Puerto Rico Community Survey in the subject line, or at Regulations.gov, docket USBC-2026-0760. Comments are a matter of public record." The end frames keep `PAGES['A38']['step']`, the short line.
2. **`renderers/document.mjs`, `render()`, each page's built alt** (the `pick((W.page_alts || {})[key], ...)` fallback), BB14-1 and AL13b-8, your item 4:
   - Page 1: write the hinge headline as `${head[0]} and ${head[1]}`. The drawn B is a picture with no text, so `words.replace(/ B /, ' and ')` finds nothing and the alt reads "The top fifth the bottom fifth."
   - The closing words: in place of " A Charcoal band at the foot holds the page’s place and the lockmark." write " A Charcoal band at the foot holds the page’s place." and then, unless the alt already names Oath & Action, " Signed Oath & Action at the lower right."
   - With it, please: end each drawn block with a period where its words lack one, so "2025 1 of 6" reads "2025. 1 of 6." and "Household income The top fifth" reads "Household income. The top fifth"; on page 6, "household-income-by-fifth (Illustrative). 6 of 6." Page 1 would then read: "Page 1 of the LinkedIn document, 1,080 by 1,350 px, on Newsprint: Explainer · Household income. The top fifth and the bottom fifth. Finding · Documented: a Census Bureau survey. The highest-income fifth of households received 51.6 percent of all household income in 2025, and the lowest fifth received 3.0 percent. Record: Census Bureau, American Community Survey, 2025. 1 of 6. A Charcoal band at the foot holds the page’s place. Signed Oath & Action at the lower right."
3. **`renderers/social.mjs`, `app_a40()`, each photo's built alt**, AL13b-8: in place of " The lockmark sits at the lower right of the words, over a Charcoal band where TikTok draws its caption." write " Signed Oath & Action at the lower right of the words, over a Charcoal band where TikTok draws its caption."; where the alt already names Oath & Action (photo 5, "computed by Oath & Action"), write " A Charcoal band at the foot, where TikTok draws its caption." The same request on periods: "2015 and 2025 1 of 5" should read "2015 and 2025. 1 of 5." These alts reach the exports manifest.
4. **`renderers/social.mjs`, `app_a35()`, the stand-in alt of `x-1` to `x-4`**, the register's "A35's x squares' alt stand-in" (item 6), in chapter 11's words: `${st.name}. ${fmt(W.step_place, STEP_N[st.name], 6)} · ${st.date}. ${st.what} Above it, the bill’s path as six numbered steps: steps 1, 4, 5 and 6 done; steps 2 and 3 never happened. The band at the foot reads ${S.record}, and ${fmt(W.square_place || W.place, i, 4)}. Signed Oath & Action at the lower right.`
5. **The same file, the stand-ins no reader meets while the generator's alts stand** (only if you are in the file): line 138 (A33's card) and line 796 (A33's LinkedIn card), "…, and the lockmark." becomes "…." with the sign-off rule above; line 261 (A35's slides), ", beside the lockmark." becomes ". Signed Oath & Action at the lower right."; line 308 (A36's story), "The lockmark at the foot of the words, over a dark band" becomes "Signed Oath & Action under the words, over a dark band".

## Done

Turn 1 in both generators, from 23:56 UTC on December 1; the hand-over times are at the end of this section.

1. **AL13b-2:** `PAGES['A35']['x_post']` in `phase4_ch23_build.py`: "The TAKE IT DOWN Act went from introduction to law in four months, after the Senate took it from committee and passed it by unanimous consent. Source: Library of Congress, Congress.gov, S. 146, actions, January 16 to May 19, 2025." then, on its own line, "oathandaction.org/charts/take-it-down-act (Illustrative)". `check_limits()` gains its row: the link alone on the last line, and the words, a line break and a 23-character link inside X's 280.
2. **AL13b-8:** a helper, `_signed()`, ends each posted alt "Signed Oath & Action at the lower right." unless its words already name Oath & Action. It serves `_card_alt()` (A33's X, Threads and LinkedIn cards and their feed views), `_slide_alts()` (A35's six slides and four squares) and A34's alt; A36's story says "Signed Oath & Action under the words". Chapter 23's page words held "lockmark" 20 times before and hold it 0 times now. A40's and A43's alts are the kit's; their words are under "Words for", 2 and 3. A01's approved alt goes to board 2 ("Not fixed").
3. **AL13b-10 and AL14-8:** Rule 22.6's row reads 1.1.1 alone, and its basis names it. Rule 22.8's rule says its tables run "in the order a reader reads it", and its row and basis add 2.4.2. Rule 22.9 gains the row "Links: Underlined in both treatments, since the dark one gives a link the color of the words around it; the ask is a button", which states the 1.4.1 its row already named. Rule 23.13's row and basis read 1.2.5, which its Voice row states; Rule 23.19 names no criterion and its basis drops 1.4.3.
4. **AL14-3:** Rule 23.12 gains the row "Flashes: None: no two cuts between a light full frame, Newsprint or White, and a dark one, Charcoal, inside one second, counting the cut where a Short or a TikTok loops from the end frame back to the title frame", and its basis names 2.3.1 beside 1.2.5.
5. **AL14-7 and BB14-1:** `PAGES['A38']['transcript']['step']` holds the step with the email address and Regulations.gov's docket in words, the same string as the YouTube description's step paragraph (`_STEP_WAY`); the engineer places it ("Words for" 1). A43 page 1's "and" is under "Words for" 2.
6. **A35's `x-1` to `x-4` stand-in alt:** chapter 11's words under "Words for" 4.

Runs, under the lock: `phase4_ch22_build.py` at 00:05:05 UTC (exit 0; 11 rules, 25 specimens) and `phase4_ch23_build.py` at 00:05:05 to 00:05:06 UTC (exit 0; 24 rules, 51 specimens). `git diff --stat` at 00:05:08 UTC: the files my runs moved are `chapters/22-newsletter-and-email.json`, `chapters/23-social-and-video.json` and `specimens/s-23-3-correct.html`, with the two generators. The two manifests did not move. The LinkedIn PDF and the accessibility review were already modified by their owners before my first run (git status at 00:05:02 UTC).

Bytes: chapter 22's JSON 39,064 to 39,316, its specimens 51,751 both times; chapter 23's JSON 74,897 to 75,052, its specimens 136,250 to 136,223. On the page (strict build at 00:05:19 UTC, the kit's plates as they stood): chapter 22 354,442 to 354,691 of 386,000; chapter 23 765,805 to 765,933 of 875,000; the page 14,666,602 to 14,666,979 bytes, 444 rules, 842 specimens. Chapter 23 moves again when the kit redraws its alts.

phase4_ch22_build.py: done, design director's now, 00:07 UTC
phase4_ch23_build.py: done, design director's now, 00:07 UTC

### Turn 2 (from 00:24 UTC; this line written 00:26 UTC)

In progress: chapter 22's words for Addenda 1 to 3 placed and checked (`--check` exit 0); chapter 23 next. The full list follows when the turn closes.

## Requests

1. **Engineer:** the plates chapter 23's words now stale, A31, A32, A33, A34, A35, A36, A38, A39 and A40 (the strict build's 41 warnings at 00:05 UTC, every one "its words in phase4_ch23_build.py"), rebuilt with "Words for" 1 to 5, then chapter 23's generator again. Nothing in chapter 22's words stales a plate.
2. **The accessibility reader, for chapter 19's map (brief 3.4):** Rule 22.9 now states 1.4.1 (its Links row) and can join that row; Rule 23.12 states 2.3.1 (its Flashes row) and can join it, so the row can read Met. Rules 22.6 (1.1.1 only), 22.8 (2.4.2 added), 23.13 (1.2.5 only) and 23.19 (none) now match what the map already reads.
3. **Design director, a question only:** `PAGES['A35']['x_post']` holds X's four-picture post. If Rule 23.3's table or Rule 23.5's plate should show it, that is your layout call; I wrote no words for a new row.

## Not fixed

| Code | Source | Where | What is wrong | Suggested fix | Why not made | Status |
|---|---|---|---|---|---|---|
| AL13b-8 (A01) | Fix brief 3.3, item 2 | `work/build/app-kit/specs/a01-instagram-portrait.json`, `alt` | A01's approved alt ends "…, retrieved November 12, 2026, and the lockmark.", a studio word in an alt a platform posts | End it "…, retrieved November 12, 2026. Signed Oath & Action at the lower right." | Chapter 16 is approved (DR-329) | For Phase 4 board 2, by name |
| ED14b-1 | My read of the kit's built alts, this turn | A40's five photo alts and A43's six page alts (`renderers/social.mjs`, `app_a40()`; `renderers/document.mjs`, `render()`) | Each alt joins the drawn blocks with spaces, so a screen reader hears "2015 and 2025 1 of 5" and "Household income The top fifth" as one run | A period after each block whose words lack one ("Words for" 2 and 3) | Renderer code, the engineer's | Requested of the engineer this turn |

## Tested

- Chapter 23's `--page-words all` before and after my edits, compared key by key by script: 23 keys changed, each an alt's closing words, the new `x_post` or the new `transcript.step`. `A39.video_description` is the same string as before.
- "Lockmark" in chapter 23's page words: 20 before, 0 after.
- Alt lengths in chapter 23's page words: the longest 825 characters (A34's feed view), all under the 1,000 of AL-45.
- The X limit row, by loading the generator in memory: the words as written pass; 256 characters of words pass; 257 stop the build; a post with no link line, or with its link first, stops it.
- The working email's export (`20261128_Email-Working-Issue.html`), by script: 7 links, 6 underlined inline and the seventh the ask button; the dark query sets links (`.e-a`) to the text color (`.e-t1`), #DCD9D2, and removes no underline.
- Em dashes and the listed filler and corporate words in chapter 23's page words: 0.
- Both generators run under the lock, exit 0, and `git diff --stat` as under "Done".
- The strict build at 00:05:19 UTC: exit 1, 41 warnings, each a plate stale by chapter 23's words; 14,666,979 bytes, 444 rules, 842 specimens.
- A full read of every string I changed, in both generators, against chapter 02's rules.

## Not tested

- The strict build at 0 warnings: it waits for the engineer's rebuild of A31 to A40.
- The words the engineer places from "Words for": their alts, the transcript's last paragraph and the stand-in, until the kit is rebuilt.
- Any alt or the transcript read aloud by a screen reader.
- The chapters in a browser: I opened none.
