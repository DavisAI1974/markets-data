import json,pickle,re,sys
sys.path.insert(0,'/home/user/out/r1000/code')
from tools.kgraph import research_home as R
from pathlib import Path
O='/home/user/out/r1000'; d,C=pickle.load(open(O+'/due2.pkl','rb')); no=json.load(open(O+'/noline.json')) if Path(O+'/noline.json').exists() else []
T=(Path('/home/user/markets-data')/R.HOME).read_text().splitlines(); LS=[set(R.figures(l)) for l in T]
m={x['claim']:x for x in d['marks']}
for i in no:
    a=C[i]; f=set(R.figures((a['text'] or '')+' \n '+(a['quote'] or ''))); best=max(range(len(LS)),key=lambda k:len(f&LS[k]))
    print(i,m[i]['entries'],m[i]['document'].rsplit('/',1)[-1][:14],f'best line {best+1} holds {len(f&LS[best])}/{len(f)} lacks',sorted(f-LS[best]),'|',a['text'][:230])
