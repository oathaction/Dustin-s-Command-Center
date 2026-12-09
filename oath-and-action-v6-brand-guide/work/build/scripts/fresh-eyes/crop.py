"""Cut a region from a pack picture so a reviewer can look closely without a browser (fresh-eyes review, DR-458).

  python3 -I crop.py <picture> <x> <y> <w> <h> [--nearest N | --scale F] [--out FILE]
  python3 -I crop.py <picture> --size                     print the picture's pixel size
x, y, w, h are pixels of the picture as stored. --nearest N enlarges the crop N times with hard pixels, to see how a mark
sits on the pixel grid. --scale F resizes smoothly. The result is written to --out (default: beside your notes, in the
current folder, named after the picture and the box) and must not pass 1,568 px on a side, or it is refused.
"""
import sys
from pathlib import Path
from PIL import Image

Image.MAX_IMAGE_PIXELS = None
a = sys.argv[1:]
if len(a) < 2:
    sys.exit(__doc__)
im = Image.open(a[0]).convert('RGB')
if a[1] == '--size':
    print(im.size[0], im.size[1])
    sys.exit(0)
x, y, w, h = (int(float(v)) for v in a[1:5])
rest = a[5:]
out = None
im = im.crop((x, y, min(im.width, x + w), min(im.height, y + h)))
if '--nearest' in rest:
    n = int(rest[rest.index('--nearest') + 1])
    im = im.resize((im.width * n, im.height * n), Image.NEAREST)
if '--scale' in rest:
    f = float(rest[rest.index('--scale') + 1])
    im = im.resize((max(1, round(im.width * f)), max(1, round(im.height * f))), Image.LANCZOS)
if '--out' in rest:
    out = rest[rest.index('--out') + 1]
if max(im.size) > 1568:
    sys.exit(f'refused: the result is {im.size[0]} by {im.size[1]} px; keep each side at 1,568 px or less (smaller box, or --scale)')
out = out or f'{Path(a[0]).stem}_{x}-{y}-{w}-{h}.png'
im.save(out)
print(out, im.size[0], im.size[1])
