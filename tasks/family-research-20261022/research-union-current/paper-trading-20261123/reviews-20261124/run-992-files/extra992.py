"""Reviewer 992: the labels, the settlement window, no-exit counts, the first twelve lines, starts by gap, and the time from the start tick to the end of its event."""
import count992_lib as L, numpy as np, csv, collections, pyarrow.parquet as pq
O=L.OUT
for d in L.DAYS:
    D=L.load(d); K=L.kinds(D)
    for x,q in K.items():
        if x[:4]=="rule": continue
        k=np.searchsorted(D.pos,np.array(q["pos"])); t=D.at[D.evend[k]]-D.at[k]; me=np.array(q["me"])
        no={e:int((L.exits(D,k,me,e)<0).sum()) for e in L.EX}; ins={e:int(((L.exits(D,k,me,e)<=D.evend[k])&(L.exits(D,k,me,e)>=0)).sum()) for e in ("exit_state","hold_state_ends")}
        print(d,x,"microseconds from the start tick to its event's last tick: smallest, middle one, largest",t.min()/1e3,np.sort(t)[len(t)//2]/1e3,t.max()/1e3,"| no exit tick",no,"| exit inside the start's own event",ins)
    r=[0]*4; tot=0
    k=np.concatenate([np.searchsorted(D.pos,np.array(q["pos"],np.int64)) for x,q in K.items() if x[:4]=="rule" and len(q["pos"])]); me=np.concatenate([q["me"] for x,q in K.items() if x[:4]=="rule" and len(q["pos"])])
    print(d,"rules lines, no exit tick",{e:int((L.exits(D,k,me,e)<0).sum()) for e in L.EX},"in the settlement window",int(D.settle[k].sum()))
    B=list(csv.DictReader(open(O+f"research-cases-price-{d}.csv")))
    print(d,"program: end before exit_state",sum(1 for r in B if r["exit_state_position_on_tape"] and r["program_end_position_on_tape"] and int(r["exit_state_position_on_tape"])>int(r["program_end_position_on_tape"])),"of",len(B),"; ends before mark_50",sum(int(r["program_end_ticks"])<50 for r in B),"before mark_200",sum(int(r["program_end_ticks"])<200 for r in B))
    print(d,"cell_size at program start",collections.Counter((r["direction"],r["cell_size"]) for r in B)); print(d,"cells n03",collections.Counter((r["direction"],r["cell_n03"]) for r in B))
    h=pq.read_table(O+f"research-cases-starts-hump-start-{d}.parquet",columns=["direction","cell_ex","cell_dp"]).to_pylist(); print(d,"hump cell_ex",collections.Counter((r["direction"],r["cell_ex"]) for r in h))
c=list(csv.DictReader(open(O+"research-cases-price-columns.csv"))); print(len(c),collections.Counter(r["known"] for r in c),"empty",[r for r in c if not r["known"].strip()])
c=list(csv.DictReader(open(O+"research-cases-starts-columns-move-first-step-move-second-step-rule-opening-hump-start.csv"))); print(len(c),collections.Counter((r["file"],r["known"]) for r in c))
B0=list(csv.DictReader(open(O+"research-cases-price-20231002.csv"))); names=set(B0[0]); have={r["column"] for r in csv.DictReader(open(O+"research-cases-price-columns.csv"))}; print("columns with no line",names-have)
for k in ("move-first-step","move-second-step","rule-opening","hump-start"): print(k,"columns with no line",set(pq.read_schema(O+f"research-cases-starts-{k}-20231002.parquet").names)-{r["column"] for r in c if k in r["file"]})
print("files",len(__import__("glob").glob(O+"*")))
import glob
for f in ("research-cases-starts-columns-hump-start.csv","research-cases-starts-columns-move-first-step.csv"): print(f,sum(1 for _ in open(O+f))-1)
w=[r for r in csv.DictReader(open(O+"research-cases-price-would-take.csv")) if r["base"]=="every start" and r["exit"]=="mark_200" and r["floor"]==r["floor"]]
for r in w[:2]: print({k:r[k] for k in r if k[:5] in("taken","with_","not_a","again","all_w","all_n","all_a","slide")})
for r in ["CX15","CX04","CL01"]:
    print(r,[(f.split("/")[-1],len(pq.read_table(f))) for f in glob.glob(O+f"*{r}*")])
