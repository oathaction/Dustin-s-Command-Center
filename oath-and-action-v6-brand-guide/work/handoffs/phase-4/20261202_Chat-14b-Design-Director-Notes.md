# Chat 14b: design director's notes

Design director (oa-design-director), chat 14b's fix pass on chapters 22 and 23. Started December 1, 2026, 23:56 UTC (date -u). Brief: `work/handoffs/phase-4/20261201_Chat-14b-Fix-Brief.md`, section 3.2, under sections 2, 4 and 5. Scratch: `/tmp/claude-0/-home-user-Dustin-s-Command-Center/720e708c-26eb-5d5b-9f1c-9889b1d2f4f0/scratchpad/c14b/design-director/`.

Turn 1 (from 23:56 UTC): the editor holds both chapter generators. I write to neither. I measure and rule items 4, 5 and 6 (BB13b-3, the hinge headlines' widths, AL13b-6), plan AL13b-4 (chapter 22's DR-332 treatment) and AL14-6 (the transcript line) in scratch copies of the generators (`plan/`, copied from HEAD 66ec3cf4 at 23:57 UTC, byte for byte the tree's), and write "Words for" and "Requests".

## Routine calls

## Rulings

- **BB13b-3, the hinge divider's B: not clipped; closed with no change.** The divider draws B from the ampersand's 24 px master (`20261028_Amp-B-24px-Master.svg`, viewBox 0 0 21 24), as spec 6.3 and the identity sizes table ask for a freestanding B 24 to 47 px tall; the display master's overshoot (its viewBox from −1.34) belongs to the display drawing, which this file does not use. The 24 px master is drawn on the pixel grid with no overshoot: its path's bounds are exactly its viewBox (x 0 to 21, y 0 to 24), and the flat runs at the top of the loop (y 0, x 6.6 to 10.6) and the foot of the bowl (y 24, x 7.4 to 9) are the master's own. My rasterizer of the master at 2x (pixel-centre sampling, as `crispEdges` draws) matches both PNGs to 21 of 4,608 pixels at x offset 28 and y offset 0, and at that offset no pixel of the master falls outside the 96 by 48 file. B sits 28 px from the left edge and 26 from the right at 2x: the renderer's 13.5 px offset snapped to 14, which puts B on whole pixels when the file draws at 48 by 24 on a 1x screen. Nothing to ask of the engineer.
- **The new hinge headlines' widths: both fit their boxes, and both B carry DR-330's keyline; no change.** Measured on the exports' pixels against A01's content box, x 64 to 1,016 (952 px; `M = 64` in `social-post.mjs` and `document.mjs`):
  - A33 `linkedin` (`20261201_LinkedIn-Post-House-Campaign-Money-1080x1350.png`): line 1, "House campaigns", ink x 68 to 945 (71 px to spare); line 2, "& their money.", x 64 to 818 (198 to spare); the descender of "money" ends at y 361, 76 px above the next words. B 74 by 82 px at x 64 to 137, y 258 to 339 (A01's 74.66 by 82.18); of its 436 red edge pixels, none touches bare Newsprint, so the 1 px Charcoal keyline runs all the way round.
  - A43 page 1 (the PDF's page 1 drawn by `pdftoppm` at 96 dpi, 1,080 by 1,350 px): line 1, "The top fifth", x 65 to 652 (364 to spare); line 2, "& the bottom fifth.", x 64 to 939 (77 to spare). B at x 64 to 138, y 259 to 340; at 4x (384 dpi), 1,750 red edge pixels and none on bare Newsprint, so the keyline is whole in the vector; at 1x, 10 pixels at the tail's right end blend red, Charcoal and Newsprint, since the mark ends at x 138.66, a part pixel.
  - Each headline breaks at the hinge with each phrase whole (Rule 04.3). A43's lines differ by 288 px of ink (588 and 876), short over long; the break is the hinge's, set by the words, so it stands.
- **AL13b-6, A30 `header`'s footprint label: confirmed closed by DQ-4; no change.** With the switch on, the footprint's key is the numeral 2 on a chip at x 16 to 128, y 252 to 374 (read from `plates/a30.json`), and its words, "The avatar’s footprint, our estimate, not measured", print in the live legend under the frame. The tagline's ink in `20261128_X-Header-1500x500.png` runs x 601 to 1,436, y 179 to 336, so 473 px of ground lie between the chip and the nearest word; the footprint box itself (x 0 to 400) ends 201 px short of the tagline. The chip straddles the box's top edge (48 px of it above y 300), the kit's placement clear of the crop band; it reads as keyed to that corner, and I leave it.

## Words for

## Done

## Requests

## Not fixed

| Code | Source | Where | What is wrong | Suggested fix | Why not made | Status |
|---|---|---|---|---|---|---|

## Tested

## Not tested
