"""Chapter 12 Graphic devices and patterns: the identity designer's Rules 12.1 to 12.4 (stage B round 2, November 10,
2026), under work/handoffs/phase-2/20261110_Stage-B-Round-2-Brief.md, "Chapter 12", identity designer.

  12.1  dividers: the Stone hairline, with the hinge divider indexed from Rule 04.4, and an index of every device
  12.2  watermarks: ampersand B from its display master at the token opacities 0.08 and 0.10, in an open margin
  12.3  L8, the monogram, as a small signature: opaque, for small headers and video corners
  12.4  open areas: leave them plain, or sign them with the large crop of B or a watermark. DR-216 (stage C round 2,
        November 11, 2026) retired the hinge arcs this rule set from stage B round 2, as round 3 had retired the hinge
        rules (CA-S11); the arcs survive only in its failure plate

The chapter file is shared (D2-829, D2-830): the systems designer's stage_b_ch12_systems_build.py writes Rules 12.5 to
12.9. write_chapter() replaces only Rules 12.1 to 12.4 and this maker's extras, keeps every other rule, extra and the
opener, and adds one sentence to the intro for Rules 12.1 to 12.4. Specimens are named by device (D2-829):
s-12-divider-*, s-12-index, s-12-watermark-*, s-12-signature-*, s-12-pattern-*, in manifest-identity.json. Rule 12.4's
plates keep the ids s-12-pattern-* after DR-216, though the correct one now shows the crop of B.

Run through the identity build: python3 -I work/build/scripts/phase-2/promotion_identity.py specimens
"""
import json
import re

from stage_a_identity_lib import (E, ROOT, ID_DIR, AMP, L8, fragment, svg_file, mark, illus, head_label, dnp, ty, tv, ink, ink2,
                                  hair, pal, steps, CHAP_DIR)
import stage_a_identity_lib as LIB
from stage_a_identity_s03 import rec as _rec
from stage_a_identity_s04 import divider

S = []
CH = "12"
MINE = ("12.1", "12.2", "12.3", "12.4")
DEVICES = ("divider", "index", "watermark", "signature", "pattern")
PREFIXES = tuple(f"s-12-{d}" for d in DEVICES)
W = 600                                                    # every plate fits a chapter column (D2-424)
PHONE_W = 360                                              # a plate that is one phone-size piece fits a 360 px screen (CA-S5)
# Apply 3 (B29, FE2-03; the design director's Spec 16): the watermark keeps its beak. Until now the page's right edge
# cut B at 50 of its 93.29 units, left of the arm (64.71 to 84.14), so the beak fell outside (round 3, CD-S10, CA-S10).
# Now the right edge stands at 91 units and cuts no ink, B's top stands 185 px down the page and the page's foot takes
# the tail and the foot of the bowl, as Rule 04.8 sets a crop. B is 240 px tall, two thirds of the page, since a B that
# keeps its beak needs 84 of its 93 units inside the open margin. The failure plate draws the same B at the top left,
# behind the words, from a top of its own.
WM_CUT, WM_TOP, WM_H, PAGE_H = 91.0, 185, 240, 360
WM_TOP_BEHIND = 20
B_W, B_H = 93.29, 102.69


def spec(fn):
    S.append(fn)
    return fn


def rec(*a, **k):
    k.setdefault("chapter", CH)
    return _rec(*a, **k)


def hl(surface):
    return tv(f"color-border-hairline-on-{surface}")


# ============================================================================================ 12.1 dividers
def section(head, text, surface="newsprint"):
    return (f'<p style="{ty("h4")};margin:0 0 8px;color:{ink(surface)}">{E(head)}</p>'
            f'<p style="{ty("body")};margin:0;color:{ink(surface)};max-width:34em">{E(text)}</p>')


def rule_line(surface="newsprint", dashed=False):
    style = f"border-top:1px {'dashed' if dashed else 'solid'} {hl(surface)};margin:24px 0"
    return f'<div aria-hidden="true" style="{style}"></div>'


ARTICLE = [("Who writes the budget", "The town manager drafts it each winter from the requests every department sends in."),
           ("Who changes it", "The finance committee holds two public hearings, then sends its changes to the town council."),
           ("What you can do", "Speak at the second hearing, or send written comments to the committee clerk by March 3.")]


def article(dashed=False):
    a, b, c = ARTICLE
    return (f'<div class="oai-s-newsprint" style="padding:24px;border:1px solid {hair("newsprint")}">{head_label()}'
            f'{section(*a)}{rule_line(dashed=dashed)}{section(*b)}{divider() if not dashed else rule_line(dashed=True)}{section(*c)}</div>')


