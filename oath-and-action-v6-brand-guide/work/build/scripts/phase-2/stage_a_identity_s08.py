"""Chapter 08 The lockmark: specimens.

Apply pass, November 7, 2026 (DR-110, D2-325 to D2-327): the lockmark keeps four fixed places and codes nothing. Rule
08.1 keeps its plates. Rule 08.2 draws the four places at true size: the masthead (L3 from 768 px), the page header
(24 px beside the section label), the footer (24 px beside the tagline, 16 px in a chart's footer) and the sign-off
(48 px from the display master). Rule 08.3 shows a bill as chapter 11 draws it, and the same bill drawn on the grid as a
labeled failure. The old Rules 08.3 to 08.9, the codes table, the stages sheet and the composer leave the chapter.

Q1 to Q4 pass, November 8, 2026 (DR-131, CD-N9): the masthead (L3's masthead master) and the sign-off draw the 48 px
master at 48 px; Rule 08.1's plate shows the four masters; Rule 08.2's places stand 16 px in from the frame.

Promotion, November 10, 2026 (DR-181): the 24 and 48 px masters are the rebuilt files, each node and the lever one
outline, through stage_a_identity_lib.LOCK; the drawings on the plates keep the same pixels.

Promotion C, November 11, 2026 (DR-211): the sign-off place shows a social card's corner, so it draws the 48 px master
at exactly twice its size, 96 px (stage_a_identity_lib.sign_off).

Apply 3b, stage 2, December 29, 2026 (C1, DR-492): the lockmark is one drawing at two weights, each with a pixel master
for a 1x screen and a smooth master for denser screens and print. Rule 08.1's plate draws its construction and its
120 px drawing from the smooth display master and shows both smooth masters beside the pixel masters; the sign-off on
a social card draws the smooth display master at 96 px. The fifth edition's display drawing retires from use and stays
only in Rule 08.1's failure plate, which shows it scaled to 16 px (stage_a_identity_lib.LOCK_V5). A plate keeps one
drawing of each place, chosen as for a 1x screen, so the masthead, page header and footer keep the pixel masters."""
from stage_a_identity_lib import (E, LOCK, LOCK_V5, SIGN_OFF, fragment, mark, lockmark, sign_off, sgrid, progress, illus, head_label, dnp,
                                  steps, ink, ink2, hair, pal, ground, ty, tv)
import re

from stage_a_identity_s03 import rec as _rec, l3_small

S = []
PHONE = 358
TAGLINE = "A country that answers to its people."


def spec(fn):
    S.append(fn)
    return fn


def rec(*a, **k):
    k.setdefault("chapter", "08")
    return _rec(*a, **k)


