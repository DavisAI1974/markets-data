import subprocess,hashlib,json,re
E={'GIT_OPTIONAL_LOCKS':'0','PATH':'/usr/bin:/bin'}
def g(d,*a): return subprocess.run(['git',d,*a],capture_output=True,env=E).stdout
prog=hashlib.sha256(g('--git-dir=/home/user/Markets/.git','show','558ff91:root/swing_fitting.py')).hexdigest()
tip=hashlib.sha256(g('--git-dir=/home/user/Markets/.git','show','8e172b0:root/swing_fitting.py')).hexdigest()
for c,d in (('d5d3e3e','20231002'),('f95d433','20231003'),('4b44e2c','20231017')):
    r=g('--git-dir=/home/user/planes.git','show',f'{c}:afterwards/swing-fitting/FITTING-{d}.json').decode()
    print(d,'receipt holds 558ff91 program sha',prog in r,'same as at 8e172b0',prog==tip,'sha-like keys',re.findall(r'"(\w*sha\w*)"',r)[:6])
