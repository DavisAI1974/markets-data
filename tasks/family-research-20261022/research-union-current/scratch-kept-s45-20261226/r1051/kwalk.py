# own walk (plain dict a side, best K found afresh by heapq at EVERY exchange event's end), trade day 2023-10-02 (begins at a cleared book)
import heapq, sys, numpy as np, pyarrow as pa, pyarrow.parquet as pq
sys.path.insert(0,"/home/user/Markets")
from root import tape, price_swings as PS
day="20231002"; td=PS.parse_trade_day(day); rows="/home/user/out/rows/"+day
from pathlib import Path
rows=Path(rows)
C=["position_on_tape","received_time_ns","ends_exchange_event","action","side","touched_price","touched_line_size_after","left_price","left_line_size_after"]
t=pa.concat_tables([pq.read_table(p,columns=C) for p in tape.stored_row_files(rows,td)])
g={p for p,_ in tape.rows_for_calculations(rows,td,[])}
v=[t[c].to_pylist() for c in C]; B={"B":{},"A":{}}; K=(2,3,5,10); prev={k:0 for k in K}; came={k:[] for k in K}; ends=0
for pos,rec,end,act,sd,tp,ta,lp,la in zip(*v):
    if act=="R": B["B"].clear(); B["A"].clear()
    elif sd in B and tp is not None:
        for p,z in ((tp,ta),(lp,la)):
            if p is None: continue
            if z: B[sd][p]=z
            else: B[sd].pop(p,None)
    if end and pos in g:
        ends+=1
        b=[B["B"][p] for p in heapq.nlargest(10,B["B"])]; a=[B["A"][p] for p in heapq.nsmallest(10,B["A"])]
        for k in K:
            x=sum(b[:k])-sum(a[:k]); s=(x>0)-(x<0)
            if s!=prev[k]:
                if s: came[k].append((pos,rec,s))
                prev[k]=s
c=pq.read_table(f"/home/user/out/look-ahead/{day}/research-look-ahead-readings-{day}.parquet",columns=["reading","came_to","moment_received_ns","position_on_tape"]).to_pandas()
print("events' ends",ends)
for k in K:
    q=c[c.reading==f"size_of_the_best_{k}_levels"]
    w=list(zip(q.position_on_tape.astype("int64").tolist(),q.moment_received_ns.tolist(),[1 if x=="up" else -1 for x in q.came_to]))
    print(k,len(w),len(came[k]),"the same" if w==came[k] else "DIFFER")
