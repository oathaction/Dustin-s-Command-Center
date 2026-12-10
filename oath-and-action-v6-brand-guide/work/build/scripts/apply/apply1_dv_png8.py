# DV, Apply 1: store a capture as an 8-bit palette PNG where no pixel moves by more than 3 levels of 255; else leave it.
#   python3 -I dv_png8.py <keep-originals folder> <png> [...]
import sys, os, shutil
from PIL import Image
import numpy as np
keep = sys.argv[1]; tot0 = tot1 = 0
for f in sys.argv[2:]:
    im = Image.open(f)
    if im.mode == 'P': print('already 8-bit', os.path.basename(f)); continue
    rgb = im.convert('RGB'); n0 = os.path.getsize(f)
    shutil.copy2(f, os.path.join(keep, os.path.basename(f)))
    q = rgb.quantize(colors=256, method=Image.Quantize.MAXCOVERAGE, dither=Image.Dither.NONE)
    err = int(np.abs(np.asarray(q.convert('RGB')).astype(int) - np.asarray(rgb).astype(int)).max())
    if err > 3: print('left as captured (largest move %d levels)' % err, os.path.basename(f)); tot0 += n0; tot1 += n0; continue
    q.save(f, optimize=True); n1 = os.path.getsize(f); tot0 += n0; tot1 += n1
    print('%s: %d -> %d bytes, largest move %d of 255 levels' % (os.path.basename(f), n0, n1, err))
print('total %d -> %d bytes' % (tot0, tot1))
