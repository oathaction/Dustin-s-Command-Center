# Chat 14, editor's notes

Editor (oa-editor), chat 14, December 1, 2026. Part A first: QC13b-2, the places in chapters 22 and 23 where reader text says "the studio" (the brief's section 3.2). Part B's words for chapter 23's new channels come later, in turns with the design director.

Started 20:01 UTC. Read: my role file, `CLAUDE.md`, chapter 02's writing rules, the chat 14 brief, handoff V37 sections 1 to 3, the decision log's chat 13b section to D4-736 (DR-348 to DR-352 among them), the register's chat 13b section and the quick check's `codes` entry. Engineer Q's notes held no diagnosis when I finished (20:08 UTC), so I traced each hit myself.

## Where the 46 hits come from

I counted "the studio" on the page of record the main session built at 19:53 UTC (`c14/main/guide.html`): 46, the check's count exactly. Every one comes from a word field in the two chapter generators. None comes from a renderer, a spec or the platform specifications JSON.

- Live text in the chapter JSON, 15: the basis lines of Rules 22.2 to 22.6, 22.11, 23.1, 23.6 and 23.10; the spec rows of Rules 23.4, 23.6 and 23.8; chapter 23's opening paragraph; and one source line in each chapter.
- Inside the kit's plates, 31: the frames' status label, `FRAME['estimate']`, which the tags of A22, A25, A27, A30, A31, A32, A35 and A37 append; A30's footprint overlay label; and the view alts of A22 (`x-sizes`, `instagram-sizes`), A27 (`crops`), A30 and A32 (`profile-1440`, `profile-390`) and A35 (`x-grid`), which the frames carry as names.
- The renderers hold "the studio" only in stand-in strings they use when the generator gives no words, and the generators give words for every one. Those stand-ins are under "Words for" below.
- No generator or renderer prints the platform specifications JSON's notes, so it needs no words from me.

## Routine calls

- D4-xxx | The frames' status label reads "our estimate, not measured" in both generators (`FRAME['estimate']`) | The brief's section 3.2 and house rule H11 (the guide speaks as we and our), as chapters 16 and 20 do; the label keeps D4-679's two facts and changes only whose estimate it names
- D4-xxx | "the studio’s drawing" in the four profile alts of A30 and A32 becomes "as we drew it" | Read aloud, "as we drew it" says the same fact, a drawing and not a capture, the way a person would say it; chapter 16 writes "We drew the 0:08 and 0:30 frames"
- D4-xxx | Rule 22.11's basis reads "Our standard, set by our accessibility lead" | The same two facts, whose standard and who set it, in the guide's voice; approved chapters repeat "our" in one basis line ("approved by our founder and editor … our choice of the three sizes")
- D4-xxx | Chapter 23's opening says "elsewhere we give our estimate and label it so" | The sentence already speaks as "us" and "we" in its first half, so the second half now keeps one voice
- D4-xxx | The manifest notes of `s-23-4-correct` and `s-23-8-correct` say "our estimate" too | They print only as a fallback caption on the proofs page, where neither specimen sits, so no reader meets them today; one voice in the file costs nothing and keeps a later fallback clean
- D4-xxx | The renderers' stand-ins and the specs' `plate_line` go under "Words for", unedited | Neither reaches the guide page (the generator's words replace the stand-ins; `plate_line` prints on the kit's own plate page), and both files belong to another owner
- D4-xxx | I proved the kit's redraw in my scratch only (`--plates`, `--exports` and `--out` in my folder), and wrote no plate or export in the repository | The plates and exports are the kit's output, which the engineer redraws in its turn

## Words for

Low priority: none of these reaches the guide page today. Place them when the file is open anyway, and fold the specs into the same kit rebuild, since a spec is one of its plate's inputs.

Engineer Q (renderers, the stand-ins used only when the generator gives no words):

| File | Where | Now | New words |
|---|---|---|---|
| `work/build/app-kit/renderers/substack.mjs` | `logo()`, the fifth argument of `sizes_view(… 'x-sizes' …)` | Cut to a circle at 134, 80 and 40 px, the sizes the studio estimates for X. | Cut to a circle at 134, 80 and 40 px, the sizes we estimate for X. |
| `work/build/app-kit/renderers/substack.mjs` | `logo()`, the fifth argument of `sizes_view(… 'instagram-sizes' …)` | Cut to a circle at 150, 77 and 32 px, the sizes the studio estimates for Instagram. | Cut to a circle at 150, 77 and 32 px, the sizes we estimate for Instagram. |
| `work/build/app-kit/renderers/substack.mjs` | A27's `crops` alt stand-in, `pick(VA(W, 'crops'), 'A27 crops alt', …)` | … the sizes the studio estimates for Substack’s lists; every word and mark stays whole in both. | … the sizes we estimate for Substack’s lists; every word and mark stays whole in both. |
| `work/build/app-kit/renderers/social.mjs` | A35's `x-grid` alt stand-in | … each square cut to its centered 2:1 band, the studio’s assumption: each cell keeps … | … each square cut to its centered 2:1 band, our assumption: each cell keeps … |
| `work/build/app-kit/renderers/social.mjs` | A30's `profile-${w}` alt stand-in | Oath & Action’s profile on X at a ${w} px window, the studio’s drawing: … | Oath & Action’s profile on X at a ${w} px window, as we drew it: … |
| `work/build/app-kit/renderers/social.mjs` | A32's `profile-${w}` alt stand-in | Oath & Action’s profile on Instagram at a ${w} px window, the studio’s drawing: … | Oath & Action’s profile on Instagram at a ${w} px window, as we drew it: … |

The specs' plate lines (whoever holds `work/build/app-kit/specs/`; they print on the kit's own plate page):

