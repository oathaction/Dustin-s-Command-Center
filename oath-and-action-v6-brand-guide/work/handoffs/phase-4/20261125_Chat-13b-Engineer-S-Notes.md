# Chat 13b, Engineer S's notes

Chapter 22 drawn, 22:23 UTC

Chapter 23 drawn, 22:23 UTC

Engineer S (oa-engineer), chat 13b, started November 28, 2026 at 21:53 UTC (read with `date -u`), after the container's restart. The file keeps the chat's date. Work: the brief's section 3.7, the application kit's new renderers for chapter 22 (DD-1, A22 to A29) and chapter 23's X, Threads and Instagram (DD-2, A30 to A37), with their exports, overlays and checks. Scratch: `/tmp/claude-0/-home-user-Dustin-s-Command-Center/8ef25629-e16e-52f8-8c11-3387b872b013/scratchpad/c13b/engineer-s/`.

## Where I am

22:33 UTC. Done. Chapter 22 drawn at 22:23 UTC and chapter 23 at 22:23 UTC; the final build of every new application ran 22:30:52 to 22:32:00 UTC from the renderers as they stand. Chapters 20, 21 and 16's run orders ran after the specifications file's last write (22:18:58 UTC) and after my last edit to `share-image.mjs`: 22:25:40 to 22:30:18 UTC. No placed plate is stale; the strict build passes (22:32:27 to 22:32:48 UTC). The data lead's rulings DL13b-1 to DL13b-11 (22:10 UTC) govern where they differ from DD-1 and DD-2 (the main session's call), and research lead 2's R-1, R-2 and R-7 (22:18:58 UTC) are drawn in.

### Run order for the new applications (for the main session and the next owner)

```
TMPDIR=<scratch> node work/build/chart-kit/oa-chart.mjs build s95 --grounds newsprint --no-sweep --out $TMPDIR/oa-chart-s95
cd work/build && node app-kit/oa-app.mjs build A22 A23 A25 A26 A27 A28 A29 --out <scratch>
cd work/build && node app-kit/oa-app.mjs build A30 A31 A32 A33 A34 A35 A36 A37 --out <scratch>
python3 -I work/build/app-kit/check-dimensions.py
python3 -I work/build/app-kit/tools/export_checks.py <scratch> work/build/exports/phase-4
```
Each under the build lock and the browser gate; the content files carry `export_date` 20261128, so no `--date` is needed. A34 reads S95's card PNGs from `$OA_S95_CARDS`, else `$TMPDIR/oa-chart-s95/s95/`, and faults if they are missing. After the editor's or the design director's turn on either generator, run the kit's build for the applications whose words moved, then the generator.

### Bytes as a plate places them (the hook's own `expand()` on turn 1's placeholders, 22:34 UTC)

| Id | Frames placed | Views in the plate |
|---|---|---|
| A22 | 11,340 | 10,809 |
| A23 | 5,840 | 5,429 |
| A25 | 5,423 | 5,062 |
| A26 | 26,143 (1440-screen placed twice) | 21,335 |
| A27 | 11,341 | 11,017 |
| A28 | 8,151 | 12,177 |
| A29 | 116,986 | 146,161 |
| A30 | 19,037 (profile-390 placed twice) | 13,135 |
| A31 | 12,205 | 12,035 |
| A32 | 78,058 (profile-1440 placed twice) | 51,843 |
| A33 | 18,657 | 18,105 |
| A34 | 39,753 | 39,390 |
| A35 | 42,659 | 59,100 |
| A36 | 6,234 | 5,995 |
| A37 | 3,256 (x-card only is placed) | 6,416 |

Chapter 22's frames as placed: 185,224 bytes, with the `substack` style (9,157 bytes scoped) and the `email` style (6,760) once each; chapter 23's: 219,859, with the `social` style (13,869). The identity masters they draw by `<use>` join the page's one sprite. Both under DD-1's allocations (277,000 and 743,000) before the generators' own words (42,062 and 37,368 bytes). Chapters 16, 20 and 21 stand at 268,882, 785,450 and 1,257,995 bytes in the strict build, the same as before their run orders (their chapter files did not move and every placed view's markup is the same).

## Contracts

Written 21:58 to 22:10 UTC. The design director's generators place frames by contract C4 and read nothing else of mine; the keys below are the ones `phase4_ch22_build.py` and `phase4_ch23_build.py` (turn 1) already place.

### ES-C1. Files

- New renderers, each with its own `build()` (the A21 pattern: `oa-app.mjs` hands the renderer its browser and the manifest, and the renderer captures its exports, runs its checks and returns its plate), so `oa-app.mjs`, `lib.mjs` and `tools/app_plates.py` need no edit and no placed plate goes stale:
  - `renderers/kit-frame.mjs`: the shared build loop for the three types below (export pages, captures at the view's device scale, each word's box, size, weight and inks, Rule 05.1's shares by `tools/screen_shares.py`, the floor, the alt check, the guide's frame). Not a type of its own.
  - `renderers/substack.mjs`, type `substack`: A22, A23, A25, A26, A27, A28.
  - `renderers/email.mjs`, type `email`: A29.
  - `renderers/social.mjs`, type `social`: A30 to A37. A33 calls `social-post.mjs`'s `render()` unchanged (A01's layout); A34 places the chart kit's own S95 card; A37 places A09's export as each platform draws it.
