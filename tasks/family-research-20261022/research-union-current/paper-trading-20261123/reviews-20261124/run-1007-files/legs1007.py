import sys,collections; sys.path.insert(0,"/home/user/out/r1007"); from lib1007 import *
for day in DAYS:
  D=T(day); L=[(m,j) for m,j in zip(D.M,D.mj.tolist()) if m["move"]=="trade leg" and j>=0]
  print(day,"legs ended",len(L),"end row action",dict(collections.Counter(D.words[D.act[j]][0] for _m,j in L)))
  g=collections.Counter()
  for m,j in L:
    s=1 if m["direction"]=="up" else -1
    for q,p in (("bid",D.bid),("ask",D.ask)):
      if j and NP not in (p[j],p[j-1]): d=(p[j]-p[j-1])*s; g[q,"steps on the end row: "+("back" if d<0 else "on" if d>0 else "none")]+=1
  print("  ",dict(g))
  for nm,q in (("run of the best bid",D.bid),("run of the best ask",D.ask)):
    c=collections.Counter()
    for m,j in zip(D.M,D.mj.tolist()):
      if m["move"]==nm and j>0: c["back" if (q[j]-q[j-1])*(1 if m["direction"]=="up" else -1)<0 else "not"]+=1
    print("  ",nm,"the quote's step on the end row",dict(c))
  for k in ("rule-CL14","rule-CL17","hump-on-trade"):
    f=D.placed(k); print("  ",k,"hump under way side",{d:dict(collections.Counter(f[f.direction==d].hump_end_side)) for d in ("up","down")})
