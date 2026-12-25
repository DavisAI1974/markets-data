"""Reviewer 1007: own reading of the stored rows and the placed starts files. Imports root.tape (the gate) only, nothing of tools.decider. Gross; each trade day its own."""
import glob, bisect, datetime as dt, pathlib
import numpy as np, pyarrow.parquet as pq
from root import tape
DAYS=("20231002","20231003","20231017"); NP=9223372036854775807; BASE=pathlib.Path("/home/user/out/rows"); T1=pathlib.Path("/home/user/out/start/T1/afterwards")
ENDS=["exit_state","exit_state_begins","hold_state_end","hump_end","leg_end","bid_run_end","ask_run_end"]; ON="a trade was received"
OUT6=["with_the_trade","no_change","against_the_trade","no_such_end","end_at_or_before_the_origin","no_quote"]
MK={"leg_end":"trade leg","bid_run_end":"run of the best bid","ask_run_end":"run of the best ask"}
SAYS=("after the origin","at the origin","before the origin","no such end on the trade day")
class T:
  def __init__(s,day):
    assert day in DAYS; s.day=day; R=BASE/day; ac={}; g=[]
    for p,v in tape.rows_for_calculations(R,dt.date(int(day[:4]),int(day[4:6]),int(day[6:])),["received_time_ns","best_bid","best_ask","best_bid_size","best_ask_size","exchange_event","in_settlement_window","action","side","price"]):
      g.append((p,v[0],*[NP if x is None else x for x in v[1:5]],v[5],int(bool(v[6])),ac.setdefault((v[7],v[8]),len(ac)),NP if v[9] is None else v[9]))
    a=np.array(g,np.int64); del g
    s.pos,s.at,s.bid,s.ask,s.bsz,s.asz,s.ev,st,s.act,s.rp=a.T.copy(); s.settle=st.astype(bool); n=s.n=len(s.pos); s.words={v:k for k,v in ac.items()}
    lastrow={}
    e=s.ev; chg=np.nonzero(e[1:]!=e[:-1])[0]; ends=np.append(chg,n-1); s.evend=ends[np.searchsorted(ends,np.arange(n))]
    u=np.unique(np.concatenate([s.bid,s.ask])); u=u[(u!=NP)&(u>0)]; s.step=int(np.gcd.reduce(np.diff(u)))
    lp,x,y=[],[],[]
    for p in sorted(glob.glob(str(R/f"calc-research_columns-{day}-part*.parquet"))):
      t=pq.read_table(p,columns=["position_on_tape","exhaustion_20s","dipole_60s"]); lp.append(t[0].to_numpy()); x.append(t[1].to_numpy(zero_copy_only=False)); y.append(t[2].to_numpy(zero_copy_only=False))
    lp=np.concatenate(lp); i=np.searchsorted(lp,s.pos); assert (lp[i]==s.pos).all()
    s.exr,s.dpr=np.concatenate(x).astype(float)[i],np.concatenate(y).astype(float)[i]
    sg=lambda z:np.where(np.isnan(z),0,np.sign(np.nan_to_num(z))).astype(int); ex,dp=sg(s.exr),sg(s.dpr)
    t=pq.read_table(R/"crypto-ng-tick"/f"crypto-ng-tick-tape-trades-{day}.parquet",columns=["position_on_tape","side"]); s.tpos=t[0].to_numpy(); s.tside=np.array(t[1].to_pylist(),object)
    def nxt(m):                       # nxt[i]: the first tick >= i at which m holds (n: none); one more place at the end
      q=np.where(m,np.arange(n),n); q=np.minimum.accumulate(q[::-1])[::-1]; return np.append(q,[n,n])
    s.N={}
    for me in (1,-1):
      e=(ex==-me)&(dp==me); h=(ex==me)&(dp==-me); b=e&~np.append(False,e[:-1]); s.N[me]=tuple(nxt(z) for z in (e,b,h,~h))
    H=pq.read_table(R/"research-threads"/f"research-humps-{day}.parquet").to_pylist(); HT=pq.read_table(T1/f"research-humps-on-the-tape-{day}.parquet").to_pylist()
    f,o,j=[],[],[]
    for h,p in zip(H,HT):
      assert h["hump"]==p["hump"]
      f.append(s.tk(h["began_position"]) if h["began_on"]==ON else int(np.searchsorted(s.at,h["began_received_ns"])))
      z=h["ended_received_ns"]
      if z is None: o.append(n); j.append(-1)
      elif h["ended_on"]==ON: q=s.tk(p["ended_place_on_the_tape"]); o.append(q); j.append(q)
      else: o.append(int(np.searchsorted(s.at,z))); j.append(int(np.searchsorted(s.at,z,"right"))-1)
    s.hf,s.ho,s.hj=np.array(f),np.array(o),np.array(j)
    M=pq.read_table(R/"research-threads"/f"research-moves-{day}.parquet",columns=["move","direction","first_step_position","end_position"]).to_pylist(); s.M=M
    s.mj=np.array([-1 if m["end_position"] is None else s.tk(m["end_position"]) for m in M]); s.mv={}
    for e,full in MK.items():
      r=np.array(sorted((i for i,m in enumerate(M) if m["move"]==full),key=lambda i:M[i]["first_step_position"])); s.mv[e]=(r,np.array([M[i]["first_step_position"] for i in r]),np.array([NP if M[i]["end_position"] is None else M[i]["end_position"] for i in r]))
    s.L={}
    for nm in ("line-20s","lean-60s"):
      t=pq.read_table(R/"crypto-ng-tick"/f"crypto-ng-tick-{nm}-{day}.parquet"); s.L[nm]=dict(at=t["moment_received_ns"].to_numpy(),pos=np.array([-1 if p is None else p for p in t["position_on_tape"].to_pylist()]),size=np.array([-1 if b is None else b+q for b,q in zip(t["bought"].to_pylist(),t["sold"].to_pylist())]),flow=np.array([np.nan if v is None else v for v in t["flow"].to_pylist()],float))
    P=pq.read_table(R/"crypto-ng-tick"/f"crypto-ng-tick-program-trades-{day}.parquet",columns=["side","onset_position_on_tape"]).to_pylist()
    pk=np.array([s.tk(r["onset_position_on_tape"]) for r in P]); pc=pq.read_table(R/"afterwards/combine"/f"research-combine-pieces-{day}.parquet",columns=["trades in the last 20 seconds at the start read (figure)"])[0].to_pylist()
    w=np.array([1 if r["side"]=="buy" else -1 for r in P]); o=np.argsort(pk,kind="stable"); strict=s.L["line-20s"]["size"][s.lastread("line-20s",pk,s.pos[pk])]
    s.pk=pk; s.prog={me:(pk[o][w[o]==me],[pc[i] for i in o if w[i]==me],strict[o][w[o]==me].tolist()) for me in (1,-1)}
  def tk(s,p):
    k=int(np.searchsorted(s.pos,p)); assert s.pos[k]==p; return k
  def lastread(s,nm,k,upto):
    A,Q=s.L[nm]["at"],s.L[nm]["pos"]; k=np.asarray(k); lo=np.searchsorted(A,s.at[k]); hi=np.searchsorted(A,s.at[k],"right"); r=lo-1
    for i in np.nonzero(hi>lo)[0]:
      for q in range(lo[i],hi[i]):
        if 0<=Q[q]<=upto[i]: r[i]=q
    return r
  def ends(s,k,me,own=None,row=None,pend=None):
    o=s.evend[k]; J={e:np.full(len(k),-1) for e in ENDS}; none={e:np.zeros(len(k),bool) for e in ENDS}; f=lambda v:np.where(v>=s.n,-1,v)
    for m in (1,-1):
      q=me==m; oo=o[q]; E,B,Hh,Nh=s.N[m]; J["exit_state"][q]=f(E[oo+1]); J["exit_state_begins"][q]=f(B[oo+1]); b=Hh[oo]; J["hold_state_end"][q]=np.where(b>=s.n,-1,f(Nh[np.minimum(b+1,s.n)]))
    h=np.searchsorted(s.hf,o,"right")-1; ok=(h>=0)&(o<s.ho[np.maximum(h,0)]); J["hump_end"]=np.where(ok,s.hj[np.maximum(h,0)],-1); none["hump_end"]=~ok
    for e in MK:
      r,a,z=s.mv[e]; j=np.searchsorted(a,s.pos[o],"right")-1; ok=(j>=0)&(s.pos[o]<z[np.maximum(j,0)]); mr=np.where(ok,r[np.maximum(j,0)],-1)
      if own is not None and len(own) and s.M[own[0]]["move"]==MK[e]: mr=np.asarray(own)
      J[e]=np.where(mr<0,-1,s.mj[np.maximum(mr,0)]); none[e]=mr<0
    return o,J,none
  def result(s,o,j,me):
    """(outcome code by quote, change by quote, status, took by measure)"""
    st=np.where(j<0,3,np.where(j>o,0,np.where(j==o,1,2))); a=np.where(st==0,j,o); ch={};code={}
    for q,p in (("bid",s.bid),("ask",s.ask)):
      ok=(p[o]!=NP)&(p[a]!=NP); ch[q]=(ok,np.where(ok,(np.where(ok,p[a],0)-np.where(ok,p[o],0))*me//s.step,0))
    ch["both"]=(ch["bid"][0]&ch["ask"][0],ch["bid"][1]+ch["ask"][1])
    for q,(ok,c) in ch.items(): code[q]=np.where(st==3,3,np.where(st!=0,4,np.where(~ok,5,1-np.sign(c))))
    took=dict(ticks=a-o,tape_trades=np.searchsorted(s.tpos,s.pos[a],"right")-np.searchsorted(s.tpos,s.pos[o]),seconds=(s.at[a]-s.at[o])/1e9)
    return code,ch,st,took
  def readings(s,k,me,strict=False):
    """the cells of the bases at ticks k in tape order (as for a start that is not one of the program's own)"""
    W=lambda v:np.array(["no reading" if z!=z else "none" if z==0 else "own" if (z>0)==(m>0) else "other" for z,m in zip(v.tolist(),me.tolist())],object)
    ex,dp=W(s.exr[k]),W(s.dpr[k]); n03=ex+" & "+dp
    def size(t): 
      b,a=s.bsz[t],s.asz[t]; bad=(b==NP)|(a==NP); return np.where(bad,"no reading",np.where(b==a,"equal sizes",np.where((b>a)==(me>0),"larger on the trade's side","larger on the other side"))).astype(object)
    j=s.lastread("lean-60s",k,s.pos[k]-1); st03=W(np.where(j<0,np.nan,s.L["lean-60s"]["flow"][np.maximum(j,0)]))
    j=s.lastread("line-20s",k,s.pos[k]); fig=np.where(j<0,-1,s.L["line-20s"]["size"][np.maximum(j,0)])
    def place(v,x): N=len(v)+1; p=bisect.bisect_right(v,x)+1; return "few" if p<=N//3 else "many" if p>N-N//3 else "middle"
    def among(which):
      out=np.empty(len(k),object)
      for m in (1,-1):
        pk,sto,stri=s.prog[m]; src=sto if which=="stored" else stri; v=[]; at=0; own=which=="own"
        for i in np.nonzero(me==m)[0]:
          if not own:
            while at<len(pk) and pk[at]<=k[i]: bisect.insort(v,src[at]); at+=1
          out[i]="no reading" if fig[i]<0 else place(v,fig[i])
          if own and fig[i]>=0: bisect.insort(v,fig[i])
      return out
    r=dict(size_at_start_tick=size(k),size_at_origin=size(s.evend[k]),cell_n03=n03,cell_st03=st03,cell_st01_speed_among_program_so_far=n03+" & "+among("stored"),cell_st01_speed_among_own_kind_so_far=n03+" & "+among("own"))
    if strict: r["cell_st01_speed_among_program_so_far_at_the_tick"]=n03+" & "+among("strict")
    return r
  def placed(s,kind):
    return pq.read_table(BASE/s.day/"afterwards/ends-20261225/starts"/f"ends-starts-{kind}-{s.day}.parquet").to_pandas()
def overlap(k,j,none,g):
  """mask over g (tape order): counted, when the last counted start is no longer open"""
  keep=np.zeros(len(g),bool); free=-1; kk=k[g].tolist(); jj=j[g].tolist(); nn=none[g].tolist()
  for i in range(len(kk)):
    if kk[i]>=free: keep[i]=True; free=jj[i] if jj[i]>=0 else (kk[i] if nn[i] else NP)
  return keep
def thirds(v):
  n=len(v); r=np.empty(n,int); r[np.argsort(v,kind="stable")]=np.arange(1,n+1); return np.where(r<=n//3,0,np.where(r>n-n//3,2,1))