- `renderers/share-image.mjs` (passed to me at 00:39 UTC on November 25): R-5, a second layout for Substack's card (A27) beside A09's, with its own class prefix, so A09's markup stays byte for byte. That edit stales A09; chapter 20's run order and the pixel proof follow my last edit (brief 3.7).
- New content files, `specs/a22-avatar-tile.json` to `specs/a37-link-cards.json` (A24 has none: the design director draws the cover's placeholder).
- `check-dimensions.py`: a check for the email's `.txt` part (UTF-8, no line of symbols, no hand-wrapped paragraph) and for a PNG's "no taller than wide" where a row asks it. `tools/export_checks.py`: my types' words-at-size and crop checks, if the renderers' own checks do not already cover them.

### ES-C2. Applications, views and keys

Each view is one frame in `plates/<id>.json` (contract C4: `{key, w, h, theme, alt, html}`), drawn at its true size and scaled by the plate. Keys are the design director's.

| Id | Type | Views (keys) | Exports (dated 20261128) |
|---|---|---|---|
| A22 | substack | `1080`, `substack-sizes`, `x-sizes`, `threads-sizes`, `instagram-sizes` | `Avatar-Ampersand-B-Charcoal-Tile-1080x1080.png` |
| A23 | substack | `2688`, `header-1440`, `header-390` | `Substack-Wordmark-2688x512.png` |
| A25 | substack | `1100`, `email-600`, `email-375` | `Substack-Email-Banner-1100x220.png` |
| A26 | substack | `1440-screen`, `390-screen`, `1440-chart`, `390-chart`, `390-end` | `Substack-Post-Chart-S28-1456x<h>.png` |
| A27 | substack | `1200`, `crops` | `Substack-Share-Image-1200x630.png` |
| A28 | substack | `1440`, `390`, `free-600`, `free-375`, `imported-600`, `imported-375` | `Substack-Welcome-Image-1200x1200.png` |
| A29 | email | `600-light`, `375-light`, `600-dark`, `375-dark`, `600-images-off`, `375-images-off`, `375-light-screen`, `375-end`, `plain-text` | `Email-Working-Issue.html`, `Email-Working-Issue.txt`, `Email-Chart-S29-1104x<h>.png` and its Charcoal twin, the masthead, lockmark and two divider PNGs, and a PNG of each full view |
| A30 | social | `header`, `profile-1440`, `profile-390` | `X-Header-1500x500.png` |
| A31 | social | `profile-1440`, `profile-390` | none |
| A32 | social | `profile-1440`, `profile-390` | none |
| A33 | social | `x`, `x-feed`, `threads`, `threads-feed` | `X-Post-Laws-By-Congress-1080x1350.png`, `Threads-Post-Minimum-Wage-1080x1350.png` |
| A34 | social | `portrait`, `square`, `feed` | the kit's S95 card at both crops, under the studio's names |
| A35 | social | `slide-1` to `slide-6`, `x-1` to `x-4`, `x-grid` | one PNG a slide and a square |
| A36 | social | `story` | `Instagram-Story-Imprisonment-Rates-1080x1920.png` |
| A37 | social | `x-card`, `threads-card` | none |

A view key with a width (`header-1440`, `free-375`) is a frame of a platform's page at that window width; a key with an export's size (`1080`, `2688`, `1100`, `1200`) is the export itself in a frame; `-sizes`, `crops`, `feed` and `x-grid` set the export at the sizes a reader meets it. Every frame of a platform's page draws the platform's own parts as plain boxes with a 1 px hairline edge and a label in words (section 0), and labels a measure that is the studio's estimate.

### ES-C3. The page words each renderer reads

The renderers run the generators with `--page-words all` (read-only), as A21's does, and each plate records the hash of its own entries (`words` in the plate JSON, `app_plates.py --words-hash`), so an edit to one application's words stales that plate alone. Every entry also carries the shared keys, so an edit to `FRAME` stales every plate of that chapter.

- Chapter 22, every entry: `frame` (`substack_nav`, `substack_buttons`, `substack_byline`, `substack_form`, `substack_footer`, `substack_ground`, `estimate`, `illustrative`), `illustrative`, `tagline`, `promise`, `address`, `substack_address`.
- A22: `alt`; its chapter 23 views read chapter 23's `frame.estimate` and `frame.measured` (two words records).
- A23 and A25: `alt`.
- A26: `title`, `subtitle`, `kicker`, `lead` (list), `evidence` (label, grade line), `chart_title`, `measure`, `alt`, `caption`, `table_link`, `section_head`, `body` (list), `step`, `ask`, `signoff`.
- A27: `kicker` (lead, tail), `headline` (two lines, `{B}` for ampersand B), `focal`.
- A28: `alt`, `description`, `skip`, `free` (`subject`, `heading`, `body`, `signoff`), `imported` (the same and `signup_place`), `not_used`.
- A29: `subject`, `preview`, `date`, `web_link`, `lead` (`kicker`, `headline`, `dek`, `evidence`, `chart_title`, `measure`, `alt`, `source`, `table_link`, `body`, `link`), `last` (`kicker`, `headline`, `record`, `panel_label`, `panel_fact`, `step`, `ask`), `footer` (`tagline`, `why`, `signup_place`, `sender`, `postal_address`, `unsubscribe`, `preferences`), `images` (`masthead`, `divider`, `lockmark`), `plain` (`chart`, `image`), `docket` (read by the generator from the docket file).
- Chapter 23, every entry: `frame` (`x_buttons`, `x_name`, `threads_buttons`, `threads_name`, `instagram_buttons`, `instagram_name`, `reply_bar`, `estimate`, `measured`, `illustrative`), `profile` (`name`, `handle`, `bio` for `x`, `threads`, `instagram`, `address`), `tagline`.
- A30: `tagline` (two lines). A31, A32: the shared keys alone.
- A33: `x` and `threads`, each `kicker`, `headline`, `figure`, `counts`, `context`, `source`, `alt_short`, `post`; and `alt` (the full alt) when the editor writes it.
- A34: `post`, `alt`. A35: `kicker`, `headline`, `slides` (`name`, `date`, `what`), `finding`, `source`, `place`, `step_place`, `post`. A36: `kicker`, `headline`, `figures`. A37: `post`, `link_words`.
- Words a reader meets that no key holds yet (each view's alt beyond the application's, the overlays' labels, the switch's words, A33's full alts, the slides' alts) are my stand-ins from the specs, listed under "Composed" with the key I ask the editor to add (Requests). The plate records them as provisional nowhere: they print from the renderer until the key exists, and the list is how the editor finds them.

### ES-C4. The markup a plate places

- The generator writes the placeholder `<div data-oa-app="A26" data-oa-app-views="1440-screen"></div>`; the guide build's hook (`app_plates.py`, unchanged) puts the kit's frames in its place: per view, `<div class="oa-app-frame" data-oa-page-frame="A26 1440-screen" ...><svg class="oa-app-scale" viewBox="0 0 W H" role="img" aria-label="(the view's alt)"><foreignObject>` holding `<div class="oa-app-art" inert aria-hidden="true" data-oa-picture>` and the drawing, then the overlay `<g class="oa-app-safe">` as `lib.overlay()` writes it, with the plate's switch, a native checkbox, off at first (contract C3, AL-51).
- Each type's style is one file the hook puts in the page's head once: `plates/substack.css`, `plates/email.css`, `plates/social.css`, scoped by the hook to the frames. Class prefixes, so no rule meets another type's: `sb-` (Substack's parts), `ss-` (Substack's share card), `em-` (the email's frames), `so-` (the social frames), with `sp-` (A01's card, which no plate places), `oac-` (the chart kit's own) and `fi-` never redefined.
- Identity masters in a frame are drawn by `<use>` of one symbol the page carries once (`lib.symbolize()`, step 4); B in a hinge headline with DR-330's keyline stays inline (its outline carries its own `<use>`), and each frame's ids take the view's key, so no id repeats on the page.
- The email's frames are pictures of the working file: the same structure the HTML export carries, with its inline styles as classes in `email.css`, its images drawn from the masters and the chart kit's own drawing as inline SVG (a frame loads no file), the dark views by the treatment's class, the images-off views with each image's alt where the image stood, styled as the email styles it.
- A plate's views carry `screens` (Rule 05.1's shares on the frame's pixels: Newsprint, dark, red, panels) for the design director's shares lines.

