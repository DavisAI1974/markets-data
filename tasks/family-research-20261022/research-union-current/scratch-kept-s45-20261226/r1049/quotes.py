import json,glob,hashlib,subprocess
D="/home/user/markets-data"; F=D+"/tasks/family-research-20261022/research-union-current/the-bigger-swings-step-6-part-2-s45/claim-files/"
n=q=bad=0
for f in sorted(glob.glob(F+"*.json")):
    c=json.load(open(f)); n+=1
    b=open(D+"/"+c["artifact_path"],"rb").read()
    at=subprocess.run(["git","-C",D,"show",c["code_commit"]+":"+c["artifact_path"]],capture_output=True).stdout
    print(f.split("/")[-1],c["code_commit"][:8],"sha now",hashlib.sha256(b).hexdigest()==c["artifact_sha256"],"sha at commit",hashlib.sha256(at).hexdigest()==c["artifact_sha256"],len(c["falsifiers"]),len(c["alternatives"]),c["outcome_visibility"]["outcome_seen"])
    for g in c["rests_on"]:
        q+=1
        L=open(D+"/"+g["path"]).read().split("\n")
        if g["quote"] not in L[g["line_start"]-1]: bad+=1; print("BAD",g)
print(n,"claims",q,"quotes",bad,"not at their line")
