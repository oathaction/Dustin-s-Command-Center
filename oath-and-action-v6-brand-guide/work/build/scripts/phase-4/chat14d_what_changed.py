"""Chat 14d's what-changed page (DR-394): what board 2's answers changed in version 18, before and after, asking nothing.

Run from the project folder:
  python3 -I work/build/scripts/phase-4/chat14d_what_changed.py <captures folder> <facts.json>
The captures folder holds before/ and after/ (review_capture.cjs's layout, newsprint-2x/1440/<specimen>.png) and
exp-before/ (version 17's exports, by file name). facts.json holds the figures read at the close (checks, scores).
Writes work/boards/phase-4/chat-14d/20261204_Chat-14d-What-Changed.html and its img/ folder (lossless-looking WebP).
"""
import json
import os
import re
import sys
from html import escape

from PIL import Image, ImageChops

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))))
OUT_DIR = os.path.join(ROOT, 'work/boards/phase-4/chat-14d')
IMG_DIR = os.path.join(OUT_DIR, 'img')
PAGE = os.path.join(OUT_DIR, '20261204_Chat-14d-What-Changed.html')
EXPORTS = os.path.join(ROOT, 'work/build/exports/phase-4')
STYLE_SRC = os.path.join(ROOT, 'work/boards/phase-4/chat-14/20261201_Chat-14-Progress.html')

CAP, FACTS = sys.argv[1], json.load(open(sys.argv[2], encoding='utf-8'))
os.makedirs(IMG_DIR, exist_ok=True)


def rows_equal(a, b, ya, yb):
    return a.crop((0, ya, a.width, ya + 1)).tobytes() == b.crop((0, yb, b.width, yb + 1)).tobytes()


def changed_band(a, b):
    """The rows where two captures of one plate differ: the first differing row from the top, and from the foot of each."""
    n = min(a.height, b.height)
    top = next((y for y in range(n) if not rows_equal(a, b, y, y)), n)
    foot = 0
    while foot < n - top and rows_equal(a, b, a.height - 1 - foot, b.height - 1 - foot):
        foot += 1
    return top, a.height - foot, b.height - foot


def save(img, name, width=None):
    if width and img.width > width:
        img = img.resize((width, round(img.height * width / img.width)), Image.LANCZOS)
    path = os.path.join(IMG_DIR, name + '.webp')
    img.save(path, 'WEBP', quality=86, method=6)
    return 'img/' + name + '.webp', img.width, img.height


def plate_pair(spec, cap_h=1500):
    """Before and after crops of one plate at 2x, from 60 px (CSS) above its first change to 60 px below its last."""
    a = Image.open(os.path.join(CAP, 'before/newsprint-2x/1440', spec + '.png')).convert('RGB')
    b = Image.open(os.path.join(CAP, 'after/newsprint-2x/1440', spec + '.png')).convert('RGB')
    top, end_a, end_b = changed_band(a, b)
    out = []
    for img, end, tag in ((a, end_a, 'before'), (b, end_b, 'after')):
        y0 = max(0, top - 120)
        y1 = min(img.height, max(end + 120, y0 + 200), y0 + cap_h * 2)
        out.append(save(img.crop((0, y0, img.width, y1)), f'{spec}-{tag}'))
    return out


def export_pair(name, width):
    a = Image.open(os.path.join(CAP, 'exp-before', name)).convert('RGB')
    b = Image.open(os.path.join(EXPORTS, name)).convert('RGB')
    stem = re.sub(r'^\d{8}_', '', name)[:-4].lower()
    return [save(a, stem + '-before', width * 2), save(b, stem + '-after', width * 2)]


def figure(pair, display_w, cap_before, cap_after):
    cells = []
    for (src, w, h), cap, tag in zip(pair, (cap_before, cap_after), ('Version 17', 'Version 18')):
        dh = round(h * display_w / w)
        cells.append(f'<figure class="pic" style="--w:{display_w}px"><img src="{src}" width="{display_w}" height="{dh}" '
                     f'alt="{escape(cap)}" loading="lazy"><figcaption><span class="label">{tag}</span>{escape(cap)}'
                     '</figcaption></figure>')
    return '<div class="two">' + ''.join(cells) + '</div>'


ITEMS = FACTS['items']
body = []
for it in ITEMS:
    body.append(f'<h2 id="{it["id"]}">{escape(it["title"])}</h2>')
    for p in it['words']:
        body.append(f'<p>{escape(p)}</p>')
    for shot in it.get('plates', []):
        body.append(figure(plate_pair(shot['spec']), 434, shot['before'], shot['after']))
    for shot in it.get('exports', []):
        w = shot.get('w', 434)
        body.append(figure(export_pair(shot['file'], w), w, shot['before'], shot['after']))
    if it.get('note'):
        body.append(f'<p class="note">{escape(it["note"])}</p>')

src = open(STYLE_SRC, encoding='utf-8').read()
style = src[src.find('<style>') + 7:src.find('</style>')]
facts = ''.join(f'<div class="fact"><b>{escape(f[0])}</b><span>{escape(f[1])}</span></div>' for f in FACTS['facts'])
toc = ''.join(f'<li><a href="#{it["id"]}">{escape(it["short"])}</a></li>' for it in ITEMS)
toc += ''.join(f'<li><a href="#{x["id"]}">{escape(x["title"])}</a></li>' for x in FACTS['sections'])
extra = ''.join(f'<h2 id="{s["id"]}">{escape(s["title"])}</h2>' + ''.join(f'<p>{escape(p)}</p>' for p in s['words'])
                + ('<ul>' + ''.join(f'<li>{escape(li)}</li>' for li in s.get('list', [])) + '</ul>' if s.get('list') else '')
                for s in FACTS['sections'])
html = f'''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{escape(FACTS["title"])}</title>
<style>{style}
ul {{ max-width: 46rem; padding-left: 1.2em }} li {{ margin: 0 0 6px }}
.scroll {{ overflow-x: auto }}
table.sc {{ border-collapse: collapse; font-size: 15px; margin: 16px 0; font-variant-numeric: tabular-nums }}
table.sc th, table.sc td {{ border-bottom: 1px solid var(--rule); padding: 6px 10px; text-align: right }}
table.sc th:first-child, table.sc td:first-child {{ text-align: left }}
</style></head><body><div class="wrap">
<div class="mast"><span class="word">Oath <span class="amp">&amp;</span> Action</span><span class="kick">Edition 06 · chat 14d</span></div>
<h1>{escape(FACTS["h1"])}</h1>
<p class="lede">{escape(FACTS["lede"])}</p>
<div class="facts">{facts}</div>
<nav class="toc" aria-label="On this page"><ol>{toc}</ol></nav>
{FACTS.get("scores_html", "")}
{"".join(body)}
{extra}
<p class="note">{escape(FACTS["foot"])}</p>
</div></body></html>
'''
open(PAGE, 'w', encoding='utf-8').write(html)
print(PAGE, len(html.encode()), 'bytes;', len(os.listdir(IMG_DIR)), 'images')
