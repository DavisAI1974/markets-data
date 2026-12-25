import sys,re,glob,json,collections; sys.path.insert(0,'/home/user/wt/b1020')
import pyarrow.parquet as pq, numpy as np
from tools.kgraph import known_at as ka, signal_packet as sp
src=sp.PlaneSource('/home/user/planes.git')
table=json.load(open('/home/user/out/b1020/KNOWN_AT_TABLE_38_20261129.json'))
for day in ('2023-10-02','2023-10-03','2023-10-17'):
    y=day.replace('-',''); root=f'/home/user/out/rows/{y}'
    c,g,o=sp.plane_catalog(src,day)
    # names the leak check cannot see
    hid=set()
    for p in src.names(c):
        if sp.NUMBERED_PICTURE.search(p): hid.add(p.rpartition('/')[2])
        if p.startswith('afterwards/'): hid.add(p.rpartition('/')[2] if p.endswith(sp.PLANE_RECEIPTS) else sp.plane_key(p))
    print(day,'hidden names',len(hid),'not one word',[h for h in hid if not re.fullmatch(r'[\w.+-]+',h) or h.endswith('.')][:8],
      'mixed layers',[k for k,ps in g.items() if len({p.startswith('afterwards/') for p in ps})>1],
      'afterwards layer keys that a hidden or beside name shares',[k for k in g if g[k][0].startswith('afterwards/') and any(not p.startswith('afterwards/') and sp.plane_key(p)==k for p in src.names(c))])
    besides=[p for p in o if not sp.not_for_the_packet(p)]
    print('  receipts named in foot',len(besides),[p for p in besides if re.search(r'\d{3,}',p.replace(y,''))], 'pngs',[p for p in besides if p.endswith('.png')])
    # count by the table's own text
    T=pq.read_table(glob.glob(root+f'/**/crypto-ng-tick-program-trades-{y}*.parquet',recursive=True)[0]).to_pydict()
    A=pq.read_table(glob.glob(root+f'/**/crypto-ng-tick-tape-trades-{y}*.parquet',recursive=True)[0],columns=['position_on_tape','received_time_ns','starts_program_trade','ends_program_trade']).to_pydict()
    how=dict(zip(T['trade'],T['ended'])); on=dict(zip(T['trade'],T['onset_position_on_tape'])); en=dict(zip(T['trade'],T['end_received_ns'])); enp=dict(zip(T['trade'],T['end_position_on_tape']))
    def tr(v): return re.findall(r'\d+',str(v)) if v not in (None,'',False) else []
    E=collections.Counter(); bad=0; sb=0
    for p,r,s,e in zip(A['position_on_tape'],A['received_time_ns'],A['starts_program_trade'],A['ends_program_trade']):
        for x in tr(e): 
            x=int(x); E[how.get(x)]+=1; bad+= en.get(x)!=r or enp.get(x)!=p
        for x in tr(s): sb+= on.get(int(x))!=p
    print('  ended words',collections.Counter(T['ended']),'marks of an end on a tape trade by how it ended',E,'mark not at the stored end',bad,'starts not at onset',sb)
    f=[c_ for k in g if ka.placing_entry(k) and g[k][0].endswith('.parquet') for c_ in [(k,n) for n in pq.ParquetFile(f'{root}/{g[k][0]}').schema_arrow.names if ka.resolve(k,[n])[n]['kind'] in ka.IN_PACKET]]
    print('  in-packet names of price/fee/program',[(k,n) for k,n in f if re.search(r'maker|taker|_bps|fee|program|_px|slip|cost|pnl|profit|after|next_|what_became|given_back|in_all',n)][:60])
