import sys,re
sys.path.insert(0,'/home/user/out/a1059'); from t import *
for n,big in ((1056,15),(1057,18),(1058,13)):
    raw,L,calls,res,users,reps,order=parse(n)
    cmds=[str(c['in'].get('command','')) for c in calls if c['name']!='SubagentHandback']
    print(n,'kgraph',sum('kgraph' in c for c in cmds),'errors',[c['i'] for c in calls if res.get(c['id'],{}).get('err')],'dupcmds',len(cmds)-len(set(cmds))-sum(c=='' for c in cmds)+ (1 if any(c=='' for c in cmds) else 0),
      'traceback',[c['i'] for c in calls if 'Traceback' in res.get(c['id'],{}).get('text','')])
    print(' big',big,calls[big-1]['in']['command'].split('\n',1)[1][:170].replace('\n',' | '))
