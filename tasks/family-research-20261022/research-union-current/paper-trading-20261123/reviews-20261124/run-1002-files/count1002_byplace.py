"""THE HUMP UNDER WAY READ BY PLACE ON THE TAPE: the differences this prints are the lines the reading by nanosecond has otherwise. Reviewer 1002: own count from the stored rows of every line, every table line and every guard line of builder 993's points 1 to 3. Imports root.tape (the gate) only; nothing of tools.decider.
One trade day a call. Gross; each trade day its own; nothing pooled."""
import sys, glob, csv, collections, datetime as dt, pathlib, bisect
import numpy as np, pyarrow.parquet as pq
from root import tape
day=sys.argv[1]; assert day in ("20231002","20231003","20231017")
NP=9223372036854775807; ROWS=pathlib.Path("/home/user/out/rows")/day; T1=pathlib.Path("/home/user/out/start/T1/afterwards"); OUT=pathlib.Path("/home/user/out/ends")
ac={}; g=[]
for at,v in tape.rows_for_calculations(ROWS,dt.date(int(day[:4]),int(day[4:6]),int(day[6:])),["received_time_ns","best_bid","best_ask","best_bid_size","best_ask_size","exchange_event","in_settlement_window","action","side"]):
    g.append((at,v[0],*[NP if x is None else x for x in v[1:5]],v[5],int(bool(v[6])),ac.setdefault((v[7],v[8]),len(ac))))
a=np.array(g,np.int64); del g
pos,at,bid,ask,bsz,asz,ev,settle,act=a.T; settle=settle.astype(bool); n=len(pos); words={v:k for k,v in ac.items()}
chg=np.nonzero(ev[1:]!=ev[:-1])[0]; last=np.append(chg,n-1); evend=last[np.searchsorted(last,np.arange(n))]
u=np.unique(np.concatenate([bid,ask])); u=u[(u!=NP)&(u>0)]; step=int(np.gcd.reduce(np.diff(u)))
print(day,"ticks",n,"step",step,"negative steps of received time between ticks",int((np.diff(at)<0).sum()))
lp=[];x=[];y=[]
for p in sorted(glob.glob(str(ROWS/f"calc-research_columns-{day}-part*.parquet"))):
    t=pq.read_table(p,columns=["position_on_tape","exhaustion_20s","dipole_60s"]); lp.append(t[0].to_numpy()); x.append(t[1].to_numpy(zero_copy_only=False)); y.append(t[2].to_numpy(zero_copy_only=False))
lp=np.concatenate(lp); i=np.searchsorted(lp,pos); assert (lp[i]==pos).all()
exr,dpr=np.concatenate(x).astype(float)[i],np.concatenate(y).astype(float)[i]
sg=lambda z:np.where(np.isnan(z),0,np.where(z>0,1,np.where(z<0,-1,0)))
ex,dp=sg(exr),sg(dpr)
trd=pq.read_table(ROWS/"crypto-ng-tick"/f"crypto-ng-tick-tape-trades-{day}.parquet",columns=["position_on_tape","side"]); tpos=trd[0].to_numpy(); tside=np.array(trd[1].to_pylist(),object)
istrade=np.array([words[int(q)][0] for q in range(len(words))],object)[act]=="trade"
print("actions",collections.Counter(np.array([str(words[q]) for q in range(len(words))],object)[act].tolist()))
def tick(p):
    p=np.asarray(p,np.int64); j=np.searchsorted(pos,p); assert (pos[j]==p).all(); return j
# next tick after k at which a mask holds
def nextof(mask):
    idx=np.nonzero(mask)[0]
    def f(k):
        i=np.searchsorted(idx,k); return np.where(i<len(idx),idx[np.minimum(i,len(idx)-1)] if len(idx) else -1,-1)
    return f
ST={}
for me in (1,-1):
    e=(ex==-me)&(dp==me); h=(ex==me)&(dp==-me); b=e.copy(); b[1:]&=~e[:-1]
    ST[me]=dict(e=e,h=h,fe=nextof(e),fb=nextof(b),fh=nextof(h),fnh=nextof(~h))
