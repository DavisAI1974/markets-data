"""Point 5's cells counted again. Real starts: every number from the PLACED starts files. The moved-along sets: from the stored rows by lib1007. Every cell of counts, pairs and would-take; each trade day its own.
usage: count_cells1007.py <folder of the cells run> [kind ...] (none: every kind that has a placed starts file; a kind without its three files is a difference)"""
import sys,collections,pathlib,glob,re,time
import numpy as np, pandas as pd, pyarrow.parquet as pq, pyarrow.csv as pc
sys.path.insert(0,"/home/user/out/r1007"); from lib1007 import *
F=pathlib.Path(sys.argv[1]); allk=sorted(re.sub(r"^ends-starts-(.*)-20231002\.parquet$",r"\1",pathlib.Path(p).name) for p in glob.glob(str(BASE/"20231002/afterwards/ends-20261225/starts/*.parquet"))); kinds=sys.argv[2:] or allk
if not sys.argv[2:]: print("kinds",len(kinds),"files in the folder that are none of the expected:",sorted(set(p.name for p in F.iterdir())-{f"ends-cells-{w}-{k}.parquet" for w in ("counts","pairs","would-take") for k in kinds}))
B={"every start":None,"the larger size at the best quote at the start tick":"size_at_start_tick","the larger size at the best quote at the origin":"size_at_origin","N-03's cell":"cell_n03",
"ST-01's cell, tape speed placed among the program's trades so far by their stored H-16 figures":"cell_st01_speed_among_program_so_far","ST-01's cell, tape speed placed among the program's trades so far strictly at the tick (program starts only)":"cell_st01_speed_among_program_so_far_at_the_tick",
"ST-01's cell, tape speed placed among this kind's own starts so far":"cell_st01_speed_among_own_kind_so_far","ST-03's cell":"cell_st03"}
Q3=("bid","ask","both"); M3=("ticks","tape_trades","seconds"); T3=("shortest","middle","longest"); PAIR=[(a,b) for a in DAYS for b in DAYS if a!=b]
C=["starts","inside_settlement_window","starts_outside_window"]+[f"{q}_{o}" for q in Q3 for o in OUT6]+["overlap_out_starts"]+[f"overlap_out_{q}_{o}" for q in Q3 for o in OUT6]+[f"{m}_{t}_third" for m in M3 for t in T3]
ST={s:i for i,s in enumerate(("after the origin","at the origin","before the origin","no such end on the trade day"))}
FL=[("every cell",1),("at least 15 trades in the cell on each of the two other trade days",15)]
cmp_=collections.Counter(); bad=collections.Counter(); ex={}
def summarise(store,setname,day,k,dirs,inside,cells,ends):
  """ends: {end: (codes{q}, status, took{m}, j, none)}; cells {base: array}"""
  fac={b:pd.factorize(pd.Series(v,dtype=object),sort=True) for b,v in cells.items()}
  for d in ("up","down"):
    m=dirs==d; G=np.nonzero(m&~inside)[0]; I=np.nonzero(m&inside)[0]
    for e,(code,st,took,j,none) in ends.items():
      kp=overlap(k,j,none,G); cols=[np.ones(len(G),int)]; af=st[G]==0; onehot=[]
      for pre in (np.ones(len(G),bool),kp):
        if pre is kp: onehot.append(kp)
        for q in Q3:
          for x in range(6): onehot.append((code[q][G]==x)&pre)
      for ms in M3:
        t=np.full(len(G),-1); t[af]=thirds(took[ms][G][af])
        for x in range(3): onehot.append(t==x)
      X=np.array(onehot,dtype=float)
      for b,(ids,u) in fac.items():
        n=len(u); out=np.array([np.bincount(ids[G],weights=x,minlength=n) for x in X],int).T.reshape(n,len(X)); o=np.bincount(ids[G],minlength=n); i=np.bincount(ids[I],minlength=n)
        for c in range(n):
          if o[c]+i[c]: store[setname,d,e,b,day,str(u[c])]=np.concatenate([[o[c]+i[c],i[c],o[c]],out[c]])
def compare(what,mine,theirs,keys,vals,kind):
  t=theirs; assert set(t.columns)==set(keys)|set(vals),(kind,what,set(t.columns)^(set(keys)|set(vals)))
  if t.duplicated(keys).any(): bad[kind,what,"DOUBLE LINES"]+=1
  z=mine.merge(t,on=keys,how="outer",suffixes=("","__t"),indicator=True); one=z._merge!="both"
  if one.any(): bad[kind,what,"LINES IN ONE ONLY"]+=int(one.sum()); ex[kind,what,"lines"]=z[one].head(3).to_dict("records")
  z=z[~one]; cmp_[what+" lines"]+=len(z)
  for v in vals:
    dif=(z[v]!=z[v+"__t"]).to_numpy(); cmp_[what]+=len(z)
    if dif.any(): bad[kind,what,v]+=int(dif.sum()); ex[kind,what,v]=z[dif][keys+[v,v+"__t"]].head(2).to_dict("records")
