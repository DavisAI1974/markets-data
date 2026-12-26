import sys,re
sys.path.insert(0,'/home/user/out/a1059'); from t import *
for n in (1056,1057,1058):
    raw,L,calls,res,users,reps,order=parse(n)
    for c in calls:
        cmd=str(c['in'].get('command',c['in'].get('file_path','')))
        r=res.get(c['id'],{}).get('text','')
        a=len(re.findall(r'2023-?10-?18',r))
        g=re.search(r'planes\.git',cmd)
        if g or (a and re.search(r'rows|parquet|root-rows',r[:0])): print(n,c['i'],'planes' if g else '', 'mentions10-18 in result',a, 'rows-18-branch', len(re.findall(r'20231018',r)))
    # results naming the day with digits only
    print(n,'results with 20231018:',[c['i'] for c in calls if '20231018' in res.get(c['id'],{}).get('text','')])
