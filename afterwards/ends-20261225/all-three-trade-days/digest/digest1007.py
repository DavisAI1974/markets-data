"""Reviewer 1007: the digest of N-20 (g) made again from the placed tables and guard files (csv only)."""
import csv,glob,collections,re,sys,itertools
E="/home/user/out/rows/20231017/afterwards/ends-20261225/all-three-trade-days/"; Y=["20231002","20231003","20231017"]; W=("with_the_trade","no_change","against_the_trade")
ORD=["exit_state","exit_state_begins","hold_state_end","hump_end","leg_end","bid_run_end","ask_run_end","program_end"]
T={};G=collections.defaultdict(dict);n=0
for f in glob.glob(E+"tables/ends-tables-counts-*.csv"):
  for r in csv.DictReader(open(f)): k=(r["start_kind"],r["direction"],r["end"],r["quote"],r["trade_day"]); assert k not in T; T[k]=r
real=0
for f in glob.glob(E+"guard/ends-guard-counts-*.csv"):
  for r in csv.DictReader(open(f)):
    k=(r["start_kind"],r["direction"],r["end"],r["quote"],r["trade_day"])
    if r["set"]=="real":
      real+=1; assert all(r[c]==T[k][c] for c in T[k]),k
    else: assert r["set"] not in G[k]; G[k][r["set"]]=r
print("table lines",len(T),"guard real lines equal to the tables",real,"sets a line",collections.Counter((k[0]=="program",len(v)) for k,v in G.items()),"lines with no guard",collections.Counter(k[2] for k in T if k not in G))
tr=lambda r,p="":tuple(int(r[p+w]) for w in W); s=lambda t:(t[0]>t[2])-(t[0]<t[2]); nm={1:"with",-1:"against",0:"even"}
def bey(t,g): l=s(t); return l*(t[0]*g[2]-g[0]*t[2])>0
R={}
for k in dict.fromkeys(x[:4] for x in T):
  c=[tr(T[k+(d,)]) for d in Y]; o=[tr(T[k+(d,)],"overlap_out_") for d in Y]; b=[[bey(c[i],tr(g)) for g in G.get(k+(d,),{}).values()] for i,d in enumerate(Y)]; bo=[[bey(o[i],tr(g,"overlap_out_")) for g in G.get(k+(d,),{}).values()] for i,d in enumerate(Y)]
  L=[s(x) for x in c]; O=[s(x) for x in o]; R[k]=dict(c=c,o=o,L=L,O=O,b=b,bo=bo,same=len(set(L))==1,all=all(x and all(x) for x in b),allo=all(x and all(x) for x in bo),own=(k[0].startswith("leg") and k[2]=="leg_end") or (k[0].startswith("bid-run") and k[2]=="bid_run_end") or (k[0].startswith("ask-run") and k[2]=="ask_run_end"))
# the main session's csv, every column
D=list(csv.DictReader(open("/home/user/markets-data/tasks/family-research-20261022/research-union-current/paper-trading-20261123/main-20261225/n20_digest.csv"))); dif=collections.Counter(); cm=0
for r in D:
  k=(r["kind"],r["dir"],r["end"],r["quote"]); q=R[k]; j=lambda t:"/".join(map(str,t)); w={"all_guard":str(q["all"]),"own_end":str(q["own"] or (k[0]=="program" and k[2]=="program_end")),"beyond_guard":" | ".join(f"{sum(x)} of {len(x)}" for x in q["b"])}
  for i,d in enumerate(Y): t=T[k+(d,)]; w.update({"c"+d:j(q["c"][i]),"o"+d:j(q["o"][i]),"ol"+d:nm[q["O"][i]],"n"+d:t["starts_outside_window"],"nse"+d:str(int(t["no_such_end"])+int(t["end_at_or_before_the_origin"]))})
  for c,v in (("lean",q["L"]),("lean_overlap_out",q["O"])): w[c]=nm[v[0]] if len(set(v))==1 else "differs: "+" | ".join(nm[x] for x in v)
  assert set(w)|{"kind","dir","end","quote"}==set(r)
  for c,v in w.items(): cm+=1; dif[c]+=v!=r[c]
