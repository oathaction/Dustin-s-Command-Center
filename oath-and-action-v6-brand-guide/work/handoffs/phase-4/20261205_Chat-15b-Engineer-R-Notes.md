# Chat 15b: Engineer R notes (the report, its renderer and its reader)

Engineer R (oa-engineer), chat 15b fix pass, Phase 4. Owns `work/build/app-kit/renderers/report-page.mjs`, `plates/report-page.css`, `specs/a03-*`, `specs/a44-*`, `plates/a44.json`, `plates/a03.json`, `work/build/guide/code/c-24-report-reader.*`, and the kit's shared `oa-app.mjs`, `lib.mjs`, `check-dimensions.py`, `tools/export_checks.py`, `tools/app_plates.py` and the exports manifest. Scratch: `/tmp/claude-0/s/674283239149/scratchpad/c15b/fix/engineer-r/` (`$ER` below).

## Where I am

- 04:10 UTC: started. Read the role file, the fix brief whole, the review brief's sections 1, 3 and 8, DR-408, DR-409 and D4-1176, and my chat 15 predecessor's Contracts, Done, Not fixed and final kit run. Items: fix brief 4.2.1 (DR-409 in the build) and 4.2.2 (DD15-8, hyphenation from the editor's list). Building only into `$ER` until section 6 says "Readers done".
- 04:20 UTC: addendum 6.1 adds CE-4 (page 9's band draws four labels), CE-9 (page 7's table and reading guide if they fit, with the design director) and CE-16 (the reading PDF's lowercased "record"). Found that `oa-app.mjs build A44 --out X --exports Y` still writes `plates/a44.json` into the repository (`--plates` defaults to `work/build/app-kit/plates/`), so every scratch build here also passes `--plates $ER/plates`, a copy of the plates folder.

## Routine calls

## Contracts

## Done

## Requests

## Not fixed

| Code | Source | Where | What is wrong | Suggested fix | Why not made | Status |
|---|---|---|---|---|---|---|

## Tested

## Not tested
