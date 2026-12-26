import gzip,json,hashlib,collections,datetime
B='/home/user/markets-data/tasks/family-research-20261022/research-union-current/paper-trading-20261123/transcripts/'
for n in range(1048,1053):
    raw=gzip.open(B+f'run-{n}.jsonl.gz').read()
    L=[json.loads(x) for x in raw.decode().splitlines() if x.strip()]
    meta=json.load(open(B+f'run-{n}.json'))
    print('===',n,'bytes',len(raw),len(raw)==meta['bytes'],'lines',len(L),'sha ok',hashlib.sha256(raw).hexdigest().startswith(meta['sha256']))
    U={};calls=[];results={};models=collections.Counter()
    users=[]
    for i,o in enumerate(L):
        m=o.get('message') or {}
        c=m.get('content')
        ts=o.get('timestamp')
        if o.get('type')=='assistant':
            if m.get('id'): U[m['id']]=(m.get('usage') or {},ts,i);models[m.get('model')]+=0
            models[m.get('model')]+=1
            for it in c if isinstance(c,list) else []:
                if it.get('type')=='tool_use': calls.append((i,ts,it['name'],it['input'],it['id'],m.get('id')))
        elif o.get('type')=='user':
            if isinstance(c,list):
                for it in c:
                    if isinstance(it,dict) and it.get('type')=='tool_result':
                        cc=it.get('content')
                        s=cc if isinstance(cc,str) else '\n'.join(x.get('text','') for x in cc if isinstance(x,dict))
                        results[it['tool_use_id']]=(s,ts,it.get('is_error'))
                    else: users.append((i,ts,json.dumps(it)))
            else: users.append((i,ts,str(c)))
    T=collections.Counter()
    for u,ts,i in U.values():
        for k in ('input_tokens','cache_creation_input_tokens','cache_read_input_tokens','output_tokens'): T[k]+=u.get(k,0)
    stamps=[o['timestamp'] for o in L if o.get('timestamp')]
    print('first stamp',stamps[0],'first user',users[0][1],'last',stamps[-1])
    print('models',dict(models))
    print('replies',len(U),dict(T),'sum',sum(T.values()),'cache-read share',round(T['cache_read_input_tokens']/sum(T.values()),3),'cr/reply',T['cache_read_input_tokens']//len(U))
    nm=collections.Counter(c[2] for c in calls)
    print('tool calls',len(calls),dict(nm))
    big=max(results.items(),key=lambda kv:len(kv[1][0]))
    bc=[c for c in calls if c[4]==big[0]][0]
    print('largest result',len(big[1][0]),bc[2],json.dumps(bc[3])[:200])
    print('per reply',sorted(collections.Counter(c[5] for c in calls).values()))
    print('later user messages:')
    for i,ts,s in users[1:]: print('  ',i,ts,len(s),s[:300].replace('\n',' | '))
    with open(f'/home/user/out/a1053/calls-{n}.txt','w') as f:
        for k,(i,ts,name,inp,tid,mid) in enumerate(calls,1):
            r=results.get(tid)
            f.write(f"--- #{k} L{i} {ts[11:19]} {name} bg={inp.get('run_in_background',False)} res={len(r[0]) if r else None} err={r[2] if r else None} rts={r[1][11:19] if r else None}\n")
            if name=='Bash': f.write(inp['command']+'\n')
            elif name=='SubagentHandback': f.write(f"chars {len(inp.get('message',''))}\n")
            else: f.write(json.dumps(inp)+'\n')
    with open(f'/home/user/out/a1053/res-{n}.txt','w') as f:
        for k,c in enumerate(calls,1):
            r=results.get(c[4])
            f.write(f"########## #{k} {c[2]}\n{r[0] if r else None}\n")
    with open(f'/home/user/out/a1053/text-{n}.txt','w') as f:
        for o in L:
            m=o.get('message') or {}
            if o.get('type')=='assistant':
                for it in m.get('content') or []:
                    if it.get('type')=='text': f.write(f"[{o['timestamp'][11:19]}] {it['text']}\n")
                    if it.get('type')=='tool_use' and it['name']=='SubagentHandback': f.write("HANDBACK:\n"+it['input'].get('message','')+"\n")
