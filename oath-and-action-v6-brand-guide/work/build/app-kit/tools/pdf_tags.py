"""A tagged PDF's last step and its report (chat 14, Engineer V; AL-67): LinkedIn's document post (A43).

Usage:
  python3 -I work/build/app-kit/tools/pdf_tags.py [--report] FILE.pdf ["Document title"] [--manifest MANIFEST.json]
      reads the file and reports on it as it is, and never writes it (the default). The title it checks is the one given,
      else the title of FILE's entry in the exports manifest beside it (the newest *_Phase-4-Exports-Manifest.json in
      FILE's folder, or --manifest). A file whose /Title is not that title, a title given that is not the manifest's,
      no title to check, or a file the run changed is a fault: the report lists each under "faults" and the exit is 1.
  python3 -I work/build/app-kit/tools/pdf_tags.py FILE.pdf "Document title" [WIDTH_PX HEIGHT_PX] --write [--actual JSON]
      [--halo-paths] [--date YYYYMMDD] [--outline JSON]
      the PDF's last step, which document.mjs runs on the file Chromium just wrote: the steps below, then the report.

Chat 14b (PR-S4): the file is rewritten only with --write; a report run reads it and leaves it byte for byte, proved by its
SHA-256 before and after (it once rewrote the repository's export on a report run, and once took any title it was given).
Chat 14b (PR-S7): Chromium stamps /CreationDate and /ModDate with the clock, so the same drawing gave other bytes on every
build. --write sets both to midnight UTC of the export's date (--date, else the date the file's name starts with, as every
export's name does), so a rebuild of an unchanged document writes the same bytes.
Chat 14b (PR-S6, Engineer R's request): Chromium writes the bookmarks (the outline) from the headings' drawn text, so a
heading set in capitals by a style arrives in capitals and a line break joins two words ("FIFTH OFHOUSEHOLDS"). With --write,
each bookmark whose letters and digits are those of one of the own-case words given (--actual's and --outline's, an
ampersand read as "and") takes those words as its title.

Chromium's PDF writer (page.pdf({ tagged: true })) writes the structure tree, /MarkInfo, /Lang and /Title from the HTML; it
does not set the viewer to show the title. This sets /ViewerPreferences /DisplayDocTitle true (PDF18) and, where the file
has no XMP metadata, an XMP packet whose dc:title is the document's title, rewriting the file with its structure kept
(pypdf's clone). Then it prints, as JSON, what AL-67 asks of the file: tagged, the title and whether it shows, the language,
the structure's element kinds in order, each Figure and whether it has /Alt, the headings in order, a Table with header
cells, whether the file is encrypted, its pages and their size. With a page size in px, each page's media and crop boxes
are set to it at 0.75 pt a px, kept at the page's top: Chromium writes a page's size in hundredths of an inch, so 1,350 px
(14.0625 in) comes out 1,013.04 pt, 0.72 px of empty ground at the foot.

Chat 14b (AL14-5), two more steps, each asked for by a flag:
  --actual '["Own case", ...]'  each run of words the page draws in capitals by a style (text-transform), found by its
      letters in its own marked-content sequence, takes those words in their own case as /ActualText, so extraction and a
      screen reader get "Each fifth’s share of income, 2025", not "EACH FIFTHʼS SHARE OF INCOME, 2025";
  --halo-paths  a label the chart kit draws with a halo (paint-order: stroke) is written by Chromium twice, the halo's
      stroked copy in its own Type 3 font and then the fill, so extraction read each value twice ("3.0%3.0%"); the halo
      copy is drawn instead as the same glyph outlines in paths, so the label is text once and the page looks the same.

Chat 15 (Engineer P; AL15a-8, brief section 4.4 item 2), one more step, asked for by a flag, for a reading file that aims at
PDF/UA-1 (ISO 14289-1). With --write --ua:
  - every piece of content Chromium leaves outside any marked-content sequence (a page's ground, rules, decoration, marks
    and anything the HTML hides with aria-hidden) is marked as an artifact, each painting operation in its own
    /Artifact sequence: in the foot zone (--foot-zone PT, the band that many points tall at each page's foot; 0 for none)
    a pagination artifact, /Type /Pagination /Subtype /Footer, so the running foot and the folio read as the page's
    furniture; above it a layout artifact, /Type /Layout;
  - the XMP packet says the PDF/UA part (pdfuaid:part 1), with dc:title, the dates and the producer;
  - each /Link annotation gets /Contents, the words its rectangle covers (or, in order, those --links '["...", ...]'
    gives), and each page with annotations /Tabs /S, so the tab order follows the structure;
  - the report gains "ua": what the step marked and wrote.
  Check the result with veraPDF: /opt/verapdf/verapdf --flavour ua1 FILE.pdf (renderers/print-parts.mjs, verapdf()).
"""
import json
import re
import sys

from pypdf import PdfReader, PdfWriter
from pypdf.generic import (ArrayObject, BooleanObject, ByteStringObject, ContentStream, DictionaryObject, FloatObject, NameObject, NumberObject, StreamObject,
                           TextStringObject)


# ---- chat 14b (AL14-5): the page's own content stream, read and rewritten by pypdf's ContentStream

def _cmap(font):
    """A Type 3 font's /ToUnicode as {code: text}, from its bfchar and bfrange sections (Skia writes one-byte codes)."""
    tu = font.get("/ToUnicode")
    out = {}
    if tu is None:
        return out
    data = tu.get_object().get_data().decode("latin-1")
    hx = lambda h: bytes.fromhex(h).decode("utf-16-be")
    for sec in re.findall(r"beginbfchar(.*?)endbfchar", data, re.S):
        for a, b in re.findall(r"<([0-9A-Fa-f]+)>\s*<([0-9A-Fa-f]+)>", sec):
            out[int(a, 16)] = hx(b)
    for sec in re.findall(r"beginbfrange(.*?)endbfrange", data, re.S):
        for a, b, c in re.findall(r"<([0-9A-Fa-f]+)>\s*<([0-9A-Fa-f]+)>\s*<([0-9A-Fa-f]+)>", sec):
            lo, hi, base = int(a, 16), int(b, 16), bytes.fromhex(c)
            for i, code in enumerate(range(lo, hi + 1)):
                v = int.from_bytes(base, "big") + i
                out[code] = v.to_bytes(len(base), "big").decode("utf-16-be")
    return out


def _raw(x):
    """A string operand's bytes as the file holds them (pypdf reads a hex string as text where it can)."""
    return x.get_original_bytes() if hasattr(x, "get_original_bytes") else bytes(x)


def _mul(m, n):
    a, b, c, d, e, f = m
    p, q, r, s_, t, u = n
    return [a * p + b * r, a * q + b * s_, c * p + d * r, c * q + d * s_, e * p + f * r + t, e * q + f * s_ + u]


def _text_objects(ops):
    """Each BT ... ET as (start, end) indices into ops."""
    out, st = [], None
    for i, (_, op) in enumerate(ops):
        if op == b"BT":
            st = i
        elif op == b"ET" and st is not None:
            out.append((st, i))
            st = None
    return out


def _signature(ops, a, b, dec=None):
    """A text object's drawing without its font names: what a halo copy and its fill share. With dec (chat 15, CR-11), each
    string is read as its words, so a halo copy in a Type 3 font (one-byte codes) matches its fill in a CID TrueType font
    (two-byte glyph ids)."""
    out, font, sizes = [], None, set()
    for args, op in ops[a + 1:b]:
        if op == b"Tf":
            font = str(args[0])
            # with dec, a font switch is not part of the drawing: Chromium splits a Type 3 halo across fonts of 256 glyphs
            # each, where the fill's CID font holds them all (the sizes still meet, in the size list below)
            if dec is None:
                out.append((op, [x for x in args if not isinstance(x, NameObject)]))
            else:
                sizes.add(float(args[1]))
        elif dec is not None and op == b"Tj":
            out.append((op, [dec(font, args[0])]))
        else:
            out.append((op, list(args)))
    if dec is not None:
        out.append((b"sizes", sorted(sizes)))
    return out


