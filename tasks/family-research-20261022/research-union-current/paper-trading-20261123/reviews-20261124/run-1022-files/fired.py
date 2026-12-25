# the committed sayings on the kept run's own journal rows: every non-opening row that a rule entry reads as a firing
import json,gzip,sys,types
sys.path[:0]=['/home/user/wt/b1015','/home/user/paper-trading-platform']
from pathlib import Path
from tools.decider import closing_pieces as cp, closing_options as co, feed_rows as fr
R=cp.load_rules(Path('/home/user/paper-trading-platform'))
D='/home/user/markets-data/tasks/family-research-20261022/research-union-current/paper-trading-20261123/trials-20261129/30-minute-test-from-the-sheet-9c738b138d67400ab24718466c34041f/'
rows=[json.loads(l) for l in gzip.open(D+'events.jsonl.gz','rt')]
sig=[r for r in rows if r['kind']=='signal']
for r in sig:
    if r['action'] in('open','close','exit','hold','suspend additions'): continue
    t=fr.Tick(1,r['received'],None,True,{},{},[])
    for side in('long','short'):
        st=co.AtTick(question=dict(rule='CL03',trade_id='x',side=side),tick=t,before_tick=None,lines=None,rule_spec=None,stretch_end_ns=10**30,signals_now=[r],carried_at=dict(signals_now=(r['received'],1)))
        o=R[f"rule_{r['rule']}_opening"]; s,why,_=o.says(st)
        if side=='long': print(r['sequence'],r['rule'],r['action'],r.get('side'),'->',o.kind,s,'|',why[:90])
# the same row under an exit-kind manager's name (change: the rule's name only), what the exit form says
r=dict(next(x for x in sig if x['action']=='print observed' and x['side']=='buy'),rule='CX05')
st=co.AtTick(question=dict(rule='CL03',trade_id='x',side='long'),tick=fr.Tick(1,r['received'],None,True,{},{},[]),before_tick=None,lines=None,rule_spec=None,stretch_end_ns=10**30,signals_now=[r],carried_at=dict(signals_now=(r['received'],1)))
print('CX05 print observed, long ->',R['rule_CX05_opening'].kind,R['rule_CX05_opening'].says(st)[:2]); print('CX11',R['rule_CX11_opening'].kind); print('CX06',R['rule_CX06_opening'].kind,R['rule_CX12_opening'].kind,R['rule_CX13_opening'].kind)
