"""Apply 3, the identity candidates in their real places: the board's pictures of today beside built.

"Built" means built in a scratch copy of the project with the candidates placed there by
apply3_identity_land.py --mode scratch (the brief's rule 9): the kit's own renderers drew the card, the brief, the email,
the home page and the video frame, and the identity chain drew the guide's plates. "Today" is the same export at the
commit this chat started on, and the same plate drawn by the same chain from today's masters.

  python3 -I work/build/scripts/apply/apply3_identity_places.py <scratch> --jobs     write the phone masthead's capture jobs
  python3 -I work/build/scripts/apply/apply3_identity_places.py <scratch>            cut the pictures into work/boards/apply-3/img/

<scratch> holds kit/exports/ (the scratch kit build), cap/ (the captures) and sheets/. It writes pictures and
identity-shots.json, and the measures file 20261215_Places-Measures.json. Nothing under work/build/ is written.
"""
import json
import pathlib
import re
import sys

from PIL import Image, ImageChops

HERE = pathlib.Path(__file__).resolve()
ROOT = HERE.parents[4]
sys.path.insert(0, str(HERE.parent))
import apply3_identity_lib as L  # noqa: E402

IMG = ROOT / "work/boards/apply-3/img"
SHOTS = ROOT / "work/boards/apply-3/identity-shots.json"
MEAS = ROOT / "work/boards/apply-3/candidate-masters/measures"
S = pathlib.Path(sys.argv[1]).resolve()
START = S.parents[1] / "start/oath-and-action-v6-brand-guide/work/build/exports/phase-4"
NEW = S / "kit/exports"
CAP = S / "cap"
D = "20261215"
shots, M = {}, {}


def save(im, name, scale, source, note=""):
    IMG.mkdir(parents=True, exist_ok=True)
    f = IMG / f"{D}_{name}.webp"
    im = im.convert("RGB")
    im.save(f, "WEBP", lossless=True, quality=100, method=6)
    shots[f.name] = {"width": im.width, "height": im.height, "device_scale": scale, "source": source, "note": note}
    return f.name


def inner(name):
    """A candidate's drawing without its svg wrapper and title, and its viewBox."""
    s = (L.OUT / f"{D}_{name}-Candidate.svg").read_text()
    vb = re.search(r'viewBox="([^"]+)"', s).group(1)
    body = re.sub(r"<title>[\s\S]*?</title>", "", s)
    body = re.sub(r"^<svg[^>]*>|</svg>\s*$", "", body.strip())
    return body, vb


