# every markets-data commit with a session line: authorship (c) by the old span start against the new; plus the KeyError window and order effects
import sys,subprocess,datetime as dt,collections
sys.path.insert(0,"/home/user/wt/b1009")
from tools.kgraph import ingest_artifacts as A
R="/home/user/markets-data"
HEAD=subprocess.run(["git","-C",R,"rev-parse","HEAD"],capture_output=True,text=True).stdout.strip()
def g(*a): return subprocess.run(["git","-C",R,*a],capture_output=True,text=True,check=True).stdout
log=[]
for ch in g("log",HEAD,"--format=%H%x00%cI%x00%B%x01").split("\x01"):
    if ch.strip():
        h,t,m=ch.strip().split("\x00",2); f=A.SESSION_RE.findall(m); log.append((h,A._time(t),f[-1] if f else None,m.split("\n")[0]))
md={h:(t,s,x) for h,t,s,x in log}
adds=g("log",HEAD,"--diff-filter=A","--format=%H","--",f"{A.PAPER_REL}/run-plans/run-*.json").split()
snap=A.read_snapshot(R,{"markets-data":R},data_rev=HEAD)
new=snap["sessions"]; runs=snap["runs"]
old={}
for sid,s in new.items():
    st=[A._time(d.get("started_at")) for _,d in runs.values() if d.get("session")==sid and A._time(d.get("started_at"))]
    old[sid]=dict(s,start=min(st) if st else s["start"])
for sid,sp in old.items(): sp["open"]=not any(o["start"]>sp["start"] for k,o in old.items() if k!=sid)
print("commits",len(log),"sessions",len(new),"plan adds",len(adds))
for sid in new:
    if old[sid]["start"]!=new[sid]["start"] or old[sid]["open"]!=new[sid]["open"]:
        print(sid,"old",old[sid]["start"],"new",new[sid]["start"],"open",old[sid]["open"],new[sid]["open"])
ch=0
def inside(sp,t): return sp["start"]<=t and (t<=sp["end"] or sp["open"])
tot=collections.Counter()
for h,t,s,x in log:
    if s not in new: continue
    o,n=inside(old[s],t),inside(new[s],t); tot[(o,n)]+=1
    if o!=n:
        a=A.authorship("markets-data",h,runs,{h:{"author":"","time":t.isoformat(),"session":s}},old)["authoring_run"]
        print("TURNED",h[:8],t,s[-6:],o,n,"adds a plan" if h in adds else "ADDS NO PLAN","| before:",a[:40],"|",x[:110])
print(tot)
# plans added by a commit whose session line is not of the session the plan names
import json
