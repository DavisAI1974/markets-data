"""Cut a tall picture into parts of a given height for reading (my own copies, outside git). Also says how two pictures differ. python3 -I."""
import sys
from PIL import Image, ImageChops
if sys.argv[1] == 'diff':
    a, b = Image.open(sys.argv[2]).convert('RGB'), Image.open(sys.argv[3]).convert('RGB')
    print('sizes', a.size, b.size, '| box of the pixels that differ', ImageChops.difference(a, b).getbbox() if a.size == b.size else 'sizes differ')
else:
    h = int(sys.argv[1]); out = sys.argv[2]
    for p in sys.argv[3:]:
        im = Image.open(p); n = 0
        for y in range(0, im.size[1], h):
            n += 1; im.crop((0, y, im.size[0], min(y + h, im.size[1]))).save('%s/%s_part%d.png' % (out, p.split('/')[-1][:-4], n))
        print(p.split('/')[-1], 'parts', n)
