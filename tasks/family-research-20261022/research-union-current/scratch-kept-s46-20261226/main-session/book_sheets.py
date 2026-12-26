"""Lay the pages of a picture book side by side, N across and M down, so every page is looked at (my own copies, outside git).
Pages are taken as the images stored in the PDF (pdfimages), not drawn again. python3 -I book.pdf outdir prefix across down width."""
import sys, subprocess, glob, os, tempfile
from PIL import Image
pdf, out, pre, ac, dn, w = sys.argv[1], sys.argv[2], sys.argv[3], int(sys.argv[4]), int(sys.argv[5]), int(sys.argv[6])
tmp = tempfile.mkdtemp(dir=out)
subprocess.run(['pdfimages', '-png', pdf, os.path.join(tmp, 'p')], check=True)
pages = sorted(glob.glob(os.path.join(tmp, 'p-*.png'))); per = ac * dn; n = 0
for a in range(0, len(pages), per):
    ims = [Image.open(p).convert('RGB') for p in pages[a:a + per]]; h = int(w * ims[0].size[1] / ims[0].size[0])
    sheet = Image.new('RGB', (w * ac, h * (-(-len(ims) // ac))), 'white')
    for i, im in enumerate(ims): sheet.paste(im.resize((w, h), Image.LANCZOS), ((i % ac) * w, (i // ac) * h))
    n += 1; sheet.save(os.path.join(out, '%s_sheet%02d_pages%03d-%03d.png' % (pre, n, a + 1, a + len(ims))))
for p in pages: os.remove(p)
os.rmdir(tmp); print(pdf.split('/')[-1], 'pages', len(pages), 'sheets', n, 'page image size', ims[0].size)