def jobs():
    page = str(NEW / "20261121_Web-Home-Page.html")
    wm24, _ = inner("Wordmark-24px")
    wm16, _ = inner("Wordmark-16px")
    disp, vb = inner("Wordmark-Display")
    swap_small = (f"(() => {{ const a = document.querySelector('.oa-masthead-wm--24'), b = document.querySelector('.oa-masthead-wm--16');"
                  f" a.innerHTML = {json.dumps(wm24)}; b.innerHTML = {json.dumps(wm16)}; }})()")
    # B30, the accessibility lead's R11 form: a third drawing from the display master, shown alone on a denser screen
    add_dense = (f"(() => {{ const a = document.querySelector('.oa-masthead-wm--24'); const d = a.cloneNode(false); d.setAttribute('class', a.getAttribute('class').replace('--24', '--d'));"
                 f" d.setAttribute('viewBox', {json.dumps(vb)}); d.setAttribute('height', '24'); d.setAttribute('width', String(24 * 978.31 / 108)); d.innerHTML = {json.dumps(disp)};"
                 f" a.after(d); const st = document.createElement('style');"
                 f" st.textContent = '.ws .oa-masthead-wm--d{{display:none}} @media (min-resolution:1.5dppx){{.ws .oa-masthead-wm--24,.ws .oa-masthead-wm--16{{display:none!important}}.ws .oa-masthead-wm--d{{display:block}}}} @container ws (min-width: 48em){{.ws .oa-masthead-wm--d{{display:none!important}}}} @container ws (max-width: 24.374em){{.ws .oa-masthead-wm--d{{height:16px;width:auto}}}}';"
                 f" document.head.appendChild(st); }})()")
    names = ("(() => { const l = document.querySelector('.oa-masthead-home'); const all = [...l.querySelectorAll('svg[role=\"img\"]')];"
             " const shown = all.filter((s) => s.getClientRects().length > 0);"
             " return { named_drawings_in_the_home_link: all.length, displayed: shown.length, names_of_the_displayed: shown.map((s) => s.getAttribute('aria-label')),"
             " classes_of_the_displayed: shown.map((s) => s.getAttribute('class')),"
             " hidden_by_display_none: all.filter((s) => getComputedStyle(s).display === 'none').length, link_text: l.textContent.trim() }; })()")
    J = []
    clip = lambda w: {"x": 0, "y": 0, "width": w, "height": 64}
    for w, k, tag, pre in ((390, 1, "today", None), (390, 2, "today", None), (360, 2, "today", None), (390, 1, "c2", swap_small),
                           (390, 2, "b30", add_dense), (360, 2, "b30", add_dense), (390, 1, "b30", add_dense), (1440, 2, "b30", add_dense)):
        j = {"html": page, "width": w, "height": 800, "scale": k, "shots": [{"out": str(CAP / f"home-{w}-{tag}-{k}x.png"), "clip": clip(min(w, 480))}],
             "eval": names, "eval_out": str(CAP / f"home-{w}-{tag}-{k}x-names.json")}
        if pre:
            j["pre"] = pre
        J.append(j)
    J.append({"html": page, "width": 390, "height": 800, "scale": 2, "media": "print", "pre": add_dense, "shots": [], "eval": names, "eval_out": str(CAP / "home-390-b30-print-names.json")})
    (S / "sheets/jobs-home.json").write_text(json.dumps(J, indent=1))
    print(f"{len(J)} jobs")


def pair(fname, box, name, scale, what, zoom=None):
    """One region of an export, today and built, each at its own pixels (and enlarged if zoom is given)."""
    a = Image.open(START / fname).convert("RGB")
    b = Image.open(NEW / fname).convert("RGB")
    d = ImageChops.difference(a, b)
    M[name] = {"export": fname, "region_shown": list(box), "box_of_all_changed_pixels": list(d.getbbox()) if d.getbbox() else None}
    for im, side in ((a, "Today"), (b, "Proposed")):
        c = im.crop(box)
        save(c, f"{name}-{side}", scale, f"{fname}, the box {box}", what)
        if zoom:
            save(c.resize((c.width * zoom, c.height * zoom), Image.NEAREST), f"{name}-Hard-Pixels-{side}", scale, f"{fname}, the box {box}, each pixel {zoom} times", what)


