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
    same=(tm['end'][al].astype(np.float64)==m[al].astype(np.float64)); print('  rounding only: same double as the true time',int(same.sum()),'of',int(al.sum()),'column type',t.schema.field('end_received_time_ns').type)
    if ymd=='20231002':
        S=sorted({int(q['tape_received_ns']) for q in sig}); n=0;w=[]
        for x in S:
            k=np.flatnonzero(recv==x); 
            if len(k) and bad[k].any(): w.append((x,bad[k].tolist()))
        print('  real signal instants',len(S),'on the tape',int(np.isin(S,recv).sum()),'with a refused tick in the nanosecond',len(w),w[:8], 'questions',sum(int(q['tape_received_ns']) in {a for a,_ in w} for q in sig))
        print(json.dumps(sig[0]['lines'])[:300], [k for k in sig[0]['state']][:30])
    fs=glob.glob(root+'/afterwards/research-steps/research-steps-2*.parquet'); print('  standing.peak-lives columns',{len([c for c in pq.ParquetFile(f).schema_arrow.names if c.startswith('standing.peak-lives.')]) for f in fs})
