# The Oath & Action application kit

This folder draws the guide's **applications**: the posts, cards, pages, emails, video frames and documents that show the
brand at work on a platform. Each one comes from a **content file**, a short JSON file that names what to draw, on which
platform, under which file names, and, for a new application, every word it prints. One command draws it at its true size,
checks it and writes its **exports**, the finished files a producer uploads: PNG pictures at a platform's exact pixels,
caption files, a transcript, an HTML email, a tagged PDF.

The command runs in **Node**, a program that runs JavaScript outside a browser, from a terminal in the project folder:
`node work/build/app-kit/oa-app.mjs build ...`. It opens a headless Chromium, the browser engine the guide is tested in,
to draw and capture each file.

Charts come from the chart kit, `work/build/chart-kit/`, whose own README says how to make a chart. This kit never redraws a
chart: it places the chart kit's own drawing, with its source line, in the application.

Written December 2, 2026 (chat 14b, Engineer T, PR-M1 part 1). The contracts behind the kit are in the engineers' notes:
chat 10's in `work/handoffs/phase-4/` (DR-297), chat 11's C1 to C9, chat 12b's W-C1 to W-C4, and chat 14b's in
`work/handoffs/phase-4/20261202_Chat-14b-Engineer-T-Notes.md` and `20261202_Chat-14b-Engineer-Notes.md`.

## What is here

