#!/usr/bin/env python3
"""The deck as a .pptx (chat 15, Engineer P; DD15a-4.3, AL15a-10, P4-2): python-pptx from the slide renderer's deck file.

Usage:
  python3 -I work/build/app-kit/tools/slides_pptx.py DECK.json OUT.pptx

DECK.json is renderers/slide-deck.mjs's record of each slide: its ground, its title, its speaker notes, and its shapes in the
order the slide draws them, each with its place in px on the 1,920 by 1,080 slide (the .pptx is 13.333 by 7.5 in, so 1 px is
6,350 EMU and 1 pt is 2 px). Writes OUT.pptx:
  - each slide's background in its ground's sRGB value (Prussian #1F2D5A, Newsprint #DCD9D2); slides never take CMYK;
  - the slide's title in its title placeholder, first in the shape tree, at the place and size the slide sets it (every
    slide shows its title, so none is placed off the slide), unique across the deck;
  - every other block as live text in a text box, in the order the slide reads (DD15a-4.3), with the faces named as Office
    names the static faces: "Inter" (400; 700 as bold), "Inter SemiBold" (600), "Inter Tight ExtraBold" (800), "Lora"
    (italic); sizes in points (px / 2), exact line spacing, tracking as a run's spacing, capitals by the run's caps attribute
    (the words keep their own case for a screen reader), language en-US;
  - the marks and the chart as pictures (PNG at twice size, drawn by Chromium from the slide's own markup), each chart and
    the wordmark with its alt (descr), the lockmarks marked decorative (Office's decorative flag);
  - a slide's drawn boxes (Apply 3, B28: the ask slide's card, its red band and the band's foot rule; a shape of kind
    "rect" with a fill, or a line and its weight in px) as rectangles with no text, each marked decorative;
  - the speaker notes, one paragraph each;
  - the file's title in its core properties.
Chat 15b (Engineer P, D4-1170, PR-2, PR-5): python-pptx dates each zip entry by the clock, and its template's properties
carry 2013 dates, the template author's name, "generated using python-pptx", "Microsoft Macintosh PowerPoint", "On-screen
Show (4:3)", zero slides and a 4:3 slide size type. Now: the core properties' author and last editor "Oath & Action",
created and modified at the deck's date (DECK.json's "date", the export's, midnight UTC; else SOURCE_DATE_EPOCH), revision
1, no description; the app properties written from the deck (Widescreen, its slides, its notes, the slide titles); sldSz's
type custom; every zip entry dated the deck's date, in python-pptx's order and compression, so the same deck writes the same
bytes. report() reads them back and faults on any python-pptx default left.
Then reads the file back and prints a JSON report: slides, titles, shapes in order, fonts, pictures with alt or decorative,
notes, and faults (a slide with no title, two slides with one title, a picture with neither alt nor the decorative flag).
Fonts are named, not embedded: python-pptx cannot embed a font (PowerPoint embeds at save, "Embed fonts in the file").
"""
import datetime
import json
import os
import re
import sys
import zipfile

from lxml import etree
from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, MSO_AUTO_SIZE, PP_ALIGN
from pptx.oxml.ns import qn
from pptx.util import Emu, Pt

EMU = 6350
GROUND = {'prussian': RGBColor(0x1F, 0x2D, 0x5A), 'newsprint': RGBColor(0xDC, 0xD9, 0xD2), 'white': RGBColor(0xFF, 0xFF, 0xFF)}
INK = {'white': RGBColor(0xFF, 0xFF, 0xFF), None: RGBColor(0x12, 0x12, 0x12), 'newsprint': RGBColor(0x12, 0x12, 0x12),
       # Apply 3 (B28): the section numeral's ink, the ground's secondary (--oa-color-text-secondary-on-newsprint, Deep Stone)
       'secondary': RGBColor(0x4E, 0x53, 0x5B)}