# ------------------------------------------------------------------------------------------- 08.1
@spec
def s_08_1_correct():
    # C1 (DR-492): the construction is the smooth display master's, on its own field of 48 units
    F, CENTERS, NODE_R, LEVER_R = 48, (4.5, 23.5, 42.5), 3.5, 4.5
    k = 240 / F
    a = ink("newsprint")
    lines = []
    for c in CENTERS:
        X = 64 + c * k
        lines.append(f'<line x1="{X:.1f}" x2="{X:.1f}" y1="24" y2="36" stroke="{a}" stroke-width="1"/>')
        lines.append(f'<text x="{X:.1f}" y="18" text-anchor="middle" font-size="13" fill="{a}">{c:g}</text>')
    lines.append(f'<text x="{64 + 240 + 16}" y="{40 + CENTERS[2] * k + 5:.1f}" font-size="13" fill="{a}">Lever, radius {LEVER_R:g}, Pillar Red</text>')
    lines.append(f'<text x="{64 + 240 + 16}" y="{40 + CENTERS[1] * k + 5:.1f}" font-size="13" fill="{a}">Node, radius {NODE_R:g}</text>')
    lines.append(f'<text x="{64 + 240 + 16}" y="{40 + CENTERS[0] * k + 5:.1f}" font-size="13" fill="{a}">Links, 1 unit wide, Stone</text>')
    lines.append(f'<text x="64" y="{40 + 240 + 24}" font-size="13" fill="{a}">Field {F} units; node centers 4.5, 23.5 and 42.5 on each axis</text>')
    over = (f'<svg xmlns="http://www.w3.org/2000/svg" width="560" height="320" viewBox="0 0 560 320" aria-hidden="true" class="oai-svg" '
            f'style="position:absolute;left:0;top:0;font-family:var(--oa-font-family-reading)">{"".join(lines)}</svg>')
    cons = (f'<div style="position:relative;width:560px;height:320px">{over}'
            f'<div style="position:absolute;left:64px;top:40px">{mark(LOCK["display"], h=240, label="Lockmark construction, smooth display master at 240 px")}</div></div>')

    def it(lbl, inner, box):
        # each mark stands on the foot of a box as tall as its row's tallest mark, so a row's marks share one bottom line
        # and its labels one top line; a number keeps its unit on its line (CA-N4); the labels take whole-pixel lines,
        # so every row, and each pixel master in it, starts on a whole pixel of the stage
        lab = re.sub(r"(\d) (px)\b", "\\1\u00a0\\2", E(lbl))
        return (f'<div class="oai-cell"><div style="height:{box}px;display:flex;align-items:flex-end">{inner}</div>'
                f'<span class="oai-tag" style="max-width:240px;line-height:18px;text-wrap:balance">{lab}</span></div>')
    # One grid of three columns, so each weight's pixel master and its smooth master stand in the same two columns in
    # every row (CA-S14: each row one group). First the smooth display master at two sizes with their places named
    # (round 2, CD-S15): 120 px, a size it serves on every screen, and 96 px, a social card's sign-off. Then each
    # weight's two masters at their own sizes, the pixel master beside the smooth one: the display weight at 48 px, the
    # small weight at 24 px, and the 16 px master, which serves every screen. Then the 48 px master on the two dark
    # surfaces.
    grid = ('<div style="display:grid;grid-template-columns:220px 240px minmax(0,1fr);gap:24px 32px;align-items:start">'
            + it("Smooth display master, 120 px; every size from 49 px on a 1x screen",
                 lockmark(120, label="Lockmark, smooth display master, at 120 px"), 120)
            + it("Smooth display master, 96 px; a social card's sign-off",
                 sign_off("social", label="Lockmark, smooth display master at 96 px, a social card's sign-off"), 120)
            + '<span></span>'
            + it("48 px master, for a 1x screen", lockmark(48, label="Lockmark, 48 px master"), 48)
            + it("Smooth display master, 48 px, for denser screens and print",
                 lockmark(48, screen="dense", label="Lockmark, smooth display master, at 48 px"), 48)
            + '<span></span>'
            + it("24 px master, for a 1x screen", lockmark(24, label="Lockmark, 24 px master"), 24)
            + it("Smooth small master, 24 px, for denser screens and print",
                 lockmark(24, screen="dense", label="Lockmark, smooth small master, at 24 px"), 24)
            + it("16 px master, for every screen", lockmark(16, label="Lockmark, 16 px master"), 24)
            + '</div>')
    body = ('<div class="oai-panel oai-s-newsprint"><div class="oai-stack" style="gap:24px">' + cons + grid
            + '<div class="oai-row" style="flex-wrap:nowrap">'
            + f'<div class="oai-cell"><div class="oai-s-charcoal" style="padding:12px;line-height:0">{lockmark(48, surface="charcoal", label="Lockmark at 48 px on Charcoal")}</div><span class="oai-tag">On Charcoal</span></div>'
            + f'<div class="oai-cell"><div class="oai-s-prussian" style="padding:12px;line-height:0">{lockmark(48, surface="prussian", label="Lockmark at 48 px on Prussian, all White")}</div><span class="oai-tag">On Prussian, all White</span></div>'
            + '</div></div></div>')
    # the editor's row J6b: the engineer's description of the plate as built, with one clause added in its fourth sentence
    alt = ("The lockmark: nine nodes on a three by three grid joined by links around the edge and through the center, with "
           "a larger red node, the lever, at bottom right. Its construction at 240 pixels from the smooth display master, "
           "with the node centers and radii on a field of 48 units. Then the smooth display master at true size, at 120 "
           "pixels, labeled for every size from 49 pixels on a 1x screen, and at 96 pixels, a social card's sign-off. Below, "
           "each weight's two masters side by side at their own sizes, the first drawn on whole pixels and the second with true "
           "circles: the 48 pixel master for a 1x screen beside the smooth display master at 48 pixels for denser screens "
           "and print, then the 24 pixel master beside the smooth small master at 24 pixels, and the 16 pixel master, for "
           "every screen. Each has the same nine nodes, links and lever. "
           "Last, the 48 pixel master on Charcoal, in Newsprint with its red lever, and on Prussian, all in White.")
    return rec("s-08-1-correct", "08.1", 700, alt, body, fit_switch=True,
               notes="Since December 29, 2026 (C1, DR-492). Construction from the smooth display master, "
                     "lockmark/20261229_Lockmark-Smooth-Display-Master.svg, at 240 px: field 48 units, node centers 4.5, 23.5 "
                     "and 42.5, nodes of radius 3.5, a lever of radius 4.5, links 1 unit wide. The same master at 120 px, a "
                     "size it serves on every screen and the size chapter 17's lever player uses (D2-1397), beside itself "
                     "at 96 px, the social card's sign-off, which drew the 48 px master at twice its size from November 11 "
                     "to December 29 (DR-211). Then each weight's pixel master beside its smooth master at their own sizes: "
                     "the 48 px master, lockmark/20261109_Lockmark-48px-Master-Outline.svg, beside the smooth display master "
                     "at 48 px; the 24 px master, lockmark/20261109_Lockmark-24px-Master-Outline.svg, beside the smooth small "
                     "master, lockmark/20261229_Lockmark-Smooth-Small-Master.svg, at 24 px; and the 16 px master, unchanged, "
                     "which serves every screen. A plate is a picture of each named master, so the smooth masters draw here "
                     "on a 1x screen too. On Charcoal and on Prussian, the 48 px master, the one a 1x screen draws at 48 px.")


