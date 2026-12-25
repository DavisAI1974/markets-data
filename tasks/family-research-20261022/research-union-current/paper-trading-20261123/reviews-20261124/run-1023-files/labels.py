import pyarrow.parquet as pq,glob,collections,sys
sys.path.insert(0,'/home/user/wt/b1014'); sys.dont_write_bytecode=True
from root.calendar import eastern_text
for d in ('20231002','20231003','20231017'):
    c=collections.Counter(); hi=0; hp=0; s=collections.Counter()
    for f in sorted(glob.glob(f'/home/user/out/rows/{d}/rows-{d}-part*.parquet')):
        t=pq.read_table(f,columns=['row_label','trade_day','exchange_time_ns','position_on_tape','action','side','raw_file'])
        L=t.to_pydict()
        c.update(zip(L['row_label'],L['trade_day'],L['raw_file'])); hi=max(hi,max(L['exchange_time_ns'])); hp=max(hp,max(L['position_on_tape']))
        s.update((a,b) for a,b,k in zip(L['action'],L['side'],L['row_label']) if a=='T' and k=='trade day')
    print(d,dict(c),eastern_text(hi),hp,dict(s))
