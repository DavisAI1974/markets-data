import csv,glob,os,collections,sys
R='/home/user/out/rows'
days=['20231002','20231003','20231017']
bases=sorted({os.path.basename(f).split('order-')[1].rsplit('-',1)[0] for f in glob.glob(f'{R}/20231002/afterwards/combine/research-combine-order-*.csv')})
def load(day,base):
    d=collections.defaultdict(dict)
    for x in csv.DictReader(open(f'{R}/{day}/afterwards/combine/research-combine-order-{base}-{day}.csv')):
        d[(x['length_measure'],x['direction'])][x['reading']]=x
    return d
def laid(base):
    # (found,here,measure,dir,reading) -> Counter(word), block the 32 list
    out=collections.defaultdict(collections.Counter)
    for here in days:
        for f in glob.glob(f'{R}/{here}/afterwards/combine/research-combine-laid-{base}-from-*-on-{here}.csv'):
            for x in csv.DictReader(open(f)):
                if x['block']!='the 32 list': continue
                out[(x['length_measure'],x['direction'],x['reading'])][(x['found_on'],here,x['word'])]+=1
    return out
short=lambda n: n.replace("its condition holds at this tick (the platform's function, this tick and the tick before)","holds").replace('calc-research_columns.','').replace('calc-quote_runs.','').replace('change since the tick before: ','chg ')
for base in bases:
    L={d:load(d,base) for d in days}; LD=laid(base)
    for dr in ('up','down'):
        print(f'\n== base {base} | {dr}')
        for meas in ('ticks','trades','seconds'):
            exc=[next(iter(L[d][(meas,dr)].values()))['exceptions'] for d in days]
            names=set.intersection(*[{k for k,v in L[d][(meas,dr)].items() if v['block'].startswith('1') and int(v['exceptions_moved'])>0} for d in days])
            rows=[]
            for n in names:
                c=[(int(L[d][(meas,dr)][n]['exceptions_moved']),int(L[d][(meas,dr)][n]['place_overall'])) for d in days]
                w=LD.get((meas,dr,n),{})
                pairs=collections.defaultdict(lambda:[0,0,0])
                for (fo,he,word),k in w.items():
                    i=0 if word=='the same way' else 1 if word=='the other way' else 2
                    pairs[(fo,he)][i]+=k
                same=sum(v[0] for v in pairs.values()); oth=sum(v[1] for v in pairs.values()); nol=sum(v[2] for v in pairs.values())
                rows.append((-min(a for a,_ in c),n,c,len(pairs),same,oth,nol))
            rows.sort()
            print(f'  by {meas}: exceptions {"/".join(exc)}'+('' if rows else '   : no 32-list piece moves an exception on all three trade days'))
            for _,n,c,np,same,oth,nol in rows:
                print(f'      {short(n)[:60]:60s} moved {c[0][0]:>3}, {c[1][0]:>3}, {c[2][0]:>3}  overall place {c[0][1]:>3},{c[1][1]:>3},{c[2][1]:>3}  laid over {np} pairs: joint values same {same}, other {oth}, no lean/absent {nol}')
