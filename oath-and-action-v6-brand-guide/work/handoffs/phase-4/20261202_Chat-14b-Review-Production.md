# Chat 14b review: production (PR)

Started December 1, 2026, 23:56 UTC (read with `date -u`). Reader: oa-engineer, as a reviewer, then as a simulated producer at a partner organization. Brief: `work/handoffs/phase-4/20261201_Chat-14b-Review-Brief.md`, sections 2, 4 (named places 6, 8, 10 and 14), 5 ("Production (PR)"), 6 and 7. I review; I fix nothing.

The copy I work on: the project folder copied whole at 23:56:42 to 23:57:13 UTC on December 1 from commit `66ec3cf4` (no tracked file modified at the copy; the only untracked file then was the evidence reader's report stub). No tracked guide or kit input changed between commit 195d7506 (the page of record) and 66ec3cf4. The copy carries its own git, baseline commit `777ed69`, so every rerun is read against `git status` and `git diff` there. Scratch: `/tmp/claude-0/-home-user-Dustin-s-Command-Center/720e708c-26eb-5d5b-9f1c-9889b1d2f4f0/scratchpad/c14b/review/production/` (the copy is `proj/` inside it). Every kit build and generator run in the copy ran under the build lock; every browser opened on the gate's "OK to open one".

The simulated producer's files: `work/handoffs/phase-4/chat-14b-production-test/`.

## Where I am

00:04 UTC, December 2. Run orders rerun, both checks run, `pdf_tags.py` run on a copy of A43. Next: the guide check's DQ-1 to DQ-6 and its plants, the plates' selectors, the specifications JSON against `check-dimensions.py`, weight, then the simulated producer.

## Working notes (kept as found; the sections below are the report)

- Run orders in the copy (each under the lock, each kit build on the gate's "OK"): chapter 22, `oa-app.mjs build A22 A23 A25 A26 A27 A28 A29` (23:58:47 to 23:59:12 UTC, 47 views, 0 faults), then `phase4_ch22_build.py` (23:59:18, 11 rules, 25 specimens, 0 waiting): `git status` empty after both. Chapter 23, `oa-chart.mjs build s95` (23:59:25 to 23:59:27), `oa-app.mjs build A30 ... A37` (23:59:33 to 23:59:51, 0 faults; `git status` still empty), `oa-app.mjs build A38 A39 A40 A41 A43` (23:59:58 to 00:00:40, 0 faults), then `phase4_ch23_build.py` (00:02:00, 24 rules, 51 specimens, 0 waiting). After chapter 23, `git diff` is not empty: `plates/a38.json` (5 more inputs and its write time), `plates/a39.json` (1 more input and its write time), the A43 PDF (its CreationDate and ModDate only, 14 bytes), and `manifest-social.json` (the two plates' recorded hashes, 7 lines). No chapter file, specimen, PNG, caption file or transcript moved.
- Cause of the plates' diff: the committed A38 to A43 plates were drawn in one process after A30 to A37 (Engineer V, 22:57:21 to 22:58:23 UTC), and the kit records a file only where the first plate of a process reads it (D4-755's cause, still open inside one chapter's run). Built alone in fresh processes into scratch, A31 records 2 inputs its committed plate lacks (`tokens.css`, `apply_systems_ch11.py`) and A40 records 11 (S04's spec and its four data files, `tokens.css`, the 16 px lockmark master, the atlas extract, `plate-share.json`, `minify.mjs`, `apply_systems_ch11.py`). Of chapter 23's plates, only A30, A32 and A38 record `tokens.css`.
- `check-dimensions.py` on the copy's exports after the rebuild: 191 of 191 pass; `--self-test` passes (26 cases). `tools/export_checks.py`: chapter 22's out folder 15 of 15 views, chapter 23's 45 of 45. Of chapters 22 and 23's 117 manifest entries, 24 are not read by `export_checks.py`: the email's six full captures and its HTML and text parts, A38's nine safe-area twins, the four caption files, the transcript and the PDF (its pages are read as renders).
- `pdf_tags.py`, run as the review brief writes it (`pdf_tags.py <pdf>`), stops with an IndexError: it needs a title. With a title it rewrites the PDF in place (page boxes, viewer preferences, title), and a wrong title becomes the file's `/Title` with only `"xmp_title": false` to say so (proved on scratch copies). Run on a copy with the manifest's title: marked, en-US, the title shown, XMP title, not encrypted, 6 pages of 810 by 1,012.5 pt, 8 Figures all with `/Alt`, H1 then five H2s, a Table with TH. The PDF's bookmarks (outline) read "The top fifthand the bottom fifth." and "SHARE OF HOUSEHOLD INCOME BY FIFTH OFHOUSEHOLDS, 2025": the ampersand and two spaces drop out, and the heads arrive in capitals.

## 1. Score

(pending)

## 2. Must fix

(pending)

## 3. Should fix

(pending)

## 4. The named places

(pending)

## 5. For Dustin

(pending)

## 6. Tested

(pending)

## 7. Not tested

(pending)