### ES-C5. Exports and checks

- Exports go to `work/build/exports/phase-4/` named `20261128_<Title-Case-Words>.<ext>`, each in the exports manifest with its platform row. Where no row exists yet, the entry names the row I request and carries its studio size in `expect`, so `check-dimensions.py` checks it, and the row goes under Requests and Not fixed until the research lead adds it.
- Every renderer prints, per view: its size, the smallest word at its export size and at the phone's size a platform draws it, Rule 05.1's shares, the reds with their jobs, and its faults; a fault places no plate and the build exits 1.
- `OUT/<id>/facts.json` (the kit's scratch output) records every word's text, box, size, weight and inks per view, for the accessibility lead's contrast script (AL-47).
- Overlays live in the frames only; no export file carries one (AL-51).

## Composed

Words a reader meets that are my stand-ins until the editor writes them (D4-469's pattern), each printed by the renderer named and recorded in the build's facts (`OUT/<id>/facts.json`, "composed"). Each group names the key I ask the editor to add or change (Requests). Where a ruling bars a word the generator still prints, the renderer prints the ruling's form only while the generator prints that exact draft (`ruled()` in `social.mjs`), so the editor's next words replace mine with no code change.

- **Every view's alt beyond the application's own** (A22 to A37, about 60 sentences: "The file, 1,080 by 1,080 px.", "A Substack post’s first window at 1440 px: ...", "The working email at 375 px, in its dark treatment: ...", the slides' and squares' full alts). Ask: a `view_alts` key per application, or one sentence per view key.
- **Overlay labels:** A22 "The circle each app cuts", "B, 58 percent of the tile"; A23 "The wordmark, capitals 249.2 px", "Half a cap height of clear space, inside the file"; A25 "Clear space, 1.0x", "L3’s minimum at a 343 px column"; A26 "Substack’s column, 728 px" (358), "Substack’s 1:1 limit"; A27 "Landscape, 16:9", "Square, 630 by 630, Top Posts", "Thumbnail, 3:2", "Portrait, 9:16, the Share Center only"; A29 "Email body, 600 px", "Content, 552 px", "Content, 343 px", "First screen on a 375 by 667 phone"; A30 "X may crop 60 px", "The avatar’s footprint, the studio’s estimate, not measured", "The footprint box"; A34 "Profile grid crop, 3:4, centered", "A 3:4 grid cell would keep this much"; A35 the same grid label, "Margin, 64 px", "The centered 2:1 band a grid may keep"; A36 "Kept clear: top 269 px", "bottom 672 px", "sides 65 px". Ask: `FRAME['overlay']` in each generator.
- **Size and measure tags in frames:** A22's nine size lines ("40 px with 8 px corners: Substack’s header, measured on a live Classic publication, November 28, 2026" and the rest, built from `FRAME['estimate']` and chapter 23's `FRAME['measured']`); A23 and A26 "The header bar and the wordmark at 48 px: measured on a live Classic publication, November 28, 2026" (20 px on a phone); A25 "The banner drawn at the email’s width: the studio’s estimate, not measured"; A27 "The square crop at 160 px: ..."; A28 "The image at 315 px: measured ..." (203 px); A30 "Every place and size here: ..."; A31 "A portrait card 430 px tall: ..." and "The column, the avatar and the landscape image: measured November 25, 2026"; A32 "The grid’s 3:4 cut and every size here: ..."; A35 "Each square cut to 2:1 in X’s grid: ..."; A37 "The card cut to 2:1 at X’s column, 506 px: ..." and Threads' line. Ask: `FRAME['measured_live']` in chapter 22 ("measured on a live Classic publication, November 28, 2026") and the lead words of each tag.
- **A29's address slots** (DD-1 6.6, addresses only, no words of their own): `https://oathandaction.org/email/2026-11-25` (web version), `/explainers/newspaper-jobs` (piece), `/charts/s29#table` (table), `/email/unsubscribe`, `/email/preferences`, on the Illustrative stand-in domain (DR-308). Ask: `PAGES['A29']['slots']`.
- **Ruled forms (data lead), printed while the generator keeps its draft:** A33 X context "The fewest of the ten Congresses from 2005 to 2024." and both cards' short source lines (DL13b-6); A35 headline "Filed in January & law by May." in place of "A Senate vote & four months.", the place words "Slide {n} of {total}", slide 6's short source line, and each band's record line "Record: Congress.gov, S. 146, 2025" (DL13b-7); A36's figure lines in the title's order, each with its measure, state and date (DL13b-8). A33's full alts are built from the card's own words.
- **A37's post words:** "The post’s words wait on the data lead’s DL13b-9: the page this card opens holds neither S24 nor its table." (DL13b-NF2).
- **The switch's words** stay the kit's approved "Show the safe areas" on every plate.

## Routine calls

- D4-xxx | The new applications are drawn by three new renderer types with their own `build()` (`substack`, `email`, `social`), sharing one new build loop (`kit-frame.mjs`); `oa-app.mjs`, `lib.mjs` and `tools/app_plates.py` stay untouched | The kit already hands a renderer with `build()` its browser, manifest and plate path (A21, chat 12b), and an edit to a shared file stales every placed plate (brief 3.7)
- D4-xxx | W12b-1 (a hatched overlay's fill in guide placement) is left for the next change to `lib.mjs`; my plates name the hatch fill inline, as A21's do | No edit to `lib.mjs` was needed this chat, and W12b-1 alone does not justify staling every placed plate
- D4-xxx | The data lead's rulings govern where they differ from DD-1 and DD-2: S28 and S29 draw at 327 px with the kit's `div.oac-src` whole (exports 1,456 by 1,309 and 1,104 by 1,624), S95's PNGs are copied byte for byte, the trackers show the record's end state, the story draws no chart | The main session's call, 22:10 UTC; DL13b-1 to DL13b-8
- D4-xxx | Substack's share card's sign-off sits at x 795, not DD-1's 771 | DD-1 2.6 sets it "24 px in from the square's right side" and every mark inside 309 to 891; 795 + 96 = 891 holds both, 771 holds neither. For the design director to confirm
- D4-xxx | Research lead 2's measures (R-1, 22:05 to 22:06 UTC) replace DD-1's stand-ins in the frames: Substack's header bar 100 px with the wordmark at 48 px at 1440 and a 56 px bar with Substack's 20 px cap on a phone; the logo at 40 and 32 px with 8 px corners; the post title 32 px on 36 at both widths, the subtitle 18 on 24, a Heading 2 30.9 px (27.6); the welcome image 315 px (203). The wordmark file stays as DD-1 draws it, its manifest entry noted "not final" | Measured facts are not design calls; the wordmark's phone size is (the main session's message, 22:22 UTC)
- D4-xxx | A33's X card meets `x.post_portrait` and A35's squares `x.post_four_square`, the rows research lead 2 added (R-7) | They exist since 22:18:58 UTC
- D4-xxx | A view's line box may pass the live box by 12 percent of its size; the ink is checked on the pixels by `export_checks.py` | A kicker's line box at 36 px reaches 3 px above A01's 64 px margin where its letters do not, as `export_checks.py` already reads A01
- D4-xxx | The email's frames are the file's own structure drawn with classes (its inline styles moved to `email.css`, its dark and phone rules on a class of the frame's root), and the build proves every word of each light and dark frame at 600 and 375 px sits within half a pixel of where Chromium draws the file | A media query inside a frame reads the guide's window, not the frame's; the classes cut each frame's bytes, and the proof shows the picture is the file
- D4-xxx | The email's six images (S29's two stills, the masthead, the lockmark, the divider and its twin) are listed in the manifest with no platform row and their exact size in `expect`, as the report page's proof is | No specifications row covers an email's images (Request R-S1)
- D4-xxx | The plain-text part carries S29's reading guide after its measure line, as the HTML does | DL13b-2 puts the reading guide in the live text, and AL-31 asks the same words in the same order
- D4-xxx | The grid (A32) shows five posts, S95 once as the portrait (DL13b-5), and the one-figure cards' frames on Threads (A31) draw the card at the studio's estimated 430 px (254.4) | DD-2 12.1's sixth cell was S95's square
- D4-xxx | The story's sign-off sits on Newsprint and takes the light card's paints (nodes and links Charcoal, the lever red), and its feed test reads the light card's dark pixels | DD-2 12.4 places it inside the safe box, above the Charcoal band
- D4-xxx | A37 draws A09 at X's and Threads' sizes with no post words beside it | DL13b-9: A09's page holds neither S24 nor its table (DL13b-NF2)

## Done

- **Contract (ES-C1 to ES-C5)**, 21:58 to 22:10 UTC, above.
- **Renderers, new:** `work/build/app-kit/renderers/kit-frame.mjs` (the shared build loop, the chart kit's stills and cards, the facts, the checks), `substack.mjs` (A22, A23, A25 to A28), `email.mjs` (A29), `social.mjs` (A30 to A37).
- **`renderers/share-image.mjs`** (R-5): `substack_card()`, Substack's share card, a second layout beside A09's with its own `ss-` classes; A09's `render()` untouched.
- **Content files, new:** `work/build/app-kit/specs/a22-avatar-tile.json`, `a23-substack-wordmark.json`, `a25-substack-email-banner.json`, `a26-substack-post.json`, `a27-substack-share-image.json`, `a28-substack-welcome.json`, `a29-email-working.json`, `a30-x-profile.json`, `a31-threads-profile.json`, `a32-instagram-profile.json`, `a33-one-figure-cards.json`, `a34-instagram-chart-card.json`, `a35-steps-sequence.json`, `a36-instagram-story.json`, `a37-link-cards.json`.
- **`check-dimensions.py`:** a check for an email's plain-text part (UTF-8, no line of symbols, no paragraph wrapped by hand, every address the HTML links), and "no taller than wide" for a `max` row with equal sides; its self-test gains three cases.
- **`tools/export_checks.py`:** the feed test reaches the Substack card and the social cards, slides, squares and story.
- **Plates, new:** `work/build/app-kit/plates/a22.json` to `a37.json` (no A24), `substack.css`, `email.css`, `social.css`.
- **Run orders, chapters 20, 21 and 16** (22:25:40 to 22:30:18 UTC), each generator, the kit's build of its plates, the generator again: they clear A09 (my `share-image.mjs` edit and the specifications file) and A10 and A21 (the specifications file); the only files that moved are the plates' input hashes and write times, the atlas test's record and the two chapter manifests' recorded hashes (`manifest-web.json`, `manifest-atlas.json`). W12b-1 did not ride: no shared kit file was edited.
- **Exports, new (dated 20261128, in `work/build/exports/phase-4/`, each in the manifest):** the avatar tile; Substack's wordmark, email banner, post still (S28, 1,456 by 1,309), share image and welcome image; the working email's HTML and `.txt` part, its two S29 stills (1,104 by 1,624), masthead, lockmark and two divider PNGs, and its six captures (600 and 375 px, light, dark, images off); X's header; the two one-figure cards; S95's portrait and square (the chart kit's own PNGs); six carousel slides; X's four squares; the story. 46 manifest entries in all.

## Requests

- **R-S1, research lead (through the main session):** rows for the working email's images, so `check-dimensions.py` checks them against the table: `email.chart_image` (1,104 px wide, twice the 552 px column, no taller than its drawing; studio choice) and `email.identity_image` (each at twice its CSS size: 564 by 96, 48 by 48, 96 by 48; studio choice). Until then each carries its size in `expect`.
- **Editor:** the keys under "Composed"; A26's `step` and `ask` from research lead 2's R-3 (AmeriCorps, December 29, 2026); A35's headline and place words, slide 3's words that the committee held no hearing and no vote (DL13b-7); A36's figure lines (DL13b-8); A33's full alts (`alt`) and X's context (DL13b-6); `PROFILE` bios within R-6's 150 characters.
- **Design director:** A23 under R-1's 20 px phone cap (the file is drawn as DD-1 sets it, not final); the share card's sign-off at x 795 (Routine calls); Rule 05.1 on the frames that run past 85 percent Newsprint (A26 1440-screen 88.6, A28 1440 92.1; both expected in DD-1 3.5 and 2.7); the slides' first slide, which leaves its lower half Newsprint (77.7 percent, inside 05.1).
- **Main session:** A09, A10 and A21 went stale with the specifications file's rewrite (22:18:58 UTC) and A09 with my `share-image.mjs` edit; chapters 20, 21 and 16's run orders are rerun below.

## Not fixed

| Code | Source | Where | What is wrong | Suggested fix | Why not made | Status |
|---|---|---|---|---|---|---|
| ES13b-1 | Engineer S | A23's file, `specs/a23-substack-wordmark.json` | R-1: Substack caps the wordmark at 20 px tall on a phone, where DD-1's capitals (half a cap height of clear space) draw at 9.7 px, under Rule 03.4's 14 | Capitals filling 70 percent of the file's height, or the logo alone on a phone (the design director's call) | A design call; the main session asked me to draw DD-1 for now | Open, for the design director |
| ES13b-2 | Engineer S | A29's images | No specifications row covers them; checked against their own size in `expect` | R-S1's two rows | Rows come only through the research lead | Open |
| ES13b-3 | Engineer S | Chapter 22's bytes | A29's plate holds 151,475 bytes for nine views, the chart's drawing in each; the seven views the generator places come to about 120,000 | Draw S29's still once as a symbol the frames `<use>`, as `lib.atlas_symbolize` does for the atlas | Not reached; the allocation moves as content needs (DR-271) | Open, low |
| ES13b-4 | Engineer S | A37 | The link cards carry no post words | DL13b-9's two choices | DL13b-NF2 | Open |
| W12b-1 | Engineer W, chat 12b | `lib.mjs` `overlay()` | A hatched overlay placed in the guide paints nothing unless its plate names the fill inline | As the register says | No edit to `lib.mjs` this chat; my plates name the fill inline | Open, low |

## Tested

- **Every new application, built twice into the repository** (22:22:56 to 22:24 UTC, then 22:30:52 to 22:32:00 UTC from the final renderers, one browser each run after "OK to open one"): every view 0 faults in its renderer's checks (each word at or over its view's floor where one is set, inside its live box, 4.5 to 1 on its ground by computed color, one working red a view, every word of a card, slide, square and story in its alt); trial builds into scratch before each (22:07 to 22:21 UTC).
- **`check-dimensions.py`**, 22:32 UTC: 120 of 120 exports pass, among them all 46 new manifest entries against their rows (`substack.logo`, `x.avatar`, `threads.avatar`, `instagram.avatar` for the one tile; `substack.wordmark`, `substack.email_banner`, `substack.post_chart` at 1,456 by 1,309, no taller than wide, `substack.social_preview`, `substack.welcome_image`; `email.body_width`, `email.gmail_clip` and `email.phone_check` for the file, its text part and its captures; `x.header`, `x.post_portrait`, `threads.image`, `instagram.portrait`, `instagram.square`, `instagram.carousel`, `threads.carousel`, `x.post_four_square`, `instagram.story`) and the email's six images against their `expect` sizes. Its self-test passes with the three new cases.
- **`tools/export_checks.py`** on the exports' pixels, 22:32 UTC: 12 of 12 chapter 22 views and 16 of 16 chapter 23 views pass: lowest contrast 5.49 to 1 (S28's and S29's source lines, Deep Stone on Newsprint; 7.26 on S29's Charcoal twin), every word at its floor, one working red at most, the feed test 8 of 8 nodes at 432 (500) and 360 px on the share card, both one-figure cards, every slide and square and the story; Newsprint 67.0 on the share card, 73.2 and 73.9 on the one-figure cards, 67.9 to 80.8 on the slides, 74.4 to 76.0 on the squares, 66.4 on the story, 82.7 on X's header.
- **The email:** 17,237 bytes of HTML (under 40,000) and 2,610 of plain text; in Chromium at 600 and 375 px, light, dark (emulated `prefers-color-scheme: dark`) and with every PNG request refused: no document wider than its window, the smallest word 13 px, every link 44 px tall (the ask 50); the file holds no web font, no `-webkit-text-size-adjust:none`, no `outline:none` and no `nowrap`. Every word of the 600 and 375 px frames, light and dark, sits within 0.25 px of where Chromium draws the file (35 word runs each, 0 placed differently). Looked at the six captures: one column at 375, the dark treatment's panels with their Stone edges, each alt shown with images refused.
- **Chapters 20, 21 and 16's run orders** (22:25:40 to 22:30:18 UTC, each generator before and after the kit's build): every export PNG of chapters 16, 20 and 21 compared pixel for pixel with its copy taken at 22:25:33 UTC: 62 of 62 with 0 pixels differing, and the 13 HTML, PDF, ICO, SVG and manifest files byte for byte the same. Every view's markup in plates A04 to A21 is the same as before; A09's inputs changed only in `share-image.mjs` and the specifications file's hashes. The atlas test: 1,408 PASS, 0 FAIL, self-test PASS. The atlas plates' write times move on a rerun, as they did on Engineer A's (the pruned style's record is added after the drawing).
- **No placed plate is stale** (`app_plates.stale()` over every plate, 22:32 UTC). `phase4_ch22_build.py --check`: 11 rules, 25 specimens built, 0 waiting; `phase4_ch23_build.py --check`: 10 rules, 21 specimens built, 0 waiting (22:32 UTC; neither wrote a file).
- **Strict build** to scratch, 22:32:27 to 22:32:48 UTC: exit 0, 0 warnings, 13,524,349 bytes (chapters 22 and 23 not yet written by their generators, so the page holds none of the new frames).
- **Looked at** contact sheets of every new frame and export at reduced size; the slides' trackers show the record's end state with the two struck steps.