S={k:{} for k in kinds}; TOT=collections.Counter()
for day in DAYS:
  t0=time.time(); D=T(day); n=D.n; sgn=lambda p:np.append(0,[0 if NP in (a,b) else (b>a)-(b<a) for a,b in zip(p[:-1].tolist(),p[1:].tolist())])
  like=pd.factorize(pd.Series(list(zip(D.act.tolist(),sgn(D.bid).tolist(),sgn(D.ask).tolist()))))[0]
  gap=np.where((D.bid==NP)|(D.ask==NP),-10**9,(np.where(D.ask==NP,0,D.ask)-np.where(D.bid==NP,0,D.bid))//D.step); like2=pd.factorize(pd.Series(like.astype(np.int64)*10**10+gap))[0]
  pools=[{},{}]
  def slide(which,k,a):
    code=(like,like2)[which]; r=np.empty(len(k),int)
    for c in np.unique(code[k]):
      if c not in pools[which]: pools[which][c]=np.nonzero(code==c)[0]
      p=pools[which][c]; q=code[k]==c; r[q]=p[(np.searchsorted(p,k[q])+int(len(p)*a/4))%len(p)]
    return r
  for kind in kinds:
    f=D.placed(kind); TOT[kind,day]=len(f); k=np.searchsorted(D.pos,f.start_position_on_tape.to_numpy()); dirs=f.direction.to_numpy(object); prog=kind=="program"; ends={}
    for e in ENDS+(["program_end"] if prog else []):
      st=np.array([ST[x] for x in f[e+"_status"]]); jp=f[e+"_position_on_tape"]; j=np.array([-1 if x!=x or x is None else int(np.searchsorted(D.pos,int(x))) for x in jp.tolist()])
      none=(f.hump_end_side=="no hump under way").to_numpy() if e=="hump_end" else (f[e+"_direction"]=="none under way").to_numpy() if e in MK else np.zeros(len(f),bool); code={}
      for q in Q3:
        c=f[f"{e}_{q}_change"].to_numpy(float,na_value=np.nan); code[q]=np.where(st==3,3,np.where(st!=0,4,np.where(np.isnan(c),5,1-np.sign(np.nan_to_num(c))))).astype(int)
      ends[e]=(code,st,{m:f[f"{e}_{m}"].to_numpy(float,na_value=np.nan) for m in M3},j,none)
    summarise(S[kind],"real",day,k,dirs,(f.start_tick_in_settlement_window=="yes").to_numpy(),{b:(np.full(len(f),"every start",object) if c is None else f[c].to_numpy(object)) for b,c in B.items() if c is None or c in f.columns},ends)
    sets={}
    for a in (1,2,3):
      sets[f"any ticks moved along by {a} of 4"]=((k+int(n*a/4))%n,dirs); sets[f"like ticks moved along by {a} of 4"]=(slide(0,k,a),dirs); sets[f"like ticks with the same gap moved along by {a} of 4"]=(slide(1,k,a),dirs)
    if prog:
      mine=set(k.tolist()); i=(D.tpos>=D.pos[0])&(D.tpos<=D.pos[-1]); tt=np.searchsorted(D.pos,D.tpos[i]); assert (D.pos[tt]==D.tpos[i]).all(); sd=D.tside[i]; free=np.array([x not in mine for x in tt.tolist()])
      up,dn=tt[free&(sd=="sell")],tt[free&(sd=="buy")]; sets["every other trade of the same side"]=(np.append(up,dn),np.array(["up"]*len(up)+["down"]*len(dn),object))
    for nm,(q,w) in sets.items():
      o_=np.argsort(q,kind="stable"); q,w=q[o_],w[o_]; me=np.where(w=="up",1,-1); r=D.readings(q,me,strict=prog); o,J,none=D.ends(q,me); en={}
      for e in ENDS: code,_c,st,took=D.result(o,J[e],me); en[e]=(code,st,took,J[e],none[e])
      summarise(S[kind],nm,day,q,w,D.settle[q],{b:(np.full(len(q),"every start",object) if c is None else r[c]) for b,c in B.items() if c is None or c in r},en)
  print(day,"made",round(time.time()-t0),"s",flush=True); del D
CSVK={"program","rule-CL14","rule-CL17","rule-CL04","rule-CL07","leg-second-step"}
for kind in kinds:
  st=S.pop(kind); K=["set","direction","end","base","trade_day","cell"]; mine=pd.DataFrame(np.array(list(st.values())),columns=C); 
  for i,c in enumerate(K): mine[c]=[x[i] for x in st]
  # every start is in one cell of every base, set by set (the real ones against the placed file's lines)
  z=mine[mine.set=="real"].groupby(["trade_day","end","base"]).starts.sum(); 
  for (day,e,b),v in z.items():
    cmp_["starts reconciled"]+=1
    if v!=TOT[kind,day]: bad[kind,"starts of a base","not the placed lines"]+=1
  files={}
  for w in ("counts","pairs","would-take"):
    p=F/f"ends-cells-{w}-{kind}.parquet"
    if not p.is_file(): bad[kind,w,"NO FILE"]+=1; continue
    t=pq.read_table(p)
    if kind in CSVK:
      c=pc.read_csv(p.with_suffix(".csv"),convert_options=pc.ConvertOptions(column_types=t.schema,strings_can_be_null=False)); cmp_["csv files the same rows"]+=1
      if not c.equals(t): bad[kind,w,"CSV IS NOT THE PARQUET"]+=1
    files[w]=t.to_pandas()
    if not (files[w].pop("start_kind")==kind).all(): bad[kind,w,"start_kind"]+=1
  compare("counts",mine,files["counts"],K,C,kind)
  g={}
  for key,v in st.items(): g.setdefault(key[:4],{}).setdefault(key[5],{})[key[4]]=v
  for sn in {x[0] for x in g}:                     # a direction with no start on any trade day: the program writes its would-take lines, all zeros, and nothing else
    for d in ("up","down"):
      for e,b in {(x[1+1],x[3]) for x in g if x[0]==sn}: g.setdefault((sn,d,e,b),{})
  pr=[];tk=[]; Z=np.zeros(len(C),int); at={q:[C.index(f"{q}_{o}") for o in OUT6[:3]] for q in Q3}; at.update({m:[C.index(f"{m}_{t}_third") for t in T3] for m in M3})
  for key,cs in g.items():
    names=list(cs); V={d:np.array([cs[c].get(d,Z) for c in names]).reshape(-1,len(C)) for d in DAYS}
    for q,ix in at.items():
      w1,w2=("with","against") if q in Q3 else ("shortest","longest"); t={d:V[d][:,ix] for d in DAYS}; L={d:np.sign(t[d][:,0]-t[d][:,2]) for d in DAYS}; O={d:V[d][:,2] for d in DAYS}
      for a,b in PAIR:
        for i,c in enumerate(names):
          if a in cs[c] or b in cs[c]:
            l=L[a][i]; x=t[a][i]; y=t[b][i]
            pr.append((*key,a,b,"yes" if a<b else "no",q,c,w1 if l>0 else w2 if l<0 else "none",O[a][i],*x,O[b][i],*y,O[b][i]-y.sum(),y[0] if l>0 else y[2] if l<0 else 0,y[2] if l>0 else y[0] if l<0 else 0))
      for b in DAYS:
        p,r=[d for d in DAYS if d!=b]
        for fn,fl in FL:
          u=v=ct=s=w=mi=ag=0
          for i in range(len(names)):
            if L[p][i]==L[r][i]!=0 and O[p][i]>=fl and O[r][i]>=fl:
              y=t[b][i]; ct+=1; s+=O[b][i]; mi+=y[1]
              if L[p][i]>0: w+=y[0]; ag+=y[2]; u+=O[b][i]
              else: w+=y[2]; ag+=y[0]; v+=O[b][i]
          tk.append((*key,b,f"{p} and {r}","yes" if p<b and r<b else "no",q,fn,ct,s,w,mi,ag,s-w-mi-ag,u,v,O[b].sum()-s,O[b].sum(),*t[b].sum(0)))
  PK=["set","direction","end","base","found_on","taken_on","lean_known_in_time","quantity","cell","lean_on_a"]; PV=["a_starts_outside_window","a_first","a_middle","a_second","b_starts_outside_window","b_first","b_middle","b_second","b_no_result","b_with_the_lean","b_against_the_lean"]
  TK=["set","direction","end","base","taken_on","lean_found_on","lean_known_in_time","quantity","floor"]; TV=["cells_taken","starts_taken","with_the_lean","middle","against_the_lean","taken_with_no_result","taken_in_cells_leaning_first","taken_in_cells_leaning_second","starts_skipped","all_starts_outside_window","all_first","all_middle","all_second"]
  compare("pairs",pd.DataFrame(pr,columns=PK+PV),files["pairs"],PK,PV,kind); compare("would-take",pd.DataFrame(tk,columns=TK+TV),files["would-take"],TK,TV,kind); print(kind,"compared",flush=True)
print("COMPARED",dict(cmp_),"cells",cmp_["counts"]+cmp_["pairs"]+cmp_["would-take"]); print("DIFFERENCES",sum(bad.values()),dict(bad)); print(ex)
