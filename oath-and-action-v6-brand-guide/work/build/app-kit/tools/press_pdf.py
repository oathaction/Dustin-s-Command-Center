#!/usr/bin/env python3
"""The press PDF: from the kit's drawing to a PDF/X-4 press file, and its preflight (chat 15, Engineer P; DD15a-1.8, DD15a-2.8,
DD15a-4.0, DD15a-5, AL15a-8; brief section 4.4, item 1).

Usage:
  python3 -I work/build/app-kit/tools/press_pdf.py IN.pdf OUT.pdf --title "Title" [--bleed 9] [--date YYYYMMDD]
      [--rich-type-from PT] [--inks INKS.json] [--report REPORT.json] [--work DIR] [--no-proof]
  python3 -I work/build/app-kit/tools/press_pdf.py --check OUT.pdf [--bleed 9] [--json REPORT.json] [--no-proof]

IN.pdf is Chromium's PDF of the drawing (page.pdf with printBackground), each page drawn at its media size: the trim plus
the bleed on every side (630 by 810 pt for a Letter page with 9 pt of bleed), the trim's top-left corner at (bleed, bleed),
grounds and art that bleed drawn out to the page's edge. Draw it with the static TrueType faces of print_fonts.py
(CR-11): a face Chromium embeds as Type 3 is a fault here.

What a build does, in order:
  1. Inks (this script, on Chromium's RGB file). Every vector color the drawing sets in DeviceRGB is written as DeviceCMYK
     from the inks table, `work/build/app-kit/color/20261205_Print-Inks.json` (each token's sRGB to its CMYK through
     GRACoL2013UNC_CRPC3.icc, relative colorimetric with black point compensation, the values DD15a-5 sets for board 3).
     Charcoal type and every Charcoal rule, keyline or line of 2 pt or less paint from the black plate alone (C0 M0 Y0
     K100) and overprint (/OP and /op true, /OPM 1), so the Newsprint ink runs on under them (DD15a-1.8, DV15a-13 item 10;
     the limit was 1 pt until Apply 3, B27). Charcoal floods, bars and marks wider than 2 pt keep the four-color build
     (C84 M58 Y27 K92). Apply 3 (B27, FE8-06; the design director's Spec 14): on a light page a Stone hairline, a rule or
     line of 1 pt or less in the Stone ink, prints as a thin solid line in place of a screened thicker one: from the black
     plate alone, overprinting, 0.5 pt wide, centred on the line the drawing set. A page whose ground is a dark flood
     (Charcoal or Prussian over two fifths of the sheet or more) keeps its Stone rules in their build, since a black line
     would vanish there. Each figure is the studio's starting figure; the printer's own specification governs. With --rich-type-from PT,
     Charcoal type of PT or more takes the four-color build too (the design director's call; default: all Charcoal type
     from the black plate). Every other ink knocks out. A vector color that is no token is converted by the same profile
     and intent, and listed.
  2. Ghostscript 10.02.1 (pdfwrite, PDF 1.6): images, shadings and anything still in RGB to CMYK through the same profile
     (relative colorimetric, -dRenderIntent=1, with black point compensation, -dBlackPtComp=1); the DeviceCMYK step 1 wrote
     passes through unchanged. 10.02.1's pdfwrite refuses -sOutputICCProfile ("undefined in .putdeviceprops") and converts
     to its default CMYK profile, so the run points -sICCProfilesDir at a folder holding Ghostscript's own profiles with
     GRACoL2013UNC_CRPC3.icc copied in, unaltered, as default_cmyk.icc. Its -dPDFX writes PDF/X-3 only (-dPDFX=4 is a
     rangecheck) and flattens transparency into a 720 ppi picture of the page, so it is not used. Images keep their pixels
     (no downsampling, lossless); fonts stay embedded and subset; annotations go (-dPreserveAnnots=false).
  3. The PDF/X-4 parts (pypdf; Ghostscript 10.02.1 cannot write them): the header %PDF-1.6; on every page a MediaBox and a
     BleedBox at the page and a TrimBox the bleed inside it; the output intent (/S /GTS_PDFX, the profile as its
     /DestOutputProfile, /OutputConditionIdentifier CGATS21_CRPC3, /RegistryName http://www.color.org); the Info entries
     /GTS_PDFXVersion (PDF/X-4), /Title, /Trapped /False and the dates; an XMP packet that says the same (dc:title,
     pdfxid:GTS_PDFXVersion, pdf:Trapped, xmp dates, xmpMM:DocumentID, VersionID and RenditionClass); a file /ID.
  4. The preflight (also --check on any file): each claim read back from the file itself. pdfinfo -box for the boxes;
     pdffonts for every font (embedded, its type, never Type 3); a walk of every content stream, resource, image, group
     and shading for its color spaces (no DeviceRGB, CalRGB, Lab or three-channel ICC); every DeviceCMYK fill and stroke
     value with the token it prints; the overprint states; each image's pixels against its drawn size (300 ppi or more);
     the output intent, the version keys and the XMP. Unless --no-proof, Ghostscript's tiffsep renders the separations at
     150 dpi: the largest total ink on each page (280 percent at most) and, under each run of black-plate type, the cyan,
     magenta and yellow plates as the ground left them (overprint kept them) with the black plate at 100 percent.

Nothing here validates PDF/X-4 as ISO 15930-7 defines it: no PDF/X validator is installed (veraPDF checks PDF/A and
PDF/UA). The preflight reads the parts the standard names; a printer's preflight is the check of record.
"""
import argparse
import datetime
import hashlib
import json
import math
import os
import re
import shutil
import subprocess
import sys
import uuid

from pypdf import PdfReader, PdfWriter
from pypdf.generic import (ArrayObject, BooleanObject, ContentStream, DecodedStreamObject, DictionaryObject, FloatObject,
                           NameObject, NumberObject, RectangleObject, StreamObject, TextStringObject, ByteStringObject)

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', '..'))
KIT = os.path.join(ROOT, 'work/build/app-kit')
PROFILE = os.path.join(KIT, 'color/GRACoL2013UNC_CRPC3.icc')
PROFILE_SHA = '0c0d5b0893c6637244a1d47108e50046c7e570c296dcf639aaa04ce2f884265c'
INKS = os.path.join(KIT, 'color/20261205_Print-Inks.json')
OUTPUT_CONDITION_ID = 'CGATS21_CRPC3'
OUTPUT_CONDITION = 'GRACoL 2013 uncoated, CGATS.21-2 CRPC3, white uncoated stock'
THIN = 2.0          # pt: a Charcoal line, rule or keyline this thin or thinner paints from the black plate alone (B27; 1.0 before)
HAIR_MAX = 1.0      # pt: a Stone rule or line this thin or thinner on a light page is a hairline (B27)
HAIR = 0.5          # pt: the weight a Stone hairline prints at, from the black plate alone
DARK_SHARE = 0.4    # a Charcoal or Prussian fill over this share of the sheet makes the page a dark page
TAC_MAX = 280.0     # percent, the profile's total ink (DD15a-2.8)
# PR-7 (chat 15b): the separations' reading may pass TAC_MAX by their 8-bit rounding alone: half a step of 255 on each of
# the four plates (4 x 0.5 / 2.55 = 0.78 percent); the proof is Ghostscript's tiffsep with overprint simulated, so a
# black-plate line overprinting a ground counts with the ground under it
PROOF_ROUNDING = 4 * 0.5 / 2.55
PPI_MIN = 300.0
EPS = 0.01

# ---------------------------------------------------------------- the inks table


def load_inks(path=INKS):
    """{'#RRGGBB': {'cmyk': [c, m, y, k] in percent, 'tokens': [...]}}, and the K-only build for Charcoal."""
    d = json.load(open(path, encoding='utf8'))
    inks = {}
    for hx, row in d['inks'].items():
        inks[hx.upper()] = row
    return d, inks


_TRANSFORM = None