@spec
def s_08_1_failure():
    v = mark(LOCK_V5, h=16, decorative=True)      # the fifth edition's display drawing, retired from use by C1 (DR-492)
    body = ('<div class="oai-panel oai-s-newsprint"><div class="oai-row mid">'
            f'<span class="oai-red" data-red="signature" data-failure="true">{v}</span>'
            f'<span class="oai-tag">The fifth edition\'s master scaled to 16 px</span>'
            f'<span style="width:24px"></span>{lockmark(16, label="The 16 px master, for comparison")}<span class="oai-tag">The 16 px master</span></div></div>')
    alt = ("Failure case: the lockmark master from our brand guide's fifth edition scaled to 16 pixels, its nodes no wider "
           "than its links and the lever a single pink pixel, beside the 16 pixel master for comparison.")
    return rec("s-08-1-failure", "08.1", 420, alt, body,
               notes="The fifth edition's display drawing, lockmark/20261107_Lockmark-Display-Master.svg, which retired from "
                     "use on December 29, 2026 (C1, DR-492) and stays in the folder as the record. This plate is the one "
                     "place the guide still draws it, as the failure it shows.")


# ------------------------------------------------------------------------------------------- 08.2
PLACE_CSS = (".oai-pl8{display:flex;flex-direction:column;gap:28px;padding:12px 16px 16px}"
             ".oai-pl8 .oai-pl8-h{display:flex;flex-wrap:wrap;gap:4px 10px;align-items:baseline;margin:0 0 8px}"
             ".oai-pl8 .oai-pl8-n{font:var(--oa-type-label);letter-spacing:var(--oa-type-label-letter-spacing);text-transform:uppercase}"
             ".oai-pl8-row{display:flex;flex-wrap:wrap;gap:16px 24px;align-items:flex-start}")