H=pq.read_table(ROWS/"research-threads"/f"research-humps-{day}.parquet",columns=["hump","side","began_on","began_received_ns","began_position","ended_on","ended_received_ns"]).to_pylist()
HT=pq.read_table(T1/f"research-humps-on-the-tape-{day}.parquet").to_pylist(); L20=pq.read_table(ROWS/"crypto-ng-tick"/f"crypto-ng-tick-line-20s-{day}.parquet"); L60=pq.read_table(ROWS/"crypto-ng-tick"/f"crypto-ng-tick-lean-60s-{day}.parquet")
l20pos=L20["position_on_tape"].to_pylist(); l20read=L20["read"].to_pylist(); rd={r:i for i,r in enumerate(l20read)}
hb=np.array([h["began_received_ns"] for h in H]); he=np.array([NP if h["ended_received_ns"] is None else h["ended_received_ns"] for h in H]); hs=np.array([1 if h["side"]=="buy" else -1 for h in H])
ON="a trade was received"
hbk=np.array([tick(h["began_position"])[()] if h["began_on"]==ON else np.searchsorted(at,h["began_received_ns"]) for h in H])   # first tick at which the hump can be read
hek=np.empty(len(H),np.int64); heread=np.empty(len(H),np.int64)                                                                # heread: first tick at which it is known to be over
for i,(h,p) in enumerate(zip(H,HT)):
    assert h["hump"]==p["hump"]
    if h["ended_received_ns"] is None: hek[i]=-1; heread[i]=n; continue
    if h["ended_on"]==ON: q=l20pos[rd[p["end_read"]]]; hek[i]=heread[i]=tick(q)[()]
    else: hek[i]=np.searchsorted(at,h["ended_received_ns"],"right")-1; heread[i]=np.searchsorted(at,h["ended_received_ns"])
M=pq.read_table(ROWS/"research-threads"/f"research-moves-{day}.parquet",columns=["move","direction","first_step_position","end_position"]).to_pylist()
MK={"leg_end":"trade leg","bid_run_end":"run of the best bid","ask_run_end":"run of the best ask"}
mend=np.array([-1 if m["end_position"] is None else tick(m["end_position"])[()] for m in M]); mdir=np.array([1 if m["direction"]=="up" else -1 for m in M])
MV={}
for e,full in MK.items():
    r=np.array([i for i,m in enumerate(M) if m["move"]==full]); r=r[np.argsort([M[i]["first_step_position"] for i in r],kind="stable")]
    MV[e]=(r,np.array([M[i]["first_step_position"] for i in r]),np.array([NP if M[i]["end_position"] is None else M[i]["end_position"] for i in r]))
P=pq.read_table(ROWS/"crypto-ng-tick"/f"crypto-ng-tick-program-trades-{day}.parquet").to_pylist()
pend=np.array([np.searchsorted(pos,r["end_position_on_tape"],"right")-1 if r["end_position_on_tape"] is not None else np.searchsorted(at,r["end_received_ns"],"right")-1 for r in P])
# ---------------------------------------------------------------- the starts, from their own sources
K={}
def put(name,p,me,**more):
    p=np.array(p,np.int64); me=np.array(me,np.int64); o=np.argsort(p,kind="stable"); K[name]=dict(k=tick(p[o]),me=me[o],**{c:np.array(v,object)[o] for c,v in more.items()})
put("program",[r["onset_position_on_tape"] for r in P],[1 if r["side"]=="buy" else -1 for r in P],row=list(range(len(P))))
S=pq.read_table(T1/f"research-moves-steps-{day}.parquet",columns=["move_number","move_kind","move_direction","first_step_position","second_step_position"]).to_pylist()
for s,full in (("bid-run","run of the best bid"),("ask-run","run of the best ask"),("leg","trade leg")):
    for w in ("first","second"):
        r=[m for m in S if m["move_kind"]==full and m[w+"_step_position"] is not None]
        put(f"{s}-{w}-step",[m[w+"_step_position"] for m in r],[1 if m["move_direction"]=="up" else -1 for m in r],own=[m["move_number"] for m in r])
