"""Chapter content for 03 Identity, 04 The Ampersand and the hinge, and 08 The lockmark.

Apply pass, November 7, 2026: S1 replaces L2 (DR-113); today's width is the one in force (DR-115); avatars show B alone
(DR-116); the crop takes the surface's ink (DR-117); B alone ends an article and the badge keeps sizes from 48 px (DR-118);
chapter 08 becomes The lockmark, with four places and no codes (DR-110, D2-325 to D2-327).

Q1 to Q4 pass, November 8, 2026: L6 without its pillar dots (DR-129); the end mark at the text's cap height, with Rule
03.4's exception line and measured figures (DR-130, CD-N8); the lockmark's 48 px master in the masthead and the sign-off,
L3's masthead master and Rule 08.2's feed test (DR-131, CA-S1, CA-S2). Measured figures come from
work/handoffs/phase-2/20261108_Q1-To-Q4-Identity-Figures.json, written by stage_a_identity_q_measure.py.

Promotion, November 10, 2026: the end mark's pixel masters on a 1x screen in 17 and 15 px text (DR-180), the rebuilt 24
and 48 px lockmark masters (DR-181) and L6 centered (DR-182). The end mark's fit figures and the feed test's figures
with the rebuilt master come from work/handoffs/phase-2/20261110_Promotion-Identity-Figures.json (promotion_identity.py).

Stage C, round 0, November 10, 2026: Rule 08.2's feed test gains its version for a dark card (CD-N12, D2-715), with
floors measured on the proofs' card drawn on Charcoal and Prussian; figures from
work/handoffs/phase-2/20261110_Stage-C-Identity-Figures.json, key feed_dark (stage_c_identity_round0.py). Chapter
09 names its opener figure, s-09-opener (D2-1134).

Promotion C, November 11, 2026: the print L3 serves print and every width but the 282 px masthead (DR-210), in Rules
03.2, 03.6 and 08.2; social cards sign off at 96 px, the 48 px master at exactly twice its size, and covers, posters and
the masthead keep 48 px (DR-211), in Rules 03.4, 08.1 and 08.2. Rule 08.2's feed figures, on all four grounds, and the
thumbnail figures come from work/handoffs/phase-2/20261111_Promotion-C-Identity-Figures.json (promotion_c_identity.py).

Apply 3, stage 1, December 15, 2026 (the editor's rows I3 to I23 in work/handoffs/apply-3/): Rule 04.8 with its new title,
first sentence and row "The beak" (B29, FE2-03); Rules 03.4, 03.6 and 04.1's sentences on dense screens and print, chapter
03's introduction and opener caption, Rule 04.7's row "B's position" and Rule 08.2's row "Never a control" (B30: FE2-01,
FE2-08, FE2-10, FE2-16). No master changes in stage 1; the second wordmark drawing and the masters follow Dustin's answer.

Apply 3b, stage 2, December 29, 2026 (DR-492 to DR-502; the editor's rows J1 to J35 in work/handoffs/apply-3/, the
first sitting's set 2 and 20261229_Apply-3b-Editor-Notes.md): the masters approved by name on the identity board are in
use. C1: Rules 08.1 and 08.2 for the lockmark's two weights, each with a pixel master and a smooth master. C2 and C4:
the Files lines, with Rule 03.1's sentence and rows on the small masters. C3: Rule 03.2 lists the files for L4 to L7.
C5: IMPROVE in Rule 04.5. C6: Rule 04.3's keyline by type style, with DR-498's sentence. Option a for the wordmark at
16 to 19 px tall (DR-500) in Rules 03.4, 03.6 and 04.1. T5 (DR-502) in Rules 04.3 and 04.6. Rule 04.7's row says
"weight" (D5-589).

Every word follows chapter 02's writing section (DR-73). Typographic quotes and apostrophes are set by smart() on the
prose fields, so the source stays easy to edit."""
import re

from stage_a_identity_lib import figures, LOCK, L3, L4, L5, L6, L7, L8, S1, WM, AMP, BADGE, HINGE, AMP_END, SIGN_OFF

_END = (figures("endmark") or {}).get("measured_at_8x", {})
_FEED = figures("feed") or {}            # since promotion C, the card with its 96 px sign-off (DR-211), promotion_c_identity.py
_FIT = figures("endmark_fit") or {}      # the end mark's pixel masters (DR-180), promotion_identity.py
_FEED_DARK = figures("feed_dark") or {}  # the feed test on every ground (stage C, CD-N12), since promotion C on the 96 px card
_THUMB = figures("feed_thumbnail") or {}  # the thumbnail path at 48 and 96 px (DR-211), promotion_c_identity.py


def _end(text_px):
    m = _END.get(str(text_px))
    if not m:
        return f"[run stage_a_identity_q_measure.py endmark for {text_px} px]"
    return (f"capitals {m['capitals_px']:.1f} px; B {m['b_px']:.1f} px tall, its top {m['top_over_cap_line_px']:.1f} px over the "
            f"cap line and its tail {m['tail_under_baseline_px']:.1f} px under the baseline")


def _feed():
    """Rule 08.2's test on the proofs' card as the built page draws it, with its 96 px sign-off (DR-211), from
    promotion_c_identity.py's figures."""
    a, b = _FEED.get("at_500"), _FEED.get("at_360")
    if not (a and b and a.get("passes") and b.get("passes")) or _FEED.get("sign_off_px") != SIGN_OFF["social"]:
        return "[run promotion_c_identity.py feed after the build, then build again]"
    return (f"The link-preview card in the identity proofs, on Newsprint, passes with its {SIGN_OFF['social']} px sign-off. At 500 px wide, its "
            f"lockmark keeps {a['dark_nodes_kept']} of 8 nodes and {a['lever_red_px']} red pixels; at 360 px, "
            f"{b['dark_nodes_kept']} of 8 nodes and {b['lever_red_px']} red pixels")


def _thumb():
    """Why a social card signs off at 96 px (DR-211): the thumbnail path, measured on our card at 360 px with the sign-off
    at 48 and at 96 px (promotion_c_identity.py, key feed_thumbnail)."""
    t = _THUMB.get("newsprint", {})
    try:
        r48, r96 = t["48"]["at_360"]["lever_red_px"], t["96"]["at_360"]["lever_red_px"]
    except (KeyError, TypeError):
        return "[run promotion_c_identity.py feed, then build again]"
    return (f"On a social card the sign-off stands at {SIGN_OFF['social']} px. A feed shrinks the card to 500 px wide or less, "
            "and some services then save the small copy as a JPEG that keeps color in blocks of 2 by 2 pixels. On our card at "
            f"360 px, that leaves the lever {_n(r48, 'red pixel')} at 48 px and {_n(r96, 'red pixel')} at {SIGN_OFF['social']} px.")


def _n(k, word):
    return f"no {word}s" if k == 0 else f"{k} {word}" + ("" if k == 1 else "s")


def _feed_dark(part):
    """Rule 08.2's feed test on a dark card (stage C, CD-N12): the floors ("rule") or the proofs' card drawn on White,
    Charcoal and Prussian ("card"). Since promotion C, measured on the card with its 96 px sign-off (DR-211) by
    promotion_c_identity.py feed; stage_c_identity_round0.py's figures, on the 48 px card, stay as the record."""
    f = _FEED_DARK
    try:
        fl, c, p = f["floors"], f["charcoal"], f["prussian"]
        ok = all(c[w]["passes"] and p[w]["passes"] for w in ("at_500", "at_360"))
    except (KeyError, TypeError):
        ok = False
    if not ok:
        return "[run promotion_c_identity.py feed, then build again]"
    if part == "rule":
        if f.get("dark_unit") != "block of 2 by 2 pixels":
            return "[run promotion_c_identity.py feed, then build again]"
        # stage C round 2 (CD-S16): the block's four pixels each clear the floor, the block sits anywhere in the node's
        # square plus 1 px, and the card is reduced with Lanczos, as promotion_c_identity.counts runs it
        return (f"On Charcoal, each of the eight light nodes keeps at least one block of 2 by 2 pixels, anywhere in the "
                f"node's square plus 1 px on every side, whose four pixels each have every color channel over "
                f"{fl['charcoal']}. Judge each pixel on its own, since an average of the four can pass a block whose dimmest "
                f"pixel fails. The lever keeps at least four red pixels, counted as on a light ground. On Prussian, where "
                f"the lever is White as well, each of the nine nodes keeps such a block, its four pixels each with every "
                f"channel over {fl['prussian']}. Reduce the card with Lanczos resampling, as on a light ground. On a dark "
                f"ground the links take the nodes' own color. In a {SIGN_OFF['social']} px "
                "sign-off they run 2 px wide, so a single bright pixel can come from a link, and the test counts blocks because "
                "a link the feed shrinks under 1 px wide cannot fill one. Each floor sits halfway between the brightest block "
                "the links alone leave in a node's square and the dimmest node's brightest block, measured on our card at both "
                "widths, then rounded down to a multiple of 5")
    if f.get("sign_off_px") != SIGN_OFF["social"] or not all(f["white"][w]["passes"] for w in ("at_500", "at_360")):
        return "[run promotion_c_identity.py feed, then build again]"
    def fig(g):
        x, y = f[g]["at_500"], f[g]["at_360"]
        return (x["nodes_kept"], x["lever_red_px"], y["nodes_kept"], y["lever_red_px"])

    def said(n5, r5, n3, r3):
        return f"{n5} of 8 nodes and {r5} red pixels at 500 px, and {n3} of 8 nodes and {r3} red pixels at 360 px"
    p5, p3 = p["at_500"]["nodes_kept"], p["at_360"]["nodes_kept"]
    pr = ("On Prussian, with the White lever counted as a ninth node, it keeps "
          + (f"{p5} of 9 nodes at both widths" if p5 == p3 else f"{p5} of 9 nodes at 500 px and {p3} of 9 at 360 px"))
    if fig("white") == fig("charcoal"):          # one sentence when the two grounds give the same figures
        return f"Drawn on White or on Charcoal, the same card keeps {said(*fig('white'))}. " + pr
    return (f"Drawn on White, the same card keeps {said(*fig('white'))}. On Charcoal it keeps {said(*fig('charcoal'))}. " + pr)


