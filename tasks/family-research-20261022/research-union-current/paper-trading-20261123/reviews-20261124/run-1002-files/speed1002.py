"""Reviewer 1002: is `speed_figure_at_start_tick` a number of trades or a size? Program starts, the trades of the 20 seconds up to the start tick counted from the tape-trades file both ways."""
import numpy as np, pyarrow.parquet as pq
for d in ("20231002","20231003","20231017"):
    f=f"/home/user/out/rows/{d}/crypto-ng-tick/crypto-ng-tick-tape-trades-{d}.parquet"; s=pq.read_schema(f).names
    if d=="20231002": print(s)
    t=pq.read_table(f); p=t["position_on_tape"].to_numpy(); at=t["received_time_ns"].to_numpy(); sz=t["size"].to_numpy(); side=np.array(t["side"].to_pylist(),object)!=None
    r=pq.read_table(f"/home/user/out/ends/starts/ends-starts-program-{d}.parquet",columns=["start_position_on_tape","speed_figure_at_start_tick"]); k=r[0].to_numpy(); v=r[1].to_numpy()
    n=len(k); a=b=0; ex=[]
    for x,y in zip(k,v):
        i=int(np.searchsorted(p,x)); m=(p<=x)&(at>at[i]-20*10**9)&side; c,z=int(m.sum()),int(sz[m].sum()); a+=c==y; b+=z==y; ex.append((int(x),int(y),c,z))
    print(d,"program starts",n,"| figure = number of trades",a,"| figure = size bought and sold",b,"| first five (start, figure, trades, size)",ex[5:10])
