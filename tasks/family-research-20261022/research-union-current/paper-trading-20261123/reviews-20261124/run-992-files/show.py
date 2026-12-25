import csv,collections
C={}
for r in csv.DictReader(open('counts992.csv')): C[r['day'],r['kind'],r['set'],r['direction'],r['exit'],r['side'],r['base']]=(r['with'],r['zero'],r['against'],r['none'],r['one_step_with'],r['one_step_against'])
T={}
for r in csv.DictReader(open('thin992.csv')): T[r['day'],r['kind'],r['set'],r['direction'],r['exit'],r['side'],r['base']]=(r['starts'],r['left'],r['with'],r['zero'],r['against'],r['none'])
G=collections.defaultdict(list)
for r in csv.DictReader(open('guard992.csv')): G[r['day'],r['kind'],r['set'],r['direction'],r['exit'],r['side'],r['base'],r['guard']].append((r['with'],r['zero'],r['against'],r['none']))
D=('20231002','20231003','20231017')
f=lambda v:'/'.join(v[:3]) if v else '-'
