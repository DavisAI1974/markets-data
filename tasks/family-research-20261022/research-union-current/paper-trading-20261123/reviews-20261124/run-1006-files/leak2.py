import csv,re,collections,glob
import pyarrow.parquet as pq
rows=list(csv.DictReader(open("/home/user/out/b1004/known-at-entries-proposed.csv",newline="")))
R=re.compile(r"calc-research_columns\.(leg__|bid_run__|ask_run__|hump__|hump_between_ticks__)")
c=collections.Counter(); L=collections.defaultdict(list)
for r in rows:
    if r["proposed_place"].startswith("beside"):
        m=R.search(r["column"])
        if m: c[(r["layer"],m.group(1))]+=1; L[r["layer"]].append(r["column"])
for k,v in sorted(c.items()): print(v,k)
print({k:len(v) for k,v in L.items()})
W=re.compile(r"_at_end|at_ended|how_it_ended|ended_on|hump__next_|ticks__next_|steps_in_all|leg__end_|run__end_|given_back")
for l,v in L.items(): print(l,"of them naming an end, a next_ or steps_in_all",sum(bool(W.search(x)) for x in v))
for d in("20231002","20231003","20231017"):
    for l in ("pieces","marks"):
        for f in sorted(glob.glob(f"/home/user/out/rows/{d}/afterwards/combine/**/research-combine-{l}*",recursive=True))[:3]:
            print(f)
            if f.endswith(".parquet"): 
                n=pq.ParquetFile(f).schema_arrow.names; get=lambda c: pq.read_table(f,columns=[c]).column(0).to_pylist()
            else:
                import gzip
                o=gzip.open(f,"rt",newline="") if f.endswith(".gz") else open(f,newline="")
                rd=list(csv.DictReader(o)); n=list(rd[0]); get=lambda c:[x[c] for x in rd]
            for c1 in ("calc-research_columns.leg__given_back","calc-research_columns.leg__exhaustion_20s_at_end","calc-research_columns.hump__how_it_ended","calc-research_columns.hump__next_bid_step_same_event","calc-research_columns.hump__dipole_60s_at_ended","calc-research_columns.hump_between_ticks__how_it_ended","calc-research_columns.bid_run__given_back"):
                if c1 in n: print("  ",c1,dict(collections.Counter(get(c1)).most_common(6)))
# words placed among the whole trade day, whose name does not itself carry a figure column
for l in ("research-combine-pieces","research-combine-marks"):
    print(l,[r["column"] for r in rows if r["layer"]==l and r["proposed_place"].startswith("beside") and not re.match(r"rows\.|calc-|which is|change since|rule ",r["column"])])
