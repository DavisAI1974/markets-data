import sys,json,re
sys.path.insert(0,'/home/user/out/a1059'); from t import *
import os
R=P+'/reviews-20261124'
files={1056:'REVIEW_RUN_1056_THE_FITTINGS_EXACT_PAGE_BEFORE_ANYTHING_IS_BUILT.md',1057:'REVIEW_RUN_1057_THE_FITTINGS_TWO_TABLES_PROGRAM_BEFORE_ITS_TABLES_ARE_PLACED.md',1058:'REVIEW_RUN_1058_THE_FITTINGS_COUNTS_PROGRAM_AND_THE_MENDS_ON_RUN_1057S_MUSTS.md'}
for n,f in files.items():
    raw,L,calls,res,users,reps,order=parse(n)
    hb=[c for c in calls if c['name']=='SubagentHandback']
    msg=hb[0]['in']['message']
    kept=open(f'{R}/{f}',encoding='utf-8').read()
    first,rest=kept.split('\n',1)
    print(n,'handbacks',len(hb),'first line:',first[:140])
    print('  exact',rest==msg,'strip',rest.strip('\n')==msg.strip('\n'),'len',len(rest),len(msg),'result',res.get(hb[0]['id'],{}).get('text','')[:80].replace('\n',' '))
    if rest.strip('\n')!=msg.strip('\n'):
        import difflib
        a=rest.strip('\n').split('\n');b=msg.strip('\n').split('\n')
        print('  difflines',len([1 for l in difflib.ndiff(a,b) if l[:1] in '+-']))
    # python invocations
    for c in calls:
        if c['name']!='Bash': continue
        cmd=c['in']['command']
        inhd=None
        for ln in cmd.split('\n'):
            if inhd:
                if ln.strip()==inhd: inhd=None
                continue
            if re.search(r'\bpython3?\b',ln):
                print('  call',c['i'],'py line peak' , 'out/bin/peak' in ln,'heavy','heavy.lock' in ln, 'inline' if re.search(r'python3?\s+-(\s|$|c)',ln) else 'script', re.findall(r'[\w./]*\.py\b|python3? -c?',ln)[:2])
            m=re.search(r"<<-?\s*'?(\w+)'?",ln)
            if m: inhd=m.group(1)
