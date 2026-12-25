import sys; sys.path.insert(0,'/home/user/wt/b1010')
import numpy as np, pyarrow.parquet as pq, pyarrow.compute as pc, glob, collections, re, os
from tools.kgraph import known_at as ka, signal_packet as sp
R='/home/user/out/rows'
for d in ('20231002','20231003','20231017'):
    print('==',d)
    G=collections.defaultdict(list)
    for r,_,fs in os.walk(f'{R}/{d}'):
        for f in fs:
            if f.endswith('.parquet'): G[sp.plane_key(f)].append(os.path.join(r,f))
    dif=[k for k,p in G.items() if len({tuple(pq.read_schema(x).names) for x in p})>1]; two=[k for k,p in G.items() if len({os.path.dirname(x) for x in p})>1]
    print('parquet layers',len(G),'parts with different columns',dif,'one key from two folders',two)
    tot=collections.Counter()
    for k,p in G.items():
        if ka.placing_entry(k) is None: tot[k]=sum(pq.ParquetFile(x).metadata.num_rows for x in p)
    print('afterwards/out-only parquet layers named with their whole-day row count in the foot',len(tot),[(k,v) for k,v in tot.items() if k.startswith('ends-starts-')][:6], tot.get('crypto-ng-tick-program-trades'))
    f=sorted(glob.glob(f'{R}/{d}/afterwards/research-steps/*.parquet'))
    n=c=c2=0
    for g in f:
        t=pq.read_table(g,columns=['step_line.fact','step_line.steps_in_all','step_line.given_back','standing.calc-move_steps-facts.fact','standing.calc-move_steps-facts.steps_in_all','step_line.known_position','standing.calc-move_steps-facts.known_position','standing.calc-move_steps-facts.move_start_position','standing.calc-move_steps-facts.move','step_line.move','step_line.move_start_position'])
        n+=t.num_rows; c+=t.num_rows-t['step_line.steps_in_all'].null_count; c2+=t.num_rows-t['step_line.given_back'].null_count
    print('step lines',n,'steps_in_all filled',c,'given_back filled',c2)
    print('standing types',{str(pq.read_schema(f[0]).field(x).type) for x in pq.read_schema(f[0]).names if x.startswith('standing')})
    # list cells
    g=f[0]; sc=pq.read_schema(g); inn=[x for x in sc.names if ka.resolve('research-steps',[x])[x]['kind']!='afterwards' and str(sc.field(x).type).startswith('list') and re.search(r'(position|_ns$)',x) and 'since' not in x and 'int64' in str(sc.field(x).type)]
    K=pq.read_table(g,columns=['step_line.known_received_time_ns','step_line.known_position']); kt=K[0].to_numpy();kp=K[1].to_numpy(); late={}
    for x in inn:
        a=pq.read_table(g,columns=[x])[x].combine_chunks(); par=pc.list_parent_indices(a).to_numpy(); v=pc.list_flatten(a).fill_null(-1).to_numpy()
        isT=len(v) and v.max()>10**18
        if not isT and 'position' not in x: continue
        b=int((v>(kt[par] if isT else kp[par])).sum()); 
        if b: late[x]=b
    print('list columns with a place or time looked at',len(inn),'cells later than the step (part000)',late)
    # starts
    q=sorted(glob.glob(f'{R}/{d}/calc-quote_runs-facts-{d}-part*.parquet')); ql=[pq.read_table(x,columns=['known_position','fact','quote','direction']) for x in q]
    S=collections.defaultdict(dict)
    for t in ql:
        for p,a,b,e in zip(*[t[c].to_pylist() for c in t.column_names]):
            if a=='run started': S['run of the '+b][p]=e
    for x in sorted(glob.glob(f'{R}/{d}/calc-leg_peaks-facts-{d}-part*.parquet')):
        t=pq.read_table(x,columns=['known_position','fact','direction'])
        for p,a,e in zip(*[t[c].to_pylist() for c in t.column_names]):
            if a=='leg started': S['trade leg'][p]=e
    t=pq.read_table(glob.glob(f'{R}/{d}/afterwards/**/research-cases-starts-move-first-step-{d}.parquet',recursive=True)[0],columns=['move_kind','start_position_on_tape','direction','move_number'])
    M=collections.defaultdict(dict)
    for k,p,e in zip(t[0].to_pylist(),t[1].to_pylist(),t[2].to_pylist()): M[k][p]=e
    for k in M: print(k,'starts in the table',len(M[k]),'runs/legs started on the facts',len(S[k]),'in facts not in table',len(set(S[k])-set(M[k])),'reverse',len(set(M[k])-set(S[k])),'direction differs',sum(M[k][p]!=S[k].get(p) for p in M[k]))
    t=pq.read_table(glob.glob(f'{R}/{d}/afterwards/**/research-cases-starts-hump-start-{d}.parquet',recursive=True)[0],columns=['cell_ex']); print('hump-start cell_ex',collections.Counter(t[0].to_pylist()))
