"""Reviewer 1027: the platform's write() flushes the journal after every row; what that does to the gzip file. The kept journal of run 9c738b13 (real rows)."""
import gzip, subprocess, io, time
raw = gzip.decompress(subprocess.run(["git","-C","/home/user/markets-data","show","05085359:tasks/family-research-20261022/research-union-current/paper-trading-20261123/trials-20261129/30-minute-test-from-the-sheet-9c738b138d67400ab24718466c34041f/events.jsonl.gz"],capture_output=True).stdout).decode()
import json, os
rows = raw.splitlines(keepends=True)
for level in (6, 9):
    for flush in (False, True):
        p = "/home/user/out/r1027/j.gz"
        if os.path.exists(p): os.remove(p)
        t = time.perf_counter(); f = gzip.open(p, "xt", encoding="utf8", newline="\n", compresslevel=level)
        for r in rows:
            f.write(r)
            if flush: f.flush()
        f.close(); print("level", level, "flush a row", flush, "bytes", os.path.getsize(p), "of raw", len(raw.encode()), "rows", len(rows), "s", round(time.perf_counter() - t, 2))
        assert gzip.open(p, "rt", encoding="utf8", newline="\n").read() == raw
        os.remove(p)