def lcms_cmyk(rgb):
    """A color that is no token: sRGB (0 to 1) to CMYK percent by LittleCMS (Pillow), the profile, relative + BPC."""
    global _TRANSFORM
    from PIL import Image, ImageCms
    if _TRANSFORM is None:
        _TRANSFORM = ImageCms.buildTransform(ImageCms.createProfile('sRGB'), ImageCms.getOpenProfile(PROFILE), 'RGB', 'CMYK',
                                             renderingIntent=ImageCms.Intent.RELATIVE_COLORIMETRIC,
                                             flags=ImageCms.Flags.BLACKPOINTCOMPENSATION)
    px = tuple(max(0, min(255, round(v * 255))) for v in rgb)
    o = ImageCms.applyTransform(Image.new('RGB', (1, 1), px), _TRANSFORM).getpixel((0, 0))
    return [round(v / 2.55, 1) for v in o]


def hex_of(rgb):
    return '#' + ''.join(f'{max(0, min(255, round(v * 255))):02X}' for v in rgb)


# ---------------------------------------------------------------- matrices and paths

def mul(a, b):
    """a then b: PDF row-vector matrices [a b c d e f]."""
    return [a[0] * b[0] + a[1] * b[2], a[0] * b[1] + a[1] * b[3], a[2] * b[0] + a[3] * b[2], a[2] * b[1] + a[3] * b[3],
            a[4] * b[0] + a[5] * b[2] + b[4], a[4] * b[1] + a[5] * b[3] + b[5]]


def apply(m, x, y):
    return (m[0] * x + m[2] * y + m[4], m[1] * x + m[3] * y + m[5])


def scale(m):
    return math.sqrt(abs(m[0] * m[3] - m[1] * m[2]))


PATH_OPS = {b'm', b'l', b'c', b'v', b'y', b'h', b're'}
FILL_PAINT = {b'f', b'F', b'f*', b'B', b'B*', b'b', b'b*'}
STROKE_PAINT = {b'S', b's', b'B', b'B*', b'b', b'b*'}
PAINT = FILL_PAINT | STROKE_PAINT | {b'n'}
SHOW = {b'Tj', b'TJ', b"'", b'"'}


def f(x):
    return float(x)


def truth(x):
    """a PDF boolean as Python's (pypdf's BooleanObject(False) is truthy)"""
    return getattr(x, 'value', x) is True or x is True


# ---------------------------------------------------------------- step 1: inks

class Inks:
    def __init__(self, table, rich_type_from=None):
        self.table = table
        self.rich_type_from = rich_type_from
        self.charcoal = '#121212'
        # B27 (Apply 3): the Stone hairline's ink, the grounds that make a page dark, and what the step did with each hairline
        self.stone = '#5D636D'
        self.dark_grounds = {'#121212', '#1F2D5A'}
        self.page_area = 0.0
        self.dark_pages = set()
        self.hair = {'rules_narrowed': 0, 'lines_narrowed': 0, 'black_only_shape_kept': 0, 'kept_on_dark_pages': 0}
        self.used = {}        # (hex, plate) -> count
        self.untokened = {}   # hex -> count
        self.k_runs = []      # (page, x0, y0, x1, y1) of black-plate type, in PDF points from the media's bottom left
        self.k_lines = 0
        self.k_turned = 0
        self.halos = {}
        self.rich = 0

    def cmyk(self, rgb):
        hx = hex_of(rgb)
        row = self.table.get(hx)
        if row:
            return hx, [v / 100 for v in row['cmyk']]
        self.untokened[hx] = self.untokened.get(hx, 0) + 1
        return hx, [v / 100 for v in lcms_cmyk(rgb)]


def nums(vals):
    return [FloatObject(round(v, 4)) for v in vals]


