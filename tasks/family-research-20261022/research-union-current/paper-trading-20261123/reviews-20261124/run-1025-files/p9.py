import sys; sys.dont_write_bytecode=True
import glob,re,datetime as dt,pyarrow.parquet as pq
sys.path[:0]=['/home/user/wt/b1015']
from root import tape
F=int(sys.argv[1])
pos=[p for p,(r,) in tape.rows_for_calculations('/home/user/out/rows/20231002',dt.date(2023,10,2),['received_time_ns']) if F<=r<F+1800*10**9]
print('from',F,'ticks in the half hour',len(pos),pos[0],pos[-1])
for name,ps in(('first 50',pos[:50]),('first 60',pos[:60]),('half hour',pos)):
    c={}
    for f in sorted(glob.glob('/home/user/out/rows/20231002/afterwards/rules-say/calc-rules_say-20231002-part*.parquet')):
        n=[x for x in pq.read_schema(f).names if x.startswith('CX') and x.endswith(('__fires','__closes'))]
        t=pq.read_table(f,columns=['position_on_tape']+n,filters=[('position_on_tape','>=',ps[0]),('position_on_tape','<=',ps[-1])]).to_pylist()
        for row in t:
            for x in n:
                if row[x] not in(None,False,'none'): c.setdefault(x,[]).append((row['position_on_tape'],row[x]))
    print(name,{k:(len(v),v[:2]) for k,v in c.items()})
