"""native-episodes and research-steps: the times held as whole seconds inside a line, and the FINALIZE lines; the second-step gaps; long state texts."""
import gzip,json,glob,collections,tarfile,re,sys
import numpy as np, pyarrow.parquet as pq
for y in ('20231002','20231003','20231017'):
    L=[json.loads(l) for l in gzip.open(glob.glob(f'/home/user/out/rows/{y}/native-episodes*')[0],'rt')]
    late=collections.Counter(); ex={}; ph=collections.Counter()
    def walk(o,p,e,s):
        if isinstance(o,dict):
            for k,v in o.items(): walk(v,p+'.'+k,e,s)
        elif isinstance(o,list):
            for v in o: walk(v,p+'[]',e,s)
        elif isinstance(o,(int,float)) and not isinstance(o,bool):
            t=o if 10**18<=o<25*10**17 else o*10**9 if 1.6e9<o<1.8e9 else None
            if t is not None and t>e: late[p]+=1; s.add(p)
    rows=set()
    for i,r in enumerate(L):
        ph[(r['frankie_emission']['phase'],'recognized' if 'birth_recv_ns' in r else r.get('terminal_phase'))]+=1
        s=set(); walk(r,'',r['emitted_at_recv_ns'],s)
        if s: rows.add((i,r['frankie_emission']['phase']))
    print(y,len(L),dict(ph),'lines with a time later than their own writing',sorted(rows),dict(late))
    t=pq.read_table([f for f in glob.glob(f'/home/user/out/rows/{y}/afterwards/**/research-cases-starts-move-second-step*.parquet',recursive=True) if 'move_number' in pq.ParquetFile(f).schema_arrow.names][0],columns=['move_number','start_position_on_tape']).to_pydict()
    s=np.array(t['start_position_on_tape']); run=np.maximum.accumulate(s); n=np.arange(len(s)); a=np.flatnonzero(s<run)
    # at the tick of row a, number of lower-numbered rows whose second step is still to come
    gap=[int((s[:i]>s[i]).sum()) for i in a]; print('  second-step rows',len(s),'rows whose number stands above a lower row still to come',len(a),'how many still to come',dict(collections.Counter(gap)), 'first',[(int(i),int(s[i]),t['move_number'][i]) for i in a[:2]])
    f=[f for f in glob.glob(f'/home/user/out/rows/{y}/afterwards/**/research-cases-starts-rule-opening*.parquet',recursive=True) if 'rule' in pq.ParquetFile(f).schema_arrow.names][0]
    q=pq.read_table(f,columns=['rule','start_position_on_tape']).to_pydict(); p=np.array(q['start_position_on_tape']); r=np.array(q['rule']); b=int(np.argmin(p)); i=np.lexsort((np.arange(len(p)),p))
    print('  rule-opening: rows',len(p),'first four by tick (row number, place, rule)',[(int(j),int(p[j]),r[j]) for j in i[:4]],'first CL17',[(int(j),int(p[j])) for j in i if r[j]=='CL17'][:1])
sys.path.insert(0,'/home/user/wt/b1020'); from tools.kgraph import signal_packet as sp
src=sp.PlaneSource('/home/user/planes.git')
for day,mom,pos in (('2023-10-02',1696199400005347961,7438),('2023-10-02',1696201106451754059,9679)):
    c,g,o=sp.plane_catalog(src,day)
    for k in ('research-cases-starts-rule-opening','research-cases-starts-move-second-step','peak-lives','research-moves'):
        lay=sp.plane_layer(src,c,k,g[k]); m=lay.placed_mask(mom,pos); idx=np.flatnonzero(m); o_=np.lexsort((lay.pos[idx] if lay.pos is not None else idx,idx,lay.known[idx])); n=int(idx[o_[-1]]); print('packet line at',mom,k,'rows placed',len(idx),'newest row number',n,'highest',int(idx.max()),{a:b for a,b in list(lay.row(n).items())[:6]})
for y in ('20231002','20231003','20231017'):
    v=pq.read_table(f'/home/user/out/rows/{y}/desktop/peak-lives-{y}.parquet',columns=['known_position']).column(0).to_pylist(); v=[x for x in v if x is not None]; print(y,'peak-lives in the order of known place',v==sorted(v))
tf=tarfile.open(glob.glob('/home/user/markets-data/tasks/family-research-20261022/research-union-current/paper-trading-20261123/trials-20261129/*89be2*/decider-mailbox.tar.gz')[0],'r|gz')
c=collections.Counter(); qn=collections.Counter(); mx=0
sys.path.insert(0,'/home/user/wt/b1020'); from tools.kgraph import signal_packet as sp
for m in tf:
    if not m.name.endswith('/question.json'): continue
    st=json.load(tf.extractfile(m))['state']; hit=0
    for name,v in sp.state_layer_list(st):
        for path,val in sp._leaves(v):
            n=len(json.dumps(val,sort_keys=True,ensure_ascii=False))
            if n>sp.ROW_CHARS: c[(name,re.sub(r'\d+','N',path))]+=1; hit+=1; mx=max(mx,n)
    qn[hit]+=1
print('state values the 400 cuts in the text: by question count',dict(qn),'longest',mx,c.most_common(12))
