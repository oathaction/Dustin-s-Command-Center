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
  - the speaker notes, one paragraph each;
  - the file's title in its core properties.
Chat 15b (Engineer P, D4-1170): python-pptx dates each zip entry by the clock and its template's core properties carry 2013
dates, the template author's name and "generated using python-pptx". The core properties' created and modified dates are
now the deck's date (DECK.json's "date", the export's, midnight UTC; else SOURCE_DATE_EPOCH), their last-modified-by and
description are empty, and every zip entry is dated the same, in python-pptx's order and compression, so the same deck
writes the same bytes.
Then reads the file back and prints a JSON report: slides, titles, shapes in order, fonts, pictures with alt or decorative,
notes, and faults (a slide with no title, two slides with one title, a picture with neither alt nor the decorative flag).
Fonts are named, not embedded: python-pptx cannot embed a font (PowerPoint embeds at save, "Embed fonts in the file").
"""
import datetime
import json
import os
import sys
import zipfile

from lxml import etree
from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.text import MSO_ANCHOR, MSO_AUTO_SIZE, PP_ALIGN
from pptx.oxml.ns import qn
from pptx.util import Emu, Pt

EMU = 6350
GROUND = {'prussian': RGBColor(0x1F, 0x2D, 0x5A), 'newsprint': RGBColor(0xDC, 0xD9, 0xD2), 'white': RGBColor(0xFF, 0xFF, 0xFF)}
INK = {'white': RGBColor(0xFF, 0xFF, 0xFF), None: RGBColor(0x12, 0x12, 0x12), 'newsprint': RGBColor(0x12, 0x12, 0x12)}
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


def mark_decorative(pic):
    cnv = pic._element.find(qn('p:nvPicPr')).find(qn('p:cNvPr'))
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
        notes = slide.notes_slide.notes_text_frame
        notes.text = '\n'.join(sd.get('notes') or [])
    prs.core_properties.title = deck['title']
    prs.core_properties.language = 'en-US'
    # D4-1170 (chat 15b): no clock and no template author in the file
    when = deck_date(deck)
    prs.core_properties.created = when
    prs.core_properties.modified = when
    prs.core_properties.last_modified_by = ''
    prs.core_properties.comments = ''
    prs.core_properties.revision = 1
    prs.save(out)
    pin_zip(out, when)


def deck_date(deck):
    """The deck's date as a naive UTC datetime at midnight: DECK.json's "date" (YYYYMMDD), else SOURCE_DATE_EPOCH."""
    if deck.get('date'):
        return datetime.datetime.strptime(str(deck['date']), '%Y%m%d')
    if os.environ.get('SOURCE_DATE_EPOCH'):
        return datetime.datetime.fromtimestamp(int(os.environ['SOURCE_DATE_EPOCH']), datetime.timezone.utc).replace(tzinfo=None)
    raise SystemExit('slides_pptx.py: DECK.json has no "date" and SOURCE_DATE_EPOCH is not set; the file would carry the clock')


def pin_zip(path, when):
    """Rewrite the .pptx with every entry dated `when`, in the order, compression and attributes python-pptx wrote."""
    tmp = path + '.part'
    stamp = (when.year, when.month, when.day, when.hour, when.minute, when.second)
    with zipfile.ZipFile(path) as zi, zipfile.ZipFile(tmp, 'w') as zo:
        for i in zi.infolist():
            z = zipfile.ZipInfo(i.filename, date_time=stamp)
            z.compress_type = i.compress_type
            z.external_attr = i.external_attr
            z.create_system = i.create_system
            zo.writestr(z, zi.read(i.filename))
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
        notes = s.notes_slide.notes_text_frame.text if s.has_notes_slide else ''
        if not title:
            rep['faults'].append(f'slide {i + 1}: no title in its title placeholder')
        titles.append(title)
        rep['slides'].append({'n': i + 1, 'title': title, 'title_first': order[0] == (t.name if t is not None else None), 'shapes': order,
                              'fonts': sorted(fonts), 'pictures': pics, 'notes_chars': len(notes)})
    if len(set(titles)) != len(titles):
        rep['faults'].append('two slides share a title')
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