def rewrite(ops, inks, page_no, ctm0, res, writer_names, state0=None):
    """Rewrite one content stream's operations; returns the new list. ctm0: the matrix from this stream's space to the
    page's default space (points, from the media's bottom left)."""
    out = []
    # graphics state: ctm, fill rgb, stroke rgb, line width, emitted fill (cmyk, k), emitted stroke, overprint (OP, op)
    gs = dict(ctm=list(ctm0), fill=(0.0, 0.0, 0.0), stroke=(0.0, 0.0, 0.0), lw=1.0, ef=None, es=None, opk=None,
              fcs='DeviceGray', scs='DeviceGray', tr=0)
    if state0:
        gs.update(state0)
    stack = []
    in_text = False
    tm = [1, 0, 0, 1, 0, 0]
    tlm = [1, 0, 0, 1, 0, 0]
    tfs = 0.0
    tl = 0.0
    path_start = None
    pts = []
    subs = []
    cur = (0.0, 0.0)

    def decide_fill(kind, size_pt=None, thin=False, hair=False):
        """('k-only' | 'rich' | 'ink', cmyk list, hex)"""
        rgb = gs['fill']
        if gs['fcs'] != 'DeviceRGB':
            return None
        hx, c = inks.cmyk(rgb)
        if hx == inks.charcoal:
            if kind == 'text':
                if inks.rich_type_from is not None and size_pt is not None and size_pt >= inks.rich_type_from - EPS:
                    return ('rich', c, hx)
                return ('k', [0, 0, 0, 1], hx)
            if thin:
                return ('k', [0, 0, 0, 1], hx)
            return ('rich', c, hx)
        if hx == inks.stone and kind == 'path' and hair:
            if page_no in inks.dark_pages:
                inks.hair['kept_on_dark_pages'] += 1
            else:
                return ('k', [0, 0, 0, 1], hx)
        return ('ink', c, hx)

    def decide_stroke(width_pt):
        rgb = gs['stroke']
        if gs['scs'] != 'DeviceRGB':
            return None
        hx, c = inks.cmyk(rgb)
        if hx == inks.charcoal and width_pt <= THIN + EPS:
            return ('k', [0, 0, 0, 1], hx)
        if hx == inks.charcoal:
            return ('rich', c, hx)
        if hx == inks.stone and width_pt <= HAIR_MAX + EPS:
            if page_no in inks.dark_pages:
                inks.hair['kept_on_dark_pages'] += 1
            else:
                return ('k', [0, 0, 0, 1], hx)
        return ('ink', c, hx)

    def box_dims():
        if not pts:
            return None
        xs = [p[0] for p in pts]
        ys = [p[1] for p in pts]
        return max(xs) - min(xs), max(ys) - min(ys)

    def narrow_rule():
        """B27: a Stone hairline drawn as one rectangle is set HAIR pt wide, centred on its own line. True when the path's
        one `re` was rewritten; a hairline of another shape keeps its shape and takes the black plate alone."""
        m = gs['ctm']
        if path_start is None or abs(m[1]) > 1e-6 or abs(m[2]) > 1e-6:
            return False
        path_ops = [(i, o) for i, o in enumerate(out[path_start:], path_start) if o[1] in PATH_OPS]
        if len(path_ops) != 1 or path_ops[0][1][1] != b're':
            return False
        i, (operands, _) = path_ops[0]
        x, y, w, h = (f(v) for v in operands)
        pw, ph = abs(w * m[0]), abs(h * m[3])
        if pw <= ph:
            nw = math.copysign(HAIR / abs(m[0]), w)
            x, w = x + (w - nw) / 2, nw
        else:
            nh = math.copysign(HAIR / abs(m[3]), h)
            y, h = y + (h - nh) / 2, nh
        out[i] = (nums([x, y, w, h]), b're')
        return True

    def emit(df, ds):
        """the operations that set this paint's colors and overprint, against what is already set"""
        e = []
        want_op = (bool(ds and ds[0] == 'k'), bool(df and df[0] == 'k'))   # (OP stroke, op fill)
        if df is not None and gs['ef'] != tuple(df[1]):
            e.append((nums(df[1]), b'k'))
            gs['ef'] = tuple(df[1])
        if ds is not None and gs['es'] != tuple(ds[1]):
            e.append((nums(ds[1]), b'K'))
            gs['es'] = tuple(ds[1])
        # overprint only where a paint asks for it; every other paint knocks out
        need = (want_op[0] if ds is not None else (gs['opk'] or (False, False))[0],
                want_op[1] if df is not None else (gs['opk'] or (False, False))[1])
        if gs['opk'] != need:
            nm = writer_names[need]
            e.append(([NameObject(nm)], b'gs'))
            gs['opk'] = need
        for d, plate in ((df, 'fill'), (ds, 'stroke')):
            if d is not None:
                key = (d[2], 'K100' if d[0] == 'k' else 'build')
                inks.used[key] = inks.used.get(key, 0) + 1
        return e

    def bbox_thin():
        """a rule, a line or a keyline ring 1 pt wide or less: the path's box is that thin, or it is two nested boxes (a
        border Chromium draws as one path, outer and inner) whose four gaps are each that thin"""
        if not pts:
            return False
        xs = [p[0] for p in pts]
        ys = [p[1] for p in pts]
        if min(max(xs) - min(xs), max(ys) - min(ys)) <= THIN + EPS:
            return True
        boxes = []
        for sp in subs:
            if sp:
                sx = [p[0] for p in sp]
                sy = [p[1] for p in sp]
                boxes.append((min(sx), min(sy), max(sx), max(sy)))
        if len(boxes) == 2:
            a, b = sorted(boxes, key=lambda q: -(q[2] - q[0]) * (q[3] - q[1]))
            if a[0] <= b[0] + EPS and a[1] <= b[1] + EPS and a[2] >= b[2] - EPS and a[3] >= b[3] - EPS:
                gaps = (b[0] - a[0], b[1] - a[1], a[2] - b[2], a[3] - b[3])
                return max(gaps) <= THIN + EPS
        return False

    for operands, op in ops:
        if op == b'q':
            stack.append(dict(gs, ctm=list(gs['ctm'])))
            out.append((operands, op))
            continue
        if op == b'Q':
            if stack:
                gs = stack.pop()
            out.append((operands, op))
            continue
        if op == b'cm':
            gs['ctm'] = mul([f(x) for x in operands], gs['ctm'])
            out.append((operands, op))
            continue
        if op == b'w':
            gs['lw'] = f(operands[0])
            out.append((operands, op))
            continue
        if op == b'gs':
            eg = (res.get('/ExtGState') or {}).get(operands[0])
            if eg is not None:
                eg = eg.get_object()
                if '/LW' in eg:
                    gs['lw'] = f(eg['/LW'])
                if any(k in eg for k in ('/OP', '/op', '/OPM')):
                    gs['opk'] = None   # unknown now: the next paint sets its own
            out.append((operands, op))
            continue
        if op in (b'rg', b'RG'):
            rgb = tuple(f(x) for x in operands)
            if op == b'rg':
                gs['fill'] = rgb
                gs['fcs'] = 'DeviceRGB'
            else:
                gs['stroke'] = rgb
                gs['scs'] = 'DeviceRGB'
            continue          # written at the paint that uses it
        if op in (b'cs', b'CS'):
            nm = str(operands[0])
            space = nm.lstrip('/')
            cs_res = (res.get('/ColorSpace') or {}).get(operands[0])
            if cs_res is not None:
                space = 'Named'
            if op == b'cs':
                gs['fcs'] = space
                if space == 'DeviceRGB':
                    gs['fill'] = (0.0, 0.0, 0.0)
                    continue
                gs['ef'] = None
            else:
                gs['scs'] = space
                if space == 'DeviceRGB':
                    gs['stroke'] = (0.0, 0.0, 0.0)
                    continue
                gs['es'] = None
            out.append((operands, op))
            continue
        if op in (b'sc', b'scn', b'SC', b'SCN'):
            stroke = op in (b'SC', b'SCN')
            space = gs['scs'] if stroke else gs['fcs']
            if space == 'DeviceRGB' and len(operands) == 3:
                rgb = tuple(f(x) for x in operands)
                gs['stroke' if stroke else 'fill'] = rgb
                continue
            if stroke:
                gs['es'] = None
            else:
                gs['ef'] = None
            out.append((operands, op))
            continue
        if op in (b'g', b'G', b'k', b'K'):
            if op in (b'g', b'k'):
                gs['fcs'] = 'DeviceGray' if op == b'g' else 'DeviceCMYK'
                gs['ef'] = None
            else:
                gs['scs'] = 'DeviceGray' if op == b'G' else 'DeviceCMYK'
                gs['es'] = None
            out.append((operands, op))
            continue
        if op == b'BT':
            in_text = True
            tm = [1, 0, 0, 1, 0, 0]
            tlm = [1, 0, 0, 1, 0, 0]
            out.append((operands, op))
            continue
        if op == b'ET':
            in_text = False
            out.append((operands, op))
            continue
        if op == b'Tf':
            tfs = f(operands[1])
            out.append((operands, op))
            continue
        if op == b'TL':
            tl = f(operands[0])
            out.append((operands, op))
            continue
        if op == b'Tr':
            gs['tr'] = int(operands[0])
            out.append((operands, op))
            continue
        if op == b'Tm':
            tm = [f(x) for x in operands]
            tlm = list(tm)
            out.append((operands, op))
            continue
        if op in (b'Td', b'TD'):
            tlm = mul([1, 0, 0, 1, f(operands[0]), f(operands[1])], tlm)
            tm = list(tlm)
            if op == b'TD':
                tl = -f(operands[1])
            out.append((operands, op))
            continue
        if op == b'T*':
            tlm = mul([1, 0, 0, 1, 0, -tl], tlm)
            tm = list(tlm)
            out.append((operands, op))
            continue
        if op in SHOW:
            if op in (b"'", b'"'):
                tlm = mul([1, 0, 0, 1, 0, -tl], tlm)
                tm = list(tlm)
            trm = mul(tm, gs['ctm'])
            size = tfs * scale(trm)
            mode = gs['tr']
            df = decide_fill('text', size) if mode in (0, 2, 4, 6) else None
            ds = decide_stroke(gs['lw'] * scale(gs['ctm'])) if mode in (1, 2, 5, 6) else None
            out.extend(emit(df, ds))
            if df and df[0] == 'k':
                x0, y0 = apply(trm, 0, 0)
                if trm[0] > 0 and abs(trm[1]) < 1e-6 and abs(trm[2]) < 1e-6:
                    inks.k_runs.append((page_no, round(x0, 2), round(y0, 2), round(size, 2)))
                else:
                    inks.k_turned += 1   # turned type (a tent's face A): the plate reading samples upright runs only
            elif df and df[0] == 'rich':
                inks.rich += 1
            out.append((operands, op))
            continue
        if op in PATH_OPS:
            if path_start is None:
                path_start = len(out)
                pts = []
                subs = []
            if op == b're':
                x, y, w, h = (f(v) for v in operands)
                q = [apply(gs['ctm'], px_, py_) for px_, py_ in ((x, y), (x + w, y), (x, y + h), (x + w, y + h))]
                pts.extend(q)
                subs.append(list(q))
                cur = (x, y)
            elif op in (b'm', b'l'):
                cur = (f(operands[0]), f(operands[1]))
                pt_ = apply(gs['ctm'], *cur)
                pts.append(pt_)
                if op == b'm' or not subs:
                    subs.append([])
                subs[-1].append(pt_)
            elif op in (b'c', b'v', b'y'):
                vals = [f(v) for v in operands]
                for i in range(0, len(vals), 2):
                    pt_ = apply(gs['ctm'], vals[i], vals[i + 1])
                    pts.append(pt_)
                    if not subs:
                        subs.append([])
                    subs[-1].append(pt_)
            out.append((operands, op))
            continue
        if op in (b'W', b'W*'):
            out.append((operands, op))
            continue
        if op in PAINT:
            df = ds = None
            dims = box_dims()
            if op in FILL_PAINT:
                df = decide_fill('path', thin=bbox_thin(), hair=bool(dims) and min(dims) <= HAIR_MAX + EPS)
                # B27: a dark flood over two fifths of the sheet makes this a dark page, for the paints that follow it
                # (a ground is one rectangle; a large dark mark, such as the cover's ampersand, is no ground)
                if (df and df[2] in inks.dark_grounds and dims and inks.page_area and dims[0] * dims[1] >= DARK_SHARE * inks.page_area
                        and len(subs) == 1 and len(subs[0]) == 4):
                    inks.dark_pages.add(page_no)
            if op in STROKE_PAINT:
                ds = decide_stroke(gs['lw'] * scale(gs['ctm']))
            # B27: a Stone hairline on its way to the black plate takes its 0.5 pt here: a rule's rectangle is narrowed on
            # its own centre line; a stroked line takes the width for this paint alone
            restore_w = None
            if df and df[0] == 'k' and df[2] == inks.stone:
                if narrow_rule():
                    inks.hair['rules_narrowed'] += 1
                else:
                    inks.hair['black_only_shape_kept'] += 1
            e = emit(df, ds)
            if ds and ds[0] == 'k' and ds[2] == inks.stone and scale(gs['ctm']) > 0:
                e.append((nums([HAIR / scale(gs['ctm'])]), b'w'))
                restore_w = (nums([gs['lw']]), b'w')
                inks.hair['lines_narrowed'] += 1
            if df and df[0] == 'k' or ds and ds[0] == 'k':
                inks.k_lines += 1
            ins = path_start if path_start is not None else len(out)
            out[ins:ins] = e
            out.append((operands, op))
            if restore_w:
                out.append(restore_w)
            path_start = None
            pts = []
            subs = []
            continue
        if op in (b'Do', b'sh', b'INLINE IMAGE'):
            xo = (res.get('/XObject') or {}).get(operands[0]) if op == b'Do' else None
            xo = xo.get_object() if xo is not None else None
            form = xo is not None and xo.get('/Subtype') == '/Form'
            stencil = (xo is not None and truth(xo.get('/ImageMask', False))) or (
                op == b'INLINE IMAGE' and any(str(k) in ('/IM', '/ImageMask') and truth(v) for k, v in operands[0].items()))
            if form or stencil:
                # a form or a stencil mask may paint with the colors set so far: write them as they stand, knocking out
                df = decide_fill('path') if gs['fcs'] == 'DeviceRGB' else None
                ds = decide_stroke(99) if gs['scs'] == 'DeviceRGB' else None
                if df and df[0] == 'k':
                    df = ('rich',) + df[1:]
                out.extend(emit(df, ds))
            out.append((operands, op))
            if op == b'Do':
                if xo is not None:
                    if form:
                        m = [f(v) for v in xo.get('/Matrix', [1, 0, 0, 1, 0, 0])]
                        ctm_f = mul(m, gs['ctm'])
                        fres = xo.get('/Resources')
                        fres = fres.get_object() if fres is not None else res
                        add_gs_names(fres, writer_names)
                        sub = ContentStream(xo, None)
                        new = rewrite(sub.operations, inks, page_no, ctm_f, fres, writer_names,
                                      state0=dict(fill=gs['fill'], stroke=gs['stroke'], fcs=gs['fcs'], scs=gs['scs'],
                                                  lw=gs['lw'], ef=gs['ef'], es=gs['es'], opk=gs['opk'], tr=gs['tr']))
                        sub.operations = new
                        xo.set_data(sub.get_data())
                        # the form may have changed what is set; the next paint here sets its own
                        gs['ef'] = gs['es'] = None
                        gs['opk'] = None
            continue
        out.append((operands, op))
    return out