| File or folder | What it does |
|---|---|
| `oa-app.mjs` | The one command. It draws each content file in a process of its own, writes its exports to a staging folder first, and moves them into the exports folder, with their manifest entries, only when the application has no fault |
| `lib.mjs` | The parts every renderer shares: the tokens, the fonts, a platform row by its id, the safe areas, the plate and its overlay, the record of every file a drawing reads |
| `renderers/` | One renderer for each `type` of content file (the list is under "Content files"). Each file's header lists the keys it reads |
| `specs/` | The guide's own content files, A01 to A49, one for each application the guide shows. Copy one as a starter; never edit one to make something new |
| `plates/` | What the guide's page places for each application (a frame that scales the drawing to the column, with its overlay). The command writes them; never edit them |
| `check-dimensions.py` | Checks every export against its platform row: size, ratio, bytes, formats, caption timing, a tagged PDF's points |
| `tools/export_checks.py` | Checks each export's pixels: words inside the live box, the type floor, contrast measured on the file, the reds, the Newsprint share, the feed test for a card's sign-off |
| `tools/pdf_tags.py` | A tagged PDF's last step (with `--write`) and, by default, a report on a PDF that never changes the file |
| `tools/` (the rest) | Helpers the command calls: `app_plates.py` (the guide build's hook that places plates), `screen_shares.py`, `ico.py`, `pdf_boxes.py`, the atlas tests |

The platform rows live in `work/research/20261121_Platform-Specifications.json` (the research lead's; its `.md` beside it
reads the same rows as a table). The exports of the guide's own applications go to `work/build/exports/phase-4/` with one
manifest, `20261121_Phase-4-Exports-Manifest.json`.

**Which drawing of a mark a piece takes.** The renderers choose it, and a content file never names a master. Chapters
03, 04 and 08 of the guide give the ranges. A card made at true pixels for a feed draws the lockmark's smooth display
master at its 96 px sign-off. A picture made at twice its drawn size (the email's pictures, a slide) and every print
piece draw the smooth masters, and the email's masthead draws L3 from its print master. A working web page carries two
drawings of its masthead's mark and of its footer's lockmark and shows one of each: the pixel master where a CSS pixel
is one device pixel, the smooth or display drawing on every other screen and in print. The guide's frame of a page keeps
the pixel drawing alone.

**The word space in print and the r in a display line** (Rules 06.4 and 24.2). In print, every display line of 32 pt and above takes a word space of +0.025 em: `report-page.mjs`, `print-piece.mjs` and `slide-deck.mjs` set it on their Inter Tight styles from that size up. A date set as a figure keeps its own spacing. In every piece, an r that a letter follows in the title, section and figure styles stands alone in a span with no tracking after it, so its arm clears the next letter: `lib.mjs`'s `pair_r()` writes `<span style="letter-spacing:…">r</span>`, and each renderer calls it once on a line it draws. The span carries the font's own kerning for that pair, and a T, W, Y or F right before the r is wrapped too so it keeps its tuck. The values are in `kern-after-r.json`, which `tools/kern_after_r.py --write` reads from the font file; nobody types them. If the font file changes, every build stops until the table is written again (`tools/kern_after_r.py --check` says which values moved), and `node tools/pair_test.mjs` tests the helper. A reader gets each word whole: the span holds one letter and names nothing, and a reading PDF's heading takes its own words (`tools/pdf_tags.py --kern`).

## How a build runs

```sh
node work/build/app-kit/oa-app.mjs build <ID>... [--all] [--spec-dir FOLDER] [--exports FOLDER] [--plates FOLDER | --no-plates]
                                         [--out FOLDER] [--date YYYYMMDD] [--no-export]
```

- An ID such as `A90` finds the content file whose name starts with `a90-` in `specs/`, or in the folder `--spec-dir`
  names. Keep your own content files in a folder of your own and name it with `--spec-dir`.
- `--exports FOLDER` writes the exports and their manifest there. Without it they go to the guide's exports folder, which
  Phase 5 packages: a producer's test always names a folder of their own.
- `--plates FOLDER` writes the plates there; `--no-plates` writes none. A content file with `"guide": false` places no
  plate either way.
- `--out FOLDER` is the kit's working folder (each application's pages, captures, `facts.json` and staging folder). It
  defaults to `$TMPDIR/oa-app-out`. Nothing in it is an export.
- `--date` puts a date other than the content file's `export_date` at the head of every file name.

What happens, for each content file:

1. **One application, one process.** With more than one content file, the command starts a process for each in turn. Each
   process records every file its drawing reads (the fonts, `tokens.css`, the chart kit's files, the words), so the guide
   build can tell when a plate is older than any of them.
2. **Drawn at true size.** The renderer for the file's `type` draws it as static markup with the guide's own tokens and
   fonts; Chromium captures each export at the platform row's exact pixels.
3. **Checked.** The renderer's own checks run on the page Chromium drew (words inside their box, the floor, the source
   line, the caption timing, the words' owner, and more). Each fault prints under the application's line.
4. **Staged, then moved.** The exports wait in `OUT/<id>/staged-exports/`. With no fault, the command moves them into the
   exports folder and writes their entries into its manifest. With any fault, nothing moves: the exports folder, its
   manifest and the plate keep what they held, the build exits 1, and the staged files stay where the fault line says,
   for you to look at.

The last lines name the manifest written and each plate's bytes. Read every line: a build of several applications prints
one result each, and a later pass does not undo an earlier fault.

## Content files

A content file is a JSON object. These keys go in every one:

| Key | What it holds |
|---|---|
| `id` | `A` and a number. The guide's own applications take A01 to A89 (A01 to A49 today). **A content file of your own takes an id from A90 to A99** |
| `type` | The renderer: `social-post` (a one-figure card), `video-frame` (video stills, caption files, a transcript), `report-page` (a research brief on US Letter, "A research brief"), `print-piece` (an explainer, a letterhead, a poster or a table tent, "A print piece"), `slide-deck` (slides, "A slide"), and the guide's own types (`social`, `substack`, `email`, `document`, `web-site`, `atlas-page`, `web-page`, `share-image`, `favicon-set`) |
| `guide` | `false` for anything that is not one of the guide's applications |
| `export_date` | The date at the head of every file name, `YYYYMMDD` |
| `export_name` | The rest of the file name, in Title-Case words joined by hyphens, ending with the size (for example `LinkedIn-Child-Poverty-S02-1080x1350`) |
| `platform` | The id of the platform row the file is made for (next section) |
| `spec_source` | Where the content came from: the rules you followed and the chart's spec |
| `plate_head`, `plate_line` | The head and the line under the drawing on the kit's measurement page |

**Words.** A new application carries every word it prints in its own content file. The guide's own applications read
their words from their chapter's generator (`work/build/scripts/phase-4/phase4_ch22_build.py`, `phase4_ch23_build.py`),
and the kit stops a content file that would print another application's words: a copy of A38's file under a new id, with
no words of its own, faults ("its content file holds no words and chapter 23's generator prints none for it"), as does a
copy of A43's ("its words were written for A43 in ..., which writes none for A92"), and a copy that keeps a guide id but
names another chart faults before it draws ("its words are A38's, written for s04; this content file draws s13").

**Charts.** Name the chart by its chart kit id (`"chart": "s02"`). Every figure, date and source line you write comes from
that chart's spec in `work/build/chart-kit/specs/` and its data file's sidecar, and the kit checks the short source lines
it can against the chart's whole one.

**Every figure carries its source, its period and the one qualification that matters**, and anything made up (a sample
address, a script no one recorded) says "Illustrative" beside it, as the guide's own applications do.

## The platform rows

Each row of `work/research/20261121_Platform-Specifications.json` has an `id` (such as `linkedin.image_portrait`), a
`width` and `height` in its `unit`, an `aspect`, a `match` (`exact`, `min`, `max` or `ratio`), the formats and bytes it
takes, a safe area, and two words on how sure the figure is: its `status` (`read`, `search-result`, `not-found`,
`measured`) and its `basis` (`platform`, the platform states it; `studio-choice`, the studio set it). `check-dimensions.py`
prints both after each file's size, so a pass against our own estimate reads as one.

Rows for a one-figure card at 1,080 by 1,350 px: `instagram.portrait`, `threads.image`, `x.post_portrait`,
`linkedin.image_portrait`. For a Substack post's chart: `substack.post_chart`. For video: `video.landscape` and
`video.vertical_shared`, with the platform rows a frame also meets (`youtube.video`, `youtube.shorts`, `tiktok.video`,
`instagram.reel`, `linkedin.video`). For LinkedIn's document post: `linkedin.document`.

## A one-figure card

For Rules 23.2 and 23.22: one finding, one figure, on Newsprint, with a Charcoal band at the foot holding the short source
line and the sign-off. The renderer is `renderers/social-post.mjs`.

1. **Pick the chart and the one figure** the chapters' rules allow, and read its spec for every word you will print.
2. **Copy the starter**, `specs/a01-instagram-portrait.json`, into your own folder as `a90-<words>.json`. Set `id` to
   `A90`, `guide` to `false`, `export_date`, `export_name`, `platform` (one of the 1,080 by 1,350 rows above) and
   `chart`.
3. **Write the words** into these keys:
   - `kicker`: two parts, the content label and its subject (`["Finding", " · Child poverty"]`);
   - `headline`: two lines. Ampersand B joins them as a hinge headline (Rule 02.27); with `"b_where": "braces"`, B sits
     only where a line holds `{B}`, and a headline with no `{B}` is plain;
   - `hinge_job`: what B's red marks, in words (Rule 05.3);
   - `figure`, `counts` (what the figure counts) and `context` (the one line that places it);
   - `source`: the **short source line**, three lines or fewer at 36 px (Rule 23.2). Each phrase must be a run of the
     chart's whole source line, word for word; the kit checks both;
   - `alt` (every word the card shows, in order) and `alt_short`.
4. **Run it** into folders of your own:

   ```sh
   node work/build/app-kit/oa-app.mjs build A90 --spec-dir MY-FOLDER --exports MY-EXPORTS --no-plates --out MY-OUT
   ```

5. **Check it** (next section): `check-dimensions.py --exports MY-EXPORTS` and `tools/export_checks.py MY-OUT MY-EXPORTS`.
   Both must pass.

## A chart still for a post

For Rule 22.6: a chart drawn at its phone width (327 px) and exported for Substack's post body (`substack.post_chart`: at
most 1,456 px wide, never taller than wide). The renderer is `renderers/substack.mjs`.

1. **Pick the chart** the chapters' rules allow, and look at its phone form: the still is that drawing.
2. **Write a content file** in your own folder as `a90-<words>.json`, with any id from A90 to A99. Set `type` to
   `substack`, `"app": "still"` and `"guide": false`, then `chart` (the chart kit's id), `export_date`, `export_name` (as
   `Substack-Post-Chart-Child-Poverty`; the kit adds the size), `spec_source` and `ground` (`newsprint`, the default, or
   `charcoal`).
3. **Write no words.** The still is the chart kit's own drawing at its 327 px phone form, with the kit's own source block
   under it.
4. **Run it** into folders of your own, with the command "A one-figure card" gives. It writes one PNG 1,456 px wide, named
   with its date, your `export_name` and its size. A phone form taller than wide is set whole on a square ground, so
   Substack shows all of it. The kit stops the still, and names the measure, if its words would then read under 13 px in
   Substack's 358 px phone column.
5. **Check it** as "A one-figure card" does: `check-dimensions.py --exports MY-EXPORTS` and
   `tools/export_checks.py MY-OUT MY-EXPORTS`. Both must pass.

## A photo carousel

For Rule 23.19: TikTok's photo post, five photos at 1,080 by 1,920 px, words at 36 px or more, "n of 5" on each. The
renderer is `renderers/social.mjs`.

1. **Pick the chart and its finding**, and read its spec for every word you will print.
2. **Write a content file** in your own folder as `a90-<words>.json`, with any id from A90 to A99. Set `type` to `social`,
   `"carousel": true` and `"guide": false`, then `chart` (the chart kit's id), `chart_px` (the chart's width on the 387 px
   layout: 236, or less down to 200; never more, so the chart stays left of TikTok's buttons), `export_date`,
   `export_name` with `{n}` where the photo's number goes (as `TikTok-Photo-{n}-Of-5-Child-Poverty-1080x1920`) and
   `spec_source`.
3. **Write the words** under one key, `words`:
   - `headline`: photo 1's short headline, three lines or fewer at 110 px. Photo 1 prints the chart's own evidence line
     and title under it, so neither is typed;
   - `chart_measure` and `record_chart`: photo 2's line beside the evidence word, and its record line. Photo 2 is the
     chart kit's own drawing;
   - `heads` and `notes`: photo 3's and photo 4's headlines (`{"photo-3": "...", "photo-4": "..."}`) and their words, two
     strings;
   - `step_head` and `step`: photo 5's headline, the step with its date, and how to take it (Rule 02.24);
   - `source_short`: photo 5's source line, six lines or fewer. Each phrase must be a run of the chart's whole source
     line, word for word; the kit checks it;
   - `record`: the record line under photos 1, 3 and 4, each phrase a run of the chart's source line;
   - `place` (`"{n} of {total}"`) and `alt_short` (`{"photo-1": "...", ...}`).
4. **Run it** into folders of your own, with the command "A one-figure card" gives. It writes five WebP files, each named
   with its date, your `export_name` and its number, and a manifest whose entries hold each photo's words in order.
5. **Write the description** from the manifest: every photo's words in order, then the chart's whole source line and the
   way to the chart's page (Rule 23.20). TikTok takes no alt text, so the description is where a reader who cannot see the
   photos finds their words.
6. **Check it** as "A one-figure card" does. Both checks must pass.

## Video frames, captions and a transcript

For Rules 23.11 to 23.14: the title frame, the host frames, the chart frames and the end frame, each in the landscape
(1,920 by 1,080) and vertical (1,080 by 1,920) shape, each with a twin that draws its safe areas; two caption files for each
shape (WebVTT and SubRip, from that shape's cue list); the transcript as an HTML page; and the files for the edit. The
renderer is `renderers/video-frame.mjs`, and its header lists every key a content file may hold.

**The files for the edit.** Every frame above draws a caption line, to show where a player's captions land. The kit also
writes each graphic frame with no caption drawn, named with "Clean"; a clean frame for each state of a chart's build,
named with "Build" and the number of rows built; and three overlays on a clear ground at the frame's size, the name
plate, the Charcoal caption band and L8. Cut with the clean frames and the overlays. The captioned frames show where the
player’s captions land, and they stay out of the edit.

**A chart frame and its time.** A chart frame draws the chart as it stands at the frame's own time, which is `time` under
the view's name in the words' `frames`. A row counts as built from the second the first cue that names it starts, in
that cut's own cue list. So a frame timed at 0:08 shows the rows the voice has read by 0:08, and the build state with
that many rows is its clean twin. The view's own `clean_name` is the whole chart, the last state. A build state's name
may carry its row's time as `At-M-SS` (`At-0-08` for 0:08); the kit checks that time against the cue list and faults
where they differ.

**Phrases a caption keeps whole.** In the content file, `keep_whole` lists the phrases a caption line never breaks: a
name, a figure with its unit, a date. The kit faults where a line break or a cue's end falls inside one. A phrase
longer than a line has to break once; `keep_whole_breaks` records each such break that a ruling lets stand, as
`{"phrase", "cut", "at"}`: the phrase, the cut (`landscape` or `vertical`) and the start of its cue.

1. **Copy the starter**, `specs/a38-video-frames.json`, into your own folder as `a91-<words>.json` (any free id). Set
   `id`, `guide` to `false`, `export_date`, `chart` and `charts` (`{"s04": [720, 408, 286]}`: the chart's id and the widths
   the views draw it at). Delete `new_export_date`: it dates the files the guide's own video gained after its first
   export, and your files take `export_date`. Set `build_order`, the chart's row keys in the order the voice reads them.
2. **Rename every file:** each view's `export_name`, `overlay_name` and `clean_name`, each name under a chart view's
   `builds` and under `overlays`, and `captions.landscape.name`, `captions.vertical.name` and `transcript.name`.
3. **Write the words** under one key, `words`, with the keys chapter 23's A38 entry holds (print them with
   `python3 -I work/build/scripts/phase-4/phase4_ch23_build.py --page-words A38` to see each one filled):
   - `question`, the title frame's one question (Rule 16.10), which also stands above the chart on a wide chart frame;
   - `cues`, the upright cut's cue list, and `cues_landscape`, the wide cut's (without it both shapes share `cues`): each
     cue `{"start", "end", "lines", "frame"}` (`lines` holds one or two lines as you break them; `frame` is `title`,
     `host`, `chart` or `end`), `speaker` on the first cue and at each change of voice. Both lists say the same words
     in the same order. Rule 16.11 sets the rest, and the kit checks each: a wide line 42 characters or fewer; an upright
     line 26 or fewer and no wider than 660 px at 47 px; each cue 1 to 7 seconds at 20 characters a second or fewer; 160
     spoken words a minute or fewer across the video, and 0.3 seconds on screen for each spoken word. A numeral counts as
     the words a voice says, so "47.7 percent" counts as four, and a docket number such as "USBC-2026-0760" counts as
     ten: each letter, the year as a year and every other figure one at a time. In the content file, `pace` may also
     hold the video to a length and a word count, `"seconds"` and `"spoken_words"` (the starter's 69 and 183); the kit
     and `check-dimensions.py` fault a cue list that runs past the one or a script that holds more than the other;
   - `step` and `step_record`, the end frame's step with its date and the record that holds it, and `place`, the line
     under the step that names where to act, as a list of runs that each stay whole on a line (Rule 23.12);
   - `source_short`, the upright chart frame's short source line, three lines or fewer, each phrase a run of the chart's
     whole one;
   - `frames`, each view's `time`, `caption` and `alt`; `legend`, the overlay keys' words; `name_plate` (`name`, `role`
     and `org`); `placeholder`; `tagline` (the locked line exactly: "A country that answers to its people.");
     `transcript` (its title, date and finding, marked Illustrative where the script is); `switch`.
   Without `words`, the kit draws nothing under your id: A38's words belong to A38.
4. **Run it** as the card's step 4 runs, with your id. The chart frames fault where the chart's labels leave the safe
   area at the views' widths: change the widths in `charts` and in each chart view, or pick a chart that fits. A chart
   builds row by row only where it is a chart of two years' dots (the chart kit's `dumbbell` form); for any other form,
   take `builds` out of the chart views.
5. **Check it**: `check-dimensions.py` reads the caption files' timing, lines and pace and that both files of a pair
   agree, that each overlay stands on a clear ground and that each clean frame is the size of its captioned frame;
   `export_checks.py` reads every frame and every safe-area twin on its pixels.

## A tagged document

For chapter 23's LinkedIn document post: six pages at 1,080 by 1,350 px written as one tagged PDF (headings, figures with
their alts, a table, the language and title set), checked by `tools/pdf_tags.py`. The renderer is `renderers/document.mjs`.

**Not yet a command for a new document.** `document.mjs` reads its words only from chapter 23's A43 entry, so a content
file of type `document` under another id faults on its words before it draws. To read any PDF's tags, run the report (it
never changes the file):

