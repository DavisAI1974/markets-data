import sys; O='/home/user/out/r1000'; sys.path.insert(0,O+'/code')
from tools.kgraph import research_home as R, extract as X
from tools.kgraph.store import GraphStore
from collections import Counter
D='/home/user/markets-data'; st=GraphStore(D,graph_dir=O+'/graphcopy'); dirs=X.repo_dirs(D,'/home/user/Markets','/home/user/paper-trading-platform')
try: R.mark(st,dirs)
except Exception as e: print('mark as it is, on the copy:',type(e).__name__,str(e)[:400])
b=st.check_all(); print('breaches before',len(b),b[:3]); c0=st.counts()
R._home_read=lambda *a:1      # change: the refusal lifted, on the scratch copy only
r=R.mark(st,dirs); print('written',r['written'],r['marked']); 
s2=GraphStore(D,graph_dir=O+'/graphcopy'); print('breaches after',len(s2.check_all()),s2.check_all()[:3]); c1=s2.counts(); print({k:(c0[k],c1[k]) for k in c0 if c0[k]!=c1[k]})
k=R.kept(s2); one=sorted(k)[0]; e=next(e for e in s2.edges('MEMBER_OF') if e['src']==one and e['attrs'].get('kept_in')); print({x:(v if x!='attrs' else sorted(v)) for x,v in e.items()})
s2.withdraw_edge(e['id'],reason='trial on a scratch copy',written_by='code:trial@scratch'); s3=GraphStore(D,graph_dir=O+'/graphcopy'); print('kept after one withdrawn',len(k),len(R.kept(s3)),'breaches',len(s3.check_all()))
r=R.mark(s3,dirs); print('mark again after the withdrawal',r['written'],len(R.kept(s3)))