OP_STATES = {(False, False): '/OAop0', (False, True): '/OAop1', (True, False): '/OAop2', (True, True): '/OAop3'}


def add_gs_names(res, names):
    eg = res.get('/ExtGState')
    if eg is None:
        eg = DictionaryObject()
        res[NameObject('/ExtGState')] = eg
    eg = eg.get_object()
    for (stroke, fill), nm in names.items():
        if nm not in eg:
            d = DictionaryObject({NameObject('/Type'): NameObject('/ExtGState'),
                                  NameObject('/OP'): BooleanObject(stroke), NameObject('/op'): BooleanObject(fill),
                                  NameObject('/OPM'): NumberObject(1)})
            eg[NameObject(nm)] = d


def step_halos(w, rep):
    """A chart label drawn with a halo (paint-order: stroke) reaches Chromium's file twice, its stroked copy in a Type 3 font
    of its own even when the face is TrueType (CR-11): that copy is drawn as the same outlines in paths, and a Type 3 font no
    text sets any more leaves the page, by tools/pdf_tags.py's own steps (halo_paths, drop_unused_type3)"""
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import pdf_tags
    for page in w.pages:
        if pdf_tags.halo_paths(page, rep, w, mixed=True):
            page.compress_content_streams()
    pdf_tags.drop_unused_type3(w, rep)


def step_inks(src, dst, inks):
    rd = PdfReader(src)
    w = PdfWriter(clone_from=rd)
    step_halos(w, inks.halos)
    for i, page in enumerate(w.pages):
        res = page['/Resources'].get_object() if '/Resources' in page else DictionaryObject()
        add_gs_names(res, OP_STATES)
        cs = ContentStream(page.get_contents(), w)
        mb = [f(v) for v in page.mediabox]
        inks.page_area = abs((mb[2] - mb[0]) * (mb[3] - mb[1]))
        new = rewrite(cs.operations, inks, i + 1, [1, 0, 0, 1, 0, 0], res, OP_STATES)
        cs.operations = new
        page.replace_contents(cs)
    with open(dst, 'wb') as fh:
        w.write(fh)


# ---------------------------------------------------------------- step 2: Ghostscript

def gs_version():
    return subprocess.run(['gs', '--version'], capture_output=True, text=True).stdout.strip()


def icc_dir(work):
    """Ghostscript's own profiles with GRACoL2013UNC_CRPC3.icc, unaltered, as default_cmyk.icc (10.02.1's pdfwrite takes
    no -sOutputICCProfile)."""
    ver = gs_version()
    src = f'/usr/share/ghostscript/{ver}/iccprofiles'
    d = os.path.join(work, 'gs-icc')
    os.makedirs(d, exist_ok=True)
    for n in os.listdir(src):
        if n.endswith('.icc'):
            shutil.copyfile(os.path.join(src, n), os.path.join(d, n))
    shutil.copyfile(PROFILE, os.path.join(d, 'default_cmyk.icc'))
    if sha256(os.path.join(d, 'default_cmyk.icc')) != PROFILE_SHA:
        raise SystemExit('the profile copied for Ghostscript is not GRACoL2013UNC_CRPC3.icc (SHA-256)')
    return d + '/'


def gs_args(icc, src, dst):
    return ['gs', '-q', '-dSAFER', '-dBATCH', '-dNOPAUSE', '-sDEVICE=pdfwrite', '-dCompatibilityLevel=1.6',
            f'-sICCProfilesDir={icc}', '-sColorConversionStrategy=CMYK', '-dRenderIntent=1', '-dBlackPtComp=1',
            '-dPreserveOverprintSettings=true', '-dPreserveAnnots=false', '-dAutoRotatePages=/None',
            '-dEmbedAllFonts=true', '-dSubsetFonts=true',
            '-dDownsampleColorImages=false', '-dDownsampleGrayImages=false', '-dDownsampleMonoImages=false',
            '-dAutoFilterColorImages=false', '-dAutoFilterGrayImages=false',
            '-dColorImageFilter=/FlateEncode', '-dGrayImageFilter=/FlateEncode',
            f'-sOutputFile={dst}', src]


def step_gs(src, dst, work, date=None):
    icc = icc_dir(work)
    env = dict(os.environ)
    if date:
        env['SOURCE_DATE_EPOCH'] = str(int(datetime.datetime.strptime(date, '%Y%m%d').replace(
            tzinfo=datetime.timezone.utc).timestamp()))
    r = subprocess.run(gs_args(icc, src, dst), capture_output=True, text=True, env=env)
    if r.returncode != 0 or not os.path.exists(dst):
        raise SystemExit('Ghostscript failed: ' + (r.stderr or r.stdout).strip()[:400])
    return (r.stderr or '').strip()


# ---------------------------------------------------------------- step 3: the PDF/X-4 parts

def sha256(p):
    h = hashlib.sha256()
    with open(p, 'rb') as fh:
        h.update(fh.read())
    return h.hexdigest()


