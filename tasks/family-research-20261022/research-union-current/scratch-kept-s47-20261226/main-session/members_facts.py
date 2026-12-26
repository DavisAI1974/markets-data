"""What the counts program lays by sign today, by name pattern, and a few facts the mends lean on. No count of what came."""
import re, sys, collections
from pathlib import Path
import numpy as np
sys.path.insert(0, "/home/user/wt/markets-8e172b0")
from root import fitting_counts as FC, swing_fitting as SF, swing_trades as STR
day = sys.argv[1]
rows = Path("/home/user/out/rows") / day
fit = rows / "afterwards" / "swing-fitting"
calls = FC.calls_table(fit / f"research-fitting-calls-{day}.parquet")
starts = FC.starts_table(SF.placed(rows, day)["join"], fit / f"research-fitting-starts-{day}.parquet", calls["T"])
forms = sorted(SF.FORMS, key=len, reverse=True)
def pattern(name):
    for f in forms:
        if name.endswith("_" + f): return name[: -len(f)] + "<form>"
    for r in ("size_at_the_best_quote","size_of_the_best_2_levels","size_of_the_best_3_levels","size_of_the_best_5_levels","size_of_the_best_10_levels","size_of_the_whole_book","line_20s_side","line_20s_turn","line_60s_side","line_60s_turn","flow_300s_side","flow_300s_turn"):
        name = name.replace(r, "<reading>")
    return re.sub(r"line(20|60)", "line<N>", name)
for X in (starts, calls):
    laid, not_laid = FC.members_of(X)
    by = collections.defaultdict(lambda: collections.Counter())
    for n, m in laid.items():
        v = X["T"][n]
        neg = bool((v < 0).any()) if FC.is_number(v) else None
        by[m["how"]][(pattern(n), neg)] += 1
    print("=====", X["name"], day, "laid", len(laid), "not laid", len(not_laid))
    for how in ("sign", "third"):
        print("--", how)
        for (p, neg), c in sorted(by[how].items()):
            print(f"   {c:4d}  below zero on a line: {neg}   {p}")
    print("-- words:", len(by["words"]), "patterns")
T = starts["T"]
print("BACK_OF", SF.BACK_OF); print("BACK_IN", SF.BACK_IN)
print("back_of_is words:", sorted(set(T["back_of_is"].tolist())))
print("bq words:", sorted(set(T["bq"].tolist())))
print("STR.AT_THE_ORIGIN:", repr(STR.AT_THE_ORIGIN), "| CLOSED word?", [w for w in dir(STR) if w.isupper() and isinstance(getattr(STR,w), str)][:30])
e = T["bq_exchange_events_from_the_origin"]
print("bq events from origin: min", np.nanmin(e), "lines with 0:", int((e == 0).sum()), "nan with bq closed word:", int((np.isnan(e) & ~np.isin(T["bq"], [STR.NO_LIFE, "empty"])).sum()))
for x in STR.OUT_NAMES:
    print("  ", x, "words:", sorted(set(T[x].tolist()))[:6])
print("kinds", STR.KINDS, "stands", STR.STANDS, "lines", SF.LINES, "standings", SF.STANDING_COLUMN)
print("look-ahead readings", list(__import__("root.look_ahead", fromlist=["x"]).READINGS))
print("going back then", SF.GOING_BACK_THEN)
