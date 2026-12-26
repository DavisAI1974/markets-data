# same reading at the candidate, outcome columns out by their own `known` note, the clock taken out; for all, and for those that came away at least one step
import numpy as np,pyarrow.parquet as pq,pandas as pd,json,warnings
from scipy.stats import rankdata
warnings.filterwarnings('ignore'); rng=np.random.default_rng(7); S=200
D=[]
for d in ('20231002','20231003','20231017'):
    late={c['name'] for c in json.load(open(f'/home/claude/data/{d}/SWING-CANDIDATES-{d}.json'))['columns'] if 'only afterwards' in c['known']}
    c=pq.read_table(f'/home/claude/data/{d}/research-swing-candidates-{d}.parquet').to_pandas(); b=pq.read_table(f'/home/claude/data/{d}/research-swing-bails-{d}.parquet').to_pandas()
    num=[k for k in c.columns if k not in late and c[k].dtype.kind in 'fiub' and not any(s in k for s in ('position','_ns','price','trade_day','hump'))]
    for w in ('up','down'):
        m=((c.candidate=='a new price')&(c.direction==w)).values; bb=b[m]
        y=bb.bail1_best_steps_before.where(bb.bail1_fired,bb.best_steps_to_the_end).fillna(0).astype(float).values
        D.append((d,w,c.loc[m,num].astype(float),y,c.began_received_ns[m].astype('int64').values))
print('late columns',sorted(late)); common=sorted(set.intersection(*[set(x[2].columns) for x in D])); print('columns',len(common))
unit=lambda v:(lambda z:z/np.where((s:=np.sqrt((z**2).sum(0)))<1e-9,np.inf,s))(v-v.mean(0))
for name,cut in (('every candidate',0),('only those that came away one step or more',1)):
    Z=[]
    for d,w,X,y,t in D:
        k=y>=cut; A=X[common].values[k]; A=np.where(np.isfinite(A),A,np.nan); A=np.nan_to_num(np.where(np.isnan(A),np.nanmedian(A,0),A)); A=np.apply_along_axis(rankdata,0,A); r=rankdata(y[k]); q=rankdata(t[k])/k.sum(); M=np.c_[np.ones(k.sum()),q,q**2,q**3]
        A0=A.std(0); A=A-M@np.linalg.lstsq(M,A,rcond=None)[0]; A[:,A.std(0)<0.02*A0.clip(1e-9)]=0; r=r-M@np.linalg.lstsq(M,r,rcond=None)[0]; Z.append((unit(A),unit(r)))
    rho=np.array([A.T@r for A,r in Z]); same=np.abs(np.sign(rho).sum(0))==6; mn=np.abs(rho).min(0)*same; nm=[];ns=[]
    for _ in range(S):
        q=np.array([A.T@np.roll(r,rng.integers(len(r)//10,len(r)*9//10)) for A,r in Z]); sm=np.abs(np.sign(q).sum(0))==6; ns.append(sm.sum()); nm.append((np.abs(q).min(0)*sm).max())
    print('==',name,[len(r) for _,r in Z],'same way in six',same.sum(),'slid mid/high',np.median(ns),max(ns),'largest smallest',mn.max().round(3),'slid highest',round(max(nm),3),'columns above slid highest',(mn>max(nm)).sum())
    for k in np.argsort(-mn)[:14]: print('  %-52s %s'%(common[k],' '.join('%+.3f'%v for v in rho[:,k])))
