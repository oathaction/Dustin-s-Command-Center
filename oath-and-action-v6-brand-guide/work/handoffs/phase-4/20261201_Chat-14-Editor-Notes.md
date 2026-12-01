# Chat 14, editor's notes

Editor (oa-editor), chat 14, December 1, 2026. Part A first: QC13b-2, the places in chapters 22 and 23 where reader text says "the studio" (the brief's section 3.2). Part B's words for chapter 23's new channels come later, in turns with the design director.

Started 20:01 UTC. Read: my role file, `CLAUDE.md`, chapter 02's writing rules, the chat 14 brief, handoff V37 sections 1 to 3, the decision log's chat 13b section to D4-736 (DR-348 to DR-352 among them), the register's chat 13b section and the quick check's `codes` entry. Engineer Q's notes held no diagnosis when I finished (20:08 UTC), so I traced each hit myself.

## Where the 46 hits come from

I counted "the studio" on the page of record the main session built at 19:53 UTC (`c14/main/guide.html`): 46, the check's count exactly. Every one comes from a word field in the two chapter generators. None comes from a renderer, a spec or the platform specifications JSON.

- Live text in the chapter JSON, 15: the basis lines of Rules 22.2 to 22.6, 22.11, 23.1, 23.6 and 23.10; the spec rows of Rules 23.4, 23.6 and 23.8; chapter 23's opening paragraph; and one source line in each chapter.
- Inside the kit's plates, 31: the frames' status label, `FRAME['estimate']`, which the tags of A22, A25, A27, A30, A31, A32, A35 and A37 append; A30's footprint overlay label; and the view alts of A22 (`x-sizes`, `instagram-sizes`), A27 (`crops`), A30 and A32 (`profile-1440`, `profile-390`) and A35 (`x-grid`), which the frames carry as names.
- The renderers hold "the studio" only in stand-in strings they use when the generator gives no words, and the generators give words for every one. Those stand-ins are under "Words for" below.
- No generator or renderer prints the platform specifications JSON's notes, so it needs no words from me.

## Routine calls

- D4-xxx | The frames' status label reads "our estimate, not measured" in both generators (`FRAME['estimate']`) | The brief's section 3.2 and house rule H11 (the guide speaks as we and our), as chapters 16 and 20 do; the label keeps D4-679's two facts and changes only whose estimate it names
- D4-xxx | "the studio’s drawing" in the four profile alts of A30 and A32 becomes "as we drew it" | Read aloud, "as we drew it" says the same fact, a drawing and not a capture, the way a person would say it; chapter 16 writes "We drew the 0:08 and 0:30 frames"
- D4-xxx | Rule 22.11's basis reads "Our standard, set by our accessibility lead" | The same two facts, whose standard and who set it, in the guide's voice; approved chapters repeat "our" in one basis line ("approved by our founder and editor … our choice of the three sizes")
- D4-xxx | Chapter 23's opening says "elsewhere we give our estimate and label it so" | The sentence already speaks as "us" and "we" in its first half, so the second half now keeps one voice
- D4-xxx | The manifest notes of `s-23-4-correct` and `s-23-8-correct` say "our estimate" too | They print only as a fallback caption on the proofs page, where neither specimen sits, so no reader meets them today; one voice in the file costs nothing and keeps a later fallback clean
- D4-xxx | The renderers' stand-ins and the specs' `plate_line` go under "Words for", unedited | Neither reaches the guide page (the generator's words replace the stand-ins; `plate_line` prints on the kit's own plate page), and both files belong to another owner
- D4-xxx | I proved the kit's redraw in my scratch only (`--plates`, `--exports` and `--out` in my folder), and wrote no plate or export in the repository | The plates and exports are the kit's output, which the engineer redraws in its turn
- D4-xxx | DQ-6's alts name each step's state in chapter 11's words, "done" and "never happened"; slide 1's alt gives steps 2 and 3 their state through the slide's own printed line, so it is said once | Rule 11.2's words and A-5; the alt of a slide that prints the line need not say it twice
- D4-xxx | A38's cue list opens with the printed question read over the title frame for three seconds, then the host's line "Here is what citizens told the Census Bureau after the 2020 and 2024 elections."; every later line keeps chapter 16's words | AL-60 asks every word on a title frame spoken and held three seconds; chapter 16's 0:02 line would repeat the question in other words
- D4-xxx | One cue list serves both shapes of the video, every line 34 characters or fewer | AL-57 asks one list with the same words and times; lines that fit the tall frame fit the wide one
- D4-xxx | The end frames carry chapter 16's step, "Check your registration with your state’s election office.", with no date until the research lead finds a dated one | Rule 02.24 asks a date; no real, dated step on the video's subject was found today, and no date is invented
- D4-xxx | S76's LinkedIn card post carries no address, and Rule 23.24 says a post that exists to send readers to our page carries the link alone | DD-4d's "link last" on the card post and Rule 23.24's failure (an address in an image post) would show one form passed and failed on the same page
- D4-xxx | S76's card takes the hinge headline "House campaigns & their money." and S18's document "The top fifth & the bottom fifth." | The form of the chapter's other cards ("Ten Congresses & their laws."); neither uses a word DL14-7's or DL14-8's lists bar
- D4-xxx | TikTok's photos 3 and 4 stay apart | One says what the change means, the other what the 2025 average leaves out: two thoughts (AL-50)
- D4-xxx | LinkedIn's About text gives the mission and the voice line, and every channel's bio or description opens with the tagline | The brand lines' table puts the mission and the voice line on the About page and the tagline at a video's last frame; X's header and bio set the tagline's form (Rule 23.4)

## Words for Engineer Q: DQ-6, each step's state in the alts

The design director's DQ-6 (20:20 UTC): A35's slides and A32's grid cells stay as signed off, and every alt that describes the tracker names each step's state in chapter 11's words. Chapter 11 calls the states "done", "now", "not yet", "never happened" and "stopped", and gives "Step 2, Hearing: never happened." as its example. "Struck through" leaves every alt. All fields are in `work/build/scripts/phase-4/phase4_ch23_build.py`, which Engineer Q holds; I read its working copy at 20:36 UTC and edited nothing. The facts do not change: the tracker still shows six numbered steps, with 1, 4, 5 and 6 done and 2 and 3 never happened.

1. **`_TRACKER`** (module level; `_slide_alts()` puts it at the top of slides 2 to 5 and squares x-1 to x-4). Replace the whole string with:
   `'the bill’s path as six numbered steps: steps 1, 4, 5 and 6 done; steps 2 and 3, the hearing and the committee vote, never happened'`
   Slide 2 then reads: "At the top, the bill’s path as six numbered steps: steps 1, 4, 5 and 6 done; steps 2 and 3, the hearing and the committee vote, never happened. Filed. Step 1 of 6 · January 16, 2025. S. 146, the TAKE IT DOWN Act, was introduced in the Senate. The band at the foot reads Record: Congress.gov, S. 146, 2025, and Slide 2 of 6, beside the lockmark." (The date comes from `STEPS['filed']`, as now.)
2. **`full['slide-1']` in `_slide_alts()`**, which `PAGES['A35']['alt']` also takes. Slide 1 prints `_A35_NEVER` under the tracker, so `_TRACKER` there would say "never happened" twice in a row. Add one constant and change the f-string:
   `_TRACKER_DONE = 'the bill’s path as six numbered steps, with steps 1, 4, 5 and 6 done'`
   `full['slide-1'] = (f'{_A35_KICKER[0]}{_A35_KICKER[1]}. {h} Under the headline, {_TRACKER_DONE}, then the line: {_A35_NEVER} The band at the foot reads {_A35_RECORD}, and Slide 1 of 6, beside the lockmark.')`
   It reads: "Tracker · Congress. A bill in January and a law by May. Under the headline, the bill’s path as six numbered steps, with steps 1, 4, 5 and 6 done, then the line: Steps 2 and 3, the hearing and the committee vote, never happened. The band at the foot reads Record: Congress.gov, S. 146, 2025, and Slide 1 of 6, beside the lockmark." The printed line gives steps 2 and 3 their state once, in the slide's own words. If the accessibility lead wants the picture's state for 2 and 3 named apart from the line, use `_TRACKER` here as well and accept the echo.
3. **`PAGES['A35']['view_alts']['x-grid']`**, whole:
   `'X’s four-picture post as a two by two grid, each square cut to its centered 2:1 band, our assumption: each cell keeps the tracker row, with steps 1, 4, 5 and 6 done and steps 2 and 3 never happened, and the step’s name, number, date and what happened.'`
4. **`PAGES['A32']['view_alts']['profile-1440']`**, whole:
   `'Oath & Action’s profile on Instagram at a 1440 px window, as we drew it: the avatar in a 150 px circle, the handle and the address labeled Illustrative, the name typed by Instagram, the bio, Instagram’s buttons as a labeled box, then a grid of four posts, each cut to its centered 3:4: the carousel’s first slide, whose tracker shows steps 1, 4, 5 and 6 done and steps 2 and 3 never happened; the prison rates card; the laws card; and the minimum wage card.'`
5. **`PAGES['A32']['view_alts']['profile-390']`**, whole:
   `'Oath & Action’s profile on Instagram at a 390 px window, as we drew it: the avatar in a 77 px circle, the handle and the address labeled Illustrative, the name typed by Instagram, the bio, Instagram’s buttons as a labeled box, then a grid of four posts, each cut to its centered 3:4: the carousel’s first slide, whose tracker shows steps 1, 4, 5 and 6 done and steps 2 and 3 never happened; the prison rates card; the laws card; and the minimum wage card.'`
6. **No change:** `_A35_SHORT` and `PAGES['A35']['alt_short']` name no tracker; slide 6 has none; `_A35_NEVER` is the slide's printed line and stays word for word (SO-5).
7. **Terminology, low, in the same turn or mine:** `R['23.7']['specs']`, the "Tracker" row says "steps that never happened struck through". Chapter 11 says such a step "keeps its number under a slash". New value: `'The guide’s six-step bill tracker at the record’s end, steps that never happened under a slash and none marked now, drawn at 2.769 times its 390 px layout'`.
8. **Renderer stand-ins, low** (`work/build/app-kit/renderers/social.mjs`; used only when the generator gives no alt): `trk_words` in the slides' loop, new value `' Under it, the bill’s path as six numbered steps: steps 1, 4, 5 and 6 done; steps 2 and 3, the hearing and the committee vote, never happened.'`; and in the x squares' alt stand-in, replace "Above it, the bill’s path as six numbered steps: 1, 4, 5 and 6 done; 2 and 3 struck through as steps that never happened." with "Above it, the bill’s path as six numbered steps: steps 1, 4, 5 and 6 done; steps 2 and 3 never happened."

DQ-6 words for Engineer Q: done, 20:36 UTC.

## Draft for chapter 23's new rules

Drafted 20:36 to 20:53 UTC from DD-4 (DD-4a to DD-4e, read at 20:34 UTC), the accessibility lead's AL-53 to AL-71, the data lead's DL14-1 to DL14-12, the research lead's F1 to F7, the design director's rulings DQ-1 to DQ-6, chapter 16's Rules 16.10 to 16.13 and its S04 script (`phase4_ch16_build.py`), and the specs of S04, S18, S20, S24 and S76. These are drafts for `phase4_ch23_build.py`'s word fields; I place them in my turn, after the design director's layout turn, when the main session says so. The key names follow DD-4 and the design director's "Words for"; where the engineer names a key differently, the words move to it unchanged.

Every figure below is one the generator reads from its chart's data, spec or sidecar with a stop (DL14-10). I typed each one here only to show the sentence, and checked each against the spec or the data lead's notes. Every whole source line is read from its spec or sidecar and never typed. `ADDRESS` and `HANDLE` are the generator's stand-ins (DR-302, DR-308), each printed with "Illustrative" beside it.

### Open items that shape these words

1. **The video's opening line (AL-60 against chapter 16's storyboard).** AL-60 asks that every word on the title frame be spoken while it shows, for 3 seconds or more. Chapter 16's approved storyboard shows the title frame at 0:00 and cuts to the host at 0:02, who says "Which age groups told the Census Bureau they voted in 2024?", which leaves "reported" unspoken and gives the frame 2 seconds. My cue list has the voice read the printed question over the title frame from 0:00 to 0:03, and the host then says "Here is what citizens told the Census Bureau after the 2020 and 2024 elections." Every later line keeps chapter 16's words (checked by script). Chapter 16 stays as approved (D4-734), so for board 2 the two chapters' scripts differ at the opening; I list it under "Not fixed".
2. **The end frame's step has no date (Rule 02.24).** The step is chapter 16's own, "Check your registration", in one sentence with its place: "Check your registration with your state’s election office." Rule 02.24 asks for a date too, and a national video has no one date for 50 states' deadlines. I looked for a dated federal step on the video's subject in the Federal Register (20:37 to 20:38 UTC): the Election Assistance Commission's two open items, a technical committee meeting on December 15, 2026 and comments on its progress report form by December 9, 2026, are no step a viewer of this video would take. vote.gov refused our request (HTTP 403, 20:41 UTC), so I name no site. Requests: the research lead finds a real, dated step, written into the research notes so the generator reads it with a stop. Until then the frames carry the step above, while Rule 23.12's spec asks for a date, so rule and example disagree until it lands (Not fixed).
3. **The video is a plan.** We have not filmed it, so its script is ours and Dustin's spoken lines are invented quotes from a real person. Rules 23.11 to 23.14's plates carry the Illustrative label, as chapter 16's video plates do (the layout's flag), and the transcript and descriptions print it beside the date and the address. The figures are real and carry S04's source line.
4. **Naming the speaker (AL-57).** I name Dustin at the first cue, where he speaks over the title frame. From 0:08 he speaks over the chart, the same voice the viewer saw on camera a moment before, and the cues keep chapter 16's words with no name. AL-57 says a speaker who is "off screen, or changes" is named; the accessibility lead rules whether the narrator over the chart needs "Dustin Cathcart:" again. If so, cue 4 becomes "Dustin Cathcart: Citizens 18 to 24" over "reported voting at 47.7 percent,", and cue 5 takes "down 3.7 points from 2020." (the times hold).
5. **Version B's whole line in the captions (DR-350, DL14-5).** Cues never overlap (AL-57), and from 0:08 to 0:50 the spoken cues fill the time the chart shows. So the whole source line can reach version B's captions file only if the voice reads it, which adds about 25 seconds, or if the description and the transcript carry it alone. The accessibility lead and the data lead rule; my split of the line at its own commas and periods is under A38 below, for board 2 only.
6. **Links in LinkedIn posts (Rules 23.22 and 23.24).** DD-4d gives S76's card post "the link last", and Rule 23.24's failure is an image post with an address pasted in its words. Both on one page would show the same form passed and failed. So S76's post carries no address, and Rule 23.24 says when a post exists to send readers to our page, it carries the link alone. The document post keeps its link, which reaches the readable version (AL-68), and Rule 23.23 says so.
7. **Limits not read today:** YouTube's channel description, TikTok's bio, LinkedIn's post and its company page's tagline field. Each draft is short; the research lead confirms.

