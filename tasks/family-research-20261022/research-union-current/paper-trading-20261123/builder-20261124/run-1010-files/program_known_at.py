"""builder run 1010, a CHECK OF A CLAIM on stored files (not a check file, not committed): is what the crypto and ng program's
columns say at a row fixed at that row? The program's trades are walked FORWARD over the stored 60-second reads, the stored turn
marks and the stored tape, deciding each start and end only from what has arrived, and compared with the stored columns at every
tape trade. Nothing is written but the printout. Trade days 2023-10-02, -03 and -17 only."""
import io, collections
import sys

sys.path.insert(0, "/home/user/wt/b1010")
import pyarrow.parquet as pq

from crypto_ng import tick
from tools.kgraph import signal_packet as sp

src = sp.PlaneSource("/home/user/planes.git")


def table(commit, day, name):
    raw = src.blob(commit, f"crypto-ng-tick/crypto-ng-tick-{name}-{day.replace('-', '')}.parquet")
    return pq.read_table(io.BytesIO(raw)).to_pydict()


for day in ("2023-10-02", "2023-10-03", "2023-10-17"):
    commit = sp.plane_catalog(src, day)[0]
    lean, turns, tape, made = (table(commit, day, n) for n in ("lean-60s", "turns", "tape-trades", "program-trades"))
    row_of = {p: i for i, p in enumerate(tape["position_on_tape"])}
    marks = {c: (1 if s == "buy" else -1) for c, s in zip(turns["marked_read"], turns["side"])}
    starts, ends, under, waited = {}, {}, {}, []
    pos, live, wait = None, None, None          # the position (number, side); a turn awaiting its fill (side, moment); the cap
    n = 0
    for r, (at, p) in enumerate(zip(lean["moment_received_ns"], lean["position_on_tape"])):
        if wait is not None and at > wait:      # the wait has run out: decided now
            waited.append((pos[0], wait, at))
            pos, wait = None, None
        if r in marks:
            s = marks[r]
            if live is not None:                # the next turn is marked first: the pending turn is not filled
                if pos is not None:
                    wait = live[1] + tick.WAIT_NS
                    if at > wait:
                        waited.append((pos[0], wait, at))
                        pos, wait = None, None
                live = None
            if wait is None and not (pos is not None and pos[1] == s):
                live = (s, at, r)
        if p is None:
            continue
        i = row_of[p]
        buy = tape["side"][i] == "buy"
        if live is not None and r > live[2] and buy == (live[0] < 0):
            if pos is not None:
                ends[i] = pos[0]
            pos, live = (n, live[0]), None
            starts[i] = n
            n += 1
        elif wait is not None and buy == (pos[1] > 0):
            ends[i] = pos[0]
            pos, wait = None, None
        under[i] = None if pos is None else pos[0]

    stored_starts = {i: v for i, v in enumerate(tape["starts_program_trade"]) if v is not None}
    stored_ends = {i: v for i, v in enumerate(tape["ends_program_trade"]) if v is not None}
    # a tape trade with no side has no read of its own: it stands after the last sided trade before it
    last, causal = None, []
    for i, side in enumerate(tape["side"]):
        if side is not None:
            last = under.get(i)
        causal.append(last)
    differ = [i for i, (a, b) in enumerate(zip(causal, tape["program_trade_under_way"])) if a != b and tape["side"][i] is not None]
    kinds = collections.Counter((causal[i] is not None, tape["program_trade_under_way"][i] is not None) for i in differ)
    how = collections.Counter(made["ended"])
    out = [k for k, e in enumerate(made["ended"]) if e == tick.END_WAIT_OUT]
    late = []                                   # ended by the wait running out: when could that first be known
    marks_in_order = sorted(zip(turns["marked_read"], turns["marked_received_ns"]))
    for k in out:
        cap = made["end_received_ns"][k]
        closing = max((c for c in range(len(marks_in_order)) if marks_in_order[c][1] <= cap - tick.WAIT_NS), default=None)
        after = marks_in_order[closing + 1][1] if closing is not None and closing + 1 < len(marks_in_order) else None
        late.append(None if after is None else max(cap, after) - cap)
    print(day, "commit", commit[:8], "tape trades", len(tape["side"]), "program trades", len(made["trade"]))
    print("  starts stored", len(stored_starts), "walked forward", len(starts), "differ",
          len(set(stored_starts.items()) ^ set(starts.items())))
    print("  ends stored", len(stored_ends), "walked forward", len(ends), "differ", len(set(stored_ends.items()) ^ set(ends.items())))
    print("  start columns against the program-trades row: onset rows",
          sum(1 for k, p in enumerate(made["onset_position_on_tape"]) if starts.get(row_of[p]) == k), "of", len(made["trade"]))
    print("  program_trade_under_way: sided tape trades where the stored value is not what was decided by that row:", len(differ),
          "(walked forward holds a trade, stored holds one):", dict(kinds))
    print("  how trades ended:", dict(how))
    print("  ended by the wait running out:", len(out), "| decided later than the stored end time:", sum(1 for x in late if x),
          "| with no later turn mark:", sum(1 for x in late if x is None),
          "| longest ns between the stored end and the deciding turn mark:", max((x for x in late if x is not None), default=None))
