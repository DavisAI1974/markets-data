import sys,json,gzip,subprocess,time,tempfile,os,collections
from pathlib import Path
sys.path.insert(0,"/home/user/wt/b1009")
from tools.kgraph import ingest_artifacts as A, run_plan, run_record, ingest_agent_runs as I
from tools.kgraph.store import GraphStore
from tools.kgraph import extract
R="/home/user/markets-data"
def g(*a): return subprocess.run(["git","-C",R,*a],capture_output=True,text=True,check=True).stdout
# 1 a kept transcript with its last third of lines cut, or a middle reply changed: do the new assertions on the live file still hold
rel=f"{R}/{A.PAPER_REL}/transcripts/run-0994.jsonl.gz"; L=gzip.open(rel).read().splitlines(True)
full=run_record.figures_of(b"".join(L)); d=tempfile.mkdtemp(dir="/home/user/out/r1021")
cut=b"".join(L[:len(L)*2//3]); p=Path(d)/"run-0994.jsonl.gz"; p.write_bytes(gzip.compress(cut))
f=run_record.figures_of(cut); print("994 cut: first same",f["first"]==full["first"],"wall",full["wall_clock_ms"],"->",f["wall_clock_ms"],"| run_plan first same",run_plan._read_transcript(p)["first"]==run_plan._read_transcript(Path(rel))["first"])
# 2 the time between the two git logs
t=time.time(); out=g("log","HEAD","--format=%H%x00%cI%x00%B%x01"); print("first log s",round(time.time()-t,3))
# 3 newest markets-data commits without a session line
n=0;tot=0;last=None
for ch in out.split("\x01"):
    if ch.strip():
        h,c,m=ch.strip().split("\x00",2)
        if c>="2026-11-24T17:00": 
            tot+=1
            if not A.SESSION_RE.findall(m): n+=1; last=last or (h[:8],c)
print("since 11-24 commits",tot,"without a session line",n,"newest such",last)
# 4 the listed artifacts whose author changes
dirs=extract.repo_dirs(Path(R),"/home/user/wt/b1009",None); s=A.read_snapshot(R,{k:str(v) for k,v in dirs.items()})
old={}
for sid,sp in s["sessions"].items():
    st=[A._time(x.get("started_at")) for _,x in s["runs"].values() if x.get("session")==sid and A._time(x.get("started_at"))]
    old[sid]=dict(sp,start=min(st) if st else sp["start"])
c=collections.Counter(); ex=[]
for x in s["files"]+s["heads"]:
    a=A.authorship(x["repo"],x["sha"],s["runs"],s["info"][x["repo"]],old)["authoring_run"]; b=A.authorship(x["repo"],x["sha"],s["runs"],s["info"][x["repo"]],s["sessions"])["authoring_run"]
    c[a==b]+=1
    if a!=b: ex.append((x["id"].rsplit("/",1)[-1],x["sha"][:8]))
print("artifacts same/changed",dict(c)); print(ex)
# 5 the real graph's revisions of runs 221 and 244 now, per line
st=GraphStore(R)
for r in (221,244):
    print(r,[h["attrs"]["line_start"] for h in st.history(I.run_id(r))])
print("runs with more revisions than lines:")
ln=collections.Counter(json.loads(l)["run"] for l in open(f"{R}/{I.RUNS_FILE}"))
print([(r,len(st.history(I.run_id(r))),k) for r,k in ln.items() if len(st.history(I.run_id(r)))>k])
