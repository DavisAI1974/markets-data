import sys; sys.dont_write_bytecode=True; sys.path.insert(0,"/home/user/wt/b1004")
from pathlib import Path
import json,re,subprocess
from tools.kgraph import ingest_artifacts as ia
R=Path("/home/user/markets-data"); D={"markets-data":str(R)}
S="session_017eY1WPWdR2YNJdoTKdkycA"
sys.path.insert(0,"/home/user/wt/b1004/tests")
from tests.agent_program import test_ingest_artifacts as T
out={}
for rev in ("d7212362","f5c89c62","HEAD"):
    full=T.git(R,"rev-parse",rev); s=ia.read_snapshot(R,D,data_rev=full); out[rev]=s
    txt=T.git(R,"show",f"{full}:{ia.RUNS_FILE if hasattr(ia,'RUNS_FILE') else T.RUNS_FILE}")
    who={}; bad=[]
    for e in s["files"]+s["heads"]:
        if e["repo"]!="markets-data": continue
        a=ia.authorship("markets-data",e["sha"],s["runs"],s["info"]["markets-data"],s["sessions"]); tag=a["authoring_basis"].split(":")[0]; who[e["id"]]=tag
        if tag.startswith("outside") and s["info"]["markets-data"][e["sha"]]["session"]: bad.append((e["id"].split("/")[-1],e["sha"][:8],s["info"]["markets-data"][e["sha"]]["time"],s["info"]["markets-data"][e["sha"]]["session"][-6:],T._expected_basis(R,txt,e["sha"])))
    out[rev+"w"]=who
    print(rev,"span of this session:",s["sessions"].get(S)); print("  tagged outside although the commit carries a session line:",len(bad)); 
    for b in bad: 
        if b[-1]=="main": print("   check says main:",b)
print("moved from main to outside by f5c89c62:",[k.split("/")[-1] for k,v in out["d7212362w"].items() if v.startswith("the main") and out["f5c89c62w"].get(k,"").startswith("outside")])
