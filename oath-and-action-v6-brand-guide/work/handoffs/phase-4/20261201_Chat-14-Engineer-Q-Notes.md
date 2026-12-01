# Chat 14: Engineer Q's notes

Engineer Q, chat 14, Part A (brief section 3.1). Started 19:59 UTC, December 1, 2026. Step 1 is the diagnosis; in this step no repository file changes except these notes. Scratch: `/tmp/claude-0/-home-user-Dustin-s-Command-Center/3e13566b-d36f-51c2-b4d8-79d03d8d1293/scratchpad/c14/engineer-q/` (pages, results, `scripts/diag.js` and `scripts/diag2.js`, both read-only, and `head/`, the two generators as committed).

## Routine calls

- D4-xxx | The fast loop builds chapters 14, 22 and 23 with `proofs.json`, not 22 and 23 alone | A page of 22 and 23 alone carries no chart kit style (chapter 14 is the first to draw a chart) and no proofs captions, so it reads 19 chart words in frames at 1.00 to 1.12 to 1, 19 more codes from the proofs appendix and one 200 percent zoom fault the page of record does not have (D4-695 built its review page the same way)
- D4-xxx | The diagnosis reads the generators as committed (HEAD), saved to scratch `head/` | The editor's turn on both generators began at 20:04 UTC; the failed check ran on the committed text, and my scratch copies of the chapter files match HEAD byte for byte
- D4-xxx | The hatch patterns take a suffix a view, not one pattern a plate | A view placed alone (A30 profile-390 in `s-23-opener`) would lose its pattern, W12b-1's own fault; bytes unchanged; the design director agreed (20:20 UTC)
- D4-xxx | The feed width comes from each card's own export floor (13 × width ÷ floor) | DD-2 set each floor as 13 px at the feed's width, so the number needs no second source: 390 for the cards, A27 and X's header
- D4-xxx | The marks of DQ-1 and DQ-3 go on the guide's frame only, never on an export page | The working email is an export (HTML); a mark there would move a file a reader downloads
- D4-xxx | One numeral a layer's words across an application's views | Two views in one row then key alike; a row of a later view starts at 2 or 3 (EQ14-1)
- D4-xxx | A keyed numeral leaves typeScale for the overlay keys test | It is drawn at the frame's scale, so no size holds at every window; the floor is what a reader needs
- D4-xxx | `oa-app.mjs` passes a view's `legend` into the plate | The plate's view fields are listed there; a legend kept in the frame's markup would cost the page its bytes twice. The edit staled every plate; chapters 16, 20 and 21's run orders cleared them with no export and no chapter file moved
- D4-xxx | Each chapter's run order runs as its own kit process | A21 built after A04 to A20 in one process lost five inputs from its record (the kit records a file only where a plate reads it first)
- D4-xxx | The legend's style is a `<style>` block of its own | Inside the rows' block it split chapter 20's shared block (C1 step 3a) and moved chapter 20's section by 491 bytes

## Diagnosis

Written 20:13 to 20:17 UTC. Every figure below comes from runs I made today on scratch pages, not from the results file alone.

### How I read it

