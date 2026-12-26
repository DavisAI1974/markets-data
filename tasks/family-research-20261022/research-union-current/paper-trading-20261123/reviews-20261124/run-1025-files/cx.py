import sys; sys.dont_write_bytecode=True
import glob,collections,pyarrow.parquet as pq
c=collections.Counter()
for f in sorted(glob.glob('/home/user/out/rows/20231002/afterwards/rules-say/calc-rules_say-20231002-part*.parquet')):
    n=[x for x in pq.read_schema(f).names if x[:4] in('CX05','CX06','CX11','CX12','CX13','CX14') and x.endswith(('__fires','__closes'))]
    t=pq.read_table(f,columns=n)
    for x in n: 
        for v in t.column(x).to_pylist():
            if v not in(None,False,'none'): c[x]+=1
print(dict(c))
exec(open('/home/user/out/r1025/rows13.py').read().split("fires={r:")[0])
s=next(r for r in sig if r['action']=='suspend additions'); print({k:s[k] for k in('rule','action','side','trade_id','sequence')})
# change: rule and action of the real CX13 row (and its trade id's last part), to a manager's own ending as engine.manage journals it
for rule in('CX11','CX13'):
    x=dict(s,rule=rule,action='exit',trade_id=s['trade_id'].rsplit('/',1)[0]+'/'+rule)
    z=co.AtTick(question=dict(rule=rule,trade_id=x['trade_id'],side='long'),tick=fr.Tick(1,x['received'],None,True,{},{},[]),before_tick=None,lines=None,rule_spec=None,stretch_end_ns=10**30,signals_now=[x],carried_at=dict(signals_now=(x['received'],1)))
    print(rule,'own exit row: close form',R[f'rule_{rule}_close'].says(z)[:2],'opening form',R[f'rule_{rule}_opening'].says(z)[0])
