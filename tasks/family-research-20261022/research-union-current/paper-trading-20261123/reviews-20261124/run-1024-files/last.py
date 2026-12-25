import sys,re,glob; sys.path.insert(0,'/home/user/wt/b1020')
import numpy as np, pyarrow.parquet as pq
from tools.kgraph import signal_packet as sp
src=sp.PlaneSource('/home/user/planes.git')
for day in ('2023-10-02','2023-10-03','2023-10-17'):
    y=day.replace('-',''); c,g,o=sp.plane_catalog(src,day)
    h=[p for p in o if not sp.not_for_the_packet(p)]; n=[p for p in h if re.search(r'-trade-?\d+|-stretch-\d+',p)]
    lay=sp.plane_layer(src,c,'dipole-peaks-facts',g['dipole-peaks-facts']); k=lay.known.copy()
    r=pq.read_table(f'/home/user/out/rows/{y}/{g["dipole-peaks-facts"][0]}',columns=['native_recognized_ns']).column(0).fill_null(-1).to_numpy()
    k2=np.maximum(k,r); rp=lay.rp; last=np.flatnonzero(rp.in_day)[-1]; m,p=int(rp.recv[last]),int(rp.pos[last])
    a=int(lay.placed_mask(m,p).sum()); lay._t=k2; b=int(lay.placed_mask(m,p).sum())
    print(day,'named in the foot',len(h),'of these numbered trades or a stretch',len(n),'| rows whose moment changes',int((k!=k2).sum()),'placed at the last tick',a,'then',b,'| a tuple in time (later of two, empty = no time) would leave placed',int(((r>=0)&lay.eligible).sum()))
    # rank numbering: newest number would be count-1