```sh
python3 -I work/build/app-kit/tools/pdf_tags.py FILE.pdf
```

It takes the title to check from the file's entry in the exports manifest beside it (or one you give, or `--manifest`),
and lists every fault under `faults`.

## A research brief

For chapter 24's report on US Letter: a brief of 4, 8, 12, 16, 20 or 24 pages (Rule 24.12), drawn page by page on the
report's page system, with each page's proof PNG at 1,632 by 2,112 px, a tagged reading PDF and a press PDF. The renderer
is `renderers/report-page.mjs`, the same one that draws Research brief 01 (A44); it reads a brief of your own from your
content file and your folder, and never from the guide's folders.

1. **The starter.** Copy `specs/a44-research-brief-01.json` into a folder of your own as, for example,
   `a90-research-brief-02.json`, with an id from A90 to A99, `"guide": false` and your own `export_name`. Take out its
   `parts` (the guide's rule-plate crops). Its `pages` list is your running order, one entry a page:
   `{ "n": 3, "template": "evidence", "chart": "s190", "data_part": "budget" }`. The templates are chapter 24's: `cover`,
   `contents`, `summary`, `opener`, `narrative`, `case-study`, `reading-key`, `system-map`, `evidence`, `comparison`,
   `timeline`, `action`, `ask`, `follow-through`, `sources`, `about`, `back-cover`.
2. **The words.** Print Research brief 01's to see their shape:
   `python3 -I work/build/scripts/phase-4/phase4_ch24_build.py --page-words A44`. Put yours under `"words"` in your content
   file, in the same shape:
   - `series`: the series' name, `date` (the cover's, unless the cover page's words give their own `date`), `pdf_title`
     (the reading PDF's title), `foot_line` (the running foot), and the read-aloud names; copy `locked` as it is.
   - `order`: one entry a page, `{ "n", "slug", "template", "side", "tone", "act" }`, `tone` `light`, `dark` or
     `prussian`, `act` 0 for a page in no part. Required: the build stops without it.
   - `pages`: each page's slots by the keys Research brief 01's pages use (`number`, `slug`, `name`, `alt`, `kicker`,
     `label`, `headline` as a list of lines, and the rest), `report`, `reader`, `view_alts` (`{}` will do) and
     `hyphenation` (your break list, or `{}`).
3. **The data.** Put your data file and its `.meta.json` sidecar in your folder and name the file: `"data":
   "illustrative-research-brief-02.csv"`. Its columns are Research brief 01's (`id`, `part`, `key`, `name`, `value`,
   `figure`, `caption`, ...). Give each page that prints figures its `data_part`, the part its rows carry; a figure is held
   when a row of that part carries it as its `value` or its `figure`. A key-findings page (`summary`) reads every row.
4. **The chart.** Copy a chart kit spec into your folder under an id of your own (S190 and up), name your dataset in it
   as the chart kit's README says, and name it on its page (`"chart": "s190"`). The renderer reads the spec and its
   dataset from your folder before the chart kit's own.
5. **The run.** `node work/build/app-kit/oa-app.mjs build A90 --spec-dir MY-FOLDER --out MY-OUT --exports MY-EXPORTS
   --no-plates`. The proofs, `<date>_<export_name>-Reading-Letter.pdf` and `-Press-PDFX4.pdf` reach `MY-EXPORTS` with a
   manifest only when the build holds no fault; until then they wait in `MY-OUT/a90/staged-exports`.
6. **The checks.** The build stops on: a block off its baseline by more than 0.1 pt; text that meets other text or a
   drawing, or reaches the foot; a word under 10 pt; a printed figure your data file does not hold; a stand-in `⟦key⟧`;
   Rule 05.1 as DR-409 reads it for print (the cover inside the three limits on its own, one dark page a part, no page past
   5 percent red, the pages together at 60 to 85 percent Newsprint). It prints every page's, spread's and part's shares as
   facts. Then `python3 -I work/build/app-kit/check-dimensions.py --exports MY-EXPORTS` and, on the reading PDF,
   `/opt/verapdf/verapdf --flavour ua1 FILE.pdf`.

A brief with no opener (four or eight pages) has no parts, so its running foot prints `series.foot_line` on every page.
Every person, place, figure and date you invent carries "Illustrative" at its page's kicker (`label`), and its chart
"Illustrative data" (`chart_label`), as Research brief 01 does.

**What the run needs.** Chromium through Playwright; Ghostscript for the press PDF; veraPDF installed at `/opt/verapdf`
for the PDF/UA-1 check; the GRACoL 2013 uncoated profile in `color/` (in the repository); and, for a chart drawn from the
atlas, the atlas extract `work/extract/atlas-v7-data.json`, which sits outside `work/build`.

## A print piece

For chapter 25's printed pieces: a one-page explainer on US Letter, printed both sides (P01, as A45), a letterhead (P02,
as A46), an event poster at 24 by 36 in (P06, as A48) or a table tent (P07, as A49). Each face gets its proof PNG at twice
size, a tagged reading PDF and a press PDF with 9 pt of bleed. The renderer is `renderers/print-piece.mjs`, the one that
draws A45, A46, A48 and A49; it reads a piece of your own from your content file and your folder.

