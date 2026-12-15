# Apply 3: Engineer V's notes (the video's script, the footer, the kit's screens)

Oath & Action Brand Guide, Edition 06. December 15, 2026. Stage 1. S is `/tmp/claude-0/s/631483370166/scratchpad`; my scratch is `S/a3/EV/`.

## Status

- 21:04 UTC: started. Read the brief whole, my role file, the rows DR-465 to DR-491 and D5-570 to D5-574, finding FE2-10, register rows MS-A2-1, AL2-1 and A2-ED-8, Apply 2's Engineer W notes ("The closing run", "The final closing run"), Engineer M's notes and the kit README's run orders.
- 21:09 UTC: step 1 proved. Chapter 23's run order ran on the untouched tree (21:05 to 21:09 UTC, `S/a3/EV/run.sh 23`, log `S/a3/EV/step1-ch23.log`): 0 faults in each kit build, the placed S95 card PASS. My hash record of every file under `work/build/` before and after shows no export, plate or guide file moved, and `apply_export_compare.py` against ed4f1708 prints **220 same, 0 moved, 0 new, 0 gone, of 220 files** (`S/a3/EV/step1-compare.json`).
- 21:13 UTC: MS-A2-1 made in `oa-app.mjs` (the atlas record alone) and proved in a scratch copy of the plates and exports. Details under "What is built".
- 21:19 UTC: **three Requests for the main session, each blocks a part of my list** (Requests 1 to 3). The accessibility lead's R1 and the editor's set 1 have landed and I am building from them.
- 21:24 UTC: DR-487 typed (the editor's V1 to V7, V9, V11, V12) and the footer's heads typed in the accessibility lead's R1 form. Both proved in scratch builds first (`S/a3/EV/t38/`, `S/a3/EV/tf/`). The data visualization lead's `timeline.js` reads "done, 21:17 UTC" in its Status, so every run of mine from here holds it.
- 21:27 UTC: chapter 23's run order started on the real tree with the new script.

## What is built

### MS-A2-1: the atlas test's record kept whole (`work/build/app-kit/oa-app.mjs`, the atlas test block)

- **The fault, reproduced first** (21:11 UTC, `oa-app.mjs build A11` into a fresh output folder, with scratch copies of the plates and exports, `S/a3/EV/ms/before-a11.log`): exit 1, "atlas test: 272 PASS, 0 FAIL; self-test FAIL". The record held `ids: ["A11"]`, 272 lines and `self_test: "FAIL"`, and plate A11's own result said `self_test: "FAIL"` with 20 misses, each "not planted, no reform page holds ..." and the like: the self-test plants a fault on a page of each view, and the output folder held the home page alone.
- **The mend.** When a build draws some of the atlas plates, the kit now (1) keeps, for each atlas plate it did not draw, the lines that plate's own last test wrote, and sets them with this build's lines in the test's own order, one plate after another; (2) runs the self-test on the plates' own frames (`atlas_test.py --self-test --plates`, the run the strict guide build makes), which reads every atlas plate as it stands, so it no longer depends on what the output folder holds; (3) names, under a new key `kept`, each plate whose lines it kept with the time that plate's own test ran, so the record never says a kept line ran now; (4) prints one line that says how many lines came from this build and how many were kept, and a second line that names any atlas plate the record holds no line for, with the advice to run chapter 21's whole order. A build of every atlas plate takes the code path it always took: no `kept` key, the self-test on the output folder.
- **Proved in scratch, three ways.** (a) `build A11` over a copy of the real plates (21:13 UTC, `S/a3/EV/ms/after-a11.log`): exit 0, "atlas test: 1408 PASS, 0 FAIL; self-test PASS", "272 line(s) from this build (A11), 1136 kept for A12 ... A20". The record holds the ten ids, 1,408 lines equal to the record's lines before, line for line, `self_test: "PASS"`, and `kept` with the nine plates at 2026-12-10T21:43:15.768Z. Plate A11's own result says PASS with no miss. (b) The same build again (21:16 UTC): the same result. (c) `build A12` over the damaged record of the reproduction (21:18 UTC, `after-a12-on-fault.log`): exit 0, 480 lines (A12's 208 new, A11's 272 kept), and the line "the record holds no line for A13 ... A20: run chapter 21's whole order".
- **One thing I saw and did not change (register row EV3-1 under Not made).** An atlas plate's `written` time is renewed by every build, the whole order included, because the plate's own compare reads the `css_pruned` record the prune step adds after it. So the record's `ran` and the ten plates' times move on every run of chapter 21's order, as they did before this chat (Apply 2's Engineer W: "17 plate files moved in their write times"). My mend keeps the record's bytes when the plates drawn tested as they last did, and that branch cannot be reached for an atlas plate until the write time is mended.
- **A breach of rule 8, mine, at 21:13 UTC.** I read the gate and started the kit in one call, and the gate's words were "WAIT: 2 browsers open". The build ran as a third browser for about 90 seconds. Since then every kit build of mine waits on the gate's words in a loop before it takes the lock (`S/a3/EV/kit.sh`, `S/a3/EV/run.sh`).