def _place(name, where, inner, scope=""):
    lab = f'{illus()}<span class="oai-tag">{E(scope)}</span>' if scope else ""
    return (f'<div><p class="oai-pl8-h"><span class="oai-pl8-n">{E(name)}</span><span class="oai-tag">{E(where)}</span>{lab}</p>'
            f'{inner}</div>')


def _masthead():
    nav = "".join(f'<span style="{ty("ui")};white-space:nowrap">{t}</span>' for t in ("Explain", "Track", "Connect", "Act"))
    return (f'<div class="oai-s-newsprint" style="width:768px;height:80px;display:flex;align-items:center;justify-content:space-between;'
            f'padding:0 32px;border:1px solid {hair("newsprint")}">{l3_small(24, label="Oath & Action, L3: the wordmark with the lockmark at 48 px")}'
            f'<div style="display:flex;gap:24px">{nav}</div></div>')


def _page_header(width=600):
    return (f'<div class="oai-s-white" style="width:{width}px;display:flex;align-items:center;gap:12px;padding:16px 24px;border:1px solid {hair("white")}">'
            f'{lockmark(24, surface="white", label="Lockmark, 24 px, in a page header")}'
            f'<span class="oai-label" style="color:{ink("white")}">03 · Who writes the budget</span>'
            f'<span style="margin-left:auto;{ty("caption")};color:{ink2("white")}" class="oai-num">7</span></div>')


def _footer(width="600px"):
    return (f'<div class="oai-s-charcoal" style="width:{width};display:flex;align-items:center;gap:12px;padding:16px 24px">'
            f'{lockmark(24, surface="charcoal", label="Lockmark, 24 px, in a footer on Charcoal")}'
            f'<span style="{ty("body-small")};color:{ink("charcoal")}">{E(TAGLINE)}</span></div>')


CHART_SOURCE = ("Source: U.S. Bureau of Labor Statistics, Current Employment Statistics, all nonfarm employees, monthly change, "
                "seasonally adjusted, January 2022 to September 2026, United States, via FRED, Federal Reserve Bank of St. Louis. "
                "Retrieved November 6, 2026.")


def _chart_foot():
    return (f'<div class="oai-s-newsprint" style="width:600px;display:flex;align-items:flex-end;gap:16px;padding:12px 24px 16px;'
            f'border:1px solid {hair("newsprint")};border-top:2px solid {tv("color-border-strong-on-newsprint")}">'
            f'<span style="flex:1;{ty("caption")};color:{ink2("newsprint")}">{E(CHART_SOURCE)}</span>'
            f'{lockmark(16, label="Lockmark, 16 px, in a chart footer")}</div>')


def _signoff(W=408, H=264):
    """The bottom-right corner of a 1080 px social card at true size: its right and bottom edges, the lockmark at 96 px
    from the smooth display master (C1, DR-492; the size is DR-211's), 72 px in from each, and two dimension lines that
    measure the margin. The opener crops the corner closer, at 272 by 224 px."""
    M, L = 72, SIGN_OFF["social"]     # widened from 360 by 216 for the 96 px mark (promotion C)
    st = pal("stone")
    cx, cy = W - M - L / 2, H - M - L / 2          # the lockmark's center
    dims = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" aria-hidden="true" class="oai-svg" '
            f'style="position:absolute;left:0;top:0" stroke="{st}" stroke-width="1" fill="none">'
            f'<path d="M{W - M + 6} {cy + 0.5}H{W - 1}M{W - M + 6} {cy - 3.5}v8"/>'
            f'<path d="M{cx + 0.5} {H - M + 6}V{H - 1}M{cx - 3.5} {H - M + 6}h8"/></svg>')
    labels = (f'<span class="oai-tag" style="position:absolute;left:16px;top:14px">Corner of a 1080 px card</span>'
              f'<span class="oai-tag" style="position:absolute;right:8px;top:{cy - 26:.0f}px">72 px</span>'
              f'<span class="oai-tag" style="position:absolute;right:{M + L / 2 + 8:.0f}px;bottom:28px">72 px</span>')
    return (f'<div class="oai-s-newsprint" style="position:relative;width:{W}px;height:{H}px;border-right:1px solid {ink("newsprint")};'
            f'border-bottom:1px solid {ink("newsprint")};overflow:hidden">{dims}{labels}'
            f'<span style="position:absolute;right:{M}px;bottom:{M}px;line-height:0">{sign_off("social", label="Lockmark, 96 px, the sign-off on a social card")}</span></div>')


