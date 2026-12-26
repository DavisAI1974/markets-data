import numpy as np,pyarrow.parquet as pq,pandas as pd,numba as nb,json
@nb.njit
def walk(p,i0,room_level,start):
    # from print index start (entry), long: best above entry before a print below room_level
    e=p[start]; b=0
    for j in range(start+1,len(p)):
        if p[j]<room_level: return b,1,j
        if p[j]-e>b: b=p[j]-e
    return b,0,len(p)
@nb.njit
def starts(p,i0):
    low=p[i0]; n=len(p); r=-np.ones((3,3),np.int64) # rows: bounce, higher low, reclaim : (index, level, alt level)
    hi=low; pull=0; L2=0; j=i0+1
    while j<n and p[j]>=low:
        if p[j]>low and r[0,0]<0: r[0,0]=j; r[0,1]=low
        if p[j]>hi:
            if pull and L2>low and r[1,0]<0: r[1,0]=j; r[1,1]=low; r[1,2]=L2
            hi=p[j]; pull=0; L2=0
            if r[1,0]>=0: break
        elif p[j]<hi:
            if not pull or p[j]<L2: L2=p[j]
            pull=1
        j+=1
    while j<n and p[j]>=low: j+=1
    if j<n:
        deep=p[j]; j+=1
        while j<n and p[j]<low:
            deep=min(deep,p[j]); j+=1
        if j<n: r[2,0]=j; r[2,1]=deep
    return r
out=[]
for d in ('20231002','20231003','20231017'):
    t=pq.read_table(f'/home/claude/data/{d}/tape.parquet'); 
    if d=='20231002': print(t.column_names,t.num_rows)
    pos=np.array(t['position_on_tape'],np.int64); P=np.rint(np.array(t['price'],float)*1000).astype(np.int64); at=np.array(t['received_time_ns'],np.int64)
    c=pq.read_table(f'/home/claude/data/{d}/research-swing-candidates-{d}.parquet',columns=['candidate','direction','print_position_on_tape','low_price']).to_pandas(); c=c[c.candidate=='a new price']
    for w in ('up','down'):
        p=P if w=='up' else -P
        cp=c[c.direction==w].print_position_on_tape.astype('int64').values; ix=np.searchsorted(pos,cp); assert (pos[ix]==cp).all(); assert (P[ix]==np.rint(c[c.direction==w].low_price.astype(float)*1000).astype(int)).all()
        R={k:[] for k in ('low','bounce','higher low, bail under the first low','higher low, bail under the higher low','back over after a break')}
        for i in ix:
            b=walk(p,i,p[i],i); R['low'].append((1,b[0],i))
            r=starts(p,i)
            if r[0,0]>=0: b=walk(p,i,r[0,1],r[0,0]); R['bounce'].append((p[r[0,0]]-r[0,1]+1,b[0],r[0,0]))
            if r[1,0]>=0:
                b=walk(p,i,r[1,1],r[1,0]); R['higher low, bail under the first low'].append((p[r[1,0]]-r[1,1]+1,b[0],r[1,0]))
                b=walk(p,i,r[1,2],r[1,0]); R['higher low, bail under the higher low'].append((p[r[1,0]]-r[1,2]+1,b[0],r[1,0]))
            if r[2,0]>=0: b=walk(p,i,r[2,1],r[2,0]); R['back over after a break'].append((p[r[2,0]]-r[2,1]+1,b[0],r[2,0]))
        for k,v in R.items():
            v=np.array(v); room,best=v[:,0],v[:,1]
            o=dict(day=d,way=w,start=k,lows=len(ix),starts=len(v),distinct_start_prints=len(np.unique(v[:,2])),room_1=int((room==1).sum()),room_2=int((room==2).sum()),room_3=int((room==3).sum()),room_4to9=int(((room>=4)&(room<10)).sum()),room_10up=int((room>=10).sum()))
            for q in (1,2,5,10,20): o[f'reach{q}']=int((best>=q).sum()); o[f'ref{q}']=round(float((room/(room+q)).sum()))
            out.append(o)
df=pd.DataFrame(out); df.to_csv('/home/claude/work/starts.csv',index=False); pd.set_option('display.width',250); print(df.to_string())
