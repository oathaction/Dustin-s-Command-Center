# Chat 13b, design director's notes

Design director (oa-design-director), chat 13b, November 25, 2026, started 00:17 UTC (read with `date -u`). Work: the brief's section 3.6, the specifications for chapter 22 (Substack and the working email) and chapter 23's X, Threads and Instagram, the rule plan, then the two new generators' layout in turns with the editor. Specifications: `work/handoffs/phase-4/20261125_Chapter-22-23-Specs.md`, in hand-overs DD-1 (chapter 22) and DD-2 (chapter 23). Scratch: `/tmp/claude-0/-home-user-Dustin-s-Command-Center/8ef25629-e16e-52f8-8c11-3387b872b013/scratchpad/c13b/design-director/`.

## Where I am

00:54 UTC. Turn 1 done on both generators (below). DD-1 ready at 00:38, DD-2 at 00:42, the rule plan at 00:44 (section 15 of the specs file). Waiting for Engineer S's first drawing to lay out the plates against the kit's frames (turn 2), and for the research lead's R-1 to R-3, R-6 and R-7 and the data lead's R-4 and R-8.

## Routine calls

- D4-xxx | The Substack logo and every social avatar are one file: ampersand B on the Charcoal tile at 1,080 px, drawn as `favicon-set.mjs` draws the Apple touch icon (A22) | DR-116, Rule 04.7; B's box stays 423 px from the center inside a 540 px circle, so any platform's rounding or circle leaves it whole
- D4-xxx | Substack's Header color is Charcoal, with the wordmark on an opaque Charcoal ground; the website's masthead stays Newsprint | Substack lets us set no other dark part near a post's top, so the header band is the first screen's one dark panel (Rule 05.1); the same band heads the Substack email banner and the working email, and an opaque ground survives a mail app's dark mode (AL-30 b, AL-43)
- D4-xxx | Accent and Subscribe are Charcoal; links Underlined | Pillar Red fails as a button label under 24 px (AL-39) and would put red on every Substack button in a view (Rule 05.3); a link never rests on color (Rule 18.5)
- D4-xxx | The wordmark image keeps half a cap height of clear space inside it, and Substack's header padding gives the rest of Rule 03.3's 1.0x | A full cap height inside a 256 px tall image leaves 83 px capitals, which a 40 px header slot would draw at 13 px, under Rule 03.4's 14; at half, 19.5 px. The live page checks the rest (R-1)
- D4-xxx | The email banner sets L3 from its print master at 660 px on an opaque Charcoal ground | DR-210 gives the print L3 every width but 282; at a 343 px phone column it draws at 206 px, over L3's 196 px minimum, and 660 is the widest that keeps 1.0x clear space above and below in 220 px
- D4-xxx | The header cover is chapter 16's placeholder in the guide, and the publication runs without a cover | It is a photograph's place and none is commissioned (Q-04); Rule 16.8: "A published piece with no photograph runs without one"
- D4-xxx | The welcome page hides Substack's typed name and shows S1 on a Charcoal welcome image; its description is the reader promise, exact | Rule 03.1 (the name drawn from the masters, never typed); the brand lines' table puts the reader promise in the newsletter welcome; the image is the page's dark panel (Rule 05.1)
- D4-xxx | The Substack share card keeps every word and mark in the centered 630 by 630 square, with a full-bleed Charcoal foot band, the headline in the section style at 80 px and the kicker at 40 px | The research lead's studio choice for Substack's four crops; AL-47's floor (40 px at 1,200) and large size (62.2 px) for B; the band brings Newsprint to about 65 percent
- D4-xxx | A Substack post carries no picture of words: the kicker is its first paragraph in bold, the title is typed with "and" for a hinge, and the turn to the step takes Substack's divider | AL-25, AL-40, AL-41; Substack sets no field above the title and no image without alt text
- D4-xxx | The chart in the post is S28, not F8's S58; S29 leads the working email | Measured with the kit's own drawing at 343 px (00:33 UTC): S58 runs 446 px tall with its source line, 1.30 times its width, past Substack's 1:1 limit (F1, AL-42); S28 runs 265 px, 0.77; the email has no 1:1 limit, so S29 (451 px) fits there. Chapter 22's examples stay four domains with no state: S28 (D10), S29 (D01), the FDA comment step (D04), S20 if used (D09)
- D4-xxx | Each chart still is drawn by the kit at 343 px, its phone form, and scaled up for the wide column | The smallest word must reach 13 px at the email's 343 px phone column (AL-34) and Substack's 358 (AL-42); a drawing wider than 343 shrinks its 13 px words under 13 on a phone
- D4-xxx | The working email's masthead is a Charcoal band with L3 as a PNG on an opaque Charcoal ground; its footer is Charcoal with Rule 08.2's footer row as the sign-off | Rule 03.6 (email takes L3 as an image), AL-30 b; the masthead band is the email's first-screen dark panel (Rule 05.1); Rule 02.24 puts the tagline after the last story's step
- D4-xxx | The email's last story is chapter 20's FDA comment step (docket FDA-2025-N-2699, closes January 19, 2027), read from the docket file | A real step open to any reader in any state, already checked (DR-309); the email needs one dated step (Rule 02.24)
- D4-xxx | No hinge headline in the email | Rule 04.3 sets a hinge headline in Inter Tight, which an email cannot load (Rule 06.9); AL-29 leaves it to us
- D4-xxx | One 1,080 by 1,350 card posts unchanged on X, Threads and Instagram, and X's single image uses it in place of the studio's old 1,600 by 900 | X shows a single picture whole from 2:1 to 3:4 (F4), Threads takes up to 10:1 (F5), Instagram 4:5 to 1.91:1 (F6); a 1,600 px card would need 53 px words (AL-47) and could not hold a hinge headline's phrases at 110 px in half its width
- D4-xxx | The one-figure cards on X (S17) and Threads (S84) keep A01's approved layout; their band prints the card's short source line, as S95's card does, and the full line goes in the alt and on the linked page | Rule 14.141's card source line; AL-46 leaves the full source to the alt and the page; a full line at 36 px runs five to six lines
- D4-xxx | Instagram's chart post is S95's card as the chart kit draws it, placed, never redrawn | Rule 14.141 and DR-268 approved it at both crops; the chart kit is called, never edited (brief section 2)
- D4-xxx | S62's record runs as six carousel slides (Instagram and Threads) and as X's four squares, from the same words; each square keeps its words in the centered 2:1 band | X does not say how its grid crops four (F4); a 2:1 band survives a crop to 2:1 or to a square; one example across two channels counts once (Rule 01.9)
- D4-xxx | The carousel draws the bill's path with chapter 11's step tracker as chapter 20's Track card draws it, laid out at 390 px and drawn 2.769 times | S62's own drawing runs 528 px tall at 343 px, too tall for a slide at the 36 px floor, and the kit cannot draw one step a slide without an edit; the tracker is the guide's own component, its facts read from S62's data file
- D4-xxx | X's header sets the tagline at 80 px, right-aligned in two phrases, over a 60 px Charcoal strip in the bottom crop band, and keeps the lower left (400 by 200 px) for the avatar | F4's 60 px crop bands; X refused a capture, so the footprint is the studio's box from estimated sizes; AL-49 repeats the tagline in the bio; the brand lines' table puts the tagline on a cover
- D4-xxx | The Instagram story is the 1,080 by 1,920 frame DR-268 held, carrying only words its S95 post carries, with a 540 px Charcoal band in the bottom zone | AL-45a (stories take no alt or caption); Meta's zones keep the bottom 672 px clear; a full 672 px band leaves Newsprint near 57 percent, under Rule 05.1
- D4-xxx | Profile frames on X and Instagram are the studio's estimates, labeled in their plate lines; Threads' frame uses the research lead's measures | F4 and F6: neither opened to a capture; F5 measured Threads at both widths

