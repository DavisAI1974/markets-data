"""Writes the file of stacks of THE THIRD LAY of the walk (the fitting's page, tenth note), for `python3 -m root.fitting_walk ... --stacks`.
Run with PYTHONPATH=/home/user/Markets:/home/user/markets-data/.../scratch-kept-s49-20261227/main-session/reading (for walkread).
The words of the program are taken from the program (its lists of lines, standings, tenths and readings). The member layers are the ones
the FIRST LAYS laid on the same shape (their placed files' own keys, the three research trade days joined): nothing is walked here and
no sum is read here (only the column `key` of the placed first lays is opened)."""
import json, sys
import pyarrow.parquet as pq
from root import fitting_walk as P
from root import swing_fitting as SF
import walkread as W

T, KEPT = P.TURNING, P.HIS
HIS = P.HIS_COUNT
LOW8 = ("line60", "fall_into_the_low_at_0_8", KEPT)           # the count on OUR LOW (W-4 of the ninth note)
M7 = ("line60", f"{SF.MEAN}_at_0_7", KEPT)                    # the mean of the four at the dial's 0.7 (more on all three on four bases, N-27 (c))
COUNT_NAME = {HIS: "his count", LOW8: "the count on our low at 0.8", M7: "the count at the dial's 0.7"}
F60, F20, UL, FIVE = P.F60, P.F20, P.UNDER_THE_LOW, list(P.FIVE)
PUSH, C14 = P.BIG_PUSH, P.BIG_AGAINST
out = []


def add(why, starts, count, layers, way, prove=False):
    out.append(dict(why=why, starts=list(starts), count=list(count) if count else None, layers=[list(l) for l in layers],
                    out=[list(p) if isinstance(p, tuple) else p for p in way], prove=prove))


# ---- the member layers the first lays laid on each shape (E2 (f), "one member added as a layer"), read from the placed keys
def members_laid(starts, way, base_layers):
    found = set()
    for d in W.DAYS:
        n = d.replace("-", "")
        keys = pq.read_table(W.folder(d) / f"research-fitting-walk-stacks-first-lays-{n}.parquet", columns=["key"]).column("key").to_pylist()
        for k in keys:
            s, c, layers, o, prove = json.loads(k)
            if s == list(starts) and c == list(HIS) and o == list(way) and not prove and len(layers) == len(base_layers) + 1:
                rest = [tuple(l) for l in layers if tuple(l) not in base_layers]
                if len(rest) == 1 and rest[0][0] == "member":
                    found.add(rest[0])
    return sorted(found)


MEMBERS = {"flip": members_laid([F60], ["b3", T], [PUSH]), "UL": members_laid([UL], ["b3", T], []), "FIVE": members_laid(FIVE, [T], [])}
NAMED = [("last flip at or above", line, s, t, word) for line in SF.LINES for s in SF.STANDINGS for t in SF.TENTHS for word in (P.WITH, P.AGAINST, P.NONE_YET)]
PUSHES = [("push", line, s, t) for line in SF.LINES for s in SF.STANDINGS for t in SF.TENTHS]
BROUGHT = [("brought", line, how) for line in SF.LINES for how in (P.A_TRADE, P.LEAVING)]
SHAPE = {"flip": ("his flip stack", [F60], [PUSH]), "UL": ("his higher-low stack", [UL], []), "FIVE": ("the five kinds together", FIVE, [])}

# ---- G1: the next big flip against the trade, big measured our way and his, joined to the way out (the open trade at the end)
AGAINST = [(P.FLIP_AGAINST, line, s, t) for line in SF.LINES for s in SF.STANDINGS for t in (7, 8, 9)]
for shape, bails in (("flip", [(), ("b3",)]), ("UL", [(), ("b2",), ("b3",)]), ("FIVE", [()])):
    name, starts, layers = SHAPE[shape]
    for count in (HIS, LOW8, M7):
        for b in bails:
            add(f"G1 [{name}; {COUNT_NAME[count]}]: the same stack as it stands, beside", starts, count, layers, b + (T,))
            for a in AGAINST:
                add(f"G1 [{name}; {COUNT_NAME[count]}]: the next big flip against the trade joined, big measured by each standing at 0.7 to 0.9 on each line",
                    starts, count, layers, b + (T, a))

