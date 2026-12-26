import numpy as np,pyarrow.parquet as pq,pandas as pd,glob
L=pd.read_csv('/home/claude/work/every_low.csv'); out=[]; keep=[]
for d in (20231002,20231003,20231017):
    R=pd.concat([pq.read_table(f,columns=['best_bid','best_ask','position_on_tape','exchange_event']).to_pandas() for f in sorted(glob.glob(f'/home/claude/data/{d}/rows-{d}-part*.parquet'))])
    ev=R.exchange_event.values; rp=R.position_on_tape.values; ends=np.r_[ev[1:]!=ev[:-1],True]; idx=np.flatnonzero(ends)
    for w in ('up','down'):
        q=L[(L.trade_day==d)&(L.way==w)].copy(); i=np.searchsorted(rp,q.entry_position.values); e=idx[np.searchsorted(idx,i)]
        side=(R.best_bid if w=='up' else R.best_ask).values[e]/1e6; low=np.rint(q.low_price.values*1000); st=(side>=low-.01) if w=='up' else (side<=low+.01)
        inside=(q.break_position.values<=rp[e]); q['low_standing_at_the_end_of_its_own_event']=np.where(inside,'broke inside the event',np.where(st,'still standing','level gone')); keep.append(q)
        for g,x in q.groupby('low_standing_at_the_end_of_its_own_event'):
            b=x.best_steps_by_print_before_the_break; k=x.best_steps_by_own_side_quote_before_the_break; n=len(x)
            out.append(dict(day=d,way=w,group=g,lows=n,**{f'print{m}':int((b>=m).sum()) for m in (1,2,5,10,20)},**{f'per100_{m}':round(100*(b>=m).mean(),1) for m in (1,5,10)},never_moved=int((b==0).sum()),after1_to5=round(100*(b>=5).sum()/max(1,(b>=1).sum()),1),after2_to10=round(100*(b>=10).sum()/max(1,(b>=2).sum()),1)))
pd.concat(keep).to_csv('/home/claude/work/every_low.csv',index=False); o=pd.DataFrame(out); o.to_csv('/home/claude/work/standing.csv',index=False); print(o.sort_values('group',kind='stable').to_string(index=False)); print(o.lows.sum())
