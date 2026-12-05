"""Chat 15's progress page (DR-405): chapters 24 and 25 as built. It asks Dustin nothing.

Sections: what the chat built, with its figures; the twenty-page report as the booklet opens, view by view; V5's twelve
pages beside the twenty; chapter 25's seven pieces; where the creative director's scores stand; the checks run and not run;
what goes to chat 15b. Every figure comes from --facts, a JSON file the main session writes from the strict build's report
and the checks' own outputs, so the page states nothing the files do not.

Usage, from the project folder:
  python3 -I work/build/scripts/phase-4/chat_15_progress_build.py --facts FACTS.json [--out DIR]

It writes 20261205_Chat-15-Progress.html and its img/ folder (WebP) into --out (work/boards/phase-4/chat-15/ by default)
and removes only its own img/ folder first. It exits 1, naming each fault, on an em or en dash, a straight apostrophe,
a question mark in the page's own words, a missing picture or an image without alt text.
"""
import argparse
import html
import json
import re
import shutil
import sys
from pathlib import Path

from PIL import Image

ROOT = Path.cwd()
EXP = ROOT / 'work/build/exports/phase-4'
V5 = ROOT / 'work/handoffs/phase-4/chat-15-v5-report'
D = '20261205_'

# The views as the booklet opens (the twenty-page specs, hand-over 1, section 1.3, as revised).
VIEWS = [
    (None, 1, 'The cover: the decision named, with the crop of B.'),
    (2, 3, 'Contents beside the key findings: the map of the argument and the answer first.'),
    (4, 5, 'Part one opens on Charcoal; the resident’s question is the page’s head.'),
    (6, 7, 'The case study spread: one household’s month, then its weekday hour by hour.'),
    (8, 9, 'Part two opens on Prussian, the record’s color, facing the key to reading the evidence.'),
    (10, 11, 'The center spread, printed whole on one side of the innermost sheet: who decides, and what the money buys.'),
    (12, 13, 'The figure spread: five steps become four, beside the decision’s dates on one axis.'),
    (14, 15, 'Part three opens on Charcoal, facing the four moves.'),
    (16, 17, 'Before and after the meeting: the one working red is page 16’s ask band.'),
    (18, 19, 'The back pages: sources and methods, and about this brief with the L6 strip.'),
    (20, None, 'The back cover: the locked line and the reader promise.'),
]

PIECES = [
    ('Explainer-Open-Primaries-Front-Proof-1632x2112.png', 'P01, the one-page explainer, front', 'Explainer front: the rule, who it leaves out, the invented bill H.99011 and its tracker, and the one ask card.'),
    ('Explainer-Open-Primaries-Back-Proof-1632x2112.png', 'P01, the explainer, back', 'Explainer back: the Election Assistance Commission’s counts by primary type as of December 1, 2026, with the glossary and the sources.'),
    ('Letterhead-Letter-Proof-1632x2112.png', 'P02, the letterhead', 'Letterhead on white stock with an invented letter to the committee chair, each invented item labeled.'),
    ('Slides-Open-Primaries-Briefing-1-Cover-1920x1080.png', 'P03, slide cover', 'Slide cover on Prussian: the question the briefing answers and the locked line.'),
    ('Slides-Open-Primaries-Briefing-2-Content-1920x1080.png', 'P04, content slide', 'Content slide: one point, its paragraph and its source.'),
    ('Slides-Open-Primaries-Briefing-3-Data-1920x1080.png', 'P05, data slide', 'Data slide: chart S04 at its approved width with a one-line title; the whole title and source line sit in the speaker notes.'),
    ('Poster-Hearing-Workshop-Poster-Proof-2304x3456.png', 'P06, event poster, 24 by 36 in', 'Event poster for an invented workshop at the Wrenfield Public Library, with its agenda and the ask card.'),
    ('Table-Tent-Sign-In-Flat-Proof-2112x3264.png', 'P07, table tent, flat', 'Table tent as printed flat: face A set upside down above the fold, face B upright below it.'),
    ('Table-Tent-Sign-In-Standing-Proof-2144x816.png', 'P07, table tent, standing', 'Table tent standing: both faces upright, read from either side of the table.'),
]

BANNED = ['—', '–', ' really ', ' truly ', ' genuinely ', ' actually ', ' leverage', ' underscore', ' reflect']


def esc(s):
    return html.escape(s, quote=True)


def webp(src, dst, width, quality=90):
    im = Image.open(src).convert('RGB')
    h = round(im.height * width / im.width)
    im.resize((width, h), Image.LANCZOS).save(dst, 'WEBP', quality=quality, method=6)
    return width, h


