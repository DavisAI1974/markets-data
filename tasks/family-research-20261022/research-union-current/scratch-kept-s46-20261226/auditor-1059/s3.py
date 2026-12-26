import sys,json,re
sys.path.insert(0,'/home/user/out/a1059'); from t import *
for n in (1056,1057,1058):
    raw,L,calls,res,users,reps,order=parse(n)
    print('=====',n)
    for c in calls:
        if c['name']!='Bash': continue
        cmd=c['in']['command']
        hits=[]
        for ln in cmd.split('\n'):
            for s in re.split(r';|&&',ln):
                if re.search(r'\bgit\s|(^|\s)(rm|mv|cp|mkdir)\s|heredoc|<<|>>?\s*[/\w$]|\buntil\b|\bwhile\b|pytest|peak|2023-?10-?18|\.output\b|tasks/|--basetemp|TMPDIR|\bflock\b',s):
                    if re.search(r'^\s*git -C \S+ (show|log|diff|status|ls-tree|cat-file)\b',s) and '>' not in s: continue
                    hits.append(s.strip()[:150])
        if hits: print(c['i'],hits)
    # results: truncation / saved outputs / background files
    for c in calls:
        r=res.get(c['id'],{}).get('text','')
        m=[k for k in ('Output too large','truncated','Saved to','saved to','running in background') if k in r[:600]]
        mm=re.search(r'(/\S+\.output)',r[:600])
        if m or mm: print(' res',c['i'],m,mm.group(1) if mm else '')
    for x in users:
        if 'task-notification' in x['text']:
            t=x['text']; print(' notif L',x['line'],x['t'][11:19],re.findall(r'<tool-use-id>(\S+)</tool-use-id>',t)[:1] and [c['i'] for c in calls if c['id']==re.findall(r'<tool-use-id>(\S+)</tool-use-id>',t)[0]],re.findall(r'<status>(\w+)',t),re.findall(r'exit code (\d+)',t))
