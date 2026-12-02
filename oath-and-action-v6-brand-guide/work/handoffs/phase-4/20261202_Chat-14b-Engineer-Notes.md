# Chat 14b: the engineer's notes (the fix pass on chapters 22 and 23)

Written December 2, 2026 by the engineer of chat 14b's fix pass, from 23:57 UTC (`date -u`; December 1 at 23:56 UTC when I started reading). Brief: `work/handoffs/phase-4/20261201_Chat-14b-Fix-Brief.md`, section 3.1 under sections 2, 4 and 5. Scratch: `/tmp/claude-0/-home-user-Dustin-s-Command-Center/720e708c-26eb-5d5b-9f1c-9889b1d2f4f0/scratchpad/c14b/engineer/`.

## Where I am

00:10 UTC. Items 1 to 7 written in a scratch copy of the kit (`c14b/engineer/root/`, its `work/build/app-kit` a copy, every other folder a link to the repository, its exports a copy), with the editor's "Words for" 1 to 5 (read 00:08 UTC). Nothing written into the repository's kit yet. Next: scratch builds and proofs as the browser gate allows (it has read WAIT since about 00:09 UTC), then one write into the repository and the run orders under the lock. Item 8 stops: it can be made only in `app_plates.py` (Not fixed).

## The review's items for me (addenda 1 to 3, read 00:18 UTC)

