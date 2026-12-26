import sys,json,re
sys.path.insert(0,'/home/user/out/a1059'); from t import *
n=int(sys.argv[1])
raw,L,calls,res,users,reps,order=parse(n)
EXP='export GIT_OPTIONAL_LOCKS=0'
for c in calls:
    if c['name']=='SubagentHandback': continue
    r=res.get(c['id'],{}); inp=c['in']
    if c['name']=='Read':
        print(c['i'],c['t'][11:19],'Read',inp.get('file_path'),inp.get('offset'),inp.get('limit'),len(r.get('text','')),'ERR' if r.get('err') else ''); continue
    cmd=inp['command']; lines=cmd.split('\n'); first=lines[0].strip()
    f=[]
    f.append('X1' if first==EXP else ('Xstart' if first.startswith(EXP) else 'NOEXPORT'))
    for name,rx in [('py',r'\bpython3?\b'),('peak',r'out/bin/peak'),('heavy',r'heavy\.lock'),('git',r'\bgit\b'),('gitW',r'\bgit\b[^\n|;&]*?\s(add|commit|push|fetch|pull|checkout|reset|stash|gc|clone|update-ref|update-index|restore|apply|merge|rebase|branch|tag|worktree|init|config|remote)\b'),
      ('rm',r'(^|[\s;&|])(rm|rmdir|shred|unlink|truncate)\s'),('rmpy',r'os\.remove|shutil\.rmtree|unlink\('),('mv',r'(^|[\s;&|])(mv|cp|tee|mkdir|touch|ln)\s'),('redir',r'(?<![0-9&-])>>?\s*(?!&)[/\w$"\']'),('sleep',r'\bsleep\b'),('until',r'\buntil\s|\bwhile\s'),('d18',r'2023-?10-?18'),('aws',r'\baws\b|boto3|s3://|sagemaker|bedrock'),('outsvc',r'\bcurl\b|\bwget\b|\bgh\s|runpod|supabase|render\.com|https?://'),('cut',r'\bcut -c|\bhead\b|\btail\b'),('heredoc',r'<<'),('pytest',r'pytest'),('bgamp',r'\s&\s*$'),('rootm',r'-m\s+root\.')]:
        if re.search(rx,cmd,re.M): f.append(name)
    bg=inp.get('run_in_background')
    peaks=re.findall(r'PEAK seconds=([\d.]+) mb=(\d+) rc=(\d+)',r.get('text',''))
    print(c['i'],c['t'][11:19],'BG' if bg else '',len(cmd),'res',len(r.get('text','')),' '.join(f),peaks or '', 'ERR' if r.get('err') else '')