_B17 = _END.get("17", {})


def _fit(text_px):
    """The pixel master's height and width in px at a text size, as the promotion's figures give them."""
    m = _FIT.get(str(text_px))
    if not m:
        return None
    return round(m["b_px"]), round(m["b_width_px"])


_F17, _F15 = _fit(17) or (0, 0), _fit(15) or (0, 0)

A = "work/build/assets/identity/"


def smart(t):
    if not isinstance(t, str):
        return t
    t = re.sub(r"(\d) (px|pt|in|mm)\b", "\\1\u00a0\\2", t)      # CA-N4: a number keeps its unit on its line
    parts = re.split(r"(<code>.*?</code>|<[^>]+>)", t)
    out = []
    for p in parts:
        if p.startswith("<"):
            out.append(p)
            continue
        p = re.sub(r'(^|[\s(\[])"', "\\1\u201c", p)
        p = p.replace('"', "\u201d")
        p = re.sub(r"(\w)'(\w)", "\\1\u2019\\2", p)
        p = re.sub(r"(\w)'(\s|$|[.,;:])", "\\1\u2019\\2", p)
        p = re.sub(r"(^|\s)'(\w)", "\\1\u2018\\2", p)
        out.append(p)
    return "".join(out)


def S(label, value, token=None):
    d = {"label": label, "value": value}
    if token:
        d["token"] = token
    return d


def fails(id_, caption):
    """Gate 2's fix pass (CD-S2): a failure caption leads with the rule it breaks, in bold, as stage C's captions do."""
    lead = f"<strong>Fails Rule {id_}.</strong> "
    return caption if caption.startswith("<strong>Fails Rule") else lead + caption


def R(id_, title, rule, why, basis, correct, failure, *, tokens=(), specs=(), files=(), related=(), builders="", corrective=None):
    r = {"id": id_, "title": title, "rule": rule, "tokens": list(tokens), "why": {"text": why, "basis": basis},
         "correct": {"specimen": f"s-{id_.replace('.', '-')}-correct", "caption": correct},
         "failure": {"specimen": f"s-{id_.replace('.', '-')}-failure", "caption": fails(id_, failure)},
         "specs": list(specs), "files": list(files), "related": list(related), "builders": builders}
    if corrective:
        r["corrective"] = {"specimen": f"s-{id_.replace('.', '-')}-corrective", "caption": corrective}
    return r


DJ = "Design judgment"

