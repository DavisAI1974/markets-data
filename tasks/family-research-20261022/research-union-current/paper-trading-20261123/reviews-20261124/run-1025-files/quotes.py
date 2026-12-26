import sys,json,subprocess,collections; sys.dont_write_bytecode=True
sys.path[:0]=['/home/user/wt/b1015','/home/user/paper-trading-platform']
from pathlib import Path
from tools.decider import closing_pieces as cp
from tools.kgraph import defend
c=cp.claims(Path('/home/user/paper-trading-platform'))
files={}
def lines(ref,p):
    if (ref,p) not in files: files[ref,p]=defend._lines(subprocess.run(['git','-C','/home/user/markets-data','show',f'{ref}:{p}'],capture_output=True,check=True).stdout)
    return files[ref,p]
for ref in('HEAD',):
    good=collections.Counter(); bad={}
    for x in c:
        for g in x['claim']['rests_on']:
            if g['kind']!='cited': continue
            L=lines(ref,g['path'])
            try: defend._check_quote(g['quote'],L,g['line_start'],g['line_end'],'w'); good[g['path'].rsplit('/',1)[1]]+=1
            except Exception as e: bad.setdefault((g['path'].rsplit('/',1)[1],g['line_start'],g['quote'][:60]),[]).append(x['entry']); 
    ent={e for v in bad.values() for e in v}
    print(ref,'grounds that match',good,'grounds that do not',len(bad),'claims refused for it',len(ent)); 
    for k,v in list(bad.items()):
        L=lines(ref,'tasks/family-research-20261022/research-union-current/root-redesign-20261116/'+k[0]) if k[0].startswith('ROOT') else []
        q=k[2]; print(k,len(v),'found now at',[i+1 for i,l in enumerate(L) if q in l])
    print('claims not refused',[x['entry'] for x in c if x['entry'] not in ent])
