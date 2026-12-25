"""read-only; prints ids and counts only for a claim that names the test trade day"""
import re,pickle,json
from collections import Counter
from pathlib import Path
O='/home/user/out/r1000'; import sys; sys.path.insert(0,O+'/code')
from tools.kgraph import research_home as R
d,C=pickle.load(open(O+'/due2.pkl','rb'))
W=lambda a:(a.get('text') or '')+' \n '+(a.get('quote') or '')
T=(Path('/home/user/markets-data')/R.HOME).read_text()
out={}
# ---- own forms of the day, wider than theirs
M=r'(?:oct(?:ober)?\.?)'
OWN=re.compile(rf'2023[-/. ]?10[-/. ]?18|(?<!\d)10[-/]18(?!\d)|(?<!\d)18[-/]10(?!\d)|\b{M}[\s-]*(?:the )?18(?:th)?(?!\d)|\b18(?:th)?(?: of)?[\s-]+{M}|\bthe 18th\b|\b(?:{M}\s+|2023-10-)\d\d?(?:th|nd|rd)?(?:[\s,/&-]|and|to|through|10|\b0?2\b|\b0?3\b|17)*?-?18(?:th)?(?![\d,.]*\d)|-18\b(?=[^\d]|$)',re.I)
strict=re.compile(rf'2023[-/. ]?10[-/. ]?18|(?<!\d)10[-/]18(?!\d)|\b{M}[\s-]*(?:the )?18(?:th)?(?!\d)|\b18(?:th)?(?: of)?[\s-]+{M}|\bthe 18th\b',re.I)
marked={m['claim'] for m in d['marks']}; td={m['claim'] for m in d['marks'] if m.get('kept_for')}
reached={x['claim'] for k in('marks','left') for x in d[k]}
theirs={i for i,a in C.items() if R.TEST_DAY.search(W(a))}
mine={i for i,a in C.items() if strict.search(W(a))}
print('name the day: theirs',len(theirs),'mine strict',len(mine),'mine not theirs',sorted(mine-theirs),'theirs not mine',len(theirs-mine),sorted(theirs-mine)[:40])
print('mine wide, not theirs',[i for i,a in C.items() if OWN.search(W(a)) and i not in theirs][:40])
# other fields of a claim that name it and are written in a text
allf=[i for i,a in C.items() if i not in theirs and strict.search(json.dumps({k:v for k,v in a.items() if k not in('source','text','quote')},ensure_ascii=False))]
print('name it only in another field',len(allf),allf[:10])
# ---- own figure facts
DATE=re.compile(rf'20\d\d-\d\d-\d\d(?:\s*(?:,|/|and|&|\|)\s*-?\d\d(?![\d,.]*\d))*|\b20\d{{6}}\b|\b{M}\s*\d\d?(?:st|nd|rd|th)?(?:\s*(?:, and|,|/|and|&|\|)\s*(?:{M}\s*)?-?(?:0?2|0?3|16|17|18)(?:th|nd|rd)?(?![\d.,]*\d))*|(?<!\d)10[-/]\d\d(?!\d)|\b(?:January|February|March|April|May|June|July|August|September|November|December|Jan|Feb|Mar|Apr|Jun|Jul|Aug|Sep|Nov|Dec)\.? \d\d?\b|-(?:02|03|17|18)\b|\bthe (?:2nd|3rd|17th|18th)\b|\b(?:2023|2026)\b',re.I)
OUT=re.compile(r'\b\d{1,2}(?::\d\d)+(?:\.\d+)?|\b(?:runs?|lines?|tickets?|sessions?|section|step|stage|reviewer|builder|auditor)[ :-]+[\dL][\d,.]*(?:\s*(?:,|and|to|-)\s*\d+)*|\bL\d+(?:-\d+)?|\b[A-Z]{1,5}-?\d{1,3}[a-z]?\b|\b(?=[0-9a-f]*[a-f])(?=[0-9a-f]*\d)[0-9a-f]{7,40}\b')
NUM=re.compile(r'(?<![A-Za-z_\d.])\d[\d,]*(?:\.\d+)?')
def figs(s,least=2):
    s=OUT.sub(' ',DATE.sub(' ',s)); return [f for f in (x.rstrip(',.').replace(',','') for x in NUM.findall(s)) if len(f.replace('.',''))>=least]
def sent(s): return re.split(r'(?<=[.;!?])\s+(?=[A-Z("`*0-9])|\n',s)
FOUR=re.compile(r'(?<![\d/.,])(?<!/ )\d[\d,]*(?:\.\d+)?%?(?:\s*/\s*\d[\d,]*(?:\.\d+)?%?){3}(?!\s*/\s*\d)(?!\d)')
def four(s): 
    return [m.group(0) for m in FOUR.finditer(DATE.sub(lambda m:' '*len(m.group(0)),s))]
def facts(i):
    s=W(C[i]); same=False
    for part in ((C[i].get('text') or ''),(C[i].get('quote') or '')):
        for x in sent(part):
            if R.TEST_DAY.search(x) and figs(x): same=True
    return bool(figs(s)),bool(figs(s,1)),same,bool(four(s))
