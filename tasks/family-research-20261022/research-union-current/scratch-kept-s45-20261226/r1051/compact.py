import json
D={d:json.load(open(f"/home/user/out/look-ahead/{d}/LOOK-AHEAD-{d}.json"))["counts"] for d in ("20231002","20231003","20231017")}
def flag(l,lo,hi): return "^" if l>hi else "v" if l<lo else "."
print("moves cells: lean before at 1ms,20ms,100ms,1s,5s | per trade day; ^ above every slid, v below every slid")
sec=(0.001,0.02,0.1,1,5)
tot={}
for kw in D["20231002"]["moves"]:
  for nm in D["20231002"]["moves"][kw]["readings"]:
    s=f"{kw:10} {nm:26}"
    for d in D:
      x=D[d]["moves"][kw]["readings"][nm]; j=x["just_before_the_move"]; s+=f" || {j['with the move']}/{j['against the move']}/{j['no reading']} "
      for p in x["at_each_distance_read"]:
        l,lo,hi=p["with_less_against_before_the_move"],p["slid_with_less_against_lowest"],p["slid_with_less_against_highest"]
        f=flag(l,lo,hi); assert (f!=".")==p["with_less_against_stands_outside_every_slid_count"]
        t=tot.setdefault((d,p["seconds"]),[0,0,0]); t["^v.".index(f)]+=1
        if p["seconds"] in sec: s+=f"{l}{f} "
    print(s)
print("above/below/inside of 72 at each distance"); 
for s_ in sorted({k[1] for k in tot}): print(s_,[tot[(d,s_)] for d in D])
print("after-the-move lean at 10,20,30,60,120,300 s for the turns")
for kw in D["20231002"]["moves"]:
  for nm in ("line_20s_turn","line_60s_turn","flow_300s_turn","line_20s_side"):
    print(kw,nm,[[p["after_the_move"]["with the move"]-p["after_the_move"]["against the move"] for p in D[d]["moves"][kw]["readings"][nm]["at_each_distance_read"] if p["seconds"] in (10,20,30,60,120,300)] for d in D])
print("cells moves: n, undone", {d:{k:(c["moves"],c["undone_by_the_end"]) for k,c in D[d]["moves"].items()} for d in D})
