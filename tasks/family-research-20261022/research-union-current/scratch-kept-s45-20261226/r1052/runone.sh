export GIT_OPTIONAL_LOCKS=0
export TMPDIR=/home/user/tmp-pytest/r1052
for t in "$@"; do
 cd /home/user/out/r1052/trees/$t && RESEARCH_DAY=20231002 WALK_ONE_LINE_IN=10 PYTHONDONTWRITEBYTECODE=1 flock /home/user/tmp-pytest/heavy.lock /home/user/out/bin/peak python3 -m pytest -p no:cacheprovider tests/root/test_swing_trades.py -q --tb=short --durations=8 --basetemp=$TMPDIR/$t > /home/user/out/r1052/res-$t.txt 2>&1
 echo "EXIT=$?" >> /home/user/out/r1052/res-$t.txt
 rm -rf $TMPDIR/$t
done
