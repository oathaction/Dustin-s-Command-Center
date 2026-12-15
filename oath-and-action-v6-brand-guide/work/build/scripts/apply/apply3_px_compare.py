import sys
from PIL import Image, ImageChops
D = '/tmp/claude-0/s/631483370166/scratchpad/a3/PX/out/'
pairs = [('start-base', 'after-base'), ('start-base', 'start-base2'), ('start-base', 'start-spacer'), ('start-spacer', 'after-base'),
         ('start-hidden', 'after-hidden'), ('start-hidden-nonudge', 'after-hidden-nonudge'), ('start-base', 'start-hidden'), ('after-base', 'after-hidden')]
for a, b in pairs:
    try:
        A = Image.open(D + a + '.png').convert('RGBA'); B = Image.open(D + b + '.png').convert('RGBA')
    except Exception as e:
        print(a, b, e); continue
    if A.size != B.size:
        w, h = min(A.size[0], B.size[0]), min(A.size[1], B.size[1]); note = f' sizes {A.size} {B.size}, cropped'
        A = A.crop((0, 0, w, h)); B = B.crop((0, 0, w, h))
    else: note = ''
    px = 0; xs = []; ys = []
    a_ = A.load(); b_ = B.load()
    for y in range(A.size[1]):
        for x in range(A.size[0]):
            if a_[x, y] != b_[x, y]:
                px += 1; xs.append(x); ys.append(y)
    box = f' x {min(xs)}-{max(xs)} y {min(ys)}-{max(ys)}' if px else ''
    print(f'{a:22s} vs {b:22s}: {px} px{box}{note}')
