"""For every unpacked file: which October 2023 days it names, with counts (no content printed).
For an xlsx: the same for each xml part."""
import os, re, sys, zipfile, collections
root = sys.argv[1]
P = re.compile(rb'2023-?10-?([0-3][0-9])(?![0-9])')
def days(data):
    c = collections.Counter(m.decode() for m in P.findall(data))
    return ' '.join('%s:%d' % (k, c[k]) for k in sorted(c)) or '-'
for d, _, fs in sorted(os.walk(root)):
    if '/scripts' in d: continue
    for f in sorted(fs):
        p = os.path.join(d, f); rel = os.path.relpath(p, root); low = f.lower()
        if low.endswith(('.png', '.zip', '.pdf')): continue
        if low.endswith('.xlsx'):
            z = zipfile.ZipFile(p)
            for n in z.namelist():
                print(rel, '::', n, len(z.read(n)), 'bytes |', days(z.read(n)))
            continue
        if low.endswith('.py'): 
            x = days(open(p,'rb').read())
            if x != '-': print(rel, '|', x)
            continue
        print(rel, '|', days(open(p, 'rb').read()))
