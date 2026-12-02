"""A FIRST READ of the START laying (the main session's, 2026-12-02; NOT a kept program; PROVISIONAL AND GROSS; no slid results laid, so a lean named here is a lead):
for each kind of move and direction, from research-layers-start-laid.parquet (state 'all', the second step against over at the first step), the readings whose value leans the
same way on all three research trade days, with 300 or more moves holding the value on each trade day, written with each trade day's own counts. Nothing is cut from the table it
reads; this printout shows the first 12 readings of each group in the order of the smallest lean of the three trade days, largest first, so the reader sees where to look; the
whole table is the laid table itself. Usage: python3 start_laid_first_look.py <the laying's afterwards folder>"""
import sys, numpy as np, pandas as pd, pyarrow.compute as pc, pyarrow.dataset as ds
D = ['20231002', '20231003', '20231017']
t = ds.dataset(sys.argv[1] + '/research-layers-start-laid.parquet').to_table(filter=(pc.field('state_kind') == 'all')).to_pandas()
t = t[t['comparison'] == 'took a second step against over at its first step'].copy()
codes = t[[f'code_{x}' for x in D]].to_numpy()
t = t[(codes[:, 0] == codes[:, 1]) & (codes[:, 1] == codes[:, 2]) & np.isin(codes[:, 0], [1, -1])].copy()
for d in D:
    w, o = t[f'n_went_on_{d}'], t[f'n_over_{d}']
    t[f'n_{d}'] = w + o
    t[f'base_on_{d}'], t[f'base_over_{d}'] = t[f'trades_went_on_{d}'], t[f'trades_over_{d}']
    t[f'lean_{d}'] = w / (w + o) - t[f'trades_went_on_{d}'] / (t[f'trades_went_on_{d}'] + t[f'trades_over_{d}'])
t['fewest'] = t[[f'n_{d}' for d in D]].min(axis=1)
t['smallest_lean'] = t[[f'lean_{d}' for d in D]].abs().min(axis=1)
for (k, dr), g in t.groupby(['move_kind', 'move_direction']):
    g = g[g['fewest'] >= 300].sort_values('smallest_lean', ascending=False)
    b = g.iloc[0]
    print(f"\n=== {k} | {dr} | all moves, went on / over: " + ' | '.join(f"{int(b[f'base_on_{d}'])} / {int(b[f'base_over_{d}'])}" for d in D) + f" | readings' values leaning the same way on all three trade days with 300+ moves a day: {len(g)}")
    seen = set()
    for _, r in g.iterrows():
        if r['reading'] in seen: continue
        seen.add(r['reading'])
        print(f"  {r['reading']} = {r['value']} | went on / over: " + ' | '.join(f"{int(r[f'n_went_on_{d}'])} / {int(r[f'n_over_{d}'])}" for d in D))
        if len(seen) >= 12: break
