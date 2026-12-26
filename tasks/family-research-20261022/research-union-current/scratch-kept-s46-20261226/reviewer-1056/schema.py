import glob, pyarrow.parquet as pq
b = "/home/user/out/rows/2023-10-02/afterwards/"
for d in ("swing-candidates", "swing-turns", "swing-bails", "swing-lows", "swing-trades", "look-ahead"):
    for p in sorted(glob.glob(b + d + "/*.parquet")):
        n = pq.ParquetFile(p).schema_arrow.names
        print(p.split("/")[-1], len(n), "columns;", [c for c in n if not c.startswith(("at.", "over."))][:(60 if d != "swing-trades" else 58)])
        print("   any candidate_line:", "candidate_line" in n)