1. **The fast loop reproduces the 14 failures.** `guide_build.py --chapters <scratch>/chapters14 --out <scratch>/p142223.html` (copies of `14-*.json`, `22-*.json`, `23-*.json` and `proofs.json`; no other option, and not `--strict`, which fails on the specimens no chapter places) builds in about 7 seconds; `node work/build/scripts/phase-2/guide_check.js <page> --quick --no-captures` runs in about 3.5 minutes. Its 14 failures in chapters 22 and 23 match the results file message for message at both widths (the same 17 and 18 specimens and sizes for typeScale, 46 codes in the same 21 places, the same first items for under13, contrast, lockedLines and stateWords, the same duplicate ids). It adds 9 failures that belong to chapter 14 standing alone (a link to Rule 15.22 at both widths and the selection guide's road link to it; G-4 and four key-path steps on `s-14-143-correct`), which the page of record does not have; the loop reads past them.
2. **A page of 22 and 23 alone does not reproduce them exactly** (`p2223.html`, 50 seconds): codes 65 (19 more from the proofs appendix, whose captions print decision codes when `proofs.json` is absent), contrast 20 (chart words inside frames at 1.00 to 1.12 to 1, because the chart kit's `.oac-*` style arrives with chapter 14, so chart text takes the default ink), and a 200 percent zoom fault at 390 px. The other five kinds matched.
3. **D4-733 holds in part.** Every frame in chapters 22 and 23 is a well-formed C4 page frame (`data-oa-page-frame`, the page `inert`, `aria-hidden`, `data-oa-picture`, inside a named `svg[role=img]`; the pageFrame test passes). But of 779 off-scale words I found at the two widths, 775 sit inside a frame's page, read by `frameOk` at the frame's own width; only the 4 overlay labels of `s-22-7-correct` at 390 px sit outside a page. And the 36 px words are our own cards' type, not X's name: X's profile frames draw no 36 px name. The words split into five kinds (A to E below), three of them ours.

### Each word in a frame: ours or the platform's

| Kind | What it is | Whose type | Where (frames) | How the frame tells it today |
|---|---|---|---|---|
| A | The platform's own text at true size: Substack's title 32 px, subtitle 18, body 20 (18 on a phone), Heading 2 27.6, Heading 3 21, button 16; the welcome page's 20 and 18 | The platform's (R-1's measures). Our words, set in the platform's sizes | A26, A28 (substack.mjs) | Not marked. The kit's own label (`data-kit-label`) marks only the platform's boxes ("Substack's buttons") and our estimate tags |
| B | Our card or image at its export size: kicker and body 36 px, step name 72, the share image's kicker 40, the tracker's numbers 13 x 2.7755 = 36.08, the chart kit's card title 40 | Ours (DD-2's card sizes: 36 px is 13 px at a 390 px feed, 72 is 26) | A27 1200, A33 x and threads (1080), A34 portrait and square, A35 slides 1 to 6, A36 story | Not marked; D2-254 reads a 1,080 px frame as "between", the phone floor with the desktop ceiling, which holds 56, 80, 104 and 110 but not 36, 40 or 72 |
| C | Our exported image as a platform draws it, inside the platform's page: Instagram's grid cells, X's and Threads' feed, X's four-picture grid, the header inside the profile, the chart image in Substack's column and in the email | Ours, but a picture of a file the platform scales | A26 1440-chart and 390-chart, A29 (all), A30 profile-1440 and 390, A31, A32, A33 x-feed and threads-feed, A34 feed, A35 x-grid, A37 x-card | Not marked. The kit draws the file as live markup inside a box scaled by a CSS transform (0.13 to 2.23) |
| D | Overlay labels ("Landscape crop, 16:9", "Content, 343 px") in the frame's SVG, over the page, at the frame's scale | Ours (the guide's own label, in the label style) | Every frame with an overlay (53 labels) | Inside `g.oa-app-safe`, outside the page, so the check reads them as live words |
| E | The kit's estimate tags and the platform's boxes inside the page, 13 px caption | Ours | All social and Substack frames | `data-kit-label="estimate"` and `"platform"`; on the scale, none fails |

### The 14 failures

Each kind fails once at 1440 and once at 390 px.

**1 and 2. typeScale (17 specimens at 1440, 18 at 390).** Every offending word by kind, with the size the check reads:

| Specimen | Kind A, platform at true size | Kind B, our export size | Kind C, our image inside the platform's page | Kind D, overlay |
|---|---|---|---|---|
| s-22-opener | A26 1440-screen: 18, 20 (20 at 1440 only) | | A29 375 chart still: 13.64, 14.68 | |
| s-22-3-correct | A28 1440: 20; A28 390: 18 | | | |
| s-22-4-correct | A26 1440-screen: 18, 20; A26 390-screen: title 32 (390 only) | | | |
| s-22-5-correct | A26 390-end: 27.6, 18, 16 | | | |
| s-22-6-correct | A26 390-chart: 18, 21 | | A26 chart image: 33.39 (x 2.2263), 16.42 (x 1.0948) | |
| s-22-7-correct | | A27 1200: kicker 40 | | 5.35 at 390 (22 px label x 0.2433) |
| s-22-8, -9, -10-correct | | | A29 chart still at 600 (23.63, x 1.6881) and 375 (13.64, 14.68, x 1.0489) | |
| s-23-opener | | | A32 grid at 1440: 36 (HTML), 10.95, 10.92, 4.25, 3.94 (SVG); A30 profile-390 header: 80 (390 only) | |
| s-23-2-correct | | A33 x: 36 | A33 x-feed: 110, 104 (390 only) | |
| s-23-4-correct | | | A30 profile-1440 header: 80 (390 only) | |
| s-23-5-correct | | | A35 x-grid: 8.39, 72, 36; A37 x-card: 32, 110 (390 only) | |
| s-23-6-correct | | | A31: 36; 110, 104 (390 only) | |
| s-23-7-correct | | A35 slides: 36, 72, 36.08 | | |
| s-23-8-correct | | | A32 grid at 1440 and 390: 36, 110, 104 (HTML); 10.95 down to 1.64 (SVG) | |
| s-23-9-correct | | A34 portrait 36, square 40 | A34 feed: 11.93, 18.56, 4.64, 4.31 | |
| s-23-10-correct | | A36 story: 36 | | |

Cause in the check, beyond the kinds themselves:
- `frameOk` adds `sizesIn(art)`, the type tokens computed inside the page. The web renderers restate the fluid tokens in cqi (`lib.fluid_cqi()`), so there they compute at the frame's width; `substack.mjs`, `email.mjs` and `social.mjs` do not, so there the tokens compute at the guide's window. The allowed set then moves with the guide's width: 110, 104, 80 and 32 fail at 390 only, 20 at 1440 only.
- `drawnSize` reads an HTML word at its computed size and an SVG word at its drawn size, so inside one card scaled by a CSS transform the headline reads 36 px and the chart's ticks beside it 3.94 px.

**3 and 4. under13 (20 listed of 107 at 1440 and 111 at 390).** All but four are kind C, the SVG words (the chart kit's `oac-svg` and the tracker's `svg.mk`) of our cards inside A32's grid, A35's x-grid and A34's feed, at 1.64 to 11.93 px as the platform's thumbnail draws them. The other four are kind D: `s-22-7-correct`'s overlay labels at 5.35 px at 390. With every switch turned on (scratch `diag2.json`), 25 of the 53 overlay labels draw under 13 px at 1440 (12.93 to 12.96 where `chip()` meets a frame a hair under true size, and 6.51 px in A34's and A35's rows) and all 53 at 390 (2.54 to 10.12 px). The check sees only `s-22-7-correct`'s because it is the one plate whose switch starts on.

**5 and 6. duplicateIds.** `s-23-4-correct` places A30's three views (header, profile-1440, profile-390). Each frame's overlay carries its own `<defs>` with `oa-app-hatch` and `oa-app-hatch-nc` (`lib.overlay()` and `video-frame.mjs`'s `overlay_two_inks()`), so the guide's specimen prefix makes `s-23-4-correct--oa-app-hatch` and `-nc` three times each. The fills are already inline (kit-frame writes `style="fill:url(#oa-app-hatch)"`), so W12b-1's first half is done for these plates; the id is the fault.

**7 and 8. codes (46 in 21 places).** All 46 are "the studio" and all 46 come from the two generators' word fields (table at the end). None comes from a renderer, a kit spec or the platform specifications JSON.

**9 and 10. contrast (1).** `s-23-2-failure` is already a picture (`role=img`, exempt `scale size`). Its source line is drawn at its ink: rgb(163, 161, 156), text-secondary-on-charcoal, on the Charcoal band rgb(18, 18, 18), about 7.25 to 1, its box wholly inside the band's box at both widths (measured). The check's `bgOf` walks up the ancestors, and the band `.sx-bd` is a positioned sibling of `.sx-src`, so it reads the card's Newsprint behind the line: 1.83 to 1. A misread of a correct picture. The fault the plate teaches is the line's size and crop.

**11 and 12. lockedLines (5 near misses).** Not overlay words. The tagline sits in two `span.ln` with no space between them (`social.mjs`, `x_header()`, line 309: `<span class="ln">A country that answers</span><span class="ln">to its people.</span>`), so the check's text, joined node to node, reads "answersto". The overlay chip and the switch label only stand next to it in that joined text. Four misses are A30's header (in `s-23-opener` once, `s-23-4-correct` three times); the fifth is `s-23-4-failure`, whose generator writes `{a[0]}<br>{a[1]}` (`phase4_ch23_build.py`, `s23_4_failure()`, line 1037 as committed).

**13 and 14. stateWords (4 stages).** A check misread. In `sbAudit` the 22:07 call skips an `svg` that sits inside a frame's page, but the frame's own `svg.oa-app-scale` holds the page in its foreignObject and is not inside it, so it counts as one live tracker holding every step mark the page draws. All 9 trackers found are frame SVGs (`s-23-opener`: A32 profile-1440; `s-23-5-correct`: A35 x-grid; `s-23-7-correct`: A35 slides 1 to 5; `s-23-8-correct`: A32 profile-1440 and 390), all marks inside the page. The stages are groups, so the shortfall fails where a picture's would only be listed.

### Proposed fixes, file and owner

| Failure | Fix | File | Owner | Design call |
|---|---|---|---|---|
| duplicateIds | Each frame's two hatch patterns take the view's suffix (`oa-app-hatch-a30-header`), id and every `url(#…)`, as `uniq_ids()` does for the page's ids. One pattern per frame, never two of one id in a specimen; bytes unchanged; `lib.mjs` untouched, so chapters 16, 20 and 21 stay as built. "One pattern per plate" would leave a view placed alone (A30 profile-390 in `s-23-opener`) with no pattern, W12b-1's own fault | `renderers/kit-frame.mjs`, `build_views()` | Engineer Q | No |
| lockedLines | A space between the two line spans in `x_header()` (block spans, so nothing moves); `{a[0]}<br> {a[1]}` in `s23_4_failure()` (1037 as committed) | `renderers/social.mjs`; `phase4_ch23_build.py` layout | Engineer Q (generator in my turn) | No. QC13b-5 as the register words it ("overlay words run into the tagline") is not the cause |
| contrast | Nest the source line (`<p class="src">`, printed `sx-src`) inside the band (`<div class="bd"></div>`). The band spans the card's padding box at left, right and bottom, has no stacking context, and the card is the only container, so the line's offsets, cqi sizes and paint order stay the same and no pixel moves; the check then finds Charcoal behind it. No exemption needed. `card_html()` is shared with `s-23-8-failure`'s Threads card, which passes `src=False` and so does not move | `phase4_ch23_build.py`, `card_html()` (934 to 939 as committed) | Engineer Q (my turn) | DQ-5 confirms |
| stateWords | Count only the marks outside a frame's page (`onScreen` filters `!framePage(m)`), as the 22:07 comment intends; self-test plants: a frame whose page holds a three-step tracker with no state words passes; the same tracker live in the stage still fails | `guide_check.js`, `sbAudit` | Engineer Q | DQ-6 on the cards themselves |
| typeScale, kind A | The renderers mark the platform's own text with one attribute (proposed `data-oa-type="platform"`) on each element whose size is the platform's; inside a well-formed page alone, the check skips D2-254 for it and keeps the 13 px floor and contrast at the frame's width. Our words beside it keep D2-254. Plants: an 18 px marked word in a page passes, unmarked fails, marked on live guide text fails | `substack.mjs` (A26, A28); `guide_check.js` | Engineer Q | DQ-1 |
| typeScale, kind B | As the design director rules (DQ-2); my proposal: the frame states the width a phone draws the export at (390 px for the cards, from DD-2; the design director names A27's), and the check passes a word whose size times 390 over the frame's width is a phone floor size, besides D2-254 at the frame's width (36 to 13, 72 to 26, A27's 40 to 13; 36.08 within 0.3 of 36). A34's chart card words (36, and the 40 px title, 14.44 at 390) are the chart kit's own card sizes | `kit-frame.mjs` (one attribute), `guide_check.js` | Engineer Q | DQ-2 |
| typeScale and under13, kind C | The renderers mark each box that stands for an exported file inside a platform's page (proposed `data-oa-image`: `div.so-pic`, `div.so-cell`, the email's `span.e-img`, Substack's `div.sb-img`); inside a page alone, the check reads its words as an image's and skips typeScale, under13 and contrast, since the kit checks the file itself at true size (`floor_px`, contrast, the live box, `check-dimensions.py`). Plants: a marked scaled box with 4 px words passes, unmarked fails, marked outside a page fails | `social.mjs`, `substack.mjs`, `email.mjs`; `guide_check.js` | Engineer Q | DQ-3 |
| typeScale, check | Read the tokens inside a page only where it restates them in cqi; elsewhere D2-254 at the frame's width with the chart sizes, so a result no longer depends on the guide's window. Plant: a page frame without cqi tokens at 390 px checks as it does at 1440 | `guide_check.js`, `sizesIn` | Engineer Q | No |
| under13 and typeScale, kind D | As the design director rules (DQ-4); and the check turns every plate's switch on once and reads the overlay labels against the floor, so the fault is caught at every plate, not only where a switch starts on | the renderers' layers, `kit-frame.mjs`, the generators' layout; `guide_check.js` | Engineer Q | DQ-4 |
| codes | The editor's words in both generators (in hand since 20:04 UTC). The renderers' stand-ins below print only when a generator key is missing; I recast them with the editor's words in step 2 | the generators; `substack.mjs`, `social.mjs` | Editor; Engineer Q | No |

Every fix above stays out of `lib.mjs`, `oa-app.mjs` and `tools/app_plates.py`, so chapters 16, 20 and 21's plates do not go stale. Each renderer change is proved by rebuilding A22 to A37 (`--plates` in scratch first), with the exports' pixels unchanged where the fix is markup only, and by `git diff --stat` after each generator run.

### Design calls for the design director

- **DQ-1, the platform's own type.** Substack's sizes (18, 20, 21, 27.6, 32, 16 px) are measured facts (R-1) and the frames draw them to show the platform. Do they stay at the platform's sizes, marked as the platform's and read against the floor only? The frames already say so in words ("measured on a live Classic publication"). My recommendation: yes.
- **DQ-2, our cards at their export size.** 36, 72 and 40 px are DD-2's sizes for a 1,080 or 1,200 px export a phone's feed draws at 390 px; D2-254 has no rule for them. Options: (a) a written card scale, D2-254's phone sizes at the feed's width, which the check reads from the frame; (b) `check_exempt: "scale"` on the plates, which also hides any real fault in the same stage; (c) new sizes, which would move every card export already drawn and checked. My recommendation: (a). A34's chart card words (36 and 40 px) are the chart kit's own card sizes, and the chart kit is approved (G3-02) and not edited in this chat: the data lead may want a word on how the check reads them.
- **DQ-3, our exports inside a platform's page.** Instagram's grid draws our card at about a third of its size, and that thumbnail is an image of our file, not text. Read as an image inside the picture (its words checked on the file itself), as I propose? My recommendation: yes.
- **DQ-4, where an overlay label sits.** Drawn at the frame's scale, a label reads 2.54 to 10.12 px at 390 and as low as 6.51 px at 1440. Options: (a) the overlay keeps its lines with a short key on each (1, 2, 3) and a live legend under the frame names each key at 13 px or more, shown with the switch; (b) the same legend only under 48em; (c) labels sized from the drawn width, which cannot fit a 13 px label on a 1,080 px frame drawn 107 px wide. My recommendation: (a), for chapters 22 and 23's frames; CL12b-1 and CD12b-S2 stay open for chapter 16 (D4-734). Also: whether `s-22-7-correct` keeps its switch on at load.
- **DQ-5, `s-23-2-failure`'s source line (QC13b-4).** The line already shows at its ink, 7.25 to 1 on Charcoal; the 1.83 is the check reading Newsprint behind a sibling band. Nest the line in the band (no pixel moves, no exemption), or add `contrast` to its exemptions with the reason? My recommendation: nest it.
- **DQ-6, step marks in our cards.** With the check fixed, the trackers on A35's slides and A32's grid cells read as pictures. The cards print the marks and the step's name, not each step's state in words; the alt says "1, 4, 5 and 6 done; 2 and 3 … struck through", where chapter 11's word is "never happened". Should the cards print each state as chapter 11's trackers do (A-5), or do the alt and the post's words carry it? This touches the accessibility lead's rulings too.
- **QC13b-5 needs no ruling:** the near misses are a missing space, not overlay placement (above).

### The 46 "the studio" hits, by source

Line numbers are the committed generators (scratch `head/`); the editor has been changing them since 20:04 UTC. "Est" is `FRAME['estimate']`, "the studio’s estimate, not measured", which each generator joins to a tag as `_EST`.

**From `phase4_ch22_build.py` (20 hits):**

| Where it prints | Key (line) | Hits |
|---|---|---|
| Rule 22.2, basis | `R['22.2']['basis']` (569 to 571) | 1 |
| Rule 22.3, basis | `R['22.3']['basis']` (603) | 1 |
| Rule 22.4, basis | `R['22.4']['basis']` (634) | 1 |
| Rule 22.5, basis | `R['22.5']['basis']` (658) | 1 |
| Rule 22.6, basis | `R['22.6']['basis']` (690) | 1 |
| Rule 22.11, basis ("The studio’s standard") | `R['22.11']['basis']` (827) | 1 |
| Chapter 22's sources, second entry | `W['sources'][1]` (203) | 1 |
| `s-22-2-correct`, A25 email-600 and email-375 tags | A25 `tags['email']` + Est (333, 234) | 2 |
| `s-22-7-correct`, A27 crops alt | A27 `view_alts['crops']` (393 to 394) | 1 |
| `s-22-7-correct`, A27 crops tags | A27 `tags['square']`, `tags['landscape']` + Est (396, 234) | 2 |
| `s-23-1-correct`, A22 x-sizes and instagram-sizes alts | A22 `view_alts['x-sizes']` (287), `['instagram-sizes']` (291) | 2 |
| `s-23-1-correct`, A22 size tags | A22 `tags['x-sizes']` (298 to 299), `['instagram-sizes']` (303 to 304) + Est (234) | 6 |

**From `phase4_ch23_build.py` (26 hits):**

| Where it prints | Key (line) | Hits |
|---|---|---|
| Chapter 23's opening words | `W['intro']` (181) | 1 |
| Chapter 23's sources, Meta entry (prints under Rule 23.10) | `W['sources']` (216) | 1 |
| Rule 23.1, basis | `R['23.1']['basis']` (504) | 1 |
| Rule 23.4, spec row "Avatar’s box" | `R['23.4']['specs']` (586) | 1 |
| Rule 23.6, basis | `R['23.6']['basis']` (626) | 1 |
| Rule 23.6, spec row "Post" | `R['23.6']['specs']` (630) | 1 |
| Rule 23.8, spec row "Grid cell" | `R['23.8']['specs']` (675) | 1 |
| Rule 23.10, basis | `R['23.10']['basis']` (717) | 1 |
| A30 profile alts ("the studio’s drawing"): `s-23-opener` 1, `s-23-4-correct` 2 | A30 `view_alts['profile-1440']` (352), `['profile-390']` (356) | 3 |
| A32 profile alts: `s-23-opener` 1, `s-23-8-correct` 2 | A32 `view_alts['profile-1440']` (379), `['profile-390']` (384) | 3 |
| A35 x-grid alt ("the studio’s assumption"), `s-23-5-correct` | A35 `view_alts['x-grid']` (455) | 1 |
| A30 overlay label "The avatar’s footprint, …", `s-23-4-correct` (in the overlay, read though hidden) | `FRAME['overlay']['A30']['footprint']` (240) | 1 |
| Est tags: A30 `profile` (`s-23-opener` 1, `s-23-4-correct` 2), A31 `card` (`s-23-6-correct` 2), A32 `profile` (`s-23-opener` 1, `s-23-8-correct` 2), A35 `x-grid` (`s-23-5-correct` 1), A37 `x-card` (`s-23-5-correct` 1) | `tags` (361, 374, 390, 458, 488) + Est (236) | 10 |

**Not reader text today, for the owners to place new words:**
- Renderer stand-ins, printed only when a generator key is missing (mine, step 2): `substack.mjs` lines 143 and 145 (A22 sizes alts), 275 (A27 crops alt); `social.mjs` 271 (A35 x-grid alt), 336 (A30 profile alts), 389 (A32 profile alts). Comments in `substack.mjs` 64 and 266, `social.mjs` 263, 306 and 342, `kit-frame.mjs` 331; `email.mjs` 284 is a fault message.
- The generators' manifest notes, `phase4_ch23_build.py` 1023 (`s-23-4-correct`) and 1111 (`s-23-8-correct`), go to the specimen manifest, not the page.
- The kit specs' `plate_line` in `a22`, `a23`, `a25` to `a28` and `a30` to `a37` (`work/build/app-kit/specs/`), printed on the kit's own plates, not in the guide.
- `work/research/20261121_Platform-Specifications.json`: 24 strings (`contract/keys/status`, `basis`, `shown_measured`; rows 22, 24, 25, 27, 31, 33, 38, 39, 41, 42, 44, 45, 49, 52, 53, 54, 63, 66, 70 and 75, in `note` or `application`). No chapter 22 or 23 plate prints them today; the research lead may recast them in Part B's one write if a new renderer will print a note.

## Done

- Step 1, the diagnosis: written above, 20:13 to 20:17 UTC. No repository file changed but these notes. Stopped here for the design director's rulings.

### Step 2 (from 20:16 UTC; the main session's word, then the design director's rulings of 20:20 UTC)

- social.mjs: done, Engineer V's now, 20:35 UTC. My changes there: the tagline's space in `x_header()` (QC13b-5); the editor's words in the stand-ins of A30's and A32's profile alts ("as we drew it") and A35's x-grid alt ("our assumption"); A34's two crops read as the chart kit's file (`image: true`, DQ-3) and drawn two to a row (`min_draw: 122`, DQ-4); the slides' `min_draw: 122`; the slides' alt stand-in in chapter 11's words ("steps 1, 4, 5 and 6 done; steps 2 and 3 … never happened", DQ-6; the generator's own alts take the editor's words). Note for Engineer V: every edit to `social.mjs` stales A30 to A37; whoever edits it last redraws them.
- phase4_ch22_build.py: done, the main session's to assign, 20:51 UTC (my layout: the overlay's legend under each row of frames, `legend()` and `LG_CSS`).
- phase4_ch23_build.py: done, the design director's now, 20:51 UTC (my layout: the legend; the failure card's source line inside its band, DQ-5; the tagline's space in `s23_4_failure()`, QC13b-5; the editor's DQ-6 words placed in `_TRACKER`, `_TRACKER_DONE`, slide 1's alt, A35's x-grid alt, A32's two profile alts and Rule 23.7's tracker row).
- The fast loop (chapters 14, 22 and 23 with `proofs.json`) after every fix, 20:47:59 to 20:51:37 UTC: no failure in chapters 22 or 23 at 1440 or 390 px (typeScale 0, under13 0, contrast 0, codes 0, duplicate ids 0, locked-line near misses 0, stateWords 0, overlay keys 53 read with every switch on, 0 under 13 px); the 9 failures left are chapter 14's alone on a page without chapter 15, as in the baseline loop.
- oa-app.mjs: settled, 20:42 UTC (Engineer V: the one change is DQ-4's legend passed through `write_plate`'s view fields, line 368; no further edit from me). It staled every plate; the run orders below cleared them.
- Run orders after the oa-app.mjs edit: chapters 20 and 21 (generators 20:34, kit A04 to A20 20:34:36 to 20:38, generators 20:38), chapter 20 again alone (kit A04 to A10 20:39:02 to 20:39:52, generator), chapter 16 alone (generator, kit A21 at 20:40:32, generator), chapters 22 and 23 (generators, kit A22 to A37 20:41:17 to 20:41:57, generators). Against commit 41d18cc7: every plate A04 to A21 moved only in its `written` time, its atlas test `ran` time (A11 to A20) and its input hashes (oa-app.mjs; the specifications JSON for A09, A10 and A21); `manifest-web.json` and `manifest-atlas.json` only in recorded plate hashes; `atlas-test.json` only in `ran`; no export file moved (121 of 121; the exports manifest moved only in its time and in A35's alts, the editor's DQ-6 words); chapters 16, 20 and 21's chapter files did not move. Two things found on the way: (1) A21 built in one process after A04 to A20 lost five inputs from its record (the 16 px lockmark, `plate-share.json`, `minify.mjs`, `tokens.css`, the atlas extract), since the kit counts a file only when a plate reads it first; built alone, its record is whole again, so each chapter's run order stays its own process. (2) `plates/web-site.css` in commit 025d922d was a partial write caught mid-build (A04's style without A06 to A08's mark rules); the file now equals its earlier blob `feda8c48`, as every run order writes it.
- Plates redrawn after the specifications JSON's write (20:18:05): A22 to A37 at 20:19:49 to 20:20:28 UTC (the editor's words and my first fixes); A09 and A10 (chapter 20's run order) at 20:20:58 and A21 (chapter 16's) at 20:21:05, each generator before and after: only each plate's write time and the JSON's hash moved; all 37 exports of A04 to A10 and A21 and chapters 16 and 20's files byte for byte the same.
- The generators again at 20:56 UTC (after the two "done" lines above; the design director had not started): the legend's style moved into a `<style>` block of its own (`LG_STYLE`), so the rows' block stays byte for byte the one chapters 20 and 21 share. With the legend's rules inside that block, C1's step 3a no longer drew it once for chapters 22 and 23's plates, and chapter 20's shared block lost them from its `@scope` list, 491 bytes off chapter 20's section on the page; with the block apart, chapter 20's section is byte for byte the same again. phase4_ch22_build.py and phase4_ch23_build.py: done again, 20:56 UTC, the same next owners.

Every fix of step 2, with its file:

| Item | Fix | File |
|---|---|---|
| QC13b-3, duplicate hatch id | Each frame's hatch patterns take the view's suffix (`oa-app-hatch-a30-header` and `-nc-`), id and every `url(#…)`; the fills stay inline | `renderers/kit-frame.mjs` |
| QC13b-5, the tagline's near misses | A space between the two line spans of X's header; `{a[0]}<br> {a[1]}` in `s23_4_failure()` | `renderers/social.mjs`; `phase4_ch23_build.py` |
| QC13b-6, step marks (check) | The stage test counts only marks outside a frame's page | `guide_check.js` (`sbAudit`) |
| QC13b-4 with DQ-5 | The failure card's source line sits inside its Charcoal band; no exemption | `phase4_ch23_build.py` (`card_html()`) |
| DQ-1, the platform's own type | `data-oa-type="platform"` on Substack's column and welcome page in the guide's frame alone; the check skips D2-254 there (our labels under `data-kit-label` keep it) and keeps the floor and contrast | `kit-frame.mjs` (`frame_marks()`); `guide_check.js` |
| DQ-2, the card scale | A view with an export floor states its feed width (`data-feed-w`, 13 × width ÷ floor: 390 for the cards, A27 and X's header); the check also passes a word whose size × feed ÷ width is a phone floor size | `kit-frame.mjs`; `guide_check.js` (`frameOk`) |
| DQ-3, our files in a platform's page | `data-oa-image` on the boxes that draw an exported file (`so-pic`, `so-cell`, `sb-img`, Substack's crops `sb-crop`, the email's drawn images `data-img`) and on A34's two crops (`image: true`); the check skips their words for typeScale, under13 and contrast | `kit-frame.mjs`; `substack.mjs` (the `sb-crop` class); `social.mjs`; `guide_check.js` |
| Tokens in pages without cqi | A fluid token counts inside a page only where the page restates it in cqi | `guide_check.js` (`sizesIn`) |
| DQ-4, overlay keys | Each labeled layer draws a numeral on a chip of the frame's ground, sized to 13 px or more at its narrowest drawn width (262 px for a frame alone in its row at 360 px, 122 px for A34's crops and A35's slides, measured), placed in the layer's corner clear of every word and small mark (else the nearest clear place); one numeral a layer's words across an application's views; a box's line sits just outside its box, held inside the drawing; solid boxes and circles take their Newsprint twin; the overlay is marked `data-oa-keyed`; the plate JSON carries each view's legend; each row prints its legend as live text in the caption style, numerals in the label style, shown with the plate's switch | `kit-frame.mjs` (`key_layers()`, `twin_lines()`); `oa-app.mjs` (line 368); both generators (`legend()`, `LG_CSS`, `LG_STYLE`) |
| DQ-4, the check | With every switch on, each keyed overlay word must draw at 13 px or more (`overlayKeys`); unkeyed overlays are counted and listed, not failed; a keyed numeral is left out of typeScale, since its size follows the window | `guide_check.js` |
| DQ-6 | The editor's words: `_TRACKER`, `_TRACKER_DONE` and slide 1's alt, A35's x-grid alt, A32's two profile alts, Rule 23.7's tracker row; the slides' alt stand-in in `social.mjs` | `phase4_ch23_build.py`; `social.mjs` |
| QC13b-2 | The editor's words reached the page through the redrawn plates; the stand-ins in `substack.mjs` and `social.mjs` and the fourteen specs' `plate_line` say "our estimate" and "as we drew it" | `substack.mjs`, `social.mjs`, `app-kit/specs/a22` to `a37` |

Self-test plants added (each proves the narrowed test still catches our own words): stateWords, a tracker in a frame's page (quiet) and the same live beside it (caught); typeScale, 18 px platform words in a page (quiet), our own label inside the platform's box (caught), the platform mark live in the stage (caught); under13 and typeScale, a marked image box at a quarter of its size (quiet, both), the same box unmarked (caught), the mark live in the stage (caught); typeScale, a 1,080 px card's 36 px words with a feed width (quiet) and without (caught); typeScale, a word at the title token in a 390 px page without cqi (caught) and with it (quiet); overlayKeys, a keyed numeral at about 8 px (caught), the same in an unkeyed overlay (quiet, listed), a keyed numeral at about 17 px (quiet); typeScale, a keyed numeral shown at load at 52 px (quiet) and an unkeyed word at 52 px (caught).

## Requests

- **Engineer V (`social.mjs`, stand-in only, low):** in the x squares' alt stand-in, "Above it, the bill’s path as six numbered steps: 1, 4, 5 and 6 done; 2 and 3 struck through as steps that never happened." becomes "Above it, the bill’s path as six numbered steps: steps 1, 4, 5 and 6 done; steps 2 and 3 never happened." (the editor's item 8). The generator's alts replace it, so no reader meets it.
- **Engineer V:** every edit to `social.mjs` or `kit-frame.mjs` stales A30 to A37 (and A22 to A29 for `kit-frame.mjs`); A34 needs S95's cards first (`node work/build/chart-kit/oa-chart.mjs build s95 --grounds newsprint --no-sweep --out $TMPDIR/oa-chart-s95`). New frames that carry an overlay get DQ-4's keys and legend through `build_views()` with no extra code; a view placed two to a row says its narrowest width (`min_draw`), and a box that draws an exported file takes one of the marked classes (`so-pic`, `so-cell`) or `image: true`.
- **The clerk, at the close:** QC13b-5's register words ("overlay labels run into the tagline") give the wrong cause: the two line spans had no space between them (the design director's request too).
- **The main session:** the self-test's record file (`work/boards/phase-2/gate-2/20261111_Guide-Check-Plant-Results.json`, the default `--results`) does not exist in the tree; my self-tests wrote to scratch. Say if the record should be written in the tree.