def cut():
    # the card's sign-off: the 96 px lockmark at the bottom right of the 1080 px card
    pair("20261128_X-Post-Laws-By-Congress-1080x1350.png", (860, 1140, 1060, 1320), "C1-Card-Sign-Off", 1, "the sign-off, 96 px, on the X card", zoom=3)
    pair("20261128_X-Post-Laws-By-Congress-1080x1350.png", (0, 1040, 1080, 1350), "C1-Card-Foot", 1, "the card's foot, with the wordmark and the sign-off")
    # the brief: the cover's lockup (L3's print lockup), a running head's lockmark, page 20's strip; proofs are 2 px to the CSS px
    pair("20261205_Research-Brief-01-Page-01-Proof-1632x2112.png", (80, 80, 760, 230), "C1-Brief-Cover-Lockup", 2, "the cover's lockup, L3 from its print master")
    pair("20261205_Research-Brief-01-Page-05-Proof-1632x2112.png", (80, 70, 760, 180), "C1-Brief-Running-Head", 2, "a running head, with the lockmark at 18 pt")
    pair("20261205_Research-Brief-01-Page-19-Proof-1632x2112.png", (0, 1640, 1632, 1910), "C1-Brief-Closing-Strip", 2, "the brief's closing strip, L6, on page 19")
    pair("20261205_Research-Brief-01-Page-20-Proof-1632x2112.png", (0, 100, 1632, 800), "C4-Brief-Back-Cover", 2, "the brief's back cover, with ampersand B's display master")
    # the email: the masthead picture and the footer's lockmark, each made at twice size
    pair("20261128_Email-Masthead-L3-564x96.png", (0, 0, 564, 96), "C2-Email-Masthead", 2, "the email's masthead picture, 282 by 48 px at twice size")
    pair("20261128_Email-Footer-Lockmark-48x48.png", (0, 0, 48, 48), "C1-Email-Footer-Lockmark", 2, "the email footer's lockmark, 24 px at twice size", zoom=6)
    # the home page's masthead at 1440 px (L3's masthead master, on a 1x capture)
    pair("20261121_Web-Home-Page-1440-Light.png", (0, 0, 720, 100), "C2-Home-Masthead-1440", 1, "the home page's masthead at 1440 px, its left half", zoom=None)
    pair("20261121_Web-Home-Page-1440-Light.png", (56, 14, 356, 86), "C2-Home-Masthead-1440-Lockup", 1, "L3 in the masthead", zoom=4)
    # the upright end frame
    pair("20261210_Video-End-Frame-Clean-1080x1920.png", (0, 880, 1080, 1280), "C4-Upright-End-Frame-Lockup", 1, "the upright end frame, the band that holds the marks")
    # the phone masthead: today, with C2's 24 px master on a 1x screen, and with B30's display master on a denser screen
    for f, name, k, what in (("home-390-today-1x", "C2-Home-Masthead-390-1x-Today", 1, "the home page at 390 px on a 1x screen"),
                             ("home-390-c2-1x", "C2-Home-Masthead-390-1x-Proposed", 1, "the same, the 24 px wordmark swapped in the open page"),
                             ("home-390-today-2x", "B30-Phone-Masthead-390-2x-Today", 2, "the home page at 390 px on a 2x screen"),
                             ("home-390-b30-2x", "B30-Phone-Masthead-390-2x-Proposed", 2, "the same with the display master, added in the open page"),
                             ("home-360-today-2x", "B30-Phone-Masthead-360-2x-Today", 2, "the home page at 360 px on a 2x screen"),
                             ("home-360-b30-2x", "B30-Phone-Masthead-360-2x-Proposed", 2, "the same with the display master, added in the open page")):
        p = CAP / f"{f}.png"
        if p.exists():
            save(Image.open(p), name, k, f.replace("home-", "the scratch build's home page, "), what)
    # B30: the wordmark at 16, 20 and 24 px tall between 1x and 2x: each size cut to its own box, each device pixel three
    # times, so no picture is wider than the board's column and none is scaled (the creative director's M3)
    cells = json.loads((CAP / "b30-cells.json").read_text())
    for k, kn, sc in (("125", "1-25", 1.25), ("15", "1-5", 1.5), ("2", "2", 2.0)):
        for bid, word in (("t", "Pixel-Masters-Today"), ("c", "Pixel-Masters-Proposed"), ("d", "Display-Master")):
            p = CAP / f"b30-np-{bid}-{k}x.png"
            if not p.exists():
                continue
            im = Image.open(p).convert("RGB")
            for (x, y, w, h), px in zip(cells[f"b30-np-{bid}"], (16, 20, 24)):
                c = im.crop((round(x * sc), round(y * sc), round((x + w) * sc), round((y + h) * sc)))
                save(c.resize((c.width * 3, c.height * 3), Image.NEAREST), f"B30-Wordmark-{px}px-At-{kn}-Hard-Pixels-{word}", sc,
                     f"b30 sheet at {sc:g} device pixels to the CSS pixel, the {px} px cell, each device pixel three times")
        # C1: the lockmark at 24 and 48 px between 1x and 2x, the pixel master beside the smooth one, each device pixel four times
        for bid, word in (("px", "Pixel-Masters"), ("sm", "Smooth-Masters")):
            p = CAP / f"c1x-np-{bid}-{k}x.png"
            if p.exists() and k != "2":
                im = Image.open(p).convert("RGB")
                save(im.resize((im.width * 4, im.height * 4), Image.NEAREST), f"C1-Lockmark-24-And-48px-At-{kn}-Hard-Pixels-{word}", sc,
                     f"b30 sheet at {sc:g} device pixels to the CSS pixel, the lockmark at 24 and 48 px, each device pixel four times")
    # B30: the avatar tile, today (the starting commit's export) beside built (the working tree's, by Engineer V in stage 1)
    av = "20261128_Avatar-Ampersand-B-Charcoal-Tile-1080x1080.png"
    built = ROOT / "work/build/exports/phase-4" / av
    if built.exists():
        a, b = Image.open(START / av).convert("RGB"), Image.open(built).convert("RGB")
        d = ImageChops.difference(a, b).getbbox()
        M["B30 avatar tile"] = {"export": av, "box_of_changed_pixels": list(d) if d else None}
        for im, side in ((a, "Today"), (b, "Built")):
            name = save(im, f"B30-Avatar-Tile-1080-{side}", 1, f"{av}, {'the starting commit' if side == 'Today' else 'the working tree'}")
            shots[name]["reduce"] = 2
    names = {}
    for f in sorted(CAP.glob("home-*-names.json")):
        names[f.stem.replace("-names", "")] = json.loads(f.read_text())
    M["R11, the home link's drawings"] = names
    # the guide's plates, today and with the candidates, from the identity chain's own preview
    for spec, dec in (("s-08-opener", "C1"), ("s-08-1-correct", "C1"), ("s-08-2-correct", "C1"), ("s-03-6-correct", "C2"), ("s-03-opener", "C2"), ("s-03-1-correct", "C4"),
                      ("s-03-lockups", "C3"), ("s-03-l6", "C3"), ("s-04-1-correct", "C4"), ("s-04-5-correct", "C5"), ("s-04-3-correct", "C6"), ("s-04-opener", "C6")):
        nm = "-".join(w.title() for w in spec.split("-"))
        for k in (1, 2):
            pt, pp = CAP / f"plate-{spec}-today-{k}x.png", CAP / f"plate-{spec}-proposed-{k}x.png"
            if not (pt.exists() and pp.exists()):
                continue
            a, b = Image.open(pt).convert("RGB"), Image.open(pp).convert("RGB")
            save(a, f"{dec}-Guide-Plate-{nm}-{k}x-Today", k, f"the identity chain's preview, plate {spec}, today's masters")
            save(b, f"{dec}-Guide-Plate-{nm}-{k}x-Proposed", k, f"the identity chain's preview, plate {spec}, the candidates in a scratch copy")
            if k == 1:
                d = ImageChops.difference(a, b) if a.size == b.size else None
                M[f"plate {spec} at 1x"] = {"size_today": list(a.size), "size_proposed": list(b.size), "box_of_changed_pixels": list(d.getbbox()) if (d and d.getbbox()) else None}
    # T1: the heading of Rule 12.2's mock report page, today
    p = CAP / "plate-s-12-watermark-correct-today-2x.png"
    if p.exists():
        im = Image.open(p).convert("RGB")
        save(im.crop((48, 170, 760, 420)), "T1-Rule-12-2-Mock-Page-Heading-2x-Today", 2, "the identity chain's preview at the starting commit, plate s-12-watermark-correct, the mock report page's kicker and heading")
    MEAS.mkdir(parents=True, exist_ok=True)
    (MEAS / f"{D}_Places-Measures.json").write_text(json.dumps(M, indent=1))
    old = json.loads(SHOTS.read_text()) if SHOTS.exists() else {}
    old.update(shots)
    SHOTS.write_text(json.dumps(old, indent=1))
    print(f"{len(shots)} pictures written")
    for k, v in M.items():
        print(k, json.dumps(v)[:300])


if __name__ == "__main__":
    jobs() if "--jobs" in sys.argv else cut()
