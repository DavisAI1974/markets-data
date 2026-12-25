import sys; sys.path.insert(0,'/home/user/wt/b1020')
import numpy as np, pyarrow.parquet as pq, glob, itertools
def so(v):
    v=[x for x in v if x is not None]; return v==sorted(v)
for ymd in ('20231002','20231003','20231017'):
    root=f'/home/user/out/rows/{ymd}'
    def f(n): return sorted(glob.glob(root+f'/**/{n}-{ymd}*.parquet',recursive=True)+glob.glob(root+f'/**/{n}*{ymd}*.parquet',recursive=True))[0]
    t=pq.read_table(f('research-cases-starts-rule-opening'),columns=['rule','start_position_on_tape']).to_pydict()
    b=[]; i=0
    for r,g in itertools.groupby(t['rule']): n=len(list(g)); b.append((r,i,n)); i+=n
    print(ymd,'rule-opening blocks',len(b),b[-4:])
    p=f('peak-lives'); t=pq.read_table(p,columns=['kind','side','begin_position','high_position','known_position','end_position']).to_pydict()
    b=[];i=0
    for r,g in itertools.groupby(zip(t['kind'],t['side'])): n=len(list(g)); b.append((r,i,n)); i+=n
    print(' peak-lives blocks',len(b),b[:6],'sorted by begin',so(t['begin_position']),'high',so(t['high_position']))
    t=pq.read_table(f('research-moves')); print(' research-moves',t.column_names[:14]); d=t.to_pydict(); s=[c for c in t.column_names if 'start_position' in c]; print(s,all((x or 0)<=(y or 0) for x,y in zip(d[s[0]],d[s[0]][1:])))
    t=pq.read_table(f('research-cases-starts-move-second-step'),columns=['move_number','start_position_on_tape','move_kind']).to_pydict(); print(' second-step sorted by move_number',t['move_number']==sorted(t['move_number']),'by position',t['start_position_on_tape']==sorted(t['start_position_on_tape']), t['move_number'][:8])
    t=pq.read_table(f('research-cases-starts-move-first-step'),columns=['move_number']).to_pydict(); print(' first-step numbers consecutive',t['move_number']==list(range(t['move_number'][0],t['move_number'][0]+len(t['move_number']))))