| File | Key | New words |
|---|---|---|
| `a22-avatar-tile.json`, `a23-substack-wordmark.json`, `a25-substack-email-banner.json`, `a26-substack-post.json`, `a27-substack-share-image.json`, `a28-substack-welcome.json` | `plate_line` | Drawn by the application kit at build. Substack’s own parts are labeled boxes; sizes the research lead has not measured are labeled as our estimate. |
| `a30-x-profile.json` to `a37-link-cards.json` (eight files) | `plate_line` | Drawn by the application kit at build. Each platform’s own parts are labeled boxes; positions not measured are labeled as our estimate. |

Left as they are, since no reader meets them: the build fault message in `email.mjs` ("over the studio's 40,000"), the kit's measurement page title in `oa-app.mjs`, `safe_basis: 'studio'` in `video-frame.mjs` and A21's spec (a data value), and the platform specifications JSON's `studio-choice` values and notes (research data no page prints).

## Done

- **QC13b-2, the words (20:04 UTC).** 28 recasts, each keeping its sentence's facts and changing only the voice, applied by a script that refused to write unless each original occurred exactly once (`c14/editor/recast_studio.py`):
  - `phase4_ch22_build.py`, 11: `W['sources']` (“Source: our measures of published Substack pages: …”); `FRAME['estimate']` (“our estimate, not measured”); A22's `x-sizes` and `instagram-sizes` alts and A27's `crops` alt (“the sizes we estimate for …”); the basis of Rules 22.2, 22.4 and 22.5 (“our measure of live Classic publications”), 22.3 (“our measure of Substack’s welcome page”), 22.6 (“our measure of Substack’s column”) and 22.11 (“Our standard, set by our accessibility lead”).
  - `phase4_ch23_build.py`, 17: the opening paragraph (“elsewhere we give our estimate and label it so”); Meta's source line and the basis of Rule 23.6 (“our measure of a public Threads profile”); `FRAME['estimate']`; A30's footprint overlay (“The avatar’s footprint, our estimate, not measured”); the four profile alts of A30 and A32 (“as we drew it”); A35's `x-grid` alt (“our assumption”); Rule 23.1's basis (“our measures of Threads’ avatar …”); the spec rows of Rule 23.4 (“The lower left, 400 by 200 px, our estimate”), 23.6 (“drawn about 430 px tall on a desktop, our estimate”) and 23.8 (“3:4, reported; we keep to it either way”); Rule 23.10's basis (“which we use for organic posts”); the manifest notes of `s-23-4-correct` and `s-23-8-correct`.
  - Neither generator now holds the word "studio" on any line.
