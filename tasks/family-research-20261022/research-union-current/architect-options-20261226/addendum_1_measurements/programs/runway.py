# The August chart's claim on 2023-10-02, -03, -17: 3-step print legs; the stored 60-second dipole turned to the leg's way; runway = what was left of the leg.
# R1 the chart's own clock: read 30 s after the leg's first extreme (known only afterwards). R2 read at the tick the leg is first known (3 steps from the extreme).
import numpy as np,pyarrow.parquet as pq,pandas as pd,glob
from scipy.stats import rankdata
rng=np.random.default_rng(7)
def zig(p,k=3):
    piv=[];hi=lo=0;d=0;conf=[]
    for i in range(1,len(p)):
        if d>=0 and p[i]>p[hi]: hi=i
        if d<=0 and p[i]<p[lo]: lo=i
        if d>=0 and p[hi]-p[i]>=k: piv.append((hi,1));conf.append(i);d=-1;lo=i
        elif d<=0 and p[i]-p[lo]>=k: piv.append((lo,-1));conf.append(i);d=1;hi=i
    return piv,conf
rows=[]
for d in ('20231002','20231003','20231017'):
    t=pq.read_table(f'/home/claude/data/{d}/tape.parquet').to_pandas(); p=np.rint(t.price.astype(float).values*1000).astype(int); at=t.received_time_ns.astype('int64').values; pos=t.position_on_tape.astype('int64').values
    C=pd.concat([pq.read_table(f,columns=['position_on_tape','dipole_60s','exhaustion_20s']).to_pandas() for f in sorted(glob.glob(f'/home/claude/data/{d}/calc-research_columns-{d}-part*.parquet'))])
    R=pd.concat([pq.read_table(f,columns=['position_on_tape','received_time_ns']).to_pandas() for f in sorted(glob.glob(f'/home/claude/data/{d}/rows-{d}-part*.parquet'))])
    assert (C.position_on_tape.values==R.position_on_tape.values).all(); rt=R.received_time_ns.astype('int64').values; dip=C.dipole_60s.astype(float).values; ex=C.exhaustion_20s.astype(float).values; rp=R.position_on_tape.astype('int64').values
    piv,conf=zig(p)
    for n in range(len(piv)-1):
        a,s=piv[n]; b,_=piv[n+1]; way='up' if s==-1 else 'down'; g=1 if s==-1 else -1; c=conf[n]
        o=dict(day=d,way=way,start=at[a],steps=abs(p[b]-p[a]),seconds=(at[b]-at[a])/1e9)
        T=at[a]+30_000_000_000; k=np.searchsorted(rt,T,side='right')-1; j=np.searchsorted(at,T,side='right')-1
        o['alive_30']=at[b]>T
        if at[b]>T: o.update(dip30=dip[k]*g,run30_s=(at[b]-T)/1e9,run30_steps=(p[b]-p[j])*g,n60=int(j-np.searchsorted(at,T-60_000_000_000)))
        k=np.searchsorted(rp,pos[c]); o.update(dipC=dip[k]*g,exC=ex[k]*g,runC_s=max(0,(at[b]-at[c])/1e9),runC_steps=max(0,(p[b]-p[c])*g),runC_prints=max(0,b-c),nC=int(c-np.searchsorted(at,at[c]-60_000_000_000)),secs_to_known=(at[c]-at[a])/1e9)
        rows.append(o)
L=pd.DataFrame(rows); L.to_csv('/home/claude/work/runway_legs.csv',index=False)
def lean(x,y,z=None):
    m=np.isfinite(x)&np.isfinite(y); x,y=rankdata(x[m]),rankdata(y[m])
    if z is not None:
        q=rankdata(z[m]); M=np.c_[np.ones(len(q)),q,q**2]; x=x-M@np.linalg.lstsq(M,x,rcond=None)[0]; y=y-M@np.linalg.lstsq(M,y,rcond=None)[0]
    r=np.corrcoef(x,y)[0,1]; s=max(abs(np.corrcoef(x,np.roll(y,rng.integers(len(y)//10,len(y)*9//10)))[0,1]) for _ in range(200)); return r,s,m.sum()
for name,xc,yc,zc,f in (('CHART: dipole at +30s vs seconds left','dip30','run30_s',None,'alive_30'),('  same, trades in the last 60 s taken out','dip30','run30_s','n60','alive_30'),('  dipole at +30s vs steps left','dip30','run30_steps',None,'alive_30'),
  ('KNOWN: dipole at the 3rd step vs seconds left','dipC','runC_s',None,None),('  same, trades in the last 60 s taken out','dipC','runC_s','nC',None),('  dipole at the 3rd step vs steps left','dipC','runC_steps',None,None),('  dipole at the 3rd step vs prints left','dipC','runC_prints',None,None)):
    out=[]
    for (d,w),q in L.groupby(['day','way'],sort=False):
        if f: q=q[q[f]]
        r,s,n=lean(q[xc].astype(float).values,q[yc].astype(float).values,None if zc is None else q[zc].astype(float).values); out.append(f'{d[4:]}{w[:2]} {r:+.3f} (slid {s:.3f}) n{n}')
    print(name,'|',' | '.join(out))
print(L.groupby(['day','way'],sort=False).agg(legs=('steps','size'),alive=('alive_30','sum')))
for nm,xc,yc,f in (('CHART seconds left: median by fifths, Q1 most against','dip30','run30_s',1),('CHART steps left','dip30','run30_steps',1),('KNOWN seconds left','dipC','runC_s',0),('KNOWN steps left','dipC','runC_steps',0)):
    print(nm)
    for (d,w),q in L.groupby(['day','way'],sort=False):
        q=q[q.alive_30] if f else q; q=q[np.isfinite(q[xc].astype(float))]; k=np.minimum((rankdata(q[xc],method='ordinal')-1)*5//len(q),4); g=q.groupby(k)[yc]; print('  ',d,w,'mean',g.mean().round(1).tolist(),'median',g.median().round(1).tolist())
