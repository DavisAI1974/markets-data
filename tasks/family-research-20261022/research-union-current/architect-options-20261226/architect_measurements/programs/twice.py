import gzip,orjson,collections,time
P='/home/claude/data/run/'; t0=time.time()
H=gzip.open(P+'holds.jsonl.gz','rb'); by=collections.Counter(); cnt=collections.Counter(); same=diff=0; ex=None; parts=collections.Counter()
for ln in gzip.open(P+'events.jsonl.gz','rb'):
    i=ln.find(b'"kind":"'); k=ln[i+8:ln.find(b'"',i+8)].decode(); by[k]+=len(ln); cnt[k]+=1
    if k=='hold call':
        h=orjson.loads(H.readline()); e=orjson.loads(ln)
        if e['options']==h['entries'] and e['trade_id']==h['trade_id'] and e['received']==h['received']: same+=1
        else: diff+=1
        if cnt[k]%500==1:
            for a,b in e.items(): parts[a]+=len(orjson.dumps(b))
print(dict(by)); print(dict(cnt)); print('same options as holds line',same,'not',diff,'parts',parts.most_common(8),time.time()-t0)