## Not fixed

| Code | Source | Where | What is wrong | Suggested fix | Why not made | Status |
|---|---|---|---|---|---|---|
| EQ14-1 | My numbering, DQ-4 | A29's 375 px rows, A30's profile rows, A34's square | One numeral a layer's words across an application's views, so a row that shows a later view starts its legend at 2 or 3 ("2 Content, 343 px") | Number per row, which needs the kit to know the chapter's rows | The kit draws views, not rows; one numeral per words keeps two views in one row keyed alike | Open, low, for the design director at board 2 |
| EQ14-3 | My look at the plates | A35's slides in `s-23-7-correct` | The numerals sit mid-card, clear of words but away from the corner of the box they key | Smaller boxes' keys outside the card, or a line from numeral to box | The design director's call; no word is covered | Open, low, board 2 |
| EQ14-2 | The check's overlay test | Chapters 16, 20 and 21's overlays | Overlays drawn before the keys are listed (`overlayKeys.unkeyed`), not failed; with every switch on, their labels may draw under 13 px (CL12b-1, CD12b-S2) | DQ-4's keys there, on board 2's word (D4-734) | Approved chapters, unchanged in this chat | Open, for board 2 |

## Tested

- Strict build of record not rebuilt by me; I read the main session's `c14/main/guide.html` (14,237,932 bytes) by script only, slicing chapters 22 and 23.
- Scratch build of chapters 22 and 23 alone (20:01 UTC) and of 14, 22, 23 with `proofs.json` (20:02 UTC), both exit 0, under the build lock.
- `guide_check.js --quick --no-captures` on both scratch pages (20:01 to 20:02 and 20:02 to 20:06 UTC), each opened on the gate's "OK to open one".
- `scripts/diag.js` (20:06 to 20:07 UTC) and `scripts/diag2.js` (20:09 to 20:10 UTC), read-only, on the 14, 22, 23 page at 1440 and 390 px: every off-scale and under-13 word with its frame, place, CSS scale and frame scale; every tracker the stage test counts; the tagline's nodes; overlay labels with every switch on; the ground and boxes under `s-23-2-failure`'s source line.
- The committed generators compared with the scratch chapter copies (equal to HEAD).

