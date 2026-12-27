"""Reading (c): one change at a time from each base. Builds, in memory, one line for every change-stack with its record on each
trade day beside the base's (joined by the stack's key). Reads the placed files only. Nothing is ranked: views are lists."""
import json, re
import pandas as pd
import walkread as W

BASE_LABEL = {
    "F15": "F15, the flip stack",
    "F16b3": "F16, the higher-low stack, bail 3",
    "F16b2": "F16, the higher-low stack, bail 2",
    "FIVE": "the five kinds with the count, held to its turning",
    "ALONE": "the count alone, held",
}
BASE_KEY = dict(zip(BASE_LABEL, W.BASES.values()))
COLS = ["trades", "buying", "selling", "open", "sum_own", "sum_own_with_the_open_mark", "sum_across", "sum_across_with_the_open_mark",
        "closed_by_one_of_the_ten", "closed_by_the_count_turning", "fall_own", "below_own", "above_own"]
D3 = {"2023-10-02": "02", "2023-10-03": "03", "2023-10-17": "17"}


def load():
    S = {d: W.stacks(d) for d in W.DAYS}
    rows = []
    for b, label in BASE_LABEL.items():
        tag = f"one change from [{label}]: "
        keys = {}
        for d in W.DAYS:
            t = S[d]
            for k, la, said in zip(t.k, t.laid_as, t.said):
                for seg in la.split(" || "):
                    if tag in seg:
                        keys.setdefault(k, (seg.split(tag, 1)[1], said))
        for k, (change, said) in keys.items():
            row = {"base": b, "change": change, "cls": change[:3], "key": k, "said": said}
            for d in W.DAYS:
                t = S[d]
                has = k in t.index
                base = t.loc[BASE_KEY[b]]
                for c in COLS:
                    row[f"{c}_{D3[d]}"] = (t.loc[k][c] if has else float("nan"))
                row[f"d_mark_{D3[d]}"] = (t.loc[k]["sum_own_with_the_open_mark"] - base["sum_own_with_the_open_mark"]) if has else float("nan")
                row[f"d_closed_{D3[d]}"] = (t.loc[k]["sum_own"] - base["sum_own"]) if has else float("nan")
                row[f"d_across_mark_{D3[d]}"] = (t.loc[k]["sum_across_with_the_open_mark"] - base["sum_across_with_the_open_mark"]) if has else float("nan")
            rows.append(row)
    return pd.DataFrame(rows), S


def differs(base_key, key):
    """What a change-stack's key differs in from its base's, in the key's own words."""
    a, b = json.loads(base_key), json.loads(key)
    names = ["starts", "count", "layers", "way out", "prove"]
    out = []
    for n, x, y in zip(names, a, b):
        if x != y:
            out.append(f"{n}: {json.dumps(y)}")
    return "; ".join(out)


def n(x):
    return "   ." if x != x else f"{x:+4.0f}"


def line(r):
    """One change: on each trade day, trades | (i) with the mark (and its change from the base) | (i) closed (change) | (ii) with the mark."""
    parts = []
    for d in ("02", "03", "17"):
        tr = r[f"trades_{d}"]
        parts.append(f"{d}: tr {'  .' if tr != tr else f'{tr:3.0f}'} (i)m {n(r[f'sum_own_with_the_open_mark_{d}'])} [{n(r[f'd_mark_{d}'])}] cl {n(r[f'sum_own_{d}'])} [{n(r[f'd_closed_{d}'])}] (ii)m {n(r[f'sum_across_with_the_open_mark_{d}'])}")
    return " | ".join(parts)
