import json,glob,hashlib,subprocess
R='/home/user/markets-data/'; B=R+'tasks/family-research-20261022/research-union-current/the-bigger-swings-step-6-part-2-s45/'
for f in sorted(glob.glob(B+'claim-files/*.json')):
    c=json.load(open(f)); bad=[]
    if hashlib.sha256(open(R+c['artifact_path'],'rb').read()).hexdigest()!=c['artifact_sha256']: bad.append('page sha')
    for r in c['rests_on']:
        L=open(R+r['path'],encoding='utf8').read().split('\n')
        if r['quote'] not in '\n'.join(L[r['line_start']-1:r['line_end']]): bad.append((r['path'][-40:],r['line_start'],r['quote'][:60]))
    print(c['claim_key'],len(c['rests_on']),'quotes; not found at the line:',bad)
