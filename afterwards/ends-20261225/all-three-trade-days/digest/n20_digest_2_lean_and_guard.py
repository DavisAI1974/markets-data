import pandas as pd
T=pd.read_pickle("T.pkl"); G=pd.read_pickle("G.pkl")
D=[20231002,20231003,20231017]
OWN={"leg":"leg_end","bid-run":"bid_run_end","ask-run":"ask_run_end"}
rows=[]
gi=G.set_index(["start_kind","direction","end","quote","trade_day","set"]).sort_index()
for (k,d,e,q),g in T.groupby(["start_kind","direction","end","quote"],sort=False):
    g=g.set_index("trade_day")
    r={"kind":k,"dir":d,"end":e,"quote":q}
    leans=[];beyond=[];nsets=[]
    for day in D:
        x=g.loc[day]; w,n,a=int(x.with_the_trade),int(x.no_change),int(x.against_the_trade)
        r[f"c{day}"]=f"{w}/{n}/{a}"; r[f"n{day}"]=int(x.starts_outside_window); r[f"nse{day}"]=int(x.no_such_end)+int(x.end_at_or_before_the_origin)
        r[f"o{day}"]=f"{int(x.overlap_out_with_the_trade)}/{int(x.overlap_out_no_change)}/{int(x.overlap_out_against_the_trade)}"
        ow,oa=int(x.overlap_out_with_the_trade),int(x.overlap_out_against_the_trade)
        r[f"ol{day}"]="with" if ow>oa else "against" if oa>ow else "even"
        l="with" if w>a else "against" if a>w else "even"; leans.append(l)
        try: s=gi.loc[(k,d,e,q,day)]
        except KeyError: s=None
        b=0;m=0
        if s is not None:
            for name,y in s.iterrows():
                if name=="real": continue
                gw,ga=int(y.with_the_trade),int(y.against_the_trade); m+=1
                if l=="with" and w*ga>gw*a: b+=1
                if l=="against" and a*gw>ga*w: b+=1
        beyond.append(b);nsets.append(m)
    r["lean"]=leans[0] if len(set(leans))==1 else "differs: "+" | ".join(leans)
    ol=[r[f"ol{day}"] for day in D]; r["lean_overlap_out"]=ol[0] if len(set(ol))==1 else "differs: "+" | ".join(ol)
    r["beyond_guard"]=" | ".join(f"{b} of {m}" for b,m in zip(beyond,nsets))
    r["all_guard"]=all(b==m and m>0 for b,m in zip(beyond,nsets))
    r["own_end"]=any(k.startswith(p) and e==oe for p,oe in OWN.items()) or (k=="program" and e=="program_end")
    rows.append(r)
R=pd.DataFrame(rows); R.to_pickle("R.pkl"); R.to_csv("digest.csv",index=False)
b=R[R.quote=="both"]
print(len(R),len(b)); print(b.lean.value_counts().to_string())
s=b[(b.lean.isin(["with","against"]))&(b.lean_overlap_out==b.lean)]
print("same lean 3 days, also overlap out:",len(s)); print("of those beyond every guard set on all three:",int(s.all_guard.sum()))
