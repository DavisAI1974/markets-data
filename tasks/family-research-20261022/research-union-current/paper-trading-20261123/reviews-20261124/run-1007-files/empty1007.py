# the program's own functions with a kind that has no start (no row made up): do cells and at-tick go through?
import numpy as np, traceback
from tools.decider import research_ends as E
D=E.load(E.ROWS_ROOT,"20231002",E.T1); codes=E.like_codes(D); k=np.array([],np.int64); d=np.array([],object)
try:
  r={s:E.cell_numbers(D,"rule-CX04",[],m,w,s=="real") for s,(m,w) in E.moved_sets(D,"rule-CX04",k,d,codes).items()}; print("cells: empty kind ok, sets",len(r),"cells in all",sum(len(v[0]) for x in r.values() for v in x.values()))
  t=E.cell_tables("rule-CX04",{s:{day:x for day in E.DAYS} for s,x in r.items()}); print("tables rows",[x.num_rows for x in t],[str(x.schema.field('cell').type) if 'cell' in x.column_names else '' for x in t])
except Exception: traceback.print_exc()
try:
  steps={q:E.last_steps(D.price[q]) for q in ("bid","ask")}; pl={o:E.places_of(D,[]) for o in E.BESIDE}; L=E.at_tick_lines(D,"rule-CL04",[],pl,steps); print("at-tick lines ok",len(L)); E.together_rows("rule-CL04",L)
except Exception: traceback.print_exc()
