# Chat 15d engineer notes

Written December 9, 2026 by the chat 15d engineer (one engineer, DR-433). Brief: `work/handoffs/phase-4/20261209_Chat-15d-Brief.md`, section 4.2.

## Where I am

- 00:22 UTC: started. Reading the brief's section 1 list.
- 00:28 UTC: read the brief, the role file, chapter 02's writing rules (index, marks, house rules), V44 sections 1 to 3, the log from chat 15c to DR-434 and D4-1291, the register's chat 15c rows, the chat 15c engineer's notes, DD15a-4.4's A3 sketch rows, board 3's B1 and B2 text. Item 1: the whole-run rule written in `renderers/video-frame.mjs` behind `OA_ALT_WHOLE_RUN` (off by default). The B2 survey runs in a scratch copy of the project (`$EN/proj`, `$EN` = `/tmp/claude-0/s/910317477988/scratchpad/c15d/engineer`), switch off, every `alt_misses()` call logged with its drawn words, then the rule applied to each approved alt offline; builds with `--out`, `--exports` and `--plates` in `$EN/b2/`, under the lock, on the gate's words.

## B2 list

Not written yet.

## Routine calls

## Contracts

- **A3, the poster's two views (for the main session and the editor), 00:33 UTC.** A48's plate will hold two views: `poster`, the printed form with no photograph (A48's PNG, press PDF and reading PDF are this form), and `photograph`, the photograph form with the labeled placeholder (guide only, no export). The keys follow the editor's words already in `phase4_ch25_words.py` (`alts.poster`, `alts.photograph`, `legends.poster`, `legends.photograph`). Rule 25.7's correct plate asks for both, printed form first: `poster`, then `photograph`. The content field: `"form": "no-photograph"` in `specs/a48-poster.json` (no field draws the photograph form, as a producer's poster with a commissioned picture would).

## Done

## Requests

## Not fixed

| Code | Source | Where | What is wrong | Suggested fix | Why not made | Status |
|---|---|---|---|---|---|---|

## Tested

## Not tested
