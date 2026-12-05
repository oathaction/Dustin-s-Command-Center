#!/usr/bin/env python3
"""Rule 25.9's preflight summary (chat 15, Engineer P; DD15-C4; DD15a-2.8 and DD15a-4.0's preflight lists).

Usage:
  python3 -I work/build/app-kit/color/preflight_summary.py [--write] [--exports FOLDER]

Reads, for each of chapter 25's printed pieces (A45 to A49) and the report (A44), its press file and its reading file from
the exports folder's manifest (the entries the kit wrote: "kind": "press" and "kind": "reading", or a slide deck's tagged
PDF), runs the press preflight (tools/press_pdf.py --check, no separations) and the reading report (tools/pdf_tags.py
without --write: it never changes the file) and veraPDF's PDF/UA-1 check, and writes
`work/build/app-kit/color/20261205_Preflight-Summary.json`:

  {"columns": [the editor's five columns of Rule 25.9: "Size and boxes", "Fonts", "Images", "Ink", "Reading file"],
   "rows": [[piece id, {size and boxes}, {fonts}, {images}, {ink}, {reading file}], ...]}

Each cell is data, never words: numbers, booleans and the files' own names, for chapter 25's generator to set in the
editor's words (phase4_ch25_words.py). A piece with no press file (the slides, which stay in sRGB) has null press cells.
"""
import argparse
import json
import os
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..', '..', '..'))
TOOLS = os.path.join(ROOT, 'work/build/app-kit/tools')
OUT = os.path.join(HERE, '20261205_Preflight-Summary.json')
COLUMNS = ['Size and boxes', 'Fonts', 'Images', 'Ink', 'Reading file']
PIECES = ['A45', 'A46', 'A47', 'A48', 'A49', 'A44']


def run_json(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True)
    try:
        return json.loads(r.stdout)
    except Exception:
        return {'error': (r.stderr or r.stdout)[-300:]}


def verapdf(path):
    r = subprocess.run(['/opt/verapdf/verapdf', '--flavour', 'ua1', '--format', 'text', path], capture_output=True, text=True)
    m = re.search(r'^(PASS|FAIL)\s', r.stdout, re.M)
    return m.group(1) == 'PASS' if m else None


def press_cells(path):
    # PR-7 (chat 15b): with the separations (tiffsep, overprint simulated), so the ink cell reads the largest total ink the
    # press prints, overprint included, and its page, not the largest single vector ink
    rep = run_json(['python3', '-I', os.path.join(TOOLS, 'press_pdf.py'), '--check', path])
    if 'error' in rep:
        return [{'error': rep['error']}] * 4
    pages = rep.get('pages') or []
    pt = lambda b: [round((b[2] - b[0]) / 72, 3), round((b[3] - b[1]) / 72, 3)] if b else None
    size = {'file': rep['file'], 'pages': len(pages), 'pdf_version': rep.get('pdf_version'),
            'trim_in': pt(pages[0]['TrimBox']) if pages else None, 'media_in': pt(pages[0]['MediaBox']) if pages else None,
            'bleed_in': round((pages[0]['TrimBox'][0] - pages[0]['MediaBox'][0]) / 72, 3) if pages else None,
            'trim_and_bleed_boxes_on_every_page': all('TrimBox' in p.get('boxes_in_file', []) and 'BleedBox' in p.get('boxes_in_file', []) for p in pages),
            'pdfx': (rep.get('info') or {}).get('/GTS_PDFXVersion'), 'output_intent': [o.get('OutputConditionIdentifier') for o in rep.get('output_intents', [])]}
    fonts = {'count': len(rep.get('fonts', [])), 'types': sorted({f['type'] for f in rep.get('fonts', [])}),
             'all_embedded': all(f['emb'] for f in rep.get('fonts', [])), 'type3': sum(1 for f in rep.get('fonts', []) if f['type'].startswith('Type 3')),
             'names': sorted({f['name'].split('+')[-1] for f in rep.get('fonts', [])})}
    imgs = rep.get('images', [])
    # a file with no images passes the line (nothing under 300 ppi), and says so in its own field (the editor's item 10)
    images = {'count': len(imgs), 'no_images': not imgs, 'min_ppi': min((i['ppi'] for i in imgs), default=None),
              'at_300_ppi_or_more': all(i['ppi'] >= 299.5 for i in imgs), 'passes': all(i['ppi'] >= 299.5 for i in imgs)}
    paints = rep.get('overprint_paints', {})
    # each ink by its token name and CMYK (no screen hex: a plate may not print a literal color)
    tok = lambda n: re.sub(r'\s*\(#[0-9A-Fa-f]{6}\)', '', n) if n else n
    # each ink once, by its token and its print value on the inks table (the file holds it within 0.1 point), with its total
    table = json.load(open(os.path.join(HERE, '20261205_Print-Inks.json'), encoding='utf8'))['inks']
    by_tok = {t: row['cmyk'] for row in table.values() for t in row['tokens']}
    seen, inks = set(), []
    for v in rep.get('vector_inks', []):
        name = tok(v['ink'])
        if not name or name in seen:
            continue
        seen.add(name)
        cm = [0, 0, 0, 100] if name.startswith('K100') else by_tok.get(name, v['cmyk'])
        inks.append({'ink': name, 'cmyk': cm, 'total': sum(cm), 'cmyk_in_file': v['cmyk']})
    tac_vec = max([x['total'] for x in inks] + [rep.get('vector_tac_max') or 0])
    ov = rep.get('tac_max_with_overprint') or {}
    tac = ov.get('percent', tac_vec)
    over = any(re.match(r'page \d+: total ink', f) for f in rep.get('faults', []))
    ink = {'inks': inks, 'count': len(inks), 'tac_max': tac, 'tac_max_page': ov.get('page'), 'tac_max_read': 'separations, 150 dpi, overprint simulated' if ov else 'vector inks',
           'tac_limit': 280, 'passes': not over and tac_vec <= 280 and not any('RGB' in f for f in rep.get('faults', [])),
           'tac_max_vector': tac_vec,
           'black_plate_overprinting': sum(n for k, n in paints.items() if k.startswith('black plate') and 'overprinting' in k),
           'black_plate_knocking_out': sum(n for k, n in paints.items() if k.startswith('black plate') and 'knocking out' in k),
           'rgb': sum(1 for f in rep.get('faults', []) if 'RGB' in f), 'color_spaces': rep.get('color_spaces'),
           'faults': rep.get('faults', [])}
    return [size, fonts, images, ink]


