import sys,datetime as dt; sys.dont_write_bytecode=True
sys.path[:0]=['/home/user/wt/b1015']
from root import tape
import pyarrow.parquet as pq, numpy as np
for d in (2,3,17):
    day=dt.date(2023,10,d); F=f'/home/user/out/rows/{day:%Y%m%d}'
    g=np.fromiter((p for p,_ in tape.rows_for_calculations(F,day,[])),dtype=np.int64)
    n=0;first=None;last=None;labels={}
    inside=[]
    gs=set(g.tolist())
    for f in tape.stored_row_files(F,day):
        t=pq.read_table(f,columns=['position_on_tape','row_label','received_time_ns'])
        for p,l,r in zip(*[t.column(c).to_pylist() for c in t.column_names]):
            n+=1; first=p if first is None else first; last=p
            if p not in gs:
                labels[l]=labels.get(l,0)+1
                if g[0]<p<g[-1]: inside.append((p,l,r))
    print(day,'stored rows',n,'places',first,last,'gate rows',len(g),'first/last gate place',g[0],g[-1],'not the gate\'s by label',labels,'between two of the gate\'s:',len(inside),inside[:5])
