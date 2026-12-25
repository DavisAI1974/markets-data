import sys,collections; sys.path.insert(0,"/home/user/out/r1007"); from lib1007 import *
import pandas as pd
F="/home/user/out/r1007/cells-few/"
for day in DAYS:
  D=T(day); sided=set(D.tpos.tolist())
  for k in ("rule-CL17","rule-CL14"):
    f=pq.read_table(f"/home/user/out/r1007/at-tick/ends-at-tick-{k}-{day}.parquet").to_pandas()
    print(day,k,"hit x direction",dict(collections.Counter(zip(f.quote_hit_by_the_rows_trade,f.direction))),"start rows that are in the tape-trades file",sum(p in sided for p in f.start_position_on_tape),"of",len(f))
    o=pq.read_table(f"/home/user/out/r1007/at-tick/ends-at-tick-{k}-{day}.parquet").to_pandas()
    print("   also at the same tick (not no):",{c[5:-10]:int((o[c]!="no").sum()) for c in o if c.endswith("_same_tick")}); print("   same event:",{c[5:-11]:int((o[c]!="no").sum()) for c in o if c.endswith("_same_event")})
  f=D.placed("program"); a,b=f.cell_st01_speed_among_program_so_far,f.cell_st01_speed_among_program_so_far_at_the_tick; print(day,"program starts whose ST-01 cell differs stored/strict",(a!=b).sum(),"own kind == strict",(b==f.cell_st01_speed_among_own_kind_so_far).all(),"no reading in a cell:",{c:int(f[c].str.contains("no reading").sum()) for c in f if c.startswith("cell_")})
  z=D.placed("hump-no-trade"); print("   placed hump-no-trade no-reading",{c:int(z[c].str.contains("no reading").sum()) for c in z if c.startswith(("cell_","size_"))})
c=pq.read_table(F+"ends-cells-counts-program.parquet").to_pandas(); c=c[c.set=="real"]; B=sorted(c.base.unique()); print([ (b,int((c.base==b).sum())) for b in B])
w=pq.read_table(F+"ends-cells-would-take-rule-CX01.parquet").to_pandas(); d=w[w.direction=="down"]; print("CX01 down would-take lines",len(d),"nonzero cells in them",int((d.select_dtypes('number')!=0).sum().sum()))
