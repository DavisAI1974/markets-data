"""read-only; no text and no figure of a claim naming the test trade day is printed"""
import re,pickle,json,random,sys,subprocess
from collections import Counter,defaultdict
from pathlib import Path
O='/home/user/out/r1000'; sys.path.insert(0,O+'/code'); sys.argv=['x']
from tools.kgraph import research_home as R
src=open(O+'/part2_b.py').read().split("marked={m['claim']")[0]; exec(src)
exec(open(O+'/part2_b.py').read().split("# ---- own figure facts")[1].split("print('--- 3")[0])
theirs={i for i,a in C.items() if R.TEST_DAY.search(W(a))}; mine={i for i,a in C.items() if strict.search(W(a))}
marked={m['claim'] for m in d['marks']}; td={m['claim'] for m in d['marks'] if m.get('kept_for')}; res=marked-td
L=T.splitlines(); LS=[set(R.figures(l)) for l in L]; held=set().union(*LS)
print('one file: lines',len(L),'different figures',len(held),'two-digit integers held',sum(1 for k in range(10,100) if str(k) in held),'of 90; three-digit',sum(1 for k in range(100,1000) if str(k) in held),'of 900')
F={i:set(R.figures(W(C[i]))) for i in res}
def win(f,n):
    if n==1: return any(f<=s for s in LS)
    from collections import deque
    c=Counter()
    for k,s in enumerate(LS):
        c.update(s&f)
        if k>=n: c.subtract(LS[k-n]&f)
        if all(c[x]>0 for x in f): return True
    return False
for n in(1,3,10,30,100): print('all figures of a result mark within',n,'consecutive lines',sum(win(f,n) for f in F.values()),'of',len(F))
# blocks: from one heading or top-level bullet/entry to the next, tables whole
blk=[];cur=[]
for l in L:
    if re.match(r'#|- |\d+\. ',l) and cur: blk.append(cur);cur=[]
    cur.append(l)
blk.append(cur); BS=[set(R.figures('\n'.join(b))) for b in blk]
sec=[];cur=[]
for l in L:
    if l.startswith('#') and cur: sec.append(cur);cur=[]
    cur.append(l)
sec.append(cur); SS=[set(R.figures('\n'.join(b))) for b in sec]
nb=[i for i,f in F.items() if not any(f<=s for s in BS)]; ns=[i for i,f in F.items() if not any(f<=s for s in SS)]
print('blocks',len(blk),'sections',len(sec),'no one block holds all',len(nb),'no one section holds all',len(ns))
n100=[i for i,f in F.items() if not win(f,100)]; print('not within 100 lines',len(n100),sorted(n100)); json.dump(sorted(n100),open(O+'/n100.json','w'))
# null: each figure moved by one in its last place
def bump(x,k):
    if ':' in x: return x
    if '.' in x:
        p=len(x.split('.')[1]); return f'{float(x)+k*10**-p:.{p}f}'
    return str(int(x)+k)
for k in(1,2,3,-1,-2): print('null: every figure moved by',k,'-> still all in the one file',sum(all(bump(x,k) in held for x in f) for f in F.values()),'of',len(F))
def rate(f,test): return sum(test({bump(x,k) for x in g}) for g in F.values() for k in(1,)) 
for name,t in (('anywhere in the file (the rule as built)',lambda f:f<=held),('one section',lambda f:any(f<=s for s in SS)),('one block',lambda f:any(f<=s for s in BS)),('10 lines',lambda f:win(f,10)),('3 lines',lambda f:win(f,3)),('one line',lambda f:win(f,1))):
    print('rule',name,'| real',sum(t(f) for f in F.values()),'| moved by 1/2/3/-1/-2',[sum(t({bump(x,k) for x in g}) for g in F.values()) for k in(1,2,3,-1,-2)],'of',len(F))
by=Counter(len(f) for f in F.values()); print('figures a claim',sorted(by.items()))
# null2: measurements of documents the rules do not reach
reached={x['claim'] for q in('marks','left','not_located') for x in d[q]}
o=[i for i,a in C.items() if a['statement_kind']=='measurement' and i not in reached and i not in theirs and a.get('source') and not a['source'].endswith(R.HOME.rsplit('/',1)[-1]) and 'ROOT_GAMEPLAN' not in a['source'] and R.figures(W(a))]
print('null2: measurements of other documents with a figure',len(o),'pass the figure rule',sum(set(R.figures(W(C[i])))<=held for i in o))
print('result marks by document',Counter(C[i]['source'].rsplit('/',1)[-1] for i in res),'test-day by document',Counter(C[i]['source'].rsplit('/',1)[-1] for i in td))
print('--- forms missed by their pattern: the form only')
for i in sorted(mine-theirs): print(i,[m.group(0) for m in strict.finditer(W(C[i]))],C[i]['statement_kind'],C[i]['source'].rsplit('/',1)[-1],C[i].get('line_start'),i in marked)
k=Counter()
ND=re.compile(r'(?:2026|2025)-\d\d-18|\d-18\b|(?<!\d)-18\b')
for i,a in C.items():
    if i in theirs: continue
    for m in re.finditer(r'(?i)(\b20\d\d-\d\d)-18\b|, ?-18\b|\band -18\b|/-18\b|\b17(?:th)? (?:and|or|to|&) (?:the )?18(?:th)?\b|\b18th\b|\bfourth trade day\b|\btest (?:trade )?day\b|\bthe four trade days\b',W(a)): k[re.sub(r'^20\d\d-\d\d','20..-..',m.group(0).lower())]+=1
