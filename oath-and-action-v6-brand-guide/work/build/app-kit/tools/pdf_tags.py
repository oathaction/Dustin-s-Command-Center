"""A tagged PDF's last step and its report (chat 14, Engineer V; AL-67): LinkedIn's document post (A43).

Usage: python3 -I work/build/app-kit/tools/pdf_tags.py FILE.pdf "Document title" [WIDTH_PX HEIGHT_PX] [--write] [--actual JSON] [--halo-paths]

Chat 14b (the accessibility reader's finding): the file is rewritten only with --write, which document.mjs passes as the
PDF's last step; without it the tool reads the file and reports, and leaves it byte for byte (it once rewrote the
repository's export on a report run).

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
"""
import json
import re
import sys

from pypdf import PdfReader, PdfWriter
from pypdf.generic import (ArrayObject, BooleanObject, ContentStream, DictionaryObject, FloatObject, NameObject, StreamObject,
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


def _signature(ops, a, b):
    """A text object's drawing without its font names: what a halo copy and its fill share."""
    return [(op, [x for x in args if not isinstance(x, NameObject)] if op == b"Tf" else list(args)) for args, op in ops[a + 1:b]]


def halo_paths(page, rep, writer):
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
    plain = {b"Tf", b"Tm", b"Td", b"Tj"}
    repl = {}
    for (a, b), (c, d) in zip(tos, tos[1:]):
        if any(op != b"q" and op != b"Q" and op not in (b"rg", b"RG", b"gs", b"g", b"G", b"cs", b"CS", b"sc", b"SC", b"scn", b"SCN") for _, op in ops[b + 1:c]):
            continue
        if _signature(ops, a, b) != _signature(ops, c, d):
            continue
        body = ops[a + 1:b]
        if any(op not in plain for _, op in body):
            rep["halo_skipped"] = rep.get("halo_skipped", 0) + 1
            continue
        names = {str(args[0]) for args, op in body if op == b"Tf"}
        fill_names = {str(args[0]) for args, op in ops[c + 1:d] if op == b"Tf"}
        if names & fill_names or not all(fonts.get(n) is not None and fonts[n].get_object().get("/Subtype") == "/Type3" for n in names):
            continue
        out, tlm, font, size = [], None, None, None
        for args, op in body:
            if op == b"Tf":
                font_name = str(args[0])
                font, size = fonts[font_name].get_object(), float(args[1])
            elif op == b"Tm":
                tlm = [float(x) for x in args]
            elif op == b"Td":
                tlm = _mul([1, 0, 0, 1, float(args[0]), float(args[1])], tlm)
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


def actual_text(page, own, rep):
    """Each marked-content sequence whose words are one of own's, set in capitals, takes own's words as /ActualText."""
    fonts = page["/Resources"].get_object().get("/Font") or {}
    maps = {}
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
            if font not in maps:
                maps[font] = _cmap(fonts[font].get_object()) if fonts.get(font) is not None else {}
            if not any(x["skip"] for x in stack):
                stack[-1]["text"].append("".join(maps[font].get(c, "") for c in _raw(args[0])))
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


def main(path, title, size=None, own=None, halo=False, write=False):
    from pypdf.generic import RectangleObject
    rd = PdfReader(path)
    w = PdfWriter(clone_from=rd)
    steps = {}
    for pg in w.pages:
        moved = False
        if halo:
            moved = halo_paths(pg, steps, w) or moved
        if own:
            moved = bool(actual_text(pg, own, steps)) or moved
        if moved:
            pg.compress_content_streams()
    if size:
        tw, th = size[0] * 0.75, size[1] * 0.75
        for pg in w.pages:
            top = float(pg.mediabox.top)
            if abs(float(pg.mediabox.width) - tw) < 2 and 0 <= top - th < 2:
                box = RectangleObject([0, top - th, tw, top])
                pg.mediabox = box
                pg.cropbox = box
    root = w._root_object
    root[NameObject("/ViewerPreferences")] = DictionaryObject({NameObject("/DisplayDocTitle"): BooleanObject(True)})
    if (rd.metadata or {}).get("/Title") != title:
        w.add_metadata({"/Title": title})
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
    if write:
        with open(path, "wb") as f:
            w.write(f)
        rd = PdfReader(path)
    else:
        import io
        buf = io.BytesIO()
        w.write(buf)
        buf.seek(0)
        rd = PdfReader(buf)
    root = rd.trailer["/Root"]
    els = []
    if root.get("/StructTreeRoot") is not None:
        walk(root["/StructTreeRoot"], els)
    kinds = [e["s"] for e in els]
    figs = [e for e in els if e["s"] == "/Figure"]
    xmp = root.get("/Metadata")
    rep = {
        "marked": bool(root.get("/MarkInfo") and root["/MarkInfo"].get_object().get("/Marked")),
        "lang": str(root.get("/Lang") or ""),
        "title": (rd.metadata or {}).get("/Title"),
        "display_doc_title": bool(root.get("/ViewerPreferences") and root["/ViewerPreferences"].get_object().get("/DisplayDocTitle")),
        "xmp_title": bool(xmp and title.encode("utf-8") in xmp.get_object().get_data()),
        "encrypted": rd.is_encrypted,
        "pages": len(rd.pages),
        "page_pt": sorted({(round(float(p.mediabox.width), 2), round(float(p.mediabox.height), 2)) for p in rd.pages}),
        "figures": [len(figs), sum(1 for e in figs if e["alt"])],
        "figure_alts": [e["alt"] for e in figs],
        "headings": [k[1:] for k in kinds if k in ("/H1", "/H2", "/H3", "/H4", "/H5", "/H6")],
        "table": "/Table" in kinds and "/TH" in kinds,
        "kinds": sorted(set(kinds)),
        "outline": len(rd.outline) if rd.outline else 0,
        **({"halo_paths": steps.get("halo_paths", 0), "halo_forms": steps.get("halo_forms", 0), "halo_skipped": steps.get("halo_skipped", 0)} if halo else {}),
        **({"actual_text": steps.get("actual_text", []), "actual_text_missing": [x for x in own if x not in steps.get("actual_text", [])]} if own else {}),
    }
    print(json.dumps(rep, ensure_ascii=False))


if __name__ == "__main__":
    a = sys.argv[1:]
    own, halo = None, False
    if "--actual" in a:
        k = a.index("--actual")
        own = json.loads(a[k + 1])
        del a[k:k + 2]
    if "--halo-paths" in a:
        halo = True
        a.remove("--halo-paths")
    write = "--write" in a
    if write:
        a.remove("--write")
    main(a[0], a[1], (float(a[2]), float(a[3])) if len(a) > 3 else None, own, halo, write)
