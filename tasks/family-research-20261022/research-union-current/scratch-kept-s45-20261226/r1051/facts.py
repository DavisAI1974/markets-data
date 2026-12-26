import sys, json, hashlib
from pathlib import Path
import numpy as np, pyarrow.parquet as pq, pyarrow as pa
sys.path.insert(0,"/home/user/Markets")
from root import look_ahead as LA, price_swings as PS, tape
O=Path("/home/user/out/look-ahead")
for day in ("20231002","20231003","20231017"):
    print("=====",day)
    td=PS.parse_trade_day(day); rows=Path("/home/user/out/rows")/day
    rec=json.load(open(O/day/f"LOOK-AHEAD-{day}.json"))
    m0=O/day/f"research-look-ahead-moves-{day}.parquet"
    print("sha as receipt",[hashlib.sha256((O/day/f).read_bytes()).hexdigest()==v["sha256"] for f,v in rec["files"].items()], {f:v["lines"] for f,v in rec["files"].items()})
    print({k:rec[k] for k in ("the_book_was_seated","stored_rows_walked","of_them_outside_the_trade_day_seating_the_book_only","rows_of_the_trade_day","exchange_events","prints","reads_of_the_lines","moves","times_each_reading_came_over")})
    base=["kind","way","position_on_tape","received_ns","event_began_received_ns","event_ended_received_ns","exchange_event","steps"]
    m={k:v.to_numpy(zero_copy_only=False) for k,v in zip(base,pq.read_table(m0,columns=base).columns)}
    t=pa.concat_tables([pq.read_table(p,columns=["position_on_tape","received_time_ns","exchange_time_ns","exchange_event","ends_exchange_event","action","side","best_bid","best_ask","bid_levels","ask_levels"]) for p in tape.stored_row_files(rows,td)])
    gated=np.fromiter((p for p,_ in tape.rows_for_calculations(rows,td,[])),np.int64)
    pos=t["position_on_tape"].to_numpy(); keep=np.isin(pos,gated); 
    g={n:t[n].to_numpy(zero_copy_only=False)[keep] for n in t.column_names}; pos=pos[keep]
    end=np.flatnonzero(g["ends_exchange_event"].astype(bool)); first=np.r_[0,end[:-1]+1]
    tf,te=g["received_time_ns"][first],g["received_time_ns"][end]
    print("events",len(end),"with one received time only",int((tf==te).sum()),"begin ns == end ns of event before",int((tf[1:]==te[:-1]).sum()))
    b,a=g["best_bid"][end].astype(float),g["best_ask"][end].astype(float)
    cr=np.flatnonzero(b>=a); print("events' ends with quote crossed/locked",len(cr),"crossed",int((b>a).sum()),"empty",int(np.isnan(b).sum()+np.isnan(a).sum()),"last at s from open", (te[cr[-1]]-te[0])/1e9 if len(cr) else None, "first", (te[cr[0]]-te[0])/1e9 if len(cr) else None)
    crossed=set(g["exchange_event"][end][cr].tolist())
    isT=g["action"]=="T"; print("cleared rows in day",int((g["action"]=="R").sum()),"trade sides",{str(s):int((g["side"][isT]==s).sum()) for s in set(g["side"][isT].tolist())})
    print("min levels at ends",int(g["bid_levels"][end].min()),int(g["ask_levels"][end].min()),"rows with bid levels<10",int((g["bid_levels"][end]<10).sum()+(g["ask_levels"][end]<10).sum()))
    op,cl=PS.__dict__.get("trade_day_bounds",LA.trade_day_bounds)(td); print("received past closes",int((g["received_time_ns"]>=cl).sum()),"before opens",int((g["received_time_ns"]<op).sum()),"span h",(cl-op)/3.6e12)
    for k in LA.KINDS:
        p=m["kind"]==k; 
        s=f"{k}: moves {p.sum()} up {(m['way'][p]=='up').sum()} in crossed-event {sum(x in crossed for x in m['exchange_event'][p].tolist())}"
        ev=m["exchange_event"][p]; u,c=np.unique(ev,return_counts=True); s+=f" events with more than one move {(c>1).sum()} (moves in them {c[c>1].sum()})"
        if k=="print":
            i=np.searchsorted(end,np.searchsorted(pos,m["position_on_tape"][p]))
            s+=f"; ended later than own ns {(m['event_ended_received_ns'][p]>m['received_ns'][p]).sum()}; began later than its event's first row ns {(m['received_ns'][p]>tf[i]).sum()}; not the event's first row {(m['position_on_tape'][p]!=pos[first[i]]).sum()}"
            w=np.where(m['way'][p]=='up',1,-1); pe=ev
            tr=np.flatnonzero(isT); tt=g["received_time_ns"][tr]; te_=np.searchsorted(end,tr)
            mi=np.searchsorted(pos,m["position_on_tape"][p]); own=m["received_ns"][p]; me=np.searchsorted(end,mi)
            ft=np.searchsorted(te_,me,"left"); s+=f"; moves with an EARLIER-ns trade of the SAME event {(tt[ft]<own).sum()}"
            late=m['event_ended_received_ns'][p]-own; s+=f"; event end after own ns, max ns {late.max()}"
            fw=np.r_[True,pe[1:]!=pe[:-1]]; f1=w[fw]; l1=w[np.r_[pe[1:]!=pe[:-1],True]]; s+=f"; first and last print move of an event differ {(f1!=l1).sum()}"
            both=sum(len(set(w[pe==e].tolist()))>1 for e in []) 
            idx=np.flatnonzero(pe[1:]==pe[:-1]); s+=f"; both ways in one event {len(set(pe[1:][idx][w[1:][idx]!=w[:-1][idx]].tolist()))}"
            s+=f"; print moves the opposite way to the print move before {(w[1:]!=w[:-1]).sum()}"
        else:
            b_=m['event_began_received_ns'][p]; s+=f"; same begin-ns as another move {len(b_)-len(np.unique(b_))}; opposite the move before {(m['way'][p][1:]!=m['way'][p][:-1]).sum()}"
            hasT=np.zeros(len(end),bool); hasT[np.searchsorted(end,np.flatnonzero(isT))]=True
            s+=f"; event holds a trade {hasT[np.searchsorted(g['exchange_event'][end],ev)].sum()}" if np.all(np.diff(g['exchange_event'][end])>0) else "; event ids not rising"
        print(s)
    c0=O/day/f"research-look-ahead-readings-{day}.parquet"
    cols=["reading","came_to","moment_received_ns","position_on_tape","stood_ns"]+[f"{k}_{x}" for k in LA.KINDS for x in ("moved_together","next","next_after_ns","next_after_events","next_after_prints")]
    c=pq.read_table(c0,columns=cols).to_pandas()
    ends_ids=g["exchange_event"]
    for r in LA.READINGS:
        x=c[c.reading==r]; at=x.moment_received_ns.to_numpy(); has=~x.position_on_tape.isna().to_numpy()
        # true next-event count for line reads at a trade
        print(r,"n",len(x),"stood 0ns",int((x.stood_ns==0).sum()),"at a trade",int(has.sum()),end=" ")
        if r in LA.LINE_READINGS:
            pp=x.position_on_tape.to_numpy()[has].astype(np.int64); e=np.searchsorted(end,np.searchsorted(pos,pp))
            for k in ("bid","print"):
                nx=x[f"{k}_next_after_ns"].to_numpy()[has]; ok=~np.isnan(nx)
                mv=m["kind"]==k; mb=m["event_began_received_ns"][mv]; me=np.searchsorted(end,np.searchsorted(pos,m["position_on_tape"][mv]))
                j=np.searchsorted(mb,at[has],"right"); ok&=j<len(mb); 
                true=me[j[ok]]-e[ok]-1; got=x[f"{k}_next_after_events"].to_numpy()[has][ok]
                print(k,"next in very next event",int((true==0).sum()),"of which written 0:",int(((true==0)&(got==0)).sum()),"written 1:",int(((true==0)&(got==1)).sum()),"next in same event",int((true==-1).sum()),end="; ")
            q=x["print_next_after_prints"].to_numpy()[has]; print("print_next_after_prints==0 at a trade:",int((q==0).sum()),end="")
        print()
