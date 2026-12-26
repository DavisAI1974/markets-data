"""Column names only (no contents) of the placed tables the fitting reads, trade day 2023-10-02."""
import pyarrow.parquet as pq, pathlib
a = pathlib.Path("/home/user/out/rows/20231002/afterwards")
for rel in ("swing-lows/research-swing-lows-candidates-20231002.parquet", "swing-turns/research-line-humps-and-price-20231002.parquet",
            "swing-candidates/research-swing-candidates-20231002.parquet", "swing-lows/research-swing-lows-20231002.parquet"):
    f = pq.ParquetFile(a / rel)
    print(rel, f.metadata.num_rows, "lines")
    print("  ", ", ".join(f.schema_arrow.names))
