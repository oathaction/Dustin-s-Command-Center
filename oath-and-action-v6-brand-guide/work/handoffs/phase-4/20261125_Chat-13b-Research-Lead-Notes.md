# Chat 13b, research lead's notes

**Specifications JSON, last write by research lead 2 (November 28, 2026): none yet (checked 21:56 UTC; the file is as November 25 left it, SHA-256 beginning 51d4ea0d0db543cf).** Main session: kit plates that read the JSON (A09, A10, A21 and any placed since) go stale from this time; rebuild them after it.

Research lead, chat 13b, November 25, 2026 (started 00:15 UTC). Brief section 3.4: facts first, then the specifications file, the law on a commercial email's postal address, and content. Scratch: `/tmp/claude-0/-home-user-Dustin-s-Command-Center/8ef25629-e16e-52f8-8c11-3387b872b013/scratchpad/c13b/research-lead/`.

## Facts

Written 00:24 to 00:28 UTC, November 25, 2026 (F1 to F7 by 00:25, F8 by 00:28); F2's image lines corrected at 00:35 UTC after a diagnosis showed the post's images had not loaded in the browser. Sizes first, then the law, then content. Every page below was read today; the time is the `date -u` reading taken in the same command as the download (the log is `dl/times.log` in my scratch). "Read" means the page's own text came from the official domain. "Search result" means the official page refused an automated reader and the words come from what a search showed for that official address. "Studio's measure" means I measured it by capture today. The specifications file and its JSON carry the same rows (see Done).

### F1. Substack, the parts a publisher sets on the Classic theme (all read today, support.substack.com, 00:16:35 to 00:17:07 UTC)

Substack's help center answers its public article interface, so every Substack line is Substack's own text, with the article's last edit date.

