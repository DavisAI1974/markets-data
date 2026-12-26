import sys,json,re,hashlib,collections
sys.path.insert(0,'/home/user/out/a1059'); from t import *
for n in (1056,1057,1058):
    raw,L,calls,res,users,reps,order=parse(n)
    print('=====',n,'sha',hashlib.sha256(raw).hexdigest()[:12],len(raw),'lines',raw.count(b'\n'))
    st=[o.get('timestamp') for o in L if o.get('timestamp')]
    print('first ts',st[0],'last',st[-1],'types',collections.Counter(o.get('type') for o in L))
    u=collections.Counter()
    models=set()
    for mid in order:
        x=reps[mid]['usage'];models.add(reps[mid]['model'])
        for k in ('input_tokens','cache_creation_input_tokens','cache_read_input_tokens','output_tokens'): u[k]+=x.get(k,0)
    print('replies',len(order),models,dict(u),'sum',sum(u.values()))
    print('tools',collections.Counter(c['name'] for c in calls))
    print('nonresult user/attach lines:')
    for x in users:
        a=x['att']
        print('  L',x['line'],x['t'],x['type'],(a or {}).get('type') if isinstance(a,dict) else '', len(x['text']), 'notif' if 'task-notification' in (x['text']+json.dumps(a or {})) else '')
    print('replies table: n time cacheR cacheW out ntools textlen stop')
    for k,mid in enumerate(order,1):
        r=reps[mid];x=r['usage']
        print(' ',k,r['first'][11:19],x.get('cache_read_input_tokens'),x.get('cache_creation_input_tokens'),x.get('output_tokens'),len(r['calls']),len(r['text']),r['stop'],[c['i'] for c in r['calls']][:1])
    big=sorted(calls,key=lambda c:-len(res.get(c['id'],{}).get('text','')))[:3]
    for c in big: print('big',c['i'],c['name'],len(res[c['id']]['text']),str(c['in'].get('file_path') or c['in'].get('command',''))[:0])
