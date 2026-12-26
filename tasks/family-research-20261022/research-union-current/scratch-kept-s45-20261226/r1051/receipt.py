import json
READ=None
for day in ("20231002","20231003","20231017"):
    r=json.load(open(f"/home/user/out/look-ahead/{day}/LOOK-AHEAD-{day}.json")); C=r["counts"]
    print("=====",day)
    n=o=0; o2=0; F=lambda v:'-' if v is None else '%.3g'%v
    per={}
    for kw,cell in C["moves"].items():
        print("--",kw,cell["moves"],"steps",cell["steps_of_the_move_in_tenths"][5],"went",cell["went_on_steps_in_tenths"][5],cell["went_on_steps_in_tenths"][9])
        for name,x in cell["readings"].items():
            j=x["just_before_the_move"]; w,a,z=j["with the move"],j["against the move"],j["no reading"]
            sw=x["stood_since"]["with the move"]; sa=x["stood_since"]["against the move"]
            cw=x["came_with"]
            pr=[]
            for p in x["at_each_distance_read"]:
                n+=1; out=p["with_less_against_stands_outside_every_slid_count"]; o+=out
                per.setdefault(p["seconds"],[0,0])[0]+=out; per[p["seconds"]][1]+=1
                if p["seconds"] in (0.001,0.1,1,20,300,1800):
                    b=p["before_the_move"]; af=p["after_the_move"]
                    slidr=[u+v for u,v in zip(p["slid_with_the_move_each"],p["slid_against_the_move_each"])]
                    pr.append(f"{p['seconds']}:{p['with_less_against_before_the_move']}[{p['slid_with_less_against_lowest']},{p['slid_with_less_against_highest']}] rd{b['with the move']+b['against the move']}/{min(slidr)}-{max(slidr)} aft{af['with the move']-af['against the move']}")
            f=lambda v:"/".join("%.3g"%v[i] if v[i] is not None else "-" for i in (2,5,8))
            print(f"  {name}: with {w} against {a} none {z} | since s with {f(sw['seconds_in_tenths'])} against {f(sa['seconds_in_tenths'])} ev {f(sw['exchange_events_in_tenths'])} vs {f(sa['exchange_events_in_tenths'])} | tog {cw['together']} aft {cw['after']}")
            print("      "," ".join(pr))
    print("OUTSIDE",o,"of",n,per)
    for nm,cell in C["readings"].items():
        s=f"  {nm}: {cell['times_it_came_over']} stood {cell['stood_seconds_in_tenths'][5]}"
        for k in ("bid","ask","print"):
            q=cell[k]; s+=f" | {k} tog {q['moved_together_with_the_reading']}/{q['moved_together_against_the_reading']} next {q['next_move_with_the_reading']}/{q['next_move_against_the_reading']} slid[{q['slid_with_less_against_lowest']},{q['slid_with_less_against_highest']}] still {q['the_next_moves_with_the_reading']['of_them_the_reading_still_stood']}/{q['the_next_moves_against_the_reading']['of_them_the_reading_still_stood']} after {F(q['the_next_moves_with_the_reading']['after_seconds_in_tenths'][5])}/{F(q['the_next_moves_against_the_reading']['after_seconds_in_tenths'][5])}"
        print(s)