def _decoder(fonts):
    """(font name, string operand) -> its words by the font's /ToUnicode: one-byte codes for a simple or Type 3 font, two
    for a Type 0 font with Identity-H (chat 15, CR-11: the static TrueType faces embed as CID TrueType)."""
    maps = {}

    def dec(name, s):
        f = fonts.get(name)
        if f is None:
            return None
        f = f.get_object()
        if name not in maps:
            maps[name] = (_cmap(f), 2 if f.get("/Subtype") == "/Type0" else 1)
        cm, wdt = maps[name]
        raw = _raw(s)
        codes = [int.from_bytes(raw[i:i + wdt], "big") for i in range(0, len(raw) - wdt + 1, wdt)]
        return "".join(cm.get(c, "") for c in codes)
    return dec


def halo_paths(page, rep, writer, mixed=False):
    """Chromium writes a halo label twice, the halo's copy first in its own Type 3 font; that copy becomes paths, each glyph
    drawn once as a form (its outline from the font's own glyph procedure) and placed where the text drew it."""
    fonts = page["/Resources"].get_object().get("/Font") or {}
    forms = {}

    def form(font_name, glyph, proc_data, d1):
        key = (font_name, glyph)
        if key not in forms:
            st = StreamObject()
            st.set_data(re.sub(rb"^\s*(?:-?[\d.]+\s+){6}d1\s*", b"", proc_data, count=1))
            st.update({NameObject("/Type"): NameObject("/XObject"), NameObject("/Subtype"): NameObject("/Form"),
                       NameObject("/BBox"): ArrayObject([FloatObject(x) for x in d1]),
                       NameObject("/Resources"): DictionaryObject()})
            forms[key] = (NameObject(f"/OAh{len(forms) + 1}"), writer._add_object(st.flate_encode()))
        return forms[key][0]
    cs = ContentStream(page.get_contents(), page.pdf)
    ops = cs.operations
    tos = _text_objects(ops)
    dec = _decoder(fonts)
    plain = {b"Tf", b"Tm", b"Td", b"Tj"}
    repl = {}
    for (a, b), (c, d) in zip(tos, tos[1:]):
        if any(op != b"q" and op != b"Q" and op not in (b"rg", b"RG", b"gs", b"g", b"G", b"cs", b"CS", b"sc", b"SC", b"scn", b"SCN") for _, op in ops[b + 1:c]):
            continue
        if _signature(ops, a, b, dec) != _signature(ops, c, d, dec):
            continue
        body = ops[a + 1:b]
        if any(op not in plain for _, op in body):
            rep["halo_skipped"] = rep.get("halo_skipped", 0) + 1
            continue
        names = {str(args[0]) for args, op in body if op == b"Tf"}
        fill_names = {str(args[0]) for args, op in ops[c + 1:d] if op == b"Tf"}
        t3 = lambda n: fonts.get(n) is not None and fonts[n].get_object().get("/Subtype") == "/Type3"
        # mixed (the press file only, chat 15): Chromium may set some of a halo's glyphs in the face's own CID font, painted
        # under the fill's identical glyphs; those are left out, the Type 3 glyphs become paths
        ok = all(t3(n) for n in names) if not mixed else (any(t3(n) for n in names) and all(
            t3(n) or (fonts.get(n) is not None and fonts[n].get_object().get("/Subtype") == "/Type0") for n in names))
        if names & fill_names or not ok:
            continue
        out, tlm, font, size = [], None, None, None
        for args, op in body:
            if op == b"Tf":
                font_name = str(args[0])
                font, size = fonts[font_name].get_object(), float(args[1])
                if font.get("/Subtype") != "/Type3":
                    font = None   # mixed: a CID glyph of the halo, painted under the fill's own; left out
            elif op == b"Tm":
                tlm = [float(x) for x in args]
            elif op == b"Td":
                tlm = _mul([1, 0, 0, 1, float(args[0]), float(args[1])], tlm)
            elif op == b"Tj" and font is None:
                continue
            elif op == b"Tj":
                fm = [float(x) for x in font["/FontMatrix"]]
                enc = font["/Encoding"].get_object()["/Differences"]
                names_by_code, code = {}, 0
                for x in enc:
                    if isinstance(x, NameObject):
                        names_by_code[code] = str(x)
                        code += 1
                    else:
                        code = int(x)
                procs = font["/CharProcs"].get_object()
                first = int(font.get("/FirstChar", 0))
                widths = [float(x) for x in font.get("/Widths", [])]
                tm = list(tlm)
                for byte in _raw(args[0]):
                    gname = names_by_code[byte]
                    gl = ContentStream(procs[gname].get_object(), page.pdf).operations
                    d1 = next(([float(x) for x in g_args[2:6]] for g_args, g_op in gl if g_op == b"d1"), None)
                    gl = [(g_args, g_op) for g_args, g_op in gl if g_op not in (b"d0", b"d1")]
                    m = _mul(_mul(fm, [size, 0, 0, size, 0, 0]), tm)
                    out.append(([], b"q"))
                    out.append(([FloatObject(round(x, 6)) for x in m], b"cm"))
                    if d1 is None:
                        out.extend(gl)
                    else:
                        out.append(([form(font_name, gname, procs[gname].get_object().get_data(), d1)], b"Do"))
                    out.append(([], b"Q"))
                    w = widths[byte - first] if 0 <= byte - first < len(widths) else 0
                    tm = _mul([1, 0, 0, 1, w * fm[0] * size, 0], tm)
        repl[(a, b)] = out
        rep["halo_paths"] = rep.get("halo_paths", 0) + 1
    if not repl:
        return False
    new = []
    i = 0
    while i < len(ops):
        hit = next(((a, b) for (a, b) in repl if a == i), None)
        if hit:
            new.extend(repl[hit])
            i = hit[1] + 1
        else:
            new.append(ops[i])
            i += 1
    cs.operations = new
    page.replace_contents(cs)
    if forms:
        res = page["/Resources"].get_object()
        xo = res.get("/XObject")
        xo = xo.get_object() if xo is not None else DictionaryObject()
        for name, ref in forms.values():
            xo[name] = ref
        res[NameObject("/XObject")] = xo
        rep["halo_forms"] = rep.get("halo_forms", 0) + len(forms)
    return True


def drop_unused_type3(writer, rep):
    """Chat 15 (CR-11): once each halo copy is drawn as paths, a page's Type 3 font that no text on the page sets any more
    leaves the page's resources, so the file lists no Type 3 face (the static TrueType faces carry every word). A font
    dictionary two pages share is left alone."""
    owners = {}
    for pg in writer.pages:
        fd = pg["/Resources"].get_object().get("/Font")
        if fd is not None and hasattr(fd, "idnum"):
            owners[fd.idnum] = owners.get(fd.idnum, 0) + 1
    for pg in writer.pages:
        res = pg["/Resources"].get_object()
        fd_ref = res.get("/Font")
        if fd_ref is None or (hasattr(fd_ref, "idnum") and owners.get(fd_ref.idnum, 0) > 1):
            continue
        fd = fd_ref.get_object()
        used = {str(a[0]) for a, op in ContentStream(pg.get_contents(), writer).operations if op == b"Tf"}
        for k in list(fd.keys()):
            if k not in used and fd[k].get_object().get("/Subtype") == "/Type3":
                del fd[k]
                rep["type3_dropped"] = rep.get("type3_dropped", 0) + 1


