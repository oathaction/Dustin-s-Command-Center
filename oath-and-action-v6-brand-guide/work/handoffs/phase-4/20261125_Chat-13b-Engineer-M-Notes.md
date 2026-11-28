C1 landed, 01:02 UTC

# Chat 13b engineer notes (Engineer M): item 1 and C1, the page's weight

Engineer M, chat 13b, November 25, 2026. Brief: `work/handoffs/phase-4/20261125_Chat-13b-Brief.md`, section 3.1. Started 00:15 UTC (`date -u`). Scratch: `/tmp/claude-0/-home-user-Dustin-s-Command-Center/8ef25629-e16e-52f8-8c11-3387b872b013/scratchpad/c13b/engineer-m/`.

Files I write: `work/build/scripts/phase-3/guide_charts.py`, `work/build/scripts/phase-2/guide_build.py`, new scripts under `work/build/scripts/phase-4/weight/`, and a cache of re-encoded PNGs under `work/build/cache/png/`.

Status at 01:03 UTC: item 1, C1's four steps with the switch, the forecast and the allocations are in the repository, and every proof passed. The strict build of the repository, 01:01:50 to 01:02:08 UTC under the lock: exit 0, 0 warnings, **13,506,974 bytes** (14,447,978 with `--no-c1` on the same tree), 22 chapters, 409 rules, 766 specimens. Its projection is **15,719,974**, and its forecast beside it low 15,230,732, mid 15,701,422, high 17,240,678.

## The check before 3a: does any script read a plate's own `<style>`?

No. Checked on the page of record (14,444,549 bytes, built 00:17 UTC from the tree at commit 9a1162e7), 00:37:18 to 00:38:00 UTC, one Chromium after `browsers.sh` read "OK to open one", with `work/build/scripts/phase-4/weight/style_reads.cjs`:

