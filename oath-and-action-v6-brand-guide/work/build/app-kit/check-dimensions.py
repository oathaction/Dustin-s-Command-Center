"""Check every application export against the platform specifications table, and print a pass or fail per file.

Usage:
  python3 -I work/build/app-kit/check-dimensions.py [--exports DIR] [--specs PATH] [--json OUT]
  python3 -I work/build/app-kit/check-dimensions.py --self-test

Reads:
  work/build/exports/phase-4/*_Phase-4-Exports-Manifest.json   the newest one, written by `oa-app.mjs export`: one entry
                     per file, {"file", "spec", "platform", "format", ...}, where "platform" is a row id in the table
  work/research/20261121_Platform-Specifications.json   the research lead's table (DR-292): each row's width, height,
                     unit, aspect, max_bytes, bleed and "match" (exact, min, max or ratio)

Checks, per file:
  PNG     its pixel width and height against the row: exact, at least (min), at most (max), or the ratio alone (ratio);
          a side the row leaves null is not checked, and its aspect is checked where it is set; its bytes under max_bytes
  PDF     every page's trim box (TrimBox, else MediaBox) against the row's size in inches, to 0.01 in; where the row
          states a bleed, the media box and bleed box are the trim size plus the bleed on each side and the trim box sits
          the bleed in from each edge; every font embedded; its bytes under max_bytes
  ICO     (chat 11) every image inside it is square; the row's size is among them; the entry's "sizes" are exactly the
          sizes inside (the row's studio choice for favicon.ico: 16, 32 and 48 px)
  SVG     (chat 11) a square viewBox for a 1:1 row, and a title and a desc, as every standalone SVG export carries
  HTML    (chat 11) a working page: a doctype, <html lang>, a <title>, the viewport meta, and, for a row with a width, the
          entry's "width" equal to it; the page's own pixels are checked through its PNG captures
  TXT     (chat 13b, Engineer S) an email's plain-text part (AL-31): UTF-8; no line that is a run of symbols; no
          paragraph wrapped by hand (a line that ends mid-sentence and runs into the next); and, where the HTML part sits
          beside it under the same name, every address the HTML links appears in it
  PNG     (chat 13b) a row whose "match" is "max" and whose sides are equal reads as "no taller than wide" too
          (substack.post_chart: Substack crops a taller full-width image to 1:1); an entry with no row names its studio
          size in "expect" (the report page's proof, and since chat 13b the working email's images, until a row exists)
  VTT/SRT (chat 14, Engineer V; AL-57) a caption file and its pair, written from one cue list: UTF-8; a WebVTT file
          opens "WEBVTT"; SubRip cues numbered from 1 with "00:00:00,000" times; the two files hold the same words and times;
          each cue one or two lines of at most the entry's "chars"; each cue 1 to 7 seconds at 20 characters a second or
          fewer; no cue overlaps the next; no cue settings after a WebVTT time
  PDF     (chat 14) a row in px (linkedin.document): every page the row's size at 96 px to the inch (0.75 pt a px), one
          page size; with "tagged" in the entry, AL-67's points pypdf can read: /MarkInfo /Marked true, a structure tree
          with a Figure that carries /Alt, /Lang en, /Title equal to the entry's "title", /DisplayDocTitle true, no
          encryption, the entry's page count, and each of the entry's "words" found in the text in order, in any case and
          with any apostrophe (a label's capitals are a style, and their apostrophe extracts as U+02BC)
  STILL   (chat 14) an entry marked "still" is a frame of a video: its size is checked against the video's row, and the
          row's formats (mp4, mov) name the video file, not the still; a "max" row whose aspect names two shapes
          ("16:9 or 9:16", linkedin.video) takes either orientation
  JPG/WEBP (chat 14) a photo for a row that takes JPEG or WebP (tiktok.photo): checked as a PNG is
  RATIO   (chat 14b, PR-S3) a "min" row keeps its ratio, as the table's contract says ("this size or larger, same ratio"):
          where the row names an aspect, the export's width to height is checked against it, whatever sides the row sets. A
          min row that names no aspect states no ratio (substack.welcome_image's "600×600 px or larger", substack.cover),
          and the research lead leaves its aspect empty for that reason, so its ratio is not checked
  PACE    (Apply 2, Engineer M; B32, Rule 16.11's row "Pace") a caption file whose entry names a "pace": the script's
          spoken words a minute across the video, from 0 to the last cue's end, at or under its "words_a_minute" (160,
          the low end of the BBC Subtitle Guidelines' 160 to 180), and each cue on screen its "seconds_a_word" (0.3) or
          longer for each spoken word. A numeral counts as the words a voice says ("47.7 percent" is four); a speaker's
          name set before a cue's words is not spoken. The kit writes the entry's pace from the content file.
          (Apply 3, DR-487) Where the pace names "seconds" or "spoken_words", the last cue ends at or before the one and
          the script holds the other or fewer (A38: 69 seconds and 183 spoken words)
  TIERS   (Apply 2; the accessibility lead's R30) this check reads no word's size. The kit holds every word of a video
          frame to the tiers of AL-55 inside its build (renderers/video-frame.mjs, dd4_word_faults), with one row of
          its own there: The end frame's place line: 36 px upright, 40 px wide (DR-466)
  LAYER   (Apply 2, Engineer M; FE7-12) an entry marked "alpha" is one part of a video frame on a clear ground, to lay
          over footage: the PNG carries an alpha channel, some of it is clear and some of it is drawn
  CLEAN   (Apply 2; FE7-12) an entry with "clean_of" is a frame with no caption drawn, for the edit: the captioned frame
          it names is in the folder, and the two are one size
  ICS     (Apply 2; Engineer W's request, B09) a calendar file, as RFC 5545 sets one: UTF-8; every line ends CRLF and
          none runs past 75 octets; it opens BEGIN:VCALENDAR and closes END:VCALENDAR; it holds VERSION:2.0, a PRODID and
          one VEVENT with a UID, a DTSTAMP, a DTSTART and a SUMMARY
A file the manifest names that is missing, a row id the table lacks, or a format the row does not list, fails.
Chat 14b (PR-S3): each line names the row's status and basis after its size (read, search-result, not-found or measured;
platform or studio-choice), so a pass against a figure the studio chose, or could not find, reads as one; the last line counts
them. A fault a decision has set aside waits in WAIVERS below, named by the row, the file and the decision: the file prints
"PASS with waiver" and the waiver's words, and fails on any other fault.
Exit 0 when every file passes, 1 otherwise.
"""
import argparse
import json
import re
import sys
from fractions import Fraction
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
EXPORTS = ROOT / "work/build/exports/phase-4"
SPECS = ROOT / "work/research/20261121_Platform-Specifications.json"
PT = 72.0
TOL_IN = 0.01

# Chat 14b (PR-S3): faults a decision has set aside, each named. "fault" is the start of the fault's words it waives; any other
# fault still fails the file.
WAIVERS = [
    {"platform": "substack.wordmark", "file": "*_Substack-Wordmark-3180x288.png", "fault": "the ratio is",
     "why": "D4-717: the 3,180 by 288 px shape design director 2 ruled waits on RL13b2-4's upload test at Phase 4 board 2"},
]


