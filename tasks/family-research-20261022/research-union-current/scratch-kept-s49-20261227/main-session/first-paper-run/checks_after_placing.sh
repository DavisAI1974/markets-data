#!/bin/bash
# The main session's own, forty-ninth session: after the three stack layers were placed at the top of the daily files (and copied into
# the machine's unpacked folders), each check file that reads the daily files through the feed or the known-at table is run ONCE on them.
# One at a time under the two locks; each output ends with its own EXIT line. usage: checks_after_placing.sh <name>[:-k expression] ...
export GIT_OPTIONAL_LOCKS=0 PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=/home/user/Markets
export MARKETS_DATA=/home/user/markets-data MARKETS_PLANES_GIT=/home/user/planes.git ROOT_ROWS=/home/user/out/rows
export PLATFORM_DIR=/home/user/paper-trading-platform PAPER_PLATFORM_DIR=/home/user/paper-trading-platform
O=/home/user/out/s49/after-placing
cd /home/user/Markets
for a in "$@"; do
  f=${a%%:*}; k=${a#*:}; [ "$k" = "$a" ] && k=""
  out=$O/$f.out
  flock /home/user/tmp-pytest/heavy.lock flock /home/user/tmp-pytest/research.lock /home/user/out/bin/peak python3 -m pytest tests/agent_program/$f.py -q -rs -p no:cacheprovider --basetemp=$O/pytest-$f ${k:+-k "$k"} > $out 2>&1
  echo "EXIT=$? $(date -u +%FT%TZ) Markets $(git rev-parse --short HEAD) $(git status --short | tr '\n' ' ')" >> $out
  rm -rf $O/pytest-$f
done
echo "ALL DONE $(date -u +%FT%TZ)" > $O/all-done.txt