# Apply 3 (B28): a drawn box's paints: Charcoal, and the ask band's red (--oa-color-action-ask-fill-on-newsprint)
PAINT = {'ink': RGBColor(0x12, 0x12, 0x12), 'red': RGBColor(0xE6, 0x39, 0x46)}
DECORATIVE = '{C183D7F6-B498-43B3-948B-1728B52AA6E4}'


def face(sh):
    """(Office family, bold, italic) for a block's face and weight"""
    if sh.get('face') == 'it':
        return 'Inter Tight ExtraBold', False, False
    if sh.get('face') == 'lora':
        return 'Lora', False, True
    w = sh.get('weight', 400)
    if w == 600:
        return 'Inter SemiBold', False, False
    return 'Inter', w >= 700, False


def style_run(run, sh, label=False):
    name, bold, italic = face(sh) if not label else ('Inter', True, False)
    size_px = sh['size']
    f = run.font
    f.name = name
    f.size = Pt(size_px / 2)
    f.bold = bold
    f.italic = italic
    f.color.rgb = INK.get(sh.get('ink'), INK[None])
    rpr = run._r.get_or_add_rPr()
    rpr.set('lang', 'en-US')
    track = 0.06 if label else sh.get('track', 0)
    if track:
        rpr.set('spc', str(round(track * size_px / 2 * 100)))
    if label or sh.get('caps'):
        rpr.set('cap', 'all')


def fill_text(tf, sh):
    tf.clear()
    tf.word_wrap = True
    tf.auto_size = MSO_AUTO_SIZE.NONE
    tf.vertical_anchor = MSO_ANCHOR.TOP
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
    p = tf.paragraphs[0]
    p.line_spacing = Pt(sh['lh'] / 2)
    p.alignment = PP_ALIGN.RIGHT if sh.get('align') == 'right' else PP_ALIGN.LEFT
    if sh.get('lines'):
        for i, line in enumerate(sh['lines']):
            if i:
                p.add_line_break()
            r = p.add_run()
            r.text = line
            style_run(r, sh)
        return
    for rr in sh.get('runs') or []:
        r = p.add_run()
        r.text = rr.get('text', '')
        style_run(r, sh, label=bool(rr.get('chip')))
        if rr.get('label'):
            r2 = p.add_run()
            r2.text = '  ' + rr['label']
            style_run(r2, sh, label=True)


def box(sh):
    lines = len(sh['lines']) if sh.get('lines') else max(1, round(len(''.join(r.get('text', '') + (r.get('label') or '') for r in sh.get('runs') or [])) * sh['size'] * 0.55 / max(1, sh['w'])) + 1)
    return Emu(round(sh['x'] * EMU)), Emu(round(sh['top'] * EMU)), Emu(round(sh['w'] * EMU)), Emu(round(lines * sh['lh'] * EMU))


def mark_decorative(pic, nv='p:nvPicPr'):
    cnv = pic._element.find(qn(nv)).find(qn('p:cNvPr'))
    ext_lst = etree.SubElement(cnv, qn('a:extLst'))
    ext = etree.SubElement(ext_lst, qn('a:ext'))
    ext.set('uri', DECORATIVE)
    dec = etree.SubElement(ext, '{http://schemas.microsoft.com/office/drawing/2017/decorative}decorative', nsmap={'adec': 'http://schemas.microsoft.com/office/drawing/2017/decorative'})
    dec.set('val', '1')


