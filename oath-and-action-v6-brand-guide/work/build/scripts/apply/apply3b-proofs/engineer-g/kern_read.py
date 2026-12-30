# The font's own kerning round r at weight 800, read from the file's GPOS table (EG, stage 3 step 2). No browser.
import sys, json
from fontTools.ttLib import TTFont
from fontTools.varLib import instancer
f = TTFont(sys.argv[1])
upm = f['head'].unitsPerEm
if 'fvar' in f:
    f = instancer.instantiateVariableFont(f, {'wght': 800})
cmap = f.getBestCmap(); rev = {}
for cp, g in cmap.items(): rev.setdefault(g, []).append(cp)
gpos = f['GPOS'].table
kern_lookups = set()
for fr in gpos.FeatureList.FeatureRecord:
    if fr.FeatureTag == 'kern': kern_lookups |= set(fr.Feature.LookupListIndex)
def pairs_for(left=None, right=None):
    """kerning in font units for (left glyph, any) or (any, right glyph): first matching subtable per lookup wins"""
    out = {}
    for li in sorted(kern_lookups):
        lk = gpos.LookupList.Lookup[li]
        got = {}
        for st in lk.SubTable:
            if st.LookupType == 9: st = st.ExtSubTable
            if st.LookupType != 2: continue
            cov = st.Coverage.glyphs
            if st.Format == 1:
                for i, g in enumerate(cov):
                    for pv in st.PairSet[i].PairValueRecord:
                        v = (pv.Value1.XAdvance or 0) if pv.Value1 else 0
                        if (left and g == left) or (right and pv.SecondGlyph == right):
                            key = pv.SecondGlyph if left else g
                            got.setdefault(key, v)
            else:
                c1 = st.ClassDef1.classDefs; c2 = st.ClassDef2.classDefs
                if left:
                    if left not in cov: continue
                    r1 = st.Class1Record[c1.get(left, 0)]
                    for g2 in f.getGlyphOrder():
                        v = r1.Class2Record[c2.get(g2, 0)].Value1
                        v = (v.XAdvance or 0) if v else 0
                        got.setdefault(g2, v)
                else:
                    k2 = c2.get(right, 0)
                    for g in cov:
                        v = st.Class1Record[c1.get(g, 0)].Class2Record[k2].Value1
                        v = (v.XAdvance or 0) if v else 0
                        got.setdefault(g, v)
        for k, v in got.items(): out[k] = out.get(k, 0) + v
    return out
r = cmap[ord('r')]
after = {g: v for g, v in pairs_for(left=r).items() if v}
before = {g: v for g, v in pairs_for(right=r).items() if v}
ch = lambda g: ''.join(chr(c) for c in rev.get(g, [])) or g
import unicodedata
is_letter = lambda g: any(unicodedata.category(chr(c)).startswith('L') for c in rev.get(g, []))
print('upm', upm, 'kern lookups', sorted(kern_lookups))
A = sorted(((ch(g), v) for g, v in after.items() if g in rev), key=lambda x: x[1])
B = sorted(((ch(g), v) for g, v in before.items() if g in rev), key=lambda x: x[1])
print('r then X, letters:', [(c, v, round(v / upm, 4)) for c, v in A if any(unicodedata.category(x).startswith('L') for x in c)])
print('r then X, others:', [(c, v, round(v / upm, 4)) for c, v in A if not any(unicodedata.category(x).startswith('L') for x in c)])
print('X then r, all:', [(c, v, round(v / upm, 4)) for c, v in B])
json.dump({'upm': upm, 'after_r': {c: v for c, v in A}, 'before_r': {c: v for c, v in B}}, open(sys.argv[2], 'w'), ensure_ascii=False, indent=1)
