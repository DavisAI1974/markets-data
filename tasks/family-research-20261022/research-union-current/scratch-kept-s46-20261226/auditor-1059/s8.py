import sys,json,re
sys.path.insert(0,'/home/user/out/a1059'); from t import *
def heredocs(cmd):
    out=[];cur=None;mark=None
    for ln in cmd.split('\n'):
        if mark:
            if ln.strip()==mark: out.append(cur);mark=None
            else: cur['body'].append(ln)
            continue
        m=re.search(r"<<-?\s*'?(\w+)'?",ln)
        if m: mark=m.group(1);cur={'head':ln,'body':[]}
    return out
for n,ids in ((1056,[25]),(1057,[27,31]),(1058,[17,18,22])):
    raw,L,calls,res,users,reps,order=parse(n)
    for c in calls:
        if c['i'] not in ids: continue
        for h in heredocs(c['in']['command']):
            b='\n'.join(h['body'])
            api=sorted(set(re.findall(r'(read_table|read_schema|read_parquet|ParquetFile|\.schema\b|json\.load|import root[\w.]*|from root[\w. ]*import|sys\.path|dont_write_bytecode|write_table|to_parquet|open\([^)]*[\'"]w|getsource)',b)))
            print(n,c['i'],'head',h['head'].strip()[:70],'| lines',len(h['body']),api)
            print('     days', sorted(set(re.findall(r'2023-?10-?\d\d',b))), 'resultwords', sorted(set(re.findall(r"""['"]([\w<>{}]*(?:result|moved|points|_slid|slid|side_|spread|n_0\d|above|below|out_|ride|bail)[\w<>{}]*)['"]""",b)))[:14])
        print('   result chars',len(res[c['id']]['text']),'PYTHONDONTWRITEBYTECODE' in c['in']['command'])
    if n==1056:
        t=res[[c for c in calls if c['i']==25][0]['id']]['text']
        print('1056 r25 lines',t.count('\n'),'traceback','Traceback' in t,'peaklines',len(re.findall('PEAK',t)))
    # cut/head/tail fragments
    for c in calls:
        if c['name']!='Bash': continue
        fr=re.findall(r'(cut -c\s?[\d,-]+|head(?: -[nc])? ?-?\d+|tail(?: -[nc])? ?\+?-?\d+)',c['in']['command'])
        if fr: print('  cut',c['i'],fr[:6])