1. **The starter.** Copy the guide's content file for the piece into a folder of your own, for example
   `specs/a45-explainer.json` as `a91-explainer-library-hours.json`, with an id from A90 to A99, `"guide": false` and your
   own `export_name`, `plate_head` and `plate_line`. Keep `piece`, `faces` and `platform` as they are, and `line_check`
   (`"fault"` stops the build on a widow, a line under 60 percent of its measure or two hyphenated lines in a row).
   A poster (P06) takes one more field, `form`: `"no-photograph"` draws the printed form, the headline at 272 pt with no
   photograph, as A48 prints; leave it out for the photograph form, whose placeholder names the shot to commission at
   poster size (Rule 16.8). Your poster draws its one form; the guide's A48 also draws the photograph form for Rule
   25.7's plate, which no export carries.
   `spec_source`: write your own, where your words, figures and charts come from; the kit prints it nowhere.
   `words_generator`: leave it out. The guide's own pieces read their words from chapter 25's generator; a content file
   from A90 to A99 that carries `words` is read from its own file, and the renderer reads no generator for it.
2. **The words.** Print the guide's piece's words to see their shape:
   `python3 -I work/build/scripts/phase-4/phase4_ch25_build.py --page-words A45` (or A46, A48, A49). Put the whole printed
   object under `"words"` in your content file, and change its key from `"A45"` to your id (the renderer also reads it
   under the guide's id, if that is its only key). Then write every value as your own. For the explainer: `front` (the
   masthead word and its read-aloud name, `kicker`, `headline` on one line, `standfirst`, three `blocks`, each ending by
   its tenth line, `pointer`, `tracker`, `your_move`, `foot`, `alt`), `back` (`kicker`, `evidence_label`, `grade_line`,
   `chart_title`, `chart_alt`, `measure_line`, a `reading_guide` of three lines at most, `bars` with each bar's label,
   `notes` written as "Label: what it means." for each bar in the bars' order, so the back sets them as its two-column
   glossary, `louisiana_note`, the note that follows the definitions whatever it is about, `source_line`, `alt`), `title`
   (the PDFs' title), `switch`, `legend`, `legends` (one line for each face) and `hyphenation` (`{}` will do). Leave out
   `grid`: your explainer draws its two faces, and the grid view is the guide's.
3. **The charts.** The explainer names two: `chart_front` (a step tracker, as S107) and `chart_back` (a ranked bar, as
   S106). Copy a chart kit spec into your folder under an id of your own (S190 and up), point its `dataset` at your data
   file, and put the data file and its `.meta.json` sidecar beside it, as the chart kit's README says. The renderer reads
   the spec and its dataset from your folder before the chart kit's own.
4. **The run.** `node work/build/app-kit/oa-app.mjs build A91 --spec-dir MY-FOLDER --out MY-OUT --exports MY-EXPORTS
   --no-plates`. The proofs, `<date>_<export_name>-Reading-Letter.pdf` and `-Press-PDFX4.pdf` reach `MY-EXPORTS` with a
   manifest only when the build holds no fault; until then they wait in `MY-OUT/a91/staged-exports`.
5. **The checks.** The build stops on: a block off its baseline by more than 0.1 pt; text that meets other text, a
   drawing, a mark or a card, or reaches the foot zone; a block past its last line (the explainer's blocks by 379.5 pt);
   the line check above; a stand-in `⟦key⟧`; a second dark panel or red past 5 percent (Rule 05.1 in print, DR-416);
   veraPDF's PDF/UA-1 on the reading PDF; the press PDF's preflight. Then
   `python3 -I work/build/app-kit/check-dimensions.py --exports MY-EXPORTS` and
   `python3 -I work/build/app-kit/tools/export_checks.py MY-OUT MY-EXPORTS`.

Every person, place, figure and date you invent carries "Illustrative": the one label on each face's kicker line (a run
list, `[{"text": "Explainer · Town services", "label": "Illustrative"}]`), as Rule 13.8 and DR-360 set for a page; in a
piece that mixes record and invention, each invented item keeps its own label, as A45's bill and tracker do.

## A slide

For chapter 25's slides at 1,920 by 1,080 px: a cover (P03), a content slide (P04) and a data slide with a chart (P05), as
A47 draws them, in any number and order. Each slide gets its PNG; the deck gets a `.pptx` with live text and speaker notes
(LibreOffice renders it in the build as the proof that it opens) and a tagged PDF of each slide followed by its notes
page. The renderer is `renderers/slide-deck.mjs`.

1. **The starter.** Copy `specs/a47-slides.json` into your folder as, for example, `a92-slide-library-hours.json`, with
   an id from A90 to A99, `"guide": false` and your own `export_name`, `plate_head` and `plate_line`. Add `"slides"`, the
   kinds in order: `["content"]` for one content slide, `["cover", "content", "data"]` for A47's three. `spec_source` and
   `words_generator` as for a print piece (your own; leave it out). `"chart"` names the data slide's chart; a deck with
   no data slide needs none.
2. **The words.** `python3 -I work/build/scripts/phase-4/phase4_ch25_build.py --page-words A47` prints A47's; put the
   object under `"words"` with your id as its key. `deck` (`title`, `switch`), `title`, `switch`, and `slides`: one entry
   for each kind in your `"slides"`, in the same order, in the shape of A47's entry of that kind: a content slide's
   `section_label` (a run list, to carry the slide's one Illustrative label), `section_number`, `title` as a list of
   lines, `body`, `source_line` (one line, 60 characters at most), `foot`, `alt`, `legends` (keyed by the kind),
   `speaker_notes` and `name`; a data slide's adds `evidence_label`, `grade_line`, `measure_line` (one line, 90 characters
   at most: the build fails a second line), `chart_alt`; a cover's `wordmark_read_aloud`, `kicker`, `title`, `tagline`,
   `audience`.
3. **The chart.** A data slide's chart: your spec in your folder (S192), as for a print piece; its table goes on the
   slide's notes page.
4. **The run.** `node work/build/app-kit/oa-app.mjs build A92 --spec-dir MY-FOLDER --out MY-OUT --exports MY-EXPORTS
   --no-plates`: the slides' PNGs, `<date>_<export_name>.pptx` and `.pdf`.
5. **The checks.** The build stops on a word outside the slide grid's margins, under 28 px or a stand-in; a data slide's
   measure line or evidence line on a second line; a chart past 984 px; a .pptx python-pptx or LibreOffice cannot read; a
   slide PDF with fewer than two pages a slide or failing veraPDF's PDF/UA-1. Then `check-dimensions.py --exports
   MY-EXPORTS` and `export_checks.py MY-OUT MY-EXPORTS`, as for a print piece.

A worked example of each, built with both checks and veraPDF (chat 15c): `work/handoffs/phase-4/chat-15c-producer-route/`.

## The checks

```sh
python3 -I work/build/app-kit/check-dimensions.py [--exports FOLDER] [--json REPORT.json]
python3 -I work/build/app-kit/check-dimensions.py --self-test
python3 -I work/build/app-kit/tools/export_checks.py OUT EXPORTS [--json REPORT.json]
python3 -I work/build/app-kit/tools/pdf_tags.py FILE.pdf ["Document title"] [--manifest MANIFEST.json]
```

- **`check-dimensions.py`** reads the newest manifest in the exports folder and checks each file against its row: exact,
  minimum or maximum size, the ratio a `min` row names, bytes, formats, a PDF's page boxes and tags, a caption file's cues
  and pace, a video overlay's clear ground, a calendar file's form.
  Each line ends with the row's status and basis; the last lines count the passes and say how many stand on a size the
  platform states. A fault a decision has set aside prints "PASS with waiver" and the decision (today one: A23's wordmark,
  D4-717).
- **`tools/export_checks.py`** reads each view the kit captured (OUT's `facts.json` files) on its export's pixels: words in
  the live box, the floor, contrast measured on the file, one working red, Newsprint between 60 and 85 percent on a light
  card, the feed test on a card's sign-off, a card's short source line in three lines or fewer, each video frame's
  safe-area twin and the email's full captures. An application the kit faulted fails here too, and its views are not read.
- **`tools/pdf_tags.py`** without `--write` reports and never writes; `--write` is the PDF's last step in the build.
- **The alt check**, inside every build, reads whole runs. The pieces a line draws side by side in one style join into
  one run first, and the alt carries the run only when it holds all of it as the line draws it, so "03 The" fails when
  "bill" stands elsewhere in the alt. It runs on every application (DR-435). `OA_ALT_WHOLE_RUN=0` turns it off for one
  build, only to compare a result against the old reading.

## When a check fails

- **`its words were written for A43 in ..., which writes none for A92`** or **`its content file holds no words`**: your
  content file has no words of its own. Put them in the content file (the video's `words`; the card's keys).
- **`its words are A38's, written for s04; this content file draws s13`**: a copy of a guide content file kept the guide's
  id. Give it your own id from A90 to A99, and its own words.
- **`no social application`** or **`no words for ...`**: that type draws only the guide's own applications today (see "A
  chart still for a post", "A photo carousel" and "A tagged document").
- **`its short source line sets in 4 lines at 1080 px; Rule 23.2 asks three or fewer`**: shorten the line; keep the
  publisher, the record, the period and the one qualification that matters.
- **`its short source line's phrase "..." is not a run of s02's whole source line`**: copy each phrase word for word from
  the chart's source line.
- **`... leaves the words' safe area`** (video) or **`outside the live box`** (card): the words or the chart run past the
  box a platform covers. Shorten the words, or draw the chart narrower.
- **`cue N runs 21.3 characters a second, over 20`**: lengthen the cue's time or split its words.
- **`cue N holds 5 spoken words for 1.10 s, under the 1.5 s that 0.3 s a word asks`**: give the cue more time, or move
  words to the cue beside it. A numeral counts as the words a voice says.
- **`script runs 198 spoken words in 69 s, 172.2 words a minute, over 160`**: trim the script, or let the video run longer.
- **`cues run to 71 s, past the 69 s the video holds to`** or **`script holds 185 spoken words, over the 183 the video
  holds to`**: the content file's `pace` sets a length (`seconds`) and a word count (`spoken_words`) for this video. Trim
  the script, or change the two figures together where a longer cut is approved.
- **`the vertical cut's cue N line "..." draws 665.83 px wide at 47 px, over the 660 px a caption line holds`**: break the
  line sooner. A line of 26 characters can still run wide where its letters are wide.
- **`the wide cut's cue list and the upright cut's do not hold the same words in the same order`**: one video takes one
  script; mend the list that strays.
- **`it wrote X into its exports, and no manifest entry names it`**: a renderer wrote a file the manifest does not list.
  Tell the engineer; a file no entry names never reaches the exports folder.
- **`the ratio is ...; the row wants 21:4`**: the export's shape is not the row's. Change the size, or, where a decision
  keeps the shape, ask for a named waiver.

## The guide's own run orders

For the engineers. Each chapter's applications are drawn by one command, under the studio's build lock, between two runs
of the chapter's generator (it records each plate's hash):