### The chapter's words

**`W['intro']`**, both paragraphs:
- "This chapter sets how Oath & Action posts on X, Threads, Instagram, YouTube, TikTok and LinkedIn, and how our video frames sit inside each app. Each platform shows a post inside its own buttons and crops, so every rule here starts from where a platform cuts or covers a picture. Where a public page opened to us we measured it, and elsewhere we give our estimate and label it so."
- "One card at 1,080 by 1,350 px posts whole on X, Threads, Instagram and LinkedIn, so most posts are drawn once, and one video runs in two shapes, 1,920 by 1,080 and 1,080 by 1,920. Every figure in this chapter is real and carries its source. Our handle, our web address and the video’s script are stand-ins, each labeled Illustrative beside it."

**`W['groups']`**: the first group's line changes, and four groups follow.
- ('23.1', 'What the platforms share', 'One avatar on all seven, one card size for X, Threads and Instagram, and two alts for every picture, with its words carried again in the post.')
- ('23.11', 'Video frames', 'Title, chart, host and end frames at 1,920 by 1,080 and 1,080 by 1,920, every word clear of each app’s buttons and of the captions.')
- ('23.15', 'YouTube', 'A banner in the band every screen shows, and a thumbnail and a Shorts cover that say only the video’s question.')
- ('23.18', 'TikTok', 'The title frame as the cover, and a carousel a photo at a time with its words in the description.')
- ('23.21', 'LinkedIn', 'Two covers, one card at 4:5, a tagged document and a link card.')

**`W['related_chapters']`**: add ('02', 'One step with its date at the end of every piece (Rule 02.24), and the tagline word for word.') and ('12', 'L8, the monogram that signs a corner of every video frame (Rule 12.3).'); chapter 16's line becomes ('16', 'The video’s question, captions, transcript and card (Rules 16.10 to 16.13), and the generated-image labels each platform takes.').

**`W['sources']`**, after the existing lines:
- "Source: YouTube Help, the pages on channel branding, thumbnails, video sizes, Shorts, end screens, titles and descriptions, and caption files, read December 1, 2026; our measures of a public YouTube channel at 1440, 1024 and 390 px windows, December 1, 2026. Behind Rules 23.1 and 23.11 to 23.17."
- "Source: TikTok’s ads help center on in-feed ads and its creative templates, and TikTok for Developers, the content posting pages, read December 1, 2026; our measure of a public TikTok profile, December 1, 2026. TikTok’s support center showed no text to our reader. Behind Rules 23.1, 23.11 and 23.18 to 23.20."
- "Source: LinkedIn Help, the pages on profile photos and cover images, Page logos and covers, image, document, link and video posts, and caption files, and LinkedIn’s developer pages on images and documents, read December 1, 2026; our measure of a public company page, December 1, 2026. A personal profile would not open to us. Behind Rules 23.1, 23.11 and 23.21 to 23.24."
- "Source: European Broadcasting Union, EBU R 95, “Safe areas for 16:9 television production”, version 1.1, June 2017, and ITU-R BT.1848-1, October 2015, read December 1, 2026; the vertical safe zones in Google’s Shorts ad overlay, TikTok’s in-feed ad template and Meta’s ads guide for Reels, read December 1, 2026. Behind Rules 23.11 to 23.14."
- "Source: W3C, Understanding pages for WCAG 2.2’s criteria 1.2.1, 1.2.2, 1.2.3, 1.2.5, 1.4.2, 2.2.2 and 2.3.1, and the PDF techniques PDF1, PDF3, PDF9, PDF16 and PDF18, retrieved December 1, 2026. Behind Rules 23.11 to 23.14 and 23.23."
- `S04['source']` + " The video."; `S20['source']` + " TikTok’s carousel."; S18's sidecar line + " LinkedIn’s document."; `S76['source']` + " LinkedIn’s card."

**`PROFILE`**, new entries (the `LIMITS` check gains a row for each limit once the research lead reads it):
- `bio['youtube']`, the channel's description: "A country that answers to its people. We explain how a decision is made and give you a practical way to take part. Each video answers one question from the public record, names its source and links its transcript." It opens with the tagline, which the banner shows (AL-66); 217 characters.
- `bio['tiktok']`: "A country that answers to its people." (37 characters). If TikTok's limit allows, the reader promise follows, as on Threads.
- `linkedin_tagline`, the company page's tagline field: "A country that answers to its people."
- `linkedin_about`, the company page's About text, which the brand lines' table gives the mission and the voice line: "Our mission: “Help people understand and improve the rules that shape their lives.” We’ll explain the rules and track what happens to them. When a decision is coming, we’ll connect you with the people making it, so you can act in time."
- `linkedin_headline`, Dustin's: "Founder and Editor, Oath & Action".

### Rule 23.1, rewritten for seven platforms

- `title`: "Use one avatar on every platform: B on the Charcoal tile, whole inside the circle or square each app cuts."
- `rule`: "Upload ampersand B on the Charcoal tile, a full-bleed square at 1,080 px, to X, Threads, Instagram, YouTube and TikTok, the same file Substack takes as our logo, and use it as YouTube’s watermark, the small mark YouTube can show over a landscape video. YouTube’s profile picture takes the same drawing at 800 by 800 px, our upload size, and LinkedIn’s company logo takes it at 400 by 400 px, the size LinkedIn recommends. Each app cuts its own circle, or LinkedIn its square, and B stays inside it, so the one drawing reads at 32 px beside a post and at 172 px on a profile."
- `why`: "A reader who meets us on seven platforms sees one mark. B alone stays readable at the small sizes a feed draws an avatar, where a lockup’s words would not."
- `basis`: "Rules 03.7 and 04.7; the avatar our founder and editor approved on November 7, 2026; our measures of Threads’ avatar, November 25 and 28, 2026, of Substack’s logo, November 28, 2026, and of YouTube’s, TikTok’s and LinkedIn’s, December 1, 2026; YouTube Help and LinkedIn Help, read December 1, 2026"
- `specs`, the existing rows kept and four added after "Substack":
  - ('YouTube', '160 px on a channel page at 1440 and 1024 px and 72 px at 390 px (measured); 98 px, the size YouTube states; uploaded at 800 by 800 px')
  - ('Watermark', 'The 1,080 px file; YouTube shows it on landscape videos only and does not say where')
  - ('TikTok', '172 px on a profile at 1440 px and 140 px at 390 px (measured)')
  - ('LinkedIn', 'A square tile, 128 px on the company page, 64 px and 48 px in its lists (measured); uploaded at 400 by 400 px, opaque, so LinkedIn never sets it on White')
- `correct_caption`: "The avatar cut to each app’s circle or LinkedIn’s square, at the sizes Threads, YouTube, TikTok and LinkedIn draw it and the sizes we estimate for X and Instagram."
- `correct_alt`: "Ampersand B on a Charcoal tile at 17 sizes: in circles for Threads, X, Instagram, YouTube and TikTok, and as a square for LinkedIn."
- `failure_caption` and `failure_alt`: unchanged.

**A22's new views** (`PAGES['A22']`). Each tag gives the size, B's drawn height (the generator computes 58 percent of the size) and its basis:
- `view_alts['youtube-sizes']`: "The logo cut to a circle at 160, 98 and 72 px: YouTube’s channel page on a desktop, the size YouTube’s help page states, and the channel page on a phone."
- `tags['youtube-sizes']`: "160 px, B 92.8 px tall: YouTube’s channel page on a desktop, measured December 1, 2026"; "98 px, B 56.8 px tall: the size YouTube’s help page states"; "72 px, B 41.8 px tall: YouTube’s channel page on a phone, measured December 1, 2026".
- `view_alts['tiktok-sizes']`: "The logo cut to a circle at 172 and 140 px, the sizes measured on TikTok’s profile at a 1440 px window and a 390 px window."
- `tags['tiktok-sizes']`: "172 px, B 99.8 px tall: TikTok’s profile at a 1440 px window, measured December 1, 2026"; "140 px, B 81.2 px tall: TikTok’s profile at a 390 px window, measured December 1, 2026".
- `legend['tiktok-sizes']`: (1) "The circle TikTok cuts on a profile." (2) "The smaller circle TikTok’s ads template asks a brand’s mark to stay inside, 66/98 of the width. It binds ads; a profile shows the full circle, where B stays whole."
- `view_alts['linkedin-sizes']`: "The logo as a square tile at 128, 64 and 48 px, the sizes measured on LinkedIn’s company page, its sign-in prompt and its list of affiliated pages."
- `tags['linkedin-sizes']`: "128 px, B 74.2 px tall: LinkedIn’s company page, measured December 1, 2026"; "64 px, B 37.1 px tall: LinkedIn’s sign-in prompt, measured December 1, 2026"; "48 px, B 27.8 px tall: LinkedIn’s list of affiliated pages, measured December 1, 2026".

### Group 5, the video frames

**Rule 23.11**
- `title`: "Keep a video frame’s words inside the area every app leaves clear, and leave the caption zone to the captions."
- `rule`, two paragraphs:
  - "Set every word and mark of a video frame inside its safe area, the part of the frame no app’s buttons or crops cover. On a 1,920 by 1,080 px frame, that is the graphics-safe area of EBU R 95, the broadcast standard: 96 px in from each side and 54 px from the top and foot. On a 1,080 by 1,920 px frame, it takes on each side the largest margin YouTube, TikTok or Instagram publishes for vertical video, which YouTube calls Shorts and Instagram calls Reels: 288 px at the top, 672 px at the foot, 120 px at the left and 192 px at the right, with TikTok’s buttons at the right from 840 px down. LinkedIn publishes no figure."
  - "Leave the caption zone, the box where a player’s or an app’s captions land, to the captions alone, and lay the frame’s one Charcoal band under it, so captions in any style a viewer sets land on a dark ground. L8 signs the top right corner, the one mark outside the safe area."
- `why`: "A feed plays a video muted and lays its buttons and words over the frame’s edges. Captions cover whatever sits under them, and a viewer who reads captions needs every other word on the frame too."
- `basis`: "Rules 12.3 and 16.11; EBU R 95, version 1.1, June 2017; Google’s, TikTok’s and Meta’s ad safe zones, read December 1, 2026, which we use for organic posts; WCAG 2.2 success criterion 1.2.2"
- `specs`:
  - ('Landscape safe area', 'x 96 to 1,824, y 54 to 1,026; our words above the caption zone, to y 824')
  - ('Landscape caption zone', 'x 96 to 1,824, y 848 to 972, captions alone')
  - ('Player’s controls', 'y 972 to 1,080, our estimate, not measured')
  - ('YouTube’s watermark', 'x 1,632 to 1,824, y 780 to 972, kept clear, our estimate')
  - ('Vertical safe area', 'x 120 to 888, y 288 to 1,248; below y 840, x 120 to 780')
  - ('Vertical caption zone', 'x 120 to 780, y 1,128 to 1,248, captions alone')
  - ('Band', 'Charcoal, full bleed: from y 848 to the foot on a landscape frame; to y 1,248 on a vertical one, and Newsprint under it')
  - ('Captions', 'Inter 600 in Newsprint, two lines at most: 40 px on 46 px landscape, 37.5 px on 43.125 px vertical (Rule 16.11)')
  - ('Signature', 'L8, 96 px wide, 24 px in from the top and right edges (Rule 12.3)')
- `builders`: "Switch the safe areas on over each frame before you export it, then play the cut on a phone with captions on."
- `correct_caption`: "The title frame in both shapes with its safe areas showing: the question inside the area every app leaves clear, and the captions alone in their zone on the Charcoal band."
- `correct_alt`: "Two title frames on Newsprint, 1,920 by 1,080 and 1,080 by 1,920 px, each with the question Which age groups reported voting in 2024? in large type, L8 at the top right and the captions on a Charcoal band at the foot. The safe areas show: a dashed safe area, a solid caption zone, and on the tall frame a hatched box for TikTok’s buttons."
- `failure_caption`: "<strong>Fails Rule 23.11.</strong> The question sits low, so its last lines fall in the caption zone, where the app’s captions cover them, and under TikTok’s buttons."
- `failure_alt`: "A tall title frame whose question runs down into the caption zone and under a box marked TikTok’s buttons, with the captions over its last line."
- `fail_words`: the question as A38 prints it; the captions, "Dustin Cathcart: Which age groups" over "reported voting in 2024?"; the box's words, "TikTok’s buttons".

