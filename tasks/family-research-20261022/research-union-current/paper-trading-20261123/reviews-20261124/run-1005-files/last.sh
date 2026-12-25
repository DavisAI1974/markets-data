export GIT_OPTIONAL_LOCKS=0; REL=tasks/family-research-20261022/research-union-current/paper-trading-20261123; R=/home/user/markets-data; O=/home/user/out/r1005
S=$O/scratch/$REL; rm $S/run-plans $S/transcripts; cp -r $R/$REL/run-plans $S/run-plans; mkdir $S/transcripts; for r in 0994 0998 1003 0949; do cp $R/$REL/transcripts/run-$r.json* $S/transcripts/; done
cd /home/user/wt/b1003
for r in 994 998 1003 949; do for d in $R $O/scratch; do python3 -B -m tools.kgraph.run_plan check --data $d --run $r 2>&1 | sed "s#$d#D#g" > $O/pc-$(basename $d)-$r.txt; echo "$r $d rc ${PIPESTATUS[0]}"; done; diff $O/pc-markets-data-$r.txt $O/pc-scratch-$r.txt && echo "check $r same"; done
python3 -B - <<'P'
import sys,collections,json,subprocess
from pathlib import Path
sys.path.insert(0,'.')
import tools.kgraph.ingest_agent_runs as g
from tools.kgraph.store import GraphStore
for d in ('/home/user/markets-data','/home/user/out/r1005/scratch'):
    st=GraphStore(d); st.write=lambda n,e,written_by=None:{"nodes":collections.Counter(x["type"] for x in n),"edges":len(e),"runs":sorted({x["attrs"].get("run") for x in n if x["type"]=="AgentRun"})}
    try:
        r=g.agent_runs(st);print(d,"would write",r["nodes"],r["edges"],"runs",len(r["runs"]),r["runs"][:3],r["runs"][-12:])
    except Exception as e:print(d,type(e).__name__,e)
import tools.kgraph.ingest_artifacts as ia
def spans(f):
    ls={}
    for x in open(f):
        x=json.loads(x);ls[x["run"]]=x
    s=collections.defaultdict(list);e=collections.defaultdict(list)
    for x in ls.values():
        if x.get("session"):
            t=ia._time(x.get("started_at"));u=ia._time(x.get("ended_at"))
            if t:s[x["session"]].append(t)
            if u:e[x["session"]].append(u)
    return {k:(min(s[k]),max(s[k]+e[k])) for k in s}
b,a=spans('/home/user/out/r1005/before.jsonl'),spans('/home/user/out/r1005/after.jsonl')
log=subprocess.run(["git","-C","/home/user/markets-data","log","HEAD","--format=%H%x00%cI%x00%B%x01"],capture_output=True,text=True).stdout
for k in b:
    if b[k]!=a[k]:
        out=[]
        for c in log.split("\x01"):
            if not c.strip():continue
            h,t,m=c.strip().split("\x00",2);f=ia.SESSION_RE.findall(m)
            if f and f[-1]==k and b[k][0]<=ia._time(t)<a[k][0]:out.append((h[:8],t,m.splitlines()[0][:90]))
        print("SPAN",k,[str(x) for x in b[k]],"->",[str(x) for x in a[k]],"main-session commits between old and new start",out)
P
MARKETS_DATA=$R python3 -B -m pytest tests/agent_program/test_run_record.py -q -rs -s -p no:cacheprovider --basetemp=/home/user/tmp-pytest/r1005 -k "correct_start or every_kept or same_bytes or same_agent_id or t8 or 5af204d1" 2>&1 | tail -15; rm -rf /home/user/tmp-pytest/r1005
sha256sum $R/$REL/agent-runs.jsonl; git -C $R status --short | head -5
