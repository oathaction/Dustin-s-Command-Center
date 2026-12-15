"""Apply 3, the identity designer's shared helpers (December 15, 2026).

Every drawing these scripts write is a CANDIDATE in work/boards/apply-3/candidate-masters/, titled as a proposal. Nothing
here writes under work/build/assets/: the locked identity stays in force until Dustin Cathcart answers by name (DR-467,
the brief's rule 9). Run with python3 -I from the project folder.

  paths    parse(d) -> a list of subpaths, each a list of (command, [numbers]) with absolute commands as the masters
           write them (M L H V C Q A Z); write(subpaths) -> the d string, numbers trimmed as the masters trim them
  files    master(rel) reads work/build/assets/identity/<rel>; candidate(name, svg) writes the candidate file;
           prussian(svg) makes the all-White twin the way p2_prussian.py's files are made (every fill #FFFFFF)
"""
import html
import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parents[4]
ASSETS = ROOT / "work/build/assets"
ID_DIR = ASSETS / "identity"
OUT = ROOT / "work/boards/apply-3/candidate-masters"
DATE = "20261215"
PROPOSAL = ("Candidate of December 15, 2026, a proposal. Not a master: the approved masters stay in force until "
            "Dustin Cathcart answers by name")

NUM = re.compile(r"[-+]?(?:\d+\.?\d*|\.\d+)(?:[eE][-+]?\d+)?")
ARGS = {"M": 2, "L": 2, "H": 1, "V": 1, "C": 6, "Q": 4, "A": 7, "Z": 0}


def parse(d):
    """A path's d string as subpaths of (command, numbers). Absolute commands only, as every identity master is written;
    an implicit repeat after M is a line, as SVG reads it."""
    subs, cur = [], None
    for m in re.finditer(r"([MLHVCQAZmlhvcqaz])([^MLHVCQAZmlhvcqaz]*)", d):
        c, body = m.group(1), m.group(2)
        if c != c.upper():
            raise ValueError(f"relative command {c!r}: the identity masters use absolute commands")
        nums = [float(x) for x in NUM.findall(body)]
        n = ARGS[c]
        if c == "Z":
            cur.append(("Z", []))
            continue
        if n == 0 or len(nums) % n:
            raise ValueError(f"{c} with {len(nums)} numbers")
        for i in range(0, len(nums), n):
            cc = c if not (c == "M" and i) else "L"
            if cc == "M":
                cur = []
                subs.append(cur)
            cur.append((cc, nums[i:i + n]))
    return subs


def fmt(v, places=3):
    s = f"{v:.{places}f}".rstrip("0").rstrip(".")
    return "0" if s in ("-0", "") else s


def write(subs, places=3):
    out = []
    for sp in subs:
        for c, a in sp:
            out.append(c + " ".join(fmt(v, places) for v in a))
    return "".join(out)


def points(sp):
    """Every on-curve and off-curve point of a subpath, in order, with H and V resolved (for boxes and matching)."""
    pts, x, y = [], 0.0, 0.0
    for c, a in sp:
        if c in ("M", "L"):
            x, y = a
            pts.append((x, y))
        elif c == "H":
            x = a[0]
            pts.append((x, y))
        elif c == "V":
            y = a[0]
            pts.append((x, y))
        elif c in ("C", "Q"):
            for i in range(0, len(a), 2):
                pts.append((a[i], a[i + 1]))
            x, y = a[-2], a[-1]
        elif c == "A":
            x, y = a[5], a[6]
            pts.append((x, y))
    return pts


def segments(sp):
    """A subpath as drawing segments with their start points: (command, start, numbers)."""
    segs, x, y, sx, sy = [], 0.0, 0.0, 0.0, 0.0
    for c, a in sp:
        if c == "M":
            x, y = a
            sx, sy = x, y
            segs.append((c, (x, y), a))
            continue
        segs.append((c, (x, y), a))
        if c == "L":
            x, y = a
        elif c == "H":
            x = a[0]
        elif c == "V":
            y = a[0]
        elif c in ("C", "Q"):
            x, y = a[-2], a[-1]
        elif c == "A":
            x, y = a[5], a[6]
        elif c == "Z":
            x, y = sx, sy
    return segs


