import sys
sys.path.insert(0,'/home/user/out/a1059'); from t import *
for n,f in ((1057,'REVIEW_RUN_1057_THE_FITTINGS_TWO_TABLES_PROGRAM_BEFORE_ITS_TABLES_ARE_PLACED.md'),):
    raw,L,calls,res,users,reps,order=parse(n)
    msg=[c for c in calls if c['name']=='SubagentHandback'][0]['in']['message']
    kept=open(P+'/reviews-20261124/'+f,encoding='utf-8').read()
    print(kept==msg, kept.strip('\n')==msg.strip('\n'), len(kept), len(msg), repr(kept[-30:]), repr(msg[-30:]))