## Not tested

- The guide check (the main session runs it), and the new frames on the guide's page: the generators have not written chapters 22 and 23, so no frame is placed in a page yet and the switch, the overlays and the 48em layout are unwalked there.
- Real mail apps, a mail app's own dark mode and image blocking (simulated in Chromium only), Outlook's `[data-ogsc]` rules and the `<!--[if mso]>` table: no mail account here.
- Substack's, X's, Threads' and Instagram's live pages with our files on them; every frame is the studio's drawing from the research lead's measures and estimates.
- The accessibility lead's axe and keyboard walk of the email and its contrast script on every export (it can read each word's box from `OUT/<id>/facts.json`, in my scratch under `r22/out/` and `r23/out/`).
- The data lead's sign-off on the drawn charts (S28, S29, S95) and figures in their final words: the slides' headline, the story's figure lines and the one-figure cards' context and source lines print ruled stand-ins until the editor's turn.
- A screen reader on the email.

## November 28, turn 2: DD-3 and DD2-NF2 (23:00 to 23:09 UTC)

From design director 2's Requests (its notes, "November 28, design director 2"; DD-3 at the top of the specs file) and the main session's messages of 23:00 and 23:02 UTC.

### Done

- **DD2-NF2, `kit-frame.mjs`:** a view measured in the browser comes back with its SVG elements self-closed (`self_close()`), and each new plate's identity symbols take the string another plate already places under the same id where the two differ only in how an empty element closes (read with `fs.promises`, so another plate never counts as an input). Every plate's 30 symbols now match across all 36 plates (checked by script, 23:06 UTC), and the strict build no longer warns about them.
- **`substack.mjs` (DD-3 2.2, 2.4, 2.7):** A23's file is 3,180 by 288 px, the 24 px master drawn 12 times (2,652 by 288 at x 264) on Charcoal, overlay the 264 px capitals box and the 1.0x side bands, export `20261128_Substack-Wordmark-3180x288.png` with no "not final" note (ES13b-1 closed). The header bar is 76 px with the image 24 px tall on a desktop and 56 px with the image 20 px tall at x 12 on a phone; a post page's header is the bar alone. The welcome image is 1,360 by 630 px, L1 from the 24 px master drawn 3.2 times, drawn 680 by 315 at 1440 and 358 by 165.8 at 390; export `20261128_Substack-Welcome-Image-1360x630.png`. `plate_head` updated in `specs/a23-substack-wordmark.json` and `specs/a28-substack-welcome.json`. The two superseded files (`..._Substack-Wordmark-2688x512.png`, `..._Substack-Welcome-Image-1200x1200.png`, which no manifest entry names any more) are deleted from `work/build/exports/phase-4/`.
- **`email.mjs` (DD-3 6.2, 6.3, 6.7):** the footer on Newsprint under a 1 px Stone hairline, 32 px above and below; the lockmark PNG on Newsprint with its Charcoal twin (`.oa-l`, `.oa-d`), exports `Email-Footer-Lockmark-48x48` and `Email-Footer-Lockmark-Charcoal-48x48`; the tagline and links in the primary ink, the lines in the secondary ink; the dark treatment turns the footer Charcoal with its Stone line on top; the ask's padding 12 by 16 px. The frames mark the last story and the footer as sections, and the light and images-off frames are judged by Rule 05.1 on each section's opening screen.
- **`social.mjs` (DD-3 12.1, 12.3, 13, 10.3):** the grid holds four posts (the carousel's first slide, S95's portrait, the laws card, the minimum wage card); slide 1 carries a line 24 px under its tracker (`PAGES['A35']['never']`, a composed stand-in until written) and the record line in its band; A33's counts and context lines set balanced by a wrapper class (`.so-a33`), so `social-post.mjs` and A01 stay byte for byte; A37 draws S24's own page card, A09's layout through `share-image.mjs`'s `render()` with `PAGES['A37']['card_kicker']` and `['card_headline']` (composed stand-ins until written: "Explainer · Business", "Applications rose / in every state."), with the post's words beside it. A09's plate is unchanged.
- **Builds:** A22 to A37 with `--date 20261128` (23:05:40 to 23:06:25 UTC, every view 0 faults); chapters 20 and 16's run orders (23:06:31 to 23:07:33 UTC) for A09, A10 and A21, stale from the specifications file's write at 23:01:52; then `phase4_ch22_build.py` and `phase4_ch23_build.py` (23:07:52 UTC), which wrote chapters 22 and 23. Chapter 21's plates read nothing that changed since its run at 22:26 (no stale plate), so it was not rerun.