| Chapter | The kit's command |
|---|---|
| 16 | `oa-app.mjs build A21` |
| 20 | `oa-app.mjs build A04 A05 A06 A07 A08 A09 A10` |
| 21 | `oa-app.mjs build A11 A12 A13 A14 A15 A16 A17 A18 A19 A20` |
| 22 | `oa-app.mjs build A22 A23 A25 A26 A27 A28 A29` |
| 23 | `python3 -I work/build/scripts/apply/apply2_dv_s95_placed.py work/build/chart-kit/specs/s95.json $TMPDIR/oa-chart-s95-placed/s95.json`, then `oa-chart.mjs build $TMPDIR/oa-chart-s95-placed/s95.json --grounds newsprint --no-sweep --out $TMPDIR/oa-chart-s95` (A34 copies its PNGs, the chart kit's own drawing of S95's card as the kit places it, its title one step smaller on the portrait; clear `$TMPDIR/oa-chart-s95/s95/` first), then `oa-app.mjs build A30 A31 A32 A33 A34 A35 A36 A37` and `oa-app.mjs build A38 A39 A40 A41 A43` |
| 24 | `oa-app.mjs build A44 A03` (the generator `phase4_ch24_build.py` before and after) |
| 25 | `oa-app.mjs build A45 A46 A47 A48 A49` (the generator `phase4_ch25_build.py` before and after) |