def actual_text(page, own, rep):
    """Each marked-content sequence whose words are one of own's, set in capitals, takes own's words as /ActualText."""
    fonts = page["/Resources"].get_object().get("/Font") or {}
    dec = _decoder(fonts)
    cs = ContentStream(page.get_contents(), page.pdf)
    ops = cs.operations
    want = {re.sub(r"\s+", "", w.upper()).replace("\u02bc", "\u2019"): w for w in own}
    # the sequences with an MCID, each with its words as the file maps them (an inner /ActualText counts as its words)
    seqs, stack, font = [], [], None
    for i, (args, op) in enumerate(ops):
        if op in (b"BDC", b"BMC"):
            props = args[1] if op == b"BDC" and len(args) > 1 else None
            props = props.get_object() if hasattr(props, "get_object") else props
            mcid = props.get("/MCID") if isinstance(props, dict) else None
            act = props.get("/ActualText") if isinstance(props, dict) else None
            stack.append({"i": i, "mcid": mcid, "act": act, "text": [], "skip": act is not None})
        elif op == b"EMC" and stack:
            s = stack.pop()
            s["end"] = i
            words = "".join(s["text"]) if s["act"] is None else str(s["act"])
            if stack:
                stack[-1]["text"].append(words)
            if s["mcid"] is not None:
                seqs.append(s)
        elif op == b"Tf":
            font = str(args[0])
        elif op == b"Tj" and stack and font:
            if not any(x["skip"] for x in stack):
                stack[-1]["text"].append(dec(font, args[0]) or "")
    edits = []
    for s in seqs:
        key = re.sub(r"\s+", "", "".join(s["text"])).replace("\u02bc", "\u2019")
        if key in want:
            bts = [j for j in range(s["i"], s["end"]) if ops[j][1] == b"BT"]
            ets = [j for j in range(s["i"], s["end"]) if ops[j][1] == b"ET"]
            if bts and ets:
                edits.append((bts[0], ets[-1], want[key]))
    if not edits:
        return 0
    new, inner = [], 0
    starts = {a: w for a, _, w in edits}
    ends = {b for _, b, _ in edits}
    inside = False
    for j, (args, op) in enumerate(ops):
        if j in starts:
            new.append(([NameObject("/Span"), DictionaryObject({NameObject("/ActualText"): TextStringObject(starts[j])})], b"BDC"))
            inside = True
        if inside and op == b"BDC" and len(args) > 1 and isinstance(args[1], dict) and "/ActualText" in args[1] and "/MCID" not in args[1]:
            inner += 1
            continue
        if inside and op == b"EMC" and inner:
            inner -= 1
            continue
        new.append((args, op))
        if j in ends:
            new.append(([], b"EMC"))
            inside = False
    cs.operations = new
    page.replace_contents(cs)
    rep.setdefault("actual_text", []).extend(w for _, _, w in edits)
    return len(edits)


def _letters(t):
    return re.sub(r"[^0-9a-z]", "", str(t).casefold().replace("&", "and"))


def outline_items(root):
    """Every bookmark of the file, in order, as its dictionary."""
    out = []
    ol = root.get("/Outlines")

    def run(node, depth=0):
        n = 0
        while node is not None and depth < 50 and n < 10000:
            it = node.get_object()
            out.append(it)
            if "/First" in it:
                run(it["/First"], depth + 1)
            node = it.get("/Next")
            n += 1
    if ol is not None and "/First" in ol.get_object():
        run(ol.get_object()["/First"])
    return out


def outline_titles(root, own, rep):
    """PR-S6 (chat 14b): each bookmark whose letters are one of own's takes own's words as its title.
    Apply 3 (B25): two headings may share their letters and differ in a mark ("Who sets the hours?" on the cover and "Who
    sets the hours" on page 5). Each bookmark then takes the next of own's titles with those letters, in the file's order,
    and the last one serves any bookmark after it; before, the later title named both."""
    want = {}
    for x in own:
        if _letters(x):
            want.setdefault(_letters(x), []).append(x)
    done = []
    for it in outline_items(root):
        t = it.get("/Title")
        k = _letters(t) if t is not None else None
        if k in want:
            w = want[k].pop(0) if len(want[k]) > 1 else want[k][0]
            if str(t) != w:
                it[NameObject("/Title")] = TextStringObject(w)
                done.append(w)
    rep["outline_titles"] = done
    return len(done)


def _mcid_texts(page):
    """{MCID: its words as the file maps them} for one page's content (Tj and TJ, an inner /ActualText as its words)."""
    fonts = page["/Resources"].get_object().get("/Font") or {}
    dec = _decoder(fonts)
    out, stack, font = {}, [], None
    for args, op in ContentStream(page.get_contents(), page.pdf).operations:
        if op in (b"BDC", b"BMC"):
            props = args[1] if op == b"BDC" and len(args) > 1 else None
            props = props.get_object() if hasattr(props, "get_object") else props
            stack.append({"mcid": props.get("/MCID") if isinstance(props, dict) else None,
                          "act": props.get("/ActualText") if isinstance(props, dict) else None, "text": []})
        elif op == b"EMC" and stack:
            s = stack.pop()
            words = "".join(s["text"]) if s["act"] is None else str(s["act"])
            if stack:
                stack[-1]["text"].append(words)
            if s["mcid"] is not None:
                out[int(s["mcid"])] = out.get(int(s["mcid"]), "") + words
        elif op == b"Tf":
            font = str(args[0])
        elif op == b"Tj" and stack and font and not any(x["act"] is not None for x in stack):
            stack[-1]["text"].append(dec(font, args[0]) or "")
        elif op == b"TJ" and stack and font and not any(x["act"] is not None for x in stack):
            stack[-1]["text"].append("".join(dec(font, x) or "" for x in args[0] if not isinstance(x, (int, float, FloatObject, NumberObject))))
    return out


def _mcid_runs(page):
    """{MCID: [(y, words), ...]}: each text-showing run of a page's content with its baseline's height on the page, so a
    step can tell where a sequence's words start a new line (chat 15b, AX-6 and PR-6)."""
    fonts = page["/Resources"].get_object().get("/Font") or {}
    dec = _decoder(fonts)
    out, stack, font = {}, [], None
    ctm, cst = [1, 0, 0, 1, 0, 0], []
    tm, tlm, tl = [1, 0, 0, 1, 0, 0], [1, 0, 0, 1, 0, 0], 0.0
    fl = lambda v: float(v)
    for args, op in ContentStream(page.get_contents(), page.pdf).operations:
        if op == b"q":
            cst.append(list(ctm))
        elif op == b"Q" and cst:
            ctm = cst.pop()
        elif op == b"cm":
            ctm = _mul([fl(x) for x in args], ctm)
        elif op == b"BT":
            tm, tlm = [1, 0, 0, 1, 0, 0], [1, 0, 0, 1, 0, 0]
        elif op == b"Tm":
            tm = [fl(x) for x in args]; tlm = list(tm)
        elif op in (b"Td", b"TD"):
            if op == b"TD":
                tl = -fl(args[1])
            tlm = _mul([1, 0, 0, 1, fl(args[0]), fl(args[1])], tlm); tm = list(tlm)
        elif op == b"TL":
            tl = fl(args[0])
        elif op == b"T*":
            tlm = _mul([1, 0, 0, 1, 0, -tl], tlm); tm = list(tlm)
        elif op in (b"BDC", b"BMC"):
            props = args[1] if op == b"BDC" and len(args) > 1 else None
            props = props.get_object() if hasattr(props, "get_object") else props
            stack.append({"mcid": props.get("/MCID") if isinstance(props, dict) else None,
                          "act": props.get("/ActualText") if isinstance(props, dict) else None})
        elif op == b"EMC" and stack:
            stack.pop()
        elif op == b"Tf":
            font = str(args[0])
        elif op in (b"Tj", b"TJ") and stack and font:
            mc = next((x["mcid"] for x in reversed(stack) if x["mcid"] is not None), None)
            if mc is None:
                continue
            inner = next((x["act"] for x in reversed(stack) if x["act"] is not None), None)
            if op == b"Tj":
                t = dec(font, args[0]) or ""
            else:
                t = "".join(dec(font, x) or "" for x in args[0] if not isinstance(x, (int, float, FloatObject, NumberObject)))
            y = round(_mul(tm, ctm)[5], 1)
            runs = out.setdefault(int(mc), [])
            if inner is not None:
                if not runs or runs[-1][2] is not inner:
                    runs.append((y, str(inner), inner))
            else:
                runs.append((y, t, None))
    return {k: [(y, t) for y, t, _ in v] for k, v in out.items()}