# ---- G2: our starts added to his flips (the time out of a trade)
for starts in ([F60], [F60, UL], [F60] + FIVE, [F60, F20], [F60, F20] + FIVE):
    for layers in ([PUSH], []):
        for count in (HIS, LOW8, M7):
            for way in ((T,), ("b3", T), ("b3", T, C14)):
                add("G2: our starts added to his flips, with and without his big push, under the turning, his bail and his next big flip against", starts, count, layers, way)

# ---- G3: the third change: one more layer on a changed count and a changed way out
BASES = [("flip", LOW8, (T,)), ("flip", LOW8, ("b3", T)), ("UL", LOW8, (T,)), ("FIVE", LOW8, (T,)), ("FIVE", M7, (T,))]          # above zero in both readings on all three
for count in (HIS, LOW8):                                                                                                         # below zero in reading (ii)
    BASES += [("UL", count, (x, T)) for x in ("x1", "x2", "x3p")] + [("UL", count, ("b3", T, C14))]
    BASES += [("FIVE", count, ("x2", T)), ("FIVE", count, (T, C14)), ("flip", count, ("b3", T, C14))]
for shape, count, way in BASES:
    name, starts, layers = SHAPE[shape]
    base = f"G3 [{name}; {COUNT_NAME[count]}; {P.way_out_words(P.out_of(way))}]"
    add(base + ": the base as it stands", starts, count, layers, way)
    if any(p in P.TEN for p in way):
        add(base + ": the rule of the run 'prove'", starts, count, layers, way, True)
    for m in MEMBERS[shape]:
        add(base + ": one member of ours added as a layer", starts, count, layers + [m], way)
    for l in NAMED:
        add(base + ": one named reading of the last flip added as a layer", starts, count, layers + [l], way)
    for l in PUSHES:
        if l not in layers:
            add(base + ": 'it ended a big push' added as a layer, at each standing and tenth on each line", starts, count, layers + [l], way)
    for l in BROUGHT + [("dipole",)]:
        add(base + ": one of his other layers added", starts, count, layers + [l], way)

# ---- G4: the three cells where W-5 was not so (the five kinds under the guard at the print)
SECOND = {HIS: ("member", "origin_line60_flips_with_less_against_fall_into_the_low_at_0_8", "above zero"),
          LOW8: ("member", f"origin_line60_flips_with_less_against_{SF.MEAN}_at_0_9", "above zero")}
for count in (HIS, LOW8):
    base = f"G4 [the five kinds together; {COUNT_NAME[count]}; the first of x3p and the turning]"
    for prove in (False, True):
        add(base + ": as it stands, and with the rule 'prove'", FIVE, count, [], ("x3p", T), prove)
        for l in (SECOND[count], PUSH, ("push", "line60", "fall_into_the_low", 8), P.FRESH, ("dipole",), P.LAST_BIG_AGREES,
                  ("last flip at or above", "line60", "fall_into_the_low", 8, P.WITH), ("member", "dipole_with_at_the_origin", "false")):
            add(base + ": one layer added (the other count agrees; his big push by his measure and by our low; a fresh trade brought it; the dipole with and not with the trade; the last big flip agrees), with and without 'prove'",
                FIVE, count, [l], ("x3p", T), prove)

json.dump(out, open(sys.argv[1], "w"), indent=0)
import collections
c = collections.Counter(o["why"].split(" [")[0].split(":")[0] for o in out)
print(len(out), "stacks said;", dict(c))
print("member layers taken from the first lays' keys:", {k: len(v) for k, v in MEMBERS.items()}, "| named readings", len(NAMED), "| pushes", len(PUSHES), "| brought", len(BROUGHT))
keys = {json.dumps([o["starts"], o["count"], sorted(o["layers"], key=repr), o["out"], o["prove"]]) for o in out}
print("distinct by their words:", len(keys))
bad = [o for o in out if P.why_not_said(P.spec(o["starts"], o["count"], [tuple(l) for l in o["layers"]], tuple(tuple(p) if isinstance(p, list) else p for p in o["out"]), o["prove"]))]
print("stacks the program says it cannot walk for their own words:", len(bad), [P.why_not_said(P.spec(o["starts"], o["count"], [tuple(l) for l in o["layers"]], tuple(tuple(p) if isinstance(p, list) else p for p in o["out"]), o["prove"])) for o in bad[:3]])
