# Chat 14b review: accessibility (AX)

Started December 1, 2026, 23:56 UTC (read with `date -u`). Reader: oa-ux-accessibility-lead, as a critic. Brief: `work/handoffs/phase-4/20261201_Chat-14b-Review-Brief.md`, sections 2, 4 (named places 1 for the AL rows, 7, 8, 9 and 13), 5 ("Accessibility (AX)"), 6 and 7. Page of record: the strict build of commit 195d7506's tree in `scratchpad/c14b/main/guide.html`. Scratch: `/tmp/claude-0/-home-user-Dustin-s-Command-Center/720e708c-26eb-5d5b-9f1c-9889b1d2f4f0/scratchpad/c14b/review/accessibility/`.

## Where I am

00:02 UTC (December 2). Read the brief, CLAUDE.md, the role file, AL-25 to AL-74, the fix brief and the register's rows. Snapshot of commit 195d7506's exports, kit, generators and chapter 19's generator taken into my scratch by `git archive` at 23:57 UTC, and both generators' `--page-words all` dumped at 00:01 UTC while they still matched HEAD, so every check reads the page of record's inputs even while the fix pass edits the live files. Done so far: caption files, transcript, the PDF's tags and text (no browser). Browser checks next.

00:12 UTC. The 1440 px browser batch ran 00:03:04 to 00:05:08 UTC (gate read "OK to open one" first; closed after). Interim findings below are drafts until the phone batch, the email and the export contrast are done.

A note for the main session, not a finding about the chapters: at 23:59:42 UTC someone ran `tools/pdf_tags.py` on the repository's A43 PDF. `git status` shows `20261201_LinkedIn-Document-Household-Income-By-Fifth-2025.pdf` modified (same size, 693 bytes differ: the tool renumbers the metadata object, 409 to 408, on a second pass). I ran the tool only on copies in my scratch; my copy's output is byte for byte the repository's file now, so the change is that tool's rewrite. The brief's section 5 tells readers to run `pdf_tags.py <pdf>`, and the tool rewrites the file it reads.

## 1. Score

(pending)

## 2. Must fix

(Draft, 00:20 UTC; ranked when the checks finish.)

- AX-1 draft: 19 frames print "our estimate, not measured" (or a measured date) beside a size or place, and the frame's alt states the size without it. List in Tested item 3.

## 3. Should fix

(Draft, 00:20 UTC.)

- Frames' alts miss words they show: 54 of 96 frames (AL-63, D4-211).
- Chat 13b's eleven failure pictures carry short alts without their words; chat 14's carry every word.
- AL13b-7 grown: 15 plates hold 41 switches with the same name.
- Chapter 23's chat 13b plates and A37's and A33's LinkedIn frames have no DR-332 line at 390 px.
- A40's alts run words together ("2015 and 2025 1 of 5"); A38's alts print "Table A-1 , reported" and "the L8 monogram".
- The transcript's "On screen" lines sit after the transcript, not at their times (AL-59), with AL14-2.
- The PDF splits the locked tagline into two untagged runs and breaks the address at its own hyphen.

## 4. The named places

(pending)

## 5. For Dustin

(pending)

## 6. Tested

(pending)

## 7. Not tested

(pending)
