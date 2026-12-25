import pyarrow.parquet as pq, pyarrow.compute as pc, glob
for d in ('20231002','20231003','20231017'):
    g=glob.glob(f'/home/user/out/rows/{d}/afterwards/research-steps/*.parquet')[0]
    cs=[c for c in pq.read_schema(g).names if c.startswith('standing.peak-lives.')]; T=pq.read_table(g,columns=['step_line.known_received_time_ns','step_line.known_position','step_line.step','step_line.move']+cs)
    kt=T[0].to_numpy()
    for nm in ('begin','high','known'):
        a=T[f'standing.peak-lives.{nm}_received_time_ns'].combine_chunks(); par=pc.list_parent_indices(a).to_numpy(); v=pc.list_flatten(a).fill_null(-1).to_numpy(); w=(v>kt[par]).nonzero()[0]
        print(d,nm,'later',len(w),len(v))
        for i in w[:3]: print({k:x for k,x in T.slice(int(par[i]),1).to_pylist()[0].items()})
    P=glob.glob(f'/home/user/out/rows/{d}/**/peak-lives-{d}*.parquet',recursive=True)[0]; t=pq.read_table(P).to_pydict()
    n=[(i) for i in range(len(t['kind'])) if t['begin_received_time_ns'][i] is not None and t['begin_received_time_ns'][i]>t['known_received_time_ns'][i]]
    print(d,P,'peaks whose begin is later than known',len(n),[{k:t[k][i] for k in t} for i in n[:3]], 'begin later than high',sum(1 for i in range(len(t['kind'])) if t['begin_received_time_ns'][i] and t['begin_received_time_ns'][i]>t['high_received_time_ns'][i]))