# =========================================================================================== 03 Identity
CH03 = {
    "number": "03", "anchor": "identity", "title": "Identity", "part": "Foundations",
    "instruction": "Pick the lockup that fits the surface and size, and give it room on every side.",
    # Gate 2's fix pass (CD-S1): the opener, a plate of the chapter's subject under the intro
    "opener": {"specimen": "s-03-opener", "caption": "Four lockups to start with, then the three for taglines and sections, each at true size from the masters in Rule 03.2's plate. A phone's column is too narrow for L5, so a phone shows six, and L6, the 884 px strip that closes a report, has its own plate under Rule 03.2."},
    "intro": [
        "The wordmark is our name drawn as one piece of artwork: OATH and ACTION in heavy capitals, joined by ampersand B, the red ampersand we drew for Oath & Action. A lockup is a fixed arrangement of the wordmark with another part, such as the tagline or the lockmark, the three by three grid of nodes that chapter 08 explains. The wordmark and ampersand B carry the brand. Start with four lockups: the wordmark, the masthead, the stacked lockup and the monogram.",
        "Every mark here is a vector master drawn for a range of sizes. You place the master, color it with tokens and leave room around it. In this chapter x means the height of the wordmark's capitals. At display size the wordmark keeps the width our fifth edition drew, with ampersand B as refined for this edition, and the identity proofs at the end of the guide show it in use.",
    ],
    "rules": [
        R("03.1", "Place the wordmark from its master file.",
          "Use the master drawn for the height you need and set its color with tokens. The display master holds the width our fifth edition drew, with ampersand B as refined for this edition, and the two small masters run a little wider, on whole pixels, so their letters stay apart at 16 and 24 px. Never type the name in a font, Inter Tight included, though we cut the capitals from it.",
          "The masters set every gap between letters by eye and give the ampersand the same white on each side, 0.203x, so the name keeps one shape from a 16 px email footer to a printed banner. Ampersand B exists only as drawn artwork. A typed name takes the font's ampersand and the font's spacing, and a reader who meets two slightly different names starts to wonder which one is ours.",
          DJ,
          "The display master at 440 px wide on Newsprint, with its construction drawn in: the cap line and baseline, x, one cap height of clear space and the white on each side of the ampersand.",
          "The name typed in Inter Tight 800 for a slide. The font's own ampersand stands in for B, the gaps come out wide and uneven, and the result no longer matches the masthead the reader saw a minute earlier.",
          tokens=["oa.color.text.primary.onNewsprint", "oa.color.identity.signature.onNewsprint"],
          # Apply 1, FE2-09: 978.31 / 100, 221 / 22 and 152 / 14, from the three rows below
          specs=[S("Width", "9.78 cap heights at display size. The 24 px master is 10.05 cap heights wide and the 16 px master 10.86, because small letters need more room between them"),
                 # Apply 3b (J14 as corrected on December 29 for option a, DR-500; B30's ranges, which land with the drawing)
                 S("Display master", "On a 1x screen, from 40 px tall; on every denser screen, from 20 px tall, and from 16 px tall from 2x; in print, at every size. 978.31 by 108 units, capitals 100 units"),
                 S("24 px master", "On a 1x screen, from 20 to 39 px tall; 221 by 24 px, capitals 22 px"),
                 S("16 px master", "On every screen under 2x, from 16 to 19 px tall; 152 by 16 px, capitals 14 px"),
                 S("White beside the ampersand", "0.203x on each side, measured as area"),
                 S("Overshoot", "The O and the ampersand run 1.34 units past the cap line and the baseline"),
                 S("Letters", "Charcoal on light surfaces, Newsprint on Charcoal", "oa.color.text.primary.onNewsprint"),
                 S("Ampersand", "Signature red on Newsprint, White and Charcoal; White on Prussian", "oa.color.identity.signature.onNewsprint")],
          files=[A + WM["display"], A + WM[24], A + WM[16]],
          related=["04", "05", "27"],
          builders="Pick the file by the height you will draw it, from the files this rule lists. Set <code>color</code> to the surface's primary text token and <code>--amp</code> to its signature token; the file reads both. On Prussian, place the file from <code>prussian/</code>, which carries White in the drawing."),
        R("03.2", "Choose the lockup by the space and the surface.",
          "Eight lockups cover every use, and each has one job. Start from the width you have: L1, the wordmark alone, for most uses; L3, the wordmark with the lockmark, for the site and email masthead; S1, the stacked lockup, OATH & over ACTION, for square formats and posters; and L8, the monogram, for small squares where the name must show. The sheet after this rule shows all eight at true size, and the specifications give each one's minimum.",
          "A fixed set means a reader meets the same arrangement in the same place, and a producer never has to invent one. Each lockup's job comes from the space it fills, so the choice turns on two facts you can measure: the width you have and the surface under it.",
          DJ,
          "A 120 px tile in a partner directory carries L8 at 74 px wide, so its capitals stand 25 px tall.",
          "The same tile with the full wordmark squeezed in at 100 px wide. Its capitals drop to 10 px, under the 14 px floor, and the white around the ampersand fills in.",
          specs=[S("L1 Wordmark", "Most uses: page heads, documents, slides and signs. Minimum 16 px tall, 152 px wide; 1.20 in"),
                 S("S1 Stacked", "OATH & over ACTION, flush left, for square formats and posters. Minimum 79 px wide; 0.65 in"),
                 # Apply 3b (C1; the editor's N2, approved by name, DR-508)
                 S("L3 Horizontal with the lockmark", "The site and email masthead, with the lockmark at 48 px: 282 px wide from its masthead master and 276.4 px from its print master. Minimum 196 px wide; 1.55 in"),
                 S("L4 Monogram and tagline", "Document footers and small print. Minimum 304 px wide; 2.30 in"),
                 S("L5 Wordmark and tagline", "Covers, banners and partner placements where the tagline travels with the mark. Minimum 388 px wide; 2.90 in"),
                 S("L6 Editorial signature", "The strip that closes a report or a long page: the wordmark over the tagline, centered on the strip's height, and the lockmark at right. Minimum 884 px wide; 6.60 in. A narrower page closes with the footer place (Rule 08.2)"),
                 S("L7 Section masthead", "Names the pillar a piece serves. Minimum 250 px wide with the longest pillar word; 1.90 in"),
                 S("L8 Monogram", "Small squares where the name must show, such as a tile in a partner's directory; never an avatar or a favicon. Minimum 48 px wide; 0.50 in")],
          # Apply 3b (J17, C3): the seven lockup files join the line, in the editor's order
          files=[A + S1["display"], A + S1[24], A + S1[16], A + L3["masthead"], A + L3["print"], A + L4, A + L5, A + L6,
                 A + L7["EXPLAIN"], A + L7["TRACK"], A + L7["CONNECT"], A + L7["ACT"], A + L8["today"]],
          related=["04", "07", "27"],
          # stage C round 2 (PP-S12): one short line per lockup, and the record sentence dropped; the L3 lines keep DR-217
          builders=["Every lockup: check its minimum before you place it, and under that minimum switch to the lockup Rule 03.4's table names.",
                    "L1: place the wordmark master drawn for its height (Rule 03.1).",
                    "S1: place its master for the size. Its files come in a Charcoal edition with its colors written in, for light grounds, and a White edition in <code>prussian/</code>. S1 replaced the stacked L2 in November 2026, so retire L2 from your templates.",
                    # Apply 3b (C1, B30; the editor's N1, approved by name, DR-508)
                    "L3 in the masthead: on a 1x screen place L3's masthead master, which serves the 282 px masthead, and on every denser screen L3's print master at the same height (Rule 03.6).",
                    "L3 elsewhere, where Rule 03.4 gives the wordmark its 16 or 24 px master: build it from that master beside the lockmark's master for its size and screen (Rule 08.1), as the 196 px minimum does.",
                    "L3 in print, and on screen where Rule 03.4 gives the wordmark its display master: place L3's print master, which sets the lockmark at 2.18 cap heights, the masthead's proportion.",
                    # Apply 3b (J16, J17, J43; C3): two lines left, on building L4 to L7 from parts, and these two stand in
                    "L4, L5, L6 and L7: place the master file for each, in the colors Rule 03.5 sets. L6's file draws the marks alone, in one ink, so set it in White on a Prussian strip of its own proportion, 1400 by 300 units.",
                    "L7's files: each holds the wordmark's display master, so place one where Rule 03.4 gives the wordmark that master. On a 1x screen that is from 40 px tall, which is 575 px wide for the longest, Connect. Anywhere else, build L7 from the wordmark's 24 px or 16 px master, a hairline and the pillar's name.",
                    "L8: place its master from 48 px wide, in the colors Rule 03.5 sets for the surface."]),
        R("03.3", "Keep one cap height of clear space on every side.",
          "Leave 1.0x of open space around the lockup's outer edge, with its tagline and lockmark inside that edge. Text, rules, image edges and other logos all stay outside it. In a partnership lockup the hairline and the partner's logo belong to the lockup, so the clear space runs around all three (Rule 03.8). Over a photograph, set the lockup on a solid Newsprint or Charcoal panel with the same space inside the panel.",
          "Open space lets the eye find the name before it reads anything else, and it keeps a headline or a partner's logo from reading as part of our mark. A measure of one cap height grows with the mark, so the rule holds at every size.",
          DJ,
          "A page head at true size: L1 at 32 px tall, its clear space drawn in, and the headline set below that space.",
          "The same page head with the headline moved up to 9 px under the wordmark, 0.3x. The headline's first words read as part of the name.",
          tokens=["oa.space.400"],
          specs=[S("Clear space", "1.0x on every side, from the outer edge of the lockup"),
                 S("At 32 px capitals", "32 px, the 400 step of the spacing scale", "oa.space.400"),
                 S("Taglines in L4, L5 and L6", "Part of the lockup; clear space starts outside them"),
                 S("Partnership lockup", "The hairline and the partner's logo are part of the lockup; clear space starts outside the partner's logo"),
                 S("Over a photograph", "A solid Newsprint or Charcoal panel, with 1.0x inside it")],
          related=["07", "12"],
          builders="Round the clear space up to the next step of the spacing scale, so a page built on the 8 px rhythm keeps it."),
        R("03.4", "Keep every mark at or above its minimum size.",
          "On screen, no identity mark draws its capitals under 14 px, and no tagline inside a lockup sets under 13 px. In print, no capitals under 3 mm and no tagline under 7 pt. Under a lockup's minimum, switch to the lockup the table names. Only the end mark, ampersand B at the close of an article, may stand under B's 16 px minimum, at the text's cap height, because it follows a word and names nothing on its own (Rule 04.6). The wordmark's 16 px and 24 px masters are drawn for screens that give each CSS pixel one device pixel. On every denser screen, such as a phone, and in print, place the display master at every size from 16 px tall; a wordmark 16 to 19 px tall keeps its 16 px master on a screen under 2x, and the display master takes over from 2x.",
          "We drew and checked each master at its smallest size, where the wordmark keeps its six enclosed counters, the holes inside letters such as O and A, and the ampersand keeps its two. Our fifth edition scaled one drawing to every size, and at its own 120 px minimum a notch in the ampersand closed into a seventh enclosed shape.",
          "Our measurements, October 2026",
          "Every mark at its screen minimum, at true size. These are graphics drawn at their smallest allowed size, so the 13 px floor for text does not apply to the letters inside them.",
          "The display master scaled to 12 px tall for an email footer. Its capitals fall to 11 px, the white around the ampersand fills in and the name blurs. The 16 px master, 152 px wide, fits the same footer.",
          specs=[S("L1", "16 px tall, 152 px wide; 1.20 in in print"),
                 S("S1", "79 px wide, capitals 14 px; 0.65 in"),
                 S("L3", "196 px wide; 1.55 in"),
                 S("L8", "48 px wide; 0.50 in; never a favicon"),
                 S("Ampersand B and the lockmark", "16 px; 0.25 in"),
                 S("End mark", f"Ampersand B at the text's cap height, under 16 px in body text. On a 1x screen it is its pixel fit, a copy redrawn on whole pixels, {_F17[0]} px tall in 17 px text and {_F15[0]} px in 15 px text. Every denser screen, 1.25x and 1.5x included, takes the 16 px master, since there the pixel fit's edges fall between device pixels and soften (Rule 04.6)"),
                 S("Hinge-circle badge", "48 px; 0.50 in (Rule 04.6)"),
                 S("L4 to L7", "Their minimums are in Rule 03.2's specifications"),
                 S("Favicon", "Ampersand B's 16 px master at 16 px")],
          files=[A + "20261028_Identity-Minimum-Sizes.json"],
          related=["06", "19", "27"],
          builders="Read the height you will draw, then pick the master whose range holds it. For the wordmark on a 1x screen, the 16 px master runs from 16 to 19 px tall, the 24 px master from 20 to 39 px and the display master from 40 px. For ampersand B on a 1x screen, the 16 px master runs from 16 to 23 px, the 24 px master from 24 to 47 px and the display master from 48 px (Rule 04.1). The lockmark's 16 px master runs from 16 to 23 px on every screen. On a 1x screen its 24 px master runs from 24 to 47 px, its 48 px master serves 48 px and its smooth display master every size from 49 px; every denser screen takes its smooth small master from 24 to 47 px and its smooth display master from 48 px (Rule 08.1). S1's masters follow its capitals: the 16 px master for capitals 14 to 17 px, the 24 px master for 18 to 36 px and the display master from 37 px. The badge starts at 48 px, from its display master. In print, set the width in inches from the table."),
        R("03.5", "Set the marks in their colors on the four approved surfaces.",
          "Newsprint, White and Charcoal carry the wordmark with its red ampersand. On Prussian every mark goes White, ampersand and lever included, because red never sits on Prussian (Rule 05.3). One-color versions in Charcoal or White serve one-color print, embossing and watermarks.",
          "Each surface has one ink that reads on it: Charcoal on Newsprint at 13.29 to 1, Newsprint on Charcoal at 13.29 to 1, White on Prussian at 13.28 to 1. Pillar Red measures 3.19 to 1 on Prussian, a little over the 3 to 1 a graphic needs, but once drawn small it falls short: our fifth edition's red ampersand measured 2.27 to 1 there at 16 px. Red on our dark blue also reads as a pair of party colors, which Rule 01.1 keeps off every page.",
          "Design judgment, measured against WCAG 2.2 SC 1.4.11 at rendered sizes; Rule 05.3 for red",
          "L1, S1 and L8 on six grounds at true size: Newsprint, White and Charcoal with the red ampersand, Prussian in White, and the one-color versions.",
          "The Newsprint file dropped onto a Charcoal slide. The Charcoal letters vanish into the ground and only the red ampersand shows.",
          tokens=["oa.color.text.primary.onCharcoal", "oa.color.identity.signature.onCharcoal", "oa.color.identity.signature.onPrussian"],
          specs=[S("Newsprint and White", "Charcoal letters, red ampersand, Stone links in the lockmark"),
                 S("Charcoal", "Newsprint letters and links, red ampersand and lever at 4.49 to 1", "oa.color.identity.signature.onCharcoal"),
                 S("Prussian", "Every part White, from the files in prussian/", "oa.color.identity.signature.onPrussian"),
                 S("One color", "Charcoal on light grounds, White on dark ones")],
          files=[A + "prussian/20261229_Wordmark-Display-Master-Prussian-White.svg", A + "prussian/20261229_S1-Stacked-Master-Prussian-White.svg",
                 A + "prussian/20261229_L8-Monogram-Master-Prussian-White.svg"],
          related=["05", "12", "27"],
          builders="Pick the surface first. On Prussian, place the file whose name ends in Prussian-White; it needs no CSS."),
        R("03.6", "Use L3 for the masthead, and drop the lockmark when the bar gets narrow.",
          # DR-324 (ED11B-2): the rule text names the 16 px master under 24.375em, as DR-313's row does
          "The masthead is the bar across the top of every page and email. From 48em wide, 768 px at the default text size, it sets L3, the wordmark at left and the lockmark at 48 px to its right: from its masthead master on a 1x screen, and from its print master at the same height on every denser screen. Under 48em, it sets L1 from the 24 px master beside the menu button, and under 24.375em, 390 px, from the 16 px master. On every denser screen the wider of those two widths draws the display master at the same height, and the narrower does so from 2x, since a wordmark 16 to 19 px tall keeps its 16 px master on a screen under 2x (Rule 03.4). Email takes L3 as an image.",
          "The masthead is the one place every reader sees the mark, so it carries the fullest lockup the width allows. The lockmark needs about 34 px to show its nine nodes and its lever, and on a phone that room goes to the menu button.",
          DJ,
          "Three mastheads at true size. The site's two, at 1440 px and on a 390 px phone, draw the masters a 1x screen takes. The 600 px email header draws L3's print master, because an email's masthead is one picture made at twice size.",
          "L3 squeezed to 150 px across a phone bar, under its 196 px minimum. Its capitals fall to 12 px, under the 14 px floor, and the lockmark to 26 px.",
          # Apply 3b (J15): each row by screen. The widths are the masters' own: 978.31 by 108 units is 217.4 px at 24 px
          # tall and 144.9 px at 16 px; L3's print master, 1256.49 by 218.18 units, is 276.4 px at 48 px tall
          specs=[S("Site, from 48em", "On a 1x screen, L3 from its masthead master: the 24 px wordmark master, 13 px of space and the lockmark at 48 px from its 48 px master, 282 by 48 px on whole pixels. On every denser screen, L3's print master at 48 px tall, 276.4 px wide. Bar 80 px tall"),
                 # DR-324 (ED11B-2): the 24 px master's row ends where DR-313's row begins
                 S("Site, from 24.375em to 48em", "L1 at 24 px tall: the 24 px master, 221 px wide, on a 1x screen and the display master, 217.4 px wide, on every denser screen; bar 56 px; menu button 44 px", "oa.size.target.touch"),
                 # DR-313 (ED11-2): a site under 24.375em keeps L1 from the 16 px master, as chapter 20 does; DR-500, option a
                 S("Site, under 24.375em", "L1 at 16 px tall: the 16 px master, 152 px wide, on every screen under 2x and the display master, 144.9 px wide, from 2x"),
                 S("Email header", "L3's print master at 48 px tall, 276.4 px wide, in a 600 px header, sent as a PNG at twice size"),
                 S("In print", "L3's print master, with the lockmark at 2.18 cap heights, the masthead's proportion (Rule 03.2)"),
                 S("Section masthead", "L7: L1, a hairline and the pillar's name in Inter 600 capitals, in the surface's ink")],
          # DR-325 (ED11B-3): the 16 px master that DR-313's row cites, after the 24 px master
          # Apply 3b (J39): the display master joins the line after the 16 px master, since the rule now draws it
          files=[A + L3["masthead"], A + WM[24], A + WM[16], A + WM["display"],
                 A + LOCK[48], A + L3["print"]],
          related=["07", "20", "22"],
          builders="Write the switch as a media query in em, <code>@media (min-width: 48em)</code>, so it follows the reader's text size (Rule 07.5). In email, export the masthead as a PNG at twice its size with the alt text \"Oath & Action\". Most email clients drop web fonts, and several show no inline SVG. In a short email whose footer shows in the same view as its header, set L1 at the top and keep the lockmark in the footer (Rule 08.2)."),
        R("03.7", "Use L8 as the one monogram, and retire the spaced \"O & A\".",
          "L8 sets O and A with ampersand B between them, cut from the same masters as the wordmark. It serves squares where the name must show, such as a tile in a partner's directory, from 48 px wide. Social avatars and the app icon show ampersand B alone on the Charcoal tile (Rule 04.7). The compact signature from our brand guide's fourth edition, \"O & A\" typed with word spaces, retires, along with any other typed monogram.",
          "Two monograms split what readers learn to recognize. L8 keeps the wordmark's own white beside the ampersand, so it reads as the name in brief. Typed with spaces, the three characters read as separate letters, and the font's ampersand replaces B.",
          DJ,
          "L8 at its 48 px minimum and at 120 px, on Newsprint and on Charcoal.",
          "Our fourth edition's compact signature, typed in Inter Tight with word spaces and the font's own ampersand.",
          specs=[S("Display master", "299.67 by 108 units"), S("Minimum", "48 px wide, capitals 16 px; 0.50 in"),
                 S("Below the minimum", "Ampersand B's 16 px master"), S("Avatars and the app icon", "Never L8; ampersand B alone on the Charcoal tile (Rule 04.7)"),
                 S("Favicon", "Never L8; ampersand B's 16 px master")],
          files=[A + L8["today"]],
          related=["04", "23"],
          builders="L8 belongs where the name has to show and the square has room for 16 px capitals. For an app tile or an avatar, the platform prints the name, so use ampersand B alone on the Charcoal tile (Rule 04.7)."),
        R("03.8", "Join a partner with a hairline, and keep our ampersand inside our name.",
          "In a partnership lockup the host's name leads: on a piece we host, L1 sits at left; on a piece the partner hosts, the partner's logo sits at left and L1 follows. A 1 px vertical hairline stands between them with 0.6x of space on each side, and the partner's logo stands no taller than our capitals. For a square, set L8 beside the partner's logo the same way. Our ampersand stays inside the wordmark, and a second ampersand or a plus sign never joins the two names.",
          "The ampersand is our hinge between an oath and the action that keeps it. Used to join two organizations, it turns our mark into a conjunction anyone can borrow, and the reader sees one organization with a long name. A hairline marks a partnership and gives each name its own field, and the host leads because a reader first wants to know who is holding the event.",
          "Design judgment, approved by our founder and editor in November 2026",
          "Two partnership lockups at true size, each led by the host: our name on a piece we host, the partner's on a piece it hosts. The partner is invented.",
          "An event flyer that joins the names with a second ampersand, so it reads as one organization called \"Oath & Action & Merrimack Valley Civic Lab\".",
          tokens=["oa.color.border.hairline.onNewsprint"],
          specs=[S("Order", "The host's name leads, at left"),
                 S("Hairline", "1 px on screen, 0.5 pt in print; 1.2x tall, centered on our capitals", "oa.color.border.hairline.onNewsprint"),
                 S("Space", "0.6x on each side of the hairline"),
                 S("Partner", "Its logo as the partner draws it, or its name in Inter 600, no taller than 1.0x"),
                 S("Square formats", "L8 beside the partner's logo, with the same hairline and space"),
                 S("Clear space", "1.0x around the whole lockup, partner included (Rule 03.3)"),
                 S("Approval", "Dustin Cathcart, or an editor he names, sees each co-branded piece before it prints or posts")],
          related=["01", "25"],
          builders="Ask the partner for its logo file and its own clear-space rule, and give each mark the larger of the two. Place the partner's logo as the partner draws it, ampersand and all; write \"and\" for a partner's ampersand only in copy we type (Rule 01.24). Send the finished piece to the editor before it prints or posts."),
    ],
    "extras": [
        {"after_rule": "03.2", "specimen": "s-03-lockups", "label": "The eight lockups", "caption": "Seven of the eight lockups at true size, each with its job and its minimum on screen and in print; L6 follows in its own plate. L1, S1, L3, L4, L5 and L8 are masters. L7 has a master file for each pillar, and at this width a 1x screen builds it from the wordmark's 24 px master (Rule 03.2)."},
        {"after_rule": "03.2", "specimen": "s-03-l6", "label": "L6 at its minimum", "caption": "L6 at its 884 px minimum, wider than this column, so it scrolls on smaller screens. The wordmark and tagline sit centered on the strip, as the lockmark does. A page narrower than 884 px closes with the footer place (Rule 08.2). L6 leaves out a web address until ours is settled."},
        {"after_rule": "03.4", "specimen": "s-03-minimums", "label": "Minimum sizes", "caption": "The smallest size for every mark on screen and in print, and the mark to use below it."},
        {"after_rule": "03.8", "specimen": "s-03-misuse", "label": "Three more failures", "caption": "<strong>Fails Rules 03.1 and 03.5.</strong> Three more failures that slide and design apps make easy: a stretched mark, a drop shadow and a recolored ampersand."},
    ],
    "sources": [],
}

