"""Reviewer 1002: E1's two readings start by start; sign on real lines; what is known by the start tick of the speed word; ended-at-the-tick humps; the comparer shown able to see a difference."""
import sys, os
day=sys.argv[1]
src=open("/home/user/out/r1002/count1002b.py").read().split("# ---------------------------------------------------------------- the tables and the guard")[0]
import io, contextlib
buf=io.StringIO()
with contextlib.redirect_stdout(buf): exec(src)
print("differences again",dict(bad))
# the comparer sees a changed value
eq("proof","proof",[1,2,3],[1,2,4]); print("comparer on one changed value:",bad["proof","proof"]); 
k,me,o,J,X,N=RES["program"]
def c3(v): v=v[v!=NA]; return f"{(v>0).sum()}/{(v==0).sum()}/{(v<0).sum()}"
A=np.full(len(k),-1)      # first exit-state tick after the START tick
for m in (1,-1): q=me==m; A[q]=ST[m]["fe"](k[q]+1)
B=J["exit_state"]
for nm,m,p,s in (("up bid",1,bid,"bid"),("down ask",-1,ask,"ask"),("up ask",1,ask,"ask"),("down bid",-1,bid,"bid")):
    q=me==m; 
    def ch(j,frm=o): 
        ok=(j>=frm)&(j>=0); v=chgof(p,me,frm,np.maximum(j,0)); return np.where(ok,v,NA)
    va,vb=ch(A),ch(B)
    w=lambda z:"none (end before the origin, or no end)" if z==NA else "with" if z>0 else "against" if z<0 else "no change"
    print(day,nm,"992's way (after the start tick, dropped before the origin)",c3(va[q]),"| as worded (after the origin)",c3(vb[q]),"no end",int((B[q]<0).sum()),"| from the start tick, 992 base start",c3(ch(A,k)[q]))
    print("   where 992's exit tick stands: before the origin",int(((A<o)&(A>=0))[q].sum()),"on it",int((A==o)[q].sum()),"after it",int((A>o)[q].sum()),"none",int((A<0)[q].sum()),"| after it and not the same tick as worded",int(((A>o)&(A!=B))[q].sum()))
    print("   moves",dict(collections.Counter((w(a_),"->",w(b_)) for a_,b_,d_ in zip(va[q],vb[q],(A!=B)[q]) if d_)))
    sel=q&(A!=B)&(B>=0); print("   of the moved: worded end is the very next tick after the origin",int((B==o+1)[sel].sum()),"of",int(sel.sum()),"| state stood at the origin",int(sum(ST[m]['e'][z] for z in o[sel])),"| next tick's quote equals the origin's",int((p[np.minimum(o+1,n-1)]==p[o])[sel].sum()))
stood=np.array([ST[m]["e"][z] for z,m in zip(o,me)]); reach=(A>=0)&(A<=o); print(day,"stood at the origin",int(stood.sum()),"first after the start tick at or before the origin",int(reach.sum()),"stood not reached (trades)",[P[int(K['program']['row'][i])]["trade"] for i in np.nonzero(stood&~reach)[0]],"reached not stood",[P[int(K['program']['row'][i])]["trade"] for i in np.nonzero(~stood&reach)[0]],"; k==o among all",int((k==o).sum()))
import csv as C_
rows_=[r for r in C_.DictReader(open("/home/user/out/ends/e1-two-readings.csv")) if r["trade_day"]==day]; print("e1 file lines",len(rows_),"mine",int((A!=B).sum()),"same start ticks",sorted(int(r["start_position_on_tape"]) for r in rows_)==sorted(pos[k[A!=B]].tolist()),collections.Counter((r["direction"],r["where_it_stands"]) for r in rows_))
m9=[]
for r in rows_:
    i=int(np.searchsorted(k,tick(int(r["start_position_on_tape"])))); m9.append((int(r["origin_position_on_tape"])==pos[o[i]])and int(r["first_exit_state_after_the_start_tick"])==pos[A[i]] and (r["first_exit_state_after_the_origin"]=="" or int(r["first_exit_state_after_the_origin"])==pos[B[i]]) and (r["exit_state_stood_at_origin"]=="yes")==bool(stood[i]))
print("e1 file lines equal to mine",sum(m9))
# sign on real lines
t=pq.read_table(OUT/"starts"/f"ends-starts-program-{day}.parquet").to_pylist()
for d in ("up","down"):
    for want in (1,-1):
        r=next(r for r in t if r["direction"]==d and r["exit_state_both_change"] and r["exit_state_both_change"]*want>0 and r["exit_state_bid_change"] and r["exit_state_ask_change"]); a_,b_=tick(r["origin_position_on_tape"]),tick(r["exit_state_position_on_tape"])
        print("SIGN",d,"trade",r["trade"],"start",r["start_position_on_tape"],"origin",pos[a_],"event",ev[a_],"next row's event",ev[a_+1],"| bid",bid[a_],"->",bid[b_],"ask",ask[a_],"->",ask[b_],"| file bid",r["exit_state_bid_change"],"ask",r["exit_state_ask_change"],"both",r["exit_state_both_change"])
q=K["hump-no-trade"]; hh=q["hump"].astype(int); same=[i for i,(z,y_) in enumerate(zip(hh,q["k"])) if he[z]==at[y_]]
print(day,"no-trade humps ended at the start tick's own nanosecond:",collections.Counter((H[hh[i]]["ended_on"],"end tick later than start tick" if hek[hh[i]]>q["k"][i] else "end tick is the start tick" if hek[hh[i]]==q["k"][i] else "earlier") for i in same))
for kind in ("hump-on-trade","hump-no-trade","program","rule-CL14","rule-CL17"):
    kk,mm,oo,JJ,XX,NN=RES[kind]; h=XX["hump"]; print(day,kind,"hump_end 'no such end': no hump under way",int((h<0).sum()),"under way and never ended",int(((h>=0)&(JJ["hump_end"]<0)).sum()),"| end at the origin",int(((h>=0)&(JJ["hump_end"]==oo)).sum()), "| other-direction hump",int(sum(1 for z,m in zip(h,mm) if z>=0 and hs[z]!=m)))
