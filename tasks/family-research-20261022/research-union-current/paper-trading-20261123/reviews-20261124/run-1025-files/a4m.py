import sys; sys.dont_write_bytecode=True
import glob,collections,json,time
W='/home/user/wt/b1015'; sys.path.insert(0,W)
import numpy as np, pyarrow.parquet as pq
from tools.decider import row_deciders as rd, feed_rows as fr, closing_options as co, closing_pieces as cp
print(rd.__file__)
D='/home/user/out/rows/20231002/'; day='20231002'
def cat(glb,cols):
    out=[[] for _ in cols]
    for f in sorted(glob.glob(D+glb)):
        t=pq.read_table(f,columns=cols)
        for i,c in enumerate(cols): out[i]+=t.column(c).to_pylist()
    return out
import datetime as dt
from root import tape
rows=list(tape.rows_for_calculations(D,dt.date(2023,10,2),['received_time_ns','ends_exchange_event','best_bid','best_ask']))
pos=[p for p,_ in rows]; rec=[v[0] for _,v in rows]; endf=[v[1] for _,v in rows]; bid=[v[2] for _,v in rows]; ask=[v[3] for _,v in rows]; del rows
lp,ex,dp=cat('calc-research_columns-20231002-part*.parquet',['position_on_tape','exhaustion_20s','dipole_60s'])
line={p:(e,d) for p,e,d in zip(lp,ex,dp)}; del lp,ex,dp
m,pp,fl=cat('crypto-ng-tick/crypto-ng-tick-line-20s-20231002.parquet',['moment_received_ns','position_on_tape','flow'])
reads=sorted([((a,-1 if b is None else b),dict(moment_received_ns=a,position_on_tape=b,flow=f)) for a,b,f in zip(m,pp,fl)],key=lambda x:x[0])
idx={p:i for i,p in enumerate(pos)}; recv=np.array(rec)
humps={h['hump']:h for h in pq.read_table(D+'research-threads/research-humps-20231002.parquet',columns=['hump','ended_on','ended_received_ns']).to_pylist()}
placed={h['hump']:h['ended_place_on_the_tape'] for h in pq.read_table('/home/user/out/start/T1/afterwards/research-humps-on-the-tape-20231002.parquet',columns=['hump','ended_place_on_the_tape']).to_pylist()}
print('ticks',len(pos),'reads',len(reads))
def go(kind):
    f=D+f'afterwards/ends-20261225/starts/ends-starts-{kind}-{day}.parquet'
    T=pq.read_table(f).to_pylist()
    if kind=='rule-CL14' or kind==kinds[0]: print([k for k in T[0] if 'hump' in k or 'hold' in k or 'exit_state' in k])
    pk=next(k for k in T[0] if k in('start_position_on_tape','position_on_tape','start_tick_position_on_tape'))
    by=collections.defaultdict(list)
    for n,s in enumerate(T): by[s[pk]].append((n,s))
    d=rd.Driver.__new__(rd.Driver); d._start_state(); d.rows=[]; d.to_ns=10**30; d.session=None; d._catalogue={}
    d.tick=d.prev_tick=d.prev_before=None
    d.start_readings=lambda *a,**k: d.__dict__.__setitem__('_start',(0,None))      # the entry readings are not what is counted here
    r=0; live={}; got={}
    for i,p in enumerate(pos):
        facts=[]
        while r<len(reads) and reads[r][0]<=(rec[i],p): facts.append((rd.LINE_READS,reads[r][1])); r+=1
        e,q=line[p]
        t=fr.Tick(p,rec[i],None,True,dict(ends_exchange_event=endf[i],best_bid=bid[i],best_ask=ask[i]),{rd.RESEARCH:[dict(exhaustion_20s=e,dipole_60s=q)]},facts)
        d.advance(t)
        for tid in list(live):
            rec_=live[tid]
            st=d.hold_state(dict(rule='K',trade_id=tid,side=rec_['side']))
            for nm,fn in PIECES.items():
                if nm in rec_['need']:
                    s,why,_=fn(st)
                    if nm=='exit' and s=='close' and 'not_taken' in co.mark_before_the_origin([dict(name=co.EXIT_STATE,says=s)],st)[0]: MARKED.add((kind,tid)); s='stay'
                    if nm=='hump' and 'no hump under way' in why: rec_['need'].discard(nm); got[tid,nm]=('nohump',i)
                    elif s=='close': rec_['need'].discard(nm); got[tid,nm]=('close',i)
            if not rec_['need']: del live[tid]
        for n,s in by.get(p,()):
            up=s['direction']=='up'
            row=dict(kind='signal',sequence=n,rule='K',side='buy' if up else 'sell',trade_id=str(n),action='open',received=rec[i])
            d.on_event(row); live[str(n)]=dict(side='long' if up else 'short',need=set(PIECES))
    C={k:collections.Counter() for k in PIECES}; ex_=collections.defaultdict(list)
    for n,s in enumerate(T):
        for nm,col in (('hump','hump_end'),('hold','hold_state_end'),('exit','exit_state')):
            g=got.get((str(n),nm)); st=s[col+'_status']; ep=s.get(col+'_position_on_tape')
            if nm=='hump':
                h=s.get('hump_under_way_at_origin')
                if h in (None,''): want=('nohump',None)
                elif humps[h]['ended_received_ns'] is None: want=None
                elif humps[h]['ended_on']==hot: want=('close',idx[placed[h]])
                else: want=('close',int(np.searchsorted(recv,humps[h]['ended_received_ns'],'left')))
                if want and want[1] is not None and want[1]>=len(pos): want=None
                stored=idx.get(ep) if ep not in (None,'') else None
                if g and g[0]=='close' and stored is not None: C[nm]['stored tick == piece tick' if stored==g[1] else 'piece one tick after stored' if g[1]==stored+1 else 'other gap']+=1
            else: want=('close',idx[ep]) if ep not in (None,'') else None
            if want is None: k='no such end: '+('piece silent' if g is None else 'PIECE CLOSED')
            elif want[0]=='nohump': k='no hump at the origin: '+('piece says so' if g and g[0]=='nohump' else 'PIECE DIFFERS')
            elif g is None: k='PIECE NEVER CLOSED'
            elif g[0]=='close' and g[1]==want[1]: k='same tick'
            else: k='EARLIER' if g[1]<want[1] else 'LATER'
            C[nm][k]+=1
            if k in('EARLIER','LATER','PIECE NEVER CLOSED') or 'PIECE' in k: ex_[nm].append((n,s[pk],g and (g[0],pos[g[1]]),want,st))
            if nm!='hump' and g: 
                pass
    print(kind,len(T)); [print('  ',k,dict(v)) for k,v in C.items()]; print('   examples',{k:v[:4] for k,v in ex_.items()})
from tools.decider import research_cases as cases
hot=cases.HUMP_ON_TRADE
PIECES=dict(hump=cp._hump_has_ended,hold=cp._hold_state_has_ended,exit=cp._line_against_dipole_with)
MARKED=set()
kinds=sys.argv[1:] or ['rule-CL14']
for k in kinds:
    t=time.time(); go(k); print('   s',round(time.time()-t))
print('trades with a close said and not taken',len(MARKED))
