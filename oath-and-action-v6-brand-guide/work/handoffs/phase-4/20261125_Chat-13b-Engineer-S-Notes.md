# Chat 13b, Engineer S's notes

Engineer S (oa-engineer), chat 13b, started November 28, 2026 at 21:53 UTC (read with `date -u`), after the container's restart. The file keeps the chat's date. Work: the brief's section 3.7, the application kit's new renderers for chapter 22 (DD-1, A22 to A29) and chapter 23's X, Threads and Instagram (DD-2, A30 to A37), with their exports, overlays and checks. Scratch: `/tmp/claude-0/-home-user-Dustin-s-Command-Center/8ef25629-e16e-52f8-8c11-3387b872b013/scratchpad/c13b/engineer-s/`.

## Where I am

21:58 UTC. Read the role file, CLAUDE.md, the brief, DD-1, DD-2 and the rule plan, the design director's, accessibility lead's, research lead's and Engineer A's notes, and the kit (`lib.mjs`, `oa-app.mjs`, the renderers for A01, A09, A10 and A21, `check-dimensions.py`, `app_plates.py`) and both chapter generators' `--page-words all`. Contract below. Drawing chapter 22 next.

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

Words a reader meets that are my stand-ins until the editor writes them (D4-469's pattern). Each line: where it prints, the stand-in, the key I ask for.

(filled as the renderers land)

## Routine calls

- D4-xxx | The new applications are drawn by three new renderer types with their own `build()`, sharing one new build loop, and `oa-app.mjs`, `lib.mjs` and `tools/app_plates.py` stay untouched | The kit already hands a renderer with `build()` its browser, manifest and plate path (A21, chat 12b), and an edit to a shared file stales every placed plate (brief 3.7: new code in new files where you can)

## Done

## Requests

## Not fixed

| Code | Source | Where | What is wrong | Suggested fix | Why not made | Status |
|---|---|---|---|---|---|---|

## Tested

## Not tested
