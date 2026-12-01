# Chat 14, accessibility lead's notes

Started December 1, 2026, 19:59 UTC (read with `date -u`). Owner: oa-ux-accessibility-lead. Work: the chat 14 brief's section 3.5. Files held: these notes, and later `work/build/scripts/phase-2/stage_c_ch19_build.py` for chapter 19's map rows only. Scratch: `/tmp/claude-0/-home-user-Dustin-s-Command-Center/3e13566b-d36f-51c2-b4d8-79d03d8d1293/scratchpad/c14/accessibility-lead/`.

## Where I am

20:56 UTC. **AL-72 and AL-73 added at the editor's request, 20:56 UTC** (under "The editor's two questions").

20:15 UTC. **Rulings done, 20:15 UTC: AL-53 to AL-71**, for the design director (DD-4), the engineer of the new renderers and the editor. Written 20:08 to 20:10 UTC from the role file, CLAUDE.md, the brief, chat 13b's notes (AL-25 to AL-52, AL13b-1 to AL13b-10), Rules 16.10 to 16.13, A21's spec, plate and `video-frame.mjs`, chapter 23's Rules 23.1 to 23.10, DR-332 with D4-557, D4-560, D4-564, D4-705 and D4-720, and the specifications JSON; amended 20:11 to 20:15 UTC from the research lead's facts F1 to F6 (written 20:09 to 20:20 UTC; read at 20:10 and 20:11). If a later fact changes a ruling, I amend it and log the change below. The checks on the built exports follow when the main session sends me on.

## Rulings

Each ruling has a code continuing chat 13b's AL-25 to AL-52, so a specification, a rule or a check can cite it. Each names its WCAG 2.2 criterion where one applies, what passes, what fails and how I check it. Where no criterion asks for a ruling, it says it is the studio's standard. Nothing here changes an approved rule. Chapter 16's Rules 16.10 to 16.13, its plates and A21's frames are approved (DR-329) and stay as built (D4-734); where a ruling would reach them, it goes to "Not fixed" for board 2.

### The W3C's words, read December 1, 2026

Downloaded at 20:07 UTC by `curl` into my scratch (`w3c/`), every page HTTP 200; criterion text taken from each Understanding page by script. AL-25 to AL-52 quote 1.1.1, 1.3.1, 1.3.2, 1.4.1, 1.4.3, 1.4.4, 1.4.5, 1.4.10, 1.4.11, 1.4.12, 2.4.4, 2.5.8 and 3.1.1 from November 25; 1.4.3 reread today, unchanged.

