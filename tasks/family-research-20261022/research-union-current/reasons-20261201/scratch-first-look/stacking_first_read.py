"""A FIRST READ of the stacking of the START and DIRECTION pieces (the main session's, 2026-12-02; NOT a kept program; PROVISIONAL AND GROSS). For each job and kind of move, from the
merge's own files: (1) the exceptions and the exceptions no reading moves; (2) the second pieces (a base with a reading) that lean the same way on all six pairs of trade days with the
REAL results, beside the same count with each of the three SLID results (the guard: a count no larger than a slide's is what chance gives), whole and by base. Nothing is cut; the
merge's tables are the record. Usage: python3 stacking_first_read.py <the stacking's afterwards/stack folder>"""
import sys, pandas as pd
F = sys.argv[1]
cols = ['comparison', 'base', 'reading', 'leans_the_same_way_on_all_pairs', 'note'] + [f'slide{k}_leans_the_same_way_on_all_pairs' for k in (1, 2, 3)]
for job in ['start', 'direction']:
    for kind in ['trade_leg', 'run_of_the_best_bid', 'run_of_the_best_ask']:
        e = pd.read_csv(f'{F}/stack-exceptions-all-{kind}-{job}.csv', usecols=['trade_day', 'how_many_readings_move_it'])
        by = e.groupby('trade_day')['how_many_readings_move_it'].agg(exceptions='size', moved_by_no_reading=lambda s: int((s == 0).sum()))
        t = pd.read_csv(f'{F}/stack-readings-six-pairs-{kind}-{job}.csv', usecols=cols, low_memory=False)
        tr = lambda c: t[c].astype(str).str.lower().isin(['true', '1', 'yes'])
        t['real'] = tr('leans_the_same_way_on_all_pairs')
        for k in (1, 2, 3): t[f'slide{k}'] = tr(f'slide{k}_leans_the_same_way_on_all_pairs')
        print(f"\n=== {job} | {kind.replace('_', ' ')}")
        print('exceptions | moved by no reading, each trade day: ' + ' ; '.join(f"{d}: {int(r.exceptions)} | {int(r.moved_by_no_reading)}" for d, r in by.iterrows()))
        print(f"base-and-reading lines: {len(t)}; leaning the same way on all six pairs: real {int(t['real'].sum())}; slid {int(t['slide1'].sum())}, {int(t['slide2'].sum())}, {int(t['slide3'].sum())}")
        print(t.groupby('base')[['real', 'slide1', 'slide2', 'slide3']].sum().to_string())
