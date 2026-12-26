import sys, pyarrow.parquet as pq
for p in sys.argv[1:]:
    f = pq.ParquetFile(p)
    names = f.schema_arrow.names
    print(p.split("/")[-1], "rows", f.metadata.num_rows, "columns", len(names))
    print("  ", ", ".join(names[:90]), "..." if len(names) > 90 else "")