## Contracts

## Requests

1. **`work/build/app-kit/tools/atlas_test.py`, one line of check T15 (line 1076), for DR-490's footer heads. It has no writer in the brief's table.** T15 reads each footer head as `text(h)` for `foot.select("nav h2")` and holds the list to the website's groups. The accessibility lead's ruled form types each head twice (`<span aria-hidden="true">Our work</span><span class="vh">Our work</span>`), so `text(h)` reads "Our work Our work" and T15 fails on every atlas page. The mend is to read the head as a screen reader does, its words without any `aria-hidden="true"` part. **May I make that one change, or who does?** Until then I build the footer on the web pages and prove the atlas pages in scratch with a copy of the test that holds the one line. **Proved at 21:26 UTC** (`S/a3/EV/tf/build.log`): a scratch build of A05, A06 and A20 with the new heads gave 0 faults on the two web applications and "FAIL T15 A20 export 1440-light: the footer's lists read ['Our work Our work', 'The atlas The atlas', 'Oath & Action Oath & Action', 'Help Help'], the website's ['Our work', 'The atlas', 'Oath & Action', 'Help'] (3.2.6)". A scratch copy of the test with this one line in T15 passes A20 (32 PASS, 0 FAIL) and its own self-test (40 plants, 0 misses): `heads = [text(BeautifulSoup(re.sub(r'<span aria-hidden="true">.*?</span>', "", str(h), flags=re.S), "lxml")) for h in foot.select("nav h2")]`. The copy is `S/a3/EV/tools/atlas_test_scratch.py`. **Chapter 21's run order waits on this answer**: with the test as it stands, every atlas plate would carry a FAIL and the strict page build would stop.
2. **`substack.mjs` (`tile()`, line 32) and `social.mjs` (`avatar()`, line 69), for FE2-10's rise. The brief's table gives me `favicon-set.mjs` and spec a22 for it, and neither draws A22's tile.** A22's content file is of type `substack`: its three files (1,080, 800 and 400 px) and its size views are drawn by `substack.mjs`'s `tile()`, and the round avatars inside the platforms' frames (X, Threads, Instagram, YouTube, TikTok, LinkedIn) by `social.mjs`'s `avatar()`. `favicon-set.mjs` draws the website's three app icons alone (180, 192 and 512 px). Both renderers are mine in stage 2. **May I add the rise to `tile()` and `avatar()` now, one line each, so the avatar file and every frame that shows it move together?** Without it the rise reaches the three web icons and no avatar. I hold the web icons' rise back too until you answer, so Rule 04.7's tiles move once. The measure I would type in all three: B moved up by 2 percent of the tile's side, unrounded (21.6 px on the 1,080 px file, where the finding says 22), as a `transform: translateY()` on the drawing, so the tile's box and B's size stay. On the maskable 512 px icon the check reads B's ink against the safe circle, and the finding's own figures say the rise brings the farthest ink in (0.77 of the radius to 0.74).
3. **`phase4_ch16_build.py`, the editor's V10 (Rule 16.13's video card: the length 1:05 becomes 1:09 in `'length'` and in the correct plate's alt).** The file has no stage 1 writer; it is in my stage 2 list. **May I type V10 now?** It is a twin of DR-487's 69 seconds on a card the guide prints.

## Routine calls

## Measures

## Moved exports

## Not made

## Tested

## Not tested
