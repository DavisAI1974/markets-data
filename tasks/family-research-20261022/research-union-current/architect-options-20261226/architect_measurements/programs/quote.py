import numpy as np,pyarrow.parquet as pq,pandas as pd,glob,numba as nb
@nb.njit
def go(i,e,p,q,o):
    # long: from entry row i to break row e (or end): highest print, highest own-side quote (bid) above the low, both in steps from the entry print
    n=len(i); a=np.zeros(n,np.int64); b=np.full(n,-999,np.int64)
    for k in range(n):
        x=p[i[k]]
        for j in range(i[k]+1,e[k]):
            if o[j] and p[j]-x>a[k]: a[k]=p[j]-x
            if q[j]!=-10**9 and q[j]-x>b[k]: b[k]=q[j]-x
    return a,b
for d in ('20231002','20231003','20231017'):
    R=pd.concat([pq.read_table(f,columns=['action','price','best_bid','best_ask','gap','position_on_tape']).to_pandas() for f in sorted(glob.glob(f'/home/claude/data/{d}/rows-{d}-part*.parquet'))])
    pos=R.position_on_tape.values; st=lambda v: np.where(np.isfinite(v.astype(float)),np.rint(np.nan_to_num(v.astype(float))/1e6),-10**9).astype(np.int64)
    P,Bd,Ak=st(R.price.values),st(R.best_bid.values),st(R.best_ask.values); T=(R.action.values=='T')
    b=pq.read_table(f'/home/claude/data/{d}/research-swing-bails-{d}.parquet').to_pandas()
    for w,s in (('up',1),('down',-1)):
        x=b[(b.candidate=='a new price')&(b.direction==w)]; i=np.searchsorted(pos,x.print_position_on_tape.astype('int64').values)
        e=np.where(x.bail1_fired,np.searchsorted(pos,x.bail1_print_position_on_tape.astype(float).fillna(0).values),len(pos))
        q=Bd if s==1 else np.where(Ak==-10**9,-10**9,-Ak); a,c=go(i,e,P*s,q,T)
        g=np.where((Bd[i]>-10**9)&(Ak[i]>-10**9),Ak[i]-Bd[i],-1)
        ref=x.bail1_best_steps_before.where(x.bail1_fired,x.best_steps_to_the_end).fillna(0).astype(int).values
        print(d,w,'n',len(x),'agrees with stored best',int((np.maximum(a,0)==np.maximum(ref,0)).sum()),'| gap at entry 1:',int((g==1).sum()),'2:',int((g==2).sum()),'3+:',int((g>2).sum()),
          '| came away by print>=1',int((a>=1).sum()),'of those own-side quote never above the low',int(((a>=1)&(c<1)).sum()),'| own-side quote reach',{k:int((c>=k).sum()) for k in (1,2,5,10,20)},'print reach',{k:int((a>=k).sum()) for k in (1,2,5,10,20)})
