# Apply 2: Engineer S notes (social and email)

Oath & Action Brand Guide, Edition 06. December 10, 2026. Written by ES, Engineer S, for the main session and the other owners of Apply 2.

Started 15:49 UTC. Paths that start with `work/` are relative to the project folder. Scratch is `S/a2/ES/`.

## Status

- 15:49 UTC: started. Reading the brief, the findings and the kit's run orders.
- 16:41 UTC: `lib.mjs` and `kit-frame.mjs` hold FE13-17's three parts and the data lead's contract C2 (the placed card). Both parse. Not yet proved by a kit build, so neither is marked stable yet; the marks follow below with their time.
- 16:41 UTC: the editor's words S1 to S48 are typed into `phase4_ch23_build.py` (46 replaces; `--page-words all` runs). The renderers follow. The file stays mine until the kit has drawn chapter 23 with it.
- 16:41 UTC: **for ED, the contract for DR-379's two recipes is under "Contracts" (ES-C1 and ES-C2).** The code follows it; I say here when it is built.

## Contracts

**ES-C0. For EM: the graphics-safe line inside its box (FE13-17, register row A1-EC-1).** `lib.overlay()` now takes `inside: true` on an edge or solid box layer and draws the line inside the box, the stroke's outer side on the box's own edge. `kit-frame.mjs`'s `key_layers()` leaves such a layer's box where it is (every other line still sits just outside its box, CD12b-S2). No layer says `inside` yet, so no overlay moves until one does. The layer that needs it is yours: `L('title_safe', z.title_safe, 'edge')` in `video-frame.mjs` (line 974 at f2c641cf) becomes `{ ...L('title_safe', z.title_safe, 'edge'), inside: true }`. L8 ends at y 52 and the box starts at y 54, so the line then stands from y 54 down and clears L8 by 2 px at true size. It moves the line by its own width in A38's landscape frames and in their safe-area exports; list those under your moved exports with FE13-17.

**ES-C1. For ED and a producer: a photo carousel from a content file (DR-379).** Type `social` with `"carousel": true`, an id from A90 to A99 and `"guide": false`. Keys: `chart` (the chart kit id), `chart_px` (the chart's width on the 387 px layout, 236 unless the chart needs more, 301 at most), `export_date`, `export_name` (with `{n}` where the photo's number goes, as `TikTok-Photo-{n}-Of-5-Child-Poverty-1080x1920`), `spec_source`, and `words`:
- `headline` (photo 1's short headline, three lines or fewer at 110 px);
- `chart_measure` (photo 2's line beside the evidence word) and `record_chart` (photo 2's record line);
- `heads`: `{"photo-3": "...", "photo-4": "..."}` and `notes`: two strings, photo 3's and photo 4's words;
- `step_head` (photo 5's headline, the step with its date) and `step` (how to take it);
- `source_short` (photo 5's source line, six lines or fewer; each phrase a run of the chart's whole source line, which the kit checks);
- `record` (the record line under photos 1, 3 and 4; each phrase a run of the chart's source line);
- `place` (`"{n} of {total}"`), and `alt_short`: `{"photo-1": "...", ...}`.
Photo 1 prints the chart's own evidence line and title under the headline, and photo 2 the chart kit's own drawing; neither is typed. Command: `node work/build/app-kit/oa-app.mjs build A90 --spec-dir MY-FOLDER --exports MY-EXPORTS --no-plates --out MY-OUT`. It writes five WebP files, `<date>_<export_name>.webp` with the number in place of `{n}`, and a manifest whose entries hold each photo's words in order, for the description (Rule 23.20). Checks: `check-dimensions.py --exports MY-EXPORTS` and `tools/export_checks.py MY-OUT MY-EXPORTS`.

**ES-C2. For ED and a producer: a chart still from a content file (DR-379).** Type `substack` with `"app": "still"`, an id from A90 to A99 and `"guide": false`. Keys: `chart`, `export_date`, `export_name` (as `Substack-Post-Chart-Child-Poverty`; the kit adds the size), `spec_source`, and `ground` (`newsprint`, the default, or `charcoal`). No words: the still is the chart kit's own drawing at its 327 px phone form with the kit's own source block under it. The same command. It writes one PNG 1,456 px wide, `<date>_<export_name>-1456x<height>.png`. A phone form taller than wide is set whole on a square ground, so Substack shows all of it; the kit stops the still if its words would then read under 13 px in Substack's 358 px phone column (a form more than 358 px tall on the 327 px layout), and names the measure.

## Requests

(none yet)

## Routine calls

(none yet)

## Measures

(none yet)

## Moved exports

(none yet)

## Not made

| Code | Source | Where | What is wrong | Suggested fix | Why not made | Status |
|---|---|---|---|---|---|---|

## Tested

(none yet)

## Not tested

(none yet)
