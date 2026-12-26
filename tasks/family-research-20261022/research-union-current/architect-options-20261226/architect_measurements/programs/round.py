# encode EVERY field of every hold line as changes only, write, read back from disk, rebuild each line, compare byte for byte
import gzip,orjson,json,zstandard,struct,time,sys,os,hashlib
P='/home/claude/data/run/'; t0=time.time()
def flat(r):
    o=[]
    for k,v in r.items():
        if k in ('entries','entry_readings'):
            o.append((k,len(v))); o+= [((k,i),e) for i,e in enumerate(v)]
        elif k in ('carried',) and isinstance(v,dict):
            o.append((k,'dict')); o+=[((k,a),b) for a,b in v.items()]
        else: o.append((k,v))
    return o
D=lambda x: json.dumps(x,separators=(',',':'),ensure_ascii=True)
if sys.argv[1]=='enc':
    uniq={}; last={}; n=0
    a=zstandard.ZstdCompressor(level=6).stream_writer(open(P+'full.changes.zst','wb')); b=zstandard.ZstdCompressor(level=6).stream_writer(open(P+'full.texts.zst','wb'))
    h=hashlib.sha256(); raw=0
    for ln in gzip.open(P+'holds.jsonl.gz','rb'):
        h.update(ln); raw+=len(ln)
        r=orjson.loads(ln); key=(r['trade_id'],r['rule']); p=last.get(key)
        cur={}; ch=[]
        items=flat(r)
        shape=orjson.dumps([k for k,_ in items])
        for k,v in [('#shape',None)]+items:
            x=shape if k=='#shape' else orjson.dumps(v)
            u=uniq.get(x)
            if u is None: u=uniq[x]=len(uniq); b.write(x+b'\n')
            cur[k]=u
            if p is None or p.get(k)!=u: ch.append((k,u))
        gone=[] if p is None else [k for k in p if k not in cur]
        last[key]=cur; a.write(orjson.dumps([key if p is None else list(last).index(key) if False else key[0]+'|'+key[1],[[k,u] for k,u in ch],gone])+b'\n'); n+=1
    a.close(); b.close(); print('enc',n,'raw',raw,'sha',h.hexdigest(),'uniq',len(uniq),'secs',time.time()-t0,os.path.getsize(P+'full.changes.zst'),os.path.getsize(P+'full.texts.zst'))
else:
    import io
    T=[l.rstrip(b'\n') for l in io.BufferedReader(zstandard.ZstdDecompressor().stream_reader(open(P+'full.texts.zst','rb')))]
    V=[orjson.loads(x) for x in T]
    h=hashlib.sha256(); last={}; n=bad=vb=0
    src=gzip.open(P+'holds.jsonl.gz','rb')
    tk=lambda k: tuple(k) if isinstance(k,list) else k
    for l in io.BufferedReader(zstandard.ZstdDecompressor().stream_reader(open(P+'full.changes.zst','rb')),1<<20):
        k,ch,gone=orjson.loads(l); k=k if isinstance(k,str) else '|'.join(k)
        c=last.setdefault(k,{})
        for g in gone: c.pop(tk(g),None)
        for a,u in ch: c[tk(a)]=u
        o={}
        for q in V[c['#shape']]:
            q=tk(q); v=V[c[q]]
            if isinstance(q,tuple):
                if isinstance(o[q[0]],list): o[q[0]].append(v)
                else: o[q[0]][q[1]]=v
            elif q in ('entries','entry_readings'): o[q]=[]
            elif q=='carried' and v=='dict': o[q]={}
            else: o[q]=v
        orig=src.readline(); n+=1
        if orjson.dumps(o)!=orjson.dumps(orjson.loads(orig)): bad+=1
        if n%200==1:
            vb+= (D(o)+'\n').encode()!=orig
    print('dec lines',n,'left in source',len(src.read(10)),'lines that differ',bad,'| byte-for-byte misses in 1-in-200 sample',vb,'secs',time.time()-t0)
