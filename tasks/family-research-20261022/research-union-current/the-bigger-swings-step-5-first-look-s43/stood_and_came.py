"""What stood at bail 1 and what came, from the bails tables as made (each trade day, kind and way its own; plain counts)."""
import json, sys
import pyarrow.parquet as pq
G = ["not back to the entry", "0", "1", "2 to 4", "5 to 9", "10 to 19", "20 or more"]
def grp(v):
    return G[0] if v < 0 else "0" if v == 0 else "1" if v == 1 else "2 to 4" if v <= 4 else "5 to 9" if v <= 9 else "10 to 19" if v <= 19 else "20 or more"
out = {}
for day in ("20231002", "20231003", "20231017"):
    t = pq.read_table(f"/home/user/out/main-s43/bails/{day}/research-swing-bails-{day}.parquet").to_pydict()
    n = len(t["candidate"])
    for i in range(n):
        if not t["bail1_fired"][i]:
            continue
        kind = t["candidate"][i] if t["line"][i] is None else t["line"][i]
        had = t["bail1_best_steps_before"][i]
        had_g = "the break came first (no print above the entry by 2 steps before it)" if had is None or had < 2 else "price had gone 2 steps or more before the break"
        key = (day, kind, t["direction"][i], had_g)
        cell = out.setdefault(key, {})
        if t["bail2_fired"][i] and t["bail2_by"][i] == "a trade" and t["bail2_print_position_on_tape"][i] == t["bail1_print_position_on_tape"][i]:
            state = "A sellers back at the break (bail 2 at bail 1's own print)"
        else:
            state = f"B at the break: 20s line {t['bail1_line20_stands'][i]}, dipole {t['bail1_line60_stands'][i]}"
        row = cell.setdefault(state, dict(n=0, went={g: 0 for g in G}, bail2_later=0, bail2_never=0, past=dict(gave=0, same=0, cost=0), past_min=None, past_max=None))
        row["n"] += 1
        row["went"][grp(t["went_on_steps_from_the_entry"][i])] += 1
        if state.startswith("B"):
            if t["bail2_fired"][i]:
                row["bail2_later"] += 1
                p = t["bail2_steps_past_bail1"][i]
                row["past"]["gave" if p > 0 else "same" if p == 0 else "cost"] += 1
                row["past_min"] = p if row["past_min"] is None else min(row["past_min"], p)
                row["past_max"] = p if row["past_max"] is None else max(row["past_max"], p)
            else:
                row["bail2_never"] += 1
for key in sorted(out):
    print("\n==", " | ".join(key))
    print(f"   {'':78s} {'n':>5s} " + " ".join(f"{g[:9]:>9s}" for g in G))
    for state in sorted(out[key]):
        r = out[key][state]
        print(f"   {state:78s} {r['n']:5d} " + " ".join(f"{r['went'][g]:9d}" for g in G))
        if state.startswith("B"):
            print(f"      bail 2 fired later {r['bail2_later']}, never {r['bail2_never']}; where later, waiting past bail 1: gave {r['past']['gave']}, same {r['past']['same']}, cost {r['past']['cost']} (from {r['past_min']} to {r['past_max']} steps)")
json.dump({" | ".join(k): v for k, v in out.items()}, open("/home/user/out/main-s43/read/stood_and_came.json", "w"), indent=1)
