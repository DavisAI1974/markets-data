# one line a DISTINCT first break; read at the break's own print: earlier lows still unbroken beneath, and where price stands in the trade day so far
import numpy as np,pyarrow.parquet as pq,pandas as pd,bisect
from scipy.stats import rankdata
rng=np.random.default_rng(7); Z={}; keep=[]
for d in (20231002,20231003,20231017):
    b=pq.read_table(f'/home/claude/data/{d}/research-swing-bails-{d}.parquet').to_pandas(); t=pq.read_table(f'/home/claude/data/{d}/tape.parquet'); tp=np.array(t['position_on_tape'],np.int64); TP=np.rint(np.array(t['price'],float)*1000).astype(int); at=np.array(t['received_time_ns'],np.int64)
    for w in ('up','down'):
        s=1 if w=='up' else -1; p=TP*s; x=b[(b.candidate=='a new price')&(b.direction==w)]; P=np.rint(x.low_price.astype(float).values*1000).astype(int)*s; e=np.searchsorted(tp,x.print_position_on_tape.astype('int64').values)
        f=x.bail1_fired.values.astype(bool); br=np.where(f,np.searchsorted(tp,x.bail1_print_position_on_tape.astype(float).fillna(0).values),len(tp)+1)
        lo=np.minimum.accumulate(p); hi=np.maximum.accumulate(p)
        u=x.assign(k=np.arange(len(x)))[f].drop_duplicates('bail1_print_position_on_tape',keep='last').k.values; R=[]
        for i in u:
            j=br[i]; alive=(e<j)&(br>j); R.append((alive.sum(),p[j]-lo[j-1],(p[j]-lo[j-1])/max(1,hi[j-1]-lo[j-1])))
        F=pd.DataFrame(R,columns=['lows_still_unbroken_beneath','steps_above_the_days_low_so_far','place_in_the_days_range_so_far']); y=x.went_on_steps_from_the_entry.astype(float).values[u]; F['went_on']=y; F['at']=at[br[u]]; F['day']=d; F['way']=w; keep.append(F); Z[(d,w)]=F
pd.concat(keep).to_csv('breaks_unbroken_lows.csv',index=False)
def res(v,q): M=np.c_[np.ones(len(q)),q]; return v-M@np.linalg.lstsq(M,v,rcond=None)[0]
def deg(v,q): M=np.c_[np.ones(len(q)),q,q**2,q**3]; return v-M@np.linalg.lstsq(M,v,rcond=None)[0]
for nm,k,ctl in (('unbroken lows beneath, as it stands','lows_still_unbroken_beneath',None),('  clock out','lows_still_unbroken_beneath','clock'),('steps above the day low, clock out','steps_above_the_days_low_so_far','clock'),('place in the range, clock out','place_in_the_days_range_so_far','clock'),('unbroken lows, clock AND place out','lows_still_unbroken_beneath','both')):
    r=[];s=[];n=[]
    for F in Z.values():
        m=np.isfinite(F.went_on.values); a=rankdata(F[k].values[m]); g=rankdata(F.went_on.values[m]); q=rankdata(F['at'].values[m])/m.sum()
        if ctl: a,g=deg(a,q),deg(g,q)
        if ctl=='both': z=deg(rankdata(F.place_in_the_days_range_so_far.values[m]),q); a,g=res(a,z),res(g,z)
        r.append(np.corrcoef(a,g)[0,1]); s.append(max(abs(np.corrcoef(a,np.roll(g,rng.integers(len(g)//10,len(g)*9//10)))[0,1]) for _ in range(200))); n.append(m.sum())
    print('%-38s %s | slid highest %s | n %s'%(nm,' '.join('%+.3f'%v for v in r),' '.join('%.3f'%v for v in s),n))
for (d,w),F in Z.items():
    h=F.lows_still_unbroken_beneath; print(d,w,'unbroken lows: 0:',int((h==0).sum()),'went>=5 in 100 | none beneath %.1f'%(100*(F.went_on[h==0]>=5).mean() if (h==0).any() else np.nan),'| 1-10 %.1f'%(100*(F.went_on[(h>0)&(h<=10)]>=5).mean()),'| 11-30 %.1f'%(100*(F.went_on[(h>10)&(h<=30)]>=5).mean()),'| 31+ %.1f'%(100*(F.went_on[h>30]>=5).mean()),'max',h.max())
