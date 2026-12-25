import gzip,subprocess,hashlib,json
R="/home/user/markets-data";P="tasks/family-research-20261022/research-union-current/paper-trading-20261123"
K={994:"9f2a1b40",996:"e3387330",997:"e3387330",999:"d7eee51d",1000:"9cc00ac2",1001:"ec8652b2"}
last={}
for l in open(f"{R}/{P}/agent-runs.jsonl"):
    d=json.loads(l); last[d["run"]]=d
for n,c in K.items():
    rel=f"{P}/transcripts/run-{n:04d}.jsonl.gz"
    a=gzip.decompress(subprocess.run(["git","-C",R,"show",f"{c}:{rel}"],capture_output=True,check=True).stdout); b=gzip.decompress(open(f"{R}/{rel}","rb").read())
    print(n,len(a),len(b),"same",a==b,"prefix",b.startswith(a),{k:v for k,v in last[n].items() if 'sha' in k})
print({json.dumps(d.get("tie_note")) for d in map(json.loads,open(f"{R}/{P}/agent-runs.jsonl"))})
