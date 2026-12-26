import sys,json,subprocess,datetime as dt
sys.path.insert(0,"/home/user/wt/b1009")
from tools.kgraph import ingest_artifacts as A
R="/home/user/markets-data"; REP={"markets-data":R,"Markets":"/home/user/wt/b1009","platform":"/home/user/paper-trading-platform"}
def g(d,*a):
    r=subprocess.run(["git","-C",d,*a],capture_output=True,text=True); return r.stdout.strip() if r.returncode==0 else None
def where(c):
    for n,d in REP.items():
        o=g(d,"log","-1","--format=%H%x00%cI%x00%P%x00%s",c)
        if o: return n,*o.split("\x00")
lines=A._record_lines(R); runs=A.run_lines(R)
print("lines",len(lines),"head",g(R,"log","-1","--format=%h"))
print("## 1 every past version of the record: does the table load")
bad={}; hs=g(R,"log","--format=%h","--",A.RUNS_FILE).split()
for h in hs:
    try: A.check_named_credits(A._record_lines(R,h))
    except Exception as e: bad[h]=str(e)[:120]
print("versions",len(hs),"refused",len(bad),list(bad.items())[:5])
print("## 2 table entries whose numbered line is not the run's newest")
for run,c,ln,w,why in A.NAMED_CREDITS:
    at,d=runs[run]; o=str(d.get("outcome")); wh=where(c); st,en=A._time(d.get("started_at")),A._time(d.get("ended_at")); t=A._time(wh[2]) if wh else None
    ins=None if not(t and st and en) else st<=t<=en
    print(run,c,"line",ln,"newest",at,"commit still in newest" if c in o else "NOT IN NEWEST","| words in newest",w in o,"|",wh and wh[0],wh and wh[2],"inside",ins,"start",d.get("started_at"),"end",d.get("ended_at"),"|",(wh[4][:70] if wh else "NO CHECKOUT"))
print("## 3 the text rule's credits whose commit was made outside the run's own span, or in no checkout")
import re
n=0
for run,(at,d) in sorted(runs.items()):
    if not A._is_builder(d): continue
    st,en=A._time(d.get("started_at")),A._time(d.get("ended_at")); text=str(d.get("outcome") or "")
    for c in sorted(A._claimed_tokens(text)):
        n+=1; wh=where(c); t=A._time(wh[2]) if wh else None
        if not wh or (st and t<st) or (en and t>en):
            i=text.find(c); print(run,c,wh and (wh[0],wh[2]),"span",d.get("started_at"),d.get("ended_at"),"BEFORE" if wh and st and t<st else "AFTER" if wh else "NONE","|",text[max(0,i-60):i+12].replace("\n"," "))
print("text credits",n)