### Composed (added)

A35 slide 1 "Steps 2 and 3, a hearing and a committee vote, never happened." (ask: `PAGES['A35']['never']`); A37's card "Explainer · Business" and "Applications rose / in every state." with its alt (ask: `card_kicker`, `card_headline`, `card_alt`); A23's tags "Our Wordmark size, 24 px, in a 76 px bar, the size plus 52 px: the rule measured on a live Classic publication, November 28, 2026" and the phone's 20 px line; A23's overlay "Capitals, 264 px" and "Clear space, 1.0x"; A28's "The image in Substack’s box, 680 by 315 px: ..." (358 by 165.8).

### Tested

- Every new view 0 faults. The email's sections by Rule 05.1 (screen_shares.py on the frames): 600 light, first screen 79.1 percent Newsprint, last story 75.2, footer 77.2; 375 light 76.0, 73.4, 76.3 (red 4.94 in the footer's window); images off the same within 0.2. Every word of the 600 and 375 px frames, light and dark, within 0.25 px of the file. A27's sign-off at 795 confirmed by DD-3.
- Chapters 16 and 20's exports before and after their reruns: 62 of 62 PNGs with 0 pixels differing, 12 other files byte for byte; every view's markup in plates A04 to A19 and A21 the same.
- Strict build with chapters 22 and 23 placed (23:07:58 to 23:08:22 UTC): exit 1 with one warning, "[Rule 22.2] s-22-2-correct: A23 has no view 2688; it draws 3180, header-1440, header-390", and no other: chapter 22's generator still places A23's old key (line 872) and its words "2,688 by 512 px, the file" (line 631). 14,210,452 bytes; chapter 22 329,380 (allocation 386,000), chapter 23 340,391 (875,000); chapters 16, 20 and 21 at 282,279, 786,173 and 1,258,000.

