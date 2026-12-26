import numpy as np, pyarrow.parquet as pq
O="/home/user/out/look-ahead"
for day in ("20231002","20231003","20231017"):
    R=["size_at_the_best_quote","size_of_the_best_5_levels","line_20s_side","line_20s_turn","flow_300s_turn"]
    cols=["kind","way","position_on_tape","received_ns","event_began_received_ns","event_ended_received_ns","exchange_event","undone_after_ns","went_on_steps"]+[f"{r}_{x}" for r in R for x in ("stood","since_ns")]
    t=pq.read_table(f"{O}/{day}/research-look-ahead-moves-{day}.parquet",columns=cols).to_pandas()
    q=t[t.kind!="print"]; quote=np.unique(q.received_ns.to_numpy()); pr=t[t.kind=="print"].received_ns.to_numpy()
    print("==",day)
    for k in ("bid","ask","print"):
        for w in ("up","down"):
            x=t[(t.kind==k)&(t.way==w)]; s=f"{k} {w} n{len(x)} undone within 1ms/100ms/1s {[(int((x.undone_after_ns<=d).sum())) for d in (1e6,1e8,1e9)]}"
            for r in R:
                y=x[x[f"{r}_stood"]==1]; b=(y.event_began_received_ns-y[f"{r}_since_ns"]).to_numpy().astype(np.int64)
                s+=f" | {r}: with {len(y)}, began at the end of a quote move's event {int(np.isin(b,quote).sum())}"
                if "line" in r or "flow" in r: s+=f", since<=1ms {int((y[f'{r}_since_ns']<=1e6).sum())}"
            print(s)
    p=t[t.kind=="print"]; print("print event end minus own ns tenths",np.percentile(p.event_ended_received_ns-p.received_ns,[0,50,90,100]).tolist())
