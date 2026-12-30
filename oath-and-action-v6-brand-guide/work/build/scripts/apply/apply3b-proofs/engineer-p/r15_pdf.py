"""EP: R15's rows for a tagged reading PDF.
  python3 -I r15_pdf.py TOOLS_DIR NEW.pdf [OLD.pdf]
Tags: every /H, /H1 to /H6 or /P that holds a structure kid: its /ActualText, and its pieces as the file maps them.
Copy and search: the words of NEW and OLD by pdftotext and by pypdf; words that are in one and not in the other."""
import sys, re, subprocess, collections
sys.path.insert(0, sys.argv[1]); sys.dont_write_bytecode = True
import pdf_tags as T
from pypdf import PdfReader
G = lambda x: x.get_object() if hasattr(x, 'get_object') else x
new = sys.argv[2]; old = sys.argv[3] if len(sys.argv) > 3 else None
r = PdfReader(new)
tx = {}
for p in r.pages:
    ref = p.indirect_reference
    tx[ref.idnum] = T._mcid_texts(p)
def kids(el):
    k = G(el.get('/K'))
    return [G(i) for i in (k if isinstance(k, list) else [k])] if k is not None else []
def text(el, pg):
    out = []
    for it in kids(el):
        if isinstance(it, int): out.append(tx.get(pg, {}).get(int(it), ''))
        elif isinstance(it, dict):
            p2 = it.get('/Pg'); p2 = p2.idnum if hasattr(p2, 'idnum') else pg
            if '/S' in it: out.append('[' + ''.join(text(it, p2)) + ']')
            elif '/MCID' in it: out.append(tx.get(p2, {}).get(int(it['/MCID']), ''))
    return out
rows = []; bad = 0; spans_with = 0
def visit(el, pg, d=0):
    global bad, spans_with
    if not isinstance(el, dict) or d > 80: return
    p = el.get('/Pg'); pg = p.idnum if hasattr(p, 'idnum') else pg
    s = str(el.get('/S') or '')
    sk = [k for k in kids(el) if isinstance(k, dict) and '/S' in k]
    if re.fullmatch(r'/H[1-6]?|/P', s) and sk:
        pieces = text(el, pg); raw = ''.join(pieces)
        if re.search(r'\[(?:[rFTWY\u00dd]|\u2019)\]', raw):
            act = el.get('/ActualText')
            for k in sk:
                if any(a in k for a in ('/ActualText', '/Alt', '/Lang')): spans_with += 1
            rows.append((s, None if act is None else str(act), raw))
            if act is None: bad += 1
    for k in sk: visit(k, pg, d + 1)
st = G(r.trailer['/Root']['/StructTreeRoot'])
for k in kids(st): visit(k, None)
for s, act, raw in rows:
    print(f"{s:4s} {'ActualText: ' + repr(act) if act is not None else 'NO ActualText':s}\n       pieces: {raw[:200]}")
print(f"tags: {len(rows)} headings and paragraphs hold a kerning span; {bad} without /ActualText; {spans_with} span elements carry /ActualText, /Alt or /Lang")
def words(f, how):
    if how == 'pdftotext': t = subprocess.run(['pdftotext', f, '-'], capture_output=True, text=True).stdout
    else: t = ' '.join((pg.extract_text() or '') for pg in PdfReader(f).pages)
    return collections.Counter(re.findall(r"[^\W\d_]+(?:[\u2019'][^\W\d_]+)*", t.replace('\u00ad', '')))
if old:
    for how in ('pdftotext', 'pypdf'):
        a, b = words(old, how), words(new, how)
        gone = {w: a[w] - b[w] for w in a if a[w] > b[w]}; came = {w: b[w] - a[w] for w in b if b[w] > a[w]}
        print(f"{how}: {sum(a.values())} words before, {sum(b.values())} after; left: {dict(list(gone.items())[:20])}; arrived: {dict(list(came.items())[:20])}")
