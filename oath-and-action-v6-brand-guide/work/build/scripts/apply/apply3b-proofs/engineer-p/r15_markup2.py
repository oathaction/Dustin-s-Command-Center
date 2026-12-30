"""EP: R15's markup and reference rows (Spec 17b's form) on HTML files (exports, plates as JSON, working pages).
  python3 -I r15_markup2.py FILE...   per file: spans, faults; then totals. Exit 1 on a fault.
A span of B26: <span style="letter-spacing:{0 or an em value}">one letter</span>, no other attribute."""
import re, sys, json
SP = re.compile(r'<span([^>]*)>([^<]*)</span>')
OK = re.compile(r'^ style="letter-spacing:(?:0|-?0\.\d{1,4}em)"$')
tot = 0; bad = 0; byts = 0; rs = 0; caps = 0
for f in sys.argv[1:]:
    s = open(f, encoding='utf8', errors='replace').read()
    if f.endswith('.json'):
        def strs(v):
            if isinstance(v, str): yield v
            elif isinstance(v, dict):
                for z in v.values(): yield from strs(z)
            elif isinstance(v, list):
                for z in v: yield from strs(z)
        s = '\n'.join(strs(json.loads(s)))
    n = 0; faults = []
    for m in SP.finditer(s):
        a, t = m.group(1), m.group(2)
        if not re.match(r'^ style="letter-spacing:[^";]*"$', a) or 'class' in a: continue
        n += 1; byts += len(m.group(0).encode()) - len(t.encode())
        if not OK.match(a): faults.append(f'attributes: {a!r}')
        if not (len(t) == 1 and t.isalpha()): faults.append(f'text: {t!r}')
        if t == 'r': rs += 1
        else: caps += 1
        nxt = s[m.end():m.end() + 1]
        if t == 'r' and not (nxt.isalpha() or s[m.end():m.end() + 6] == '<span '): faults.append(f'an r span with no letter after it: {s[m.start()-12:m.end()+6]!r}')
    refs = re.findall(r'&[#\w]{0,12}<', s)
    if refs: faults.append(f'broken references: {refs[:3]}')
    tot += n; bad += len(faults)
    if n or faults: print(f'{n:4d} spans  {len(faults)} faults  {f.split("/")[-1]}' + (''.join('\n      ' + x for x in faults[:6])))
print(f'total: {tot} spans ({rs} on an r, {caps} on the letter before one), {byts} bytes of markup, {bad} faults, {len(sys.argv) - 1} files')
sys.exit(1 if bad else 0)
