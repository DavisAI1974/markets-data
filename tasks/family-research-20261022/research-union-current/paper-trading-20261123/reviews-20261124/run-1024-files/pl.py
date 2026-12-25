import sys; sys.path.insert(0,'/home/user/wt/b1020')
import numpy as np, pyarrow.parquet as pq, glob, json, collections
for ymd in ('20231002','20231003','20231017'):
    root=f'/home/user/out/rows/{ymd}'
    recv=np.concatenate([pq.read_table(f,columns=['received_time_ns']).column(0).to_numpy() for f in sorted(glob.glob(root+'/rows-*.parquet'))])
    pos=np.concatenate([pq.read_table(f,columns=['position_on_tape']).column(0).to_numpy() for f in sorted(glob.glob(root+'/rows-*.parquet'))])
    rl=np.concatenate([np.array(pq.read_table(f,columns=['row_label']).column(0).to_pylist())=='trade day' for f in sorted(glob.glob(root+'/rows-*.parquet'))])
    t=pq.read_table(sorted(glob.glob(root+'/**/peak-lives*.parquet',recursive=True))[0]); print(ymd,t.num_rows,[(f.name,str(f.type)) for f in t.schema][:16])
    ix=lambda p: np.searchsorted(pos,p)
    d={c:t.column(c).to_pylist() for c in t.column_names}
    n=t.num_rows; out=collections.Counter(); ex=[]
    for i in range(n):
        k,e=d['known_received_time_ns'][i],d['end_received_time_ns'][i]
        if k is None or e is None: out['no time']+=1; continue
        placed=max(k,e)
        true=0
        for c in ('begin','high','known','end'):
            p=d[c+'_position'][i]
            if p is None or p!=p: continue
            j=ix(int(p)); tr=int(recv[j]); true=max(true,tr)
            if tr!=d[c+'_received_time_ns'][i]: out['stored '+c+' time differs from the tape'] +=1; out['max diff '+c]=max(out['max diff '+c],abs(tr-d[c+'_received_time_ns'][i]))
        lastp=max(int(d[c+'_position'][i]) for c in ('begin','high','known','end') if d[c+'_position'][i] is not None)
        # first tick handed this row: strict, first tick with recv > placed
        f=int(np.searchsorted(recv,placed,side='right'))
        if f<len(recv):
            late_t=true-int(recv[f]); 
            if int(pos[f])<lastp: 
                out['handed at a tick whose place is before the row own last place']+=1
                out['of these: first such tick earlier ns than the true time']+= late_t>0
                out['of these: same ns']+= late_t==0
                # number of ticks affected
                out['ticks']+=int(ix(lastp)-f)
                if len(ex)<3: ex.append((i,placed,true,int(recv[f]),int(pos[f]),lastp))
    print(dict(out),ex)
    # research-steps
    fs=sorted(glob.glob(root+'/afterwards/research-steps/research-steps-2*.parquet')) or [f for f in glob.glob(root+'/afterwards/research-steps/*.parquet')]
    s=pq.read_table(fs,columns=['step_line.known_position','step_line.known_received_time_ns','peak-lives.end_position','peak-lives.end_received_time_ns','peak-lives.known_received_time_ns'])
    bad=0; rows=set(); show=[]; same=collections.Counter(); where=collections.Counter()
    for i,r in enumerate(s.to_pylist()):
        for p,e in zip(r['peak-lives.end_position'] or [], r['peak-lives.end_received_time_ns'] or []):
            if p is not None and int(p)>r['step_line.known_position']:
                bad+=1; rows.add(i); same[int(recv[ix(int(p))])-r['step_line.known_received_time_ns']]+=1; where[int(p)-r['step_line.known_position']]+=1
                if len(show)<3: show.append((i,r['step_line.known_position'],r['step_line.known_received_time_ns'],int(p),e,int(recv[ix(int(p))])))
    print('research-steps',[f.split('/')[-1] for f in fs],s.num_rows,'cells',bad,'rows',len(rows),'true ns after the step',dict(same),'places after',dict(where))
    # facts: rows made later than their stamp
    q=pq.read_table(glob.glob(root+'/dipole-peaks-facts*.parquet'))
    kn=q.column('known_received_time_ns').to_numpy(); rc=np.array([x if x is not None else -1 for x in q.column('native_recognized_ns').to_pylist()],dtype=np.int64); br=np.array([x if x is not None else -1 for x in q.column('native_birth_ns').to_pylist()],dtype=np.int64); w=np.array([x if x is not None else -1 for x in q.column('native_line_written_ns').to_pylist()],dtype=np.int64)
    fact=q.column('fact').to_pylist(); kp=q.column('known_position').to_numpy()
    L=np.flatnonzero(rc>kn); print('facts rows',q.num_rows,'recognized later than known',L.tolist(),[fact[i] for i in L],'birth later',int((br>kn).sum()),'written later',int((w>kn).sum()),'rows with no recognized',int((rc<0).sum()),'kp',kp[L].tolist(),'last trade-day place',int(pos[rl][-1]))
    print(' phases',collections.Counter(x for x in q.column('native_terminal_phase').to_pylist() if x), 'recognised second not over at the row', int(((rc>=0)&(rc+10**9>kn)).sum()))
    pk=pq.read_table(sorted(f for f in glob.glob(root+'/dipole-peaks-2*.parquet')) ,columns=['position_on_tape','dipole_peak_facts_known']); m=pk.column(0).to_numpy()==int(pos[rl][-1]); print(' dipole_peak_facts_known at the last tick',pk.column(1).to_numpy()[m].tolist())