@spec
def s_12_divider_correct():
    sw = "".join(f'<div class="oai-cell" style="flex:1 1 120px;align-items:stretch"><div class="oai-s-{s}" style="height:56px;display:flex;align-items:center;'
                 f'padding:0 12px"><div aria-hidden="true" style="flex:1;border-top:1px solid {hl(s)}"></div></div>'
                 f'<span class="oai-tag">{E(n)}</span></div>'
                 for s, n in (("newsprint", "Newsprint, Stone"), ("white", "White, Stone"), ("charcoal", "Charcoal, Stone"),
                              ("prussian", "Prussian, White")))
    body = f'<div class="oai-pad">{article()}<div class="oai-row" style="gap:12px;margin-top:20px;flex-wrap:nowrap">{sw}</div></div>'
    alt = ("An Illustrative article on a town budget at true size, in three sections: Who writes the budget, then a 1 pixel "
           "Stone hairline, Who changes it, then the hinge divider, a line broken by a small Charcoal ampersand, and What you "
           "can do. Below, the hairline on Newsprint, White and Charcoal in Stone, and on Prussian in White.")
    return rec("s-12-divider-correct", "12.1", W, alt, body, illustrative=True,
               notes="The hairline is a 1 px top border in oa.color.border.hairline on each surface (Stone; White on Prussian), "
                     "with 24 px (oa.space.300) above and below. The hinge divider is chapter 04's, drawn by "
                     "stage_a_identity_s04.divider (Rule 04.4, DR-96). The article is invented. From our fifth edition's "
                     "Stone hairline dividers and its standard Hairlines, not boxes.")


@spec
def s_12_divider_failure():
    body = f'<div class="oai-pad">{dnp()}<div style="margin-top:12px">{article(dashed=True)}</div></div>'
    alt = ("Failure case: do not publish. The same Illustrative article with dashed lines between its sections, and no "
           "hinge divider before What you can do.")
    return rec("s-12-divider-failure", "12.1", W, alt, body, illustrative=True,
               notes="D1-21: no brand graphic uses a dotted or dashed line, since the atlas's key gives them to evidence grades. "
                     "Failure band per D2-308.")


INDEX = [("Stone hairline", "Separates sections and modules", "12.1"),
         ("Hinge divider", "Marks the turn from how a decision is made to what a reader can do", "04.4"),
         ("Hinge diagram", "Shows our idea whole: understand, then improve", "04.5"),
         ("End mark", "Closes an article", "04.6"),
         ("Large crop of B", "Frames a cover", "04.8"),
         ("Lockmark", "Signs four fixed places", "08.2"),
         ("Watermark", "Signs an open margin", "12.2"),
         ("L8, the monogram", "Signs a small header or a video corner", "12.3"),
         ("Intervention marker", "Shows where a reform acts", "12.5"),
         ("Chart key", "Names what a chart's labels cannot carry", "12.6"),
         ("Locator", "Shows where a view sits in the whole", "12.7"),
         ("Layer diagram", "Stacks the atlas's three layers", "12.8"),
         ("Owner frame", "Names who owns each step of a process", "12.9")]


@spec
def s_12_index():
    rows = "".join(f'<tr><th scope="row">{E(d)}</th><td data-k="Job">{E(j)}</td><td data-k="Rule" style="white-space:nowrap">'
                   f'<a href="#rule-{r.replace(".", "-")}">Rule {r}</a></td></tr>' for d, j, r in INDEX)
    table = ('<table class="stack"><thead><tr><th scope="col">Device</th><th scope="col">Its job</th><th scope="col">Rule</th>'
             f'</tr></thead><tbody>{rows}</tbody></table>')
    body = f'<div class="oai-panel oai-s-newsprint">{table}</div>'
    alt = "Every graphic device in this guide, the job it does and the rule that sets it."
    return rec("s-12-index", "12.1", None, alt, body, readable=True,
               notes="The device index the architecture map asks for (the hinge divider is listed here and set in Rule 04.4). "
                     "readable: the table and its links reach assistive technology. Rules 12.5 to 12.9 are the systems "
                     "designer's (D2-829).")


# ============================================================================================ 12.2 watermarks
def watermark_b(height, surface):
    """Ampersand B from its display master as a watermark: Charcoal at the light token's opacity on Newsprint and White,
    Newsprint at the dark token's on Charcoal and Prussian. Decorative."""
    light = surface in ("newsprint", "white")
    color = pal("charcoal") if light else pal("newsprint")
    op = tv("opacity-watermark-on-light" if light else "opacity-watermark-on-dark")
    return svg_file(ID_DIR / AMP["display"], h=height, decorative=True, style=f"color:{color};opacity:{op}")


def _page(surface, eyebrow, title, text, wm, behind=False, h=PAGE_H):
    """A page at true size: the text column at left, the watermark in the open margin at right, sunk through the
    page's foot with its beak inside (Apply 3, B29), or behind the text when behind=True (the failure)."""
    # behind the text for the failure, the same B at the same height, whole but for 24 px at the left, so its only
    # fault is where it stands
    pos = f"left:-24px;top:{WM_TOP_BEHIND}px" if behind else f"right:{-(B_W - WM_CUT) * WM_H / B_H:.1f}px;top:{WM_TOP}px"
    return (f'<div class="oai-s-{surface}" style="position:relative;width:552px;height:{h}px;overflow:hidden;'
            f'border:1px solid {hair(surface)}">'
            f'<div aria-hidden="true" style="position:absolute;{pos};line-height:0">{wm}</div>'
            f'<div style="position:relative;padding:40px;width:{"440px" if behind else "330px"}">'
            f'<p style="{ty("label")};color:{ink2(surface)};margin:0 0 12px">{E(eyebrow)}</p>'
            f'<p style="{ty("h3")};color:{ink(surface)};margin:0 0 12px">{E(title)}</p>'
            f'<p style="{ty("body")};color:{ink(surface)};margin:0">{E(text)}</p></div></div>')


# Apply 3b (the editor's row J31; T1, DR-501): the mock page's heading asks its own paragraph's question, where it
# read as Research brief 01's old title, "The decision behind the service."
BRIEF = ("Research brief", "Who wrote the contract?",
         "Every five years the town puts its trash pickup out to bid. This brief traces who wrote the last contract, who "
         "voted on it and what the record shows.")
