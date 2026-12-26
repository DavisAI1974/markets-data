import re
for n in range(1048,1053):
    t=open(f'/home/user/out/a1053/res-{n}.txt').read()
    parts=re.split(r'^########## #(\d+) (\w+)\n',t,flags=re.M)
    print('=====',n)
    for i in range(1,len(parts),3):
        k,nm,body=parts[i],parts[i+1],parts[i+2]
        m=re.search(r'<persisted-output>|Output too large|\[\d+ lines truncated\]|truncated|PARTIAL',body[:600]+body[-600:])
        if m: print('#',k,len(body),body[:300].replace('\n',' | '))
    for i in range(1,len(parts),3):
        k=int(parts[i])
        if (n,k) in [(1048,8),(1048,22),(1049,4),(1049,6),(1049,18),(1051,21),(1051,33),(1051,35),(1052,9),(1052,37),(1051,11),(1051,14)]:
            print('--- res',n,k,len(parts[i+2])); print(parts[i+2][:1800])
