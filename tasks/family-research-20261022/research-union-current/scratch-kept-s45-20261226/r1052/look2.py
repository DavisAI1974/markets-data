import sys, numpy as np, pandas as pd, pyarrow.parquet as pq
for D,P in (('20231002','/home/user/out/swing-trades/try/20231002'),('20231003','/home/user/out/r1052/20231003'),('20231017','/home/user/out/r1052/20231017')):
    R=f'/home/user/out/rows/{D}'
    t=pq.read_table(f'{P}/research-swing-trades-{D}.parquet').to_pandas(); a=t[t.no_start=='']
    print('\nDAY',D)
    # events that move the guard inside the start's own event
    tr=pq.read_table(f'{R}/crypto-ng-tick/crypto-ng-tick-tape-trades-{D}.parquet',columns=['position_on_tape','price']).to_pandas()
    pos=tr.position_on_tape.values; q=np.round(tr.price.values*1000).astype(int)
    mv=0; more=0; dips=0
    for p,o,lev,d in zip(a.start_print_number.values,a.origin_position_on_tape.values,a.bail_level_price.values,a.direction.values):
        e=np.searchsorted(pos,o,'right')
        if e>p+1:
            more+=1; sd=1 if d=='up' else -1; v=sd*q[p:e]; h=v[0]; dip=None; g=sd*round(lev*1000)
            for x in v[1:]:
                if x>h:
                    if dip is not None and dip>g: mv+=1; break
                    h=x; dip=None
                elif x<h: dip=x if dip is None else min(dip,x)
            if dip is not None: dips+=1
    print('starts with more prints in their own event',more,'of them guard moved there',mv,'a dip standing at the origin',dips)
    for d in('up','down'):
        for k in a.kind.unique():
            m=a[(a.direction==d)&(a.kind==k)]; nl=m.bq.str.startswith('no life')
            f=lambda x:tuple(int((x==w).sum()) for w in('above','unchanged','below'))
            vc=m.x1_position_on_tape.value_counts()
            print(d,k,'| J1 above/same/below no life',f(m[nl].j1_result),'with life',f(m[~nl].j1_result),'| X1 no life',f(m[nl].x1_result),'with life',f(m[~nl].x1_result),'| starts on one X1 close, most',int(vc.max()),'| X1 other quote above/below',int((m.x1_other_quote_steps_from_the_origin>0).sum()),int((m.x1_other_quote_steps_from_the_origin<0).sum()),'| level words',dict(m.low_level_at_the_event_end.value_counts()) if k=='at the low' else '', '| X1 closes inside an event (tick not its end)',int((m.x1_position_on_tape!=m.x1_event_end_position_on_tape).sum()))
    s3=pq.read_table(f'{R}/afterwards/swing-candidates/research-swing-candidates-{D}.parquet',columns=['print_position_on_tape','direction','line20_stands','line60_stands']).to_pandas()
    r=pq.read_table(f'{R}/afterwards/swing-rides/research-swing-rides-{D}.parquet',columns=['direction','swing','print_position_on_tape','step_3_direction','new_high_of_the_ride','steps_below_the_high_so_far','steps_up_so_far','the_peak','after_the_peak','print_is']).to_pandas()
    j=r.merge(s3,left_on=['print_position_on_tape','step_3_direction'],right_on=['print_position_on_tape','direction'],suffixes=('','_3'),how='left')
    own=j.step_3_direction==j.direction
    A={'on this side':1,'on the other side':-1,'at zero or empty':0}
    l20=j.line20_stands.map(A)*np.where(own,1,-1); l60=j.line60_stands.map(A)*np.where(own,1,-1)
    dn,up=j.steps_below_the_high_so_far,j.steps_up_so_far
    H={'H1':j.new_high_of_the_ride&(l20==-1)&(l60==-1),'H2':(dn>0)&(l20==1)&(dn<=up),'X2':(dn>0)&(l20==-1)&(l60==-1)&(dn>up)}
    for d in('up','down'):
        for n,h in H.items():
            x=j[h&(j.direction==d)]; pc=x.swing.value_counts()
            print(' ',d,n,'lines',len(x),'distinct prints',x.print_position_on_tape.nunique(),'swings',x.swing.nunique(),'most swings on one print',int(x.print_position_on_tape.value_counts().max()),'lines of the ten longest swings',int(pc.head(10).sum()), '| the peak itself among them',int(x.the_peak.sum()))
