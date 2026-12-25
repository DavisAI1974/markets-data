import sys,shutil,json
from pathlib import Path
sys.path.insert(0,"/home/user/wt/b1009")
from tools.kgraph import ingest_agent_runs as I
from tools.kgraph.store import GraphStore
R=Path("/home/user/markets-data"); G=Path("/home/user/tmp-pytest/1021-graph"); shutil.rmtree(G,ignore_errors=True); shutil.copytree(R/"graph",G)
s=GraphStore(R,graph_dir=G)
orig=s.write; 
def w(n,e,**k):
    print(" given",len(n),len(e),"runs",[ (x["id"],x["attrs"]["line_start"]) for x in n if x["type"]=="AgentRun"][:80] if len(n)<100 else len(n))
    return orig(n,e,**k)
s.write=w
for i in range(4):
    print("load",i+1,I.agent_runs(s))
recs={}
for i,l in enumerate(open(R/I.RUNS_FILE),1):
    d=json.loads(l); recs.setdefault(d["run"],[]).append(i)
bad=[int(x) for x in sys.argv[1:]]
for r in (179,221,244,*bad):
    print(r,"lines of record",recs.get(r),"history line_starts",[h.get("attrs",{}).get("line_start") for h in s.history(I.run_id(r))])
shutil.rmtree(G)
