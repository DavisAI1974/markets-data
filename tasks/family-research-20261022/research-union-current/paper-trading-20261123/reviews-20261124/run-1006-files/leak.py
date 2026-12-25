import csv,collections,pickle,re,sys,json
sys.path.insert(0,"/home/user/wt/b1004")
from tools.kgraph import known_at as ka
K=pickle.load(open("/home/user/out/r1006/keep.pkl","rb"))
F="sentence_it_rests_on (file:line: words)"
rows=list(csv.DictReader(open("/home/user/out/b1004/known-at-entries-proposed.csv",newline="")))
bes=[r for r in rows if r["proposed_place"].startswith("beside")]
by=collections.defaultdict(list)
for r in bes: by[(r["layer"],r["proposed_place"][:70])].append(r)
for k,v in sorted(by.items()): print(len(v),k,[x["column"] for x in v][:6])
print("\n== research-steps against the module's own entries")
c=collections.Counter(); ex=collections.defaultdict(list)
for r in bes:
    if r["layer"]!="research-steps": continue
    col=r["column"]; pre,_,rest=col.partition(".")
    es=ka.entries_of(pre)
    if not es: c[("no such layer",pre)]+=1; ex[pre].append(col); continue
    ks=[e["kind"] for e in es if ka.names(e,rest)]
    c[(pre,str(ks))]+=1; 
    if "afterwards" in ks or "out" in ks: ex["LATER "+pre].append(col)
for k,v in sorted(c.items()): print(v,k)
for k,v in ex.items(): print(k,v[:40])
print("step_line cols",[c for c in K["2023-10-02"]["research-steps"][1] if c.startswith("step_line")])
print("\n== lines whose label says LATER than the tick proposed")
for r in bes:
    s=r[F]
    if "tick_position_on_tape" in r["proposed_place"] and ("not known at the tick before" in s or "later than the tick before" in s or "from the moment it became" in s): print(r["layer"],"|",r["column"],"|",s.split(" -- ")[-1][:120])
