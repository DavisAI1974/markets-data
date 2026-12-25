import subprocess, json
for c in ["9dcdc6a8","203c4bc7","12d680ef^","12d680ef","9a224bdb^","9a224bdb","HEAD"]:
    names = subprocess.run(["git","ls-tree","-r","--name-only",c,"--","graph/nodes","graph/edges"],capture_output=True,text=True).stdout.split()
    per = {}
    for n in names:
        if not n.endswith(".jsonl"): continue
        for l in subprocess.run(["git","show",f"{c}:{n}"],capture_output=True,text=True).stdout.splitlines():
            if l.strip() and json.loads(l).get("written_by") == "run:0096":
                per[n] = per.get(n,0)+1
    print(c, sum(per.values()), per)
