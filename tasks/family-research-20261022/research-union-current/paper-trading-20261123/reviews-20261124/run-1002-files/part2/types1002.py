"""Reviewer 1002 part 2: one type a column in every starts file; the starts of other kinds placed with a program figure read past the start tick, the program trade's direction the same / either."""
import glob,collections,bisect,numpy as np,pyarrow.parquet as pq
T=collections.defaultdict(set); [T[z.name].add(str(z.type)) for f in glob.glob("/home/user/out/ends/starts/*.parquet") for z in pq.read_schema(f)]
print("columns",len(T),"with more than one type or null",{a:b for a,b in T.items() if len(b)>1 or "null" in b})
for d in ("20231002","20231003","20231017"):
    c=f"/home/user/out/rows/{d}/crypto-ng-tick/crypto-ng-tick-"; L=pq.read_table(c+f"line-20s-{d}.parquet",columns=["moment_received_ns","position_on_tape"]); at=L[0].to_numpy(); pos=L[1].to_pylist()
    P=pq.read_table(c+f"program-trades-{d}.parquet",columns=["side","onset_position_on_tape","onset_received_ns"]).to_pylist(); W=[]
    for r in P:
        j=int(np.searchsorted(at,r["onset_received_ns"],"right"))-1; q=pos[j] if at[j]==r["onset_received_ns"] and pos[j] is not None else -1
        if q>r["onset_position_on_tape"]: W.append((r["onset_position_on_tape"],q,"up" if r["side"]=="buy" else "down"))
    s=collections.Counter(); e=collections.Counter()
    for f in glob.glob(f"/home/user/out/ends/starts/*-{d}.parquet"):
        k=f.split("ends-starts-")[1][:-17]
        if k=="program": continue
        t=pq.read_table(f,columns=["start_position_on_tape","direction"])
        for p,w in zip(t[0].to_pylist(),t[1].to_pylist()):
            h=[x for a,b,x in W if a<=p<b]
            if h: e[k]+=1; s[k]+=w in h
    print(d,"program figures read past their own tick",len(W),"| other kinds' starts standing between: same direction",sum(s.values()),dict(s),"| either direction",sum(e.values()),dict(e))
