"""The figures of entry BS-05, in the order 2023-10-02 up, down, 2023-10-03 up, down, 2023-10-17 up, down, from the receipts (checked)
and from the three scratch reads (a first look)."""
import json
DAYS = ("20231002", "20231003", "20231017")
R = {d: json.load(open(f"/home/user/out/main-s43/bails/{d}/SWING-BAILS-{d}.json")) for d in DAYS}
O = json.load(open("/home/user/out/main-s43/read/three_options.json"))
DIP = json.load(open("/home/user/out/main-s43/read/the_dip.json"))
KINDS = (("a new price", "a new price | -", "a new price"), ("the 20-second line came over", "a line came over | line20", "line20"),
         ("the dipole came over", "a line came over | line60", "line60"))
G = ["not back to the entry", "0", "1", "2 to 4", "5 to 9", "10 to 19", "20 or more"]
def six(f):
    return ", ".join(str(f(d, w)) for d in DAYS for w in ("up", "down"))
print("RECEIPT (checked)")
print("lines whose low broke on distinct first breaks:", " | ".join(f"{R[d]['lines_whose_low_broke']:,} on {R[d]['distinct_first_breaks_each_way']:,}" for d in DAYS))
for label, rk, ok in KINDS:
    c = lambda d, w: R[d]["counts"][f"{rk} | {w}"]
    b = lambda d, w: c(d, w)["the_low_broke"]
    print(f"\n[{label}]")
    print("candidates:", six(lambda d, w: f"{c(d, w)['candidates']:,}"))
    print("the low never broke:", six(lambda d, w: c(d, w)["the_low_never_broke"]["candidates"]))
    print("the low broke (on distinct first breaks):", six(lambda d, w: f"{b(d, w)['candidates']:,} ({b(d, w)['distinct_first_breaks']:,})"))
    print("bail 2 at bail 1's own print:", six(lambda d, w: f"{b(d, w)['bail2_at_bail1s_own_print']:,}"))
    print("bail 2 fired in the first stay (bail 1's own print among them):", six(lambda d, w: f"{b(d, w)['bail2_fired_in_the_first_stay']:,}"))
    print("bail 2 fired in a later stay:", six(lambda d, w: f"{b(d, w)['bail2_fired_in_a_later_stay']:,}"))
    print("bail 2 never fired:", six(lambda d, w: b(d, w)["candidates"] - b(d, w)["bail2_fired"]))
    print("bail 3 fired in the first stay:", six(lambda d, w: f"{b(d, w)['bail3_fired_in_the_first_stay']:,}"))
    print("bail 3 fired in a later stay:", six(lambda d, w: f"{b(d, w)['bail3_fired_in_a_later_stay']:,}"))
    print("bail 3 never fired:", six(lambda d, w: b(d, w)["candidates"] - b(d, w)["bail3_fired"]))
    for word in ("bail 2", "bail 3", "bail 2 and bail 3 at the same print", "neither by the trade day's end"):
        print(f"closed by {word}:", six(lambda d, w: f"{b(d, w)['closed_by'][word]:,}"))
    for g in G:
        print(f"then went on {g}: lines (bail 2 before; bail 3 before; neither by that print):",
              six(lambda d, w: "{candidates:,} ({bail2_before_it_went_on:,}; {bail3_before_it_went_on:,}; {not_closed_by_the_print_it_went_on_to:,})".format(**b(d, w)["by_how_far_price_then_went_on"][g])))
    for h in ("no print between", "never above the entry", "0", "1", "2 to 4", "5 to 9", "10 to 19", "20 or more"):
        print(f"had gone {h} before the low broke:", six(lambda d, w: f"{b(d, w)['by_how_far_price_had_gone_before_the_low_broke'][h]['candidates']:,}"))
print("\n\nA FIRST LOOK (scratch scripts on the tables)")
A = ["1", "2", "3 to 4", "5 to 9", "10 or more"]
for label, rk, ok in KINDS:
    print(f"\n[{label}]")
    o = lambda d, w, name: O[f"{d} | {ok} | {w}"]["options"][name]
    for name in ("bail 1", "bail 2", "bail 3", "his rule (2, backstop 3)"):
        print(f"{name} closes 1 | 2 | 3 to 4 | 5 to 9 | 10 or more steps against the entry (print to print):",
              six(lambda d, w: " | ".join(f"{o(d, w, name)['closes_at_steps_against'][a]:,}" for a in A)))
        print(f"{name}: after its close price went 5 steps or more past the entry before a print below the close / of fired:",
              six(lambda d, w: f"{sum(o(d, w, name)['after_its_close_price_went'][g] for g in ('5 to 9', '10 to 19', '20 or more')):,} of {o(d, w, name)['fired']:,}"))
        print(f"{name}: after its close price did not come back to the entry before a print below the close:",
              six(lambda d, w: f"{o(d, w, name)['after_its_close_price_went']['not back to the entry']:,}"))
    dd = lambda d, w, g: DIP[f"{d} | {ok} | {w}"][g]
    for g in ("went on 5 steps or more past the entry", "went on 0 to 4 steps past the entry", "did not come back to the entry"):
        print(f"THE DIP, lines that {g}: n; deepest below the low 1 | 2 | 3 to 4 | 5 to 9 | 10 or more:",
              six(lambda d, w: f"{dd(d, w, g)['n']:,}: " + " | ".join(f"{dd(d, w, g)['deepest'][a]:,}" for a in A)))
        print(f"   the stay lasted under 1 s | 1 to 10 s | 10 to 60 s | 1 to 10 min | over 10 min | not back by the end:",
              six(lambda d, w: " | ".join(f"{v:,}" for v in dd(d, w, g)['seconds'].values())))
        print(f"   in the stay the 20-second line was ever with the trade; the dipole; neither:",
              six(lambda d, w: f"{dd(d, w, g)['line20_ever_with_in_the_stay']:,}; {dd(d, w, g)['line60_ever_with_in_the_stay']:,}; {dd(d, w, g)['both_never_with']:,}"))
