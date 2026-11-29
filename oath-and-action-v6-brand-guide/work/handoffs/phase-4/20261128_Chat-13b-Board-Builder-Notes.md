# Chat 13b, board builder's notes

Board builder, chat 13b, November 28, 2026, started 23:32 UTC (read with `date -u`). Work: the progress board that asks nothing (DR-303's and DR-322's form), `work/build/scripts/phase-4/chat_13b_progress_build.py`, which writes `work/boards/phase-4/chat-13b/20261128_Chat-13b-Progress.html` and its `img/` folder, then its private publication. Scratch: `/tmp/claude-0/-home-user-Dustin-s-Command-Center/8ef25629-e16e-52f8-8c11-3387b872b013/scratchpad/c13b/board-builder/`.

## Where I am

00:23 UTC, November 29. Done. The board is published privately at https://claude.ai/artifact/4GJYSGSsV64ZpKyfJ92FDF (version 1, version id 1795911774-35bf, 00:22 UTC), from `work/boards/phase-4/chat-13b/20261128_Chat-13b-Progress.html` (130,750 bytes) with its 134 pictures in `img/` (6,123,990 bytes with the page). It is private: whoever should see it needs it shared from the page's Share menu.

### How to rebuild it

```
S=/tmp/claude-0/-home-user-Dustin-s-Command-Center/8ef25629-e16e-52f8-8c11-3387b872b013/scratchpad/c13b
flock $S/build.lock python3 -I work/build/scripts/phase-2/guide_build.py --strict --out $S/board-builder/guide.html
mkdir -p $S/board-builder/review/chapters && cp work/build/guide/chapters/{14-data-visualization,22-newsletter-and-email,23-social-and-video}.json $S/board-builder/review/chapters/
flock $S/build.lock python3 -I work/build/scripts/phase-2/guide_build.py --chapters $S/board-builder/review/chapters --out $S/board-builder/review/review.html
bash $S/browsers.sh    # its own command; go on only on "OK to open one"
python3 -I work/build/scripts/phase-4/chat_13b_progress_build.py --capture        # [--only kl,kl347,e11b,texts,same,r207,frames,cover]
flock $S/build.lock python3 -I work/build/scripts/phase-2/guide_build.py --strict --out $S/board-builder/build2/guide.html   # the report section 2 reads
python3 -I work/build/scripts/phase-4/chat_13b_progress_build.py                  # [--report JSON] [--after-report JSON]
```
The build exits 1, and names each fault, on an em or en dash, a filler or corporate word, a gendered pronoun, a straight apostrophe, an unfilled placeholder, an image without real alt text, a missing picture, or a code (DR, D4, AL, register codes, application and chart ids) whose words do not sit beside its first use.

## Routine calls

- D4-xxx | The "after" page is the board builder's strict build of the tree at commit e747df7b plus the working tree as it stood at 23:35:15 UTC (exit 0, 0 warnings, 14,237,313 bytes); the board reads every byte figure from its report | The brief: "after" from your own strict build of today's tree; section 2 never typed by hand
- D4-xxx | A01 is no plate on the page, so its before is the export as committed with version 16 (`git show 954ffe0a:./work/build/exports/phase-4/20261121_Studio-Sample-Instagram-Portrait-1080x1350.png`, read only), and its after today's file | The brief's "before from the committed version 16 page" cannot hold an export the page never placed
- D4-xxx | Before and after plates are captured with the plate lifted out of the flow to the viewport's top left (`position: fixed`, its own width, the page scrolled to the top), keeping its place in the document; where a plate sits in a size container (`.plate-scroll`, `container-type: inline-size`), the container is lifted instead | The two pages place a plate at different fractions of a pixel, and a page a million pixels tall paints far-down plates with small offsets; in place, chapter 15's unchanged plates showed tens of thousands of edge pixels differing. Lifted, all fifteen unchanged plates match pixel for pixel and the keyline counts match Engineer A's and Engineer A2's own (2,206 on Rule 01.19 exactly)
- D4-xxx | The review page for chapters 22 and 23 is built with `--chapters` over chapters 14, 22 and 23, and its Google Fonts link is replaced in a scratch copy with the strict page's embedded faces before capture | A `--chapters` build links Google Fonts (`Fonts(enabled=not args.chapters)`); the guide's own faces keep the frames' type as the page draws it, checked in the browser (`document.fonts.check` true for Inter and Inter Tight)
- D4-xxx | Each frame of chapters 22 and 23 is drawn alone from the kit's plate JSON (`a22.json` to `a37.json`), at its true size in a holder over the review page, after the page's placed frames are removed so no id repeats | Six views the generators do not place (A28 `free-375`, `imported-600`; A29 `600-dark`, `375-images-off`; A35 `x-1` to `x-4`; A37 `threads-card`) need a safe-area view or a true-size frame; the plate JSON is what the guide hook places
- D4-xxx | An export's safe-area view is captured at device scale 1, on the export's own pixel grid, and laid over the export behind the kit's switch, "Show the safe areas"; a frame with no export is captured at device scale 2 and shown at its CSS size | The switch shows each export once with its overlay in place, as the guide's plates do, at half the board's length; the two line up pixel for pixel (Tested)
- D4-xxx | Exports show at their own pixels (1 px of file to 1 CSS px), but the chart stills and the email's identity images, made at twice their drawn size, show at half, their size in the column | "True size" as chapter 20 uses it; the stills are drawn at 728 and 552 px in a post and an email
- D4-xxx | Slides 2 to 6 and X's squares 2 to 4 sit in closed `details` under slide 1 and square 1 | Every picture stays on the board at true size, and the board stays scannable; the pictures load only when opened
- D4-xxx | Codes print only beside their words, and the board's check fails a code whose words are not within its first use's sentence | The brief: no decision code a reader cannot look up without its words (H11)

## Done

(filled at the end)

## Tested

(filled at the end)

## Not tested

(filled at the end)
