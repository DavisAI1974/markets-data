import sys, numpy as np, pandas as pd, pyarrow.parquet as pq
for D,P in (('20231002','/home/user/out/swing-trades/try/20231002'),('20231003','/home/user/out/r1052/20231003'),('20231017','/home/user/out/r1052/20231017')):
    R=f'/home/user/out/rows/{D}'
    t=pq.read_table(f'{P}/research-swing-trades-{D}.parquet').to_pandas(); a=t[t.no_start=='']
    print('\nDAY',D)
    s3=pq.read_table(f'{R}/afterwards/swing-candidates/research-swing-candidates-{D}.parquet',columns=['candidate','print_position_on_tape','direction','line20_stands','line60_stands']).to_pandas(); s3=s3[s3.candidate=='a new price']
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
            print(' ',d,n,'lines',len(x),'distinct prints',x.print_position_on_tape.nunique(),'swings',x.swing.nunique(),'most swings on one print',int(x.print_position_on_tape.value_counts().max()),'lines of the ten longest swings',int(pc.head(10).sum()), '| shares, came first:',int((~x.the_peak&~x.after_the_peak).sum()),'distinct prints that came',x[~x.the_peak&~x.after_the_peak].print_position_on_tape.nunique(),'distinct prints that did not',x[x.the_peak|x.after_the_peak].print_position_on_tape.nunique())
