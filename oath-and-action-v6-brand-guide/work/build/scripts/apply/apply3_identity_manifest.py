"""Apply 3, the identity board's manifest: every word the board holds and every picture it places.

Writes work/boards/apply-3/identity-manifest.json. The words live here so a later chat can change one and write the file
again; the main session's "reply_line" and "reply_note" in the file on disk are kept.

  python3 -I work/build/scripts/apply/apply3_identity_manifest.py
"""
import json
import pathlib

ROOT = pathlib.Path(__file__).resolve().parents[4]
OUT = ROOT / "work/boards/apply-3/identity-manifest.json"
D = "20261215"


def f(stem, kind, label, alt=None):
    d = {"file": f"{D}_{stem}.webp", "kind": kind, "label": label}
    if alt:
        d["alt"] = alt
    return d


def op(stem, what, o="Original", p="Proposed"):
    """The original and the proposal of one stem."""
    return [f(f"{stem}-{o}", o, what), f(f"{stem}-{p}", p, what)]


def tp(stem, what):
    return op(stem, what, "Today", "Proposed")


M = {
    "title": "The locked identity, each original beside its proposal",
    "intro": ("On December 10 you approved six refinements of the locked identity, C1 to C6, and the icons at their sizes, B35, each "
              "original staying in force until its drawing was built and shown to you. This board shows each drawing beside the one "
              "it would replace, at actual sizes, and built in a real place. Nothing has landed. Every proposal here is a candidate "
              "file, and the guide, the kit and the assets hold today’s masters."),
    "decide_lede": ("Nine things in the locked identity need your word by name: C1 to C6, a second question that came out of C6, "
                    "the four new pixel fits of B35, and one choice between two forms, on the wordmark at 16 px tall (B30). Three "
                    "smaller things follow them, each a place your answers did not name. Each ask is one sentence, with what a yes "
                    "lands. One reply line at the end of this panel answers them all. Our creative director looked at each drawing at its "
                    "own pixels and would sign each as built."),
    "asks": [
        {"id": "C1", "card": "C1", "card_name": "C1, the lockmark", "title": "C1. The lockmark gains two smooth masters",
         "ask": ("The lockmark takes two smooth drawings, a small one and a display one, on the proportions of the 24 px and 48 px "
                 "masters you approved, for denser screens and print: yes or no?"),
         "yes": ("Two masters with their White twins, and L3’s print lockup with the smooth lockmark in it. The fifth edition’s thin "
                 "display drawing retires from use. Today’s 16 px master stays from 16 to 23 px on every screen, and the 24 px and "
                 "48 px pixel masters keep the screens that give each CSS pixel one device pixel. It also draws every size from "
                 "49 px on a 1x screen, so each social card’s 96 px sign-off redraws, with the brief’s cover, running heads and "
                 "closing strip, the slides, the print pieces and the email’s footer. By the kit’s own record that is the share "
                 "image, the Substack pieces, the profiles, cards, story and LinkedIn document of chapter 23, the slides and the "
                 "table tent for the sign-off; the brief, the explainer, the letterhead and the poster in print; and the email, "
                 "whose masthead picture takes L3’s print lockup because a picture made at twice size counts as a denser screen. "
                 "On the guide, the plates of chapters 03, 08 and 17 that draw a lockmark from 49 px or a sign-off redraw.")},
        {"id": "C2", "card": "C2", "card_name": "C2, the wordmark’s small masters", "title": "C2. The wordmark’s 16 px and 24 px masters, redrawn",
         "ask": ("The wordmark’s 16 px and 24 px masters are redrawn on whole pixels, with each repeated letter one drawing: yes or no?"),
         "yes": ("Two masters, and the ten files cut from them: S1’s two small masters in three editions each, L3’s masthead master "
                 "and the White twins. Sizes, boxes and ranges stay as they are. The guide’s masthead and the site’s and the "
                 "atlas’s redraw on a 1x screen, with the Substack pieces that draw the 24 px master, and the guide’s plates of "
                 "chapters 03, 05, 06 and 17 that draw a small wordmark. The email’s masthead picture moves with C1.")},
        {"id": "C3", "card": "C3", "card_name": "C3, the lockup files", "title": "C3. Master files for L4, L5, L6 and L7",
         "ask": "Lockups L4, L5 and L6, and L7 for each pillar, each get a master file, so nobody builds one by hand: yes or no?",
         "yes": ("Seven new files with their White twins, and Rule 03.2 lists them in place of “build each”. Rule 03.2’s plate "
                 "places the seven files. L6 carries the lockmark C1 decides, and each file the edge C4 decides.")},
        {"id": "C4", "card": "C4", "card_name": "C4, ampersand B’s inner edge", "title": "C4. One edge of ampersand B made straight",
         "ask": ("One edge inside ampersand B’s arm, drawn today as two curves, becomes one straight line, moving 0.127 of B’s 100 units "
                 "at most: yes or no?"),
         "yes": ("The nine masters in use that carry B’s display outline, with their eight White twins. No size, box or rule figure "
                 "changes. Every export that draws B at display size reruns and is proved by pixels, the favicons and avatars among "
                 "them: 28 of the kit’s applications draw B’s, the wordmark’s or the monogram’s display master.")},
        {"id": "C5", "card": "C5", "card_name": "C5, the hinge diagram", "title": "C5. IMPROVE in the hinge diagram",
         "ask": "The hinge diagram’s second word reads IMPROVE in place of IMPACT, so it pairs the mission’s own verbs: yes or no?",
         "yes": "The diagram’s display master and its White twin, and the words of Rule 04.5 and its plate."},
        {"id": "C6", "card": "C6", "card_name": "C6, the keyline’s floor", "title": "C6. The keyline’s floor, by type style",
         "ask": ("In a hinge headline on Newsprint, B keeps Pillar Red with its keyline in the title and section styles, and takes the "
                 "headline’s ink in H3 and smaller styles; on White and Charcoal it stays red: yes or no?"),
         "yes": ("No drawing. Rule 04.3’s row, its plate’s third headline and the chapter opener’s phone form. Rule 04.3’s failure "
                 "plate sets its headline in the section style, so the plate still teaches its one fault. No card in the kit "
                 "changes: each card that sets a hinge headline sets it at 80 px or 110 px, in the title style. This changes your "
                 "decision of November 24 on the keyline (DR-330).")},
        {"id": "C6b", "card": "C6", "card_name": "C6, the keyline’s floor", "title": "C6, a second question. Small hinge type on every ground",
         "ask": ("Rule 04.3 also says that where a hinge headline sets smaller than large text, under 24 px, or under 18.66 px in a bold "
                 "face, B takes the headline’s ink on every ground: yes or no?"),
         "yes": ("One sentence in Rule 04.3, in the editor’s words. No hinge style sets that small today, so no drawing changes."),
         "note": ("Our accessibility lead ruled that B in a hinge headline is text, since it stands for the word and. Pillar Red measures "
                  "4.17 to 1 on White and 4.49 to 1 on Charcoal, which passes for large text and falls short of the 4.5 to 1 that smaller "
                  "text needs. This is more than C6 names, so it is asked apart.")},
        {"id": "B35", "card": "B35", "card_name": "B35, the four pixel fits", "title": "B35. Four pixel fits for the 48 px pillar row",
         "ask": ("On a 1x screen the 48 px pillar row draws four new pixel fits with a 2 px line, Explain, Track, Connect and Act, each "
                 "its approved shape: yes or no?"),
         "yes": ("Four fits in two editions each, and the row’s switch between the fit and the master. From 2x the row draws each master "
                 "with its line at 5.33 units, which you approved on December 10 with Act at today’s size. Act stands 23 by 31 px "
                 "where today’s stands 24 by 32, and Explain’s cover line meets the spine 1 px lower, so every gap is a whole pixel. "
                 "The guide’s pillar row redraws in chapters 01 and 09.")},
        {"id": "B30", "card": "B30", "card_name": "B30, the wordmark between 1x and 2x", "title": "B30. The wordmark at 16 px tall on screens between 1x and 2x",
         "ask": ("On December 10 you approved that the pixel masters serve a screen with one device pixel to a CSS pixel and the display "
                 "master serves denser screens. On screens between the two, at 1.25 and 1.5, the display master is tight at its "
                 "smallest size. Which form do you choose?"),
         "options": ["The 16 px master also serves screens under 2x, where it draws, at 16 to 19 px tall, and the display master takes over from 2x. From 20 px tall the display master serves every screen over 1x.",
                     "One switch at 1x at every size: every screen over 1x draws the display master from 16 px tall, with a gray seam between C and T at 16 px tall on screens under 2x."],
         "pick_k": "The studio’s pick is (a).",
         "pick": ("A soft stem is the smaller fault in a name than a closed joint. The guide’s icons already switch at 2x, so no third "
                  "figure enters. Our identity designer captured 16, 20 and 24 px tall at 1.25, 1.5 and 2 device pixels to the CSS pixel. At 20 px tall "
                  "on a screen of 1.25 the gap from C to T is 0.92 device pixels, a faint seam, which is the weakest case inside "
                  "(a); at 20 px tall on 1.5, and at 24 px tall on both, the gap is over one device pixel and clear.")},
    ],
    "twins": {
        "title": "Twins outside your named places",
        "lede": ("Three places hold words or a shape that your answers touch and did not name. Each stays as it is unless you say yes."),
        "asks": [
            {"id": "T1", "title": "Rule 12.2’s mock report page still carries the brief’s old title",
             "ask": ("Rule 12.2’s two plates head their mock report page “The decision behind the service.”, which was Research brief 01’s "
                     "title until you chose “Who sets the hours?”. The page is a mock on a town’s trash contract, so the editor proposes "
                     "that page’s own question. The heading and its alt change: yes or no?"),
             "rows": [["The heading of the mock page, in both plates", "The decision behind the service.", "Who wrote the contract?"]],
             "views": [{"label": "The heading today, on the guide’s plate", "figs": [f("T1-Rule-12-2-Mock-Page-Heading-2x-Today", "Today", "The mock report page’s kicker and heading in Rule 12.2’s correct plate")]}],
             "yes": "The heading in Rule 12.2’s two plates and the correct plate’s alt. Nothing else on the plates moves."},
            {"id": "T5", "title": "Two rows give the masters’ ranges with no word on the screen",
             "ask": ("Rules 03.4 and 04.1 now say the pixel masters serve a 1x screen and the display master serves denser screens and "
                     "print. Rule 04.3’s “Master” row and Rule 04.6’s “Size” row give ranges with no word on the screen. Each takes the "
                     "words below: yes or no? Rule 04.3’s row gives the 1x sizes and leaves every other screen to Rule 04.1, so it reads "
                     "true whichever form of the 16 px choice you take."),
             "rows": [["Rule 04.3, row “Master”", "16 px master for capitals 16 to 23 px tall, 24 px master from 24 to 47 px, display master from 48 px",
                       "On a 1x screen, the 16 px master for capitals 16 to 23 px tall, the 24 px master from 24 to 47 px and the display master from 48 px; on every other screen and in print, the master Rule 04.1 sets"],
                      ["Rule 04.6, row “Size”, a clause at its end", "... In body text that puts B under its 16 px minimum, the end mark’s exception (Rule 03.4)",
                       "... In body text that puts B under its 16 px minimum, the end mark’s exception (Rule 03.4). The end mark keeps these drawings on every screen, apart from Rule 04.1’s choice of master by screen"]],
             "yes": "The two rows, in the editor’s words. No drawing changes."},
            {"id": "T9", "title": "The poster’s photograph form takes a shallower frame",
             "ask": ("On the guide, Rule 25.7’s correct plate draws the poster’s photograph form with a frame of 8 to 3. With the label, the "
                     "deck and the access line you approved, the frame that fits is 1,536 by 408 pt, about 15 to 4: the same width and "
                     "168 pt less height. Our design director also specified a nine-column frame that keeps 8 to 3 and does not "
                     "recommend it. The plate takes the shallower frame: yes or no?"),
             "views": [{"label": "The plate’s poster, today beside built", "look": "The headline, the deck, the first label and the access line are the ones you approved on December 10. The ask is the frame alone.", "figs": [f("T9-Rule-25-7-Poster-Photograph-Form-Today", "Today", "Rule 25.7’s correct plate, the photograph form with its 8 to 3 frame. The guide draws this poster 353 px wide; it stands here at 1.9 times that"),
                                                                                   f("T9-Rule-25-7-Poster-Photograph-Form-Built", "Built", "The same form with the frame at 1,536 by 408 pt, at the same 1.9 times")]}],
             "yes": "Rule 25.7’s correct plate and any row of the rule that states 8 to 3. It is a plate on the guide and has no export."},
        ],
    },
    "cards_lede": ("Each card shows the original first and the proposal second. A picture marked 1x was captured at one device pixel to "
                   "the CSS pixel and stands at its own pixels; a picture marked 2x was captured at two and stands at true size, sharp on "
                   "a phone or a dense laptop screen. “Built” means built in a scratch copy of the project by the kit’s own renderers and "
                   "the guide’s own generators, with the candidates in the masters’ places."),
    "cards": [
        {"id": "C1", "title": "C1. The lockmark: two smooth masters on the approved proportions",
         "text": ["Today the lockmark has four masters. Three are drawn on whole pixels for 16, 24 and 48 px. The fourth is the fifth edition’s drawing, with small nodes on hairline links, and it serves every size from 49 px and all of print. So a reader meets a heavy mark in a page head and a thin wire grid on a cover.",
                  "The proposal draws the 24 px and 48 px masters again with true circles and links that scale: a smooth small master and a smooth display master. The pixel masters keep the screens they were drawn for. Today’s 16 px master stays from 16 to 23 px on every screen, as our creative director ruled from the first sketches."],
         "views": [
             {"label": "On a 1x screen, at 16, 24, 48, 96 and 240 px, on Newsprint", "look": "The first three sizes do not change. At 96 px, the size of a social card’s sign-off, today’s drawing is the 48 px master at twice its size; at 240 px it is the fifth edition’s.",
              "figs": op("C1-Lockmark-Five-Sizes-Newsprint-1x", "The lockmark at 16, 24, 48, 96 and 240 px")},
             {"label": "On a 2x screen, the same five sizes", "look": "From 24 px the proposal draws the smooth masters.",
              "figs": op("C1-Lockmark-Five-Sizes-Newsprint-2x", "The lockmark at 16, 24, 48, 96 and 240 px")},
             {"label": "On Charcoal, on a 1x screen and on a 2x screen",
              "figs": op("C1-Lockmark-Five-Sizes-Charcoal-1x", "The lockmark at five sizes on Charcoal") + op("C1-Lockmark-Five-Sizes-Charcoal-2x", "The lockmark at five sizes on Charcoal")},
             {"label": "The pixels, enlarged", "look": "First the 16, 24 and 48 px drawings as a 2x screen draws them; then the 96 px sign-off as a 1x screen draws it.",
              "figs": op("C1-Lockmark-16-24-48px-2x-Hard-Pixels", "16, 24 and 48 px on a 2x screen, each device pixel six times") + op("C1-Lockmark-96px-1x-Hard-Pixels", "96 px on a 1x screen, each pixel four times")},
             {"label": "In print, at 0.25 in, 0.50 in and 1 in", "look": "Drawn here at 96 px to the inch on a 2x capture.",
              "figs": op("C1-Lockmark-Print-Sizes-2x", "The lockmark at three print sizes")},
             {"label": "Built: the sign-off on a social card", "look": "The X card’s foot at its own pixels, then the 96 px sign-off with each pixel three times.",
              "stack": True, "figs": tp("C1-Card-Foot", "The foot of the card “Laws by Congress”, 1,080 px wide") + tp("C1-Card-Sign-Off-Hard-Pixels", "The sign-off, each pixel three times")},
             {"label": "Built: Research brief 01", "look": "The cover’s lockup from L3’s print master, a running head with the lockmark at 18 pt, and the closing strip on page 19. The brief’s proofs are captured at two pixels to the CSS pixel.",
              "figs": tp("C1-Brief-Cover-Lockup", "The cover’s lockup") + tp("C1-Brief-Running-Head", "A running head") + tp("C1-Brief-Closing-Strip", "The closing strip, L6")},
             {"label": "Built: the email footer’s lockmark, 24 px drawn at twice size", "figs": tp("C1-Email-Footer-Lockmark-Hard-Pixels", "The footer’s lockmark picture, each pixel six times")},
             {"label": "The email’s masthead picture, 282 by 48 px made at twice size", "look": "A picture made at twice size counts as a denser screen. Today it holds L3’s masthead master, whose letters and lockmark are stepped at twice size. The proposal draws L3’s print lockup, the display wordmark with the smooth lockmark, 276.4 px wide in the same box.",
              "figs": op("C1-Email-Masthead-Picture-2x", "The email’s masthead picture at true size") + op("C1-Email-Masthead-Picture-2x-Hard-Pixels", "The same picture at its own pixels, each drawn twice")},
             {"label": "On screens between 1x and 2x: the lockmark at 24 and 48 px, each device pixel four times", "look": "The marks keep one switch, so every screen that is not 1x draws the smooth masters. First at 1.25 device pixels to the CSS pixel, then at 1.5.",
              "figs": [f("C1-Lockmark-24-And-48px-At-1-25-Hard-Pixels-Pixel-Masters", "Pixel masters at 1.25", "The 24 px and 48 px masters on a screen of 1.25"),
                       f("C1-Lockmark-24-And-48px-At-1-25-Hard-Pixels-Smooth-Masters", "Smooth masters at 1.25", "The smooth small and smooth display masters on a screen of 1.25"),
                       f("C1-Lockmark-24-And-48px-At-1-5-Hard-Pixels-Pixel-Masters", "Pixel masters at 1.5", "The 24 px and 48 px masters on a screen of 1.5"),
                       f("C1-Lockmark-24-And-48px-At-1-5-Hard-Pixels-Smooth-Masters", "Smooth masters at 1.5", "The smooth small and smooth display masters on a screen of 1.5")]},
             {"label": "Built: chapter 08’s plates on the guide", "look": "The opener, Rule 08.1’s sheet of masters and Rule 08.2’s four places, drawn by the guide’s own generator. The plates’ words and figures are still today’s. On a yes they take the smooth master’s: a field of 48 units, nodes 7 across, a lever 9 across, links 1.",
              "figs": tp("C1-Guide-Plate-S-08-Opener-2x", "Chapter 08’s opener") + tp("C1-Guide-Plate-S-08-1-Correct-2x", "Rule 08.1’s correct plate") + tp("C1-Guide-Plate-S-08-2-Correct-2x", "Rule 08.2’s correct plate")},
         ],
         "measured": ["Smooth display master: a field of 48 units, node centers at 4.5, 23.5 and 42.5, nodes 7 units across, a lever 9 units across, links 1 unit wide. A node’s width over the distance between nodes is 0.368, the 48 px master’s own.",
                      "Smooth small master: a field of 24 units, centers at 3.5, 11.5 and 19.5, nodes 5 units, a lever 7 units, links 1 unit. The same ratio is 0.625, the 24 px master’s own.",
                      "Links in device pixels, read on the captures, each at the link’s full color: 2.0 at 24 px and at 48 px on a 2x screen, 2.0 at 96 px and 5.0 at 240 px on a 1x screen. Today’s display drawing at 240 px on a 1x screen draws its link across two pixels at half strength each.",
                      "At 16, 24 and 48 px on a 1x screen the proposal draws the same pixels as today: 119, 239 and 507 ink pixels in each.",
                      "The kit built the card, the email and the brief in scratch with 0 faults, the card’s feed test among them. Of the brief’s 20 proofs, 9 are the same pixels as today’s; the cover, the eight right-hand running heads and pages 19 and 20 moved."],
         "replaces": ["The fifth edition’s display drawing, `20261107_Lockmark-Display-Master.svg`, in every place it draws: any size from 49 px, the closing strip L6, and print.",
                      "The 48 px master where it is drawn off its own grid: on denser screens, at a card’s 96 px sign-off, and in print from 0.50 in.",
                      "The 24 px master on denser screens from 24 to 47 px and in print from 0.25 in.",
                      "L3’s print lockup, which holds the display lockmark in a box of 48/22 cap heights. The box does not change."],
         "follows": ["Two masters and two White twins land as new files; L3’s print lockup and its twin land beside today’s.",
                     "Rules 08.1, 08.2 and 08.3 take the editor’s words, and Rule 08.2’s feed test runs again on the new sign-off.",
                     "The kit’s cards, slides, print pieces, report and email rerun. Web pages gain a second drawing for denser screens, one shown at a time."],
         "departs": ["FE2-02 gave the smooth small master to 16 px on denser screens. The board draws today’s 16 px master there, as our creative director ruled and you approved.",
                     "The marks keep one switch, the end mark’s: a pixel master draws only where a CSS pixel is one device pixel, and the smooth master on every other screen. The finding gave no figure.",
                     "Each node and the lever is drawn as one outline, a true circle, in the form of the 24 px and 48 px masters, so the tools that read those masters read these.",
                     "In L6 and in L3’s print lockup the lockmark keeps its box. Its ink fills more of that box than the fifth edition’s did, 141.8 of 148 units against 130.1 in L6."],
         "codes": ["C1", "FE2-02", "DR-131", "DR-181", "DR-211", "DR-467", "Rules 08.1 to 08.3"]},
        {"id": "C2", "title": "C2. The wordmark’s 16 px and 24 px masters, redrawn on whole pixels",
         "text": ["At 16 px on a 1x screen the name looks slightly soft today. The stems of T, H, I and N start between pixels, the second O is narrower than the first, and the two T’s and the two A’s are four different drawings.",
                  "The proposal sets every stem, bar, foot and apex on a whole pixel and makes each repeated letter one drawing. O and C keep today’s curves, and ampersand B is untouched. Both masters keep their boxes, 152 by 16 px and 221 by 24 px.",
                  "By our identity designer’s eye, where the finding gave no figure. Both A’s are one symmetric drawing with feet and apex on whole pixels, at 4 px and 4 px in the small master and 6 px and 8 px in the larger; today’s two A’s lean by a quarter pixel in different directions. In the 24 px master the T bars stand at x 40 to 59 and 150 to 169, I at 171 to 176 and N at 203 to 221, where the first sketch put them: I tried each one pixel either way, and these keep T to H and T to I at 2 px, the display master’s own balance. The first A moved half a pixel left to x 21, which keeps the channel between A and T as it is today."],
         "views": [
             {"label": "On a 1x screen: the 16 px master at 16 px, the 24 px master at 24 px and at 32 px, on Newsprint",
              "stack": True, "figs": op("C2-Wordmark-Small-Masters-Newsprint-1x", "The two small masters at their own sizes, and the 24 px master at 32 px")},
             {"label": "The pixels, enlarged", "stack": True,
              "figs": op("C2-Wordmark-16px-1x-Hard-Pixels", "The 16 px master on a 1x screen, each pixel eight times") + op("C2-Wordmark-24px-1x-Hard-Pixels", "The 24 px master on a 1x screen, each pixel six times")},
             {"label": "On Charcoal, on a 1x screen", "stack": True, "figs": op("C2-Wordmark-Small-Masters-Charcoal-1x", "The two small masters on Charcoal")},
             {"label": "On a 2x screen", "look": "Shown for the record. On a denser screen the masthead would draw the display master (B30), so a reader with a dense screen would not meet these.",
              "stack": True, "figs": op("C2-Wordmark-Small-Masters-Newsprint-2x", "The two small masters on a 2x screen")},
             {"label": "The files cut from them: S1 at 33 px and 50 px tall, and L3 at the masthead, 282 by 48 px", "stack": True,
              "figs": op("C2-S1-And-Masthead-Newsprint-1x", "S1 from its 16 px and 24 px masters, and L3’s masthead master")},
             {"label": "Built: the home page’s masthead at 1440 px, on a 1x screen", "look": "The lockup at its own pixels, then with each pixel four times.",
              "stack": True, "figs": tp("C2-Home-Masthead-1440", "The masthead’s left half") + tp("C2-Home-Masthead-1440-Lockup-Hard-Pixels", "L3 in the masthead, each pixel four times")},
             {"label": "Built: the home page’s masthead at 390 px, on a 1x screen", "look": "The proposed picture swaps the new 24 px master into the built page, since the phone masthead’s drawing comes from the guide’s own code set.",
              "figs": [f("C2-Home-Masthead-390-1x-Today", "Today", "The phone masthead"), f("C2-Home-Masthead-390-1x-Proposed", "Proposed", "The phone masthead with the redrawn 24 px master")]},
             {"label": "Built: Rule 03.6’s plate on the guide", "figs": tp("C2-Guide-Plate-S-03-6-Correct-1x", "Rule 03.6’s correct plate, the mastheads")},
         ],
         "measured": ["Stem and bar edges of T, H, I and N on whole pixels: 20 of 20 in each proposed master, and 0 of 20 in each of today’s.",
                      "Twin letters, from the outlines: in each proposed master the second O, A and T are the first moved a whole number of pixels, with no point apart. Today the twins differ by up to 0.93 px.",
                      "Letter pixels at the ink’s full color on the 1x capture: 70.9 percent at 16 px, where today has 59.0; 79.2 percent at 24 px, where today has 71.7.",
                      "Width over cap height does not change: 10.86 for the 16 px master and 10.05 for the 24 px master, so Rule 03.1’s Width row stands.",
                      "Not redrawn: C’s stroke still falls between pixels, 3.67 px at 16 px and 5.33 px at 24 px, since the finding names O, T and H alone."],
         "replaces": ["`20261028_Wordmark-16px-Master.svg` and `20261028_Wordmark-24px-Master.svg`, with their White twins.",
                      "S1’s 16 px and 24 px masters, each in its three editions, and L3’s 282 by 48 px masthead master with its twin, all cut again from the new drawings."],
         "follows": ["Twelve files land as new names beside today’s.", "The guide’s masthead and the site’s draw the new masters on a 1x screen. Chapters 05 and 06 keep today’s 16 px drawing in their plates until stage 3, when their chain next runs."],
         "departs": ["FE2-04 names no figure for A, and the first sketch made the second A a copy of the first. The board draws both A’s as one symmetric drawing on whole pixels. No point moves more than a quarter pixel at 16 px or 0.6 px at 24 px from today’s first A.",
                     "In the 16 px master the gap from C to T is 2.33 px, where today’s is 1.60, because the second T’s bar becomes 11 px to match the first. That is the finding’s own figure. C keeps today’s curves and place, so its left edge stays sharp.",
                     "The email’s masthead picture is made at twice size, so it takes L3’s print lockup with C1 and no longer draws the 24 px master."],
         "codes": ["C2", "FE2-04", "A1-ED-7", "DR-467", "Rules 03.1, 03.2, 03.6"]},
        {"id": "C3", "title": "C3. Master files for L4, L5, L6 and each L7",
         "text": ["Rule 03.2 tells a producer that L4, L5 and L7 have no master file and to build each from parts. Two producers would build two versions. The proposal draws each lockup once, from the approved masters, on the layout the guide’s own plate draws today, with the tagline as outlines.",
                  "L7 has one file for each pillar, with the pillar’s word as outlines, set as the plate sets its live word. L6 is one ink throughout, for Prussian in White, and takes the smooth display lockmark of C1."],
         "views": [
             {"label": "L4 at 304 px, L7 for Track with its word at 17 px, and L5 at 388 px, on a 2x screen", "look": "The original is built by the guide’s own functions from parts. The proposal places one file for each.",
              "stack": True, "figs": op("C3-L4-L7-L5-Newsprint-2x", "L4, L7 and L5 on Newsprint") + op("C3-L4-L7-L5-Charcoal-2x", "L4, L7 and L5 on Charcoal")},
             {"label": "The same on a 1x screen", "stack": True, "figs": op("C3-L4-L7-L5-Newsprint-1x", "L4, L7 and L5 on Newsprint")},
             {"label": "L7 for Explain, Connect and Act, each with its word at 17 px, on a 2x screen", "look": "The original is the guide’s assembly, which sizes each from an estimate of its word’s width. The proposal places each file.",
              "figs": op("C3-L7-Explain-Connect-Act-2x", "L7 for Explain, Connect and Act")},
             {"label": "The four L7 files", "look": "Each with the wordmark 44 px tall, and with its word at 13 px, the smallest text size.",
              "figs": [f("C3-L7-Four-Files-2x-Proposed", "Proposed", "L7 for Explain, Track, Connect and Act")]},
             {"label": "L6 at its minimum, 884 px", "stack": True, "figs": op("C3-L6-884px-2x", "L6, the editorial signature, on its Prussian strip")},
             {"label": "Built: chapter 03’s sheet of lockups and its L6 plate, on the guide", "look": "The guide’s generator still builds each from parts here; what moves is what C1, C2 and C4 move inside them.",
              "figs": tp("C3-Guide-Plate-S-03-Lockups-1x", "The sheet of lockups") + tp("C3-Guide-Plate-S-03-L6-1x", "L6’s plate")},
         ],
         "measured": ["L4 and L5: the ink box of the file and of today’s assembly agree within one device pixel on a 2x screen.",
                      "L7: the word’s width in each file is within 0.02 units of the live word a browser sets, measured in Chromium. Today’s plate sizes L7 from an estimate of each word’s width, so the file for Track is 289.0 px wide where the plate’s is 293.8.",
                      "With its word at 13 px the longest file, Connect, is 243.5 px wide, so Rule 03.2’s 250 px minimum holds.",
                      "Each L7 file holds the display master. On a 1x screen that serves a wordmark 40 px tall or more, which is L7 at 552 px wide for Explain, 522 for Track, 575 for Connect and 475 for Act. Narrower than that on a 1x screen, L7 is built from a pixel master as today."],
         "replaces": ["Nothing in use. Today no file holds any of these lockups."],
         "follows": ["Seven files and seven White twins land as new files, and Rule 03.2’s Files line lists them."],
         "departs": ["The hairline in L4 and L7 reads its own hook, `--hair`, Stone by default, so it stays the hairline’s color on Charcoal, where the lockmark’s lines turn to Newsprint.",
                     "L6’s file draws no ground. The first sketch drew the Prussian strip into the file; a master that carries no ground can stand on the strip a page already draws, and follows a reader’s forced colors."],
         "codes": ["C3", "FE2-07", "FE13-10", "DR-467", "Rule 03.2"]},
        {"id": "C4", "title": "C4. Ampersand B: one inner edge made straight",
         "text": ["On the inner edge of B’s arm the outline runs two curves where the edge is a straight vertical. A producer who opens the file finds five extra points. The proposal draws that edge as one straight segment. Nothing else in B changes."],
         "views": [
             {"label": "The edge itself, 24 times", "look": "Red dots mark the outline’s points.", "figs": op("C4-Amp-B-Inner-Edge-24-Times", "The inner edge of B’s arm")},
             {"label": "B’s display master at 48, 96, 240 and 480 px, on a 1x screen", "stack": True, "figs": op("C4-Amp-B-Sizes-Newsprint-1x", "Ampersand B in the ground’s ink")},
             {"label": "The same on a 2x screen, in signature red at 48, 96 and 240 px", "figs": op("C4-Amp-B-Sizes-Red-2x", "Ampersand B in signature red")},
             {"label": "The wordmark’s display master at 48 and 96 px, on a 2x screen", "stack": True, "figs": op("C4-Wordmark-Display-Newsprint-2x", "The wordmark’s display master")},
             {"label": "Built: the brief’s back cover and the upright end frame", "stack": True,
              "figs": tp("C4-Brief-Back-Cover", "The back cover of Research brief 01") + tp("C4-Upright-End-Frame-Lockup", "The band of the upright end frame that holds the marks")},
             {"label": "Built: Rule 04.1’s plate on the guide", "figs": tp("C4-Guide-Plate-S-04-1-Correct-1x", "Rule 04.1’s correct plate")},
         ],
         "measured": ["The old curves leave the straight line by 0.127 units of B’s 100 at most, measured along the curves: 0.1266 in the display master and 0.1272 in the badge, which holds B at 1.22 times.",
                      "Pixels that change, with the original and the proposal each drawn alone at one place: 18 pixels at 48 px on a 1x screen, by 11 of 255 levels at most; 23 at 96 px; 65 at 240 px; 98 at 480 px. The original drawn twice gives 0.",
                      "In each of the 13 files this card’s script writes, the path differs from today’s by that one run and by nothing else."],
         "replaces": ["B’s display outline in the nine masters in use that carry it: ampersand B, the wordmark, S1 in two editions, L8, L3’s print lockup, the badge, and the hinge diagram’s display and compact masters; and their eight White twins."],
         "follows": ["Seventeen files land as new names. Every export that draws a display master reruns, and the favicons and avatars with it."],
         "departs": ["The finding gives 0.18 units, which is the farthest handle. The edge itself moves 0.127, the figure you approved.",
                     "The finding counts about fourteen files. Seventeen in use carry the outline. Seventeen more that are records or refused proposals keep it as it is, the condensed set among them."],
         "codes": ["C4", "FE2-11", "DR-467"]},
        {"id": "C5", "title": "C5. The hinge diagram’s second word: IMPROVE",
         "text": ["Under OATH the diagram says UNDERSTAND, the mission’s own verb. Under ACTION it says IMPACT, a noun no locked line uses. The proposal sets IMPROVE there, so the one picture that teaches the brand’s idea quotes the mission’s two verbs, understand and improve."],
         "views": [
             {"label": "The display master at 1,100 px, on a 2x screen", "stack": True, "figs": op("C5-Hinge-Diagram-1100px-Newsprint-2x", "The hinge diagram on Newsprint")},
             {"label": "On Charcoal", "stack": True, "figs": op("C5-Hinge-Diagram-1100px-Charcoal-2x", "The hinge diagram on Charcoal")},
             {"label": "At its minimum, 533 px, on a 1x screen and on a 2x screen", "figs": op("C5-Hinge-Diagram-533px-1x", "The diagram at its minimum") + op("C5-Hinge-Diagram-533px-2x", "The diagram at its minimum")},
             {"label": "Built: Rule 04.5’s plate on the guide", "stack": True, "figs": tp("C5-Guide-Plate-S-04-5-Correct-2x", "Rule 04.5’s correct plate")},
         ],
         "measured": ["The label is set as the first label is set: Inter at weight 600, capitals 26 units, tracked 0.08 em, as outlines. The same method draws UNDERSTAND and IMPACT within 0.01 units of the master’s own.",
                      "IMPROVE is 176.80 units wide, where IMPACT is 152.05. It stands centered under ACTION on the same line, inside the master’s box, which does not change.",
                      "At the 533 px minimum the label’s capitals stand 9.46 px, as today."],
         "replaces": ["`20261028_Hinge-Diagram-V2-Display-Master.svg` and its White twin. The compact master has no labels and takes C4’s edge alone."],
         "follows": ["Rule 04.5’s text, its plate’s label and alt, and every line that says IMPACT take the editor’s words."],
         "departs": ["The static font file the diagram’s first generator read is not on this machine. The label comes from the guide’s own Inter at weight 600, proved against the two labels in the master."],
         "codes": ["C5", "FE1-17", "DR-467", "Rule 04.5"]},
        {"id": "C6", "title": "C6. The keyline’s floor, by type style",
         "text": ["On November 24 you approved a 1 px Charcoal keyline inside the red B of a hinge headline on Newsprint, so the mark passes 3 to 1. At 26 px, the size a phone gets, B’s thin strokes are about 2.4 px wide and the two edges take 2 px of it. The mark reads as a dark outline with red specks.",
                  "The proposal sets a floor by type style. In the title and section styles B keeps Pillar Red and its keyline. In H3 and smaller styles on Newsprint, B takes the headline’s ink and no keyline. On White and Charcoal, where red needs no keyline, B stays red in every style."],
         "views": [
             {"label": "Rule 04.3’s three headlines on Newsprint, on a 1x screen", "look": "The title and section styles are the same in both. The third headline, H3 at 26 px, is the one that changes.",
              "figs": op("C6-Hinge-Headlines-Newsprint-1x", "Three hinge headlines at 56, 44 and 26 px")},
             {"label": "The same on a 2x screen", "figs": op("C6-Hinge-Headlines-Newsprint-2x", "Three hinge headlines at 56, 44 and 26 px")},
             {"label": "The 26 px headline alone: at true size on a 1x screen, on a 2x screen, and its second line with each pixel eight times", "stack": True,
              "figs": op("C6-H3-26px-Newsprint-1x", "The H3 headline at 26 px") + op("C6-H3-26px-Newsprint-2x", "The H3 headline at 26 px") + op("C6-H3-26px-Newsprint-1x-Eight-Times", "The start of the second line, each pixel eight times")},
             {"label": "H3 at its largest, 32 px, and H4 at 20 px, on a 2x screen", "figs": op("C6-H3-32px-And-H4-Newsprint-2x", "H3 at 32 px and H4 at 20 px")},
             {"label": "On White and on Charcoal, today and proposed: B stays red", "figs": [f("C6-H3-26px-White-2x-Stays-Red", "Today and proposed", "The H3 headline on White"), f("C6-H3-26px-Charcoal-2x-Stays-Red", "Today and proposed", "The H3 headline on Charcoal")]},
             {"label": "Built: Rule 04.3’s plate on the guide", "figs": tp("C6-Guide-Plate-S-04-3-Correct-2x", "Rule 04.3’s correct plate")},
             {"label": "The second question: a hinge line smaller than large text. Illustrative", "look": "No hinge style sets this small today. A line at 17 px bold, with B in red and then in the headline’s ink, on White and on Charcoal.",
              "figs": [f("C6-Second-Ask-17px-White-2x-Red", "Red", "A 17 px hinge line on White, B in red"), f("C6-Second-Ask-17px-White-2x-Ink", "Ink", "The same line, B in the headline’s ink"),
                       f("C6-Second-Ask-17px-Charcoal-2x-Red", "Red", "A 17 px hinge line on Charcoal, B in red"), f("C6-Second-Ask-17px-Charcoal-2x-Ink", "Ink", "The same line, B in the headline’s ink")]},
         ],
         "measured": ["Today, at 26 px on a 1x screen, B draws 284 pixels: 29 at Pillar Red, 57 at Charcoal and 198 blends, so one pixel in ten is red. On a 2x screen 226 of 1,005 are red, 22 percent.",
                      "The keyline is 1 px wide on a 1x screen and 2 device pixels on a 2x screen, read at 26 px.",
                      "Contrast, from the colors as drawn: Pillar Red on Newsprint 2.96 to 1; the Charcoal keyline, and the headline’s ink, on Newsprint 13.29; Pillar Red on White 4.17; on Charcoal 4.49. Each hinge style is large text, so the floor is 3 to 1, and every form here passes it."],
         "replaces": ["No master. The red B with its keyline in H3 and smaller hinge headlines on Newsprint."],
         "follows": ["Rule 04.3’s keyline row and plate, the opener’s phone form, and each plate that draws an H3 hinge headline on Newsprint.",
                     "Rule 04.3’s failure plate, which teaches one red mark to a view, sets its headline in the section style, where B is still red, so it still teaches its one fault.",
                     "No card in the kit changes. Each card that sets a hinge headline sets it at 80 px or 110 px in the title style. A later card that sets one under the section style on Newsprint draws B in the headline’s ink."],
         "departs": ["FE2-06 set the floor at a height, B 32 px or taller. You approved it by type style, which a producer can follow without measuring."],
         "codes": ["C6", "FE2-06", "DR-330", "DR-347", "DR-467", "Rule 04.3"]},
        {"id": "B35", "title": "B35. Four pixel fits for the pillar row at 48 px",
         "text": ["Near the top of a page the four pillar icons stand at 48 px beside bold words. On a 1x screen each icon draws its master with a line of 1.26 px, which a screen spreads over two or three pixels of gray. The words look printed and the drawings look sketched.",
                  "The proposal draws each icon again on the 48 px grid, pixel by pixel, with a 2 px line, as the row already has at 16 and 24 px. No shape changes: each fit is its master’s drawing set on whole pixels, and Act keeps today’s size. From 2x the row draws the master with its line at 5.33 units, which is 2 px at 48 px."],
         "views": [
             {"label": "The 48 px row on a 1x screen, on Newsprint", "stack": True, "figs": op("B35-Pillar-Row-48px-Newsprint-1x", "Explain, Track, Connect and Act at 48 px")},
             {"label": "The four icons with each pixel six times", "stack": True, "figs": op("B35-Pillar-Icons-48px-1x-Hard-Pixels", "The four icons on a 1x screen")},
             {"label": "The row on a 2x screen", "look": "The proposal draws each master with its line at 5.33 units.", "stack": True, "figs": op("B35-Pillar-Row-48px-Newsprint-2x", "The row on a 2x screen")},
             {"label": "On Charcoal, on a 1x screen and on a 2x screen", "stack": True, "figs": op("B35-Pillar-Row-48px-Charcoal-1x", "The row on Charcoal") + op("B35-Pillar-Row-48px-Charcoal-2x", "The row on Charcoal")},
             {"label": "The Red-Black edition at 48 px on a 1x screen", "look": "Today’s Red-Black masters beside the four Red-Black fits, at their own pixels and with each pixel six times. This edition records where each master’s red parts fall; the row draws it only for the current pillar, from 48 px.",
              "figs": op("B35-Pillar-Icons-48px-Red-Black-1x", "The four icons in red and black") + op("B35-Pillar-Icons-48px-Red-Black-1x-Hard-Pixels", "The four icons in red and black, each pixel six times")},
         ],
         "measured": ["Ink pixels at the ink’s full color on a 1x screen: 100 percent in each fit. Today’s masters draw 14 percent for Explain, 17 for Track, 13 for Connect and 12 for Act.",
                      "On a 2x screen, with the line at 5.33 units: 63, 60, 60 and 60 percent, where today’s line gives 46, 45, 43 and 41.",
                      "Ink boxes of the fits, wide by tall: Explain 40 by 31 px, Track 41 by 32, Connect 40 by 24, Act 23 by 31. Today’s masters on a 1x screen stand 40 by 30, 42 by 31, 42 by 24 and 24 by 32.",
                      "Gaps: every gap in the four fits is at least 1 px of clear ground. Act’s finger keeps 2 px between its edges and each knuckle 1 px. Track’s pin keeps a 2 px hole in its head, and its handle stays hollow."],
         "replaces": ["Nothing in use. On a 1x screen the 48 px row draws each master today."],
         "follows": ["Eight files land, a Black and a Red-Black edition of each fit, and the sprite’s pillar family takes the size 48.",
                     "The row gains the switch a 24 px symbol has: the fit under 2x and the master from 2x. The master’s line is set through a custom property the sprite writes, as our engineer measured.",
                     "Rules 09.1 and 09.3 take the editor’s words."],
         "departs": ["Act’s knuckles stand 3 px apart, where the master’s are 3.46. That keeps each knuckle’s gap a whole pixel and makes the hand 1 px narrower at its right edge.",
                     "Explain’s cover line meets the spine 1 px lower than the master’s, so one clear pixel stays between the page and the cover.",
                     "My count of full-color pixels for today’s row, 12 to 17 percent, is stricter than the finding’s 37 to 43, which allowed near matches. The fits measure 100 percent by either count."],
         "codes": ["B35", "FE2-19", "DR-466", "DR-111", "DR-179", "Rules 09.1 and 09.3"]},
        {"id": "B30", "title": "B30. The wordmark at 16 px tall on screens between 1x and 2x",
         "text": ["A pixel master is drawn for a screen that gives each CSS pixel one device pixel, and on a 2x screen the display master is the cleaner drawing at every size. Between the two, on screens of 1.25 and 1.5, neither drawing is clean at 16 px tall, so this is a choice.",
                  "A pixel master keeps its 3 px gaps there and blurs its stems, since no stem lands on whole device pixels. The display master keeps true letters and closes up: its letters stand as near as the large wordmark’s do, which at 16 px tall leaves the gap from C to T under one device pixel."],
         "views": [
             {"label": "At 16 px tall on a screen of 1.25 device pixels to the CSS pixel, each device pixel three times", "stack": True,
              "figs": [f("B30-Wordmark-16px-At-1-25-Hard-Pixels-Pixel-Masters-Today", "Pixel master, today", "The 16 px master"),
                       f("B30-Wordmark-16px-At-1-25-Hard-Pixels-Pixel-Masters-Proposed", "Pixel master, redrawn", "The redrawn 16 px master"),
                       f("B30-Wordmark-16px-At-1-25-Hard-Pixels-Display-Master", "Display master", "The display master at 16 px tall")]},
             {"label": "At 20 px tall on a screen of 1.25 device pixels to the CSS pixel, each device pixel three times", "stack": True,
              "figs": [f("B30-Wordmark-20px-At-1-25-Hard-Pixels-Pixel-Masters-Today", "Pixel master, today", "The 24 px master at 20 px tall"),
                       f("B30-Wordmark-20px-At-1-25-Hard-Pixels-Pixel-Masters-Proposed", "Pixel master, redrawn", "The redrawn 24 px master at 20 px tall"),
                       f("B30-Wordmark-20px-At-1-25-Hard-Pixels-Display-Master", "Display master", "The display master at 20 px tall")]},
             {"label": "At 24 px tall on a screen of 1.25 device pixels to the CSS pixel, each device pixel three times", "stack": True,
              "figs": [f("B30-Wordmark-24px-At-1-25-Hard-Pixels-Pixel-Masters-Today", "Pixel master, today", "The 24 px master at 24 px tall"),
                       f("B30-Wordmark-24px-At-1-25-Hard-Pixels-Pixel-Masters-Proposed", "Pixel master, redrawn", "The redrawn 24 px master at 24 px tall"),
                       f("B30-Wordmark-24px-At-1-25-Hard-Pixels-Display-Master", "Display master", "The display master at 24 px tall")]},
             {"label": "At 16 px tall on a screen of 1.5 device pixels to the CSS pixel, each device pixel three times", "stack": True,
              "figs": [f("B30-Wordmark-16px-At-1-5-Hard-Pixels-Pixel-Masters-Today", "Pixel master, today", "The 16 px master"),
                       f("B30-Wordmark-16px-At-1-5-Hard-Pixels-Pixel-Masters-Proposed", "Pixel master, redrawn", "The redrawn 16 px master"),
                       f("B30-Wordmark-16px-At-1-5-Hard-Pixels-Display-Master", "Display master", "The display master at 16 px tall")]},
             {"label": "At 20 px tall on a screen of 1.5 device pixels to the CSS pixel, each device pixel three times", "stack": True,
              "figs": [f("B30-Wordmark-20px-At-1-5-Hard-Pixels-Pixel-Masters-Today", "Pixel master, today", "The 24 px master at 20 px tall"),
                       f("B30-Wordmark-20px-At-1-5-Hard-Pixels-Pixel-Masters-Proposed", "Pixel master, redrawn", "The redrawn 24 px master at 20 px tall"),
                       f("B30-Wordmark-20px-At-1-5-Hard-Pixels-Display-Master", "Display master", "The display master at 20 px tall")]},
             {"label": "At 24 px tall on a screen of 1.5 device pixels to the CSS pixel, each device pixel three times", "stack": True,
              "figs": [f("B30-Wordmark-24px-At-1-5-Hard-Pixels-Pixel-Masters-Today", "Pixel master, today", "The 24 px master at 24 px tall"),
                       f("B30-Wordmark-24px-At-1-5-Hard-Pixels-Pixel-Masters-Proposed", "Pixel master, redrawn", "The redrawn 24 px master at 24 px tall"),
                       f("B30-Wordmark-24px-At-1-5-Hard-Pixels-Display-Master", "Display master", "The display master at 24 px tall")]},
             {"label": "At 16 px tall on a screen of 2 device pixels to the CSS pixel, each device pixel three times", "stack": True,
              "figs": [f("B30-Wordmark-16px-At-2-Hard-Pixels-Pixel-Masters-Today", "Pixel master, today", "The 16 px master"),
                       f("B30-Wordmark-16px-At-2-Hard-Pixels-Pixel-Masters-Proposed", "Pixel master, redrawn", "The redrawn 16 px master"),
                       f("B30-Wordmark-16px-At-2-Hard-Pixels-Display-Master", "Display master", "The display master at 16 px tall")]},
         ],
         "measured": ["The display master’s gap from C to T is 3.96 of its 100 units. In device pixels that is 0.73 at 16 px tall on a screen of 1.25 and 0.88 on a screen of 1.5; 0.92 and 1.10 at 20 px tall; 1.10 and 1.32 at 24 px tall; and 1.17 at 16 px tall on a 2x screen.",
                      "Captured in Chromium at 16, 20 and 24 px tall, at 1.25, 1.5 and 2 device pixels to the CSS pixel. No other size and no other density was captured.",
                      "At 16 to 19 px tall a 1x screen draws the 16 px master, and from 20 px tall the 24 px master, which is the wordmark’s own range in Rule 03.4."],
         "replaces": ["Nothing. Both forms use drawings that exist: the pixel masters, redrawn under C2 if you say yes there, and the display master."],
         "follows": ["Option a: Rules 03.4, 04.1 and 03.6 gain one clause in the editor’s words, and the mastheads show the 16 px master on screens under 2x at 16 to 19 px tall.",
                     "Option b: the three rules stand as they print today, and every screen over 1x draws the display master from 16 px tall."],
         "departs": ["FE2-01 gave one switch at 1.5 for every size, citing the end mark, which switches at 1. Option b is that finding with the end mark’s true figure. Option a adds a second figure for one size range, the icons’ own 2."],
         "codes": ["B30", "FE2-01", "DR-180", "DR-179", "Rules 03.4, 03.6 and 04.1"]},
    ],
    "sight": {
        "title": "Shown for sight: B35’s other drawings, B30’s other drawings and forced colors",
        "lede": "These ask nothing. You approved each on December 10, and they are drawn here so you see them before they land with the answers above.",
        "cards": [
            {"id": "B35b", "title": "B35, from 2x: all 41 symbols at 24 px with a heavier line",
             "text": ["From 2x the 24 px symbols draw their masters, whose line is 0.50 to 0.63 px. The proposal sets it at 4.3 units, 0.8 px. Our identity designer read all 41 on this sheet at twice its size. Every gap holds. The two tightest are the calendars of R-06 and the cards of CL-039, and both hold. Market Power, CL-051, keeps today’s line, as you approved, since its windows close at 4.3."],
             "views": [{"label": "All 41 at 24 px on a 2x screen, on Newsprint", "stack": True, "figs": op("B35-Symbols-24px-All-41-Newsprint-2x", "The four pillar icons and the 37 topic and atlas symbols")},
                       {"label": "On Charcoal", "stack": True, "figs": op("B35-Symbols-24px-All-41-Charcoal-2x", "The 41 symbols on Charcoal")}]},
            {"id": "B35c", "title": "B35: two 24 px fits and the Search ring, on a 1x screen",
             "text": ["CL-032, Local reporting, opens its picture block to an outline and drops the second sheet’s edge: 162 ink pixels become 143. CL-039, Feed ranking, drops each card’s short line: 169 become 157. Both are the finding’s own figures. Search, the drawing you chose by name on November 10, keeps its shape: its ring grows from a radius of 7 to 7.5 about the same center, so its 2 px line covers whole pixels, and its handle starts at 16, 16."],
             "views": [{"label": "CL-032, CL-039 and Search at 24 px, at their own pixels and with each pixel seven times",
                        "figs": op("B35-Two-Fits-And-Search-24px-Newsprint-1x", "The three drawings at 24 px") + op("B35-Two-Fits-And-Search-24px-1x-Hard-Pixels", "The three drawings, each pixel seven times")}]},
            {"id": "B30a", "title": "B30: the phone masthead with the display master",
             "text": ["On a dense screen the masthead draws the wordmark’s display master in place of a pixel master. The built picture adds a third drawing to the home link, in the form our accessibility lead ruled: each drawing is a named image, and one is displayed at a time. In the built page the link’s displayed drawings counted 1 at 390 and 360 px on 1x and 2x, at 1440 px, and under print media."],
             "views": [{"label": "The home page’s masthead at 390 px on a 2x screen", "figs": [f("B30-Phone-Masthead-390-2x-Today", "Today", "The phone masthead, the 24 px master at twice its size"), f("B30-Phone-Masthead-390-2x-Proposed", "Built", "The phone masthead with the display master at 24 px tall")]},
                       {"label": "At 360 px on a 2x screen", "figs": [f("B30-Phone-Masthead-360-2x-Today", "Today", "The masthead at 360 px, the 16 px master at twice its size"), f("B30-Phone-Masthead-360-2x-Proposed", "Built", "The masthead at 360 px with the display master at 16 px tall")]}]},
            {"id": "B30c", "title": "B30: ampersand B raised 2 percent on the avatar tile",
             "text": ["B’s weight sits low, since its lower bowl is the larger, so the tile raises it 2 percent of its side, 22 px on the 1,080 px tile. Our engineer built it in this stage."],
             "views": [{"label": "The avatar tile, 1,080 px, at its own pixels", "stack": True, "figs": [f("B30-Avatar-Tile-1080-Today", "Today", "The Charcoal avatar tile with B centered by its box"), f("B30-Avatar-Tile-1080-Built", "Built", "The tile with B raised 22 px")]}]},
            {"id": "R14", "title": "Every candidate under forced colors",
             "text": ["Each candidate draws its ink in the page’s text color and its red through the hooks the renderers set today, so a page can turn both to the system’s color. Under forced colors, light and dark, every pixel of the 26 drawings lies between the system’s ground and its text color, at 21 to 1, and none stays red."],
             "views": [{"label": "The candidates placed as the kit places a mark, then under forced colors", "stack": True,
                        "figs": [f("R14-Candidates-As-Placed-Newsprint", "As placed", "Twenty-two identity candidates and the four pixel fits on Newsprint"),
                                 f("R14-Forced-Colors-Light-Candidates", "Forced colors, light", "The same sheet under forced colors, black on white"),
                                 f("R14-Forced-Colors-Dark-Candidates", "Forced colors, dark", "The same sheet under forced colors, white on black")]}]},
        ],
    },
    "tested": [
        "Each candidate’s figures, by script, from its own outline: `work/boards/apply-3/candidate-masters/measures/`. All 58 candidates carry the proposal sentence in a title, a description or a comment.",
        "Each proof sheet captured in Chromium at one and at two device pixels to the CSS pixel, on Newsprint and Charcoal, each block cut from one unscrolled picture of its page. The wordmark at 16, 20 and 24 px tall and the lockmark at 24 and 48 px were also captured at 1.25 and 1.5.",
        "Pixel counts on those captures: links in device pixels, full-color shares, ink boxes, B’s red and Charcoal pixels at 26 px, and the pixels C4 moves, with the original drawn twice as the measure of the browser’s own noise, which was 0.",
        "The twin letters of the two small wordmarks, from their outlines.",
        "The kit’s own build of the X card, the email, the home page, the video frames and Research brief 01 in a scratch copy with the candidates placed: 0 faults in each, the card’s feed check among them.",
        "The guide’s own identity generator in a scratch copy with the candidates placed: 73 specimens built, and its reader of the lockmark’s parts for chapter 17 read the smooth master.",
        "The method that outlines IMPROVE, against the two labels in today’s master.",
        "Forced colors on a sheet of 26 candidates, light and dark.",
        "The home link’s drawings in the built page with a third, dense drawing added: one displayed at each width, each density and in print.",
        "A look by eye at every capture as it was made, enlarged where it was small.",
        "The poster’s built picture, taken again by the main session from the page of stage 1’s closing run, after the design director’s fix, at the same depth on the page as today’s.",
        "A look at every card of this page as built, at 1440 and at 390 px, on whole-page pictures reduced to a third and to a half. At that reduction the identity designer read each card’s order, that every picture drew, that pairs stand side by side at 1440 px and that wide pictures scroll in their boxes at 390 px. No single pixel was read on those pictures. Two pictures changed after that look, the Red-Black enlargement and the avatar tile at its own pixels. The first was looked at as a file, and both were measured on the page.",
        "On the final page, by script: no picture is drawn at any size but its own at 1440 or at 390 px; 3 pictures stand in a scrolling box at 1440 px, the forced-color sheets, and 151 at 390 px; the page does not scroll sideways at either width.",
    ],
    "not_tested": [
        "Nothing was printed, and no press file was opened. Print sizes are drawn on screen at 96 px to the inch.",
        "Safari, Firefox and a real phone. Every capture is Chromium’s.",
        "The wordmark between 1x and 2x at any size but 16, 20 and 24 px tall, and at any density but 1.25, 1.5 and 2.",
        "The guide’s whole page with the candidates in it. The plates here come from the identity generator’s own preview, and chapters 05, 06, 09, 16, 17 and 20 to 25 were not rebuilt with the candidates.",
        "The pillar fits in the sprite and in chapter 09’s own plates. The row here places the fit files as the sprite would draw them.",
        "The email’s masthead picture in the kit’s own build. The proposed picture is drawn on a proof sheet in the picture’s box.",
        "The studio’s likeness test on the four fits.",
        "Rule 08.2’s feed test in the guide’s own form. The kit’s feed check passed on the scratch card.",
        "A screen reader on the masthead’s third drawing. The count is of displayed named images in the page.",
        "The light contrast theme on a candidate in a web page.",
        "The opener’s phone form for C6, and Rule 04.3’s failure plate with its headline in the section style.",
    ],
}