print(k)
tds=[i for i,a in C.items() if i not in theirs and re.search(r'(?i)\bfourth trade day\b|\btest (?:trade )?day\b|\b18th\b|17(?:th)? and (?:the )?18(?:th)?\b|[,/] ?-18\b|\band -18\b',W(a))]
print('name it by another word, not caught',len(tds),Counter('reached' if i in reached else 'not reached' for i in tds),'with a figure',sum(bool(figs(W(C[i]))) for i in tds),tds[:30])
print('--- the claim does not name the day but the lines it stands on do')
cache={}
def lines(a):
    p=a.get('source') or ''; q=p.split(':',2)
    if len(q)<3 or q[1]!='markets-data' or not a.get('source_commit'): return None
    k=(q[2],a['source_commit'])
    if k not in cache:
        r=subprocess.run(['git','-C','/home/user/markets-data','show',k[1]+':'+k[0]],capture_output=True); cache[k]=r.stdout.decode('utf8','replace').splitlines() if r.returncode==0 else None
    return cache[k]
on=defaultdict(list);unread=0
for i,a in C.items():
    if i in theirs: continue
    l=lines(a)
    if l is None: unread+=1; continue
    s=l[a['line_start']-1:a['line_end']]; x='\n'.join(s)
    tab=''
    if s and s[0].lstrip().startswith('|'):
        k=a['line_start']-1
        while k>0 and l[k-1].lstrip().startswith('|'): k-=1
        tab=l[k]
    if (R.TEST_DAY.search(x) or R.TEST_DAY.search(tab)) and figs(W(a)): on['table head' if tab and R.TEST_DAY.search(tab) else 'line'].append(i)
print({k:len(v) for k,v in on.items()},'not readable',unread)
for kk,v in on.items(): print(kk,Counter(((C[i]['source'].rsplit('/',1)[-1]),'marked' if i in marked else 'reached, left' if i in reached else 'not reached') for i in v).most_common(25))
# groups of four under a head that names the four trade days
G4=re.compile(r'(?<![\d.,])\d[\d,]*(?:\.\d+)?%?(?:\s*(?:/|\||,|;|and|, and)\s*\d[\d,]*(?:\.\d+)?%?){3}(?![\d.]*\d)')
hd=[i for i in reached-td if any(C[i]['source'].endswith(x) for x in('/EVIDENCE.md','EVIDENCE_COUNTS.md','RESEARCH_PAPER_20261123.md','OPEN_QUESTIONS.md','FURTHER_RESEARCH_LIST.md'))]
g=[i for i in hd if G4.search(DATE.sub(' ',W(C[i])))]
print('head-line documents, reached and not kept for the day',len(hd),'with four figures in a row by any separator',len(g),[(i,i in marked,C[i]['source'].rsplit('/',1)[-1],C[i]['line_start']) for i in g])
rest=json.load(open(O+'/part2_b_ids.json'))['four_in_text']
print('the 12:',[(i,C[i]['statement_kind'],C[i]['source'].rsplit('/',1)[-1],C[i]['line_start'],i in on['line'] or i in on['table head']) for i in rest])
print('--- 4 finer')
st=theirs-marked; ALLD=re.compile(r'20\d\d-\d\d-\d\d|\boct(?:ober)?\.? *\d\d?|\bnov(?:ember)?\.? *\d\d?|20231\d{3}',re.I)
only=set();lst=set()
for i in st:
    for part in((C[i].get('text')or''),(C[i].get('quote')or'')):
        for x in sent(part):
            if R.TEST_DAY.search(x) and figs(x):
                if not ALLD.search(R.TEST_DAY.sub(' ',R._DAY_LIST.sub(lambda m:' ' if not re.search(r'\b(?:0?2|0?3|17)\b',m.group(0)) else m.group(0),x))) : only.add(i)
                if G4.search(DATE.sub(' ',x)): lst.add(i)
print('the day the only date of a sentence with a figure',len(only),'| in that sentence four figures in a row by any separator',len(lst),'| either',len(only|lst))
print('kinds of only|lst',Counter(C[i]['statement_kind'] for i in only|lst),'said by',Counter(C[i].get('said_by') for i in only|lst))
json.dump(dict(only=sorted(only),lst=sorted(lst)),open(O+'/part2_d_ids.json','w'))
