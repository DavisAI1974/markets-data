import pandas as pd,numpy as np,pyarrow.parquet as pq
for day in ('20231002','20231003','20231017'):
    t=pq.read_table(f'/home/claude/data/{day}/research-swing-bails-{day}.parquet').to_pandas(types_mapper=pd.ArrowDtype)
    c=pq.read_table(f'/home/claude/data/{day}/research-swing-candidates-{day}.parquet',columns=['row_shares_the_moment','steps_from_the_low']).to_pandas()
    t['shares']=c.row_shares_the_moment.values
    for w in ('up','down'):
        a=t[t.direction==w]; n=a[a.candidate=='a new price']; l=a[a.candidate!='a new price']
        br=n[n.bail1_fired==True]
        dt=(br.bail1_received_ns-br.began_received_ns).astype('int64')
        b=n.bail1_best_steps_before.where(n.bail1_fired==True,n.best_steps_to_the_end).astype('float').fillna(0)
        ks=(1,2,3,5,10,20)
        print(f"== {day} {w}: lines {len(a)} newprice {len(n)} line-over {len(l)} | lows(price,pos) all {a[['low_price','low_position_on_tape']].drop_duplicates().shape[0]} distinct low prices {a.low_price.nunique()} distinct bail1 prints {a.bail1_print_position_on_tape.nunique()} moments {a.began_received_ns.nunique()}")
        print('  newprice: shares moment',int(n.shares.sum()),' broke same ns',int((dt==0).sum()),' <1ms',int((dt<1_000_000).sum()),' <1s',int((dt<10**9).sum()),'of broke',len(br), ' bail1 -1 step', int((br.bail1_steps_from_the_entry==-1).sum()), 'dist',br.bail1_steps_from_the_entry.value_counts().head(4).to_dict())
        print('  newprice reach k before low breaks',{k:int((b>=k).sum()) for k in ks},' reference n/(k+1)',{k:round(len(n)/(k+1)) for k in ks})
        r=l[l.steps_from_the_low>0] if 'steps_from_the_low' in l else l
        print('  line-over: room steps_from_low dist',l.steps_from_the_low.astype(int).clip(upper=10).value_counts().sort_index().to_dict())
        bb=l.bail1_best_steps_before.where(l.bail1_fired==True,l.best_steps_to_the_end).astype('float').fillna(0); room=l.steps_from_the_low.astype(int)+1
        print('  line-over reach',{k:int((bb>=k).sum()) for k in ks},' reference sum room/(room+k)',{k:round(float((room/(room+k)).sum())) for k in ks})
        f=a[a.bail1_fired==True]
        print('  broke',len(f),'went_on>=5:',int((f.went_on_steps_from_the_entry>=5).fillna(False).sum()),'distinct breaks among',f[(f.went_on_steps_from_the_entry>=5).fillna(False)].bail1_print_position_on_tape.nunique(), 'newprice-only went on',int((br.went_on_steps_from_the_entry>=5).fillna(False).sum()),'by candidate',f[(f.went_on_steps_from_the_entry>=5).fillna(False)].candidate.value_counts().to_dict())
        q=a.groupby('bail1_print_position_on_tape').size().sort_values(ascending=False); print('  lines per first break: max',q.head(5).tolist(),' breaks with 1 line',int((q==1).sum()),'of',len(q))
        bs=f.bail1_bid_steps_from_the_entry if w=='up' else f.bail1_ask_steps_from_the_entry
