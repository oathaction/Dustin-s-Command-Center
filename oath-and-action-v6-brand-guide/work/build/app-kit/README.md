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
most 1,456 px wide, never taller than wide).

**Not yet a command for a new chart** (chat 14b, PR-M1 part 2, Not fixed). `renderers/substack.mjs` draws the guide's own
still, S28's in A26, by its id. The chart kit's own command draws a chart at a page width and writes it at 1x and 2x
(`node work/build/chart-kit/oa-chart.mjs build s05 --widths 359` draws the 327 px phone form, at 327 and 654 px wide), so
it cannot reach 1,456 px wide, and a chart whose phone form stacks its panels comes out taller than wide, which Substack
crops to a square. Until a still type exists, ask the engineer to draw the still; never scale the chart kit's PNG up.

## A photo carousel

For Rule 23.19: TikTok's photo post, five photos at 1,080 by 1,920 px, words at 36 px or more, "n of 5" on each.

**Not yet a command for a new chart** (chat 14b, PR-M1 part 2, Not fixed). `renderers/social.mjs` draws the guide's own
carousel, A40 on chart S20, by its id; a content file of type `social` with any other id stops ("no social application").
Until a carousel type exists, write the five photos' words, the title and the description from Rules 23.19 and 23.20, and
ask the engineer to draw them.

## Video frames, captions and a transcript

For Rules 23.11 to 23.14: the title frame, the host frames, the chart frames and the end frame, each in the landscape
(1,920 by 1,080) and vertical (1,080 by 1,920) shape, each with a twin that draws its safe areas; two caption files for each
shape (WebVTT and SubRip, from one cue list); and the transcript as an HTML page. The renderer is
`renderers/video-frame.mjs`.

1. **Copy the starter**, `specs/a38-video-frames.json`, into your own folder as `a91-<words>.json` (any free id). Set
   `id`, `guide` to `false`, `export_date`, `chart` and `charts` (`{"s04": [720, 408, 286]}`: the chart's id and the widths
   the views draw it at).
2. **Rename every file:** each view's `export_name` and `overlay_name`, and `captions.landscape.name`,
   `captions.vertical.name` and `transcript.name`.
3. **Write the words** under one key, `words`, with the keys chapter 23's A38 entry holds (print them with
   `python3 -I work/build/scripts/phase-4/phase4_ch23_build.py --page-words A38` to see each one filled):
   - `question`, the title frame's one question (Rule 16.10);
   - `cues`, the one cue list both shapes share: each cue `{"start", "end", "text", "frame"}` (`frame` is `title`,
     `host`, `chart` or `end`), `speaker` on the first cue and at each change of voice. Each line 34 characters or fewer
     for the vertical shape, and 20 characters a second or fewer;
   - `step` and `step_record`, the end frame's step with its date and the record that holds it (Rule 23.12);
   - `source_short`, the chart frame's short source line, each phrase a run of the chart's whole one;
   - `frames`, each view's `time`, `caption` and `alt`; `legend`, the overlay keys' words; `name_plate`; `placeholder`;
     `tagline` (the locked line exactly: "A country that answers to its people."); `transcript` (its title, date and
     finding, marked Illustrative where the script is); `switch`.
   Without `words`, the kit draws nothing under your id: A38's words belong to A38.
4. **Run it** as the card's step 4 runs, with your id. The chart frames fault where the chart's labels leave the safe
   area at the views' widths: change the widths in `charts` and in each chart view, or pick a chart that fits.
5. **Check it**: `check-dimensions.py` reads the caption files' timing and lines and that both files of a pair agree;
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
   A poster (P06) takes one more field, `form`: `"no-photograph"` draws the printed form, the headline at 288 pt with no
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
  minimum or maximum size, the ratio a `min` row names, bytes, formats, a PDF's page boxes and tags, a caption file's cues.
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
| 23 | `oa-chart.mjs build s95 --grounds newsprint --no-sweep --out $TMPDIR/oa-chart-s95` first (A34 copies its PNGs), then `oa-app.mjs build A30 A31 A32 A33 A34 A35 A36 A37` and `oa-app.mjs build A38 A39 A40 A41 A43` |
| 24 | `oa-app.mjs build A44 A03` (the generator `phase4_ch24_build.py` before and after) |
| 25 | `oa-app.mjs build A45 A46 A47 A48 A49` (the generator `phase4_ch25_build.py` before and after) |

Chapters 16, 20 and 21 are approved: after any change to a shared file (`oa-app.mjs`, `lib.mjs`, a renderer they load),
their run orders must leave every export byte for byte the same.
