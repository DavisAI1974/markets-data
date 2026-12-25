"""Point 5: is every column of every layer with no entry named exactly once in the proposal, by names() itself? Own reading of every file."""
import sys, io, gzip, json, csv, subprocess, collections, pickle
sys.path.insert(0, "/home/user/wt/b1004")
import pyarrow.parquet as pq
from tools.kgraph import signal_packet as sp, known_at as ka
G="/home/user/planes.git"
pro=json.load(open("/home/user/out/b1004/known-at-entries-proposed.json"))
E=collections.defaultdict(list)
for e in pro["entries"]: E[e["layer"]].append(e)
NP=collections.defaultdict(list)
for n in pro["not_placed"]: NP[n["layer"]].append(n["column"])
table=collections.Counter(); tdays={}
for r in csv.DictReader(open("/home/user/out/b1004/known-at-entries-proposed.csv",newline="")):
    table[(r["layer"],r["column"])]+=1; tdays[(r["layer"],r["column"])]=set(r["trade_days"].split())
print("table rows",sum(table.values()),"named twice in the table",[k for k,v in table.items() if v>1][:5])
src=sp.PlaneSource(G); keep={}
real=set()
for day in ("2023-10-02","2023-10-03","2023-10-17"):
    br="root-rows-"+day.replace("-","")
    commit,groups,other=sp.plane_catalog(src,day)
    ls=subprocess.run(["git","--git-dir",G,"ls-tree","-r","--name-only",br],capture_output=True,text=True).stdout.splitlines()
    got=[p for ps in groups.values() for p in ps]
    oth=other if isinstance(other,(list,tuple,set)) else (list(other) if other else [])
    left=[p for p in ls if p not in set(got)]
    print(day,commit[:10],"files",len(ls),"in layers",len(got),"not in a layer",len(left),collections.Counter(p.rsplit(".",1)[-1] for p in left), type(other).__name__)
    keep[day]={}
    bad=collections.Counter(); ex=collections.defaultdict(list); nl=nc=0; has=0; differ=[]
    for key,paths in sorted(groups.items()):
        cols=[];per=set()
        for p in paths:
            b=src.blob(commit,p)
            if p.endswith(".parquet"): c=pq.ParquetFile(io.BytesIO(b)).schema_arrow.names
            else:
                if p.endswith(".gz"): 
                    f=gzip.GzipFile(fileobj=io.BytesIO(b))
                else: f=io.BytesIO(b)
                if ".jsonl" in p: c=sorted({k for l in f for k in json.loads(l)})
                elif ".csv" in p: c=next(csv.reader(io.TextIOWrapper(f,encoding="utf-8",newline="")),[])
                elif ".json" in p: c=sorted(json.load(f))
                elif p.endswith((".txt",".sh")): c=[]
                else: raise SystemExit("kind "+p)
            per.add(tuple(c)); cols+=[x for x in c if x not in cols]
        if len(per)>1: differ.append(key)
        keep[day][key]=(paths,cols)
        if ka.entries_of(key):
            has+=1
            try: ka.resolve(key,cols)
            except Exception as x: bad["existing layer unresolved"]+=1; ex["existing"].append(str(x))
            if key in E or key in NP: bad["proposal names a layer with an entry"]+=1; ex["dup"].append(key)
            continue
        nl+=1; nc+=len(cols)
        for c in cols or [""]:
            real.add((key,c))
            n=sum(ka.names({**e,"columns":{"names":set(e["columns"]["names"])} if isinstance(e["columns"],dict) else e["columns"]},c) for e in E[key])+NP[key].count(c)
            if n!=1: bad[f"named {n} times"]+=1; ex[n].append((key,c))
            if table[(key,c)]!=1: bad["not once in the table"]+=1
            elif day not in tdays[(key,c)]: bad["table's trade days leave this day out"]+=1; ex["days"].append((key,c))
    print("  layers",len(groups),"with entry",has,"no entry",nl,"columns",nc,"bad",dict(bad),{k:v[:4] for k,v in ex.items()},"parts differ",differ)
print("table rows naming no real column",[k for k in table if k not in real][:10],len([k for k in table if k not in real]))
# in-packet entries more than one a layer
print("layers with two or more in-packet entries:",[(l,[(e['kind'],e['pos']) for e in es if e['kind'] in ka.IN_PACKET]) for l,es in E.items() if sum(e['kind'] in ka.IN_PACKET for e in es)>1])
pickle.dump(keep,open("/home/user/out/r1006/keep.pkl","wb"))
