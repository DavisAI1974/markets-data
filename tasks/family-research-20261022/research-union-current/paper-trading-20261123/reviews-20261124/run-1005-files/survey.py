import gzip,json,glob,re,os,collections,importlib.util
from datetime import datetime
P="/home/user/markets-data/tasks/family-research-20261022/research-union-current/paper-trading-20261123/"
def mod(n,p):
    s=importlib.util.spec_from_file_location(n,p);m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m
O=mod("o","/home/user/out/r1005/old/tools/kgraph/run_record.py");N=mod("n","/home/user/out/r1005/new/tools/kgraph/run_record.py")
ts=lambda s:datetime.fromisoformat(s.replace("Z","+00:00"))
def text(c):
    if isinstance(c,str):return c
    return "\n".join(x.get("text","") if isinstance(x,dict) else str(x) for x in c or [])
rows=[];heads=collections.Counter();headex={};diffsf=collections.Counter();dl=[]
nm=collections.Counter();worst=[]
for p in sorted(glob.glob(P+"transcripts/*.jsonl.gz")):
    raw=gzip.decompress(open(p,"rb").read());name=os.path.basename(p);num=int(re.match(r"run-(\d+)",name)[1])
    L=[]
    for x in raw.decode("utf-8","replace").splitlines():
        try:L.append(json.loads(x))
        except ValueError:pass
    # my reading: the last user-role text line that stands before the first assistant line, and first agent-own line
    ia=next((i for i,d in enumerate(L) if (d.get("message")or{}).get("role")=="assistant"),len(L))
    us=[(i,d) for i,d in enumerate(L) if (d.get("message")or{}).get("role")=="user"]
    pre=[(i,d) for i,d in us if i<ia]
    f=N.figures_of(raw);o=O.figures_of(raw)
    mine=pre[-1][1]["timestamp"] if pre else None
    # other carried signs
    info=dict(name=name,num=num,n_pre_user=len(pre),mine=mine,new=f["first"],old=o["first"],taken=f["start_taken_from"],
      prekinds=[(d.get("type"),(d.get("attachment")or{}).get("type"),d.get("timestamp")) for d in L[:pre[-1][0]] ] if pre else [],
      preheads=[text(d["message"].get("content"))[:60] for i,d in pre], hasagent=[d.get("agentId") for i,d in pre], firstasst=L[ia].get("timestamp") if ia<len(L) else None,
      lastts=L[-1].get("timestamp"),end=f["last"],ntypes=[type(d["message"].get("content")).__name__ for i,d in pre])
    info["differ"]= not mine or abs((ts(mine)-ts(f["first"])).total_seconds())>0.0005
    info["parts"]=None
    rows.append(info)
    h=text(us[0][1]["message"].get("content")) if us else "NO USER"
    k=re.sub(r"\d+","N",h[:34]);heads[k]+=1;headex.setdefault(k,[]).append(name)
    info["brief80"]=f["_brief"][:260]
    for k in sorted(set(f)|set(o)):
        if k in("_lines","_unparsed"):continue
        a,b=o.get(k,"<absent>"),f.get(k,"<absent>")
        if a!=b: diffsf[k]+=1; info.setdefault("fd",[]).append(k)
    a,b=o["run_named_in_brief"],f["run_named_in_brief"]
    nm["same" if a==b and a else "none" if a==b else "newly=file" if a is None and b==num else "OTHER"]+=1
    if b is not None and b!=num: worst.append((name,b))
    info["named"]=b;info["brief_nums"]=sorted(set(re.findall(r"run (\d+)",f["_brief"][:300])))
json.dump(rows,open("/home/user/out/r1005/survey.json","w"))
print("files",len(rows),"whole",sum(1 for r in rows if re.fullmatch(r"run-\d+\.jsonl\.gz",r["name"])))
print("taken",collections.Counter(r["taken"] for r in rows))
print("user lines before first reply",collections.Counter(r["n_pre_user"] for r in rows))
print("DIFFER from mine:",[ (r["name"],r["mine"],r["new"],r["n_pre_user"],r["preheads"]) for r in rows if r["differ"]])
print("content types",collections.Counter(tuple(r["ntypes"]) for r in rows))
print("agentIds missing on user line",[r["name"] for r in rows if None in r["hasagent"]][:10])
print("kinds of lines before brief",collections.Counter((k[0],k[1]) for r in rows for k in r["prekinds"]))
print("HEADS");
for k,v in heads.most_common(): print(v,repr(k),headex[k][:3])
print("fields differing",dict(diffsf)); print("named",dict(nm),"named wrong",worst)
g=[((ts(r["firstasst"])-ts(r["new"])).total_seconds(),r["name"]) for r in rows if r["firstasst"]]
print("gap brief->first reply: largest",sorted(g)[-12:],"smallest",sorted(g)[:5])
print("end != last line",[r["name"] for r in rows if r["lastts"] and abs((ts(r["lastts"])-ts(r["end"])).total_seconds())>0.0005])
print("two+ numbers in 300 chars & named:",[(r["name"],r["named"],r["brief_nums"]) for r in rows if len(r["brief_nums"])>1])
print("no user before first reply",[r["name"] for r in rows if not r["n_pre_user"]])