def build(deck, out):
    prs = Presentation()
    prs.slide_width = Emu(deck['w'] * EMU)
    prs.slide_height = Emu(deck['h'] * EMU)
    layout = prs.slide_layouts[5]            # Title Only: one title placeholder
    for sd in deck['slides']:
        slide = prs.slides.add_slide(layout)
        bg = slide.background.fill
        bg.solid()
        bg.fore_color.rgb = GROUND[sd['ground']]
        title_sh = next((s for s in sd['shapes'] if s.get('kind') == 'text' and s.get('role') == 'title'), None)
        t = slide.shapes.title
        if title_sh:
            t.left, t.top, t.width, t.height = box(title_sh)
            fill_text(t.text_frame, title_sh)
        else:
            t.text = sd['title']
        for sh in sd['shapes']:
            if sh is title_sh:
                continue
            if sh['kind'] == 'text':
                tb = slide.shapes.add_textbox(*box(sh))
                tb.name = sh.get('role', 'text')
                fill_text(tb.text_frame, sh)
            elif sh['kind'] in ('mark', 'chart') and sh.get('png'):
                pic = slide.shapes.add_picture(sh['png'], Emu(round(sh['x'] * EMU)), Emu(round(sh['y'] * EMU)), Emu(round(sh['w'] * EMU)), Emu(round(sh['h'] * EMU)))
                cnv = pic._element.find(qn('p:nvPicPr')).find(qn('p:cNvPr'))
                if sh.get('alt'):
                    cnv.set('descr', sh['alt'])
                    pic.name = sh.get('key') or sh['kind']
                else:
                    cnv.set('descr', '')
                    mark_decorative(pic)
                    pic.name = (sh.get('key') or 'mark') + ' (decorative)'
            elif sh['kind'] == 'rect':
                # Apply 3 (B28): a drawn box, no text, decorative; a line is drawn inside the box's edge, as CSS draws a border
                lw = sh.get('line_w') or 0
                rc = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Emu(round((sh['x'] + lw / 2) * EMU)), Emu(round((sh['y'] + lw / 2) * EMU)),
                                            Emu(round((sh['w'] - lw) * EMU)), Emu(round((sh['h'] - lw) * EMU)))
                rc.shadow.inherit = False
                if sh.get('fill'):
                    rc.fill.solid()
                    rc.fill.fore_color.rgb = PAINT[sh['fill']]
                else:
                    rc.fill.background()
                if sh.get('line'):
                    rc.line.color.rgb = PAINT[sh['line']]
                    rc.line.width = Emu(round(lw * EMU))
                else:
                    rc.line.fill.background()
                rc._element.find(qn('p:nvSpPr')).find(qn('p:cNvPr')).set('descr', '')
                mark_decorative(rc, 'p:nvSpPr')
                rc.name = (sh.get('key') or 'box') + ' (decorative)'
        notes = slide.notes_slide.notes_text_frame
        notes.text = '\n'.join(sd.get('notes') or [])
    prs.core_properties.title = deck['title']
    prs.core_properties.language = 'en-US'
    # D4-1170, PR-2 (chat 15b): no clock and no template author in the file
    when = deck_date(deck)
    cp = prs.core_properties
    cp.author = OWNER
    cp.last_modified_by = OWNER
    cp.created = when
    cp.modified = when
    cp.comments = ''
    cp.revision = 1
    prs.part._element.find(qn('p:sldSz')).set('type', 'custom')
    prs.save(out)
    theme = 'Office Theme'
    with zipfile.ZipFile(out) as z:
        th = z.read('ppt/theme/theme1.xml') if 'ppt/theme/theme1.xml' in z.namelist() else b''
        mm = re.search(rb'<a:theme[^>]*\sname="([^"]*)"', th)
        if mm:
            theme = mm.group(1).decode('utf8')
    titles = [plain_title(sd) for sd in deck['slides']]
    pin_zip(out, when, {'docProps/app.xml': app_xml(titles, len(deck['slides']), theme)})


OWNER = 'Oath & Action'
APP = 'Oath & Action application kit'
DEFAULTS = {'author': ('', None), 'last_modified_by': ('Steve Canny', 'python-pptx'), 'comments': ('generated using python-pptx',)}


def plain_title(sd):
    """The slide's title as one line (DECK.json's "title", which the title placeholder prints)."""
    return ' '.join(str(sd.get('title') or '').split())


