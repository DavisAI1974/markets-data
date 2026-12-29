"""Fifty-first session, for the design of the question of work 1. Reads, each build day its own, the stored `stack-lines` and `stack-calls` (place columns only).
Counts the ticks at which one line or more is handed (a line is handed at its origin's place: `tools/decider/stack_trader.py` line 249 holds every handed line
to `origin_position_on_tape`), how many lines such a tick holds, and how the lines split by table and kind. Counts only: no price, no result, nothing pooled."""
import collections, json, sys
import pyarrow.parquet as pq
out = {}
for d in ("20231003", "20231017"):
    L = pq.read_table(f"/home/user/out/rows/{d}/stack-lines-{d}.parquet", columns=["table", "kind", "apart", "apart_free", "origin_position_on_tape"]).to_pylist()
    C = pq.read_table(f"/home/user/out/rows/{d}/stack-calls-{d}.parquet", columns=["tick_position_on_tape", "tick_received_ns"])
    per = collections.Counter(r["origin_position_on_tape"] for r in L)
    starts = {r["origin_position_on_tape"] for r in L if r["table"] == 0}; calls = {r["origin_position_on_tape"] for r in L if r["table"] == 1}
    call_ticks = set(C["tick_position_on_tape"].to_pylist())
    n = collections.Counter(per.values())
    bands = {"one line": n[1], "two": n[2], "three": n[3], "four to six": sum(v for k, v in n.items() if 4 <= k <= 6), "seven and more": sum(v for k, v in n.items() if k >= 7), "the most at one tick": max(per.values())}
    out[d] = dict(rows_of_stack_lines=len(L), ticks_at_which_a_line_begins=len(per), of_them_with_a_start_of_table_0=len(starts), of_them_with_a_line_of_table_1=len(calls),
                  of_them_with_both=len(starts & calls), lines_at_one_tick=bands,
                  lines_by_table_and_kind={f"{t} {k}": v for (t, k), v in sorted(collections.Counter((r["table"], r["kind"]) for r in L).items(), key=str)},
                  lines_marked_apart=sum(bool(r["apart"]) for r in L), lines_marked_apart_free=sum(bool(r["apart_free"]) for r in L),
                  ticks_with_a_call_by_place=len(call_ticks), ticks_with_a_call_by_received_nanosecond=len(set(C["tick_received_ns"].to_pylist())),
                  ticks_with_a_call_at_which_no_line_begins=len(call_ticks - set(per)), ticks_at_which_a_line_of_table_1_begins_that_hold_no_call=len(calls - call_ticks))
json.dump(out, sys.stdout, indent=1); print()