**Rule 23.12**
- `title`: "End on the step, in large words the voice reads aloud, clear of YouTube’s end screen."
- `rule`, two paragraphs:
  - "Close every video on an end frame that holds the step in one sentence, with its date, its place and the way to take it, and under it the tagline, “A country that answers to its people.”, word for word. Say every word on the frame aloud while it shows, and hold it for three seconds or more, and a second for every three words."
  - "On a 1,920 by 1,080 px frame, leave the right part empty, x 1,152 to 1,824, for YouTube’s end screen, the up to four elements a creator places over a video’s last 5 to 20 seconds. Print no web address or handle on the frame; the description gives the step’s link in words."
- `why`: "YouTube’s end screen covers what sits under its elements, does not show in a phone’s web browser, and lets a viewer hide it, so the step has to stand whole in the frame’s words and the voice. A viewer who cannot see the frame hears every word on it."
- `basis`: "Rules 02.23, 02.24, 12.3 and 16.10; YouTube Help on end screens, read December 1, 2026; WCAG 2.2 success criterion 1.2.5"
- `specs`:
  - ('Step', 'One sentence with its date, its place and the way to take it (Rule 02.24): the title style at 112 px landscape, the section style at 82.5 px vertical')
  - ('Tagline', '“A country that answers to its people.”, broken after “answers”: 64 px landscape, 48.75 px vertical')
  - ('End screen', 'x 1,152 to 1,824, y 54 to 824, kept empty on a landscape frame')
  - ('On screen', '3 seconds or more, and a second for every three words')
  - ('Spoken', 'Every word on the frame')
  - ('Address and handle', 'In the description, in words; none on the frame')
- `builders`: "Read the end frame aloud at the cut’s pace, and time it."
- `correct_caption`: "The end frames in both shapes: the step and the tagline, each word spoken, and the wide frame’s right part left to YouTube’s end screen."
- `correct_alt`: "Two end frames on Newsprint, 1,920 by 1,080 and 1,080 by 1,920 px: L8 at the top right, the step Check your registration with your state’s election office. in large type, the tagline A country that answers to its people. under it, and captions on a Charcoal band at the foot. On the wide frame, the right part stays empty."
- `failure_caption`: "<strong>Fails Rule 23.12.</strong> The step sits in the right part, where a video from YouTube’s end screen covers its last words."
- `failure_alt`: "A wide end frame whose step sits at the right, half under a box marked A video YouTube suggests."
- `fail_words`: the step as A38 prints it; the box's words, "A video YouTube suggests".

**Rule 23.13**
- `title`: "Show a chart with its whole source line on screen, across the width the frame allows."
- `rule`: "Draw a chart in a video with the chart kit, as wide as the safe area allows, with no title, measure line or notes on screen, since the voice reads the finding. Set the chart’s whole source line under it for as long as the chart shows, and keep both clear of the caption zone and YouTube’s watermark. On a 1,920 by 1,080 px frame the chart spans the safe area’s whole 1,728 px; on a 1,080 by 1,920 px frame it runs 765 px wide, with the source line in a column 660 px wide on the band."
- `why`: "A figure without its source is a claim a viewer cannot check, and a video offers no page to scroll to. A viewer who pauses on the chart finds where its figures come from on the same frame."
- `basis`: "Rules 13.6, 14.141 and 16.10; EBU R 95; WCAG 2.2 success criteria 1.1.1 and 1.4.3"
- `specs`:
  - ('Chart', 'The chart kit’s own drawing, nothing redrawn; no title, measure line or notes on screen')
  - ('Landscape', 'Laid out at 800 by 450 px and drawn 2.4 times: the chart 720 px wide on the layout, 1,728 px exported, from x 96; its smallest word 31.2 px')
  - ('Vertical', 'Laid out at 576 by 1,024 px and drawn 1.875 times: the chart 408 px wide on the layout, 765 px exported, from x 120; its smallest word 24.4 px, 8.8 px on a 390 px phone')
  - ('Source line', 'The whole line, all six parts of Rule 13.6, under the chart')
  - ('Voice', 'Reads each figure, what it measures and whose source it is (Rule 16.12)')
- `builders`: "Pause the cut on each chart frame at a phone’s width and read the source line."
- `correct_caption`: "Chart S04, reported voting by age, across the whole safe area of the wide frame and at the top of the tall one, each with its whole source line on screen and the captions in their zone."
- the plate's line under the tall frame (DR-350; it names no board or code, so the check passes it): "A second tall frame, with a shorter line on screen and the whole line in the caption file and the description, is drawn for our founder and editor to choose between the two."
- `correct_alt`: "Two video frames of chart S04, reported voting by age in 2020 and 2024: the wide frame with the chart across its width and four lines of source under it, the tall frame with the chart at the top and its source line on the Charcoal band, each with captions at the foot."
- `failure_caption`: "<strong>Fails Rule 23.13.</strong> The chart shows with no source line, so a viewer who pauses on it cannot tell where 47.7 percent comes from."
- `failure_alt`: "A wide frame with chart S04 and captions, and no source line anywhere."
- `fail_words`: the captions of cue 4, as on `1920-s04`; S04's words come from the kit.

**Rule 23.14**
- `title`: "Name the host once, on a plate of its own, clear of the captions."
- `rule`: "The first time Dustin appears on camera, set “Dustin Cathcart, Founder and Editor” on an opaque Newsprint plate with a 1 px Charcoal edge, his name in Inter 600 and his title in Inter 400, above the caption zone and clear of YouTube’s watermark. Over footage, fit the captions’ Charcoal band to their lines, so the picture around them stays in view."
- `why`: "Words set on the footage itself would change contrast with every shot, and a plate in the caption zone sits under the player’s captions. A viewer meets the host’s name and role once, where nothing covers them."
- `basis`: "Rule 16.10; WCAG 2.2 success criteria 1.2.2 and 1.4.3"
- `specs`:
  - ('Words', '“Dustin Cathcart, Founder and Editor”, exactly')
  - ('Plate', 'Newsprint, opaque, with a 1 px Charcoal edge, padded 24 by 32 px exported')
  - ('Type', 'The name in Inter 600 and the title in Inter 400, Charcoal: 48 px landscape, 37.5 px vertical')
  - ('Place', 'Landscape: x 96, its foot at y 800; vertical: x 120, its foot at y 1,080, broken after the comma')
  - ('Captions over footage', 'On a Charcoal band as wide as the longer line plus 48 px')
  - ('Until we film', 'A frame that says Placeholder holds the camera’s place (Rule 16.8)')
- `builders`: "Pause on the host’s first shot and check that the captions and the watermark leave the plate whole."
- `correct_caption`: "The host frames in both shapes, a placeholder where the footage will go: the name plate on Newsprint above the captions."
- `correct_alt`: "Two video frames, each filled by a placeholder with crop marks that reads Placeholder and Dustin Cathcart on camera, from the chest up; L8 at the top right; a Newsprint name plate reading Dustin Cathcart, Founder and Editor; and captions on a fitted Charcoal band."
- `failure_caption`: "<strong>Fails Rule 23.14.</strong> The name plate sits in the caption zone, and the player’s captions cover the host’s title."
- `failure_alt`: "A host frame whose name plate sits at the foot, half covered by two lines of captions."
- `fail_words`: the name plate; the captions of cue 2.

**The extra after Rule 23.14, the caption files** (AL-57, AL-63, AL-71):
- head: "The caption files"
- line: "One list of cues runs through both shapes of the video. Each line breaks at a phrase, at 34 characters or fewer, so the same lines fit the tall frame and the wide one, and each cue shows for one to seven seconds at 20 characters a second or fewer."
- the cue list, live, as the WebVTT file sets it (the 18 cues under A38 below).
- four lines that open the files: "Open the caption file for the wide video, WebVTT"; "Open the caption file for the wide video, SubRip"; "Open the caption file for the tall video, WebVTT"; "Open the caption file for the tall video, SubRip".

### Group 6, YouTube

**Rule 23.15**
- `title`: "Set the banner’s words in the band every screen shows, inside YouTube’s safe area."
- `rule`: "Upload the banner at 2,560 by 1,440 px, and set the tagline in its middle band, the 413 px across the file’s width that YouTube shows in every web window we measured, inside YouTube’s own safe area of 1,544 by 423 px. Right-align it in two lines broken after “answers”, over a Charcoal strip at the band’s foot, and open the channel’s description with the same words."
- `why`: "YouTube shows the same band of the file at every web width and crops the rest. A banner takes no alt text, so its words must live in the description too."
- `basis`: "Rules 02.23 and 23.4; YouTube Help on channel branding, read December 1, 2026; our measures of a public channel at 1440, 1024 and 390 px windows, December 1, 2026; WCAG 2.2 success criterion 1.1.1"
- `specs`:
  - ('File', '2,560 by 1,440 px, 6 MB or less')
  - ('Web band', 'y 514 to 926 across the whole width, what every web window shows (measured)')
  - ('Word box', 'x 508 to 2,052, y 514 to 926: YouTube’s safe area cut to the band')
  - ('Tagline', 'The section style’s face at 131.3 px, right-aligned to x 2,028, two lines broken after “answers”')
  - ('Foot strip', 'Charcoal, the band’s last 56 px, carrying nothing')
  - ('On a TV', 'Not measured; a TV may show the whole file')
  - ('Description', 'Opens with the tagline, word for word')
- `builders`: "Look at the channel at a phone’s width and a desktop’s after you upload the banner."
- `correct_caption`: "The banner at true size with YouTube’s safe area and the web band over it, the band as three window widths draw it, and our channel on a phone and a desktop, with every place we did not measure labeled as our estimate."
- `correct_alt`: "A wide Newsprint banner with the tagline A country that answers to its people. at the right of its middle band, over a thin Charcoal strip; the same band at three widths; and two YouTube channel pages with the banner, the B avatar under it, our name and the handle labeled Illustrative."
- `failure_caption`: "<strong>Fails Rule 23.15.</strong> The tagline sits at the banner’s top left, outside the band YouTube shows on the web, so no computer or phone shows it."
- `failure_alt`: "A banner whose tagline sits in its top left corner, above a dashed band marked What the web shows."
- `fail_words`: the tagline in its two lines; the band's words, "What the web shows".

**Rule 23.16**
- `title`: "Make the thumbnail the video’s question in large words, and put nothing on it the title does not say."
- `rule`: "Set the video’s question on the thumbnail and nothing else, in the section style at 216.6 px on a 1,920 by 1,080 px layout, exported at 3,840 by 2,160 px, inside the safe area and out of the lower right corner, where YouTube prints the video’s length. Lay a Charcoal band across its foot. Use the same question as the video’s title, so the words beside the thumbnail say what it says. Leave charts and figures off it."
- `why`: "YouTube gives a thumbnail no alt text and prints the title beside it, so a word on the picture that the title lacks never reaches a screen reader. In a list YouTube draws the thumbnail at a fraction of its width, where no source line could be read beside a figure."
- `basis`: "Rule 16.10; YouTube Help on thumbnails, titles and descriptions, read December 1, 2026; WCAG 2.2 success criteria 1.1.1 and 1.4.3"
- `specs`:
  - ('File', '3,840 by 2,160 px from a 1,920 by 1,080 px layout; 50 MB or less')
  - ('Question', 'The section style at 216.6 px on the layout, balanced, three lines at most, its last line ending at y 776')
  - ('Band', 'Charcoal, y 864 to 1,080, carrying nothing')
  - ('Kept clear', 'The lower right 384 by 216 px, where YouTube prints the length, our estimate')
  - ('Title', 'The same question, 100 characters or fewer')
  - ('Left off', 'Any chart, figure, L8 or wordmark; YouTube prints our avatar and name beside every thumbnail')
- `builders`: "Look at the thumbnail at 360 px wide, the width a phone’s feed gives it, beside its title."
- `correct_caption`: "The thumbnail at true size, and at 360 px in a phone’s feed with YouTube’s title and channel line under it."
- `correct_alt`: "A Newsprint thumbnail with the question Which age groups reported voting in 2024? in large type over a Charcoal band, and the same thumbnail small in a phone’s feed above the video’s title and our channel’s name."
- `failure_caption`: "<strong>Fails Rule 23.16.</strong> The thumbnail carries a figure and its source line, which a phone’s feed draws far too small to read, and the title beside it says neither."
- `failure_alt`: "A thumbnail with a large 47.7% and a line of tiny type under it, shown small in a feed."
- `fail_words`: "47.7%"; "Citizens 18 to 24 who reported voting in 2024"; version B's short line, DL14-4 word for word (a real line, drawn too small to read).

**Rule 23.17**
- `title`: "Keep a Short’s cover inside the 4:5 box YouTube may cut it to."
- `rule`: "Draw the cover for a Short at 2,160 by 3,840 px from a 1,080 by 1,920 px layout, and set the question inside the centered 4:5 box, 1,080 by 1,350 px on the layout, with 64 px at each side. Lay the story’s Charcoal band (Rule 23.10) across its foot, so part of it falls inside the box too."
- `why`: "YouTube draws some vertical videos with a 4:5 thumbnail in its lists, and no page says where it cuts a 9:16 cover. Words inside the centered box survive the cut wherever it falls."
- `basis`: "Rules 23.10 and 23.16; YouTube Help on thumbnails, read December 1, 2026"
- `specs`:
  - ('File', '2,160 by 3,840 px from a 1,080 by 1,920 px layout; 50 MB or less')
  - ('4:5 box', 'y 285 to 1,635 on the layout, the full width, with 64 px at each side')
  - ('Question', 'The section style at 121.8 px, four lines at most, its last line ending at y 1,316')
  - ('Band', 'Charcoal, y 1,380 to 1,920, carrying nothing')
  - ('Words', 'The question alone, the same as the title')