def ratio(s):
    """'4:5' -> Fraction(4, 5); '1.91:1' -> 1.91; None for no aspect."""
    if not s:
        return None
    m = re.fullmatch(r"\s*([\d.]+)\s*:\s*([\d.]+)\s*", str(s))
    if not m:
        return None
    a, b = float(m.group(1)), float(m.group(2))
    return a / b if b else None


def side_ok(got, want, match):
    if want is None:
        return True
    if match == "min":
        return got >= want
    if match == "max":
        return got <= want
    if match == "ratio":
        return True
    return got == want


def check_png(path, row):
    from PIL import Image
    faults, facts = [], {}
    with Image.open(path) as im:
        w, h = im.size
        facts.update(width=w, height=h, mode=im.mode)
    if row.get("unit") not in (None, "px"):
        faults.append(f"the row is in {row.get('unit')}, and a PNG is checked in px")
        return faults, facts
    m = row.get("match") or "exact"
    # chat 14: a max row whose aspect names both shapes ("16:9 or 9:16") holds a picture of either orientation
    if m == "max" and " or " in str(row.get("aspect") or "") and row.get("width") and row.get("height") and h > w and row["width"] > row["height"]:
        row = {**row, "width": row["height"], "height": row["width"]}
    for side, got, want in (("width", w, row.get("width")), ("height", h, row.get("height"))):
        if not side_ok(got, want, m):
            word = {"min": "at least", "max": "at most"}.get(m, "exactly")
            faults.append(f"{side} is {got} px; the row wants {word} {want} px")
    if m == "max" and row.get("width") and row.get("width") == row.get("height") and h > w:
        faults.append(f"{w} by {h} px is taller than wide; the row keeps a picture no taller than wide")
    r = ratio(row.get("aspect"))
    # chat 14b (PR-S3): a min row keeps the ratio it names (the contract: "this size or larger, same ratio")
    if r and (m in ("ratio", "min") or row.get("width") is None or row.get("height") is None):
        if abs(w / h - r) > 0.01 * r:
            faults.append(f"the ratio is {w}:{h} ({w / h:.3f}); the row wants {row.get('aspect')} ({r:.3f})" + (", the same ratio at any size past its least" if m == "min" else ""))
    return faults, facts


def check_edit_png(path, ent):
    """Apply 2 (FE7-12): a video's files for the edit. A layer ("alpha") is drawn on a clear ground; a clean frame
    ("clean_of") is the size of the captioned frame it names, which stands beside it."""
    from PIL import Image
    faults = []
    if ent.get("alpha"):
        with Image.open(path) as im:
            if im.mode not in ("RGBA", "LA"):
                faults.append(f"a layer for the edit has no alpha channel (mode {im.mode})")
            else:
                lo, hi = im.getchannel("A").getextrema()
                if lo != 0:
                    faults.append("no pixel of the layer is clear, so it would cover the footage under it")
                if hi == 0:
                    faults.append("nothing is drawn on the layer")
    if ent.get("clean_of"):
        twin = Path(path).with_name(ent["clean_of"])
        if not twin.exists():
            faults.append(f"its captioned frame {ent['clean_of']} is missing")
        else:
            with Image.open(path) as a, Image.open(twin) as b:
                if a.size != b.size:
                    faults.append(f"{a.size[0]} by {a.size[1]} px, and its captioned frame is {b.size[0]} by {b.size[1]}")
    return faults


def check_ics(path):
    """Apply 2 (Engineer W's request; B09): a calendar file, by the parts of RFC 5545 a calendar app needs to open it."""
    faults, facts = [], {}
    raw = Path(path).read_bytes()
    try:
        t = raw.decode("utf-8")
    except UnicodeDecodeError as e:
        return [f"not UTF-8 ({e})"], facts
    if "\n" in t.replace("\r\n", "") or "\r" in t.replace("\r\n", ""):
        faults.append("a line does not end CRLF")
    lines = t.replace("\r\n", "\n").replace("\r", "\n").split("\n")
    if lines and lines[-1] == "":
        lines = lines[:-1]
    else:
        faults.append("the last line does not end CRLF")
    long = [x for x in lines if len(x.encode("utf-8")) > 75]
    if long:
        faults.append(f"{len(long)} line(s) run past 75 octets, first {long[0][:30]!r}")
    un = []                                        # a line that opens with a space or a tab carries on the line before
    for x in lines:
        if x[:1] in (" ", "\t") and un:
            un[-1] += x[1:]
        else:
            un.append(x)
    names = lambda block: [x.split(":", 1)[0].split(";", 1)[0].upper() for x in block]
    if not un or un[0] != "BEGIN:VCALENDAR":
        faults.append("does not open BEGIN:VCALENDAR")
    if not un or un[-1] != "END:VCALENDAR":
        faults.append("does not close END:VCALENDAR")
    if "VERSION:2.0" not in un:
        faults.append("no VERSION:2.0")
    if "PRODID" not in names(un):
        faults.append("no PRODID")
    starts = [i for i, x in enumerate(un) if x == "BEGIN:VEVENT"]
    ends = [i for i, x in enumerate(un) if x == "END:VEVENT"]
    facts.update(ics_lines=len(lines), events=len(starts))
    if len(starts) != 1 or len(ends) != 1 or ends[0] < starts[0]:
        faults.append(f"{len(starts)} VEVENT(s) opened and {len(ends)} closed; one event, whole")
    else:
        have = names(un[starts[0] + 1:ends[0]])
        for k in ("UID", "DTSTAMP", "DTSTART", "SUMMARY"):
            if k not in have:
                faults.append(f"its VEVENT has no {k}")
    return faults, facts


def check_txt(path):
    faults, facts = [], {}
    raw = Path(path).read_bytes()
    try:
        t = raw.decode("utf-8")
    except UnicodeDecodeError as e:
        return [f"not UTF-8 ({e})"], facts
    lines = t.split("\n")
    facts.update(lines=len(lines), bytes=len(raw))
    sym = [x for x in lines if len(x.strip()) >= 3 and re.fullmatch(r"[\W_]+", x.strip())]
    if sym:
        faults.append(f"{len(sym)} line(s) of symbols, which a screen reader reads one by one: {sym[0][:20]!r}")
    # a hand-wrapped paragraph: a line that ends with no stop, colon or address and is followed by a line in lower case
    wrapped = [a for a, b in zip(lines, lines[1:]) if a.strip() and b.strip() and not re.search(r"[.:!?)\]”’\"]$|https?://\S+$|\d$", a.strip()) and re.match(r"[a-z]", b.strip())]
    if wrapped:
        faults.append(f"{len(wrapped)} paragraph(s) wrapped by hand, first {wrapped[0][-30:]!r}")
    html = Path(path).with_suffix(".html")
    if html.exists():
        hrefs = sorted(set(re.findall(r'<a\b[^>]*\shref="([^"]+)"', html.read_text())))
        missing = [h for h in hrefs if h.replace("&amp;", "&") not in t]
        facts["links"] = len(hrefs)
        if missing:
            faults.append(f"{len(missing)} address(es) the HTML links are missing: {missing[:2]}")
    return faults, facts