- Step 2: `guide_check.js --self-test` twice: after the stateWords fix (20:18 to 20:34 UTC, `selftest1.json`): PASS, 168 of 168 planted faults caught, 64 of 64 allowed cases left alone; after every check change (20:51 to 21:09 UTC, `selftest2.json`): PASS, 176 of 176 caught, 72 of 72 left alone, the 26 chat 14 plants among them. Both wrote their results to scratch.
- Kit builds into scratch first (20:18, 20:28 and 20:33 UTC): 37 of 37 exports byte for byte the repository's each time; then into the repository: A22 to A37 at 20:19, 20:41 and 20:47 UTC, A04 to A21 as above. Every export the kit writes is byte for byte the same as before chat 14 (121 files; the exports manifest moved only in its time and in A35's alts).
- The fast loop (14, 22, 23 with `proofs.json`) at 20:42 (two failures left in `s-22-7-correct`: the crops view's file, then a keyed numeral) and 20:48 to 20:51 UTC: no failure in chapters 22 and 23. A wider loop (14, 16, 20, 21, 22, 23 with `proofs.json`, 20:57 to 21:05 UTC): no failure in chapters 16, 20, 21, 22 or 23 at 1440 or 390 px; 53 keyed overlay words read with all 31 switches on, none under 13 px; 16 overlay words in chapters 16, 20 and 21 counted as unkeyed, 1 at 1440 and 2 at 390 under 13 px, listed (EQ14-2). Both loops' other 9 failures are chapter 14's alone, as on the baseline loop.
- Strict build of the full tree to scratch at 20:56 UTC: exit 0, 0 warnings, 0 stale plates, 14,245,253 bytes (14,237,932 before, 7,321 more), 24 chapters, 430 rules, 812 specimens. Chapter 22 348,717 to 353,647 of 386,000; chapter 23 347,837 to 350,228 of 875,000; chapters 16, 20 and 21 the same to the byte (282,279, 786,173 and 1,258,000 bytes in the build report, before and after), each section's markup hashed equal to the page of record's, the head equal; the only other difference is the colophon's build time. (A first strict build at 20:52 warned once: `s-20-files` recorded the exports manifest from before the kit's last build; chapter 20's generator again moved only `manifest-web.json`'s recorded hashes.)
- My own look at `s-22-2`, `s-22-6`, `s-22-7`, `s-23-4` and `s-23-7-correct` with their switches on at 1440 and 390 px (scratch `shots/`): numerals readable, legends live under the rows. On A35's slides every corner of both boxes holds words or marks, so the numerals fall back to the nearest clear place, mid-card (EQ14-3).

## Not tested

- The full page's check (the main session's).
- The full page's quick check after step 2 (the main session's). My loops ran at 1440 and 390 px only; the four-width check is chat 14b's.
- A screen reader on the new legends.
- The contrast figure of 7.25 to 1 is computed from the computed colors and the boxes, not from captured pixels.
