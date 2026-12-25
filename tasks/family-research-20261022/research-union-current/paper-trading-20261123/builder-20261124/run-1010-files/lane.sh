#!/bin/bash
# builder run 1010: the check files that name tools/kgraph/known_at.py, one at a time under the heavy lock
cd /home/user/wt/b1010
export MARKETS_KNOWN_AT_SCRATCH=/home/user/out/b1010/KNOWN_AT_TABLE_38_20261129.scratch.json GIT_OPTIONAL_LOCKS=0 MARKETS_DATA=/home/user/markets-data MARKETS_PLANES_GIT=/home/user/planes.git
for f in "$@"; do
  n=$(basename $f .py)
  o=/home/user/out/b1010/$n-1.txt
  flock /home/user/tmp-pytest/heavy.lock timeout 3000 /home/user/out/bin/peak python3 -m pytest $f -q -rs -p no:cacheprovider --basetemp=/home/user/tmp-pytest/1010-$n > $o 2>&1
  echo "EXIT $?" >> $o
  rm -rf /home/user/tmp-pytest/1010-$n
  echo "$n done: $(tail -3 $o | tr '\n' ' ')"
done