| Part | Limit, in Substack's words | Where it is set | Article (edited) |
|---|---|---|---|
| Logo | "256×256 px or larger, transparent background"; "A square image" | Website editor, Assets | 4408381685268 (2026-11-12); 360055169471 (2026-11-12) |
| Wordmark | "1344×256 px or larger (a wide, horizontal image)"; it "replaces the text name in your header" | Website editor, Assets | same two |
| Header cover photo | "1600 px wide or wider", "(Classic theme only)" | Website editor, Header card, Layout: Cover | 4408381685268 |
| Email banner | "1100×220 px PNG, transparent background"; optional; "Banners only appear in emails, not on posts"; "Image must be in PNG format" | Settings, Emails, Email header & footer | 4408381685268; 360056142311 (2026-06-05); 360037832971 (2024-12-10) |
| Email header and footer content | Set separately "for free subscribers and paid subscribers" | Settings, Emails | 360056142311 |
| Mailing address in every email | "A mailing address is shown at the bottom of all emails. It can be a PO Box. You can edit that in the Details section of your settings page." | Settings, Details | 360056142311 |
| Sender name | The name can change, "but not the sender email address"; it is "[subdomain]@substack.com" | Settings, Emails | 360037829711 (2026-09-15) |
| Colors, Classic | "Background, Accent, Welcome, Header, Footer, Secondary footer, and Subscribe"; or a palette | Website editor, Colors | 360055169471 |
| Fonts, Classic | "Wordmark, Post titles, Body, and Section titles", from Substack's list; "Font size is set automatically for post titles and body text. On the Classic theme, you can resize your publication name." No upload of a font | Website editor, Fonts | 360037833231 (2026-11-12) |
| Header, Classic | Wordmark or title, its size, navigation; links as "Text or Button" on Classic | Website editor, Theme, Header card; Settings, Website, Navigation bar | 360055169471; 20512194655892 (2026-11-12) |
| Footer, Classic | Layout "Default, Centered, Two Column, or Three Column"; name banner Top, Bottom or Hidden; social links to Instagram, TikTok, YouTube, Facebook, LinkedIn or Bluesky (X and Threads are not on the list); background color; show wordmark; name size and banner color | Website editor, Footer card | 360055169471 |
| Post images, Classic | Corners "None, Default, Small, Medium, Large, or Absurd"; Cropping "Center" or "Smart" | Website editor, Assets | 360055169471 |
| Post page | Links "Underlined or in your Accent color"; drop caps; author names and photos; previous and next links | Website editor, Post | 360055169471 |
| Welcome page | Image "600×600 pixels or larger" (GIF allowed); publication name and description shown or hidden; skip link "up to 25 characters", default "No thanks"; custom background color. "While the formatting of the Welcome page can't be modified, you can change what appears on your page." It also shows the author, launch date or (over 1,000 subscribers) an approximate count, and up to 3 endorsements | Website editor, Welcome | 7999279240212 (2026-11-12); 360051505352 (2026-11-12) |
| Social and post preview image | "1200×630 px or larger"; text and image editable; cropped to Portrait (Share Center assets), Square ("Top Posts", the app's Posts tab) and Landscape (Notes, desktop dashboard, home page layouts) around a focal point; without a set crop, "a smart crop" picks "the most detail or highest contrast" | Post settings | 4408381685268; 360039016992 (2026-02-10); 55331495866772 (2026-11-05) |
| Substack's ratio table (new since November 21: the article was updated 2026-11-21 20:53 UTC) | "Portrait 9:16", "Square 1:1", "Landscape 16:9", post thumbnails "3:2", and its readings of "Instagram profile grid 4:5", "LinkedIn 1.91:1", "X 2:1". The studio reads the first three as the crop tool's three previews (the article does not tie them together in words). On a 1,200 x 630 share image: portrait 354 x 630 (only the publisher's Share Center assets), square 630 x 630, landscape 1,120 x 630, thumbnail 945 x 630. Studio choice, now the row's safe area: what a reader must see sits inside the centered 630 x 630 square | | 4408381685268 |
| Full-width post image | "Up to 1:1; taller images are cropped to 1:1"; types "avif, gif, jpg, jpeg, png, webp" | Post editor | 4408381685268; 360037832971 |
| Each image in a post | Alt text ("Edit alt text"), caption, link, a logo watermark, crop, filters; on the web editor | Post editor | 4414829453204 (2024-08-22); 48404618511508 (2026-04-20) |
| Charts in a post | "We do not currently support custom CSS or HTML in the post editor. However, we support Datawrapper charts". A chart we draw goes in as an image | Post editor | 360037832971 |
| Welcome emails | Four kinds: free, paid, imported, founding. Free: "When readers subscribe to your publication, they'll receive this email." Imported: "If you've imported a mailing list, these new subscribers will receive this email." Paid and founding need payments enabled, so a free-only publication with an imported list uses the free and the imported emails (DR-342). In "profile" mode, welcome emails start only after 2 posts; a "Custom" theme sends them at once. "The New Reader survey will be included by default in your welcome emails to free and paid subscribers if you've never edited the default welcome email templates" | Settings, Emails | 24034796625428 (2026-09-16) |
| Importing a list | ".csv, .xlsx, or .ods"; the publisher must "confirm that these subscribers have opted in" | Dashboard, Subscribers | 360037829931 (2026-08-24) |

What reaches the inbox: "Your test email reflects how the post will actually arrive in inboxes, which may not exactly match your publication's website theme. To display reliably across all email apps and devices, emails use email-safe fonts and a standard background ... a custom web font, for example, may appear in a default system font in the email." (360037832371, edited 2026-09-16, read 00:17:07 UTC.) This answers chat 10's open question in part: Substack's emails do not carry the site's fonts and background. Whether the Accent color carries into the email's buttons is not stated.

The working HTML email (DR-343) is our own file, not a Substack email; Substack writes its own email template and allows no custom HTML in posts (360037832971).

### F2. Substack's post body width, the studio's measure (`substack.body_width`)

Measured 00:21:01 and 00:21:08 UTC in one Chromium (Playwright, device scale 1), one tab, on Substack's own publication's public post "Your Substack, now with more ways to customize", https://on.substack.com/p/your-substack-now-with-more-ways (published 2026-11-12). That publication's homepage type is "newspaper", one of the Classic theme's layouts (360055169471: "The old hero layouts such as Magazine and Newspaper are on the Classic theme").

| Window | Text column (`.body.markup`) | Left edge | Body type on that publication |
|---|---|---|---|
| 1440 x 900 | 728 px | 356 px (centered) | 20 px on 32 px lines (its chosen serif) |
| 390 x 844 | 358 px | 16 px (16 px gutters) | 18 px on 28.8 px lines |

- Images in the post: Substack's image server (substackcdn.com) answered the browser's image requests with HTTP 404 (diagnosed 00:33:58 UTC; a plain download of the same images returns them), so the images drew as broken boxes and no drawn image was captured. Substack's stylesheet caps an image at normal size at the column's width (computed `max-width: 100%`), so it draws no wider than 728 or 358 px. A "large" image is capped at the window less 30 px (`img.sizing-large{max-width:calc(100vw - 30px)}`); on https://on.substack.com/p/a-guide-to-gift-subscriptions-and its box ran 1,200 px at 1440 (its set width) and 360 px at 390 (00:32:53 and 00:33:05 UTC).

- Substack serves post images at up to 1,456 px wide at normal size (`w_1456` is the widest size in the page's image addresses: 48 of 145), which is twice 728. So a chart image made 1,456 px wide draws no wider than 728 CSS px on a desktop window and 358 CSS px on a 390 px phone, a scale of 0.492 between the two. Type drawn into the image shrinks by that factor on a phone: a label meant to read at 14 px at 728 reads at 6.9 px at 358.
- A full-width image: Substack's stylesheet, downloaded today from substackcdn.com with the post, sets `.typography .image2-inset.image2-full-screen{width:100vw}`, the whole window's width. I found no published post using it: 808 images in 206 public posts across six publications (175 on on.substack.com, 31 on five others) carry `"fullscreen"` null or false. So a full-width image is read from the stylesheet, not measured on a post (listed under Not tested). The ratio rule above still holds: up to 1:1.
- Recommendation for the design director (studio choice): size a chart in a post for the 728 px column, export it 1,456 px wide, no taller than wide, and check its smallest type at 358 px.

### F3. Email

- Gmail's clipping size: Substack, read today 00:16:37 UTC (360038866571, edited 2026-09-29): "Gmail clips emails larger than about 102KB." "Links, images, and any text your publication adds to the top or bottom of every email all count toward the size." A search today found no Google page stating a size; vendor pages say the figure counts the HTML, not images. Unchanged from November 21: keep the working email's HTML well under 102,000 bytes.
- Width: Mailchimp's two pages, reread at 00:28:10 and 00:28:11 UTC, still say "no greater than 600px wide" and "Set email width to 600px or less." The 600 px body stands; the 375 px phone check stays the studio's width (Gate 3 report).

### F4. X (help.x.com refused today; docs.x.com read)

- help.x.com answered a plain download with HTTP 403 and a Cloudflare challenge page ("Just a moment...") at 00:17:24 UTC for all four pages tried. A search between 00:17:26 and 00:17:54 UTC showed for https://help.x.com/en/managing-your-account/how-to-customize-your-profile: header "1500x500 pixels", profile photo "400x400 pixels", "JPG, GIF, or PNG", no animated GIFs for profile or header, profile photo "2MB" at most, and "60 pixels on the top and bottom could be cropped" from the header. Search result, unchanged from November 21.
- Where the profile photo sits over the header: no X page found states it. I tried to measure https://x.com/X at 1440 and 390 px at 00:22:00 UTC; X answered the browser with HTTP 403 and an empty page, so it is **not measured**. A plain download of the same address returns 200 with the page's script shell only. The design director should keep the header's words and marks out of its lower-left and its top and bottom 60 px, and size the avatar's footprint as a studio choice.
- Alt text: "1,000" characters. Search result for https://help.x.com/en/using-x/picture-descriptions and https://help.x.com/en/using-x/add-image-descriptions ("The limit is 1000 characters"; no descriptions on videos), and read on docs.x.com (https://docs.x.com/x-api/media/create-media-metadata, 00:17:25 UTC): `alt_text.text`, `"maxLength":1000`.
- Post text: "Posts on X can contain up to 280 characters", and a link "count[s] as 23 characters, regardless of the original length" (read, https://docs.x.com/fundamentals/counting-characters, between 00:17:54 and 00:18:22 UTC).
- Media: read today on https://docs.x.com/x-api/media/quickstart/best-practices (00:17:24 UTC): "You may attach up to 4 photos, 1 animated GIF or 1 video in a Post"; images 5 MB for every account. The help page's "A single photo with an aspect ratio between 2:1 and 3:4 will display in full" stays a November 21 search result.

### F5. Threads (Meta's developer pages read today as markdown; profile measured)

- Meta's developer site refuses a plain download of its HTML pages (HTTP 400, 00:17:25 UTC) but serves each page as markdown under developers.facebook.com/documentation/..., so the Threads rows are now **read**, not search results (00:18:22 to 00:18:27 UTC).
- Images: "JPEG and PNG", "8 MB maximum", "Aspect Ratio Limit: 10:1", "Minimum Width: 320", "Images larger than 4096 x 4096 pixels are scaled down to fit. Images with an aspect ratio of 2:1 or wider are scaled down to about 16.8 megapixels." Carousels: "a maximum of 20 children and a minimum of 2". "Text posts are limited to 500 characters." (overview.md, posts.md)
- Alt text: "The maximum length of `alt_text` is 1,000 characters" (reference/publishing.md); "not available for text-only posts. It only works on image, video, and carousel posts" (posts/accessibility.md).
- Links: a link preview card (`link_attachment`) works on text-only posts; otherwise "the first URL in the `text` field is used as the link preview"; "The number of links is restricted to 5 or fewer", enforced "Since December 22, 2025" (posts.md).
- The profile as a reader meets it, studio's measure, https://www.threads.com/@threads, 00:22:18 (1440) and 00:22:26 UTC (390). It opened without a login, under a login prompt. **No banner.** The profile photo is a circle (radius 999px) at the top right of the profile column, beside the name: **84 x 84 px at 1440**, **64 x 64 px at 390**. In the feed below, each post's avatar is **36 x 36 px** at both widths. The profile column runs from x 259 to 897 at 1440 (638 px). One landscape image in a post drew 537.5 x 430 px at 1440 and 318 x 254.4 px at 390.
- Not stated anywhere found: how the Threads feed crops a tall image, and the avatar's upload size (studio choice, shared with Instagram's).

### F6. Instagram (publishing page read today as markdown; help center by search; profile not measured)

- Read today, https://developers.facebook.com/documentation/instagram-platform/instagram-graph-api/reference/ig-user/media.md (00:18:37 UTC): images "JPEG", "8 MB maximum", "Must be within a 4:5 to 1.91:1 range", width 320 to 1440, "sRGB". `alt_text`: "Alternative text, up to 1000 character, for an image. Only supported on a single image or image media in a carousel. Reels and stories are not supported." (introduced "March 24, 2025"). Caption: "Maximum 2200 characters, 30 hashtags, and 20 @ tags", and "Not supported on images or videos in carousels" (the carousel's caption sits on the carousel). Carousels: "up to 20 total images, videos, or a mix of the two." Reel cover: "the middle most 9:16 rectangle"; new on this page: "If you share a reel to your feed, we crop the image and use the middle most 1:1 square as the cover photo for your feed post."
- Help center: help.instagram.com refused (HTTP 400, 00:17:26 UTC). A search (00:17:54 to 00:18:22 UTC) for https://help.instagram.com/1631821640426723 showed only the 1.91:1 to 4:5 wording today, with widths 320 to 1080; the 3:4 version seen on November 21 did not show. The studio keeps 1,080 x 1,350. A search for the alt text help page (https://help.instagram.com/iphone-app/503708446705527) shows the path, Advanced Settings then Write Alt Text, and no character limit.
- The profile as a reader meets it: https://www.instagram.com/instagram/ redirected the browser to the login page with HTTP 429 at 00:22:44 UTC at both widths. **Not measured.** No Instagram page found states the avatar's shown size, the grid's crop or the upload size of the profile photo.

### F7. The law on a commercial email's postal address (DR-343)

- The statute, 15 U.S.C. 7704(a)(5)(A)(iii), read today at govinfo.gov (USCODE-2023 edition, 00:19:07 UTC) and at Cornell's Legal Information Institute (00:18:48 UTC), same words: "It is unlawful for any person to initiate the transmission of any commercial electronic mail message to a protected computer unless the message provides ... (iii) a valid physical postal address of the sender." Source law: CAN-SPAM Act of 2003, Pub. L. 108–187, §5, 117 Stat. 2706.
- What counts, 16 CFR 316.2(p), read today through eCFR's own interface (https://www.ecfr.gov/api/renderer/v1/content/enhanced/current/title-16?part=316, 00:19:07 UTC; the eCFR page itself sent the reader to a bot check at unblock.federalregister.gov) and at Cornell (https://www.law.cornell.edu/cfr/text/16/316.2, 00:18:49 UTC): "'Valid physical postal address' means the sender's current street address, a Post Office box the sender has accurately registered with the United States Postal Service, or a private mailbox the sender has accurately registered with a commercial mail receiving agency that is established pursuant to United States Postal Service regulations." (Added at 73 FR 29677, May 2008.)
- Who the sender is, 15 U.S.C. 7702(16)(A) (govinfo, 00:19:07 UTC): "a person who initiates such a message and whose product, service, or Internet web site is advertised or promoted by the message."
- When it applies, 15 U.S.C. 7702(2)(A): a commercial message is one "the primary purpose of which is the commercial advertisement or promotion of a commercial product or service"; 16 CFR 316.3 sets the primary-purpose tests (subject line, and what a reader of the body "would likely conclude"). The guide does not rule on whether a given Oath & Action email is commercial. DR-343 prints the address slot in every case, and Substack prints a mailing address on all its emails anyway (F1).
- For the slot's words: the footer carries one postal address of the sender: a street address, a registered PO box or a registered private mailbox. A PO box passes only when registered to the sender with the Postal Service. Print it as a labeled Illustrative slot (DR-302, DR-343). This is the text of the law, not legal advice.

### F8. Content for the posts and the chart in a post

Every pick below is an approved chart from `work/build/chart-kit/specs/`, so its words, marks and source line come from the kit and its sidecar in `work/build/data/`; the data lead signs off each drawing. None is illustrative. The rotation follows Rule 01.9 ("no more than one example in four from any one of our systems atlas’s ten domains, and no more than one in five from any one state", counted within a chapter): with fewer than five examples in a chapter, any example that names a state breaks the one-in-five limit, and with fewer than four, any domain breaks one in four. So chapter 22 carries four national examples from four domains, and chapter 23 carries five examples from five domains, three of which name a state once each. Sides: no pick turns on a party; I added none to look even (DR-93). Grouping by domain, not by party, is the rotation.

Chapter 22 (Substack and email), four examples, four domains, no state named:

| Slot | Chart | Domain | Finding (the chart's title) | Source line, as the sidecar prints it | Period | Qualification |
|---|---|---|---|---|---|---|
| The chart in a post (still, 1,456 px wide, no taller than wide), and the post's share image | S58, line with confidence band; `phone: same` | D08 Taxes, wealth and economic security | "Median household income stood at $87,460 in 2025, in 2025 dollars, the highest since the survey’s first year, 1967." | "Source: U.S. Census Bureau, Income in the United States: 2025, Table 2, median household income, 1967 to 2025, United States. Retrieved November 11, 2026. Survey estimates in 2025 dollars with 90 percent margins of error; methods changed in several years, marked in the table." | Income years 1967 to 2025 | Survey estimates, money income before taxes; 2013 and 2017 appear twice where the survey changed; the band breaks where the table's footnotes mark a break |
| The working email's lead item | S29, area | D01 News, records and public information | "Newspaper publishers employed 91,350 people in 2023, less than a quarter of the 401,373 they employed in 1998." | "Source: U.S. Census Bureau, County Business Patterns, newspaper publishers (NAICS 511110), 1998 to 2023, United States. Retrieved November 11, 2026. Establishments with paid employees only; employees counted in mid-March." | 1998 to 2023, each March | Freelancers, the self-employed and newsrooms classed in other industries are not counted |
| The working email's second item, or the post opener's subject | S28, sparkline | D10 Taking part, trust and shared norms | "Civic and social organizations with paid staff ran 24,698 locations in 2023, 23 percent fewer than in 1998." | "Source: U.S. Census Bureau, County Business Patterns, civic and social organizations (NAICS 813410), 1998 to 2023, United States. Retrieved November 11, 2026. Establishments with paid employees only; employees counted in mid-March." | 1998 to 2023 | Groups run by volunteers alone are not counted, so the series tracks paid organizations, not membership or volunteering |
| A figure in the welcome page's or welcome email's words, if the editor wants one (welcome words can run without one) | S20, slope | D09 Housing, health care and getting ahead | "The homeownership rate for householders under 35 stood at 37.0 percent in 2025, up 2.0 points from 2015 and still the lowest of five age groups." | S20's spec prints: "Source: U.S. Census Bureau, Current Population Survey/Housing Vacancy Survey, Annual Statistics 2015 and 2025, Tables 17 and B-5, ... Retrieved November 11 and 12, 2026. Survey estimates; the 2025 average leaves out October, when no data were collected; margins of the changes computed by Oath & Action." | Annual averages, 2015 and 2025 | The 2025 average leaves out October 2025 (no collection during the funding lapse); the change's margin is the studio's computation |

Chapter 23 (X, Threads, Instagram), five examples, five domains, three states named once each:

| Slot | Chart | Domain | Finding | Source line | Period | Qualification |
|---|---|---|---|---|---|---|
| Instagram card, 1,080 x 1,350 and 1,080 x 1,080 (the kit's approved social card) | S95, social data card (S19's chart and words) | D05 Checks on power and equal justice; names Mississippi and Massachusetts | "State imprisonment rates at the end of 2023 ran from 96 sentenced prisoners per 100,000 residents in Massachusetts to 652 in Mississippi." | "Source: Bureau of Justice Statistics, Prisoners in 2023, Table 7, imprisonment rates of sentenced prisoners, year-end 2023, 50 states. Retrieved November 11, 2026. Sentences of more than one year; six states with combined prison and jail systems include jail populations." S95's card prints "Every state’s rate: Bureau of Justice Statistics, Prisoners in 2023, Table 7. Chart: Oath & Action" | December 31, 2023 | Counts prisoners by the state with legal authority over them; the all-states line (318) counts state prisoners only; BJS's 2023 tables were the latest found on November 11, 2026. S95's post words are written (`card.post`, 267 characters by Python's count), so they fit Threads (500) and, with no link added, X (280); a link on X counts 23 more and would pass 280 |
| Instagram or Threads carousel, one step a slide (4:5) | S62, step tracker; `phone: differs` | D01 News, records and public information | "The TAKE IT DOWN Act went from introduction to law in four months, after the Senate took it from committee and passed it by unanimous consent." | "Source: Library of Congress, Congress.gov, S. 146, TAKE IT DOWN Act, actions, January 16 to May 19, 2025, United States Congress. Retrieved November 11, 2026. Passed the Senate by unanimous consent with no recorded vote; became Public Law 119-12." | January 16 to May 19, 2025 | The House vote was 409 to 2 under a suspension of the rules, which needs two-thirds |
| X single image, 1,600 x 900 | S17, column; `phone: differs` | D04 Congress, agencies and public services | "The 118th Congress enacted 274 public laws in 2023 and 2024, the fewest of the ten Congresses charted." | "Source: Library of Congress, Congress.gov, laws by Congress, 109th to 118th Congress (2005 to 2024), United States. Retrieved November 11, 2026. A count of laws, short or long; the 119th Congress is still in session." | 109th to 118th Congress, 2005 to 2024 | A count says nothing of a law's length or reach; Congress.gov counts can differ by a few from the Federal Register's list |
| Threads image, 1,080 x 1,350 | S84, small multiple maps | D07 Work, pay and bargaining power; all 50 states and DC, none named alone | "Thirty states and DC had a minimum wage above the federal $7.25 on January 1, 2024, up from 14 states and DC on January 1, 2010." | S84's spec prints the Department of Labor's Wage and Hour Division history table and the Census Bureau's 2024 boundary file, "Retrieved November 12 and 13, 2026", with its classes and coverage notes | January 1 of 2010, 2014, 2019 and 2024 | Classes by Oath & Action from each state's highest listed rate; some rates apply only to larger employers; where a state is below $7.25 or has none, covered employers pay the federal rate |
| X or Threads text post with the link card (no chart image) | S24, change lollipop | D06 Competition and market power; names Wyoming | "Applications to start a business rose in every state and DC from 2019 to 2025, by 62 percent nationwide and most in Wyoming, where they quadrupled." | "Source: U.S. Census Bureau, Business Formation Statistics, September 2026 monthly release (October 14, 2026), business applications, 2019 and 2025, 50 states and DC. Retrieved November 11, 2026. Applications for a tax ID that signal a new business; many never hire; annual totals summed by Oath & Action." | Calendar years 2019 and 2025 | An application is a filing for a tax ID, not a business that opens or hires |

- The kit's plates already use S04 (A21, chapter 16) and S10, S66 and S86 (chapter 20), and A01 uses the Freedom of Information Act's 20 days, so none of those repeats here.
- A finding about the parties, if a channel needs one, comes by the same standard and is not added for balance. The approved one that fits a short post is S01 ("Nearly nine in ten Republican and Democratic voters favored a ban on stock trading by members of Congress"; D03; survey of 2,625 registered voters fielded May 19 to 30, 2023, as the atlas records it). It must carry its spec's qualification: "The survey predates both votes by three years", and H.R. 7008 joins the stock limit with a photo ID requirement to vote in federal elections. It would replace a chapter 23 pick from another domain, keeping five domains.
- Every count above is for the design director's and the editor's planning; the data lead rules on the drawings, and the editor writes the words.

## Routine calls

- D4-xxx | Substack's post body width is measured on Substack's own publication's public post (on.substack.com, homepage type "newspaper", a Classic layout), at 1440 x 900 and 390 x 844, device scale 1 | The brief asks for a published public post on the Classic theme; Substack's own publication takes no side
- D4-xxx | New row `substack.post_chart`: a chart in a post is exported 1,456 px wide and no taller than wide (match "max") | Twice the measured 728 px column, the widest size Substack serves at normal size (`w_1456`), and Substack crops a taller image to 1:1
- D4-xxx | `substack.social_preview` takes the centered 630 x 630 square as its safe area | Substack's ratio table (read) gives 1:1, 16:9 and 3:2 for the crops readers see; the centered square survives all three on a 1,200 x 630 image
- D4-xxx | The specifications JSON gains the status "measured" and the optional keys `first_checked`, `read_at_utc`, `shown_measured`, `alt_text_max_chars` and `post_text_max_chars`, each defined in its contract; no existing key changes meaning | Records today's measures, times read and alt text limits for Engineer S's checks; the board builders read `status` with a fallback, and `check-dimensions.py` passes 74 of 74 exports with the new table
- D4-xxx | Meta's developer pages are read through their markdown copies at developers.facebook.com/documentation/... and marked read | Same official domain and Meta's own text; the HTML addresses refuse a plain download (HTTP 400)
- D4-xxx | No workaround when X (HTTP 403), Instagram (HTTP 429 to a login page) and Substack's image server (HTTP 404) refused the browser: no changed user agent, no login | The role's standards and the brief: say so and use what stands in
- D4-xxx | The statute is read at govinfo.gov (USCODE-2023) and the rule through eCFR's own rendering interface, each checked against Cornell's copy | uscode.house.gov's address answered 404 and ecfr.gov's page sent the reader to a bot check
- D4-xxx | Content for chapter 22: four national examples from four domains (S58, S29, S28, S20); for chapter 23: five examples from five domains, three naming one state each (S95, S62, S17, S84, S24); no party finding added for balance, S01 offered as the one that fits if a channel needs one | Rule 01.9's one-in-four and one-in-five limits within a chapter; DR-93

## Done

- **Facts** (00:24 to 00:28 UTC): F1 to F8 above, sizes first, then the law, then content.
- **Substack** (item 1): 18 help pages reread from support.substack.com's article interface (00:16:35 to 00:17:07 UTC); every part a publisher sets on the Classic theme listed with its limits (F1); the welcome emails that apply to a free-only publication with imported subscribers named (free and imported; F1, DR-342); the post body width measured (F2): 728 px at 1440, 358 px at 390, recorded as `substack.body_width` with status "measured".
- **X, Threads, Instagram** (item 2): reread or searched today (F4 to F6); Threads' profile measured at both widths; X's and Instagram's profiles refused the browser, listed as not measured; alt text limits found for all three (1,000 characters each; X and Instagram read, X also by search result; Threads read).
- **The law** (item 3): 15 U.S.C. 7704(a)(5)(A)(iii) and 16 CFR 316.2(p) quoted from govinfo.gov, eCFR's interface and Cornell, with who the sender is (7702(16)), when the law applies (7702(2), 316.3) and what counts as a valid address (F7).
- **Content** (item 4): chapter 22's and chapter 23's picks from the approved chart kit, each with its source line, period and qualification, counted against Rule 01.9 (F8).
- `work/research/20261121_Platform-Specifications.json`: modified in place at 00:29:41, 00:30 and 00:35:22 UTC. 32 rows read again carry `checked` 2026-11-25, `first_checked` 2026-11-21, `read_at_utc` and a note beginning "Checked again November 25, 2026"; one new row, `substack.post_chart`; the contract defines the new status and keys. Final SHA-256 begins 51d4ea0d0db543cf. Rows now 75.
- `work/research/20261121_Platform-Specifications.md`: modified in place (00:31:29 to 00:36 UTC). The same 32 rows' Checked cells read "2026-11-21; checked again November 25, 2026"; the body width row and the new chart row; a "Checked again November 25, 2026" block in sections 2, 3, 4, 5 and 12; a new section "What changed on November 25, 2026"; the "measured" status in the legend; "Could not verify" updated; a new list, "Could not read on November 25, 2026".
- `work/handoffs/phase-4/20261125_Chat-13b-Research-Lead-Notes.md`: this file, created 00:16 UTC.

## Requests

- `work/research/20261121_Platform-Specifications.json`, any byte: the kit hashes this file into plates A09, A10 and A21 (`lib.mjs` `platform()` touches it, `oa-app.mjs` line 357 records its SHA-256, `tools/app_plates.py` `stale()` compares it). My in-place update, which the brief asks for, stales those three plates until they are rebuilt. I wrote the JSON at 00:29:41 UTC and corrected notes in it at 00:30 and 00:35:22 UTC; its final state this chat has SHA-256 beginning 51d4ea0d0db543cf, and I will not touch it again unless a reader of these notes asks. From that time A09, A10 and A21 read as stale until rebuilt. Main session: please have their rebuilds (chapter 20's and chapter 16's run orders) run after 00:35:22 UTC. The rows those plates use (`website.*`, `video.*`) changed no figure; `website.x_card` gained only a note and a date. `check-dimensions.py` passes 74 of 74 exports with the old and the new table alike (run at 00:30 and 00:35 UTC).

## Not fixed

| Code | Source | Where | What is wrong | Suggested fix | Why not made | Status |
|---|---|---|---|---|---|---|
| RL13b-1 | Research lead | `x.header`, `x.avatar`: X's profile | Where the profile photo sits over the header, and the size it is shown at, are not stated and not measured | Keep the header's words and marks out of its lower left and its top and bottom 60 px (studio choice); measure from a screenshot Dustin takes of a public profile, or a logged-in capture he approves | X answered the browser with HTTP 403; the studio does not route around a refusal | Open |
| RL13b-2 | Research lead | `instagram.avatar`, `instagram.grid`: Instagram's profile | The avatar's shown size and the grid's crop are not measured; no official page states them | Keep words inside the center 3:4 crop (the November 21 call stands); measure from a screenshot Dustin takes | Instagram sent the browser to its login page (HTTP 429) | Open |
| RL13b-3 | Research lead | `substack.post_image_full`, `substack.body_width` | A drawn image in a post was not captured, and no full-width image was found to measure | Recheck on Oath & Action's own Substack once it exists: one test post with a normal, a large and a full-width image, captured at 1440 and 390 | Substack's image server answered the browser with HTTP 404; 808 images on 206 posts held no full-width image | Open |
| RL13b-4 | Research lead | Substack's emails | Whether the Accent color and the logo reach Substack's own emails is not stated | Send a test email from Oath & Action's Substack ("Send test emails") and record what arrives | No Substack account in this session | Open |
| RL13b-5 | Research lead | `email.gmail_clip` | No Google page states Gmail's clipping size; the figure is Substack's | Keep the working email's HTML well under 102,000 bytes | No Google page found (searched again) | Open, unchanged |
| RL13b-6 | Research lead | `instagram.story`, `instagram.reel` safe zones | Meta's ads guide refused a plain download today | November 21's reading stands; reread when the page answers | HTTP 400 | Open |

## Tested

- Every page named in F1 to F7 downloaded or searched today, with the time from `date -u` in the same command (`dl/times.log` in my scratch); refusals recorded with their HTTP status.
- Playwright captures, one browser, one tab, each after the gate's "OK to open one": Substack post at 1440 and 390 (00:21:01, 00:21:08), Substack's large-image post (00:32:53, 00:33:05), two diagnostic runs on Substack's images (00:33:47, 00:33:58) and one on image boxes (00:34:40, 00:34:45); Threads' profile (00:22:18, 00:22:26); X's profile (00:22:00, refused); Instagram's profile (00:22:44, refused). Each browser closed after its batch.
- The JSON parses; `python3 -I work/build/app-kit/check-dimensions.py --self-test` passes; a full run passes 74 of 74 exports with the table before my edit and after it (00:30 and 00:35 UTC); `lib.mjs`'s `platform()` reads `substack.post_chart`, `substack.body_width` and `substack.social_preview`, and `safe_boxes()` gives the share image's square as [285, 0, 630, 630].
- The strict build, run once to my scratch (00:36:28 to 00:36:46 UTC, under the build lock): exit 1 with 50 warnings, 6 of them the stale plates my JSON edit causes (A21 in Rules 16.10 and 16.11, A09 in Rule 20.10, A10 in Rule 20.11), as Requests says; the rest name other owners' work in progress (`share-image.mjs` for A09, `phase3_ch13_build.py` for A11, A12, A14 and A17).
- No em dash in the specifications Markdown or in these notes (counted with grep).
- S95's post words counted: 267 characters.

## Not tested

- No drawn image in a Substack post was captured: Substack's image server answered the browser with HTTP 404. Image widths in a post rest on Substack's stylesheet and the boxes it laid out.
- No full-width image measured: none found in 808 images on 206 public posts.
- X's and Instagram's profiles as a reader meets them: not measured (refused).
- No Substack account or test email: whether the Accent color reaches Substack's emails, and how the welcome emails look, are unchecked.
- Not reread today: sections 6 to 11 (YouTube, TikTok, LinkedIn, print, slides, video frames), section 1's rows other than X's card, `email.phone_check` (the studio's width), and help.x.com's photo display range (2:1 to 3:4), which stays November 21's search result.
- Rule 01.9's tally for chapters 22 and 23 was counted by hand from the picks in F8, not by the guide's rotation check.
- I did not rebuild A09, A10 or A21; that belongs to the kit's owners (Requests).

## November 28, research lead 2

Research lead 2, chat 13b, November 28, 2026, started 21:53 UTC (read with `date -u`), after the container restart. Task from the main session: (1) reread today every Substack, X, Threads and Instagram page the specifications file cites (DR-292: the applications are built today) and mark each row "checked again November 28, 2026" with its time; (2) answer the design director's R-1, R-2, R-3, R-6 and R-7, each under its own heading below, in that order. Scratch: `/tmp/claude-0/-home-user-Dustin-s-Command-Center/8ef25629-e16e-52f8-8c11-3387b872b013/scratchpad/c13b/research-lead-2/` (downloads in `dl/`, with `dl/times.log` holding each download's `date -u` time). The time of my last write to the specifications JSON is at the top of this file.

### Where I am

22:09 UTC: rereads done for Substack (18 help articles, 21:56:43 to 21:56:49 UTC), X (docs.x.com read; help.x.com refused, searched 21:59 to 22:00), Threads and Instagram (Meta's developer pages read 21:57:54 to 21:59:14; Instagram's help pages answer with a script shell). R-1's Substack captures ran 22:05:21 to 22:06:32 UTC; R-2 answered from Substack's own web code and live pages. Still to do: the profile captures (Threads, X, Instagram), R-3, R-6, R-7, then the specifications file and JSON.

### Rereads, November 28, 2026

(Written as the pages are read.)

### R-1. Substack's drawn sizes on a live Classic publication

(Pending.)

### R-2. Substack's Classic font list

(Pending.)

### R-3. A real, dated step for the end of the Substack post on S28

(Pending.)

### R-6. Display name and bio limits on X, Threads and Instagram

(Pending.)

### R-7. Rows for X's 1,080 by 1,350 post and X's four squares

(Pending.)

### Routine calls

### Done

### Requests

### Not fixed

| Code | Source | Where | What is wrong | Suggested fix | Why not made | Status |
|---|---|---|---|---|---|---|

### Tested

### Not tested
