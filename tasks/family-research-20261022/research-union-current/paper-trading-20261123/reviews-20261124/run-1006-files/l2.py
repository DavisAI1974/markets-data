import csv,collections,sys,pickle
import pyarrow.parquet as pq
F="sentence_it_rests_on (file:line: words)"
rows=list(csv.DictReader(open("/home/user/out/b1004/known-at-entries-proposed.csv",newline="")))
A="read at the tick before the start; known by the start tick"
c=collections.defaultdict(list)
for r in rows:
    if r["layer"]=="research-layers" and r[F].endswith(A): c[r["column"].split(" | ")[0].split(".")[0]+" | "+(r["column"].split(" | ")[1] if " | " in r["column"] else "")].append(r["column"])
for k,v in c.items(): print(len(v),k,"::",v[0],"::",v[-1])
import glob
for d in ("20231002","20231003","20231017"):
    base=f"/home/user/out/rows/{d}/afterwards/"
    for kind,g in (("layers-L1","layers-L1/research-layers-%s.parquet"%d),("start-run","start-run/**/research-layers-moves-%s.parquet"%d)):
        for f in glob.glob(base+g,recursive=True):
            s=pq.ParquetFile(f); n=s.schema_arrow.names
            t=pq.read_table(f,columns=[x for x in n if "read moment ns" in x or "known_from_ns" in x or x in("tick_received_ns","tick_position_on_tape","onset_position_on_tape") or "read place on the tape" in x or "known_position" in x])
            D=t.to_pydict(); T=D["tick_received_ns"]; P=D["tick_position_on_tape"]; O=D["onset_position_on_tape"]
            print(d,kind,f.split("/")[-1],"lines",len(T),"tick==onset",sum(a==b for a,b in zip(P,O)),"tick>onset",sum(a>b for a,b in zip(P,O)))
            for k,v in D.items():
                if k in("tick_received_ns","tick_position_on_tape","onset_position_on_tape"): continue
                lab=[r[F].split(" -- ")[-1] for r in rows if r["layer"]==("research-layers" if kind=="layers-L1" else "research-layers-moves") and r["column"]==k]
                ref=T if v and max((x for x in v if x is not None and isinstance(x,(int,float))),default=0)>1e15 else P
                later=sum(1 for a,b in zip(v,ref) if a is not None and isinstance(a,(int,float)) and a>b)
                if later: print("   LATER than the tick on",later,"lines:",k,"|",lab[:1],"| place:",[r["proposed_place"][:70] for r in rows if r["layer"]==("research-layers" if kind=="layers-L1" else "research-layers-moves") and r["column"]==k])