def space_glyphs(page, rep):
    """AX-6, PR-6 (chat 15b), with --ua: where a marked-content sequence's words wrap to a new line, Chromium draws no space
    (the line's last space hangs), so a tag's text joins two words ("What youcan do"). After the last run of each line whose
    words end in a letter, figure or punctuation (not a space and not a hyphen, soft or hard), and before a next line in the
    same sequence that starts with no space, this writes one space glyph in the run's own font: `<code> Tj`, the code the
    font's /ToUnicode maps to U+0020. A space has no ink, and the next line is placed by Td, TD, T* or Tm from the line
    matrix, so nothing moves on the page. A font with no space in its subset is left as it is (counted)."""
    fonts = page["/Resources"].get_object().get("/Font") or {}
    dec = _decoder(fonts)
    spaces, wide = {}, {}
    for name, f in fonts.items():
        f = f.get_object()
        code = next((c for c, u in _cmap(f).items() if u == " "), None)
        if code is not None:
            spaces[str(name)] = code
            wide[str(name)] = 2 if f.get("/Subtype") == "/Type0" else 1
    ops = ContentStream(page.get_contents(), page.pdf).operations
    ctm, cst = [1, 0, 0, 1, 0, 0], []
    tm, tlm, tl = [1, 0, 0, 1, 0, 0], [1, 0, 0, 1, 0, 0], 0.0
    fl = lambda v: float(v)
    stack, font, prev, inserts, missing = [], None, None, [], 0
    for i, (args, op) in enumerate(ops):
        if op == b"q":
            cst.append(list(ctm))
        elif op == b"Q" and cst:
            ctm = cst.pop()
        elif op == b"cm":
            ctm = _mul([fl(x) for x in args], ctm)
        elif op == b"BT":
            tm, tlm = [1, 0, 0, 1, 0, 0], [1, 0, 0, 1, 0, 0]
        elif op == b"Tm":
            tm = [fl(x) for x in args]; tlm = list(tm)
        elif op in (b"Td", b"TD"):
            if op == b"TD":
                tl = -fl(args[1])
            tlm = _mul([1, 0, 0, 1, fl(args[0]), fl(args[1])], tlm); tm = list(tlm)
        elif op == b"TL":
            tl = fl(args[0])
        elif op == b"T*":
            tlm = _mul([1, 0, 0, 1, 0, -tl], tlm); tm = list(tlm)
        elif op in (b"BDC", b"BMC"):
            props = args[1] if op == b"BDC" and len(args) > 1 else None
            props = props.get_object() if hasattr(props, "get_object") else props
            stack.append(props.get("/MCID") if isinstance(props, dict) else None)
            prev = None
        elif op == b"EMC":
            if stack:
                stack.pop()
            prev = None
        elif op == b"Tf":
            font = str(args[0])
        elif op in (b"Tj", b"TJ") and font:
            mc = next((x for x in reversed(stack) if x is not None), None)
            if op == b"Tj":
                t = dec(font, args[0]) or ""
            else:
                t = "".join(dec(font, x) or "" for x in args[0] if not isinstance(x, (int, float, FloatObject, NumberObject)))
            y = round(_mul(tm, ctm)[5], 1)
            if mc is not None and prev and prev[0] == mc and abs(prev[1] - y) > 1 and t and not t[0].isspace():
                pt = prev[2]
                if pt and not pt[-1].isspace() and pt[-1] not in "-\u00ad\u2010\u2011":
                    if prev[3] in spaces:
                        inserts.append((prev[4], prev[3]))
                    else:
                        missing += 1
            if mc is not None and t:
                prev = (mc, y, t, font, i)
    if not inserts:
        rep["space_glyphs"] = rep.get("space_glyphs", 0)
        rep["space_glyphs_missing"] = rep.get("space_glyphs_missing", 0) + missing
        return 0
    after = {}
    for j, f in inserts:
        after[j] = f
    new = []
    for j, (args, op) in enumerate(ops):
        new.append((args, op))
        if j in after:
            f = after[j]
            code = spaces[f].to_bytes(wide[f], "big")
            new.append(([ByteStringObject(code)], b"Tj"))
    cs = ContentStream(page.get_contents(), page.pdf)
    cs.operations = new
    page.replace_contents(cs)
    rep["space_glyphs"] = rep.get("space_glyphs", 0) + len(inserts)
    rep["space_glyphs_missing"] = rep.get("space_glyphs_missing", 0) + missing
    return len(inserts)


def line_spaces(writer, rep):
    """AX-6, PR-6 (chat 15b), with --ua: Chromium leaves out the space where a line wraps, so a reading file's tags join the
    last word of one line to the first of the next ("hoursfrom 9 a.m."). Each structure element whose kids are marked
    content only, and whose words run over more than one line, takes its words with a space at each line break as its
    /ActualText (a soft hyphen's break joins the word's halves instead). An element that already has /ActualText keeps it."""
    runs = {}
    for pg in writer.pages:
        ref = pg.indirect_reference
        runs[ref.idnum if ref is not None else id(pg)] = _mcid_runs(pg)
    done = [0]

    def leaf_runs(el, pg):
        k = el.get("/K")
        k = k.get_object() if hasattr(k, "get_object") else k
        out = []
        for it in (k if isinstance(k, list) else [k]):
            it = it.get_object() if hasattr(it, "get_object") else it
            if isinstance(it, int) and not isinstance(it, bool):
                out += runs.get(pg, {}).get(int(it), [])
            elif isinstance(it, dict) and "/MCID" in it and "/S" not in it:
                p2 = it.get("/Pg")
                out += runs.get(p2.idnum if hasattr(p2, "idnum") else pg, {}).get(int(it["/MCID"]), [])
            else:
                return None   # a structure kid: left as it is
        return out

    def visit(el, pg, depth=0):
        if depth > 80 or not isinstance(el, dict):
            return
        p = el.get("/Pg")
        pg = p.idnum if hasattr(p, "idnum") else pg
        rr = leaf_runs(el, pg) if "/S" in el else None
        if rr:
            plain = "".join(t for _, t in rr)
            words, py = "", None
            for y, t in rr:
                if py is not None and abs(y - py) > 1 and t:
                    m = re.search(r"\u00ad-?$", words)
                    if m:
                        words = words[:m.start()]
                    elif words and not words[-1].isspace() and not t[0].isspace():
                        words += " "
                words += t
                py = y
            words = words.replace("\u00ad", "")   # a soft hyphen that did not break is no letter a reader hears
            if words != plain and "/ActualText" not in el:
                el[NameObject("/ActualText")] = TextStringObject(words)
                done[0] += 1
            return
        k = el.get("/K")
        k = k.get_object() if hasattr(k, "get_object") else k
        for it in (k if isinstance(k, list) else [k]):
            it = it.get_object() if hasattr(it, "get_object") else it
            if isinstance(it, dict) and "/S" in it:
                visit(it, pg, depth + 1)

    st = writer._root_object.get("/StructTreeRoot")
    if st is not None:
        k = st.get_object().get("/K")
        k = k.get_object() if hasattr(k, "get_object") else k
        for it in (k if isinstance(k, list) else [k]):
            it = it.get_object() if hasattr(it, "get_object") else it
            if isinstance(it, dict):
                visit(it, None)
    rep["line_spaces"] = done[0]
    return done[0]


