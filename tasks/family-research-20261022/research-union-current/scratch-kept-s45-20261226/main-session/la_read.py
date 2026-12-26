"""Reads the three look-ahead receipts and prints, compactly, what the entry is written from. Nothing is pooled: every
figure is one trade day's, said in the order 2023-10-02 | 2023-10-03 | 2023-10-17."""
import json
import sys

DAYS = ("20231002", "20231003", "20231017")
BASE = sys.argv[1] if len(sys.argv) > 1 else "/home/user/out/look-ahead/placing"
R = {d: json.load(open(f"{BASE}/{d}/LOOK-AHEAD-{d}.json")) for d in DAYS}
C = {d: R[d]["counts"] for d in DAYS}
READINGS = list(C[DAYS[0]]["moves"]["bid up"]["readings"])
CELLS = list(C[DAYS[0]]["moves"])
three = lambda f: " | ".join(str(f(d)) for d in DAYS)
W, A, N = "with the move", "against the move", "no reading"

print("FILES", {d: {k: (v["lines"], v["columns"], v["sha256"][:12]) for k, v in R[d]["files"].items()} for d in DAYS})
print("rows, events, prints:", three(lambda d: (R[d]["rows_of_the_trade_day"], R[d]["exchange_events"], R[d]["prints"])))
print("quotes at events' ends:", three(lambda d: {k: v for k, v in R[d]["the_quotes_at_the_events_ends"].items() if k != "what"}))
print("times each reading came over:")
for name in READINGS:
    print("  ", name, three(lambda d: R[d]["times_each_reading_came_over"][name]))
print("\nMOVES, undone by the end, steps tenths, went-on tenths")
for cell in CELLS:
    print(cell, "| moves", three(lambda d: C[d]["moves"][cell]["moves"]), "| undone", three(lambda d: C[d]["moves"][cell]["undone_by_the_end"]))
    print("    steps tenths", three(lambda d: [int(x) for x in C[d]["moves"][cell]["steps_of_the_move_in_tenths"]]))
    print("    went on tenths", three(lambda d: [int(x) for x in C[d]["moves"][cell]["went_on_steps_in_tenths"]]))
print("\nJUST BEFORE THE MOVE: with-against-none ; since (seconds: tenth 10, 50, 90) of those with, of those against")
for cell in CELLS:
    print("==", cell)
    for name in READINGS:
        rec = lambda d: C[d]["moves"][cell]["readings"][name]
        print(f"  {name:28s}", three(lambda d: "%d-%d-%d" % tuple(rec(d)["just_before_the_move"][k] for k in (W, A, N))))
        fmt = lambda v: "-" if v is None else ("%.3g" % v)
        for side in (W, A):
            print(f"      since, {side:16s}: s", three(lambda d: "/".join(fmt(rec(d)["stood_since"][side]["seconds_in_tenths"][i]) for i in (1, 5, 9))),
                  "; events", three(lambda d: "/".join(fmt(rec(d)["stood_since"][side]["exchange_events_in_tenths"][i]) for i in (1, 5, 9))),
                  "; prints", three(lambda d: "/".join(fmt(rec(d)["stood_since"][side]["prints_in_tenths"][i]) for i in (1, 5, 9))))
        print("      came with: together/after/never", three(lambda d: "%d/%d/%d" % tuple(rec(d)["came_with"][k] for k in ("together", "after", "not by the end of the trade day"))),
              "; after s 10/50/90:", three(lambda d: "/".join(fmt(rec(d)["came_with"]["after_seconds_in_tenths"][i]) for i in (1, 5, 9))))
SHORT = {"above every slid count": "A", "below every slid count": "B", "inside the slid counts": "."}
print("\nAT EACH DISTANCE, BEFORE: with less against (real) and where it stands beside its 20 slid counts (A above, B below, . inside), three trade days")
secs = [p["seconds"] for p in C[DAYS[0]]["moves"]["bid up"]["readings"][READINGS[0]]["at_each_distance_read"]]
print("distances:", secs)
for part, lean, word in (("BEFORE", "with_less_against_before_the_move", "before_the_move_beside_its_slid_counts"),
                         ("AFTER", "with_less_against_after_the_move", "after_the_move_beside_its_slid_counts")):
    print("\n#####", part)
    for cell in CELLS:
        print("==", cell)
        for name in READINGS:
            prof = lambda d: C[d]["moves"][cell]["readings"][name]["at_each_distance_read"]
            marks = ["".join(SHORT[prof(d)[i][word]] for d in DAYS) for i in range(len(secs))]
            print(f"  {name:28s}", " ".join(marks))
            for i in (3, 7, 9, 12, 14, 16, 18, 20):
                p = lambda d: prof(d)[i]
                low, high = ("slid_with_less_against_lowest", "slid_with_less_against_highest") if part == "BEFORE" else ("slid_after_with_less_against_lowest", "slid_after_with_less_against_highest")
                print(f"      {secs[i]:>7}s", three(lambda d: "%d [%d..%d]" % (p(d)[lean], p(d)[low], p(d)[high])))
print("\nTHE READINGS TABLE: after a reading came over (up / down), what each kind of price did next")
for key in C[DAYS[0]]["readings"]:
    print("==", key, "| times", three(lambda d: C[d]["readings"][key]["times_it_came_over"]), "| stood s 10/50/90",
          three(lambda d: "/".join("-" if v is None else "%.3g" % v for v in (C[d]["readings"][key]["stood_seconds_in_tenths"][i] for i in (1, 5, 9)))))
    for kind in ("bid", "ask", "print"):
        rec = lambda d: C[d]["readings"][key][kind]
        print(f"   {kind:5s} together with/against", three(lambda d: "%d/%d" % (rec(d)["moved_together_with_the_reading"], rec(d)["moved_together_against_the_reading"])),
              "| next with/against", three(lambda d: "%d/%d" % (rec(d)["next_move_with_the_reading"], rec(d)["next_move_against_the_reading"])),
              "| lean [slid]", three(lambda d: "%d [%d..%d] %s" % (rec(d)["with_less_against"], rec(d)["slid_with_less_against_lowest"], rec(d)["slid_with_less_against_highest"],
                                                                    SHORT[rec(d)["beside_its_slid_counts"]])))
        for word in ("with", "against"):
            part = lambda d: rec(d)[f"the_next_moves_{word}_the_reading"]
            print(f"        next {word:7s}: still stood", three(lambda d: part(d)["of_them_the_reading_still_stood"]),
                  "| after s 10/50/90", three(lambda d: "/".join("-" if v is None else "%.3g" % v for v in (part(d)["after_seconds_in_tenths"][i] for i in (1, 5, 9)))),
                  "| went on steps 50/90", three(lambda d: "/".join("-" if v is None else "%d" % v for v in (part(d)["went_on_steps_in_tenths"][i] for i in (5, 9)))))
