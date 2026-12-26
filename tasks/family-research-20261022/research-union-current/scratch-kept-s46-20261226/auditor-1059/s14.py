import sys,re
sys.path.insert(0,'/home/user/out/a1059'); from t import *
raw,L,calls,res,users,reps,order=parse(1056)
for c in calls[1:24]:
    cmd=c['in']['command']
    print(c['i'],re.findall(r"sed -n '?([\d,]+)p",cmd),[x.split('/')[-1][:50] for x in re.findall(r'[\w./-]+\.(?:md|py)\b',cmd)],len(res[c['id']]['text']))
