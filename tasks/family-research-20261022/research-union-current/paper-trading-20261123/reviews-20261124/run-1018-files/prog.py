import sys; sys.path.insert(0,'/home/user/wt/b1010')
import numpy as np, pyarrow.parquet as pq, time
from crypto_ng import tick
from root.calendar import trade_day_bounds, parse_trade_day
R='/home/user/out/rows'
for d in ('20231002','20231003','20231017'):
    P=f'{R}/{d}/crypto-ng-tick/crypto-ng-tick-%s-{d}.parquet'
    t,m,u,l=[pq.read_table(P%n).to_pydict() for n in('tape-trades','program-trades','turns','lean-60s')]
    sd=np.array([s is not None for s in t['side']]); rec=np.array(t['received_time_ns'])[sd]; buy=np.array(t['side'],object)[sd]=='buy'; sz=np.array(t['size'])[sd]; pos=np.array(t['position_on_tape'])[sd]
    opens,closes=trade_day_bounds(parse_trade_day(d))
    one=lambda *_:1.0
    def walk(n,until):
        r=tick.reads(rec[:n],buy[:n],sz[:n],tick.LEAN_NS,until); le,_=tick.line(r['bought'],r['sold']); f=tick.turns(le)
        made,fate=tick.trades(r,le,f,rec[:n],buy[:n],one,one,one,1.0,int(rec[n-1])); return r,le,f,made
    key=lambda r,g:(g['side'],g['turn'],int(r['moment'][g['turn_read']]),g['onset_trade'],g['onset_ns'],g['dive_depth'],g['lean_flip'])
    r,le,f,made=walk(len(rec),max(closes,int(rec[-1])+1)); full=[key(r,g) for g in made]
    # whole walk against the stored rows
    st=[(1 if s=='buy' else -1,a,b,c,e,g,h) for s,a,b,c,e,g,h in zip(m['side'],m['turn'],m['turn_received_ns'],m['onset_position_on_tape'],m['onset_received_ns'],m['program_dive_depth'],m['program_lean_flip'])]
    print('==',d,'starts from the sided trades alone vs stored: differ',sum((a,b,c,int(pos[j]),e,g,h)!=s for (a,b,c,j,e,g,h),s in zip(full,st)),len(full),len(st),'turn marks differ',int((np.array([c for c,_,_ in f])!=np.array(u['marked_read'])).sum()) if len(f)==len(u['marked_read']) else 'count')
    print('turn mark later than onset ns',sum(a>b for a,b in zip(m['turn_received_ns'],m['onset_received_ns'])),'same ns',sum(a==b for a,b in zip(m['turn_received_ns'],m['onset_received_ns'])))
    mp={i:p for i,p in zip(u['marked_read'],[l['position_on_tape'][i] for i in u['marked_read']])}; tp=[mp[u['marked_read'][k]] for k in m['turn']]
    print('mark at a trade',sum(x is not None for x in tp),'of them at or after the onset place',sum(x is not None and x>=o for x,o in zip(tp,m['onset_position_on_tape'])),'mark at a moment with no trade',sum(x is None for x in tp))
    fr=[u['furthest_read'][k] for k in m['turn']] if 'furthest_read' in u else None
    if fr: print('furthest read at/after mark read',sum(x is not None and x>=u['marked_read'][k] for x,k in zip(fr,m['turn'])))
    print('seconds_from_open differ',sum(abs((o-opens)/1e9-s)>1e-9 for o,s in zip(m['onset_received_ns'],m['seconds_from_the_open_to_the_onset'])),'onset not opposite side',sum(t['side'][t['position_on_tape'].index(p)]==s for p,s in zip(m['onset_position_on_tape'][:50],m['side'][:50])))
    # TRUNCATION: the tape cut right after a trade; every start at or before the cut must be the same as with the whole tape, none more
    on=[g['onset_trade'] for g in made]; end=[g['end_trade'] for g in made]
    rng=np.random.default_rng(1); w=[k for k,g in enumerate(made) if g['ended']==tick.END_WAIT_OUT]
    cuts=set(rng.choice(on,60,replace=False).tolist())|{on[k]+1 for k in w[:20]}|{on[k+1]-1 for k in w[:20] if k+1<len(on)}|{x for x in end[:400:40] if x>=0}
    bad=0;endbad=0;t0=time.time()
    for c in sorted(cuts):
        n=c+1; rr,ll,ff,mm=walk(n,int(rec[c])+1); got=[key(rr,g) for g in mm]; want=[x for x in full if x[3]<=c]
        bad+=got!=want
        ge={g['end_trade']:k for k,g in enumerate(mm) if g['end_trade']!=tick.NONE}; we={g['end_trade']:k for k,g in enumerate(made) if g['end_trade']!=tick.NONE and g['end_trade']<=c}
        endbad+=ge!=we
    print('cuts',len(cuts),'cuts where a start differs',bad,'cuts where a trade-ended end differs',endbad,round(time.time()-t0,1),'s')
    # first TAPE TRADE row / decision time of each wait-out end
    mk=np.array(u['marked_received_ns']); late=[]
    byturn={}
    for k in w:
        cap=m['end_received_ns'][k]; c=int(np.searchsorted(mk,cap-tick.WAIT_NS)); miss=(mk[c]!=cap-tick.WAIT_NS); print('cap is not mark+30s: trade',k,'of',len(made),'ended',(cap-closes)/1e9,'s from the halt') if miss else None
        nx=mk[c+1] if c+1<len(mk) else None; late.append(max(cap,nx)-cap if nx is not None else None)
    print('wait-out ends',len(w),'decided after stored end',sum(bool(x) for x in late),'no later mark',sum(x is None for x in late),'max late s',max(x for x in late if x is not None)/1e9, 'last start row',made[-1]['ended'][:40])
    se=np.array([x is not None for x in t['ends_program_trade']]); 
