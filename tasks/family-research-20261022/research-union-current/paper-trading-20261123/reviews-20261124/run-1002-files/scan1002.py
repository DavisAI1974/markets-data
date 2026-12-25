"""Reviewer 1002: column names, READ-FIRST and columns files, counts of lines, number literals in the source."""
import glob,csv,re,ast,collections,io,sys
import pyarrow.parquet as pq
O="/home/user/out/ends/"; names=collections.Counter(); ty=collections.defaultdict(set)
kinds=set(); nl=0
for f in sorted(glob.glob(O+"starts/*.parquet")):
    s=pq.read_schema(f); k=re.sub(r".*ends-starts-(.*)-\d{8}.parquet",r"\1",f); kinds.add(k)
    for z in s: names[z.name]+=1; ty[z.name].add(str(z.type))
    c=list(csv.DictReader(open(O+f"starts/ends-starts-columns-{k}.csv"))); assert [r["column"] for r in c]==s.names,f
print("kinds",len(kinds),"columns",len(names)); print(sorted(names)); print("types that vary",{a:b for a,b in ty.items() if len(b)>1})
hd=collections.Counter()
for f in glob.glob(O+"tables/*.csv")+glob.glob(O+"guard/*.csv"):
    rd=csv.reader(open(f)); h=next(rd); hd.update(h); n=sum(1 for _ in rd); nl+=n
print("table+guard csv lines",nl); print(sorted(hd))
bans=re.compile(r"mark|50|100|200|400|800|from_|rate|mean|avg|average|carr|works|fail|best_ex|fee|cost|slip|fill|win|lose|rank|score|pct|percent|share",re.I); print("names holding a banned word",[z for z in list(names)+list(hd) if bans.search(z)])
lab=collections.defaultdict(set)
for f in glob.glob(O+"starts/*columns*.csv"):
    for r in csv.DictReader(open(f)): lab[r["column"]].add(r["known"])
g=collections.defaultdict(list); [g[tuple(v)].append(c) for c,v in lab.items()]
for v,c in g.items(): print(v,len(c),c if "afterwards" not in v[0] else [z for z in c if not re.match("|".join(["exit_state","hold_state","hump_end","leg_end","bid_run","ask_run","program_end"]),z)])
s=open("/home/user/out/r1002/ends_526.py").read(); print("numbers in the source",collections.Counter((repr(x.value)) for x in ast.walk(ast.parse(s)) if isinstance(x,ast.Constant) and isinstance(x.value,(int,float)) and not isinstance(x.value,bool)))
for x in ast.walk(ast.parse(s)):
    if isinstance(x,ast.Constant) and type(x.value) in (int,float) and x.value not in (0,1,2,3,-1): print(x.lineno,x.value)
sys.path.insert(0,"/home/user/wt/b993")
from tools.decider import research_ends as E
s2=open(E.__file__).read()
for p in ("starts","tables","guard"): print(p,"READ-FIRST is the commit's text",open(O+f"{p}/ends-{p}-READ-FIRST.txt").read()==E.READ_FIRST.format(part=p)+E.READ_FIRST_PART[p])
for k in sorted(kinds):
    c=list(csv.DictReader(open(O+f"starts/ends-starts-columns-{k}.csv"))); assert c==E.column_rows(k,[r["column"] for r in c]),k
print("columns files are the commit's text")
