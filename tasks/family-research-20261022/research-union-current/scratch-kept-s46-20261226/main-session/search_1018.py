"""Search every unpacked file for trade day 2023-10-18 WITHOUT printing any content.
Prints, per file, only the count of hits per pattern. Text, csv, md, py, txt: bytes search.
xlsx: every xml part inside. pdf: pdftotext output. png: file name only (cannot be searched)."""
import os, re, sys, zipfile, subprocess
root = sys.argv[1]
STR = [rb'2023-10-18', rb'20231018', rb'2023/10/18', rb'10/18/2023', rb'10/18/23', rb'(?<![0-9])10-18(?![0-9])', rb'(?<![0-9])1018(?![0-9])',
       rb'(?i)oct(ober)?\.? ?18', rb'(?i)18 ?oct', rb'2023-10-17[ T](1[89]|2[0-3]):', rb'(?i)wednesday', rb'(?i)test day', rb'(?i)unseen']
NUM = re.compile(rb'(?<![0-9.])(1697[0-9]{6}(?:[0-9]{3}){0,3})(?![0-9])')
LIM = 1697576400  # 17:00 ET of 2023-10-17, in seconds since 1970: anything after it is not trade day 2023-10-17
SER = re.compile(rb'<v>(4521[6-8](?:\.[0-9]+)?)</v>')
def scan(name, data):
    hits = {}
    for p in STR:
        n = len(re.findall(p, data))
        if n: hits[p.decode()] = n
    late = 0; latest = 0
    for m in NUM.findall(data):
        v = int(m); 
        while v >= 10**10: v //= 1000
        if v > LIM: late += 1
        latest = max(latest, v)
    if late: hits['epoch after 17:00 ET 2023-10-17'] = late
    ser = [float(x) for x in SER.findall(data)]
    ser = [x for x in ser if x >= 45216.75]
    if ser: hits['excel serial 45216.75..45218'] = len(ser)
    print(('HIT  ' if hits else 'clean') , name, hits if hits else '', ('latest_epoch_s=%d' % latest) if latest else '')
for d, _, fs in sorted(os.walk(root)):
    if '/scripts' in d: continue
    for f in sorted(fs):
        p = os.path.join(d, f); rel = os.path.relpath(p, root); low = f.lower()
        if '1018' in f or '10-18' in f: print('HIT  NAME', rel)
        if low.endswith('.png'): print('image (name only)', rel); continue
        if low.endswith('.zip'): print('zip (unpacked apart)', rel); continue
        if low.endswith('.xlsx'):
            z = zipfile.ZipFile(p)
            data = b'\n'.join(z.read(n) for n in z.namelist())
            scan(rel + ' [all xml parts: %d]' % len(z.namelist()), data); continue
        if low.endswith('.pdf'):
            t = subprocess.run(['pdftotext', '-layout', p, '-'], capture_output=True).stdout
            i = subprocess.run(['pdfinfo', p], capture_output=True).stdout.decode()
            pages = re.search(r'Pages:\s+(\d+)', i)
            scan(rel + ' [pdf text %d bytes, pages %s]' % (len(t), pages.group(1) if pages else '?'), t); continue
        scan(rel, open(p, 'rb').read())
