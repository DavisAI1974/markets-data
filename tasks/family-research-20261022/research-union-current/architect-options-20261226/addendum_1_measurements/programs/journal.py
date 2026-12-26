import gzip,orjson,numpy as np,collections,pickle,zstandard,array,time,sys
P='/home/claude/data/run/'
t0=time.time()
f=gzip.open(P+'holds.jsonl.gz','rb')
names=None; uniq={}; last={}; calls=[]; ids=array.array('I')
says_ch=None; full_ch=None; tick_sets=None; cur=None; tick_dist=None; first=None; share_calls=0
trades={}; nbytes=0; extra=0
out=open(P+'changes.bin.zst','wb'); cz=zstandard.ZstdCompressor(level=6).stream_writer(out)
raw_changes=0; uf=open(P+'texts.zst','wb'); uz=zstandard.ZstdCompressor(level=6).stream_writer(uf); ubytes=0
lsays={}; order_bad=0
for ln in f:
    nbytes+=len(ln); r=orjson.loads(ln); E=r['entries']
    nm=tuple(e['name'] for e in E)
    if names is None:
        names=nm; n=len(nm); says_ch=np.zeros(n,int); full_ch=np.zeros(n,int); tick_dist=np.zeros(n,int); tick_sets=[set() for _ in range(n)]; seen=[set() for _ in range(n)]
    if nm!=names: order_bad+=1; print('names differ'); break
    pos=r['position']
    if pos!=cur:
        for i,s in enumerate(tick_sets): tick_dist[i]+=len(s); s.clear()
        cur=pos
    tid=trades.setdefault((r['trade_id'],r['rule']),len(trades))
    row=[]
    for e in E:
        b=orjson.dumps(e); k=uniq.get(b)
        if k is None:
            k=uniq[b]=len(uniq); uz.write(b+b'\n'); ubytes+=len(b)+1
        row.append(k)
    sy=[e['says'] for e in E]
    p=last.get(tid); ps=lsays.get(tid)
    ch=[]
    for i,k in enumerate(row):
        tick_sets[i].add(k)
        if p is None or p[i]!=k: full_ch[i]+=1; ch.append(i); ch.append(k)
        if ps is None or ps[i]!=sy[i]: says_ch[i]+=1
    last[tid]=row; lsays[tid]=sy; ids.extend(row)
    h=np.array([tid,pos,r['received']&0xffffffff,r['received']>>32,len(ch)//2]+ch,dtype=np.uint32).tobytes(); raw_changes+=len(h); cz.write(h)
    calls.append((tid,pos,r['received']))
for i,s in enumerate(tick_sets): tick_dist[i]+=len(s)
cz.close(); uz.close()
a=np.frombuffer(ids,dtype=np.uint32).reshape(-1,len(names)); np.save(P+'ids.npy',a)
pickle.dump(dict(names=names,says_ch=says_ch,full_ch=full_ch,tick_dist=tick_dist,calls=calls,trades=trades,nbytes=nbytes,ubytes=ubytes,raw_changes=raw_changes,n_uniq=len(uniq)),open(P+'jr.pkl','wb'))
print('secs',time.time()-t0,'lines',len(calls),'bytes',nbytes,'uniq',len(uniq),'uniq bytes',ubytes,'raw change bytes',raw_changes,'says changes',says_ch.sum(),'full changes',full_ch.sum(),'entries',a.size)
del uniq
