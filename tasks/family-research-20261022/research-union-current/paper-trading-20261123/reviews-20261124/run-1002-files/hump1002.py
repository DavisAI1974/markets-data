"""Reviewer 1002: the hump under way at the origin read by place on the tape (a hump begun or ended by a trade counts from that trade's own position), beside the file's reading by nanosecond."""
import sys,io,contextlib
day=sys.argv[1]
src=open("/home/user/out/r1002/count1002b.py").read(); a_,b_=src.split("RES={}\n",1); buf=io.StringIO()
with contextlib.redirect_stdout(buf): exec(a_)
tot=0
for kind,q in K.items():
    k,me=q["k"],q["me"]; o,J,X,N=ends(k,me,q.get("own")); h=X["hump"]
    j=np.searchsorted(hbk,o,"right")-1; hp=np.where((j>=0)&(heread[np.maximum(j,0)]>o),j,-1); d=np.nonzero(hp!=h)[0]
    side=np.where(h<0,0,hs[np.maximum(h,0)]); s2=np.where(hp<0,0,hs[np.maximum(hp,0)]); lost=lambda s:int((s!=ex[o]).sum())
    e2=np.where(hp<0,-1,hek[np.maximum(hp,0)])
    if len(d) or lost(side) or lost(s2): print(day,kind,"lines",len(k),"| hump by place differs from hump by nanosecond",len(d),"| its side is not the 20-second line's side on the origin's row: by nanosecond",lost(side),"by place",lost(s2))
    for i in d: 
        g=lambda z:"none" if z<0 else f"{H[z]['hump']} {H[z]['side']} began {pos[hbk[z]]} ended {'-' if hek[z]<0 else pos[hek[z]]}"
        w=lambda e:"none" if e<0 else "at/before origin" if e<=o[i] else f"bid {chgof(bid,me[i:i+1],o[i:i+1],np.array([e]))[0]} ask {chgof(ask,me[i:i+1],o[i:i+1],np.array([e]))[0]}"
        print("   start",pos[k[i]],"origin",pos[o[i]],"up" if me[i]>0 else "down","inside window" if settle[k[i]] else "","| file:",g(h[i]),"->",w(J["hump_end"][i]),"| by place:",g(hp[i]),"->",w(e2[i]))
