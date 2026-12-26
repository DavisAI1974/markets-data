"""Reviewer 1024: count on the stored files. For every layer an entry places in the packet: every in-packet column whose cells are
instants (int in the epoch range, timestamps, or Eastern/ISO text) or tape positions (name holds 'position'), lists too; how many
eligible rows hold a value later than the row's own known-at; negative since/lag; and row numbers whose lower row is known later."""
import sys, os, json, re, gzip, resource
sys.path.insert(0,'/home/user/wt/b1020')
import numpy as np, pyarrow as pa, pyarrow.parquet as pq, pyarrow.compute as pc
from tools.kgraph import known_at as ka, signal_packet as sp
import datetime as dt
day=sys.argv[1]; ymd=day.replace('-',''); root=f'/home/user/out/rows/{ymd}'
class Disk(sp.PlaneSource):
    def blob(self, commit, path): return open(f'{root}/{path}','rb').read()
src=Disk('/home/user/planes.git')
commit,groups,_=sp.plane_catalog(src,day)
rp=sp.rows_plane(src,commit)
out=open(f'/home/user/out/r1024/sweepB-{ymd}.jsonl','w')
LO,HI=sp.EPOCH_LO,sp.EPOCH_HI
def leaves(name,arr):
    """(name, flat values array, parent row index)"""
    if isinstance(arr,pa.ChunkedArray): arr=arr.combine_chunks()
    if isinstance(arr,pa.ChunkedArray): arr=pa.concat_arrays(arr.chunks)
    st=[(name,arr,np.arange(len(arr)))]
    while st:
        n,a,par=st.pop()
        if pa.types.is_dictionary(a.type): a=a.dictionary_decode()
        if pa.types.is_list(a.type) or pa.types.is_large_list(a.type):
            pi=pc.list_parent_indices(a).to_numpy(); st.append((n+'[]',pc.list_flatten(a),par[pi]))
        elif pa.types.is_struct(a.type):
            for i in range(a.type.num_fields): st.append((n+'.'+a.type.field(i).name,pc.struct_field(a,[i]),par))
        else: yield n,a,par
ET=sp.ET
def parse_text(s):
    try: 
        t=dt.datetime.fromisoformat(s)
    except ValueError: return None
    if t.tzinfo is None: t=t.replace(tzinfo=ET)
    return int(t.timestamp())*10**9