@spec
def s_08_2_correct():
    body = ('<div class="oai-pl8">'
            + _place("Masthead", "L3 on screens from 48em, 768 px at the default text size; the lockmark at 48 px", _masthead())
            + _place("Page header", "24 px, beside the section label on a report page", _page_header(), "The section title is invented.")
            + _place("Footer", "24 px beside the tagline; 16 px beside the source line in a chart's footer",
                     f'<div class="oai-stack" style="gap:12px">{_footer()}{_chart_foot()}</div>')
            + _place("Sign-off", "96 px at the bottom right of a social card; 48 px on a cover or poster", _signoff())
            + '</div>')
    alt = ("The lockmark's four places at true size, one under another. Masthead: a 768 pixel Newsprint bar with the wordmark "
           "and the lockmark at 48 pixels at left and four navigation words at right. Page header: a white report header with the lockmark "
           "at 24 pixels beside the section label 03 Who writes the budget and the page number 7; the section title is "
           "Illustrative. Footer: a Charcoal footer with the lockmark at 24 pixels beside the tagline, A country that answers "
           "to its people., and a chart's footer with its source line and the lockmark at 16 pixels at right. Sign-off: the "
           "bottom-right corner of a 1080 pixel social card with the lockmark at 96 pixels inside its 72 pixel margin.")
    return rec("s-08-2-correct", "08.2", 802, alt, body, css=PLACE_CSS, fit_switch=True,
               notes="DR-110 and DR-131. Footer place: the lockmark, 12 px, then the tagline, at the footer's left edge, as the "
                     "letterhead proof draws it too (CA-S10). Masthead: L3's masthead master, the 24 px wordmark master with the "
                     "lockmark at 48 px from its 48 px master, in a 768 px bar (Rule 03.6's breakpoint). Page header and footer: the "
                     "24 px master on whole pixels. Chart footer: the 16 px master beside chapter 02's jobs chart source line, word "
                     "for word. Sign-off: 96 px, as a social card signs off (DR-211), since December 29, 2026 from the smooth display "
                     "master (C1, DR-492), where it drew the 48 px master at twice its size; 72 px from the card's right and "
                     "bottom edges (D2-295's card margin), in a corner of 408 by 264 px. The places and their labels stand 16 px "
                     "in from the frame (CD-N9), so the plate is 802 px wide. Type takes sizes common to both columns of the "
                     "scale (13 to 17 px). A plate keeps one drawing of each place, chosen as for a 1x screen: L3's masthead "
                     "master, lockups/20261229_L3-Horizontal-Master.svg since December 29, 2026, which carries the 24 px "
                     "wordmark redrawn on whole pixels (C2, DR-493) and the 48 px lockmark master; the 24 px master in the page "
                     "header and footer; the 16 px master, unchanged, in the chart footer.")