def check_pdf(path, row):
    from pypdf import PdfReader
    faults, facts = [], {}
    rd = PdfReader(str(path))
    facts["pages"] = len(rd.pages)
    if row.get("unit") != "in":
        faults.append(f"the row is in {row.get('unit')}, and a PDF is checked in inches")
        return faults, facts
    bleed = row.get("bleed") or 0
    tw, th = row.get("width"), row.get("height")
    for i, pg in enumerate(rd.pages, 1):
        mb = [float(v) for v in pg.mediabox]
        tb = [float(v) for v in (pg.trimbox if "/TrimBox" in pg else pg.mediabox)]
        bb = [float(v) for v in (pg.bleedbox if "/BleedBox" in pg else pg.mediabox)]
        size = lambda b: ((b[2] - b[0]) / PT, (b[3] - b[1]) / PT)
        facts[f"page {i}"] = {"media_in": [round(x, 3) for x in size(mb)], "trim_in": [round(x, 3) for x in size(tb)],
                              "bleed_in": [round(x, 3) for x in size(bb)]}
        sw, sh = size(tb)
        if tw is not None and abs(sw - tw) > TOL_IN or th is not None and abs(sh - th) > TOL_IN:
            faults.append(f"page {i}'s trim is {sw:.3f} x {sh:.3f} in; the row wants {tw} x {th} in")
        if bleed:
            mw, mh = size(mb)
            if abs(mw - (tw + 2 * bleed)) > TOL_IN or abs(mh - (th + 2 * bleed)) > TOL_IN:
                faults.append(f"page {i}'s media box is {mw:.3f} x {mh:.3f} in; with {bleed} in bleed it should be {tw + 2 * bleed} x {th + 2 * bleed} in")
            if "/TrimBox" not in pg:
                faults.append(f"page {i} has no trim box, so a printer cannot find the trim inside the bleed")
            elif any(abs(a - b) > TOL_IN * PT for a, b in zip(tb, [mb[0] + bleed * PT, mb[1] + bleed * PT, mb[2] - bleed * PT, mb[3] - bleed * PT])):
                faults.append(f"page {i}'s trim box {tb} does not sit {bleed} in inside its media box {mb}")
            if any(abs(a - b) > TOL_IN * PT for a, b in zip(bb, mb)):
                faults.append(f"page {i}'s bleed box {bb} is not its media box {mb}")
    # every font embedded (print preflight's first question)
    fonts, loose = set(), set()
    for pg in rd.pages:
        res = pg.get("/Resources") or {}
        fd = res.get("/Font") or {}
        for _, ref in fd.items():
            f = ref.get_object()
            sub = str(f.get("/Subtype"))
            if sub == "/Type0" and "/DescendantFonts" in f:
                sub = "/Type0 " + str(f["/DescendantFonts"][0].get_object().get("/Subtype"))
            name = str(f.get("/BaseFont") or f.get("/Name") or "(unnamed)")
            fonts.add(f"{name} ({sub.replace('/', '')})")
            if sub == "/Type3":
                continue   # a Type 3 font draws its glyphs from procedures inside the file: embedded, with no font file
            desc = f.get("/FontDescriptor")
            if desc is None and "/DescendantFonts" in f:
                desc = f["/DescendantFonts"][0].get_object().get("/FontDescriptor")
            desc = desc.get_object() if desc is not None else None
            if desc is None or not any(k in desc for k in ("/FontFile", "/FontFile2", "/FontFile3")):
                loose.add(name)
    facts["fonts"] = sorted(fonts)
    if loose:
        faults.append(f"{len(loose)} font(s) not embedded: {', '.join(sorted(loose))}")
    return faults, facts


