"""Reviewer 1002 part 2: hump_had_ended_before_the_start_tick by place beside by nanosecond; e1-two-readings.csv made again whole; of the other kinds' among-program speed word, the starts whose set holds a figure read past the tick; the speed text's truth on every kind."""
import sys,io,contextlib
day=sys.argv[1]
src=open("/home/user/out/r1002/count1002_byplace.py").read().split("# ---------------------------------------------------------------- the tables and the guard")[0]
buf=io.StringIO()
with contextlib.redirect_stdout(buf): exec(src)
print(day,"starts part again, differences",dict(bad))
q=K["hump-no-trade"]; hh=q["hump"].astype(int); k=q["k"]
ns=he[hh]<=at[k]; pl=heread[hh]<=k; f=np.array([z=="yes" for z in pq.read_table(OUT/"starts"/f"ends-starts-hump-no-trade-{day}.parquet",columns=["hump_had_ended_before_the_start_tick"])[0].to_pylist()])
print(day,"had_ended: file yes",int(f.sum()),"by nanosecond",int(ns.sum()),"by place",int(pl.sum()),"lines that differ file/by place",int((f!=pl).sum()))
k,me,o,J,X,N=RES["program"]; A=np.full(len(k),-1)
for m in (1,-1): w=me==m; A[w]=ST[m]["fe"](k[w]+1)
B=J["exit_state"]; rows={int(r["start_position_on_tape"]):r for r in csv.DictReader(open(OUT/"e1-two-readings.csv")) if r["trade_day"]==day}; bad2=collections.Counter()
mine=[i for i in range(len(k)) if A[i]!=B[i]]
print(day,"e1 file lines",len(rows),"mine",len(mine),"same starts",sorted(rows)==sorted(pos[k[mine]].tolist()))
for i in mine:
    r=rows[int(pos[k[i]])]; sv=lambda p:"" if B[i]<0 else str(int(chgof(p,me[i:i+1],o[i:i+1],B[i:i+1])[0]))
    want=dict(trade=str(P[int(K["program"]["row"][i])]["trade"]),direction="up" if me[i]>0 else "down",origin_position_on_tape=str(pos[o[i]]),first_exit_state_after_the_start_tick=str(pos[A[i]]),where_it_stands="before the origin" if A[i]<o[i] else "at the origin" if A[i]==o[i] else "after the origin",first_exit_state_after_the_origin="" if B[i]<0 else str(pos[B[i]]),exit_state_stood_at_origin="yes" if ST[me[i]]["e"][o[i]] else "no",bid_change_origin_to_first_after_the_origin=sv(bid),ask_change_origin_to_first_after_the_origin=sv(ask))
    assert set(want)|{"trade_day","start_position_on_tape"}==set(r)
    for c,v in want.items(): bad2[c]+=v!=r[c]
print(day,"e1 cells that differ",{a:b for a,b in bad2.items() if b})
last={}   # the last tape position each program trade's stored figure has read
pp=pk[order]; leak=collections.Counter()
lp20=np.array([-1 if z is None else z for z in l20pos]); 
def lastpos(z): j=int(np.searchsorted(l20at,at[z],"right"))-1; return lp20[j] if l20at[j]==at[z] else -1
LP=np.array([lastpos(int(z)) for z in pp]); sd=np.array([1 if P[r]["side"]=="buy" else -1 for r in order])
for kind,q in K.items():
    for z,m in zip(q["k"].tolist(),q["me"].tolist()):
        a_,b_=np.searchsorted(pp,np.searchsorted(at,at[z])),np.searchsorted(pp,z,"right")
        if a_<b_ and ((LP[a_:b_]>pos[z])&(sd[a_:b_]==m)).any(): leak[kind]+=1
print(day,"starts placed with a program figure read past the start tick, by kind",dict(leak))