@spec
def s_08_2_failure():
    items = ["Read the agenda a week ahead", "Sign up with the clerk to speak", "Bring two printed copies of your comment"]
    li = "".join(f'<li style="display:flex;gap:12px;align-items:center;margin:10px 0"><span class="oai-red" data-red="signature" data-failure="true">{lockmark(16, decorative=True)}</span><span>{E(t)}</span></li>' for t in items)
    flyer = (f'<div class="oai-s-newsprint" style="width:{PHONE}px;padding:20px;border:1px solid {hair("newsprint")}">'
             f'{head_label()}<p style="{ty("h3")}">How to speak at a council meeting</p>'
             f'<ul style="list-style:none;padding:0;margin:12px 0 0;{ty("body")}">{li}</ul></div>')
    body = f'<div style="width:{PHONE}px">{dnp()}{flyer}</div>'
    alt = ("Failure case: do not publish. A flyer, How to speak at a council meeting, whose three list items each start with a "
           "16 pixel lockmark used as a bullet. Illustrative.")
    return rec("s-08-2-failure", "08.2", PHONE, alt, body, illustrative=True,
               notes="The flyer could pass for our work, so it carries the Charcoal failure band (D2-308; CD-N5, CA-S6).")


# ------------------------------------------------------------------------------------------- the opener
# Gate 2's fix pass (CD-S1, the creative director's list: "08 the lockmark in its four places"). Rule 08.2's four places,
# each cropped to the part that holds the lockmark, at true size and as that plate draws them: the masthead's left end
# with L3, a page header and a footer at 330 px and the content's width, and the corner of a social card. Each crop fits
# a phone's column, so the four stand two to a row from 48em and one under another on a phone.
# Every box takes a whole-pixel size (a 24 px head over each crop, fixed crop widths), so each master lands on whole
# pixels wherever the plate's stage does.
OPENER_CSS = (".oai-op8{display:flex;flex-wrap:wrap;gap:24px 32px;align-items:flex-start}"
              ".oai-op8>div{max-width:100%}.oai-op8 .oai-op8-crop{max-width:100%;overflow:hidden}"
              ".oai-op8 .oai-pl8-h{display:flex;align-items:center;gap:10px;height:24px;margin:0 0 8px;white-space:nowrap}"
              ".oai-op8 .oai-pl8-n{font:var(--oa-type-label);letter-spacing:var(--oa-type-label-letter-spacing);text-transform:uppercase}")


@spec
def s_08_opener():
    mast = (f'<div class="oai-s-newsprint" style="width:330px;height:80px;display:flex;align-items:center;padding:0 0 0 32px;'
            f'border:1px solid {hair("newsprint")};border-right:0">'
            f'{l3_small(24, label="Oath & Action, L3: the wordmark with the lockmark at 48 px")}</div>')
    def place(name, where, inner, invented=False):
        # the plate's stage insets the opener 24 px (16 px on a phone, where 326 px remain): a crop wider than the
        # column loses only its right edge
        return (f'<div><p class="oai-pl8-h"><span class="oai-pl8-n">{E(name)}</span><span class="oai-tag">{E(where)}</span>'
                f'{illus() if invented else ""}</p><div class="oai-op8-crop">{inner}</div></div>')
    body = ('<div class="oai-op8">'
            + place("Masthead", "L3, the lockmark at 48 px", mast)
            + place("Page header", "24 px", _page_header(330), invented=True)
            + place("Footer", "24 px beside the tagline", _footer("346px"))
            + place("Sign-off", "96 px on a social card", _signoff(272, 224))
            + '</div>')
    alt = ("The lockmark in its four places at true size, each a crop. Masthead: the left end of a Newsprint bar with L3, the "
           "wordmark and the lockmark at 48 pixels. Page header: a white header with the lockmark at 24 pixels beside the "
           "section label 03 Who writes the budget and the page number 7, Illustrative. Footer: a "
           "Charcoal footer with the lockmark at 24 pixels beside the tagline, A country that answers to its people. "
           "Sign-off: the bottom-right corner of a 1080 pixel social card with the lockmark at 96 pixels, 72 pixels from "
           "its right and bottom edges.")
    return rec("s-08-opener", None, None, alt, body, css=OPENER_CSS,
               notes="Gate 2's fix pass, CD-S1: chapter 08's opener, a light version of Rule 08.2's plate (s-08-2-correct) "
                     "from the same place functions and masters: L3's masthead master, the 24 px master in the page header and "
                     "footer, and the smooth display master at 96 px in the sign-off (C1, DR-492). Each crop is 330 px wide or "
                     "less, so the opener fits a phone at true size.")