- 1.2.2 Captions (Prerecorded), Level A: "Captions are provided for all prerecorded audio content in synchronized media, except when the media is a media alternative for text and is clearly labeled as such."
- 1.2.5 Audio Description (Prerecorded), Level AA: "Audio description is provided for all prerecorded video content in synchronized media." Pages for 1.2.1 and 1.2.3 read the same morning; Rule 16.12 already cites the three.
- 2.3.1 Three Flashes or Below Threshold, Level A: "Web pages do not contain anything that flashes more than three times in any one second period, or the flash is below the general flash and red flash thresholds." The page adds that the "341 x 256 pixel block represents a 10 degree viewport at a typical viewing distance" on a 1024 by 768 reference screen.
- 2.2.2 Pause, Stop, Hide, Level A: for anything moving that "(1) starts automatically, (2) lasts more than five seconds, and (3) is presented in parallel with other content, there is a mechanism for the user to pause, stop, or hide it".
- 1.4.2 Audio Control, Level A: "If any audio on a web page plays automatically for more than 3 seconds, either a mechanism is available to pause or stop the audio, or a mechanism is available to control audio volume independently from the overall system volume level."
- PDF techniques: PDF1 (alt text on images with the `/Alt` entry), PDF3 (correct reading order), PDF9 (heading tags), PDF16 (`/Lang` in the catalog), PDF18 ("the /Title entry in the document information dictionary and ... the DisplayDocTitle flag to True in a viewer preferences dictionary", for 2.4.2).
- WCAG2ICT (W3C Group Note, 11 December 2025, quoted in AL-25's notes) names "presentations, and movies" among documents, so a video file and a PDF are held to every A and AA criterion that applies to a document.

### Scope

**AL-53. What binds on YouTube, TikTok and LinkedIn, and in the video frames.** As AL-25 set for the first three platforms. YouTube, TikTok and LinkedIn own their players, their controls, where and how they draw closed captions, their crops, their avatar circles, their document viewer and their page markup. We control the video files (every frame, any burned-in caption, the motion and the sound), the caption files, the transcript page, each title, description and post's words, every alt field a platform offers, and every file we upload (thumbnail, Shorts and TikTok covers, banners, avatars, the watermark, the PDF). A video and a PDF are documents under WCAG2ICT. The rulings bind our parts. A platform's own fault goes to "Not fixed" as the platform's, and we never work around it by moving words into a picture.

### One size and contrast rule for every new export

**AL-54. The width a phone shows, the floor and the large size (1.4.3, 1.4.11; Rules 14.141, 16.11, 23.2; AL-47 extended).** AL-47 reads a 1,080 px export at 360 px: no word under 36 px (Rule 14.141, one thirtieth of the width), and a word counts as large at 72 px, or 56 px bold (one fifteenth, or 0.0519 of the width bold). Every new still export takes the same proportions of the width a phone shows of it:

| Export | Width a phone shows | Floor | Large: regular, bold |
|---|---|---|---|
| Vertical frame, Short, Shorts cover, TikTok video, cover and photo (1,080 by 1,920) | 1,080 | 36 px | 72 px, 56 px |
| LinkedIn single image (1,080 by 1,350 or 1,080 by 1,080), document page (1,080 by 1,350) | 1,080 | 36 px | 72 px, 56 px |
| LinkedIn landscape image and link card (1,200 by 627) | 1,200 | 40 px | 80 px, 62.2 px |
| YouTube thumbnail (3,840 by 2,160; a 1,920 by 1,080 layout drawn twice) | 3,840 | 128 px (64 on the layout) | 256 px, 199.1 px (128 and 100 on the layout) |
| YouTube banner (2,560 by 1,440; the web shows a band the file's full width, 2,560 by 413, at every window width, 374 px wide at 390, F1 and F2) | 2,560 | 85.3 px | 170.7 px, 132.7 px |
| LinkedIn personal cover (1,584 by 396) | 1,584 (not measured: LinkedIn refused the capture, F1) | 52.8 px | 105.6 px, 82.1 px |
| LinkedIn company cover (1,512 by 256; drawn 388 px wide at 390 with about 9 px trimmed each side, F1) | 1,512 | 50.4 px | 100.8 px, 78.4 px |

The video frames take AL-55's tiers. Contrast, on the export's own pixels: every word 4.5 to 1 against the pixels behind it, or 3 to 1 at the large size; chart marks, icons and control shapes 3 to 1 against their neighbors (1.4.11); Pillar Red never as text under the large size (2.96 to 1 on Newsprint, 4.17 on White); B in a hinge headline on Newsprint keeps DR-330's keyline (AL-48), and B is never red on Prussian. **Fails:** any word under its floor; any pair under its threshold. **Checked** by script on each PNG from the word boxes the renderer records (AL-47's method), and on the PDF's pages rendered at 1,080 px.

**AL-55. Type tiers in a video frame (1.4.3; Rules 16.11, 16.12; DD12b-R1).** A frame is read at the width Rule 16.11 sets for its shape: a 1,080 by 1,920 frame on a 390 px phone (its 37.5 px captions play at 13.5 px), a 1,920 by 1,080 frame at 960 px (its 40 px captions are the 20 px step drawn twice).

| Words | 1,080 by 1,920 | 1,920 by 1,080 |
|---|---|---|
| The chart's labels and its source line, drawn by the kit | 13 px times the frame's device scale (24.4 px at 1.875, as A21) | 13 px times the scale (26 px at 2, as A21) |
| Burned-in captions | 37.5 px on 43.125 px (Rule 16.11) | 40 px on 46 px (Rule 16.11) |
| Every other word in a chart or host frame (the name plate, a label) | 36 px or more | 40 px or more, so no word outside the chart is smaller than the captions |
| Every word on a title or end frame | 36 px or more | 64 px or more (13 px in a 390 px player in the feed) |
| The title frame's question and the end frame's step | Large: 72 px, or 56 px bold | Large: 128 px, or 100 px bold |
| Large, for contrast | 72 px, or 56 px bold (AL-47's 360 px reading, stricter than 390) | Chart and host frames 48 px, or 37.3 px bold (at 960); title and end frames 128 px, or 100 px bold |

The title and end frames take the larger sizes because a feed plays them first, muted, at about 360 px wide, and the title frame stands in as the poster (Rule 16.13). A chart's labels stay at the kit's size because the voice reads every figure and its source (Rule 16.12) and the transcript links the table; where CD12b-S4 draws S04 across the title-safe width, any larger scale the design director and data lead choose passes. **Fails:** a word under its tier; a title frame's question or an end frame's step under the large size. **Checked** by the renderer's word records (`video-frame.mjs` already records each word's size and part) and by script on the exported PNGs.

### The video frames

**AL-56. Closed captions on every video, open captions only where nothing else works (1.2.2; Rule 16.11).**
- YouTube: the WebVTT file, closed; YouTube lists both `.vtt` and `.srt` among the 16 formats it takes (F6, 2734698). A Short takes the same file if YouTube Studio offers it for that Short, which no page read today states; otherwise the Short is a cut that takes none (below). LinkedIn: the SubRip file, which LinkedIn requires attached before a captioned video posts (F4, a552177). X: the SubRip file. Our pages: `<track kind="captions" srclang="en" label="English" default>` with the WebVTT file (Rule 16.13). TikTok and Instagram's Reels: no official page read names a caption file (F6), so the app's own captions, corrected word for word before posting (Rule 16.11).
- Burned-in captions only on a cut for a platform that takes no file and draws no captions of its own, inside AL-58's caption zone, with closed captions off that video, so each line shows once (Rule 16.11).
- So the landscape master carries no burned-in captions, and the vertical master for TikTok and Reels carries none while the app's captions serve. Where the guide draws captions on a landscape frame, the plate names them in words as the player's closed captions, drawn to show where they land, so a builder never burns them into a cut that also takes a file.
- **Fails:** a cut with both closed and burned-in captions; a cut posted with automatic captions nobody corrected; a platform that takes a file posted without one. **Checked** on the specs and the posting checklist's words; the person's word-for-word check against the final cut is Rule 16.11's and goes to "Not tested".

**AL-57. The caption file (1.2.2; Rules 16.11, 16.12).** One list of cues, written out as WebVTT (`.vtt`) and SubRip (`.srt`) with the same words and times.
- UTF-8. The WebVTT file starts `WEBVTT`; SubRip cues are numbered from 1 with `00:00:00,000` times.
- Each cue one or two lines, broken at a phrase: 42 characters a line at most in the landscape cut's file, 34 in the vertical cut's (Rule 16.11's figures).
- Timing, the studio's standard: each cue on screen 1 second or more and 7 seconds or less, at 20 characters a second or fewer; cues never overlap.
- Speakers: named at the start of a cue, "Dustin Cathcart:" (in WebVTT also as `<v Dustin Cathcart>` on that cue), when AL-72 says so. Sounds that carry meaning in square brackets, "[gavel]"; music where it starts, "[quiet music]", and where it stops.
- Figures as the voice says them and as the chart prints them: "3.7 points", never "37" (Rule 16.11's failure). The source line as spoken (Rule 16.12); under DR-350's shorter on-screen line, the whole source line in the captions file and the description, as Dustin's answer says.
- No cue settings (`line`, `position`, `size`, `align`) and no `::cue` styles, so each player's and each viewer's caption settings apply, and none is needed because AL-58 keeps the frame's own words out of the caption zone.
- **Fails:** the two files differ in a word or a time; a line over its length; a cue under 1 second, over 7 or over 20 characters a second; a missing speaker or bracket; a cue setting. **Checked** by script that parses both files.

**AL-58. Caption-safe areas: the caption zone, kept for captions alone (1.2.2; Rule 16.11).** A viewer who reads captions needs every word of the frame too, and the player's closed captions cover whatever sits under them. So:
- Every frame has a caption zone: the box where burned-in captions sit and where the player's closed captions land. No word or mark the frame carries (the chart, its source line, the name plate, a title or end frame's words) sits in it, in any frame, burned-in captions or not.
- No page read today places any player's closed captions, and YouTube's player refused the capture (F5), so the zones follow A21's bands and Rule 16.11's two lines, inside EBU R 95's graphics-safe box (96 px each side, 54 px top and bottom, F5), which A21's studio insets already match: **landscape** x 96 to 1,824, y 848 to 972 (two 46 px lines with 16 px above and below, the foot on the 108 px control band A21 keeps clear); **vertical** x 120 to 780, y 1,128 to 1,248 (two 43.125 px lines with 16 px above and below, the foot on the vertical safe area's foot, clear of TikTok's button column at x 780). The vertical zone sits inside the new combined vertical safe area too (top 288, right 192, bottom 672, left 120, with TikTok's column x 780 to 888 from y 840, F5). Where a later fact or a device test places a player's captions elsewhere, the frame's words also keep out of that box, for every platform the cut posts to.
- Burned-in captions sit inside the zone and inside every safe area of every platform the cut posts to.
- The overlay draws the zone as its own box, named "Caption zone" in words, on the plate and in the safe-areas export.
- **Fails:** a frame word whose box meets a caption zone; a burned-in caption outside it. **Checked** by script on the renderer's word boxes, as `video-frame.mjs` checks the excluded boxes today.

**AL-59. A transcript with every video (1.2.1, 1.2.3, 1.2.5; Rule 16.12).** Rule 16.12 sets it; this ruling fixes what passes.
- Live HTML on the video's page on our site: `lang="en"`, the video's title as its heading, the length and date, the finding in one sentence, then in order every spoken word with its speaker, each sound that matters in brackets, an "On screen:" line for every word a frame shows that nobody says (a chart's title, the address on the end frame), each chart linked to its table, and the step with its link.
- Linked from every post by words that name it (2.4.4): YouTube's description, LinkedIn's post, X's post, our page. No TikTok page read today says a video's caption (2,200 characters) takes a working link (F3), so a TikTok post's words say where the transcript is, in words, and the profile's link reaches it.
- **Fails:** a frame word missing from the transcript; a post with no route to it. **Checked** by script: every word in every frame's alt found in the transcript, and each post's words.

**AL-60. Title and end frames (1.2.5, 1.4.3, 2.4.4; Rules 16.10, 12.3, 23.3; DR-55, DR-302, DR-308).**
- **Spoken.** Every word on a title or end frame is said while the frame shows, so audio description needs nothing more (1.2.5): the question is the first sentence (Rule 16.10); the step and the address are said on the end frame.
- **Time on screen,** the studio's standard: 3 seconds or more, and 1 second for every three words on the frame, whichever is longer.
- **Size and contrast:** AL-55's title and end rows. L8 signs the top corner (Rule 12.3), a logotype, held at 3 to 1 against its ground as AL-30 (b) holds identity images.
- **The end frame's words:** the step, and our address only as DR-55 and DR-308 allow, written to be read aloud; a handle as a labeled Illustrative slot (DR-302), the word "Illustrative" on the frame beside it.
- **YouTube's end screen:** up to four elements over the last 5 to 20 seconds, placed in YouTube Studio (youtube.end_screen). Elements snap to a grid in YouTube Studio, do not show on mobile web, and a viewer can hide them (F2, 6388789). So the end frame keeps its words in one part of the title-safe area and leaves the rest empty for the elements, so no element covers a word; the step stands whole in the frame's words and the voice without any element; and the step's link goes in the description in words. YouTube's watermark is suppressed during end screens (F2); while it shows, no frame word sits under it (AL-65).
- Both frames keep their words out of the caption zone (AL-58), since captions run on.
- **Fails:** an unspoken word on either frame; under 3 seconds; a word under its tier or contrast; an element box over a word. **Checked** on the storyboard's script and timings against the frames' words, and on the PNGs.

**AL-61. Contrast on each frame (1.4.3, 1.4.11; Rules 05.3, 16.11).** On every frame's pixels: words at AL-55's thresholds; burned-in captions Newsprint on an opaque Charcoal band, 13.29 to 1 (Rule 16.11), never a see-through box, whose ratio would change with the picture under it; a name plate or label over the camera picture on its own opaque Charcoal or Newsprint plate, never on the picture; chart marks 3 to 1 against their ground; no word relies on a platform's text shadow; one working red a frame at most. A word that moves is measured at the start, middle and end of its motion, since it may cross grounds. **Fails:** any pair under threshold on any of those stills. **Checked** by script on each exported still; the finished video file goes to "Not tested" until a cut exists.

**AL-62. Motion and flashes (2.3.1, 2.2.2, 1.4.2; Rules 16.10, 16.13, 17.1 to 17.5).**
- **No flash.** Never more than three flashes in any one second. A cut between a light full frame (Newsprint, White) and a dark one (Charcoal) is a large change in luminance over the whole screen, far over the 341 by 256 px block, so no two such cuts fall within one second, and nothing in a frame blinks, strobes or flickers; Pillar Red never flashes. A Short or a TikTok loops by itself, so the seam from the end frame back to the title frame counts as a cut.
- **Motion in the video** keeps to Rule 17.5's slide, draw and land at Rule 17.2's tokens: no zoom and pan over a chart, no shake, no parallax, no looping part, and no word-by-word animated or color-highlighted captions; a caption appears and leaves whole.
- **Sound.** Music sits under the voice and stops while a figure is read (Rule 16.10). The studio aims at 1.4.7's AAA figure: background sound 20 dB or more under the speech.
- **The players.** Feeds autoplay and loop: that is the platform's (AL-53). Muted autoplay is why the title frame carries the question in large words (AL-55). On our pages Rule 16.13 holds: nothing plays until a reader presses Play, captions on at the start where the player allows (1.4.2, 2.2.2).
- **Fails:** two light-dark cuts within a second; a blink; motion outside Rule 17.5. **Checked** on the storyboard's cut list by script; the finished cut through a flash analysis tool (such as the Trace Center's PEAT) goes to "Not tested" until a cut exists, and to Rule 19.9's device script.

**AL-63. Frames on the guide's plates (AL-51; 1.1.1, 2.1.1, 4.1.2, 2.4.6).** Each frame is a C4 picture, named by an alt that carries every word it shows (D4-211, D4-299; `alt_misses` in `video-frame.mjs`). A frame that shows captions sets the caption file's cues beside it as live text, as Rule 16.11's correct plate does, or a line opens the file. The overlays: lines and boxes at 3 to 1 on every ground they cross, with Newsprint twins on solid boxes and circles as well as dashed edges (AL13b-3); each label inside its own box and never over a frame's word (AL13b-6, QC13b-5); labels 13 px or more at the frame's drawn scale at all four widths, or drawn inside the picture (CL12b-1, D4-733); a failure plate's overlay starts off (CD12b-S2). A plate holds one switch, or each switch names its row in words (AL13b-7). **Checked** by my walk of the plates and the guide check (the main session's).

### The YouTube thumbnail, banners, the watermark and every avatar

**AL-64. The YouTube thumbnail and the Shorts cover (1.1.1, 1.4.3, 1.4.5).**
- YouTube gives a thumbnail no alt field and prints the video's title as live text beside it. So the thumbnail's words are the title's words or fewer, and it carries no word or figure the title and the description do not (as AL-43). The same holds for a Shorts cover and a TikTok cover (the post's words carry it).
- Sizes: AL-54's rows. The headline at the large size, 100 px bold or 128 px on the 1,920 layout (200 and 256 in the 3,840 file), so it reads as large text in a 360 px feed.
- The smallest width YouTube draws a thumbnail is not measured: the watch page sent the browser to Google's bot check (F5). Wherever YouTube draws it smaller than a phone's feed, its words need not read, since the title beside it carries them. Until a measure exists, the plate shows it at 360 px, a phone's feed, and prints the headline's drawn height beside it.
- YouTube draws over a thumbnail: the length at the lower right, a progress bar along the foot for a watched video, and buttons on hover; none was measured today. Words and marks stay inside the 1,920 layout's title-safe insets (96 and 54 px, EBU R 95's and A21's) and, the studio's estimate, out of the lower right 20 percent of the width and of the height (384 by 216 px on the layout).
- A Shorts cover is 2,160 by 3,840 (9:16), and YouTube puts a 4:5 thumbnail on a vertical video in places (F2, 72431). So its words stay inside the centered 4:5 box, 1,080 by 1,350 on a 1,080 by 1,920 layout (y 285 to 1,635), the studio's guard against a crop no page describes.
- **Fails:** a word the title lacks; a word under its floor; the headline under the large size; a word in a covered box. **Checked** on the PNG with the boxes drawn over it, and against the title's words.

**AL-65. Avatars at their smallest size (Rules 03.4, 04.7, 23.1; AL-49; 1.1.1).** Each platform's avatar is ampersand B on the Charcoal tile (DR-116), B 58 percent of the tile's height (Rule 23.1).
- **B's minimum.** B meets Rule 03.4's 16 px only where a platform draws the avatar 27.6 px or larger (16 divided by 0.58). The plate shows each avatar at its platform's smallest drawn size, from the research lead's facts, with B's drawn height printed beside it. Measured or stated today (F1, F2, F4): YouTube 98 px (its help page), 160 px on the channel page at 1,440 and 1,024, 72 px at 390, so B stands 56.8, 92.8 and 41.8 px; TikTok 172 px at 1,440 and 140 px at 390, B 99.8 and 81.2 px; LinkedIn's company logo, a square tile, 128 px on the page, 64 px in the sign-in prompt and 48 px in the "Affiliated pages" list, B 74.2, 37.1 and 27.8 px. All clear 16 px. The smaller places (beside a comment, a reply or a post in each feed) were not measured: YouTube's watch page and LinkedIn's signed-in pages refused or need a login. For those: 36 px gives 20.9, 32 px gives 18.6, 28 px gives 16.2, 24 px gives 13.9. Where a platform draws it under 27.6 px, B stands under its minimum at that size. That is the platform's scaling of our file, recorded under "Not fixed" for the design director: B may grow inside a square crop (LinkedIn's company logo is a square), or stand as it is. I do not bend Rule 03.4, and it is no WCAG fault: an avatar is a logotype (1.4.3's exception).
- **Its ground.** Signature red on Charcoal, 4.49 to 1. In a dark theme whose ground is near Charcoal the tile disappears and B stands on that ground: red on black is 5.04 to 1, so B keeps 3 to 1 on the darkest ground; the tile's edge on White is 18.73 to 1. The file is opaque, never transparent (LinkedIn shows a transparent logo on white, per linkedin.page_logo).
- **Its name.** Each platform names the avatar by the account's name, so the channel, the page and each account are named "Oath & Action" in words (1.1.1 through the platform's text).
- **TikTok's ads template** keeps "the key element" inside a centered circle 66/98 of the width (F3), a radius of 364 px at 1,080, and B's corners stand 423 px from the center (Rule 23.1). That template is for ads, and the organic profile draws the full circle (F1), so it is no fault here; it goes to the design director as information.
- **LinkedIn's personal profile** shows Dustin's own photograph (linkedin.avatar_personal). It follows Rule 16.7; if LinkedIn offers an alt field for it (the research lead), the alt says who he is and what the crop shows.
- **YouTube's watermark** (150 px or more, under 1 MB) is B on the Charcoal tile and holds no words. It shows in landscape view only, for the last 15 seconds, from a set time or throughout (F2); its place is not stated or measured. Until it is, the studio's estimate: the title-safe area's lower right 192 by 192 px (x 1,632 to 1,824, y 780 to 972) holds no frame word.
- The avatars set in chat 13b (X, Threads, Instagram, Substack) take the same check at the sizes Rule 23.1 lists.
- **Fails:** a transparent file; B under 3 to 1 on any ground; an account not named in words. B under 16 px at a platform's size is recorded, not failed. **Checked** on each export scaled by script to each listed size, with B's ink height and its edge ratios read from the pixels.

**AL-66. Banners (1.1.1, 1.4.3; AL-49).**
- No page read today gives a banner or cover an alt field (F2, F4), and TikTok's profile has no banner (F1). Any words on a banner repeat word for word in the channel's description or the page's tagline or About text.
- YouTube: the web shows the same full-width band at every window, 2,560 by 413 px (y 514 to 926), drawn 374 px wide at 390 (F1, F2); the TV and the app were not measured. So every word and mark sits inside both that band and YouTube's own safe area (1,544 by 423, centered): x 508 to 2,052, y 514 to 926, at AL-54's 85.3 px floor. The avatar does not overlap the banner on YouTube's web pages (F1).
- LinkedIn's company cover: every word and mark clear of the logo's footprint at both widths, x 55 to 564, y 111 to 256 of the 1,512 by 256 file (F1), clear of about 9 px at each side, and away from the lower right, which LinkedIn's page asks to keep free (a563309). LinkedIn's personal cover: the footprint is not measured (HTTP 999, F1), so a studio box stands in at the lower left, labeled so, as AL-49 did for X.
- **Fails:** a word not repeated in text; a word in a footprint, a crop or the trimmed corner; a word under its floor. **Checked** on each export with its crops and footprints drawn over it.

### LinkedIn's document post

**AL-67. The PDF a screen reader can read (1.1.1, 1.3.1, 1.3.2, 1.4.5, 2.4.2, 2.4.4, 3.1.1, through WCAG2ICT; PDF1, PDF3, PDF9, PDF16, PDF18).** The exported PDF passes all ten:
1. **Tagged:** a structure tree, and `/MarkInfo` with `/Marked true`.
2. **Title:** `/Title` in the information dictionary and the XMP metadata, with `/ViewerPreferences` `/DisplayDocTitle true` (PDF18), the same words as the document title the post gives LinkedIn.
3. **Language:** `/Lang` set to `en-US` in the catalog (PDF16).
4. **Real text:** every word a reader sees is text in the file, with embedded fonts that map to Unicode, so extraction gives each page's words; no word is a picture or an outline (1.4.5). LinkedIn's "flatten layers" means no optional content layers, and the text stays text. No encryption and no permission that blocks copying or assistive technology.
5. **Reading order:** the structure's order is the page's order: headline, body, chart, source line, the page's place, the sign-off (PDF3, 1.3.2).
6. **Headings:** the first page's title an H1, each later page's headline an H2 (PDF9).
7. **Figures:** each chart or picture a Figure with alt text, the chart's finding as Rule 19.2 writes it (PDF1); bands, rules and other decoration as artifacts; the sign-off an artifact where the page's text names Oath & Action, else a Figure with the alt "Oath & Action" (AL-28's reasoning).
8. **Pages:** one whole thought a page, no sentence running to the next, and each page's place ("2 of 6") in text (AL-50).
9. **Links:** a printed address is a live link whose words say where it goes (2.4.4), only as DR-55 and DR-308 allow.
10. **Size and contrast:** AL-54's row, 36 px or more on a 1,080 px page and 4.5 to 1, read from each page rendered at 1,080 px.

How: Chromium's PDF writer from an HTML source with `lang="en"`, a `<title>`, real headings and alts, through Playwright's `page.pdf({ tagged: true, outline: true })`, with a post-step for `/DisplayDocTitle` if Chromium does not write it. **Checked** by script with `pypdf` 6.17 (installed) on the catalog, the metadata, the structure tree's order and its alts, and `pdftotext` (installed) for the words in order against the page words. veraPDF is not installed, so a PDF/UA-1 validation and a screen reader on the PDF go to "Not tested".

**AL-68. What the post's own words carry (1.1.1, 2.4.4; AL-46, AL-50).** LinkedIn's viewer shows each page as a picture; no page read today says it passes the PDF's tags or takes alt text per page; a title is required; and "members who can view your post will be able to download your document as a PDF" (F4, a518909), with no word on whether that file is ours unchanged. So the post carries the document's reading without the PDF:
- The document title LinkedIn asks for names the subject in words, the same as the PDF's title.
- The post's words give the finding in a sentence or two, the source's publisher, title and period, one line saying how many pages and what they step through, and the link to the same document on our site (the tagged PDF, and an HTML page with every word), last on its own line, within LinkedIn's post limit, which no page read today states.
- No page holds a word or figure the linked page lacks.
- The file uploaded is the tagged PDF as exported, so a reader who downloads it gets ours if LinkedIn serves the original. Whether the downloaded file keeps the tags goes to the device script.
- **Fails:** a post without the finding, the source's three parts or the link; a page word missing from the linked page. **Checked** by script on the spec's words.

### Alt text and words for each new export on each platform

**AL-69. Which words go where (1.1.1; Rules 19.2, 19.4, 23.3; AL-45, AL-45a, AL-46).** Every export's spec carries `alt` (full: every word in reading order, then what the drawing shows, B written "and", 1,000 characters or fewer) and `alt_short` (the headline and the finding in a sentence), as AL-45 set. Where a platform gives a picture no alt field, the spec also carries `carried_by`, naming the text that carries its words, and the picture holds nothing that text lacks.

| Platform | Export | Alt field | Carried by |
|---|---|---|---|
| YouTube | Thumbnail, Shorts cover | None | The video's title; the description |
| YouTube | Banner | None found (F2) | The channel's description |
| YouTube | Avatar, watermark | None | The channel's name, "Oath & Action" |
| YouTube | Video | Captions file (AL-57) | The description: finding, source, transcript link (AL-59) |
| TikTok | Video cover | None | The video's description |
| TikTok | Photo carousel | None found on the developer pages (F6) | The description (4,000 characters) holds each photo's words, the title (90) the headline, and the photos hold no others |
| TikTok | Avatar | None | The account's name |
| LinkedIn | Single image | LinkedIn's "ALT" field (F4) takes up to 4,086 characters and recommends under 120: the full alt goes in, since it holds every word on the picture and stays under 1,000; if the composer refuses it, `alt_short`, and the post's words carry the rest | The post's words |
| LinkedIn | Document | None per page found (F4) | AL-67's tagged PDF and AL-68's post words |
| LinkedIn | Link card | None | The post's words and the linked page's title |
| LinkedIn | Video | SubRip file (AL-56) | The post's words, with the transcript link |
| LinkedIn | Personal and company avatars and covers | None found (F4) | The names, the headline or tagline, the About text |
| Our pages | Video poster | The poster's alt gives its words (Rule 16.13) | The card's live title and summary |
| The guide | Every frame on a plate | The frame's alt, every word it shows | |

**Fails:** an export without both alts, or without `carried_by` where it has no field; a full alt that misses a word on the picture; an alt over the platform's limit. **Checked** by script on each spec against each export's word records (`alt_misses`).

**AL-70. Post words on the new platforms (AL-46 extended; 2.4.4).** The YouTube title names the question; the description's first lines, the part shown before "more", carry the finding and the source's publisher, title and period, then the transcript's link. TikTok's description carries the finding and the source, and where it takes no link, says where the transcript is. LinkedIn's post as AL-68. On all three: capitalized hashtags (#PublicRecords), no emoji for a word or as a bullet, no letters from Unicode's mathematical alphabets, the link last on its own line, each inside the platform's limit: YouTube's title 100 characters and description 5,000 (F2); TikTok's video caption 2,200, a photo post's title 90 and description 4,000, counted in UTF-16 units (F3); LinkedIn's post limit not read today. **Checked** by script on the spec's words.

### DR-332 on chapter 23's new page plates

**AL-71. Under 48em (DR-332; D4-557, D4-560, D4-564, D4-705, D4-720; 1.4.10, 2.4.4, 2.5.8).**
- **Page plates,** the rows that draw a whole page or its first screen at 1,440 or 1,024 px: the YouTube channel page, the LinkedIn personal profile and company page, and the TikTok profile if it is drawn wide. Under 48em they show their 390 and 360 px frames first, 32 px apart, then each wide frame as a line that opens its export at true size, in D4-564's form, "Open the {w} px page in the {theme} theme at true size", each line a link 24 px tall or more in the small body style, 8 px apart (D4-560). The wide frames stay in the markup and show from 48em as approved (D4-705).
- **Wide frames that are not pages** (the 1,920 by 1,080 video frames, the YouTube thumbnail, the banners, LinkedIn's landscape image and link card) stay pictures, as D4-557 keeps a part's frame, and under 48em each gains a line that opens its PNG at true size, "Open the 1,920 by 1,080 px frame at true size", in the same form. Where a plate also holds the same thing's vertical or phone view, that view shows first.
- **At every width:** a line opens LinkedIn's PDF ("Open the LinkedIn document, a tagged PDF of 6 pages", with the count as built), since it is the accessible form of what the plate shows; and the caption file and the transcript each have a line, or their words print beside the frame (AL-63).
- **Passes:** at 390 and 360 px, no wide page frame shows in a page plate; every line is 24 px tall or more, names its width and theme or its file in words, and opens a file that exists (relative, as DR-332's lines are); at 1,440 and 1,024 px nothing moves. **Checked** by my walk at 390, 360 and 1,440 px and a script that resolves each line's address.

### The editor's two questions (asked through the main session, 20:54 UTC; ruled 20:55 to 20:57 UTC)

**AL-72. Naming the speaker in the cues (1.2.2; Rule 16.11; AL-57 narrowed).** A caption names a speaker so a viewer who reads the captions knows who is talking where the picture does not show it. Name the speaker at the start of a cue in four places: the first cue of every cut; the first cue after the voice changes to another person; the first cue of a person who is never seen, such as an official in a recorded clip; and the first cue after a stretch where two voices could be confused. A sole voice that carries on from on camera to over a chart, a title or an end frame is the same speaker, and the viewer has just seen him with his name plate, so he is not named again. In A38, then, Dustin is named at cue 1 only, as the editor drafted, and cue 4 stays "Citizens 18 to 24 reported voting" over "at 47.7 percent, down 3.7 points". A Short, a TikTok or a clip cut from the video starts its own cue list, so its first cue names him again, since a viewer may meet that cut first. The transcript names him at its first line and at every change (AL-59). The WebVTT voice tag `<v Dustin Cathcart>` sits only on a cue that prints the name, so the two files hold the same words. **Fails:** a cut whose first cue names no one; a change of voice with no name. **Checked** by script on the cue list against the script's speakers.

**AL-73. DR-350's version B: where S04's whole source line goes when the screen shows a shorter one (1.2.2, 1.2.3, 1.2.5; Rules 13.6, 16.11, 16.12; DL14-5).**
- **What WCAG asks.** 1.2.2 asks captions for the audio: what is said and the sounds that matter. A source line nobody says is not audio, so 1.2.2 does not ask for it in the captions. Set as cues, it would tell a viewer who reads captions that someone said it. 1.2.5 asks that what the picture shows and the voice does not say reach a viewer who cannot see. In version B the picture shows the shorter line, so every fact on that line is said while the chart shows: the publisher, the survey, the table and the period. In version A's cue list, cues 11 to 14 say the "Census Bureau's survey", "Table A-1 of the survey's voting supplement" and "November 2020 and 2024", so version B keeps those cues, and a script checks each fact of `source_short` against them. The rest of the whole line (Table 1 with the Source and Accuracy statements, the dates retrieved, "self-reported", the margins' method) is not on screen in version B, so 1.2.5 asks nothing of it. It is the citation Rule 13.6 asks for, and it belongs where a reader can read it at their own pace. 1.2.3, at Level A, accepts the transcript as the alternative.
- **Not a cue.** The whole line takes no cue in version B. The chart's time is full of spoken cues, and cues never overlap (AL-57). A second, stacked cue would make four lines, over Rule 16.11's two, and nobody could read both inside 20 characters a second. A cue of its own in a silent hold would need about 20 seconds of held chart for the line's 401 characters at 20 a second, a pause added only for reading, and the brackets would still give unspoken words the captions' voice. The editor's split, `cues_b`, does not become cues.
- **Where it goes, word for word, read from `s04.json`'s `source_line` at build (DL14-5):** (1) the video's description on every platform, after the first lines that carry the finding and the source's publisher, title and period (AL-70); 401 characters fit YouTube's 5,000 and TikTok's 2,200, and LinkedIn's limit is still unread; (2) the transcript, as a "Source:" line at 0:08 where the chart appears, with the link to S04's table, in both versions; (3) the chart's page with its table (DL14-5). If board 2 wants the file itself to hold the line, a WebVTT `NOTE` block at the head of the file may carry it, since players do not show `NOTE` blocks. It then reaches no viewer, SubRip has no such form, and AL-57's same-words check reads cues only.
- **What this does to DR-350's words.** DR-350 describes version B as "the whole line in the captions file and the video's description". Read as the captions a viewer sees, that cannot be met unless the voice reads the line, which is the one way it reaches caption readers and blind viewers alike: the editor estimates about 25 seconds more, and the editor's split, at 34 characters or fewer a line, then serves as spoken cues. So board 2 should show Dustin three things beside version A: version B with the line in the description and the transcript (this ruling); a `NOTE` in the WebVTT file if he wants the file to carry it; and version B with the voice reading the line, with its length. The whole line stands in the chapter until he chooses (DR-350).
- **Fails:** a cue that sets words nobody says; a fact of `source_short` the voice does not say while the chart shows; a description or transcript without the whole line word for word. **Checked** by script on the cue lists, `source_short`, the descriptions and the transcript.

### The research lead's facts, and what they changed

Read at 20:10 to 20:11 UTC (F1 to F6). Amended 20:11 to 20:15 UTC:
- AL-54: the YouTube banner's row reads the full-width web band (2,560 by 413, 374 px wide at 390; F1, F2), so its floor is 85.3 px, not the 51.5 px a 1,546 px phone crop gave; the LinkedIn covers' rows name the measure and the refusal (F1).
- AL-56: YouTube takes `.vtt` and `.srt` (F6); LinkedIn requires an attached SRT (F4); no TikTok page names a caption file (F6); no page says whether a Short takes one.
- AL-58: no player's captions placed or measured (F5); the zones now cite EBU R 95's graphics-safe box, which A21's insets match, and the vertical zone sits inside the new combined vertical safe area (F5).
- AL-59 and AL-70: TikTok's caption 2,200, a photo post's title 90 and description 4,000; no page says a TikTok caption takes a link; YouTube's title 100 and description 5,000 (F2, F3).
- AL-60: the end screen's grid, its absence on mobile web and a viewer's power to hide it (F2), so the step stands without any element.
- AL-64: the thumbnail's smallest width unmeasured (F5), so the plate reads it at 360 px; the Shorts cover's words kept inside a centered 4:5 box (F2's 4:5 thumbnails for vertical videos).
- AL-65: the avatar sizes measured or stated (F1, F2, F4): the smallest measured, LinkedIn's 48 px list, puts B at 27.8 px, over 16; the feeds' and comments' smaller sizes were not measured; TikTok's ads circle noted as information (F3); the watermark's times and landscape-only display (F2), its place a studio box.
- AL-66: no banner alt field found (F2, F4); YouTube's word box is x 508 to 2,052, y 514 to 926; the avatar does not overlap YouTube's banner (F1); LinkedIn's company logo footprint x 55 to 564, y 111 to 256 (F1); the personal cover's footprint a studio box (F1, refused).
- AL-68 and AL-69: LinkedIn's alt field takes 4,086 characters and recommends under 120, so the full alt goes in; a document post's readers may download it "as a PDF" (F4); no per-page alt found; no alt field on YouTube or TikTok (F2, F6).
- Unchanged by the facts: AL-53, AL-55, AL-57, AL-61 to AL-63, AL-67, AL-71.

### What I check when the builds land

Contrast and size on every new export's pixels (AL-54, AL-55, AL-61, AL-64 to AL-66); the caption zones and the safe-area overlays on the frames and plates (AL-58, AL-63); the caption files (AL-57); the PDF's structure, words and pixels (AL-67); every spec's alts and words (AL-69, AL-70); the plates at 1,440, 390 and 360 px (AL-71); chapter 19's map rows for the criteria the new rules state (1.2.1, 1.2.2, 1.2.3, 1.2.5, 2.3.1 and the others named here).

## Routine calls

- D4-xxx | Rulings take codes AL-53 onward | Chat 13b's AL-25 to AL-52 are cited by chapters 22 and 23; one series keeps every citation unique
- D4-xxx | Every new still export takes AL-47's proportions of the width a phone shows of it: the floor one thirtieth, the large size one fifteenth, or 0.0519 bold | AL-47 reads a 1,080 px export at 360 px with Rule 14.141's 36 px floor; a banner or a thumbnail a phone shows at another width needs the same reading
- D4-xxx | A video frame's chart words keep the kit's 13 px at the frame's device scale, every other word takes a larger tier, and a title or end frame's question and step take the large size | A21 and Rule 16.11 are approved on that basis (DD12b-R1); the voice and the transcript carry each figure (Rule 16.12); a feed plays the title frame first, muted, at about 360 px
- D4-xxx | The caption zone holds captions alone, in every frame, with burned-in captions or without | A player's closed captions cover whatever sits under them, and a viewer who reads captions needs the frame's words too
- D4-xxx | A platform drawing our avatar under 27.6 px puts B under Rule 03.4's 16 px; that is recorded for the design director, not failed | The avatar is a logotype, outside 1.4.3, and the platform scales our file; Rule 03.4 is identity's to bend or keep
- D4-xxx | The YouTube banner's words are sized for the full-width band the web shows, 2,560 px drawn 374 px wide at 390, and kept inside both that band and YouTube's 1,544 by 423 safe area | The research lead measured the web band at every window (F1, F2); the 1,546 px phone crop in third-party guides appears on no YouTube page
- D4-xxx | On LinkedIn the full alt goes in the ALT field, not a 120-character one | The field takes 4,086 characters (F4) and a reader needs every word on the picture; LinkedIn's 120 is a recommendation
- D4-xxx | A sole speaker is named at the first cue of each cut and again only when the voice changes (AL-72) | The viewer has just seen him with his name plate; a cut a viewer may meet first starts its own list and names him
- D4-xxx | Version B's whole source line takes no cue; it goes word for word in every description and in the transcript, and a WebVTT NOTE may hold it in the file (AL-73) | 1.2.2 asks captions for the audio, cues never overlap and the chart's time is full; board 2 shows Dustin the voice-read option beside it

## Done

- **Rulings (brief 3.5, first part):** AL-53 to AL-71 under "Rulings", written 20:08 to 20:10 UTC and amended from the research lead's F1 to F6 from 20:11 to 20:15 UTC. Rulings done, 20:15 UTC.
- **The editor's two questions** (relayed by the main session at 20:54 UTC; the editor's open items 4 and 5 and ED14-3): AL-72 (naming the speaker) and AL-73 (version B's whole source line), written 20:55 to 20:57 UTC; AL-57's speaker bullet now points to AL-72.

## Requests

- **Research lead** (what F1 to F6 left open, each a studio estimate until read or measured): LinkedIn's post limit (AL-68, AL-70); whether a YouTube Short takes a caption file (AL-56); where YouTube draws the watermark, a thumbnail's covering parts and its smallest width (AL-64, AL-65); the avatars' sizes beside comments and posts in each feed (AL-65); the personal LinkedIn cover's footprint (AL-66).
- **Design director** (DD-4): cite the AL codes where a spec meets them; the sizes AL-54 and AL-55 set; the caption zones of AL-58 drawn and named in each frame's overlay; the end frame's word area left clear of YouTube's end-screen elements (AL-60); whether B grows inside LinkedIn's square company logo if the facts show a size under 27.6 px (AL-65).
- **Engineer of the new renderers:** each export's spec with `alt`, `alt_short`, `post_text` and, where no alt field exists, `carried_by` (AL-69); every word's box, size, weight and part recorded with the export, as `video-frame.mjs` does today, and a check that no frame word meets a caption zone (AL-58); the two caption files from one cue list (AL-57); the PDF through `page.pdf({ tagged: true, outline: true })` with `/DisplayDocTitle` and `/Lang` set, from markup with headings and alts (AL-67); overlays with Newsprint twins on every solid box and circle (AL-63, AL13b-3).
- **Editor:** every alt pair, the `carried_by` texts, the post words inside each limit (AL-69, AL-70); the caption cues with speakers, brackets and figures as spoken, the transcript and its "On screen:" lines (AL-57, AL-59); the title frame's question and the end frame's step, both spoken (AL-60); the document title and the post words that carry the PDF (AL-68).
- **Main session, for the device script:** a screen reader on LinkedIn's document post and on the PDF, and whether the PDF a reader downloads from the post keeps its tags; each player's captions, controls and watermark on a real phone and a desktop, where the caption zones of AL-58 are checked; the avatars at their smallest sizes in each signed-in feed; the finished cut through a flash analysis tool. None can run here.
- **Main session, for board 2:** AL14-1 under "Not fixed" (chapter 16's frame and YouTube Shorts' zone), beside the research lead's RL14-2.

## Not fixed

| Code | Source | Where | What is wrong | Suggested fix | Why not made | Status |
|---|---|---|---|---|---|---|
| AL14-1 | Accessibility lead, from the research lead's F5 | A21's vertical frames, `1080-light` and `1080-light-misheard` (`specs/a21-video-s04.json`, on `video.vertical`), chapter 16 | If posted as a YouTube Short, S04's right-hand labels ("Down 3.7 points", "Too close to call (−1.0)") end at x 960 and the chart's box starts at y 269, inside the Shorts zone Google publishes for ads (right 192 px from x 888, top 288 px; F5). Read from the plate's markup: the chart's 448 px drawing at 1.875 from x 120, its end-anchored labels at its right edge. Google's zone is for ads, and the organic Shorts player was not measured | Post chapter 16's vertical frame to TikTok and Reels only until board 2 decides; or redraw it inside the combined zone (x 120 to 888, y 288 to 1,248) | Chapter 16 is approved (DR-329); a fix there goes to board 2 by name (D4-734) | Open, medium, for board 2 with RL14-2 |

## Tested

- The W3C's pages for 1.2.1, 1.2.2, 1.2.3, 1.2.5, 1.4.2, 1.4.3, 2.2.2 and 2.3.1, and techniques PDF1, PDF3, PDF9, PDF16 and PDF18, downloaded 20:07 UTC, all HTTP 200, each criterion's text taken by script.
- Contrast of the pairs the rulings cite, computed by script from `work/build/tokens/tokens.css` with WCAG's formula: Pillar Red (signature red) on Charcoal 4.49, on black 5.04, on Newsprint 2.96, on White 4.17; Charcoal on White 18.73, on Newsprint 13.29, on black 1.12; Newsprint on Charcoal 13.29; Stone on Newsprint 4.29, on Charcoal 3.10.
- `pypdf` 6.17.0, `pdftotext` and `pdfinfo` present in this container; `pikepdf` and veraPDF absent.
- A21's built plate (`work/build/app-kit/plates/a21.json`) read by script for AL-58's zones: vertical band top 777.9 px, captions 1,145.75 to 1,232, band foot 1,248; landscape band top 848, captions 864 to 956, x 96 to 1,824 (layout px times 1.875 and 2). For AL14-1: the vertical chart's stack at x 120, y 269, its drawing 448 by 273 layout px, end-anchored labels at its right edge (x 960 exported).

## Not tested

- Nothing for the new channels or frames had been built when the rulings were written, so no ruling has been checked on an export yet.
- YouTube, TikTok and LinkedIn live with our files, their players' captions, their document viewer and a screen reader on any of them: they cannot be reached or signed in to from here.