def xmp(title, date, doc_id, inst_id, producer, creator):
    t = (title.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;'))
    return f'''<?xpacket begin="﻿" id="W5M0MpCehiHzreSzNTczkc9d"?>
<x:xmpmeta xmlns:x="adobe:ns:meta/">
 <rdf:RDF xmlns:rdf="http://www.w3.org/1999/02/22-rdf-syntax-ns#">
  <rdf:Description rdf:about=""
    xmlns:dc="http://purl.org/dc/elements/1.1/"
    xmlns:xmp="http://ns.adobe.com/xap/1.0/"
    xmlns:pdf="http://ns.adobe.com/pdf/1.3/"
    xmlns:xmpMM="http://ns.adobe.com/xap/1.0/mm/"
    xmlns:pdfxid="http://www.npes.org/pdfx/ns/id/">
   <dc:format>application/pdf</dc:format>
   <dc:title><rdf:Alt><rdf:li xml:lang="x-default">{t}</rdf:li></rdf:Alt></dc:title>
   <xmp:CreateDate>{date}</xmp:CreateDate>
   <xmp:ModifyDate>{date}</xmp:ModifyDate>
   <xmp:MetadataDate>{date}</xmp:MetadataDate>
   <xmp:CreatorTool>{creator}</xmp:CreatorTool>
   <pdf:Producer>{producer}</pdf:Producer>
   <pdf:Trapped>False</pdf:Trapped>
   <xmpMM:DocumentID>uuid:{doc_id}</xmpMM:DocumentID>
   <xmpMM:InstanceID>uuid:{inst_id}</xmpMM:InstanceID>
   <xmpMM:VersionID>1</xmpMM:VersionID>
   <xmpMM:RenditionClass>default</xmpMM:RenditionClass>
   <pdfxid:GTS_PDFXVersion>PDF/X-4</pdfxid:GTS_PDFXVersion>
  </rdf:Description>
 </rdf:RDF>
</x:xmpmeta>
<?xpacket end="w"?>'''.encode('utf8')


def step_pdfx(src, dst, title, bleed, date, gsver):
    rd = PdfReader(src)
    w = PdfWriter(clone_from=rd)
    w.pdf_header = b'%PDF-1.6'
    for page in w.pages:
        mb = [f(v) for v in page.mediabox]
        x0, y0, x1, y1 = mb
        page.mediabox = RectangleObject([x0, y0, x1, y1])
        page[NameObject('/BleedBox')] = RectangleObject([x0, y0, x1, y1])
        page[NameObject('/TrimBox')] = RectangleObject([x0 + bleed, y0 + bleed, x1 - bleed, y1 - bleed])
        for k in ('/CropBox', '/ArtBox', '/Annots'):
            if k in page:
                del page[k]
    root = w._root_object
    for k in ('/AcroForm', '/OpenAction', '/Names', '/StructTreeRoot', '/MarkInfo'):
        if k in root:
            del root[k]
    prof = DecodedStreamObject()
    prof.set_data(open(PROFILE, 'rb').read())
    prof[NameObject('/N')] = NumberObject(4)
    prof_ref = w._add_object(prof)
    oi = DictionaryObject({
        NameObject('/Type'): NameObject('/OutputIntent'),
        NameObject('/S'): NameObject('/GTS_PDFX'),
        NameObject('/OutputConditionIdentifier'): TextStringObject(OUTPUT_CONDITION_ID),
        NameObject('/OutputCondition'): TextStringObject(OUTPUT_CONDITION),
        NameObject('/RegistryName'): TextStringObject('http://www.color.org'),
        NameObject('/Info'): TextStringObject('GRACoL2013UNC_CRPC3.icc'),
        NameObject('/DestOutputProfile'): prof_ref,
    })
    root[NameObject('/OutputIntents')] = ArrayObject([w._add_object(oi)])
    d = datetime.datetime.strptime(date, '%Y%m%d').replace(tzinfo=datetime.timezone.utc)
    pdf_date = d.strftime("D:%Y%m%d%H%M%SZ00'00'")
    iso = d.strftime('%Y-%m-%dT%H:%M:%SZ')
    producer = f'GPL Ghostscript {gsver}; pypdf; press_pdf.py'
    creator = 'Oath & Action application kit (Chromium)'
    # the same title, date and drawing give the same identifiers, so a rebuild of an unchanged file writes the same bytes
    body = open(src, 'rb').read()
    body = re.sub(rb'/ID\s*\[\s*<[0-9A-Fa-f]*>\s*<[0-9A-Fa-f]*>\s*\]', b'', body)
    body = re.sub(rb"/(CreationDate|ModDate)\s*\([^)]*\)", b'', body)
    seed = hashlib.sha256(title.encode('utf8') + date.encode('ascii') + body).hexdigest()
    doc_id = str(uuid.UUID(seed[:32]))
    inst_id = str(uuid.UUID(seed[32:64]))
    w._info = None
    w.add_metadata({'/Title': title, '/Producer': producer, '/Creator': creator, '/CreationDate': pdf_date,
                    '/ModDate': pdf_date, '/GTS_PDFXVersion': 'PDF/X-4'})
    info = w._info.get_object() if hasattr(w._info, 'get_object') else w._info
    info[NameObject('/Trapped')] = NameObject('/False')
    meta = DecodedStreamObject()
    meta.set_data(xmp(title, iso, doc_id, inst_id, producer, creator))
    meta[NameObject('/Type')] = NameObject('/Metadata')
    meta[NameObject('/Subtype')] = NameObject('/XML')
    root[NameObject('/Metadata')] = w._add_object(meta)
    idb = ByteStringObject(bytes.fromhex(seed[:32]))
    w._ID = ArrayObject([idb, idb])
    with open(dst, 'wb') as fh:
        w.write(fh)


# ---------------------------------------------------------------- step 4: the preflight

def run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True)
    return r.returncode, r.stdout, r.stderr


def boxes(path):
    code, out, err = run(['pdfinfo', '-box', '-f', '1', '-l', '9999', path])
    pages = {}
    for line in out.splitlines():
        m = re.match(r'Page\s+(\d+)\s+(MediaBox|CropBox|BleedBox|TrimBox|ArtBox):\s+([-\d.]+)\s+([-\d.]+)\s+([-\d.]+)\s+([-\d.]+)', line)
        if m:
            pages.setdefault(int(m.group(1)), {})[m.group(2)] = [float(m.group(i)) for i in range(3, 7)]
    ver = re.search(r'PDF version:\s+([\d.]+)', out)
    return pages, (ver.group(1) if ver else None), out


def fonts(path):
    code, out, err = run(['pdffonts', path])
    rows = []
    for line in out.splitlines()[2:]:
        m = re.match(r'(\S+)\s+(.+?)\s{2,}(\S+)\s+(yes|no)\s+(yes|no)\s+(yes|no)\s+(\d+)\s+(\d+)', line)
        if m:
            rows.append({'name': m.group(1), 'type': m.group(2).strip(), 'encoding': m.group(3), 'emb': m.group(4) == 'yes',
                         'sub': m.group(5) == 'yes', 'uni': m.group(6) == 'yes'})
    return rows, out


RGB_SPACES = {'/DeviceRGB', '/CalRGB', '/Lab', '/RGB'}


def space_name(cs):
    cs = cs.get_object() if hasattr(cs, 'get_object') else cs
    if isinstance(cs, ArrayObject):
        base = str(cs[0])
        if base == '/ICCBased':
            n = int(cs[1].get_object().get('/N', 0))
            return f'ICCBased N={n}', n == 3
        if base in ('/Indexed',):
            b, bad = space_name(cs[1])
            return f'Indexed {b}', bad
        if base in ('/Separation', '/DeviceN'):
            b, bad = space_name(cs[2])
            return f'{base[1:]} alt {b}', bad
        if base == '/Pattern':
            return 'Pattern', False
        return base[1:], base in RGB_SPACES
    s = str(cs)
    return s[1:], s in RGB_SPACES