OPENER = ("Track", "Follow the decision and keep its record within reach.",
          "Every vote, hearing and filing on the bills we follow, dated and linked to its source.")


@spec
def s_12_watermark_correct():
    body = (f'<div class="oai-pad">{head_label()}<div class="oai-stack" style="gap:16px">'
            f'<div class="oai-cell">{_page("newsprint", *BRIEF, watermark_b(WM_H, "newsprint"))}'
            f'<span class="oai-tag">A report page on Newsprint: Charcoal at 8 percent</span></div>'
            f'<div class="oai-cell">{_page("charcoal", *OPENER, watermark_b(WM_H, "charcoal"))}'
            f'<span class="oai-tag">A section opener on Charcoal: Newsprint at 10 percent</span></div></div></div>')
    alt = ("Two Illustrative pages at true size. A report page on Newsprint headed Research brief, Who wrote the "
           "contract?, with a paragraph at left, and a very large ampersand B in Charcoal at 8 percent in the open right "
           "margin, sunk through the page's foot with its beak whole inside the page. A section opener "
           "on Charcoal headed Track, Follow the decision and keep its record within reach., with the same B in Newsprint at "
           "10 percent in its right margin. Neither watermark sits behind any words.")
    return rec("s-12-watermark-correct", "12.2", W, alt, body, illustrative=True,
               notes=f"B's display master ({AMP['display']}) at {WM_H} px tall, in Charcoal with "
                     "opacity oa.opacity.watermarkOnLight (0.08, 1.17 to 1) and in Newsprint with oa.opacity.watermarkOnDark "
                     "(0.10, 1.24 to 1), the two opacities our fifth edition's quiet signatures used, now tokens (Rule 05.6). "
                     f"Apply 3 (B29; the design director's Spec 16): B's top stands {WM_TOP} px under the page's top, and the "
                     f"page's right edge stands at {WM_CUT:g} of B's 93.29 units and cuts no ink, so the beak, 64.71 to 84.14 "
                     "units, stands whole with its right end 16 px inside the page. The page's foot falls 74.0 units under "
                     "B's top, inside the page's 1 px keyline, and takes the tail and the foot of the bowl: 35.7 percent of "
                     "the ink is outside, counted on a raster of the master's path, and what stays inside is one piece (Rule "
                     "04.8). The report page's heading asks its paragraph's question since December 29, 2026 (T1, DR-501); "
                     "until then it was our fifth edition's watermark mockup's (architecture map, V5 03). The opener's line is Track's job line, as chapter 01 and Rule 09.4 print it; "
                     "the paragraphs are invented.")


@spec
def s_12_watermark_failure():
    body = (f'<div class="oai-pad">{dnp()}<div style="margin-top:12px">{head_label()}'
            f'{_page("newsprint", *BRIEF, watermark_b(WM_H, "newsprint"), behind=True)}</div></div>')
    alt = ("Failure case: do not publish. The Illustrative report page with the large Charcoal B at 8 percent moved behind "
           "its heading and paragraph, so its edges cross the letters.")
    return rec("s-12-watermark-failure", "12.2", W, alt, body, illustrative=True,
               notes="Our fifth edition's rule: a watermark belongs in an open margin, never behind text. The correct plate's "
                     f"B, {WM_H} px tall, at the top left behind the words, with its beak inside, so its one fault is where it "
                     "stands (Apply 3, the design director's Spec 16). Failure band per D2-308.")


# ============================================================================================ 12.3 the compact signature
def running_head(l8):
    return (f'<div class="oai-s-white" style="width:552px;display:flex;align-items:center;gap:16px;padding:16px 24px;'
            f'border:1px solid {hair("white")};border-bottom:1px solid {hl("white")}">{l8}'
            f'<span style="{ty("caption")};color:{ink2("white")}">Report 3 · How state committees record their votes</span>'
            f'<span class="oai-num" style="margin-left:auto;{ty("caption")};color:{ink2("white")}">7</span></div>')


def video_frame(sig, corner=False):
    """A still from an explainer video, 480 by 270 px, on Charcoal: a bill's six steps with the step in words, and the
    signature in the top right corner, 24 px in from each edge.

    corner=True (ED14d-1, D4-1014): the cell is the top right quarter of a 1,920 by 1,080 px frame at half size. L8 at
    96 px wide in the frame, as chapter 23's frames draw it (A38), is drawn 48 px wide, 12 px in and from y 9 (24 px and
    y 18 in the frame, DR-382), so it ends at y 26.3, above the dashed line at y 27 and x 432 that marks the
    graphics-safe area's top and right edges (54 px down and 96 px in, EBU R 95, Rule 23.11)."""
    trk = steps(["done", "done", "done", "now", "notyet", "notyet"], 328, 26, surface="charcoal", flush=True, tag=True)
    pos = "right:12px;top:9px" if corner else "right:24px;top:24px"
    safe = (f'<span aria-hidden="true" style="position:absolute;left:0;top:27px;width:433px;bottom:0;box-sizing:border-box;'
            f'border-top:1px dashed {ink2("charcoal")};border-right:1px dashed {ink2("charcoal")}"></span>') if corner else ""
    return (f'<div class="oai-s-charcoal" style="position:relative;width:480px;height:270px;display:flex;flex-direction:column;'
            f'justify-content:center;align-items:center;gap:16px">{trk}'
            f'<p style="{ty("body", size=17)};color:{ink("charcoal")};margin:0"><b>Step 4 of 6: First chamber.</b></p>'
            f'{safe}<span style="position:absolute;{pos};line-height:0">{sig}</span></div>')


