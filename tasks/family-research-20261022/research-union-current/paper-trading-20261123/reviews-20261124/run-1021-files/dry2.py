import sys,json,shutil,subprocess,types,collections
from pathlib import Path
sys.path.insert(0,"/home/user/wt/b1009")
from tools.kgraph import ingest_artifacts as A, ingest_agent_runs as I, extract
from tools.kgraph.store import GraphStore
R=Path("/home/user/markets-data"); G=Path("/home/user/tmp-pytest/1021-graph2"); shutil.rmtree(G,ignore_errors=True); shutil.copytree(R/"graph",G)
s=GraphStore(R,graph_dir=G); orig=s.write; last={}
def w(n,e,**k): last["n"],last["e"]=n,e; return orig(n,e,**k)
s.write=w
before={x["id"]:x["attrs"] for t in("AgentRun","Artifact","Metric") for x in s.nodes(t)}
def g(*a): return subprocess.run(["git",*a],capture_output=True,text=True,check=True).stdout
print("data head",g("-C",str(R),"log","-1","--format=%h %cI").strip())
h0={r:len(s.history(I.run_id(r))) for r in(221,244)}
print("runs load 1",I.agent_runs(s))
c=collections.Counter(); ex=[]
bylines=collections.Counter(x["id"] for x in last["n"] if x["type"]=="AgentRun")
print(" run lines given",sum(bylines.values()),"of runs",len(bylines),"| runs new",sum(1 for r in bylines if r not in before),"| 221/244 history",h0,{r:len(s.history(I.run_id(r))) for r in(221,244)})
for r in bylines:
    if r in before:
        a=s.node(r)["attrs"]; ks=tuple(sorted(k for k in set(a)|set(before[r]) if a.get(k)!=before[r].get(k))); c[ks]+=1
for k,v in c.most_common(12): print("  ",v,k)
print("runs load 2",I.agent_runs(s)); print("runs load 3",I.agent_runs(s))
newest={}
for i,l in enumerate(open(R/I.RUNS_FILE),1): newest[json.loads(l)["run"]]=i
print(" runs whose newest revision is not its newest line:",[r for r,i in newest.items() if s.node(I.run_id(r))["attrs"]["line_start"]!=i])
dirs={k:str(v) for k,v in extract.repo_dirs(R,"/home/user/Markets",None).items()}; print(dirs)
snap=A.read_snapshot(R,dirs)
r=A.ingest(s,snap); print("artifacts load 1",r["written"],r["by_set"],r["by_basis"],"metrics",r["metrics"],"skipped",r["skipped"],"runs skipped",r["runs_skipped"][:5])
new=[];rev=collections.Counter(); auth=[]
for x in s.nodes("Artifact"):
    b=before.get(x["id"]); a=x["attrs"]
    if b is None: new.append(x["id"]); continue
    if a!=b:
        rev[tuple(sorted(k for k in set(a)|set(b) if a.get(k)!=b.get(k)))]+=1
        if a["authoring_run"]!=b.get("authoring_run"): auth.append((x["id"].split(":",2)[-1].rsplit("/",1)[-1],a["version"][:7],b["version"][:7],str(b.get("authoring_run"))[:44],"->",a["authoring_run"][:60]))
print(" new artifacts",len(new),collections.Counter(i.rsplit("/",1)[0][-40:] for i in new)); print(" revised",[*rev.items()])
same=[z for z in auth if z[1]==z[2]]; print(" same version, other author",len(same)); print(collections.Counter((z[3],z[5]) for z in same)); print(" version moved and author changed",[z for z in auth if z[1]!=z[2]])
print(" newly author by run basis:",[(x["id"].rsplit("/",1)[-1],x["attrs"]["authoring_run"],x["attrs"]["version"][:7]) for x in s.nodes("Artifact") if _t(x) ] if (_t:=lambda x:str(x["attrs"].get("authoring_basis")).startswith(("outcome","two"))) else "")
r=A.ingest(s,A.read_snapshot(R,dirs)); print("artifacts load 2",r["written"])
print("55d8ab3d artifacts",[f["id"] for f in snap["files"] if f["sha"].startswith("55d8ab3d")])
named={c for _,c,*_ in A.NAMED_CREDITS}|{"cd9c7fd","74006f2","931b2b3","b12d8ef","ce6deb7"}
print("artifacts at a named or left-out commit",[(f["id"],f["sha"][:7]) for f in snap["files"]+snap["heads"] if f["sha"][:7] in named])
# old rules on the same snapshot: 816c88d (H-5, H-6 absent)
def mod(rev):
    m=types.ModuleType("tools.kgraph._o"); m.__package__="tools.kgraph"; exec(compile(g("-C","/home/user/Markets","show",f"{rev}:tools/kgraph/ingest_artifacts.py"),"o","exec"),m.__dict__); return m
o=mod("816c88d")
for f in snap["files"]+snap["heads"]:
    q=(f["repo"],f["sha"],snap["runs"],snap["info"][f["repo"]],snap["sessions"]); a,b=o.authorship(*q)["authoring_run"],A.authorship(*q)["authoring_run"]
    if a!=b: print(" DIFF",f["id"].rsplit("/",1)[-1],f["sha"][:7],snap["info"][f["repo"]][f["sha"]],"|",a,"->",b)
print("listed",len(snap["files"]+snap["heads"]))
print("check_all",s.check_all()[:3])
B=[(n,d) for n,(_,d) in snap["runs"].items() if A._is_builder(d) and n>=900]
print("builder runs from 900:",len(B),"with commits field",[n for n,d in B if d.get("commits")],"code_commit",[n for n,d in B if d.get("code_commit")])
print("192",snap["runs"][192][1].get("started_at"), g("-C",str(R),"log","-1","--format=%cI %s","a3b0687"))
shutil.rmtree(G)
