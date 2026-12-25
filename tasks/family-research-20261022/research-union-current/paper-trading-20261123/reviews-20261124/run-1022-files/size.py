import json,glob,os,collections
fs=sorted(glob.glob('/home/user/tmp-pytest/464/*/data/paper-trading/*/starts.jsonl'),key=os.path.getmtime)
print(len(fs)); 
for f in fs[-3:]:
    d=os.path.dirname(f); ev=[(len(l),json.loads(l)) for l in open(d+'/events.jsonl')]
    hc=[(n,r) for n,r in ev if r['kind']=='hold call']; h=[len(l) for l in open(d+'/holds.jsonl')]; st=[len(l) for l in open(f)]
    dr=[n for n,r in ev if r['kind']=='decider reading']
    print(d[-40:],'hold calls',len(hc),'journal bytes each min/max',min(n for n,_ in hc),max(n for n,_ in hc),'holds.jsonl each',min(h),max(h),'options',{len(r['options']) for _,r in hc},'starts',len(st),min(st),max(st),'decider reading',min(dr),max(dr))
    print(collections.Counter(r['outcome'] for _,r in hc))
    sig=[r for _,r in ev if r['kind']=='signal']; print(collections.Counter((r['rule'],r['action']) for r in sig))
    H=[json.loads(l) for l in open(d+'/holds.jsonl')]
    c=collections.Counter()
    for x in H:
        for e in x['entries']:
            if e['says']=='close': c[e['name']]+=1
    print('close sayings',c)
    print('managers trades', {x['trade_id'][-6:] for x in H if '/' in x['trade_id']})
    t=[json.loads(l) for l in open(d+'/ticks.jsonl')]
    big=[x for x in t if x['in_stretch']]
    print('ticks',len(t),len(big),'wall ns with holds: max',max(x['wall_ns'] for x in big),'open trades a tick max',max(len(x['position_now']) for x in big))
    w=sorted(((x['wall_ns']/1e6,len(x['position_now'])) for x in big))[-5:]; print(w)
