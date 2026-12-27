"""Adds to a trade day's FILES.md (the daily files' own page) what the three stack layers are, and their four files with bytes and sha256.
argv: the trade day (yyyymmdd), the Markets commit, the receipt, the FILES.md to add to. Nothing of FILES.md is changed: lines are added at its end."""
import hashlib
import json
import sys
from pathlib import Path

n, commit, receipt, page = sys.argv[1], sys.argv[2], Path(sys.argv[3]), Path(sys.argv[4])
r = json.loads(receipt.read_text())
rows = r["rows"]
cols = {k: len(v) for k, v in r["columns"].items()}
text = page.read_text(encoding="utf8")
assert "stack-lines" not in text
add = (f"\n- THE THREE LAYERS A STACK READS AT A START, BESIDE THE ROWS (forty-ninth session, 2026-12-27; Markets `{commit}`, `root/stack_layers.py`; made on the "
       "session's machine from the placed join table, the fitting's two tables, the counts of the fitting and the gated stored rows of this trade day; no run). "
       f"`stack-lines-{n}.parquet`: one row for every line a stack can be offered (a start of the join table or a call of the fitting), placed at the line's origin "
       f"(`origin_received_ns`, `origin_position_on_tape`), with what the walk reads of the line at its origin: {rows['stack-lines']:,} rows, {cols['stack-lines']} "
       f"columns ({r['members']} of them the members, `m__<member>`). `stack-calls-{n}.parquet`: one row for every call of the two stored lines, placed at the call's "
       f"tick (`tick_received_ns`, `tick_position_on_tape`): {rows['stack-calls']:,} rows, {cols['stack-calls']} columns. `stack-closes-{n}.parquet`: one row each "
       "time one of the ten ways out closes a line after its origin, placed at the closing tick (`close_received_ns`, `close_position_on_tape`); it says only that "
       f"the way out closed there: no result and no quote; that a way out never closes is in no row and no column: {rows['stack-closes']:,} rows, "
       f"{cols['stack-closes']} columns. `STACK-LAYERS-{n}.json` is their receipt: every column's source and the word for when it is known, each file's order, rows "
       "and sha256. EVERY ROW IS KNOWN AT THE TIME AND PLACE IT IS PLACED AT (their entries: Markets `tools/kgraph/known_at.py`, kind `known`): the feed hands a row "
       "at the first tick at or after it, and ONLY TO A RUN THAT ASKS FOR THESE LAYERS (Markets `tools/decider/feed_rows.py`, `ONLY_WHEN_ASKED`). The quotes of a "
       "line are in whole price steps, MIRRORED for a sell. THEY WERE MADE AFTERWARDS from the whole trade day's tables and are only PLACED at the time each row is "
       "known: no program makes them at the tick from the tape alone yet. Checked by `tests/root/test_stack_layers.py` (10 tests, passed on these files before "
       "placing); the program, the made files on the stored rows and the entries were read by reviewer run 1070 before placing (nothing in the layers to mend; one "
       "note: four members' source words are later than the origin and their values are known at the origin; its hand-back word for word in markets-data "
       "`tasks/family-research-20261022/research-union-current/paper-trading-20261123/reviews-20261124/`). Tables for a paper run: nothing ranked, pooled or "
       "costed; gross, provisional.\n\n| File | Bytes | sha256 |\n|---|---|---|\n")
for name in (f"stack-lines-{n}.parquet", f"stack-calls-{n}.parquet", f"stack-closes-{n}.parquet", f"STACK-LAYERS-{n}.json"):
    b = (receipt.parent / name).read_bytes()
    add += f"| `{name}` | {len(b)} | `{hashlib.sha256(b).hexdigest()}` |\n"
page.write_text(text.rstrip("\n") + "\n" + add, encoding="utf8")
print("added to FILES.md:", len(add), "characters")