- While the page loaded and its 151 scripts ran (and the page was scrolled through once), no script read a plate style's `sheet` or `document.styleSheets`, and no `textContent`, `innerText`, `innerHTML`, `outerHTML`, `cloneNode` or `XMLSerializer` call touched a node that is or holds one of the 856 plate styles: 0 reads.
- The elements the scripts read on a click or a keystroke, found by reading every script on the page (the shell, the chart kit, chapter 18's code sets, the reader, library, loop, form and motion demos): table rows and cells, list items, `pre`, `code`, templates, headings, the copy buttons' 95 sources, the status words, the chart kit's 130 art boxes and 131 source lines, 3,714 SVGs, the tracker's news. None holds a plate style. Every plate style sits directly in a plate stage or an inset (`div.plate-stage`, `div.sx-inset`, `div.sx-qi`), never inside an element a script reads.
- The scripts' own text: no `querySelector` of a `style`, no `.sheet`, `cssRules` or `styleSheets` anywhere on the page. The chart kit's one `'<style>'` is a string it writes into a standalone SVG download.
- Outside the page: `guide_check.js` (the main session's check) reads the head's kit styles (`head style[data-oa-app-kit]`) and `document.styleSheets` for `@font-face` rules, never a plate's block; no other script in `work/build` names `@scope`'s plate form but the build and the generators that write it.

## What landed

**Item 1 (DR-329, option 1a), `guide_charts.py`.** `IN_PROGRESS` now holds chapters 22, 23, 24 and 25 only. A new `APPROVED` list names chapters 14, 15, 16, 20 and 21, and each counts at its bytes in the projection. Chapter 15's hold (29,899 bytes on the page of record) goes, and chapter 16's (20,174) with it. Chapter 14's entry: it leaves the list as well. Gate 3 approved it, so the list's own rule ("until its round ends") no longer holds it, and with the chart kit it weighs more than its 2,803,941-byte allocation, so it held nothing and the projection does not move by it. Its stop is still reported against 2,803,941 bytes every build, as before.

**Item 3 (DR-331), C1 as build steps.** `work/build/scripts/phase-4/weight/c1.py` holds the four steps; `guide_build.py` runs them on the assembled page after the Phase 3 weight pass and before the weight gates, prints one note with each step's bytes, and records them under `weight.c1` in the build report. `guide_build.py --no-c1` builds the same tree without them.
- 3a, plate styles drawn once: where a plate's `@scope ([data-specimen="…"])` block repeats an earlier body, the first carries the scope list and the later ones go. A cascade check runs first (Routine calls, M2): a specimen keeps its own blocks where moving one would change the order of the scoped rules that reach it. Two specimens keep theirs, `s-07-2-failure` and `s-07-3-failure`.
- 3b, PNGs from a lossless cache: `work/build/cache/png/<sha256>.png`, 13 files, with `manifest.json`, filled once by `c1.py --fill-cache` (oxipng 9.1.1, zopfli). The build needs no tool. It uses an entry only when it is smaller and decodes to the same pixels; a PNG with no entry stays as the weight pass left it, with a note, and an entry with other pixels is a warning.
- 3c, chapter 20's repeated drawings by `<use>`: the charts in the home, article and Act pages' frames and the favicon in the tab frames; the first copy keeps its markup inside a `<g id="oa-c1-…">` and each later copy is `<use href="#oa-c1-…"/>`. Seven drawings, eight copies; the tracker marks stay inline.
- 3d: `&quot;`, `&gt;` and `&#x27;` written as the characters in text and in quoted attribute values that are not quoted by that character, outside script, style, comments and raw-text elements.

**The forecast (1b) and the allocations.** `work/build/scripts/phase-4/weight/forecast.py` measures the units on the page each build makes and prints one note beside the projection: chapters 22 to 25, 27 and 28 at low, mid and high, and the projection with each in place of the allocations. Chapters 22 and 23 take the mid figures measured on the page with C1 (Routine calls, M7): chapter 22 from 277,000 to 386,000 bytes, chapter 23 from 743,000 to 875,000. Chat 10's figures stay in `guide_charts.py` as `PHASE_4_CHAT_10`, beside Gate 3's.

## The measure: one copy of the tree, built both ways

`bash work/build/scripts/phase-4/weight/run.sh --proof --label landed` copied the project folder at 00:41:26 UTC (done 00:41:30) and built the copy twice under the lock: C1 off 00:41:30 to 00:41:47, C1 on 00:41:47 to 00:42:04 UTC. Both builds exit 1 on the same 48 warnings, every one another owner's item in flight (kit plates A09 to A21 older than `phase3_ch13_build.py`, `phase3_ch15_build.py`, `share-image.mjs` or `20261121_Platform-Specifications.json`, and `s-20-files` older than the exports manifest). The two warning lists are identical line for line, so C1 adds none.

| | Bytes |
|---|---|
| The page of record before this chat (V36) | 14,444,549 |
| This copy, C1 off (others' edits in flight add 2,412) | 14,446,961 |
| This copy, C1 on | **13,506,007** |
| C1's saving: 3a 798,200; 3b 40,600; 3c 63,606; 3d 38,548 | **940,954** |

By chapter, C1 off and on: 01 675,802 to 480,775; 02 646,036 to 339,463; 03 463,237 to 414,709; 04 254,357 to 203,827; 05 241,535 to 244,446 (it grows 2,911, since its blocks carry long scope lists); 06 148,076 to 138,321; 07 103,762 to 99,376; 08 116,832 to 100,147; 09 135,187 to 106,764; 10 522,834 to 467,077; 11 502,946 to 492,807; 12 195,933 to 165,278; 13 242,924 to 239,664; 14 2,151,573 to 2,151,531; 15 570,127 to 570,097; 16 279,826 to 268,882; 17 394,285 to 387,114; 18 1,170,073 to 1,133,438; 19 174,313 to 161,136; 20 860,755 to 782,452; 21 1,278,128 to 1,255,314; 26 1,028,204 to 1,024,244; the proofs appendix 141,318 to 130,437. No other part moves.

**The projection, as the build computes it.** Before this chat: 16,466,622 on the page of record (chapter 15 held 29,899, chapter 16 20,174). On this copy with C1 on, no hold and the new allocations: **15,719,007**, 280,993 under 16 MB and 219,007 past the 15.5 MB line, which the build prints as its early warning. The steps: holds released −50,073; C1 −940,954; chapters 22 and 23's allocations +241,000; others' edits +2,412.

**1b's forecast, printed beside it** (units measured on the C1 page): chapters 22 to 25, 27 and 28 come to low 1,723,758, mid 2,194,368, high 3,733,593 bytes against 2,213,000 allocated. With them in place of the allocations the page projects to **low 15,229,765, mid 15,700,375, high 17,239,600**. Mid by chapter: 22 385,791; 23 874,874; 24 302,149; 25 231,554; 27 200,000; 28 200,000. Units (low / mid / high): a rule's words and frames 6,726 / 7,772 / 8,994; a failure plate 3,879 / 4,393 / 5,113; a full-length web page frame 14,498 / 24,146 / 29,016; a renderer's style 1,571 / 24,858 / 75,896; a detail plate 9,109 / 20,481 / 43,457. In the high case the page passes 16 MB by 1,239,600; only 3e and 4a, held by DR-331, would answer that.

The same forecast on the page of record (C1 off) gives mid 2,269,737 and high 3,895,739, chat 12b's final figures (2,269,789 and 3,895,739) within 52 bytes, so the script rebuilds chat 12b's method.

## The proof

- **3b, decoded pixels:** 14 of 14 PNGs the page shows decode to the same RGBA pixels with C1 off and on (13 distinct, all re-encoded), `png_proof.py`.
- **3d, the same document in Chromium with scripts off:** the C1-off page beside the same page with 3d alone, each document serialized: 14,451,680 characters each, SHA-256 `28f08538625884c6…` for both, 00:42:05 to 00:42:25 UTC, one browser after the gate read "OK to open one", `domeq.cjs`. (C1's other steps change the document on purpose, so 3d is proved alone.)
- **3a and 3c, pixel for pixel: 2,368 of 2,368 captures identical by bytes.** Every plate 3a or 3c touches, 381 plates (3c's four, `s-20-6-correct`, `s-20-7-correct`, `s-20-8-correct` and `s-20-11-correct`, are among 3a's), captured in the C1-off and C1-on pages of the one copy, at 1440 px (586 tiles a page) and 390 px (598 tiles a page), device scale 1, Newsprint, reduced motion, masthead and rail hidden, in tiles of the 900 px viewport stepped by 898 px, each share of the plates in a fresh tab, one browser and one tab at a time, 00:42:55 to 01:01:37 UTC after the gate read "OK to open one". No plate missing, no tile without its partner, none different. 3b's PNGs and 3d's characters sit inside the C1-on page, so the captures cover them where these plates show them.

## Routine calls

- D4-xxx (M1) | pyoxipng (oxipng's Python bindings) installed into my scratch folder only (`pip install --target`), to fill 3b's committed cache once; the build reads the cache and needs no tool | The brief's way for 3b (a cache keyed by the original PNG's SHA-256); nothing installed system-wide or in the repository; chat 12b did the same (its M8)
- D4-xxx (M2) | 3a runs a cascade check before it drops a block: for each specimen, the scoped blocks rooted at it (its own, any merged block that names it, and its chapter's `@scope (#chapter [data-specimen])` block) must come in the same order with the same rules before and after; a specimen that fails keeps its blocks in place | Scoped rules of equal specificity tie on proximity and then on order of appearance, so moving a block earlier can reorder them; an unscoped rule loses to a scoped one wherever it sits. Two specimens keep their blocks (`s-07-2-failure`, `s-07-3-failure`), which costs about 1,331 bytes beside chat 12b's 799,531
- D4-xxx (M3) | 3c keeps the first copy's markup in place inside a `<g id="oa-c1-…">` and draws each later copy by `<use>`; ids that nothing on the page names (the hatch patterns' frame-suffixed ids, W12b-1) are set aside when copies are compared | The first copy's elements keep their place, so the kit's selectors match them as before, and the copies differ only in those unnamed ids. It saves 63,606 against chat 12b's 58,999, which defined each symbol inside its first drawing's svg
- D4-xxx (M4) | 3b's cache is keyed by the SHA-256 of the PNG as the page carries it after the weight pass; an entry is used only when smaller and the same in RGBA pixels (16-bit images compared at full depth); a missing entry is a note, an entry with other pixels a warning | A new PNG or a new Pillow leaves the page as it was, never wrong; `c1.py --fill-cache PAGE --lib DIR` adds entries
- D4-xxx (M5) | The build's self-test fixtures build without C1 unless a scenario asks; two new scenarios prove C1 on a fixture (a style drawn once from a scope list, quotation marks as themselves) and the same fixture without it | The fixtures' expectations read the markup as the build assembles it (`&quot;` and `&lt;nav&gt;` in code panels); C1 has its own self-test and the pixel proof
- D4-xxx (M6) | Chapter 14 leaves `IN_PROGRESS` with chapter 15 | Gate 3 approved it; it held nothing (it weighs more than its allocation with the kit), and its stop is still reported every build
- D4-xxx (M7) | Chapter 22's allocation becomes 386,000 and chapter 23's 875,000: 1b's mid figures on the page with C1 (385,791 and 874,874), rounded to the thousand; chapters 24 and 25 keep chat 10's 338,000 and 214,000 | The brief's item: re-estimated from the mid figures; both chapters start this chat, so the projection should carry their measured mid, while 24 and 25 wait for their own chats
- D4-xxx (M8) | The forecast measures its units on every build's page with chat 12b's definitions: a rule's words and frames outside its plates in chapters 16, 20 and 21; each chapter's mean failure plate; the home, article and Act pages' mean frame (the opener's screen frames left out); each renderer style in the head; chapter 21's plates of crops only (11 plates). Chat 10's prices stand for the parts no built chapter draws | Units measured on the new page, as the brief asks; on the page of record the script gives chat 12b's final figures within 52 bytes
- D4-xxx (M9) | The pixel proof steps its tiles by 898 px in the 900 px viewport, each tile scrolled to its whole-pixel top | With 900 px steps at fractional offsets a sliver under one pixel fell between tiles
- D4-xxx (M10) | 3d is proved on the C1-off page beside the same page with 3d alone | C1's 3a, 3b and 3c change the document on purpose; 3d alone must leave it the same

## Done

- **C1 landed, 01:02 UTC**: in the repository, and the strict build passes (exit 0, 0 warnings).

- **Item 1 (DR-329, 1a):** chapters 16, 20 and 21 leave `IN_PROGRESS`; chapter 15's hold goes; chapter 14 leaves too (M6). `guide_charts.py --self-test`: every planted fault caught, with the holds' cases rewritten for the new list.
- **Item 3 (DR-331), C1:** 3a, 3b, 3c and 3d as build steps with `--no-c1`; the cache in `work/build/cache/png/`; the check before 3a (above: no script reads a plate's style). 940,954 bytes off the page.
- **1b's forecast** printed beside the projection on every build; chapters 22 and 23 re-allocated from its mid (M7).
- **The scripts, kept in the repository:** `work/build/scripts/phase-4/weight/` holds `c1.py` (the steps, `--self-test`, `--fill-cache`), `forecast.py`, `run.sh` (`--proof`), `measure.py`, `proof.cjs`, `compare.py`, `domeq.cjs`, `png_proof.py` and `style_reads.cjs`.

## Requests

1. For whoever takes W12b-1 (the hatch's id in guide placement; the brief lets it ride on Engineer S's kit rebuild), no action asked, a warning only: today the Act page's charts in chapter 20's frames define their hatch pattern under a frame-suffixed id (`s-20-6-correct--oac-s10-720-hatch-a06-1440-light`) that nothing names, while their fills ask for `url(#oac-s10-720-hatch)`. 3c sets such unnamed ids aside when it compares copies, so the 1440 light and dark charts (and the 390 light and dark) count as one drawing each. Once the fills name the frame's own pattern, the copies differ and 3c leaves them inline: about 32,000 bytes of chapter 20's 63,606 come back. A fix that gives every copy of one drawing the same pattern id keeps them drawn once.

## Not fixed

| Code | Source | Where | What is wrong | Suggested fix | Why not made | Status |
|---|---|---|---|---|---|---|

## Tested

- `c1.py --self-test`: 6 of 6 cases (3d's text, values and raw text; 3a's list and two cascade cases; a style inside a script; 3c's copies and tracker marks; 3b's cache used and refused).
- `guide_charts.py --self-test`: every planted fault caught (00:31 UTC).
- `guide_build.py --self-test`: 42 of 42 scenarios, 421 of 421 expectations, 00:34:06 to 00:34:28 UTC (before my change: 40 of 40, 414 of 414).
- C1 measured on the page of record (`c1.py`): 3a 798,200, 3b 40,600, 3c 63,606, 3d 38,548, 940,954 in all; chat 12b's 3b and 3d figures to the byte.
- The style-read check (above), 00:37:18 to 00:38:00 UTC.
- A first pixel check on six plates (the four 3c touches, `s-07-2-failure`, `s-05-1-correct`), page of record beside its C1 page, 00:38:53 to 00:40:53 UTC: 46 of 46 tiles at 1440 px and 23 of 23 at 390 px identical by bytes.
- The measure on one copy of the tree, both builds strict (above), 00:41:26 to 00:42:04 UTC; the two builds' 48 warnings identical.
- 3b's decoded pixels and 3d's document identity on that copy (above).
- The pixel proof on that copy (above): 2,368 of 2,368 captures identical, 00:42:55 to 01:01:37 UTC.
- The strict build of the repository after C1 landed, 01:01:50 to 01:02:08 UTC: exit 0, 0 warnings, 13,506,974 bytes; C1 took 941,004 (3d 38,598 on this tree); the forecast's mid for chapters 22 and 23, 385,840 and 874,905, round to the allocations set (M7).
- `git status`: my files are `guide_build.py`, `guide_charts.py`, `work/build/scripts/phase-4/weight/` and `work/build/cache/png/` (the main session's snapshot commit holds most of them) and this file; nothing else of mine in the repository.

## Not tested

- The pixel proof covers the plates 3a or 3c touches, at 1440 and 390 px, on Newsprint as the page opens, reduced motion: no other width, the dark theme, print, forced colors or a plate's state after a click. Inside a plate it captures what the plate shows at load; a part a reader must scroll sideways to reach inside a plate's own scroll box is not captured.
- 3c's copies by `<use>` keep their pictures, but their words (an SVG's title, description and labels) move out of the light DOM into the `<use>` element's own tree. These pictures sit inside the frames' inert, `aria-hidden` art, so no assistive technology reads them; no screen reader was run.
- The guide check (`guide_check.js`): not run, as the brief says; I read how it treats `<use>` (a frame's page counts as a picture) and plate styles (it reads none).
- The copy of the tree the proof used (00:41 UTC) built with 48 warnings both ways, all other owners' kit plates in flight, so the proof's two pages are from a tree that did not pass the strict build; the repository's strict build passed at 01:02 UTC, after those plates were rebuilt, and was not captured again.