def heading_actual(writer, own, rep):
    """AX-6, PR-6 (chat 15b): Chromium writes a heading broken over two lines as its lines' words with nothing between
    ("What youcan do"), and a heading a style sets in capitals in capitals. Each heading structure element (H, H1 to H6)
    whose letters are one of own's (the heading's own words, lines joined by a space) and whose text is not those words
    takes them as its /ActualText, so a screen reader and extraction read whole words in their own case.
    Apply 3, the fix turn (the accessibility lead's M2): two headings may share their letters and differ in a mark ("Who
    sets the hours?" on the cover, "Who sets the hours" on page 5). Among own's entries with the heading's letters, the
    heading takes the one whose marks are its own (the two compared with their spaces taken out), and the first where none
    matches; a heading whose text already equals an entry, a no-break space read as a space, takes none."""
    want = {}
    for x in own:
        if _letters(x):
            want.setdefault(_letters(x), []).append(x)
    plain = lambda v: str(v).replace("\u00a0", " ")
    sig = lambda v: re.sub(r"\s+", "", plain(v)).casefold()
    texts = {}
    for pg in writer.pages:
        ref = pg.indirect_reference
        texts[ref.idnum if ref is not None else id(pg)] = _mcid_texts(pg)
    done = []

    def kids_text(el, pg):
        k = el.get("/K")
        k = k.get_object() if hasattr(k, "get_object") else k
        items = k if isinstance(k, list) else [k]
        out = ""
        for it in items:
            it = it.get_object() if hasattr(it, "get_object") else it
            if isinstance(it, int) and not isinstance(it, bool):
                out += texts.get(pg, {}).get(int(it), "")
            elif isinstance(it, dict):
                p2 = it.get("/Pg")
                p2 = p2.idnum if hasattr(p2, "idnum") else pg
                if it.get("/Type") == "/MCR" or "/MCID" in it and "/S" not in it:
                    out += texts.get(p2, {}).get(int(it.get("/MCID")), "")
                elif "/S" in it:
                    out += kids_text(it, p2)
        return out

    def visit(el, pg, depth=0):
        if depth > 80 or not isinstance(el, dict):
            return
        p = el.get("/Pg")
        pg = p.idnum if hasattr(p, "idnum") else pg
        s = str(el.get("/S") or "")
        if re.fullmatch(r"/H[1-6]?", s) and "/ActualText" not in el:
            t = kids_text(el, pg)
            k = _letters(t)
            if k in want and plain(t) not in [plain(c) for c in want[k]]:
                pick = next((c for c in want[k] if sig(c) == sig(t)), want[k][0])
                el[NameObject("/ActualText")] = TextStringObject(pick)
                done.append(pick)
            return
        k = el.get("/K")
        k = k.get_object() if hasattr(k, "get_object") else k
        for it in (k if isinstance(k, list) else [k]):
            it = it.get_object() if hasattr(it, "get_object") else it
            if isinstance(it, dict) and "/S" in it:
                visit(it, pg, depth + 1)

    st = writer._root_object.get("/StructTreeRoot")
    if st is not None:
        st = st.get_object()
        k = st.get("/K")
        k = k.get_object() if hasattr(k, "get_object") else k
        for it in (k if isinstance(k, list) else [k]):
            it = it.get_object() if hasattr(it, "get_object") else it
            if isinstance(it, dict):
                visit(it, None)
    rep["heading_actual_text"] = done
    return len(done)


# a kerning span's own words (Spec 17b): one letter alone, the r or the capital that kerns before it, or an apostrophe alone
KERN_PIECE = re.compile(r"[rFTWY\u00dd\u2019]")


def kern_actual(writer, kern, rep):
    """B26 (Apply 3b; the accessibility lead's R15, item 5), with --kern: Chromium writes a kerning span (the r alone of
    Spec 17b, a display apostrophe's) as a structure element of its own, /NonStruct, so a heading or paragraph that holds
    one is cut into pieces, and a line that wraps right after a span can lose its space; nothing
    mended a /P. Each /H, /H1 to /H6 or /P that holds such a span (a structure kid whose whole text is one letter, the r or
    the capital before it, or an apostrophe alone) and whose letters are one of kern's (the block's own
    source words, whole, in their own case, a space at each line break, no soft hyphen) takes those words as its
    /ActualText. Among entries with the element's letters it takes the one whose marks are its own, as heading_actual()
    does. An element that already has /ActualText keeps it when it reads the same (white space collapsed) and is reported
    when it does not. The spans' own elements take nothing."""
    want = {}
    for x in kern:
        if _letters(x):
            want.setdefault(_letters(x), []).append(x)
    flat = lambda v: re.sub(r"\s+", " ", str(v).replace("\u00a0", " ").replace("\u00ad", "")).strip()
    sig = lambda v: re.sub(r"\s+", "", flat(v)).casefold()
    texts = {}
    for pg in writer.pages:
        ref = pg.indirect_reference
        texts[ref.idnum if ref is not None else id(pg)] = _mcid_texts(pg)
    done, differ, found = [], [], set()

    def kids(el):
        k = el.get("/K")
        k = k.get_object() if hasattr(k, "get_object") else k
        return [it.get_object() if hasattr(it, "get_object") else it for it in (k if isinstance(k, list) else [k])]

    def kids_text(el, pg):
        out = ""
        for it in kids(el):
            if isinstance(it, int) and not isinstance(it, bool):
                out += texts.get(pg, {}).get(int(it), "")
            elif isinstance(it, dict):
                p2 = it.get("/Pg")
                p2 = p2.idnum if hasattr(p2, "idnum") else pg
                if it.get("/Type") == "/MCR" or "/MCID" in it and "/S" not in it:
                    out += texts.get(p2, {}).get(int(it.get("/MCID")), "")
                elif "/S" in it:
                    out += str(it["/ActualText"]) if "/ActualText" in it else kids_text(it, p2)
        return out

    def visit(el, pg, depth=0):
        if depth > 80 or not isinstance(el, dict):
            return
        p = el.get("/Pg")
        pg = p.idnum if hasattr(p, "idnum") else pg
        s = str(el.get("/S") or "")
        if re.fullmatch(r"/H[1-6]?|/P", s):
            if any(isinstance(it, dict) and "/S" in it and KERN_PIECE.fullmatch(kids_text(it, pg)) for it in kids(el)):
                k = _letters(kids_text(el, pg))
                if k in want:
                    t = kids_text(el, pg)
                    pick = next((c for c in want[k] if sig(c) == sig(t)), want[k][0])
                    found.add(pick)
                    if "/ActualText" not in el:
                        el[NameObject("/ActualText")] = TextStringObject(flat(pick))
                        done.append(flat(pick))
                    elif flat(el["/ActualText"]) != flat(pick):
                        differ.append([flat(el["/ActualText"]), flat(pick)])
            if s != "/P":
                return
        for it in kids(el):
            if isinstance(it, dict) and "/S" in it:
                visit(it, pg, depth + 1)

    st = writer._root_object.get("/StructTreeRoot")
    if st is not None:
        for it in kids(st.get_object()):
            if isinstance(it, dict):
                visit(it, None)
    rep["kern_actual_text"] = done
    rep["kern_actual_differ"] = differ
    rep["kern_actual_missing"] = [x for x in kern if x not in found]
    return len(done)


