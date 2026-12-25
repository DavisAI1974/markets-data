import sys,collections; sys.path.insert(0,"/home/user/out/r1007"); from lib1007 import *
C=lambda x:dict(collections.Counter(x))
for day in DAYS:
  D=T(day); size=np.array([0]*D.n)
  for kind in ("rule-CL14","rule-CL17"):
    a=pq.read_table(f"/home/user/out/r1007/at-tick/ends-at-tick-{kind}-{day}.parquet").to_pandas(); p=D.placed(kind); assert (a.start_position_on_tape==p.start_position_on_tape).all() and (a.direction==p.direction).all()
    k=np.searchsorted(D.pos,a.start_position_on_tape.to_numpy()); up=(a.direction=="up").to_numpy()
    print(day,kind,"starts",len(a),"up",int(up.sum()),"start row is the last row of its event",int((D.evend[k]==k).sum()))
    for d,m,q,o in (("up",up,"ask","bid"),("down",~up,"bid","ask")):
      s=a[m]; pp=p[m]; print("  ",d,f"{q} last step",C(s[f"{q}_way_of_last_step"]),f"{o} last step",C(s[f"{o}_way_of_last_step"]),"size",C(s.size_at_start_tick))
      print("      runs under way at the origin:",f"{q}",C(pp[f"{q}_run_end_direction"]),f"{o}",C(pp[f"{o}_run_end_direction"]),"leg",C(pp.leg_end_direction),"20s line",C(pp.line_20s_at_start_tick),"dipole",C(pp.dipole_60s_at_start_tick))
      if kind=="rule-CL14":
        cnt=collections.Counter(); price=D.ask if q=="ask" else D.bid; side="B" if q=="ask" else "A"
        for x in k[m].tolist():
          b=int(np.searchsorted(D.ev,D.ev[x])); rows=[y for y in range(b,x+1) if D.words[D.act[y]][0]=="T"]; sd=[D.words[D.act[y]][1] for y in rows]
          cnt["trade rows in the event: "+("none" if not rows else "all of the opposing side" if set(sd)=={side} else str(sorted(set(sd))))]+=1
          cnt["a trade of the event at the standing quote's price: "+str(any(D.rp[y]==price[x] for y in rows))]+=1
        print("      ",dict(cnt))
      else: print("      hit quote's last step",C(s.hit_quote_way_of_last_step))
