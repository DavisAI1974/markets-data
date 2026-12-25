#!/bin/bash
# one.sh <name> [lock]: one whole check file at the tip, the suite's own way
n=$1; L=""; [ "$2" = lock ] && L="flock /home/user/tmp-pytest/heavy.lock"
o=/home/user/out/r1006/$n.txt
cd /home/user/wt/b1004 || exit 9
{ echo "START $(date -u +%FT%TZ) tip $(git rev-parse --short HEAD) markets-data $(git -C /home/user/markets-data rev-parse --short HEAD) available $(free -m | awk '/Mem/{print $7}') MB"; } > $o
$L env PYTHONDONTWRITEBYTECODE=1 MARKETS_DATA=/home/user/markets-data MARKETS_PLANES_GIT=/home/user/planes.git timeout 2400 /home/user/out/bin/peak python3 -m pytest tests/agent_program/$n.py -q -rs -p no:cacheprovider --basetemp=/home/user/tmp-pytest/r1006-$n >> $o 2>&1
echo "EXIT $?" >> $o
rm -rf /home/user/tmp-pytest/r1006-$n
