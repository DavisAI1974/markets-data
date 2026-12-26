"""How deep and how long the first stay below the low went, for the trades that then went on and for those that did not
(each trade day, kind and way its own; plain counts; the lines' side in the stay beside it)."""
import json
import pyarrow.parquet as pq
DEEP = ["1", "2", "3 to 4", "5 to 9", "10 or more"]
def deep(v):
    return "1" if v <= 1 else "2" if v == 2 else "3 to 4" if v <= 4 else "5 to 9" if v <= 9 else "10 or more"
SEC = ["under 1 s", "1 to 10 s", "10 to 60 s", "1 to 10 min", "over 10 min", "not back by the end"]
def sec(v):
    return SEC[5] if v is None else SEC[0] if v < 1 else SEC[1] if v < 10 else SEC[2] if v < 60 else SEC[3] if v < 600 else SEC[4]
WENT = ["went on 5 steps or more past the entry", "went on 0 to 4 steps past the entry", "did not come back to the entry"]
out = {}
for day in ("20231002", "20231003", "20231017"):
    t = pq.read_table(f"/home/user/out/main-s43/bails/{day}/research-swing-bails-{day}.parquet").to_pydict()
    for i in range(len(t["candidate"])):
        if not t["bail1_fired"][i]:
            continue
        kind = t["candidate"][i] if t["line"][i] is None else t["line"][i]
        w = t["went_on_steps_from_the_entry"][i]
        went = WENT[0] if w >= 5 else WENT[1] if w >= 0 else WENT[2]
        cell = out.setdefault((day, kind, t["direction"][i]), {g: dict(n=0, deepest={d: 0 for d in DEEP}, seconds={s: 0 for s in SEC},
                 line20_ever_with_in_the_stay=0, line60_ever_with_in_the_stay=0, both_never_with=0) for g in WENT})[went]
        cell["n"] += 1
        cell["deepest"][deep(t["below_deepest_steps"][i])] += 1
        cell["seconds"][sec(t["below_seconds"][i])] += 1
        a, b = t["below_line20_most_with_value"][i] is not None, t["below_line60_most_with_value"][i] is not None
        cell["line20_ever_with_in_the_stay"] += a
        cell["line60_ever_with_in_the_stay"] += b
        cell["both_never_with"] += (not a and not b)
for key in sorted(out):
    print("\n==", " | ".join(key))
    for g in WENT:
        c = out[key][g]
        print(f"   {g:42s} n {c['n']:5d} | deepest below the low: " + " ".join(f"{d}:{c['deepest'][d]}" for d in DEEP)
              + " | the stay lasted: " + ", ".join(f"{s}:{c['seconds'][s]}" for s in SEC)
              + f" | in the stay the 20s line was ever with the trade {c['line20_ever_with_in_the_stay']}, the dipole {c['line60_ever_with_in_the_stay']}, neither {c['both_never_with']}")
json.dump({" | ".join(k): v for k, v in out.items()}, open("/home/user/out/main-s43/read/the_dip.json", "w"), indent=1)