print('--- 3: the',len(td),'kept out for the day')
c=Counter();nofig=[]
UNSEEN=re.compile(r'unseen|not (?:been )?(?:opened|read|fetched|seen|used|run|built|touched|copied)|never|untouched|held out|held back|stays|until he says|kept (?:out|apart)|reserved|not to be',re.I)
for i in td:
    f=facts(i); c['has figure 2+ digits' if f[0] else 'one-digit figure only' if f[1] else 'no figure at all beside a date']+=1
    c['theirs: other figure' if R.test_day_facts(W(C[i]))[0] else 'theirs: none']+=1
    if not f[0]: nofig.append((i,C[i]['statement_kind'],f[1],bool(UNSEEN.search(W(C[i]))),(C[i]['source'] or '').rsplit('/',1)[-1],'figs theirs' if R.figures(W(C[i])) else ''))
    c['same sentence' if f[2] else 'not same sentence']+=1; c['four' if f[3] else 'nofour']+=1
print(c); print('no 2+ digit figure by document',Counter((x[4],x[1],x[2],x[3]) for x in nofig)); print([x[0] for x in nofig])
print('kept out, names it as the rule/unseen words',[ (i,C[i]['statement_kind']) for i in td if UNSEEN.search(W(C[i]))][:60], sum(bool(UNSEEN.search(W(C[i]))) for i in td))
print('--- four slash-separated figures')
fourall={i for i,a in C.items() if four((a.get('text') or ''))or four(a.get('quote') or '')}
print('in the graph',len(fourall),'of them name the day',len(fourall&theirs),'reached by the rules',len(fourall&reached),'kept out for the day',len(fourall&td),'kept out as results',len(fourall&(marked-td)))
print('reached, not kept for the day:',[(i,'marked' if i in marked else 'left',C[i]['statement_kind'],C[i]['source'].rsplit('/',1)[-1],C[i].get('said_by')) for i in fourall&reached-td])
rest=fourall-marked; print('in a text',len(rest),Counter((C[i].get('source') or 'none').rsplit('/',1)[-1] for i in rest))
out['four_in_text']=sorted(rest); out['nofig']=sorted(x[0] for x in nofig)
print('--- 4: name it and stay')
st=theirs-marked; g={x['claim']:'left '+x['left_for'] for x in d['left']}; g.update({x['claim']:'not located' for x in d['not_located']})
print(len(st),Counter(g.get(i,'not reached') for i in st))
th=[l.split(' | ') for l in open('/home/user/markets-data/tasks/family-research-20261022/research-union-current/paper-trading-20261123/builder-20261124/RUN_995_claims-naming-the-test-day-still-in-a-text.txt') if l.startswith('claim:')]
print('same ids as the list',{x[0] for x in th}==st)
a={x[0] for x in th if 'yes' in x[4]}; b={x[0] for x in th if 'yes' in x[5]}
RD=re.compile(r'2023-10-(?:02|03|17)|\boct(?:ober)?\.? *(?:0?2|0?3|17)(?!\d)|2023100[23]|20231017|(?<!\d)10-(?:02|03|17)(?!\d)',re.I)
F={i:facts(i) for i in st}
A={i for i in st if F[i][0]}; S={i for i in st if F[i][2]}; Q={i for i in st if F[i][3]}; B={i for i in st if RD.search(W(C[i]))}
print('theirs other figure',len(a),'mine',len(A),'theirs only',sorted(a-A),'mine only',sorted(A-a))
print('theirs beside',len(b),'mine names a research trade day anywhere',len(B),'theirs only',sorted(b-B),'mine only',len(B-b))
print('four slash figures',len(Q),sorted(Q))
print('a figure in the same sentence as the day',len(S),'of them no research trade day in that claim',len(S-B))
print('same sentence or four',len(S|Q)); print('kinds',Counter(C[i]['statement_kind'] for i in S|Q)); print('group',Counter(g.get(i,'not reached') for i in S|Q)); print('src',Counter((C[i].get('source')or'none').rsplit('/',1)[-1] for i in S|Q).most_common())
out.update(same=sorted(S),four=sorted(Q),other=sorted(A),theirs_other=sorted(a),B=sorted(B),theirs_beside=sorted(b))
json.dump(out,open(O+'/part2_b_ids.json','w'))
print('--- 2 extra: marks not test day whose figures share no one line/entry')
paras=T.split('\n'); LS=[set(R.figures(l)) for l in paras]
nol=[]
for m in d['marks']:
    if m.get('kept_for'): continue
    f=set(R.figures(W(C[m['claim']])))
    if not any(f<=s for s in LS): nol.append(m['claim'])
print('no single line of the one file holds all its figures',len(nol),'of',len(marked)-len(td)); json.dump(nol,open(O+'/noline.json','w'))
print('0.2 in file', '0.2' in {x for s in LS for x in s})