@spec
def s_12_signature_correct():
    l8w = mark(L8["today"], w=48, surface="white", label="Oath & Action, L8 monogram")
    l8c = mark(L8["today"], w=48, surface="charcoal", decorative=True)
    body = (f'<div class="oai-pad">{head_label()}<div class="oai-stack" style="gap:20px">'
            f'<div class="oai-cell">{running_head(l8w)}<span class="oai-tag">A report’s running head on White: L8 at 48 px wide, opaque</span></div>'
            # ED14d-1 (D4-1014): the drawing now shows a frame's corner at half size, so the tag says so
            f'<div class="oai-cell">{video_frame(l8c, corner=True)}<span class="oai-tag">The top right quarter of a 1,920 by 1,080 px frame from an explainer video, at half size: L8 at 96 px wide, 24 px in from the right edge and from y 18, above the dashed line where the graphics-safe area starts</span></div>'
            '</div></div>')
    # ED14d-1 (D4-1014): the alt follows the drawing (the video still's corner at half size); the editor's turn names
    # the right edge for both of its measures from that side, as Rule 23.11's Signature row does
    # Apply 1 (FE13-07, part 2; the accessibility lead's R6): each step's state in chapter 11's own state words, as
    # video_frame() draws them. The editor's words
    alt = ("Two Illustrative pieces. At true size, a report's running head on White: the L8 monogram, O & A with a red "
           "ampersand, 48 pixels wide and opaque, then Report 3, How state committees record their votes, and the page "
           "number 7. Then the top right quarter of a still from an explainer video, a 1,920 by 1,080 pixel frame on "
           "Charcoal shown at half size: a bill's six numbered steps, steps 1 to 3 done, step 4 now and steps 5 and 6 "
           "not yet, the words Step 4 of 6: First "
           "chamber, a dashed line where the graphics-safe area starts, 54 pixels from the top and 96 from the right edge, "
           "and above that line L8 in Newsprint with its red ampersand, 96 pixels wide, 24 pixels in from the right edge "
           "and 18 from the top.")
    return rec("s-12-signature-correct", "12.3", W, alt, body, illustrative=True,
               notes=f"L8 ({L8['today']}) at its 48 px minimum (Rule 03.4), in Rule 03.5's colors: "
                     "Charcoal with signature red on White, Newsprint with signature red on Charcoal. Our fifth edition's quiet "
                     "signatures sent small headers and video corners to an opaque compact signature; L8 is the one monogram "
                     "(D2-193). The steps are chapter 11's at 360 px (S.99002's states), on Charcoal. The report title is "
                     "chapter 01's invented Report example. The video still is the top right quarter of a 1,920 by 1,080 px "
                     "frame at half size: L8 at 96 px wide, as chapter 23's frames draw it (A38), 24 px in from the right edge "
                     "and from y 18, "
                     "above the graphics-safe area's dashed edge at y 54 and x 1,824 (DR-382, D4-1014).")


@spec
def s_12_signature_failure():
    faint = svg_file(ID_DIR / L8["today"], w=48, decorative=True,
                     style=f"color:{pal('newsprint')};--amp:{pal('newsprint')};opacity:{tv('opacity-watermark-on-dark')}")
    body = f'<div class="oai-pad">{dnp()}<div style="margin-top:12px">{head_label()}{video_frame(faint)}</div></div>'
    alt = ("Failure case: do not publish. The same Illustrative video still with L8 in the corner at 10 percent opacity, "
           "as a watermark would be, so the mark almost vanishes.")
    return rec("s-12-signature-failure", "12.3", W, alt, body, illustrative=True,
               notes="A watermark shrunk to a corner: L8 at 48 px in Newsprint at oa.opacity.watermarkOnDark. Failure band per D2-308.")


# ============================================================================================ 12.4 open areas
# DR-216 (Dustin, November 11, 2026): the hinge arcs retire. Rule 12.4 keeps its number and becomes the rule for open
# areas, as the creative director drafted it (work/handoffs/phase-2/20261111_CD-Review-Of-Rule-12-4.md): leave them
# plain, or sign them with the large crop of B (Rule 04.8) or a watermark (Rule 12.2). Its plates are the ones board C
# showed: the Report 3 cover at 360 px signed with the crop of B, and the same cover with the retired arcs under the
# failure band. They keep the ids s-12-pattern-correct and s-12-pattern-failure.
#
# The crop keeps Rule 04.8's proportions as s-04-8-correct sets them: B's display master in the surface's ink, its right
# edge 142/400 of its width past the cover's right edge and its foot 30/440 of its height past the cover's foot. Its
# height on this cover, CROP_B_H, was the largest that kept Rule 04.8's measures at the November place, chosen on a
# render by stage_c_identity_round1.py rule-12-4 (CROP_FIGS, key rule_12_4). At the Apply 3 place it keeps that height,
# and the measure, run again, finds every height to 268 px passes.
CROP_B_H = 232
# Apply 3 (B29, FE2-03; the design director's Spec 16): s-04-8-correct's new proportions, B sunk through the foot with
# its beak inside. Until now 142 / 400 and 30 / 440, the crop off the bottom-right corner.
CROP_RIGHT, CROP_FOOT = 15 / 400, 119 / 440          # s-04-8-correct: 15 of B's 400 px width, 119 of its 440 px height
CROP_FIGS = ROOT / "work/handoffs/phase-2/20261111_Stage-C-Round-1-Identity-Figures.json"
# The retired hinge arcs, kept only to draw Rule 12.4's failure plate: their step, and the open area they filled at the
# cover's foot. Nothing in the guide sets them as a device any longer (DR-216).
STEP, ARCS_H = 16, 220