def main():
    old = json.loads(OUT.read_text()) if OUT.exists() else {}
    M["reply_line"] = old.get("reply_line")
    M["reply_note"] = old.get("reply_note")
    # The copy editor's rows on the board's words (a fresh read of December 16, placed by the main session): each is
    # (the words as they stood, the replacement), kept in identity-editor-rows.json and applied here, so a rebuild keeps
    # them. A row that matches nothing, or more than one string, is reported and never guessed at.
    rows_file = OUT.with_name("identity-editor-rows.json")
    if rows_file.exists():
        rows = json.loads(rows_file.read_text(encoding="utf-8"))
        text = json.dumps(M, indent=1, ensure_ascii=False)
        missed = []
        for old_words, new_words in rows:
            a = json.dumps(old_words, ensure_ascii=False)[1:-1]
            b = json.dumps(new_words, ensure_ascii=False)[1:-1]
            n = text.count(a)
            if n == 1 or (n > 1 and old_words.startswith("Twins outside")):
                text = text.replace(a, b)
            else:
                missed.append((n, old_words[:70]))
        for n, w in missed:
            print(f"editor row not placed ({n} matches): {w}")
        OUT.write_text(text)
        print(f"editor rows: {len(rows) - len(missed)} of {len(rows)} placed")
        return
    OUT.write_text(json.dumps(M, indent=1, ensure_ascii=False))
    print(f"{OUT.relative_to(ROOT)}: {len(M['asks'])} asks, {len(M['twins']['asks'])} twins, {len(M['cards'])} cards, {len(M['sight']['cards'])} cards for sight")


if __name__ == "__main__":
    main()
