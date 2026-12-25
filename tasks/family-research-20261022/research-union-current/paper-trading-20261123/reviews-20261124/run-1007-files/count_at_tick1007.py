"""Point 4 counted again: every cell of at-tick/ from the stored rows and the placed starts files."""
import sys,collections,csv,pathlib
import numpy as np, pandas as pd, pyarrow.parquet as pq
sys.path.insert(0,"/home/user/out/r1007"); from lib1007 import *
F=pathlib.Path("/home/user/out/r1007/at-tick"); K5=["rule-CL14","rule-CL17","rule-CL04","rule-CL07","leg-second-step"]
ALL=K5+["program","hump-on-trade","hump-no-trade","bid-run-first-step","bid-run-second-step","ask-run-first-step","ask-run-second-step","leg-first-step"]
cmp_=collections.Counter(); bad=collections.Counter(); ex={}
def eq(what,col,mine,theirs):
  norm=lambda v:None if v is None or v is pd.NA or (isinstance(v,float) and v!=v) or v=="" else v
  mine=[norm(x) for x in mine]; theirs=[norm(x) for x in theirs]; assert len(mine)==len(theirs),(what,col,len(mine),len(theirs)); cmp_[what]+=len(mine)
  for i,(a,b) in enumerate(zip(mine,theirs)):
    if a!=b: bad[what,col]+=1; ex.setdefault((what,col),(i,a,b))