Chapters 16, 20 and 21 are approved: after any change to a shared file (`oa-app.mjs`, `lib.mjs`, a renderer they load),
their run orders must leave every export byte for byte the same.

## The kit's rotation log

For the editors. The kit's pieces are the first things a stranger sees, so the kit counts as one unit under Rule 01.9,
and this is its log, with the six fields Rule 01.12 names: the example, its atlas domain, its state, its region, its
level of government, and the coalition behind any reform shown. Written December 10, 2026 by the research lead (Apply 1,
finding FE11-16) from the 47 content files in `specs/` and the plates the kit drew from them.

**Keep it current.** When a piece is added or swapped, write its row first, count again, and pick the next example by
the count. Before a kit ships, the log is filled and counted, the coalition column included.

**How to read it.** A piece that carries several examples of its own has one row for each. A piece that shows only the
identity has a row that says so. Regions are the Census Bureau's four: Northeast, Midwest, South and West. "No reform
shown" and "Invented" are used as chapter 01's own log uses them.

**Where each field comes from.**

- **Domain.** For an example drawn as a chart, the `domain` in the chart's own spec, named here by the chart's id. For
  the atlas's four views, the rotation set in decision D4-164. For Loop R18, the atlas's records for its two variables.
  For the studio sample A01, the research lead's reading.