only=sys.argv[2:] 
for key in sorted(groups):
    if only and key not in only: continue
    if ka.placing_entry(key) is None: continue
    paths=groups[key]
    if not all(p.endswith(('.parquet','.jsonl.gz')) for p in paths):
        out.write(json.dumps(dict(layer=key,unread=paths))+'\n'); continue
    lay=sp.PlaneLayer(src,commit,key,paths,rp)
    known,elig=lay.known,lay.eligible
    pos=lay.pos.astype(np.int64) if lay.pos is not None else np.searchsorted(rp.recv,known,side='right')-1  # last stored row at/before
    posname='own' if lay.pos is not None else 'last row at or before the known time'
    if lay.pos is None: pos=rp.pos[np.clip(pos,0,rp.n-1)]
    n_=lay.known; above=int((elig&(np.maximum.accumulate(np.where(elig,n_,0))>n_)).sum())
    moved=lay.stored is not None
    if moved:                       # back to the stored file's order, in which the cells are read below
        inv=lay.stored
        def back(a): b=np.empty_like(a); b[inv]=a; return b
        known,elig,pos=back(known),back(elig),back(pos)
        assert sorted(inv.tolist())==list(range(lay.n))
    res={}; seen=[]; other_types={}
    def add(n,kind,vals,par,ref,off):
        r=par+off; m=elig[r]; v=vals[m]; rr=r[m]
        late=v>ref[rr]
        e=res.setdefault(n+'|'+kind,dict(cells=0,late=0,rows=set(),max_after=0,ex=[]))
        e['cells']+=int(m.sum()); e['late']+=int(late.sum())
        if late.any():
            lr=rr[late]; e['rows'].update(np.unique(lr)[:200000].tolist())
            d=(v[late]-ref[lr]); e['max_after']=max(e['max_after'],int(d.max()))
            if len(e['ex'])<4: e['ex']+= [[int(a),int(b)] for a,b in zip(lr[:4],d[:4])]
    def one(tab,off):
        for c in tab.column_names:
            for n,a,par in leaves(c,tab.column(c)):
                t=a.type
                ok=pc.is_valid(a).to_numpy(zero_copy_only=False)
                if not ok.any(): continue
                if pa.types.is_integer(t) or pa.types.is_floating(t) or pa.types.is_timestamp(t):
                    v=a.filter(pa.array(ok))
                    if pa.types.is_timestamp(t): v=v.cast(pa.timestamp('ns')).cast(pa.int64())
                    v=v.to_numpy(zero_copy_only=False)
                    if v.dtype.kind=='f':
                        f=np.isfinite(v); p=par[ok][f]; v=v[f]
                    else: p=par[ok]
                    v=v.astype(np.float64) if v.dtype.kind=='f' else v.astype(np.int64)
                    big=(v>=LO)&(v<HI)
                    if big.any(): add(n,'time' if v.dtype.kind=='i' else 'time-float',v[big].astype(np.int64),p[big],known,off)
                    elif any('position' in x and not re.search('count|kept',x) for x in n.replace('[]','').split('.')) or ('position' in n and not re.search('count|kept',n)): add(n,'position',v.astype(np.int64),p,pos,off)
                    if re.search('since|age|lag|ago|rested|_to_|length',n) and (v<0).any():
                        m=elig[p+off]&(v<0)
                        if m.any(): 
                            e=res.setdefault(n+'|negative',dict(cells=0,late=0,rows=set(),max_after=0,ex=[])); e['cells']+=int(m.sum()); e['late']+=int(m.sum())
                            e['rows'].update((p[m]+off)[:200000].tolist()); e['ex']+= [[int(x+off),float(y)] for x,y in zip(p[m][:3],v[m][:3])]
                elif pa.types.is_string(t) or pa.types.is_large_string(t):
                    s=a.filter(pa.array(ok)); p=par[ok]
                    u=pc.unique(s).to_pylist() if len(s) else []
                    if u and re.match(r'20\d\d-\d\d-\d\d[T ]\d\d:\d\d',str(u[0])):
                        mp={x:parse_text(x) for x in u}; v=np.array([mp[x] if mp[x] is not None else -1 for x in s.to_pylist()],dtype=np.int64)
                        add(n,'text-time',v,p,known,off)
                    elif u and re.search(r'_et$|eastern|time',n): seen.append((n,u[0]))
                elif not pa.types.is_boolean(t) and not pa.types.is_null(t): other_types[n]=str(t)
    off=0
    if lay.docs is not None:
        tab=pa.Table.from_pylist([{c:d.get(c) for c in lay.columns} for d in lay.docs]); one(tab,0)
    else:
        for p in paths:
            f=pq.ParquetFile(f'{root}/{p}')
            for b in range(0,len(lay.columns),24): one(f.read(columns=lay.columns[b:b+24]),off)
            off+=f.metadata.num_rows
    # a row number that stands above a row not yet known
    rec=dict(layer=key,renumbered=moved,all_rows_mapped=True,rows=lay.n,eligible=int(elig.sum()),packet_columns=len(lay.columns),pos=posname,kind=lay.entry['kind'],strict=lay.entry['strict'],
      time_columns=sum(k.endswith('|time') for k in res),position_columns=sum(k.endswith('|position') for k in res),text_time=[k for k in res if 'text-time' in k],
      late={k:dict(cells=e['cells'],late=e['late'],rows=len(e['rows']),max_after=e['max_after'],ex=e['ex'][:4]) for k,e in res.items() if e['late']},
      checked=sorted(res),unparsed_text=seen[:6],other_types=other_types,row_numbers_above_a_later_known_row=above)
    out.write(json.dumps(rec)+'\n'); out.flush()
    print(key,'renumbered' if moved else 'as stored',rec['rows'],rec['eligible'],'t',rec['time_columns'],'p',rec['position_columns'],'txt',len(rec['text_time']),'above',above,'LATE',{k:(v['late'],v['rows'],v['max_after']) for k,v in rec['late'].items()},seen[:2],flush=True)
    del lay
