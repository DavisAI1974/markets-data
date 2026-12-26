import gzip,json,re
B='/home/user/markets-data/tasks/family-research-20261022/research-union-current/paper-trading-20261123/transcripts/'
for n in (1051,1052):
    L=[json.loads(x) for x in gzip.open(B+f'run-{n}.jsonl.gz','rt') if x.strip()]
    print('=====',n)
    for i,o in enumerate(L):
        d=json.dumps(o)
        if '<task-id>' not in d: continue
        if o.get('type')=='assistant': continue
        m=o.get('message') or {}
        if isinstance(m.get('content'),list) and any(x.get('type')=='tool_result' for x in m['content']): continue
        ids=re.findall(r'<task-id>(\w+)</task-id>',d)
        print(i,o.get('timestamp','')[11:23],o.get('type'),(o.get('attachment') or {}).get('type'),o.get('operation'),ids)
    for i,o in enumerate(L):
        m=o.get('message') or {}
        if o.get('type')=='assistant':
            for x in m.get('content') or []:
                if x.get('type')=='tool_use' and x['name']=='Bash' and re.search(r'why\.txt|recount\.txt|kwalk\.txt|look2\.txt|look-\$d',x['input']['command']): print('  call line',i,o['timestamp'][11:23],m['id'][-6:],x['input']['command'].split('\n')[-1][:100])