- D4-xxx | Both generators place the kit's frames only once the kit has drawn each application, and write nothing until then | Chapter 21's `Waiting` pattern: a placeholder for a plate the kit has not drawn would fail the strict build
- D4-xxx | Chapter 22 takes 11 rules in three groups with two extras; chapter 23 takes 10 rules in four groups for this chat's three channels | The brief's about 10 and about 3 to 4 a channel plus what they share; no rule does two jobs, and chat 14 appends 23.11 on

## Specs

The hand-overs live in `work/handoffs/phase-4/20261125_Chapter-22-23-Specs.md`:
- **DD-1 ready, 00:38 UTC.** Chapter 22, sections 0 to 7: rules for every application (0), the applications A22 to A29 and their views (1), Substack's settings and the identity pictures (2: logo, wordmark, cover placeholder, colors and fonts, email banner, share image with its crops, welcome page, the two welcome emails), a post (3: opener, heads and divider, the end, the chart still S28 at 343 px exported 1,456 px wide), the working email (6: constraints, order, the ask and the panel, S29, the dark treatment, slots, views) and the checks (7).
- **DD-2 ready, 00:42 UTC.** Chapter 23, sections 8 to 14: applications A30 to A37 (8), the avatar's circles (9), X (10: header, profile, posts, the four squares, the link card), Threads (11), Instagram (12: the profile and grid, S95's card, the six slides, the story), the one-figure card (13), the checks (14).
- **Rule plan, 00:44 UTC.** Section 15: chapter 22 at 11 rules in three groups with two extras and an opener; chapter 23 at 10 rules in four groups, open for chat 14's channels.