def reading_cell(path):
    rep = run_json(['python3', '-I', os.path.join(TOOLS, 'pdf_tags.py'), path])
    return {'file': os.path.basename(path), 'tagged': rep.get('marked'), 'title': rep.get('title'), 'lang': rep.get('lang'),
            'title_shown': rep.get('display_doc_title'), 'bookmarks': len(rep.get('bookmarks') or []),
            'headings': rep.get('headings'), 'figures_with_alt': rep.get('figures'), 'pages': rep.get('pages'),
            'verapdf_ua1': verapdf(path)}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--write', action='store_true')
    ap.add_argument('--exports', default=os.path.join(ROOT, 'work/build/exports/phase-4'))
    a = ap.parse_args()
    mans = sorted(f for f in os.listdir(a.exports) if f.endswith('_Phase-4-Exports-Manifest.json'))
    man = json.load(open(os.path.join(a.exports, mans[-1]), encoding='utf8'))
    rows = []
    for pid in PIECES:
        ents = [e for e in man['files'] if e.get('spec') == pid and e.get('format') == 'pdf']
        if not ents:
            continue
        press = next((e for e in ents if e.get('kind') == 'press' or 'Press' in e['file']), None)
        reading = next((e for e in ents if e.get('kind') == 'reading' or 'Reading' in e['file']), None) or next((e for e in ents if e.get('tagged')), None)
        cells = press_cells(os.path.join(a.exports, press['file'])) if press else [None, None, None, None]
        rcell = reading_cell(os.path.join(a.exports, reading['file'])) if reading else None
        rows.append([pid] + cells + [rcell])
    res = {'about': "Rule 25.9's preflight, one row a piece, each cell read from the files by tools/press_pdf.py --check, "
                    'tools/pdf_tags.py (report only) and veraPDF --flavour ua1. Data only: chapter 25\'s generator sets it '
                    "in the editor's words. Written by work/build/app-kit/color/preflight_summary.py --write.",
           'columns': COLUMNS, 'rows': rows}
    print(json.dumps(res, indent=1, ensure_ascii=False)[:3000])
    if a.write:
        json.dump(res, open(OUT, 'w', encoding='utf8'), indent=1, ensure_ascii=False)
        print('wrote', os.path.relpath(OUT, ROOT))


if __name__ == '__main__':
    main()
