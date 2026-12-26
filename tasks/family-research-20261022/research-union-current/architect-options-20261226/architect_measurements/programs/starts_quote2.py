import numpy as np,pyarrow.parquet as pq,pandas as pd,glob,numba as nb
exec(open('/home/claude/work/starts.py').read().split("out=[]")[0])
@nb.njit
def reach(i,L,q,ends):
    # from the first row after the start's own event: highest quote above the entry quote before the quote, at the end of an event, stands below L
    n=len(i); r=np.zeros(n,np.int64); over=np.zeros(n,np.int64)
    for k in range(n):
        for j in range(i[k]+1,len(q)):
            if q[j]<=-10**8 or not ends[j]: continue
            if q[j]<L[k]:
                over[k]=L[k]-q[j]; break
            if q[j]-q[i[k]]>r[k]: r[k]=q[j]-q[i[k]]
    return r,over
out=[]
for d in ('20231002','20231003','20231017'):
    R=pd.concat([pq.read_table(f,columns=['best_bid','best_ask','position_on_tape','exchange_event']).to_pandas() for f in sorted(glob.glob(f'/home/claude/data/{d}/rows-{d}-part*.parquet'))])
    rp=R.position_on_tape.values; ev=R.exchange_event.values; last=np.searchsorted(ev,ev,side='right'); assert (np.diff(ev)>=0).all(); st=lambda v:(lambda f:np.where(np.isfinite(f)&(f>0)&(f<1e12),np.rint(np.nan_to_num(f)/1e6),-10**9).astype(np.int64))(v.astype(float))
    Bd,Ak=st(R.best_bid.values),st(R.best_ask.values); ends=np.r_[ev[1:]!=ev[:-1],True]; nxt=np.where(ends,np.arange(len(ev)),0); nxt=np.minimum.accumulate(np.where(ends,np.arange(len(ev)),len(ev))[::-1])[::-1]
    t=pq.read_table(f'/home/claude/data/{d}/tape.parquet'); pos=np.array(t['position_on_tape'],np.int64); P=np.rint(np.array(t['price'],float)*1000).astype(np.int64)
    c=pq.read_table(f'/home/claude/data/{d}/research-swing-candidates-{d}.parquet',columns=['candidate','direction','print_position_on_tape']).to_pandas(); c=c[c.candidate=='a new price']
    for w in ('up','down'):
        p=P if w=='up' else -P; q=Bd if w=='up' else np.where(Ak==-10**9,-10**9,-Ak)
        ix=np.searchsorted(pos,c[c.direction==w].print_position_on_tape.astype('int64').values)
        V={k:[] for k in ('low','bounce','higher low, bail under the first low','higher low, bail under the higher low','back over after a break')}
        for i in ix:
            V['low'].append((i,p[i],walk(p,i,p[i],i)[2])); r=starts(p,i)
            for k,a,b in (('bounce',0,1),('higher low, bail under the first low',1,1),('higher low, bail under the higher low',1,2),('back over after a break',2,1)):
                if r[a,0]>=0: V[k].append((r[a,0],r[a,b],walk(p,i,r[a,b],r[a,0])[2]))
        for k,v in V.items():
            v=np.array(v); i=np.minimum(last[np.searchsorted(rp,pos[v[:,0]])],len(rp)-1); i=nxt[i]; e=np.where(v[:,2]<len(pos),np.searchsorted(rp,pos[np.minimum(v[:,2],len(pos)-1)]),len(rp)); g=q[i]>-10**8; room=q[i]-v[:,1]+1; (r,over)=reach(i,v[:,1],q,ends); u=g&(room>=1)
            o=dict(day=d,way=w,start=k,starts=len(v),quote_at_or_above_the_bail_level=int(u.sum()),bail_1_below=int((over[u]==1).sum()),bail_2up_below=int((over[u]>1).sum()),room_1=int((room[u]==1).sum()),room_2=int((room[u]==2).sum()),room_3up=int((room[u]>2).sum()))
            for m in (1,2,5,10,20): o[f'reach{m}']=int((r[u]>=m).sum()); o[f'ref{m}']=round(float((room[u]/(room[u]+m)).sum()))
            out.append(o)
df=pd.DataFrame(out); df.to_csv('/home/claude/work/starts_at_the_quote_after_the_event.csv',index=False); pd.set_option('display.width',250); print(df.sort_values('start',kind='stable').to_string(index=False))
