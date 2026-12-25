import sys; sys.path.insert(0,'/home/user/wt/b1010')
from tools.kgraph import signal_packet as sp
src=sp.PlaneSource('/home/user/planes.git')
def size(paths):
    by={}
    for p in paths: d,_,f=p.rpartition('/'); by.setdefault(d,[]).append(f)
    return len(", ".join((d+'/' if d else '')+'{'+', '.join(f)+'}' for d,f in by.items()))
for day in ('2023-10-02','2023-10-03','2023-10-17'):
    c,g,o=sp.plane_catalog(src,day)
    print(day,'all receipt paths as the foot folds them',size(o),'without afterwards/',size([p for p in o if not p.startswith('afterwards/')]),'exhaustion-shapes alone',size([p for p in o if 'exhaustion-shapes/' in p]),'renders/ alone',size([p for p in o if p.startswith('renders/')]))
    aw=[k for k,p in g.items() if all(x.startswith('afterwards/') for x in p)]; print('  layer names under afterwards/',len(aw),'chars',sum(len(k)+2 for k in aw))
