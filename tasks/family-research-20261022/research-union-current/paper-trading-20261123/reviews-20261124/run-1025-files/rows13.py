import json,gzip,subprocess,sys,collections
sys.dont_write_bytecode=True
sys.path[:0]=['/home/user/wt/b1015','/home/user/paper-trading-platform']
from pathlib import Path
from tools.decider import closing_pieces as cp, closing_options as co, feed_rows as fr
R=cp.load_rules(Path('/home/user/paper-trading-platform'))
J="tasks/family-research-20261022/research-union-current/paper-trading-20261123/trials-20261129/30-minute-test-from-the-sheet-9c738b138d67400ab24718466c34041f/events.jsonl.gz"
b=subprocess.run(['git','-C','/home/user/markets-data','show','05085359:'+J],capture_output=True,check=True).stdout
rows=[json.loads(l) for l in gzip.decompress(b).decode().splitlines()]
sig=[r for r in rows if r['kind']=='signal']
print('journal rows',len(rows),'signals',len(sig),collections.Counter(r['action'] for r in sig))
print('signal rows with no position (made by a timer):',len([r for r in sig if r.get('position') is None]),collections.Counter((r['rule'],r['action']) for r in sig if r.get('position') is None))
def st(rs,side,r):
    return co.AtTick(question=dict(rule='CL03',trade_id='x',side=side),tick=fr.Tick(1,r['received'],None,True,{},{},[]),before_tick=None,lines=None,rule_spec=None,stretch_end_ns=10**30,signals_now=rs,carried_at=dict(signals_now=(r['received'],1)))
fires={r:cp._own_action('/home/user/paper-trading-platform',r) for r in sorted({n.split('_')[1] for n in R})}
print(fires)
other=[r for r in sig if r['action'] not in('open','close','exit','hold','suspend additions') and r.get('side')]
print('other rows with a side',len(other))
forms=lambda s:{(k,o.name):f(s)[0] for reg in(cp.PIECES,R) for o in reg.values() for k,f in cp.sayings(o).items() if any(c.startswith('journal.signal') for c in o.reads)}
for r in other:
    d={}
    for side in('long','short'):
        a,b_=forms(st([r],side,r)),forms(st([],side,r))
        d[side]={k:(b_[k],a[k]) for k in a if a[k]!=b_[k]}
    print(r['sequence'],r['rule'],r['action'],r['side'],'forms that say another thing than with no row:',d, R[f"rule_{r['rule']}_opening"].says(st([r],'long',r))[:2])
c=collections.Counter()
for r in sig:
    o=R[f"rule_{r['rule']}_opening"]
    if r['action']==fires[r['rule']] : c[(o.kind,r['action'],r['side'],o.says(st([r],{'buy':'long','sell':'short'}[r['side']],r))[0])]+=1
for k,v in c.items(): print(k,v)
# change: rule only; and a manager's own firing row: change: rule and action
p=next(r for r in other if r['action']=='print observed' and r['side']=='buy')
for rule in('CX05','CX06','CX11','CX12','CX13'):
    for act in(p['action'],'not scored','release warning',fires[rule],'open'):
        for side in('long','short'):
            x=dict(p,rule=rule,action=act); o=R[f'rule_{rule}_opening']; print(rule,o.kind,act,side,o.says(st([x],side,x))[:2])
