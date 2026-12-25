import sys; sys.dont_write_bytecode=True; sys.path.insert(0,"/home/user/wt/b1004")
import re,inspect,pathlib,tempfile
from tests.agent_program import test_stage4b_resolve as T
src=inspect.getsource(T.test_the_resolvers_real_merges_are_checked_held_under_the_cutoff_and_can_be_undone)
i=src.index("    assert out[\"under_the_cutoff\"] == 22")
ns=dict(T.__dict__); exec(src[:i]+"    print('READS_LEFT',KEEP,'applied',out['applied'],'under',out['under_the_cutoff'],'not placed',len(out['not_placed']))\n"+src[i:],ns)
f=ns["test_the_resolvers_real_merges_are_checked_held_under_the_cutoff_and_can_be_undone"]
real=T.piece_commit_held
import subprocess
d=pathlib.Path(tempfile.mkdtemp(dir="/home/user/out/r1006")); T._pin["root"]=T.scratch_markets_data(d,T.PIN,(T.WORK,f"{T.PAPER}/agent-runs.jsonl","graph"))
for KEEP in ("as this machine","one read only"):
    ns["KEEP"]=KEEP
    if KEEP=="one read only":
        first=[None]
        import json
        def held(dirs,p):
            return ns["_cur"]
        # a checkout that lacks the commits of every read but the first: the loader's refusal and git's answer both say so
        el=T.extract.load_result
        n=[0]
        def load(store,dirs,result,run):
            n[0]+=1
            if n[0]>1: raise T.schema.Refused("commit x is not in the clone of y")
            return el(store,dirs,result,run)
        m=[0]
        def allheld(dirs,p):
            return p.split("#")[0] in first
        orig=json.loads
        T.extract.load_result=load
        cnt=[0]; seen={}
        def held(dirs,p):
            fr=sys._getframe(1)
            while "f" not in fr.f_locals: fr=fr.f_back
            nm=fr.f_locals["f"].name; seen.setdefault(nm,len(seen)); return seen[nm]==0
        ns["piece_commit_held"]=held
    try: f(pathlib.Path(tempfile.mkdtemp(dir="/home/user/out/r1006"))); print("   the whole check PASSES")
    except BaseException as e: print("   the check FAILS:",type(e).__name__,str(e)[:150])