- **State and region.** The `states` in each chart's spec and the words on each piece. The regions are the research
  lead's reading of those states.
- **Level of government.** The research lead's reading of each piece's words.
- **Coalition.** For H.R. 7008 and S. 146, the bills' records on Congress.gov, read December 10, 2026. Every cell that
  says "Our reading" is the research lead's own and was not checked against a record; replace it when a record is read.

| Piece | Example | Atlas domain | State | Region | Level of government | Coalition behind any reform shown |
|---|---|---|---|---|---|---|
| A01, studio sample, Instagram portrait post | The Freedom of Information Act's 20 working days | News, records and public information | None named | National | Federal | No reform shown |
| A02, studio sample, article page | What a special district does (chart S86) | Congress, agencies and public services | 50 states, none named | Every region | Special districts, counted nationally | No reform shown |
| A03, Research brief 01, page 3 | Page 3 of A44; counts with A44 | Congress, agencies and public services | An unnamed town (invented) | None, invented | Town | Invented |
| A04, masthead and menu | Drawn on A07's article on special districts; no example of its own | Congress, agencies and public services | 50 states, none named | Every region | Special districts, counted nationally | No reform shown |
| A05, footer | Drawn on A07's article on special districts; no example of its own | Congress, agencies and public services | 50 states, none named | Every region | Special districts, counted nationally | No reform shown |
| A06, home page, Explain card | What a special district does | Congress, agencies and public services | 50 states, none named | Every region | Special districts, counted nationally | No reform shown |
| A06, home page, Track card | The tracker for H.R. 7008, a bill on members' stock purchases and photo ID to vote | Congress, agencies and public services (chart S61's domain) | None named | National | Federal | A Republican sponsor, and 91 of 93 cosponsors are Republicans; the House passed it 232 to 198 |
| A06, home page, Connect card | Who sets your electric bill (the atlas's everyday answer, chart S68) | Competition and market power | None named | National | State commissions and local boards | No reform shown |
| A06, home page, Act card | Comment on the FDA's proposed rule on NAC | Checks on power and equal justice (chart S66's domain) | None named | National | Federal agency | No reform shown. A proposed agency rule; the page says two citizen petitions asked for it |
| A06, home page, atlas block | The atlas's 16 everyday answers and its claims by grade (chart S10) | All ten domains | None named | National | No one level | No reform shown |
| A07, article page | What a special district does (chart S86) | Congress, agencies and public services | 50 states, none named | Every region | Special districts, counted nationally | No reform shown |
| A08, Act page | How to comment on the FDA's proposed rule on NAC (chart S66) | Checks on power and equal justice | None named | National | Federal agency | No reform shown. A proposed agency rule; the page says two citizen petitions asked for it |
| A09, share preview | The share image of A07's article on special districts | Congress, agencies and public services | 50 states, none named | Every region | Special districts, counted nationally | No reform shown |
| A10, favicon set | No example: the identity alone | None | None | None | None | No reform shown |
| A11, atlas home | The everyday answer "Why can the same care produce different bills?" | Housing, health care and getting ahead | None named | National | Private contracts under federal and state rules | No reform shown |
| A12, reform page | Reform R-23, a minimum wage that rises with an index | Work, pay and bargaining power | None named | National | State, with city, ballot and federal routes | Our reading: labor unions and worker groups, with Democratic sponsors in most legislatures |
| A13, the Register, sheet D04 | Domain D04's sheet, with Reform R-35, term limits for legislators, shown as a rejected option | Congress, agencies and public services | None named | National | Federal and state legislatures | Shown as rejected. Our reading, after the studio's balance review of chapter 21: a reform the right favors more |
| A14, loop page | Loop R18, weakened watchdogs, with Reform R-11, a Federal Election Commission able to act | Checks on power and equal justice | None named | National | Federal | Our reading: campaign finance and oversight groups, with more Democratic than Republican sponsors |
| A15, loop index | The atlas's loops as one list | All ten domains | None named | National | No one level | No reform shown |
| A16, How to read | The atlas's own signs and words | All ten domains | None named | National | No one level | No reform shown |
| A17, atlas home, every variable | A11's example with every variable shown | Housing, health care and getting ahead | None named | National | Private contracts under federal and state rules | No reform shown |
| A18, the Register, sheet D10 | Domain D10's sheet | Taking part, trust and shared norms | None named | National | No one level | No reform shown |
| A19, loop page, step 2 | A14's example on its second step | Checks on power and equal justice | None named | National | Federal | As A14 |
| A20, atlas home, a claim open | A11's example with one claim's record open | Housing, health care and getting ahead | None named | National | Private contracts under federal and state rules | No reform shown |
| A21, video frames on chart S04 | Reported voting by age group, 2020 and 2024 (chart S04) | Taking part, trust and shared norms | None named | National | Federal elections | No reform shown |
| A22, avatar and Substack logo | No example: the identity alone | None | None | None | None | No reform shown |
| A23, Substack wordmark | No example: the identity alone | None | None | None | None | No reform shown |
| A25, Substack email banner | No example: the identity alone | None | None | None | None | No reform shown |
| A26, Substack post | Civic groups with paid staff, 1998 to 2023 (chart S28) | Taking part, trust and shared norms | None named | National | None: civic groups | No reform shown |
| A27, Substack share image | The share image of A26's post | Taking part, trust and shared norms | None named | National | None: civic groups | No reform shown |
| A28, Substack welcome page and emails | No example: the reader promise and the four pillars | None | None | None | None | No reform shown |
| A29, working email, lead story | Newspaper publishers' staff, 1998 to 2023 (chart S29) | News, records and public information | None named | National | None: an industry | No reform shown |
| A29, working email, last story and step | Comment on the FDA's proposed rule on NAC | Checks on power and equal justice | None named | National | Federal agency | No reform shown. A proposed agency rule; the email says two citizen petitions asked for it |
| A30, X header and profile | No example: the tagline and the identity | None | None | None | None | No reform shown |
| A31, Threads profile, with one post | A33's minimum wage card (chart S84) | Work, pay and bargaining power | 50 states and DC, none named | Every region | State | No reform shown |
| A32, Instagram profile and grid | Four posts shown again: A35's first slide, A34's card, and A33's laws and minimum wage cards | News, records and public information; Checks on power and equal justice; Congress, agencies and public services; Work, pay and bargaining power | As those four rows | As those four rows | Federal; State; Federal; State | As those four rows |
| A33, one-figure card on X | Laws passed by each Congress, 2005 to 2024 (chart S17) | Congress, agencies and public services | None named | National | Federal | No reform shown |
| A33, one-figure card on Threads | States with a minimum wage above the federal $7.25 (chart S84) | Work, pay and bargaining power | 50 states and DC, none named | Every region | State | No reform shown |
| A33, one-figure card on LinkedIn | Where 2024 House campaigns' money came from (chart S76) | Money, lobbying and influence | None named | National | Federal | No reform shown |
| A34, chart card on Instagram | State imprisonment rates at the end of 2023 (chart S95) | Checks on power and equal justice | 50 states; names Massachusetts and Mississippi | Every region; names the Northeast and the South | State | No reform shown |
| A35, six slides and X's four squares | S. 146, titled the TAKE IT DOWN Act, from bill to law (chart S62) | News, records and public information | None named | National | Federal | Both parties: the Senate passed it by unanimous consent and the House 409 to 2 |
| A36, Instagram story | A34's example (chart S95) | Checks on power and equal justice | 50 states; names Massachusetts and Mississippi | Every region; names the Northeast and the South | State | No reform shown |
| A37, link cards | Applications to start a business, 2019 to 2025 (chart S24) | Competition and market power | 50 states and DC; names Wyoming | Every region; names the West | None: businesses, counted by state | No reform shown |
| A38, video frames | A21's example (chart S04) | Taking part, trust and shared norms | None named | National | Federal elections | No reform shown |
| A39, YouTube channel, thumbnail and cover | A21's example, as the question "Which age groups reported voting in 2024?" | Taking part, trust and shared norms | None named | National | Federal elections | No reform shown |
| A40, TikTok photo post | Homeownership for householders under 35, 2015 and 2025 (chart S20) | Housing, health care and getting ahead | None named | National | None: households | No reform shown |
| A40, TikTok profile grid | Two posts shown again: A38's cover and this post's first photo | Taking part, trust and shared norms; Housing, health care and getting ahead | None named | National | Federal elections; None: households | No reform shown |
| A41, LinkedIn covers and pages | No example: the tagline and the identity | None | None | None | None | No reform shown |
| A43, LinkedIn document | Household income by fifth, 2025 (chart S18) | Taxes, wealth and economic security | None named | National | None: households | No reform shown |
| A44, Research brief 01 | One town's public service and the office that sets its hours (Illustrative; charts S100 to S110) | Congress, agencies and public services | An unnamed town (invented) | None, invented | Town | Invented |
| A45, one-page explainer | Open primaries in Massachusetts and the hearing on H.99011, an Illustrative bill (charts S106 and S107) | Elections and representation | Massachusetts; the back counts 50 states and names New Mexico and Louisiana | Northeast; the back names the West and the South | State | The bill is invented. For the reform, our reading: election reform groups and voters enrolled in no party, with party organizations on both sides often against |
| A46, letterhead | The letter to the committee's chair for A45's hearing; one event with A45 | Elections and representation | Massachusetts | Northeast | State | As A45 |
| A47, slides, cover and content slide | The deck for A45's hearing; one event with A45 | Elections and representation | Massachusetts | Northeast | State | As A45 |
| A47, slides, data slide | A21's example (chart S04) | Taking part, trust and shared norms | None named | National | Federal elections | No reform shown |
| A48, event poster | A workshop on testifying for the first time, at Wrenfield Public Library (Illustrative); one event with A45 by the studio's notes | Elections and representation | Wrenfield (invented), which the studio's notes set in Massachusetts | None, invented | A state hearing, taught at a town library | Invented |
| A49, table tent | The sign-in for A48's workshop; one event with A45 | Elections and representation | Wrenfield (invented) | None, invented | A state hearing, taught at a town library | Invented |