# =========================================================================================== 04 The Ampersand and the hinge
CH04 = {
    "number": "04", "anchor": "ampersand", "title": "The Ampersand and the hinge", "part": "Foundations",
    "instruction": "Use the ampersand once per composition to join a commitment to what it produces.",
    "opener": {"specimen": "s-04-opener", "caption": "Ampersand B at display size, and a hinge headline in its own frame, since a composition carries one ampersand moment (Rule 04.2). On a phone the headline drops to 26 px, so each phrase stays whole on its line and B takes the headline's ink."},
    "intro": [
        "The ampersand is the hinge of the brand. It joins an oath, the commitment a person or an office makes, to the action that keeps it, and in our headlines it joins a rule to its result. Ampersand B is our own drawing: one pen path that crosses itself at the waist, with a beak at the top right and a tail that lands on the baseline. "
        # board 3, reply 23 (Q-12, D3-2310): one sentence until the trademark attorney reports
        "Before launch, a trademark attorney will check whether our name, our monogram and this ampersand are clear to use.",
        "This chapter covers B drawn alone and the places the hinge appears: the hinge headline, the hinge divider, the hinge diagram, the end mark that closes an article and the hinge-circle badge. It ends with the tiles for avatars and the app icon, and the large crop for covers.",
    ],
    "rules": [
        R("04.1", "Draw the ampersand from B's master for its size.",
          "B has three masters: the 16 px master for 16 to 23 px tall, the 24 px master for 24 to 47 px, and the display master from 48 px. Place the one whose range holds your height. The 16 px and 24 px masters are drawn for screens that give each CSS pixel one device pixel. On every denser screen, such as a phone, and in print, place the display master at every size from 16 px tall; inside the wordmark, B follows the wordmark's master, and a wordmark 16 to 19 px tall keeps its 16 px master on a screen under 2x (Rule 03.4). The end mark keeps the drawings Rule 04.6 sets.",
          "B's strokes swell and thin at 1.74 to 1, so the glyph keeps its color beside the heavy capitals, and its waist crossing sits on the center line that the hinge diagram draws through its nodes. The small masters sit on the pixel grid: at 16 px, 66 percent of B's ink pixels are solid, where the glyph in our brand guide's fifth edition reached 48 percent.",
          "Our measurements, October 2026",
          "B at true size on one baseline: the display master at 160 and 48 px, the 24 px master and the 16 px master. Below, enlarged four times, the 16 px master as the browser draws it in pixels, and its outline on the pixel grid.",
          "Our fifth edition's ampersand, placed from an old file. It is Lora Bold's glyph, which anyone with Lora can type, and it has no beak.",
          tokens=["oa.color.identity.signature.onNewsprint"],
          specs=[S("Stroke contrast", "1.74 to 1, thickest over thinnest"), S("Weight", "Thick strokes at 0.91 of the wordmark's stem"),
                 S("Waist crossing", "On the glyph's vertical ink center"), S("Overshoot", "1.34 wordmark units above the cap line and below the baseline"),
                 S("Clear space, drawn alone", "1.0x of B's own cap height"), S("Color", "Signature red; White on Prussian", "oa.color.identity.signature.onNewsprint")],
          files=[A + AMP["display"], A + AMP[24], A + AMP[16]],
          related=["03", "17", "27"],
          builders="The ampersand files draw in <code>currentColor</code>, so set <code>color</code> to the surface's signature token. Our fifth edition's <code>OA_Amp_Master.svg</code> holds the Lora glyph; retire it from your templates."),
        R("04.2", "Give each composition one ampersand moment.",
          "A composition is one view: a screen, a card, a slide or a printed page. It carries one ampersand moment, a hinge headline, a freestanding B or a cropped B. The wordmark's own ampersand, the hinge divider and the end mark that closes an article do not count.",
          "The ampersand carries the brand's idea, and a reader takes in one hinge at a time. With two or three on a card, each says less and the eye has no place to land.",
          DJ,
          "A link card at 358 by 188 px, the size a phone feed shows it, with one hinge headline and the wordmark at its foot.",
          "The same card with a cropped B in the corner and a second B beside the wordmark. Three ampersands compete for one glance.",
          specs=[S("Moments", "A hinge headline, a freestanding B or a cropped B"), S("Not counted", "The wordmark's ampersand, the hinge divider and the end mark (Rule 04.6)")],
          related=["02", "05"],
          builders="When a template already holds a hinge headline, leave its ampersand slot out of every other layer."),
        R("04.3", "Join a rule to its result with a hinge headline.",
          "A hinge headline joins two noun phrases with B and gives B the view's working red, as in \"The zoning code & the rent.\" That red is the one each view may spend, so when an error or a step the reader can take now already holds it, B takes the headline's ink. On Newsprint, B also takes the headline's ink in H3 and smaller styles, where its keyline would cover its thin strokes. Where a hinge headline sets smaller than large text, under 24 px, or under 18.66 px in a bold face, B takes the headline's ink on every ground, because Pillar Red measures 4.17 to 1 on White and 4.49 to 1 on Charcoal, short of the 4.5 to 1 that text of that size needs. Rule 02.27 sets how to write one, and Rules 01.18 to 01.20 set when to use one.",
          "The headline names a mechanism in five or six words, and the red ampersand marks the joint. Rule 05.3 ranks an error first and the step a reader can take now second, so on an Act piece with a red button the step keeps the red.",
          "Rule 05.3, the red rule",
          "Three hinge headlines from Rule 02.27 at three sizes of the type scale, at true size: the title style at 56 px, the section style at 44 and H3 at 26. Each B comes from the master whose range holds that cap height. In the title and section styles B is red with a 1 px Charcoal keyline drawn inside it, and in H3 it takes the headline's ink.",
          "An Act card with a red ampersand in its headline and a red button below it, two working reds in one view.",
          corrective="The same card with B in Charcoal. The button keeps the red, so the step to take is the one red mark.",
          tokens=["oa.color.identity.signature.onNewsprint", "oa.color.action.ask.fill.onNewsprint"],
          specs=[S("Face", "Inter Tight 800, the headline's tracking"), S("B's height", "The type's cap height, 0.7275 of the font size"),
                 S("B's position", "Its baseline on the text's baseline, a word space on each side"),
                 S("Line break", "At the hinge, so B leads the second line and each phrase stays whole"),
                 # Apply 3b (J32; T5, DR-502)
                 S("Master", "On a 1x screen, the 16 px master for capitals 16 to 23 px tall, the 24 px master from 24 to 47 px and the display master from 48 px; on every other screen and in print, the master Rule 04.1 sets"),
                 # chat 13b (DR-330): the keyline the plate now draws, in the editor's words; Apply 3b (J20; C6, DR-497,
                 # which changes DR-330): the keyline by type style
                 S("B's keyline", "On Newsprint in the title and section styles, a 1 px Charcoal edge drawn inside the mark, 13.29 to 1, as Rule 05.3 sets. In H3 and smaller styles on Newsprint, B takes the headline's ink and no edge, because the edge would cover its thin strokes. None on White or Charcoal, where B stays red", "oa.color.border.strong.onNewsprint")],
          related=["02", "05", "06"],
          builders="Set B as an inline image of its master, joined to the second phrase with no-break spaces, so a line break falls at the hinge."),
        R("04.4", "Set a hinge divider before the step a reader can take.",
          "Set the divider between how a decision is made and what you can do about it. It centers B's 24 px master on a 1 px line as wide as the text it divides, with 12 px of clear line on each side of B. Line and B take the surface's ink: Charcoal on Newsprint and White, Newsprint on Charcoal, White on Prussian. It is never red.",
          "The divider marks the turn from how a decision is made to the step a reader can take, the same turn the ampersand makes in our name. In ink it stays quiet, and the view's one working red stays free for the step itself.",
          "Rule 05.3, the red rule; design judgment",
          "A divider at true size in an article, between how a bill leaves committee and what a reader can do, and below it the divider on all four surfaces.",
          "Our fifth edition's divider, with a red ampersand, above a red button. The divider spends the view's red, and two red marks compete for the step.",
          tokens=["oa.color.identity.hingeDivider.onNewsprint", "oa.color.identity.hingeDivider.onCharcoal", "oa.color.identity.hingeDivider.onPrussian"],
          specs=[S("Ampersand", "B's 24 px master at 24 px, at the center of the line"),
                 S("Line", "1 px, as wide as the text block it divides, in the same ink as B", "oa.color.identity.hingeDivider.onNewsprint"),
                 S("Space", "12 px of clear line on each side of B", "oa.space.150"),
                 S("Above and below", "24 px or more", "oa.space.300")],
          files=[A + "ampersand/20261028_Amp-B-24px-Master.svg"],
          related=["12", "02"],
          builders="Draw the line as two flexible halves with B between them, so B stays centered at any width. This guide draws the same divider between each rule and its correct use."),
        R("04.5", "Show the hinge diagram on its own, to explain the idea.",
          "The hinge diagram draws OATH and ACTION on a line with four nodes, B in a ring between them, two solid arcs running clockwise, and UNDERSTAND and IMPROVE, the mission's two verbs, beneath. Draw its lines solid, give it words alone, and keep it out of any view that holds the wordmark, the badge or a figure with a key. Where a page needs a break, use the divider.",
          "The diagram teaches the brand's idea in one picture: a promise becomes action, and the result shapes the next promise. Its arcs are solid because our systems atlas draws a hypothesis as a dotted line and a connection graded plausible as a dashed one. It carries words alone, with no ID, sign, grade, delay or count, so no reader takes it for one of the atlas's loops.",
          DJ,
          "The display master at 600 px on Newsprint, and the compact master at 280 px on Newsprint and on Charcoal.",
          "The diagram with dashed arcs and a dashed ring, as an early mockup drew it. In the atlas's key a dashed line marks a connection graded plausible, so the brand's own idea reads as unproven.",
          tokens=["oa.color.identity.signature.onNewsprint", "oa.color.graphic.subtle.onNewsprint"],
          specs=[S("Display master", "From 533 px wide, labels at 13 px; 4.00 in in print"), S("Compact master", "From 245 px wide, no labels"),
                 S("Lines", "Solid; 3.5 units, arcs 2.8 units on the display master"), S("B", "In the ring, 1.25 cap heights, signature red"),
                 S("Below 245 px", "A hinge headline")],
          files=[A + HINGE["display"], A + HINGE["compact"]],
          related=["15", "05", "17"],
          builders="The diagram's lines read <code>--line</code>; leave it at Stone on light grounds and Newsprint on Charcoal. On Prussian, place the White file."),
        R("04.6", "End an article with B alone, and keep the badge for back covers and events.",
          "An article ends with ampersand B alone, half an em after its last word, in the text's ink. B stands at the text's cap height. On a 1x screen, which gives each CSS pixel one device pixel, B comes from its pixel fit for the text size, a copy redrawn on whole pixels, and sits on the baseline: in 17 px body text it is " + f"{_F17[0]} px tall" + ", with its top on the capitals' top row. On other screens, such as the 2x screens of phones and many laptops, and at other text sizes, B comes from its 16 px master, and only the curves at its top and foot run past the capitals: in 17 px text it is " + f"{_B17.get('b_px', 0):.1f} px tall beside capitals {_B17.get('capitals_px', 0):.1f} px tall" + ". The end mark is the one use of B that may stand under its 16 px minimum (Rule 03.4). The hinge-circle badge, B inside the hinge diagram's ring, keeps sizes from 48 px, on back covers and event materials. Keep the badge off anything about a candidate or a ballot measure, where a seal-like mark could read as an endorsement, and add no words or dates to it.",
          "At 16 px after a period, the badge's ring closes in on B and the mark reads as the registered trademark sign, which tells a reader something false about our mark. B alone stays legible at text size and spends no red, and it keeps the hinge at the end of every piece. Set at the capitals' height, it sits within the line it closes. On a 1x screen the smooth drawing blurred, with at most 45 percent of its ink pixels at full color, and it moved a row up or down with the line's position. The pixel fits draw every ink pixel at full color and keep B on the capitals' rows wherever the line falls. The pillar icons keep their fits on every screen under 2x instead (Rule 09.3), because a pillar master's thin line fills in there, while B's 16 px master keeps its shape on every screen above 1x. From 48 px the ring reads as a ring, and with no words on it the badge claims nothing more. Our fifth edition gave the reason: \"Seals imply an authority we do not claim.\"",
          "Design judgment and our measurements, approved by our founder and editor in November 2026",
          "The last lines of an article at true size, body text at 17 px on Newsprint and on Charcoal, then 15 px text on Newsprint: each paragraph ends on B at the text's cap height, in the text's ink, half an em after the period. Below, the badge at 96 px on the back of a 4 by 6 in event card.",
          "The badge at 16 px after an article's last word. Beside the registered trademark sign at the same size, its ring reads as the same mark.",
          tokens=["oa.color.text.primary.onNewsprint", "oa.color.identity.signature.onCharcoal"],
          specs=[S("End mark", "Ampersand B alone, half an em after the last word, held to it so B never starts a line"),
                 S("Ink", "The text's ink: Charcoal on Newsprint and White, Newsprint on Charcoal, White on Prussian; never red", "oa.color.text.primary.onNewsprint"),
                 S("Size", "B at the text's cap height. On a 1x screen in 17 or 15 px text, B's pixel fit for that size, set on the baseline. On other screens and at other text sizes, B's band, its height less the overshoot above and below, on the text's capitals, so B stands 16/14 of the cap height tall, from the 16 px master until B reaches 24 px. In body text that puts B under its 16 px minimum, the end mark's exception (Rule 03.4). The end mark keeps these drawings on every screen, apart from Rule 04.1's choice of master by screen"),
                 S("At 17 px text", f"The body size. On a 1x screen, the 14 px pixel fit, {_F17[1]} by {_F17[0]} px: its top on the capitals' top row and its last row on theirs. On other screens: " + _end(17) + ", measured in Chromium"),
                 S("At 15 px text", f"On a 1x screen, the 12 px pixel fit, {_F15[1]} by {_F15[0]} px, on exactly the capitals' rows. On other screens: " + _end(15) + ", measured in Chromium"),
                 S("At 19 px text", _end(19)[:1].upper() + _end(19)[1:] + ", measured in Chromium. A screen may move B 1 px up or down as it rounds to whole pixels; its height stays the same"),
                 S("Badge", "From 48 px, its display master; 0.50 in in print. Back covers and event materials"),
                 S("Badge color", "Signature red, ring and B alike; White on Prussian", "oa.color.identity.signature.onCharcoal"),
                 S("Badge, never", "On an avatar or a favicon, or in a view with the wordmark or the hinge diagram"),
                 S("Print finishes", "A blind emboss on uncoated stock, matte red foil on Charcoal, or one color; chapter 25 sets the details")],
          files=[A + AMP_END[17][0], A + AMP_END[15][0], A + AMP[16], A + AMP[24],
                 A + BADGE["display"]],
          related=["12", "24", "25"],
          builders="Wrap the last word and B in one span that does not break, with <code>margin-left: 0.5em</code> on B, so B never starts a line alone. In 17 and 15 px text, put two drawings of B in that span and let a media query show one: the pixel fit for the text size, at its own size with <code>vertical-align: 0</code>, under <code>@media (resolution: 1dppx)</code>, and the 16 px master on every other screen, 1.25x and 1.5x screens included, where the fit's pixels fall between device pixels and its edges soften. At other text sizes, draw the 16 px master alone. Draw the 16 px master at 16/14 of the text's cap height, with the master's lowest row under the baseline. In Inter that is <code>height: 0.831em</code> and <code>vertical-align: -0.052em</code>, and those values hold for text up to 27 px. Both drawings use <code>currentColor</code>, so B takes the paragraph's ink. Place the badge from its display master only."),
        R("04.7", "Put B on a Charcoal tile for avatars and the app icon.",
          "Social avatars and the app icon show B alone on a Charcoal tile, a circle for avatars and a square for the app icon. The platform prints the account name beside an avatar, so the mark can be the ampersand alone. L8, the monogram, serves squares where the name must show, such as a tile in a partner's directory (Rule 03.7). Favicons use B's 16 px master with no tile.",
          "A feed often draws an avatar at 32 to 48 px. B's 24 px master still reads there, where any lettered mark would set its capitals under the 14 px floor. Charcoal is the default tile because it holds Pillar Red at 4.49 to 1, the strongest red of any approved surface, and stays visible on light and dark app themes.",
          "WCAG 2.2 SC 1.4.11; design judgment for the feed sizes",
          "Avatars and the app icon at true size: B on a Charcoal circle at 180, 64 and 32 px and on a Charcoal square at 180 and 64 px; the Newsprint, Prussian and one-color tiles; and the favicon on a light and a dark browser tab.",
          "A Newsprint circle in a white feed with no keyline. Its edge measures 1.41 to 1 against the page, so the tile fades and B floats.",
          tokens=["oa.component.avatar.tile", "oa.component.avatar.accent", "oa.component.appIcon.tile"],
          specs=[S("B's height", "58 percent of the tile"),
                 S("B's position", "Centered left to right by its box and raised 2 percent of the tile, because B's weight sits low in its box"),
                 S("Default tile", "Charcoal, for avatars and the app icon", "oa.component.avatar.tile"),
                 S("Light tile", "Newsprint with a 1 px Charcoal keyline, for dark app themes"), S("Prussian tile", "B in White"),
                 S("Upload", "A full-bleed square at 1080 px; platforms cut their own circle or corner"), S("Favicon", "B's 16 px master at 16 px, no tile")],
          files=[A + AMP["display"], A + AMP[16]],
          related=["23", "03", "27"],
          builders="Export one 1080 px square and let each platform reduce it; check it at 48 and 32 px before you upload."),
        R("04.8", "Crop a large B through the bottom edge at the right, and keep its beak inside.",
          "On a cover or a section opener, a large B may sink through the bottom edge at the right of the page, with 25 to 40 percent of its ink outside the frame and its beak inside. What stays inside reads as one letter, with no stroke cut off alone at the edge. It takes the surface's ink, never red, and stays clear of the text and out of the top-left corner, where reading starts.",
          "Readers start at the top left, so a crop there sits in the way of the title. At the bottom right it frames the page and points to the turn. Rule 05.3 gives red no job for a crop, so it takes the surface's ink, as the divider does.",
          "Design judgment; Rule 05.3",
          "A half-letter report cover at true size, 5.5 by 8.5 in, with B sunk through the bottom edge at the right and its beak inside the trim.",
          "The crop moved up behind the title. The title's letters cross B's strokes and lose their edge.",
          tokens=["oa.color.text.primary.onNewsprint"],
          specs=[S("Corner", "Bottom right"), S("Outside the frame", "25 to 40 percent of the glyph's ink"),
                 S("Inside the frame", "One piece: no stroke or fragment cut off from the letter at the trim"),
                 S("The beak", "Inside the trim, whole. The trim may take the tail and the foot of the bowl"),
                 S("Color", "The surface's ink, never red: Charcoal on Newsprint, Newsprint on Charcoal, White on Prussian", "oa.color.text.primary.onNewsprint"),
                 S("Text", "Clear of B's strokes by at least the body text's line height")],
          files=[A + AMP["display"]],
          related=["12", "24", "25"],
          builders="Place the display master in a frame with its overflow hidden, and move it until 25 to 40 percent of its ink sits outside and every part left inside the trim joins the rest of the letter, with no fragment alone at the edge."),
    ],
    "extras": [],
    "sources": ["Oath & Action Brand Guide, fifth edition, chapter 04 The Ampersand, \"Seal and emboss\". Quoted in Rule 04.6."],
}