# Apply 2, B32 (Rule 16.11's row "Pace"): the words a voice says for a run of script. A plain word is one. A numeral counts
# as the words a voice says, a hyphened number one word: "47.7" is forty-seven point seven (3), "2024" twenty twenty-four
# (2), "1.0" one point zero (3), "12,353" twelve thousand three hundred fifty-three (5), "A-1" A one (2),
# "Regulations.gov" Regulations dot gov (3), "USBC-2026-0760" U S B C twenty twenty-six zero seven six zero (10); "%" and
# "$" each add their word. The same count, in JavaScript, is renderers/video-frame.mjs's spoken_words().
def _int_words(v):
    if v < 100:
        return 1
    if v < 1000:
        return 2 + (1 if v % 100 else 0)
    if v < 10 ** 6:
        return _int_words(v // 1000) + 1 + (_int_words(v % 1000) if v % 1000 else 0)
    return _int_words(v // 10 ** 6) + 1 + (_int_words(v % 10 ** 6) if v % 10 ** 6 else 0)


def _number_words(part):
    whole, _, dec = part.replace(",", "").partition(".")
    has_dec = "." in part
    if not has_dec and re.fullmatch(r"0\d+", whole):
        return len(whole)                                  # a leading zero: digit by digit
    v = int(whole)
    if not has_dec and "," not in part and len(whole) == 4 and 1100 <= v <= 2099:
        yy = v % 100                                       # a year, said in two halves
        return 2 if (v % 1000 == 0 or yy == 0) else 3 if yy < 10 else 2
    return _int_words(v) + ((1 + len(dec)) if has_dec else 0)      # "point" and each digit after it


def spoken_words(text):
    n = 0
    for raw in str(text).split():
        t = re.sub(r"[”\"’')\],.?:;!]+$", "", re.sub(r"^[“\"‘'(\[]+", "", raw))
        if not t:
            continue
        if not re.search(r"\d", t):
            n += 2 * len(t.split(".")) - 1 if re.fullmatch(r"[A-Za-z][\w-]*(\.[A-Za-z]{2,})+", t, flags=re.A) else 1
            continue
        if t.startswith("$"):
            n, t = n + 1, t[1:]
        if t.endswith("%"):
            n, t = n + 1, t[:-1]
        code = bool(re.search(r"[A-Za-z]", t)) and "-" in t        # letters and figures joined by hyphens: a code
        for part in re.split(r"[-–/]", t):
            if not part:
                continue
            if re.fullmatch(r"[A-Za-z]+", part):
                n += len(part) if (code and len(part) > 1 and part == part.upper()) else 1
            elif re.fullmatch(r"\d[\d,]*(\.\d+)?", part):
                n += _number_words(part)
            else:
                n += 1
    return n


def _voices(path, ent):
    """The speakers a WebVTT file names in its voice tags, from the file itself or from its pair."""
    out = set()
    for f in (Path(path), Path(path).with_name(ent["pair"]) if ent.get("pair") else None):
        if f is not None and f.suffix.lower() == ".vtt" and f.exists():
            out |= set(re.findall(r"<v ([^>]+)>", f.read_bytes().decode("utf-8", "replace")))
    return out


def read_cues(path):
    """The cues of a WebVTT or SubRip file: [(start s, end s, [lines], settings)]; raises ValueError on a malformed file."""
    t = Path(path).read_bytes().decode("utf-8")
    vtt = Path(path).suffix.lower() == ".vtt"
    blocks = [b for b in re.split(r"\n\s*\n", t.replace("\r\n", "\n").strip("\n")) if b.strip()]
    if vtt:
        if not blocks or not blocks[0].startswith("WEBVTT"):
            raise ValueError("a WebVTT file must open with WEBVTT")
        # chat 14b (CE3, ST-3): a NOTE block is a comment, and STYLE and REGION blocks are no cues
        blocks = [b for b in blocks[1:] if not re.match(r"(NOTE|STYLE|REGION)(\s|$)", b)]
    sec = lambda h, m, x, ms: int(h) * 3600 + int(m) * 60 + int(x) + int(ms) / 1000
    out = []
    for i, b in enumerate(blocks, 1):
        ls = b.split("\n")
        if not vtt:
            if ls[0].strip() != str(i):
                raise ValueError(f"SubRip cue {i} is numbered {ls[0].strip()!r}")
            ls = ls[1:]
        sep = "\\." if vtt else ","
        m = re.fullmatch(rf"(\d\d):(\d\d):(\d\d){sep}(\d{{3}}) --> (\d\d):(\d\d):(\d\d){sep}(\d{{3}})(.*)", ls[0].strip())
        if not m:
            raise ValueError(f"cue {i}'s time line {ls[0]!r} is not {'WebVTT' if vtt else 'SubRip'}'s form")
        g = m.groups()
        out.append((sec(*g[:4]), sec(*g[4:8]), [re.sub(r"^<v [^>]+>", "", x) for x in ls[1:]], g[8].strip()))
    return out


def check_captions(path, ent):
    faults, facts = [], {}
    try:
        a = read_cues(path)
    except (ValueError, UnicodeDecodeError) as e:
        return [str(e)], facts
    facts.update(cues=len(a), length_s=round(a[-1][1], 3) if a else 0)
    n = ent.get("chars") or 42
    for i, (st, en, ls, cfg) in enumerate(a, 1):
        text = " ".join(ls)
        if cfg:
            faults.append(f"cue {i} carries cue settings ({cfg}); AL-57 leaves them to each player")
        if not 1 <= len(ls) <= 2:
            faults.append(f"cue {i} has {len(ls)} lines; one or two")
        long = [x for x in ls if len(x) > n]
        if long:
            faults.append(f"cue {i}'s line {long[0]!r} runs {len(long[0])} characters, over {n}")
        d = en - st
        if d < 1 - 1e-9 or d > 7 + 1e-9:
            faults.append(f"cue {i} lasts {d:.3f} s, outside 1 to 7")
        elif len(text) / d > 20 + 1e-9:
            faults.append(f"cue {i} runs {len(text) / d:.1f} characters a second, over 20")
        if i > 1 and st < a[i - 2][1] - 1e-9:
            faults.append(f"cue {i} starts before cue {i - 1} ends")
    # Apply 2, B32 (Rule 16.11's row "Pace"): where the entry names a pace, each cue's time for its spoken words and the
    # script's words a minute across the video
    pace = ent.get("pace")
    if pace and a:
        voices = _voices(path, ent)
        label = re.compile(r"^[A-Z][\w.’'-]*(?: [A-Z][\w.’'-]*){0,3}: ")
        total = 0
        for i, (st, en, ls, cfg) in enumerate(a, 1):
            text = " ".join(ls)
            who = next((v for v in voices if text.startswith(v + ": ")), None)
            if who:
                text = text[len(who) + 2:]
            elif not voices and i == 1:
                text = label.sub("", text, count=1)
            w = spoken_words(text)
            total += w
            if en - st < pace["seconds_a_word"] * w - 1e-9:
                faults.append(f"cue {i} holds {w} spoken words for {en - st:.2f} s, under the {pace['seconds_a_word'] * w:.1f} s that "
                              f"{pace['seconds_a_word']} s a word asks (Rule 16.11)")
        wpm = total / a[-1][1] * 60 if a[-1][1] else 0
        facts.update(spoken_words=total, words_a_minute=round(wpm, 1))
        if wpm > pace["words_a_minute"] + 1e-9:
            faults.append(f"the script runs {total} spoken words in {a[-1][1]:g} s, {wpm:.1f} words a minute, over {pace['words_a_minute']} (Rule 16.11)")
        # Apply 3 (DR-487): the length and the spoken words the content file sets for this video
        if pace.get("seconds") is not None and a[-1][1] > pace["seconds"] + 1e-9:
            faults.append(f"the cues run to {a[-1][1]:g} s, past the {pace['seconds']:g} s the video holds to")
        if pace.get("spoken_words") is not None and total > pace["spoken_words"]:
            faults.append(f"the script holds {total} spoken words, over the {pace['spoken_words']} the video holds to")
    pair = Path(path).with_name(ent["pair"]) if ent.get("pair") else None
    if pair is not None:
        if not pair.exists():
            faults.append(f"its pair {ent['pair']} is missing")
        else:
            try:
                b = read_cues(pair)
                words = lambda c: [(round(x[0], 3), round(x[1], 3), " ".join(" ".join(x[2]).split())) for x in c]
                wa, wb = words(a), words(b)
                diff = [k for k, (x, y) in enumerate(zip(wa, wb), 1) if x != y]
                if len(wa) != len(wb) or diff:
                    faults.append(f"its words or times differ from {ent['pair']}'s" + (f", first at cue {diff[0]}" if diff else f": {len(wa)} cues against {len(wb)}"))
            except (ValueError, UnicodeDecodeError) as e:
                faults.append(f"its pair: {e}")
    return faults, facts


def check_pdf_px(path, row, ent):
    """A PDF for a row in px: every page the row's size at 96 px to the inch, and, for a tagged entry, AL-67."""
    from pypdf import PdfReader
    faults, facts = [], {}
    rd = PdfReader(str(path))
    facts["pages"] = len(rd.pages)
    if rd.is_encrypted:
        return ["the file is encrypted"], facts
    sizes = set()
    for i, pg in enumerate(rd.pages, 1):
        mb = [float(v) for v in pg.mediabox]
        w, h = (mb[2] - mb[0]) / 0.75, (mb[3] - mb[1]) / 0.75
        sizes.add((round(w, 1), round(h, 1)))
        if row.get("width") and abs(w - row["width"]) > 0.5 or row.get("height") and abs(h - row["height"]) > 0.5:
            faults.append(f"page {i} is {w:.1f} by {h:.1f} px; the row wants {row.get('width')} by {row.get('height')}")
    facts["page_px"] = sorted(sizes)
    if len(sizes) > 1:
        faults.append(f"{len(sizes)} page sizes; the row takes one")
    if ent.get("pages") and len(rd.pages) != ent["pages"]:
        faults.append(f"{len(rd.pages)} pages; the entry names {ent['pages']}")
    if ent.get("tagged"):
        root = rd.trailer["/Root"]
        mi = root.get("/MarkInfo")
        if not (mi and mi.get_object().get("/Marked")):
            faults.append("not tagged: no /MarkInfo /Marked true")
        st = root.get("/StructTreeRoot")
        if st is None:
            faults.append("no structure tree")
        else:
            figs, alts, kinds = 0, 0, set()

            def walk(n, depth=0):
                nonlocal figs, alts
                if depth > 60:
                    return
                n = n.get_object() if hasattr(n, "get_object") else n
                if isinstance(n, dict):
                    sv = n.get("/S")
                    if sv is not None:
                        kinds.add(str(sv))
                    if str(sv) == "/Figure":
                        figs += 1
                        alts += 1 if n.get("/Alt") else 0
                    k = n.get("/K")
                    if k is not None:
                        walk(k, depth + 1)
                elif isinstance(n, list):
                    for x in n:
                        walk(x, depth + 1)
            walk(st)
            facts["structure"] = sorted(kinds)
            facts["figures"] = [figs, alts]
            # chat 15c (PR-3): an entry that says it draws no picture with a name ("figures": 0, a producer's lone content
            # slide) is asked for none; every Figure there is still asks for its alt
            if (not figs and ent.get("figures") != 0) or alts < figs:
                faults.append(f"{figs} Figure(s), {alts} with /Alt; every Figure carries its alt (AL-67)")
            # chat 15 (Engineer P's request): a table is AL-67's for LinkedIn's document post (A43), and any entry that says it
            # holds one ("table": true); a reading file with no table (the tent's) is not asked for one
            for need in ("/H1",) + (("/Table",) if row.get("id") == "linkedin.document" or ent.get("table") else ()):
                if need not in kinds:
                    faults.append(f"no {need[1:]} in the structure (AL-67)")
        lang = str(root.get("/Lang") or "")
        facts["lang"] = lang
        if not lang.lower().startswith("en"):
            faults.append(f"/Lang is {lang!r}, not en-US")
        vp = root.get("/ViewerPreferences")
        if not (vp and vp.get_object().get("/DisplayDocTitle")):
            faults.append("no /DisplayDocTitle true")
        title = (rd.metadata or {}).get("/Title")
        facts["title"] = title
        if ent.get("title") and title != ent["title"]:
            faults.append(f"/Title is {title!r}, not the entry's {ent['title']!r}")
        if ent.get("words"):
            fold = lambda x: re.sub(r"[\u2018\u2019\u02bc']", "'", " ".join(str(x).split()).lower())
            text = fold(" ".join((pg.extract_text() or "") for pg in rd.pages))
            at, miss = 0, []
            for w in ent["words"]:
                j = text.find(fold(w), at)
                if j < 0:
                    miss.append(w)
                else:
                    at = j + len(w)
            if miss:
                faults.append(f"{len(miss)} of the entry's words not found in the text in order, first {miss[0]!r}")
    return faults, facts


def check_pptx(path, row, ent):
    """Chat 15 (Engineer P's request): a .pptx's slide size, from ppt/presentation.xml's sldSz in EMU (914,400 an inch),
    against the row's inches, and its slide count against the entry's "slides"."""
    import zipfile
    faults, facts = [], {}
    try:
        z = zipfile.ZipFile(str(path))
    except zipfile.BadZipFile:
        return ["not a .pptx (not a zip file)"], facts
    names = z.namelist()
    pres = z.read("ppt/presentation.xml").decode("utf-8") if "ppt/presentation.xml" in names else ""
    m = re.search(r'<p:sldSz\b[^>]*\bcx="(\d+)"[^>]*\bcy="(\d+)"', pres)
    if not m:
        return ["no slide size (p:sldSz) in ppt/presentation.xml"], facts
    w, h = int(m.group(1)) / 914400, int(m.group(2)) / 914400
    facts["slide_in"] = [round(w, 3), round(h, 3)]
    if row.get("unit") == "in" and (abs(w - row["width"]) > 0.01 or abs(h - row["height"]) > 0.01):
        faults.append(f"slides are {w:.3f} by {h:.3f} in; the row wants {row['width']} by {row['height']}")
    slides = [x for x in names if re.match(r"ppt/slides/slide\d+\.xml$", x)]
    facts["slides"] = len(slides)
    if ent.get("slides") and len(slides) != ent["slides"]:
        faults.append(f"{len(slides)} slides; the entry names {ent['slides']}")
    return faults, facts


def check_ico(path, row, ent):
    sys.path.insert(0, str(Path(__file__).resolve().parent / "tools"))
    import ico
    faults, facts = [], {}
    try:
        entries = ico.read(path)
    except (ValueError, OSError) as e:
        return [f"not a readable icon file ({e})"], facts
    sizes = [e["width"] for e in entries]
    facts.update(sizes=sizes, formats=sorted({e["format"] for e in entries}), width=row.get("width"), height=row.get("height"))
    if any(e["width"] != e["height"] for e in entries):
        faults.append("an image inside is not square")
    if row.get("width") and row["width"] not in sizes:
        faults.append(f"holds {sizes} px; the row's {row['width']} px is not among them")
    if ent.get("sizes") and sorted(ent["sizes"]) != sorted(sizes):
        faults.append(f"holds {sizes} px; the manifest says {ent['sizes']}")
    return faults, facts


def check_svg(path, row):
    faults, facts = [], {}
    t = Path(path).read_text()
    vb = re.search(r'<svg\b[^>]*\sviewBox="([^"]+)"', t)
    nums = [float(x) for x in vb.group(1).replace(",", " ").split()] if vb else []
    facts.update(viewBox=nums, title=bool(re.search(r"<title\b", t)), desc=bool(re.search(r"<desc\b", t)))
    if len(nums) != 4:
        faults.append("no viewBox")
    else:
        r = ratio(row.get("aspect"))
        if r and abs(nums[2] / nums[3] - r) > 0.01 * r:
            faults.append(f"the viewBox is {nums[2]:g} by {nums[3]:g}; the row wants {row.get('aspect')}")
    if not facts["title"] or not facts["desc"]:
        faults.append("a standalone SVG export carries a title and a desc")
    return faults, facts


def check_html(path, row, ent):
    faults, facts = [], {}
    t = Path(path).read_text()
    facts.update(lang=(re.search(r'<html\b[^>]*\slang="([^"]+)"', t) or [None, None])[1],
                 title=(re.search(r"<title>([^<]*)</title>", t) or [None, None])[1],
                 viewport=bool(re.search(r'<meta name="viewport"', t)), width=ent.get("width"))
    if not t.lstrip().lower().startswith("<!doctype html>"):
        faults.append("no doctype")
    if not facts["lang"]:
        faults.append("no lang on <html>")
    if not facts["title"]:
        faults.append("no <title>")
    if not facts["viewport"]:
        faults.append("no viewport meta")
    if row.get("width") and ent.get("width") != row["width"]:
        faults.append(f"the entry's width is {ent.get('width')}; the row is {row['width']} px")
    return faults, facts


def newest_manifest(d):
    ms = sorted(d.glob("*_Phase-4-Exports-Manifest.json"))
    return ms[-1] if ms else None


def waived(ent, faults, waivers):
    """The faults a waiver sets aside for this entry, and the waivers that did: (kept faults, [(fault, why)])."""
    from fnmatch import fnmatch
    out, gone = [], []
    for x in faults:
        w = next((w for w in waivers if w["platform"] == ent.get("platform") and fnmatch(ent["file"], w["file"]) and x.startswith(w["fault"])), None)
        if w:
            gone.append((x, w["why"]))
        else:
            out.append(x)
    return out, gone


def run(exports, specs_path, out=None, waivers=None):
    waivers = WAIVERS if waivers is None else waivers
    table = json.loads(Path(specs_path).read_text())
    rows = {r["id"]: r for r in table["rows"]}
    man_path = newest_manifest(exports)
    if not man_path:
        print(f"FAIL no exports manifest in {exports}")
        return 1, []
    man = json.loads(man_path.read_text())
    results, bad = [], 0
    for ent in man["files"]:
        f = exports / ent["file"]
        # a studio proof that no platform governs (the report page's 96 ppi sheet) names its exact size in "expect"
        row = rows.get(ent["platform"]) if ent.get("platform") else (
            {"width": ent["expect"]["width"], "height": ent["expect"]["height"], "unit": "px", "match": "exact", "status": "studio proof"}
            if ent.get("expect") else None)
        faults, facts = [], {}
        if row is None:
            faults.append(f"the table has no row {ent.get('platform')}")
        elif not f.exists():
            faults.append("the file is missing")
        else:
            fmt = ent.get("format") or f.suffix.lstrip(".").lower()
            if row.get("formats") and fmt not in [x.lower() for x in row["formats"]] and not (fmt in ("png", "html") and row.get("basis") == "studio-choice") and not (ent.get("still") and fmt == "png"):
                faults.append(f"{fmt} is not among the row's formats ({', '.join(row['formats'])})")
            if fmt == "png":
                fa, facts = check_png(f, row)
                if ent.get("alpha") or ent.get("clean_of"):
                    fa = fa + check_edit_png(f, ent)
            elif fmt == "pdf" and row.get("unit") == "px":
                fa, facts = check_pdf_px(f, row, ent)
            elif fmt == "pdf":
                fa, facts = check_pdf(f, row)
            elif fmt in ("vtt", "srt"):
                fa, facts = check_captions(f, ent)
            elif fmt in ("jpg", "jpeg", "webp"):
                fa, facts = check_png(f, row)
            elif fmt == "ico":
                fa, facts = check_ico(f, row, ent)
            elif fmt == "svg":
                fa, facts = check_svg(f, row)
            elif fmt == "html":
                fa, facts = check_html(f, row, ent)
            elif fmt == "txt":
                fa, facts = check_txt(f)
            elif fmt == "ics":
                fa, facts = check_ics(f)
            elif fmt == "pptx":
                fa, facts = check_pptx(f, row, ent)
            else:
                fa = [f"no check for {fmt}"]
            faults += fa
            size = f.stat().st_size
            facts["bytes"] = size
            if row.get("max_bytes") and size > row["max_bytes"]:
                faults.append(f"{size:,} bytes, over the row's {row['max_bytes']:,}")
        faults, gone = waived(ent, faults, waivers)
        ok = not faults
        bad += not ok
        results.append({"file": ent["file"], "platform": ent["platform"], "pass": ok, "faults": faults, "facts": facts,
                        **({"waived": [{"fault": x, "why": y} for x, y in gone]} if gone else {}),
                        "row": {k: row.get(k) for k in ("width", "height", "unit", "aspect", "match", "bleed", "status", "basis")} if row else None})
        want = ""
        if row:
            want = f"{row.get('width')} x {row.get('height')} {row.get('unit')}" + (f", {row.get('match')}" if row.get("match") not in (None, "exact") else "") \
                   + (f", bleed {row.get('bleed')} in" if row.get("bleed") else "") \
                   + f"; {row.get('status') or 'no status'}, {row.get('basis') or 'no basis'}"
        got = (f"captions, {facts['cues']} cues, {facts['length_s']} s" + (f", {facts['spoken_words']} spoken words, {facts['words_a_minute']} a minute" if "spoken_words" in facts else "") if "cues" in facts else
               f"{facts['pages']} pages of {facts.get('page_px')} px" if "page_px" in facts else
               f"sizes {facts['sizes']} px" if "sizes" in facts else f"viewBox {facts['viewBox']}" if "viewBox" in facts else
               f"page, lang {facts['lang']}, width {facts.get('width')}" if "lang" in facts else
               f"text, {facts['lines']} lines" if "lines" in facts else
               f"calendar file, {facts['ics_lines']} lines, {facts['events']} event(s)" if "ics_lines" in facts else
               f"{facts.get('width')} x {facts.get('height')} px" if "width" in facts else
               (f"trim {facts['page 1']['trim_in'][0]} x {facts['page 1']['trim_in'][1]} in, media {facts['page 1']['media_in'][0]} x {facts['page 1']['media_in'][1]} in"
                if "page 1" in facts else ""))
        print(f"{'FAIL' if not ok else 'PASS with waiver' if gone else 'PASS'} {ent['file']}  [{ent['platform']}: {want}]  {got}")
        for x in faults:
            print(f"  - {x}")
        for x, y in gone:
            print(f"  ~ waived: {x} ({y})")
    print(f"{len(results) - bad} of {len(results)} exports pass ({man_path.name}; {Path(specs_path).name}, checked {table.get('checked')})")
    # chat 14b (PR-S3): which passes stand on a figure the platform states, and which on the studio's choice or a figure not found
    stated = sum(1 for r in results if r["row"] and r["row"].get("basis") == "platform" and r["row"].get("status") in ("read", "measured", "search-result"))
    ours = sum(1 for r in results if r["row"] and (r["row"].get("basis") != "platform" or r["row"].get("status") not in ("read", "measured", "search-result")))
    nf = sum(1 for r in results if r["row"] and r["row"].get("status") == "not-found")
    nw = sum(1 for r in results if r.get("waived"))
    print(f"  of them, {stated} against a size the platform states (read, measured or a search result) and {ours} against the studio's "
          f"choice or a figure not found ({nf} of them on rows marked not-found); {nw} with a waiver")
    if out:
        Path(out).write_text(json.dumps({"manifest": str(man_path), "specs": str(specs_path), "results": results}, indent=1))
    return (1 if bad else 0), results


def self_test():
    import tempfile
    from PIL import Image
    bad = 0
    with tempfile.TemporaryDirectory() as t:
        d = Path(t)
        Image.new("RGB", (1080, 1350), "white").save(d / "a.png")
        Image.new("RGB", (1080, 1349), "white").save(d / "b.png")
        Image.new("RGB", (1440, 3000), "white").save(d / "c.png")
        Image.new("RGB", (1200, 630), "white").save(d / "e.png")
        from pypdf import PdfWriter
        from pypdf.generic import RectangleObject
        w = PdfWriter()
        p = w.add_blank_page(width=630, height=810)
        p.trimbox = RectangleObject([9, 9, 621, 801])
        p.bleedbox = RectangleObject([0, 0, 630, 810])
        w.write(str(d / "f.pdf"))
        w = PdfWriter()
        w.add_blank_page(width=612, height=792)
        w.write(str(d / "g.pdf"))
        specs = {"checked": "test", "rows": [
            {"id": "ig.p", "width": 1080, "height": 1350, "unit": "px", "aspect": "4:5", "match": "exact", "formats": ["png"]},
            {"id": "web", "width": 1440, "height": None, "unit": "px", "match": "exact"},
            {"id": "og", "width": 1200, "height": 630, "unit": "px", "match": "min", "aspect": "1.91:1"},
            {"id": "letter", "width": 8.5, "height": 11, "unit": "in", "bleed": 0.125, "match": "exact", "formats": ["pdf"]}]}
        # chat 11: an ICO of 16, 32 and 48 px; one missing 32; a square SVG with title and desc; one without; a page
        sys.path.insert(0, str(Path(__file__).resolve().parent / "tools"))
        import ico
        for px in (16, 32, 48):
            Image.new("RGBA", (px, px)).save(d / f"i{px}.png")
        ico.write(d / "h.ico", [d / "i16.png", d / "i32.png", d / "i48.png"])
        ico.write(d / "k.ico", [d / "i16.png", d / "i48.png"])
        (d / "m.svg").write_text('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 16 16"><title>t</title><desc>d</desc></svg>')
        (d / "n.svg").write_text('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 14 16"></svg>')
        (d / "p.html").write_text('<!doctype html><html lang="en"><head><meta name="viewport" content="width=device-width"><title>A page</title></head><body><a href="https://example.org/a">A</a></body></html>')
        (d / "p.txt").write_text("A heading\n\nOne paragraph, one line.\nA: https://example.org/a\n")
        (d / "q.txt").write_text("A heading\n=========\n\nOne paragraph wrapped\nby hand.\n")
        Image.new("RGB", (1456, 1500), "white").save(d / "r.png")
        specs["rows"] += [{"id": "ico", "width": 32, "height": 32, "unit": "px", "match": "exact", "formats": ["ico"]},
                          {"id": "svg", "width": None, "height": None, "unit": "px", "aspect": "1:1", "match": "ratio", "formats": ["svg"]},
                          {"id": "page", "width": 1440, "height": None, "unit": "px", "match": "exact", "basis": "studio-choice"},
                          {"id": "chart", "width": 1456, "height": 1456, "unit": "px", "match": "max"}]
        (d / "specs.json").write_text(json.dumps(specs))
        man = {"files": [{"file": "a.png", "platform": "ig.p"}, {"file": "b.png", "platform": "ig.p"}, {"file": "c.png", "platform": "web"},
                         {"file": "e.png", "platform": "og"}, {"file": "f.pdf", "platform": "letter"}, {"file": "g.pdf", "platform": "letter"},
                         {"file": "h.png", "platform": "ig.p"}, {"file": "a.png", "platform": "nowhere"},
                         {"file": "h.ico", "platform": "ico", "format": "ico", "sizes": [16, 32, 48]}, {"file": "k.ico", "platform": "ico", "format": "ico", "sizes": [16, 48]},
                         {"file": "m.svg", "platform": "svg", "format": "svg"}, {"file": "n.svg", "platform": "svg", "format": "svg"},
                         {"file": "p.html", "platform": "page", "format": "html", "width": 1440},
                         {"file": "p.txt", "platform": "page", "format": "txt"}, {"file": "q.txt", "platform": "page", "format": "txt"},
                         {"file": "r.png", "platform": "chart"}]}
        # chat 14: a caption pair that agrees; a pair whose second cue's time differs and whose line runs long; a tagged PDF
        # on a px row and an untagged one; a WebP photo
        (d / "s.vtt").write_text("WEBVTT\n\nNOTE Illustrative: a sample script.\n\n00:00:00.000 --> 00:00:02.500\n<v Dustin Cathcart>Dustin Cathcart: Which age groups\nreported voting?\n\n00:00:02.500 --> 00:00:04.000\nA short cue.\n")
        (d / "s.srt").write_text("1\n00:00:00,000 --> 00:00:02,500\nDustin Cathcart: Which age groups\nreported voting?\n\n2\n00:00:02,500 --> 00:00:04,000\nA short cue.\n")
        (d / "t.vtt").write_text("WEBVTT\n\n00:00:00.000 --> 00:00:00.500 line:0\nA line far longer than thirty-four characters\n\n00:00:00.400 --> 00:00:04.000\nA short cue.\n")
        (d / "t.srt").write_text("1\n00:00:00,000 --> 00:00:00,500\nA line far longer than thirty-four characters\n\n2\n00:00:00,500 --> 00:00:04,000\nA short cue.\n")
        from pypdf.generic import NameObject, BooleanObject, DictionaryObject, TextStringObject, ArrayObject
        w = PdfWriter()
        w.add_blank_page(width=810, height=1012.5)
        fig = DictionaryObject({NameObject("/S"): NameObject("/Figure"), NameObject("/Alt"): TextStringObject("A chart")})
        kids = ArrayObject([DictionaryObject({NameObject("/S"): NameObject("/H1")}), DictionaryObject({NameObject("/S"): NameObject("/Table")}), fig])
        w._root_object.update({NameObject("/MarkInfo"): DictionaryObject({NameObject("/Marked"): BooleanObject(True)}),
                               NameObject("/Lang"): TextStringObject("en-US"),
                               NameObject("/StructTreeRoot"): DictionaryObject({NameObject("/Type"): NameObject("/StructTreeRoot"), NameObject("/K"): kids}),
                               NameObject("/ViewerPreferences"): DictionaryObject({NameObject("/DisplayDocTitle"): BooleanObject(True)})})
        w.add_metadata({"/Title": "A document"})
        w.write(str(d / "u.pdf"))
        w = PdfWriter()
        w.add_blank_page(width=810, height=1012.5)
        w.write(str(d / "v.pdf"))
        Image.new("RGB", (1080, 1920), "white").save(d / "x.webp", lossless=True)
        specs["rows"] += [{"id": "vid", "width": 1920, "height": 1080, "unit": "px", "match": "exact"},
                          {"id": "doc", "width": 1080, "height": 1350, "unit": "px", "match": "exact", "formats": ["pdf"]},
                          {"id": "photo", "width": 1080, "height": 1920, "unit": "px", "match": "max", "formats": ["jpg", "webp"]},
                          {"id": "reel", "width": 1080, "height": 1920, "unit": "px", "match": "exact", "formats": ["mp4"], "basis": "platform"},
                          {"id": "lv", "width": 1920, "height": 1080, "unit": "px", "aspect": "16:9 or 9:16", "match": "max", "formats": ["mp4"]}]
        Image.new("RGB", (1080, 1920), "white").save(d / "y.png")
        # chat 14b (PR-S3): a min row's ratio: a wide file past its least size passes at 21:4, fails at 11 to 1, and the
        # same file passes with a waiver named for it (and fails on the size under its waiver)
        Image.new("RGB", (2688, 512), "white").save(d / "w1.png")
        Image.new("RGB", (3180, 288), "white").save(d / "w2.png")
        Image.new("RGB", (3180, 288), "white").save(d / "w3.png")
        Image.new("RGB", (1000, 240), "white").save(d / "w4.png")
        specs["rows"] += [{"id": "wm", "width": 1344, "height": 256, "unit": "px", "aspect": "21:4", "match": "min", "formats": ["png"], "status": "read", "basis": "platform"}]
        (d / "specs.json").write_text(json.dumps(specs))
        man["files"] += [{"file": "s.vtt", "platform": "vid", "format": "vtt", "chars": 34, "pair": "s.srt"},
                         {"file": "s.srt", "platform": "vid", "format": "srt", "chars": 34, "pair": "s.vtt"},
                         {"file": "t.vtt", "platform": "vid", "format": "vtt", "chars": 34, "pair": "t.srt"},
                         {"file": "u.pdf", "platform": "doc", "format": "pdf", "tagged": True, "title": "A document", "pages": 1},
                         {"file": "v.pdf", "platform": "doc", "format": "pdf", "tagged": True, "title": "A document", "pages": 1},
                         {"file": "x.webp", "platform": "photo", "format": "webp"},
                         {"file": "y.png", "platform": "reel", "still": True}, {"file": "y.png", "platform": "reel"},
                         {"file": "y.png", "platform": "lv", "still": True}, {"file": "c.png", "platform": "lv", "still": True},
                         {"file": "w1.png", "platform": "wm"}, {"file": "w2.png", "platform": "wm"}, {"file": "w3.png", "platform": "wm"},
                         {"file": "w4.png", "platform": "wm"}]
        # Apply 2 (FE7-12): a layer drawn on a clear ground; a layer with no alpha channel; a clean frame beside its
        # captioned frame; a clean frame whose captioned frame is missing
        lay = Image.new("RGBA", (1080, 1920), (0, 0, 0, 0))
        lay.paste((18, 18, 18, 255), (0, 960, 1080, 1248))
        lay.save(d / "z1.png")
        Image.new("RGB", (1080, 1920), "white").save(d / "z2.png")
        Image.new("RGB", (1080, 1920), "white").save(d / "z3.png")
        # Apply 2 (B32): the agreeing pair held to Rule 16.11's pace (120 words a minute; passes); a cue of five spoken
        # words up 1.1 seconds; a script of 20 spoken words in 7 seconds, 171.4 a minute; and the count itself
        pace = {"words_a_minute": 160, "seconds_a_word": 0.3}
        (d / "pa.vtt").write_text("WEBVTT\n\n00:00:00.000 --> 00:00:01.100\nat 47.7 percent,\n\n00:00:01.100 --> 00:00:05.000\nA short cue.\n")
        (d / "pb.vtt").write_text("WEBVTT\n\n00:00:00.000 --> 00:00:07.000\nOne two three four five six seven eight\nnine ten one two three four five six seven eight nine ten\n")
        man["files"] += [{"file": "s.vtt", "platform": "vid", "format": "vtt", "chars": 34, "pair": "s.srt", "pace": pace},
                         {"file": "s.srt", "platform": "vid", "format": "srt", "chars": 34, "pair": "s.vtt", "pace": pace},
                         {"file": "pa.vtt", "platform": "vid", "format": "vtt", "chars": 42, "pace": pace},
                         {"file": "pb.vtt", "platform": "vid", "format": "vtt", "chars": 60, "pace": pace}]
        # Apply 3 (DR-487): a file held to a length and a word count it meets (5 s, 6 words); the same file held to
        # 4 seconds; the same file held to 5 spoken words
        (d / "pc.vtt").write_text("WEBVTT\n\n00:00:00.000 --> 00:00:02.500\nOne two three\n\n00:00:02.500 --> 00:00:05.000\nfour five six\n")
        held = lambda **kv: {"file": "pc.vtt", "platform": "vid", "format": "vtt", "chars": 42, "pace": {**pace, **kv}}
        man["files"] += [held(seconds=5, spoken_words=6), held(seconds=4), held(spoken_words=5)]
        said = [("47.7 percent", 4), ("Citizens 18 to 24 reported voting at 47.7 percent, down 3.7 points from 2020.", 19), ("docket USBC-2026-0760.", 11),
                ("Go to Regulations.gov, docket USBC-2026-0760.", 16),
                ("Go to Regulations.gov.", 5), ("The figures are the Bureau’s Table A-1, November 2020 and 2024.", 14), ("12,353", 5), ("$1.38 billion", 6),
                ("Comment on the American Community Survey by January 4, 2027.", 11), ("2005", 3), ("0760", 4)]
        count_ok = all(spoken_words(t) == n for t, n in said)
        # Apply 2 (Engineer W's request): a calendar file that a calendar app opens; one with bare line feeds, a line of
        # 80 octets and no UID
        good = ["BEGIN:VCALENDAR", "VERSION:2.0", "PRODID:-//Test//EN", "BEGIN:VEVENT", "UID:a-1", "DTSTAMP:20261210T000000Z",
                "DTSTART:20270120T045900Z", "SUMMARY:Comments close", "DESCRIPTION:A long line that is folded at 75 octets, as the ",
                " standard asks, and carries on here.", "END:VEVENT", "END:VCALENDAR"]
        (d / "c1.ics").write_bytes(("\r\n".join(good) + "\r\n").encode("utf-8"))
        bad_ics = [x for x in good if not x.startswith("UID")] + []
        bad_ics[bad_ics.index("SUMMARY:Comments close")] = "SUMMARY:" + "x" * 72
        (d / "c2.ics").write_bytes(("\n".join(bad_ics) + "\n").encode("utf-8"))
        man["files"] += [{"file": "c1.ics", "platform": "page", "format": "ics"}, {"file": "c2.ics", "platform": "page", "format": "ics"}]
        man["files"] += [{"file": "z1.png", "platform": "reel", "still": True, "alpha": True},
                         {"file": "z2.png", "platform": "reel", "still": True, "alpha": True},
                         {"file": "z3.png", "platform": "reel", "still": True, "clean_of": "y.png"},
                         {"file": "z3.png", "platform": "reel", "still": True, "clean_of": "nowhere.png"}]
        (d / "20260101_Phase-4-Exports-Manifest.json").write_text(json.dumps(man))
        tw = [{"platform": "wm", "file": "w3.png", "fault": "the ratio is", "why": "a test waiver"},
              {"platform": "wm", "file": "w4.png", "fault": "the ratio is", "why": "a test waiver"}]
        code, res = run(d, d / "specs.json", waivers=tw)
        want = [True, False, True, True, True, False, False, False, True, False, True, False, True, True, False, False,
                True, True, False, True, False, True, True, False, True, False, True, False, True, False,
                True, True, False, False, True, False, False, True, False, True, False, True, False]
        got = [r["pass"] for r in res]
        ok = got == want and code == 1 and bool(res[28].get("waived")) and bool(res[29].get("waived")) and count_ok
        print(f"{'pass' if ok else 'FAIL'} self-test: exact PNG, a pixel short, a free height, a minimum, a PDF with bleed, a PDF with none, a missing file, an unknown row, "
              f"an ICO of 16, 32 and 48, one without 32, a square SVG with title and desc, one not square and bare, a working page, "
              f"a plain-text part, one with a line of symbols and a wrapped paragraph, a chart taller than wide, "
              f"a caption pair that agrees (both files), a pair with a cue setting, a long line, a short cue and a time that differs, "
              f"a tagged PDF in px, an untagged one, a WebP photo, a video's still on a row of video formats, the same with no still mark, "
              f"a vertical still on a max row of two shapes, a still past its limits, and a min row's ratio (21:4 kept, 11 to 1 not, "
              f"11 to 1 under a waiver, and a file under its least size whose waiver sets aside its ratio alone), "
              f"a caption pair held to the pace (both files), a cue up too short a time for its spoken words, a script over 160 words "
              f"a minute, a file inside its length and word count, one past its length, one over its word count, "
              f"the spoken-word count on eleven cases, a calendar file, one with bare line feeds, a long line and no UID, "
              f"a layer on a clear ground, a layer with no alpha channel, a clean frame beside its captioned frame, and one "
              f"whose captioned frame is missing: {got}")
        bad += not ok
    return bad


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--exports", default=str(EXPORTS))
    ap.add_argument("--specs", default=str(SPECS))
    ap.add_argument("--json")
    ap.add_argument("--self-test", action="store_true")
    a = ap.parse_args()
    if a.self_test:
        sys.exit(1 if self_test() else 0)
    code, _ = run(Path(a.exports), a.specs, a.json)
    sys.exit(code)