def walk(node, out, depth=0):
    if depth > 80:
        return
    node = node.get_object() if hasattr(node, "get_object") else node
    if isinstance(node, dict):
        s = node.get("/S")
        if s is not None:
            out.append({"s": str(s), "alt": str(node.get("/Alt")) if node.get("/Alt") is not None else None,
                        "actual": str(node.get("/ActualText")) if node.get("/ActualText") is not None else None})
        k = node.get("/K")
        if k is not None:
            walk(k, out, depth + 1)
    elif isinstance(node, list):
        for x in node:
            walk(x, out, depth + 1)


def manifest_title(path, manifest=None):
    """The title of FILE's entry in the exports manifest: (title or None, the manifest's path or None)."""
    from pathlib import Path
    f = Path(path).resolve()
    ms = [Path(manifest)] if manifest else sorted(f.parent.glob("*_Phase-4-Exports-Manifest.json"))
    for m in reversed(ms):
        try:
            man = json.loads(m.read_text(encoding="utf-8"))
        except (OSError, ValueError):
            continue
        for e in man.get("files", []):
            if e.get("file") == f.name:
                return e.get("title"), str(m)
    return None, (str(ms[-1]) if ms else None)

# ---- chat 15 (Engineer P; AL15a-8): the PDF/UA-1 parts Chromium leaves out

_PATH_START = {b"m", b"re"}
_PATH_CONT = {b"l", b"c", b"v", b"y", b"h", b"W", b"W*"}
_PATH_PAINT = {b"S", b"s", b"f", b"F", b"f*", b"B", b"B*", b"b", b"b*", b"n"}
_SHOW = {b"Tj", b"TJ", b"'", b'"'}


def ua_artifacts(page, writer, foot_zone, rep):
    """Mark each painting operation outside any marked-content sequence as an artifact: pagination in the foot zone, else
    layout. Content already tagged, or already an artifact, is left as it is."""
    from pypdf.generic import ContentStream, NumberObject
    ops = ContentStream(page.get_contents(), writer).operations
    y_foot = float(page.mediabox.bottom) + foot_zone
    out, depth, ctm, st, tm, tlm = [], 0, [1, 0, 0, 1, 0, 0], [], [1, 0, 0, 1, 0, 0], [1, 0, 0, 1, 0, 0]
    path_at, path_ys = None, []
    n = {"pagination": 0, "layout": 0}

    def kind(ys):
        return "pagination" if ys and max(ys) <= y_foot + 0.01 else "layout"

    def bdc(k):
        d = DictionaryObject({NameObject("/Type"): NameObject("/Pagination" if k == "pagination" else "/Layout")})
        if k == "pagination":
            d[NameObject("/Subtype")] = NameObject("/Footer")
        n[k] += 1
        return ([NameObject("/Artifact"), d], b"BDC")

    for args, op in ops:
        if op in (b"BDC", b"BMC"):
            depth += 1
        elif op == b"EMC":
            depth = max(0, depth - 1)
        if op == b"q":
            st.append(list(ctm))
        elif op == b"Q":
            ctm = st.pop() if st else ctm
        elif op == b"cm":
            ctm = _mul([float(x) for x in args], ctm)
        elif op == b"BT":
            tm, tlm = [1, 0, 0, 1, 0, 0], [1, 0, 0, 1, 0, 0]
        elif op == b"Tm":
            tm = [float(x) for x in args]
            tlm = list(tm)
        elif op in (b"Td", b"TD"):
            tlm = _mul([1, 0, 0, 1, float(args[0]), float(args[1])], tlm)
            tm = list(tlm)
        if depth == 0 and op in _PATH_START | _PATH_CONT and path_at is None and op in _PATH_START:
            path_at, path_ys = len(out), []
        if path_at is not None and op in _PATH_START | _PATH_CONT:
            vals = [float(x) for x in args]
            if op == b"re":
                x, y, w_, h_ = vals
                pts = [(x, y), (x + w_, y + h_)]
            else:
                pts = [(vals[i], vals[i + 1]) for i in range(0, len(vals) - 1, 2)]
            for (x, y) in pts:
                path_ys.append(ctm[1] * x + ctm[3] * y + ctm[5])
        if path_at is not None and op in _PATH_PAINT:
            out.insert(path_at, bdc(kind(path_ys)))
            out.append((args, op))
            out.append(([], b"EMC"))
            path_at = None
            continue
        if depth == 0 and path_at is None and (op in _SHOW or op in (b"Do", b"sh", b"INLINE IMAGE")):
            if op in _SHOW:
                trm = _mul(tm, ctm)
                ys = [trm[5]]
            else:
                ys = [ctm[5], ctm[1] + ctm[3] + ctm[5]]
            out.append(bdc(kind(ys)))
            out.append((args, op))
            out.append(([], b"EMC"))
            continue
        out.append((args, op))
    cs = ContentStream(None, writer)
    cs.operations = out
    page.replace_contents(cs)
    rep["artifacts_pagination"] = rep.get("artifacts_pagination", 0) + n["pagination"]
    rep["artifacts_layout"] = rep.get("artifacts_layout", 0) + n["layout"]
    return n


def ua_links(page, links, rep):
    """Each /Link annotation's /Contents: the next of --links, else the words its rectangle covers."""
    annots = page.get("/Annots")
    if annots is None:
        return
    page[NameObject("/Tabs")] = NameObject("/S")
    words = []
    page.extract_text(visitor_text=lambda t, cm, tm, fd, fs: words.append((t, _mul(tm, cm)[4], _mul(tm, cm)[5])) if t.strip() else None)
    for a in annots:
        a = a.get_object()
        if a.get("/Subtype") != "/Link" or a.get("/Contents"):
            continue
        if links:
            txt = links.pop(0)
        else:
            x0, y0, x1, y1 = [float(v) for v in a["/Rect"]]
            txt = " ".join(t.strip() for t, x, y in words if x0 - 1 <= x <= x1 + 1 and y0 - 2 <= y <= y1 + 2).strip()
        a[NameObject("/Contents")] = TextStringObject(txt or "Link")
        rep.setdefault("link_contents", []).append(txt)


