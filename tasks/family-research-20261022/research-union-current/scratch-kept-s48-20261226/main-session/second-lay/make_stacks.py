"""Writes the file of stacks of THE SECOND LAY of the walk (the fitting's page, ninth note), for `python3 -m root.fitting_walk ... --stacks`.
Run with PYTHONPATH=/home/user/Markets. The words of the program are taken from the program (its lists of lines, forms and readings); nothing is walked here."""
import json, sys
from root import fitting_walk as P
from root import swing_fitting as SF

out = []
add = lambda why, starts, count, layers, way: out.append(dict(why=why, starts=list(starts), count=list(count) if count else None,
                                                             layers=[list(l) for l in layers], out=[list(p) if isinstance(p, tuple) else p for p in way], prove=False))
COUNTS = [(line, form, reading) for line in SF.LINES for form in SF.FORMS for reading in P.READINGS]          # 2 lines x 51 forms x 2 readings = 204
OURS_OUT = ("x1", "x2", "x3p", "x3q", "j1", "j2")
T = P.TURNING

for form in SF.FORMS:                                      # E3 (a): the count alone, held, on the 20-second line
    for reading in P.READINGS:
        add("E3 (a) the count alone, held, on the 20-second line", [P.F20], ("line20", form, reading), [("came over",)], (T,))

SHAPES = [("his flip stack", [P.F60], [P.BIG_PUSH], ("b3",)),
          ("his higher-low stack", [P.UNDER_THE_LOW], [], ("b2", "b3")),
          ("the five kinds with the count", list(P.FIVE), [], ())]
for name, starts, layers, bails in SHAPES:                 # E3 (b): the count's measure (hole H1) and the way out (hole H2), together
    for count in COUNTS:
        add(f"E3 (b) [{name}]: the count in each form, held to its turning", starts, count, layers, (T,))
        for b in bails:
            add(f"E3 (b) [{name}]: the count in each form, the first of his bail and the turning", starts, count, layers, (b, T))
            add(f"E3 (b) [{name}]: the count in each form, his bail, the turning and the next big flip against the trade", starts, count, layers, (b, T, P.BIG_AGAINST))
        if not bails:
            add(f"E3 (b) [{name}]: the count in each form, the turning and the next big flip against the trade", starts, count, layers, (T, P.BIG_AGAINST))
        for x in OURS_OUT:
            add(f"E3 (b) [{name}]: the count in each form, the first of one of our ways out that wait for the lines and the turning", starts, count, layers, (x, T))
json.dump(out, open(sys.argv[1], "w"), indent=0)
import collections
c = collections.Counter(o["why"].split(":")[0] for o in out)
print(len(out), "stacks said;", dict(c))
