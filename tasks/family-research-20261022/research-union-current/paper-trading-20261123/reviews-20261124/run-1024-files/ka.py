import numpy as np, pyarrow.parquet as pq, glob, json, math
for y in ('20231002','20231003','20231017'):
    root=f'/home/user/out/rows/{y}'; P=[];R=[]
    for f in sorted(glob.glob(root+'/rows-*.parquet')):
        t=pq.read_table(f,columns=['position_on_tape','received_time_ns','row_label']); k=np.array(t.column(2).to_pylist())=='trade day'
        P.append(t.column(0).to_numpy()[k]);R.append(t.column(1).to_numpy()[k])
    P=np.concatenate(P);R=np.concatenate(R)
    d=pq.read_table(glob.glob(root+'/desktop/peak-lives-*.parquet')[0]).to_pydict(); n=refuse=rest=0; off={'begin':0,'end':0}; mx=0
    for i in range(len(d['kind'])):
        kp,ep=d['known_position'][i],d['end_position'][i]
        if kp is None or ep is None or kp!=kp or ep!=ep: continue
        p=int(max(kp,ep)); j=np.searchsorted(P,p)
        if j>=len(P) or P[j]!=p: continue
        n+=1; m=int(R[j])
        for c in ('begin','end'):
            if d[c+'_received_time_ns'][i] is None: continue
            v=int(d[c+'_received_time_ns'][i]); off[c]+= v%256!=0
            if v>m: rest+=1; mx=max(mx,v-m); refuse+= float(v)>float(m)
        refuse+= int(d['high_received_time_ns'][i] or 0)>m or int(d['known_received_time_ns'][i] or 0)>m
    print(y,'placed',n,'stored later than own tick',rest,'max',mx,'still refused',refuse,'stored values not on the 256 grid',off,'spacing',math.ulp(float(R[0])),math.ulp(float(R[-1])))
T=json.load(open('/home/user/out/b1020/KNOWN_AT_TABLE_38_20261129.json')); print(len(T['changes']),T['layers_counted'])
c=[c for c in T['changes'] if c['layer'] in('research-steps','peak-lives') and c['shown_by'].startswith('found')]
for x in c: print(x)
