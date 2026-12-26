"""The three bails as three options, each with its record (each trade day, kind and way its own; plain counts, nothing averaged)."""
import json
import pyarrow.parquet as pq
def how_far_against(v):
    v = -v
    return "1" if v <= 1 else "2" if v == 2 else "3 to 4" if v <= 4 else "5 to 9" if v <= 9 else "10 or more"
A = ["1", "2", "3 to 4", "5 to 9", "10 or more"]
G = ["not back to the entry", "0", "1", "2 to 4", "5 to 9", "10 to 19", "20 or more"]
def grp(v):
    return G[0] if v < 0 else "0" if v == 0 else "1" if v == 1 else "2 to 4" if v <= 4 else "5 to 9" if v <= 9 else "10 to 19" if v <= 19 else "20 or more"
out = {}
for day in ("20231002", "20231003", "20231017"):
    t = pq.read_table(f"/home/user/out/main-s43/bails/{day}/research-swing-bails-{day}.parquet").to_pydict()
    for i in range(len(t["candidate"])):
        kind = t["candidate"][i] if t["line"][i] is None else t["line"][i]
        cell = out.setdefault((day, kind, t["direction"][i]), dict(candidates=0, low_never_broke=0, low_broke=0,
               went_on_5_or_more=0, went_on_under_5_or_not_back=0, options={}))
        cell["candidates"] += 1
        if not t["bail1_fired"][i]:
            cell["low_never_broke"] += 1
            continue
        cell["low_broke"] += 1
        on = t["went_on_steps_from_the_entry"][i] >= 5
        cell["went_on_5_or_more" if on else "went_on_under_5_or_not_back"] += 1
        top = t["went_on_position_on_tape"][i]
        fired = {"bail 1": True, "bail 2": t["bail2_fired"][i], "bail 3": t["bail3_fired"][i]}
        before = {"bail 1": True, "bail 2": t["bail2_before_it_went_on"][i], "bail 3": t["bail3_before_it_went_on"][i]}
        steps = {"bail 1": t["bail1_steps_from_the_entry"][i], "bail 2": t["bail2_steps_from_the_entry"][i], "bail 3": t["bail3_steps_from_the_entry"][i]}
        came = {"bail 1": t["bail1_steps_came_back"][i], "bail 2": t["bail2_steps_came_back"][i], "bail 3": t["bail3_steps_came_back"][i]}
        rule = t["closed_by"][i]
        if rule.startswith("neither"):
            fired["his rule (2, backstop 3)"], before["his rule (2, backstop 3)"], steps["his rule (2, backstop 3)"] = False, False, None
            came["his rule (2, backstop 3)"] = None
        else:
            fired["his rule (2, backstop 3)"] = True
            before["his rule (2, backstop 3)"] = before["bail 2"] or before["bail 3"]
            steps["his rule (2, backstop 3)"] = t["closed_steps_from_the_entry"][i]
            came["his rule (2, backstop 3)"] = came["bail 3"] if rule == "bail 3" else came["bail 2"]
        for name in fired:
            o = cell["options"].setdefault(name, dict(fired=0, never_fired=0, closes_at_steps_against={a: 0 for a in A}, closes_at_or_above_the_entry=0, after_its_close_price_went={g: 0 for g in G},
                     went_on_5_or_more=dict(let_go_before=0, kept_through=0), went_on_under_5_or_not_back=dict(closed_before=0, still_in=0)))
            if fired[name]:
                o["fired"] += 1
                o["after_its_close_price_went"][grp(steps[name] + came[name])] += 1
                if steps[name] >= 0:
                    o["closes_at_or_above_the_entry"] += 1
                else:
                    o["closes_at_steps_against"][how_far_against(steps[name])] += 1
            else:
                o["never_fired"] += 1
            if on:
                o["went_on_5_or_more"]["let_go_before" if before[name] else "kept_through"] += 1
            else:
                o["went_on_under_5_or_not_back"]["closed_before" if before[name] else "still_in"] += 1
for key in sorted(out):
    c = out[key]
    print(f"\n== {' | '.join(key)}: candidates {c['candidates']}, the low never broke {c['low_never_broke']}, broke {c['low_broke']} (then went on 5 steps or more past the entry: {c['went_on_5_or_more']}; under 5 or not back: {c['went_on_under_5_or_not_back']})")
    for name, o in c["options"].items():
        s = o["closes_at_steps_against"]
        print(f"   {name:26s} fired {o['fired']:5d} never {o['never_fired']:4d} | closes steps against the entry: 1:{s['1']:5d} 2:{s['2']:5d} 3-4:{s['3 to 4']:5d} 5-9:{s['5 to 9']:5d} 10+:{s['10 or more']:5d} at/above entry:{o['closes_at_or_above_the_entry']:5d}"
              f" | AFTER ITS CLOSE price went, steps past the entry before a print below the close: " + ", ".join(f"{g}:{o['after_its_close_price_went'][g]}" for g in G) +
              f" | went on 5+: let go before {o['went_on_5_or_more']['let_go_before']:5d}, kept {o['went_on_5_or_more']['kept_through']:5d} | under 5: closed before {o['went_on_under_5_or_not_back']['closed_before']:5d}, still in {o['went_on_under_5_or_not_back']['still_in']:5d}")
json.dump({" | ".join(k): v for k, v in out.items()}, open("/home/user/out/main-s43/read/three_options.json", "w"), indent=1)
