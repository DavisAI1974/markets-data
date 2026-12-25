import pandas as pd, glob, os, sys
E="/home/user/out/rows/20231017/afterwards/ends-20261225/all-three-trade-days"
T=pd.concat([pd.read_csv(f) for f in sorted(glob.glob(E+"/tables/ends-tables-counts-*.csv"))])
G=pd.concat([pd.read_csv(f) for f in sorted(glob.glob(E+"/guard/ends-guard-counts-*.csv"))])
print(T.shape, G.shape); print(sorted(G.set.unique())); print(T.end.unique()); print(T.trade_day.unique())
T.to_pickle("/home/user/out/main/T.pkl"); G.to_pickle("/home/user/out/main/G.pkl")
b=T[T.quote=="both"]
print(b.groupby("start_kind").starts_outside_window.max().to_string())
