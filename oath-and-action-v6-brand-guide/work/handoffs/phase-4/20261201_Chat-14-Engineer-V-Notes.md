# Chat 14: Engineer V's notes (the new renderers for chapter 23)

Written December 1, 2026 by Engineer V, from 20:34 UTC. Brief: `work/handoffs/phase-4/20261201_Chat-14-Brief.md`, section 3.7, with 3.1.4's shared-file rule and section 4. Spec: DD-4 in `work/handoffs/phase-4/20261125_Chapter-22-23-Specs.md` (DD-4a to DD-4e, ready 20:23 to 20:32 UTC). Scratch: `/tmp/claude-0/-home-user-Dustin-s-Command-Center/3e13566b-d36f-51c2-b4d8-79d03d8d1293/scratchpad/c14/engineer-v/`.

## Where I am

20:50 UTC. Contract written 20:37 UTC. Item 2 (A38) drawn in a scratch copy of the kit (a scratch root whose `work/build/app-kit` is a copy and every other folder a link to the repository), so no repository plate goes stale while I iterate: 9 views, 0 faults; A21 rebuilt there with the extended renderer, 7 of 7 PNGs with 0 pixels differing and its four views' markup the same. Not yet written into the repository. Next: `check-dimensions.py`'s caption and PDF checks, then A43 (item 3). `social.mjs` waits for Engineer Q's word.

## Routine calls

## Contracts

Written 20:37 UTC, from DD-4a to DD-4e (read 20:34 UTC), the rulings DQ-1 to DQ-6, AL-53 to AL-71, DL14-1 to DL14-12, F1 to F7, Engineer S's ES-C1 to ES-C5 (chat 13b) and Engineer Q's DQ-4 code in `kit-frame.mjs` (`key_layers`, `twin_lines`, `frame_marks`). The generators place frames by contract C4 and read nothing else of mine. Where a DD-4 key below is not yet in `phase4_ch23_build.py`, the renderer prints a stand-in from DD-4's drafts, listed under "Composed" with the key it waits for, as Engineer S did (`pick()`).

### EV-C1. Files