### The count, December 10, 2026

The kit holds 24 examples. A chart or a record used on several pieces counts once, and the pieces made for one event,
the explainer, the letter, the slides, the poster and the tent, count as one (Rule 01.9). One of the 24, the atlas
shown as a whole, sits in all ten domains, so 23 are counted by domain.

| Atlas domain | Examples | Which |
|---|---|---|
| Congress, agencies and public services | 5 of 23 | Special districts; the H.R. 7008 tracker; the Register's sheet D04; laws by Congress; Research brief 01 |
| News, records and public information | 3 of 23 | The records law's 20 days; newspaper publishers' staff; S. 146 from bill to law |
| Checks on power and equal justice | 3 of 23 | The FDA's proposed rule; Loop R18; state imprisonment rates |
| Taking part, trust and shared norms | 3 of 23 | The Register's sheet D10; reported voting by age; civic groups with paid staff |
| Competition and market power | 2 of 23 | Who sets your electric bill; applications to start a business |
| Work, pay and bargaining power | 2 of 23 | Reform R-23; states above the federal minimum wage |
| Housing, health care and getting ahead | 2 of 23 | The medical bills answer; homeownership under 35 |
| Elections and representation | 1 of 23 | Open primaries in Massachusetts |
| Money, lobbying and influence | 1 of 23 | House campaigns' money |
| Taxes, wealth and economic security | 1 of 23 | Household income by fifth |

One in four of 23 is 5.75, so no domain may supply six, and the largest supplies five. One in five of 23 is 4.6, and
the state named most, Massachusetts, appears in two examples. Mississippi, Wyoming, New Mexico and Louisiana appear in
one each. The kit meets Rule 01.9 today.

What the count shows an editor who picks the next piece:

- Both examples in Work, pay and bargaining power are the minimum wage: the one reform with a page of its own, and one
  of chapter 23's nine examples.
- No Midwest state is named, and no real county, city or school district carries an example. The two local examples
  are a national count of special districts and an invented town.
- Six examples show a bill or a reform. Two rest on the record: H.R. 7008, with a Republican sponsor, and S. 146, which
  both parties passed. Four rest on our reading and are not yet checked: the indexed minimum wage, the Federal Election
  Commission, term limits shown as a rejected option, and open primaries behind an invented bill.
- Elections and representation, Money, lobbying and influence, and Taxes, wealth and economic security hold one
  example each.