# ------------------------------------------------------------------------------------------- 08.3
# Round 2 (DR-151): invented state bills renumbered from H.99001 and S.99002 up and labeled Illustrative. Board 6's S.0876
# is chapter 11's S.99002, School bus contracts, at step 4 of 6 (apply_systems_ch11.py, LIST_BILLS).
BILL = ("Bill S.99002", "School bus contracts")
BILL_STATES = ["done", "done", "done", "now", "notyet", "notyet"]
BILL_WORDS = ("Step 4 of 6: First chamber.", "The committee sent it on, and the Senate votes next.")


def _bill_card(mark_html, gap=12):
    return (f'<div class="oai-s-newsprint" style="width:{PHONE}px;padding:16px 15px 18px;border:1px solid {hair("newsprint")}">'
            f'{head_label()}<p style="{ty("body")};margin:0 0 {gap}px"><b>{E(BILL[0])}</b>, {E(BILL[1])}</p>{mark_html}'
            f'<p style="{ty("body-small")};margin-top:10px"><b>{E(BILL_WORDS[0])}</b> {E(BILL_WORDS[1])}</p></div>')


@spec
def s_08_3_correct():
    body = f'<div>{_bill_card(steps(BILL_STATES, 328, 26, flush=True, tag=True))}</div>'
    # Apply 1 (FE13-07, part 2; the accessibility lead's R6): each step's state in chapter 11's own state words, never its
    # shape. The editor's sentence
    alt = ("A bill in a tracker list at true size on a 358 pixel phone column: Bill S.99002, School bus contracts, with six "
           "numbered steps on a line. Steps 1 to 3 done; step 4, First chamber, now; steps 5 and 6 not yet. Under them: "
           "Step 4 of 6: First chamber. The committee sent it on, and the "
           "Senate votes next. No lockmark sits in the row. Illustrative.")
    return rec("s-08-3-correct", "08.3", PHONE, alt, body, illustrative=True,
               notes="Chapter 11 owns these marks (DR-108, DR-109, D2-324). Drawn as chapter 11's 360 px list draws S.99002 in "
                     "s-11-5-correct: 328 px wide, 26 px circles 60 px apart from edge to edge, Inter 13 px numbers, each mark in a "
                     "group with its status id and data-icon-family status (D2-517), colored with tokens. The bill is invented and "
                     "labeled Illustrative, numbered from S.99002 up (DR-151); it was Board 6's S.0876. If chapter 11 changes the "
                     "marks again, this plate follows them.")


@spec
def s_08_3_failure():
    g = sgrid(40, nodes=progress(4), decorative=True)
    body = f'<div style="width:{PHONE}px">{dnp()}{_bill_card(g)}</div>'
    alt = ("Failure case: do not publish. The same bill, S.99002, School bus contracts, drawn on the lockmark's nine nodes at 40 "
           "pixels with four nodes filled to show progress, beside the same words, Step 4 of 6: First chamber. Nine nodes cannot "
           "count six steps, and the mark that signs our pages changes from bill to bill. Illustrative.")
    return rec("s-08-3-failure", "08.3", PHONE, alt, body, illustrative=True,
               notes="One retired use (DR-110): tracker progress on the grid, drawn as the stage A Rule 08.5 drew it (40 px lattice on "
                     "whole pixels, filled 7 px discs for done, 3 px Stone nodes ahead), under the Charcoal failure band (D2-308).")
