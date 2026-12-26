import sys; sys.path.insert(0,'/home/user/wt/b1020')
import numpy as np
from tools.kgraph import signal_packet as sp
src=sp.PlaneSource('/home/user/planes.git')
for day in ('2023-10-02','2023-10-03','2023-10-17'):
    c,g,_=sp.plane_catalog(src,day); rp=sp.rows_plane(src,c); ex=np.flatnonzero(~rp.in_day)
    print(day,'rows',rp.n,'out of the trade day',len(ex),'at stored rows',ex[:1],ex[-1:],'runs',sp._ranges(~rp.in_day)[:4])
    lay=sp.plane_layer(src,c,'rows',g['rows'])
    if day=='2023-10-02':
        print(' test_a_tick_of_the_signals_own_nanosecond: lay.known[7438]',int(lay.known[7438]),'signal received 1696199400005347961; lay.pos[7438]',int(lay.pos[7438]))
        m=lay.placed_mask(1696199400005347961,7438); print(' m[7438]',bool(m[7438]),'count',int(m.sum()))
        print(' test_a_questions_folder: first id 0 -> stored row',int(lay.stored[0]) if lay.stored is not None else 0)
        for k in ('calc-resting-facts','crypto-ng-tick-lean-60s','research-moves','research-humps','research-trace-first-steps','dipoles-pinned'):
            l=sp.plane_layer(src,c,k,g[k]); print(' ',k,'renumbered',l.stored is not None)
