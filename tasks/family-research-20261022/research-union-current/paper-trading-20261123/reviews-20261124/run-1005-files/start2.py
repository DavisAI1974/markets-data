import json,gzip,glob,os,re,collections
P="/home/user/markets-data/tasks/family-research-20261022/research-union-current/paper-trading-20261123/"
R={r["name"]:r for r in json.load(open("survey.json"))}
# own reading: the run's brief = the last user line before the first model reply that is not the harness's own (isMeta) and not an interruption mark
diff=[];parts=[];fields=collections.Counter();n=0;kinds=collections.Counter();gap=[]
carr=collections.Counter()
for p in sorted(glob.glob(P+"transcripts/*.jsonl.gz")):
    L=[]
    for x in gzip.open(p,"rt",errors="replace"):
        try:L.append(json.loads(x))
        except ValueError:pass
    ia=next(( i for i,d in enumerate(L) if (d.get("message")or{}).get("role")=="assistant"),len(L))
    c=[d for d in L[:ia] if (d.get("message")or{}).get("role")=="user" and not d.get("isMeta") and not str(d["message"].get("content")).lstrip("[{'").startswith(("Request interrupted","type': 'text', 'text': '[Request"))]
    r=R[os.path.basename(p)];n+=1
    a,b=c[-1]["timestamp"].replace("Z",""),r["new"].replace("Z","")
    if a.ljust(26,"0")[:26]!=b.ljust(26,"0")[:26]: diff.append((r["name"],a,b))
    i=L.index(c[-1]); env=next((d["timestamp"] for d in L if (d.get("attachment")or{}).get("type")=="environment"),None)
    if env: 
        from datetime import datetime as D
        t=lambda s:D.fromisoformat(s.replace("Z","+00:00")); gap.append(((t(env)-t(c[-1]["timestamp"])).total_seconds(),r["name"]))
print("transcripts",n,"start differs from the rule's:",diff)
print("environment line minus start, s: min/max",min(gap),max(gap),"without environment line",n-len(gap))
# parts: is the first start of part1 equal the whole's
by=collections.defaultdict(list)
for k,r in R.items():by[r["num"]].append((k,r["new"]))
multi={k:v for k,v in by.items() if len(v)>1}
print("runs with more than one kept file",len(multi),"; starts differ in:",{k:v for k,v in multi.items() if len({s for _,s in v})>1})
import sys,subprocess;sys.stdout.flush()
subprocess.run("bash /home/user/out/r1005/rest.sh > /home/user/out/r1005/rest.txt 2>&1",shell=True)
