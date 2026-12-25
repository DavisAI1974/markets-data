"""Reviewer 992: own count from the stored rows. Does not import tools.decider. Gross; each trade day its own."""
import sys, glob, csv, collections, datetime as dt, pathlib
import numpy as np, pyarrow.parquet as pq
from root import tape
DAYS=("20231002","20231003","20231017"); NP=9223372036854775807
ROWS=pathlib.Path("/home/user/out/rows"); T1="/home/user/out/start/T1"; OUT="/home/user/out/cases/price/"
MK=(50,100,200,400,800)
EX=[f"mark_{m}" for m in MK]+["exit_state","exit_state_from_50","hold_state_ends"]
BASES=("before","start","after","event_end","after_event")
log=open("compare992.txt","w")
def say(*a):
    print(*a); print(*a,file=log); log.flush()
class Day: pass
def load(day):
    D=Day(); D.day=day; f=ROWS/day
    cols=["received_time_ns","best_bid","best_ask","exchange_event","action","side","in_settlement_window","what_happened"]
    ac={}; g=[]
    for at,v in tape.rows_for_calculations(f,dt.date(int(day[:4]),int(day[4:6]),int(day[6:])),cols):
        g.append((at,v[0],NP if v[1] is None else v[1],NP if v[2] is None else v[2],v[3],ac.setdefault((v[4],v[5]),len(ac)),bool(v[6]),ac.setdefault(v[7],len(ac))))
    a=np.array(g,np.int64); del g
    D.pos,D.at,D.bid,D.ask,D.ev,D.act,D.settle,D.what=a.T
    D.ac={v:k for k,v in ac.items()}; n=D.n=len(a)
    assert (np.diff(D.pos)>0).all()
    assert (np.diff(D.ev)>=0).all()
    D.evend=np.searchsorted(D.ev,D.ev,"right")-1
    u=np.unique(np.concatenate([D.bid,D.ask])); u=u[(u!=NP)&(u>0)]; D.step=int(np.gcd.reduce(np.diff(u)))
    lp=[];x=[];y=[]
    for p in sorted(glob.glob(str(f/f"calc-research_columns-{day}-part*.parquet"))):
        t=pq.read_table(p,columns=["position_on_tape","exhaustion_20s","dipole_60s"]); lp.append(t[0].to_numpy()); x.append(t[1].to_numpy(zero_copy_only=False)); y.append(t[2].to_numpy(zero_copy_only=False))
    lp=np.concatenate(lp); i=np.searchsorted(lp,D.pos); assert (lp[i]==D.pos).all()
    D.ex=np.nan_to_num(np.sign(np.concatenate(x).astype(float)[i])).astype(int); D.dp=np.nan_to_num(np.sign(np.concatenate(y).astype(float)[i])).astype(int)
    D.idx={}
    for me in (1,-1):
        h=(D.ex==me)&(D.dp==-me)
        D.idx[me]=(np.nonzero((D.ex==-me)&(D.dp==me))[0],np.nonzero(h)[0],np.nonzero(~h)[0])
    def key(p):
        d=np.zeros(n,int); ok=(p[1:]!=NP)&(p[:-1]!=NP); d[1:][ok]=np.sign(p[1:][ok]-p[:-1][ok]); return d
    D.db,D.da=key(D.bid),key(D.ask)
    D.like=D.act*100+(D.db+1)*10+D.da+1
    # range max/min tables for the furthest
    D.sp={}
    for s,p in (("bid",D.bid),("ask",D.ask)):
        for w,fill,fn in (("max",-NP,np.maximum),("min",NP,np.minimum)):
            b=np.where(p==NP,fill,p); T=[b]; j=1
            while 2*j<=n: T.append(fn(T[-1][:-j],T[-1][j:])); j*=2
            D.sp[s,w]=(T,fn)
    return D
