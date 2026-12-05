# Chat 15c: the producer route for a print piece and a slide (PR-3's print and slide half, DR-418)

Written December 5, 2026 by chat 15c's engineer. The route a producer takes to make an explainer or a slide of their own
from the application kit, built once each and checked, so that chat 16's fresh simulated producer can rerun it from the
README alone (DR-418).

## What changed in the kit

- `work/build/app-kit/renderers/print-piece.mjs`: a content file with an id from A90 to A99 and a `words` key reads its own
  words (under its id, or under the guide piece's id when that is the only key) in place of chapter 25's generator,
  records no generator, and reads each chart id (`chart_front`, `chart_back`) from its own folder first. A producer's
  explainer draws its two faces only (the grid view is the guide's Rule 25.1 plate). The back's kicker takes a run list,
  as the front's does, so a producer's back carries its one Illustrative label (DR-360); a plain string draws as before.
- `work/build/app-kit/renderers/slide-deck.mjs`: the same for a deck, and a `slides` key that lists the slides' kinds in
  order (`cover`, `content`, `data`; A47's three when left out), so a deck may hold one slide. The slide PDF's manifest
  entry says `table` only where the deck holds a data slide, and `"figures": 0` where it draws no named picture.
- `work/build/app-kit/renderers/own-chart.mjs` (new): the chart kit's drawing of a spec in a producer's folder, its dataset
  read from there first (`own_chart_still`, `own_table`), for the two renderers.
- `work/build/app-kit/check-dimensions.py`: an entry that says `"figures": 0` is asked for no Figure (every Figure still
  needs its alt). `--self-test` passes.
- `work/build/app-kit/README.md`: "A print piece" and "A slide" beside "A research brief", and the `type` row names them.
  The one guess chat 15b's producer had to make is answered there: `words_generator` is left out (a content file from A90
  to A99 with `words` reads no generator), and `spec_source` is the producer's own note of where things came from (the kit
  prints it nowhere).

A45 to A49 draw byte for byte the same before and after this change alone: two scratch builds of `oa-app.mjs build A45 A46
A47 A48 A49` (both between 06:34 and 06:47 UTC) with chapter 25's words the same by SHA-256 (64702a5e...): 20 of 20 exports, all 28 HTML
pages the build writes (each face's export page, plate page and PDF page) and the 20 manifest entries (but `written`).

## The two worked examples (in this folder)

Every name, figure and date in them is invented, labeled as DR-360 sets: one "Illustrative" label on each face's or
slide's kicker line. The subject is DR-359's invented Wrenfield Public Library.

| File | What it is |
|---|---|
| `a91-explainer-library-hours.json` | A91, a one-page explainer (P01, front and back), copied from `specs/a45-explainer.json`, its words under `words.A91` in the shape `phase4_ch25_build.py --page-words A45` prints |
| `s191.json`, `illustrative-library-hours-actions.csv` and `.meta.json` | A91's front chart: a step tracker copied from S107, four steps, invented actions |
| `s190.json`, `illustrative-research-brief-02.csv` and `.meta.json` | A91's back chart: chat 15b's producer's ranked bar of the library's invented budget (`part` budget) |
| `a92-slide-library-hours.json` | A92, one content slide (P04, `"slides": ["content"]`), copied from `specs/a47-slides.json`, its words under `words.A92` |
| `20261205_Explainer-Library-Hours-Contact-Sheet.png` | A91's two proofs, front and back, at half size |
| `20261205_Slide-Library-Hours-Contact-Sheet.png` | A92's slide PNG beside LibreOffice's render of its `.pptx`, at half size |

## The run (finished by 06:47 UTC)

`node work/build/app-kit/oa-app.mjs build A91 A92 --spec-dir <this folder> --out <scratch>/out --exports <scratch>/exp
--no-plates`, under the build lock, in the engineer's scratch (`c15c/engineer/prod3/`):

- Exit 0. A91: front and back 0 faults (the line check, baselines, collisions, the foot zone, the stand-ins), its reading
  PDF 54,761 bytes, 2 pages, veraPDF PDF/UA-1 compliant, its press PDF 3,747,111 bytes, CID TrueType faces only, 0
  preflight faults. A92: the slide 0 faults, the `.pptx` 35,006 bytes (LibreOffice renders 1 slide in Inter Tight
  ExtraBold, Inter Bold and Inter Regular), the slide PDF 22,263 bytes, 2 pages (the slide and its notes), veraPDF
  PDF/UA-1 compliant.
- `python3 -I work/build/app-kit/check-dimensions.py --exports <scratch>/exp`: 7 of 7 exports pass.
- `python3 -I work/build/app-kit/tools/export_checks.py <scratch>/out <scratch>/exp`: 3 of 3 views pass.
- `/opt/verapdf/verapdf --flavour ua1` by hand on both reading files: `isCompliant="true"` each.

Two earlier runs found the kit's faults, both fixed before the run above: the explainer still drew the guide's grid view
and printed its nine style names as stand-ins; and the lone content slide's PDF failed `check-dimensions.py`, which
asked every slide PDF for a table and a Figure.

## What a producer meets that the kit does not answer

- The explainer's charts carry no "Illustrative data" chip: the explainer's front and back have no chart-label slot, so an
  invented chart is labeled only by the face's kicker label. Rule 13.8 and DR-360 ask "Illustrative data" on each chart.
  For the design director (a slot) and the editor (the words), if the explainer should carry it.
- `back.louisiana_note` names A45's own note; the README tells a producer it is the note after the definitions, whatever
  it is about. A plainer key would need the editor's and the design director's word and a change to A45's words.
- The footer's address keeps A45's "Illustrative" label, as A45 prints it; the producer copies the foot as it is.
