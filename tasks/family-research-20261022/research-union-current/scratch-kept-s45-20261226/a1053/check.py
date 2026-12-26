import gzip,json,re
B='/home/user/markets-data/tasks/family-research-20261022/research-union-current/paper-trading-20261123/transcripts/'
for n in range(1048,1053):
    L=[json.loads(x) for x in gzip.open(B+f'run-{n}.jsonl.gz','rt') if x.strip()]
    calls=[];res={};notes=[]
    for o in L:
        m=o.get('message') or {};c=m.get('content')
        s=c if isinstance(c,str) else None
        for it in c if isinstance(c,list) else []:
            if it.get('type')=='tool_use': calls.append((o['timestamp'],it))
            if it.get('type')=='tool_result':
                cc=it.get('content'); res[it['tool_use_id']]=(cc if isinstance(cc,str) else '\n'.join(x.get('text','') for x in cc),o['timestamp'])
            if it.get('type')=='text' and o['type']=='user': s=it['text']
        if o.get('type')!='assistant' and s and 'task-id' in s: notes.append((o['timestamp'],s))
        if o.get('type') in('attachment','queue-operation'):
            d=json.dumps(o)
            if 'task-id' in d: notes.append((o['timestamp'],d))
    print('=====',n)
    noexp=[];bg={};k=0
    for k,(ts,it) in enumerate(calls,1):
        if it['name']!='Bash': continue
        cmd=it['input']['command'];first=cmd.split('\n')[0]
        if not first.startswith('export GIT_OPTIONAL_LOCKS=0'): noexp.append(k)
        r=res[it['id']][0]
        mm=re.search(r'running in background with ID: (\w+)',r)
        if mm: bg[mm.group(1)]=(k,ts)
    nb=[k for k,(t,i) in enumerate(calls,1) if i['name']=='Bash']
    print('bash',len(nb),'first line not the export:',len(noexp),noexp)
    seen={}
    for t,s in notes:
        for tid in re.findall(r'<task-id>(\w+)</task-id>',s):
            seen.setdefault(tid,(t,re.findall(r'<status>(\w+)</status>',s)))
    for tid,(k,ts) in bg.items():
        print(' bg',tid,'call',k,ts[11:19],'notice',seen.get(tid,(None,None))[0] and seen[tid][0][11:19],seen.get(tid,('',''))[1])
    for k,(ts,it) in enumerate(calls,1):
        s=json.dumps(it['input'])
        for pat in (r'\bsleep\b',r'\buntil ',r'\bwhile \b',r'git (-C \S+ )?(commit|push|fetch|pull|add|checkout|reset|stash|apply|rm|mv|branch|tag|worktree|gc|update)\b',r'20231018|2023-10-18',r'\baws\b|boto3|runpod|supabase|render\.com|curl|wget|pip install|https?://'):
            for m in re.finditer(pat,s):
                print(' hit',k,pat[:25],'|',s[max(0,m.start()-90):m.end()+60].replace('\n',' '))
    names={i['name'] for t,i in calls}; print('tool names',names)
    for k,(ts,it) in enumerate(calls,1):
        r=res[it['id']][0]
        for p in re.findall(r'PEAK seconds=([\d.]+) mb=(\d+) rc=(-?\d+)',r): pass
    peaks=[]
    for k,(ts,it) in enumerate(calls,1):
        for p in re.findall(r'PEAK [^\n]*',res[it['id']][0]): peaks.append((k,p))
    print(' PEAK lines in results:',len(peaks),peaks[:80])