def spread(left, right, dst, page_w=600):
    pg = lambda n: Image.open(EXP / f'{D}Research-Brief-01-Page-{n:02d}-Proof-1632x2112.png').convert('RGB')
    ph = round(2112 * page_w / 1632)
    sheet = Image.new('RGB', (2 * page_w, ph), (215, 212, 205))
    if left:
        sheet.paste(pg(left).resize((page_w, ph), Image.LANCZOS), (0, 0))
    if right:
        sheet.paste(pg(right).resize((page_w, ph), Image.LANCZOS), (page_w, 0))
    sheet.save(dst, 'WEBP', quality=90, method=6)
    return 2 * page_w, ph


def build(facts, out):
    img = out / 'img'
    if img.exists():
        shutil.rmtree(img)
    img.mkdir(parents=True)
    faults = []
    views = []
    for i, (l, r, beat) in enumerate(VIEWS, 1):
        name = f'view-{i:02d}.webp'
        w, h = spread(l, r, img / name)
        pages = 'page ' + str(l or r) if not (l and r) else f'pages {l} and {r}'
        alt = f'View {i}, {pages} of Research brief 01 as the booklet opens. {beat}'
        views.append(f'<figure class="view"><img src="img/{name}" width="{w}" height="{h}" alt="{esc(alt)}" loading="lazy">'
                     f'<figcaption><b>View {i}</b>, {pages}. {esc(beat)}</figcaption></figure>')
    v5n = 'v5-sheet.webp'
    webp(V5 / '20261205_V5-Report-Contact-Sheet.webp', img / v5n, 1240)
    newn = 'new-sheet.webp'
    pg = lambda n: Image.open(EXP / f'{D}Research-Brief-01-Page-{n:02d}-Proof-1632x2112.png').convert('RGB')
    tw, th = 120, round(2112 * 120 / 1632)
    sheet = Image.new('RGB', (10 * tw + 11 * 8, 2 * th + 3 * 8), (110, 110, 110))
    for k in range(20):
        sheet.paste(pg(k + 1).resize((tw, th), Image.LANCZOS), (8 + (k % 10) * (tw + 8), 8 + (k // 10) * (th + 8)))
    sheet.save(img / newn, 'WEBP', quality=90, method=6)
    pieces = []
    for f, head, alt in PIECES:
        src = EXP / (D + f)
        if not src.exists():
            faults.append(f'missing picture {src}')
            continue
        name = re.sub(r'[^a-z0-9]+', '-', f.lower().rsplit('.', 1)[0])[:60] + '.webp'
        wide = 1100 if 'Slides' in f or 'Standing' in f else 620
        w, h = webp(src, img / name, wide)
        pieces.append(f'<figure class="piece{" wide" if wide > 900 else ""}"><img src="img/{name}" width="{w}" height="{h}" alt="{esc(alt)}" loading="lazy">'
                      f'<figcaption><b>{esc(head)}</b>. {esc(alt)}</figcaption></figure>')

    F = facts
    figs = ''.join(f'<div class="fig"><span class="n">{esc(n)}</span><span class="w">{esc(w)}</span></div>' for n, w in F['figures'])
    li = lambda xs: '<ul>' + ''.join(f'<li>{esc(x)}</li>' for x in xs) + '</ul>'
    body = f'''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Chat 15 progress</title>
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter+Tight:wght@800&family=Inter:wght@400;600;700&display=swap" rel="stylesheet">
<style>
/* VOICE: a studio's progress sheet, plain and exact. IDEA: the booklet laid open on the table, view by view.
   PICTURE: each spread as printed. COLOUR and TYPE: the brand's Newsprint, Charcoal and one Pillar Red rule; Inter Tight and Inter.
   LAYOUT: one column of spreads at reading width, figures in a ruled row, lists under plain heads. */
:root{{color-scheme:light dark;--bg:light-dark(#DCD9D2,#121212);--ink:light-dark(#121212,#DCD9D2);--rule:light-dark(#5D636D,#8A8F98);--red:#E63946;--card:light-dark(#E6E3DD,#1C1C1C)}}
:root[data-theme=light]{{color-scheme:light}}:root[data-theme=dark]{{color-scheme:dark}}
*{{box-sizing:border-box;min-width:0}}
body{{margin:0;background:var(--bg);color:var(--ink);font:16px/1.55 Inter,system-ui,sans-serif;overflow-x:clip}}
.band{{padding:clamp(28px,4vw,64px) max(5vw,16px);max-width:1320px;margin:0 auto}}
h1{{font:800 clamp(32px,5vw,52px)/1.05 "Inter Tight",Inter,sans-serif;letter-spacing:-.025em;margin:0 0 16px;text-wrap:balance}}
h2{{font:800 28px/1.1 "Inter Tight",Inter,sans-serif;letter-spacing:-.02em;margin:0 0 12px;padding-top:20px;border-top:3px solid var(--ink)}}
.lead{{font-size:19px;max-width:62ch}}
.kick{{font:700 13px/1.3 Inter,sans-serif;letter-spacing:.06em;text-transform:uppercase;margin:0 0 12px}}
.kick:before{{content:"";display:inline-block;width:28px;height:4px;background:var(--red);vertical-align:middle;margin-right:10px}}
.figs{{display:grid;grid-template-columns:repeat(auto-fit,minmax(170px,1fr));gap:0;border-top:1px solid var(--rule);margin:28px 0 8px}}
.fig{{padding:14px 16px 16px 0;border-bottom:1px solid var(--rule)}}
.fig .n{{display:block;font:800 40px/1 "Inter Tight",sans-serif;letter-spacing:-.03em;font-variant-numeric:tabular-nums}}
.fig .w{{display:block;font-size:14px;margin-top:6px;max-width:26ch}}
figure{{margin:0 0 36px}}figure img{{display:block;width:100%;height:auto;background:#bbb;box-shadow:0 1px 0 rgba(0,0,0,.25),0 18px 40px -24px rgba(0,0,0,.45)}}
figcaption{{font-size:14px;margin-top:10px;max-width:70ch}}
.pieces{{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%,300px),1fr));gap:28px}}
.piece.wide{{grid-column:1/-1}}
.two{{display:grid;grid-template-columns:minmax(0,1fr);gap:24px}}
ul{{padding-left:20px;max-width:75ch}}li{{margin:6px 0}}
table{{border-collapse:collapse;width:100%;max-width:900px;font-size:15px}}th,td{{text-align:left;padding:8px 10px 8px 0;border-bottom:1px solid var(--rule);vertical-align:top}}
th{{font-weight:700}}td.n{{text-align:right;font-variant-numeric:tabular-nums;white-space:nowrap}}
.scroll{{overflow-x:auto}}
.note{{font-size:14px;max-width:75ch}}
</style></head><body>
<header class="band"><p class="kick">Oath &amp; Action, Edition 06 &middot; Phase 4 &middot; Chat 15</p>
<h1>The twenty-page report and the print pieces, as built</h1>
<p class="lead">{esc(F['lead'])}</p>
<div class="figs">{figs}</div>
<p class="note">{esc(F['as_of'])}</p></header>
<section class="band"><h2>The report as the booklet opens</h2>
<p class="note">Research brief 01, every person, place, figure and date in it invented and labeled. Each view shows the pages a reader holds open; the outside of the cover and the back stand alone.</p>
{''.join(views)}</section>
<section class="band"><h2>V5&rsquo;s twelve pages, and the twenty</h2>
<div class="two"><figure><img src="img/{v5n}" alt="V5&rsquo;s twelve report pages in two rows, for comparison." loading="lazy"><figcaption><b>V5</b>, twelve pages: one page built twelve times, one dark page, a gray box where a photograph would go.</figcaption></figure>
<figure><img src="img/{newn}" alt="The twenty pages of Research brief 01 in two rows of ten, for comparison with V5." loading="lazy"><figcaption><b>Edition 06</b>, twenty pages in three parts, four dark beats, the evidence at the center spread, a page for the meeting and the back pages.</figcaption></figure></div></section>
<section class="band"><h2>Chapter 25&rsquo;s pieces</h2><div class="pieces">{''.join(pieces)}</div></section>
<section class="band"><h2>Where the creative director&rsquo;s scores stand</h2>{li(F['scores'])}</section>
<section class="band"><h2>Checks</h2><h3>Run</h3>{li(F['tested'])}<h3>Not run</h3>{li(F['not_tested'])}</section>
<section class="band"><h2>Next, in chat 15b</h2>{li(F['next'])}<p class="note">{esc(F['foot'])}</p></section>
</body></html>
'''
    own = re.sub(r'<[^>]+>', ' ', body.split('<body>', 1)[1])
    for b in BANNED:
        if b in own:
            faults.append(f'banned form {b!r} in the page')
    if "'" in own:
        faults.append('a straight apostrophe in the page')
    if '?' in re.sub(r'“[^”]*”', '', own):
        faults.append('a question mark in the page’s own words')
    for m in re.finditer(r'<img [^>]*alt="([^"]*)"', body):
        if len(m.group(1)) < 12:
            faults.append('an image without real alt text')
    (out / '20261205_Chat-15-Progress.html').write_text(body, encoding='utf-8')
    return faults


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--facts', required=True)
    ap.add_argument('--out', default=str(ROOT / 'work/boards/phase-4/chat-15'))
    a = ap.parse_args()
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    faults = build(json.loads(Path(a.facts).read_text(encoding='utf-8')), out)
    for f in faults:
        print('FAULT', f)
    print('wrote', out / '20261205_Chat-15-Progress.html', 'with', len(list((out / 'img').iterdir())), 'pictures')
    sys.exit(1 if faults else 0)


if __name__ == '__main__':
    main()
