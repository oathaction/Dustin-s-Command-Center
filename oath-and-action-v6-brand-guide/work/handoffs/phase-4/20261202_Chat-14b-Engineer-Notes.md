# Chat 14b: the engineer's notes (the fix pass on chapters 22 and 23)

Written December 2, 2026 by the engineer of chat 14b's fix pass, from 23:57 UTC (`date -u`; December 1 at 23:56 UTC when I started reading). Brief: `work/handoffs/phase-4/20261201_Chat-14b-Fix-Brief.md`, section 3.1 under sections 2, 4 and 5. Scratch: `/tmp/claude-0/-home-user-Dustin-s-Command-Center/720e708c-26eb-5d5b-9f1c-9889b1d2f4f0/scratchpad/c14b/engineer/`.

## Where I am

23:57 UTC. Read the brief, the role file, CLAUDE.md, V38 sections 1 to 3, the register's rows for items 1 to 8, Engineer V's notes and AL-59, AL-67, AL-72. Starting on the code.

## Routine calls

## Contracts

## Done

## Requests

- **Main session, a file I changed by mistake (00:04 UTC):** at 23:59 UTC on December 1 I ran `tools/pdf_tags.py` on the repository's `work/build/exports/phase-4/20261201_LinkedIn-Document-Household-Income-By-Fifth-2025.pdf` to read its report, and the tool rewrites the file it reads (pypdf's clone). The file keeps its size (232,753 bytes) and its text (`pdftotext` the same), with 693 bytes moved (the file ID and the info dictionary's place). My copy back from HEAD was refused by the permission check, so I did not force it. A43's rebuild in this pass replaces the file; if a commit lands before that, take the file from HEAD (`git show HEAD:<path>`), or leave it out of the commit. HEAD's copy is at `/tmp/claude-0/-home-user-Dustin-s-Command-Center/720e708c-26eb-5d5b-9f1c-9889b1d2f4f0/scratchpad/c14b/engineer/tmp/a43-head.pdf`. From now on I run the tool only on copies.

## Not fixed

| Code | Source | Where | What is wrong | Suggested fix | Why not made | Status |
|---|---|---|---|---|---|---|

## Tested

## Not tested
