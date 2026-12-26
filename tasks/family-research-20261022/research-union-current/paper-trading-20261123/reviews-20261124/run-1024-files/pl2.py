import numpy as np, pyarrow.parquet as pq, glob, json, gzip, collections, tarfile
B='/home/user/markets-data/tasks/family-research-20261022/research-union-current/paper-trading-20261123/trials-20261129/'
sig=[]
tf=tarfile.open(glob.glob(B+'*89be2*/decider-mailbox.tar.gz')[0],'r|gz')
for m in tf:
    if m.name.endswith('question.json'):
        q=json.load(tf.extractfile(m)); r=q.get('question',q); sig.append(r)
print('questions',len(sig),list(sig[0])[:30])
def find(o,k):
    if isinstance(o,dict):
        for a,b in o.items():
            if a==k and isinstance(b,(int,float)): return b
        for b in o.values():
            v=find(b,k)
            if v is not None: return v
for ymd in ('20231002','20231003','20231017'):
    root=f'/home/user/out/rows/{ymd}'
    pos=[];recv=[]
    for f in sorted(glob.glob(root+'/rows-*.parquet')):
        t=pq.read_table(f,columns=['position_on_tape','received_time_ns','row_label']); k=np.array(t.column(2).to_pylist())=='trade day'
        pos.append(t.column(0).to_numpy()[k]); recv.append(t.column(1).to_numpy()[k])
    pos=np.concatenate(pos);recv=np.concatenate(recv); o=np.argsort(pos); pos=pos[o];recv=recv[o]
    t=pq.read_table(sorted(glob.glob(root+'/**/peak-lives*.parquet',recursive=True))[0]); d={c:t.column(c).to_pandas().to_numpy() for c in t.column_names if 'position' in c or 'received' in c or c=='kind'}
    kp=d['known_position'].astype(float);ep=d['end_position'].astype(float); ok=~(np.isnan(kp)|np.isnan(ep)); kp=np.where(ok,kp,0).astype(np.int64);ep=np.where(ok,ep,0).astype(np.int64)
    pl=np.maximum(kp,ep); ix=np.clip(np.searchsorted(pos,pl),0,len(pos)-1); ok&=pos[ix]==pl; m=recv[ix]
    tm={c:np.nan_to_num(d[c+'_received_time_ns'].astype(np.float64) if d[c+'_received_time_ns'].dtype.kind=='f' else d[c+'_received_time_ns'],nan=0).astype(np.int64) for c in ('begin','high','known','end')}
    big=np.max(np.stack(list(tm.values())),0); al=ok&(big>m)
    print(ymd,'peaks placed',int(ok.sum()),'whose own stored time is AFTER the true time of the tick they are placed at',int(al.sum()),'max ns',int((big-m)[al].max()),{c:int((ok&(v>m)).sum()) for c,v in tm.items()}, collections.Counter(d['kind'][al].tolist()))
    # ticks at which some such row is newly placed while recv equals: ticks p>=place of same nanosecond
    bad=np.zeros(len(pos),bool)
    for i in np.flatnonzero(al): bad[ix[i]:np.searchsorted(recv,m[i],'right')]=True
    print('  ticks at which the leak check would refuse (a row of peak-lives placed at this nanosecond, own time after it)',int(bad.sum()),'of',len(pos))
    if ymd=='20231002':
        P=np.array([[find(q,'received_time_ns') or find(q,'moment_ns') or -1,find(q,'position_on_tape') or find(q,'moment_position') or -1] for q in sig],dtype=np.int64); print('  sample',P[:3].tolist())
        j=np.searchsorted(pos,P[:,1]); j=np.clip(j,0,len(pos)-1); g=pos[j]==P[:,1]
        print('  real signals on the tape',int(g.sum()),'of these refused',int(bad[j[g]].sum()), 'time agrees',int((recv[j[g]]==P[g,0]).sum()))
    # program starts/ends as ticks
    g=glob.glob(root+f'/**/crypto-ng-tick-program-trades-{ymd}*.parquet',recursive=True)
    if g:
        x=pq.read_table(g[0]).column('onset_position_on_tape').to_numpy(); j=np.searchsorted(pos,x); print('  program starts',len(x),'refused at',int(bad[j].sum()))
    # STANDING: open (known time, known place), close (rounded end, end place)
    def place(when,p):
        a=np.searchsorted(recv,when,'left');b=np.searchsorted(recv,when,'right'); return np.clip(np.searchsorted(pos,p,'left'),a,b)
    op=place(tm['known'],kp); cl=place(tm['end'],ep); tr=np.searchsorted(pos,ep,'left')
    s=ok&(tr>op)
    e=s&(cl<tr); l=s&(cl>tr)
    print('  standing peaks',int(s.sum()),'close EARLY',int(e.sum()),'ticks',int((tr-np.maximum(cl,op))[e].sum()),'max places',int((pos[tr]-pos[np.minimum(cl,len(pos)-1)])[e].max(initial=0)),'close LATE',int(l.sum()),'ticks',int((cl-tr)[l].sum()),'late in a later nanosecond than the end',int((l&(recv[np.minimum(cl,len(recv)-1)]!=recv[np.minimum(tr,len(recv)-1)])).sum()))
    late_end=l
    fs=sorted(glob.glob(root+'/afterwards/research-steps/research-steps-2*.parquet'))
    fs=[f for f in fs if 'standing.peak-lives.known_position' in pq.ParquetFile(f).schema_arrow.names]
    st=pq.read_table(fs,columns=['step_line.known_position','standing.peak-lives.known_position'])
    sp=st.column(0).to_numpy(zero_copy_only=False); L=st.column(1).to_pylist(); sj=np.searchsorted(pos,sp.astype(np.int64))
    wrongE=wrongL=0;exE=[];exL=[];cE=set();cL=set()
    for i in np.flatnonzero(e):
        for r in np.flatnonzero((sj>=max(cl[i],op[i]))&(sj<tr[i])): wrongE+=1;cE.add(int(r)); len(exE)<2 and exE.append((int(i),int(sp[r]),int(ep[i])))
    for i in np.flatnonzero(l):
        for r in np.flatnonzero((sj>=tr[i])&(sj<cl[i])): 
            wrongL+=1;cL.add(int(r)); len(exL)<2 and exL.append((int(i),int(sp[r]),int(ep[i]),int(kp[i]) in [int(z) for z in (L[r] or [])]))
    print('  research steps',len(sp),'step rows missing a peak that still stands',len(cE),wrongE,exE,'| step rows holding a peak that has ended',len(cL),wrongL,exL)
