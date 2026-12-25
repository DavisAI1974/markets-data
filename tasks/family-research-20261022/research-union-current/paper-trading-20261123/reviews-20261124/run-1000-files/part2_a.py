"""read-only: the marks as `due` at 1c4e2fd gives them; every rule below is this script's own unless it says 'theirs'."""
import sys,json,re,pickle
from collections import Counter
from pathlib import Path
O='/home/user/out/r1000'; sys.path.insert(0,O+'/code')
from tools.kgraph import research_home as R, extract as X
from tools.kgraph.store import GraphStore
from tools.kgraph.sources import source_node
D='/home/user/markets-data'
st=GraphStore(D); dirs=X.repo_dirs(st.data_root,'/home/user/Markets','/home/user/paper-trading-platform')
d=R.due(st,dirs); C={c['id']:c['attrs'] for c in st.nodes('Claim')}
pickle.dump((d,C),open(O+'/due2.pkl','wb'))
print('marks',len(d['marks']),d['documents'],Counter(m.get('kept_for') for m in d['marks']),'left',Counter(x['left_for'] for x in d['left']))
h=source_node('markets-data',Path(D),R.HOME); print('home commit',h['attrs']['commit'][:10],'claims read at it',R._home_read(st,h),'claims on it at all',Counter((a.get('source_commit') or '')[:8] for a in C.values() if a.get('source')==h['id']))
print('kept now',len(R.kept(st)))
T=(Path(D)/R.HOME).read_text()
num=re.compile(r'\d[\d,]*(?:\.\d+)?')
def toks(s): return [t.rstrip(',').replace(',','') for t in num.findall(s)]
H=set(toks(T)); Hc=set(toks(re.sub(r'(?<=\d)[,\s]\s*(?=\d)','',T)))
W=lambda a:(a.get('text') or '')+' \n '+(a.get('quote') or '')
print('--- 2: marks read in the one file, own rule: every number token of 2+ digits, nothing taken out')
bad=Counter()
for m in d['marks']:
    if m.get('kept_for'): continue
    s=W(C[m['claim']]); miss=[t for t in toks(s) if len(t.replace('.',''))>1 and t not in H]
    if miss:
        ctx=[re.findall(r'.{0,8}'+re.escape(x)+r'.{0,6}',s.replace(',',''))[:1] for x in dict.fromkeys(miss)]
        print('  ',m['claim'],list(dict.fromkeys(miss)),ctx)
    one=[t for t in toks(s) if len(t)==1 and t not in H]
    if one: bad['one-digit absent']+=1
    # signed figures
    for t in re.findall(r'(?<![\w\d.,-])-\d[\d,]*(?:\.\d+)?',s):
        if t.replace(',','') not in T.replace(',',''): bad['negative not in file with its sign']+=1; print('  sign',m['claim'],t)
print(bad)
only_small=0
for m in d['marks']:
    if m.get('kept_for'): continue
    f=R.figures(W(C[m['claim']]))
    if all(len(x)<=2 for x in f): only_small+=1
print('marks whose every figure is of exactly two digits (a digit match with little to tell)',only_small)
# per-entry: decision marks whose figures all stand in the entry named, not only anywhere in the file
ent={};cur=None
for l in T.splitlines():
    k=re.match(r'^- ([A-Z]+-\d+)\b',l)
    if k: cur=k.group(1)
    elif l.startswith('#'): cur=None
    if cur: ent.setdefault(cur,[]).append(l)
inent=notent=0;ne=[]
for m in d['marks']:
    if m.get('kept_for') or not m['entries']: continue
    f=set(R.figures(W(C[m['claim']]))); h2=set().union(*[set(toks('\n'.join(ent.get(e,[])))) for e in m['entries']])
    if f<=h2: inent+=1
    else: notent+=1; ne.append(m['claim'])
print('decisions-file marks with every figure in the entry they name',inent,'elsewhere in the file only',notent)
print('--- the 44')
flat=re.sub(r'\s+',' ',T)
for x in d['left']:
    if x['left_for']!='figures_owed': continue
    r=[]
    for f in x['figures_not_found']:
        where='token' if f in H else 'joined' if f in Hc else ''
        sub=[flat[max(0,k.start()-10):k.end()+10] for k in re.finditer(re.escape(f),flat.replace(',',''))][:1]
        noc=re.search(re.escape(f),flat.replace(',',''))
        r.append((f,where, flat.replace(',','')[max(0,noc.start()-12):noc.end()+8] if noc else 'ABSENT'))
    s=W(C[x['claim']])
    print(x['claim'],x['document'].rsplit('/',1)[-1][:12],x['entries'],'of',len(R.figures(s)),r)