# =========================================================================================== 08 The lockmark
# DR-110 and D2-325 to D2-327: the lockmark keeps four fixed places and codes nothing. Rules renumber from 08.1; the old
# 08.3 to 08.9, the codes table, the stages sheet and the composer leave the chapter.
CH08 = {
    "number": "08", "anchor": "lockmark", "title": "The lockmark", "part": "Foundations",
    # Apply 1, FE4-17: the contents page prints this line, so it says what the lockmark is
    "instruction": "Draw the lockmark, our mark of nine nodes, from its master, and place it only in its four fixed places.",
    "opener": {"specimen": "s-08-opener", "caption": "The lockmark in its four places at true size, each cropped to the part that holds it. Rule 08.2 sets the size for each place."},
    "intro": [
        "Democracy has a structure. The lockmark draws it as nine nodes joined by links, with the lever, a larger red node at bottom right, at the place where one change moves the rest. It signs our work in four fixed places: the masthead, the page header, the footer and the sign-off.",
        "Its drawing never changes, and it codes nothing. Chapter 11 sets how a tracker shows a bill's steps, and words name a series or a pillar.",
    ],
    "rules": [
        R("08.1", "Draw the lockmark from its master for its size, and keep its drawing fixed.",
          "The lockmark is a three by three grid of nodes joined around its edge and through its center, with the lever in signature red at bottom right. It has one drawing at two weights, a small one under 48 px and a display one from 48 px. Each weight has a pixel master for a 1x screen, which gives each CSS pixel one device pixel, and a smooth master for every denser screen and for print. On a 1x screen, place the 24 px master from 24 to 47 px and the 48 px master at 48 px. Every denser screen, such as a phone, takes the smooth small master from 24 to 47 px and the smooth display master from 48 px. The 16 px master serves 16 to 23 px on every screen, and the smooth display master serves every size from 49 px on a 1x screen, a social card's 96 px sign-off among them. In print, the smooth small master starts at 0.25 in and the smooth display master at 0.50 in. Each master keeps the nine nodes in the same order, their links and the lever at bottom right.",
          "At small sizes our fifth edition's single master lost its shape: at 24 px only 5 percent of its ink was solid, and at 16 px the lever became one pink pixel. The pixel masters set every node and link on whole pixels for a 1x screen and draw the lever one size up, so it still reads as the place where one change moves the rest. On a denser screen and in print a pixel master's steps show, so each weight also has a smooth master, with true circles on the same centers and links that grow with the mark and never fall under one device pixel. A reader then meets one drawing of the mark at every size.",
          "Our measurements, October to December 2026; the pixel masters approved by our founder and editor in November 2026 and the two smooth masters in December 2026",
          "The lockmark's construction at 240 px, then its masters at true size. First the smooth display master, at 120 px and at 96 px, a social card's sign-off. Then each pixel master beside the smooth master that serves its size on denser screens and in print: the 48 px master with the smooth display master, and the 24 px master with the smooth small master, then the 16 px master, which serves every screen. Last, the 48 px master on Charcoal and on Prussian.",
          "Our fifth edition's master scaled to 16 px beside the 16 px master. Its nodes shrink to the width of a link and the lever turns into a single pink pixel.",
          tokens=["oa.color.identity.signature.onNewsprint", "oa.color.palette.stone"],
          # Apply 3b (J4; C1, DR-492): six rows on the fifth edition's drawing left, and these eight stand in their place
          specs=[S("Lever", "Bottom right, signature red, in every master", "oa.color.identity.signature.onNewsprint"),
                 S("Links", "Stone, around the edge and through the center; 1 px wide in each pixel master and 1 unit wide in each smooth master", "oa.color.palette.stone"),
                 S("Smooth display master", "Field 48 units; node centers at 4.5, 23.5 and 42.5; nodes of radius 3.5; lever of radius 4.5. From 48 px on every denser screen, from 49 px on a 1x screen, at a social card's 96 px sign-off, and in print from 0.50 in"),
                 S("Smooth small master", "Field 24 units; node centers at 3.5, 11.5 and 19.5; nodes of radius 2.5; lever of radius 3.5. From 24 to 47 px on every denser screen, and in print from 0.25 in"),
                 S("16 px master", "Centers at 2.5, 7.5 and 12.5 px; 3 px nodes; 5 px lever; from 16 to 23 px on every screen"),
                 S("24 px master", "Centers at 3.5, 11.5 and 19.5 px; 5 px nodes; 7 px lever; from 24 to 47 px on a 1x screen"),
                 S("48 px master", "Centers at 4.5, 23.5 and 42.5 px; 7 px nodes; 9 px lever; at 48 px on a 1x screen"),
                 S("Print", "0.25 in at the smallest")],
          # Apply 3b (J5): the two smooth masters lead the line
          files=[A + LOCK["display"], A + LOCK["small"], A + LOCK[48], A + LOCK[24], A + LOCK[16]],
          related=["03", "05"],
          builders="The lockmark files read <code>--link</code> for the links and <code>--lever</code> for the lever. Leave the lever on the signature token; on Prussian, place the White file from <code>prussian/</code>. Place the 24 and 48 px masters on whole pixels, on a 1x screen alone, the 48 px master at exactly 48 px. On every denser screen and in print, place the smooth master for the size. Where one page serves both kinds of screen, carry both drawings and show one with a media query: the pixel master under <code>@media (resolution: 1dppx)</code> and the smooth master on every other screen, as the masthead does for the wordmark (Rule 03.6). Our fifth edition's display drawing and the earlier pixel files stay in the folder only as the record."),
        R("08.2", "Place the lockmark only in its four places, once in a view.",
          # Apply 2, B05 (FE1-02, FE9-01; DR-466): a social card's foot band carries the wordmark with the sign-off. DR-372
          # said ampersand B appears on no card; from this chat it stands on a card inside the wordmark, in signature red.
          # The main session's ruling of 16:36 UTC: the chart card takes no wordmark in this chat (its foot is the chart
          # kit's drawing, chat 17's), so the rule and its row say what that card prints in the wordmark's place
          "The lockmark signs four places: the masthead, the page header, the footer and the sign-off. Each place sets the lockmark's size, which this rule's specifications list, and draws the master made for that size and screen. A social card draws the smooth display master at 96 px and sets the wordmark to its left, so the name and the mark sign the card together. A chart's card, which the chart kit draws, prints \"Chart: Oath & Action\" in the wordmark's place. A view shows the lockmark once, so when a masthead and a footer share a view, the footer keeps it.",
          "A signature works by turning up in the same place at the same size, so a reader finds it without looking. Because each place draws the master made for its size and its screen, the four places read as one mark at the size each one sets. " + _thumb() + " Used as a bullet or scattered as decoration, the lockmark stops signing the page.",
          "Design judgment, approved by our founder and editor in November 2026",
          "The four places at true size, each with the size it sets: the masthead, a report's page header, two footers and the corner of a social card.",
          "The lockmark used as list bullets on a flyer, three lockmarks in one view, each one decoration.",
          tokens=["oa.color.identity.signature.onNewsprint"],
          # Apply 3b (J9, J10; C1, DR-492): each place by size and by screen
          specs=[S("Masthead", "L3 on screens from 48em, 768 px at the default text size, with the lockmark at 48 px (Rule 03.6). On a 1x screen, L3's masthead master: the 24 px wordmark master, 13 px of space and the lockmark's 48 px master. On every denser screen, in the email header and in print, L3's print master, which holds the lockmark's smooth display master at the same 2.18 cap heights (Rule 03.2)"),
                 S("Page header", "24 px beside the section label on report and slide pages, from the 24 px master on a 1x screen and the smooth small master on every denser screen; 0.25 in in print, from the smooth small master"),
                 S("Footer", "24 px, then 12 px of space and the tagline, on one line at the footer's left edge, at the foot of a page, an email or a letter, from the 24 px master on a 1x screen and the smooth small master on every denser screen and in print; 16 px at the right end of the source line on a chart exported alone, from the 16 px master on every screen. L6, the strip that closes a report, carries the smooth display master at L6's own proportion (Rule 03.2), and a page narrower than L6's 884 px closes with this footer"),
                 S("Sign-off", "Bottom right, inside the margin. On a social card, 96 px from the smooth display master; the wordmark stands to its left, in the foot band or on the lockmark's own row, 456 px wide or more, so a 360 px feed still draws it at L1's 152 px minimum (Rule 23.2), and a chart's card prints \"Chart: Oath & Action\" in its place (Rule 23.9). On a cover or poster, 48 px: the 48 px master on a 1x screen and the smooth display master on every denser screen. In print, 0.50 in from the smooth display master"),
                 S("Feed test", "A 1200 by 630 px card, reduced to 500 and 360 px wide, as a feed shows it, must keep a visible lockmark. On a light ground, such as Newsprint or White, each of its eight dark nodes keeps at least one near-black pixel (every color channel under 70), and the lever keeps at least four red pixels (red over 170, green and blue under 120). Reduce the card with Lanczos resampling, a common filter for shrinking images, and count each node's square plus 1 px on every side"),
                 S("Feed test, dark card", _feed_dark("rule")),
                 S("Feed test, our card", _feed() + ". " + _feed_dark("card")),
                 S("Once in a view", "When a masthead and a footer share one view, the footer keeps the lockmark and the masthead sets the wordmark alone"),
                 S("Never a control", "The lockmark is never a link, a button or a menu icon. Many apps use nine dots for a menu, so give the lockmark no pointer and no hover state, and draw no control near it with dots"),
                 S("Favicon", "Never the lockmark: favicons use ampersand B's 16 px master (Rule 03.4)")],
          files=[A + L3["masthead"], A + L3["print"], A + LOCK["display"], A + LOCK["small"], A + LOCK[48], A + LOCK[24], A + LOCK[16]],
          related=["03", "07", "14", "23"],
          builders="Pick the master by the size each place sets in the specifications and by the screen (Rule 08.1), and set a pixel master on whole pixels. A picture made at twice its size, such as an email's image or a slide, counts as a denser screen. On a 1x screen the masthead places L3's masthead master, which holds the lockmark already, and on every denser screen and in print it places L3's print master. Run the feed test on every new template for a social card, on the file you will upload, before it ships. We run the test on the card in the identity proofs with a script of our own, and the asset package will carry a copy of that script that takes any card. Until then, ask the editor to run it on yours."),
        R("08.3", "Let the lockmark code nothing.",
          "Draw the lockmark the same in every place, with no node lit, dimmed, moved or added. It never shows how far a bill has moved, which series a piece belongs to or which pillar a piece serves. Each of those jobs has its own sign: chapter 11 numbers a bill's steps, the kicker names a series in words (Rule 01.21), and a pillar takes its icon with its word beside it.",
          "One drawing with one job is easy to learn. Our fifth edition used the same nine nodes to code a bill's stage, a series, a pillar and a kind of content, and a reader could not tell which code a grid carried, or whether the mark in the masthead meant anything at all. Numbers and words do those jobs better, because a reader can say \"step 4 of 6\" out loud and words survive gray print.",
          "Design judgment, approved by our founder and editor in November 2026",
          "A bill in a tracker list as Rule 11.5 draws it, at true size on a 358 px phone column: six numbered steps, the fourth marked as the step the bill is at, with the step in words beside them. No lockmark sits in the row.",
          "The same bill drawn on the lockmark's nine nodes, four of them filled to show progress. Nine nodes cannot count six steps, a reader has to decode the filled ones, and the mark that signs our pages changes from bill to bill.",
          specs=[S("Drawing", "The same in every place and from every master: nine nodes in the same three by three order, their links around the edge and through the center, and the red lever at bottom right. The small masters draw the nodes and the lever heavier for their size than the display masters, so only the weight changes (Rule 08.1)"),
                 S("A bill's progress", "Numbered steps with the step in words; Rule 11.5"),
                 S("A series", "Its name in words in the kicker; Rule 01.21"),
                 S("A pillar", "Its icon with its word beside it; chapter 09"),
                 S("Patterns", "None; the lockmark always appears whole")],
          related=["11", "01", "09"],
          builders="Take the grid out of any template that used it for a tracker, a series, a pillar or a state, and take each job from the chapter that now holds it. Chapter 11 sets the tracker's steps, their sizes and their words, and Rule 11.5 sets them in lists."),
    ],
    "extras": [],
    "sources": ["\"Democracy has a structure.\" is the lockmark's explanatory line, approved by Dustin Cathcart in October 2026."],
}

CHAPTERS = [CH03, CH04, CH08]

_PROSE = ("instruction", "title", "rule", "caption", "builders", "label", "value", "text", "basis")


def _smarten(o, key=None):
    if isinstance(o, dict):
        return {k: (_smarten(v, k) if k not in ("specimen", "token", "id", "files", "tokens", "related", "anchor", "number", "part", "after_rule") else v) for k, v in o.items()}
    if isinstance(o, list):
        return [_smarten(v, key) for v in o]
    if isinstance(o, str) and key in _PROSE + ("intro", "sources"):
        return smart(o)
    return o


CHAPTERS = [_smarten(c) for c in CHAPTERS]


def specimens_used(ch):
    out = []
    for r in ch["rules"]:
        for k in ("correct", "failure", "corrective"):
            if r.get(k):
                out.append(r[k]["specimen"])
    out += [x["specimen"] for x in ch.get("extras", [])]
    op = ch.get("opener")                 # stage C: a chapter's opener figure (D2-1134); from Gate 2's fix pass a
    if op:                                # specimen id or {"specimen", "caption"}
        out.append(op if isinstance(op, str) else op["specimen"])
    return out
