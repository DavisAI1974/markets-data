import pyarrow.parquet as pq,pyarrow as pa,glob,re,pyarrow.compute as pc
for y in ('20231002','20231003','20231017'):
    fs=sorted(glob.glob(f'/home/user/out/rows/{y}/rows-*.parquet')); s=pq.ParquetFile(fs[0]).schema_arrow
    txt=[x.name for x in s if pa.types.is_string(x.type) or pa.types.is_large_string(x.type) or pa.types.is_dictionary(x.type)]
    o={}
    for f in fs:
        for c in txt:
            for v in pc.unique(pq.read_table(f,columns=[c]).column(0).cast(pa.string())).to_pylist():
                if v and re.match(r'20\d\d-\d\d-\d\d$',v): o.setdefault(c,set()).add(v)
    kf=[x.name for x in s if 'known_from' in x.name]
    print(y,{k:sorted(v) for k,v in o.items()},'known_from columns',kf)
    for f in fs[-1:]:
        run=pq.read_table(f,columns=[c for c in s.names if c.endswith('run_utc')]); print({c:run.column(c)[-1].as_py() for c in run.column_names})
