# Apply 3b: where things stand

A working note by the main session, kept current at each stop so a new chat can go on from here. Handoff V52 replaces it at the close. Times are UTC, read from the clock.

## Stop 0, December 29, 2026, 18:25: the opening is done and the plan waits for Dustin's go

**Nothing is built.** The branch is at 839c165a plus this note and the control run's log. Nothing under `work/build/` differs from 839c165a.

**The opening.**
- Environment: "Oath & Action Brand Polish - Round 2" (`get_environment`), with the two key hosts saved. The session's model reads `claude-fable-5-2` at High effort (`get_session`).
- Tools: Ghostscript 10.02.1; veraPDF at `/opt/verapdf/verapdf`; brotli 1.2.1, fontTools 4.69.1, Pillow 13.0.0, numpy 2.5.3, scipy 1.18.1, scikit-image 0.26.0; node 22.24.0; `work/build/node_modules` and the atlas extract (2,538,030 bytes) in place, so the setup script's repository steps ran.
- The strict build, 17:59:51 to 18:00:24: 0 warnings, 466 rules, 890 specimens, 15,640,448 bytes, the weight Apply 3's first sitting closed on.
- The browser gate copied to scratch and proved ("OK to open one").
- The export compare on the unchanged tree: 223 of 223 the same.

**The control closing run on the unchanged tree,** 18:00:31 to 18:17:39 (`20261229_Apply-3b-Control-Run-Log.txt`), by a copy of `apply3_close_run.sh` with its `S=` line set to this chat's scratch (its `P=` line was right): every order at 0 faults; the atlas test 1,408 PASS, 0 FAIL; the strict build 0 warnings at 15,640,448 bytes; `export_checks.py` 169 of 169 views; `check-dimensions.py` exit 0; the tracker guard passes; veraPDF six of seven reading PDFs, the seventh A43 (G4-07, chat 17's); `closing_checks.cjs` with the guide, 0 failures.

**What the control run showed.** Against 839c165a, 216 of 223 exports are the same byte for byte: every picture, every SVG, every press PDF, every text file. The other seven are the seven reading PDFs, and each differs by one byte: this container's Chromium is version 159 (`Google Chrome for Testing 159.0.8154.112`), where December 16's was 158, and it writes its version into each PDF's Producer line (`Skia/PDF m158` became `m159`). The ten atlas plates and their manifest also moved in their `written` time alone, which is register row EV3-1. The tree was put back to 839c165a after the run, and the run's exports and plates are saved in scratch as `control-base/`.

So in this chat a reading PDF's byte proof is read against the control run's copy, and its one-byte difference from 839c165a is named wherever it is reported. All seven reading PDFs draw a master that changes in stage 2, so each moves there anyway.

**Scratch** is `/tmp/claude-0/s/430769914178/scratchpad`: `start/` (the exports and plates of 839c165a), `control-base/`, `open/guide.html` (the opening build), `browsers.sh`, `build.lock`, `close_run.sh`, `closeout/` (the one fixed `--out` folder for every closing run).

**The work tracker** shows Apply 3b in progress since December 29.

**Next, on Dustin's go:** stage 2, as handoff V51's section 2B sets it.
