import sys,json,collections; sys.dont_write_bytecode=True
sys.path[:0]=['/home/user/wt/b1015','/home/user/paper-trading-platform']
from pathlib import Path
from tools.decider import closing_pieces as cp
new={c['claim']['claim_key']:c['claim'] for c in cp.claims(Path('/home/user/paper-trading-platform'))}
old=collections.defaultdict(list)
for l in open('/home/user/markets-data/graph/nodes/Claim.jsonl'):
    if 'ticket50' in l or 'line_and_dipole_both_against_at_the_start' in l:
        d=json.loads(l); a=d.get('attrs',{})
        if str(a.get('claim_key','')).startswith('ticket50:entry:'): old[a['claim_key']].append(d)
        elif 'line_and_dipole_both_against' in l: print('OTHER node naming the missing one:',d['id'],a.get('claim_key'),a.get('proposer_run'),str(a.get('text'))[:200])
print('new',len(new),'old',len(old),'revs',collections.Counter(len(v) for v in old.values()),'proposer runs',collections.Counter(v[0]['attrs'].get('proposer_run') for v in old.values()),collections.Counter(v[-1]['attrs'].get('proposer') for v in old.values()))
print('not in graph',sorted(set(new)-set(old))); print('in graph, not new',sorted(set(old)-set(new)))
ch=collections.Counter(); flds=collections.Counter()
for k in sorted(set(new)&set(old)):
    o=old[k][-1]['attrs']['claim_file']; f=[x for x in sorted(set(new[k])|set(o)) if new[k].get(x)!=o.get(x) and x not in('code_commit','artifact_sha256')]
    ch[tuple(f)]+=1
    if not any('rests' in x for x in f): pass
print('changed fields (code commit and hash apart)'); [print(' ',v,k) for k,v in ch.items()]
r=[k for k in new if k in old and new[k]['rests_on']!=old[k][-1]['attrs']['claim_file']['rests_on']]
if r:
    k=r[0]; print(k,new[k]['rests_on'][:1],old[k][-1]['attrs']['claim_file']['rests_on'][:1])