def preflight(path, bleed, inks_table, proof=True, work=None):
    rep = {'file': os.path.basename(path), 'bytes': os.path.getsize(path), 'sha256': sha256(path), 'faults': [], 'notes': []}
    F = rep['faults']
    # boxes and version, as pdfinfo reads them
    pages, ver, raw = boxes(path)
    rep['pdf_version'] = ver
    if ver != '1.6':
        F.append(f'PDF version {ver}, not 1.6 (PDF/X-4)')
    rep['pages'] = []
    for n in sorted(pages):
        b = pages[n]
        mb, bb, tb = b.get('MediaBox'), b.get('BleedBox'), b.get('TrimBox')
        row = {'page': n, 'MediaBox': mb, 'BleedBox': bb, 'TrimBox': tb}
        rep['pages'].append(row)
        if not tb:
            F.append(f'page {n}: no TrimBox')
            continue
        want = [mb[0] + bleed, mb[1] + bleed, mb[2] - bleed, mb[3] - bleed]
        if any(abs(a - c) > 0.01 for a, c in zip(tb, want)):
            F.append(f'page {n}: TrimBox {tb}, not the MediaBox {bleed} pt inside ({want})')
        if not bb or any(abs(a - c) > 0.01 for a, c in zip(bb, mb)):
            F.append(f'page {n}: BleedBox {bb}, not the MediaBox {mb}')
    # fonts, as pdffonts reads them
    frows, fraw = fonts(path)
    rep['fonts'] = frows
    for r in frows:
        if r['type'].startswith('Type 3'):
            F.append(f'font {r["name"]} is Type 3')
        if not r['emb']:
            F.append(f'font {r["name"]} is not embedded')
        if not r['uni']:
            rep['notes'].append(f'font {r["name"]} has no Unicode map (press file only)')
    # the document: output intent, version keys, XMP
    rd = PdfReader(path)
    root = rd.trailer['/Root']
    info = rd.trailer.get('/Info')
    info = info.get_object() if info is not None else {}
    rep['info'] = {k: str(v) for k, v in info.items()}
    for i, pg in enumerate(rd.pages):
        keys = [k for k in ('/MediaBox', '/CropBox', '/BleedBox', '/TrimBox', '/ArtBox') if k in pg]
        if i < len(rep['pages']):
            rep['pages'][i]['boxes_in_file'] = [k[1:] for k in keys]
        if '/ArtBox' in pg and '/TrimBox' in pg:
            F.append(f'page {i + 1}: both ArtBox and TrimBox')
    if str(info.get('/GTS_PDFXVersion')) != 'PDF/X-4':
        F.append('Info /GTS_PDFXVersion is not PDF/X-4')
    if str(info.get('/Trapped')) not in ('/False', '/True'):
        F.append('Info /Trapped is not /True or /False')
    if not str(info.get('/Title') or '').strip():
        F.append('no Info /Title')
    ois = root.get('/OutputIntents')
    oi_rows = []
    if ois is None:
        F.append('no /OutputIntents')
    else:
        for oi in ois:
            oi = oi.get_object()
            dp = oi.get('/DestOutputProfile')
            psha = None
            if dp is not None:
                psha = hashlib.sha256(dp.get_object().get_data()).hexdigest()
            oi_rows.append({'S': str(oi.get('/S')), 'OutputConditionIdentifier': str(oi.get('/OutputConditionIdentifier')),
                            'RegistryName': str(oi.get('/RegistryName')), 'profile_sha256': psha,
                            'profile_N': int(dp.get_object().get('/N', 0)) if dp is not None else None})
        px = [o for o in oi_rows if o['S'] == '/GTS_PDFX']
        if len(px) != 1:
            F.append(f'{len(px)} /GTS_PDFX output intents, not 1')
        elif px[0]['profile_sha256'] != PROFILE_SHA:
            F.append('the output intent\'s profile is not GRACoL2013UNC_CRPC3.icc')
    rep['output_intents'] = oi_rows
    meta = root.get('/Metadata')
    xm = meta.get_object().get_data().decode('utf8', 'replace') if meta is not None else ''
    rep['xmp'] = {k: bool(re.search(p, xm)) for k, p in (
        ('pdfxid:GTS_PDFXVersion PDF/X-4', r'<pdfxid:GTS_PDFXVersion>PDF/X-4<'), ('dc:title', r'<dc:title>'),
        ('xmpMM:DocumentID', r'<xmpMM:DocumentID>'), ('xmpMM:VersionID', r'<xmpMM:VersionID>'),
        ('xmpMM:RenditionClass', r'<xmpMM:RenditionClass>'), ('pdf:Trapped', r'<pdf:Trapped>(True|False)<'),
        ('xmp:CreateDate', r'<xmp:CreateDate>'), ('xmp:ModifyDate', r'<xmp:ModifyDate>'))}
    for k, ok in rep['xmp'].items():
        if not ok:
            F.append(f'XMP has no {k}')
    if rd.trailer.get('/ID') is None:
        F.append('no file /ID')
    if rd.is_encrypted:
        F.append('the file is encrypted')
    # color spaces, values and overprint; images and their resolution
    def ink_of(v):
        best = None
        for hx, row in inks_table.items():
            d = max(abs(a - b) for a, b in zip(v, row['cmyk']))
            if d <= 0.25 and (best is None or d < best[0]):
                best = (d, row['tokens'][0] if row.get('tokens') else hx, hx)
        return best
    spaces, values, images, overprints, groups, paints = {}, {}, [], set(), [], {}
    tac_vec = 0.0

    def note_space(where, cs):
        nm, bad = space_name(cs)
        spaces[nm] = spaces.get(nm, 0) + 1
        if bad:
            F.append(f'{where}: color space {nm}')

    def walk_res(res, where, seen):
        if res is None:
            return
        res = res.get_object()
        for k, cs in (res.get('/ColorSpace') or {}).items():
            note_space(f'{where} /ColorSpace {k}', cs)
        for k, eg in (res.get('/ExtGState') or {}).items():
            eg = eg.get_object()
            if '/OP' in eg or '/op' in eg:
                overprints.add((truth(eg.get('/OP', False)), truth(eg.get('/op', eg.get('/OP', False))), int(eg.get('/OPM', 0))))
            sm = eg.get('/SMask')
            if sm is not None and str(sm) != '/None':
                g = sm.get_object().get('/G')
                if g is not None:
                    walk_xobj(g.get_object(), f'{where} SMask', seen)
        for k, sh in (res.get('/Shading') or {}).items():
            note_space(f'{where} shading {k}', sh.get_object()['/ColorSpace'])
        for k, pat in (res.get('/Pattern') or {}).items():
            pat = pat.get_object()
            if '/Shading' in pat:
                note_space(f'{where} pattern {k}', pat['/Shading'].get_object()['/ColorSpace'])
            if pat.get('/PatternType') == 1:
                walk_xobj(pat, f'{where} pattern {k}', seen)

    def walk_xobj(xo, where, seen):
        if id(xo) in seen:
            return
        seen.add(id(xo))
        grp = xo.get('/Group')
        if grp is not None and '/CS' in grp.get_object():
            note_space(f'{where} group', grp.get_object()['/CS'])
            groups.append(space_name(grp.get_object()['/CS'])[0])
        walk_res(xo.get('/Resources'), where, seen)
        if xo.get('/Subtype') == '/Form' or xo.get('/PatternType') == 1:
            scan_ops(ContentStream(xo, rd).operations, xo.get('/Resources'), where, seen, None)

    def scan_ops(ops, res, where, seen, ctm0, g0=None):
        nonlocal tac_vec
        res = res.get_object() if res is not None else DictionaryObject()
        ctm = list(ctm0 or [1, 0, 0, 1, 0, 0])
        # the overprint state and the colors, as a RIP carries them through q, Q and gs
        g = dict(g0 or dict(OP=False, op=False, OPM=0, fill=None, stroke=None))
        st = []
        for operands, op in ops:
            if op == b'q':
                st.append((list(ctm), dict(g)))
            elif op == b'Q':
                if st:
                    ctm, g = st.pop()
            elif op == b'cm':
                ctm = mul([f(x) for x in operands], ctm)
            elif op == b'gs':
                eg = (res.get('/ExtGState') or {}).get(operands[0])
                if eg is not None:
                    eg = eg.get_object()
                    if '/OP' in eg:
                        g['OP'] = truth(eg['/OP'])
                        if '/op' not in eg:
                            g['op'] = g['OP']
                    if '/op' in eg:
                        g['op'] = truth(eg['/op'])
                    if '/OPM' in eg:
                        g['OPM'] = int(eg['/OPM'])
            elif op in (b'rg', b'RG'):
                F.append(f'{where}: DeviceRGB color {op.decode()} {[round(f(x), 3) for x in operands]}')
            elif op in (b'k', b'K', b'g', b'G'):
                if op in (b'g', b'G'):
                    v = (0.0, 0.0, 0.0, round((1 - f(operands[0])) * 100, 1))
                else:
                    v = tuple(round(f(x) * 100, 1) for x in operands)
                tac_vec = max(tac_vec, sum(v))
                key = (v, 'fill' if op in (b'k', b'g') else 'stroke', 'gray' if op in (b'g', b'G') else 'cmyk')
                values[key] = values.get(key, 0) + 1
                g['fill' if op in (b'k', b'g') else 'stroke'] = (v, op in (b'g', b'G'))
            elif op in SHOW or op in FILL_PAINT or op in STROKE_PAINT:
                kinds = []
                if op in SHOW or op in FILL_PAINT:
                    kinds.append(('fill', g['op']))
                if op in STROKE_PAINT:
                    kinds.append(('stroke', g['OP']))
                for kind, ov in kinds:
                    c = g[kind]
                    if c is None:
                        continue
                    v, gray = c
                    korn = v == (0.0, 0.0, 0.0, 100.0)
                    what = 'type' if op in SHOW else ('path fill' if kind == 'fill' else 'stroke')
                    if korn:
                        ok = ov and g['OPM'] == 1 and not gray
                        key = f'black plate {what}, ' + ('overprinting (OPM 1)' if ok else 'knocking out')
                    elif ov:
                        key = f'{what} in {v}, overprinting'
                    else:
                        continue
                    paints[key] = paints.get(key, 0) + 1
            elif op in (b'cs', b'CS'):
                nm = operands[0]
                if str(nm) in ('/DeviceRGB', '/CalRGB'):
                    F.append(f'{where}: {op.decode()} {nm}')
            elif op == b'Do':
                xo = (res.get('/XObject') or {}).get(operands[0])
                if xo is None:
                    continue
                xo = xo.get_object()
                if xo.get('/Subtype') == '/Image':
                    wpx, hpx = int(xo['/Width']), int(xo['/Height'])
                    a, b_ = apply(ctm, 0, 0), apply(ctm, 1, 0)
                    c_ = apply(ctm, 0, 1)
                    dw = math.hypot(b_[0] - a[0], b_[1] - a[1])
                    dh = math.hypot(c_[0] - a[0], c_[1] - a[1])
                    ppi = min(wpx / (dw / 72) if dw else 0, hpx / (dh / 72) if dh else 0)
                    mask = truth(xo.get('/ImageMask', False))
                    csn = space_name(xo['/ColorSpace'])[0] if '/ColorSpace' in xo else ('mask' if mask else '?')
                    images.append({'where': where, 'name': str(operands[0]), 'pixels': [wpx, hpx],
                                   'drawn_pt': [round(dw, 2), round(dh, 2)], 'ppi': round(ppi, 1), 'space': csn,
                                   'smask': '/SMask' in xo})
                    if '/ColorSpace' in xo:
                        note_space(f'{where} image {operands[0]}', xo['/ColorSpace'])
                    if ppi < PPI_MIN - 0.5 and not mask:
                        F.append(f'{where}: image {operands[0]} prints at {ppi:.0f} ppi, under {PPI_MIN:.0f}')
                    sm = xo.get('/SMask')
                    if sm is not None:
                        sm = sm.get_object()
                        if '/ColorSpace' in sm:
                            note_space(f'{where} image {operands[0]} SMask', sm['/ColorSpace'])
                else:
                    if id(xo) not in seen:
                        seen.add(id(xo))
                        grp = xo.get('/Group')
                        if grp is not None and '/CS' in grp.get_object():
                            note_space(f'{where} form {operands[0]} group', grp.get_object()['/CS'])
                            groups.append(space_name(grp.get_object()['/CS'])[0])
                        walk_res(xo.get('/Resources'), f'{where} form {operands[0]}', seen)
                        m = [f(v) for v in xo.get('/Matrix', [1, 0, 0, 1, 0, 0])]
                        scan_ops(ContentStream(xo, rd).operations, xo.get('/Resources') or res,
                                 f'{where} form {operands[0]}', seen, mul(m, ctm), g)

    for i, page in enumerate(rd.pages):
        where = f'page {i + 1}'
        seen = set()
        grp = page.get('/Group')
        if grp is not None and '/CS' in grp.get_object():
            note_space(f'{where} group', grp.get_object()['/CS'])
            groups.append(space_name(grp.get_object()['/CS'])[0])
        walk_res(page.get('/Resources'), where, seen)
        scan_ops(ContentStream(page.get_contents(), rd).operations, page.get('/Resources'), where, seen, None)
        if '/Annots' in page:
            F.append(f'{where}: annotations in the press file')
    rep['color_spaces'] = spaces
    rep['transparency_groups'] = groups
    rep['extgstate_overprint_entries'] = [{'OP': a, 'op': b, 'OPM': c} for a, b, c in sorted(overprints)]
    rep['images'] = images
    vals = []
    for (v, kind, how), n in sorted(values.items(), key=lambda x: -x[1]):
        tok = ink_of(v)
        name = 'K100, the black plate alone' if v == (0.0, 0.0, 0.0, 100.0) else (f'{tok[1]} ({tok[2]})' if tok else None)
        vals.append({'cmyk': list(v), 'set_as': f'{how} {kind}', 'times_set': n, 'total_ink': round(sum(v), 1), 'ink': name})
        if name is None:
            rep['notes'].append(f'the {kind} ink {list(v)} is no token on the inks table')
    rep['vector_inks'] = vals
    rep['overprint_paints'] = paints
    for k, n in paints.items():
        if 'knocking out' in k:
            F.append(f'{n} {k}')
        if 'overprinting' in k and not k.startswith('black plate'):
            F.append(f'{n} paints of {k} (only the black plate overprints)')
    rep['vector_tac_max'] = round(tac_vec, 1)
    if tac_vec > TAC_MAX + 0.05:
        F.append(f'a vector ink totals {tac_vec:.1f} percent, over {TAC_MAX:.0f}')
    if not any(k.startswith('black plate') for k in paints):
        rep['notes'].append('no black-plate type or rule in the file')
    if proof:
        rep['proof'] = separations(path, work or os.path.dirname(path))
        for p in rep['proof']['pages']:
            if p['tac_max'] > TAC_MAX + PROOF_ROUNDING:
                F.append(f'page {p["page"]}: total ink {p["tac_max"]:.1f} percent at its darkest, over {TAC_MAX:.0f} (tiffsep, 150 dpi, overprint simulated)')
        pg = max(rep['proof']['pages'], key=lambda p: p['tac_max'], default=None)
        rep['tac_max_with_overprint'] = {'percent': pg['tac_max'], 'page': pg['page']} if pg else None
    return rep