def crop_figures():
    """The crop's measures at CROP_B_H, from stage_c_identity_round1.py's render. Apply 3 (B29): the measure was run
    again at the new proportions on December 15, 2026. B keeps the 232 px it had (the design director's Spec 16: every
    plate keeps its size), and the figures must be the new place's and must pass at that height; the largest height that
    passes there is the measure's own figure, printed in the notes."""
    f = json.loads(CROP_FIGS.read_text())["rule_12_4"]
    p = f["proportions"]
    assert (abs(p["right_past_edge_share_of_width"] - CROP_RIGHT) < 1e-4 and abs(p["foot_past_edge_share_of_height"] - CROP_FOOT) < 1e-4), \
        f"{CROP_FIGS.name} holds the crop's figures at other proportions; run stage_c_identity_round1.py's rule_12_4 again"
    assert f["by_height"][str(CROP_B_H)]["passes"], f"the crop at {CROP_B_H} px does not keep Rule 04.8's measures"
    return dict(f["by_height"][str(CROP_B_H)], largest=f["largest_that_passes"])


def crop_b(b_h=None):
    """The large crop of B for the 360 px cover, at Rule 04.8's proportions, in the surface's ink, behind the words."""
    b_h = b_h or CROP_B_H
    vb = [float(v) for v in re.search(r'viewBox="([^"]+)"', (ID_DIR / AMP["display"]).read_text()).group(1).split()]
    b_w = b_h * vb[2] / vb[3]
    return (f'<span aria-hidden="true" style="position:absolute;right:{-CROP_RIGHT * b_w:.2f}px;bottom:{-CROP_FOOT * b_h:.2f}px;'
            f'line-height:0">{mark(AMP["display"], h=b_h, mode="ink", decorative=True)}</span>')


def retired_arcs():
    """The hinge arcs as Rule 12.4 set them until DR-216, for its failure plate only: circles from the cover's bottom
    right corner at 2, 3, 4 and more steps of STEP px, 1 px in the hairline color, ending inside a quarter circle as wide
    as the 220 px area at the foot, so 12 arcs in all."""
    w, h = PHONE_W, ARCS_H
    circles = "".join(f'<circle cx="{w}" cy="{h}" r="{k * STEP}"/>' for k in range(2, int((min(w, h) - 1) / STEP) + 1))
    return (f'<div aria-hidden="true" style="position:absolute;left:0;bottom:0;line-height:0">'
            f'<svg width="{w}" height="{h}" viewBox="0 0 {w} {h}" aria-hidden="true" focusable="false" class="oai-svg" '
            f'style="display:block;overflow:hidden" fill="none" stroke="{hl("newsprint")}" stroke-width="1">{circles}</svg></div>')


def cover(sign):
    """A report's first screen at true size, 360 by 466 px, on Newsprint, the whole plate: the Illustrative label at its
    head, the kicker, title and paragraph at top left, and sign, a layer hidden from assistive technology, in the open
    lower right."""
    return (f'<div class="oai-s-newsprint" style="position:relative;width:{PHONE_W}px;height:466px;overflow:hidden">{sign}'
            f'<div style="position:relative;padding:32px 32px 0">{head_label()}'
            f'<p style="{ty("label")};color:{ink2("newsprint")};margin:0 0 10px">Report 3</p>'
            f'<p style="{ty("h3")};color:{ink("newsprint")};margin:0 0 12px">How state committees record their votes</p>'
            f'<p class="p12-par" style="{ty("body")};color:{ink("newsprint")};margin:0">We read every committee rule in the fifty '
            f'states and checked which ones post a vote within two days.</p></div></div>')


def cover_signed(b_h=None):
    """The Report 3 cover signed with the large crop of B; b_h tries another height of B (stage_c_identity_round1.py)."""
    return cover(crop_b(b_h))


