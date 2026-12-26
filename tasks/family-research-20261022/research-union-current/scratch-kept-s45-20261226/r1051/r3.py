import json
D={d:json.load(open(f"/home/user/out/look-ahead/{d}/LOOK-AHEAD-{d}.json"))["counts"]["readings"] for d in ("20231002","20231003","20231017")}
print("reading: n | per kind: together with/against, next with/against flag, (median s with/against)")
f=lambda v:'-' if v is None else '%.2g'%v
for nm in D["20231002"]:
  print(nm)
  for d in D:
    c=D[d][nm]; s=f"   {d} n{c['times_it_came_over']} stood {f(c['stood_seconds_in_tenths'][5])}"
    for k in ("bid","ask","print"):
      q=c[k]; l,lo,hi=q["with_less_against"],q["slid_with_less_against_lowest"],q["slid_with_less_against_highest"]
      s+=f" | {k} tog {q['moved_together_with_the_reading']}/{q['moved_together_against_the_reading']} next {q['next_move_with_the_reading']}/{q['next_move_against_the_reading']}{'^' if l>hi else 'v' if l<lo else '.'} {f(q['the_next_moves_with_the_reading']['after_seconds_in_tenths'][5])}/{f(q['the_next_moves_against_the_reading']['after_seconds_in_tenths'][5])}"
    print(s)
