import json,gzip,glob,collections,sys
sys.path[:0]=['/home/user/wt/b1015','/home/user/paper-trading-platform']
from pathlib import Path
from tools.decider import closing_pieces as cp
R=cp.register_rules(Path('/home/user/paper-trading-platform'),into={})
D='/home/user/markets-data/tasks/family-research-20261022/research-union-current/paper-trading-20261123/trials-20261129/30-minute-test-from-the-sheet-9c738b138d67400ab24718466c34041f/'
f=[x for x in glob.glob(D+'**',recursive=True) if 'events' in x.rsplit('/',1)[1]]
print(f)
op=gzip.open if f[0].endswith('gz') else open
rows=[json.loads(l) for l in op(f[0],'rt')]
print(collections.Counter(r['kind'] for r in rows))
c=collections.Counter()
for r in rows:
    if r['kind']=='signal': c[(r['rule'],R[f"rule_{r['rule']}_opening"].kind,r['action'],r.get('side'))]+=1
for k,v in sorted(c.items(),key=str): print(k,v)
fires={'open','exit','hold','suspend additions'}
bad=[r for r in rows if r['kind']=='signal' and r['action'] not in fires|{'close'} and r.get('side')]
print('rows read as a firing though not an opening:',len(bad),'of',sum(r['kind']=='signal' and r['action']!='close' and bool(r.get('side')) for r in rows))
calls=[r for r in rows if r['kind']=='hold call']; print('hold calls',len(calls), collections.Counter(r['outcome'] for r in calls), 'max open', )
