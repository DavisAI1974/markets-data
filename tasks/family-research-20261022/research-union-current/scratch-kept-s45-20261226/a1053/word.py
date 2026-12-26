import gzip,json,glob,subprocess
P='tasks/family-research-20261022/research-union-current/paper-trading-20261123/'
R='/home/user/markets-data/'
for n in (1048,1049,1051,1052):
    hb=None
    for x in gzip.open(R+P+f'transcripts/run-{n}.jsonl.gz','rt'):
        o=json.loads(x);m=o.get('message') or {}
        if o.get('type')=='assistant':
            for it in m.get('content') or []:
                if it.get('type')=='tool_use' and it['name']=='SubagentHandback': hb=it['input']['message']
    f=[p for p in glob.glob(R+P+f'reviews-20261124/REVIEW_RUN_{n}_*.md')][0]
    g=subprocess.run(['git','-C',R,'show','HEAD:'+f[len(R):]],capture_output=True,text=True).stdout
    print(n,'hand-back',len(hb),'chars; inside the file at HEAD byte for byte:',hb.strip() in g,'file chars',len(g))