R=collections.OrderedDict()
for f in sorted(glob.glob(str(ROWS/"afterwards/rules-say"/f"calc-rules_say-{day}-part*.parquet"))):
    t=pq.read_table(f); q=t["position_on_tape"].to_numpy()
    for c in [c for c in t.column_names if c.endswith("__fires")]:
        z=R.setdefault("rule-"+c[:4],([],[])); w=t[c].to_pylist()
        for i,s in enumerate(w):
            if s!="none":
                for m in {"buy":(1,),"sell":(-1,),"buy+sell":(1,-1)}[s]: z[0].append(int(q[i])); z[1].append(m)
for r,(p,m) in R.items(): put(r,p,m)
i=[j for j,h in enumerate(H) if h["began_on"]==ON]; put("hump-on-trade",pos[hbk[i]],hs[i],hump=i)
i=[j for j,h in enumerate(H) if h["began_on"]!=ON]; put("hump-no-trade",pos[hbk[i]],hs[i],hump=i)
ENDS=["exit_state","exit_state_begins","hold_state_end","hump_end","leg_end","bid_run_end","ask_run_end"]
def ends(k,me,own=None):
    o=evend[k]; J={}; X={}
    for e in ENDS: J[e]=np.full(len(k),-1)
    hb0=np.full(len(k),-1)
    for m in (1,-1):
        q=me==m; s=ST[m]; oo=o[q]; J["exit_state"][q]=s["fe"](oo+1); J["exit_state_begins"][q]=s["fb"](oo+1)
        b=s["fh"](oo); hb0[q]=b; J["hold_state_end"][q]=np.where(b<0,-1,s["fnh"](np.maximum(b,0)+1))
    X["hold_began"]=hb0
    j=np.searchsorted(hbk,o,"right")-1; ok=(j>=0)&(heread[np.maximum(j,0)]>o); j=np.where(ok,j,-1); X["hump"]=j; J["hump_end"]=np.where(j<0,-1,hek[np.maximum(j,0)])
    N={"hump_end":j<0}
    for e in MK:
        r,f,z=MV[e]; j=np.searchsorted(f,pos[o],"right")-1; ok=(j>=0)&(pos[o]<z[np.maximum(j,0)]); row=np.where(ok,r[np.maximum(j,0)],-1)
        if own is not None and M[own[0]]["move"]==MK[e]: row=own.astype(np.int64)
        X[e]=row; J[e]=np.where(row<0,-1,mend[np.maximum(row,0)]); N[e]=row<0
    return o,J,X,N
