import numpy as np, pyarrow.parquet as pq, pyarrow.compute as pc, glob, sys
R='/home/user/out/rows'
def col(files,c):
    a=[pq.read_table(f,columns=[c]).column(0) for f in files]
    import pyarrow as pa
    return pa.chunked_array([x for y in a for x in y.chunks])
def num(x,f=-1): 
    return pc.fill_null(x,f).to_numpy()
for d in ('20231002','20231003','20231017'):
    F=sorted(glob.glob(f'{R}/{d}/afterwards/rules-say/calc-rules_say-{d}-part*.parquet'))
    rf=sorted(glob.glob(f'{R}/{d}/rows-{d}-part*.parquet'))
    q=sorted(glob.glob(f'{R}/{d}/calc-quote_runs-{d}-part*.parquet')); rc=sorted(glob.glob(f'{R}/{d}/calc-research_columns-{d}-part*.parquet')); lp=sorted(glob.glob(f'{R}/{d}/calc-leg_peaks-{d}-part*.parquet'))
    pos=num(col(F,'position_on_tape')); rp=num(col(rf,'position_on_tape'))
    i=np.searchsorted(rp,pos); assert (rp[i]==pos).all() and (np.diff(pos)==1).all()
    g=lambda c:col(rf,c)
    rec=num(g('received_time_ns'))[i]; last=(num(g('flags'))[i]&128)>0
    eee=col(rf,'ends_exchange_event'); eee=np.array(eee.to_pylist())[i]
    act=np.array(g('action').to_pylist(),object)[i]; side=np.array(g('side').to_pylist(),object)[i]
    bid=num(g('best_bid'))[i]; ask=num(g('best_ask'))[i]
    setl=np.array(g('in_settlement_window').to_pylist())[i]
    ev=np.array(g('exchange_event').to_pylist())[i]
    T=act=='T'; sided=T&((side=='B')|(side=='A'))
    print('==',d,'rows',len(pos),'received equal',(num(col(F,'received_time_ns'))==rec).all(),'F_LAST==ends_exchange_event',(last==(eee.astype(str)=='True')|(eee==1)).sum() if False else [str(x) for x in np.unique(eee.astype(str))], 'agree',int((last==np.isin(eee.astype(str),['True','1','yes','Yes'])).sum()))
    chb=np.r_[False,bid[1:]!=bid[:-1]]; cha=np.r_[False,ask[1:]!=ask[:-1]]; ch=chb|cha
    S={}
    names=pq.read_schema(F[0]).names
    for n in names[2:]:
        x=col(F,n)
        S[n]=np.array(x.to_pylist(),object)!='none' if not n.endswith('closes') and not n.startswith('fact') else num(x,False).astype(bool)
    rules=sorted({n.split('__')[0] for n in names if n[0]=='C'})
    # last event row index
    for r in rules:
        f=S[r+'__fires'];a=S[r+'__armed'];c=S[r+'__closes']
        s=f'{r} fires {f.sum()} '
        if r<'CL16': 
            s+=f'fire not on event last row {int((f&~last).sum())} fire in settlement {int((f&setl).sum())} '
            # every fire preceded by an armed row in the same event at or before it
            evs=np.unique(ev,return_inverse=True)[1]; 
            firsta=np.full(evs.max()+1,1<<60); np.minimum.at(firsta,evs[a],np.flatnonzero(a)); k=np.flatnonzero(f)
            s+=f'fire with no armed row at/before it in its event {int((firsta[evs[k]]>k).sum())} fires written after their armed row {int((firsta[evs[k]]<k).sum())}'
        elif r<'CX': s+=f'fire not on unsided print {int((f&~(T&~sided)).sum())} fires!=armed {int((f!=a).sum())}'
        else: s+=f'fire not on a print {int((f&~T).sum())} fire where not armed {int((f&~a).sum())}'
        s+=f' | closes {int(c.sum())} close before any fire {int((np.cumsum(f)-0<1)[c].sum())}'
        print(s)
    ex=col(rc,'exhaustion_20s'); dp=col(rc,'dipole_60s'); cp=num(col(rc,'position_on_tape')); j=np.searchsorted(cp,pos); assert (cp[j]==pos).all()
    ex=np.nan_to_num(num(ex,0.).astype(float))[j]; dp=np.nan_to_num(num(dp,0.).astype(float))[j]
    qp=num(col(q,'position_on_tape')); j=np.searchsorted(qp,pos); assert (qp[j]==pos).all()
    mv={s:num(col(q,s+'_run_moves'),0)[j] for s in('bid','ask')}; dr={s:np.array(col(q,s+'_run_direction').to_pylist(),object)[j] for s in('bid','ask')}
    sg=lambda s:np.where(dr[s]=='up',1,-1)
    f=S['fact__second_step_of_a_quote_run_against_the_dipole']
    pred=(chb&(mv['bid']==2)&(np.sign(dp)==-sg('bid')))|(cha&(mv['ask']==2)&(np.sign(dp)==-sg('ask')))
    print('second_step_against_dipole: stored',f.sum(),'rebuilt from the row of the same tick',pred.sum(),'differ',int((f!=pred).sum()))
    f=S['fact__hump_began_on_a_trade_on_the_prior_dipole_side']
    exb=np.r_[0,ex[:-1]]; dpb=np.r_[0,dp[:-1]]
    print('hump_began: stored',f.sum(),'not on sided print',int((f&~sided).sum()),'exhaustion at the row on neither side',int((f&(ex==0)).sum()))
    qf=[n for n in names if n.startswith('fact__') and ('step_of' in n or 'steps' in n or 'stepped' in n or 'return_after' in n or 'quote_step_confirms' in n)]
    for n in qf: print(n[6:60],S[n].sum(),'on a row with no quote change',int((S[n]&~ch).sum()))
    n='fact__one_aggressor_side_filled_multiple_levels_in_the_exchange_event'; print(n[6:50],S[n].sum(),'not on event last',int((S[n]&~last).sum()))
    n='fact__first_print_step_with_quote_change_and_same_side_exhaustion'; print(n[6:50],S[n].sum(),'not on print',int((S[n]&~T).sum()))
    for n in ('fact__first_unsided_print_at_the_quote_since_its_last_step','fact__unsided_print_showed_a_quote_step_of_a_new_run'): print(n[6:50],S[n].sum(),'not on unsided print',int((S[n]&~(T&~sided)).sum()))
    n='fact__reload_of_a_resting_order_same_size_or_larger'; print(n[6:50],S[n].sum(),'not on a modify',int((S[n]&(act!='M')).sum()))
    n='fact__first_opposing_print_at_the_latest_step_of_a_run'; print(n[6:50],S[n].sum(),'not on sided print',int((S[n]&~sided).sum()))
    # CX entries rebuilt from row p (previous print) and q (this print)
    px=num(g('price'))[i]; k=np.flatnonzero(T); p,qq=k[:-1],k[1:]
    ok=~(setl[qq]|setl[p]) 
    B=side[qq]=='B';A=side[qq]=='A'; X,D=ex,dp
    C={'CX01':(D[p]>0)&(X[p]>0)&(D[qq]>0)&(X[qq]>0)&(px[qq]>px[p])&(bid[qq]>bid[p])&(ev[qq]!=ev[p]),
       'CX07':(px[p]==ask[p])&B&(px[qq]==ask[qq])&(ask[qq]>ask[p])&(bid[qq]==bid[p]),
       'CX08':(px[p]==bid[p])&A&(px[qq]==bid[qq])&(bid[qq]<bid[p])&(ask[qq]==ask[p]),
       'CX10':(px[p]==bid[p])&(X[p]<0)&(bid[qq]==bid[p])&(px[qq]>px[p])&(ask[qq]>ask[p])}
    for r,c in C.items():
        a=S[r+'__armed'][qq]; dif=(a!=c)
        print(r,'armed stored',a.sum(),'rebuilt from this print and the one before',int(c.sum()),'differ outside settlement',int((dif&ok).sum()),'differ in/next to it',int((dif&~ok).sum()))
