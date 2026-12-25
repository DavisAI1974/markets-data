import sys, os, subprocess, types, shutil, time
sys.dont_write_bytecode=True
sys.path.insert(0,"/home/user/wt/b1004"); os.environ["MARKETS_DATA"]="/home/user/markets-data"
from pathlib import Path
from _pytest.monkeypatch import MonkeyPatch
from tools.kgraph import context, ingest_artifacts, extract, research_home, sources
from tools.kgraph.store import GraphStore
from tests.agent_program import test_ingest_artifacts as T, realrecords as rr
root=Path("/home/user/markets-data"); W=Path("/home/user/out/r1006/g"); shutil.rmtree(W,ignore_errors=True); W.mkdir()
g=rr.graph_at_commit(root,W,"a0609d36")
dirs=extract.repo_dirs(root,"/home/user/wt/b1004","/home/user/paper-trading-platform")
store=GraphStore(root,graph_dir=g); world=dict(store=store,dirs=dirs,root=root)
print("claims",len(store.nodes("Claim")),"block lines",len(ingest_artifacts.current_versions_lines(store)))
A=T.test_session_text_holds_every_claim_and_the_whole_block_at_any_budget; B=T.test_the_block_takes_no_room_from_the_claims
def run(name):
    for n,f in(("holds-every-claim",lambda:A(world)),("block-takes-no-room",None)):
        mp=MonkeyPatch()
        try:
            f() if f else B(world,mp); r="PASSES"
        except AssertionError as e: r="FAILS: "+str(e).split("\n")[0][:110]
        except Exception as e: r="ERROR "+repr(e)[:150]
        finally: mp.undo()
        print(f"  {name:60s} {n:22s} {r}",flush=True)
run("as committed")
src=Path(context.__file__).read_text(); real_build=context.build
def mut(name,old,new):
    assert src.count(old)==1,(name,src.count(old))
    m=types.ModuleType("tools.kgraph.context"); m.__package__="tools.kgraph"; m.__file__=context.__file__
    exec(compile(src.replace(old,new),context.__file__,"exec"),m.__dict__)
    # run with every name of the mutated module put in place of the real module's
    keep=dict(context.__dict__); context.__dict__.update({k:v for k,v in m.__dict__.items() if not k.startswith("__")})
    # functions of m look names up in m, so point the monkeypatched ones back
    class D(dict): pass
    ex=src.replace(old,new); exec(compile(ex,context.__file__,"exec"),context.__dict__)
    try: run(name)
    finally: context.__dict__.clear(); context.__dict__.update(keep)
mut("one claim's line dropped from the text, lists untouched","    units.sort(key=lambda u: position(u[1][0]))\n    written = [c for kind, ids in units for c in ids]","    units.sort(key=lambda u: position(u[1][0]))\n    written = [c for kind, ids in units for c in ids]\n    del units[7]")
mut("one claim dropped from text and lists","    in_text = set(reached)\n","    reached = reached[1:]\n    in_text = set(reached)\n")
mut("a claim's words cut at 60 characters","{mark}{a['text']} [c:","{mark}{a['text'][:60]} [c:")
mut("block cut to its first 5 lines","h += current_versions_lines(store, NO_LIMIT)","h += current_versions_lines(store, NO_LIMIT)[:5]")
mut("a budget again: claims after it is spent are not written","    written = [c for kind, ids in units for c in ids]","    units = units[:max(1,(budget_tokens or 10**9)//40)]\n    written = [c for kind, ids in units for c in ids]")
one=store.nodes("Claim")[0]["id"]; k=research_home.kept
research_home.kept=lambda s:{one:{}}
run("one claim marked as kept in the one research file"); research_home.kept=k
# _prepare_piece: a FILE missing at a commit that IS held
rel="tasks/family-research-20261022/research-union-current/ALL_RESEARCH_IN_ONE_PLACE.md"
c=subprocess.run(["git","-C",str(root),"rev-parse","f9c4212a"],capture_output=True,text=True).stdout.strip()[:10]
p=f"src:markets-data:{rel}@{c}#L1-L5"
try: extract._prepare_piece(dirs,{"piece":p})
except Exception as e: print("piece",p,"\n ->",type(e).__name__,e,"\n says_commit_not_held",sources.says_commit_not_held(str(e)),"| git holds the commit:",rr.piece_commit_held(dirs,p))
for q in (f"src:Markets:no/such/file.md@{subprocess.run(['git','-C','/home/user/wt/b1004','rev-parse','HEAD'],capture_output=True,text=True).stdout[:10]}#L1-L2","src:markets-data:x.md@0123456789#L1-L2","garbage","src:nowhere:x@0123456789#L1-L2"):
    try: extract._prepare_piece(dirs,{"piece":q})
    except Exception as e: print(q[:60],"->",type(e).__name__,str(e)[:170],"| not held:",sources.says_commit_not_held(str(e)))
# info(): old against new, the same moment
old=types.ModuleType("tools.kgraph.ingest_artifacts"); old.__package__="tools.kgraph"
exec(compile(subprocess.run(["git","-C","/home/user/wt/b1004","show","cb414ee:tools/kgraph/ingest_artifacts.py"],capture_output=True,text=True).stdout,"old","exec"),old.__dict__)
prev=T.git(root,"rev-parse","HEAD~1")
for rev in (None,prev):
    t=time.time(); a=old.read_snapshot(root,dirs,data_rev=rev); b=ingest_artifacts.read_snapshot(root,dirs,data_rev=rev)
    d=[(r,s[:10],a["info"].get(r,{}).get(s),v) for r,x in b["info"].items() for s,v in x.items() if a["info"].get(r,{}).get(s)!=v]
    print("data_rev",rev and rev[:8],"seconds",round(time.time()-t),"commits",sum(map(len,b["info"].values())),"differ",d,"| other keys that differ",[k for k in b if k not in("read_at","info") and a[k]!=b[k]])
shutil.rmtree(W)
