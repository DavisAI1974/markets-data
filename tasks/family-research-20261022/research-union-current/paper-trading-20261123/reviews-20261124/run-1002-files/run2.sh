cd /home/user/wt/b993; O=/home/user/out/r1002
R="flock /home/user/tmp-pytest/research.lock env PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=/home/user/wt/b993 /home/user/out/bin/peak python3"
$R $O/speed1002.py > $O/speed1002.txt 2>&1
for d in 20231002 20231003 20231017; do $R $O/count1002_byplace.py $d > $O/byplace-$d.txt 2>&1; done
echo done > $O/finished2
