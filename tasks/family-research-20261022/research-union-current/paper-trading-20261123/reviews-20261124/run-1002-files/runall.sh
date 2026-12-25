cd /home/user/wt/b993
R="flock /home/user/tmp-pytest/research.lock env PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=/home/user/wt/b993 /home/user/out/bin/peak python3"
O=/home/user/out/r1002
until [ $(find /home/user/out/ends/guard -newermt '2026-12-25 14:12' -type f | wc -l) -ge 83 ]; do sleep 5; done
(cd /home/user/out/ends; sha256sum starts/* tables/* guard/* e1-two-readings.csv > $O/outputs-before-my-count.sha256)
$R $O/scan1002.py > $O/scan1002.txt 2>&1
for d in 20231002 20231003 20231017; do $R $O/hump1002.py $d > $O/hump1002-$d.txt 2>&1; $R $O/extra1002.py $d > $O/extra1002-$d.txt 2>&1; $R $O/count1002b.py $d > $O/count1002b-$d.txt 2>&1; done
(cd /home/user/out/ends; sha256sum --quiet -c $O/outputs-before-my-count.sha256 && echo unchanged) > $O/outputs-after.txt 2>&1
echo done > $O/finished