- **`renderers/video-frame.mjs`, extended (A38), never copied.** Every new behavior is switched on by keys A38's content file sets and A21's does not (`dd4: true` on the spec; per view `kind`, `zones`, `safe_row`, `question`, `step`, `host`, `keys`), so A21's run order rebuilds its seven PNGs (four frames, three overlay twins) with 0 pixels differing and its plate's view markup byte for byte. `kit-frame.mjs` imports `video-frame.mjs`, so each edit to it stales A21 and A22 to A37: I develop in a scratch copy of the kit (a scratch root whose `work/build/app-kit` is a copy and every other folder a link to the repository) and write `video-frame.mjs` into the repository once, then say so here with the time (Requests).
- **`renderers/document.mjs`, new, type `document` (A43):** the LinkedIn document as a tagged PDF from an HTML source, Chromium's `page.pdf({ tagged: true, outline: true })` with a pypdf post-step for `/DisplayDocTitle`, `/Lang` and the XMP title if Chromium omits them; and the guide's frames `page-1` to `page-6` through `kit-frame.mjs`'s `build_views()` (imported, never edited).
- **`renderers/social.mjs`, extended (DD-4b to DD-4d), only after Engineer Q writes "social.mjs: done, Engineer V's now":** A39 (YouTube), A40 (TikTok), A41 (LinkedIn's two pages), A33's `linkedin` views, A37's `linkedin-card`. A22's new views (`youtube-sizes`, `tiktok-sizes`, `linkedin-sizes`) and its 800 and 400 px exports belong to A22's renderer, `substack.mjs` (Engineer Q's file): Request below.
- **New content files** in `work/build/app-kit/specs/`: `a38-video-frames.json`, `a39-youtube-channel.json`, `a40-tiktok.json`, `a41-linkedin-profiles.json`, `a43-linkedin-document.json` (A42 is not used by DD-4 and stays free). Each with `export_date` 20261201, `words_generator` `work/build/scripts/phase-4/phase4_ch23_build.py`, `plate_head`, `plate_line`, and the alt pair with `carried_by` for each export (AL-69).
- **`check-dimensions.py`:** the caption files (AL-57: UTF-8, `WEBVTT` header, SubRip numbering and `,` times, both files the same words and times, lines at 42 or 34 characters, cues 1 to 7 s at 20 characters a second or fewer, no overlap, no cue settings), the PDF (AL-67's ten points by pypdf: `/MarkInfo /Marked`, `/StructTreeRoot`, `/Lang` en-US, `/Title` with `/DisplayDocTitle`, no encryption, one page size, page count) and JPEG or WebP for `tiktok.photo`. Its self-test gains a case for each. **`tools/export_checks.py`:** contrast and floor on every new export's pixels from the renderers' word records.
- **No edit** to `lib.mjs`, `oa-app.mjs`, `tools/app_plates.py`, the chapter generators, `kit-frame.mjs`, `substack.mjs` or `email.mjs`. The specifications JSON only through the research lead.

### EV-C2. Applications, views and keys

Each view is one frame in `plates/<id>.json` (contract C4: `{key, w, h, theme, alt, legend, screens, html}`), drawn at its layout size and scaled by the plate. Keys are DD-4's.

| Id | Type | Views (keys) | Exports (date stem 20261201) |
|---|---|---|---|
| A38 | video-frame | `1920-title`, `1080-title`, `1920-s04`, `1080-s04-whole`, `1080-s04-short` (board 2 only; in the plate, never placed by the chapter until Dustin chooses), `1920-host`, `1080-host`, `1920-end`, `1080-end` | `Video-Title-Frame-1920x1080`, `Video-End-Frame-1920x1080`, `Video-Host-Frame-Name-Plate-1920x1080`, `Video-Frame-S04-Title-Safe-Width-1920x1080`, `Video-Title-Frame-1080x1920`, `Video-End-Frame-1080x1920`, `Video-Host-Frame-Name-Plate-1080x1920`, `Video-Frame-S04-Vertical-Whole-Source-Line-1080x1920`, `Video-Frame-S04-Vertical-Short-Source-Line-1080x1920`, each PNG with a `-Safe-Areas-` twin as A21 names them; `Video-S04-Captions-Landscape.vtt` and `.srt`, `Video-S04-Captions-Vertical.vtt` and `.srt`; `Video-S04-Transcript.html` (AL-59) |
| A39 | social | `banner`, `banner-devices`, `channel-1440`, `channel-390`, `thumbnail`, `thumbnail-feed-360`, `shorts-cover`, `shorts-cover-4x5` | `YouTube-Banner-2560x1440.png`, `YouTube-Thumbnail-Which-Age-Groups-3840x2160.png`, `YouTube-Shorts-Cover-Which-Age-Groups-2160x3840.png` |
| A40 | social | `profile-390`, `photo-1` to `photo-5`, `photo-2-app-390` | `TikTok-Photo-1-Of-5-Homeownership-Under-35-1080x1920` to `5-Of-5` (WebP lossless if the container writes it, else JPEG at 95) |
| A41 | social | `company-cover`, `personal-cover`, `company-1440`, `company-390`, `personal-1440`, `personal-390` | `LinkedIn-Company-Cover-1512x256.png`, `LinkedIn-Personal-Cover-1584x396.png` |
| A43 | document | `page-1` to `page-6` | `LinkedIn-Document-Household-Income-By-Fifth-2025.pdf` |
| A22 (new views) | substack | `youtube-sizes`, `tiktok-sizes`, `linkedin-sizes` | `Avatar-Ampersand-B-Charcoal-Tile-800x800.png`, `...-400x400.png`; the 1,080 px file gains `youtube.watermark` |
| A33 (new views) | social | `linkedin`, `linkedin-feed` | `LinkedIn-Post-House-Campaign-Money-1080x1350.png` |
| A37 (new view) | social | `linkedin-card` | none (A09's file) |

A view key with a width (`channel-1440`, `profile-390`) is a frame of a platform's page at that window; a key with a kind (`1920-title`, `photo-2`) is the export in a frame; `-sizes`, `-devices`, `-feed-360`, `-4x5` and `-app-390` set the export as a reader meets it. Platform parts are labeled boxes (section 0), measures not ours labeled "our estimate" from the generator's `FRAME['estimate']`.

### EV-C3. The page words each renderer reads

From `phase4_ch23_build.py --page-words all` (read-only), each application's entry with the shared keys (`frame`, `profile`, `tagline`); the plate records the hash of its own entries. Until an entry exists, stand-ins from DD-4's drafts, listed under "Composed".
- **A38:** `question` (one key for the title frames, the thumbnail, both covers and the video's title, 100 characters or fewer); `step` (the end frame's sentence, read by the generator from the research notes with a stop); `name_plate` (`name`, `role`: "Dustin Cathcart", "Founder and Editor"); `placeholder` (lines: "Placeholder", what it waits for, its ratio); `source_short` (DL14-4's line; the build checks each phrase against `s04.json`'s `source_line`, DL14-10); `frames.<key>` with `caption` (two lines at most), `alt` (every word the frame shows), `time`; `cues` (a list of `{start, end, text, speaker}` for each cut, `landscape` and `vertical`, with the whole source line's cues for version B; AL-57); `transcript` (`title`, `length`, `date`, `finding`, `on_screen`); `legend` (each layer's words with its figure and basis, by layer key: `title_safe`, `caption_zone`, `controls`, `watermark`, `end_screen`, `shared_safe`, `tiktok_buttons`); `view_alts`; `switch`. The source line on screen is never a word key: it comes from `s04.json` through the kit's `p.oac-source`. `tagline` is the shared key.
- **A39:** `channel_description` (opens with the tagline), `video_description` (finding; S04's publisher, title and period; the transcript's link; then the whole source line read from `s04.json`), `alt`, `alt_short`, `carried_by` per export, `view_alts`, `tags`, `legend`. The question is A38's key, never typed twice.
- **A40:** `profile` (`name`, `handle`, `bio`), `photos` (five lists in DL14-6's order: the kicker, the title's grade line, the notes, the short source line, the step), `place` ("{n} of {total}"), `record`, `source_short` (checked against S20's line), `post_title` (90 UTF-16 units), `post_description` (4,000), `alt`, `alt_short`, `view_alts`, `legend`.
- **A41:** `company` (`name`, `tagline_field`, `about`), `personal` (`name`, `headline`, `placeholder`), `alt`, `alt_short`, `carried_by`, `view_alts`, `legend`.
- **A43:** `title` (the PDF's `/Title` and LinkedIn's document title), `kicker`, `headline` (two lines, `{B}` for ampersand B), `pages` (each page's heading and words), `place`, `table_head`, `site` (the words that say where to read it), `post`, `alt`, `alt_short`, `page_alts`. Figures, labels and the source line come from S18's spec and sidecar.
- **A33 `linkedin`:** `kicker`, `headline`, `counts`, `context`, `source`, `alt`, `alt_short`, `post`; the figure read from S76's data with a stop. **A37 `linkedin`:** `post`.

### EV-C4. The markup a plate places

- The generator writes `<div data-oa-app="A38" data-oa-app-views="1080-title 1920-title"></div>`; the guide build's hook (`app_plates.py`, unchanged) sets each view's frame: `div.oa-app-frame[data-oa-page-frame="A38 1080-title"] > svg.oa-app-scale[role=img][aria-label=alt] > foreignObject > div.oa-app-art[inert][aria-hidden=true][data-oa-picture]`, then the overlay `g.oa-app-safe` with its switch off (on only where the generator passes it, DQ-4).
- **DQ-4:** each overlay layer keeps its line, with a Newsprint twin on every dashed edge, solid box and circle (AL-63), and takes a numeral on a chip of the frame's ground, sized to 13 px at the narrowest width the plate draws it (vertical frames and photos at a quarter, 270 px; landscape frames never under 320 px; page frames at their own width), placed clear of every word and small mark (`kit-frame.mjs`'s `key_layers`). Each view carries `legend: [{n, words}]` in the plate, which the generator's `legend()` prints as live text under the frame. Layer words come from `PAGES[id]['legend']`.
- **DQ-1:** captions drawn on a frame, and a platform's own typed words (YouTube's channel name, LinkedIn's page name, TikTok's buttons), carry `data-oa-type="platform"`, never under 13 px. **DQ-3:** an export drawn inside a platform's page (a thumbnail in a feed, the cover in TikTok's grid, the card in LinkedIn's feed) carries `data-oa-image`. **DQ-2:** a still made for a phone's feed states `data-feed-w` (390).
- Class prefixes: `vf21-` (A21's, unchanged) and `vf38-` (A38's new parts) in `video-frame.css`; `so-` in `social.css`; `dc-` for the document's frames in `document.css`. Identity marks by `<use>` of the page's one sprite (`lib.symbolize()`); every id takes the view's suffix.
- Rule 05.1's shares ride in each view's `screens`.

### EV-C5. Exports and checks

- Exports go to `work/build/exports/phase-4/` as `20261201_<Title-Case-Words>.<ext>`, each in the exports manifest with every row DD-4 names (`platform` and `also`), so `check-dimensions.py` checks each against `work/research/20261121_Platform-Specifications.json` as written at 20:18:05 UTC. A row the JSON lacks goes to Requests (for the research lead, through the main session), with the studio size in `expect` until then.
- Each renderer checks, per view, in exported pixels: every word inside its safe box and clear of every zone (AL-58), the caption zone holding captions alone; each word at its AL-54 or AL-55 tier for its part; contrast 4.5 to 1 (3 to 1 at the large size) by computed color and on the export's pixels (`export_checks.py`); one working red a frame at most; every word in the alt (D4-211); keys clear of words (DQ-4); Rule 05.1 on each light frame but the host frames. A fault places no plate and the build exits 1.
- `OUT/<id>/facts.json` records every word's text, box, size, weight, inks and part per view, for the accessibility lead's contrast script.
- Overlays live in the frames and in the `-Safe-Areas-` twins only; no other export carries one (AL-51).

## Done

## Requests

## Not fixed

| Code | Source | Where | What is wrong | Suggested fix | Why not made | Status |
|---|---|---|---|---|---|---|

## Tested

## Not tested
