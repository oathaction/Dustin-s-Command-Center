"""Apply 3b (December 30, 2026; Engineer C): where the words of a printed PDF sit on the paper.

Usage (from the project folder):
    python3 -I work/build/scripts/apply/apply3b_print_word_boxes.py --pdf PRINT.pdf --bbox WORDS.html --out COUNTS.json

--bbox is the output of "pdftotext -q -bbox PRINT.pdf WORDS.html": every word of the PDF with its box, in points from
the paper's top left corner. If the file is not there, this script runs pdftotext to make it (about 46 MB for the
guide's 1,726 pages, so it belongs in scratch).

It counts, and writes to --out:
    the pages, the paper's size, and the pages that hold a word;
    the pages whose leftmost word starts within 1 pt of the paper's left edge;
    the pages where a word's box runs more than 0.5 pt past the paper's left or right edge, each with its page number,
    its side, how many words and the first of them.
It reads boxes and looks at nothing: a word whose box crosses the edge may be clipped or may only touch the edge.
"""
import argparse
import datetime
import hashlib
import html
import json
import pathlib
import re
import subprocess
import sys

sys.dont_write_bytecode = True
ROOT = pathlib.Path(__file__).resolve().parents[4]
LEFT_PT = 1.0     # "starts at the paper's left edge": the leftmost word's box begins under this many points from it
PAST_PT = 0.5     # "runs past an edge": a word's box ends or begins more than this many points outside the paper


def rel(p):
    p = pathlib.Path(p).resolve()
    try:
        return str(p.relative_to(ROOT))
    except ValueError:
        return f'{p} (scratch, outside the project)'


def read_boxes(bbox):
    pages = []
    for line in open(bbox, encoding='utf-8', errors='replace'):
        m = re.search(r'<page width="([\d.]+)" height="([\d.]+)"', line)
        if m:
            pages.append({'w': float(m.group(1)), 'h': float(m.group(2)), 'words': []})
            continue
        m = re.search(r'<word xMin="([-\d.]+)" yMin="[-\d.]+" xMax="([-\d.]+)" yMax="[-\d.]+">(.*?)</word>', line)
        if m and pages:
            pages[-1]['words'].append((float(m.group(1)), float(m.group(2)), html.unescape(m.group(3))))
    return pages


def main():
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('--pdf', required=True)
    ap.add_argument('--bbox', required=True)
    ap.add_argument('--out', required=True)
    a = ap.parse_args()
    pdf = pathlib.Path(a.pdf)
    if not pathlib.Path(a.bbox).exists():
        subprocess.run(['pdftotext', '-q', '-bbox', str(pdf), a.bbox], check=True)
    tool = subprocess.run(['pdftotext', '-v'], capture_output=True, text=True).stderr.splitlines()[0].strip()
    pages = read_boxes(a.bbox)
    if not pages:
        raise SystemExit(f'stopped: {a.bbox} holds no page')
    sizes = sorted({(p['w'], p['h']) for p in pages})
    have = [p for p in pages if p['words']]
    flush = [i + 1 for i, p in enumerate(pages) if p['words'] and min(x0 for x0, _, _ in p['words']) < LEFT_PT]
    past = []
    for i, p in enumerate(pages):
        for side, hit in (('left', [t for x0, _, t in p['words'] if x0 < -PAST_PT]), ('right', [t for _, x1, t in p['words'] if x1 > p['w'] + PAST_PT])):
            if hit:
                past.append({'page': i + 1, 'side': side, 'words': len(hit), 'first': hit[0][:60]})
    by_side = lambda s: {'pages': sum(1 for x in past if x['side'] == s), 'words': sum(x['words'] for x in past if x['side'] == s)}
    raw = pdf.read_bytes()
    out = {
        'about': 'Where the words of the print’s PDF sit on the paper, counted from pdftotext’s word boxes by '
                 'work/build/scripts/apply/apply3b_print_word_boxes.py (Engineer C, Apply 3b). It reads boxes and looks at nothing: a word '
                 'whose box crosses an edge may be clipped or may only touch the edge. Nobody looked at each page it lists.',
        'made': datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),
        'pdf': {'path': rel(pdf), 'bytes': len(raw), 'sha256': hashlib.sha256(raw).hexdigest()},
        'tool': f'{tool}, -bbox',
        'pages': len(pages),
        'paper_pt': [{'width': w, 'height': h} for w, h in sizes],
        'words': sum(len(p['words']) for p in pages),
        'pages_with_words': len(have),
        'first_word_at_the_left_edge': {'means': f'the page’s leftmost word box starts under {LEFT_PT} pt from the paper’s left edge', 'pages': len(flush)},
        'word_past_an_edge': {'means': f'a word box begins or ends more than {PAST_PT} pt outside the paper',
                              'pages': len({x['page'] for x in past}), 'words': sum(x['words'] for x in past),
                              'left': by_side('left'), 'right': by_side('right'), 'list': past},
    }
    pathlib.Path(a.out).write_text(json.dumps(out, indent=1, ensure_ascii=False) + '\n', encoding='utf-8')
    e = out['word_past_an_edge']
    print(f'wrote {a.out}: {out["pages"]:,} pages, {out["pages_with_words"]:,} with words, {len(flush):,} start at the left edge, '
          f'{e["pages"]} hold a word past an edge ({e["right"]["pages"]} right, {e["left"]["pages"]} left)')


if __name__ == '__main__':
    main()
