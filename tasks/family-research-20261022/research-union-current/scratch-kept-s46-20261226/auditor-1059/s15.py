import sys,re
sys.path.insert(0,'/home/user/out/a1059'); from t import *
raw,L,calls,res,users,reps,order=parse(1058)
for i in (16,19,24):
    for ln in calls[i-1]['in']['command'].split('\n'):
        if 'out/s46' in ln or 'S46' in ln: print(i,ln.strip()[:220])
    print(i,'files named in result',sorted(set(re.findall(r'(?:check|run)-[\w-]+\.txt',res[calls[i-1]['id']]['text']))))
