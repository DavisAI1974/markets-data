# the book and the messages AT THE BREAK'S OWN TICK, one line a distinct first break; what stood there against how far price then went on
import numpy as np,pyarrow.parquet as pq,pandas as pd,glob,warnings
from scipy.stats import rankdata
warnings.filterwarnings('ignore'); rng=np.random.default_rng(7); S=200
def load(d,k,cols=None): return pd.concat([pq.read_table(f,columns=cols).to_pandas() for f in sorted(glob.glob(f'/home/claude/data/{d}/{k}-{d}-part*.parquet'))]).set_index('position_on_tape',drop=False)
cells=[]; info=[]
for d in ('20231002','20231003','20231017'):
    names=pq.ParquetFile(f'/home/claude/data/{d}/rows-{d}-part000.parquet').schema_arrow.names
    rc=[n for n in names if not n.startswith('x')]
    R=load(d,'rows',rc); B=load(d,'calc-book_totals'); Q=load(d,'calc-quote_runs')
    tape=pq.read_table(f'/home/claude/data/{d}/tape.parquet').to_pandas(); tp=tape.position_on_tape.values
    b=pq.read_table(f'/home/claude/data/{d}/research-swing-bails-{d}.parquet').to_pandas()
    pos=R.index.values; act=R.action.values; typ=R.ends_exchange_event.values; ev=R.exchange_event.values
    print(d,'rows',len(R),'actions',pd.Series(act).value_counts().to_dict())
    for w,s in (('up',1),('down',-1)):
        x=b[(b.candidate=='a new price')&(b.direction==w)&b.bail1_fired].drop_duplicates('bail1_print_position_on_tape',keep='last')
        bp=x.bail1_print_position_on_tape.astype('int64').values; ep=x.print_position_on_tape.astype('int64').values
        i=R.index.get_indexer(bp); e=R.index.get_indexer(ep); assert (i>=0).all() and (e>=0).all()
        own,opp=('bid','ask') if w=='up' else ('ask','bid')   # own: the side the low rests on
        F={}
        for q in ('size','orders','front_size'):
            F[f'own_best_{q}_at_break']=R[f'best_{own}_{q}'].values[i]; F[f'other_best_{q}_at_break']=R[f'best_{opp}_{q}'].values[i]
        F['breaking_print_size']=R['size'].values[i]; F['gap_at_break']=R['gap'].values[i]
        for c in names:
            pass
        T=B.drop(columns='position_on_tape')
        for c in T.columns:
            v=T[c].values.astype(float); n=c.replace(own+'_','own_',1) if c.startswith(own) else c.replace(opp+'_','other_',1)
            F['since_entry.'+n]=v[i]-v[e]
        F['same_event_as_entry']=(ev[i]==ev[e]).astype(float)
        for c in Q.columns:
            if c.endswith(('moves','distance','since_start_ns')): F['run.'+(c.replace(own+'_','own_',1) if c.startswith(own) else c.replace(opp+'_','other_',1))]=pd.to_numeric(Q[c]).values[i]
        j=np.searchsorted(tp,bp); t=tape.received_time_ns.values
        F['ns_since_print_before']=t[j]-t[j-1]; F['ns_over_last_10_prints']=t[j]-t[np.maximum(j-10,0)]
        F['ticks_from_entry']=bp-ep; F['line20']=x.bail1_line20_value.astype(float).values*s; F['line60']=x.bail1_line60_value.astype(float).values*s
        F['best_steps_before']=x.bail1_best_steps_before.astype(float).fillna(0).values
        F['clock']=t[j].astype(float)
        y=x.went_on_steps_from_the_entry.astype(float).fillna(-99).values
        X=pd.DataFrame(F).astype(float); X=X[sorted(X.columns)]; cells.append((d,w,X,y))
        info.append((d,w,len(x),int((ev[i]==ev[e]).sum()),int((R.received_time_ns.values[i]==R.received_time_ns.values[e]).sum())))
print('day way breaks, broke inside the entry\'s own exchange event, same received ns'); print(info)
cols=list(cells[0][2].columns); assert all(list(c[2].columns)==cols for c in cells)
def unit(v): 
    v=v-v.mean(0); s=np.sqrt((v**2).sum(0)); s=np.where(s==0,np.inf,s); return v/s
def rk(X): X=np.where(np.isnan(X),np.nanmedian(X,0),X); return np.apply_along_axis(rankdata,0,np.nan_to_num(X))
for part in (False,True):
    Z=[]
    for d,w,X,y in cells:
        A=rk(X.values); r=rankdata(y)
        if part:   # time of day taken out, smoothly in rank
            k=rankdata(X.clock.values)/len(X); M=np.c_[np.ones(len(k)),k,k**2,k**3]+0; 
            A=A-M@np.linalg.lstsq(M,A,rcond=None)[0]; r=r-M@np.linalg.lstsq(M,r,rcond=None)[0]
        Z.append((unit(A),unit(r)))
    rho=np.array([A.T@r for A,r in Z]); same=np.abs(np.sign(rho).sum(0))==6; mn=np.abs(rho).min(0)*same
    nm=[];ns=[]
    for _ in range(S):
        q=np.array([A.T@np.roll(r,rng.integers(len(r)//10,len(r)*9//10)) for A,r in Z]); sm=np.abs(np.sign(q).sum(0))==6; ns.append(sm.sum()); nm.append((np.abs(q).min(0)*sm).max())
    print('== clock taken out' if part else '== as they stand','columns',len(cols),'same way in six',same.sum(),'slid middle/highest',np.median(ns),max(ns),'largest smallest',mn.max().round(3),'slid highest',max(nm).__round__(3))
    for k in np.argsort(-mn)[:16]: print('  %-42s %s'%(cols[k],' '.join('%+.3f'%v for v in rho[:,k])))
    pd.DataFrame(rho.T,index=cols,columns=[f'{d}_{w}' for d,w,*_ in cells]).to_csv(f'/home/claude/work/breaks_{"clockout" if part else "asis"}.csv')
