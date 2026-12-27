"""Reading (c): the changes that made MORE on all three trade days (reading (i) with the open mark), each base, each class, written in one line each:
what was changed | on each trade day the change from the base: with the mark / closed, and the stack's reading (ii) with the mark beside.
From the table read_c_counts.py kept (/home/user/out/s48/changes-table.parquet). Order of the lay; nothing ranked."""
import json
import pandas as pd
import changes as C
T = pd.read_parquet("/home/user/out/s48/changes-table.parquet")
def short(b, k):
    s = C.differs(C.BASE_KEY[b], k)
    for a, z in (('"its last side, kept through zero"', "KEPT"), ('"above zero"', "ABOVE0"), ('["member", ', "["), ('"at the low", "above", "higher, under the low", "higher, under the higher low", "back"', "FIVE"),
                 ("origin_line60_flips_with_less_against_", "o60:"), ("origin_line20_flips_with_less_against_", "o20:"), ("the_mean_of_the_four", "mean4"), ("fall_into_the_low", "fall"),
                 ('["push", "line60", "mean4", 9]', "PUSH9"), ('"the flips of line60"', "flips60"), ('"the flips of line20"', "flips20")):
        s = s.replace(a, z)
    return s
for b in C.BASE_LABEL:
    print("=" * 150)
    print("BASE", b, "=", C.BASE_LABEL[b])
    for cls in ["(a)", "(b)", "(c)", "(d)", "(e)", "(f)", "(g)", "(h)"]:
        t = T[(T.base == b) & (T.cls == cls) & (T.key != C.BASE_KEY[b])]
        m = t[(t.d_mark_02 > 0) & (t.d_mark_03 > 0) & (t.d_mark_17 > 0)]
        if not len(t):
            continue
        print(f" {cls} {len(m)} of {len(t)} changes made more on all three trade days with the mark")
        for r in m.to_dict("records"):
            print(f"   {short(b, r['key'])[:118]:<118} " + " | ".join(
                f"{d}: {r[f'd_mark_{d}']:+4.0f}/{r[f'd_closed_{d}']:+4.0f} tr{r[f'trades_{d}']:>5.0f} (ii)m{r[f'sum_across_with_the_open_mark_{d}']:+6.0f}" for d in ("02", "03", "17")))
