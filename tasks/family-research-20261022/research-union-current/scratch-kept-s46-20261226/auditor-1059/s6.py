import sys,json,re,difflib,subprocess
sys.path.insert(0,'/home/user/out/a1059'); from t import *
R=P+'/reviews-20261124'
rel=R.replace('/home/user/markets-data/','')
def git(*a): return subprocess.run(['git','-C','/home/user/markets-data',*a],capture_output=True,text=True,env={'GIT_OPTIONAL_LOCKS':'0','PATH':'/usr/bin:/bin'}).stdout
files={1056:'REVIEW_RUN_1056_THE_FITTINGS_EXACT_PAGE_BEFORE_ANYTHING_IS_BUILT.md',1057:'REVIEW_RUN_1057_THE_FITTINGS_TWO_TABLES_PROGRAM_BEFORE_ITS_TABLES_ARE_PLACED.md',1058:'REVIEW_RUN_1058_THE_FITTINGS_COUNTS_PROGRAM_AND_THE_MENDS_ON_RUN_1057S_MUSTS.md'}
for n,f in files.items():
    raw,L,calls,res,users,reps,order=parse(n)
    msg=[c for c in calls if c['name']=='SubagentHandback'][0]['in']['message']
    kept=open(f'{R}/{f}',encoding='utf-8').read()
    print(n,'kept==HEAD',git('show',f'HEAD:{rel}/{f}')==kept)
    for h in git('log','--format=%h','--',f'{rel}/{f}').split():
        v=git('show',f'{h}:{rel}/{f}'); rest=v.split('\n',1)[1]
        print('  at',h,git('log','-1','--format=%cI',h).strip(),'equal',rest.strip('\n')==msg.strip('\n'),len(v))
    a=kept.split('\n',1)[1].strip('\n').split('\n'); b=msg.strip('\n').split('\n')
    for l in difflib.unified_diff(a,b,n=0,lineterm=''): print('   ',repr(l[:200]), len(l))
    if n==1057: print('kept l1',repr(kept.split('\n')[0][:220])); print('msg l1',repr(b[0][:220])); print('msg l2',repr(b[1][:100]), 'kept l2',repr(a[0][:100]))
