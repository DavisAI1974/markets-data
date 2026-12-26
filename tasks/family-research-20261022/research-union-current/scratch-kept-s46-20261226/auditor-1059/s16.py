import sys,re
sys.path.insert(0,'/home/user/out/a1059'); from t import *
raw,L,calls,res,users,reps,order=parse(1056)
for i in (17,20,23,24,26):
    for ln in calls[i-1]['in']['command'].split('\n'):
        for s in ln.split(';'):
            if re.search(r'cut -c|head -',s): print(i,s.strip()[:200])