def ua_lists(writer, rep):
    """PDF/UA-1 7.2-20: an LI holds only Lbl and LBody. Chromium writes an item's words as NonStruct, P and bare marked
    content under the LI; each LI's kids other than Lbl go into one new LBody, and the parent tree follows the moved marked
    content."""
    from pypdf.generic import IndirectObject, NumberObject
    root = writer._root_object.get("/StructTreeRoot")
    if root is None:
        return
    root = root.get_object()
    nums = {}

    def collect(node):
        node = node.get_object()
        if "/Nums" in node:
            arr = node["/Nums"]
            for i in range(0, len(arr), 2):
                nums[int(arr[i])] = arr[i + 1].get_object()
        for kid in node.get("/Kids", []):
            collect(kid)
    if root.get("/ParentTree") is not None:
        collect(root["/ParentTree"])
    page_sp = {}
    for pg in writer.pages:
        if "/StructParents" in pg:
            page_sp[pg.indirect_reference.idnum] = int(pg["/StructParents"])
    moved = 0

    def walk(ref):
        nonlocal moved
        el = ref.get_object()
        if not isinstance(el, DictionaryObject):
            return
        k = el.get("/K")
        kids = list(k) if isinstance(k, ArrayObject) else ([k] if k is not None else [])
        if el.get("/S") == "/LI":
            is_lbl = lambda x: isinstance(x.get_object(), DictionaryObject) and x.get_object().get("/S") in ("/Lbl", "/LBody")
            keep = [x for x in kids if is_lbl(x)]
            move = [x for x in kids if not is_lbl(x)]
            if move:
                lb = DictionaryObject({NameObject("/Type"): NameObject("/StructElem"), NameObject("/S"): NameObject("/LBody"),
                                       NameObject("/P"): ref, NameObject("/K"): ArrayObject(move)})
                if "/Pg" in el:
                    lb[NameObject("/Pg")] = el["/Pg"]
                lb_ref = writer._add_object(lb)
                for x in move:
                    xo = x.get_object()
                    if isinstance(xo, DictionaryObject) and xo.get("/Type") != "/MCR" and "/S" in xo:
                        xo[NameObject("/P")] = lb_ref
                    else:
                        mcid = int(xo["/MCID"]) if isinstance(xo, DictionaryObject) else int(xo)
                        pg = (xo.get("/Pg") if isinstance(xo, DictionaryObject) else None) or el.get("/Pg")
                        sp = page_sp.get(pg.idnum) if pg is not None else None
                        if sp is not None and sp in nums and mcid < len(nums[sp]):
                            nums[sp][mcid] = lb_ref
                el[NameObject("/K")] = ArrayObject(keep + [lb_ref])
                moved += 1
            return
        for x in kids:
            if isinstance(x, IndirectObject):
                walk(x)
    walk(writer._root_object.get("/StructTreeRoot").indirect_reference if hasattr(writer._root_object.get("/StructTreeRoot"), "indirect_reference") and writer._root_object.get("/StructTreeRoot").indirect_reference else writer._root_object.raw_get("/StructTreeRoot"))
    rep["list_items_given_lbody"] = moved


def ua_xmp(title, when):
    t = title.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
    iso = ""
    if when:
        d = when[2:10]
        iso = f"{d[0:4]}-{d[4:6]}-{d[6:8]}T00:00:00Z"
    dates = (f"<xmp:CreateDate>{iso}</xmp:CreateDate><xmp:ModifyDate>{iso}</xmp:ModifyDate>"
             f"<xmp:MetadataDate>{iso}</xmp:MetadataDate>") if iso else ""
    return ('<?xpacket begin="\ufeff" id="W5M0MpCehiHzreSzNTczkc9d"?><x:xmpmeta xmlns:x="adobe:ns:meta/"><rdf:RDF '
            'xmlns:rdf="http://www.w3.org/1999/02/22-rdf-syntax-ns#"><rdf:Description rdf:about="" '
            'xmlns:dc="http://purl.org/dc/elements/1.1/" xmlns:xmp="http://ns.adobe.com/xap/1.0/" '
            'xmlns:pdf="http://ns.adobe.com/pdf/1.3/" xmlns:pdfuaid="http://www.aiim.org/pdfua/ns/id/">'
            '<dc:format>application/pdf</dc:format>'
            f'<dc:title><rdf:Alt><rdf:li xml:lang="x-default">{t}</rdf:li></rdf:Alt></dc:title>{dates}'
            '<pdf:Producer>Chromium; pypdf; pdf_tags.py</pdf:Producer><pdfuaid:part>1</pdfuaid:part>'
            '</rdf:Description></rdf:RDF></x:xmpmeta><?xpacket end="w"?>').encode("utf-8")