@spec
def s_12_pattern_correct():
    f = crop_figures()
    alt = ("An Illustrative report cover at true size on Newsprint, 360 by 466 pixels, with the kicker Report 3, the title How "
           "state committees record their votes and a short paragraph at the top. A large Charcoal ampersand B stands at the "
           "bottom right, sunk through the cover's foot, with its beak whole inside the right edge. What stays inside reads as "
           "one letter, clear of the words.")
    return rec("s-12-pattern-correct", "12.4", PHONE_W, alt, cover_signed(), illustrative=True,
               notes=f"DR-216: the large crop of B (Rule 04.8) signs the cover's open corner. B's display master "
                     f"({AMP['display']}) at {CROP_B_H} px tall in the surface's ink, oa.color.text.primary.onNewsprint, at "
                     f"s-04-8-correct's proportions: {CROP_RIGHT * 100:.1f} percent of its width past the right edge and "
                     f"{CROP_FOOT * 100:.1f} percent of its height past the foot. Measured on a 1x Chromium render "
                     f"({CROP_FIGS.name}, key rule_12_4): {f['ink_outside_share'] * 100:.1f} percent of B's ink falls outside "
                     f"the cover, within Rule 04.8's 25 to 40 percent; what stays inside is one piece; B's ink stands "
                     f"{f['clearance_px']:g} px from the words, over the body text's {f['body_line_height_px']:g} px line "
                     f"height. Apply 3 (B29; the design director's Spec 16): the right edge stands at 89.8 of B's 93.29 units "
                     f"and cuts no ink, so the beak stands whole, its right end 12.8 px inside the edge, and the foot falls "
                     f"74.9 units under B's top. On a raster of the master's path the crop stays one piece with its beak "
                     f"whole at every offset within 4 px. B keeps the {CROP_B_H} px it had; the measure, run again on "
                     f"December 15, 2026, finds every height to {f['largest']} px keeps all three with 2 px to spare. The "
                     f"cover is a report's first screen, with type at the phone floor (D2-254); its words are invented.")


@spec
def s_12_pattern_failure():
    alt = ("Failure case: do not publish. The same Illustrative report cover without B. Twelve thin Stone arcs spread from "
           "its bottom right corner across the open lower part, and no mark of ours signs the cover.")
    return rec("s-12-pattern-failure", "12.4", PHONE_W, alt, f'{dnp()}{cover(retired_arcs())}', illustrative=True,
               notes=f"The hinge arcs as Rule 12.4 set them until DR-216 retired them: circles from the bottom right corner at "
                     f"radii 32 to {(int((min(PHONE_W, ARCS_H) - 1) / STEP)) * STEP} px in {STEP} px steps, 1 px in "
                     f"oa.color.border.hairline (Stone), in a {PHONE_W} by {ARCS_H} px area at the cover's foot. The band runs "
                     f"the plate's width, as chapter 11's 360 px plates set it, and the Illustrative label opens the cover "
                     f"under it (CD-S11). Failure band per D2-308.")


# ============================================================================================ the chapter's rules
A = "work/build/assets/identity/"
APPROVED = "Design judgment, approved by our founder and editor in November 2026"


DEVICE_OF = {"12.1": "divider", "12.2": "watermark", "12.3": "signature", "12.4": "pattern"}


def rules():
    """Rules 12.1 to 12.4, their specimens named by device (D2-829)."""
    out = _rules()
    for r in out:
        for k in ("correct", "failure", "corrective"):
            if r.get(k):
                r[k]["specimen"] = f"s-12-{DEVICE_OF[r['id']]}-{k}"
    return out


