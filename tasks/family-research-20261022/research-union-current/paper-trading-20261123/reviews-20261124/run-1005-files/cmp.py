import json,collections
B=open("before.jsonl","rb").read();A=open("after.jsonl","rb").read()
print("earlier bytes unchanged",A.startswith(B),len(B.splitlines()),len(A.splitlines()))
b=[json.loads(x) for x in B.splitlines()];new=[json.loads(x) for x in A[len(B):].splitlines()]
prior={x["run"]:x for x in b};cnt=collections.Counter(x["run"] for x in b)
ch=collections.Counter();odd=[];req=("role","model","task","outcome")
for x in new:
    o=prior[x["run"]];d=[k for k in set(x)|set(o) if x.get(k,"-")!=o.get(k,"-")]
    for k in d:ch[k]+=1
    if set(d)-{"started_at","wall_clock_ms","start_taken_from","corrects"}:odd.append((x["run"],[(k,o.get(k),x.get(k)) for k in d if k not in("task","corrects")]))
    if set(o)-set(x):print("LOST KEY",x["run"],set(o)-set(x))
print("changed fields",dict(ch));print("odd",odd)
S={x["run"]:x for x in new}
print("runs",sorted(S))
print("with audits latest",[(r,cnt[r]) for r,x in prior.items() if x.get("audits")and r in S],"all with audits",len([r for r,x in prior.items() if x.get("audits")]))
for r in(965,998):
    if r in S:print(r,S[r].get("audits")==prior[r].get("audits"),S[r].get("audit_report")==prior[r].get("audit_report"),{k:S[r].get(k) for k in("audits","audit_report","record_only","corrects","started_at","ended_at","wall_clock_ms")})
print("latest already corrects",[(r,prior[r]["corrects"]) for r in S if prior[r].get("corrects")])
print("run field missing/started_at mended? started none in prior:",[r for r in S if prior[r].get("started_at") is None],"wall none",[r for r in S if prior[r].get("wall_clock_ms") is None])
print("wall!=end-start:");from datetime import datetime as D
t=lambda s:D.fromisoformat(s.replace("Z","+00:00"))
for x in new:
    if x.get("ended_at"):
        w=(t(x["ended_at"])-t(x["started_at"])).total_seconds()*1000
        if abs(w-x["wall_clock_ms"])>1:print("  ",x["run"],w,x["wall_clock_ms"])
print("no ended_at",[x["run"] for x in new if not x.get("ended_at")])
print("session none",[x["run"] for x in new if not x.get("session")],"session differs across lines",[r for r in S if len({y.get("session") for y in b if y["run"]==r})>1])
print("lacking required in earlier lines, any run:",[(x["run"],i+1) for i,x in enumerate(b) if any(x.get(k)in(None,"") for k in req)])
print("text fields that quote the old clock:")
for x in new:
    o=prior[x["run"]]
    for k,v in x.items():
        if k in("corrects","wall_clock_ms","started_at"):continue
        s=json.dumps(v)
        if str(o["wall_clock_ms"]) in s or (o.get("started_at") or "zz")[:19] in s or "wall" in k.lower() or "wall clock" in s: print("  ",x["run"],k,s[:400])
# other-reason
for r in(484,916):
    for i,x in enumerate(b):
        if x["run"]==r:print(r,"line",i+1,{k:x.get(k) for k in("agent_id","corrects","started_at","ended_at","wall_clock_ms","model_replies","tool_calls","hand_backs","carried_from_earlier_lines","token_split_note","wall_clock_note")})
import re
sess=collections.defaultdict(list)
for src,lab in((prior,"before"),({**prior,**S},"after")):
    g=collections.defaultdict(list)
    for x in src.values():
        for k in("started_at","ended_at"):
            try:g[x.get("session")].append(t(x[k]) if "T" in x[k] else None)
            except Exception:pass
    for s,v in g.items():
        v=[y for y in v if y and y.tzinfo];
        if v:sess[s].append((min(v).isoformat(),max(v).isoformat()))
print("session spans changed:",{s:v for s,v in sess.items() if len(v)==2 and v[0]!=v[1]})