Queued for after items 1 to 8, unless done with them (each moves to "Done" or "Not fixed" when made):
- Addendum 1: CE3 with ST-3 (Illustrative under the transcript's title, a `NOTE` block in each WebVTT file, the manifest's note on the five caption and transcript files; the words the editor's); RP1 with AL14-7 (the transcript's step line: done by item 2's key); CE2 with CD-M7 (A40's word list from the renderer); the rebuilds the editor's new words need (A32, A33, A38, A39, A40).
- Addendum 2: CD-M1 (A28's standard-ground label into the legend, the crop ending at a paragraph), CD-M2 (`sb-sizes` at 640 px cuts the landscape crop), CD-M3 (`settle()`'s crop through the hinge divider's B), CD-M6 with BB14-2 (A40 photo 2's record line), CD-S1 (measure notes into legends), CD-S4 (docket numbers kept whole in the email; the file's own check bars `white-space:nowrap`, AL-30 e, so this needs another way), CD-S9 (avatar labels off the bottom rules, with BB13b-4), CD-S11 (contextual alternates off on file names), CD-S12 (`twin_lines` both inks), A35's rebuild for CD-M5.
- Addendum 3: BR-1 (the lockmark's `crispEdges` in scaled views, chapters 22 and 23 only), CR-2 (A38's keys clear of every layer, A21 unchanged), CR-5 (A38's title leading), CR-9 (each frame's own inks on any stage), CR-11 (A43's Type 3 fonts, only if `document.mjs` can without an install), CR-12's engineer half once the design director rules.

## Routine calls

- D4-xxx | I write and test every kit change in a scratch copy of the kit and write the changed files into the repository once | `kit-frame.mjs` imports `video-frame.mjs`, so items 1 and 2 stale A21 to A43; one write gives one stale window and one round of run orders, as Engineer V did in chat 14
- D4-xxx | The transcript's paragraphs follow the video's cuts: a paragraph for each run of one frame (the title, the host, the chart, the host again for the step, the end frame: five), each with its start time, and a new paragraph wherever the voice changes | The cue list names a frame for each cue, so the paragraphs fall where the picture changes; the brief's "title, host, chart, step" lists the kinds, and the host speaks twice
- D4-xxx | The A43 PDF's capitals and halos are fixed in the PDF's last step (`tools/pdf_tags.py`), not in the page's markup: each run the label style sets in capitals takes its own-case words as /ActualText, and each halo copy Chromium writes as a second text run is drawn as the same glyph outlines in paths | One markup serves the guide's frames and the PDF (DD-4d); Chromium writes the CSS capitals and the halo's stroke as text, and only the PDF's own content can say otherwise; the pages' pixels stay the same
- D4-xxx | A43's page 5 source line is one run of words, not a span a sentence | Chromium draws no space between two spans, and EV14-5 (chat 14) lifted the 200-character limit the spans served

## Contracts

## Done

## Requests

- **Main session, a file I changed by mistake (00:04 UTC):** at 23:59 UTC on December 1 I ran `tools/pdf_tags.py` on the repository's `work/build/exports/phase-4/20261201_LinkedIn-Document-Household-Income-By-Fifth-2025.pdf` to read its report, and the tool rewrites the file it reads (pypdf's clone). The file keeps its size (232,753 bytes) and its text (`pdftotext` the same), with 693 bytes moved (the file ID and the info dictionary's place). My copy back from HEAD was refused by the permission check, so I did not force it. A43's rebuild in this pass replaces the file; if a commit lands before that, take the file from HEAD (`git show HEAD:<path>`), or leave it out of the commit. HEAD's copy is at `/tmp/claude-0/-home-user-Dustin-s-Command-Center/720e708c-26eb-5d5b-9f1c-9889b1d2f4f0/scratchpad/c14b/engineer/tmp/a43-head.pdf`. From now on I run the tool only on copies.

- **Editor, words for three short alts (AL14-9; the kit prints stand-ins, listed, until they exist):** `phase4_ch23_build.py`, `PAGES['A39']['view_alts_short']['channel-1440']` and `PAGES['A41']['view_alts_short']['company-1440']` and `['personal-1440']`: the short alt of each page PNG (`20261201_YouTube-Channel-Page-1440x763.png`, `20261201_LinkedIn-Company-Page-1440x485.png`, `20261201_LinkedIn-Personal-Profile-1440x555.png`). The full alt is each plate view's alt, already yours (`view_alts`). Stand-ins now: "Oath & Action’s YouTube channel page, as we drew it at a 1,440 px window.", "Oath & Action’s company page on LinkedIn, as we drew it at a 1,440 px window.", "Dustin Cathcart’s profile on LinkedIn, as we drew it at a 1,440 px window."
- **Main session, chapters 22 and 23's generators after my kit runs:** the plates record new hashes, so `phase4_ch22_build.py` and `phase4_ch23_build.py` must run after each of my repository kit runs (PR-S5). They are the editor's and the design director's in turns; I run neither unless you say I may run them unedited between turns.

## Not fixed

| Code | Source | Where | What is wrong | Suggested fix | Why not made | Status |
|---|---|---|---|---|---|---|
| AL13b-7 | Register, chat 13b; the brief's item 8; D4-846 | `tools/app_plates.py`, `expand()` (the switch's label); chapters 22 and 23's plates that draw more than one switch, counted from the placeholders and the plates' overlays at 00:13 UTC: `s-22-2-correct` (3), `s-22-4-correct` (2), `s-22-6-correct` (2), `s-22-8-correct` (2), `s-22-9-correct` (2), `s-22-opener` (2), `s-23-2-correct` (2), `s-23-4-correct` (3), `s-23-7-correct` (3), `s-23-11-correct` (3), `s-23-13-correct` (2), `s-23-14-correct` (2), `s-23-19-correct` (5), `s-23-21-correct` (2), `s-23-23-correct` (6) | A plate with two or more placeholders draws a switch for each, and every switch reads the plate's one `switch_words`, "Show the safe areas" | Two ways. (a) `app_plates.py` appends a view's name when its plate data carries one: kit-frame writes `switch_name` on each chapter 22 and 23 view (from the editor's words, for example "the title frame, 1,080 by 1,920"), and `expand()` writes "Show the safe areas: {name}" where the placeholder's first view has it, about four lines; plates without the field (A04 to A21) keep their label byte for byte. (b) The design director places each plate's overlaid frames under one placeholder, so the plate holds one switch (AL-63 allows "a plate holds one switch"); that changes the rows' layout | The label is written only by `app_plates.py`'s hook, one per placeholder, from the plate-level `switch_words` string; `kit-frame.mjs` and the generators' placeholders cannot reach it (the hook warns on any placeholder attribute but `views`, `title` and `switch`). The brief says stop and say so | Open, low; for the main session: (a) is a shared kit file edit, (b) the design director's layout |

## Tested

## Not tested
