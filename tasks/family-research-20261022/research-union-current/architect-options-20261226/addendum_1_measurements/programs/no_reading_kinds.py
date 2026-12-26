# every saying of the kept half-hour run, its reason sorted into a kind by its own words; needs ids.npy and texts.zst (journal.py makes them)
import numpy as np,zstandard,io,orjson,collections,re,pandas as pd
P='/home/claude/data/run/'; T=[orjson.loads(l) for l in io.BufferedReader(zstandard.ZstdDecompressor().stream_reader(open(P+'texts.zst','rb')))]
a=np.load(P+'ids.npy'); n=np.bincount(a.ravel(),minlength=len(T)); C=collections.Counter()
def kind(r):
    if 'a measure, not a saying' in r: return 'a measure, says nothing by design'
    if re.search(r'is empty',r): return 'the data is empty at this tick'
    if re.search(r'is a trade of|no opening signal|no written close|only for its listed rules|were not both|was not (against|on)|no hump under way at the origin',r): return 'cannot apply to this trade, fixed when it opens'
    if re.search(r'has not been on the other side',r): return 'not yet'
    if re.search(r'is not with the trade while|does not speak',r): return 'its condition is not there at this tick'
    return 'other'
for t,c in zip(T,n):
    r=t.get('reason') or ''; C[(t['says'],kind(r) if t['says']=='no reading' else '',re.sub(r'\d+','#',r)[:150] if t['says']=='no reading' else '')]+=int(c)
D=pd.DataFrame([(*k,v) for k,v in C.items()],columns=['says','kind','reason_with_numbers_as_hash','sayings']).sort_values('sayings',ascending=False); assert D.sayings.sum()==26736898
D.to_csv('no_reading_kinds.csv',index=False); g=D.groupby(['says','kind']).sayings.sum(); print(g.to_string()); print((100*g/26736898).round(1).to_string()); print(D[D.kind=='other'].to_string())
# is "cannot apply" really fixed? per trade and piece: once said, is it said at every later tick
import pickle
j=pickle.load(open(P+'jr.pkl','rb')); tid=np.array([c[0] for c in j['calls']]); fx=np.array([t['says']=='no reading' and kind(t.get('reason') or '').startswith('cannot') for t in T])[a]
tot=mixed=0
o=np.argsort(tid,kind='stable'); b=np.r_[0,np.flatnonzero(np.diff(tid[o]))+1,len(o)]
for s,e in zip(b[:-1],b[1:]):
    m=fx[o[s:e]]; k=m.sum(0); tot+=(k>0).sum(); mixed+=((k>0)&(k<e-s)).sum()
print('trade-and-piece pairs that say it',tot,'of',845*58,'| where it is not said at every tick',mixed)
inv={v:k for k,v in j['trades'].items()}
for s,e in zip(b[:-1],b[1:]):
    r=o[s:e]; m=fx[r]; k=m.sum(0)
    for c in np.flatnonzero((k>0)&(k<e-s)): print(inv[tid[r[0]]],j['names'][c],'fixed at',int(k[c]),'of',e-s,'| words:',collections.Counter((T[i]['says'],re.sub(r'\d+','#',T[i].get('reason') or '')[:120]) for i in a[r,c]).most_common(3))