- **Both generators run under the lock** (20:05:02 and 20:05:05 UTC, exit 0): chapter 22, 11 rules and 25 specimens; chapter 23, 10 rules and 21 specimens. `git diff --stat` after both runs: the two generators, `chapters/22-newsletter-and-email.json`, `chapters/23-social-and-video.json` and `specimens/manifest-social.json`, 47 lines in and 47 out. No other file moved; no specimen file changed, since every hit sat in the chapter JSON, the manifest or the kit's words.
- phase4_ch22_build.py: done, Engineer Q’s now, 20:09 UTC
- phase4_ch23_build.py: done, Engineer Q’s now, 20:09 UTC

## Requests

- **The engineer in its turn (Engineer Q), the kit's rebuild of A22, A23, A25 to A37** (15 plates) once my words are in, after or with its own fixes, then the strict build. `FRAME` is part of every application's words, so all 15 plates are older than their words now, and a strict build stops on them (51 warnings). My scratch run shows what the rebuild gives: 0 warnings and no "the studio" on the page. Its run order: S95's cards first (`node work/build/chart-kit/oa-chart.mjs build s95 --grounds newsprint --no-sweep --out $TMPDIR/oa-chart-s95`), or A34 stops with "S95's card PNGs are not in …". My words move no export: all 37 exports the scratch run wrote match the repository's byte for byte.

## Not fixed

| Code | Source | Where | What is wrong | Suggested fix | Why not made | Status |
|---|---|---|---|---|---|---|
| QC13b-2 (plates) | The quick check's `codes` entry; my strict build at 20:05 UTC | `work/build/app-kit/plates/a22.json` to `a37.json` | Until the kit redraws them, the plates still print the old words: 31 "the studio" inside them, and the strict build stops on 51 warnings that they are older than their words | The kit's rebuild of the 15 plates (Requests) | The plates are the kit's output, redrawn by the engineer in its turn | Waiting on the kit's rebuild; proved in scratch |

## Tested

- The page of record (`c14/main/guide.html`, 19:53 UTC): 46 "the studio", each traced to a generator word field (the list above).
- `py_compile` on both generators after the edit: both compile. I removed the two bytecode files it wrote.
- The strict build on the repository as it stands, to my scratch (20:05:18 to 20:05:39 UTC): exit 1, 51 warnings, every one a kit plate older than its words (A22 5, A23 3, A25 3, A26 6, A27 2, A28 4, A29 7, A30 4, A31 2, A32 3, A33 4, A34 2, A35 4, A36 1, A37 1); 14,237,762 bytes, 24 chapters, 430 rules, 812 specimens; chapter 22 348,640 bytes (348,717 before, 77 fewer), chapter 23 347,744 (347,837 before, 93 fewer); "the studio" 31 times, all inside the stale plates.
- The kit's A22 to A37 drawn into my scratch from my words (20:06:06 to 20:06:46 UTC; A34 again at 20:07:05 after S95's cards, exit 0), with the strict build against those plates (`--app-plates`, 20:07:15 to 20:07:37 UTC): exit 0, 0 warnings, 14,237,438 bytes, 24 chapters, 430 rules, 812 specimens; chapter 22 348,587 bytes (130 fewer than before), chapter 23 347,473 (364 fewer). "the studio" on the page: 0. "studio" in chapters 22 and 23: 0; the four left on the page sit in chapters 16 (“YouTube Studio”), 20 and 21, approved and untouched.
- No "studio" in any scratch plate A22 to A37, the two chapter JSON files, any `s-22-*` or `s-23-*` specimen or either manifest.
- Em dashes: none in the two chapter files or in my added lines.
- The 37 exports the scratch kit run wrote, compared byte for byte with the repository's: 0 differ.
- `git status` after every step: only my five files and the design director's notes (not mine) changed; no stray file of mine in the repository.

## Not tested

- `guide_check.js`: only Engineer Q (on a scratch page) and the main session run it, so the check's `codes` entry has not been rerun. My count of "the studio" on the proof page reads the HTML with the check's own pattern (`\bthe studio\b`, case-insensitive), not the check's text walk.
- The repository's plates: I did not redraw them, so the page of record still shows the old words inside the frames until the kit's rebuild.
- The new words read aloud by a listener other than me.
- A process lapse to record: at 20:07:00 UTC I ran the browser gate in the same command as S95's chart build and A34's kit build, and the gate said "WAIT: 2 browsers open" while both ran (each closed its browser; both done by 20:07:05, exit 0). I opened no browser after that, and I will run the gate alone and read it before any later run.