- `builders`: "Crop the cover to its centered 4:5 box and read every word in the crop."
- `correct_caption`: "The Shorts cover at true size with the 4:5 box over it, and the cover cut to 4:5 as we read YouTube’s lists."
- `correct_alt`: "A tall Newsprint cover with the question Which age groups reported voting in 2024? over a Charcoal band, and the same cover cut to 4:5 with every word kept."
- `failure_caption`: "<strong>Fails Rule 23.17.</strong> The question starts at the cover’s top, and the 4:5 cut takes its first line."
- `failure_alt`: "A tall cover whose first line sits above a dashed 4:5 box, and the crop beside it without that line."
- `fail_words`: the question.

**A39's words** (`PAGES['A39']`):
- `video_title`: the question, read from A38's `question` (41 characters of 100).
- `video_description`, 982 characters of 5,000 by script; its first lines are what YouTube shows before "more":
  - "{S04's title, read} Citizens 18 to 24 reported voting at 47.7 percent in 2024, down 3.7 points from 2020. Source: U.S. Census Bureau, Current Population Survey Voting and Registration Supplement, November 2020 and 2024."
  - "Read the transcript: {ADDRESS}/video/which-age-groups-reported-voting-in-2024 (Illustrative)"
  - "These rates are what people told a Census survey, which runs higher than counted ballots."
  - "{S04's whole source line, read from s04.json}"
  - "The step: check your registration with your state’s election office."
- `channel_description`: `PROFILE['bio']['youtube']` above.
- `alt` and `alt_short`, by export:
  - banner: "YouTube’s channel banner, 2,560 by 1,440 px, on Newsprint: the tagline A country that answers to its people. in two lines at the right of its middle band, over a thin Charcoal strip." Short: "The tagline A country that answers to its people. on a Newsprint banner."
  - thumbnail: "A Newsprint thumbnail, 3,840 by 2,160 px, with the question Which age groups reported voting in 2024? in large type over a Charcoal band at the foot." Short: "Which age groups reported voting in 2024?"
  - shorts-cover: "A tall Newsprint cover, 2,160 by 3,840 px, with the question Which age groups reported voting in 2024? in large type over a Charcoal band at the foot." Short: the question.
- `carried_by`: thumbnail and Shorts cover, "The video’s title, Which age groups reported voting in 2024?, and its description"; banner, "The channel’s description, which opens with the tagline"; avatar and watermark, "The channel’s name, Oath & Action".
- `view_alts`:
  - `channel-1440`: "Oath & Action’s YouTube channel at a 1440 px window, as we drew it: the banner in a rounded box across the top with the tagline at its right; under it the B avatar in a 160 px circle; the name typed by YouTube, the handle labeled Illustrative and the description’s first line, the tagline; YouTube’s buttons and tabs as labeled boxes; then a row of our thumbnails, their sizes our estimate."
  - `channel-390`: "Oath & Action’s YouTube channel at a 390 px window, as we drew it: the banner across the screen with the tagline at its right; under it the B avatar in a 72 px circle; the name typed by YouTube, the handle labeled Illustrative and the tagline; YouTube’s buttons and tabs as labeled boxes; then our thumbnails, their sizes our estimate."
  - `banner-devices`: "The banner’s middle band as YouTube draws it in three windows, 1,070, 856 and 374 px wide, with the tagline whole in each."
  - `thumbnail-feed-360`: "The thumbnail 360 px wide, as a phone’s feed draws it, with the title Which age groups reported voting in 2024? and our channel’s name typed under it by YouTube."
  - `shorts-cover-4x5`: "The Shorts cover cut to 4:5, as we read YouTube’s lists, with the whole question kept."
- `legend`:
  - banner: (1) "YouTube’s safe area, 1,544 by 423 px at the file’s center, from YouTube’s help page." (2) "The band every web window shows, y 514 to 926, measured December 1, 2026." (3) "The word box, where the two meet."
  - thumbnail: (1) "The safe area, 96 px from each side and 54 px from the top and foot." (2) "The band, y 864 to 1,080, under YouTube’s length and progress bar." (3) "Kept clear: the lower right 384 by 216 px, where YouTube prints the length, our estimate, not measured."
  - shorts-cover: (1) "The centered 4:5 box, with 64 px at each side. YouTube states no crop, so this box is our guard."

### Group 7, TikTok

**Rule 23.18**
- `title`: "Take the title frame as the video’s cover, its words clear of TikTok’s buttons and caption."
- `rule`: "TikTok takes a video’s cover from a moment of the video, so choose the title frame’s moment, whose question sits clear of TikTok’s buttons and above its caption. Keep every word of a TikTok video or photo 120 px from each side, 240 px from the top and 660 px from the foot, and left of TikTok’s buttons from 840 px down."
- `why`: "A profile’s grid shows each video by its cover. A moment from mid-video puts a chart’s small words or the captions under TikTok’s own caption, and the grid shows them cut short."
- `basis`: "TikTok for Developers, the content posting pages, and TikTok’s in-feed ad template, read December 1, 2026; our measure of a public profile, December 1, 2026"
- `specs`:
  - ('Cover', 'The title frame’s moment, chosen when you post; no file of its own')
  - ('Safe zone', '120 px at each side, 240 px at the top, 660 px at the foot; TikTok’s buttons from x 780 and y 840')
  - ('Grid cell', 'A centered 3:4 cut, our estimate; TikTok states none')
  - ('Profile', 'No banner; the avatar a 140 px circle in a phone’s browser (measured)')
  - ('Bio', 'The tagline, word for word')
  - ('Caption', '2,200 characters, counted in UTF-16 units, TikTok’s count, in which one emoji can count as two or more')
- `builders`: "Choose the cover in TikTok before you post, then look at the profile’s grid on a phone."
- `correct_caption`: "Our TikTok profile on a phone, with the title frame as the video’s cover and the carousel’s first photo in the grid, each cut as we estimate TikTok cuts a cell."
- `correct_alt`: "A TikTok profile at 390 px: the B avatar in a circle, the name typed by TikTok, the handle labeled Illustrative, the bio with the tagline, TikTok’s buttons as a labeled box, and a grid holding the video’s title frame and the carousel’s first photo."
- `failure_caption`: "<strong>Fails Rule 23.18.</strong> The cover is a moment from mid-video, so the chart’s source line and the captions sit in the bottom 660 px, under TikTok’s own caption."
- `failure_alt`: "A tall chart frame used as a cover, its source line and captions under a box marked TikTok’s caption."
- `fail_words`: the box's words, "TikTok’s caption"; the captions of cue 4.

**Rule 23.19**
- `title`: "Carry a chart in a photo carousel, one whole thought a photo, the chart drawn at the 36 px floor."
- `rule`: "Post a chart on TikTok as five photos at 1,080 by 1,920 px, each holding one whole thought: the finding, the chart, what it means, what it leaves out and the source. Draw the chart with the chart kit at 236 px on a 387 px layout, so its smallest words land at 36 px and read at 13 px on a phone, and set a record line under it, so the photo saved alone keeps where its figures come from. Print each photo’s place, “2 of 5”, and sign off at 96 px clear of TikTok’s buttons."
- `why`: "A reader may stop on any photo, and TikTok gives a photo no alt text, so each photo has to make sense alone and say where its figures come from."
- `basis`: "Rules 08.2, 14.141 and 23.7; TikTok for Developers, the photo post pages, read December 1, 2026; WCAG 2.2 success criterion 1.4.3"
- `specs`:
  - ('Photos', 'Five at 1,080 by 1,920 px, JPEG or WebP, 20 MB each at most')
  - ('Layout', '387 by 688 px drawn 2.7907 times, so 13 px words land at 36.3 px')
  - ('Chart', 'The chart kit’s own drawing at 236 px on the layout, nothing redrawn; its red line the photo’s one working red')
  - ('Record line', '“Record: Census Bureau, Housing Vacancy Survey, 2015 and 2025”, under the chart')
  - ('Place', '“2 of 5”, in the label style, at the safe zone’s foot')
  - ('Band', 'Charcoal, y 1,380 to 1,920, carrying nothing')
  - ('Sign-off', 'The 96 px lockmark at x 684, y 1,164, clear of TikTok’s buttons')
- `builders`: "Read each photo alone at 390 px wide, then read the description without the photos."
- `correct_caption`: "Five photos on homeownership for householders under 35 at a quarter of their size, and the chart’s photo full screen on a phone with TikTok’s buttons and caption over it."
- `correct_alt`: "Five tall Newsprint photos, each with its place in words: the finding as a headline, a slope chart of homeownership by age with its record line, two photos of notes and one with the source line; then the chart’s photo on a phone with TikTok’s buttons as a labeled box."
- `failure_caption`: "<strong>Fails Rule 23.19.</strong> The chart drawn for a page’s 722 px column sits on the photo whole, so its labels read at about 5 px on a phone."
- `failure_alt`: "A tall photo with a wide chart shrunk across its middle, its labels too small to read."

**Rule 23.20**
- `title`: "Write the description to carry every photo’s words and the whole source line, since TikTok takes no alt text."
- `rule`: "Give the photo post a title, the finding in 90 characters or fewer, and a description that carries every photo’s words in order, the chart’s whole source line and, in words, where to find the chart and its table. TikTok counts both in UTF-16 units: 90 for the title, 4,000 for the description."
- `why`: "A reader who cannot see the photos reaches them only through the description, and no TikTok page we read says a description takes a working link."
- `basis`: "Rules 14.141 and 23.3; TikTok for Developers, the photo post reference, read December 1, 2026; WCAG 2.2 success criterion 1.1.1"
- `specs`:
  - ('Title', 'The finding, 90 UTF-16 units or fewer')
  - ('Description', 'Every photo’s words in order, the whole source line and the way to the chart’s page; 4,000 units or fewer')
  - ('Photos', 'No word the description lacks')
  - ('Hashtags', 'In capitalized words, as #PublicRecords')
  - ('Links', 'Named in words; the profile’s link reaches our site')
- `builders`: "Read the description aloud without the photos, and check it holds every word they print."
- `correct_caption`: "A table that sets each photo’s words beside the description’s, line by line."
- `correct_alt`: "A table of five rows, each photo’s words beside the same words in the description, then the description’s last lines with the whole source line and the way to the chart’s page."
- `table_head`: ['Photo', 'On the photo', 'In the description']
- `failure_caption`: "<strong>Fails Rule 23.20.</strong> The description says “Swipe to see” and nothing more, so a reader who cannot see the photos gets no finding, no source and no way to the chart’s page."
- `failure_alt`: "A post’s description reading Swipe to see, under five photos."
- `fail_words`: "Swipe to see".