def app_xml(titles, n, theme):
    """docProps/app.xml from the deck: the format, the slides and notes it holds, the theme and the slide titles."""
    from xml.sax.saxutils import escape
    parts = [theme] + titles
    return ('<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\n'
            '<Properties xmlns="http://schemas.openxmlformats.org/officeDocument/2006/extended-properties" '
            'xmlns:vt="http://schemas.openxmlformats.org/officeDocument/2006/docPropsVTypes">'
            f'<Application>{escape(APP)}</Application><PresentationFormat>Widescreen</PresentationFormat>'
            f'<Slides>{n}</Slides><Notes>{n}</Notes><HiddenSlides>0</HiddenSlides><MMClips>0</MMClips><ScaleCrop>false</ScaleCrop>'
            '<HeadingPairs><vt:vector size="4" baseType="variant"><vt:variant><vt:lpstr>Theme</vt:lpstr></vt:variant>'
            '<vt:variant><vt:i4>1</vt:i4></vt:variant><vt:variant><vt:lpstr>Slide Titles</vt:lpstr></vt:variant>'
            f'<vt:variant><vt:i4>{len(titles)}</vt:i4></vt:variant></vt:vector></HeadingPairs>'
            f'<TitlesOfParts><vt:vector size="{len(parts)}" baseType="lpstr">'
            + ''.join(f'<vt:lpstr>{escape(x)}</vt:lpstr>' for x in parts)
            + '</vt:vector></TitlesOfParts><Company></Company><LinksUpToDate>false</LinksUpToDate><SharedDoc>false</SharedDoc>'
            '<HyperlinksChanged>false</HyperlinksChanged></Properties>').encode('utf8')


def deck_date(deck):
    """The deck's date as a naive UTC datetime at midnight: DECK.json's "date" (YYYYMMDD), else SOURCE_DATE_EPOCH."""
    if deck.get('date'):
        return datetime.datetime.strptime(str(deck['date']), '%Y%m%d')
    if os.environ.get('SOURCE_DATE_EPOCH'):
        return datetime.datetime.fromtimestamp(int(os.environ['SOURCE_DATE_EPOCH']), datetime.timezone.utc).replace(tzinfo=None)
    raise SystemExit('slides_pptx.py: DECK.json has no "date" and SOURCE_DATE_EPOCH is not set; the file would carry the clock')


def pin_zip(path, when, replace=None):
    """Rewrite the .pptx with every entry dated `when`, in the order, compression and attributes python-pptx wrote; an
    entry named in `replace` takes those bytes."""
    tmp = path + '.part'
    stamp = (when.year, when.month, when.day, when.hour, when.minute, when.second)
    with zipfile.ZipFile(path) as zi, zipfile.ZipFile(tmp, 'w') as zo:
        for i in zi.infolist():
            z = zipfile.ZipInfo(i.filename, date_time=stamp)
            z.compress_type = i.compress_type
            z.external_attr = i.external_attr
            z.create_system = i.create_system
            zo.writestr(z, (replace or {}).get(i.filename) or zi.read(i.filename))
    os.replace(tmp, path)


