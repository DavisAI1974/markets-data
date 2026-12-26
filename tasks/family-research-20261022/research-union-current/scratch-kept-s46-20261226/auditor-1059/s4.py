import sys,json,re
sys.path.insert(0,'/home/user/out/a1059'); from t import *
def paths(n,ids):
    raw,L,calls,res,users,reps,order=parse(n)
    for c in calls:
        if c['i'] in ids and c['name']=='Bash':
            cmd=c['in']['command']; r=res[c['id']]['text']
            print(n,c['i'],c['t'][11:19],'res_t',res[c['id']]['t'][11:19],'refs',sorted(set(re.findall(r'(/home/user/(?:out|tmp-pytest|planes)[^\s"\';|&()]*|/tmp/claude-0[^\s"\';|&()]*|\b[abc]\.(?:txt|py)\b|(?:look|origin_count|t|schema)\.(?:txt|py)\b|\w+\.output)',cmd)))[:14], 'EXITlines',re.findall(r'EXIT=\d+',r), 'reslines',r.count('\n'))
paths(1056,[1,25,26])
paths(1057,[25,27,29,30,31,32])
paths(1058,[1,2,14,17,18,19,20,21,22,23,24,25])
