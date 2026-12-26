import gzip,json,collections
B='/home/user/markets-data/tasks/family-research-20261022/research-union-current/paper-trading-20261123/transcripts/'
for n in range(1048,1053):
    L=[json.loads(x) for x in gzip.open(B+f'run-{n}.jsonl.gz','rt') if x.strip()]
    U={}
    for o in L:
        m=o.get('message') or {}
        if o.get('type')=='assistant' and m.get('id'):
            u=U.setdefault(m['id'],{'t':o['timestamp'][11:19],'tools':0,'stop':None,'cr':0})
            u['stop']=m.get('stop_reason') or u['stop']
            u['tools']+=sum(x.get('type')=='tool_use' for x in m['content'])
            us=m['usage'];u['cr']=us.get('cache_read_input_tokens',0);u['cw']=us.get('cache_creation_input_tokens',0);u['out']=us.get('output_tokens',0)
    print(n,'stops',dict(collections.Counter((u['stop'],u['tools']>0) for u in U.values())))
    print('  text-only replies (run paused):',[u['t'] for u in U.values() if u['tools']==0])
    print('  big cache writes (>20000):',[(u['t'],u['cw']) for u in U.values() if u['cw']>20000])
