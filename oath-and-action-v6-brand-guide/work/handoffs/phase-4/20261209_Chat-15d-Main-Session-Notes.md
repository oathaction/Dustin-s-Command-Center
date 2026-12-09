# Chat 15d: the main session's notes

Written by the main session for the editor and the engineer. Read the line you wait on.

## Words

- **B1 landed, 00:28 UTC.** `work/build/scripts/phase-4/fonts_arrows.py --write` mapped U+2190 to `arrowleft` and U+2192 to `arrowright` in `work/build/assets/fonts/inter/20261111_Inter-Latin.woff2` (48,256 to 48,452 bytes) and `inter-tight/20261111_Inter-Tight-Latin.woff2` (22,696 to 22,788 bytes). Both files already held Inter's own two glyphs for their "->" ligatures, so no outline was copied: every table but `cmap` is byte for byte, every glyph and the glyph order unchanged, and in Chromium the same words without arrows draw pixel for pixel the same with the old and new files. The manifest's two entries take `U+2190-2193` in their `unicode_range` and a `modified` record. A strict build after it: every kit plate A04 to A49 is older than its fonts (the run orders refresh them), nothing else.
- **15c-GC-1 and 15c-GC-5 written, 00:28 UTC.** `phase4_ch24_build.py` and `phase4_ch25_build.py` declare `check_exempt: ["scale"]` with a print note on the 24 plates the check named (`PRINT_SCALE`), and `locked` on `s-24-12-failure` (`LOCKED`), in `spec()`. Both `--check` runs: 0 waiting, 0 words not written yet.
- **B2:** waiting on Dustin's word on the engineer's list.

## Calls

- D4-xxx | B1 maps the two arrows the served files already hold, in place of copying outlines from the full sources | Both Latin files keep `arrowleft` and `arrowright` for their ligatures; in Inter they equal the full source's mapped arrows exactly (outline, advance, variations, advance deltas at opsz 14), in Inter Tight within the 0.6 units every glyph of Google's static instance shows against fontTools' own instance; mapping them changes one table and moves nothing
- D4-xxx | The full sources are Google Fonts' repository files of the same builds (Inter 4.001 git-66647c0bb, Inter Tight 3.004), kept in scratch and named with their SHA-256 in the manifest's `modified` records, never committed | They prove the glyphs are the family's own; the repository keeps only what the guide embeds
- D4-xxx | 15c-GC-1 exempts exactly the 24 plates the check named, by id, not every chapter 24 and 25 plate | `s-24-1-correct` and `s-24-3-correct` (the reader's screen type) stay checked against the screen scale
- D4-xxx | Rule 25.7's correct plate draws the poster's printed form (no photograph) and its photograph form side by side, the printed form first; the opener and A48's export draw the printed form; no export of the photograph form | DR-424 keeps the placeholder in the guide as the form a commissioned picture fills; Rule 16.8 keeps placeholders out of published pieces; a producer draws the photograph form with the kit's field
