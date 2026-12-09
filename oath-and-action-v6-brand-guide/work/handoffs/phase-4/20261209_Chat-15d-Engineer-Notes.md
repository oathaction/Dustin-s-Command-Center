# Chat 15d engineer notes

Written December 9, 2026 by the chat 15d engineer (one engineer, DR-433). Brief: `work/handoffs/phase-4/20261209_Chat-15d-Brief.md`, section 4.2.

## Where I am

- 00:22 UTC: started. Reading the brief's section 1 list.
- 00:28 UTC: read the brief, the role file, chapter 02's writing rules (index, marks, house rules), V44 sections 1 to 3, the log from chat 15c to DR-434 and D4-1291, the register's chat 15c rows, the chat 15c engineer's notes, DD15a-4.4's A3 sketch rows, board 3's B1 and B2 text. Item 1: the whole-run rule written in `renderers/video-frame.mjs` behind `OA_ALT_WHOLE_RUN` (off by default). The B2 survey runs in a scratch copy of the project (`$EN/proj`, `$EN` = `/tmp/claude-0/s/910317477988/scratchpad/c15d/engineer`), switch off, every `alt_misses()` call logged with its drawn words, then the rule applied to each approved alt offline; builds with `--out`, `--exports` and `--plates` in `$EN/b2/`, under the lock, on the gate's words.

## B2 list

**Written 00:32 UTC. For the main session, to go to Dustin (DR-428, DR-432). The switch stays off until his word.**

**The rule as built** (`renderers/video-frame.mjs`, `alt_misses(words, alt, o)`; off by default; on for a build with `OA_ALT_WHOLE_RUN=1`, or for one call with `{ whole: true }`): before the alt is read, the pieces a line draws side by side in one style join into one run (two text pieces join when neither is an axis tick, they share size, weight, ink, ground, part and label, and the second starts on the line the first ends on, at most 0.35 of the line's height after the first's last letter, so a word space joins and a label chip, with its margin, keyline and padding, stays a run of its own). The alt must then hold each run whole, a space or none between its pieces. With the switch off, every alt reads as before.

**How the list was found.** A scratch copy of the project (`$EN/proj`, taken at 00:26 UTC), every application whose renderer calls `alt_misses()` built with the switch off and `--out`, `--exports` and `--plates` in `$EN/b2/` (chapter 22: A22, A23, A25 to A29; chapter 16: A21; chapter 23: s95 first, then A30 to A37 and A38 to A41, A43), each call's drawn words logged, then the rule applied to each approved alt as the kit wrote it (`$EN/b2/analyse.mjs`, results `$EN/b2/all.json`). Every one of the 116 alts the kit read matched its plate in `c15d/before/` word for word, so the survey read the approved alts. A01, A02, A04 to A20 (web pages, the site, the share image, the favicons, the atlas pages) and A03 call no alt check, so the rule touches none of them; A26, A28 and A29 keep the editor's own whole alts and take no kit check.

**What the rule fails: one approved alt.**

| Application and view | The alt as it reads (its end) | The run it misses | Where the alt's words live |
|---|---|---|---|
| A35 `x-grid` (chapter 23, Rule 23.5's plate, X's grid of four; a guide view only, no export and no manifest entry) | "… Its words: “…”; “President”; “Step 6 · May 19, 2025”; “The President signed it, and it became”; “Public Law 119-12”; “4 of 4”." | “Public Law 119-12.” (the drawn line ends on a period set in its own piece; the alt's list gives “Public Law 119-12” without it) | The alt's own sentence: `work/build/scripts/phase-4/phase4_ch23_build.py`, `PAGES['A35']['view_alts']['x-grid']` (lines 1044 to 1049, with the AX-1 estimate line added at 1056). The list "Its words: …" is the kit's (`kit-frame.mjs`, AX-3): with the rule on it writes “Public Law 119-12.” in place of “Public Law 119-12” by itself, so no one need write a word; the one byte added is the period. |

**What changes when the switch goes on.** `plates/a35.json`'s `x-grid` alt gains that period; no export, no manifest entry and no other approved alt changes (A21's and A38's source lines, A40's photo 5 and A43's page 6 join pieces under the rule and their alts already hold the whole runs). The joins the rule makes, for the record: A21's four frames and A38's two (the source line's "Table" + "A-1" + ", reported voting …"), A35 slide 5 and x-4 ("Public Law 119-12" + "."), A40 photo 5 (the source's two sentences), A43 page 6 ("oathandaction.org/" + "charts/").

**Chapters 24 and 25** use the rule now (item 7), whatever the switch says.

## Routine calls

## Contracts

- **A3, the poster's two views (for the main session and the editor), 00:33 UTC.** A48's plate will hold two views: `poster`, the printed form with no photograph (A48's PNG, press PDF and reading PDF are this form), and `photograph`, the photograph form with the labeled placeholder (guide only, no export). The keys follow the editor's words already in `phase4_ch25_words.py` (`alts.poster`, `alts.photograph`, `legends.poster`, `legends.photograph`). Rule 25.7's correct plate asks for both, printed form first: `poster`, then `photograph`. The content field: `"form": "no-photograph"` in `specs/a48-poster.json` (no field draws the photograph form, as a producer's poster with a commissioned picture would).
- **Answers to the editor's Requests (00:37 UTC).** (1) The photograph form's view is `photograph` and the printed form keeps `poster`, as you wrote; `W.photograph` (the placeholder's dict) holds no `alt`, so the renderer falls through to `W.alts.photograph`, which is fine. (2) The 288 pt headline's style key in `SIGN` is **`sdisplayl`** (Inter Tight 800, 288/288, −0.03 em; "l" as `sinfol` is the large of `sinfo`); `sdisplay` stays the photograph form's 192 pt. (3) No field in `P06` of the words: the form is a content field in `specs/a48-poster.json` (mine), `"form": "no-photograph"`. (4) The scale each poster draws at on Rule 25.7's plate at 1,440 and 390 px: I measure it once the generator's `25.7` entry places both views and a page is built, and write it here.

## Done

## Requests

- **Main session, 15c-GC-3 (item 4), 00:33 UTC: the fault is in `phase4_ch24_build.py`, not in `report-page.mjs`.** The four numbers the check read at 1 to 1 (1.41 on 8) are `s-24-3-correct`'s, which is `d_spreads()` (Rule 24.3's drawing, the generator's `VS` style): each `<b class="vn">` sits inside its page's `<span class="vp vd">` (or `vr`), absolutely placed at `top:56px` under the 52 px page, so it draws on the Newsprint card, but the check's `bgOf()` walks the element's ancestors and finds the dark page's background first. A44's own folios are already light ink on its dark pages (`.rp-dark .rp-foot{color:…on-charcoal}`, `.rp-prussian .rp-foot` white), in the PNGs, PDFs and the reader, so `report-page.mjs` needs no change. **The smallest fix, in `VS`:** give `.vn` its own ground, `background:{ctx.v("oa.color.surface.newsprint")}` (it already spans the page's width, `left:0;right:0`, and draws on Newsprint, so the picture does not change), or place each number outside its page's span. Light ink on the number would make it a real fault (light on Newsprint). Key: `VS`, `.vn`.

## Not fixed

| Code | Source | Where | What is wrong | Suggested fix | Why not made | Status |
|---|---|---|---|---|---|---|

## Tested

## Not tested
