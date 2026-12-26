import sys, datetime as dt, numpy as np, pyarrow as pa, pyarrow.parquet as pq, collections
sys.path.insert(0, "/home/user/Markets")
from root import tape
from pathlib import Path
rows = Path("/home/user/out/rows/2023-10-02"); day = dt.date(2023, 10, 2)
files = tape.stored_row_files(rows, day)
print("row files", [f.name for f in files])
cols = ["position_on_tape", "received_time_ns", "exchange_event", "ends_exchange_event", "action", "side", "price", "size", "row_label", "what_happened",
        "best_bid", "best_ask", "best_bid_size", "best_ask_size", "bid_total_size", "ask_total_size", "bid_levels", "ask_levels",
        "touched_price", "touched_line_size_before", "touched_line_size_after", "left_price", "left_line_size_before", "left_line_size_after", "irregular"]
t = pa.concat_tables([pq.read_table(f, columns=cols) for f in files])
print("stored rows", t.num_rows)
print("row_label", collections.Counter(t.column("row_label").to_pylist()))
gated = np.fromiter((p for p, _ in tape.rows_for_calculations(rows, day, [])), np.int64)
pos = t.column("position_on_tape").to_numpy()
print("gated", len(gated), "first stored pos", pos[0], "first gated", gated[0], "last stored", pos[-1], "last gated", gated[-1])
print("actions", collections.Counter(t.column("action").to_pylist()))
print("side", collections.Counter(t.column("side").to_pylist()))
wh = t.column("what_happened").to_pylist(); print("what_happened", collections.Counter(wh))
tp = t.column("touched_price").to_pylist(); lp = t.column("left_price").to_pylist()
print("touched not none", sum(x is not None for x in tp), "left not none", sum(x is not None for x in lp))
print("events", len(set(t.column("exchange_event").to_pylist())), "ends", sum(t.column("ends_exchange_event").to_pylist()))
print("irregular", collections.Counter(t.column("irregular").to_pylist()).most_common(5))
d = t.slice(0, 6).to_pydict()
for k in cols: print(k, d[k])
f = pq.ParquetFile(rows / "book-pictures-20231002-part000.parquet")
b = f.read_row_group(0, columns=["picture_position", "why", "side", "price", "size"])
pp = b.column("picture_position").to_numpy(); why = b.column("why").to_pylist()
first = pp[0]; n0 = int((pp == first).sum())
print("first picture position", first, "why", why[0], "orders", n0, "row groups", f.metadata.num_row_groups, "next picture", pp[n0], why[n0])