def _rules():
    from stage_a_identity_chapters import R, S as SP_, DJ
    return [
        R("12.1", "Divide sections with a Stone hairline.",
          "Between the sections and modules of a page, draw a 1 px hairline in the surface's hairline color: Stone on "
          "Newsprint, White and Charcoal, and White on Prussian. Run it the width of the column it divides, with 24 px above "
          "and below. Where an article turns from how a decision is made to what a reader can do, the hinge divider takes the "
          "hairline's place (Rule 04.4). Draw every divider solid.",
          "A hairline separates two sections without weight, so the words carry the structure and the page stays calm. In "
          "our atlas a dashed line marks a connection graded plausible, so a dashed divider would read as a claim about the "
          "evidence. "
          "A hairline carries no meaning, so it needs no contrast ratio (Rule 05.5).",
          DJ + ", carried from our fifth edition's Stone hairlines",
          "An article on a town budget at true size: a Stone hairline between its first two sections, the hinge divider "
          "before What you can do, and below, the hairline on each of the four surfaces.",
          "The same article divided by dashed lines. The breaks now read as the atlas's mark for a plausible connection, and "
          "the turn to the reader's step loses its divider.",
          tokens=["oa.color.border.hairline.onNewsprint", "oa.color.border.hairline.onPrussian", "oa.border.width.hairline", "oa.space.300"],
          specs=[SP_("Line", "1 px, solid", "oa.border.width.hairline"),
                 SP_("Color", "Stone on Newsprint, White and Charcoal; White on Prussian", "oa.color.border.hairline.onNewsprint"),
                 SP_("Length", "The width of the column it divides"),
                 SP_("Space", "24 px above and below", "oa.space.300"),
                 SP_("The turn to a reader's step", "The hinge divider (Rule 04.4)"),
                 SP_("Never", "Dashed, dotted, doubled, red or shadowed")],
          related=["04", "05", "07"],
          builders="Draw the hairline as a 1 px top border on the section that follows, in the surface's hairline token, so "
                   "it follows the column's width with no image."),
        R("12.2", "Set a watermark in an open margin, at its token opacity.",
          "A watermark is ampersand B, drawn large from its display master and faint: Charcoal at 8 percent on Newsprint and "
          "White, and Newsprint at 10 percent on Charcoal and Prussian. It sits in an open margin of a report page or a dark "
          "section opener, and it may run off the page's edge. It never sits behind words, a figure or a control. It counts "
          "as the view's one ampersand moment (Rule 04.2), so a page with a hinge headline takes no watermark.",
          "At 8 and 10 percent the mark measures 1.17 and 1.24 to 1 against its page, too faint to carry meaning, so it "
          "signs the page and asks nothing of the reader. Kept to an open margin, it never lowers the contrast of anything a "
          "reader needs. These two opacities are the only ones a page may use (Rule 05.6).",
          DJ + ", carried from our fifth edition's quiet signatures; the opacities are tokens",
          "A report page on Newsprint and a section opener on Charcoal at true size, each with B in its open right margin, "
          "sunk through the page's foot with its beak inside.",
          "The report page with the watermark moved behind its heading and paragraph. Its edges cross the letters, and the "
          "words lose the clean ground they need.",
          tokens=["oa.opacity.watermarkOnLight", "oa.opacity.watermarkOnDark"],
          specs=[SP_("Mark", "Ampersand B, from its display master"),
                 SP_("On Newsprint and White", "Charcoal at 0.08, 1.17 to 1", "oa.opacity.watermarkOnLight"),
                 SP_("On Charcoal and Prussian", "Newsprint at 0.10, 1.24 to 1", "oa.opacity.watermarkOnDark"),
                 SP_("Size", "At least half the page's height; it may run off any edge"),
                 # Apply 3 (B29, FE2-03): the beak stays inside, as Rule 04.8 now asks of a crop
                 SP_("Crop", "Where an edge cuts B, it cuts through strokes the eye can follow, with no piece of B left alone "
                             "at the edge and no curve grazing it, and B's beak stays inside the page (Rule 04.8)"),
                 SP_("Place", "An open margin of a report page or a section opener"),
                 SP_("Never", "Behind words, a figure or a control; in red; beside a hinge headline or a crop of B")],
          files=[A + AMP["display"]],
          related=["04", "05", "24"],
          builders="Set the opacity on the mark from its token, and place the mark in its own layer, outside the text "
                   "column and hidden from assistive technology. Move it until every part of B inside the page joins the "
                   "rest of the letter."),
        R("12.3", "Sign a small header or a video's corner with L8 at full strength.",
          "Where a page or a frame has room only for a small mark, such as a report's running head or the corner of a video, "
          "sign it with L8, the monogram, opaque, from its 48 px minimum, in its colors for the surface (Rule 03.5). "
          # DR-382 (board 2, B3): the video sentence board 2 printed
          # Apply 2, B06 (FE7-04; DR-466 changes Rule 12.3 as DR-382 set it): the upright clause. An upright video still
          # carries no corner mark, and its end frame now signs off with the wordmark (Rule 23.12). The main session's
          # ruling of 16:36 UTC: the clause says "the upright end frame", since the wide end frame keeps L8 alone
          "In a landscape video, set it 24 px in from the frame's side and wholly above the graphics-safe area, from y 18 "
          "on a 1,920 by 1,080 px frame. An upright video carries no corner mark, since the app signs it with our avatar "
          "and handle. The upright end frame signs off with the wordmark inside the safe area, and a landscape end frame "
          "keeps L8 alone.",
          "A watermark shrunk to a corner falls under what an eye, or a compressed video, can hold, and it stops signing "
          "anything. At full strength and at its minimum, L8 keeps every letter and the ampersand's two counters (Rule 03.4).",
          DJ + ", from our fifth edition's quiet signatures",
          "A report's running head on White with L8 at 48 px wide, and a still from an explainer video on Charcoal with L8 "
          "in its top right corner.",
          "The video still with L8 at a watermark's 10 percent. In the corner of a moving picture the mark all but vanishes.",
          tokens=["oa.color.identity.signature.onWhite", "oa.color.identity.signature.onCharcoal"],
          specs=[SP_("Mark", "L8, the monogram"),
                 SP_("Size", "From 48 px wide (Rule 03.4)"),
                 SP_("Color", "Rule 03.5: Charcoal with its red ampersand on Newsprint and White, Newsprint with it on "
                              "Charcoal, all White on Prussian"),
                 # DR-382: the "In a video" row in CB-M1's words; D4-1013 (ED14d-2): the row defines the graphics-safe
                 # area, since board 2 printed the sentence word for word
                 SP_("In a video", "Landscape: 24 px in from the side, from y 18 at 1,920 by 1,080 px, wholly above the "
                                   "graphics-safe area, the EBU R 95 box 96 px in from each side and 54 px from the top "
                                   "and foot (Rule 23.11); upright: no corner mark, since the app's avatar and handle sign it, "
                                   "and the wordmark on the upright end frame, inside the safe area (Rule 23.12)"),
                 SP_("Never", "At a watermark's opacity, or as an avatar or a favicon")],
          files=[A + L8["today"], A + "prussian/20261229_L8-Monogram-Master-Prussian-White.svg"],
          related=["03", "23", "24"],
          builders="Export the video's signature as a PNG at twice its size from the L8 master, with its colors written in, "
                   "and keep it in the same corner for the whole video."),
        # DR-216: the creative director's rewrite. The title, rule and Never row are the review's words; the why, the
        # other rows and builders are the identity designer's draft (D2-1408), with the editor in the fix pass.
        R("12.4", "Leave an open area plain, or sign it with the large crop of B or a watermark.",
          "We use no repeating pattern. A cover or a section opener may carry the large crop of B (Rule 04.8), and a "
          "report page or a section opener may carry a watermark in its open margin (Rule 12.2). A social card, and any "
          "view whose ampersand moment is a hinge headline, keeps its open area plain.",
          "Every shape we own already has a rule that a repeat would break: a view carries one ampersand moment (Rule "
          "04.2), the lockmark always appears whole (Rule 08.3), and a row of nodes would read as the numbered steps that "
          "follow a bill (Rule 11.1). A pattern that avoids them has to use common shapes, so a cover that carries one "
          "looks like a stock report template. The crop of B and the watermark sign an open area with the ampersand from "
          "our wordmark.",
          APPROVED,
          "The Report 3 cover at true size, signed with the large crop of B, sunk through its bottom edge at the right "
          "with the beak inside, clear of the words.",
          "Nothing on this cover says Oath & Action, and the arcs take the corner the crop of B would sign.",
          specs=[SP_("Plain", "The first choice for an open area"),
                 SP_("Crop of B", "A cover or a section opener, bottom right, at Rule 04.8's measures"),
                 SP_("Watermark", "A report page or a section opener, in the open margin, at Rule 12.2's measures"),
                 SP_("Kept plain", "A social card, and any view whose ampersand moment is a hinge headline (Rule 04.2)"),
                 SP_("Never", "A repeating pattern of arcs, lines, dots, nodes or ampersands")],
          files=[A + AMP["display"]],
          related=["04", "24"],
          builders="Leave an open area plain by default. Sign it with the crop of B only on a cover or a section opener that "
                   "holds no hinge headline, and check Rule 04.8's measures on the cover at its true size."),
    ]