rows_t={(r["start_kind"],r["trade_day"],r["direction"],r["other_kind"]):r for r in csv.DictReader(open(F/"ends-at-tick-together.csv"))}; seen=0
SC={k:{(r["trade_day"],r["split_by"],r["group"],r["direction"],r["end"],r["quote"]):r for r in csv.DictReader(open(F/f"ends-at-tick-split-counts-{k}.csv"))} for k in K5[:2]}
SL={k:{(r["trade_day"],r["split_by"],r["group"],r["direction"],r["end"],r["measure"],r["third"]):r for r in csv.DictReader(open(F/f"ends-at-tick-split-how-long-{k}.csv"))} for k in K5[:2]}
def far(v): return "not_at_all" if v==0 else ("with_" if v>0 else "against_")+("1" if abs(v)==1 else "2_to_4" if abs(v)<=4 else "5_and_more")
for day in DAYS:
  D=T(day); P={k:D.placed(k) for k in ALL}; TK={}; EV={}
  for k,f in P.items():
    t=np.searchsorted(D.pos,f.start_position_on_tape.to_numpy()); a=collections.defaultdict(set); b=collections.defaultdict(set)
    for q,d in zip(t.tolist(),f.direction): a[q].add(d); b[int(D.ev[q])].add(d)
    TK[k],EV[k]=a,b
  # the last step of each best price, by one walk along the ticks
  LS={}
  for q,p in (("bid",D.bid),("ask",D.ask)):
    prev=None; at=-1; sg=0; A=np.empty(D.n,int); S=np.empty(D.n,int)
    for i,v in enumerate(p.tolist()):
      if v!=NP:
        if prev is not None and v!=prev: at=i; sg=1 if v>prev else -1
        prev=v
      A[i]=at; S[i]=sg
    LS[q]=(A,S)
  is_tr=np.zeros(D.n+1,int); is_tr[1:]=np.cumsum(np.isin(D.pos,D.tpos))
  for kind in K5:
    t=pq.read_table(F/f"ends-at-tick-{kind}-{day}.parquet"); cols=set(t.column_names); g=P[kind]; k=np.searchsorted(D.pos,g.start_position_on_tape.to_numpy()); me=np.where(g.direction=="up",1,-1); n=len(k); w="lines "+day
    def e_(c,v): cols.remove(c); eq(w,kind+":"+c,list(v),t[c].to_pylist())
    nn=lambda p:[None if v==NP else v for v in p[k].tolist()]
    act=[D.words[a][0] for a in D.act[k].tolist()]; sid=[D.words[a][1] for a in D.act[k].tolist()]
    e_("trade_day",[day]*n); e_("start_kind",[kind]*n); e_("direction",g.direction); e_("side",["buy" if m>0 else "sell" for m in me]); e_("start_position_on_tape",g.start_position_on_tape.tolist())
    e_("start_tick_in_settlement_window",["yes" if x else "no" for x in D.settle[k]]); e_("start_row_action",act); e_("start_row_side",sid)
    e_("best_bid_at_start_tick",nn(D.bid)); e_("best_ask_at_start_tick",nn(D.ask)); e_("best_bid_size_at_start_tick",nn(D.bsz)); e_("best_ask_size_at_start_tick",nn(D.asz))
    e_("size_at_start_tick",D.readings(k,me)["size_at_start_tick"]); e_("gap_in_price_steps_at_start_tick",[None if NP in (a,b) else (b-a)//D.step for a,b in zip(D.bid[k].tolist(),D.ask[k].tolist())])
    hit=[]
    for i,q in enumerate(k.tolist()):
      r,b,a=D.rp[q],D.bid[q],D.ask[q]
      hit.append("no trade on the row" if act[i]!="T" else "ask" if a!=NP and r!=NP and r>=a else "bid" if b!=NP and r!=NP and r<=b else "neither")
    e_("quote_hit_by_the_rows_trade",hit); val={}
    for q in ("bid","ask"):
      A,S=LS[q]; val[q]=[(None,)*3+("no step yet on the trade day",) if A[x]<0 else (x-int(A[x]),int(is_tr[x+1]-is_tr[A[x]+1]),float(D.at[x]-D.at[A[x]])/1e9,"with the trade" if S[x]==m else "against the trade") for x,m in zip(k.tolist(),me.tolist())]
    val["hit_quote"]=[val[h][i] if h in ("bid","ask") else (None,)*4 for i,h in enumerate(hit)]; val["other_quote"]=[val["ask" if h=="bid" else "bid"][i] if h in ("bid","ask") else (None,)*4 for i,h in enumerate(hit)]
    for q in val:
      for x,c in enumerate(("ticks","tape_trades","seconds")): e_(f"{q}_{c}_since_last_step",[v[x] for v in val[q]])
      e_(f"{q}_way_of_last_step",[v[3] for v in val[q]])
    say=lambda f,d:"no" if not f else "both directions" if len(f)==2 else "same direction" if d in f else "other direction"
    al={}
    for o in ALL:
      if o==kind: continue
      al[o,"tick"]=[say(TK[o].get(q),d) for q,d in zip(k.tolist(),g.direction)]; al[o,"event"]=[say(EV[o].get(int(D.ev[q])),d) for q,d in zip(k.tolist(),g.direction)]
      e_(f"also_{o}_same_tick",al[o,"tick"]); e_(f"also_{o}_same_event",al[o,"event"])
      for d in ("up","down"):
        r=rows_t[kind,day,d,o]; seen+=1; mine=(g.direction==d).to_numpy(); out=mine&~D.settle[k]
        want=dict(starts=mine.sum(),inside_settlement_window=(mine&D.settle[k]).sum(),starts_outside_window=out.sum())
        for by in ("tick","event"):
          c=collections.Counter(np.array(al[o,by],object)[out].tolist()); want.update({f"same_{by}_{x.replace(' ','_')}":c[x] for x in ("same direction","both directions","other direction","no")})
        assert set(want)|{"start_kind","trade_day","direction","other_kind"}==set(r)
        for c,v in want.items(): eq("together",c,[int(v)],[int(r[c])])
    assert not cols,cols
    if kind in SC:
      o="rule-CL17" if kind=="rule-CL14" else "rule-CL14"
      print(day,kind,"starts",n,"| row action,side",dict(collections.Counter(zip(act,sid))),"| hit",dict(collections.Counter(hit)),"| with",o,"same tick",dict(collections.Counter(al[o,"tick"])),"same event",dict(collections.Counter(al[o,"event"])),[(int(D.pos[k[i]]),g.direction[i],al[o,"event"][i]) for i in range(n) if al[o,"event"][i]!="no"])
      print("    trade through the quote (price beyond it)",sum(1 for q,h in zip(k,hit) if h=="ask" and D.rp[q]>D.ask[q] or h=="bid" and D.rp[q]<D.bid[q]),"bid way of last step",dict(collections.Counter(v[3] for v in val["bid"])),"ask",dict(collections.Counter(v[3] for v in val["ask"])),"ticks since 0: bid",sum(v[0]==0 for v in val["bid"]),"ask",sum(v[0]==0 for v in val["ask"]))
      _o,J,none=D.ends(k,me); names=["alone","with the other, same direction","with the other, opposite direction only"]
      for by in ("tick","event"):
        wd=np.array([names[0] if x=="no" else names[2] if x=="other direction" else names[1] for x in al[o,by]],object)
        for gr in names:
          for d in ("up","down"):
            m=(wd==gr)&(g.direction==d).to_numpy(); G=np.nonzero(m&~D.settle[k])[0]
            for e in ENDS:
              code,ch,st,took=D.result(_o,J[e],me); kp=overlap(k,J[e],none[e],G); key=(day,"the same "+by,gr,d,e)
              for q in code:
                r=SC[kind].pop(key+(q,)); want=dict(starts=m.sum(),inside_settlement_window=(m&D.settle[k]).sum(),starts_outside_window=len(G),overlap_out_starts=kp.sum())
                for pre,ix in (("",G),("overlap_out_",G[kp])):
                  for x,c in enumerate(OUT6): want[pre+c]=(code[q][ix]==x).sum()
                  fr=collections.Counter(far(v) for v in ch[q][1][ix][code[q][ix]<3].tolist()); want.update({f"{pre}far_{z}":fr[z] for z in ("with_1","with_2_to_4","with_5_and_more","not_at_all","against_1","against_2_to_4","against_5_and_more")})
                assert set(want)|{"start_kind","split_by","group","trade_day","direction","end","quote"}==set(r),set(r)^set(want)
                for c,v in want.items(): eq("split counts",kind+c,[int(v)],[int(r[c])])
              A=G[st[G]==0]; kpa=kp[st[G]==0]
              for ms in took:
                th=thirds(took[ms][A])
                for x,tw in enumerate(("shortest","middle","longest")):
                  r=SL[kind].pop(key+(ms,tw)); want={}
                  for pre,ix in (("",A[th==x]),("overlap_out_",A[(th==x)&kpa])):
                    v=took[ms][ix]; want.update({pre+"starts":len(ix),pre+"smallest":v.min().item() if len(ix) else "",pre+"largest":v.max().item() if len(ix) else ""})
                    for q in code:
                      for y in (0,1,2,5): want[f"{pre}{q}_{OUT6[y]}"]=int((code[q][ix]==y).sum())
                  assert set(want)|{"start_kind","split_by","group","trade_day","direction","end","measure","third"}==set(r),set(r)^set(want)
                  for c,v in want.items(): eq("split how-long",kind+c,[v],["" if r[c]=="" else type(v)(r[c])])
  del D
print("left over lines of the split files",[len(v) for v in (*SC.values(),*SL.values())],"together lines",seen,"of",len(rows_t)); print("COMPARED",dict(cmp_),"total",sum(cmp_.values())); print("DIFFERENCES",sum(bad.values()),dict(bad)); print(ex)