def rng(D,s,w,a,b):
    T,fn=D.sp[s,w]; L=b-a+1; lev=np.floor(np.log2(L)).astype(int); r=np.empty(len(a),np.int64)
    for l in np.unique(lev):
        m=lev==l; r[m]=fn(T[l][a[m]],T[l][b[m]-(1<<l)+1])
    return r
def nxt(idx,k):
    i=np.searchsorted(idx,k); return np.where(i<len(idx),idx[np.minimum(i,len(idx)-1)],-1)
def exits(D,k,me,name):
    r=np.full(len(k),-1)
    if name[:4]=="mark":
        j=k+int(name[5:]); return np.where(j<D.n,j,-1)
    for m in (1,-1):
        q=me==m; e,h,nh=D.idx[m]; kk=k[q]
        if name=="exit_state": v=nxt(e,kk+1)
        elif name=="exit_state_from_50": v=nxt(e,kk+50)
        else:
            b=nxt(h,kk); v=np.where(b<0,-1,nxt(nh,np.maximum(b,0)+1))
        r[q]=v
    return r
def basetick(D,k,b):
    if b=="before": return k-1
    if b=="start": return k
    if b=="after": return np.where(k+1<D.n,k+1,-1)
    if b=="event_end": return D.evend[k]
    e=D.evend[k]+1; return np.where(e<D.n,e,-1)
