# the document's "active / unresolved predecessor" and "gap ratio" ideas, said on the tape: at each new-price low, the earlier lows still unbroken beneath it
import numpy as np,pyarrow.parquet as pq,pandas as pd
from scipy.stats import rankdata
rng=np.random.default_rng(7); Z={}
L=pd.read_csv('every_low.csv')
for d in (20231002,20231003,20231017):
    b=pq.read_table(f'/home/claude/data/{d}/research-swing-bails-{d}.parquet').to_pandas(); c=pq.read_table(f'/home/claude/data/{d}/research-swing-candidates-{d}.parquet',columns=['candidate','direction','seconds_fell','steps_fell','at.rows.gap','at.rows.size']).to_pandas()
    for w in ('up','down'):
        m=((b.candidate=='a new price')&(b.direction==w)).values; x=b[m]; y=L[(L.trade_day==d)&(L.way==w)]; assert (x.candidate_line.values==y.candidate_line.values).all()
        P=np.rint(x.low_price.astype(float).values*1000).astype(int)*(1 if w=='up' else -1); t=x.began_received_ns.astype('int64').values; o=np.argsort(x.print_position_on_tape.astype('int64').values,kind='stable'); assert (o==np.arange(len(o))).all()
        st=[]; F=[]
        for i in range(len(P)):
            while st and P[st[-1]]>P[i]: st.pop()         # this print broke those lows: known at this tick
            a=st[-1] if st else None; e=st[-2] if len(st)>1 else None
            F.append(dict(lows_still_unbroken_beneath=len(st),steps_down_to_the_nearest=(P[i]-P[a]) if a is not None else np.nan,seconds_since_the_nearest=(t[i]-t[a])/1e9 if a is not None else np.nan,
                gap_ratio=((t[i]-t[a])/max(1,t[a]-t[e])) if e is not None else np.nan,step_ratio=((P[i]-P[a])/max(1,P[a]-P[e])) if e is not None else np.nan,
                seconds_since_the_last_candidate=(t[i]-t[i-1])/1e9 if i else np.nan,last_two_candidate_gaps_ratio=((t[i]-t[i-1])/max(1,t[i-1]-t[i-2])) if i>1 else np.nan)); st.append(i)
        F=pd.DataFrame(F); F.insert(0,'candidate_line',x.candidate_line.values); F.insert(0,'way',w); F.insert(0,'trade_day',d)
        Z[(d,w)]=(F,y.best_steps_by_print_before_the_break.values.astype(float),x.went_on_steps_from_the_entry.astype(float).values,t)
pd.concat([z[0] for z in Z.values()]).to_csv('lows_still_unbroken.csv',index=False)
cols=[k for k in next(iter(Z.values()))[0].columns if k not in('trade_day','way','candidate_line')]
def res(v,q): M=np.c_[np.ones(len(q)),q,q**2,q**3]; return v-M@np.linalg.lstsq(M,v,rcond=None)[0]
for tn,ti in (('how far before the low broke',1),('how far it went on after the break',2)):
    print('==',tn,'(clock taken out)')
    for k in cols:
        r=[];s=[]
        for z in Z.values():
            v=z[0][k].values.astype(float); y=z[ti]; m=np.isfinite(v)&np.isfinite(y); q=rankdata(z[3][m])/m.sum(); a=res(rankdata(v[m]),q); g=res(rankdata(y[m]),q); r.append(np.corrcoef(a,g)[0,1]); s.append(max(abs(np.corrcoef(a,np.roll(g,rng.integers(len(g)//10,len(g)*9//10)))[0,1]) for _ in range(100)))
        print('  %-36s %s | slid highest %s'%(k,' '.join('%+.3f'%a for a in r),' '.join('%.3f'%a for a in s)))
