# DV, Apply 2: compare the four chart plates (S10, S39, S76, S95) between two built pages, and every rule of chapter 14.
#   python3 -I apply2_dv_figdiff.py OLD.html NEW.html
# For each plate: its bytes and SHA-256 in both pages, "identical" or the words a reader sees or hears that left and
# arrived, and the drawing data the plate carries, unpacked (the kit packs each chart's rows and draw spec in a script
# inside its figure). Then every rule block of chapter 14, counted as the same or named as different.
# After apply1_dv_figdiff.py. It reads the two pages and writes nothing.
import sys, re, html, difflib, hashlib, base64, zlib

old, new = (open(p, encoding='utf-8').read() for p in sys.argv[1:3])
CHARTS = ['s10', 's39', 's76', 's95']

def plate(t, ch):
    """The whole plate: from the <figure> that holds id="fig-s-14-<ch>" to its own </figure>."""
    i = t.find('id="fig-s-14-%s"' % ch)
    if i < 0:
        return ''
    i = t.rfind('<figure', 0, i)
    depth = 0
    for m in re.finditer(r'<figure\b|</figure>', t[i:]):
        depth += 1 if m.group(0) != '</figure>' else -1
        if depth == 0:
            return t[i:i + m.end()]
    return ''

def words(seg):
    out = []
    for m in re.finditer(r'(?:alt|aria-label|title)="([^"]*)"', seg):
        out.append('[attr] ' + html.unescape(m.group(1)))
    body = re.sub(r'<script[^>]*>.*?</script>', '\n', seg, flags=re.S)
    body = re.sub(r'<style[^>]*>.*?</style>', '\n', body, flags=re.S)
    body = re.sub(r'</(p|li|th|td|caption|summary|figcaption|tr|h\d|div)>', '\n', body)
    body = html.unescape(re.sub(r'<[^>]+>', '', body))
    return out + [re.sub(r'\s+', ' ', l).strip() for l in body.split('\n') if l.strip()]

def packed(seg):
    """Each script the plate carries, unpacked where it is base64 of a deflate or gzip stream; else as it stands."""
    out = []
    for m in re.finditer(r'<script([^>]*)>(.*?)</script>', seg, flags=re.S):
        raw = m.group(2).strip()
        data = None
        try:
            b = base64.b64decode(raw, validate=True)
            for wb in (-15, 15, 31):
                try:
                    data = zlib.decompress(b, wb); break
                except zlib.error:
                    pass
        except Exception:
            pass
        out.append((m.group(1).strip(), data if data is not None else raw.encode('utf-8'), data is not None))
    return out

sha = lambda s: hashlib.sha256(s if isinstance(s, bytes) else s.encode('utf-8')).hexdigest()
bad = 0
for ch in CHARTS:
    a, b = plate(old, ch), plate(new, ch)
    if not a or not b:
        print('== %s: plate not found (%s)' % (ch.upper(), 'old' if not a else 'new')); bad += 1; continue
    print('== %s: plate %s; %d -> %d bytes (%+d); SHA-256 %s -> %s' % (ch.upper(), 'IDENTICAL, byte for byte' if a == b else 'differs',
          len(a.encode()), len(b.encode()), len(b.encode()) - len(a.encode()), sha(a)[:16], sha(b)[:16]))
    wa, wb = words(a), words(b)
    for l in difflib.unified_diff(wa, wb, lineterm='', n=0):
        if l.startswith(('---', '+++', '@@')):
            continue
        print('   ' + l[:520])
    pa, pb = packed(a), packed(b)
    for k, (x, y) in enumerate(zip(pa, pb)):
        same = x[1] == y[1]
        print('   drawing data %d (%s, %d -> %d bytes%s): %s' % (k + 1, x[0] or 'script', len(x[1]), len(y[1]), ' unpacked' if x[2] else ' as stored',
              'the same bytes' if same else 'differs'))
        if not same and x[2] and y[2]:
            ta, tb = x[1].decode('utf-8', 'replace'), y[1].decode('utf-8', 'replace')
            sm = difflib.SequenceMatcher(None, ta, tb, autojunk=False)
            for tag, i1, i2, j1, j2 in sm.get_opcodes():
                if tag != 'equal':
                    print('      %s: %r -> %r' % (tag, ta[max(0, i1 - 30):i2 + 30][:200], tb[max(0, j1 - 30):j2 + 30][:200]))
    if len(pa) != len(pb):
        print('   the plate carries %d script(s) in the old page and %d in the new' % (len(pa), len(pb)))

def rules(t):
    """Chapter 14's rule blocks, keyed by rule number: from one id="rule-14-N" to the next."""
    marks = [(m.start(), m.group(1)) for m in re.finditer(r'id="rule-(14-\d+)"', t)]
    out = {}
    for k, (pos, rid) in enumerate(marks):
        end = marks[k + 1][0] if k + 1 < len(marks) else t.find('id="rule-15-', pos)
        if end < 0:
            end = pos + 200000
        out.setdefault(rid, t[pos:end])
    return out

ra, rb = rules(old), rules(new)
diff = sorted((r for r in ra if r in rb and ra[r] != rb[r]), key=lambda r: int(r.split('-')[1]))
only = sorted(set(ra) ^ set(rb))
print('== chapter 14: %d rule blocks in the old page, %d in the new; %d the same bytes; different: %s%s' % (
      len(ra), len(rb), sum(1 for r in ra if r in rb and ra[r] == rb[r]), ', '.join('Rule ' + r.replace('-', '.') for r in diff) or 'none',
      ('; in one page alone: ' + ', '.join(only)) if only else ''))
sys.exit(1 if bad else 0)