## Words for

**Turn 1 done, 00:54 UTC.** Both generators are written and run clean with `--check` under the lock (chapter 22 at 00:49 UTC: 11 rules, 12 specimens built, 13 waiting for the kit; chapter 23 at 00:53 UTC: 10 rules, 11 specimens built, 10 waiting). They write nothing until the kit has drawn every application they place (`Waiting`, chapter 21's pattern). Every word below is my draft under chapter 02's rules; the editor's turn rewrites them in place. Facts (the docket, the charts' titles, alts, measure lines and source lines, the figures and dates) are read from their files and checked, so the editor changes words around them, never the facts.

**`work/build/scripts/phase-4/phase4_ch22_build.py`, the WORDS section:**
- `W`: `title` (fixed), `instruction` (fixed by the architecture map), `intro`, `groups` (three: their titles and lines), `opener_alt`, `opener_caption`, `related_chapters`, `sources`.
- `FRAME`: the words the kit prints on Substack's own parts in a frame (`substack_nav`, `substack_buttons`, `substack_byline`, `substack_form`, `substack_footer`, `substack_ground`, `estimate`, `illustrative`).
- `PAGES['A22']`, `['A23']`, `['A25']`: `alt` only (the platform takes none from us; the guide's frame names them).
- `PAGES['A26']`, the post: `title` (typed; "and" for a hinge), `subtitle`, `kicker`, `lead`, `section_head`, `body`, `table_link`, `step` and `ask` (both stand-ins until R-3 names a dated step), `signoff` (the tagline, fixed). `evidence`, `chart_title`, `measure`, `alt` and `caption` are S28's, read from its spec and sidecar.
- `PAGES['A27']`, the share image: `kicker`, `headline` (two lines; `{B}` marks ampersand B; each phrase 582 px or less at 80 px, which the kit measures).
- `PAGES['A28']`: `alt`, `description` (the reader promise, fixed), `skip` (25 characters or fewer), `free` (`subject`, `heading`, `body`, `signoff`), `imported` (`subject`, `heading`, `body`, `signup_place`, `signoff`), `not_used`.
- `PAGES['A29']`, the working email: `subject`, `preview`, `date`, `web_link`; `lead` (`kicker`, `headline`, `dek`, `table_link`, `body`, `link`; `evidence`, `chart_title`, `measure`, `alt`, `source` are S29's); `last` (`kicker` fixed, `headline`, `record`, `panel_label`, `panel_fact`, `step`, `ask`; the docket's facts are read); `footer` (`tagline` fixed, `why`, `signup_place`, `sender`, `postal_address`, `unsubscribe`, `preferences`); `images` (alts); `plain`; `illustrative`.
- `R['22.1']` to `R['22.11']`: `title`, `rule`, `why`, `basis`, `specs`, `builders`, `correct_caption`, `correct_alt`, `failure_caption`, `failure_alt`, then the words drawn in failure plates: `fail_buttons` (22.1, 22.5), `fail_head` (22.5), `fail_token` (22.10), `fail_lines` (22.11).
- `EXTRA_COVER` (`label`, `caption`, `alt`, `words`), `EXTRA_FILES` (`label`, `caption`, `head`, `alt`, `apps`, `size_words`), `VIEW_WORDS` (the line over each row of frames).

**`work/build/scripts/phase-4/phase4_ch23_build.py`, the WORDS section:**
- `W`: `title` (fixed), `instruction` (fixed), `intro`, `groups` (four), `opener_alt`, `opener_caption`, `related_chapters`, `sources`.
- `FRAME`: the words on X's, Threads' and Instagram's own parts in a frame.
- `PROFILE`: `name`, `handle` (Illustrative), `bio` for each platform (X's repeats the tagline, AL-49; each within R-6's limit), `address` (Illustrative).
- `PAGES['A30']`: the header's two tagline lines (fixed words, the break is mine).
- `PAGES['A33']`: for `x` and `threads`, `kicker`, `headline` (two lines; B joins them), `counts`, `context`, `alt_short`, `post`; `figure` and `source` are read from S17's and S84's files.
- `PAGES['A34']`: S95's own `post` and `alt` (read).
- `PAGES['A35']`: `kicker`, `headline`, each slide's `name` and `what` (the dates, the vote and the law's number are read), `place`, `step_place`, `post`; `finding` and `source` are read.
- `PAGES['A36']`: `kicker`, `headline`, and the two figures' words (the figures must match S95's post).
- `PAGES['A37']`: `post`, `link_words`.
- `R['23.1']` to `R['23.10']`: the same keys as chapter 22's, then `table_head`, `fail_alt`, `fail_post` (23.3) and `fail_words` (23.7).
- `VIEW_WORDS`.

