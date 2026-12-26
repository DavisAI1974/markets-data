import sys, re, pyarrow.parquet as pq
f = pq.ParquetFile(sys.argv[1])
names = f.schema_arrow.names
rest = [n for n in names if not re.match(r"x\d\d_", n)]
print(len(names), "columns;", len(rest), "not outside figures")
print(", ".join(rest[80:]))
for p in sys.argv[2:]:
    g = pq.ParquetFile(p)
    print(p.split("/")[-1], g.metadata.num_rows, g.schema_arrow.names)
