import sys,re
sys.path.insert(0,'/home/user/out/a1059'); from t import *
for n,i in ((1057,27),(1058,18),(1058,22)):
    raw,L,calls,res,users,reps,order=parse(n)
    cmd=calls[i-1]['in']['command']
    for ln in cmd.split('\n'):
        if re.search(r'read_table|\bv\s*=|columns=|ParquetFile',ln): print(n,i,ln.strip()[:200])