# Gate 2's fix pass (CD-S1): the device index is chapter 12's opener, under the intro, and leaves its place after Rule
# 12.1, so the page carries it once. The systems designer's build keeps the "opener" key it finds.
EXTRAS = []
CH_OPENER = {"specimen": "s-12-index", "caption": "The devices this guide sets, the job of each and the rule that sets it."}
# Gate 2's fix pass (CD-S1): the device index now opens the chapter and names each device with its rule, so the intro
# says only what Rules 12.1 to 12.4 cover, and the index reaches the first screen.
INTRO_ADD = ("Hairlines, watermarks and the monogram divide and sign a page (Rules 12.1 to 12.3), and Rule 12.4 says when an "
             "open area stays plain.")
# earlier wordings of INTRO_ADD, replaced in place when the shared file still holds one (round 3, ED 4e, CA-S11; DR-216)
OLD_INTRO_ADDS = ("Rules 12.1 to 12.4 cover the devices that divide and sign a page: hairlines, watermarks, the compact "
                  "signature and two patterns drawn from the hinge.",
                  "Rules 12.1 to 12.4 cover the devices that divide and sign a page: hairlines, watermarks, the monogram as "
                  "a small signature and a pattern drawn from the hinge.",
                  "Rules 12.1 to 12.4 cover the devices that divide and sign a page: hairlines, watermarks, the monogram as "
                  "a small signature and the rule for open areas.",
                  "Rules 12.1 to 12.3 cover the devices that divide and sign a page: hairlines, watermarks and the monogram "
                  "as a small signature. Rule 12.4 says when an open area stays plain and what may sign it.")
RELATED_ADD = [{"chapter": "04", "reason": "The hinge divider, the hinge diagram and the large crop of B."},
               {"chapter": "03", "reason": "L8, the monogram, and the colors of every mark."}]


def write_chapter():
    """Replace Rules 12.1 to 12.4 and this maker's extras in the shared chapter file; keep the rest (D2-829, D2-830)."""
    from stage_a_identity_chapters import _smarten
    f = CHAP_DIR / "12-graphic-devices.json"
    ch = json.loads(f.read_text()) if f.exists() else {
        "number": "12", "anchor": "graphic-devices", "title": "Graphic devices and patterns", "part": "Symbols and graphics",
        "instruction": "Add dividers, frames, markers and watermarks only where they help someone read.",
        "intro": ["A graphic device is a mark that helps a reader find their way: a divider between sections, a watermark, a "
                  "marker on the place a reform acts, a key, a locator, a frame around a process. Each one has a job, and "
                  "the page leaves it out where that job is already done."],
        "rules": [], "related_chapters": []}
    mine = _smarten({"rules": rules(), "extras": EXTRAS, "intro": [INTRO_ADD], "rel": RELATED_ADD, "opener": CH_OPENER})
    keep = [r for r in ch.get("rules", []) if r.get("id") not in MINE]
    ch["rules"] = sorted(keep + mine["rules"], key=lambda r: [int(x) for x in str(r["id"]).split(".")])
    ch["extras"] = [x for x in ch.get("extras", []) if not str(x.get("specimen", "")).startswith(PREFIXES)] + mine["extras"]
    ch["opener"] = mine["opener"]
    intro = list(ch.get("intro", []))
    add = mine["intro"][0]
    for old in _smarten(list(OLD_INTRO_ADDS)):
        intro = [para.replace(old, add) for para in intro]
    if add not in " ".join(intro):
        if len(intro) >= 2:
            intro[1] = add + " " + intro[1]
        else:
            intro.append(add)
    ch["intro"] = intro
    rel = [r for r in ch.get("related_chapters", []) if r.get("chapter") not in ("03", "04")]
    ch["related_chapters"] = mine["rel"] + rel
    f.write_text(json.dumps(ch, indent=2, ensure_ascii=False) + "\n")
    return ch


def specimens_used():
    out = []
    for r in rules():
        for k in ("correct", "failure", "corrective"):
            if r.get(k):
                out.append(r[k]["specimen"])
    return out + [x["specimen"] for x in EXTRAS] + [CH_OPENER["specimen"]]