**To look at first:** the post's `step` and `ask` (R-3); the hinge headlines on the share image, the one-figure cards, the slides and the story (each a rule joined to its result, Rule 04.3; I wrote "Ten Congresses & their laws.", "The federal floor & the state rates.", "A Senate vote & four months." and "State prisons & their rates.", each line measured under 952 px at 110 px from the chart kit's metrics (the longest, "& the state rates.", 822 px), and the third needs the editor's hand); the bios against R-6's limits; the email's subject and preview; the welcome emails; every alt against AL-45's two lengths; X's post words against 280 characters with a link at 23 (AL-46).

**Run:** `flock /tmp/claude-0/-home-user-Dustin-s-Command-Center/8ef25629-e16e-52f8-8c11-3387b872b013/scratchpad/c13b/build.lock python3 -I work/build/scripts/phase-4/phase4_ch22_build.py --check` (and `phase4_ch23_build.py`), then the kit if `FRAME`, `PROFILE` or `PAGES` changed (Engineer S's run order), then the strict build. The generators' checks fail on an em dash, an en dash, a straight quote and the listed filler words in every word, the kit's words included.

## Done

- 00:15 to 00:31 UTC: read the role file, CLAUDE.md, chapter 02's writing rules, the brief, the platform specifications (sections 2 to 5 and 12), DR-329 to DR-345, the Master Brief's sections 3, 6 and 18, chapter 20's specs and generator, the kit's A01 spec and its share-image, social-post and video-frame renderers, and the approved rules the applications build on (Rules 01.21, 02.23, 02.24, 03.1 to 03.8, 04.1 to 04.8, 05.1, 05.3, 06.2, 06.3, 06.9, 07.1 to 07.6, 08.1, 08.2, 12.1 to 12.4, 13.1, 13.2, 14.13, 14.141, 16.3, 16.7, 16.8). Read F1 to F8 and AL-25 to AL-52 at 00:31 UTC.
- 00:33 UTC: measured the chart kit's own drawings at 343, 358, 520, 728 and 952 px in Node (`chart_parts()` from `renderers/video-frame.mjs`, no browser) for S58, S29, S28, S20, S17, S62, S24 and S84, which chose S28 for the post and S29 for the email.
- Created `work/handoffs/phase-4/20261125_Chapter-22-23-Specs.md`: sections 0 to 7 (DD-1, ready 00:38), 8 to 14 (DD-2, ready 00:42), 15 (the rule plan, 00:44).
- Created `work/build/scripts/phase-4/phase4_ch22_build.py` (turn 1): 11 rules, the opener, two extras, 25 plates (12 drawn here, 13 placing the kit's frames), `--page-words` for A22 to A29.
- Created `work/build/scripts/phase-4/phase4_ch23_build.py` (turn 1): 10 rules, the opener, 21 plates (11 drawn here, 10 placing the kit's frames), `--page-words` for A30 to A37.
- Neither generator has written a chapter, specimen or manifest file: both wait for the kit, so no chapter's bytes moved.

## Requests

- **R-1, research lead (through the main session):** on a live Classic publication at 1440 and 390 px, the drawn box of the header's wordmark and logo (and the logo's corner shape), a post title's size and face, the Cover layout's drawn box and crop, the welcome page image's drawn size; and in a Substack test email, if one can be sent, the banner's drawn width at desktop and phone. Each has a stand-in in DD-1 (sections 2.1, 2.2, 2.3, 2.5, 2.7, 3.5).
- **R-2, research lead:** the faces on Substack's Classic font list for Post titles, Body and Section titles: does it hold Inter and Inter Tight? (DD-1 section 2.4.)
- **R-3, research lead and editor:** a real, dated step for the end of the Substack post on S28 (civic and social organizations), in its own domain (D10) or naming no domain chapter 22 does not already use, so Rule 01.9's count holds (DD-1 section 3.3).
- **R-4, data lead (when started):** rulings on S28 drawn at 343 px on Newsprint with its source line (the post's still, exported 1,456 px wide), and S29 at 343 px on Newsprint and on Charcoal with its source line (the email's, exported 1,104 px wide). Both by the kit's own `K.draw`, nothing redrawn (DD-1 sections 3.4 and 6.4).
- **R-6, research lead:** each platform's limits for the display name and the bio on X, Threads and Instagram (DD-2 sections 10.2, 11 and 12.1); the editor writes to them.
- **R-7, research lead:** a row `x.post_portrait`, 1,080 by 1,350 (4:5), inside X's "between 2:1 and 3:4" (F4, search result), so `check-dimensions.py` checks X's single-image card; and a row for X's four-image squares (1,080 by 1,080, the studio's), if the research lead agrees (DD-2 sections 10.3 and 14).

- **R-8, data lead (when started):** rulings on chapter 23's charts and figures: S95's card at both crops as the kit draws it (Instagram, A34), S62's record as six slides and four squares (A35), the figures on the one-figure cards from S17 (274 public laws) and S84 (30 states and DC) (A33), and S95's two figures on the story (A36) (DD-2 sections 8 to 13).
- **R-5, Engineer S:** `share-image.mjs` draws Substack's card (DD-1 section 2.6) as a second layout beside A09's, once Engineer A writes item 2 done; A09 itself does not change.

## Not fixed

| Code | Source | Where | What is wrong | Suggested fix | Why not made | Status |
|---|---|---|---|---|---|---|

## Tested

- `phase4_ch22_build.py --check` under the lock, 00:49 UTC: exit 0; the 12 plates it draws pass `Ctx.spec()`'s checks (no heading or landmark, no dash, no literal color, no px font size) and every word passes `check_copy()` and `check_chapter()`; 13 plates wait for the kit, as they should.
- `phase4_ch23_build.py --check` under the lock, 00:53 UTC: exit 0; 11 plates built, 10 waiting. The facts it reads held: the 118th Congress's 274 public laws, the fewest of the ten charted; 30 states and DC above $7.25 on January 1, 2024, and 14 and DC in 2010; S. 146's four dates, the House vote of 409 to 2 and Public Law 119-12.
- `--page-words all` on both: each prints JSON for its applications.
- The chart kit's drawings of S28 (343 by 151 px at 343), S29 (338), S58 (332), S20 (280), S17 (442), S62 (528), S24 (2,115) and S84 (1,091), all with 0 faults, in Node.
- Text widths for the share card's kicker and headlines, X's tagline and the slides, from the chart kit's own metrics (`metrics.js`, Inter and Inter Tight advances, no kerning).

## Not tested

- No browser opened: no plate, frame or export of chapters 22 and 23 exists yet, so nothing was captured or measured on pixels. Every "Shares to expect" in the specs is my estimate by area.
- The text widths are from advance widths without kerning; the kit's own layout in Chromium decides.
- Substack's live pages: the wordmark's, logo's and cover's drawn sizes, a post title's face and size, the welcome image's size and the email banner's width (R-1); Substack's font list (R-2).
- X's and Instagram's profiles: not measured (F4, F6); every position in their frames is an estimate, labeled so.
- The strict build: not run, since neither generator wrote a file and no chapter changed.