def flatten(sp, steps=24):
    """A subpath as a polygon, each curve cut into `steps` chords (for areas, boxes and distances)."""
    poly = []
    for c, (x0, y0), a in segments(sp):
        if c == "M":
            poly.append((a[0], a[1]))
        elif c == "L":
            poly.append((a[0], a[1]))
        elif c == "H":
            poly.append((a[0], y0))
        elif c == "V":
            poly.append((x0, a[0]))
        elif c == "C":
            x1, y1, x2, y2, x3, y3 = a
            for i in range(1, steps + 1):
                t = i / steps
                u = 1 - t
                poly.append((u ** 3 * x0 + 3 * u * u * t * x1 + 3 * u * t * t * x2 + t ** 3 * x3,
                             u ** 3 * y0 + 3 * u * u * t * y1 + 3 * u * t * t * y2 + t ** 3 * y3))
        elif c == "Q":
            x1, y1, x2, y2 = a
            for i in range(1, steps + 1):
                t = i / steps
                u = 1 - t
                poly.append((u * u * x0 + 2 * u * t * x1 + t * t * x2, u * u * y0 + 2 * u * t * y1 + t * t * y2))
        elif c == "A":
            poly.append((a[5], a[6]))
    return poly


def box(sp):
    p = flatten(sp)
    xs, ys = [q[0] for q in p], [q[1] for q in p]
    return min(xs), min(ys), max(xs), max(ys)


def move(sp, dx=0.0, dy=0.0, sx=1.0, sy=None, ox=0.0, oy=0.0):
    """A subpath scaled about (ox, oy) and then moved. H and V stay H and V."""
    sy = sx if sy is None else sy
    out = []
    for c, a in sp:
        if c in ("M", "L"):
            out.append((c, [(a[0] - ox) * sx + ox + dx, (a[1] - oy) * sy + oy + dy]))
        elif c == "H":
            out.append((c, [(a[0] - ox) * sx + ox + dx]))
        elif c == "V":
            out.append((c, [(a[0] - oy) * sy + oy + dy]))
        elif c in ("C", "Q"):
            out.append((c, [((v - ox) * sx + ox + dx) if i % 2 == 0 else ((v - oy) * sy + oy + dy) for i, v in enumerate(a)]))
        elif c == "A":
            out.append((c, [a[0] * sx, a[1] * sy, a[2], a[3], a[4], (a[5] - ox) * sx + ox + dx, (a[6] - oy) * sy + oy + dy]))
        else:
            out.append((c, []))
    return out


def master(rel):
    return (ID_DIR / rel).read_text()


def title_of(svg):
    """A file's title, unescaped."""
    m = re.search(r"<title>([\s\S]*?)</title>", svg)
    return html.unescape(m.group(1)) if m else ""


def retitle(svg, title):
    """Set a file's title from plain words."""
    t = html.escape(title, quote=False).replace("'", "&#x27;")
    if "<title>" in svg:
        return re.sub(r"<title>[\s\S]*?</title>", lambda _m: f"<title>{t}</title>", svg, count=1)
    return re.sub(r"(<svg\b[^>]*>)", lambda m: m.group(1) + f"<title>{t}</title>", svg, count=1)


def prussian(svg):
    """The all-White twin, as the files in prussian/ are made: every paint White, the title saying so."""
    s = re.sub(r'fill="(?:currentColor|var\([^"]*\)|#[0-9A-Fa-f]{6})"', 'fill="#FFFFFF"', svg)
    s = re.sub(r'stroke="(?:currentColor|var\([^"]*\)|#[0-9A-Fa-f]{6})"', 'stroke="#FFFFFF"', s)
    t = title_of(s)
    return retitle(s, t + ". Treatment D for Prussian: one color, White")


def candidate(name, svg):
    """Write one candidate. `name` is the middle of the file name: 20261215_<name>-Candidate.svg."""
    assert "Candidate of December 15, 2026, a proposal" in svg, name
    OUT.mkdir(parents=True, exist_ok=True)
    f = OUT / f"{DATE}_{name}-Candidate.svg"
    f.write_text(svg)
    return f


def d_list(svg):
    """Every path of a file as (whole tag, d string), in order."""
    return [(m.group(0), m.group(1)) for m in re.finditer(r'<path\b[^>]*?\sd="([^"]*)"[^>]*/?>', svg)]
