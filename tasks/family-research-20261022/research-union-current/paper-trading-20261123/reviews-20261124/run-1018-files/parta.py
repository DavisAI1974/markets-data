import sys; sys.path.insert(0,'/home/user/wt/b1010')
import numpy as np, pyarrow.parquet as pq, glob, collections, re, json
from tools.kgraph import known_at as ka, signal_packet as sp
R='/home/user/out/rows'
src=sp.PlaneSource('/home/user/planes.git')
for day in ('2023-10-02','2023-10-03','2023-10-17'):
    d=day.replace('-',''); commit,groups,other=sp.plane_catalog(src,day)
    aw=[p for p in other if p.startswith('afterwards/')]; sh=[p for p in other if '/exhaustion-shape-' in p]
    print('==',day,'receipt paths',len(other),'chars',sum(map(len,other)),'under afterwards/',len(aw),'exhaustion-shape pictures',len(sh))
    pt=pq.read_table(f'{R}/{d}/crypto-ng-tick/crypto-ng-tick-program-trades-{d}.parquet').to_pydict()
    n=ok=0; kinds=collections.Counter()
    for p in sh:
        m=re.search(r'-(lead-in|other-side|wait-out)-(up|down)-(short|long|middle)-\d+-trade(\d+)',p)
        if not m: kinds['nomatch']+=1; continue
        k=int(m.group(4)); n+=1; kinds[m.group(1),pt['ended'][k][:60]]+=1; ok+=(pt['side'][k]=='buy')==(m.group(2)=='up')
    print('names that say direction, short/long and ending kind of a numbered trade',n,'direction agrees with stored',ok); print(dict(kinds))
    print(sh[:1],[x for x in sh if 'wait' in x][:1])
    by=collections.Counter()
    for k in ('hump-start','move-first-step','move-second-step','rule-opening'):
        f=glob.glob(f'{R}/{d}/afterwards/**/research-cases-starts-{k}-{d}.parquet',recursive=True)[0]
        t=pq.read_table(f); lay='research-cases-starts-'+k; ins=[c for c,e in ka.resolve(lay,t.schema.names).items() if e['kind']!='afterwards']
        print(k,ins,'price_step values',sorted(set(t['price_step'].to_pylist())))
        s=np.array(t['start_position_on_tape'].to_pylist())
        for num in ('move_number','hump'):
            if num in ins:
                v=np.array(t[num].to_pylist()); kd=t['move_kind'].to_pylist() if 'move_kind' in ins else ['']*len(v)
                for q in dict.fromkeys(kd):
                    i=np.array([x==q for x in kd]); o=np.argsort(s[i],kind='stable'); print('  ',num,q,'first',v[i][o][0],'last',v[i][o][-1],'goes back in tape order',int((np.diff(v[i][o])<0).sum()))
    f=sorted(glob.glob(f'{R}/{d}/afterwards/research-steps/research-steps*-part*.parquet') or glob.glob(f'{R}/{d}/afterwards/research-steps/*.parquet'))
    nm=pq.read_schema(f[0]).names; kk=ka.split('research-steps',nm); inn=sum((kk[x] for x in ('tick','known','moment','end')),[])
    bad=[];c=collections.Counter()
    for x in inn:
        layer,_,col=x.partition('.')
        if layer in ('step_line',): layer='calc-move_steps-facts'
        try: e=ka.resolve(layer,[col])[col]['kind']
        except Exception as ex: e='unresolved:'+layer
        c[e]+=1
        if e in('afterwards','out'): bad.append(x)
    print('research-steps in packet',len(inn),dict(c),'in packet but afterwards/out in their own layer',bad,'names beginning after',[x for x in inn if x.startswith('after')])
    print('steps entry',ka.placing_entry('research-steps')['time'],ka.placing_entry('research-steps')['pos'])
    st=[x for x in inn if x.startswith('standing') or x.startswith('step_line')]; print(st)
    # later-than checks: every in-packet *position*/ *_time_ns int column scalar against the step's own key
    pc=ka.placing_entry('research-steps'); late={}
    for g in f:
        T=pq.read_table(g,columns=[pc['time'],pc['pos']]); kt=T[pc['time']].to_numpy(); kp=T[pc['pos']].to_numpy()
        for x in inn:
            if x in (pc['time'],pc['pos']) or not re.search(r'(position|_ns$|received)',x) or 'since' in x: continue
            ty=pq.read_schema(g).field(x).type
            if str(ty)!='int64': continue
            v=pq.read_table(g,columns=[x])[x].fill_null(-1).to_numpy()
            b=int((v>(kp if 'position' in x else kt)).sum())
            if b and np.median(v)<4*10**18 and 'position' not in x and v.max()<10**18: continue
            if b: late[x]=late.get(x,0)+b
    print('in-packet position/time cells later than the step',late)