def sha(path):
    import hashlib
    with open(path, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()


def pdf_date(path, date=None):
    """The export's date as a PDF date, midnight UTC: --date, else the YYYYMMDD the file's name starts with; else None."""
    import os
    d = date or (re.match(r"(\d{8})_", os.path.basename(path)) or [None, None])[1]
    if not d or not re.fullmatch(r"\d{8}", d):
        return None
    return f"D:{d}000000+00'00'"


def report_of(rd, title):
    root = rd.trailer["/Root"]
    els = []
    if root.get("/StructTreeRoot") is not None:
        walk(root["/StructTreeRoot"], els)
    kinds = [e["s"] for e in els]
    figs = [e for e in els if e["s"] == "/Figure"]
    xmp = root.get("/Metadata")
    meta = rd.metadata or {}
    return {
        "marked": bool(root.get("/MarkInfo") and root["/MarkInfo"].get_object().get("/Marked")),
        "lang": str(root.get("/Lang") or ""),
        "title": meta.get("/Title"),
        "display_doc_title": bool(root.get("/ViewerPreferences") and root["/ViewerPreferences"].get_object().get("/DisplayDocTitle")),
        "xmp_title": bool(xmp and title and title.encode("utf-8") in xmp.get_object().get_data()),
        "encrypted": rd.is_encrypted,
        "pages": len(rd.pages),
        "page_pt": sorted({(round(float(p.mediabox.width), 2), round(float(p.mediabox.height), 2)) for p in rd.pages}),
        "figures": [len(figs), sum(1 for e in figs if e["alt"])],
        "figure_alts": [e["alt"] for e in figs],
        "headings": [k[1:] for k in kinds if k in ("/H1", "/H2", "/H3", "/H4", "/H5", "/H6")],
        "table": "/Table" in kinds and "/TH" in kinds,
        "kinds": sorted(set(kinds)),
        "outline": len(rd.outline) if rd.outline else 0,
        "bookmarks": [str(it.get("/Title")) for it in outline_items(root)],
        "dates": [str(meta.get("/CreationDate") or ""), str(meta.get("/ModDate") or "")],
    }


def report(path, title=None, manifest=None, size=None):
    """PR-S4 (chat 14b): read the file, report on it as it is, write nothing; faults for a title that is not the manifest's."""
    before = sha(path)
    rd = PdfReader(path)
    want, man = manifest_title(path, manifest)
    faults = []
    if title and want and title != want:
        faults.append(f"the title given, {title!r}, is not the manifest's {want!r} ({man})")
    expect = title or want
    rep = report_of(rd, expect)
    if not expect:
        faults.append("no title to check it against: give one, or keep the file beside the exports manifest that lists it")
    elif rep["title"] != expect:
        faults.append(f"/Title is {rep['title']!r}, not {expect!r}")
    if not rep["marked"]:
        faults.append("not tagged: no /MarkInfo /Marked true (AL-67)")
    if not rep["lang"].lower().startswith("en"):
        faults.append(f"/Lang is {rep['lang']!r}, not en-US (AL-67)")
    if not rep["display_doc_title"]:
        faults.append("no /DisplayDocTitle true, so a viewer shows the file's name, not its title (PDF18)")
    if rep["encrypted"]:
        faults.append("the file is encrypted")
    if rep["figures"][1] < rep["figures"][0]:
        faults.append(f"{rep['figures'][0] - rep['figures'][1]} of {rep['figures'][0]} Figures carry no /Alt (AL-67)")
    if size:
        off = [p for p in rep["page_pt"] if abs(p[0] - size[0] * 0.75) > 0.5 or abs(p[1] - size[1] * 0.75) > 0.5]
        if off:
            faults.append(f"page sizes {off} pt, not {size[0] * 0.75:g} by {size[1] * 0.75:g} pt ({size[0]:g} by {size[1]:g} px)")
    after = sha(path)
    if after != before:
        faults.append("the file changed while it was read")
    rep.update({"mode": "report", "title_checked": expect, "manifest": man, "file_unchanged": after == before, "sha256": after, "faults": faults})
    print(json.dumps(rep, ensure_ascii=False))
    return 1 if faults else 0


def main(path, title, size=None, own=None, halo=False, write=False, date=None, outline=None, ua=False, foot_zone=0.0, links=None, kern=None):
    from pypdf.generic import RectangleObject
    rd = PdfReader(path)
    w = PdfWriter(clone_from=rd)
    steps = {}
    for pg in w.pages:
        moved = False
        if halo:
            # with --ua (a reading file, chat 15), a halo whose run also holds CID glyphs is drawn as paths too, its CID
            # glyphs left out under the fill's identical ones, so no Type 3 face stays and the text reads once; A43's
            # document (no --ua) keeps the step exactly as it was
            moved = halo_paths(pg, steps, w, mixed=ua) or moved
        if own:
            moved = bool(actual_text(pg, own, steps)) or moved
        if moved:
            pg.compress_content_streams()
    if halo:
        drop_unused_type3(w, steps)
    if size:
        tw, th = size[0] * 0.75, size[1] * 0.75
        for pg in w.pages:
            top = float(pg.mediabox.top)
            if abs(float(pg.mediabox.width) - tw) < 2 and 0 <= top - th < 2:
                box = RectangleObject([0, top - th, tw, top])
                pg.mediabox = box
                pg.cropbox = box
    root = w._root_object
    if ua:
        ua_rep = {}
        for pg in w.pages:
            space_glyphs(pg, ua_rep)   # AX-6, PR-6 (chat 15b): a space glyph at each wrapped line, before the artifacts step
            ua_artifacts(pg, w, foot_zone, ua_rep)
            ua_links(pg, list(links) if links else None, ua_rep)
            pg.compress_content_streams()
        ua_lists(w, ua_rep)
        steps["ua"] = ua_rep
    if own or outline:
        outline_titles(root, list(outline or []) + list(own or []), steps)
    # AX-6, PR-6 (chat 15b): with --outline, the headings' tags read the same own words (A43's file passes none: unchanged)
    if outline:
        heading_actual(w, list(outline), steps)
    # B26 (R15, item 5): after the headings' own words, before the leaf elements' line breaks
    if kern:
        kern_actual(w, list(kern), steps)
    if ua:
        line_spaces(w, steps)
    root[NameObject("/ViewerPreferences")] = DictionaryObject({NameObject("/DisplayDocTitle"): BooleanObject(True)})
    if (rd.metadata or {}).get("/Title") != title:
        w.add_metadata({"/Title": title})
    # PR-S7 (chat 14b): the dates are the export's own, not the clock's, so an unchanged document keeps its bytes
    when = pdf_date(path, date)
    if when:
        w.add_metadata({"/CreationDate": when, "/ModDate": when})
    if ua:
        st = StreamObject()
        st.set_data(ua_xmp(title, when))
        st.update({NameObject("/Type"): NameObject("/Metadata"), NameObject("/Subtype"): NameObject("/XML")})
        root[NameObject("/Metadata")] = w._add_object(st)
    if "/Metadata" not in root:
        x = ('<?xpacket begin="﻿" id="W5M0MpCehiHzreSzNTczkc9d"?><x:xmpmeta xmlns:x="adobe:ns:meta/"><rdf:RDF '
             'xmlns:rdf="http://www.w3.org/1999/02/22-rdf-syntax-ns#"><rdf:Description rdf:about="" '
             'xmlns:dc="http://purl.org/dc/elements/1.1/"><dc:title><rdf:Alt><rdf:li xml:lang="x-default">'
             + title.replace("&", "&amp;").replace("<", "&lt;") + '</rdf:li></rdf:Alt></dc:title></rdf:Description></rdf:RDF>'
             '</x:xmpmeta><?xpacket end="w"?>').encode("utf-8")
        st = StreamObject()
        st.set_data(x)
        st.update({NameObject("/Type"): NameObject("/Metadata"), NameObject("/Subtype"): NameObject("/XML")})
        root[NameObject("/Metadata")] = w._add_object(st)
    # --write only: main() is the PDF's last step; a report run never reaches here (report() reads and writes nothing)
    assert write
    with open(path, "wb") as f:
        w.write(f)
    rd = PdfReader(path)
    rep = report_of(rd, title)
    rep.update({"mode": "write",
                **({"halo_paths": steps.get("halo_paths", 0), "halo_forms": steps.get("halo_forms", 0), "halo_skipped": steps.get("halo_skipped", 0), "type3_dropped": steps.get("type3_dropped", 0)} if halo else {}),
                **({"actual_text": steps.get("actual_text", []), "actual_text_missing": [x for x in own if x not in steps.get("actual_text", [])]} if own else {}),
                **({"outline_titles": steps.get("outline_titles", [])} if own or outline else {}),
                **({"heading_actual_text": steps.get("heading_actual_text", [])} if outline else {}),
                **({"line_spaces": steps.get("line_spaces", 0)} if ua else {}),
                **({"kern_actual_text": steps.get("kern_actual_text", []), "kern_actual_differ": steps.get("kern_actual_differ", []), "kern_actual_missing": steps.get("kern_actual_missing", [])} if kern else {}),
                **({"ua": dict(steps.get("ua", {}), pdfuaid_part=b"<pdfuaid:part>1</pdfuaid:part>" in rd.trailer["/Root"]["/Metadata"].get_object().get_data())} if ua else {})})
    print(json.dumps(rep, ensure_ascii=False))
    return 0


def cli(argv):
    a = list(argv)
    opt = {}
    for flag in ("--actual", "--manifest", "--date", "--outline", "--foot-zone", "--links", "--kern"):
        if flag in a:
            k = a.index(flag)
            if k + 1 >= len(a):
                print(f"{flag} needs a value", file=sys.stderr)
                return 2
            opt[flag] = a[k + 1]
            del a[k:k + 2]
    flags = {f: f in a for f in ("--write", "--report", "--halo-paths", "--ua")}
    a = [x for x in a if x not in flags]
    unknown = [x for x in a if x.startswith("--")]
    if unknown or not a or len(a) == 3 or len(a) > 4 or (flags["--write"] and flags["--report"]):
        print(__doc__.split("\n\n")[1], file=sys.stderr)
        return 2
    path, title = a[0], (a[1] if len(a) > 1 else None)
    size = (float(a[2]), float(a[3])) if len(a) == 4 else None
    if not flags["--write"]:
        if opt.get("--actual") or flags["--halo-paths"] or opt.get("--date") or opt.get("--outline") or flags["--ua"] or opt.get("--kern"):
            print("--actual, --halo-paths, --date and --outline change the file, so they need --write", file=sys.stderr)
            return 2
        return report(path, title, opt.get("--manifest"), size)
    if not title:
        print("--write needs the document's title", file=sys.stderr)
        return 2
    own = json.loads(opt["--actual"]) if opt.get("--actual") else None
    outline = json.loads(opt["--outline"]) if opt.get("--outline") else None
    return main(path, title, size, own, flags["--halo-paths"], True, opt.get("--date"), outline, flags["--ua"],
                float(opt.get("--foot-zone") or 0), json.loads(opt["--links"]) if opt.get("--links") else None,
                json.loads(opt["--kern"]) if opt.get("--kern") else None)


if __name__ == "__main__":
    sys.exit(cli(sys.argv[1:]))
