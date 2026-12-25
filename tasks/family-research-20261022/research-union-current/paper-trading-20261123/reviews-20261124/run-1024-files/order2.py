import pyarrow.parquet as pq, itertools
for y in ('20231002','20231003','20231017'):
    t=pq.read_table(f'/home/user/out/rows/{y}/desktop/peak-lives-{y}.parquet',columns=['kind','side','begin_position','high_position','known_position','end_position']).to_pydict()
    k=list(zip(t['kind'],t['side'])); i=0
    for g,v in itertools.groupby(k):
        n=len(list(v)); s=slice(i,i+n)
        def so(c): v=[x for x in t[c][s] if x is not None]; return v==sorted(v)
        if n>50: print(y,g,'from row',i,'rows',n,{c:so(c) for c in ('begin_position','high_position','known_position','end_position')})
        i+=n
    print(t['kind'][:6],t['side'][:6],t['high_position'][:6],t['known_position'][:6])