def separations(path, work, dpi=150):
    """Ghostscript's tiffsep at dpi: the four plates of each page as the press sees them, overprint simulated."""
    from PIL import Image
    d = os.path.join(work, 'tiffsep')
    shutil.rmtree(d, ignore_errors=True)
    os.makedirs(d)
    icc = icc_dir(work)
    cmd = ['gs', '-q', '-dSAFER', '-dBATCH', '-dNOPAUSE', '-sDEVICE=tiffsep', f'-r{dpi}', f'-sICCProfilesDir={icc}',
           '-dOverprint=/enable', '-sOutputFile=' + os.path.join(d, 'p%03d.tif'), path]
    r = subprocess.run(cmd, capture_output=True, text=True)
    out = {'dpi': dpi, 'pages': [], 'command': ' '.join(cmd[:-2]) + ' OUT IN'}
    if r.returncode != 0:
        out['error'] = (r.stderr or r.stdout)[:300]
        return out
    n = 1
    while os.path.exists(os.path.join(d, f'p{n:03d}(Cyan).tif')):
        plates = {}
        for c in ('Cyan', 'Magenta', 'Yellow', 'Black'):
            im = Image.open(os.path.join(d, f'p{n:03d}({c}).tif')).convert('L')
            plates[c] = im
        # tiffsep writes each plate as 8-bit coverage, 255 = no ink (read back and checked below)
        w, h = plates['Cyan'].size
        import array
        data = {c: plates[c].tobytes() for c in plates}
        tac = 0
        for i in range(0, w * h):
            s = (255 - data['Cyan'][i]) + (255 - data['Magenta'][i]) + (255 - data['Yellow'][i]) + (255 - data['Black'][i])
            if s > tac:
                tac = s
        out['pages'].append({'page': n, 'size_px': [w, h], 'tac_max': round(tac / 2.55, 1),
                             'plates_dir': d})
        n += 1
    return out


