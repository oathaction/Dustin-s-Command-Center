"""Gate 4, B4 (ED16-S1): count the places a pixel or point size is written with a comma, read only.

Run from oath-and-action-v6-brand-guide/:  python3 -I work/build/scripts/phase-4/number_form_count.py [--list]

Reads every string in the built chapter files (work/build/guide/chapters/*.json), the front matter
(work/build/guide/front/*.json) and the specimen manifests' alts and captions (work/build/guide/specimens/manifest-*.json).
A size is a comma figure followed by px or pt, alone or in a run joined by "by", "x", "×", "to" or "and"
("1,080 by 1,350 px" counts both figures, though only the last carries the unit). Chat 16b's count: about 147 places,
130 in chapters 06, 09, 12, 16, 22, 23 (102) and 25, and 17 in five manifests. It writes nothing. Chat 17 makes the
change through each chapter's generator (Gate 4, G4-09), never in these built files, and lists first any size drawn
inside a kit frame or an export, which waits for Dustin's word.
"""
import glob
import json
import re
import sys

SIZE = re.compile(r'\b(\d,\d{3})(?=(?:\s*(?:by|x|×|to|and)\s*\d,?\d{3})*\s*(?:px|pt)\b)')
PAIR = re.compile(r'\b\d,\d{3}\s*(?:by|x|×)\s*\d,?\d{3}\b')


def strings(o, out):
    if isinstance(o, str):
        out.append(o)
    elif isinstance(o, dict):
        for v in o.values():
            strings(v, out)
    elif isinstance(o, list):
        for v in o:
            strings(v, out)
    return out


def places(text):
    found = {m.start(1) for m in SIZE.finditer(text)}
    for m in PAIR.finditer(text):
        found |= {m.start() + mm.start() for mm in re.finditer(r'\d,\d{3}', m.group(0))}
    return sorted(found)


def main():
    files = (sorted(glob.glob('work/build/guide/chapters/*.json')) + sorted(glob.glob('work/build/guide/front/*.json'))
             + sorted(glob.glob('work/build/guide/specimens/manifest-*.json')))
    total = 0
    for f in files:
        with open(f, encoding='utf-8') as fh:
            text = '\n'.join(strings(json.load(fh), []))
        p = places(text)
        if not p:
            continue
        total += len(p)
        print(f'{len(p):4}  {f}')
        if '--list' in sys.argv:
            for i in p:
                print('      ', text[max(0, i - 30):i + 30].replace('\n', ' '))
    print(f'{total} places')


if __name__ == '__main__':
    main()
