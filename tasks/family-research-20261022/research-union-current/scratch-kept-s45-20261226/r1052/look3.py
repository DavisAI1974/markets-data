import pandas as pd, numpy as np, pyarrow.parquet as pq
for D,P in (('20231002','/home/user/out/swing-trades/try/20231002'),('20231003','/home/user/out/r1052/20231003'),('20231017','/home/user/out/r1052/20231017')):
    C=[f'{x}_position_on_tape' for x in('b1','bq','b2','b3','x1','x2','x3p','x3q','j1','j2')]
    t=pq.read_table(f'{P}/research-swing-trades-{D}.parquet',columns=C+['no_start','kind','direction','dipole_first_with_position_on_tape','origin_position_on_tape','start_print_position_on_tape','j1_spoke','j2_spoke','lows_it_stands_for']).to_pandas()
    a=t[t.no_start=='']; I=np.inf
    g=lambda c:a[c+'_position_on_tape'].fillna(I)
    w=a.dipole_first_with_position_on_tape.fillna(I)
    b=np.minimum(g('b2').where(g('b2')<w,I),g('b3').where(g('b3')<w,I)); want=b.where(b<I,g('x1'))
    b_=np.minimum(g('b2').where(g('b2')<=w,I),g('b3').where(g('b3')<=w,I)); alt=b_.where(b_<I,g('x1'))
    tie=(g('b3')==w)&(w<I)
    print(D,'alive',len(a),'J2 not what strictly before gives',int((want!=g('j2')).sum()),'J1 not the first of three',int((np.minimum(np.minimum(g('b2'),g('b3')),g('x1'))!=g('j1')).sum()),'at or before would differ',int((alt!=want).sum()),'b3 at the coming over',int(tie.sum()),'their lines',list(a.index[tie]),'their place in the one in ten',[int((t.loc[:i][(t.kind==t.kind[i])&(t.direction==t.direction[i])]).shape[0]%10) for i in a.index[tie]],'origin row is not the start print',int((a.origin_position_on_tape!=a.start_print_position_on_tape).sum()))
