"""The recount of root/checks.py on a real head slice of trade day 2023-10-17's stored rows (no raw tape): once as it stands and once with one named thing changed each time."""
import sys, itertools, pathlib, tempfile, datetime as dt
sys.path.insert(0,'/home/user/wt/b1014'); sys.dont_write_bytecode=True
import pyarrow as pa, pyarrow.parquet as pq, pyarrow.compute as pc
from root import checks, tape, store, part2
from root.calcs import trade_counts as C, flow_peak as F
DAY=dt.date(2023,10,17); S=pathlib.Path('/home/user/out/rows/20231017'); N=60000
g=list(itertools.islice(tape.rows_for_calculations(S,DAY,['received_time_ns','action','side']),N))
k=C.TradeCounts(); full={p:k.tick(p,r,a.encode(),s.encode()) for p,(r,a,s) in g}
# a module that would leak: the counts of the LAST tick of each nanosecond given to all its ticks
leak={}; last={}
for p,(r,a,s) in g: last[r]=full[p]
leak={p:last[r] for p,(r,a,s) in g}
end=g[-1][0]
def head(n,cols=None):
    t=pq.read_table(S/f'{n}-20231017-part000.parquet',columns=cols); return t.filter(pc.less_equal(t['position_on_tape'],end))
rows=head('rows',['position_on_tape','received_time_ns','action','side','row_label','trade_day']); flow=head('calc-flow_peak')
pos=rows['position_on_tape'].to_pylist(); lab=rows['row_label'].to_pylist()
sch=store.schema(['position_on_tape']+C.NAMES,set(),set(),set())
def calc(v): 
    e=(None,)*3; return [pos]+[list(c) for c in zip(*(v.get(p,e) for p in pos))]
def go(name,v=full,edit=None,fl=flow,noflow=False):
    with tempfile.TemporaryDirectory(dir='/home/user/out/r1023') as d:
        d=pathlib.Path(d); c=calc(v)
        if edit: edit(c)
        pq.write_table(rows,d/'r.parquet'); pq.write_table(pa.Table.from_arrays([pa.array(x,type=t) for x,t in zip(c,sch.types)],schema=sch),d/'c.parquet')
        if not noflow: pq.write_table(fl,d/'calc-flow_peak-20231017-part000.parquet')
        try: r=checks.trade_counts([d/'r.parquet'],[d/'c.parquet'],DAY,{},d); print(name,'| PASSED', {x:r[x] for x in ('rows_compared','trade_day_rows','rows_of_no_trade_day_all_empty')})
        except Exception as e: print(name,'|',type(e).__name__,e)
go('as it stands')
print('ticks differing in the leaking form',sum(leak[p]!=full[p] for p in full)); go('leaking form',leak)
i=next(j for j,p in enumerate(pos) if p in full and full[p][0]>1)
def sized(col,j,val):
    x=flow[col].to_pylist(); x[j]=val; n=flow.schema.get_field_index(col); return flow.set_column(n,flow.schema.field(n),pa.array(x,flow.schema.field(n).type))
go('a stored size 1 where the count is above 1',fl=sized('flow_bought_20s',i,1))
z=next((j for j,l in enumerate(lab) if l!='trade day'),None); print('first row of no trade day',z)
if z is not None: go('a 0 on a row of no trade day',edit=lambda c:c[1].__setitem__(z,0))
q=next(j for j,p in enumerate(pos) if p in full and full[p][2]>0)
go('no-side count one less',edit=lambda c:c[3].__setitem__(q,c[3][q]-1))
go('an empty cell on a trade-day row',edit=lambda c:c[2].__setitem__(q,None))
go('no flow file',noflow=True)
F0=F.FLOW_SPAN_NS; 
F.FLOW_SPAN_NS=F0-10**9; go('the span 19 s in the recount, the counts made at 20 s'); 
k=C.TradeCounts(); v={p:k.tick(p,r,a.encode(),s.encode()) for p,(r,a,s) in g}; go('span 19 s in both module and recount, stored sizes at 20 s',v); F.FLOW_SPAN_NS=F0
