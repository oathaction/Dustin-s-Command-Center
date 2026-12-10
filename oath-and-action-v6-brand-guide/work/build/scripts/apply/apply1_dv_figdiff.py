# DV, Apply 1: compare the six chart plates between two built pages: the markup, and the words a reader sees or hears.
#   python3 -I dv_figdiff.py OLD.html NEW.html
import sys, re, html, difflib
old, new = (open(p, encoding='utf-8').read() for p in sys.argv[1:3])
def fig(t, ch):
    i = t.find('<figure class="plate plate--correct" id="fig-s-14-%s"' % ch)
    if i < 0: i = t.find('id="fig-s-14-%s"' % ch); i = t.rfind('<figure', 0, i)
    j = t.find('<figcaption class="plate-cap">', i); k = t.find('</figure>', j)
    return t[i:k + 9]
def words(seg):
    out = []
    for m in re.finditer(r'(?:alt|aria-label|title)="([^"]*)"', seg): out.append('[attr] ' + html.unescape(m.group(1)))
    body = re.sub(r'<script[^>]*>.*?</script>', '\n', seg, flags=re.S)
    body = re.sub(r'<style[^>]*>.*?</style>', '\n', body, flags=re.S)
    body = re.sub(r'</(p|li|th|td|caption|summary|figcaption|tr|h\d|div)>', '\n', body)
    body = html.unescape(re.sub(r'<[^>]+>', '', body))
    out += [re.sub(r'\s+', ' ', l).strip() for l in body.split('\n') if l.strip()]
    return out
for ch in ['s02', 's03', 's08', 's09', 's27', 's30']:
    a, b = fig(old, ch), fig(new, ch)
    wa, wb = words(a), words(b)
    print('== %s: markup %s (%d -> %d bytes, %+d); word lines %d -> %d' % (ch.upper(), 'identical' if a == b else 'differs', len(a.encode()), len(b.encode()), len(b.encode()) - len(a.encode()), len(wa), len(wb)))
    for l in difflib.unified_diff(wa, wb, lineterm='', n=0):
        if l.startswith(('---', '+++', '@@')): continue
        print('   ' + l[:420])
    # outside the kit's figure: the plate's own frame
    fa, fb = re.sub(r'<figure class="oac-fig".*?</figure>', '[KIT FIGURE]', a, flags=re.S), re.sub(r'<figure class="oac-fig".*?</figure>', '[KIT FIGURE]', b, flags=re.S)
    if fa != fb:
        print('   the plate frame around the kit figure differs:')
        for l in difflib.unified_diff(re.split(r'(?=<)', fa), re.split(r'(?=<)', fb), lineterm='', n=0):
            if l.startswith(('---', '+++', '@@')): continue
            print('      ' + l[:300])
