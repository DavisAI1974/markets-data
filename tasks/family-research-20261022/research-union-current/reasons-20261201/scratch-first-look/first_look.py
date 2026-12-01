# SCRATCH READ by the main session (not a kept program; PROVISIONAL AND GROSS; each trade day and direction its own; counts as they are).
# For every historic trade: three readings of the L1 layers at the tick before its start, laid against its third by ticks.
import pandas as pd, pyarrow.parquet as pq, collections, sys
L="/home/user/out/layers/L1"; R="/home/user/out/rows"
for d in ("20231002","20231003","20231017"):
    t=pd.read_csv(f"{R}/{d}/afterwards/prebirth/research-prebirth-trades-{d}.csv",usecols=["trade","direction","third_by_ticks"])
    b=pq.read_table(f"{L}/research-layers-{d}-book.parquet",columns=["trade","side","level","size","orders","size_carried_over_weekend"]).to_pandas()
    best=b[b.level==0].pivot(index="trade",columns="side",values="size")
    tot=b.groupby(["trade","side"])["size"].sum().unstack()
    near=b[b.level<5].groupby(["trade","side"])["size"].sum().unstack()
    sides=list(best.columns)
    m=pq.read_table(f"{L}/research-layers-{d}-mbo.parquet").to_pandas()
    c=m[(m.span=="last_20s")&(m.action=="C")&(m["where"].str.contains("best"))&(~m["where"].str.contains("away"))]
    pulled=c.groupby(["trade","side"])["size"].sum().unstack().reindex(t.trade).fillna(0)
    def word(df,a,bb):
        x=df[a].reindex(t.trade).values; y=df[bb].reindex(t.trade).values
        return ["bid larger" if p>q else "ask larger" if q>p else "equal" for p,q in zip(x,y)]
    bid,ask=[s for s in sides if str(s).upper().startswith("B")][0],[s for s in sides if str(s).upper().startswith("A")][0]
    t["size at the best"]=word(best,bid,ask); t["size of the first five levels"]=word(near,bid,ask); t["size of the whole book"]=word(tot,bid,ask)
    pb=[k for k in pulled.columns if str(k).upper().startswith("B")]; pa=[k for k in pulled.columns if str(k).upper().startswith("A")]
    x=pulled[pb].sum(axis=1).values if pb else 0; y=pulled[pa].sum(axis=1).values if pa else 0
    t["size pulled at the best, last 20 s"]=["more pulled from the bid" if p>q else "more pulled from the ask" if q>p else "equal or none" for p,q in zip(x,y)]
    print(f"== trade day {d}  (sides in the book file: {sides}; where words: {sorted(m['where'].unique())[:6]}; actions: {sorted(m.action.unique())})")
    for r in ["size at the best","size of the first five levels","size of the whole book","size pulled at the best, last 20 s"]:
        for dr in sorted(t.direction.unique()):
            g=t[t.direction==dr].groupby([r,"third_by_ticks"]).size().unstack(fill_value=0)
            cols=[c for c in ["shortest","middle","longest"] if c in g.columns]
            print(f"  {r} | {dr}: "+" ; ".join(f"{i}: "+" | ".join(str(g.loc[i,c]) for c in cols) for i in g.index)+f"   (shortest | middle | longest)")