NA=-999999
def change(D,s,me,b,j):
    p=D.bid if s=="bid" else D.ask
    ok=(b>=0)&(j>=0)&(j>=b)
    pb,pj=p[np.maximum(b,0)],p[np.maximum(j,0)]
    ok&=(pb!=NP)&(pj!=NP)
    return np.where(ok,((np.where(ok,pj,0)-np.where(ok,pb,0))*me)//D.step,NA)
def c3(v):
    v=v[v!=NA]; return int((v>0).sum()),int((v==0).sum()),int((v<0).sum())
def thin(k,j,n):
    keep=np.zeros(len(k),bool); last=-1
    for i in range(len(k)):
        if k[i]>=last:
            if i and last==k[i] and keep[i-1] and k[i-1]==k[i]: continue
            keep[i]=True; last=j[i] if j[i]>=0 else n+1
    return keep
def kinds(D):
    d=D.day; f=ROWS/d; out={}
    P=pq.read_table(f/"crypto-ng-tick"/f"crypto-ng-tick-program-trades-{d}.parquet").to_pylist()
    end=[(np.searchsorted(D.pos,r["end_position_on_tape"],"right")-1) if r["end_position_on_tape"] is not None else np.searchsorted(D.at,r["end_received_ns"],"right")-1 for r in P]
    out["program"]=dict(pos=[r["onset_position_on_tape"] for r in P],me=[1 if r["side"]=="buy" else -1 for r in P],end=np.array(end))
    D.P=P
    m=pq.read_table(f"{T1}/afterwards/research-moves-steps-{d}.parquet").to_pylist(); D.moves=m
    for mk in sorted({r["move_kind"] for r in m}):
        r1=[r for r in m if r["move_kind"]==mk]; r2=[r for r in r1 if r["second_step_position"] is not None]
        out["first: "+mk]=dict(pos=[r["first_step_position"] for r in r1],me=[1 if r["move_direction"]=="up" else -1 for r in r1],num=[r["move_number"] for r in r1])
        out["second: "+mk]=dict(pos=[r["second_step_position"] for r in r2],me=[1 if r["move_direction"]=="up" else -1 for r in r2],num=[r["move_number"] for r in r2])
    h=pq.read_table(f/"research-threads"/f"research-humps-{d}.parquet",columns=["hump","side","began_on","began_position"]).to_pylist(); D.humps=h
    h=[r for r in h if r["began_on"]=="a trade was received"]
    out["hump"]=dict(pos=[r["began_position"] for r in h],me=[1 if r["side"]=="buy" else -1 for r in h])
    ru=collections.OrderedDict()
    fs=sorted(glob.glob(str(f/"afterwards/rules-say"/f"calc-rules_say-{d}-part*.parquet")))
    names=[x for x in pq.read_schema(fs[0]).names if x.endswith("__fires")]; ru={x[:4]:([],[],[]) for x in names}; D.words={x[:4]:collections.Counter() for x in names}; D.armed={x[:4]:0 for x in names}; D.rulerows=0
    for p in fs:
        t=pq.read_table(p); q=t["position_on_tape"].to_numpy(); D.rulerows+=len(q)
        for x in names:
            w=t[x].to_numpy(zero_copy_only=False); D.words[x[:4]].update(w.tolist()); a=t[x[:4]+"__armed"].to_numpy(zero_copy_only=False); D.armed[x[:4]]+=int(sum(1 for z in a if z not in (None,"none")))
            for i in np.nonzero(w!="none")[0]:
                for s in ([1] if w[i]=="buy" else [-1] if w[i]=="sell" else [1,-1]):
                    ru[x[:4]][0].append(int(q[i])); ru[x[:4]][1].append(s); ru[x[:4]][2].append(w[i]=="buy+sell")
    for r,(p,m_,b) in ru.items(): out["rule "+r]=dict(pos=p,me=m_,both=np.array(b,bool))
    return out
def compare(D,K):
    """every line of the builder's files against this count (positions, changes, furthest)."""
    d=D.day; bad=collections.Counter(); seen=collections.Counter()
    def chk(name,k,me,get,end=None):
        for e in EX+(["program_end"] if end is not None else []):
            j=end if e=="program_end" else exits(D,k,me,e)
            mine=np.where(j>=0,D.pos[np.maximum(j,0)],NA); th=get(e+"_position_on_tape"); bad[name,"position"]+=int((mine!=th).sum()); seen[name]+=len(k)
            for s in ("bid","ask"):
                v=change(D,s,me,k,j); bad[name,"change"]+=int((v!=get(f"{e}_{s}_change")).sum())
                ok=v!=NA; hi=np.full(len(k),NA); lo=np.full(len(k),NA)
                if ok.any():
                    p=(D.bid if s=="bid" else D.ask)[k[ok]]; mx=(rng(D,s,"max",k[ok],j[ok])-p)//D.step; mn=(rng(D,s,"min",k[ok],j[ok])-p)//D.step
                    up=me[ok]>0; hi[ok]=np.where(up,mx,-mn); lo[ok]=np.where(up,-mn,mx)
                bad[name,"furthest"]+=int((hi!=get(f"{e}_{s}_furthest_with")).sum()+(lo!=get(f"{e}_{s}_furthest_against")).sum())
    B=list(csv.DictReader(open(OUT+f"research-cases-price-{d}.csv")))
    g=lambda c:np.array([NA if r[c]=="" else int(r[c]) for r in B])
    q=K["program"]; assert len(B)==len(q["k"]); assert (g("start_position_on_tape")==D.pos[q["k"]]).all()
    chk("program",q["k"],q["me"],g,q["end"])
    for fn,names in (("move-first-step",[x for x in K if x[:5]=="first"]),("move-second-step",[x for x in K if x[:6]=="second"]),("hump-start",["hump"]),("rule-opening",[x for x in K if x[:4]=="rule"])):
        t=pq.read_table(OUT+f"research-cases-starts-{fn}-{d}.parquet")
        lab=t["move_kind"].to_pylist() if fn[:4]=="move" else t["rule"].to_pylist() if fn[:4]=="rule" else ["hump"]*len(t); lab=np.array(lab,object)
        tot=0
        for x in names:
            m=np.nonzero(lab==x.split(": ")[-1].replace("rule ",""))[0]; q=K[x]; tot+=len(q["k"])
            if len(m)!=len(q["k"]): say(d,x,"LINES DIFFER",len(m),len(q["k"])); continue
            if not len(m): continue
            g=lambda c,m=m:t[c].fill_null(NA).to_numpy()[m]
            o1=np.lexsort((-q["me"],q["k"])); u=np.array([1 if z=="up" else -1 for z in np.array(t["direction"].to_pylist(),object)[m]]); sp=g("start_position_on_tape"); o2=np.lexsort((-u,sp))
            assert (sp[o2]==D.pos[q["k"][o1]]).all() and (u[o2]==q["me"][o1]).all(),x
            chk(fn,q["k"][o1],q["me"][o1],lambda c:g(c)[o2])
        say(d,fn,"lines in the file",len(t),"starts counted by me",tot)
    say(d,"compared line x exit:",dict(seen)); say(d,"differences:",{str(k):v for k,v in bad.items()})
W=csv.writer(open("counts992.csv","w")); W.writerow("day kind set direction exit side base with zero against none one_step_with one_step_against".split())
G=csv.writer(open("guard992.csv","w")); G.writerow("day kind set direction exit side base guard shift with zero against none".split())
O=csv.writer(open("thin992.csv","w")); O.writerow("day kind set direction exit side base starts left with zero against none".split())
for day in DAYS:
    D=load(day); K=kinds(D); say("=====",day,"ticks",D.n,"step",D.step,"no bid",int((D.bid==NP).sum()),"no ask",int((D.ask==NP).sum()),"rules rows",D.rulerows)
    for x,q in K.items():
        p=np.array(q["pos"],np.int64); q["me"]=np.array(q["me"],np.int64); k=np.searchsorted(D.pos,p) if len(p) else np.array([],int); assert (D.pos[k]==p).all(),x; q["k"]=k
    compare(D,K)
    say("humps began on:",dict(collections.Counter(r["began_on"] for r in D.humps))); say("moves:",dict(collections.Counter((r["move_kind"],r["second_step_position"] is not None) for r in D.moves)))
    say("rules words:",{r:dict(c) for r,c in D.words.items()}); say("rules armed ticks:",D.armed)
    for j in (50,200,800):
        for s in ("bid","ask"):
            k=np.arange(D.n-j); say("every tick,",s,"at +",j,"up/same/down",c3(change(D,s,np.ones(len(k),int),k,k+j)))
    # program starts: the trade itself
    tr={r["position_on_tape"]:r for r in pq.read_table(ROWS/day/"crypto-ng-tick"/f"crypto-ng-tick-tape-trades-{day}.parquet").to_pylist()}
    tu={r["turn"]:r for r in pq.read_table(ROWS/day/"crypto-ng-tick"/f"crypto-ng-tick-turns-{day}.parquet").to_pylist()}
    c=collections.Counter(); w=collections.Counter(); r0=collections.Counter(); tt=collections.Counter()
    sg=lambda v:"none" if v is None or v!=v else "buying" if v>0 else "selling" if v<0 else "zero"
    for i,r in enumerate(D.P):
        t=tr[r["onset_position_on_tape"]]; k=K["program"]["k"][i]; p=round(t["price"]*1e9); b,a=D.bid[k],D.ask[k]
        where="at bid" if p==b else "at ask" if p==a else "under bid" if p<b else "over ask" if p>a else "between"
        c[r["side"],"start trade is a",t["side"],where]+=1
        w[r["side"],"line before",sg(t["flow_20s_before"]),"line at",sg(t["flow_20s_at"])]+=1
        u=tu[r["turn"]]; tt[r["side"],"turn side",u["side"],"line at furthest",sg(u["lean_at_furthest"]),"at mark",sg(u["lean_at_mark"])]+=1
        b=[]
        K["program"].setdefault("line",[]).append(sg(t["flow_20s_at"]))
    for z in (c,w,tt): say(*[f"\n   {k}: {v}" for k,v in sorted(z.items())])
    for x,q in K.items():
        k,me=q["k"],q["me"]
        if not len(k): say(day,x,"no start"); continue
        say(day,x,"starts",len(k),"up",int((me>0).sum()),"settlement window",int(D.settle[k].sum()),"tick is the last of its event",int((D.evend[k]==k).sum()),"tick is",dict(collections.Counter(D.ac[z] for z in D.act[k].tolist()).most_common()),"ticks from start to event end, largest",int((D.evend[k]-k).max()),"distinct start ticks",len(np.unique(k)))
        sets={"all":np.ones(len(k),bool)}
        if "both" in q and q["both"].any(): sets["one way fires"]=~q["both"]; sets["both way fires"]=q["both"]
        if x=="program":
            L=np.array(q["line"]); same=np.where(me>0,"buying","selling"); sets["line at start on the trade's side"]=L==same; sets["line at start on the other side"]=(L!=same)&(L!="zero")&(L!="none")
        BT={b:basetick(D,k,b) for b in BASES}
        for e in EX+(["program_end"] if x=="program" else [])+["to_event_end"]:
            j=q["end"] if e=="program_end" else D.evend[k] if e=="to_event_end" else exits(D,k,me,e)
            for s in ("bid","ask"):
                for b in BASES:
                    if e=="to_event_end" and b not in("before","start"): continue
                    v=change(D,s,me,BT[b],j)
                    for sn,m in sets.items():
                        for dn,dv in (("up",1),("down",-1)):
                            z=v[m&(me==dv)]
                            if len(z): W.writerow([day,x,sn,dn,e,s,b,*c3(z),int((z==NA).sum()),int((z==1).sum()),int((z==-1).sum())])
            if e=="to_event_end": continue
            for sn,m in sets.items():
                if sn=="both way fires": continue
                for dn,dv in (("up",(1,)),("down",(-1,)),("either, one at a time",(1,-1))):
                    I=np.nonzero(m&np.isin(me,dv))[0]
                    if not len(I): continue
                    I=I[np.argsort(k[I],kind="stable")]; kp=I[thin(k[I],j[I],D.n)]
                    for s in ("bid","ask"):
                        for b in ("start","event_end"):
                            v=change(D,s,me,BT[b],j)
                            for d2,d2v in ((dn,dv),) if len(dv)==1 else (("up of either",(1,)),("down of either",(-1,))):
                                z=v[kp[np.isin(me[kp],d2v)]]; O.writerow([day,x,sn,d2,e,s,b,int(np.isin(me[I],d2v).sum()),len(z),*c3(z),int((z==NA).sum())])
        # guards
        for sh in (.25,.5,.75):
            moved=(k+int(D.n*sh))%D.n
            lk=np.empty(len(k),int)
            for z in np.unique(D.like[k]):
                pool=np.nonzero(D.like==z)[0]; mm=D.like[k]==z; lk[mm]=pool[(np.searchsorted(pool,k[mm])+int(len(pool)*sh))%len(pool)]
            for gn,g in (("ticks moved along",moved),("like ticks moved along",lk)):
                for e in EX:
                    j=exits(D,g,me,e)
                    for s in ("bid","ask"):
                        for b in ("start","event_end"):
                            v=change(D,s,me,basetick(D,g,b),j)
                            for sn,m in sets.items():
                                if sn=="both way fires" or sn[:4]=="line": continue
                                for dn,dv in (("up",1),("down",-1)):
                                    z=v[m&(me==dv)]
                                    if len(z): G.writerow([day,x,sn,dn,e,s,b,gn,sh,*c3(z),int((z==NA).sum())])
    # the program's starts against every OTHER trade of the same side on the tape (not a start)
    st=set(K["program"]["k"].tolist())
    for dn,me1,sd in (("up",1,"sell"),("down",-1,"buy")):
        kk=np.array([i for i in np.searchsorted(D.pos,[p for p,r in tr.items() if r["side"]==sd]).tolist() if i<D.n and i not in st])
        for e in EX:
            m1=np.full(len(kk),me1); j=exits(D,kk,m1,e)
            for s in ("bid","ask"):
                for b in ("start","event_end"):
                    z=change(D,s,m1,basetick(D,kk,b),j); G.writerow([day,"program","all",dn,e,s,b,"every other "+sd+" trade","",*c3(z),int((z==NA).sum())])
    del D,K