print("digest lines",len(D),"of",len(R),"cells compared",cm,"differences",{c:v for c,v in dif.items() if v})
B={k:v for k,v in R.items() if k[3]=="both"}; print("both lines",len(B),"lean",collections.Counter(nm[v["L"][0]] if v["same"] else "differs" for v in B.values()))
A={k:v for k,v in B.items() if v["same"] and v["L"][0] and v["O"]==v["L"]}; Z={k:v for k,v in A.items() if v["all"]}; N={k:v for k,v in Z.items() if not v["own"]}
print("same lean, overlap out too",len(A),"beyond every set",len(Z),"own move end",len(Z)-len(N),"not",len(N),"| of the last, beyond every set with overlap out on both sides also",sum(v["allo"] for v in N.values()))
ev=[k for k,v in B.items() if v["same"] and v["L"][0]==0]; print("even on all three: all counts zero",sum(all(sum(x)==0 for x in B[k]["c"]) for k in ev),"others",[(k[:3],B[k]["c"]) for k in ev if any(sum(x) for x in B[k]["c"])])
print("smallest with+no change+against of a trade day in the 124:",sorted((min(sum(x) for x in v["c"]),k[:3]) for k,v in N.items())[:8])
for e in ORD:
  for l in (1,-1): print("  124 |",e,nm[l],[f"{k[0]} {k[1]}"+("" if v["allo"] else "*") for k,v in N.items() if k[2]==e and v["L"][0]==l])
print("  own ends",[k[:3] for k in Z if Z[k]["own"]])
print("  hump kinds at hump_end among the 124",[k[:3] for k in N if k[0].startswith("hump") and k[2]=="hump_end"])
for kd in ("rule-CL14","rule-CL17","program","hump-on-trade"):
  for k,v in B.items():
    if k[0]==kd: print(kd,k[1],k[2],v["c"],"out",v["o"],[nm[x] for x in v["L"]],[nm[x] for x in v["O"]],[f"{sum(x)} of {len(x)}" for x in v["b"]],"overlap-out beyond",[sum(x) for x in v["bo"]])
for kd in ("rule-CL14","rule-CL17"): print(kd,"single quote lines not with on all three:",[(k[1:4],v["c"]) for k,v in R.items() if k[0]==kd and k[3]!="both" and v["L"]!=[1,1,1]])
# every x/y/z triple of the text against the set of all counts of the kinds it names
txt=open("/home/user/markets-data/tasks/family-research-20261022/research-union-current/ALL_RESEARCH_IN_ONE_PLACE.md").read(); txt=txt[txt.index("  (g) WHAT THE PLACED TABLES SHOW"):]; txt=re.split(r"\n- [A-Z]+-\d",txt)[0]
H=collections.defaultdict(list)
for f in glob.glob(E+"tables/ends-tables-how-long-*.csv"):
  for r in csv.DictReader(open(f)): H[tuple(int(r["both_"+w]) for w in W)].append((r["start_kind"],r["trade_day"],r["direction"],r["end"],r["measure"],r["third"],r["smallest"],r["largest"]))
I=collections.defaultdict(list)
for k,v in R.items():
  for p in ("c","o"):
    for i in range(3): I[v[p][i]].append((k,Y[i],p))
num=re.findall(r"(\d[\d,]*)/(\d[\d,]*)/(\d[\d,]*)",txt); print("triples in N-20 (g)",len(num)); 
for t in num:
  q=tuple(int(x.replace(",","")) for x in t); w=[("tables",*a[0],a[1],a[2]) for a in I.get(q,[])]+[("thirds",*h) for h in H.get(q,[])]; print("  ",q,w[:3] if w else "NOT FOUND")
for f in ("rule-CL14","rule-CL17"):
  for r in csv.DictReader(open(E+f"tables/ends-tables-how-long-{f}.csv")):
    if r["measure"]=="seconds" and r["end"] in ("exit_state","hump_end","hold_state_end"): print(f,r["trade_day"],r["direction"],r["end"],r["third"],r["starts"],r["smallest"],r["largest"],[int(r["both_"+w]) for w in W],"out",[int(r["overlap_out_both_"+w]) for w in W])
