"""Apply 3b (December 30, 2026; Engineer C): does a print of the guide's page hold the words of its disclosures?

Usage (from the project folder):
    python3 -I work/build/scripts/apply/apply3b_print_details.py --page PAGE.html --pdf PRINT.pdf --bbox WORDS.html --out RESULT.json

--bbox is the output of "pdftotext -q -bbox PRINT.pdf WORDS.html" (this script runs pdftotext if the file is not there).

Why: the print script counts closed <details> under print styles before the print begins, and the guide's shell opens
every closed one when a print starts (guide-shell.js, beforeprint; Rule 18.8). So the count says nothing about the paper.
This reads the page's markup and the PDF's own text, with no browser.

Method: for each <details> of the page, take its body's words (its summary left out) in runs of five, every third word.
A run counts only when it is 18 letters or longer and stands once in the page's whole text, so it can come from
nowhere else. Up to twelve such runs are tried, and the disclosure's words "are in the print" when at least one is in
the PDF's text (spaces and case put aside). A disclosure with no such run cannot be told and is counted apart.
A disclosure whose body is a set of [data-oa-page] panels (the report reader's text box, which shows one page at a
time) is also read panel by panel, with every run of five words whether or not it stands elsewhere, so the result says
which panels printed whole.
Each row also says whether the summary's words stand in the PDF's text with the body's first four words straight after
them, which they do only when the body printed under its summary.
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
RUN, STEP, MIN_LETTERS, TRIES = 5, 3, 18, 12


def rel(p):
    p = pathlib.Path(p).resolve()
    try:
        return str(p.relative_to(ROOT))
    except ValueError:
        return f'{p} (scratch, outside the project)'


def squeeze(t):
    return re.sub(r'[\s\u00a0\u00ad\u200b]+', '', t).lower()


def text(x):
    return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', x))).strip()


def pdf_words(bbox):
    pages, words = 0, []
    for line in open(bbox, encoding='utf-8', errors='replace'):
        if '<page ' in line:
            pages += 1
            continue
        m = re.search(r'<word [^>]*>(.*?)</word>', line)
        if m:
            words.append(html.unescape(m.group(1)))
    return pages, words


def main():
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    for k in ('page', 'pdf', 'bbox', 'out'):
        ap.add_argument('--' + k, required=True)
    a = ap.parse_args()
    if not pathlib.Path(a.bbox).exists():
        subprocess.run(['pdftotext', '-q', '-bbox', a.pdf, a.bbox], check=True)
    tool = subprocess.run(['pdftotext', '-v'], capture_output=True, text=True).stderr.splitlines()[0].strip()
    raw = pathlib.Path(a.page).read_bytes()
    page = raw.decode('utf-8')
    pages, words = pdf_words(a.bbox)
    printed = squeeze(''.join(words))
    body = re.sub(r'<(style|script|template)\b.*?</\1>', ' ', page, flags=re.S | re.I)
    whole = squeeze(text(body))
    rows, stack = [], []
    for m in re.finditer(r'<details\b[^>]*>|</details>', body):
        if not m.group(0).startswith('</'):
            stack.append(m)
            continue
        if not stack:
            raise SystemExit('stopped: a </details> with no <details> before it')
        o = stack.pop()
        inner = body[o.end():m.start()]
        s = inner.find('</summary>')
        rest = inner[s + 10:] if s >= 0 else inner
        ws = text(rest).split(' ')
        tried = found = 0
        for i in range(0, max(0, len(ws) - RUN), STEP):
            run = squeeze(''.join(ws[i:i + RUN]))
            if len(run) < MIN_LETTERS or whole.count(run) != 1:
                continue
            tried += 1
            found += run in printed
            if tried >= TRIES:
                break
        row = {'at': o.start(), 'class': (re.search(r'class="([^"]*)"', o.group(0)) or [None, ''])[1], 'open_in_markup': bool(re.search(r'\sopen\b', o.group(0))),
               'summary': text(inner[:s]) if s >= 0 else '', 'words': len([x for x in ws if x]), 'runs_tried': tried, 'runs_in_print': found}
        # the summary's words with the body's first four straight after them: in the print's text only if the body printed under it
        row['body_follows_summary_in_print'] = bool(s >= 0 and len(ws) >= 4 and squeeze(row['summary'] + ''.join(ws[:4])) in printed)
        parts = re.split(r'<div\b[^>]*\bdata-oa-page="(\d+)"[^>]*>', rest)
        if len(parts) > 2:
            row['panels'] = []
            for k in range(1, len(parts), 2):
                pw = text(parts[k + 1]).split(' ')
                runs = [r for r in (squeeze(''.join(pw[i:i + RUN])) for i in range(0, max(1, len(pw) - RUN), STEP)) if len(r) >= MIN_LETTERS]
                row['panels'].append({'page': int(parts[k]), 'runs': len(runs), 'runs_in_print': sum(r in printed for r in runs)})
        rows.append(row)
    if stack:
        raise SystemExit('stopped: a <details> that never closes')
    rows.sort(key=lambda r: r.pop('at'))
    told = [r for r in rows if r['runs_tried']]
    there = [r for r in told if r['runs_in_print']]
    praw = pathlib.Path(a.pdf).read_bytes()
    out = {
        'about': 'Whether the print’s PDF holds the words of each disclosure of the page, read from the page’s markup and the PDF’s own text by '
                 'work/build/scripts/apply/apply3b_print_details.py (Engineer C, Apply 3b). No browser ran. The script’s header gives the method.',
        'made': datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),
        'page': {'path': rel(a.page), 'bytes': len(raw), 'sha256': hashlib.sha256(raw).hexdigest(), 'at_page_rules': len(re.findall(r'@page\b', page))},
        'pdf': {'path': rel(a.pdf), 'bytes': len(praw), 'sha256': hashlib.sha256(praw).hexdigest(), 'pages': pages, 'words': len(words)},
        'tool': f'{tool}, -bbox',
        'method': {'run_of_words': RUN, 'every': STEP, 'least_letters': MIN_LETTERS, 'most_runs_tried': TRIES},
        'disclosures': len(rows),
        'open_in_the_markup': sum(r['open_in_markup'] for r in rows),
        'with_words_found_nowhere_else': len(told),
        'of_those_in_the_print': len(there),
        'of_those_not_in_the_print': [r['summary'] for r in told if not r['runs_in_print']],
        'cannot_tell': len(rows) - len(told),
        'rows': rows,
    }
    pathlib.Path(a.out).write_text(json.dumps(out, indent=1, ensure_ascii=False) + '\n', encoding='utf-8')
    print(f'wrote {a.out}: {len(rows)} disclosures, {len(told)} with words found nowhere else, {len(there)} of those in the print, '
          f'not in the print: {out["of_those_not_in_the_print"]}, cannot tell: {out["cannot_tell"]}')


if __name__ == '__main__':
    main()