def report(out):
    prs = Presentation(out)
    rep = {'file': out, 'slides': [], 'faults': [], 'size_in': [round(prs.slide_width / 914400, 3), round(prs.slide_height / 914400, 3)]}
    titles = []
    for i, s in enumerate(prs.slides):
        t = s.shapes.title
        title = t.text_frame.text.replace('\x0b', ' ').replace('\n', ' ') if t is not None else None
        order, fonts, pics = [], set(), []
        for sh in s.shapes:
            order.append(sh.name)
            if sh.has_text_frame:
                for p in sh.text_frame.paragraphs:
                    for r in p.runs:
                        if r.font.name:
                            fonts.add(r.font.name + (' bold' if r.font.bold else '') + (' italic' if r.font.italic else ''))
            if sh.shape_type == 13:
                cnv = sh._element.find(qn('p:nvPicPr')).find(qn('p:cNvPr'))
                dec = cnv.find('.//{http://schemas.microsoft.com/office/drawing/2017/decorative}decorative') is not None
                pics.append({'name': sh.name, 'alt': cnv.get('descr'), 'decorative': dec})
                if not cnv.get('descr') and not dec:
                    rep['faults'].append(f'slide {i + 1}: picture {sh.name} has neither alt nor the decorative flag')
            # Apply 3 (B28): a drawn box (an auto shape with no words) is decorative, or it is a fault
            if sh.shape_type == 1 and not (sh.has_text_frame and sh.text_frame.text.strip()):
                cnv = sh._element.find(qn('p:nvSpPr')).find(qn('p:cNvPr'))
                dec = cnv.find('.//{http://schemas.microsoft.com/office/drawing/2017/decorative}decorative') is not None
                pics.append({'name': sh.name, 'alt': cnv.get('descr'), 'decorative': dec, 'box': True})
                if not dec:
                    rep['faults'].append(f'slide {i + 1}: the drawn box {sh.name} is not marked decorative')
        notes = s.notes_slide.notes_text_frame.text if s.has_notes_slide else ''
        if not title:
            rep['faults'].append(f'slide {i + 1}: no title in its title placeholder')
        titles.append(title)
        rep['slides'].append({'n': i + 1, 'title': title, 'title_first': order[0] == (t.name if t is not None else None), 'shapes': order,
                              'fonts': sorted(fonts), 'pictures': pics, 'notes_chars': len(notes)})
    if len(set(titles)) != len(titles):
        rep['faults'].append('two slides share a title')
    # PR-2 (chat 15b): the file's own properties, read back; any python-pptx default left is a fault
    cp = prs.core_properties
    with zipfile.ZipFile(out) as z:
        app = z.read('docProps/app.xml').decode('utf8')
        pres = z.read('ppt/presentation.xml').decode('utf8')
        times = sorted({i.date_time for i in z.infolist()})
    sld = re.search(r'<p:sldSz[^>]*/>', pres)
    from xml.sax.saxutils import unescape
    tag = lambda k: unescape((re.search(rf'<{k}>([^<]*)</{k}>', app) or [None, ''])[1])
    rep['properties'] = {'author': cp.author, 'last_modified_by': cp.last_modified_by, 'created': cp.created.isoformat() if cp.created else None,
                         'modified': cp.modified.isoformat() if cp.modified else None, 'revision': cp.revision, 'description': cp.comments,
                         'application': tag('Application'), 'format': tag('PresentationFormat'), 'slides': tag('Slides'), 'notes': tag('Notes'),
                         'sldSz': sld.group(0) if sld else None, 'zip_times': [list(t) for t in times]}
    pr = rep['properties']
    for k, bad in DEFAULTS.items():
        if getattr(cp, k) in bad:
            rep['faults'].append(f'core properties: {k} is python-pptx\u2019s default ({getattr(cp, k)!r})')
    if cp.author != OWNER or cp.last_modified_by != OWNER:
        rep['faults'].append(f'core properties: author and last editor are not {OWNER}')
    if not cp.created or cp.created.year < 2020 or cp.created != cp.modified or cp.revision != 1:
        rep['faults'].append('core properties: created and modified are not the export date, or revision is not 1')
    if pr['application'] != APP or pr['format'] != 'Widescreen' or pr['slides'] != str(len(prs.slides)) or pr['notes'] != str(sum(1 for s in prs.slides if s.has_notes_slide)):
        rep['faults'].append(f'app properties: {pr["application"]}, {pr["format"]}, {pr["slides"]} slides, {pr["notes"]} notes; not the deck\u2019s')
    if not sld or 'type="custom"' not in sld.group(0) or 'screen4x3' in sld.group(0):
        rep['faults'].append(f'presentation: slide size {pr["sldSz"]}, not custom')
    if len(times) != 1:
        rep['faults'].append(f'zip entries carry {len(times)} dates, not one')
    return rep


def main(argv):
    if len(argv) != 2:
        print(__doc__.split('\n\n')[1], file=sys.stderr)
        return 2
    deck = json.load(open(argv[0], encoding='utf8'))
    build(deck, argv[1])
    rep = report(argv[1])
    print(json.dumps(rep, ensure_ascii=False))
    return 1 if rep['faults'] else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
