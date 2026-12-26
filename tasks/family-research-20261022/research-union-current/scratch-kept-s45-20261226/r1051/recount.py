# every distance, all 20 slides, all 12 readings, recounted from the two WRITTEN tables alone
import json, numpy as np, pyarrow.parquet as pq, datetime as dt
from zoneinfo import ZoneInfo
O="/home/user/out/look-ahead"; ET=ZoneInfo("America/New_York")
for day in ("20231002","20231003","20231017"):
    d=dt.date(int(day[:4]),int(day[4:6]),int(day[6:]))
    ns=lambda a,h:int(dt.datetime(a.year,a.month,a.day,h,tzinfo=ET).timestamp())*10**9
    op,cl=ns(d-dt.timedelta(1),18),ns(d,17); span=cl-op
    C=json.load(open(f"{O}/{day}/LOOK-AHEAD-{day}.json"))["counts"]
    m=pq.read_table(f"{O}/{day}/research-look-ahead-moves-{day}.parquet",columns=["kind","way","event_began_received_ns","event_ended_received_ns"]).to_pandas()
    c=pq.read_table(f"{O}/{day}/research-look-ahead-readings-{day}.parquet",columns=["reading","came_to","moment_received_ns","stood_ns"])
    rd=np.array(c["reading"].to_pylist(),object); to=np.where(np.array(c["came_to"].to_pylist(),object)=="up",1,-1); at=c["moment_received_ns"].to_numpy()
    st=c["stood_ns"].fill_null(2**61).to_numpy(); bad=n=0
    M={}
    for kw in C["moves"]:
        k,w=kw.split(); p=(m.kind==k)&(m.way==w); M[kw]=(m.event_began_received_ns[p].to_numpy(),m.event_ended_received_ns[p].to_numpy(),1 if w=="up" else -1)
    for r in dict.fromkeys(rd):
        q=rd==r; a,s,e=at[q],to[q],at[q]+st[q]
        def before(t):
            i=np.searchsorted(a,t,"left")-1; j=np.maximum(i,0); return np.where((i>=0)&(e[j]>=t),s[j],0)
        def after(t):
            i=np.searchsorted(a,t,"right")-1; j=np.maximum(i,0); return np.where((i>=0)&(e[j]>t)&(t<cl),s[j],0)
        for kw,(b,f,sd) in M.items():
            for p in C["moves"][kw]["readings"][r]["at_each_distance_read"]:
                D=int(round(p["seconds"]*1e9))
                z=lambda x:{"with the move":int((x*sd==1).sum()),"against the move":int((x*sd==-1).sum()),"no reading":int((x==0).sum())}
                ok=[z(before(b-D))==p["before_the_move"],z(after(f+D))==p["after_the_move"]]
                for k in range(1,21):
                    x=before(op+(b-op+span*k//21)%span-D)*sd
                    ok.append(int((x==1).sum())==p["slid_with_the_move_each"][k-1] and int((x==-1).sum())==p["slid_against_the_move_each"][k-1])
                n+=len(ok); bad+=len(ok)-sum(ok)
        for sd,w in ((1,"up"),(-1,"down")):
            t=a[s==sd]
            for k in ("bid","ask","print"):
                y=m[m.kind==k]; b=y.event_began_received_ns.to_numpy(); v=np.where(y.way=="up",1,-1); x=C["readings"][f"{r} came {w}"][k]
                for h in range(1,21):
                    j=np.searchsorted(b,op+(t-op+span*h//21)%span,"right"); j=j[j<len(b)]; n+=1
                    bad+=not(int((v[j]==sd).sum())==x["slid_next_move_with_the_reading_each"][h-1] and int((v[j]==-sd).sum())==x["slid_next_move_against_the_reading_each"][h-1])
    print(day,"counts recounted",n,"differing",bad,flush=True)
