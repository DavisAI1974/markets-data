import gzip,json,time,itertools,zlib
P='/home/claude/data/run/'
H=[l for l in itertools.islice(gzip.open(P+'holds.jsonl.gz','rb'),200000,200400)]
E=[l for l in itertools.islice(gzip.open(P+'events.jsonl.gz','rb'),400000,401200) if b'"kind":"hold call"' in l][:400]
for n,L in (('holds line',H),('events hold line',E)):
    O=[json.loads(x) for x in L]; t=time.perf_counter(); S=[json.dumps(o,separators=(',',':')).encode() for o in O]; a=time.perf_counter(); c=zlib.compressobj(6); z=sum(len(c.compress(s)) for s in S); b=time.perf_counter()
    print(n,len(L),'bytes each',sum(map(len,S))//len(S),'json ms each',round((a-t)/len(L)*1e3,3),'gzip-6 ms each',round((b-a)/len(L)*1e3,3))
