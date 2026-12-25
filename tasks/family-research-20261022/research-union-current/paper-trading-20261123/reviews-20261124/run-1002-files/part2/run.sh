cd /home/user/wt/b993; O=/home/user/out/r1002/part2
for d in 20231002 20231003 20231017; do env PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=/home/user/wt/b993 /home/user/out/bin/peak python3 /home/user/out/r1002/count1002_byplace.py $d > $O/byplace-mended-$d.txt 2>&1 & done; wait
for d in 20231002 20231003 20231017; do env PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=/home/user/wt/b993 /home/user/out/bin/peak python3 $O/flag1002.py $d > $O/flag-$d.txt 2>&1 & done; wait