**A40's words** (`PAGES['A40']`; S20 throughout, DL14-6):
- `name`: "Oath & Action"; `handle`: `HANDLE`, labeled Illustrative; `bio`: `PROFILE['bio']['tiktok']`.
- `photo-1`: `kicker` ['Finding', ' · Housing']; `title`, S20's title read word for word, "The homeownership rate for householders under 35 stood at 37.0 percent in 2025, up 2.0 points from 2015 and still the lowest of five age groups."; `grade`, S20's grade line, "Documented: a Census Bureau survey"; `place` "1 of 5".
- `photo-2`: `label` "Finding"; the chart from the kit; `record` "Record: Census Bureau, Housing Vacancy Survey, 2015 and 2025" (DL14-6, its phrases checked against S20's whole line); `place` "2 of 5".
- `photo-3`, from S20's note 1: "The rise for householders under 35 passes its margin of error, about 0.8 points at 90 percent confidence. A margin of error is the range around a survey figure that sampling allows. The rise for those 35 to 44 passes too, 2.3 points against a margin of 1.1, and the three older groups changed less than their margins."; `place` "3 of 5". If it runs past the safe zone at 17 px on the layout, the second sentence goes first; chapter 13 defines the term, and the description keeps it.
- `photo-4`, S20's note 3 word for word: "The 2025 average leaves out October 2025, when a lapse in federal funding stopped the survey’s data collection."; `place` "4 of 5". I keep photos 3 and 4 apart: one is what the change means, the other what the average leaves out.
- `photo-5`: the short source line, DL14-6 word for word: "Source: U.S. Census Bureau, Current Population Survey/Housing Vacancy Survey, Tables 17 and B-5, 2015 and 2025, United States. Survey estimates; the 2025 average leaves out October; margins of the changes computed by Oath & Action."; `place` "5 of 5". No step follows until the research lead finds a real, dated one (open item 2).
- `post_title`: "The homeownership rate for householders under 35 stood at 37.0 percent in 2025" (S20's title's first clause; 78 of 90 UTF-16 units).
- `post_description`, 1,343 of 4,000 units by script, five paragraphs: photo 1's words; "The chart: each age group’s rate in 2015 and 2025. Under 35, 35.0 and 37.0 percent; 35 to 44, 58.5 and 60.8; 45 to 54, 70.0 and 69.8; 55 to 64, 75.4 and 75.9; 65 and over, 78.9 and 78.6. Record: Census Bureau, Housing Vacancy Survey, 2015 and 2025."; photo 3's words; photo 4's words; S20's whole source line, read; then "The chart and its table are on our site, linked from our profile."
- `alt` for each photo, every word it prints, then what it draws, then "A Charcoal band at the foot, and the lockmark at the lower right." Photo 2's alt names each age group's two rates as the description does, and the red line for householders under 35.
- `carried_by`: "The photo post’s title and description".
- `view_alts`:
  - `profile-390`: "Oath & Action’s TikTok profile at a 390 px window, as we drew it from the web page: the B avatar in a 140 px circle, the name typed by TikTok, the handle labeled Illustrative, the bio, A country that answers to its people., TikTok’s buttons as a labeled box, and three grid cells with the video’s title frame and the carousel’s first photo, each cut to 3:4, our estimate."
  - `photo-2-app-390`: "The chart’s photo full screen on a 390 px phone, with TikTok’s buttons and caption drawn as labeled boxes over its right edge and foot, and every word of the photo clear of them."
- `legend`, every photo: (1) "TikTok’s safe zone: 120 px from each side, 240 px from the top and 660 px from the foot, from TikTok’s in-feed ad template, which we use for organic posts." (2) "TikTok’s buttons, from x 780 and y 840." (3) "The bottom 660 px, where TikTok prints its caption and its own words, with our band under them."
- Must not, checked by script on these drafts: "young people", "young Americans", "millennials", "homeownership rose" without the group, any rise for the three older groups. None found.

### Group 8, LinkedIn

**Rule 23.21**
- `title`: "Give the company page and the founder’s profile each its own cover, the tagline clear of the logo and the photo."
- `rule`: "Make two covers: 1,512 by 256 px for the company page and 1,584 by 396 px for Dustin’s profile. On each, set the tagline at the right in two lines broken after “answers”, over a Charcoal strip at the foot, and keep the lower left clear, where the company page’s logo covers x 55 to 564 and the profile’s photo takes about the lower left 600 by 216 px, our estimate. Upload the avatar’s drawing at 400 by 400 px as the logo, and repeat the tagline in the page’s tagline field."
- `why`: "LinkedIn lays the logo and the photo over each cover’s lower left and asks for key details away from the edges, the lower right most of all. A cover takes no alt text, so its words must also live in the page’s own text."
- `basis`: "Rules 02.23, 23.1 and 23.4; LinkedIn Help on Page logos and covers and on profile cover images, read December 1, 2026; our measure of a public company page, December 1, 2026; WCAG 2.2 success criterion 1.1.1"
- `specs`:
  - ('Company cover', '1,512 by 256 px; the tagline at 77.5 px, right-aligned to x 1,440; a 40 px strip')
  - ('Logo’s footprint', 'x 55 to 564, y 111 to 256, measured at 1440 and 390 px windows')
  - ('Personal cover', '1,584 by 396 px; the tagline at 81.2 px, right-aligned to x 1,512; a 56 px strip')
  - ('Photo’s box', 'x 0 to 600, y 180 to 396, our estimate, not measured')
  - ('Logo', 'The avatar’s drawing at 400 by 400 px, opaque')
  - ('Page text', 'The tagline field repeats the tagline; the About text gives our mission and voice line')
  - ('Headline', '“Founder and Editor, Oath & Action”')
- `builders`: "Look at both pages at a phone’s width and a desktop’s after you upload the covers."
- `correct_caption`: "Both covers at true size with the logo’s and the photo’s boxes over them, and the company page and Dustin’s profile on a phone and a desktop, with the profile’s places our estimate."
- `correct_alt`: "Two Newsprint covers, a short one for the company page and a taller one for the founder’s profile, each with the tagline at the right over a Charcoal strip and its lower left clear; then four LinkedIn pages showing them, with the B logo and a placeholder for the founder’s photograph."
- `failure_caption`: "<strong>Fails Rule 23.21.</strong> The tagline sits at the company cover’s lower left, where LinkedIn lays the logo over it."
- `failure_alt`: "A cover whose tagline is half hidden by the square B logo at the lower left."
- `fail_words`: the tagline in its two lines.

**Rule 23.22**
- `title`: "Post one card whole at 4:5, with its full alt in LinkedIn’s ALT field."
- `rule`: "Post a single image at 1,080 by 1,350 px, 4:5, the tallest shape LinkedIn shows whole, and paste the full alt into the ALT field. Carry the finding, its qualification, the publisher and the period in the post’s words. A link to our page goes in a post of its own (Rule 23.24)."
- `why`: "LinkedIn cuts an image taller than 4:5 to fit, and its ALT field takes 4,086 characters, room for every word on the card."
- `basis`: "Rules 14.141, 23.2 and 23.3; LinkedIn Help on image posts and LinkedIn’s developer page on images, read December 1, 2026; WCAG 2.2 success criterion 1.1.1"
- `specs`:
  - ('Size', '1,080 by 1,350 px, 4:5; 5 MB or less')
  - ('Card', 'The one-figure card of Rule 23.2, every word 36 px or more')
  - ('Alt', 'The full alt in the ALT field, which takes 4,086 characters; LinkedIn suggests under 120, and the short alt serves only if the field refuses the full one')
  - ('Post words', 'The finding, its qualification, the publisher and the period')
- `builders`: "Paste the full alt, then preview the post at a phone’s width and check the card is whole."
- `correct_caption`: "The House campaigns card at true size, and in LinkedIn’s feed at 552 px and at 390 px, the feed’s widths our estimate."
- `correct_alt`: "A Newsprint card with a hinge headline, the figure $1,384.1 million and what it counts, and a Charcoal band with the source and the lockmark, shown large and in LinkedIn’s feed on a desktop and a phone."
- `failure_caption`: "<strong>Fails Rule 23.22.</strong> The card is 1,080 by 1,920 px, so LinkedIn cuts it to 4:5, and its source line and sign-off fall away."
- `failure_alt`: "A tall card cut to a shorter box, its foot band with the source and the lockmark cut off."

**`PAGES['A33']['linkedin']`** (S76, DL14-7):
- `kicker`: ['Finding', ' · Campaign money']
- `headline`: ['House campaigns', 'their money.'], printed "House campaigns & their money." in the form of the chapter's other cards ("Ten Congresses & their laws."); the design director checks its width at 110 px.
- `figure`: "$1,384.1 million", read from the data.
- `counts`: "given by individuals to the campaigns of all 1,926 House candidates, 2023 to 2024"
- `context`: "61 percent of all they took in, more than any other source."
- `source`: "Federal Election Commission, current campaigns file, 2023 to 2024 cycle, all House candidates. Summed by Oath & Action."
- `alt`, by `_card_alt()`: "Finding · Campaign money. House campaigns and their money. $1,384.1 million: given by individuals to the campaigns of all 1,926 House candidates, 2023 to 2024. 61 percent of all they took in, more than any other source. In the dark band at the foot, the source: Federal Election Commission, current campaigns file, 2023 to 2024 cycle, all House candidates. Summed by Oath & Action. The lockmark signs off at the lower right."
- `alt_short`: "House campaigns and their money: individuals gave the campaigns of all 1,926 House candidates $1,384.1 million in 2023 and 2024, 61 percent of all they took in."
- `post` (361 characters): "{S76's title, read} That counts the committees of all 1,926 House candidates together, primary losers included, and traces no dollar received to a dollar spent. Source: Federal Election Commission, current campaigns for House and Senate file, 2023 to 2024 cycle."
- `view_alts['linkedin-feed']`: "The House campaigns card in LinkedIn’s feed at 552 px and at 390 px, under the post’s words, with LinkedIn’s own parts as labeled boxes: " + the full alt.
- Must not, checked by script: "donors", "small donors", "grassroots", a party's name, "Congress" for the House, a receipt tied to a dollar spent, "inflation". None found.

**Rule 23.23**
- `title`: "Post a document as a tagged PDF, one whole thought a page, and carry its reading in the post."
- `rule`, two paragraphs:
  - "Post a document as a PDF of pages at 1,080 by 1,350 px, tagged, which means it holds a structure a screen reader follows: a title LinkedIn also shows, its language, real text, headings, the page’s reading order and alt text on each chart. Give each page one whole thought and its place in words, “2 of 6”, and run no sentence onto the next page."
  - "LinkedIn shows each page as a picture with no alt text, so the post carries the reading too: the finding, the source’s publisher, title and period, the number of pages and what they step through, and last the link to the same document on our site, the one link a document post carries."
- `why`: "A reader may meet the document in LinkedIn’s viewer, which shows pictures, or download it as a PDF, so the file and the post each carry the whole reading."
- `basis`: "Rules 14.141 and 23.7; LinkedIn Help on document posts, read December 1, 2026; WCAG 2.2 success criteria 1.1.1, 1.3.1, 1.3.2, 2.4.2 and 3.1.1, and the W3C’s PDF techniques PDF1, PDF3, PDF9, PDF16 and PDF18"
- `specs`:
  - ('Pages', 'Six at 1,080 by 1,350 px, one page size; 100 MB and 300 pages at most')
  - ('Layout', '384 by 480 px drawn 2.8125 times, so 13 px words land at 36.6 px')
  - ('Tags', 'A title shown in the viewer, the language en-US, real text, headings, the reading order and alt text on the chart')
  - ('Decoration', 'Bands and rules tagged as artifacts, the parts a screen reader skips')
  - ('Each page', 'One whole thought, its place in words in the foot band, and the 96 px sign-off')
  - ('Chart', 'The chart kit’s own drawing at 338 px on the layout, with its table as text on its own page')
  - ('Post words', 'The document’s title, the finding, the source’s publisher, title and period, the page count, and the link last')
- `builders`: "Read the PDF start to finish with a screen reader before you upload it."
- `correct_caption`: "The six pages of the household income document at a quarter of their size, with a line that opens the tagged PDF."
- the plate's line (AL-71, every width): "Open the LinkedIn document, a tagged PDF of six pages"
- `correct_alt`: "Six Newsprint pages, each with a Charcoal foot band holding its place and the lockmark: a hinge headline over the finding; the chart of income shares by fifth; the notes; the table; the source line; and the tagline with where to read the chart on our site."
- `failure_caption`: "<strong>Fails Rule 23.23.</strong> A sentence starts on one page and ends on the next, so a reader who stops on either page meets half a thought."
- `failure_alt`: "Two pages side by side, one sentence broken across them."
- `fail_words`: "The survey counts money income before taxes and leaves" over "out noncash benefits such as food aid." (S18's note 2, split as the fault).

**`PAGES['A43']`** (S18, DL14-8; the figures read from S18's data and sidecar):
- `title`, the PDF's `/Title` and LinkedIn's document title: "Household income by fifth of households, 2025"
- page 1 (H1): `kicker` ['Finding', ' · Income']; `headline` ['The top fifth', 'the bottom fifth.'], printed "The top fifth & the bottom fifth." with B in the working red and its keyline; then the evidence label and grade line, "Finding" and "Documented: a Census Bureau survey"; then S18's title word for word, "The highest-income fifth of households received 51.6 percent of all household income in 2025, and the lowest fifth received 3.0 percent."; `place` "1 of 6".
- page 2 (H2): `heading` "Each fifth’s share of income, 2025"; the chart from the kit, its Figure alt S18's own `alt`; `record` "Record: Census Bureau, American Community Survey, 2025"; `place` "2 of 6".
- page 3 (H2): `heading` "What the shares count"; body: "Each figure is one fifth of households’ share of all household income in 2025, with households ranked by income. The top 5 percent of households, part of the highest fifth, received 23.1 percent in 2025. The survey counts money income before taxes and leaves out noncash benefits such as food aid. Margins of error are 0.08 points or less, too small to draw."; `place` "3 of 6".
- page 4 (H2): `heading` "The table"; the table's caption, S18's own, "Share of household income by fifth of households, 2025"; its columns and rows from the spec and the data (Households; Share of households; Share of income; Margin of error, points; "Third fifth" printed "Middle fifth", as the spec says); `place` "4 of 6".
- page 5 (H2): `heading` "Source"; S18's whole line from the sidecar, read; `place` "5 of 6".
- page 6 (H2): `heading` the tagline, "A country that answers to its people."; body: "The chart, its table and this document as a web page: {ADDRESS}/charts/household-income-by-fifth" with "Illustrative" beside the address (DR-308); `place` "6 of 6".
- `post` (535 characters): "{S18's title, read} The figures count money income before taxes and leave out noncash benefits such as food aid. Source: U.S. Census Bureau, American Community Survey 1-year estimates, Table B19082, 2025." Then "Six pages step through the finding, the chart, what the shares count, the table and the source." Then, last: "The same document as a tagged PDF and a web page:" over "{ADDRESS}/charts/household-income-by-fifth (Illustrative)".
- `alt` for each page's frame in the guide: every word on the page, then what it draws; page 2's names the five shares and the tick's label as S18's alt does.
- `carried_by`: "The tagged PDF and the post’s words".
- Must not, checked by script: "wealth", "after taxes" or a word that counts transfers, "the rich", "the poor", a figure without "in 2025". None found; page 3's 23.1 percent carries "in 2025".

**Rule 23.24**
- `title`: "To send readers to our page, post the link alone, and let LinkedIn draw the page’s card."
- `rule`: "When a post exists to send readers to one of our pages, post its link with no picture or document attached, so LinkedIn draws the page’s own share image, 1,200 by 630 px, as the card. Carry the finding, its qualification, the publisher and the period in the post’s words, with the link last on its own line."
- `why`: "LinkedIn takes either a link or an image in a post, so a picture attached to a link post takes the card’s place, and the page’s title goes with it."
- `basis`: "Rule 20.10; LinkedIn Help on image posts and link previews, read December 1, 2026; WCAG 2.2 success criterion 2.4.4"
- `specs`:
  - ('Card', 'The page’s own share image, 1,200 by 630 px, inside LinkedIn’s 1,200 by 627 px minimum at 1.91:1')
  - ('Post', 'The link alone, with no picture or document')
  - ('Words', 'The finding, its qualification, the publisher and the period, then the link')
  - ('Drawn', 'About 552 px wide on a desktop and 390 px on a phone, our estimate')
- `builders`: "Paste the link, wait for the card to draw, and read its title before you post."
- `correct_caption`: "A post linking to our chart page on business applications, as LinkedIn draws its card on a desktop and a phone, each width our estimate."
- `correct_alt`: "A LinkedIn post with its words and, under them, the page’s share image with Explainer · Business applications over Applications rose in every state., then the page’s title and the address labeled Illustrative."
- `failure_caption`: "<strong>Fails Rule 23.24.</strong> A picture attached to the post takes the card’s place, so the address sits in the words with no card and no page title."
- `failure_alt`: "A LinkedIn post with a picture and a bare web address, labeled Illustrative, in its words, and no link card."
- `fail_words`: the post's words with the address; the picture is a card of the chapter's own, named in the alt.

**`PAGES['A37']['linkedin']`**: `post`, 339 characters: S24's finding as `_A37_POST` words it, with the period added to its source, "{S24's title as `_A37_POST` sets it} An application is a filing for a tax ID; many never hire. Source: U.S. Census Bureau, Business Formation Statistics, 2019 and 2025." Then, last, on its own line: "{ADDRESS}/charts/business-applications-by-state (Illustrative)". `view_alts['linkedin-card']`: "A post linking to our chart page on business applications, as LinkedIn draws its card at 552 px: the post’s words, then the page’s share image, “Explainer · Business applications” over “Applications rose in every state.”, the page’s title and the address labeled Illustrative, and LinkedIn’s buttons as a labeled box."

**`PAGES['A41']`**:
- `alt` and `alt_short`: company cover, "LinkedIn’s company cover, 1,512 by 256 px, on Newsprint: the tagline A country that answers to its people. in two lines at the right, over a thin Charcoal strip, and the lower left kept clear for the logo." Short: "The tagline A country that answers to its people. on a Newsprint cover." Personal cover, "LinkedIn’s profile cover, 1,584 by 396 px, on Newsprint: the tagline A country that answers to its people. in two lines at the right, over a Charcoal strip, and the lower left kept clear for the photograph." Short as the company cover's.
- `carried_by`: company cover and logo, "The page’s name, its tagline field and its About text"; personal cover, "Dustin Cathcart’s name and headline".
- `placeholder` for Dustin's photograph (Rule 16.8): "Placeholder", then "Dustin Cathcart’s photograph, head and shoulders, 1:1".
- `view_alts`:
  - `company-1440`: "Oath & Action’s company page on LinkedIn at a 1440 px window, as we drew it from the public page: the cover with the tagline at its right, the B logo as a 128 px square over its lower left, the page’s name typed by LinkedIn, the tagline field repeating the tagline, and LinkedIn’s buttons and counts as labeled boxes."
  - `company-390`: the same at a 390 px window, the cover 388 px wide and the logo 128 px.
  - `personal-1440`: "Dustin Cathcart’s LinkedIn profile at a 1440 px window, every place our estimate: the cover with the tagline at its right, a placeholder for his photograph in a circle over its lower left, and his name and the headline Founder and Editor, Oath & Action, typed by LinkedIn."
  - `personal-390`: the same at a 390 px window.
- `legend`: company cover, (1) "The logo’s footprint, x 55 to 564, y 111 to 256, measured December 1, 2026 at 1440 and 390 px windows." (2) "About 9 px LinkedIn trims at each side (measured)." (3) "The lower right, which LinkedIn asks page owners to keep clear." Personal cover, (1) "The photograph’s box, x 0 to 600, y 180 to 396, our estimate, not measured, since a personal profile would not open to us."

**The extra after Rule 23.24, the files**: head "Files"; line "Each file this chapter’s applications export, with its size and the platforms it is made for."

### A38's words, the video frames (`PAGES['A38']`)

- `question`: "Which age groups reported voting in 2024?", read from chapter 16's `R['16.10']['question']` with a stop, so the two chapters never differ (41 characters).
- `step`: "Check your registration with your state’s election office." (a stand-in for a dated step; open item 2).
- `tagline`: `TAGLINE`. `name_plate`: "Dustin Cathcart, Founder and Editor"; on `1080-host`, broken after the comma. `signature`: "Oath & Action".
- `placeholder`: `1920-host`, "Placeholder", then "Dustin Cathcart on camera, from the chest up, 16:9"; `1080-host`, the same with "9:16".
- `source_short`, version B for board 2 only, DL14-4 word for word: "Source: U.S. Census Bureau, Current Population Survey, Table A-1, November 2020 and 2024. Self-reported voting; margins of error computed by Oath & Action."
- `time` and `caption` by view (each caption is a cue below): `1920-title` and `1080-title`, 0:00, cue 1; `1920-host` and `1080-host`, 0:03, cue 2; `1920-s04`, `1080-s04-whole` and `1080-s04-short`, 0:08, cue 4; `1920-end` and `1080-end`, 1:00, cue 17.
- `alt` by view (each holds every word the frame shows; `S04_DRAWN` and `S04_SOURCE` as chapter 16 builds them):
  - `1920-title`: "The video’s title frame at 0:00, 1,920 by 1,080 px, on Newsprint: the L8 monogram at the top right, the question Which age groups reported voting in 2024? in large type at the left, and on a Charcoal band at the foot the captions Dustin Cathcart: Which age groups reported voting in 2024?"
  - `1080-title`: "The video’s title frame at 0:00, a vertical frame 1,080 by 1,920 px, on Newsprint: the L8 monogram at the top right, the question Which age groups reported voting in 2024? in large type, and under it a Charcoal band with the captions Dustin Cathcart: Which age groups reported voting in 2024?"
  - `1920-s04`: "A still from the video at 0:08, a frame 1,920 by 1,080 px, with the L8 monogram at its top right. Across the frame, chart S04 shows {S04_DRAWN}. Under the chart, its source line reads “{S04_SOURCE}” On a Charcoal band at the foot, the captions read “Citizens 18 to 24 reported voting at 47.7 percent, down 3.7 points”."
  - `1080-s04-whole`: "A still from the video at 0:08, a vertical frame 1,080 by 1,920 px, with the L8 monogram at its top right. Near the top, chart S04 shows {S04_DRAWN}. Under the chart, a Charcoal band holds the chart’s whole source line and then the captions. The source line reads “{S04_SOURCE}” The captions read “Citizens 18 to 24 reported voting at 47.7 percent, down 3.7 points”."
  - `1080-s04-short`: as `1080-s04-whole`, with "a shorter source line" and `source_short` in place of the whole line.
  - `1920-host`: "A still from the video at 0:03, 1,920 by 1,080 px: a placeholder with crop marks fills the frame and reads Placeholder, Dustin Cathcart on camera, from the chest up, 16:9. The L8 monogram at the top right. A Newsprint name plate reads Dustin Cathcart, Founder and Editor, and a fitted Charcoal band holds the captions Here is what citizens told the Census Bureau after."
  - `1080-host`: as `1920-host`, "a vertical frame 1,080 by 1,920 px", the ratio 9:16 and the plate in two lines.
  - `1920-end`: "The video’s end frame at 1:00, 1,920 by 1,080 px, on Newsprint: the L8 monogram at the top right; at the left the step Check your registration with your state’s election office. in large type, and under it the tagline A country that answers to its people.; on a Charcoal band at the foot the captions Check your registration with your state’s election office. The right part stays empty for YouTube’s end screen."
  - `1080-end`: as `1920-end`, "a vertical frame 1,080 by 1,920 px", with no empty part.
- `legend`: landscape frames, (1) "The safe area: 96 px from each side and 54 px from the top and foot, EBU R 95’s graphics-safe area." (2) "The caption zone, x 96 to 1,824, y 848 to 972, for the player’s captions alone." (3) "The player’s controls, y 972 to 1,080, our estimate, not measured." (4) "YouTube’s watermark, x 1,632 to 1,824, y 780 to 972, our estimate." (5), on `1920-end` only, "YouTube’s end screen, x 1,152 to 1,824, y 54 to 824, kept empty for its elements." Vertical frames, (1) "The safe area: 288 px from the top, 672 px from the foot, 120 px from the left and 192 px from the right, the largest margin YouTube Shorts, TikTok or Instagram’s Reels publishes for each side." (2) "TikTok’s buttons, from x 780 and y 840." (3) "The caption zone, x 120 to 780, y 1,128 to 1,248, for the app’s captions alone."
- `cues`, version A, one list for both shapes, checked by script (`c14/editor/partb/cues.py`): every line 34 characters or fewer, every cue 1 to 7 seconds and 20 characters a second or fewer, none overlapping; the title frame 3 seconds for its 7 words and the end frame 5 seconds for its 15; chapter 16's words at 0:08, 0:30 and 0:50 kept word for word.

| # | From | To | Lines |
|---|---|---|---|
| 1 | 0:00.000 | 0:03.000 | Dustin Cathcart: Which age groups / reported voting in 2024? |
| 2 | 0:03.000 | 0:05.600 | Here is what citizens told / the Census Bureau after |
| 3 | 0:05.600 | 0:08.000 | the 2020 and 2024 elections. |
| 4 | 0:08.000 | 0:11.500 | Citizens 18 to 24 reported voting / at 47.7 percent, down 3.7 points |
| 5 | 0:11.500 | 0:15.000 | from 2020. Those 65 and over / stayed near 75 percent. |
| 6 | 0:15.000 | 0:18.500 | Citizens 25 to 44 fell 2.4 points, / to 60.2 percent. |
| 7 | 0:18.500 | 0:23.000 | For those 45 to 64, a fall of / 1.0 point is too close to call. |
| 8 | 0:23.000 | 0:27.000 | Our margins of error use constants / the Bureau publishes for them. |
| 9 | 0:30.000 | 0:32.500 | So the gap between the youngest / and the oldest |
| 10 | 0:32.500 | 0:35.000 | grew from 23 points to 27. |
| 11 | 0:35.000 | 0:37.500 | These are answers to / the Census Bureau’s survey, |
| 12 | 0:37.500 | 0:40.000 | which run higher / than counted ballots. |
| 13 | 0:40.000 | 0:43.500 | The figures come from Table A-1 / of the survey’s voting supplement, |
| 14 | 0:43.500 | 0:45.500 | November 2020 and 2024. |
| 15 | 0:50.000 | 0:53.500 | Your state’s election office / can tell you whether |
| 16 | 0:53.500 | 0:55.500 | you are registered. |
| 17 | 1:00.000 | 1:03.000 | Check your registration / with your state’s election office. |
| 18 | 1:03.000 | 1:05.000 | A country that answers / to its people. |

  The figures in cues 4 to 14 are S04's (51.4 and 47.7, 62.6 and 60.2, 71.0 and 70.0, 74.5 and 74.7; the gap 23.1 and 27.0) and its notes' words; the generator reads each with a stop. The cut holds no music; if one is added, the list gains "[quiet music]" where it starts and stops (AL-57). In WebVTT the first cue also carries the voice tag AL-57 sets, `<v Dustin Cathcart>Dustin Cathcart: Which age groups` over `reported voting in 2024?`; SubRip has the name as text alone.
- `cues_b`, version B's whole source line, board 2 only (open item 5), split at the line's own commas and periods, each cue two lines of 34 or fewer: "Source: U.S. Census Bureau," / "Current Population Survey Voting" over "and Registration Supplement," / "Table A-1, reported voting by age," / "and Table 1 with the Source" over "and Accuracy statements," / "November 2020 and 2024," over "United States." / "Retrieved November 6 and 11, 2026." / "Self-reported voting among" over "citizens 18 and over;" / "margins of error computed" over "by Oath & Action" / "from the constants the Bureau" over "publishes for that purpose." The last phrase runs 98 characters with no comma, so it splits once at a phrase break inside it, the one place it breaks DL14-5's "only at its own commas and periods".
- `transcript`, live HTML on the video's page (AL-59), every line in order:
  - heading: the question; then "1:05" and the date, "Illustrative" beside it until we film.
  - the finding: "Citizens 18 to 24 reported voting at 47.7 percent in 2024, down 3.7 points from 2020, in the Census Bureau’s survey." (chapter 16's card summary, word for word).
  - "[0:00] Dustin Cathcart: Which age groups reported voting in 2024?"
  - "[0:03] Here is what citizens told the Census Bureau after the 2020 and 2024 elections. [On screen: Dustin Cathcart on camera, with the name plate Dustin Cathcart, Founder and Editor.]"
  - "[0:08] Citizens 18 to 24 reported voting at 47.7 percent, down 3.7 points from 2020. Those 65 and over stayed near 75 percent. Citizens 25 to 44 fell 2.4 points, to 60.2 percent. For those 45 to 64, a fall of 1.0 point is too close to call. Our margins of error use constants the Bureau publishes for them. [On screen: a dot chart of {S04_DRAWN}, with its source line: {S04_SOURCE}]" with a link, "The chart’s table".
  - "[0:30] So the gap between the youngest and the oldest grew from 23 points to 27. These are answers to the Census Bureau’s survey, which run higher than counted ballots. The figures come from Table A-1 of the survey’s voting supplement, November 2020 and 2024."
  - "[0:50] Your state’s election office can tell you whether you are registered."
  - "[1:00] Check your registration with your state’s election office. A country that answers to its people." with the step's link, words "Find your state’s election office", once the research lead names a page that opens.

### `VIEW_WORDS`, new rows

'1920-title': '1,920 by 1,080 px, the title frame'; '1080-title': '1,080 by 1,920 px, the title frame'; '1920-s04': '1,920 by 1,080 px, at 0:08'; '1080-s04-whole': '1,080 by 1,920 px, the whole source line'; '1080-s04-short': '1,080 by 1,920 px, a shorter line on screen'; '1920-host': '1,920 by 1,080 px, the host'; '1080-host': '1,080 by 1,920 px, the host'; '1920-end': '1,920 by 1,080 px, the end frame'; '1080-end': '1,080 by 1,920 px, the end frame'; 'youtube-sizes': 'YouTube, measured and stated'; 'tiktok-sizes': 'TikTok, measured'; 'linkedin-sizes': 'LinkedIn, measured'; 'banner': '2,560 by 1,440 px, the file'; 'banner-devices': 'the web band in three windows'; 'channel-1440': '1440 px, the channel'; 'channel-390': '390 px, the channel'; 'thumbnail': '3,840 by 2,160 px, the file'; 'thumbnail-feed-360': 'in a 360 px feed'; 'shorts-cover': '2,160 by 3,840 px, the file'; 'shorts-cover-4x5': 'cut to 4:5'; 'photo-1' to 'photo-5': 'photo 1' to 'photo 5'; 'photo-2-app-390': 'photo 2 on a 390 px phone'; 'company-cover': '1,512 by 256 px, the company cover'; 'personal-cover': '1,584 by 396 px, the profile cover'; 'company-1440': '1440 px, the company page'; 'company-390': '390 px, the company page'; 'personal-1440': '1440 px, the founder’s profile, estimated'; 'personal-390': '390 px, the founder’s profile, estimated'; 'linkedin': 'LinkedIn, 1,080 by 1,350 px'; 'linkedin-feed': 'LinkedIn, in its feed'; 'page-1' to 'page-6': 'page 1' to 'page 6'; 'linkedin-card': 'a link on LinkedIn'. `profile-390` keeps its row.

### Lines that open a wide frame under 48em (AL-71, in D4-564's form)

"Open the 1440 px page in the light theme at true size" for `channel-1440`, `company-1440` and `personal-1440`; "Open the 1,920 by 1,080 px frame at true size" for each landscape video frame; "Open the 3,840 by 2,160 px thumbnail at true size"; "Open the 2,560 by 1,440 px banner at true size"; "Open the 1,512 by 256 px cover at true size" and "Open the 1,584 by 396 px cover at true size"; and at every width, "Open the LinkedIn document, a tagged PDF of six pages".

Draft for chapter 23's new rules: written, 20:53 UTC. I place it in `phase4_ch23_build.py` in my turn, after the design director's layout turn.

## My turn on `phase4_ch23_build.py`, the words for Rules 23.11 to 23.24 (December 1, 21:30 to 21:42 UTC)

The main session's word at 21:30 UTC, after the design director's "Turn 2 done, 21:28 UTC". Read first: the design director's turn 2 (rulings, "Words for"), DD-4f, Engineer V's EV-C1 to EV-C5 and R-V4, R-V5, the research lead's FU1 and FU2, and the data lead's word requests of SO-8 to SO-12. Then the renderers' own reads (`video-frame.mjs`, `social.mjs`, `document.mjs`), so every key matches what the kit takes.

**The three calls, as the design director ruled them:** ED14-1 confirmed, to board 2; S76's LinkedIn post keeps its link, last on its own line, and Rule 23.24's failure is a page whose tags name no share image; the end frames' step is FU1's, "Comment on the American Community Survey by January 4, 2027.", built from `STEP`, so the date and the survey are read with a stop.

**Placed, word fields only** (the layout code untouched; `PROFILE` and `FRAME` untouched, so no chat 13b plate goes stale by my hand):
- `W`: both intro paragraphs, the first group's line ("What the platforms share") and the four new groups' lines, related chapters 02, 12 and 16, and six source lines (YouTube, TikTok, LinkedIn, EBU R 95 with the platforms' zones, the W3C pages, and the Federal Register notice FR Doc. 2026-22322 read with a stop) plus S04's, S20's, S18's and S76's lines, read.
- `R['23.1']` for seven platforms; `R['23.11']` to `R['23.24']`, every key and the failure plates' drawn words, from my draft adjusted to the three calls. Rules 23.11 to 23.14's captions say the video is not yet made, so its script is Illustrative.
- `PAGES`: `A33['linkedin']` (the data lead's band line, EV14-3) and its `linkedin-feed` alt; `A37['linkedin']` with its card alt and tag; `A38` (question read against chapter 16's generator, step, name plate, placeholder, short line phrase-checked, 35 cues, frames' captions, times and alts for the title, host and end frames, transcript, legend); `A39`; `A40` (profile, kicker, `chart_measure`, record, short line, notes from S20's spec, step, post title and description, the five photos' words for Rule 23.20's table, short alts, legend); `A41`; `A43` (title, kicker "Explainer · Household income" so page 1 prints "Finding" once, headline, page headings, record, site, post, legend).
- `VIEW_WORDS`, `EXTRA_CAPTIONS`, `EXTRA_FILES`.
- A facts block before `PAGES` reads S04's rates and row words, S20's ten rates, S76's 1,926 and 61 percent and S18's notes, each with a stop, so no figure is typed twice. The step's notice title sits beside `STEP`, checked against FU1.

**Left to the kit on purpose:** the alts of A38's three chart frames, A40's five photos and A43's six pages, which the renderers compose from the words they draw and check with `alt_misses`. A hand-written alt that missed one drawn label would fail the build, and those alts would have to type the figures again. Composed words never mark a plate provisional (`oa-app.mjs`), so the strict build does not warn on them.

**The cues (AL-57, and the data lead's item 5):** the renderer breaks each cue greedily at 34 and 42 characters, which split "Census Bureau", "47.7 percent" and "American Community Survey" in five of my two-line cues. So each cue is now one line of 34 characters or fewer: 35 cues, the same lines in all four files, no name or figure split, none under one second or over 20 characters a second, and the title frame (three seconds) and end frame (six seconds for 17 words) meet AL-60. Chapter 16's words at 0:08 and 0:30 stay word for word; its 0:50 registration step gives way to FU1's step, so ED14-1 now covers the ending too.

phase4_ch23_build.py: done, design director's now, 21:42 UTC

## My turn on `phase4_ch22_build.py`, A22's new views (December 1, 21:43 UTC)

Word fields only, from my draft: `PAGES['A22']['view_alts']` for `youtube-sizes`, `tiktok-sizes` and `linkedin-sizes`, and for the two new files `800` and `400`; `PAGES['A22']['tags']` for the three views, each size with B's drawn height (58 percent of the tile, computed) and its basis, "measured December 1, 2026" or "the size YouTube’s help page states"; `FRAME['overlay']['A22']` gains `tiktok_circle` and `tiktok_ads`. Two small helpers sit beside `_THREADS_MEASURED` (`_DEC1`, `_B`).
- The run under the lock (21:43:47 UTC), exit 0: 11 rules, 25 specimens. `git status` before and after: no output file moved, since A22's words reach the guide only through its kit plate; `git diff --stat` shows the generator alone. `--page-words A22` read back the new tags and overlay words.
- Two things the main session should know: `substack.mjs` composes the 800 and 400 px files' alts from A22's `alt` and reads no key for them yet, so `view_alts['800']` and `['400']` wait on that file's owner; and `FRAME` is part of every chapter 22 application's words, so the overlay words stale A22 to A29 by words until the final kit round rebuilds them.

phase4_ch22_build.py: done, 21:43 UTC

## The data lead's two faults in A38's words (SO-8 reread; the main session's word at 22:05 UTC)

1. **The transcript's "On screen" line.** `video-frame.mjs` writes it itself (line 939: "… and its source line, which the voice reads."), so the fix is Engineer V's; the words are now keys in `PAGES['A38']['transcript']`:
   - `on_screen`, a list in time order, each `{at, words}`: 0:00, "The Oath & Action monogram, L8, at the top right of every frame."; 0:03, "The name plate: Dustin Cathcart, Founder and Editor."; 0:08, "Chart S04, reported voting by age, 2020 and 2024, as the chart kit draws it on a scale from 40 to 80 percent:" then each group's two rates and row words, read from S04's data and spec, then "Under it, its source line:" and S04's whole line from `s04.json` in quotation marks, word for word. The 0:08 entry carries `link: 'table'`.
   - `table_words`, "The table behind chart S04, reported voting by age, 2020 and 2024", with the existing `table_link`.
   - **Words for Engineer V (`video-frame.mjs`, the transcript):** replace the hard-coded "On screen" paragraph with `T.on_screen`, each entry as "On screen at {at}: {words}" in time order (or each placed after the cue at its time), and print the table's link, `T.table_words` to `T.table_link` with "(Illustrative address)", right after the 0:08 entry. No word in it says the voice reads the source line.
2. **The host's cue.** "whether they voted in 2020 / and again in 2024" suggested the same people answered twice. Now: "The Census Bureau asks a sample" / "of citizens whether they voted" / "after each federal election." (0:03 to 0:08, each one line of 34 characters or fewer). The host frames' captions and alts and Rule 23.14's `fail_caption` follow.
- Run under the lock (22:01:12 UTC): `--check` and the write, exit 0, 24 rules and 51 specimens; `git status` before and after: only `specimens/manifest-social.json` and `s-23-14-failure.html` moved. `check_turn.py` on `--page-words all`: no fault (35 cues within AL-57; every limit kept; the step and tagline spoken; no must-not word, em dash or "studio").

phase4_ch23_build.py: done, 22:01 UTC

## The tagline split across two cues (the closing quick check's near miss; the main session's word at 22:58 UTC)

The last two cues held "A country that answers" (1:02.8 to 1:04.0) and "to its people." (1:04.0 to 1:05.0), which the captions on the page read as a broken locked line. Now one cue, 1:02.8 to 1:05.0, its `text` the tagline exactly (`TAGLINE`) and its `lines` the two halves broken after "answers", which `cue_lines()` keeps and `cue_text()` joins: 37 characters in 2.2 seconds, 16.8 a second, each line 22 and 14 characters. No other place in A38's cues, transcript or words splits it: the end frame draws it from the shared tagline key, and the transcript prints each cue's joined text. 34 cues now.
- Run under the lock (22:56:16 UTC): `--check` and the write, exit 0, 24 rules and 51 specimens. No guide file moved (the captions table reads the kit's export, which changes when A38 is rebuilt); the main session's snapshot `62bd3487` (22:56:20 UTC) holds my five changed lines of the generator and nothing else of mine. `check_turn.py`, which now also checks each cue's `lines` (34 characters or fewer, joining to its text) and flags any cue that holds part of the tagline: no fault.

phase4_ch23_build.py: done, 22:56 UTC

## Words for

Low priority: none of these reaches the guide page today. Place them when the file is open anyway, and fold the specs into the same kit rebuild, since a spec is one of its plate's inputs.

Engineer Q (renderers, the stand-ins used only when the generator gives no words):

| File | Where | Now | New words |
|---|---|---|---|
| `work/build/app-kit/renderers/substack.mjs` | `logo()`, the fifth argument of `sizes_view(… 'x-sizes' …)` | Cut to a circle at 134, 80 and 40 px, the sizes the studio estimates for X. | Cut to a circle at 134, 80 and 40 px, the sizes we estimate for X. |
| `work/build/app-kit/renderers/substack.mjs` | `logo()`, the fifth argument of `sizes_view(… 'instagram-sizes' …)` | Cut to a circle at 150, 77 and 32 px, the sizes the studio estimates for Instagram. | Cut to a circle at 150, 77 and 32 px, the sizes we estimate for Instagram. |
| `work/build/app-kit/renderers/substack.mjs` | A27's `crops` alt stand-in, `pick(VA(W, 'crops'), 'A27 crops alt', …)` | … the sizes the studio estimates for Substack’s lists; every word and mark stays whole in both. | … the sizes we estimate for Substack’s lists; every word and mark stays whole in both. |
| `work/build/app-kit/renderers/social.mjs` | A35's `x-grid` alt stand-in | … each square cut to its centered 2:1 band, the studio’s assumption: each cell keeps … | … each square cut to its centered 2:1 band, our assumption: each cell keeps … |
| `work/build/app-kit/renderers/social.mjs` | A30's `profile-${w}` alt stand-in | Oath & Action’s profile on X at a ${w} px window, the studio’s drawing: … | Oath & Action’s profile on X at a ${w} px window, as we drew it: … |
| `work/build/app-kit/renderers/social.mjs` | A32's `profile-${w}` alt stand-in | Oath & Action’s profile on Instagram at a ${w} px window, the studio’s drawing: … | Oath & Action’s profile on Instagram at a ${w} px window, as we drew it: … |

The specs' plate lines (whoever holds `work/build/app-kit/specs/`; they print on the kit's own plate page):

| File | Key | New words |
|---|---|---|
| `a22-avatar-tile.json`, `a23-substack-wordmark.json`, `a25-substack-email-banner.json`, `a26-substack-post.json`, `a27-substack-share-image.json`, `a28-substack-welcome.json` | `plate_line` | Drawn by the application kit at build. Substack’s own parts are labeled boxes; sizes the research lead has not measured are labeled as our estimate. |
| `a30-x-profile.json` to `a37-link-cards.json` (eight files) | `plate_line` | Drawn by the application kit at build. Each platform’s own parts are labeled boxes; positions not measured are labeled as our estimate. |

Left as they are, since no reader meets them: the build fault message in `email.mjs` ("over the studio's 40,000"), the kit's measurement page title in `oa-app.mjs`, `safe_basis: 'studio'` in `video-frame.mjs` and A21's spec (a data value), and the platform specifications JSON's `studio-choice` values and notes (research data no page prints).

## Done

- **QC13b-2, the words (20:04 UTC).** 28 recasts, each keeping its sentence's facts and changing only the voice, applied by a script that refused to write unless each original occurred exactly once (`c14/editor/recast_studio.py`):
  - `phase4_ch22_build.py`, 11: `W['sources']` (“Source: our measures of published Substack pages: …”); `FRAME['estimate']` (“our estimate, not measured”); A22's `x-sizes` and `instagram-sizes` alts and A27's `crops` alt (“the sizes we estimate for …”); the basis of Rules 22.2, 22.4 and 22.5 (“our measure of live Classic publications”), 22.3 (“our measure of Substack’s welcome page”), 22.6 (“our measure of Substack’s column”) and 22.11 (“Our standard, set by our accessibility lead”).
  - `phase4_ch23_build.py`, 17: the opening paragraph (“elsewhere we give our estimate and label it so”); Meta's source line and the basis of Rule 23.6 (“our measure of a public Threads profile”); `FRAME['estimate']`; A30's footprint overlay (“The avatar’s footprint, our estimate, not measured”); the four profile alts of A30 and A32 (“as we drew it”); A35's `x-grid` alt (“our assumption”); Rule 23.1's basis (“our measures of Threads’ avatar …”); the spec rows of Rule 23.4 (“The lower left, 400 by 200 px, our estimate”), 23.6 (“drawn about 430 px tall on a desktop, our estimate”) and 23.8 (“3:4, reported; we keep to it either way”); Rule 23.10's basis (“which we use for organic posts”); the manifest notes of `s-23-4-correct` and `s-23-8-correct`.
  - Neither generator now holds the word "studio" on any line.
- **Both generators run under the lock** (20:05:02 and 20:05:05 UTC, exit 0): chapter 22, 11 rules and 25 specimens; chapter 23, 10 rules and 21 specimens. `git diff --stat` after both runs: the two generators, `chapters/22-newsletter-and-email.json`, `chapters/23-social-and-video.json` and `specimens/manifest-social.json`, 47 lines in and 47 out. No other file moved; no specimen file changed, since every hit sat in the chapter JSON, the manifest or the kit's words.
- phase4_ch22_build.py: done, Engineer Q’s now, 20:09 UTC
- phase4_ch23_build.py: done, Engineer Q’s now, 20:09 UTC
- **DQ-6's words (20:34 to 20:36 UTC),** under "Words for Engineer Q: DQ-6": `_TRACKER`, slide 1's alt, A35's `x-grid` alt and A32's two profile alts, each naming every step's state in chapter 11's words; Rule 23.7's spec row and two renderer stand-ins as low items. I edited no file Engineer Q holds.
- **The draft for chapter 23's new rules (20:36 to 20:53 UTC),** under its own heading: the chapter's intro, groups, related chapters, sources and profile words; Rule 23.1 for seven platforms with A22's three new views; Rules 23.11 to 23.24 with every key and the failure plates' words; A33's, A37's, A38's, A39's, A40's, A41's and A43's words (alts, short alts, carried-by lines, view alts, legends, posts, descriptions, the PDF's pages); A38's 18 cues, version B's split line and the transcript; `VIEW_WORDS`; the lines that open each wide frame (AL-71). Seven open items lead it, and ED14-1 to ED14-3 sit under "Not fixed".

## Requests

- **Main session, the kit (R-V5):** the words of A33, A37, A38, A39, A40, A41 and A43 now exist, and their plates record only the shared keys, so they are not stale by hash: run `node app-kit/oa-app.mjs build A33 A37 A38 A39 A40 A41 A43` from `work/build` by hand, then this generator, then the strict build. My run placed groups 7 and 8 (the generator's own staging), so the design director checks Rules 23.18 to 23.24 against the rebuilt plates.
- **Engineer V:** honor a cue's own line breaks (a `lines` key or a line break in `text`) in `write_cues()`, so two-line cues can break at a phrase; until then my cues are one line each. Read `PAGES['A40']['chart_measure']` ("Homeownership rate, percent of households, by age of the householder") beside photo 2's "Finding", the data lead's item 3. Print A40's `record` under the words of photos 1, 3 and 4, and A43's `record` on pages 1, 3 and 4, the data lead's item 2; both are layout, so the design director places them (the words exist).
- **Whoever holds `phase4_ch22_build.py` next (A22's new views; Engineer V's file this turn):** `PAGES['A22']['view_alts']` and `['tags']` for `youtube-sizes`, `tiktok-sizes` and `linkedin-sizes`, and `FRAME['overlay']['A22']` for the TikTok circle, word for word as my draft gives them under "A22's new views".
- **Research lead:** a real step with its date, place and the way to take it for the S04 video's end frames (Rule 02.24), written into the research notes so the generator reads it with a stop; the limits of YouTube's channel description, TikTok's bio, LinkedIn's post and its company page's tagline field. I found no dated federal step on the subject (the Federal Register, 20:37 to 20:38 UTC), and vote.gov refused our request (HTTP 403, 20:41 UTC).
- **Accessibility lead:** whether the narrator over the chart is named again in the cues (AL-57; my draft names him at the first cue only); and version B's whole line in the caption file, which cannot ride beside the spoken cues without overlapping them (open item 5).
- **Design director:** the link in S76's LinkedIn post, dropped so Rules 23.22 and 23.24 agree (open item 6); the widths of "House campaigns & their money." and "The top fifth & the bottom fifth." at their sizes; the plate's line under the tall chart frame, which names no board (Rule 23.13).
- **Data lead:** photo 3's words from S20's note 1 and S76's card lines, at sign-off.
- **Main session:** A38's opening differs from chapter 16's approved storyboard at 0:00 to 0:03 (ED14-1 below).
- **The engineer in its turn (Engineer Q), the kit's rebuild of A22, A23, A25 to A37** (15 plates) once my words are in, after or with its own fixes, then the strict build. `FRAME` is part of every application's words, so all 15 plates are older than their words now, and a strict build stops on them (51 warnings). My scratch run shows what the rebuild gives: 0 warnings and no "the studio" on the page. Its run order: S95's cards first (`node work/build/chart-kit/oa-chart.mjs build s95 --grounds newsprint --no-sweep --out $TMPDIR/oa-chart-s95`), or A34 stops with "S95's card PNGs are not in …". My words move no export: all 37 exports the scratch run wrote match the repository's byte for byte.

## Not fixed

| Code | Source | Where | What is wrong | Suggested fix | Why not made | Status |
|---|---|---|---|---|---|---|
| ED14-4 | Editor, from the data lead's SO-8 to SO-12, items 2 and 3 | A40's photos 1, 3 and 4 and A43's pages 1, 3 and 4 (record lines); A40's photo 2 (a measure beside "Finding") | The renderers print no record line on those photos and pages, and photo 2's label comes from S20's spec | The words exist (`record`, `chart_measure`); the renderers read them and the layout places them | Renderer and layout, not word fields | Open, Requests |
| ED14-1 | Editor, from AL-60, extended at my turn | `phase4_ch23_build.py`, `PAGES['A38']['cues']`, beside chapter 16's Rule 16.10 storyboard (`phase4_ch16_build.py`, `R['16.10']['frames']`) | Chapter 16 cuts from the title frame to the host at 0:02, who says "Which age groups told the Census Bureau they voted in 2024?"; A38 holds the title frame three seconds with the printed question spoken (AL-60), and the host says a new line. At its end, chapter 16's registration step (0:50) gives way to FU1's dated step (0:50 to 1:05), the design director's call. The one video reads two ways at its opening and its end | Chapter 16's storyboard takes A38's opening: the title frame 0:00 to 0:03 and the host at 0:03 with A38's line | Chapter 16 is approved (DR-329) and does not change in this chat (D4-734) | Open, for board 2 by name |
| ED14-2 | Editor, Rule 02.24 | A38's end frames and Rule 23.12's example | The step has its place and the way to take it, and no date; Rule 23.12's spec, following Rule 02.24, asks for one | A real, dated step from the research lead (Requests) | No dated step on the video's subject was found today, and no date is invented | Open |
| ED14-3 | Editor, from DL14-5 and AL-57 | `PAGES['A38']['cues_b']`, version B (board 2 only) | The whole source line cannot join the caption file while the spoken cues fill the chart's time, since cues never overlap | The voice reads the whole line in version B's cut (about 25 seconds more), or the description and transcript carry it alone | A ruling for the accessibility lead and the data lead | Open, for board 2 with DR-350's pair |
| QC13b-2 (plates) | The quick check's `codes` entry; my strict build at 20:05 UTC | `work/build/app-kit/plates/a22.json` to `a37.json` | Until the kit redraws them, the plates still print the old words: 31 "the studio" inside them, and the strict build stops on 51 warnings that they are older than their words | The kit's rebuild of the 15 plates (Requests) | The plates are the kit's output, redrawn by the engineer in its turn | Waiting on the kit's rebuild; proved in scratch |

## Tested

- My turn (21:42 UTC): `--check` under the lock, exit 0 (24 rules, 51 specimens, 0 waiting), after two stops fixed in my words block (a name used before it was defined; S76's title keeps a no-break space before "percent"); then the write under the lock, exit 0. `git status` before and after the run: only `chapters/23-social-and-video.json`, `specimens/manifest-social.json` and `s-23-*` specimens moved (12 changed, 15 new: Rules 23.18 to 23.24 and the files extra); no other chapter's file.
- `--page-words all` read back and checked by script (`c14/editor/partb/check_turn.py`): YouTube title 41 of 100, description 1,231 of 5,000, channel description 213 of 1,000; TikTok bio 37 of 80, photo title 78 of 90 and description 1,611 of 4,000 UTF-16 units; LinkedIn tagline field 37 of 120, posts 422, 535 and 339 of 3,000; the card's full alt 423 of 1,000; 35 cues all within AL-57; chapter 16's 0:08 and 0:30 words, the question, the step and the tagline all spoken; every word of each photo found in the description; no must-not word, em dash, en dash or "studio".
- The generator scanned: no em or en dash and no listed filler or corporate verb.
- Part B drafts (20:36 to 20:53 UTC): A38's 18 cues by script (`c14/editor/partb/cues.py`): every line 34 characters or fewer, every cue one to seven seconds and 20 characters a second or fewer, none overlapping; the title frame three seconds for seven words and the end frame five for 15 (AL-60); chapter 16's words at 0:08, 0:30 and 0:50 found word for word in the cue list.
- The post words by script against the limits read today (`c14/editor/partb/limits.py`): YouTube's title 41 of 100 and description 982 of 5,000; TikTok's photo title 78 of 90 and description 1,343 of 4,000 UTF-16 units; the LinkedIn posts 361, 535 and 339 characters, with no limit read. DL14-6's, DL14-7's and DL14-8's "must not" words: none in the drafts.
- The draft by script: no em or en dash; no filler or corporate verb; every quoted string scanned with the guide check's code and studio-word patterns, with no hit but the chart numbers chapter 16's alts also print ("chart S04").
- Every figure in the drafts compared by hand with S04's, S18's, S20's, S24's and S76's specs, S18's data and sidecar, and the data lead's DL14-3 to DL14-8.
- The brand lines' places read from chapter 02's table (`s-02-lines.html`); Rule 02.24's words read from chapter 02's JSON; Rule 20.10's title read from chapter 20's JSON.
- The Federal Register's API, three searches and two documents (20:37 to 20:38 UTC, HTTP 200), and vote.gov (HTTP 403, 20:41 UTC), for a dated step.
- DQ-6's words: `STEPS['filed']` read in the generator; slide 2's alt as drafted matches the plate's date, "January 16, 2025".
- The page of record (`c14/main/guide.html`, 19:53 UTC): 46 "the studio", each traced to a generator word field (the list above).
- `py_compile` on both generators after the edit: both compile. I removed the two bytecode files it wrote.
- The strict build on the repository as it stands, to my scratch (20:05:18 to 20:05:39 UTC): exit 1, 51 warnings, every one a kit plate older than its words (A22 5, A23 3, A25 3, A26 6, A27 2, A28 4, A29 7, A30 4, A31 2, A32 3, A33 4, A34 2, A35 4, A36 1, A37 1); 14,237,762 bytes, 24 chapters, 430 rules, 812 specimens; chapter 22 348,640 bytes (348,717 before, 77 fewer), chapter 23 347,744 (347,837 before, 93 fewer); "the studio" 31 times, all inside the stale plates.
- The kit's A22 to A37 drawn into my scratch from my words (20:06:06 to 20:06:46 UTC; A34 again at 20:07:05 after S95's cards, exit 0), with the strict build against those plates (`--app-plates`, 20:07:15 to 20:07:37 UTC): exit 0, 0 warnings, 14,237,438 bytes, 24 chapters, 430 rules, 812 specimens; chapter 22 348,587 bytes (130 fewer than before), chapter 23 347,473 (364 fewer). "the studio" on the page: 0. "studio" in chapters 22 and 23: 0; the four left on the page sit in chapters 16 (“YouTube Studio”), 20 and 21, approved and untouched.
- No "studio" in any scratch plate A22 to A37, the two chapter JSON files, any `s-22-*` or `s-23-*` specimen or either manifest.
- Em dashes: none in the two chapter files or in my added lines.
- The 37 exports the scratch kit run wrote, compared byte for byte with the repository's: 0 differ.
- `git status` after every step: only my five files and the design director's notes (not mine) changed; no stray file of mine in the repository.

## Not tested

- The kit's plates and exports from my words: not rebuilt in this turn (R-V5 is the main session's), so no frame, photo, page, PDF or caption file shows my words yet, and the renderers' alt checks have not run on them.
- The strict build after my turn: not run; the main session runs it after the kit.
- Part B's words in the generator, the kit or the page: none placed yet, so no frame, PDF or caption file holds them, and no text width is measured. The widths of the two new hinge headlines are the design director's to check.
- The cue list read aloud against a cut: no video exists.
- The research lead's limits for YouTube's channel description, TikTok's bio and LinkedIn's posts: not read today.
- `guide_check.js`: only Engineer Q (on a scratch page) and the main session run it, so the check's `codes` entry has not been rerun. My count of "the studio" on the proof page reads the HTML with the check's own pattern (`\bthe studio\b`, case-insensitive), not the check's text walk.
- The repository's plates: I did not redraw them, so the page of record still shows the old words inside the frames until the kit's rebuild.
- The new words read aloud by a listener other than me.
- A process lapse to record: at 20:07:00 UTC I ran the browser gate in the same command as S95's chart build and A34's kit build, and the gate said "WAIT: 2 browsers open" while both ran (each closed its browser; both done by 20:07:05, exit 0). I opened no browser after that, and I will run the gate alone and read it before any later run.
