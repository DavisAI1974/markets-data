"""Lines of the START run: on how many moves a value proposed at tick_position_on_tape is read later than that tick."""
import glob, collections, csv
import pyarrow.parquet as pq
F="sentence_it_rests_on (file:line: words)"
pl={r["column"]:(r["proposed_place"][:75],r[F].split(" -- ")[-1][:110]) for r in csv.DictReader(open("/home/user/out/b1004/known-at-entries-proposed.csv",newline="")) if r["layer"]=="research-layers-moves"}
for d in ("20231002","20231003","20231017"):
    late=collections.Counter(); n=0; same=gt=0; ex={}
    for f in sorted(glob.glob(f"/home/user/out/rows/{d}/afterwards/start-run/research-layers-moves-{d}-part*.parquet")):
        s=pq.ParquetFile(f).schema_arrow.names
        w=[x for x in s if x in("tick_received_ns","tick_position_on_tape","onset_position_on_tape") or "read moment ns" in x or "read place on the tape" in x or "known_from_ns" in x or x.endswith("known_position") or x.endswith("known_received_time_ns")]
        D=pq.read_table(f,columns=w).to_pydict(); T=D["tick_received_ns"];P=D["tick_position_on_tape"];O=D["onset_position_on_tape"]
        n+=len(T); same+=sum(a==b for a,b in zip(P,O)); gt+=sum(a>b for a,b in zip(P,O))
        for k,v in D.items():
            if k in("tick_received_ns","tick_position_on_tape","onset_position_on_tape"): continue
            ns= not ("place on the tape" in k or "known_position" in k)
            for a,b,o in zip(v,T if ns else P,O):
                if a is not None and int(a)>b: late[k]+=1; ex.setdefault(k,(P[0],b,a,o))
    print(d,"moves",n,"tick==onset",same,"tick>onset",gt)
    for k,c in late.items(): print("  later than the tick on",c,"of",n,k,"|",pl.get(k),ex[k])