### Requests (added)

- **Editor, holding `phase4_ch22_build.py`:** A23's view key `'2688'` becomes `'3180'` in Rule 22.2's placement (line 872), and `VIEW_WORDS['2688']` becomes `'3180'` with the file's size in words (line 631). That clears the strict build's one warning.
- **Design director and accessibility lead:** in the dark treatment at 375 px the footer's window holds 5.21 percent Pillar Red (the ask without its keyline on Charcoal); the light frames stay inside Rule 05.1 at every section.

## November 28, turn 3: the editor's words wired (23:25 to 23:30 UTC)

From the main session's message (23:25 UTC), editor 2's Requests ("## November 28, editor 2" in the editor's notes) and design director 2's ruling on the dark ask.

### Done

- **Every renderer reads editor 2's keys** through one helper, `pick()` in `kit-frame.mjs` (the generator's word where it prints one, else a stand-in, listed; `{w}`, `{h}` and `{col}` take the drawn number): `view_alts` for every view of A22 to A37; `tags` (A22's four size lists, A23, A25, A26, A27, A28 with `{w}` and `{h}`, A30, A31 with `{h}`, A32, A35's `x-grid`, A37's two); `FRAME['overlay']` for A22, A23, A25, A26 (with `{col}`), A27, A29 (with `{w}`), A30, A34, A35 and A36; A29's `slots`; A35's `never`, `record` and `square_place` (X's squares now read "1 of 4" to "4 of 4"); A37's `card_kicker`, `card_headline`, `card_alt` and its post words. Each export of a card, slide or square carries its alt pair in the manifest (`alt`, `alt_short`, from `alt_short` and A35's `view_alts_short`). The build's facts list no stand-in: nothing composed ships (checked by script over every `facts.json`, 23:29 UTC).
- **ED2-NF1:** the `.txt` part writes "(Illustrative)" after each address on the stand-in domain (five addresses, eight labels in all with the slots' worded samples).
- **The dark ask (design director 2, DD-3 6.5):** `DARK.ask` is `border-color:{c:--oa-color-surface-charcoal}` under the query, under `[data-ogsc]` and on the frames' dark class alike; A29's `spec_source` names it. The dark last windows now hold 2.57 percent red at 600 px and 4.94 at 375 (5.21 before).
- **ED2-NF3:** `s-22-10-failure` is drawn by chapter 22's generator (its `FOOT` style and `s22_10_failure`), not by the kit, so I left it; the layout's owner draws its footer on Newsprint.
- **Run order:** A22 to A37 (23:28:19 to 23:29:00 UTC, every view 0 faults; the email's frames within 0.25 px of the file, 37 word runs each); `phase4_ch22_build.py` and `phase4_ch23_build.py` (23:29 UTC, 0 waiting); `phase4_ch20_build.py` again, since its files table reads the exports manifest; `check-dimensions.py` 121 of 121; `export_checks.py` 13 of 13 and 16 of 16.
- **Strict build** (23:29:53 to 23:30:14 UTC): exit 0, 0 warnings, 14,237,256 bytes, 24 chapters, 430 rules; chapter 22 348,738 bytes (allocation 386,000), chapter 23 347,837 (875,000), chapter 20 786,173.

