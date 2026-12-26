import gzip, json, re, sys, hashlib, datetime as dt
P='/home/user/markets-data/tasks/family-research-20261022/research-union-current/paper-trading-20261123'
def ts(s): return dt.datetime.fromisoformat(s.replace('Z','+00:00'))
def load(n):
    raw=gzip.open(f'{P}/transcripts/run-{n}.jsonl.gz').read()
    return raw,[json.loads(l) for l in raw.decode().splitlines() if l.strip()]
def text(c):
    if isinstance(c,str): return c
    if isinstance(c,list): return '\n'.join(text(x.get('text', x.get('content',''))) if isinstance(x,dict) else str(x) for x in c)
    return str(c)
def parse(n):
    raw,L=load(n)
    calls=[];res={};users=[];reps={};order=[]
    for i,o in enumerate(L):
        m=o.get('message') or {}
        t=o.get('timestamp')
        if o.get('type')=='assistant':
            mid=m.get('id')
            if mid not in reps: order.append(mid); reps[mid]={'first':t,'calls':[],'text':''}
            reps[mid]['usage']=m.get('usage'); reps[mid]['model']=m.get('model'); reps[mid]['stop']=m.get('stop_reason'); reps[mid]['last']=t
            for c in m.get('content') or []:
                if c.get('type')=='tool_use':
                    d={'i':len(calls)+1,'line':i,'id':c['id'],'name':c['name'],'in':c['input'],'t':t,'mid':mid}
                    calls.append(d); reps[mid]['calls'].append(d)
                elif c.get('type')=='text': reps[mid]['text']+=c['text']
        else:
            c=m.get('content')
            if isinstance(c,list) and any(isinstance(x,dict) and x.get('type')=='tool_result' for x in c):
                for x in c:
                    if isinstance(x,dict) and x.get('type')=='tool_result':
                        res[x['tool_use_id']]={'text':text(x.get('content')),'t':t,'err':x.get('is_error'),'line':i,'tur':o.get('toolUseResult')}
            else:
                users.append({'line':i,'t':t,'type':o.get('type'),'text':text(c if c is not None else o.get('content', o.get('attachment',''))),'att':o.get('attachment')})
    return raw,L,calls,res,users,reps,order
