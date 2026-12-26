# every 'a new price' low, each its own line: how far it went before it broke, by the print and by the quote on the trade's side (from quote.py's walk)
import numpy as np,pyarrow.parquet as pq,pandas as pd,glob,runpy
src=open('/home/claude/work/quote.py').read().split("for d in (")[0]; exec(src)
out=[]
for d in ('20231002','20231003','20231017'):
    R=pd.concat([pq.read_table(f,columns=['action','price','best_bid','best_ask','position_on_tape']).to_pandas() for f in sorted(glob.glob(f'/home/claude/data/{d}/rows-{d}-part*.parquet'))])
    pos=R.position_on_tape.values; st=lambda v: np.where(np.isfinite(v.astype(float)),np.rint(np.nan_to_num(v.astype(float))/1e6),-10**9).astype(np.int64)
    P,Bd,Ak=st(R.price.values),st(R.best_bid.values),st(R.best_ask.values); T=(R.action.values=='T')
    b=pq.read_table(f'/home/claude/data/{d}/research-swing-bails-{d}.parquet').to_pandas()
    n=b.groupby(['direction','bail1_print_position_on_tape']).candidate_line.transform('size')
    for w,s in (('up',1),('down',-1)):
        m=(b.candidate=='a new price')&(b.direction==w); x=b[m]; i=np.searchsorted(pos,x.print_position_on_tape.astype('int64').values)
        e=np.where(x.bail1_fired,np.searchsorted(pos,x.bail1_print_position_on_tape.astype(float).fillna(0).values),len(pos))
        a,c=go(i,e,P*s,Bd if s==1 else np.where(Ak==-10**9,-10**9,-Ak),T)
        out.append(pd.DataFrame(dict(trade_day=d,way=w,candidate_line=x.candidate_line.values,entry_position=x.print_position_on_tape.values,low_price=x.low_price.values,low_broke=x.bail1_fired.values,break_position=x.bail1_print_position_on_tape.values,lines_on_this_break=n[m].values,best_steps_by_print_before_the_break=a,best_steps_by_own_side_quote_before_the_break=np.maximum(c,0))))
pd.concat(out).to_csv('/home/claude/work/every_low.csv',index=False); print(len(pd.concat(out)))
