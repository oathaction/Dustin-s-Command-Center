"""A tagged PDF's last step and its report (chat 14, Engineer V; AL-67): LinkedIn's document post (A43).

Usage: python3 -I work/build/app-kit/tools/pdf_tags.py FILE.pdf "Document title" [WIDTH_PX HEIGHT_PX]

Chromium's PDF writer (page.pdf({ tagged: true })) writes the structure tree, /MarkInfo, /Lang and /Title from the HTML; it
does not set the viewer to show the title. This sets /ViewerPreferences /DisplayDocTitle true (PDF18) and, where the file
has no XMP metadata, an XMP packet whose dc:title is the document's title, rewriting the file with its structure kept
(pypdf's clone). Then it prints, as JSON, what AL-67 asks of the file: tagged, the title and whether it shows, the language,
the structure's element kinds in order, each Figure and whether it has /Alt, the headings in order, a Table with header
cells, whether the file is encrypted, its pages and their size. With a page size in px, each page's media and crop boxes
are set to it at 0.75 pt a px, kept at the page's top: Chromium writes a page's size in hundredths of an inch, so 1,350 px
(14.0625 in) comes out 1,013.04 pt, 0.72 px of empty ground at the foot.
"""
import json
import sys

from pypdf import PdfReader, PdfWriter
from pypdf.generic import BooleanObject, DictionaryObject, NameObject, StreamObject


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


def main(path, title, size=None):
    from pypdf.generic import RectangleObject
    rd = PdfReader(path)
    w = PdfWriter(clone_from=rd)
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
    with open(path, "wb") as f:
        w.write(f)
    rd = PdfReader(path)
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
    }
    print(json.dumps(rep, ensure_ascii=False))


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2], (float(sys.argv[3]), float(sys.argv[4])) if len(sys.argv) > 4 else None)