NA=-999999
def chgof(p,me,o,j):
    ok=(p[o]!=NP)&(p[j]!=NP); return np.where(ok,(np.where(ok,p[j],0)-np.where(ok,p[o],0))*me//step,NA)
def sparse(p,fill,fn):
    T=[np.where(p==NP,fill,p)]; j=1
    while 2*j<=n: T.append(fn(T[-1][:-j],T[-1][j:])); j*=2
    return T
SP={(s,w):(sparse(p,-NP if w=="mx" else NP,fn),fn) for s,p in (("bid",bid),("ask",ask)) for w,fn in (("mx",np.maximum),("mn",np.minimum))}
def rng(s,w,a,b):
    T,fn=SP[s,w]; lev=np.floor(np.log2(b-a+1)).astype(int); r=np.empty(len(a),np.int64)
    for l in np.unique(lev): m=lev==l; r[m]=fn(T[l][a[m]],T[l][b[m]-(1<<l)+1])
    return r
bad=collections.Counter(); cmp_=collections.Counter(); show=[]
def eq(kind,col,mine,theirs):
    cmp_[col if kind is None else "cells"]+=len(mine); d=int(sum(1 for a,b in zip(mine,theirs) if a!=b))
    if d: bad[kind,col]+=d; show.append((kind,col,d,next((i,a,b) for i,(a,b) in enumerate(zip(mine,theirs)) if a!=b)))
tr=lambda v,ok:[a if q else None for a,q in zip(v.tolist(),ok.tolist())]
wd=lambda v,me:["no reading" if z!=z else "none" if z==0 else "own" if (z>0)==(m>0) else "other" for z,m in zip(v.tolist(),me.tolist())]
SAY={"own":"with the trade","other":"against the trade","none":"zero","no reading":"no reading"}
l20at=L20["moment_received_ns"].to_numpy(); l60at=L60["moment_received_ns"].to_numpy(); l60pos=L60["position_on_tape"].to_pylist(); l20b=L20["bought"].to_pylist(); l20s=L20["sold"].to_pylist(); l60f=L60["flow"].to_pylist()
def lastread(A,PP,k,upto):
    j=int(np.searchsorted(A,at[k]))-1; q=j+1
    while q<len(A) and A[q]==at[k]:
        if PP[q] is not None and PP[q]<=upto: j=q
        q+=1
    return j
def place(vals,v):   # vals sorted, v not in; place last among ties
    N_=len(vals)+1; pl=bisect.bisect_right(vals,v)+1; t=N_//3
    return "few" if pl<=t else "many" if pl>N_-t else "middle"
RES={}
pk=np.array(tick([r["onset_position_on_tape"] for r in P])); pstrict=[]
for k in pk: j=lastread(l20at,l20pos,int(k),int(pos[k])); pstrict.append(l20b[j]+l20s[j])
pc=pq.read_table(ROWS/"afterwards/combine"/f"research-combine-pieces-{day}.parquet"); fc=[c for c in pc.column_names if c.startswith("trades in the last 20 seconds at the start read") and c.endswith("(figure)")]; assert len(fc)==1,fc
pstored=pc[fc[0]].to_pylist(); print("program: stored speed figure differs from the figure strictly known at the tick",sum(a!=b for a,b in zip(pstored,pstrict)),"of",len(P))
order=np.argsort(pk,kind="stable")
for kind,q in K.items():
    k,me=q["k"],q["me"]; o,J,X,N=ends(k,me,q.get("own"))
    if kind=="program": J["program_end"]=pend[q["row"].astype(int)]; 
    RES[kind]=(k,me,o,J,X,N)
    f=OUT/"starts"/f"ends-starts-{kind}-{day}.parquet"; t=pq.read_table(f); c=lambda z:t[z].to_pylist()
    if len(t)!=len(k): bad[kind,"LINES"]+=1; print("LINES",kind,len(t),len(k)); continue
    done=set()
    def e_(col,mine): done.add(col); eq(kind,col,mine,c(col))
    e_("start_position_on_tape",pos[k].tolist()); e_("direction",["up" if m>0 else "down" for m in me]); e_("side",["buy" if m>0 else "sell" for m in me]); e_("origin_position_on_tape",pos[o].tolist())
    e_("trade_day",[day]*len(k)); e_("start_kind",[kind]*len(k)); e_("price_step",[step]*len(k))
    e_("microseconds_start_to_origin",((at[o]-at[k])/1e3).tolist()); e_("start_row_action",[words[z][0] for z in act[k].tolist()]); e_("start_row_side",[words[z][1] for z in act[k].tolist()])
    e_("start_tick_in_settlement_window",["yes" if z else "no" for z in settle[k]])
    for w,z in (("start_tick",k),("origin",o)):
        e_(f"best_bid_at_{w}",tr(bid[z],bid[z]!=NP)); e_(f"best_ask_at_{w}",tr(ask[z],ask[z]!=NP)); ok=(bid[z]!=NP)&(ask[z]!=NP); e_(f"gap_in_price_steps_at_{w}",tr((np.where(ok,ask[z],0)-np.where(ok,bid[z],0))//step,ok))
        big=[("no reading" if NP in (b_,a_) else "equal sizes" if b_==a_ else "larger on the trade's side" if (b_>a_)==(m>0) else "larger on the other side") for b_,a_,m in zip(bsz[z].tolist(),asz[z].tolist(),me)]
        e_("size_at_"+w,big)
    for s,p in (("bid",bid),("ask",ask)): v=chgof(p,me,k,o); e_(f"{s}_change_start_tick_to_origin",tr(v,v!=NA))
    ew,dw=wd(exr[k],me),wd(dpr[k],me); e_("line_20s_at_start_tick",[SAY[z] for z in ew]); e_("dipole_60s_at_start_tick",[SAY[z] for z in dw]); e_("cell_n03",[f"{a_} & {b_}" for a_,b_ in zip(ew,dw)])
    b60=[]; fig=[]
    for z in k.tolist():
        j=lastread(l60at,l60pos,z,int(pos[z])-1); b60.append(float("nan") if j<0 or l60f[j] is None else l60f[j]); j=lastread(l20at,l20pos,z,int(pos[z])); fig.append(None if j<0 else l20b[j]+l20s[j])
    e_("cell_st03",wd(np.array(b60),me)); e_("speed_figure_at_start_tick",fig)
    own={1:[],-1:[]}; pg={1:[],-1:[]}; ps={1:[],-1:[]}; ow=[]; pw=[]; pwstrict=[]; ii=0
    for z,m,v in zip(k.tolist(),me.tolist(),fig):
        while ii<len(order) and pk[order[ii]]<=z and kind!="program": 
            r=order[ii]; mm=1 if P[r]["side"]=="buy" else -1; bisect.insort(pg[mm],pstored[r]); bisect.insort(ps[mm],pstrict[r]); ii+=1
        ow.append("no reading" if v is None else place(own[m],v)); 
        if v is not None: bisect.insort(own[m],v)
        if kind=="program": r=int(q["row"][len(pw)]); pw.append(place(pg[m],pstored[r])); pwstrict.append(place(ps[m],pstrict[r])); bisect.insort(pg[m],pstored[r]); bisect.insort(ps[m],pstrict[r])
        else: pw.append("no reading" if v is None else place(pg[m],v)); pwstrict.append("no reading" if v is None else place(ps[m],v))
    e_("speed_word_among_own_kind_so_far",ow); e_("speed_word_among_program_so_far",pw)
    e_("cell_st01_speed_among_own_kind_so_far",[f"{a_} & {b_} & {z}" for a_,b_,z in zip(ew,dw,ow)]); e_("cell_st01_speed_among_program_so_far",[f"{a_} & {b_} & {z}" for a_,b_,z in zip(ew,dw,pw)])
    nd=sum(a_!=b_ for a_,b_ in zip(pw,pwstrict))
    if kind=="program": e_("speed_word_among_program_so_far_at_the_tick",pwstrict); e_("cell_st01_speed_among_program_so_far_at_the_tick",[f"{a_} & {b_} & {z}" for a_,b_,z in zip(ew,dw,pwstrict)])
    e_("exit_state_stood_at_origin",["yes" if ST[m]["e"][z] else "no" for z,m in zip(o,me)]); e_("hold_state_stood_at_origin",["yes" if ST[m]["h"][z] else "no" for z,m in zip(o,me)])
    b=X["hold_began"]; e_("hold_state_began_position_on_tape",tr(pos[np.maximum(b,0)],(b>=0)&(b!=o)))
    h=X["hump"]; e_("hump_under_way_at_origin",[None if z<0 else H[z]["hump"] for z in h]); e_("hump_end_side",["no hump under way" if z<0 else "with the trade" if hs[z]==m else "against the trade" for z,m in zip(h,me)])
    for e in MK: r=X[e]; e_(e+"_move_number",tr(r,r>=0)); e_(e+"_direction",["none under way" if z<0 else "with the trade" if mdir[z]==m else "against the trade" for z,m in zip(r,me)])
    for e,j in J.items():
        aft=j>o; e_(e+"_status",["no such end on the trade day" if z<0 else "after the origin" if z>w else "at the origin" if z==w else "before the origin" for z,w in zip(j,o)])
        jj=np.maximum(j,0); e_(e+"_position_on_tape",tr(pos[jj],j>=0)); e_(e+"_in_settlement_window",[None if z<0 else "yes" if settle[z] else "no" for z in j])
        e_(e+"_ticks",tr(j-o,aft)); e_(e+"_seconds",tr((at[jj]-at[o])/1e9,aft)); e_(e+"_tape_trades",tr(np.searchsorted(tpos,pos[jj],"right")-np.searchsorted(tpos,pos[o]),aft))
        w=np.where(aft,jj,o); vs=[]
        for s,p in (("bid",bid),("ask",ask)):
            v=chgof(p,me,o,w); vs.append(v); ok=aft&(v!=NA); e_(f"{e}_{s}_change",tr(v,ok)); hi=np.zeros(len(k),np.int64); lo=hi.copy()
            if ok.any(): hi[ok]=(rng(s,"mx",o[ok],w[ok])-p[o[ok]])//step; lo[ok]=(rng(s,"mn",o[ok],w[ok])-p[o[ok]])//step
            e_(f"{e}_{s}_furthest_with",tr(np.where(me>0,hi,-lo),ok)); e_(f"{e}_{s}_furthest_against",tr(np.where(me>0,-lo,hi),ok))
        ok=aft&(vs[0]!=NA)&(vs[1]!=NA); e_(e+"_both_change",tr(vs[0]+vs[1],ok))
    # places that can be known later than the origin
    lead=int(sum(1 for z,w in zip(h,o) if z>=0 and hbk[z]>w)); over=int(((h<0)&False).sum())
    c("trade") if False else None
    if kind=="program": e_("trade",[P[int(z)]["trade"] for z in q["row"]])
    if "own" in q: e_("move_kind",[M[int(z)]["move"] for z in q["own"]])
    extra=""
    if "hump" in q:
        hh=q["hump"].astype(int); extra=f" | own hump is the one under way at the origin {int((h==hh).sum())}, none {int((h<0).sum())}, another {int(((h>=0)&(h!=hh)).sum())}; hump numbers equal {c('hump')==[H[z]['hump'] for z in hh]}"
        if kind=="hump-no-trade": w_=["yes" if he[z]<=at[y_] else "no" for z,y_ in zip(hh,k)]; e_("hump_had_ended_before_the_start_tick",w_); extra+=f" | had ended before start tick {w_.count('yes')}"; extra+=f" | ended at the tick's own ns {int(sum(he[z]==at[y_] for z,y_ in zip(hh,k)))}; two of a direction on one tick {len(k)-len(set(zip(k.tolist(),me.tolist())))}"
    if "own" in q: extra=f" | own move ends inside the event {int(((J[{'b':'bid_run_end','a':'ask_run_end','l':'leg_end'}[kind[0]]]<=o)&(J[{'b':'bid_run_end','a':'ask_run_end','l':'leg_end'}[kind[0]]]>=0)).sum())}"; e_("move_number",q["own"].tolist())
    print(day,kind,"lines",len(k),"inside",int(settle[k].sum()),"| columns compared",len(done),"not compared",[z for z in t.column_names if z not in done],"| null-typed",[z.name for z in t.schema if str(z.type)=="null"],"| hump under way first readable after the origin",lead,"| speed word (program so far) differs from strict",nd,extra)
# ---------------------------------------------------------------- the tables and the guard
def rowsof(fn): 
    d=collections.defaultdict(dict)
    for r in csv.DictReader(open(fn)):
        if r["trade_day"]==day: d[r.get("set","")][(r["direction"],r["end"],r.get("quote") or r["measure"],r.get("third",""))]=r
    return d
OC=["with_the_trade","no_change","against_the_trade","no_such_end","end_at_or_before_the_origin","no_quote"]; SZ=["with_1","with_2_to_4","with_5_and_more","not_at_all","against_1","against_2_to_4","against_5_and_more"]
def keepof(k,j,nothing):
    out=np.zeros(len(k),bool); opened=None     # opened: the tick at which the last counted start is over (None: none open)
    for i in range(len(k)):
        if opened is None or k[i]>=opened: out[i]=True; opened=int(j[i]) if j[i]>=0 else (None if nothing[i] else 10**15)
    return out
def tally(code): return [int((code==z).sum()) for z in range(6)]
def table(kind,setname,CT,HL,k,me,o,J,N,names):
    od=np.argsort(k,kind="stable"); ins=settle[k]; used=0
    for d,m in (("up",1),("down",-1)):
        al=od[me[od]==m]; gr=al[~ins[al]]
        for e in names:
            j=J[e][gr]; oo=o[gr]; aft=j>oo; w=np.where(aft,j,oo); nt=N[e][gr] if e in N else np.zeros(len(gr),bool); kp=keepof(k[gr],j,nt); C={}
            v={s:chgof(p,np.full(len(gr),m),oo,w) for s,p in (("bid",bid),("ask",ask))}; v["both"]=np.where((v["bid"]==NA)|(v["ask"]==NA),NA,v["bid"]+v["ask"])
            for s in ("bid","ask","both"):
                z=v[s]; code=np.where(j<0,3,np.where(~aft,4,np.where(z==NA,5,np.where(z>0,0,np.where(z<0,2,1))))); C[s]=code; r=CT[setname].get((d,e,s,""))
                if r is None: bad[kind,"NO TABLE LINE"]+=1; continue
                used+=1; mine=dict(starts=len(al),inside_settlement_window=len(al)-len(gr),starts_outside_window=len(gr),overlap_out_starts=int(kp.sum()))
                for pre,sel in (("",np.ones(len(gr),bool)),("overlap_out_",kp)):
                    mine.update({pre+c:x_ for c,x_ in zip(OC,tally(code[sel]))}); zz=z[sel&(code<=2)]
                    mine.update({pre+"far_"+c:int(x_) for c,x_ in zip(SZ,[(zz==1).sum(),((zz>=2)&(zz<=4)).sum(),(zz>=5).sum(),(zz==0).sum(),(zz==-1).sum(),((zz<=-2)&(zz>=-4)).sum(),(zz<=-5).sum()])})
                for c,x_ in mine.items():
                    cmp_["table cells"]+=1
                    if int(r[c])!=x_: bad[kind,setname,"table",e,c]+=1
                assert sum(int(r[c]) for c in OC)+int(r["inside_settlement_window"])==int(r["starts"]) and sum(int(r["overlap_out_"+c]) for c in OC)==int(r["overlap_out_starts"])
                extra=set(r)-set(mine)-{"start_kind","trade_day","direction","end","quote","set","guard_ticks_on_the_real_tick"}; assert not extra,extra
            E_=np.nonzero(aft)[0]; L={"ticks":(w-oo)[E_],"tape_trades":(np.searchsorted(tpos,pos[w],"right")-np.searchsorted(tpos,pos[oo]))[E_],"seconds":((at[w]-at[oo])/1e9)[E_]}
            for mm,val in L.items():
                s_=sorted(range(len(val)),key=lambda i:(val[i],i)); t3=len(val)//3; parts=dict(shortest=s_[:t3],middle=s_[t3:len(val)-t3],longest=s_[len(val)-t3:])
                for th,ix in parts.items():
                    r=HL[setname].get((d,e,mm,th)); ix=np.array(ix,np.int64)
                    if r is None: bad[kind,"NO HOW-LONG LINE"]+=1; continue
                    used+=1
                    for pre,sel in (("",ix),("overlap_out_",ix[kp[E_[ix]]] if len(ix) else ix)):
                        mine={"starts":len(sel),"smallest":float(val[sel].min()) if len(sel) else "","largest":float(val[sel].max()) if len(sel) else ""}
                        for s in C:
                            c=tally(C[s][E_[sel]]) if len(sel) else [0]*6; mine.update({f"{s}_{OC[z]}":c[z] for z in (0,1,2,5)})
                        for c,x_ in mine.items():
                            cmp_["how-long cells"]+=1; y_=r[pre+c]; y_="" if y_=="" else float(y_)
                            if y_!=x_: bad[kind,setname,"how-long",e,c]+=1
    return used
def sgn(p):
    d=np.zeros(n,int)
    ok=(p[1:]!=NP)&(p[:-1]!=NP); d[1:][ok]=np.sign(p[1:][ok]-p[:-1][ok]); return d
db,da=sgn(bid),sgn(ask); okq=(bid!=NP)&(ask!=NP); gap=np.where(okq,(np.where(okq,ask,0)-np.where(okq,bid,0))//step,-1000000)
like=collections.defaultdict(list); like2=collections.defaultdict(list)
c1=act*9+(db+1)*3+da+1; c2=c1*10_000_000+gap
def along(code,k,sh):
    out=np.empty(len(k),np.int64); so=np.argsort(code,kind="stable"); cs=code[so]
    for i,z in enumerate(k):
        lo,hi=np.searchsorted(cs,code[z]),np.searchsorted(cs,code[z],"right"); pool=so[lo:hi]; out[i]=pool[(np.searchsorted(pool,z)+int(len(pool)*sh/4))%len(pool)]
    return out
for kind in K:
    k,me,o,J,X,N=RES[kind]
    ct,hl=rowsof(OUT/"tables"/f"ends-tables-counts-{kind}.csv"),rowsof(OUT/"tables"/f"ends-tables-how-long-{kind}.csv"); used=table(kind,"",ct,hl,k,me,o,J,N,list(J)); got=len(ct[""])+len(hl[""])
    gc,gh=rowsof(OUT/"guard"/f"ends-guard-counts-{kind}.csv"),rowsof(OUT/"guard"/f"ends-guard-how-long-{kind}.csv")
    gu=table(kind,"real",gc,gh,k,me,o,J,N,ENDS); same=[]
    for sh in (1,2,3):
        for nm,mv in ((f"any ticks moved along by {sh} of 4",(k+int(n*sh/4))%n),(f"like ticks moved along by {sh} of 4",along(c1,k,sh)),(f"like ticks with the same gap moved along by {sh} of 4",along(c2,k,sh))):
            o2,J2,X2,N2=ends(mv,me); gu+=table(kind,nm,gc,gh,mv,me,o2,J2,N2,ENDS); same.append(int((mv==k).sum()))
            for d,m in (("up",1),("down",-1)):
                w=int((mv[me==m]==k[me==m]).sum())
                for (dd,e,s,_),r in gc[nm].items():
                    if dd==d and int(r["guard_ticks_on_the_real_tick"])!=w: bad[kind,nm,"on the real tick"]+=1
    if kind=="program":
        z=tick(tpos); st=set(k.tolist()); z2=np.array([w for w in z.tolist() if w not in st]); s2=tside[[i for i,w in enumerate(z.tolist()) if w not in st]]; q=np.isin(s2,["buy","sell"]); z2=z2[q]; m2=np.where(s2[q]=="sell",1,-1)
        o2,J2,X2,N2=ends(z2,m2); gu+=table(kind,"every other trade of the same side",gc,gh,z2,m2,o2,J2,N2,ENDS); print("tape trades",len(z),"program starts on trades",sum(w in st for w in z.tolist()),"sides",collections.Counter(tside.tolist()))
    print(day,kind,"table lines in files",got,"counted",used,"| guard lines in files",sum(len(v) for v in gc.values())+sum(len(v) for v in gh.values()),"counted",gu,"| sets",len(gc),"| moved ticks on the real tick, per set",same)
print(day,"COMPARED",dict(cmp_)); print(day,"DIFFERENCES",len(bad)); 
for z,v in list(bad.items()): print("  DIFF",z,v)
for z in show: print("  FIRST",z)