def k_proof(path, k_runs, work, dpi=150):
    """Under each run of black-plate type, on Ghostscript's separations: the black plate reaches 100 percent, and wherever
    it does the cyan plate keeps what lay under the type (overprint), never 0, a knockout (on a ground with cyan)."""
    from PIL import Image
    d = os.path.join(work, 'tiffsep')
    res = []
    cache = {}
    for (pg, x, y, size) in k_runs:
        if pg not in cache:
            try:
                cache[pg] = {c: Image.open(os.path.join(d, f'p{pg:03d}({c}).tif')).convert('L') for c in ('Cyan', 'Black')}
            except FileNotFoundError:
                cache[pg] = None
        ims = cache[pg]
        if ims is None:
            continue
        w, h = ims['Cyan'].size
        sc = dpi / 72.0
        # the run's first em: from its origin up 0.8 of the size, along 1.2 of it
        x0, x1 = int(x * sc), int((x + size * 1.2) * sc) + 1
        y1 = int(h - y * sc) + 1
        y0 = int(h - (y + size * 0.8) * sc)
        box = (max(0, x0), max(0, y0), min(w, x1), min(h, y1))
        if box[2] <= box[0] or box[3] <= box[1]:
            continue
        kb = ims['Black'].crop(box).tobytes()
        cb = ims['Cyan'].crop(box).tobytes()
        full = [i for i, v in enumerate(kb) if v <= 1]          # tiffsep: 0 is full ink, 255 none
        cy = [round((255 - cb[i]) / 2.55, 1) for i in full]
        res.append({'page': pg, 'x': x, 'y': y, 'size_pt': size, 'black_max': round((255 - min(kb)) / 2.55, 1),
                    'k100_pixels': len(full), 'cyan_under_k100': [min(cy), max(cy)] if cy else None})
    return res


# ---------------------------------------------------------------- the command

def main(argv=None):
    ap = argparse.ArgumentParser(description='The press PDF (PDF/X-4) and its preflight')
    ap.add_argument('src')
    ap.add_argument('dst', nargs='?')
    ap.add_argument('--title')
    ap.add_argument('--bleed', type=float, default=9.0)
    ap.add_argument('--date', default=datetime.datetime.now(datetime.timezone.utc).strftime('%Y%m%d'))
    ap.add_argument('--rich-type-from', type=float, default=None)
    ap.add_argument('--inks', default=INKS)
    ap.add_argument('--report')
    ap.add_argument('--json')
    ap.add_argument('--work')
    ap.add_argument('--check', action='store_true')
    ap.add_argument('--no-proof', action='store_true')
    a = ap.parse_args(argv)
    meta, table = load_inks(a.inks)
    work = a.work or os.path.join(os.environ.get('TMPDIR') or '/tmp', 'oa-press-pdf')
    os.makedirs(work, exist_ok=True)
    if sha256(PROFILE) != PROFILE_SHA:
        raise SystemExit('work/build/app-kit/color/GRACoL2013UNC_CRPC3.icc is not the registry file (SHA-256)')
    if a.check:
        rep = preflight(a.src, a.bleed, table, proof=not a.no_proof, work=work)
        out = json.dumps(rep, indent=1)
        if a.json:
            open(a.json, 'w').write(out)
        print(out)
        return 1 if rep['faults'] else 0
    if not a.dst or not a.title:
        ap.error('IN.pdf OUT.pdf and --title are needed for a build')
    inks = Inks(table, a.rich_type_from)
    s1 = os.path.join(work, 'stage1-inks.pdf')
    s2 = os.path.join(work, 'stage2-gs.pdf')
    # the input's boxes: every page drawn at its media size, the trim the bleed inside it
    rd = PdfReader(a.src)
    src_pages = [[round(f(v), 2) for v in p.mediabox] for p in rd.pages]
    step_inks(a.src, s1, inks)
    gs_log = step_gs(s1, s2, work, a.date)
    tmp = a.dst + '.part'
    step_pdfx(s2, tmp, a.title, a.bleed, a.date, gs_version())
    os.replace(tmp, a.dst)
    rep = preflight(a.dst, a.bleed, table, proof=not a.no_proof, work=work)
    rep['input'] = {'file': os.path.basename(a.src), 'pages': src_pages, 'sha256': sha256(a.src)}
    rep['steps'] = {'ghostscript': gs_version(), 'ghostscript_messages': gs_log[:400],
                    'intent': 'relative colorimetric with black point compensation', 'profile': os.path.relpath(PROFILE, ROOT),
                    'inks_table': os.path.relpath(a.inks, ROOT), 'rich_type_from_pt': a.rich_type_from}
    rep['inks_written'] = {f'{hx} {plate}': n for (hx, plate), n in sorted(inks.used.items())}
    rep['untokened_colors'] = inks.untokened
    rep['halo_steps'] = inks.halos
    if inks.untokened:
        rep['notes'].append('vector colors that are no token, converted by the profile: ' + ', '.join(sorted(inks.untokened)))
    rep['black_plate'] = {'type_runs': len(inks.k_runs) + inks.k_turned, 'upright_runs_read': len(inks.k_runs), 'turned_runs': inks.k_turned,
                          'lines_and_rules': inks.k_lines, 'four_color_type_runs': inks.rich,
                          # B27 (Apply 3): the limits this build used, the Stone hairlines it set at 0.5 pt, and the dark pages
                          'thin_charcoal_pt': THIN, 'stone_hairline_pt': HAIR, 'stone_hairlines': dict(inks.hair),
                          'dark_pages': sorted(inks.dark_pages)}
    if not a.no_proof and inks.k_runs:
        kp = k_proof(a.dst, inks.k_runs, work)
        cyans = sorted({v for r in kp if r['cyan_under_k100'] for v in r['cyan_under_k100']})
        rep['black_plate']['proof'] = {'runs_read': len(kp), 'dpi': 150,
                                       'black_max_min': min((r['black_max'] for r in kp), default=None),
                                       'cyan_under_k100_min_max': [cyans[0], cyans[-1]] if cyans else None}
        # a run whose box holds no black at all is a space glyph or a run painted over: no reading, never a fault
        bad_k = [r for r in kp if 1 <= r['black_max'] < 99]
        rep['black_plate']['proof']['runs_with_no_ink_read'] = sum(1 for r in kp if r['black_max'] < 1)
        bad_c = [r for r in kp if r['cyan_under_k100'] and r['cyan_under_k100'][0] < 1]
        if bad_k:
            rep['faults'].append(f'{len(bad_k)} runs of black-plate type never reach K100 on the plates, first {bad_k[0]}')
        if bad_c:
            rep['notes'].append(f'{len(bad_c)} runs of black-plate type show bare cyan (0) under K100 pixels: a knockout, or type on '
                                f'bare paper; first {bad_c[0]}')
    out = json.dumps(rep, indent=1)
    if a.report:
        open(a.report, 'w').write(out)
    print(out)
    return 1 if rep['faults'] else 0


if __name__ == '__main__':
    sys.exit(main())
